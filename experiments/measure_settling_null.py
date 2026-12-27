"""The null of decision 9.158 (21)'s stopping rule, on a built graph: the control taken twice.

What (21) rules and what this supplies. The modules are settled when the agreement between consecutive epochs
exceeds that of a null formed by taking the random-connected-group control twice (the owner, 25 December 2026,
01:34Z: "Agreement, calibrated by a null"). The margin above that null is open: the row records the 95th percentile
as the thread's proposal and not as his ruling. This script measures the null so the margin can be chosen against
numbers, and prints several percentiles rather than only the 95th for that reason.

Why it runs without a fitted model. The control is random connected groups of candidate nodes, so it needs the
graph and the candidate mask and nothing else. What it cannot know is the SIZE PROFILE of a real epoch's modules,
which growth sets from the response profiles. So the null is measured over a grid of module counts and sizes, and
the row of the grid that matters is whichever one a real run turns out to produce.

The two measures are those of evaluation/module_set_agreement.py, and which one the stopping rule takes is also
open; both are reported for each shape.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from mechanistic_pathway_learning.evaluation.module_set_agreement import best_match_agreement, pair_agreement
from mechanistic_pathway_learning.models.forward_cone_divisor import forward_reachable_nodes
from mechanistic_pathway_learning.models.module_growth import candidate_mask, neighbour_lists_from_edges

COMPOUND_AND_ALLELE_NODE_TYPES = ("drug", "allele")
# (number of modules, size of each): the grid the null is measured over, spanning the shapes growth might produce.
DEFAULT_SHAPES = ((8, 20), (8, 100), (8, 500), (32, 20), (32, 100), (32, 500), (128, 20), (128, 100))
PERCENTILES_REPORTED = (50, 75, 90, 95, 99)


def grow_connected_set(neighbours: list[np.ndarray], size: int, allowed: np.ndarray,
                       generator: np.random.Generator, attempts: int = 200) -> np.ndarray | None:
    """A connected set of `size` allowed nodes grown from a random allowed node by random allowed additions.

    The control of 9.158, as experiments/run_planted_growth_check.py defines it for the planted worlds; it is
    repeated here rather than imported so that this script does not pull in the planted check's world machinery.
    """
    allowed_nodes = np.flatnonzero(allowed)
    for _ in range(attempts):
        first = int(generator.choice(allowed_nodes))
        members, member_set = [first], {first}
        # The frontier is carried and updated rather than rebuilt from every member on each addition, which the
        # planted check does: that is O(size^2 * degree) and does not finish at the module sizes a real graph gives
        # (a size of 500 did not return in 18 minutes on v0.5 on 27 December 2026). The set drawn from is identical.
        frontier = {int(node) for node in neighbours[first] if allowed[node] and int(node) != first}
        while len(members) < size:
            if not frontier:
                break
            chosen = int(generator.choice(sorted(frontier)))
            members.append(chosen)
            member_set.add(chosen)
            frontier.discard(chosen)
            frontier.update(int(node) for node in neighbours[chosen]
                            if allowed[node] and int(node) not in member_set)
        if len(members) == size:
            return np.asarray(members, dtype=int)
    return None


def null_draws_for_a_shape(neighbours: list[np.ndarray], candidates: np.ndarray, number_of_modules: int,
                           module_size: int, draws: int, number_of_nodes: int,
                           generator: np.random.Generator) -> dict:
    """The agreement between two independent control draws of this shape, `draws` times."""
    pair_scores, best_match_scores, incomplete = [], [], 0
    for _ in range(draws):
        both = []
        for _ in range(2):
            groups = [grow_connected_set(neighbours, module_size, candidates, generator)
                      for _ in range(number_of_modules)]
            both.append([group for group in groups if group is not None])
            incomplete += sum(1 for group in groups if group is None)
        pair_scores.append(pair_agreement(both[0], both[1], number_of_nodes))
        best_match_scores.append(best_match_agreement(both[0], both[1]))
    return {
        "modules": number_of_modules,
        "module_size": module_size,
        "draws": draws,
        "groups_that_could_not_be_grown": incomplete,
        "pair_agreement": {str(p): float(np.percentile(pair_scores, p)) for p in PERCENTILES_REPORTED},
        "pair_agreement_mean": float(np.mean(pair_scores)),
        "best_match_agreement": {str(p): float(np.percentile(best_match_scores, p)) for p in PERCENTILES_REPORTED},
        "best_match_agreement_mean": float(np.mean(best_match_scores)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph_full"))
    parser.add_argument("--evidence-records", type=Path,
                        default=Path("data/processed/evidence_full/evidence_records.parquet"))
    parser.add_argument("--draws", type=int, default=50, help="pairs of control draws per shape")
    parser.add_argument("--seed", type=int, default=20261227)
    parser.add_argument("--output", type=Path, default=None)
    arguments = parser.parse_args()

    nodes = pd.read_parquet(arguments.graph_dir / "nodes.parquet", columns=["node_id", "node_type"])
    edges = pd.read_parquet(arguments.graph_dir / "edges.parquet", columns=["source_id", "target_id"])
    index_of_node = {str(node_id): position for position, node_id in enumerate(nodes.node_id)}
    number_of_nodes = len(nodes)
    source_positions = np.array([index_of_node[str(source)] for source in edges.source_id])
    target_positions = np.array([index_of_node[str(target)] for target in edges.target_id])

    records = pd.read_parquet(arguments.evidence_records, columns=["perturbation_id", "perturbation_nodes"])
    seeds_of_perturbation: dict[str, set[int]] = {}
    for perturbation_id, node_json in zip(records.perturbation_id, records.perturbation_nodes):
        seeds = [index_of_node[entry[0]] for entry in json.loads(node_json) if entry[0] in index_of_node]
        if seeds:
            seeds_of_perturbation.setdefault(str(perturbation_id), set()).update(seeds)
    reach_count = np.zeros(number_of_nodes, dtype=np.int32)
    edge_source = torch.tensor(source_positions, dtype=torch.long)
    edge_target = torch.tensor(target_positions, dtype=torch.long)
    for seeds in seeds_of_perturbation.values():
        reached = forward_reachable_nodes(edge_source, edge_target, torch.tensor(sorted(seeds), dtype=torch.long),
                                          number_of_nodes, maximum_steps=None)
        reach_count += reached.numpy().astype(np.int32)
    candidates = candidate_mask(number_of_nodes, reach_count,
                                nodes.node_type.isin(COMPOUND_AND_ALLELE_NODE_TYPES).to_numpy())
    neighbours = neighbour_lists_from_edges(source_positions, target_positions, number_of_nodes)

    generator = np.random.default_rng(arguments.seed)
    summary = {"graph_dir": str(arguments.graph_dir), "nodes": number_of_nodes, "candidates": int(candidates.sum()),
               "seed": arguments.seed, "shapes": []}
    for number_of_modules, module_size in DEFAULT_SHAPES:
        result = null_draws_for_a_shape(neighbours, candidates, number_of_modules, module_size,
                                        arguments.draws, number_of_nodes, generator)
        summary["shapes"].append(result)
        print(f"  {number_of_modules:>4} modules of {module_size:>4}: "
              f"pair 95th {result['pair_agreement']['95']:.4f}, "
              f"best-match 95th {result['best_match_agreement']['95']:.4f}", flush=True)

    print(json.dumps(summary, indent=1))
    if arguments.output is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(json.dumps(summary, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
