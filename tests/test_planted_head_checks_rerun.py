"""Checks of experiments/run_planted_head_checks_rerun.py, the rerun of the planted head checks under decisions 9.159
and 9.160.

The rerun is only evidence about the rulings if its pieces do what the rulings say: the planted activation takes the
head's own form on every row once the reach step is gone (9.160 (11)); the number cost is the exact integral over a
link's strength under the stated prior (9.160 (7)); P is counted in both of 9.160 (4)'s forms; a module's sign is
carried forward across a change of membership (9.159 (11)); the two-head arm can form a difference within a module
(9.159 (6), (12)); two empty open sets count as a failure of agreement (9.159 (10)); layer 1's joint fit runs to its
stated criterion and records how it stopped; a module's number cost is the exact integral even far out in the prior's
tail (9.160 (8)); each arm of 9.160 (16) is fitted with the propensity its labels were made with; a trained fit saves
the gate and the strength apart; and the page says which fits came from the results file and what each time covers.
No full run is made here.
"""
from __future__ import annotations

import math
from argparse import Namespace
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest
import torch
from scipy.special import betaln

from experiments.run_planted_head_checks import entry_loss, planted_activation
from experiments.run_planted_head_checks_rerun import (
    SCHEDULES,
    AttentionRerunSettings,
    LinkRerunSettings,
    MODULE_NUMBER_PRIOR_SD,
    PriceArm,
    RerunAttentionReadout,
    activation_description_length,
    activation_without_reach_step,
    attention_world,
    best_jaccard_match,
    carried_signs,
    cost_weight,
    evidenced_negatives_propensity,
    fit_attention_rerun,
    fit_trained_links,
    fixed_channel_expansion,
    flip_signs_and_centroid,
    head_form_loss,
    joint_fit,
    job_key,
    kept_by_price,
    label_count_p,
    label_counts_on_reaching_rows,
    link_log_likelihood_grid,
    link_world,
    log_linear_integral,
    module_reversals,
    number_cost,
    one_number_cost,
    perturbation_sources,
    planted_activation_parameters,
    restart_agreement,
    run_time_text,
    schedule_agreement,
    signs_against_centroid,
    strength_grid,
    two_point_floor,
    unfinished_text,
)
from experiments.run_planted_module_readout_test import WorldSettings, build_world, truncated_linear_response

SMALL_WORLD = WorldSettings(num_nodes=120, modules_per_kind=1, members_per_module=8, num_test_perturbations=60)


# ---------------------------------------------------------------------------------------------------------------------
# The world without the reach step (9.160 (11))
# ---------------------------------------------------------------------------------------------------------------------

def test_the_planted_activation_takes_the_heads_form_on_unreached_rows():
    world = build_world(SMALL_WORLD, 200, seed=0)
    reached = world.planted_module_reached
    assert (~reached).any() and reached.any()
    activation = activation_without_reach_step(world.planted_value, reached, SMALL_WORLD)
    scale, bias = planted_activation_parameters(world.planted_value, reached, SMALL_WORLD)
    # the head reads an unreached module as value 0 (9.158 (3)), so as sigmoid(bias); the world now does the same
    assert torch.all(world.planted_value[~reached] == 0)
    assert torch.allclose(activation[~reached], torch.sigmoid(bias).expand_as(activation)[~reached])
    assert torch.allclose(activation, torch.sigmoid(scale * world.planted_value + bias))
    # on reached rows it is the 1 December activation, which gave an unreached row 0
    old = planted_activation(world.planted_value, reached, SMALL_WORLD)
    assert torch.allclose(activation[reached], old[reached], atol=1e-6)
    assert torch.all(old[~reached] == 0)


