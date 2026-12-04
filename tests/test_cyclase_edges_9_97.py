"""Decision 9.97, ruled 8 November 2026: the G-protein-to-adenylyl-cyclase edges.

What the row rules and what is built here:
- GNG2 into ADCY5, which OmniPath states as inhibition, becomes a conditional stimulation (the owner: "Why not change
  the edge to stimulate instead?"), in the G beta gamma class of Q2, typed as a relation of its own whose per-channel
  gain learns the weight (option C: "Option c"). build_physiology_graph.G_BETA_GAMMA_STIMULATION_RULED_EDGES and
  G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION.
- G beta gamma's inhibition of AC1, AC3 and AC8 stays plain inhibits at full weight: not retyped.
- All 63 G-alpha-to-cyclase edges are kept, each with an evidence status (configs/g_protein_cyclase_edge_evidence.csv,
  from docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md): 23 supported, 6 contradicted, 1 unresolved,
  1 weakly sourced, 32 unsourced. The status enters the edge evidence of 9.57 as a family of its own
  (graph/edge_evidence.py), the unsourced edges at the measured precision 12 of 18.

What is not built, because the row leaves it to the owner: the tier values of the status family other than the
unsourced probability, and any G beta gamma edge the source does not state (into ADCY3, ADCY4 or ADCY8), and the sign
of the other G beta gamma edges OmniPath states as inhibition of AC5 or AC6 (the ruling names GNG2 into ADCY5 alone).
"""
import csv
import inspect
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from mechanistic_pathway_learning.graph import build_physiology_graph as builder
from mechanistic_pathway_learning.graph.build_physiology_graph import (
    ADENYLYL_CYCLASE_SYMBOLS,
    COUPLING_RELATIONS,
    G_ALPHA_GENE_SYMBOLS,
    G_ALPHA_REGULATES_EFFECTOR_RELATION,
    G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION,
    G_BETA_GAMMA_CONDITIONALLY_STIMULATED_CYCLASES,
    G_BETA_GAMMA_GENE_SYMBOLS,
    G_BETA_GAMMA_STIMULATION_RULED_EDGES,
    RELATION_TYPES,
    TYPED_G_PROTEIN_RELATIONS,
    build_signaling_layer,
    load_admitted_receptor_g_alpha_coupling,
    load_curated_edge_sign_overrides,
    load_receptor_g_alpha_transducer_roles,
    typed_coupling_relation,
)
from mechanistic_pathway_learning.graph.edge_evidence import (
    CYCLASE_EVIDENCE_FAMILY,
    CYCLASE_EVIDENCE_STATUS_COLUMN,
    CYCLASE_EVIDENCE_STATUSES,
    DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH,
    DEFAULT_TIERS_PATH,
    EdgeTier,
    UNSOURCED_CYCLASE_EDGE_PRECISION,
    curated_edge_labels,
    cyclase_evidence_status,
    edge_priors,
    read_cyclase_edge_evidence,
    read_edge_tiers,
    summarise,
    tier_of_edge,
)

HGNC_PATH = Path("data/raw/hgnc/hgnc_complete_set.txt")
OMNIPATH_INTERACTIONS_PATH = Path("data/raw/omnipath/omnipath_interactions.tsv")
ADMITTED_COUPLING_PATH = Path("configs/admitted_receptor_g_alpha_coupling.csv")
CURATED_OVERRIDES_PATH = Path("configs/curated_edge_sign_overrides.csv")
G_ALPHA_INTO_CYCLASES = ("GNAS", "GNAL", "GNAI1", "GNAI2", "GNAI3", "GNAO1", "GNAZ")
FIELDS = ["source_genesymbol", "target_genesymbol", "is_stimulation", "is_inhibition", "consensus_stimulation", "consensus_inhibition"]


