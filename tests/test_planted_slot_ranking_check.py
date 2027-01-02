"""Checks of experiments/run_planted_slot_ranking_check.py, the planted check of residual-ranked module slots
(decision 9.213).

The check is only evidence about ranking the grown modules for the head's slots if its parts do what its docstring
says: the labels are planted by the registered likelihood's labelling process, nested across the false-report rate and
the propensity; a labelled positive's weight in the ranking is the likelihood's own and is bounded as each arm says;
a candidate's score does not depend on the sign or the size of its value; the slots are filled by the residual and not
by anything else; and the measures count what they name. A tiny run of the script closes the file; no full run is
made here.
"""
from __future__ import annotations

import json

import numpy as np
import pytest

from experiments.run_planted_growth_check import PlantSettings
from experiments.run_planted_slot_ranking_check import (
    COMPARATOR_ARMS,
    PlantedLabels,
    ResidualArm,
    best_matching_modules,
    candidate_scores,
    code_length,
    false_report_share_by_symptom,
    false_report_weight_share,
    fill_slots_by_residual,
    jaccard_with_planted,
    labelling_draws,
    largest_modules,
    main,
    modules_by_likelihood_gain,
    pair_weights,
    plant_labels,
    positive_pair_weight,
    residual_arms,
    slot_measures,
)

FAST_HEAD = PlantSettings(head_epochs=150)


def real_links(rows: int = 4000, symptoms: int = 3, rate: float = 0.2, seed: int = 0) -> np.ndarray:
    return (np.random.default_rng(seed).random((rows, symptoms)) < rate).astype(float)


def test_the_planted_labels_follow_the_registered_labelling_process():
    link_is_real = real_links(rows=60_000)
    draws = labelling_draws(7, link_is_real.shape)
    labels = plant_labels(link_is_real, draws, false_report_rate=0.1, labelling_propensity=0.5)
    labelled = labels.labelled_positive
    # a real pair is labelled with probability b + (1 - b) pi = 0.55 and a pair that is not real with probability b
    assert labelled[link_is_real == 1.0].mean() == pytest.approx(0.55, abs=0.01)
    assert labelled[link_is_real == 0.0].mean() == pytest.approx(0.10, abs=0.01)
    assert labels.is_false_report.sum() == ((labelled == 1.0) & (link_is_real == 0.0)).sum()


def test_without_false_reports_and_with_full_propensity_the_labels_are_the_truth():
    link_is_real = real_links()
    labels = plant_labels(link_is_real, labelling_draws(1, link_is_real.shape), 0.0, 1.0)
    assert np.array_equal(labels.labelled_positive, link_is_real)
    assert not labels.is_false_report.any()


def test_the_labels_are_nested_across_the_rate_and_the_propensity():
    link_is_real = real_links()
    draws = labelling_draws(3, link_is_real.shape)
    low_rate = plant_labels(link_is_real, draws, 0.02, 0.5).labelled_positive
    high_rate = plant_labels(link_is_real, draws, 0.10, 0.5).labelled_positive
    full_propensity = plant_labels(link_is_real, draws, 0.02, 1.0).labelled_positive
    assert (high_rate >= low_rate).all() and high_rate.sum() > low_rate.sum()
    assert (full_propensity >= low_rate).all() and full_propensity.sum() > low_rate.sum()
    assert np.array_equal(labelling_draws(3, link_is_real.shape), draws)  # the draws depend on the seed alone


def test_a_rate_or_a_propensity_outside_its_range_is_refused():
    link_is_real = real_links(rows=10)
    draws = labelling_draws(0, link_is_real.shape)
    with pytest.raises(ValueError):
        plant_labels(link_is_real, draws, 1.0, 0.5)
    with pytest.raises(ValueError):
        plant_labels(link_is_real, draws, 0.1, 0.0)


def labels_for_weights(false_report_rate: float = 0.1, labelling_propensity: float = 0.5) -> PlantedLabels:
    link_is_real = real_links(rows=2000)
    return plant_labels(link_is_real, labelling_draws(5, link_is_real.shape), false_report_rate, labelling_propensity)


