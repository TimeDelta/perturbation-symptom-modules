"""Planted check of treatment differentiation by derived relief: test 1 of the plan the owner approved on 5 December
2026. It validates the method, not the model. What it is said to show, as the owner ruled on 7 December 2026 (decision
9.162, "5.6 correct"): that if relief works by opposing what induces, a model fitted to `induces` alone carries what is
needed to tell which class a compound is for, in synthetic worlds built on that premise, with given classes; not that
relief works that way, that the method finds the classes or that the modules are what makes it work. (Until 7
December 2026 this docstring called it "whether the method recovers classes that differ in treatment response"; the
built test hands the classes in.)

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

Classes, constructs and compounds. Class k is the presentation of planted module k: its construct is the planted
symptom set of module k. Four sets of compounds are read (RELIEVER_SETS), one compound per class in each:
  `one_module_each`, the relievers (one_module_relievers), the primary set: reliever k has
    TreatmentSettings.reliever_sources (3) sources on members of module k, each of the sign opposite the member's
    planted sign, so that it lowers module k's planted value, all at one size, its matched dose (calibrated_dose): the
    smallest size at which the sources give module k minus its half-way value, so that in the planted model every
    reliever's drive on its own module is beta, taking a half-active module to the off activation 0.05. A node shared
    by two planted modules is never a source, so each reliever acts on one module's support. Its field is propagated
    as every perturbation's is (compound_field), and relievers are never perturbations of the training rows. The dose
    is matched because with a fixed size the planted drive on a reliever's own module ran from about -100 to -60,000
    logits between modules (docs/drafts/planted_treatment_differentiation_build.progress.md, step 4), a difference of
    potency the planted classes were not meant to carry. The planted value is not monotone in the dose, so the matched
    dose is the first one reached searching up from zero (calibrated_dose; ruled 7 December 2026).
  `every_module_equally`, the negative control (every_module_relievers): the same number of compounds on the same
    fitted model, each with reliever_sources opposing sources on every planted module, the members drawn afresh for
    each compound and each module's three sources at the dose that gives that module minus its half-way value (a
    planted drive of beta = -2.944) when they act alone. The eight modules' sources are then added, and each module's
    field reaches the other modules, so a control compound's planted drive differs between modules and is not beta: the
    reading of 5 December 2026 measured -9.1 to -1.3 at kappa 1 and -5.35 to +3.19 at kappa 4 over seeds 0 to 9, so
    some control compounds raise a module (docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md,
    section 4, fault 2), and each run records the range it measured (negative_control_planted_drive). The set's name
    says how it is built, the same construction on every module, not that its drives are equal (until 5 December 2026,
    commit 632ae087, this docstring said every reliever of the control opposes every module equally; from then until 7
    December 2026 it said the drive was not equal across modules, and the page still called the control one "in which
    no differentiation exists"). The null is still valid: compound d is built with no reference to class d, so the
    index that calls it class d's is arbitrary and the eight are exchangeable with respect to it. What exists in the
    control is no differentiation by class; the compounds do differ from one another.
  `potency_varied` (potency_varied_relievers; ruled 7 December 2026): each reliever of `one_module_each` at its matched
    dose times a factor drawn log-uniformly from [1 / TreatmentSettings.potency_factor_span,
    TreatmentSettings.potency_factor_span] = [0.1, 10], one factor per reliever. The distribution is the one the
    reading's probe used, but the stream is this script's own (POTENCY_STREAM), not the probe's, so the factors, and
    the potency-varied numbers, are a new draw and not the figures of section 3.3 of the record. At unequal doses the
    own reliever is not always the planted truth's first, so beside the own rank the agreement with the planted truth
    is reported (agreement_with_truth).
  `reversed_sign` (reversed_sign_compounds; ruled 7 December 2026): each reliever's sources with the sign reversed,
    aligned with the members, so that the compound raises its class's module; the planted truth ranks each last for
    its class. The field is linear in the sources and the scaled response is odd, so the drives are exactly minus the
    relievers'; the pair of sets, not the reversed set alone, is what shows direction.

The planted truth (planted_patient_relief), a check of the classes rather than of the method: class k's patient has
planted module k half active (logit 0) and every other module at rest (logit beta); a compound adds its planted drive
to every module's logit; its relief is the fall of the planted noisy-OR's probability of each of the construct's
symptoms, averaged over the construct. In the positive world this should rank every own reliever first, every
reversed-sign compound last, and in the negative control no compound ahead by class; in the potency-varied set the own
reliever need not be first.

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

Two further rows, ruled 7 December 2026 (decision 9.162): the sign-blind derivation ("2 yes", with the reversed-sign
compounds) and the module-free reading as a control (the owner: "that's a good control"):
  the sign-blind derivation (SIGN_BLIND, sign_blind_relief), a deliberately broken derivation: derived_relief under
    the primary reading given minus the size of each drive, -|Delta_k(c)|, so that relief comes from how much a
    compound moves the modules that induce the construct and not from the direction. It is read on every arm and
    every compound set; beside the derivation as built it shows what the positive set alone can and cannot tell apart.
  the module-free reading (MODULE_FREE, module_free_relief), a comparator with no modules and no head:
    relief[C, c] = -sum over training perturbations p of cos(x_c, x_p) * (p's mean label over construct C, centred
    over the training perturbations), x the scaled field. The form is the reading's probe's (section 1.5 (f) of the
    record); it is one untuned form, not a registered baseline.

Measured, for each arm, reading and reliever set: the relief matrix R[class, reliever]; for each class, the rank of
its own reliever among all relievers by R (1 = highest relief, ties averaged); the mean own-reliever rank, the number
of classes whose own reliever ranks first, and the normalised score (C - mean rank) / (C - 1), the mean share of other
relievers the own reliever outranks (1 perfect, 0.5 chance); and a permutation null over reliever-to-class
assignments: the mean own rank under every assignment of the relievers to the classes (exact, all C! of them, when
C! <= EXACT_PERMUTATION_LIMIT, else TreatmentSettings.pooled_permutations random ones), p the share of assignments
whose mean rank is at most the observed one, the observed assignment included (among the C! when exact; counted in,
(1 + count) / (1 + draws), when drawn); and the agreement with the planted truth of the same compound set
(agreement_with_truth): the Spearman correlation over the compounds between a class's relief and the planted truth's,
averaged over classes, and the share of classes whose highest-relief compound is among the truth's highest. Pooled
over the worlds of one coupling:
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
from scipy.stats import spearmanr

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
MODULE_FREE = "module_free"  # the module-free reading's row on the page and its key in the JSON
READING_FREE_ROWS = (PLANTED_TRUTH, MODULE_FREE)  # rows with no reading of the derivation
# the compound sets; the two of 5 December 2026 first, so that their pooled nulls keep their streams (pooled_results)
RELIEVER_SETS = ("one_module_each", "every_module_equally", "potency_varied", "reversed_sign")
READINGS = tuple(itertools.product(CONSTRUCT_WEIGHTINGS, OPPOSITIONS))
PRIMARY_READING = ("joint", "activation_fall")  # derived_relief's defaults
SIGN_BLIND = "sign_blind"  # the sign-blind derivation (sign_blind_relief), read under PRIMARY_READING
GROWTH_ARM = ("local_peaks", "n", "centroid")  # the growth check's seed, floor and admission arm used for `grown`
EXACT_PERMUTATION_LIMIT = 50_000  # 8! = 40,320 assignments are enumerated; more than this are drawn
# separate random streams for what this script adds, so second_world's own draws are untouched
SYMPTOM_STREAM, SYMPTOM_LABEL_STREAM, RELIEVER_STREAM, NEGATIVE_RELIEVER_STREAM, PERMUTATION_STREAM, POTENCY_STREAM = (
    41_000, 42_000, 43_000, 44_000, 45_000, 46_000)


def reading_key(reading: tuple[str, str]) -> str:
    return f"{reading[0]}/{reading[1]}"


@dataclass(frozen=True)
class TreatmentSettings:
    num_symptoms: int = 12
    symptoms_per_module: int = 3
    reliever_sources: int = 3
    pooled_permutations: int = 20_000
    potency_factor_span: float = 10.0  # potency_varied: the matched dose times a factor in [1 / span, span], log-uniform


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


def first_crossing_dose(value_of, target: float, smallest: float = 1e-12, largest: float = 1e6,
                        points_per_decade: int = 10, steps: int = 60) -> float:
    """The smallest dose t in [smallest, largest] at which value_of(t) first reaches `target` from above, searching up
    from the smallest dose: value_of maps an array of doses to their values; the doses of a log grid of
    `points_per_decade` points per decade are evaluated in one call, the first grid step on which the value goes from
    above the target to at or below it is the bracket, and `steps` bisections on log t inside it return the bracket's
    upper end (where the value is at or below the target). The value need not be monotone in t; a crossing that dips
    below the target and back between two grid points is not seen. Refused (RuntimeError) when the value is already at
    or below the target at `smallest`, or never reaches it on the grid."""
    num_points = int(round(points_per_decade * math.log10(largest / smallest))) + 1
    doses = np.geomspace(smallest, largest, num_points)
    values = np.asarray(value_of(doses), dtype=float)
    if values[0] <= target:
        raise RuntimeError("the value is already at the target at the smallest dose")
    reached = np.flatnonzero(values <= target)
    if reached.size == 0:
        raise RuntimeError("the value does not reach the target at any dose of the grid")
    low, high = math.log(doses[reached[0] - 1]), math.log(doses[reached[0]])
    for _ in range(steps):
        middle = 0.5 * (low + high)
        low, high = (middle, high) if value_of(np.array([math.exp(middle)]))[0] > target else (low, middle)
    return math.exp(high)


def calibrated_dose(world: TreatmentWorld, module: int, pattern: np.ndarray, smallest: float = 1e-12,
                    largest: float = 1e6, points_per_decade: int = 10, steps: int = 60) -> float:
    """The smallest size t at which sources t * pattern give planted module `module` the value -q90 (minus its
    half-way value), found by first_crossing_dose: searching up from the smallest dose for the first crossing, as the
    owner ruled on 7 December 2026 (decision 9.162). The field is linear in t but the planted value is not monotone in
    it: an opposing pattern lowers the module at small doses, and at large ones it can rise again (the reading of 5
    December 2026 infers from the construction, without measuring it, that the logarithmic scaled response of the
    members that are not sources then outweighs the sources). The rise itself was measured: at seed 5, kappa 1, module
    0's first pattern falls to about -0.9 near dose 1 and rises to +1.65 at 1e6 (docs/records/2026-12/
    planted_treatment_differentiation_reading_2026-12-05.md, section 4, fault 1). Until 7 December 2026 the dose was
    found by bisection over the whole range on the assumption that the value falls monotonically, and a pattern whose
    value at `largest` was above the target was refused, which stopped the run at seeds 5 (kappa 1) and 8 (kappa 4).
    A pattern that reaches the target at no dose of the grid is still refused (RuntimeError)."""
    target = -world.planted_half_way[module]
    try:
        return first_crossing_dose(lambda doses: planted_value_of(world, module, doses[:, None] * pattern[None]),
                                   target, smallest, largest, points_per_decade, steps)
    except RuntimeError as error:
        raise RuntimeError(f"the pattern cannot take module {module} to minus its half-way value: {error}") from error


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
    """[K, N], the negative control: every compound has, on every planted module, settings.reliever_sources opposing
    sources on unshared members drawn afresh for each compound, each module's sources at the dose that gives that
    module minus its planted half-way value (a planted drive of beta) when they act alone. The modules' sources are
    then added and each one's field reaches the other modules, so a compound's summed planted drive differs between
    modules, is not beta, and can raise a module (module docstring; control_drive_range measures it). Every compound
    is built the same way on every module and none with reference to a class, which is what keeps the null valid."""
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


def potency_varied_relievers(world: TreatmentWorld, relievers: np.ndarray, settings: TreatmentSettings
                             ) -> tuple[np.ndarray, np.ndarray]:
    """The potency-varied set (ruled 7 December 2026): each reliever [K, N] at its matched dose times a factor drawn
    log-uniformly from [1 / settings.potency_factor_span, settings.potency_factor_span], one per reliever, on the
    world's POTENCY_STREAM. Returns the sources [K, N] and the factors [K]."""
    span = math.log10(settings.potency_factor_span)
    factors = 10.0 ** np.random.default_rng([world.seed, POTENCY_STREAM]).uniform(-span, span, size=len(relievers))
    return factors[:, None] * relievers, factors


