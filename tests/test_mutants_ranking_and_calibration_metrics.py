"""Tests added on 28 November 2026 to kill mutants of mechanistic_pathway_learning/evaluation/ranking_and_calibration_metrics.py
that tests/test_label_mask_metrics.py and tests/test_holdout_normalised_metrics.py let survive (hand-made mutation
testing; the table of mutants, and which test kills each, is in the working report of the session of 28 November 2026,
which is outside the repository). Each test checks what a function's docstring says, or recomputes the statistic from
its definition with scikit-learn. Synthetic arrays only.
"""
from __future__ import annotations

import warnings

import numpy as np
import pytest
from sklearn.metrics import average_precision_score, roc_auc_score

from mechanistic_pathway_learning.evaluation.ranking_and_calibration_metrics import (
    bootstrap_interval,
    degree_strata,
    expected_calibration_error,
    hits_at_k,
    macro_auprc_by_degree_bin,
    macro_auprc_by_stratum,
    macro_statistic,
    mean_reciprocal_rank,
    micro_auprc,
    paired_bootstrap_difference,
    paired_bootstrap_macro_difference,
    per_symptom_auprc,
    per_symptom_auroc,
    rank_normalise_within_groups,
    scorable_symptom,
    stratified_auroc,
)


def test_bootstrap_interval_is_the_two_sided_percentile_interval_of_full_size_resamples() -> None:
    """A percentile bootstrap over rows: num_rows rows drawn with replacement per resample, and the (1 - confidence) / 2
    and 1 - (1 - confidence) / 2 quantiles. Recomputed here draw by draw with the same generator."""
    predictions = np.arange(10, dtype=float)[:, None]
    outcomes = np.zeros((10, 1))

    def mean_prediction(chosen_predictions, chosen_outcomes):
        return float(chosen_predictions.mean())

    interval = bootstrap_interval(mean_prediction, predictions, outcomes, num_bootstrap=200, random_seed=3, confidence=0.9)
    generator = np.random.default_rng(3)
    resampled = [predictions[generator.integers(0, 10, size=10)].mean() for _ in range(200)]
    assert interval.point == pytest.approx(4.5)
    assert interval.lower == pytest.approx(np.quantile(resampled, 0.05)) and interval.upper == pytest.approx(np.quantile(resampled, 0.95))


def test_bootstrap_interval_resamples_the_mask_with_the_rows_and_leaves_out_undefined_resamples() -> None:
    """With a label mask the statistic is evaluated as "statistic(predictions, outcomes, mask) ... (resampled with the
    same rows)"; a resample whose statistic is NaN is left out, and with none defined the interval is NaN."""
    predictions = np.arange(8, dtype=float)[:, None]
    outcomes = np.zeros((8, 1))
    mask = np.array([[True], [False], [True], [False], [True], [True], [False], [True]])

    def mean_over_labelled_rows(chosen_predictions, chosen_outcomes, chosen_mask):
        labelled = chosen_mask[:, 0]
        return float(chosen_predictions[labelled, 0].mean()) if labelled.sum() >= 3 else float("nan")

    interval = bootstrap_interval(mean_over_labelled_rows, predictions, outcomes, num_bootstrap=300, random_seed=1, mask=mask)
    generator = np.random.default_rng(1)
    resampled = []
    for _ in range(300):
        rows = generator.integers(0, 8, size=8)
        value = mean_over_labelled_rows(predictions[rows], outcomes[rows], mask[rows])
        if not np.isnan(value):
            resampled.append(value)
    assert len(resampled) < 300  # some resamples were undefined and left out
    assert interval.lower == pytest.approx(np.quantile(resampled, 0.025)) and interval.upper == pytest.approx(np.quantile(resampled, 0.975))
    never_defined = bootstrap_interval(lambda p, y, m: float("nan"), predictions, outcomes, num_bootstrap=20, mask=mask)
    assert np.isnan(never_defined.point) and np.isnan(never_defined.lower) and np.isnan(never_defined.upper)


def test_per_symptom_metrics_read_the_labelled_rows_and_auprc_is_nan_without_a_positive() -> None:
    """per_symptom_auprc: "AUPRC over the labelled rows; NaN when they hold no positive"; per_symptom_auroc over the
    labelled rows as well."""
    predictions = np.array([[0.9], [0.8], [0.1], [0.7], [0.2]])
    outcomes = np.array([[1.0], [0.0], [1.0], [0.0], [0.0]])
    mask = np.array([[True], [True], [False], [True], [True]])  # the low-scored positive is set aside
    labelled = mask[:, 0]
    assert per_symptom_auroc(predictions, outcomes, 0, mask) == pytest.approx(roc_auc_score(outcomes[labelled, 0], predictions[labelled, 0])) == 1.0
    assert per_symptom_auprc(predictions, outcomes, 0, mask) == pytest.approx(1.0)
    assert np.isnan(per_symptom_auprc(predictions, np.zeros_like(outcomes), 0))


