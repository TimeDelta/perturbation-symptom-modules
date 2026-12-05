"""Checks of experiments/run_planted_treatment_differentiation.py, the planted check of treatment differentiation by
relief derived by route (b) of decision 9.131 (test 1 of the plan the owner approved on 5 December 2026).

The check is only evidence about the method if its world, its relievers and its statistic are what the docstring
says: World 2's world with its own activation, symptoms in distinct sets, relievers that oppose one module's support
at a dose that gives the module minus its half-way value, a negative control that opposes every module, a fitted
head's drive that is the change of its activation logit, and a rank statistic whose null is every assignment of
relievers to classes. Each is checked here on a small world (120 nodes); a smoke run of the script closes the file.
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
    TreatmentSettings,
    assignment_null,
    compound_field,
    differentiation,
    every_module_relievers,
    head_drive,
    main,
    noisy_or,
    one_module_relievers,
    planted_drive,
    planted_patient_relief,
    planted_value_of,
    pooled_differentiation,
    rank_matrix,
    symptom_placement,
    treatment_world,
    unshared_members,
    world_two_activation,
)
from mechanistic_pathway_learning.models.derived_relief import construct_induction_weight, module_opposition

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
    """The docstring of every_module_relievers (corrected 5 December 2026): each module's sources are dosed to give that
    module minus its half-way value alone, but summed with the other modules' sources they spill over, so a control
    reliever's planted drive differs between modules, unlike a positive reliever's drive on its own module (beta)."""
    scaled, reached = compound_field(world, every_module_relievers(world, TreatmentSettings()))[1:]
    drive_over_beta = planted_drive(world, scaled, reached) / world.planted_bias
    assert np.all(drive_over_beta > 0), "every control reliever lowers every module"
    assert drive_over_beta.max() - drive_over_beta.min() > 0.1, "not one drive for every module"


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
    for heading in ("## The derivation", "What the run leaves out", "## Choices the session made",
                    "## Differentiation, primary reading (joint/activation_fall)", "## Every reading", "## The induces fit",
                    "### kappa 2, planted_patient, one_module_each", "### kappa 2, grown, every_module_equally"):
        assert heading in page
    record = json.loads(json_path.read_text())
    assert record["commit"] in record["stamp"] and record["date"] in record["stamp"]
    (run,) = record["runs"]
    assert [arm["arm"] for arm in run["arms"]] == ["planted", "true_modules", "grown"]
    assert set(run["arms"][0]["readings"]) == {"joint/activation_fall", "joint/logit", "mean_link/activation_fall", "mean_link/logit"}
    assert run["planted_patient"]["one_module_each"]["mean_rank"] == 1.0  # the planted truth holds in the positive world
    assert len(record["pooled"]) == 2 * (1 + 3 * 4)
