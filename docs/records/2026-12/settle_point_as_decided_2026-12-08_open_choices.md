# The as-decided settle point: the design choices the registration leaves open, and what each option can represent

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The design choices the as-decided registration leaves open (C1 to C19), and what each option can
> represent. One of six passes of the session's analysis of the as-decided settle point (8 December 2026); the filing
> note of `settle_point_as_decided_2026-12-08.md` (the synthesis) says what the six are, what the owner said, and where
> each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 27).
>
> **Independent checks.** `settle_point_as_decided_2026-12-08.check.md` (adversarial, Opus 5.5) held 15 of the 19
> choices and partly held 4, and found that this report's "not structural" headline does not hold against the registered
> text: many of its "closest in form" options are additions that would need an amendment, not options the registration
> leaves open. `settle_point_as_decided_2026-12-08.check_completeness.md` found eleven of its entries restate a
> departure of `settle_point_as_decided_2026-12-08_departures.md`. The body is not corrected for them; the synthesis
> keeps what survived.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, `settle_point_decided_1208/`, "this
> folder") name its working copy, which is not kept; the filing note of `settle_point_as_decided_2026-12-08.md` gives
> the filed name of each, and its scripts and outputs are under `settle_point_as_decided_2026-12-08/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at `666599cc` (on
> `main`). Several of its scripts name the session's worktree or scratch folder by absolute path; to run one again,
> point those paths at a checkout of the commit read and at the work folder.

Written 8 December 2026 on Opus 5.5, not Fable. This is a reading of the repository and mathematics derived here. It is
not research: no literature was searched or read, and nothing physiological is asserted. Every statement is a reading
(path:line with a short quotation), a derivation marked "derived here", or an item marked "needs a Fable pass". Numbers
are checked with numpy/scipy by four scripts beside this report, with their outputs in the matching `.out` files. The
check labels are:

- K1 to K13, K3b and K5b in `open_choices_checks.py`;
- D1 to D4 in `open_choices_checks2.py`;
- E1 to E5 in `open_choices_checks3.py`;
- the consumer balance in `open_choices_checks4.py`.

C1 to C19 name the choices, not checks. All values are test values and model nothing physiological.

Worktree read: `/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208` at HEAD `666599cc`;
`git status` was empty. Abbreviations: `PR` `docs/preregistration.md`; `OD` `docs/open_decisions.md`; `SS`
`docs/study_sheet.md`; `LRE` `mechanistic_pathway_learning/models/linear_response_encoder.py`; `ER`
`mechanistic_pathway_learning/models/exposure_ramp.py`; `NI` `docs/nonlinearity_inventory.md`.

## 0. Scope, as the owner set it

- **Excluded** ("ignore the gain per relation issue that's not what I mean"): one gain per relation, and every argument
  from counting parameters or dimensions. Nothing below argues from either. Where an option touches what an edge's
  weight *means* (9.81's Level 1), it is treated as a question of functional form only.
- **Only the as-decided design** ("I'm talking about the as-decided one"): amendment items 37f, 37g, 37h, 37k, 40 and
  42 (`PR:3125-3165`, `3167-3204`, `3206-3248`, `3355-3397`, `3989-4073`, `4112-4176`), rows 9.81, 9.112, 9.118,
  9.138, 9.153, 9.157 and 9.158 (`OD:201`, `232`, `238`, `259`, `263`, `267`, `268`), and the study sheet's as-decided
  passages (`SS:26`, `36`, `56`, `62`, `76`, `176`, `217-221`, `244`, `256`, `337`, `363-374`, `378`). The built encoder
  is mentioned only where the decided text defines itself against it.
- **The criterion** ("a better fit to the true physiology is what's needed for the task"): item 38 registers the claim
  as held-out ranking, "the registered model ranks the labelled perturbation-symptom pairs above the unlabelled ones"
  (`PR:3587-3589`). The owner's point is that the task needs a settle point closer to the physiology, and ranking can
  pass without that. So each choice below is judged by what its options can *represent*, and the schema field on
  fitting to held-out labels is answered only as a side note.
- **"Perfect graph and perfect parameters"**: every node and edge right and every free parameter at the value that best
  matches the physiology within the decided form, including the open choices unless one is fixed.

### 0.1 Withdrawn claims of the earlier passes, not repeated here

From `settle_point_1208/refute_evidence.md` (5): unit-dependent amplification *in the built model*; the integrator's
"non-isolated roots" (integral feedback in a loop has an isolated root, 2.6 there); the scalar averaging examples of
(g1) and (h); (b3)'s sign evidence; "no OD row" for equal rates (OD:263 holds it). One point carries over with care:
amplification and the floor become meaningful in the decided design only because the floor and headroom fix the unit,
and only under the fractional reading, which is itself open (choice C10 below).

## 1. The decided update, written as a template (derived here)

No registered text writes the decided update as one equation: item 42 (1) writes the built round and says "The
registered design is otherwise" (`PR:4128`). The parts are 37f (1) to (6) (`PR:3132-3140`) and item 40 (1)
(`PR:4004-4011`). A template that is consistent with those words, with each bracket an open choice:

    h  <-  Phi_k(h),  Phi_k(h)_i  =  [place of b, pH]  N_[form, place, H_i]( sum_j [scaling] g_[param] w_ij f_ij(h_j)  +  (k/N) u_i[scale] ),   k = 1..N

Here N is the soft saturation, with a floor at -1 and a ceiling H_i that is sourced, learned per relation type, or
absent. f_ij is the identity for node-level saturation, or the edge's own saturating map for edge-level saturation.
The pool mean P and the presence mask sit somewhere in this chain. Stability means Re lambda(J_Phi) < 1 at equal rates
(`PR:4029-4030`, `4040-4044`). The prediction is each symptom's highest logit over k (`PR:4014-4016`).

The departures each option is tested against are the shapes the owner's statement is about. Each is defined here as a
property of the true steady-state relation, and each test is mathematics on the option's functional form:

| tag | what the option would have to represent | the derived test |
| --- | --- | --- |
| P | a steady-state relation in which two states multiply (enzyme times substrate, a gate, a modulator) | whether 1 + y = (1 + a)(1 + b) can be written in the form |
| MM | a Michaelis-Menten (or Hill) edge: one ligand binding one site | whether the option's map equals f(x) = e x / (1 + (1 - e) x) (or its Hill form) for the edge's source |
| L | a complete loss transmitted as a complete loss, exactly -1 | whether the map sends -1 to -1 along the routes where the physiology does |
| CT | a conserved total (two pools that sum to a constant) | whether an exact edge y_B = -(A0/B0) y_A, with A's headroom B0/A0, is representable |
| G>1 | a loop gain above 1 at rest, or a path gain (amplification) above 1 in fractional units | whether the effective slope at rest can exceed 1 |
| BI | two stable states with rest stable (a switch) | whether a positive loop can have a second stable state while rest is stable |
| PA | perfect adaptation by integral feedback | whether a self-edge of slope exactly 1 at the integrator is representable |
| S | the sign of the response | whether the option can flip a sign the physiology has |

## 2. The choices left open

The table lists every choice found; sections 2.1 to 2.19 take each in turn. "Open" means that nothing read in the
passages of section 0 settles it. A grep that finds nothing is not proof that nothing settles it elsewhere.

| key | the choice | where registered | status |
| --- | --- | --- | --- |
| C1 | the saturation's form | 37f (1) | open: "Michaelis-Menten or Hill" |
| C2 | where the saturation acts: on the node, on the edge, or on a product of edge factors | 37f (1)-(4); 9.81 (3) | open |
| C3 | the slope at rest, its tie to the ceiling, and 9.81's Level 1 elasticity | 37f (1), (3), (4); 9.81 (4) | open; Level 1 "Nothing here is ruled" |
| C4 | how the floor at -1 is enforced, and whether a complete loss is an input or a clamp | 37f (2); 40 (1) | open |
| C5 | what a per-relation-type headroom attaches to, and the form above rest of the nine unbounded populations | 37f (3)-(4) | open |
| C6 | the relation gains once the 0.9 clamp goes, and whether 37g reaches them | 37f (5); 37g | open |
| C7 | what scales the adjacency once `forward_cone` leaves; "no divisor at all" | 37f `[R 7]`; 9.157 (b) | open (the reading is the owner's) |
| C8 | where the bottleneck sits inside the loop, and what it then multiplies | 37f (6) | open: "17. inside" |
| C9 | where the pH ceiling sits inside the loop, and what it gates | 37f (6); 9.135 | open |
| C10 | the input's scale and unit: occupancy or renormalised share, learned input and entry weights, the fractional reading | item 29; 37h; 37k; 40 (1); 9.110 | open in part |
| C11 | how a ramp level is formed: scaled occupancy or occupancy recomputed at a scaled concentration | 40 (1); 37k | open |
| C12 | how a gene's full-level state is reached in a region with several stable states | 40 (1) | open in mechanism |
| C13 | the rates in the stability test, and the step used to read an oscillation | 40 (4); 9.153 | equal rates registered; the alternative is unweighed; the step is open |
| C14 | the settle tolerance and its guarantee once the clamp goes | 42 (3); 9.158 (3) | open |
| C15 | the device for products of states | 9.81 review (ii); 9.97 | open except case 9, ruled linearised |
| C16 | chronic adaptation and which time scale a level stands for | 9.118; 40 (3) | open |
| C17 | the membrane potential inside a saturating loop | 37f; 9.112; 9.129 | open: the two-sided bound "once item 37 is built" |
| C18 | where the extracellular pool's mean sits relative to the saturation, and its weights | 42 (1); `PR:167-169` | open |
| C19 | whether a medication's entry node is held at its exposure or moved by its sequestration and clearance edges | 37j; 37k; LRE:102-104 | open |

## 2.1 C1. The saturation's form

**Registered.** "(1) saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of
saturated steps keeps a nonzero gradient" (`PR:3132-3133`). Nothing registered says which form applies where, or of
which variable it is a function.

**Options in the repository.**

- (a) **Michaelis-Menten, as an edge map.** Row 9.81, the session's reasoning of 6 November 2026, marked "Nothing here
  is ruled": "f(x) = e x / (1 + (1 - e) x), with f'(x) = e / (1 + (1 - e) x)^2: f(-1) = -1, f'(0) = e, and f rises
  toward K / S0" (`OD:201`).
- (b) **Hill.** It is named in 37f (1) only. No formula is in the repository.
- (c) **The pilot's stand-in**, "S(x) = (1 + H) / (1 + H exp(-n x)) - 1". It is described as "test values, not
  sourced, registered or physiological" (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:45-47`).
