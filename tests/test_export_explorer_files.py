"""experiments/export_explorer_files.py, which writes the graph explorer's CSV files: the relation codes split a
relation that carries both signs, the constants table covers every mixed-cation pore class the code defines, places
ion rows on a metabolite and its neuronal pool, and says whether the graph carries a pore's weight, and an OmniPath edge
is shown only when a resource behind it is under an open licence."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph import membrane_potential

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SPECIFICATION = importlib.util.spec_from_file_location("export_explorer_files", REPOSITORY_ROOT / "experiments" / "export_explorer_files.py")
EXPORT = importlib.util.module_from_spec(SPECIFICATION)
SPECIFICATION.loader.exec_module(EXPORT)
WORDING = pd.read_csv(REPOSITORY_ROOT / "configs" / "explorer_constants_wording.csv", dtype=str, keep_default_na=False)


def test_the_wording_names_a_permeability_source_for_every_pore_class():
    worded_classes = set(WORDING.loc[(WORDING["scope"] == "pore") & (WORDING["key"] != ""), "key"])
    assert worded_classes == set(membrane_potential.MIXED_PORE_PERMEABILITIES)


def test_a_relation_with_both_signs_is_split_and_transcription_keeps_its_codes():
    edges = pd.DataFrame({
        "relation_type": ["driving_force", "driving_force", "regulates_transcription_of", "regulates_transcription_of", "binds"],
        "sign": [1.0, -1.0, 1.0, -1.0, 1.0],
    })
    codes = EXPORT.relation_codes(edges)
    assert codes[("driving_force", 1.0)][0] == "Df+" and codes[("driving_force", -1.0)][0] == "Df-"
    assert codes[("regulates_transcription_of", 1.0)][0] == "T+" and codes[("regulates_transcription_of", -1.0)][0] == "T-"
    assert codes[("binds", 1.0)][0] == "B"


def test_constants_are_placed_and_a_pore_weight_is_checked_against_the_graph():
    nodes = pd.DataFrame({
        "node_id": ["MAM02519c", "NEURON_MAM02519c", "GENE:SCN1A", "PROTEIN:NALCN", "VM_c"],
        "node_type": ["metabolite", "metabolite", "gene", "protein", "membrane_potential"],
        "gene_symbol": [None, None, "SCN1A", "NALCN", None],
    })
    row_of_node = {node_id: i for i, node_id in enumerate(nodes["node_id"])}
    nav_weight = membrane_potential.mixed_pore_weight_millivolts(membrane_potential.MIXED_PORE_PERMEABILITIES["Nav"])
    edges = pd.DataFrame({"source_id": ["RCT_1"], "target_id": ["VM_c"], "relation_type": ["driving_force"], "weight": [nav_weight]})
    table, notes = EXPORT.export_constants(nodes, edges, row_of_node, WORDING, "test")

    assert (table["applies_to"] == "global").sum() == (WORDING["scope"] == "global").sum()
    assert table["applies_to"].str.startswith("comp:").sum() == (WORDING["scope"] == "comp").sum()
    sodium_rows = (WORDING["scope"] == "ion") & (WORDING["key"] == "MAM02519c")
    for node_id in ("MAM02519c", "NEURON_MAM02519c"):
        assert (table["i"] == row_of_node[node_id]).sum() == sodium_rows.sum()
    weight_rows = table[table["constant"] == "Conductance edge weight into the membrane potential"].set_index("i")
    assert "the weight of a driving_force edge into VM_c in test" in weight_rows.loc[row_of_node["GENE:SCN1A"], "source"]
    assert "no driving_force edge into VM_c in test carries it" in weight_rows.loc[row_of_node["PROTEIN:NALCN"], "source"]
    assert any("MAM" in note for note in notes)  # the other ions' metabolites are not in this graph, and say so


def test_only_open_licences_let_an_omnipath_resource_be_shown():
    record = lambda name, purpose="commercial", sharing="free": {"license": {"name": name, "purpose": purpose, "sharing": sharing}}
    assert EXPORT.redistributable_omnipath_licence(record("CC BY 4.0"))[0]
    assert EXPORT.redistributable_omnipath_licence(record("CC BY-NC-SA 3.0", "academic", "alike"))[0]
    assert EXPORT.redistributable_omnipath_licence(record("GPLv3", sharing="alike"))[0]
    assert not EXPORT.redistributable_omnipath_licence(record("CC BY-ND 3.0", sharing="noderiv"))[0]
    assert not EXPORT.redistributable_omnipath_licence(record("CC BY-NC-ND 3.0", "nonprofit"))[0]
    assert not EXPORT.redistributable_omnipath_licence(record("HPRD", "academic"))[0]
    assert not EXPORT.redistributable_omnipath_licence(None)[0]


def test_an_omnipath_edge_is_kept_when_one_of_its_resources_is_open(tmp_path, monkeypatch):
    (tmp_path / "interactions.tsv").write_text(
        "source_genesymbol\ttarget_genesymbol\tsources\n"
        "A\tB\tSIGNOR;HPRD\n"       # an open resource beside a closed one: kept
        "C\tD_E\tHPRD\n"            # a complex target, closed only: both member edges left out
        "H4C9\tF\tDIP\n"            # a protein node standing for two genes, no derivatives: left out
        "G\tF\tIntAct\n")           # written G to F, drawn as a binds edge F to G: kept
    (tmp_path / "small.tsv").write_text("source\ttarget_genesymbol\tsources\n123\tB\tCancerDrugsDB\n")
    monkeypatch.setattr(EXPORT, "read_human_gem_metabolites",
                        lambda path, **options: pd.DataFrame({"mets": ["MAM1e"], "metPubChemID": ["123"]}))
    edges = pd.DataFrame({
        "source_id": ["PROTEIN:A", "PROTEIN:C", "PROTEIN:C", "PROTEIN:H4C14", "PROTEIN:F", "MAM1e", "PROTEIN:A", "RCT_1"],
        "target_id": ["PROTEIN:B", "PROTEIN:D", "PROTEIN:E", "PROTEIN:F", "PROTEIN:G", "PROTEIN:B", "PROTEIN:Z", "MAM1e"],
        "relation_type": ["activates", "inhibits", "inhibits", "binds", "binds", "binds", "activates", "substrate_of"],
        "evidence_source": ["OmniPath"] * 5 + ["OmniPath small_molecule_protein", "OmniPath", "Human-GEM"],
    })
    gene_to_protein = pd.DataFrame({"gene_node_id": ["GENE:H4C9", "GENE:H4C14"], "protein_node_id": ["PROTEIN:H4C14"] * 2})
    resources = EXPORT.omnipath_edge_resources(edges, gene_to_protein, tmp_path / "interactions.tsv", tmp_path / "small.tsv", tmp_path / "metabolites.tsv")
    licences = {"SIGNOR": {"license": {"name": "CC BY 4.0", "purpose": "commercial", "sharing": "free"}},
                "IntAct": {"license": {"name": "CC BY 4.0", "purpose": "commercial", "sharing": "free"}},
                "HPRD": {"license": {"name": "HPRD", "purpose": "academic", "sharing": "free"}},
                "DIP": {"license": {"name": "CC BY-ND 3.0", "purpose": "commercial", "sharing": "noderiv"}},
                "CancerDrugsDB": {"license": {"name": "Unspecified NC-SA", "purpose": "academic", "sharing": "alike"}}}
    keep, report = EXPORT.omnipath_redistribution_mask(resources, licences)

    assert keep.tolist() == [True, False, False, False, True, False, False, True]
    assert report["omnipath_edges"] == 7 and report["left_out"] == 5 and report["left_out_resources_not_found"] == 1
    assert report["left_out_by_resource"]["HPRD"]["edges"] == 2
    assert report["left_out_by_resource"]["DIP"]["edges"] == 1 and report["left_out_by_resource"]["CancerDrugsDB"]["edges"] == 1


def test_a_refused_resource_is_not_named_beside_an_edge_and_its_paper_is_not_carried(tmp_path, monkeypatch):
    """The explorer shows the resources and papers behind an edge (the owner, 24 December 2026).

    An OmniPath edge is kept when ONE of its resources is open, so a kept edge can still carry resources the licence
    gate refused. Naming those, or citing the papers only they cite, would publish exactly what the gate withholds."""
    from mechanistic_pathway_learning.graph.edge_evidence import pmids_of
    (tmp_path / "interactions.tsv").write_text(
        "source_genesymbol\ttarget_genesymbol\tsources\treferences\n"
        "A\tB\tSIGNOR;HPRD\tSIGNOR:111;HPRD:222\n")
    (tmp_path / "small.tsv").write_text("source\ttarget_genesymbol\tsources\n123\tB\tSIGNOR\n")
    monkeypatch.setattr(EXPORT, "read_human_gem_metabolites",
                        lambda path, **options: pd.DataFrame({"mets": ["MAM1e"], "metPubChemID": ["123"]}))
    edges = pd.DataFrame({"source_id": ["PROTEIN:A"], "target_id": ["PROTEIN:B"],
                          "relation_type": ["activates"], "sign": [1], "evidence_source": ["OmniPath"]})
    files = (tmp_path / "interactions.tsv", tmp_path / "small.tsv", tmp_path / "metabolites.tsv")
    resources = EXPORT.omnipath_edge_resources(edges, None, *files)
    references = EXPORT.omnipath_edge_resources(edges, None, *files, column="references")
    licences = {"SIGNOR": {"license": {"name": "CC BY 4.0", "purpose": "commercial", "sharing": "free"}},
                "HPRD": {"license": {"name": "HPRD", "purpose": "academic", "sharing": "free"}}}
    keep, report = EXPORT.omnipath_redistribution_mask(resources, licences)

    assert keep.tolist() == [True]  # kept, because SIGNOR is open
    allowed = set(report["redistributable_resources"])
    assert allowed == {"SIGNOR"}
    assert resources[0] & allowed == {"SIGNOR"}, "the refused resource must not be named"
    kept_ids, excluded_ids = pmids_of("; ".join(sorted(references[0])), tuple(sorted(resources[0] - allowed)))
    assert kept_ids == {"111"} and excluded_ids == {"222"}, "only the open resource's paper is carried"

    table, _ = EXPORT.export_edges(edges, {"PROTEIN:A": 0, "PROTEIN:B": 1}, [resources[0] & allowed], [kept_ids])
    assert table["res"].tolist() == ["SIGNOR"] and table["pmid"].tolist() == ["111"]


def test_an_omnipath_file_without_a_references_column_still_exports(tmp_path, monkeypatch):
    """A download made before references were asked for loses the links, not the page."""
    (tmp_path / "interactions.tsv").write_text("source_genesymbol\ttarget_genesymbol\tsources\nA\tB\tSIGNOR\n")
    (tmp_path / "small.tsv").write_text("source\ttarget_genesymbol\tsources\n123\tB\tSIGNOR\n")
    monkeypatch.setattr(EXPORT, "read_human_gem_metabolites",
                        lambda path, **options: pd.DataFrame({"mets": ["MAM1e"], "metPubChemID": ["123"]}))
    edges = pd.DataFrame({"source_id": ["PROTEIN:A"], "target_id": ["PROTEIN:B"],
                          "relation_type": ["activates"], "sign": [1], "evidence_source": ["OmniPath"]})
    references = EXPORT.omnipath_edge_resources(edges, None, tmp_path / "interactions.tsv", tmp_path / "small.tsv",
                                                tmp_path / "metabolites.tsv", column="references")
    assert references == [set()]