def reversed_sign_compounds(relievers: np.ndarray) -> np.ndarray:
    """The reversed-sign set (ruled 7 December 2026): each reliever's sources [K, N] with the sign reversed, aligned
    with the module's members, so that the compound raises its class's module at the same dose."""
    return -np.asarray(relievers, dtype=float)


def control_drive_range(world: TreatmentWorld, control: np.ndarray) -> dict:
    """The planted drive [D, K] of the negative control's compounds, as its smallest and largest value and the mean over
    compounds of its standard deviation across the modules; each module's sources alone give beta (every_module_relievers)."""
    _, scaled, reached = compound_field(world, control)
    drive = planted_drive(world, scaled, reached)
    return {"min": float(drive.min()), "max": float(drive.max()), "sd_across_modules_mean": float(drive.std(axis=1).mean()),
            "each_module_alone": float(world.planted_bias)}


# ---------------------------------------------------------------------------------------------------------------------
# Drives, the planted truth, the other readings and the differentiation measures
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


def sign_blind_relief(drive: np.ndarray, links: np.ndarray, constructs: np.ndarray, leak: np.ndarray,
                      reading: tuple[str, str] = PRIMARY_READING) -> np.ndarray:
    """[C, D], the sign-blind derivation, deliberately broken (ruled 7 December 2026): derived_relief given -|drive|,
    so that every compound counts as opposing each module it moves, by the size of the drive and whatever its
    direction. A compound and its reversed-sign twin get the same relief."""
    return derived_relief(-np.abs(drive), links, constructs, leak, *reading)


