"""Linear-response encoder: a time-invariant, signed state space over the graph (design section 5.2, route 1).

The message passing encoder (relational_message_passing_encoder.py) emulates time badly for a chronic perturbation:
under its original per_layer_dense parameterisation each of its L layers has its own weights, so the "dynamics"
change from step to step (amendment item 8 has since registered one bounded layer shared by every round); the
perturbation is only the initial state, so its signal is a transient rather than a sustained input; with a fixed
number of rounds the difference field is exactly zero more than L edges from the perturbed nodes (two on the default
configuration of the time, which on the metabolic layer reaches an enzyme's reactions and their direct products and
stops); and edges only run substrate -> reaction -> product, so a blocked reaction cannot raise its substrate.

This encoder treats the field as the steady-state response of a linear system to a sustained input, the reading that
metabolic control analysis gives a small enzyme-level change (Kacser and Burns 1973; Heinrich and Rapoport 1974):

    h(t + 1) = sum_r gain_r * (S_r h(t)) + u

where u carries the perturbation at its nodes at every step, S_r is the signed, normalised adjacency of relation r
(under total_in_degree, this class's default and amendment item 28 as first registered, entry [destination, source]
= sign of the edge / the destination's in-degree summed over every relation; the registered normalisation is
forward_cone, decision 9.16, which counts only the edges the seed can reach; NORMALISATIONS lists the others) and gain_r is a
learned per-channel gain. The same transition applies at every step, and the field is its fixed point
h = sum_r gain_r * (S_r h) + u, found from rest by the root-finder of decision 9.157 (Anderson mixing forward, implicit
differentiation backward; models/root_finder.py and "Running to a fixed point" below), which on 2 December 2026
replaced repeating the step until the state stopped changing. The round is undamped (the owner, 7 December 2026: "i
don't want damping any more"); a damping parameter in (0, 1], h(t + 1) = (1 - damping) h(t) + damping (sum_r gain_r
(S_r h(t)) + u), is kept for a transient reading and defaults to 1, which is no damping, and never moves the fixed point.
Gains of relations whose edges carry a biological sign are positive, so the sign comes from the graph; relations without a sign (binds) get a
gain of either sign. Under secondary_coupling_gain "capped_by_primary" (decision 9.80, option (a); on by default since 11 December 2026,
decision 9.172;
where it applies: SECONDARY_COUPLING_GAINS) the couples_secondary gain is the couples_primary gain times
sigmoid(theta), so it is at most the primary gain and below the same bound. Under total_in_degree each unsigned row of sum_r |S_r| sums to one; under the original
in_degree normalisation each node averages within each relation feeding it and then across those relations (entry =
sign / (in-degree under r * number of relations feeding the node)). Either way every row of sum_r |S_r| sums to at most one;
gains are bounded by contraction < 1, so the transition is a contraction in the max norm, the fixed point is unique and
the iteration converges to it from any start.
(Bounding gains by contraction / R instead shrank the signal by about 0.2 per step, so changes six edges away were
of order 1e-9.)

Currency metabolites (water, protons, ATP, NAD(P)H and the like, flagged in the graph) receive the response but do
not pass it on: through them every reaction would reach every other in two steps, which is the hub problem of design
assumption A9 in another form. Carrier edges (cofactor_edges, mechanistic_pathway_learning/graph/cofactor_edges.py:
biopterins, quinones, folate carriers, transamination pairs and the like) can be given relations of their own,
cosubstrate_of (carrier -> reaction, supply) and coproduct_of (reaction -> carrier), whose gains are learned apart from
those of main substrates and products, and carriers get no depletion edge. A carrier pool is recycled (tetrahydrobiopterin
used by PAH is regenerated through PCBD1 and QDPR), so one consumer slowing down barely moves the pool, and the depletion
edge made a PAH loss raise tetrahydrobiopterin and through it tyrosine hydroxylase flux, L-dopa and dopamine, the
opposite of phenylketonuria. A synthesis defect does drain the pool, so the supply edges stay: dropping carrier edges
altogether left a GCH1 loss lowering tetrahydrobiopterin with nothing downstream able to see it, and 14 slice genes with
30 positive pairs make or recycle carriers (GCH1, PTS, SPR, QDPR, PCBD1, MTHFR, MTRR, SLC46A1, COQ2, COQ5, COQ7,
ALDH7A1, SLC19A3, HLCS). Untrained on the slice, with only the depletion edge dropped, a PAH loss raises phenylalanine
and lowers tyrosine, L-dopa and dopamine; a GCH1 loss lowers tetrahydrobiopterin, L-dopa and serotonin (dopamine still
rises, through a route not yet traced); an MTHFR loss raises homocysteine and lowers methionine. Carrier gains start low
(logit offset -3) and are learned.

The stoichiometric reading needs edges the graph does not store: a reaction's flux change depletes its substrates,
so every substrate_of edge (metabolite -> reaction) gets a reverse edge reaction -> metabolite with sign -1 under its
own relation, depletes_substrate. With catalyzed_by (gene -> reaction, +1), product_of (reaction -> metabolite, +1)
and substrate_of (metabolite -> reaction, +1, mass action), a loss of function at an enzyme lowers its reactions'
flux and its products and raises its substrates, and both changes travel on to the reactions that use them. The
in-degree normalisation reads isozymes as partial redundancy (losing one of k catalysts removes 1/k of the input) and
buffers metabolites with many producers. Transcriptional edges keep their own sign (CollecTRI activation +1,
repression -1), which the message passing encoder's single unsigned relation dropped.

The response propagates on a few channels (propagation_channels, default 4), each with its own per-relation gains,
so the channels settle at different time scales; a linear map then expands them to the node_state_dim channels the
heads read. Propagating all node_state_dim channels was memory-bound: each step wrote and reread a
[relations, nodes, batch, channels] tensor (about 200 MB on the metabolic slice at batch 16 and 32 channels), 19
seconds per batch forward and backward on one core.

The response decays steeply with distance under in-degree averaging (on the slice, the change at L-dopa is about 1e-5
of the change at the perturbed gene and at dopamine about 1e-8), so a linear readout sees little beyond the first few
edges. response_scale "signed_log" maps each channel through sign(h) * log(1 + |h| / s_c) with a learned scale s_c
(starting at 1e-4), which keeps the sign and the order of magnitude and makes distant changes readable; it is odd, so
it changes no channel's sign (a gain-versus-loss mirror is not a property the model is held to: it was withdrawn on
13 October 2026, preregistration item 22a). response_scale "linear" leaves the response as it is.

Cell classes enter as channels (cell_class_weights, [N, K] in [0, 1], from
mechanistic_pathway_learning/graph/brain_expression_weights.py): with them the response propagates on K groups of
channels_per_cell_class channels over the same adjacency. **How the weights enter depends on
class_weight_rule, whose default is `limiting_step`, not `product`.** Under `product` each node's new state, input
included, is multiplied by its weight w_k at every step, h_k(t + 1) = w_k * (messages + u) under the default of no
damping (with a damping d set, (1 - d) * h_k(t) + d * w_k * (messages + u)); a node a class does not express then
neither holds nor passes that class's response, and the per-class diagonal scaling by weights at most one keeps the
contraction. Under the default `limiting_step` the weights do not enter the loop at all - node_weight is forced to
None - and the settled state is multiplied once, after the loop, by the bottleneck of the route that reached each
node. A node a class does not express then still holds nothing of that class's response, but it does PASS it: a
message routed through such a node reaches the far side credited at the wide route's ceiling. **This paragraph
described the `product` rule alone until 26 December 2026**, after `limiting_step` became the default, so it stated
as the behaviour something the default does not do. extracellular_pool_nodes makes chosen nodes (extracellular metabolites)
one pool shared by the classes in shared_pool_classes: after each step their state is the mean over those classes, so
a transmitter released in one class reaches every other. With an all-ones class among the K, the original propagation
is one of the channel groups. The readout expands the K * channels_per_cell_class channels to node_state_dim as before.

The system is linear in the input, so the unperturbed response is zero and the field is a difference field by
construction: no base state, and no node identity, enters it. Node kinds enter only through an output gate,
field = (h W_expand) * sigmoid(node_features W + b), which lets a pooled readout tell where the response landed
without adding anything where it did not. With node descriptors among the features, descriptor_treatment
(mechanistic_pathway_learning/models/descriptor_treatments.py) decides how they enter the gate: plain (one map of all the
columns), seed_masked (at each perturbation's perturbed nodes, where the response is largest, the gate reads the
structural columns only) or zero_init_slow (a separate descriptor map in the gate's logit that starts at zero and
trains at its own learning rate).

Entry nodes (entry_node_mask; a drug node, mechanistic_pathway_learning/graph/drug_entry_nodes.py) exist only in the
perturbation seeded on them: the response of an entry node that is not a seed is held at zero at every step. The edges
of entry_relation_names (a drug's mechanism edges) are kept out of the normalised adjacency and added on their own,

    message into target = sign * weight * gain_entry * h_source

with one positive gain per channel for each entry relation. Left in the adjacency they would be divided by the
target's in-degree under the relation, which is the number of study drugs sharing the target, and they would add one
to the number of relations feeding the target, which divides every other relation's message there for every
perturbation, gene knockouts included (docs/generated/drug_entry_nodes_measured.md). An entry node with no incoming edge holds
its own input at every step, so its mechanism edges deliver a sustained input sign * weight * gain_entry * u to its
targets: the same input a seed on the target delivers, scaled per channel by the gain and one step later.
"""
from __future__ import annotations

import math
import warnings

import torch
from torch import Tensor, nn

from mechanistic_pathway_learning.models.edge_gates import EdgeGates, GateLayout, flip_effect_estimates, sparse_layout, sparse_values_product
from mechanistic_pathway_learning.models.root_finder import AdjointSettings, anderson_by_column, attach_implicit_gradient, settle_ratio, settled_by_node
from mechanistic_pathway_learning.models.descriptor_treatments import (
    check_descriptor_treatment,
    features_without_descriptors,
    seed_unit_mask,
)

SUBSTRATE_RELATION = "substrate_of"
PRODUCT_RELATION = "product_of"
DEPLETES_SUBSTRATE_RELATION = "depletes_substrate"
COSUBSTRATE_RELATION = "cosubstrate_of"
COPRODUCT_RELATION = "coproduct_of"
# The relations whose stated stoichiometric coefficient is a yield and not a cost, so that a bottleneck entry of one
# keeps demand 1 whatever the graph states: registered rule `stoichiometric_demand_yield_relations`. product_of by
# decision 9.65 (the owner's ruling of 14 December 2026, an erratum to amendment item 32b), and coproduct_of, the
# relation this encoder gives a carrier's product_of edge, by decision 9.189 (24 December 2026). On both the source is
# the reaction, which the step does not consume. A consumer edge is charged as item 20 registers: substrate_of and,
# since decision 9.189, cosubstrate_of, the relation a carrier's substrate_of edge has here.
RELATIONS_WHOSE_STATED_COEFFICIENT_IS_A_YIELD = (PRODUCT_RELATION, COPRODUCT_RELATION)
# A reversible reaction's net rate falls when its product rises (preregistration item 27; the owner, 13 October 2026:
# "I don't want to accept a perturbation not being able to reverse the reaction"). Linearised mass action gives
# dv = k_f dS - k_r dP: the product drives the net rate backwards, so a perturbation that accumulates the product
# makes the rate deviation negative and the reaction runs in reverse against its baseline - raising the substrate
# and lowering the product. That is reversal by perturbation, and it is linear: it needs one derived edge per
# product of a reversible reaction, product -> reaction at sign -1, and no gate on the state. An irreversible
# reaction gets none, because a thermodynamically irreversible step is insensitive to its product (k_r near 0).
#
# This replaces the mirror pair the graph build used to write for every reversible reaction (substrate_of and
# product_of in both directions at +1), which made the reaction receive +1 from its product instead of -1 and gave
# every participant +1 and -1 from the same reaction: 15,867 such pairs, and 1,809 metabolites whose field was
# identically zero under every perturbation (docs/records/2026-10/physiological_adherence_review.md section 2).
PRODUCT_OPPOSES_RELATION = "product_opposes"
UNSIGNED_RELATIONS = ("binds",)
# Where the edge signs come from. "graph" uses the stored signs and the -1 of the derived depletes_substrate relation;
# "all_positive" sets every edge to +1 and keeps every gain positive, the sign ablation of the same pipeline on the
# same graph and split (the check docs/literature_appraisal_staging.md applies to every appraised source). With no
# negative entries nothing cancels at a node, so the ablation removes the sign information and the cancellation
# together; the total_in_degree normalisation is the arm that keeps the signs and removes most of the cancellation.
# "permuted" shuffles the signs among all edges, the derived ones included, with a fixed seed, so the number of
# negative edges and the cancellation they can cause stay while their placement by mechanism is lost; set beside
# "all_positive", it separates the sign information from the cancellation (suggested in the literature session's
# closing notes). The seed is fixed so a resumed run rebuilds the same permutation.
EDGE_SIGNS = ("graph", "all_positive", "permuted")
SIGN_PERMUTATION_SEED = 0
# Whether each relation learns its own gain. "per_relation" is the default; "shared" ties every relation to one gain
# per channel (and drops the carriers' weak starting offset), the relation-typing ablation of the same pipeline. The
# adjacency is still normalised per relation under "in_degree", so "shared" removes the learned part of the typing
# and keeps the structural part; "total_in_degree" with "shared" removes both.
RELATION_GAINS = ("per_relation", "shared")
# The receptor-to-G-alpha relations of decision 9.86, named as mechanistic_pathway_learning/graph/build_physiology_graph.py
# writes them (COUPLES_PRIMARY_RELATION, COUPLES_SECONDARY_RELATION; a test holds the two spellings together).
COUPLES_PRIMARY_RELATION = "couples_primary"
COUPLES_SECONDARY_RELATION = "couples_secondary"
# How the couples_secondary gain relates to the couples_primary gain. "free" learns the two apart, as decision 9.86
# built them, so a secondary coupling may outweigh a primary one. "capped_by_primary" is option (a) of decision 9.80,
# ruled by the owner on 7 December 2026: per channel, the secondary gain is the primary gain times sigmoid(theta), so it
# never exceeds it, and theta is the secondary relation's own gain logit, which adds no parameter. The ruling takes
# the cap as the physiological version, on GtoPdb's definition of the primary transducer as the principal signalling
# activity behind the receptor's established physiological function and on the measured datasets agreeing in most
# pairs (docs/records/2026-12/primary_coupling_definition_2026-12-06.md); its recorded exceptions are the beta2
# receptor's Gi arm cancelling its Gs arm's effect on contraction in cardiomyocytes, and PTGER4's Gi/o measured above
# its Gs in Inoue's NanoBiT-G dataset. One gain per relation, shared by every receptor, cannot represent either
# exception for one receptor alone; under "free" a channel could still put the secondary gain above the primary for
# every receptor of its cell class, and the cap removes that. "capped_by_primary" is the default since 11 December 2026
# (decision 9.172, on the owner's rule that new behaviour is on by default); "free", the model before 9.80 (a) and the
# default until then, turns the cap off; under relation_gains "shared"
# both relations read the one shared gain, so the cap holds as an equality and is not applied, and a graph without
# either relation has nothing to cap.
SECONDARY_COUPLING_GAINS = ("free", "capped_by_primary")

