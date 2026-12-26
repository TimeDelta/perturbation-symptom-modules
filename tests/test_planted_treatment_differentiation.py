"""Checks of experiments/run_planted_treatment_differentiation.py, the planted check of treatment differentiation by
relief derived by route (b) of decision 9.131 (test 1 of the plan the owner approved on 5 December 2026).

The check is only evidence about the method if its world, its compounds and its statistic are what the docstring
says: World 2's world with its own activation, symptoms in distinct sets, relievers that oppose one module's support
at the first dose that gives the module minus its half-way value, a negative control built the same way on every
module, the potency-varied and reversed-sign sets, the sign-blind derivation and the module-free reading, a fitted
head's drive that is the change of its activation logit, agreement with the planted truth, and a rank statistic whose
null is every assignment of relievers to classes. Each is checked here on a small world (120 nodes), the calibration
also on the full-size worlds where it used to stop (seeds 5 and 8); a smoke run of the script closes the file.
"""
from __future__ import annotations

import json
import math

import numpy as np
import pytest
import torch
from scipy.special import expit, logit

from experiments.run_planted_growth_check import SOURCE_STREAM, PlantSettings, fit_head, in_training_rms_units, module_signed_mean
from experiments.run_planted_module_readout_test import WorldSettings
from experiments.run_planted_treatment_differentiation import (
    PRIMARY_READING,
    RELIEVER_STREAM,
    TreatmentSettings,
    agreement_with_truth,
    assignment_null,
    calibrated_dose,
    compound_field,
    control_drive_range,
    differentiation,
    every_module_relievers,
    first_crossing_dose,
    head_drive,
    main,
    module_free_relief,
    noisy_or,
    one_module_relievers,
    opposing_pattern,
    planted_drive,
    planted_patient_relief,
    planted_value_of,
    pooled_differentiation,
    potency_varied_relievers,
    rank_matrix,
    reversed_sign_compounds,
    sign_blind_relief,
    symptom_placement,
    treatment_world,
    unshared_members,
    world_two_activation,
)
from mechanistic_pathway_learning.models.derived_relief import construct_induction_weight, derived_relief, module_opposition

SMALL_GRAPH = WorldSettings(num_nodes=120, num_test_perturbations=60)
NUM_TRAINING = 80


@pytest.fixture(scope="module")
def world():
    return treatment_world(0, 2.0, NUM_TRAINING, SMALL_GRAPH, PlantSettings(), TreatmentSettings())


# ---------------------------------------------------------------------------------------------------------------------
# The world
# ---------------------------------------------------------------------------------------------------------------------

def test_with_one_symptom_per_module_the_symptoms_are_world_twos_own(world):
    growth = world.base.growth
    value = module_signed_mean(world.base.scaled_response, world.base.reached, growth.planted_members, growth.planted_signs)
    alpha, beta, half_way = world_two_activation(value, PlantSettings())
    assert alpha == pytest.approx(world.planted_scale) and beta == world.planted_bias
    assert np.allclose(expit(alpha * half_way + beta), 0.5) and expit(beta) == pytest.approx(PlantSettings().planted_off_activation)
    one_each = noisy_or(expit(alpha * value + beta), SMALL_GRAPH.planted_link * np.eye(len(alpha)), SMALL_GRAPH.planted_leak)
    assert np.allclose(one_each, world.world_two_probability)


def test_the_symptoms_follow_the_placement_and_the_labels_are_drawn_from_them(world):
    growth = world.base.growth
    value = module_signed_mean(world.base.scaled_response, world.base.reached, growth.planted_members, growth.planted_signs)
    expected = noisy_or(expit(world.planted_scale * value + world.planted_bias), 0.9 * world.placement, 0.05)
    assert np.allclose(world.base.planted_probability, expected)
    assert world.base.labels.shape == expected.shape == (NUM_TRAINING + SMALL_GRAPH.num_test_perturbations, 12)
    assert set(np.unique(world.base.labels)) <= {0.0, 1.0}


def test_symptom_sets_are_distinct_and_of_the_set_size():
    placement = symptom_placement(8, TreatmentSettings(), np.random.default_rng(0))
    assert placement.shape == (8, 12) and np.all(placement.sum(axis=1) == 3)
    assert len({tuple(row) for row in placement}) == 8
    with pytest.raises(ValueError):
        symptom_placement(5, TreatmentSettings(num_symptoms=4, symptoms_per_module=3), np.random.default_rng(0))


