"""Controls 2 and 3 for a learned per-protein pH optimum (decision 9.135), on small planted worlds.

Why. On 6 December 2026 the owner ruled that centring every enzyme's pH-activity curve on its compartment's resting
pH is a defect; on 7 December 2026 they set the fallback for an enzyme with no measured human optimum: the same
protein measured in another species, else an optimum and a width learned per protein and shared across every
compartment the protein acts in. They doubted that the sharing pins the pair and approved two cheap label-blind
controls, which this script runs on planted worlds only (no real symptom label is read and no real graph is loaded;
the only graph on disk when this was written on 7 December 2026, v0.4, predates the gene/protein split the question rests on):

- Control 2, output Jacobian and mirror check (no fit): how much the outputs move when each protein's centre and
  width move, the rank of the output Jacobian in each protein's (centre, width) pair beside the head's per-node gate
  columns, and whether replacing a centre c by its mirror 2 * rest - c changes any output.
- Control 3, planted recovery with a null world (fits): world A plants centres on both sides of rest and widths inside
  the S3a bounds, fits, and scores recovery; world B plants every centre at rest and edge-by-edge gain differences
  inside a relation instead, and measures how far the learned centres drift from rest.

Criteria stated before the run (proposed by the session's brief of 7 December 2026, not ruled by the owner; committed
in this docstring before the first run, commit eb838355):
- Control 2: if the (centre, width) pair has rank one, or the mirror changes no output, for most proteins of a world, the pair is
  not identifiable there and the centre would be frozen (at rest, or the weight normalised at rest) for those proteins.
- Control 3: if side-of-rest accuracy in world A is near one half, or the drift of learned centres from rest in world B is as large
  as the recovered offsets in world A, the learned centre is not recovering an optimum.

The planted world (make_world). Five compartments with the resting pH values of graph/compartment_resting_ph.py
(cytosol 7.2, mitochondrion 8.0, lysosome 4.7, Golgi 6.4, peroxisome 7.0), each with its own proton node. Gene nodes
and protein nodes are split as in v5: an encodes edge gene -> protein, regulates_transcription_of from a factor's
protein to a target's gene, activates and inhibits between proteins, catalyzed_by from a protein to each reaction it
catalyses, substrate_of and product_of between metabolites and reactions, and the derived depletes_substrate (reaction
-> substrate, sign -1) the encoder adds. Every enzyme protein catalyses one copy of its reaction in each compartment it
acts in (the same metabolite indices in each, as Human-GEM copies a reaction across compartments); some act in one
compartment, some in two and some in three or four, and every compartment has a proton pump whose reaction writes to
its proton node with a weight of 4 (decision 4.11's share). Some reactions are catalysed by an isozyme pair in one
compartment. Uncatalysed transport reactions join the cytosol to each organelle. Proton nodes are currency nodes: they
receive and do not send. Perturbations are single-gene losses and gains of every gene and random two-gene
combinations; most move no compartment's protons by much, as in a real graph, and the pumps' move them most.

The propagation (settle) is a compact float64 copy of the linear-response encoder's (models/linear_response_encoder.py)
on one channel: total_in_degree normalisation with edge weights as shares, a gain per relation below the contraction
bound 0.9, damping 0.5, the derived depletion edges, and non-propagating proton nodes. It is written here rather than
taken from the package because putting the weight inside the steady-state solve would mean copying the encoder's loop;
tests/test_ph_optimum_planted_controls.py checks that with the weight off it settles where LinearResponseEncoder.response
does. Where the weight leaves the system linear the fixed point is taken by an exact linear solve; where it does not
(inside the solve with a live deviation) by damped fixed-point iteration from the solve with every weight at its
resting value, with a per-perturbation convergence check whose failures are reported.

The per-protein weight. For protein p acting in compartment k with resting pH r_k and a perturbation that shifts the
compartment's pH by d,

    w_pk(d) = exp(-((r_k + d - c_p) / s_p) ** 2)

with the centre c_p and the width s_p shared across the compartments p acts in, and s_p held in [0.7, 2.8] by the
bounded transform of ruling S3a (0.7 + 2.1 * sigmoid(logit)). The shift is the encoder's: d = -log10(1 + sensitivity_k *
proton deviation_k), clamped as the encoder clamps it. A reaction node's weight, where one is needed, is the mean of its
catalysts' weights.

Arms (ARMS), each reported apart:
  (a) placement: post_loop, the reaction node's own settled field multiplied after the fixed point (as built), or
      inside, the weight acting within the steady-state solve (as decided, 9.81), so it changes what propagates;
  (b) raw w, or w normalised to 1 at rest (w(d) / w(0));
  (c) deviation inert (d = 0 for every perturbation: the built model's sensitivity is never calibrated, and a code
      comment gives its deviations as of order 1e-11 with no graph version beside it, so the arm sets d to 0 rather than
      reproducing that scale) or live (sensitivity fixed per compartment so that the largest proton change any
      perturbation of the world makes is a fraction of 0.9, a shift of up to one pH unit);
  (d) inside the solve, where the weight attaches: on each catalysis edge protein -> reaction (edge: each isozyme keeps
      its own curve) or on the reaction node (node: every message into the reaction scaled by its catalysts' mean).
Confounds the built model has, as switches: the head's per-module, per-node gate (a learned multiplier at the readout,
M1 of the Fable check) and 9.57's per-edge gates (a gate in (0, 1) per stated edge, entering as a share of its target's
gated in-degree as in the encoder, on every edge here, metabolic ones included, which the built layout leaves ungated).

The head is the noisy-OR pathway module head's form (models/noisy_or_pathway_module_model.py) on one channel: module
activation sigmoid(readout_k * sum_n gate_kn * field_n + bias_k), symptom probability 1 - (1 - leak_s) * prod_k (1 -
link_ks * activation_k). The gate is a deterministic value in (0, 1) (sigmoid of a logit) rather than a sampled hard
concrete gate, so that Jacobians are defined; the untrained head takes each gate at the expected hard concrete gate of
the package's HardConcreteNodeGate as constructed (initial log-alpha -1 plus its default noise of 0.01), links at
logit -3 and leaks at logit -4, the package's defaults (see untrained_head for what one channel costs it).

Control 2 (run_control2). The untrained model at a seed: centres at r_p, r_p + 1 or r_p - 1, where r_p is the protein's
resting pH (the mean of its compartments' values for a protein in several), and widths 1.5. Per protein: the norm of
the outputs' Jacobian (every perturbation's every symptom probability) in c_p and in s_p, by forward-mode
differentiation where the fixed point is an exact solve and by the implicit function theorem where it is iterated; the
numerical rank of the two columns, and of the two columns beside the head-gate columns of the reaction nodes the
protein's weight sits on, and beside those and the gate columns of the protein's own node (which span an edge-attached
static weight's effect, as the reactions' gates span a node-attached one's), after scaling each column to unit norm,
counting singular values above RANK_TOLERANCE, and the same readings at each of RANK_TOLERANCES, since the answer
depends on the tolerance; the Cramer-Rao standard error of c_p in pH units for one Bernoulli label per output, with the
width held, with it free, and with it and those gates free, which needs no tolerance; the largest output change when c_p
is replaced by its mirror about the resting value of each of its compartments, the smallest of those (a protein whose
outputs one mirror leaves unchanged cannot be told from its mirror; a centre at a compartment's rest is its own mirror
there and is not tested); for a protein at two resting values, the largest output change at the other (centre, width)
with the same static discounts (section 2 of the Fable report), where its width is inside the bounds; and how many
perturbations move some output by more than MOVED_THRESHOLDS per pH unit of c_p. Reported by group (one, two, three or
more distinct resting values), by arm and by seed, with the untrained head (the brief's) and the planted head of the
world (sparse supports). A perturbation that does not settle within CONTROL2_MAX_ITERATIONS at the seed is left out of
the configuration's readings and counted. (The tolerances, the standard error, the untested mirror and the second
solution were added in the review of 7 December 2026.)

Control 3 (run_control3). World A plants c_p = r_p +/- U(0.5, 1.5) (the side at random) and s_p ~ U(0.8, 2.6), and
labels drawn as Bernoulli from the planted model of the same arm (and, as a separate run unless --no-expected-labels,
the planted probabilities themselves as soft targets, the infinite-data limit). World B plants the curve of every (protein, compartment) at that compartment's
rest with width 1.5 (a protein in several compartments cannot have one shared centre at each rest, so the null is
planted per compartment and the shared-centre fit is misspecified for those proteins), and multiplies every stated
edge by its own factor, a derived edge taking its parent's: drawn from U(0.3, 1.0) and divided by the mean of its
relation's draws, so that the gains differ edge by edge inside a relation while each relation keeps its level (before
the review of 7 December 2026 the draws were used as drawn, which also lowered every relation's level by a factor of
about 0.65); "B clean" is world B without those factors, the drift that label noise and the sharing alone produce.
The fit starts every centre at r_p plus or minus 0.05 (the sign at random, independent of the planted side: a centre
started exactly at rest has no gradient under the raw form) and every width at 1.5, learns the centres, widths and relation gains (from the planted ones) with Adam on
the training perturbations' mean binary cross-entropy for a fixed number of full-batch steps, the rate falling along a
cosine to a hundredth of its start, and keeps the head at its planted values except the per-node gate when that switch
is on (and the edge gates, when on, start at 0.5, where every share is as ungated, with no prior penalty). The head gate
free means all modules x nodes gates free with no penalty; on Bernoulli labels that overfits (the training loss falls
below the planted model's while the held-out loss rises above it), so world A is also fitted with the gate free on the
planted probabilities, which reads item M1 (can the gates take the static discount) without that overfitting. The edge
gates, free and unpenalised, fit the labels' noise as well (in world B with them on, the training loss falls below the
fit's with them off while the held-out loss rises above it), so world B is also fitted, with edge gates off and on, on
its planted probabilities, and its losses are tabulated beside its drift. Where
the solve is iterated, a perturbation whose planted steady state the iteration does not reach (PLANTED_TOLERANCE within
MAX_ITERATIONS) gets no label and is left out; every labelled training perturbation is in every step's loss, one that
does not settle within FIT_MAX_ITERATIONS at its last iterate (as the package's encoder loop returns its last state), and
a step after which the loss is not finite is rejected and undone and retaken at half the rate (the rate doubling back
after each accepted step); all are counted in the output. Recovery is scored per
(protein, compartment): the side of rest (sign of c - r_k), the slope 2(c - r_k)/s^2 (the elasticity towards pH at
rest) and the static discount w_pk(0); and per protein the width and |c - r_p|. Drift in world B is |c - r_k| per
(protein, compartment), which for a protein in several compartments cannot reach 0 under one shared centre, and |c -
r_p| per protein, which can. After a world A fit, the inference ablation of the Fable check's item M4 sets every
learned centre to r_p in the fitted model and reports the change in held-out loss; the held-out losses of the fitted
model, the planted model and the ablation are read over the same held-out perturbations (an unsettled one at its last
iterate, counted), and over those settled under all three beside them. Wall
time is reported for every run. A fit that ends with a non-finite centre, width or held-out loss is counted in the
summary and has no side of rest. (The training set held fixed with rejected steps, the common held-out set, the gate
free on the planted probabilities, world B on its planted probabilities, |c - r_p| and world B's own sensitivity and
head scale were added in the review of 7 December 2026; before it an unsettled perturbation was left out of that step's loss, each held-out loss was read over
its own settled set, and world B took world A's sensitivity and head scale.)

With --output, control 2 writes each (world seed, head) part, and control 3 each fit, to <output>.parts/ as it
finishes; control 3 reads a fit already saved there back instead of fitting it again.

Usage:
  PYTHONPATH=. python experiments/ph_optimum_planted_controls.py world --world-seed 0
  PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control2 --world-seeds 0 1 2 --output c2.json
  PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control3 --world-seeds 0 1 2 --jobs 4 --output c3.json
  PYTHONPATH=. python experiments/ph_optimum_planted_controls.py summarise c2.json c3.json
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import multiprocessing
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch

from mechanistic_pathway_learning.graph.compartment_resting_ph import resting_ph
from mechanistic_pathway_learning.models.linear_response_encoder import (
    DEFAULT_PH_ACTIVITY_WIDTH,
    PH_ACTIVITY_WIDTH_BOUNDS,
    SMALLEST_PROTON_FRACTION,
)
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import HardConcreteNodeGate

DTYPE = torch.float64
COMPARTMENTS = ("c", "m", "l", "g", "x")  # cytosol, mitochondrion, lysosome, Golgi, peroxisome
STATED_RELATIONS = ("encodes", "regulates_transcription_of", "activates", "inhibits", "catalyzed_by", "substrate_of", "product_of")
DEPLETION_RELATION = "depletes_substrate"
RELATIONS = STATED_RELATIONS + (DEPLETION_RELATION,)  # the encoder appends the derived relation after the stated ones
PLANTED_GAIN = {"encodes": 0.85, "regulates_transcription_of": 0.7, "activates": 0.6, "inhibits": 0.6, "catalyzed_by": 0.8,
                "substrate_of": 0.6, "product_of": 0.8, "depletes_substrate": 0.5}
CONTRACTION = 0.9  # the encoder's default bound on every gain
DAMPING = 0.5  # the encoder's default
PUMP_PROTON_WEIGHT = 4.0  # a pump's product edge to its proton node, as a share weight (decision 4.11)
LARGEST_PROTON_FRACTION = 0.9  # the live arm's sensitivity makes the largest |sensitivity * deviation| of a world this
WIDTH_LOW, WIDTH_HIGH = PH_ACTIVITY_WIDTH_BOUNDS
SEED_WIDTH = DEFAULT_PH_ACTIVITY_WIDTH
RANK_TOLERANCE = 1e-7  # singular values of unit-norm columns above this count towards the numerical rank
# the rank and the gate-span readings are also given at these tolerances, because the answer depends on the tolerance: a
# pair can be numerically rank two at 1e-7 with sigma2/sigma1 near 1e-4 (centre_standard_errors gives the same question
# in pH units, with no tolerance)
RANK_TOLERANCES = (1e-7, 1e-4, 1e-2)
STANDARD_ERROR_KINDS = ("width_fixed", "width_free", "width_and_gates_free", "width_gates_and_sensitivities_free")
ZERO_COLUMN = 1e-12  # a Jacobian column with a smaller norm is taken as zero
MIRROR_BLIND = 1e-12  # a mirror whose largest output change is below this changes no output
MOVED_THRESHOLDS = (1e-6, 1e-4)  # probability per pH unit of the centre
# relative change per column at which the iteration of a live deviation inside the solve stops: in a fit, at the planted
# truth (labels), and in control 2; MAX_ITERATIONS caps the planted truth's iteration, CONTROL2_MAX_ITERATIONS control
# 2's and FIT_MAX_ITERATIONS a fit's
FIT_TOLERANCE, PLANTED_TOLERANCE, JACOBIAN_TOLERANCE = 1e-10, 1e-12, 1e-13
MAX_ITERATIONS, CONTROL2_MAX_ITERATIONS, FIT_MAX_ITERATIONS = 3000, 1000, 400
UNTRAINED_LOG_ALPHA, UNTRAINED_LINK_LOGIT, UNTRAINED_LEAK_LOGIT = -1.0, -3.0, -4.0  # the noisy-OR head's defaults


@dataclass(frozen=True)
class Arm:
    placement: str  # "post_loop" (as built) or "inside" (as decided)
    normalised: bool  # w(d) / w(0) rather than w(d)
    deviation: str  # "inert" (d = 0) or "live"
    attach: str  # "own_field" for post_loop; "edge" or "node" inside the solve

    @property
    def name(self) -> str:
        return f"{self.placement}/{'normalised' if self.normalised else 'raw'}/{self.deviation}/{self.attach}"


ARMS = tuple(Arm("post_loop", normalised, deviation, "own_field") for normalised in (False, True) for deviation in ("inert", "live")) + \
    tuple(Arm("inside", normalised, deviation, attach) for attach in ("edge", "node") for normalised in (False, True) for deviation in ("inert", "live"))
ARM_BY_NAME = {arm.name: arm for arm in ARMS}


def width_from_logit(logit: torch.Tensor) -> torch.Tensor:
    """S3a's bounded transform: 0.7 + 2.1 * sigmoid(logit)."""
    return WIDTH_LOW + (WIDTH_HIGH - WIDTH_LOW) * torch.sigmoid(logit)


