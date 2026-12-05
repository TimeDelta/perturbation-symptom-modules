"""Planted test of the readout of re-formed modules under membership churn (decision 9.158).

The owner, 30 November 2026: "yes, please build and run the planted test", on the session's proposal to settle by
measurement whether the reduce of 9.158 (2), a learned sparse mixture of five statistics over a module's reached
members, limits what a module can mean, and whether member weights or a convolution among members recover module
functions the menu cannot. Nothing here is measured on the project's graph: the graph, the fields and the modules are
synthetic, so a result says what each readout can recover in principle and not what it recovers on v5.
On 1 December 2026 decision 9.158 (19) replaced the menu by the attention of (18), one query of two numbers per
module over its reached members; this script does not implement that attention, its results on the menu stand as
history, and the planted check of (18) is owed.

What is planted (one world per seed):
  - a Watts-Strogatz ring with rewired shortcuts and signed edges, and a node type drawn at random for every node;
  - perturbations whose field is the truncated linear response h = sum over t = 0..R of (g A)^t u, from a few signed
    sources u, so a node more than R hops from every source has a response of exactly zero and is not reached;
  - modules grown from a seed along edges, so each is connected, each holding at least two members of type 0 and
    two of type 1;
  - for every module a planted function z of its reached members' scaled responses x = sign(h) log(1 + |h| / s)
    (the encoder's signed_log at a fixed scale s), which drives one symptom through a noisy-OR with a leak; labels are
    drawn from that probability.
  Eight kinds of module, the same number of each:
    the five statistics of the menu (mean, signed maximum magnitude, median, signed standard deviation, and the power
      mean at p = 3), where the menu holds the true function;
    type_weighted, the mean over the reached members of type 0 only ("this member counts more");
    type_contrast, the mean over type 0 minus the mean over type 1 ("A up while B down");
    type_conjunction, the smaller of the largest magnitude over type 0 and the largest over type 1 ("A and B both
      reached").

Readouts compared, each fitted to every module of a world from the same labels:
  menu_without_reached_offset: the five statistics of MIXTURE_STATISTICS over the reached members, mixed by weights
    per module formed by entmax annealed to sparsemax and warm-started near the mean, as CrossRelationAggregator forms
    them; a learned power mean exponent per module. This is 9.158 as ruled: a module reached at no member has the
    value 0, which the readout's weight and bias then map like any other value;
  menu: the same, with a learned offset per module added to the logit when any member is reached (below);
  menu_and_member_weights: menu, plus the same five statistics weighted by a non-negative weight per member from one
    small network shared by all modules (input: the member's node type, x and |x|), plus a signed weighted mean whose
    signed weight comes from the node type alone (so a contrast between types can be formed);
  menu_member_weights_and_convolution: the third readout after two layers of graph convolution among the reached
    members along the graph's edges inside the module, shared by all modules, whose output is added to x (it starts
    at zero, so the readout starts as the third).
  Each module's pooled value then goes through a readout weight and bias and a sigmoid, and the noisy-OR of
  NoisyOrPathwayModuleHead with one link per module to its own symptom and a leak per symptom.

The reached offset. The first run (30 November 2026, at commit 0c18cff) had no offset in any readout and showed why
one is needed for a fair comparison: under the value-0 rule an unreached module reads sigmoid(bias), which for a
signed statistic sits in the middle of the reached range, so an unreached module ranks above a reached one whose
members respond negatively, although it is the most "off" of all in the planted world. On the perturbations that
reach a module the menu's AUROC equalled the planted ceiling; the whole gap was the unreached perturbations. The
convolution's output bias shifts every reached member's value and so gave that readout alone a way to tell reached
from unreached. The offset gives every readout but the control that capacity. The Fable reading of 30 November 2026
(docs/records/2026-11/planted_module_readouts_reading_2026-11-30.md) traced the control's gap to a step this planted
world itself puts at the reach boundary, and the session withdrew the offset from 9.158's proposals the same day, an
offset keyed to the threshold being the less physiological form; it stays here as a device of the test only.

Membership churn. A readout sees each module's members with a fraction rho of them replaced, drawn afresh at every
epoch, by nodes adjacent to the module that are not in it; the test perturbations are read with one further draw at
the same rate. Module identity is kept by construction: module k stays module k, which assumes the matching across
epochs that 9.158 proposes works perfectly.

What is measured, per module: on the test perturbations that reach it, the Spearman correlation between the
readout's activation logit and the planted z (1 means the planted function is recovered up to a monotone map); on
every test perturbation, reached or not, the AUROC of the readout's symptom probability against the test labels beside
the AUROC of the planted probability (the ceiling the labels allow); and, for the menu modules under the `menu`
readout (the second of READOUTS since the control without the reached offset was put first), whether the statistic
with the largest mixture weight is the planted one.

What it does not test: re-forming modules from profiles (9.158's growth rule, ruled on 30 November 2026 after this
test was built, is not implemented here, so churn is simulated as random replacement at a set rate); module identity
matching; more than one symptom per module; channels beyond one; the encoder itself, whose field here is a fixed
function of the sources; and the threshold's value, held at 9.158's provisional 1e-10.

Writes docs/generated/planted_module_readouts.md and .json. Run from the repository root:
  PYTHONPATH=. python experiments/run_planted_module_readout_test.py
"""
from __future__ import annotations

