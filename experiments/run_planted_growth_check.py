"""Planted check of the growth rule of re-formed modules (decision 9.161, checking 9.158 (8) to (10)).

The owner, 3 December 2026: "Add a planted check of the growth rule"; on the design, "Q1 yes, Q2 fixed profiles is
fine". No growth code exists in the model, so this script carries its own reference implementation of 9.158 (8) to
(10), with 9.150's reach rule and the exclusion of entry nodes applied to the candidates, and runs it in two kinds of
synthetic world in which the modules are known. Nothing here is measured on the project's graph or labels (9.160 (5),
9.161 (f)): a result says what the rule does in these worlds, not what it does on v5. Interpreting the numbers for
9.158 or 9.161 is a research step for a Fable pass (CLAUDE.md, "Models") and is not done here.

The growth rule as implemented (grow_module, grow_modules):
  - A node's profile is its response over the n profile columns. In World 2 the columns are the training
    perturbations (9.158 (4)) and the response is the propagated response h, absolute values not taken, before any
    scaling (the representation the session recommended while it was 9.158's open item; the owner ruled it on 25
    December 2026, 9.158 (20); (3)'s threshold also reads it).
  - Similarity is the absolute cosine between a candidate's profile and the module's centroid (9.158 (8)). The
    centroid is the mean of the members' profiles after each member is flipped to agree in sign with it: a member's
    sign is that of the inner product of its profile with the centroid, 0 counting as +1, and the centroid is formed
    again from the flipped profiles, repeated until no sign changes (at most FLIP_PASS_LIMIT passes) after every
    admission. The seed's sign is +1.
  - A module grows from its seed one connected node at a time: at each step the candidate adjacent to the module with
    the largest similarity joins, while s^2 >= 1 - N^(-2/n), N the number of candidate nodes (9.158 (9), (10)). Ties
    go to the lowest node index. Every seed grows on its own over all candidates, so two modules can share nodes and
    the number of modules is what the seeds and the floor leave; a module that admits no node is a one-node module
    and is kept. Modules with identical member sets are kept once.
  - Candidates are the nodes that the reach rule of 9.150 admits (at least two distinct training seed nodes reach
    the node, counted along the graph's edges within the propagation's R hops, since the truncated response is
    exactly zero beyond them) and that are not entry nodes; these worlds have no entry nodes, and the exclusion is the
    `entry_nodes` argument of candidate_nodes. World 1 has no perturbation sources, so every node is a candidate there.
    A node that is not a candidate is never a seed or a member, and growth does not pass through it.
  - Modules are formed once, from fixed profiles (9.161 (e)).

Arms for what 9.158 left open when the check was built (9.161 (d)). Since 4 December 2026 two of those questions are
ruled, so on them this script and its page are history: 9.161 (g) adopts the correction for correlated columns in an
adaptive form, removing principal components one at a time while the ratio it defines is above 1.25 and keeping the
floor at n, which no arm below implements (`effective_n` replaces n, and `shared_factor` removes a fixed number of
components); and 9.161 (h) drops 9.158's pruning, the `description_length` arm. On 25 December 2026 the owner ruled
the seeds as well, at similarity maxima (9.158 (22)), which neither `seeds` arm below implements.
  seeds: `local_peaks`, the candidates whose profile norm exceeds every candidate neighbour's (9.158's proposal of 30
    November 2026, which the ruling of 25 December 2026 replaced), or `every_node`, every candidate a seed;
    duplicates are removed in both.
  floor: `n`, the floor with n the number of profile columns as ruled in (10), or `effective_n`, with n replaced by
    the participation ratio (sum lambda)^2 / sum lambda^2 of the eigenvalues lambda of the columns' correlation matrix,
    the correlation taken across the candidate nodes; it equals n for uncorrelated columns and the number of
    independent columns for duplicated ones (the correction for correlated columns that (10) leaves open).
  admission (World 1 only; World 2 uses `centroid`): how a candidate's similarity to a module is measured, added on
    3 December 2026 as alternatives to the effective-n floor for the floor's failure under correlated columns.
    `centroid` is 9.158 (8). `shared_factor` measures the same |cosine| to the centroid, but after the top
    settings.latent_column_factors principal components of the candidate profiles are projected out of every profile
    (admission_profiles): the rule's own estimate of the shared latent column factors World 1 mixes into every column
    at weight sqrt(column_correlation); the true factors are not given to the rule, and at correlation 0 nothing
    shared exists so it removes that many highest-variance directions instead. `min_to_members` (the owner's more
    restrictive idea) admits the frontier node whose smallest |cosine| with any current member is largest while that
    squared minimum reaches the floor, rather than its |cosine| with the centroid (grow_module_min_to_members). Both
    keep the floor arm's floor and are grown for the `local_peaks` seed arm only (the comparison they serve, and a
    guard on the World 1 cost); `centroid` keeps every seed arm.
  pruning (World 2 only): `none`, or `description_length`, 9.158's proposal: with the head below fitted on the
    grown modules, each module's gain is the bits it uniquely adds to the training labels' likelihood, computed
    exactly by removing its factor from the noisy-OR product; its cost is log2 N bits per member plus (1/2) log2 P
    bits per nonzero link, P the number of training perturbations; the module whose gain less cost is lowest is
    removed if that is below zero, the gains are recomputed with the remaining modules at the same fitted parameters,
    and so on until none falls below. The head is then fitted again on the modules that remain. A sigmoid link is
    never exactly zero, so a link counts as nonzero when its fitted value exceeds LINK_OPEN_THRESHOLD.

The ratio rule, the follow-up of 9.161 (g) (added 5 December 2026; RatioRule, ratio_sequence, ratio_rule_decision,
grow_ratio_rule_arms). (g) adopts a correction of (10) keyed to R, the median over pairs of candidate nodes of the
squared cosine of their profiles divided by the median independent profiles of n columns would give (the median of
Beta(1/2, (n - 1)/2)), and leaves to a follow-up "a rule doing both (remove while that brings the ratio to the
threshold, otherwise use n over the ratio)", to be built and tested as an arm with its threshold. As built: R_0 is
measured on the candidate profiles; R_k after the first k principal components of the mean-centred unit-length
candidate profiles are projected out of every profile, with n - k reference columns, for k up to the largest removal
(capped at n - 2). Within the threshold at R_0 nothing is removed and (10) is unchanged; otherwise the first k with
R_k at or below the threshold is removed and growth runs on the residual with the floor at n (the half (g) adopted);
where removal does not bring R to the threshold the rule falls back (`n_over_ratio`) to removing nothing with the
floor computed for n / R_0 columns. How the rule tells that removal does not bring R to the threshold is the
`near_copy_test`: `limit` (no R_k within the largest removal reaches it) or `no_decrease` (also at the first removal
that does not lower R). `remove_to_limit` is (g) as adopted, with no second half: where the threshold is never reached
it removes the largest removal with the floor at n; it runs as the reference. Growth under the rule is the centroid
admission of (8) on the residual, with seeds taken from it, for each seed arm; in World 2 the rule's modules are read
by the head beside a random-group control of their own sizes, and are not pruned (9.161 (h) dropped the pruning); on
each bootstrap resample the rule is decided again from that resample's own R. The thresholds, the tests and the
largest removal run are those row 9.161 or the 4 December 2026 Fable reading proposes (RATIO_THRESHOLDS,
NEAR_COPY_TESTS, ADOPTED_RATIO_THRESHOLDS, LARGEST_REMOVAL); none is picked here.

World 1, co-moving by construction (9.161 (a)). The graph is the signed ring with shortcuts of
experiments/run_planted_module_readout_test.py (ring_with_shortcuts at its WorldSettings, 600 nodes; the edge signs
are not used). Eight planted modules of ten members are grown along edges from random seeds by adding a random
neighbour; modules 0 and 1 share one node, as do modules 2 and 3, and the modules are otherwise disjoint. A member of
module k has the profile sign_i a_i d_k + sigma e_i, d_k the module's driver (n standard normal entries), a_i drawn
uniformly from 0.5 to 1.5, sign_i +1 or -1 with probability 1/2 each, redrawn until each module holds both signs, and
e_i standard normal noise; a shared node carries both modules' terms, each with its own sign and amplitude.
Background nodes are noise alone, sigma e_i. Column correlation c: the profiles are formed on n + L columns, L = 5,
and the n columns used are sqrt(1 - c) times the first n plus sqrt(c) times the last L mixed by a random L x n matrix
with unit-norm columns, so that every column keeps its variance and the columns share L latent factors (c = 0 leaves
them independent). The graph and the planted modules depend on the world seed alone, so a seed's settings differ only
in their profiles. Swept: sigma, n and c.

Near-copy worlds (copied_columns_world, added 5 December 2026 for the ratio rule): World 1 built with n / r distinct
columns, each then repeated r times in blocks, the construction of the 4 December 2026 reading's section 1.6 (exact
repeats; COPIES, COPY_COLUMNS). They run the centroid admission with the floor arms, the ratio rule, and, as a
reference, the centroid growth on the distinct columns alone with the floor at n / r (no resamples); swept like World
1 over sigma and c, at the n of COPY_COLUMNS. Their records are kept apart from World 1's (world1_copy_runs).

World 2, co-movement from propagation (9.161 (b)). The same graph with its signed edges; eight planted modules of ten
members, planted as in World 1; the edges inside a planted module carry their gain multiplied by a coupling factor
kappa (kappa = 1 is the uncoupled copy, the same world with no extra coupling). The field of a perturbation is
build_world's truncated linear response h = sum over t = 0..R of (g A)^t u (truncated_linear_response), from three
signed sources with lognormal sizes, so a node more than R = 5 hops from every source has h exactly 0 and is not
reached (|h| > 1e-10, 9.158 (3)). At kappa > 1 the gain g is scaled down so that the propagation matrix's spectral
radius equals that of the same world at kappa = 1, so the coupling changes the shape of the propagation and not its
overall gain. Labels, in the head's own form on every row with no reach step (9.160 (11)): one symptom per planted
module; the module's planted value is the mean over its reached members of sign_i x_i, x = sign(h) log(1 + |h| / s)
the scaled response at build_world's scale s, sign_i the flip of (8) on the true members' profiles over the full
largest training set, so that the signs and the labels are fixed for a world and every training size reads the same
planted probability (not the first P columns, which moved both between P 300 and P 1000; the 3 December 2026 reading's
fault 3); its activation is sigmoid(alpha z + beta) with beta = logit(0.05), so that a module whose members do not
move is off, and alpha = -beta / q90, q90 the 90th percentile of z over every row of the world, so that the activation
is 1/2 there; the symptom's probability is 1 - (1 - 0.05)(1 - 0.9 a), build_world's leak and link; labels are drawn
from it. The rows are the first P training perturbations and 1000 test perturbations shared by every training size.
Swept: kappa and P.

The head of World 2's downstream comparison, the same for every module set: each module's value is the mean over its
reached members of sign_i x_i with the signs the module carries (the grown modules' from their growth; the true
modules' the planted signs, the flip of (8) on the full largest training set as above, so at a smaller P they read
training columns the head is not fitted on; the random groups' from the flip of (8) on the P training profiles; each
flip started at the member with the largest profile norm); divided by its root mean square over the training rows, so that the scale is in those units;
through a scale and a bias per module (started at 1 and 0) and a sigmoid; into a noisy-OR with
a sigmoid link per module and symptom, started at the built head's initial link logit (-3), and a leak per symptom,
started at the symptom's training base rate. Fitted by full-batch Adam at 0.05 on the mean binary cross-entropy of
the training perturbations, PlantSettings.head_epochs epochs (300); scored by the test AUROC per symptom, beside the planted
probability's AUROC (the ceiling the labels allow). The three module sets: the grown modules (each arm), the true
modules, and random connected groups of candidate nodes with the same sizes as the arm's modules (9.158's control).

Measured (9.161 (c)), for each world and arm: for each planted module, the grown module with the largest Jaccard
index (ties to the first grown) and that index, its precision (the share of its members that are planted members)
and recall (the share of the planted members it holds), and the sign agreement of the planted members it holds, the
share whose grown sign matches the planted sign up to one sign for the whole module (reported only where it holds at
least two); the number of grown modules, of them those with at least two members; the number of planted modules
recovered (whose best match clears MATCHED_JACCARD, at most num_modules) and, kept separate, the number of grown
modules matched to some planted module (Jaccard at least MATCHED_JACCARD, which can exceed num_modules when several
grown modules match one planted module); the spurious ones (holding no planted member), in all and with at least two
members; for each pair of planted modules sharing a node, whether the node is in both modules' best matches; and the
agreement across PlantSettings.resamples bootstrap resamples (5) of the columns (drawn with replacement; in World 2 the reach rule and
N are recomputed on the resampled perturbations): over each ordered pair of resamples, the mean over one resample's
modules of at least two members of the largest Jaccard index with the other's modules of at least two members, and,
for each planted module, the Jaccard index between its best matches in the two resamples. World 2 adds the AUROC
above, the number of modules pruning keeps, how many of the true modules the pruning keeps when it is applied to the
head fitted on them (a control), and descriptions of the world: the candidates, the nodes the reach rule
excludes, the effective n, the floors, the spectral radius and the gain's scaling, how often a planted module is
reached, and the mean absolute cosine between the training profiles of adjacent members of a planted module against
that between a member and an adjacent non-member. The ratio rule's arms get the same measures (in World 2 with the
AUROC, without the pruning), and its decisions are recorded on each world and each resample: R_0 ... R_K, the
components removed, the floor's column count and the branch taken.

Writes docs/generated/planted_growth_check.md and .json. Run from the repository root:
  PYTHONPATH=. python experiments/run_planted_growth_check.py --workers 4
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
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.special import expit
from scipy.stats import beta as beta_distribution
from sklearn.metrics import roc_auc_score
from torch import nn

from experiments.run_planted_head_checks import BUILT_INITIAL_LINK_LOGIT, formatted, jaccard, mean_and_spread
from experiments.run_planted_module_readout_test import (
    REACHED_THRESHOLD,
    WorldSettings,
    ring_with_shortcuts,
    truncated_linear_response,
)

SEED_ARMS = ("local_peaks", "every_node")
FLOOR_ARMS = ("n", "effective_n")
# How a candidate's similarity to a module is measured at admission (9.161 (d) leaves this open; the two added on
# 3 December 2026 are the owner's and the reading's suggestions for the floor's failure under correlated columns):
#   centroid: |cosine| with the module's flipped centroid, 9.158 (8) (also used for shared_factor, on residual profiles).
#   shared_factor: the centroid rule on profiles with the top latent column factors projected out (see admission_profiles).
#   min_to_members: the frontier node whose smallest |cosine| with any current member is largest joins, while that
#     squared minimum >= the floor (more restrictive than the centroid; see grow_module_min_to_members).
ADMISSION_ARMS = ("centroid", "shared_factor", "min_to_members")
PRUNING_ARMS = ("none", "description_length")
# The follow-up of 9.161 (g), the ratio rule (RatioRule, ratio_rule_decision). Each choice open on 5 December 2026 is
# a parameter; the values the page runs are those row 9.161 or the 4 December 2026 Fable reading proposes, and none
# is picked here. Ruled on 25 December 2026 (9.161): the `no_decrease` test is dropped and 1.25 is kept;
# `no_decrease` stays below as an arm the page of 5 December 2026 ran, until the check is changed:
#   NEAR_COPY_TESTS: how the rule tells that removal does not bring R to the threshold (see ratio_rule_decision).
#   RATIO_FALLBACKS: n_over_ratio is the follow-up's second half; remove_to_limit is 9.161 (g) as adopted, the reference.
NEAR_COPY_TESTS = ("limit", "no_decrease")
RATIO_FALLBACKS = ("n_over_ratio", "remove_to_limit")
RATIO_THRESHOLDS = (1.25, 1.15)  # 1.25: row 9.161 (g); 1.15: the reading's check on sensitivity (its section 1.5)
ADOPTED_RATIO_THRESHOLDS = (1.25,)  # the threshold (g) adopted, at which its removal-only rule runs as the reference
LARGEST_REMOVAL = 12  # K_MAX of the reading's probe: at most this many components are removed
COPY_COLUMNS = (100, 300, 1000)  # near-copy worlds: n, each of n / r distinct columns repeated r times
COPIES = (4,)  # r: the reading's near-copy world repeated each of 75 distinct columns 4 times (n = 300)
MINIMUM_REACH = 2  # decision 9.150: a node fewer than two training seed nodes reach is never a member
FLIP_PASS_LIMIT = 50  # the flip of (8) is repeated to a fixed point; a module that reaches this limit is counted
GRAM_REFRESH = 32  # grow_module recomputes its running inner products from the Gram matrix every this many admissions
MATCHED_JACCARD = 0.5  # a grown module is "matched" when its Jaccard index with some planted module is at least this
LINK_OPEN_THRESHOLD = 0.5  # a sigmoid link counts as nonzero in the pruning cost above this value
PROBABILITY_FLOOR = 1e-6
SMALLEST_HALF_WAY = 1e-6  # World 2: the planted value at which the activation is 1/2 is at least this
# separate random streams, so that a world's graph and modules depend on its seed alone and every setting of a seed
# shares them
GRAPH_STREAM, PROFILE_STREAM, SOURCE_STREAM, LABEL_STREAM, RESAMPLE_STREAM, RANDOM_GROUP_STREAM = (
    21_000, 22_000, 23_000, 24_000, 25_000, 26_000)
RATIO_GROUP_STREAM = 27_000  # the random-group control of the ratio rule's World 2 arms, apart from the other arms'


@dataclass(frozen=True)
class PlantSettings:
    num_modules: int = 8
    members_per_module: int = 10
    shared_pairs: int = 2  # modules 0 and 1 share one node, modules 2 and 3 another, ...
    smallest_amplitude: float = 0.5
    largest_amplitude: float = 1.5
    latent_column_factors: int = 5
    planted_off_activation: float = 0.05  # World 2: a module whose members do not move (z = 0) has this activation
    planted_half_quantile: float = 0.9  # World 2: the activation is 1/2 at this quantile of z over every row
    resamples: int = 5
    head_epochs: int = 300
    head_learning_rate: float = 0.05


# ---------------------------------------------------------------------------------------------------------------------
# The growth rule of 9.158 (8) to (10)
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class GrownModule:
    members: tuple[int, ...]  # in order of admission, the seed first
    signs: tuple[int, ...]  # +1 or -1 after the last flip, aligned with members
    seed: int
    admitted_similarity: tuple[float, ...]  # |cosine| with the centroid at each admission after the seed
    flip_limit_reached: bool


def similarity_floor(num_candidates: int, num_columns: float) -> float:
    """The smallest s^2 at which a candidate joins, 9.158 (10): 1 - N^(-2/n) for N candidate nodes and n columns."""
    if num_candidates < 1 or num_columns <= 0:
        raise ValueError("the floor needs at least one candidate and a positive number of columns")
    return 1.0 - num_candidates ** (-2.0 / num_columns)


def participation_ratio(profiles: np.ndarray) -> float:
    """(sum lambda)^2 / sum lambda^2 for the eigenvalues lambda of the correlation matrix of the columns of profiles
    [nodes, columns], the correlation taken across the rows. Columns that are constant across the rows are left out.
    sum lambda is the trace and sum lambda^2 the squared Frobenius norm, so no eigendecomposition is needed."""
    centred = profiles - profiles.mean(axis=0)
    spread = centred.std(axis=0)
    kept = spread > 0
    standardised = centred[:, kept] / spread[kept]
    if standardised.shape[1] == 0:
        return 0.0
    rows = standardised.shape[0]
    if standardised.shape[1] <= rows:
        correlation = standardised.T @ standardised / rows
        squared_norm = float((correlation ** 2).sum())
    else:  # the same Frobenius norm through the smaller Gram matrix of the rows
        gram = standardised @ standardised.T / rows
        squared_norm = float((gram ** 2).sum())
    trace = float(standardised.shape[1])
    return trace * trace / squared_norm


def neighbour_lists(adjacency: np.ndarray) -> list[np.ndarray]:
    is_edge = adjacency != 0
    return [np.flatnonzero(row) for row in is_edge]


def candidate_nodes(num_nodes: int, reach_count: np.ndarray | None = None, minimum_reach: int = MINIMUM_REACH,
                    entry_nodes: np.ndarray | None = None) -> np.ndarray:
    """[N] bool: a node may be a seed or a member when at least minimum_reach distinct training seed nodes reach it
    (9.150; reach_count None means every node is reached, as in World 1) and it is not an entry node."""
    candidates = np.ones(num_nodes, dtype=bool)
    if reach_count is not None:
        candidates &= reach_count >= minimum_reach
    if entry_nodes is not None:
        candidates &= ~entry_nodes
    return candidates


def reach_counts(adjacency: np.ndarray, source_nodes: np.ndarray, hops: int) -> np.ndarray:
    """[N]: for each node, the number of distinct source nodes within `hops` edges of it, ignoring signs and gains
    (9.150's route reach, an upper bound on what a field can change; here the truncated response is exactly zero
    beyond `hops`)."""
    distinct = np.unique(source_nodes)
    if distinct.size == 0:
        return np.zeros(adjacency.shape[0], dtype=int)
    distance = shortest_path(csr_matrix((adjacency != 0).astype(float)), unweighted=True, directed=False, indices=distinct)
    return (distance <= hops).sum(axis=0).astype(int)


def flip_to_fixed_point(member_profiles: np.ndarray, signed_sum: np.ndarray, signs: np.ndarray) -> tuple[np.ndarray, np.ndarray, bool]:
    """9.158 (8): each member is flipped to agree in sign with the centroid (0 counting as +1) and the centroid is formed
    again from the flipped profiles, until no sign changes. signed_sum is m times the centroid (the cosine does not
    see the factor). Returns the signs, the signed sum and whether FLIP_PASS_LIMIT was reached."""
    for _ in range(FLIP_PASS_LIMIT):
        new_signs = np.where(member_profiles @ signed_sum >= 0, 1.0, -1.0)
        if np.array_equal(new_signs, signs):
            return signs, signed_sum, False
        signs = new_signs
        signed_sum = signs @ member_profiles
    return signs, signed_sum, True


def grow_module(seed: int, gram: np.ndarray, norms: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray,
                floor_s2: float) -> GrownModule:
    """One module grown from `seed` by 9.158 (8) to (10); see the module docstring.

    The arithmetic runs on the Gram matrix of the profiles, gram = profiles profiles^T, so a step costs O(N) and not
    O(m n): `dot` holds every node's inner product with the signed sum of the members' profiles (m times the centroid,
    which the cosine does not see) and `norm2` that sum's squared norm, both updated as a member joins or flips, and
    both recomputed from the Gram matrix every GRAM_REFRESH admissions so that rounding does not accumulate.
    tests/test_planted_growth_check.py checks this against a direct implementation on the profiles themselves."""
    num_nodes = gram.shape[0]
    in_module = np.zeros(num_nodes, dtype=bool)
    frontier = np.zeros(num_nodes, dtype=bool)
    members, admitted = [seed], []
    in_module[seed] = True
    signs = np.ones(1)
    dot = gram[:, seed].copy()
    norm2 = float(gram[seed, seed])
    adjacent = neighbours[seed]
    frontier[adjacent[candidates[adjacent]]] = True
    limit_reached = False
    while True:
        frontier_nodes = np.flatnonzero(frontier)
        if frontier_nodes.size == 0 or norm2 <= 0.0:
            break
        denominator = norms[frontier_nodes] * math.sqrt(norm2)
        similarity = np.where(denominator > 0, np.abs(dot[frontier_nodes]) / np.where(denominator > 0, denominator, 1.0), 0.0)
        best = int(np.argmax(similarity))  # frontier_nodes is sorted, so a tie goes to the lowest node index
        if similarity[best] ** 2 < floor_s2:
            break
        node = int(frontier_nodes[best])
        new_sign = 1.0 if dot[node] >= 0 else -1.0
        norm2 += 2.0 * new_sign * dot[node] + gram[node, node]
        dot += new_sign * gram[:, node]
        members.append(node)
        admitted.append(float(similarity[best]))
        signs = np.append(signs, new_sign)
        in_module[node] = True
        frontier[node] = False
        adjacent = neighbours[node]
        frontier[adjacent[candidates[adjacent] & ~in_module[adjacent]]] = True
        member_index = np.asarray(members)
        # (8): every member flipped to agree with the centroid, the centroid formed again, until no sign changes
        for _ in range(FLIP_PASS_LIMIT):
            wanted = np.where(dot[member_index] >= 0, 1.0, -1.0)
            changed = wanted != signs
            if not changed.any():
                break
            flipped, old = member_index[changed], signs[changed]
            norm2 += -4.0 * float(old @ dot[flipped]) + 4.0 * float(old @ gram[np.ix_(flipped, flipped)] @ old)
            dot -= 2.0 * (gram[:, flipped] @ old)
            signs = wanted
        else:
            limit_reached = True
        if len(admitted) % GRAM_REFRESH == 0:
            dot = gram[:, member_index] @ signs
            norm2 = float(signs @ gram[np.ix_(member_index, member_index)] @ signs)
    return GrownModule(tuple(members), tuple(int(sign) for sign in signs), seed, tuple(admitted), limit_reached)


def local_peak_seeds(profiles: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray) -> np.ndarray:
    """The candidates whose profile norm exceeds every candidate neighbour's, strictly (9.158's proposal of 30 November
    2026, which the ruling of 25 December 2026 replaced); a candidate with no candidate neighbour is a seed."""
    norms = np.linalg.norm(profiles, axis=1)
    seeds = []
    for node in np.flatnonzero(candidates):
        adjacent = neighbours[node][candidates[neighbours[node]]]
        if adjacent.size == 0 or norms[node] > norms[adjacent].max():
            seeds.append(int(node))
    return np.asarray(seeds, dtype=int)


def growth_seeds(seed_arm: str, profiles: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray) -> np.ndarray:
    if seed_arm == "local_peaks":
        return local_peak_seeds(profiles, neighbours, candidates)
    if seed_arm == "every_node":
        return np.flatnonzero(candidates)
    raise ValueError(f"unknown seed arm {seed_arm!r}")


def grow_module_min_to_members(seed: int, gram: np.ndarray, norms: np.ndarray, neighbours: list[np.ndarray],
                               candidates: np.ndarray, floor_s2: float) -> GrownModule:
    """The `min_to_members` admission arm (the owner's more restrictive variant of 9.158 (8) to (10)): a module grows
    from its seed one connected candidate at a time, but a node's admission is judged by its MINIMUM |cosine| with the
    current members, not by its |cosine| with the centroid. At each step the frontier candidate whose smallest |cosine|
    with any current member is largest joins, while that minimum squared reaches the floor; ties go to the lowest node
    index, and growth stays connected and inside the candidates exactly as grow_module does. The signs this returns are
    the flip of (8) on the final members (grow_modules fills them for the sign-agreement measure); they play no part in
    admission here.

    `min_to_members[node]` holds every node's running minimum |cosine| with the members admitted so far; a member's
    |cosine| with the whole graph is taken once as it joins and folded into the minimum, so a step is O(N) and the
    module O(N m), not O(N m^2)."""
    num_nodes = gram.shape[0]
    in_module = np.zeros(num_nodes, dtype=bool)
    frontier = np.zeros(num_nodes, dtype=bool)
    members, admitted = [seed], []
    in_module[seed] = True

    def absolute_cosine_with(node: int) -> np.ndarray:
        denominator = norms * norms[node]
        return np.where(denominator > 0, np.abs(gram[:, node]) / np.where(denominator > 0, denominator, 1.0), 0.0)

    min_to_members = absolute_cosine_with(seed)  # [N]: min over members of |cosine|, updated as each member joins
    adjacent = neighbours[seed]
    frontier[adjacent[candidates[adjacent]]] = True
    while True:
        frontier_nodes = np.flatnonzero(frontier)
        if frontier_nodes.size == 0:
            break
        best = int(frontier_nodes[np.argmax(min_to_members[frontier_nodes])])  # a tie goes to the lowest node index
        if min_to_members[best] ** 2 < floor_s2:
            break
        members.append(best)
        admitted.append(float(min_to_members[best]))
        in_module[best] = True
        frontier[best] = False
        min_to_members = np.minimum(min_to_members, absolute_cosine_with(best))
        adjacent = neighbours[best]
        frontier[adjacent[candidates[adjacent] & ~in_module[adjacent]]] = True
    return GrownModule(tuple(members), tuple(1 for _ in members), seed, tuple(admitted), False)


def grow_modules(profiles: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray, seeds: np.ndarray,
                 floor_s2: float, admission: str = "centroid") -> tuple[list[GrownModule], list[int]]:
    """Every seed grown on its own; modules with identical member sets kept once, the first seed's. Returns the modules
    and, for each, the number of seeds that grew it. The admission arm is `centroid` (9.158 (8); also used for
    `shared_factor`, whose residual profiles the caller passes in) or `min_to_members` (grow_module_min_to_members);
    for `min_to_members` the member signs are the flip of (8) on the final profiles."""
    gram = profiles @ profiles.T
    norms = np.sqrt(np.clip(np.diag(gram), 0.0, None))
    modules, multiplicity, index_of = [], [], {}
    for seed in seeds:
        if not candidates[seed]:
            raise ValueError(f"seed {seed} is not a candidate")
        if admission == "min_to_members":
            module = grow_module_min_to_members(int(seed), gram, norms, neighbours, candidates, floor_s2)
            member_index = np.asarray(module.members, dtype=int)
            module = replace(module, signs=tuple(int(sign) for sign in flip_signs_from_largest(profiles, member_index)))
        else:  # centroid and shared_factor (the latter on residual profiles passed in by the caller)
            module = grow_module(int(seed), gram, norms, neighbours, candidates, floor_s2)
        key = frozenset(module.members)
        if key in index_of:
            multiplicity[index_of[key]] += 1
        else:
            index_of[key] = len(modules)
            modules.append(module)
            multiplicity.append(1)
    return modules, multiplicity


def flip_signs_from_largest(profiles: np.ndarray, members: np.ndarray) -> np.ndarray:
    """The signs of (8) for a given member set: the centroid starts at the member with the largest profile norm and the
    flip is repeated to a fixed point. Used for the true modules and the random groups, which are not grown."""
    member_profiles = profiles[members]
    start = int(np.argmax(np.linalg.norm(member_profiles, axis=1)))
    signed_sum = member_profiles[start].copy()
    signs = np.where(member_profiles @ signed_sum >= 0, 1.0, -1.0)
    signs, _, _ = flip_to_fixed_point(member_profiles, signs @ member_profiles, signs)
    return signs.astype(int)


def admission_profiles(profiles: np.ndarray, candidates: np.ndarray, admission: str, num_shared_factors: int) -> np.ndarray:
    """The profiles growth measures similarity on under an admission arm. For `centroid` and `min_to_members` these are
    the profiles themselves; for `shared_factor` they are the residual after the top `num_shared_factors` principal
    directions of the candidate nodes' profiles (in column space) are projected out of every node's profile.

    Exactly what is projected out: the top principal components of the candidate profiles, the rule's own estimate of
    the shared latent column factors. In World 1 these factors are known - the L = settings.latent_column_factors
    directions the world mixes into every column at weight sqrt(column_correlation), shared by every node, background
    nodes included - but the rule is not given them, so it estimates them from the data as the highest-variance
    directions of the candidate profiles; at correlation 0 there are no shared factors and this removes the L
    highest-variance (mostly noise/driver) directions instead. The components come from the mean-centred candidate
    profiles (so the mean is not mistaken for a factor) and are projected out of the raw profiles the cosine reads."""
    if admission != "shared_factor" or num_shared_factors <= 0:
        return profiles
    rows = profiles[candidates]
    centred = rows - rows.mean(axis=0)
    components = min(num_shared_factors, centred.shape[0] - 1, centred.shape[1])
    if components <= 0:
        return profiles
    _, _, right = np.linalg.svd(centred, full_matrices=False)
    basis = right[:components]  # [components, columns], orthonormal rows spanning the estimated shared-factor subspace
    return profiles - (profiles @ basis.T) @ basis


def is_connected(members: tuple[int, ...] | np.ndarray, neighbours: list[np.ndarray]) -> bool:
    member_set = set(int(node) for node in members)
    start = next(iter(member_set))
    seen, stack = {start}, [start]
    while stack:
        for adjacent in neighbours[stack.pop()]:
            adjacent = int(adjacent)
            if adjacent in member_set and adjacent not in seen:
                seen.add(adjacent)
                stack.append(adjacent)
    return seen == member_set


# ---------------------------------------------------------------------------------------------------------------------
# The follow-up of 9.161 (g): the ratio rule
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class RatioRule:
    """One setting of the ratio rule (see the module docstring and ratio_rule_decision). threshold: R at or below it
    counts as "unrelated nodes look unrelated". near_copy_test: how the rule tells that removal does not bring R to the
    threshold, `limit` (no R_k <= threshold within largest_removal removals) or `no_decrease` (also at the first removal
    that does not lower R). fallback: what it does then, `n_over_ratio` (remove nothing, the floor's column count n / R_0:
    the follow-up's rule) or `remove_to_limit` (keep removing to largest_removal with the floor at n: 9.161 (g) as
    adopted, which has no second half; only with the `limit` test)."""
    threshold: float
    near_copy_test: str = "limit"
    fallback: str = "n_over_ratio"
    largest_removal: int = LARGEST_REMOVAL

    def __post_init__(self) -> None:
        if self.near_copy_test not in NEAR_COPY_TESTS:
            raise ValueError(f"unknown near-copy test {self.near_copy_test!r}")
        if self.fallback not in RATIO_FALLBACKS:
            raise ValueError(f"unknown fallback {self.fallback!r}")
        if self.fallback == "remove_to_limit" and self.near_copy_test != "limit":
            raise ValueError("remove_to_limit is 9.161 (g) as adopted, which has no near-copy test; use the limit test")
        if self.threshold < 1.0 or self.largest_removal < 0:
            raise ValueError("the threshold is at least 1 and the largest removal is not negative")

    @property
    def name(self) -> str:
        if self.fallback == "remove_to_limit":
            return f"remove_to_limit, threshold {self.threshold:g}"
        return f"n_over_ratio, test {self.near_copy_test}, threshold {self.threshold:g}"

    def record(self) -> dict:
        return {"name": self.name, "threshold": self.threshold, "near_copy_test": self.near_copy_test,
                "fallback": self.fallback, "largest_removal": self.largest_removal}


def unit_rows(rows: np.ndarray) -> np.ndarray:
    """Each row scaled to unit length; a zero row stays zero."""
    norms = np.linalg.norm(rows, axis=1, keepdims=True)
    return rows / np.where(norms > 0, norms, 1.0)


def unrelated_ratio(rows: np.ndarray, num_columns: float) -> float:
    """R (9.161 (g)): the median over all pairs of the rows of their squared cosine, divided by the median that
    independent profiles of num_columns entries would give, the median of a Beta(1/2, (num_columns - 1)/2) variable.
    R = 1 when unrelated nodes look unrelated; n / R is the number of independent columns as a pair of unrelated nodes
    sees them. As `unrelated_ratio` of docs/records/2026-12/growth_reading_2026-12-04_median_rule_probe.py."""
    unit = unit_rows(rows)
    squared = (unit @ unit.T)[np.triu_indices(rows.shape[0], 1)] ** 2
    return float(np.median(squared) / beta_distribution.median(0.5, (num_columns - 1) / 2.0))


def ratio_sequence(profiles: np.ndarray, candidates: np.ndarray, largest_removal: int) -> tuple[list[float], np.ndarray]:
    """R_0, R_1, ..., R_K on the candidate profiles and the components removed: R_k is R of the residual after the first
    k principal components of the mean-centred unit-length candidate profiles are projected out of every profile, with
    n - k reference columns (as the 4 December probe). K is largest_removal, capped at n - 2 and at the number of
    components. Returns the ratios and the components [K, n] in order."""
    rows = profiles[candidates]
    num_columns = profiles.shape[1]
    unit = unit_rows(rows)
    _, _, right = np.linalg.svd(unit - unit.mean(axis=0), full_matrices=False)
    largest = max(0, min(largest_removal, num_columns - 2, right.shape[0]))
    ratios = [unrelated_ratio(rows, num_columns)]
    for count in range(1, largest + 1):
        basis = right[:count]
        ratios.append(unrelated_ratio(rows - (rows @ basis.T) @ basis, num_columns - count))
    return ratios, right[:largest]


def ratio_rule_decision(ratios: list[float], num_columns: int, rule: RatioRule) -> dict:
    """What the rule does given R_0 ... R_K: the number of components removed, the column count of (10)'s floor and the
    branch taken.
      within_threshold: R_0 <= threshold; nothing is removed and the floor stays at n ((10) unchanged).
      removed: the first k >= 1 with R_k <= threshold; k components removed, the floor at n (the half (g) adopted).
      otherwise removal did not bring R to the threshold, which the near-copy test decides: `limit` when no R_k within
      the K computed reaches it, `no_decrease` also at the first k with R_k >= R_(k-1). Then the fallback:
      fell_back_limit / fell_back_no_decrease (n_over_ratio): nothing removed, the floor's column count n / R_0;
      limit_reached (remove_to_limit): K components removed, the floor at n."""
    threshold = rule.threshold
    if ratios[0] <= threshold:
        return {"removed": 0, "floor_columns": float(num_columns), "branch": "within_threshold"}
    usable = ratios[:min(len(ratios), rule.largest_removal + 1)]
    stop = "limit"
    for count in range(1, len(usable)):
        if rule.near_copy_test == "no_decrease" and usable[count] >= usable[count - 1]:
            stop = "no_decrease"
            break
        if usable[count] <= threshold:
            return {"removed": count, "floor_columns": float(num_columns), "branch": "removed"}
    if rule.fallback == "n_over_ratio":
        return {"removed": 0, "floor_columns": num_columns / ratios[0], "branch": f"fell_back_{stop}"}
    return {"removed": len(usable) - 1, "floor_columns": float(num_columns), "branch": "limit_reached"}


def residual_profiles(profiles: np.ndarray, components: np.ndarray, removed: int) -> np.ndarray:
    """The profiles with the first `removed` components projected out (the profiles themselves when none is)."""
    if removed == 0:
        return profiles
    basis = components[:removed]
    return profiles - (profiles @ basis.T) @ basis


def grow_ratio_rule_arms(world: GrowthWorld, seed_arms: list[str], rules: list[RatioRule]) -> tuple[dict, dict, list[float]]:
    """Every (seed arm, rule) grown under the ratio rule: the centroid admission of 9.158 (8) and (9) on the residual
    the rule leaves, seeds taken from it, with the floor of (10) at the rule's column count. Rules that leave the same
    removal and column count share one growth. Returns the grown modules keyed (seed arm, rule name), each rule's
    decision keyed by its name, and R_0 ... R_K."""
    num_columns = world.profiles.shape[1]
    num_candidates = int(world.candidates.sum())
    largest = max((rule.largest_removal for rule in rules), default=0)
    ratios, components = ratio_sequence(world.profiles, world.candidates, largest)
    decisions, grown, cache = {}, {}, {}
    for rule in rules:
        decision = ratio_rule_decision(ratios, num_columns, rule)
        decision["floor_s2"] = similarity_floor(num_candidates, decision["floor_columns"])
        decisions[rule.name] = decision
        profiles = residual_profiles(world.profiles, components, decision["removed"])
        for seed_arm in seed_arms:
            key = (seed_arm, decision["removed"], decision["floor_columns"])
            if key not in cache:
                seeds = growth_seeds(seed_arm, profiles, world.neighbours, world.candidates)
                cache[key] = grow_modules(profiles, world.neighbours, world.candidates, seeds, decision["floor_s2"])
            grown[(seed_arm, rule.name)] = cache[key]
    return grown, decisions, ratios


# ---------------------------------------------------------------------------------------------------------------------
# Planting modules
# ---------------------------------------------------------------------------------------------------------------------

def grow_connected_set(neighbours: list[np.ndarray], size: int, allowed: np.ndarray, generator: np.random.Generator,
                       start: int | None = None, attempts: int = 1000) -> np.ndarray | None:
    """A connected set of `size` allowed nodes grown from `start` (or a random allowed node) by adding a random allowed
    neighbour of the set; None when no attempt reaches the size."""
    allowed_nodes = np.flatnonzero(allowed)
    for _ in range(attempts):
        first = int(generator.choice(allowed_nodes)) if start is None else start
        members, member_set = [first], {first}
        while len(members) < size:
            frontier = sorted({int(node) for member in members for node in neighbours[member]
                               if allowed[node] and int(node) not in member_set})
            if not frontier:
                break
            chosen = int(generator.choice(frontier))
            members.append(chosen)
            member_set.add(chosen)
        if len(members) == size:
            return np.asarray(members, dtype=int)
        if start is not None:
            return None
    return None


def plant_modules(neighbours: list[np.ndarray], settings: PlantSettings, generator: np.random.Generator,
                  allowed: np.ndarray | None = None) -> tuple[list[np.ndarray], list[tuple[int, int, int]]]:
    """settings.num_modules connected modules of settings.members_per_module nodes; module 2j + 1 shares one node with
    module 2j for j < shared_pairs, and the modules are otherwise disjoint. Returns the members and the shared
    (module, module, node) triples."""
    num_nodes = len(neighbours)
    allowed = np.ones(num_nodes, dtype=bool) if allowed is None else allowed.copy()
    taken = np.zeros(num_nodes, dtype=bool)
    modules, shared = [], []
    for k in range(settings.num_modules):
        free = allowed & ~taken
        if k % 2 == 1 and k < 2 * settings.shared_pairs:
            partner = modules[k - 1]
            members = None
            for shared_node in generator.permutation(partner):
                with_shared = free.copy()
                with_shared[shared_node] = True
                members = grow_connected_set(neighbours, settings.members_per_module, with_shared, generator, start=int(shared_node))
                if members is not None:
                    shared.append((k - 1, k, int(shared_node)))
                    break
        else:
            members = grow_connected_set(neighbours, settings.members_per_module, free, generator)
        if members is None:
            raise RuntimeError(f"could not plant module {k}")
        modules.append(members)
        taken[members] = True
    return modules, shared


# ---------------------------------------------------------------------------------------------------------------------
# World 1: co-moving by construction
# ---------------------------------------------------------------------------------------------------------------------

@dataclass
class GrowthWorld:
    neighbours: list[np.ndarray]
    profiles: np.ndarray  # [N, n]
    candidates: np.ndarray  # [N] bool
    planted_members: list[np.ndarray]
    planted_signs: list[np.ndarray]
    shared: list[tuple[int, int, int]]


def first_world_graph(seed: int, world_settings: WorldSettings, settings: PlantSettings):
    generator = np.random.default_rng([seed, GRAPH_STREAM])
    adjacency = ring_with_shortcuts(world_settings, generator)
    neighbours = neighbour_lists(adjacency)
    members, shared = plant_modules(neighbours, settings, generator)
    return adjacency, neighbours, members, shared


def first_world(seed: int, noise: float, num_columns: int, column_correlation: float, world_settings: WorldSettings,
                settings: PlantSettings) -> GrowthWorld:
    _, neighbours, members, shared = first_world_graph(seed, world_settings, settings)
    generator = np.random.default_rng([seed, PROFILE_STREAM, num_columns, int(round(1000 * noise)), int(round(1000 * column_correlation))])
    num_nodes = len(neighbours)
    latent = settings.latent_column_factors if column_correlation > 0 else 0
    total = num_columns + latent
    drivers = generator.standard_normal((settings.num_modules, total))
    raw = noise * generator.standard_normal((num_nodes, total))
    planted_signs = []
    for k, module in enumerate(members):
        while True:
            signs = generator.choice([-1, 1], size=module.size)
            if (signs == 1).any() and (signs == -1).any():
                break
        amplitude = generator.uniform(settings.smallest_amplitude, settings.largest_amplitude, size=module.size)
        raw[module] += (signs * amplitude)[:, None] * drivers[k][None]
        planted_signs.append(signs.astype(int))
    if latent:
        mixing = generator.standard_normal((latent, num_columns))
        mixing /= np.linalg.norm(mixing, axis=0, keepdims=True)
        profiles = math.sqrt(1.0 - column_correlation) * raw[:, :num_columns] + math.sqrt(column_correlation) * raw[:, num_columns:] @ mixing
    else:
        profiles = raw[:, :num_columns]
    return GrowthWorld(neighbours, profiles, candidate_nodes(num_nodes), members, planted_signs, shared)


def copied_columns_world(seed: int, noise: float, num_columns: int, column_correlation: float, copies: int,
                         world_settings: WorldSettings, settings: PlantSettings) -> tuple[GrowthWorld, GrowthWorld]:
    """World 1 with near-copy columns, the 4 December reading's construction (its section 1.6): the world of
    num_columns / copies distinct columns, each column repeated `copies` times (exact repeats, in blocks, as np.tile
    lays them out). Returns the world with the repeated columns and the world of the distinct columns alone."""
    if copies < 1 or num_columns % copies:
        raise ValueError(f"{num_columns} columns cannot be {copies} copies of whole columns")
    distinct = first_world(seed, noise, num_columns // copies, column_correlation, world_settings, settings)
    repeated = GrowthWorld(distinct.neighbours, np.tile(distinct.profiles, (1, copies)), distinct.candidates,
                           distinct.planted_members, distinct.planted_signs, distinct.shared)
    return repeated, distinct


# ---------------------------------------------------------------------------------------------------------------------
# World 2: co-movement from propagation
# ---------------------------------------------------------------------------------------------------------------------

@dataclass
class SecondWorld:
    growth: GrowthWorld  # profiles are the training columns of h, candidates by the reach rule
    adjacency: np.ndarray
    scaled_response: np.ndarray  # x [P_train + P_test, N]
    reached: np.ndarray  # [P_train + P_test, N] bool
    labels: np.ndarray  # [P_train + P_test, S]
    planted_probability: np.ndarray  # [P_train + P_test, S]
    num_training: int
    training_sources: np.ndarray  # [P_train, sources] node indices
    hops: int
    description: dict


def module_signed_mean(values: np.ndarray, reached: np.ndarray, members: list[np.ndarray], signs: list[np.ndarray]) -> np.ndarray:
    """[P, K]: for each module the mean over its reached members of sign_i x_i, 0 where none is reached (9.158 (3))."""
    num_nodes = values.shape[1]
    sign_matrix = np.zeros((num_nodes, len(members)))
    for k, (module, module_signs) in enumerate(zip(members, signs)):
        sign_matrix[np.asarray(module, dtype=int), k] = module_signs
    reached_values = np.where(reached, values, 0.0)
    numerator = reached_values @ sign_matrix
    count = reached.astype(float) @ (sign_matrix != 0).astype(float)
    return np.where(count > 0, numerator / np.maximum(count, 1.0), 0.0)


def spectral_radius(matrix: np.ndarray) -> float:
    return float(np.abs(np.linalg.eigvalsh(matrix)).max())


def normalised_propagation(adjacency: np.ndarray, gain: float) -> np.ndarray:
    """g A / sqrt(d d^T), d the number of edges at each node: the matrix truncated_linear_response propagates with."""
    degree = (adjacency != 0).sum(axis=1).clip(min=1)
    return gain * adjacency / np.sqrt(np.outer(degree, degree))


def coupled_adjacency(adjacency: np.ndarray, members: list[np.ndarray], kappa: float) -> np.ndarray:
    """The signed adjacency with every edge inside a planted module multiplied by kappa, once."""
    inside = np.zeros_like(adjacency, dtype=bool)
    for module in members:
        inside[np.ix_(module, module)] = True
    return np.where(inside & (adjacency != 0), kappa * adjacency, adjacency)


def second_world(seed: int, kappa: float, num_training: int, largest_training: int, world_settings: WorldSettings,
                 settings: PlantSettings) -> SecondWorld:
    """The world at one coupling and training size. Its graph, modules, sources and label draws depend on the seed alone,
    so every kappa and training size of a seed share them; the rows are the first num_training perturbations and the
    last num_test_perturbations of a world built for largest_training."""
    adjacency, neighbours, members, shared = first_world_graph(seed, world_settings, settings)
    coupled = coupled_adjacency(adjacency, members, kappa)
    uncoupled_radius = spectral_radius(normalised_propagation(adjacency, world_settings.propagation_gain))
    coupled_radius = spectral_radius(normalised_propagation(coupled, world_settings.propagation_gain))
    gain_factor = min(1.0, uncoupled_radius / coupled_radius)
    propagation_settings = replace(world_settings, propagation_gain=world_settings.propagation_gain * gain_factor)

    total = largest_training + world_settings.num_test_perturbations
    source_generator = np.random.default_rng([seed, SOURCE_STREAM])
    sources = np.zeros((total, world_settings.num_nodes))
    source_nodes = np.zeros((total, world_settings.sources_per_perturbation), dtype=int)
    for row in range(total):
        chosen = source_generator.choice(world_settings.num_nodes, size=world_settings.sources_per_perturbation, replace=False)
        source_nodes[row] = chosen
        sources[row, chosen] = source_generator.choice([-1.0, 1.0], size=chosen.size) * source_generator.lognormal(0.0, 0.5, size=chosen.size)
    field = truncated_linear_response(coupled, sources, propagation_settings)
    reached = np.abs(field) > REACHED_THRESHOLD
    scaled = np.sign(field) * np.log1p(np.abs(field) / world_settings.response_scale)

    training_profiles = field[:num_training].T  # [N, n]: each node's h over the first num_training perturbations, the
    # training columns growth reads (9.158 (4)); this set grows with num_training by design.
    # The planted signs and the labels are fixed for a world, independent of num_training: the flip of (8) is taken on
    # the full largest_training training columns (drawn deterministically from the seed), and the labels are computed
    # from those over every row, so every training size of a seed reads the same planted signs and the same planted
    # probability. (Before 3 December 2026 the flip was taken on the first num_training columns, so both the planted
    # signs and about 7.4% of the test labels moved between P 300 and P 1000, against the comment here; the 3 December
    # reading found this, fault 3 of its section 7.)
    full_training_profiles = field[:largest_training].T  # [N, largest_training]
    planted_signs = [flip_signs_from_largest(full_training_profiles, module) for module in members]
    planted_value = module_signed_mean(scaled, reached, members, planted_signs)  # [total, K]
    bias = math.log(settings.planted_off_activation / (1.0 - settings.planted_off_activation))
    half_way = np.maximum(np.quantile(planted_value, settings.planted_half_quantile, axis=0), SMALLEST_HALF_WAY)
    scale = -bias / half_way
    activation = expit(scale * planted_value + bias)
    probability = 1.0 - (1.0 - world_settings.planted_leak) * (1.0 - world_settings.planted_link * activation)
    label_generator = np.random.default_rng([seed, LABEL_STREAM])
    labels = (label_generator.random(probability.shape) < probability).astype(float)

    rows = np.concatenate([np.arange(num_training), np.arange(total - world_settings.num_test_perturbations, total)])
    training_source_nodes = source_nodes[:num_training]
    reach = reach_counts(adjacency, training_source_nodes.ravel(), world_settings.propagation_hops)
    candidates = candidate_nodes(world_settings.num_nodes, reach)
    module_reached = np.stack([reached[:, module].any(axis=1) for module in members], axis=1)
    description = {
        "uncoupled_spectral_radius": uncoupled_radius, "coupled_spectral_radius_before_scaling": coupled_radius,
        "gain_factor": gain_factor, "candidates": int(candidates.sum()), "excluded_by_reach": int((~candidates).sum()),
        "planted_members_excluded_by_reach": int(sum((~candidates[module]).sum() for module in members)),
        "planted_module_reached_fraction": float(module_reached[rows].mean()),
        "reached_node_fraction": float(reached[rows].mean()),
        "comovement": comovement(training_profiles, neighbours, members),
    }
    growth = GrowthWorld(neighbours, training_profiles, candidates, members, planted_signs, shared)
    return SecondWorld(growth, adjacency, scaled[rows], reached[rows], labels[rows], probability[rows], num_training,
                       training_source_nodes, world_settings.propagation_hops, description)


def comovement(profiles: np.ndarray, neighbours: list[np.ndarray], members: list[np.ndarray]) -> dict:
    """The mean |cosine| between the profiles of adjacent members of a planted module, and between a member and an
    adjacent node outside the module, over every planted module."""
    norms = np.linalg.norm(profiles, axis=1)

    def absolute_cosine(first: int, second: int) -> float:
        denominator = norms[first] * norms[second]
        return float(abs(profiles[first] @ profiles[second]) / denominator) if denominator > 0 else 0.0

    inside, boundary = [], []
    for module in members:
        member_set = set(int(node) for node in module)
        for node in module:
            for adjacent in neighbours[node]:
                (inside if int(adjacent) in member_set else boundary).append(absolute_cosine(int(node), int(adjacent)))
    return {"inside": float(np.mean(inside)), "boundary": float(np.mean(boundary))}


def resampled_growth_world(world: SecondWorld, rows: np.ndarray) -> GrowthWorld:
    """The growth world of a bootstrap resample of the training perturbations (rows drawn with replacement): the
    profiles over those columns, and the reach rule and so the candidates recomputed from their sources. The planted
    modules, their signs and the labels do not change."""
    reach = reach_counts(world.adjacency, world.training_sources[rows].ravel(), world.hops)
    growth = world.growth
    return GrowthWorld(growth.neighbours, growth.profiles[:, rows], candidate_nodes(len(reach), reach),
                       growth.planted_members, growth.planted_signs, growth.shared)


# ---------------------------------------------------------------------------------------------------------------------
# The head and the pruning
# ---------------------------------------------------------------------------------------------------------------------

class ModuleHead(nn.Module):
    """Scale and bias per module into a sigmoid; a noisy-OR with a sigmoid link per module and symptom and a leak per
    symptom."""

    def __init__(self, num_modules: int, num_symptoms: int) -> None:
        super().__init__()
        self.activation_scale = nn.Parameter(torch.ones(num_modules))
        self.activation_bias = nn.Parameter(torch.zeros(num_modules))
        self.link_logit = nn.Parameter(torch.full((num_modules, num_symptoms), float(BUILT_INITIAL_LINK_LOGIT)))
        self.leak_logit = nn.Parameter(torch.zeros(num_symptoms))

    def activation(self, values: torch.Tensor) -> torch.Tensor:
        return torch.sigmoid(self.activation_scale * values + self.activation_bias)

    def forward(self, values: torch.Tensor) -> torch.Tensor:
        """values [P, K]; returns the symptom probability [P, S]."""
        term = (torch.sigmoid(self.link_logit)[None] * self.activation(values)[:, :, None]).clamp(max=1.0 - PROBABILITY_FLOOR)
        log_complement = nn.functional.logsigmoid(-self.leak_logit) + torch.log1p(-term).sum(dim=1)
        return -torch.expm1(log_complement)


def fit_head(values: np.ndarray, labels: np.ndarray, epochs: int, learning_rate: float) -> ModuleHead:
    """Full-batch Adam on the mean binary cross-entropy; the leak starts at each symptom's base rate. The start is
    deterministic, so no seed is needed."""
    head = ModuleHead(values.shape[1], labels.shape[1])
    values_tensor = torch.from_numpy(values).float()
    labels_tensor = torch.from_numpy(labels).float()
    with torch.no_grad():
        base_rate = labels_tensor.mean(dim=0).clamp(1e-3, 1 - 1e-3)
        head.leak_logit.copy_(torch.log(base_rate) - torch.log1p(-base_rate))
    optimiser = torch.optim.Adam(head.parameters(), lr=learning_rate)
    for _ in range(epochs):
        probability = head(values_tensor).clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
        loss = nn.functional.binary_cross_entropy(probability, labels_tensor)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    return head


def head_quantities(head: ModuleHead, values: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The fitted activations [P, K], links [K, S] and leaks [S], in float64."""
    with torch.no_grad():
        activation = head.activation(torch.from_numpy(values).float()).double().numpy()
        links = torch.sigmoid(head.link_logit).double().numpy()
        leak = torch.sigmoid(head.leak_logit).double().numpy()
    return activation, links, leak


def label_log_likelihood(log_complement: np.ndarray, labels: np.ndarray) -> np.ndarray:
    """Bernoulli log likelihood in nats, summed over the last two axes, of probabilities 1 - exp(log_complement),
    clamped as the head's loss clamps them."""
    probability = np.clip(-np.expm1(log_complement), PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
    return (labels * np.log(probability) + (1 - labels) * np.log1p(-probability)).sum(axis=(-2, -1))


def prune_by_description_length(activation: np.ndarray, links: np.ndarray, leak: np.ndarray, labels: np.ndarray,
                                member_counts: np.ndarray, num_candidates: int, num_training: int) -> tuple[list[int], list[dict]]:
    """9.158's proposed pruning. A module's gain is the bits it uniquely adds to the training labels' likelihood: its
    factor (1 - link a) is removed from the noisy-OR product, which is exact, and the likelihood recomputed. Its cost is
    log2 N bits per member and (1/2) log2 P bits per link above LINK_OPEN_THRESHOLD. The module with the lowest gain
    less cost is removed while that is below zero, one at a time, the gains recomputed at the same fitted parameters.
    Returns the indices kept and the removals in order."""
    term = np.log1p(-np.minimum(links[:, None, :] * activation.T[:, :, None], 1.0 - PROBABILITY_FLOOR))  # [K, P, S]
    log_complement = np.log1p(-leak)[None, :] + term.sum(axis=0)  # [P, S]
    open_links = (links > LINK_OPEN_THRESHOLD).sum(axis=1)
    cost = member_counts * math.log2(num_candidates) + open_links * 0.5 * math.log2(num_training)
    kept = list(range(activation.shape[1]))
    removals = []
    while kept:
        with_all = label_log_likelihood(log_complement, labels)
        without = label_log_likelihood(log_complement[None] - term[kept], labels)  # [len(kept)]
        gain = (with_all - without) / math.log(2.0)
        net = gain - cost[kept]
        worst = int(np.argmin(net))
        if net[worst] >= 0:
            break
        module = kept.pop(worst)
        removals.append({"module": module, "gain_bits": float(gain[worst]), "cost_bits": float(cost[module])})
        log_complement = log_complement - term[module]
    return kept, removals


def symptom_aurocs(probability: np.ndarray, labels: np.ndarray) -> list[float | None]:
    return [float(roc_auc_score(labels[:, s], probability[:, s])) if 0 < labels[:, s].sum() < len(labels) else None
            for s in range(labels.shape[1])]


def in_training_rms_units(values: np.ndarray, num_training: int) -> np.ndarray:
    """Each module's value divided by its root mean square over the training rows (1 where that is 0), so that the
    head's scale is in those units; the function class is unchanged, and one learning rate serves modules whose values
    differ in size."""
    rms = np.sqrt((values[:num_training] ** 2).mean(axis=0))
    return values / np.where(rms > 0, rms, 1.0)


def scored_head(values: np.ndarray, world: SecondWorld, settings: PlantSettings) -> tuple[ModuleHead, np.ndarray, list[float | None]]:
    """The head fitted on the training rows, the values it read (in training RMS units) and its test AUROC per
    symptom."""
    inputs = in_training_rms_units(values, world.num_training)
    training, test = slice(0, world.num_training), slice(world.num_training, None)
    head = fit_head(inputs[training], world.labels[training], settings.head_epochs, settings.head_learning_rate)
    with torch.no_grad():
        probability = head(torch.from_numpy(inputs[test]).float()).double().numpy()
    return head, inputs, symptom_aurocs(probability, world.labels[test])


def random_connected_groups(sizes: list[int], neighbours: list[np.ndarray], candidates: np.ndarray,
                            generator: np.random.Generator) -> list[np.ndarray]:
    """For each size, a connected group of candidate nodes grown from a random candidate by random adjacent additions
    (9.158's control); raises when no attempt reaches a size."""
    groups = []
    for size in sizes:
        group = grow_connected_set(neighbours, size, candidates, generator)
        if group is None:
            raise RuntimeError(f"no connected group of {size} candidates")
        groups.append(group)
    return groups


# ---------------------------------------------------------------------------------------------------------------------
# Measures
# ---------------------------------------------------------------------------------------------------------------------

def growth_measures(world: GrowthWorld, modules: list[GrownModule]) -> dict:
    """The measures of 9.161 (c) that need no head; see the module docstring."""
    grown_sets = [set(module.members) for module in modules]
    planted_sets = [set(int(node) for node in members) for members in world.planted_members]
    per_planted, best_index = [], []
    for k, planted in enumerate(planted_sets):
        if not grown_sets:
            per_planted.append({"jaccard": 0.0, "precision": None, "recall": 0.0, "sign_agreement": None, "best_size": 0})
            best_index.append(None)
            continue
        scores = [jaccard(planted, grown) for grown in grown_sets]
        best = int(np.argmax(scores))
        best_index.append(best)
        grown = grown_sets[best]
        shared_members = sorted(planted & grown)
        planted_sign = dict(zip((int(node) for node in world.planted_members[k]), world.planted_signs[k]))
        grown_sign = dict(zip(modules[best].members, modules[best].signs))
        agreement = None
        if len(shared_members) >= 2:
            same = np.mean([planted_sign[node] * grown_sign[node] == 1 for node in shared_members])
            agreement = float(max(same, 1.0 - same))
        per_planted.append({"jaccard": float(scores[best]), "precision": len(shared_members) / len(grown),
                            "recall": len(shared_members) / len(planted), "sign_agreement": agreement, "best_size": len(grown)})
    all_planted = set().union(*planted_sets)
    sizes = np.asarray([len(grown) for grown in grown_sets], dtype=int)
    # Two different counts, kept apart so the grown-module count cannot be read as a recovery of the 8 planted modules
    # (the 3 December 2026 reading's fault 2: the old "matched" counted grown modules and reached up to 32.3 of 8):
    #   grown_modules_matched: grown modules whose Jaccard with some planted module is at least MATCHED_JACCARD. One
    #     planted module can be matched by several grown ones (overlapping modules, near-duplicates), so this can
    #     exceed the planted count and is a property of the grown set, not a recovery count.
    #   planted_recovered: planted modules whose best match clears MATCHED_JACCARD. This is the recovery of the planted
    #     modules and is at most num_modules (8).
    matched = [max(jaccard(grown, planted) for planted in planted_sets) >= MATCHED_JACCARD for grown in grown_sets]
    planted_recovered = int(sum(entry["jaccard"] >= MATCHED_JACCARD for entry in per_planted))
    spurious = [not (grown & all_planted) for grown in grown_sets]
    shared_in_both = [best_index[first] is not None and node in grown_sets[best_index[first]] and node in grown_sets[best_index[second]]
                      for first, second, node in world.shared]
    return {
        "per_planted": per_planted,
        "modules": len(grown_sets), "modules_of_two_or_more": int((sizes >= 2).sum()),
        "largest_module": int(sizes.max()) if sizes.size else 0,
        "mean_module_size": float(sizes.mean()) if sizes.size else 0.0,
        "planted_recovered": planted_recovered, "grown_modules_matched": int(sum(matched)),
        "spurious": int(sum(spurious)),
        "spurious_of_two_or_more": int(sum(flag and size >= 2 for flag, size in zip(spurious, sizes))),
        "shared_node_in_both": [bool(flag) for flag in shared_in_both],
        "flip_limit_reached": int(sum(module.flip_limit_reached for module in modules)),
    }


def resample_agreement(resampled: list[list[set]], planted_members: list[np.ndarray]) -> dict:
    """Agreement of the modules grown on bootstrap resamples of the columns: over ordered pairs of resamples, the mean
    over one resample's modules of at least two members of the largest Jaccard index with the other's (None where
    either has none); and, for each planted module, the Jaccard index between its best matches in the two."""
    planted_sets = [set(int(node) for node in members) for members in planted_members]
    module_pairs, planted_pairs = [], []
    for first, second in itertools.permutations(range(len(resampled)), 2):
        larger_first = [module for module in resampled[first] if len(module) >= 2]
        larger_second = [module for module in resampled[second] if len(module) >= 2]
        if larger_first and larger_second:
            module_pairs.append(float(np.mean([max(jaccard(module, other) for other in larger_second) for module in larger_first])))
        if first < second and resampled[first] and resampled[second]:
            for planted in planted_sets:
                best_first = max(resampled[first], key=lambda module: jaccard(planted, module))
                best_second = max(resampled[second], key=lambda module: jaccard(planted, module))
                planted_pairs.append(jaccard(best_first, best_second))
    return {"modules": float(np.mean(module_pairs)) if module_pairs else None,
            "planted": float(np.mean(planted_pairs)) if planted_pairs else None}


# ---------------------------------------------------------------------------------------------------------------------
# One world's runs
# ---------------------------------------------------------------------------------------------------------------------

def floors_for(world: GrowthWorld) -> dict:
    """The number of candidates, n, the effective n and the floor s^2 under each floor arm."""
    num_candidates = int(world.candidates.sum())
    num_columns = world.profiles.shape[1]
    effective = participation_ratio(world.profiles[world.candidates])
    return {"candidates": num_candidates, "columns": num_columns, "effective_columns": effective,
            "n": similarity_floor(num_candidates, num_columns), "effective_n": similarity_floor(num_candidates, effective)}


def grow_every_arm(world: GrowthWorld, seed_arms: list[str], floor_arms: list[str], admission_arms: list[str],
                   settings: PlantSettings) -> tuple[dict, dict]:
    """Grow every (seed, floor, admission) arm. The floors are the n and effective-n floors of the original profiles
    (the admission arm changes the similarity, not the floor); the `shared_factor` arm grows on residual profiles and
    takes its seeds from them."""
    floors = floors_for(world)
    grown = {}
    for admission_arm in admission_arms:
        profiles = admission_profiles(world.profiles, world.candidates, admission_arm, settings.latent_column_factors)
        for seed_arm in seed_arms:
            # The added admission arms (shared_factor, min_to_members) are grown for the local_peaks seed arm only: that
            # is the seed arm the reading's World 1 recovery/precision tables compare them against, and pairing them
            # with every_node (hundreds of overlapping modules, each large under correlated columns) would multiply the
            # already-dominant World 1 cost for no gain to that comparison. The centroid arm keeps every seed arm.
            if admission_arm != "centroid" and seed_arm != "local_peaks":
                continue
            seeds = growth_seeds(seed_arm, profiles, world.neighbours, world.candidates)
            for floor_arm in floor_arms:
                grown[(seed_arm, floor_arm, admission_arm)] = grow_modules(
                    profiles, world.neighbours, world.candidates, seeds, floors[floor_arm], admission_arm)
    return grown, floors


def decision_record(decisions: dict) -> dict:
    """The ratio rule's decisions as the JSON keeps them for a resample: removed, floor columns and branch."""
    return {name: {key: decision[key] for key in ("removed", "floor_columns", "branch")} for name, decision in decisions.items()}


def ratio_rule_record(ratios: list[float], decisions: dict, arms: list[dict], resamples: list[dict]) -> dict:
    return {"ratios": ratios, "decisions": decisions, "arms": arms, "resamples": resamples}


def run_first_world(job: tuple) -> dict:
    """One World 1 setting and seed: every seed, floor and admission arm, the ratio rule's arms, and the bootstrap
    resamples of the columns. With copies > 1 the world is the near-copy world of copied_columns_world, and the
    centroid growth on its distinct columns alone (floor at n / copies, no resamples) is added as a reference."""
    (_, seed, noise, num_columns, correlation, world_settings, settings, seed_arms, floor_arms, admission_arms,
     rules, copies) = job
    started = time.time()
    if copies == 1:
        world = first_world(seed, noise, num_columns, correlation, world_settings, settings)
    else:
        world, distinct = copied_columns_world(seed, noise, num_columns, correlation, copies, world_settings, settings)
    grown, floors = grow_every_arm(world, seed_arms, floor_arms, admission_arms, settings)
    rule_grown, rule_decisions, ratios = grow_ratio_rule_arms(world, seed_arms, rules) if rules else ({}, {}, [])
    stream = [seed, RESAMPLE_STREAM, num_columns, int(round(1000 * noise)), int(round(1000 * correlation))]
    resample_generator = np.random.default_rng(stream if copies == 1 else stream + [copies])
    resampled = {arm: [] for arm in grown}
    rule_resampled, rule_resample_decisions = {arm: [] for arm in rule_grown}, []
    for _ in range(settings.resamples):
        columns = resample_generator.integers(num_columns, size=num_columns)
        resampled_world = GrowthWorld(world.neighbours, world.profiles[:, columns], world.candidates, world.planted_members,
                                      world.planted_signs, world.shared)
        grown_resample, _ = grow_every_arm(resampled_world, seed_arms, floor_arms, admission_arms, settings)
        for arm, (modules, _) in grown_resample.items():
            resampled[arm].append([set(module.members) for module in modules])
        if rules:  # the rule decided again on the resample, from its own R
            rule_resample, decisions, resample_ratios = grow_ratio_rule_arms(resampled_world, seed_arms, rules)
            for arm, (modules, _) in rule_resample.items():
                rule_resampled[arm].append([set(module.members) for module in modules])
            rule_resample_decisions.append({"ratio_0": resample_ratios[0], "decisions": decision_record(decisions)})
    arms = []
    for (seed_arm, floor_arm, admission_arm), (modules, multiplicity) in grown.items():
        arms.append({"seed_arm": seed_arm, "floor_arm": floor_arm, "admission_arm": admission_arm,
                     "seeds": int(sum(multiplicity)),
                     **growth_measures(world, modules),
                     "resample_agreement": resample_agreement(resampled[(seed_arm, floor_arm, admission_arm)], world.planted_members),
                     "connected": bool(all(is_connected(module.members, world.neighbours) for module in modules))})
    rule_arms = [{"seed_arm": seed_arm, "rule": name, "seeds": int(sum(multiplicity)), **growth_measures(world, modules),
                  "resample_agreement": resample_agreement(rule_resampled[(seed_arm, name)], world.planted_members),
                  "connected": bool(all(is_connected(module.members, world.neighbours) for module in modules))}
                 for (seed_arm, name), (modules, multiplicity) in rule_grown.items()]
    result = {"world": 1, "seed": seed, "noise": noise, "columns": num_columns, "column_correlation": correlation,
              "floors": floors, "arms": arms,
              "ratio_rule": ratio_rule_record(ratios, rule_decisions, rule_arms, rule_resample_decisions)}
    if copies > 1:
        reference_floor = similarity_floor(int(distinct.candidates.sum()), distinct.profiles.shape[1])
        reference = []
        for seed_arm in seed_arms:
            seeds = growth_seeds(seed_arm, distinct.profiles, distinct.neighbours, distinct.candidates)
            modules, multiplicity = grow_modules(distinct.profiles, distinct.neighbours, distinct.candidates, seeds, reference_floor)
            reference.append({"seed_arm": seed_arm, "floor_arm": "n", "admission_arm": "centroid",
                              "columns": distinct.profiles.shape[1], "seeds": int(sum(multiplicity)),
                              **growth_measures(distinct, modules),
                              "resample_agreement": {"modules": None, "planted": None},  # not resampled
                              "connected": bool(all(is_connected(module.members, distinct.neighbours) for module in modules))})
        result["copies"] = copies
        result["distinct_reference"] = reference
    result["seconds"] = time.time() - started
    return result


def run_second_world(job: tuple) -> dict:
    """One World 2 coupling, training size and seed: every seed and floor arm (admission `centroid` only; the
    `shared_factor` and `min_to_members` admission arms are a World 1 investigation) with each pruning arm, the head,
    the true modules and the random-group control, and the bootstrap resamples of the training perturbations (growth
    only). For a pruned arm the random control is pruned by the same rule as the grown modules (a like-for-like
    control, not the unpruned pool of the kept sizes the earlier code read). The ratio rule's arms are grown, read by
    the same head beside their own random-group control, and regrown on the resamples; they are not pruned (9.161 (h)
    dropped the pruning)."""
    (_, seed, kappa, num_training, largest_training, world_settings, settings, seed_arms, floor_arms, pruning_arms,
     rules) = job
    started = time.time()
    world = second_world(seed, kappa, num_training, largest_training, world_settings, settings)
    growth = world.growth
    grown, floors = grow_every_arm(growth, seed_arms, floor_arms, ("centroid",), settings)  # admission arms are World 1 only
    planted_values = module_signed_mean(world.scaled_response, world.reached, growth.planted_members, growth.planted_signs)
    true_head, true_inputs, true_aurocs = scored_head(planted_values, world, settings)
    planted_aurocs = symptom_aurocs(world.planted_probability[num_training:], world.labels[num_training:])
    num_candidates = int(growth.candidates.sum())
    if "description_length" in pruning_arms:  # the control: what the pruning does to the true modules
        activation, links, leak = head_quantities(true_head, true_inputs[:num_training])
        true_kept, _ = prune_by_description_length(activation, links, leak, world.labels[:num_training],
                                                   np.asarray([len(module) for module in growth.planted_members]),
                                                   num_candidates, num_training)
        world.description["true_modules_kept_by_pruning"] = len(true_kept)
    arms = []
    for arm_index, ((seed_arm, floor_arm, admission_arm), (modules, multiplicity)) in enumerate(grown.items()):
        members = [np.asarray(module.members, dtype=int) for module in modules]
        signs = [np.asarray(module.signs, dtype=int) for module in modules]
        values = module_signed_mean(world.scaled_response, world.reached, members, signs)
        head, inputs, grown_aurocs = scored_head(values, world, settings)
        # The control pool: random connected groups with the sizes of ALL the grown modules (before any pruning), read
        # by a head fitted on them alone. The same pool serves both pruning arms, so grown-and-pruned is compared with
        # random-and-pruned under the same rule. Before 3 December 2026 a pruned arm instead drew groups the size of
        # the already-kept grown modules and read them whole; the kept modules had been selected by the labels and the
        # groups had not, so it was not a like-for-like control (the 3 December reading's fault 1).
        group_generator = np.random.default_rng([seed, RANDOM_GROUP_STREAM, arm_index])
        groups = random_connected_groups([len(module.members) for module in modules], growth.neighbours,
                                         growth.candidates, group_generator)
        group_signs = [flip_signs_from_largest(growth.profiles, group) for group in groups]
        group_values = module_signed_mean(world.scaled_response, world.reached, groups, group_signs)
        group_head, group_inputs, group_aurocs = scored_head(group_values, world, settings)
        for pruning_arm in pruning_arms:
            if pruning_arm == "none":
                kept, removals, aurocs = list(range(len(modules))), [], grown_aurocs
                random_aurocs, random_kept = group_aurocs, len(groups)
            else:
                activation, links, leak = head_quantities(head, inputs[:num_training])
                kept, removals = prune_by_description_length(activation, links, leak, world.labels[:num_training],
                                                             np.asarray([len(module.members) for module in modules]),
                                                             num_candidates, num_training)
                _, _, aurocs = scored_head(values[:, kept], world, settings)
                # prune the random pool by the same rule, from its own fitted head, then refit on what is kept
                group_activation, group_links, group_leak = head_quantities(group_head, group_inputs[:num_training])
                group_kept, _ = prune_by_description_length(group_activation, group_links, group_leak,
                                                            world.labels[:num_training],
                                                            np.asarray([len(group) for group in groups]),
                                                            num_candidates, num_training)
                _, _, random_aurocs = scored_head(group_values[:, group_kept], world, settings)
                random_kept = len(group_kept)
            kept_modules = [modules[index] for index in kept]
            arms.append({"seed_arm": seed_arm, "floor_arm": floor_arm, "admission_arm": admission_arm,
                         "pruning_arm": pruning_arm, "seeds": int(sum(multiplicity)),
                         "grown_before_pruning": len(modules), "removed": removals,
                         "random_groups": len(groups), "random_groups_kept": random_kept,
                         **growth_measures(growth, kept_modules),
                         "connected": bool(all(is_connected(module.members, growth.neighbours) for module in kept_modules)),
                         "auroc": aurocs, "true_module_auroc": true_aurocs, "random_group_auroc": random_aurocs,
                         "planted_auroc": planted_aurocs})
    rule_grown, rule_decisions, ratios = grow_ratio_rule_arms(growth, seed_arms, rules) if rules else ({}, {}, [])
    rule_arms, scored = [], {}
    for (seed_arm, name), (modules, multiplicity) in rule_grown.items():
        decision = rule_decisions[name]
        key = (seed_arm, decision["removed"], decision["floor_columns"])
        if key not in scored:  # rules that grew the same modules share their head and their random-group control
            members = [np.asarray(module.members, dtype=int) for module in modules]
            signs = [np.asarray(module.signs, dtype=int) for module in modules]
            _, _, grown_aurocs = scored_head(module_signed_mean(world.scaled_response, world.reached, members, signs),
                                             world, settings)
            group_generator = np.random.default_rng([seed, RATIO_GROUP_STREAM, SEED_ARMS.index(seed_arm),
                                                     decision["removed"], int(round(1000 * decision["floor_columns"]))])
            groups = random_connected_groups([len(module.members) for module in modules], growth.neighbours,
                                             growth.candidates, group_generator)
            group_signs = [flip_signs_from_largest(growth.profiles, group) for group in groups]
            _, _, group_aurocs = scored_head(module_signed_mean(world.scaled_response, world.reached, groups, group_signs),
                                             world, settings)
            scored[key] = (grown_aurocs, group_aurocs, len(groups))
        grown_aurocs, group_aurocs, group_count = scored[key]
        rule_arms.append({"seed_arm": seed_arm, "rule": name, "seeds": int(sum(multiplicity)), "random_groups": group_count,
                          **growth_measures(growth, modules),
                          "connected": bool(all(is_connected(module.members, growth.neighbours) for module in modules)),
                          "auroc": grown_aurocs, "true_module_auroc": true_aurocs, "random_group_auroc": group_aurocs,
                          "planted_auroc": planted_aurocs})
    resample_generator = np.random.default_rng([seed, RESAMPLE_STREAM, num_training, int(round(1000 * kappa))])
    resampled = {arm: [] for arm in grown}
    rule_resampled, rule_resample_decisions = {arm: [] for arm in rule_grown}, []
    for _ in range(settings.resamples):
        rows = resample_generator.integers(num_training, size=num_training)
        resampled_world = resampled_growth_world(world, rows)
        grown_resample, _ = grow_every_arm(resampled_world, seed_arms, floor_arms, ("centroid",), settings)
        for arm, (modules, _) in grown_resample.items():
            resampled[arm].append([set(module.members) for module in modules])
        if rules:  # the rule decided again on the resample, from its own R and candidates
            rule_resample, decisions, resample_ratios = grow_ratio_rule_arms(resampled_world, seed_arms, rules)
            for arm, (modules, _) in rule_resample.items():
                rule_resampled[arm].append([set(module.members) for module in modules])
            rule_resample_decisions.append({"ratio_0": resample_ratios[0], "decisions": decision_record(decisions)})
    for arm in arms:
        if arm["pruning_arm"] == "none":
            arm["resample_agreement"] = resample_agreement(
                resampled[(arm["seed_arm"], arm["floor_arm"], arm["admission_arm"])], growth.planted_members)
        else:
            arm["resample_agreement"] = {"modules": None, "planted": None}
    for arm in rule_arms:
        arm["resample_agreement"] = resample_agreement(rule_resampled[(arm["seed_arm"], arm["rule"])], growth.planted_members)
    return {"world": 2, "seed": seed, "kappa": kappa, "num_training": num_training, "floors": floors,
            "description": world.description, "arms": arms,
            "ratio_rule": ratio_rule_record(ratios, rule_decisions, rule_arms, rule_resample_decisions),
            "seconds": time.time() - started}


def run_one_job(job: tuple) -> dict:
    """One world in a worker process, with one thread for torch and for the linear algebra."""
    from threadpoolctl import threadpool_limits

    torch.set_num_threads(1)
    with threadpool_limits(1):
        return run_first_world(job) if job[0] == 1 else run_second_world(job)


# ---------------------------------------------------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------------------------------------------------

def planted_mean(arm: dict, measure: str) -> float | None:
    values = [module[measure] for module in arm["per_planted"] if module[measure] is not None]
    return float(np.mean(values)) if values else None


def shared_share(arm: dict) -> float | None:
    return float(np.mean(arm["shared_node_in_both"])) if arm["shared_node_in_both"] else None


def mean_auroc(values: list) -> float | None:
    values = [value for value in values if value is not None]
    return float(np.mean(values)) if values else None


def growth_cells(arms: list[dict]) -> list[str]:
    jaccards = mean_and_spread([planted_mean(arm, "jaccard") for arm in arms])
    precision = mean_and_spread([planted_mean(arm, "precision") for arm in arms])
    recall = mean_and_spread([planted_mean(arm, "recall") for arm in arms])
    signs = mean_and_spread([planted_mean(arm, "sign_agreement") for arm in arms])
    modules = mean_and_spread([arm["modules"] for arm in arms])[0]
    larger = mean_and_spread([arm["modules_of_two_or_more"] for arm in arms])[0]
    largest = mean_and_spread([arm["largest_module"] for arm in arms])[0]
    recovered = mean_and_spread([arm["planted_recovered"] for arm in arms])[0]
    grown_matched = mean_and_spread([arm["grown_modules_matched"] for arm in arms])[0]
    spurious = mean_and_spread([arm["spurious"] for arm in arms])[0]
    spurious_larger = mean_and_spread([arm["spurious_of_two_or_more"] for arm in arms])[0]
    shared = mean_and_spread([shared_share(arm) for arm in arms])[0]
    module_agreement = mean_and_spread([arm["resample_agreement"]["modules"] for arm in arms])[0]
    planted_agreement = mean_and_spread([arm["resample_agreement"]["planted"] for arm in arms])[0]

    def plain(value: float, digits: int) -> str:
        return "n/a" if math.isnan(value) else f"{value:.{digits}f}"

    return [formatted(jaccards, 2), formatted(precision, 2), formatted(recall, 2), formatted(signs, 2),
            f"{plain(modules, 1)} / {plain(larger, 1)} / {plain(largest, 0)}",
            f"{plain(recovered, 1)} / {plain(grown_matched, 1)}",
            f"{plain(spurious, 1)} / {plain(spurious_larger, 1)}", plain(shared, 2),
            f"{plain(module_agreement, 2)} / {plain(planted_agreement, 2)}"]


def true_modules_kept(runs: list[dict]) -> str:
    kept = [run["description"]["true_modules_kept_by_pruning"] for run in runs if "true_modules_kept_by_pruning" in run["description"]]
    return f"{np.mean(kept):.1f} of {PlantSettings().num_modules}" if kept else "n/a"


GROWTH_HEADER = ("best-match Jaccard | precision | recall | sign agreement | modules: all / two or more / largest | "
                 "recovered of 8 / grown modules matched | spurious: all / two or more | shared node in both | "
                 "resample agreement: modules / planted")


def render_first_world(runs: list[dict], arguments: argparse.Namespace) -> list[str]:
    lines = ["## World 1: co-moving by construction (9.161 (a))", "",
             f"{PlantSettings().num_modules} planted modules of {PlantSettings().members_per_module} members on "
             f"{arguments.num_nodes} nodes; {PlantSettings().shared_pairs} pairs share one node. Each cell: mean "
             f"(sd over the {len(arguments.seeds)} world seeds) where an sd is shown, the mean over seeds otherwise; "
             "a module measure is first averaged over the planted modules. Recovered of 8: planted modules whose best "
             f"match has Jaccard at least {MATCHED_JACCARD:g} (at most {PlantSettings().num_modules}). Grown modules "
             "matched: grown modules whose Jaccard with some planted module is at least that (can exceed "
             f"{PlantSettings().num_modules} when several grown modules match one planted module). Spurious: no planted "
             "member. Shared node in both: the share of "
             "shared pairs whose node is in both modules' best matches. Resample agreement over "
             f"{arguments.resamples} bootstrap resamples of the columns: modules of two or more members / the "
             "planted modules' best matches. Every node is a candidate (no sources, so no reach rule).", "",
             "### Floors", "",
             "The floor s^2 >= 1 - N^(-2/n) with n the columns and with the effective n, N = "
             f"{runs[0]['floors']['candidates']}; the smallest similarity admitted is the square root. Mean over seeds.", "",
             "| noise | n | column correlation | effective n | floor s, n | floor s, effective n |", "|---" * 6 + "|"]
    for noise in arguments.world1_noise:
        for num_columns in arguments.world1_columns:
            for correlation in arguments.world1_correlations:
                cell = [run for run in runs if run["noise"] == noise and run["columns"] == num_columns and run["column_correlation"] == correlation]
                if not cell:
                    continue
                effective = np.mean([run["floors"]["effective_columns"] for run in cell])
                lines.append(f"| {noise:g} | {num_columns} | {correlation:g} | {effective:.1f} "
                             f"| {math.sqrt(np.mean([run['floors']['n'] for run in cell])):.3f} "
                             f"| {math.sqrt(np.mean([run['floors']['effective_n'] for run in cell])):.3f} |")
    lines.append("")
    for seed_arm in arguments.seed_arms:
        for admission_arm in arguments.admission_arms:
            for floor_arm in arguments.floor_arms:
                rows = []
                for noise in arguments.world1_noise:
                    for num_columns in arguments.world1_columns:
                        for correlation in arguments.world1_correlations:
                            cell = [arm for run in runs if run["noise"] == noise and run["columns"] == num_columns
                                    and run["column_correlation"] == correlation for arm in run["arms"]
                                    if arm["seed_arm"] == seed_arm and arm["floor_arm"] == floor_arm
                                    and arm["admission_arm"] == admission_arm]
                            if cell:
                                rows.append(f"| {noise:g} | {num_columns} | {correlation:g} | " + " | ".join(growth_cells(cell)) + " |")
                if not rows:  # the added admission arms are grown for local_peaks only, so other seed arms have no rows
                    continue
                lines += [f"### Seeds `{seed_arm}`, admission `{admission_arm}`, floor `{floor_arm}`", "",
                          f"| noise | n | column correlation | {GROWTH_HEADER} |", "|---" * 12 + "|", *rows, ""]
    return lines


def render_second_world(runs: list[dict], arguments: argparse.Namespace) -> list[str]:
    lines = ["## World 2: co-movement from propagation (9.161 (b))", "",
             f"{PlantSettings().num_modules} planted modules of {PlantSettings().members_per_module} members, one symptom "
             f"each; {arguments.test_perturbations} test perturbations. Cells as in World 1. The reach rule of "
             "9.150 sets the candidates. Resample agreement is measured for the growth without pruning only. Admission "
             "is `centroid` throughout (the `shared_factor` and `min_to_members` admission arms are a World 1 "
             "investigation). The random-group control has the sizes of all the grown modules of the arm; on a pruned "
             "arm it is pruned by the same rule and refit, so the `AUROC, random groups` cell is a random-and-pruned "
             "control of a grown-and-pruned arm.", "",
             "### The worlds", "",
             "Mean over seeds. Spectral radius: of the propagation matrix at kappa before the gain is scaled, against "
             "the uncoupled world's; gain factor: the scaling applied. Co-movement: the mean |cosine| between the "
             "training profiles of adjacent members of a planted module / of a member and an adjacent non-member. True "
             "modules kept: of the planted modules, how many the proposed pruning keeps when it is applied to the head "
             "fitted on them (a control of the pruning, not one of its arms).", "",
             "| kappa | training perturbations | candidates | excluded by reach (planted members) | effective n | floor s, n "
             "| floor s, effective n | spectral radius / uncoupled | gain factor | planted module reached | co-movement inside / boundary "
             "| true modules kept by the pruning |",
             "|---" * 12 + "|"]
    for kappa in arguments.world2_couplings:
        for num_training in arguments.world2_training_sizes:
            cell = [run for run in runs if run["kappa"] == kappa and run["num_training"] == num_training]
            if not cell:
                continue

            def mean_of(key: str, source: str = "description") -> float:
                return float(np.mean([run[source][key] for run in cell]))

            lines.append(f"| {kappa:g} | {num_training} | {mean_of('candidates'):.0f} | {mean_of('excluded_by_reach'):.1f} "
                         f"({mean_of('planted_members_excluded_by_reach'):.1f}) | {mean_of('effective_columns', 'floors'):.1f} "
                         f"| {math.sqrt(mean_of('n', 'floors')):.3f} | {math.sqrt(mean_of('effective_n', 'floors')):.3f} "
                         f"| {mean_of('coupled_spectral_radius_before_scaling'):.3f} / {mean_of('uncoupled_spectral_radius'):.3f} "
                         f"| {mean_of('gain_factor'):.3f} | {mean_of('planted_module_reached_fraction'):.2f} "
                         f"| {np.mean([run['description']['comovement']['inside'] for run in cell]):.3f} / "
                         f"{np.mean([run['description']['comovement']['boundary'] for run in cell]):.3f} "
                         f"| {true_modules_kept(cell)} |")
    lines.append("")
    for seed_arm in arguments.seed_arms:
        for floor_arm in arguments.floor_arms:
            lines += [f"### Seeds `{seed_arm}`, floor `{floor_arm}`", "",
                      f"| kappa | training perturbations | pruning | {GROWTH_HEADER} |", "|---" * 12 + "|"]
            auroc_lines = ["| kappa | training perturbations | pruning | modules grown / kept | random groups grown / kept "
                           "| AUROC, grown | AUROC, true modules | AUROC, random groups | AUROC, planted |", "|---" * 9 + "|"]
            for kappa in arguments.world2_couplings:
                for num_training in arguments.world2_training_sizes:
                    for pruning_arm in arguments.pruning_arms:
                        cell = [arm for run in runs if run["kappa"] == kappa and run["num_training"] == num_training
                                for arm in run["arms"] if arm["seed_arm"] == seed_arm and arm["floor_arm"] == floor_arm
                                and arm["pruning_arm"] == pruning_arm]
                        if not cell:
                            continue
                        lines.append(f"| {kappa:g} | {num_training} | {pruning_arm} | " + " | ".join(growth_cells(cell)) + " |")
                        grown_count = np.mean([arm["grown_before_pruning"] for arm in cell])
                        kept_count = np.mean([arm["modules"] for arm in cell])
                        random_grown = np.mean([arm["random_groups"] for arm in cell])
                        random_kept = np.mean([arm["random_groups_kept"] for arm in cell])
                        auroc_lines.append(
                            f"| {kappa:g} | {num_training} | {pruning_arm} | {grown_count:.1f} / {kept_count:.1f} "
                            f"| {random_grown:.1f} / {random_kept:.1f} "
                            f"| {formatted(mean_and_spread([mean_auroc(arm['auroc']) for arm in cell]), 3)} "
                            f"| {formatted(mean_and_spread([mean_auroc(arm['true_module_auroc']) for arm in cell]), 3)} "
                            f"| {formatted(mean_and_spread([mean_auroc(arm['random_group_auroc']) for arm in cell]), 3)} "
                            f"| {formatted(mean_and_spread([mean_auroc(arm['planted_auroc']) for arm in cell]), 3)} |")
            lines += ["", "The head on each module set: test AUROC, mean over the symptoms, then mean (sd) over seeds. "
                      "The random-group control for a pruned arm is pruned by the same rule and refit.", ""]
            lines += auroc_lines + [""]
    return lines


LEFT_OUT = [
    "Modules are formed once from fixed profiles (9.161 (e)); re-forming them each epoch under the moving average of "
    "9.158 (1), jointly with a trained head, is not run.",
    "World 2's resample agreement is measured for the growth without pruning; the pruned arms are not regrown and "
    "refitted on the resamples.",
    "Each World 2 symptom is driven by one planted module; worlds in which a symptom has several modules, or a module "
    "several symptoms, are not run.",
    "World 1's background nodes carry noise alone, without weak drivers of their own.",
    "The reach rule is exercised in World 2 only, and these worlds have no entry nodes; both exclusions are covered by "
    "tests/test_planted_growth_check.py on small exact cases.",
    "The profiles are formed from one column per perturbation, not 9.158 (5)'s weighted columns of a drug's states.",
    "The head's links are sigmoid links, not the hard-concrete gates of 9.158 (16), and the head reads a module through "
    "the signed mean of its reached members, not the attention of (18).",
]

READINGS = [
    "**The centroid (8).** \"A member's profile is flipped where needed to agree in sign with the module's centroid "
    "before the centroid is formed\": read as the mean of the flipped raw profiles, repeated to a fixed point after each "
    "admission, so a member admitted earlier can change sign when the centroid moves. Not run: the mean of unit-length "
    "profiles, which would weigh every member equally whatever its response's size, and signs fixed at admission.",
    "**N in (10).** \"About log2 N for N candidate nodes\": read as the number of nodes that may be members after the "
    "reach rule and the entry exclusion, recomputed on every resample.",
    "**The seeds' neighbours (9.158's proposal).** \"Nodes whose profile norm exceeds every neighbour's\": read as the "
    "candidate neighbours, strictly, so a candidate with no candidate neighbour is a seed and two neighbours of equal "
    "norm are neither.",
    "**A nonzero link (9.158 (11) and the proposed pruning).** The head's sigmoid links are never zero; a link is counted "
    f"as nonzero above {LINK_OPEN_THRESHOLD:g}, the threshold `experiments/run_planted_head_checks.py` used for its "
    "sigmoid links.",
    "**One module removed at a time (the proposed pruning).** Read as: the gains recomputed after each removal at the "
    "same fitted head, and the head fitted again only once pruning stops.",
]

def session_choices(resamples: int, head_epochs: int) -> list[str]:
    """The choices no ruling fixes, as the page lists them."""
    return [
        "The profile's representation is the propagated response h before any scaling, over the training perturbations, "
        "as the session recommended under 9.158's open item; the head reads the scaled response x = sign(h) log(1 + |h| / s) "
        "of build_world.",
        "The effective n is the participation ratio (sum lambda)^2 / sum lambda^2 of the eigenvalues of the columns' "
        "correlation matrix, the correlation taken across the candidate nodes.",
        "World 1's column correlation: the columns share L = 5 latent factors with weight c (columns = sqrt(1 - c) own + "
        "sqrt(c) mixed factors, unit-norm mixing), so each column keeps its variance.",
        "World 1: eight modules of ten members, two pairs sharing one node; amplitudes uniform on [0.5, 1.5]; signs +1 or -1 "
        "with probability 1/2, redrawn until a module holds both; a shared node carries both modules' terms; background "
        "nodes are noise alone.",
        "World 2: the edges inside a planted module multiplied by kappa; at kappa > 1 the gain scaled so that the "
        "propagation matrix's spectral radius equals the uncoupled world's (build_world's truncated series is finite at any "
        "gain, so this keeps the overall gain and not only finiteness); sources, graph, modules and label draws shared by "
        "every kappa and training size of a seed.",
        "World 2's labels: one symptom per module, its planted value z the mean of the flipped reached true members' x, its "
        "activation sigmoid(alpha z + beta) on every row (the head's own form, no reach step, 9.160 (11)) with beta = "
        "logit(0.05), so that a module whose members do not move is off, and alpha = -beta / q90(z) over every row, so that "
        "the activation is 1/2 at the 90th percentile; link 0.9 and leak 0.05 as build_world's; the planted signs are the "
        "flip of (8) on the true members' profiles over the full largest training set, so that the signs and labels are "
        "fixed for a world independent of the training size. build_world's own activation, sigmoid(4 (z - q75) / sd), was "
        "tried first while building and left out: z is about 0 on most rows here, so q75 is about 0 and a module that does "
        "not move had an activation of about 1/2 (planted AUROC 0.58 to 0.76 at kappa 1, seed 0).",
        "The head: each module's value divided by its root mean square over the training rows (a fixed reparametrisation of "
        "the scale, so that one learning rate serves modules whose values differ in size; while building, a head on the raw "
        "values at Adam 0.02 stopped short of the planted slope, at a training loss of 0.370 against the planted model's "
        "0.317 at kappa 4, seed 0, 1000 training perturbations, and 0.333 in these units at 0.05), a scale and a bias per "
        "module, sigmoid links started at logit -3 (the built head's), leaks started at the base rate, full-batch Adam at "
        f"{PlantSettings().head_learning_rate:g} for {head_epochs} epochs; the "
        "same head for the grown modules, the true modules and the random groups; the random-group control drawn once per "
        "seed/floor arm with the sizes of all the grown modules (before pruning) and, for a pruned arm, pruned by the same "
        "rule and refit, so grown-and-pruned is compared with random-and-pruned.",
        "Admission arms (World 1, added 3 December 2026 for the floor's failure under correlated columns): `centroid` is "
        "9.158 (8); `shared_factor` measures the same |cosine| to the centroid but on profiles with the top "
        f"{PlantSettings().latent_column_factors} principal components of the candidate profiles projected out (the "
        "rule's estimate of the shared latent column factors; the true factors are not given to it), so at correlation 0 "
        "it instead removes that many highest-variance directions; `min_to_members` admits the frontier node whose "
        "smallest |cosine| with any current member is largest, while that squared minimum reaches the floor (more "
        "restrictive, the owner's idea). Both keep the floor of the floor arm, and both are grown for the `local_peaks` "
        "seed arm only (the seed arm the reading compares them against; pairing them with `every_node` would multiply "
        "the World 1 cost for no gain to that comparison). World 2 uses `centroid` only.",
        f"A Jaccard index of at least {MATCHED_JACCARD:g} counts a planted module as recovered (recovered of 8) and a "
        "grown module as matched (grown modules matched), the two reported apart so the grown-module count is not read "
        "as a recovery of the 8 planted modules; sign agreement is reported only where the best match holds at least "
        "two planted members, up to one sign for the whole module.",
        f"Bootstrap: {resamples} resamples of the columns with replacement; n counts the drawn columns, "
        "duplicates included; in World 2 the reach rule and N follow the resampled perturbations, and the planted labels do not change.",
        "Ties in the growth go to the lowest node index; identical modules are kept once in both seed arms; the flip is "
        f"repeated to a fixed point, at most {FLIP_PASS_LIMIT} passes (the JSON counts modules that reach the limit).",
    ]


# ---------------------------------------------------------------------------------------------------------------------
# Report: the follow-up of 9.161 (g)
# ---------------------------------------------------------------------------------------------------------------------

def ratio_rules(thresholds: list[float], near_copy_tests: list[str], adopted_thresholds: list[float],
                largest_removal: int) -> list[RatioRule]:
    """The follow-up's rules (n_over_ratio, every threshold and near-copy test) and then 9.161 (g) as adopted
    (remove_to_limit) at each adopted threshold, the reference."""
    rules = [RatioRule(threshold, test, "n_over_ratio", largest_removal) for threshold in thresholds for test in near_copy_tests]
    rules += [RatioRule(threshold, "limit", "remove_to_limit", largest_removal) for threshold in adopted_thresholds]
    return rules


RATIO_RULE_LEFT_OUT = [
    "The ratio rule is measured on these synthetic worlds only, not on the project's own profiles, which do not exist "
    "yet (9.161 (g) asks for R on them \"once they exist\").",
    "Near-copy columns are exact repeats of a distinct column (the 4 December reading's construction); copies that "
    "carry noise of their own are not run, and World 2 has no near-copy perturbations.",
    "The ratio rule's arms use the centroid admission of 9.158 (8) only (not min_to_members, which 9.161 (i) keeps as "
    "an arm of its own), and they are not pruned (9.161 (h) dropped the pruning). In the near-copy worlds the "
    "shared_factor and min_to_members admission arms are not run, and the growth on the distinct columns alone has no "
    "resamples.",
    "Keeping the components whose removal lowered R before the rule falls back, with the floor at n over the residual's "
    "R, is not run (see the proposals of the ratio rule's section).",
]


def ratio_rule_proposals(arguments: argparse.Namespace) -> list[str]:
    """The ratio rule's open choices, each with the values run, as the page states them for the owner. None is picked."""
    copies = ", ".join(str(copy) for copy in arguments.world1_copies) or "none"
    return [
        f"**The threshold.** Values run: {arguments.ratio_thresholds} for the follow-up's rule"
        f" and {arguments.adopted_ratio_thresholds} for 9.161 (g) as adopted. 1.25 is the value (g) adopted for the "
        "removal (the 4 December reading set it after computing R, and no recovery, on seeds 0 to 2 of World 1); 1.15 is "
        "the reading's check on sensitivity (its section 1.5). Which threshold the follow-up keeps is the owner's.",
        f"**How the rule tells that removal does not bring R to the threshold** (how near-copy columns are told). Values "
        f"run: {arguments.near_copy_tests}. `limit`: no R_k at or below the threshold for k up to the largest removal "
        "(the row's \"remove while that brings the ratio to the threshold, otherwise use n over the ratio\"). "
        "`no_decrease`: also at the first removal that does not lower R, R_k >= R_(k-1) (the reading's guard, its section "
        "1.6 points 1 and 3: \"stop when removal no longer lowers R\", untested there). Which test the rule keeps is the "
        "owner's.",
        f"**The largest removal.** {arguments.largest_removal} components, the K_MAX of the reading's probe, capped at "
        "n - 2; no other value is run.",
        "**What the rule does then.** `n_over_ratio`: nothing is removed and the floor of (10) is computed with n / R_0 "
        "columns, R_0 being R before any removal with n reference columns (the reading's \"otherwise remove nothing and "
        "use n / R in the floor\"). This is the follow-up's rule. `remove_to_limit` is 9.161 (g) as adopted, which has no "
        "second half: where the threshold is never reached it removes the largest removal and keeps the floor at n (as "
        "the probe's median_rule_125 did); it runs as the reference. The other reading of the row's words, keeping the "
        "components whose removal lowered R and then using n over the residual's R, is not run.",
        "**What R is measured on.** The candidate nodes' profiles: R_0 with n reference columns; R_k after the first k "
        "principal components of the mean-centred unit-length candidate profiles are projected out of every profile, "
        "with n - k reference columns (the probe's); the floor's N is the number of candidates as in (10). Seeds are "
        "taken from the profiles the rule leaves, as the shared_factor arm takes them.",
        f"**The near-copy worlds.** World 1 with n / r distinct columns, each repeated r = {copies} times in blocks, "
        f"at n {arguments.world1_copy_columns} and every noise and column correlation of World 1; the reading built "
        "this kind of world at c 0, noise 1 and n 300 (75 distinct columns repeated 4 times). Beside the ratio rule they "
        "run the centroid arms of the floor arms, and the centroid growth on the distinct columns alone with the floor "
        "at n / r (the reading's reference).",
        "**The resamples.** The rule is decided again on each bootstrap resample from that resample's own R, n counting "
        "the drawn columns, duplicates included, as for the other arms. A resample drawn with replacement holds repeated "
        "columns, so the decisions on the resamples are reported beside those on the worlds.",
    ]


def rule_cell(decisions: list[dict]) -> str:
    """Over the decisions given: the mean number of components removed; the mean column count of the floor; and how
    many took each branch of ratio_rule_decision, within the threshold / removed to it / fell back / removed to the
    limit."""
    if not decisions:
        return "n/a"
    branches = [decision["branch"] for decision in decisions]
    counts = [branches.count("within_threshold"), branches.count("removed"),
              sum(branch.startswith("fell_back") for branch in branches), branches.count("limit_reached")]
    removed = float(np.mean([decision["removed"] for decision in decisions]))
    floor_columns = float(np.mean([decision["floor_columns"] for decision in decisions]))
    return f"{removed:.1f}; {floor_columns:.1f}; " + " / ".join(str(count) for count in counts)


def ratio_range(values: list[float]) -> str:
    return f"{np.mean(values):.2f} ({min(values):.2f} to {max(values):.2f})" if values else "n/a"


def rule_decision_tables(cells: list[tuple[str, list[dict]]], key_header: str, rules: list[RatioRule]) -> list[str]:
    """Two tables: the rule's decisions on the worlds and on their resamples, one row per cell of runs."""
    names = [rule.name for rule in rules]
    header = f"| {key_header} | R_0, mean (range) | " + " | ".join(f"`{name}`" for name in names) + " |"
    rule_line = "|---" * (key_header.count("|") + 2 + len(names)) + "|"
    on_worlds, on_resamples = [header, rule_line], [header, rule_line]
    for label, runs in cells:
        records = [run["ratio_rule"] for run in runs]
        on_worlds.append(f"| {label} | {ratio_range([record['ratios'][0] for record in records])} | "
                         + " | ".join(rule_cell([record["decisions"][name] for record in records]) for name in names) + " |")
        resamples = [resample for record in records for resample in record["resamples"]]
        on_resamples.append(f"| {label} | {ratio_range([resample['ratio_0'] for resample in resamples])} | "
                            + " | ".join(rule_cell([resample["decisions"][name] for resample in resamples]) for name in names) + " |")
    return (["Each rule's cell: the mean number of components removed; the mean column count of the floor of (10); and "
             "how many worlds took each branch: within the threshold at R_0 / removed to the threshold / fell back to n / "
             "R_0 / removed to the largest removal without reaching the threshold (`remove_to_limit` only). On the "
             "worlds:", ""] + on_worlds
            + ["", "On their bootstrap resamples (each resample decided from its own R):", ""] + on_resamples + [""])


def world_one_cells(runs: list[dict], arguments: argparse.Namespace, columns: list[int]) -> list[tuple[tuple, list[dict]]]:
    cells = []
    for noise in arguments.world1_noise:
        for num_columns in columns:
            for correlation in arguments.world1_correlations:
                cell = [run for run in runs if run["noise"] == noise and run["columns"] == num_columns
                        and run["column_correlation"] == correlation]
                if cell:
                    cells.append(((noise, num_columns, correlation), cell))
    return cells


def growth_table(title: str, key_header: str, rows: list[tuple[str, list[dict]]]) -> list[str]:
    columns = key_header.count("|") + 1 + GROWTH_HEADER.count("|") + 1
    lines = [f"### {title}", "", f"| {key_header} | {GROWTH_HEADER} |", "|---" * columns + "|"]
    lines += [f"| {label} | " + " | ".join(growth_cells(arms)) + " |" for label, arms in rows if arms]
    return lines + [""]


def rule_arms_of(runs: list[dict], seed_arm: str, name: str) -> list[dict]:
    return [arm for run in runs for arm in run["ratio_rule"]["arms"] if arm["seed_arm"] == seed_arm and arm["rule"] == name]


def render_ratio_rule(first_runs: list[dict], copy_runs: list[dict], second_runs: list[dict],
                      arguments: argparse.Namespace) -> list[str]:
    """The section of the ratio rule, the follow-up of 9.161 (g): its proposals, its decisions and its growth in World
    1, the near-copy worlds and World 2."""
    rules = arguments.rules
    lines = ["## The follow-up of 9.161 (g): the ratio rule as an arm of the check", "",
             "Row 9.161 (g) adopts a correction of (10) for correlated columns keyed to R, the median over pairs of "
             "candidate nodes of the squared cosine of their profiles divided by the median independent profiles of n "
             "columns would give: while R is above the threshold, principal components of the unit-length profiles are "
             "removed one at a time and growth runs on the residual with the floor at n. It leaves to this follow-up "
             "\"a rule doing both (remove while that brings the ratio to the threshold, otherwise use n over the ratio)\", "
             "\"to be built and tested as an arm, with its threshold, before it is relied on\". The rule as built is "
             "`ratio_rule_decision` of `experiments/run_planted_growth_check.py`: within the threshold at R_0 nothing is "
             "removed; otherwise the first k with R_k at or below the threshold is removed with the floor at n; where "
             "removal does not bring R to the threshold, the rule falls back to removing nothing with the floor's column "
             "count n / R_0. Every open choice below is a parameter, the values run are those the row or the 4 December "
             "reading proposes, and none is picked here: each is the owner's. The numbers are reported, not "
             "interpreted; reading them is owed to a Fable pass (9.161's status).", "",
             "### Proposals for the owner: the rule's open choices and the values run", ""]
    lines += [f"- {item}" for item in ratio_rule_proposals(arguments)]
    lines += ["", "The rules run, as the tables name them: " + "; ".join(f"`{rule.name}`" for rule in rules) + ".", ""]
    world_header = "noise | n | column correlation"
    if first_runs:
        cells = world_one_cells(first_runs, arguments, arguments.world1_columns)
        lines += ["### World 1: the rule's decisions", "",
                  "Mean (range) over the world seeds of R_0, and each rule's decision.", ""]
        lines += rule_decision_tables([(f"{noise:g} | {n} | {c:g}", runs) for (noise, n, c), runs in cells], world_header, rules)
        for seed_arm in arguments.seed_arms:
            for rule in rules:
                lines += growth_table(f"World 1, ratio rule `{rule.name}`, seeds `{seed_arm}`", world_header,
                                      [(f"{noise:g} | {n} | {c:g}", rule_arms_of(runs, seed_arm, rule.name))
                                       for (noise, n, c), runs in cells])
    for copies in sorted({run["copies"] for run in copy_runs}):
        runs_of_copies = [run for run in copy_runs if run["copies"] == copies]
        cells = world_one_cells(runs_of_copies, arguments, arguments.world1_copy_columns)
        rows = [(f"{noise:g} | {n} | {c:g}", runs) for (noise, n, c), runs in cells]
        lines += [f"### Near-copy columns, each column repeated {copies} times: the rule's decisions", "",
                  f"World 1 with n / {copies} distinct columns, each repeated {copies} times in blocks; n is the column "
                  "count with the repeats. The planted modules and the graph are those of the world seed. Cells as in "
                  "World 1.", ""]
        lines += rule_decision_tables(rows, world_header, rules)
        for seed_arm in arguments.seed_arms:
            for floor_arm in arguments.floor_arms:
                lines += growth_table(f"Near-copy columns ({copies} copies), seeds `{seed_arm}`, admission `centroid`, "
                                      f"floor `{floor_arm}`", world_header,
                                      [(label, [arm for run in runs for arm in run["arms"] if arm["seed_arm"] == seed_arm
                                                and arm["floor_arm"] == floor_arm and arm["admission_arm"] == "centroid"])
                                       for label, runs in rows])
            lines += growth_table(f"Near-copy columns ({copies} copies), seeds `{seed_arm}`, the distinct columns alone "
                                  f"(n / {copies} columns, floor at n / {copies}, no resamples)", world_header,
                                  [(label, [arm for run in runs for arm in run["distinct_reference"] if arm["seed_arm"] == seed_arm])
                                   for label, runs in rows])
            for rule in rules:
                lines += growth_table(f"Near-copy columns ({copies} copies), ratio rule `{rule.name}`, seeds `{seed_arm}`",
                                      world_header, [(label, rule_arms_of(runs, seed_arm, rule.name)) for label, runs in rows])
    if second_runs:
        rows = []
        for kappa in arguments.world2_couplings:
            for num_training in arguments.world2_training_sizes:
                runs = [run for run in second_runs if run["kappa"] == kappa and run["num_training"] == num_training]
                if runs:
                    rows.append((f"{kappa:g} | {num_training}", runs))
        lines += ["### World 2: the rule's decisions", "",
                  "R on the candidate nodes' training profiles (the propagated response h over the training "
                  "perturbations). The rule's arms are read by the same head as the other arms, beside a random-group "
                  "control with the sizes of the rule's modules, and are not pruned.", ""]
        lines += rule_decision_tables(rows, "kappa | training perturbations", rules)
        for seed_arm in arguments.seed_arms:
            for rule in rules:
                lines += growth_table(f"World 2, ratio rule `{rule.name}`, seeds `{seed_arm}`", "kappa | training perturbations",
                                      [(label, rule_arms_of(runs, seed_arm, rule.name)) for label, runs in rows])
                auroc_lines = ["The head on each module set: test AUROC, mean over the symptoms, then mean (sd) over seeds.", "",
                               "| kappa | training perturbations | modules grown | random groups | AUROC, grown | AUROC, true "
                               "modules | AUROC, random groups | AUROC, planted |", "|---" * 8 + "|"]
                for label, runs in rows:
                    arms = rule_arms_of(runs, seed_arm, rule.name)
                    auroc_lines.append(
                        f"| {label} | {np.mean([arm['modules'] for arm in arms]):.1f} "
                        f"| {np.mean([arm['random_groups'] for arm in arms]):.1f} "
                        f"| {formatted(mean_and_spread([mean_auroc(arm['auroc']) for arm in arms]), 3)} "
                        f"| {formatted(mean_and_spread([mean_auroc(arm['true_module_auroc']) for arm in arms]), 3)} "
                        f"| {formatted(mean_and_spread([mean_auroc(arm['random_group_auroc']) for arm in arms]), 3)} "
                        f"| {formatted(mean_and_spread([mean_auroc(arm['planted_auroc']) for arm in arms]), 3)} |")
                lines += auroc_lines + [""]
    return lines


def ratio_rule_run_lines(arguments: argparse.Namespace, copy_runs: list[dict]) -> list[str]:
    """The Run section's lines for the ratio rule's arms (the follow-up of 9.161 (g)), none when no rule is run."""
    rules = getattr(arguments, "rules", None)
    if not rules:
        return []
    return ["- The ratio rule (the follow-up of 9.161 (g), its own section below): rules "
            + "; ".join(f"`{rule.name}`" for rule in rules)
            + f"; largest removal {arguments.largest_removal}; seed arms {arguments.seed_arms}; centroid admission; no "
            "pruning; in World 1, the near-copy worlds and World 2.",
            f"- Near-copy worlds (World 1 with each column repeated {arguments.world1_copies} times): n "
            f"{arguments.world1_copy_columns}, noise and column correlation as World 1; {len(copy_runs)} worlds."]


def render(first_runs: list[dict], second_runs: list[dict], arguments: argparse.Namespace, stamp: str, commit: str,
           today: str, seconds: float, left_out: list[str], copy_runs: list[dict] | None = None) -> str:
    lines = [f"<!-- {stamp} -->", "", "# Planted check of the growth rule (decision 9.161)", "", stamp, "",
             f"Every number on this page was measured by this run, on {today} at commit {commit}, on synthetic worlds "
             "built by the script. Nothing here is measured on v5 or on any release of the project's graph or labels "
             "(9.160 (5), 9.161 (f)): a result says what the growth rule of 9.158 (8) to (10) does in these worlds, not "
             "what it does on the project's graph. What is planted, the rule as implemented and every measure are in the "
             "docstring of `experiments/run_planted_growth_check.py`. Interpreting these numbers for 9.158 or 9.161 is a "
             "research step for a Fable pass (CLAUDE.md, \"Models\") and is not done here.", "",
             "## Run", "",
             f"- World 1: noise {arguments.world1_noise}, columns n {arguments.world1_columns}, column correlation "
             f"{arguments.world1_correlations}; {len(first_runs)} worlds.",
             f"- World 2: coupling kappa {arguments.world2_couplings}, training perturbations {arguments.world2_training_sizes}; "
             f"{len(second_runs)} worlds.",
             f"- World seeds {arguments.seeds}; seed arms {arguments.seed_arms}; floor arms {arguments.floor_arms}; "
             f"admission arms (World 1) {arguments.admission_arms}; pruning "
             f"arms (World 2) {arguments.pruning_arms}; {arguments.resamples} bootstrap resamples per world; "
             f"head epochs {arguments.head_epochs}; {arguments.num_nodes} nodes; {arguments.test_perturbations} test perturbations in World 2.",
             *ratio_rule_run_lines(arguments, copy_runs or []),
             f"- {seconds:.0f} s with {arguments.workers} workers.",
             f"- Command: `PYTHONPATH=. python experiments/run_planted_growth_check.py {arguments.command_line}`", "",
             "What the run leaves out, so that no cap is silent:", ""]
    lines += [f"- {item}" for item in left_out]
    lines += ["", "## Readings the session chose between", "",
              "Where a ruling or a proposal of 9.158 reads two ways, the run takes the reading named; the other is not run.", ""]
    lines += [f"- {item}" for item in READINGS]
    lines += ["", "## Choices the session made", "", "No ruling fixes these; each is the session's, for the owner to review.", ""]
    lines += [f"- {item}" for item in session_choices(arguments.resamples, arguments.head_epochs)]
    lines.append("")
    if first_runs:
        lines += render_first_world(first_runs, arguments)
    if second_runs:
        lines += render_second_world(second_runs, arguments)
    if getattr(arguments, "rules", None):
        lines += render_ratio_rule(first_runs, copy_runs or [], second_runs, arguments)
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> None:
    from mechanistic_pathway_learning.documentation import provenance_stamp

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--worlds", type=int, nargs="+", default=[1, 2], choices=[1, 2])
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    parser.add_argument("--world1-noise", type=float, nargs="+", default=[0.5, 1.0, 2.0])
    parser.add_argument("--world1-columns", type=int, nargs="+", default=[30, 100, 300, 1000])
    parser.add_argument("--world1-correlations", type=float, nargs="+", default=[0.0, 0.5, 0.9])
    parser.add_argument("--world2-couplings", type=float, nargs="+", default=[1.0, 2.0, 4.0])
    parser.add_argument("--world2-training-sizes", type=int, nargs="+", default=[300, 1000])
    parser.add_argument("--seed-arms", nargs="+", default=list(SEED_ARMS), choices=SEED_ARMS)
    parser.add_argument("--floor-arms", nargs="+", default=list(FLOOR_ARMS), choices=FLOOR_ARMS)
    parser.add_argument("--admission-arms", nargs="+", default=list(ADMISSION_ARMS), choices=ADMISSION_ARMS,
                        help="World 1 only; World 2 always uses centroid")
    parser.add_argument("--pruning-arms", nargs="+", default=list(PRUNING_ARMS), choices=PRUNING_ARMS)
    parser.add_argument("--ratio-thresholds", type=float, nargs="*", default=list(RATIO_THRESHOLDS),
                        help="the ratio rule's thresholds (the follow-up of 9.161 (g)); none runs no follow-up arm")
    parser.add_argument("--near-copy-tests", nargs="*", default=list(NEAR_COPY_TESTS), choices=NEAR_COPY_TESTS,
                        help="how the ratio rule tells that removal does not bring R to the threshold")
    parser.add_argument("--adopted-ratio-thresholds", type=float, nargs="*", default=list(ADOPTED_RATIO_THRESHOLDS),
                        help="thresholds at which 9.161 (g) as adopted (remove_to_limit) runs as the reference")
    parser.add_argument("--largest-removal", type=int, default=LARGEST_REMOVAL,
                        help="the most components the ratio rule removes")
    parser.add_argument("--world1-copies", type=int, nargs="*", default=list(COPIES),
                        help="near-copy worlds: each distinct column repeated this many times; none runs no such world")
    parser.add_argument("--world1-copy-columns", type=int, nargs="+", default=list(COPY_COLUMNS),
                        help="near-copy worlds: n, a multiple of every --world1-copies value")
    parser.add_argument("--resamples", type=int, default=PlantSettings.resamples)
    parser.add_argument("--head-epochs", type=int, default=PlantSettings.head_epochs)
    parser.add_argument("--num-nodes", type=int, default=WorldSettings.num_nodes, help="smaller only for tests")
    parser.add_argument("--test-perturbations", type=int, default=WorldSettings.num_test_perturbations, help="smaller only for tests")
    parser.add_argument("--left-out", nargs="*", default=[], help="further items for \"What the run leaves out\"")
    parser.add_argument("--workers", type=int, default=4, help="worlds run in parallel, one thread each")
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/planted_growth_check.md"))
    parser.add_argument("--json-output", type=Path, default=Path("docs/generated/planted_growth_check.json"))
    arguments = parser.parse_args(argv)
    arguments.command_line = " ".join(sys.argv[1:] if argv is None else argv)
    # the stamp is read before the run, so that a log appended to while it runs does not mark the commit dirty
    stamp = provenance_stamp("experiments/run_planted_growth_check.py", ["synthetic worlds built by the script (no data file)"])
    commit = re.search(r"at commit ([0-9a-f]+(?:-dirty)?)", stamp).group(1)  # the stamp's, "-dirty" included when the tree was
    today = date.today().isoformat()
    world_settings = WorldSettings(num_nodes=arguments.num_nodes, num_test_perturbations=arguments.test_perturbations)
    settings = PlantSettings(resamples=arguments.resamples, head_epochs=arguments.head_epochs)
    rules = ratio_rules(arguments.ratio_thresholds, arguments.near_copy_tests, arguments.adopted_ratio_thresholds,
                        arguments.largest_removal)
    arguments.rules = rules
    for copies in arguments.world1_copies:
        for num_columns in arguments.world1_copy_columns:
            if copies < 2 or num_columns % copies:
                parser.error(f"a near-copy world needs at least 2 copies of whole columns, not {copies} of {num_columns}")
    jobs = []
    if 2 in arguments.worlds:  # the longer jobs first, so the pool's tail is short
        largest = max(arguments.world2_training_sizes)
        jobs += [(2, seed, kappa, num_training, largest, world_settings, settings, arguments.seed_arms, arguments.floor_arms,
                  arguments.pruning_arms, rules)
                 for num_training in sorted(arguments.world2_training_sizes, reverse=True)
                 for kappa in arguments.world2_couplings for seed in arguments.seeds]
    if 1 in arguments.worlds:
        # (columns, copies) pairs, the largest n first; copies 1 is World 1 as before, more is a near-copy world, which
        # runs the centroid admission alone beside the ratio rule
        shapes = [(num_columns, 1) for num_columns in arguments.world1_columns]
        shapes += [(num_columns, copies) for copies in arguments.world1_copies for num_columns in arguments.world1_copy_columns]
        jobs += [(1, seed, noise, num_columns, correlation, world_settings, settings, arguments.seed_arms,
                  arguments.floor_arms, arguments.admission_arms if copies == 1 else ["centroid"], rules, copies)
                 for num_columns, copies in sorted(shapes, reverse=True) for correlation in arguments.world1_correlations
                 for noise in arguments.world1_noise for seed in arguments.seeds]
    started = time.time()
    first_runs, second_runs, copy_runs = [], [], []

    def collect(run: dict) -> None:
        if run["world"] == 2:
            second_runs.append(run)
        else:
            (copy_runs if run.get("copies", 1) > 1 else first_runs).append(run)
        keys = ("world", "seed", "noise", "columns", "column_correlation", "copies", "kappa", "num_training")
        print(json.dumps({key: run[key] for key in keys if key in run}), f"{run['seconds']:.0f} s in the job,",
              f"{time.time() - started:.0f} s elapsed", flush=True)

    if arguments.workers > 1:
        with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool:
            for run in pool.imap_unordered(run_one_job, jobs):
                collect(run)
    else:
        for job in jobs:
            collect(run_one_job(job))
    seconds = time.time() - started
    first_runs.sort(key=lambda run: (run["noise"], run["columns"], run["column_correlation"], run["seed"]))
    copy_runs.sort(key=lambda run: (run["copies"], run["noise"], run["columns"], run["column_correlation"], run["seed"]))
    second_runs.sort(key=lambda run: (run["kappa"], run["num_training"], run["seed"]))
    left_out = LEFT_OUT + (RATIO_RULE_LEFT_OUT if rules else []) + list(arguments.left_out)
    arguments.markdown_output.write_text(render(first_runs, second_runs, arguments, stamp, commit, today, seconds, left_out,
                                                copy_runs))
    arguments.json_output.write_text(json.dumps({
        "stamp": stamp, "commit": commit, "date": today, "command": arguments.command_line, "seconds": seconds,
        "measured_on": "synthetic worlds only; nothing here is measured on v5",
        "world_settings": world_settings.__dict__, "plant_settings": settings.__dict__,
        "matched_jaccard": MATCHED_JACCARD, "link_open_threshold": LINK_OPEN_THRESHOLD, "minimum_reach": MINIMUM_REACH,
        "left_out": left_out, "readings": READINGS, "choices": session_choices(arguments.resamples, arguments.head_epochs),
        "ratio_rule": {"rules": [rule.record() for rule in rules], "proposals": ratio_rule_proposals(arguments),
                       "copies": arguments.world1_copies, "copy_columns": arguments.world1_copy_columns},
        "world1_runs": first_runs, "world1_copy_runs": copy_runs, "world2_runs": second_runs}, indent=1) + "\n")


if __name__ == "__main__":
    main()
