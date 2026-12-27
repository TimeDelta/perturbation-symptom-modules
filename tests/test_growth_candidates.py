"""The reach counts and candidate set growth reads (experiments/measure_growth_candidates.py)."""
from __future__ import annotations

import numpy as np
import torch

from mechanistic_pathway_learning.models.module_growth import MINIMUM_REACHING_PERTURBATIONS, candidate_mask

from experiments.measure_growth_candidates import reach_counts_over_perturbations, similarity_floors


def test_a_node_is_reached_once_per_perturbation_whose_cone_holds_it():
    # 0 -> 1 -> 2, and 3 -> 1. The walk runs to closure, so the perturbation seeded at 3 reaches 1 and then 2 as
    # well: node 2 is reached by both, which is the point to pin - reach is not one hop.
    edge_source = torch.tensor([0, 1, 3], dtype=torch.long)
    edge_target = torch.tensor([1, 2, 1], dtype=torch.long)
    counts, cone_sizes = reach_counts_over_perturbations(edge_source, edge_target,
                                                         {"a": {0}, "b": {3}}, number_of_nodes=4)
    assert counts.tolist() == [1, 2, 2, 1]  # the seeds count themselves, as the primitive's docstring says
    assert cone_sizes == [3, 3]             # {0,1,2} and {3,1,2}


def test_the_hop_bound_can_only_shrink_a_cone():
    edge_source = torch.tensor([0, 1, 2], dtype=torch.long)
    edge_target = torch.tensor([1, 2, 3], dtype=torch.long)
    closure, _ = reach_counts_over_perturbations(edge_source, edge_target, {"a": {0}}, 4)
    one_hop, _ = reach_counts_over_perturbations(edge_source, edge_target, {"a": {0}}, 4, maximum_steps=1)
    assert closure.tolist() == [1, 1, 1, 1]
    assert one_hop.tolist() == [1, 1, 0, 0]
    assert (one_hop <= closure).all()


def test_the_reach_rule_and_the_node_type_rule_compose():
    counts = np.array([5, 1, 3, 0], dtype=np.int32)
    is_compound_or_allele = np.array([True, False, False, False])
    candidates = candidate_mask(4, counts, is_compound_or_allele)
    # node 0 clears the reach rule but is a compound; node 1 and 3 fall to the reach rule; only node 2 survives
    assert candidates.tolist() == [False, False, True, False]
    assert MINIMUM_REACHING_PERTURBATIONS == 2


def test_the_floor_falls_as_the_profile_gains_columns():
    """9.158 (10): 1 - N^(-2/n). More columns means a lower bar, which is why question 4's reduction matters."""
    floors = similarity_floors(38_900, (42, 84, 168))
    assert floors["42"] > floors["84"] > floors["168"]
    assert abs(floors["42"] - 0.3955) < 1e-3 and abs(floors["168"] - 0.1182) < 1e-3
    # one column makes the floor 1, so nothing can ever join: the degenerate end the reduction must not reach
    assert similarity_floors(38_900, (1,))["1"] == 1.0 - 38_900 ** -2.0