import argparse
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

from mechanistic_pathway_learning.models.linear_response_encoder import (
    MIXTURE_STATISTICS,
    CrossRelationAggregator,
    entmax,
    entmax_exponent_for_epoch,
)

REACHED_THRESHOLD = 1e-10  # decision 9.158 (3): reached when |h| exceeds it, 1e-10 until measured
PLANTED_POWER_MEAN_EXPONENT = 3.0
MODULE_KINDS = MIXTURE_STATISTICS + ("type_weighted", "type_contrast", "type_conjunction")
READOUTS = ("menu_without_reached_offset", "menu", "menu_and_member_weights", "menu_member_weights_and_convolution")
READOUTS_WITH_MEMBER_WEIGHTS = ("menu_and_member_weights", "menu_member_weights_and_convolution")
WEIGHTED_STATISTICS = tuple(f"weighted_{statistic}" for statistic in MIXTURE_STATISTICS) + ("signed_weighted_mean",)
FIRST_TYPE, SECOND_TYPE = 0, 1  # the two node types the type_* modules read
SMALLEST_DENOMINATOR = 1e-30


@dataclass(frozen=True)
class WorldSettings:
    num_nodes: int = 600
    neighbours_per_side: int = 3
    rewiring_probability: float = 0.05
    inhibitory_edge_fraction: float = 0.3
    propagation_gain: float = 0.8
    propagation_hops: int = 5
    response_scale: float = 0.01
    num_node_types: int = 4
    modules_per_kind: int = 4
    members_per_module: int = 12
    sources_per_perturbation: int = 3
    num_test_perturbations: int = 1000
    planted_link: float = 0.9
    planted_leak: float = 0.05
    planted_activation_quantile: float = 0.75
    planted_activation_steepness: float = 4.0


@dataclass(frozen=True)
class TrainingSettings:
    epochs: int = 300
    learning_rate: float = 0.02
    entmax_starting_exponent: float = 1.5
    entmax_anneal_epochs: int = 150
    initial_mean_weight: float = 0.6
    member_weight_hidden: int = 16
    convolution_hidden: int = 8
    convolution_layers: int = 2


# ---------------------------------------------------------------------------------------------------------------------
# Statistics over a module's reached members. values, mask and weights are [..., M]; every statistic is zero where no
# member is reached (decision 9.158 (3): "module not reached has value 0").
# The five unweighted ones follow CrossRelationAggregator.forward statistic for statistic, over members instead of
# relations; tests/test_planted_module_readouts.py checks that they agree with it.
# ---------------------------------------------------------------------------------------------------------------------

def masked_statistic(values: Tensor, mask: Tensor, statistic: str, power_exponent: Tensor | float = 1.0) -> Tensor:
    weight = mask.to(values.dtype)
    count = weight.sum(dim=-1)
    is_reached = (count > 0).to(values.dtype)
    masked = values * weight
    mean = masked.sum(dim=-1) / count.clamp_min(1.0)
    if statistic == "mean":
        result = mean
    elif statistic == "signed_maximum_magnitude":
        largest = masked.abs().argmax(dim=-1, keepdim=True)
        result = masked.gather(-1, largest).squeeze(-1)
    elif statistic == "median":
        padding = masked.abs().amax(dim=-1, keepdim=True) + 1.0  # sorts above every reached value
        ordered, _ = torch.where(mask, masked, padding.expand_as(masked)).sort(dim=-1)
        half_way = ((count - 1).clamp_min(0.0) / 2)[..., None]
        lower = ordered.gather(-1, half_way.floor().long())
        upper = ordered.gather(-1, half_way.ceil().long())
        result = (0.5 * (lower + upper)).squeeze(-1)
    elif statistic == "power_mean":
        magnitude = masked.abs().clamp_min(SMALLEST_DENOMINATOR) ** (power_exponent - 1.0) * weight
        result = (masked * magnitude).sum(dim=-1) / magnitude.sum(dim=-1).clamp_min(SMALLEST_DENOMINATOR)
    elif statistic == "signed_standard_deviation":
        dispersion = (((values - mean[..., None]) ** 2) * weight).sum(dim=-1) / count.clamp_min(1.0)
        result = torch.sign(mean) * dispersion.clamp_min(0.0).sqrt()
    else:
        raise ValueError(f"unknown statistic {statistic!r}")
    return result * is_reached


