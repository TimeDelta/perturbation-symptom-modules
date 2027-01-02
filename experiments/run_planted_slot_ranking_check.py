"""Planted check of residual-ranked module slots (decision 9.213): when growth leaves more modules than the head has
slots, does ranking the grown modules by the labels' residual give the slots to the planted modules, and what does a
cap on the weight one labelled pair carries change once some labels are false reports?

Why it exists. 9.158 (9) rules that the number of modules is not fixed, while the head's per-module tensors have a
fixed first dimension (`--num-modules`, 8 by default), and no ruling says which grown modules take the slots (question
1 of `docs/drafts/growth_wiring_sheet_2026-12-27.md`, point 6). The owner proposed on 30 December 2026 "tying the
module growth to their ability to the improve the score on examples that were previously marked wrong like a boosting
algorithm", preferred the use that ranks the slots "while keeping the description length admission floor", and asked
whether "we can tune the hyper params like weight cap in the planted worlds". On 2 January 2027 they chose "Build the
one-pass arm now". This script is that arm. Nothing here is measured on a release or build of the project's graph or
on its labels: the worlds are World 2 of the planted growth check (decision 9.161 (b)), built by
`experiments/run_planted_growth_check.py`, and a result says what the ranking does in these worlds.

One pass. The modules are formed once, from fixed profiles (9.161 (e)), by the growth rule as ruled and as built in
`mechanistic_pathway_learning/models/module_growth.py`: seeds at the similarity maxima (9.158 (22)), the absolute
cosine with the flipped centroid (8), one connected node at a time (9), the floor of (10). Membership, the floor and
the seeds are never touched by a label. Only the choice of which distinct grown modules the head reads is.

What is planted on top of World 2. World 2 draws, for each perturbation and symptom, whether the link is real, from
the planted modules (its `labels`). This check treats those draws as the truth and plants the labelling process of
the registered positive-unlabelled likelihood (decision 9.90, `models/positive_unlabelled_likelihood.py`) over them:
a pair that is real is labelled with probability b + (1 - b) pi and a pair that is not real with probability b, b the
planted false-report rate and pi the planted labelling propensity, both uniform over pairs. One uniform draw per pair
and seed serves every (b, pi), so that raising b only adds labels and lowering pi only removes them. A labelled pair
that is not real is a false report; an unlabelled pair that is real is a missing label.

The head. `ModuleHead` of the planted growth check (a scale and a bias per module into a sigmoid, a noisy-OR with a
sigmoid link per module and symptom and a leak per symptom), fitted on the training rows by full-batch Adam on the
mean positive-unlabelled code length with the planted b and pi given to it, as the confirmatory run is given its
sourced b and its derived pi. Every arm's head is fitted this way, so the arms differ only in which modules fill the
slots.

The residual ranking. Slots are filled one at a time. With the head fitted on the slots filled so far, each pair has
a weight, the fall in its code length per unit of added noisy-OR hazard u = -log(1 - f), f the head's probability
that the link is real:

    labelled positive     w = (1 - b) pi (1 - f) / (b + (1 - b) pi f)
    unlabelled pair       w = -pi (1 - f) / (1 - pi f)

A labelled positive the head scores low has a large positive weight, which is the boosting reading of "previously
marked wrong"; an unlabelled pair has a small negative one. Each distinct grown module not yet in a slot is scored by
how far its value (the signed mean of its reached members, 9.158 (3) and (17)) co-varies with the weights over the
training rows: the absolute covariance with each symptom's weights, divided by the standard deviation of the module's
value, and summed over the symptoms. That is the quantity a candidate unit maximises in cascade-correlation ("the sum
over all output units o of the magnitude of the correlation (or, more precisely, the covariance) between V, the
candidate unit's value, and E_o, the residual output error", Fahlman and Lebiere 1990, as the session recalls it; the
paper was not read for this build and is not in `docs/references.bib`), with one change: a cascade-correlation
candidate is trained, so its scale is its own, while a grown module's value is fixed, so the covariance is divided by
the value's standard deviation to keep a module from winning by the size of its response. The absolute value is taken
because the head's scale per module may take either sign. The best-scoring module takes the next slot, the head is
fitted again from its deterministic start on the slots filled, and the weights are recomputed.

The weight cap. At b = 0 a labelled positive's weight is (1 - f) / f, which grows without bound as f falls, so a
label no module can explain carries more weight at every step: the exposure to label noise that a cap on the weight
is meant to bound. The arms differ only in the weight of a labelled positive:

- `uncapped`: (1 - f) / f, the likelihood's weight at b = 0 whatever was planted.
- `cap_<c>`: min((1 - f) / f, c), a tuned cap, for each c of --weight-caps.
- `sourced_generative`: the likelihood's own weight at the planted b, which is at most (1 - b) pi / b. No tuned
  number: the cap follows from the false-report rate.
- `sourced_contamination`: the same formula with b replaced by q, the share of a symptom's labelled training pairs
  that are false reports. Amendment item 47 registers b for a label-derived positive as 1 - P(excess) from the
  placebo-controlled comparisons that cover the pair, which is a statement about a labelled pair, as q is; the
  planted b is the chance that a pair that is not real is labelled. The two readings give different caps, so both
  are run.
- `sourced_generative_positives_only`: `sourced_generative` with the unlabelled pairs' weights set to zero, the
  literal reading of "examples that were previously marked wrong", an unlabelled pair not being known wrong.
- `sourced_generative_strongest_symptom`: `sourced_generative` with the largest covariance over the symptoms instead
  of their sum.

The comparators, each given the same pool of grown modules and the same number of slots:

- `random`: slots drawn at random from the pool, the measures averaged over --random-draws draws.
- `largest`: the modules with the most members. No label is read.
- `likelihood_gain`: one head fitted on every grown module, then the modules whose removal would lengthen the
  training labels' code length most, each gain computed exactly at the fitted parameters as
  `prune_by_description_length` of the growth check computes it. It reads the labels once, with every pair at weight
  one; it is the forward form of the pruning decision 9.161 (h) dropped.
- `best_match`: the grown module that best matches each planted module, which no fit could know; the most that any
  ranking of this pool could give.
- `every_grown_module`: no slot limit, the head reading the whole pool.
- `planted_modules`: the head reading the planted modules themselves.

Measures, per arm and world. How many of the planted modules have a slot holding a grown module that matches them
(Jaccard index at least MATCHED_JACCARD), beside how many have such a module anywhere in the pool; the mean over the
planted modules of the best Jaccard index among the slots; how many slots hold a module that matches some planted
module; the test AUROC of the arm's head against whether the link is real (not against the noisy labels), averaged
over the symptoms; and, for a residual arm, the share of the labelled positives' total weight that false reports
carry, averaged over the ranking steps. Interpreting the numbers for a decision is a research step (CLAUDE.md,
"Models") and is not done by this script.
"""

