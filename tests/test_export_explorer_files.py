"""experiments/export_explorer_files.py, which writes the graph explorer's CSV files: the relation codes split a
relation that carries both signs, and the constants table covers every mixed-cation pore class the code defines, places
ion rows on a metabolite and its neuronal pool, and says whether the graph carries a pore's weight."""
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