def weighted_statistic(values: Tensor, mask: Tensor, member_weight: Tensor, statistic: str,
                       power_exponent: Tensor | float = 1.0) -> Tensor:
    """The same statistics with a non-negative weight per member. Equal weights give the unweighted ones except the
    median: at an even count of reached members the weighted median takes the lower of the two middle values, where
    the unweighted one averages them (tests/test_planted_module_readouts.py pins both)."""
    weight = member_weight * mask.to(values.dtype)
    total = weight.sum(dim=-1)
    is_reached = (mask.sum(dim=-1) > 0).to(values.dtype)
    masked = values * mask.to(values.dtype)
    mean = (weight * masked).sum(dim=-1) / total.clamp_min(SMALLEST_DENOMINATOR)
    if statistic == "mean":
        result = mean
    elif statistic == "signed_maximum_magnitude":
        largest = (weight * masked.abs()).argmax(dim=-1, keepdim=True)
        result = masked.gather(-1, largest).squeeze(-1)
    elif statistic == "median":
        padding = masked.abs().amax(dim=-1, keepdim=True) + 1.0
        ordered, order = torch.where(mask, masked, padding.expand_as(masked)).sort(dim=-1)
        cumulative = weight.gather(-1, order).cumsum(dim=-1)
        first_past_half = (cumulative < 0.5 * cumulative[..., -1:]).sum(dim=-1, keepdim=True).clamp_max(values.shape[-1] - 1)
        result = ordered.gather(-1, first_past_half).squeeze(-1)
    elif statistic == "power_mean":
        magnitude = masked.abs().clamp_min(SMALLEST_DENOMINATOR) ** (power_exponent - 1.0) * weight
        result = (masked * magnitude).sum(dim=-1) / magnitude.sum(dim=-1).clamp_min(SMALLEST_DENOMINATOR)
    elif statistic == "signed_standard_deviation":
        dispersion = (weight * (values - mean[..., None]) ** 2).sum(dim=-1) / total.clamp_min(SMALLEST_DENOMINATOR)
        result = torch.sign(mean) * dispersion.clamp_min(0.0).sqrt()
    else:
        raise ValueError(f"unknown statistic {statistic!r}")
    return result * is_reached


def signed_weighted_mean(values: Tensor, mask: Tensor, signed_member_weight: Tensor) -> Tensor:
    """sum b_i x_i / sum |b_i| over reached members, b_i in (-1, 1): a contrast between members when the signs differ."""
    weight = mask.to(values.dtype)
    numerator = (signed_member_weight * values * weight).sum(dim=-1)
    return numerator / (signed_member_weight.abs() * weight).sum(dim=-1).clamp_min(1e-3)


# ---------------------------------------------------------------------------------------------------------------------
# The planted world
# ---------------------------------------------------------------------------------------------------------------------

@dataclass
class PlantedWorld:
    signed_adjacency: np.ndarray  # [N, N]
    node_type: np.ndarray  # [N]
    module_members: np.ndarray  # [K, M], the true members
    module_kind: list[str]  # [K]
    module_boundary: list[np.ndarray]  # nodes adjacent to each true module and not in it
    scaled_response: Tensor  # x [P, N], float32
    reached: Tensor  # [P, N] bool, |h| > REACHED_THRESHOLD, decided on the float64 field
    planted_value: Tensor  # z [P, K]
    planted_module_reached: Tensor  # [P, K] bool
    planted_probability: Tensor  # [P, K]
    labels: Tensor  # [P, K] float


def ring_with_shortcuts(settings: WorldSettings, generator: np.random.Generator) -> np.ndarray:
    num_nodes = settings.num_nodes
    adjacency = np.zeros((num_nodes, num_nodes))
    for node in range(num_nodes):
        for offset in range(1, settings.neighbours_per_side + 1):
            target = (node + offset) % num_nodes
            if generator.random() < settings.rewiring_probability:
                target = int(generator.integers(num_nodes))
                while target == node or adjacency[node, target] != 0:
                    target = int(generator.integers(num_nodes))
            sign = -1.0 if generator.random() < settings.inhibitory_edge_fraction else 1.0
            adjacency[node, target] = adjacency[target, node] = sign
    return adjacency


def grow_connected_module(adjacency: np.ndarray, node_type: np.ndarray, size: int, generator: np.random.Generator) -> np.ndarray:
    """A connected node set grown from a random seed by adding a random neighbour of the set, until it has size members
    and at least two of each type the type_* modules read; redrawn from a new seed otherwise."""
    for _ in range(10_000):
        members = [int(generator.integers(len(node_type)))]
        while len(members) < size:
            frontier = np.setdiff1d(np.flatnonzero(adjacency[members].any(axis=0)), members)
            if frontier.size == 0:
                break
            members.append(int(generator.choice(frontier)))
        types = node_type[members]
        if len(members) == size and (types == FIRST_TYPE).sum() >= 2 and (types == SECOND_TYPE).sum() >= 2:
            return np.array(members)
    raise RuntimeError("could not grow a module with two members of each read type")


