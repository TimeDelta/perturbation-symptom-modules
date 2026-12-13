# Where the as-decided settle point departs from the physiological steady state, with a perfect graph and perfect parameters

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The list of departures of the as-decided settle point from the physiological steady state that
> survive a perfect graph and perfect parameters (D1 to D26). One of six passes of the session's analysis of the
> as-decided settle point (8 December 2026); the filing note of `settle_point_as_decided_2026-12-08.md` (the synthesis)
> says what the six are, what the owner said, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 25).
>
> **Independent checks.** `settle_point_as_decided_2026-12-08.check.md` (adversarial, Opus 5.5) held 11 of the 26
> departures, partly held 12 and refuted 3 (D18, D20 and D25);
> `settle_point_as_decided_2026-12-08.check_completeness.md` found nine departures missing from the list (N1 to N9) and
> some duplicates. The body is not corrected for them; the synthesis keeps what survived.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, `settle_point_decided_1208/`, "this
> folder") name its working copy, which is not kept; the filing note of `settle_point_as_decided_2026-12-08.md` gives
> the filed name of each, and its scripts and outputs are under `settle_point_as_decided_2026-12-08/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at `666599cc` (on
> `main`). Several of its scripts name the session's worktree or scratch folder by absolute path; to run one again,
> point those paths at a checkout of the commit read and at the work folder.

Written 8 December 2026 on Opus 5.5, not Fable, so this is not research. No literature was searched or read and nothing
physiological is asserted from memory. Every statement is one of:

- a reading of the repository, given as `path:line` with a short quotation;
- mathematics derived here, marked **derived here** and checked numerically where a number is given (the script is
  `checks.py` in this folder and its output `checks_output.txt`);
- an item marked **needs a Fable pass**.

Worktree read: `/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208` at HEAD `666599cc`,
read only. Abbreviations: `PR` docs/preregistration.md, `OD` docs/open_decisions.md, `SS` docs/study_sheet.md, `LRE`
mechanistic_pathway_learning/models/linear_response_encoder.py, `ER` mechanistic_pathway_learning/models/exposure_ramp.py.
Prior reports of this morning are cited as `definition`, `inventory`, `refute_counter` and `refute_evidence` (all in
`../settle_point_1208/`); each claim taken from them was re-derived or re-read here.

## Scope, as the owner set it

- **Only the as-decided design** (the owner: "I'm talking about the as-decided one"): amendment items 37f, 37g, 37h,
  37k, 40 and 42 (`PR:3125-3165`, `PR:3167-3204`, `PR:3206-3239`, `PR:3355-3392`, `PR:3989-4073`, `PR:4113-4165`),
  rows 9.81, 9.112, 9.118, 9.138, 9.153, 9.157 and 9.158 (`OD:201`, `OD:232`, `OD:238`, `OD:259`, `OD:263`,
  `OD:267`, `OD:268`), and the study sheet's as-decided passages and diagrams (`SS:9`, `SS:26`, `SS:56`, `SS:62`,
  `SS:72-76`, `SS:256`, `SS:337`, `SS:374`; figures `05b_encoder_as_decided.png`, `04b_drug_exposure_as_decided.png`).
  The built model is not analysed.
- **Excluded entirely** (the owner: "ignore the gain per relation issue"): one gain per relation, and every
  parameter-count or dimension-count argument. No departure below rests on either. Where a departure could be argued
  that way too, it is argued here only from the form of the update.
- **"Perfect graph and perfect parameters"**: every node and edge right, and every free parameter at the value that
  best matches the physiology within the decided form, including the choices the registration leaves open, unless a
  departure depends on one, in which case the choice is named.
- **The criterion** (the owner: "a better fit to the true physiology is what's needed for the task"): a departure is
  any way the decided settle point differs from the physiological steady state. Whether fitting on training
  perturbations could absorb it for a perturbation held out whole (item 38 (a), `PR:3591-3592`: "For perturbations
  held out of training whole") is reported for each as asked, but absorption is not taken to cancel a departure: an
  absorbed departure still leaves the parameters as effective numbers rather than physiological ones.
- **Withdrawn claims are not repeated** (`refute_evidence` sections 2.3, 2.6, 2.7, 5): no chain-amplification bound
  stated without fixed units, no "non-isolated roots" for integral feedback closed in a loop, no scalar averaging
  example (the 6.0 against 3.33 and "1.8 times" figures).

## Summary

**The owner's sentence holds for the as-decided design.** With every node and edge right and every free parameter at
its best physiological value, the decided settle point still departs from the physiological steady state in the 25
ways below (D18 is listed for completeness; it arises only from fitting). None rests on one gain per relation or on
counting parameters. Most come from three properties of the decided form:

1. **A node is one sum through a one-argument saturation.** Derived here: a map N(a x + b y) has a constant ratio of
   partial derivatives, and a product or a ratio of states does not, so no parameter makes it a rate law away from
   rest (D1). Complete losses (D2), the membrane potential (D3), converging saturations (D4), ceilings that move with
   another node (D1), the compound level against clearance (D23) and the pH ceiling on the deviation (D9) are cases.
2. **Stability, folds and oscillations are judged on the equal-rate relaxation, stepped by a solver.** The steady
   states do not depend on rates, but which one is reached, whether it counts as stable, where a jump lands and what
   an oscillating level reads all do (D12 to D16); the iteration can produce cycles the system does not have, and
   centre them on an unstable state (D14).
3. **One rest, one history, one exposure level at a time, one parameter set.** Conserved totals and exact adaptation
   need loop gains of exactly one, which the test refuses or saturation breaks (D5, D6); history beyond a slow rise is
   not held (D15 to D17); rest is the untreated reference and a fixed point (D19, D20); dosing swings, the direction of
   the ramp and heterogeneity are averaged away (D21, D22, D24).

| key | departure | structural or open choice | absorbed for a held-out perturbation (38 (a)) |
| --- | --- | --- | --- |
| D1 | sum through one-argument saturation against products, ratios and moving ceilings | structural | no |
| D2 | complete loss as an additive push (M1), and a soft floor at the lost node | structural; seed's floor depends on O2 | no |
| D3 | membrane potential linearised: blocked share and shunt lost (M5) | structural | no |
| D4 | converging routes with different saturation share one node map | depends on O1 | no |
| D5 | conserved moiety needs loop gain exactly 1, refused by the test | structural | no |
| D6 | perfect adaptation needs an exactly linear unit loop | depends on O2, O3 | no |
| D7 | signs fixed per edge; one `binds` sign per channel | structural | partly (`binds`), no (state-dependent) |
| D8 | floor at -1 also bounds net fluxes that reverse | structural | no |
| D9 | pH ceiling and bottleneck multiply the deviation; max-min rule | depends on O5 (pH); structural (max-min) | no |
| D10 | equal-weight pool between classes | structural; size depends on O5 | no |
| D11 | boundary held at rest (currency, symptoms, outside pools) | structural | no |
| D12 | stability judged at equal rates, wrong both ways | structural | no |
| D13 | fold landing set by rates and solver | structural and O9 | no |
| D14 | oscillation read at a midrange of a possibly artefactual cycle | structural and O9 | no |
| D15 | only the branch from rest | structural | no |
| D16 | gene root chosen by the solver (M6) | structural and O9 | no |
| D17 | falling exposure not read (M7) | structural | no |
| D18 | rest unstable under fitted parameters (M4): fitting's, not physiology's | open (no guard registered) | no (fitting causes it) |
| D19 | untreated rest against treated baselines (M2) | structural | no |
| D20 | rest as a cycle (M3) | structural | no |
| D21 | mean-dose reading inexact under saturation; one exposure level | structural and O8 | no |
| D22 | one parameter set for heterogeneous cells and people (surviving parts) | structural | partly |
| D23 | entry edges outside the scaling; occupancy split fixed before the loop | structural; units depend on O4 | no |
| D24 | ramp keeps the input's direction; magnitude may be renormalised | depends on O6, O7 | no |
| D25 | settle guarantee without a contraction | depends on O9 | unclear |
| D26 | fully settled levels against partly adapted states | structural | no |

**On the registered test.** Fitting can absorb a departure for a perturbation held out whole only through parameters
shared with training perturbations, so it absorbs what acts as one fixed transform on every perturbation and little
else (section 2). Almost every departure above depends on the held-out perturbation's own cone, targets, loops or
history, so it is not absorbed. Following the owner's point (3), absorption would not remove a departure in any case.

Quotations keep the repository's text, except that the word the owner asked not to be used is replaced by
"[compound]" in brackets.

## 1. The decided settle point, and the choices the registration leaves open

**The update, by parts** (no registered text writes it as one equation; item 42 (1) writes the built round and adds
"The registered design is otherwise", `PR:4128`):

- 37f (1): "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)" (`PR:3132-3133`);
- 37f (2): "a floor at -1 for every node, activity not being able to fall below zero" (`PR:3133-3134`);
- 37f (3)-(4): a sourced headroom per node, "(maximum - rest)/rest" (37e, `PR:3090`), "a learned headroom per
  relation type as the fallback", and "none where no ceiling exists" (`PR:3134-3136`);
- 37f (5)-(6): "the 0.9 gain clamp removed; ... the bottleneck and the pH ceiling inside the loop" (`PR:3139`);
- the adjacency: "Edge signs and weights as in the built encoder. The forward-cone rule is withdrawn in the commit that
  adds saturation (9.157)" (figure `05b_encoder_as_decided.png`); the input: "Seed sign x magnitude x a positive
  weight per channel, as built" (same figure), with the magnitude becoming occupancy (item 29, `PR:2474`; 37h; `SS:56`);
- the pool: one shared extracellular pool, as built `share_extracellular_pool` replaces the pooled classes' channels
  "by their mean over those classes" (`LRE:1881-1887`); nothing I read changes it;
- the round's two post-loop multipliers as built: `state = state * bottleneck...` (`LRE:1766`) and
  `state = state * self.compartment_ph_weight(settled)` (`LRE:1769`); 37f (6) moves both inside.

A template consistent with those words (derived in `definition` 2.1 and re-read here; not in the repository):
h <- Phi_k(h) = N( P[ sum_r g_r S_r h + E h + (k/N) u ] ), with N the soft saturation (floor -1, ceiling H or none), P
the pool mean and presence mask, E the entry edges, and b and the pH ceiling somewhere inside.

**How it is found and read** (items 40 and 42):

- levels "k / N of the full exposure, k = 1..N", each "solved from the previous level's steady state" (`PR:4004-4012`);
  a gene or allele "is lifelong and has no ramp: it is read at its full level alone, the steady state of 37f reached
  from rest" (`PR:4007-4008`);
- "**Stable** means the relaxation settles on the state; that is stability under equal response rates, which is the
  criterion registered" (`PR:4029-4030`), read since 7 December as "every eigenvalue's real part is below one"
  (`PR:4040-4044`); owner-confirmed in 9.153: "stable means the relaxation settles under equal response rates"
  (`OD:263`);
- a fold: "the next level's relaxation lands on another stable state; the jump ... is kept and flagged"
  (`PR:4030-4032`); a level that does not settle "is read at the centre of the oscillation" (`PR:4032-4034`);
- "the branch from rest is read"; "Left out is a state only another history reaches, such as an earlier dose or a
  stressor" (`PR:4045`, `PR:4050-4052`);
- each symptom's prediction is "its highest logit over the levels" (`PR:4014-4016`); rest is not read
  (`PR:4009-4012`);
- the registered assumption: "The network is taken to settle quickly compared with how fast a [compound]'s exposure
  changes" (`PR:4019-4020`).

**The choices the registration leaves open** (each re-checked against the text above; numbered so the departures can
name them):

- **O1. Node or edge.** 37f puts the floor "for every node" and the sourced headroom "per node"; row 9.81's session
  reasoning of 6 November argues "Saturation belongs to the edge, not the node" and says "Nothing here is ruled"
  (`OD:201`).
- **O2. The form and its slope at rest.** "Michaelis-Menten or Hill" (`PR:3133`); the slope at rest and its tie to the
  ceiling are not registered. The pilot's stand-in, S(x) = (1 + H)/(1 + H e^{-n x}) - 1, is "test values, not sourced,
  registered or physiological" (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:45-47`); it is used below only
  as a test function.
