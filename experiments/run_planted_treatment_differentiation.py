"""Planted check of treatment differentiation by derived relief: test 1 of the plan the owner approved on 5 December
2026, whether the method recovers classes that differ in treatment response. It validates the method, not the model.

Relief is derived by route (b) of decision 9.131, derived with no relief label trained, which the owner chose on 5
December 2026 ("3 b", recorded in decision 9.162): a compound relieves a symptom construct when its predicted effect opposes the modules that induce that
construct. The derivation is `derived_relief` of `mechanistic_pathway_learning/models/derived_relief.py` (its
docstring states it and its readings), read here over a head fitted to planted `induces` labels alone; no relief label
exists in these worlds and nothing is fitted to one. Nothing here is measured on the project's graph or labels: the
graph, the fields, the modules, the symptoms and the compounds are synthetic, so a result says what the method
recovers in these worlds, not what it recovers on v5. Interpreting the numbers is a research step (CLAUDE.md,
"Models") and is not done here.

The world (treatment_world). World 2 of `experiments/run_planted_growth_check.py` (`second_world`, decision 9.161 (b)),
built at one training size so that its rows are every row: the 600-node signed ring with shortcuts, eight planted
modules of ten members grown along edges (modules 0 and 1 share one node, as do 2 and 3), the edges inside a planted
module multiplied by the coupling kappa with the gain scaled to keep the uncoupled spectral radius, perturbations of
three signed sources whose field is the truncated linear response, the scaled response x = sign(h) log(1 + |h| / s), and
each module's member signs, the flip of 9.158 (8) on the true members' training profiles. A module's planted value z
is the mean over its reached members of sign_i x_i (0 when none is reached, 9.158 (3)), and its planted activation is
World 2's, sigmoid(alpha z + beta) with beta = logit(0.05) and alpha = -beta / q90(z) over every row
(world_two_activation; q90 is the module's half-way value, where the activation is 1/2).
Added here, on random streams of its own: the symptoms. Each module induces a distinct set of
TreatmentSettings.symptoms_per_module (3) of TreatmentSettings.num_symptoms (12) symptoms (symptom_placement; sets are
redrawn until no two are equal, so classes overlap in symptoms but no two coincide), each through a link of 0.9, with
a leak of 0.05 per symptom (build_world's link and leak); the labels are drawn from that noisy-OR. With one symptom per
module this is World 2's own planted probability (a test checks it).

Classes, constructs and relievers. Class k is the presentation of planted module k: its construct is the planted
symptom set of module k. A reliever of class k (one_module_relievers) is a compound with
TreatmentSettings.reliever_sources (3) sources on members of module k, each of the sign opposite the member's planted
sign, so that it lowers module k's planted value, all at one size, its dose (calibrated_dose): the size at which the
sources give module k minus its half-way value, so that in the planted model every reliever's drive on its own module
is beta, taking a half-active module to the off activation 0.05. A node shared by two planted modules is never a
source, so each reliever acts on one module's support. Its field is propagated as every perturbation's is
(compound_field), and relievers are never perturbations of the training rows. The dose is matched because with a
fixed size the planted drive on a reliever's own module ran from about -100 to -60,000 logits between modules
(docs/drafts/planted_treatment_differentiation_build.progress.md, step 4), a difference of potency the planted
classes were not meant to carry.
The negative control (every_module_relievers): the same number of relievers on the same fitted model, each with
reliever_sources opposing sources on every planted module, the members drawn afresh for each reliever and each
module's sources at the dose that alone gives that module minus its half-way value; so every reliever is built by
the same draw for every module, no reliever belongs to one class more than another, and no class-specific
differentiation exists. The planted drive is not equal across modules: each module's sources also spill onto the other
modules, so a reliever's summed drive on a module is not beta (on 5 December 2026, world seed 0 at kappa 1: 0.44 to
3.09 times beta with 600 nodes and 1000 training perturbations, 0.56 to 1.28 with 120 and 80); the control's null
rests on the relievers being exchangeable, not on that drive being equal.

The planted truth (planted_patient_relief), a check of the classes rather than of the method: class k's patient has
planted module k half active (logit 0) and every other module at rest (logit beta); a compound adds its planted drive
to every module's logit; its relief is the fall of the planted noisy-OR's probability of each of the construct's
symptoms, averaged over the construct. In the positive world this should rank every own reliever first, and in the
negative control no reliever ahead by class.

Arms, each a module set with its drive, its induces links and its leaks:
  `planted`: the planted model itself, as the ceiling of the method: true members and signs, the planted alpha, links
    0.9 on the planted placement, leaks 0.05. Drive Delta_k(c) = alpha_k z_k(c).
  `true_modules`: the head of the growth check (`ModuleHead`, `scored_head`: a scale and a bias per module on the
    module's signed mean in training-RMS units, a sigmoid, a noisy-OR with a sigmoid link per module and symptom
    started at logit -3 and a leak per symptom started at its base rate, full-batch Adam at 0.05 for 300 epochs),
    fitted to the training labels with the true members and signs.
  `grown`: the same head on the modules the growth rule of 9.158 (8) to (10) grows from the training profiles
    (growth check arm: seeds `local_peaks`, floor `n`, admission `centroid`, no pruning).
  A fitted head's drive is Delta_k(c) = scale_k v_k(c) / rms_k (head_drive): the logit change the compound's field
  makes, the bias cancelling because a module's value with no field is 0.

Readings of the derivation (READINGS): every pair of derived_relief's construct weighting (`joint`, `mean_link`) and
opposition (`activation_fall`, `logit`); PRIMARY_READING is the library's default, (`joint`, `activation_fall`).

Measured, for each arm, reading and reliever set: the relief matrix R[class, reliever]; for each class, the rank of
its own reliever among all relievers by R (1 = highest relief, ties averaged); the mean own-reliever rank, the number
of classes whose own reliever ranks first, and the normalised score (C - mean rank) / (C - 1), the mean share of other
relievers the own reliever outranks (1 perfect, 0.5 chance); and a permutation null over reliever-to-class
assignments: the mean own rank under every assignment of the relievers to the classes (exact, all C! of them, when
C! <= EXACT_PERMUTATION_LIMIT, else TreatmentSettings.pooled_permutations random ones), p the share of assignments
whose mean rank is at most the observed one, the observed assignment included (among the C! when exact; counted in,
(1 + count) / (1 + draws), when drawn). Pooled over the worlds of one coupling:
the mean of the worlds' mean ranks against TreatmentSettings.pooled_permutations draws of an independent assignment per
world, p = (1 + count) / (1 + draws). Beside it, each head's test AUROC per symptom against the planted probability's
(the induces fit itself), and the grown modules' count and recovery of the planted modules.

What it does not test is listed on the page under "What the run leaves out".

Writes docs/generated/planted_treatment_differentiation.md and .json. Run from the repository root:
  PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 4
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import multiprocessing
import re
import sys
import time
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path

import numpy as np
import torch
from scipy.special import expit

from experiments.run_planted_growth_check import (
    SMALLEST_HALF_WAY,
    ModuleHead,
    PlantSettings,
    SecondWorld,
    coupled_adjacency,
    grow_every_arm,
    growth_measures,
    in_training_rms_units,
    module_signed_mean,
    scored_head,
    second_world,
    symptom_aurocs,
)
from experiments.run_planted_head_checks import formatted, mean_and_spread
from experiments.run_planted_module_readout_test import REACHED_THRESHOLD, WorldSettings, truncated_linear_response
from mechanistic_pathway_learning.models.derived_relief import CONSTRUCT_WEIGHTINGS, OPPOSITIONS, derived_relief

ARMS = ("planted", "true_modules", "grown")
PLANTED_TRUTH = "planted_patient"  # the planted truth's row on the page and its key in the JSON
RELIEVER_SETS = ("one_module_each", "every_module_equally")
READINGS = tuple(itertools.product(CONSTRUCT_WEIGHTINGS, OPPOSITIONS))
PRIMARY_READING = ("joint", "activation_fall")  # derived_relief's defaults
GROWTH_ARM = ("local_peaks", "n", "centroid")  # the growth check's seed, floor and admission arm used for `grown`
EXACT_PERMUTATION_LIMIT = 50_000  # 8! = 40,320 assignments are enumerated; more than this are drawn
# separate random streams for what this script adds, so second_world's own draws are untouched
SYMPTOM_STREAM, SYMPTOM_LABEL_STREAM, RELIEVER_STREAM, NEGATIVE_RELIEVER_STREAM, PERMUTATION_STREAM = (
    41_000, 42_000, 43_000, 44_000, 45_000)


def reading_key(reading: tuple[str, str]) -> str:
    return f"{reading[0]}/{reading[1]}"


@dataclass(frozen=True)
class TreatmentSettings:
    num_symptoms: int = 12
    symptoms_per_module: int = 3
    reliever_sources: int = 3
    pooled_permutations: int = 20_000


# ---------------------------------------------------------------------------------------------------------------------
# The world
# ---------------------------------------------------------------------------------------------------------------------

@dataclass
class TreatmentWorld:
    seed: int
    base: SecondWorld  # World 2 at one training size; its labels and planted_probability are this script's symptoms'
    kappa: float
    placement: np.ndarray  # [K, S] bool: module k induces symptom s
    planted_scale: np.ndarray  # [K]: alpha
    planted_bias: float  # beta
    planted_half_way: np.ndarray  # [K]: q90 of z (at least SMALLEST_HALF_WAY), where the planted activation is 1/2
    coupled: np.ndarray  # the coupled signed adjacency the fields propagate on
    propagation: WorldSettings  # world settings with the gain the fields propagate at
    world_two_probability: np.ndarray  # [P, K]: second_world's own one-symptom-per-module planted probability


def world_two_activation(planted_value: np.ndarray, settings: PlantSettings) -> tuple[np.ndarray, float, np.ndarray]:
    """World 2's planted activation parameters (second_world's lines): beta = logit(planted_off_activation), so a module
    whose members do not move is off, and alpha = -beta / q90(z) over every row, so the activation is 1/2 there.
    Returns alpha [K], beta and the half-way value q90 [K] (at least SMALLEST_HALF_WAY)."""
    bias = math.log(settings.planted_off_activation / (1.0 - settings.planted_off_activation))
    half_way = np.maximum(np.quantile(planted_value, settings.planted_half_quantile, axis=0), SMALLEST_HALF_WAY)
    return -bias / half_way, bias, half_way


def symptom_placement(num_modules: int, settings: TreatmentSettings, generator: np.random.Generator) -> np.ndarray:
    """[K, S] bool: each module induces settings.symptoms_per_module symptoms drawn without replacement, the whole
    placement redrawn until no two modules induce the same set."""
    if math.comb(settings.num_symptoms, settings.symptoms_per_module) < num_modules:
        raise ValueError("too few distinct symptom sets for the modules")
    for _ in range(10_000):
        placement = np.zeros((num_modules, settings.num_symptoms), dtype=bool)
        for k in range(num_modules):
            placement[k, generator.choice(settings.num_symptoms, size=settings.symptoms_per_module, replace=False)] = True
        if len({tuple(row) for row in placement}) == num_modules:
            return placement
    raise RuntimeError("could not draw distinct symptom sets")


def noisy_or(activation: np.ndarray, links: np.ndarray, leak: float) -> np.ndarray:
    """[P, S] = 1 - (1 - leak) prod_k (1 - links[k, s] activation[p, k])."""
    return 1.0 - (1.0 - leak) * np.prod(1.0 - links[None] * activation[:, :, None], axis=1)


def treatment_world(seed: int, kappa: float, num_training: int, world_settings: WorldSettings, plant_settings: PlantSettings,
                    settings: TreatmentSettings) -> TreatmentWorld:
    base = second_world(seed, kappa, num_training, num_training, world_settings, plant_settings)
    growth = base.growth
    planted_value = module_signed_mean(base.scaled_response, base.reached, growth.planted_members, growth.planted_signs)
    alpha, beta, half_way = world_two_activation(planted_value, plant_settings)
    activation = expit(alpha * planted_value + beta)
    placement = symptom_placement(len(growth.planted_members), settings, np.random.default_rng([seed, SYMPTOM_STREAM]))
    probability = noisy_or(activation, world_settings.planted_link * placement, world_settings.planted_leak)
    labels = (np.random.default_rng([seed, SYMPTOM_LABEL_STREAM]).random(probability.shape) < probability).astype(float)
    coupled = coupled_adjacency(base.adjacency, growth.planted_members, kappa)
    propagation = replace(world_settings, propagation_gain=world_settings.propagation_gain * base.description["gain_factor"])
    return TreatmentWorld(seed, replace(base, labels=labels, planted_probability=probability), kappa, placement, alpha, beta,
                          half_way, coupled, propagation, base.planted_probability)


def compound_field(world: TreatmentWorld, sources: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The field h [D, N] of compounds with signed sources [D, N], propagated as the world's perturbations are, and
    its scaled response x and reach (|h| > REACHED_THRESHOLD)."""
    field = truncated_linear_response(world.coupled, sources, world.propagation)
    reached = np.abs(field) > REACHED_THRESHOLD
    scaled = np.sign(field) * np.log1p(np.abs(field) / world.propagation.response_scale)
    return field, scaled, reached