def test_the_heads_form_at_the_true_parameters_gives_the_planted_loss():
    lw = link_world(0, 100, 50, SMALL_WORLD, LinkRerunSettings())
    train = slice(0, 50)
    num_symptoms = lw.planted_strength.shape[1]
    truth_loss = head_form_loss(lw.world.planted_value[train].double(), lw.symptom_labels[train].double(), lw.true_scale.double(),
                                lw.true_bias.double(), torch.from_numpy(lw.planted_strength).double(),
                                torch.full((num_symptoms,), -math.log1p(-lw.leak), dtype=torch.float64))
    planted_loss = entry_loss(lw.symptom_probability[train].double(), lw.symptom_labels[train].double())
    assert float(truth_loss) == pytest.approx(float(planted_loss), rel=1e-5)
    assert set(np.unique(lw.planted_strength)) <= {0.0, 0.3, 0.9}  # 9.159 (2)


def test_the_joint_fit_runs_to_its_criterion_and_records_how_it_stopped():
    lw = link_world(0, 100, 50, SMALL_WORLD, LinkRerunSettings())
    train = slice(0, 50)
    num_symptoms = lw.planted_strength.shape[1]
    truth = {"scale": lw.true_scale.double(), "bias": lw.true_bias.double(), "links": torch.from_numpy(lw.planted_strength).double(),
             "leak_cost": torch.full((num_symptoms,), -math.log1p(-lw.leak), dtype=torch.float64)}
    module_value, labels = lw.world.planted_value[train], lw.symptom_labels[train]
    capped = joint_fit(module_value, labels, truth, iterations=5)
    assert capped["stop"] == "cap" and not capped["converged"] and capped["iterations"] == 5
    fitted = joint_fit(module_value, labels, truth, window=20)
    assert fitted["converged"] and fitted["stop"] in ("objective change", "L-BFGS-B convergence") and fitted["iterations"] > 5
    # the fit minimises the objective (Bernoulli loss plus 9.160's activation price), so the objective, not the pure
    # loss, is the quantity that cannot rise as the fit runs longer
    assert fitted["objective"] <= capped["objective"] + 1e-9
    assert fitted["objective"] == pytest.approx(fitted["loss"] + fitted["activation_price"])


def test_the_activation_price_is_the_sd_10_normal_prior_description_length():
    """9.160's activation half of the open-link price: per module's scale and bias, the code length -ln N(v; 0, sd^2)
    under sd MODULE_NUMBER_PRIOR_SD, summed over all modules. It is the MAP form of the same prior module_number_costs
    integrates (9.160 (8)) and grows with the square of a scale, so a scale that sharpens the sigmoid into a step is no
    longer free."""
    sd = MODULE_NUMBER_PRIOR_SD
    scale = torch.tensor([2.0, -15.0, 370.0], dtype=torch.float64)
    bias = torch.tensor([-1.0, 4.0, -577.0], dtype=torch.float64)
    numbers = scale.numel() + bias.numel()
    expected = 0.5 * ((scale / sd) ** 2 + (bias / sd) ** 2).sum().item() + numbers * math.log(sd * math.sqrt(2 * math.pi))
    assert float(activation_description_length(scale, bias)) == pytest.approx(expected)
    # a runaway scale (hundreds) costs hundreds of nats more than a planted-magnitude one, which is why it is capped
    planted = activation_description_length(torch.tensor([2.0, 4.0], dtype=torch.float64), torch.zeros(2, dtype=torch.float64))
    runaway = activation_description_length(torch.tensor([2.0, 370.0], dtype=torch.float64), torch.zeros(2, dtype=torch.float64))
    assert float(runaway) > float(planted) + 500


# ---------------------------------------------------------------------------------------------------------------------
# The number cost (9.160 (7)) and P (9.160 (4))
# ---------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("prior, log_normaliser", [("uniform", lambda a, b: betaln(a + 1, b + 1)),
                                                   ("arcsine", lambda a, b: betaln(a + 0.5, b + 0.5) - math.log(math.pi))])