- **O3. The gains once the clamp goes**, and whether 37g ("one with no bound of any kind stays fixed", `PR:3167-3168`)
  reaches them.
- **O4. What scales the adjacency once `forward_cone` leaves**: "no divisor" or a replacement (`refute_evidence` 3.3).
- **O5. Where b, the pH ceiling and the pool mean sit relative to N**, and whether b and the pH ceiling still multiply
  the deviation, as the built lines do.
- **O6. The input's magnitude.** Item 29: "Off-targets all enter the input at their occupancy ... occupancy is the
  magnitude" (`PR:2545-2546`); 37k: "the sourced-ratio version renormalised to 1 per [compound]" (`PR:3367`), as the figure
  `04b_drug_exposure_as_decided.png` draws it ("shares renormalised to 1 per [compound]"; theta 0.80, 0.33, 0.05 giving seeds
  0.68, 0.28, 0.04). The two texts give different magnitudes and I found no text reconciling them.
- **O7. The ramp's axis.** Item 40 (1): "levels evenly spaced in the input's own units" (`PR:4004-4005`); 37k: "Dose
  enters through concentration ... and a concentration sweep gives the multiple readouts" (`PR:3368-3369`); the figure:
  "a sweep of concentration gives the readouts (the ramp, (6))". If the input is occupancy, the two differ (D24).
- **O8. Which concentration is the "full exposure"**: "the [compound]'s therapeutic input under items 37h and 37k"
  (`PR:4005-4006`) names no statistic of a dosing cycle (mean, peak or trough).
- **O9. The solver's step and the fallback.** The prototype the build starts from (9.157 (d), `OD:267`) leaves "the
  relaxation's step size" to the caller (`ER:67-69`) and keeps an Anderson state only where the stepped relaxation
  contracts (`ER:38-41`, `ER:420-440`); item 40 (4) since 7 December reads the continuous-time condition
  (`PR:4040-4044`). Which test and which step the build uses is not settled in what I read.

## 2. What "absorbed by fitting, for a perturbation held out whole" can mean (derived here)

Item 38 (a): "For perturbations held out of training whole (genes by the registered disease-cluster grouping, [compounds] by
item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the unlabelled ones"
(`PR:3591-3594`).

- Everything learned in the decided model is shared across perturbations, or attached to one perturbation's own seed:
  relation gains per channel (O3), the learned headroom fallback "per relation type" (`PR:3135`), the input weight
  "per channel" (figure `05b`), the pH centre "learned per protein" where unsourced (same figure), the occupancy
  fallback's "per-pair offset shrunk toward the class value" (`PR:3219`), and the head (9.158).