- 9.81 (1) also compares tails, of tanh and of "a rational map x / (1 + |x|/K)" (`OD:201`), for gradients only. A
  symmetric map cannot carry a floor at -1 alongside a separate ceiling H, so it is not an option for 37f (2) to (4).

**What each option can represent (derived here; checks K1, K2, D1-D3, E1-E5).**

- **MM edge on the source's fractional change x.**
  - It is the exact fractional-change transform of the rate law v = V S / (K + S) with S = S0 (1 + x) (K1: it matches
    the direct ratio).
  - **L:** f(-1) = -1 exactly.
  - Its ceiling is K/S0 = e/(1 - e), so **its slope at rest is tied to its ceiling**: e = H/(1 + H), always below 1.
    So a single MM step never gives **G>1**.
  - It is concave on (-1, infinity), since f'' = -2e(1 - e)/(1 + (1 - e)x)^3 < 0. A composition of increasing concave
    maps is concave, and a concave F with F(0) = 0 and F'(0) < 1 lies below the identity for h > 0. So **a positive
    loop of MM steps with a stable rest has no second steady state above rest (BI above rest: no)**. D1 checks this:
    edge gains 0.9 and 1.2 give no positive root. Its steepest slope is at the floor, f'(-1) = 1/e (D3: 1.33 at
    e = 0.75).
  - **P:** no, since it is one argument.
- **MM as a node map on a summed input.** It has a pole at x = -1/(1 - e) (K2: -1.5 at x = -1.2 and -3.0 at x = -1.5,
  for e = 0.5). So it needs the floor separately, and it is the transform of a rate law only when the node's summed
  input is one ligand's fractional change.
- **Hill edge, coefficient n.**
  - **L:** f(-1) = -1 exactly.
  - Its ceiling is H = (1 - theta)/theta, where theta is the occupancy at rest, and its slope at rest is
    e = n(1 - theta) = nH/(1 + H) (K1).
  - **G>1 at rest is possible** from the form alone once n > (1 + H)/H (K1: e = 1.5 at n = 2, theta = 0.25).
  - It is sigmoidal in the ligand, with its inflection above rest when theta < (n - 1)/(2n) (E4). Then **BI with rest
    stable is representable**. E5 shows it: n = 2, theta = 0.1, edge gain 0.5 has a loop slope at rest of 0.81 and
    stable states at 0 and 2.0, with an unstable state at 0.5 between them.
  - **P:** no.
- **The stand-in.**
  - **It is the Hill edge written in the log fold change L = ln(1 + x) of its source**: S(ln(1 + x)) equals the Hill
    form to 1e-15 (E1). So it has the Hill edge's slope at rest, nH/(1 + H) (K1).
  - Applied to a fractional change x, as the pilot does, it is a unit mismatch. **L fails**: S(-1) = -0.462 at
    H = 1, n = 1, and -0.976 at H = 3, n = 4. It reaches -1 only as x goes to minus infinity (K7: an input of -5.29 is
    needed for -0.99).
  - Its steepest slope lies at x = ln(H)/n, which is above rest when H > 1 (D2). So **BI with rest stable** appears
    already at a loop slope at rest of 0.81 (K5: a = 1.2, H = 3, n = 1 gives stable states at 0 and 2.456).
- **A form that is not on the table: a node whose level is set by a balance against a saturable consumer** (derived
  here; check `open_choices_checks4.out`).
  - The decided round writes each node as an explicit function of its inputs, h_i = Phi_i(h). At a steady state set
    by production = consumption, that function is the consumption law's inverse applied to production.
  - For production v_in against a Michaelis-Menten consumer, S* = K v_in / (V - v_in). In fractional units that is
    y_S = (1 + y)(1 - rho)/(1 - rho(1 + y)) - 1, where rho = v_in0/V is the consumer's load at rest. Its properties:
    - y(-1) = -1, so **L is exact**;
    - the slope at rest is 1/(1 - rho), above 1 (1.25, 2 and 10 at rho = 0.2, 0.5 and 0.9), so **G>1** comes from a
      single node;
    - it is convex;
    - it has a pole at y = 1/rho - 1, beyond which no steady state exists.
  - So **it is not a saturation at all**: its curvature is the opposite of MM's and Hill's. "Michaelis-Menten or Hill"
    applied to a node's response is the right shape only where the saturating step is on the production side.
  - Which nodes' levels are set against a saturable consumer **needs a Fable pass**.

**Closest in form.** A Hill map (MM when n = 1), applied to the source's fractional change on edges that have one
binding step. Of the three options on the table, it is the only exact transform of a rate law in the state's own unit.
If the stand-in is kept, the same physiology is reached by feeding it ln(1 + x). Where a node's level is set against a
saturable consumer, the exact form is the consumer law's inverse above, which no registered option is. Whether the
graph's binding edges follow single-site or Hill rate laws, and with what n, K and S0, **needs a Fable pass**. Row
9.81 (3) already sends it there: "Compiling the list is research and goes to a Fable pass" (`OD:201`).

## 2.2 C2. Where the saturation acts: node, edge, or a product of edge factors

**Registered.**

