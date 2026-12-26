"""Checks on mechanistic_pathway_learning/models/link_determinability.py, decision 9.160 (17) and (4).

The two floors are checked against the inequality they come from rather than against themselves: the tighter form
must never sit below the looser one, both must fall to zero as the two models part, and each must take the value at
B = 0 that its algebra gives. The 1/2 at B = 0 is checked explicitly, because row 9.160 records that the thread
first wrote 1/4 there and corrected itself from the transcript: a quarter is that bound restated for the average
error, not for the sum of the two errors.
"""

from __future__ import annotations

import math

import pytest

from mechanistic_pathway_learning.models.link_determinability import (
    REPORTED_BESIDE_CUT_OFF,
    RULED_DETERMINABILITY_CUT_OFF,
    determinable_counts,
    is_determinable,
    label_information_about_a_log_odds,
    link_state,
    smallest_achievable_total_error_looser,
    smallest_achievable_total_error_tighter,
    smallest_distance_that_is_determinable,
)


def test_the_two_floors_take_their_algebraic_values_where_the_models_coincide():
    """At B = 0 the two models are the same, so no test can do better than guessing."""
    assert smallest_achievable_total_error_tighter(0.0) == pytest.approx(1.0)
    assert smallest_achievable_total_error_looser(0.0) == pytest.approx(0.5)
    # the correction row 9.160 records: the looser form's cap is a half, not a quarter
    assert smallest_achievable_total_error_looser(0.0) != pytest.approx(0.25)


def test_the_tighter_form_is_never_the_smaller_one():
    """"Tighter" means it demands more evidence, so its floor is the higher of the two everywhere."""
    for distance in [0.0, 0.01, 0.1, 0.5, 1.0, 1.1639, 2.0, 5.0, 20.0]:
        tighter = smallest_achievable_total_error_tighter(distance)
        looser = smallest_achievable_total_error_looser(distance)
        assert tighter >= looser - 1e-12, f"the tighter floor fell below the looser one at B = {distance}"


def test_both_floors_fall_as_the_models_part_and_meet_in_the_limit():
    distances = [0.5, 1.0, 2.0, 4.0, 8.0]
    for earlier, later in zip(distances, distances[1:]):
        assert smallest_achievable_total_error_tighter(later) < smallest_achievable_total_error_tighter(earlier)
        assert smallest_achievable_total_error_looser(later) < smallest_achievable_total_error_looser(earlier)
    # as B grows, 1 - sqrt(1 - x) -> x/2 and the looser form is x/2 exactly, so the two agree
    far = 12.0
    assert (smallest_achievable_total_error_tighter(far) / smallest_achievable_total_error_looser(far)
            == pytest.approx(1.0, rel=1e-5))


def test_the_threshold_distance_inverts_the_floor():
    for use_the_tighter_form in (True, False):
        threshold = smallest_distance_that_is_determinable(RULED_DETERMINABILITY_CUT_OFF, use_the_tighter_form)
        floor = (smallest_achievable_total_error_tighter if use_the_tighter_form
                 else smallest_achievable_total_error_looser)(threshold)
        assert floor == pytest.approx(RULED_DETERMINABILITY_CUT_OFF)
        assert is_determinable(threshold + 1e-9, RULED_DETERMINABILITY_CUT_OFF, use_the_tighter_form)
        assert not is_determinable(threshold - 1e-6, RULED_DETERMINABILITY_CUT_OFF, use_the_tighter_form)


def test_the_ruled_form_costs_about_one_percent_more_evidence():
    """Both thresholds sit near 1.15 nats, so the choice of form moves what counts as determinable only a little.
    Written out so that a change to either formula shows up as a number, not as a passing inequality."""
    tighter_threshold = smallest_distance_that_is_determinable(0.05, True)
    looser_threshold = smallest_distance_that_is_determinable(0.05, False)
    assert tighter_threshold == pytest.approx(-0.5 * math.log(1.0 - 0.95 ** 2))
    assert looser_threshold == pytest.approx(-0.5 * math.log(0.1))
    assert tighter_threshold == pytest.approx(1.1643, abs=1e-3)
    assert looser_threshold == pytest.approx(1.1513, abs=1e-3)
    assert 1.0 < tighter_threshold / looser_threshold < 1.02


def test_a_link_the_labels_cannot_settle_is_not_determinable_however_the_fit_came_out():
    """The floor comes first: 9.160 reports such a link as not determinable, not as closed."""
    indistinguishable = 0.1  # a floor far above the cut-off
    for fit in (True, False):
        assert link_state(fit, indistinguishable).state == "not determinable"
    well_separated = 3.0
    assert link_state(True, well_separated).state == "open"
    assert link_state(False, well_separated).state == "closed"
    reported = link_state(True, well_separated)
    assert reported.floor_under_the_ruled_form >= reported.floor_under_the_other_form