- A held-out perturbation's own seed parameters (the offsets of its own target pairs) receive no training gradient,
  because no label of it enters training (`PR:3591-3594`); they stay at their starting values.
- So fitting can absorb a departure for a held-out perturbation only through the shared parameters. **Derived here:**
  that works exactly when the departure acts on every perturbation through one fixed transform that some setting of
  the shared parameters reproduces (for example a common rescaling of the field, `refute_counter` section 1); it works
  in part when the departure depends only on features the held-out perturbation shares with training ones (relation
  types, nodes inside training cones); and it fails when the departure depends on the held-out perturbation's own
  structure (which reactions it removes, its targets' occupancies, the moieties and loops in its cone, the solver's
  path from its input, its dosing).
- The marks below use **yes**, **partly** and **no** in that sense. Because item 38's readings depend only on the
  order of scores within a symptom (and pooled), a departure that keeps every column's order would also be invisible
  to the test; I note where that applies. Following the owner's point (3), a departure that fitting absorbs is still
  listed: absorption makes a parameter an effective number, not a physiological one.

## 3. The departures

Each departure below survives a perfect graph and perfect parameters. Numbers are from `checks_output.txt`,
`checks_b_output.txt`, `m6_search_output.txt`, `m6_verify_output.txt` and `c8_extra_output.txt` in this folder, on
planted test systems; none is a physiological value.

### D1. Inputs combine at a node as one sum through a one-argument saturation; physiology's steady states are balances of rate laws, which multiply and divide

- **Registered form.** Each node's state is N(sum of signed, weighted, gained inputs + input), N the soft saturation
  (37f (1)-(4), `PR:3132-3136`; edges "as in the built encoder", figure `05b`). 37f adds no product term. The one
  product the record chose was written as its linearisation: on row 9.97 the G beta gamma conjunction is "plain
  positive edges weighted by resting Gs activity, the linearisation of the conjunction at rest" (`OD:217`, quoted in
  `definition` 3.5 (2)). Row 9.81's review names the cases of that shape: "a product of two states has no 1-Lipschitz
  bound", "the shape of cases 2 (modulators), 4, 6, 9 and 10" (`OD:201`); the study sheet's case 1 calls competition at
  one site "a ratio" and case 2 a PAM "a product, not a sum" (`SS:367-368`).
- **Derived here: a test any map of this form fails.** If F(x, y) = N(a x + b y) for some N, a, b, then wherever
  F_y is not zero F_x / F_y = a / b, a constant. A product (1 + x)(1 + y) - 1 (enzyme amount times a function of its
  substrate, in fractional units) has F_x / F_y = (1 + y)/(1 + x); a ratio (1 + x)/(1 + y) - 1 (production over
  consumer capacity) has -(1 + y)/(1 + x). Neither is constant (checked at five random points: 0.45 to 1.68), so **no
  N, no gains and no weights make the decided node reproduce either away from rest**. Per-edge saturations do not
  help: a sum f1(x) + f2(y) has F_xy = 0, the product has F_xy = 1.
- **Ceilings tied to another node.** The decided headroom is a constant per node (37e, "Headroom stays one value per
  node", `PR:3102`). Derived here: for v = E g(S) with g's headroom H, the reachable ceiling of v in fractional units
  is (1 + y_E)(1 + H) - 1, so it moves with the enzyme: 1.0, 2.0 and 3.0 at y_E = 0, 0.5 and 1 for H = 1 (checked),
  against the fixed 1.0.
- **Why it survives.** The test above holds for every parameter value, so no best-fit value removes it. It vanishes
  only at first order around rest, where every smooth balance is a weighted sum.
- **Structural** in what is registered (no product or ratio term is registered; 9.97 chose the linearisation).
- **Absorbed for a held-out perturbation: no.** Its size at a node depends on how far that perturbation moves each
  factor of the product, which is its own cone's state; one shared transform cannot track it. It shrinks only where a
  held-out perturbation keeps every factor near rest.
- **Needs a Fable pass:** which of the graph's nodes have steady-state relations of product or ratio form (rate laws,
  binding competition, modulators, complexes), and how far perturbations move both factors at once.

### D2. A complete loss is an additive push, so the lost quantity's partners still move what it carries (M1)

- **Registered form.** "perturbation is a complete knockout at magnitude 1" (`docs/exploration_queue.md:1221`); the loss enters as input -1 at the gene (`SS:56`), and a catalysed reaction is a sum
  of "catalyzed_by (gene -> reaction, +1)" and "substrate_of (metabolite -> reaction, +1, mass action)" (`LRE:53-54`).
  The floor at -1 (37f (2)) is a bound, not a clamp.
- **Derived here, re-checked.** If a reaction's rate is its enzyme amount times a function of its substrates, then in
  fractional units y_v = y_E + gamma(y_S) + y_E gamma(y_S), so at y_E = -1, y_v = -1 whatever the substrate does. The
  decided reaction node is N(-g_E + e y_S + ...), which depends on y_S unless e = 0 (D1's test at y_E = -1). In the
  reaction-substrate loop the model holds (`depletes_substrate`, `LRE:51-53`), with substrate gain e and depletion
  gain d: linear sum y_v = -1/(1 + e d), y_S = d/(1 + e d); exact y_v = -1, y_S = d. At e = d = 0.9: -0.5525 and
  0.4972 against -1 and 0.9; through the stand-in saturation with slope 1 at rest, -0.5351 and 0.4475 (checked).
- **The lost node itself.** A soft floor is reached only as the input sum goes to minus infinity: the stand-in gives
  S(-1) = -0.7616 and S(-3) = -0.9951 (checked). So with a soft N, a knockout seeded at -1 does not sit at the floor,
  and feedback into the seed moves it further (`definition` 3.3, the knockout row). Whether N reaches -1 at a finite
  input depends on O2.
- **Why it survives.** The departure is the form's (a sum where the physiology has a product), not a value.
- **Structural** (the additive input and the absence of a product term are registered); the seed's distance from -1
  also **depends on O2**.
- **Absorbed: no.** The attenuation -1/(1 + e d) depends on each knocked-out reaction's own loop (its substrates'
  shares and consumers), which differs from reaction to reaction; a held-out gene's reactions carry their own factors,
  so a shared gain that fixes one makes another wrong. (The secant result of `refute_counter` 3.1, f(-1) = -1 exactly
  for every Michaelis-Menten edge, re-checked: it holds for a chain fed only by the lost quantity, not where a second
  input enters the node.)
- **Needs a Fable pass:** whether the graph's catalysed reactions follow an enzyme-times-substrate form, and which
  knockouts sit in reaction-substrate loops.

### D3. The membrane potential is a linearised parallel-conductance sum, so a blocked channel's share and the shunt are lost (M5)

- **Registered form.** 9.112, ruled 4 November 2026: conductance edges "with weight g_i |E_i - V_rest| / g_total" and
  pool edges weighted by "the pump-clamped pool sensitivities" (`OD:232`); `VM_c` uses "the parallel-conductance
  (Millman) equation ... in its linearised form, which is exact to first order around the resting state"
  (`mechanistic_pathway_learning/graph/membrane_potential.py:10-16`, quoted in `refute_counter` M5). The row states what
  stays out: "the shunt is a change in the gain of `VM_c`'s other inputs and no edge into a scalar `VM_c` represents
  it, under any option below" (`OD:232`).
