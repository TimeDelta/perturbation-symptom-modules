"""Whether a module-to-symptom link's state can be told from the labels at all: decision 9.160 (17), in the form
ruled on 25 December 2026, with (4)'s information form of P beside it.

What it is for. 9.160 (2 December 2026) rules that each link is reported open, closed or **not determinable** from
the labels. A link is not determinable when no test could tell a model holding it from one without it: the labels do
not carry enough information, whatever the fit returns. The floor below is that limit, so a link whose floor sits
above the cut-off is reported as not determinable rather than as closed, and the nosology is built from the
determinate links only, the undeterminable set reported beside it.

The bound. For a model P holding the link and the comparison model Q without it, the total error of any test,
alpha + beta, is bounded below through the Bhattacharyya coefficient rho = sum of sqrt(p q), written as
rho = exp(-B) so that B adds over independent rows (docs/records/2026-12/two_point_bound_2026-12-02.md, which
derives both forms and checks them against Tsybakov's Lemma 2.3 and Polyanskiy and Wu):

    alpha + beta  >=  1 - TV(P, Q)  >=  1 - sqrt(1 - exp(-2B))   the tighter form, from TV <= sqrt(1 - rho^2)
    alpha + beta  >=  (1/2) exp(-2B)                              the looser form, from Tsybakov's Lemma 2.3

**The tighter form decides** (the owner, 25 December 2026 at 05:17Z: "Tighter, both reported"), at a cut-off of
0.05, and the looser form's count is reported beside it, as is the count at a cut-off of 0.25. The two forms agree
as B grows (both fall to zero like exp(-2B)/2) and part company as B falls: at B = 0 the tighter floor is 1 and the
looser floor is 1/2. That 1/2 is the looser form's cap, **not the 1/4 the thread first wrote**, which row 9.160
records as corrected from the transcript on 25 December 2026: a quarter was that bound restated for the average
error, not for the sum of the two errors.

The comparison model. The floor is computed against a refit of the symptom's other links and its leak, not against
the fitted model with the one link deleted (9.160, 25 December 2026). Computing B for a fitted model is the
caller's step and is not here: this module holds the ruled arithmetic, which takes B as given, so that the ruling
and the fitting cannot drift apart. Nothing in the repository calls it yet.

What is not here, and why. The price of a link is not computed here. (4)'s P is below because its form is ruled,
but where P enters a link's price "since (19) was not put" is, in the row's words, "a question left for the owner",
and (7)'s remainder for a link's strength owes a Fisher information under the noisy-OR head that has not been
derived. The gate-times-strength form of a link is ruled and deliberately not built: row 9.160 records that the
reconciliation with 9.158 (16) and 9.159 (17) and (19) "is owed and is not made here, because it may need a
registration change and the rows must not be made to contradict each other quietly".
docs/records/2026-12/link_form_what_is_owed_2026-12-26.md lists what that build needs first.
"""

from __future__ import annotations

import math

import numpy as np
from dataclasses import dataclass

PROBABILITY_MARGIN = 1e-12  # probabilities are held this far inside (0, 1) before a log
RULED_DETERMINABILITY_CUT_OFF = 0.05  # 9.160 (17) as ruled 25 December 2026
REPORTED_BESIDE_CUT_OFF = 0.25  # reported beside it, not the rule


def smallest_achievable_total_error_tighter(bhattacharyya_distance: float) -> float:
    """The tighter floor, 1 - sqrt(1 - exp(-2B)), which 9.160 (17) rules decides. B is the Bhattacharyya distance
    between the model holding the link and the refitted comparison model without it, in nats.

    Written as x / (1 + sqrt(1 - x)) with x = exp(-2B), which is the same number by multiplying through by
    1 + sqrt(1 - x) and avoids subtracting two nearly equal numbers. Computed directly, 1 - sqrt(1 - x) loses every
    significant digit as x falls: past B of about 18.7 it collapses to exactly 0, so a link no evidence could
    settle would be reported as perfectly determinable. The stable form keeps falling smoothly, agreeing with the
    looser form's x/2 as it must.
    """
    if bhattacharyya_distance < 0.0:
        raise ValueError("the Bhattacharyya distance is not negative")
    squared_coefficient = math.exp(-2.0 * bhattacharyya_distance)
    return squared_coefficient / (1.0 + math.sqrt(1.0 - squared_coefficient))