def test_per_symptom_auprc_is_nan_when_only_a_masked_row_holds_the_positive() -> None:
    """per_symptom_auprc: "NaN when they [the labelled rows] hold no positive", where scikit-learn returns 0.0 and
    bootstrap_interval would count the resample as a score of 0 instead of leaving it out. Added by the independent check
    of 28 November 2026: a mutant that looked for a positive in every row, masked ones included, survived every test file
    that imports the module."""
    predictions = np.array([[0.9], [0.4], [0.2]])
    outcomes = np.array([[1.0], [0.0], [0.0]])
    mask = np.array([[False], [True], [True]])  # the one positive is set aside
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # scikit-learn warns when it is handed no positive
        assert np.isnan(per_symptom_auprc(predictions, outcomes, 0, mask))


def test_a_symptom_is_scorable_with_exactly_the_minimum_positives_and_not_when_every_labelled_row_is_positive() -> None:
    """scorable_symptom: "At least minimum_positives positives and at least one negative among the labelled rows"."""
    outcomes = np.array([[1.0], [1.0], [1.0], [0.0]])
    assert scorable_symptom(outcomes, 0, 3) is True
    assert scorable_symptom(outcomes, 0, 4) is False
    assert scorable_symptom(outcomes[:3], 0, 3) is False  # no negative


def test_mean_reciprocal_rank_reads_the_best_ranked_positive_of_each_perturbation() -> None:
    """mean_reciprocal_rank: "1 / rank of the best-ranked positive"; the ranking is by descending score."""
    predictions = np.array([[0.9, 0.5, 0.1, 0.3], [0.1, 0.2, 0.3, 0.4]])
    outcomes = np.array([[0.0, 1.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]])
    assert mean_reciprocal_rank(predictions, outcomes) == pytest.approx(np.mean([1 / 2, 1 / 1]))


def test_hits_at_k_counts_a_positive_inside_the_top_k_only_and_k_is_three_by_default() -> None:
    predictions = np.array([[0.9, 0.8, 0.7, 0.6, 0.5]])
    positive_fourth = np.array([[0.0, 0.0, 0.0, 1.0, 0.0]])
    positive_third = np.array([[0.0, 0.0, 1.0, 0.0, 0.0]])
    assert hits_at_k(predictions, positive_fourth) == 0.0 and hits_at_k(predictions, positive_fourth, k=4) == 1.0
    assert hits_at_k(predictions, positive_third) == 1.0 and hits_at_k(predictions, positive_third, k=2) == 0.0
    mask = np.array([[False, True, True, True, True]])  # the top-scored symptom is set aside, so the fourth moves to third
    assert hits_at_k(predictions, positive_fourth, mask=mask) == 1.0


def test_expected_calibration_error_weighs_each_bin_by_its_share_and_puts_a_prediction_of_one_in_the_last_bin() -> None:
    """The expected calibration error: the sum over bins of the bin's share of the pairs times |mean prediction -
    mean outcome| in it; the last bin is closed, so a prediction of exactly 1 is counted."""
    predictions = np.array([[0.05, 0.05, 0.05, 1.0]])
    outcomes = np.array([[0.0, 0.0, 1.0, 0.0]])
    expected = 0.75 * abs(0.05 - 1 / 3) + 0.25 * abs(1.0 - 0.0)
    assert expected_calibration_error(predictions, outcomes) == pytest.approx(expected)
    mask = np.array([[True, True, False, True]])  # the masked pair leaves both the predictions and the outcomes
    assert expected_calibration_error(predictions, outcomes, mask=mask) == pytest.approx((2 / 3) * 0.05 + (1 / 3) * 1.0)


