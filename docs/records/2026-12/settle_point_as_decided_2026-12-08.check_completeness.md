# Completeness pass: departures of the as-decided settle point missing from the derived list

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The completeness check of the departures, open choices and held-out items of the as-decided settle
> point, one of six passes of the session's analysis (8 December 2026); the filing note of
> `settle_point_as_decided_2026-12-08.md` (the synthesis) says what the six are, what the owner said, and where each
> scratch name is filed. Its scope section lists the claims of `settle_point_as_built_2026-12-08.md` it treats as
> withdrawn by `settle_point_as_built_2026-12-08.check_evidence.md`.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 24).
>
> **Checked in turn.** No pass checked this check; the synthesis re-read and recomputed what it kept from it.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, `settle_point_decided_1208/`, "this
> folder") name its working copy, which is not kept; the filing note of `settle_point_as_decided_2026-12-08.md` gives
> the filed name of each, and its scripts and outputs are under `settle_point_as_decided_2026-12-08/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at `666599cc` (on
> `main`). Several of its scripts name the session's worktree or scratch folder by absolute path; to run one again,
> point those paths at a checkout of the commit read and at the work folder.

Opus 5.5, 8 December 2026. Read-only: worktree `record-answers-1208`, HEAD `666599cc`, clean. Not research: no
literature or web page was read, and nothing physiological is asserted from memory. Each statement is a repository
reading (path:line with a quotation), mathematics derived here (marked, with test values checked in
`completeness_checks.py`, output in `completeness_checks_output.txt`, cited as K1 to K9), or an item marked
"needs a Fable pass". Progress log: `completeness.progress.md`.

Abbreviations: PR = `docs/preregistration.md`, OD = `docs/open_decisions.md`, SS = `docs/study_sheet.md`,
NI = `docs/nonlinearity_inventory.md`, EQ = `docs/exploration_queue.md`, LRE =
`mechanistic_pathway_learning/models/linear_response_encoder.py`, DEN = `mechanistic_pathway_learning/graph/drug_entry_nodes.py`,
BCP = `experiments/build_combined_perturbations.py`, CP = `mechanistic_pathway_learning/evidence/combined_perturbations.py`.

**Excluded on the owner's instruction**: one gain per relation, and every parameter-count or dimension-count argument.
Where a missing item touches gains, the argument is made with the gains set aside.
**Analysed**: the as-decided design only (items 37f, 37g, 37h, 37k, 40, 42; rows 9.81, 9.112, 9.118, 9.138, 9.153,
9.157, 9.158; NI; the study sheet's as-decided passages and figures 04b, 05b, 13b, 15). **"Perfect"** means every
node and edge right and every free parameter at its best physiological value within the decided form.
**Not repeated** (withdrawn by `settle_point_1208/refute_evidence.md`): unit-dependent amplification, the head
"cannot restore", the scalar averaging examples, the integrator's "non-isolated roots" (still printed in
`settle_point_1208/inventory.md` section (f); not used here), the (b3) sign evidence.

## 1. Result in brief

Nine departures are missing from the derived list (D1 to D26, the 19 open choices and the held-out items). Each
survives a perfect graph and perfect parameters in the decided form:

| Key | Missing departure | Where registered | Kind |
| --- | --- | --- | --- |
| N1 | Class lanes share one adjacency; expression reaches the loop only as a positive per-node factor, so the route balance at a node, and the sign of its net response, cannot differ between classes | LRE:349-353, SS:244, figure 13b | structural |
| N2 | Plasma binding at steady state: the `sequesters` edge moves the free level when a carrier changes, while under constant dosing with elimination of the free form the steady free level does not depend on binding at all | PR:3298-3301, DEN:13-14, figure 04b (1), (3) | structural; which model applies needs Fable |
| N3 | One universal clearance node: a node's state is one number, so the per-substrate edges into it collapse, and an enzyme's capacity shared between substrates is not represented | PR:3355-3358, PR:3390-3392, EQ:1490-1501, figure 04b (4) | structural (and the node's outgoing route is not registered) |
| N4 | Combined perturbations (on by default): occupancies computed alone and summed at a shared target, and no registered rule for the ramp of a combination whose gene part is lifelong | OD:227 (9.107 (a)), BCP:99-100, CP:3-5, PR:4004-4009 | structural (summing); open (ramp) |
| N5 | Quantities fixed at rest that the settled state moves: occupancy against the endogenous ligand, a modulator's need for its agonist, state-dependent block, ion state against compartment pH, the available share of a voltage-gated population | SS:367-368, SS:371, PR:3278, PR:3308, PR:3096 | structural |
| N6 | The membrane potential's registered gaps beyond the shunt: electrogenic carriers clamped near zero, the pump's own current, the cross-ion chloride shift, volume, GABA_A bicarbonate, one generic neuron's constants for every class | OD:232, OD:233 | structural (registered limits) |
| N7 | Excitability: the registered claim is the subthreshold steady state, so whatever physiology reads through firing is read from a settled potential | PR:1341-1343, PR:1553-1556, PR:4168 | structural (registered scope) |
| N8 | Space: every node is well mixed; regions beyond 37n's groups and the connectivity between regions are not represented | figure 13b, OD:257 (9.136, open) | structural; regions open |
| N9 | Structure is fixed across perturbations: graph, class composition and expression weights are the same for every perturbation, so a developmental residue or a change in cell numbers is not a steady state the model can reach | SS:355, LRE:1881-1887 | structural |

Most of these the earlier inventory (`settle_point_1208/inventory.md`, sections (g2), (j), (k), (l), c5, e4) had
named. The derived list dropped them. N1's sign case, N2, N3's collapse into one state, N4 and N5's quantified
cases are derived here for the first time.

**Duplicates in the list** (section 4): eleven of the open-choice entries restate a D item, and three D items
partly restate others. Verdicts are given only for those.

## 2. The missing departures

### N1. Class lanes share one adjacency; expression enters only as a positive per-node factor

**Registered.**
- LRE:349-353: "Under the limiting-step rule the weights leave the loop, so inside the loop the classes differ only in
  their learned per-channel gains and the class's expression enters afterwards as a per-node ceiling on throughput. The
  rule therefore conditions the magnitude of a class's response on its expression and no longer conditions the route."
- LRE:340-342: "no per-node scalar can hold a different minimum for each, so b is the bottleneck of the best route and
  scales everything the node holds."
- SS:244: "inside it the 27 lanes differ only in their learned gains"; figure 13b: one lane per class, 32 as decided,
  "receptors shared"; 37f (6) moves b inside the loop (PR:3139-3140), at a place not stated.
- Figure 05b: "Signed normalised adjacency S. Edge signs and weights as in the built encoder", one S for all lanes.

**What it cannot represent.** Under the product rule that the limiting-step rule replaced, "class k answers a
perturbation over its own weighted copy of the graph and the classes differ in which routes carry the response"
(LRE:349-351). As decided, every lane uses the same S. Expression reaches the loop only as b, which is positive and per
node, and as the presence mask, which is 0 or 1 per node.

**Derivation (derived here; gains set aside as the owner asks).** Take a node T whose inputs X (+) and Y (-) are fed by
one upstream node U. In class c with expression weights e_X^c and e_Y^c, the product rule gives the linear response
T^c = e_X^c - e_Y^c to U = +1. As decided, T^c = b^c(T) (w_X - w_Y), with shared w and b^c(T) > 0. So sign(T^A) =
sign(T^B) for every choice of w and of b. Where the physiology has the two classes' route balances on opposite sides,
no setting reproduces both. Placing b inside the loop does not change this, because b is still one positive number
per node (LRE:340-342). A per-route b would compound along the path, which is the failure the rule was introduced to
remove (LRE:343-348).

**Numeric check K1** (test values e_X, e_Y = 0.8, 0.2 in class A and 0.2, 0.8 in class B): the product rule gives
+0.60 and -0.60. Shared weights (1, 1), (0.8, 0.2), (0.2, 0.8) and (0.5, 0.5), times b = 0.8, give the same value in
both classes: 0, +0.48, -0.48 and 0.

**Kind.** Structural in what is registered (`class_weight_rule` `limiting_step`). Sign, size and rank across classes.
**Absorbed by fitting on held-out?** No. The class-specific route balance belongs to the graph, and with gains set
aside nothing class-specific is learned per route.
**Overlap.** D9 (b's max-min sizes) and D22 (heterogeneity within a population) are related but neither states the
lost route conditioning or its sign consequence.
**Needs a Fable pass.** Whether the graph's cell classes differ in the relative expression of opposing inputs to shared
nodes enough to reverse a net response.

### N2. Plasma binding at steady state: the sequestration edge against the mass balance

**Registered.**
- 37j: "a sequestration edge weighs the bound fraction times the carrier's share ... with fu an attribute of the drug
  node" (PR:3298-3301). fu "stays a constant in the confirmatory model" (R4 option (c), PR:3353).
- DEN:13-14: "one sequestration edge, relation sequesters, sign -1, from the carrier's node to the drug node". DEN:84-86:
  "more of the source, less of the drug ... silent in a perturbation that leaves the carrier or the enzyme at rest".
- Figure 04b (1): the input is "C: the unbound concentration at the target's own site". Figure 04b (3): "Edge weight
  (1 - fu) x the carrier's share; fu a constant".
- Combined perturbations "a drug given with its plasma carrier lower" are a study label kind (CP:3-5; `carrier_level`,
  BCP:59), and 9.107 (a) puts the combined type into the confirmatory loss by default (OD:227).

**What it cannot represent.** Which concentration is held fixed when a carrier changes. The edge moves the compound's
free level by (1 - fu) x share x the carrier's change. That is the first-order answer only when the total level is
held fixed.

**Derivation (derived here, in a stated model whose applicability needs Fable).** Take constant dosing at rate R,
binding in fast equilibrium (C_u = fu C_tot, fu = 1/(1 + K P)), and elimination of the free form at clearance CL_u.
Then dA/dt = R - CL_u C_u, so at steady state C_u = R / CL_u, whatever P. The steady free level does not depend on
the carrier, and only the total moves. If instead elimination acts on the total (CL C_tot), then C_tot = R/CL and
C_u = fu R/CL, which moves with fu exactly as (1 + KP)/(1 + KP(1 + y_P)) - 1. The decided edge is neither form: it is
the linearisation of the second.

**Numeric check K2** (test fu = 0.1 at rest, share 1). Carrier -50%:
- decided edge +0.450;
- total held fixed, or elimination of the total: +0.818;
- constant dosing with free-form elimination: 0.

Carrier +50%: -0.450, -0.310 and 0. The ODE, integrated, holds a steady free level of 0.5000 at carrier x0.5, x1 and
x1.5, while the total goes 2.75, 5.00 and 7.25.

**Kind.** Structural in what is registered (one fixed-weight edge with a fixed sign). Sign (0 against nonzero) and
size. **Absorbed by fitting on held-out?** No: which elimination form holds is per compound.
**Overlap.** D23 says the compound level against clearance is a ratio. It does not cover binding.
choice:medication_node_clamp_or_state says "there is no double count of binding or clearance at rest". It does not
cover a carrier change.
**Needs a Fable pass.** For each study medication, whether its elimination acts on the free form or the total (its
extraction class), and what quantity "the unbound concentration at the target's own site" is held as when a carrier
changes.

### N3. One universal clearance node, and enzyme capacity shared between substrates

**Registered.**
- 37k: "through one universal clearance node ... a separate edge from clearing enzyme to the clearance node for each
  substrate that the enzyme clears" (PR:3355-3358). Its own form "stays registered and not built (`[P 15]`); once it
  is built the `clears` edges are removed, as long as they are no longer needed" (PR:3390-3392).
- Figure 04b (4): edges E -> CL "for D" and "for X". No edge leaves CL in the figure.
- EQ:1490-1492: "It has the shape: one universal clearance node with an edge from each clearing enzyme per substrate
  ... What it lacks is any meaning for an enzyme's capacity being shared, so adding a second substrate changes nothing
  for the first." EQ:1499-1501: "unlike every other edge this one couples two perturbations rather than describing one".
  EQ item 25: "Not started" (EQ:1507).

**Derivation (derived here).** A node's state in the decided round is one number per lane:
h_CL = N(sum over incoming edges). Edges "for D" and "for X" from the same enzyme sum, so
h_CL = N(sum_E (sum_s w_{E,s}) y_E). The substrate index is summed away. Whatever edge leaves CL, if any, carries the
same change to every compound it reaches. Each compound's own clearance cannot be represented: under constant dosing a
compound's steady level is set by its own clearance, rate/CL_s. That keeps each substrate distinct only if there is one
clearance state per substrate, and the registered text names one node. Shared capacity is a ratio of states at the
enzyme (competitive substrates: v_A proportional to a/(1 + a + b)), which no edge of the decided form carries
(EQ:1492).

**Numeric check K3** (test shares). E1 clears A (share 0.8) and X (0.3); E2 clears B (0.9). A complete loss of E1
moves the CL node by -1.10, the same number for A, B and X. At constant dosing the exact level changes are A +4.000,
B 0, X +0.429. Shared capacity: a second substrate at b = 2, with A's share through that enzyme 0.7, cuts A's
clearance to x0.533 and raises A's level +0.875; the registered form gives 0.

**Kind.** Structural: one node is registered. The node's outgoing route is not registered, which is an open point
(section 5). Sign (0 against nonzero for B) and size. **Absorbed by fitting on held-out?** No: substrate identity is
per compound.
**Overlap.** D23 (the compound level against clearance is a ratio) concerns the `clears` edges of v5, which 37k removes
once the node is built. It does not cover the node. D1 covers products in general but not the loss of the substrate
index in one state.
**Needs a Fable pass.** Which study medications share clearing enzymes with each other and with endogenous substrates
at therapeutic concentrations (EQ item 25's sourcing).

### N4. Combined perturbations: summed occupancies, and no ramp rule for a lifelong part

**Registered.**
- 9.107 (a): the combined perturbation type "is a perturbation of the study and not a comparative check only, and it
  enters the confirmatory loss by default" (OD:227); PR:1793-1802.
- The type covers "a drug given with the enzyme that clears it less active, a drug given with its plasma carrier lower,
  and two drugs given together" (CP:3-5).
- Built: "Two parts can name one node (two drugs on one transporter): the node then carries the sum of their signed
  magnitudes" (BCP:99-100). A lowered enzyme or carrier is seeded at `LOWERED_GENE_SIGN = -1.0`, "the same sign a
  loss of function carries" (CP:38).
- As decided, each compound's seed is its own occupancy split (37h; figure 04b (2), "theta = C/(C + K) per target").
- Item 40 (1) has two rules and no third: a compound "is raised from 0 to its full exposure"; a gene or allele "is
  lifelong and has no ramp: it is read at its full level alone" (PR:4004-4009).

**(a) Two compounds at one site (derived here; single-site competitive model).** Occupancies computed alone and summed
give theta_P + theta_Q = a/(1 + a) + b/(1 + b). The joint occupancy is (a + b)/(1 + a + b), which is always smaller
and never above 1. NI's case 1 registers it as a limit: "competition is saturable and so cannot be a relation inside a
linear propagation" (NI:23). An agonist with an antagonist at one site gives activation a/(1 + a + b) where the summed
inputs give a/(1 + a) - b/(1 + b).
**K4.**
- a = 9, b = 4: summed 1.700 against joint 0.929;
- a = b = 1: 1.000 against 0.667;
- agonist a = 4 with antagonist b = 4: exact activation 0.444 from 0, against a summed input of 0.000.

**(b) The ramp of a combination (derived here; open in the registration).** Item 40 does not say whether a
combination's gene part is ramped with the compound or held at full level from rest, which is its history. In a
mixed-sign system the two histories reach different stable states at the same full input.
**K5** (a mutual-inhibition pair with test values; allele input 0.6 on node 1, compound input 0.8 on node 2):
- allele held at full level, then compound ramped: final (1.000, -1.000);
- both ramped together: final (-1.000, 1.000).

**(c) The gene part's size.** A "less active" enzyme or "lower" carrier is seeded at -1 (CP:38), a complete loss.
Whether metaboliser status can stand for a genotype is 9.107 (c), queued for Fable (OD:227).

**Kind.** (a) structural; (b) depends on an open choice (item 40 silent); (c) open (9.107 (c)). Size, and which state
is read. **Absorbed by fitting on held-out?** No: the pair and its affinities belong to the perturbation.
**Overlap.** D15 and D16 (histories) do not cover combinations. D1 covers products in general.
**Needs a Fable pass.** Which labelled combinations share a target or a clearing enzyme, with affinities.

### N5. Quantities fixed at rest that the settled state moves

Several registered inputs and constants are computed once, at rest, before the loop. In the physiology they are set
together with the state the loop settles to. Each instance below is a product or ratio of the kind D1 treats in
general, but these sit in the input or in a constant, where D1's node-function argument does not reach.

**Registered.**
- SS:371 (case 5): "occupancy can be a per-drug input weight computed before the loop", justified as "each drug enters
  at one therapeutic concentration". SS:367 (case 1): "Caveat: with single-drug labels it bites mainly against
  endogenous ligands". SS:368 (case 2): "A pure PAM does nothing without its orthosteric ligand: a product, not a sum".
- 37i: "The state dependence of the binding is a stated limit of a steady-state response" (PR:3278).
- 37j: "ion state is taken at the compartment's sourced in vivo pH" (PR:3308). 37f (6) puts the pH ceiling inside the
  loop, so compartment pH is a state of the decided model.
- 37e: "A ceiling is multiplied by the share of the population that can open without first hyperpolarising" (PR:3096),
  with each gating curve read at -72.6 mV (PR:3092). `VM_c` is a state of the decided loop.

**Derivations (derived here, in single-site and Boltzmann models with test values; applicability needs Fable). K6:**
- **Antagonist against the endogenous agonist** (l = L/K_L = 1, b = 9):
  - the input -theta is -0.900, while the exact block with the agonist present is -b/(1 + l + b) = -0.818;
  - if the agonist doubles at steady state, the exact result is -0.667 and the additive form gives -0.400;
  - the agonist's own effect under the block is +0.152 exact against +0.500 additive, because the agonist edge keeps
    its slope at rest while the site is occupied.
- **Positive modulator** (affinity factor 2): activation 0 -> 0 at agonist tone 0, 0.200 -> 0.333 at tone 0.25, and
  0.500 -> 0.667 at tone 1. The decided input is the same at every tone.
- **State-dependent block** (test K_R = 100, K_I = 1, C = 3): occupancy is 0.246, 0.384 and 0.479 at inactivated
  shares 0.1, 0.2 and 0.3. A settled depolarisation that changes the share changes the block, which the input fixed
  before the loop cannot follow.
- **Ion state** (a base with test pKa 9.5):
  - the neutral fraction is 0.00788, 0.00499 and 0.00315 at pH 7.4, 7.2 and 7.0, so a 0.2-unit shift moves it by
    about 37 per cent;
  - with only the neutral form permeant, the inside/outside ratio is 250, 79 and 25 at inside pH 4.8, 5.3 and 5.8.
  - The compound's charged fraction, carrier class and distribution are fixed at resting pH.
- **Available share** (Boltzmann, test V_half -60 mV, slope 6): 0.891, 0.791 and 0.697 at -72.6, -68 and -65 mV, so
  the ceiling of a voltage-gated population moves with the settled `VM_c` while 37e holds it at its -72.6 mV value.

**Kind.** Structural in what is registered: each quantity is computed before the loop, or at -72.6 mV, or at resting
pH. Size, and sign for a partial agonist or a modulator. **Absorbed by fitting on held-out?** No: the endogenous tone,
the target's state and the pH shift a perturbation produces belong to that perturbation.
**Overlap.** D1 (products in general; its "ceiling that is a product moves with the other factor" covers the idea, not
these instances). D23 (the occupancy split fixed while the compound's own level moves) is the compound-side twin. D24's
"occupancy-to-activity step (receptor reserve, competition) remains" names competition in one clause.
**Needs a Fable pass.** Endogenous tone at the study's targets and how far perturbations move it. Which study
medications show state-dependent binding at therapeutic exposure. Which compartments' pH the perturbations move.
Whether available shares move appreciably over the settled `VM_c` range.

### N6. The membrane potential's registered gaps beyond the shunt and the ratio

D3 covers the parallel-conductance ratio (the full-block factor g_tot/(g_tot - g_k)) and the shunt. Row 9.112 names
further things that the decided `VM_c` row does not carry, under any of its options. All are repository readings from
the Fable review recorded in OD:232. No new physiology is asserted here.

**Registered (OD:232, 9.112, ruled (1) with (3)).**
- **The carrier gap.** "any sustained ion current, through a pore or a carrier, gives the steady-state response of the
  charge it carries (+7.0 Na+, +10.7 K+, +5.4 Cl- mV per uA/cm2 of inward positive charge, against 1/g_total =
  9.1)". The ruled pair "leaves the electrogenic carriers (Na+-coupled symporters, exchangers, the large majority of
  the wrong-signed reactions) a pool route that (3) clamps to near zero, turning a wrong sign into an absent one".
  The ruling states it: "the electrogenic carriers' clamped, near-zero effect at `VM_c` is stated as a limit".
- **What every option still misses**: "the pump's own current (35% of the Na+ answer, one coefficient on the cytosolic
  Na+ pool, -24.5 mV per unit fractional change); the cross-ion chloride shift (a Na+ or K+ current moves [Cl-]i more
  than its own pool, which diagonal reaction-to-pool edges cannot carry); volume (a few percent); calcium". Calcium
  later got conductance edges (OD:233, 9.113, ruled 8 November 2026), so calcium is no longer a gap for pores.
- **GABA_A bicarbonate**: "E_Cl kept, bicarbonate a stated limit".
- **One generic neuron's constants for every class.** "the generic-neuron resting conductance, with the thalamic
  exception stated and not built"; the thalamic T-type window current "would weigh about 3.3 mV, more than the whole
  chloride term; it is stated as a limit and belongs with a future per-cell-class treatment, as the per-class chloride
  question of 9.112 does" (OD:233).
- **The ratio between the routes**: "the share normalisation does not preserve the physiological ratio between the two
  routes in any case, and that is disclosed" (OD:232). With the normalisation withdrawn in the decided design
  (PR:3160-3162), whether this sentence still applies is unstated (section 5).

**Derivation of the structural part (derived here).** The pump-clamped pool sensitivities enter as one edge per pool,
a diagonal matrix of weights. The steady-state response of the pools to sustained ion currents is a full matrix M
(OD:232 says a Na+ or K+ current moves [Cl-]i). A diagonal edge set carries M's diagonal only, and the off-diagonal
response, a current in ion i moving pool j, has no edge. That is a missing graph term, not a parameter value, so a
perfect value of each diagonal weight leaves it.

**Kind.** Structural (stated limits of the ruled construction). Size at `VM_c`. For electrogenic carriers, presence:
a wrong sign became an absent one. **Absorbed by fitting on held-out?** No: which carriers a perturbation moves is
its own.
**Overlap.** D3 (ratio, shunt, blocked channel's weight on its E). D11 (outside pools at weight 0). Neither covers the
items above.
**Needs a Fable pass.** The size of electrogenic-carrier currents that the study's perturbations move; the cross-ion
matrix; per-class constants.

### N7. Excitability: the registered claim is the subthreshold steady state

**Registered.**
- Item 7: "The claim this supports is the subthreshold steady state: a fixed-point model cannot represent excitability,
  and the electrical layer's seven voltage-gated feedback loops are therefore read at their settled value and not as an
  action potential" (PR:1341-1343).
- Item 13: "a model run to a fixed point under the contraction bound represents where the membrane settles under a
  sustained perturbation and not an action potential. It must not be read as showing excitability" (PR:1553-1556).
- Item 42 (5): "The claim item 7 supports, the subthreshold steady state, stands" (PR:4168).
- `VM_c` reaches reactions through the `voltage_gates` edges, "`VM_c` -> reaction" (OD:232).

**What it cannot represent.** Wherever a downstream quantity depends on firing rather than on the settled potential.
The decided readout of an oscillating level, its midrange (D14), is a reading of the relaxation's cycle and is not a
representation of firing. The claim stays subthreshold.

**Derivation (derived here, threshold-linear output with test values). K7.** Take r(V) = max(0, V - theta), with theta
10 mV above rest.
- A settled change of +5 or +8 mV gives r = 0 at the settled value. With a 5 mV spread around the settled value, the
  mean rate is 0.417 and 1.156.
- At +12 mV: 2.000 at the settled value against 3.165 with spread.
- A `voltage_gates` edge passes any settled change, times its slope at rest.

So a one-argument function of the settled `VM_c` cannot give the mean of a threshold output over a fluctuating or
firing membrane. Jensen's gap is set by the spread, which no node holds.

**Kind.** Structural (registered scope). Presence and size downstream of firing. **Absorbed by fitting on held-out?**
No.
**Overlap.** D14 (midrange of an oscillation) and D20 (a cycling rest) are related; neither states the registered
scope or that the physiological state of a firing membrane is not a fixed point of the model.
**Needs a Fable pass.** Which of the graph's `voltage_gates` targets (release, calcium entry) depend on firing rather
than on the settled potential.

### N8. Space: well-mixed nodes and regions beyond 37n

**Registered.**
- Figure 13b: 37n's "Region-by-class channel groups for the regions the labels hold", "regional copies of fast-cleared
  pools; receptors shared".
- OD:257 (9.136, open): "regional pools in general, region-by-class channel groups beyond those regions, a readout per
  region (`VM_c` per region at least), and the connectivity between regions, which even the pools need".
- 37e: "Headroom stays one value per node and not one per region" (PR:3102).
- Prior record: "Each node is well mixed. There is no diffusion, no geometry" (`settle_point_1208/inventory.md`
  section (l)).

**Derivation (derived here, one-dimensional release with exponential decay, test values). K8.** Release raised x2
moves a saturating receptor (K = 0.5) as follows:
- at the release site: 0.667 -> 0.800 (+20%);
- three length constants away: 0.091 -> 0.166 (+83%);
- a well-mixed node at the domain's mean concentration: 0.167 -> 0.286 (+71%).

The fractional response depends on where the receptor sits, and the well-mixed node gives a third value.

**Kind.** Structural for within-compartment space. Regions beyond 37n depend on 9.136 (open). Size, and rank where
receptors sit differently. **Absorbed by fitting on held-out?** No.
**Overlap.** D10 (the pool's equal-weight mean) and D22 (heterogeneity) are related; neither treats position.
**Needs a Fable pass.** Whether synaptic and extrasynaptic receptors of the study's targets see different steady-state
changes.

### N9. Structure is fixed across perturbations

**Registered.**
- SS:355: for "Germline variant, HPO laboratory abnormality" the model reads the "full fixed point", and what is missing
  is "developmental residue, episodic decompensation".
- Figure 13b: class weights from expression thresholds and scales (37b, 37l). The pool takes a fixed mean over classes
  (LRE:1881-1887).
- Figure 05b: S and the headroom are "Fixed structure: no learned parameters". The same S serves every perturbation.
- Prior record: "Not representable as a reversible steady state at all" (`settle_point_1208/inventory.md` e4, citing
  CE:69-70: "cumulative damage, and plasticity that latches").

**Derivation (derived here). K9.** In the decided round a perturbation changes inputs and states, never S, the class
weights or the expression gates. A changed structure W' is equivalent, on the fixed graph, to an extra input
u' = (I - W)h' at every node whose edges changed. The seed supplies no such input. Three-node chain, edge 1 -> 2
weakened from 0.5 to 0.1:
- steady state (1, 0.6, 0.06), against (1, 0.6, 0.3) on the fixed graph;
- the fixed graph would need an input of -0.24 at node 2, which the seed does not touch.

The same holds for a class's cell number, which enters only as a fixed weight.

**Kind.** Structural. Presence and sign for germline labels whose effect comes through development. **Absorbed by
fitting on held-out?** No.
**Overlap.** D15 and D16 (history selecting a state) select among states of the fixed graph; they do not change it.
choice:chronic_adaptation_and_time_scale treats adaptation as slow states.
**Needs a Fable pass.** Which germline labels arise from developmental or structural change, and which perturbations
change cell-class composition.

## 3. Clause by clause: what each registered clause cannot represent, and which item holds it

This is the reading the pass was asked to do. Each clause of the as-decided text maps to an item already in the list
or to N1 to N9. Clauses that change no settle point (the head, modules, the maximum over levels) are left out.

| Clause (where) | What it cannot represent | Item |
| --- | --- | --- |
| 37f (1) soft saturation, MM or Hill (PR:3132-3133) | products and ratios; differently curved converging routes; a consumer-limited node's convex form | D1, D4, choice:saturation_form, choice:saturation_place |
| 37f (2) floor at -1 for every node (PR:3133-3134) | a complete loss inside a loop; a reversing net flux; a millivolt node; a medication node at rest 0 | D2, D8, choice:floor_and_complete_loss, choice:membrane_potential_in_saturating_loop, choice:medication_node_clamp_or_state |
| 37f (3) and 37e: sourced headroom per node, gating read at -72.6 mV, ceiling cut to the share that can open (PR:3090-3104, 3134) | a ceiling that moves with another factor, with V or by region | D1, D22, **N5** (available share against V), **N8** (regions) |
| 37f (4) learned headroom per relation type, none where unbounded (PR:3134-3138) | a steady state on an unbounded positive loop | choice:headroom_attachment_and_unbounded_nodes |
| 37f (5) clamp removed (PR:3139) | (the gain range; excluded topic apart from stability) | D18, choice:relation_gain_transform_after_clamp |
| 37f (6) bottleneck and pH ceiling inside (PR:3139-3140) | max-min against product and sum; pH multiplying the deviation; **route conditioning by class** | D9, choice:bottleneck_place_inside_loop, choice:ph_ceiling_place_inside_loop, **N1** |
| 37g bounded transform; a parameter with no bound stays fixed (PR:3167-3175) | nothing beyond its effect on parameter values, which the owner's hypothesis takes as perfect | none |
| 37h occupancy split, class fallback (PR:3206-3249) | the split fixed while the compound level moves; occupancy fixed against the settled state; two compounds at one site | D23, **N5**, **N4 (a)** |
| 37i one gate per compound over Nav1.1, 1.2, 1.6; "state dependence of the binding is a stated limit" (PR:3250-3278) | binding that depends on the target's state | **N5** |
| 37j sequestration (1 - fu) x share; fu constant; ion state at resting compartment pH (PR:3298-3353) | binding's steady-state effect under constant dosing; ion state that moves with pH | **N2**, **N5** |
| 37k universal clearance node, dispersion form, seed renormalised to 1, concentration sweep (PR:3355-3392) | substrate-specific clearance in one state; shared capacity; the level as a ratio; input direction and renormalisation | **N3**, D23, D24, choice:input_scale_and_unit, choice:ramp_level_formation |
| 37m (figure 04b (5)) active metabolite node formed by the enzyme, weighted by relative occupancy | metabolite formation as a product of parent level and enzyme | D1, D23 (instance) |
| 40 (1) ramp in input units; gene at full level alone (PR:4004-4012) | concentration direction; gene root; **a combination's history** | D24, D16, **N4 (b)** |
| 40 (3) fast settling (PR:4019-4023) | partly adapted states | D26, choice:chronic_adaptation_and_time_scale |
| 40 (4) equal-rate stability; fold kept; oscillation midrange (PR:4025-4044) | rates; landings; time averages; **firing** | D12, D13, D14, **N7** |
| 40 (5) branch from rest (PR:4045-4052) | other histories; a state outlasting the compound | D15, D17 |
| 42 (1) h = P(sum gain S h + u), P the pool mean and presence mask (PR:4123-4124) | turnover-weighted pools; class-specific routes; position | D10, **N1**, **N8** |
| 42 (2)-(4) Anderson from rest, fallback, tolerance, non-settling (PR:4132-4160) | solver-chosen roots; guarantee without contraction | D14, D16, D25 |
| 9.81 (2), (3): MM falling branch; saturation on edges with a binding step; `encodes`, `regulates_transcription_of`, `member_of`, `product_of`, `driving_force` "stay linear" (OD:201) | (session reasoning, not ruled) | choice:saturation_place; whether transcriptional regulation saturates needs Fable |
| 9.112 ruled (1) with (3) (OD:232) | the ratio, the shunt; **carriers, pump current, cross-ion shift, volume, bicarbonate**; outside pools at 0 | D3, **N6**, D11 |
| 9.113 calcium at the generic-neuron conductance (OD:233) | per-class constants (thalamic exception) | **N6** |
| 9.118 design open (OD:238) | receptor number, exposure duration | D26, choice:chronic_adaptation_and_time_scale |
| 9.138 deferred (OD:259) | other stable states | D15 |
| 9.157 float64, no damping (OD:267) | none at the settle point beyond D25 | D25 |
| 9.158 (3) reach threshold 1e-10 (OD:268) | membership near a fold | D25 |
| NI cases 1-10 (NI:23-32) | 1: **N4 (a)**, N5; 2: **N5**; 3: D1, choice:saturation_place; 4: D6, D26; 5: D24, choice:input_scale_and_unit; 6: D9; 7: D2; 8: D13-D17; 9: D1, choice:product_of_states_device; 10: **N4**, D23 | as listed |
| SS:353-357 label classes | **developmental residue** (N9); episodic decompensation (D15); mean dose (D21); acute (D26) | N9, D15, D21, D26 |
| SS:367-372 cases 1, 2, 5, 6 | endogenous competition; PAM needs agonist; occupancy fixed before the loop | **N5** |
| Figure 13b lanes and 37n groups | class-specific routes; position; regions beyond 37n | **N1**, **N8** |
| Figure 15 and SS:256 membrane potential as decided | as 9.112 | D3, **N6** |
| PR:2220-2223 stoichiometric coefficients read for their sign | flux-share weights | choice:adjacency_scaling_after_forward_cone |

Checked and not listed as departures:
- the net-zero participants of PR:2188-2191, which a perfect graph encodes as modifier edges;
- ultrasensitivity (`settle_point_1208/inventory.md` b5), which is D1, D5 and the Hill order of choice:saturation_form;
- a kinase's two-site sign, which is D7;
- brain exposure, which figure 04b (1) defines as the unbound concentration at the target's site, a sourcing
  question under perfect inputs.

## 4. Items in the list that duplicate others (verdicts given only for these)

| Key | Verdict | Duplicates | Correction |
| --- | --- | --- | --- |
| choice:floor_and_complete_loss | holds | D2: the same loop (e = d = 0.9) gives -0.5525 against -1; heldout:perturbation_specific_errors repeats it (y_v = -0.552) | Merge into D2, keeping the clamp option as D2's open-choice field. The stand-in's S(-1) is -0.7616 in D2 (H = 1, n = 2, checks.py:15) and -0.462 here (H = 1, n = 1); both are right for their test values, so a merged entry states n |
| D4 | holds | choice:saturation_place contains D4's derivation (N(ax + by) = f1(x) + f2(y) forces linearity) and adds the sign flip and the product option | Merge D4 into choice:saturation_place |
| choice:product_of_states_device | holds | D1 (products and ratios; ridge test). Same K3 sign flip as choice:saturation_place | Merge as D1's open-choice field |
| choice:membrane_potential_in_saturating_loop | partly | D3 for the parallel-conductance ratio (g_tot/(g_tot - g_k); 1.4286 at a share 0.3 matches D3's factors 3.5, 1.27, 1.08 at g = (1, 0.3, 0.1)) | Merge the ratio into D3. Keep its distinct point, a millivolt node under a floor at -1. Add N6 |
| choice:pool_mean_place_and_weights | holds | D10 (equal 1/Q weights, order of mean and N), which carries the numbers | Merge into D10 |
| choice:stability_rates_and_oscillation_step | holds | D12 (same ring: critical gains 8 and 24.2) and D14 (midrange) | Merge into D12 and D14 |
| choice:gene_branch_without_ramp | partly | D16 | Its "no example is built" is out of date. D16 builds one: the flow from rest ends at (-0.995, -0.031, 0.235), and the round, steps 1, 0.5 and 0.2 and a ramp end at (10, 8.556, -1) (`m6_verify_output.txt`). Merge into D16 |
| D24 | holds | choice:ramp_level_formation (scaled against recomputed occupancy, K12) and choice:input_scale_and_unit (renormalised to 1) | Merge; keep one discrepancy entry for PR:4004 against PR:3368-3369 and PR:2546 against PR:3367 |
| choice:settle_tolerance_after_clamp | holds | D25 (same (I - J)^-1 argument, 10/100/1000) | Merge into D25 |
| D26 | holds | choice:chronic_adaptation_and_time_scale, which also lists the options | Merge into the choice entry |
| D17 | holds | D15 (an earlier course is "another history"); D17 is its worked example (m7_check_output.txt) | Keep as D15's example |
| heldout:units_before_sizes | holds | choice:input_scale_and_unit (row 9.110's fractional reading with the input weight fixed at 1, OD:230) | Merge into the choice entry |
| D23 | partly | choice:medication_node_clamp_or_state for the medication node moved by its in-edges. The fixed split theta/sum(theta) against theta(1 - theta) is D23's own | Merge the node-state part. Keep the split. Add N2 (binding) and N3 (the clearance node), which D23 does not cover |

## 5. Discrepancies and open points found while reading (recorded, not fixed)

1. **The universal clearance node has no registered route to a compound's level.** Figure 04b (4) draws edges into CL
   and none out of it. 37k removes the `clears` edges "once it is built ... as long as they are no longer needed"
   (PR:3390-3392). If CL sends nothing, no enzyme change reaches any compound's level. If it sends one edge to every
   compound, specificity is lost (N3). Neither reading is registered.
2. **Item 40 has no rule for a combination's ramp** (N4 (b)), while 9.107 (a) puts combinations into the confirmatory
   loss by default (OD:227). 9.107 (a) words the type as "an allele of a clearing enzyme seeded with a medication",
   while CP:3-5 and BCP:99-100 also write carrier and two-compound combinations. Whether "on by default" covers those
   is not stated.
3. **SS:371's reason for computing occupancy before the loop**, "each drug enters at one therapeutic concentration",
   predates item 40's ramp (which sweeps concentration) and the combined perturbations (two compounds at one site).
4. **OD:232's sentence on the route ratio** ("the share normalisation does not preserve the physiological ratio
   between the two routes in any case") refers to a normalisation the decided design withdraws (PR:3160-3162). What
   sets the ratio between the conductance and pool routes without a divisor is unstated (compare
   choice:adjacency_scaling_after_forward_cone).
5. **`settle_point_1208/inventory.md` section (f)** still prints the integrator "non-isolated" claim that
   `refute_evidence.md` (I8) refuted for integral feedback in a loop. It is not used here.
6. **The stand-in's value at -1** is -0.7616 in D2 (n = 2) and -0.462 in the open-choices report (n = 1). Both are
   right for their stated test values; neither n is registered.

## 6. Bearing on the owner's point (3)

None of N1 to N9 is absorbed by fitting labels on held-out perturbations. Each is structural, or (N4 (b), N8's
regions) open. Each also varies by class, compound, compound pair, carrier, elimination form or position, so no shared
monotone map removes it (the condition `held_out.md` derives). On the owner's criterion, a better fit to the
physiology, each is a departure that perfect parameters leave in place.

## 7. Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/settle_point_decided_1208/`:
- `completeness.md` (this report);
- `completeness.progress.md` (the progress log);
- `completeness_checks.py` and `completeness_checks_output.txt` (K1 to K9; test values only, none sourced).