def smallest_achievable_total_error_looser(bhattacharyya_distance: float) -> float:
    """The looser floor, (1/2) exp(-2B), whose count is reported beside the tighter form's. Its cap is 1/2."""
    if bhattacharyya_distance < 0.0:
        raise ValueError("the Bhattacharyya distance is not negative")
    return 0.5 * math.exp(-2.0 * bhattacharyya_distance)


def is_determinable(bhattacharyya_distance: float, cut_off: float = RULED_DETERMINABILITY_CUT_OFF,
                    use_the_tighter_form: bool = True) -> bool:
    """A link is determinable when the smallest total error any test could reach is at or below the cut-off."""
    floor = (smallest_achievable_total_error_tighter(bhattacharyya_distance) if use_the_tighter_form
             else smallest_achievable_total_error_looser(bhattacharyya_distance))
    return floor <= cut_off


def smallest_distance_that_is_determinable(cut_off: float = RULED_DETERMINABILITY_CUT_OFF,
                                           use_the_tighter_form: bool = True) -> float:
    """The B at which a link becomes determinable, by inverting the floor. At the ruled cut-off of 0.05 this is
    about 1.164 nats under the tighter form and about 1.151 under the looser one, so the ruled choice of form moves
    the threshold by about one percent, not by an order."""
    if not 0.0 < cut_off < 1.0:
        raise ValueError("a cut-off is a total error between 0 and 1")
    if use_the_tighter_form:
        # exp(-2B) at which the tighter floor equals the cut-off, nudged so that the returned B satisfies
        # is_determinable: inverting exactly can land one ulp on the wrong side, and a threshold the module's own
        # test then rejects is no threshold
        squared_coefficient = 1.0 - (1.0 - cut_off) ** 2
    else:
        squared_coefficient = 2.0 * cut_off
    squared_coefficient *= 1.0 - 1e-12
    if squared_coefficient >= 1.0:
        # only the looser form reaches here, at a cut-off at or above its cap of 1/2: every link clears it, so no
        # evidence at all is demanded. The tighter form's coefficient is below 1 for every cut-off under 1.
        return 0.0
    return -0.5 * math.log(squared_coefficient)


@dataclass(frozen=True)
class LinkState:
    """How one link is reported under 9.160: open, closed or not determinable."""

    state: str  # "open", "closed" or "not determinable"
    floor_under_the_ruled_form: float
    floor_under_the_other_form: float


def link_state(link_is_open_in_the_fit: bool, bhattacharyya_distance: float,
               cut_off: float = RULED_DETERMINABILITY_CUT_OFF) -> LinkState:
    """One link's reported state. Whether the fit holds the link open is the caller's reading of the fitted model;
    whether that reading can be trusted at all is the floor's, and the floor comes first: a link whose labels cannot
    tell the two models apart is reported as not determinable however the fit came out."""
    tighter = smallest_achievable_total_error_tighter(bhattacharyya_distance)
    looser = smallest_achievable_total_error_looser(bhattacharyya_distance)
    if tighter > cut_off:
        return LinkState("not determinable", tighter, looser)
    return LinkState("open" if link_is_open_in_the_fit else "closed", tighter, looser)


def determinable_counts(bhattacharyya_distances: list[float]) -> dict[str, int]:
    """The counts 9.160 (17) asks to be reported together: the ruled one, the looser form's beside it, and the one
    at the cut-off of 0.25 that is reported beside both."""
    return {
        "determinable_tighter_at_0.05": sum(
            is_determinable(distance, RULED_DETERMINABILITY_CUT_OFF, True) for distance in bhattacharyya_distances),
        "determinable_looser_at_0.05": sum(
            is_determinable(distance, RULED_DETERMINABILITY_CUT_OFF, False) for distance in bhattacharyya_distances),
        "determinable_tighter_at_0.25": sum(
            is_determinable(distance, REPORTED_BESIDE_CUT_OFF, True) for distance in bhattacharyya_distances),
        "links": len(bhattacharyya_distances),
    }


