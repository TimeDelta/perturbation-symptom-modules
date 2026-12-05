"""Planted checks of the head of re-formed modules: links that can be exactly zero, and the attention readout
(decision 9.158, rulings (16) to (19), 1 December 2026).

Two checks are owed before the head is built. Ruling (16): "A planted check of whether such links train stably while
modules are re-formed each epoch precedes the build", for links that are hard-concrete gates whose value is the link
probability itself. Ruling (19): "The planted test checks (18) rather than comparing it with the menu", for the
attention of (18) over a module's reached members, with the members flipped as in (8) before pooling (17). Nothing
here is measured on the project's graph: the graph, the fields and the modules are synthetic, so a result says what
each arm can recover in principle and not what it recovers on v5. Interpreting the numbers for 9.158 is a research
step and is not done here.

The planted world is the one of experiments/run_planted_module_readout_test.py, imported rather than copied
(build_world, churned_members, gathered_inputs, planted_module_value, trimmed_world): a Watts-Strogatz ring with
signed edges and a node type per node, perturbation fields that are a truncated linear response (exactly zero beyond
R hops, so a node is reached when |h| > 1e-10, 9.158 (3)), modules grown along edges with at least two members of
each of types 0 and 1, and for every module a planted function z of its reached members' scaled responses
x = sign(h) log(1 + |h| / s). The planted activation of a module is sigmoid(4 (z - q75) / sd) where it is reached and
0 where it is not, q75 and sd taken over the perturbations that reach it, as build_world forms it
(planted_activation below repeats those lines; a test checks it reproduces the world's planted probability).

Membership churn, as in the existing test: each module is read with round(rho M) of its members replaced, drawn
afresh at every epoch, by nodes adjacent to it and outside it, at rho = 0, 0.2 and 0.4; the test perturbations are
read with one further draw. Module identity is kept by construction, which assumes the matching across epochs 9.158
proposes works perfectly.

Check A, ruling (16): links that can be exactly zero.
  World: build_world with two modules of each of the eight kinds, K = 16, and S = 12 symptoms. Each module is linked
  to 1 to 3 symptoms drawn at random with link 0.9; every other link is 0; each symptom has a leak of 0.05; labels are
  drawn from the noisy-OR 1 - (1 - leak_s) prod_k (1 - link_ks a_k) of the planted activations a_k. A symptom no
  module links to has labels from its leak alone.
  Readout, fixed so that only the links are under test: each module's own planted function of its kind, evaluated on
  the members it is read with (so at churn 0 it is the planted z exactly), through a learned scale and bias per
  module into a sigmoid. A module reached at no member has the value 0 (9.158 (3)) and so reads sigmoid(bias).
  Link arms:
    sigmoid_links: as built, a logit per link, link = sigmoid(logit), started at the built head's initial_link_logit
      (NoisyOrPathwayModuleHead, -3). A sigmoid link is never zero, so its "open" set is a threshold, 0.5.
    hard_concrete_links: as ruled in (16), one log alpha per link in a HardConcreteNodeGate of shape [K, S] (the
      symptoms standing where the graph's nodes stand in a module's support). In training the stretched and clamped
      sample, drawn once per epoch, is the link probability itself; at test the deterministic value is the gate's
      louizos_test_time_gate, clamp(1.2 sigmoid(log alpha) - 0.1, 0, 1), which is exactly 0 for log alpha below
      -2.40 and exactly 1 above +2.40. Open means a test-time value above 0. (The gate's own evaluation mode returns
      its expected_gate instead, which is exactly 0 only below log alpha of about -6.4; the run records the AUROC
      with that value too, in the JSON.) Started at the log alpha whose expected gate is sigmoid(-3), so both arms
      start at the same expected link.
    hard_concrete_links_from_half_open: the same, started at log alpha 0, where the expected gate is 0.5. This arm is
      a sensitivity measurement of the start, which the rulings of 1 December 2026 left open; it is not one of the arms
      the check was asked for. (Since 2 December 2026 decision 9.159 (8) rules that the links start half open, log alpha
      0, in the head and in the rerun of this check; the runs on 1 December 2026 were made before that ruling.)
  Description length: (11) counts a module's open links, and 9.158 proposes (1/2) log2 P bits per nonzero link for P
  training perturbations. In nats that is (1/2) log2(P) ln 2 = (1/2) ln P per link. The likelihood is the sum over
  the P x S training entries of the Bernoulli negative log likelihood, in nats; the cost is (1/2) ln P times the
  expected number of open links, HardConcreteNodeGate.expected_active_node_count summed over modules (the L0
  expectation, P(gate > 0) = sigmoid(log alpha - (2/3) ln(0.1 / 1.1)) per link). Their sum is divided by P x S, so
  the objective is the mean entry loss the existing test minimises plus the cost on the same scale. Under sigmoid
  links every link counts whatever its value, a constant with no gradient, so that arm minimises the likelihood
  alone.
  Training: full batch, Adam at 0.02 for every parameter, which is the built trainer's --link-learning-rate default
  (experiments/run_main_model.py; its --gate-learning-rate for the support gates, 0.05, is not used here), for 2000
  epochs. The hard-concrete gates are sampled once per epoch for all training perturbations, as HardConcreteNodeGate
  samples once per call. 2000 epochs and not the existing test's 300: a trace on world 0 at churn 0 (1 December 2026,
  while this script was built) showed the hard-concrete arms' open sets still changing at epoch 600 and settled by
  about 2000, the sigmoid arm's settled by 600.
  Seeds: three worlds (seeds 0, 1, 2), each fitted from three restarts (0, 1, 2: the gates' start, the gates' noise
  and the churn draws), so that the open-link sets of restarts on one world can be compared. Only the hard-concrete
  gates start at a random value (HardConcreteNodeGate's initial_log_alpha_noise); the sigmoid arm's links, and every
  arm's scales, biases and leaks, start at fixed values, so the sigmoid arm at churn 0 draws nothing at random and its
  three restarts are the same fit: its restart Jaccard is 1 by construction, not a measured stability.
  Measured per fit: the precision and recall of the open-link set against the planted links; the number of open
  links; the expected open count at the end; the number of links whose test-time value is strictly between 0 and 1;
  the test AUROC per symptom beside the planted probability's AUROC (the ceiling the labels allow); and stability:
  the training objective per epoch as optimised (with the sampled gates), whether it is non-increasing after a
  burn-in, the share of epochs after the burn-in at which it rose, and its variance over the last 20 epochs; the same
  for the likelihood at the test-time links on each epoch's members; and whether all gates closed or all opened.
  Per setting: the Jaccard index of the open-link sets between restarts on the same world, averaged over the pairs
  and the worlds.

Check B, rulings (17) to (19): the attention readout.
  World: build_world as it is (four modules of each of its eight kinds: mean, signed maximum magnitude, median,
  signed standard deviation, power mean p = 3, type_weighted, type_contrast, type_conjunction), plus four modules of a
  ninth kind defined here, least_moved: the signed value of the reached member with the smallest |x|, the AND-like
  reading. Its modules are grown and labelled after build_world's, from a generator of their own, so build_world's
  modules and labels are unchanged.
  Node state: s_n = x_n g_type(n), D = 8, with g_type a fixed positive random vector per node type standing in for the
  encoder's gate by node kind ((response @ channel_expansion) * gate in LinearResponseEncoder), so the state is zero
  where the response is zero.
  Pointwise value (14): v_n = u_type(n) . s_n, one learned u per node type, no bias, started at g / |g|^2 so that
  v = x at the start.
  Flip (17), as in (8): for each module and epoch, from the training rows only, a member's profile is its x over the
  training perturbations; the centroid starts at the member with the largest profile norm, each member is flipped to
  agree in sign with the current centroid and the centroid is recomputed as the mean of the flipped profiles, three
  passes; a member's sign is that of its profile's inner product with the final centroid, 0 counting as +1. The value
  is multiplied by the sign, fixed for the epoch. At test the signs are formed the same way for the test draw's
  members, from the training rows. The planted functions are the existing world's, taken over the members' responses
  as they are, unflipped; the world has inhibitory edges, so a module can hold members whose sign is -1, and where it
  does the flipped arms pool a different combination of the members than the one planted, while attention_unflipped
  pools under the planted functions' convention. The number of members flipped per module is reported.
  Arms, each with a scale and a bias per module into a sigmoid (14), and the noisy-OR to the module's own symptom with
  a learned link (logit started at 0) and leak (started at the base rate), as in the existing test:
    attention_as_ruled (18): a query (q1, q2) per module; key1 = |v_i|, with no parameter; key2 = w_type . s_i / |w_type|,
      one learned w per node type, no bias; a softmax over the module's reached members; the module's value is
      sum_i a_i v_i over the flipped v. The query starts at zero, so the readout starts as the plain mean.
    attention_unflipped: the same without the flip.
    attention_with_type_key_bias: attention_as_ruled plus a learned bias per node type in key2. The node state is
      proportional to the response, so a key2 without bias is a per-type multiple of x and may not be able to favour a
      node type on its own; this arm measures whether that matters for the type kinds. It is a measurement arm only:
      the ruling has no key bias.
    one_number_pooling: q1 only, the pooling on |v| alone, as the special case of (18).
  No arm has a reached offset (withdrawn on 30 November 2026). A module reached at no member reads 0 (9.158 (3)), so
  its activation is sigmoid(bias). The existing test's control without an offset was the one that showed the step
  this world puts at the reach boundary, so the AUROC here includes that gap; the main measure is therefore the
  Spearman correlation on the test perturbations that reach the module's true members, as in the existing test.
  Measured per module: the Spearman correlation between the activation logit and the planted z on the test rows where
  the true module is reached; the AUROC beside the planted ceiling; for the weight share of (17), on the test rows
  where the module as read has a reached member, the mean share of the weight on the most-moved member (the reached
  member with the largest |x|) and the effective number of members 1 / sum_i a_i^2, beside the mean number of
  reached members; and the learned (q1, q2). (17) asks that each member's share be reported per drug; here the
  per-row shares are summarised by those two numbers per module.

What neither check tests: re-forming modules from profiles (churn is random replacement at a set rate); module
identity matching; channels beyond one; the encoder itself, whose field is a fixed function of the sources; the
threshold's value, held at 1e-10; the pruning and the members' description length (the members are given); and, in
check A, the readout, which is fixed to the planted function. Check B gives each module one symptom, as the existing
test does.

Writes docs/generated/planted_head_checks.md and .json. Run from the repository root (the full grid: check A 162
fits, check B 72 fits):
  PYTHONPATH=. python experiments/run_planted_head_checks.py --workers 4
"""
from __future__ import annotations

