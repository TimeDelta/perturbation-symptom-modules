"""The rerun of the planted head checks of decision 9.158 (16) and (18), as decision 9.159 rules it, with the prices of
an open link of decision 9.160 (2 December 2026).

The checks were built and run on 1 December 2026 (`experiments/run_planted_head_checks.py`, page
`docs/generated/planted_head_checks.md`); as built neither settled its ruling's question (9.159, and the Fable reading
`docs/records/2026-12/planted_head_checks_reading_2026-12-01.md`), and the owner ruled a rerun before the head is built
(9.159 (1)). That script and its page are left as they are, the record of the 1 December run. This script imports the
worlds from `experiments/run_planted_module_readout_test.py` and pieces of the 1 December check from
`experiments/run_planted_head_checks.py` rather than copying them. Nothing here is measured on the project's graph or
labels: the graph, the fields, the modules and the labels are synthetic (9.160 (5)), so a result says what an arm does
in these worlds and not what it does on v5. Interpreting the numbers for 9.158, 9.159 or 9.160 is a research step and
is not done here. Every choice the rulings leave open and this script makes is listed on the page under "Choices the
session made", and every place where a ruling reads two ways under "Readings the session chose between".

Worlds (both checks)
  build_world's world: a Watts-Strogatz ring with signed edges and a node type per node, perturbation fields that are a
  truncated linear response, modules grown along edges, and a planted function z of each module's reached members.
  No reach step (9.160 (11)): a module's planted activation takes the head's own form on every row,
  sigmoid(scale z + bias) with scale = 4 / sd and bias = -4 q75 / sd (q75 and sd over the perturbations that reach the
  module, as build_world takes them), and z = 0 where the module is not reached (9.158 (3)), so an unreached module
  reads sigmoid(bias), as the head reads it. The 1 December worlds multiplied the activation by the module's reach,
  which the head cannot represent (`docs/records/2026-12/weak_links_2026-12-02.md`, section 1). Reach still decides
  which perturbations reach a module, which is what P is counted on (9.160 (4)). Labels are yes or no and observed,
  with no pooling across related symptoms (9.160 (14)) and no graded labels (9.160 (15)), except in the arm of 9.160
  (16) below.

Check A, the links (9.158 (16), 9.159 (2), (8) to (10), (16), (17); 9.160 (1) to (13), (16))
  World: two modules of each of build_world's eight kinds (K = 16) and S = 12 symptoms; each module is linked to 1 to 3
  symptoms placed as `planted_symptoms` of the 1 December check places them, and each placed link is 0.9 or 0.3 with
  probability 1/2 (9.159 (2)); a leak of 0.05 per symptom; labels from the noisy-OR. The readout is fixed to each
  module's planted function of its kind on the members it is read with, through a learned scale and bias per module,
  so that only the links are under test (as on 1 December).
  Layer 1, the price comparison in a fit that can represent the world (9.160 (12)). Representability first: the
  head's form at the true parameters gives the planted probabilities exactly. The joint fit of every scale, bias,
  link (in [0, 1]) and leak minimises the Bernoulli loss plus 9.160's activation price, the normal-prior (sd 10)
  description length of every module's scale and bias (`activation_description_length`); the same fit on the world
  with the reach step is reported beside it. The price is the activation half of 9.160's open-link price ("both flat
  link price per open link plus activation price combined"): without it the loss has no lower bound in a scale that
  sharpens sigmoid(scale z + bias) into a step, so the activations ran away and manufactured chance links (the layer-1
  refit of 3 December 2026, `docs/records/2026-12/layer1_refit_2026-12-03.md`, after the reading's dated addition
  B.1-B.2). Then, with each module's activation held at the joint fit, per symptom: the free fit of its 16 links and
  its leak; each link's profile gain G (the free fit against the same fit with the link at 0, the rest refitted); its
  number cost R; and each price arm's price (the flat per-open-link half). A link is kept when its gain exceeds its
  price, as the price pass and the weak-links pass counted (`docs/records/2026-12/link_price_2026-12-02.md`, section
  3); the subset code by a greedy pass over the gains (sort, keep while the code length of one more link is paid, and
  stop at the first link that does not pay), which is the first local optimum and not always the exact minimum of
  the code (kept_by_price); the data-chosen rate by EM. Also measured there: the evidenced-negatives arm of 9.160 (16) and the cost of a module's
  own numbers (9.160 (8)).
  Layer 2, the head trained with hard-concrete links: one log alpha per link in a HardConcreteNodeGate of shape [K, S].
  Link forms: `gate`, the link is its own gate (9.158 (16)); `gate_times_strength`, a gate times a strength
  sigmoid(strength logit), one more parameter per link (9.159 (17)). Starts (9.159 (8)): log alpha 0, half open, as
  ruled; the built head's expected link, the log alpha whose expected gate is sigmoid(-3); and mostly open, log alpha
  +2. Cost schedules (9.159 (9)), each ending at the full cost: none (full from the first epoch), a linear ramp over
  the first quarter of the epochs, and off for the first quarter then a linear ramp over the second. An epoch is
  `steps_per_epoch` full-batch Adam steps on one membership draw, a fresh gate sample at every step, the module values
  and the number cost formed once at its start (the trainer re-forms modules once per epoch and takes many steps in
  one). Stability (9.159 (10)), on the open set (a link's test-time value above 0) recorded at the end of every epoch:
  links switching per epoch after a burn-in, epochs since the set last changed, and the agreement (Jaccard) of the
  open sets of restarts on one world, a pair of empty sets counting as a failure; secondary, the levelling of the
  deterministic objective and of the predictions over the final epochs. Both values of every link (9.159 (16)): the
  test-time value (Louizos et al.'s estimator) and the expected value (the mean of the training gate distribution),
  with the open set's precision and recall under each; in gate_times_strength each is the gate's value times the
  strength, so a cut-off on the expected value is not comparable between the forms, and each fit also saves the
  gate's two values and the strength apart.

  Prices (nats inside the script; 1 bit = ln 2 nats), each charged on the expected number of open links in training
  (the L0 expectation of HardConcreteNodeGate), and on the test-time open links in the deterministic objective:
    (a) `original`: (1/2) ln P per open link, P the training perturbations (the proposal beside 9.158 (11)).
    (b) the price as ruled (9.160 (1), (2), (7)): a choice cost plus a number cost.
        Choice cost (9.160 (2)), by analogy with 9.158 (10)'s naming cost; three readings, the first ruled by (19):
        `log_candidates`, ln(K S) per open link (a link named among all candidate links, as a member among N nodes);
        `log_symptoms`, ln S per open link (a module names each of its links among the S symptoms); `subset_code`,
        ln(M + 1) + ln C(M, k) for k open links of M = K S candidates (Grunwald and Roos 2019, Example 4).
        Number cost (9.160 (7)): R = -ln of the integral over l in [0, 1] of prior(l) exp(L(l) - max L), L(l) the
        log likelihood of the link's symptom with the link at l and everything else held fixed (the other links at
        their test-time values, the module values, scales, biases and leak at their current values), on a 64-point
        midpoint grid with the prior's exact mass per cell, recomputed once per epoch and held fixed within it with no
        gradient through it; for a closed link it is the price it would pay if opened. The prior on a link's strength
        was open until 25 December 2026, so two arms: `uniform`, Beta(1, 1), and `arcsine`, Beta(1/2, 1/2); the owner
        then ruled Jeffreys' prior, with a bound (9.160). Whether R is smoothed across epochs was open until then too:
        unsmoothed, and one arm with an exponential moving average; the owner ruled that it is not smoothed (9.160).
        P (9.160 (4)): counted over the training perturbations that reach the link's module (as read that epoch), from
        the symptom's yes and no labels there, in both forms, `min` = min(n_yes, n_no) and `harmonic` =
        n_yes n_no / n (P below 1 is taken as 1).
        Readings of how P and R combine (not settled here): `P_cancels`, the number cost is R itself, the exact
        integral already holding the (1/2) ln P it replaces, so P does not enter a link's price; `P_kept`, the number
        cost is (1/2) ln P + R, with P in each of its two forms.
        A reading of the gate form: as a link of 9.158 (16) has no number apart from its gate (9.160 (1)), one arm
        charges the gate form the choice cost alone (`choice_only`); the other arms integrate the gate's value as the
        link's strength.
    (c) `data_chosen` (9.160 (13)): one open rate pi for every candidate link, re-estimated each epoch as the expected
        open share (in layer 1, by EM over the links' evidence, the weak-links pass's "alike" arm), a choice cost of
        ln((1 - pi) / pi) per open link, and the number cost with P cancelling, under the uniform prior in layer 2 and
        under each prior, one arm each, in layer 1 (static_price_arms). In training its
        derivative per open link is the subset code's under the same prior and P reading, to within psi(M - k + 1) -
        psi(k + 1) against ln((M - k) / k), so in layer 2 the two are one arm; both are kept.
  Module numbers (9.160 (8)): a module's scale and bias pay the number cost only, with P the training perturbations
  that reach the module under P_kept and no choice cost; a normal prior of sd 10 on each. This cost, the exact
  integral R over each number (`module_number_costs`), is computed in layer 1 at the joint fit and reported there; in
  layer-2 training it is held fixed within an epoch with no gradient and does not involve a gate, so it is a constant
  that cannot move that fit. The same sd-10 normal prior also enters the layer-1 joint fit itself, as the MAP
  activation price of `activation_description_length` (the open-link price's activation half, added 3 December 2026),
  so the fit the number cost is read at no longer runs the scales away.
  Evidenced negatives (9.160 (16), 9.92), layer 1: a positive-unlabelled label model, the session's design. A pair's
  outcome t is drawn from the noisy-OR; with probability eps the pair is assessed and observed as it is (a yes is a
  positive, a no an evidenced negative); otherwise a yes is labelled positive with propensity c and a no stays
  unlabelled. The likelihood, c known, is log p for a positive, log(1 - p) for an evidenced negative and
  log(1 - c p) for an unlabelled pair. Two arms, evidenced negatives used or treated as unlabelled, at c = 0.5 and eps
  0.1 and 0.3; each is fitted with the propensity that matches how its labels were made: c where the evidenced
  negatives are used, and eps + (1 - eps) c where they are treated as unlabelled, an assessed yes being labelled
  whatever c (`evidenced_negatives_propensity`). Measured as the planted links kept when at most 0, 2 or 5 chance
  links per world are admitted, by how many other planted modules share the link's symptom.

Check B, the attention (9.158 (14), (17), (18); 9.159 (4) to (7), (11) to (15))
  World: build_world's world (four modules of each of its eight kinds), the four least_moved modules of the 1 December
  check, and two kinds added here: `state_weighted`, the mean of the members' values weighted by exp(x on channel 1 /
  2), a weighting by what the member's state reads, which a learned reading can find (the session's design); and
  `spread` (9.159 (7), (14)), modules of synthetic member nodes that move symmetrically about zero, x = d e u with e a
  balanced draw of +1 and -1 per perturbation, u uniform(0.5, 1.5) and d lognormal on the perturbations that reach the
  module, planted as the root mean square of the reached members' values, so that the spread varies while a weighted
  mean with fixed weights stays near zero. Node state of three channels (9.159 (5)): channel 0 is build_world's
  response, channels 1 and 2 truncated linear responses of the same sources at other gains and hop counts; the state
  is s = (x_channels @ E) * g_type, E a fixed random channel expansion and g a fixed positive gain per node type (the
  encoder's `(response @ channel_expansion) * gate`), zero where every channel is zero.
  Conventions (9.159 (4)): the module functions are planted on the unflipped responses, and, in a second world with the
  same graph and responses, on the responses times the flip signs of the true members (formed as in (8) from the
  first 1200 rows, the training rows of the largest size); each arm is run on both.
  Arms, each a scale and bias per module into a sigmoid and the noisy-OR to the module's own symptom:
    `attention_as_ruled` (9.158 (18), 9.159 (15)): a query (q1, q2) per module; key 1 = |v| with no parameter (as ruled
      until 4 December 2026, when 9.159 (18) divided it by the RMS of |v| over the reached members of its node type,
      once per epoch; this check, run before, uses |v|); key 2 =
      a learned reading per node type of the signed node state, read before the flip, w_type . s / |w_type|; a softmax
      over the reached members; the module's value is sum a_i v_i over the flipped v (9.158 (17)). The module's sign is
      carried forward (9.159 (11)): the members are flipped against the epoch's centroid as on 1 December, then the
      module's overall sign is chosen to agree with the centroid of the module it is matched to in the epoch before,
      the match being the previous module with the highest Jaccard index of membership; at test each member's sign is
      taken against the last training epoch's centroid of its matched module.
    `attention_unflipped`: the same without the flip (the comparison of 9.159 (4)).
    `attention_contrast` (9.159 (6), (12)): two attention heads per module, each with its own query and its own scale,
      which may be negative, so that the module's value can be one head minus the other.
    `attention_with_type_key_bias` (9.159 (13)): attention_as_ruled plus a learned bias per node type in key 2; a
      measurement arm only, 9.158 (18) having no key bias.
  Measured per module: the Spearman correlation between the activation logit and the planted value on the test
  perturbations that reach the true module, read on the test membership draw and on the true members; the AUROC beside
  the planted ceiling; the weight share on the most-moved member and the effective number of members; how often a
  whole module reverses between epochs, under the carried sign and under the 1 December rule computed beside it.

What neither check tests: modules re-formed from profiles (churn is random replacement around the true modules at a
set rate, identity kept); the encoder (the fields are fixed functions of the sources); the threshold's value (1e-10);
the pruning and the members' description length; and, in check A, the readout, which is fixed to the planted function.

Writes docs/generated/planted_head_checks_rerun.md and .json. Run from the repository root:
  PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py --workers 4
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import multiprocessing
import shlex
import sys
import time
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path

import numpy as np
import torch
from scipy.optimize import minimize, minimize_scalar
from scipy.special import betainc, betaln
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
from torch import Tensor, nn

from experiments.run_planted_head_checks import (
    BUILT_INITIAL_LINK_LOGIT,
    HALF_OPEN_LOG_ALPHA,
    LEAST_MOVED,
    PROBABILITY_FLOOR,
    SMALLEST_NORM,
    LinkCheckSettings,
    entry_loss,
    jaccard,
    least_moved_value,
    log_alpha_with_expected_gate,
    masked_softmax,
    member_signs_against_centroid,
    module_value_of_kind,
    planted_activation,
    planted_function_values,
    planted_symptoms,
    trimmed_rows,
    with_least_moved_modules,
)
from experiments.run_planted_module_readout_test import (
    MODULE_KINDS,
    PlantedWorld,
    WorldSettings,
    build_world,
    churned_members,
    gathered_inputs,
    grow_connected_module,
    masked_statistic,
    ring_with_shortcuts,
    trimmed_world,
    truncated_linear_response,
)
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import (
    HARD_CONCRETE_STRETCH_HIGH,
    HARD_CONCRETE_STRETCH_LOW,
    HardConcreteNodeGate,
)

STRONG_LINK, WEAK_LINK = 0.9, 0.3  # 9.159 (2): links of 0.3 planted beside 0.9
# 9.159 (8)'s "mostly open" start, the 1 December reading's probe: expected gate 0.857 (HardConcreteNodeGate's
# expected_gate; that reading wrote "about 0.82")
MOSTLY_OPEN_LOG_ALPHA = 2.0
STARTS = ("half_open", "built_expected_link", "mostly_open")  # 9.159 (8); half_open is the ruled start
SCHEDULES = ("none", "ramp", "delay_then_ramp")  # 9.159 (9); each ends at the full cost
LINK_FORMS = ("gate", "gate_times_strength")  # 9.158 (16) and 9.159 (17)
CHOICE_READINGS = ("log_candidates", "log_symptoms", "subset_code")  # 9.160 (2); (19) ruled log_candidates on 4 December 2026
STRENGTH_PRIORS = {"uniform": (1.0, 1.0), "arcsine": (0.5, 0.5)}  # 9.160 (7) arms, Beta(a, b); Jeffreys with a bound ruled 25 December 2026
P_FORMS = ("min", "harmonic")  # 9.160 (4)
P_READINGS = ("P_cancels", "P_kept")  # whether (1/2) ln P stays beside an exact R; not settled here
GRID_POINTS = 64
MODULE_NUMBER_PRIOR_SD = 10.0  # 9.160 (8): the prior on a module's scale and bias, the session's choice
SMOOTHING_WEIGHT = 0.9  # the smoothed-R arm: weight on the earlier average
EXPECTED_OPEN_THRESHOLD = 0.5  # a second open set under the expected value, beside "expected value above 0"
LEAK_COST_BOUNDS = (1e-6, 10.0)  # the leak as c = -ln(1 - leak), as the weak-links pass fits it
STATE_WEIGHTED, SPREAD = "state_weighted", "spread"
ATTENTION_KINDS = MODULE_KINDS + (LEAST_MOVED, STATE_WEIGHTED, SPREAD)
ATTENTION_ARMS = ("attention_as_ruled", "attention_unflipped", "attention_contrast", "attention_with_type_key_bias")
CONVENTIONS = ("unflipped", "flipped")  # 9.159 (4)
STATE_WEIGHT_SCALE = 0.5  # state_weighted: weight exp(0.5 x_channel1)
# separate random streams for what this script adds, so build_world's own draws are untouched
STRENGTH_STREAM, LABEL_STREAM, OBSERVATION_STREAM = 31_000, 32_000, 33_000
STATE_WEIGHTED_STREAM, SPREAD_STREAM, CHANNEL_STREAM, ATTENTION_LABEL_STREAM = 34_000, 35_000, 36_000, 37_000


@dataclass(frozen=True)
class LinkRerunSettings:
    epochs: int = 400
    steps_per_epoch: int = 10
    learning_rate: float = 0.02  # the built trainer's --link-learning-rate default, as on 1 December
    burn_in_fraction: float = 0.6  # every schedule is at the full cost by half the epochs
    levelling_window: int = 40
    initial_strength_logit: float = 2.0  # gate_times_strength: strength about 0.88, near the gate form's start
    label_propensity: float = 0.5  # 9.160 (16)'s arm: c (the arm treating evidenced negatives as unlabelled fits eps + (1 - eps) c)
    assessment_rates: tuple = (0.1, 0.3)  # 9.160 (16)'s arm: eps


@dataclass(frozen=True)
class AttentionRerunSettings:
    state_width: int = 8
    channels: int = 3
    channel_gains: tuple = (0.8, 0.8, 0.4)  # channel 0 is build_world's (gain 0.8, 5 hops)
    channel_hops: tuple = (5, 2, 5)
    smallest_state_gain: float = 0.5
    largest_state_gain: float = 1.5
    flip_passes: int = 3
    epochs: int = 600
    learning_rate: float = 0.02
    spread_reach_probability: float = 0.6
    second_head_query_sd: float = 0.5  # attention_contrast: the second head starts at a random query and scale 0


# ---------------------------------------------------------------------------------------------------------------------
# Worlds without the reach step (9.160 (11))
# ---------------------------------------------------------------------------------------------------------------------

def planted_activation_parameters(planted_value: Tensor, module_reached: Tensor, settings: WorldSettings) -> tuple[Tensor, Tensor]:
    """Per module, the scale and bias with sigmoid(scale z + bias) = sigmoid(steepness (z - q) / sd): q the planted
    quantile and sd the spread of z over the perturbations that reach the module, as build_world takes them."""
    num_modules = planted_value.shape[1]
    scale, bias = torch.zeros(num_modules, dtype=planted_value.dtype), torch.zeros(num_modules, dtype=planted_value.dtype)
    for k in range(num_modules):
        reached_values = planted_value[module_reached[:, k], k]
        threshold = torch.quantile(reached_values, settings.planted_activation_quantile)
        spread = reached_values.std().clamp_min(1e-6)
        scale[k] = settings.planted_activation_steepness / spread
        bias[k] = -settings.planted_activation_steepness * threshold / spread
    return scale, bias


def activation_without_reach_step(planted_value: Tensor, module_reached: Tensor, settings: WorldSettings) -> Tensor:
    """[P, K]: the head's own form on every row (9.160 (11)). An unreached module has z = 0 (9.158 (3)) and so reads
    sigmoid(bias), as the head does; `planted_activation` of the 1 December check gives it 0."""
    scale, bias = planted_activation_parameters(planted_value, module_reached, settings)
    return torch.sigmoid(scale * planted_value + bias)


def noisy_or_probability(activation: Tensor, links: Tensor, leak: float) -> Tensor:
    """[P, S] from activation [P, K] and links [K, S]: 1 - (1 - leak) prod_k (1 - link a)."""
    log_complement = math.log1p(-leak) + torch.log1p(-(links[None] * activation[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)).sum(dim=1)
    return -torch.expm1(log_complement)


@dataclass
class LinkWorld:
    """Check A's world over a planted world, trimmed to one training size and the common test rows."""
    world: PlantedWorld
    planted_strength: np.ndarray  # [K, S]: 0, WEAK_LINK or STRONG_LINK
    true_scale: Tensor  # [K]
    true_bias: Tensor  # [K]
    leak: float
    activation: Tensor  # [P, K], the head's form
    symptom_probability: Tensor  # [P, S]
    symptom_labels: Tensor  # [P, S]
    probability_with_reach_step: Tensor  # [P, S]: the same links on the 1 December activation
    labels_with_reach_step: Tensor  # [P, S], drawn with the same uniforms
    observations: dict  # eps -> [P, S] codes: 1 positive, 0 unlabelled, -1 evidenced negative