def test_the_three_counts_reported_together():
    distances = [0.0, 0.5, 1.0, 1.155, 1.2, 3.0]
    counts = determinable_counts(distances)
    assert counts["links"] == len(distances)
    # the looser form admits at least as many links as the ruled one, since its floor is the lower
    assert counts["determinable_looser_at_0.05"] >= counts["determinable_tighter_at_0.05"]
    # a laxer cut-off admits at least as many again
    assert counts["determinable_tighter_at_0.25"] >= counts["determinable_tighter_at_0.05"]
    assert REPORTED_BESIDE_CUT_OFF == 0.25 and RULED_DETERMINABILITY_CUT_OFF == 0.05
    # B = 1.155 sits between the two thresholds, so exactly there the two forms disagree
    assert is_determinable(1.155, 0.05, False) and not is_determinable(1.155, 0.05, True)


def test_both_floors_hold_against_exactly_computed_models():
    """The strongest check available: build two simple hypotheses whose total error can be computed exactly, and
    see that neither floor is ever below it. For two simple hypotheses the best test's total error is exactly
    1 - TV(P, Q), so this checks the formulas against the quantity they bound rather than against themselves. The
    tighter floor turns out to be attained to floating-point precision on at least one pair, which is what makes it
    the smallest achievable error rather than a loose claim."""
    def exact_total_error_and_distance(symptom_rate_with_link, symptom_rate_without_link, rows):
        def binomial_mass(successes, rate):
            return math.comb(rows, successes) * rate ** successes * (1 - rate) ** (rows - successes)
        outcomes = range(rows + 1)
        total_variation = 0.5 * sum(
            abs(binomial_mass(k, symptom_rate_with_link) - binomial_mass(k, symptom_rate_without_link))
            for k in outcomes)
        bhattacharyya_coefficient = sum(
            math.sqrt(binomial_mass(k, symptom_rate_with_link) * binomial_mass(k, symptom_rate_without_link))
            for k in outcomes)
        return 1.0 - total_variation, -math.log(bhattacharyya_coefficient)

    smallest_slack = 1.0
    for rate_with in (0.1, 0.3, 0.5, 0.7):
        for rate_without in (0.15, 0.4, 0.6, 0.9):
            if rate_with == rate_without:
                continue
            for rows in (1, 3, 10, 40):
                exact_error, distance = exact_total_error_and_distance(rate_with, rate_without, rows)
                assert exact_error >= smallest_achievable_total_error_tighter(distance) - 1e-12, (
                    f"the tighter floor exceeded the exact error at {rate_with}, {rate_without}, {rows} rows")
                assert exact_error >= smallest_achievable_total_error_looser(distance) - 1e-12
                smallest_slack = min(smallest_slack, exact_error - smallest_achievable_total_error_tighter(distance))
    assert smallest_slack < 1e-9, "the tighter floor should be attained somewhere, or it is not the smallest"


def test_the_information_form_of_p():
    """9.160 (4) as ruled 25 December 2026: n_yes n_no / n, not the smaller of the two counts."""
    assert label_information_about_a_log_odds(50, 50) == pytest.approx(25.0)
    assert label_information_about_a_log_odds(10, 90) == pytest.approx(9.0)
    # the smaller count would give 10 here, so the two forms are not the same quantity
    assert label_information_about_a_log_odds(10, 90) != pytest.approx(min(10, 90))
    # it is largest when the labels are balanced, which is what makes it an information
    balanced = label_information_about_a_log_odds(50, 50)
    for yes in (1, 10, 25, 40, 49):
        assert label_information_about_a_log_odds(yes, 100 - yes) < balanced
    assert label_information_about_a_log_odds(0, 40) == 0.0  # no information about a log-odds from one class alone
    assert label_information_about_a_log_odds(0, 0) == 0.0


def test_the_arguments_are_checked():
    for bad_distance in (-0.1, -5.0):
        with pytest.raises(ValueError):
            smallest_achievable_total_error_tighter(bad_distance)
        with pytest.raises(ValueError):
            smallest_achievable_total_error_looser(bad_distance)
    for bad_cut_off in (0.0, 1.0, -0.5, 2.0):
        with pytest.raises(ValueError):
            smallest_distance_that_is_determinable(bad_cut_off)
    with pytest.raises(ValueError):
        label_information_about_a_log_odds(-1, 5)


