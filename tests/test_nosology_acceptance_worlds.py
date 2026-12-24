"""The planted worlds of decision 9.187: the fixtures, the checker, and the existing leaf code as the comparator."""
import numpy as np
import pytest

from mechanistic_pathway_learning.evaluation.nosology_acceptance_worlds import (
    BASELINE_PRESENTATIONS,
    CASES_PER_PRESENTATION,
    PAIRING_SCHEMES,
    PLANTED_WORLDS,
    acceptance_failures,
    planted_world_population,
    rearrange_arm_b_within_presentations,
    with_extra_absent_symptoms,
)
from mechanistic_pathway_learning.models.simulated_nosology import fit_nosology


def cases_of(baseline, presentation):
    return np.flatnonzero((baseline[:, :2] == presentation).all(axis=1))


def test_each_world_plants_exactly_what_it_states():
    mean_advantage = {}
    for world in PLANTED_WORLDS:
        baseline, relief = planted_world_population(world.name)
        assert baseline.shape == (4 * CASES_PER_PRESENTATION, 2) and relief.shape == (len(baseline), 2, 2)
        assert not relief[:, :, 1].any()
        np.testing.assert_allclose(relief * 10, np.rint(relief * 10), atol=1e-12)
        mean_advantage[world.name] = [float((relief[rows, 1, 0] - relief[rows, 0, 0]).mean())
                                      for rows in (cases_of(baseline, p) for p in BASELINE_PRESENTATIONS)]
    np.testing.assert_allclose(mean_advantage["mean_reversal"], [-0.1, -0.1, 0.1, 0.1], atol=1e-12)
    np.testing.assert_allclose(mean_advantage["prognosis_with_constant_advantage"], [0.1] * 4, atol=1e-12)
    for name in ("shared_prognostic_spread", "spread_crossover", "null"):
        np.testing.assert_allclose(mean_advantage[name], 0, atol=1e-12)
    baseline, relief = planted_world_population("spread_crossover")
    spread = [[float(relief[cases_of(baseline, (0, x2)), arm, 0].std()) for arm in (0, 1)] for x2 in (0, 1)]
    np.testing.assert_allclose(spread, [[0.1, 0.2], [0.2, 0.1]], atol=1e-12)
    with pytest.raises(ValueError, match="unknown planted world"):
        planted_world_population("unplanted")


@pytest.mark.parametrize("scheme", PAIRING_SCHEMES)
def test_rearranging_keeps_each_arm_distribution_within_a_presentation(scheme):
    baseline, relief = planted_world_population("spread_crossover")
    rearranged = rearrange_arm_b_within_presentations(baseline, relief, scheme)
    np.testing.assert_array_equal(rearranged[:, 0], relief[:, 0])
    for presentation in BASELINE_PRESENTATIONS:
        rows = cases_of(baseline, presentation)
        np.testing.assert_array_equal(np.sort(rearranged[rows, 1, 0]), np.sort(relief[rows, 1, 0]))
    contrast = rearranged[:, 1, 0] - rearranged[:, 0, 0]
    spread_of_contrast = [float(contrast[cases_of(baseline, (0, x2))].std()) for x2 in (0, 1)]
    if scheme == "same_rank":
        np.testing.assert_allclose(spread_of_contrast, [0.1, 0.1], atol=1e-12)
    if scheme == "opposite_rank":
        np.testing.assert_allclose(spread_of_contrast, [0.3, 0.3], atol=1e-12)
    if scheme == "same_rank_if_x2_absent_else_opposite_rank":
        np.testing.assert_allclose(spread_of_contrast, [0.1, 0.3], atol=1e-12)
    with pytest.raises(ValueError, match="unknown pairing scheme"):
        rearrange_arm_b_within_presentations(baseline, relief, "unpaired")


def classes_by_ordered_arm_contrast(baseline, relief):
    """A class rule that reads only each presentation's arm distributions, to show the worlds can be passed.

    A presentation's signature is the mean difference between the sorted responses to B and to A in the lower and in
    the upper half of the ranks; presentations with one signature form a class. It fits no code and is no candidate.
    """
    signature_of = {}
    for presentation in np.unique(baseline, axis=0):
        rows = np.flatnonzero((baseline == presentation).all(axis=1))
        ordered_contrast = np.sort(relief[rows, 1], axis=0) - np.sort(relief[rows, 0], axis=0)
        halves = np.stack((ordered_contrast[:len(rows) // 2].mean(axis=0), ordered_contrast[len(rows) // 2:].mean(axis=0)))
        signature_of[tuple(presentation)] = np.round(halves, 9)

    def assign(presentation):
        signature = signature_of[tuple(int(present) for present in presentation)]
        return signature.tobytes(), signature

    return assign


def test_a_rule_on_arm_distributions_alone_passes_every_world():
    assert acceptance_failures(classes_by_ordered_arm_contrast) == []


def test_the_checker_reports_a_rule_that_never_splits_and_one_that_always_splits():
    never = acceptance_failures(lambda baseline, relief: lambda presentation: ("root", np.zeros((1, relief.shape[2]))))
    assert {failure.split(",")[0] for failure in never} == {"mean_reversal", "spread_crossover"}
    always = acceptance_failures(
        lambda baseline, relief: lambda presentation: (tuple(presentation[:2]), np.zeros((1, relief.shape[2]))))
    assert {failure.split(",")[0] for failure in always} == {world.name for world in PLANTED_WORLDS}


def test_the_existing_leaf_code_is_the_comparator_and_does_not_pass():
    """Decision 9.187 keeps fit_nosology's categorical leaf code unchanged; this pins what it does on the worlds.

    It codes the paired contrast's whole distribution, so its classes follow the pairing, and it charges every class
    for every symptom's relief column, so uninformative symptoms remove a split it otherwise finds.
    """
    def existing_rule(baseline, relief):
        return fit_nosology(baseline, relief, max_depth=2, steps_per_unit=10).assign

    failures = acceptance_failures(existing_rule)
    assert "mean_reversal, pairing random: adding 4 uninformative symptoms changes the classes to (0, 0, 0, 0)" in failures
    assert any(failure.startswith("null, pairing same_rank_if_x2_absent_else_opposite_rank: classes (0, 1, 0, 1)")
               for failure in failures)
    assert sum(failure.startswith("spread_crossover") for failure in failures) == len(PAIRING_SCHEMES)
    baseline, relief = planted_world_population("mean_reversal")
    relief = rearrange_arm_b_within_presentations(baseline, relief, "random")
    wider_baseline, wider_relief = with_extra_absent_symptoms(baseline, relief)
    assert fit_nosology(baseline, relief, max_depth=2, steps_per_unit=10).split_symptom == 0
    assert fit_nosology(wider_baseline, wider_relief, max_depth=2, steps_per_unit=10).split_symptom is None