import argparse
import inspect
import itertools
import json
import math
import multiprocessing
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
from torch import Tensor, nn

from experiments.run_planted_module_readout_test import (
    MODULE_KINDS,
    PlantedWorld,
    WorldSettings,
    build_world,
    churned_members,
    gathered_inputs,
    grow_connected_module,
    planted_module_value,
    trimmed_world,
)
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import (
    HardConcreteNodeGate,
    NoisyOrPathwayModuleHead,
)

LINK_ARMS = ("sigmoid_links", "hard_concrete_links", "hard_concrete_links_from_half_open")
ATTENTION_ARMS = ("attention_as_ruled", "attention_unflipped", "attention_with_type_key_bias", "one_number_pooling")
LEAST_MOVED = "least_moved"
ATTENTION_MODULE_KINDS = MODULE_KINDS + (LEAST_MOVED,)
# the built head's starting link logit, read from its signature so that this stays the head's value
BUILT_INITIAL_LINK_LOGIT = inspect.signature(NoisyOrPathwayModuleHead.__init__).parameters["initial_link_logit"].default
HALF_OPEN_LOG_ALPHA = 0.0  # expected gate 0.5
SMALLEST_NORM = 1e-12
PROBABILITY_FLOOR = 1e-6
# separate random streams for what this script adds to a world, so build_world's own draws are untouched
LINK_STREAM, LEAST_MOVED_STREAM, STATE_GAIN_STREAM = 16_000, 17_000, 18_000


@dataclass(frozen=True)
class LinkCheckSettings:
    modules_per_kind: int = 2  # eight kinds, so K = 16
    num_symptoms: int = 12
    fewest_links_per_module: int = 1
    most_links_per_module: int = 3
    epochs: int = 2000
    learning_rate: float = 0.02
    burn_in_epochs: int = 500
    final_window_epochs: int = 20
    sigmoid_open_threshold: float = 0.5
    curve_every: int = 20  # the JSON keeps every twentieth epoch of each curve


@dataclass(frozen=True)
class AttentionCheckSettings:
    state_width: int = 8
    smallest_state_gain: float = 0.5
    largest_state_gain: float = 1.5
    flip_passes: int = 3
    epochs: int = 300
    learning_rate: float = 0.02


# ---------------------------------------------------------------------------------------------------------------------
# What this script adds to the planted world
# ---------------------------------------------------------------------------------------------------------------------

def planted_activation(planted_value: Tensor, module_reached: Tensor, settings: WorldSettings) -> Tensor:
    """[P, K]: sigmoid(steepness (z - q) / sd) where the module is reached and 0 where not, q the planted quantile and sd
    the spread of z over the perturbations that reach it. These are build_world's own lines; a test checks that they
    reproduce its planted probability."""
    activation = torch.zeros_like(planted_value)
    for k in range(planted_value.shape[1]):
        reached_values = planted_value[module_reached[:, k], k]
        threshold = torch.quantile(reached_values, settings.planted_activation_quantile)
        spread = reached_values.std().clamp_min(1e-6)
        activation[:, k] = torch.sigmoid(settings.planted_activation_steepness * (planted_value[:, k] - threshold) / spread)
    return activation * module_reached


def least_moved_value(values: Tensor, mask: Tensor) -> Tensor:
    """The signed value of the reached member with the smallest |x|; 0 where no member is reached. values, mask [..., M]."""
    magnitude = torch.where(mask, values.abs(), torch.full_like(values, math.inf))
    smallest = magnitude.argmin(dim=-1, keepdim=True)
    return values.gather(-1, smallest).squeeze(-1) * mask.any(dim=-1).to(values.dtype)


def module_value_of_kind(kind: str, values: Tensor, mask: Tensor, member_type: Tensor) -> Tensor:
    """The planted function of a module's kind: build_world's eight, and least_moved."""
    if kind == LEAST_MOVED:
        return least_moved_value(values, mask)
    return planted_module_value(kind, values, mask, member_type)


