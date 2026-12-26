"""Amendment item 54: intellectual disability's share of the training objective is scaled to a median construct's,
by a rule computed on the table each run trains on and not by a fixed number.

Decision 9.61, the owner on 23 December 2026, choosing option (c) of that row: "keep them and weight the construct's
loss share to that of a median construct". Separating intellectual disability from cognitive impairment under 9.58
made it the largest construct in the table - on release v0.5, 1,815 kept label pairs of 9,834, 18.46 per cent, about
twice cognitive impairment's 890 - so the objective took nearly a fifth of its labelled signal from one construct
while the macro average gives it one share of forty-two. The genes stay and the share is scaled.

The rule. For intellectual disability, the per-record loss weight of every one of its labelled **positive** pairs is
multiplied by

    w = (the median kept-positive count over the other constructs) / (its own kept-positive count)

computed on the table the run trains on, over the constructs admitted by `minimum_positives_to_score`, and written
into the run's provenance with the two counts it came from. On release v0.5 the median is 155 and the count 1,815, so
w is 0.0854 and the construct's share of the weighted objective falls from 18.46 per cent to 1.90 per cent.

Why a rule and not a number (item 54 (d)): item 12 registered a loss weight as a fixed 0.45, and item 12a records
that recomputing it on a later table gave 0.35. Both inputs here move with every rebuild, so a fixed multiplier
would go the same way; a rule recomputed per run states the intent the owner ruled on, parity with a median
construct, and stays true across rebuilds.

What this does not change (item 54 (c)): the likelihood's form, which stays positive_unlabelled with every pair
counted once at its code length; the per-record weights already registered, since w composes with the grade weights
and the Open Targets class weight of items 12 and 12a rather than replacing them; scoring, where the macro average,
`minimum_positives_to_score` and the floor rule are untouched and no scored row is reweighted; the perturbation set,
the leakage groups and decision 1.1's draw; and item 51's list of forty-two constructs.

Where it is applied: experiments/run_main_model.py, under --scale-intellectual-disability-loss, which is on by
default since the item is registered. intellectual_disability_loss_weight computes w from the rows the run fits and
_scaled_for_intellectual_disability multiplies the construct's labelled positives by it inside loss_pair_weights.
Item 54 (b)'s provenance: w and its two counts go into the run's positive-unlabelled summary as
`intellectual_disability_loss_weight`, computed on the same fitted rows the objective's weights are.
"""

from __future__ import annotations

import statistics
from dataclasses import dataclass

SCALED_CONSTRUCT = "intellectual_disability"


@dataclass(frozen=True)
class ConstructLossWeight:
    """The multiplier and the two counts it came from, which item 54 asks be written into the run's provenance."""

    weight: float
    median_kept_positive_count_over_the_other_constructs: float
    kept_positive_count_of_the_scaled_construct: int
    admitted_constructs: int

    def as_provenance(self) -> dict:
        return {
            "construct": SCALED_CONSTRUCT,
            "weight": self.weight,
            "median_kept_positive_count_over_the_other_constructs":
                self.median_kept_positive_count_over_the_other_constructs,
            "kept_positive_count_of_the_scaled_construct": self.kept_positive_count_of_the_scaled_construct,
            "admitted_constructs": self.admitted_constructs,
        }


def admitted_constructs(kept_positive_count_by_construct: dict[str, int],
                        minimum_positives_to_score: int) -> dict[str, int]:
    """The constructs the median is taken over: those with at least `minimum_positives_to_score` kept positives,
    which is the same admission rule scoring uses (research_strata_and_eras.scored_cells_from_experiment_data)."""
    return {construct: count for construct, count in kept_positive_count_by_construct.items()
            if count >= minimum_positives_to_score}


def construct_loss_weight(kept_positive_count_by_construct: dict[str, int], minimum_positives_to_score: int,
                          construct: str = SCALED_CONSTRUCT) -> ConstructLossWeight:
    """Item 54's w for `construct`, from the kept-positive count of every construct in the table the run trains on.

    The median is over the OTHER admitted constructs, so the construct being scaled does not pull its own target:
    including it would raise the median towards its own count and leave the share short of parity. A construct that
    the admission rule leaves out is in neither the median nor the comparison, since it is not scored either.
    """
    admitted = admitted_constructs(kept_positive_count_by_construct, minimum_positives_to_score)
    if construct not in admitted:
        raise ValueError(
            f"{construct} has fewer than {minimum_positives_to_score} kept positives in this table, so it is not "
            "scored and item 54's rule does not apply to it")
    others = [count for name, count in admitted.items() if name != construct]
    if not others:
        raise ValueError("no other construct is admitted, so there is no median construct to scale towards")
    median_over_the_others = float(statistics.median(others))
    own_count = admitted[construct]
    return ConstructLossWeight(
        weight=median_over_the_others / own_count,
        median_kept_positive_count_over_the_other_constructs=median_over_the_others,
        kept_positive_count_of_the_scaled_construct=own_count,
        admitted_constructs=len(admitted),
    )


def weighted_share_of_the_objective(kept_positive_count_by_construct: dict[str, int], weight: float,
                                    construct: str = SCALED_CONSTRUCT) -> float:
    """The scaled construct's share of the weighted labelled positives, which item 54 reports falling from 18.46 per
    cent to 1.90 per cent on release v0.5. Every other construct keeps weight 1 here, since w is the only multiplier
    this item adds; the grade and class weights it composes with are not modelled in this reading."""
    own = kept_positive_count_by_construct[construct] * weight
    others = sum(count for name, count in kept_positive_count_by_construct.items() if name != construct)
    return own / (own + others)