def test_the_number_cost_is_the_exact_integral_in_a_closed_form_case(prior, log_normaliser):
    """With the module always fully active and no leak, p = l, so L(l) = a ln l + b ln(1 - l) and the integral of
    prior(l) exp(L) is a Beta function: R = L(a / (a + b)) - ln of it."""
    yes, no = 7, 3
    labels = torch.tensor([1.0] * yes + [0.0] * no, dtype=torch.float64)[:, None]
    activation = torch.ones(yes + no, 1, dtype=torch.float64)
    grid_values = link_log_likelihood_grid(activation, torch.full((1, 1), 0.5, dtype=torch.float64),
                                           torch.tensor([-40.0], dtype=torch.float64), labels, strength_grid())
    best = yes * math.log(yes / (yes + no)) + no * math.log(no / (yes + no))
    expected = best - log_normaliser(yes, no)
    assert float(number_cost(grid_values, prior)) == pytest.approx(expected, abs=5e-3)


def test_the_number_cost_does_not_depend_on_the_links_own_value_and_is_not_negative():
    generator = torch.Generator().manual_seed(0)
    activation = torch.rand(80, 3, generator=generator, dtype=torch.float64)
    labels = (torch.rand(80, 2, generator=generator, dtype=torch.float64) < 0.4).double()
    links = torch.rand(3, 2, generator=generator, dtype=torch.float64)
    first = number_cost(link_log_likelihood_grid(activation, links, torch.zeros(2, dtype=torch.float64), labels, strength_grid()), "uniform")
    moved = links.clone()
    moved[1, 0] = 0.0  # the link's own value is integrated over, so moving it leaves its own cost unchanged
    second = number_cost(link_log_likelihood_grid(activation, moved, torch.zeros(2, dtype=torch.float64), labels, strength_grid()), "uniform")
    assert float(first[1, 0]) == pytest.approx(float(second[1, 0]), abs=1e-9)
    assert torch.all(first > -1e-6)


@pytest.mark.parametrize("mode, curvature", [(0.0, 1.0), (5.0, 100.0), (900.0, 0.001), (900.0, 10.0), (-300.0, 0.5), (3.0, 0.0)])
def test_a_modules_number_cost_is_the_exact_integral_even_far_out_in_the_priors_tail(mode, curvature):
    """9.160 (8): with a Gaussian log likelihood of curvature c about m and a normal prior of sd s about 0, the cost is
    (1/2) ln(1 + c s^2) + (1/2) m^2 / (s^2 + 1/c), and 0 when the likelihood does not depend on the number. A value
    90 prior standard deviations out, as converged fits reached, made the earlier version take the logarithm of 0."""
    sd = 10.0
    exact = 0.5 * math.log1p(curvature * sd ** 2) + (0.5 * mode ** 2 / (sd ** 2 + 1 / curvature) if curvature > 0 else 0.0)
    cost = one_number_cost(lambda value: -0.5 * curvature * (value - mode) ** 2 - 1234.5, mode, sd)
    assert cost == pytest.approx(exact, abs=1e-3)


def test_the_log_linear_integral_is_exact_for_an_exponential_tail():
    points = np.array([0.0, 0.5, 40.0])
    log_values = -2.0 * points  # exp(-2 v) on [0, 40]: 1/2 (1 - exp(-80)); the trapezoid rule on the values gives about 0.375 + 9.9
    assert log_linear_integral(points, log_values) == pytest.approx(0.5, rel=1e-9)
    assert log_linear_integral(np.array([0.0, 1.0]), np.zeros(2)) == pytest.approx(1.0)


