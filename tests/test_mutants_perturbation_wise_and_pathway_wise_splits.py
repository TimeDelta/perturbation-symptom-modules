"""Tests added on 28 November 2026 to kill mutants of mechanistic_pathway_learning/evaluation/perturbation_wise_and_pathway_wise_splits.py
that tests/test_splits_and_equifinality.py lets survive (hand-made mutation testing; the table of mutants, and which test
kills each, is in the working report of the session of 28 November 2026, which is outside the repository). Each test
checks what a function's docstring says; none changes what the splits do. Synthetic inputs only.
"""
from __future__ import annotations

from datetime import date

import pytest

from mechanistic_pathway_learning.evaluation.perturbation_wise_and_pathway_wise_splits import (
    CATCH_ALL_SUBSYSTEMS,
    assign_grouped_folds,
    perturbations_anchored_in_module,
    primary_subsystem_by_gene_node,
    read_curated_modules,
    subsystem_holdout_masks,
    time_split,
)


def fold_sizes(fold_by_perturbation: dict[str, int], num_folds: int) -> list[int]:
    return [sum(1 for fold in fold_by_perturbation.values() if fold == index) for index in range(num_folds)]


def groups_of_sizes(sizes: list[int]) -> tuple[list[str], list[str]]:
    perturbations, groups = [], []
    for group_index, size in enumerate(sizes):
        for member in range(size):
            perturbations.append(f"g{group_index}_p{member}")
            groups.append(f"g{group_index}")
    return perturbations, groups


def test_grouped_folds_refuse_unequal_lists_and_fewer_than_two_folds() -> None:
    with pytest.raises(ValueError, match="same length"):
        assign_grouped_folds(["a", "b"], ["g"], num_folds=2)
    with pytest.raises(ValueError, match="at least 2"):
        assign_grouped_folds(["a", "b"], ["g", "h"], num_folds=1)


def test_grouped_folds_place_the_largest_group_first_into_the_fold_holding_the_fewest_perturbations() -> None:
    """"Groups are assigned greedily, largest first with ties shuffled, to the fold that currently holds the fewest
    perturbations, which balances fold sizes": groups of 5, 3, 2, 2, 1 and 1 fill two folds of 7."""
    perturbations, groups = groups_of_sizes([1, 2, 5, 1, 3, 2])
    for seed in range(5):
        fold_by_perturbation = assign_grouped_folds(perturbations, groups, num_folds=2, random_seed=seed)
        assert fold_sizes(fold_by_perturbation, 2) == [7, 7]
        assert fold_by_perturbation["g2_p0"] == 0  # the largest group goes first, into the first of two empty folds
        for group in set(groups):
            assert len({fold_by_perturbation[p] for p, g in zip(perturbations, groups) if g == group}) == 1


def test_grouped_folds_shuffle_tied_groups_by_the_seed() -> None:
    """Ties are shuffled with random_seed: the same seed gives the same folds, and the seeds do not all give one."""
    perturbations, groups = groups_of_sizes([1] * 6)
    by_seed = [assign_grouped_folds(perturbations, groups, num_folds=3, random_seed=seed) for seed in range(6)]
    assert by_seed[0] == assign_grouped_folds(perturbations, groups, num_folds=3, random_seed=0)
    assert len({tuple(sorted(folds.items())) for folds in by_seed}) > 1


def test_groups_placed_in_fold_zero_stay_there_and_count_in_its_size() -> None:
    """groups_placed_in_fold_zero "are put in fold 0 before that balance starts, and every other group is then placed
    as above with them counted in fold 0's size"."""
    perturbations, groups = groups_of_sizes([4, 1, 1, 1, 1])
    fold_by_perturbation = assign_grouped_folds(perturbations, groups, num_folds=2, random_seed=0, groups_placed_in_fold_zero={"g0"})
    assert {fold_by_perturbation[f"g0_p{member}"] for member in range(4)} == {0}
    assert all(fold_by_perturbation[f"g{group}_p0"] == 1 for group in range(1, 5))  # fold 0 already holds four
    assert fold_sizes(fold_by_perturbation, 2) == [4, 4]


def test_time_split_trains_on_the_cutoff_day_and_refuses_unequal_lists() -> None:
    """"Observations dated on or before the cutoff train; later ones test"."""
    assert time_split(["a", "b"], [date(2015, 12, 31), date(2016, 1, 1)], date(2015, 12, 31)) == (["a"], ["b"])
    with pytest.raises(ValueError, match="same length"):
        time_split(["a", "b"], [date(2015, 1, 1)], date(2015, 12, 31))


def test_a_perturbation_is_anchored_in_a_module_when_any_of_its_seeds_is() -> None:
    """perturbations_anchored_in_module: "True for every perturbation that writes onto at least one node of the module"."""
    assert perturbations_anchored_in_module([[1, 7], [7, 8], [2]], {1, 2}) == [True, False, True]


def test_primary_subsystem_reads_catalysis_only_skips_unnamed_and_catch_all_subsystems_and_breaks_ties_alphabetically() -> None:
    """primary_subsystem_by_gene_node: "the subsystem most of its catalyzed reactions belong to (ties broken
    alphabetically)", a catch-all "only when it has nothing else"."""
    node_subsystem = ["", "", "", "Tryptophan metabolism", "Urea cycle", "Transport reactions", "Transport reactions", "", "Urea cycle"]
    catalyzed_by, other_relation = 0, 1
    # gene 0: one tryptophan and one urea cycle reaction (a tie), two transport reactions, one reaction with no
    # subsystem, and a non-catalysis edge to a second urea cycle reaction; gene 1: transport reactions only
    edges = [(0, 3, catalyzed_by), (0, 4, catalyzed_by), (0, 5, catalyzed_by), (0, 6, catalyzed_by), (0, 7, catalyzed_by), (0, 8, other_relation),
             (1, 5, catalyzed_by), (2, 7, catalyzed_by)]
    sources, targets, relations = zip(*edges)
    primary = primary_subsystem_by_gene_node(node_subsystem, sources, targets, relations, catalyzed_by)
    assert primary == {0: "Tryptophan metabolism", 1: "Transport reactions"}  # gene 2's only reaction has no subsystem


def test_subsystem_hold_outs_need_the_minimum_positives_and_never_hold_out_a_catch_all() -> None:
    """subsystem_holdout_masks keeps "subsystems with enough positives" (at least min_holdout_positives); a catch-all
    subsystem is not a pathway and is never a hold-out."""
    primary = {10: "Urea cycle", 11: "Transport reactions", 12: "Heme synthesis"}
    seeds = [[10], [11], [12], [10, 12]]
    positives = [3.0, 9.0, 1.0, 1.0]
    masks = subsystem_holdout_masks(seeds, primary, positives, min_holdout_positives=4)
    assert masks == {"Urea cycle": [True, False, False, True]}  # 3 + 1 positives reach 4; heme has 2; transport is a catch-all
    assert "Transport reactions" in CATCH_ALL_SUBSYSTEMS


def test_curated_modules_strip_the_gene_symbols(tmp_path) -> None:
    path = tmp_path / "modules.csv"
    path.write_text("module_id,genes\nheme, HMBS ; PPOX ;\ncopper,\n")
    assert read_curated_modules(path) == {"heme": ["HMBS", "PPOX"], "copper": []}
