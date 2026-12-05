"""Checks of mechanistic_pathway_learning/models/derived_relief.py, relief derived from an induces-trained model by
route (b) of decision 9.131, derived with no relief label trained (the owner's "3 b" of 5 December 2026, recorded in
decision 9.162): a compound relieves a construct when its predicted effect opposes the modules that induce the construct. Every case is computed by hand."""
from __future__ import annotations

import itertools
import math

import numpy as np
import pytest

from mechanistic_pathway_learning.models.derived_relief import (
    CONSTRUCT_WEIGHTINGS,
    OPPOSITIONS,
    construct_induction_weight,
    derived_relief,
    module_opposition,
)

LINKS = np.array([[0.9, 0.9, 0.0, 0.0],   # module 0 induces symptoms 0 and 1
                  [0.0, 0.0, 0.9, 0.9],   # module 1 induces symptoms 2 and 3
                  [0.0, 0.5, 0.5, 0.0]])  # module 2 induces symptoms 1 and 2, more weakly
LEAK = np.array([0.05, 0.05, 0.05, 0.05])
CONSTRUCTS = np.array([[True, True, False, False], [False, False, True, True]])
EVERY_READING = list(itertools.product(CONSTRUCT_WEIGHTINGS, OPPOSITIONS))


def joint_by_hand(links: list[float], leaks: list[float]) -> float:
    with_module = math.prod(1 - (1 - leak) * (1 - link) for link, leak in zip(links, leaks))
    return with_module - math.prod(leaks)


def test_the_mean_link_weight_is_the_mean_link_over_the_constructs_symptoms():
    weight = construct_induction_weight(LINKS, CONSTRUCTS, weighting="mean_link")
    assert weight == pytest.approx(np.array([[0.9, 0.0, 0.25], [0.0, 0.9, 0.25]]))


def test_the_joint_weight_is_the_rise_in_the_presentations_probability_over_the_leak_alone():
    weight = construct_induction_weight(LINKS, CONSTRUCTS, LEAK, "joint")
    assert weight[0, 0] == pytest.approx(joint_by_hand([0.9, 0.9], [0.05, 0.05]))
    assert weight[0, 2] == pytest.approx(joint_by_hand([0.0, 0.5], [0.05, 0.05]))
    assert weight[0, 1] == pytest.approx(0.0, abs=1e-15)  # no link to the construct: the leak alone, nothing added


def test_the_joint_weight_discounts_a_module_that_induces_only_part_of_the_construct():
    links = np.array([[0.9, 0.9, 0.9], [0.9, 0.9, 0.0]])
    construct = np.array([[True, True, True]])
    joint = construct_induction_weight(links, construct, np.full(3, 0.05), "joint")[0]
    mean = construct_induction_weight(links, construct, weighting="mean_link")[0]
    assert joint[1] / joint[0] < 0.1 < mean[1] / mean[0]


def test_the_joint_weight_holds_for_a_long_construct_and_a_leak_of_zero():
    links = np.full((1, 400), 0.99)
    weight = construct_induction_weight(links, np.ones((1, 400), dtype=bool), np.full(400, 0.01), "joint")
    assert weight[0, 0] == pytest.approx((1 - 0.99 * 0.01) ** 400, rel=1e-9)
    no_leak = construct_induction_weight(np.array([[1.0, 0.0]]), np.array([[True, True]]), np.zeros(2), "joint")
    assert no_leak[0, 0] == 0.0  # symptom 1 cannot occur with module 0 alone and no leak


def test_the_activation_fall_is_the_fall_from_half_activation_and_saturates():
    opposition = module_opposition(np.array([[0.0, -2.0, -1e6, 1e6]]), "activation_fall")[0]
    assert opposition == pytest.approx([0.0, 0.5 - 1 / (1 + math.exp(2.0)), 0.5, -0.5])
    assert module_opposition(np.array([[-2.0]]), "logit")[0, 0] == 2.0


