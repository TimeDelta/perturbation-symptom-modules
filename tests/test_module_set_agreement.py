"""Agreement between two epochs' module sets (mechanistic_pathway_learning/evaluation/module_set_agreement.py)."""
from __future__ import annotations

import numpy as np
import pytest

from mechanistic_pathway_learning.evaluation.module_set_agreement import (
    best_match_agreement,
    jaccard,
    pair_agreement,
    together_pairs,
)


def test_identical_module_sets_agree_exactly():
    modules = [np.array([0, 1, 2]), np.array([4, 5])]
    assert pair_agreement(modules, modules, 8) == pytest.approx(1.0)
    assert best_match_agreement(modules, modules) == pytest.approx(1.0)


def test_a_one_node_module_contributes_no_pair():
    """9.158 (9) allows a module of one node; it has no pair, so it cannot move the pair index."""
    assert together_pairs([np.array([3])], 8) == set()
    with_singleton = [np.array([0, 1]), np.array([5])]
    without = [np.array([0, 1])]
    assert pair_agreement(with_singleton, without, 8) == pytest.approx(1.0)
    # the best-match measure DOES see it, which is the difference between the two the owner is choosing between
    assert best_match_agreement(with_singleton, without) < 1.0


def test_overlapping_modules_are_handled_where_a_partition_index_could_not():
    """The case the textbook index cannot take: a node in two modules at once (9.158 (9))."""
    overlapping = [np.array([0, 1, 2]), np.array([2, 3, 4])]   # node 2 is in both
    assert (0, 2) in together_pairs(overlapping, 6) and (2, 4) in together_pairs(overlapping, 6)
    assert (0, 4) not in together_pairs(overlapping, 6)        # together only through different modules
    assert pair_agreement(overlapping, overlapping, 6) == pytest.approx(1.0)


def test_the_pair_index_matches_the_textbook_adjusted_rand_on_partitions():
    """On partitions the index must be the adjusted Rand index, computed here from the contingency table by hand."""
    first = [np.array([0, 1, 2]), np.array([3, 4, 5])]
    second = [np.array([0, 1]), np.array([2, 3, 4, 5])]
    number_of_nodes = 6

    def binomial_two(count: int) -> float:
        return count * (count - 1) / 2.0

    # the textbook form: index = (sum_ij C(n_ij,2) - E) / (half the marginals - E), E = sum_i C(a_i,2) sum_j C(b_j,2) / C(n,2)
    contingency = np.array([[len(set(a.tolist()) & set(b.tolist())) for b in second] for a in first], dtype=float)
    sum_cells = sum(binomial_two(int(value)) for value in contingency.ravel())
    sum_rows = sum(binomial_two(int(value)) for value in contingency.sum(axis=1))
    sum_columns = sum(binomial_two(int(value)) for value in contingency.sum(axis=0))
    expected = sum_rows * sum_columns / binomial_two(number_of_nodes)
    textbook = (sum_cells - expected) / (0.5 * (sum_rows + sum_columns) - expected)

    assert pair_agreement(first, second, number_of_nodes) == pytest.approx(textbook, abs=1e-12)


def test_unrelated_sets_sit_near_zero_on_the_pair_index_and_well_above_it_on_best_match():
    """Why the null of (21) is needed for the best-match measure and less so for the pair index."""
    first = [np.array([0, 1, 2, 3])]
    second = [np.array([10, 11, 12, 13])]
    assert pair_agreement(first, second, 40) < 0.01
    assert best_match_agreement(first, second) == pytest.approx(0.0)
    # two large disjoint halves of a small graph still overlap a lot by chance on the unadjusted measure
    nearly_everything = [np.arange(0, 18)]
    other_half = [np.arange(2, 20)]
    assert best_match_agreement(nearly_everything, other_half) > 0.6
    assert pair_agreement(nearly_everything, other_half, 20) < best_match_agreement(nearly_everything, other_half)


def test_two_empty_sets_agree_and_one_empty_set_does_not():
    assert pair_agreement([], [], 10) == pytest.approx(1.0)
    assert best_match_agreement([], []) == pytest.approx(1.0)
    assert best_match_agreement([np.array([0, 1])], []) == pytest.approx(0.0)
    assert jaccard(set(), set()) == 1.0