- **Derived here.** V = sum_k g_k E_k / sum_k g_k, a ratio. Blocking a fraction f of channel k gives exactly
  dV = -f g_k (E_k - V)/(g_tot - f g_k); the conductance edge gives -f g_k (E_k - V)/g_tot. So a full block is
  understated by the factor g_tot/(g_tot - g_k), which differs by channel: 3.5, 1.27 and 1.08 for test conductances
  (1, 0.3, 0.1) (checked). **No node map on `VM_c` fixes it**: a full block of channel 2 and a 3.6 per cent block of
  channel 0 give the same linear value, 0.8163 mV, and different exact values, 0.8791 and 0.8381 mV (checked). After a
  full block of channel 0 the weight on a change of E_0 should be 0 and stays 0.714 in the linear form, while the
  weight on E_1 should rise from 0.214 to 0.75 (checked).
- **Why it survives.** The ratio is D1's case on the node every electrical edge feeds; parameters cannot make a sum a
  ratio.
- **Structural** (9.112's ruled construction; 37f says the bound on `VM_c` "is computed from the built edges once item
  37 is built", `PR:3150-3152`, and adds no ratio).
- **Absorbed: no.** The factor is channel-specific, and a held-out compound blocking a channel no training compound
  blocks has its own factor.
- **Needs a Fable pass:** which channels the study's compounds block at their occupancy, and their conductance shares.

### D4. Converging routes with different saturation cannot share one node saturation (depends on O1)

- **Derived here.** If N acts on the node's input sum, a node fed by x and y reads N(a x + b y). If physiology
  saturates each route separately, the node reads f1(x) + f2(y) with f1 and f2 of different curvature. Equality for
  all x and y forces, by differentiating, a N'(a x + b y) = f1'(x) and b N'(a x + b y) = f2'(y), so N' is constant
  wherever both inputs vary: N affine and f1, f2 linear. So **a node-level saturation cannot represent two routes
  that saturate differently**.
- **Why it survives.** A statement about the form, for all parameter values.
- **Depends on O1.** With saturation on the edge (row 9.81's unruled reading, `OD:201`), this departure goes and D1
  stays.
- **Absorbed: no.** Which routes a held-out perturbation drives into saturation is set by its own seeds.

### D5. A conserved moiety needs a loop of gain exactly one, which the registered stability test refuses

- **Registered form.** No moiety constraint is registered in 37f, 40 or 42; each form of a moiety is its own node.
  Stability is "every eigenvalue's real part is below one" (`PR:4040-4044`), strictly.
- **Derived here.** Take a two-form cycle A <-> B with mass-action conversions and total T fixed, resting shares a and
  b = 1 - a, and perturb the forward enzyme by y1. In fractional units the linearised system is dy_A/dt =
  (F/A0)(y_B - y_A - y1), dy_B/dt = (F/B0)(y_A + y1 - y_B), so in the decided form G = [[0, 1], [1, 0]]: a loop of gain
  exactly 1, eigenvalues +1 and -1 (checked). Conservation is the eigenvalue 1; the steady state is fixed by
  a y_A + b y_B = 0, giving y_A = -b y1/(1 + b y1), y_B = a y1/(1 + b y1).
  - An eigenvalue of exactly 1 fails "below one", so the decided model must hold the loop below gain 1. Then the
    steady state is unique and, as the leak goes to zero, tends to (-y1/2, +y1/2): it conserves the **unweighted**
    sum y_A + y_B, which equals the moiety only when a = b. At a = 0.2 and a complete loss (y1 = -1) the exact y_A is
    +4.0 (all of T in A) against +0.5 (checked).
  - The floor makes it worse: with y_B = -1 the leaky form gives y_A <= 1 whatever a is.
- **Why it survives.** Exact conservation needs a gain of 1 along a direction for every state, which a soft
  saturation gives at one point at most and the test refuses at that point.
- **Structural** in what is registered (the strict test and the absence of a moiety node; `inventory` (c1) records that
  the alternative, "reduced coordinates with a total node per moiety", is an unruled Opus proposal, `docs/exploration_queue.md:453-456`).
- **Absorbed: no.** The error depends on each moiety's resting shares, and a held-out perturbation that hits a moiety
  carries its own.
- **Needs a Fable pass:** which moieties the graph's subsystems conserve on the timescale read, and their resting
  shares.

### D6. Integral control: perfect adaptation needs a loop of gain exactly one with no saturation on it (depends on O2, O3 and the graph's self-loop rule)

- **Derived here, re-checked against the withdrawn claim.** Integral feedback closed through a loop has isolated roots
  and is accepted by the registered test (`refute_evidence` 2.6): with a self-edge of gain 1 on the integrator, J_Phi
  has eigenvalues 0.5 +- 0.866i (checked). The graph build skips self-loops ("if source == target: continue",
  `mechanistic_pathway_learning/graph/build_physiology_graph.py:437-438`). Without one, a two-node loop z <-> w of gain
  exactly 1 does the same: J_Phi eigenvalues all 0, and the steady state has x = 0 for every input (checked at u = 0.3
  and 0.8).
- **What the decided form does to it.** (i) Any soft saturation on z or w breaks it: with the stand-in (slope 1 at
  rest) x = 0.0155 at u = 0.3 and 0.1768 at u = 0.8, so adaptation fails more the larger the input (checked). The
  integrator must hold a value that cancels the input, which is exactly where a soft N has slope below 1. (ii) A loop
  gain just below 1 leaks: x/u = 0.160 at 0.81 and 0.0195 at 0.98 (checked). (iii) The floor and any ceiling bound
  the integrator, so it cannot cancel an input that needs it below -1 or above its headroom.
- **Why it survives.** Under perfect parameters the gain can be 1 only if O3 allows a gain of exactly 1 and O2 gives
  the integrator nodes an exactly linear N over the range they must cover; a Michaelis-Menten or Hill N is not linear
  over any interval.
- **Depends on O2 and O3** (and the self-loop rule of the graph build); with every registered form of N it is lost.
- **Absorbed: no.** Whether a held-out perturbation's cone holds an adapting node, and how large its input is there,
  is its own.
- **Needs a Fable pass:** where perfect or near-perfect adaptation holds in the graph's systems (`SS:370`, case 4,
  quotes the principle; its reach in the graph is unchecked).

### D7. Signs are fixed per edge by the relation, and `binds` takes one learned sign per channel

- **Registered form.** Signs "as in the built encoder" (figure `05b`): signed relations carry the graph's sign with a
  positive gain, and `binds` alone takes a learned sign shared by its edges ("the learned gain carries the sign",
  `LRE:1264`, read in `definition` 1.4); 37f changes neither (`definition` 3.3, "kept").
- **Derived here.** With N increasing (Michaelis-Menten and Hill both are) and an edge's sign fixed, dPhi_i/dh_j =
  N'(s_i) W_ij has the sign of W_ij at every state. So **a dependence whose sign changes with the state** (a rate that
  rises and then falls with its input) is outside the form for every parameter value. And every `binds` edge in one
  channel has the same sign, so a set of binding edges whose true effects differ in sign is outside it too.
- **Why it survives.** Both are properties of the form; a perfect graph keeps `binds` an unsigned relation, since the
  relation set is the encoder's.
- **Structural.**
- **Absorbed: partly for `binds`, no for state-dependent signs.** The learned `binds` sign is the one training
  prefers; a held-out perturbation whose cone runs mainly through binding edges of the other true sign gets them wrong.
  A sign that flips with state flips at a level set by the held-out perturbation's own input.
- **Needs a Fable pass:** whether any steady-state dependence in the graph changes sign with the state, and how the
  true effects of the `binds` edges divide by sign.