def write_interactions(path: Path, rows) -> Path:
    """OmniPath-format rows (source, target, 'activates' | 'inhibits' | 'binds')."""
    flags = {"activates": ("True", "False"), "inhibits": ("False", "True"), "binds": ("False", "False")}
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=FIELDS)
        writer.writeheader()
        for source, target, relation in rows:
            stimulation, inhibition = flags[relation]
            writer.writerow({"source_genesymbol": source, "target_genesymbol": target, "is_stimulation": stimulation, "is_inhibition": inhibition,
                             "consensus_stimulation": stimulation, "consensus_inhibition": inhibition})
    return path


def relation_of(edges: pd.DataFrame) -> dict[tuple[str, str], tuple[str, float]]:
    return {(row.source_id.removeprefix("GENE:"), row.target_id.removeprefix("GENE:")): (row.relation_type, row.sign) for row in edges.itertuples()}


# --- the relation type ----------------------------------------------------------------------------------------------

def test_the_conditional_stimulation_is_appended_after_the_coupling_types():
    """Appended, so every relation before it keeps its index (the derived graphs' relations move one place, as 9.86's did)."""
    assert RELATION_TYPES.index("targets") == 7
    assert RELATION_TYPES[8:11] == list(COUPLING_RELATIONS)
    assert RELATION_TYPES[11] == G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION
    assert RELATION_TYPES[8:] == list(TYPED_G_PROTEIN_RELATIONS)
    assert len(RELATION_TYPES) == len(set(RELATION_TYPES))


def test_the_new_relation_is_neither_factorised_nor_a_conjunction():
    """Amendment item 8 names nine factorised relations, so a new relation owns a diagonal gain only, as 9.86's types do,
    and changes no registered value; option C gives it a learned gain and no conjunction."""
    from experiments.run_main_model import REGISTERED_FACTORISED_RELATIONS
    from mechanistic_pathway_learning.models.relational_message_passing_encoder import DEFAULT_CONJUNCTION_RELATIONS

    assert G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION not in REGISTERED_FACTORISED_RELATIONS
    assert G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION not in DEFAULT_CONJUNCTION_RELATIONS


@pytest.mark.skipif(not HGNC_PATH.exists(), reason="the HGNC table is a raw download (scripts/fetch_raw_sources.sh)")
def test_the_beta_gamma_genes_are_hgnc_s_beta_and_gamma_groups():
    table = pd.read_csv(HGNC_PATH, sep="\t", usecols=["symbol", "gene_group_id", "locus_group"], dtype=str, keep_default_na=False)
    in_groups = table.gene_group_id.str.split("|").apply(lambda ids: "1430" in ids or "1432" in ids)
    assert set(table.loc[in_groups & table.locus_group.eq("protein-coding gene"), "symbol"]) == set(G_BETA_GAMMA_GENE_SYMBOLS)


def test_a_positive_beta_gamma_edge_into_ac2_4_5_or_6_is_the_conditional_stimulation_and_inhibition_stays_inhibits():
    roles, annotated = {}, set()
    for cyclase in ("ADCY2", "ADCY4", "ADCY5", "ADCY6"):
        assert typed_coupling_relation("GNB2", cyclase, "activates", 1.0, roles, annotated) == G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION
    assert typed_coupling_relation("GNG2", "ADCY5", "activates", 1.0, roles, annotated) == G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION
    for cyclase in ("ADCY1", "ADCY3", "ADCY8"):  # no Gs condition: plain inhibits at full weight
        assert typed_coupling_relation("GNB1", cyclase, "inhibits", -1.0, roles, annotated) == "inhibits"
    assert typed_coupling_relation("GNB5", "ADCY5", "inhibits", -1.0, roles, annotated) == "inhibits", "not ruled: left as the source states it"
    assert typed_coupling_relation("GNB1", "ADCY7", "activates", 1.0, roles, annotated) == "activates", "AC7 is outside the class (the owner's to add)"
    assert typed_coupling_relation("GNB2", "ADCY2", "binds", 0.0, roles, annotated) == "binds"
    assert typed_coupling_relation("GNB1", "PLCB2", "activates", 1.0, roles, annotated) == "activates", "only the cyclases"
    assert G_BETA_GAMMA_CONDITIONALLY_STIMULATED_CYCLASES <= ADENYLYL_CYCLASE_SYMBOLS
    assert not G_BETA_GAMMA_GENE_SYMBOLS & G_ALPHA_GENE_SYMBOLS