# How the messages of the relations feeding a node are combined into one. "mean" is the original
# behaviour: each relation's normalised message is multiplied by its gain and the results are summed,
# with the per-node divisor relations_feeding_node making that sum a mean. It annihilates a node that
# receives both signs, which is 36% of destinations (docs/records/2026-10/membrane_potential_reach.md): a metabolite
# both produced and consumed gets product_of at mean +1 and depletes_substrate at mean -1, and their
# mean is zero. "softmax_mixture" drops that divisor and combines the feeding relations through a
# weighted mixture of the statistics below (weighted by sparsemax by default, despite the option's historical
# name; see MIXTURE_WEIGHTINGS), with separate weights per node type, so a destination that the
# mean blanks still carries the largest, smallest or most dispersed of its messages. The mixture
# changes which statistic is read, not the direction at an individual node, since its weights are per
# node type and so shared by every node of that type; direction is the normalisation's business.
CROSS_RELATION_AGGREGATORS = ("mean", "softmax_mixture")
# Every statistic offered here is odd, f(-x) = -f(x). The reason is the sign bias of the alternatives, not a
# symmetry requirement on the response. A plain maximum is not odd and is worse than even, it is sign-biased:
# over negative messages it returns the least negative, which at the first step is the zero of an untouched
# neighbour, so it suppresses the whole falling branch of the response and a metabolite that should drop stays
# at exactly zero. The minimum fails in mirror image, and a standard deviation is even, so it reports the same
# dispersion whichever way the field moves.
# This comment used to give a second reason, that "the response must mirror: a gain of function has to produce
# the negative of the field a loss of function produces". That mirror property was never agreed and was withdrawn
# on 13 October 2026 (the owner: "i never accepted that"), together with item 22a's even pH form, so it is no
# reason here; the registered pH weight's log form is not even, and the whole response does not mirror.
# The sign bias needs a set of messages in which an untouched neighbour contributes exactly zero, so it constrains
# a statistic taken across the messages into a node. It does not by itself rule out a map applied pointwise to a
# node's own state, which chooses among nothing; f(0) = 0 is what keeps the unperturbed field at zero there.
#
# The list is short because the graph is. No destination on data/processed/graph is fed by three or
# more relations, 73.1% are fed by exactly two and the rest by one; on graph_neuronal three relations
# reach 1.5% of destinations. At two values the median and the midrange both equal the mean, and a
# third moment does not exist, so a skewness term is unavailable on this graph whatever one thinks of
# it. What differs at two values is the mean, which message dominates, and the dispersion. The
# dispersion is the interesting one: at two messages of opposite sign, signed_standard_deviation is
# sign(m1 + m2) * (|m1| + |m2|) / 2, so it keeps the whole magnitude where the mean cancels and takes
# its direction from whichever of production and consumption wins. median is kept because the full
# graph may yet feed some destination three relations, and it is documented as collapsing to the mean
# below that.
#
# power_mean covers the span between the mean and the dominant message continuously, as
# sum_r m_r |m_r|^(p-1) / sum_r |m_r|^(p-1) with a learned exponent per node type: p = 1 is the mean
# and p -> infinity is signed_maximum_magnitude. It is odd, bounded by the largest |m_r|, and unlike a
# discrete mixture it has a gradient everywhere along that span.
MIXTURE_STATISTICS = ("mean", "signed_maximum_magnitude", "median", "signed_standard_deviation", "power_mean")
# How the mixture weights are formed from the logits. "softmax" spreads weight over every statistic, so
# a statistic a node type does not need keeps a small share for ever. "sparsemax" (Martins and
# Astudillo 2016) is the Euclidean projection onto the simplex and returns exact zeros, which makes the
# learned choice reportable: a node type either uses a statistic or it does not. The cost of exact zeros is a
# zero gradient outside the support, so a statistic dropped early can never return.
# "entmax" (alpha-entmax; Peters, Niculae and Martins 2019, "Sparse Sequence-to-Sequence Models", ACL,
# doi:10.18653/v1/P19-1146) interpolates between the two with an exponent alpha: softmax is the limit
# alpha -> 1 (MIXTURE_EXPONENT_SOFTMAX) and sparsemax is alpha = 2 (MIXTURE_EXPONENT_SPARSEMAX), exactly. Between
# them the weights are still sparse but the support is wider, so fewer statistics lose their gradient. Annealing
# alpha up to 2 during training (--mixture-entmax-anneal-epochs) keeps the statistics trainable early and ends at
# sparsemax, so the model that is kept has sparsemax's exact zeros and its weights read the same way.
# Every weighting is non-negative and sums to one, so the convex-combination bound that keeps the iteration
# contracting holds for all three and for every alpha.
MIXTURE_WEIGHTINGS = ("softmax", "sparsemax", "entmax")
MIXTURE_EXPONENT_SOFTMAX = 1.0
MIXTURE_EXPONENT_SPARSEMAX = 2.0
DEFAULT_MIXTURE_ENTMAX_EXPONENT = 1.5  # the midpoint; the value Peters et al. 2019 report as their main setting
ENTMAX_BISECTION_ITERATIONS = 60  # halves an interval no wider than 1 to below 1e-18, under float64 resolution
# Running to a fixed point (amendment item 7 of 12 October 2026). The steady state is the fixed point of the undamped
# round, h = messages + u (damping removed, the owner, 7 December 2026), followed by the extracellular pool and the presence mask
# (response, propagation_round), and since 2 December 2026 it is found by the root-finder of decision 9.157
# (models/root_finder.py, solve_to_the_fixed_point): Anderson mixing from rest (the zero state), with coefficients per
# perturbation (per seed column under forward_cone) and a settle test per perturbation (under forward_cone on the sum of
# its seed columns, its response; from 2 to 3 December 2026 the test read each seed column on its own), the plain
# relaxation from rest as its fallback for a perturbation Anderson mixing has not settled, and implicit differentiation
# backward, so the backward pass keeps no per-round graph. It replaces the damped iteration of every run before 2
# December 2026, which repeated the round from h(0) = u until the relative change of the state between rounds, in the
# Frobenius norm over the whole batch, fell below fixed_point_tolerance (37f (7): "the damped iteration replaced by a
# root-finder with implicit differentiation, started from rest"). The map is the same, and it is a contraction (the
# module docstring), so the two reach the same fixed point; what changes is how far the state is from it when each
# stops, and that a perturbation's stopping no longer depends on the batch it shares. A set number of rounds from
# h(0) = u (num_steps, or fixed_point_tolerance None) is kept as a transient reading at a chosen round; it solves no
# steady state.
# The settle tolerance (rtol, atol) and the removal of damping are the owner's ruling of 7 December 2026 (below); the
# caps and Anderson's settings are engineering choices registered with the amendment of item 7 (9.157 (a)), drafted in
# docs/drafts/root_finder_registration_draft.md. The evaluation counts and timings quoted
# below were measured on 2 December 2026, under forward_cone, with the settle test applied to each seed column on its
# own; since 3 December 2026 it reads each perturbation's sum of its seed columns, and they have not been measured
# again.
#   DEFAULT_FIXED_POINT_TOLERANCE and DEFAULT_FIXED_POINT_ABSOLUTE_TOLERANCE (rtol, atol), both 1e-12 (the owner, 7
#     December 2026). A perturbation has settled when every node and channel of its state (under forward_cone the sum of
#     its seed columns, which is its response) has |F(h) - h| <= rtol * |h| + atol, F the undamped round, so with no
#     damping F(h) - h is the steady-state residual itself (the owner, 30 November 2026: "shouldn't it be max relative
#     change in node activation between rounds?"). atol lets a node whose settled value is zero finish, which a purely
#     relative test never does and the negative edges allow, and sits below decision 9.158 (3)'s reach threshold of
#     1e-10 on |h|. rtol replaces item 7's registered 1e-3 for the linear-response encoder (the owner, 7 December 2026:
#     "originally i had the rtol around 1e-12 and 1e-10. what about using those?"; 1e-12 keeps the guarantee below and
#     1e-10 does not, since a node of size one accepted at a 1e-10 residual can push a near-zero node downstream past
#     1e-10); message passing keeps 1e-3 as registered (37f (7), clause (5) of the amendment).
#     The guarantee: one undamped round contracts by at most q = 0.9 in the max norm while the gain clamp stands, so
#     every node settles within (rtol * M + atol) / (1 - q) of the fixed point, M the largest node; with rtol * M + atol
#     at most 1e-11 = 1e-10 * (1 - q) no node crosses the 1e-10 reach threshold. M is measured on the current graph
#     (data/releases/v0.4/graph_full, the graph on this machine, 7 December 2026: M = 0.50 at the untrained gains,
#     experiments/measure_root_finder.py --largest-node; re-checked on the v5 graph when built, CLAUDE.md "A measurement
#     carries the graph it was taken on"), so rtol * M + atol is 1.5e-12, inside the budget, which holds while M stays
#     below about 10.
#   DEFAULT_MAX_PROPAGATION_STEPS and DEFAULT_MAX_RELAXATION_STEPS: the caps on Anderson mixing's map evaluations and on
#     the plain fallback's, after which a perturbation that has not passed is returned at its last iterate, reported by
#     a RuntimeWarning, propagation_settled False and propagation_unsettled_calls, and differentiated as though it were
#     the fixed point. Anderson mixing's cap stays at 60, the cap of the iteration it replaced, because the trainer's one flag
#     --max-propagation-steps sets it and the message-passing encoder's round cap (max_message_passing_rounds) together,
#     and message passing keeps item 7's rule as registered: raising it would change message passing's runs. Its
#     headroom is small: on a synthetic graph of the current graph's size (50,000 nodes, 270,000 edges, seed 0; 2
#     December 2026, experiments/measure_root_finder.py; docs/generated/root_finder_measurement_*_2026-12-02.json, which
#     record the code each ran), at atol 1e-12, Anderson mixing took 47 evaluations at the untrained gains and 58 at
#     every gain 0.85 with the whole encoder in float32, and 23 and 30 with it in float64; in the default, float32
#     parameters with a float64 solve, 23 and 30. The fallback's cap is 300 (60 in the build's first commits): a column
#     reaches the fallback only when Anderson mixing has not settled it, and the plain relaxation from rest is the
#     solver here with a convergence bound. With every row of sum_r |S_r| at most one and the gains under the 0.9 clamp,
#     an undamped round contracts by at most q = 0.9 in the max norm, so after k rounds from rest a column is within
#     0.9^k of its largest settled value: 0.9^k reaches 1e-11 at about 241 rounds, within the cap of 300. The cost falls only on the columns that reach the fallback,
#     and a column still unsettled after it is reported as before. With anderson_memory 0, Anderson mixing is itself the
#     plain relaxation from rest, so the fallback continues it rather than repeating it from rest (since 3 December
#     2026; before, it restarted from rest and repeated the first evaluations). Both caps are provisional; the
#     tolerances above are the owner's ruling of 7 December 2026.
#   DEFAULT_ANDERSON_MEMORY and DEFAULT_ANDERSON_REGULARIZATION: Anderson mixing combines the last memory + 1 rounds of
#     a column; the regularization is relative to the largest diagonal entry of the residuals' Gram matrix. They set how
#     fast a solve settles and not where, since a column is accepted only by its settle test. Memory 5 and 1e-8 were the
#     quickest, or within about 30 per cent of the quickest, in a sweep on a 5,000-node synthetic graph (2 December
#     2026; docs/generated/root_finder_mixing_sweep_2026-12-02.json, with its code and its table in
#     docs/drafts/root_finder_build.progress.md, step 5a), except in float32 at atol 1e-12, where memory 2 was quickest
#     and no setting beat the plain relaxation by much. On the 50,000-node synthetic graph in the default float64 solve
#     (atol 1e-12) memory 5 took 23 and 30 evaluations at the untrained gains and at every gain 0.85, against the plain
#     relaxation's 45 and 55, and 27.7 and 33.1 seconds forward against 37.0 and 42.0. The Gram matrix and the mixing
#     coefficients are computed in float64 whatever the state's format. Engineering choices, provisional like the caps.
#   DEFAULT_SOLVE_DTYPE (float64): the solve runs in float64 whatever format the parameters are in, forward (the state
#     the map reads and writes, Anderson mixing's history, the settle test) and backward (the adjoint and its transposed
#     products). The owner, 2 December 2026, chose "(b) float64 and keep 1e-10" over raising decision 9.158 (3)'s reach
#     threshold to 1e-7 in float32. What a float64 solve removes is the rounding of the arithmetic: a node whose value
#     is exactly zero under the parameters (tests/test_linear_response_root_finder.py's exact_zero_encoder, two routes
#     multiplying the same gains in another order) settled at 1.19e-8 in a float32 solve and at exactly 0 in a float64
#     one (2 December 2026). It does not remove the rounding of the parameters: a zero that holds only for real-valued
#     gains (zero_node_encoder's, which needs gain_a = gain_b ** 2) reads about 1.25e-8 under float32 parameters in
#     either format, the exact value of the model those parameters define, and about 1e-12 only with float64 parameters;
#     the parameters stay in their format. The map's coefficients (gains, divisors, gates, weights) are computed in the
#     parameters' format and enter the solve promoted to float64, exactly; the stored adjacency is copied to float64 for
#     the product (adjacency_product). The response is cast back to the parameters' format at the end of response(),
#     after the seed columns are summed and the bottleneck and the pH and store weights are applied, since those steps
#     can cancel as well. The cast cannot bring the arithmetic's error back: float32 keeps a small value to its own
#     relative precision, so a node at 1e-12 is read at 1e-12; what a float32 solve lost was the rounding of large terms
#     that cancel during the arithmetic. So the reach test of 9.158 (3), which reads the response before the log scale,
#     reads such a node below 1e-10, and the gate, the scale and the heads after the response stay in the parameters'
#     format, as before. solve_dtype None solves in the parameters' format, as every run before 2 December 2026 did. A
#     set number of rounds (the transient reading) runs in the parameters' format, so it stays bit for bit what it was.
#   DEFAULT_ADJOINT_TOLERANCE and DEFAULT_ADJOINT_MAX_ITERATIONS: the backward pass's adjoint solve stops when its
#     residual is at most the tolerance times the adjoint's own size, per column in the largest absolute entry; 1e-5
#     sits above the rounding of the adjoint in a float32 solve (solve_dtype float32). It was set on 2 December 2026
#     below the forward's rtol, then item 7's 1e-3; since the owner's ruling of 7 December 2026 the forward's rtol is
#     1e-12, so 1e-5 is above it. Engineering choices, provisional like the caps. A solve that does not settle within
#     the cap raises, as the exposure-ramp prototype does.
# How a cell class's node weights attenuate a response along a path (the owner, 13 October 2026: "min along the path
# makes WAY more sense to me. do that so it aligns with the physiology").
#   "product", what every run before 13 October 2026 did: the weight multiplies the messages arriving at a node on
#     every round, so a path carries the product of the weights of the nodes it passes through. That is exactly what a
#     per-class copy of the graph with edge weights set by the destination's expression would give, which is how the
#     rule was justified, but it is the arithmetic of independent per-step failure, and it compounds. How much it
#     compounds is to be measured on the rebuilt v4 graph by experiments/measure_limiting_step_rule.py; no figure is
#     stated here because the only measurement so far was taken on a retired graph.
#   "limiting_step": the throughput of a chain at steady state is set by its weakest step, not by the product of its
#     steps - five reactions each at 2 percent of capacity pass about 2 percent of the flux, not 0.02^5. So the
#     attenuation at a node is the bottleneck of its least-limited route from the perturbed nodes,
#         b(t) = max over routes to t of min over nodes n on the route of w(n),
#     computed by the max-min recurrence of class_bottleneck below. The same limiting-step logic is already used
#     inside a reaction's gene rule, where evaluate_gene_rule takes the minimum over "and".
#     Over which routes. The propagation runs to a fixed point because the model's claim is the steady state, and at
#     a steady state every route contributes, so b is taken over every route and the recurrence runs until it stops
#     changing. Bounding it by the rounds the propagation took would make the stopping rule, which is a numerical
#     tolerance, set a physiological ceiling; under the damped iteration of every run before 2 December 2026, which
#     decided its stopping for a whole batch at once, it would also have made one perturbation's ceiling depend on the
#     perturbations it happened to share a batch with, and the root-finder that replaced it counts map evaluations,
#     which are not rounds of the propagation at all. Taken over every route, b depends on nothing but the graph, the class weights and the perturbation's own seeds,
#     so it is computed once per perturbation and kept (cached_class_bottleneck). A run that reads the state at a
#     chosen round (num_steps, or a fixed step count with no tolerance) takes b over that many rounds, so a transient
#     reading stays coherent.
#     Two places the recurrence follows the propagation rather than the classes' weights alone. The extracellular pool
#     (--extracellular-coupling) is one compartment shared by the pooled classes, so a metabolite one class releases
#     reaches a class that cannot make it; b at a pool node is therefore the largest over the pooled classes, which is
#     what a route that enters the pool in one class and leaves it in another gives. Without that the rule would set a
#     ceiling of zero at the pool in every class that cannot make the metabolite and so undo the coupling. And an entry
#     node (a drug) that a perturbation does not seed is absent, as in present_nodes, so no route passes through it.
# What the limiting-step rule is not: a per-path minimum. The state at a node sums contributions from routes of
# different lengths and no per-node scalar can hold a different minimum for each, so b is the bottleneck of the best
# route and scales everything the node holds.
# Where the two rules apply their weights, which is forced and not a choice. The product rule multiplies the messages
# arriving at a node on every round, so the attenuation is inside the propagation. A minimum cannot be, because a
# factor applied on every round compounds by construction, whichever factor it is: multiplying the messages by b every
# round would carry the product of b along the path, which is the failure the rule exists to remove. So the bottleneck
# is factored out of the loop and multiplies the settled state once, which is the only local way to make the
# attenuation at a node the bottleneck of its route rather than a product along it.
# What that costs, stated plainly because it is not a drop-in swap. Under the product rule a class's weights are part
# of its propagation, so class k answers a perturbation over its own weighted copy of the graph and the classes differ
# in which routes carry the response. Under the limiting-step rule the weights leave the loop, so inside the loop the
# classes differ only in their learned per-channel gains and the class's expression enters afterwards as a per-node
# ceiling on throughput. The rule therefore conditions the magnitude of a class's response on its expression and no
# longer conditions the route. It also moves the extracellular pool: share_extracellular_pool runs inside the loop, so
# it now mixes states that no class has attenuated yet, which is closer to a pool that is physically shared than
# mixing per-class attenuated states was.
# Two further overstatements, in opposite directions, which is why this is a registered choice and not a correction.
# The product rule understates: a route of expressed nodes is charged a factor at every step. The limiting-step rule
# overstates: the settled state at a node already sums contributions from every route, routes through barely expressed
# nodes among them, and b scales that whole sum by the best route's bottleneck, so a contribution that arrived through
# a thin route is credited at the widest route's ceiling. Masking the thin routes instead would need a cut-off on the
# weights, and the weights have no natural one (a smooth decline, median 0.33, no gap: docs/label_source_review.md).
# Three properties the rule does keep, which is what makes it safe to put in place of the product: zero input still
# gives exactly zero output, so the unperturbed field stays zero and the difference field is still the field; b does
# not depend on the input's magnitude, only on the graph, the class weights and which nodes are perturbed, so the
# response stays positively homogeneous of degree one and the input-size controls still mean what they meant; and b
# lies in [0, 1], so multiplying by it cannot raise a norm. The fixed point is reached by the propagation before b is
# applied, so the contraction the stopping rule rests on is the unweighted one and is untouched.
CLASS_WEIGHT_RULES: tuple[str, ...] = ("product", "limiting_step")
# How the perturbation is scaled into each channel (the owner, 13 October 2026: "each class should be consistently
# signed within itself"). "signed", every run before that date: one free weight per channel drawn from a normal
# distribution, so each channel started with a random sign and size. The readout absorbs a flipped sign everywhere
# except the extracellular pool, whose mean across classes is fixed and averaged copies of one extracellular quantity
# carrying opposite signs: on a toy graph the pool lost a factor of 1.2 to 3.1 to cancellation and read negative for a
# positive perturbation at one seed. "positive": the weight is exp of a free parameter, so every channel of every class
# carries a perturbation with its own sign, and all channels start at the same value, so no class starts out weighing
# more in the pool than another. The classes stay free to learn different sizes.
INPUT_WEIGHT_FORMS: tuple[str, ...] = ("positive", "signed")
# Compartment pH as a throughput ceiling (graph/compartment_ph.py has the reasoning and the measurements; the owner,
# 13 October 2026, of this design: "perfect solution. implement it"). After the propagation settles, the deviation at
# the proton node governing each compartment becomes a multiplier on every node in it (until 13 October 2026 it was
#     w_pH = exp(-(sensitivity * proton deviation) ** 2),
# and the form below replaced it), so an acidified or alkalinised compartment passes less. A weight does not propagate, which is why this does not
# reintroduce the hub the currency mask exists to stop: the cytosolic proton touches 3,329 reactions, and a node that
# sent freely across them would make every pair of reactions neighbours. The sensitivity is learned per compartment
# because the model's deviations are in arbitrary units, and PH_SENSITIVITY_TARGET_ARGUMENT is what
# calibrate_ph_sensitivity sets the argument's root mean square to on the batch it is given, since an uncalibrated
# sensitivity against deviations of order 1e-11 would leave the weight at exactly 1 with no gradient.
# The weight is a bell curve in pH units, not in [H+] (the owner, 13 October 2026: "why not use true pH on the log
# scale so it fits nicely into equations?"). The deviation is read as a fractional change in [H+], so
#     pH = resting pH - log10(1 + sensitivity * deviation),   w_pH = exp(-(delta pH / width) ** 2)
# with the optimum taken as the compartment's resting state, which makes w_pH a function of delta pH alone, so the
# resting pH cancels and no resting value is read here (graph/compartment_resting_ph.py holds the sourced values for
# the uses that need an absolute pH). The log is why pH is not a ratio like the other cell-state quantities: a ratio is
# dimensionless but says nothing about how many protons there are, and a reaction consuming H+ is limited by the count.
# The fraction is clamped above -1 so the logarithm stays defined; a deviation that would empty the compartment of
# protons is held just above empty rather than being allowed to produce a NaN.
PH_SENSITIVITY_TARGET_ARGUMENT = 0.5  # root mean square of (sensitivity * deviation) after calibration
PH_WEIGHT_EPSILON = 1e-30
# Store content as a driving force on release (graph/calcium_stores.py has the reasoning; decision 9.75). After the
# propagation settles, the deviation at each organelle calcium store becomes a multiplier on the reactions that draw
# on it,
#     w_store = max(0, 1 + sensitivity * store deviation),
# linear because release rises with luminal calcium until the store is empty, which is the floor. The pool itself
# propagates, so the first-order effect of store content is in the fixed point already; this is the interaction of
# channel opening with store content, which a linear propagation cannot carry. The sensitivity is learned per store
# and calibrated as the pH one is, for the same reason: deviations in arbitrary units.
STORE_SENSITIVITY_TARGET_ARGUMENT = 0.5
# The width w in w_pH = exp(-(delta pH / w) ** 2) is the pH distance from the optimum at which activity falls to 1/e,
# not the half-width at half-maximum, which is 0.83 * w. It is learned per compartment as the fallback for enzymes with
# no sourced curve, seeded at 1.5 and held between 0.7 and 2.8 by a bounded transform (ruling S3a of item 37, the
# owner, 20 November 2026: "S3a accepted as fallback"). The three numbers are sourced: a Fable pass of 20 November
# 2026 read 71 BRENDA pH-range rows over 25 EC numbers and found a median w of 1.47 (interquartile range 1.06 to
# 1.82), and 0.7 and 2.8 are their tenth and ninetieth percentiles. The bound is enforced by the transform
# w = low + (high - low) * sigmoid(logit) rather than by projection after a step, which item 37's clamped-learning
# ruling prefers for its vanishing rather than dead gradients at the bound (18 November 2026). Every compartment of a
# run before 20 November 2026 was seeded at 1.0, unbounded, which sat near the 24th percentile and made a typical
# enzyme more pH-sensitive than the median curve. Still not built (decision 9.135, ruling S3b of item 37): an enzyme
# with a measured optimum (the human protein's, else the same protein's in another species) taking its own optimum and
# width, and every other protein an optimum and width learned per protein and shared across the compartments it acts in,
# the optimum started at the mean resting pH of the compartments of its sourced localisation (else Human-GEM's placements
# of its reactions). Ruled on 6 December 2026 (centring every enzyme on its compartment's resting pH is a defect to
# repair) and 7 December 2026 (the fallback, curation per protein, the optimum's start and its compartments; the
# learned width's start and bounds wait for the curation pass); it waited on the optima being curated per protein. The per-compartment width above is what
# the encoder did everywhere until then, and still does for a node without a sourced pair. The curation pass has now run (28 December 2026, docs/records/2026-12/
# curated_enzyme_ph_optima_2026-12-28.md and ph_plateau_question_2026-12-28.md): a centre is sourced for 308 proteins
# of 2,863 and a width readable for 108, and the same BRENDA field that gave the three numbers above now gives a median
# w of 1.60 over 1,386 rows and 475 EC numbers, with tenth and ninetieth percentiles 0.97 and 2.70, against the 1.47
# and 0.7 to 2.8 of the 71 rows behind S3a. Whether those registered numbers move is still the owner's to rule, and
# nothing here is built from the 1.60. **Two ionisation constants in place of a centre and a width were ruled in on 29
# December 2026** (decision 9.200, the owner: "Rule it in, check profiles beside it"): a node whose pair is sourced
# takes the two-ionisation bell on its compartment's absolute pH, and the width below is the fallback for every
# node without a pair, which is what S3a registers it as. Where the pair comes from was ruled the same day: a common
# separation of 2.28 around the sourced optimum and not the edges of the stated range (the owner: "i lean towards A
# (common separation)"), since the profile check could not separate the two (8 of 14 limbs to the edges, 6 of 12 on
# tier 3 alone, docs/records/2026-12/ph_profile_check_2026-12-29.md); graph/enzyme_ph_optima.py sets it. **The bell
# is scaled to 1 at rest and not at the optimum** (the owner, 29 December 2026, on the question decision 9.135 had
# left open, "Rescale the sourced pH bell to 1 at rest, as 9.135 left open?": "Scale to 1 at rest"): the weight is the
# enzyme's activity at the shifted pH over its activity at its compartment's resting pH
# (`two_ionisation_ph_weight_from_rest`), so it is 1 while pH is unmoved, above 1 when the shift moves the
# compartment towards the optimum and below 1 when it moves it away. The first build of that day scaled it to 1 at the
# optimum, which multiplied every sourced reaction's settled value by a constant whether or not pH moved (median 0.78
# over the 1,311 reactions that build weighed on release v0.5, 191 below 0.1, section 13 of the profile record).
DEFAULT_PH_ACTIVITY_WIDTH = 1.5  # pH units, the seed; see the comment above
PH_ACTIVITY_WIDTH_BOUNDS = (0.7, 2.8)  # pH units, the tenth and ninetieth percentiles of the sourced widths
SMALLEST_PROTON_FRACTION = -0.999999
BOTTLENECK_CHUNK = 32  # columns of the flattened batch-by-class gather taken at once; see class_bottleneck
# the root-finder's settings: "Running to a fixed point" above. The settle tolerance and no damping are the owner's
# ruling of 7 December 2026; the caps and Anderson's settings are engineering choices registered with item 7's amendment (9.157 (a)).
DEFAULT_FIXED_POINT_TOLERANCE = 1e-12  # rtol of the per-node settle test, the owner's ruled value of 7 December 2026 (was item 7's 1e-3)
DEFAULT_FIXED_POINT_ABSOLUTE_TOLERANCE = 1e-12  # atol of the per-node settle test, the owner's ruled value of 7 December 2026
DEFAULT_MAX_PROPAGATION_STEPS = 60  # Anderson mixing's cap on map evaluations
DEFAULT_MAX_RELAXATION_STEPS = 300  # the plain fallback's cap on map evaluations
DEFAULT_ANDERSON_MEMORY = 5
DEFAULT_ANDERSON_REGULARIZATION = 1e-8
DEFAULT_ADJOINT_TOLERANCE = 1e-5
DEFAULT_ADJOINT_MAX_ITERATIONS = 200
DEFAULT_SOLVE_DTYPE = torch.float64  # the root-finder's number format, whatever the parameters' (the owner, 2 December 2026)
# how the signed adjacency is scaled so the iteration contracts: "in_degree" divides each entry by the
# destination's in-degree under its relation times the number of relations feeding it, which averages and so
# decays the response steeply with path length; "spectral" divides every entry by one global constant, the
# spectral radius of the unsigned aggregate, which contracts just as surely without the per-node divisor.
# The per-node divisor is what discards the stoichiometric counts that decide direction at a metabolite: five
# producing reactions against one consuming reaction become one mean against another, and 92% of metabolites
# end up with an aggregate row sum of zero (docs/records/2026-10/membrane_potential_reach.md). The spectral arm keeps those
# counts. Against it, that constant is 36.3 on the neuronal graph while the in-degree divisor is below it at
# 98.8 percent of destinations, so it divides harder nearly everywhere and the field reaching the membrane
# potential fell to 0.7 of its in-degree value; magnitude is not the same question as direction, so the arm is
# open rather than refuted. That also makes the spectral arm two changes at once, counts kept and the field shrunk
# nearly everywhere, so a loss on symptoms could not say which one cost it. "total_in_degree" separates them: it
# divides each entry by the destination's in-degree summed over every relation, so the unsigned row sums are one
# as under "in_degree" (the same contraction, no global shrink) while the counts survive: five producing reactions
# against one consuming reaction give (5 - 1) / 6 rather than 0, and the sign at a metabolite is set by its own
# stoichiometry rather than by the one gain ratio every metabolite shares.
# A third arm, "in_degree_power", raised the in-degree to an exponent before dividing and then rescaled the
# whole matrix once. It is removed as a measured negative result: the global rescale cancels the softening
# wherever in-degrees are uniform, and on the real graph the median field at VM_c fell to 2.9e-15 at an
# exponent of 0.5 and 1.0e-18 at 0.25, against 3.2e-10 for plain in-degree.
# "forward_cone" (decision 9.16; the owner, 14 October 2026: "shouldn't the normalization be the total in degree for
# the taken routes on that perturbation?", then "oh ... do the per-seed cone divisor then") is total_in_degree with
# the divisor read per seed: at each destination it sums the weights of only those entering edges whose source the
# seed can reach (models/forward_cone_divisor.py). An edge from outside the seed's cone always carries zero for that
# seed, so under total_in_degree it divides a live message down without ever adding to it. Each seed is propagated as
# its own column with its own divisor and a perturbation's response is the sum of its seeds' columns, which is exact
# because everything inside the loop is linear in the input. "forward_cone_union" reads one divisor per perturbation
# from the union of its seeds' cones and propagates the perturbation as one column: it is not identical to the
# per-seed version (an edge in one seed's cone still divides another seed's message), measured close on the v4 graph
# (decision 9.16), and about a seed count cheaper. Both keep the static adjacency at total_in_degree and rescale each
# row by total / cone divisor during the propagation; see the constructor and response.
CONE_NORMALISATIONS = ("forward_cone", "forward_cone_union")
NORMALISATIONS = ("in_degree", "spectral", "total_in_degree", *CONE_NORMALISATIONS)
CARRIER_INITIAL_GAIN_LOGIT_OFFSET = -3.0
INITIAL_LOG_RESPONSE_SCALE = -9.2  # log(1e-4)