- 37f (2) puts the floor at -1 "for every node", and 37f (3) the sourced headroom "per node" (`PR:3133-3135`).
- 37f (4) puts the fallback "per relation type" (`PR:3135`).
- Row 9.81's option (a), ruled as 37f, reads "a saturating map inside the loop at the nodes whose mechanism saturates"
  (`OD:201`).
- Row 9.81 (3), not ruled, argues instead: "**Saturation belongs to the edge, not the node** ... A saturation constant
  belongs to one ligand acting on one protein" (`OD:201`).
- Row 9.81's Level 2 is "a per-edge nonlinear map ... the source-side shape the registered `forward_cone`
  normalisation refuses" (`OD:201`). With `forward_cone` leaving (C7), that refusal no longer binds.

**Open.** Node or edge. Also how either combines the inputs of a node that has several.

**Options.**

- (a) **Node**: h_i = N_i(sum_j W_ij h_j + u_i).
- (b) **Edge**: h_i = floor/ceiling(sum_j W_ij f_ij(h_j) + u_i).
- (c) **A product of edge factors**: 1 + h_i = prod_j (1 + f_ij(h_j)) over the inputs a rate requires, summed over
  parallel routes. **(c) is not proposed in the repository.** The nearest texts are:
  - the encoder's own docstring, which reads `substrate_of` as "mass action" (`LRE:54`);
  - case 2, "A pure PAM does nothing without its orthosteric ligand: a product, not a sum" (`SS:368`);
  - case 3, "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither"
    (`SS:369`).

**What each option can represent (derived here; checks K3, K3b).** Take a rate E x g(S), an enzyme times a substrate
step, in fractional units: 1 + y = (1 + y_E)(1 + gamma(y_S)).

- **(a) and (b) are additive across inputs, so P fails.**
  - At y_E = -1 the exact value is -1 for every y_S. The edge-additive value is -0.75 at y_S = 0.5 and -0.333 at
    y_S = 2. The node sum with a floor gives -0.70 and +0.20.
  - **S fails as well**: at (y_E, y_S) = (+0.5, -0.5) the exact value is -0.0625, and the edge-additive value is
    +0.125, the opposite sign.
  - In the reaction-substrate loop of a complete enzyme loss (depletion gain d = 0.9, substrate elasticity e = 0.9),
    the exact value is y_v = -1. A node sum with a hard floor gives -0.5525, exactly the linear -1/(1 + e d), and with
    the stand-in it gives -0.345. **The floor does not restore L in a loop.**
  - (b) is exact for MM edges taken one at a time, and (a) is exact only at a node with one input.
- **(c) is exact for rates that are products of factors** (K3: all five test points match). **L is exact for a
  required input**: any factor at -1 sends the product to -1. Its first order is the same additive sum, because
  ln(1 + y) is approximately y, so the linearisation at rest is unchanged. Parallel routes that add still need the
  sum, so the general form is a sum over routes of products over required factors.
- An aside, derived: the built bottleneck b, "max over routes of min over nodes" (`SS:220`), is already this
  sum-of-products shape in max-min arithmetic, on the unsigned structure.

**Closest in form.** (c) with edge-level Hill factors: a sum over parallel routes of products over required inputs.
That is how a mass-action rate law is written, and the encoder's docstring names mass action. Which inputs are
required and which are parallel **needs a Fable pass**, edge class by edge class. The data side is already noted: "542
conjunctions, 238 disjunctions, not told apart" (`SS:369`).

## 2.3 C3. The slope at rest, its tie to the ceiling, and 9.81's Level 1 elasticity

**Registered.** Nothing in 37f fixes the slope at rest. Row 9.81 (4), "Nothing here is ruled": "Level 1 puts e on
each annotated edge as a fixed weight with no nonlinearity, exact to first order around rest ... But `edge_weight`
enters as a share ... so only e relative to the node's other inputs would survive, not its absolute size, which is the
quantity metabolic control analysis uses. Level 1 therefore needs a path of its own, applied after the share"
(`OD:201`). The study sheet: "Metabolic control analysis says this is the physical reading: a steady-state gain is an
elasticity times a flux share" (`SS:345`).

**Open.** How an edge's slope at rest is made up. It could be (i) the relation's gain x a share x N'(0), with N'(0)
tied to the ceiling (MM: H/(1 + H); Hill and the stand-in: nH/(1 + H)). It could be (ii) the gain x a share x 1, with
a unit-slope map whose ceiling is free. Or it could be (iii) a sourced elasticity e_ij x a flux share, which is Level
1. Following the owner's exclusion, this is treated only as a question of what an edge's weight means, not of how
many weights there are.

**What each option can represent (derived here).**