# --- GNG2 into ADCY5 ------------------------------------------------------------------------------------------------

def test_the_ruling_names_gng2_into_adcy5_as_the_source_states_it():
    assert G_BETA_GAMMA_STIMULATION_RULED_EDGES == {("GNG2", "ADCY5"): ("inhibits", -1.0)}


def test_the_built_layer_writes_gng2_into_adcy5_as_the_conditional_stimulation(tmp_path):
    interactions = write_interactions(tmp_path / "interactions.tsv", [
        ("GNB1_GNG2", "ADCY5", "inhibits"), ("GNB2", "ADCY2", "activates"), ("GNB1", "ADCY1", "inhibits"), ("GNAS", "ADCY5", "activates")])
    nodes = pd.DataFrame([{"node_id": "GENE:GNAS", "node_type": "gene", "gene_symbol": "GNAS"}])

    _, typed, counts = build_signaling_layer(nodes, interactions, typed_coupling_relations=True,
                                             g_beta_gamma_stimulation_ruled_edges=G_BETA_GAMMA_STIMULATION_RULED_EDGES)
    _, ablated, _ = build_signaling_layer(nodes, interactions, g_beta_gamma_stimulation_ruled_edges=G_BETA_GAMMA_STIMULATION_RULED_EDGES)
    _, unchanged, _ = build_signaling_layer(nodes, interactions)

    built = relation_of(typed)
    assert built[("GNG2", "ADCY5")] == (G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION, 1.0)
    assert built[("GNB1", "ADCY5")] == ("inhibits", -1.0), "the complex's other member is not named by the ruling"
    assert built[("GNB2", "ADCY2")] == (G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION, 1.0)
    assert built[("GNB1", "ADCY1")] == ("inhibits", -1.0)
    assert built[("GNAS", "ADCY5")] == (G_ALPHA_REGULATES_EFFECTOR_RELATION, 1.0)
    assert counts["g_beta_gamma_edges_made_stimulatory"] == 1
    assert counts[f"edges_typed_{G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION}"] == 2
    assert counts["g_beta_gamma_ruled_edges_never_matched"] == 0
    # the ablation of the edge types keeps the ruling's sign, as activates
    assert relation_of(ablated)[("GNG2", "ADCY5")] == ("activates", 1.0)
    assert set(ablated.relation_type) <= {"activates", "inhibits"}
    # a caller that names neither builds the layer it always built
    assert relation_of(unchanged)[("GNG2", "ADCY5")] == ("inhibits", -1.0)


def test_a_ruled_edge_the_source_states_otherwise_is_skipped_and_counted(tmp_path):
    nodes = pd.DataFrame([{"node_id": "GENE:GNG2", "node_type": "gene", "gene_symbol": "GNG2"}])
    unsigned = write_interactions(tmp_path / "unsigned.tsv", [("GNG2", "ADCY5", "binds")])
    _, edges, counts = build_signaling_layer(nodes, unsigned, typed_coupling_relations=True,
                                             g_beta_gamma_stimulation_ruled_edges=G_BETA_GAMMA_STIMULATION_RULED_EDGES)
    assert relation_of(edges)[("GNG2", "ADCY5")] == ("binds", 0.0)
    assert counts["g_beta_gamma_ruled_edges_skipped_because_the_source_no_longer_agrees"] == 1
    assert counts["g_beta_gamma_ruled_edges_never_matched"] == 1
    absent = write_interactions(tmp_path / "absent.tsv", [("GNB2", "ADCY2", "activates")])
    _, _, counts = build_signaling_layer(nodes, absent, g_beta_gamma_stimulation_ruled_edges=G_BETA_GAMMA_STIMULATION_RULED_EDGES)
    assert counts["g_beta_gamma_ruled_edges_never_matched"] == 1


class StopAfterTheSignallingLayer(Exception):
    pass