### D8. A floor at -1 on every node also bounds quantities that can change sign

- **Registered form.** "a floor at -1 for every node, activity not being able to fall below zero" (`PR:3133-3134`).
  Reversible reactions are on in the registered encoder (`resolve_registered_defaults`, read in `definition` 1.0;
  `product_opposes`, `LRE:127-139`), and a reaction node's state is its net flux's change (`LRE:51-55`).
- **Derived here.** A net flux v = v_f - v_r can reverse. With v_f = 2 and v_r rising from 1 to 3 the net flux goes
  from 1 to -1, a fractional change of -2 (checked), below the floor. So **the floor forbids reversal of a reversible
  reaction's net flux**, which "activity not being able to fall below zero" does not justify for a net quantity. The
  same holds for any node whose resting value can be crossed through zero. `VM_c` is carried in millivolt-weighted
  edges (`SS:256`), and 37f leaves its bound to be "computed from the built edges once item 37 is built"
  (`PR:3150-3152`), so for it the floor's meaning is open.
- **Why it survives.** The floor's value is fixed, not fitted.
- **Structural** ("for every node").
- **Absorbed: no.** Which reactions a held-out perturbation drives to reversal is its own.
- **Needs a Fable pass:** which reversible reactions in the graph reverse under the study's perturbations.

### D9. The pH ceiling and the bottleneck multiply the deviation, and the bottleneck is a max-min rule (depends on O5)

- **Registered form.** As built both multiply the deviation after the loop (`LRE:1766`, `LRE:1769`); the pH weight
  is the "Fraction of activity a node keeps given the pH shift in its compartment" (`SS:196`), and b is "max over
  routes of min over nodes" (`SS:220`). 37f (6) moves both "inside the loop" (`PR:3139`), place not stated.
- **Derived here.** If w is the fraction of activity kept, the activity's fractional change is (1 + h) w - 1, not
  h w. At a node with no other change and w = 0.5 the first is -0.5 and the second 0; at h = +0.4 they are -0.3 and
  +0.2, of opposite sign (checked). So **a pH shift alone cannot move a node in the deviation reading**. For b: if each
  step's gain scales with its expression (a condition, not a finding), two series steps at 0.5 give 0.25, not the
  minimum 0.5, and two parallel routes at 0.4 give 0.8, not the maximum 0.4 (checked). The encoder's own comment says
  the rule "overstates: ... a contribution that arrived through a thin route is credited at the widest route's
  ceiling" (`LRE:358-361`, read in `definition` 1.1).
- **Why it survives.** The multiplication's target and the max-min rule are forms, not values.
- **Depends on O5** for the pH ceiling (multiplying the activity inside the loop removes it); **structural** for the
  max-min rule (`class_weight_rule` `limiting_step`, registered).
- **Absorbed: no.** b depends on which nodes a perturbation seeds (`LRE:364-366`, read in `refute_evidence` 2.10), and
  the pH effect on the compartments a held-out perturbation moves.
- **Needs a Fable pass:** how expression limits throughput along routes, and which compartments' pH the study's
  perturbations move.

### D10. The pool shared between cell classes is an equal-weight mean of each class's own copy

- **Registered form.** `share_extracellular_pool` replaces the pool nodes' channels of the pooled classes "by their
  mean over those classes" (`LRE:1881-1887`, `.mean(dim=2, ...)`); "One lane's response reaches another only through
  the shared extracellular pool" (`SS:244`). Nothing in 37f, 40 or 9.158 changes it.
- **Derived here.** One physical pool balances the release and uptake of every class, so to first order its change is
  a sum of each class's flux change weighted by that class's share of the pool's turnover; equal weights are the case
  of equal shares. Under 37f the lanes' copies are saturated before (or after) the mean (O5). With the stand-in and
  lane input sums (2, 0): mean of the lanes' saturated values 0.482, saturation of the equal mean 0.762, saturation of
  a 0.9/0.1 share-weighted sum 0.947 (checked).
- **Why it survives.** The weights 1/Q are fixed, not parameters; the order of mean and saturation is a form.
- **Structural** for the equal weights; the size under saturation **depends on O5**.
- **Absorbed: no.** The true shares differ from pool to pool, and a held-out perturbation moving a pool through a
  class whose share differs from 1/Q is misweighted there.
- **Needs a Fable pass:** the classes' shares of the turnover of each shared pool.

### D11. The boundary is held at rest: currency nodes send nothing, symptoms do not feed back, and the outside pools are inputs

- **Registered form.** "a currency node's outgoing edges are dropped" (`PR:1749`; `LRE:35-37`: "receive the response
  but do not pass it on"); symptoms are read by the head and never enter the loop (figure `05b`: the head after the
  steady state); the extracellular ion pools take "weight 0 from neuronal currents at the registered steady-state
  readout, ... the pools kept as inputs" (`OD:232`, ruled 7 November 2026).
- **Derived here.** Any feedback that runs through a node held at rest is cut, so the settle point is the steady state
  of the subsystem with that node clamped. With a perfect graph the currency edges exist and are dropped by the
  encoder, so this survives a perfect graph. Two pieces are **not** departures: a node no path from the seed reaches
  has no steady-state change, and an unseeded entry node stands for a compound not given (`refute_counter` 6.1).
- **Structural** (the currency rule and the readout outside the loop); the pools' weight 0 is ruled as "a
  physiological reading" and is a departure only to the extent the true sensitivity is not zero.
- **Absorbed: no.** Whether a held-out perturbation's response runs through an energy or redox currency, or through a
  symptom that acts back on the physiology, is its own.
- **Needs a Fable pass:** which sensors read currency pools in the graph's systems; which symptoms act back on the
  physiology; the steady-state sensitivity of the outside pools.

### D12. Stability is judged at equal response rates, which misclassifies in both directions

- **Registered form.** "stability under equal response rates, which is the criterion registered, and its dependence on
  unequal rates is disclosed" (`PR:4029-4030`), read as "every eigenvalue's real part is below one" (`PR:4040-4044`);
  owner-confirmed (`OD:263`). The location of a steady state does not depend on rates (`SS:345`, "D cancels at steady
  state"); its stability does.
- **Derived here, checked.**
  - *Called unstable, stable at its rates.* A three-node negative ring loses stability at loop gain 8 under equal
    rates and at 24.2 under rates (1, 1, 10) (checked by bisection on the eigenvalues). With saturation (loop gain 12
    at rest, 14.3 at the steady state) the equal-rate flow cycles with midrange (0.021, 0.163, 0.450) while the flow at
    rates (1, 1, 10) settles at (0.032, 0.076, 0.183) (checked).
  - *Called stable, unstable at its rates.* A zero-diagonal W with every eigenvalue of W - I at real part -0.53 or less
    (stable at equal rates) becomes unstable at rates (7.9, 13.9, 0.057), max real part +0.74 (checked; W in
    `checks_output.txt`, C7b). The decided model reads a steady state there that a system with those rates leaves.
- **Condition** (`refute_counter` 6.4): the first case needs loop gains above sec(pi/n)^n (8 for three nodes), which
  the decided form permits once the clamp goes (O3); whether physiology has such loops is a Fable question.
- **Structural** (the registered criterion).
- **Absorbed: no.** The model holds no rates, so nothing fitted can stand for a held-out perturbation's loops' rates.
- **Needs a Fable pass:** relative response rates in the graph's loops, and their loop gains.

### D13. Where a fold's jump lands depends on the rates and on the solver

- **Registered form.** "where the branch from rest ends at a fold, the next level's relaxation lands on another stable
  state; the jump is what the dynamics do" (`PR:4030-4032`).
- **Derived here.** Steady states do not move with the rates, but basin boundaries (the stable manifolds of saddles)
  do. A jump starts from the old state, which after the fold lies in some basin of the new level. Checked on a
  mutual-inhibition pair (test values): from (0.30, 0.27) the flow lands at (+0.986, -0.986) under rates (1, 1) and
  (1, 10) and at (-0.986, +0.986) under rates (10, 1); the same holds from (0.30, 0.24) and (0.30, 0.20). The decided
  relaxation is the equal-rate one, stepped at a size O9 leaves open, and the prototype confirms an Anderson landing by
  the plain relaxation (`ER:45-47`, coded at `ER:477-490`), whose landing is the map's, not the flow's. A fold whose bistable range lies
  between two levels "is crossed, and the jump kept, without the flag" (`ER:47-50`).
- **Structural** (equal rates) and **depends on O9** (step and solver).
- **Absorbed: no.** Which basin a held-out perturbation's jump enters is set by its own trajectory.
- **Needs a Fable pass:** where the graph's systems have folds within the exposures the labels cover.

### D14. An oscillating level is read at its midrange, from a relaxation whose cycles can be the iteration's own

- **Registered form.** "read at the centre of the oscillation, each node halfway between the highest and the lowest
  value it takes over one cycle" (`PR:4032-4034`). The pilot (history: planted networks, damping 0.5, 27 November
  2026): "The centre read depends on the step size ... 0.876, 0.475, 0.194 and 0.097 at steps 0.1, 0.05, 0.02 and
  0.01" (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:146-147`, read in `definition` 2.6).