def test_a_compound_field_is_propagated_as_the_worlds_perturbations_are(world):
    """The training profiles are the fields of second_world's own sources, drawn here as it draws them."""
    generator = np.random.default_rng([0, SOURCE_STREAM])
    total = NUM_TRAINING + SMALL_GRAPH.num_test_perturbations
    sources = np.zeros((total, SMALL_GRAPH.num_nodes))
    for row in range(total):
        chosen = generator.choice(SMALL_GRAPH.num_nodes, size=SMALL_GRAPH.sources_per_perturbation, replace=False)
        sources[row, chosen] = generator.choice([-1.0, 1.0], size=chosen.size) * generator.lognormal(0.0, 0.5, size=chosen.size)
    field, scaled, reached = compound_field(world, sources)
    assert np.allclose(field[:NUM_TRAINING].T, world.base.growth.profiles)
    assert np.allclose(scaled, world.base.scaled_response) and np.array_equal(reached, world.base.reached)


# ---------------------------------------------------------------------------------------------------------------------
# The relievers
# ---------------------------------------------------------------------------------------------------------------------

def test_a_reliever_opposes_one_modules_unshared_members_at_the_dose_of_minus_its_half_way_value(world):
    relievers = one_module_relievers(world, TreatmentSettings())
    growth = world.base.growth
    shared = set(np.flatnonzero(np.bincount(np.concatenate(growth.planted_members)) > 1))
    assert shared  # World 2 plants two pairs of modules that share a node
    for k, reliever in enumerate(relievers):
        nodes = np.flatnonzero(reliever)
        sign_of = dict(zip(growth.planted_members[k].tolist(), growth.planted_signs[k].tolist()))
        assert len(nodes) == 3 and set(nodes) <= set(sign_of) and not set(nodes) & shared
        assert all(np.sign(reliever[node]) == -sign_of[node] for node in nodes)
        assert len(set(np.abs(reliever[nodes]).round(12))) == 1  # one dose for the reliever's sources
        assert planted_value_of(world, k, reliever[None])[0] == pytest.approx(-world.planted_half_way[k], rel=1e-6)
    scaled, reached = compound_field(world, relievers)[1:]
    own_drive = np.diag(planted_drive(world, scaled, reached))
    assert own_drive == pytest.approx(np.full(len(relievers), world.planted_bias), rel=1e-6)


# a planted value of the dose that falls to -2 by dose 1e-4, rises to +6 at dose 1, then falls again: it crosses the
# target -1 first at dose 1e-5 (falling), then at 10 ** -3.5 (rising) and at 10 ** (7 / 3) (falling)
def non_monotone_value(doses: np.ndarray) -> np.ndarray:
    u = np.log10(doses)
    return np.select([u < -6, u < -4, u < 0], [np.zeros_like(u), -(u + 6), -2 + 2 * (u + 4)], 6 - 3 * u)


def test_the_calibration_finds_the_first_crossing_of_a_non_monotone_value():
    dose = first_crossing_dose(non_monotone_value, -1.0)
    assert dose == pytest.approx(1e-5, rel=1e-9)
    assert non_monotone_value(np.array([dose]))[0] <= -1.0
    # the bisection over the whole range that ran until 7 December 2026 converges on the last falling crossing instead
    low, high = math.log(1e-12), math.log(1e6)
    for _ in range(80):
        middle = 0.5 * (low + high)
        low, high = (middle, high) if non_monotone_value(np.array([math.exp(middle)]))[0] > -1.0 else (low, middle)
    assert math.exp(high) == pytest.approx(10 ** (7 / 3), rel=1e-6)


def test_the_calibration_refuses_a_value_that_never_reaches_the_target_or_starts_there():
    with pytest.raises(RuntimeError, match="does not reach"):
        first_crossing_dose(lambda doses: -0.5 * np.ones_like(doses), -1.0)
    with pytest.raises(RuntimeError, match="already at the target"):
        first_crossing_dose(lambda doses: -2.0 * np.ones_like(doses), -1.0)