def module_free_relief(compound_scaled: np.ndarray, training_scaled: np.ndarray, training_labels: np.ndarray,
                       constructs: np.ndarray) -> np.ndarray:
    """[C, D], the module-free reading (ruled 7 December 2026 as a comparator; the form of section 1.5 (f) of the
    reading of 5 December 2026): relief[C, c] = -sum over training perturbations p of cos(x_c, x_p) * s_p(C), where x
    is the scaled field ([D, N] for the compounds, [P, N] for the training perturbations) and s_p(C) is p's mean label
    [P, S] over construct C's symptoms, centred over the training perturbations. No module and no head is read. A
    field of zero norm has cosine 0 with everything."""
    labels = np.asarray(training_labels, dtype=float)
    membership = np.asarray(constructs, dtype=float)
    construct_score = (labels - labels.mean(axis=0, keepdims=True)) @ (membership / membership.sum(axis=1, keepdims=True)).T  # [P, C]
    compound_norm = np.linalg.norm(compound_scaled, axis=1)
    training_norm = np.linalg.norm(training_scaled, axis=1)
    denominator = compound_norm[:, None] * training_norm[None, :]
    cosine = np.divide(compound_scaled @ training_scaled.T, denominator, out=np.zeros_like(denominator), where=denominator > 0)
    return -(cosine @ construct_score).T