@pytest.mark.parametrize("weighting, opposition", EVERY_READING)
def test_a_compound_that_opposes_a_constructs_inducing_module_relieves_that_construct_only(weighting, opposition):
    drive = np.array([[-2.0, 0.0, 0.0], [0.0, -2.0, 0.0]])  # compound 0 opposes module 0, compound 1 module 1
    relief = derived_relief(drive, LINKS, CONSTRUCTS, LEAK, weighting, opposition)
    assert relief[0, 0] > 0 and relief[1, 1] > 0
    assert relief[0, 1] == pytest.approx(0.0, abs=1e-12) and relief[1, 0] == pytest.approx(0.0, abs=1e-12)


@pytest.mark.parametrize("weighting, opposition", EVERY_READING)
def test_a_compound_that_raises_an_inducing_module_counts_against_relief(weighting, opposition):
    relief = derived_relief(np.array([[2.0, 0.0, 0.0]]), LINKS, CONSTRUCTS, LEAK, weighting, opposition)
    assert relief[0, 0] < 0 and relief[1, 0] == pytest.approx(0.0, abs=1e-12)


def test_relief_is_the_weighted_sum_of_the_oppositions_by_hand():
    drive = np.array([[-2.0, 0.0, 2.0]])  # opposes module 0, raises module 2, which induces construct 0 weakly
    weight = [joint_by_hand([0.9, 0.9], [0.05, 0.05]), 0.0, joint_by_hand([0.0, 0.5], [0.05, 0.05])]
    fall = [0.5 - 1 / (1 + math.exp(2.0)), 0.0, 0.5 - 1 / (1 + math.exp(-2.0))]
    relief = derived_relief(drive, LINKS, CONSTRUCTS, LEAK)  # the defaults: joint, activation_fall
    assert relief[0, 0] == pytest.approx(sum(w * o for w, o in zip(weight, fall)))
    assert derived_relief(drive, LINKS, CONSTRUCTS, weighting="mean_link", opposition="logit")[0, 0] == pytest.approx(0.9 * 2 - 0.25 * 2)


@pytest.mark.parametrize("weighting, opposition", EVERY_READING)
def test_a_compound_with_no_drive_has_no_relief(weighting, opposition):
    relief = derived_relief(np.zeros((1, 3)), LINKS, CONSTRUCTS, LEAK, weighting, opposition)
    assert np.all(relief == 0.0)


def test_a_module_with_no_induces_link_to_the_construct_does_not_enter_its_relief():
    relief = derived_relief(np.array([[0.0, -5.0, 0.0]]), LINKS, CONSTRUCTS, LEAK)
    assert relief[0, 0] == pytest.approx(0.0, abs=1e-15) and relief[1, 0] > 0.0


def test_shapes_links_leaks_and_readings_are_checked():
    with pytest.raises(ValueError):
        derived_relief(np.zeros((1, 2)), LINKS, CONSTRUCTS, LEAK)  # two modules' drive for three modules
    with pytest.raises(ValueError):
        construct_induction_weight(LINKS, np.zeros((1, 4), dtype=bool), LEAK)  # a construct with no symptom
    with pytest.raises(ValueError):
        construct_induction_weight(LINKS * 2.0, CONSTRUCTS, LEAK)  # links above 1
    with pytest.raises(ValueError):
        construct_induction_weight(LINKS, CONSTRUCTS[:, :3], LEAK)
    with pytest.raises(ValueError):
        construct_induction_weight(LINKS, CONSTRUCTS)  # joint without leaks
    with pytest.raises(ValueError):
        construct_induction_weight(LINKS, CONSTRUCTS, np.ones(4))  # a leak of 1
    with pytest.raises(ValueError):
        construct_induction_weight(LINKS, CONSTRUCTS, LEAK, "sum")
    with pytest.raises(ValueError):
        module_opposition(np.zeros((1, 3)), "probability")