def test_macro_auprc_by_stratum_scores_a_symptom_with_exactly_the_minimum_positives_and_one_negative_among_the_labelled_rows() -> None:
    """macro_auprc_by_stratum: "A symptom is scored inside a stratum when it has at least minimum_positives positives
    and one negative there"; masked pairs are left out."""
    predictions = np.array([[0.9, 0.9], [0.2, 0.2], [0.3, 0.8], [0.1, 0.1]])  # the first symptom ranks a negative second, so its AUPRC is below 1
    outcomes = np.array([[1.0, 1.0], [1.0, 0.0], [0.0, 1.0], [0.0, 1.0]])  # two positives in the first symptom, three in the second
    strata = ["s", "s", "s", "s"]
    first, second = (average_precision_score(outcomes[:, column], predictions[:, column]) for column in (0, 1))
    assert macro_auprc_by_stratum(predictions, outcomes, strata, minimum_positives=2) == {"s": pytest.approx(np.mean([first, second]))}
    assert macro_auprc_by_stratum(predictions, outcomes, strata, minimum_positives=3) == {"s": pytest.approx(second)}
    second_negative_masked = np.array([[True, True], [True, False], [True, True], [True, True]])
    # with its one negative masked, the second symptom has no negative left and only the first is scored (an all-positive
    # symptom would read 1, so scoring it would move the mean)
    assert first < 1.0
    assert macro_auprc_by_stratum(predictions, outcomes, strata, minimum_positives=1, mask=second_negative_masked) == {"s": pytest.approx(first)}


def test_macro_auprc_by_degree_bin_puts_the_lowest_degrees_in_the_first_bin_and_keeps_an_empty_bin() -> None:
    """Bins are "degree quantiles over the rows given", low degree first; "an empty bin keeps its place in the result"."""
    predictions = np.array([[0.9], [0.8], [0.1], [0.2], [0.7], [0.3]])
    outcomes = np.array([[1.0], [1.0], [0.0], [0.0], [1.0], [0.0]])
    degrees = np.array([1.0, 2.0, 3.0, 10.0, 11.0, 12.0])
    scored = macro_auprc_by_degree_bin(predictions, outcomes, degrees, num_bins=2, minimum_positives=1)
    assert list(scored) == ["degree_bin_0_[1,3]_n3", "degree_bin_1_[10,12]_n3"]
    assert scored["degree_bin_0_[1,3]_n3"] == pytest.approx(1.0)
    assert scored["degree_bin_1_[10,12]_n3"] == pytest.approx(average_precision_score([0, 1, 0], [0.2, 0.7, 0.3]))
    two_rows_three_bins = macro_auprc_by_degree_bin(predictions[:2], outcomes[:2], degrees[:2], num_bins=3, minimum_positives=1)
    assert len(two_rows_three_bins) == 3 and list(two_rows_three_bins)[2] == "degree_bin_2_[nan,nan]_n0"


def test_micro_auprc_is_nan_when_every_labelled_pair_is_positive() -> None:
    """micro_auprc: "NaN when the labelled pairs hold no positive or no negative"."""
    assert np.isnan(micro_auprc(np.array([[0.2, 0.9]]), np.array([[1.0, 1.0]])))


def test_the_paired_bootstrap_resamples_both_predictors_and_the_mask_with_the_same_rows() -> None:
    """paired_bootstrap_difference: "Both prediction matrices are resampled with the same row indices"; the point is
    aggregate(A) - aggregate(B), "resamples where the difference is undefined are skipped", and the fraction favouring A
    counts the resamples where A is ahead."""
    generator = np.random.default_rng(5)
    predictions_a, outcomes = generator.random((30, 2)), (generator.random((30, 2)) < 0.3).astype(float)
    same = paired_bootstrap_difference(predictions_a, predictions_a.copy(), outcomes, micro_auprc, num_bootstrap=50)
    assert same["difference"] == 0.0 and same["lower"] == 0.0 and same["upper"] == 0.0 and same["fraction_resamples_favoring_a"] == 0.0
    perfect = outcomes + 0.01 * predictions_a
    mask = generator.random((30, 2)) < 0.7
    result = paired_bootstrap_difference(perfect, predictions_a, outcomes, micro_auprc, num_bootstrap=60, random_seed=2, mask=mask)
    assert result["difference"] == pytest.approx(micro_auprc(perfect, outcomes, mask) - micro_auprc(predictions_a, outcomes, mask)) and result["difference"] > 0
    replay, differences = np.random.default_rng(2), []
    for _ in range(60):
        rows = replay.integers(0, 30, size=30)
        differences.append(micro_auprc(perfect[rows], outcomes[rows], mask[rows]) - micro_auprc(predictions_a[rows], outcomes[rows], mask[rows]))
    assert result["lower"] == pytest.approx(np.quantile(differences, 0.025)) and result["upper"] == pytest.approx(np.quantile(differences, 0.975))

    def undefined_on_some_resamples(chosen_predictions, chosen_outcomes, chosen_mask):
        return float("nan") if chosen_outcomes[:, 0].sum() < outcomes[:, 0].sum() else float(chosen_predictions.mean())

    skipping = paired_bootstrap_difference(perfect, predictions_a, outcomes, undefined_on_some_resamples, num_bootstrap=60, random_seed=2)
    assert 0 < skipping["num_resamples"] < 60 and not np.isnan(skipping["lower"])