from __future__ import annotations

import argparse
import json
import multiprocessing
import re
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import numpy as np
import torch

from experiments.run_planted_growth_check import (
    MATCHED_JACCARD,
    PROBABILITY_FLOOR,
    ModuleHead,
    PlantSettings,
    SecondWorld,
    head_quantities,
    in_training_rms_units,
    module_signed_mean,
    second_world,
    symptom_aurocs,
)
from experiments.run_planted_module_readout_test import WorldSettings
from mechanistic_pathway_learning.models import module_growth
from mechanistic_pathway_learning.models.positive_unlabelled_likelihood import pair_code_lengths

LABELLING_STREAM = 31_000  # the uniform draw per pair that decides whether it is labelled, apart from the growth check's streams
RANDOM_SLOT_STREAM = 32_000  # the `random` comparator's draws
NUMBER_OF_SLOTS = 8  # the default of run_main_model.py --num-modules, and the number of planted modules in World 2
WEIGHT_CAPS = (1.0, 2.0, 4.0, 8.0, 16.0)
FALSE_REPORT_RATES = (0.0, 0.02, 0.05, 0.1)
LABELLING_PROPENSITIES = (1.0, 0.5)
COUPLED_WORLDS_FROM = 2.0  # kappa below this is World 2's control, in which the planted modules are coupled no more tightly than the rest
RESIDUAL_ARM_PREFIX_FOR_CAPS = "cap_"
COMPARATOR_ARMS = ("random", "largest", "likelihood_gain", "best_match", "every_grown_module", "planted_modules")
UNLIMITED_ARMS = ("every_grown_module", "planted_modules")  # these fill no slots, so the slot measures do not apply to them


# ---------------------------------------------------------------------------------------------------------------------
# The planted labelling process
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class PlantedLabels:
    """The labels a fit sees, beside the truth they were planted over. Every array is [perturbations, symptoms]."""

    labelled_positive: np.ndarray  # 1.0 where the pair is labelled
    link_is_real: np.ndarray  # 1.0 where World 2 drew the link as real
    false_report_rate: float  # b as planted
    labelling_propensity: float  # pi as planted

    @property
    def is_false_report(self) -> np.ndarray:
        return (self.labelled_positive == 1.0) & (self.link_is_real == 0.0)


def labelling_draws(seed: int, shape: tuple[int, int]) -> np.ndarray:
    """One uniform number per pair, fixed by the world's seed alone, so that every (b, pi) of a seed reads the same
    draws: a pair labelled at some b is labelled at every larger b, and one labelled at some pi at every larger pi."""
    return np.random.default_rng([seed, LABELLING_STREAM]).random(shape)


def plant_labels(link_is_real: np.ndarray, draws: np.ndarray, false_report_rate: float, labelling_propensity: float) -> PlantedLabels:
    """The registered likelihood's labelling process, planted: a real pair is labelled with probability
    b + (1 - b) pi and a pair that is not real with probability b."""
    if not 0.0 <= false_report_rate < 1.0 or not 0.0 < labelling_propensity <= 1.0:
        raise ValueError("the false-report rate is in [0, 1) and the labelling propensity in (0, 1]")
    probability_labelled = false_report_rate + (1.0 - false_report_rate) * labelling_propensity * link_is_real
    return PlantedLabels((draws < probability_labelled).astype(float), link_is_real.astype(float), false_report_rate,
                         labelling_propensity)


# ---------------------------------------------------------------------------------------------------------------------
# The head, fitted on the labels as planted
# ---------------------------------------------------------------------------------------------------------------------

def leak_start(labelled_share: torch.Tensor, false_report_rate: float, labelling_propensity: float) -> torch.Tensor:
    """The constant probability of a real link at which the planted labelling process gives each symptom's labelled
    share, b + (1 - b) pi f = share, kept inside (0, 1): where the head's leak starts."""
    return ((labelled_share - false_report_rate) / ((1.0 - false_report_rate) * labelling_propensity)).clamp(1e-3, 1.0 - 1e-3)


