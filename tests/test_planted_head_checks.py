"""Checks of experiments/run_planted_head_checks.py, the planted checks of decision 9.158 (16) to (19).

The checks are only evidence about the head as ruled if their pieces do what the rulings say: the attention of (18)
starts as the plain mean of the flipped values and moves toward the most or least moved member as its first query
number grows or falls; an unreached module reads 0 (9.158 (3)); the flip of (8) and (17) makes members moving in
opposite directions add; a hard-concrete link is exactly 0 or 1 at test time and is counted by the L0 expectation of
HardConcreteNodeGate; and a node whose response is zero has a zero value and a zero second key, as the encoder's node
state is zero there. No full run is made here.
"""
from __future__ import annotations

import math

import numpy as np
import pytest
import torch

from experiments.run_planted_head_checks import (
    ATTENTION_ARMS,
    LEAST_MOVED,
    LINK_ARMS,
    AttentionCheckSettings,
    AttentionReadout,
    LinkCheckHead,
    LinkCheckSettings,
    SymptomWorld,
    curve_stability,
    fit_attention_check,
    fit_link_check,
    least_moved_value,
    log_alpha_with_expected_gate,
    masked_softmax,
    member_signs_against_centroid,
    planted_activation,
    planted_symptoms,
    render_attention_check,
    render_link_check,
    restart_jaccard,
    trimmed_rows,
    with_least_moved_modules,
)
from experiments.run_planted_module_readout_test import WorldSettings, build_world, masked_statistic, trimmed_world
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import (
    HARD_CONCRETE_STRETCH_HIGH,
    HARD_CONCRETE_STRETCH_LOW,
)

SMALL_WORLD = WorldSettings(num_nodes=120, modules_per_kind=1, members_per_module=8, num_test_perturbations=60)


def random_state_gain(num_node_types: int = 4, width: int = 8, seed: int = 0) -> torch.Tensor:
    generator = torch.Generator().manual_seed(seed)
    return (0.5 + torch.rand(num_node_types, width, generator=generator, dtype=torch.float64))


def random_members(num_perturbations: int = 6, num_modules: int = 3, num_members: int = 5, seed: int = 0):
    generator = torch.Generator().manual_seed(seed)
    values = torch.randn(num_perturbations, num_modules, num_members, generator=generator, dtype=torch.float64)
    reached = torch.rand(num_perturbations, num_modules, num_members, generator=generator) < 0.7
    reached[:, 0, 0] = True
    member_type = torch.randint(0, 4, (num_modules, num_members), generator=generator)
    signs = torch.where(torch.rand(num_modules, num_members, generator=generator) < 0.5, -1.0, 1.0).double()
    return values, reached, member_type, signs


def readout(arm: str = "attention_as_ruled", num_modules: int = 3) -> AttentionReadout:
    return AttentionReadout(arm, num_modules, random_state_gain()).double()


def pooled(model: AttentionReadout, values, reached, member_type, signs) -> torch.Tensor:
    weight, value = model.attention_and_values(values, reached, member_type, signs)
    return (weight * value).sum(dim=-1)


def test_the_attention_at_a_zero_query_is_the_masked_mean_of_the_flipped_values():
    values, reached, member_type, signs = random_members()
    model = readout()
    assert torch.all(model.query == 0)
    expected = masked_statistic(values * signs[None], reached, "mean")
    assert torch.allclose(pooled(model, values, reached, member_type, signs), expected, atol=1e-10)