def with_least_moved_modules(world: PlantedWorld, settings: WorldSettings, seed: int) -> PlantedWorld:
    """The world with settings.modules_per_kind modules of kind least_moved appended, grown, valued and labelled as
    build_world grows, values and labels its own, from a generator of their own."""
    generator = np.random.default_rng([seed, LEAST_MOVED_STREAM])
    new_members = np.stack([grow_connected_module(world.signed_adjacency, world.node_type, settings.members_per_module, generator)
                            for _ in range(settings.modules_per_kind)])
    is_edge = world.signed_adjacency != 0
    new_boundary = [np.setdiff1d(np.flatnonzero(is_edge[members].any(axis=0)), members) for members in new_members]
    member_index = torch.from_numpy(new_members)
    values, reached = world.scaled_response[:, member_index], world.reached[:, member_index]  # [P, k, M]
    planted_value = least_moved_value(values, reached)
    module_reached = reached.any(dim=-1)
    activation = planted_activation(planted_value, module_reached, settings)
    probability = 1.0 - (1.0 - settings.planted_leak) * (1.0 - settings.planted_link * activation)
    labels = torch.from_numpy(generator.random(probability.shape) < probability.numpy()).float()
    return PlantedWorld(world.signed_adjacency, world.node_type, np.concatenate([world.module_members, new_members]),
                        world.module_kind + [LEAST_MOVED] * len(new_members), world.module_boundary + new_boundary,
                        world.scaled_response, world.reached, torch.cat([world.planted_value, planted_value], dim=1),
                        torch.cat([world.planted_module_reached, module_reached], dim=1),
                        torch.cat([world.planted_probability, probability], dim=1), torch.cat([world.labels, labels], dim=1))


@dataclass
class SymptomWorld:
    """Check A's symptoms over a planted world: the planted links and the labels they give."""
    planted_links: np.ndarray  # [K, S] bool
    symptom_probability: Tensor  # [P, S]
    symptom_labels: Tensor  # [P, S]


def planted_symptoms(world: PlantedWorld, world_settings: WorldSettings, link_settings: LinkCheckSettings, seed: int) -> SymptomWorld:
    generator = np.random.default_rng([seed, LINK_STREAM])
    num_modules, num_symptoms = len(world.module_kind), link_settings.num_symptoms
    planted_links = np.zeros((num_modules, num_symptoms), dtype=bool)
    for k in range(num_modules):
        count = int(generator.integers(link_settings.fewest_links_per_module, link_settings.most_links_per_module + 1))
        planted_links[k, generator.choice(num_symptoms, size=count, replace=False)] = True
    activation = planted_activation(world.planted_value, world.planted_module_reached, world_settings)  # [P, K]
    link = torch.from_numpy(planted_links).float() * world_settings.planted_link
    log_complement = math.log1p(-world_settings.planted_leak) + torch.log1p(-link[None] * activation[:, :, None]).sum(dim=1)
    probability = -torch.expm1(log_complement)
    labels = torch.from_numpy(generator.random(probability.shape) < probability.numpy()).float()
    return SymptomWorld(planted_links, probability, labels)


def trimmed_rows(total: int, num_training: int, num_test: int) -> Tensor:
    """The rows trimmed_world keeps: the first num_training and the last num_test."""
    return torch.cat([torch.arange(num_training), torch.arange(total - num_test, total)])


# ---------------------------------------------------------------------------------------------------------------------
# Check A: links that can be exactly zero
# ---------------------------------------------------------------------------------------------------------------------

def log_alpha_with_expected_gate(target: float, temperature: float = 2.0 / 3.0) -> float:
    """The log alpha at which HardConcreteNodeGate's expected gate equals target, by bisection (it rises with log alpha)."""
    gate = HardConcreteNodeGate(1, 1, temperature=temperature, initial_log_alpha_noise=0.0)
    low, high = -12.0, 12.0
    for _ in range(60):
        middle = 0.5 * (low + high)
        with torch.no_grad():
            gate.log_alpha.fill_(middle)
            expected = gate.expected_gate().item()
        low, high = (middle, high) if expected < target else (low, middle)
    return 0.5 * (low + high)


class LinkCheckHead(nn.Module):
    """A fixed module value per perturbation through a learned scale and bias per module, and the noisy-OR over every
    module and symptom with the arm's links and a learned leak per symptom."""

    def __init__(self, link_arm: str, num_modules: int, num_symptoms: int) -> None:
        super().__init__()
        if link_arm not in LINK_ARMS:
            raise ValueError(f"link_arm must be one of {LINK_ARMS}, not {link_arm!r}")
        self.link_arm = link_arm
        self.activation_scale = nn.Parameter(torch.ones(num_modules))
        self.activation_bias = nn.Parameter(torch.zeros(num_modules))
        self.leak_logit = nn.Parameter(torch.zeros(num_symptoms))
        if link_arm == "sigmoid_links":
            self.link_logit = nn.Parameter(torch.full((num_modules, num_symptoms), float(BUILT_INITIAL_LINK_LOGIT)))
            self.link_gate = None
        else:
            if link_arm == "hard_concrete_links":
                initial_log_alpha = log_alpha_with_expected_gate(1.0 / (1.0 + math.exp(-BUILT_INITIAL_LINK_LOGIT)))
            else:
                initial_log_alpha = HALF_OPEN_LOG_ALPHA
            self.link_logit = None
            self.link_gate = HardConcreteNodeGate(num_modules, num_symptoms, initial_log_alpha=initial_log_alpha)

    def training_links(self) -> Tensor:
        """[K, S]: sigmoid(logit), or one hard-concrete sample per link (the gate samples in training mode)."""
        if self.link_gate is None:
            return torch.sigmoid(self.link_logit)
        return self.link_gate()

    def test_time_links(self) -> Tensor:
        """[K, S]: sigmoid(logit), or the deterministic hard-concrete value, exactly 0 or 1 outside the fractional zone."""
        if self.link_gate is None:
            return torch.sigmoid(self.link_logit)
        return self.link_gate.louizos_test_time_gate()

    def expected_open_links(self) -> Tensor | None:
        """The L0 expectation summed over modules, or None for sigmoid links (every one of which counts)."""
        return None if self.link_gate is None else self.link_gate.expected_active_node_count().sum()

    def symptom_probability(self, module_value: Tensor, links: Tensor) -> Tensor:
        """module_value [P, K], links [K, S]; returns [P, S]."""
        activation = torch.sigmoid(self.activation_scale * module_value + self.activation_bias)
        term = (links[None] * activation[:, :, None]).clamp(max=1.0 - PROBABILITY_FLOOR)
        log_complement = nn.functional.logsigmoid(-self.leak_logit) + torch.log1p(-term).sum(dim=1)
        return -torch.expm1(log_complement)


def planted_function_values(world: PlantedWorld, rows: slice, members: np.ndarray) -> Tensor:
    """[P, K]: each module's planted function of its kind on the members it is read with."""
    values, reached, member_type, _ = gathered_inputs(world, rows, members)
    return torch.stack([module_value_of_kind(kind, values[:, k], reached[:, k], member_type[k])
                        for k, kind in enumerate(world.module_kind)], dim=1)


