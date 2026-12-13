# Against the worry, and against the inventory where it overstates: an adversarial check

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The second adversarial check of the inventory (`settle_point_as_built_2026-12-08.md`), arguing
> against the worry and against the inventory where it overstates; one of five passes of the session's answer to the
> owner's settle-point worry of 8 December 2026. The filing note of `settle_point_as_built_2026-12-08.md` says what the
> five are, what the owner answered, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 48). HEAD moved from `b2e857f7` to `a40bc539` (both on `main`) while it ran; its
> header says which lines it rechecked.
>
> **Checked in turn.** No pass checked this check. The owner's reply of 21:58 UTC on 8 December 2026 bears on its
> section 1: "As for the registered test, I would argue that a better fit to the true physiology is what's needed for
> the task." The as-decided analysis (`settle_point_as_decided_2026-12-08.md`, section 3) takes that point up.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, "this scratch folder", `/tmp/...`)
> name its working copy, which is not kept; the filing note of `settle_point_as_built_2026-12-08.md` gives the filed
> name of each. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commits its
> header names (`b2e857f7` and `a40bc539` are on `main`; `7aa58713` is on no origin branch).

This pass ran on Opus 5.5, not Fable, so it did no research. It searched and read no literature, and it states no
physiological claim from memory as a finding. Everything below is one of three things:
- a reading of the repository, given as path:line with a short quotation;
- mathematics derived here, marked "derived here";
- an item marked "needs a Fable pass".

The worktree was read only. It was at HEAD `b2e857f7` when the pass began, with `git status` empty.
- During the pass another session moved HEAD to `a40bc539`, with two commits: CLAUDE.md, "Models", and the regenerated
  pages. This pass made no change.
- Those commits touch `docs/open_decisions.md` only at rows 217, 265-266 and 274, and `docs/exploration_queue.md`
  only from line 1653. Every OD and EQ line cited here was rechecked and stands at `a40bc539`.

Abbreviations follow the inventory: `PR` docs/preregistration.md, `OD` docs/open_decisions.md, `SS` docs/study_sheet.md, `NI`
docs/nonlinearity_inventory.md, `EQ` docs/exploration_queue.md, `LRE`
mechanistic_pathway_learning/models/linear_response_encoder.py, `FP`
docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md (ruled "not ... evidence"; its derivations
are used here only as derivations, and their standing is 9.104 (b)). "Inventory" means
`inventory.md` and "history" means `history.md`, both in this folder.

## 0. The answer in brief

**The owner's sentence is true, and this check does not dispute it.**
- No form the repository has built or decided makes the settle point equal a physiological steady state, even with
  a perfect graph and perfect parameters.
- What the repository does not support is the step from that sentence to "so the test is compromised".

**1. The registered test never asks for the physiological settle point.**
- H1 is a difference in macro and micro AUPRC against baselines, with two within-strata readings (PR:3597-3600).
  Every one of them depends only on the order of scores (experiments/score_confirmatory.py:96-124).
- "The claim is about labels" (PR:3591), and "Causation is not claimed" (PR:3868-3870). No registered reading scores
  the direction of any node.
- Derived here, the readout absorbs exactly:
  - a common rescaling of h*, as built and under 9.158;
  - a common sign;
  - for a symptom on one module, any order-preserving map across perturbations.
- So a departure reaches the score only if it differs between perturbations, survives fitting, and reorders positives
  at the labels' resolution (section 1).

**2. "Perfect parameters" in the inventory means physiological values. The project fits its parameters.** Under fitted
parameters, several gaps the inventory sizes close exactly (section 2):
- the unit of h;
- relaxation rates at a stable state;
- an error shared by a relation's elasticities;
- saturation at a complete loss, where the secant gain of every Michaelis-Menten edge is exactly 1;
- one loop's heterogeneity, where an effective gain of 0.833 reproduces the inventory's "1.8 times" exactly.

**3. The linear regime, derived here, and where the project's inputs sit (section 3).**
- A linear-response fixed point is exact when:
  - the input is zero;
  - the map is affine over the states reached;
  - or the higher-order remainder vanishes along the input's own direction. A complete loss through proportional
    edges is that case.
- For one Michaelis-Menten edge the 10 per cent regime is |x| ≤ 0.1 / (1 - e).
- As built the question has no answer, because h has no unit.
- As decided, every gene enters at -1 and compounds mostly near full occupancy. The v4 tables, history for v5, give a
  median of 0.90 at the best-bound target. So the inputs sit at the edge of the regime by construction. **That favours
  the worry.**
- Three exactness results limit the damage, none of them in the inventory:
  - sign at sign-consistent nodes;
  - dose order along one ramp;
  - complete loss along chains.
- How much of the field lies outside the regime is unmeasured on v5. Count 2 of
  experiments/measure_saturation_counts.py measures it and is coded, not run.

**4. Already addressed in the decided design (section 4):**
- **Item 42 (9.157), built.** It removes every numerical source: the settle point is the model's own fixed point to
  1e-12.
- **37f, registered.** It removes the 0.9 ceiling, bounds losses at -1, and moves the bottleneck and pH inside the loop.
- **Item 40 (9.153), registered.** It fixes which state is read by a physical history (a slow rise from rest), keeps
  folds, reads oscillations at their centre, moves the stability test to the continuous-time condition, and reads each
  symptom's maximum over exposure levels. That maximum matches untimed, dose-unresolved labels better than any single
  steady state would.

**5. Where the inventory overstates (section 6):**
- Two of (k)'s four "pins" are exact in a complete graph, and it misquotes SS:188.
- (g1) and (h) are sized against the mean gain.
- (a)'s sign flips need routes of both signs, a set the graph alone determines.
- (d)'s step-size dependence is a discretisation error. Its equal-rate misclassification needs loop gains above
  sec(π/n)^n (8, 4, 2.9, 2.4 for 3- to 6-node rings), so it is conditional on (b2)'s unknown amplification.
- "Seven families can change sign or ranking" conflates a node's sign, which no reading scores, with a column's order.
- (e), (i), (l) and the scope half of (k) concern which state is read, or the claim's stated scope ("the subthreshold
  steady state", PR:1341; "given current curated physiology", PR:3576), not the settle point.