- (i) makes the sourced headroom of 37f (3) also set the slope at rest of every step that saturates into that node.
  That is right for a single MM edge, where the ceiling K/S0 and e are one number, **if** the headroom is the edge's
  K/S0. 37e's headroom is the node's "(maximum - rest)/rest" (`PR:3090`), a different quantity whenever the node has
  more than one input. So which one the ceiling is stays open (it is C5's question as well).
- (ii) separates slope from ceiling, which **MM does not allow**: under MM, e = H/(1 + H) exactly (K1).
- (iii) closes **MM at first order** on annotated edges. Its absolute size survives only under the "no divisor"
  reading of C7. Derived: with no divisor, W_ij = g w_ij, so a weight w_ij = e_ij s_ij keeps its absolute value.
  9.81 (4)'s objection was the share's divisor.
- **G>1** at rest needs e > 1, which an MM edge never has. So with (iii) and MM edges, amplification can come only from
  Hill coefficients above 1 (C1) or from gains above 1 (C6).

**Closest in form.** (iii) with C7's "no divisor": the slope at rest is the sourced elasticity times the flux share,
which is the reading `SS:345` names. Whether that reading carries over from metabolic to signalling and electrical
nodes **needs a Fable pass** (definition.md section 4 item 5 also lists it).

## 2.4 C4. How the floor at -1 is enforced, and whether a complete loss is an input or a clamp

**Registered.**

- "(2) a floor at -1 for every node, activity not being able to fall below zero" (`PR:3133-3134`).
- "A gene or allele perturbation is lifelong and has no ramp: it is read at its full level alone, the steady state of
  37f reached from rest" (`PR:4007-4009`).
- A gene seed is "−1 for a loss or untyped allele, +1 for a hypermorph" (`SS:56`).
- 37g gives the reason against projection: "a saturating transform gives vanishing gradients at the bound while
  projection gives dead ones" (`PR:3175-3176`).

**Open.** (i) Whether the floor is the asymptote of a soft N, the exact value an edge map takes at x = -1 (MM and
Hill), or a hard clip. (ii) Whether a complete loss enters as an additive input u = -1 (times the input weight) or as
a clamp h_seed = -1. The registered words describe a bound ("not being able to fall below"). They do not describe a
clamp.

**What each option can represent (derived here; checks K3b, K7).**

- **As an input**, a seed settles at N(-w + feedback).
  - With the stand-in at w = 1 it settles at -0.462. With a hard floor it settles at -w when w < 1.
  - Where the seed sits in a loop, the floor does not pull it down: the reaction-substrate loop gives -0.5525 with a
    hard floor, against -1 exact (K3b).
- **As a clamp**, the seed is removed from the unknowns and held at -1. **L at the seed is exact** whatever the
  feedback.
- **Downstream of the seed:** "a knockout seeds its gene", and the protein takes the change through `encodes` plus
  its other inputs. Under (a) or (b) of C2 those other inputs move the protein off -1. **L at the product** needs C2
  (c), with `encodes` as a required factor, or the clamp carried to the product.
- **A hypermorph at +1** meets the ceiling wherever H < 1. That is right under the fractional reading, in which +1 is
  a doubling.

**Closest in form.** A clamp for a complete loss, and C2 (c) for its products. Whether the labelled alleles are
complete losses, which is how the repository defines a gene perturbation, **needs a Fable pass** for the allele
classes it covers.

## 2.5 C5. What a per-relation-type headroom attaches to, and the form above rest where there is no ceiling

**Registered.** "(3) a sourced upward headroom per node ... (4) a learned headroom per relation type as the fallback
where no value is sourced, and none where no ceiling exists ... so the nine populations sourced as unbounded get no
ceiling" (`PR:3134-3138`). "The scoping of which node kinds can take a sourced headroom come[s] before the build"
(`PR:3154`). "Headroom stays one value per node and not one per region" (37e, `PR:3102`).

**Open.**

- (i) Which relation type's fallback a node takes when its in-edges are of several types. The alternative is that the
  fallback saturates each relation's message separately, which would be C2 (b) by relation.
- (ii) The map above rest at a node with no ceiling. In the limit of no ceiling, MM becomes the identity (e goes to 1),
  while the stand-in becomes e^{nx} - 1 (derived, as H goes to infinity), which grows exponentially.
- (iii) Whether 37g lets the fallback be learned, since "one with no bound of any kind stays fixed" (`PR:3167-3168`).

**What each option can represent (derived here; checks K5b, K9).**

- **Existence of a steady state.** With every node bounded in [-1, H_i], the round maps a box into itself
  continuously, so a steady state exists (Brouwer). It need not be stable.
- **Nodes with no ceiling.** A positive loop that runs only through nodes with no ceiling, with a slope above rest of
  more than 1, has none: in K5b, a = 1.1 reaches 1.7e16 after 400 rounds, while a = 0.9 settles at u/(1 - a^2). 9.157
  (b) leans on saturation for a stable state: "a linear map without the divisor ... can have no stable state"
  (`OD:267`). **That reliance fails on such loops.** Counting them on v5 is engineering.
- **CT:** a two-pool moiety A + B = T gives A a ceiling of exactly B0/A0 (K9). So a conserved total is representable
  only where A's headroom equals B0/A0, and the edge B = T - A carries a weight of -A0/B0, which can exceed 1 in size
  (C6, C7).

**Closest in form.** A ceiling that belongs to the process that saturates. On a binding edge that is K/S0. On a pool
inside a moiety it is the moiety's B0/A0. On a population it is the node's sourced (max - rest)/rest. Where no ceiling
exists, the identity above rest is what MM gives in that limit, and the stand-in's exponential is not. Which of the
nine populations sit in such loops is engineering. Whether their lack of a ceiling holds over the exposures read
**needs a Fable pass**.

## 2.6 C6. The relation gains once the 0.9 clamp goes

**Registered.**

- "(5) the 0.9 gain clamp removed" (`PR:3139`) and "it will still allow unclamped gains" (`PR:3143-3144`).
- As built, `relation_gain` returns `self.maximum_gain * torch.where(unsigned, tanh, sigmoid)` (`LRE:1302-1307`).
- 37g: "a parameter with no bound of any kind stays fixed", "a clamp is enforced by a bounded transform rather than by
  projection" (`PR:3167-3168`, `PR:3175`), and the owner: "it should probably apply to other param types too"
  (`PR:3168-3169`).

**Open.** The transform. (a) sigmoid/tanh with no factor, so |g| < 1. (b) A transform unbounded above. (c) A bound
from evidence, under 37g. (d) Fixed at its initial value, which is 37g read literally, if a relation gain has no
evidence bound.

**What each option can represent (derived here).**

- **(a)**, with C7 row sums of |S| at most 1 and an MM slope of at most 1: every loop gain at rest is below 1 and no
  path gain exceeds 1. So **G>1, BI (MM) and PA are excluded**. Hill coefficients above 1, or the stand-in with large
  n, reopen G>1 through the form (C1).
- **(b)** allows G>1, and stability then rests on saturation (C5).
- **(d)** leaves every relation gain at its initial value, so the settle point is not fitted through them at all.
  Whether 37g reaches them is the owner's to say. The earlier pass recorded the same gap (definition.md section 5
  item 3).
- **PA.** Written as h <- Phi(h), integral feedback needs a self-edge of slope exactly 1 at the integrator
  (refute_evidence 2.6, Phi_z = z + x1). (a) cannot give it. (b) and (c) can give it, where their range holds the
  needed value, and only where N is the identity along the integrator's range.

**Closest in form.** A gain whose range is the range the physiology's elasticities allow: (c), with the bound read
from the sourced slopes. The physiological range **needs a Fable pass**.

## 2.7 C7. What scales the adjacency once `forward_cone` leaves; "no divisor at all"

**Registered.**

- "**`[R 7]` is withdrawn.** ... the owner withdrew the rule itself on 20 November 2026 ("R7 I'm just saying it's no
  longer needed so unregister it")" (`PR:3155-3156`).
- "the rule and its test leave in the commit that puts saturation inside the loop, since a linear map without the
  divisor can have no stable state" (`PR:3160-3162`; 9.157 (b), `OD:267`).
- Row 9.81 was corrected on 7 December 2026: "the per-edge normalisation question ... has had no object since the
  owner withdrew the registered `normalisation` rule" (`OD:201`).
- The code: `NORMALISATIONS = ("in_degree", "spectral", "total_in_degree", *CONE_NORMALISATIONS)` (`LRE:473`), "how
  the signed adjacency is scaled so the iteration contracts" (`LRE:441`), and the trainer default
  `default="forward_cone"` (`experiments/run_main_model.py:2046`).

**Open.** Whether "no longer needed" means no divisor at all, with the adjacency the signed sum. The 7 December
correction reads most naturally that way, but the reading is the owner's. Also open: what the fixed data weights mean
once no divisor shares them, since `edge_weight` weights "the edge and its destination's divisor together" (`OD:201`,
quoting the code).

**Options in the code.** (a) No divisor. (b) `total_in_degree`. (c) `in_degree`. (d) `spectral`. (e)
`forward_cone_union`.

**What each option can represent (derived here; checks K6, E3).**

- **(a) with unit weights**: a node's response grows with its curated in-degree (K6: -0.4, -1.6 and -16 at k = 1, 4
  and 40 inputs, each at x = -0.5, g = 0.8). The loss of one of k isozymes moves its reaction by -0.8 whatever k is
  (E3). That contradicts the code's own reading: "The in-degree normalisation reads isozymes as partial redundancy
  (losing one of k catalysts removes 1/k of the input)" (`LRE:55-56`).
- **(a) with weights that are flux shares** summing to 1 over a node's inputs (times C3 (iii)'s elasticities) is
  MCA's reading exactly, and allows **G>1** wherever elasticities or gains exceed 1.
- **(b)** keeps row sums at most |g|, so with (a) of C6 every loop gain is below 1.
- **(d)** divides every row by one constant. Path-gain ratios survive and the absolute scale does not.
- **(e)** makes a node's coefficients depend on which other nodes the perturbation seeds. No rate law has a
  coefficient that depends on which other node was perturbed.

**Closest in form.** (a) with the edge weights read as flux shares times elasticities. "No divisor" is the physiology
only if the weights carry the shares. With unit weights it puts the curation's in-degree into the physiology. Whether
the graph's edge weights can be read as flux shares **needs a Fable pass**, together with C3.

## 2.8 C8. Where the bottleneck sits inside the loop, and what it then multiplies

**Registered.**

- "(6) the bottleneck and the pH ceiling inside the loop (the owner: "17. inside")" (`PR:3139-3140`).
- "b = max over routes of min over nodes | per cell class, on the unsigned structure, applied after the loop
  (`class_bottleneck`), as built; item 37f (not built) moves it inside the loop" (`SS:220`).
- The code: "b only grows and is bounded by 1" (`LRE:1499`). "No parameter enters this, only the fixed buffers and
  which nodes are perturbed, so it carries no gradient" (`LRE:1509-1510`). b does "not depend on the input's
  magnitude, only on the graph, the class weights and which nodes are perturbed" (`LRE:365`).