def entry_loss(probability: Tensor, labels: Tensor) -> Tensor:
    return nn.functional.binary_cross_entropy(probability.clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR), labels, reduction="sum")


def curve_stability(curve: list[float], burn_in: int, window: int) -> dict:
    """Whether the curve never rose after the burn-in (by more than 1e-9), the share of epochs after it at which it rose,
    the largest rise, and the variance over the last window epochs."""
    steps = np.diff(np.asarray(curve[burn_in:]))
    if steps.size == 0:
        return {"non_increasing_after_burn_in": None, "share_of_epochs_rising_after_burn_in": None,
                "largest_rise_after_burn_in": None, "variance_over_final_window": float(np.var(curve[-window:]))}
    rises = steps > 1e-9
    return {"non_increasing_after_burn_in": bool(not rises.any()), "share_of_epochs_rising_after_burn_in": float(rises.mean()),
            "largest_rise_after_burn_in": float(max(steps.max(), 0.0)),
            "variance_over_final_window": float(np.var(curve[-window:]))}


def open_link_set(links: Tensor, link_arm: str, settings: LinkCheckSettings) -> np.ndarray:
    """[K, S] bool: a hard-concrete link is open when its test-time value is above 0; a sigmoid link, which is never 0,
    when it is above the threshold."""
    if link_arm == "sigmoid_links":
        return (links > settings.sigmoid_open_threshold).numpy()
    return (links > 0).numpy()


def fit_link_check(world: PlantedWorld, symptoms: SymptomWorld, link_arm: str, churn_rate: float, num_training: int,
                   world_seed: int, restart: int, settings: LinkCheckSettings) -> dict:
    torch.manual_seed(1000 * world_seed + restart)
    generator = np.random.default_rng([world_seed, restart, 1_000_003])
    num_modules, num_symptoms = symptoms.planted_links.shape
    head = LinkCheckHead(link_arm, num_modules, num_symptoms)
    training_rows = slice(0, num_training)
    training_labels = symptoms.symptom_labels[training_rows]
    with torch.no_grad():  # the leak starts at each symptom's training base rate, as the head's leak does
        base_rate = training_labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
        head.leak_logit.copy_(torch.log(base_rate) - torch.log1p(-base_rate))
    optimiser = torch.optim.Adam(head.parameters(), lr=settings.learning_rate)
    entries = num_training * num_symptoms
    price_per_open_link = 0.5 * math.log(num_training)  # (1/2) log2 P bits, in nats
    objective_curve, likelihood_curve = [], []
    head.train()
    for _ in range(settings.epochs):
        members = churned_members(world, churn_rate, generator)
        module_value = planted_function_values(world, training_rows, members)
        likelihood = entry_loss(head.symptom_probability(module_value, head.training_links()), training_labels)
        expected_open = head.expected_open_links()
        objective = (likelihood + (0.0 if expected_open is None else price_per_open_link * expected_open)) / entries
        optimiser.zero_grad()
        objective.backward()
        optimiser.step()
        objective_curve.append(objective.item())
        with torch.no_grad():  # the likelihood at the test-time links on the same members
            likelihood_curve.append(entry_loss(head.symptom_probability(module_value, head.test_time_links()), training_labels).item() / entries)

    head.eval()
    test_rows = slice(num_training, None)
    with torch.no_grad():
        members = churned_members(world, churn_rate, generator)
        module_value = planted_function_values(world, test_rows, members)
        links = head.test_time_links()
        probability = head.symptom_probability(module_value, links)
        expected_gate_probability = None if head.link_gate is None else head.symptom_probability(module_value, head.link_gate.expected_gate())
        expected_open = head.expected_open_links()
    open_links = open_link_set(links, link_arm, settings)
    planted = symptoms.planted_links
    true_open = int((open_links & planted).sum())
    test_labels = symptoms.symptom_labels[test_rows]
    per_symptom = []
    for s in range(num_symptoms):
        labels = test_labels[:, s].numpy()
        two_classes = 0 < labels.sum() < len(labels)
        per_symptom.append({
            "symptom": s, "planted_links": int(planted[:, s].sum()),
            "auroc": float(roc_auc_score(labels, probability[:, s].numpy())) if two_classes else None,
            "auroc_at_expected_gate": float(roc_auc_score(labels, expected_gate_probability[:, s].numpy())) if two_classes and expected_gate_probability is not None else None,
            "planted_auroc": float(roc_auc_score(labels, symptoms.symptom_probability[test_rows, s].numpy())) if two_classes else None,
        })
    burn_in, window = settings.burn_in_epochs, settings.final_window_epochs
    return {
        "check": "links", "link_arm": link_arm, "churn_rate": churn_rate, "num_training": num_training,
        "world_seed": world_seed, "restart": restart,
        "planted_link_count": int(planted.sum()), "open_link_count": int(open_links.sum()),
        "open_links": [[int(k), int(s)] for k, s in zip(*np.nonzero(open_links))],
        "precision": true_open / int(open_links.sum()) if open_links.any() else None,
        "recall": true_open / int(planted.sum()),
        "expected_open_links_at_end": None if expected_open is None else float(expected_open),
        "description_length_of_links_bits": 0.5 * math.log2(num_training) * (float(expected_open) if expected_open is not None else num_modules * num_symptoms),
        "fractional_test_time_links": int(((links > 0) & (links < 1)).sum()),
        "all_closed": bool(not open_links.any()), "all_open": bool(open_links.all()),
        "symptoms": per_symptom,
        "objective_stability": curve_stability(objective_curve, burn_in, window),
        "test_time_likelihood_stability": curve_stability(likelihood_curve, burn_in, window),
        "final_objective": objective_curve[-1],
        "objective_curve": objective_curve[::settings.curve_every],
        "test_time_likelihood_curve": likelihood_curve[::settings.curve_every],
    }


# ---------------------------------------------------------------------------------------------------------------------
# Check B: the attention readout
# ---------------------------------------------------------------------------------------------------------------------

def member_signs_against_centroid(profiles: Tensor, passes: int) -> Tensor:
    """profiles [K, M, P] (each member's x over the training perturbations); returns [K, M] signs in {-1, +1}.

    9.158 (8): the centroid starts at the member with the largest profile norm; each pass flips every member to agree
    in sign with the current centroid and recomputes the centroid as the mean of the flipped profiles; a member's sign
    is that of its inner product with the final centroid, 0 counting as +1."""
    first = profiles.norm(dim=-1).argmax(dim=-1)  # [K]
    centroid = profiles[torch.arange(profiles.shape[0]), first]  # [K, P]
    for _ in range(passes):
        sign = torch.where((profiles * centroid[:, None]).sum(dim=-1) >= 0, 1.0, -1.0)
        centroid = (sign[..., None] * profiles).mean(dim=1)
    return torch.where((profiles * centroid[:, None]).sum(dim=-1) >= 0, 1.0, -1.0)


def member_signs(world: PlantedWorld, training_rows: slice, members: np.ndarray, passes: int) -> Tensor:
    profiles = world.scaled_response[training_rows][:, torch.from_numpy(members)].permute(1, 2, 0)  # [K, M, P]
    return member_signs_against_centroid(profiles, passes)


