"""Experimental second stage of the simulated treatment response study. No clinical data or change to the registered training path.

The simulator knows the physiology. The fitted class rule sees binary pretreatment symptoms only. The example
varies signed inputs to a frozen encoder, not its weights. A source-specific conversion to those units and a
measurement model for the trial's baseline symptoms are separate requirements for a study on real evidence.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import torch
from scipy.special import gammaln

from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import NoisyOrPathwayModuleHead


def sample_joint_inputs(observed: np.ndarray, bounds: np.ndarray, *, count: int, seed: int) -> np.ndarray:
    """Resample whole input vectors. bounds[j] is the supported [low, high] for input j in encoder units.

    Only use rows that describe joint variation between individuals. A range alone gives no sampling law.
    """
    rows = np.asarray(observed, dtype=float)
    limits = np.asarray(bounds, dtype=float)
    if rows.ndim != 2 or not rows.size or limits.shape != (rows.shape[1], 2) or count < 1:
        raise ValueError("need observations [individual, input], one interval per input and a positive count")
    if not np.isfinite(rows).all() or not np.isfinite(limits).all():
        raise ValueError("inputs and bounds must be finite")
    if np.any(rows < limits[:, 0]) or np.any(rows > limits[:, 1]):
        raise ValueError("joint observation outside the supplied bounds")
    return rows[np.random.default_rng(seed).integers(len(rows), size=count)]


@torch.no_grad()
def paired_responses(encoder: LinearResponseEncoder, head: NoisyOrPathwayModuleHead,
                     input_nodes: list[int], signed_inputs: np.ndarray, treatment_nodes: list[int],
                     *, batch_size: int = 16) -> tuple[np.ndarray, np.ndarray]:
    """Return baseline scores [draw, symptom] and relief [draw, treatment, symptom] in treatment_nodes order.

    Compute each arm with the same sustained inputs as baseline plus +1 on that treatment's own node, as in
    the current encoder. This evaluates joint perturbations and does not simulate time or changes in exposure.
    """
    if any(module.training for model in (encoder, head) for module in model.modules()):
        raise ValueError("both models must be in eval mode")
    if head.leak_covariate_slope is not None:
        raise ValueError("the degree offset needs a prespecified covariate for joint perturbations")
    if encoder.fixed_point_tolerance is None:
        raise ValueError("a steady-state solve is required")
    nodes = input_nodes + treatment_nodes
    if not input_nodes or len(treatment_nodes) < 2 or len(set(nodes)) != len(nodes) or batch_size < 1:
        raise ValueError("need distinct input nodes, at least two distinct treatment nodes and a positive batch size")
    if any(not isinstance(node, (int, np.integer)) or not 0 <= node < encoder.num_graph_nodes for node in nodes):
        raise ValueError("invalid graph node index")
    reference = encoder.channel_expansion
    inputs = torch.as_tensor(signed_inputs, dtype=reference.dtype, device=reference.device)
    if inputs.ndim != 2 or not len(inputs) or inputs.shape[1] != len(input_nodes) or not torch.isfinite(inputs).all():
        raise ValueError("need finite signed inputs [draw, input node]")
    baseline_nodes = torch.tensor(input_nodes, device=reference.device)
    responses = []
    for batch in inputs.split(batch_size):
        indices = baseline_nodes.expand_as(batch).masked_fill(batch == 0, -1)
        scores = []
        for treatment in [None, *treatment_nodes]:
            arm_indices, magnitudes = indices, batch
            if treatment is not None:
                arm_indices = torch.cat((indices, indices.new_full((len(batch), 1), treatment)), dim=1)
                magnitudes = torch.cat((batch, batch.new_ones((len(batch), 1))), dim=1)
            field = encoder(arm_indices, torch.stack((magnitudes.sign(), magnitudes.abs()), dim=-1))
            if not encoder.propagation_settled:
                raise RuntimeError(f"unsettled simulation for treatment node {treatment}")
            scores.append(head(field, relation_index=0).symptom_probability.cpu().double().numpy())
        responses.append(np.stack(scores, axis=1))
    scores = np.concatenate(responses)
    if not np.isfinite(scores).all():
        raise ValueError("non-finite simulation output")
    return scores[:, 0], scores[:, :1] - scores[:, 1:]


@dataclass(frozen=True)
class SymptomRule:
    """A class is a terminal path. A leaf stores mean quantized contrasts against the first treatment."""

    bits: float
    symptom_count: int
    split_symptom: int | None = None
    children: tuple[SymptomRule, SymptomRule] | None = None
    mean_contrast: np.ndarray | None = None

    def assign(self, baseline: np.ndarray) -> tuple[str, np.ndarray]:
        """Return a class ID and its [nonreference treatment, symptom] contrasts from one presentation."""
        present = np.asarray(baseline)
        if present.shape != (self.symptom_count,) or not np.isin(present, [0, 1]).all():
            raise ValueError("expected one complete binary baseline presentation in training order")
        rule, path = self, "root"
        while rule.split_symptom is not None:
            branch = int(present[rule.split_symptom])
            path += f"/{branch}"
            rule = rule.children[branch]
        return path, rule.mean_contrast.copy()


def leaf_bits(symbols: np.ndarray, alphabet_size: int) -> float:
    """Independent categorical streams with Dirichlet(1/2, ..., 1/2) mixing, one per contrast and symptom."""
    prior_mass = alphabet_size / 2
    normalizer = gammaln(len(symbols) + prior_mass) - gammaln(prior_mass)
    cost = 0.0
    for column in symbols.reshape(len(symbols), -1).T:
        _, counts = np.unique(column, return_counts=True)
        cost += normalizer - (gammaln(counts + 0.5) - gammaln(0.5)).sum()
    return float(cost / math.log(2))


def fit_nosology(baseline: np.ndarray, relief: np.ndarray, *, max_depth: int, steps_per_unit: int) -> SymptomRule:
    """Shortest code among binary symptom trees up to max_depth. Exhaustive search is for small depths.

    A bit marks each leaf or split. A split names one available symptom in log2(number available) ideal bits.
    Code the quantized relief difference from arm zero once per other arm and symptom. Each leaf prediction
    follows from its decoded symbols, so no real-valued parameters have to be transmitted separately.
    """
    present = np.asarray(baseline)
    relief = np.asarray(relief, dtype=float)
    if present.ndim != 2 or not present.size or not np.isin(present, [0, 1]).all():
        raise ValueError("baseline must be a nonempty binary [draw, symptom] matrix")
    if relief.ndim != 3 or relief.shape[1] < 2 or relief.shape[::2] != present.shape:
        raise ValueError("expected relief [draw, treatment, symptom] with at least two arms")
    if not isinstance(max_depth, int) or max_depth < 0 or not isinstance(steps_per_unit, int) or steps_per_unit < 1:
        raise ValueError("specify nonnegative integer depth and positive integer steps per unit")
    if np.any(relief.max(axis=1) - relief.min(axis=1) > 1 + 1e-12):
        raise ValueError("arm differences exceed the range of paired symptom probabilities")
    contrasts = relief[:, 1:] - relief[:, :1]
    if not np.isfinite(relief).all() or np.any(np.abs(relief) > 1) or np.any(np.abs(contrasts) > 1):
        raise ValueError("relief and paired probability contrasts must be finite and in [-1, 1]")
    symbols = np.rint(contrasts * steps_per_unit).astype(np.int64) + steps_per_unit
    symptom_count = present.shape[1]

    def shortest(rows: np.ndarray, available: tuple[int, ...], depth: int) -> SymptomRule:
        subset = symbols[rows]
        mean = (subset.mean(axis=0) - steps_per_unit) / steps_per_unit
        best = SymptomRule(1 + leaf_bits(subset, 2 * steps_per_unit + 1), symptom_count, mean_contrast=mean)
        if depth == max_depth or len(rows) == 1:
            return best
        for symptom in available:
            positive = present[rows, symptom].astype(bool)
            if positive.all() or not positive.any():
                continue
            remaining = tuple(other for other in available if other != symptom)
            absent = shortest(rows[~positive], remaining, depth + 1)
            seen = shortest(rows[positive], remaining, depth + 1)
            bits = 1 + math.log2(len(available)) + absent.bits + seen.bits
            if bits < best.bits:
                best = SymptomRule(bits, symptom_count, symptom, (absent, seen))
        return best

    return shortest(np.arange(len(present)), tuple(range(symptom_count)), 0)
