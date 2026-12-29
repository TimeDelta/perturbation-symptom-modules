"""How often a group of candidate nodes contains, or can reach, a boundary node by the graph's structure alone.

For decision 9.137, stage 1 of the scope in section 6 of the record this folder belongs to. It reads no response
profile, grows no module of 9.158 and reads no label, so it does not say how many grown modules satisfy a
definition. It says what the graph alone makes likely, which is the base rate any count on grown modules has to be
read against, and it tests one guess the record made: that "reaches a boundary node" may hold for nearly every node.

Three quantities, for each definition that count_candidates.marked_node_sets marks:

- candidates_marked: the share of growth candidates that are themselves marked, which is the rate at which a module
  of one node (9.158 (9) allows one) contains a boundary node.
- random connected groups: the share of random connected groups of candidates, of each size, that contain a marked
  node. The groups are the control of 9.158, drawn by experiments/measure_settling_null.grow_connected_set, which
  ignores edge direction as growth does.
- directed reach: the share of candidates from which a walk along the edges' direction arrives at a marked node,
  the candidate itself counting. Computed by walking backwards from the marked set with
  forward_cone_divisor.forward_reachable_nodes on the reversed edges, to closure and bounded to 1, 2 and 3 steps.
  It is given twice: over every edge, which is the cone the encoder's propagation reaches, and with every edge that
  touches a currency metabolite removed, the route rule of 9.173. The candidates with no such walk are counted by
  node type, over every edge.

The candidates are those of experiments/measure_growth_candidates.py: not a compound or allele node, and reached by
at least two of the perturbations in the evidence records (9.150). They are every perturbation the records carry and
not a training slice, as that script's docstring explains.

Usage, from the checkout's root:
  PYTHONPATH=. python docs/records/2026-12/boundary_node_candidates_2026-12-29/structural_base_rates.py \
      data/releases/v0.5/graph_full data/releases/v0.5/evidence_full/evidence_records.parquet \
      docs/records/2026-12/boundary_node_candidates_2026-12-29/structural_base_rates.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from count_candidates import marked_node_sets  # noqa: E402  (the same marking that produced counts.json)

from experiments.measure_settling_null import grow_connected_set  # noqa: E402
from mechanistic_pathway_learning.models.forward_cone_divisor import forward_reachable_nodes  # noqa: E402
from mechanistic_pathway_learning.models.module_growth import candidate_mask, neighbour_lists_from_edges  # noqa: E402

COMPOUND_AND_ALLELE_NODE_TYPES = ("drug", "allele")
GROUP_SIZES = (5, 20, 100, 500)
STEP_BOUNDS = (1, 2, 3)
DEFAULT_DRAWS = 400
DEFAULT_RANDOM_SEED = 20261229


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def candidates_of_the_graph(nodes: pd.DataFrame, edge_source: torch.Tensor, edge_target: torch.Tensor,
                            evidence_records_path: Path) -> tuple[np.ndarray, int]:
    """(the growth candidate mask, the number of perturbations with a seed in the graph), as
    experiments/measure_growth_candidates.py forms them."""
    index_of_node = {str(node_id): position for position, node_id in enumerate(nodes.node_id)}
    records = pd.read_parquet(evidence_records_path, columns=["perturbation_id", "perturbation_nodes"])
    seeds_of_perturbation: dict[str, set[int]] = {}
    for perturbation_id, node_json in zip(records.perturbation_id, records.perturbation_nodes):
        seeds = [index_of_node[entry[0]] for entry in json.loads(node_json) if entry[0] in index_of_node]
        if seeds:
            seeds_of_perturbation.setdefault(str(perturbation_id), set()).update(seeds)
    number_of_nodes = len(nodes)
    reach_count = np.zeros(number_of_nodes, dtype=np.int32)
    for seeds in seeds_of_perturbation.values():
        reached = forward_reachable_nodes(edge_source, edge_target, torch.tensor(sorted(seeds), dtype=torch.long),
                                          number_of_nodes, maximum_steps=None)
        reach_count += reached.numpy().astype(np.int32)
    is_compound_or_allele = nodes.node_type.isin(COMPOUND_AND_ALLELE_NODE_TYPES).to_numpy()
    return candidate_mask(number_of_nodes, reach_count, is_compound_or_allele), len(seeds_of_perturbation)


def share_of_candidates_reaching(marked_positions: np.ndarray, edge_source: torch.Tensor, edge_target: torch.Tensor,
                                 candidates: np.ndarray, number_of_nodes: int) -> dict[str, float]:
    """The share of candidates with a directed walk into the marked set, to closure and at each step bound.

    A walk from a candidate to a marked node along the edges is a walk from the marked node to the candidate along
    the reversed edges, so the source and the target change places in the call."""
    marked_tensor = torch.tensor(marked_positions, dtype=torch.long)
    shares: dict[str, float] = {}
    for label, maximum_steps in [(f"within_{bound}_steps", bound) for bound in STEP_BOUNDS] + [("closure", None)]:
        can_reach = forward_reachable_nodes(edge_target, edge_source, marked_tensor, number_of_nodes,
                                            maximum_steps=maximum_steps).numpy()
        shares[label] = round(float(can_reach[candidates].mean()), 4)
    return shares


def candidates_without_a_walk_by_node_type(marked_positions: np.ndarray, edge_source: torch.Tensor,
                                           edge_target: torch.Tensor, candidates: np.ndarray,
                                           node_types: np.ndarray) -> dict[str, dict[str, int]]:
    """For each node type, how many candidates there are and how many have no directed walk into the marked set, to
    closure: which kinds of node the reach condition leaves out."""
    can_reach = forward_reachable_nodes(edge_target, edge_source, torch.tensor(marked_positions, dtype=torch.long),
                                        len(node_types), maximum_steps=None).numpy()
    return {str(node_type): {"candidates": int((candidates & (node_types == node_type)).sum()),
                             "without_a_walk": int((candidates & ~can_reach & (node_types == node_type)).sum())}
            for node_type in sorted(set(node_types[candidates]))}


def base_rates(graph_directory: Path, evidence_records_path: Path, draws: int, random_seed: int) -> dict:
    nodes = pd.read_parquet(graph_directory / "nodes.parquet")
    edges = pd.read_parquet(graph_directory / "edges.parquet")
    number_of_nodes = len(nodes)
    index_of_node = {str(node_id): position for position, node_id in enumerate(nodes.node_id)}
    source_positions = np.array([index_of_node[str(source)] for source in edges.source_id])
    target_positions = np.array([index_of_node[str(target)] for target in edges.target_id])
    edge_source = torch.tensor(source_positions, dtype=torch.long)
    edge_target = torch.tensor(target_positions, dtype=torch.long)

    candidates, perturbations_with_a_seed = candidates_of_the_graph(nodes, edge_source, edge_target, evidence_records_path)
    neighbours = neighbour_lists_from_edges(source_positions, target_positions, number_of_nodes)

    is_currency = nodes.is_currency.fillna(False).to_numpy(dtype=bool)
    edge_avoids_currency = ~(is_currency[source_positions] | is_currency[target_positions])
    edge_source_without_currency = edge_source[torch.tensor(edge_avoids_currency)]
    edge_target_without_currency = edge_target[torch.tensor(edge_avoids_currency)]

    node_types = nodes.node_type.to_numpy()
    marked_ids_by_definition, _ = marked_node_sets(nodes, edges)
    generator = np.random.default_rng(random_seed)
    # One set of groups for every definition, so the definitions are compared on the same draws.
    groups_by_size = {
        size: [group for group in (grow_connected_set(neighbours, size, candidates, generator) for _ in range(draws))
               if group is not None]
        for size in GROUP_SIZES}

    definitions: dict[str, dict] = {}
    for definition_name, marked_ids in marked_ids_by_definition.items():
        marked_positions = np.array(sorted(index_of_node[node_id] for node_id in marked_ids))
        is_marked = np.zeros(number_of_nodes, dtype=bool)
        is_marked[marked_positions] = True
        definitions[definition_name] = {
            "marked_nodes": int(is_marked.sum()),
            "marked_nodes_that_are_candidates": int((is_marked & candidates).sum()),
            "candidates_marked_share": round(float(is_marked[candidates].mean()), 4),
            "random_connected_groups_containing_a_marked_node": {
                str(size): round(float(np.mean([bool(is_marked[group].any()) for group in groups])), 4)
                for size, groups in groups_by_size.items()},
            "candidates_with_a_directed_walk_to_a_marked_node": share_of_candidates_reaching(
                marked_positions, edge_source, edge_target, candidates, number_of_nodes),
            "the_same_with_currency_metabolites_removed": share_of_candidates_reaching(
                marked_positions, edge_source_without_currency, edge_target_without_currency, candidates,
                number_of_nodes),
            "candidates_without_a_directed_walk_by_node_type": candidates_without_a_walk_by_node_type(
                marked_positions, edge_source, edge_target, candidates, node_types),
        }

    return {
        "graph_directory": str(graph_directory),
        "evidence_records": str(evidence_records_path),
        "inputs_sha256": {
            "nodes.parquet": file_sha256(graph_directory / "nodes.parquet"),
            "edges.parquet": file_sha256(graph_directory / "edges.parquet"),
            evidence_records_path.name: file_sha256(evidence_records_path)},
        "nodes": number_of_nodes,
        "edges": len(edges),
        "perturbations_with_a_seed_in_the_graph": perturbations_with_a_seed,
        "candidates": int(candidates.sum()),
        "currency_metabolites": int(is_currency.sum()),
        "edges_touching_a_currency_metabolite": int((~edge_avoids_currency).sum()),
        "random_seed": random_seed,
        "draws_requested_per_size": draws,
        "groups_drawn_per_size": {str(size): len(groups) for size, groups in groups_by_size.items()},
        "definitions": definitions,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("graph_directory", type=Path)
    parser.add_argument("evidence_records", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--draws", type=int, default=DEFAULT_DRAWS, help="random connected groups per size")
    parser.add_argument("--seed", type=int, default=DEFAULT_RANDOM_SEED)
    arguments = parser.parse_args()
    rates = base_rates(arguments.graph_directory, arguments.evidence_records, arguments.draws, arguments.seed)
    arguments.output.write_text(json.dumps(rates, indent=1) + "\n", encoding="utf-8")
    print(f"candidates {rates['candidates']} of {rates['nodes']} nodes")
    for definition_name, summary in rates["definitions"].items():
        groups = summary["random_connected_groups_containing_a_marked_node"]
        print(f"{definition_name}: marked {summary['candidates_marked_share']:.1%} of candidates; groups "
              + ", ".join(f"{size}: {share:.0%}" for size, share in groups.items())
              + f"; directed reach {summary['candidates_with_a_directed_walk_to_a_marked_node']['closure']:.1%}"
              + f", without currency {summary['the_same_with_currency_metabolites_removed']['closure']:.1%}")


if __name__ == "__main__":
    main()