def fit_head_on_planted_labels(module_values: np.ndarray, labelled_positive: np.ndarray, false_report_rate: float,
                               labelling_propensity: float, epochs: int, learning_rate: float) -> ModuleHead:
    """Full-batch Adam on the mean positive-unlabelled code length of decision 9.90, b and pi given. The start is
    deterministic (links at the built head's start, the leak at leak_start), so no seed is needed. module_values may
    have no column, which fits the leaks alone."""
    head = ModuleHead(module_values.shape[1], labelled_positive.shape[1])
    values_tensor = torch.from_numpy(np.ascontiguousarray(module_values)).float()
    labelled_tensor = torch.from_numpy(np.ascontiguousarray(labelled_positive)).float()
    no_evidenced_negative = torch.zeros_like(labelled_tensor)
    propensity = torch.tensor(labelling_propensity)
    rate = torch.tensor(false_report_rate)
    full_power = torch.tensor(1.0)
    with torch.no_grad():
        start = leak_start(labelled_tensor.mean(dim=0), false_report_rate, labelling_propensity)
        head.leak_logit.copy_(torch.log(start) - torch.log1p(-start))
    optimiser = torch.optim.Adam(head.parameters(), lr=learning_rate)
    for _ in range(epochs):
        probability = head(values_tensor).clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
        loss = pair_code_lengths(probability, labelled_tensor, no_evidenced_negative, propensity, rate, full_power).mean()
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    return head


def head_probability(head: ModuleHead, module_values: np.ndarray) -> np.ndarray:
    """The head's probability that each link is real, in float64, clamped as its loss clamps it."""
    with torch.no_grad():
        probability = head(torch.from_numpy(np.ascontiguousarray(module_values)).float()).double().numpy()
    return np.clip(probability, PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)


def code_length(probability: np.ndarray, labelled_positive: np.ndarray, false_report_rate: float,
                labelling_propensity: float) -> np.ndarray:
    """The positive-unlabelled code length in nats, summed over the last two axes (the pairs)."""
    positive = np.log(false_report_rate + (1.0 - false_report_rate) * labelling_propensity * probability)
    unlabelled = np.log1p(-false_report_rate) + np.log1p(-labelling_propensity * probability)
    return -(labelled_positive * positive + (1.0 - labelled_positive) * unlabelled).sum(axis=(-2, -1))


# ---------------------------------------------------------------------------------------------------------------------
# The residual ranking
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class ResidualArm:
    """One way of weighting a labelled positive in the ranking (module docstring, "The weight cap")."""

    name: str
    weight_cap: float | None = None  # `cap_<c>`: min((1 - f) / f, c); None for the other arms
    false_report_reading: str = "none"  # "none" (b = 0), "generative" (the planted b) or "contamination" (the false share q)
    unlabelled_pairs_weigh: bool = True
    symptom_pooling: str = "sum"  # "sum" of the absolute covariances over the symptoms, or their "max"


def residual_arms(weight_caps: list[float]) -> list[ResidualArm]:
    return ([ResidualArm("uncapped")]
            + [ResidualArm(f"{RESIDUAL_ARM_PREFIX_FOR_CAPS}{cap:g}", weight_cap=cap) for cap in weight_caps]
            + [ResidualArm("sourced_generative", false_report_reading="generative"),
               ResidualArm("sourced_contamination", false_report_reading="contamination"),
               ResidualArm("sourced_generative_positives_only", false_report_reading="generative", unlabelled_pairs_weigh=False),
               ResidualArm("sourced_generative_strongest_symptom", false_report_reading="generative", symptom_pooling="max")])


def false_report_share_by_symptom(labels: PlantedLabels) -> np.ndarray:
    """[symptoms]: q, the share of each symptom's labelled pairs that are false reports (0 where none is labelled)."""
    labelled_count = labels.labelled_positive.sum(axis=0)
    return labels.is_false_report.sum(axis=0) / np.maximum(labelled_count, 1.0)


def positive_pair_weight(probability: np.ndarray, arm: ResidualArm, labels: PlantedLabels) -> np.ndarray:
    """[perturbations, symptoms]: the weight a labelled positive would carry at the head's probability f, under the
    arm. With rate r read for the false reports (0, the planted b, or q per symptom) it is
    (1 - r) pi (1 - f) / (r + (1 - r) pi f), which is (1 - f) / f at r = 0 and at most (1 - r) pi / r otherwise; a
    `cap_<c>` arm takes the r = 0 weight and clips it at c."""
    propensity = labels.labelling_propensity
    if arm.false_report_reading == "generative":
        rate = np.full(probability.shape[1], labels.false_report_rate)
    elif arm.false_report_reading == "contamination":
        rate = false_report_share_by_symptom(labels)
    elif arm.false_report_reading == "none":
        rate = np.zeros(probability.shape[1])
    else:
        raise ValueError(f"unknown reading of the false-report rate: {arm.false_report_reading}")
    weight = (1.0 - rate) * propensity * (1.0 - probability) / (rate + (1.0 - rate) * propensity * probability)
    return weight if arm.weight_cap is None else np.minimum(weight, arm.weight_cap)