def test_a_calibrated_dose_is_the_first_on_the_grid_to_reach_the_target(world):
    stream = np.random.default_rng([world.seed, RELIEVER_STREAM])
    members, signs = unshared_members(world)[0]
    pattern = opposing_pattern(members, signs, 3, stream, SMALL_GRAPH.num_nodes)
    dose = calibrated_dose(world, 0, pattern)
    target = -world.planted_half_way[0]
    below = np.geomspace(1e-12, dose, 200)[:-1]
    assert planted_value_of(world, 0, dose * pattern[None])[0] == pytest.approx(target, rel=1e-6)
    assert np.all(planted_value_of(world, 0, below[:, None] * pattern[None]) > target)


@pytest.mark.parametrize("seed, kappa, build", [(5, 1.0, one_module_relievers), (8, 4.0, every_module_relievers)])
def test_the_worlds_where_the_calibration_used_to_stop_now_run(seed, kappa, build):
    """Until 7 December 2026 calibrated_dose refused a pattern whose planted value at the largest dose was above the
    target, which stopped one_module_relievers at seed 5, kappa 1, and every_module_relievers at seed 8, kappa 4, on
    the page's full-size worlds (600 nodes, 1000 training perturbations)."""
    full = treatment_world(seed, kappa, 1000, WorldSettings(), PlantSettings(), TreatmentSettings())
    relievers = build(full, TreatmentSettings())
    assert relievers.shape == (8, WorldSettings().num_nodes) and np.all(np.isfinite(relievers))
    if build is one_module_relievers:
        values = [planted_value_of(full, k, relievers[k][None])[0] for k in range(8)]
        assert values == pytest.approx(list(-full.planted_half_way), rel=1e-6)


def test_every_negative_control_reliever_opposes_every_module_with_three_sources(world):
    relievers = every_module_relievers(world, TreatmentSettings())
    assert relievers.shape == (8, SMALL_GRAPH.num_nodes)
    for reliever in relievers:
        for (members, signs) in unshared_members(world):
            on_module = reliever[members]
            assert (on_module != 0).sum() == 3
            assert np.all(np.sign(on_module[on_module != 0]) == -signs[on_module != 0])
    assert not np.allclose(relievers[0], relievers[1])  # members drawn afresh per reliever


def test_the_negative_controls_drive_is_not_equal_across_modules(world):
    """The docstring of every_module_relievers (corrected 5 and 7 December 2026): each module's sources are dosed to give
    that module minus its half-way value alone, but added to the other modules' sources they reach other modules, so a
    control compound's planted drive differs between modules, unlike a positive reliever's drive on its own module
    (beta). On this small world every control compound still lowers every module; on the page's worlds at kappa 4 some
    raise one (the reading of 5 December 2026, section 4, fault 2)."""
    control = every_module_relievers(world, TreatmentSettings())
    scaled, reached = compound_field(world, control)[1:]
    drive_over_beta = planted_drive(world, scaled, reached) / world.planted_bias
    assert np.all(drive_over_beta > 0), "every control compound lowers every module on this world"
    assert drive_over_beta.max() - drive_over_beta.min() > 0.1, "not one drive for every module"
    measured = control_drive_range(world, control)
    assert measured["min"] == pytest.approx((drive_over_beta * world.planted_bias).min())
    assert measured["max"] == pytest.approx((drive_over_beta * world.planted_bias).max())
    assert measured["each_module_alone"] == world.planted_bias and measured["sd_across_modules_mean"] > 0


def test_the_potency_varied_set_is_each_reliever_times_a_factor_from_a_tenth_to_ten(world):
    relievers = one_module_relievers(world, TreatmentSettings())
    varied, factors = potency_varied_relievers(world, relievers, TreatmentSettings())
    assert np.all((factors >= 0.1) & (factors <= 10.0)) and len(set(factors.round(12))) == 8
    assert np.allclose(varied, factors[:, None] * relievers)
    again, same = potency_varied_relievers(world, relievers, TreatmentSettings())
    assert np.array_equal(factors, same) and np.array_equal(varied, again)  # one stream per world
    wider = potency_varied_relievers(world, relievers, TreatmentSettings(potency_factor_span=100.0))[1]
    assert np.allclose(np.log10(wider), 2 * np.log10(factors))  # the same uniform draw, scaled to the span


