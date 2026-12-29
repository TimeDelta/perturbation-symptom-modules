"""What a route to a boundary node costs to describe, and what an "output state" definition marks.

For decision 9.137, section 8 of the record this folder belongs to. Like structural_base_rates.py it reads the graph
and the evidence records only: no response profile, no grown module of 9.158 and no label.

Two things are measured.

1. The cost of the cheapest route. A route from a node to a boundary node follows the edges' direction and avoids
   every edge that touches a currency metabolite (the route rule of 9.173). Describing it costs, at each node it
   leaves, log2 of the number of distinct nodes that node points to: the bits needed to say which edge is taken. The
   cheapest route is found by Dijkstra's algorithm on the reversed edges, from the boundary set. It is compared with
   log2 of the number of growth candidates, which is what naming a node outright costs in the derivation of
   9.158 (10)'s floor: a route that costs more than that describes the connection no better than naming the boundary
   node would. This is the session's construction and no row rules it.

2. Two further definitions beside the five of count_candidates.marked_node_sets, proposed to the owner on
   29 December 2026 and not ruled:
   - output_states_typed_receptor: the membrane-potential node, and each extracellular metabolite with a `binds`,
     `activates` or `inhibits` edge into a protein the graph's relations type as a receptor. The node marked is the
     pool another cell can read, not the reaction that fills or empties it.
   - output_states_any_protein: the same with any protein or protein entity, the loose form.
   The count of G-protein-coupled receptors with and without such a ligand pool is reported with them, because a
   peptide ligand is a protein node in this graph and has no pool.

The random connected groups are drawn as structural_base_rates.py draws them, with the same seed, so the
containment shares of the five shared definitions are the same numbers in both outputs.

Usage, from the checkout's root:
  PYTHONPATH=. python docs/records/2026-12/boundary_node_candidates_2026-12-29/route_costs_and_output_states.py \
      data/releases/v0.5/graph_full data/releases/v0.5/evidence_full/evidence_records.parquet \
      docs/records/2026-12/boundary_node_candidates_2026-12-29/route_costs_and_output_states.json
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

sys.path.insert(0, str(Path(__file__).resolve().parent))
from count_candidates import COUPLING_RELATIONS, LIGAND_RELATIONS, marked_node_sets  # noqa: E402
from structural_base_rates import (  # noqa: E402
    DEFAULT_DRAWS, DEFAULT_RANDOM_SEED, GROUP_SIZES, candidates_of_the_graph, file_sha256)

from experiments.measure_settling_null import grow_connected_set  # noqa: E402
from mechanistic_pathway_learning.models.module_growth import neighbour_lists_from_edges  # noqa: E402

# A step out of a node with one choice costs log2(1) = 0 bits. It is entered as this many bits so that the sparse
# matrix keeps the edge; the sum over a route of any length in this graph stays far below a hundredth of a bit.
COST_OF_A_STEP_WITH_ONE_CHOICE = 1e-9


def cheapest_route_bits(source_positions: np.ndarray, target_positions: np.ndarray, is_currency: np.ndarray,
                        boundary_positions: np.ndarray, number_of_nodes: int) -> np.ndarray:
    """[N] bits of the cheapest currency-free directed route from each node to the boundary set; inf where none."""
    edge_avoids_currency = ~(is_currency[source_positions] | is_currency[target_positions])
    distinct_pairs = np.unique(np.stack([source_positions[edge_avoids_currency],
                                         target_positions[edge_avoids_currency]], axis=1), axis=0)
    choices_at_node = np.bincount(distinct_pairs[:, 0], minlength=number_of_nodes)
    step_bits = np.log2(np.maximum(choices_at_node[distinct_pairs[:, 0]], 1)).astype(float)
    step_bits = np.where(step_bits == 0.0, COST_OF_A_STEP_WITH_ONE_CHOICE, step_bits)
    # reversed: an entry from a pair's target back to its source, so a search from the boundary set finds, for each
    # node, the route that node would follow forwards
    reversed_graph = csr_matrix((step_bits, (distinct_pairs[:, 1], distinct_pairs[:, 0])),
                                shape=(number_of_nodes, number_of_nodes))
    return dijkstra(reversed_graph, directed=True, indices=boundary_positions, min_only=True)


def receptor_ligand_pool_coverage(nodes: pd.DataFrame, edges: pd.DataFrame,
                                  extracellular_metabolite_ids: set[str]) -> dict[str, int]:
    """How many G-protein-coupled receptors (sources of a coupling edge) have an extracellular metabolite ligand."""
    node_type_of = nodes.set_index("node_id").node_type
    coupled_receptor_ids = set(edges.loc[edges.relation_type.isin(COUPLING_RELATIONS), "source_id"])
    ligand_edges = edges[edges.relation_type.isin(LIGAND_RELATIONS) & edges.target_id.isin(coupled_receptor_ids)]
    with_a_pool = set(ligand_edges.loc[ligand_edges.source_id.isin(extracellular_metabolite_ids), "target_id"])
    without_a_pool = coupled_receptor_ids - with_a_pool
    with_a_protein_ligand = set(ligand_edges.loc[
        ligand_edges.target_id.isin(without_a_pool) & (ligand_edges.source_id.map(node_type_of) == "protein"),
        "target_id"])
    return {"g_protein_coupled_receptors": len(coupled_receptor_ids),
            "with_an_extracellular_metabolite_ligand": len(with_a_pool),
            "without_one": len(without_a_pool),
            "without_one_but_with_a_protein_ligand_edge": len(with_a_protein_ligand)}


def measure(graph_directory: Path, evidence_records_path: Path, draws: int, random_seed: int) -> dict:
    nodes = pd.read_parquet(graph_directory / "nodes.parquet")
    edges = pd.read_parquet(graph_directory / "edges.parquet")
    number_of_nodes = len(nodes)
    index_of_node = {str(node_id): position for position, node_id in enumerate(nodes.node_id)}
    source_positions = np.array([index_of_node[str(source)] for source in edges.source_id])
    target_positions = np.array([index_of_node[str(target)] for target in edges.target_id])
    candidates, _ = candidates_of_the_graph(nodes, torch.tensor(source_positions, dtype=torch.long),
                                            torch.tensor(target_positions, dtype=torch.long), evidence_records_path)
    bits_to_name_a_candidate = math.log2(int(candidates.sum()))
    is_currency = nodes.is_currency.fillna(False).to_numpy(dtype=bool)

    marked_ids_by_definition, intermediate = marked_node_sets(nodes, edges)
    membrane_potential_ids = intermediate["membrane_potential_ids"]
    definitions = dict(marked_ids_by_definition)
    definitions["output_states_typed_receptor"] = membrane_potential_ids | intermediate["ligands_of_typed_receptors"]
    definitions["output_states_any_protein"] = membrane_potential_ids | intermediate["ligands_of_any_protein"]

    neighbours = neighbour_lists_from_edges(source_positions, target_positions, number_of_nodes)
    generator = np.random.default_rng(random_seed)
    groups_by_size = {
        size: [group for group in (grow_connected_set(neighbours, size, candidates, generator) for _ in range(draws))
               if group is not None]
        for size in GROUP_SIZES}

    results: dict[str, dict] = {}
    for definition_name, marked_ids in definitions.items():
        boundary_positions = np.array(sorted(index_of_node[node_id] for node_id in marked_ids))
        is_marked = np.zeros(number_of_nodes, dtype=bool)
        is_marked[boundary_positions] = True
        route_bits = cheapest_route_bits(source_positions, target_positions, is_currency, boundary_positions,
                                         number_of_nodes)
        candidate_route_bits = route_bits[candidates]
        has_a_route = np.isfinite(candidate_route_bits)
        results[definition_name] = {
            "marked_nodes": int(is_marked.sum()),
            "candidates_marked_share": round(float(is_marked[candidates].mean()), 4),
            "random_connected_groups_containing_a_marked_node": {
                str(size): round(float(np.mean([bool(is_marked[group].any()) for group in groups])), 4)
                for size, groups in groups_by_size.items()},
            "candidates_with_a_route_share": round(float(has_a_route.mean()), 4),
            "route_bits_quartiles_among_candidates_with_a_route": [
                round(float(value), 1) for value in np.percentile(candidate_route_bits[has_a_route], [25, 50, 75])],
            "candidates_with_a_route_cheaper_than_naming_a_node_share": round(
                float((candidate_route_bits < bits_to_name_a_candidate).mean()), 4),
            "random_connected_groups_with_a_member_whose_route_is_cheaper_than_naming_a_node": {
                str(size): round(float(np.mean([bool((route_bits[group] < bits_to_name_a_candidate).any())
                                                for group in groups])), 4)
                for size, groups in groups_by_size.items()},
            "median_over_groups_of_the_cheapest_member_route_bits": {
                str(size): round(float(np.median([route_bits[group].min() for group in groups])), 1)
                for size, groups in groups_by_size.items()},
        }

    display_name_of = nodes.set_index("node_id").display_name
    return {
        "graph_directory": str(graph_directory),
        "evidence_records": str(evidence_records_path),
        "inputs_sha256": {
            "nodes.parquet": file_sha256(graph_directory / "nodes.parquet"),
            "edges.parquet": file_sha256(graph_directory / "edges.parquet"),
            evidence_records_path.name: file_sha256(evidence_records_path)},
        "nodes": number_of_nodes,
        "candidates": int(candidates.sum()),
        "bits_to_name_a_candidate": round(bits_to_name_a_candidate, 2),
        "random_seed": random_seed,
        "groups_drawn_per_size": {str(size): len(groups) for size, groups in groups_by_size.items()},
        "driving_force_edges_into_the_membrane_potential": int(
            ((edges.relation_type == "driving_force") & edges.target_id.isin(membrane_potential_ids)).sum()),
        "receptor_ligand_pool_coverage": receptor_ligand_pool_coverage(
            nodes, edges, intermediate["extracellular_metabolite_ids"]),
        "output_state_pools_typed_receptor": sorted(
            display_name_of[node_id] for node_id in intermediate["ligands_of_typed_receptors"]),
        "definitions": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("graph_directory", type=Path)
    parser.add_argument("evidence_records", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--draws", type=int, default=DEFAULT_DRAWS, help="random connected groups per size")
    parser.add_argument("--seed", type=int, default=DEFAULT_RANDOM_SEED)
    arguments = parser.parse_args()
    measured = measure(arguments.graph_directory, arguments.evidence_records, arguments.draws, arguments.seed)
    arguments.output.write_text(json.dumps(measured, indent=1) + "\n", encoding="utf-8")
    print(f"naming a candidate costs {measured['bits_to_name_a_candidate']} bits")
    for definition_name, summary in measured["definitions"].items():
        quartiles = summary["route_bits_quartiles_among_candidates_with_a_route"]
        cheaper = summary["random_connected_groups_with_a_member_whose_route_is_cheaper_than_naming_a_node"]
        print(f"{definition_name}: {summary['marked_nodes']} marked; median route {quartiles[1]} bits; groups with a "
              f"cheaper route " + ", ".join(f"{size}: {share:.1%}" for size, share in cheaper.items()))


if __name__ == "__main__":
    main()