# ---------------------------------------------------------------------------------------------------------------------
# The relievers
# ---------------------------------------------------------------------------------------------------------------------

def unshared_members(world: TreatmentWorld) -> list[tuple[np.ndarray, np.ndarray]]:
    """For each planted module, its members that are in no other planted module, and their planted signs."""
    members = world.base.growth.planted_members
    counts = np.bincount(np.concatenate(members), minlength=world.base.scaled_response.shape[1])
    result = []
    for module, signs in zip(members, world.base.growth.planted_signs):
        keep = counts[module] == 1
        result.append((np.asarray(module)[keep], np.asarray(signs)[keep]))
    return result


def opposing_pattern(members: np.ndarray, signs: np.ndarray, count: int, generator: np.random.Generator,
                     num_nodes: int) -> np.ndarray:
    """[N]: `count` unit sources on members drawn without replacement, each of the sign opposite the member's."""
    chosen = generator.choice(len(members), size=count, replace=False)
    pattern = np.zeros(num_nodes)
    pattern[members[chosen]] = -signs[chosen]
    return pattern


def planted_value_of(world: TreatmentWorld, module: int, sources: np.ndarray) -> np.ndarray:
    """[D]: the planted value z of one planted module under compounds with sources [D, N]."""
    _, scaled, reached = compound_field(world, sources)
    growth = world.base.growth
    return module_signed_mean(scaled, reached, [growth.planted_members[module]], [growth.planted_signs[module]])[:, 0]