- **Derived here, checked.**
  - *A cycle of the iteration, not of the system.* A two-node negative loop (|W| entries 2, input 0.4) has a steady
    state (0.081, 0.160) with J_Phi eigenvalues +-1.968i: the registered test accepts it. The undamped round cycles
    around it with midrange (0.036, 0.006); the stepped relaxation cycles at step 0.5 and settles at step 0.2 or less.
    The prototype's Anderson mixing converges to the steady state in 17 evaluations, and the prototype then rejects it
    because its stepped growth rate (1.97) exceeds 1 (`ER:420-440`), so the prototype would read the cycle's
    midrange (checked).
  - *A saddle read as the state.* For the mutual-inhibition pair started near its saddle, Anderson mixing converges to
    the saddle (eigenvalues +-2.5, rejected as unstable) and the undamped round falls into a two-cycle whose midrange
    is exactly the saddle (0, 0) (checked, `c8_extra_output.txt`). The centre rule would read the unstable saddle as the
    level's state, while the flow at any rates lands on one of the two stable states.
  - *A real cycle's midrange moves with the rates* (D12: at loop gain 30, midrange (0.040, 0.243, 0.681) at equal
    rates against (0.012, 0.075, 0.318) at rates (1, 1, 10), checked), and a midrange is not the time-average of a
    cycle that is not symmetric in time.
- **Structural** (the centre rule, equal rates) and **depends on O9** (which relaxation and step produce the cycle).
- **Absorbed: no.**
- **Needs a Fable pass:** which of the graph's systems oscillate at the exposures the labels cover.

### D15. Only the branch from rest is read; a state reached by another history is left out

- **Registered form.** "Several steady states: the branch from rest is read" (`PR:4045`); "Left out is a state only
  another history reaches, such as an earlier dose or a stressor, which the model does not hold; that is a registered
  limitation" (`PR:4050-4052`); 9.138's search is deferred and would be "a robustness reading" (`PR:4046-4047`,
  `OD:259`).
- **Derived here.** Where the physiology is bistable at an exposure, its steady state is set by its history. The
  decided model fixes one history, a slow rise from rest, for every perturbation and every person.
- **Structural** (registered limitation).
- **Absorbed: no.** A held-out perturbation's population history (earlier courses, stressors) is not a model input.
- **Needs a Fable pass:** which systems in the graph are bistable at the labels' exposures, and what histories the
  treated populations carry.

### D16. A gene's steady state is the one the solver reaches from rest, with no history to define it (M6)

- **Registered form.** A gene "is lifelong and has no ramp: it is read at its full level alone, the steady state of
  37f reached from rest" (`PR:4007-4008`).
- **Derived here.** In a cooperative cone (every effective coupling activating, after sign changes of whole nodes),
  the flow from rest under a constant non-negative input rises monotonically to the lowest steady state above rest at
  any rates, and the plain round and a ramp do the same, so all readings agree. Checked on a two-node positive loop:
  undamped round, flow at three rate sets, a 20-level ramp and the prototype's Anderson mixing (memory 5 and 2) all
  land on the low root (`checks_b_output.txt`, C9). In a mixed-sign cone they need not agree. Checked on a planted
  three-node system (test values, `m6_search_output.txt`, `m6_verify_output.txt`): two states both pass the registered
  test; the flow from rest at four rate sets and Anderson mixing reach (-0.995, -0.031, 0.235) (max real part 0.002,
  |lambda| 4.56), while the undamped round, the stepped relaxation at steps 1, 0.5 and 0.2, and a 20-level ramp at step
  0.5 reach (10, 8.556, -1). The prototype keeps an Anderson state only where the stepped relaxation contracts
  (`ER:432-435`), so it would reject the first and read the second; the registered continuous-time test would keep
  the first.
- **Why it survives.** The choice of root is the solver's, for any parameters; a germline variant's physiological
  history is development, which none of these readings is.
- **Structural** (no history for genes) and **depends on O9** (which solver and step decide).
- **Absorbed: no.** Which root a held-out gene's input reaches is its own.
- **Needs a Fable pass:** whether the systems a germline variant moves are multistable, and what developmental history
  selects the state.

### D17. A falling exposure is not read, so a state that outlasts the compound is not represented (M7)

- **Registered form.** The ramp rises "from 0 to its full exposure" (`PR:4004`); rest is not read (`PR:4009-4012`).
- **Derived here, checked.** In the cooperative loop of C9 (test values) a rising ramp jumps to the upper state at
  input 0.175 and a falling ramp from 0.5 stays there all the way to input 0: the state at zero exposure after the
  course is 20 (the ceiling), not rest's 0 (`m7_check_output.txt`). So **after stopping, the physiology can sit in a
  steady state other than rest**, which the decided reading neither computes nor reads.
- **Structural** (only the rise is registered).
- **Absorbed: no.**
- **Needs a Fable pass:** which labels record states that persist after a compound is stopped.

### D18. Rest can be unstable under fitted parameters (M4); this one is caused by fitting and does not survive physiological parameters

- **Registered form.** The ramp starts from rest (`PR:4006-4007`); nothing in 37f, 37g, 40 or 42 keeps a fitted
  parameter set at which rest is stable.
- **Derived here.** Under parameters that match physiology, rest is stable if the physiology's rest is a stable
  steady state (D20 aside), so this is **not** a departure of the perfect-parameter settle point. It is one of the
  fitted model: with the clamp gone (37f (5)) the fit can move the gains into a region where rest fails the
  registered test, and then no state the ramp reads is a perturbation of a held rest. Separately, a solver issue: in
  the planted system of D16, rest passes the registered test (max real part 0.37) but has |lambda| 4.03, so the
  prototype's stepped test at step 1 would refuse it (`m6_verify_output.txt`).
- **Depends on an open choice**: whether training keeps rest stable is not registered (the owner's, `refute_counter`
  section 10), and the test used (O9).
