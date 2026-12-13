"""Two read-only measurements owed by amendment item 37 once its builds run, on small synthetic graphs: what enters
VM_c by route (experiments/measure_pool_route_share.py, decision 9.129's figure of 12 November 2026) and the
before-and-after counts of the expression rebuild (experiments/compare_expression_rebuild.py, item 37 rulings draft,
section 8 (c)), with the same script's counts of one build alone (--graph), which scripts/take_item37b_counts.sh takes."""
from __future__ import annotations

import json

import pandas as pd
import pytest

from experiments.compare_expression_rebuild import (compare, flag_changes, gene_value_by_symbol, main as compare_main, pores_and_catalysts,
                                                    single_build_counts, target_site_changes, target_sites)
from experiments.measure_pool_route_share import inputs_of_membrane_potential, main as pool_route_main


def membrane_graph() -> tuple[pd.DataFrame, pd.DataFrame]:
    nodes = pd.DataFrame({"node_id": ["VM_c", "NEURON_MAM02519c", "NEURON_MAM02200c", "MAR_NAV", "MAR_KIR", "GENE:X"],
                          "node_type": ["membrane_potential", "metabolite", "metabolite", "reaction", "reaction", "gene"]})
    edges = pd.DataFrame({"source_id": ["NEURON_MAM02519c", "NEURON_MAM02200c", "MAR_NAV", "MAR_KIR", "GENE:X", "VM_c"],
                          "target_id": ["VM_c", "VM_c", "VM_c", "VM_c", "VM_c", "MAR_NAV"],
                          "relation_type": ["driving_force", "driving_force", "driving_force", "driving_force", "activates", "voltage_gates"],
                          "weight": [1.306, 0.094, 300.0, 385.2, 2.0, 1.0]})
    return edges, nodes


def test_the_pool_share_is_the_pool_edges_weight_over_all_weight_entering_vm_c():
    edges, nodes = membrane_graph()
    result = inputs_of_membrane_potential(edges, nodes)
    assert result["edges_into_VM_c"] == 5 and result["weights_stored"]
    assert result["pool_weight"] == pytest.approx(1.4) and result["total_weight"] == pytest.approx(688.6)
    assert result["pool_share_of_total_weight"] == pytest.approx(1.4 / 688.6)
    assert result["conductance_edges_from_reactions"] == 2 and result["conductance_weight_from_reactions"] == pytest.approx(685.2)
    kinds = {(row["relation_type"], row["source_kind"]): row["edges"] for row in result["by_relation_and_source"]}
    assert kinds == {("activates", "other"): 1, ("driving_force", "neuronal_pool"): 2, ("driving_force", "reaction"): 2}
    unweighted = inputs_of_membrane_potential(edges.drop(columns="weight"), nodes)
    assert not unweighted["weights_stored"] and unweighted["pool_share_of_total_weight"] == pytest.approx(2 / 5)


def test_the_pool_route_script_writes_its_record_outside_data(tmp_path):
    edges, nodes = membrane_graph()
    graph = tmp_path / "graph"
    graph.mkdir()
    edges.to_parquet(graph / "edges.parquet")
    nodes.to_parquet(graph / "nodes.parquet")
    output = tmp_path / "pool_route.json"
    pool_route_main(["--graph-dir", str(graph), "--output", str(output)])
    record = json.loads(output.read_text())
    assert record["pool_share_of_total_weight"] == pytest.approx(1.4 / 688.6) and len(record["inputs_sha256"]) == 2
    assert "not recorded" in record["not_taken"]


def nodes_table(flags: dict[str, object], extra: list[tuple[str, str, str]] = ()) -> pd.DataFrame:
    rows = [(f"GENE:{symbol}", "gene", symbol, flag) for symbol, flag in flags.items()]
    rows += [(node_id, node_type, symbol, False) for node_id, node_type, symbol in extra]
    return pd.DataFrame(rows, columns=["node_id", "node_type", "gene_symbol", "brain_expressed"])


def test_a_gene_flag_change_is_counted_in_each_direction_with_unknown_read_as_not_expressed():
    before = nodes_table({"A": False, "B": True, "C": None, "D": None, "E": True})
    after = nodes_table({"A": True, "B": False, "C": True, "D": False, "F": True})
    result = flag_changes(before, after)
    assert result["turned_expressed"] == ["GENE:A", "GENE:C"] and result["turned_not_expressed"] == ["GENE:B"]
    assert result["unknown_became_known"] == ["GENE:C", "GENE:D"]  # D unknown then not expressed: known, no flag change
    assert result["genes_only_before"] == 1 and result["genes_only_after"] == 1