def test_the_reversed_sign_compounds_are_the_relievers_negated_and_ranked_last_by_the_truth(world):
    relievers = one_module_relievers(world, TreatmentSettings())
    reversed_sign = reversed_sign_compounds(relievers)
    assert np.array_equal(reversed_sign, -relievers)
    drive = planted_drive(world, *compound_field(world, relievers)[1:])
    reversed_drive = planted_drive(world, *compound_field(world, reversed_sign)[1:])
    assert np.allclose(reversed_drive, -drive)  # the field is linear and the scaled response odd
    links = 0.9 * world.placement
    truth = planted_patient_relief(world, reversed_drive, links, 0.05)
    assert np.all(np.diag(rank_matrix(truth)) == 8.0)
    relief = derived_relief(drive, links, world.placement, np.full(12, 0.05))
    assert np.allclose(derived_relief(reversed_drive, links, world.placement, np.full(12, 0.05)), -relief)


def test_the_sign_blind_derivation_gives_a_compound_and_its_reversed_twin_the_same_relief():
    drive = np.array([[-2.0, 0.0], [0.0, 3.0]])
    links = np.array([[0.9, 0.0], [0.0, 0.9]])
    constructs = np.array([[True, False], [False, True]])
    leak = np.array([0.05, 0.05])
    blind = sign_blind_relief(drive, links, constructs, leak)
    assert np.allclose(blind, sign_blind_relief(-drive, links, constructs, leak))
    assert np.allclose(blind, derived_relief(-np.abs(drive), links, constructs, leak))
    as_built = derived_relief(drive, links, constructs, leak)
    assert as_built[1, 1] < 0 < blind[1, 1]  # raising a module counts as relief once the sign is ignored
    assert np.allclose(sign_blind_relief(drive, links, constructs, leak, ("mean_link", "logit")),
                       derived_relief(-np.abs(drive), links, constructs, leak, "mean_link", "logit"))


def test_the_module_free_reading_is_minus_the_cosine_weighted_centred_construct_labels():
    training = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 2.0]])
    labels = np.array([[1.0, 1.0, 0.0], [0.0, 0.0, 1.0], [0.0, 0.0, 0.0]])
    constructs = np.array([[True, True, False], [False, False, True]])
    compounds = np.array([[-3.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 1.0, 1.0]])
    relief = module_free_relief(compounds, training, labels, constructs)
    centred = labels - labels.mean(axis=0)
    score = np.stack([centred[:, :2].mean(axis=1), centred[:, 2]], axis=1)  # [P, C]
    cosine = np.array([[-1.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 1 / math.sqrt(2), 1 / math.sqrt(2)]])
    assert relief == pytest.approx(-(cosine @ score).T)
    assert relief[0, 0] > 0  # the opposite of the perturbation that induces construct 0 relieves it
    assert np.all(relief[:, 1] == 0)  # a compound with no field has no relief


def test_agreement_with_the_truth_is_the_mean_spearman_and_the_share_of_top_compounds():
    truth = np.array([[3.0, 2.0, 1.0], [1.0, 2.0, 3.0], [0.0, 0.0, 0.0]])
    relief = np.array([[3.0, 1.0, 2.0], [3.0, 2.0, 1.0], [1.0, 2.0, 3.0]])
    record = agreement_with_truth(relief, truth)
    assert record["classes_compared"] == 2  # the constant truth row is left out of the correlation
    assert record["spearman"] == pytest.approx(np.mean([0.5, -1.0]))
    assert record["top_agrees"] == pytest.approx(2 / 3)  # a tie in the truth counts every tied compound as its top
    # regret, decision 9.162 (4): the truth's best relief of a class minus the truth's relief of the row's own top
    # compound, mean over classes. Class 0 picks the truth's best (3 - 3 = 0); class 1 picks the truth's worst
    # (3 - 1 = 2); class 2's truth is flat, so nothing is given up (0 - 0 = 0).
    assert record["regret"] == pytest.approx(2 / 3)
    assert agreement_with_truth(truth[:2], truth[:2]) == {"spearman": 1.0, "classes_compared": 2, "top_agrees": 1.0,
                                                          "regret": 0.0}
    assert agreement_with_truth(np.ones((2, 3)), truth[:2])["spearman"] is None
    # a row that always picks the truth's worst gives up the whole span of each class
    worst = np.array([[1.0, 2.0, 3.0], [3.0, 2.0, 1.0]])
    assert agreement_with_truth(worst, truth[:2])["regret"] == pytest.approx(2.0)