def label_information_about_a_log_odds(number_of_yes_labels: int, number_of_no_labels: int) -> float:
    """9.160 (4) in the form ruled on 25 December 2026: P is n_yes n_no / n, "the Fisher information that n
    yes-or-no labels carry about a log-odds, rather than the smaller of the two counts" (the owner, 05:12Z: "The
    information form").

    Where P enters a link's price is NOT settled: (19) replaced (1/2) ln P with a flat ln(K S), and row 9.160 records
    where P now enters as "a question left for the owner". So this returns the ruled quantity and no caller prices a
    link with it yet.
    """
    if number_of_yes_labels < 0 or number_of_no_labels < 0:
        raise ValueError("label counts are not negative")
    total = number_of_yes_labels + number_of_no_labels
    if total == 0:
        return 0.0
    return number_of_yes_labels * number_of_no_labels / total

# ----------------------------------------------------------------------------------------------------------------
# The inputs the floor is computed from. The floor functions above take B; these are where a fitted head's B comes
# from. experiments/run_planted_head_checks_rerun.py carries its own copies for the runs it has already reported
# (symptom_probability_np, bhattacharyya_distance, two_point_floor), as the planted scripts do; these are the
# package's, for the confirmatory readout. The two agree to twelve significant figures over B in [0, 10], checked on
# 26 December 2026, and differ only in the far tail, where the planted two_point_floor's "sqrt" form subtracts two
# near-equal numbers and loses the answer (1.11e-16 against the correct 1.1598e-16 at B = 18) while
# smallest_achievable_total_error_tighter above does not. A reader lifting that form should take this one.


def symptom_probability_under_a_noisy_or_head(module_activation: np.ndarray, link_strengths: np.ndarray,
                                              leak_cost: float) -> np.ndarray:
    """[P] P(symptom) per perturbation: 1 - exp(-leak_cost) * prod_k (1 - link_k * activation_k), the noisy-OR of
    models/noisy_or_pathway_module_model.py written in numpy and in logs, with the leak as a cost c = -ln(1 - leak)
    as the weak-links pass fits it.

    `module_activation` is [P, K], `link_strengths` [K]. Computed as -expm1 of a log sum so that a small probability
    keeps its precision, which is the range the determinability readout works in.
    """
    activation = np.asarray(module_activation, dtype=float)
    strengths = np.asarray(link_strengths, dtype=float)
    if activation.ndim != 2:
        raise ValueError(f"module_activation is [P, K]; this has shape {activation.shape}")
    if strengths.shape != (activation.shape[1],):
        raise ValueError(f"link_strengths is [K] for K={activation.shape[1]}; this has shape {strengths.shape}")
    if leak_cost < 0.0:
        raise ValueError("the leak cost is -ln(1 - leak) and is not negative")
    per_module = np.minimum(strengths[None, :] * activation, 1.0 - PROBABILITY_MARGIN)
    return -np.expm1(np.minimum(-leak_cost + np.log1p(-per_module).sum(axis=1), -PROBABILITY_MARGIN))


def bhattacharyya_distance_between_label_distributions(one: np.ndarray, other: np.ndarray) -> float:
    """B = -sum_rows ln(sqrt(p q) + sqrt((1 - p)(1 - q))) for two per-row yes-or-no label distributions.

    The rows are independent under both models, so the coefficients multiply and the distances add. This is the B
    that `smallest_achievable_total_error_tighter` and `_looser` read, and it is what 9.160 (17) computes between a
    reference model holding a link and the closest model without it, the symptom's other links and leak refitted
    ("Refit the others", the owner, 2 December 2026 05:15Z).
    """
    first = np.clip(np.asarray(one, dtype=float), PROBABILITY_MARGIN, 1.0 - PROBABILITY_MARGIN)
    second = np.clip(np.asarray(other, dtype=float), PROBABILITY_MARGIN, 1.0 - PROBABILITY_MARGIN)
    if first.shape != second.shape:
        raise ValueError(f"the two distributions cover the same rows; shapes {first.shape} and {second.shape}")
    coefficient = np.sqrt(first * second) + np.sqrt((1.0 - first) * (1.0 - second))
    return float(-np.log(coefficient).sum())