def built_nodes_table(flags: dict[str, tuple[bool, bool]]) -> pd.DataFrame:
    """Nodes as a built graph stores them (annotate_brain_expression): brain_expressed a boolean, False for a gene in no
    expression table, and the unknown recorded in brain_expression_known; flags maps a symbol to (known, expressed)."""
    rows = [(f"GENE:{symbol}", "gene", symbol, expressed, known) for symbol, (known, expressed) in flags.items()]
    rows.append(("MAR_K", "reaction", None, False, False))
    return pd.DataFrame(rows, columns=["node_id", "node_type", "gene_symbol", "brain_expressed", "brain_expression_known"])


def test_an_unknown_gene_of_a_built_graph_is_read_from_brain_expression_known(tmp_path):
    """A built graph never leaves brain_expressed missing, so reading the unknown from a missing flag alone (the rule
    before 9 December 2026) counted every gene as known and reported 0 unknowns becoming known on any pair of builds."""
    before = built_nodes_table({"A": (True, False), "C": (False, False), "D": (False, False), "E": (True, True)})
    after = built_nodes_table({"A": (True, True), "C": (True, True), "D": (True, False), "E": (False, False)})
    result = flag_changes(before, after)
    assert result["unknown_became_known"] == ["GENE:C", "GENE:D"]
    assert result["turned_expressed"] == ["GENE:A", "GENE:C"] and result["turned_not_expressed"] == ["GENE:E"]
    # and compare() reads the column from the graphs' nodes.parquet
    edges = pd.DataFrame({"source_id": ["MAR_K"], "target_id": ["VM_c"], "relation_type": ["driving_force"]})
    for name, nodes in (("before", before), ("after", after)):
        (tmp_path / name).mkdir()
        nodes.to_parquet(tmp_path / name / "nodes.parquet")
        edges.to_parquet(tmp_path / name / "edges.parquet")
    counts = compare(tmp_path / "before", tmp_path / "after")["genes_whose_flag_changes"]["counts"]
    assert counts == {"turned_expressed": 2, "turned_not_expressed": 1, "unknown_became_known": 2}


def test_pores_are_reactions_with_an_edge_into_vm_c_and_catalysts_the_sources_of_catalysis():
    edges, nodes = membrane_graph()
    edges = pd.concat([edges, pd.DataFrame({"source_id": ["PROTEIN:SCN1A"], "target_id": ["MAR_NAV"], "relation_type": ["catalyzed_by"], "weight": [1.0]})])
    pores, catalysts, into = pores_and_catalysts(edges, nodes)
    assert pores == {"MAR_NAV", "MAR_KIR"} and catalysts == {"PROTEIN:SCN1A"}
    assert into == {"activates from gene": 1, "driving_force from metabolite": 2, "driving_force from reaction": 2}


def test_a_build_whose_conductance_edges_come_from_the_pools_is_not_recorded_as_a_build_with_no_edge():
    """graph_full_neuronal_split_binders_drugs_v5 as built on 12 November 2026, under computed_from_the_pools, has 0 pores
    by this rule: its 6 edges into VM_c are driving_force from metabolite pool nodes, which the breakdown says and the
    pore count alone would not. The registered build since 13 December 2026, pores_and_clamped_pools, gives the next v5
    build conductance edges from reactions as well."""
    edges, nodes = membrane_graph()
    pools_only = edges[~edges.source_id.isin(["MAR_NAV", "MAR_KIR"])]
    pores, _, into = pores_and_catalysts(pools_only, nodes)
    assert pores == set() and into == {"activates from gene": 1, "driving_force from metabolite": 2}


def test_a_target_moves_from_plasma_to_brain_when_its_gene_turns_brain_expressed():
    entries = pd.DataFrame({"perturbation_id": ["D1", "D1", "D2"], "target_node_id": ["PROTEIN:SLC6A4", "PROTEIN:HTR2A", "PROTEIN:HTR2A"]})
    symbols = {"PROTEIN:SLC6A4": "SLC6A4", "PROTEIN:HTR2A": "HTR2A"}
    result = target_site_changes(entries, entries, symbols, symbols, brain_genes_before={"HTR2A"}, brain_genes_after={"SLC6A4"})
    assert result["plasma_to_brain"] == [["D1", "PROTEIN:SLC6A4", "SLC6A4"]]
    assert result["brain_to_plasma"] == [["D1", "PROTEIN:HTR2A", "HTR2A"], ["D2", "PROTEIN:HTR2A", "HTR2A"]]
    assert result["counts"] == {"plasma_to_brain_pairs": 1, "plasma_to_brain_targets": 1, "plasma_to_brain_drugs": 1,
                                "brain_to_plasma_pairs": 2, "brain_to_plasma_drugs": 2}


