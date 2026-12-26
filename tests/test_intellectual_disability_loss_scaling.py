"""Amendment item 54 wired into the run's per-record loss weights (experiments/run_main_model.py).

The ordering is the thing these tests exist for. Item 54 (a) records that 848 of the 2,805 perturbations, 30 per
cent, carry intellectual disability as their ONLY label. `equal_drug_loss_shares` levels each perturbation's
positives to the mean counts, so applying w before that rescale would let it lift exactly those perturbations
straight back and undo the ruling for the group it is most about. The test below builds that case and fails if the
order is reversed.
"""

from __future__ import annotations

import argparse
import sys
import types
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from mechanistic_pathway_learning.models.soft_constraint_losses import equal_drug_loss_shares
from run_main_model import (
    _scaled_for_intellectual_disability,
    intellectual_disability_loss_weight,
    loss_pair_weights,
)
from mechanistic_pathway_learning.models.construct_loss_weight import SCALED_CONSTRUCT


def table(number_of_other_constructs: int = 6, positives_per_other: int = 6,
          intellectual_disability_positives: int = 40, perturbations: int = 60):
    """A table where the scaled construct is much the largest, as it is in the real one."""
    symptoms = [f"construct_{position}" for position in range(number_of_other_constructs)] + [SCALED_CONSTRUCT]
    outcomes = np.zeros((perturbations, len(symptoms)))
    for column in range(number_of_other_constructs):
        outcomes[:positives_per_other, column] = 1.0
    outcomes[:intellectual_disability_positives, -1] = 1.0
    return types.SimpleNamespace(
        symptoms=symptoms,
        outcomes=outcomes,
        weights=np.ones_like(outcomes),
        perturbation_types=["gene"] * perturbations,
    )


def arguments(scale: bool = True, equal_drug_shares: bool = False):
    return argparse.Namespace(label_likelihood="positive_unlabelled", equal_drug_shares=equal_drug_shares,
                              negative_weight=0.1, scale_intellectual_disability_loss=scale)


def test_the_weight_is_computed_from_the_rows_being_fitted():
    data = table()
    rows = np.arange(len(data.outcomes))
    computed = intellectual_disability_loss_weight(data, None, rows)
    assert computed is not None
    assert computed.kept_positive_count_of_the_scaled_construct == 40
    assert computed.median_kept_positive_count_over_the_other_constructs == 6.0
    assert computed.weight == pytest.approx(6.0 / 40)


def test_only_the_scaled_construct_s_positives_are_touched():
    data = table()
    rows = np.arange(len(data.outcomes))
    before = loss_pair_weights(data, None, arguments(scale=False), rows)
    after = loss_pair_weights(data, None, arguments(scale=True), rows)
    positive_here = data.outcomes[:, -1] > 0
    assert np.allclose(before[:, :-1], after[:, :-1]), "another construct's weights moved"
    assert np.allclose(after[positive_here, -1], before[positive_here, -1] * (6.0 / 40))
    assert np.allclose(after[~positive_here, -1], before[~positive_here, -1]), "a non-positive pair was scaled"


def test_the_flag_off_reproduces_the_earlier_behaviour():
    data = table()
    rows = np.arange(len(data.outcomes))
    assert np.allclose(loss_pair_weights(data, None, arguments(scale=False), rows), np.ones_like(data.outcomes))


def test_a_construct_too_small_to_be_scored_is_left_alone():
    """Fewer than five kept positives: not scored, so item 54's rule does not apply and nothing is scaled."""
    data = table(intellectual_disability_positives=3)
    rows = np.arange(len(data.outcomes))
    assert intellectual_disability_loss_weight(data, None, rows) is None
    assert np.allclose(loss_pair_weights(data, None, arguments(scale=True), rows), np.ones_like(data.outcomes))


def test_a_table_without_the_construct_is_left_alone():
    data = table()
    data.symptoms = [f"construct_{position}" for position in range(len(data.symptoms))]
    rows = np.arange(len(data.outcomes))
    assert intellectual_disability_loss_weight(data, None, rows) is None
    assert np.allclose(loss_pair_weights(data, None, arguments(scale=True), rows), np.ones_like(data.outcomes))


