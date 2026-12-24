"""Planted worlds a leaf code of the simulated nosology's class rule must pass before it is adopted (decision 9.187).

Decision 9.187 (the owner, 24 December 2026) makes these worlds the acceptance test, under test (1) of decision 9.162,
for any leaf code of the class rule in mechanistic_pathway_learning/models/simulated_nosology.py, and keeps the leaf
code of fit_nosology unchanged as the comparator. No replacement is adopted. The worlds are synthetic model units, hold
no physiology and no patient data, and passing them is no evidence of patient benefit.

Why the responses are re-paired. The simulator pairs one patient's responses to treatments A and B, which is
mechanistic information, but a randomised trial identifies each arm's outcome distribution and not the joint
distribution of the two potential outcomes, so a class that rests on the pairing cannot be checked in trial data. A
candidate therefore has to give the same classes when the responses to B are rearranged among the patients of one
baseline presentation, which leaves each arm's outcome distribution in that presentation unchanged.

Every world has two binary baseline symptoms, X1 and X2, two treatments, A (the reference arm) and B, and
CASES_PER_PRESENTATION cases in each of the four baseline presentations. Relief has the shape fit_nosology takes,
[case, treatment, symptom]: the first symptom's relief carries the world and every other symptom's relief is zero in
both arms. In each arm the relief takes two equally frequent values, its centre plus or minus its half-width, all on
the 0.1 grid, so nothing is clipped and the planted means are exact.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Hashable, Sequence

import numpy as np

CASES_PER_PRESENTATION = 250
BASELINE_PRESENTATIONS = ((0, 0), (0, 1), (1, 0), (1, 1))
PAIRING_SCHEMES = ("random", "same_rank", "opposite_rank", "same_rank_if_x2_absent_else_opposite_rank")
EXTRA_ABSENT_SYMPTOMS = 4

# A class rule under test: (baseline [case, symptom], relief [case, treatment, symptom]) -> a function that assigns
# one baseline presentation to (class label, predicted contrast of B against A). The predicted contrast is an array
# whose last axis is the symptom; any leading axes are the candidate's own (fit_nosology gives [treatment, symptom]).
ClassAssignment = Callable[[np.ndarray], tuple[Hashable, np.ndarray]]
ClassRuleFitter = Callable[[np.ndarray, np.ndarray], ClassAssignment]


@dataclass(frozen=True)
class PlantedWorld:
    """One world: what is planted, and the partition of the four baseline presentations a candidate must return."""

    name: str
    planted: str
    splitting_symptom: int | None  # 0 for X1, 1 for X2, None when one class is expected


PLANTED_WORLDS = (
    PlantedWorld("mean_reversal", "the mean advantage of B over A is -0.1 without X1 and +0.1 with it; nothing "
                 "differs by X2", 0),
    PlantedWorld("shared_prognostic_spread", "no advantage; both arms' half-width is 0.1 without X2 and 0.2 with it",
                 None),
    PlantedWorld("spread_crossover", "equal means; the half-widths of A and B are 0.1 and 0.2 without X2 and 0.2 "
                 "and 0.1 with it", 1),
    PlantedWorld("null", "nothing differs", None),
    PlantedWorld("prognosis_with_constant_advantage", "arm A's centre is 0.3 without X2 and 0.5 with it, and B is "
                 "0.1 higher everywhere", None),
)


def planted_world_population(world_name: str) -> tuple[np.ndarray, np.ndarray]:
    """Return baseline [case, 2] and relief [case, 2 treatments, 2 symptoms] for one world, in tenths made exact."""
    baseline = np.repeat(np.array(BASELINE_PRESENTATIONS), CASES_PER_PRESENTATION, axis=0)
    has_x1, has_x2 = baseline.T
    case_count = len(baseline)
    low_or_high = np.tile([-1, 1], case_count // 2)
    centre_a_tenths = np.full(case_count, 4)
    centre_b_tenths = np.full(case_count, 4)
    half_width_a_tenths = np.ones(case_count, dtype=int)
    half_width_b_tenths = np.ones(case_count, dtype=int)
    if world_name == "mean_reversal":
        centre_b_tenths = centre_b_tenths + 2 * has_x1 - 1
    elif world_name == "shared_prognostic_spread":
        half_width_a_tenths = half_width_a_tenths + has_x2
        half_width_b_tenths = half_width_b_tenths + has_x2
    elif world_name == "spread_crossover":
        half_width_a_tenths = half_width_a_tenths + has_x2
        half_width_b_tenths = half_width_b_tenths + 1 - has_x2
    elif world_name == "prognosis_with_constant_advantage":
        centre_a_tenths = 3 + 2 * has_x2
        centre_b_tenths = centre_a_tenths + 1
    elif world_name != "null":
        raise ValueError(f"unknown planted world {world_name!r}")
    relief = np.zeros((case_count, 2, 2))
    relief[:, 0, 0] = (centre_a_tenths + low_or_high * half_width_a_tenths) / 10
    relief[:, 1, 0] = (centre_b_tenths + low_or_high * half_width_b_tenths) / 10
    return baseline, relief


def rearrange_arm_b_within_presentations(baseline: np.ndarray, relief: np.ndarray, scheme: str, *,
                                         seed: int = 0) -> np.ndarray:
    """Permute the cases' responses to B within each baseline presentation; each arm's distribution there is kept.

    The whole response vector of a case to B moves together, ordered by the first symptom's relief. "same_rank"
    gives the case with the k-th lowest relief on A the k-th lowest on B, "opposite_rank" the k-th highest, and the
    fourth scheme uses the first where X2 is absent and the second where it is present, which makes the pairing
    structure differ by a symptom that the arm distributions do not distinguish.
    """
    if scheme not in PAIRING_SCHEMES:
        raise ValueError(f"unknown pairing scheme {scheme!r}")
    random_generator = np.random.default_rng(seed)
    rearranged = relief.copy()
    for presentation in np.unique(baseline, axis=0):
        cases = np.flatnonzero((baseline == presentation).all(axis=1))
        cases_by_relief_on_a = cases[np.argsort(relief[cases, 0, 0], kind="stable")]
        cases_by_relief_on_b = cases[np.argsort(relief[cases, 1, 0], kind="stable")]
        presentation_scheme = scheme
        if scheme == "same_rank_if_x2_absent_else_opposite_rank":
            presentation_scheme = "opposite_rank" if presentation[1] else "same_rank"
        if presentation_scheme == "random":
            rearranged[cases, 1] = relief[random_generator.permutation(cases), 1]
        elif presentation_scheme == "same_rank":
            rearranged[cases_by_relief_on_a, 1] = relief[cases_by_relief_on_b, 1]
        else:
            rearranged[cases_by_relief_on_a, 1] = relief[cases_by_relief_on_b[::-1], 1]
    return rearranged


def with_extra_absent_symptoms(baseline: np.ndarray, relief: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Append EXTRA_ABSENT_SYMPTOMS symptoms no case has at baseline and whose relief is zero in both arms.

    They carry no information, so a class rule has to return the same classes with them. A leaf code that charges
    every class for every outcome column, as the categorical code of fit_nosology does, fails here.
    """
    case_count = len(baseline)
    wider_baseline = np.concatenate((baseline, np.zeros((case_count, EXTRA_ABSENT_SYMPTOMS), dtype=baseline.dtype)),
                                    axis=1)
    wider_relief = np.concatenate((relief, np.zeros((case_count, relief.shape[1], EXTRA_ABSENT_SYMPTOMS))), axis=2)
    return wider_baseline, wider_relief