def test_the_comparison_of_two_builds_reads_their_tables(tmp_path):
    for name, flags in (("before", {"SLC6A4": False, "KCNK1": None}), ("after", {"SLC6A4": True, "KCNK1": True})):
        directory = tmp_path / name
        directory.mkdir()
        nodes = pd.concat([nodes_table(flags, [("PROTEIN:SLC6A4", "protein", "SLC6A4"), ("PROTEIN:KCNK1", "protein", "KCNK1"),
                                               ("MAR_K", "reaction", None), ("VM_c", "membrane_potential", None)])])
        edges = pd.DataFrame({"source_id": ["PROTEIN:KCNK1", "MAR_K"] if name == "after" else ["MAR_K"],
                              "target_id": ["MAR_K", "VM_c"] if name == "after" else ["VM_c"],
                              "relation_type": ["catalyzed_by", "driving_force"] if name == "after" else ["driving_force"]})
        nodes.to_parquet(directory / "nodes.parquet")
        edges.to_parquet(directory / "edges.parquet")
        pd.DataFrame({"perturbation_id": ["CID1"], "drug_node_id": ["DRUG:CID1"], "target_node_id": ["PROTEIN:SLC6A4"], "sign": [-1.0],
                      "magnitude": [1.0]}).to_parquet(directory / "drug_entry_nodes.parquet")
    result = compare(tmp_path / "before", tmp_path / "after")
    assert result["genes_whose_flag_changes"]["counts"] == {"turned_expressed": 2, "turned_not_expressed": 0, "unknown_became_known": 1}
    assert result["catalysts"]["added"] == ["PROTEIN:KCNK1"] and result["pores"]["before"] == result["pores"]["after"] == 1
    assert result["drug_target_sites"]["plasma_to_brain"] == [["CID1", "PROTEIN:SLC6A4", "SLC6A4"]]
    assert result["edges_into_membrane_potential"] == {"before": {"driving_force from reaction": 1}, "after": {"driving_force from reaction": 1}}


def test_a_catalyst_with_no_gene_symbol_is_counted_apart_from_the_flag_changes_it_cannot_show(tmp_path):
    """A protein_entity catalyst (a complex) has no gene_symbol, and the flag-change rule matches a catalyst by its
    own symbol, so 316 of the 12 November build's 3,181 catalysts can never be reported; the record says how many."""
    for name, flags in (("before", {"KCNK1": False}), ("after", {"KCNK1": True})):
        directory = tmp_path / name
        directory.mkdir()
        nodes_table(flags, [("PROTEIN:KCNK1", "protein", "KCNK1"), ("COMPLEX:1", "protein_entity", None),
                            ("MAR_K", "reaction", None), ("VM_c", "membrane_potential", None)]).to_parquet(directory / "nodes.parquet")
        pd.DataFrame({"source_id": ["PROTEIN:KCNK1", "COMPLEX:1", "MAR_K"], "target_id": ["MAR_K", "MAR_K", "VM_c"],
                      "relation_type": ["catalyzed_by", "catalyzed_by", "driving_force"]}).to_parquet(directory / "edges.parquet")
    result = compare(tmp_path / "before", tmp_path / "after")
    assert result["catalysts_whose_gene_flag_changes"] == ["PROTEIN:KCNK1"]
    assert result["catalysts_a_flag_change_cannot_reach"] == {"count": 1, "by_node_type": {"protein_entity": 1}, "catalysts": ["COMPLEX:1"]}
    assert result["drug_target_sites"].startswith("not compared")


def test_a_gene_symbol_takes_expressed_when_one_of_its_gene_nodes_is_and_unknown_when_none_is_known():
    nodes = pd.concat([built_nodes_table({"A": (True, True), "B": (True, False), "C": (False, False)}),
                       pd.DataFrame([("GENE:A2", "gene", "A", False, False), ("GENE:C2", "gene", "C", False, False),
                                     ("GENE:NONE", "gene", None, True, True)],
                                    columns=["node_id", "node_type", "gene_symbol", "brain_expressed", "brain_expression_known"])])
    assert gene_value_by_symbol(nodes) == {"A": "expressed", "B": "not_expressed", "C": "unknown"}