def agreement_with_truth(relief: np.ndarray, truth: np.ndarray) -> dict:
    """How far a relief matrix [C, D] orders the compounds as the planted truth [C, D] of the same compounds does
    (ruled 7 December 2026 beside the own rank): `spearman`, the Spearman correlation over the compounds between a
    class's row and the truth's, averaged over the classes where neither row is constant (None when no class is
    left), with `classes_compared` their number; and `top_agrees`, the share of classes whose highest-relief compound
    is among the truth's highest (ties in the truth all count as its highest); and `regret`, decision 9.162 (4),
    the mean over classes of the truth's best relief minus the truth's relief of the row's own top compound, so 0
    says the row's first choice is as good as the truth's and a larger number says how much relief choosing by this
    row gives up. `top_agrees` says how often the row picks the truth's best; `regret` says what it costs when it
    does not, which the share alone cannot (the definition is the reading of 8 December 2026,
    docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/extra_tables.py)."""
    relief, truth = np.asarray(relief, dtype=float), np.asarray(truth, dtype=float)
    values = [spearmanr(row, truth_row).statistic for row, truth_row in zip(relief, truth)
              if np.ptp(row) > 0 and np.ptp(truth_row) > 0]
    top = [truth_row[np.argmax(row)] == truth_row.max() for row, truth_row in zip(relief, truth)]
    chosen = truth[np.arange(len(truth)), relief.argmax(axis=1)]
    return {"spearman": float(np.mean(values)) if values else None, "classes_compared": len(values),
            "top_agrees": float(np.mean(top)), "regret": float(np.mean(truth.max(axis=1) - chosen))}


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
    """One world: the planted truth, the three arms under every reading and the sign-blind derivation, and the
    module-free reading, each on every compound set, with each row's agreement with the set's planted truth."""
    seed, kappa, num_training, world_settings, plant_settings, settings = job
    started = time.time()
    world = treatment_world(seed, kappa, num_training, world_settings, plant_settings, settings)
    base, growth = world.base, world.base.growth
    constructs = world.placement  # class k's construct is module k's planted symptom set
    num_symptoms = constructs.shape[1]
    relievers = one_module_relievers(world, settings)
    potency_varied, potency_factors = potency_varied_relievers(world, relievers, settings)
    sources = {"one_module_each": relievers,
               "every_module_equally": every_module_relievers(world, settings),
               "potency_varied": potency_varied,
               "reversed_sign": reversed_sign_compounds(relievers)}
    assert tuple(sources) == RELIEVER_SETS
    compounds = {name: compound_field(world, rows)[1:] for name, rows in sources.items()}  # (scaled, reached)
    permutation_generator = np.random.default_rng([seed, PERMUTATION_STREAM])
    draws = settings.pooled_permutations

    planted = {name: planted_drive(world, scaled, reached) for name, (scaled, reached) in compounds.items()}
    planted_links = world_settings.planted_link * constructs.astype(float)
    truth_relief = {name: planted_patient_relief(world, drive, planted_links, world_settings.planted_leak)
                    for name, drive in planted.items()}

    def measured(relief: np.ndarray, name: str) -> dict:
        return {**differentiation(relief, permutation_generator, draws),
                "agreement_with_truth": agreement_with_truth(relief, truth_relief[name])}

    truth = {name: measured(truth_relief[name], name) for name in RELIEVER_SETS}
    training_scaled, training_labels = base.scaled_response[:num_training], base.labels[:num_training]
    module_free = {name: measured(module_free_relief(compounds[name][0], training_scaled, training_labels, constructs), name)
                   for name in RELIEVER_SETS}
    # each arm: (drive per compound set [D, K], links [K, S], leaks [S], test AUROC per symptom or None, modules)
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
                name: measured(derived_relief(drive[name], links, constructs, leak, *reading), name) for name in RELIEVER_SETS}
        sign_blind = {name: measured(sign_blind_relief(drive[name], links, constructs, leak), name) for name in RELIEVER_SETS}
        arm_records.append({"arm": arm, "modules": num_modules, "test_auroc": aurocs, "readings": readings,
                            SIGN_BLIND: sign_blind})
    overlap = constructs.astype(int) @ constructs.T.astype(int)
    np.fill_diagonal(overlap, 0)
    grown_measures = growth_measures(growth, grown_modules)
    return {"seed": seed, "kappa": kappa, "num_training": num_training,
            "placement": [np.flatnonzero(row).tolist() for row in constructs],
            "largest_overlap_with_another_class": overlap.max(axis=1).tolist(),
            "planted_half_way": world.planted_half_way.tolist(),
            "relievers": {name: [[{"node": int(node), "size": float(rows[d, node])} for node in np.flatnonzero(rows[d])]
                                 for d in range(len(rows))] for name, rows in sources.items()},
            "potency_factors": potency_factors.tolist(),
            "negative_control_planted_drive": control_drive_range(world, sources["every_module_equally"]),
            "planted_auroc": symptom_aurocs(base.planted_probability[num_training:], base.labels[num_training:]),
            "grown": {"modules": grown_measures["modules"], "planted_recovered": grown_measures["planted_recovered"],
                      "best_match_jaccard": [entry["jaccard"] for entry in grown_measures["per_planted"]]},
            "description": {key: value for key, value in base.description.items() if key != "comovement"},
            PLANTED_TRUTH: truth, MODULE_FREE: module_free, "arms": arm_records, "seconds": time.time() - started}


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
    "The primary relievers' dose is matched to their module (the same planted drive on its own module); the "
    "potency-varied set varies it by a factor of 0.1 to 10 only, and relievers that act on a module's neighbourhood "
    "rather than its members are not run.",
    "The module-free reading is one untuned form (section 1.5 (f) of the reading of 5 December 2026), not a registered "
    "baseline; no other comparator is run.",
    "One growth arm (`local_peaks`, floor `n`, admission `centroid`, no pruning); the description-length pruning, the "
    "other seed and floor arms and the random-group control of the growth check are not run here.",
    "Modules are formed once from fixed profiles (9.161 (e)), as in the growth check.",
    "One training size per run; the constructs are the planted symptom sets, not sets the method finds.",
    # decision 9.162 (4) (iii), the fourth sentence
    "Every class is one module and every construct that module's whole symptom set, so no world run here could "
    "favour `mean_link` over `joint`: the two weightings differ only where a class spans modules or a construct is "
    "part of one, and neither happens in these worlds.",
]

