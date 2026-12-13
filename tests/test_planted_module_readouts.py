"""Checks of experiments/run_planted_module_readout_test.py, the planted test of decision 9.158's module readout.

The test is only evidence about 9.158's menu (replaced by the attention of 9.158 (19) on 1 December 2026; the
results stand as history) if its statistics are the menu's, so the first check feeds the same
values to the experiment's masked statistics and to the encoder's CrossRelationAggregator (members standing in for
relations) and requires the same answer.
"""
from __future__ import annotations

import math

import numpy as np
import pytest
import torch

from experiments.run_planted_module_readout_test import (
    FIRST_TYPE,
    MODULE_KINDS,
    READOUTS,
    SECOND_TYPE,
    ModuleReadout,
    TrainingSettings,
    WorldSettings,
    build_world,
    churned_members,
    fit_and_score,
    masked_statistic,
    trimmed_world,
    truncated_linear_response,
    weighted_statistic,
)
from mechanistic_pathway_learning.models.linear_response_encoder import MIXTURE_STATISTICS, CrossRelationAggregator

SMALL_WORLD = WorldSettings(num_nodes=120, modules_per_kind=1, members_per_module=8, num_test_perturbations=60)


def random_members(num_perturbations: int = 5, num_modules: int = 4, num_members: int = 7, seed: int = 0):
    generator = torch.Generator().manual_seed(seed)
    values = torch.randn(num_perturbations, num_modules, num_members, generator=generator, dtype=torch.float64)
    mask = torch.rand(num_modules, num_members, generator=generator) < 0.6
    mask[0] = False  # a module no perturbation reaches
    mask[1, 0] = True
    return values, mask


@pytest.mark.parametrize("statistic", MIXTURE_STATISTICS)
def test_the_masked_statistics_are_the_encoders_menu(statistic):
    values, mask = random_members()
    aggregator = CrossRelationAggregator(num_node_types=1, propagation_channels=1, statistics=(statistic,)).double()
    power_exponent = 3.0
    if statistic == "power_mean":
        with torch.no_grad():
            aggregator.log_power_mean_exponent.fill_(math.log(power_exponent))
    # relation_messages [R, N, B, C]: members as relations, modules as nodes, perturbations as the batch
    relation_messages = values.permute(2, 1, 0)[..., None]
    from_aggregator = aggregator(relation_messages, mask.T, torch.zeros(mask.shape[0], dtype=torch.long))[..., 0].T  # [P, K]
    from_experiment = masked_statistic(values, mask[None].expand_as(values), statistic, power_exponent)
    assert torch.allclose(from_experiment, from_aggregator, atol=1e-10)


@pytest.mark.parametrize("statistic", ["mean", "signed_maximum_magnitude", "power_mean", "signed_standard_deviation"])
def test_equal_member_weights_give_the_unweighted_statistic(statistic):
    values, mask = random_members(seed=1)
    mask = mask[None].expand_as(values)
    unweighted = masked_statistic(values, mask, statistic, 2.0)
    weighted = weighted_statistic(values, mask, torch.full_like(values, 0.7), statistic, 2.0)
    assert torch.allclose(weighted, unweighted, atol=1e-10)


def test_the_weighted_median_follows_the_weights():
    values = torch.tensor([[[-3.0, 1.0, 2.0, 10.0]]])
    mask = torch.ones_like(values, dtype=torch.bool)
    assert weighted_statistic(values, mask, torch.tensor([[[1.0, 1.0, 1.0, 1.0]]]), "median").item() == 1.0
    assert weighted_statistic(values, mask, torch.tensor([[[0.1, 0.1, 0.1, 5.0]]]), "median").item() == 10.0


def test_equal_weights_give_the_unweighted_median_only_at_an_odd_count():
    """weighted_statistic's docstring (corrected 5 December 2026): at an even count of reached members the weighted
    median with equal weights is the lower middle value, the unweighted median the mean of the two middle values."""
    even = torch.tensor([[[-3.0, 1.0, 2.0, 10.0]]])
    even_mask = torch.ones_like(even, dtype=torch.bool)
    assert masked_statistic(even, even_mask, "median").item() == 1.5
    assert weighted_statistic(even, even_mask, torch.ones_like(even), "median").item() == 1.0
    odd = torch.tensor([[[-3.0, 1.0, 2.0, 10.0]]])
    odd_mask = torch.tensor([[[True, True, True, False]]])
    assert masked_statistic(odd, odd_mask, "median").item() == 1.0
    assert weighted_statistic(odd, odd_mask, torch.ones_like(odd), "median").item() == 1.0


@pytest.mark.parametrize("statistic", MIXTURE_STATISTICS)
def test_a_module_reached_at_no_member_has_value_zero(statistic):
    values, mask = random_members()
    mask = mask[None].expand_as(values)
    assert torch.all(masked_statistic(values, mask, statistic, 2.0)[:, 0] == 0)
    assert torch.all(weighted_statistic(values, mask, torch.rand_like(values), statistic, 2.0)[:, 0] == 0)