def pair_weights(probability: np.ndarray, arm: ResidualArm, labels: PlantedLabels) -> np.ndarray:
    """[perturbations, symptoms]: every pair's weight in the ranking, the fall in its code length per unit of added
    noisy-OR hazard. A labelled positive takes positive_pair_weight; an unlabelled pair takes
    -pi (1 - f) / (1 - pi f), or zero where the arm lets only the labelled positives weigh."""
    propensity = labels.labelling_propensity
    unlabelled_weight = -propensity * (1.0 - probability) / (1.0 - propensity * probability) if arm.unlabelled_pairs_weigh else 0.0
    return np.where(labels.labelled_positive == 1.0, positive_pair_weight(probability, arm, labels), unlabelled_weight)


def candidate_scores(module_values: np.ndarray, weights: np.ndarray, symptom_pooling: str = "sum") -> np.ndarray:
    """[modules]: for each module, the absolute covariance over the rows of its value with each symptom's weights,
    divided by the standard deviation of its value, pooled over the symptoms by their sum or their largest. A module
    whose value does not vary scores zero. The score does not change when a module's value is multiplied by any
    nonzero number, so neither its sign nor the size of its response can win it a slot."""
    centred_values = module_values - module_values.mean(axis=0)
    centred_weights = weights - weights.mean(axis=0)
    covariance = centred_values.T @ centred_weights / module_values.shape[0]  # [modules, symptoms]
    deviation = centred_values.std(axis=0)
    per_symptom = np.abs(covariance) / np.where(deviation > 0, deviation, 1.0)[:, None]
    per_symptom[deviation == 0] = 0.0
    if symptom_pooling == "sum":
        return per_symptom.sum(axis=1)
    if symptom_pooling == "max":
        return per_symptom.max(axis=1)
    raise ValueError(f"unknown pooling over the symptoms: {symptom_pooling}")


def false_report_weight_share(probability: np.ndarray, arm: ResidualArm, labels: PlantedLabels) -> float:
    """The share of the labelled positives' total weight that the false reports carry, at the head's probability."""
    weight = positive_pair_weight(probability, arm, labels) * labels.labelled_positive
    total = float(weight.sum())
    return float(weight[labels.is_false_report].sum()) / total if total > 0 else 0.0


def fill_slots_by_residual(training_values: np.ndarray, labels: PlantedLabels, arm: ResidualArm, number_of_slots: int,
                           settings: PlantSettings) -> tuple[list[int], list[float]]:
    """The modules given a slot, in the order they took one, and the false reports' share of the labelled positives'
    weight at each ranking step. training_values is [training rows, pool], labels the training rows' labels. A tie
    in the score goes to the module earlier in the pool."""
    selected: list[int] = []
    false_report_shares: list[float] = []
    for _ in range(min(number_of_slots, training_values.shape[1])):
        head = fit_head_on_planted_labels(training_values[:, selected], labels.labelled_positive, labels.false_report_rate,
                                          labels.labelling_propensity, settings.head_epochs, settings.head_learning_rate)
        probability = head_probability(head, training_values[:, selected])
        scores = candidate_scores(training_values, pair_weights(probability, arm, labels), arm.symptom_pooling)
        scores[selected] = -np.inf
        selected.append(int(np.argmax(scores)))
        false_report_shares.append(false_report_weight_share(probability, arm, labels))
    return selected, false_report_shares


# ---------------------------------------------------------------------------------------------------------------------
# The comparators
# ---------------------------------------------------------------------------------------------------------------------

def largest_modules(member_sets: list[frozenset], number_of_slots: int) -> list[int]:
    """The modules with the most members, a tie going to the module earlier in the pool."""
    order = sorted(range(len(member_sets)), key=lambda index: (-len(member_sets[index]), index))
    return order[:number_of_slots]


