# Non-sum aggregators with per-edge saturation: the mathematics

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The mathematics of non-sum aggregators with per-edge saturation (candidates P1, P2, R1, R2, R3 and
> G; checks M1 to M19). One of the passes of the session's answer of 9 December 2026 on non-sum aggregators; the filing
> note of `non_sum_aggregators_2026-12-09.md` (the synthesis) says what the passes are, what the owner said, and where
> each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Every section is written. Its log's last step (15) wrote section 0 and names a final consistency read of
> the numbers as next; that read is not logged. The design pass re-ran its checks and got the same output bar timings.
>
> **Independent checks.** `non_sum_aggregators_2026-12-09.check_math.md` (Opus 5.5) reproduced every number it re-ran
> except three (M15's 0.0623 is a node map, 0.0553 per edge; M16's standard errors need a head the report does not
> state; M19's 0.63 rests on a false bound, 0.559 on a correct one), and refuted or corrected seven claims of substance,
> among them "nothing changes to first order", the answer to 9.81's review (ii), collapse as specific to products, and
> the list of where existence fails. `non_sum_aggregators_2026-12-09.check_completeness.md` adds what is missing. The
> body is not corrected for them; the synthesis keeps what survived.
>
> **The draft rows.** The two rows the session drafted from this work (headed 9.167 and 9.168 in the drafts) are
> recorded in `docs/open_decisions.md` separately from this filing, on 9 December 2026; the rows there, not the drafts
> in the work folder nor the draft in any report here, are the record of what the owner accepted and proposed. The ids
> 9.167 and 9.168 are the drafts' headings (another draft of 8 December 2026 was also headed 9.167); where the log gives
> a row another id, the log's id is the one that stands.
>
> **Paths and words.** Names of the session's scratch directory in it (`aggregators_1209/`,
> `settle_point_decided_1208/`, absolute `/tmp/...` paths) name its working copy, which is not kept; the filing note of
> `non_sum_aggregators_2026-12-09.md` gives the filed name of each, and its scripts and outputs are under
> `non_sum_aggregators_2026-12-09/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at the commit its header names (`666599cc` or `8b0bd2ed`, both on `main`).
> Several of its scripts name the session's worktree or scratch folder by absolute path; to run one again, point those
> paths at a checkout of the commit read and at the work folder. Where a quotation reads "[compound]", the source has
> the word the owner asked replies not to use; the report says so.

Opus 5.5, 9 December 2026. This is not research: no literature or web page was read, and nothing physiological is
asserted from memory. Every statement is one of three kinds:

- a reading of the repository, cited as path:line with a short quotation;
- mathematics derived here, marked "derived here" and checked numerically (check ids M1 to M18 refer to
  `math_checks.py` in this folder; its output is `math_checks_output.txt`, run with `python -I`, exit 0);
- an item marked "needs a Fable pass".

**What was read.** The worktree `record-answers-1208` at HEAD `666599cc`, read only and unchanged. The prior
analysis, `settle_point_decided_1208/report.md` (sections 0 to 5), its check script `synthesis_checks.py` and
`departures.md` D2. Every number below is a test value, not physiology.

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md`; SS `docs/study_sheet.md`; LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; NI `docs/nonlinearity_inventory.md`; BPG
`mechanistic_pathway_learning/graph/build_physiology_graph.py`. Quotations keep the repository's text, except that the
word the owner asked not to be used is written "[compound]".

**What the owner asked, 9 December 2026.** Accepted: "Per edge saturation and no saturation at integrator nodes makes
sense." Asked: "So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?", with "It
can't be a separate param per edge though obviously". Both readings of the constraint are reported throughout:

- **(i)** no new *learned* parameter per edge: the operator, and whatever sets it, is not fitted edge by edge; learned
  parameters stay shared, as the gains already are (per relation and channel);
- **(ii)** stricter: no new per-edge quantity of any kind, sourced constants included, beyond what the as-decided
  design already holds per edge.

## 0. The answer in brief

**Yes: the errant aggregators can be products, ratios and balances with no new parameter per edge.** Under the
accepted per-edge saturation, each edge already carries two numbers: its weight and its Michaelis-Menten constant e.
From them come W = w e (the slope at rest) and s = 1 - e (the curvature share). Every non-sum operator examined is
built from exactly these. The choice of operator is made per node kind and relation type, from the mechanism. It is
neither fitted nor set edge by edge.

**The candidates and the two readings of "no separate param per edge".**

- **P1, the product** 1 + y = prod(1 + f_e(x)). It is exactly the normalised rate law for independent saturable
  inputs (M2, error 1.8e-14), and the enzyme amount is the e = 1 factor. It **meets both readings**.
  - An exponent other than 1 (a stoichiometric coefficient) **fails reading (ii)**: the coefficient is in the source
    model but on no graph edge.
  - A shared gain belongs in the exponent, not as a multiplier (M17).
- **R1 and R2, the shared denominator** y = sum W x / (1 + sum s x). This is the exact law for competition at one site
  and for competitive inhibition (M7, error 8.9e-15), and for the parallel-conductance potential (M6, error 1.6e-13
  mV). It needs only each edge's (W, e), with W in R2 being row 9.112's ruled weight. It **meets both readings**.
- **P2, a sum over routes of products.** It takes its route shares from the existing weights (W/e, SS:345's "an
  elasticity times a flux share"); the decided sum is its one-factor-per-route case (M8, 3.3e-16).
  - It **meets both readings** where routes are relation-type groups or graph nodes.
  - It **fails reading (ii)** where it needs route membership or isoform-specific constants.
- **R3, a pool's balance.** It is an integrator: z <- z + log(production) - log(consumption). It needs nothing per edge
  (**both readings**), but the node must read its own state, and the round has no self-loops (BPG:437-438).
- **G, a learned blend** shared per relation type. It meets both readings formally. Its standard error from 500 binary
  labels is 0.53 to 0.59 at moderate perturbations (M16), so labels cannot tell sum from product. A single moving input
  carries no information on it at all.

**Near rest nothing changes.** Every candidate has the same Jacobian at rest as the decided sum of the same edge maps
(M3). So the prior S0 result and the stability test at rest are untouched. The candidates differ at second order, by
the cross terms: + sum e_i e_j x_i x_j for the product, and - sum (W_i s_j + W_j s_i) x_i x_j for the shared
denominator.

**The prior examples close, each under its own law.**

- S1: the product gives -0.25 for both cases; the sum gives 0 (M4).
- S2: the product, with the seed as a factor, gives -1 exactly, against the decided -0.5525. Per-edge saturation alone
  gives -0.5647 (M5).
- S3: R2 gives 60.57 mV exactly, against 65.54 for the sum of edge maps and 10.82 linearised (M6).
- S18: R1 gives 0.929, against 1.70 summed; independent sites would give 0.98 (M7).

No single operator is right for all four. Which law holds at which node kind **needs a Fable pass**.

**Log coordinates.** The claim holds: d log(1+f)/d log(1+x) = e/(1 + (1 - e) x) lies in (0, 1] (M1). So 9.81 (2)'s
falling-branch slope 1/e disappears, and in log coordinates a product of factors is a sum of 1-Lipschitz maps. That
answers review (ii) factor by factor. It does not make the round a contraction, though:

- a node with k factors has row sum up to k;
- each factor's slope tends to 1 at complete loss;
- every loop of required factors has a collapse fixed point.

**Uniqueness fails with products.** Three nodes, one of which requires both others, with e = 0.5 throughout, have rest
and collapse both stable (M10). A ramp down and back ends in collapse. The same network with a decided sum returns to
rest. The registration already gave up uniqueness, though: "from the saturation commit on the solver does not assume
uniqueness" (PR:4129-4130). Its stable-root, noisy-OR and search rules read such states as they read any second stable
state. A single cycle of factors has exactly one stable state (3.3). A negative loop through a product node has one
fixed point, and a falling factor weakens the loop (M11).

**Gradients, floor and headroom.**

- *Gradients.* Compute the product in linear float64 with leave-one-out products; never use exp(sum log), which gives
  nan at a complete loss (M12). A lost factor zeroing the other factors' gradients is the rate law, not a clamp.
- *Floor.* Automatic for products of non-negative factors and for R1 (M13). It binds only on additive net-flux groups,
  where it is exactly what forbids reversal (the prior A3).
- *Headroom.* It becomes a constraint on the in-edges' constants. A product's ceiling is prod 1/(1 - e) - 1 (M14). A
  node headroom fixes one edge's e only when that edge is its only saturable input.

**Integrators.** They stay exact with per-edge saturation on the sensor edge, but not on the integrator's own path (x
= 0 against 0.0623; M15). A multiplicative (log) integrator is exact too, and it is the same object as R3's balance. An
exact balance brings one new non-settling case: a pool whose remaining consumers saturate has no steady state (M9).