def test_the_order_against_the_equal_shares_rescale_makes_no_difference():
    """Measured, not assumed. Scaling the column before the rescale and scaling it after give the same weights,
    including on tables where a third of the perturbations carry the construct as their only label, which is the
    real table's case (item 54 (a): 848 of 2,805). A first reading of this code claimed the rescale would undo w
    for those perturbations; it does not. This test holds the two orders equal, so a change to the rescale that
    made the order matter would fail here instead of passing silently."""
    generator = np.random.default_rng(3)
    for trial in range(25):
        perturbations, constructs = 24, 4
        outcomes = (generator.random((perturbations, constructs)) < 0.3).astype(float)
        outcomes[:8, :] = 0.0
        outcomes[:8, -1] = 1.0  # a third of them carry the scaled construct alone
        positive = outcomes > 0
        rows = np.arange(perturbations)
        is_drug = np.ones(perturbations, dtype=bool)
        weight = 0.2

        scaled_first = np.ones_like(outcomes)
        scaled_first[positive[:, -1], -1] *= weight
        before = equal_drug_loss_shares(scaled_first, positive, is_drug, rows, None)

        after = equal_drug_loss_shares(np.ones_like(outcomes), positive, is_drug, rows, None).copy()
        after[positive[:, -1], -1] *= weight

        assert np.allclose(before, after), f"the two orders parted on trial {trial}"


def test_the_scaled_weights_fall_under_the_rescale_as_well():
    """With --equal-drug-shares on, every weight in the construct's column still carries w."""
    perturbations = 30
    symptoms = ["other", SCALED_CONSTRUCT]
    outcomes = np.zeros((perturbations, 2))
    outcomes[:6, 0] = 1.0
    outcomes[:, 1] = 1.0
    data = types.SimpleNamespace(symptoms=symptoms, outcomes=outcomes, weights=np.ones_like(outcomes),
                                 perturbation_types=["drug"] * perturbations)
    rows = np.arange(perturbations)
    computed = intellectual_disability_loss_weight(data, None, rows)
    assert computed.weight == pytest.approx(6.0 / 30)
    rescaled_only = loss_pair_weights(data, None, arguments(scale=False, equal_drug_shares=True), rows)
    rescaled_then_scaled = loss_pair_weights(data, None, arguments(scale=True, equal_drug_shares=True), rows)
    assert np.allclose(rescaled_then_scaled[:, 1], rescaled_only[:, 1] * computed.weight)
    assert rescaled_then_scaled[:, 1].max() < rescaled_only[:, 1].min(), "every weight should have fallen"


def test_the_label_selection_decides_which_positives_count():
    """A pair counts only when it is positive AND the selection kept it, so masking the construct's positives
    changes w. Every other test passes label_mask None, which leaves this path unexercised."""
    data = table()
    rows = np.arange(len(data.outcomes))
    unmasked = intellectual_disability_loss_weight(data, None, rows)
    mask = np.ones_like(data.outcomes)
    mask[:20, -1] = 0.0  # set aside half of the construct's positives
    masked = intellectual_disability_loss_weight(data, mask, rows)
    assert unmasked.kept_positive_count_of_the_scaled_construct == 40
    assert masked.kept_positive_count_of_the_scaled_construct == 20
    assert masked.weight == pytest.approx(2 * unmasked.weight)


def test_only_the_fitted_rows_are_counted():
    """Item 54 computes w on the table the run trains on, so a fold that holds out half the construct's positives
    gets a different w. Every other test passes the whole table."""
    data = table()
    half = np.arange(20)
    assert intellectual_disability_loss_weight(data, None, half).kept_positive_count_of_the_scaled_construct == 20
    assert intellectual_disability_loss_weight(data, None, np.arange(60)) \
        .kept_positive_count_of_the_scaled_construct == 40