def test_the_planted_world_has_connected_modules_and_exact_zeros_beyond_reach():
    world = build_world(SMALL_WORLD, 80, seed=3)
    is_edge = world.signed_adjacency != 0
    for members, kind in zip(world.module_members, world.module_kind):
        types = world.node_type[members]
        assert (types == FIRST_TYPE).sum() >= 2 and (types == SECOND_TYPE).sum() >= 2
        connected, frontier = {int(members[0])}, [int(members[0])]
        while frontier:
            node = frontier.pop()
            for neighbour in members[is_edge[node, members]]:
                if int(neighbour) not in connected:
                    connected.add(int(neighbour))
                    frontier.append(int(neighbour))
        assert connected == set(members.tolist()), f"module of kind {kind} is not connected"
    assert world.module_kind == [kind for kind in MODULE_KINDS for _ in range(SMALL_WORLD.modules_per_kind)]
    # a single source: every node further than propagation_hops from it has a response of exactly zero
    source = np.zeros((1, SMALL_WORLD.num_nodes))
    source[0, 0] = 1.0
    field = truncated_linear_response(world.signed_adjacency, source, SMALL_WORLD)[0]
    distance = np.full(SMALL_WORLD.num_nodes, np.inf)
    distance[0], frontier = 0, [0]
    while frontier:
        following = []
        for node in frontier:
            for neighbour in np.flatnonzero(is_edge[node]):
                if distance[neighbour] == np.inf:
                    distance[neighbour] = distance[node] + 1
                    following.append(neighbour)
        frontier = following
    assert np.all(field[distance > SMALL_WORLD.propagation_hops] == 0)


def test_churn_replaces_members_with_nodes_adjacent_to_the_module():
    world = build_world(SMALL_WORLD, 20, seed=4)
    churned = churned_members(world, 0.25, np.random.default_rng(0))
    for k, members in enumerate(world.module_members):
        newcomers = set(churned[k].tolist()) - set(members.tolist())
        assert len(newcomers) == min(round(0.25 * len(members)), len(world.module_boundary[k]))
        assert newcomers <= set(world.module_boundary[k].tolist())
        assert len(set(churned[k].tolist())) == len(members)
    assert np.array_equal(churned_members(world, 0.0, np.random.default_rng(0)), world.module_members)


def test_the_convolution_starts_as_the_identity():
    readout = ModuleReadout("menu_member_weights_and_convolution", num_modules=2, num_node_types=4, settings=TrainingSettings())
    values = torch.randn(3, 2, 5)
    reached = torch.ones(3, 2, 5, dtype=torch.bool)
    member_type = torch.zeros(2, 5, dtype=torch.long)
    convolved, _ = readout.convolved(values, reached, member_type, torch.ones(2, 5, 5))
    assert torch.equal(convolved, values)


@pytest.mark.parametrize("readout", READOUTS)
def test_a_short_fit_scores_every_module(readout):
    world = trimmed_world(build_world(SMALL_WORLD, 100, seed=5), 40, SMALL_WORLD.num_test_perturbations)
    run = fit_and_score(world, readout, 0.2, 40, seed=0, settings=TrainingSettings(epochs=3))
    assert [module["kind"] for module in run["modules"]] == world.module_kind
    assert all(abs(sum(module["mixture_weight"].values()) - 1.0) < 1e-3 for module in run["modules"])


def test_the_reached_offset_applies_only_where_a_member_is_reached_and_not_in_the_control():
    values = torch.zeros(2, 1, 3)
    reached = torch.tensor([[[True, False, False]], [[False, False, False]]])
    member_type = torch.zeros(1, 3, dtype=torch.long)
    adjacency = torch.zeros(1, 3, 3)
    with_offset = ModuleReadout("menu", num_modules=1, num_node_types=4, settings=TrainingSettings())
    with torch.no_grad():
        with_offset.reached_offset.fill_(2.0)
    logit = with_offset.activation_logit(values, reached, member_type, adjacency)
    assert logit[0, 0].item() == 2.0 and logit[1, 0].item() == 0.0
    control = ModuleReadout("menu_without_reached_offset", num_modules=1, num_node_types=4, settings=TrainingSettings())
    assert control.reached_offset is None
    assert torch.all(control.activation_logit(values, reached, member_type, adjacency) == 0.0)


def test_the_page_reads_the_planted_ceiling_whichever_readouts_were_run():
    """render with --readouts leaving out READOUTS[0] and `menu` (fixed 5 December 2026): the planted ceiling, which does
    not depend on the readout, is read from the readout that was run instead of printing nan, and the mixture table of
    the `menu` readout is left out instead of printing nan%."""
    from experiments.run_planted_module_readout_test import render

    modules = [{"kind": kind, "spearman_with_planted_value": 0.5, "auroc": 0.7, "planted_auroc": 0.8,
                "largest_mixture_statistic": "mean"} for kind in MODULE_KINDS]
    runs = [{"num_training": 10, "readout": READOUTS[-1], "churn_rate": 0.0, "modules": modules}]
    page = render(runs, SMALL_WORLD, TrainingSettings(), [0], [10], [0.0],
                  {"module_reached_fraction": 0.5, "reached_member_fraction": 0.5}, "stamp", 1.0)
    assert "| mean | 0.800 |" in page
    assert "nan%" not in page and "Menu modules under the `menu` readout" not in page