def truncated_linear_response(adjacency: np.ndarray, sources: np.ndarray, settings: WorldSettings) -> np.ndarray:
    """h = sum over t = 0..R of (g A)^t u with A normalised symmetrically by degree; exactly zero beyond R hops."""
    degree = (adjacency != 0).sum(axis=1).clip(min=1)
    normalised = settings.propagation_gain * adjacency / np.sqrt(np.outer(degree, degree))
    term = sources.copy()
    field = sources.copy()
    for _ in range(settings.propagation_hops):
        term = term @ normalised  # normalised is symmetric
        field += term
    return field


def planted_module_value(kind: str, values: Tensor, mask: Tensor, member_type: Tensor) -> Tensor:
    if kind in MIXTURE_STATISTICS:
        return masked_statistic(values, mask, kind, PLANTED_POWER_MEAN_EXPONENT)
    first, second = mask & (member_type == FIRST_TYPE), mask & (member_type == SECOND_TYPE)
    if kind == "type_weighted":
        return masked_statistic(values, first, "mean")
    if kind == "type_contrast":
        return masked_statistic(values, first, "mean") - masked_statistic(values, second, "mean")
    if kind == "type_conjunction":
        largest_first = masked_statistic(values.abs(), first, "signed_maximum_magnitude")
        largest_second = masked_statistic(values.abs(), second, "signed_maximum_magnitude")
        return torch.minimum(largest_first, largest_second)
    raise ValueError(f"unknown module kind {kind!r}")


def build_world(settings: WorldSettings, num_perturbations: int, seed: int) -> PlantedWorld:
    generator = np.random.default_rng(seed)
    adjacency = ring_with_shortcuts(settings, generator)
    node_type = generator.integers(settings.num_node_types, size=settings.num_nodes)
    module_kind = [kind for kind in MODULE_KINDS for _ in range(settings.modules_per_kind)]
    module_members = np.stack([grow_connected_module(adjacency, node_type, settings.members_per_module, generator)
                               for _ in module_kind])
    is_edge = adjacency != 0
    module_boundary = [np.setdiff1d(np.flatnonzero(is_edge[members].any(axis=0)), members) for members in module_members]

    sources = np.zeros((num_perturbations, settings.num_nodes))
    for row in range(num_perturbations):
        chosen = generator.choice(settings.num_nodes, size=settings.sources_per_perturbation, replace=False)
        sources[row, chosen] = generator.choice([-1.0, 1.0], size=chosen.size) * generator.lognormal(0.0, 0.5, size=chosen.size)
    field = truncated_linear_response(adjacency, sources, settings)
    reached = torch.from_numpy(np.abs(field) > REACHED_THRESHOLD)
    scaled_response = torch.from_numpy(np.sign(field) * np.log1p(np.abs(field) / settings.response_scale)).float()

    member_index = torch.from_numpy(module_members)
    member_type = torch.from_numpy(node_type)[member_index]  # [K, M]
    member_values, member_reached = scaled_response[:, member_index], reached[:, member_index]  # [P, K, M]
    planted_value = torch.stack([planted_module_value(kind, member_values[:, k], member_reached[:, k], member_type[k])
                                 for k, kind in enumerate(module_kind)], dim=1)
    planted_module_reached = member_reached.any(dim=-1)
    activation = torch.zeros_like(planted_value)
    for k in range(len(module_kind)):
        reached_values = planted_value[planted_module_reached[:, k], k]
        threshold = torch.quantile(reached_values, settings.planted_activation_quantile)
        spread = reached_values.std().clamp_min(1e-6)
        activation[:, k] = torch.sigmoid(settings.planted_activation_steepness * (planted_value[:, k] - threshold) / spread)
    activation = activation * planted_module_reached
    probability = 1.0 - (1.0 - settings.planted_leak) * (1.0 - settings.planted_link * activation)
    labels = torch.from_numpy(generator.random(probability.shape) < probability.numpy()).float()
    return PlantedWorld(adjacency, node_type, module_members, module_kind, module_boundary, scaled_response, reached,
                        planted_value, planted_module_reached, probability, labels)


def churned_members(world: PlantedWorld, churn_rate: float, generator: np.random.Generator) -> np.ndarray:
    """Each module with round(churn_rate * M) members replaced by nodes adjacent to it and outside it."""
    churned = world.module_members.copy()
    for k, members in enumerate(world.module_members):
        num_swapped = min(int(round(churn_rate * len(members))), len(world.module_boundary[k]))
        if num_swapped == 0:
            continue
        leaving = generator.choice(len(members), size=num_swapped, replace=False)
        churned[k, leaving] = generator.choice(world.module_boundary[k], size=num_swapped, replace=False)
    return churned


# ---------------------------------------------------------------------------------------------------------------------
# The readouts
# ---------------------------------------------------------------------------------------------------------------------

