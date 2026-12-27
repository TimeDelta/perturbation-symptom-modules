"""Reach counts and the growth candidate set on a built graph, for decision 9.150's rule and 9.158 (10)'s floor.

Why this exists. `module_growth.candidate_mask` takes a `reaching_perturbation_count` and nothing in the repository
supplied one: growth could not be called on the real graph with the reach rule applied, only with it switched off.
This script computes the counts, so the rule of 9.150 ("a node fewer than two training perturbations reach is never a
member") can be applied and measured. Written 27 December 2026 while wiring growth into the training loop.

What reach means here. A perturbation reaches a node when the node lies in the perturbation's forward cone, computed
by `forward_cone_divisor.forward_reachable_nodes` with `maximum_steps=None`. That is the repository's own primitive
and its own default: its docstring says closure "is the right default because the fixed point is the limit of that
walk". Passing `--maximum-steps` bounds the walk instead, which is how to see what a hop-bounded reading would give.

What it reports, and the limit on reading it. The candidate count N feeds 9.158 (10)'s floor, 1 - N^(-2/n), so the
table of floors against the profile columns n is printed with it. The perturbations are every one the evidence
records carry, not the training slice alone, so the counts are an upper bound on the training reach; on the v0.5
release the cones are so nearly identical that the bound is tight, but on another graph it need not be.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from mechanistic_pathway_learning.models.forward_cone_divisor import forward_reachable_nodes
from mechanistic_pathway_learning.models.module_growth import MINIMUM_REACHING_PERTURBATIONS, candidate_mask

# the node types that may never be a seed or a member (the owner, 20 November 2026)
COMPOUND_AND_ALLELE_NODE_TYPES = ("drug", "allele")
# the profile-column counts the floor is reported at: the symptoms alone, and the symptoms times the channel counts
# the encoder returns. Decision 9.158 (20) leaves the channel reduction of the profile VALUE unstated, which is why
# both ends are printed rather than one.
PROFILE_COLUMN_COUNTS_REPORTED = (42, 84, 168)


def reach_counts_over_perturbations(edge_source: torch.Tensor, edge_target: torch.Tensor,
                                   seeds_of_perturbation: dict[str, set[int]], number_of_nodes: int,
                                   maximum_steps: int | None = None) -> tuple[np.ndarray, list[int]]:
    """([N] int32 count of the perturbations reaching each node, the size of each perturbation's cone)."""
    reach_count = np.zeros(number_of_nodes, dtype=np.int32)
    cone_sizes: list[int] = []
    for _, seeds in sorted(seeds_of_perturbation.items()):
        reached = forward_reachable_nodes(edge_source, edge_target, torch.tensor(sorted(seeds), dtype=torch.long),
                                          number_of_nodes, maximum_steps=maximum_steps)
        reach_count += reached.numpy().astype(np.int32)
        cone_sizes.append(int(reached.sum()))
    return reach_count, cone_sizes


def similarity_floors(number_of_candidates: int, profile_column_counts: tuple[int, ...]) -> dict[str, float]:
    """9.158 (10)'s floor on the squared similarity, at each profile-column count."""
    return {str(columns): float(1.0 - number_of_candidates ** (-2.0 / columns)) for columns in profile_column_counts}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph_full"))
    parser.add_argument("--evidence-records", type=Path,
                        default=Path("data/processed/evidence_full/evidence_records.parquet"))
    parser.add_argument("--maximum-steps", type=int, default=None,
                        help="bound the cone walk to this many hops; the default walks to closure, as the encoder's cone does")
    parser.add_argument("--output", type=Path, default=None, help="write the summary as JSON here as well as printing it")
    arguments = parser.parse_args()

    nodes = pd.read_parquet(arguments.graph_dir / "nodes.parquet", columns=["node_id", "node_type"])
    edges = pd.read_parquet(arguments.graph_dir / "edges.parquet", columns=["source_id", "target_id"])
    index_of_node = {str(node_id): position for position, node_id in enumerate(nodes.node_id)}
    number_of_nodes = len(nodes)
    edge_source = torch.tensor([index_of_node[str(source)] for source in edges.source_id], dtype=torch.long)
    edge_target = torch.tensor([index_of_node[str(target)] for target in edges.target_id], dtype=torch.long)

    records = pd.read_parquet(arguments.evidence_records,
                              columns=["perturbation_id", "perturbation_nodes"])
    seeds_of_perturbation: dict[str, set[int]] = {}
    seed_references_not_in_the_graph = 0
    for perturbation_id, node_json in zip(records.perturbation_id, records.perturbation_nodes):
        entries = json.loads(node_json)
        seeds = [index_of_node[entry[0]] for entry in entries if entry[0] in index_of_node]
        seed_references_not_in_the_graph += len(entries) - len(seeds)
        if seeds:
            seeds_of_perturbation.setdefault(str(perturbation_id), set()).update(seeds)

    reach_count, cone_sizes = reach_counts_over_perturbations(edge_source, edge_target, seeds_of_perturbation,
                                                              number_of_nodes, arguments.maximum_steps)
    is_compound_or_allele = nodes.node_type.isin(COMPOUND_AND_ALLELE_NODE_TYPES).to_numpy()
    candidates = candidate_mask(number_of_nodes, reach_count, is_compound_or_allele)
    number_of_candidates = int(candidates.sum())

    summary = {
        "graph_dir": str(arguments.graph_dir),
        "maximum_steps": arguments.maximum_steps,
        "nodes": number_of_nodes,
        "edges": int(len(edges)),
        "perturbations_with_a_seed_in_the_graph": len(seeds_of_perturbation),
        "perturbations_in_the_records": int(records.perturbation_id.nunique()),
        "seed_references_not_in_the_graph": seed_references_not_in_the_graph,
        "cone_size_minimum": int(min(cone_sizes)),
        "cone_size_median": float(np.median(cone_sizes)),
        "cone_size_maximum": int(max(cone_sizes)),
        "nodes_reached_by_at_least_one": int((reach_count >= 1).sum()),
        "nodes_reached_by_at_least_the_minimum": int((reach_count >= MINIMUM_REACHING_PERTURBATIONS).sum()),
        "nodes_reached_by_none": int((reach_count == 0).sum()),
        "nodes_removed_by_the_minimum_alone": int((reach_count >= 1).sum()) - int((reach_count >= MINIMUM_REACHING_PERTURBATIONS).sum()),
        "reach_count_median": float(np.median(reach_count)),
        "compound_or_allele_nodes": int(is_compound_or_allele.sum()),
        "candidates": number_of_candidates,
        "similarity_floor_on_the_square_by_profile_columns": similarity_floors(number_of_candidates,
                                                                              PROFILE_COLUMN_COUNTS_REPORTED),
    }
    print(json.dumps(summary, indent=1))
    if arguments.output is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(json.dumps(summary, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