def calibrated_dose(world: TreatmentWorld, module: int, pattern: np.ndarray, smallest: float = 1e-12,
                    largest: float = 1e6, steps: int = 80) -> float:
    """The size t at which sources t * pattern give planted module `module` the value -q90 (minus its half-way value),
    by bisection on log t. The field is linear in t, and the value falls from 0 as t grows (an opposing pattern);
    a pattern whose value at `largest` has not fallen that far is refused."""
    target = -world.planted_half_way[module]
    if planted_value_of(world, module, largest * pattern[None])[0] > target:
        raise RuntimeError(f"the pattern cannot take module {module} to minus its half-way value")
    low, high = math.log(smallest), math.log(largest)
    for _ in range(steps):
        middle = 0.5 * (low + high)
        low, high = (middle, high) if planted_value_of(world, module, math.exp(middle) * pattern[None])[0] > target else (low, middle)
    return math.exp(high)


def one_module_relievers(world: TreatmentWorld, settings: TreatmentSettings) -> np.ndarray:
    """[K, N]: reliever k has settings.reliever_sources opposing sources on unshared members of planted module k, at
    the dose (calibrated_dose) that gives module k minus its planted half-way value: in the planted model its drive on
    module k is beta, so it takes a half-active module k to the off activation."""
    generator = np.random.default_rng([world.seed, RELIEVER_STREAM])
    num_nodes = world.base.scaled_response.shape[1]
    relievers = []
    for k, (members, signs) in enumerate(unshared_members(world)):
        pattern = opposing_pattern(members, signs, settings.reliever_sources, generator, num_nodes)
        relievers.append(calibrated_dose(world, k, pattern) * pattern)
    return np.stack(relievers)