class ModuleReadout(nn.Module):
    def __init__(self, readout: str, num_modules: int, num_node_types: int, settings: TrainingSettings) -> None:
        super().__init__()
        if readout not in READOUTS:
            raise ValueError(f"readout must be one of {READOUTS}, not {readout!r}")
        self.readout = readout
        self.num_node_types = num_node_types
        self.uses_member_weights = readout in READOUTS_WITH_MEMBER_WEIGHTS
        self.statistics = MIXTURE_STATISTICS + (WEIGHTED_STATISTICS if self.uses_member_weights else ())
        gap = CrossRelationAggregator.warm_start_gap(settings.initial_mean_weight, len(self.statistics), "entmax",
                                                     entmax_exponent=settings.entmax_starting_exponent)
        initial_logit = torch.zeros(num_modules, len(self.statistics))
        initial_logit[:, self.statistics.index("mean")] = gap
        self.mixture_logit = nn.Parameter(initial_logit)
        self.entmax_exponent = settings.entmax_starting_exponent
        self.log_power_mean_exponent = nn.Parameter(torch.zeros(num_modules))
        self.readout_weight = nn.Parameter(torch.ones(num_modules))
        self.readout_bias = nn.Parameter(torch.zeros(num_modules))
        # added to the logit when any member is reached; see "The reached offset" in the module docstring
        self.reached_offset = None if readout == "menu_without_reached_offset" else nn.Parameter(torch.zeros(num_modules))
        self.link_logit = nn.Parameter(torch.zeros(num_modules))
        self.leak_logit = nn.Parameter(torch.zeros(num_modules))
        convolution_width = settings.convolution_hidden if readout == "menu_member_weights_and_convolution" else 0
        if self.uses_member_weights:
            self.member_weight_network = nn.Sequential(nn.Linear(num_node_types + 2 + convolution_width, settings.member_weight_hidden),
                                                       nn.Tanh(), nn.Linear(settings.member_weight_hidden, 1))
            with torch.no_grad():  # starts every member at weight 1
                self.member_weight_network[-1].weight.mul_(0.01)
                self.member_weight_network[-1].bias.fill_(math.log(math.e - 1.0))
            # small and nonzero: at exactly zero the signed weighted mean is 0 / floor and its gradient is degenerate,
            # which is how the first run of 30 November 2026 started it
            self.signed_type_weight_logit = nn.Parameter(0.5 * torch.randn(num_node_types))
        if convolution_width:
            input_width = num_node_types + 2
            self.self_maps = nn.ModuleList([nn.Linear(input_width if layer == 0 else convolution_width, convolution_width)
                                            for layer in range(settings.convolution_layers)])
            self.neighbour_maps = nn.ModuleList([nn.Linear(input_width if layer == 0 else convolution_width, convolution_width, bias=False)
                                                 for layer in range(settings.convolution_layers)])
            self.convolution_output = nn.Linear(convolution_width, 1)
            with torch.no_grad():  # starts at zero, so this readout starts as menu_and_member_weights
                self.convolution_output.weight.zero_()
                self.convolution_output.bias.zero_()

    def mixture_weight(self) -> Tensor:
        return entmax(self.mixture_logit, self.entmax_exponent, dim=1)  # [K, S]

    def type_features(self, values: Tensor, member_type: Tensor) -> Tensor:
        """[P, K, M, T + 2]: the member's node type one-hot, x and |x|."""
        type_one_hot = nn.functional.one_hot(member_type, self.num_node_types).float()[None].expand(values.shape[0], -1, -1, -1)
        return torch.cat([type_one_hot, values[..., None], values.abs()[..., None]], dim=-1)

    def convolved(self, values: Tensor, reached: Tensor, member_type: Tensor, member_adjacency: Tensor) -> tuple[Tensor, Tensor]:
        """Graph convolution among the reached members along the graph's edges inside the module, shared by all
        modules; returns x plus its learned correction (zero at the start) and the last hidden layer."""
        neighbour_weight = member_adjacency[None] * reached.to(values.dtype)[:, :, None, :]  # messages from reached members only
        neighbour_count = neighbour_weight.sum(dim=-1, keepdim=True).clamp_min(1.0)
        hidden = self.type_features(values, member_type)
        for self_map, neighbour_map in zip(self.self_maps, self.neighbour_maps):
            neighbour_mean = torch.einsum("pkij,pkjf->pkif", neighbour_weight, hidden) / neighbour_count
            hidden = torch.tanh(self_map(hidden) + neighbour_map(neighbour_mean))
        return values + self.convolution_output(hidden).squeeze(-1), hidden

    def pooled(self, values: Tensor, reached: Tensor, member_type: Tensor, member_adjacency: Tensor) -> Tensor:
        """values, reached [P, K, M]; member_type [K, M]; member_adjacency [K, M, M]; returns [P, K]."""
        power_exponent = torch.exp(self.log_power_mean_exponent)[None, :, None]
        hidden = None
        if self.readout == "menu_member_weights_and_convolution":
            values, hidden = self.convolved(values, reached, member_type, member_adjacency)
        computed = [masked_statistic(values, reached, statistic, power_exponent) for statistic in MIXTURE_STATISTICS]
        if self.uses_member_weights:
            weight_input = self.type_features(values, member_type)
            if hidden is not None:
                weight_input = torch.cat([weight_input, hidden], dim=-1)
            member_weight = nn.functional.softplus(self.member_weight_network(weight_input)).squeeze(-1)
            computed += [weighted_statistic(values, reached, member_weight, statistic, power_exponent) for statistic in MIXTURE_STATISTICS]
            signed_weight = torch.tanh(self.signed_type_weight_logit)[member_type][None]
            computed.append(signed_weighted_mean(values, reached, signed_weight))
        stacked = torch.stack(computed, dim=-1)  # [P, K, S]
        return (stacked * self.mixture_weight()[None]).sum(dim=-1)

    def activation_logit(self, values: Tensor, reached: Tensor, member_type: Tensor, member_adjacency: Tensor) -> Tensor:
        logit = self.readout_weight * self.pooled(values, reached, member_type, member_adjacency) + self.readout_bias
        if self.reached_offset is not None:
            logit = logit + self.reached_offset * reached.any(dim=-1).to(logit.dtype)
        return logit

    def symptom_probability(self, activation_logit: Tensor) -> Tensor:
        link, leak = torch.sigmoid(self.link_logit), torch.sigmoid(self.leak_logit)
        return 1.0 - (1.0 - leak) * (1.0 - link * torch.sigmoid(activation_logit))