def test_the_weights_are_the_fall_in_the_code_length_per_unit_of_hazard():
    labels = labels_for_weights()
    probability = np.random.default_rng(2).uniform(0.05, 0.9, labels.labelled_positive.shape)
    weights = pair_weights(probability, ResidualArm("sourced_generative", false_report_reading="generative"), labels)
    # adding a hazard step du to one pair multiplies its 1 - f by exp(-du); the weight is -dL/du of that pair's code length
    step = 1e-6
    stepped = 1.0 - (1.0 - probability) * np.exp(-step)
    for row, symptom in [(0, 0), (11, 1), (40, 2), (77, 0)]:
        one_pair = probability.copy()
        one_pair[row, symptom] = stepped[row, symptom]
        fall = (code_length(probability, labels.labelled_positive, 0.1, 0.5) - code_length(one_pair, labels.labelled_positive, 0.1, 0.5)) / step
        assert weights[row, symptom] == pytest.approx(fall, rel=1e-3, abs=1e-6)
    assert (weights[labels.labelled_positive == 1.0] > 0).all() and (weights[labels.labelled_positive == 0.0] < 0).all()


def test_each_arm_bounds_a_labelled_positive_as_it_says():
    labels = labels_for_weights(false_report_rate=0.1, labelling_propensity=0.5)
    low = np.full(labels.labelled_positive.shape, 1e-6)  # a positive the head scores as low as it can
    uncapped = positive_pair_weight(low, ResidualArm("uncapped"), labels)
    assert uncapped.min() > 1e5  # (1 - f) / f has no bound
    capped = positive_pair_weight(low, ResidualArm("cap_4", weight_cap=4.0), labels)
    assert capped.max() == 4.0
    generative = positive_pair_weight(low, ResidualArm("g", false_report_reading="generative"), labels)
    assert generative.max() <= (1 - 0.1) * 0.5 / 0.1 and generative.max() == pytest.approx(4.5, rel=1e-3)
    share = false_report_share_by_symptom(labels)
    contamination = positive_pair_weight(low, ResidualArm("c", false_report_reading="contamination"), labels)
    assert np.allclose(contamination.max(axis=0), (1 - share) * 0.5 / share, rtol=1e-3)
    # at a higher probability every arm's weight is smaller, and the cap no longer binds
    high = np.full(labels.labelled_positive.shape, 0.5)
    assert np.allclose(positive_pair_weight(high, ResidualArm("cap_4", weight_cap=4.0), labels), 1.0)
    with pytest.raises(ValueError):
        positive_pair_weight(high, ResidualArm("x", false_report_reading="unknown"), labels)


def test_at_no_planted_false_report_the_sourced_generative_weight_is_the_uncapped_one():
    labels = labels_for_weights(false_report_rate=0.0, labelling_propensity=0.5)
    probability = np.random.default_rng(4).uniform(0.05, 0.9, labels.labelled_positive.shape)
    assert np.allclose(pair_weights(probability, ResidualArm("g", false_report_reading="generative"), labels),
                       pair_weights(probability, ResidualArm("uncapped"), labels))


def test_the_positives_only_arm_gives_an_unlabelled_pair_no_weight():
    labels = labels_for_weights()
    probability = np.full(labels.labelled_positive.shape, 0.3)
    weights = pair_weights(probability, ResidualArm("p", false_report_reading="generative", unlabelled_pairs_weigh=False), labels)
    assert (weights[labels.labelled_positive == 0.0] == 0.0).all() and (weights[labels.labelled_positive == 1.0] > 0).all()


def test_the_false_reports_share_of_the_weight_counts_only_labelled_pairs():
    link_is_real = np.array([[1.0], [1.0], [0.0], [0.0]])
    labels = PlantedLabels(np.array([[1.0], [0.0], [1.0], [0.0]]), link_is_real, 0.0, 1.0)
    probability = np.full((4, 1), 0.2)
    # two labelled positives of equal weight, one of them a false report; the unlabelled real pair does not enter
    assert false_report_weight_share(probability, ResidualArm("uncapped"), labels) == pytest.approx(0.5)
    uneven = np.array([[0.5], [0.2], [0.2], [0.2]])  # the true positive scored at 0.5 weighs 1, the false report 4
    assert false_report_weight_share(uneven, ResidualArm("uncapped"), labels) == pytest.approx(0.8)
    assert false_report_weight_share(uneven, ResidualArm("cap_2", weight_cap=2.0), labels) == pytest.approx(2.0 / 3.0)