def test_the_tighter_form_does_not_collapse_where_the_models_are_far_apart():
    """Computed as 1 - sqrt(1 - x) the tighter floor loses every digit as x falls and reaches exactly 0 past B of
    about 18.7, which would report a link no evidence could settle as perfectly determinable. The stable form keeps
    falling and agrees with the looser form, as it must in that limit."""
    for distance in (15.0, 19.0, 25.0, 40.0, 100.0):
        tighter = smallest_achievable_total_error_tighter(distance)
        assert tighter > 0.0, f"the tighter floor collapsed to zero at B = {distance}"
        assert tighter == pytest.approx(smallest_achievable_total_error_looser(distance), rel=1e-9)
    naive = 1.0 - math.sqrt(1.0 - math.exp(-2.0 * 19.0))
    assert naive == 0.0, "the naive form is expected to collapse here, which is why this test exists"


def test_the_threshold_is_itself_determinable_under_both_forms():
    """An inversion that lands one ulp on the wrong side returns a B the module's own test then rejects."""
    for cut_off in (0.001, 0.01, 0.05, 0.1, 0.25, 0.4):
        for use_the_tighter_form in (True, False):
            threshold = smallest_distance_that_is_determinable(cut_off, use_the_tighter_form)
            assert is_determinable(threshold, cut_off, use_the_tighter_form), (
                f"the threshold is not determinable at cut-off {cut_off}, tighter={use_the_tighter_form}")
            assert not is_determinable(threshold * (1 - 1e-6), cut_off, use_the_tighter_form), "not the smallest"


def test_the_tighter_form_is_what_decides_a_link_s_state():
    """9.160 (17): "the floor is the tighter ... with both counts reported". At a B between the two thresholds the
    two forms disagree, and the reported state must follow the tighter one."""
    between = 1.155  # above the looser threshold, below the tighter one
    assert is_determinable(between, RULED_DETERMINABILITY_CUT_OFF, use_the_tighter_form=False)
    assert not is_determinable(between, RULED_DETERMINABILITY_CUT_OFF, use_the_tighter_form=True)
    assert link_state(True, between).state == "not determinable", "the looser form decided, against 9.160 (17)"


def test_the_symptom_probability_and_the_distance_match_the_planted_implementation() -> None:
    """These are the inputs 9.160 (17)'s floor is computed from, and experiments/run_planted_head_checks_rerun.py
    carries its own copies for the runs it has reported. The package's have to give the same numbers."""
    import sys
    from pathlib import Path

    import numpy as np

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
    from run_planted_head_checks_rerun import bhattacharyya_distance, symptom_probability_np

    from mechanistic_pathway_learning.models.link_determinability import (
        bhattacharyya_distance_between_label_distributions,
        symptom_probability_under_a_noisy_or_head,
    )

    generator = np.random.default_rng(20261226)
    for _ in range(8):
        rows, modules = int(generator.integers(3, 40)), int(generator.integers(1, 9))
        activation = generator.random((rows, modules))
        links = generator.random(modules)
        leak_cost = float(generator.uniform(1e-6, 2.0))
        mine = symptom_probability_under_a_noisy_or_head(activation, links, leak_cost)
        theirs = symptom_probability_np(activation, links, leak_cost)
        assert np.allclose(mine, theirs, rtol=0, atol=1e-15)
        without = symptom_probability_under_a_noisy_or_head(activation, np.concatenate([[0.0], links[1:]]), leak_cost)
        assert bhattacharyya_distance_between_label_distributions(mine, without) == pytest.approx(
            bhattacharyya_distance(mine, without), rel=1e-12)


def test_the_distance_is_zero_for_one_distribution_against_itself_and_grows_as_they_part() -> None:
    import numpy as np

    from mechanistic_pathway_learning.models.link_determinability import (
        bhattacharyya_distance_between_label_distributions as distance,
    )

    one = np.array([0.2, 0.5, 0.8])
    assert distance(one, one) == pytest.approx(0.0, abs=1e-12)
    assert distance(one, np.array([0.25, 0.5, 0.8])) < distance(one, np.array([0.6, 0.5, 0.8]))
    with pytest.raises(ValueError, match="the same rows"):
        distance(one, np.array([0.2, 0.5]))


def test_the_symptom_probability_refuses_a_shape_or_a_leak_it_cannot_read() -> None:
    import numpy as np

    from mechanistic_pathway_learning.models.link_determinability import (
        symptom_probability_under_a_noisy_or_head as probability,
    )

    activation = np.array([[0.5, 0.5]])
    with pytest.raises(ValueError, match=r"\[P, K\]"):
        probability(np.array([0.5, 0.5]), np.array([0.3, 0.3]), 0.1)
    with pytest.raises(ValueError, match=r"\[K\] for K=2"):
        probability(activation, np.array([0.3]), 0.1)
    with pytest.raises(ValueError, match="not negative"):
        probability(activation, np.array([0.3, 0.3]), -0.1)