def gathered_inputs(world: PlantedWorld, rows: slice, members: np.ndarray) -> tuple[Tensor, Tensor, Tensor, Tensor]:
    member_index = torch.from_numpy(members)
    adjacency = torch.from_numpy(world.signed_adjacency != 0)
    member_adjacency = adjacency[member_index[:, :, None], member_index[:, None, :]].float()  # [K, M, M]
    return (world.scaled_response[rows][:, member_index], world.reached[rows][:, member_index],
            torch.from_numpy(world.node_type)[member_index], member_adjacency)


def fit_and_score(world: PlantedWorld, readout: str, churn_rate: float, num_training: int, seed: int,
                  settings: TrainingSettings) -> dict:
    torch.manual_seed(seed)
    generator = np.random.default_rng(seed + 1_000_003)
    model = ModuleReadout(readout, len(world.module_kind), int(world.node_type.max()) + 1, settings)
    training_rows = slice(0, num_training)
    training_labels = world.labels[training_rows]
    with torch.no_grad():  # the leak starts at each symptom's training base rate, as the head's leak does
        base_rate = training_labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
        model.leak_logit.copy_(torch.log(base_rate) - torch.log1p(-base_rate))
    optimiser = torch.optim.Adam(model.parameters(), lr=settings.learning_rate)
    for epoch in range(settings.epochs):
        model.entmax_exponent = entmax_exponent_for_epoch(settings.entmax_starting_exponent, settings.entmax_anneal_epochs, epoch)
        members = churned_members(world, churn_rate, generator)
        values, reached, member_type, member_adjacency = gathered_inputs(world, training_rows, members)
        probability = model.symptom_probability(model.activation_logit(values, reached, member_type, member_adjacency))
        loss = nn.functional.binary_cross_entropy(probability.clamp(1e-6, 1 - 1e-6), training_labels)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()

    test_rows = slice(num_training, None)
    with torch.no_grad():
        model.entmax_exponent = entmax_exponent_for_epoch(settings.entmax_starting_exponent, settings.entmax_anneal_epochs, settings.epochs)
        members = churned_members(world, churn_rate, generator)
        values, reached, member_type, member_adjacency = gathered_inputs(world, test_rows, members)
        logit = model.activation_logit(values, reached, member_type, member_adjacency)
        probability = model.symptom_probability(logit)
        mixture_weight = model.mixture_weight()
    per_module = []
    for k, kind in enumerate(world.module_kind):
        module_reached = world.planted_module_reached[test_rows, k].numpy()
        labels = world.labels[test_rows, k].numpy()
        recovery = spearmanr(logit[module_reached, k].numpy(), world.planted_value[test_rows][module_reached, k].numpy()).statistic
        two_classes = 0 < labels.sum() < len(labels)
        record = {
            "module": k, "kind": kind,
            "test_perturbations_reaching_it": int(module_reached.sum()),
            "spearman_with_planted_value": None if np.isnan(recovery) else float(recovery),
            "auroc": float(roc_auc_score(labels, probability[:, k].numpy())) if two_classes else None,
            "planted_auroc": float(roc_auc_score(labels, world.planted_probability[test_rows, k].numpy())) if two_classes else None,
            "largest_mixture_statistic": model.statistics[int(mixture_weight[k].argmax())],
            "mixture_weight": {statistic: round(float(weight), 4) for statistic, weight in zip(model.statistics, mixture_weight[k]) if weight > 0},
        }
        per_module.append(record)
    return {"readout": readout, "churn_rate": churn_rate, "num_training": num_training, "seed": seed,
            "final_training_loss": loss.item(), "modules": per_module}