def logit_of_width(width) -> torch.Tensor:
    width = torch.as_tensor(width, dtype=DTYPE)
    return torch.log((width - WIDTH_LOW) / (WIDTH_HIGH - width))


@dataclass
class World:
    """A planted graph. Node-major throughout: a field is [nodes, perturbations]."""
    seed: int
    node_names: list
    node_kind: np.ndarray  # gene, protein, reaction, metabolite, proton
    rest: np.ndarray  # [compartments] resting pH
    stated: dict  # the stated edges before derivation: source, target, relation, sign, weight (numpy)
    entries: dict  # every propagating entry (torch): source, target, relation, sign, weight, parent (stated edge index)
    proton_nodes: np.ndarray  # [compartments]
    enzyme_node: np.ndarray  # [P] protein node of each pH-weighted protein
    enzyme_gene: np.ndarray  # [P] its gene node
    enzyme_compartments: list  # [P] tuple of compartment indices
    enzyme_role: list  # [P] "pump", "enzyme" or "isozyme"
    group: np.ndarray  # [P] 1, 2 or 3 (three or more distinct resting values)
    reference_rest: np.ndarray  # [P] r_p: the resting pH, or the mean of the compartments' for a protein in several
    catalysis_entry: np.ndarray  # [Q] entry index of each catalysis edge, one per (protein, compartment) slot
    slot_protein: np.ndarray  # [Q]
    slot_compartment: np.ndarray  # [Q]
    slot_reaction: np.ndarray  # [Q] the reaction node
    isozyme_reactions: list  # reaction nodes with two catalysts in one compartment
    gene_nodes: np.ndarray
    perturbation_genes: np.ndarray  # [B, 2] gene node per slot, -1 padding
    perturbation_signs: np.ndarray  # [B, 2]
    readable_nodes: np.ndarray  # the nodes a planted module may read (not protons, genes)
    input_matrix: torch.Tensor | None = None  # world_input's cache

    @property
    def num_nodes(self) -> int:
        return len(self.node_names)

    @property
    def num_perturbations(self) -> int:
        return len(self.perturbation_genes)


def make_world(seed: int, one_compartment: int = 16, two_compartments: int = 12, three_or_more: int = 10, isozyme_pairs: int = 4,
               transcription_factors: int = 6, metabolites_per_compartment: int = 8, signalling_edges: int = 10, combinations: int = 134,
               proton_reaction_share: float = 0.25) -> World:
    """The planted graph and perturbations of one seed (see the module docstring). The same seed gives the same world."""
    generator = np.random.default_rng(seed)
    num_compartments = len(COMPARTMENTS)
    rest = np.array([resting_ph(letter) for letter in COMPARTMENTS], dtype=float)
    names, kinds = [], []

    def node(name: str, kind: str) -> int:
        names.append(name)
        kinds.append(kind)
        return len(names) - 1

    rows: list[tuple[int, int, str, float, float]] = []  # source, target, relation, sign, weight

    def edge(source: int, target: int, relation: str, sign: float = 1.0, weight: float = 1.0) -> None:
        rows.append((source, target, relation, float(sign), float(weight)))

    protons = np.array([node(f"H+[{letter}]", "proton") for letter in COMPARTMENTS])
    metabolite = [[node(f"M{index}[{letter}]", "metabolite") for index in range(metabolites_per_compartment)] for letter in COMPARTMENTS]
    roles, compartments_of = [], []
    for k in range(num_compartments):
        roles.append("pump")
        compartments_of.append((k,))
    for _ in range(one_compartment):
        roles.append("enzyme")
        compartments_of.append((int(generator.integers(num_compartments)),))
    for _ in range(two_compartments):
        roles.append("enzyme")
        compartments_of.append(tuple(sorted(int(k) for k in generator.choice(num_compartments, 2, replace=False))))
    for _ in range(three_or_more):
        roles.append("enzyme")
        compartments_of.append(tuple(sorted(int(k) for k in generator.choice(num_compartments, int(generator.choice([3, 4])), replace=False))))
    genes, proteins = [], []
    for index, role in enumerate(roles):
        genes.append(node(f"GENE:{role}{index}", "gene"))
        proteins.append(node(f"PROTEIN:{role}{index}", "protein"))
        edge(genes[-1], proteins[-1], "encodes")
    reaction_of: dict[tuple[int, int], int] = {}  # (enzyme index, compartment) -> reaction node
    slots: list[tuple[int, int, int]] = []  # (enzyme index, compartment, reaction node), one per catalysis edge
    for index, (role, compartments) in enumerate(zip(roles, compartments_of)):
        substrates = generator.choice(metabolites_per_compartment, int(generator.integers(1, 3)), replace=False)
        products = generator.choice(np.setdiff1d(np.arange(metabolites_per_compartment), substrates), int(generator.integers(1, 3)), replace=False)
        proton_role = None if role == "pump" or generator.random() >= proton_reaction_share else ("product" if generator.random() < 0.5 else "substrate")
        for k in compartments:
            reaction = node(f"REACTION:{role}{index}[{COMPARTMENTS[k]}]", "reaction")
            reaction_of[(index, k)] = reaction
            slots.append((index, k, reaction))
            edge(proteins[index], reaction, "catalyzed_by")
            for substrate in substrates:
                edge(metabolite[k][int(substrate)], reaction, "substrate_of")
            for product in products:
                edge(reaction, metabolite[k][int(product)], "product_of")
            if role == "pump":
                edge(reaction, int(protons[k]), "product_of", weight=PUMP_PROTON_WEIGHT)
            elif proton_role == "product":
                edge(reaction, int(protons[k]), "product_of")
            elif proton_role == "substrate":
                edge(int(protons[k]), reaction, "substrate_of")
    # isozymes: a one-compartment protein of its own whose only reaction is an existing enzyme's copy in that compartment
    candidates = [(index, k) for (index, k) in reaction_of if roles[index] == "enzyme"]
    isozyme_reactions = []
    for pair in range(isozyme_pairs):
        index, k = candidates[int(generator.integers(len(candidates)))]
        roles.append("isozyme")
        compartments_of.append((k,))
        genes.append(node(f"GENE:isozyme{len(roles) - 1}", "gene"))
        proteins.append(node(f"PROTEIN:isozyme{len(roles) - 1}", "protein"))
        edge(genes[-1], proteins[-1], "encodes")
        reaction = reaction_of[(index, k)]
        edge(proteins[-1], reaction, "catalyzed_by")
        slots.append((len(roles) - 1, k, reaction))
        isozyme_reactions.append(reaction)
    # transport between the cytosol and each organelle, uncatalysed and so unweighted
    for k in range(1, num_compartments):
        for direction in (0, 0, 1):
            which = int(generator.integers(metabolites_per_compartment))
            transport = node(f"TRANSPORT:{which}[c<->{COMPARTMENTS[k]}]{direction}", "reaction")
            source, target = (metabolite[0][which], metabolite[k][which]) if direction == 0 else (metabolite[k][which], metabolite[0][which])
            edge(source, transport, "substrate_of")
            edge(transport, target, "product_of")
    # transcription factors (not enzymes: no pH weight) and signalling between proteins, so that a protein's field moves
    # under perturbations of genes other than its own
    enzyme_genes = list(genes)
    factor_proteins = []
    for factor in range(transcription_factors):
        gene = node(f"GENE:factor{factor}", "gene")
        protein = node(f"PROTEIN:factor{factor}", "protein")
        edge(gene, protein, "encodes")
        genes.append(gene)
        factor_proteins.append(protein)
        for target in generator.choice(len(enzyme_genes), int(generator.integers(3, 6)), replace=False):
            edge(protein, enzyme_genes[int(target)], "regulates_transcription_of", sign=1.0 if generator.random() < 0.7 else -1.0)
    senders = factor_proteins + proteins
    for _ in range(signalling_edges):
        source = senders[int(generator.integers(len(senders)))]
        target = proteins[int(generator.integers(len(proteins)))]
        if source != target:
            relation = "activates" if generator.random() < 0.6 else "inhibits"
            edge(source, target, relation, sign=1.0 if relation == "activates" else -1.0)
    stated = {"source": np.array([row[0] for row in rows]), "target": np.array([row[1] for row in rows]),
              "relation": np.array([RELATIONS.index(row[2]) for row in rows]), "sign": np.array([row[3] for row in rows]),
              "weight": np.array([row[4] for row in rows])}
    entries = expand_entries(stated, protons)
    node_kind = np.array(kinds)
    catalysis = RELATIONS.index("catalyzed_by")
    catalysis_entry = []  # one catalysis entry per slot, matched by (protein node, reaction node)
    entry_key = {(int(s), int(t), int(r)): position for position, (s, t, r) in
                 enumerate(zip(entries["source"].tolist(), entries["target"].tolist(), entries["relation"].tolist()))}
    for index, _, reaction in slots:
        catalysis_entry.append(entry_key[(proteins[index], reaction, catalysis)])
    group = np.array([min(len({rest[k] for k in compartments}), 3) for compartments in compartments_of])
    reference_rest = np.array([float(np.mean([rest[k] for k in compartments])) for compartments in compartments_of])
    singles = [(gene, sign) for gene in genes for sign in (-1.0, 1.0)]
    perturbation_genes = np.full((len(singles) + combinations, 2), -1, dtype=np.int64)
    perturbation_signs = np.zeros((len(singles) + combinations, 2))
    for row, (gene, sign) in enumerate(singles):
        perturbation_genes[row, 0], perturbation_signs[row, 0] = gene, sign
    for row in range(len(singles), len(singles) + combinations):
        chosen = generator.choice(len(genes), 2, replace=False)
        perturbation_genes[row] = [genes[int(chosen[0])], genes[int(chosen[1])]]
        perturbation_signs[row] = generator.choice([-1.0, 1.0], 2)
    readable = np.flatnonzero(np.isin(node_kind, ["protein", "reaction", "metabolite"]))
    return World(seed=seed, node_names=names, node_kind=node_kind, rest=rest, stated=stated, entries=entries, proton_nodes=protons,
                 enzyme_node=np.array(proteins), enzyme_gene=np.array(genes[:len(proteins)]), enzyme_compartments=compartments_of,
                 enzyme_role=roles, group=group, reference_rest=reference_rest, catalysis_entry=np.array(catalysis_entry),
                 slot_protein=np.array([slot[0] for slot in slots]), slot_compartment=np.array([slot[1] for slot in slots]),
                 slot_reaction=np.array([slot[2] for slot in slots]), isozyme_reactions=isozyme_reactions, gene_nodes=np.array(genes),
                 perturbation_genes=perturbation_genes, perturbation_signs=perturbation_signs, readable_nodes=readable)


def expand_entries(stated: dict, non_propagating: np.ndarray) -> dict:
    """The encoder's expanded_adjacency_entries for these relations: the stated edges, a depletes_substrate entry
    (reaction -> substrate, sign -1, the parent's weight) per substrate_of edge, then every entry leaving a
    non-propagating node dropped."""
    substrate = stated["relation"] == RELATIONS.index("substrate_of")
    parent = np.concatenate([np.arange(len(stated["source"])), np.flatnonzero(substrate)])
    source = np.concatenate([stated["source"], stated["target"][substrate]])
    target = np.concatenate([stated["target"], stated["source"][substrate]])
    relation = np.concatenate([stated["relation"], np.full(int(substrate.sum()), RELATIONS.index(DEPLETION_RELATION))])
    sign = np.concatenate([stated["sign"], -np.ones(int(substrate.sum()))])
    weight = np.concatenate([stated["weight"], stated["weight"][substrate]])
    keep = ~np.isin(source, non_propagating)
    return {name: torch.as_tensor(values[keep]) for name, values in
            (("source", source), ("target", target), ("relation", relation), ("sign", sign), ("weight", weight), ("parent", parent))}


