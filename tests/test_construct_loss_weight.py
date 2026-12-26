"""Checks on mechanistic_pathway_learning/models/construct_loss_weight.py, amendment item 54.

The item states the figures it was registered on - median 155, count 1,815, w 0.0854, and the construct's share of
the weighted objective falling from 18.46 per cent to 1.90 per cent - so the tests reproduce those numbers rather
than inventing their own. A change to the rule that still returned a plausible multiplier would fail here.
"""

from __future__ import annotations

import pytest

from mechanistic_pathway_learning.models.construct_loss_weight import (
    SCALED_CONSTRUCT,
    admitted_constructs,
    construct_loss_weight,
    weighted_share_of_the_objective,
)


def table_with_the_registered_shape():
    """A table whose admitted constructs have a median of 155 over the others, and 1,815 for the scaled construct,
    which are the counts item 54 registers from release v0.5. Forty-two constructs, as item 51's list holds."""
    counts = [40, 55, 70, 85, 100, 110, 120, 130, 140, 145, 148, 150, 150, 151, 152, 153, 154, 154, 154,
              155, 155,
              156, 158, 160, 170, 180, 200, 220, 240, 260, 280, 300, 320, 340, 360, 420, 500, 620, 890, 950]
    others = {f"construct_{position:02d}": count for position, count in enumerate(counts)}
    return {**others, SCALED_CONSTRUCT: 1815}


def test_the_weight_reproduces_the_registered_figures():
    counts = table_with_the_registered_shape()
    assert len(counts) == 41  # forty other constructs plus the scaled one
    computed = construct_loss_weight(counts, minimum_positives_to_score=1)
    assert computed.median_kept_positive_count_over_the_other_constructs == 155.0
    assert computed.kept_positive_count_of_the_scaled_construct == 1815
    assert computed.weight == pytest.approx(0.0854, abs=5e-5)


def test_the_share_falls_as_item_54_registers_it():
    """The share depends on the whole table's size and not only on the median, so it is checked against the counts
    item 54 registers from release v0.5: 1,815 kept pairs for the construct out of 9,834 in the table."""
    registered = {SCALED_CONSTRUCT: 1815, "every_other_construct": 9834 - 1815}
    assert weighted_share_of_the_objective(registered, 1.0) == pytest.approx(0.1846, abs=5e-5), "18.46 per cent"
    assert weighted_share_of_the_objective(registered, 0.0854) == pytest.approx(0.0190, abs=5e-4), "1.90 per cent"


def test_the_median_excludes_the_construct_being_scaled():
    """Including it would raise the median towards its own count and leave the share short of parity."""
    counts = {"a": 10, "b": 20, "c": 30, SCALED_CONSTRUCT: 1000}
    computed = construct_loss_weight(counts, minimum_positives_to_score=1)
    assert computed.median_kept_positive_count_over_the_other_constructs == 20.0  # median of 10, 20, 30
    # had the scaled construct been in the median, it would be the median of 10, 20, 30, 1000 = 25
    assert computed.weight == pytest.approx(20.0 / 1000)


def test_a_construct_below_the_admission_rule_is_in_neither_the_median_nor_the_comparison():
    counts = {"tiny": 3, "a": 100, "b": 200, SCALED_CONSTRUCT: 900}
    assert admitted_constructs(counts, minimum_positives_to_score=50) == {"a": 100, "b": 200, SCALED_CONSTRUCT: 900}
    computed = construct_loss_weight(counts, minimum_positives_to_score=50)
    assert computed.median_kept_positive_count_over_the_other_constructs == 150.0  # median of 100 and 200
    assert computed.admitted_constructs == 3
    # with the tiny construct admitted the median would be 100, so the admission rule really does bind
    assert construct_loss_weight(counts, minimum_positives_to_score=1) \
        .median_kept_positive_count_over_the_other_constructs == 100.0


def test_a_construct_at_the_median_takes_a_weight_near_one():
    """The rule is parity with a median construct, so a construct that already is one is barely scaled."""
    counts = {"a": 100, "b": 150, "c": 200, SCALED_CONSTRUCT: 150}
    computed = construct_loss_weight(counts, minimum_positives_to_score=1)
    assert computed.weight == pytest.approx(1.0)


def test_the_weight_never_raises_a_small_construct_above_parity_by_accident():
    """A construct smaller than the median takes w above 1, which is what parity means; the item scales to a median
    construct rather than only down. Worth asserting, because a rule written as a cap would pass every test above."""
    counts = {"a": 100, "b": 200, "c": 300, SCALED_CONSTRUCT: 50}
    computed = construct_loss_weight(counts, minimum_positives_to_score=1)
    assert computed.weight == pytest.approx(200.0 / 50)
    assert computed.weight > 1.0


def test_the_provenance_carries_both_counts():
    counts = table_with_the_registered_shape()
    provenance = construct_loss_weight(counts, minimum_positives_to_score=1).as_provenance()
    assert provenance["construct"] == SCALED_CONSTRUCT
    assert provenance["kept_positive_count_of_the_scaled_construct"] == 1815
    assert provenance["median_kept_positive_count_over_the_other_constructs"] == 155.0
    assert set(provenance) == {"construct", "weight", "median_kept_positive_count_over_the_other_constructs",
                               "kept_positive_count_of_the_scaled_construct", "admitted_constructs"}


def test_the_rule_refuses_where_it_does_not_apply():
    with pytest.raises(ValueError):  # the construct is not scored in this table
        construct_loss_weight({"a": 100, SCALED_CONSTRUCT: 3}, minimum_positives_to_score=50)
    with pytest.raises(ValueError):  # no other admitted construct to scale towards
        construct_loss_weight({SCALED_CONSTRUCT: 900}, minimum_positives_to_score=1)