def two_ionisation_ph_weight(ph: Tensor, acid_constant: Tensor, alkaline_constant: Tensor) -> Tensor:
    """The pH-activity weight of an enzyme with two ionisable groups, scaled to 1 at its own optimum.

    The form (decision 9.200, ruled by the owner on 29 December 2026, "Rule it in, check profiles beside it"):

        activity proportional to 1 / (1 + 10 ** (pKa1 - pH) + 10 ** (pH - pKa2))

    which is the fraction of enzyme in the singly-protonated state when one group must be deprotonated and the other
    protonated for catalysis, so the two constants are a mechanism and not a curve fitted to a shape. It is largest at
    (pKa1 + pKa2) / 2, where the denominator is 1 + 2 * 10 ** ((pKa1 - pKa2) / 2); dividing by that puts this function
    in (0, 1] with 1 at the optimum. That is the curve as a pH profile is drawn, and what the profile fits use. **It is
    not what the encoder multiplies a node by**: the encoder takes the ratio of this curve at the shifted pH to this
    curve at the compartment's resting pH, `two_ionisation_ph_weight_from_rest` (the owner, 29 December 2026: "Scale
    to 1 at rest"; see DEFAULT_PH_ACTIVITY_WIDTH and `compartment_ph_weight`).

    Computed through logaddexp in natural logarithms rather than as written, because 10 ** (pKa1 - pH) overflows
    float32 once a compartment sits about 38 pH units from a constant, which a clamped proton deviation can reach.

    The profile check the owner ruled beside the build (docs/records/2026-12/ph_profile_check_2026-12-29.md) found
    that this form and a Gaussian fit the five digitised profiles about equally, so what is claimed here is the
    mechanism, not a better fit; and that a profile shows only one limb within the pH tested in 5 of 11 proteins, so a
    constant on the limb a paper did not reach is an extrapolation of the model and not a reading.
    """
    half_separation = 0.5 * (acid_constant - alkaline_constant) * math.log(10.0)
    log_denominator_at_the_optimum = torch.logaddexp(torch.zeros_like(half_separation),
                                                     half_separation + math.log(2.0))
    return torch.exp(log_denominator_at_the_optimum
                     - log_two_ionisation_denominator(ph, acid_constant, alkaline_constant))


def log_two_ionisation_denominator(ph: Tensor, acid_constant: Tensor, alkaline_constant: Tensor) -> Tensor:
    """The natural logarithm of 1 + 10 ** (pKa1 - pH) + 10 ** (pH - pKa2), the reciprocal of the fraction of enzyme
    in the singly-protonated state, through logaddexp so that it stays finite far from both constants."""
    natural_log_of_ten = math.log(10.0)
    rising = (acid_constant - ph) * natural_log_of_ten
    falling = (ph - alkaline_constant) * natural_log_of_ten
    return torch.logaddexp(torch.logaddexp(torch.zeros_like(rising), rising), falling)


def two_ionisation_ph_weight_from_rest(ph: Tensor, resting_ph: Tensor, acid_constant: Tensor,
                                       alkaline_constant: Tensor) -> Tensor:
    """An enzyme's activity at `ph` over its activity at its compartment's resting pH: the encoder's pH weight for a
    node with sourced ionisation constants.

        w = (1 + 10 ** (pKa1 - rest) + 10 ** (rest - pKa2)) / (1 + 10 ** (pKa1 - pH) + 10 ** (pH - pKa2))

    Ruled by the owner on 29 December 2026 ("Scale to 1 at rest"), closing the question decision 9.135 had left open,
    "whether the weight is rescaled to 1 at rest". The reason is what the encoder's state is: a deviation from rest,
    on a graph whose fluxes are already those of the resting cell. How far an enzyme sits below its own peak at rest
    is part of that baseline and not a response to anything, so only the change in activity with the shift belongs
    in the weight. It is therefore exactly 1 while pH is unmoved, like the Gaussian of the unsourced nodes; unlike the
    Gaussian it is **above 1 when the shift moves the compartment towards the enzyme's optimum** and below 1 when it
    moves it away, which is the physiology of an enzyme working off its optimum and is why the weight of such a node
    is not bounded by 1. Its largest value is the reciprocal of `two_ionisation_ph_weight` at rest, reached only if
    the compartment arrives at the optimum. The store weight beside it (`w_store`) is not bounded by 1 either, and
    both are applied after the fixed point, so neither touches the contraction.

    The scale at the optimum cancels in the ratio, so only the two denominators are computed."""
    return torch.exp(log_two_ionisation_denominator(resting_ph, acid_constant, alkaline_constant)
                     - log_two_ionisation_denominator(ph, acid_constant, alkaline_constant))


def project_onto_simplex(logit: Tensor, dim: int) -> Tensor:
    """Sparsemax: the Euclidean projection of each slice onto the probability simplex.

    Martins and Astudillo 2016 (arXiv:1602.02068). Sort descending, take the largest support size whose
    sorted value still exceeds the running threshold, then shift by that threshold and clamp at zero.
    The result is non-negative and sums to one, like a softmax, but with exact zeros outside the
    support, so the statistics a node type does not use can be read off rather than inferred.
    """
    sorted_logit, _ = logit.sort(dim=dim, descending=True)
    cumulative = sorted_logit.cumsum(dim=dim)
    support_size = torch.arange(1, logit.shape[dim] + 1, device=logit.device, dtype=logit.dtype)
    support_size = support_size.view([-1 if axis == dim else 1 for axis in range(logit.dim())])
    is_in_support = sorted_logit * support_size > cumulative - 1.0
    chosen_size = is_in_support.to(logit.dtype).sum(dim=dim, keepdim=True)
    threshold = (cumulative.gather(dim, chosen_size.long() - 1) - 1.0) / chosen_size
    return (logit - threshold).clamp_min(0.0)


def entmax_exponent_for_epoch(starting_exponent: float, anneal_epochs: int, epoch: int) -> float:
    """The entmax exponent for an epoch under a linear anneal from starting_exponent to sparsemax's 2.

    anneal_epochs = 0 keeps the starting exponent throughout. Otherwise epoch 0 uses the starting exponent and
    epoch anneal_epochs and every later one use exactly MIXTURE_EXPONENT_SPARSEMAX, so a run that trains past the
    anneal ends at sparsemax. Linear in the exponent because nothing measured favours another shape; it is a
    convention, recorded per epoch in the run history.
    """
    if anneal_epochs < 0:
        raise ValueError(f"anneal_epochs must be 0 or more, not {anneal_epochs}")
    if anneal_epochs == 0:
        return float(starting_exponent)
    progress = min(1.0, epoch / anneal_epochs)
    return float(starting_exponent + (MIXTURE_EXPONENT_SPARSEMAX - starting_exponent) * progress)


class EntmaxBisection(torch.autograd.Function):
    """alpha-entmax over one axis, by bisection on the threshold, with its exact Jacobian in the backward pass.

    entmax_alpha(z)_i = [(alpha - 1) z_i - threshold]_+ ** (1 / (alpha - 1)), with the threshold chosen so the
    weights sum to one (Peters, Niculae and Martins 2019; the bisection is Blondel, Martins and Niculae 2019,
    "Learning Classifiers with Fenchel-Young Losses", arXiv:1901.02324). The threshold lies between
    max - 1 (the largest weight cannot exceed 1) and max - (1 / n) ** (alpha - 1) (it cannot fall below 1 / n),
    and the sum is decreasing in it, so bisection converges.

    The Jacobian is diag(s) - s s^T / sum(s), with s_i = p_i ** (2 - alpha) on the support and 0 off it. At
    alpha = 2, s is the support's indicator and this is sparsemax's Jacobian. It is symmetric, so the backward
    pass applies it to the incoming gradient directly.
    """

    @staticmethod
    def forward(context, logit: Tensor, exponent: float, dim: int) -> Tensor:
        working_logit = logit.double() * (exponent - 1.0)
        largest_logit = working_logit.amax(dim=dim, keepdim=True)
        num_entries = logit.shape[dim]
        lower_threshold = largest_logit - 1.0
        upper_threshold = largest_logit - (1.0 / num_entries) ** (exponent - 1.0)
        inverse_exponent = 1.0 / (exponent - 1.0)
        for _ in range(ENTMAX_BISECTION_ITERATIONS):
            middle_threshold = 0.5 * (lower_threshold + upper_threshold)
            total_weight = (working_logit - middle_threshold).clamp_min(0.0).pow(inverse_exponent).sum(dim=dim, keepdim=True)
            weight_too_large = total_weight >= 1.0
            lower_threshold = torch.where(weight_too_large, middle_threshold, lower_threshold)
            upper_threshold = torch.where(weight_too_large, upper_threshold, middle_threshold)
        weight = (working_logit - lower_threshold).clamp_min(0.0).pow(inverse_exponent)
        weight = weight / weight.sum(dim=dim, keepdim=True)  # removes the bisection's last residual
        weight = weight.to(logit.dtype)
        context.save_for_backward(weight)
        context.exponent = exponent
        context.dim = dim
        return weight

    @staticmethod
    def backward(context, weight_gradient: Tensor):
        (weight,) = context.saved_tensors
        support_scale = torch.where(weight > 0, weight.clamp_min(1e-30).pow(2.0 - context.exponent), torch.zeros_like(weight))
        scaled_gradient = support_scale * weight_gradient
        correction = scaled_gradient.sum(dim=context.dim, keepdim=True) / support_scale.sum(dim=context.dim, keepdim=True)
        return scaled_gradient - support_scale * correction, None, None


def entmax(logit: Tensor, exponent: float, dim: int) -> Tensor:
    """alpha-entmax along dim, for exponent in (1, 2]; see EntmaxBisection. Softmax is the limit at 1 and is not
    computed here, because the power 1 / (alpha - 1) overflows as alpha approaches it: use torch.softmax."""
    if not MIXTURE_EXPONENT_SOFTMAX < exponent <= MIXTURE_EXPONENT_SPARSEMAX:
        raise ValueError(f"the entmax exponent must lie in ({MIXTURE_EXPONENT_SOFTMAX}, {MIXTURE_EXPONENT_SPARSEMAX}], "
                         f"not {exponent}; its softmax limit is the 'softmax' weighting")
    return EntmaxBisection.apply(logit, float(exponent), dim)


class CrossRelationAggregator(nn.Module):
    """Combines the gain-weighted messages of the relations feeding each node through a weighted mixture of
    simple statistics, with separate weights per node type and per propagation channel.

    **The weighting is sparsemax by default, not softmax**, for the reason at MIXTURE_WEIGHTINGS: it returns
    exact zeros, so a node type either uses a statistic or it does not and the learned choice is reportable.
    The option is nevertheless spelled `softmax_mixture` on the command line, which is historical and is kept
    only so that runs recorded under that value stay readable.

    The mean annihilates a node fed by relations of opposite sign, so the statistics that survive sign
    mixing are offered beside it and the weights are learned. Only the relations that actually feed a
    node take part, since a relation with no edge into the node would otherwise contribute a zero that
    the median and the signed maximum magnitude would both read as a real message. Every statistic is
    odd, for the reason given at MIXTURE_STATISTICS (a non-odd one is sign-biased and silences the falling
    branch), so the combination is odd too. That is a property of this aggregation, not a claim that the whole
    response mirrors: the mirror property was withdrawn on 13 October 2026.

    The contraction survives. With the per-node divisor dropped, each relation's rows sum to at most one
    in absolute value, so every per-relation message is bounded by maximum_gain * max |h|. The maximum,
    the minimum and the mean over a set of such values are bounded by the same quantity, and so is the
    population standard deviation, since the dispersion of values inside an interval cannot exceed its
    half-width times two. Every weighting (softmax, sparsemax, entmax at any exponent) is non-negative and
    sums to one, so the combination is convex and keeps the bound.
    Zero input still gives exactly zero output, so the unperturbed field stays zero and the response
    stays positively homogeneous of degree one; it loses additivity, which linearity had supplied.
    """

    def __init__(self, num_node_types: int, propagation_channels: int,
                 statistics: tuple[str, ...] = MIXTURE_STATISTICS, weighting: str = "sparsemax",
                 initial_mean_weight: float = 0.9, entmax_exponent: float = DEFAULT_MIXTURE_ENTMAX_EXPONENT) -> None:
        super().__init__()
        unknown = [statistic for statistic in statistics if statistic not in MIXTURE_STATISTICS]
        if unknown:
            raise ValueError(f"unknown mixture statistics {unknown}, expected from {MIXTURE_STATISTICS}")
        if not statistics:
            raise ValueError("at least one mixture statistic is required")
        if weighting not in MIXTURE_WEIGHTINGS:
            raise ValueError(f"weighting must be one of {MIXTURE_WEIGHTINGS}, not {weighting!r}")
        if weighting == "entmax" and not MIXTURE_EXPONENT_SOFTMAX < entmax_exponent <= MIXTURE_EXPONENT_SPARSEMAX:
            raise ValueError(f"entmax_exponent must lie in ({MIXTURE_EXPONENT_SOFTMAX}, {MIXTURE_EXPONENT_SPARSEMAX}], "
                             f"not {entmax_exponent}")
        self.statistics = tuple(statistics)
        self.weighting = weighting
        # The exponent the entmax weighting uses now. It is not a parameter and not saved in a state dict: under
        # annealing the trainer sets it per epoch from the schedule (set_entmax_exponent), so a checkpoint written
        # before entmax existed still loads, and the run record states the exponent of every epoch.
        self.entmax_exponent = float(entmax_exponent)
        if "power_mean" in self.statistics:
            self.log_power_mean_exponent = nn.Parameter(torch.zeros(num_node_types, propagation_channels))
        # starts near the mean, so an untrained mixture reproduces the original behaviour up to the divisor
        initial_logit = torch.full((num_node_types, len(self.statistics), propagation_channels), 0.0)
        if "mean" in self.statistics:
            initial_logit[:, self.statistics.index("mean"), :] = self.warm_start_gap(initial_mean_weight, len(self.statistics), weighting,
                                                                                     entmax_exponent=self.entmax_exponent)
        self.mixture_logit = nn.Parameter(initial_logit)

    def set_entmax_exponent(self, exponent: float) -> None:
        """Sets the exponent the entmax weighting uses from now on (the annealing schedule's hook)."""
        if self.weighting != "entmax":
            raise ValueError(f"only the entmax weighting has an exponent; this mixture is weighted by {self.weighting}")
        if not MIXTURE_EXPONENT_SOFTMAX < exponent <= MIXTURE_EXPONENT_SPARSEMAX:
            raise ValueError(f"the entmax exponent must lie in ({MIXTURE_EXPONENT_SOFTMAX}, {MIXTURE_EXPONENT_SPARSEMAX}], not {exponent}")
        self.entmax_exponent = float(exponent)

    def simplex_weight(self) -> Tensor:
        """The mixture weights [node types, statistics, channels] under this mixture's weighting."""
        if self.weighting == "softmax":
            return torch.softmax(self.mixture_logit, dim=1)
        if self.weighting == "sparsemax":
            return project_onto_simplex(self.mixture_logit, dim=1)
        return entmax(self.mixture_logit, self.entmax_exponent, dim=1)

    @staticmethod
    def warm_start_gap(initial_mean_weight: float, num_statistics: int, weighting: str,
                       entmax_exponent: float = DEFAULT_MIXTURE_ENTMAX_EXPONENT) -> float:
        """Logit gap that puts initial_mean_weight on the mean and spreads the rest evenly, under either weighting.

        The gap is solved for rather than chosen so the two weightings start from the same mixture, which a
        comparison between them needs. It also keeps sparsemax off its own boundary: with logits [a, b, ..., b],
        sparsemax keeps every statistic in its support only while a - b < 1, independent of the number of
        statistics, and outside the support a logit has exactly zero gradient, so a gap of 1 or more freezes
        the mixture at the mean for the whole of training. Requiring initial_mean_weight < 1 is the same bound:
        the sparsemax gap (num_statistics * w - 1) / (num_statistics - 1) is below 1 exactly when w is.
        """
        if num_statistics < 2:
            return 0.0
        if not 1.0 / num_statistics < initial_mean_weight < 1.0:
            raise ValueError(f"initial_mean_weight must be in (1/{num_statistics}, 1) so the mean is favoured and "
                             f"every statistic keeps a gradient, not {initial_mean_weight}")
        other_weight = (1.0 - initial_mean_weight) / (num_statistics - 1)
        if weighting == "sparsemax":
            return (num_statistics * initial_mean_weight - 1.0) / (num_statistics - 1)
        if weighting == "entmax":
            # with logits [a, b, ..., b], entmax gives (alpha - 1) a - threshold = w ** (alpha - 1) and
            # (alpha - 1) b - threshold = r ** (alpha - 1), so a - b = (w ** (alpha - 1) - r ** (alpha - 1)) / (alpha - 1).
            # At alpha = 2 this is the sparsemax gap above and as alpha -> 1 it tends to the softmax gap below.
            # Every r is positive, so every statistic starts inside the support and keeps a gradient.
            power = entmax_exponent - 1.0
            return (initial_mean_weight ** power - other_weight ** power) / power
        return math.log(initial_mean_weight / other_weight)

    def forward(self, relation_messages: Tensor, relation_feeds_node: Tensor, node_type_index: Tensor) -> Tensor:
        """relation_messages [R, N, B, C] already multiplied by their gains, relation_feeds_node [R, N]
        true where the relation has an edge into the node, node_type_index [N]; returns [N, B, C]."""
        feeding = relation_feeds_node[:, :, None, None].to(relation_messages.dtype)
        # a node with no incoming edge of any relation has no statistics to take, so its output is zero;
        # without this guard the median gathers the padding value and returns an infinity
        node_has_input = (feeding.sum(dim=0) > 0).to(relation_messages.dtype)
        num_feeding = feeding.sum(dim=0).clamp_min(1.0)
        masked = relation_messages * feeding

        relation_mean = masked.sum(dim=0) / num_feeding
        computed: list[Tensor] = []
        for statistic in self.statistics:
            if statistic == "mean":
                computed.append(relation_mean)
            elif statistic == "signed_maximum_magnitude":
                # the message furthest from zero, keeping its sign; odd, and it survives a cancellation
                largest = masked.abs().argmax(dim=0, keepdim=True)
                computed.append(masked.gather(0, largest).squeeze(0))
            elif statistic == "median":
                # the median of the feeding relations only: non-feeding entries are pushed to one end by
                # replacing them with the largest feeding magnitude plus one, then the median is read off
                # the feeding count rather than off the full relation axis
                padding = masked.abs().amax(dim=0, keepdim=True) + 1.0  # sorts above every real message
                ordered, _ = torch.where(feeding == 0, padding.expand_as(masked), masked).sort(dim=0)
                # num_feeding is [N, 1, 1], and gather does not broadcast its index, so the index is
                # expanded over the batch and channel axes; without it the median reads batch row 0 of
                # channel 0 and returns it for every row (and the stack below fails outright)
                index_shape = (1, *masked.shape[1:])  # [1, N, B, C]
                half_way = (num_feeding - 1) / 2
                lower_index = half_way.floor().long()[None].expand(index_shape)
                upper_index = half_way.ceil().long()[None].expand(index_shape)
                computed.append(0.5 * (ordered.gather(0, lower_index) + ordered.gather(0, upper_index)).squeeze(0))
            elif statistic == "power_mean":
                # sum_r m_r |m_r|^(p-1) / sum_r |m_r|^(p-1): the mean at p = 1, the dominant message as p grows
                exponent = torch.exp(self.log_power_mean_exponent)[node_type_index][None, :, None, :]  # [1, N, 1, C]
                magnitude = masked.abs().clamp_min(1e-30) ** (exponent - 1.0) * feeding
                computed.append((masked * magnitude).sum(dim=0) / magnitude.sum(dim=0).clamp_min(1e-30))
            else:  # signed_standard_deviation: population dispersion over the feeding relations, signed by the mean
                squared_deviation = ((relation_messages - relation_mean[None]) ** 2) * feeding
                dispersion = (squared_deviation.sum(dim=0) / num_feeding).clamp_min(0.0).sqrt()
                computed.append(torch.sign(relation_mean) * dispersion)

        stacked = torch.stack(computed, dim=0)  # [S, N, B, C]
        weight = self.simplex_weight()[node_type_index]  # [N, S, C]
        return (stacked * weight.permute(1, 0, 2)[:, :, None, :]).sum(dim=0) * node_has_input