@dataclass
class Layout:
    """Dense incidence matrices of one world, so that every operation of the forward pass is a product (which keeps it
    differentiable in forward mode under vmap)."""
    num_nodes: int
    entry_target: torch.Tensor  # [N, E]
    entry_source: torch.Tensor  # [E, N]
    catalysis_target: torch.Tensor  # [N, Q]
    catalysis_source: torch.Tensor  # [Q, N]
    catalysis_mask: torch.Tensor  # [E] 1 on catalysis entries
    catalysis_index: torch.Tensor  # [Q] the entry index of each slot's catalysis edge, in slot order
    reaction_mean: torch.Tensor  # [N, Q] 1 / (catalysts of the reaction) on each slot's reaction row
    proton_select: torch.Tensor  # [K, N]
    slot_compartment: torch.Tensor  # [Q, K] one-hot
    slot_protein: torch.Tensor  # [Q, P] one-hot
    slot_rest: torch.Tensor  # [Q]


def layout_of(world: World) -> Layout:
    entries = world.entries
    num_nodes, num_entries = world.num_nodes, len(entries["source"])
    entry_target = torch.zeros(num_nodes, num_entries, dtype=DTYPE)
    entry_target[entries["target"], torch.arange(num_entries)] = 1.0
    entry_source = torch.zeros(num_entries, num_nodes, dtype=DTYPE)
    entry_source[torch.arange(num_entries), entries["source"]] = 1.0
    slots = torch.as_tensor(world.catalysis_entry)
    num_slots = len(slots)
    catalysis_mask = torch.zeros(num_entries, dtype=DTYPE)
    catalysis_mask[slots] = 1.0
    catalysts = np.bincount(world.slot_reaction, minlength=num_nodes)
    reaction_mean = torch.zeros(num_nodes, num_slots, dtype=DTYPE)
    reaction_mean[torch.as_tensor(world.slot_reaction), torch.arange(num_slots)] = torch.as_tensor(1.0 / catalysts[world.slot_reaction], dtype=DTYPE)
    proton_select = torch.zeros(len(world.proton_nodes), num_nodes, dtype=DTYPE)
    proton_select[torch.arange(len(world.proton_nodes)), torch.as_tensor(world.proton_nodes)] = 1.0
    slot_compartment = torch.nn.functional.one_hot(torch.as_tensor(world.slot_compartment), len(world.rest)).to(DTYPE)
    slot_protein = torch.nn.functional.one_hot(torch.as_tensor(world.slot_protein), len(world.enzyme_node)).to(DTYPE)
    return Layout(num_nodes, entry_target, entry_source, entry_target[:, slots], entry_source[slots], catalysis_mask, slots, reaction_mean,
                  proton_select, slot_compartment, slot_protein, torch.as_tensor(world.rest[world.slot_compartment], dtype=DTYPE))


def world_input(world: World) -> torch.Tensor:
    """u: [N, every perturbation], the perturbation's sign at each perturbed gene node (magnitude 1), built once."""
    if world.input_matrix is None:
        field = torch.zeros(world.num_nodes, world.num_perturbations, dtype=DTYPE)
        for column, (genes, signs) in enumerate(zip(world.perturbation_genes, world.perturbation_signs)):
            for gene, sign in zip(genes, signs):
                if gene >= 0:
                    field[int(gene), column] += float(sign)
        world.input_matrix = field
    return world.input_matrix


def entry_values(world: World, layout: Layout, gain: torch.Tensor, edge_multiplier: torch.Tensor | None, edge_gate: torch.Tensor | None) -> torch.Tensor:
    """[E] each entry's gain * multiplier * sign * share, the share being the entry's (gated) weight over the summed
    (gated) weight entering its target: the total_in_degree normalisation with decision 4.11's weights and 9.57's gates."""
    entries = world.entries
    weight = entries["weight"].to(DTYPE)
    if edge_gate is not None:
        weight = weight * edge_gate[entries["parent"]]
    divisor = layout.entry_target @ weight
    share = weight / (layout.entry_target.T @ divisor).clamp_min(torch.finfo(DTYPE).tiny)
    multiplier = 1.0 if edge_multiplier is None else edge_multiplier[entries["parent"]]
    return gain[entries["relation"]] * multiplier * entries["sign"].to(DTYPE) * share


def slot_weights(arm: Arm, layout: Layout, centre: torch.Tensor, width: torch.Tensor, shift: torch.Tensor | None,
                 slot_centre: torch.Tensor | None = None) -> torch.Tensor:
    """[Q, B] (or [Q, 1] with no shift) each slot's weight, exp(-((rest + d - c) / s) ** 2), divided by its value at d = 0
    when the arm normalises. shift is [K, B] in pH units."""
    c = layout.slot_protein @ centre if slot_centre is None else slot_centre
    s = layout.slot_protein @ width
    rest = layout.slot_rest
    d = torch.zeros(len(rest), 1, dtype=DTYPE) if shift is None else layout.slot_compartment @ shift
    offset = (rest - c)[:, None]
    if arm.normalised:  # w(d) / w(0) = exp(-(d^2 + 2 d (rest - c)) / s^2), the form that is 1 at rest
        return torch.exp(-(d ** 2 + 2.0 * d * offset) / s[:, None] ** 2)
    return torch.exp(-((offset + d) / s[:, None]) ** 2)


def ph_shift(layout: Layout, field: torch.Tensor, sensitivity: torch.Tensor) -> torch.Tensor:
    """[K, B] the encoder's shift: -log10(clamp(1 + sensitivity * proton deviation))."""
    fraction = sensitivity[:, None] * (layout.proton_select @ field)
    return -torch.log10(torch.clamp(1.0 + fraction, min=1.0 + SMALLEST_PROTON_FRACTION))


def prepare(world: World, layout: Layout, params: dict) -> dict:
    """The parts of a forward pass that do not depend on the centres and widths (the entries' values and the
    adjacency), for callers that hold the gains, multipliers and gates fixed and move only the pH parameters."""
    values = entry_values(world, layout, params["gain"], params.get("edge_multiplier"), params.get("edge_gate"))
    adjacency = (layout.entry_target * values[None, :]) @ layout.entry_source  # [N, N]
    catalysis_values = values * layout.catalysis_mask
    other = adjacency - (layout.entry_target * catalysis_values[None, :]) @ layout.entry_source
    return {"values": values, "adjacency": adjacency, "other": other, "post_loop_fields": {}}


def settle(world: World, layout: Layout, arm: Arm, params: dict, rows, steps: int | None = None, tolerance: float = FIT_TOLERANCE,
           max_iterations: int = MAX_ITERATIONS, prepared: dict | None = None) -> dict:
    """The settled, weighted field [N, B] of the perturbations in rows, with the iteration's convergence.

    params: centre [P], width [P], gain [R], sensitivity [K], and optionally edge_multiplier [stated], edge_gate
    [stated], slot_centre [Q] (a per-slot centre in place of the shared one; world B's planted null). Where the weight
    leaves the system linear the fixed point is an exact solve. Otherwise (inside the solve, deviation live) the damped
    iteration h <- (1 - damping) h + damping (messages(h, w(h)) + u) starts from the exact solve with every weight at
    d = 0 and either runs a fixed number of steps over every column (for forward-mode differentiation under vmap, which
    cannot follow a data-dependent stop) or stops each column once its relative change is below tolerance, updating
    only the columns still moving, to at most max_iterations. Returned with the field: converged [B] and
    column_iterations [B] (numpy; the step at which each column met the tolerance, max_iterations where it did not), and
    iterations, the largest of them."""
    rows = np.asarray(rows)
    u = world_input(world)[:, rows]
    prepared = prepare(world, layout, params) if prepared is None else prepared
    values, adjacency, other = prepared["values"], prepared["adjacency"], prepared["other"]
    identity = torch.eye(layout.num_nodes, dtype=DTYPE)
    live = arm.deviation == "live"
    centre, width, slot_centre = params["centre"], params["width"], params.get("slot_centre")
    report = {"iterations": 0, "converged": np.ones(len(rows), dtype=bool), "column_iterations": np.zeros(len(rows), dtype=np.int64)}
    if arm.placement == "post_loop":
        key = rows.tobytes()
        field = prepared["post_loop_fields"].get(key)
        if field is None:
            field = torch.linalg.solve(identity - adjacency, u)
            if not torch.is_grad_enabled() or not field.requires_grad:
                prepared["post_loop_fields"][key] = field
        shift = ph_shift(layout, field, params["sensitivity"]) if live else None
        weights = slot_weights(arm, layout, centre, width, shift, slot_centre)
        node_factor = 1.0 + layout.reaction_mean @ (weights - 1.0)  # [N, B or 1]: the catalysts' mean on catalysed reactions
        return {"field": node_factor * field, "settled": field, **report}
    catalysis = values[layout.catalysis_index]

    def step(state: torch.Tensor, inputs: torch.Tensor) -> torch.Tensor:
        return (1.0 - DAMPING) * state + DAMPING * undamped_map(arm, layout, prepared, params, state, inputs)

    resting = slot_weights(arm, layout, centre, width, None, slot_centre)  # [Q, 1], the weights at d = 0
    if arm.attach == "edge":
        resting_matrix = other + (layout.catalysis_target * (catalysis * resting[:, 0])[None, :]) @ layout.catalysis_source
    else:
        resting_matrix = (1.0 + layout.reaction_mean @ (resting - 1.0)) * adjacency
    field = torch.linalg.solve(identity - resting_matrix, u)  # exact where d = 0, the start of the iteration otherwise
    if not live:
        return {"field": field, "settled": field, **report}
    if steps is not None:
        for _ in range(steps):
            field = step(field, u)
        report.update(iterations=steps, column_iterations=np.full(len(rows), steps))
        return {"field": field, "settled": field, **report}
    active = torch.arange(len(rows))
    column_iterations = np.full(len(rows), max_iterations, dtype=np.int64)
    for iteration in range(1, max_iterations + 1):
        state = field[:, active]
        updated = step(state, u[:, active])
        change = torch.linalg.vector_norm(updated - state, dim=0) / torch.linalg.vector_norm(state, dim=0).clamp_min(1e-300)
        field = field.index_copy(1, active, updated)
        settled_now = (change < tolerance).detach().numpy()
        column_iterations[active.numpy()[settled_now]] = iteration
        active = active[torch.as_tensor(~settled_now)]
        if len(active) == 0:
            break
    converged = np.ones(len(rows), dtype=bool)
    converged[active.numpy()] = False
    report.update(iterations=int(column_iterations.max()), converged=converged, column_iterations=column_iterations)
    return {"field": field, "settled": field, **report}