CHOICES = [
    "World 2 of the growth check is the world: its modules carry member signs, so the opposing sign of a reliever is "
    "defined, and it is the one planted world with growth and a full module-by-symptom link matrix. The readout test's "
    "world is not used: several of its module kinds are blind to the sign of the field.",
    "Symptoms: 3 of 12 per module, the sets distinct and otherwise random, so classes overlap in symptoms; link 0.9 and "
    "leak 0.05 as build_world's; World 2's activation form unchanged.",
    "Relievers: 3 sources on members of one module, the member's planted sign reversed, shared nodes excluded, at the "
    "dose that gives the module minus its half-way value (planted drive beta on its own module). Negative control: such "
    "sources on each of the 8 modules, members drawn afresh per compound, each module's three at the dose that gives "
    "that module beta when they act alone, read on the same fitted heads. The modules' sources are added and reach "
    "each other's modules, so a control compound's planted drive differs between modules and some raise a module "
    "(the range is on the page); the null rests on no control compound being built for a class, not on equal drives.",
    "The potency factor is drawn log-uniformly from [0.1, 10], the distribution the reading's probe used, one per "
    "reliever on a stream of this script's own, so the factors, and the potency-varied numbers, are not the probe's "
    "(section 3.3 of the record); the owner ruled the range, not the distribution.",
    "The sign-blind derivation gives derived_relief minus the size of each drive under the primary reading, as the "
    "reading's probe did; the module-free reading's form is the probe's.",
    "Agreement with the planted truth: the Spearman correlation over the compounds of a class's relief with the "
    "truth's, averaged over classes, and the share of classes whose top compound is among the truth's top.",
    "The derivation's open parts, run as readings: the construct weighting (`joint`, the rise in the probability of "
    "the construct's whole presentation when the module alone is fully active, over the leak alone; `mean_link`, the "
    "mean link over the construct's symptoms) and the opposition (`activation_fall`, the fall from half activation, "
    "saturating; `logit`, minus the drive). The primary reading, the library's default, is `joint` with "
    "`activation_fall`.",
    "The planted truth: a class's patient is its module half active and every other module at rest.",
    "The statistic: the mean rank of each class's own reliever, ties averaged, against every assignment of relievers to "
    "classes (exact at 8 classes); pooled over the worlds of a coupling against independent random assignments per world.",
    # decision 9.162 (4) (iv), the second carried-over note of 5 December 2026: the history of the two choices
    "How these two were chosen is history the page did not carry: the readings were compared on seeds 0 to 2 at "
    "coupling 4 before the primary one was named, and the dose was matched only after a fixed dose gave the planted "
    "model a mean own rank of 1.75 (`docs/drafts/planted_treatment_differentiation_build.progress.md`, steps 4 and 5).",
]

# decision 9.162 (4) (iii), the first three sentences: what a reader would otherwise have to infer from the code
READING_THE_TABLES = [
    "A seed's potency factors are the same at both couplings, so a difference between the couplings is the "
    "coupling's and not a different draw of doses.",
    "The module-free reading does not see dose: it reads the compound's own field against the training rows, so the "
    "potency-varied set changes its input only through what the dose does to that field.",
    "The p printed for the reversed-sign set is the lower tail, the share of draws at or below the observed mean "
    "rank, with the upper tail beside it, since a reversed set is expected to rank its own compounds badly and it is "
    "the upper tail that would say so.",
]


RULED_ON_7_DECEMBER = [
    "The matched dose stays the primary arm, and a potency-varied set is added (the matched dose times a random factor "
    "of 0.1 to 10), with agreement with the planted truth reported beside the own rank (\"5.3: yes\").",
    "A module-free reading is added as a control (comparator).",
    "The reversed-sign compounds and the sign-blind derivation are added, so that the page shows the direction of relief "
    "as well as its targeting (\"2 yes\").",
    "The dose calibration searches up from dose zero for the first dose that reaches the target, rather than redrawing "
    "a refused pattern (\"1 yes\"); the planted value is not monotone in the dose, and until 7 December 2026 the "
    "calibration refused patterns for which a valid dose exists, which stopped the run at seeds 5 and 8.",
    "The negative control's description is corrected (\"5.5: yes to both fixes\"): until 5 December 2026 it said every "
    "control reliever opposed every module equally, and the page of 5 December still called the control one \"in "
    "which no differentiation exists\".",
    "What test 1 is said to show in the exam (\"5.6 correct\"), stated in the section \"What test 1 is said to show\".",
    "Not ruled, and unchanged: the construct weighting (`joint` or `mean_link`) and the opposition unit "
    "(`activation_fall` or `logit`) stay open, and the primary reading stays `joint`/`activation_fall` with the others "
    "reported.",
]


def arm_record(run: dict, arm: str) -> dict:
    return next(entry for entry in run["arms"] if entry["arm"] == arm)


def cell_key(reading: tuple[str, str] | str) -> str:
    """A reading of the derivation by its key, or SIGN_BLIND as itself."""
    return reading if isinstance(reading, str) else reading_key(reading)