def link_world(seed: int, largest_training_size: int, num_training: int, world_settings: WorldSettings,
               settings: LinkRerunSettings) -> LinkWorld:
    total = largest_training_size + world_settings.num_test_perturbations
    world = build_world(world_settings, total, seed)
    placement = planted_symptoms(world, world_settings, LinkCheckSettings(), seed).planted_links  # as placed on 1 December
    strength = placement * np.where(np.random.default_rng([seed, STRENGTH_STREAM]).random(placement.shape) < 0.5, STRONG_LINK, WEAK_LINK)
    scale, bias = planted_activation_parameters(world.planted_value, world.planted_module_reached, world_settings)
    activation = torch.sigmoid(scale * world.planted_value + bias)
    links = torch.from_numpy(strength).float()
    probability = noisy_or_probability(activation, links, world_settings.planted_leak)
    uniforms = torch.from_numpy(np.random.default_rng([seed, LABEL_STREAM]).random(tuple(probability.shape))).float()
    labels = (uniforms < probability).float()
    old_probability = noisy_or_probability(planted_activation(world.planted_value, world.planted_module_reached, world_settings),
                                           links, world_settings.planted_leak)
    old_labels = (uniforms < old_probability).float()
    observations = {}
    for eps in settings.assessment_rates:
        generator = np.random.default_rng([seed, OBSERVATION_STREAM, int(round(1000 * eps))])
        assessed = torch.from_numpy(generator.random(tuple(labels.shape)) < eps)
        labelled = torch.from_numpy(generator.random(tuple(labels.shape)) < settings.label_propensity)
        yes = labels > 0.5
        code = torch.zeros(labels.shape, dtype=torch.int8)
        code[yes & (assessed | labelled)] = 1
        code[~yes & assessed] = -1
        observations[eps] = code
    rows = trimmed_rows(total, num_training, world_settings.num_test_perturbations)
    return LinkWorld(trimmed_world(world, num_training, world_settings.num_test_perturbations), strength, scale, bias,
                     world_settings.planted_leak, activation[rows], probability[rows], labels[rows],
                     old_probability[rows], old_labels[rows], {eps: code[rows] for eps, code in observations.items()})


# ---------------------------------------------------------------------------------------------------------------------
# The number cost (9.160 (7)) and P (9.160 (4))
# ---------------------------------------------------------------------------------------------------------------------

def strength_grid(points: int = GRID_POINTS, dtype=torch.float64) -> Tensor:
    return (torch.arange(points, dtype=dtype) + 0.5) / points


def prior_log_mass(prior: str, points: int = GRID_POINTS) -> Tensor:
    """The log of the prior's exact mass in each midpoint cell of [0, 1] (Beta CDF differences), so that a prior with an
    integrable singularity at 0 or 1, as the arcsine has, is integrated without the midpoint rule's error there."""
    a, b = STRENGTH_PRIORS[prior]
    edges = np.linspace(0.0, 1.0, points + 1)
    return torch.from_numpy(np.log(np.diff(betainc(a, b, edges))))