def every_module_relievers(world: TreatmentWorld, settings: TreatmentSettings) -> np.ndarray:
    """[K, N], the negative control: every reliever has, on every planted module, settings.reliever_sources opposing
    sources on unshared members drawn afresh for each reliever, each module's sources at the dose that alone gives that
    module minus its planted half-way value; so every reliever opposes every module by the same construction (its
    summed planted drive on a module is not equal across modules, since each module's sources spill onto the others;
    module docstring)."""
    generator = np.random.default_rng([world.seed, NEGATIVE_RELIEVER_STREAM])
    num_nodes = world.base.scaled_response.shape[1]
    per_module = unshared_members(world)
    relievers = []
    for _ in per_module:
        reliever = np.zeros(num_nodes)
        for k, (members, signs) in enumerate(per_module):
            pattern = opposing_pattern(members, signs, settings.reliever_sources, generator, num_nodes)
            reliever += calibrated_dose(world, k, pattern) * pattern
        relievers.append(reliever)
    return np.stack(relievers)


# ---------------------------------------------------------------------------------------------------------------------
# Drives, the planted truth and the differentiation measures
# ---------------------------------------------------------------------------------------------------------------------

def planted_drive(world: TreatmentWorld, scaled: np.ndarray, reached: np.ndarray) -> np.ndarray:
    """[D, K]: the planted model's drive, alpha_k z_k, of compounds with scaled responses and reach [D, N]."""
    growth = world.base.growth
    return world.planted_scale[None, :] * module_signed_mean(scaled, reached, growth.planted_members, growth.planted_signs)


def planted_patient_relief(world: TreatmentWorld, drive: np.ndarray, links: np.ndarray, leak: float) -> np.ndarray:
    """[C, D], the planted truth: class k's patient has planted module k at logit 0 and every other at rest (beta); a
    compound adds its planted drive [D, K] to every module's logit; relief is the fall of the planted noisy-OR's
    probability of each of the construct's symptoms (the planted links [K, S] and leak), averaged over the construct."""
    num_modules = len(world.planted_scale)
    relief = np.zeros((num_modules, drive.shape[0]))
    for k in range(num_modules):
        patient_logit = np.full(num_modules, world.planted_bias)
        patient_logit[k] = 0.0
        before = noisy_or(expit(patient_logit)[None, :], links, leak)  # [1, S]
        after = noisy_or(expit(patient_logit[None, :] + drive), links, leak)  # [D, S]
        relief[k] = (before - after)[:, world.placement[k]].mean(axis=1)
    return relief


def head_drive(head: ModuleHead, training_values: np.ndarray, compound_values: np.ndarray) -> np.ndarray:
    """[D, K]: the change each compound's field makes to each module's activation logit in the fitted head, scale_k
    v_k / rms_k. The head reads a module's value in training-RMS units (in_training_rms_units, the RMS over
    training_values' rows), and its logit is scale v + bias; a module's value with no field is 0, so the bias cancels."""
    num_training = training_values.shape[0]
    inputs = in_training_rms_units(np.vstack([training_values, compound_values]), num_training)[num_training:]
    return inputs * head.activation_scale.detach().double().numpy()[None, :]


def rank_matrix(relief: np.ndarray) -> np.ndarray:
    """[C, D]: for each class (row of relief [C, D]), each reliever's rank by relief, 1 the highest, ties averaged."""
    greater = (relief[:, None, :] > relief[:, :, None]).sum(axis=2)  # [C, D]: relievers with more relief than this one
    tied = (relief[:, None, :] == relief[:, :, None]).sum(axis=2) - 1
    return 1.0 + greater + 0.5 * tied


def assignment_null(ranks: np.ndarray, generator: np.random.Generator, draws: int) -> np.ndarray:
    """The mean own rank, mean over k of ranks[k, sigma(k)], under every assignment sigma of relievers to classes when
    C! <= EXACT_PERMUTATION_LIMIT (the identity included), else under `draws` random assignments."""
    num_classes = ranks.shape[0]
    if math.factorial(num_classes) <= EXACT_PERMUTATION_LIMIT:
        assignments = np.asarray(list(itertools.permutations(range(num_classes))))
    else:
        assignments = np.argsort(generator.random((draws, num_classes)), axis=1)
    return ranks[np.arange(num_classes)[None, :], assignments].mean(axis=1)


def differentiation(relief: np.ndarray, generator: np.random.Generator, draws: int) -> dict:
    """The measures of one relief matrix [C, C], reliever k being class k's own."""
    if relief.ndim != 2 or relief.shape[0] != relief.shape[1]:
        raise ValueError("one reliever per class")
    ranks = rank_matrix(relief)
    own = np.diag(ranks)
    num_classes = len(own)
    null = assignment_null(ranks, generator, draws)
    mean_rank = float(own.mean())
    at_most = int((null <= mean_rank + 1e-12).sum())
    exact = math.factorial(num_classes) <= EXACT_PERMUTATION_LIMIT
    # The exact null holds the observed assignment among its C! assignments; drawn assignments need not, so it is
    # counted in, as pooled_differentiation counts it (until 5 December 2026 a drawn null could give p = 0).
    p_assignment = at_most / len(null) if exact else (1 + at_most) / (1 + len(null))
    return {"own_rank": own.tolist(), "mean_rank": mean_rank, "ranked_first": int((own == 1.0).sum()),
            "normalised": (num_classes - mean_rank) / (num_classes - 1),
            "p_assignment": float(p_assignment),
            "assignments": "exact" if exact else f"{draws} drawn",
            "relief": relief.tolist()}