def measure_of(run: dict, row: str, reading: tuple[str, str] | str, name: str) -> dict:
    """The differentiation record of a row (an arm, the planted truth or the module-free reading) of one run, under a
    reading of the derivation or SIGN_BLIND (ignored for the rows of READING_FREE_ROWS)."""
    if row in READING_FREE_ROWS:
        return run[row][name]
    if reading == SIGN_BLIND:
        return arm_record(run, row)[SIGN_BLIND][name]
    return arm_record(run, row)["readings"][reading_key(reading)][name]


def pooled_key(kappa: float, row: str, reading: tuple[str, str] | str, name: str) -> tuple:
    return (kappa, row, None if row in READING_FREE_ROWS else cell_key(reading), name)


def primary_rows(runs: list[dict], pooled: dict) -> list[str]:
    lines = ["| kappa | arm | compounds | mean own rank (sd over worlds) | ranked first, of 8 | normalised score | "
             "pooled p | worlds with p <= 0.05 |", "|---" * 8 + "|"]
    for kappa in sorted({run["kappa"] for run in runs}):
        cell_runs = [run for run in runs if run["kappa"] == kappa]
        for row in (PLANTED_TRUTH,) + ARMS + (MODULE_FREE,):
            for name in RELIEVER_SETS:
                records = [measure_of(run, row, PRIMARY_READING, name) for run in cell_runs]
                summary = pooled[pooled_key(kappa, row, PRIMARY_READING, name)]
                lines.append(f"| {kappa:g} | {row} | {name} | {formatted(mean_and_spread([r['mean_rank'] for r in records]), 2)} "
                             f"| {np.mean([r['ranked_first'] for r in records]):.1f} | {summary['normalised']:.2f} "
                             f"| {summary['p_assignment']:.2g} | {sum(r['p_assignment'] <= 0.05 for r in records)} of {len(records)} |")
    return lines