def masked_softmax(score: Tensor, mask: Tensor) -> Tensor:
    """Softmax over the members where mask holds; all zeros where it holds nowhere (an unreached module)."""
    any_reached = mask.any(dim=-1, keepdim=True)
    score = torch.where(mask, score, torch.full_like(score, -math.inf))
    score = torch.where(any_reached, score, torch.zeros_like(score))
    return torch.softmax(score, dim=-1) * mask.to(score.dtype)


class AttentionReadout(nn.Module):
    """9.158 (14), (17) and (18): a pointwise value per member, flipped against the module's centroid, pooled by an
    attention whose first key is |v| and second a learned normalised reading of the node state, then a scale and a bias
    per module into a sigmoid and the noisy-OR to the module's own symptom."""

    def __init__(self, arm: str, num_modules: int, state_gain: Tensor) -> None:
        """state_gain [T, D], the fixed positive vector per node type that stands in for the encoder's gate."""
        super().__init__()
        if arm not in ATTENTION_ARMS:
            raise ValueError(f"arm must be one of {ATTENTION_ARMS}, not {arm!r}")
        num_node_types, state_width = state_gain.shape
        self.arm = arm
        self.flips = arm != "attention_unflipped"
        self.uses_second_key = arm != "one_number_pooling"
        self.register_buffer("state_gain", state_gain)
        # one weight vector per node type and no bias (14); started so that v = x
        self.value_weight = nn.Parameter(state_gain / (state_gain ** 2).sum(dim=-1, keepdim=True))
        self.query = nn.Parameter(torch.zeros(num_modules, 2 if self.uses_second_key else 1))  # zero: the plain mean
        self.key_weight = nn.Parameter(torch.randn(num_node_types, state_width) / math.sqrt(state_width)) if self.uses_second_key else None
        self.key_bias = nn.Parameter(torch.zeros(num_node_types)) if arm == "attention_with_type_key_bias" else None
        self.readout_scale = nn.Parameter(torch.ones(num_modules))
        self.readout_bias = nn.Parameter(torch.zeros(num_modules))
        self.link_logit = nn.Parameter(torch.zeros(num_modules))
        self.leak_logit = nn.Parameter(torch.zeros(num_modules))

    def node_state(self, values: Tensor, member_type: Tensor) -> Tensor:
        """values [P, K, M], member_type [K, M]; returns s = x g_type, [P, K, M, D], zero where x is zero."""
        return values[..., None] * self.state_gain[member_type][None]

    def member_value(self, state: Tensor, member_type: Tensor) -> Tensor:
        """v = u_type . s, no bias; [P, K, M]."""
        return (state * self.value_weight[member_type][None]).sum(dim=-1)

    def second_key(self, state: Tensor, member_type: Tensor) -> Tensor:
        """w_type . s / |w_type|, plus a bias per node type in the measurement arm that has one; [P, K, M]."""
        key_weight = self.key_weight[member_type]  # [K, M, D]
        key = (state * key_weight[None]).sum(dim=-1) / key_weight.norm(dim=-1).clamp_min(SMALLEST_NORM)[None]
        if self.key_bias is not None:
            key = key + self.key_bias[member_type][None]
        return key

    def attention_and_values(self, values: Tensor, reached: Tensor, member_type: Tensor, signs: Tensor) -> tuple[Tensor, Tensor]:
        """The attention weights over the reached members and the (flipped) member values, both [P, K, M]."""
        state = self.node_state(values, member_type)
        value = self.member_value(state, member_type)
        score = self.query[:, 0][None, :, None] * value.abs()
        if self.uses_second_key:
            score = score + self.query[:, 1][None, :, None] * self.second_key(state, member_type)
        if self.flips:
            value = value * signs[None]
        return masked_softmax(score, reached), value

    def pooled_logit(self, weight: Tensor, value: Tensor) -> Tensor:
        """scale * sum_i a_i v_i + bias per module; the sum is 0 for an unreached module, whose weights are all 0."""
        return self.readout_scale * (weight * value).sum(dim=-1) + self.readout_bias

    def activation_logit(self, values: Tensor, reached: Tensor, member_type: Tensor, signs: Tensor) -> Tensor:
        return self.pooled_logit(*self.attention_and_values(values, reached, member_type, signs))

    def symptom_probability(self, activation_logit: Tensor) -> Tensor:
        link, leak = torch.sigmoid(self.link_logit), torch.sigmoid(self.leak_logit)
        return 1.0 - (1.0 - leak) * (1.0 - link * torch.sigmoid(activation_logit))


def fixed_state_gain(seed: int, num_node_types: int, settings: AttentionCheckSettings) -> Tensor:
    generator = np.random.default_rng([seed, STATE_GAIN_STREAM])
    gain = generator.uniform(settings.smallest_state_gain, settings.largest_state_gain, size=(num_node_types, settings.state_width))
    return torch.from_numpy(gain).float()


def fit_attention_check(world: PlantedWorld, arm: str, churn_rate: float, num_training: int, seed: int,
                        settings: AttentionCheckSettings) -> dict:
    torch.manual_seed(seed)
    generator = np.random.default_rng(seed + 1_000_003)
    num_node_types = int(world.node_type.max()) + 1
    model = AttentionReadout(arm, len(world.module_kind), fixed_state_gain(seed, num_node_types, settings))
    training_rows = slice(0, num_training)
    training_labels = world.labels[training_rows]
    with torch.no_grad():
        base_rate = training_labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
        model.leak_logit.copy_(torch.log(base_rate) - torch.log1p(-base_rate))
    optimiser = torch.optim.Adam(model.parameters(), lr=settings.learning_rate)
    for _ in range(settings.epochs):
        members = churned_members(world, churn_rate, generator)
        values, reached, member_type, _ = gathered_inputs(world, training_rows, members)
        signs = member_signs(world, training_rows, members, settings.flip_passes)
        probability = model.symptom_probability(model.activation_logit(values, reached, member_type, signs))
        loss = nn.functional.binary_cross_entropy(probability.clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR), training_labels)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()

    test_rows = slice(num_training, None)
    with torch.no_grad():
        members = churned_members(world, churn_rate, generator)
        values, reached, member_type, _ = gathered_inputs(world, test_rows, members)
        signs = member_signs(world, training_rows, members, settings.flip_passes)
        weight, value = model.attention_and_values(values, reached, member_type, signs)
        logit = model.pooled_logit(weight, value)
        probability = model.symptom_probability(logit)
        most_moved = torch.where(reached, values.abs(), torch.full_like(values, -1.0)).argmax(dim=-1, keepdim=True)
        share_on_most_moved = weight.gather(-1, most_moved).squeeze(-1)  # [P, K]
        effective_members = 1.0 / (weight ** 2).sum(dim=-1).clamp_min(SMALLEST_NORM)
        reached_count = reached.sum(dim=-1).float()
        read_module_reached = reached.any(dim=-1)
        per_type_value_scale = (model.value_weight * model.state_gain).sum(dim=-1)
        per_type_key_scale = None if model.key_weight is None else (model.key_weight * model.state_gain).sum(dim=-1) / model.key_weight.norm(dim=-1)
    per_module = []
    for k, kind in enumerate(world.module_kind):
        true_reached = world.planted_module_reached[test_rows, k].numpy()
        read_reached = read_module_reached[:, k].numpy()
        labels = world.labels[test_rows, k].numpy()
        recovery = spearmanr(logit[true_reached, k].numpy(), world.planted_value[test_rows][true_reached, k].numpy()).statistic
        two_classes = 0 < labels.sum() < len(labels)
        per_module.append({
            "module": k, "kind": kind,
            "test_perturbations_reaching_it": int(true_reached.sum()),
            "spearman_with_planted_value": None if np.isnan(recovery) else float(recovery),
            "auroc": float(roc_auc_score(labels, probability[:, k].numpy())) if two_classes else None,
            "planted_auroc": float(roc_auc_score(labels, world.planted_probability[test_rows, k].numpy())) if two_classes else None,
            "share_on_most_moved_member": float(share_on_most_moved[read_reached, k].mean()) if read_reached.any() else None,
            "effective_members": float(effective_members[read_reached, k].mean()) if read_reached.any() else None,
            "reached_members": float(reached_count[read_reached, k].mean()) if read_reached.any() else None,
            "flipped_members": int((signs[k] < 0).sum()),  # at the test draw, whether or not the arm flips
            "query": [round(float(q), 4) for q in model.query.detach()[k]],
        })
    return {"check": "attention", "arm": arm, "churn_rate": churn_rate, "num_training": num_training, "seed": seed,
            "final_training_loss": loss.item(),
            "per_type_value_scale": [round(float(c), 4) for c in per_type_value_scale],
            "per_type_key_scale": None if per_type_key_scale is None else [round(float(c), 4) for c in per_type_key_scale],
            "per_type_key_bias": None if model.key_bias is None else [round(float(b), 4) for b in model.key_bias.detach()],
            "modules": per_module}