def test_a_large_first_query_number_reads_the_most_moved_member_and_a_large_negative_one_the_least():
    values = torch.tensor([[[0.3, -2.0, 1.1, 0.05, -0.6]]], dtype=torch.float64)
    reached = torch.tensor([[[True, True, True, True, False]]])
    member_type = torch.zeros(1, 5, dtype=torch.long)
    signs = torch.tensor([[1.0, -1.0, 1.0, 1.0, 1.0]], dtype=torch.float64)
    model = readout("one_number_pooling", num_modules=1)
    with torch.no_grad():
        model.query.fill_(200.0)
    assert pooled(model, values, reached, member_type, signs).item() == pytest.approx(2.0, abs=1e-6)  # -2.0 flipped
    with torch.no_grad():
        model.query.fill_(-200.0)
    assert pooled(model, values, reached, member_type, signs).item() == pytest.approx(0.05, abs=1e-6)  # -0.6 is unreached


@pytest.mark.parametrize("arm", ATTENTION_ARMS)
def test_an_unreached_module_reads_zero_and_passes_finite_gradients(arm):
    values, reached, member_type, signs = random_members(seed=2)
    reached[:, 1] = False
    model = readout(arm)
    with torch.no_grad():
        model.query.normal_()
    logit = model.activation_logit(values, reached, member_type, signs)
    assert torch.all(pooled(model, values, reached, member_type, signs)[:, 1] == 0)
    assert torch.all(logit[:, 1] == model.readout_bias[1])
    logit.sum().backward()
    assert all(torch.isfinite(parameter.grad).all() for parameter in model.parameters() if parameter.grad is not None)


def test_the_masked_softmax_puts_no_weight_on_unreached_members():
    score = torch.tensor([[1.0, 5.0, -2.0]])
    weight = masked_softmax(score, torch.tensor([[True, False, True]]))
    assert weight[0, 1] == 0 and weight.sum().item() == pytest.approx(1.0)
    assert torch.all(masked_softmax(score, torch.zeros(1, 3, dtype=torch.bool)) == 0)


def test_the_flip_leaves_agreeing_members_alone_and_makes_an_anti_correlated_pair_add():
    generator = torch.Generator().manual_seed(0)
    shared = torch.randn(40, generator=generator, dtype=torch.float64)
    agreeing = torch.stack([shared * scale + 0.1 * torch.randn(40, generator=generator, dtype=torch.float64) for scale in (1.0, 0.5, 2.0)])
    assert torch.all(member_signs_against_centroid(agreeing[None], passes=3) == 1)
    pair = torch.stack([shared, -shared])[None]  # [1, 2, P]
    signs = member_signs_against_centroid(pair, passes=3)[0]
    assert signs[0] == -signs[1]
    responses = pair[0, :, 0]  # one perturbation: x and -x
    assert responses.sum().item() == pytest.approx(0.0)
    assert abs((signs * responses).sum().item()) == pytest.approx(2 * abs(responses[0].item()))


def test_a_member_with_a_zero_profile_counts_as_agreeing():
    profiles = torch.tensor([[[1.0, 2.0, -1.0], [0.0, 0.0, 0.0]]])
    assert torch.equal(member_signs_against_centroid(profiles, passes=3), torch.tensor([[1.0, 1.0]]))


def test_the_value_and_the_second_key_are_zero_where_the_response_is_zero():
    values, _, member_type, _ = random_members(seed=3)
    values[0, 0, 0] = 0.0
    model = readout("attention_as_ruled")
    with torch.no_grad():
        model.value_weight.normal_()
    state = model.node_state(values, member_type)
    assert torch.all(state[0, 0, 0] == 0)
    assert model.member_value(state, member_type)[0, 0, 0].item() == 0.0
    assert model.second_key(state, member_type)[0, 0, 0].item() == 0.0
    assert torch.all(model.member_value(state, member_type)[values != 0] != 0)


def test_the_value_starts_as_the_response():
    values, _, member_type, _ = random_members(seed=4)
    model = readout()
    state = model.node_state(values, member_type)
    assert torch.allclose(model.member_value(state, member_type), values, atol=1e-12)