**Open.** (i) Whether b multiplies after N, as b N(x), before N, as N(b x), or on each node's outgoing messages. (ii)
Whether b stays a function of the structure and the seeded nodes, or becomes a function of the current state: a min,
over the availabilities a route requires, of their current values.

**What each option can represent (derived here; check K4).**

- **b N(x):** the node's floor becomes -b and its ceiling b H (K4: -0.4 and 1.2 at b = 0.4, H = 3). **L fails at every
  node with b < 1**, and the sourced headroom no longer means (max - rest)/rest.
- **N(b x)** keeps the floor and the ceiling and scales the slope at rest by b.
- **Inside the loop, any placement compounds along routes**: on a chain with gains 0.8 and b = (1, 0.5, 0.5), the last
  node is 0.16 with b inside and 0.32 with b after the loop.
- **As a structure-only multiplier**, b is at most 1. It can only attenuate, so it lowers every loop gain (no G>1)
  and represents no P. It is the same for every input size and sign, and only which nodes are seeded moves it.
- **As a state-dependent min** over the availabilities 1 + h of a route's required inputs, it is the max-min form of
  C2 (c). **L is exact for a required input**, and it is 1-Lipschitz. The repository's nearest text: "conjunction
  belongs on a non-negative availability quantity, as decision 4.2's complex gate already is, not on the signed
  response" (`OD:201`).

**Closest in form.** A state-dependent min (a conjunction) over the availabilities a step requires, placed before N.
A fixed multiplier placed after N removes the floor this design adds. What an expression-limited step is,
physiologically, and whether it is a requirement (a min) or a capacity (a ceiling), **needs a Fable pass**.

## 2.9 C9. Where the pH ceiling sits inside the loop, and what it gates

**Registered.** 37f (6) as above. "ΔpH = −log10(1 + s·δ), w = exp(−(ΔpH/width)²) | ... applied after the loop as
built, inside it under item 37f (not built); centred at rest as built, at each protein's optimum under 9.135 (not
built)" (`SS:221`). Case 6: "It needs to be inside the loop only if pH feeds back on other nodes ... At cytosolic H+
the settled field is of order 1e-11, so the case may be moot" (`SS:372`). Row 9.81 option (b), the one not taken:
"the saturations stay after the loop but act on the propagation (a gate on throughput, as the review asked of the pH
ceiling)" (`OD:201`). Row 9.135 holds the centring: "an enzyme's pH optimum fixed at its compartment's resting pH is a
defect to repair" (`OD:256`).

**Open.** (i) What w multiplies inside the loop: a node's state after N, its input before N, or its outgoing messages
(throughput). (ii) Its centring, which is 9.135's. (iii) Whether the proton node's own row feeds back through w.

**What each option can represent (derived here; check K13).**

- w(h_p) x (a quantity of node i) is a **product of two states (P)**. It is the only one that 37f puts inside the loop.
- Its derivative in h_p is w'(h_p) times that quantity, which grows with the quantity's size (K13: dw/d delta = 1.456
  at delta = -0.5, s = 1, width 0.5). So the round is not 1-Lipschitz, as row 9.81's review says of every product
  (`OD:201`, (ii)). It can create or remove steady states.
- **Multiplying the state after N** gives a floor of -w, so **L fails** at an acidified or alkalinised node (as in C8).
  Multiplying the input keeps the floor.
- **On the outgoing messages**, the gate is the pH factor of a protein's rate times the rate. That is the product form
  of a rate law with a pH-activity factor.
- w is at most 1, so it attenuates only. Centred at rest, w(0) = 1. Centred at an optimum, w(0) < 1 scales the slope
  at rest of every gated step.

**Closest in form.** A multiplicative factor on the gated protein's throughput, its outgoing messages, centred at the
protein's optimum. That is 9.81's option (b) moved inside the loop. The per-protein pH dependence **needs a Fable
pass** (9.135's sourcing).

## 2.10 C10. The input's scale and unit

**Registered.**

- "occupancy is the magnitude" (item 29, `PR:2546`), with "`occupancy = C / (C + Kd)`" (`PR:2488`).
- 37k: "The seed split is the occupancy split of 37h ... the sourced-ratio version renormalised to 1 per drug"
  (`PR:3366-3367`).
- The study sheet: "a drug's seed lands on its targets in proportion to their occupancy" (`SS:62`).
- Item 40 (1): "The full exposure is the drug's therapeutic input under items 37h and 37k" (`PR:4005`).
- Row 9.110: "with the input weight fixed at 1 and the seed given as a fraction of activity (a knockout is -1), the
  field is a fractional deviation ... The cost is the free input weight ... fixed at 1" (`OD:230`). Its status is "the
  owner's".
- As built, the input weight is learned per channel, `torch.exp(self.log_input_weight)` (`LRE:1486-1487`). The entry
  edges carry "sign * weight * gain_entry * h_source" (`LRE:97`), with `torch.sigmoid(self.entry_gain_logit)`
  (`LRE:1708`).

**Open.**

- (i) Absolute occupancy, which is item 29's reading, or a share renormalised to 1 per medication, which is 37k's. The
  two texts read differently. Section 5 records this, not resolved.
- (ii) Whether the input weight and the entry gains stay learned.
- (iii) What fractional change of activity an occupancy stands for. For an inhibitor the natural reading is minus the
  occupancy. For an agonist, partial agonist or modulator, it needs an efficacy factor, which no registered text names
  as far as I read.

**What each option can represent (derived here; check K7).**

- The floor and the headroom mean what 37e and 37f say only if h is the fractional change of activity (definition.md
  2.2).
- **A learned input weight w multiplies every seed.** A knockout enters at -w. So **L fails** at the seed even with a
  hard floor when w < 1, and the input is pushed into the floor when w > 1 (K7). The decided floor then stops meaning
  "activity at zero".
- **Renormalised to 1**, every medication with one target enters at -1 on that target, the size of a complete loss,
  whatever its occupancy. That is the shape of the inventory's case 5, "154 of 222 drugs carry total input 1"
  (`SS:371`). **Absolute occupancy** enters an inhibitor at 0.9 occupancy at -0.9.
- **A medication's own node** has a resting level of 0, so a fractional deviation from rest is undefined there. Its
  state needs another unit (occupancy, or a fraction of the therapeutic concentration). The floor "for every node"
  cannot mean "activity at zero" there.

**Closest in form.** The input is the fractional change in the target's activity at the therapeutic exposure: minus
the occupancy for a full inhibitor, the occupancy times an efficacy for the others. The input weight and the entry
gain are fixed at 1, and the medication node is held in its own unit (C19). Whether occupancy times efficacy is the
fractional activity change at a target **needs a Fable pass** (definition.md section 4 item 8).

## 2.11 C11. How a ramp level is formed

**Registered.**

- "levels evenly spaced in the input's own units" (`PR:4004`), and "the levels are k / N of the full exposure, k =
  1..N" (`PR:4011`).
- 37k: "Dose enters through concentration rather than a therapeutic-index scale, labels not being dose-resolved, and a
  concentration sweep gives the multiple readouts" (`PR:3368-3369`).
- N is "set by measured time" (`PR:4061`) and is not yet set.

**Open.** Whether level k is k/N times the full input, which is linear in occupancy, or the occupancy at the
concentration k/N x C_ther, which is 37k's "concentration sweep". Also N itself.

**What each option can represent (derived here; check K12).**

- The two options differ widely: with occupancy 0.9 at the full level, level 1 of 4 is 0.225 scaled against 0.692
  recomputed.
- Where the response rises steadily with exposure, the maximum falls at the top level either way, and only the states
  visited on the way differ.
- Where the maximum is interior, or a fold lies on the way, the two read different states.
- With a finite N, a fold whose bistable range lies between two levels is crossed unflagged. The prototype's docstring
  says so: "a fold whose bistable range lies wholly between two levels is crossed, and the jump kept, without the flag"
  (`ER:49-50`).

**Closest in form.** Occupancy recomputed at each concentration level, since C/(C + Kd) is what item 29 registers as
the occupancy. No physiological question beyond 37h's sourcing.

## 2.12 C12. How a gene's full-level state is reached where several stable states exist

**Registered.**

- "read at its full level alone, the steady state of 37f reached from rest" (`PR:4008-4009`); the owner confirmed it
  ("Other three draft points confirmed", `OD:263`).
- The solver: Anderson mixing from rest, then "A perturbation Anderson mixing has not settled within its cap is run by
  the plain undamped iteration from rest" (`PR:4138-4139`).
- The prototype: "Anderson mixing is a quasi-Newton method and can converge on a fixed point the relaxation itself
  moves away from" (`ER:38-39`).
- The pilot: "**Anderson mixing did not make the jump.**" (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:86`).

**Open.** What "reached from rest" means when there are several stable states at the full level:

- (a) whichever state the solver returns;
- (b) where the equal-rate flow from rest under the full input ends, which is the registered sense of "stable";
- (c) the end of a ramp, as for medications;
- (d) a developmental history, which the model does not hold (40 (5)).

**What each option can represent (derived here).**

- **(a) and (b) can differ** when the round has several roots, because Anderson mixing does not follow the flow.
- **(b) and (c) agree for a cooperative system** (every loop positive and every coupling non-negative) under a rising
  input. Starting from rest, which is a sub-solution, both end on the least stable state above rest. That is the
  standard monotone-iteration argument, sketched here and not checked on an example. A difference needs a system that
  is not cooperative, even after flipping the sign of some nodes. No example is built here.
- So for **BI**, a gene's reading is the solver's choice under (a), and the flow's under (b).

**Closest in form.** (b), the flow from rest. It is the registered definition of stable, and it is what the
physiology does if the variant acts from the start under the same flow. Whether switches lie in the cones of labelled
genes **needs a Fable pass**.

## 2.13 C13. The rates in the stability test, and the step used to read an oscillation

**Registered.**

- "**Stable** means the relaxation settles on the state; that is stability under equal response rates, which is the
  criterion registered, and its dependence on unequal rates is disclosed" (`PR:4029-4030`).
- "(4)'s stability test, once built, reads the continuous-time condition" (`PR:4043-4044`).
- The owner confirmed it (`OD:263`).
- An oscillation is "read at the centre of the oscillation, each node halfway between the highest and the lowest value
  it takes over one cycle" (`PR:4032-4034`).

**Open.** (i) Whether the rates stay equal. The repository's alternatives are a Fable record that is not registered,
"the partition is a function of the observation time rather than a list"
(`docs/records/2026-10/relation_timescale_ordering_2026-10-26.md:24-25`), and the fast/slow record, whose status is
"not evidence" (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:15`). (ii) The step size
used to relax and to find a cycle. The pilot (history, run under damping 0.5) found that "The centre read depends on
the step size ... 0.876, 0.475, 0.194 and 0.097 at steps 0.1, 0.05, 0.02 and 0.01" (`exposure_ramp_pilot:146-147`).

**What each option can represent (derived here; checks K8, K10).**

- **Where a steady state lies does not depend on the rates. Its stability does.** A three-node negative ring is stable
  below a loop gain of 8 at equal rates, and below 24.2 at rates (1, 1, 10) (K8, checked either side of each bound).
  Unequal rates always raise the bound (Cauchy-Schwarz).
- So equal rates can class as oscillating a ring the true rates hold steady. A fold's landing state depends on the
  flow, so it can depend on the rates too (in principle; no example built).
- **The midrange is not the time average** of a cycle that is not sinusoidal: x = sin t + 0.5 cos 2t has midrange
  -0.375 and mean 0 (K10).
- The prototype's stepped test accepts only a disc of eigenvalues inside the registered half-plane (definition.md 3.4
  (a)).