def pooled_differentiation(rank_matrices: list[np.ndarray], generator: np.random.Generator, draws: int) -> dict:
    """The mean over worlds of each world's mean own rank, against `draws` draws of an independent random assignment per
    world; p = (1 + count at most the observed) / (1 + draws)."""
    observed = float(np.mean([np.diag(ranks).mean() for ranks in rank_matrices]))
    null = np.zeros(draws)
    for ranks in rank_matrices:
        num_classes = ranks.shape[0]
        assignments = np.argsort(generator.random((draws, num_classes)), axis=1)
        null += ranks[np.arange(num_classes)[None, :], assignments].mean(axis=1)
    null /= len(rank_matrices)
    count = int((null <= observed + 1e-12).sum())
    num_classes = rank_matrices[0].shape[0]
    return {"mean_rank": observed, "normalised": (num_classes - observed) / (num_classes - 1),
            "p_assignment": (1 + count) / (1 + draws), "draws": draws, "worlds": len(rank_matrices)}


# ---------------------------------------------------------------------------------------------------------------------
# One world
# ---------------------------------------------------------------------------------------------------------------------

def run_world(job: tuple) -> dict:
    """One world: the planted truth, and the three arms under every reading, each on both reliever sets."""
    seed, kappa, num_training, world_settings, plant_settings, settings = job
    started = time.time()
    world = treatment_world(seed, kappa, num_training, world_settings, plant_settings, settings)
    base, growth = world.base, world.base.growth
    constructs = world.placement  # class k's construct is module k's planted symptom set
    num_symptoms = constructs.shape[1]
    sources = {"one_module_each": one_module_relievers(world, settings),
               "every_module_equally": every_module_relievers(world, settings)}
    compounds = {name: compound_field(world, rows)[1:] for name, rows in sources.items()}  # (scaled, reached)
    permutation_generator = np.random.default_rng([seed, PERMUTATION_STREAM])
    draws = settings.pooled_permutations

    planted = {name: planted_drive(world, scaled, reached) for name, (scaled, reached) in compounds.items()}
    planted_links = world_settings.planted_link * constructs.astype(float)
    truth = {name: differentiation(planted_patient_relief(world, drive, planted_links, world_settings.planted_leak),
                                   permutation_generator, draws)
             for name, drive in planted.items()}
    # each arm: (drive per reliever set [D, K], links [K, S], leaks [S], test AUROC per symptom or None, modules)
    arms = {"planted": (planted, planted_links, np.full(num_symptoms, world_settings.planted_leak), None,
                        len(growth.planted_members))}
    grown, _ = grow_every_arm(growth, [GROWTH_ARM[0]], [GROWTH_ARM[1]], (GROWTH_ARM[2],), plant_settings)
    grown_modules, _ = grown[GROWTH_ARM]
    for arm, members, signs in (
            ("true_modules", growth.planted_members, growth.planted_signs),
            ("grown", [np.asarray(module.members, dtype=int) for module in grown_modules],
             [np.asarray(module.signs, dtype=int) for module in grown_modules])):
        values = module_signed_mean(base.scaled_response, base.reached, members, signs)
        head, _, aurocs = scored_head(values, base, plant_settings)
        drive = {name: head_drive(head, values[:num_training], module_signed_mean(scaled, reached, members, signs))
                 for name, (scaled, reached) in compounds.items()}
        with torch.no_grad():
            links = torch.sigmoid(head.link_logit).double().numpy()
            leak = torch.sigmoid(head.leak_logit).double().numpy()
        arms[arm] = (drive, links, leak, aurocs, len(members))

    arm_records = []
    for arm in ARMS:
        drive, links, leak, aurocs, num_modules = arms[arm]
        readings = {}
        for reading in READINGS:
            readings[reading_key(reading)] = {
                name: differentiation(derived_relief(drive[name], links, constructs, leak, *reading), permutation_generator, draws)
                for name in RELIEVER_SETS}
        arm_records.append({"arm": arm, "modules": num_modules, "test_auroc": aurocs, "readings": readings})
    overlap = constructs.astype(int) @ constructs.T.astype(int)
    np.fill_diagonal(overlap, 0)
    grown_measures = growth_measures(growth, grown_modules)
    return {"seed": seed, "kappa": kappa, "num_training": num_training,
            "placement": [np.flatnonzero(row).tolist() for row in constructs],
            "largest_overlap_with_another_class": overlap.max(axis=1).tolist(),
            "planted_half_way": world.planted_half_way.tolist(),
            "relievers": {name: [[{"node": int(node), "size": float(rows[d, node])} for node in np.flatnonzero(rows[d])]
                                 for d in range(len(rows))] for name, rows in sources.items()},
            "planted_auroc": symptom_aurocs(base.planted_probability[num_training:], base.labels[num_training:]),
            "grown": {"modules": grown_measures["modules"], "planted_recovered": grown_measures["planted_recovered"],
                      "best_match_jaccard": [entry["jaccard"] for entry in grown_measures["per_planted"]]},
            "description": {key: value for key, value in base.description.items() if key != "comovement"},
            PLANTED_TRUTH: truth, "arms": arm_records, "seconds": time.time() - started}


def run_one_job(job: tuple) -> dict:
    """One world in a worker process, with one thread for torch and for the linear algebra."""
    from threadpoolctl import threadpool_limits

    torch.set_num_threads(1)
    with threadpool_limits(1):
        return run_world(job)


