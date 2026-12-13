# What the model's "settle point" is, as built and as decided, and when it could equal the physiological one

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** One of five passes of the session's answer to the owner's settle-point worry of 8 December 2026; the
> filing note of `settle_point_as_built_2026-12-08.md` (the inventory) says what the five are, what the owner answered,
> and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes, after one restart. The first pass stopped after section 1; a restarted pass read its log and
> report, continued and finished (the last lines of the log). Section 1 was read at `7aa58713`, a local commit on no
> origin branch, and the rest at `b2e857f7` (on `main`); the three commits between them change no line section 1 cites.
>
> **Independent check.** `settle_point_as_built_2026-12-08.check_evidence.md` (Opus 5.5, 8 December 2026) gives verdicts
> on this report in its section 3, among them: section 1 holds; the summary's "only if all of these hold" is proved only
> when every node can be a seed; the bounds of 3.2 (b) and (d) hold only in a fixed common unit; the q = 0.9 guarantee
> and 1.6's "impossible in exact arithmetic" fail on graphs where an entry node receives an edge; 3.1 item 9 is right
> for conserved totals but not for integral feedback; and 5.8's "None of the comments I checked was stale" holds for the
> three it checked, while two others (LRE:1794-1795 and ER:289-290) state the criterion as it stood before 7 December.
> The body is not corrected for these.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, "this scratch folder", `/tmp/...`)
> name its working copy, which is not kept; the filing note of `settle_point_as_built_2026-12-08.md` gives the filed
> name of each. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commits its
> header names (`b2e857f7` and `a40bc539` are on `main`; `7aa58713` is on no origin branch).

Written 8 December 2026 on Opus 5.5, not Fable: a reading of the repository and mathematics derived here, not research.
No literature was searched or read; nothing physiological is asserted from memory. Where a statement would need the
literature, it is listed under "Needs a Fable pass" at the end.

Repository read: `/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208`. Section 1 was read
at HEAD `7aa58713` by the first pass and the rest at HEAD `b2e857f7` by the restarted one; the three commits between
them (`f0ad2325`, `a6720a51`, `b2e857f7`) touch `CLAUDE.md`, generated pages, one decision row (9.97) and a study-sheet
diagram label, and no code, no amendment and no line of `docs/study_sheet.md`, so section 1's line numbers stand. `docs/status.md` is
generated at `f0ad2325` on 2026-12-08 (one commit behind HEAD; the commits after it change no decision status). Paths below are relative to that worktree; `LRE` is
`mechanistic_pathway_learning/models/linear_response_encoder.py`, `RF` is `mechanistic_pathway_learning/models/root_finder.py`,
`PR` is `docs/preregistration.md`, `OD` is `docs/open_decisions.md`, `SS` is `docs/study_sheet.md` (copy of the doc's
revision 271, 8 December 2026, `SS:3`).

The tested model is the linear-response encoder with the noisy-OR head (`configs/registered_rules.json`,
`tested_models`: "One model: the noisy-OR configuration of the linear-response encoder"), run as
`confirmatory_v2_linear_response_noisy_or` (`experiments/run_main_model_batch.py:293-294`, with
`LINEAR_RESPONSE_ENCODER_V2` at `:58-59`: `--encoder linear_response --cofactor-relations --cell-class-weights ...
--extracellular-coupling`). Everything not set there takes the trainer's defaults (`experiments/run_main_model.py`
`:1999` limiting_step, `:2002` positive input weights, `:2031` 4 channels unless cell classes set them, `:2042`
response scale linear, `:2046` normalisation forward_cone, `:2060` cross-relation mean), and
`resolve_registered_defaults` turns on compartment pH, reversible reactions and the cofactor relations for this
encoder (`experiments/run_main_model.py:511-530`).

## Summary

### As built

- **What the settle point is.** For each seed column, h* = (I - P W)^{-1} P u (1.1). It is the unique fixed point of
  a contraction: every relation gain is below 0.9 in absolute value, and every row of the forward-cone-normalised
  adjacency sums to at most 1 (1.4).
- **What a node's state is.** A deviation from rest in arbitrary units, in which only sign and ratios carry meaning
  (1.2).
- **How a perturbation enters.** As a constant input, sign x magnitude x a learned per-channel weight. There is no
  occupancy and no exposure (1.3).
- **How it is found.** By Anderson mixing from rest, with a per-node settle test at rtol = atol = 1e-12 and implicit
  differentiation (1.5).
- **How it is read.** The bottleneck and the pH weight multiply it once, and the noisy-OR head reads it once (1.7).

### As decided (items 37f and 40; not built, except the solver)

- Saturation, a floor at -1, a headroom, the bottleneck and the pH ceiling go inside the loop.
- The 0.9 clamp and the `forward_cone` rule go in the saturation commit.
- The input becomes occupancy, raised in levels k/N from rest. Each level's steady state is solved from the previous
  level's, and is called stable at equal rates (Re lambda < 1). A fold's jump is kept and flagged. An oscillation is
  read at its centre.
- The prediction is each symptom's highest logit over the levels.
- The registered text leaves five things open (2.1):
  1. whether saturation acts on the node or on the edge;
  2. its form and its slope at rest;
  3. how the gains are parameterised without the clamp, and whether item 37g reaches them;
  4. what scales the adjacency once `forward_cone` leaves;
  5. where the bottleneck and the pH ceiling sit inside the loop.

### (1) When it could equal the linear response (derived, 3.1)

The built fixed point equals the linear-response steady state -J^{-1} B u only if all of these hold:

- the true local coefficients G = I + D^{-1} J, in some choice of node units, equal one shared gain per relation
  times the edge's share, on exactly the graph's edges;
- every absolute row sum is below 0.9;
- each node keeps one divisor across seeds;
- the input equals D^{-1} B u, and is zero away from the seeds;
- the post-loop multipliers equal 1.

