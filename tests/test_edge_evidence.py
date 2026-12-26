"""Per-edge evidence and the edge priors computed from it (graph/edge_evidence.py, decision 9.57)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from pathlib import Path

from mechanistic_pathway_learning.graph.edge_evidence import (
    INTACT_ABSENCE_PSEUDO_COUNT,
    EdgeTier,
    UndeclaredEvidenceSource,
    accession_of,
    curated_edge_labels,
    edge_evidence_table,
    edge_priors,
    family_of,
    joined_pubmed_ids,
    members,
    permute_edge_priors,
    pmids_of,
    read_edge_tiers,
    read_species,
    signalling_references,
    species_of_records,
    split_pubmed_ids,
    summarise,
    symbol_of,
    tempered,
    transcription_references,
)


def test_every_evidence_source_of_the_release_has_a_declared_family_and_keeps_the_one_it_had():
    """Condition (2) of decision 9.122's ruling of 15 December 2026, both halves at once: FAMILY_OF_EVIDENCE_SOURCE
    declares a family for every kind of source the build emits, so none of them reaches the raise, and declaring them
    moved no edge between families. The reference is the table as it stood until 21 December 2026, when the first
    matching row won and a source no row matched fell through to "other"; it is written out here rather than imported
    so that a later edit to the table cannot quietly carry this test with it.
    """
    table_before = (("OmniPath small_molecule_protein", "small_molecule"), ("OmniPath", "signalling"),
                    ("CollecTRI", "transcription"), ("BRENDA", "enzyme_regulation"), ("curated", "curated"))

    def family_before(text: str) -> str:
        for prefix, family in table_before:
            if text.startswith(prefix):
                return family
        return "other"

    checked = 0
    for variant in ("graph", "graph_full"):
        edges_path = Path("data/releases/v0.5") / variant / "edges.parquet"
        sources = pd.read_parquet(edges_path, columns=["evidence_source"]).evidence_source.dropna().astype(str).unique()
        assert len(sources) > 300, f"{edges_path} holds only {len(sources)} distinct evidence sources"
        for source in sources:
            assert family_of(source) == family_before(source), f"the family of {source[:160]!r} changed"
            checked += 1
    assert checked > 700, f"only {checked} source strings were read, so the release was not what this pins"


def test_a_source_no_row_declares_fails_loudly():
    """The second half of condition (2): "a source in no row of it failing loudly rather than falling into 'other'".
    A kind declared "other" is a classification and not a fall-through, so it still answers.
    """
    for undeclared in ("IntAct negative interaction", "SomeNewCuratorsTable 2027", ""):
        with pytest.raises(UndeclaredEvidenceSource):
            family_of(undeclared)
    assert family_of("Human-GEM GPR for MAR00001") == "other"
    assert family_of("heteroreceptor, somatodendritic (PMID 21248720)") == "other", (
        "the presynaptic kinds keep the family they have until the admission of 9.122's ruling is settled")


def test_the_longest_declared_prefix_wins_whatever_the_order_of_the_rows():
    """So a narrower kind may be declared beside a wider one without the order of the table deciding the answer."""
    assert family_of("OmniPath small_molecule_protein") == "small_molecule" and family_of("OmniPath") == "signalling"


def test_families_symbols_and_accessions_are_read_from_the_edge_itself():
    assert family_of("OmniPath") == "signalling" and family_of("OmniPath small_molecule_protein") == "small_molecule"
    assert family_of("CollecTRI") == "transcription" and family_of("BRENDA CC BY 4.0 (3 references, accession stated by BRENDA)") == "enzyme_regulation"
    assert family_of("curated oxidative modification (PMID 14585973)") == "curated" and family_of("Human-GEM") == "other"
    assert symbol_of("PROTEIN:CALCA:P01258") == "CALCA" and symbol_of("GENE:CHEBI:15996") == "CHEBI:15996" and symbol_of("GENE:JUN") == "JUN"
    assert symbol_of("MAM01570e") == "MAM01570e"
    assert accession_of("PROTEIN:CALCA:P01258") == "P01258" and accession_of("PROTEIN:A0A087WWS6") == "A0A087WWS6" and accession_of("PROTEIN:JUN") is None
    assert members("CALM1_CALM2") == ["CALM1", "CALM2"] and members("COMPLEX:P05412_P01100-2") == ["P05412", "P01100"]


def test_pubmed_ids_are_split_by_resource_and_deduplicated():
    kept, excluded = pmids_of("SIGNOR:1;HPRD:1;ProtMapper:2;ProtMapper:1;KEA:x;bad", ("ProtMapper",))
    assert kept == {"1"} and excluded == {"2", "1"}
    assert pmids_of(float("nan")) == (set(), set())


def omnipath_rows():
    return pd.DataFrame({
        "source": ["P1", "P3", "COMPLEX:P5_P6", "P7"], "target": ["P2", "P4", "P8", "P9"],
        "source_genesymbol": ["A", "C", "E_F", "G"], "target_genesymbol": ["B", "D", "H", "I"],
        "sources": ["SIGNOR", "ProtMapper", "CellChatDB", "SIGNOR;ProtMapper"],
        "references": ["SIGNOR:11;SIGNOR:12;HPRD:11", "ProtMapper:21", None, "ProtMapper:31"],
    })


def collectri_rows():
    return pd.DataFrame({
        "source": ["Q1", "Q2"], "target": ["Q3", "Q4"], "source_genesymbol": ["TF1", "TF2"], "target_genesymbol": ["T1", "T2"],
        "sources": ["CollecTRI;TRRUST_CollecTRI;ExTRI_CollecTRI", "CollecTRI;ExTRI_CollecTRI;ExTRI2_CollecTRI2"],
        "references": ["CollecTRI:41;TRRUST:41;CollecTRI:42", "CollecTRI:51"],
    })


def test_reference_tables_count_distinct_pmids_expand_complexes_and_flag_text_mining():
    signalling = signalling_references(omnipath_rows()).set_index(["source_symbol", "target_symbol"])
    assert signalling.loc[("A", "B")].curated_pmids == 2 and not signalling.loc[("A", "B")].text_mined_only
    assert signalling.loc[("C", "D")].curated_pmids == 0 and signalling.loc[("C", "D")].text_mined_only and signalling.loc[("C", "D")].text_mined_pmids == 1
    assert ("E", "H") in signalling.index and ("F", "H") in signalling.index and ("P5", "P8") in signalling.index, "complex members, by symbol and by accession"
    assert signalling.loc[("E", "H")].curated_pmids == 0 and not signalling.loc[("E", "H")].text_mined_only
    transcription = transcription_references(collectri_rows()).set_index(["source_symbol", "target_symbol"])
    assert transcription.loc[("TF1", "T1")].curated_pmids == 2 and not transcription.loc[("TF1", "T1")].text_mined_only
    assert transcription.loc[("TF2", "T2")].text_mined_only, "every supporting resource but the aggregators is an ExTRI layer"


def graph_edges():
    return pd.DataFrame({
        "source_id": ["PROTEIN:A", "PROTEIN:B", "PROTEIN:C", "PROTEIN:E", "PROTEIN:Z", "PROTEIN:TF1", "PROTEIN:TF2", "CHEBI1c", "MAM02041c", "MAM1c", "PROTEIN:B"],
        "target_id": ["PROTEIN:B", "PROTEIN:A", "PROTEIN:D", "PROTEIN:H", "PROTEIN:Y", "GENE:T1", "GENE:T2", "PROTEIN:AMY2A", "PROTEIN:KEAP1", "MAR1", "PROTEIN:A"],
        "relation_type": ["activates", "binds", "activates", "binds", "activates", "regulates_transcription_of", "regulates_transcription_of", "inhibits",
                          "oxidatively_modifies", "substrate_of", "activates"],
        "evidence_source": ["OmniPath", "OmniPath", "OmniPath", "OmniPath", "OmniPath", "CollecTRI", "CollecTRI", "BRENDA CC BY 4.0 (5 references, accession stated by BRENDA)",
                            "curated oxidative modification (PMID 14585973)", "Human-GEM", "OmniPath"],
    })


def test_every_graph_edge_gets_a_family_kind_record_count_and_contest_flag():
    references = pd.concat([signalling_references(omnipath_rows()), transcription_references(collectri_rows())], ignore_index=True)
    evidence = edge_evidence_table(graph_edges(), references, {frozenset(("A", "B"))})
    rows = list(evidence.itertuples(index=False))
    assert (rows[0].family, rows[0].kind, rows[0].records, rows[0].contested) == ("signalling", "curated", 2, True)
    assert (rows[1].kind, rows[1].records) == ("curated", 2), "an undirected binding takes the evidence of the reverse raw row"
    assert rows[10].kind == "unmatched", "a directed edge never takes the evidence of its reverse, which is another claim"
    assert (rows[2].kind, rows[2].records) == ("text_mined_only", 1) and rows[3].kind == "unreferenced" and rows[4].kind == "unmatched"
    assert (rows[5].kind, rows[5].records) == ("curated", 2) and (rows[6].kind, rows[6].records) == ("text_mined_only", 1)
    assert (rows[7].family, rows[7].kind, rows[7].records) == ("enzyme_regulation", "in_vitro", 5)
    assert (rows[8].family, rows[8].kind, rows[8].records) == ("curated", "curated", 1) and (rows[9].family, rows[9].kind) == ("other", "none")
    assert list(evidence.index) == list(graph_edges().index)


TIERS = {("signalling", "curated"): EdgeTier("signalling", "curated", 0.9, 1.0), ("signalling", "text_mined_only"): EdgeTier("signalling", "text_mined_only", 0.6, 0.5),
         ("signalling", "unreferenced"): EdgeTier("signalling", "unreferenced", 0.7, 0.5), ("enzyme_regulation", "in_vitro"): EdgeTier("enzyme_regulation", "in_vitro", 0.6, 0.5)}


def test_priors_are_tiered_tempered_capped_and_updated_by_a_curated_absence():
    evidence = pd.DataFrame({"family": ["signalling", "signalling", "signalling", "enzyme_regulation", "other", "signalling"],
                             "kind": ["curated", "curated", "unreferenced", "in_vitro", "none", "unmatched"], "records": [1, 9, 0, 5, 0, 0],
                             "contested": [False, True, False, False, False, False]})
    gated, probability, strength = edge_priors(evidence, TIERS, global_strength=2.0)
    assert gated.tolist() == [True, True, True, True, False, False]
    assert probability[0] == pytest.approx(0.9) and strength[0] == pytest.approx(2.0 * 1.0 * 1.0)
    capped = 2.0 * 1.0 * float(tempered(2))
    alpha, beta = 0.9 * capped, 0.1 * capped + 2.0 * INTACT_ABSENCE_PSEUDO_COUNT
    assert strength[1] == pytest.approx(alpha + beta) and probability[1] == pytest.approx(alpha / (alpha + beta)) and probability[1] < 0.9
    assert probability[2] == pytest.approx(0.7) and strength[2] == pytest.approx(2.0 * 0.5), "an unreferenced tier still gives its unit strength once"
    assert strength[3] == pytest.approx(2.0 * 0.5 * float(tempered(5))) and np.isnan(probability[4]) and strength[4] == 0.0 and not gated[5]
    summary = summarise(evidence, gated, probability, strength)
    assert summary["gated"] == 4 and summary["contested"] == 1 and summary["by_family_and_kind"]["other:none"]["mean_prior"] is None


def test_the_plasma_carriage_edges_split_by_source_as_the_module_docstring_says():
    """The curated plasma carriage edges (graph/plasma_binding.py CURATED_EVIDENCE, "curated plasma carriage") match
    the curated family by prefix and are gated at the committed curated tier with one record, since their evidence
    string names no PubMed id; the UniProt-derived carriage edges fall to "other" and stay ungated. Until 28 November
    2026 the module docstring listed plasma binders among what does not enter. Which of the two is meant is the owner's
    to say; this pins what the code does and what the docstring says of it."""
    from mechanistic_pathway_learning.graph import edge_evidence, plasma_binding

    carriage_edges = pd.DataFrame([
        {"source_id": "MAM01615e", "target_id": "GENE:SERPINA6", "relation_type": "binds", "sign": 0.0, "evidence_source": plasma_binding.CURATED_EVIDENCE},
        {"source_id": "MAM01615e", "target_id": "GENE:SERPINA6", "relation_type": "binds", "sign": 0.0, "evidence_source": plasma_binding.UNIPROT_EVIDENCE},
    ])
    evidence = edge_evidence_table(carriage_edges, pd.DataFrame(), set())
    assert list(evidence.family) == ["curated", "other"] and list(evidence.kind) == ["curated", "none"] and list(evidence.records) == [0, 0]
    committed_tiers = read_edge_tiers()
    gated, probability, strength = edge_priors(evidence, committed_tiers)
    curated_tier = committed_tiers[("curated", "curated")]
    assert gated.tolist() == [True, False]
    assert probability[0] == pytest.approx(curated_tier.prior_probability) and strength[0] == pytest.approx(curated_tier.unit_strength)
    assert not curated_edge_labels(evidence.assign(human_records=0)).any(), "no PubMed id, so never an edge label"

    docstring = " ".join(edge_evidence.__doc__.split())
    what_enters = docstring[docstring.index("What enters"):docstring.index("What does not enter:")]
    what_does_not_enter = docstring[docstring.index("What does not enter:"):docstring.index("A family without a row in the tier table")]
    assert "curated plasma carriage" in what_enters
    assert "plasma carriage edges from UniProt binding sites" in what_does_not_enter and "plasma binders" not in what_does_not_enter


def test_the_permuted_control_shuffles_priors_within_a_relation_and_keeps_the_rest():
    gated = np.array([True, True, True, False, True, True])
    probability = np.array([0.9, 0.6, 0.7, np.nan, 0.85, 0.55])
    strength = np.array([1.0, 0.5, 0.5, 0.0, 1.2, 0.6])
    relation = np.array([0, 0, 0, 0, 1, 1])
    moved_probability, moved_strength = permute_edge_priors(gated, probability, strength, relation, random_seed=3)
    assert sorted(moved_probability[:3]) == sorted(probability[:3]) and sorted(moved_probability[4:]) == sorted(probability[4:])
    assert np.isnan(moved_probability[3]) and moved_strength[3] == 0.0
    pairs = {(p, s) for p, s in zip(probability[gated], strength[gated])}
    assert {(p, s) for p, s in zip(moved_probability[gated], moved_strength[gated])} == pairs, "a prior's probability and strength travel together"
    again = permute_edge_priors(gated, probability, strength, relation, random_seed=3)
    assert np.array_equal(again[0], moved_probability, equal_nan=True)


def test_the_committed_tier_table_is_valid_and_ordered_by_evidence_type():
    tiers = read_edge_tiers()
    assert tiers[("signalling", "curated")].prior_probability > tiers[("signalling", "unreferenced")].prior_probability > tiers[("signalling", "text_mined_only")].prior_probability
    assert tiers[("transcription", "curated")].prior_probability > tiers[("transcription", "text_mined_only")].prior_probability
    assert all(0.0 < tier.prior_probability < 1.0 for tier in tiers.values())
    assert ("other", "none") not in tiers and ("signalling", "unmatched") not in tiers, "ungated families have no row"


def test_pubmed_id_cells_are_numeric_order_and_read_back():
    assert joined_pubmed_ids({"12", "9", "101"}) == "9;12;101" and joined_pubmed_ids(set()) == ""
    assert split_pubmed_ids("9;12;x;101") == ["9", "12", "101"] and split_pubmed_ids("") == [] and split_pubmed_ids(float("nan")) == []


def test_a_pubmed_id_written_with_a_leading_zero_is_the_same_id():
    """OmniPath's CollecTRI table writes PMID 14966295 a second time as '014966295' (FOXO4 -> CCNG2): one paper, one id,
    and the joined cell is the same whatever order the set gives."""
    kept, _ = pmids_of("TFactS_CollecTRI:14966295;TfactS_CollecTRI2:014966295")
    assert kept == {"14966295"}
    assert joined_pubmed_ids(["014966295", "14966295"]) == joined_pubmed_ids(["14966295", "014966295"]) == "14966295"
    assert split_pubmed_ids("14966295;014966295;0") == ["14966295", "14966295", "0"]


def test_reference_tables_keep_the_pubmed_ids_they_count_and_the_resources():
    signalling = signalling_references(omnipath_rows()).set_index(["source_symbol", "target_symbol"])
    assert signalling.loc[("A", "B")].curated_pubmed_ids == "11;12" and signalling.loc[("A", "B")].resources == "SIGNOR"
    assert signalling.loc[("C", "D")].curated_pubmed_ids == "" and signalling.loc[("C", "D")].text_mined_pubmed_ids == "21"
    assert signalling.loc[("G", "I")].resources == "ProtMapper;SIGNOR"
    transcription = transcription_references(collectri_rows()).set_index(["source_symbol", "target_symbol"])
    assert transcription.loc[("TF1", "T1")].curated_pubmed_ids == "41;42"
    assert transcription.loc[("TF1", "T1")].resources == "ExTRI_CollecTRI;TRRUST_CollecTRI", "the aggregators are not resources behind the edge"


def test_the_edge_table_carries_the_pubmed_ids_its_record_count_counts():
    references = pd.concat([signalling_references(omnipath_rows()), transcription_references(collectri_rows())], ignore_index=True)
    evidence = edge_evidence_table(graph_edges(), references, {frozenset(("A", "B"))})
    for row in evidence.itertuples(index=False):
        if row.family in ("signalling", "transcription", "curated"):
            assert len(split_pubmed_ids(row.pubmed_ids)) == row.records, row
    rows = list(evidence.itertuples(index=False))
    assert rows[0].pubmed_ids == "11;12" and rows[0].resources == "SIGNOR"
    assert rows[2].pubmed_ids == "21", "a text-mined-only edge lists its text-mined ids"
    assert rows[3].pubmed_ids == "" and rows[4].pubmed_ids == "" and rows[4].resources == "", "unreferenced and unmatched edges list none"
    assert rows[6].pubmed_ids == "51" and rows[6].kind == "text_mined_only"
    assert (rows[7].pubmed_ids, rows[7].resources) == ("", "BRENDA"), "BRENDA states a reference count, not the ids"
    assert rows[8].pubmed_ids == "14585973" and rows[8].resources.startswith("curated oxidative modification")


def species_table():
    return pd.DataFrame({"human": [0.2, 0.0, 0.0, 0.5], "animal": [0.0, 0.5, 0.0, 0.0], "molecular_cellular": [0.8, 0.5, 1.0, 0.5]},
                        index=pd.Index(["11", "12", "41", "42"], name="pmid"))


def test_species_of_records_counts_human_and_animal_only_papers():
    pubmed_ids = pd.Series(["11;12", "41;42;99", ""], index=[5, 6, 7])
    counts = species_of_records(pubmed_ids, species_table())
    assert list(counts.index) == [5, 6, 7]
    assert counts.species_known_records.tolist() == [2, 2, 0], "an id iCite did not score is not counted as known"
    assert counts.human_records.tolist() == [1, 1, 0]
    assert counts.animal_only_records.tolist() == [1, 0, 0], "a paper with animal terms and no human ones"
    assert counts.pubmed_species.tolist() == ["11:0.20/0.00/0.80;12:0.00/0.50/0.50", "41:0.00/0.00/1.00;42:0.50/0.00/0.50", ""]
    stricter = species_of_records(pubmed_ids, species_table(), human_share_above=0.3)
    assert stricter.human_records.tolist() == [0, 1, 0]


def test_read_species_keeps_found_ids_once(tmp_path):
    path = tmp_path / "species.parquet"
    pd.DataFrame({"pmid": [11, 12, 12, 13], "human": [0.2, 0.0, 0.0, 0.0], "animal": [0.0, 0.5, 0.5, 0.0], "molecular_cellular": [0.8, 0.5, 0.5, 0.0],
                  "found": [True, True, True, False]}).to_parquet(path)
    species = read_species(path)
    assert list(species.index) == ["11", "12"] and list(species.columns) == ["human", "animal", "molecular_cellular"]


def test_curated_edges_with_two_records_one_of_them_human_become_labels():
    evidence = pd.DataFrame({
        "family": ["signalling", "signalling", "signalling", "signalling", "transcription", "curated", "enzyme_regulation", "signalling", "signalling"],
        "kind": ["curated", "curated", "curated", "curated", "curated", "curated", "in_vitro", "text_mined_only", "unreferenced"],
        "records": [2, 1, 3, 2, 2, 2, 5, 3, 0], "human_records": [1, 1, 0, 2, 1, 1, 5, 3, 0],
        "contested": [False, False, False, True, False, False, False, False, False]})
    assert curated_edge_labels(evidence).tolist() == [True, False, False, False, True, True, False, False, False]
    assert curated_edge_labels(evidence, minimum_records=3).tolist() == [False] * 9
    assert curated_edge_labels(evidence, minimum_human_records=2).tolist() == [False, False, False, False, False, False, False, False, False]
    with pytest.raises(ValueError, match="human_records"):
        curated_edge_labels(evidence.drop(columns="human_records"))


def test_a_bulk_paper_can_count_once_or_not_at_all_toward_a_label():
    """Decision 9.70 (3): a PubMed id behind more than 100 signalling or transcription edges is a bulk paper."""
    from mechanistic_pathway_learning.graph.edge_evidence import BULK_PAPER_EDGES, bulk_paper_ids, records_with_bulk_papers

    filler = pd.DataFrame({"family": ["signalling"] * (BULK_PAPER_EDGES + 1), "kind": ["curated"] * (BULK_PAPER_EDGES + 1),
                           "records": [2] * (BULK_PAPER_EDGES + 1), "pubmed_ids": ["900;901"] * (BULK_PAPER_EDGES + 1),
                           "human_records": [0] * (BULK_PAPER_EDGES + 1), "contested": [False] * (BULK_PAPER_EDGES + 1)})
    edges = pd.DataFrame({"family": ["signalling", "signalling", "transcription", "enzyme_regulation"], "kind": ["curated"] * 4,
                          "records": [2, 2, 3, 2], "pubmed_ids": ["900;901", "900;55", "900;56;57", "900;901"], "human_records": [1] * 4,
                          "contested": [False] * 4})
    evidence = pd.concat([edges, filler], ignore_index=True)
    assert bulk_paper_ids(evidence) == {"900", "901"}, "each is behind 101 signalling edges and more; the enzyme regulation row is not counted"
    assert records_with_bulk_papers(evidence, "count")[:4].tolist() == [2, 2, 3, 2]
    assert records_with_bulk_papers(evidence, "one")[:4].tolist() == [1, 2, 3, 2], "two bulk papers count as one; an enzyme regulation row keeps its records"
    assert records_with_bulk_papers(evidence, "none")[:4].tolist() == [0, 1, 2, 2]
    assert curated_edge_labels(evidence)[:3].tolist() == [True, True, True]
    assert curated_edge_labels(evidence, bulk_papers="one")[:3].tolist() == [False, True, True]
    assert curated_edge_labels(evidence, bulk_papers="none")[:3].tolist() == [False, False, True]
    with pytest.raises(ValueError, match="bulk paper mode"):
        records_with_bulk_papers(evidence, "half")


# --- Decision 9.76: a factor the adult sources do not detect takes a lowered prior and is never a label ---

def test_a_flagged_transcription_edge_takes_the_lowered_tier_and_is_never_a_label():
    from mechanistic_pathway_learning.graph.edge_evidence import FACTOR_BELOW_DETECTION_COLUMN, FACTOR_BELOW_DETECTION_KIND, factor_below_detection_flags

    nodes = pd.DataFrame({"node_id": ["GENE:HAND2", "GENE:NPPA", "GENE:THRB", "PROTEIN:HAND2", "MAM00001c"],
                          "node_type": ["gene", "gene", "gene", "protein", "metabolite"],
                          "gene_symbol": ["HAND2", "NPPA", "THRB", "HAND2", None],
                          "expression_below_detection": [True, False, False, False, False]})
    evidence = pd.DataFrame({"family": ["transcription", "transcription", "transcription", "signalling", "transcription"],
                             "kind": ["curated", "curated", "text_mined_only", "curated", "unmatched"],
                             "records": [3, 3, 1, 3, 0], "human_records": [2, 2, 0, 2, 0], "contested": [False] * 5,
                             "source_id": ["PROTEIN:HAND2", "PROTEIN:THRB", "GENE:HAND2", "PROTEIN:HAND2", "PROTEIN:HAND2"],
                             "target_id": ["GENE:NPPA", "GENE:NPPA", "GENE:NPPA", "GENE:NPPA", "GENE:THRB"],
                             "relation_type": ["regulates_transcription_of"] * 3 + ["activates", "regulates_transcription_of"]})
    flags = factor_below_detection_flags(evidence, nodes)
    assert flags.tolist() == [True, False, True, False, True], "the split's protein source reads its gene's flag; a signalling edge is never flagged"
    assert not factor_below_detection_flags(evidence, nodes.drop(columns="expression_below_detection")).any(), "a graph built before the column gives False"
    evidence[FACTOR_BELOW_DETECTION_COLUMN] = flags
    tiers = {("transcription", "curated"): EdgeTier("transcription", "curated", 0.85, 1.0),
             ("transcription", "text_mined_only"): EdgeTier("transcription", "text_mined_only", 0.55, 0.5),
             ("signalling", "curated"): EdgeTier("signalling", "curated", 0.9, 1.0)}
    gated, probability, strength = edge_priors(evidence, tiers)
    assert probability[0] == pytest.approx(0.85), "without the lowered row the kind's tier stands, the behaviour before the decision"
    tiers[("transcription", FACTOR_BELOW_DETECTION_KIND)] = EdgeTier("transcription", FACTOR_BELOW_DETECTION_KIND, 0.3, 0.5)
    gated, probability, strength = edge_priors(evidence, tiers)
    assert gated.tolist() == [True, True, True, True, False], "an unmatched edge stays ungated whatever its factor"
    assert probability[0] == pytest.approx(0.3) and strength[0] == pytest.approx(0.5 * float(tempered(3))), "the flagged curated edge takes the lowered tier"
    assert probability[1] == pytest.approx(0.85) and probability[2] == pytest.approx(0.3) and probability[3] == pytest.approx(0.9)
    labels = curated_edge_labels(evidence)
    assert labels.tolist() == [False, True, False, True, False], "a flagged edge is never a label, whatever its records"
    summary = summarise(evidence, gated, probability, strength)
    assert summary[FACTOR_BELOW_DETECTION_COLUMN] == {"edges": 3, "gated": 2, "mean_prior": pytest.approx(0.3), "factors": 2}
    committed = read_edge_tiers()
    lowered = committed[("transcription", FACTOR_BELOW_DETECTION_KIND)]
    assert lowered.prior_probability < 0.5 < committed[("transcription", "text_mined_only")].prior_probability, "below one half, so a hard gate starts closed"


def test_an_edge_whose_every_record_is_non_human_takes_its_own_tier_and_is_never_a_label(tmp_path):
    """Decision 9.76 (21 October 2026): ALX3 to INS and SST, whose records are mouse and rat islets."""
    from mechanistic_pathway_learning.graph.edge_evidence import (NONHUMAN_ONLY_EVIDENCE_COLUMN, NONHUMAN_ONLY_EVIDENCE_KIND, FACTOR_BELOW_DETECTION_COLUMN,
                                                                  FACTOR_BELOW_DETECTION_KIND, animal_only_evidence_by_icite, nonhuman_only_evidence_flags,
                                                                  read_curated_edge_species)

    table = tmp_path / "species.csv"
    table.write_text('source_symbol,target_symbol,relation_type,pubmed_ids,species,quote,read_on,note\n'
                     'ALX3,INS,regulates_transcription_of,16825292;21104068,mouse,"q",2026-10-21,n\n'
                     'ALX3,SST,regulates_transcription_of,15226305,rat,"q",2026-10-21,n\n')
    curated = read_curated_edge_species(table)
    assert curated == {("ALX3", "INS", "regulates_transcription_of"): {"16825292", "21104068"}, ("ALX3", "SST", "regulates_transcription_of"): {"15226305"}}
    evidence = pd.DataFrame({"family": ["transcription"] * 4 + ["signalling"], "kind": ["curated", "text_mined_only", "curated", "curated", "curated"],
                             "records": [2, 1, 3, 2, 2], "contested": [False] * 5, "human_records": [1, 0, 0, 1, 1],
                             "species_known_records": [2, 1, 3, 2, 2], "animal_only_records": [1, 1, 3, 1, 1],
                             "source_id": ["PROTEIN:ALX3", "PROTEIN:ALX3", "PROTEIN:ALX3", "PROTEIN:PDX1", "PROTEIN:ALX3"],
                             "target_id": ["GENE:INS", "GENE:SST", "GENE:INS", "GENE:INS", "PROTEIN:INS"],
                             "relation_type": ["regulates_transcription_of"] * 4 + ["activates"],
                             "pubmed_ids": ["16825292;21104068", "15226305", "16825292;21104068;999", "1;2", "16825292;21104068"]})
    flags = nonhuman_only_evidence_flags(evidence, curated)
    assert flags.tolist() == [True, True, False, False, False], "a human record added to the edge lifts the flag; a signalling edge is never flagged"
    assert animal_only_evidence_by_icite(evidence).tolist() == [False, True, True, False, False], "the general rule, reported and not applied"
    evidence[NONHUMAN_ONLY_EVIDENCE_COLUMN] = flags
    evidence[FACTOR_BELOW_DETECTION_COLUMN] = [False, True, False, False, False]
    tiers = read_edge_tiers()
    gated, probability, strength = edge_priors(evidence, tiers)
    lowered, nonhuman = tiers[("transcription", FACTOR_BELOW_DETECTION_KIND)], tiers[("transcription", NONHUMAN_ONLY_EVIDENCE_KIND)]
    assert probability[0] == pytest.approx(nonhuman.prior_probability) and strength[0] == pytest.approx(nonhuman.unit_strength * float(tempered(2)))
    assert probability[1] == pytest.approx(lowered.prior_probability), "factor_below_detection wins when both hold"
    assert probability[2] == pytest.approx(tiers[("transcription", "curated")].prior_probability) and probability[4] == pytest.approx(tiers[("signalling", "curated")].prior_probability)
    assert nonhuman.prior_probability == pytest.approx(0.5) and lowered.prior_probability < nonhuman.prior_probability < tiers[("transcription", "curated")].prior_probability
    assert curated_edge_labels(evidence).tolist() == [False, False, False, True, True], "the ALX3 to INS edge, two records one scored human, would otherwise be a label"
    summary = summarise(evidence, gated, probability, strength)
    assert summary[NONHUMAN_ONLY_EVIDENCE_COLUMN]["edges"] == 2 and summary[NONHUMAN_ONLY_EVIDENCE_COLUMN]["edges_every_record_animal_only_by_icite"] == 2
    assert read_curated_edge_species()[("ALX3", "INS", "regulates_transcription_of")] == {"16825292", "21104068"}, "the committed table"


def test_a_curated_source_naming_several_pubmed_ids_under_one_prefix_is_refused() -> None:
    """CURATED_PMID reads one id per PMID prefix, which is how every curated source in configs/ writes them. A list
    under one prefix would lose its second and later ids, and the number is a record count, so the loss would be a
    silent undercount. The pattern is not widened to accept lists, because "PMID 12345678, 2005" cannot be told
    from a list, so the list form raises instead."""
    import pytest

    from mechanistic_pathway_learning.graph.edge_evidence import curated_pubmed_ids

    assert curated_pubmed_ids("PMID 12345678") == {"12345678"}
    assert curated_pubmed_ids("PMID:10377254), and the rest") == {"10377254"}
    assert curated_pubmed_ids("PMID 12345678; PMID 23456789") == {"12345678", "23456789"}
    assert curated_pubmed_ids("no identifier here") == set()
    for listed in ("PMID 12345678, 23456789", "PMIDs 12345678; 23456789", "PMID: 12345678 , 23456789"):
        with pytest.raises(ValueError, match="lists several PubMed ids"):
            curated_pubmed_ids(listed)


def test_every_curated_source_in_the_configs_parses() -> None:
    """The guard above must not fire on the configs as they stand; it is for a form a future curator might write."""
    import csv
    import glob

    from mechanistic_pathway_learning.graph.edge_evidence import curated_pubmed_ids

    checked = 0
    for path in sorted(glob.glob("configs/*.csv")):
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                source = " ".join(str(value) for value in row.values() if value)
                if "PMID" in source:
                    curated_pubmed_ids(source)
                    checked += 1
    assert checked > 100, f"only {checked} curated sources naming a PMID were checked"