class LinearResponseEncoder(nn.Module):
    def __init__(
        self,
        num_graph_nodes: int,
        relation_types: list[str],
        edge_source: Tensor,
        edge_target: Tensor,
        edge_relation: Tensor,
        edge_sign: Tensor,
        node_features: Tensor,
        node_state_dim: int,
        non_propagating_nodes: Tensor | None = None,
        cofactor_edges: Tensor | None = None,
        reversible_reactions: Tensor | None = None,
        num_propagation_steps: int = 8,
        fixed_point_tolerance: float | None = DEFAULT_FIXED_POINT_TOLERANCE,
        class_weight_rule: str = "limiting_step",
        input_weights: str = "positive",
        cache_class_bottlenecks: bool = True,
        cache_cone_reach: bool = True,
        ph_proton_node_index: Tensor | None = None,
        ph_compartment_of_node: Tensor | None = None,
        ph_compartment_names: list[str] | None = None,
        ph_node_ionisation_constants: Tensor | None = None,
        ph_compartment_resting_ph: Tensor | None = None,
        store_pool_node_index: Tensor | None = None,
        store_of_node: Tensor | None = None,
        store_names: list[str] | None = None,
        max_propagation_steps: int = DEFAULT_MAX_PROPAGATION_STEPS,
        propagation_channels: int = 4,
        response_scale: str = "linear",
        damping: float = 1.0,  # no damping, the owner's ruling of 7 December 2026; still settable for a transient reading
        contraction: float = 0.9,
        normalisation: str = "total_in_degree",
        cross_relation_aggregator: str = "mean",
        mixture_weighting: str = "sparsemax",
        mixture_entmax_exponent: float = DEFAULT_MIXTURE_ENTMAX_EXPONENT,
        node_type_index: Tensor | None = None,
        edge_signs: str = "graph",
        relation_gains: str = "per_relation",
        secondary_coupling_gain: str = "capped_by_primary",
        cell_class_weights: Tensor | None = None,
        channels_per_cell_class: int = 1,
        extracellular_pool_nodes: Tensor | None = None,
        shared_pool_classes: Tensor | None = None,
        num_descriptor_columns: int = 0,
        descriptor_columns_kept: Tensor | None = None,
        descriptor_treatment: str = "plain",
        seed_mask_partner_index: Tensor | None = None,
        entry_node_mask: Tensor | None = None,
        entry_relation_names: tuple[str, ...] = (),
        edge_weight: Tensor | None = None,
        propagate_edge_weight: bool = True,
        edge_gates: GateLayout | None = None,
        fixed_point_absolute_tolerance: float = DEFAULT_FIXED_POINT_ABSOLUTE_TOLERANCE,
        max_relaxation_steps: int = DEFAULT_MAX_RELAXATION_STEPS,
        anderson_memory: int = DEFAULT_ANDERSON_MEMORY,
        anderson_regularization: float = DEFAULT_ANDERSON_REGULARIZATION,
        adjoint_tolerance: float = DEFAULT_ADJOINT_TOLERANCE,
        adjoint_max_iterations: int = DEFAULT_ADJOINT_MAX_ITERATIONS,
        solve_dtype: torch.dtype | None = DEFAULT_SOLVE_DTYPE,
    ) -> None:
        """secondary_coupling_gain (decision 9.80, option (a); SECONDARY_COUPLING_GAINS): "capped_by_primary" makes the
        couples_secondary gain of each channel the couples_primary gain times sigmoid of the secondary relation's own
        gain logit, so it never exceeds the primary and the parameter count is unchanged (the default since 11 December
        2026, decision 9.172); "free" learns the two apart. The logits are drawn as before under either setting.

        edge_gates (decision 9.57, models/edge_gates.py): a learnable presence gate per graph edge pulled toward its
        evidence prior; with it the adjacency's values are recomputed each forward from the edges' weights times their
        gates, over the fixed entries laid out once here. Without it (the registered model) nothing below changes.

        propagate_edge_weight (decision 4.11, the owner on 13 October 2026: "4.11 yes: make the encoders agree like
        that") sends edge_weight into the propagation adjacency as well as the entry edges. Before this it scaled a
        drug's mechanism edges only, so item 13's six conductance weights were inert in this encoder while the
        message-passing one read them - the two registered encoders disagreed about the physics. False restores that.

        cache_cone_reach keeps each forward cone a cone normalisation walks, keyed on its seeds and the drug or allele
        nodes its perturbation seeds, as one byte per graph node; the cone depends on the graph alone, so the cache is
        never stale. False walks every batch's cones afresh.

        The fixed point (decision 9.157; "Running to a fixed point" at the top of this module and
        solve_to_the_fixed_point): fixed_point_tolerance and fixed_point_absolute_tolerance are the per-node settle
        test's relative and absolute parts, max_propagation_steps and max_relaxation_steps the caps on Anderson mixing's
        and the plain fallback's map evaluations, anderson_memory and anderson_regularization Anderson mixing's, and
        adjoint_tolerance and adjoint_max_iterations the implicit backward pass's. The two settle-test tolerances are
        the owner's ruling of 7 December 2026 (both 1e-12); the caps, Anderson mixing's settings and the adjoint's are
        engineering choices, provisional. solve_dtype is the number format the solve runs in, forward and backward,
        whatever the parameters' format (float64 by default, the owner's ruling of 2 December 2026), the response being
        cast back to the parameters' format; None solves in the parameters' format, and a format coarser than the
        parameters' is refused (check_solve_dtype). fixed_point_tolerance None runs num_propagation_steps rounds from
        h(0) = u instead, a transient reading, in the parameters' format."""
        super().__init__()
        self.register_buffer("seed_mask_partner_index", None if seed_mask_partner_index is None else seed_mask_partner_index.long(), persistent=False)
        num_graph_edges = len(edge_sign)  # the gates index the graph's edges, before the entry edges leave the arrays below
        kept_edge_position = torch.arange(num_graph_edges)
        entry_edges = None
        if entry_node_mask is None:
            if entry_relation_names:
                raise ValueError("entry relations need entry_node_mask, the nodes that exist only where they are seeded")
        else:
            if entry_node_mask.shape != (num_graph_nodes,):
                raise ValueError("entry_node_mask must have one entry per graph node")
            present_entry_relations = [name for name in entry_relation_names if name in relation_types]
            is_entry_edge = torch.zeros(len(edge_relation), dtype=torch.bool)
            for name in present_entry_relations:
                is_entry_edge |= edge_relation.long() == relation_types.index(name)
            if bool(is_entry_edge.any()) and not bool(entry_node_mask.bool()[edge_source.long()[is_entry_edge]].all()):
                raise ValueError("every edge of an entry relation must leave an entry node")
            weights = torch.ones(len(edge_relation)) if edge_weight is None else edge_weight.to(torch.float32)
            entry_edges = (edge_source.long()[is_entry_edge], edge_target.long()[is_entry_edge],
                           edge_sign.float()[is_entry_edge] * weights[is_entry_edge],
                           torch.as_tensor([present_entry_relations.index(relation_types[int(relation)]) for relation in edge_relation[is_entry_edge]], dtype=torch.long),
                           len(present_entry_relations))
            # the entry edges leave the arrays the normalised adjacency is built from; the relation list is unchanged
            edge_source, edge_target, edge_relation, edge_sign = edge_source[~is_entry_edge], edge_target[~is_entry_edge], edge_relation[~is_entry_edge], edge_sign[~is_entry_edge]
            kept_edge_position = kept_edge_position[~is_entry_edge]
            if cofactor_edges is not None:
                cofactor_edges = cofactor_edges[~is_entry_edge]
            if edge_weight is not None:  # the weight follows its edges out, so the adjacency still gets one per edge
                edge_weight = edge_weight[~is_entry_edge]
        # The carrier edges, keyed as set_bottleneck_edge_demand_from_edges keys a stated edge: (relation, target, source)
        # under the graph's own relation. The stack holds a carrier edge under cosubstrate_of or coproduct_of
        # (expanded_adjacency_entries), so the setter moves its stated coefficient to that relation (decision 9.189).
        carrier_edge_stated_key = torch.empty(0, dtype=torch.long)
        if cofactor_edges is not None and SUBSTRATE_RELATION in relation_types and PRODUCT_RELATION in relation_types:
            is_carrier_edge = cofactor_edges.bool()
            carrier_edge_stated_key = torch.unique(
                (edge_relation.long()[is_carrier_edge] * num_graph_nodes + edge_target.long()[is_carrier_edge]) * num_graph_nodes
                + edge_source.long()[is_carrier_edge])
        self.register_buffer("carrier_edge_stated_key", carrier_edge_stated_key, persistent=False)
        self.register_buffer("entry_node_mask", None if entry_node_mask is None else entry_node_mask.bool(), persistent=False)
        self.register_buffer("entry_edge_source", None if entry_edges is None else entry_edges[0], persistent=False)
        self.register_buffer("entry_edge_target", None if entry_edges is None else entry_edges[1], persistent=False)
        self.register_buffer("entry_edge_signed_weight", None if entry_edges is None else entry_edges[2], persistent=False)
        self.register_buffer("entry_edge_relation", None if entry_edges is None else entry_edges[3], persistent=False)
        num_entry_relations = 0 if entry_edges is None else entry_edges[4]
        if node_features.shape[0] != num_graph_nodes:
            raise ValueError("node_features must have one row per graph node")
        check_descriptor_treatment(descriptor_treatment, num_descriptor_columns, node_features.shape[1])
        self.descriptor_treatment = descriptor_treatment
        self.num_descriptor_columns = num_descriptor_columns
        if not 0.0 < damping <= 1.0 or not 0.0 < contraction < 1.0:
            raise ValueError("damping must be in (0, 1] and contraction in (0, 1)")
        self.num_graph_nodes = num_graph_nodes
        self.node_state_dim = node_state_dim
        self.num_propagation_steps = num_propagation_steps
        if fixed_point_tolerance is not None and fixed_point_tolerance <= 0:
            raise ValueError("fixed_point_tolerance must be positive, or None to run a fixed number of rounds")
        if fixed_point_absolute_tolerance < 0:
            raise ValueError("fixed_point_absolute_tolerance must be zero or more")
        if max_propagation_steps < 1:
            raise ValueError("max_propagation_steps must be at least 1")
        if max_relaxation_steps < 1:
            raise ValueError("max_relaxation_steps must be at least 1")
        if anderson_memory < 0 or int(anderson_memory) != anderson_memory:
            raise ValueError("anderson_memory must be a whole number, zero or more")
        if anderson_regularization < 0:
            raise ValueError("anderson_regularization must be zero or more")
        if not adjoint_tolerance > 0 or adjoint_max_iterations < 1:
            raise ValueError("adjoint_tolerance must be positive and adjoint_max_iterations at least 1")
        if solve_dtype is not None and not (isinstance(solve_dtype, torch.dtype) and solve_dtype.is_floating_point):
            raise ValueError("solve_dtype must be a floating-point torch dtype, or None to solve in the parameters' format")
        # the root-finder of decision 9.157 and its settings: "Running to a fixed point" at the top of this module and
        # solve_to_the_fixed_point
        self.fixed_point_tolerance = fixed_point_tolerance
        self.fixed_point_absolute_tolerance = fixed_point_absolute_tolerance
        self.max_propagation_steps = max_propagation_steps
        self.max_relaxation_steps = max_relaxation_steps
        self.anderson_memory = int(anderson_memory)
        self.anderson_regularization = anderson_regularization
        self.adjoint_settings = AdjointSettings(memory=int(anderson_memory), regularization=anderson_regularization,
                                                tolerance=adjoint_tolerance, iteration_cap=int(adjoint_max_iterations))
        self.solve_dtype = solve_dtype
        # for the run record: the map evaluations the last call made (rounds on a fixed count), and whether it
        # settled (True or False under the root-finder, None on a fixed count of rounds); the last root-finder call's
        # counts, and the backward solves run since that call began (solve_to_the_fixed_point); and, over every
        # root-finder call since construction, how many there were and how many left a perturbation unsettled, so a
        # batch that failed mid-run is not lost to the last call
        self.propagation_steps_taken = 0
        self.propagation_settled: bool | None = None
        self.propagation_solve_record: dict | None = None
        self.adjoint_solve_record: list[dict] = []
        self.propagation_calls = 0
        self.propagation_unsettled_calls = 0
        if class_weight_rule not in CLASS_WEIGHT_RULES:
            raise ValueError(f"class_weight_rule must be one of {CLASS_WEIGHT_RULES}, not {class_weight_rule!r}")
        self.class_weight_rule = class_weight_rule
        if input_weights not in INPUT_WEIGHT_FORMS:
            raise ValueError(f"input_weights must be one of {INPUT_WEIGHT_FORMS}, not {input_weights!r}")
        self.input_weights = input_weights
        self.cache_class_bottlenecks = cache_class_bottlenecks
        # compartment pH (see PH_SENSITIVITY_TARGET_ARGUMENT). Both tensors or neither; a node whose compartment index
        # is -1 (none, or several, as a transport reaction has) takes no pH weight.
        self.ph_compartment_names = list(ph_compartment_names or [])
        if (ph_proton_node_index is None) != (ph_compartment_of_node is None):
            raise ValueError("ph_proton_node_index and ph_compartment_of_node are given together or not at all")
        if ph_proton_node_index is None:
            self.ph_proton_node_index = self.ph_compartment_of_node = self.log_ph_sensitivity = self.ph_activity_width_logit = None
            self.ph_node_ionisation_constants = self.ph_compartment_resting_ph = None
        else:
            if ph_compartment_of_node.shape[0] != num_graph_nodes:
                raise ValueError("ph_compartment_of_node needs one entry per graph node")
            if int(ph_compartment_of_node.max()) >= ph_proton_node_index.shape[0]:
                raise ValueError("ph_compartment_of_node indexes a compartment with no proton node")
            if self.ph_compartment_names and len(self.ph_compartment_names) != ph_proton_node_index.shape[0]:
                raise ValueError("ph_compartment_names must name one compartment per proton node")
            self.register_buffer("ph_proton_node_index", ph_proton_node_index.long(), persistent=False)
            self.register_buffer("ph_compartment_of_node", ph_compartment_of_node.long(), persistent=False)
            self.log_ph_sensitivity = nn.Parameter(torch.zeros(ph_proton_node_index.shape[0]))
            # w of each compartment's pH-activity curve, the pH distance at which activity falls to 1/e (see
            # DEFAULT_PH_ACTIVITY_WIDTH); one per compartment and learned inside PH_ACTIVITY_WIDTH_BOUNDS through the
            # logit of its place between them (ph_activity_width), with the optimum taken as the compartment's resting
            # pH because no per-reaction pH optimum exists at the scale of this graph
            low, high = PH_ACTIVITY_WIDTH_BOUNDS
            self.ph_activity_width_logit = nn.Parameter(torch.full(
                (ph_proton_node_index.shape[0],), math.log((DEFAULT_PH_ACTIVITY_WIDTH - low) / (high - DEFAULT_PH_ACTIVITY_WIDTH))))
            self.ph_sensitivity_calibrated = False
            self.compartment_ph_sensitivity_report: dict[str, float] | None = None
            # The two ionisation constants a node carries, [N, 2], not-a-number on both entries where none is sourced
            # for it (decision 9.200, ruled 29 December 2026). They are set from the sourced range by the data layer
            # and never learned, so they are buffers and not parameters; a node that has them takes
            # `two_ionisation_ph_weight_from_rest`, its activity at the compartment's shifted pH over its activity at
            # the compartment's resting pH, in place of the per-compartment Gaussian, and a node without them keeps
            # that Gaussian, which stays S3a's registered fallback. Absolute pH is why the resting values are needed
            # here: the Gaussian is a function of the shift alone and cancels them, the bell is not
            # (graph/compartment_resting_ph.py holds the values and their provenance).
            if ph_node_ionisation_constants is None:
                self.ph_node_ionisation_constants = None
            else:
                if tuple(ph_node_ionisation_constants.shape) != (num_graph_nodes, 2):
                    raise ValueError("ph_node_ionisation_constants needs one pair of constants per graph node")
                if ph_compartment_resting_ph is None:
                    raise ValueError("ph_node_ionisation_constants needs ph_compartment_resting_ph, since the bell is a "
                                     "function of absolute pH and not of the shift alone")
                sourced = ~torch.isnan(ph_node_ionisation_constants)
                if not bool((sourced[:, 0] == sourced[:, 1]).all()):
                    raise ValueError("a node takes both ionisation constants or neither")
                both = ph_node_ionisation_constants[sourced[:, 0]]
                if both.numel() and not bool((both[:, 0] < both[:, 1]).all()):
                    raise ValueError("the acid constant of a node must be below its alkaline constant")
                self.register_buffer("ph_node_ionisation_constants", ph_node_ionisation_constants.float(), persistent=False)
            if ph_compartment_resting_ph is None:
                self.ph_compartment_resting_ph = None
            else:
                if ph_compartment_resting_ph.shape[0] != ph_proton_node_index.shape[0]:
                    raise ValueError("ph_compartment_resting_ph needs one resting pH per proton node")
                self.register_buffer("ph_compartment_resting_ph", ph_compartment_resting_ph.float(), persistent=False)
        # the calcium stores (see STORE_SENSITIVITY_TARGET_ARGUMENT). Both tensors or neither; a node whose store index
        # is -1 (every node but the release reactions of a store) takes no store weight.
        self.store_names = list(store_names or [])
        if (store_pool_node_index is None) != (store_of_node is None):
            raise ValueError("store_pool_node_index and store_of_node are given together or not at all")
        if store_pool_node_index is None:
            self.store_pool_node_index = self.store_of_node = self.log_store_sensitivity = None
        else:
            if store_of_node.shape[0] != num_graph_nodes:
                raise ValueError("store_of_node needs one entry per graph node")
            if int(store_of_node.max()) >= store_pool_node_index.shape[0]:
                raise ValueError("store_of_node indexes a store with no pool node")
            if self.store_names and len(self.store_names) != store_pool_node_index.shape[0]:
                raise ValueError("store_names must name one store per pool node")
            self.register_buffer("store_pool_node_index", store_pool_node_index.long(), persistent=False)
            self.register_buffer("store_of_node", store_of_node.long(), persistent=False)
            self.log_store_sensitivity = nn.Parameter(torch.zeros(store_pool_node_index.shape[0]))
            self.store_sensitivity_calibrated = False
            self.calcium_store_sensitivity_report: dict[str, float] | None = None
        self.class_bottleneck_cache: dict[tuple[int, ...], Tensor] = {}  # seeds -> [N, K]; see cached_class_bottleneck
        self.damping = damping
        if cross_relation_aggregator not in CROSS_RELATION_AGGREGATORS:
            raise ValueError(f"cross_relation_aggregator must be one of {CROSS_RELATION_AGGREGATORS}, not {cross_relation_aggregator!r}")
        self.cross_relation_aggregator = cross_relation_aggregator
        uses_mixture = cross_relation_aggregator == "softmax_mixture"
        if normalisation not in NORMALISATIONS:
            raise ValueError(f"normalisation must be one of {NORMALISATIONS}, not {normalisation!r}")
        if normalisation in CONE_NORMALISATIONS:
            # the cone rescale multiplies each compressed row's message, which only the mean across relations forms
            if uses_mixture:
                raise ValueError(f"{normalisation} rescales the rows of the mean across relations; the softmax_mixture aggregator forms per-relation "
                                 "messages instead, so use cross_relation_aggregator='mean' or another normalisation")
            # the gated values carry their own divisor, recomputed from the gated weights each step; a cone divisor
            # would have to be recomputed from the same gated weights per column, which is not built
            if edge_gates is not None:
                raise ValueError(f"{normalisation} is not built for edge gates; use total_in_degree or in_degree with gates")
        self.normalisation = normalisation
        stacked_adjacency, relation_names = self.signed_stacked_adjacency(num_graph_nodes, relation_types, edge_source, edge_target, edge_relation, edge_sign,
                                                                          non_propagating_nodes, cofactor_edges, normalisation,
                                                                          divide_by_relations_feeding=not uses_mixture, edge_signs=edge_signs,
                                                                          reversible_reactions=reversible_reactions,
                                                                          edge_weight=edge_weight if propagate_edge_weight else None)
        self.relation_names = relation_names
        self.register_buffer("stacked_adjacency", stacked_adjacency, persistent=False)
        self.edge_gates = edge_gates
        # the binary pass of decision 9.62 collects each forward's gated values and reads their gradients afterwards
        self.collect_flip_gradients = False
        self.flip_collection: list[Tensor] = []
        if edge_gates is not None:
            if normalisation == "spectral":
                raise ValueError("edge gates recompute the adjacency each step; the spectral normalisation's power iteration is not repeated per step, so use total_in_degree or in_degree")
            if edge_gates.num_edges != num_graph_edges:
                raise ValueError(f"edge_gates has {edge_gates.num_edges} edges and the graph {num_graph_edges}")
            entries = self.expanded_adjacency_entries(num_graph_nodes, relation_types, edge_source, edge_target, edge_relation, edge_sign, non_propagating_nodes,
                                                      cofactor_edges, edge_signs, reversible_reactions, edge_weight if propagate_edge_weight else None)
            if entries["relation_names"] != relation_names:
                raise ValueError("the gated entries name other relations than the adjacency; the two layouts must agree")
            # an entry's origin indexes the arrays above, which lack the entry edges; the gates index the graph's edges
            entries["origin"] = kept_edge_position[entries["origin"]]
            for name in ("row", "source", "target", "sign", "weight", "origin"):
                self.register_buffer(f"gate_entry_{name}", entries[name], persistent=False)
            edge_gates.set_read_edges(torch.unique(entries["origin"]))  # an entry edge is delivered apart and is not gated
            key = entries["row"] * num_graph_nodes + entries["source"]
            slot_keys, slot = torch.unique(key, return_inverse=True)  # sorted: the coalesced (row-major) order of stacked_adjacency
            slot_rows = torch.div(slot_keys, num_graph_nodes, rounding_mode="floor")
            gate_nonempty_rows = torch.unique(slot_rows)
            self.register_buffer("gate_entry_slot", slot, persistent=False)
            self.register_buffer("gate_slot_indices", torch.stack([slot_rows, slot_keys % num_graph_nodes]), persistent=False)
            self.register_buffer("gate_slot_compressed_row", torch.searchsorted(gate_nonempty_rows, slot_rows), persistent=False)
            self.gate_normalisation = normalisation
            self.gate_divide_by_relations_feeding = not uses_mixture
            self.gate_num_rows = len(gate_nonempty_rows)
            # the transposed layouts the gated product's backward reads (edge_gates.SparseValuesProduct)
            compressed_indices = torch.stack([self.gate_slot_compressed_row, self.gate_slot_indices[1]])
            for name, indices, num_rows in (("compressed", compressed_indices, self.gate_num_rows), ("stacked", self.gate_slot_indices, len(relation_names) * num_graph_nodes)):
                transposed_indices, transposed_order = sparse_layout(indices, num_rows)
                self.register_buffer(f"gate_{name}_indices", indices, persistent=False)
                self.register_buffer(f"gate_{name}_transposed_indices", transposed_indices, persistent=False)
                self.register_buffer(f"gate_{name}_transposed_order", transposed_order, persistent=False)
        # the stacked rows that hold an edge, as their own matrix [K, N] with the relation and target of each row: with the
        # mean across relations the response sums the rows' messages times their relation's gain into their targets, so
        # the product needs only these K rows (54,982 of 700,435 on graph_full_neuronal) instead of all R * N
        coalesced = stacked_adjacency.coalesce()
        nonempty_rows, compressed_row = torch.unique(coalesced.indices()[0], return_inverse=True)
        self.register_buffer("compressed_adjacency", torch.sparse_coo_tensor(torch.stack([compressed_row, coalesced.indices()[1]]), coalesced.values(),
                                                                             (len(nonempty_rows), num_graph_nodes)).coalesce(), persistent=False)
        self.register_buffer("row_relation_index", torch.div(nonempty_rows, num_graph_nodes, rounding_mode="floor"), persistent=False)
        self.register_buffer("row_target_index", nonempty_rows % num_graph_nodes, persistent=False)
        # the edge structure the bottleneck pass walks, taken from the same adjacency so the two agree about which
        # edges exist; a bottleneck cares only whether a route exists, so signs, weights and the in-degree divisor
        # play no part in it
        self.register_buffer("bottleneck_edge_source", coalesced.indices()[1], persistent=False)
        self.register_buffer("bottleneck_edge_target", coalesced.indices()[0] % num_graph_nodes, persistent=False)
        # with hard gates (decision 9.62) the bottleneck walks only the open edges, so it needs each of its entries' slot
        # among the gated values; both are the coalesced entries of one stacked adjacency, in its order
        self.register_buffer("bottleneck_entry_slot", None, persistent=False)
        if edge_gates is not None:
            gate_keys = self.gate_slot_indices[0] * num_graph_nodes + self.gate_slot_indices[1]
            bottleneck_keys = coalesced.indices()[0] * num_graph_nodes + coalesced.indices()[1]
            position = torch.searchsorted(gate_keys, bottleneck_keys).clamp_max(max(len(gate_keys) - 1, 0))
            if len(gate_keys) and not torch.equal(gate_keys[position], bottleneck_keys):
                raise ValueError("the bottleneck walks an adjacency entry the gated layout does not hold")
            self.bottleneck_entry_slot = position
        self.register_buffer("bottleneck_edge_relation", torch.div(coalesced.indices()[0], num_graph_nodes, rounding_mode="floor"),
                             persistent=False)  # which relation each entry came from, so a stated coefficient can be found
        # A drug's mechanism edges (the entry relations) left the arrays of the normalised adjacency above and are added on
        # their own in the propagation; they are routes all the same, so the bottleneck walks them too. Until 17 October
        # 2026 it did not, so every node past a drug's entry node had a bottleneck of 0 and the limiting-step rule multiplied
        # the drug's whole response by it: on the v5 graph a drug's response was nonzero at its entry node only. They are
        # appended after the adjacency's entries and are never gated (bottleneck_open_entries).
        self.bottleneck_entry_edge_count = 0
        if entry_edges is not None and len(entry_edges[0]):
            entry_relation_index = torch.as_tensor([relation_types.index(present_entry_relations[int(local)]) for local in entry_edges[3]],
                                                   dtype=torch.long)
            self.bottleneck_edge_source = torch.cat([self.bottleneck_edge_source, entry_edges[0].long()])
            self.bottleneck_edge_target = torch.cat([self.bottleneck_edge_target, entry_edges[1].long()])
            self.bottleneck_edge_relation = torch.cat([self.bottleneck_edge_relation, entry_relation_index])
            self.bottleneck_entry_edge_count = int(len(entry_edges[0]))
        # how many copies of the source a step consumes, which is that participant's stoichiometry. The graph does not
        # carry it on its edges yet, so this stays None and every demand is 1; see class_bottleneck.
        self.register_buffer("bottleneck_edge_demand", None, persistent=False)
        # The forward-cone divisor (CONE_NORMALISATIONS). The static adjacency holds total_in_degree values, sign * w /
        # total[target], and a column's cone divisor at a target is the sum of w over the entering entries whose source
        # the column reaches, so multiplying a row's message by total / cone gives sign * w / cone exactly. The weight
        # matrix is those same entries and weights as [target, source], so one product with a column's reached mask is
        # that column's divisor; the walk matrix is its structure, keeping only entries that can carry (weight > 0).
        # A mechanism edge carries no divisor (it is added on its own in response), so it enters the walk and not the
        # divisor, and only where its sign is nonzero, since a sign-0 mechanism edge sends nothing.
        self.cache_cone_reach = cache_cone_reach
        self.cone_reach_cache: dict[tuple, Tensor] = {}  # (seeds, seeded entry nodes) -> [N] bool; see cone_reach
        for name in ("cone_weight_matrix", "cone_walk_matrix", "cone_total_in_degree", "cone_entry_edge_source", "cone_entry_edge_target"):
            self.register_buffer(name, None, persistent=False)
        if normalisation in CONE_NORMALISATIONS:
            cone_entries = self.expanded_adjacency_entries(num_graph_nodes, relation_types, edge_source, edge_target, edge_relation, edge_sign,
                                                           non_propagating_nodes, cofactor_edges, edge_signs, reversible_reactions,
                                                           edge_weight if propagate_edge_weight else None)
            target_and_source = torch.stack([cone_entries["target"], cone_entries["source"]])
            self.cone_weight_matrix = torch.sparse_coo_tensor(target_and_source, cone_entries["weight"], (num_graph_nodes, num_graph_nodes)).coalesce()
            # the same sum, in the same order, as the total_in_degree divisor of normalised_adjacency_values
            self.cone_total_in_degree = torch.zeros(num_graph_nodes, dtype=cone_entries["weight"].dtype).index_add(0, cone_entries["target"], cone_entries["weight"])
            can_carry = cone_entries["weight"] > 0
            walk_pattern = torch.sparse_coo_tensor(target_and_source[:, can_carry], torch.ones(int(can_carry.sum())), (num_graph_nodes, num_graph_nodes)).coalesce()
            self.cone_walk_matrix = torch.sparse_coo_tensor(walk_pattern.indices(), torch.ones_like(walk_pattern.values()), walk_pattern.shape).coalesce()
            if self.entry_edge_source is not None:
                sends = self.entry_edge_signed_weight != 0
                self.cone_entry_edge_source = self.entry_edge_source[sends]
                self.cone_entry_edge_target = self.entry_edge_target[sends]
        self.register_buffer("node_features", node_features.to(torch.float32), persistent=False)
        self.register_buffer("relation_is_unsigned", torch.tensor([name in UNSIGNED_RELATIONS and edge_signs == "graph" for name in relation_names]),
                             persistent=False)
        self.maximum_gain = contraction
        if cell_class_weights is not None:  # propagation_channels is then K * channels_per_cell_class; see the module docstring
            cell_class_weights = cell_class_weights.to(torch.float32)
            if cell_class_weights.dim() != 2 or cell_class_weights.shape[0] != num_graph_nodes:
                raise ValueError("cell_class_weights must be [num_graph_nodes, num_cell_classes]")
            if bool((cell_class_weights < 0).any()) or bool((cell_class_weights > 1).any()):
                raise ValueError("cell_class_weights must lie in [0, 1], or the iteration may not contract")
            self.num_cell_classes = cell_class_weights.shape[1]
            self.channels_per_cell_class = channels_per_cell_class
            propagation_channels = self.num_cell_classes * channels_per_cell_class
            self.register_buffer("channel_node_weight", cell_class_weights.repeat_interleave(channels_per_cell_class, dim=1), persistent=False)  # [N, P], class-major
            # the same weights before the per-class channels are repeated out of them, [N, K]: the limiting-step rule reads these,
            # because every channel of one class carries that class's weight and a bottleneck over identical weights is the same
            # bottleneck, so running the pass per class instead of per channel costs channels_per_cell_class times less
            self.register_buffer("cell_class_node_weight", cell_class_weights, persistent=False)
        else:
            self.num_cell_classes, self.channels_per_cell_class = 0, 0
            self.channel_node_weight = self.cell_class_node_weight = None
        if extracellular_pool_nodes is not None:
            if cell_class_weights is None:
                raise ValueError("extracellular_pool_nodes needs cell_class_weights")
            pooled_classes = torch.ones(self.num_cell_classes, dtype=torch.bool) if shared_pool_classes is None else shared_pool_classes.bool()
            if pooled_classes.shape[0] != self.num_cell_classes or int(pooled_classes.sum()) < 2:
                raise ValueError("shared_pool_classes must name at least two of the cell classes")
            self.register_buffer("extracellular_pool_nodes", extracellular_pool_nodes.bool(), persistent=False)
            self.register_buffer("shared_pool_classes", pooled_classes, persistent=False)
        else:
            self.extracellular_pool_nodes = None
            self.shared_pool_classes = None
        self.propagation_channels = propagation_channels
        if response_scale not in ("linear", "signed_log"):
            raise ValueError("response_scale must be 'linear' or 'signed_log'")
        self.response_scale = response_scale
        self.log_response_scale = nn.Parameter(torch.full((propagation_channels,), INITIAL_LOG_RESPONSE_SCALE)) if response_scale == "signed_log" else None
        if relation_gains not in RELATION_GAINS:
            raise ValueError(f"relation_gains must be one of {RELATION_GAINS}, not {relation_gains!r}")
        self.relation_gains = relation_gains
        initial_gain_logit = torch.randn(1 if relation_gains == "shared" else len(relation_names), propagation_channels)  # spread so channels start at different time scales
        for carrier_relation in (COSUBSTRATE_RELATION, COPRODUCT_RELATION):
            if carrier_relation in relation_names and relation_gains == "per_relation":  # carrier pools are recycled and buffered: coupling through them starts weak (gain about 0.04)
                initial_gain_logit[relation_names.index(carrier_relation)] += CARRIER_INITIAL_GAIN_LOGIT_OFFSET
        self.gain_logit = nn.Parameter(initial_gain_logit)
        if secondary_coupling_gain not in SECONDARY_COUPLING_GAINS:
            raise ValueError(f"secondary_coupling_gain must be one of {SECONDARY_COUPLING_GAINS}, not {secondary_coupling_gain!r}")
        self.secondary_coupling_gain = secondary_coupling_gain
        # (primary row, secondary row) of the relation gains when the cap of decision 9.80 (a) applies, else None
        self.capped_coupling_rows: tuple[int, int] | None = None
        if secondary_coupling_gain == "capped_by_primary" and relation_gains == "per_relation" and COUPLES_SECONDARY_RELATION in relation_names:
            if COUPLES_PRIMARY_RELATION not in relation_names:
                raise ValueError(f"secondary_coupling_gain 'capped_by_primary' needs {COUPLES_PRIMARY_RELATION} beside {COUPLES_SECONDARY_RELATION}")
            self.capped_coupling_rows = (relation_names.index(COUPLES_PRIMARY_RELATION), relation_names.index(COUPLES_SECONDARY_RELATION))
        if input_weights == "positive":  # one shared starting value, so no class starts out weighing more in the pool
            self.log_input_weight = nn.Parameter(torch.full((propagation_channels,), -0.5 * math.log(propagation_channels)))
        else:
            self.input_weight = nn.Parameter(torch.randn(propagation_channels) / propagation_channels**0.5)
        self.channel_expansion = nn.Parameter(torch.randn(propagation_channels, node_state_dim) / propagation_channels**0.5)
        if descriptor_treatment == "zero_init_slow":
            self.num_structural_columns = node_features.shape[1] - num_descriptor_columns
            self.output_gate = nn.Linear(self.num_structural_columns, node_state_dim)
            self.descriptor_gate = nn.Linear(num_descriptor_columns, node_state_dim, bias=False)
            nn.init.zeros_(self.descriptor_gate.weight)
        else:
            self.output_gate = nn.Linear(node_features.shape[1], node_state_dim)
            self.descriptor_gate = None
        if descriptor_treatment == "seed_masked":
            self.register_buffer("node_features_without_descriptors", features_without_descriptors(self.node_features, num_descriptor_columns, descriptor_columns_kept), persistent=False)
        if uses_mixture:
            rows_with_an_edge = torch.zeros(len(relation_names) * num_graph_nodes, dtype=torch.bool)
            rows_with_an_edge[stacked_adjacency.coalesce().indices()[0]] = True
            self.register_buffer("relation_feeds_node", rows_with_an_edge.view(len(relation_names), num_graph_nodes), persistent=False)
            # with no node types given, every node shares one set of mixture weights
            given_types = torch.zeros(num_graph_nodes, dtype=torch.long) if node_type_index is None else node_type_index.long()
            if given_types.shape[0] != num_graph_nodes:
                raise ValueError("node_type_index must have one entry per graph node")
            self.register_buffer("node_type_index", given_types, persistent=False)
            self.cross_relation_mixture = CrossRelationAggregator(int(given_types.max()) + 1, propagation_channels,
                                                                  weighting=mixture_weighting, entmax_exponent=mixture_entmax_exponent)
        else:
            self.cross_relation_mixture = None
        # created last and only with entry edges, so an encoder without them draws the parameters it always drew
        self.entry_gain_logit = nn.Parameter(torch.randn(num_entry_relations, propagation_channels)) if num_entry_relations else None
        self.check_solve_dtype()

    def check_solve_dtype(self) -> None:
        """Raises ValueError when solve_dtype is coarser than the parameters' format (float32 under float64 parameters,
        or float16 or bfloat16 under float32 ones). The round's coefficients are computed in the parameters' format and
        promoted into the solve, which works only when the solve's format holds the parameters' exactly; a coarser one
        would mix the two formats in the sparse products, which refuse it. Checked at construction and again by each
        solve, since the parameters' format can change afterwards (module.to)."""
        parameters_dtype = self.gain_logit.dtype
        if self.solve_dtype is not None and torch.promote_types(self.solve_dtype, parameters_dtype) != self.solve_dtype:
            raise ValueError(f"solve_dtype {self.solve_dtype} is coarser than the parameters' format {parameters_dtype}: give a "
                             "solve_dtype at least as fine as the parameters' format, or None to solve in it")

    @staticmethod
    def spectral_radius_of_unsigned_aggregate(num_graph_nodes: int, source: Tensor, target: Tensor, iterations: int = 200) -> float:
        """Largest eigenvalue magnitude of the unsigned aggregate adjacency M, where M[target, source] counts the edges
        from source to target over every relation. M is non-negative, so its Perron root is the largest eigenvalue and
        a power iteration from a positive start converges to it. This is what the spectral normalisation divides by:
        with entries scaled to give rho(sum_r |S_r|) = 1, the gain-weighted operator obeys
        rho(sum_r gain_r S_r) <= max_r |gain_r|, so the existing contraction bound on the gains still makes the
        iteration a contraction without dividing any node's input by its own in-degree."""
        aggregate = torch.sparse_coo_tensor(torch.stack([target.long(), source.long()]), torch.ones(len(source)),
                                            (num_graph_nodes, num_graph_nodes)).coalesce()
        vector = torch.full((num_graph_nodes,), num_graph_nodes ** -0.5)
        radius = 0.0
        for _ in range(iterations):
            product = torch.sparse.mm(aggregate, vector[:, None]).squeeze(1)
            norm = float(product.norm())
            if norm == 0.0:
                return 0.0
            vector, previous_radius = product / norm, radius
            radius = norm
            if abs(radius - previous_radius) <= 1e-9 * max(radius, 1.0):
                break
        return radius

    @staticmethod
    def signed_stacked_adjacency(num_graph_nodes: int, relation_types: list[str], edge_source: Tensor, edge_target: Tensor,
                                 edge_relation: Tensor, edge_sign: Tensor, non_propagating_nodes: Tensor | None = None,
                                 cofactor_edges: Tensor | None = None, normalisation: str = "total_in_degree",
                                 divide_by_relations_feeding: bool = True, edge_signs: str = "graph",
                                 reversible_reactions: Tensor | None = None,
                                 edge_weight: Tensor | None = None) -> tuple[Tensor, list[str]]:
        """All relations' signed, normalised adjacencies stacked into one sparse [R * N, N] matrix, with the derived
        depletes_substrate relation appended, carrier edges moved to relations of their own when cofactor_edges is
        given, and edges leaving a non-propagating node dropped; returns the matrix and the relation names in stack order.

        edge_weight (decision 4.11, built 14 October 2026) is a per-edge magnitude, item 13's conductances among them.
        It enters as a **share**, weighting the edge and its destination's divisor together, so that an unsigned row
        still sums to 1: `sign * w / sum(w at the target)` rather than `sign * w / count at the target`. That is both
        what item 28 requires - the same contraction and no global shrink - and what the physics asks for, since the
        Millman equation the electrical layer linearises uses conductance *fractions* `g_ion / g_total` and not
        absolute conductances. With every weight 1 it reduces exactly to the unweighted form, so a graph with no
        weight column builds the adjacency it always built. A derived relation inherits its parent edge's weight:
        `depletes_substrate` takes the substrate edge's and `product_opposes` the product edge's, because each is the
        same physical edge read in the other direction.

        Built as two steps (16 October 2026, for the edge gates of decision 9.57): expanded_adjacency_entries lays out
        every entry and the graph edge it came from, normalised_adjacency_values computes the values from the weights.
        A gated encoder keeps the entries and recomputes only the values each step; this function is the two composed,
        with the same operations in the same order as before the split."""
        entries = LinearResponseEncoder.expanded_adjacency_entries(num_graph_nodes, relation_types, edge_source, edge_target, edge_relation, edge_sign,
                                                                    non_propagating_nodes, cofactor_edges, edge_signs, reversible_reactions, edge_weight)
        values = LinearResponseEncoder.normalised_adjacency_values(entries, num_graph_nodes, normalisation, divide_by_relations_feeding)
        stacked = torch.sparse_coo_tensor(torch.stack([entries["row"], entries["source"]]), values,
                                          (len(entries["relation_names"]) * num_graph_nodes, num_graph_nodes)).coalesce()
        return stacked, entries["relation_names"]

    @staticmethod
    def expanded_adjacency_entries(num_graph_nodes: int, relation_types: list[str], edge_source: Tensor, edge_target: Tensor,
                                   edge_relation: Tensor, edge_sign: Tensor, non_propagating_nodes: Tensor | None = None,
                                   cofactor_edges: Tensor | None = None, edge_signs: str = "graph",
                                   reversible_reactions: Tensor | None = None, edge_weight: Tensor | None = None) -> dict:
        """Every entry of the stacked adjacency before normalisation: row (relation * N + target), source, target,
        relation, sign, weight, and origin, the index of the graph edge the entry was read from (a derived relation's
        entry points at its parent edge), with the relation names in stack order."""
        edge_relation = edge_relation.long().clone()
        relation_names = list(relation_types)
        if cofactor_edges is not None and SUBSTRATE_RELATION in relation_types and PRODUCT_RELATION in relation_types:
            cofactor_edges = cofactor_edges.bool()
            for main_relation, carrier_relation in ((SUBSTRATE_RELATION, COSUBSTRATE_RELATION), (PRODUCT_RELATION, COPRODUCT_RELATION)):
                relation_names.append(carrier_relation)
                edge_relation[cofactor_edges & (edge_relation == relation_types.index(main_relation))] = len(relation_names) - 1
        weights_of_edges = (torch.ones_like(edge_sign, dtype=torch.float32) if edge_weight is None
                            else torch.as_tensor(edge_weight, dtype=torch.float32).reshape(-1).clamp_min(0.0))
        if weights_of_edges.shape != edge_sign.shape:
            raise ValueError("edge_weight needs one value per edge")
        edge_index = torch.arange(len(edge_sign))
        sources, targets, relations, signs = [edge_source.long()], [edge_target.long()], [edge_relation], [edge_sign.float()]
        weights, origins = [weights_of_edges], [edge_index]
        for forward_relation, depletion_relation in ((SUBSTRATE_RELATION, DEPLETES_SUBSTRATE_RELATION),):  # carriers get none (module docstring)
            if forward_relation not in relation_names:
                continue
            forward_edges = edge_relation == relation_names.index(forward_relation)
            relation_names.append(depletion_relation)
            sources.append(edge_target[forward_edges].long())
            targets.append(edge_source[forward_edges].long())
            relations.append(torch.full((int(forward_edges.sum()),), len(relation_names) - 1, dtype=torch.long))
            signs.append(-torch.ones(int(forward_edges.sum())))
            weights.append(weights_of_edges[forward_edges])
            origins.append(edge_index[forward_edges])
        if reversible_reactions is not None and PRODUCT_RELATION in relation_names and SUBSTRATE_RELATION in relation_names:
            reversible = reversible_reactions.bool()
            product_edges = (edge_relation == relation_names.index(PRODUCT_RELATION)) & reversible[edge_source.long()]
            substrate_edges = (edge_relation == relation_names.index(SUBSTRATE_RELATION)) & reversible[edge_target.long()]
            mirrored = set(zip(edge_source[substrate_edges].tolist(), edge_target[substrate_edges].tolist())) & \
                set(zip(edge_target[product_edges].tolist(), edge_source[product_edges].tolist()))
            if mirrored:
                raise ValueError(
                    f"{len(mirrored)} metabolite-reaction pairs have the metabolite as both substrate and product of the same reversible reaction, which is the "
                    f"mirror pair the graph build wrote before 13 October 2026. On that graph every participant receives +1 and "
                    f"-1 from one reaction and the reverse direction cannot be derived, because the nominal direction is lost. "
                    f"Rebuild the graph (build_physiology_graph no longer writes the mirror), or pass --no-reversible-reactions "
                    f"to run the old graph as it was")
            relation_names.append(PRODUCT_OPPOSES_RELATION)
            sources.append(edge_target[product_edges].long())  # product -> reaction
            targets.append(edge_source[product_edges].long())
            relations.append(torch.full((int(product_edges.sum()),), len(relation_names) - 1, dtype=torch.long))
            signs.append(-torch.ones(int(product_edges.sum())))
            weights.append(weights_of_edges[product_edges])
            origins.append(edge_index[product_edges])
        source, target, relation, sign = torch.cat(sources), torch.cat(targets), torch.cat(relations), torch.cat(signs)
        weight, origin = torch.cat(weights), torch.cat(origins)
        if non_propagating_nodes is not None:
            keep = ~non_propagating_nodes.bool()[source]
            source, target, relation, sign, weight, origin = source[keep], target[keep], relation[keep], sign[keep], weight[keep], origin[keep]
        for index, name in enumerate(relation_names):
            if name in UNSIGNED_RELATIONS:
                sign = torch.where(relation == index, torch.ones_like(sign), sign)  # the learned gain carries the sign
        if edge_signs not in EDGE_SIGNS:
            raise ValueError(f"edge_signs must be one of {EDGE_SIGNS}, not {edge_signs!r}")
        if edge_signs == "all_positive":  # the sign ablation; see EDGE_SIGNS
            sign = torch.ones_like(sign)
        elif edge_signs == "permuted":  # the sign permutation; see EDGE_SIGNS
            sign = sign[torch.randperm(len(sign), generator=torch.Generator().manual_seed(SIGN_PERMUTATION_SEED))]
        row = relation * num_graph_nodes + target
        return {"row": row, "source": source, "target": target, "relation": relation, "sign": sign, "weight": weight, "origin": origin,
                "relation_names": relation_names}

    @staticmethod
    def normalised_adjacency_values(entries: dict, num_graph_nodes: int, normalisation: str = "total_in_degree", divide_by_relations_feeding: bool = True,
                                    weight: Tensor | None = None) -> Tensor:
        """The value of every entry: sign * weight over the normalisation's divisor. `weight` replaces the entries' own
        weights (a gated encoder passes them times its gates); the divisors are read from the same weights."""
        if normalisation not in NORMALISATIONS:
            raise ValueError(f"normalisation must be one of {NORMALISATIONS}, not {normalisation!r}")
        source, target, sign, row = entries["source"], entries["target"], entries["sign"], entries["row"]
        weight = entries["weight"] if weight is None else weight
        relation_names = entries["relation_names"]
        # Decision 4.11: every divisor is the sum of the weights feeding the destination rather than a count of the
        # edges, so an unsigned row still sums to 1 and the weight acts as a share. Weights of 1 give back the counts.
        if normalisation == "spectral":  # one global scale and no per-node divisor; see NORMALISATIONS
            radius = LinearResponseEncoder.spectral_radius_of_unsigned_aggregate(num_graph_nodes, source, target)
            values = sign * weight / max(radius, 1.0)
        elif normalisation == "total_in_degree" or normalisation in CONE_NORMALISATIONS:
            # one per-node divisor over all relations together; see NORMALISATIONS. A cone normalisation stores these
            # values and rescales each row per seed in response, so its static adjacency is this one
            total_in_degree = torch.zeros(num_graph_nodes, dtype=weight.dtype, device=weight.device).index_add(0, target, weight).clamp_min(torch.finfo(torch.float32).tiny)
            values = sign * weight / total_in_degree[target]
        else:
            in_degree = torch.zeros(len(relation_names) * num_graph_nodes, dtype=weight.dtype, device=weight.device).index_add(0, row, weight)
            relations_feeding_node = (in_degree.view(len(relation_names), num_graph_nodes) > 0).sum(dim=0).clamp_min(1)
            cross_relation_divisor = relations_feeding_node[target] if divide_by_relations_feeding else 1.0
            values = sign * weight / (in_degree[row].clamp_min(torch.finfo(torch.float32).tiny) * cross_relation_divisor)
        return values

    def relation_gain(self) -> Tensor:
        """[R, D] gains: positive for signed relations, either sign for unsigned ones, all below the contraction bound.
        Under secondary_coupling_gain "capped_by_primary" (where it applies: SECONDARY_COUPLING_GAINS) the
        couples_secondary row is the couples_primary row times sigmoid of its own logit, channel by channel (decision
        9.80, option (a))."""
        gain_logit = self.gain_logit.expand(len(self.relation_names), -1)  # a no-op unless relation_gains is "shared"
        positive = torch.sigmoid(gain_logit)
        either_sign = torch.tanh(gain_logit)
        gain = self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)
        if self.capped_coupling_rows is None:
            return gain
        primary, secondary = self.capped_coupling_rows
        is_secondary = torch.arange(gain.shape[0], device=gain.device) == secondary
        return torch.where(is_secondary[:, None], gain[primary][None, :] * positive[secondary][None, :], gain)

    def sustained_input(self, perturbation_node_index: Tensor, perturbation_sign_and_magnitude: Tensor) -> Tensor:
        """u: [B, N, C], sign * magnitude * the channel's input weight at each perturbed node (index -1 is padding)."""
        batch_size = perturbation_node_index.shape[0]
        valid = (perturbation_node_index >= 0).to(perturbation_sign_and_magnitude.dtype)
        signed_magnitude = perturbation_sign_and_magnitude[:, :, 0] * perturbation_sign_and_magnitude[:, :, 1] * valid
        injected = signed_magnitude[:, :, None] * self.injection_weights()[None, None, :]
        field = torch.zeros(batch_size, self.num_graph_nodes, self.propagation_channels, device=injected.device, dtype=injected.dtype)
        index = perturbation_node_index.clamp_min(0)[:, :, None].expand(-1, -1, self.propagation_channels)
        return field.scatter_add(1, index, injected)

    def cone_columns(self, perturbation_node_index: Tensor, perturbation_sign_and_magnitude: Tensor) -> tuple[Tensor, Tensor, Tensor]:
        """(column input [M, N, C], the perturbation each column belongs to [M], the nodes each column reaches [N, M])
        under a cone normalisation.

        forward_cone makes one column per seed (a valid slot of perturbation_node_index), holding that seed's input
        alone; forward_cone_union makes one column per perturbation, holding all its seeds' input as before. A column's
        cone is walked with the drug and allele nodes its perturbation seeds present and every other entry node absent,
        which is what present_nodes does to the state, so the walk and the propagation agree about which nodes send."""
        seeded_entry_nodes = []
        for seeds in perturbation_node_index.tolist():
            valid_seeds = [seed for seed in seeds if seed >= 0]
            seeded_entry_nodes.append(tuple(sorted({seed for seed in valid_seeds if self.entry_node_mask is not None and bool(self.entry_node_mask[seed])})))
        if self.normalisation == "forward_cone":
            perturbation_position, slot = (perturbation_node_index >= 0).nonzero(as_tuple=True)
            column_seed = perturbation_node_index[perturbation_position, slot]
            column_input = self.sustained_input(column_seed[:, None], perturbation_sign_and_magnitude[perturbation_position, slot][:, None, :])
            keys = [((int(seed),), seeded_entry_nodes[int(position)]) for seed, position in zip(column_seed.tolist(), perturbation_position.tolist())]
            column_perturbation = perturbation_position
        else:
            column_input = self.sustained_input(perturbation_node_index, perturbation_sign_and_magnitude)
            keys = [(tuple(sorted({seed for seed in seeds if seed >= 0})), seeded_entry_nodes[position])
                    for position, seeds in enumerate(perturbation_node_index.tolist())]
            column_perturbation = torch.arange(perturbation_node_index.shape[0], device=perturbation_node_index.device)
        return column_input, column_perturbation, self.cone_reach(keys)

    def cone_reach(self, keys: list[tuple[tuple[int, ...], tuple[int, ...]]]) -> Tensor:
        """[N, len(keys)] bool, the nodes reachable from each key's seeds; keys are (seeds, seeded entry nodes). The
        cones not yet cached are walked together, one sparse product per step for all of them."""
        known = self.cone_reach_cache if self.cache_cone_reach else {}
        missing = [key for key in dict.fromkeys(keys) if key not in known]
        if missing:
            walked = self.walk_forward_cones([seeds for seeds, _ in missing], [entry_nodes for _, entry_nodes in missing])
            for position, key in enumerate(missing):
                known[key] = walked[:, position]
        if not keys:
            return torch.zeros(self.num_graph_nodes, 0, dtype=torch.bool, device=self.cone_total_in_degree.device)
        return torch.stack([known[key] for key in keys], dim=1)

    def walk_forward_cones(self, seed_sets: list[tuple[int, ...]], seeded_entry_node_sets: list[tuple[int, ...]]) -> Tensor:
        """[N, M] bool: closure of the walk from each column's seeds over every entry that can carry, plus the mechanism
        edges, with the entry nodes the column's perturbation does not seed held absent. Walked to closure rather than
        to the propagation depth, because the fixed point is the limit of the walk; models/forward_cone_divisor.py
        holds the one-cone version this agrees with."""
        num_columns = len(seed_sets)
        device = self.cone_total_in_degree.device
        reached = torch.zeros(self.num_graph_nodes, num_columns, dtype=torch.bool, device=device)
        for column, seeds in enumerate(seed_sets):
            reached[list(seeds), column] = True
        absent = None
        if self.entry_node_mask is not None:
            absent = self.entry_node_mask[:, None].expand(-1, num_columns).clone()
            for column, entry_nodes in enumerate(seeded_entry_node_sets):
                absent[list(entry_nodes), column] = False
        while True:
            arriving = torch.sparse.mm(self.cone_walk_matrix, reached.to(self.cone_walk_matrix.dtype)) > 0  # the matrix's dtype, so a float64 encoder walks too
            if self.cone_entry_edge_source is not None and self.cone_entry_edge_source.numel():
                by_mechanism = torch.zeros(self.num_graph_nodes, num_columns, device=device).index_add(
                    0, self.cone_entry_edge_target, reached[self.cone_entry_edge_source].to(torch.float32))
                arriving = arriving | (by_mechanism > 0)
            widened = reached | arriving
            if absent is not None:
                widened = widened & ~absent
            if torch.equal(widened, reached):
                return reached
            reached = widened

    def cone_row_ratio(self, reached: Tensor) -> Tensor:
        """[K, M, 1]: total in-degree over each column's cone divisor at every compressed row's target, which turns the
        static total_in_degree value sign * w / total into sign * w / cone. A target with nothing entering from inside
        the cone takes 1; nothing arrives there from this column, so the value is never read."""
        cone_divisor = torch.sparse.mm(self.cone_weight_matrix, reached.to(self.cone_weight_matrix.dtype))  # [N, M]
        total = self.cone_total_in_degree[:, None]
        ratio = torch.where(cone_divisor > torch.finfo(torch.float32).tiny, total / cone_divisor.clamp_min(torch.finfo(torch.float32).tiny), torch.ones_like(cone_divisor))
        return ratio[self.row_target_index][:, :, None]

    def clear_cone_reach_cache(self) -> None:
        self.cone_reach_cache = {}

    def ph_activity_width(self) -> Tensor:
        """[compartments] the width w of each compartment's pH-activity curve, in pH units, held inside
        PH_ACTIVITY_WIDTH_BOUNDS by the bounded transform low + (high - low) * sigmoid(logit) (ruling S3a of item 37;
        see DEFAULT_PH_ACTIVITY_WIDTH)."""
        low, high = PH_ACTIVITY_WIDTH_BOUNDS
        return low + (high - low) * torch.sigmoid(self.ph_activity_width_logit)

    def compartment_ph_weight(self, state: Tensor) -> Tensor:
        """[N, B, C] multiplier from the settled proton deviation of each node's compartment, 1 where a node has none.

        state is the settled response, node-major. The deviation is read per channel, so each cell class carries its own
        proton balance, and it is taken as a fractional change in [H+] so that the shift in pH is its negative base-ten
        logarithm (see PH_SENSITIVITY_TARGET_ARGUMENT above). Applied after the fixed point, so the contraction is
        untouched. The Gaussian of a node without sourced constants lies in (0, 1]; the weight of a node with them is 1
        at rest and can exceed 1, as the last paragraph says.

        One property the linear form had, the log form does not. The linear form was even in the deviation, so it gave
        a gain and a loss of function the same weight. A pH shift is not even: acidifying by a given fraction and
        alkalinising by it move pH by different amounts, which is what the logarithm is for and is the physiology; the
        registration calls the asymmetry the chemistry and not a defect (item 22a), and the gain-versus-loss mirror an
        earlier draft listed as a property of the even form was withdrawn on 13 October 2026. So a gain and a loss now
        take different weights at a node whose compartment the perturbation moves, and the two stop being exact
        negatives there. Positive homogeneity was already broken by the linear form.

        A node whose two ionisation constants are sourced takes `two_ionisation_ph_weight_from_rest` instead of that
        Gaussian (decision 9.200, ruled 29 December 2026): its two-ionisation activity at the compartment's absolute
        pH, resting value plus shift, over the same activity at the resting value (the owner, 29 December 2026, "Scale
        to 1 at rest", closing the question decision 9.135 had left open). So it too is exactly 1 while pH is unmoved,
        it rises above 1 when the shift moves the compartment towards the enzyme's optimum, and it falls below 1 when
        the shift moves it away. Only a node in a single governed compartment is weighed: a pair on a reaction that
        spans compartments, as a transport reaction does, is never read and that node takes 1 (740 of the 1,876
        reactions that carry a pair on release v0.5, 690 of them between cytosol and extracellular space). The
        Gaussian stays for every node without constants, which is S3a's registered fallback, so the two forms live
        side by side and which a node takes is a question about its evidence and not about the model.
        """
        deviation = state[self.ph_proton_node_index]  # [compartments, B, C]
        fraction = torch.exp(self.log_ph_sensitivity)[:, None, None] * deviation  # the fractional change in [H+]
        change_in_ph = -torch.log10(torch.clamp(1.0 + fraction, min=1.0 + SMALLEST_PROTON_FRACTION))
        per_compartment = torch.exp(-(change_in_ph / self.ph_activity_width()[:, None, None]) ** 2)
        ones = torch.ones_like(per_compartment[:1])
        with_none = torch.cat([per_compartment, ones], dim=0)  # the last row is the weight of a node in no compartment
        has_none = torch.full_like(self.ph_compartment_of_node, per_compartment.shape[0])
        index_of_node = torch.where(self.ph_compartment_of_node >= 0, self.ph_compartment_of_node, has_none)
        gaussian_per_node = with_none[index_of_node]
        if self.ph_node_ionisation_constants is None:
            return gaussian_per_node
        resting_ph = self.ph_compartment_resting_ph[:, None, None].expand_as(change_in_ph)  # [compartments, B, C]
        absolute_ph = resting_ph + change_in_ph
        # a node in no compartment reads the padding row, whose value is never used, so any finite pH will do there
        padded_ph = torch.cat([absolute_ph, torch.zeros_like(absolute_ph[:1])], dim=0)
        padded_resting_ph = torch.cat([resting_ph, torch.zeros_like(absolute_ph[:1])], dim=0)
        ph_per_node, resting_ph_per_node = padded_ph[index_of_node], padded_resting_ph[index_of_node]
        constants = self.ph_node_ionisation_constants
        sourced = ~torch.isnan(constants[:, 0]) & (self.ph_compartment_of_node >= 0)
        # the placeholder pair keeps the unsourced nodes out of the arithmetic: a not-a-number there would come back
        # through the gradient of `torch.where` even on the branch it does not choose
        placeholder = torch.tensor([-1.0, 1.0], dtype=constants.dtype, device=constants.device)
        safe = torch.where(torch.isnan(constants), placeholder.expand_as(constants), constants)
        bell_per_node = two_ionisation_ph_weight_from_rest(ph_per_node, resting_ph_per_node,
                                                           safe[:, 0][:, None, None], safe[:, 1][:, None, None])
        return torch.where(sourced[:, None, None], bell_per_node, gaussian_per_node)

    def calibrate_ph_sensitivity(self, state: Tensor) -> dict[str, float]:
        """Set each compartment's sensitivity so that the root mean square of (sensitivity * deviation) on this settled
        state is PH_SENSITIVITY_TARGET_ARGUMENT, then let training move it.

        The model's deviations are in arbitrary units set by the input magnitudes and the gains, so there is no scale to
        derive one from; without this the weight starts at exactly 1 and has no gradient to learn from. Meant to be
        called once, on one batch, before training, with the values it sets reported in the run record; no trainer code
        calls it (experiments/run_main_model.py only reads compartment_ph_sensitivity_report, which then stays None),
        so in a run the sensitivity keeps its starting value and the ceiling is inert. A compartment whose proton node
        the batch does not reach keeps its sensitivity, because there is nothing to calibrate against."""
        if self.ph_proton_node_index is None:
            return {}
        with torch.no_grad():
            deviation = state[self.ph_proton_node_index]  # [compartments, B, C]
            root_mean_square = deviation.pow(2).mean(dim=(1, 2)).sqrt()
            reached = root_mean_square > PH_WEIGHT_EPSILON
            self.log_ph_sensitivity[reached] = torch.log(PH_SENSITIVITY_TARGET_ARGUMENT / root_mean_square[reached])
            self.ph_sensitivity_calibrated = True
            names = self.ph_compartment_names or [str(index) for index in range(len(root_mean_square))]
            self.compartment_ph_sensitivity_report = {
                name: float(torch.exp(self.log_ph_sensitivity[index]))
                for index, name in enumerate(names) if bool(reached[index])}
            return self.compartment_ph_sensitivity_report

    def calcium_store_weight(self, state: Tensor) -> Tensor:
        """[N, B, C] multiplier from the settled deviation of the store each node draws on, 1 where a node draws on none.

        state is the settled response, node-major. The deviation is read per channel, so each cell class carries its
        own store content. Linear in the deviation with a floor at 0 (an empty store releases nothing), so unlike the
        pH weight it can exceed 1: an overfilled store raises release. Applied after the fixed point, so the
        contraction is untouched; see STORE_SENSITIVITY_TARGET_ARGUMENT."""
        deviation = state[self.store_pool_node_index]  # [stores, B, C]
        per_store = torch.clamp(1.0 + torch.exp(self.log_store_sensitivity)[:, None, None] * deviation, min=0.0)
        ones = torch.ones_like(per_store[:1])
        with_none = torch.cat([per_store, ones], dim=0)  # the last row is the weight of a node that draws on no store
        has_none = torch.full_like(self.store_of_node, per_store.shape[0])
        return with_none[torch.where(self.store_of_node >= 0, self.store_of_node, has_none)]

    def calibrate_calcium_store_sensitivity(self, state: Tensor) -> dict[str, float]:
        """Set each store's sensitivity so that the root mean square of (sensitivity * deviation) on this settled state
        is STORE_SENSITIVITY_TARGET_ARGUMENT, then let training move it; the pH calibration's twin, for the same reason.
        A store the batch does not reach keeps its sensitivity."""
        if self.store_pool_node_index is None:
            return {}
        with torch.no_grad():
            deviation = state[self.store_pool_node_index]  # [stores, B, C]
            root_mean_square = deviation.pow(2).mean(dim=(1, 2)).sqrt()
            reached = root_mean_square > PH_WEIGHT_EPSILON
            self.log_store_sensitivity[reached] = torch.log(STORE_SENSITIVITY_TARGET_ARGUMENT / root_mean_square[reached])
            self.store_sensitivity_calibrated = True
            names = self.store_names or [str(index) for index in range(len(root_mean_square))]
            self.calcium_store_sensitivity_report = {
                name: float(torch.exp(self.log_store_sensitivity[index]))
                for index, name in enumerate(names) if bool(reached[index])}
            return self.calcium_store_sensitivity_report

    def injection_weights(self) -> Tensor:
        """[C]: the scale of the perturbation in each channel, positive under input_weights "positive"."""
        return torch.exp(self.log_input_weight) if self.input_weights == "positive" else self.input_weight

    def class_bottleneck(self, perturbation_node_index: Tensor, rounds: int | None = None, chunk: int = BOTTLENECK_CHUNK) -> Tensor:
        """[N, B, K]: per cell class, the bottleneck of the least-limited route from the perturbed nodes to each node.

        The max-min recurrence, run until it stops changing (rounds None, the steady state; see CLASS_WEIGHT_RULES) or
        for a given number of rounds:

            b(t)   = w(t) at a perturbed node, 0 elsewhere
            b(t) <- max( b(t), min( w(t), max over edges s -> t of b(s) / demand(s -> t) ) )

        then, at each extracellular pool node, b of every pooled class is the largest over the pooled classes, and an
        entry node the perturbation does not seed has w = 0. b only grows and is bounded by 1, and a widest route is a
        simple path, so the recurrence settles within num_graph_nodes rounds. demand is how many copies of the source
        a step consumes, which is the stoichiometry of that participant: a receptor that needs two molecules of its
        transmitter is limited at half the transmitter's availability (the owner, 13 October 2026: "we also have to
        incorporate things like ACh needing to bind two molecules to the receptor in order to activate it, which would
        cut that expression in half for the final response amount"). The graph does not carry those coefficients on its
        edges yet - Reactome's and Human-GEM's SBML both state them and the build reads them for the membrane
        potential, then discards them - so bottleneck_edge_demand is None and every demand is 1 until a build writes
        them (set_bottleneck_edge_demand).

        No parameter enters this, only the fixed buffers and which nodes are perturbed, so it carries no gradient and
        runs under no_grad. The pass is per class rather than per channel, because every channel of a class shares that
        class's weights, and the edge gather is taken chunk columns at a time to bound its memory.
        """
        if self.cell_class_node_weight is None:
            raise ValueError("class_bottleneck needs cell_class_weights")
        with torch.no_grad():
            weights = self.cell_class_node_weight  # [N, K]
            batch_size = perturbation_node_index.shape[0]
            num_classes = weights.shape[1]
            node_limit = weights[:, None, :].expand(-1, batch_size, -1)  # [N, B, K]
            presence = self.present_nodes(perturbation_node_index)  # [N, B, 1], or None without entry nodes
            if presence is not None:
                node_limit = node_limit * presence
            seeded = torch.zeros((batch_size, self.num_graph_nodes + 1), dtype=torch.bool, device=weights.device)
            seeded.scatter_(1, torch.where(perturbation_node_index >= 0, perturbation_node_index,
                                           torch.full_like(perturbation_node_index, self.num_graph_nodes)), True)
            seeded = seeded[:, : self.num_graph_nodes].permute(1, 0)[:, :, None]  # [N, B, 1]
            bottleneck = self.share_bottleneck_at_the_pool(torch.where(seeded, node_limit, torch.zeros_like(node_limit)))
            source, target = self.bottleneck_edge_source, self.bottleneck_edge_target
            demand = None if self.bottleneck_edge_demand is None else self.bottleneck_edge_demand[:, None]
            open_entries = self.bottleneck_open_entries()  # hard gates read out: a closed edge carries no route (decision 9.62)
            if open_entries is not None:
                source, target = source[open_entries], target[open_entries]
                demand = None if demand is None else demand[open_entries]
            flat_width = batch_size * num_classes
            flat_limit = node_limit.reshape(self.num_graph_nodes, flat_width)
            flat = bottleneck.reshape(self.num_graph_nodes, flat_width)
            for _ in range(self.num_graph_nodes if rounds is None else rounds):
                arriving = torch.zeros_like(flat)
                for start in range(0, flat_width, chunk):
                    per_edge = flat[:, start : start + chunk][source]
                    if demand is not None:
                        per_edge = per_edge / demand
                    arriving[:, start : start + chunk] = arriving[:, start : start + chunk].index_reduce(
                        0, target, per_edge, "amax", include_self=True)
                updated = torch.maximum(flat, torch.minimum(flat_limit, arriving))
                updated = self.share_bottleneck_at_the_pool(updated.reshape(self.num_graph_nodes, batch_size, num_classes)
                                                            ).reshape(self.num_graph_nodes, flat_width)
                if torch.equal(updated, flat):
                    break
                flat = updated
            return flat.reshape(self.num_graph_nodes, batch_size, num_classes)

    def share_bottleneck_at_the_pool(self, bottleneck: Tensor) -> Tensor:
        """[N, B, K] with each extracellular pool node's pooled classes set to their largest value: the pool is one
        compartment, so a route into it in one class continues out of it in another (see CLASS_WEIGHT_RULES)."""
        if self.extracellular_pool_nodes is None:
            return bottleneck
        pooled_largest = bottleneck[:, :, self.shared_pool_classes].amax(dim=2, keepdim=True).expand_as(bottleneck)
        replace = self.extracellular_pool_nodes[:, None, None] & self.shared_pool_classes[None, None, :]
        return torch.where(replace, pooled_largest, bottleneck)

    def cached_class_bottleneck(self, perturbation_node_index: Tensor) -> Tensor:
        """[N, B, K]: class_bottleneck at the steady state, computed once per set of seeds and kept.

        The steady-state bottleneck depends only on the graph, the class weights, the demands and the perturbation's own
        seeds, all fixed while a model trains, so every epoch after the first reads it from here. Memory: one [N, K]
        float tensor per distinct set of seeds, on the device of the weights. The cache is emptied when the module moves
        device or dtype and when the demands change."""
        version = None if self.edge_gates is None else self.edge_gates.binary_state_version()
        if version != getattr(self, "class_bottleneck_cache_version", None):  # the open edges changed: every route may have
            self.class_bottleneck_cache.clear()
            self.class_bottleneck_cache_version = version
        keys = [tuple(sorted({int(node) for node in row.tolist() if node >= 0})) for row in perturbation_node_index]
        if not keys:  # an empty batch
            return self.cell_class_node_weight.new_zeros(self.num_graph_nodes, 0, self.cell_class_node_weight.shape[1])
        missing = [key for key in dict.fromkeys(keys) if key not in self.class_bottleneck_cache]
        if missing:
            widest = max(1, max(len(key) for key in missing))
            missing_index = torch.full((len(missing), widest), -1, dtype=torch.long, device=perturbation_node_index.device)
            for row, key in enumerate(missing):
                missing_index[row, : len(key)] = torch.as_tensor(key, dtype=torch.long)
            computed = self.class_bottleneck(missing_index)  # [N, M, K]
            for row, key in enumerate(missing):
                self.class_bottleneck_cache[key] = computed[:, row, :].clone()
        return torch.stack([self.class_bottleneck_cache[key] for key in keys], dim=1)

    def clear_class_bottleneck_cache(self) -> None:
        self.class_bottleneck_cache.clear()

    def set_bottleneck_edge_demand_from_edges(self, edge_source: Tensor, edge_target: Tensor, edge_relation: Tensor,
                                              stoichiometric_coefficient: Tensor) -> dict:
        """Item 20, built 14 October 2026: put the graph's stoichiometric coefficients on the bottleneck adjacency.

        The four arguments are the graph's own edge arrays, in the order the encoder was built from, plus one
        coefficient per edge. The bottleneck adjacency is the coalesced stacked adjacency, so an entry is identified
        by its stacked row (relation * N + target) and its column (source); this keys the input edges the same way
        and reads the coefficient back in the coalesced order.

        A **derived** relation keeps demand 1, because it has no coefficient of its own in the edge table:
        `depletes_substrate` and `product_opposes` are built by the encoder from `substrate_of` and `product_of`
        (items 22 and 27), and giving them their participant's coefficient is a further change that is not
        registered. What is registered is the demand of the relations the graph states.

        A relation of `RELATIONS_WHOSE_STATED_COEFFICIENT_IS_A_YIELD`, `product_of` and `coproduct_of`, keeps demand 1
        as well (the registered rule `stoichiometric_demand_yield_relations`; decision 9.65, ruled by the owner on 14
        December 2026 as an erratum to item 32b, and decision 9.189 of 24 December 2026 for `coproduct_of`). Its source
        is the reaction, which the step does not consume, and its coefficient is how many copies of the product one
        turnover makes, so dividing by it would read a yield as a cost.

        A **carrier** edge's coefficient is moved to the relation the edge has in the stack, `cosubstrate_of` or
        `coproduct_of`, before it is keyed, so a carrier's consumer edge is charged like any `substrate_of` edge
        (decision 9.189, the owner's ruling of 24 December 2026). Until then it was keyed by the graph's relation,
        found no entry and stayed at demand 1, which no ruling had set.

        Returns counts for the run record."""
        number_of_nodes = self.num_graph_nodes
        coefficients = torch.as_tensor(stoichiometric_coefficient, dtype=torch.float32).reshape(-1)
        source = torch.as_tensor(edge_source, dtype=torch.long).reshape(-1)
        target = torch.as_tensor(edge_target, dtype=torch.long).reshape(-1)
        relation = torch.as_tensor(edge_relation, dtype=torch.long).reshape(-1)
        if not (source.shape == target.shape == relation.shape == coefficients.shape):
            raise ValueError("edge_source, edge_target, edge_relation and stoichiometric_coefficient must be one per edge")
        # A carrier edge sits in the stack under cosubstrate_of or coproduct_of, not under the graph's relation the
        # caller passes, so its coefficient is keyed by the relation it has there (decision 9.189).
        stack_relation = relation
        if self.carrier_edge_stated_key.numel() and COSUBSTRATE_RELATION in self.relation_names:
            is_carrier_edge = torch.isin((relation * number_of_nodes + target) * number_of_nodes + source,
                                         self.carrier_edge_stated_key.to(relation.device))
            stack_relation = relation.clone()
            for graph_relation_name, carrier_relation_name in ((SUBSTRATE_RELATION, COSUBSTRATE_RELATION),
                                                               (PRODUCT_RELATION, COPRODUCT_RELATION)):
                stack_relation[is_carrier_edge & (relation == self.relation_names.index(graph_relation_name))] = \
                    self.relation_names.index(carrier_relation_name)
        stated_key = (stack_relation * number_of_nodes + target) * number_of_nodes + source
        order = torch.argsort(stated_key)
        sorted_key, sorted_coefficient = stated_key[order], coefficients[order]
        wanted_row = self.bottleneck_edge_relation * number_of_nodes + self.bottleneck_edge_target
        wanted_key = wanted_row * number_of_nodes + self.bottleneck_edge_source
        position = torch.searchsorted(sorted_key, wanted_key).clamp(max=len(sorted_key) - 1)
        matched = sorted_key[position] == wanted_key
        stated = torch.where(matched, sorted_coefficient[position], torch.ones_like(wanted_key, dtype=torch.float32))
        # Human-GEM writes fractional coefficients (half a molecule of O2 is the common one). set_bottleneck_edge_demand
        # refuses a demand below 1, and rightly: a demand below 1 would raise availability across a step and take the
        # bottleneck out of [0, 1]. A fraction is therefore clamped to 1 and the count is reported, because clamping is
        # a deviation from the stoichiometry and not a reading of it.
        # Decisions 9.65 and 9.189: the coefficient of a relation in
        # RELATIONS_WHOSE_STATED_COEFFICIENT_IS_A_YIELD is a yield and not a cost, so the entry keeps demand 1. This
        # runs before the clamp below, so such an entry is counted here and not as a fraction clamped up.
        entry_reads_a_stated_yield = torch.zeros_like(stated, dtype=torch.bool)
        for yield_relation_name in RELATIONS_WHOSE_STATED_COEFFICIENT_IS_A_YIELD:
            if yield_relation_name in self.relation_names:
                entry_reads_a_stated_yield |= self.bottleneck_edge_relation == self.relation_names.index(yield_relation_name)
        entries_left_at_one_for_a_stated_yield = int(((stated != 1.0) & entry_reads_a_stated_yield).sum())
        stated = torch.where(entry_reads_a_stated_yield, torch.ones_like(stated), stated)
        demand = stated.clamp(min=1.0)
        self.set_bottleneck_edge_demand(demand)
        carrier_consumer_entries_above_one = 0
        if COSUBSTRATE_RELATION in self.relation_names:
            carrier_consumer_entries_above_one = int(((demand > 1.0) & (
                self.bottleneck_edge_relation == self.relation_names.index(COSUBSTRATE_RELATION))).sum())
        return {"bottleneck_entries": int(len(demand)), "entries_with_a_stated_coefficient": int(matched.sum()),
                "entries_above_one": int((demand > 1.0).sum()), "largest_demand": float(demand.max()),
                "entries_clamped_up_from_a_fraction": int((stated < 1.0).sum()),
                "entries_left_at_one_for_a_stated_yield": entries_left_at_one_for_a_stated_yield,
                "carrier_consumer_entries_above_one": carrier_consumer_entries_above_one}

    def set_bottleneck_edge_demand(self, demand: Tensor | None) -> None:
        """Per adjacency entry (bottleneck_edge_source, bottleneck_edge_target), how many copies of the source the step
        consumes; at least 1. Empties the cache, since every bottleneck in it was taken under the old demands."""
        if demand is not None:
            if demand.shape != self.bottleneck_edge_source.shape:
                raise ValueError("demand needs one value per adjacency entry of the bottleneck pass")
            if bool((demand < 1).any()):
                raise ValueError("a demand below 1 would raise availability past a step, and b would leave [0, 1]")
            demand = demand.to(self.bottleneck_edge_source.device, torch.float32)
        self.bottleneck_edge_demand = demand
        self.clear_class_bottleneck_cache()

    def _apply(self, fn, *args, **kwargs):
        self.clear_class_bottleneck_cache()  # cached tensors do not move with the buffers
        self.clear_cone_reach_cache()
        return super()._apply(fn, *args, **kwargs)

    def response(self, perturbation_node_index: Tensor, perturbation_sign_and_magnitude: Tensor, num_steps: int | None = None) -> Tensor:
        """The propagated response h, [B, N, C], before expansion and gating.

        One round of the propagation is propagation_round below: the relation messages, the entry edges, the product
        rule's node weight, the combination messages + u (undamped by default; (1 - damping) * h + damping *
        (messages + u) with a damping set), the extracellular pool and the presence mask. The response is that round's
        fixed point, the steady state.

        With fixed_point_tolerance set (amendment item 7 of 12 October 2026; the owner: "Use the convergence instead of
        8 steps. 8 steps is arbitrary, not physiological"), the default, the fixed point is found by the root-finder of
        decision 9.157 (solve_to_the_fixed_point: Anderson mixing from rest with a per-node settle test for each
        perturbation, implicit differentiation backward, so no per-round graph is kept); the map evaluations it made are
        kept in propagation_steps_taken and whether every perturbation settled in propagation_settled. It replaced, on 2
        December 2026, the damped iteration every run before then used, which repeated the round from h(0) = u until the
        relative change of the state, in the Frobenius norm over the whole batch, fell below fixed_point_tolerance, so
        that one number decided for the batch. With fixed_point_tolerance None the round is repeated
        num_propagation_steps times from h(0) = u, which is what every run before 12 October 2026 did, and num_steps
        overrides both with that many rounds, for the measurements that read the state at a chosen round; these are
        transient readings, not steady states, and propagation_settled is then None.

        The update is a contraction by construction (the gains are bounded and the adjacency is normalised), so it has
        one fixed point and the relaxation settles on it from any start: the bound is what makes the settle test a
        statement about the steady state rather than about the arithmetic running out, and what makes the root-finder's
        fixed point the unique one the round settles on, which the damped iteration before 2 December 2026 reached too.

        Under a cone normalisation the propagation runs over columns rather than perturbations (cone_columns): one per
        seed for forward_cone, each with its own divisor, summed into its perturbation after the solve and before the
        bottleneck and the pH weight, which read the perturbation's settled state as before. The root-finder mixes each
        column with its own coefficients and settles a perturbation on the sum of its columns, its response, so its
        columns settle together (solve_to_the_fixed_point). A column's state is zero outside its cone at rest and at
        every round, since an edge from inside the cone ends inside it. A row's entries from outside the cone, which its
        rescaled divisor no longer counts, therefore multiply only zeros, and the entries that do carry sum to at most
        one per row, so the contraction holds on every state the solve visits."""
        cone_row_ratio = None
        if self.normalisation in CONE_NORMALISATIONS:
            sustained, column_perturbation, reached = self.cone_columns(perturbation_node_index, perturbation_sign_and_magnitude)
            cone_row_ratio = self.cone_row_ratio(reached)  # [K, M, 1]
        else:
            sustained = self.sustained_input(perturbation_node_index, perturbation_sign_and_magnitude)
            column_perturbation = None
        gain = self.relation_gain()  # [R, C]
        num_relations = gain.shape[0]
        # the gated values are computed once per call and read by every round (decision 9.57); the registered model reads the buffers
        gated_values = self.gated_slot_values() if self.edge_gates is not None else None
        if gated_values is not None and self.collect_flip_gradients:  # the binary pass reads dL/dv of every entry afterwards
            if not gated_values.requires_grad:
                gated_values = gated_values.detach().requires_grad_(True)
            gated_values.retain_grad()
            self.flip_collection.append(gated_values)
        node_major_input = sustained.permute(1, 0, 2).contiguous()  # [N, B, C]
        # the product rule weights the input and the messages inside the loop; the limiting-step rule leaves the loop
        # unweighted and multiplies the settled state by the bottleneck once, below. See CLASS_WEIGHT_RULES.
        node_weight = None if self.channel_node_weight is None or self.class_weight_rule != "product" else self.channel_node_weight[:, None, :]  # [N, 1, C]
        if node_weight is not None:
            node_major_input = node_major_input * node_weight  # a class that does not express the perturbed node does not feel it there
        presence = self.present_nodes(perturbation_node_index)  # [N, B, 1], or None without entry nodes
        if presence is not None and column_perturbation is not None:
            presence = presence[:, column_perturbation]  # a column takes its perturbation's drug and allele nodes
        entry_edge_gain = None
        if self.entry_gain_logit is not None and self.entry_edge_source.numel():
            # sign * weight * gain per entry edge and channel; the gain is positive, so the sign is the mechanism's
            entry_edge_gain = (self.entry_edge_signed_weight[:, None] * torch.sigmoid(self.entry_gain_logit)[self.entry_edge_relation])[:, None, :]  # [E, 1, C]
        row_gain = gain[self.row_relation_index][:, None, :] if self.cross_relation_mixture is None else None  # [K, 1, C]

        def propagation_round(state: Tensor) -> Tensor:
            """One round, [N, B, C] -> [N, B, C]: the map whose fixed point is the steady state (undamped by default). The root-finder
            solves for its fixed point and a fixed count of rounds repeats it, so both read the same map. It reads
            gated_values, the one tensor collect_flip_gradients keeps, so the implicit backward pass reaches the same
            tensor an unrolled one would."""
            num_columns = state.shape[1]
            if row_gain is not None:  # the sum over relations of gain times the relation's messages, over the rows that hold an edge
                row_messages = self.adjacency_product("compressed", state.reshape(self.num_graph_nodes, num_columns * self.propagation_channels), gated_values)
                row_messages = row_messages.view(-1, num_columns, self.propagation_channels) * row_gain
                if cone_row_ratio is not None:  # each column's own divisor, from its forward cone
                    row_messages = row_messages * cone_row_ratio
                relation_messages = torch.zeros_like(state).index_add(0, self.row_target_index, row_messages)
            else:
                aggregated = self.adjacency_product("stacked", state.reshape(self.num_graph_nodes, num_columns * self.propagation_channels), gated_values)
                per_relation = aggregated.view(num_relations, self.num_graph_nodes, num_columns, self.propagation_channels) * gain[:, None, None, :]
                relation_messages = self.cross_relation_mixture(per_relation, self.relation_feeds_node, self.node_type_index)
            if entry_edge_gain is not None:  # added on their own: no in-degree divisor, and no part in the mean or the mixture across relations
                relation_messages = relation_messages.index_add(0, self.entry_edge_target, state[self.entry_edge_source] * entry_edge_gain)
            if node_weight is not None:  # every mixture statistic is positively homogeneous, so scaling after it equals scaling the messages
                relation_messages = relation_messages * node_weight
            state = (1.0 - self.damping) * state + self.damping * (relation_messages + node_major_input)
            if self.extracellular_pool_nodes is not None:
                state = self.share_extracellular_pool(state)
            if presence is not None:  # an entry node that is not a seed is absent: it holds nothing and so sends nothing
                state = state * presence
            return state

        response_dtype = node_major_input.dtype  # the parameters' format, which the response is returned in
        if num_steps is None and self.fixed_point_tolerance is not None:
            self.check_solve_dtype()
            if self.solve_dtype is not None and node_major_input.dtype != self.solve_dtype:
                # the solve's format (DEFAULT_SOLVE_DTYPE); propagation_round reads node_major_input by name, so every
                # state the solve visits is in it, and the coefficients the round multiplies by are promoted to it
                node_major_input = node_major_input.to(self.solve_dtype)
            state = self.solve_to_the_fixed_point(propagation_round, node_major_input, column_perturbation,
                                                  perturbation_node_index.shape[0])
        else:  # a transient reading: a set number of rounds
            state = node_major_input  # h(0) = u, so after k steps the response reaches k edges from the perturbed nodes
            rounds = self.num_propagation_steps if num_steps is None else num_steps
            for _ in range(rounds):
                state = propagation_round(state)
            self.propagation_steps_taken = rounds
            self.propagation_settled = None
        if column_perturbation is not None:  # a perturbation's response is the sum of its seeds' columns
            state = torch.zeros(self.num_graph_nodes, perturbation_node_index.shape[0], self.propagation_channels,
                                dtype=state.dtype, device=state.device).index_add(1, column_perturbation, state)
        if self.class_weight_rule == "limiting_step" and self.cell_class_node_weight is not None:
            # at the steady state the bottleneck over every route, kept per perturbation; a transient reading (a chosen
            # round, or a fixed step count) takes it over the rounds the propagation took. repeat_interleave puts the
            # per-class value on that class's channels. See CLASS_WEIGHT_RULES.
            if num_steps is None and self.fixed_point_tolerance is not None:
                bottleneck = self.cached_class_bottleneck(perturbation_node_index) if self.cache_class_bottlenecks \
                    else self.class_bottleneck(perturbation_node_index)
            else:
                bottleneck = self.class_bottleneck(perturbation_node_index, rounds=self.propagation_steps_taken)
            state = state * bottleneck.repeat_interleave(self.channels_per_cell_class, dim=2)
        settled = state  # both weights read the settled state, so after the loop, after no bottleneck and before each other
        if self.ph_proton_node_index is not None:
            state = state * self.compartment_ph_weight(settled)
        if self.store_pool_node_index is not None:
            state = state * self.calcium_store_weight(settled)
        # back to the parameters' format after every step that can cancel (the seed columns' sum, the bottleneck and the
        # weights); a cast keeps a small value to its relative precision ("Running to a fixed point", DEFAULT_SOLVE_DTYPE)
        return state.permute(1, 0, 2).to(response_dtype)

    def solve_to_the_fixed_point(self, propagation_round, node_major_input: Tensor, column_perturbation: Tensor | None = None,
                                 num_perturbations: int | None = None) -> Tensor:
        """The root-finder of decision 9.157 (models/root_finder.py): the fixed point of propagation_round, [N, M, C], M
        being the perturbations or a cone normalisation's columns; column_perturbation ([M], None when the columns are
        the perturbations) gives the perturbation each column belongs to, out of num_perturbations. It runs in
        node_major_input's format, which response() sets to solve_dtype (float64 by default) before the call, so the
        rest state, every iterate and the adjoint are in that format.

        Forward, under torch.no_grad: Anderson mixing from rest (the zero state; 37f (7) starts from rest, and no state
        is carried over from an earlier call or epoch, 9.157 (e)), with its own coefficients for each column, for at
        most max_propagation_steps map evaluations. A perturbation passes when every node and channel of its state has
        |F(h) - h| <= fixed_point_tolerance * |h| + fixed_point_absolute_tolerance, F being propagation_round; under
        forward_cone a perturbation's state is the sum of its seed columns, its response, so the test reads that sum and
        its verdict is given to each of its columns, which are frozen together. So a node that is zero in the
        perturbation's response because two seeds' contributions cancel settles at the absolute tolerance, as one made
        within a column does; the test of each seed column on its own that every call before 3 December 2026 made left
        such a node at the columns' own error. A perturbation's verdict reads only its own columns, so no result depends
        on its batch (9.157 (c)). A perturbation that has not passed by then is run by the plain relaxation (the undamped
        round repeated) from rest, for at most max_relaxation_steps more evaluations: 9.157 (d) takes the prototype's
        fallback with it, and the plain relaxation settling is what item 40 (4) means by stable. With anderson_memory 0,
        Anderson mixing is that relaxation from rest already, so the fallback continues it from its next round instead
        of repeating it from rest. propagation_steps_taken is the number of map evaluations made, propagation_settled
        whether every perturbation passed, and propagation_solve_record the counts, of columns.

        A perturbation that has passed neither is not returned silently: a RuntimeWarning names how many columns did not
        settle and the largest ratio of a node's change to its allowance among their perturbations
        (root_finder.settle_ratio on the perturbation's state, above 1 where it fails), propagation_settled is False,
        propagation_unsettled_calls counts the call, and the run record reads both. Its last iterate is returned and
        differentiated as though it were the fixed point, which it is only approximately.

        Backward: the settled state is returned as one application of the map to it with the parameters attached, and
        its incoming gradient is replaced by the solution of the adjoint system (root_finder.attach_implicit_gradient,
        adjoint_settings), per column, so no per-round graph is kept; an adjoint that does not settle raises. Each
        adjoint solve is appended to adjoint_solve_record when the backward pass runs it. Each call empties that list in
        place first, so it holds the solves run since the last call began, an earlier call's among them when that
        call's response is differentiated afterwards."""
        rest = torch.zeros_like(node_major_input)
        relative, absolute = self.fixed_point_tolerance, self.fixed_point_absolute_tolerance
        self.adjoint_solve_record.clear()
        if node_major_input.shape[1] == 0:  # no columns: nothing to solve, and the map is not evaluated
            self.propagation_steps_taken, self.propagation_settled, self.propagation_calls = 0, True, self.propagation_calls + 1
            self.propagation_solve_record = {"anderson_map_evaluations": 0, "plain_map_evaluations": 0, "columns": 0, "columns_settled_by_anderson": 0,
                                             "columns_settled": 0, "largest_change_to_allowance_unsettled": None}
            return rest
        # the settle test reads each perturbation's state: the sum of its columns where a perturbation has several (seed
        # columns under forward_cone); where every perturbation has one column, in order, the sum is that column itself
        summed = column_perturbation is not None and not torch.equal(
            column_perturbation, torch.arange(num_perturbations, dtype=column_perturbation.dtype, device=column_perturbation.device))

        def perturbation_state(state: Tensor) -> Tensor:  # [N, M, C] -> [N, num_perturbations, C]
            if not summed:
                return state
            return torch.zeros(state.shape[0], num_perturbations, state.shape[2], dtype=state.dtype,
                               device=state.device).index_add(1, column_perturbation, state)

        def to_columns(per_perturbation: Tensor) -> Tensor:  # each perturbation's verdict, or ratio, to its columns
            return per_perturbation[column_perturbation] if summed else per_perturbation

        def column_settled(iterate: Tensor, value: Tensor) -> Tensor:
            return to_columns(settled_by_node(perturbation_state(iterate), perturbation_state(value), relative, absolute, column_dim=1))

        with torch.no_grad():
            anderson = anderson_by_column(propagation_round, rest, 1, self.anderson_memory, self.anderson_regularization, column_settled,
                                          self.max_propagation_steps)
            state, settled, plain_evaluations = anderson.state, anderson.settled, 0
            anderson_evaluations, settled_by_anderson = anderson.map_evaluations, int(anderson.settled.sum())
            if not bool(settled.all()):
                # the fallback: the plain relaxation, from rest, for the columns not yet settled; with memory 0 Anderson
                # mixing was that relaxation, so the fallback continues it from its next round, the map's last value
                restart = anderson.last_value if self.anderson_memory == 0 else rest
                plain = anderson_by_column(propagation_round, torch.where(settled[None, :, None], state, restart), 1, 0, 0.0,
                                           column_settled, self.max_relaxation_steps, frozen_columns=settled)
                state, settled, plain_evaluations = plain.state, plain.settled, plain.map_evaluations
            del anderson
            worst_ratio = None
            if not bool(settled.all()):
                ratio = to_columns(settle_ratio(perturbation_state(state), perturbation_state(propagation_round(state)), relative, absolute,
                                                column_dim=1))
                worst_ratio = float(ratio[~settled].max())
        self.propagation_steps_taken = anderson_evaluations + plain_evaluations
        self.propagation_settled = bool(settled.all())
        self.propagation_calls += 1
        self.propagation_solve_record = {
            "anderson_map_evaluations": anderson_evaluations, "plain_map_evaluations": plain_evaluations,
            "columns": int(settled.numel()), "columns_settled_by_anderson": settled_by_anderson, "columns_settled": int(settled.sum()),
            "largest_change_to_allowance_unsettled": worst_ratio}
        if not self.propagation_settled:
            self.propagation_unsettled_calls += 1
            warnings.warn(f"the propagation did not reach its fixed point: {int((~settled).sum())} of {settled.numel()} columns unsettled after "
                          f"{anderson_evaluations} evaluations of Anderson mixing and {plain_evaluations} of the plain relaxation; the "
                          f"largest change at a node is {worst_ratio:.3g} times its allowance (rtol {relative:g}, atol {absolute:g})",
                          RuntimeWarning, stacklevel=3)
        return attach_implicit_gradient(propagation_round, state, 1, self.adjoint_settings, self.adjoint_solve_record)

    def present_nodes(self, perturbation_node_index: Tensor) -> Tensor | None:
        """[num_graph_nodes, batch_size, 1], zero for an entry node the perturbation is not seeded on; None without
        entry nodes. Padding (index -1) marks no node."""
        if self.entry_node_mask is None:
            return None
        batch_size = perturbation_node_index.shape[0]
        seeded = torch.zeros((batch_size, self.num_graph_nodes + 1), dtype=torch.bool, device=perturbation_node_index.device)
        seeded.scatter_(1, torch.where(perturbation_node_index >= 0, perturbation_node_index, torch.full_like(perturbation_node_index, self.num_graph_nodes)), True)
        present = ~self.entry_node_mask[None, :] | seeded[:, : self.num_graph_nodes]
        return present.permute(1, 0)[:, :, None].to(torch.float32)

    def share_extracellular_pool(self, state: Tensor) -> Tensor:
        """state [N, B, C] with the pool nodes' channels of the pooled classes replaced by their mean over those classes."""
        num_nodes, batch_size, _ = state.shape
        by_class = state.view(num_nodes, batch_size, self.num_cell_classes, self.channels_per_cell_class)
        pooled_mean = by_class[:, :, self.shared_pool_classes, :].mean(dim=2, keepdim=True).expand_as(by_class)
        replace = self.extracellular_pool_nodes[:, None, None, None] & self.shared_pool_classes[None, None, :, None]
        return torch.where(replace, pooled_mean, by_class).reshape(num_nodes, batch_size, -1)

    def gated_slot_values(self) -> Tensor:
        """The adjacency's stored values with every entry's weight times its edge's gate (decision 9.57), in the
        coalesced order of both the stacked [R * N, N] and the compressed [K, N] layouts, which share their entries. The
        entries and their slots were laid out at construction, so this is arithmetic over fixed indices."""
        weight = self.gate_entry_weight * self.edge_gates.edge_values()[self.gate_entry_origin]
        entries = {"row": self.gate_entry_row, "source": self.gate_entry_source, "target": self.gate_entry_target, "sign": self.gate_entry_sign,
                   "weight": self.gate_entry_weight, "relation_names": self.relation_names}
        values = self.normalised_adjacency_values(entries, self.num_graph_nodes, self.gate_normalisation, self.gate_divide_by_relations_feeding, weight=weight)
        return torch.zeros(self.gate_slot_indices.shape[1], dtype=values.dtype, device=values.device).index_add(0, self.gate_entry_slot, values)

    def reset_flip_collection(self) -> None:
        self.flip_collection = []

    def flip_effect_estimates(self) -> Tensor:
        """[num_edges] the first-order change in the loss if each edge flipped from the gates' read-out (models/edge_gates.
        flip_effect_estimates), from the gradients of the gated values every forward since reset_flip_collection kept.
        Under total_in_degree a group is a target node and each entry brings its weight to the divisor; the in-degree
        normalisation's cross-relation divisor is not supported here."""
        if self.edge_gates is None or not hasattr(self.edge_gates, "open_edges"):
            raise ValueError("flip estimates need hard edge gates (decision 9.62)")
        if self.gate_normalisation != "total_in_degree":
            raise ValueError("flip estimates are written for item 28's total_in_degree normalisation (the registered forward_cone is not built "
                             "for gates, decision 9.16)")
        gradients = [values.grad for values in self.flip_collection if values.grad is not None]
        if not gradients:
            raise ValueError("no gated values with a gradient were collected; set collect_flip_gradients and run a backward pass first")
        slot_gradient = torch.stack(gradients).sum(dim=0)
        return flip_effect_estimates(self.gate_entry_target, self.gate_entry_origin, self.gate_entry_sign * self.gate_entry_weight, self.gate_entry_weight,
                                     slot_gradient[self.gate_entry_slot], self.edge_gates.open_edges(), self.edge_gates.num_edges)

    def bottleneck_open_entries(self) -> Tensor | None:
        """[bottleneck entries] bool: whether any graph edge behind each entry is open at the gates' read-out, while the
        gates are binary; None otherwise (a stochastic sample is read, or there are no hard gates), when every entry is
        walked. Before hard gates every entry was always walked, and soft gates never close."""
        if self.edge_gates is None or self.bottleneck_entry_slot is None or self.edge_gates.binary_state_version() is None:
            return None
        open_edge = self.edge_gates.open_edges().to(self.gate_entry_origin.device)
        slot_open = torch.zeros(self.gate_slot_indices.shape[1], dtype=torch.float32, device=open_edge.device).index_add(
            0, self.gate_entry_slot, open_edge[self.gate_entry_origin].to(torch.float32)) > 0
        entries_open = slot_open[self.bottleneck_entry_slot]
        if self.bottleneck_entry_edge_count:  # a drug's mechanism edges, appended after the adjacency's entries, carry no gate
            entries_open = torch.cat([entries_open, torch.ones(self.bottleneck_entry_edge_count, dtype=torch.bool, device=entries_open.device)])
        return entries_open

    def gated_adjacencies(self) -> tuple[Tensor, Tensor]:
        """(stacked [R * N, N], compressed [K, N]) as sparse tensors with the gated values, for reading; the propagation
        multiplies through adjacency_product instead, whose value gradient forms no dense matrix."""
        values = self.gated_slot_values()
        stacked = torch.sparse_coo_tensor(self.gate_stacked_indices, values, (len(self.relation_names) * self.num_graph_nodes, self.num_graph_nodes), is_coalesced=True)
        compressed = torch.sparse_coo_tensor(self.gate_compressed_indices, values, (self.gate_num_rows, self.num_graph_nodes), is_coalesced=True)
        return stacked, compressed

    def adjacency_product(self, layout: str, dense: Tensor, gated_values: Tensor | None) -> Tensor:
        """The "compressed" or "stacked" adjacency times dense: the registered buffers without gates, the gated values
        through edge_gates.sparse_values_product with them."""
        if gated_values is None:
            adjacency = self.compressed_adjacency if layout == "compressed" else self.stacked_adjacency
            if adjacency.dtype != dense.dtype:  # the root-finder's solve in solve_dtype, over buffers in the parameters' format
                adjacency = adjacency.to(dense.dtype)
            return torch.sparse.mm(adjacency, dense)
        if gated_values.dtype != dense.dtype:  # likewise; the cast is differentiable, so the gates' gradients still arrive
            gated_values = gated_values.to(dense.dtype)
        num_rows = self.gate_num_rows if layout == "compressed" else len(self.relation_names) * self.num_graph_nodes
        return sparse_values_product(getattr(self, f"gate_{layout}_indices"), gated_values, dense, num_rows,
                                     getattr(self, f"gate_{layout}_transposed_indices"), getattr(self, f"gate_{layout}_transposed_order"))

    def forward(self, perturbation_node_index: Tensor, perturbation_sign_and_magnitude: Tensor, relation_adjacencies=None) -> Tensor:
        """The gated response field [B, N, D]; relation_adjacencies is accepted for the message passing signature and
        ignored, since the signed adjacency is built once from the edges given at construction."""
        gate = self.node_gate(perturbation_node_index)  # [1, N, D], or [B, N, D] under seed_masked
        response = self.response(perturbation_node_index, perturbation_sign_and_magnitude)
        if self.response_scale == "signed_log":
            response = torch.sign(response) * torch.log1p(response.abs() / torch.exp(self.log_response_scale))
        return (response @ self.channel_expansion) * gate

    def descriptor_parameters(self) -> list[nn.Parameter]:
        """The parameters that read the descriptor columns on their own (zero_init_slow), for their own learning rate."""
        return [] if self.descriptor_gate is None else list(self.descriptor_gate.parameters())

    def node_gate(self, perturbation_node_index: Tensor) -> Tensor:
        """sigmoid of the gate logit per node, [1, N, D]; under seed_masked [B, N, D], with each perturbation's perturbed
        nodes gated on their structural columns only."""
        if self.descriptor_gate is not None:
            logit = (self.output_gate(self.node_features[:, : self.num_structural_columns])
                     + self.descriptor_gate(self.node_features[:, self.num_structural_columns :]))
            return torch.sigmoid(logit)[None, :, :]
        gate = torch.sigmoid(self.output_gate(self.node_features))[None, :, :]
        if self.descriptor_treatment != "seed_masked":
            return gate
        gate_without_descriptors = torch.sigmoid(self.output_gate(self.node_features_without_descriptors))[None, :, :]
        seed_rows = seed_unit_mask(perturbation_node_index, self.num_graph_nodes, self.seed_mask_partner_index)
        return torch.where(seed_rows[:, :, None], gate_without_descriptors, gate)

    def perturbation_difference_field(self, perturbation_node_index: Tensor, perturbation_sign_and_magnitude: Tensor, relation_adjacencies=None) -> Tensor:
        """The response is linear in the input, so the unperturbed field is zero and the difference field is the field."""
        return self.forward(perturbation_node_index, perturbation_sign_and_magnitude)