# ---------------------------------------------------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------------------------------------------------

def summarise(runs: list[dict], measure: str) -> dict:
    """{(num_training, kind, readout, churn): (mean over seeds of the kind's module mean, sd over seeds)}."""
    by_cell: dict = {}
    for run in runs:
        for kind in MODULE_KINDS:
            values = [module[measure] for module in run["modules"] if module["kind"] == kind and module[measure] is not None]
            if values:
                by_cell.setdefault((run["num_training"], kind, run["readout"], run["churn_rate"]), []).append(float(np.mean(values)))
    return {cell: (float(np.mean(values)), float(np.std(values))) for cell, values in by_cell.items()}


def render(runs: list[dict], world_settings: WorldSettings, training_settings: TrainingSettings, seeds: list[int],
           training_sizes: list[int], churn_rates: list[float], reach_summary: dict, stamp: str, seconds: float) -> str:
    lines = [f"<!-- {stamp} -->", "", "# Planted test of the readout of re-formed modules (decision 9.158)", "",
             stamp, "",
             "Measured on a synthetic graph, not on the project's graph: a result here says what each readout can recover "
             "in principle, not what it recovers on v5. What is planted, what each readout is and what the test does not "
             "cover are in the docstring of `experiments/run_planted_module_readout_test.py`. Interpreting these numbers "
             "for decision 9.158 is a research step (CLAUDE.md, \"Models\") and is not done here.", "",
             "## Settings", "",
             f"- World: {json.dumps(world_settings.__dict__)}",
             f"- Training: {json.dumps(training_settings.__dict__)}",
             f"- Seeds {seeds}; training perturbations {training_sizes}; churn rates {churn_rates}; "
             f"{world_settings.num_test_perturbations} test perturbations per world; {len(runs)} fits in {seconds:.0f} s.",
             f"- Reach (mean over seeds and modules): a module is reached by {reach_summary['module_reached_fraction']:.1%} of perturbations; "
             f"a reached module has {reach_summary['reached_member_fraction']:.1%} of its members reached.", ""]
    spearman = summarise(runs, "spearman_with_planted_value")
    auroc = summarise(runs, "auroc")
    planted_auroc = summarise(runs, "planted_auroc")
    for num_training in training_sizes:
        lines += [f"## {num_training} training perturbations", "",
                  "Spearman correlation between the readout's activation logit and the planted value, on the test "
                  "perturbations that reach the module: mean over the kind's modules, then mean (sd) over seeds.", ""]
        header = "| module kind | " + " | ".join(f"{readout}, churn {churn:g}" for readout in READOUTS for churn in churn_rates) + " |"
        lines += [header, "|---" * (1 + len(READOUTS) * len(churn_rates)) + "|"]
        for kind in MODULE_KINDS:
            cells = []
            for readout in READOUTS:
                for churn in churn_rates:
                    mean, spread = spearman.get((num_training, kind, readout, churn), (float("nan"), float("nan")))
                    cells.append(f"{mean:.2f} ({spread:.2f})")
            lines.append(f"| {kind} | " + " | ".join(cells) + " |")
        lines += ["", "AUROC of the symptom probability against the test labels, and the planted probability's AUROC "
                  "(the ceiling the labels allow), same averaging.", ""]
        header = "| module kind | planted | " + " | ".join(f"{readout}, churn {churn:g}" for readout in READOUTS for churn in churn_rates) + " |"
        lines += [header, "|---" * (2 + len(READOUTS) * len(churn_rates)) + "|"]
        for kind in MODULE_KINDS:
            # the planted ceiling does not depend on the readout: it is read from the first readout that was run, so
            # that a run without READOUTS[0] (--readouts) still shows it (until 5 December 2026 it then read nan)
            ceiling = next((planted_auroc[(num_training, kind, readout, churn_rates[0])][0] for readout in READOUTS
                            if (num_training, kind, readout, churn_rates[0]) in planted_auroc), float("nan"))
            cells = []
            for readout in READOUTS:
                for churn in churn_rates:
                    mean, spread = auroc.get((num_training, kind, readout, churn), (float("nan"), float("nan")))
                    cells.append(f"{mean:.3f} ({spread:.3f})")
            lines.append(f"| {kind} | {ceiling:.3f} | " + " | ".join(cells) + " |")
        if not any(run["num_training"] == num_training and run["readout"] == "menu" for run in runs):
            lines.append("")  # the `menu` readout was not run (--readouts), so there is no mixture table
            continue
        lines += ["", "Menu modules under the `menu` readout: the share of modules whose largest mixture weight is on the "
                  "planted statistic, over seeds.", ""]
        lines += ["| planted statistic | " + " | ".join(f"churn {churn:g}" for churn in churn_rates) + " | largest weight, churn 0 (count over seeds) |",
                  "|---" * (2 + len(churn_rates)) + "|"]
        for kind in MIXTURE_STATISTICS:
            cells, chosen = [], {}
            for churn in churn_rates:
                modules = [module for run in runs if run["num_training"] == num_training and run["readout"] == "menu"
                           and run["churn_rate"] == churn for module in run["modules"] if module["kind"] == kind]
                cells.append(f"{np.mean([module['largest_mixture_statistic'] == kind for module in modules]):.0%}")
                if churn == churn_rates[0]:
                    for module in modules:
                        chosen[module["largest_mixture_statistic"]] = chosen.get(module["largest_mixture_statistic"], 0) + 1
            lines.append(f"| {kind} | " + " | ".join(cells) + " | " + ", ".join(f"{name} {count}" for name, count in sorted(chosen.items())) + " |")
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    from mechanistic_pathway_learning.documentation import provenance_stamp

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    parser.add_argument("--training-sizes", type=int, nargs="+", default=[300, 1200])
    parser.add_argument("--churn-rates", type=float, nargs="+", default=[0.0, 0.2, 0.4])
    parser.add_argument("--readouts", nargs="+", default=list(READOUTS), choices=READOUTS)
    parser.add_argument("--epochs", type=int, default=TrainingSettings.epochs)
    parser.add_argument("--workers", type=int, default=4, help="fits run in parallel, one torch thread each")
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/planted_module_readouts.md"))
    parser.add_argument("--json-output", type=Path, default=Path("docs/generated/planted_module_readouts.json"))
    arguments = parser.parse_args()
    world_settings = WorldSettings()
    training_settings = TrainingSettings(epochs=arguments.epochs)
    started = time.time()
    reached_fractions, member_fractions = [], []
    for seed in arguments.seeds:
        world = build_world(world_settings, max(arguments.training_sizes) + world_settings.num_test_perturbations, seed)
        member_reached = world.reached[:, torch.from_numpy(world.module_members)]  # [P, K, M]
        reached_fractions.append(float(world.planted_module_reached.float().mean()))
        member_fractions.append(float(member_reached.float().sum(-1)[world.planted_module_reached].mean() / world_settings.members_per_module))
    jobs = [(seed, num_training, readout, churn, world_settings, training_settings, max(arguments.training_sizes))
            for seed in arguments.seeds for num_training in arguments.training_sizes
            for readout in arguments.readouts for churn in arguments.churn_rates]
    with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool:
        runs = []
        for run in pool.imap(run_one_fit, jobs):
            runs.append(run)
            print(json.dumps({key: run[key] for key in ("readout", "churn_rate", "num_training", "seed", "final_training_loss")}), flush=True)
    seconds = time.time() - started
    reach_summary = {"module_reached_fraction": float(np.mean(reached_fractions)), "reached_member_fraction": float(np.mean(member_fractions))}
    stamp = provenance_stamp("experiments/run_planted_module_readout_test.py", ["a synthetic graph built by the script (no data file)"])
    arguments.markdown_output.write_text(render(runs, world_settings, training_settings, arguments.seeds, arguments.training_sizes,
                                                arguments.churn_rates, reach_summary, stamp, seconds))
    arguments.json_output.write_text(json.dumps({"stamp": stamp, "world_settings": world_settings.__dict__,
                                                 "training_settings": training_settings.__dict__, "reach": reach_summary,
                                                 "runs": runs}, indent=1) + "\n")


