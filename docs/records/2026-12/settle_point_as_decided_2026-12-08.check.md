# Adversarial check of the as-decided settle-point departures (refute)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The adversarial check of the three analyses of the as-decided settle point
> (`settle_point_as_decided_2026-12-08_departures.md`, `settle_point_as_decided_2026-12-08_open_choices.md`,
> `settle_point_as_decided_2026-12-08_held_out.md`), one of six passes of the session's analysis (8 December 2026); the
> filing note of `settle_point_as_decided_2026-12-08.md` (the synthesis) says what the six are, what the owner said, and
> where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (the last lines of its log: the report written, one line corrected, the worktree clean).
>
> **Checked in turn.** No pass checked this check; the synthesis re-read and recomputed what it kept from it.
>
> **Paths and words.** Names of the session's scratch directory in it (`settle_point_1208/`,
> `settle_point_decided_1208/`, "this folder") name its working copy, which is not kept; the filing note of
> `settle_point_as_decided_2026-12-08.md` gives the filed name of each, and its scripts and outputs are under
> `settle_point_as_decided_2026-12-08/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `666599cc` (on `main`). Several of its scripts name the session's worktree
> or scratch folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the
> work folder. Where a quotation of the repository reads "[compound]", the repository has the word the owner asked
> replies not to use; the pass says so in its header.

Opus 5.5, 8 December 2026. Not research: every statement is a repository reading (path:line, quoted), mathematics
derived here (marked "derived here", checked with numpy in refute_checks.py), or an item marked "needs a Fable pass".
Worktree read: record-answers-1208 at HEAD 666599cc, unchanged. Abbreviations: PR docs/preregistration.md,
OD docs/open_decisions.md, SS docs/study_sheet.md, LRE mechanistic_pathway_learning/models/linear_response_encoder.py,
ER mechanistic_pathway_learning/models/exposure_ramp.py.

Scope, from the owner's message relayed by the harness: (1) one gain per relation and any parameter or dimension count
are out of scope; (2) only the as-decided design (items 37f, 37g, 37h, 37k, 40, 42; rows 9.81, 9.112, 9.118, 9.138,
9.153, 9.157, 9.158; the study sheet's as-decided passages); (3) the owner argues a better fit to the true physiology is
what the task needs, so "absorbed by fitting on held-out" is a secondary question.

Quotations keep the repository's text, except that the word the owner asked not to be used is written "[compound]".

## 1. Summary

61 items were checked: 26 departures (`departures.md`), 19 open choices (`open_choices.md`) and 16 held-out items
(`held_out.md`), plus the main finding of `open_choices.md`. Of the 160 quoted fragments, 156 sit at the cited
path:line. The other four are either present with escaped characters or off by a few lines (section 6). Every number
the three reports give was recomputed independently, in `refute_checks.py` and `refute_checks2.py` (outputs
`refute_checks_output.txt` and `refute_checks2_output.txt`). All reproduce except where section 6 says so.

| report | holds | partly | refuted |
| --- | --- | --- | --- |
| departures (26) | 11 | 12 | 3 (D18, D20, D25) |
| open choices (19, plus the main finding) | 15 | 4, plus the main finding | 0 |
| held-out (16) | 8 | 8 | 0 |

**What changes the overall picture** (each derived here and checked):

1. **The "not structural" headline of `open_choices.md` does not hold against the registered text.** Many of its
   "closest in form" options are not options the registration leaves open. They are additions that would need an
   amendment:
   - a product of edge factors (C2 (c), which the report itself calls "not proposed in the repository");
   - a clamp for a complete loss (C4), where the additive input is registered;
   - a state-dependent minimum (C8);
   - the product inside the loop (C15 (d));
   - an explicit adaptive integrator (C16 (d));
   - the conductance law as a node function (C17);
   - the consumer law's inverse (C1).

   D1's ridge test applies to every form the text does register. So the sibling's own section 3.3 is the right
   reading: "On the registered text as it stands, the owner's 'the conclusion is the same' holds."
2. **Some departures disappear under an open choice the registration does leave open.** Several are listed as
   surviving perfect parameters, but go away within the decided form:
   - **D3/C17.** An edge-level Michaelis-Menten map with e_k = 1 - g_k/g_tot reproduces every single-channel block
     exactly (error 1e-14), with the 9.112 slope at rest. What survives is several channels changing at once, the
     product with E_k, and the shunt.
   - **D6.** 9.81 (a) puts saturation only "at the nodes whose mechanism saturates", and with no ceiling the
     Michaelis-Menten map is the identity. So an integrator loop of gain 1 adapts exactly (x = 0) and passes the
     registered test.
   - **D5.** Leaks of 1 - eps a and 1 - eps b recover the share-weighted conservation to first order, and pass the
     test. The 4.0 against 0.5 that D5 reports mixes D1's product term (0.8 against 4.0) with a symmetric-leak
     choice (0.5 against 0.8).
   - **D16.** The planted example is a step artefact. A ramp relaxed by the continuous flow ends where the full-input
     flow ends.
3. **Three departures are refuted as departures of the perfect-parameter settle point:**
   - D18, by its own text (fitting causes it);
   - D20, whose scalar linear example is reproduced for every input by one effective rate, which is the withdrawn
     scalar-averaging kind;
   - D25, which is a numerical tolerance near folds and is engineering, as C14 itself says.
4. **The held-out report's exact absorption needs two corrections.**
   - **It is guaranteed by the toy's construction.** Each symptom is planted from one module and read by a
     one-feature logistic head, so any increasing map of a module's value keeps the ranking.
   - **Its as-decided examples are wrong.** A wrong input weight or entry gain is not a uniform scale once
     saturation is inside the loop: h(0.3u)/h(u) ranges from -0.23 to 0.43 over nodes and perturbations, against
     exactly 0.3 in the linear loop.

   Two further corrections:
   - Its per-member toy omits the per-node output gate (figure 05b, "not changed by item 37").
   - Its sign-flip toy uses the sign of the mean, while 9.158 (8) flips by agreement with the module's centroid.
     Flips still occur under the registered rule (28 of 800 against 23 in a fresh generator), so that mechanism
     survives.
5. **C1's claim is refuted beyond activating loops.** C1 says "MM is concave, so MM loops cannot give a switch above
   a stable rest". It holds only for loops of activating edges. A loop of two Michaelis-Menten repressions with the
   floor at -1 is bistable while rest is stable:
   - hard floor: loop slope at rest 0.979, states (0, 0) and (-1, 1.9);
   - softplus floor: rest eigenvalues +-0.997, a second state (-1.0, 2.0) with eigenvalues +-0.05.
6. **D7's `binds` half is out of scope.** The sign of `binds` edges is the learned relation gain's sign ("the learned
   gain carries the sign", LRE:1264), which is the one-gain-per-relation issue the owner excluded.
7. **D8 is strengthened.** Item 27 (PR:2143-2146) registers that "A perturbation can drive a reversible reaction
   backwards" (the owner: "I don't want to accept a perturbation not being able to reverse the reaction"), while
   37f (2) puts "a floor at -1 for every node". If reversal means the net flux changes sign, these two registered
   texts conflict.

On the owner's point (3): this check agrees with all three reports that absorption by label fitting is not the
criterion. Where it corrects an absorption verdict, it does so only to keep the record accurate.

## 2. Method

- **Quotations.** `refute_cites.py` reads each fragment listed in `refute_cites.txt` at the cited lines of the
  worktree. The output is `refute_cites_output.txt`: 156 of 160 found at the cited lines.
- **Numbers.** `refute_checks.py` and `refute_checks2.py` were written fresh. They do not import the sibling scripts.
  They reuse the siblings' planted values only where a claim is about that planted system: D3's conductances, D13's
  toggle, D14's two-node loop, D16's three-node system and D17's loop. Every value is a test value.
- **The criterion per item**, as the brief sets it:
  - Is the quotation there, and does it say what it is cited for?
  - Is the derivation right?
  - Does the departure survive a best-fit parameter, or an open choice the registration leaves open?
  - Is it about the as-decided design?
  - Is it the one-gain-per-relation issue in disguise?
  - Is the held-out verdict right?
- **Verdicts.** "holds" means correct as stated, apart from minor notes. "partly" means a material part needs a
  correction. "refuted" means it does not stand as a departure of the perfect-parameter settle point, or not as stated.

## 3. Departures (departures.md)

| key | verdict | one line |
| --- | --- | --- |
| D1 | holds | ridge test right; proof skips node-of-edge composites, which reach a product only with an exponential node map |
| D2 | holds | numbers reproduced; it is D1's test at y_E = -1, not an independent departure |
| D3 | partly | single-channel blocks are exact under an edge Michaelis-Menten map (O1); several channels, E_k and the shunt survive |
| D4 | holds | derivation right; depends on O1 as stated |
| D5 | partly | an asymmetric leak gives the weighted total; 4.0 against 0.5 mixes D1's product with a symmetric-leak choice |
| D6 | partly | removable in the decided form: no saturation at a non-saturating node, MM with no ceiling is the identity |
| D7 | partly | state-dependent signs hold; the `binds` sign is the relation gain's sign, excluded by the owner |
| D8 | holds | strengthened by item 27; ambiguity in what "reverse" means is noted |
| D9 | partly | the pH half criticises the built multiplication and goes under O5; `limiting_step` is a code default, not a registered rule |
| D10 | holds | reproduced |
| D11 | partly | currency and pools hold (conditional); symptoms acting back is a graph-scope matter |
| D12 | holds | bounds reproduced in closed form; reverse case found independently |
| D13 | holds | landings reproduced |
| D14 | partly | the artefactual cycle and saddle midrange come from the solver (O9), and the registered continuous-time test accepts the state |
| D15 | holds | registered limitation; a which-state matter |
| D16 | partly | the planted root choice is a step artefact; a flow-relaxed ramp agrees with the flow from rest |
| D17 | holds | reproduced with the continuous flow |
| D18 | refuted | not a departure of physiological parameters, by its own text |
| D19 | partly | reproduced; a comparison-population matter, not a settle-point error for the reference physiology |
| D20 | refuted | the scalar example is reproduced for every input by one effective rate (the withdrawn kind) |
| D21 | partly | the first saturating step is removable under O8; the second step's Jensen gap survives |
| D22 | partly | reproduced; the tail-share part is about the head and labels, not the settle point |
| D23 | partly | the shape is right, but the compound node moves only in 9.107's combined perturbations or self-loops |
| D24 | holds | depends on O6 and O7 as stated; one listed discrepancy may not be one |
| D25 | refuted | numerical tolerance near folds, engineering (C14's own reading) |
| D26 | holds | registered limitation; which state is read |

### D1 holds

- **Quotations.** Present: `PR:3132-3136`, `OD:201` ("a product of two states has no 1-Lipschitz bound"),
  `OD:217` ("the linearisation of the conjunction at rest"), `SS:367-368`, `PR:3102`.
- **Derivation, re-derived.** For F = N(a x + b y), F_x/F_y = a/b. The product (1 + x)(1 + y) - 1 gives
  (1 + y)/(1 + x). At five fresh points this ranges from 0.36 to 9.85, so the sibling's 0.45 to 1.68 is just its
  points.
- **The proof's gap.** The report covers node-only maps and edge-only sums. A node map composed with edge maps,
  N(f1(x) + f2(y)), has nonzero F_xy. 9.81 (3) (edge) and 37f (node) are not exclusive, so this form is not ruled out.
- **Closing the gap** (derived here, checked R1). N(f1 + f2) equals the product exactly only if N^-1 of the product
  is additively separable in x and y. That forces N^-1(z) = c ln(1 + z) + k, that is, N exponential. With
  N = e^s - 1 and f = ln(1 + x) the match is exact (error 4e-16). For the stand-in node (H = 3, n = 1) the needed
  mixed partial is +0.34 to +0.56, not 0. Neither exp nor ln is Michaelis-Menten or Hill, so the claim stands for
  every form 37f (1) names.
- **Moving ceiling.** Reproduced: 1, 2, 3.
- **Scope.** As-decided, and not the gain-per-relation issue.

### D2 holds

- **Numbers.** All reproduced (R2): linear -0.5525/0.4972; tanh on both nodes -0.5351/0.4475; tanh(-1) = -0.7616 and
  tanh(-3) = -0.9951. The stand-in with H = 1, n = 2 is tanh exactly. Michaelis-Menten f(-1) = -1 for every e.
- **Assumption.** The exact y_S = d assumes the substrate has a first-order second sink, so that y_S = -d y_v is
  exact.
- **Relation to D1.** At y_E = -1 the product is -1 whatever y_S is, so this is D1's test, not a separate form fact.
- **The additive seed is registered.** Figure 05b reads "Sustained input u: Seed sign x magnitude x a positive weight
  per channel, as built", and item 42 (1) writes "h = P(sum_r gain_r S_r h + u)" (`PR:4123`). So the "clamp"
  alternative of C4 is a design change (C4 below).
- **Citation.** `docs/exploration_queue.md:1221` is a queue entry, not registered text. `SS:56` ("-1 for a loss")
  carries the as-decided seed.

### D3 partly

- **Numbers.** Reproduced (R3): factors 3.5, 1.2727, 1.0769; 0.8791 against 0.8381 at the same linear 0.8163.
- **What is wrong: "no node map fixes it" is true only for node-level saturation** (derived here). One channel's
  conductance change by a fraction x gives
  dV = (E_k - V0) s x/(1 + s x), with s = g_k/g_tot.
  That is a Michaelis-Menten edge map f(x) = e x/(1 + (1 - e) x) with e = 1 - s, times a weight
  g_k (E_k - V0)/(g_tot - g_k). Its slope at rest is g_k (E_k - V0)/g_tot, which is 9.112's ruled weight.
  - Checked for blocks and openings of each channel: maximum error 1.4e-14.
  - So under O1 = edge, with 9.81 (3)'s per-edge constant ("A saturation constant belongs to one ligand acting on one
    protein", `OD:201`), the single-channel understatement and its channel-specific factor are removed. The edge's
    ceiling is (g_tot - g_k)/g_k.
- **What survives:**
  - several conductances changing at once: ch0 full and ch1 half give exact 60.57 mV, against 65.54 for the sum of
    the exact edge maps and 10.82 linear;
  - the E_k route after a block (a product of states, D1);
  - the shunt (`OD:232`, "no edge into a scalar `VM_c` represents it").
- **Classification.** "structural in what is registered" should read "depends on O1 for single-channel changes;
  structural for the rest". The same correction applies to C17.

### D4 holds

The derivation (a N' = f1', b N' = f2', hence N affine) is right for a, b not 0 on an open set. It depends on O1, as
stated.

### D5 partly

- **The exact algebra is right** (R4): y_A = -b y1/(1 + b y1) = +4.0 at a = 0.2, y1 = -1, and the gain-1 cycle has
  eigenvalues +1 and -1.
- **"In the symmetric-leak limit it conserves the unweighted sum" is not forced** (derived here, checked).
  - Take the edges A <- r_A(y_B - y1) and B <- r_B(y_A + y1), with r_A = 1 - eps a and r_B = 1 - eps b.
  - As eps goes to 0 the fixed point tends to y_A = -b y1. That is the linearised weighted solution: a y_A + b y_B
    equals 1e-7, and the largest |eigenvalue| is below 1, so the state passes the registered test.
  - The leaks are edge weights, not relation gains, so this is not the excluded topic. Whether "perfect graph"
    includes such weights is the definitional question D5 raises.
- **The headline mixes two effects.** "4.0 against 0.5" is:
  - D1's product term, 0.8 against 4.0 (linearised exact against exact);
  - the symmetric-leak choice, 0.5 against 0.8.

  The moiety-specific error, as distinct from D1, is the second, and it is removable within the form.
- **What survives in the moiety part:**
  - the strict test refuses the exact gain-1 loop;
  - with the exact edges kept, the decided reading still lands on the unweighted sum, by another route. The undamped
    round two-cycles between (1, -1) and (0, 0) (R4), and the oscillation rule (`PR:4032-4034`) reads its midrange,
    (0.5, -0.5).
- **Not reproduced.** "The floor caps y_A at 1 when y_B = -1" could not be derived here. With y_B = -1 the leaky edge
  gives y_A = r_A(-1 - y1) <= 0 for y1 >= -1. It is not used below.

### D6 partly

- **Numbers.** Reproduced (R5): eigenvalues 0, x = 0.0155 and 0.1768, x/u = 0.1597 and 0.0195.
- **It does not survive best choices within the decided form.**
  - 37f is 9.81's option (a): "a saturating map inside the loop at the nodes whose mechanism saturates, chosen by
    mechanism annotation rather than learned" (`OD:201`). An integrator node needs no saturating map.
  - Even with one, 37f (4) gives "none where no ceiling exists". In that limit Michaelis-Menten tends to e = 1, which
    is the identity on [-1, infinity).
  - With the identity on z and w, x = 0 exactly (R5), and the z <-> w loop has eigenvalues 0, which pass "real part
    below one".
- **What it needs:** a gain of exactly 1 (O3; C6 (b) or (c)), and an integrator that does not have to cross the
  floor.
- **Wording.** "Under any MM or Hill N, adaptation is lost" is true only for e < 1. The JSON's "depends on an open
  choice" is right, but section 1 of departures.md counts D6 among the 25 that survive perfect parameters, which it
  does not.

### D7 partly

- **State-dependent signs hold.** With an increasing N, dPhi_i/dh_j = N' W_ij keeps the sign of W_ij, so a
  non-monotone dependence is excluded for every parameter value.
- **The `binds` half is out of scope.** In LRE:1262-1264 every `binds` edge gets sign +1 and "the learned gain carries
  the sign". So "one learned sign per channel shared by its edges" is the sign of one relation gain shared across a
  relation's edges. That is the one-gain-per-relation issue the owner excluded.

### D8 holds (strengthened)

- **The arithmetic is right:** -2.
- **New citation.** Item 27, `PR:2143-2146`: "A perturbation can drive a reversible reaction backwards:
  `product_opposes`, product -> reaction at -1 (the owner, 13 October 2026: ... "I don't want to accept a
  perturbation not being able to reverse the reaction")". Against it, 37f (2) has "a floor at -1 for every node".
- **The conflict depends on a reading.** LRE:125-131 describes reversal as "makes the rate deviation negative and the
  reaction runs in reverse against its baseline". That can be read as a sign change of the net flux, which the floor
  forbids, or as a negative deviation, which it allows.
- **Unit.** The node's unit also depends on 9.110's fractional reading, which is open.
- **Needs a Fable pass:** none beyond the sibling's. Which reading of item 27 the owner meant is the owner's.

### D9 partly

- **The pH half criticises the built multiplication.** `state = state * self.compartment_ph_weight(settled)` is
  LRE:1769, which multiplies the deviation. 37f (6) only says "inside the loop" (`PR:3139`). Under O5's option that
  multiplies the activity or the throughput (C9), "a pH shift alone cannot move a node" no longer holds. So this half
  does not survive a best choice.
- **The bottleneck is not a registered rule.** `limiting_step` is the code default (LRE:731), and
  `configs/registered_rules.json` has no `class_weight_rule` entry (grep empty). It is as-decided only through
  `SS:220` ("as built; item 37f (not built) moves it inside the loop").
- **The series/parallel comparison rests on a premise** ("each step's gain scales with expression"), which needs a
  Fable pass. Arithmetic reproduced.

### D10 holds

Reproduced: 0.4820, 0.7616, and tanh(1.8) = 0.9468. Item 42 (1) registers P as "the extracellular pool's mean"
(`PR:4123-4124`).

### D11 partly

- **Currency nodes and outside pools hold**, conditionally (`PR:1749`; LRE:35-37; `OD:232`).
- **"Symptoms do not feed back" is a graph-scope matter.** Under a perfect graph, a symptom's physiological
  consequences (a fluid or electrolyte loss, say) would be graph nodes. The head reading symptoms outside the loop is
  then a readout, not a cut feedback.

### D12 holds

- **Bounds.** For prod(s + d_i) + k d1 d2 d3 = 0, the Hurwitz bound is (sum d)(sum d_i d_j)/(d1 d2 d3) - 1: 8 at equal
  rates and 24.2 at (1, 1, 10) (R7, checked either side). By AM-GM the bound is at least 8, with equality only at
  equal rates (C13 says Cauchy-Schwarz; it is AM-GM).
- **Reverse case.** Found with a fresh seed: max real part -0.841 at equal rates, and +0.248 at rates
  (0.061, 5.97, 0.726).
- **Not re-run:** the saturating-ring midranges.

### D13 holds

Landings reproduced (R8). The prototype's confirmation by the plain relaxation (ER:45-50) is built code and an O9
matter. The rate dependence is the structural part.

### D14 partly

- **Numbers.** Reproduced (R9): steady state (0.0805, 0.1597); J_Phi eigenvalues +-1.968i, so the continuous-time
  eigenvalues are -1 +- 1.968i; undamped midrange (0.036, 0.006); step 0.5 cycles, step 0.2 or less settles; the
  equal-rate flow converges.
- **The artefact comes from the solver, not the registered text.** Under the registered continuous-time test
  (`PR:4040-4044`) the state is stable. The artefactual cycle appears only if the build relaxes by the undamped round
  or keeps the prototype's stepped test (ER:432) - O9. The saddle midrange of the toggle (c8_extra) is the same O9
  issue.
- **What is structural:** equal rates in a real cycle, and midrange against time-average.

### D15 holds

`PR:4045` and `PR:4050-4052`. It concerns which state is read, not the settle point.

### D16 partly

- **The example is a step artefact** (R10). In the planted mixed-sign system, these all end at (-0.995, -0.031,
  0.235):
  - the flow from rest at the full input, at four rate sets;
  - a 20-level ramp with each level relaxed at step 0.05;
  - a 20-level ramp with each level solved by the continuous flow.

  Only the undamped round and steps of 0.5 or more reach (10, 8.556, -1).
- **So "a 20-level ramp reaches the other root" is a coarse-step result.** At O9's continuous-time limit, the gene
  reading (the flow from rest) and a ramp agree here.
- **What survives:** the absence of a developmental history (structural; D15's kind) and the rate-dependence of
  basins (D13). No example was found here of flow and flow-ramp disagreeing.
- **Rest numbers.** Reproduced: eigenvalues -0.746 and 0.373 +- 4.018i, |lambda| 4.035.

### D17 holds

Reproduced with the continuous flow per level: 20 after the rise, 20 after the fall to u = 0 (R11). It concerns which
state is read.

### D18 refuted (as a departure)

Its own text: "this is not a departure of the perfect-parameter settle point". It stands as a fitting risk with no
guard registered, plus an O9 test mismatch. Rest eigenvalues reproduced.

### D19 partly

- **Numbers.** Reproduced: -0.4621 from rest, -0.2815 from a baseline at -0.5.
- **What it is.** For the reference physiology the settle point is not wrong. The departure is between the reference
  rest and the populations the labels come from, which is a comparison-population question.
- **When it holds.** Only if "the physiological settle point" means the treated population's.

### D20 refuted (as shown)

- **The example is of the withdrawn kind.** In x' = -k(t) x + u the time-mean is linear in u. One effective constant
  rate reproduces it for every input: k_eff = 0.6005, 0.8502 and 1.0000 at w = 0.01, 1 and 100 (R12). That is the
  scalar-averaging kind that refute_evidence 2.7 withdrew ("one effective gain reproduces the cell mean exactly").
- **What would be needed.** A cycling rest would be a departure only through a network or saturation. Neither is
  shown.

### D21 partly

- **Numbers.** All reproduced: 0.4545, 0.5, 0.6429, 0.1667; after tanh 0.6830, 0.7616, 0.8580.
- **The first step is removable under O8** (derived here). An effective concentration, 0.833 here, reproduces the
  time-mean occupancy exactly. So the occupancy Jensen gap is removed by the choice O8 leaves open.
- **What survives:** the second saturating step, 0.7206 at the mean occupancy against a time-mean of 0.6830.
- **Citation.** `SS:356` is the study sheet's "Label class | Equilibrium it reads" table. It is not marked
  as-decided.

### D22 partly

- **Numbers.** The Hill-mixture error 0.0492 is reproduced (n = 2 curves, amplitude free; refute_checks2). The tail
  shares 0.0228 and 0.2119 are reproduced. G_eff was not re-run.
- **Part (c) is about labels and the head.** Labels pooled over people read a tail share, which is a matter of the
  head and the labels, not of the settle point.
- **Parts (a), (b) and (d) hold.**

### D23 partly

- **Numbers.** Reproduced: theta(1 - theta) shares 0.373/0.516/0.111; a 10 per cent fall gives 0.386/0.508/0.106;
  fixed shares 0.678/0.280/0.042.
- **When the compound node moves.** The `sequesters` and `clears` edges are the only edges that "end on a
  [compound]'s node". They are "silent in a perturbation that leaves the carrier or the enzyme at rest"
  (`mechanistic_pathway_learning/graph/drug_entry_nodes.py:83-87`). `PR:3390-3395` keeps them silent "Until the
  combined perturbations enter the confirmatory loss by default, as decision 9.107 (a) rules".
- **So the departure arises in two places:** 9.107's combined perturbations, and loops where a compound moves its
  own carrier or clearing enzyme. Departures.md does not state that limit.
- **Inherited sub-parts:** the "ratio" part is D1's, and the unit part is O4's.

### D24 holds

- **Numbers.** Reproduced: (0.7491, 0.222, 0.0288) and (0.8456, 0.1389, 0.0155).
- **One listed discrepancy may not be one.** Discrepancy 2 of departures.md section 6 ("input's own units" against
  "concentration sweep") may not be a conflict. 37k says "Dose enters through concentration" (`PR:3368`), so the
  input's own unit can be the concentration.
- **The real tension.** It is between 37k's "renormalised to 1 per [compound]" and any ramp: renormalising at each
  level makes every level's total input 1.

### D25 refuted (as a departure)

- **It is a solver tolerance.** The distance a residual leaves near a fold is a property of the solver's tolerance,
  not of the settle point. C14 says the same: "This is numerical and changes no form ... The fix is engineering".
- **Numbers are system-specific.** The 1/sqrt(distance) scaling holds: the saddle-node normal form gives 5, 50 and
  500 (R15) where D25's system gives 10.7, 104 and 1035.

### D26 holds

A registered limitation (`PR:4019-4023`; `OD:238`). It concerns which state is read, as departures.md says.

**Absorption verdicts in departures.md.** These are reasonable for the owner's purpose. Two general notes:

- "no" is too strong where a departure is first-order small near rest and the held-out cone runs through nodes that
  training cones share (38.8 per cent of a held-out compound's targets, `PR:1915-1918`). There, fitted shared
  parameters can compensate on average. "partly" is the better mark for D1, D2 and D4 in that regime.
- None of this changes the departure itself.

## 4. Open choices (open_choices.md)

| key | verdict | one line |
| --- | --- | --- |
| main finding (notes, 3.2) | partly | many "closest" options are additions needing an amendment, not open options; section 3.3's reading is the right one |
| C1 saturation_form | partly | derivations reproduced; "MM loops cannot give a switch above a stable rest" fails for double-negative loops |
| C2 saturation_place | holds | K3 reproduced; (c) is an addition, as stated |
| C3 slope_at_rest | holds | the MM tie e = H/(1+H) is right; the (i)/(iii) contrast borders the excluded topic |
| C4 floor_and_complete_loss | partly | numbers right; "input or clamp" is not open, since the additive input is registered |
| C5 headroom_attachment | holds | K5b, Brouwer and the moiety ceiling are right |
| C6 relation_gain_transform | holds | (d) is drawn on figure 05b ("or stays fixed if it has none") |
| C7 adjacency_scaling | holds | K6 reproduced; unit weights are not a perfect graph, as stated |
| C8 bottleneck_place | holds | K4 reproduced |
| C9 ph_ceiling_place | holds | K13 reproduced (1.4558) |
| C10 input_scale_and_unit | holds | quotations right; the renormalisation tension is real |
| C11 ramp_level_formation | holds | K12 reproduced; the "input's own units" can be concentration |
| C12 gene_branch | holds | D16's system (R10) is a non-cooperative case where flow and flow-ramp agree |
| C13 stability_rates | holds | K8 and K10 reproduced; "Cauchy-Schwarz" should read AM-GM, and the ring statement is ring-specific |
| C14 settle_tolerance | holds | numerical, not physiological, as it says |
| C15 product_of_states | holds | (d) is an addition; case 9 is ruled linearised (`OD:217`) |
| C16 chronic_adaptation | holds | quotations right |
| C17 membrane_potential | partly | "L fails for a channel" is false under C2 (b) with e = 1 - g_k/g_tot (R3) |
| C18 pool_mean_place | holds | derivation right |
| C19 medication_node | partly | quotes `PR:3395` without its condition; under 9.107 (a) the clears edges are live |

### The main finding: partly

The notes say: "Most of the owner's statement, applied to the as-decided design, comes from which options the open
choices take. It is not structural."

- **That is true only if "open choice" includes designs the registration does not name.** Of the "closest in form"
  options listed in section 3.2, these are not in the registered text:
  - C1's consumer inverse ("not among the registered options", its own words);
  - C2 (c) ("not proposed in the repository");
  - C4's clamp (the additive input u is registered: figure 05b; item 42 (1), `PR:4123`);
  - C8's state-dependent minimum (b is "structure-only" as built, LRE:365, and 37f says only "inside");
  - C15 (d);
  - C16 (d) (9.118's design is open, but a per-node integrator is a new mechanism);
  - C17's node law (9.112 ruled the linearised edges).
- **Within what is registered**, D1's ridge test and this check's closing argument hold for every map 37f (1) names.
- **The report agrees with itself here.** Its section 3.3 concludes: "On the registered text as it stands, the
  owner's 'the conclusion is the same' holds." The notes' "It is not structural" contradicts that.
- **The defensible reading:** structural for the registered text, and removable for many shapes only by amendments
  that section 3.2 lists.
- **Equal rates are registered** (C13), not open. Sourced rates would be an amendment of 9.153, which the owner
  confirmed (`OD:263`).

### C1 partly

- **Reproduced:**
  - Michaelis-Menten f(-1) = -1, f'(0) = e, ceiling e/(1 - e) = 3;
  - Hill slope 1.5 at n = 2, theta = 0.25;
  - E1, the stand-in equals the Hill law in ln(1 + x) (4e-16);
  - S(-1) = -0.4621, and an input of -5.293 for -0.99;
  - the stand-in two-node loop's roots 0, 0.396 and 2.456;
  - no positive root in activating MM loops;
  - consumer-inverse slopes 1.25, 2 and 10.
- **Refuted sub-claim.** "MM is concave, so MM loops cannot give a switch above a stable rest" (notes), and table
  3.1's "MM alone cannot give it above rest". The concavity proof covers compositions of increasing maps only. A
  positive loop of two repressions behaves differently (R16, R16b):
  - With a hard floor at -1, e = 0.5 and gains (2.06, 1.9), the loop slope at rest is 0.979, so rest is stable. A
    second steady state sits at (-1, 1.9), with node B at 1.9 above rest.
  - With a softplus floor (k = 8), e = 0.2 and gains (12.35, 2.0), rest has eigenvalues +-0.997 and a second stable
    state sits at (-1.0, 2.0) with eigenvalues +-0.05. The gains are unclamped, as 37f (5) allows.

  So Michaelis-Menten edges with the registered floor can represent a switch.
- **Still right:** the consumer-inverse point (convex, slope 1/(1 - rho), not on the table).

### C2 holds

- **Reproduced (R17):**
  - (-1, 0.5): exact -1, edge-additive -0.75, node -0.70;
  - (-1, 2): -1, -0.333 and +0.20;
  - (+0.5, -0.5): -0.0625 against +0.125.
- **K3b.** The value -0.345 is reproduced with the stand-in at H = 1, n = 1 on the reaction only (R17b: -0.3453).
  With H = 3 on both nodes it is -0.4367. The report does not state which, but the claim ("the floor does not
  restore L in a loop") holds either way.

### C3 holds (scope note)

- **The form statement is right.** Under Michaelis-Menten the slope and the ceiling are one number, e = H/(1 + H).
- **Scope.** Whether an edge's weight carries a per-edge elasticity, as against a per-relation gain, borders the
  owner's exclusion. The report treats it only as what a weight means, and 9.81 (4)'s objection (the share's divisor)
  lapses with C7 (a). Nothing in it argues from counts.

### C4 partly

- **Numbers reproduced** (K7, K3b).
- **(ii) is not open.** "Whether a complete loss enters as an additive input ... or as a clamp" is settled in the
  registered text: the input is additive. Figure 05b reads "Sustained input u: Seed sign x magnitude x a positive
  weight per channel, as built", and item 42 (1) writes "h = P(sum_r gain_r S_r h + u)" (`PR:4123`).
- **So the clamp is a design change.** It is the closest form, but it needs an amendment. (i), how the floor is
  enforced, is open.

### C5 to C16 hold

Notes:

- **C5.** K5b reproduced: 0.5263, and a = 1.1 grows as 1.21^k. Under 37g the per-relation-type fallback, if it has no
  evidence bound, "stays fixed" (`PR:3167-3168`; figure 05b). C5 (iii) says so.
- **C7.** "Contradicts the code's own reading" refers to the docstring of the in-degree normalisation that is being
  withdrawn (LRE:55-56), not to the as-decided design.
- **C11.** K12 reproduced (0.225 against 0.692). As under D24, "the input's own units" may already be the
  concentration (`PR:3368`).
- **C12.** "No example is built" of a non-cooperative difference. D16's system, run here with flow-relaxed levels,
  is a non-cooperative system in which (b) and (c) agree (R10). No counterexample was found.
- **C13.** K8 is reproduced, and K10 (midrange -0.375, mean 0) is right. The bound's rise under unequal rates is
  AM-GM, not Cauchy-Schwarz, and it is specific to the ring: D12's reverse case shows unequal rates can destabilise a
  state that equal rates call stable.
- **C14.** Right as a numerical note. Like D25, it is not a physiological departure.
- **C15.** Case 9 is ruled as the linearisation (`OD:217`), so for case 9 the departure is structural, not open.

### C17 partly

- **"L fails for a channel" is false for single-channel changes under C2 (b).** An edge Michaelis-Menten map with
  e_k = 1 - g_k/g_tot and weight g_k (E_k - V0)/(g_tot - g_k) is exact for every single-channel block or opening,
  with 9.112's slope at rest (R3; error 1e-14). The factor 1.4286 at a share of 0.3 is reproduced.
- **What survives:** simultaneous changes (60.57 exact against 65.54 for the edge sum), the E_k product and the shunt.
- **The closest option is an addition.** The conductance law as a node function is not a registered option, since
  9.112 ruled the linearised edges.

### C18 holds

### C19 partly

- **The quotation is cut.** `PR:3395` is quoted as "silent in every perturbation of the study". The sentence
  (`PR:3390-3395`) begins "Until the combined perturbations enter the confirmatory loss by default, as decision
  9.107 (a) rules (7 December 2026; not yet built ...)".
- **As decided, the `clears` edges are live** in 9.107's combined perturbations (figure 04b: "a clearing enzyme's
  allele seeded with a medication ... enters the confirmatory loss by default"). So the clamp-or-state choice matters
  in the study's own perturbations, not only in loops.
- **The rest holds:** edges carry deviations, and a medication's rest is 0.

## 5. Held-out items (held_out.md)

| key | verdict | one line |
| --- | --- | --- |
| claim_and_split | holds | quotations right; 37g's learned affinities are receptor-level and shared, so 37h's offsets are the one per-perturbation set |
| uniform_module_errors_absorbed | partly | exactness is built into the toy; the decided examples (input weight, entry gain) are not uniform under saturation |
| per_member_shared_errors | partly | the toy omits the per-node output gate, which can absorb feature-predictable per-node scale |
| flip_signs_under_distortion | partly | the toy uses the sign of the mean; 9.158 (8) uses the centroid, under which flips still occur |
| perturbation_specific_errors | holds | the loss factors are reproduced; the factor is per reaction and recurs across perturbations of that reaction |
| occupancy_offsets_37h | holds | `PR:3218-3219` |
| unexercised_mechanisms | partly | the per-relation-type fallback is widely shared, and under 37g may be fixed; item 25 makes targets unseen, not shared parameters |
| unreached_nodes | holds | `PR:3916`, `PR:3942-3945` |
| profile_cos_invariance | holds | an identity |
| not_sufficient_reporting_structure | partly | toy G' omits the registered propensity (34d) |
| split_leak_channel2 | holds | `target_held_out_split.py:20-35` |
| checks_against_physiology | holds | spot-checked (`RMM:1970-1971` default 0.0; record status "not evidence") |
| ground_truth_on_disk | holds | confirmed on disk |
| units_before_sizes | partly | "absorbed: yes" fails once saturation is inside the loop |
| verdict | partly | the "70-80 per cent wrong with an identical score" rests on linear distortions and the one-module toy |
| discrepancy_unstamped_coverage_page | partly | no graph or date (holds); first added in 7b778077, not c68573cd |

### claim_and_split holds

- **Quotations.** All present: `PR:3587-3591`, `PR:3591`, `PR:3609`, `PR:1874-1878`, `PR:1915-1918`, `PR:1978-1980`,
  `PR:2665-2666`, `PR:3187-3188`, `PR:3218-3219`, `PR:3916`, `PR:3942-3945`, and `OD:268` (14) and (4).
- **37g's learned affinities are receptor parameters.** "HTR1A's clamp runs from 0.2 nM to the null bound's 9 nM";
  "D2 is learned inside its measured occupancy range ... a headroom of 8.1" (`PR:3190-3204`). So they are shared, and
  the claim that 37h's offsets are the one per-perturbation set holds.

### uniform_module_errors_absorbed partly

- **The exact zeros are guaranteed by the toy.** The toy's docstring: "Symptoms are planted from fixed modules of x*
  through a noisy-OR of one module each", and the head is "a scale and a bias per symptom on its module's value"
  (`held_out_toys.py`). A one-feature head ranks identically under any increasing map, so A1, A4' and A5 are zero by
  construction. That does not show the decided head (links across modules, 9.158 (16); attention keyed on |v|,
  9.158 (18)) absorbs them exactly. The decided head has a scale per module, so a per-module scale is still
  representable. "Exact" is the toy's word, not a property of the head.
- **The decided-design examples are wrong** (derived here, R18). "a wrong input weight or entry gain" acts before the
  saturation inside the loop. In a saturating loop, h(0.3u)/h(u) ranges from -0.23 to 0.43 over nodes and
  perturbations, while in the linear loop it is exactly 0.3. So in the as-decided design a unit error is a per-node,
  input-size-dependent distortion (A3's kind, not A1's). It also changes which nodes meet the floor and the ceiling.
  It is not absorbed exactly.
- **The central point stands.** Absorbed in the score is not absorbed in the state, and H1 cannot certify physiology.

### per_member_shared_errors partly

- **The toy omits the per-node output gate.** The encoder output is "field = (h . W) (.) sigmoid(node features . G +
  g)", "not changed by item 37" (figure 05b; LRE:1113-1117, `output_gate = nn.Linear(node_features...)`). That is a
  per-node factor learned through shared weights, and it can absorb a per-node scale error to the extent node features
  predict it. Above 1 it can only do so relative to the module's scale.
- **So the claim is overstated.** "Not representable by any shared head or encoder parameter" should read "not
  representable except through the node gate, as far as node features predict the error". The size of that absorption
  is unmeasured.

### flip_signs_under_distortion partly

- **The registered rule.** 9.158 (8): "a member's profile is flipped where needed to agree in sign with the module's
  centroid before the centroid is formed", and "A member's value is multiplied by the sign (8) gives it against the
  module's centroid" (`OD:268`). The toy flips by "the sign of each member's mean over the training rows"
  (`held_out_toys.py`), which is not that rule.
- **Under the registered rule, flips still happen.** sign(x)|x|^0.5 changed 28 of 800 centroid signs in a fresh
  generator, against 23 of 800 by the mean rule (R18b). So the mechanism survives. The toy's 121 of 800 and -0.122
  belong to the unregistered rule.

### perturbation_specific_errors holds

- **Reproduced:** -0.552, -0.917, -0.787 (R2). Toy B was not re-run.
- **Note.** The complete-loss factor belongs to the knocked-out reaction's loop, so it recurs across perturbations
  that remove the same reaction. It is perturbation-specific only as far as genes knock out different reactions.

### unexercised_mechanisms partly

The tanh expansion is right (R18). Three corrections:

1. **The fallback is shared widely.** 37f (4)'s fallback is per relation type, shared by every unsourced node of that
   type. Any training perturbation that pushes any such node near its ceiling exercises it.
2. **Under 37g it may not be learned at all.** A parameter "with no bound of any kind stays fixed" (`PR:3167-3168`;
   figure 05b: "or stays fixed if it has none"). If the fallback has no evidence bound, it stays at its start in both
   splits, and toy C's random-split absorption does not apply.
3. **Item 25 makes targets unseen, not shared parameters.** "puts a mechanism the model never trained on into every
   held-out [compound]" (`PR:1888-1889`) refers to targets. The parameters that set a held-out target's response
   (relation gains, headroom fallbacks, receptor affinities) are mostly shared and exercised elsewhere. Only
   target-specific quantities (37h's offsets; a 37g affinity at a receptor no training compound reaches) are
   unexercised by construction.

### not_sufficient_reporting_structure partly

- **The logic is right.** If labels carry structure that is not physiological, label fitting can reward a displaced
  settle point.
- **Toy G' omits the registered device.** It leaves out the labelling propensity with "one popularity slope"
  (`PR:2665-2666`) that the decided likelihood uses to absorb popularity. With rho as the popularity, that slope would
  be expected to take up the displacement. So the toy shows the effect only for reporting structure the propensity
  misses, which the report says is unmeasured.

### units_before_sizes partly

- **"Absorbed: yes" fails** (R18). With saturation inside the loop, a global unit (input-weight) error is not a
  uniform scale of the state, so A1's exact absorption does not carry over.
- **"Sizes need 9.110's ruling first" holds** (`OD:230`, open; `LRE:1106-1107`, learned).

### verdict partly

- **What holds:** H1 cannot certify physiology, and the non-absorbable classes are central under item 25.
- **What needs qualifying:** "absorbed errors leave the state 70-80% wrong with an identical score" is shown for
  linear distortions in a one-module-per-symptom toy. The as-decided design's unit errors are not of that kind (R18),
  and the per-member and flip findings need the corrections above.
- **Spot-checks hold:** `PR:3578` "wording accepted"; `RR:28`; `PR:2644`.

### discrepancy_unstamped_coverage_page partly

- **The page is unstamped, as claimed.** It has 19 lines, with no graph version or date.
- **The first commit is misnamed.** It is `7b778077` (7 October 2026), when the page was `docs/laboratory_label_coverage.md`
  (`git log --follow --diff-filter=A`). `c68573cd` is a modification made the same day.

### Other held-out items hold

- `occupancy_offsets_37h`, `unreached_nodes` and `profile_cos_invariance` (an identity) hold.
- `split_leak_channel2` holds (`target_held_out_split.py:22-26`, `:32-35`).
- `checks_against_physiology` holds:
  - `RMM:1970-1971`: `--laboratory-label-weight` defaults to 0.0, "0 leaves it out";
  - `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:15`: "Status: not evidence".
- `ground_truth_on_disk` holds:
  - `data/processed` is absent;
  - the v5 graph exists only under `/tmp/pytest-of-root`;
  - `data/raw/hpo` holds no `hp-base.owl`;
  - the IMPC file is 564,423,904 bytes and the Replogle file 374,587,922 bytes.

## 6. Discrepancies in the three reports (recorded; nothing in the repository was changed)

1. **Line offsets.**
   - departures.md section 2 cites item 38 (a) as `PR:3591-3594`; it starts at `PR:3587`.
   - open_choices C10 cites "The seed split is the occupancy split of 37h" at `PR:3366-3367`; it is at `PR:3364-3365`.
   - held_out cites `positive_unlabelled_likelihood.py:9-12` for "the probability that the link is real"; it is at
     `:24-26`.
   - `OD:232`'s weight is written with escaped pipes (`g_i \|E_i - V_rest\| / g_total`). The text is the same.
2. **departures D9**: "class_weight_rule `limiting_step`, registered". It is a code default (LRE:731) and is absent
   from `configs/registered_rules.json`.
3. **departures section 6 item 2** may not be a discrepancy (D24 above).
4. **open_choices C13**: "Cauchy-Schwarz" should be AM-GM, and "always raise the bound" holds for the ring only.
5. **open_choices C19** cuts `PR:3395`'s condition (C19 above).
6. **held_out**: the first commit of the coverage page (section 5).
7. **held_out toys** use the sign of the mean, not 9.158 (8)'s centroid sign, and plant one module per symptom.
8. **Not reproduced here:**
   - D5's "the floor caps y_A at 1 when y_B = -1";
   - D12's saturating-ring midranges and G_eff (not re-run);
   - C17's 31.71 against 22.20 mV, whose test values are not stated (its ratio 1.4286 is reproduced);
   - D25's 10.7/104/1035, which is system-specific (the same scaling is reproduced).

## 7. Needs a Fable pass (new here only; the siblings' lists stand)

1. Whether binding steps of channel conductances, and other binding edges, are single-site, so that an edge
   Michaelis-Menten map with a sourced constant is the physiology (D3, C17). The single-channel exactness of R3 is
   mathematics. Whether channels follow it is physiology.
2. Whether any of the graph's mutually repressing pairs operate near their floor, which is where R16's switch
   with Michaelis-Menten edges lives (C1).
3. Where integral (perfect) adaptation in the graph's systems needs a node with no ceiling (D6).

## 8. Files

All in this folder:

- `refute.md` and `refute.progress.md`;
- `refute_cites.py`, `refute_cites.txt` and `refute_cites_output.txt`;
- `refute_checks.py` and `refute_checks_output.txt`;
- `refute_checks2.py` and `refute_checks2_output.txt`.