# ---------------------------------------------------------------------------------------------------------------------
# Workers
# ---------------------------------------------------------------------------------------------------------------------

def link_check_world(seed: int, largest_training_size: int, num_training: int, world_settings: WorldSettings,
                     link_settings: LinkCheckSettings) -> tuple[PlantedWorld, SymptomWorld]:
    """The world and its symptoms built for the largest training size, trimmed to num_training training rows and the
    common test rows, as run_one_fit of the existing test does."""
    total = largest_training_size + world_settings.num_test_perturbations
    world = build_world(world_settings, total, seed)
    symptoms = planted_symptoms(world, world_settings, link_settings, seed)
    rows = trimmed_rows(total, num_training, world_settings.num_test_perturbations)
    return (trimmed_world(world, num_training, world_settings.num_test_perturbations),
            SymptomWorld(symptoms.planted_links, symptoms.symptom_probability[rows], symptoms.symptom_labels[rows]))


def attention_check_world(seed: int, largest_training_size: int, num_training: int, world_settings: WorldSettings) -> PlantedWorld:
    world = build_world(world_settings, largest_training_size + world_settings.num_test_perturbations, seed)
    world = with_least_moved_modules(world, world_settings, seed)
    return trimmed_world(world, num_training, world_settings.num_test_perturbations)


def run_one_job(job: tuple) -> dict:
    """One fit in a worker process, the world rebuilt from its seed (deterministic, well under a second)."""
    torch.set_num_threads(1)
    if job[0] == "links":
        _, link_arm, churn, num_training, world_seed, restart, world_settings, link_settings, largest = job
        world, symptoms = link_check_world(world_seed, largest, num_training, world_settings, link_settings)
        return fit_link_check(world, symptoms, link_arm, churn, num_training, world_seed, restart, link_settings)
    _, arm, churn, num_training, seed, world_settings, attention_settings, largest = job
    world = attention_check_world(seed, largest, num_training, world_settings)
    return fit_attention_check(world, arm, churn, num_training, seed, attention_settings)


# ---------------------------------------------------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------------------------------------------------

def mean_and_spread(values: list) -> tuple[float, float]:
    values = [value for value in values if value is not None]
    return (float(np.mean(values)), float(np.std(values))) if values else (float("nan"), float("nan"))


def formatted(mean_and_sd: tuple[float, float], digits: int) -> str:
    mean, spread = mean_and_sd
    return "n/a" if math.isnan(mean) else f"{mean:.{digits}f} ({spread:.{digits}f})"


def jaccard(first: set, second: set) -> float:
    return 1.0 if not first and not second else len(first & second) / len(first | second)


def restart_jaccard(runs: list[dict]) -> tuple[float, float]:
    """Mean over worlds of the mean pairwise Jaccard index between restarts' open-link sets; and its spread over worlds."""
    per_world = []
    for world_seed in sorted({run["world_seed"] for run in runs}):
        sets = [set(map(tuple, run["open_links"])) for run in runs if run["world_seed"] == world_seed]
        pairs = [jaccard(a, b) for a, b in itertools.combinations(sets, 2)]
        if pairs:
            per_world.append(float(np.mean(pairs)))
    return mean_and_spread(per_world)


