"""Scratch trace (8 December 2026): every directed path from GENE:SCN7A and MAR_NAX_SODIUM to VM_c on the fixture
tests/test_item37a_structure.py builds (sodium_leak_import), at the worktree's head, under pores_and_clamped_pools.

Read-only: imports the worktree's code and test fixtures, writes nothing into the worktree. The encoder's derived
relations are added as the encoder adds them (linear_response_encoder.py: depletes_substrate for every substrate_of
edge, sign -1, same weight; product_opposes only for reversible reactions, none here). Non-propagating (currency)
nodes send nothing. Run from the worktree root with PYTHONPATH=.
"""
from __future__ import annotations

import sys
from collections import defaultdict

import pandas as pd

from tests.test_item37a_structure import (
    sodium_leak_import, sodium_leak_splits_with, NAX_ROW_OF_4_DECEMBER, NAX_ROW_OF_OPTION_B)
from mechanistic_pathway_learning.graph.reactome_import import MEMBRANE_POTENTIAL_NODE

pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 80)
pd.set_option("display.max_rows", 200)


def with_derived(nodes: pd.DataFrame, edges: pd.DataFrame) -> pd.DataFrame:
    rows = edges[["source_id", "target_id", "relation_type", "sign", "weight"]].copy()
    sub = rows[rows.relation_type == "substrate_of"]
    dep = pd.DataFrame({"source_id": sub.target_id, "target_id": sub.source_id, "relation_type": "depletes_substrate",
                        "sign": -1.0, "weight": sub.weight})
    reversible = set(nodes.loc[nodes.reversible.astype("boolean").fillna(False).astype(bool), "node_id"])
    prod = rows[(rows.relation_type == "product_of") & rows.source_id.isin(reversible)]
    opp = pd.DataFrame({"source_id": prod.target_id, "target_id": prod.source_id, "relation_type": "product_opposes",
                        "sign": -1.0, "weight": prod.weight})
    allrows = pd.concat([rows, dep, opp], ignore_index=True)
    currency = set(nodes.loc[nodes.is_currency.astype("boolean").fillna(False).astype(bool), "node_id"])
    allrows = allrows[~allrows.source_id.isin(currency)]
    total_in = allrows.groupby("target_id").weight.sum()
    allrows["normalised"] = allrows.sign * allrows.weight / allrows.target_id.map(total_in)
    return allrows.reset_index(drop=True)


def paths(adjacency: pd.DataFrame, start: str, end: str, max_len: int = 8):
    out = defaultdict(list)
    for row in adjacency.itertuples(index=False):
        out[row.source_id].append(row)
    found = []

    def walk(node, visited, trail):
        if len(trail) > max_len:
            return
        for edge in out.get(node, []):
            if edge.target_id == end:
                found.append(trail + [edge])
            elif edge.target_id not in visited:
                walk(edge.target_id, visited | {edge.target_id}, trail + [edge])

    walk(start, {start}, [])
    return found


def show(label: str, splits=None):
    print(f"\n===== {label} =====")
    nodes, edges, _, summary = sodium_leak_import() if splits is None else sodium_leak_import(splits=splits)
    adjacency = with_derived(nodes, edges)
    into_vm = adjacency[adjacency.target_id == MEMBRANE_POTENTIAL_NODE]
    print("Edges entering VM_c (graph edges; no derived relation targets VM_c):")
    print(into_vm[["source_id", "relation_type", "sign", "weight", "normalised"]].to_string(index=False))
    print("sum of weights entering VM_c (total_in_degree divisor):", round(float(into_vm.weight.sum()), 4))
    print("conductance_edges summary:", summary["conductance_edges"])
    print("population_nodes_without_a_conductance_edge:", summary["population_nodes_without_a_conductance_edge"])
    for start in ("GENE:SCN7A", "MAR_NAX_SODIUM"):
        found = paths(adjacency, start, MEMBRANE_POTENTIAL_NODE)
        print(f"\n-- simple directed paths {start} -> VM_c: {len(found)}")
        for trail in sorted(found, key=len):
            product_raw, product_norm = 1.0, 1.0
            hops = []
            for edge in trail:
                product_raw *= edge.sign * edge.weight
                product_norm *= edge.normalised
                hops.append(f"{edge.source_id} -[{edge.relation_type}, sign {edge.sign:+.0f}, w {edge.weight:.4f}, "
                            f"norm {edge.normalised:+.4f}]-> {edge.target_id}")
            print("  PATH (" + str(len(trail)) + " edges): product of sign*weight = " + f"{product_raw:+.4f}"
                  + f"; product of total_in_degree-normalised values = {product_norm:+.6f}")
            for hop in hops:
                print("     " + hop)
    return nodes, edges, adjacency


if __name__ == "__main__":
    show("head 4c764622: ruled row (option (c), no_conductance_edge)")
    show("history: the row of 4 December 2026 (b78a239d, NALCN class)", sodium_leak_splits_with(NAX_ROW_OF_4_DECEMBER))
    show("option (b): no class, no ruling (sodium-only unit)", sodium_leak_splits_with(NAX_ROW_OF_OPTION_B))
    sys.exit(0)