def weighted_messages(arm: Arm, layout: Layout, prepared: dict, state: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
    """[N, B] the messages of one step inside the solve: the sum over relations of gain * share * source field, with
    each catalysis message scaled by its slot's weight (edge) or every message into a catalysed reaction by the mean of
    its catalysts' weights (node). weights is [Q, B] or [Q, 1]."""
    if arm.attach == "edge":
        carried = (prepared["values"][layout.catalysis_index][:, None] * weights) * (layout.catalysis_source @ state)
        return prepared["other"] @ state + layout.catalysis_target @ carried
    node_factor = 1.0 + layout.reaction_mean @ (weights - 1.0)
    return node_factor * (prepared["adjacency"] @ state)


def undamped_map(arm: Arm, layout: Layout, prepared: dict, params: dict, state: torch.Tensor, inputs: torch.Tensor) -> torch.Tensor:
    """G(h) = messages(h, w(h)) + u, the map whose fixed point the damped iteration of settle reaches (damping sets the
    path to it, not where it is)."""
    weights = slot_weights(arm, layout, params["centre"], params["width"], ph_shift(layout, state, params["sensitivity"]), params.get("slot_centre"))
    return weighted_messages(arm, layout, prepared, state, weights) + inputs


def implicit_output_jacobian(world: World, layout: Layout, arm: Arm, head: dict, params: dict, prepared: dict, rows, field: torch.Tensor
                             ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(dP/dc, dP/ds) each [B * S, P], and dP/dsensitivity [B * S, K], at a settled field of an arm iterated inside the
    solve, by the implicit function theorem: at h = G(h), dh/dtheta = (I - dG/dh)^-1 dG/dtheta, taken per perturbation
    (G acts on each perturbation's column alone) and carried through the head by forward-mode differentiation. field
    must be settled (every column of rows converged); the result is the derivative of the fixed point itself, which
    differentiating through a fixed number of damped steps approaches as the steps grow
    (tests/test_ph_optimum_planted_controls.py compares the two)."""
    rows = np.asarray(rows)
    inputs = world_input(world)[:, rows]
    centre, width, sensitivity = params["centre"], params["width"], params["sensitivity"]
    by_centre, by_width, by_sensitivity = torch.func.jacfwd(
        lambda c, s, k: undamped_map(arm, layout, prepared, {**params, "centre": c, "width": s, "sensitivity": k}, field, inputs),
        argnums=(0, 1, 2))(centre, width, sensitivity)  # [N, B, P], [N, B, P], [N, B, K]
    column = lambda state, column_input: undamped_map(arm, layout, prepared, params, state[:, None], column_input[:, None])[:, 0]  # noqa: E731
    by_state = torch.func.vmap(torch.func.jacfwd(column, argnums=0), in_dims=(1, 1))(field, inputs)  # [B, N, N]
    system = torch.eye(layout.num_nodes, dtype=DTYPE)[None] - by_state
    tangents = torch.linalg.solve(system, torch.cat([by_centre, by_width, by_sensitivity], dim=2).permute(1, 0, 2))  # [B, N, 2P + K]
    probability = lambda state: head_output(head, state)[0].reshape(-1)  # noqa: E731
    outputs = torch.func.vmap(lambda tangent: torch.func.jvp(probability, (field,), (tangent,))[1])(tangents.permute(2, 1, 0))  # [2P + K, B * S]
    num_proteins = centre.shape[0]
    return outputs[:num_proteins].T.numpy(), outputs[num_proteins:2 * num_proteins].T.numpy(), outputs[2 * num_proteins:].T.numpy()


def head_output(head: dict, field: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """(symptom probability [B, S], module activation [K, B]) of the one-channel noisy-OR head."""
    pooled = head["gate"] @ field  # [K, B]
    activation = torch.sigmoid(head["readout"][:, None] * pooled + head["bias"][:, None])
    link = torch.sigmoid(head["link_logit"])  # [K, S]
    leak = torch.sigmoid(head["leak_logit"])  # [S]
    log_none = torch.log1p(-leak)[None, :] + torch.log1p(-(activation.T[:, :, None] * link[None, :, :])).sum(dim=1)
    return 1.0 - torch.exp(log_none), activation


def untrained_head(world: World, modules: int, symptoms: int, seed: int) -> dict:
    """The head before training: every gate the expected hard concrete gate of the package's HardConcreteNodeGate as
    constructed (log-alpha -1 plus its default noise of 0.01, drawn under the seed), readouts drawn as the package draws
    them for one channel, biases 0, links and leaks at the package's initial logits. On one channel the gates are then
    nearly equal on every node, so the head reads little more than each module's sum of the field over all nodes; the
    package's head reads several channels through per-module readout weights, which this one-channel head cannot."""
    with torch.random.fork_rng():
        torch.manual_seed(seed + 5)
        gate = HardConcreteNodeGate(modules, world.num_nodes, initial_log_alpha=UNTRAINED_LOG_ALPHA).expected_gate().detach().to(DTYPE)
    generator = torch.Generator().manual_seed(seed + 7)
    return {"gate": gate,
            "readout": torch.randn(modules, generator=generator, dtype=DTYPE), "bias": torch.zeros(modules, dtype=DTYPE),
            "link_logit": torch.full((modules, symptoms), UNTRAINED_LINK_LOGIT, dtype=DTYPE),
            "leak_logit": torch.full((symptoms,), UNTRAINED_LEAK_LOGIT, dtype=DTYPE)}


def planted_head(world: World, layout: Layout, gain: torch.Tensor, modules: int = 6, symptoms: int = 8, support: int = 12, seed: int = 0,
                 edge_multiplier: torch.Tensor | None = None) -> dict:
    """The planted head: each module reads `support` proteins, reactions and metabolites with gates in (0.5, 0.95) and
    every other node at sigmoid(-6); its readout is scaled so that readout * pooled field has a standard deviation of 2
    over the world's perturbations on the unweighted field (of the planted world's edge multipliers too, where it has
    them: since the review of 7 December 2026 world B's readout is scaled on its own field, so that its labels are as
    strongly driven as world A's; only the readout's size depends on it); bias -1; each symptom
    linked at 0.85 to two modules and at 0.02 to the rest; leak 0.05."""
    generator = np.random.default_rng(seed + 11)
    gate_logit = np.full((modules, world.num_nodes), -6.0)
    for module in range(modules):
        chosen = generator.choice(world.readable_nodes, support, replace=False)
        gate_logit[module, chosen] = generator.uniform(0.0, 3.0, support)
    gate = torch.sigmoid(torch.as_tensor(gate_logit, dtype=DTYPE))
    base = settle(world, layout, ARMS[0], {"centre": torch.as_tensor(world.reference_rest, dtype=DTYPE),
                                           "width": torch.full((len(world.enzyme_node),), SEED_WIDTH, dtype=DTYPE), "gain": gain,
                                           "sensitivity": torch.zeros(len(world.rest), dtype=DTYPE), "edge_multiplier": edge_multiplier},
                  np.arange(world.num_perturbations))["settled"]
    pooled = gate @ base
    signs = torch.as_tensor(generator.choice([-1.0, 1.0], modules), dtype=DTYPE)
    readout = signs * 2.0 / pooled.std(dim=1).clamp_min(1e-12)
    link = np.full((modules, symptoms), 0.02)
    for symptom in range(symptoms):
        link[generator.choice(modules, 2, replace=False), symptom] = 0.85
    return {"gate_logit": torch.as_tensor(gate_logit, dtype=DTYPE), "gate": gate, "readout": readout, "bias": torch.full((modules,), -1.0, dtype=DTYPE),
            "link_logit": torch.logit(torch.as_tensor(link, dtype=DTYPE)), "leak_logit": torch.logit(torch.full((symptoms,), 0.05, dtype=DTYPE))}


def planted_gain() -> torch.Tensor:
    return torch.as_tensor([PLANTED_GAIN[name] for name in RELATIONS], dtype=DTYPE)


def live_sensitivity(world: World, layout: Layout, edge_multiplier: torch.Tensor | None = None) -> torch.Tensor:
    """[K] per compartment, the sensitivity that makes the largest |sensitivity * proton deviation| over the world's
    perturbations LARGEST_PROTON_FRACTION on the unweighted field of the planted gains, times edge_multiplier where a
    planted world has one (0 where nothing reaches the proton node). The same for every arm of a seed. Since the review
    of 7 December 2026 each planted world takes the sensitivity of its own field; before it world B used world A's, and
    its multipliers as then drawn (U(0.3, 1.0) without normalisation) shrank the proton deviations so that the largest
    fraction fell to 0.08-0.37 on world seeds 0-2 and the perturbations moving some compartment by 0.1 pH or more from
    59-93 to 8-26."""
    base = settle(world, layout, ARMS[0], {"centre": torch.as_tensor(world.reference_rest, dtype=DTYPE),
                                           "width": torch.full((len(world.enzyme_node),), SEED_WIDTH, dtype=DTYPE), "gain": planted_gain(),
                                           "sensitivity": torch.zeros(len(world.rest), dtype=DTYPE), "edge_multiplier": edge_multiplier},
                  np.arange(world.num_perturbations))["settled"]
    largest = (layout.proton_select @ base).abs().max(dim=1).values
    return torch.where(largest > 1e-15, LARGEST_PROTON_FRACTION / largest.clamp_min(1e-300), torch.zeros_like(largest))


def world_summary(world: World) -> dict:
    """Counts per group, isozymes, perturbations, and how far each compartment's pH moves under the live sensitivity."""
    layout = layout_of(world)
    sensitivity = live_sensitivity(world, layout)
    base = settle(world, layout, ARMS[0], {"centre": torch.as_tensor(world.reference_rest, dtype=DTYPE),
                                           "width": torch.full((len(world.enzyme_node),), SEED_WIDTH, dtype=DTYPE), "gain": planted_gain(),
                                           "sensitivity": sensitivity}, np.arange(world.num_perturbations))["settled"]
    shift = ph_shift(layout, base, sensitivity).numpy()  # [K, B]
    bins = {"below 1e-9 (numerically none)": lambda x: x < 1e-9, "[1e-9, 0.01)": lambda x: (x >= 1e-9) & (x < 0.01), "[0.01, 0.1)": lambda x: (x >= 0.01) & (x < 0.1),
            "[0.1, 0.5)": lambda x: (x >= 0.1) & (x < 0.5), ">= 0.5": lambda x: x >= 0.5}
    by_compartment = {}
    for k, letter in enumerate(COMPARTMENTS):
        magnitude = np.abs(shift[k])
        by_compartment[letter] = {"resting_ph": float(world.rest[k]), "sensitivity": float(sensitivity[k]),
                                  "perturbations_by_abs_shift_ph": {name: int(rule(magnitude).sum()) for name, rule in bins.items()},
                                  "largest_acidifying_shift": float(shift[k].min()), "largest_alkalinising_shift": float(shift[k].max())}
    moving_any = np.abs(shift).max(axis=0)
    kinds, counts = np.unique(world.node_kind, return_counts=True)
    return {"world_seed": world.seed, "nodes": {str(kind): int(count) for kind, count in zip(kinds, counts)},
            "stated_edges": int(len(world.stated["source"])), "propagating_entries": int(len(world.entries["source"])),
            "proteins_with_a_ph_weight": int(len(world.enzyme_node)),
            "proteins_by_group": {label: int((world.group == group).sum()) for group, label in ((1, "one"), (2, "two"), (3, "three_or_more"))},
            "proteins_by_role": {role: int(sum(r == role for r in world.enzyme_role)) for role in ("pump", "enzyme", "isozyme")},
            "catalysis_slots": int(len(world.catalysis_entry)), "isozyme_reactions": int(len(world.isozyme_reactions)),
            "perturbations": int(world.num_perturbations), "single_gene": int((world.perturbation_genes[:, 1] < 0).sum()),
            "two_gene": int((world.perturbation_genes[:, 1] >= 0).sum()),
            "perturbations_by_largest_abs_shift_ph_over_compartments": {name: int(rule(moving_any).sum()) for name, rule in bins.items()},
            "compartments": by_compartment}


# ---------------------------------------------------------------- control 2


def unit_columns(columns: np.ndarray) -> np.ndarray:
    """The nonzero columns (norm above ZERO_COLUMN) scaled to unit norm."""
    norms = np.linalg.norm(columns, axis=0)
    return columns[:, norms > ZERO_COLUMN] / norms[norms > ZERO_COLUMN]


def numerical_rank(columns: np.ndarray) -> tuple[int, float]:
    """(rank, smallest over largest singular value) of the nonzero columns scaled to unit norm."""
    kept = unit_columns(columns)
    if kept.shape[1] == 0:
        return 0, 0.0
    singular = np.linalg.svd(kept, compute_uv=False)
    ratio = float(singular[-1] / singular[0]) if kept.shape[1] == columns.shape[1] else 0.0
    return int((singular > RANK_TOLERANCE).sum()), ratio


def pair_singular_values(pair: np.ndarray) -> list[float]:
    """The two singular values of the pair's columns scaled to unit norm, largest first (a zero column counts as 0), so
    that the rank can be read at any tolerance (RANK_TOLERANCES), not only at RANK_TOLERANCE."""
    kept = unit_columns(pair)
    singular = np.linalg.svd(kept, compute_uv=False) if kept.shape[1] else np.zeros(0)
    return [float(value) for value in singular] + [0.0] * (pair.shape[1] - len(singular))


def residual_singular_values(pair: np.ndarray, span: np.ndarray) -> list[float]:
    """The singular values of the pair's unit-norm columns after the projection onto the span of span's columns is
    removed (the span taken to machine precision): each is how far a direction of the pair lies outside the span, so the
    pair lies inside the span at a tolerance when the largest is below it."""
    kept = unit_columns(pair)
    if kept.shape[1] == 0:
        return [0.0] * pair.shape[1]
    basis = unit_columns(span)
    if basis.shape[1]:
        left, singular, _ = np.linalg.svd(basis, full_matrices=False)
        left = left[:, singular > singular[0] * max(basis.shape) * np.finfo(float).eps]
        kept = kept - left @ (left.T @ kept)
    singular = np.linalg.svd(kept, compute_uv=False)
    return [float(value) for value in singular] + [0.0] * (pair.shape[1] - len(singular))


def centre_standard_errors(pair: np.ndarray, probability: np.ndarray, nuisance: np.ndarray, sensitivity: np.ndarray | None = None) -> dict:
    """The Cramer-Rao standard error of a protein's centre, in pH units, for one Bernoulli label per output (every read
    perturbation's every symptom) drawn from the probabilities the model predicts: label-blind, and free of any rank
    tolerance (Rothenberg 1971: local identifiability is a nonsingular information matrix; for a Bernoulli likelihood it
    needs predicted probabilities, not labels). With the width held at its value, with the width free, and with the
    width and the given head-gate columns free (the gates as nuisance parameters, item M1), and with those and the
    log-sensitivities of the protein's compartments free (item M2: the package learns them; here they are fixed). The information is
    J^T diag(1 / (P (1 - P))) J; the error with parameters free is one over the norm of the centre column's part that the
    free parameters' columns cannot reproduce, all columns weighted by 1 / sqrt(P (1 - P)). Infinite where that part is
    zero."""
    weight = 1.0 / np.sqrt(np.clip(probability * (1.0 - probability), 1e-12, None))
    centre = pair[:, 0] * weight

    def error_beyond(columns: np.ndarray) -> float:
        residual = centre
        basis = unit_columns(columns * weight[:, None]) if columns.shape[1] else columns
        if basis.shape[1]:
            residual = centre - basis @ np.linalg.lstsq(basis, centre, rcond=None)[0]
        norm = float(np.linalg.norm(residual))
        return 1.0 / norm if norm > 0.0 else math.inf

    errors = {"width_fixed": error_beyond(pair[:, :0]), "width_free": error_beyond(pair[:, 1:]),
              "width_and_gates_free": error_beyond(np.concatenate([pair[:, 1:], nuisance], axis=1))}
    if sensitivity is not None:
        errors["width_gates_and_sensitivities_free"] = error_beyond(np.concatenate([pair[:, 1:], nuisance, sensitivity], axis=1))
    return errors


def second_solution(rests: tuple[float, float], centre: float, width: float) -> tuple[float, float] | None:
    """For a protein at two resting values, the other (centre, width) whose static discounts exp(-((r_k - c)/s)^2) equal
    those of (centre, width) at both (section 2 of the Fable report: two resting values leave two solutions, the centre
    between the two values or outside them on the side of the smaller discount), or None where there is no other one
    (equal distances to the two values, or a centre at one of them)."""
    low, high = sorted(rests)
    a_low, a_high = abs(low - centre) / width, abs(high - centre) / width
    if low < centre < high:  # between: the other solution is outside, on the side of the smaller distance
        if abs(a_low - a_high) < 1e-12:
            return None
        other_width = (high - low) / abs(a_low - a_high)
        other_centre = low - a_low * other_width if a_low < a_high else high + a_high * other_width
    else:  # outside (or at one value): the other solution is between
        other_width = (high - low) / (a_low + a_high)
        other_centre = low + a_low * other_width
    if abs(other_centre - centre) < 1e-9 and abs(other_width - width) < 1e-9:
        return None
    return other_centre, other_width


def gate_columns(head: dict, field: torch.Tensor, probability: torch.Tensor, activation: torch.Tensor, nodes) -> np.ndarray:
    """[B * S, K * len(nodes)] the outputs' derivatives in the head gates of the given nodes, in closed form:
    dP_bs / dg_kn = (1 - P_bs) * link_ks / (1 - link_ks a_kb) * a_kb (1 - a_kb) * readout_k * field_nb."""
    link = torch.sigmoid(head["link_logit"])  # [K, S]
    a = activation.T  # [B, K]
    through_module = (1.0 - probability)[:, None, :] * link[None, :, :] / (1.0 - a[:, :, None] * link[None, :, :])  # [B, K, S]
    slope = a * (1.0 - a) * head["readout"][None, :]  # [B, K]
    columns = []
    for node in nodes:
        per_module = through_module * (slope * field[node][:, None])[:, :, None]  # [B, K, S]
        columns.append(per_module.permute(1, 0, 2).reshape(per_module.shape[1], -1).T)  # [B * S, K]
    return torch.cat(columns, dim=1).numpy()


def control2_configuration(world: World, layout: Layout, arm: Arm, head: dict, seed_offset: float, sensitivity: torch.Tensor) -> dict:
    """Every protein's control 2 readings at one seed, one arm and one head.

    The Jacobian is taken by forward-mode differentiation where the fixed point is an exact solve, and by the implicit
    function theorem where the solve is iterated (implicit_output_jacobian). There a perturbation whose iteration does
    not settle within CONTROL2_MAX_ITERATIONS at the seed is left out of every reading of the configuration (counted in
    unconverged_perturbations), and a mirror's output change is read over the perturbations that settle under the
    mirror too (the rest counted per protein). Beside the rank at RANK_TOLERANCE each protein carries the pair's two
    singular values and its part outside the gate span (pair_singular_values, pair_residual_beyond_gates*), so the
    readings can be taken at any tolerance, and the Cramer-Rao standard error of its centre (centre_standard_errors),
    which needs no tolerance. A mirror about a compartment whose rest is the centre itself is not tested (None); a
    protein at two resting values also carries the second solution of section 2 and its largest output change, where its
    width is inside the bounds (both added in the review of 7 December 2026)."""
    started = time.time()
    num_proteins = len(world.enzyme_node)
    centre0 = torch.as_tensor(world.reference_rest + seed_offset, dtype=DTYPE)
    width0 = torch.full((num_proteins,), SEED_WIDTH, dtype=DTYPE)
    params = {"gain": planted_gain(), "sensitivity": sensitivity if arm.deviation == "live" else torch.zeros_like(sensitivity)}
    prepared = prepare(world, layout, params)

    def outputs(centre, width, rows, steps=None, sensitivity_value=None):
        chosen = {**params, "centre": centre, "width": width, **({} if sensitivity_value is None else {"sensitivity": sensitivity_value})}
        settled = settle(world, layout, arm, chosen, rows, steps=steps, tolerance=JACOBIAN_TOLERANCE, max_iterations=CONTROL2_MAX_ITERATIONS,
                         prepared=prepared)
        probability, activation = head_output(head, settled["field"])
        return probability, activation, settled

    with torch.no_grad():
        everything = outputs(centre0, width0, np.arange(world.num_perturbations))[2]
    rows = np.flatnonzero(everything["converged"])
    iterated = arm.placement == "inside" and arm.deviation == "live"
    with torch.no_grad():
        probability, activation, settled = outputs(centre0, width0, rows)
    field = settled["field"]
    if iterated:
        jacobian_centre, jacobian_width, jacobian_sensitivity = implicit_output_jacobian(
            world, layout, arm, head, {**params, "centre": centre0, "width": width0}, prepared, rows, field)
    else:
        flat = lambda centre, width, sensitivity_value: outputs(centre, width, rows, sensitivity_value=sensitivity_value)[0].reshape(-1)  # noqa: E731
        jacobian_centre, jacobian_width, jacobian_sensitivity = (
            jacobian.numpy() for jacobian in torch.func.jacfwd(flat, argnums=(0, 1, 2))(centre0, width0, params["sensitivity"]))  # [B * S, P], [B * S, K]
    # in the log-sensitivity the package learns (log_ph_sensitivity), d/d log k = k d/dk: zero where the deviation is inert
    jacobian_log_sensitivity = jacobian_sensitivity * params["sensitivity"].numpy()[None, :]
    records = []
    for protein in range(num_proteins):
        nodes = sorted(set(world.slot_reaction[world.slot_protein == protein].tolist()))
        pair = np.stack([jacobian_centre[:, protein], jacobian_width[:, protein]], axis=1)
        gates = gate_columns(head, field, probability, activation, nodes)
        pair_rank, pair_ratio = numerical_rank(pair)
        gate_rank, _ = numerical_rank(gates)
        joint_rank, _ = numerical_rank(np.concatenate([pair, gates], axis=1))
        # the gates of the protein's own node beside those of its reactions: with the deviation inert, a weight on the
        # catalysis edge changes every field by a fixed vector times the protein's field, which the protein node's gates
        # span and its reactions' gates need not (the node-attached weight scales the reaction's own field instead)
        with_protein = np.concatenate([gates, gate_columns(head, field, probability, activation, [int(world.enzyme_node[protein])])], axis=1)
        with_protein_rank, _ = numerical_rank(with_protein)
        joint_with_protein_rank, _ = numerical_rank(np.concatenate([pair, with_protein], axis=1))
        mirror_changes, mirror_unconverged = [], 0

        def change_under(centre, width) -> float:
            nonlocal mirror_unconverged
            moved_probability, _, moved_settled = outputs(centre, width, rows)
            kept = torch.as_tensor(moved_settled["converged"])
            mirror_unconverged = max(mirror_unconverged, int((~kept).sum()))
            return float((moved_probability[kept] - probability[kept]).abs().max())

        with torch.no_grad():
            for k in world.enzyme_compartments[protein]:
                # a centre at this compartment's rest is its own mirror there: no mirror to test (None), rather than a
                # change of zero that would read as mirror-blind (before the review of 7 December 2026 it counted as 0)
                if abs(float(centre0[protein]) - float(world.rest[k])) < 1e-9:
                    mirror_changes.append(None)
                    continue
                mirrored = centre0.clone()
                mirrored[protein] = 2.0 * world.rest[k] - centre0[protein]
                mirror_changes.append(change_under(mirrored, width0))
            # the second solution of section 2 for a protein at two resting values, where its width is inside the bounds
            other, second_change = None, None
            if world.group[protein] == 2:
                other = second_solution(tuple(float(world.rest[k]) for k in world.enzyme_compartments[protein]), float(centre0[protein]), float(width0[protein]))
                if other is not None and WIDTH_LOW <= other[1] <= WIDTH_HIGH:
                    moved_centre, moved_width = centre0.clone(), width0.clone()
                    moved_centre[protein], moved_width[protein] = other
                    second_change = change_under(moved_centre, moved_width)
        tested = [change for change in mirror_changes if change is not None]
        per_perturbation = np.abs(jacobian_centre[:, protein]).reshape(len(rows), -1).max(axis=1)
        records.append({"protein": protein, "group": int(world.group[protein]), "role": world.enzyme_role[protein],
                        "compartments": [COMPARTMENTS[k] for k in world.enzyme_compartments[protein]],
                        "norm_centre": float(np.linalg.norm(pair[:, 0])), "norm_width": float(np.linalg.norm(pair[:, 1])),
                        "pair_rank": pair_rank, "pair_singular_ratio": pair_ratio, "pair_singular_values": pair_singular_values(pair),
                        "gate_rank": gate_rank, "pair_rank_beyond_gates": joint_rank - gate_rank,
                        "pair_rank_beyond_gates_with_protein_node": joint_with_protein_rank - with_protein_rank,
                        "pair_residual_beyond_gates": residual_singular_values(pair, gates),
                        "pair_residual_beyond_gates_with_protein_node": residual_singular_values(pair, with_protein),
                        "centre_standard_error": centre_standard_errors(
                            pair, probability.reshape(-1).numpy(), with_protein,
                            jacobian_log_sensitivity[:, sorted(set(world.enzyme_compartments[protein]))]),
                        "mirror_change": min(tested) if tested else None,
                        "mirror_change_by_compartment": mirror_changes, "mirror_unconverged_perturbations": mirror_unconverged,
                        "second_solution": None if other is None else {"centre": other[0], "width": other[1], "inside_width_bounds": bool(WIDTH_LOW <= other[1] <= WIDTH_HIGH)},
                        "second_solution_change": second_change,
                        **{f"perturbations_moved_above_{threshold:g}": int((per_perturbation > threshold).sum()) for threshold in MOVED_THRESHOLDS}})
    return {"arm": arm.name, "seed_offset": seed_offset, "perturbations_read": int(len(rows)), "iterations": int(everything["column_iterations"][rows].max()),
            "unconverged_perturbations": int(world.num_perturbations - len(rows)), "seconds": round(time.time() - started, 2), "proteins": records}


def control2_aggregate(records: list[dict]) -> dict:
    """By group: medians and shares of the control 2 readings. A protein with no mirror at the seed (its centre at the
    rest of each of its compartments) is not mirror-blind and is counted apart; the rank, the criterion's share and the
    gate span are also given at each of RANK_TOLERANCES, and the second solution (two resting values) beside the mirror."""
    out = {}
    for group, label in ((1, "one"), (2, "two"), (3, "three_or_more")):
        chosen = [record for record in records if record["group"] == group]
        if not chosen:
            continue
        pick = lambda key: np.array([np.nan if record.get(key) is None else record[key] for record in chosen], dtype=float)  # noqa: E731
        rank = pick("pair_rank")
        mirror = pick("mirror_change")
        mirror_blind = mirror < MIRROR_BLIND  # nan (no mirror at this seed) is not blind
        second = pick("second_solution_change")
        second_blind = second < MIRROR_BLIND
        entry = {"proteins": len(chosen), "median_norm_centre": float(np.median(pick("norm_centre"))),
                 "median_norm_width": float(np.median(pick("norm_width"))),
                 "share_pair_rank_0": float(np.mean(rank == 0)), "share_pair_rank_1": float(np.mean(rank == 1)),
                 "share_pair_rank_2": float(np.mean(rank == 2)), "median_pair_singular_ratio": float(np.median(pick("pair_singular_ratio"))),
                 "share_mirror_blind": float(np.mean(mirror_blind)),
                 "median_mirror_change": float(np.nanmedian(mirror)) if np.isfinite(mirror).any() else None,
                 "proteins_without_a_mirror": int(np.isnan(mirror).sum()),
                 "share_rank_at_most_1_or_mirror_blind": float(np.mean((rank <= 1) | mirror_blind)),
                 "share_pair_inside_gate_span": float(np.mean(pick("pair_rank_beyond_gates") == 0)),
                 "share_pair_inside_gate_span_with_protein_node": float(np.mean(pick("pair_rank_beyond_gates_with_protein_node") == 0)),
                 "second_solutions_inside_bounds": int(np.isfinite(second).sum()), "second_solutions_output_blind": int(second_blind.sum()),
                 **{f"median_perturbations_moved_above_{threshold:g}": float(np.median(pick(f"perturbations_moved_above_{threshold:g}")))
                    for threshold in MOVED_THRESHOLDS}}
        if all("pair_singular_values" in record for record in chosen):
            smaller = np.array([record["pair_singular_values"][1] for record in chosen])
            residual = np.array([max(record["pair_residual_beyond_gates_with_protein_node"]) for record in chosen])
            for tolerance in RANK_TOLERANCES:
                at_most_one = smaller <= tolerance
                entry[f"share_rank_at_most_1_at_{tolerance:g}"] = float(np.mean(at_most_one))
                entry[f"share_rank_at_most_1_or_mirror_blind_at_{tolerance:g}"] = float(np.mean(at_most_one | mirror_blind))
                entry[f"share_rank_at_most_1_or_mirror_or_second_solution_blind_at_{tolerance:g}"] = float(np.mean(at_most_one | mirror_blind | second_blind))
                entry[f"share_pair_inside_gate_span_with_protein_node_at_{tolerance:g}"] = float(np.mean(residual <= tolerance))
            for kind in STANDARD_ERROR_KINDS:
                entry[f"median_centre_standard_error_{kind}"] = float(np.median([record["centre_standard_error"][kind] for record in chosen]))
        out[label] = entry
    return out


def control2_world_head(task: dict) -> list[dict]:
    """Control 2 for one world seed and one head over the task's arms and seed offsets (one process's share)."""
    torch.set_num_threads(task.get("threads", 1))
    world = make_world(task["world_seed"], **task.get("world_size", {}))
    layout = layout_of(world)
    sensitivity = live_sensitivity(world, layout)
    head = untrained_head(world, 6, 8, task["world_seed"]) if task["head"] == "untrained" else planted_head(world, layout, planted_gain(), seed=task["world_seed"])
    results = []
    for name in task["arms"]:
        for offset in task["seed_offsets"]:
            configuration = control2_configuration(world, layout, ARM_BY_NAME[name], head, offset, sensitivity)
            configuration.update({"world_seed": task["world_seed"], "head": task["head"], "by_group": control2_aggregate(configuration["proteins"])})
            results.append(configuration)
            print(f"control 2: world {task['world_seed']} head {task['head']} {name} seed {offset:+g}: {configuration['seconds']} s", flush=True)
    return results


def run_control2(world_seeds, heads=("untrained", "planted"), seed_offsets=(0.0, 1.0, -1.0), arms=ARMS, world_size: dict | None = None,
                 jobs: int = 1, parts_directory: Path | None = None) -> dict:
    """Control 2 for every world seed, head, arm and seed offset, one process per (world seed, head) when jobs > 1;
    world_size passes make_world's sizes (tests use a smaller world). With parts_directory each (world seed, head) part
    is written there as part_<seed>_<head>.json when it finishes, so that a run stopped part-way keeps what it did."""
    tasks = [{"world_seed": seed, "head": head, "arms": [arm.name for arm in arms], "seed_offsets": list(seed_offsets), "world_size": dict(world_size or {})}
             for seed in world_seeds for head in heads]
    parts = []

    def keep(part: list[dict]) -> None:
        parts.append(part)
        if parts_directory is not None and part:
            parts_directory.mkdir(parents=True, exist_ok=True)
            (parts_directory / f"part_{part[0]['world_seed']}_{part[0]['head']}.json").write_text(json.dumps(part, default=float) + "\n")

    if jobs > 1:
        with multiprocessing.get_context("spawn").Pool(jobs) as pool:
            for part in pool.imap_unordered(control2_world_head, tasks):
                keep(part)
    else:
        for task in tasks:
            keep(control2_world_head(task))
    order = {(task["world_seed"], task["head"]): index for index, task in enumerate(tasks)}
    parts.sort(key=lambda part: order[(part[0]["world_seed"], part[0]["head"])] if part else -1)
    return {"control": 2, "configurations": [configuration for part in parts for configuration in part]}


# ---------------------------------------------------------------- control 3


def bernoulli_cross_entropy(probability: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
    probability = probability.clamp(1e-12, 1.0 - 1e-12)
    return -(target * torch.log(probability) + (1.0 - target) * torch.log1p(-probability)).mean()


def planted_world(world: World, layout: Layout, kind: str, seed: int) -> dict:
    """The planted truth of world A, B or B_clean (see the module docstring): centres, widths, per-slot centres,
    edge multipliers."""
    generator = np.random.default_rng(seed + 101)
    num_proteins = len(world.enzyme_node)
    if kind == "A":
        side = generator.choice([-1.0, 1.0], num_proteins)
        centre = world.reference_rest + side * generator.uniform(0.5, 1.5, num_proteins)
        width = generator.uniform(0.8, 2.6, num_proteins)
        return {"centre": torch.as_tensor(centre, dtype=DTYPE), "width": torch.as_tensor(width, dtype=DTYPE), "slot_centre": None, "edge_multiplier": None}
    multiplier = None
    if kind == "B":
        # edge-by-edge gain differences inside a relation: each draw divided by the mean of its relation's draws, so that
        # no relation's level changes (the relation gains carry the level). Before the review of 7 December 2026 the draws
        # were used as drawn, which lowered every relation's level by about 0.65 as well; with the fit handed world B's
        # own sensitivity and head scale, the fit's unmultiplied start field then reached a proton fraction of 5.5 to 10
        # and left 29 to 56 of 240 perturbations unsettled within FIT_MAX_ITERATIONS
        drawn = generator.uniform(0.3, 1.0, len(world.stated["source"]))
        relation = np.asarray(world.stated["relation"])
        means = {r: drawn[relation == r].mean() for r in np.unique(relation)}
        multiplier = torch.as_tensor(drawn / np.array([means[r] for r in relation]), dtype=DTYPE)
    return {"centre": torch.as_tensor(world.reference_rest, dtype=DTYPE), "width": torch.full((num_proteins,), SEED_WIDTH, dtype=DTYPE),
            "slot_centre": layout.slot_rest.clone(), "edge_multiplier": multiplier}


def control3_run(task: dict) -> dict:
    """One fit: task holds world_seed, world (A, B or B_clean), arm, labels (bernoulli or expected), head_gate (fixed or
    free), edge_gates (off or on), steps, learning rates and the held-out share. See the module docstring for the fixed
    training set with rejected steps and the common held-out set."""
    torch.set_num_threads(1)
    started = time.time()
    arm = ARM_BY_NAME[task["arm"]]
    world = make_world(task["world_seed"], **task.get("world_size", {}))
    layout = layout_of(world)
    truth = planted_world(world, layout, task["world"], task["world_seed"])
    head = planted_head(world, layout, planted_gain(), seed=task["world_seed"], edge_multiplier=truth["edge_multiplier"])
    sensitivity = live_sensitivity(world, layout, truth["edge_multiplier"]) if arm.deviation == "live" else torch.zeros(len(world.rest), dtype=DTYPE)
    truth_params = {"centre": truth["centre"], "width": truth["width"], "gain": planted_gain(), "sensitivity": sensitivity,
                    "slot_centre": truth["slot_centre"], "edge_multiplier": truth["edge_multiplier"]}
    with torch.no_grad():
        planted = settle(world, layout, arm, truth_params, np.arange(world.num_perturbations), tolerance=PLANTED_TOLERANCE)
        planted_probability, _ = head_output(head, planted["field"])  # [B, S]
    # a perturbation whose planted steady state the iteration does not reach has no label; it is left out and counted
    rows = np.random.default_rng(task["world_seed"] + 1).permutation(world.num_perturbations)
    rows = rows[planted["converged"][rows]]
    held_out_count = int(round(task["held_out_share"] * len(rows)))
    held_out_rows, train_rows = rows[:held_out_count], rows[held_out_count:]
    if task["labels"] == "expected":
        targets = planted_probability.clone()
    else:
        targets = torch.bernoulli(planted_probability, generator=torch.Generator().manual_seed(task["world_seed"] + 3))
    num_proteins = len(world.enzyme_node)
    start_side = np.random.default_rng(task["world_seed"] + 202).choice([-1.0, 1.0], num_proteins)
    centre = torch.as_tensor(world.reference_rest + 0.05 * start_side, dtype=DTYPE).requires_grad_(True)
    width_logit = logit_of_width(torch.full((num_proteins,), SEED_WIDTH, dtype=DTYPE)).clone().requires_grad_(True)
    gain_logit = torch.logit(planted_gain() / CONTRACTION).clone().requires_grad_(True)
    groups = [{"params": [centre, width_logit], "lr": task["learning_rate"]}, {"params": [gain_logit], "lr": task["gain_learning_rate"]}]
    gate_logit = None
    if task["head_gate"] == "free":
        gate_logit = head["gate_logit"].clone().requires_grad_(True)
        groups.append({"params": [gate_logit], "lr": task["learning_rate"]})
    edge_gate_logit = None
    if task["edge_gates"] == "on":
        edge_gate_logit = torch.zeros(len(world.stated["source"]), dtype=DTYPE, requires_grad=True)  # 0.5 everywhere: every share as ungated
        groups.append({"params": [edge_gate_logit], "lr": task["learning_rate"]})
    optimiser = torch.optim.Adam(groups)
    # full-batch Adam at a fixed rate went on oscillating in a trial fit (the training loss rose between steps 300 and
    # 1000), so the rate falls along a cosine to a hundredth of its start over the fit's steps
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(optimiser, T_max=max(1, task["steps"]), eta_min=0.01 * task["learning_rate"])

    def current(centre_value=None):
        params = {"centre": centre if centre_value is None else centre_value, "width": width_from_logit(width_logit),
                  "gain": CONTRACTION * torch.sigmoid(gain_logit), "sensitivity": sensitivity}
        if edge_gate_logit is not None:
            params["edge_gate"] = torch.sigmoid(edge_gate_logit)
        fitted_head = head if gate_logit is None else {**head, "gate": torch.sigmoid(gate_logit)}
        return params, fitted_head

    def probabilities_on(rows_, centre_value=None):
        """(symptom probabilities [len(rows_), S], whether each perturbation's iteration settled within
        FIT_MAX_ITERATIONS) under the current parameters, or with every centre at centre_value."""
        params, fitted_head = current(centre_value)
        settled = settle(world, layout, arm, params, rows_, tolerance=FIT_TOLERANCE, max_iterations=FIT_MAX_ITERATIONS)
        return head_output(fitted_head, settled["field"])[0], settled

    def snapshot():
        return [tensor.detach().clone() for tensor in trained], copy.deepcopy(optimiser.state_dict())

    def restore(saved):
        with torch.no_grad():
            for tensor, value in zip(trained, saved[0]):
                tensor.copy_(value)
        optimiser.load_state_dict(saved[1])

    # Every labelled training perturbation is in every step's loss, one that has not settled within FIT_MAX_ITERATIONS
    # at its last iterate, as the package's encoder loop returns its last state (the unsettled are counted). A step after
    # which the loss is not finite is rejected: the parameters and the optimiser's state go back to before it and it is
    # taken again at half the rate, the rate doubling back towards the schedule's after each accepted step
    # (rejected_steps counts the rejections). Before the review of 7 December 2026 an unsettled perturbation was left out
    # of that step's loss instead, so the loss was taken over a set the parameters chose, and a fit could end with every
    # perturbation left out and its parameters non-finite. Where everything settles (every exact solve) the steps are those
    # of a plain fit, unchanged. (Rejecting steps that left a perturbation unsettled was tried in the review and dropped:
    # it froze fits on perturbations that settled in just over FIT_MAX_ITERATIONS, an iteration budget and not a failure.)
    trained = [tensor for group in groups for tensor in group["params"]]
    train_targets = targets[torch.as_tensor(train_rows)]
    train_unsettled_at_start, train_unsettled_at_end = None, 0
    largest_unconverged, largest_iterations, rejected_steps, rate_factor = 0, 0, 0, 1.0
    accepted = None
    history = []
    for step in range(task["steps"]):
        probability, settled = probabilities_on(train_rows)
        unsettled = int((~settled["converged"]).sum())
        train_unsettled_at_start = unsettled if train_unsettled_at_start is None else train_unsettled_at_start
        largest_unconverged = max(largest_unconverged, unsettled)
        largest_iterations = max(largest_iterations, settled["iterations"])
        loss = bernoulli_cross_entropy(probability, train_targets)
        if not bool(torch.isfinite(loss)):
            if accepted is None:  # nothing to go back to: the start itself fails, and the fit ends there
                break
            restore(accepted)
            rejected_steps += 1
            rate_factor *= 0.5
            schedule.step()
            continue
        accepted = snapshot()
        if rejected_steps:  # back towards the scheduled rate after an accepted step, so that a run of rejections does not freeze the fit
            rate_factor = min(1.0, 2.0 * rate_factor)
        optimiser.zero_grad(set_to_none=True)
        loss.backward()
        scheduled = [group["lr"] for group in optimiser.param_groups]
        for group in optimiser.param_groups:
            group["lr"] = group["lr"] * rate_factor
        optimiser.step()
        for group, rate in zip(optimiser.param_groups, scheduled):
            group["lr"] = rate
        schedule.step()
        if step % max(1, task["steps"] // 10) == 0 or step == task["steps"] - 1:
            history.append({"step": step, "train_loss": float(loss.detach()), "train_unsettled": unsettled})
    with torch.no_grad():
        probability, settled = probabilities_on(train_rows)
        if accepted is not None and not bool(torch.isfinite(bernoulli_cross_entropy(probability, train_targets))):
            restore(accepted)  # the last step is checked like every other
            rejected_steps += 1
            probability, settled = probabilities_on(train_rows)
        train_loss = float(bernoulli_cross_entropy(probability, train_targets))
        train_unsettled_at_end = int((~settled["converged"]).sum())
        # held-out losses of the fitted model, the planted model and the fitted model with every centre at r_p (M4), each
        # over every held-out perturbation (an unsettled one at its last iterate, counted); before the review of 7
        # December 2026 the fitted and at-rest losses left out their unsettled perturbations, so the three compared
        # different sets. The losses over the perturbations settled under all three are kept beside them.
        fitted_probability, fitted_settled = probabilities_on(held_out_rows)
        at_rest_probability, at_rest_settled = probabilities_on(held_out_rows, torch.as_tensor(world.reference_rest, dtype=DTYPE))
        held_out_targets = targets[torch.as_tensor(held_out_rows)]
        held_out_planted = planted_probability[torch.as_tensor(held_out_rows)]
        held_out = float(bernoulli_cross_entropy(fitted_probability, held_out_targets))
        held_out_at_rest = float(bernoulli_cross_entropy(at_rest_probability, held_out_targets))
        truth_held_out = float(bernoulli_cross_entropy(held_out_planted, held_out_targets))
        common = torch.as_tensor(fitted_settled["converged"] & at_rest_settled["converged"])
        settled_losses = {name: float(bernoulli_cross_entropy(values[common], held_out_targets[common])) if bool(common.any()) else math.nan
                          for name, values in (("fitted", fitted_probability), ("planted", held_out_planted), ("centres_at_rest", at_rest_probability))}
        fitted_centre = centre.detach().numpy()
        fitted_width = width_from_logit(width_logit).detach().numpy()
    slots = recovery_by_slot(world, truth, fitted_centre, fitted_width)
    return {**{key: task[key] for key in ("world_seed", "world", "arm", "labels", "head_gate", "edge_gates", "steps")},
            "train_loss": train_loss, "held_out_loss": held_out, "held_out_loss_centres_at_rest": held_out_at_rest,
            "held_out_loss_change_centres_at_rest": held_out_at_rest - held_out, "held_out_loss_planted_model": truth_held_out,
            "planted_unconverged_perturbations": int((~planted["converged"]).sum()), "train_perturbations": int(len(train_rows)),
            "held_out_perturbations": int(len(held_out_rows)),
            "held_out_unconverged_fitted": int((~fitted_settled["converged"]).sum()),
            "held_out_unconverged_centres_at_rest": int((~at_rest_settled["converged"]).sum()),
            "held_out_settled_under_all": int(common.sum()), "held_out_losses_over_settled_under_all": settled_losses,
            "train_unsettled_at_start": train_unsettled_at_start or 0, "train_unsettled_at_end": train_unsettled_at_end, "rejected_steps": rejected_steps,
            "largest_unconverged_perturbations": largest_unconverged, "largest_iterations": largest_iterations, "history": history,
            "proteins": [{"protein": protein, "group": int(world.group[protein]), "role": world.enzyme_role[protein],
                          "reference_rest": float(world.reference_rest[protein]), "planted_centre": float(truth["centre"][protein]),
                          "planted_width": float(truth["width"][protein]), "fitted_centre": float(fitted_centre[protein]),
                          "fitted_width": float(fitted_width[protein])} for protein in range(num_proteins)],
            "slots": slots, "fitted_gain": (CONTRACTION * torch.sigmoid(gain_logit)).detach().numpy().tolist(),
            "fitted_edge_gate": None if edge_gate_logit is None else torch.sigmoid(edge_gate_logit).detach().numpy().tolist(),
            "fitted_head_gate_logit": None if gate_logit is None else gate_logit.detach().numpy().tolist(),
            "seconds": round(time.time() - started, 2)}


def recovery_by_slot(world: World, truth: dict, fitted_centre: np.ndarray, fitted_width: np.ndarray) -> list[dict]:
    """Per (protein, compartment): planted and fitted offset from that compartment's rest, slope 2(c - r)/s^2 and static
    discount exp(-((r - c)/s)^2). In world B the planted centre of a slot is its compartment's rest (slot_centre)."""
    records = []
    planted_slot_centre = None if truth["slot_centre"] is None else truth["slot_centre"].numpy()
    for slot, (protein, k) in enumerate(zip(world.slot_protein, world.slot_compartment)):
        rest = float(world.rest[k])
        planted_c = float(truth["centre"][protein]) if planted_slot_centre is None else float(planted_slot_centre[slot])
        planted_s = float(truth["width"][protein])
        c, s = float(fitted_centre[protein]), float(fitted_width[protein])
        records.append({"protein": int(protein), "compartment": COMPARTMENTS[k], "group": int(world.group[protein]),
                        "planted_offset": planted_c - rest, "fitted_offset": c - rest,
                        "planted_slope": 2.0 * (planted_c - rest) / planted_s ** 2, "fitted_slope": 2.0 * (c - rest) / s ** 2,
                        "planted_discount": math.exp(-((rest - planted_c) / planted_s) ** 2), "fitted_discount": math.exp(-((rest - c) / s) ** 2)})
    return records


def control3_aggregate(run: dict) -> dict:
    """By group: side-of-rest accuracy, centre, width, slope and discount errors (world A) or drift (world B)."""
    out = {}
    for group, label in ((1, "one"), (2, "two"), (3, "three_or_more")):
        slots = [slot for slot in run["slots"] if slot["group"] == group]
        proteins = [protein for protein in run["proteins"] if protein["group"] == group]
        if not slots:
            continue
        planted_offset = np.array([slot["planted_offset"] for slot in slots])
        fitted_offset = np.array([slot["fitted_offset"] for slot in slots])
        # per protein, |c - r_p|: for a protein in several compartments no shared centre sits at every rest, so the per-slot
        # offset above has a floor set by the spread of its resting values (an unmoved start reads 0.72 on these worlds);
        # the distance from r_p, where every fit starts, has none (added in the review of 7 December 2026)
        fitted_from_reference = np.array([p["fitted_centre"] - p["reference_rest"] for p in proteins])
        planted_from_reference = np.array([p["planted_centre"] - p["reference_rest"] for p in proteins])
        entry = {"proteins": len(proteins), "slots": len(slots),
                 "median_abs_fitted_offset_from_rest": float(np.median(np.abs(fitted_offset))),
                 "median_abs_planted_offset_from_rest": float(np.median(np.abs(planted_offset))),
                 "median_abs_fitted_offset_from_reference": float(np.median(np.abs(fitted_from_reference))),
                 "median_abs_planted_offset_from_reference": float(np.median(np.abs(planted_from_reference)))}
        if run["world"] == "A":
            sided = np.abs(planted_offset) > 1e-9
            read = sided & np.isfinite(fitted_offset)  # a fit that ended non-finite has no side (not a wrong one)
            entry.update({
                "side_of_rest_accuracy": float(np.mean(np.sign(fitted_offset[read]) == np.sign(planted_offset[read]))) if read.any() else None,
                "median_abs_centre_error": float(np.median([abs(p["fitted_centre"] - p["planted_centre"]) for p in proteins])),
                "median_abs_width_error": float(np.median([abs(p["fitted_width"] - p["planted_width"]) for p in proteins])),
                "median_abs_slope_error": float(np.median([abs(slot["fitted_slope"] - slot["planted_slope"]) for slot in slots])),
                "slope_correlation": correlation([slot["planted_slope"] for slot in slots], [slot["fitted_slope"] for slot in slots]),
                "median_abs_discount_error": float(np.median([abs(slot["fitted_discount"] - slot["planted_discount"]) for slot in slots])),
                "centre_offset_correlation": correlation([p["planted_centre"] - p["reference_rest"] for p in proteins],
                                                         [p["fitted_centre"] - p["reference_rest"] for p in proteins])})
        out[label] = entry
    return out


def correlation(first, second) -> float | None:
    first, second = np.asarray(first, dtype=float), np.asarray(second, dtype=float)
    if len(first) < 3 or first.std() == 0 or second.std() == 0:
        return None
    return float(np.corrcoef(first, second)[0, 1])


def control3_tasks(world_seeds, steps: int, learning_rate: float, gain_learning_rate: float, held_out_share: float, arms=ARMS,
                   expected_labels: bool = True, world_size: dict | None = None) -> list[dict]:
    """World A with the head gate fixed and free (and, with expected_labels, fixed and free on the planted
    probabilities); world B with edge gates off and on (and, with expected_labels, both on the planted probabilities);
    B_clean with edge gates off."""
    base = {"steps": steps, "learning_rate": learning_rate, "gain_learning_rate": gain_learning_rate, "held_out_share": held_out_share,
            "world_size": dict(world_size or {})}
    tasks = []
    for world_seed in world_seeds:
        for arm in arms:
            common = {**base, "world_seed": world_seed, "arm": arm.name}
            tasks.append({**common, "world": "A", "labels": "bernoulli", "head_gate": "fixed", "edge_gates": "off"})
            tasks.append({**common, "world": "A", "labels": "bernoulli", "head_gate": "free", "edge_gates": "off"})
            if expected_labels:
                tasks.append({**common, "world": "A", "labels": "expected", "head_gate": "fixed", "edge_gates": "off"})
                # the head gate free on the planted probabilities: item M1 (can the gates take the static discount?) without
                # the overfitting that the Bernoulli fit with every gate free and no penalty shows (review, 7 December 2026)
                tasks.append({**common, "world": "A", "labels": "expected", "head_gate": "free", "edge_gates": "off"})
            tasks.append({**common, "world": "B", "labels": "bernoulli", "head_gate": "fixed", "edge_gates": "off"})
            tasks.append({**common, "world": "B", "labels": "bernoulli", "head_gate": "fixed", "edge_gates": "on"})
            tasks.append({**common, "world": "B_clean", "labels": "bernoulli", "head_gate": "fixed", "edge_gates": "off"})
            if expected_labels:
                # the edge gates, free and unpenalised, fit the labels' noise as the head gates do (with them on, the training
                # loss falls below the fit's with them off and the held-out loss rises above it), so world B's drift is also
                # read on its planted probabilities, with the gates off and on (review, 7 December 2026)
                tasks.append({**common, "world": "B", "labels": "expected", "head_gate": "fixed", "edge_gates": "off"})
                tasks.append({**common, "world": "B", "labels": "expected", "head_gate": "fixed", "edge_gates": "on"})
    return tasks


CONTROL3_KEY = ("world_seed", "world", "arm", "labels", "head_gate", "edge_gates")


def control3_part_name(task: dict) -> str:
    return "run_" + "_".join(str(task[key]).replace("/", "-") for key in CONTROL3_KEY) + ".json"


def run_control3(tasks: list[dict], jobs: int = 1, parts_directory: Path | None = None) -> dict:
    """Every fit of tasks, one process per fit when jobs > 1. With parts_directory each fit is written there when it
    finishes (with the code version that ran it), and a fit already there is read back instead of being run again, so
    that a run stopped part-way loses only the fits in progress."""
    results, pending = [], []
    for task in tasks:
        saved = None if parts_directory is None else parts_directory / control3_part_name(task)
        if saved is not None and saved.exists():
            results.append(json.loads(saved.read_text()))
        else:
            pending.append(task)
    version = code_version()

    def keep(run: dict) -> None:
        run["by_group"] = control3_aggregate(run)
        run["code_version"] = version
        results.append(run)
        if parts_directory is not None:
            parts_directory.mkdir(parents=True, exist_ok=True)
            (parts_directory / control3_part_name(run)).write_text(json.dumps(run, default=float) + "\n")
        print(f"control 3: world {run['world_seed']} {run['world']} {run['arm']} {run['labels']} head gate {run['head_gate']} "
              f"edge gates {run['edge_gates']}: {run['seconds']} s", flush=True)

    if jobs > 1 and pending:
        with multiprocessing.get_context("spawn").Pool(jobs) as pool:
            for run in pool.imap_unordered(control3_run, pending):
                keep(run)
    else:
        for task in pending:
            keep(control3_run(task))
    order = {tuple(task[key] for key in CONTROL3_KEY): index for index, task in enumerate(tasks)}
    results.sort(key=lambda run: order[tuple(run[key] for key in CONTROL3_KEY)])
    return {"control": 3, "runs": results}


# ---------------------------------------------------------------- reporting


def code_version() -> str:
    try:
        commit = subprocess.run(["git", "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], capture_output=True, text=True, check=True).stdout.strip()
        return commit + ("-dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def summarise(paths: list[Path]) -> str:
    """Markdown tables of a control 2 and a control 3 result file: means over world seeds of the by-group readings."""
    lines = []
    for path in paths:
        data = json.loads(Path(path).read_text())
        lines.append(f"<!-- {path}: code {data.get('code_version')}, run {data.get('run_date')} -->")
        if data["control"] == 2:
            lines += summarise_control2(data)
        else:
            lines += summarise_control3(data)
    return "\n".join(lines)


def mean_over_seeds(values):
    values = [value for value in values if value is not None]
    return float(np.mean(values)) if values else None


def number(value, digits: int = 3) -> str:
    if value is None:
        return "-"
    if isinstance(value, float) and math.isinf(value):
        return "inf"
    if value == 0 or 1e-3 <= abs(value) < 1e4:
        return f"{value:.{digits}f}"
    return f"{value:.1e}"


def summarise_control2(data: dict) -> list[str]:
    lines = []
    configurations = data["configurations"]
    for head in dict.fromkeys(configuration["head"] for configuration in configurations):
        for offset in dict.fromkeys(configuration["seed_offset"] for configuration in configurations):
            lines += ["", f"Control 2, {head} head, seed c = r_p {offset:+g}, s = 1.5 (means over world seeds "
                      f"{sorted({c['world_seed'] for c in configurations})})", "",
                      "| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind "
                      "| median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein "
                      "| median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |",
                      "|" + "---|" * 16]
            for arm in ARMS:
                chosen = [c for c in configurations if c["head"] == head and c["seed_offset"] == offset and c["arm"] == arm.name]
                if not chosen:
                    continue
                for label in ("one", "two", "three_or_more"):
                    rows = [c["by_group"][label] for c in chosen if label in c["by_group"]]
                    get = lambda key: mean_over_seeds([row[key] for row in rows])  # noqa: E731
                    lines.append(f"| {arm.name} | {label} | {number(get('proteins'), 1)} | {number(get('median_norm_centre'))} | {number(get('median_norm_width'))} "
                                 f"| {number(get('share_pair_rank_0'), 2)} | {number(get('share_pair_rank_1'), 2)} | {number(get('share_pair_rank_2'), 2)} "
                                 f"| {number(get('median_pair_singular_ratio'))} | {number(get('share_mirror_blind'), 2)} | {number(get('median_mirror_change'))} "
                                 f"| {number(get('share_rank_at_most_1_or_mirror_blind'), 2)} | {number(get('share_pair_inside_gate_span'), 2)} "
                                 f"/ {number(get('share_pair_inside_gate_span_with_protein_node'), 2)} "
                                 f"| {number(get('median_perturbations_moved_above_1e-06'), 1)} / {number(get('median_perturbations_moved_above_0.0001'), 1)} "
                                 f"| {max(c['unconverged_perturbations'] for c in chosen)} | {number(mean_over_seeds([c['seconds'] for c in chosen]), 1)} |")
            lines += control2_tolerance_table(configurations, head, offset)
    return lines


def control2_tolerance_table(configurations: list[dict], head: str, offset: float) -> list[str]:
    """The readings that do not hang on RANK_TOLERANCE (added in the review of 7 December 2026): the rank, the
    criterion's share and the gate span at each of RANK_TOLERANCES, the centre's Cramer-Rao standard error, the proteins
    with no mirror at the seed, and the second solution of proteins at two resting values. Empty for result files
    written before these readings existed."""
    chosen_all = [c for c in configurations if c["head"] == head and c["seed_offset"] == offset]
    if not any("share_rank_at_most_1_at_1e-07" in group for c in chosen_all for group in c["by_group"].values()):
        return []
    tolerances = " / ".join(f"{tolerance:g}" for tolerance in RANK_TOLERANCES)
    lines = ["", f"Control 2, {head} head, seed c = r_p {offset:+g}: readings at the tolerances {tolerances}, and the centre's standard error "
             f"(means over world seeds {sorted({c['world_seed'] for c in chosen_all})})", "",
             f"| arm | group | rank <= 1 at {tolerances} | rank <= 1 or mirror-blind at {tolerances} "
             f"| rank <= 1, mirror- or second-solution-blind at {tolerances} | pair inside gate span (reactions and protein) at {tolerances} "
             "| median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) "
             "| proteins with no mirror at this seed "
             "| second solutions inside the width bounds / of them output-blind |",
             "|" + "---|" * 9]
    for arm in ARMS:
        chosen = [c for c in chosen_all if c["arm"] == arm.name]
        if not chosen:
            continue
        for label in ("one", "two", "three_or_more"):
            rows = [c["by_group"][label] for c in chosen if label in c["by_group"]]
            get = lambda key: mean_over_seeds([row.get(key) for row in rows])  # noqa: E731
            at = lambda key: " / ".join(number(get(f"{key}_at_{tolerance:g}"), 2) for tolerance in RANK_TOLERANCES)  # noqa: E731
            errors = " / ".join(number(get(f"median_centre_standard_error_{kind}"), 2) for kind in STANDARD_ERROR_KINDS)
            total = lambda key: sum(row.get(key, 0) for row in rows)  # noqa: E731
            lines.append(f"| {arm.name} | {label} | {at('share_rank_at_most_1')} | {at('share_rank_at_most_1_or_mirror_blind')} "
                         f"| {at('share_rank_at_most_1_or_mirror_or_second_solution_blind')} | {at('share_pair_inside_gate_span_with_protein_node')} "
                         f"| {errors} | {total('proteins_without_a_mirror')} | {total('second_solutions_inside_bounds')} / {total('second_solutions_output_blind')} |")
    return lines


def finite_fit(run: dict) -> bool:
    """Whether a control 3 fit ended with every fitted centre and width and its held-out loss finite."""
    values = [protein["fitted_centre"] for protein in run["proteins"]] + [protein["fitted_width"] for protein in run["proteins"]] + [run["held_out_loss"]]
    return bool(np.isfinite(values).all())


def summarise_control3(data: dict) -> list[str]:
    """Markdown tables of a control 3 result file. Each run's by-group readings are recomputed with control3_aggregate
    as it now stands, so that a correction to the reading applies to fits already made. Columns added in the review of 7
    December 2026 (training loss at the start, from the first history entry, and at the end; unsettled counts; rejected
    steps; and the per-protein distance from r_p) read "-" for result files written before them. Every held-out loss is
    over the same held-out perturbations since that review. World B has a drift table for each kind of labels and a
    table of losses per fit (world_b_drift_table, world_b_loss_table)."""
    lines = []
    runs = [{**run, "by_group": control3_aggregate(run)} for run in data["runs"]]
    seeds = sorted({run["world_seed"] for run in runs})
    world_a = [("A", "bernoulli", "fixed", "off"), ("A", "bernoulli", "free", "off"), ("A", "expected", "fixed", "off"), ("A", "expected", "free", "off")]
    for world, labels, head_gate, edge_gates in world_a:
        chosen_all = [run for run in runs if (run["world"], run["labels"], run["head_gate"], run["edge_gates"]) == (world, labels, head_gate, edge_gates)]
        if not chosen_all:
            continue
        lines += ["", f"Control 3, world A, {labels} labels, head gate {head_gate} (means over world seeds {seeds})", "",
                  "| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | median abs c - r_p planted / fitted "
                  "| centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error "
                  "| training loss: start / end | held-out loss: fitted | planted | centres set to rest (M4) | held-out unsettled under the fit / with centres at r_p (most) "
                  "| training unsettled at the start / at the end (most) | rejected steps (most) | non-finite fits | seconds |",
                  "|" + "---|" * 20]
        for arm in ARMS:
            chosen = [run for run in chosen_all if run["arm"] == arm.name]
            if not chosen:
                continue
            for label in ("one", "two", "three_or_more"):
                rows = [run["by_group"][label] for run in chosen if label in run["by_group"]]
                get = lambda key: mean_over_seeds([row.get(key) for row in rows])  # noqa: E731
                runs_mean = lambda key, digits=4: number(mean_over_seeds([run.get(key) for run in chosen]), digits)  # noqa: E731
                most = lambda key: "-" if any(key not in run for run in chosen) else str(max(run[key] for run in chosen))  # noqa: E731
                lines.append(f"| {arm.name} | {label} | {number(get('side_of_rest_accuracy'), 2)} | {number(get('median_abs_planted_offset_from_rest'))} "
                             f"| {number(get('median_abs_fitted_offset_from_rest'))} "
                             f"| {number(get('median_abs_planted_offset_from_reference'))} / {number(get('median_abs_fitted_offset_from_reference'))} "
                             f"| {number(get('centre_offset_correlation'), 2)} "
                             f"| {number(get('median_abs_width_error'))} | {number(get('median_abs_slope_error'))} | {number(get('slope_correlation'), 2)} "
                             f"| {number(get('median_abs_discount_error'))} "
                             f"| {number(mean_over_seeds([run['history'][0]['train_loss'] if run.get('history') else None for run in chosen]), 4)} / {runs_mean('train_loss')} "
                             f"| {runs_mean('held_out_loss')} | {runs_mean('held_out_loss_planted_model')} | {runs_mean('held_out_loss_centres_at_rest')} "
                             f"| {most('held_out_unconverged_fitted')} / {most('held_out_unconverged_centres_at_rest')} "
                             f"| {most('train_unsettled_at_start')} / {most('train_unsettled_at_end')} | {most('rejected_steps')} "
                             f"| {sum(not finite_fit(run) for run in chosen)} of {len(chosen)} | {runs_mean('seconds', 1)} |")
    lines += world_b_drift_table(runs, "bernoulli", seeds) + world_b_drift_table(runs, "expected", seeds) + world_b_loss_table(runs, seeds)
    return lines


def world_b_drift_table(runs: list[dict], labels: str, seeds: list) -> list[str]:
    """World B's drift for one kind of labels: median |fitted centre - compartment rest| over (protein, compartment) slots
    and median |fitted c - r_p| over proteins, with edge gates off and on (and, on Bernoulli labels, in B clean), beside
    world A's fitted and planted values on the same labels with the head gate fixed. Before the review of 7 December 2026
    world B had Bernoulli labels only, this table did not select by labels, and its header wrote |c - r_p| with the
    table's own column separators."""
    variants = [("B", "off"), ("B", "on")] + ([("B_clean", "off")] if labels == "bernoulli" else [])
    names = {("B", "off"): "B off", ("B", "on"): "B on", ("B_clean", "off"): "B clean"}
    if not any(run["world"] in ("B", "B_clean") and run["labels"] == labels for run in runs):
        return []
    heading = " / ".join(names[variant] for variant in variants)
    lines = ["", f"Control 3, world B (null), {labels} labels: median |fitted centre - compartment rest| over (protein, compartment) slots, and median "
             f"|fitted c - r_p| over proteins (means over world seeds {seeds}); world A's fitted and planted values ({labels} labels, head gate fixed) "
             "beside them", "",
             f"| arm | group | {' | '.join(names[variant] for variant in variants)} | A fitted | A planted | median abs c - r_p: {heading} "
             f"| median abs c - r_p: A fitted / A planted | rejected steps (most: {heading}) | non-finite fits ({heading}) | seconds ({heading}) |",
             "|" + "---|" * (len(variants) + 9)]
    for arm in ARMS:
        for label in ("one", "two", "three_or_more"):
            cells, from_reference, seconds, non_finite, rejected = [], [], [], [], []
            for world, edge_gates in variants:
                chosen = [run for run in runs if run["arm"] == arm.name and (run["world"], run["labels"], run["edge_gates"]) == (world, labels, edge_gates)]
                cells.append(mean_over_seeds([run["by_group"][label]["median_abs_fitted_offset_from_rest"] for run in chosen if label in run["by_group"]]))
                from_reference.append(mean_over_seeds([run["by_group"][label].get("median_abs_fitted_offset_from_reference") for run in chosen if label in run["by_group"]]))
                seconds.append(mean_over_seeds([run["seconds"] for run in chosen]))
                non_finite.append(f"{sum(not finite_fit(run) for run in chosen)} of {len(chosen)}")
                rejected.append("-" if not chosen or any("rejected_steps" not in run for run in chosen) else str(max(run["rejected_steps"] for run in chosen)))
            chosen_a = [run for run in runs if run["arm"] == arm.name and (run["world"], run["labels"], run["head_gate"]) == ("A", labels, "fixed")]
            a_value = lambda key: mean_over_seeds([run["by_group"][label].get(key) for run in chosen_a if label in run["by_group"]])  # noqa: E731
            if all(cell is None for cell in cells):
                continue
            lines.append(f"| {arm.name} | {label} | {' | '.join(number(cell) for cell in cells)} "
                         f"| {number(a_value('median_abs_fitted_offset_from_rest'))} | {number(a_value('median_abs_planted_offset_from_rest'))} "
                         f"| {' / '.join(number(value) for value in from_reference)} "
                         f"| {number(a_value('median_abs_fitted_offset_from_reference'))} / {number(a_value('median_abs_planted_offset_from_reference'))} "
                         f"| {' / '.join(rejected)} | {' / '.join(non_finite)} | {' / '.join(number(value, 1) for value in seconds)} |")
    return lines


def world_b_loss_table(runs: list[dict], seeds: list) -> list[str]:
    """World B's losses per arm and fit (added in the review of 7 December 2026): the training loss at the start and the
    end and the held-out loss of the fitted and the planted model, so that a free switch's fit to the labels' noise
    (training loss falling while the held-out loss rises) can be read beside the drift."""
    variants = [("B", "bernoulli", "off"), ("B", "bernoulli", "on"), ("B_clean", "bernoulli", "off"), ("B", "expected", "off"), ("B", "expected", "on")]
    if not any(run["world"] in ("B", "B_clean") for run in runs):
        return []
    lines = ["", f"Control 3, world B: losses per fit (means over world seeds {seeds}; finite fits only)", "",
             "| arm | world | labels | edge gates | training loss: start / end | held-out loss: fitted | planted | held-out unsettled under the fit (most) "
             "| training unsettled at the start / at the end (most) |",
             "|" + "---|" * 9]
    for arm in ARMS:
        for world, labels, edge_gates in variants:
            chosen = [run for run in runs if run["arm"] == arm.name and (run["world"], run["labels"], run["edge_gates"]) == (world, labels, edge_gates)]
            kept = [run for run in chosen if finite_fit(run)]
            if not chosen:
                continue
            mean = lambda key: number(mean_over_seeds([run.get(key) for run in kept]), 4)  # noqa: E731
            most = lambda key: "-" if any(key not in run for run in chosen) else str(max(run[key] for run in chosen))  # noqa: E731
            start = number(mean_over_seeds([run["history"][0]["train_loss"] if run.get("history") else None for run in kept]), 4)
            lines.append(f"| {arm.name} | {world} | {labels} | {edge_gates} | {start} / {mean('train_loss')} | {mean('held_out_loss')} "
                         f"| {mean('held_out_loss_planted_model')} | {most('held_out_unconverged_fitted')} "
                         f"| {most('train_unsettled_at_start')} / {most('train_unsettled_at_end')} |")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    world_parser = commands.add_parser("world", help="describe a planted world")
    world_parser.add_argument("--world-seed", type=int, default=0)
    control2_parser = commands.add_parser("control2", help="output Jacobian and mirror check (no fit)")
    control2_parser.add_argument("--world-seeds", type=int, nargs="+", default=[0])
    control2_parser.add_argument("--heads", nargs="+", default=["untrained", "planted"], choices=["untrained", "planted"])
    control2_parser.add_argument("--arms", nargs="+", default=[arm.name for arm in ARMS], choices=[arm.name for arm in ARMS])
    control2_parser.add_argument("--jobs", type=int, default=1, help="processes, one per (world seed, head)")
    control2_parser.add_argument("--output", type=Path, default=None)
    control3_parser = commands.add_parser("control3", help="planted recovery with a null world (fits)")
    control3_parser.add_argument("--world-seeds", type=int, nargs="+", default=[0, 1, 2])
    control3_parser.add_argument("--arms", nargs="+", default=[arm.name for arm in ARMS], choices=[arm.name for arm in ARMS])
    control3_parser.add_argument("--steps", type=int, default=300)
    control3_parser.add_argument("--learning-rate", type=float, default=0.05)
    control3_parser.add_argument("--gain-learning-rate", type=float, default=0.02)
    control3_parser.add_argument("--held-out-share", type=float, default=0.25)
    control3_parser.add_argument("--no-expected-labels", action="store_true", help="skip world A fitted on the planted probabilities")
    control3_parser.add_argument("--jobs", type=int, default=1)
    control3_parser.add_argument("--output", type=Path, default=None)
    for command_parser in (world_parser, control2_parser, control3_parser):
        command_parser.add_argument("--threads", type=int, default=1,
                                    help="torch threads per process (the matrices are small, and on a shared machine more threads ran slower)")
    summarise_parser = commands.add_parser("summarise", help="markdown tables of result files")
    summarise_parser.add_argument("paths", type=Path, nargs="+")
    arguments = parser.parse_args()
    if getattr(arguments, "threads", None):
        torch.set_num_threads(arguments.threads)
    if arguments.command == "summarise":
        print(summarise(arguments.paths))
        return
    started = time.time()
    header = {"code_version": code_version(), "run_date": time.strftime("%Y-%m-%d %H:%M:%S %Z")}
    if arguments.command == "world":
        result = {**header, **world_summary(make_world(arguments.world_seed))}
    elif arguments.command == "control2":
        result = {**header, "worlds": [world_summary(make_world(seed)) for seed in arguments.world_seeds],
                  **run_control2(arguments.world_seeds, heads=arguments.heads, arms=[ARM_BY_NAME[name] for name in arguments.arms], jobs=arguments.jobs,
                                 parts_directory=None if arguments.output is None else arguments.output.with_suffix(".parts"))}
    else:
        tasks = control3_tasks(arguments.world_seeds, arguments.steps, arguments.learning_rate, arguments.gain_learning_rate, arguments.held_out_share,
                               arms=[ARM_BY_NAME[name] for name in arguments.arms], expected_labels=not arguments.no_expected_labels)
        result = {**header, "worlds": [world_summary(make_world(seed)) for seed in arguments.world_seeds],
                  **run_control3(tasks, arguments.jobs, parts_directory=None if arguments.output is None else arguments.output.with_suffix(".parts"))}
    result["seconds"] = round(time.time() - started, 1)
    text = json.dumps(result, indent=1, default=float)
    if getattr(arguments, "output", None) is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(text + "\n")
    else:
        print(text)


if __name__ == "__main__":
    main()