def test_the_graph_build_passes_the_ruled_edges_and_the_edge_types(tmp_path, monkeypatch):
    """build_physiology_graph is what scripts/rebuild_data_layer.sh runs for the base graph, so the ruling has to reach
    build_signaling_layer from there and not only from a caller that names it."""
    captured = {}

    def capture(nodes, interactions_path, **keywords):
        captured.update(keywords)
        raise StopAfterTheSignallingLayer

    monkeypatch.setattr(builder, "load_human_gem", lambda model_path: None)
    monkeypatch.setattr(builder, "build_metabolic_layer", lambda model, symbols, yaml_path: (pd.DataFrame(), pd.DataFrame()))
    monkeypatch.setattr(builder, "gene_symbols_from_table", lambda path: {})
    monkeypatch.setattr(builder, "build_signaling_layer", capture)
    interactions = write_interactions(tmp_path / "interactions.tsv", [("GNB2", "ADCY2", "activates")])
    with pytest.raises(StopAfterTheSignallingLayer):
        builder.build_physiology_graph(tmp_path / "model.xml", tmp_path / "graph", signaling_interactions_path=interactions)
    assert captured["g_beta_gamma_stimulation_ruled_edges"] == G_BETA_GAMMA_STIMULATION_RULED_EDGES
    assert captured["typed_coupling_relations"] is True
    assert inspect.signature(builder.build_physiology_graph).parameters["typed_coupling_relations"].default is True


# --- the evidence status table --------------------------------------------------------------------------------------

def test_the_status_table_covers_the_63_edges_with_the_ruled_counts():
    statuses = read_cyclase_edge_evidence(DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH)
    assert set(statuses) == {(g_alpha, f"ADCY{number}") for g_alpha in G_ALPHA_INTO_CYCLASES for number in range(1, 10)}
    counts = {status: sum(1 for value in statuses.values() if value == status) for status in CYCLASE_EVIDENCE_STATUSES}
    assert counts == {"supported": 23, "contradicted": 6, "unresolved": 1, "weakly_sourced": 1, "unsourced": 32}
    assert {pair for pair, status in statuses.items() if status == "contradicted"} == {
        ("GNAI1", "ADCY2"), ("GNAI2", "ADCY2"), ("GNAI3", "ADCY2"), ("GNAO1", "ADCY2"), ("GNAO1", "ADCY5"), ("GNAO1", "ADCY6")}
    assert {pair for pair, status in statuses.items() if status == "unresolved"} == {("GNAZ", "ADCY6")}
    assert {pair for pair, status in statuses.items() if status == "weakly_sourced"} == {("GNAI2", "ADCY3")}
    assert {pair for pair, status in statuses.items() if status == "supported" and pair[0] == "GNAL"} == {("GNAL", "ADCY3"), ("GNAL", "ADCY5")}
    assert all(statuses[("GNAS", f"ADCY{number}")] == "supported" for number in range(1, 10))