- None of P, MM, L or CT is affected.

**Closest in form.** The sourced rates, with the continuous-time test read at them. The rates **need a Fable pass**.
The step only needs to go to the continuous-time limit, which is engineering.

## 2.14 C14. The settle tolerance and its guarantee once the clamp goes

**Registered.** "The guarantee: while the gain clamp stands one round contracts by at most q = 0.9 in the max norm, so
every node settles within (rtol M + atol)/(1 - q) of the fixed point" (`PR:4147-4149`). The reach threshold of 9.158
(3) is 1e-10 on h, and "the settle tolerance of 9.157 needs an absolute part well below the threshold, or membership is
decided on responses that have not settled" (`OD:268`).

**Open.** A tolerance, and its guarantee, for the saturating build.

**Derived (check K11).** Without a contraction, the distance to the root left by a residual r is about
||(I - J)^{-1}|| r. That factor is 10, 100 and 1000 at a top eigenvalue of 0.9, 0.99 and 0.999, and has no bound as a
fold approaches. This is numerical and changes no form. Near a fold it decides which members count as reached. The fix
is engineering, for example a residual scaled by an estimate of ||(I - J)^{-1}||, and needs no Fable pass.

## 2.15 C15. The device for products of states

**Registered.**

- Row 9.81's Fable review (ii): "The 1-Lipschitz claim holds for pointwise maps and for a minimum over members and
  fails for a gain that depends on another state, the shape of cases 2 (modulators), 4, 6, 9 and 10 ... Those cases
  enter either as a two-pass gate (the gate read from a settled first pass and held fixed in a second, each pass a
  contraction) or as a gate reading a quantity constant within a perturbation, such as an entry node's state"
  (`OD:201`).
- For case 9, the owner ruled on 8 November 2026 "plain positive edges weighted by resting Gs activity, the
  linearisation of the conjunction at rest" (`OD:217`).
- Case 2: "A pure PAM does nothing without its orthosteric ligand: a product, not a sum" (`SS:368`).
- The encoder's docstring: `substrate_of` is "mass action" (`LRE:54`).
- 37f registers no device for products. Only the pH ceiling (C9) puts one inside the loop.

**Open.** The device for cases 2, 4 and 10, and for the enzyme-times-substrate form the docstring names. Case 9 is
ruled.

**Options.** (a) The linearisation at rest, which 9.97 ruled for case 9. (b) The two-pass gate. (c) A gate on a
quantity constant within a perturbation. (d) The product inside the loop, as in C2 (c). (e) None, with the case
disclosed.

**What each option can represent (derived here; checks K3, K3b).**

- **(a)** is exact to first order. For a complete loss of the gating input it carries the additive error of check K3
  (the linear sum gives -0.70 against -1 at y_S = 0.5), and it can flip a sign away from rest (S, K3).
- **(b)** is exact only where the gated output does not feed back on the gate. With feedback, the second pass is one
  iteration of the joint fixed point, not the joint steady state.
- **(c)** is exact for the factor that is constant, such as a modulator's occupancy. The endogenous drive it
  multiplies is still a state.
- **(d)** is exact for mass-action and Hill products, and **L is exact** for a required input.
- The reason row 9.81's review gave for (b) and (c), keeping each pass a contraction, has lapsed in the decided
  design: "from the saturation commit on the solver does not assume uniqueness" (`PR:4129-4130`). That is derived from
  the registered text. Whether the owner reads it so is theirs.

**Closest in form.** (d). Which edges carry a product, and of which states, **needs a Fable pass**, case by case. That
is the list row 9.81 (3) already sends to Fable.

## 2.16 C16. Chronic adaptation, and which time scale a level stands for

**Registered.**

- Item 40 (3): "The network is taken to settle quickly compared with how fast a drug's exposure changes ... It is
  weakest where the graph holds slow nodes, such as transcriptional and adaptive ones, whose timescales are not
  sourced. Chronic adaptation (receptor up- or down-regulation over weeks) is represented only where the graph holds
  its edges" (`PR:4019-4023`).