def test_a_candidates_score_ignores_the_sign_and_the_size_of_its_value():
    generator = np.random.default_rng(0)
    values = generator.standard_normal((500, 6))
    weights = generator.standard_normal((500, 3))
    scores = candidate_scores(values, weights)
    rescaled = values * np.array([1.0, -1.0, 10.0, -0.01, 3.0, 1.0]) + np.array([0.0, 5.0, 0.0, -2.0, 0.0, 1.0])
    assert np.allclose(candidate_scores(rescaled, weights), scores)
    constant = values.copy()
    constant[:, 2] = 7.0
    assert candidate_scores(constant, weights)[2] == 0.0
    with pytest.raises(ValueError):
        candidate_scores(values, weights, "median")


def test_the_candidate_that_follows_the_weights_scores_highest_and_pooling_is_as_named():
    generator = np.random.default_rng(1)
    weights = generator.standard_normal((800, 3))
    values = generator.standard_normal((800, 5))
    values[:, 3] = -2.0 * weights[:, 1] + 0.1 * generator.standard_normal(800)  # follows symptom 1's weights, reversed
    values[:, 4] = 0.4 * (weights[:, 0] + weights[:, 1] + weights[:, 2]) + generator.standard_normal(800)  # a little of each
    assert int(np.argmax(candidate_scores(values, weights, "sum"))) == 3
    assert int(np.argmax(candidate_scores(values, weights, "max"))) == 3
    centred_values = values - values.mean(axis=0)
    covariance = np.abs(centred_values.T @ (weights - weights.mean(axis=0)) / 800) / centred_values.std(axis=0)[:, None]
    assert np.allclose(candidate_scores(values, weights, "sum"), covariance.sum(axis=1))
    assert np.allclose(candidate_scores(values, weights, "max"), covariance.max(axis=1))