Every candidate is an amendment to item 42 (1)'s round and to 37f.

## 1. Setting, notation and what an edge already holds

**The decided round** is "h = P(sum_r gain_r S_r h + u), P being the extracellular pool's mean and the presence mask"
(PR:4123-4124): a sum. 37f adds "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)" and "a floor
at -1 for every node" (PR:3132-3134). Every candidate below changes that sum, so each is an amendment to item 42 (1)'s
round and to 37f, whatever else it needs. The prior report already listed three of them as "additions that would need
an amendment" (report.md:541-553).

**State units.** y is the fractional deviation from rest, y = -1 complete loss (row 9.110's reading: "the field is a
fractional deviation, and a floor at -1 (an activity cannot fall below zero) is the resting-level floor with no base
state", OD:230, open). The per-edge map is 9.81 (2)'s: "f(x) = e x / (1 + (1 - e) x)" (OD:201), with e in (0, 1] and
e = 1 the identity.

**Notation (derived here).** An edge carries two numbers, (w, e), and sends the message w f_e(x). Two derived
quantities recur:

- W = w e, the edge's slope at rest (the decided linear weight);
- s = 1 - e, the edge's curvature share. Then w f_e(x) = W x / (1 + s x) exactly, so every per-edge Michaelis-Menten
  message is a one-input ratio with numerator slope W and denominator share s.

**What the as-decided design holds per edge** (reading (ii)'s baseline):

- the relation type and sign (graph);
- `edge_weight`, "a per-edge magnitude, item 13's conductances among them" (LRE:1183), with derived relations
  inheriting "the substrate edge's" or "the product edge's" weight (LRE:1189-1191). The weights' values once the
  divisor goes are still open (prior report O4, report.md:527); SS:345 gives the reading "a steady-state gain is an
  elasticity times a flux share";
- since the owner's 9 December acceptance of saturation on the edge, the edge's saturation constant. 9.81 (3) gave the
  list "per edge: relation, source and target; K; the source's resting concentration S0 ...; e" (OD:201), with
  "unannotated edges keep the relation's shared linear gain". So e is held per edge where it is sourced, and is linear
  (e = 1) or a shared per-relation-type value where it is not. How unsourced edges are treated is not yet ruled; 37f (4)
  has a learned per-relation-type fallback for headroom (PR:3134-3138), and a per-relation-type fallback for e would
  meet both readings.

**Learned parameters** stay as decided: a gain per relation and channel. The owner asked that gain-per-relation
arguments be left out (report.md:27). This report says only where a shared gain would sit in each operator.

**A constraint already in the code.** "a statistic taken across the messages into a node must be odd, because a
non-odd one is sign-biased and silences the falling branch" (OD:201). The comment it cites gives the reason: "The sign
bias needs a set of messages in which an untouched neighbour contributes exactly zero" (LRE:180), and it records that
the mirror property "was never agreed and was withdrawn on 13 October 2026" (LRE:176-178). Derived here: none of the
candidates below has that bias. In a product an untouched neighbour contributes the factor 1. In a shared denominator it
adds 0 to both numerator and denominator. So in both, a node with one moving input gives exactly that input's edge map,
falling branch included. None of them is odd, though. The row's sentence reads "must be odd", and its stated reason
does not arise here. Whether that sentence still binds an operator with no sign bias is for the owner to say (section
8).

## 2. The candidates

Each subsection gives (a) the exact form in fractional units, (b) what it needs and which reading of the constraint it
meets, (c) its agreement with the sum near rest, and (d) the prior report's examples. Sections 3 to 5 take (e) to (g)
for all candidates together. Section 6 is the summary table.

### 2.1 P1. Product of per-edge factors

**(a) Form (derived here).** 1 + y_v = prod_i (1 + f_{e_i}(x_i)). Each factor is the edge's own Michaelis-Menten map,
the one the owner accepted, so the factor of an untouched input is 1.

- *It is the normalised rate law for independent saturable inputs.* For v = k E prod_i S_i / (K_i + S_i), with
  S_i = S_i0 (1 + x_i) and E = E0 (1 + y_E), the ratio v/v0 is (1 + y_E) prod_i (1 + x_i)/(1 + theta_i x_i), where
  theta_i = S_i0/(K_i + S_i0). Since 1 + f_e(x) = (1 + x)/(1 + (1 - e) x), this is P1 with e_i = 1 - theta_i =
  K_i/(K_i + S_i0), which is 9.81 (2)'s "e = K / (K + S0)" (OD:201). The enzyme amount is the e = 1 factor, which is
  the identity, f_1(x) = x. Checked over 2000 random cases: largest error 1.8e-14 (M2).
- *The seed as a factor.* SS:56 has "−1 for a loss", entered additively by the round's "+ u" (PR:4123). If the seed
  instead multiplies its own node, 1 + y = (1 + u) prod(...), then u = -1 gives y = -1 whatever the regulators do. With
  regulators pushing +0.3, the additive seed leaves the gene at -0.70 and the factor seed at -1.00 (M5). This is the
  "clamp at -1 for a complete loss" the prior report listed as an addition (report.md:546), obtained with no new number:
  the seed's magnitude is the same u.

**(b) What it needs.**

- *Per edge*: e only. A required factor has route share 1, so its decided weight is W = e (w = 1). No new per-edge
  quantity: **meets (i) and (ii)**.
- *Per node*: which in-edges are factors. If this is a function of node kind and relation type (for example, into a
  reaction node `catalyzed_by` and `substrate_of` multiply), it is a categorical shared over the graph. It is neither
  learned nor per edge, so it meets both readings. Which node kinds multiply which relations is physiology and
  **needs a Fable pass**.
- *Exponent.* 1 is what the rate law gives. Two other values have a source:
  - *A stoichiometric coefficient n*, for mass action in S^n. The factor is then (1 + x)^n, with slope n at rest
    (n = 2: slope 2, and x = 2 gives +8; M17). This is outside e in (0, 1], so an edge map cannot carry it. The
    coefficient exists in the source model the metabolic graph is read from: `human_gem_corrections.py:188-196`
    parses "stoichiometry". No graph edge attribute carrying it was found by a search of
    `mechanistic_pathway_learning/graph/` (a search, not a proof). So it is a sourced per-edge number not held today:
    **meets (i), not (ii)**. Whether any rate in the graph depends on a power of a substrate **needs a Fable pass**.
  - *A shared gain*, if one is kept. It sits best as an exponent, (1 + f)^g, not as a multiplier, 1 + g f. Both have
    slope g e at rest. At a complete loss the exponent form gives -1 for every g > 0. The multiplier form gives -g,
    which is -1.5 at g = 1.5, below the floor, and -0.5 at g = 0.5, so a complete loss is no longer complete (M17). At
    the physiological values every such gain is 1. A gain shared per relation type meets both readings.

**(c) Near rest (M3).** The Jacobian at rest is e_i, the same as the sum of the same edge maps with w = 1. The
second-order difference is the cross term only: y_P1 - y_sum = sum_{i<j} e_i e_j x_i x_j + O(3). With e = (0.8, 0.5,
0.3) the finite-difference Hessians differ by exactly e_i e_j off the diagonal (0.40, 0.24, 0.15) and by 0 on it. So
S0's near-rest result (report.md:48-51) and the stability test at rest are unchanged.

**(d) The examples.**

- *S1 (M4).* Rate = enzyme x substrate term. With the substrate term entering linearly (e_S = 1, as S1 was stated),
  enzyme +50 per cent with substrate -50 per cent gives -0.25, and so does the mirror case. P1 gives -0.2500 for both,
  exactly. The sum of edge maps gives 0 for both, and so does a shared denominator. With a saturable substrate edge
  (e_S = 0.5, K = S0) the exact answers are 0.0000 and -0.4000. P1 gives the same. The sum gives +0.1667 and -0.3000,
  and a shared denominator +0.3333 and -0.2000.
- *S2 (M5).* A complete loss of the enzyme inside its reaction-substrate loop: 1 + y_v = (1 + y_E)(1 + f_e(y_S)), so
  y_v = -1 exactly at every (e, d), and the substrate takes y_S = d under the decided linear depletion edge. The
  decided sum gives -1/(1 + e d): -0.5525, -0.9174 and -0.7874 at (e, d) = (0.9, 0.9), (0.3, 0.3) and (0.9, 0.3),
  reproducing the prior S2. With the accepted per-edge Michaelis-Menten edge in place of the linear one it gives
  -0.5647, -0.9300 and -0.7913. So per-edge saturation alone does not close S2, and the product does.
- *S3.* Does not apply: a membrane potential in mV is not a product of factors (R2 below).
- *S18 (M7).* P1 over the free fractions gives 1 - (1 - 0.9)(1 - 0.8) = 0.98. That is the law for two independent
  sites. One site is R1 (0.929). Which law applies to a given pair of compounds **needs a Fable pass**.

**Registered cases it would house (readings, with the product shape derived here).**

- *Case 9.* "G beta gamma raising a cyclase's Gs-stimulated activity, with no effect alone" (NI:31). 9.97 ruled
  "edges weighted by resting Gs activity, the linearisation of the conjunction at rest" (OD:217). The first-order term
  of (1 + y_Gs)(1 + c y_bg), with c the edge's slope at rest, is exactly such a linearisation. The product also gives
  "no effect alone": when y_Gs = -1 the factor (1 + c y_bg) multiplies 0.
- *Case 2.* "scaling the endogenous ligand's state rather than adding to it" (NI:24); "A pure PAM does nothing without
  its orthosteric ligand: a product, not a sum" (SS:368).
- *Case 3* (all-members complexes) is not the same operator. SS:369 says "An all-members complex is a minimum". A
  product and a minimum both give a complete loss when one member is lost, and they differ elsewhere. Which applies
  **needs a Fable pass**.

### 2.2 P2. Sum over parallel routes of products of required factors

**(a) Form (derived here).** 1 + y_v = sum_r pi_r prod_{i in r} (1 + f_{e_i}(x_i)), with pi_r the route's share of
the flux at rest and sum_r pi_r = 1.

- *The decided design is the special case.* With one factor per route, P2 is sum_r pi_r f_{e_r}(x_r), the decided sum
  of edge maps with weights pi_r. Checked over 1000 random states: largest difference 3.3e-16 (M8).
- *A product over groups of sums is the other common shape.* An example is isoforms of one enzyme sharing a substrate
  constant: 1 + y_v = (sum_r pi_r (1 + y_E_r)) (1 + f_e(x_S)). With shares 0.7 and 0.3, y_E = (-1.0, +0.2), e_S = 0.6
  and x_S = +0.8 it gives -0.5091, equal to the route sum (M8).

**(b) Where the shares come from.** At rest dy_v/dx_i = pi_{r(i)} e_i, so the decided weight of edge i is
W_i = pi_{r(i)} e_i (M3: P2's Jacobian is share x e, (0.56, 0.35, 0.09)). That is SS:345's "an elasticity times a flux
share". So **the route shares are the existing edge weights**: pi = W/e, or w in this report's notation. For
`catalyzed_by` edges (e = 1) the weight is the isoform's flux share. As built that weight is 1/k ("losing one of k
catalysts removes 1/k of the input", LRE:56); physiological weights are option O4, still open (report.md:527).

**What else it needs, by reading.**

- *Grouping by relation type* (for example, `catalyzed_by` edges summed, then multiplied by the `substrate_of`
  factors) is a categorical shared over the graph: **meets (i) and (ii)**.
- *Routes that are not relation-type groups* (two pathways each with its own required factors, alternative complexes)
  need route membership, which is per-edge structure. That **fails (ii)**. It meets (i) if the membership is read
  from sources and not fitted. The other way is to make each route a node of the graph, a P1 node whose output the
  convergence node sums. That is a change to the graph build, not a parameter.
- *Isoform-specific substrate constants* need an e per (isoform, substrate, reaction) triple. With isoform constants
  e = (0.6, 0.2), the routes give -0.6049. Factoring with one share-weighted e gives -0.5424 (M8). The graph has one
  `substrate_of` edge per (metabolite, reaction), so the triple is not held: **fails (ii), meets (i)** if sourced.
  Splitting the reaction into one node per isoform would hold each constant on an edge.

**(c) Near rest.** The same Jacobian as the decided sum. The second order is sum_r pi_r sum_{i<j in r} e_i e_j x_i x_j:
the cross term appears only within a route (M3: H[0,1] = 0.28 = 0.7 x 0.8 x 0.5, H[0,2] = 0).

**(d) The examples.** As P1 within a route. A complete loss of one isoform of share pi removes pi of the rate, and a
complete loss of all removes all of it.

### 2.3 R1. Shared denominator: competition at one site

**(a) Form (derived here).**

- *One ligand A among ligands j at one site.* Let a_j = c_j0/K_j, theta_j = a_j/(1 + sum_k a_k) be each ligand's
  resting occupancy, and x_j each concentration's fractional change. Then
  1 + y_A = theta_A/theta_A0 = (1 + x_A)/(1 + sum_j theta_j x_j).
- *General form.* y = sum_j W_j x_j / (1 + sum_j s_j x_j), with W_A = 1 - theta_A, W_j = -theta_j for the others, and
  s_j = theta_j for all.
- *It is built from the per-edge maps.* With one input moving it reduces to W x/(1 + s x), which is the edge's own
  map w f_e(x) with e = 1 - s. For A, e_A = 1 - theta_A and w_A = 1. For a competitor j, e_j = 1 - theta_j and
  w_j = -theta_j/(1 - theta_j). So R1 is the node that puts the in-edges' denominators together:
  **y = sum_j W_j x_j / (1 + sum_j s_j x_j), using only each edge's (W, s) = (w e, 1 - e)**.
- *Competitive inhibition is the same form.* For v = Vmax S/(K(1 + I/Ki) + S), the ratio v/v0 - 1 equals
  ((1 - theta_S) x_S - theta_I x_I)/(1 + theta_S x_S + theta_I x_I), with theta_S and theta_I the enzyme's resting
  fractions bound to S and to I. Checked over 2000 random cases: largest error 8.9e-15 (M7).
- *A [compound] absent at rest.* It has no fractional change, since its rest is 0. Its term enters the denominator as
  (1 - theta_L0) a_c, with a_c = theta_c/(1 - theta_c) recovered from the occupancy the input already carries, "C /
  (C + Kd)" (PR:2488). So 1 + y_L = (1 + x_L)/(1 + theta_L0 x_L + (1 - theta_L0) sum_c a_c).

**(b) What it needs.** Each edge's (W, s), that is its decided weight and its e, and for a [compound] its input
occupancy. Nothing else: **meets (i) and (ii)**. Three conditions, derived here:

- *The edges' e must be the joint slopes at rest*, each ligand's slope in the presence of the others at their resting
  levels. 9.81 (2)'s K/(K + S0) is the slope of a ligand alone. With S0 = K and an inhibitor at I0 = 2 Ki, the joint
  slope is 1 - theta_S = 0.75 and the slope alone is 0.50 (M7). This is a sourcing rule for the Fable pass that
  compiles 9.81 (3)'s list. Which ligands share a site **needs a Fable pass**.
- *sum_j s_j <= 1 over the edges at one site.* The shares are occupancies, and together they cannot exceed the bound
  fraction. A shared per-relation-type fallback can break this: three edges at e = 0.5 give sum s = 1.5, and two of
  them at -1 give a denominator of 0 (M13). With fallbacks the shares need a rule, and that rule is the owner's.
- *The operator is chosen per node kind*: "a receptor or enzyme site: shared denominator over its ligand edges". Edges
  that bind elsewhere (allosteric) are told apart by their action type, if the edge's relation or mechanism row holds
  one. NI:24 records "357 entry rows at +0.5, 19 at -0.5" for modulators and partial agonists, so some action
  information is already per edge. Whether it is enough **needs a Fable pass**.

**(c) Near rest.** The Jacobian is W_j, the same as the sum of the same edge maps. The second-order difference is
-sum_{j != k} W_j s_k x_j x_k: in M3 the Hessian difference matches -(W_i s_j + W_j s_i) entry by entry (0.20, -0.48,
0.01), with 0 on the diagonal.

**(d) The examples.**

- *S18 (M7).* Occupancies alone of 0.9 and 0.8 carry affinity ratios 9 and 4.
  - Total occupancy by the two compounds at one site: R1 gives 0.9286, as the prior S18's joint occupancy. Summed it
    is 1.70; as independent sites, 0.98.
  - Against an endogenous agonist at resting occupancy 0.5, its occupancy changes by -0.8667, exact and R1 alike. The
    decided sum of inputs is -1.70, held at the floor of -1. At resting occupancy 0.2: -0.9123 and -0.9123 against
    -1.70.
- *S1.* Not this law. R1 with an e = 1 enzyme edge (s = 0) gives 0 for both cases (M4).

### 2.4 R2. Conductance-weighted average

**(a) Form (derived here).** V = sum_k g_k (1 + x_k) E_k / sum_k g_k (1 + x_k). Then
V - V0 = sum_k W_k x_k / (1 + sum_k s_k x_k), with s_k = g_k/g_total and W_k = s_k (E_k - V0): the same algebraic form
as R1.

- *W_k is the decided weight*, row 9.112's ruled "g_i |E_i - V_rest| / g_total" with its sign (OD:232).
- *s_k is the edge's curvature share*, 1 - e_k, where e_k is the per-edge Michaelis-Menten constant that the prior
  report found reproduces every single-channel block exactly (B1, report.md:303-313).
- *It needs no V0 and no E_k apart from those two numbers.*

**(b) What it needs.** Nothing beyond each edge's (W, e): **meets (i) and (ii)**.

- *A conductance outside the graph* (a leak that is no edge) needs nothing: it never moves, so it drops out of both
  sums. With only channels 0 and 1 as edges, the sum of s over the edges is 0.929, and a change of (-0.7, +1.5) gives
  61.6149 mV, exact and R2 alike (M6).
- *Blocking every conductance at once* (sum of s over the moved edges equal to 1, all at -1) makes the denominator 0.
  The potential is then undefined in the law itself.
- *What R2 does not add.* The terms that row 9.112 says are missing — "the pump's own current", the cross-ion shift,
  volume and calcium (report.md:233-235) — are still missing. R2 makes the conductance part exact and nothing more.

**(c) Near rest.** As R1.

**(d) S3 (M6).** Test conductances (1, 0.3, 0.1) and reversal potentials (-90, 50, -70) mV give V0 = -58.571 mV,
W = (-22.449, 23.265, -0.816) mV and e = (0.2857, 0.7857, 0.9286).

| Case | Exact | R2 | Sum of exact edge maps | Linearised row |
| --- | --- | --- | --- | --- |
| Channel 0 fully blocked, channel 1 half blocked | 60.57 mV | 60.57 mV | 65.54 mV | 10.82 mV |
| 20000 random changes in [-1, 3]^3, largest error | - | 1.6e-13 mV | 60.39 mV | - |

The 60.57, 65.54 and 10.82 mV reproduce the prior S3.

### 2.5 R3. A pool's balance

A metabolite pool M with production p (fractional change y_p) and consumers c (resting shares pi_c, enzymes y_E_c,
elasticities e_c to M). Each consumer's flux is (1 + y_E_c)(1 + f_{e_c}(y_M)), the P1 form. The steady state is the
balance

    sum_c pi_c (1 + y_E_c) (1 + f_{e_c}(y_M)) = 1 + y_p.

**(a) The decided additive pool node.** The round gives y_M = a y_p - d y_v, a weighted sum of the production message
and the depletion message (the derived `depletes_substrate` edge, LRE:51-53). With one consumer and linear edges,
y_v = y_E + e y_M, so y_M = (a y_p - d y_E)/(1 + d e).

- *Linearised, the balance gives y_M = (y_p - y_E)/e.* The consumer term would need d/(1 + d e) = 1/e, which is
  0 = 1. **No finite depletion weight gives it** (derived here). It is approached as d goes to infinity with a = d,
  which is a proportional controller turning into an integrator (M9).
- *Numbers (M9), y_p = +0.2, y_E = 0, e = 0.5.* The exact balance gives +0.5000 and the linearised balance +0.4000.
  The decided pool gives 0.1333, 0.3333 and 0.3922 at a = d = 1, 10 and 100.
- *Numbers (M9), y_p = 0, y_E = -0.3, e = 0.5.* Exact +1.5000, linearised +0.6000, decided 0.2000 at a = d = 1.

**(b) The balance as a fixed point.**

- *One consumer* has a closed form: y_M = f_e^{-1}((1 + y_p)/(1 + y_E) - 1), with f_e^{-1}(t) = t/(e - (1 - e) t)
  (M9 matches the root to the printed digits). This is "the consumer law's inverse" the prior report listed
  (report.md:547). It reads the consumer's enzyme, two edges away, so as a node function it needs the consuming
  reaction's other factors. In P1 that is the reaction's product with the M factor left out, a quantity the graph has
  no edge for.
- *Several consumers* have no closed form, and the balance is implicit. Its natural fixed-point form is a
  **log-integrator**:

      z_M <- z_M + log(1 + y_p) - log C(z_M),   z = log(1 + y),   C = consumption.

  - Derived here: dz_new/dz_M = 1 - eps_bar, where eps_bar is the consumption-weighted mean of the consumers'
    log-elasticities, each in (0, 1] (section 3.1). So the slope lies in [0, 1): the update contracts in the pool's
    own coordinate wherever the state is.
  - M9, two consumers with shares 0.6 and 0.4: it converged in 37, 49 and 50 rounds, at rates 0.47 and 0.56.
  - With production falling to -0.95 (balance -0.991) it converged in 14 rounds. The additive integrator
    y <- y + (1 + y_p) - C(y) left the domain (y <= -1) at round 2.
  - At y = -0.99 with e = 0.05 the additive update's slope is -3.73, which is 9.81 (2)'s falling branch again. The
    log update's slope there is 0.146 (M9).
  - The step size 1 is a solver constant and never moves the fixed point, like the damping that "never moves the fixed
    point" (PR:4125-4126).

**What (b) needs.**

- *Per edge*: the consumers' shares and e's. The depletion edge already "takes the substrate edge's" weight
  (LRE:1189-1190), and the substrate edge holds e. No new per-edge quantity: **meets (i) and (ii)**.
- *The node reads its own state.* The round has no diagonal: the graph build skips self-loops,
  `override_counts["self_loops_skipped"] += 1` (BPG:437-438), and the prior S15 used a two-node device for the same
  reason (report.md:341-342). So R3 needs either a node-level operator that reads its own state (a node kind, not an
  edge) or the two-node device. Either is an amendment to the round's form. The integrator half of B3, which the owner
  accepted on 9 December, already asks for this.

**Existence (derived here).**

- *The balance has a root only while production is below the consumers' capacity*,
  sum_c pi_c (1 + y_E_c)/(1 - e_c). A consumer with e = 1 never saturates, and its capacity is unbounded.
- *A complete loss of the sole consumer* gives capacity 0 and no steady state: the pool rises without bound (M9).
- *A lost consumer of share 0.8* leaves the other with share 0.2. At e = 0.5 its capacity is 0.40, which is below
  production, so there is no steady state. At e = 0.9 the capacity is 2.00, and the pool settles at y = +8.0000 (M9).
- *Two cases at exactly capacity* (y_E = -0.5, e = 0.5; y_E = -0.3, e = 0.3 with y_p = +0.2) have no finite steady
  state (M9).
- So an exact balance brings a new kind of non-settling: a pool whose remaining sinks saturate. The decided pool node
  always returns a finite value (0.3333 and 0.3846 in those two cases). Item 40 (4) already reads a level that does not
  settle ("read at the centre of its oscillation, flagged", PR:4160-4161). A pool that grows without bound has no
  centre, so it would need its own rule. Which pools have a sink that never saturates (excretion, diffusion), and so
  always settle, **needs a Fable pass**.

**Relation to S2.** The prior S2's "exact y_S = d" is the linear-depletion reading (report.md:129-131). Under an exact
balance, a substrate whose sole consumer is lost has no steady state at all.

**A side result (M18).** A conserved pair A <-> B, the prior report's A13, is a shared-denominator node in the two
reactions' capacities:

- 1 + y_A = (1 + y_r)/(1 + a y_r + b y_f), with a and b the resting shares, exact in every case checked;
- at a = 0.2 with the forward capacity lost it gives +4.0000, the prior report's exact value (report.md:292);
- it needs the reactions' capacities as inputs, which are again products with one factor left out, so it shares R3's
  requirement.

### 2.6 G. A learned operator, shared per relation type or node kind

**(a) Two forms (derived here).**

- *The mixture* y_lambda = (1 - lambda) sum_i m_i + lambda (prod_i (1 + m_i) - 1), with m_i = w_i f_{e_i}(x_i).
- *A generalised mean of the factors*, 1 + y_p = (sum_i pi_i (1 + m_i)^p)^(1/p), with shares pi_i.
  - Its second order is (p - 1)/2 times the share-weighted variance of the messages. M18 checks this: the remainder
    after the second-order term scales as t^3.
  - Its limit p -> 0 is the share-weighted geometric mean prod (1 + m_i)^pi_i. That is not the required-factor product
    (0.1026 against 0.1760 for m = (0.4, -0.3, 0.2); M18), so the generalised-mean family does not contain P1.
- *What the code holds.* LRE has a related device over messages: "power_mean ... with a learned exponent per node
  type" (LRE:195-196). "The mixture is not in the registered model" (NI:78).

**(b) Readings.** A lambda or p shared per relation type or node kind is a learned parameter, but not a per-edge one.
It **meets (i) and (ii)** formally. It adds learned parameters, though, and a lambda strictly between 0 and 1 is a
blend of two laws. Whether any physiology has such a blend **needs a Fable pass**. Under CLAUDE.md's rule, "The version
closest to physiology is used", a fitted blend would need the stated justification.

**(c) Near rest.** The same Jacobian for every lambda. The cross term is lambda e_i e_j (M3: H[0,1] = 0, 0.20 and 0.40
at lambda = 0, 0.5 and 1).

**(d) Identification (M16).** Lambda acts only through the cross term m_1 m_2.

- *It needs a perturbation that moves two inputs of one node at once.* With only one input moving, the Fisher
  information is 0 and the standard error infinite.
- *Standard error of lambda from 500 perturbations, planted lambda = 1:*

  | Perturbations | Continuous readout (noise 0.05) | Binary label, head known | Binary label, head learned |
  | --- | --- | --- | --- |
  | Small, U(-0.1, 0.1) | 0.647 | 9.77 | 10 |
  | Moderate, U(-0.5, 0.5) | 0.028 | 0.529 | 0.591 |
  | Large, U(-1, 2) | 0.0023 | 0.109 | 0.140 |

- *So a binary present/absent label carries next to nothing about lambda* at small and moderate sizes. At moderate
  sizes it cannot tell the sum (0) from the product (1).
- *H1 reads only the ranking* (report.md:571-572). Moving lambda from 0 to 1 reorders 3.6 per cent of pairs of
  perturbations at moderate sizes and 0.8 per cent at small sizes (M16).
- *The data that would identify lambda* are large or combined perturbations with a continuous readout of a node whose
  two inputs both move. Of the checks on disk, the laboratory readout is "built, off" (report.md:639).

## 3. Existence, uniqueness and contraction (e)

### 3.1 Logarithmic coordinates

**The claim, derived here.** With z = log(1 + y), the factor 1 + f_e(x) = (1 + x)/(1 + (1 - e) x) becomes
phi(z) = z - log(e + (1 - e) e^z). Its slope is

    d log(1 + f)/d log(1 + x) = e/(1 + (1 - e) x).

- *Range.* 1 + (1 - e) x lies in (e, infinity) for x > -1. So the slope lies in (0, 1]. It is e at rest, it tends to
  1 as x tends to -1 (it equals 1 everywhere when e = 1), and it tends to 0 as x tends to infinity.
- *Checked (M1).* Against finite differences the largest error is 7.9e-5 over e from 0.02 to 1 and x from -1 + 1e-6
  to 50. The slopes found lie in [0.0004, 1.000000]. phi is concave: its largest second difference is -2.4e-9.
- *Near complete loss*, phi(z) - z tends to -log e (2.2996 against 2.3026 at z = -8, e = 0.1). There the factor is
  (1 + x)/e, a pure scaling.

**The falling-branch slope of 9.81 (2) disappears in these coordinates.** In linear coordinates
f'(x) = e/(1 + (1 - e) x)^2 rises to 1/e at x = -1: 14.925 at 9.81's illustrative e = 0.067, and 2 at e = 0.5 (M1).
In log coordinates the slope at x = -1 is 1.

The other operators have bounded log-slopes too (derived here):

- *An inhibitory factor* 1/(1 + theta x) has log-slope -theta (1 + x)/(1 + theta x), in (-1, 0]. Checked to 6.0e-10;
  the largest magnitude on the grid is 0.9994 (M19).
- *A decided sum node* whose weights are non-negative shares summing to 1, with no additive input, has a log-row sum
  that is a flux-weighted mean of log-elasticities, so at most 1. Proof: dz_v/dz_j = w_j (1 + f_j) eps_j/(1 + y_v),
  and sum_j w_j (1 + f_j) = 1 + y_v.
- *An additive loss input* u < 0 breaks this bound: the row sum becomes (1 + y_v - u)/(1 + y_v) times a mean, which is
  unbounded as y_v tends to -1. A seed entered as a factor does not have this problem.

### 3.2 Does this answer 9.81's review (ii)?

The review: "The 1-Lipschitz claim holds for pointwise maps and for a minimum over members and fails for a gain that
depends on another state ... a product of two states has no 1-Lipschitz bound, so uniqueness is no longer guaranteed"
(OD:201).

**Partly (derived here).**

- *Per factor, yes.* In log coordinates a product of Michaelis-Menten factors is a sum of pointwise maps, each
  1-Lipschitz (M1), which is the case the review says the claim holds for. So the bound per factor returns.
- *Not a contraction of the round.*
  - A node with k moving factors has log-row sum up to k in the max norm.
  - Each factor's supremum slope is 1, reached in the limit of complete loss, so a positive loop of factors has
    supremum loop gain 1, not below.
  - Every positive loop of required factors has a fixed point at complete collapse (3.3).
- *A sufficient condition that does hold (derived here).* If the entrywise bound B on the log-coordinate Jacobian over
  a region the round maps into itself has spectral radius below 1, there are positive weights d with B d <= rho' d,
  rho' < 1. The round is then a contraction in the weighted max norm max_i |v_i|/d_i, so it has one fixed point in
  that region. Example (M19): one Michaelis-Menten factor and two inhibitory factors (theta 0.5) in a ring give
  rho(B) = 0.63. The plain iteration from 30 random starts in [-10, 5]^3 ends at one point, y = (-0.2020, +0.3255,
  +0.1124), with a spread of 0.
- *The objection is overtaken in the registration itself.* "37f (5) removes the clamp and item 40 (5) admits several
  stable states and reads the branch continued from rest, and from the saturation commit on the solver does not assume
  uniqueness" (PR:4128-4130). The decided per-edge edges already have slopes up to 1/e. "Only stable roots enter a
  prediction, and several stable states combine by noisy-OR" (PR:3144). So uniqueness is no longer a property the
  decided design keeps, with or without products. What matters is which additional states products bring (3.3 and 3.4)
  and whether the registered rules read them. They do: same test, same search, same noisy-OR.

### 3.3 Single cycles of factors (derived here; M10)

Take a cycle of L product nodes, each with one factor from its predecessor (Michaelis-Menten, e_i < 1 for at least
one) and an input factor (1 + u_i).

- *At most one interior fixed point.* In log coordinates the composite map has slope prod phi_i' < 1.
- *It exists if and only if* prod(1 + u_i)/prod e_i > 1. As z tends to minus infinity, composite(z) - z tends to
  sum log(1 + u_i) - sum log e_i; as z tends to plus infinity it tends to minus infinity.
- *Complete collapse (all -1) is always a fixed point*, since a factor of 0 is passed on. In linear coordinates its
  loop gain is prod(1 + u_i)/prod e_i (each f'(-1) = 1/e).
- *So collapse is unstable exactly when the interior root exists*, and the cycle has exactly one stable state.

| e = (0.5, 0.5), inputs | Interior root y1 | Collapse loop gain | Collapse |
| --- | --- | --- | --- |
| u = (0, 0) | 0 (rest) | 4.00 | unstable |
| u = (-0.3, 0) | -0.4 | 2.80 | unstable |
| u = (-0.6, -0.6) | none | 0.64 | stable, and the only state |

**Collapse states are not new to products.** The decided per-edge sum has the same fixed point on a positive
unit-weight cycle, since f(-1) = -1, with loop gain 1/(e_a e_b) = 4 there, so it is unstable (M10). With products,
though, collapse is a fixed point of every loop of required factors, whatever the node's other inputs. In a sum, a
node with another input is not held at -1.

### 3.4 A counterexample: two stable states, with Michaelis-Menten factors and exponent 1 (M10)

Node 1 requires nodes 2 and 3, and each of them requires node 1 (all e = 0.5, no inputs):
1 + y1 = (1 + f(y2))(1 + f(y3)), 1 + y2 = 1 + f(y1), 1 + y3 = 1 + f(y1).

- *Rest is stable.* The round's Jacobian at rest has eigenvalues +0.7071, -0.7071 and 0. The continuous-time rates
  are -0.29, -1.71 and -1.
- *Collapse is stable.* The round's Jacobian at (-1, -1, -1) has 2 = 1/e below the diagonal and 0 in node 1's row,
  because each factor of node 1 is multiplied by the other, which is 0. All its eigenvalues are 0.
- *A third, unstable state* lies between them at y1 = -0.8889.
- *The flow* from (-0.5, -0.5, -0.5) or (-0.7, -0.7, -0.7) returns to rest; from (-0.95, -0.95, -0.95) it ends at
  collapse.
- *Ramping u2 from 0 to -0.95 and back to 0*, relaxed by the flow at each level, ends at collapse. That is a state
  only history reaches, the prior report's C4.
- *The same network with node 1 a share-weighted sum* (0.5, 0.5) of the same edge maps returns to rest from -0.95.
  There the collapse has loop gain 4 and is unstable.

So **uniqueness fails with products, even with Michaelis-Menten factors and exponent 1, and products bring one class
of stable state that the sum lacks: collapse of a loop in which a node requires two loop members.** The registered
machinery reads it as it reads any second stable state (PR:3144-3148). Whether the graph holds such loops (a quantity
needed, two ways, for its own making) **needs a Fable pass**.

### 3.5 Negative loops and mixed networks (M11)

**A single negative cycle has one fixed point (derived here).** The composite map is decreasing, so composite(y) - y
is strictly decreasing.

**Example: a reaction (P1) feeding a decided additive substrate pool**, y_v = (1 + y_E)(1 + f_e(y_S)) - 1 and
y_S = 0.3 - d y_v. The root is unique in each case below. The loop gain at the root is
-d (1 + y_E) e/(1 + (1 - e) y_S)^2.

| e, d, y_E | Loop gain at the root | Undamped round |
| --- | --- | --- |
| 0.5, 1.0, 0 | -0.41 | converges in 59 rounds |
| 0.9, 1.6, 0 | -1.405 | does not converge in 2000 rounds |
| 0.9, 1.6, -0.5 | -0.634 | converges in 119 rounds |
| 0.9, 1.6, -0.9 | -0.108 | converges in 26 rounds |

- *At loop gain -1.405 the fixed point is still stable in continuous time* (derived): the eigenvalues of J - I are
  -1 plus or minus 1.185i. The undamped round fails there. That is the solver question the decided design already has
  (prior O9, report.md:427-433), with Anderson mixing as the registered path.
- *A falling factor shrinks every loop through its node* by (1 + y_E). In the sum the loop keeps its gain whatever
  y_E does. This is how the product removes S2's attenuation: a lost enzyme cuts its own substrate loop.

### 3.6 Existence (derived here)

**A sufficient condition.** Inputs are bounded, and every node on a cycle has bounded in-messages: Michaelis-Menten
factors with e < 1, inhibitory factors, or ratio nodes. The round then maps a box [-1, B]^n into itself for B large
enough, and a fixed point exists by Brouwer's theorem. The floor domain [-1, infinity) is kept by products of
non-negative factors (section 5).

**Where existence fails.**

- *A positive loop through nodes with no ceiling and loop slope above 1*, the prior B7.
- *A pool whose production exceeds its remaining consumers' capacity* (R3; M9). This one is new with an exact balance.
- *A loop of required factors where the input factors drive the loop below its threshold* does not fail: the state
  goes to collapse, which is a fixed point (3.3).

## 4. Gradients (f)

**A factor at 0.** d(prod_j a_j)/d a_i = prod_{j != i} a_j.

- With one factor at 0 (a complete loss), every other factor's gradient is 0, and the lost factor's own gradient is
  the product of the others (M12: (0.52, 0, 0) for factors (0, 1.3, 0.4)). With two factors at 0, all gradients are 0.
- So a shared parameter on any other in-edge of that node (a fallback e, a gain) gets no gradient from that
  perturbation at that node. It does get gradient from other perturbations.
- Derived here: this zero is the rate law's own statement that, with the enzyme gone, the substrate does not matter.
  It is not the dead gradient of a clamp that 37g warned of ("vanishing better than dead gradients", PR:3172). Whether
  the law holds at a given node **needs a Fable pass**.
- An example (M12): a P1 node with the enzyme lost (x_E = -1, e = 1) and the substrate +0.5 (e = 0.5) gives y = -1.0
  and dy/dx = (1.2, 0).

**log(0).** In log coordinates a complete loss is z = minus infinity.

- Computing the product as exp(sum log) gives nan for the lost factor's gradient (M12).
- So log coordinates are for analysis (section 3) and are not used in computation. The round computes 1 + y as a
  product of non-negative numbers in float64, as item 42 (2) already requires ("The solve runs in float64, forward and
  backward", PR:4135). The backward pass uses leave-one-out products, not the product divided by the factor.
- `torch.prod`'s backward in the installed torch 2.15 returns the leave-one-out values exactly with one zero factor,
  and zeros with two (M12). That is engineering, read from the library's behaviour, not from its documentation.

**Other singular points (derived here).**

- *The R-forms' denominator* 1 + sum s_j x_j reaches 0 only when the shares at one node sum to 1 and every input with
  a share is at -1. For R1 that would need sum theta = 1 (no free receptor at rest), which cannot happen. For R2 it
  means every conductance blocked. For a fallback e that breaks sum s <= 1 it can occur (M13), so the guard is the rule
  in 2.3.
- *The R3 log-integrator* needs consumption C > 0. C = 0 is the no-steady-state case of 2.5, which has to be detected
  and not differentiated.

**Implicit differentiation.** The adjoint "w = g + J^T w" (PR:4140) needs only J at the fixed point. For P1 and R
nodes J is finite at every admissible state: f'(-1) = 1/e is finite, and the products of other factors are bounded by
the ceilings. Near a fold the adjoint is ill-conditioned, as in the decided design.

## 5. The floor, headroom and integrators (g)

### 5.1 The floor at -1

**Products of non-negative factors keep y >= -1 automatically (derived here).**

- Each factor (1 + x)/(1 + (1 - e) x) is non-negative for x >= -1, since its denominator is at least e. An
  inhibitory factor 1/(1 + theta x) is positive.
- Checked: the smallest y over 100000 random P1 states is -0.9997 (M13).
- R1 also keeps it: the smallest over 100000 states is -1.000 (M13). R2 is in mV and is bounded by the smallest and
  largest E_k; 37f leaves "the two-sided bound on `VM_c`" to be computed from the built edges (PR:3151-3152).
- P2 with non-negative shares keeps it. An inhibitor written as a factor, or as w f_e with w = -theta/(1 - theta),
  stays at or above 0 on its own (0.0385 at x = 50, theta = 0.5; M13).

**The floor binds only in additive groups with negative weights.** The case that matters is a reversible reaction's
net-flux group (forward minus reverse, `product_opposes`, "runs in reverse against its baseline", LRE:127-139). With forward 2 and reverse 1 at rest, the
substrate at -50 per cent and the product at +100 per cent give -2.00 (M13): the net flux reverses. So under P1 the
floor at -1 is what forbids reversal, the prior report's A3 and section 5 item 5 (report.md:722-723), and nothing else
in P1 needs it. If the floor were dropped on reaction nodes only, reversal would be represented by the product. That is
the owner's ruling to make.

### 5.2 Headroom when saturation is per edge

**Derived here; M14.**

- *A single Michaelis-Menten edge* has ceiling f(infinity) = e/(1 - e) = K/S0. A sourced headroom H on a node fed by
  that one edge gives e = H/(1 + H), the prior K1. Checked at H = 0.5, 2 and 9: e = 0.333, 0.667 and 0.9, with
  ceilings 0.5, 2 and 9.
- *A P1 node's ceiling* is prod 1/(1 - e_i) - 1, the factors' ceilings multiplied. With e = (0.5, 0.75) it is 7.00,
  where the sum of the same edge maps tops out at 4.00.
- *An R1 node's ceiling* is 1/theta - 1 for the agonist: 4.00 at resting occupancy 0.2.

**So under per-edge saturation a node's sourced headroom ("a sourced upward headroom per node", 37f (3), PR:3134) is
no longer a separate bend.** It is a constraint on the in-edges' constants:

- *One saturable in-edge*: the headroom sets that edge's e. That is a per-edge value the node already supplies, so it
  meets (ii).
- *A multiplying node with several saturable factors*: the headroom fixes the product of the factor ceilings, not
  how it splits among them. The split needs each edge's constants (9.81 (3)'s K and S0). Where only the node's headroom
  is sourced, a rule is needed, for example that the ceiling goes to the edge with the binding step and the others stay
  linear. That rule is a shared categorical and meets both readings; it is the owner's to set.
- *37f (4)'s learned per-relation-type fallback* becomes a fallback e per relation type. It is learned and shared, so
  it meets (i) and (ii).
- *The populations sourced as unbounded* ("none where no ceiling exists", PR:3136) keep e = 1 on the edge.
- Whether a node's measured maximum is the product of its inputs' ceilings, or a ceiling of the node's own capacity,
  **needs a Fable pass**.

### 5.3 Integrator nodes (the accepted half of B3; S15)

**Reproduced (M15).** The additive two-node integrator of S15 at loop gain 1 gives x = 0 at u = 0.3 and at u = -0.5.
At gain 0.98 it gives x = 0.0059 and -0.0098.

**Where saturation may sit.**

- *A Michaelis-Menten map on the integrator's own path* (z and w), e = 0.9, leaves x = 0.0623 at u = 0.3. This
  reproduces the prior 0.062, and is what the owner's "no saturation at integrator nodes" excludes.
- *A Michaelis-Menten map on the sensor edge x -> z only* keeps x = 0.00000 (M15). Derived here: the integrator's fixed
  point requires its input message to be 0, and f(x) = 0 only at x = 0. So **per-edge saturation and exact adaptation
  are compatible as long as no map sits on the integrator's gain-1 path**.

**A multiplicative integrator is exact too.** The controlled node is 1 + y_x = (1 + u)/(1 + y_z), with z integrating
log(1 + y_x). This is R3's log-integrator. It gives y_x within 1e-15 of 0 at u = -0.5, 0.3, 2.0 and -0.99, with
y_z = u (M15).

- At u = -1 it has no fixed point: 1 + y_x = 0 for every z, so a complete loss of a multiplicative input cannot be
  adapted away. The additive form adapts it with z = -1, exactly at the floor.
- Which form a given adapting system follows **needs a Fable pass**. This is the prior report's open item, whether an
  integrator must cross the floor (report.md:349).
- *Both forms need the node to read its own state.* With self-loops skipped (BPG:437-438) that is the two-node device
  or a node-level operator (2.5).

**Gains.** "a gain range that includes one" (report.md:345-348) is still needed for the additive integrator. For the
log-integrator the gain 1 is the step size of 2.5, a solver constant that never moves the fixed point.

**R3 is the same object.** An exact pool balance is an integrator of production minus consumption. So the owner's
acceptance of unsaturated integrator nodes covers the node kind R3 needs.

## 6. Summary table

Readings: (i) no new learned per-edge parameter; (ii) no new per-edge quantity of any kind. "Same at rest" means the
same Jacobian at rest as the decided sum of the same edge maps, so S0 and the stability test at rest are unchanged.

| Candidate | Exact law it is (derived here) | Uses per edge | (i) | (ii) | Second-order difference from the sum | S1 | S2 | S3 | S18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Decided sum of edge maps | parallel routes, one factor each (P2 special case) | w, e | - | - | - | 0 (exact -0.25) | -0.5647 at e = d = 0.9 (exact -1) | 65.54 (exact 60.57) | 1.70 (exact 0.929) |
| P1 product, exponent 1 | v = k E prod S_i/(K_i + S_i), normalised (M2) | e | yes | yes | + sum e_i e_j x_i x_j | **-0.25 exact** | **-1 exact**, with the seed as a factor | n/a (mV) | 0.98 (independent sites) |
| P1 with a stoichiometric exponent | mass action in S^n | e, n | yes | **no** (n not on edges today) | as P1, plus n | - | - | - | - |
| P2 sum of route products | parallel isoforms or pathways | w (= route share x e), e | yes | yes if routes are relation-type groups or graph nodes; **no** for route membership or isoform-specific constants | pi_r sum e_i e_j x_i x_j within a route | as P1 | as P1 | n/a | - |
| R1 shared denominator | one-site competition; competitive inhibition (M7) | W, s = 1 - e (joint slopes) | yes | yes | - sum (W_i s_j + W_j s_i) x_i x_j | 0 (wrong law) | not this law | - | **0.929 exact** |
| R2 shared denominator, mV | parallel-conductance potential (M6) | W (9.112's weight), s = 1 - e | yes | yes | as R1 | - | - | **60.57 exact** | - |
| R3 balance (log-integrator) | production = consumption with MM consumers (M9) | consumer w, e | yes | yes; needs the node to read its own state (no self-loop in S) | same at rest; differs where consumers saturate | - | the pool has no steady state if its sole consumer is lost | - | - |
| G learned lambda or p | a blend; no single law | w, e | yes | yes (adds shared learned parameters) | lambda sum e_i e_j x_i x_j | -0.125 at lambda = 0.5 | between | between | between |

**No candidate is exact for every example**, because each is exact for its own law and wrong for the others (M4: on
S1 the shared denominator gives 0 where the product gives -0.25). So the operator has to be chosen node kind by node
kind, from the mechanism. That choice is physiology. It is a shared categorical, so it adds nothing per edge, but it
**needs a Fable pass**.

## 7. Needs a Fable pass

None of these is answered here.

1. **Which node kinds multiply, divide or balance, and over which relations.** Reaction nodes (enzyme times substrate
   terms; reversible net flux), receptor and enzyme sites (one site, or independent sites), the membrane potential, and
   metabolite pools (balance) (2.1 to 2.5).
2. **Whether `catalyzed_by` edges into one reaction are parallel isoforms sharing substrate constants**, or need
   isoform-specific constants or split reactions (2.2).
3. **Which ligands share a site**, and the joint resting occupancies that set each edge's e there (2.3). Whether the
   edge's action type tells allosteric from orthosteric binding.
4. **Whether any rate in the graph depends on a power of a substrate** (a stoichiometric exponent; 2.1).
5. **Which pools have a sink that never saturates**, so that an exact balance always settles (2.5).
6. **Whether the graph holds loops in which a node requires two loop members**, where products make collapse a stable
   state (3.4).
7. **How a node's measured maximum relates to its inputs' ceilings** (5.2).
8. **Whether a given adapting system divides (multiplicative integrator) or subtracts (additive)**, and so whether a
   complete loss of its input can be adapted away (5.3).
9. **All-members complexes**: a product of member factors or a minimum (2.1, case 3).
10. **The literature on these forms**, for a Fable pass to read; not read here: metabolic control analysis and
    biochemical systems theory (power-law and generalised mass-action forms), and the general rate laws with shared
    denominators.

## 8. For the owner

These are decisions only the owner can make. None is ruled here.

1. **Whether to amend item 42 (1)'s round and 37f to allow non-sum node operators**, chosen per node kind and
   relation type from the mechanism, not learned and not per edge. The candidates that need nothing new per edge are
   P1 (exponent 1), R1, R2 and R3; P2 also qualifies where routes are relation-type groups or graph nodes.
2. **Whether the seed enters as a factor of its node** (1 + u) rather than as "+ u" (PR:4123). This gives an exact
   complete loss with no new number (2.1; M5).
3. **Whether "must be odd" in 9.81 (OD:201) binds an operator with no sign bias** (section 1).
4. **What a pool with no steady state is read as** (2.5): item 40 (4)'s oscillation rule has no centre for a pool that
   grows without bound.
5. **A rule for unsourced e at shared-denominator nodes**, so that the shares at one site sum to at most 1 (2.3; M13),
   and a rule for splitting a node's sourced headroom across several saturable factors (5.2).
6. **Whether the floor at -1 stays on reaction nodes.** Under P1 it is the only thing that forbids net-flux reversal
   (5.1, prior A3).
7. **Whether a node may read its own state** (a node-level operator, or the two-node device), which R3 and the accepted
   integrators both need, given that self-loops are skipped (BPG:437-438).
8. **Whether a learned blend (G) is wanted at all.** It meets both readings, but binary labels barely identify it
   (M16), and CLAUDE.md's rule would need a justification for a fitted blend over a mechanistic choice.