def link_log_likelihood_grid(activation: Tensor, links: Tensor, leak_logit: Tensor, labels: Tensor, grid: Tensor) -> Tensor:
    """[G + 2, K, S]: the log likelihood of symptom s's labels with link (k, s) set to each grid point and then to 0 and
    to 1, every other link, the activations and the leak held as given. activation [P, K], links [K, S], leak_logit
    [S], labels [P, S] in {0, 1}. Negatives are summed by one product per point; positives row by row."""
    points = torch.cat([grid, grid.new_tensor([0.0, 1.0])])
    term = (links[None] * activation[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
    log_one_minus = torch.log1p(-term)  # [P, K, S]
    log_survival = nn.functional.logsigmoid(-leak_logit)[None] + log_one_minus.sum(dim=1)  # [P, S]
    without = log_survival[:, None, :] - log_one_minus  # [P, K, S]: log(1 - p) with link (k, s) removed
    negative = 1.0 - labels
    log_link = torch.log1p(-(points[:, None, None] * activation[None]).clamp(max=1 - PROBABILITY_FLOOR))  # [G2, P, K]
    result = torch.einsum("ps,gpk->gks", negative, log_link) + (negative[:, None, :] * without).sum(dim=0)[None]
    rows, symptoms = torch.nonzero(labels > 0.5, as_tuple=True)
    without_positive = without[rows, :, symptoms]  # [n_positive, K]
    for g in range(points.shape[0]):
        log_survival_here = (without_positive + log_link[g][rows]).clamp(max=-1e-12)
        result[g].index_add_(1, symptoms, torch.log(-torch.expm1(log_survival_here)).T)
    return result


def refined_maximum(values: Tensor) -> Tensor:
    """The maximum over the first axis, refined by a parabola through the largest point and its neighbours."""
    points = values.shape[0]
    index = values.argmax(dim=0).clamp(1, points - 2)[None]
    y0, y1, y2 = values.gather(0, index - 1)[0], values.gather(0, index)[0], values.gather(0, index + 1)[0]
    curvature = y0 - 2 * y1 + y2
    offset = (y0 - y2) / (2 * curvature.clamp(max=-1e-30))
    vertex = y1 - (y2 - y0) ** 2 / (8 * curvature.clamp(max=-1e-30))
    refined = torch.where((curvature < 0) & (offset.abs() <= 1), vertex, y1)
    return torch.maximum(refined, values.max(dim=0).values)


def number_cost(grid_values: Tensor, prior: str, known_maximum: Tensor | None = None) -> Tensor:
    """R = max L - ln sum_cells mass * exp(L), the exact one-dimensional integral over the link's strength under the
    prior (9.160 (7)), from link_log_likelihood_grid's [G + 2, K, S]. known_maximum, where the caller knows the
    maximiser's value exactly (a converged fit), is used if larger than the grid's."""
    middle, ends = grid_values[:-2], grid_values[-2:]
    best = torch.maximum(refined_maximum(middle), ends.max(dim=0).values)
    if known_maximum is not None:
        best = torch.maximum(best, known_maximum)
    log_mass = prior_log_mass(prior, middle.shape[0]).to(middle.dtype)
    return best - torch.logsumexp(middle + log_mass[:, None, None], dim=0)


def label_counts_on_reaching_rows(module_reached: Tensor, labels: Tensor) -> tuple[Tensor, Tensor]:
    """n_yes, n_no [K, S]: symptom s's yes and no labels over the training perturbations that reach module k."""
    reach = module_reached.to(labels.dtype)
    yes = reach.T @ labels
    return yes, reach.T @ (1.0 - labels)


def label_count_p(n_yes: Tensor, n_no: Tensor, form: str) -> Tensor:
    """9.160 (4): min(n_yes, n_no), or n_yes n_no / n, the information n yes-or-no labels carry about a log-odds; at
    least 1, so that (1/2) ln P is never negative."""
    if form == "min":
        value = torch.minimum(n_yes, n_no)
    elif form == "harmonic":
        value = n_yes * n_no / (n_yes + n_no).clamp_min(1.0)
    else:
        raise ValueError(f"unknown P form {form!r}")
    return value.clamp_min(1.0)


def choice_cost_per_link(reading: str, num_modules: int, num_symptoms: int) -> float:
    """9.160 (2)'s cost of naming an open link, in nats, for the readings that charge each link alike."""
    if reading == "log_candidates":
        return math.log(num_modules * num_symptoms)
    if reading == "log_symptoms":
        return math.log(num_symptoms)
    raise ValueError(f"{reading!r} is not charged per link")


def subset_code_length(open_count: Tensor | float, candidates: int) -> Tensor:
    """ln(M + 1) + ln C(M, k) nats: the number of open links, then which ones (Grunwald and Roos 2019, Example 4);
    differentiable in k through lgamma so that it can take the expected open count."""
    k = torch.as_tensor(open_count, dtype=torch.float64)
    return (math.log(candidates + 1) + math.lgamma(candidates + 1) - torch.lgamma(k + 1) - torch.lgamma(candidates - k + 1))


@dataclass(frozen=True)
class PriceArm:
    kind: str  # original | ruled | choice_only | data_chosen
    choice: str | None = None
    prior: str | None = None
    p_reading: str | None = None
    p_form: str | None = None
    smoothed: bool = False

    @property
    def name(self) -> str:
        if self.kind == "original":
            return "a: (1/2) ln P"
        if self.kind == "choice_only":
            return f"b: {self.choice}, no number cost"
        if self.kind == "data_chosen":
            return f"c: data-chosen rate, {self.prior}"
        text = f"b: {self.choice}, {self.prior}, {self.p_reading}"
        if self.p_reading == "P_kept":
            text += f" ({self.p_form})"
        return text + (", R smoothed" if self.smoothed else "")

    @property
    def needs_number_cost(self) -> bool:
        return self.kind in ("ruled", "data_chosen")


def static_price_arms() -> list[PriceArm]:
    """Every price arm of layer 1: each reading crossed with each prior and P form, and the references."""
    arms = [PriceArm("original")]
    for choice in CHOICE_READINGS:
        for prior in STRENGTH_PRIORS:
            arms.append(PriceArm("ruled", choice, prior, "P_cancels"))
            arms += [PriceArm("ruled", choice, prior, "P_kept", form) for form in P_FORMS]
    arms += [PriceArm("data_chosen", None, prior, "P_cancels") for prior in STRENGTH_PRIORS]
    arms += [PriceArm("choice_only", choice) for choice in CHOICE_READINGS]
    return arms


BASE_TRAINED_ARM = PriceArm("ruled", "log_candidates", "uniform", "P_cancels")  # the reference of the sweeps, not a ruling


def trained_price_arms() -> list[PriceArm]:
    """The price arms of layer 2: the reference of the sweeps, and each reading varied from it one at a time. The
    subset-code arm and the data-chosen arm are one arm in training, their derivatives per link agreeing to within the
    difference between psi and ln (SAME_ARM_IN_TRAINING_TEXT); both are kept."""
    return [BASE_TRAINED_ARM,
            PriceArm("original"),
            replace(BASE_TRAINED_ARM, choice="log_symptoms"),
            replace(BASE_TRAINED_ARM, choice="subset_code"),
            replace(BASE_TRAINED_ARM, prior="arcsine"),
            replace(BASE_TRAINED_ARM, p_reading="P_kept", p_form="min"),
            replace(BASE_TRAINED_ARM, p_reading="P_kept", p_form="harmonic"),
            replace(BASE_TRAINED_ARM, smoothed=True),
            PriceArm("data_chosen", None, "uniform", "P_cancels"),
            PriceArm("choice_only", "log_candidates")]


def per_link_price(arm: PriceArm, number: Tensor | None, p_counts: dict | None, num_training: int,
                   num_modules: int, num_symptoms: int, open_rate: float | None = None) -> Tensor:
    """[K, S] nats charged per open link, the subset code's part excepted (it is not per link). number is R [K, S]."""
    shape = (num_modules, num_symptoms)
    if arm.kind == "original":
        return torch.full(shape, 0.5 * math.log(num_training), dtype=torch.float64)
    if arm.kind == "choice_only":
        cost = 0.0 if arm.choice == "subset_code" else choice_cost_per_link(arm.choice, num_modules, num_symptoms)
        return torch.full(shape, cost, dtype=torch.float64)
    price = number.to(torch.float64).clone()
    if arm.p_reading == "P_kept":
        price = price + 0.5 * torch.log(p_counts[arm.p_form].to(torch.float64))
    if arm.kind == "data_chosen":
        rate = min(max(open_rate, 1.0 / (num_modules * num_symptoms)), 1.0 - 1.0 / (num_modules * num_symptoms))
        return price + math.log((1.0 - rate) / rate)
    if arm.choice != "subset_code":
        price = price + choice_cost_per_link(arm.choice, num_modules, num_symptoms)
    return price


# ---------------------------------------------------------------------------------------------------------------------
# Check A, layer 1: the price comparison in a fit that can represent the world (9.160 (12))
# ---------------------------------------------------------------------------------------------------------------------

def head_form_loss(module_value: Tensor, labels: Tensor, scale: Tensor, bias: Tensor, links: Tensor, leak_cost: Tensor) -> Tensor:
    """The summed Bernoulli loss of the head's form: sigmoid(scale z + bias) into the noisy-OR with leak 1 - exp(-c).

    The Bernoulli loss alone, with no price: the activation price of 9.160 is added on top in `joint_fit`'s objective
    (`activation_description_length`), not here, so that this stays the pure loss that `module_number_costs` and the
    representability comparison read."""
    activation = torch.sigmoid(scale * module_value + bias)
    term = (links[None] * activation[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
    probability = -torch.expm1(-leak_cost[None] + torch.log1p(-term).sum(dim=1))
    return entry_loss(probability, labels)


def activation_description_length(scale: Tensor, bias: Tensor, prior_sd: float = MODULE_NUMBER_PRIOR_SD) -> Tensor:
    """The activation half of decision 9.160's open-link price ("both flat link price per open link plus activation
    price combined"): the description-length cost in nats of every module's two activation numbers (its scale and its
    bias), the ideal code length -ln N(v; 0, prior_sd^2) of each under a normal prior of sd prior_sd about 0, summed
    over all modules. Per number it is 0.5 (v / prior_sd)^2 + ln(prior_sd sqrt(2 pi)) -- exactly minus the `log_prior`
    of `one_number_cost` -- so it grows with the square of a number's magnitude and a scale that sharpens
    sigmoid(scale z + bias) into a step is no longer free. This is the single documented choice for the price's form:
    the MAP version of the same sd-prior_sd normal prior that `module_number_costs` reports per module as the exact
    integral R (9.160 (8)). It is added to the loss in `joint_fit`'s objective (so it regularises the joint fit of the
    activations and links); the flat per-open-link half is charged in the scoring by `per_link_price`, unchanged.
    prior_sd is MODULE_NUMBER_PRIOR_SD (10), the magnitude 9.160 (8) already assumes for a module's scale and bias."""
    numbers = scale.numel() + bias.numel()
    return 0.5 * ((scale / prior_sd) ** 2 + (bias / prior_sd) ** 2).sum() + numbers * math.log(prior_sd * math.sqrt(2 * math.pi))


JOINT_FIT_TOLERANCE = 1e-3  # nats: the joint fit stops when the objective falls by less than this ...
JOINT_FIT_WINDOW = 1000  # ... over this many L-BFGS-B iterations
JOINT_FIT_CAP = 100_000  # iterations; four fits of a probe on 3 December 2026 stopped after 10,871 to 23,445


def joint_fit(module_value: Tensor, labels: Tensor, start: dict, iterations: int = JOINT_FIT_CAP, free_links: bool = True,
              tolerance: float = JOINT_FIT_TOLERANCE, window: int = JOINT_FIT_WINDOW) -> dict:
    """The scales, biases, links (bounded to [0, 1]) and leaks of the head's form fitted jointly by L-BFGS-B; with
    free_links False the links are held at the start's (the weak-links pass's set-up, `check_oracle.py`).

    The objective minimised is the Bernoulli loss plus the activation price of 9.160 (`head_form_loss +
    activation_description_length`), the normal-prior (sd MODULE_NUMBER_PRIOR_SD) description length of every module's
    scale and bias. Without it the loss is not bounded below in a scale that sharpens the sigmoid into a step, so the
    activations ran away (scales to hundreds) and manufactured chance links
    (`docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md`, dated addition B.1-B.2); the price caps
    the sharpening. Returns the fitted parameters; `objective`, the minimised value; `loss`, the Bernoulli loss alone
    at the fit (what the representability comparison reads); and `activation_price`, the price at the fit.

    The fit runs until its objective falls by less than `tolerance` nats over the last `window` iterations, or until
    L-BFGS-B stops by its own rules (no further reduction at machine precision, ftol 0; every projected gradient
    component below 1e-6), with `iterations` as the cap. Returns, beside the fit, the iterations, whether it converged
    (stopped by the criterion or L-BFGS-B's own convergence, not by the cap or a failed line search) and why it
    stopped. Until 3 December 2026 the fit stopped at 2000 iterations (ftol 1e-11, gtol 1e-6) and carried no activation
    price; 39 of the 40 fits of the two starts in the run at commit 9fa9515 stopped there, and the layer-1 refit
    (`docs/records/2026-12/layer1_refit_2026-12-03.md`) added the price and ran to this criterion."""
    module_value, labels = module_value.double(), labels.double()
    num_modules, num_symptoms = start["links"].shape
    held_links = start["links"].double()
    link_count = num_modules * num_symptoms if free_links else 0
    sizes = [num_modules, num_modules, link_count, num_symptoms]
    x0 = np.concatenate([start["scale"].double().numpy(), start["bias"].double().numpy(),
                         held_links.numpy().ravel() if free_links else np.zeros(0), start["leak_cost"].double().numpy()])
    bounds = [(None, None)] * (2 * num_modules) + [(0.0, 1.0)] * link_count + [LEAK_COST_BOUNDS] * num_symptoms

    def unpack(x: Tensor) -> list[Tensor]:
        parts = list(torch.split(x, sizes))
        parts[2] = parts[2].reshape(num_modules, num_symptoms) if free_links else held_links
        return parts

    def loss_and_gradient(x: np.ndarray):
        tensor = torch.from_numpy(x).requires_grad_(True)
        scale, bias, links, leak_cost = unpack(tensor)
        objective = head_form_loss(module_value, labels, scale, bias, links, leak_cost) + activation_description_length(scale, bias)
        objective.backward()
        return objective.item(), tensor.grad.numpy()

    objectives = []

    def stop_when_level(intermediate_result) -> None:
        objectives.append(float(intermediate_result.fun))
        if len(objectives) > window and objectives[-1 - window] - objectives[-1] < tolerance:
            raise StopIteration

    result = minimize(loss_and_gradient, x0, jac=True, method="L-BFGS-B", bounds=bounds, callback=stop_when_level,
                      options={"maxiter": iterations, "maxfun": 4 * iterations, "ftol": 0.0, "gtol": 1e-6})
    scale, bias, links, leak_cost = unpack(torch.from_numpy(result.x))
    loss = float(head_form_loss(module_value, labels, scale, bias, links, leak_cost))  # the Bernoulli loss alone, price removed
    price = float(activation_description_length(scale, bias))
    # status 99: the callback's criterion; 0: L-BFGS-B's own convergence; 1: the cap; 2: a failed line search
    stop = {99: "objective change", 0: "L-BFGS-B convergence", 1: "cap"}.get(int(result.status), "abnormal")
    return {"loss": loss, "objective": float(result.fun), "activation_price": price,
            "scale": scale, "bias": bias, "links": links, "leak_cost": leak_cost,
            "iterations": int(result.nit), "converged": stop in ("objective change", "L-BFGS-B convergence"), "stop": stop,
            "message": str(result.message)}


def symptom_negative_log_likelihood(x: np.ndarray, free: np.ndarray, fixed_links: np.ndarray, activation: np.ndarray,
                                    positive: np.ndarray, negative: np.ndarray, unlabelled: np.ndarray, propensity: float):
    """One symptom's loss and gradient in its free links and leak cost c (the last entry of x): 1 - p = exp(m),
    m = -c + sum_k ln(1 - l_k a_k). A positive row adds ln p, a negative row (observed no, or evidenced negative) m, and
    an unlabelled row ln(1 - c_label p); the three row sets are 0/1 weights."""
    links = fixed_links.copy()
    links[free] = x[:-1]
    term = np.minimum(links[None] * activation, 1 - PROBABILITY_FLOOR)
    m = np.minimum(-x[-1] + np.log1p(-term).sum(axis=1), -1e-12)
    exp_m = np.exp(m)
    log_p = np.log(-np.expm1(m))
    log_likelihood = (positive * log_p + negative * m).sum()
    d_m = positive * (-exp_m / (-np.expm1(m))) + negative
    if unlabelled.any():  # only here, since at propensity 1 the term is ln(exp(m)) and its form below divides by 0
        log_likelihood += (unlabelled * np.log1p(-propensity * (1.0 - exp_m))).sum()
        d_m = d_m + unlabelled * (propensity * exp_m / (1.0 - propensity * (1.0 - exp_m)))
    d_links = (d_m[:, None] * (-activation / (1.0 - term))).sum(axis=0)
    return -log_likelihood, -np.concatenate([d_links[free], [-d_m.sum()]])


def fit_symptom(activation: np.ndarray, rows: tuple, start_links: np.ndarray, start_leak_cost: float,
                fixed: dict | None = None, propensity: float = 1.0) -> tuple[float, np.ndarray, float]:
    """The free fit of one symptom's links (in [0, 1]) and leak, links in `fixed` held at their values; returns the log
    likelihood, the links and the leak cost."""
    fixed = fixed or {}
    num_modules = activation.shape[1]
    free = np.array([k for k in range(num_modules) if k not in fixed], dtype=int)
    fixed_links = np.zeros(num_modules)
    for k, value in fixed.items():
        fixed_links[k] = value
    x0 = np.concatenate([np.clip(start_links[free], 0.0, 1.0), [np.clip(start_leak_cost, *LEAK_COST_BOUNDS)]])
    result = minimize(symptom_negative_log_likelihood, x0, args=(free, fixed_links, activation, *rows, propensity), jac=True,
                      method="L-BFGS-B", bounds=[(0.0, 1.0)] * len(free) + [LEAK_COST_BOUNDS],
                      options={"maxiter": 1000, "ftol": 1e-12, "gtol": 1e-8})
    links = fixed_links.copy()
    links[free] = result.x[:-1]
    return -float(result.fun), links, float(result.x[-1])


def observed_rows(labels: np.ndarray) -> tuple:
    return labels, 1.0 - labels, np.zeros_like(labels)


def positive_unlabelled_rows(code: np.ndarray, use_evidenced_negatives: bool) -> tuple:
    """9.160 (16)'s arm: positives, evidenced negatives (used as no, or else as unlabelled) and unlabelled pairs."""
    positive = (code == 1).astype(float)
    evidenced = (code == -1).astype(float)
    unlabelled = (code == 0).astype(float)
    if use_evidenced_negatives:
        return positive, evidenced, unlabelled
    return positive, np.zeros_like(evidenced), unlabelled + evidenced


def evidenced_negatives_propensity(use_evidenced_negatives: bool, assessment_rate: float, label_propensity: float) -> float:
    """The propensity each arm of 9.160 (16) is fitted with, the one that matches how its labels were made. A yes is
    labelled positive when assessed (eps) or, if not, with propensity c. Using the evidenced negatives, the pairs left
    unlabelled are the unassessed ones, labelled with c: P(positive) = p (eps + (1 - eps) c), P(evidenced negative) =
    eps (1 - p), P(unlabelled) = (1 - eps)(1 - c p), so c is the propensity. Treating the evidenced negatives as
    unlabelled, P(positive) = p (eps + (1 - eps) c) and P(not positive) = 1 - (eps + (1 - eps) c) p, so the propensity
    is eps + (1 - eps) c (0.55 and 0.65 at c = 0.5 and eps 0.1 and 0.3). Until the correction of 3 December 2026 the
    second arm was fitted with c (the page at commit 9fa9515, which the Fable reading of that day read)."""
    if use_evidenced_negatives:
        return label_propensity
    return assessment_rate + (1.0 - assessment_rate) * label_propensity


def profile_gains(activation: np.ndarray, rows_per_symptom: list, start_links: np.ndarray, start_leak_cost: np.ndarray,
                  propensity: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Per symptom: the free fit and, per link, the profile gain G (free fit against the link held at 0, the rest
    refitted). Returns G [K, S], the free fit's links [K, S], leak costs [S] and log likelihoods [S]."""
    num_modules, num_symptoms = start_links.shape
    gains, links, leak_costs, log_likelihoods = np.zeros((num_modules, num_symptoms)), np.zeros((num_modules, num_symptoms)), np.zeros(num_symptoms), np.zeros(num_symptoms)
    for s in range(num_symptoms):
        full, full_links, full_leak = fit_symptom(activation, rows_per_symptom[s], start_links[:, s], start_leak_cost[s], propensity=propensity)
        links[:, s], leak_costs[s], log_likelihoods[s] = full_links, full_leak, full
        for k in range(num_modules):
            without, _, _ = fit_symptom(activation, rows_per_symptom[s], full_links, full_leak, {k: 0.0}, propensity)
            gains[k, s] = max(full, without) - without
    return gains, links, leak_costs, log_likelihoods


def kept_at_chance(score: np.ndarray, planted: np.ndarray, chance: int) -> np.ndarray:
    """The planted links whose score exceeds that of the (chance + 1)-th best unplanted link, as the weak-links pass
    compares arms at the same number of chance links admitted."""
    chance_scores = np.sort(score[~planted])[::-1]
    return planted & (score > chance_scores[min(chance, len(chance_scores) - 1)])


def kept_by_price(arm: PriceArm, gains: np.ndarray, number: dict, p_counts: dict, num_training: int) -> np.ndarray:
    """[K, S] bool: the links a price keeps, each against its gain. The subset code is solved greedily for these gains:
    the links in order of gain less number cost, kept while that exceeds the code length of one more link,
    ln((M - k + 1) / k) for the k-th, and stopped at the first that does not. Both that score and that increment fall
    with k, the increment below 0 past k = (M + 1) / 2, so a later link can pay again after one that does not, and the
    exact minimum (the k that maximises the running sum of the margins, its top k kept) can keep more links: it opens
    every link when the gains are all non-negative and no number cost is charged. Until 5 December 2026 this docstring
    and the page called the greedy pass exact. The data-chosen rate is the fixed point of EM over the links' evidence,
    gain less number cost (the weak-links pass's "alike" arm)."""
    num_modules, num_symptoms = gains.shape
    candidates = num_modules * num_symptoms
    if arm.kind == "data_chosen":
        evidence = gains - number[arm.prior].numpy()
        rate = 0.1
        for _ in range(2000):
            posterior = 1.0 / (1.0 + np.exp(-np.clip(math.log(rate / (1 - rate)) + evidence, -50, 50)))
            new_rate = float(np.clip(posterior.mean(), 1.0 / candidates, 1 - 1.0 / candidates))
            if abs(new_rate - rate) < 1e-12:
                break
            rate = new_rate
        return posterior > 0.5
    if arm.choice == "subset_code":
        score = gains.copy()
        if arm.kind == "ruled":
            score -= per_link_price(arm, number[arm.prior], p_counts, num_training, num_modules, num_symptoms).numpy()
        order = np.argsort(-score.ravel())
        kept = np.zeros(candidates, dtype=bool)
        for k, index in enumerate(order, start=1):
            if score.ravel()[index] <= math.log((candidates - k + 1) / k):
                break
            kept[index] = True
        return kept.reshape(num_modules, num_symptoms)
    price = per_link_price(arm, None if arm.kind in ("original", "choice_only") else number[arm.prior], p_counts, num_training,
                           num_modules, num_symptoms)
    return gains > price.numpy()


def one_number_cost(log_likelihood, centre: float, prior_sd: float = MODULE_NUMBER_PRIOR_SD, points: int = 129) -> float:
    """R = max L - ln of the integral of prior(v) exp(L(v)) over one number v, the rest held, under a normal prior of
    sd prior_sd about 0 (9.160 (8)); log_likelihood(v) gives L, and centre is the fitted value. By the trapezoid rule
    on the union of four grids of `points` points, with the logarithm of the integrand taken linear between
    neighbouring points (`log_linear_integral`): 8 standard deviations of the likelihood either side of the fit (its
    curvature there by a central difference); 8 standard deviations either side of the mode of the Gaussian
    approximation to the integrand, likelihood times prior; 8 prior standard deviations either side of 0; and 8
    standard deviations of the integrand either side of its peak, found on the first three grids and refined between
    the points beside it; and then 4 `points` evenly over the stretch where the integrand on those grids is within 30
    nats of its largest value, for a likelihood with more than one bump (a module with a steep activation, whose
    likelihood in its bias steps as the threshold passes the perturbations' values). The sum is scaled by the integrand's largest value, so that a fitted value far out in the
    prior's tail gives a large cost and not the logarithm of 0."""
    def log_prior(value):
        return -0.5 * (np.asarray(value) / prior_sd) ** 2 - math.log(prior_sd * math.sqrt(2 * math.pi))

    def second_difference(function, at: float, step: float) -> float:
        return -(function(at + step) - 2 * function(at) + function(at - step)) / step ** 2

    curvature = max(second_difference(log_likelihood, centre, 1e-3 * max(1.0, abs(centre))), 0.0)
    width = 8.0 / math.sqrt(max(curvature, 1e-8))
    precision = curvature + 1.0 / prior_sd ** 2  # of the Gaussian approximation to likelihood times prior
    mode = centre * curvature / precision
    grid = np.unique(np.concatenate([np.linspace(centre - width, centre + width, points),
                                     np.linspace(mode - 8.0 / math.sqrt(precision), mode + 8.0 / math.sqrt(precision), points),
                                     np.linspace(-8.0 * prior_sd, 8.0 * prior_sd, points)]))
    values = {float(point): log_likelihood(float(point)) for point in grid}
    integrand = np.array([values[float(point)] for point in grid]) + log_prior(grid)
    top = int(np.argmax(integrand))
    lower, upper = float(grid[max(top - 1, 0)]), float(grid[min(top + 1, len(grid) - 1)])
    peak = minimize_scalar(lambda value: -(log_likelihood(value) + float(log_prior(value))), bounds=(lower, upper), method="bounded",
                           options={"xatol": 1e-6 * max(1.0, abs(lower), abs(upper))}).x
    peak_curvature = max(second_difference(lambda value: log_likelihood(value) + float(log_prior(value)), peak, 1e-4 * max(1.0, abs(peak))),
                         1.0 / prior_sd ** 2)
    for point in np.linspace(peak - 8.0 / math.sqrt(peak_curvature), peak + 8.0 / math.sqrt(peak_curvature), points):
        values.setdefault(float(point), log_likelihood(float(point)))
    values.setdefault(float(centre), log_likelihood(float(centre)))
    grid = np.array(sorted(values))
    integrand = np.array([values[point] for point in grid]) + log_prior(grid)
    significant = np.flatnonzero(integrand > integrand.max() - 30.0)
    for point in np.linspace(grid[max(significant[0] - 1, 0)], grid[min(significant[-1] + 1, len(grid) - 1)], 4 * points):
        values.setdefault(float(point), log_likelihood(float(point)))
    grid = np.array(sorted(values))
    likelihood = np.array([values[point] for point in grid])
    integrand = likelihood + log_prior(grid)
    largest = integrand.max()
    return float(likelihood.max() - (largest + math.log(log_linear_integral(grid, integrand - largest))))


def log_linear_integral(points: np.ndarray, log_values: np.ndarray) -> float:
    """The integral of exp(f) over sorted points, f taken linear between neighbouring points and at most 0 (the caller
    subtracts its largest value), so that an exponential tail between a fine grid and a distant coarse point is not overstated as the
    trapezoid rule on the values overstates it."""
    width, rise = np.diff(points), np.diff(log_values)
    small = np.abs(rise) < 1e-6
    exact = (np.exp(log_values[1:]) - np.exp(log_values[:-1])) / np.where(small, 1.0, rise)  # no overflow: f <= 0 here
    return float((width * np.where(small, np.exp((log_values[1:] + log_values[:-1]) / 2.0), exact)).sum())


def module_number_costs(module_value: Tensor, labels: Tensor, fit: dict, reach_counts: Tensor) -> dict:
    """9.160 (8): per module, the number cost of its scale and of its bias, each the exact integral over that number
    under a normal prior of sd MODULE_NUMBER_PRIOR_SD with everything else at the joint fit (`one_number_cost`).
    Returns the mean over modules, in nats, under P_cancels and under P_kept (adding (1/2) ln P per number, P the
    training perturbations reaching the module). Until 3 December 2026 the integral was taken on one grid of 129 points
    over 8 standard deviations of the likelihood either side of the fit, scaled by the likelihood's largest value; once
    the joint fit ran to convergence, fitted scales of up to about 900, some 90 prior standard deviations from 0, made
    the prior underflow at every point of that grid (the logarithm of 0 stopped the run) and put the integrand's mass
    outside it."""
    module_value, labels = module_value.double(), labels.double()
    costs = []
    for k in range(module_value.shape[1]):
        for name in ("scale", "bias"):
            def log_likelihood(value: float) -> float:
                parameters = {key: fit[key].clone() for key in ("scale", "bias", "links", "leak_cost")}
                parameters[name][k] = value
                return -head_form_loss(module_value, labels, parameters["scale"], parameters["bias"], parameters["links"], parameters["leak_cost"]).item()
            costs.append((k, name, one_number_cost(log_likelihood, float(fit[name][k]))))
    by_module = np.array([[cost for module, _, cost in costs if module == k] for k in range(module_value.shape[1])])  # [K, 2]
    half_log_p = 0.5 * np.log(np.maximum(reach_counts.double().numpy(), 1.0))
    return {"P_cancels": float(by_module.sum(axis=1).mean()), "P_kept": float((by_module + half_log_p[:, None]).sum(axis=1).mean()),
            "per_module_P_cancels": by_module.sum(axis=1).round(3).tolist()}


FLOOR_CUTOFFS = (0.05, 0.25)  # 9.160 (17): 0.05 ruled on 25 December 2026, 0.25 reported beside it (the weak-links pass's figures)
FLOOR_ALTERNATIVES = ("oracle", "mimic")
FLOOR_REFERENCES = ("fitted", "truth")
FLOOR_FORMS = ("half_exp", "sqrt")  # 1/2 exp(-2 B), the record's; 1 - sqrt(1 - exp(-2 B)), tighter, ruled 25 December 2026; both reported


def symptom_probability_np(activation: np.ndarray, links: np.ndarray, leak_cost: float) -> np.ndarray:
    """[P]: 1 - exp(-c) prod_k (1 - l_k a_k), as `symptom_negative_log_likelihood` forms it."""
    term = np.minimum(links[None] * activation, 1 - PROBABILITY_FLOOR)
    return -np.expm1(np.minimum(-leak_cost + np.log1p(-term).sum(axis=1), -1e-12))


def bhattacharyya_distance(p: np.ndarray, q: np.ndarray) -> float:
    """B = -sum over rows of ln(sqrt(p q) + sqrt((1 - p)(1 - q))), for independent yes-or-no labels."""
    p, q = np.clip(p, 1e-12, 1 - 1e-12), np.clip(q, 1e-12, 1 - 1e-12)
    return float(-np.log(np.sqrt(p * q) + np.sqrt((1 - p) * (1 - q))).sum())


def two_point_floor(distance: float | np.ndarray, form: str = "half_exp") -> float | np.ndarray:
    """A floor on P(error | one model) + max P(error | the other) for any rule that tells two fixed label distributions
    apart, from their Bhattacharyya distance B, labels independent across rows under both. "half_exp" is
    1/2 exp(-2 B), as section 2.3 of docs/records/2026-12/weak_links_2026-12-02.md derives it (by Cauchy-Schwarz from
    1 - TV), written as the record has it; a Fable check of 2 December 2026 left it standing. "sqrt" is the tighter
    1 - sqrt(1 - exp(-2 B)) from the same B (Polyanskiy and Wu, eq. 14.19; Sason and Verdu 2016, Theorem 19), which
    that check reported; on 25 December 2026 the owner ruled the tighter form for the readout, with both counts
    reported (9.160 (17))."""
    overlap = np.exp(-2.0 * np.asarray(distance, dtype=float))
    if form == "half_exp":
        value = 0.5 * overlap
    elif form == "sqrt":
        value = 1.0 - np.sqrt(np.clip(1.0 - overlap, 0.0, 1.0))
    else:
        raise ValueError(f"unknown floor form {form!r}")
    return float(value) if np.ndim(value) == 0 else value


def determinability_distances(activation: np.ndarray, links: np.ndarray, leak_costs: np.ndarray, strength_with: np.ndarray) -> dict:
    """9.160 (17): per link, the Bhattacharyya distance B between the label distribution of a reference model with the
    link at strength_with and the closest one without it, from which `two_point_floor` gives the floor. "oracle": the
    reference with only that link set to 0; "mimic": the link at 0 and the symptom's other links and leak refitted to
    the reference's probabilities (cross-entropy with those probabilities as soft labels, which minimises the KL
    divergence from them), from two starts as `limit_mimic.py` of the weak-links pass fits it, keeping the closer.
    Returns {alternative: B [K, S]}."""
    num_modules, num_symptoms = links.shape
    distances = {alternative: np.zeros((num_modules, num_symptoms)) for alternative in FLOOR_ALTERNATIVES}
    for s in range(num_symptoms):
        for k in range(num_modules):
            with_link = links[:, s].copy()
            with_link[k] = strength_with[k, s]
            p = symptom_probability_np(activation, with_link, leak_costs[s])
            without = with_link.copy()
            without[k] = 0.0
            distances["oracle"][k, s] = bhattacharyya_distance(p, symptom_probability_np(activation, without, leak_costs[s]))
            soft = (p, 1.0 - p, np.zeros_like(p))
            best = None
            for start_links, start_leak in ((without, leak_costs[s]), (np.full(num_modules, 0.3), 0.1)):
                fitted = fit_symptom(activation, soft, start_links, start_leak, {k: 0.0})
                if best is None or fitted[0] > best[0]:
                    best = fitted
            distances["mimic"][k, s] = bhattacharyya_distance(p, symptom_probability_np(activation, best[1], best[2]))
    return distances


def three_state_counts(kept: np.ndarray, not_determinable: np.ndarray, strength: np.ndarray) -> dict:
    """9.160 (17): each link open, closed or not determinable (the floor above the cut-off, whatever the price
    decided), counted per planted strength and for the unplanted links."""
    out = {}
    for name, members in (("strong", strength == STRONG_LINK), ("weak", strength == WEAK_LINK), ("unplanted", strength == 0)):
        out[name] = {"open": int((members & kept & ~not_determinable).sum()), "closed": int((members & ~kept & ~not_determinable).sum()),
                     "not_determinable": int((members & not_determinable).sum())}
    return out


def static_layer(seed: int, num_training: int, largest_training_size: int, world_settings: WorldSettings,
                 settings: LinkRerunSettings) -> dict:
    """Layer 1 for one world and training size."""
    lw = link_world(seed, largest_training_size, num_training, world_settings, settings)
    train = slice(0, num_training)
    module_value = lw.world.planted_value[train].double()  # the true members (churn 0)
    labels = lw.symptom_labels[train].double()
    num_modules, num_symptoms = lw.planted_strength.shape
    planted = lw.planted_strength > 0
    truth = {"scale": lw.true_scale.double(), "bias": lw.true_bias.double(), "links": torch.from_numpy(lw.planted_strength).double(),
             "leak_cost": torch.full((num_symptoms,), -math.log1p(-lw.leak), dtype=torch.float64)}
    planted_loss = float(entry_loss(lw.symptom_probability[train].double(), labels))
    truth_loss = float(head_form_loss(module_value, labels, **truth))
    from_truth = joint_fit(module_value, labels, truth)
    base_rate = labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
    neutral = {"scale": torch.ones(num_modules, dtype=torch.float64), "bias": torch.zeros(num_modules, dtype=torch.float64),
               "links": torch.full((num_modules, num_symptoms), 0.3, dtype=torch.float64), "leak_cost": -torch.log1p(-base_rate)}
    from_neutral = joint_fit(module_value, labels, neutral)
    old_labels = lw.labels_with_reach_step[train].double()
    old_planted_loss = float(entry_loss(lw.probability_with_reach_step[train].double(), old_labels))
    links_held = joint_fit(module_value, labels, truth, free_links=False)
    with_reach_step = joint_fit(module_value, old_labels, truth)
    with_reach_step_links_held = joint_fit(module_value, old_labels, truth, free_links=False)
    representability = {
        "planted_loss": planted_loss, "head_form_at_truth_loss": truth_loss,
        "joint_fit_from_truth_loss": from_truth["loss"], "joint_fit_from_neutral_loss": from_neutral["loss"],
        "links_held_fit_from_truth_loss": links_held["loss"],
        "with_reach_step_planted_loss": old_planted_loss,
        "with_reach_step_joint_fit_from_truth_loss": with_reach_step["loss"],
        "with_reach_step_links_held_fit_from_truth_loss": with_reach_step_links_held["loss"],
    }
    joint_fit_convergence = {name: {key: fitted[key] for key in ("iterations", "converged", "stop", "objective", "activation_price")}
                             for name, fitted in (("from_truth", from_truth), ("from_neutral", from_neutral), ("links_held", links_held),
                                                  ("with_reach_step", with_reach_step), ("with_reach_step_links_held", with_reach_step_links_held))}

    # the layer is read at the lower-objective of the two starts (objective = loss + activation price, the minimised value)
    fit_start = "from_truth" if from_truth["objective"] <= from_neutral["objective"] else "from_neutral"
    fit = from_truth if fit_start == "from_truth" else from_neutral
    activation = torch.sigmoid(fit["scale"] * module_value + fit["bias"])
    # a step module: fewer than a tenth of the training rows with the activation strictly between 0.01 and 0.99, the
    # record's definition (dated addition B.1). With the activation price the scales are bounded and steps are rare.
    fractional_share = ((activation > 0.01) & (activation < 0.99)).double().mean(dim=0)
    activation_np = activation.numpy()
    labels_np = labels.numpy()
    gains, free_links, leak_costs, log_likelihoods = profile_gains(
        activation_np, [observed_rows(labels_np[:, s]) for s in range(num_symptoms)], fit["links"].numpy(), fit["leak_cost"].numpy())
    links = torch.from_numpy(free_links)
    leak_logit = torch.log(-torch.expm1(-torch.from_numpy(leak_costs))) + torch.from_numpy(leak_costs)  # logit of 1 - exp(-c)
    grid_values = link_log_likelihood_grid(activation, links, leak_logit, labels, strength_grid())
    known_maximum = torch.from_numpy(np.broadcast_to(log_likelihoods, (num_modules, num_symptoms)).copy())
    number = {prior: number_cost(grid_values, prior, known_maximum) for prior in STRENGTH_PRIORS}
    module_reached = lw.world.planted_module_reached[train]
    n_yes, n_no = label_counts_on_reaching_rows(module_reached, labels)
    p_counts = {form: label_count_p(n_yes, n_no, form) for form in P_FORMS}
    truth_activation = lw.activation[train].double().numpy()
    truth_links = lw.planted_strength.astype(float)
    truth_leak_costs = np.full(num_symptoms, -math.log1p(-lw.leak))
    distances = {"fitted": determinability_distances(activation_np, free_links, leak_costs, free_links),
                 "truth": determinability_distances(truth_activation, truth_links, truth_leak_costs, np.where(planted, truth_links, free_links))}
    not_determinable = {f"{reference} {alternative} {form} {cutoff:g}": two_point_floor(distances[reference][alternative], form) > cutoff
                        for reference in FLOOR_REFERENCES for alternative in FLOOR_ALTERNATIVES for form in FLOOR_FORMS for cutoff in FLOOR_CUTOFFS}
    classes = (("strong", lw.planted_strength == STRONG_LINK), ("weak", lw.planted_strength == WEAK_LINK), ("unplanted", ~planted))
    drift = {}
    for alternative in FLOOR_ALTERNATIVES:
        for form in FLOOR_FORMS:
            for cutoff in FLOOR_CUTOFFS:
                fitted_state = not_determinable[f"fitted {alternative} {form} {cutoff:g}"]
                truth_state = not_determinable[f"truth {alternative} {form} {cutoff:g}"]
                drift[f"{alternative} {form} {cutoff:g}"] = {
                    name: {"not_determinable_fitted_only": int((members & fitted_state & ~truth_state).sum()),
                           "not_determinable_truth_only": int((members & truth_state & ~fitted_state).sum())}
                    for name, members in classes}
    arms = {}
    for arm in static_price_arms():
        kept = kept_by_price(arm, gains, number, p_counts, num_training)
        three_state = {key: three_state_counts(kept, state, lw.planted_strength) for key, state in not_determinable.items()}
        price = None
        if arm.choice != "subset_code" and arm.kind != "data_chosen":
            price = per_link_price(arm, None if arm.kind in ("original", "choice_only") else number[arm.prior], p_counts,
                                   num_training, num_modules, num_symptoms).numpy()
        arms[arm.name] = {
            "planted_out_strong": int((~kept & (lw.planted_strength == STRONG_LINK)).sum()),
            "planted_out_weak": int((~kept & (lw.planted_strength == WEAK_LINK)).sum()),
            "chance_in": int((kept & ~planted).sum()),
            "median_price_planted": None if price is None else float(np.median(price[planted])),
            "median_price_unplanted": None if price is None else float(np.median(price[~planted])),
            "three_state": three_state,
        }

    others_on_symptom = (planted.sum(axis=0)[None] - 1) * planted  # [K, S], for planted links
    evidenced = {"observed": {str(c): int(kept_at_chance(gains, planted, c).sum()) for c in (0, 2, 5)}}
    evidenced_by_sharing = {"observed": by_sharing(kept_at_chance(gains, planted, 2), planted, others_on_symptom)}
    for eps in settings.assessment_rates:
        code = lw.observations[eps][train].numpy()
        for use in (True, False):
            key = f"eps {eps:g}, evidenced negatives {'used' if use else 'as unlabelled'}"
            propensity = evidenced_negatives_propensity(use, eps, settings.label_propensity)
            gain_pu, _, _, _ = profile_gains(activation_np, [positive_unlabelled_rows(code[:, s], use) for s in range(num_symptoms)],
                                             fit["links"].numpy(), fit["leak_cost"].numpy(), propensity)
            evidenced[key] = {str(c): int(kept_at_chance(gain_pu, planted, c).sum()) for c in (0, 2, 5)}
            evidenced_by_sharing[key] = by_sharing(kept_at_chance(gain_pu, planted, 2), planted, others_on_symptom)
            evidenced[key]["evidenced_negatives"] = int((code == -1).sum())
            evidenced[key]["propensity"] = propensity
    return {
        "layer": "static", "seed": seed, "num_training": num_training,
        "planted_strong": int((lw.planted_strength == STRONG_LINK).sum()), "planted_weak": int((lw.planted_strength == WEAK_LINK).sum()),
        "unplanted": int((~planted).sum()), "representability": representability,
        "joint_fit_iterations": [from_truth["iterations"], from_neutral["iterations"]],
        "joint_fit_convergence": joint_fit_convergence,
        # the activations the layer is read at: which start, the fitted scale and bias, and the step summary (B.1)
        "fit_start": fit_start,
        "fit_scale": fit["scale"].numpy().round(4).tolist(), "fit_bias": fit["bias"].numpy().round(4).tolist(),
        "max_abs_fit_scale": float(fit["scale"].abs().max()),
        "activation_fractional_share": fractional_share.numpy().round(4).tolist(),
        "step_modules": int((fractional_share < 0.1).sum()),
        "number_cost_median_planted": {prior: float(value[torch.from_numpy(planted)].median()) for prior, value in number.items()},
        "number_cost_median_unplanted": {prior: float(value[torch.from_numpy(~planted)].median()) for prior, value in number.items()},
        "gain_planted_below_0_1": int((gains[planted] < 0.1).sum()), "gain_planted_below_1": int((gains[planted] < 1).sum()),
        "gain_planted_below_by_strength": {threshold: {name: int((gains[lw.planted_strength == strength] < float(threshold)).sum())
                                                       for name, strength in (("strong", STRONG_LINK), ("weak", WEAK_LINK))}
                                           for threshold in ("0.1", "1")},
        "best_chance_gain": float(gains[~planted].max()),
        "arms": arms, "evidenced_negatives": evidenced, "evidenced_negatives_by_sharing": evidenced_by_sharing,
        "module_number_cost": module_number_costs(module_value, labels, fit, module_reached.sum(dim=0)),
        "not_determinable_drift": drift,
        "not_determinable_counts": {key: {name: int((state & members).sum()) for name, members in classes}
                                    for key, state in not_determinable.items()},
        "bhattacharyya_distances": {reference: {alternative: value.round(5).tolist() for alternative, value in by_alternative.items()}
                                    for reference, by_alternative in distances.items()},
        "gains": gains.round(4).tolist(), "planted_strength": lw.planted_strength.tolist(),
        "number_cost_uniform": number["uniform"].numpy().round(4).tolist(),
    }


SHARING_BINS = ((0, 1), (2, 3), (4, 99))  # how many other planted modules share the link's symptom


def by_sharing(kept: np.ndarray, planted: np.ndarray, others_on_symptom: np.ndarray) -> dict:
    out = {}
    for low, high in SHARING_BINS:
        in_bin = planted & (others_on_symptom >= low) & (others_on_symptom <= high)
        out[f"{low}-{high if high < 99 else 'more'}"] = [int((kept & in_bin).sum()), int(in_bin.sum())]
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Check A, layer 2: the head trained with hard-concrete links
# ---------------------------------------------------------------------------------------------------------------------

def initial_log_alpha(start: str) -> float:
    """9.159 (8)'s three starts: half open (ruled), the built head's expected link, mostly open."""
    if start == "half_open":
        return HALF_OPEN_LOG_ALPHA
    if start == "built_expected_link":
        return log_alpha_with_expected_gate(1.0 / (1.0 + math.exp(-BUILT_INITIAL_LINK_LOGIT)))
    if start == "mostly_open":
        return MOSTLY_OPEN_LOG_ALPHA
    raise ValueError(f"unknown start {start!r}")


def cost_weight(schedule: str, epoch: int, epochs: int) -> float:
    """9.159 (9): the share of the full cost charged at an epoch; every schedule reaches 1 by half the epochs."""
    quarter = epochs / 4
    if schedule == "none":
        return 1.0
    if schedule == "ramp":
        return min(1.0, epoch / quarter)
    if schedule == "delay_then_ramp":
        return min(1.0, max(0.0, (epoch - quarter) / quarter))
    raise ValueError(f"unknown schedule {schedule!r}")


class RerunLinkHead(nn.Module):
    """A fixed module value per perturbation through a learned scale and bias per module, and the noisy-OR with
    hard-concrete links: the gate alone (9.158 (16)) or a gate times a strength (9.159 (17))."""

    def __init__(self, link_form: str, num_modules: int, num_symptoms: int, log_alpha: float, strength_logit: float) -> None:
        super().__init__()
        if link_form not in LINK_FORMS:
            raise ValueError(f"link_form must be one of {LINK_FORMS}, not {link_form!r}")
        self.link_form = link_form
        self.activation_scale = nn.Parameter(torch.ones(num_modules))
        self.activation_bias = nn.Parameter(torch.zeros(num_modules))
        self.leak_logit = nn.Parameter(torch.zeros(num_symptoms))
        self.link_gate = HardConcreteNodeGate(num_modules, num_symptoms, initial_log_alpha=log_alpha)
        self.strength_logit = nn.Parameter(torch.full((num_modules, num_symptoms), strength_logit)) if link_form == "gate_times_strength" else None

    def strength(self) -> Tensor:
        return torch.ones_like(self.link_gate.log_alpha) if self.strength_logit is None else torch.sigmoid(self.strength_logit)

    def training_links(self) -> Tensor:
        """One hard-concrete sample per link (the gate samples in training mode), times the strength."""
        return self.link_gate() * self.strength()

    def test_time_links(self) -> Tensor:
        """Louizos et al.'s test-time estimator, exactly 0 or 1 outside the fractional zone, times the strength."""
        return self.link_gate.louizos_test_time_gate() * self.strength()

    def expected_links(self) -> Tensor:
        """The mean of the training gate distribution, times the strength."""
        return self.link_gate.expected_gate() * self.strength()

    def open_probability(self) -> Tensor:
        """[K, S]: P(gate > 0), the L0 expectation per link that HardConcreteNodeGate.expected_active_node_count sums."""
        shift = self.link_gate.temperature * math.log(-HARD_CONCRETE_STRETCH_LOW / HARD_CONCRETE_STRETCH_HIGH)
        return torch.sigmoid(self.link_gate.log_alpha - shift)

    def activation(self, module_value: Tensor) -> Tensor:
        return torch.sigmoid(self.activation_scale * module_value + self.activation_bias)

    def symptom_probability(self, activation: Tensor, links: Tensor) -> Tensor:
        term = (links[None] * activation[:, :, None]).clamp(max=1.0 - PROBABILITY_FLOOR)
        return -torch.expm1(nn.functional.logsigmoid(-self.leak_logit) + torch.log1p(-term).sum(dim=1))


def open_set_quality(open_links: np.ndarray, strength: np.ndarray) -> dict:
    """Precision and recall of an open-link set against the planted links, recall also per planted strength."""
    planted = strength > 0
    true_open = int((open_links & planted).sum())
    return {"open": int(open_links.sum()), "precision": true_open / int(open_links.sum()) if open_links.any() else None,
            "recall": true_open / int(planted.sum()),
            "recall_strong": int((open_links & (strength == STRONG_LINK)).sum()) / max(int((strength == STRONG_LINK).sum()), 1),
            "recall_weak": int((open_links & (strength == WEAK_LINK)).sum()) / max(int((strength == WEAK_LINK).sum()), 1)}


def mean_auroc(probability: Tensor, labels: Tensor, planted: np.ndarray) -> float | None:
    """The AUROC per symptom with a planted link and both classes in the test labels, averaged."""
    values = []
    for s in range(labels.shape[1]):
        column = labels[:, s].numpy()
        if planted[:, s].any() and 0 < column.sum() < len(column):
            values.append(roc_auc_score(column, probability[:, s].numpy()))
    return float(np.mean(values)) if values else None


def fit_trained_links(lw: LinkWorld, link_form: str, start: str, schedule: str, arm: PriceArm, churn_rate: float,
                      num_training: int, world_seed: int, restart: int, settings: LinkRerunSettings) -> dict:
    torch.manual_seed(1000 * world_seed + restart)
    generator = np.random.default_rng([world_seed, restart, 1_000_003])
    num_modules, num_symptoms = lw.planted_strength.shape
    candidates = num_modules * num_symptoms
    head = RerunLinkHead(link_form, num_modules, num_symptoms, initial_log_alpha(start), settings.initial_strength_logit)
    world = lw.world
    train = slice(0, num_training)
    labels = lw.symptom_labels[train]
    with torch.no_grad():  # the leak starts at each symptom's training base rate, as the head's leak does
        base_rate = labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
        head.leak_logit.copy_(torch.log(base_rate) - torch.log1p(-base_rate))
    optimiser = torch.optim.Adam(head.parameters(), lr=settings.learning_rate)
    entries = num_training * num_symptoms
    grid = strength_grid(dtype=torch.float32)
    true_value = planted_function_values(world, train, world.module_members)
    burn_in = int(settings.burn_in_fraction * settings.epochs)
    previous_open, switches, last_change = None, [], 0
    objective_curve, prediction_change, previous_prediction = [], [], None
    smoothed_number, number = None, None
    price_trace = []
    head.train()
    for epoch in range(settings.epochs):
        members = churned_members(world, churn_rate, generator)
        module_value = planted_function_values(world, train, members)
        module_reached = gathered_inputs(world, train, members)[1].any(dim=-1)
        with torch.no_grad():  # the price is formed once per epoch and held fixed within it, no gradient (9.160 (7))
            activation = head.activation(module_value)
            if arm.needs_number_cost:
                grid_values = link_log_likelihood_grid(activation, head.test_time_links(), head.leak_logit, labels, grid)
                number = number_cost(grid_values, arm.prior).double()
                if arm.smoothed:
                    smoothed_number = number if smoothed_number is None else SMOOTHING_WEIGHT * smoothed_number + (1 - SMOOTHING_WEIGHT) * number
                    number = smoothed_number
            p_counts = None
            if arm.p_reading == "P_kept":
                n_yes, n_no = label_counts_on_reaching_rows(module_reached, labels)
                p_counts = {arm.p_form: label_count_p(n_yes, n_no, arm.p_form)}
            open_rate = float(head.open_probability().mean()) if arm.kind == "data_chosen" else None
            price = per_link_price(arm, number, p_counts, num_training, num_modules, num_symptoms, open_rate).float()
        weight = cost_weight(schedule, epoch, settings.epochs)
        for _ in range(settings.steps_per_epoch):
            likelihood = entry_loss(head.symptom_probability(head.activation(module_value), head.training_links()), labels)
            open_probability = head.open_probability()
            cost = (price * open_probability).sum()
            if arm.choice == "subset_code":
                cost = cost + subset_code_length(open_probability.sum().double(), candidates).float()
            objective = (likelihood + weight * cost) / entries
            optimiser.zero_grad()
            objective.backward()
            optimiser.step()
        with torch.no_grad():  # end-of-epoch records, deterministic: the test-time links
            links = head.test_time_links()
            open_now = (links > 0).numpy()
            if previous_open is not None:
                switched = int((open_now != previous_open).sum())
                if epoch >= burn_in:
                    switches.append(switched)
                if switched:
                    last_change = epoch
            previous_open = open_now
            deterministic = entry_loss(head.symptom_probability(head.activation(module_value), links), labels).item()
            deterministic += float((price.double() * torch.from_numpy(open_now)).sum())
            if arm.choice == "subset_code":
                deterministic += float(subset_code_length(float(open_now.sum()), candidates))
            objective_curve.append(deterministic / entries)
            prediction = head.symptom_probability(head.activation(true_value), links)
            if previous_prediction is not None:
                prediction_change.append(float((prediction - previous_prediction).abs().mean()))
            previous_prediction = prediction
            if epoch % 20 == 0 or epoch == settings.epochs - 1:
                price_trace.append([epoch, round(float(price.median()), 3), int(open_now.sum())])

    head.eval()
    test = slice(num_training, None)
    with torch.no_grad():
        test_members = churned_members(world, churn_rate, generator)
        test_value = planted_function_values(world, test, test_members)
        test_activation = head.activation(test_value)
        test_time, expected = head.test_time_links(), head.expected_links()
        # the gate and the strength apart, so that the expected gate alone can be read off for gate_times_strength,
        # whose expected link is the product (saved from 3 December 2026; the fits cached before then lack them)
        expected_gate, test_time_gate = head.link_gate.expected_gate(), head.link_gate.louizos_test_time_gate()
        link_strength = head.strength() if link_form == "gate_times_strength" else None
        probability_test_time = head.symptom_probability(test_activation, test_time)
        probability_expected = head.symptom_probability(test_activation, expected)
    strength = lw.planted_strength
    test_labels = lw.symptom_labels[test]
    window = settings.levelling_window
    return {
        "layer": "trained", "link_form": link_form, "start": start, "schedule": schedule, "price_arm": arm.name,
        "churn_rate": churn_rate, "num_training": num_training, "world_seed": world_seed, "restart": restart,
        "open_test_time": open_set_quality((test_time > 0).numpy(), strength),
        "open_expected_above_0": open_set_quality((expected > 0).numpy(), strength),
        "open_expected_above_half": open_set_quality((expected > EXPECTED_OPEN_THRESHOLD).numpy(), strength),
        "open_links": [[int(k), int(s)] for k, s in zip(*np.nonzero((test_time > 0).numpy()))],
        "test_time_values": test_time.numpy().round(4).tolist(), "expected_values": expected.numpy().round(4).tolist(),
        "expected_gate_values": expected_gate.numpy().round(4).tolist(), "test_time_gate_values": test_time_gate.numpy().round(4).tolist(),
        "strength_values": None if link_strength is None else link_strength.numpy().round(4).tolist(),
        "fractional_test_time_links": int(((test_time > 0) & (test_time < 1)).sum()) if link_form == "gate" else None,
        "auroc_test_time": mean_auroc(probability_test_time, test_labels, strength > 0),
        "auroc_expected": mean_auroc(probability_expected, test_labels, strength > 0),
        "auroc_planted": mean_auroc(lw.symptom_probability[test], test_labels, strength > 0),
        "switches_per_epoch_after_burn_in": float(np.mean(switches)) if switches else None,
        "epochs_with_a_change_after_burn_in": int(np.sum(np.asarray(switches) > 0)),
        "epochs_since_last_change": settings.epochs - 1 - last_change,
        "objective_mean_absolute_change_final_window": float(np.mean(np.abs(np.diff(objective_curve[-window:])))),
        "objective_final": objective_curve[-1],
        "prediction_mean_absolute_change_final_window": float(np.mean(prediction_change[-window:])),
        "price_trace": price_trace,
        "objective_curve": [round(value, 6) for value in objective_curve[::10]],
    }


# ---------------------------------------------------------------------------------------------------------------------
# Check B: the attention (9.158 (14), (17), (18); 9.159 (4) to (7), (11) to (15))
# ---------------------------------------------------------------------------------------------------------------------

def perturbation_sources(settings: WorldSettings, num_perturbations: int, seed: int) -> np.ndarray:
    """[P, N]: build_world's sources u, by replaying its draws in the order it makes them (the ring, the node types,
    the modules, then the sources); a test checks that they give build_world's field."""
    generator = np.random.default_rng(seed)
    adjacency = ring_with_shortcuts(settings, generator)
    node_type = generator.integers(settings.num_node_types, size=settings.num_nodes)
    for _ in range(len(MODULE_KINDS) * settings.modules_per_kind):
        grow_connected_module(adjacency, node_type, settings.members_per_module, generator)
    sources = np.zeros((num_perturbations, settings.num_nodes))
    for row in range(num_perturbations):
        chosen = generator.choice(settings.num_nodes, size=settings.sources_per_perturbation, replace=False)
        sources[row, chosen] = generator.choice([-1.0, 1.0], size=chosen.size) * generator.lognormal(0.0, 0.5, size=chosen.size)
    return sources


def scaled_channels(adjacency: np.ndarray, sources: np.ndarray, world_settings: WorldSettings,
                    settings: AttentionRerunSettings) -> Tensor:
    """[P, N, C]: each channel's truncated linear response at its gain and hop count, on build_world's scaled log."""
    channels = []
    for gain, hops in zip(settings.channel_gains, settings.channel_hops):
        field_c = truncated_linear_response(adjacency, sources, replace(world_settings, propagation_gain=gain, propagation_hops=hops))
        channels.append(np.sign(field_c) * np.log1p(np.abs(field_c) / world_settings.response_scale))
    return torch.from_numpy(np.stack(channels, axis=-1)).float()


def attention_module_value(kind: str, values: Tensor, mask: Tensor, member_type: Tensor, channel_one: Tensor) -> Tensor:
    """The planted function of a module's kind over its members [..., M]: the 1 December kinds, state_weighted (the
    mean weighted by exp(STATE_WEIGHT_SCALE x on channel 1)) and spread (the root mean square of the reached values)."""
    if kind == STATE_WEIGHTED:
        return (masked_softmax(STATE_WEIGHT_SCALE * channel_one, mask) * values).sum(dim=-1)
    if kind == SPREAD:
        count = mask.sum(dim=-1).clamp_min(1)
        return torch.sqrt((values ** 2 * mask).sum(dim=-1) / count) * mask.any(dim=-1)
    return module_value_of_kind(kind, values, mask, member_type)


@dataclass
class AttentionWorld:
    world: PlantedWorld  # trimmed; synthetic spread nodes appended after the graph's nodes
    channels: Tensor  # [P, N + synthetic, C]
    reference_signs: Tensor  # [K, M]: the flip signs of the true members, from the first largest_training_size rows
    convention: str


def attention_world(seed: int, largest_training_size: int, num_training: int, convention: str, world_settings: WorldSettings,
                    settings: AttentionRerunSettings) -> AttentionWorld:
    if convention not in CONVENTIONS:
        raise ValueError(f"convention must be one of {CONVENTIONS}, not {convention!r}")
    total = largest_training_size + world_settings.num_test_perturbations
    base = with_least_moved_modules(build_world(world_settings, total, seed), world_settings, seed)
    channels = scaled_channels(base.signed_adjacency, perturbation_sources(world_settings, total, seed), world_settings, settings)
    num_nodes, size, count = base.signed_adjacency.shape[0], world_settings.members_per_module, world_settings.modules_per_kind
    weighted_generator = np.random.default_rng([seed, STATE_WEIGHTED_STREAM])
    weighted_members = np.stack([grow_connected_module(base.signed_adjacency, base.node_type, size, weighted_generator) for _ in range(count)])
    is_edge = base.signed_adjacency != 0
    weighted_boundary = [np.setdiff1d(np.flatnonzero(is_edge[members].any(axis=0)), members) for members in weighted_members]
    # spread: each module has `size` synthetic members and `size` synthetic reserve nodes that churn draws from
    spread_generator = np.random.default_rng([seed, SPREAD_STREAM])
    synthetic = 2 * size * count
    synthetic_values = np.zeros((total, synthetic))
    for module in range(count):
        reach = spread_generator.random(total) < settings.spread_reach_probability
        magnitude = spread_generator.lognormal(0.0, 0.5, size=total) * reach
        for half in range(2):  # members, then reserve; each balanced: half the nodes up and half down on every row
            signs = np.where(np.argsort(spread_generator.random((total, size)), axis=1) < size // 2, 1.0, -1.0)
            spread_scale = spread_generator.uniform(0.5, 1.5, size=(total, size))
            start = (2 * module + half) * size
            synthetic_values[:, start:start + size] = magnitude[:, None] * signs * spread_scale
    spread_members = np.stack([num_nodes + 2 * module * size + np.arange(size) for module in range(count)])
    spread_boundary = [num_nodes + (2 * module + 1) * size + np.arange(size) for module in range(count)]
    channel_ratio = torch.tensor([1.0, 0.5, 0.25][:settings.channels])
    synthetic_tensor = torch.from_numpy(synthetic_values).float()
    channels = torch.cat([channels, synthetic_tensor[:, :, None] * channel_ratio], dim=1)
    scaled_response = torch.cat([base.scaled_response, synthetic_tensor], dim=1)
    reached = torch.cat([base.reached, synthetic_tensor != 0], dim=1)
    node_type = np.concatenate([base.node_type, spread_generator.integers(world_settings.num_node_types, size=synthetic)])
    adjacency = np.zeros((num_nodes + synthetic, num_nodes + synthetic))
    adjacency[:num_nodes, :num_nodes] = base.signed_adjacency
    module_members = np.concatenate([base.module_members, weighted_members, spread_members])
    module_kind = base.module_kind + [STATE_WEIGHTED] * count + [SPREAD] * count
    module_boundary = base.module_boundary + weighted_boundary + spread_boundary

    member_index = torch.from_numpy(module_members)
    profiles = scaled_response[:largest_training_size][:, member_index].permute(1, 2, 0)  # [K, M, P]
    reference_signs = member_signs_against_centroid(profiles, settings.flip_passes)
    values, member_reached = scaled_response[:, member_index], reached[:, member_index]  # [P, K, M]
    if convention == "flipped":
        values = values * reference_signs[None]
    member_type = torch.from_numpy(node_type)[member_index]
    channel_one = channels[:, member_index, 1]
    planted_value = torch.stack([attention_module_value(kind, values[:, k], member_reached[:, k], member_type[k], channel_one[:, k])
                                 for k, kind in enumerate(module_kind)], dim=1)
    module_reached = member_reached.any(dim=-1)
    activation = activation_without_reach_step(planted_value, module_reached, world_settings)
    probability = 1.0 - (1.0 - world_settings.planted_leak) * (1.0 - world_settings.planted_link * activation)
    uniforms = torch.from_numpy(np.random.default_rng([seed, ATTENTION_LABEL_STREAM]).random(tuple(probability.shape))).float()
    world = PlantedWorld(adjacency, node_type, module_members, module_kind, module_boundary, scaled_response, reached, planted_value,
                         module_reached, probability, (uniforms < probability).float())
    rows = trimmed_rows(total, num_training, world_settings.num_test_perturbations)
    return AttentionWorld(trimmed_world(world, num_training, world_settings.num_test_perturbations), channels[rows], reference_signs, convention)


def best_jaccard_match(members: np.ndarray, previous_members: np.ndarray) -> np.ndarray:
    """[K]: for each module, the previous epoch's module with the highest Jaccard index of membership (the first on a
    tie); a plain matching, not one-to-one, the matching across epochs being proposed under 9.158 and not ruled."""
    nodes = int(max(members.max(), previous_members.max())) + 1
    now, before = np.zeros((len(members), nodes)), np.zeros((len(previous_members), nodes))
    np.put_along_axis(now, members, 1.0, axis=1)
    np.put_along_axis(before, previous_members, 1.0, axis=1)
    shared = now @ before.T
    union = now.sum(axis=1)[:, None] + before.sum(axis=1)[None] - shared
    return (shared / np.maximum(union, 1.0)).argmax(axis=1)


def flip_signs_and_centroid(profiles: Tensor, passes: int) -> tuple[Tensor, Tensor]:
    """The 1 December flip (`member_signs_against_centroid`, 9.158 (8)) and the centroid of the flipped profiles."""
    signs = member_signs_against_centroid(profiles, passes)
    return signs, (signs[..., None] * profiles).mean(dim=1)


def carried_signs(profiles: Tensor, members: np.ndarray, passes: int, previous: tuple | None) -> tuple[Tensor, Tensor, np.ndarray | None]:
    """9.159 (11): the members flipped against the epoch's centroid, then the module's overall sign chosen so that its
    centroid agrees with the centroid of its matched module of the epoch before (previous = (members, centroid)).
    Returns the signs [K, M], the centroid [K, P] and the match (None at the first epoch)."""
    signs, centroid = flip_signs_and_centroid(profiles, passes)
    if previous is None:
        return signs, centroid, None
    match = best_jaccard_match(members, previous[0])
    agree = (centroid * previous[1][torch.from_numpy(match)]).sum(dim=-1) >= 0
    orientation = torch.where(agree, 1.0, -1.0)
    return signs * orientation[:, None], centroid * orientation[:, None], match


def signs_against_centroid(profiles: Tensor, centroid: Tensor) -> Tensor:
    """Each member's sign against a given centroid [K, P], 0 counting as +1: at test, the last training epoch's."""
    return torch.where((profiles * centroid[:, None]).sum(dim=-1) >= 0, 1.0, -1.0)


def module_reversals(signs: Tensor, members: np.ndarray, previous_signs: Tensor, previous_members: np.ndarray, match: np.ndarray) -> np.ndarray:
    """[K] bool: more than half of the members a module keeps from its matched module of the epoch before changed sign."""
    reversed_modules = np.zeros(len(members), dtype=bool)
    for k in range(len(members)):
        before = {int(node): float(sign) for node, sign in zip(previous_members[match[k]], previous_signs[match[k]])}
        kept = [(float(sign), before[int(node)]) for node, sign in zip(members[k], signs[k]) if int(node) in before]
        if kept:
            reversed_modules[k] = sum(now != then for now, then in kept) > len(kept) / 2
    return reversed_modules


def fixed_channel_expansion(seed: int, settings: AttentionRerunSettings, num_node_types: int) -> tuple[Tensor, Tensor]:
    """E [C, D], a fixed random channel expansion, and g [T, D], a fixed positive gain per node type (the encoder's
    channel expansion and its gate by node kind)."""
    generator = np.random.default_rng([seed, CHANNEL_STREAM])
    expansion = generator.normal(0.0, 1.0, size=(settings.channels, settings.state_width)) / math.sqrt(settings.channels)
    gain = generator.uniform(settings.smallest_state_gain, settings.largest_state_gain, size=(num_node_types, settings.state_width))
    return torch.from_numpy(expansion).float(), torch.from_numpy(gain).float()


class RerunAttentionReadout(nn.Module):
    """9.158 (14), (17), (18) on a node state of several channels: a pointwise value per member, an attention whose
    first key is |v| (9.159 (18) of 4 December 2026 divides it by its node type's RMS; this check predates that) and
    second a learned reading per node type of the signed state read before the flip, the flip with
    the sign carried forward, a scale per head and a bias per module into a sigmoid, and the noisy-OR to the module's
    own symptom."""

    def __init__(self, arm: str, num_modules: int, channel_expansion: Tensor, state_gain: Tensor, second_head_query_sd: float) -> None:
        super().__init__()
        if arm not in ATTENTION_ARMS:
            raise ValueError(f"arm must be one of {ATTENTION_ARMS}, not {arm!r}")
        num_node_types, state_width = state_gain.shape
        self.arm = arm
        self.flips = arm != "attention_unflipped"
        heads = 2 if arm == "attention_contrast" else 1
        self.register_buffer("channel_expansion", channel_expansion)
        self.register_buffer("state_gain", state_gain)
        # one weight vector per node type and no bias (9.158 (14)), started so that v is channel 0's response
        reading = channel_expansion.T @ torch.linalg.solve(channel_expansion @ channel_expansion.T, torch.eye(channel_expansion.shape[0])[:, 0])
        self.value_weight = nn.Parameter(reading[None] / state_gain)
        query = torch.zeros(num_modules, heads, 2)  # zero: the plain mean
        if heads == 2:  # the second head starts elsewhere and at scale 0, so that the two heads can part
            query[:, 1] = second_head_query_sd * torch.randn(num_modules, 2)
        self.query = nn.Parameter(query)
        self.key_weight = nn.Parameter(torch.randn(num_node_types, state_width) / math.sqrt(state_width))
        self.key_bias = nn.Parameter(torch.zeros(num_node_types)) if arm == "attention_with_type_key_bias" else None
        scale = torch.zeros(num_modules, heads)
        scale[:, 0] = 1.0
        self.readout_scale = nn.Parameter(scale)  # 9.159 (12): each head's own scale, which may be negative
        self.readout_bias = nn.Parameter(torch.zeros(num_modules))
        self.link_logit = nn.Parameter(torch.zeros(num_modules))
        self.leak_logit = nn.Parameter(torch.zeros(num_modules))

    def node_state(self, channels: Tensor, member_type: Tensor) -> Tensor:
        """channels [P, K, M, C]; s = (channels @ E) * g_type, [P, K, M, D], zero where every channel is zero."""
        return (channels @ self.channel_expansion) * self.state_gain[member_type][None]

    def readings_per_channel(self) -> tuple[Tensor, Tensor]:
        """[T, C] each: v = u_type . s and the second key w_type . s / |w_type| written as readings of the channels,
        s being linear in them; the same numbers as reading the state, without forming it (a test checks this)."""
        value = (self.state_gain * self.value_weight) @ self.channel_expansion.T
        key = (self.state_gain * self.key_weight) @ self.channel_expansion.T / self.key_weight.norm(dim=-1, keepdim=True).clamp_min(SMALLEST_NORM)
        return value, key

    def weights_and_values(self, channels: Tensor, reached: Tensor, member_type: Tensor, signs: Tensor) -> tuple[Tensor, Tensor]:
        """The attention weights [P, K, H, M] over the reached members and the (flipped) member values [P, K, M]."""
        value_reading, key_reading = self.readings_per_channel()
        value = (channels * value_reading[member_type][None]).sum(dim=-1)
        second_key = (channels * key_reading[member_type][None]).sum(dim=-1)  # the signed state, read before the flip
        if self.key_bias is not None:
            second_key = second_key + self.key_bias[member_type][None]
        score = self.query[None, :, :, 0, None] * value.abs()[:, :, None] + self.query[None, :, :, 1, None] * second_key[:, :, None]
        weight = masked_softmax(score, reached[:, :, None].expand_as(score))
        if self.flips:
            value = value * signs[None]
        return weight, value

    def activation_logit(self, weight: Tensor, value: Tensor) -> Tensor:
        """sum over heads of scale_h sum_i a_hi v_i, plus a bias per module; 0 plus the bias where nothing is reached."""
        return (self.readout_scale[None] * (weight * value[:, :, None]).sum(dim=-1)).sum(dim=-1) + self.readout_bias

    def symptom_probability(self, activation_logit: Tensor) -> Tensor:
        link, leak = torch.sigmoid(self.link_logit), torch.sigmoid(self.leak_logit)
        return 1.0 - (1.0 - leak) * (1.0 - link * torch.sigmoid(activation_logit))


@dataclass
class NodeMajorRows:
    """One block of rows of an AttentionWorld stored node by node, so that a membership draw gathers whole rows."""
    channels: Tensor  # [N, P, C]
    reached: Tensor  # [N, P]
    response: Tensor  # [N, P]
    node_type: Tensor  # [N]


def node_major_rows(aw: AttentionWorld, rows: slice) -> NodeMajorRows:
    return NodeMajorRows(aw.channels[rows].permute(1, 0, 2).contiguous(), aw.world.reached[rows].T.contiguous(),
                         aw.world.scaled_response[rows].T.contiguous(), torch.from_numpy(aw.world.node_type))


def gathered_channels(block: NodeMajorRows, members: np.ndarray) -> tuple[Tensor, Tensor, Tensor, Tensor]:
    """channels [P, K, M, C], reached [P, K, M], member_type [K, M] and profiles [K, M, P] of the given members."""
    index = torch.from_numpy(members)
    return (block.channels[index].permute(2, 0, 1, 3).contiguous(), block.reached[index].permute(2, 0, 1).contiguous(), block.node_type[index],
            block.response[index])


def fit_attention_rerun(aw: AttentionWorld, arm: str, churn_rate: float, num_training: int, seed: int,
                        settings: AttentionRerunSettings) -> dict:
    torch.manual_seed(seed)
    generator = np.random.default_rng(seed + 1_000_003)
    world = aw.world
    num_node_types = int(world.node_type.max()) + 1
    expansion, gain = fixed_channel_expansion(seed, settings, num_node_types)
    model = RerunAttentionReadout(arm, len(world.module_kind), expansion, gain, settings.second_head_query_sd)
    train, test = slice(0, num_training), slice(num_training, None)
    training_block, test_block = node_major_rows(aw, train), node_major_rows(aw, test)
    labels = world.labels[train]
    with torch.no_grad():
        base_rate = labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
        model.leak_logit.copy_(torch.log(base_rate) - torch.log1p(-base_rate))
    optimiser = torch.optim.Adam(model.parameters(), lr=settings.learning_rate)
    previous, previous_signs, previous_rule_signs = None, None, None
    reversals_carried, reversals_rule = [], []
    for _ in range(settings.epochs):
        members = churned_members(world, churn_rate, generator)
        channels, reached, member_type, profiles = gathered_channels(training_block, members)
        signs, centroid, match = carried_signs(profiles, members, settings.flip_passes, previous)
        rule_signs, _ = flip_signs_and_centroid(profiles, settings.flip_passes)  # the 1 December rule, measured beside
        if previous is not None:
            reversals_carried.append(module_reversals(signs, members, previous_signs, previous[0], match))
            reversals_rule.append(module_reversals(rule_signs, members, previous_rule_signs, previous[0], match))
        previous, previous_signs, previous_rule_signs = (members, centroid), signs, rule_signs
        weight, value = model.weights_and_values(channels, reached, member_type, signs)
        probability = model.symptom_probability(model.activation_logit(weight, value))
        loss = nn.functional.binary_cross_entropy(probability.clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR), labels)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()

    last_members, last_centroid = previous
    readings = {}
    with torch.no_grad():
        for draw, members in (("churned", churned_members(world, churn_rate, generator)), ("true", world.module_members)):
            match = best_jaccard_match(members, last_members)
            train_profiles = gathered_channels(training_block, members)[3]
            signs = signs_against_centroid(train_profiles, last_centroid[torch.from_numpy(match)])
            channels, reached, member_type, _ = gathered_channels(test_block, members)
            weight, value = model.weights_and_values(channels, reached, member_type, signs)
            readings[draw] = (members, signs, match, reached, weight, value, model.activation_logit(weight, value))
        # 0 by construction once the flip has settled: the test signs are taken against the last epoch's centroid, and
        # the last epoch's signs are signs against it; kept in the record and not put on the page (3 December 2026)
        test_reversed = module_reversals(readings["churned"][1], readings["churned"][0], previous_signs, last_members, readings["churned"][2])
        probability = model.symptom_probability(readings["churned"][6])
    members, signs, _, reached, weight, value, logit = readings["churned"]
    test_values = world.scaled_response[test][:, torch.from_numpy(members)]
    most_moved = torch.where(reached, test_values.abs(), torch.full_like(test_values, -1.0)).argmax(dim=-1, keepdim=True)  # [P, K, 1]
    first_head = weight[:, :, 0]
    share_on_most_moved = first_head.gather(-1, most_moved).squeeze(-1)
    effective_members = 1.0 / (first_head ** 2).sum(dim=-1).clamp_min(SMALLEST_NORM)
    read_reached = reached.any(dim=-1)
    per_module = []
    for k, kind in enumerate(world.module_kind):
        true_reached = world.planted_module_reached[test, k].numpy()
        labels_k = world.labels[test, k].numpy()
        two_classes = 0 < labels_k.sum() < len(labels_k)
        spearman = {}
        for draw in ("churned", "true"):
            statistic = spearmanr(readings[draw][6][true_reached, k].numpy(), world.planted_value[test][true_reached, k].numpy()).statistic
            spearman[draw] = None if np.isnan(statistic) else float(statistic)
        per_module.append({
            "module": k, "kind": kind, "spearman_churned_draw": spearman["churned"], "spearman_true_members": spearman["true"],
            "auroc": float(roc_auc_score(labels_k, probability[:, k].numpy())) if two_classes else None,
            "planted_auroc": float(roc_auc_score(labels_k, world.planted_probability[test, k].numpy())) if two_classes else None,
            "share_on_most_moved_member": float(share_on_most_moved[read_reached[:, k], k].mean()) if read_reached[:, k].any() else None,
            "effective_members": float(effective_members[read_reached[:, k], k].mean()) if read_reached[:, k].any() else None,
            "query": model.query.detach()[k].numpy().round(3).tolist(), "head_scale": model.readout_scale.detach()[k].numpy().round(3).tolist(),
            "reversal_share_carried": float(np.mean([epoch[k] for epoch in reversals_carried])) if reversals_carried else None,
            "reversal_share_1_december_rule": float(np.mean([epoch[k] for epoch in reversals_rule])) if reversals_rule else None,
            "reversed_at_test": bool(test_reversed[k]),
            "minority_flipped": int(min((aw.reference_signs[k] < 0).sum(), (aw.reference_signs[k] > 0).sum())),
        })
    return {"check": "attention", "arm": arm, "convention": aw.convention, "churn_rate": churn_rate, "num_training": num_training,
            "seed": seed, "final_training_loss": loss.item(), "modules": per_module}


# ---------------------------------------------------------------------------------------------------------------------
# Jobs
# ---------------------------------------------------------------------------------------------------------------------

def job_grid(arguments: argparse.Namespace) -> list[tuple]:
    """Every fit of the run. Check A layer 2 is two sweeps: starts and schedules by link form and churn under the
    reference price (9.159 (8) to (10), (16), (17)); and every price arm by link form at the ruled start, one schedule
    and churn 0 (9.160). The choice-only arm is the gate form's reading only. Check B runs the arms with and without
    the flip at every churn rate and the contrast and key-bias arms at the first two."""
    jobs = [("static", seed, size) for seed in arguments.static_seeds for size in arguments.training_sizes]
    base, arms = BASE_TRAINED_ARM.name, [arm.name for arm in trained_price_arms()]
    for seed in arguments.seeds:
        for restart in arguments.restarts:
            for size in arguments.training_sizes:
                for form in LINK_FORMS:
                    for start in STARTS:
                        for schedule in SCHEDULES:
                            for churn in arguments.link_churn_rates:
                                jobs.append(("trained", form, start, schedule, base, churn, size, seed, restart))
                    for arm in arms[1:]:
                        if arm.startswith("b: log_candidates, no number cost") and form != "gate":
                            continue
                        jobs.append(("trained", form, "half_open", arguments.price_schedule, arm, 0.0, size, seed, restart))
    for seed in arguments.seeds:
        for size in arguments.training_sizes:
            for convention in CONVENTIONS:
                for arm in ATTENTION_ARMS:
                    rates = arguments.attention_churn_rates if arm in ("attention_as_ruled", "attention_unflipped") else arguments.attention_churn_rates[:2]
                    jobs += [("attention", arm, convention, churn, size, seed) for churn in rates]
    return jobs


def job_key(job: tuple) -> str:
    return json.dumps(list(job))


def run_one_job(job: tuple, largest: int, link_settings: LinkRerunSettings, attention_settings: AttentionRerunSettings) -> dict:
    """One job in a worker process, one thread for torch and for the BLAS library (scipy's L-BFGS-B ran seven times
    slower with the BLAS threads free, as measured while this script was built)."""
    from threadpoolctl import threadpool_limits

    torch.set_num_threads(1)
    with threadpool_limits(1):
        started = time.time()
        if job[0] == "static":
            _, seed, size = job
            result = static_layer(seed, size, largest, WorldSettings(modules_per_kind=LinkCheckSettings.modules_per_kind), link_settings)
        elif job[0] == "trained":
            _, form, start, schedule, arm_name, churn, size, seed, restart = job
            arm = {arm.name: arm for arm in trained_price_arms()}[arm_name]
            world = link_world(seed, largest, size, WorldSettings(modules_per_kind=LinkCheckSettings.modules_per_kind), link_settings)
            result = fit_trained_links(world, form, start, schedule, arm, churn, size, seed, restart, link_settings)
        else:
            _, arm, convention, churn, size, seed = job
            world = attention_world(seed, largest, size, convention, WorldSettings(), attention_settings)
            result = fit_attention_rerun(world, arm, churn, size, seed, attention_settings)
    result["job"] = list(job)
    result["seconds"] = time.time() - started
    return result


def run_job_star(packed: tuple) -> dict:
    return run_one_job(*packed)


# ---------------------------------------------------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------------------------------------------------

def mean_and_spread(values: list) -> tuple[float, float]:
    values = [value for value in values if value is not None]
    return (float(np.mean(values)), float(np.std(values))) if values else (float("nan"), float("nan"))


def formatted(mean_and_sd: tuple[float, float], digits: int) -> str:
    mean, spread = mean_and_sd
    return "n/a" if math.isnan(mean) else f"{mean:.{digits}f} ({spread:.{digits}f})"


def restart_agreement(runs: list[dict]) -> tuple[float, int, int]:
    """9.159 (10): the mean Jaccard index of the open sets of restarts on one world, over pairs and worlds, a pair of
    empty sets scoring 0 as a failure; and the number of such pairs, of all pairs."""
    scores, empty_pairs = [], 0
    for seed in sorted({run["world_seed"] for run in runs}):
        sets = [set(map(tuple, run["open_links"])) for run in runs if run["world_seed"] == seed]
        for first, second in itertools.combinations(sets, 2):
            if not first and not second:
                empty_pairs += 1
                scores.append(0.0)
            else:
                scores.append(jaccard(first, second))
    return (float(np.mean(scores)) if scores else float("nan")), empty_pairs, len(scores)


def schedule_agreement(runs: list[dict]) -> tuple[float, int]:
    """9.159 (9): the mean Jaccard index of the open sets reached under different schedules from the same world,
    restart and start, two empty sets scoring 0; and the number of pairs."""
    groups: dict = {}
    for run in runs:
        groups.setdefault((run["world_seed"], run["restart"]), []).append(set(map(tuple, run["open_links"])))
    scores = [0.0 if not a and not b else jaccard(a, b) for sets in groups.values() for a, b in itertools.combinations(sets, 2)]
    return (float(np.mean(scores)) if scores else float("nan")), len(scores)


def trained_row(cell: list[dict]) -> list[str]:
    """The columns of a layer-2 table for one cell of fits."""
    agreement, empty_pairs, pairs = restart_agreement(cell)
    since = [run["epochs_since_last_change"] for run in cell]
    quality = lambda key, field: formatted(mean_and_spread([run[key][field] for run in cell]), 2)
    return [formatted(mean_and_spread([run["open_test_time"]["open"] for run in cell]), 1),
            quality("open_test_time", "precision"), quality("open_test_time", "recall_strong"), quality("open_test_time", "recall_weak"),
            f"{quality('open_expected_above_half', 'precision')} / {quality('open_expected_above_half', 'recall')}",
            f"{formatted(mean_and_spread([run['open_expected_above_0']['open'] for run in cell]), 0)} / {quality('open_expected_above_0', 'recall')}",
            f"{agreement:.2f} ({empty_pairs} of {pairs})",
            formatted(mean_and_spread([run["switches_per_epoch_after_burn_in"] for run in cell]), 3),
            f"{np.mean(since):.0f} ({min(since)})",
            f"{sum(run['open_test_time']['open'] == 0 for run in cell)} of {len(cell)}",
            f"{formatted(mean_and_spread([run['auroc_test_time'] for run in cell]), 3)} / {formatted(mean_and_spread([run['auroc_expected'] for run in cell]), 3)} / "
            f"{mean_and_spread([run['auroc_planted'] for run in cell])[0]:.3f}",
            f"{mean_and_spread([run['objective_mean_absolute_change_final_window'] for run in cell])[0]:.1e}",
            f"{mean_and_spread([run['prediction_mean_absolute_change_final_window'] for run in cell])[0]:.1e}"]


TRAINED_HEADER = ("open | precision | recall, 0.9 links | recall, 0.3 links | expected value above 0.5: precision / recall "
                  "| expected value above 0: open / recall | restart agreement (empty pairs) | switches per epoch after burn-in "
                  "| epochs since the set last changed: mean (least) | fits with no open link | AUROC: test-time / expected / planted "
                  "| objective change per epoch, final window | prediction change per epoch, final window")


def render_static(runs: list[dict], sizes: list[int]) -> list[str]:
    lines = ["## Check A, layer 1: the price comparison in a fit that can represent the world (9.160 (12))", "",
             f"{len({run['seed'] for run in runs})} worlds per training size (seeds {sorted({run['seed'] for run in runs})}). Each "
             "world: 16 modules, 12 symptoms, 192 candidate links, each placed link 0.9 or 0.3 (9.159 (2)). Modules read on "
             "their true members (churn 0). Totals over the worlds unless stated.", ""]
    lines += ["### Representability (9.160 (11))", "",
              "Loss in nats on the training labels, minus the planted probabilities' loss, mean over worlds (least to "
              "greatest). The head's form at the true parameters reaches 0 exactly, so the form can represent the world. "
              "The fitted columns are the Bernoulli loss alone at the joint fit, which minimises that loss plus 9.160's "
              f"activation price (normal prior, sd {MODULE_NUMBER_PRIOR_SD:g}, on every scale and bias); the price bounds the "
              "activations, so the fit no longer drops far below 0 by sharpening them into steps.", "",
              "| training perturbations | head's form at the true parameters | links held at the planted strengths, scales, biases and leaks fitted | everything fitted, from the truth | everything fitted, from a neutral start | 1 December world (reach step): links held | 1 December world: everything fitted |",
              "|---|---|---|---|---|---|---|"]
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if not cell:
            continue
        def gap(key: str, planted_key: str = "planted_loss") -> str:
            values = [run["representability"][key] - run["representability"][planted_key] for run in cell]
            return f"{np.mean(values):+.2f} ({min(values):+.2f} to {max(values):+.2f})"
        lines.append(f"| {size} | {gap('head_form_at_truth_loss')} | {gap('links_held_fit_from_truth_loss')} | {gap('joint_fit_from_truth_loss')} "
                     f"| {gap('joint_fit_from_neutral_loss')} | {gap('with_reach_step_links_held_fit_from_truth_loss', 'with_reach_step_planted_loss')} "
                     f"| {gap('with_reach_step_joint_fit_from_truth_loss', 'with_reach_step_planted_loss')} |")
    lines += render_joint_fit_convergence(runs, sizes)
    lines += ["", "### What the links are worth in that fit", "",
              "Planted links gaining under 0.1 nat or under 1 nat: all planted links, then in brackets the 0.9 links; the 0.3 "
              "links. These worlds plant links of 0.9 and of 0.3 (9.159 (2)), so the total mixes the two strengths and is "
              "not comparable with a count over links of one strength; the split gives each.", "",
              "| training perturbations | planted 0.9 / 0.3 links | planted links gaining under 0.1 nat / under 1 nat: all (0.9; 0.3) | best chance link's gain, mean (greatest) | median number cost R, planted / unplanted: uniform | arcsine |",
              "|---|---|---|---|---|---|"]
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if not cell:
            continue
        best = [run["best_chance_gain"] for run in cell]
        median = lambda key, prior: np.mean([run[key][prior] for run in cell])
        def below(threshold: str, total_key: str) -> str:
            total = sum(run[total_key] for run in cell)
            if not all("gain_planted_below_by_strength" in run for run in cell):
                return f"{total} (by strength not recorded)"
            strong, weak = (sum(run["gain_planted_below_by_strength"][threshold][name] for run in cell) for name in ("strong", "weak"))
            return f"{total} ({strong}; {weak})"
        lines.append(f"| {size} | {sum(run['planted_strong'] for run in cell)} / {sum(run['planted_weak'] for run in cell)} "
                     f"| {below('0.1', 'gain_planted_below_0_1')} / {below('1', 'gain_planted_below_1')} "
                     f"| {np.mean(best):.2f} ({max(best):.2f}) | {median('number_cost_median_planted', 'uniform'):.2f} / {median('number_cost_median_unplanted', 'uniform'):.2f} "
                     f"| {median('number_cost_median_planted', 'arcsine'):.2f} / {median('number_cost_median_unplanted', 'arcsine'):.2f} |")
    lines += ["", "### Every price arm (9.160 (1) to (8), (13))", "",
              "A link is kept when its profile gain exceeds its price (nats). Out: planted links not kept, of the planted 0.9 "
              "and 0.3 links; in: unplanted links kept. Median price: over planted links, mean over worlds (n/a where the "
              "price is not one number per link). The arms are not ranked here.", "",
              "| price arm | " + " | ".join(f"{size}: 0.9 out | {size}: 0.3 out | {size}: chance in | {size}: median price" for size in sizes) + " |",
              "|---" * (1 + 4 * len(sizes)) + "|"]
    for arm in static_price_arms():
        cells = []
        for size in sizes:
            cell = [run for run in runs if run["num_training"] == size]
            if not cell:
                cells += ["n/a"] * 4
                continue
            records = [run["arms"][arm.name] for run in cell]
            prices = [record["median_price_planted"] for record in records if record["median_price_planted"] is not None]
            cells += [f"{sum(r['planted_out_strong'] for r in records)} of {sum(run['planted_strong'] for run in cell)}",
                      f"{sum(r['planted_out_weak'] for r in records)} of {sum(run['planted_weak'] for run in cell)}",
                      f"{sum(r['chance_in'] for r in records)} of {sum(run['unplanted'] for run in cell)}",
                      f"{np.mean(prices):.2f}" if prices else "n/a"]
        lines.append(f"| {arm.name} | " + " | ".join(cells) + " |")
    lines += ["", "### A module's own numbers (9.160 (8))", "",
              f"The number cost of a module's scale and bias at the joint fit (normal prior, sd {MODULE_NUMBER_PRIOR_SD:g}), nats per "
              "module, mean over modules and worlds. It is the same whichever links are open, so it does not move a link's choice; in "
              "training it is a constant with no gradient. Beside the mean under P cancels, the median and the greatest over "
              "the modules of all worlds.", "",
              "| training perturbations | P cancels: mean (median; greatest) | P kept |", "|---|---|---|"]
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if cell:
            per_module = [cost for run in cell for cost in run["module_number_cost"]["per_module_P_cancels"]]
            lines.append(f"| {size} | {np.mean([run['module_number_cost']['P_cancels'] for run in cell]):.2f} "
                         f"({np.median(per_module):.2f}; {max(per_module):.2f}) "
                         f"| {np.mean([run['module_number_cost']['P_kept'] for run in cell]):.2f} |")
    lines += ["", "### Evidenced negatives (9.160 (16), 9.92)", "",
              "The label model is the session's design (see the choices above). Planted links kept when at most 0 / 2 / 5 "
              "chance links per world are admitted, by the profile gain under each likelihood, totals over worlds; then, at "
              "2 chance links, the planted links kept of those on a symptom shared with 0 to 1, 2 to 3, or 4 or more other "
              "planted modules.", "",
              "| training perturbations | labels | kept at 0 / 2 / 5 chance | evidenced negatives | kept by sharing: 0-1 | 2-3 | 4 or more |",
              "|---|---|---|---|---|---|---|"]
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if not cell:
            continue
        for key in cell[0]["evidenced_negatives"]:
            kept = [sum(run["evidenced_negatives"][key][str(c)] for run in cell) for c in (0, 2, 5)]
            negatives = sum(run["evidenced_negatives"][key].get("evidenced_negatives", 0) for run in cell)
            sharing = []
            for bin_name in cell[0]["evidenced_negatives_by_sharing"][key]:
                kept_bin = sum(run["evidenced_negatives_by_sharing"][key][bin_name][0] for run in cell)
                total_bin = sum(run["evidenced_negatives_by_sharing"][key][bin_name][1] for run in cell)
                sharing.append(f"{kept_bin} of {total_bin}")
            label = "observed yes or no (reference)" if key == "observed" else key
            propensities = {run["evidenced_negatives"][key].get("propensity") for run in cell}
            if key != "observed" and len(propensities) == 1 and None not in propensities:
                label += f", fitted with propensity {propensities.pop():g}"
            lines.append(f"| {size} | {label} | {' / '.join(map(str, kept))} | {negatives if key != 'observed' else 'n/a'} | " + " | ".join(sharing) + " |")
    lines += render_determinability(runs, sizes)
    return lines


JOINT_FITS = (("from_truth", "everything fitted, from the truth"), ("from_neutral", "everything fitted, from a neutral start"),
              ("links_held", "links held"), ("with_reach_step_links_held", "1 December world: links held"),
              ("with_reach_step", "1 December world: everything fitted"))


def render_joint_fit_convergence(runs: list[dict], sizes: list[int]) -> list[str]:
    """How each joint fit of layer 1 stopped: the fits that reached the cap, of all, and the iterations taken."""
    recorded = [run for run in runs if "joint_fit_convergence" in run]
    lines = ["", f"Convergence of these joint fits (L-BFGS-B, stopped when the objective -- the Bernoulli loss plus 9.160's "
             f"activation price -- falls by less than {JOINT_FIT_TOLERANCE:g} nats over {JOINT_FIT_WINDOW} iterations, or by "
             f"L-BFGS-B's own convergence, with a cap of {JOINT_FIT_CAP} iterations; \"Choices the session made\"): the fits "
             "that reached the cap or stopped on a failed line search, of the fits, and the iterations taken (least to "
             "greatest). The layer is read at the lower-objective of the fits from the truth and from the neutral start.", ""]
    if len(recorded) < len(runs):
        lines += [f"{len(runs) - len(recorded)} of the {len(runs)} layer-1 fits on this page were made before convergence was "
                  "recorded and are not counted here.", ""]
    if not recorded:
        return lines
    lines += ["| training perturbations | " + " | ".join(label for _, label in JOINT_FITS) + " |", "|---" * (1 + len(JOINT_FITS)) + "|"]
    for size in sizes:
        cell = [run["joint_fit_convergence"] for run in recorded if run["num_training"] == size]
        if not cell:
            continue
        cells = []
        for name, _ in JOINT_FITS:
            records = [record[name] for record in cell]
            capped = sum(record["stop"] == "cap" for record in records)
            abnormal = sum(record["stop"] == "abnormal" for record in records)
            iterations = [record["iterations"] for record in records]
            cells.append(f"{capped} at the cap" + (f", {abnormal} failed line search" if abnormal else "")
                         + f" of {len(records)}; {min(iterations)} to {max(iterations)}")
        lines.append(f"| {size} | " + " | ".join(cells) + " |")
    every = [record[name] for run in recorded for record in [run["joint_fit_convergence"]] for name, _ in JOINT_FITS]
    lines += ["", f"In all, {sum(record['stop'] == 'cap' for record in every)} of the {len(every)} joint fits reached the cap "
              f"and {sum(not record['converged'] for record in every)} did not converge."]
    return lines


def render_determinability(runs: list[dict], sizes: list[int]) -> list[str]:
    lines = ["", "### Open, closed or not determinable from these labels (9.160 (17))", "",
             "A link is not determinable when a floor on the error of telling the labels with the link from the labels "
             "without it exceeds the cut-off. B is the Bhattacharyya distance between the two label distributions, summed "
             "over the training rows. Two forms of the floor from the same B, which form the readout uses being open: "
             "`half_exp`, 1/2 exp(-2 B), as section 2.3 of `docs/records/2026-12/weak_links_2026-12-02.md` derives it, "
             "written here as the record has it; and `sqrt`, the tighter 1 - sqrt(1 - exp(-2 B)) (Polyanskiy and Wu, eq. "
             "14.19; Sason and Verdu 2016, Theorem 19), reported by a Fable check of the bound on 2 December 2026. "
             "**What the floor bounds:** the error of a rule under the planted (or fitted) model plus its largest error "
             "over the models without the link, not either error alone; and it assumes the labels independent across rows "
             "under both models. The floor is computed from the fitted model (the joint fit, with each symptom's links and "
             "leak refitted; what real labels allow) and from the planted truth, each against the oracle alternative (the "
             "link set to 0, all else fixed) and the mimic (the link at 0, the symptom's other links and leak refitted to "
             "come closest). Both cut-offs, 0.05 and 0.25, are illustrative: the cut-off is open. Not-determinable counts "
             "per class, totals over worlds (0.9 links / 0.3 links / unplanted):", "",
             "| training perturbations | floor | cut-off | " + " | ".join(f"{reference}, {alternative}" for reference in FLOOR_REFERENCES for alternative in FLOOR_ALTERNATIVES) + " |",
             "|---" * (3 + len(FLOOR_REFERENCES) * len(FLOOR_ALTERNATIVES)) + "|"]
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if not cell:
            continue
        for form in FLOOR_FORMS:
            for cutoff in FLOOR_CUTOFFS:
                cells = []
                for reference in FLOOR_REFERENCES:
                    for alternative in FLOOR_ALTERNATIVES:
                        key = f"{reference} {alternative} {form} {cutoff:g}"
                        counts = [sum(run["not_determinable_counts"][key][name] for run in cell) for name in ("strong", "weak", "unplanted")]
                        cells.append(" / ".join(map(str, counts)))
                lines.append(f"| {size} | {form} | {cutoff:g} | " + " | ".join(cells) + " |")
    lines += ["", f"Of the planted links: {', '.join(f'{size}: {sum(run['planted_strong'] for run in runs if run['num_training'] == size)} at 0.9 and {sum(run['planted_weak'] for run in runs if run['num_training'] == size)} at 0.3' for size in sizes)}. "
              "For an unplanted link the truth has no strength, so the floor from the truth is taken with the link at the "
              "strength the fit gives it (a choice of the session).", "",
              "Drift: links whose state (not determinable or not) differs between the fitted model and the truth, totals over "
              "worlds, as not determinable from the fitted model only / from the truth only (0.9 links; 0.3 links; unplanted). "
              "The open-or-closed part of the state is the price's and is the same under both, so this is the whole of the "
              "disagreement between the two three-state reports, for every price arm.", "",
              "| training perturbations | floor | " + " | ".join(f"{alternative}, {cutoff:g}" for alternative in FLOOR_ALTERNATIVES for cutoff in FLOOR_CUTOFFS) + " |",
              "|---" * (2 + len(FLOOR_ALTERNATIVES) * len(FLOOR_CUTOFFS)) + "|"]
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if not cell:
            continue
        for form in FLOOR_FORMS:
            cells = []
            for alternative in FLOOR_ALTERNATIVES:
                for cutoff in FLOOR_CUTOFFS:
                    key = f"{alternative} {form} {cutoff:g}"
                    parts = []
                    for name in ("strong", "weak", "unplanted"):
                        fitted_only = sum(run["not_determinable_drift"][key][name]["not_determinable_fitted_only"] for run in cell)
                        truth_only = sum(run["not_determinable_drift"][key][name]["not_determinable_truth_only"] for run in cell)
                        parts.append(f"{fitted_only} / {truth_only}")
                    cells.append("; ".join(parts))
            lines.append(f"| {size} | {form} | " + " | ".join(cells) + " |")
    for size in sizes:
        cell = [run for run in runs if run["num_training"] == size]
        if not cell:
            continue
        for form in FLOOR_FORMS:
            for cutoff in FLOOR_CUTOFFS:
                lines += ["", f"Three states under each price arm, {size} training perturbations, floor `{form}`, cut-off {cutoff:g}: open / "
                          "closed / not determinable, for the 0.9 links; the 0.3 links; the unplanted links (totals over worlds).", "",
                          "| price arm | " + " | ".join(f"{reference}, {alternative}" for reference in FLOOR_REFERENCES for alternative in FLOOR_ALTERNATIVES) + " |",
                          "|---" * (1 + len(FLOOR_REFERENCES) * len(FLOOR_ALTERNATIVES)) + "|"]
                lines += three_state_rows(cell, form, cutoff)
    return lines


def three_state_rows(cell: list[dict], form: str, cutoff: float) -> list[str]:
    lines = []
    for arm in static_price_arms():
        cells = []
        for reference in FLOOR_REFERENCES:
            for alternative in FLOOR_ALTERNATIVES:
                key = f"{reference} {alternative} {form} {cutoff:g}"
                parts = []
                for name in ("strong", "weak", "unplanted"):
                    counts = [sum(run["arms"][arm.name]["three_state"][key][name][state] for run in cell) for state in ("open", "closed", "not_determinable")]
                    parts.append("/".join(map(str, counts)))
                cells.append("; ".join(parts))
        lines.append(f"| {arm.name} | " + " | ".join(cells) + " |")
    return lines


SAME_ARM_IN_TRAINING_TEXT = (
    f"In training, `{replace(BASE_TRAINED_ARM, choice='subset_code').name}` and `{PriceArm('data_chosen', None, 'uniform', 'P_cancels').name}` "
    "are one arm, not two readings: both charge R under the uniform prior with P cancelling, and the subset code's "
    "derivative in the expected open count k, d/dk ln C(M, k) = psi(M - k + 1) - psi(k + 1), is the data-chosen rate's "
    "ln((1 - pi) / pi) at pi = k / M (formed once per epoch) to within 0.1 nat while 5 or more links are expected open and 5 or more closed, "
    "so the gates move under nearly the same derivative per link. Both are kept, so the layer-2 tables hold nine distinct "
    "price arms and not ten. In layer 1 they are computed differently (the subset code by a greedy pass over the gains, "
    "stopped at the first link that does not pay its code length, the rate by EM over the links' evidence).")


def separate_gate_text(runs: list[dict]) -> str:
    """Why "expected value above 0.5" is not compared across the link forms, and which fits save the gate and the
    strength apart."""
    text = ("A link's expected value is its expected gate in the gate form and its expected gate times its strength in "
            "gate_times_strength, so in that form a link learned at 0.3 cannot pass 0.5: the column \"expected value above "
            "0.5\" is not comparable between the two link forms, and the comparison is not made across forms.")
    product_runs = [run for run in runs if run["link_form"] == "gate_times_strength"]
    without = sum("expected_gate_values" not in run for run in product_runs)
    if without == len(product_runs) and product_runs:
        return text + (f" The {without} gate-times-strength fits on this page were made before the gate and the strength were "
                       "saved apart (3 December 2026), so their expected gate alone cannot be read off.")
    if without:
        return text + (f" Of the {len(product_runs)} gate-times-strength fits on this page, {without} were made before the gate and "
                       "the strength were saved apart (3 December 2026) and do not have them.")
    return text + (" Every fit saves the expected gate, the test-time gate and the strength apart (`expected_gate_values`, "
                   "`test_time_gate_values`, `strength_values` in the JSON).")


def render_trained(runs: list[dict], sizes: list[int], churn_rates: list[float], price_schedule: str) -> list[str]:
    base = BASE_TRAINED_ARM.name
    lines = ["", "## Check A, layer 2: the head trained with hard-concrete links", "",
             f"Each cell is over up to {len({run['world_seed'] for run in runs})} worlds times {len({run['restart'] for run in runs})} restarts "
             "(the column of fits with no open link gives each cell's number of fits), mean (sd over fits) unless stated. Open: a link's test-time value above 0. Recall is given for the 0.9 and the "
             "0.3 links apart. Under the expected value (9.159 (16)) the open set is given at two cut-offs, above 0.5 and above "
             "0 (the expected gate is exactly 0 only below a log alpha of about -6.4). " + separate_gate_text(runs) + " Restart agreement (9.159 (10)): the "
             "mean Jaccard index of the open sets of restarts on one world, a pair of empty sets scoring 0, with the number "
             "of such pairs. Switches and epochs since the last change are read on the open set at the end of every epoch, "
             "after the burn-in. AUROC: mean over the symptoms with a planted link, on the test rows read on one membership "
             "draw. The last two columns are the secondary measures: the mean absolute change per epoch of the "
             "deterministic objective (likelihood at the test-time links plus the full price, per entry) and of the "
             "predictions (on the training rows, true members, test-time links) over the final epochs.", ""]
    lines += [f"### Starts and schedules (9.159 (8), (9)), under the reference price `{base}`", ""]
    finished_sizes = [size for size in sizes if any(run["num_training"] == size for run in runs)]
    lines += [f"No layer-2 fit at {size} training perturbations finished (see Run)." for size in sizes if size not in finished_sizes]
    lines += [""] if len(finished_sizes) < len(sizes) else []
    for size in finished_sizes:
        for churn in churn_rates:
            lines += [f"#### {size} training perturbations, churn {churn:g}", "",
                      "| link form | start | schedule | " + TRAINED_HEADER + " |", "|---" * (3 + TRAINED_HEADER.count("|") + 1) + "|"]
            for form in LINK_FORMS:
                for start in STARTS:
                    for schedule in SCHEDULES:
                        cell = [run for run in runs if run["price_arm"] == base and run["link_form"] == form and run["start"] == start
                                and run["schedule"] == schedule and run["churn_rate"] == churn and run["num_training"] == size]
                        if cell:
                            lines.append(f"| {form} | {start} | {schedule} | " + " | ".join(trained_row(cell)) + " |")
            lines.append("")
    lines += ["### Is the open set the same across schedules? (9.159 (9))", "",
              "The mean Jaccard index of the open sets reached under the three schedules from the same world, restart and "
              "start (two empty sets scoring 0), with the number of pairs.", "",
              "| training perturbations | churn | link form | " + " | ".join(STARTS) + " |", "|---" * (3 + len(STARTS)) + "|"]
    for size in finished_sizes:
        for churn in churn_rates:
            for form in LINK_FORMS:
                cells = []
                for start in STARTS:
                    cell = [run for run in runs if run["price_arm"] == base and run["link_form"] == form and run["start"] == start
                            and run["churn_rate"] == churn and run["num_training"] == size]
                    agreement, pairs = schedule_agreement(cell)
                    cells.append(f"{agreement:.2f} ({pairs})")
                lines.append(f"| {size} | {churn:g} | {form} | " + " | ".join(cells) + " |")
    lines += ["", f"### Every trained price arm (9.160), start half_open, schedule {price_schedule}, churn 0", "",
              SAME_ARM_IN_TRAINING_TEXT, ""]
    for size in finished_sizes:
        lines += [f"#### {size} training perturbations", "", "| price arm | link form | " + TRAINED_HEADER + " |",
                  "|---" * (2 + TRAINED_HEADER.count("|") + 1) + "|"]
        for arm in trained_price_arms():
            for form in LINK_FORMS:
                cell = [run for run in runs if run["price_arm"] == arm.name and run["link_form"] == form and run["start"] == "half_open"
                        and run["schedule"] == price_schedule and run["churn_rate"] == 0.0 and run["num_training"] == size]
                if cell:
                    lines.append(f"| {arm.name} | {form} | " + " | ".join(trained_row(cell)) + " |")
        lines.append("")
    gate_runs = [run for run in runs if run["link_form"] == "gate" and run["fractional_test_time_links"] is not None]
    if gate_runs:
        lines += [f"Gate form: test-time values strictly between 0 and 1 at the end, mean {np.mean([run['fractional_test_time_links'] for run in gate_runs]):.2f} "
                  f"per fit (greatest {max(run['fractional_test_time_links'] for run in gate_runs)}), over {len(gate_runs)} fits.", ""]
    return lines


def summarise_attention(runs: list[dict], measure: str) -> dict:
    """{(size, kind, arm, convention, churn): (mean over seeds of the kind's module mean, sd over seeds)}."""
    by_cell: dict = {}
    for run in runs:
        for kind in ATTENTION_KINDS:
            values = [module[measure] for module in run["modules"] if module["kind"] == kind and module[measure] is not None]
            if values:
                by_cell.setdefault((run["num_training"], kind, run["arm"], run["convention"], run["churn_rate"]), []).append(float(np.mean(values)))
    return {cell: (float(np.mean(values)), float(np.std(values))) for cell, values in by_cell.items()}


def reversal_at_test_count_text(runs: list[dict]) -> str:
    """How many module records of check B reverse at the test draw against the last epoch (`reversed_at_test`)."""
    records = [module["reversed_at_test"] for run in runs for module in run["modules"]]
    return f"{sum(records)} of the {len(records)} module records on this page reverse there"


def render_attention(runs: list[dict], sizes: list[int], churn_rates: list[float]) -> list[str]:
    seeds = sorted({run["seed"] for run in runs})
    lines = ["", "## Check B: the attention (9.158 (18); 9.159 (4) to (7), (11) to (15))", "",
             f"Eleven module kinds, four modules of each, one symptom per module; seeds {seeds}. Each cell: the mean over the "
             "kind's modules, then mean (sd) over seeds. The planted world has no reach step, so the AUROC no longer carries "
             "the step at the reach boundary. Convention: the module functions planted on the unflipped responses, or on the "
             "responses times the true members' flip signs (9.159 (4)). Spearman between the activation logit and the "
             "planted value on the test perturbations that reach the true module, read on one membership draw at the run's "
             "churn / on the true members.", ""]
    minority = [module["minority_flipped"] for run in runs if run["churn_rate"] == churn_rates[0] for module in run["modules"]]
    if minority:
        lines += [f"Members in the minority sign under the flip, per module (of 12): mean {np.mean(minority):.1f}, range {min(minority)} to {max(minority)}.", ""]
    spearman_churned = summarise_attention(runs, "spearman_churned_draw")
    spearman_true = summarise_attention(runs, "spearman_true_members")
    auroc = summarise_attention(runs, "auroc")
    planted = summarise_attention(runs, "planted_auroc")
    columns = [(arm, convention) for convention in CONVENTIONS for arm in ATTENTION_ARMS]
    for size in sizes:
        for churn in churn_rates:
            present = [(arm, convention) for arm, convention in columns
                       if any(run["arm"] == arm and run["convention"] == convention and run["churn_rate"] == churn and run["num_training"] == size for run in runs)]
            if not present:
                continue
            lines += [f"### {size} training perturbations, churn {churn:g}", "",
                      "Spearman, churned draw / true members:", "",
                      "| module kind | " + " | ".join(f"{arm}, planted {convention}" for arm, convention in present) + " |",
                      "|---" * (1 + len(present)) + "|"]
            for kind in ATTENTION_KINDS:
                cells = []
                for arm, convention in present:
                    key = (size, kind, arm, convention, churn)
                    first, second = spearman_churned.get(key, (float("nan"), 0)), spearman_true.get(key, (float("nan"), 0))
                    cells.append(f"{first[0]:.2f} / {second[0]:.2f} ({first[1]:.2f})")
                lines.append(f"| {kind} | " + " | ".join(cells) + " |")
            lines += ["", "AUROC against the test labels (planted ceiling, unflipped / flipped convention):", "",
                      "| module kind | planted | " + " | ".join(f"{arm}, planted {convention}" for arm, convention in present) + " |",
                      "|---" * (2 + len(present)) + "|"]
            for kind in ATTENTION_KINDS:
                ceilings = " / ".join(f"{planted.get((size, kind, present[0][0], convention, churn), (float('nan'),))[0]:.3f}" for convention in CONVENTIONS)
                cells = [f"{auroc.get((size, kind, arm, convention, churn), (float('nan'), 0))[0]:.3f}" for arm, convention in present]
                lines.append(f"| {kind} | {ceilings} | " + " | ".join(cells) + " |")
            lines.append("")
    lines += ["### Whole-module reversals (9.159 (11))", "",
              "The share of (epoch, module) pairs in which more than half of the members a module keeps from its matched "
              "module of the epoch before change sign: under the carried sign (used by the flipping arms) and under the 1 "
              "December rule (each epoch's centroid started at the member with the largest profile norm), computed beside it "
              "on the same draws. Mean over modules and seeds. No column is given for the test draw: at test each member's "
              "sign is taken against the last training epoch's centroid, and the last epoch's signs are themselves signs "
              "against that centroid once the flip has settled, so a reversal of the test draw against the last epoch is 0 "
              f"by construction ({reversal_at_test_count_text(runs)}) and does not say whether a module is read with the sign its "
              "readout learned. That would need a reference the fits do not save, so it is not computed from the saved fits.", "",
              "| training perturbations | arm | convention | " + " | ".join(f"churn {churn:g}: carried / 1 December rule" for churn in churn_rates) + " |",
              "|---" * (3 + len(churn_rates)) + "|"]
    for size in sizes:
        for arm in ("attention_as_ruled",):
            for convention in CONVENTIONS:
                cells = []
                for churn in churn_rates:
                    modules = [module for run in runs if run["arm"] == arm and run["convention"] == convention and run["churn_rate"] == churn
                               and run["num_training"] == size for module in run["modules"]]
                    if not modules:
                        cells.append("n/a")
                        continue
                    cells.append(f"{np.mean([m['reversal_share_carried'] for m in modules]):.3f} / {np.mean([m['reversal_share_1_december_rule'] for m in modules]):.3f}")
                lines.append(f"| {size} | {arm} | {convention} | " + " | ".join(cells) + " |")
    share = summarise_attention(runs, "share_on_most_moved_member")
    effective = summarise_attention(runs, "effective_members")
    lines += ["", "### Weight share (9.158 (17)) and the contrast arm's scales, churn 0", "",
              "Share of the (first head's) weight on the most-moved member / effective number of members 1 / sum a^2, on the "
              "test rows where the module as read has a reached member; for attention_contrast, the two heads' scales "
              "(mean over the kind's modules and seeds).", "",
              "| training perturbations | module kind | " + " | ".join(f"{arm}, planted {convention}" for convention in CONVENTIONS for arm in ("attention_as_ruled", "attention_unflipped"))
              + " | " + " | ".join(f"attention_contrast scales, planted {convention}" for convention in CONVENTIONS) + " |",
              "|---" * (2 + 2 * len(CONVENTIONS) + len(CONVENTIONS)) + "|"]
    for size in sizes:
        for kind in ATTENTION_KINDS:
            cells = []
            for convention in CONVENTIONS:
                for arm in ("attention_as_ruled", "attention_unflipped"):
                    key = (size, kind, arm, convention, 0.0)
                    cells.append(f"{share.get(key, (float('nan'),))[0]:.2f} / {effective.get(key, (float('nan'),))[0]:.1f}")
            for convention in CONVENTIONS:
                scales = [module["head_scale"] for run in runs if run["arm"] == "attention_contrast" and run["convention"] == convention
                          and run["churn_rate"] == 0.0 and run["num_training"] == size for module in run["modules"] if module["kind"] == kind]
                cells.append(", ".join(f"{value:.2f}" for value in np.mean(scales, axis=0)) if scales else "n/a")
            lines.append(f"| {size} | {kind} | " + " | ".join(cells) + " |")
    return lines + [""]


READINGS_TEXT = [
    "## Readings the session chose between", "",
    "Where a ruling reads two ways the run carries both as arms; none is settled here.", "",
    "- **Whether P cancels once R is exact (9.160 (4) and (7)).** (7) keeps \"the remainder the proposal dropped\" and makes "
    "a link's number cost \"the exact integral over its strength\"; that integral already grows as (1/2) ln P with the "
    "information in the labels. Read so (`P_cancels`), the number cost is R alone and P, counted as (4) rules, does not "
    "enter a link's price or a module's. Read as (1/2) ln P plus a remainder computed exactly (`P_kept`), the number cost "
    "is (1/2) ln P + R, with P in each of (4)'s two forms. Both are arms.",
    "- **What the gate form pays as a number (9.160 (1), (7); 9.158 (16)).** A link that is its own gate has no number "
    "apart from the gate. The `b:` arms integrate the gate's value as the link's strength; the `no number cost` arms "
    "charge the choice cost alone (in layer 2, the gate form only).",
    "- **The form of the choice cost (9.160 (2)).** \"About log2 N for N candidates\" by analogy with 9.158 (10): ln(K S) per "
    "link (`log_candidates`), ln S per link (`log_symptoms`), or the subset code ln(M + 1) + ln C(M, k) (`subset_code`).",
    "- **Which links are judged \"not determinable\" (9.160 (17)).** The ruling applies the floor to each link; this run "
    "reports a link as not determinable whenever its floor exceeds the cut-off, whatever the price decided, and open or "
    "closed by the price otherwise. The other reading, that the third state replaces \"closed\" only for links under the "
    "price, can be read off the same counts: an open link with a high floor is counted under not determinable here.",
    "",
]


def choices_text(link_settings: LinkRerunSettings, attention_settings: AttentionRerunSettings, price_schedule: str) -> list[str]:
    return [
        "## Choices the session made", "",
        "No ruling fixes these; each is the session's, for the owner to review.", "",
        f"- An epoch of check A is {link_settings.steps_per_epoch} full-batch Adam steps on one membership draw, with a fresh gate "
        "sample at every step and the module values and the number cost formed once at its start, as the trainer re-forms "
        "modules once per epoch and takes many steps in one (the 1 December check took one step per epoch).",
        f"- Check A trains {link_settings.epochs} epochs; the schedules reach the full cost by half of them; stability is read "
        f"after {link_settings.burn_in_fraction:.0%} of the epochs; the levelling over the last {link_settings.levelling_window}.",
        "- The schedules: none; a linear ramp over the first quarter; off for the first quarter, then a linear ramp over the "
        "second (as the 1 December reading's probe, off for 1000 of 4000 epochs and ramped over the next 1000).",
        f"- The mostly open start is log alpha {MOSTLY_OPEN_LOG_ALPHA:g} (the 1 December reading's probe). The gate-times-strength form "
        f"starts its strength at sigmoid({link_settings.initial_strength_logit:g}) = {1 / (1 + math.exp(-link_settings.initial_strength_logit)):.2f}, "
        "near 1, so both forms start from nearly the same expected link.",
        f"- The reference price for the sweeps of starts and schedules is `{BASE_TRAINED_ARM.name}`, and the price arms are trained "
        f"at the ruled start, the schedule `{price_schedule}` and churn 0, each reading varied from the reference one at a time. "
        "The reference is a point to vary from, not a recommendation: the price is the owner's, after a Fable reading.",
        "- The number cost holds the other links at their test-time values (the model as stated), not their expected values; "
        "it is integrated on a 64-point midpoint grid with the prior's exact mass per cell, its maximum refined by a "
        "parabola and checked at 0 and 1. In training it is computed in single precision.",
        "- The priors on a link's strength: Beta(1, 1) and Beta(1/2, 1/2) (the Jeffreys prior of a Bernoulli probability). "
        f"The prior on a module's scale and bias: normal, sd {MODULE_NUMBER_PRIOR_SD:g}. P below 1 is taken as 1.",
        f"- The smoothed-R arm averages R across epochs with weight {SMOOTHING_WEIGHT:g} on the earlier average.",
        "- The data-chosen rate is re-estimated each epoch as the mean probability of a link being open; in layer 1, by EM "
        "over each link's gain less its number cost, under each prior (one arm per prior).",
        f"- A second open set under the expected value, above {EXPECTED_OPEN_THRESHOLD:g}, beside \"above 0\".",
        "- Layer 1 counts each price arm's keeps link by link against the profile gain (as the price pass and the weak-links "
        "pass did), not by a joint search per arm; the subset code by a greedy pass over the gains, kept in order while each next "
        "link pays its code length and stopped at the first that does not, which is not always the code's exact minimum.",
        f"- Layer 1's joint fits (L-BFGS-B) stop when the objective (the loss plus 9.160's activation price, since 3 December "
        f"2026) falls by less than {JOINT_FIT_TOLERANCE:g} nats over {JOINT_FIT_WINDOW} "
        "iterations, or when L-BFGS-B stops by its own rules (no further reduction at machine precision; every projected "
        f"gradient component below 1e-6), with a cap of {JOINT_FIT_CAP} iterations; each fit records whether it converged and in "
        "how many iterations, and the counts are given under layer 1. On four fits of a probe on 3 December 2026 (world 0 at "
        "300 and world 7 at 1200 training perturbations, from the truth and from the neutral start) it stopped after 10871 to "
        "23445 iterations, and at 1200 the loss was still falling slowly there, by 0.04 and 0.06 nats more by 30000 "
        "iterations. Until 3 December 2026 the joint fits stopped at 2000 iterations.",
        f"- Evidenced negatives: a positive-unlabelled label model with propensity c = {link_settings.label_propensity:g} known to the "
        f"fit and assessment rates eps = {', '.join(f'{eps:g}' for eps in link_settings.assessment_rates)}; an assessed pair is observed "
        "as it is; measured in layer 1 only, by the profile gain at matched numbers of chance links. Each arm is fitted with "
        "the propensity that matches how its labels were made: c where the evidenced negatives are used, and "
        "eps + (1 - eps) c where they are treated as unlabelled, since an assessed yes is labelled whatever c ("
        + ", ".join(f"{evidenced_negatives_propensity(False, eps, link_settings.label_propensity):g} at eps {eps:g}"
                    for eps in link_settings.assessment_rates)
        + "). The run at commit 9fa9515 (3 December 2026) fitted the second arm with c.",
        "- 9.160 (17): for an unplanted link the floor from the truth puts the link at the strength the fit gives it, the "
        "truth having none; the mimic is fitted from two starts, keeping the closer, as the weak-links pass did.",
        f"- Check B's node state: {attention_settings.channels} channels at gains {attention_settings.channel_gains} and hop counts "
        f"{attention_settings.channel_hops}, a fixed random expansion E to {attention_settings.state_width} dimensions and a fixed gain per "
        "node type; the value weights start so that v is channel 0's response; the synthetic spread nodes carry their value "
        "on the three channels in the ratio 1 : 0.5 : 0.25.",
        f"- Check B's kinds `state_weighted` (weight exp({STATE_WEIGHT_SCALE:g} x on channel 1)) and `spread` (balanced signs per "
        f"perturbation, reached on {attention_settings.spread_reach_probability:.0%} of perturbations); the flipped convention uses the true "
        "members' flip signs from the first 1200 rows.",
        f"- Check B trains {attention_settings.epochs} epochs (300 on 1 December; the reading found 1200 changed only least_moved). "
        f"The contrast arm's second head starts at scale 0 and a random query of sd {attention_settings.second_head_query_sd:g}.",
        "- The matching across epochs for the carried sign is the previous module with the highest Jaccard index of membership "
        "(not one-to-one), 9.158 proposing a matching and ruling none.",
        "",
    ]


def render(runs: list[dict], arguments: argparse.Namespace, link_settings: LinkRerunSettings, attention_settings: AttentionRerunSettings,
           stamp: str, seconds: float, cuts: list[str], fitted_now: set | None = None) -> str:
    """The page. fitted_now holds the job keys of the fits made in this run; the others came from the results file."""
    fitted_now = fitted_now or set()
    static = [run for run in runs if run.get("layer") == "static"]
    trained = [run for run in runs if run.get("layer") == "trained"]
    attention = [run for run in runs if run.get("check") == "attention"]
    lines = [f"<!-- {stamp} -->", "", "# Planted head checks, rerun (decisions 9.159 and 9.160)", "", stamp, "",
             "Measured on synthetic worlds, not on the project's graph or labels (9.160 (5)): a result here says what an arm "
             "does in these worlds, not what it does on v5. What is planted and what each arm is are in the docstring of "
             "`experiments/run_planted_head_checks_rerun.py`. The run of 1 December 2026 that 9.159 cites stays as it was in "
             "`docs/generated/planted_head_checks.md`. Interpreting these numbers for 9.158, 9.159 or 9.160 is a research "
             "step (CLAUDE.md, \"Models\") and is not done here.", "",
             "## Run", "",
             f"- Check A layer 1: {len(static)} fits (world seeds {sorted({run['seed'] for run in static})}, training sizes "
             f"{sorted({run['num_training'] for run in static})}).",
             f"- Check A layer 2: {len(trained)} fits (world seeds {sorted({run['world_seed'] for run in trained})}, restarts "
             f"{sorted({run['restart'] for run in trained})}, training sizes {sorted({run['num_training'] for run in trained})}, "
             f"churn {sorted({run['churn_rate'] for run in trained})}).",
             f"- Check B: {len(attention)} fits (seeds {sorted({run['seed'] for run in attention})}).",
             f"- {WorldSettings().num_test_perturbations} test perturbations per world.",
             f"- {run_time_text(arguments, seconds, runs, fitted_now)}",
             f"- Check A settings: {json.dumps(asdict(link_settings))}; check B settings: {json.dumps(asdict(attention_settings))}.",
             f"- Command: `PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py {arguments.command_line}`"
             + (f"; the fits were made by `PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py {arguments.fit_command}`"
                if arguments.render_only and arguments.fit_command is not None else "") + ".", "",
             "What the run leaves out, so that no cap is silent:", ""]
    lines += [f"- {cut}" for cut in cuts] + [""]
    lines += READINGS_TEXT + choices_text(link_settings, attention_settings, arguments.price_schedule)
    if static:
        lines += render_static(static, arguments.training_sizes)
    if trained:
        lines += render_trained(trained, arguments.training_sizes, arguments.link_churn_rates, arguments.price_schedule)
    if attention:
        lines += render_attention(attention, arguments.training_sizes, arguments.attention_churn_rates)
    return "\n".join(lines) + "\n"


def run_time_text(arguments: argparse.Namespace, seconds: float | None, runs: list[dict], fitted_now: set) -> str:
    """Where the page's fits came from and what each time covers: how many were fitted in this run and how many were
    taken from the results file (fitted by earlier runs, which it resumes), the wall time and the summed time of
    fitting. A page written by --render-only fits nothing, and gives the wall time of the run that made the saved fits
    only when --wall-seconds states it, the saved fits not recording it. Until 3 December 2026 the page gave one wall
    time and one summed time without saying that the wall time covered only the fits of the resumed run."""
    now = [run for run in runs if job_key(tuple(run["job"])) in fitted_now]
    cached = [run for run in runs if job_key(tuple(run["job"])) not in fitted_now]
    text = (f"Of the {len(runs)} fits on this page, {len(now)} were fitted in this run and {len(cached)} were taken from "
            f"`{arguments.results}`, where earlier runs of this script saved them. ")
    if arguments.render_only:
        wall = (f"The wall time of the run that made the saved fits is not recorded with them ({arguments.workers} workers). "
                if seconds is None else f"{seconds:.0f} s of wall time with {arguments.workers} workers in the run that made the saved fits, as stated to --wall-seconds. ")
    else:
        wall = f"{seconds:.0f} s of wall time with {arguments.workers} workers, covering this run only and so only its {len(now)} fits. "
    return (text + wall + "The time of fitting is each fit's own time in its worker, recorded with the fit and summed: "
            f"{sum(run['seconds'] for run in now):.0f} s for the fits of this run, {sum(run['seconds'] for run in cached):.0f} s for "
            f"those from the results file, {sum(run['seconds'] for run in runs):.0f} s in all.")


def unfinished_text(missing_jobs: list[tuple], total: int, stop_note: str | None) -> str:
    """The fits of the grid that had not finished, counted by layer and training size, and why where stated."""
    counts: dict = {}
    for job in missing_jobs:
        if job[0] == "static":
            key = ("layer 1", job[2])
        elif job[0] == "trained":
            key = ("layer 2", job[6])
        else:
            key = ("check B", job[4])
        counts[key] = counts.get(key, 0) + 1
    parts = "; ".join(f"{layer} at {size} training perturbations, {count}" for (layer, size), count in sorted(counts.items()))
    text = f"{len(missing_jobs)} of the {total} fits of the grid had not finished when this page was written ({parts})."
    return text + (f" {stop_note}" if stop_note else "")


def stated_cuts(arguments: argparse.Namespace) -> list[str]:
    """What the grid leaves out, for the page."""
    return [
        f"Check A layer 2 runs the starts and schedules under the reference price only, at churn {arguments.link_churn_rates}; "
        f"the other price arms only at the half-open start, schedule `{arguments.price_schedule}` and churn 0.",
        "The choice-only arm is run for the gate form only, the gate-times-strength form having a number to price.",
        "Check A layer 2 has no evidenced-negatives arm and no arm with sigmoid links; the evidenced negatives are measured "
        "in layer 1, and the sigmoid links were the 1 December run's.",
        f"Check B runs the contrast and key-bias arms at churn {arguments.attention_churn_rates[:2]} only, the arms with and "
        f"without the flip at {arguments.attention_churn_rates}; it has no one-number pooling arm (the 1 December run's).",
        "9.160 (17)'s floors are computed in layer 1 only (modules and activations at the fit or the truth), at every world "
        "and training size of that layer, and not for the trained head's links.",
        "Module numbers' cost (9.160 (8)) is computed in layer 1 only: in training it is a constant without gradient.",
    ]


def joint_fit_cap_cuts(static_runs: list[dict]) -> list[str]:
    """For the list of caps: how many of layer 1's joint fits reached the iteration cap, and how many layer-1 fits
    were made before that was recorded."""
    recorded = [run["joint_fit_convergence"] for run in static_runs if "joint_fit_convergence" in run]
    every = [record for convergence in recorded for record in convergence.values()]
    cuts = []
    if every:
        cuts.append(f"Layer 1's joint fits: {sum(record['stop'] == 'cap' for record in every)} of {len(every)} reached the cap of "
                    f"{JOINT_FIT_CAP} iterations (five joint fits per world and training size; by fit under layer 1).")
    if len(recorded) < len(static_runs):
        cuts.append(f"{len(static_runs) - len(recorded)} of the {len(static_runs)} layer-1 fits were made before the joint fits "
                    "recorded their convergence (until 3 December 2026 they stopped at 2000 iterations).")
    return cuts


def load_results(path: Path) -> dict:
    results = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                record = json.loads(line)
                results[job_key(tuple(record["job"]))] = record
    return results


def main() -> None:
    from mechanistic_pathway_learning.documentation import provenance_stamp

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--static-seeds", type=int, nargs="+", default=list(range(10)))
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2], help="worlds of layer 2 and of check B")
    parser.add_argument("--restarts", type=int, nargs="+", default=[0, 1], help="layer 2's restarts on each world")
    parser.add_argument("--training-sizes", type=int, nargs="+", default=[300, 1200])
    parser.add_argument("--link-churn-rates", type=float, nargs="+", default=[0.0, 0.2])
    parser.add_argument("--attention-churn-rates", type=float, nargs="+", default=[0.0, 0.2, 0.4])
    parser.add_argument("--price-schedule", default="delay_then_ramp", choices=SCHEDULES)
    parser.add_argument("--link-epochs", type=int, default=LinkRerunSettings.epochs)
    parser.add_argument("--attention-epochs", type=int, default=AttentionRerunSettings.epochs)
    parser.add_argument("--checks", nargs="+", default=["static", "trained", "attention"], choices=["static", "trained", "attention"])
    parser.add_argument("--workers", type=int, default=4, help="fits run in parallel, one thread each")
    parser.add_argument("--results", type=Path, default=Path("data/cache/planted_head_checks_rerun/runs.jsonl"),
                        help="every finished fit is appended here, so a stopped run resumes where it stopped")
    parser.add_argument("--render-only", action="store_true", help="write the page from --results without fitting")
    parser.add_argument("--fit-command", default=None, help="with --render-only: the arguments of the run that made the saved fits")
    parser.add_argument("--wall-seconds", type=float, default=None, help="with --render-only: that run's wall time, which the fits do not record")
    parser.add_argument("--stop-note", default=None, help="a sentence for the page on why fits of the grid are missing")
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/planted_head_checks_rerun.md"))
    parser.add_argument("--json-output", type=Path, default=Path("docs/generated/planted_head_checks_rerun.json"))
    arguments = parser.parse_args()
    shown = list(sys.argv[1:])
    if "--stop-note" in shown[:-1]:  # the note is on the page in full, under Run; the command names it only
        shown[shown.index("--stop-note") + 1] = "<the note at the end of the list below>"
    arguments.command_line = shlex.join(shown)
    link_settings = LinkRerunSettings(epochs=arguments.link_epochs)
    attention_settings = AttentionRerunSettings(epochs=arguments.attention_epochs)
    largest = max(arguments.training_sizes)
    jobs = [job for job in job_grid(arguments) if job[0] in arguments.checks]
    arguments.results.parent.mkdir(parents=True, exist_ok=True)
    done = load_results(arguments.results)
    pending = [job for job in jobs if job_key(job) not in done]
    # the longest fits first, so that the pool's tail is short
    cost = {"static": 3, "attention": 2, "trained": 1}
    pending.sort(key=lambda job: (-cost[job[0]], -job[6] if job[0] == "trained" else -(job[4] if job[0] == "attention" else job[2])))
    started = time.time()
    fitted_now = set()  # the job keys fitted in this run, so that the page can tell them from those of the results file
    if pending and not arguments.render_only:
        print(f"{len(jobs)} jobs, {len(done)} done before, {len(pending)} to run", flush=True)
        with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool, arguments.results.open("a") as sink:
            for finished, result in enumerate(pool.imap_unordered(run_job_star, [(job, largest, link_settings, attention_settings) for job in pending]), start=1):
                sink.write(json.dumps(result) + "\n")
                sink.flush()
                done[job_key(tuple(result["job"]))] = result
                fitted_now.add(job_key(tuple(result["job"])))
                print(f"{finished}/{len(pending)} {result['job']} {result['seconds']:.0f} s, {time.time() - started:.0f} s elapsed", flush=True)
    seconds = time.time() - started
    runs = [done[job_key(job)] for job in jobs if job_key(job) in done]
    if arguments.render_only:
        seconds = arguments.wall_seconds
    stamp = provenance_stamp("experiments/run_planted_head_checks_rerun.py", ["synthetic worlds built by the script (no data file)"])
    cuts = stated_cuts(arguments)
    missing_jobs = [job for job in jobs if job_key(job) not in done]
    if missing_jobs:
        cuts.append(unfinished_text(missing_jobs, len(jobs), arguments.stop_note))
    cuts += joint_fit_cap_cuts([run for run in runs if run.get("layer") == "static"])
    arguments.markdown_output.write_text(render(runs, arguments, link_settings, attention_settings, stamp, seconds, cuts, fitted_now))
    arguments.json_output.write_text(json.dumps({
        "stamp": stamp, "command": arguments.command_line, "seconds": seconds,
        "fits_fitted_in_this_run": sum(job_key(tuple(run["job"])) in fitted_now for run in runs),
        "fits_from_results_file": sum(job_key(tuple(run["job"])) not in fitted_now for run in runs),
        "link_settings": asdict(link_settings), "attention_settings": asdict(attention_settings),
        "world_settings": asdict(WorldSettings()), "cuts": cuts, "runs": runs}) + "\n")


if __name__ == "__main__":
    main()