def render_link_check(runs: list[dict], training_sizes: list[int], churn_rates: list[float], link_arms: list[str],
                      settings: LinkCheckSettings) -> list[str]:
    lines = ["## Check A: links that can be exactly zero (9.158 (16))", "",
             f"{settings.modules_per_kind * len(MODULE_KINDS)} modules (two of each of the eight kinds) and {settings.num_symptoms} "
             f"symptoms; each module linked to {settings.fewest_links_per_module} to {settings.most_links_per_module} symptoms at "
             f"0.9. Each cell is over {len({run['world_seed'] for run in runs})} worlds times {len({run['restart'] for run in runs})} "
             "restarts, mean (sd over fits) unless stated. "
             f"Open: a hard-concrete link's test-time value above 0; a sigmoid link above {settings.sigmoid_open_threshold:g}, "
             "a threshold, since a sigmoid link is never 0. Restart Jaccard: the Jaccard index of the open-link sets "
             "between restarts on the same world, mean over pairs and worlds (sd over worlds), 1 when both sets are empty. "
             "Precision is n/a for a fit with no open link. AUROC: mean over the "
             "symptoms that have a planted link, beside the planted probability's AUROC (the ceiling). Expected open: the "
             "L0 expectation at the end. Fractional: links whose test-time value is strictly between 0 and 1. Stability "
             f"is read after a burn-in of {settings.burn_in_epochs} of {settings.epochs} epochs: the number of fits whose "
             "curve never rose, the share of epochs at which it rose, and the variance over the last "
             f"{settings.final_window_epochs} epochs; the objective is the one optimised (sampled gates and the "
             "description-length cost for hard-concrete links), the likelihood is at the test-time links on each "
             "epoch's members.", ""]
    for num_training in training_sizes:
        lines += [f"### {num_training} training perturbations (price per open link {0.5 * math.log2(num_training):.2f} bits)", "",
                  "| link arm | churn | planted links | open links | precision | recall | restart Jaccard | AUROC | planted AUROC "
                  "| expected open | fractional | all closed / all open (fits) |",
                  "|---" * 12 + "|"]
        stability_lines = ["| link arm | churn | objective never rose (fits) | objective: share of epochs rising | objective: variance, "
                           "last epochs | likelihood never rose (fits) | likelihood: share of epochs rising | likelihood: variance, last epochs |",
                           "|---" * 8 + "|"]
        for link_arm in link_arms:
            for churn in churn_rates:
                cell = [run for run in runs if run["link_arm"] == link_arm and run["churn_rate"] == churn and run["num_training"] == num_training]
                if not cell:
                    continue
                planted = mean_and_spread([run["planted_link_count"] for run in cell])
                opened = mean_and_spread([run["open_link_count"] for run in cell])
                precision = mean_and_spread([run["precision"] for run in cell])
                recall = mean_and_spread([run["recall"] for run in cell])
                overlap = restart_jaccard(cell)
                auroc = mean_and_spread([float(np.mean([s["auroc"] for s in run["symptoms"] if s["planted_links"] and s["auroc"] is not None])) for run in cell])
                ceiling = mean_and_spread([float(np.mean([s["planted_auroc"] for s in run["symptoms"] if s["planted_links"] and s["planted_auroc"] is not None])) for run in cell])
                expected = mean_and_spread([run["expected_open_links_at_end"] for run in cell])
                fractional = mean_and_spread([run["fractional_test_time_links"] for run in cell])
                closed, opened_all = sum(run["all_closed"] for run in cell), sum(run["all_open"] for run in cell)
                lines.append(f"| {link_arm} | {churn:g} | {planted[0]:.1f} | {formatted(opened, 1)} | {formatted(precision, 2)} "
                             f"| {formatted(recall, 2)} | {formatted(overlap, 2)} | {formatted(auroc, 3)} "
                             f"| {ceiling[0]:.3f} | {formatted(expected, 1)} | {fractional[0]:.1f} | {closed} / {opened_all} of {len(cell)} |")
                cells = []
                for curve in ("objective_stability", "test_time_likelihood_stability"):
                    stability = [run[curve] for run in cell]
                    never_rose = [record["non_increasing_after_burn_in"] for record in stability if record["non_increasing_after_burn_in"] is not None]
                    cells += [f"{sum(never_rose)} of {len(never_rose)}",
                              f"{mean_and_spread([record['share_of_epochs_rising_after_burn_in'] for record in stability])[0]:.2f}",
                              f"{mean_and_spread([record['variance_over_final_window'] for record in stability])[0]:.2e}"]
                stability_lines.append(f"| {link_arm} | {churn:g} | " + " | ".join(cells) + " |")
        lines += ["", "Stability of the training curves (counts over the fits; shares and variances are means over them).", ""]
        lines += stability_lines + [""]
    return lines


def summarise_attention(runs: list[dict], measure: str) -> dict:
    """{(num_training, kind, arm, churn): (mean over seeds of the kind's module mean, sd over seeds)}."""
    by_cell: dict = {}
    for run in runs:
        for kind in ATTENTION_MODULE_KINDS:
            values = [module[measure] for module in run["modules"] if module["kind"] == kind and module[measure] is not None]
            if values:
                by_cell.setdefault((run["num_training"], kind, run["arm"], run["churn_rate"]), []).append(float(np.mean(values)))
    return {cell: (float(np.mean(values)), float(np.std(values))) for cell, values in by_cell.items()}


def render_attention_check(runs: list[dict], training_sizes: list[int], churn_rates: list[float], arms: list[str]) -> list[str]:
    lines = ["## Check B: the attention readout (9.158 (17) to (19))", "",
             f"Nine module kinds, {WorldSettings().modules_per_kind} modules of each, one symptom per module. Each cell: the mean "
             f"over the kind's modules, then mean (sd) over seeds {sorted({run['seed'] for run in runs})}. No arm has a reached offset, so the AUROC includes the step "
             "at the reach boundary; the Spearman correlation is read on the test perturbations that reach the "
             "module's true members.", ""]
    flipped = [module["flipped_members"] for run in runs if run["churn_rate"] == churn_rates[0] for module in run["modules"]]
    if flipped:
        lines += [f"Members whose sign the flip makes -1, at churn {churn_rates[0]:g}, per module (of "
                  f"{WorldSettings().members_per_module}): mean {np.mean(flipped):.1f}, "
                  f"range {min(flipped)} to {max(flipped)}; modules with none: {np.mean(np.asarray(flipped) == 0):.0%}. The "
                  "planted functions are taken over the unflipped responses.", ""]
    spearman = summarise_attention(runs, "spearman_with_planted_value")
    auroc = summarise_attention(runs, "auroc")
    planted_auroc = summarise_attention(runs, "planted_auroc")
    share = summarise_attention(runs, "share_on_most_moved_member")
    effective = summarise_attention(runs, "effective_members")
    reached_count = summarise_attention(runs, "reached_members")
    columns = [(arm, churn) for arm in arms for churn in churn_rates]
    for num_training in training_sizes:
        lines += [f"### {num_training} training perturbations", "",
                  "Spearman correlation between the activation logit and the planted value, on the test perturbations "
                  "that reach the module.", "",
                  "| module kind | " + " | ".join(f"{arm}, churn {churn:g}" for arm, churn in columns) + " |",
                  "|---" * (1 + len(columns)) + "|"]
        for kind in ATTENTION_MODULE_KINDS:
            cells = [spearman.get((num_training, kind, arm, churn), (float("nan"), float("nan"))) for arm, churn in columns]
            lines.append(f"| {kind} | " + " | ".join(f"{mean:.2f} ({spread:.2f})" for mean, spread in cells) + " |")
        lines += ["", "AUROC of the symptom probability against the test labels, beside the planted probability's AUROC.", "",
                  "| module kind | planted | " + " | ".join(f"{arm}, churn {churn:g}" for arm, churn in columns) + " |",
                  "|---" * (2 + len(columns)) + "|"]
        for kind in ATTENTION_MODULE_KINDS:
            ceiling = planted_auroc.get((num_training, kind, arms[0], churn_rates[0]), (float("nan"), 0.0))[0]
            cells = [auroc.get((num_training, kind, arm, churn), (float("nan"), float("nan"))) for arm, churn in columns]
            lines.append(f"| {kind} | {ceiling:.3f} | " + " | ".join(f"{mean:.3f} ({spread:.3f})" for mean, spread in cells) + " |")
        lines += ["", "Weight share (17), on the test perturbations where the module as read has a reached member: the "
                  "mean share of the weight on the most-moved member / the effective number of members 1 / sum a^2 / the "
                  "mean number of reached members.", "",
                  "| module kind | " + " | ".join(f"{arm}, churn {churn:g}" for arm, churn in columns) + " |",
                  "|---" * (1 + len(columns)) + "|"]
        for kind in ATTENTION_MODULE_KINDS:
            cells = []
            for arm, churn in columns:
                key = (num_training, kind, arm, churn)
                cells.append(f"{share.get(key, (float('nan'),))[0]:.2f} / {effective.get(key, (float('nan'),))[0]:.1f} / "
                             f"{reached_count.get(key, (float('nan'),))[0]:.1f}")
            lines.append(f"| {kind} | " + " | ".join(cells) + " |")
        lines += ["", "The learned query (q1, q2), mean over the kind's modules and seeds; one_number_pooling has q1 only. The "
                  "query's scale trades against the scale of the values, which is why (17) reports the weight share.", "",
                  "| module kind | " + " | ".join(f"{arm}, churn {churn:g}" for arm, churn in columns) + " |",
                  "|---" * (1 + len(columns)) + "|"]
        for kind in ATTENTION_MODULE_KINDS:
            cells = []
            for arm, churn in columns:
                queries = [module["query"] for run in runs if run["num_training"] == num_training and run["arm"] == arm
                           and run["churn_rate"] == churn for module in run["modules"] if module["kind"] == kind]
                if not queries:
                    cells.append("n/a")
                    continue
                mean_query = np.mean(np.asarray(queries), axis=0)
                cells.append(", ".join(f"{q:.2f}" for q in mean_query))
            lines.append(f"| {kind} | " + " | ".join(cells) + " |")
        lines.append("")
    return lines