def reading_rows(runs: list[dict], pooled: dict) -> list[str]:
    lines = ["| kappa | arm | compounds | " + " | ".join(f"{reading_key(reading)}" for reading in READINGS) + " |",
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


def direction_rows(runs: list[dict], pooled: dict) -> list[str]:
    """Pooled mean own rank (pooled p) of the relievers, the reversed-sign compounds and the negative control, for the
    derivation as built (primary reading), the sign-blind derivation, the planted truth and the module-free reading."""
    names = ("one_module_each", "reversed_sign", "every_module_equally")
    lines = ["| kappa | arm | derivation | " + " | ".join(names) + " |", "|---" * (3 + len(names)) + "|"]
    for kappa in sorted({run["kappa"] for run in runs}):
        cells = ([(PLANTED_TRUTH, PRIMARY_READING, "the planted truth")]
                 + [(arm, reading, label) for arm in ARMS
                    for reading, label in ((PRIMARY_READING, f"as built ({reading_key(PRIMARY_READING)})"),
                                           (SIGN_BLIND, "sign-blind (broken)"))]
                 + [(MODULE_FREE, PRIMARY_READING, "module-free")])
        for row, reading, label in cells:
            values = []
            for name in names:
                summary = pooled[pooled_key(kappa, row, reading, name)]
                values.append(f"{summary['mean_rank']:.2f} (p {summary['p_assignment']:.2g})")
            lines.append(f"| {kappa:g} | {row} | {label} | " + " | ".join(values) + " |")
    return lines


def agreement_rows(runs: list[dict], reading: tuple[str, str] | str = PRIMARY_READING) -> list[str]:
    """Agreement with the planted truth under one reading: mean (sd) over worlds of the mean Spearman correlation
    over classes, of the share of classes whose top compound is the truth's and of the regret, beside the mean own
    rank. Decision 9.162 (4) puts this on the page for EVERY reading and for the sign-blind derivation, not for the
    primary reading alone, with the regret column."""
    lines = ["| kappa | arm | compounds | mean own rank (sd) | Spearman with the truth (sd) | top compound is the truth's, "
             "share of classes (sd) | regret (sd) |", "|---" * 7 + "|"]
    for kappa in sorted({run["kappa"] for run in runs}):
        cell_runs = [run for run in runs if run["kappa"] == kappa]
        for name in ("one_module_each", "potency_varied"):
            for row in (PLANTED_TRUTH,) + ARMS + (MODULE_FREE,):
                records = [measure_of(run, row, reading, name) for run in cell_runs]
                agreements = [record["agreement_with_truth"] for record in records]
                lines.append(f"| {kappa:g} | {row} | {name} | {formatted(mean_and_spread([r['mean_rank'] for r in records]), 2)} "
                             f"| {formatted(mean_and_spread([a['spearman'] for a in agreements]), 2)} "
                             f"| {formatted(mean_and_spread([a['top_agrees'] for a in agreements]), 2)} "
                             f"| {formatted(mean_and_spread([a['regret'] for a in agreements]), 3)} |")
    return lines


def agreement_sections(runs: list[dict]) -> list[str]:
    """Decision 9.162 (4): one agreement table per reading, and one for the sign-blind derivation."""
    lines: list[str] = []
    for reading in READINGS + (SIGN_BLIND,):
        name = "sign-blind derivation" if reading == SIGN_BLIND else f"reading {reading[0]}, {reading[1]}"
        primary = " (the primary reading)" if reading == PRIMARY_READING else ""
        lines += [f"", f"#### {name}{primary}", ""] + agreement_rows(runs, reading)
    return lines


def control_drive_rows(runs: list[dict]) -> list[str]:
    lines = ["| kappa | smallest planted drive | largest | sd across the modules within a compound, mean over compounds "
             "and worlds | each module's sources alone |", "|---" * 5 + "|"]
    for kappa in sorted({run["kappa"] for run in runs}):
        records = [run["negative_control_planted_drive"] for run in runs if run["kappa"] == kappa]
        lines.append(f"| {kappa:g} | {min(r['min'] for r in records):.3g} | {max(r['max'] for r in records):.3g} "
                     f"| {np.mean([r['sd_across_modules_mean'] for r in records]):.3g} | {records[0]['each_module_alone']:.4g} |")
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
             "a result says what the method does in these worlds, with the classes given, which validates the method "
             "and not the model. Relief is derived by route (b) of decision 9.131 as the "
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
             "## What test 1 is said to show", "",
             "As the owner ruled on 7 December 2026 (decision 9.162, \"5.6 correct\"): if relief works by opposing what "
             "induces, a model fitted to `induces` alone carries what is needed to tell which class a compound is for, in "
             "synthetic worlds built on that premise, with given classes. It does not show that relief works that way, "
             "that the method finds the classes, or that the modules are what makes it work.", "",
             "## What the rows establish", "",
             "What each kind of row can establish, by its design (recommendation 4 of the reading of 5 December 2026, "
             "`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md`; the rows were added as "
             "the owner ruled on 7 December 2026). This says what a row is able to show, not what its numbers show.", "",
             "- Targeting (the fitted links connect the right modules to the right constructs) is shown by the positive "
             "set, `one_module_each`, alone.",
             "- Direction (opposing a module, not merely moving it) is shown only by the pair: the relievers "
             "(`one_module_each`) and the reversed-sign compounds (`reversed_sign`), which the planted truth ranks last "
             "for their class. The sign-blind derivation, deliberately broken, is read beside the derivation as built: "
             "it reads the size of a compound's drive and not its direction, so it gives a reliever and its "
             "reversed-sign twin the same relief.",
             "- The negative control (`every_module_equally`) guards the statistic: its compounds are built with no "
             "reference to a class, so any derivation, right or wrong, should give chance on it; it cannot fail for a "
             "faulty derivation.",
             "- The module-free reading (`module_free`) is the comparator test 1 lacked: minus the sum of each training "
             "perturbation's centred label over the construct, weighted by the cosine of its field with the compound's, "
             "so that a compound relieves what the perturbations it is the opposite of induce; no modules and no head.",
             "- The potency-varied set (`potency_varied`) varies each reliever's dose by a factor of 0.1 to 10; at unequal "
             "doses the own reliever is not always the planted truth's first, so its agreement with the planted truth is "
             "reported beside the own rank.", "",
             "## Run", "",
             f"- World seeds {arguments.seeds}; coupling kappa {arguments.couplings}; {arguments.training_perturbations} "
             f"training and {arguments.test_perturbations} test perturbations; {arguments.num_nodes} nodes; head epochs "
             f"{arguments.head_epochs}; {len(runs)} worlds.",
             f"- {settings.num_symptoms} symptoms, {settings.symptoms_per_module} per module; "
             f"{PlantSettings().num_modules} classes and compounds of each set per world; relievers of "
             f"{settings.reliever_sources} sources at a matched dose (the first dose, searching up from zero, at which "
             f"the planted value of the module reaches minus its half-way value), the potency-varied set at that dose "
             f"times a factor in [{1 / settings.potency_factor_span:g}, "
             f"{settings.potency_factor_span:g}]; {settings.pooled_permutations} draws for the pooled null.",
             f"- {seconds:.0f} s with {arguments.workers} workers.",
             f"- Command: `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py {arguments.command_line}`", "",
             "What the run leaves out, so that no cap is silent:", ""]
    lines += [f"- {item}" for item in LEFT_OUT]
    lines += ["", "## Ruled on 7 December 2026", "",
              "Decision 9.162 records the owner's rulings of 7 December 2026 on the reading of 5 December 2026; built "
              "here, with what stays unruled:", ""]
    lines += [f"- {item}" for item in RULED_ON_7_DECEMBER]
    lines += ["", "## Choices the session made", "", "No ruling fixes these; each is the session's, for the owner to review.", ""]
    lines += [f"- {item}" for item in CHOICES]
    # decision 9.162 (4) (iii) and (iv): how to read the tables, and the first carried-over note of 5 December 2026
    worlds_per_coupling = len({run["seed"] for run in runs})
    below_the_sample_sd = 100.0 * (1.0 - math.sqrt((worlds_per_coupling - 1) / worlds_per_coupling)) \
        if worlds_per_coupling > 1 else 0.0
    lines += ["", "## Reading the tables", ""]
    lines += [f"- {item}" for item in READING_THE_TABLES]
    lines += [f"- A pooled p of {1 / (settings.pooled_permutations + 1):.0e} is 1 / {settings.pooled_permutations + 1:,}, "
              f"the smallest value {settings.pooled_permutations:,} draws can give, and an exact p of "
              f"{1 / math.factorial(8):.1e} is 1 / {math.factorial(8):,}, the smallest eight classes can give. Each "
              "says \"as extreme as this design can show\", not a measured tail.",
              f"- \"(sd)\" is the population standard deviation over the {worlds_per_coupling} worlds of a coupling "
              f"(`mean_and_spread`, `np.std` with no correction), about {below_the_sample_sd:.0f} per cent below the "
              "sample standard deviation."]
    lines += ["", f"## Differentiation, primary reading ({reading_key(PRIMARY_READING)})", "",
              "For each class, the rank of its own compound among the 8 by the row's relief (derived relief for the "
              "arms, the planted truth's and the module-free reading's for those rows; 1 the highest, ties "
              "averaged). Mean own rank: over the classes, then mean (sd) over worlds; chance is 4.5. Ranked first: "
              "classes whose own compound has the highest relief, mean over worlds. Normalised score: (8 - pooled mean "
              "rank) / 7, 1 when every own compound ranks first and 0.5 at chance. Pooled p: the pooled mean rank "
              f"against {settings.pooled_permutations} draws of an independent random assignment of relievers to "
              "classes in each world. Worlds with p <= 0.05: by the exact null of each world (all 8! assignments). "
              f"`{PLANTED_TRUTH}` is the planted truth (the planted noisy-OR's relief of a class's patient), a check of "
              "the classes and not of the method; `planted` is the derivation on the planted model, the method's ceiling; "
              "`every_module_equally` is the negative control, in which every compound is built the same way on every "
              "module and none for a class, so no compound belongs to one class more than another (the name says how it "
              "is built: the planted drive each gives a module is not equal, since each module's sources reach the others; "
              f"see below); `{MODULE_FREE}` is the module-free reading; `potency_varied` and `reversed_sign` are the "
              "relievers at a varied dose and with the sign reversed (for `reversed_sign` the planted truth ranks each "
              "compound last, 8).", ""]
    lines += primary_rows(runs, pooled)
    lines += ["", "## Direction: relievers and reversed-sign compounds", "",
              "Pooled mean own rank (pooled p) of the relievers, the reversed-sign compounds and the negative control, for "
              "the derivation as built (primary reading) and the sign-blind derivation, deliberately broken, which gives a "
              "compound and its reversed-sign twin the same relief; with the planted truth and the module-free reading.", ""]
    lines += direction_rows(runs, pooled)
    lines += ["", "## Agreement with the planted truth", "",
              "For each class, the Spearman correlation over the 8 compounds between the class's relief "
              "and the planted truth's relief of the same compounds, mean over classes (classes where either row is "
              "constant left out), then mean (sd) over worlds; the share of classes whose highest-relief compound is "
              "among the truth's highest, mean (sd) over worlds; and the regret, the truth's best relief of a class "
              "minus the truth's relief of the row's own top compound, mean over classes and then over worlds, so 0 "
              "says the row's first choice is as good as the truth's. Beside the mean own rank, for the relievers at "
              "the matched dose and at the varied dose. The planted truth's own row is 1 by construction and its "
              "regret 0. Decision 9.162 (4) puts a table here for every reading and for the sign-blind derivation, "
              "not for the primary reading alone: the share says how often a row picks the truth's best, the regret "
              "what it gives up when it does not.", ""]
    lines += agreement_sections(runs)
    lines += ["", "## The negative control's planted drive", "",
              "The planted drive of a control compound on a module, over the worlds of a coupling: each module's three "
              "sources alone give it the last column's value; added together, the modules' sources reach each other's "
              "modules.", ""]
    lines += control_drive_rows(runs)
    lines += ["", "## Every reading", "",
              "Pooled mean own rank (pooled p) of each reading of the derivation, construct weighting / opposition.", ""]
    lines += reading_rows(runs, pooled)
    lines += ["", "## The induces fit", "",
              "Test AUROC per symptom, mean over symptoms, then mean (sd) over worlds, beside the planted probability's "
              "(the ceiling the labels allow); and the grown modules: how many, and how many of the 8 planted modules "
              "have a best match of Jaccard at least 0.5.", ""]
    lines += fit_rows(runs)
    lines += ["", "## Per-class rank of the own compound, primary reading", "",
              "One row per world: the rank of each class's own compound among the 8 by the row's relief (1 the "
              "highest), the world's mean and its exact p over all 8! assignments.", ""]
    for kappa in sorted({run["kappa"] for run in runs}):
        for row in (PLANTED_TRUTH,) + ARMS + (MODULE_FREE,):
            for name in RELIEVER_SETS:
                lines += [f"### kappa {kappa:g}, {row}, {name}", ""]
                lines += per_class_rows(runs, kappa, row, name)
                lines.append("")
    return "\n".join(lines) + "\n"


def pooled_results(runs: list[dict], settings: TreatmentSettings) -> dict:
    """pooled_key -> pooled_differentiation over the worlds of one coupling, each on a stream of its own. The cells and
    compound sets of 5 December 2026 come first in their old order, so that each keeps the stream it had; those added
    on 7 December 2026 (the module-free reading, the sign-blind derivation, the potency-varied and reversed-sign sets)
    follow."""
    pooled = {}
    cells = ([(PLANTED_TRUTH, PRIMARY_READING)] + [(arm, reading) for arm in ARMS for reading in READINGS]
             + [(MODULE_FREE, PRIMARY_READING)] + [(arm, SIGN_BLIND) for arm in ARMS])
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
        "left_out": LEFT_OUT, "ruled_on_7_december_2026": RULED_ON_7_DECEMBER, "choices": CHOICES,
        "pooled": [{"kappa": kappa, "row": row, "reading": reading, "relievers": name, **summary}
                   for (kappa, row, reading, name), summary in pooled.items()],
        "runs": runs}, indent=1) + "\n")


if __name__ == "__main__":
    main()