def modules_by_likelihood_gain(training_values: np.ndarray, labels: PlantedLabels, number_of_slots: int,
                               settings: PlantSettings) -> list[int]:
    """One head fitted on every module of the pool; the modules whose removal would lengthen the training labels'
    code length most. A module's factor (1 - link a) is removed from the noisy-OR product, which is exact, and the
    code length recomputed at the same fitted parameters."""
    head = fit_head_on_planted_labels(training_values, labels.labelled_positive, labels.false_report_rate,
                                      labels.labelling_propensity, settings.head_epochs, settings.head_learning_rate)
    activation, links, leak = head_quantities(head, training_values)
    module_terms = np.log1p(-np.minimum(links[:, None, :] * activation.T[:, :, None], 1.0 - PROBABILITY_FLOOR))  # [pool, rows, symptoms]
    log_complement = np.log1p(-leak)[None, :] + module_terms.sum(axis=0)

    def length(log_complement_of_real_link: np.ndarray) -> np.ndarray:
        probability = np.clip(-np.expm1(log_complement_of_real_link), PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
        return code_length(probability, labels.labelled_positive, labels.false_report_rate, labels.labelling_propensity)

    gain = length(log_complement[None] - module_terms) - length(log_complement)  # [pool]: nats the module saves
    order = sorted(range(len(gain)), key=lambda index: (-gain[index], index))
    return order[:number_of_slots]


def jaccard_with_planted(member_sets: list[frozenset], planted_members: list[np.ndarray]) -> np.ndarray:
    """[planted, pool]: the Jaccard index of each planted module with each module of the pool."""
    planted_sets = [frozenset(int(node) for node in module) for module in planted_members]
    return np.asarray([[len(planted & grown) / len(planted | grown) for grown in member_sets] for planted in planted_sets])


def best_matching_modules(jaccard: np.ndarray, number_of_slots: int) -> list[int]:
    """For each planted module its best-matching module of the pool, then the best of the rest by their best Jaccard
    index, until the slots are full. It reads the planted modules, so no fit could choose it."""
    selected: list[int] = []
    for planted in np.argsort(-jaccard.max(axis=1), kind="stable"):
        best = int(np.argmax(jaccard[planted]))
        if best not in selected and len(selected) < number_of_slots:
            selected.append(best)
    for index in np.argsort(-jaccard.max(axis=0), kind="stable"):
        if len(selected) >= min(number_of_slots, jaccard.shape[1]):
            break
        if int(index) not in selected:
            selected.append(int(index))
    return selected


# ---------------------------------------------------------------------------------------------------------------------
# Measures
# ---------------------------------------------------------------------------------------------------------------------

def slot_measures(selected: list[int], jaccard: np.ndarray) -> dict:
    """What the slots hold, against the planted modules (module docstring, "Measures")."""
    in_slots = jaccard[:, selected] if selected else np.zeros((jaccard.shape[0], 0))
    best_in_slots = in_slots.max(axis=1) if in_slots.shape[1] else np.zeros(jaccard.shape[0])
    return {
        "planted_modules_given_a_slot": int((best_in_slots >= MATCHED_JACCARD).sum()),
        "mean_best_jaccard_in_slots": float(best_in_slots.mean()),
        "slots_matching_a_planted_module": int((in_slots.max(axis=0) >= MATCHED_JACCARD).sum()) if in_slots.shape[1] else 0,
    }


def held_out_auroc(all_row_values: np.ndarray, training_labels: PlantedLabels, world: SecondWorld, settings: PlantSettings) -> float | None:
    """The mean over the symptoms of the test AUROC, against whether the link is real, of a head fitted on the
    training rows' planted labels and reading these module values (put in training RMS units first)."""
    inputs = in_training_rms_units(all_row_values, world.num_training) if all_row_values.shape[1] else all_row_values
    training, test = slice(0, world.num_training), slice(world.num_training, None)
    head = fit_head_on_planted_labels(inputs[training], training_labels.labelled_positive, training_labels.false_report_rate,
                                      training_labels.labelling_propensity, settings.head_epochs, settings.head_learning_rate)
    aurocs = [value for value in symptom_aurocs(head_probability(head, inputs[test]), world.labels[test]) if value is not None]
    return float(np.mean(aurocs)) if aurocs else None


# ---------------------------------------------------------------------------------------------------------------------
# One world
# ---------------------------------------------------------------------------------------------------------------------

def distinct_grown_modules(world: SecondWorld) -> tuple[list[frozenset], list[np.ndarray], list[np.ndarray]]:
    """The pool: the modules the ruled growth leaves on the world's training profiles, each distinct member set once
    (the first module that has it, in seed order), with its members and the signs of 9.158 (8)."""
    growth = world.growth
    member_sets, members, signs = [], [], []
    for module in module_growth.grow_modules(growth.profiles, growth.neighbours, growth.candidates):
        member_set = frozenset(module.members)
        if member_set not in member_sets:
            member_sets.append(member_set)
            members.append(np.asarray(module.members, dtype=int))
            signs.append(np.asarray(module.signs, dtype=int))
    return member_sets, members, signs


def run_one_world(job: tuple) -> dict:
    """One World 2 seed, coupling and training size, under every planted (b, pi): the pool grown once, then every
    arm's slots, its measures and its test AUROC."""
    (seed, kappa, num_training, largest_training, world_settings, settings, false_report_rates, labelling_propensities,
     weight_caps, number_of_slots, random_draws) = job
    torch.set_num_threads(1)
    started = time.time()
    world = second_world(seed, kappa, num_training, largest_training, world_settings, settings)
    growth = world.growth
    member_sets, members, signs = distinct_grown_modules(world)
    pool_values = module_signed_mean(world.scaled_response, world.reached, members, signs)  # [training + test rows, pool]
    training_values = in_training_rms_units(pool_values, num_training)[:num_training]
    planted_values = module_signed_mean(world.scaled_response, world.reached, growth.planted_members, growth.planted_signs)
    jaccard = jaccard_with_planted(member_sets, growth.planted_members)
    draws = labelling_draws(seed, world.labels.shape)
    random_generator = np.random.default_rng([seed, RANDOM_SLOT_STREAM, int(round(1000 * kappa)), num_training])
    random_selections = [sorted(int(index) for index in random_generator.choice(len(member_sets), size=min(number_of_slots, len(member_sets)), replace=False))
                         for _ in range(random_draws)]
    conditions = []
    for labelling_propensity in labelling_propensities:
        for false_report_rate in false_report_rates:
            all_labels = plant_labels(world.labels, draws, false_report_rate, labelling_propensity)
            labels = PlantedLabels(all_labels.labelled_positive[:num_training], all_labels.link_is_real[:num_training],
                                   false_report_rate, labelling_propensity)
            arms = {}
            for arm in residual_arms(weight_caps):
                selected, shares = fill_slots_by_residual(training_values, labels, arm, number_of_slots, settings)
                arms[arm.name] = {"selected": selected, **slot_measures(selected, jaccard),
                                  "test_auroc": held_out_auroc(pool_values[:, selected], labels, world, settings),
                                  "false_report_weight_share": float(np.mean(shares)) if shares else None}
            fixed_selections = {"largest": largest_modules(member_sets, number_of_slots),
                                "likelihood_gain": modules_by_likelihood_gain(training_values, labels, number_of_slots, settings),
                                "best_match": best_matching_modules(jaccard, number_of_slots)}
            for name, selected in fixed_selections.items():
                arms[name] = {"selected": selected, **slot_measures(selected, jaccard),
                              "test_auroc": held_out_auroc(pool_values[:, selected], labels, world, settings)}
            random_measures = [{**slot_measures(selected, jaccard), "test_auroc": held_out_auroc(pool_values[:, selected], labels, world, settings)}
                               for selected in random_selections]
            arms["random"] = {key: float(np.mean([measures[key] for measures in random_measures])) for key in random_measures[0]}
            arms["every_grown_module"] = {"test_auroc": held_out_auroc(pool_values, labels, world, settings)}
            arms["planted_modules"] = {"test_auroc": held_out_auroc(planted_values, labels, world, settings)}
            labelled = labels.labelled_positive
            conditions.append({
                "false_report_rate": false_report_rate, "labelling_propensity": labelling_propensity,
                "labelled_share": float(labelled.mean()), "real_share": float(labels.link_is_real.mean()),
                "false_report_share_of_labelled": float(labels.is_false_report.sum() / max(labelled.sum(), 1.0)),
                "missing_share_of_real": float(((labelled == 0.0) & (labels.link_is_real == 1.0)).sum() / max(labels.link_is_real.sum(), 1.0)),
                "arms": arms})
    best_available = jaccard.max(axis=1) if jaccard.shape[1] else np.zeros(jaccard.shape[0])
    return {"seed": seed, "kappa": kappa, "num_training": num_training, "pool_size": len(member_sets),
            "number_of_slots": min(number_of_slots, len(member_sets)),
            "planted_modules": len(growth.planted_members),
            "planted_modules_matched_in_pool": int((best_available >= MATCHED_JACCARD).sum()),
            "mean_best_jaccard_in_pool": float(best_available.mean()),
            "conditions": conditions, "seconds": time.time() - started}


# ---------------------------------------------------------------------------------------------------------------------
# The page
# ---------------------------------------------------------------------------------------------------------------------

LEFT_OUT = [
    "Modules are formed once from fixed profiles (9.161 (e)). Re-forming them each epoch, the matching across epochs and whether a module that "
    "holds a slot keeps it are not run; the ranking here fills empty slots once.",
    "Growth is the ruled rule alone (similarity-maxima seeds, the centroid admission, the floor at n). The removal of shared components of "
    "9.161 (g) is not applied, row 9.161's caveat of 25 December 2026 having suspended reliance on it for profiles that come from propagation.",
    "Each World 2 symptom is driven by one planted module; worlds in which a symptom has several modules, or a module several symptoms, are not run.",
    "The false-report rate and the labelling propensity are uniform over pairs and are given to the head as planted. A rate that differs by "
    "pair, as amendment item 47's does, a propensity that differs by symptom, and a head given a wrong rate are not run.",
    "No evidenced negative is planted: every pair is a labelled positive or unlabelled.",
    "The head's links are sigmoid links, not the hard-concrete gates of 9.158 (16), it reads a module through the signed mean of its reached "
    "members, not the attention of (18), and no description-length price is charged for a module or a link.",
    "The profiles are formed from one column per perturbation, not 9.158 (5)'s weighted columns.",
    "The number of slots is one value; no world has more slots than planted modules or fewer.",
]

SESSION_CHOICES = [
    "The score of a candidate module is the covariance of its value with the pair weights, divided by the standard deviation of its value, "
    "in absolute value, summed over the symptoms (one arm takes the largest instead). No ruling fixes the score.",
    "The weight of a pair is the fall in its registered code length per unit of added noisy-OR hazard. A boosting weight could be defined "
    "otherwise, for instance on the probability or on a margin.",
    "After each slot is filled the head is fitted again from its deterministic start, not continued from the last fit.",
    "The planted false-report rates, the labelling propensities and the weight caps are the session's grids; none is sourced.",
    "A tie in any ranking goes to the module that growth produced first.",
    "The head is the planted growth check's, fitted for the same number of epochs at the same learning rate, on the positive-unlabelled "
    "code length instead of the binary cross-entropy.",
]


def mean_of(values: list) -> float | None:
    kept = [value for value in values if value is not None]
    return float(np.mean(kept)) if kept else None


def cell(value: float | None, digits: int = 2) -> str:
    return "n/a" if value is None else f"{value:.{digits}f}"


def conditions_of(runs: list[dict], labelling_propensity: float, false_report_rate: float) -> list[tuple[dict, dict]]:
    """(run, condition) for every run's condition at this (pi, b)."""
    return [(run, condition) for run in runs for condition in run["conditions"]
            if condition["labelling_propensity"] == labelling_propensity and condition["false_report_rate"] == false_report_rate]


def arm_names(runs: list[dict]) -> list[str]:
    return list(runs[0]["conditions"][0]["arms"]) if runs else []


def measure_table(runs: list[dict], labelling_propensity: float, false_report_rates: list[float], measure: str, digits: int,
                  skip: tuple[str, ...] = ()) -> list[str]:
    """One table: an arm per row, a planted false-report rate per column, each cell the measure's mean over the worlds."""
    lines = ["| arm | " + " | ".join(f"b = {rate:g}" for rate in false_report_rates) + " |",
             "|---|" + "---|" * len(false_report_rates)]
    for name in arm_names(runs):
        if name in skip:
            continue
        cells = [cell(mean_of([condition["arms"][name].get(measure) for _, condition in conditions_of(runs, labelling_propensity, rate)]), digits)
                 for rate in false_report_rates]
        if all(value == "n/a" for value in cells):
            continue
        lines.append(f"| `{name}` | " + " | ".join(cells) + " |")
    return lines


def label_table(runs: list[dict], labelling_propensities: list[float], false_report_rates: list[float]) -> list[str]:
    lines = ["| pi | b | labelled share of pairs | real share of pairs | false reports, share of the labelled | missing labels, share of the real |",
             "|---|---|---|---|---|---|"]
    for labelling_propensity in labelling_propensities:
        for rate in false_report_rates:
            conditions = [condition for _, condition in conditions_of(runs, labelling_propensity, rate)]
            lines.append(f"| {labelling_propensity:g} | {rate:g} | " + " | ".join(
                cell(mean_of([condition[key] for condition in conditions]), 3)
                for key in ("labelled_share", "real_share", "false_report_share_of_labelled", "missing_share_of_real")) + " |")
    return lines


def paired_table(runs: list[dict], labelling_propensity: float, false_report_rates: list[float], reference: str) -> list[str]:
    """Each residual arm against one comparator, world by world, on the planted modules given a slot: the mean
    difference and the worlds in which the arm gave more, the same and fewer."""
    lines = [f"| arm, against `{reference}` | " + " | ".join(f"b = {rate:g}" for rate in false_report_rates) + " |",
             "|---|" + "---|" * len(false_report_rates)]
    for name in arm_names(runs):
        if name in COMPARATOR_ARMS:
            continue
        cells = []
        for rate in false_report_rates:
            differences = [condition["arms"][name]["planted_modules_given_a_slot"] - condition["arms"][reference]["planted_modules_given_a_slot"]
                           for _, condition in conditions_of(runs, labelling_propensity, rate)]
            more, fewer = sum(value > 0 for value in differences), sum(value < 0 for value in differences)
            cells.append(f"{np.mean(differences):+.2f} ({more} / {len(differences) - more - fewer} / {fewer})" if differences else "n/a")
        lines.append(f"| `{name}` | " + " | ".join(cells) + " |")
    return lines


def render_group(title: str, runs: list[dict], arguments: argparse.Namespace) -> list[str]:
    if not runs:
        return []
    lines = [f"## {title}", "",
             f"{len(runs)} worlds. The pool holds {cell(mean_of([run['pool_size'] for run in runs]), 1)} distinct grown modules on average "
             f"(from {min(run['pool_size'] for run in runs)} to {max(run['pool_size'] for run in runs)}) for "
             f"{runs[0]['number_of_slots']} slots, and a grown module matching a planted one exists for "
             f"{cell(mean_of([run['planted_modules_matched_in_pool'] for run in runs]))} of the {runs[0]['planted_modules']} planted modules "
             f"on average (mean best Jaccard index in the pool {cell(mean_of([run['mean_best_jaccard_in_pool'] for run in runs]))}). "
             "That count is the most any ranking can give a slot to, and it does not depend on the labels.", "",
             "### The labels as planted", "", *label_table(runs, arguments.labelling_propensities, arguments.false_report_rates), ""]
    for labelling_propensity in arguments.labelling_propensities:
        lines += [f"### Labelling propensity pi = {labelling_propensity:g}", "",
                  "Planted modules given a slot (mean over the worlds):", "",
                  *measure_table(runs, labelling_propensity, arguments.false_report_rates, "planted_modules_given_a_slot", 2, UNLIMITED_ARMS), "",
                  "Mean over the planted modules of the best Jaccard index among the slots:", "",
                  *measure_table(runs, labelling_propensity, arguments.false_report_rates, "mean_best_jaccard_in_slots", 3, UNLIMITED_ARMS), "",
                  "Slots holding a module that matches some planted module:", "",
                  *measure_table(runs, labelling_propensity, arguments.false_report_rates, "slots_matching_a_planted_module", 2, UNLIMITED_ARMS), "",
                  "Test AUROC against whether the link is real (mean over the symptoms and the worlds):", "",
                  *measure_table(runs, labelling_propensity, arguments.false_report_rates, "test_auroc", 3), "",
                  "False reports' share of the labelled positives' weight in the ranking (mean over the steps and the worlds):", "",
                  *measure_table(runs, labelling_propensity, arguments.false_report_rates, "false_report_weight_share", 3), "",
                  "Planted modules given a slot, each residual arm against a comparator world by world: the mean difference, "
                  "then the worlds in which the arm gave more / the same / fewer.", "",
                  *paired_table(runs, labelling_propensity, arguments.false_report_rates, "largest"), "",
                  *paired_table(runs, labelling_propensity, arguments.false_report_rates, "likelihood_gain"), ""]
    return lines


def render(runs: list[dict], arguments: argparse.Namespace, stamp: str, commit: str, today: str, seconds: float) -> str:
    coupled = [run for run in runs if run["kappa"] >= COUPLED_WORLDS_FROM]
    control = [run for run in runs if run["kappa"] < COUPLED_WORLDS_FROM]
    lines = [f"<!-- {stamp} -->", "", "# Planted check of residual-ranked module slots (decision 9.213)", "", stamp, "",
             f"Every number on this page was measured by this run, on {today} at commit {commit}, on synthetic worlds built by the "
             "script (World 2 of the planted growth check, decision 9.161 (b), with a labelling process planted over it). Nothing here is "
             "measured on v5 or on any release of the project's graph or labels: a result says what ranking the grown modules for the "
             "head's slots does in these worlds, not what it does on the project's graph. What is planted, every arm and every measure "
             "are in the docstring of `experiments/run_planted_slot_ranking_check.py`. Interpreting these numbers for a decision is a "
             "research step for a Fable pass (CLAUDE.md, \"Models\") and is not done on this page.", "",
             "## Run", "",
             f"- World 2: coupling kappa {arguments.couplings}, training perturbations {arguments.training_sizes}, world seeds {arguments.seeds}; "
             f"{len(runs)} worlds, each under every planted false-report rate b {arguments.false_report_rates} and labelling propensity pi "
             f"{arguments.labelling_propensities}.",
             f"- {arguments.slots} slots; weight caps {arguments.weight_caps}; {arguments.random_draws} draws of the `random` comparator; "
             f"head epochs {arguments.head_epochs}; {arguments.num_nodes} nodes; {arguments.test_perturbations} test perturbations.",
             f"- {seconds:.0f} s with {arguments.workers} workers.",
             f"- Command: `PYTHONPATH=. python experiments/run_planted_slot_ranking_check.py {arguments.command_line}`", "",
             "What the run leaves out, so that no cap is silent:", ""]
    lines += [f"- {item}" for item in LEFT_OUT]
    lines += ["", "## Choices the session made", "", "No ruling fixes these; each is the session's, for the owner to review.", ""]
    lines += [f"- {item}" for item in SESSION_CHOICES]
    lines.append("")
    lines += render_group(f"Worlds whose planted modules are coupled more tightly inside than out (kappa at least {COUPLED_WORLDS_FROM:g})",
                          coupled, arguments)
    lines += render_group("The control worlds, with no extra coupling inside the planted modules", control, arguments)
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> None:
    from mechanistic_pathway_learning.documentation import provenance_stamp
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4, 5])
    parser.add_argument("--couplings", type=float, nargs="+", default=[1.0, 2.0, 4.0])
    parser.add_argument("--training-sizes", type=int, nargs="+", default=[300, 1000])
    parser.add_argument("--false-report-rates", type=float, nargs="+", default=list(FALSE_REPORT_RATES))
    parser.add_argument("--labelling-propensities", type=float, nargs="+", default=list(LABELLING_PROPENSITIES))
    parser.add_argument("--weight-caps", type=float, nargs="*", default=list(WEIGHT_CAPS))
    parser.add_argument("--slots", type=int, default=NUMBER_OF_SLOTS)
    parser.add_argument("--random-draws", type=int, default=5)
    parser.add_argument("--head-epochs", type=int, default=PlantSettings.head_epochs)
    parser.add_argument("--num-nodes", type=int, default=WorldSettings.num_nodes, help="smaller only for tests")
    parser.add_argument("--test-perturbations", type=int, default=WorldSettings.num_test_perturbations, help="smaller only for tests")
    parser.add_argument("--workers", type=int, default=4, help="worlds run in parallel, one thread each")
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/planted_slot_ranking_check.md"))
    parser.add_argument("--json-output", type=Path, default=Path("docs/generated/planted_slot_ranking_check.json"))
    arguments = parser.parse_args(argv)
    arguments.command_line = " ".join(sys.argv[1:] if argv is None else argv)
    # the stamp is read before the run, so that a log appended to while it runs does not mark the commit dirty
    stamp = provenance_stamp("experiments/run_planted_slot_ranking_check.py", ["synthetic worlds built by the script (no data file)"])
    commit = re.search(r"at commit ([0-9a-f]+(?:-dirty)?)", stamp).group(1)
    today = date.today().isoformat()
    world_settings = WorldSettings(num_nodes=arguments.num_nodes, num_test_perturbations=arguments.test_perturbations)
    settings = PlantSettings(head_epochs=arguments.head_epochs)
    largest = max(arguments.training_sizes)
    jobs = [(seed, kappa, num_training, largest, world_settings, settings, arguments.false_report_rates, arguments.labelling_propensities,
             arguments.weight_caps, arguments.slots, arguments.random_draws)
            for num_training in sorted(arguments.training_sizes, reverse=True)  # the longer jobs first
            for kappa in arguments.couplings for seed in arguments.seeds]
    started = time.time()
    runs = []

    def collect(run: dict) -> None:
        runs.append(run)
        print(json.dumps({key: run[key] for key in ("seed", "kappa", "num_training", "pool_size")}), f"{run['seconds']:.0f} s in the job,",
              f"{time.time() - started:.0f} s elapsed", flush=True)

    if arguments.workers > 1:
        with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool:
            for run in pool.imap_unordered(run_one_world, jobs):
                collect(run)
    else:
        for job in jobs:
            collect(run_one_world(job))
    seconds = time.time() - started
    runs.sort(key=lambda run: (run["kappa"], run["num_training"], run["seed"]))
    arguments.markdown_output.write_text(render(runs, arguments, stamp, commit, today, seconds))
    arguments.json_output.write_text(json.dumps({
        "stamp": stamp, "commit": commit, "date": today, "command": arguments.command_line, "seconds": seconds,
        "measured_on": "synthetic worlds only; nothing here is measured on v5",
        "world_settings": world_settings.__dict__, "plant_settings": settings.__dict__, "matched_jaccard": MATCHED_JACCARD,
        "number_of_slots": arguments.slots, "weight_caps": arguments.weight_caps, "left_out": LEFT_OUT, "choices": SESSION_CHOICES,
        "runs": runs}, indent=1) + "\n")


if __name__ == "__main__":
    main()