# ---------------------------------------------------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------------------------------------------------

LEFT_OUT = [
    "Nothing is measured on v5 or any release of the project's graph or labels; the worlds are synthetic.",
    "The derivation is applied to the growth check's head (a scale and bias per module on the signed mean of its "
    "reached members, sigmoid links), not to the registered NoisyOrPathwayModuleHead, the attention readout of 9.158 "
    "(18) or the hard-concrete links of (16).",
    "No patient state beyond \"half active\": the derivation does not infer which modules are on in a presentation.",
    "Every reliever's dose is matched to its module (the same planted drive on its own module); relievers that differ "
    "in potency, or that act on a module's neighbourhood rather than its members, are not run.",
    "One growth arm (`local_peaks`, floor `n`, admission `centroid`, no pruning); the description-length pruning, the "
    "other seed and floor arms and the random-group control of the growth check are not run here.",
    "Modules are formed once from fixed profiles (9.161 (e)), as in the growth check.",
    "One training size per run; the constructs are the planted symptom sets, not sets the method finds.",
]

CHOICES = [
    "World 2 of the growth check is the world: its modules carry member signs, so the opposing sign of a reliever is "
    "defined, and it is the one planted world with growth and a full module-by-symptom link matrix. The readout test's "
    "world is not used: several of its module kinds are blind to the sign of the field.",
    "Symptoms: 3 of 12 per module, the sets distinct and otherwise random, so classes overlap in symptoms; link 0.9 and "
    "leak 0.05 as build_world's; World 2's activation form unchanged.",
    "Relievers: 3 sources on members of one module, the member's planted sign reversed, shared nodes excluded, at the "
    "dose that gives the module minus its half-way value (planted drive beta on its own module). Negative control: such "
    "sources on each of the 8 modules, members drawn afresh per reliever, read on the same fitted heads.",
    "The derivation's open parts, run as readings: the construct weighting (`joint`, the rise in the probability of "
    "the construct's whole presentation when the module alone is fully active, over the leak alone; `mean_link`, the "
    "mean link over the construct's symptoms) and the opposition (`activation_fall`, the fall from half activation, "
    "saturating; `logit`, minus the drive). The primary reading, the library's default, is `joint` with "
    "`activation_fall`.",
    "The planted truth: a class's patient is its module half active and every other module at rest.",
    "The statistic: the mean rank of each class's own reliever, ties averaged, against every assignment of relievers to "
    "classes (exact at 8 classes); pooled over the worlds of a coupling against independent random assignments per world.",
]


def arm_record(run: dict, arm: str) -> dict:
    return next(entry for entry in run["arms"] if entry["arm"] == arm)


def measure_of(run: dict, row: str, reading: tuple[str, str], name: str) -> dict:
    """The differentiation record of a row (an arm, or the planted truth) of one run."""
    return run[PLANTED_TRUTH][name] if row == PLANTED_TRUTH else arm_record(run, row)["readings"][reading_key(reading)][name]


def pooled_key(kappa: float, row: str, reading: tuple[str, str], name: str) -> tuple:
    return (kappa, row, None if row == PLANTED_TRUTH else reading_key(reading), name)


def primary_rows(runs: list[dict], pooled: dict) -> list[str]:
    lines = ["| kappa | arm | relievers | mean own rank (sd over worlds) | ranked first, of 8 | normalised score | "
             "pooled p | worlds with p <= 0.05 |", "|---" * 8 + "|"]
    for kappa in sorted({run["kappa"] for run in runs}):
        cell_runs = [run for run in runs if run["kappa"] == kappa]
        for row in (PLANTED_TRUTH,) + ARMS:
            for name in RELIEVER_SETS:
                records = [measure_of(run, row, PRIMARY_READING, name) for run in cell_runs]
                summary = pooled[pooled_key(kappa, row, PRIMARY_READING, name)]
                lines.append(f"| {kappa:g} | {row} | {name} | {formatted(mean_and_spread([r['mean_rank'] for r in records]), 2)} "
                             f"| {np.mean([r['ranked_first'] for r in records]):.1f} | {summary['normalised']:.2f} "
                             f"| {summary['p_assignment']:.2g} | {sum(r['p_assignment'] <= 0.05 for r in records)} of {len(records)} |")
    return lines


def reading_rows(runs: list[dict], pooled: dict) -> list[str]:
    lines = ["| kappa | arm | relievers | " + " | ".join(f"{reading_key(reading)}" for reading in READINGS) + " |",
             "|---" * (3 + len(READINGS)) + "|"]
    for kappa in sorted({run["kappa"] for run in runs}):
        for arm in ARMS:
            for name in RELIEVER_SETS:
                cells = []
                for reading in READINGS:
                    summary = pooled[pooled_key(kappa, arm, reading, name)]
                    cells.append(f"{summary['mean_rank']:.2f} (p {summary['p_assignment']:.2g})")
                lines.append(f"| {kappa:g} | {arm} | {name} | " + " | ".join(cells) + " |")
    return lines


def per_class_rows(runs: list[dict], kappa: float, row: str, name: str) -> list[str]:
    num_classes = len(runs[0]["placement"])
    lines = ["| seed | " + " | ".join(f"class {k}" for k in range(num_classes)) + " | mean | exact p |",
             "|---" * (num_classes + 3) + "|"]
    for run in (run for run in runs if run["kappa"] == kappa):
        record = measure_of(run, row, PRIMARY_READING, name)
        lines.append(f"| {run['seed']} | " + " | ".join(f"{rank:g}" for rank in record["own_rank"])
                     + f" | {record['mean_rank']:.2f} | {record['p_assignment']:.2g} |")
    return lines