def test_the_macro_statistic_needs_five_positives_by_default_and_the_paired_macro_difference_passes_its_minimum_on() -> None:
    """macro_statistic: the mean "over the symptoms with at least minimum_positives positives and one negative"
    (5 by default); paired_bootstrap_macro_difference skips "symptoms with fewer than minimum_positives positives"."""
    outcomes = np.zeros((12, 2))
    outcomes[:5, 0] = 1.0  # five positives
    outcomes[:4, 1] = 1.0  # four
    predictions_a = outcomes + 0.01 * np.arange(12)[:, None]
    predictions_a[:, 1] = 0.5  # a constant ranking: its AUPRC is the base rate, so the two symptoms score differently
    predictions_b = np.tile(np.linspace(1.0, 0.0, 12)[:, None], (1, 2))
    by_default = macro_statistic()(predictions_a, outcomes, None)
    assert by_default == pytest.approx(per_symptom_auprc(predictions_a, outcomes, 0)) == pytest.approx(1.0)
    four = paired_bootstrap_macro_difference(predictions_a, predictions_b, outcomes, num_bootstrap=5, minimum_positives=4)
    expected = np.mean([per_symptom_auprc(predictions_a, outcomes, column) - per_symptom_auprc(predictions_b, outcomes, column) for column in (0, 1)])
    assert four["difference"] == pytest.approx(expected)


def test_degree_strata_make_five_strata_and_put_a_degree_equal_to_an_edge_with_the_degrees_above_it() -> None:
    """degree_strata: num_strata (five) strata from quantile edges, "with equal degrees always in one stratum". Which
    side of an edge a degree equal to it falls on decides which perturbations share a stratum in the within-strata
    readings of H1, so the stratification is pinned here: a degree equal to an edge goes with the degrees above it."""
    assert sorted(set(degree_strata(np.arange(1.0, 101.0)).tolist())) == [0, 1, 2, 3, 4]
    degrees = np.array([1.0, 2.0, 2.0, 2.0, 2.0, 3.0, 3.0, 3.0, 3.0, 9.0])
    # the quantile edges at 0.2, 0.4, 0.6 and 0.8 are 2, 2, 3 and 3: the twos sit on the first edge and the threes on the second
    assert np.quantile(degrees, [0.2, 0.4, 0.6, 0.8]).tolist() == [2.0, 2.0, 3.0, 3.0]
    assert degree_strata(degrees).tolist() == [0, 1, 1, 1, 1, 2, 2, 2, 2, 2]


def test_stratified_auroc_counts_a_tie_as_half_reads_the_labelled_rows_only_and_skips_rows_outside_every_group() -> None:
    """stratified_auroc: a within-group Mann-Whitney statistic (a tie counts one half); rows of group -1 belong to no
    hold-out, and masked pairs are left out."""
    predictions = np.array([[0.5], [0.5], [0.9], [0.1], [0.8]])
    outcomes = np.array([[1.0], [0.0], [1.0], [0.0], [0.0]])
    assert stratified_auroc(predictions[:2], outcomes[:2], np.array([0, 0]), 0) == 0.5
    groups = np.array([0, 0, -1, -1, 0])
    # group 0 holds rows 0, 1 and 4: positive 0.5 against negatives 0.5 (a tie) and 0.8 (below)
    assert stratified_auroc(predictions, outcomes, groups, 0) == pytest.approx(0.25)
    mask = np.array([[True], [True], [True], [True], [False]])
    assert stratified_auroc(predictions, outcomes, groups, 0, mask) == pytest.approx(0.5)


def test_rank_normalise_within_groups_leaves_a_row_of_group_minus_one_unchanged() -> None:
    """rank_normalise_within_groups: each score becomes "its tie-averaged rank divided by (group size + 1)" inside its
    group, and "Rows with group -1 are left unchanged"."""
    predictions = np.array([[0.9, 0.1], [0.2, 0.7], [0.55, 0.45], [0.4, 0.4]])
    groups = np.array([0, 0, -1, 0])
    normalised = rank_normalise_within_groups(predictions, groups)
    assert normalised[2].tolist() == [0.55, 0.45]
    assert normalised[[0, 1, 3], 0].tolist() == pytest.approx([3 / 4, 1 / 4, 2 / 4])
    assert normalised[[0, 1, 3], 1].tolist() == pytest.approx([1 / 4, 3 / 4, 2 / 4])