# ---------------------------------------------------------------------------------------------------------------------
# Drives and the planted truth
# ---------------------------------------------------------------------------------------------------------------------

def test_a_fitted_heads_drive_is_the_change_of_its_activation_logit():
    generator = np.random.default_rng(1)
    values = generator.normal(size=(40, 3))
    labels = (generator.random((40, 2)) < 0.3).astype(float)
    head = fit_head(in_training_rms_units(values, 40), labels, epochs=20, learning_rate=0.05)
    compounds = generator.normal(size=(5, 3))
    drive = head_drive(head, values, compounds)
    inputs = in_training_rms_units(np.vstack([values, compounds]), 40)[40:]
    with torch.no_grad():
        activation = head.activation(torch.from_numpy(inputs)).double().numpy()
        at_rest = head.activation(torch.zeros(1, 3, dtype=torch.float64)).double().numpy()
    assert drive == pytest.approx(logit(activation) - logit(at_rest), abs=1e-5)


def test_the_planted_truth_relieves_a_class_only_through_its_own_module(world):
    drive = np.zeros((2, 8))
    drive[0, 3] = -50.0  # shuts module 3
    drive[1, 3] = 50.0  # turns module 3 fully on
    relief = planted_patient_relief(world, drive, 0.9 * world.placement, 0.05)
    patient = expit(np.where(np.arange(8) == 3, 0.0, world.planted_bias))
    before = noisy_or(patient[None], 0.9 * world.placement, 0.05)[0]
    shut = patient.copy()
    shut[3] = expit(-50.0)
    after = noisy_or(shut[None], 0.9 * world.placement, 0.05)[0]
    assert relief[3, 0] == pytest.approx((before - after)[world.placement[3]].mean()) and relief[3, 0] > 0.3
    assert relief[3, 1] < 0  # raising the module worsens the class
    others = [k for k in range(8) if not (world.placement[k] & world.placement[3]).any()]
    for k in others:  # a class sharing no symptom with module 3 is untouched
        assert relief[k, 0] == pytest.approx(0.0, abs=1e-12)


# ---------------------------------------------------------------------------------------------------------------------
# The statistic
# ---------------------------------------------------------------------------------------------------------------------

def test_ranks_are_one_for_the_highest_and_ties_are_averaged():
    ranks = rank_matrix(np.array([[3.0, 1.0, 1.0], [0.0, 5.0, 2.0]]))
    assert ranks.tolist() == [[1.0, 2.5, 2.5], [3.0, 1.0, 2.0]]


def test_perfect_differentiation_has_the_smallest_exact_p():
    relief = np.eye(4) + 0.01 * np.random.default_rng(0).random((4, 4))
    record = differentiation(relief, np.random.default_rng(0), 100)
    assert record["mean_rank"] == 1.0 and record["ranked_first"] == 4 and record["normalised"] == 1.0
    assert record["p_assignment"] == pytest.approx(1 / math.factorial(4)) and record["assignments"] == "exact"


def test_a_drawn_null_counts_the_observed_assignment_in():
    """Past EXACT_PERMUTATION_LIMIT (9! assignments) the null is drawn and need not hold the identity, so p is
    (1 + count) / (1 + draws), as pooled_differentiation's; until 5 December 2026 perfect differentiation gave p = 0."""
    relief = np.eye(9) + 0.01 * np.random.default_rng(0).random((9, 9))
    record = differentiation(relief, np.random.default_rng(0), 1000)
    assert record["assignments"] == "1000 drawn" and record["mean_rank"] == 1.0
    assert record["p_assignment"] == pytest.approx(1 / 1001)


def test_relief_that_does_not_depend_on_the_class_shows_no_differentiation():
    relief = np.tile(np.array([4.0, 1.0, 3.0, 2.0]), (4, 1))  # every class ranks the relievers alike
    record = differentiation(relief, np.random.default_rng(0), 100)
    assert record["p_assignment"] == 1.0 and record["mean_rank"] == 2.5 and record["normalised"] == pytest.approx(0.5)
    pooled = pooled_differentiation([rank_matrix(relief)] * 3, np.random.default_rng(0), 500)
    assert pooled["p_assignment"] == 1.0