def test_hard_concrete_links_are_exactly_zero_or_one_at_test_time_and_counted_by_the_l0_expectation():
    head = LinkCheckHead("hard_concrete_links", num_modules=2, num_symptoms=4).eval()
    log_alpha = torch.tensor([[-6.0, -2.5, -2.3, 0.0], [2.3, 2.5, 6.0, -1.0]])
    with torch.no_grad():
        head.link_gate.log_alpha.copy_(log_alpha)
    links = head.test_time_links()
    # clamp(1.2 sigmoid(log alpha) - 0.1, 0, 1) is 0 where sigmoid(log alpha) <= 1/12, so below -log 11, and 1 where it is
    # at least 11/12, so above +log 11
    boundary = math.log(HARD_CONCRETE_STRETCH_HIGH / -HARD_CONCRETE_STRETCH_LOW)
    assert boundary == pytest.approx(math.log(11.0))
    assert torch.all(links[log_alpha <= -boundary] == 0) and torch.all(links[log_alpha >= boundary] == 1)
    fractional = log_alpha.abs() < boundary
    assert torch.all((links[fractional] > 0) & (links[fractional] < 1))
    temperature = head.link_gate.temperature
    shift = temperature * math.log(-HARD_CONCRETE_STRETCH_LOW / HARD_CONCRETE_STRETCH_HIGH)
    assert head.expected_open_links().item() == pytest.approx(torch.sigmoid(log_alpha - shift).sum().item(), rel=1e-6)
    head.train()
    sample = head.training_links()
    assert sample.shape == (2, 4) and torch.all((sample >= 0) & (sample <= 1))


def test_sigmoid_links_start_at_the_built_heads_logit_and_have_no_l0_count():
    head = LinkCheckHead("sigmoid_links", num_modules=2, num_symptoms=3)
    assert torch.all(head.link_logit == -3.0)
    assert head.expected_open_links() is None


def test_the_matched_start_has_the_sigmoid_arms_expected_link():
    log_alpha = log_alpha_with_expected_gate(1.0 / (1.0 + math.exp(3.0)))
    head = LinkCheckHead("hard_concrete_links", num_modules=1, num_symptoms=1)
    with torch.no_grad():
        head.link_gate.log_alpha.fill_(log_alpha)
    assert head.link_gate.expected_gate().item() == pytest.approx(1.0 / (1.0 + math.exp(3.0)), abs=1e-6)


def test_the_planted_activation_reproduces_the_worlds_planted_probability():
    world = build_world(SMALL_WORLD, 80, seed=3)
    activation = planted_activation(world.planted_value, world.planted_module_reached, SMALL_WORLD)
    probability = 1.0 - (1.0 - SMALL_WORLD.planted_leak) * (1.0 - SMALL_WORLD.planted_link * activation)
    assert torch.allclose(probability, world.planted_probability, atol=1e-7)


def test_the_least_moved_member_is_the_reached_one_nearest_zero():
    values = torch.tensor([[0.4, -0.1, 0.05, 2.0], [1.0, 2.0, 3.0, 4.0]])
    mask = torch.tensor([[True, True, False, True], [False, False, False, False]])
    assert least_moved_value(values, mask).tolist() == pytest.approx([-0.1, 0.0])


def test_least_moved_modules_are_appended_without_changing_the_worlds_own():
    world = build_world(SMALL_WORLD, 80, seed=6)
    extended = with_least_moved_modules(world, SMALL_WORLD, seed=6)
    count = len(world.module_kind)
    assert extended.module_kind == world.module_kind + [LEAST_MOVED] * SMALL_WORLD.modules_per_kind
    assert np.array_equal(extended.module_members[:count], world.module_members)
    assert torch.equal(extended.labels[:, :count], world.labels)
    assert torch.equal(extended.planted_probability[:, :count], world.planted_probability)