- **Absorbed: no.** Fitting is its cause, not its cure.

### D19. Rest is the unperturbed reference, while compound labels come from treated people (M2)

- **Registered form.** Headroom is "(maximum - rest)/rest, read at one resting potential" (`PR:3090-3092`); the floor
  is at -1 of rest; a compound label is "an adverse event on a [compound]'s label" (`PR:3592`).
- **Derived here, checked.** Under saturation the response depends on where the system starts. With the stand-in, a
  push of -0.5 changes a node by -0.462 from rest and by -0.282 from a baseline already at -0.5; a push of +0.5 from a
  baseline at +0.5 gives +0.282 against +0.462 from rest (`checks_b_output.txt`, M2). The linear model had no such
  dependence; 37f creates it.
- **Structural** (one rest for every perturbation).
- **Absorbed: no.** Nothing in the model carries an indication or a co-medication, so a held-out compound's treated
  baseline is not representable by any fitted value.
- **Needs a Fable pass:** how far treated populations sit from the reference rest at the nodes their compounds move.

### D20. Rest may itself cycle (M3)

- **Derived here, checked.** If rest is periodic, the response to a held input is periodic and its mean depends on the
  rates. For x' = -k(t) x + u with k = 1 + 0.8 sin(w t), the time-mean of x is 1.666, 1.176 and 0.999 at w = 0.01, 1 and
  100, against 1.000 for the steady state of the mean rate (`checks_b_output.txt`, C10). The decided model has one
  fixed rest and no rates (`SS:345`), so it gives the last of these whatever the period.
- **Structural** (rest is "the zero state", `PR:4132`).
- **Absorbed: no.** Which cycling nodes a held-out perturbation reaches is its own, and the period's ratio to the
  response rates is not a parameter.
- **Needs a Fable pass:** which nodes cycle at rest (the study sheet names "the circadian clock", `SS:374`), with what
  amplitude and period.

### D21. The mean-dose reading is no longer exact under saturation, and the full exposure is one concentration (depends on O8)

- **Registered form.** "Chronic exposure, late adverse event | full fixed point of the mean dose" (`SS:356`); "the
  full exposure is the [compound]'s therapeutic input" (`PR:4005`), levels up to it, maximum over the levels (`PR:4014`).
- **Derived here, checked.** For occupancy c/(c + K) with c swinging +-80 per cent around its mean and K equal to the
  mean, the time-mean occupancy is 0.4545, the occupancy at the mean 0.5000, at the peak 0.6429 and at the trough
  0.1667; after a second saturating step the time-mean is 0.683, the value at the mean 0.762 and the maximum 0.858
  (`checks_b_output.txt`, C11). By linearity the built model's mean reading was exact (`definition` 3.5 (5)); the
  decided one is not. If the full exposure is the mean concentration, the maximum over levels never reaches the
  states the peak passes through.
- **Structural** (one held level per exposure) and **depends on O8** (which concentration).
- **Absorbed: no.** The swing depends on each compound's half-life and dosing interval.
- **Needs a Fable pass:** peak-to-trough ratios of the study's compounds at the target sites.

### D22. One parameter set stands for heterogeneous cells and people: the parts that survive a best-fit parameter

- **Registered form.** One lane per cell class (`SS:244`); "Headroom stays one value per node and not one per region"
  (`PR:3102`); every gating curve read "at the registered -72.6 mV" (`PR:3092`); one parameter set, one settle point
  per perturbation.
- **What does not survive a best fit** (withdrawn, `refute_evidence` 2.7): the scalar loop, where one effective gain
  reproduces the cell mean exactly.
- **What survives, derived here and checked.**
  - *A network.* The mean response operator of two cell populations on a three-node loop needs, as one operator,
    entries off the graph's edges (-0.074, 0.050, -0.050) and self-edges (0.030, 0.025, -0.052) (`checks_b_output.txt`,
    C12a). No parameter of the decided form places weight off the graph or on a self-edge.
  - *Saturation.* The mean of two Hill curves (K 0.3 and 3) is not a Hill curve: the best single fit still errs by
    0.049 on a range of 1.0 (C12b).
  - *People.* Labels record whether an association appears in a population, not the response at one parameter set.
    A share above a threshold can reverse the order of typical responses: typical 1.0 with spread 0.1 gives 0.023 above
    1.2, typical 0.8 with spread 0.5 gives 0.212 (C12c).
- **Structural.**
- **Absorbed: partly.** Where the spread acts as one fixed monotone transform for every perturbation the head absorbs
  it; where it differs between perturbations (a compound cleared by a polymorphic enzyme, 9.107) it does not.
- **Needs a Fable pass:** how heterogeneous the classes and people are in the quantities that set the response.

### D23. Entry edges sit outside the adjacency's scaling, and the occupancy split is fixed before the loop

- **Registered form.** Entry edges are "added on their own: no in-degree divisor, and no part in the mean or the
  mixture across relations" (`LRE:1727`), gain `sigmoid(self.entry_gain_logit)` (`LRE:1708`); "signed `targets`
  edges, which skip the divisor" (`SS:56`); the split by occupancy is "a per-[compound] input weight computed before the loop"
  (`SS:371`, case 5; 37h). The v5 graph takes `clears` edges "from an enzyme to a medication it clears with sign -1"
  (`PR:3376-3377`) and sequestration edges into the compound node (37j), so the compound node moves inside the loop.
- **Derived here, checked.**
  - *A change of the compound's level is spread by the fixed shares.* Physiologically d theta_t / d ln C =
    theta_t (1 - theta_t). With the figure's illustrative occupancies (0.80, 0.33, 0.05), a 10 per cent fall in the
    free level changes them in the proportions (0.386, 0.508, 0.106); the decided split passes it on in the proportions
    of the fixed shares (0.678, 0.280, 0.042) (C13). The most occupied target moves least physiologically and most in
    the decided form.
  - *The level itself is a ratio.* Concentration is input rate over clearance, so a change of clearance acts as
    1/(1 + y_CL) - 1, which D1's test shows no sum through N reproduces.
  - *Units.* Whether a compound's push and an endogenous input at one target are on one scale depends on what scales
    the other edges once `forward_cone` leaves (O4): with no divisor anywhere they are; with a divisor on endogenous
    edges only they are not.
- **Structural** for the first two; **depends on O4** for the third.
- **Absorbed: no.** The theta profile is the held-out compound's own.
- **Needs a Fable pass:** which compounds' levels move with their own effects (clearance, binding) at steady state.

### D24. The ramp keeps the input's direction fixed, and the magnitude may be renormalised (depends on O6 and O7)

- **Registered form.** Levels "evenly spaced in the input's own units", "k / N of the full exposure" (`PR:4004-4011`),
  against 37k's "a concentration sweep" (`PR:3368-3369`); magnitude "occupancy is the magnitude" (`PR:2546`) against
  "renormalised to 1 per [compound]" (`PR:3367`). 37g records that "reading a headroom off an occupancy assumes a response
  proportional to occupancy, which a receptor reserve would break" (`PR:3203-3204`).
- **Derived here, checked.**
  - *Direction.* At a concentration lambda C each target's occupancy is lambda/(lambda + K_t/C), which falls slowly at
    a high-affinity target and in proportion at a low-affinity one. With the figure's values, at lambda = 0.5 the
    occupancies point in the direction (0.749, 0.222, 0.029) and at lambda = 0.1 in (0.846, 0.139, 0.015), while every
    level in the input's units points in (0.678, 0.280, 0.042) (C13). So the levels below full exposure are not states
    the physiology passes through as the concentration rises.
  - *Magnitude.* Renormalised to 1, a compound at occupancies (0.80, 0.33, 0.05) and one at a tenth of them enter
    identically (C13), the input fault the study sheet named for the built model ("154 of 222 [compounds] enter at 1",
    `SS:371`).