def test_the_exact_null_holds_every_assignment_once_and_a_large_one_is_drawn():
    ranks = rank_matrix(np.random.default_rng(2).random((5, 5)))
    null = assignment_null(ranks, np.random.default_rng(0), 10)
    assert len(null) == math.factorial(5) and null.mean() == pytest.approx(3.0)  # every rank equally often
    large = rank_matrix(np.random.default_rng(3).random((9, 9)))
    assert len(assignment_null(large, np.random.default_rng(0), 300)) == 300


def test_the_pooled_p_of_perfect_differentiation_is_one_over_the_draws_plus_one():
    perfect = rank_matrix(np.eye(8))
    pooled = pooled_differentiation([perfect, perfect], np.random.default_rng(0), 999)
    assert pooled["mean_rank"] == 1.0 and pooled["p_assignment"] == pytest.approx(1 / 1000)


def test_the_primary_reading_is_the_librarys_default():
    construct = np.array([[True, False]])
    links = np.array([[0.9, 0.0], [0.4, 0.4]])
    leak = np.array([0.05, 0.05])
    assert PRIMARY_READING == ("joint", "activation_fall")
    assert construct_induction_weight(links, construct, leak) == pytest.approx(
        construct_induction_weight(links, construct, leak, PRIMARY_READING[0]))
    assert module_opposition(np.array([[-1.0]]))[0, 0] == module_opposition(np.array([[-1.0]]), PRIMARY_READING[1])[0, 0]


# ---------------------------------------------------------------------------------------------------------------------
# A tiny run
# ---------------------------------------------------------------------------------------------------------------------

def test_a_tiny_run_writes_the_page_and_the_json(tmp_path):
    markdown, json_path = tmp_path / "page.md", tmp_path / "page.json"
    main(["--seeds", "0", "--couplings", "2", "--training-perturbations", str(NUM_TRAINING), "--head-epochs", "5",
          "--num-nodes", "120", "--test-perturbations", "60", "--pooled-permutations", "200", "--workers", "1",
          "--markdown-output", str(markdown), "--json-output", str(json_path)])
    page = markdown.read_text()
    assert "do not edit by hand" in page.splitlines()[0]
    assert "Nothing here is measured on v5" in page
    for heading in ("## The derivation", "## What test 1 is said to show", "## What the rows establish",
                    "What the run leaves out", "## Ruled on 7 December 2026", "## Choices the session made",
                    "## Differentiation, primary reading (joint/activation_fall)",
                    "## Direction: relievers and reversed-sign compounds", "## Agreement with the planted truth",
                    "## The negative control's planted drive", "## Every reading", "## The induces fit",
                    "### kappa 2, planted_patient, one_module_each", "### kappa 2, grown, every_module_equally",
                    "### kappa 2, module_free, reversed_sign", "### kappa 2, grown, potency_varied"):
        assert heading in page
    assert "opposes every module equally" not in page
    record = json.loads(json_path.read_text())
    assert record["commit"] in record["stamp"] and record["date"] in record["stamp"]
    (run,) = record["runs"]
    assert [arm["arm"] for arm in run["arms"]] == ["planted", "true_modules", "grown"]
    assert set(run["arms"][0]["readings"]) == {"joint/activation_fall", "joint/logit", "mean_link/activation_fall", "mean_link/logit"}
    assert run["planted_patient"]["one_module_each"]["mean_rank"] == 1.0  # the planted truth holds in the positive world
    assert run["planted_patient"]["reversed_sign"]["mean_rank"] == 8.0  # and ranks each reversed-sign compound last
    assert set(run["planted_patient"]) == set(run["module_free"]) == set(run["arms"][2]["sign_blind"]) == {
        "one_module_each", "every_module_equally", "potency_varied", "reversed_sign"}
    assert run["arms"][0]["sign_blind"]["reversed_sign"]["relief"] == run["arms"][0]["sign_blind"]["one_module_each"]["relief"]
    assert run["planted_patient"]["one_module_each"]["agreement_with_truth"]["spearman"] == pytest.approx(1.0)
    assert all(0.1 <= factor <= 10 for factor in run["potency_factors"])
    assert run["negative_control_planted_drive"]["min"] <= run["negative_control_planted_drive"]["max"]
    # 4 compound sets x (the planted truth, the module-free reading, 3 arms x 4 readings, 3 arms sign-blind)
    assert len(record["pooled"]) == 4 * (1 + 1 + 3 * 4 + 3)