- Row 9.118: "Chronic exposure and receptor-number plasticity are to be represented; the design is open" (`OD:238`).
  Its alternative, from a session and not settled, is "a slow adaptive state per receptor node driven by its integrated
  occupancy, read twice, once acute and once adapted" (`OD:238`).
- The fast/slow record, status "not evidence": "the full fixed point is the end of the slow layer and the acute fixed
  point is the end of the fast layer" (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:203`).

**Open.** Whether a level reads (a) the full steady state, as registered, (b) the acute state with slow nodes held at
rest, (c) both, or (d) a state that includes an explicit adaptive integrator.

**What each option can represent (derived here).**

- **(a) and (b)** agree only where no slow node lies in the perturbation's cone. (a) is the end of the slow layer, by
  the Schur-complement identity the record cites.
- **PA:** an integrator z with dz/dt proportional to (h_r - 0) holds h_r at exactly 0 at steady state. (d) gives that
  by construction. The decided form gives it only through C6's self-edge of slope 1 with N the identity.
- No steady-state option represents a transient. A withdrawal or rebound needs (d), or a falling ramp, and the latter
  is not in the repository.

**Closest in form.** (d) with the readout matched to the label's observation time: (b) for acute labels, (a) for
chronic ones. The design is 9.118's, and its two Fable passes are queued (`OD:238`, items 11 and 12 of the exploration
queue). The physiology **needs a Fable pass**.

## 2.17 C17. The membrane potential inside a saturating loop

**Registered.**

- 37f: "the two-sided bound on `VM_c` in state units is computed from the built edges once item 37 is built ... the
  generic floor at -1 lying below E_K on every reading" (`PR:3150-3152`).
- The study sheet: "The pool shares in the decided version are the pump-clamped pool sensitivities, carried in
  millivolts like the conductance edges and not rescaled to sum to 1" (`SS:256`).
- Row 9.112: "the shunt is a change in the gain of `VM_c`'s other inputs and no edge into a scalar `VM_c` represents
  it, under any option below" (`OD:232`).
- The module uses the parallel-conductance law "in its linearised form, which is exact to first order around the
  resting state" (`mechanistic_pathway_learning/graph/membrane_potential.py:10-16`).

**Open.** `VM_c`'s bounds and unit inside the loop. Whether N acts on `VM_c` at all. Whether the law stays linearised
once saturation is in the loop. How a millivolt-valued `VM_c` enters the fractional sums of the reactions its
`voltage_gates` edges reach (`OD:232`: "`VM_c` -> reaction").

**What each option can represent (derived here).**

- The exact law is a ratio of sums, V = sum g_i E_i / sum g_i.
- Its linearisation fixes the weights g_i/g_total. A complete block (g_k -> 0) changes every weight. The exact
  change is g_k (V - E_k)/(g_total - g_k), against the conductance edge's first-order g_k (V - E_k)/g_total: the
  linear form under-reads a full block by the factor g_total/(g_total - g_k) (derived; 1.43 at a share of 0.3,
  checked). The linearised pool route also still passes g_k/g_total times a change in E_k after the block
  (refute_counter M5). So **L fails for a channel**.
- The shunt is a product (P), a conductance times the other inputs' driving forces. None of C2's additive options
  holds it. C2 (c) holds a product of factors but not a ratio of sums.
- A node in millivolts beside nodes in fractional units sits in one loop only through conversion weights on the edges
  between them. The registered generic floor at -1 has no meaning of "activity at zero" there.

**Closest in form.** `VM_c` computed by the parallel-conductance law itself, as its node function, in millivolts, with
its own bounds. The constants are 9.112's and 9.113's. Whether a sustained block at the occupancies read makes the
difference matter **needs a Fable pass**.

## 2.18 C18. Where the extracellular pool's mean sits, and its weights

**Registered.** "A fixed point of the encoder's round, h = P(sum_r gain_r S_r h + u), P being the extracellular pool's
mean and the presence mask" (`PR:4123-4124`), and "one pool shared by the classes other than all cells" (`PR:168-169`).
Nothing in 37f places P relative to N.

**Open.** P before or after N. Equal weights or others.

**Derived.** A mean of saturated values is not the saturation of a mean (Jensen), so the two placements differ
wherever the classes' inputs differ. By mass balance, a shared extracellular concentration changes by the sum of the
classes' net fluxes, weighted by their contributions, divided by its clearance. So the form is a weighted sum of fluxes
into one concentration, then each class's own saturating response to that concentration. That puts P on the fluxes,
before the pool's response. Equal weights stand for equal contributions.

**Closest in form.** P on the fluxes, before N, with weights equal to each class's contribution. The contributions
**need a Fable pass**.

## 2.19 C19. Whether a medication's node is held at its exposure or moved by its own in-edges

**Registered.**

- "An entry node with no incoming edge holds its own input at every step" (`LRE:102-103`).
- 37j's sequestration edge carries "(1 - fu) times the carrier's share of the binding, with fu an attribute of the
  drug node" (`PR:3300-3301`).
- 37k: v5 carries `clears` edges "each from an enzyme to a medication it clears with sign -1" (`PR:3376-3377`), which
  "are silent in every perturbation of the study, none of which moves an enzyme together with a medication"
  (`PR:3395`).
- The earlier pass found medication entry nodes inside loops (refute_evidence 3.2: 71 sequestration edges for 49
  compounds; `clears` on v5).

**Open.** Whether, during the ramp, the medication's node is clamped at its level or is a state its in-edges move.

**What each option can represent (derived here).**

- An edge carries its source's deviation, not its level. So a carrier or enzyme at rest moves nothing, and binding and
  clearance at rest are already in the therapeutic exposure. There is no double count. This agrees with `PR:3395`.
- **A state:** a loop through the medication (its effect moving its own carrier or clearing enzyme) changes its own
  level, which is an interaction of that shape.
- **A clamp** excludes such a loop.
- A medication's rest is 0, so its node cannot be in fractional units (C10). Its floor at -1, if applied, needs
  another meaning.

**Closest in form.** A state in its own unit, a fraction of the therapeutic concentration, moved by its in-edges.
Whether any study medication changes its own clearance or binding at therapeutic exposure **needs a Fable pass**.

## 3. What the choices decide together (derived here)

### 3.1 The departures, choice by choice

The table gives, for each departure, the choices that decide it and the option that closes it. "None on the table"
means that no option in the repository closes it, though an option derived here may.

| departure | decided by | closed by |
| --- | --- | --- |
| P, a product of states | C2, C8, C9, C15, C17 | C2 (c) / C15 (d), which are not on the table as such. C9 already puts one product (pH) in the loop. 9.97 ruled the linearisation for case 9 |
| MM, a single-site edge | C1, C2, C3 | C1 (a) or (b) on the edge (C2 (b) or (c)), with C3 (iii) |
| L, a complete loss at exactly -1 | C1, C2, C4, C8, C9, C10 | it needs all of: an MM/Hill edge or a clamp (C1, C4); a product for a required input (C2 (c)); b and w not multiplying after N (C8, C9); input weight 1 (C10). The stand-in, a node sum, b N(x) and a learned input weight each break it |
| CT, a conserved total | C5, C6, C7 | none on the table. Derived: an exact edge -A0/B0, N the identity at the closing pool, and A's ceiling equal to B0/A0 (check K9) |
| G>1, amplification or a loop gain above 1 | C1, C3, C6, C7, and the consumer balance of 2.1 | a Hill coefficient above 1, gains above 1, no divisor with share weights, or a consumer-limited node (slope 1/(1 - rho)) |
| BI, a switch with rest stable | C1, C6, C7, C12 | a sigmoidal form (Hill with n > 1, or the stand-in) with loop gain enough. MM alone cannot give it above rest (D1). Which state a gene reads is C12's |
| PA, perfect adaptation | C6, C16 | C16 (d), or C6 (b)/(c) with an exact self-edge. 9.118's design is open |
| S, the sign | C2, C15 | C2 (c): the additive forms flip a sign the product keeps (K3) |
| stability and oscillation classification | C13 | sourced rates |
| numerical: the distance to a root near a fold | C14 | engineering |