def test_both_forms_of_p_count_the_labels_of_the_perturbations_reaching_the_module():
    module_reached = torch.zeros(12, 2, dtype=torch.bool)
    module_reached[:10, 0] = True  # module 1 is reached nowhere
    labels = torch.tensor([1.0] * 6 + [0.0] * 4 + [1.0, 1.0])[:, None]  # the last two rows do not reach module 0
    n_yes, n_no = label_counts_on_reaching_rows(module_reached, labels)
    assert n_yes[0, 0] == 6 and n_no[0, 0] == 4
    assert float(label_count_p(n_yes, n_no, "min")[0, 0]) == 4.0
    assert float(label_count_p(n_yes, n_no, "harmonic")[0, 0]) == pytest.approx(6 * 4 / 10)
    # a module reached nowhere gives P = 0, taken as 1 so that (1/2) ln P is 0
    assert float(label_count_p(n_yes, n_no, "min")[1, 0]) == 1.0 and float(label_count_p(n_yes, n_no, "harmonic")[1, 0]) == 1.0
    with pytest.raises(ValueError):
        label_count_p(n_yes, n_no, "difference")


def test_the_subset_code_keeps_links_while_the_next_ones_code_length_is_paid():
    gains = np.zeros((4, 3))
    gains[0, 0], gains[1, 1] = 50.0, 0.5  # M = 12: the first link pays ln(12 / 1) = 2.48, the second would need ln(11 / 2)
    kept = kept_by_price(PriceArm("choice_only", "subset_code"), gains, {}, {}, 100)
    assert kept[0, 0] and kept.sum() == 1
    assert kept_by_price(PriceArm("original"), gains, {}, {}, 100).sum() == 1  # (1/2) ln 100 = 2.30


def test_the_subset_code_is_greedy_and_stops_at_the_first_link_that_does_not_pay():
    """kept_by_price's docstring (corrected 5 December 2026, which until then called the pass exact): with M = 4 the
    k-th link must pay ln((5 - k) / k), which is 1.39, 0.41, -0.41 and -1.39, so gains 2.0, 0.3, 0.3, 0.3 have margins
    0.61, -0.11, 0.71 and 1.69. The pass stops at the second link and keeps one; the exact minimum of the code keeps all
    four, the running sum of the margins being largest there."""
    gains = np.array([[2.0, 0.3], [0.3, 0.3]])
    kept = kept_by_price(PriceArm("choice_only", "subset_code"), gains, {}, {}, 100)
    assert kept[0, 0] and kept.sum() == 1
    margins = np.sort(gains.ravel())[::-1] - np.log((4 - np.arange(1, 5) + 1) / np.arange(1, 5))
    assert int(np.argmax(np.cumsum(margins))) + 1 == 4, "the exact minimum keeps every link"


def test_each_evidenced_negatives_arm_is_fitted_with_the_propensity_its_labels_were_made_with():
    """9.160 (16)'s arm: a yes is labelled when assessed (eps) or else with propensity c, so treating the evidenced
    negatives as unlabelled leaves a yes labelled with eps + (1 - eps) c, and that arm is fitted with it."""
    settings = LinkRerunSettings()
    c = settings.label_propensity
    for eps in settings.assessment_rates:
        assert evidenced_negatives_propensity(True, eps, c) == c
        assert evidenced_negatives_propensity(False, eps, c) == pytest.approx(eps + (1 - eps) * c)
    assert evidenced_negatives_propensity(False, 0.1, 0.5) == pytest.approx(0.55)
    assert evidenced_negatives_propensity(False, 0.3, 0.5) == pytest.approx(0.65)
    lw = link_world(0, 400, 400, SMALL_WORLD, settings)  # the labelled share of the yes labels, as the world draws them
    yes = lw.symptom_labels > 0.5
    for eps in settings.assessment_rates:
        share = float((lw.observations[eps][yes] == 1).double().mean())
        assert share == pytest.approx(evidenced_negatives_propensity(False, eps, c), abs=0.03)