def driven_world(rows: int = 1500, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Six candidate modules, of which 1 and 4 each drive one of two symptoms and the rest are noise."""
    generator = np.random.default_rng(seed)
    values = generator.standard_normal((rows, 6))
    probability = np.stack([0.05 + 0.85 * (values[:, 1] > 0.8), 0.05 + 0.85 * (values[:, 4] > 0.8)], axis=1)
    return values, (generator.random(probability.shape) < probability).astype(float)


def test_the_residual_fills_the_slots_with_the_modules_that_drive_the_labels():
    values, link_is_real = driven_world()
    labels = plant_labels(link_is_real, labelling_draws(0, link_is_real.shape), 0.0, 1.0)
    for arm in residual_arms([4.0]):
        selected, shares = fill_slots_by_residual(values, labels, arm, 2, FAST_HEAD)
        assert sorted(selected) == [1, 4], arm.name
        assert shares == [0.0, 0.0]  # no false report was planted
    # more slots than modules: every module takes one, none twice
    selected, _ = fill_slots_by_residual(values, labels, ResidualArm("uncapped"), 9, FAST_HEAD)
    assert sorted(selected) == list(range(6))


def test_the_likelihood_gain_comparator_finds_the_same_two_modules():
    values, link_is_real = driven_world(seed=1)
    labels = plant_labels(link_is_real, labelling_draws(1, link_is_real.shape), 0.05, 0.5)
    assert sorted(modules_by_likelihood_gain(values, labels, 2, FAST_HEAD)) == [1, 4]


def test_the_code_length_is_the_registered_one():
    import torch

    from mechanistic_pathway_learning.models.positive_unlabelled_likelihood import pair_code_lengths
    labels = labels_for_weights()
    probability = np.random.default_rng(3).uniform(0.05, 0.9, labels.labelled_positive.shape)
    registered = pair_code_lengths(torch.from_numpy(probability), torch.from_numpy(labels.labelled_positive),
                                   torch.zeros(probability.shape, dtype=torch.float64), torch.tensor(0.5, dtype=torch.float64),
                                   torch.tensor(0.1, dtype=torch.float64), torch.tensor(1.0, dtype=torch.float64)).sum().item()
    assert code_length(probability, labels.labelled_positive, 0.1, 0.5) == pytest.approx(registered, rel=1e-9)


def test_the_slot_measures_count_what_they_name():
    planted = [np.array([0, 1, 2, 3]), np.array([10, 11, 12, 13])]
    pool = [frozenset({0, 1, 2, 3}),  # planted module 0 exactly
            frozenset({0, 1}),  # half of it: Jaccard 0.5, a match at the threshold
            frozenset({10, 20, 21, 22}),  # one node of planted module 1: Jaccard 1/7
            frozenset({30, 31})]  # nothing planted
    jaccard = jaccard_with_planted(pool, planted)
    assert jaccard[0].tolist() == [1.0, 0.5, 0.0, 0.0] and jaccard[1, 2] == pytest.approx(1 / 7)
    assert slot_measures([0, 1], jaccard) == {"planted_modules_given_a_slot": 1, "mean_best_jaccard_in_slots": 0.5,
                                              "slots_matching_a_planted_module": 2}
    measures = slot_measures([2, 3], jaccard)
    assert measures["planted_modules_given_a_slot"] == 0 and measures["slots_matching_a_planted_module"] == 0
    assert measures["mean_best_jaccard_in_slots"] == pytest.approx(1 / 14)
    assert slot_measures([], jaccard) == {"planted_modules_given_a_slot": 0, "mean_best_jaccard_in_slots": 0.0,
                                          "slots_matching_a_planted_module": 0}


def test_the_label_free_and_the_best_match_comparators():
    planted = [np.array([0, 1, 2, 3]), np.array([10, 11, 12, 13])]
    pool = [frozenset({30, 31, 32, 33, 34}), frozenset({0, 1, 2}), frozenset({10, 11, 12, 13}), frozenset({40}), frozenset({0, 1})]
    assert largest_modules(pool, 2) == [0, 2]
    assert largest_modules(pool, 3) == [0, 2, 1]
    jaccard = jaccard_with_planted(pool, planted)
    assert best_matching_modules(jaccard, 2) == [2, 1]  # each planted module's best match, the better-matched first
    assert best_matching_modules(jaccard, 3) == [2, 1, 4]  # then the best of the rest
    assert len(best_matching_modules(jaccard, 9)) == 5  # never more than the pool


def test_a_tiny_run_writes_the_page_and_the_json(tmp_path):
    markdown, json_path = tmp_path / "page.md", tmp_path / "page.json"
    main(["--seeds", "0", "--couplings", "4.0", "--training-sizes", "60", "--false-report-rates", "0.0", "0.1",
          "--labelling-propensities", "1.0", "--weight-caps", "2", "--slots", "3", "--random-draws", "2", "--head-epochs", "15",
          "--num-nodes", "120", "--test-perturbations", "60", "--workers", "1",
          "--markdown-output", str(markdown), "--json-output", str(json_path)])
    page = markdown.read_text()
    assert page.startswith("<!-- Generated by `experiments/run_planted_slot_ranking_check.py`")
    assert "Nothing here is measured on v5" in page and "## Choices the session made" in page
    record = json.loads(json_path.read_text())
    (run,) = record["runs"]
    assert run["number_of_slots"] == 3 and run["pool_size"] >= 3
    assert [condition["false_report_rate"] for condition in run["conditions"]] == [0.0, 0.1]
    for condition in run["conditions"]:
        arms = condition["arms"]
        assert set(COMPARATOR_ARMS) <= set(arms) and {"uncapped", "cap_2", "sourced_generative", "sourced_contamination"} <= set(arms)
        for name, arm in arms.items():
            if "selected" in arm:
                assert len(set(arm["selected"])) == 3, name
                assert arm["planted_modules_given_a_slot"] <= arms["best_match"]["planted_modules_given_a_slot"] or name == "best_match"
    clean, noisy = run["conditions"]
    assert clean["false_report_share_of_labelled"] == 0.0 and noisy["false_report_share_of_labelled"] > 0.0
    assert clean["arms"]["uncapped"]["false_report_weight_share"] == 0.0 and noisy["arms"]["uncapped"]["false_report_weight_share"] > 0.0
    # with no false report planted, the sourced generative arm is the uncapped arm
    assert clean["arms"]["sourced_generative"]["selected"] == clean["arms"]["uncapped"]["selected"]