def fit_rows(runs: list[dict]) -> list[str]:
    lines = ["| kappa | AUROC, true modules | AUROC, grown | AUROC, planted | grown modules | planted recovered of 8 |",
             "|---" * 6 + "|"]

    def mean_over_symptoms(values: list) -> float:
        return float(np.mean([value for value in values if value is not None]))

    for kappa in sorted({run["kappa"] for run in runs}):
        cell_runs = [run for run in runs if run["kappa"] == kappa]
        true_auroc, grown_auroc, planted_auroc = (
            formatted(mean_and_spread([mean_over_symptoms(values(run)) for run in cell_runs]), 3)
            for values in (lambda run: arm_record(run, "true_modules")["test_auroc"],
                           lambda run: arm_record(run, "grown")["test_auroc"], lambda run: run["planted_auroc"]))
        lines.append(f"| {kappa:g} | {true_auroc} | {grown_auroc} | {planted_auroc} "
                     f"| {np.mean([run['grown']['modules'] for run in cell_runs]):.1f} "
                     f"| {np.mean([run['grown']['planted_recovered'] for run in cell_runs]):.1f} |")
    return lines


def render(runs: list[dict], pooled: dict, arguments: argparse.Namespace, stamp: str, commit: str, today: str,
           seconds: float) -> str:
    settings = TreatmentSettings(pooled_permutations=arguments.pooled_permutations)
    lines = [f"<!-- {stamp} -->", "", "# Planted check of treatment differentiation by derived relief", "", stamp, "",
             f"Every number on this page was measured by this run, on {today} at commit {commit}, on synthetic worlds "
             "built by the script. Nothing here is measured on v5 or on any release of the project's graph or labels: "
             "a result says whether the method recovers classes that differ in treatment response in these worlds, "
             "which validates the method and not the model. Relief is derived by route (b) of decision 9.131 as the "
             "owner ruled it on 5 December 2026, with no relief label in the world and none trained. What is planted, "
             "the arms and every measure are in the docstring of `experiments/run_planted_treatment_differentiation.py`. "
             "Interpreting these numbers is a research step (CLAUDE.md, \"Models\") and is not done here.", "",
             "## The derivation", "",
             "`derived_relief` of `mechanistic_pathway_learning/models/derived_relief.py`: relief(construct C, compound c) "
             "= sum over modules k of w_{C,k} o_k(c). The drive Delta_k(c) is the change the compound's predicted field "
             "makes to module k's activation logit against no perturbation. The primary reading: w_{C,k} = prod over s "
             "in C of [1 - (1 - leak_s)(1 - L_{k,s})] - prod over s in C of leak_s, the rise in the probability of the "
             "construct's whole presentation when module k alone is fully active, over the leak alone (`joint`), and "
             "o_k(c) = 1/2 - sigmoid(Delta_k(c)), the fall of the module's activation from half activation "
             "(`activation_fall`). The other readings: w the mean link over the construct's symptoms (`mean_link`), and "
             "o = -Delta (`logit`). Nothing else of the model is read.", "",
             "## Run", "",
             f"- World seeds {arguments.seeds}; coupling kappa {arguments.couplings}; {arguments.training_perturbations} "
             f"training and {arguments.test_perturbations} test perturbations; {arguments.num_nodes} nodes; head epochs "
             f"{arguments.head_epochs}; {len(runs)} worlds.",
             f"- {settings.num_symptoms} symptoms, {settings.symptoms_per_module} per module; "
             f"{PlantSettings().num_modules} classes and relievers per world; relievers of {settings.reliever_sources} "
             f"sources at a matched dose; {settings.pooled_permutations} draws for the pooled null.",
             f"- {seconds:.0f} s with {arguments.workers} workers.",
             f"- Command: `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py {arguments.command_line}`", "",
             "What the run leaves out, so that no cap is silent:", ""]
    lines += [f"- {item}" for item in LEFT_OUT]
    lines += ["", "## Choices the session made", "", "No ruling fixes these; each is the session's, for the owner to review.", ""]
    lines += [f"- {item}" for item in CHOICES]
    lines += ["", f"## Differentiation, primary reading ({reading_key(PRIMARY_READING)})", "",
              "For each class, the rank of its own reliever among the 8 by derived relief (1 the highest, ties "
              "averaged). Mean own rank: over the classes, then mean (sd) over worlds; chance is 4.5. Ranked first: "
              "classes whose own reliever has the highest relief, mean over worlds. Normalised score: (8 - pooled mean "
              "rank) / 7, 1 when every own reliever ranks first and 0.5 at chance. Pooled p: the pooled mean rank "
              f"against {settings.pooled_permutations} draws of an independent random assignment of relievers to "
              "classes in each world. Worlds with p <= 0.05: by the exact null of each world (all 8! assignments). "
              f"`{PLANTED_TRUTH}` is the planted truth (the planted noisy-OR's relief of a class's patient), a check of "
              "the classes and not of the method; `planted` is the derivation on the planted model, the method's ceiling; "
              "`every_module_equally` is the negative control, in which every reliever is drawn alike for every module, so no "
              "reliever belongs to one class more than another (the drive each gives a module is not equal, since each module's "
              "sources spill onto the others).", ""]
    lines += primary_rows(runs, pooled)
    lines += ["", "## Every reading", "",
              "Pooled mean own rank (pooled p) of each reading of the derivation, construct weighting / opposition.", ""]
    lines += reading_rows(runs, pooled)
    lines += ["", "## The induces fit", "",
              "Test AUROC per symptom, mean over symptoms, then mean (sd) over worlds, beside the planted probability's "
              "(the ceiling the labels allow); and the grown modules: how many, and how many of the 8 planted modules "
              "have a best match of Jaccard at least 0.5.", ""]
    lines += fit_rows(runs)
    lines += ["", "## Per-class rank of the own reliever, primary reading", "",
              "One row per world: the rank of each class's own reliever among the 8 (1 the highest), the world's mean "
              "and its exact p over all 8! assignments.", ""]
    for kappa in sorted({run["kappa"] for run in runs}):
        for row in (PLANTED_TRUTH,) + ARMS:
            for name in RELIEVER_SETS:
                lines += [f"### kappa {kappa:g}, {row}, {name}", ""]
                lines += per_class_rows(runs, kappa, row, name)
                lines.append("")
    return "\n".join(lines) + "\n"