- **Depends on O6 and O7.** With the absolute occupancy and a concentration sweep that recomputes it at each level,
  both go; the occupancy-to-activity step (receptor reserve, competition with the endogenous ligand, D1) stays.
- **Absorbed: no.** Both depend on the held-out compound's own affinities.

### D25. Item 42's settle guarantee rests on the contraction the decided design removes

- **Registered form.** "while the gain clamp stands one round contracts by at most q = 0.9 in the max norm, so every
  node settles within (rtol M + atol)/(1 - q) of the fixed point" (`PR:4147-4149`); item 42 (4)'s rule "holds until
  the saturation commit" (`PR:4160`). No tolerance or guarantee for the saturating build is registered in what I read.
- **Derived here, checked.** Near a stable state with round Jacobian J, the distance per unit residual is
  ||(I - J)^{-1}||, unbounded as an eigenvalue nears 1, as at a fold. On a planted fold: 10.7 at 1e-2 from the fold,
  104 at 1e-4, 1035 at 1e-6; a residual of 2e-12 then allows 2.1e-10 and 2.1e-9, above 9.158 (3)'s reach threshold of
  1e-10 (C17). And Anderson mixing "can converge on a fixed point the relaxation itself moves away from" (`ER:38-39`),
  as in D14's saddle.
- **Depends on O9** (no settle rule is registered for the saturating build).
- **Absorbed: unclear.** The error is confined to levels near folds and to whether a node counts as reached; whether it
  moves a held-out prediction is unmeasured.

### D26. Each level is a fully settled state, while physiology during dosing passes through partly adapted ones

- **Registered form.** "The network is taken to settle quickly compared with how fast a [compound]'s exposure changes ...
  It is weakest where the graph holds slow nodes, such as transcriptional and adaptive ones, whose timescales are not
  sourced. Chronic adaptation ... is represented only where the graph holds its edges" (`PR:4019-4023`).
- **Derived here.** With a perfect graph the slow adaptive edges are present, so each level's steady state is the
  fully adapted one. A state passed through before adaptation completes (an early peak that adaptation later removes)
  is then neither a level nor the maximum over levels. This departs in which state is read rather than in the settle
  point itself; it is listed because the owner's criterion is the fit to the physiology the labels record.
- **Structural** (registered limitation; 9.118's design for chronic exposure is open, `OD:238`).
- **Absorbed: no.**
- **Needs a Fable pass:** which nodes are slow against the exposure's rise.

## 4. What is not a departure under a perfect graph and perfect parameters

Re-checked so that the list above does not overstate:

- **Rates do not move where a steady state lies** (`SS:345`; D(h)(Phi(h) - h) = 0 has the same roots for any
  invertible D(h), `refute_evidence` I18). They matter only through D12 to D14 and D20.
- **The unit and scale of h.** With the input weight at the value that makes seeds fractional, the floor and headroom
  mean what 37e says; a perfect parameter set includes that value. (Under fitting nothing forces it, `definition` 2.2.)
- **Nodes no path reaches, and unseeded entry nodes**, are exactly at rest (`refute_counter` 6.1).
- **A complete loss carried along a chain of Michaelis-Menten edges each fed only by the one before** is exact:
  f(-1) = -1 and f(f(-1)) = -1 for every e (checked, C1). D2 needs a second input at the node.
- **Signs at sign-consistent nodes, and dose order along one ramp there**, are kept under any increasing saturation
  (`refute_counter` 3.1, results 1 and 2), so D1 to D4 change sizes there, not signs.
- **Rest unstable (D18)** is not a departure of physiological parameters.
- **One gain per relation**, and every parameter or dimension count, are excluded by the owner and are not used.
- **The per-round readings of the unclamped iteration** are not a prediction (item 40, `PR:3997-4002`).

## 5. Needs a Fable pass

Each is a question about physiology or the literature that decides how large a departure is. None is answered here.

1. Which nodes' steady-state relations are products or ratios of states (rate laws, competition, modulators,
   complexes), and how far the study's perturbations move both factors (D1, D2, D23).
2. Whether the graph's catalysed reactions follow an enzyme-times-substrate form, and which knockouts sit in
   reaction-substrate loops (D2).
3. Which channels the study's compounds block, at what occupancy, and their conductance shares (D3).
4. Which moieties are conserved on the timescale read, with their resting shares (D5).
5. Where perfect or near-perfect adaptation holds in the graph's systems (D6).
6. Whether any steady-state dependence changes sign with state, and the true signs of the `binds` edges (D7).
7. Which reversible reactions reverse under the study's perturbations (D8).
8. How expression limits throughput along routes; which compartments' pH the perturbations move (D9).
9. The classes' shares of each shared pool's turnover (D10).
10. Which sensors read currency pools, which symptoms act back on the physiology, and the outside pools' true
    steady-state sensitivity (D11).
11. Relative response rates and loop gains of the graph's loops (D12, D14, D20).
12. Folds, bistability and oscillation within the exposures the labels cover, and the histories (development, earlier
    courses, stressors) that select a state (D13 to D17).
13. How far treated populations sit from the reference rest (D19), and which nodes cycle at rest (D20).
14. Peak-to-trough ratios at the target sites (D21); heterogeneity across classes, regions and people (D22).
15. Which nodes are slow against the exposure's rise (D26).

## 6. Discrepancies noticed in the repository (recorded, not fixed; this pass is read-only)

1. **Two magnitudes for a compound's input.** Item 29: "occupancy is the magnitude" (`PR:2546`); 37k: "the
   sourced-ratio version renormalised to 1 per [compound]" (`PR:3367`), as figure `04b` draws it. I found no text
   reconciling them (O6, D24).
2. **Two axes for the ramp.** Item 40 (1): "evenly spaced in the input's own units" (`PR:4004-4005`); 37k: "a
   concentration sweep gives the multiple readouts" (`PR:3368-3369`); figure `04b`: "a sweep of concentration gives the
   readouts (the ramp, (6))". If the input is occupancy these differ (O7, D24).
3. **Two stability tests.** Item 40 (4) opens with "**Stable** means the relaxation settles on the state"
   (`PR:4029`) and since 7 December reads the continuous-time condition (`PR:4040-4044`); the prototype keeps an
   Anderson state only where the stepped relaxation contracts (`ER:432-435`). In D16's planted system the two tests keep
   different roots; in D14's two-node loop the prototype would read a cycle where the registered test accepts the
   steady state. (`refute_evidence` 3.4 noted the stale comments at `LRE:1794-1795` and `ER:289-290`.)
4. **What a level reads when Anderson mixing converges on an unstable state** and the relaxation then cycles around it
   is not registered. The prototype reads the cycle's midrange, which in D14's mutual-inhibition case is the saddle
   itself.
5. **The floor "for every node"** (`PR:3133-3134`) is justified by "activity not being able to fall below zero", which
   does not cover a reversible reaction's net flux (D8). I found no text on it.
6. **The pH ceiling and the bottleneck multiply the deviation** as built (`LRE:1766`, `LRE:1769`); 37f (6) moves them
   inside the loop without saying whether they then multiply the deviation or the activity (D9).