def test_the_planted_symptoms_link_each_module_to_one_to_three_symptoms():
    world = build_world(SMALL_WORLD, 80, seed=7)
    symptoms = planted_symptoms(world, SMALL_WORLD, LinkCheckSettings(), seed=7)
    links_per_module = symptoms.planted_links.sum(axis=1)
    assert links_per_module.min() >= 1 and links_per_module.max() <= 3
    assert torch.all(symptoms.symptom_probability >= SMALL_WORLD.planted_leak - 1e-6)
    assert torch.all(symptoms.symptom_probability <= 1.0)


def test_trimmed_rows_are_the_rows_trimmed_world_keeps():
    world = build_world(SMALL_WORLD, 100, seed=8)
    trimmed = trimmed_world(world, 30, SMALL_WORLD.num_test_perturbations)
    assert torch.equal(world.labels[trimmed_rows(100, 30, SMALL_WORLD.num_test_perturbations)], trimmed.labels)


def test_curve_stability_reads_rises_after_the_burn_in_only():
    stability = curve_stability([5.0, 6.0, 4.0, 3.0, 3.0, 2.0], burn_in=2, window=2)
    assert stability["non_increasing_after_burn_in"] is True
    rising = curve_stability([5.0, 4.0, 3.0, 3.5, 2.0], burn_in=1, window=2)
    assert rising["non_increasing_after_burn_in"] is False and rising["share_of_epochs_rising_after_burn_in"] == pytest.approx(1 / 3)


def test_restart_jaccard_compares_restarts_on_one_world_only():
    runs = [{"world_seed": 0, "open_links": [[0, 1], [1, 2]]}, {"world_seed": 0, "open_links": [[0, 1]]},
            {"world_seed": 1, "open_links": []}, {"world_seed": 1, "open_links": []}]
    mean, spread = restart_jaccard(runs)
    assert mean == pytest.approx((0.5 + 1.0) / 2) and spread == pytest.approx(0.25)


def test_short_fits_of_both_checks_score_and_render():
    link_world = build_world(SMALL_WORLD, 100, seed=5)
    symptoms = planted_symptoms(link_world, SMALL_WORLD, LinkCheckSettings(), seed=5)
    rows = trimmed_rows(100, 40, SMALL_WORLD.num_test_perturbations)
    trimmed_symptoms = SymptomWorld(symptoms.planted_links, symptoms.symptom_probability[rows], symptoms.symptom_labels[rows])
    link_settings = LinkCheckSettings(epochs=4, burn_in_epochs=1, final_window_epochs=2)
    link_runs = [fit_link_check(trimmed_world(link_world, 40, SMALL_WORLD.num_test_perturbations), trimmed_symptoms, arm, 0.2, 40, 5, restart, link_settings)
                 for arm in LINK_ARMS for restart in (0, 1)]
    # until 5 December 2026 this asserted only that recall is not None, which it always is (planted links exist)
    for run in link_runs:
        assert len(run["symptoms"]) == link_settings.num_symptoms and run["open_link_count"] == len(run["open_links"])
        true_open = run["recall"] * run["planted_link_count"]
        assert 0.0 <= run["recall"] <= 1.0 and true_open == pytest.approx(round(true_open)), "a share of the planted links"
        assert run["precision"] is None or run["precision"] * run["open_link_count"] == pytest.approx(true_open)
    attention_world = trimmed_world(with_least_moved_modules(build_world(SMALL_WORLD, 100, seed=5), SMALL_WORLD, seed=5), 40,
                                    SMALL_WORLD.num_test_perturbations)
    attention_runs = [fit_attention_check(attention_world, arm, 0.2, 40, 0, AttentionCheckSettings(epochs=3)) for arm in ATTENTION_ARMS]
    assert all([module["kind"] for module in run["modules"]] == attention_world.module_kind for run in attention_runs)
    assert all(len(run["modules"][0]["query"]) == (1 if run["arm"] == "one_number_pooling" else 2) for run in attention_runs)
    assert render_link_check(link_runs, [40], [0.2], list(LINK_ARMS), link_settings)
    assert render_attention_check(attention_runs, [40], [0.2], list(ATTENTION_ARMS))