def pooled_results(runs: list[dict], settings: TreatmentSettings) -> dict:
    """pooled_key -> pooled_differentiation over the worlds of one coupling, each on a stream of its own."""
    pooled = {}
    cells = [(PLANTED_TRUTH, PRIMARY_READING)] + [(arm, reading) for arm in ARMS for reading in READINGS]
    for kappa in sorted({run["kappa"] for run in runs}):
        for cell_index, (row, reading) in enumerate(cells):
            for set_index, name in enumerate(RELIEVER_SETS):
                ranks = [rank_matrix(np.asarray(measure_of(run, row, reading, name)["relief"])) for run in runs if run["kappa"] == kappa]
                generator = np.random.default_rng([PERMUTATION_STREAM, int(round(1000 * kappa)), cell_index, set_index])
                pooled[pooled_key(kappa, row, reading, name)] = pooled_differentiation(ranks, generator, settings.pooled_permutations)
    return pooled


def main(argv: list[str] | None = None) -> None:
    from mechanistic_pathway_learning.documentation import provenance_stamp

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    parser.add_argument("--couplings", type=float, nargs="+", default=[1.0, 4.0])
    parser.add_argument("--training-perturbations", type=int, default=1000)
    parser.add_argument("--head-epochs", type=int, default=PlantSettings.head_epochs)
    parser.add_argument("--num-nodes", type=int, default=WorldSettings.num_nodes, help="smaller only for tests")
    parser.add_argument("--test-perturbations", type=int, default=WorldSettings.num_test_perturbations, help="smaller only for tests")
    parser.add_argument("--pooled-permutations", type=int, default=TreatmentSettings.pooled_permutations)
    parser.add_argument("--workers", type=int, default=4, help="worlds run in parallel, one thread each")
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/planted_treatment_differentiation.md"))
    parser.add_argument("--json-output", type=Path, default=Path("docs/generated/planted_treatment_differentiation.json"))
    arguments = parser.parse_args(argv)
    arguments.command_line = " ".join(sys.argv[1:] if argv is None else argv)
    # the stamp is read before the run, so that a log appended to while it runs does not mark the commit dirty
    stamp = provenance_stamp("experiments/run_planted_treatment_differentiation.py",
                             ["synthetic worlds built by the script (no data file)"])
    commit = re.search(r"at commit ([0-9a-f]+(?:-dirty)?)", stamp).group(1)
    today = date.today().isoformat()
    world_settings = WorldSettings(num_nodes=arguments.num_nodes, num_test_perturbations=arguments.test_perturbations)
    plant_settings = PlantSettings(head_epochs=arguments.head_epochs)
    settings = TreatmentSettings(pooled_permutations=arguments.pooled_permutations)
    jobs = [(seed, kappa, arguments.training_perturbations, world_settings, plant_settings, settings)
            for kappa in arguments.couplings for seed in arguments.seeds]
    started = time.time()
    runs = []

    def collect(run: dict) -> None:
        runs.append(run)
        print(json.dumps({key: run[key] for key in ("seed", "kappa", "num_training")}), f"{run['seconds']:.0f} s in the job,",
              f"{time.time() - started:.0f} s elapsed", flush=True)

    if arguments.workers > 1:
        with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool:
            for run in pool.imap_unordered(run_one_job, jobs):
                collect(run)
    else:
        for job in jobs:
            collect(run_one_job(job))
    seconds = time.time() - started
    runs.sort(key=lambda run: (run["kappa"], run["seed"]))
    pooled = pooled_results(runs, settings)
    arguments.markdown_output.write_text(render(runs, pooled, arguments, stamp, commit, today, seconds))
    arguments.json_output.write_text(json.dumps({
        "stamp": stamp, "commit": commit, "date": today, "command": arguments.command_line, "seconds": seconds,
        "measured_on": "synthetic worlds only; nothing here is measured on v5",
        "world_settings": world_settings.__dict__, "plant_settings": plant_settings.__dict__,
        "treatment_settings": settings.__dict__, "growth_arm": list(GROWTH_ARM), "primary_reading": reading_key(PRIMARY_READING),
        "left_out": LEFT_OUT, "choices": CHOICES,
        "pooled": [{"kappa": kappa, "row": row, "reading": reading, "relievers": name, **summary}
                   for (kappa, row, reading, name), summary in pooled.items()],
        "runs": runs}, indent=1) + "\n")


if __name__ == "__main__":
    main()