The matrices G that meet this form a set of dimension about n + R inside a space of dimension |E| (about 50,000 + 28
against 270,000 on the study sheet's round figures). So for a physiology in general position, no parameter setting
reproduces the linear response, even with a perfect graph. On this model the owner's statement is right, and the
cause is the structure, not the parameters.

Even an exact linear response is the physiological settle point only to first order. That needs a small
perturbation, the stable branch through rest, and no pure integrator and no conserved total. A knockout, entered at
-1, is not a small perturbation.

### (2) What the built parameterisation can represent (derived, 3.2)

It cannot represent an arbitrary stable Jacobian. In its common unit it cannot represent:

- a path gain above 0.9;
- a downstream node larger than the seed;
- a seed held below about 0.53 of its input, so no perfect adaptation;
- a two-node loop gain above 0.81;
- a second stable state.

A stable linear system has none of these limits. Each is shown with a two-node example.

### (3) What the amendments keep or lift (derived, 3.3 and 3.4)

- **Lifted:** the cap, the seed-dependent divisor and the uniqueness assumption. Saturation is added.
- **Kept:**
  - one gain per relation per channel;
  - the fixed signs;
  - the equal-weight pool;
  - equal response rates in the stability test.
- **Amplification and strong feedback** become representable only through the two open choices above, the gain
  parameterisation and the replacement scaling. While both stay bounded by 1, the limits of (2) hold with 1 in
  place of 0.9.
- **The equal-rate stability test** can class a ring as oscillating when it is stable at its true rates (a
  three-node negative ring with loop gain between 8 and 24.2 at rates 1, 1 and 10).
- **The prototype's stepped test** is stricter than the registered test at every step size.

---

## 1. The settle point as built (on main now)

### 1.1 The update equation

The module docstring gives it (`LRE:14`):

    h(t + 1) = sum_r gain_r * (S_r h(t)) + u

and the code's one round is `propagation_round` (`LRE:1711-1736`). Written out with every factor the registered
configuration switches on (derived here from those lines; the indices are node i, column m, channel c):

    F(h)_{i,m,c} = Pres_{i,m} * Pool_c[ sum_{rows k into i} g_{r(k),c} * rho_{k,m} * (A_k h_{.,m,c})
                                         + sum_{entry edges e into i} s_e w_e sigma(q_{r(e),c}) h_{src(e),m,c}
                                         + u_{i,m,c} ]

- `A_k h` is one compressed row of the static signed adjacency, entry `sign * w / sum(w at the target)` over every
  relation (`LRE:1290-1294`, "one per-node divisor over all relations together"); `w` is 1 except on item 13's
  conductance shares (`LRE:1183-1191`).
- `g_{r,c}` is the relation gain (`LRE:1302-1307`): `self.maximum_gain * torch.where(self.relation_is_unsigned[:, None],
  either_sign, positive)` with `positive = sigmoid(logit)`, `either_sign = tanh(logit)` and `maximum_gain = contraction
  = 0.9` (`LRE:745`, `LRE:1064`). So signed relations have g in (0, 0.9) and the one unsigned relation, `binds`
  (`LRE:140`), has g in (-0.9, 0.9). One gain per relation per channel, shared by every edge of that relation
  (`LRE:1101`; `SS:160`: "The operator's 476 gains (28 relations x 17 channels) are each shared by every edge of
  their relation").
- `rho_{k,m}` is the forward-cone rescale, `total / cone divisor` at the row's target for column m (`LRE:1385-1392`),
  which turns `sign * w / total` into `sign * w / cone` (`LRE:1035-1037`).
- Entry edges (a compound's mechanism edges) are added "on their own: no in-degree divisor, and no part in the mean or
  the mixture across relations" (`LRE:1727-1728`), with gain `sigmoid(self.entry_gain_logit)` in (0, 1) (`LRE:1708`),
  not multiplied by 0.9.
- `Pool_c` replaces the extracellular pool nodes' channels of the pooled classes by their mean over those classes
  (`LRE:1881-1887`); `Pres` zeroes an entry node that the perturbation does not seed (`LRE:1870-1879`).
- Damping: the line is `state = (1.0 - self.damping) * state + self.damping * (relation_messages + node_major_input)`
  (`LRE:1731`) with `damping: float = 1.0  # no damping, the owner's ruling of 7 December 2026` (`LRE:744`), so the
  round is undamped.
- The cell-class weights do not enter the loop under the registered `limiting_step` rule: `node_weight = None if ...
  self.class_weight_rule != "product"` (`LRE:1699`).

The settle point is the fixed point `h* = F(h*)`. Because F is affine in h (derived: every operation in the round is a
sum, a product by a parameter or a buffer, a mean, or a 0/1 mask), it is

    h*_m = (I - P_m W_m)^{-1} P_m u_m,      W_m = sum_r diag(g_r) S_r^{(m)} + E,

with P_m the pool-and-presence projection, `S_r^{(m)}` the cone-rescaled adjacency of column m and E the entry-edge
block. The repository says the same of the study sheet's reading, `SS:348` (`h^* = (I - G)^{-1}\tilde u`), and item 42
(1): "A fixed point of the encoder's round, h = P(sum_r gain_r S_r h + u), P being the extracellular
pool's mean and the presence mask." (`PR:4123`)

After the fixed point, three multipliers act once and do not feed back (`LRE:1757-1771`):

- the limiting-step bottleneck `b` (max over routes of min expression along the route), in [0, 1], per class:
  `state = state * bottleneck.repeat_interleave(...)` (`LRE:1766`);
- the compartment pH weight `exp(-(dpH / width)^2)`, `dpH = -log10(1 + s * deviation)` (`LRE:1420-1427`), which is
  inert in a run because "no trainer code calls" the calibration, "so in a run the sensitivity keeps its starting value
  and the ceiling is inert" (`LRE:1435-1438`);
- the calcium-store weight, off by default (`experiments/run_main_model.py`, `--calcium-stores ... default=False`).

So what the head reads is `b * w_pH * h*`, not `h*`. The code states the cost of putting `b` after the loop: "the
rule therefore conditions the magnitude of a class's response on its expression and no longer conditions the route"
(`LRE:352-353`), and that the limiting-step rule "overstates: ... b scales that whole sum by the best route's
bottleneck, so a contribution that arrived through a thin route is credited at the widest route's ceiling"
(`LRE:358-361`), "which is why this is a registered choice and not a correction" (`LRE:357`).

### 1.2 What a node's state means, and its units

- "The system is linear in the input, so the unperturbed response is zero and the field is a difference field by
  construction: no base state, and no node identity, enters it" (`LRE:84-85`).
- Units: "The model's deviations are in arbitrary units set by the input magnitudes and the gains, so there is no
  scale to derive one from" (`LRE:1433-1434`). The study sheet's table: h is the "Steady-state deviation of each node
  from its unperturbed state ... its size is not calibrated to any measured concentration", range "arbitrary units;
  sign = up or down" (`SS:194`); "'arbitrary units' means the scale is set by the input magnitude and the learned weights, so
  only sign and ratios carry meaning" (`SS:176`).
- One state per node per channel; with cell-class weights the channels are one per class (`LRE:1065-1074`;
  `--channels-per-cell-class` default 1, `experiments/run_main_model.py:1988`), 17 classes per `SS:160`.
- One reading the repository records but has not adopted: under the metabolic-control reading, "with the input weight
  fixed at 1 and the seed given as a fraction of activity (a knockout is -1), the field is a fractional deviation"
  (row 9.110, `OD:230`, the Fable design review's correction of 4 November 2026). In the built code the input weight is
  free (`LRE:1106-1107`, `exp(log_input_weight)`), so that reading does not hold as built.

### 1.3 How a perturbation enters

- `u = sign * magnitude * the channel's input weight at each perturbed node` (`LRE:1310`, `sustained_input`), held at
  every round ("u carries the perturbation at its nodes at every step", `LRE:16`). The input weight is
  `exp(log_input_weight)`, positive, learned, starting at `-0.5 * log(C)` (`LRE:1106-1107`, `LRE:1485-1487`).
- Sign: +1 gain, -1 loss (`SS:182`, table row "sign and magnitude": "sign +-1; magnitude >= 0").
- Magnitude: a compound's target is "seeded with magnitude 1 spread over" its graph nodes
  (`mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py:652`, `:819`: "magnitude is 1 / number
  of graph nodes under each target"); an allele's stated magnitude must lie in (0, 1]
  (`mechanistic_pathway_learning/evidence/allele_mechanisms.py:306-308`). A compound is seeded on its own entry node
  "with sign 1 and magnitude 1; the mechanism edges carry the sign and the magnitude to the targets"
  (`mechanistic_pathway_learning/evaluation/experiment_data.py:505-506`, `:692-700`).
- Occupancy is not an input: the study sheet's equations table lists "Occupancy (not a model input) | theta = C / (C +
  K)" (`SS:228`); case 5 of concept 3: "154 of 222 drugs enter at 1, the size of a complete knockout or full
  activation, whatever their dose" (`SS:371`). Row 9.81's review point (vi): "The occupancy input the proposal leans on
  is not built (8.1: 'no model path computes an occupancy, feeds it to an encoder or reads has_measured_occupancy')".
- Exposure: none. There is one level per perturbation, the full input, so the response is positively homogeneous in the
  magnitude up to the post-loop pH weight (`LRE:363-366`: "the response stays positively homogeneous of degree one").

### 1.4 Every constraint on gains and edges

1. Gain cap: |g_r| < 0.9 for every relation and channel (`LRE:1302-1307`; `SS:218`: "Contraction bound |g_r|
   <= 0.9, and each row of sum_r |S_r| <= 1").
2. Signs: fixed by the graph for every signed relation, the gain being positive; only `binds` takes a learned sign
   (`LRE:26-27`, `LRE:1262-1264`: "the learned gain carries the sign"). Derived relations carry a fixed -1:
   `depletes_substrate` (reaction -> substrate, `LRE:1226-1236`) and `product_opposes` (product -> reversible reaction,
   `LRE:127-139`, `LRE:1237-1256`).
3. Row sums: "every row of sum_r |S_r| sums to at most one" (`LRE:29`); under total_in_degree "the unsigned row sums
   are one" (`LRE:453-454`). Item 28 says what this is: "It cannot be justified as physiology ... mass balance at a
   metabolite is a signed **sum**, and the per-node divisor exists so the row sums are at most one and the iteration
   contracts, which is a numerical requirement" (`PR:2196-2198`); item 34a: "Item 28's reasoning stands: the divisor is
   a numerical requirement for the contraction, not physiology" (`PR:2640`).
4. Forward-cone divisor (the registered `normalisation`, `configs/registered_rules.json`): "Each edge is divided by the
   destination's in-degree summed over every relation, counting only the edges whose source the seed can reach, per
   seed; unsigned row sums over the edges that carry are one." Each seed is its own column with its own divisor and "a
   perturbation's response is the sum of its seeds' columns" (`LRE:466-467`). The study sheet records it as a modelling
   choice: "Whether resting inputs should dilute it is the 9.16 modelling choice, not an established fact" (`SS:188`).
5. Within a row, two edges of one relation carry magnitudes in the ratio of their weights w (1 : 1 unless they are
   conductance shares), because the gain is shared (derived from `LRE:1294` and `LRE:1717-1722`).
6. Class weights in [0, 1] ("or the iteration may not contract", `LRE:1069-1070`); b in [0, 1]; the pH weight in (0,
   1] (`LRE:1409`).
7. Currency metabolites receive but do not send (`LRE:35-37`, `LRE:1259-1261`).
8. Contraction: "gains are bounded by contraction < 1, so the transition is a contraction in the max norm, the fixed
   point is unique and the iteration converges to it from any start" (`LRE:30-31`). Item 7: "the update is bounded so
   that it is a contraction, without which the iteration has no fixed point" (`PR:1339`). Item 42 (1): "In this
   build only, the 0.9 gain clamp and the normalisation divisor stay (9.157 (b)), because a linear map without them can
   have no stable state" (`PR:4126-4127`).

### 1.5 How the fixed point is found

- Root-finder of decision 9.157 (`LRE:1776-1868`; `RF` whole): Anderson mixing (type II, memory 5, regularization
  1e-8, `LRE:436-437`) from rest, "the zero state" (`LRE:1784`), with coefficients per column (per seed under
  forward_cone), evaluated in float64 (`LRE:440`).
- Settle test per perturbation, on the sum of its seed columns: "every node and channel of its state has |F(h) - h| <=
  fixed_point_tolerance * |h| + fixed_point_absolute_tolerance" (`LRE:1786-1787`), with rtol = atol = 1e-12
  (`LRE:432-433`, the owner's ruling of 7 December 2026; item 42 (3), `PR:4143-4147`).
- Caps: 60 Anderson evaluations, then the plain undamped relaxation from rest for up to 300 more (`LRE:434-435`,
  `LRE:1842-1848`).
- The guarantee stated in the code: "one undamped round contracts by at most q = 0.9 in the max norm while the gain
  clamp stands, so every node settles within (rtol * M + atol) / (1 - q) of the fixed point" (`LRE:249-250`).
- Backward: implicit differentiation, "w solving w = g + J^T w, where g = dL/dh and J = dF/dh at h*" (`RF:55-57`),
  solved by the same mixing, tolerance 1e-5, cap 200 (`LRE:438-439`).
- Stability is not checked, by design: "Nothing here checks it, because on the encoder this is built for the map is a
  contraction ... so its fixed point is unique and the relaxation settles on it from anywhere" (`RF:38-43`).

### 1.6 When no fixed point, or no stable one, exists

As built the clamp and the row sums make this impossible in exact arithmetic (1.4 item 8). If the caps are reached
anyway, the perturbation "is not returned silently: a RuntimeWarning names how many columns did not settle ...
propagation_settled is False ... Its last iterate is returned and differentiated as though it were the fixed point,
which it is only approximately" (`LRE:1800-1804`); an adjoint solve that does not settle raises (`RF:290-292`; item 42
(4), `PR:4159-4160`: "This holds until the saturation commit"). Multistability and oscillation are excluded by
construction: `SS:374` case 8, "excluded by the contraction bound as built"; row 9.81's review (iii): "Multistability
(case 8) is excluded by the contraction, by design".

### 1.7 How the symptom readout is taken

- `forward` returns `(response @ self.channel_expansion) * gate` (`LRE:1962`), with `response` linear by default
  (`--response-scale` default "linear", `experiments/run_main_model.py:2042`) and `gate = sigmoid(output_gate(node
  features))` per node (`LRE:1975`). The study sheet: the field is "what the head reads, not a physiological quantity"
  (`SS:198`).
- Noisy-OR head: `gated_pool = einsum("kn,bnd->bkd", module_support, node_state_field)` (sum pooling), activation
  `sigmoid(sum_d gated_pool * readout + bias)` (`mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py:229-233`),
  then `P(s) = 1 - (1 - leak_s) * prod_k (1 - link_{k,s} * activation_k)` (same file, docstring lines 16-17).
- There is no exposure ramp and no maximum over levels as built: one fixed point per perturbation, read once. Item 40,
  which adds the ramp and "each symptom's highest logit", is "not built: it is built with 37f's encoder" (`OD` row
  9.153, status cell).


---

## 2. The settle point as decided (registered, not built)

What is decided and not built: amendment item 37f (registered 23 November 2026, `PR:3125-3165`), item 37g
(`PR:3167-3204`), item 40 (registered 24 November 2026, amended 7 December, `PR:3989-4073`), the occupancy input of
item 29 and 37h (`PR:2474`, `PR:3206`), decision 9.81 ("ruled and registered, not built", `OD:201` status cell) and
9.153 ("not built: it is built with 37f's encoder", `OD:263` status cell). Of 9.157 only the part still owed is
"decided, not built": "Still owed: item 37f's saturation commit (which withdraws the normalisation rule and the 0.9
clamp) and re-measuring M on v5" (`OD:267`, addition of 8 December 2026). `docs/status.md` (stamp `f0ad2325`) lists
9.81 under "Waiting on the owner" and 9.153 and 9.157 under "Owed by a session first".

### 2.1 The update equation

**No registered text writes the decided update as one equation.** Item 42 (1) writes the built one and says "The
registered design is otherwise" (`PR:4128`). The decided update is named by parts in 37f:

- "(1) saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of saturated steps
  keeps a nonzero gradient" (`PR:3132-3133`);
- "(2) a floor at -1 for every node, activity not being able to fall below zero" (`PR:3133-3134`);
- "(3) a sourced upward headroom per node wherever one can be sourced, by 37e" (`PR:3134-3135`), 37e defining
  "Headroom is (maximum - rest)/rest" (`PR:3090`);
- "(4) a learned headroom per relation type as the fallback where no value is sourced, and none where no ceiling
  exists" (`PR:3135-3136`), "so the nine populations sourced as unbounded get no ceiling" (`PR:3137-3138`);
- "(5) the 0.9 gain clamp removed; (6) the bottleneck and the pH ceiling inside the loop" (`PR:3139`);
- item 40 (1): the input at level k is k/N of the full exposure, k = 1..N (`PR:4011-4012`).

A template consistent with those words (derived here; it is not in the repository, and each bracketed choice is one
the registered text leaves open):

    h <- Phi_k(h) = N_[form, place]( P[ sum_r g_r S_r h + E h + (k/N) u ] ),   k = 1..N,

with N a soft saturation that is -1 at its floor, H_i (sourced) or H_r (learned per relation type) at its ceiling, or
unbounded above where no ceiling is sourced, and with the bottleneck b and the pH ceiling moved inside Phi at a place
not stated. What the text leaves open, each checked by reading the passages above and grepping `docs/` for
"unclamped gain", "clamp removed" and "without the gain clamp" (a grep that finds nothing is not proof of absence):

1. **Node or edge.** 37f (2) puts the floor at -1 "for every node" and 37f (3) the sourced headroom "per node";
   37f (4) puts the fallback "per relation type". Row 9.81's session reasoning of 6 November 2026, on Opus and marked "not research", argues
   "**(3) Saturation belongs to the edge, not the node**", "A saturation constant belongs to one ligand acting on one
   protein", and ends "Nothing here is ruled" (`OD:201`). I found no ruling that settles node against edge.
2. **The form.** "Michaelis-Menten or Hill" (37f (1)); neither the slope at rest nor the ceiling's relation to the
   slope is registered. The exposure-ramp pilot's planted networks update "as h <- S(W h + u) with the stand-in saturation
   S(x) = (1 + H) / (1 + H exp(-n x)) - 1", and are "test values, not sourced, registered or physiological"
   (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:45-47`).
3. **The relation gains once the clamp goes.** 37f (7) says "both without the gain clamp" and "unclamped gains"
   (`PR:3141-3144`). I found no text that states the new parameterisation (whether g_r stays a sigmoid or tanh of a
   logit without the 0.9, or becomes unbounded). Item 37g's rule, "A learned parameter is clamped to whatever bound
   its own evidence supplies, and one with no bound of any kind stays fixed" (`PR:3167-3168`), "should probably apply
   to other param types too" (the owner, `PR:3168-3169`); I found no text saying whether it reaches the relation
   gains, which have no evidence bound in anything I read. Read literally it would fix them; that reading is the
   owner's to confirm or reject, not a finding.
4. **The normalisation once `forward_cone` leaves.** The owner withdrew the rule on 20 November 2026 ("R7 I'm just
   saying it's no longer needed so unregister it", `PR:3156`), and it leaves "in the commit that puts saturation
   inside the loop" (`PR:3161`; 9.157 (b)). I found no text naming what scales S_r after that. The code offers
   no unnormalised option: `NORMALISATIONS = ("in_degree", "spectral", "total_in_degree", *CONE_NORMALISATIONS)`
   (`LRE:473`), introduced by the comment "how the signed adjacency is scaled so the iteration contracts" (`LRE:441`),
   and removing the rule from `configs/registered_rules.json` does not by itself change the trainer default
   (`experiments/run_main_model.py:2046`, `default="forward_cone"`).
5. **Where b and the pH ceiling sit inside the loop**, and whether b stays a per-class multiplier of the state.

Everything else in the built round (1.1) stands as far as I found: the signs, the shared per-relation-per-channel
gains, the entry edges without a divisor, the pool mean and the presence mask. Item 40's ramp is outside the round:
it changes u from level to level.

### 2.2 What a node's state means, and its units

- "A state h is a node's deviation from rest" (`mechanistic_pathway_learning/models/exposure_ramp.py`, module
  docstring, line 13).
- A floor at -1 meaning "activity not being able to fall below zero" (37f (2)) and a headroom of "(maximum -
  rest)/rest" (37e) both fix the scale: they mean what they say only if h_i = (x_i - x_i,rest) / x_i,rest, a
  dimensionless fractional deviation (derived here: x_i >= 0 is the same statement as h_i >= -1 only under that
  scaling). The Fable design review's correction on row 9.110 gives the same reading and its condition: "with the
  input weight fixed at 1 and the seed given as a fraction of activity (a knockout is -1), the field is a fractional
  deviation" (row 9.110, `OD:230`). Row 9.110 is open and listed as waiting on the owner
  (`docs/status.md:21`); I found no ruling that fixes the input weight at 1, and as built it is learned
  (`LRE:1106-1107`). So, as decided, the floor and the headroom assume a fractional scale that the learned input
  weight does not guarantee. This is a gap in the decided design as written, recorded and not resolved here.
- Not every node is fractional in the decided design: "The pool shares in the decided version are the pump-clamped
  pool sensitivities, carried in millivolts like the conductance edges and not rescaled to sum to 1 (decision 9.129,
  ruled 12 November 2026)" (`SS:256`); item 37d's "pool edges in a conductance edge's unit" are "coded in the
  `pores_and_clamped_pools` build alone, so no committed graph carries them" (`PR:3061-3066`); and 37f leaves "the
  two-sided bound on `VM_c` in state units" to be "computed from the built edges once item 37 is built"
  (`PR:3151-3152`).

### 2.3 How a perturbation enters

- **Occupancy.** "Target occupancy is a model input" (item 29, `PR:2474`); "Off-targets all enter the input at their
  occupancy ... occupancy is the magnitude" (`PR:2545-2546`), `occupancy = C / (C + Kd)` (`PR:2488`); "As
  decided in item 37 (not built), a drug's seed is split across its targets by occupancy (37h)" (`SS:56`); "None of
  this is built: today a drug enters at +1 on its own node" (`SS:62`).
- **Exposure.** Item 40 (1): "A drug perturbation is raised from 0 to its full exposure in levels evenly spaced in
  the input's own units" (`PR:4004`); "The full exposure is the drug's therapeutic input under items 37h and 37k
  once they are built, and until then the input it enters with today" (`PR:4005-4006`); "the levels are k / N of the
  full exposure, k = 1..N" (`PR:4010-4011`); N is "set by measured time" (item 40 (7), `PR:4061-4069`) and is not yet set.
  The levels are spaced in the input's units, so in occupancy where occupancy is the input; whether a level's
  occupancy is recomputed from a concentration k/N of the therapeutic one is not stated in what I read.
- **Genes and alleles.** "lifelong and has no ramp: it is read at its full level alone, the steady state of 37f
  reached from rest" (`PR:4008-4009`). Sign as built (-1 loss, +1 hypermorph, `SS:56`); with the floor, a complete
  loss at -1 sits on the floor.
- **Rest is not read**: "the levels are k / N of the full exposure, k = 1..N, so a drug that lowers a symptom's logit
  at every level above rest is read at its highest level above rest" (`PR:4010-4012`).

### 2.4 Constraints on gains and edges, as decided

| Constraint as built (1.4) | As decided | Where |
| --- | --- | --- |
| \|g_r\| < 0.9 | removed | 37f (5), `PR:3139`; moved to "the commit that puts saturation inside the loop", 9.157 (b) |
| per-relation, per-channel shared gain | unchanged in anything I read | 37f does not mention it |
| signs fixed by the graph; `binds` learned | unchanged in anything I read | |
| row sums of sum_r \|S_r\| <= 1 (cone divisor) | the rule leaves with the saturation commit; replacement not stated | 37f `[R 7]`, `PR:3155-3162`; 9.157 (b) |
| contraction, one fixed point | not assumed: "from the saturation commit on the solver does not assume uniqueness" | item 42 (1), `PR:4129-4130` |
| none on node state | floor -1 every node; ceiling H sourced, learned per relation type, or none | 37f (2)-(4) |
| bottleneck b, pH weight after the loop | inside the loop | 37f (6) |
| parameter bounds | "clamped to whatever bound its own evidence supplies", "by a bounded transform rather than by projection" | 37g, `PR:3167-3175` |

The study sheet states the consequence: "Item 37f (not built) removes the 0.9 clamp, so several steady states are
possible; item 40 reads the one reached from rest as the exposure rises" (`SS:218`), and "Uniqueness is then no
longer guaranteed" (`SS:337`).

### 2.5 How the steady state is found

- Per level, "the unclamped relaxation with saturation inside (37f (1) to (6)) runs from the previous level's state,
  accelerated by Anderson mixing" (item 40 (4), `PR:4024-4026`); the first level starts from rest (`PR:4006-4007`,
  "the branch continued from rest"). A solve is never warm-started from an earlier epoch (9.157 (e)).
- Backward: "differentiates implicitly, with a matrix-free iterative solve, at the level where each symptom's maximum
  falls" (`PR:4026-4027`); one adjoint solve per distinct peak level.
- **Stable**: "Stable means the relaxation settles on the state; that is stability under equal response rates, which
  is the criterion registered, and its dependence on unequal rates is disclosed" (`PR:4029-4030`). Added 7 December
  2026: "When the clamp is removed (37f (5)) the continuous-time system the encoder stands for calls a state stable
  where every eigenvalue's real part is below one, which the iteration's magnitude test does not match for a strong
  negative feedback loop; so (4)'s stability test, once built, reads the continuous-time condition. (The session's
  reasoning from linear stability theory, not a source reading.)" (`PR:4040-4044`). So the registered criterion is
  Re lambda_i(J_Phi) < 1 for every eigenvalue of the round's Jacobian at the state.
- **Discrepancy to flag**: the prototype the build starts from (9.157 (d)) still tests the stepped relaxation, not
  the continuous-time condition: `relaxation_growth_rate` estimates the growth per step of "I + step_size (J - I)",
  and "Below 1 the relaxation contracts at the state, so it settles there: stable in item 40 (4)'s sense"
  (`mechanistic_pathway_learning/models/exposure_ramp.py:283-292`; last changed `8e3c6b27`, 7 December 2026). For any
  step s > 0 that test is stricter than Re lambda < 1 (derived in 3.4 below); at s = 1 it is |lambda| < 1, the
  magnitude test item 40 (4) says does not match.
- Tolerances: item 42 (3)'s rtol = atol = 1e-12 per node, registered for the linear build; its guarantee rests on
  "while the gain clamp stands one round contracts by at most q = 0.9" (`PR:4147-4148`), which the decided design
  removes. No tolerance or guarantee for the saturating build is registered in what I read (derived consequence in
  3.4).

### 2.6 When there is no stable steady state, or several

- **Several**: "the branch from rest is read" (item 40 (5), `PR:4045`); "A state the system does not reach from rest
  as the exposure rises does not enter the prediction, and decision 9.138's search, deferred, becomes a robustness
  reading when it is built" (`PR:4045-4047`); "Left out is a state only another history reaches, such as an earlier
  dose or a stressor, which the model does not hold; that is a registered limitation" (`PR:4050-4052`).
- **A fold**: "the next level's relaxation lands on another stable state; the jump is what the dynamics do, and it is
  kept and flagged as 37f's bifurcation flag" (`PR:4030-4032`).
- **No settling (oscillation)**: "read at the centre of the oscillation, each node halfway between the highest and
  the lowest value it takes over one cycle ... and flagged as oscillating"; the gradient by "unrolling one cycle of the
  relaxation and backpropagating through its steps" (`PR:4032-4037`). Item 42 (4)'s rule (warn, return the last
  iterate, differentiate it) "holds until the saturation commit" (`PR:4160`).
- **What the pilot measured** (planted networks only, no graph; `docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md`,
  27 November 2026, commit `f5bf64f`, run while the encoder was damped at 0.5, so history for the current undamped rule): "Where the
  oscillation starts depends on the step size" (`:143`); "The centre read depends on the step size ... 0.876, 0.475,
  0.194 and 0.097 at steps 0.1, 0.05, 0.02 and 0.01" (`:146-147`); "At step 0.5 the ramp refuses this loop's rest
  state ... although the ODE's rest is stable" (`:148-150`); and the unrolled-cycle gradient "does **not** match
  finite differences of the whole readout, where the cycle's first state is re-solved too" (`:191-192`). Row 9.153's
  status cell: the pilot ran "with six results not as item 40 writes them" (`OD:263`).

### 2.7 How the symptom readout is taken

- "At each level the head maps the whole steady state to symptom logits, so every reading is of one state. Each
  symptom's prediction is its highest logit over the levels, taken hard, so the gradient flows through the level that
  attains it" (item 40 (2), `PR:4014-4016`).
- This replaces 37f (7)'s readout, "the root-finder's search for several steady states of the full perturbation and
  the noisy-OR across the stable ones" (item 40 (6), `PR:4052-4054`); the head itself (noisy-OR over modules, 1.7) is
  unchanged in what I read.
- The per-round readings are not a prediction: "A peak over rounds would mostly read those three" (relative response
  rates, step size, input time course), "This answers 37f's `[R 5]`" (`PR:3998-4002`).
- The registered assumption behind reading steady states at all: "The network is taken to settle quickly compared
  with how fast a drug's exposure changes, so the states physiology passes through during dosing are approximately
  these steady states. It is weakest where the graph holds slow nodes, such as transcriptional and adaptive ones,
  whose timescales are not sourced" (item 40 (3), `PR:4019-4022`).

---

## 3. Mathematics (derived here)

Everything in this section is derived here, step by step, from the update equations of sections 1 and 2. Nothing in
it is read from a source, and it makes no physiological claim: where a step needs a fact about physiology, the fact
is stated as a condition and listed in section 4. The small example systems are mathematics, not models of any
pathway.

### 3.0 Setting

Let the underlying system be dx/dt = f(x, p), with x in R^n the nodes' quantities, p the perturbation (p = 0 at rest)
and f smooth. Rest x0 satisfies f(x0, 0) = 0. Write J = df/dx and B = df/dp at (x0, 0).

1. For a perturbation p = e q, the steady state solves f(x*, e q) = 0. If J is invertible, the implicit function
   theorem gives one smooth branch through rest, x*(e) - x0 = -e J^{-1} B q + O(e^2). With u = e q this is the
   first-order (linear-response) steady state, -J^{-1} B u.
2. Units. Let L = diag(l_i), l_i > 0, be any choice of unit per node (l_i = 1 / x0_i gives fractional deviations),
   and y = L (x - x0). In those units the linear response is y_lin = -L J^{-1} B u.
3. Assume J_ii < 0 at every node. Put D = diag(-J_ii) and G = I + D^{-1} J, so G_ii = 0 and G_ij = J_ij / |J_ii|.
   Then J = -D (I - G), so -J^{-1} = (I - G)^{-1} D^{-1}, and
       y_lin = (I - G_L)^{-1} u~_L,   G_L = L G L^{-1},   u~_L = L D^{-1} B u.
   This is the study sheet's concept 2 (`SS:348`, `h^* = (I - G)^{-1}\tilde u`) with the unit choice written out.
   The rates D are gone from G_L and survive only in u~: (D^{-1} B u)_i is the change node i would settle at if every
   other node were held at rest.

### 3.1 Question (1): when the built model's fixed point equals the linear response

The built fixed point for one seed column m is h*_m = (I - P W_m)^{-1} P u_m, with W_m = sum_r diag(g_r) S_r^(m) + E
(section 1.1). Take P as the identity for the moment (it averages the pooled classes at the pool nodes and zeroes
unseeded entry nodes).

**Sufficient condition.** If, for some unit choice L, W_m = G_L on every row and column of seed m's cone and u_m =
u~_L, then h*_m = y_lin: both are (I - M)^{-1} v for the same M and v, and nodes outside the cone are zero in both.
If one operator must serve every seed and every node can be a seed, the condition is also necessary: (I - W)^{-1}
e_j = (I - G_L)^{-1} e_j for every node j makes the two inverses equal, hence W = G_L. With fewer seeds, matching the
seeded columns is weaker, n equations per seed.

**What W = G_L asks of the built parameterisation** (each follows from the entry formula W_ij = g_r(ij) s_ij w_ij /
d_i^(m), section 1.1 and `LRE:1290-1294`, `LRE:1385-1392`):

1. **Support and sign.** G is zero off the graph's edges, and sign(G_ij) is the edge's sign. For `binds` every edge
   of a channel shares one learned sign (`LRE:1264`, "the learned gain carries the sign"; `LRE:1302-1307`).
2. **One magnitude per relation.** For every edge j -> i of relation r, |G_ij| l_i d_i / (l_j w_ij) must equal the
   same number g_r. One shared gain must explain every edge of its relation, in every row.
3. **The cap.** g_r < 0.9 and sum_j w_ij / d_i = 1 over the edges that carry give sum_j |W_ij| < 0.9 for every row,
   so G_L needs every absolute row sum below 0.9 in the model's units.
4. **One divisor per node.** Under `forward_cone`, d_i^(m) depends on the seed (`LRE:461-471`). If two seeds both
   reach node i and one of its in-neighbours j with different cone divisors at i, item 2 can hold for at most one of
   them, since g_r, s_ij and w_ij are shared. A single J has one coefficient per edge.
5. **The input.** u~_L must be zero off the seeded nodes, so the perturbation must act directly only on the nodes it
   seeds. At those nodes it must equal sign x magnitude x a per-channel input weight (`LRE:1310`).
6. **The readout.** The head reads b x w_pH x h* (section 1.1). It equals y_lin at a node only where b = w_pH = 1 or
   where a per-node factor in the head absorbs them.

**And for y_lin to be the physiological settle point to first order**, three more conditions hold of the physiology
(section 4 lists them as questions):

7. J is invertible, every eigenvalue of J has a negative real part, and the system is in the basin of the branch
   through rest.
8. The perturbation is small enough for the O(e^2) term to be negligible. A knockout, entered as -1 in fractional
   units (`SS:56`; row 9.110), is a 100 per cent change, so the first-order term is an extrapolation there.
9. J_ii < 0 at every node and no total is conserved. A node with J_ii = 0 (a pure integrator) has no row of G. A
   conserved total c (c^T f = 0 for all x) gives c^T J = 0, so J is singular and step 1 of 3.0 holds only on the
   reduced system. The model's I - W is always invertible under its contraction (section 1.4, item 8), so it cannot
   express either case.

**The dimension count, which is the precise form of the owner's statement for the built model.** Per channel, the
parameters that can move W are R relation gains (plus up to n - 1 free unit ratios l_i, a generous allowance since
the head and the input pin some of them). The matrices G that the graph's support allows form a space of dimension
|E|, the number of edges. Using the study sheet's round figures (`SS:9`, "about 50,000 nodes and 270,000 edges",
which does not name the graph build; used here only for orders of magnitude) and R = 28 (`SS:160`), the
reproducible G form a set of dimension at most about 50,000 + 28 inside a space of about 270,000. That set has
measure zero. So for a physiology in general position, **no parameter setting of the built model gives the
linear-response steady state exactly, even with every edge and sign right.** The fit finds the member of the family
the loss prefers, and what remains is an error of structure, not of parameters. The study sheet records the cause in
words: "Every edge of one type shares it, though real sensitivities differ edge by edge" (`SS:192`), and "one
elasticity per relation cannot raise one metabolite and lower another through the same relation pair" (`SS:160`).
Conditions 3 to 6 shrink the set further.

### 3.2 Question (2): what the built parameterisation can represent

Per channel the family is {sum_r g_r S_r^(m) : g_r in (0, 0.9), or (-0.9, 0.9) for `binds`}, plus the entry edges.
Throughout, x = (I - W)^{-1} v with v nonzero only at seed nodes, and ||W||_inf = max_i sum_j |W_ij| <= 0.9 (item 3
of 3.1).

**(a) An arbitrary stable Jacobian: no.** The stable G on the graph's support form an open set of dimension |E|. The
family has dimension R per channel. The count in 3.1 already settles it.

**(b) No downstream node exceeds the seed.** Let M = max_i |x_i|. For a non-seed node, |x_i| = |sum_j W_ij x_j| <=
0.9 M (the pool mean keeps this, being an average). If the maximum were at a non-seed node, M <= 0.9 M, so M = 0.
For a compound, the targets of its entry edges count as seeds here, since entry edges carry no divisor (`LRE:1727-1728`).
Hence the largest |x| is at a seed, as row 9.110
records ("Under the max-norm bound the largest |h| sits at a seed", `OD:230`), and **every non-seed node has |x_i| <= 0.9 x the
largest seed response.** In a cone with no cycles the bound tightens. By induction in topological order, |x_i| <=
0.9 x max over i's in-neighbours, and an in-neighbour of i lies at least d(i) - 1 steps from the seed, so |x_i| <=
0.9^d(i) |v_seed|, d(i) being the length of the shortest path from the seed. **No path gain above 1, and none above
0.9, can be represented** in the model's common unit. The head cannot restore one: it multiplies each node by a
sigmoid gate below 1 and mixes channels by one matrix shared by all nodes (`LRE:1962`, `LRE:1975`).

**(c) The seed itself is bounded both ways.** For a single seed s, |x_s| <= |v_s| + 0.9 |x_s|, so |x_s| <= 10 |v_s|.
Also |v_s| <= |x_s| + 0.9 |x_s|, so |x_s| >= |v_s| / 1.9. Feedback through the network can raise the seed at most
tenfold and lower it to no less than about 0.53 of its input.

**(d) A stable linear system has none of these bounds.** Four two-node systems, each with dx/dt = J x + (u, 0):

| system | J | stable for | steady state | built model's limit |
| --- | --- | --- | --- | --- |
| amplification | [[-1, 0], [k, -1]] | every k (eigenvalues -1, -1) | x2 / x1 = k | \|x2 / x1\| <= 0.9 |
| strong negative feedback | [[-1, -a], [b, -1]], a, b > 0 | every a, b (eigenvalues -1 +- i sqrt(ab)) | x1 = u / (1 + ab) | ab <= 0.81, so x1 >= u / 1.81 |
| integral feedback | x1' = -x1 - z + u, z' = x1 | always (eigenvalues of [[-1, -1], [1, 0]] have real part -1/2) | x1 = 0 for every u | x1 >= u / 1.9; J_zz = 0, so z has no row of G |
| positive feedback | [[-1, a], [b, -1]], a, b > 0 | ab < 1 | x1 = u / (1 - ab) | ab <= 0.81, so x1 <= u / 0.19 |

Above ab = 1 the positive loop is unstable as a linear system. With saturation it can have two stable states, which
the contraction excludes "by design" (row 9.81, review point (iii)). The study sheet's case 4 quotes "integral control
in some form is necessary for a robust implementation of perfect adaptation" (`SS:370`). Whether the physiology the
graph holds contains loops of these kinds, and of what strength, is in section 4.

**(e) The spectral margin.** rho(W) <= ||W||_inf < 0.9, so every eigenvalue of W lies within 0.9 of zero. A stable G
needs much less. With equal rates the condition is Re lambda(G) < 1. With rates D it is that D (G - I) has every
eigenvalue in the left half-plane. Two cases:

- **Every coupling activating** (G >= 0). Then D (G - I) has non-negative off-diagonal entries (it is a Metzler
  matrix). Such a matrix has all eigenvalues in the left half-plane if and only if some v > 0 has D (G - I) v < 0.
  Since D is a positive diagonal, that holds if and only if (G - I) v < 0, which holds if and only if rho(G) < 1.
  So for activating networks, stability is rho(G) < 1 whatever the rates. For an irreducible non-negative G,
  rho(G) equals the minimum over unit choices L of ||L G L^{-1}||_inf (Perron-Frobenius theory, used here as
  mathematics; with v the Perron vector, L = diag(1 / v_i) gives every row of L G L^{-1} the sum rho(G)). So the model's 0.9 row-sum bound is the stability bound tightened by the 0.9 margin, but in **fixed**
  units: the shares fix L up to what the input weight and the head absorb.
- **With inhibitory couplings**, stability allows |lambda(G)| far above 1 (the negative loop of (d) has |lambda| =
  sqrt(ab), any size), so the gap to the model's 0.9 has no bound.

**(f) One operator per seed.** Item 4 of 3.1: under `forward_cone` each seed sees its own operator, and a
perturbation's response is the sum of its seeds' columns (`LRE:466-467`). That sum equals (I - G)^{-1} sum_m v_m only
if every W_m equals G on its cone. The repository records the divisor as a choice, not physiology: "Whether resting
inputs should dilute it is the 9.16 modelling choice, not an established fact" (`SS:188`), and "the divisor is a
numerical requirement for the contraction, not physiology" (item 34a, `PR:2640`).

**(g) Classes couple only through the pool mean.** "One lane's response reaches another only through the shared
extracellular pool and the expansion W" (`SS:244`), and the pool takes an equal-weight mean (`LRE:1881-1887`). A J in
which classes couple at the pool with unequal strengths, or couple directly, is outside the family.

**Answer to (2), as built.** The parameterisation cannot represent an arbitrary stable Jacobian. In its common unit it
cannot represent:

- any path gain above 0.9;
- any downstream node larger than the seed;
- a seed held below about 0.53 of its input (and so no perfect adaptation);
- a two-node loop gain above 0.81 of either sign;
- any second stable state.

Even within those bounds it reaches only an R-dimensional family per channel.

### 3.3 Question (3): which constraints the registered amendments keep or lift

"Kept" means nothing I read in 37f, 37g, 40, 42, 9.81, 9.153 or 9.157 changes it. A grep that finds no change is not
proof that none is registered elsewhere.

| constraint (3.1, 3.2) | as built | as decided | effect on what can be represented (derived) |
| --- | --- | --- | --- |
| one gain per relation per channel | yes | kept | the dimension count of 3.1 stands for the part of the map that is linear at rest. Exception: if the saturation's slope at rest depends on the node's headroom (the pilot's stand-in S has S'(0) = nH / (1 + H), from differentiating S(x) = (1 + H) / (1 + H e^{-nx}) - 1 at 0), a sourced H_i adds a per-node factor on each row, tied to the ceiling rather than free. The form is not registered (2.1, point 2). Row 9.81's "Level 1", one elasticity e per edge from K and S0, would add per-edge factors; it is the session's reasoning of 6 November 2026 and "Nothing here is ruled" (`OD:201`) |
| \|g_r\| < 0.9 | yes | removed (37f (5)) | depends on the new parameterisation, which is not stated (2.1, point 3). If g stays a sigmoid or tanh without the 0.9, \|g\| < 1, and while any divisor keeps the row sums of \|S\| at most 1 every row of \|W\| stays below 1. Then (b) still holds with 1 for 0.9: no downstream node can exceed the seed and no path gain can exceed 1. Amplification needs \|g_r\| > 1 or no divisor |
| row sums <= 1 (`forward_cone` divisor) | yes | the rule leaves with the saturation commit (9.157 (b)); the replacement is not stated (2.1, point 4) | with no divisor, a row's sum is g_r times its weighted in-degree, so path gains above 1 and loops of any strength become representable, and stability rests on the saturation. With `total_in_degree` the row sums stay at most \|g\| (the 3.2 bounds with \|g\| for 0.9). With `spectral`, one global constant divides every row |
| one operator per seed | yes, under `forward_cone` | lifted with `forward_cone`, unless a cone variant replaces it. Per-seed columns are "exact only because everything inside the loop is linear in the input" (`SS:76`), so they cannot survive saturation in any case | 3.1 item 4 goes |
| contraction, one fixed point | yes | lifted: "from the saturation commit on the solver does not assume uniqueness" (item 42 (1)) | strong loops and several steady states become possible (subject to the two rows above) |
| fixed signs; one learned sign per channel for `binds` | yes | kept | 3.1 item 1 stands |
| classes coupled only through an equal-weight pool mean | yes | kept | 3.2 (g) stands |
| input: sign x magnitude x a learned per-channel weight | yes | magnitude becomes occupancy (items 29, 37h), raised in levels k/N (item 40 (1)) | changes u, not W. 3.1 item 5 asks u_i = (D^{-1} B u)_i, the change node i would settle at with every other node held at rest (3.0, step 3). Under row 9.110's fractional reading, "the seed given as a fraction of activity" would play that role if the input weight were fixed at 1, which is not ruled. Whether a target's occupancy equals that fraction is a physiology question (section 4) |
| a knockout enters as an input | yes | the floor at -1 is added (37f (2)) | derived: a seed with in-edges in its cone is moved by feedback (3.2 (c)). The floor holds it at -1 only against pushes downward, not upward. Holding activity at zero whatever the network does would be a clamp h_seed = -1. I found no registered text on this |
| b and the pH weight after the loop | yes | inside the loop (37f (6)), place not stated | 3.1 item 6 changes. If b multiplied the state each round it would become a per-node row factor of at most 1 (attenuation only) |
| linear in the input | yes | soft saturation, floor -1, ceiling H (37f (1)-(4)) | outside first order. The decided model's linearisation at rest is (slope at rest) x W, so the first-order question is the rows above |
| stability test | contraction (by construction) | Re lambda(J_Phi) < 1 at equal rates (item 40 (4), added 7 December 2026) | 3.4 |
| several steady states | excluded | admitted; the branch from rest is read and others are left out (item 40 (5)); the search is deferred (9.138) | 3.5 |

**Answer to (3).** The decided design lifts the 0.9 cap, the seed-dependent divisor and the uniqueness assumption,
and it adds a floor, a ceiling and saturation inside the loop. It keeps:

- one gain per relation per channel;
- the fixed signs;
- the equal-weight pool;
- equal response rates in the stability test;
- the rule that the branch reached from rest is the one read.

Whether amplification and strong feedback become representable turns on two choices the registered text does not
make: how the relation gains are parameterised once the clamp goes, and what scales the adjacency once
`forward_cone` leaves. While both stay bounded by 1 (|g| < 1 and row sums of |S| at most 1), the bounds of 3.2 (b)
to (d) hold with 1 in place of 0.9.

### 3.4 Stability and settling under the decided design

**(a) The stepped test is stricter than the registered one.** The prototype accepts a state when the stepped
relaxation contracts there: rho(I + s (J_Phi - I)) < 1 (2.5). Take an eigenvalue lambda of J_Phi:

1. It becomes mu = 1 + s (lambda - 1) = s (lambda - (1 - 1/s)).
2. So |mu| < 1 if and only if |lambda - (1 - 1/s)| < 1/s: lambda lies in the disc of radius 1/s centred at 1 - 1/s.
3. That disc touches the line Re lambda = 1 only at lambda = 1 and otherwise lies inside the half-plane Re lambda < 1,
   which is item 40 (4)'s registered condition.
4. Hence for every step s > 0 the stepped test accepts only part of what the registered test accepts. The disc fills
   the half-plane only as s -> 0. At s = 1 (undamped) it is the unit disc, |lambda| < 1.

Example: the negative two-cycle W = [[0, -a], [b, 0]].

- Its eigenvalues are +- i sqrt(ab), with real part 0 < 1, so it is registered-stable for every loop gain.
- The stepped test needs |1 + s (+- i sqrt(ab) - 1)|^2 = (1 - s)^2 + s^2 ab < 1, which reduces to ab < (2 - s) / s.
- So it refuses ab >= 3 at s = 0.5 and ab >= 1 at s = 1.

This is the kind of refusal the pilot recorded at step 0.5 ("refuses this loop's rest state ... although the ODE's
rest is stable", on a planted three-node loop).

**(b) Unequal rates move stability and not location.** The registered test is stability of dh/dt = Phi(h) - h, that
is, rates all equal. The location does not depend on the rates: D(h) (Phi(h) - h) = 0 has the same solutions for any
invertible D(h). That is the study sheet's "D cancels at steady state" (`SS:345`), and it still holds with saturation.
Stability does depend on the rates. Take a three-node negative ring with couplings alpha, beta and -gamma, and loop
gain k = alpha beta gamma > 0. For D (G - I):

1. The characteristic polynomial is (s + d1)(s + d2)(s + d3) + k d1 d2 d3 (expanding the 3 x 3 determinant along its
   first row).
2. That equals s^3 + (sum d) s^2 + (sum_{i<j} d_i d_j) s + d1 d2 d3 (1 + k).
3. The Routh-Hurwitz condition for a cubic with positive coefficients, a2 a1 > a0, becomes
   k < (sum d_i)(sum 1/d_i) - 1.
4. With equal rates the bound is 3 x 3 - 1 = 8. By the Cauchy-Schwarz inequality (sum d)(sum 1/d) >= 9, with
   equality only at equal rates, so unequal rates always raise the bound. Rates (1, 1, 10) give 12 x 2.1 - 1 = 24.2.

So a ring with 8 < k < 24.2 settles under those rates, while the registered test classes it as oscillating. Item 40
(4) would then read it "at the centre of the oscillation", a cycle the system with those rates does not have. Item 40
(4) discloses the dependence ("its dependence on unequal rates is disclosed", `PR:4029-4030`). As built the loop gain
is at most 0.9^3 = 0.729, so the question cannot arise. Which state a fold's jump lands on is set by the flow, and
the flow depends on the rates, so the landing state can depend on them as well. That is derived in principle; I have
built no example.

**(c) Item 42's settle guarantee needs the contraction.** With a contraction of factor q, ||h - h*|| <= ||F(h) - h||
/ (1 - q), which is item 42 (3)'s (rtol M + atol) / (1 - q). Without it, at a stable state with Jacobian J, write h =
h* + e. Then F(h) - h = J e - e + O(e^2), so e = -(I - J)^{-1} (F(h) - h) to first order. The distance left by a given
residual scales with ||(I - J)^{-1}||, which has no bound as an eigenvalue of J approaches 1, as it does at a fold. So
the per-node residual test of item 42 (3) no longer bounds the distance to the steady state uniformly near the end of
a branch. No guarantee for the saturating build is registered in what I read.

### 3.5 Beyond first order: what the decided settle point is

At level k the decided settle point solves h = Phi_k(h) (template in 2.1), on the branch continued from rest, judged
stable at equal rates.

1. **Rates.** Its location does not depend on the response rates (3.4 (b)). Its stability, its fold jumps, its
   oscillation flags and the centre read on an oscillating level do depend on them. The pilot measured the centre's
   dependence on the step size: 0.876 to 0.097 from step 0.1 to 0.01 (`exposure_ramp_pilot_2026-11-27.md:146-147`).
2. **Form.** The true steady state x* solves f(x*) = 0. It equals the model's (in units L) for every input only if
   f(x) = 0 is equivalent to Phi(L (x - x0)) = L (x - x0). That requires each node's settled value to depend on the
   others through one sum of shared-gain-weighted shares, passed through a one-argument saturation (or one per edge,
   2.1 point 1). A steady-state relation in which two node states multiply lies outside that form unless the graph
   gives the product its own node. Row 9.81's review names cases 2, 4, 6, 9 and 10 as of that shape ("a product of two
   states has no 1-Lipschitz bound", `OD:201`). For one such case the owner chose the first-order form: on row 9.97,
   the G beta gamma conjunction is "plain positive edges weighted by resting Gs activity, the linearisation of the
   conjunction at rest, the weight to be sourced" (`OD:217`). That edge is exact to first order around rest and,
   by this item, cannot follow the product away from rest.
3. **History.** Of several stable states the model reads the one reached from rest as the exposure rises.
   "Left out is a state only another history reaches, such as an earlier dose or a stressor" (`PR:4050-4051`).
4. **Time.** The prediction is "each symptom's highest logit over the levels" (`PR:4015`). That is a functional of
   the whole branch, not one settle point. Item 40 (3) registers that the states read are approximately those
   physiology passes through only if "The network is taken to settle quickly compared with how fast a drug's exposure
   changes" (`PR:4019-4020`).
5. **Dosing.** The study sheet reads chronic exposure at the "full fixed point of the mean dose" (`SS:356`). For the
   built linear model the time-average of the response to a periodic input equals the response to the average input
   exactly, by linearity. For a saturating Phi it does not. In the quasi-static limit x(t) = x*(u(t)), expanding
   about the mean input u-bar gives <x> = x*(u-bar) + (1/2) x*''(u-bar) <(u - u-bar)^2> + ..., which differs at second
   order in the swing whenever the response curves. The mean-dose reading becomes an approximation in the decided
   design where it was exact in the built one.

---

## 4. Needs a Fable pass

Each of these is a question about physiology or the literature. Sections 3.1 to 3.5 only show where the answer
matters. None is answered here.

1. **Amplification.** Do steady-state path gains in fractional units exceed 1 (or 0.9) anywhere in the pathways the
   graph holds, and where? If they do, the built model cannot represent them (3.2 (b)). The decided model can only
   under the two open choices of 3.3.
2. **Strong negative feedback and adaptation.** Do loops in the modelled systems have steady-state loop gains above
   what the built model allows (0.81 for a two-node loop, 3.2 (d)), and is integral (perfect) adaptation present? The
   study sheet's case 4 already quotes Yi et al. 2000 for the principle (`SS:370`). Whether and where it applies to
   the graph's nodes has not been checked.
3. **Positive feedback and multistability.** Which of the modelled systems are bistable within the exposures the
   labels cover? The study sheet's case 8 says "Needed if the labels depend on it" (`SS:374`). Row 9.81's
   positive-feedback cycle count on v5 is the graph half of this. The physiology half is a Fable question.
4. **Edge-to-edge spread within a relation.** How far do the local response coefficients (elasticities, or
   elasticity x share) of edges of one relation type differ? The study sheet says "real sensitivities differ edge by
   edge" (`SS:192`) without a source. This is the size of the structural error of 3.1.
5. **The metabolic control reading.** The study sheet states that "Metabolic control analysis says this is the
   physical reading: a steady-state gain is an elasticity times a flux share" (`SS:345`). Its source, and whether it
   carries over to signalling and electrical nodes as well as metabolic ones, needs checking.
6. **Relative response rates.** Which node kinds are slow compared with exposure change (item 40 (3) names
   "transcriptional and adaptive ones, whose timescales are not sourced")? How unequal are the rates in loops where
   3.4 (b) shows the equal-rate stability test can misclassify?
7. **Conserved totals and pure integrators** in the modelled subsystems, which make J singular (3.1, item 9).
8. **The input's meaning.** Is a target's occupancy at the therapeutic concentration the fractional change its node
   would settle at with the network held at rest (3.3, input row)? Is a gene deletion better entered as a clamp at
   zero activity than as an input (3.3, knockout row)?
9. **The saturation's form and place.** This means Michaelis-Menten or Hill, the slope at rest, and node against
   edge, with K and S0 per edge. Row 9.81 (3) already records that "Compiling the list is research and goes to a
   Fable pass" (`OD:201`).

## 5. Gaps and discrepancies found in the repository (recorded, not resolved)

1. **The prototype's stability test is not the registered one.**
   `mechanistic_pathway_learning/models/exposure_ramp.py:283-292` accepts a state when the stepped relaxation I +
   step (J - I) contracts ("stable in item 40 (4)'s sense"). Item 40 (4) since 7 December 2026 says the built test
   "reads the continuous-time condition" (`PR:4040-4044`). The two differ for every step size (3.4 (a)). The prototype
   is not called by the encoder or the trainer. 9.157 (d) names it as the build's starting point.
2. **The decided floor and headroom assume fractional units that the learned input weight does not fix** (2.2). Row
   9.110, which holds the fractional reading, is waiting on the owner.
3. **Item 37g's reach over the relation gains is not stated** (2.1, point 3). Read literally, a parameter with no
   bound of any kind "stays fixed".
4. **What scales the adjacency after `forward_cone` leaves is not stated** (2.1, point 4). The code has no
   unnormalised option, and the trainer default stays `forward_cone` until changed.
5. **Saturation on the node or on the edge, its form and its slope at rest are not registered** (2.1, points 1 and 2).
   Per 3.3, the slope at rest decides whether the headroom also changes the first-order response.
6. **Item 42 (3)'s settle guarantee rests on q = 0.9.** No guarantee is registered for the build that removes the
   clamp (3.4 (c)).
7. **The exposure-ramp pilot ran under damping 0.5** (27 November 2026, commit `f5bf64f`, planted networks). Its
   step-size results are history for the undamped rule of 7 December 2026. Its finding that the oscillation centre
   depends on the step still applies to any stepped relaxation.
8. **Code comments checked against the registration and found current:**
   - `LRE:30-31` ("gains are bounded by contraction < 1, so the transition is a contraction in the max norm");
   - `RF:38-43` ("Nothing here checks it, because on the encoder this is built for the map is a contraction ... both
     kept in this build by 9.157 (b)");
   - `LRE:249-250` (the q = 0.9 guarantee "while the gain clamp stands").

   All three describe the build on main and name the clamp's removal as later. None of the comments I checked was
   stale. I did not sweep the code for others.