def render(link_runs: list[dict], attention_runs: list[dict], arguments: argparse.Namespace, world_settings: WorldSettings,
           link_settings: LinkCheckSettings, attention_settings: AttentionCheckSettings, stamp: str, seconds: float,
           initial_log_alpha: float) -> str:
    lines = [f"<!-- {stamp} -->", "", "# Planted checks of the head of re-formed modules (decision 9.158 (16) to (19))", "",
             stamp, "",
             "Measured on a synthetic graph, not on the project's graph: a result here says what each arm can recover in "
             "principle, not what it does on v5. What is planted, what each arm is and what the checks do not cover are "
             "in the docstring of `experiments/run_planted_head_checks.py`. Interpreting these numbers for decision 9.158 "
             "is a research step (CLAUDE.md, \"Models\") and is not done here.", "",
             "## Settings", "",
             f"- World: {json.dumps(world_settings.__dict__)} (check A with modules_per_kind {link_settings.modules_per_kind})",
             f"- Check A: {json.dumps(link_settings.__dict__)}; sigmoid links start at logit {BUILT_INITIAL_LINK_LOGIT:g}; "
             f"hard_concrete_links start at log alpha {initial_log_alpha:.3f} (expected gate sigmoid({BUILT_INITIAL_LINK_LOGIT:g})); "
             f"hard_concrete_links_from_half_open at log alpha {HALF_OPEN_LOG_ALPHA:g}.",
             f"- Check B: {json.dumps(attention_settings.__dict__)}",
             f"- World seeds {arguments.seeds}; check A restarts {arguments.restarts}; training perturbations {arguments.training_sizes}; "
             f"churn rates {arguments.churn_rates}; {world_settings.num_test_perturbations} test perturbations per world; "
             f"{len(link_runs)} fits of check A and {len(attention_runs)} of check B in {seconds:.0f} s with {arguments.workers} workers.",
             f"- Command: `PYTHONPATH=. python experiments/run_planted_head_checks.py {arguments.command_line}`", ""]
    if link_runs:
        lines += render_link_check(link_runs, arguments.training_sizes, arguments.churn_rates, arguments.link_arms, link_settings)
    if attention_runs:
        lines += render_attention_check(attention_runs, arguments.training_sizes, arguments.churn_rates, arguments.attention_arms)
    return "\n".join(lines) + "\n"


def main() -> None:
    import sys

    from mechanistic_pathway_learning.documentation import provenance_stamp

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--checks", nargs="+", default=["links", "attention"], choices=["links", "attention"])
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2], help="world seeds; check B also fits from them")
    parser.add_argument("--restarts", type=int, nargs="+", default=[0, 1, 2], help="check A's restarts on each world")
    parser.add_argument("--training-sizes", type=int, nargs="+", default=[300, 1200])
    parser.add_argument("--churn-rates", type=float, nargs="+", default=[0.0, 0.2, 0.4])
    parser.add_argument("--link-arms", nargs="+", default=list(LINK_ARMS), choices=LINK_ARMS)
    parser.add_argument("--attention-arms", nargs="+", default=list(ATTENTION_ARMS), choices=ATTENTION_ARMS)
    parser.add_argument("--link-epochs", type=int, default=LinkCheckSettings.epochs)
    parser.add_argument("--attention-epochs", type=int, default=AttentionCheckSettings.epochs)
    parser.add_argument("--workers", type=int, default=4, help="fits run in parallel, one torch thread each")
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/planted_head_checks.md"))
    parser.add_argument("--json-output", type=Path, default=Path("docs/generated/planted_head_checks.json"))
    arguments = parser.parse_args()
    arguments.command_line = " ".join(sys.argv[1:])
    world_settings = WorldSettings()
    link_world_settings = WorldSettings(modules_per_kind=LinkCheckSettings.modules_per_kind)
    link_settings = LinkCheckSettings(epochs=arguments.link_epochs)
    attention_settings = AttentionCheckSettings(epochs=arguments.attention_epochs)
    largest = max(arguments.training_sizes)
    jobs = []
    if "attention" in arguments.checks:  # the longer fits first, so the pool's tail is short
        jobs += [("attention", arm, churn, num_training, seed, world_settings, attention_settings, largest)
                 for seed in arguments.seeds for num_training in arguments.training_sizes
                 for arm in arguments.attention_arms for churn in arguments.churn_rates]
    if "links" in arguments.checks:
        jobs += [("links", link_arm, churn, num_training, seed, restart, link_world_settings, link_settings, largest)
                 for seed in arguments.seeds for restart in arguments.restarts for num_training in arguments.training_sizes
                 for link_arm in arguments.link_arms for churn in arguments.churn_rates]
    started = time.time()
    link_runs, attention_runs = [], []
    with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool:
        for run in pool.imap_unordered(run_one_job, jobs):
            (link_runs if run["check"] == "links" else attention_runs).append(run)
            summary = {key: run.get(key) for key in ("check", "link_arm", "arm", "churn_rate", "num_training", "seed", "world_seed", "restart")}
            print(json.dumps({key: value for key, value in summary.items() if value is not None}), f"{time.time() - started:.0f} s", flush=True)
    seconds = time.time() - started
    link_runs.sort(key=lambda run: (LINK_ARMS.index(run["link_arm"]), run["churn_rate"], run["num_training"], run["world_seed"], run["restart"]))
    attention_runs.sort(key=lambda run: (ATTENTION_ARMS.index(run["arm"]), run["churn_rate"], run["num_training"], run["seed"]))
    initial_log_alpha = log_alpha_with_expected_gate(1.0 / (1.0 + math.exp(-BUILT_INITIAL_LINK_LOGIT)))
    stamp = provenance_stamp("experiments/run_planted_head_checks.py", ["a synthetic graph built by the script (no data file)"])
    arguments.markdown_output.write_text(render(link_runs, attention_runs, arguments, world_settings, link_settings, attention_settings,
                                                stamp, seconds, initial_log_alpha))
    arguments.json_output.write_text(json.dumps({
        "stamp": stamp, "command": arguments.command_line, "seconds": seconds,
        "world_settings": world_settings.__dict__, "link_check_world_settings": link_world_settings.__dict__,
        "link_check_settings": link_settings.__dict__, "attention_check_settings": attention_settings.__dict__,
        "hard_concrete_initial_log_alpha": initial_log_alpha, "sigmoid_initial_link_logit": BUILT_INITIAL_LINK_LOGIT,
        "link_runs": link_runs, "attention_runs": attention_runs}, indent=1) + "\n")


if __name__ == "__main__":
    main()