def test_every_schedule_ends_at_the_full_cost_and_none_starts_there():
    epochs = 400
    for schedule in SCHEDULES:
        assert cost_weight(schedule, epochs // 2, epochs) == 1.0 and cost_weight(schedule, epochs - 1, epochs) == 1.0
    assert cost_weight("none", 0, epochs) == 1.0
    assert cost_weight("ramp", 0, epochs) == 0.0 and cost_weight("delay_then_ramp", epochs // 4, epochs) == 0.0


# ---------------------------------------------------------------------------------------------------------------------
# Stability (9.159 (10)) and the trained head (9.159 (16))
# ---------------------------------------------------------------------------------------------------------------------

def test_two_empty_open_sets_count_as_a_failure_of_agreement():
    empty = [{"world_seed": 0, "restart": restart, "open_links": []} for restart in (0, 1)]
    agreement, empty_pairs, pairs = restart_agreement(empty)
    assert agreement == 0.0 and empty_pairs == 1 and pairs == 1
    partial = [{"world_seed": 0, "restart": 0, "open_links": [[0, 0], [1, 1]]}, {"world_seed": 0, "restart": 1, "open_links": [[0, 0]]}]
    assert restart_agreement(partial)[:2] == (0.5, 0)
    same = [{"world_seed": 0, "restart": 0, "open_links": []}, {"world_seed": 0, "restart": 0, "open_links": []}]
    assert schedule_agreement(same) == (0.0, 1)


def test_a_short_trained_fit_records_both_values_of_every_link_and_its_stability():
    settings = replace(LinkRerunSettings(), epochs=6, steps_per_epoch=2)
    lw = link_world(0, 100, 50, SMALL_WORLD, settings)
    for form, arm in (("gate", PriceArm("ruled", "subset_code", "uniform", "P_kept", "min")), ("gate_times_strength", PriceArm("data_chosen", None, "uniform", "P_cancels"))):
        result = fit_trained_links(lw, form, "half_open", "ramp", arm, 0.2, 50, 0, 0, settings)
        test_time, expected = np.array(result["test_time_values"]), np.array(result["expected_values"])
        assert test_time.shape == expected.shape == lw.planted_strength.shape
        open_mask = np.zeros(test_time.shape, dtype=bool)
        for k, s in result["open_links"]:
            open_mask[k, s] = True
        assert len(result["open_links"]) == result["open_test_time"]["open"]
        assert np.all(test_time[~open_mask] == 0) and np.all(test_time[open_mask] >= 0)  # the values are rounded to 4 places
        assert np.all(expected >= 0) and np.all(expected <= 1)
        assert result["epochs_since_last_change"] >= 0 and result["switches_per_epoch_after_burn_in"] is not None
        # the gate and the strength saved apart: the expected link is the expected gate times the strength
        expected_gate = np.array(result["expected_gate_values"])
        strength = np.ones_like(expected_gate) if result["strength_values"] is None else np.array(result["strength_values"])
        assert (result["strength_values"] is None) == (form == "gate")
        assert np.allclose(expected_gate * strength, expected, atol=2e-4)
        assert np.allclose(np.array(result["test_time_gate_values"]) * strength, test_time, atol=2e-4)


# ---------------------------------------------------------------------------------------------------------------------
# Check B (9.159 (4) to (7), (11) to (15))
# ---------------------------------------------------------------------------------------------------------------------

def node_profiles(table: dict, members: np.ndarray) -> torch.Tensor:
    return torch.stack([torch.stack([table[int(node)] for node in row]) for row in members])  # [K, M, P]


def test_the_modules_sign_is_carried_forward_across_a_change_of_membership():
    direction = torch.tensor([1.0, -0.5, 2.0, 0.3, -1.0])
    table = {0: 3 * direction, 1: direction, 2: 1.1 * direction, 3: -direction, 4: -4 * direction}
    first_members, second_members = np.array([[0, 1, 2, 3]]), np.array([[1, 2, 3, 4]])
    first_signs, first_centroid, match = carried_signs(node_profiles(table, first_members), first_members, 3, None)
    assert match is None and first_signs.tolist() == [[1.0, 1.0, 1.0, -1.0]]
    # node 0 leaves and node 4, moving most and the other way, comes in: the 1 December rule starts the centroid at it
    # and reverses the whole module; the carried sign keeps every retained member's sign
    rule_signs, _ = flip_signs_and_centroid(node_profiles(table, second_members), 3)
    assert rule_signs.tolist() == [[-1.0, -1.0, 1.0, 1.0]]
    signs, centroid, match = carried_signs(node_profiles(table, second_members), second_members, 3, (first_members, first_centroid))
    assert match.tolist() == [0] and signs.tolist() == [[1.0, 1.0, -1.0, -1.0]]
    assert float((centroid * first_centroid).sum()) > 0
    assert module_reversals(rule_signs, second_members, first_signs, first_members, match).tolist() == [True]
    assert module_reversals(signs, second_members, first_signs, first_members, match).tolist() == [False]
    # at test, a member's sign is taken against the last training epoch's centroid
    assert signs_against_centroid(node_profiles(table, np.array([[4, 0]])), centroid).tolist() == [[-1.0, 1.0]]


def test_the_matching_across_epochs_takes_the_previous_module_sharing_most_members():
    previous = np.array([[0, 1, 2, 3], [10, 11, 12, 13]])
    now = np.array([[10, 11, 12, 20], [0, 1, 2, 21]])
    assert best_jaccard_match(now, previous).tolist() == [1, 0]


def readout(arm: str) -> RerunAttentionReadout:
    expansion, gain = fixed_channel_expansion(0, AttentionRerunSettings(), 4)
    return RerunAttentionReadout(arm, 1, expansion, gain, 0.5)


def members_moving_both_ways() -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    channels = torch.randn(1, 1, 4, 3, generator=torch.Generator().manual_seed(1))
    channels[..., 0] = torch.tensor([2.0, -2.0, 1.0, -1.0])
    return channels, torch.ones(1, 1, 4, dtype=torch.bool), torch.zeros(1, 4, dtype=torch.long), torch.ones(1, 4)


def test_the_value_starts_as_channel_zero_and_the_readings_match_the_node_state():
    model = readout("attention_with_type_key_bias")
    channels = torch.randn(3, 2, 5, 3, generator=torch.Generator().manual_seed(2))
    member_type = torch.randint(0, 4, (2, 5), generator=torch.Generator().manual_seed(3))
    state = model.node_state(channels, member_type)
    value_reading, key_reading = model.readings_per_channel()
    by_state_value = (state * model.value_weight[member_type][None]).sum(dim=-1)
    key_weight = model.key_weight[member_type]
    by_state_key = (state * key_weight[None]).sum(dim=-1) / key_weight.norm(dim=-1)[None]
    assert torch.allclose(by_state_value, channels[..., 0], atol=1e-5)
    assert torch.allclose((channels * value_reading[member_type][None]).sum(dim=-1), by_state_value, atol=1e-5)
    assert torch.allclose((channels * key_reading[member_type][None]).sum(dim=-1), by_state_key, atol=1e-5)
    assert torch.all(model.node_state(torch.zeros(1, 1, 1, 3), torch.zeros(1, 1, dtype=torch.long)) == 0)


def test_the_two_head_contrast_forms_a_difference_one_head_cannot():
    channels, reached, member_type, signs = members_moving_both_ways()
    model = readout("attention_contrast")
    with torch.no_grad():
        model.key_weight.copy_(model.value_weight)  # the second key then reads v itself, times a positive number
        model.query.zero_()
        model.query[0, 0, 1], model.query[0, 1, 1] = 50.0, -50.0  # head 0 to the member that rose most, head 1 to the one that fell most
        model.readout_scale.copy_(torch.tensor([[1.0, -1.0]]))
    with torch.no_grad():
        logit = model.activation_logit(*model.weights_and_values(channels, reached, member_type, signs))
    assert float(logit) == pytest.approx(4.0, abs=1e-3)  # 2 - (-2): the members' range, though their mean is 0
    single = readout("attention_as_ruled")
    for query in (-50.0, 0.0, 50.0):
        with torch.no_grad():
            single.query.zero_()
            single.query[0, 0, 1] = query
            single.key_weight.copy_(single.value_weight)
            value = single.activation_logit(*single.weights_and_values(channels, reached, member_type, signs))
        assert abs(float(value)) <= 2.0 + 1e-4  # one head is a weighted mean, within the members' values


def test_the_sources_replayed_give_build_worlds_field():
    world = build_world(SMALL_WORLD, 40, seed=3)
    sources = perturbation_sources(SMALL_WORLD, 40, seed=3)
    field = truncated_linear_response(world.signed_adjacency, sources, SMALL_WORLD)
    scaled = np.sign(field) * np.log1p(np.abs(field) / SMALL_WORLD.response_scale)
    assert np.allclose(scaled, world.scaled_response.numpy(), atol=1e-5)


def test_a_short_attention_fit_runs_in_both_conventions_with_the_spread_modules_symmetric():
    settings = replace(AttentionRerunSettings(), epochs=2)
    for convention in ("unflipped", "flipped"):
        aw = attention_world(0, 100, 50, convention, SMALL_WORLD, settings)
        spread = [k for k, kind in enumerate(aw.world.module_kind) if kind == "spread"]
        values = aw.world.scaled_response[:, torch.from_numpy(aw.world.module_members[spread])]  # [P, k, M]
        reached_rows = values.abs().sum(dim=-1) > 0
        assert torch.all((values > 0).sum(dim=-1)[reached_rows] == values.shape[-1] // 2)  # half up, half down on every row
        result = fit_attention_rerun(aw, "attention_as_ruled", 0.2, 50, 0, settings)
        assert len(result["modules"]) == len(aw.world.module_kind)


def test_the_two_forms_of_the_floor():
    distances = np.array([0.0, 0.01, 0.5, 3.0])
    record, tighter = two_point_floor(distances, "half_exp"), two_point_floor(distances, "sqrt")
    assert record[0] == 0.5 and tighter[0] == 1.0
    assert np.all(tighter >= record - 1e-12)
    assert tighter[-1] == pytest.approx(record[-1], rel=0.01)  # at a small floor the two barely differ
    assert two_point_floor(0.0) == 0.5


def test_the_page_counts_the_unfinished_fits_by_layer_and_size():
    missing = [("static", 3, 300), ("trained", "gate", "half_open", "ramp", "a", 0.0, 300, 2, 1),
               ("trained", "gate", "half_open", "none", "a", 0.2, 300, 2, 0), ("attention", "attention_contrast", "flipped", 0.2, 1200, 1)]
    text = unfinished_text(missing, 776, "Stopped at the time limit.")
    assert text.startswith("4 of the 776 fits")
    assert "check B at 1200 training perturbations, 1; layer 1 at 300 training perturbations, 1; layer 2 at 300 training perturbations, 2" in text
    assert text.endswith("Stopped at the time limit.")


def test_the_page_says_which_fits_came_from_the_results_file_and_what_each_time_covers():
    runs = [{"job": ["static", 0, 300], "seconds": 40.0}, {"job": ["static", 1, 300], "seconds": 60.0},
            {"job": ["attention", "attention_as_ruled", "flipped", 0.0, 300, 0], "seconds": 5.0}]
    arguments = Namespace(results=Path("data/cache/x.jsonl"), workers=4, render_only=False)
    text = run_time_text(arguments, 70.0, runs, {job_key(("static", 0, 300)), job_key(("static", 1, 300))})
    assert text.startswith("Of the 3 fits on this page, 2 were fitted in this run and 1 were taken from `data/cache/x.jsonl`")
    assert "70 s of wall time with 4 workers, covering this run only and so only its 2 fits" in text
    assert text.endswith("100 s for the fits of this run, 5 s for those from the results file, 105 s in all.")
    rendered = run_time_text(Namespace(results=Path("data/cache/x.jsonl"), workers=4, render_only=True), None, runs, set())
    assert "0 were fitted in this run and 3 were taken" in rendered and "is not recorded with them" in rendered