def test_each_sourced_row_names_its_sources_and_each_unsourced_row_names_none():
    """CLAUDE.md: each curated row names its sources."""
    with open(DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["evidence_status"] == "unsourced":
                assert row["sources"] == "", row
            else:
                assert "PMID " in row["sources"], row
            assert row["note"], row


def test_a_status_outside_the_family_or_a_pair_named_twice_is_refused(tmp_path):
    header = "g_protein_symbol,cyclase_symbol,evidence_status,sources,note\n"
    (tmp_path / "unknown.csv").write_text(header + "GNAS,ADCY1,probable,,x\n", encoding="utf-8")
    with pytest.raises(ValueError, match="evidence_status"):
        read_cyclase_edge_evidence(tmp_path / "unknown.csv")
    (tmp_path / "twice.csv").write_text(header + "GNAS,ADCY1,supported,PMID 1,x\nGNAS,ADCY1,unsourced,,x\n", encoding="utf-8")
    with pytest.raises(ValueError, match="twice"):
        read_cyclase_edge_evidence(tmp_path / "twice.csv")


def test_the_tier_table_holds_no_value_the_ruling_did_not_give():
    """On 4 December 2026 the tier table holds no g_protein_cyclase row: the ruling sets the unsourced probability alone.
    Once the owner sets the rows, each is a status of the family and the unsourced row carries the measured precision."""
    tiers = read_edge_tiers(DEFAULT_TIERS_PATH)
    for (family, kind), tier in tiers.items():
        if family != CYCLASE_EVIDENCE_FAMILY:
            continue
        assert kind in CYCLASE_EVIDENCE_STATUSES, kind
        if kind == "unsourced":
            assert tier.prior_probability == pytest.approx(UNSOURCED_CYCLASE_EDGE_PRECISION, abs=0.005)
    assert UNSOURCED_CYCLASE_EDGE_PRECISION == pytest.approx(12 / 18)


# --- the status in the edge evidence --------------------------------------------------------------------------------

def evidence_rows() -> pd.DataFrame:
    rows = [("signalling", "curated", 3, "GENE:GNAO1", "GENE:ADCY5", G_ALPHA_REGULATES_EFFECTOR_RELATION),
            ("signalling", "curated", 3, "PROTEIN:GNAS:P63092", "PROTEIN:ADCY9", G_ALPHA_REGULATES_EFFECTOR_RELATION),
            ("signalling", "curated", 2, "GENE:GNAI1", "GENE:ADCY8", "inhibits"),  # the ablation of 9.86 types
            ("signalling", "curated", 2, "GENE:GNAS", "GENE:ADCY1", "binds"),  # another claim: no status
            ("other", "none", 0, "GENE:GNAO1", "GENE:ADCY5", "inhibits"),  # not an OmniPath edge: no status
            ("signalling", "curated", 2, "GENE:GNAS", "GENE:PDE4B", "activates")]
    return pd.DataFrame([{"family": family, "kind": kind, "records": records, "contested": False, "pubmed_ids": "1;2" if records else "",
                          "resources": "", "source_id": source, "target_id": target, "relation_type": relation, "human_records": 2}
                         for family, kind, records, source, target, relation in rows])


def test_the_status_is_carried_on_the_signalling_edges_of_a_named_pair():
    evidence = evidence_rows()
    status = cyclase_evidence_status(evidence, read_cyclase_edge_evidence(DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH))
    assert list(status) == ["contradicted", "supported", "unsourced", "", "", ""]
    assert list(cyclase_evidence_status(evidence, {})) == [""] * len(evidence)


def test_a_status_takes_its_family_tier_only_where_the_tier_table_has_it_and_is_never_a_label():
    evidence = evidence_rows()
    evidence[CYCLASE_EVIDENCE_STATUS_COLUMN] = cyclase_evidence_status(evidence, read_cyclase_edge_evidence(DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH))
    signalling = EdgeTier("signalling", "curated", 0.9, 1.0)
    without_family = {("signalling", "curated"): signalling}
    with_family = {**without_family, (CYCLASE_EVIDENCE_FAMILY, "unsourced"): EdgeTier(CYCLASE_EVIDENCE_FAMILY, "unsourced", 12 / 18, 0.5),
                   (CYCLASE_EVIDENCE_FAMILY, "contradicted"): EdgeTier(CYCLASE_EVIDENCE_FAMILY, "contradicted", 0.2, 0.5)}
    rows = list(evidence.itertuples(index=False))
    assert [tier_of_edge(row, without_family) for row in rows] == [signalling, signalling, signalling, signalling, None, signalling]
    taken = [tier_of_edge(row, with_family) for row in rows]
    assert taken[0].kind == "contradicted" and taken[2].kind == "unsourced"
    assert taken[1] is signalling, "a status without a row of its own keeps its kind's tier"
    assert taken[5] is signalling
    gated, probability, _ = edge_priors(evidence, with_family)
    assert gated[[0, 1, 2, 5]].all() and not gated[4]
    assert probability[0] == pytest.approx(0.2) and probability[2] == pytest.approx(12 / 18) and probability[1] == pytest.approx(0.9)
    labels = curated_edge_labels(evidence)
    assert not labels[[0, 1, 2]].any(), "an edge in the status family is never taken as known"
    assert labels[5], "an edge outside the family is a label as before"
    summary = summarise(evidence, gated, probability, np.ones(len(evidence)))[CYCLASE_EVIDENCE_STATUS_COLUMN]
    assert summary["contradicted"]["edges"] == 1 and summary["supported"]["edges"] == 1 and summary["unsourced"]["edges"] == 1


def test_a_table_built_before_the_decision_reads_as_no_status():
    evidence = evidence_rows()
    assert curated_edge_labels(evidence)[[0, 1, 2, 5]].all()
    assert CYCLASE_EVIDENCE_STATUS_COLUMN in summarise(evidence, np.zeros(len(evidence), bool), np.full(len(evidence), np.nan), np.zeros(len(evidence)))


# --- on the pinned OmniPath download ----------------------------------------------------------------------------------

@pytest.mark.skipif(not OMNIPATH_INTERACTIONS_PATH.exists(), reason="the pinned OmniPath download is not present")
def test_on_the_pinned_download_the_cyclase_edges_are_the_ones_the_ruling_and_the_status_table_name():
    """A refresh of OmniPath that adds, drops or re-signs a G protein edge into a cyclase fails here, so the change is
    read against decision 9.97 before it is built. Measured on 4 December 2026 on the download of 23 November 2026:
    63 G-alpha-to-cyclase edges, and ten G beta gamma ones, two of them the conditional stimulation."""
    nodes = pd.DataFrame(columns=["node_id", "node_type", "display_name", "gene_symbol", "in_metabolic_layer", "degree"])
    _, edges, counts = build_signaling_layer(
        nodes, OMNIPATH_INTERACTIONS_PATH, curated_sign_overrides=load_curated_edge_sign_overrides(CURATED_OVERRIDES_PATH),
        admitted_receptor_g_alpha_coupling=load_admitted_receptor_g_alpha_coupling(ADMITTED_COUPLING_PATH),
        transducer_role_of_pair=load_receptor_g_alpha_transducer_roles(ADMITTED_COUPLING_PATH), typed_coupling_relations=True,
        g_beta_gamma_stimulation_ruled_edges=G_BETA_GAMMA_STIMULATION_RULED_EDGES)
    signed = edges[edges.sign != 0.0]  # a pair can also carry a binds edge (GNAI2 and ADCY1 do), which is another claim
    effector = signed[signed.relation_type == G_ALPHA_REGULATES_EFFECTOR_RELATION]
    statuses = read_cyclase_edge_evidence(DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH)
    effector_pairs = list(zip(effector.source_id.str.removeprefix("GENE:"), effector.target_id.str.removeprefix("GENE:")))
    assert len(effector_pairs) == len(set(effector_pairs)) == 63
    assert set(effector_pairs) == set(statuses), "a G-alpha-to-cyclase edge without a status, or a status without its edge"
    assert all(sign == (1.0 if g_alpha in ("GNAS", "GNAL") else -1.0) for (g_alpha, _), sign in zip(effector_pairs, effector.sign))
    source, target = signed.source_id.str.removeprefix("GENE:"), signed.target_id.str.removeprefix("GENE:")
    into_cyclase = signed[source.isin(G_BETA_GAMMA_GENE_SYMBOLS) & target.isin(ADENYLYL_CYCLASE_SYMBOLS)]
    beta_gamma = relation_of(into_cyclase)
    assert len(beta_gamma) == len(into_cyclase), "one signed edge per G beta gamma and cyclase pair"
    stimulation = (G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION, 1.0)
    assert beta_gamma == {("GNG2", "ADCY5"): stimulation, ("GNB2", "ADCY2"): stimulation,
                          **{pair: ("inhibits", -1.0) for pair in (("GNB1", "ADCY1"), ("GNB2", "ADCY1"), ("GNB5", "ADCY1"), ("GNGT1", "ADCY1"),
                                                                    ("GNB1", "ADCY5"), ("GNB5", "ADCY5"), ("GNB1", "ADCY6"), ("GNG2", "ADCY6"))}}
    assert counts["g_beta_gamma_edges_made_stimulatory"] >= 1 and counts["g_beta_gamma_ruled_edges_never_matched"] == 0