def _classes_and_predictions(assign: ClassAssignment, symptom_count: int) -> tuple[tuple[int, ...], list[np.ndarray]]:
    """The partition of the four presentations (as class indices in order of first use) and each one's prediction."""
    labels, predictions = [], []
    for presentation in BASELINE_PRESENTATIONS:
        full_presentation = np.zeros(symptom_count, dtype=int)
        full_presentation[:2] = presentation
        label, predicted_contrast = assign(full_presentation)
        labels.append(label)
        predictions.append(np.asarray(predicted_contrast, dtype=float)[..., 0])  # the first symptom carries the world
    first_use = {label: index for index, label in reversed(list(enumerate(labels)))}
    order = sorted(set(labels), key=first_use.get)
    return tuple(order.index(label) for label in labels), predictions


def expected_partition(world: PlantedWorld) -> tuple[int, ...]:
    """The class index of each of BASELINE_PRESENTATIONS under the complete expected tree."""
    if world.splitting_symptom is None:
        return (0, 0, 0, 0)
    return tuple(presentation[world.splitting_symptom] for presentation in BASELINE_PRESENTATIONS)


def acceptance_failures(fit_class_rule: ClassRuleFitter, *, worlds: Sequence[PlantedWorld] = PLANTED_WORLDS,
                        tolerance: float = 1e-9) -> list[str]:
    """Every way a class rule fails decision 9.187's acceptance test; an empty list means it passes.

    On each world the rule must, under each of PAIRING_SCHEMES: return the complete expected partition; predict the
    same contrasts as under the first scheme; return the same partition with the predicted contrasts negated when the
    two treatments are swapped; and return the same partition with EXTRA_ABSENT_SYMPTOMS uninformative symptoms added.
    Where the world plants a direction (mean_reversal), every predicted contrast of the first symptom is negative
    without X1 and positive with it. Where a split is expected, the two classes' predictions differ.
    """
    failures = []
    for world in worlds:
        baseline, relief = planted_world_population(world.name)
        wanted = expected_partition(world)
        reference_predictions = None
        for scheme in PAIRING_SCHEMES:
            where = f"{world.name}, pairing {scheme}"
            rearranged = rearrange_arm_b_within_presentations(baseline, relief, scheme)
            partition, predictions = _classes_and_predictions(fit_class_rule(baseline, rearranged), 2)
            if partition != wanted:
                failures.append(f"{where}: classes {partition} of the presentations {BASELINE_PRESENTATIONS}, "
                                f"expected {wanted}")
            if reference_predictions is None:
                reference_predictions = predictions
            elif any(first.shape != later.shape or not np.allclose(first, later, atol=tolerance)
                     for first, later in zip(reference_predictions, predictions)):
                failures.append(f"{where}: predicted contrasts differ from those under pairing {PAIRING_SCHEMES[0]}")
            if partition == wanted and world.name == "mean_reversal" and not all(
                    (prediction < 0).all() if not presentation[0] else (prediction > 0).all()
                    for presentation, prediction in zip(BASELINE_PRESENTATIONS, predictions)):
                failures.append(f"{where}: the predicted contrasts do not favour A without X1 and B with it")
            if partition == wanted and world.splitting_symptom is not None and np.allclose(
                    predictions[wanted.index(0)], predictions[wanted.index(1)], atol=tolerance):
                failures.append(f"{where}: the two classes carry the same predicted contrast")
            swapped_partition, swapped_predictions = _classes_and_predictions(
                fit_class_rule(baseline, rearranged[:, ::-1]), 2)
            if swapped_partition != partition:
                failures.append(f"{where}: swapping the treatments' names changes the classes to {swapped_partition}")
            elif any(not np.allclose(prediction, -swapped, atol=tolerance)
                     for prediction, swapped in zip(predictions, swapped_predictions)):
                failures.append(f"{where}: swapping the treatments' names does not negate the predicted contrasts")
            wider_baseline, wider_relief = with_extra_absent_symptoms(baseline, rearranged)
            wider_partition, _ = _classes_and_predictions(fit_class_rule(wider_baseline, wider_relief),
                                                          wider_baseline.shape[1])
            if wider_partition != partition:
                failures.append(f"{where}: adding {EXTRA_ABSENT_SYMPTOMS} uninformative symptoms changes the classes "
                                f"to {wider_partition}")
    return failures
