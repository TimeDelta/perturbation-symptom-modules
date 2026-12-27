"""Agreement between two epochs' module sets, for decision 9.158 (21)'s stopping rule.

What is ruled and what is not. 9.158 (21) rules that the modules are settled when the agreement between consecutive
epochs exceeds that of a null formed by taking the random-connected-group control twice (the owner, 25 December
2026, 01:34Z: "Agreement, calibrated by a null"). The row records the 95th percentile of that null as the thread's
proposal and not as his ruling, so **the margin is open**. So is the measure: the row says "an adjusted Rand index",
and no adjusted Rand index existed anywhere in the repository when this module was written, on 27 December 2026.

Why the textbook index cannot simply be used. The adjusted Rand index is defined for partitions. 9.158 (9) rules
that modules may share nodes, that a module may be one node, and that their number is not fixed, so an epoch's
modules are an overlapping family of sets and not a partition. Two measures are therefore written out here, each
reducing to something known in the partition case, and **which one the stopping rule takes is the owner's to pick**:

- `pair_agreement`: the pair-counting index, adjusted for chance against the permutation null. For a node pair, the
  statistic is whether the pair is "together" - whether some module holds both. Over all C(N, 2) pairs this gives a
  2x2 table between the two epochs, and the index is (observed - expected) / (maximum - expected) on its agreeing
  diagonal, exactly the adjustment the Rand index takes. **On a partition this is the adjusted Rand index**, because
  "some module holds both" is then "the same block holds both"; the derivation is in the function and the test
  `test_the_pair_index_matches_the_textbook_adjusted_rand_on_partitions` checks that against hand-computed values.
  It discards how MANY modules a pair shares, which is the price of reducing to the known case.
- `best_match_agreement`: the mean over modules of the best Jaccard overlap with any module of the other epoch,
  symmetrised. This keeps each module's identity and is the measure the planted growth check already reports, but it
  is not chance-adjusted, so it does not sit at 0 for unrelated sets and needs the null to be read at all.

Neither is "the" answer. The pair index is adjusted and so comparable across epochs with different module counts;
the best-match index is interpretable per module but drifts with the module count. The null of (21) makes either
readable, which is why the ruling can afford to be about the margin.
"""
from __future__ import annotations

import itertools

import numpy as np


def together_pairs(module_members: list[np.ndarray] | list[set[int]], number_of_nodes: int) -> set[tuple[int, int]]:
    """The node pairs some module holds both of. A module of one node contributes none, as it has no pair."""
    pairs: set[tuple[int, int]] = set()
    for members in module_members:
        ordered = sorted(int(node) for node in members)
        pairs.update(itertools.combinations(ordered, 2))
    return pairs


def pair_agreement(first_modules: list, second_modules: list, number_of_nodes: int) -> float:
    """The chance-adjusted pair-counting agreement between two module sets.

    The derivation, so that nothing here rests on a citation. Write T1 for the pairs the first epoch puts together
    and T2 for the second's, out of P = C(N, 2) pairs in all. The Rand statistic is the share of pairs the two
    epochs treat alike, |T1 & T2| + |not-T1 & not-T2|, over P. Under the null that keeps |T1| and |T2| fixed and
    places them independently, a pair is together in both with probability |T1||T2|/P^2 and apart in both with
    probability (P - |T1|)(P - |T2|)/P^2, so the expected agreeing count is
    E = (|T1||T2| + (P - |T1|)(P - |T2|)) / P. The index rescales the observed agreement so that E maps to 0 and
    perfect agreement, P, maps to 1: (observed - E) / (P - E). That is the adjustment the adjusted Rand index makes,
    and on partitions "together" is "in the same block", so the two coincide.

    Returns 1.0 when the two sets agree on every pair, which includes two empty sets: nothing is grown either time,
    so nothing disagrees. Returns 0.0 when the observed agreement is exactly chance, and may be negative below it.
    """
    total_pairs = number_of_nodes * (number_of_nodes - 1) // 2
    if total_pairs == 0:
        return 1.0
    first_together = together_pairs(first_modules, number_of_nodes)
    second_together = together_pairs(second_modules, number_of_nodes)
    agreeing = len(first_together & second_together) + (total_pairs - len(first_together | second_together))
    expected = (len(first_together) * len(second_together)
                + (total_pairs - len(first_together)) * (total_pairs - len(second_together))) / total_pairs
    if total_pairs == expected:  # both epochs put every pair together, or neither puts any: chance is certainty
        return 1.0
    return float((agreeing - expected) / (total_pairs - expected))


def jaccard(first: set[int], second: set[int]) -> float:
    """|A & B| / |A | B|, and 1.0 for two empty sets."""
    if not first and not second:
        return 1.0
    return len(first & second) / len(first | second)


def best_match_agreement(first_modules: list, second_modules: list) -> float:
    """The mean best Jaccard overlap, symmetrised over the two directions.

    Not chance-adjusted: two unrelated sets of large modules on a small graph score well above 0, which is why
    (21)'s null is what makes it readable. Returns 1.0 when both sides are empty and 0.0 when exactly one is.
    """
    first_sets = [set(int(node) for node in members) for members in first_modules]
    second_sets = [set(int(node) for node in members) for members in second_modules]
    if not first_sets and not second_sets:
        return 1.0
    if not first_sets or not second_sets:
        return 0.0
    forward = np.mean([max(jaccard(a, b) for b in second_sets) for a in first_sets])
    backward = np.mean([max(jaccard(b, a) for a in first_sets) for b in second_sets])
    return float((forward + backward) / 2.0)
