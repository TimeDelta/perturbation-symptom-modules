"""The paired synthetic training experiment in the project README. No clinical observations."""
import math

import numpy as np
import pytest
import torch

from experiments.run_simulated_nosology import example, planted_model
from mechanistic_pathway_learning.models.simulated_nosology import (
    fit_nosology,
    leaf_bits,
    paired_responses,
    sample_joint_inputs,
)


def test_inputs_resample_joint_observations_within_bounds():
    observations = np.array([[1, -1], [2, -2]])
    bounds = np.array([[1, 2], [-2, -1]])
    draw = sample_joint_inputs(observations, bounds, count=50, seed=4)
    np.testing.assert_array_equal(draw, sample_joint_inputs(observations, bounds, count=50, seed=4))
    np.testing.assert_array_equal(np.unique(draw, axis=0), observations)
    with pytest.raises(ValueError, match="bounds"):
        sample_joint_inputs(observations, bounds * 0.5, count=1, seed=4)


def test_each_treatment_keeps_the_same_baseline_and_model():
    encoder, head = planted_model()
    before = [parameter.clone() for model in (encoder, head) for parameter in model.parameters()]
    inputs = np.array([[0.95, 0.1], [0.05, 1.0], [0.10, 0.8]])
    baseline, relief = paired_responses(encoder, head, [0, 1], inputs, [2, 3])
    again, reversed_relief = paired_responses(encoder, head, [0, 1], inputs, [3, 2], batch_size=1)
    np.testing.assert_allclose(baseline, again, atol=1e-6)
    np.testing.assert_allclose(relief, reversed_relief[:, ::-1], atol=1e-6)
    assert relief[0, 0, 0] > relief[1, 0, 0] and relief[0, 1, 1] < relief[1, 1, 1]
    after = [parameter for model in (encoder, head) for parameter in model.parameters()]
    assert all(torch.equal(left, right) for left, right in zip(before, after))
    with pytest.raises(ValueError, match="eval"):
        paired_responses(encoder, head.train(), [0, 1], inputs, [2, 3])


def test_incomplete_pairs_and_nonbinary_features_are_refused():
    with pytest.raises(ValueError, match="binary"):
        fit_nosology([[0.37]], np.zeros((1, 2, 1)), max_depth=1, steps_per_unit=4)
    with pytest.raises(ValueError, match="finite"):
        fit_nosology([[1]], [[[0], [np.nan]]], max_depth=1, steps_per_unit=4)
    with pytest.raises(ValueError, match="two arms"):
        fit_nosology([[1]], [[[0]]], max_depth=1, steps_per_unit=4)


def test_leaf_code_matches_the_sequential_predictive_probabilities():
    symbols = np.array([[0], [0], [1]])
    assert leaf_bits(symbols, 3) == pytest.approx(-math.log2((0.5 / 1.5) * (1.5 / 2.5) * (0.5 / 3.5)))


def test_arm_independent_improvement_cannot_buy_a_class():
    baseline = np.arange(100).reshape(-1, 1) % 2
    relief = np.stack((0.5 * baseline, 0.5 * baseline + 0.2), axis=1)
    rule = fit_nosology(baseline, relief, max_depth=1, steps_per_unit=10)
    assert rule.split_symptom is None
    assert rule.assign([0])[1].item() == pytest.approx(0.2)
    assert rule.assign([1])[1].item() == pytest.approx(0.2)


def test_the_rule_is_assignable_from_baseline_alone_and_keeps_each_contrast():
    baseline = np.array([[0], [1]] * 60)
    relief = np.stack([baseline, 1 - baseline, 0.5 * np.ones_like(baseline)], axis=1)
    rule = fit_nosology(baseline, relief, max_depth=1, steps_per_unit=2)
    assert rule.assign([0])[0] != rule.assign([1])[0]
    np.testing.assert_allclose(rule.assign([0])[1], [[1.0], [0.5]])
    np.testing.assert_allclose(rule.assign([1])[1], [[-1.0], [-0.5]])
    with pytest.raises(ValueError, match="one complete"):
        rule.assign([1, 0])


def test_the_example_recovers_the_planted_crossover_and_keeps_the_null_in_one_class():
    result = example()
    first, second = result["presentations"]
    assert first["class"] != second["class"]
    assert sum(first["relief_B_minus_A_by_symptom"]) > 0 > sum(second["relief_B_minus_A_by_symptom"])
    assert result["bits_saved_against_one_class"] > 0
    assert not result["split_under_equal_effects"]


def test_reassigning_the_same_response_mix_to_both_presentations_removes_the_split():
    # Exact balance avoids a chance correlation in a finite random permutation.
    baseline = np.array([[0], [1]] * 40)
    relief = np.stack([baseline, 1 - baseline], axis=1)
    reassigned = relief.reshape(-1, 4, 2, 1)[:, [0, 2, 1, 3]].reshape(relief.shape)
    assert fit_nosology(baseline, relief, max_depth=1, steps_per_unit=2).split_symptom == 0
    assert fit_nosology(baseline, reassigned, max_depth=1, steps_per_unit=2).split_symptom is None