- The physiological steady state is not the gold standard for these labels either. A single steady state misses the
  labels' union over doses, times and people.

**6. What survives, conceded:**
- converging routes with different saturation;
- one gain per relation;
- products of states;
- conservation;
- integral control;
- heterogeneity across several nodes;
- the acute and withdrawal readings.

These can reorder the ranking. How often they do is unmeasured.

**7. Missed by the inventory (section 7):**
- **M1.** A complete loss zeroes the sensitivities multiplying the lost quantity, and the additive form keeps them. At
  a knocked-out reaction the linear value is -1 / (1 + e d), not -1: -0.55 at e = d = 0.9. This differs by reaction, so
  it reorders, and 37f does not fix it.
- **M5.** The same collapse in the linearised Millman weights of `VM_c`.
- **M2.** Linearisation about an untreated reference while compound labels come from treated people.
- **M3.** Rest itself cycling.
- **M4.** No guard against an unstable rest after 37f.
- **M6.** A gene's bistable branch chosen by the solver.
- **M7.** An unread falling ramp.
- **M8.** 9.158's |v|-keyed attention makes the decided head more sensitive to magnitude errors than the built one.

**8. Cheaper checks than G1 (section 8):**
- C1, a sign-consistency count;
- C3, the model's own departure from -1 at knockouts;
- C5, a development-set probe of how much each departure the readout can see.

## 1. What the registered test needs from the settle point

**The claim and the test are about the order of labels, not about a physiological state.**
- Item 38 heading (PR:3575-3577): "The primary claim is held-out prediction: the registered model predicts the
  labelled symptom associations of perturbations held out by leakage group better than the registered baselines, given
  current curated physiology. Hypothesis mining and causation are not claimed."
- 38 (a) (PR:3591-3594): "The claim is about labels. A label is a recorded association between a perturbation and a
  symptom ... It is not an assertion that the perturbation causes the symptom".
- 38 (b) (PR:3597-3600): "H1 as it stands is the test of the claim: the macro, micro and both within-strata readings
  of the tested model minus the best registered baseline of each reading, above zero on the held-out set".
- H2 (PR:3602-3604) compares "the model on the real graph against the same model on a graph rewired within each
  relation". P1 is a genetic-association reading of the modules: "the Stouffer Z of the conditional MAGMA coefficient
  of w_s over Tier A symptoms is above 1.96" (docs/records/2026-10/pathway_test_options.md:97-98).

**Every H1 reading depends only on the order of the scores.** experiments/score_confirmatory.py:96-124:
`average_precision` sorts the scores (`np.argsort(-scores, ...)`) and reads precision at each distinct score.
`macro_auprc` is the mean of that over symptom columns, and `micro_auprc` pools the labelled cells. Derived here:
- each macro column is unchanged by any strictly increasing map applied to that column's scores;
- the micro reading is unchanged by any strictly increasing map applied to all scores at once.

So nothing in H1, H2 or P1 compares h* with a measured physiological state. I found one reading that scores the
direction of a node's change: the auxiliary laboratory readout ("a logistic loss on the measured direction",
mechanistic_pathway_learning/models/laboratory_readout.py:4-9). It is not among the registered flags
(experiments/run_main_model_batch.py:85-100 has no `--laboratory-label-weight`) and is in no hypothesis.

**What lies between h* and a score**, as built:
- LRE:1955-1962: `forward` gives `(response @ self.channel_expansion) * gate`. The registered flags leave
  `--response-scale` at its default `"linear"` (experiments/run_main_model.py:2042), so the field is linear in h*.
- mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py:225-233: a module's activation is `sigmoid((gated_pool * module_readout_weight).sum
  + module_readout_bias)`. The readout weight has either sign and is learned (:208).
- The noisy-OR combines the modules (:13-16). As decided, item 40 (2) adds "Each symptom's prediction is its highest
  logit over the levels" (PR:4015-4016).

**Derived here: three things the fitted readout absorbs exactly.**
1. A common positive rescaling of h* (h* to c·h*, c > 0). It is undone by r_k to r_k / c. As built, the learned input
   weight (LRE:1106-1107, `exp(log_input_weight)`) multiplies u, and so h*, by the same factor. The model's units are
   therefore not identified, which SS:194 already states: h's "size is not calibrated to any measured concentration".
2. A sign flip common to every node a module reads. It is undone by the sign of r_k.
3. For a symptom that draws on a single module: any strictly increasing map, across perturbations, of that module's
   pooled value. The activation is strictly monotone in the pool, and P(s) is strictly increasing in the activation
   when the link is above 0, so the column's order and its AUPRC are unchanged.
   - With several modules on one symptom this holds only approximately, because the noisy-OR mixes them.

**So the worry reaches the score only through departures that meet all four of these conditions:**
- (i) they differ from one perturbation to another (are not common to all);
- (ii) they survive fitting, because the parameters are fitted to labels and not set to physiological values;
- (iii) they move a positive past unlabelled pairs in a symptom's ranking;
- (iv) they are large enough to see at the labels' resolution. The labels are present or absent, "not an incidence
  rate" (SS:204), mostly carry no time ("SIDER and OnSIDES carry little", EQ:801-802), and are "not being
  dose-resolved" (PR:3369).

**Where the worry does bite, conceded.**
- The explanation. The modules are read as candidate units of a nosology (SS:209, item 26), and P1 reads them against
  genetics. A departure the labels cannot see still changes which nodes a module holds. The inventory's G7 says this.
- The registration does not claim the mechanism: "Causation is not claimed" (PR:3868-3870).
- H2 runs the same form on both graphs. A form departure common to both arms can cost H2 power. Derived here: it
  cannot by itself produce a real-minus-rewired advantage, because it is present in both arms. Whether it interacts
  with the wiring is unmeasured.

**As decided, the head changes, and the first invariance survives it.** Under 9.158 (adopted 30 November 2026,
not built), "a is read by an attention over the members a perturbation reaches, with a query of two numbers per
module" (SS:176). The first key of that attention is "the size of its value, |v|, with no parameter", and the row
itself says the query's "scale trades against the scale of the values" (OD:268, 9.158 (17)-(18)).
- Invariance 1 (a common positive rescaling) therefore still holds exactly. The query absorbs the factor in the
  softmax, and the module's own "scale and a bias" absorbs it in the pooled value (derived here, from that text).
- Invariance 3 holds only approximately. The softmax over |v| is not invariant under a non-linear increasing map of
  the values.

## 2. "Perfect parameters": the inventory compares against values the project never uses

The owner's sentence and the inventory's definition ("every parameter at its best value within the model's form")
can be read in two ways:
- **(P) physiological:** each gain is the true elasticity at rest;
- **(F) fitted:** each gain is the value that best predicts the labels within the form.

The project only ever has (F). The gains, the input weight, the entry gain, the readout, the links and the leaks are
all learned (SS:191-205; LRE:1302-1307).

Most of the inventory's size derivations compare the settle point against (P): tangent elasticities, the mean gain,
the population mean. Derived here: several of those gaps close exactly, or nearly, under (F).

| Departure (inventory family) | Under (P) | Under (F), derived here |
| --- | --- | --- |
| Unit and scale of h (a) | "The scale is not fixed" | Exactly absorbed, by the input weight and by r_k (section 1, item 1) |
| Relaxation rates at a stable steady state (d1) | No effect on location (SS:345; FP:48) | Same: no effect on location |
| A factor shared by every elasticity of one relation | Wrong gain | Absorbed by gain_r, which is one learned value per relation and channel (LRE:1302-1307) |
| Saturation on an edge at a complete loss (a) | Linear understates by 1/e (inventory) | The secant slope of the Michaelis-Menten map at x = -1 is exactly 1 for every e: f(-1) = -1, so the fitted gain 1 is exact there. A chain of such edges, each fed only by the one before, stays exact, since f(f(-1)) = -1 (checked with numpy for e = 0.1 to 0.9). As built the clamp caps gains at 0.9; 37f (5) removes it |
| Heterogeneity of one loop's gain across cells or people (g1, h) | "1.8 times the response at the mean gain" | For x = u / (1 - g), the mean over g in {0.5, 0.9} is 6.0u, and one effective gain g_eff = 1 - 1/6 = 0.833 gives exactly 6.0u. The 1.8 compares against the mean gain, which no fit would choose |
| Dosing swing, linear model (j) | Mean exact (inventory) | Same |

**What does not close under (F).** Gaps that differ from one perturbation to another, under one shared parameter set:
- routes that converge with different saturation (a);
- different elasticities on edges of one relation (b1);
- products of states (b4, and M1 and M5 below);
- conservation (c1);
- integral control (f);
- heterogeneity across more than one node. Derived here: E[(I - G)^-1] is a linear map, but its inverse is generally
  dense, so no G_eff with the graph's sparsity reproduces it.

These are the inventory's real findings, and nothing below disputes them. What this section disputes is the size
they are given: sizes derived against (P) are upper bounds on what the fitted model gets wrong, not estimates of it.

**One caveat against this section.** (F) is fitted to labels, not to physiology. Absorbing a gap into an effective
parameter therefore helps the score, but it makes the parameters less physiological: an effective gain is no longer
an elasticity.
- This cuts against the project's own modelling rule: "The version closest to physiology is used" (CLAUDE.md,
  Modelling).
- It also matters for the explanation, though not for H1.

## 3. When a linear-response fixed point is exact, and how large that regime is for the project's inputs

### 3.1 The regime, derived here

**Setup.** In fractional coordinates y (y_i = δx_i / x_i, so a complete loss is y = -1) with an input w, a physiological
steady state solves F(y, w) = 0, and rest is F(0, 0) = 0. Let J = ∂F/∂y and B = ∂F/∂w at rest, with J invertible.
- The linear response is y_lin = -J⁻¹ B w.
- The encoder's h* = (I - G)⁻¹ u is this object under the dimensionless reading of the gains (SS:345; FP:48).

**Exactness condition.** Write F(y, w) = J y + B w + R(y, w), where R holds every term of second order and above.
Then y_lin is the true steady state for an input w exactly when R(y_lin(w), w) = 0. There are three ways to meet it:
- **(E1)** w = 0;
- **(E2)** F is affine over the states reached, so R vanishes on all of them;
- **(E3)** R vanishes along the particular direction the input takes, even though F is curved.

**Error away from exactness.** y* - y_lin = -J⁻¹ R₂ + O(|w|³), with R₂ the quadratic part. So the relative error is
about ½ ‖J⁻¹‖ ‖F''‖ |y_lin|. The linear response is within a relative error ε when |y_lin| ≲ ε ρ, where
ρ = 2 / (‖J⁻¹‖ ‖F''‖) is the scale of the nonlinearity.

**One Michaelis-Menten edge**, f(x) = e x / (1 + (1 - e) x), the map row 9.81's session reasoning states (OD:201):
- linear / true - 1 = (1 - e) x exactly, so ρ = 1 / (1 - e);
- the linear edge is within 10 per cent of the true one for |x| ≤ 0.125, 0.2 and 0.5 at e = 0.2, 0.5 and 0.8;
- it is within 1 per cent for |x| ≤ 0.0125, 0.02 and 0.05 (numpy);
- it is exact at every size when e = 1 (case E2);
- it is exact at x = -1 for every e, with the secant gain 1 (case E3, section 2).

**Three exactness results that matter for a ranking** (derived here; none is in the inventory):
1. **Sign at sign-consistent nodes.**
   - Take a node n such that every path from the seed to n has the same sign product π. Suppose every edge acts as
     σ_e f_e(source) with f_e increasing and f_e(0) = 0, and every node applies an increasing map Φ with Φ(0) = 0 to
     the sum of its inputs.
   - Then sign(h_n) = π · sign(u) under any saturation whatever, so it equals the linear model's sign.
   - Proof, for an acyclic cone, by induction in topological order:
     - Every path to a parent m of n, extended by the edge m → n, is a path to n. So all paths to m share the sign
       π σ_e.
     - So every term σ_e f_e(h_m) has the sign π · sign(u). A sum of terms of one sign has that sign, and Φ keeps it.
   - Checked on random toy networks of 12 nodes. These use test values, not physiology: a complete loss at the seed,
     Michaelis-Menten edges with e drawn from 0.05 to 1, and a saturating node map.
     - 0 sign flips in 15,341 sign-consistent nodes;
     - 1,077 flips in 14,979 nodes when edge signs were drawn freely.
   - So the inventory's sign flips (a) can occur only at nodes reached by routes of both signs, which a negative
     cycle on a route produces as well. That set is a property of the graph alone and can be counted on v5 (section 8).
   - Products of states (b4) are outside this result.
2. **Order along one seed's dose ramp.** Under the same conditions, h_n is monotone in a seed's dose λ ≥ 0 at a
   sign-consistent node (the same induction). So among item 40's levels for one compound, the order of states at such
   a node is the same as the linear model's.
3. **Complete loss along a chain.** f(-1) = -1 composes. A chain of edges, each proportional to its source and each
   fed by nothing else, carries -1 exactly to its end, whatever its saturation.

### 3.2 How large that regime is for what the project feeds in

**As built, the question has no answer.**
- The input weight is learned (LRE:1106-1107), and the readout rescales freely (section 1), so h has no unit.
  SS:191 gives u "arbitrary units".
- The one measured magnitude is "M = 0.50 at the untrained gains", on `data/releases/v0.4/graph_full` (PR:4150-4151).
  It is in model units, at untrained parameters, on an earlier graph. It is history, and item 42 itself says M "is
  re-checked on the v5 graph" (PR:4152).

**As decided, the regime can be located, and the inputs sit at its edge.** Row 9.110's Fable correction reads the field
as a fractional deviation "with the input weight fixed at 1 and the seed given as a fraction of activity (a knockout is
-1)" (OD:230). Under that reading:
- **Gene perturbations.** "every gene perturbation is a complete knockout at magnitude 1" (EQ:1219-1221). So every
  gene seed sits at y = -1, the floor of the state space and the farthest point from the small-signal regime. Result
  3 rescues the parts of the cone that are chains of proportional edges. Results 1 and 2 rescue sign and dose order at
  sign-consistent nodes. Nothing rescues magnitudes where routes converge.
- **Compounds.**
  - As built, a compound with an entry node is seeded "[1.0, 1.0]" at that node
    (mechanistic_pathway_learning/evaluation/experiment_data.py:596). Its mechanism edges deliver "sign * weight *
    gain_entry" (LRE:103), with weights of ±1 or ±0.5 (NI:24, case 2: "357 entry rows at +0.5, 19 at -0.5") and an entry gain
    in (0, 1) (SS:193).
  - As decided, the input is the occupancy at the therapeutic exposure (items 29 and 37h; item 40 (1)).
  - The only measured occupancies are on the v4 tables, so they are history for v5:
    - "The best-bound mechanism target has a median occupancy of 0.90 at the high end of the therapeutic range
      (quartiles 0.63 and 0.98)" (docs/generated/target_occupancy_measured.md:48);
    - for 305 mechanism pairs at the high end, 117 are at 0.9 or above and 21 below 0.1 (:15-18).
  - So compound inputs too sit mostly near full scale. **This cuts against the counter-argument**: the project's
    perturbations are not small, which the inventory says and I confirm.
- **What is outside the loop already.** Binding saturation, C / (C + K), is computed before the loop as decided (SS:371,
  case 5: "occupancy can be a per-drug input weight computed before the loop"). So the first nonlinearity a compound
  meets is exact by construction, and does not enter the settle point's error.

**What decides how much of the field lies outside the regime is unmeasured.**
- How fast |h| falls from the seed on v5 is not known. Under the max-norm bound "the largest |h| sits at a seed"
  (OD:230), so as built the deviation, and the floor, act "at seeds and in their feedback cycles and almost nowhere
  else" (OD:230).
- The only decay figure in the repository is history: on the slice, under in-degree averaging, "the change at L-dopa
  is about 1e-5 of the change at the perturbed gene and at dopamine about 1e-8" (LRE:66-67). It is on an earlier graph
  and not evidence about v5 (CLAUDE.md, "A measurement carries the graph it was taken on").
  - If a fall of that order held on v5, almost every node off the seed would sit deep inside the small-signal regime.
  - But that steepness is itself an effect of the share normalisation and the clamp (inventory b2 and b3), which 37f
    removes. So it is no comfort for the decided model.
- The registered measurement of this is count 2 of experiments/measure_saturation_counts.py:19-30, coded and not run:
  the (perturbation, node) pairs at which the floor or a headroom would fire, "split into those at a seed, those at a
  direct mechanism target of a drug or allele seed, and those beyond both". It is owed before the 37f build
  (PR:3153-3155). Running it is engineering; reading it is research.

## 4. What 37f, item 40 (9.153) and item 42 (9.157) already address

Status: "Item 37f (registered 23 November 2026, not built)" (SS:363), and item 40 is "not built: it is built with
37f's encoder" (docs/confirmatory_runbook.md:98). Item 42 was built on 8 December (history entry 15). This section credits what the decided design removes. It does not claim the design is built.

| Inventory family | Already addressed by | What remains |
| --- | --- | --- |
| Numerical error in "the settle point" | **9.157 / item 42**. The settle point is the fixed point of the model's own map, found from rest with no damping, every node within \|F(h) - h\| <= 1e-12\|h\| + 1e-12 (PR:4141-4146). Damping "never moved the fixed point" (PR:4139). An unsettled call is warned about and counted, not returned silently (PR:4157-4160) | Nothing numerical. The gap the owner names is in the form, not the solver, as history section 2 (j) also says. Since 9.157, R0's rate-invariance question reduces to whether the solver's path matters (inventory section 3) |
| (a) unbounded linear response; NI case 7, the forced mirror | **37f (1)-(4)**: soft saturation inside the loop, a floor at -1 for every node, a sourced headroom with a per-relation learned fallback (PR:3132-3138) | The saturation's form is open ("Michaelis-Menten or Hill"), as is whether it sits on the node or the edge. One saturation per node cannot give per-edge e (b1). It does not touch the enzyme-substrate product (M1, section 7) |
| (b2) the 0.9 ceiling on amplification and on loop gain | **37f (5)**: the clamp is removed (PR:3139) | How gains are parameterised without the clamp (inventory) |
| (b3) the share normalisation | Leaves in the saturation commit (9.157, OD:267; PR:3155-3164) | Its replacement is not stated (inventory) |
| (b5) ultrasensitivity | **37f (1)** allows Hill; 37e sources Hill coefficients `[P 7]` for ligand-gated populations (PR:3121) | Only where a coefficient is sourced |
| (d2) which of several steady states | **37f (7) as amended by item 40 (5)**: the branch continued from rest as the exposure rises, with fold jumps kept (PR:4045-4051). That is the state one physical history reaches, a slow rise from rest, and not an arbitrary root | "a state only another history reaches ... is a registered limitation" (PR:4049-4051); 9.138 deferred |
| (d3) the fold | **Item 40 (4)**: "the jump is what the dynamics do, and it is kept and flagged" (PR:4031-4032) | A fold whose bistable range lies between two levels is crossed unflagged (pilot :81-85, pinned by tests/test_exposure_ramp.py) |
| (d4) oscillation | **Item 40 (4)**: read at the centre, flagged, gradient by unrolling one cycle (PR:4032-4037) | The centre of a cycle depends on the rates (derived here: a limit cycle of dh/dt = D(F - h) moves with D, while a fixed point does not) |
| (d1) stability judged by the stepped map | **Item 40 (4), the addition of 7 December**: "(4)'s stability test, once built, reads the continuous-time condition" (PR:4038-4044). The pilot's step dependence ("roughly proportional to the step: 0.876, 0.475, 0.194 and 0.097", pilot :141-142) is a discretisation error that falls with the step. It is not physiology, and the onset half of it is removed, once built, by the 7 December wording | The equal-rate convention (40 (4)) and the cycle centre's dependence on rates. See section 6 (d) for how much loop gain an equal-rate misclassification needs |
| (g2), (g4) bottleneck and pH weight after the loop | **37f (6)**: both inside the loop (PR:3139-3140) | The unweighted pool mean (inventory) |
| (i) symptoms during onset | **Item 40 (2)**: "Each symptom's prediction is its highest logit over the levels" (PR:4015). That reads the most symptomatic steady state passed on the way up, which matches a label recorded as present at any dose (PR:3369, "labels not being dose-resolved") better than one full-exposure state would | Transients faster than the ramp (40 (3)). Withdrawal. A down-ramp, which in a bistable case reads hysteresis, is representable but not read (section 7, M7) |
| (j) dose | **Item 40 (1)**: levels k/N of "the drug's therapeutic input under items 37h and 37k" (PR:4005-4006). With 37h, binding saturation is computed before the loop (SS:371, case 5) | It is "a dose axis and not" a dosing cycle (CE:37). The swing between doses is not read (R3 never ran) |
| (e) time scales | Registered as a limitation, not addressed: 40 (3), "The network is taken to settle quickly compared with how fast a drug's exposure changes" (PR:4019-4022) | Unchanged |

**Net, derived from the table.** In the inventory's own split, the families "in the model's form" are (a), (b), (c),
(f), (g), (h), (j), (k) and (l).
- The decided design removes or bounds (a) in part, (b2), (b3) (its replacement unstated), part of (b5), and the
  placement part of (g).
- It addresses the readout families (d), (i) and part of (j), not by matching physiology's trajectory but by rules:
  - the branch from rest;
  - the maximum over levels;
  - a continuous-time stability test.
- It leaves (b1), (b4), (c), (f), (h), (k) and (l), and the time-scale half of (e).

## 5. Real departures that change only what the ranking does not read

The readout ranks perturbations within a symptom (section 1). It does not see four things: a magnitude common to
every perturbation at a module, a node's sign, a map common to all perturbations, or a change confined to
perturbations that are not compared. Derived here, the departures below are real but invisible to H1, or nearly so.

**Exactly invisible.**
- **(d1) Relaxation rates at a stable steady state.** Location does not depend on D (SS:345; FP:48, derivation
  only). So no H1 reading can see them as built. Rates matter only through stability, oscillation, observation time
  and the dosing swing. Those belong to (d), (e) and (j), not to the settle point of a held exposure.
- **The unit of h and the size of the input.** These are absorbed by the input weight and the readout, as built and
  under 9.158 (section 1). SS:176: "only sign and ratios carry meaning".
- **A shared error in one relation's elasticities.** Absorbed by gain_r (section 2).
- **The dosing swing under the linear map.** The mean is exact (inventory (j); history 3 (v)).
- **The pH weight as built.** It is "Inert in current runs" and "≈ 1 in practice" (SS:196). Its sensitivity is "never
  calibrated, so ≈ 1" (SS:221). As built it scales the settled state after the loop and cannot reorder anything that
  is not already ordered. Under 37f (6) it moves inside the loop, and this item no longer applies.

**Invisible when it acts at or after the last point where routes merge before a module** (derived here).
- Take a nonlinearity that every perturbation reaches through the same map φ. Examples are a node saturation at a
  module's read node, or on a single edge downstream of every merge into that node.
- The module then reads φ(linear value) for every perturbation, which is a common strictly increasing transform. By
  section 1 (invariance 3), a symptom on one module keeps its column order.
- 37f's node-level saturation is of this kind at every node with a single input, and at every read node with respect
  to its own input sum.
- What reorders perturbations is a nonlinearity upstream of a merge. There, different seeds see different parts of the
  curve before their contributions are added.

**Sign and dose order without effect on the score.**
- At sign-consistent nodes, saturation cannot change the sign, and it cannot change the order of one compound's ramp
  levels (section 3.1, results 1 and 2).
- Elsewhere, a sign change at a node matters to H1 only in two cases:
  - it is specific to some perturbations and enters a signed module pool, where "a rise and a fall inside one module
    can cancel" (SS:201);
  - it reverses a module's pooled value for some perturbations and not for others.
- A sign change common to all perturbations at a module is undone by the readout's sign.
- The registered model scores no node's direction (section 1).

**Real, and visible to the ranking** (conceded, from the inventory):
- (a) where routes converge;
- (b1) per-edge elasticities;
- (b2) amplification that differs by distance;
- (b4) products, including M1 and M5 below;
- (c1) conservation;
- (f) integral control;
- (g) and (h) across more than one node;
- (e) acute against full readings;
- (i) withdrawal labels;
- (j) peak-driven labels once the map saturates.

How often any of these reorders a held-out positive is unmeasured. Each needs a count on v5 (section 8) or a Fable
pass (section 9).

## 6. Where the inventory overstates

1. **(k): two of its four internal "pins" are not departures in a complete graph.**
   - "unseeded entry nodes are absent" (LRE:1871-1872). An entry node stands for an exogenous compound. A compound not
     given is absent, so a zero there is the steady state of the physiology, not a boundary condition imposed on it.
   - "Inputs the perturbation never moves sit at their resting level". The inventory quotes SS:188 as calling "this"
     "the 9.16 modelling choice, not an established fact". That misreads SS:188. Its full text is: "Inputs the
     perturbation never moves sit at their resting level, so they do not dilute the change arriving from the moved
     ones. Whether resting inputs should dilute it is the 9.16 modelling choice".
     - The choice is about dilution, which is the share normalisation (b3). It is not about the node being at rest.
     - Derived here: a node that no path from the seed reaches has no steady-state change in any system whose edges
       are complete. So holding it at rest is exact, not a pin.
   - The third pin, the extracellular pools' weight 0, the inventory itself calls "a physiological reading of the
     steady state (clearance acts)".
   - What is left of (k) is the graph's outer scope and the absence of symptom feedback (EQ:241). Under the owner's
     premise of "the graph was perfectly constructed", the scope part is a fault of the graph, not of the settle point.
     The inventory defines a perfect graph as "Every node and edge right", which leaves completeness open. The owner's
     wording reads more naturally as including it.

2. **(g1) and (h): "1.8 times the response at the mean gain" compares against a gain no fit would choose.**
   - The effective gain 0.833 reproduces the population mean exactly in the scalar loop (section 2).
   - The real gap is across several nodes and across several input sizes, where no single sparse G reproduces the
     mean. The inventory's number does not measure that gap.

3. **(a): sizes and sign flips are argued against tangent gains, and the flip needs a structure that can be counted.**
   - The 1/e understatement at a knockout is a tangent-gain figure. The secant gain at x = -1 is exactly 1 for every
     Michaelis-Menten edge (section 2).
   - The sign flip at a loss deeper than 75 per cent needs two routes of opposite sign into one node, one of them
     saturated. Derived here, it is impossible at a node all of whose routes from the seed share a sign (section 3.1,
     result 1). The set of such nodes is computable from the graph alone.
   - The inventory gives the flip as a property of the linearisation in general, without that precondition.

4. **(d): the step-size dependence is numerical, and the rate-dependent misclassification needs amplification.**
   - The pilot's centre moved "roughly proportional to the step" (pilot :141-142). That is the error of a
     forward-Euler discretisation, which goes to zero with the step. It is not a departure from physiology. The 7
     December addition to item 40 (4) moves the onset test to "the continuous-time condition" (PR:4038-4044).
   - Derived here: an n-node negative ring is unstable under equal rates only when its loop gain exceeds
     sec(π/n)^n. That is 8, 4, 2.885 and 2.37 for n = 3 to 6 (checked by eigenvalues), so a geometric-mean gain per
     edge above 2, 1.41, 1.24 and 1.15 in fractional units.
     - As built this cannot happen. Every |g_r| is at most 0.9, and the shares sum to at most 1.
     - After 37f it needs exactly the amplification above 1 that the inventory (b2) says "needs a Fable pass".
   - So (d1)'s misclassification is conditional on (b2)'s unknown. The inventory lists it unconditionally among the
     seven families that "can change sign or ranking".
   - The rate dependence of a cycle's centre is real (section 4) and stays.

5. **"Seven families can change sign or ranking" runs together two things the test treats differently.**
   - No registered reading scores a node's sign (section 1). A sign change reaches H1 only when it is specific to some
     perturbations inside a signed module pool, or when it reverses a module's value for some perturbations and not
     for others (section 5).
   - The inventory's examples show sign changes at a node. They do not show a change in a symptom column's order.
   - Its own G7 concedes that a departure the labels cannot see changes "the modules (the explanation) but not the
     score". The headline does not carry that concession.

6. **(e), (i) and part of (j) are not about the settle point.** The inventory says so itself ("about which state is
   read, and when").
   - For the label classes that read a long exposure, the records' derivations say a complete graph's full fixed
     point is the intended object. These are derivations only: FP is ruled "not ... evidence", and 9.104 (b), which
     asks whether that ruling also reaches the derivations, is open.
     - FP:178: "what it lacks for this class is not time but process ... after which the full fixed point becomes the
       right object; a time axis adds nothing to it".
     - CE:51: "The steady state the encoder solves is already the infinitely-chronic reading of every process the
       graph holds".
   - So for germline and chronic labels, the owner's sentence about the settle point is answered by the form
     families. For acute, withdrawal and peak-driven labels, the issue is which state is read, which 9.118 holds open.

7. **(e2), adaptation, is counted twice under the owner's premise.** In a perfectly constructed graph the
   receptor-regulation loops are present (FP:178). What can still fail is the form those loops need: an integrator (f)
   or a state-dependent gain (b4; NI:26, case 4: "A state-dependent gain, so a product of two states"). (e2) adds
   nothing to (f) and (b4) except the observation-time question of (e1).

8. **(l), and the scope part of (k), are limits the claim states in advance, not gaps in it.**
   - Item 7: "The claim this supports is the subthreshold steady state: a fixed-point model cannot represent
     excitability" (PR:1341-1342).
   - Item 38: "given current curated physiology" (PR:3576).
   - These are real departures from physiology. They are not departures the test overlooks.

9. **The owner's comparator would face the same objection.** Derived from the label definitions, not from physiology.
   - The labels are present or absent per perturbation and symptom (SS:204). They are mostly untimed (EQ:801-802),
     not dose-resolved (PR:3369), and pooled over people.
   - A single physiological steady state, even an exactly simulated one, is one state of one parameter set at one
     exposure. Reading it would still miss the label's union over doses, times and people: (e), (h), (i) and (j).
   - So "the physiological settle point" is not the gold standard the worry implies for these labels. Item 40's
     maximum over levels already departs from any single steady state toward the label's semantics, and does so on
     purpose (PR:4014-4016).

## 7. Departures the inventory missed

Checked by grep of inventory.md: no hit for "circadian", "baseline", "indication", "disease state", "Millman", "null
allele", "no ramp" or "attention".

**M1. A complete loss collapses the sensitivities that multiply the lost quantity, and a linear sum keeps them.**
This is the most widespread instance of (b4), and the inventory does not name it. NI case 4 is receptor adaptation,
and case 5 is the size of the input.
- **The model's reaction.** The encoder reads a catalysed reaction as a sum of "catalyzed_by (gene -> reaction, +1)"
  and "substrate_of (metabolite -> reaction, +1, mass action)" (LRE:53-54). Its own docstring says "a loss of function
  at an enzyme lowers its reactions' flux and its products and raises its substrates" (LRE:54-55).
- **Derived here,** on the condition that a reaction's rate is its enzyme amount times a function of its substrates. That
  is the form "mass action" (LRE:54) and "Michaelis-Menten" (37f (1); OD:201) both name. Whether every reaction in the
  graph has that form needs a Fable pass.
  - In fractional coordinates: 1 + y_v = (1 + y_E)(1 + γ(y_S)), with γ'(0) = e.
  - Exactly: y_v = y_E + γ(y_S) + y_E γ(y_S). The linear model gives y_E + e y_S.
  - At a complete loss (y_E = -1, the repository's definition of every gene perturbation, EQ:1219-1221), the exact
    value is y_v = -1 whatever the substrate does. The linear value is -1 + e y_S.
- **The model's own loop then undoes part of the loss.**
  - The `depletes_substrate` edge raises the substrate when the flux falls (LRE:51-53), and the substrate edge feeds
    that rise back into the reaction.
  - Exactly, the loop is cut: ∂v/∂S = 0 when E = 0.
  - In an isolated reaction-substrate pair with substrate gain e and depletion gain d, derived here and checked with
    numpy (test values): linear y_v = -1/(1 + e d) and y_S = d/(1 + e d), against exact y_v = -1 and y_S = d. At
    e = d = 0.9 the linear values are -0.55 and 0.50, against -1 and 0.9.
  - This is one source of the feedback behind the inventory's "seed held between 0.53 and 10 times its input" (b2),
    here at the knocked-out reaction rather than at the seed. Unlike the clamp, it does not leave with 37f.
- **It reorders perturbations.** The loop gain e·d differs from reaction to reaction, through the shares of each
  substrate and consumer. So the knockouts are attenuated by different factors.
- **Neither 37f part fixes it.**
  - The floor at -1 (37f (2)) bounds y_v from below and does not pull -0.55 down to -1.
  - A saturation on the node's input sum (37f (1)) does not zero the substrate's term when the enzyme's term is -1.
- **The same structure at the lost protein.** A complete knockout seeds the gene ("a knockout seeds its gene",
  mechanistic_pathway_learning/evaluation/experiment_data.py:592). The protein takes that change through `encodes`, plus whatever else feeds it. By the
  repository's definition of a complete knockout, the product is absent whatever its other inputs do. The model's
  additive input lets them move it.
- **The same for an inhibitor near full occupancy.** The v4 tables, history for v5, put the best-bound target at a
  median of 0.90 (docs/generated/target_occupancy_measured.md:48).
- **A form that would be exact here** is a clamp (a fixed value) at the lost product, or a product term. Whether a
  product term is wanted is a modelling decision for the owner. NI case 9 and decision 9.97 already chose a
  conjunction relation for another product.

**M5. The same collapse at the membrane potential.**
- `VM_c` uses "the parallel-conductance (Millman) equation ... in its linearised form, which is exact to first order
  around the resting state" (mechanistic_pathway_learning/graph/membrane_potential.py:10-16). The weights are the
  resting conductance shares g_i / g_total.
- Derived here from the unlinearised form quoted there: when a channel is fully blocked (g_k → 0), the weight on E_k
  falls to zero and every other share rises by g_total / (g_total - g_k). The linearised form keeps g_k / g_total on
  E_k, so a change in pool k still moves `VM_c`.
- The size is g_k / g_total times the change in E_k. Whether any blocker at its occupancy makes this matter needs a
  Fable pass.
- In what I read, the registered rule `membrane_potential_build` names the linearised form, and 37f does not say
  whether `VM_c` keeps it.

**M2. The point of linearisation is the unperturbed reference, while compound labels come from treated people.**
- A compound label is "an adverse-event association for a drug" (SS:204). It is recorded in people taking the
  compound. Whether their state at the time differs from the unperturbed reference, for instance by the condition
  being treated or by other medications, is not modelled.
- Derived here, on the condition that it does differ:
  - Under the linear map the response does not depend on where rest sits. G is fixed, so only G's values matter.
  - Under 37f the response depends on the distance from rest to the floor and to the headroom. So a shifted baseline
    changes the settle point.
- For a given compound the shift is shared by its labelled population, so it is systematic and does not average out
  like (h)'s variation between people.
- The leak absorbs "background prevalence, nocebo and reporting effects" (SS:203), not a changed response.
- The repository has two related rows, neither of them this. 9.108 is the genome background of a compound's action
  (NI:32, case 10). 37j is plasma binding (PR:3298).
- Which baselines differ, and by how much, needs a Fable pass.

**M3. Rest is assumed to be a steady state.**
- The inventory treats oscillation as a response (d4) and notes clock edges (NI:30, case 8). It does not treat the
  unperturbed state as a cycle.
- Derived here: if rest is periodic, the response to a held input is the periodic solution of a linear system with a
  phase-varying Jacobian J(φ). Its mean is not (I - mean G)⁻¹ u in general. It is the same Jensen gap as (g1), now
  over time instead of over cells.
- Which nodes cycle at rest, and by how much, needs a Fable pass.

**M4. After 37f, nothing I read keeps a fitted parameter set away from an unstable rest.**
- The ramp refuses a rest state that "the relaxation" does not settle on (mechanistic_pathway_learning/models/
  exposure_ramp.py:506-507, "a growth rate below 1"). The pilot saw that refusal at step 0.5 (pilot :136, :148).
- Derived here: rest is the state the model takes as observed without any perturbation, so a parameter set under which
  rest is unstable cannot hold that state at all. Whether training is kept out of that region is not stated in item
  40 or 37f.
- This is engineering and the owner's to decide, not a Fable question.

**M6. A gene's settle point in a bistable region is chosen by the solver, not by a history.**
- "A gene or allele perturbation is lifelong and has no ramp: it is read at its full level alone, the steady state of
  37f reached from rest" (PR:4007-4008).
- The pilot found that "Anderson mixing did not make the jump" that the plain relaxation made: Anderson had not
  converged after 2,000 evaluations (pilot :86-89, test values).
- Derived here: where several stable roots exist at the full input, a solve from rest is not a continuation along any
  history, so which root it reaches is set by the solver's path.
- The inventory's (e4) covers development. It does not note that the decided rule leaves the gene's branch to the
  algorithm.

**M7. Stopping a compound is representable in part, and not read.**
- Derived here: in a bistable case, lowering the exposure keeps the upper branch until the lower fold. That is
  hysteresis, a state that persists after the exposure falls.
- Item 40 reads only the rise (PR:4004-4006). A falling ramp would read that part of (i) at no new parameter.
- Adaptive rebound still needs (f) or (e2).

**M8. Under 9.158 the head reads magnitudes more than it does as built.**
- The attention's first key is "the size of its value, |v|" (OD:268). So which members a module reads depends on the
  members' relative magnitudes, and a non-linear distortion of h* changes the weights, not just their scale (section 1).
- The decided head therefore makes the score more sensitive to the departures of section 5 than the built head is.
  The inventory does not consider the head at all.

## 8. Checks that would settle the disagreements, cheaper than the inventory's G1

The inventory's G1 plants a mechanistic world and measures how far the fitted model's settle point sits from it. That
measures the explanation. The checks below instead ask whether each departure can reach the score, or where it can
occur at all. All are engineering on the repository's own graph and model, so any model can run them. Reading the
results is research.

- **C1. Sign-consistency count on v5** (section 3.1, result 1).
  - For each seed: the share of nodes in its forward cone, and of nodes any module can hold, that routes of both signs
    reach, a negative cycle on a route included.
  - Outside that set, no saturation can flip a sign. So C1 bounds (a)'s sign flips from the graph alone.
- **C2. Merge count** (section 5). For each node, whether routes from different seeds merge upstream of it. A
  nonlinearity can reorder perturbations only upstream of a merge.
- **C3. The model's own departure from a complete knockout** (M1).
  - On v5 with the registered encoder: the settled value at each knocked-out gene's protein and reactions, against
    the -1 the repository's definition implies, and its spread across knockouts.
  - A near-constant factor would be invisible to the ranking (section 1). A wide spread would reorder perturbations.
- **C4. Count 2 of experiments/measure_saturation_counts.py** (already coded, owed before 37f; PR:3153-3155). It shows
  how much of the field lies outside the linear regime, by seed, direct target and beyond (section 3.2).
- **C5. A sensitivity probe of the readout**, on the development set only, so outcome-blind.
  - Take a trained development model and replace h* by a distorted h*, one family at a time: saturation upstream of
    merges, the knockout clamp of M1, a moiety projection for (c1), a perfect-adaptation zero for (f).
  - Refit only the head and record the change in the four H1 readings.
  - This measures how much of each departure the test can see, which neither G1 nor any registered check measures.
- **C6.** Once 37f is built:
  - the gene branch from the root-finder against a ramp (M6);
  - the stability of rest under fitted parameters (M4).
  - Also note: the pilot module's test is "I + step_size (J - I)" (mechanistic_pathway_learning/models/
    exposure_ramp.py:287), the stepped one that the 7 December wording replaces "once built" (PR:4038-4044).
- **C7. Re-run experiments/measure_target_occupancy.py on the v5 tables.** It gives the size of compound inputs on the
  current data (section 3.2). The v4 page says "Nothing here changes a label, a graph or a model input"
  (docs/generated/target_occupancy_measured.md:7).

## 9. Needs a Fable pass

1. Whether the graph's catalysed reactions follow an enzyme-times-substrate form, and which knockouts sit in
   reaction-substrate loops with large gains (M1).
2. Which channel blockers reach an occupancy at which the linearised conductance weights matter (M5).
3. How far the treated populations behind compound labels sit from the unperturbed reference (M2).
4. Which nodes cycle at rest, and with what amplitude (M3).
5. Whether any pathway the graph holds amplifies above 1 in fractional units. This gates both (b2) and (d1), section
   6, item 4.
6. Reading C1 to C7 once they are run.
7. Every physiological item the inventory already lists in its section 5. Nothing here retracts any of them.

## 10. For the owner (none of this is ruled)

- **Whether item 38 should say in words that h* is not claimed to equal a physiological steady state.** It already
  claims only label ranking (PR:3575-3577, 3591-3594). A sentence would answer the worry in the registration itself.
  The wording is the owner's.
- **Whether a complete loss should be a clamp, or a product term, rather than an additive push** (M1, M5). Under the
  modelling rule ("The version closest to physiology is used"), the additive form needs a stated justification if it
  stays.
- **Whether item 40 should also read a falling ramp** (M7), and whether genes should be read along a ramp (M6).
- **Whether training must keep rest stable once 37f is built** (M4).
- **Whether C5 is wanted** beside, or before, the inventory's G1.

## 11. Discrepancies noticed (recorded, not fixed; this pass is read-only)

1. **The inventory misquotes SS:188 in (k).** It attributes "the 9.16 modelling choice, not an established fact" to
   nodes sitting at rest, but SS:188 attaches it to whether resting inputs "should dilute" the change (section 6,
   item 1).
2. **The decided stability test and the pilot module's test differ.** mechanistic_pathway_learning/models/
   exposure_ramp.py:283-292 tests stability by the stepped relaxation ("I + step_size (J - I)"). PR:4038-4044 says
   (4)'s test "once built, reads the continuous-time condition".
   - The docstring describes the code correctly, so this is not a stale comment.
   - The module predates the 7 December wording, and the build of 37f will need to change it.