def run_one_fit(job: tuple) -> dict:
    """One fit in a worker process. The world is rebuilt from its seed (it is deterministic and takes well under a
    second), so only the job's settings cross the process boundary. Every training size reads the same test rows,
    the last num_test_perturbations of a world built for the largest size."""
    seed, num_training, readout, churn, world_settings, training_settings, largest_training_size = job
    torch.set_num_threads(1)
    world = build_world(world_settings, largest_training_size + world_settings.num_test_perturbations, seed)
    trimmed = trimmed_world(world, num_training, world_settings.num_test_perturbations)
    return fit_and_score(trimmed, readout, churn, num_training, seed, training_settings)


def trimmed_world(world: PlantedWorld, num_training: int, num_test: int) -> PlantedWorld:
    """The world's first num_training perturbations for training and its last num_test for testing, so every training
    size is scored on the same test perturbations."""
    rows = torch.cat([torch.arange(num_training), torch.arange(world.labels.shape[0] - num_test, world.labels.shape[0])])
    return PlantedWorld(world.signed_adjacency, world.node_type, world.module_members, world.module_kind, world.module_boundary,
                        world.scaled_response[rows], world.reached[rows], world.planted_value[rows],
                        world.planted_module_reached[rows], world.planted_probability[rows], world.labels[rows])


if __name__ == "__main__":
    main()