def test_a_target_at_a_plasma_site_carries_why_its_gene_is_not_read_as_brain_expressed():
    entries = pd.DataFrame({"perturbation_id": ["D1", "D1", "D2", "D2", "D3", "D3"],
                            "target_node_id": ["PROTEIN:SLC6A4", "PROTEIN:HTR2A", "PROTEIN:KCNK1", "PROTEIN:SLC6A4", "COMPLEX:1", "PROTEIN:ORPHAN"]})
    symbols = {"PROTEIN:SLC6A4": "SLC6A4", "PROTEIN:HTR2A": "HTR2A", "PROTEIN:KCNK1": "KCNK1", "COMPLEX:1": None, "PROTEIN:ORPHAN": "ORPHAN"}
    values = {"SLC6A4": "expressed", "HTR2A": "not_expressed", "KCNK1": "unknown"}
    result = target_sites(entries, symbols, brain_genes={"SLC6A4"}, value_of_symbol=values)
    assert result["brain_site"] == [["D1", "PROTEIN:SLC6A4", "SLC6A4", "expressed"], ["D2", "PROTEIN:SLC6A4", "SLC6A4", "expressed"]]
    assert result["plasma_site"] == [["D1", "PROTEIN:HTR2A", "HTR2A", "not_expressed"], ["D2", "PROTEIN:KCNK1", "KCNK1", "unknown"],
                                     ["D3", "COMPLEX:1", "", "no_gene_symbol"], ["D3", "PROTEIN:ORPHAN", "ORPHAN", "no_gene_node"]]
    assert result["counts"] == {"brain_site_pairs": 2, "brain_site_targets": 1, "brain_site_drugs": 2,
                                "plasma_site_pairs": 4, "plasma_site_targets": 4, "plasma_site_drugs": 3}
    assert result["pairs"] == 6 and result["pairs_by_gene_value"]["plasma"] == {"no_gene_node": 1, "no_gene_symbol": 1, "not_expressed": 1, "unknown": 1}


def one_build(directory, with_entries: bool = True):
    directory.mkdir(parents=True)
    nodes = pd.concat([built_nodes_table({"SLC6A4": (True, True), "KCNK1": (False, False), "HTR2A": (True, False)}),
                       pd.DataFrame([("PROTEIN:SLC6A4", "protein", "SLC6A4", False, False), ("PROTEIN:HTR2A", "protein", "HTR2A", False, False),
                                     ("COMPLEX:1", "protein_entity", None, False, False), ("VM_c", "membrane_potential", None, False, False)],
                                    columns=["node_id", "node_type", "gene_symbol", "brain_expressed", "brain_expression_known"])])
    nodes.to_parquet(directory / "nodes.parquet")
    pd.DataFrame({"source_id": ["GENE:KCNK1", "COMPLEX:1", "MAR_K"], "target_id": ["MAR_K", "MAR_K", "VM_c"],
                  "relation_type": ["catalyzed_by", "catalyzed_by", "driving_force"]}).to_parquet(directory / "edges.parquet")
    if with_entries:
        pd.DataFrame({"perturbation_id": ["CID1", "CID1"], "drug_node_id": ["DRUG:CID1", "DRUG:CID1"], "target_node_id": ["PROTEIN:SLC6A4", "PROTEIN:HTR2A"],
                      "sign": [-1.0, 1.0], "magnitude": [1.0, 1.0]}).to_parquet(directory / "drug_entry_nodes.parquet")
    return directory


def test_one_build_is_counted_alone(tmp_path):
    """The single-build counts (module docstring, "One build alone"): genes by value, the pores and catalysts the graph
    holds, and the mechanism targets by site, read from the graph's tables."""
    result = single_build_counts(one_build(tmp_path / "graph"))
    genes = result["gene_nodes_by_brain_expressed"]
    assert genes["gene_nodes"] == 3 and genes["counts"] == {"expressed": 1, "not_expressed": 1, "unknown": 1} and genes["unknown"] == ["GENE:KCNK1"]
    assert result["pores"] == {"count": 1, "pores": ["MAR_K"]} and result["edges_into_membrane_potential"] == {"driving_force from reaction": 1}
    assert result["catalysts"] == {"count": 2, "by_node_type": {"gene": 1, "protein_entity": 1}, "by_gene_value": {"no_gene_symbol": 1, "unknown": 1}}
    sites = result["drug_target_sites"]
    assert sites["brain_site"] == [["CID1", "PROTEIN:SLC6A4", "SLC6A4", "expressed"]]
    assert sites["plasma_site"] == [["CID1", "PROTEIN:HTR2A", "HTR2A", "not_expressed"]]
    assert single_build_counts(one_build(tmp_path / "no_entries", with_entries=False))["drug_target_sites"].startswith("not counted")


def test_the_script_counts_one_build_with_graph_and_refuses_a_mixed_or_half_command(tmp_path, capsys):
    graph = one_build(tmp_path / "graph")
    output = tmp_path / "counts.json"
    compare_main(["--graph", str(graph), "--output", str(output)])
    record = json.loads(output.read_text())
    assert record["graph"] == str(graph) and sorted(record["inputs_sha256"]) == sorted(str(graph / name) for name in
                                                                                         ("drug_entry_nodes.parquet", "edges.parquet", "nodes.parquet"))
    assert record["drug_target_sites"]["counts"]["brain_site_pairs"] == 1
    for arguments in (["--graph", str(graph), "--before", str(graph)], ["--before", str(graph)], []):
        with pytest.raises(SystemExit) as refused:
            compare_main(arguments + ["--output", str(tmp_path / "refused.json")])
        assert refused.value.code == 2
    assert not (tmp_path / "refused.json").exists()