### 3.2 The combination closest in form, and what it would leave

Take every open choice at the option marked closest in form:

- C1: Hill or MM edges, and the consumer law's inverse where a node is consumer-limited;
- C2: a sum over routes of products over required factors;
- C3: elasticity times flux share;
- C4: a clamp for a complete loss;
- C6: gains bounded by evidence;
- C7: no divisor;
- C8: a state-dependent min before N;
- C9: a throughput gate;
- C10: the input as the fractional activity change, with weights fixed at 1;
- C11: occupancy recomputed per level;
- C12: the flow from rest;
- C13: sourced rates;
- C17: the parallel-conductance law;
- C18: P on the fluxes;
- C19: the medication node as a state.

Then the round h = Phi(h) is the steady-state system of a network whose rate laws are sums of products of Hill factors,
in fractional units, with each node's balance solved for that node. Under "perfect graph and perfect parameters",
its steady states are the physiological ones for such a network (derived: the same equations have the same roots, and
where a root lies does not depend on the rates). Its stability is the physiological stability once C13 uses the true
rates. So most of the owner's statement, as it applies to the as-decided design, comes from **which options the open
choices take**. It is not structural for those choices.

What would remain even then, because no option on the table addresses it:

1. **Conserved totals (CT).** No registered text names a conservation edge. The decided round would need the edge of
   check K9, and a matched ceiling, at every moiety.
2. **Balances that cannot be solved for the node.** The fixed-point form writes each node as an explicit function of
   the others. Where a node's balance has no explicit solution, Phi_i has to be defined as a solve inside the round,
   which nothing registered describes.
3. **History** (registered): "Left out is a state only another history reaches" (`PR:4050-4051`).
4. **Time** (registered): the levels assume fast settling (`PR:4019-4020`). The maximum over levels is a functional of
   the branch. No steady-state option represents a transient. For a nonlinear round, a mean-dose reading is only
   approximate (definition.md 3.5 (5)).
5. **Products the graph does not mark.** C2 (c) needs to know which inputs a rate requires. "542 conjunctions, 238
   disjunctions, not told apart" (`SS:369`) is the data side.

### 3.3 How the registered words lean, where they lean

Four registered phrasings lean toward an option that cannot represent L, P or MM exactly:

- the saturation and floor "per node", against 9.81 (3)'s "edge" (C2);
- a fallback "per relation type" (C5);
- b "inside" with no place given, where b N(x) would remove the floor (C8);
- a learned input weight and a seed "renormalised to 1 per drug" (C10).

None of the four is ruled in the narrower sense this report needs. **On the registered text as it stands, the owner's
"the conclusion is the same" holds.** Of the choices that decide it, all but CT and the registered limitations are
open, and their options can be compared by form, as above.

### 3.4 The held-out test, briefly

The schema's question, whether fitting on held-out labels absorbs a choice, is answered per item in the structured
output. In general (derived): a choice whose effect is a positive rescaling of a node's response can be absorbed by
the head's per-node gate for ranking purposes. A choice that flips a sign (C2, C15) or reorders two perturbations
(C4, C10, C11) cannot. The owner's point (3) is that absorption by the labels is not the criterion. Fitting the labels
does not move the settle point toward the physiology, so no choice is treated here as settled by it.

## 4. Needs a Fable pass

1. Which graph edges have a single binding step, with their K, S0 and Hill n (C1, C2, C3). Row 9.81 (3) already sends
   this list to Fable.
2. Which nodes' levels are set against a saturable consumer, and their load at rest rho (C1, the consumer-balance
   form).
3. Which inputs of each rate are required (products) and which are parallel (sums) (C2, C15). This is cases 2, 4 and
   10, and `substrate_of`.
4. Whether the elasticity-times-flux-share reading holds for signalling and electrical nodes as well as metabolic ones
   (C3, C7).
5. Whether the labelled alleles are complete losses (C4).
6. The ceilings: K/S0 for binding edges, B0/A0 for moiety pools, and whether the nine unbounded populations stay
   unbounded over the exposures read (C5).
7. The physiological range of the steady-state slopes, which would bound the gains (C6).
8. What an expression-limited step is: a requirement (a min) or a capacity (a ceiling) (C8).
9. The pH dependence of each protein's rate, and its optimum (C9, 9.135).
10. Whether occupancy times efficacy is a target's fractional activity change at the therapeutic exposure (C10).
11. Whether switches lie in the cones of labelled genes (C12).
12. The response rates by node kind (C13).
13. The adaptive and slow processes and their time scales, and which label class reads which (C16, 9.118's two
    passes).
14. Whether a channel block at the occupancies read makes the linearised conductance weights matter, and the shunt
    (C17).
15. The classes' contributions to the shared extracellular pools (C18).
16. Whether any study medication changes its own clearance or binding at therapeutic exposure (C19).

## 5. Discrepancies noticed in the repository (recorded, not resolved; this pass is read-only)

1. **The input's scale reads two ways.** Item 29 says "occupancy is the magnitude" (`PR:2546`). 37k says "the
   sourced-ratio version renormalised to 1 per drug" (`PR:3366-3367`). The study sheet says "in proportion to their
   occupancy" (`SS:62`). Item 40 (1) takes "the drug's therapeutic input under items 37h and 37k" (`PR:4005`). Which of
   the two magnitudes is the ramp's full exposure is not stated in what I read.
2. **The ramp's spacing against 37k's sweep.** "levels evenly spaced in the input's own units" (`PR:4004`) against "a
   concentration sweep gives the multiple readouts" (`PR:3368-3369`).
3. **Node and edge.** 37f (2) and (3) say "per node". Row 9.81 (3), the session's reasoning and "Nothing here is
   ruled", says "edge". 37f (4) says "per relation type". No text says how a per-relation-type headroom attaches to a
   node.
4. **The pilot's stand-in is a Hill law in the log fold change** (E1), applied to fractional changes. So the pilot's
   planted networks do not transmit a complete loss as -1 (S(-1) = -0.462 at H = 1, n = 1). The pilot record already
   calls its values "test values, not sourced, registered or physiological" (`:46-47`), so this is about the form, not
   a defect of the record.
5. **`VM_c` is in millivolts** (`SS:256`), while the floor at -1 applies "for every node" (`PR:3133-3134`). 37f
   defers `VM_c`'s bound to after the build (`PR:3150-3152`).
6. **A medication's node has rest 0**, so the fractional reading the floor assumes is undefined there (C10, C19).
   Nothing registered names the unit of a medication node's state in the decided design.
7. Recorded by the earlier passes and not repeated: the prototype's stepped stability test (`ER:283-292`) and the stale
   comments `LRE:1794-1795` and `ER:289-290` (refute_evidence 3.4).

## 6. Where each item of the brief is answered

- 37f (1): C1, C2.
- 37f (2): C4.
- 37f (3) and (4): C5, C3.
- 37f (5): C6.
- 37f (6): C8, C9.
- 37f (7): replaced by item 40 (`PR:4053-4054`). The branch from rest is ruled (`PR:4045`), and 9.138's search is
  deferred (`OD:259`). What remains open is C12, C13 and C14.
- 37g: C5 (iii), C6.
- 37h and 37k: C10, C11, C19.
- 40 (1): C10, C11, C12.
- 40 (2): ruled; the readout is the highest logit over the levels.
- 40 (3): C16.
- 40 (4): C13, C14.
- 40 (5): ruled; history is a registered limitation (section 3.2).
- 42: C14.
- 9.81 and its Level 1: C2, C3, C15.
- 9.112: C17.
- 9.118: C16.
- 9.157 (b), R7 and "no divisor at all": C7.
- Where the bottleneck and the pH ceiling sit: C8, C9.
- The stability test's rates: C13.
- Genes without a ramp: C12, C4.
