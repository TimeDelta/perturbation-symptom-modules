# Why the settle point is not the physiological steady state even with a perfect graph and perfect parameters: an inventory

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The inventory pass of the session's answer to the owner's message of 8 December 2026 (20:32 UTC): "i
> know i've mentioned this before but the more i think about it the more it worries me: even if every parameter were
> perfect and the graph was perfectly constructed, the settle point still wouldn't be the physiological settle point".
> The answer was five passes, all filed here: two readings made first, the definition of the settle point
> (`settle_point_as_built_2026-12-08_definition.md`) and the history of the worry
> (`settle_point_as_built_2026-12-08_history.md`); this inventory; and two adversarial checks of it
> (`settle_point_as_built_2026-12-08.check_evidence.md` and `settle_point_as_built_2026-12-08.check_counter.md`). The
> session's summary to the owner (21:49 UTC) was given in the conversation; it is not in this folder.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes: its log ends at step 45, the report complete and the worktree unchanged.
>
> **Independent checks, and what they found.** Both ran on Opus 5.5 the same evening and are filed beside it. The
> evidence check (`settle_point_as_built_2026-12-08.check_evidence.md`) found the roughly 230 quotations of this
> inventory and of the definition at their sources, with small line drifts that change no claim, and gave verdicts on 18
> of the inventory's claims. Its list of sub-claims "which should be withdrawn or restated" (its section 5): chain
> amplification and "downstream larger than the seed" (unit-dependent); the head "cannot restore" a downstream node
> above the seed; the scalar averaging examples of (g1) and (h); the integrator's "non-isolated roots" (section (f));
> (b3)'s "Sign: yes" evidence; "no OD row" for equal rates (row 9.153, OD:263, holds it); "the only reason found is a
> parameter budget" (rows 9.80 and 9.135 bear on it); and "no existing check" against physiology
> (`experiments/check_linear_response_signs.py` is one, retired). It also added a derived finding: where an entry node
> receives an edge, the max-norm contraction does not follow from the gain clamp. The counter check
> (`settle_point_as_built_2026-12-08.check_counter.md`) does not dispute the owner's sentence, but disputes the step
> from it to "so the test is compromised", and shows several gaps this inventory sizes closing exactly under fitted
> parameters. The body below is not corrected for either; read it with them.
>
> **The owner's answer.** At 21:58 UTC on 8 December 2026 the owner replied to the analysis: "As for your analysis:
> ignore the gain per relation issue that's not what I mean. For the build loop, you criticized the wrong version. I'm
> talking about the as-decided one but I think the conclusion is the same. As for the registered test, I would argue
> that a better fit to the true physiology is what's needed for the task." The analysis of the as-decided design that
> followed is `settle_point_as_decided_2026-12-08.md`; its completeness check sets aside five of the claims listed above
> as withdrawn by the evidence check. The questions the session put to the owner with this analysis at 21:49 UTC had no
> answer as of 16:40 UTC on 9 December 2026, by the session's own inventory of what stayed open.
>
> **Paths.** Names of the session's scratch directory (`settle_point_1208/`, "this scratch folder", "the same scratchpad
> folder", `/tmp/...`) name its working copy, which is not kept. Filed as: `inventory.md` as
> `settle_point_as_built_2026-12-08.md`; `definition.md` as `settle_point_as_built_2026-12-08_definition.md`;
> `history.md` as `settle_point_as_built_2026-12-08_history.md`; `refute_evidence.md` as
> `settle_point_as_built_2026-12-08.check_evidence.md`; `refute_counter.md` as
> `settle_point_as_built_2026-12-08.check_counter.md`; each `*.progress.md` beside its report under the same change of
> name; `tools/` (the quotation checker `qcheck.py` and its five spec files) as
> `settle_point_as_built_2026-12-08/tools/`. `row_9_81.txt`, row 9.81 as these passes read it, is not filed: it is line
> 201 of `docs/open_decisions.md` on `main`, unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `b2e857f7` (on `main`), and line numbers are that commit's.
>
> **The contraction comments.** The work folder also holds
> `settle_point_as_built_2026-12-08/apply/contraction_comments.py`, which the session wrote after these passes (8
> December 2026, 21:47 UTC) to correct the code comments that state the max-norm contraction without the entry-edge
> exception the evidence check found, and one that states item 40 (4)'s stability criterion as it stood before 7
> December 2026. It reproduces the local branch `contraction-comments-1208` (commit `27f137a3`), which was on no origin
> branch when this was filed and was parked for the owner because 28 study-sheet entries fingerprint the two files it
> changes.

Written 8 December 2026 on Opus 5.5, not Fable. This is a reading of the repository plus mathematics derived here; it is
not research. No literature was searched or read, and nothing physiological is asserted from memory. Each claim is
either quoted from the repository with path:line, or marked "derived here" and worked through. Anything that would need
the literature to settle is listed as "needs a Fable pass".

Repository read: `/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208` at HEAD `b2e857f7`
(`git status` clean when this pass started; it changed nothing). Abbreviations used below:

- `OD` `docs/open_decisions.md`: each decision row is one physical line, so `OD:n` names a row.
- `PR` `docs/preregistration.md`; `SS` `docs/study_sheet.md` (the repository copy of the study sheet);
  `NI` `docs/nonlinearity_inventory.md`; `EQ` `docs/exploration_queue.md`.
- `LRE` `mechanistic_pathway_learning/models/linear_response_encoder.py`.
- `CE` `docs/records/2026-12/chronic_exposure_design_2026-12-05.md` and `RP`
  `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md`, two Fable records. They are recommendations and
  not rulings; decision 9.118's design is the owner's.
- `FP` `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md`. The owner ruled on 27 October 2026
  that it is "not ... evidence of anything" (FP:17). Its derivations are cited here as derivations only, and whether
  the ruling also retires them is open as 9.104 (b).
- `definition.md` and `history.md` are the two earlier reports of this workflow, in the same scratchpad folder.

Three words have fixed meanings in this report. The **settle point** is the state the model reads:
- as built, h* = (I - P W)^{-1} P u, read once after the loop through b x w_pH (definition.md 1.1);
- as decided, the steady state of the saturating update on the branch continued from rest at each exposure level
  (items 37f and 40, registered and not built).

The **physiological steady state** is the state the real system would settle on under the same sustained
perturbation, if it settles at all. **"Perfect graph and perfect parameters"** means every node and edge right and
every parameter set to the value that best matches the physiology within the model's own form. The question is
therefore about the form itself.

## 0. The answer in brief

**The owner's statement holds for the model's form, as built and as decided.** Even with every node, edge and
parameter right, the settle point differs from the physiological steady state, for structural reasons. The repository
lets this pass establish twelve families of them: the ten the task names, (a) to (j), and two added, (k) the system's
boundary and (l) space and excitability. Nine sit in the model's form and would survive a perfect graph and perfect
parameters: (a), (b), (c), (f), (g), (h), (j), (k) and (l). Three are about which state, and at which time, is read:
(d), (e) and (i).

**What the records already agree on.** Relaxation rates do not move where a steady state lies (SS:345; definition.md
3.4 (b)). So "time" enters in other ways:
- whether a state is stable;
- which of several states is occupied;
- whether a slow process has finished by the time a label is observed;
- whether the symptom comes from a transient, a withdrawal or a dosing peak rather than a held exposure.

**Seven families can change sign or ranking, not only size.** Each is shown by a derived example or a repository
record:
- (a) linearisation: two opposing routes into a node flip sign for any loss deeper than 75 per cent when one route's
  edge is saturated (e = 0.2), and rankings reverse in both directions. Derived here.
- (b) the form: one gain per relation "cannot raise one metabolite and lower another through the same relation pair"
  (SS:160); a modulator taken as a sum acts with no orthosteric ligand (SS:368).
- (c) conservation: two forms of one moiety can rise together, "which conservation forbids" (EQ:399-400).
- (e) time scales: acute and full readings can differ in sign; tardive dyskinesia and parkinsonism separate only where
  "the sign at the receptor flips" (CE:67).
- (g) and (h) averaging: even the linear model is nonlinear in its parameters. A class or population split between
  gains 0.5 and 0.9 has a mean response 1.8 times the response at the mean gain. Derived here.
- (i) withdrawal: a withdrawal label cannot come from a held exposure.
- (d) stability: once the clamp goes, the equal-rate test can call a ring oscillating that is stable at its real rates,
  and read it at a cycle centre that depends on the step size.

Whether any of these happens on this project's labels is unmeasured. Each needs either a v5 count or a Fable pass
(sections 3 and 5).

**How each family is handled.**
- **Registered and not built**, partly lifting (a), (b2), (b3) and (d): saturation, floor and headroom (37f); the
  exposure ramp and the branch from rest (item 40); occupancy and clearance (37h, 37k); the ion pools of 9.112.
- **Recorded as known limits or open rows:** the NI cases; 9.108; 9.110; 9.118, the owner's design; 9.136; 9.138; and
  EQ items 6, 10, 11, 12, 17 to 20, 23 to 25 and 28.
- **Not recorded as departures at all:**
  - heterogeneity within a cell class (g1);
  - one parameter set standing for a population (h), beyond the genotype rows;
  - the boundary held at rest as a family (k);
  - the ceiling on amplification as a physiological limit (b2). It is recorded only as a property of the contraction.
- **The decided design keeps unchanged:**
  - one gain per relation per channel;
  - fixed signs;
  - the share reading of a node's inputs (its replacement is unstated);
  - the unweighted pool mean;
  - equal rates in the stability test;
  - one parameter set;
  - a constant input;
  - no moiety constraint, no integrator and no adaptation (9.118 open);
  - the boundary.

**The modelling rule.** The gain clamp and the divisor are justified in `OD` for the interim linear build (OD:267,
9.157), and both leave with the saturation commit. I found **no `OD` justification under the rule for four choices
behind these families**:
- one gain per relation (a parameter-budget reason of 12 October 2026, `docs/label_source_review.md:2208-2210`);
- stoichiometric coefficients read for their sign only;
- the currency rule (hub proximity);
- the unweighted mean at the extracellular pool.

The moiety constraint's numerical obstacle is recorded only in `EQ` (section 2).

**Checks.** None of the existing or planned checks compares the settle point with a physiological or exactly solved
nonlinear steady state.
- R0 tests rate invariance, which holds by theorem. Since 9.157 it reduces to a check that the solver's path does not
  matter.
- The planted checks of 9.158 to 9.161 generate their data from the model's own linear class.
- The exposure-ramp pilot checks the ramp rule against its own map.
- 9.81's count 2, coded and not run, is the one measurement of how often the linear settle point leaves the range
  [-1, headroom].

The missing check is the owner's thought experiment made operational (G1): give the model the exact graph of a planted
mechanistic system with the section-1 mechanisms in it, fit it, and measure per family the distance, the sign agreement
and the change in symptom ranking between the model's best settle point and the system's true one.

---

## 1. The families

Each family below gives five things:
- the departure, with how big it is, derived here where possible;
- whether the repository records it (path:line and a short quote);
- how it is handled: built, registered and not built, queued in `EQ`, recorded as a known limit, or not recorded;
- whether the model's choice there was made for a numerical reason, and if so whether `OD` holds the justification
  CLAUDE.md's rule "The version closest to physiology is used" asks for;
- whether the departure could change the ranking or sign of predicted symptoms, or only their size.

### (a) Linearisation and finite perturbation size

**The departure.** As built, the settle point is the fixed point of an affine map, so it equals the true steady state
only to first order around rest (definition.md 3.0 to 3.1). The study's perturbations are not small:
- a gene loss enters at -1;
- "154 of 222 drugs enter at 1, the size of a complete knockout or full activation, whatever their dose" (SS:371).

At that size every curved edge on the route contributes an error of second order and above. The decided design adds
saturation, a floor at -1 and a headroom (37f (1) to (4), PR:3132-3138). Even then the settle point equals the true
one only if the registered form of each curve matches the physiology's. 37f leaves that form open: "soft
(Michaelis-Menten or Hill)", with the slope at rest and node against edge unregistered (definition.md 2.1, points 1
and 2).

**How large, derived here.** Take an edge whose rate follows Michaelis-Menten kinetics in its source, v = V S / (K + S).
Write x for the fractional change of S from its resting value S0, and put e = K / (K + S0).
1. The fractional change of the rate is (1 + x)(K + S0) / (K + S0 (1 + x)) - 1 = x K / (K + S0 + S0 x).
2. That equals f(x) = e x / (1 + (1 - e) x). Row 9.81 states the same map in the session reasoning of 6 November 2026
   (on Opus, "not research"; OD:201).
3. To first order f(x) = e x, which is the most a linear edge can carry.
4. At a complete loss, x = -1, the true value is f(-1) = -1 for every e: no substrate means no rate. The linear edge
   gives -e. So at a saturated edge (small e) a knockout's effect is understated by the factor 1/e.
5. At a full rise, x = +1, f(1) = e / (2 - e), against the linear e. So a rise through the same edge is overstated.

Whether a given edge follows this law, and its K and S0, are physiology (row 9.81 (3): "Compiling the list is
research and goes to a Fable pass", OD:201).

**Sign and ranking (derived here; numbers checked inline with numpy).**

*A sign flip.* Two routes from one seed oppose at a node: an activating route of gain 1 through a saturated edge
(e = 0.2), and an inhibiting route of gain 0.5 through an unsaturated edge (e = 1).
- The linear response at the node is (1 x 0.2 - 0.5 x 1) x = -0.3 x, so a knockout (x = -1) gives +0.3.
- The saturating response is f_0.2(x) - 0.5 x, which at x = -1 gives -1 + 0.5 = -0.5.
- The sign flips for every loss deeper than 75 per cent: f_0.2(x) = 0.5 x solves to 1 + 0.8 x = 0.4, so x = -0.75.
- At x = -0.5 the saturating value is +0.083, the same sign as the linear one.

*Ranking flips, in both directions.*
- For losses: A through a saturated edge (e = 0.1, x = -1) reads -0.1 linear and -1.0 true; B through a linear edge
  (x = -0.5) reads -0.5 under both. The linear model ranks B above A; the true order is A above B.
- For rises: A (e = 0.1, x = +1) reads 0.1 linear and 0.053 true; B (e = 1, x = 0.08) reads 0.08 under both. The
  order reverses the other way.

So, yes: this family can change sign and ranking, not only size. Where it does so on the graph needs two things: the
v5 counts below, and a Fable pass on which edges saturate and at what elasticity.

**The scale is not fixed, which keeps the size error even after 37f.** A floor at -1 and a headroom (maximum -
rest)/rest mean what they say only if the state is a fractional deviation from rest (derived in definition.md 2.2).
Row 9.110's Fable correction gives the condition: "with the input weight fixed at 1 and the seed given as a fraction
of activity (a knockout is -1), the field is a fractional deviation" (OD:230). As built the input weight is learned
(`exp(log_input_weight)`, LRE:1106-1107), and no ruling fixes it at 1. So the decided floor and ceiling sit at a scale
the fit chooses, and how far a perturbation is from its floor is not physiology. Row 9.110 is the owner's.

**Recorded where.**
- NI:27, case 5: "Occupancy is registered as an input (amendment item 29); occupancy itself saturates".
- NI:29, case 7: "a knockout cannot saturate at zero activity while an overexpression does not".
- PR:2184-2186 (item 27): "It is linear, so it does not saturate: a reaction cannot run backwards faster than its
  reverse capacity in the physiology, and here nothing bounds it. That is the limit of the linear response everywhere".
- `docs/records/2026-10/drug_entry_nodes.md:409-410`: "accurate for small changes, and a knockout is not small".

**Handling.**
- Built: nothing; the loop is linear (SS:335).
- Registered and not built: 37f (1) to (6); item 40 (1), the exposure ramp; the occupancy input of items 29 and 37h
  (PR:2474, PR:3206); the clearance and concentration of 37k (PR:3355-3369).
- Planned and coded, not run: count 2 of `experiments/measure_saturation_counts.py` (lines 18-26). It counts the
  (perturbation, node) pairs where the settled linear state falls below -1 or rises above the node's headroom. This is
  the one existing measurement of where the linear settle point leaves the range the physiology allows.

**Numerical reason.** Yes. The linear encoder is the tested model because "only the linear-response encoder has a
closed-form steady state, so only there can the sensitivity of a label to a sign-disputed edge ... be read without a
training run" (`configs/registered_rules.json:28`, `tested_models`). That is a reason of analysis, not of physiology.
- The physiological version is decided: 37f's saturation.
- The interim keeps the clamp and the divisor, and OD:267 (9.157) gives the reason: "a linear map without the
  divisor, or without the 0.9 gain clamp of 37f (5), can have no stable state".
- So `OD` records the justification for the interim build. The departure is meant to end with the saturation commit.

### (b) What the parameterisation cannot represent

Each sub-item is a property of the model's form, so it survives perfect parameters.

**b1. One gain per relation per channel.**
- **Departure.** Every edge of a relation shares one gain: "The operator's 476 gains (28 relations x 17 channels)
  are each shared by every edge of their relation ... one elasticity per relation cannot raise one metabolite and
  lower another through the same relation pair" (SS:160). Also "Every edge of one type shares it, though real
  sensitivities differ edge by edge" (SS:192).
- **Size, derived in definition.md 3.1.** The family of operators the model can reach has dimension about n + R per
  channel. The graph's support allows about |E|; the study sheet's round figures are 50,000 nodes and 270,000 edges
  (SS:9), and that graph build is not named. So for a physiology in general position no parameter setting reproduces
  the linear-response steady state exactly, even with every edge and sign right.
- The compound side has the same shape: the entry gain is "Shared across drugs, so it is not any one drug's potency
  or affinity" (SS:193).
- **Handling.** Kept as decided. Nothing in 37f, 37g, 40, 42, 9.81, 9.153 or 9.157 changes it (definition.md 3.3).
  Row 9.81's "Level 1", a fixed elasticity per edge from K and S0, is the session's reasoning of 6 November 2026:
  "Nothing here is ruled" (OD:201). FP's R5 (per-edge elasticities) is a proposal that was never run (FP:305).
- **Numerical reason.** Yes: a parameter budget. `docs/label_source_review.md:2208-2210` (12 October 2026):
  "Floor: a diagonal gain for every relation ... the least that lets a relation scale and sign its messages", with
  rank above the floor "bought by flow share" at "5 pairs per parameter".
  - That reasoning predates the modelling rule of 21 October 2026.
  - A grep of `OD` and `PR` for "one gain per relation", "per-edge gain" and "shared by every edge" finds no row
    that justifies the sharing under the rule.
  - **So this is a numerical choice with no justification recorded in `OD`** (section 2).
- **Sign and ranking.** Yes, by SS:160's own example: a relation pair that must raise one metabolite and lower another
  cannot do both with one gain ratio.

**b2. The gain cap and the row-sum bound (as built).**
- **Departure, derived in definition.md 3.2.** Every |g_r| is below 0.9 and every row of sum_r |S_r| sums to at most
  1. In the model's common unit this means:
  - no path gain above 0.9 (amplification);
  - no downstream node larger than the seed;
  - no two-node loop gain above 0.81;
  - the seed held between 0.53 and 10 times its input;
  - no second stable state.
- **Recorded.** As a property, not as a physiological limit:
  - NI:46-49, the contraction bound;
  - SS:218: "Contraction bound |g_r| <= 0.9, and each row of sum_r |S_r| <= 1";
  - row 9.110's Fable correction: "Under the max-norm bound the largest |h| sits at a seed" (OD:230).
  - I found no `OD`, `NI` or `SS` passage that names the ceiling on amplification as a departure from physiology.
- **Handling.** The clamp is removed in the saturation commit (37f (5), PR:3139). The divisor's rule leaves then too
  (9.157 (b), OD:267). What replaces either is not stated:
  - how the gains are parameterised without the clamp, and whether 37g ("one with no bound of any kind stays fixed",
    PR:3167-3168) reaches them;
  - what scales S_r once `forward_cone` leaves.

  While both stay bounded by 1, the limits above hold with 1 in place of 0.9 (definition.md 3.3).
- **Numerical reason.** Yes, stated: "the update is bounded so that it is a contraction, without which the iteration
  has no fixed point" (PR:1339). The interim justification is in OD:267.
- **Sign and ranking.** Ranking, yes: where the physiology amplifies along a path, the model compresses it below the
  seed, which reorders nodes and modules by distance rather than by gain. Sign, not directly. Whether any pathway the
  graph holds amplifies above 1 in fractional units needs a Fable pass (definition.md section 4, item 1).

**b3. The normalisation as a share, and per-seed columns.**
- **Departure.** An edge carries "Signed share of a target's total incoming weight" (SS:187), so a node's inputs are
  a weighted mean, not a sum. The register says this is not physiology:
  - "mass balance at a metabolite is a signed **sum**, and the per-node divisor exists so the row sums are at most
    one and the iteration contracts, which is a numerical requirement" (PR:2196-2198);
  - "the divisor is a numerical requirement for the contraction, not physiology" (PR:2640).
- Under `forward_cone` each seed has its own divisor and the perturbation's response is the sum of its seeds' columns.
  That is "exact only because everything inside the loop is linear in the input" (SS:76).
- So one physiological node has a different coefficient per seed (definition.md 3.1 item 4). Row 9.16 measured the
  union and per-seed variants on v4 (history; OD:132).
- **Departure that survives perfect weights, derived here.** Under saturation, two seeds pushing the same node
  saturate jointly. For one node x = tanh(u1 + u2) with u1 = u2 = 1, the sum of single-seed columns is 2 tanh(1) =
  1.523 against the joint tanh(2) = 0.964. So per-seed superposition cannot carry over to the decided design, which
  SS:76 already says.
- **Handling.** Registered as built. The rule leaves with the saturation commit (PR:3155-3162; OD:267), and its
  replacement is not stated (definition.md 2.1, point 4).
- **Numerical reason.** Yes, stated as numerical in `PR`, and OD:267 justifies keeping it in the linear build.
  I found no `OD` row that justifies the share reading itself under the modelling rule. Item 28 predates the rule and
  says "It cannot be justified as physiology, and this item says so rather than defending it" (PR:2196-2197).
- **Sign and ranking.** Yes. A metabolite's direction depends on counting: under `in_degree`, five producers against
  one consumer give "5/10 - 1/2, exactly zero" (PR:2201-2202); under `total_in_degree` they give (5 - 1)/6 (PR:2216). The
  7,811-row count beside it is retired as history (PR:2206-2211).

**b4. Additivity: products, ratios, competition, conjunctions and disjunctions.**
- **Departure.** A linear node adds its inputs. NI lists the cases that need something else:
  - case 1, competition at a shared site: "competition is saturable and so cannot be a relation inside a linear
    propagation" (NI:23);
  - case 2, partial agonists and modulators: the fix is "scaling the endogenous ligand's state rather than adding to
    it", which "is not linear" (NI:24); and "A pure PAM does nothing without its orthosteric ligand: a product, not a
    sum" (SS:368);
  - case 3, "542 entities need all members, 238 need any one" (NI:25): "An all-members complex is a minimum and an
    any-member one a maximum; a weighted sum is neither" (SS:369);
  - case 4, receptor adaptation, "a product of two states" (NI:26);
  - case 9, the G beta gamma conjunction (NI:31);
  - case 10, a genotype-dependent effect (NI:32; OD:228).
- RP's 0.4 quantifies one product: "A receptor population that is 80 per cent blocked and 35 per cent larger signals
  at 0.27 of rest, not at 0.55 ... The graph's receptor nodes take the product as a sum to first order, which is five
  times too generous there" (RP:64-67).
- **Handling.** Cases 1 to 4 and 10 are recorded limits or open rows. Case 9 is ruled as a conjunction relation (row
  9.97), and its build is open. 9.81's review sets the bound for building any of them: "a product of two states has
  no 1-Lipschitz bound, so uniqueness is no longer guaranteed" (OD:201, review point (ii)). Case 3 needs a data step
  first: "the graph does not yet mark which entities are conjunctions" (SS:369).
- **Numerical reason.** Partly. The linear form is the closed-form reason above. 9.81's review recommended confining
  products to "a two-pass row gate" because of the contraction (OD:201); that recommendation was not ruled.
- **Sign and ranking.** Yes.
  - A sum gives a modulator an effect with no orthosteric ligand, where the product gives none.
  - A minimum against a weighted sum changes whether a complex moves at all.
  - For competition SS:367 adds the caveat: "with single-drug labels it bites mainly against endogenous ligands".

  How often this matters on v5 is unmeasured.

**b5. Ultrasensitivity.**
- Recorded at EQ:200-202: what phosphorylation does beyond two opposing edges ("ultrasensitivity from opposed enzymes
  near saturation, Goldbeter and Koshland 1981; multisite thresholds; desensitisation) is a saturation or a product of
  states". Verified on Fable on 7 November 2026: "zero-order ultrasensitivity" needs "one or more of the converter
  enzymes [to] operate outside the first-order region" (EQ:266-271), "so a first-order (linear) response cannot show
  it".
- Derived here: a soft saturation of the 37f kind is concave at its ceiling. A switch-like (sigmoidal) input-output
  curve needs a Hill coefficient above 1 on the edge, or a loop. 37e sources Hill coefficients for ligand-gated
  populations only (PR:3094-3095).
- **Handling.** Item 4 is parked, and the pass recommends dropping its representation question because the decisive
  count is small (EQ:245-246). That is the owner's.
- **Sign and ranking.** A threshold decides whether a downstream node moves at all, so presence and ranking can change.
  Where it matters needs a Fable pass.

**b6. One sign per relation and edge.**
- The relation's sign is fixed by the graph, and only `binds` learns one sign per channel (LRE:26-27, LRE:1262-1264).
- A kinase can act on one substrate at an activating and at an inhibitory site, "and OmniPath's consensus sign
  collapses the two" (EQ:206-208). That was counted small on v5 (34 edges, EQ:239-240).
- A real response whose sign depends on the dose or the state cannot be carried by a fixed-sign edge. No registered
  item changes this.
- **Sign:** yes by definition, wherever it occurs.

### (c) Conservation and stoichiometry

**The departure.** A physiological steady state obeys mass balance at every pool and keeps each conserved moiety's
total. The model keeps neither as a constraint. Its row for a metabolite is a share-weighted mean of its producers and
consumers, not a stoichiometric sum (b3), and nothing ties the forms of a moiety together.

**c1. Moiety conservation.**
- **Recorded.** EQ item 6, "The conserved-moiety half":
  - "On the fast layer a conserved total has a relaxation rate of exactly zero" (EQ:398);
  - "The graph avoids the singularity by giving each form its own unconstrained node, at the price of being able to
    raise tetrahydrobiopterin and quinonoid dihydrobiopterin together, which conservation forbids" (EQ:399-400);
  - "Conservation relations exist only for the stoichiometric sublayer, so signalling, transcription and binding get
    none" (EQ:419).
- The design pass of 20 November 2026 is on Opus and unconfirmed. It finds:
  - the constraint needs each form's resting share, so it needs sourcing;
  - "a projection inside the loop breaks the max-norm contraction for moieties of three or more forms";
  - under the root-finder "an exact conservation law gives non-isolated roots and a zero eigenvalue";
  - so it proposes "reduced coordinates with a total node per moiety" (EQ:453-456).
- Identifying moieties "requires data on reaction atom mappings in addition to stoichiometry" (EQ:449-450, quoting
  Haraldsdottir and Fleming 2016, abstract only).
- **Handling.** Parked (EQ:428). "What would need an owner ruling, none of which has a decision id yet" (EQ:424).
- **Numerical reason.** The absence is not stated as a choice. The one reason against the physiological version
  given in the repository is numerical (the contraction, then the singular Jacobian), and it is in `EQ`, not in an
  `OD` row.
- **Derived here.** In definition.md's notation a conserved total c gives c^T J = 0, so the true J is singular. The
  model's I - W is always invertible under its contraction (definition.md 3.1 item 9). So the built model cannot have
  the true J even with perfect parameters.
- **Sign.** Yes: EQ:399-400's own example raises two forms together, which conservation forbids.

**c2. Mass balance read as a share, coefficients read for their sign.**
- **Recorded.** PR:2196-2198 (b3), and: "The stoichiometric coefficients themselves are still read only for their
  sign, so a reaction consuming two molecules counts as one ... The registered per-edge demand of item 20 stays
  unbuilt" (PR:2220-2223).
- **Handling.** Registered as built. Item 20's demand is registered and not built.
- **Numerical reason.** The divisor: yes (b3). The sign-only coefficient is not stated as numerical, and I found no
  justification for it in `OD`.
- **Sign.** Yes at both-produced-and-consumed metabolites (b3).

**c3. Substrate depletion, reversibility and net-zero participants.**
- Depletion is a fixed -1 relation, `depletes_substrate` (LRE:1226-1236), and a reversible reaction's product feeds
  back at -1 through `product_opposes` (PR:2166-2168). Both are linear: "nothing bounds it" (PR:2185).
- Species consumed and regenerated in one reaction (GRIP1 and GRIP2, PICK1, AP2, CoQ and CoQH2, neuronal K+ in gating)
  "still cancel ... the right encoding is a modifier edge ... Not built" (PR:2188-2191).
- **Handling.** Built for the two relations; a recorded limit for the net-zero participants. No numerical reason is
  given for either.

**c4. Currency metabolites send nothing.**
- "A currency node does not propagate in the linear-response encoder" (the docstring of
  `mechanistic_pathway_learning/graph/tag_currency_metabolites.py`). Its reason is that currency metabolites "make
  any path- or propagation-based feature a measure of hub proximity rather than mechanism" (same file, lines 3-6).
- So a pool's own steady-state change does not act on the enzymes and sensors that read it:
  - "the energy sensors the graph already names receive nothing from the state they sense" (EQ:1177-1178; item 19,
    not started);
  - the BRENDA regulation by Ca2+, Na+ and K+ "sits on the Human-GEM currency node, which sends nothing" (OD:234,
    row 9.114).
- **Numerical reason.** The reason is an interpretive or numerical one, hub dilution, and not a physiological one. It
  predates the 21 October rule. I found no `OD` row justifying it under that rule. Rows 9.67, 9.71 and 9.114 correct
  particular cases.
- **Sign and ranking.** Presence: a perturbation that moves ATP "stops at the ATP node" (EQ:1182). Whether a label
  depends on it is unmeasured.

**c5. How decision 9.112 and items 37a and 37d treat conservation at the ion pools.**
- Ruled 4 November 2026: options (1) conductance edges and (3) pump-clamped pool sensitivities (OD:232). Option (3)
  weights each cytosolic pool edge by "the steady-state change in an ion's cytosolic concentration per unit sustained
  flux once the Na+/K+-ATPase and KCC2 have acted", derived from Dusterwald et al. 2018's pump-leak model (Fable,
  OD:232).
- **Derived reading of what that does.** The pump-leak model's mass balance and homeostatic pumping are solved
  offline, and only the diagonal of its steady-state response enters the graph as fixed edge weights. The homeostat is
  integrated out rather than represented. It is the repository's one worked instance of putting a conserved,
  pump-restored pool's steady state into the model, and it carries no learned parameter.
- What the record says it leaves out:
  - "the shunt; the pump's own current ...; the cross-ion chloride shift (a Na+ or K+ current moves [Cl-]i more than
    its own pool, which diagonal reaction-to-pool edges cannot carry); volume ...; calcium" (OD:232);
  - "the electrogenic carriers' clamped, near-zero effect at `VM_c` is stated as a limit" (OD:232);
  - "the share normalisation does not preserve the physiological ratio between the two routes in any case, and that
    is disclosed" (OD:232).
- The extracellular pools take "weight 0 from neuronal currents at the registered steady-state readout, the
  closed-space values and clearance times kept for 9.118, the pools kept as inputs" (OD:232, ruling of 7 November
  2026).
- 37d keeps calcium on a per-open-channel basis, as "a sourcing limit and not a numerical choice" (PR:3070).
- 37a (PR:2854 onward) assigns a reaction's classes by what its catalysts assemble and splits pores per co-assembly.
  In what I read of it I found no conservation constraint.
- **Handling.**
  - Ruled; the construction is coded in `pores_and_clamped_pools` (commit `450fa62c`).
  - Not in any committed graph: switching the registered `membrane_potential_build` and the rebuild are open (9.112
    status cell, OD:232).
  - EQ item 18 (cross-ion shifts and pump current) and EQ item 10 (the shunt) are "Not started" and "Parked", both
    with the build going ahead "with both terms stated as limits" (EQ:1157) and "with the shunt stated as a limit"
    (EQ:765).
- **Sign.** The 9.112 finding itself was a sign error ("345 carry the opposite sign to the charge they move", OD:232),
  which the ruled build corrects for pores. For carriers the record calls the remaining effect "a wrong sign into an
  absent one" (OD:232).

### (d) Dynamics the steady state discards

**d1. Rates.**
- **The departure, derived** in definition.md 3.4 (b) and history.md 3 (ii). The location of a steady state of dh/dt
  = D(h)(Phi(h) - h) does not depend on the rates D. Its stability does, in both directions.
  - A three-node negative ring with loop gain k settles when k < (sum d_i)(sum 1/d_i) - 1. That bound is 8 at equal
    rates and 24.2 at rates (1, 1, 10).
  - A two-node system J = [[2, -1], [2, -0.5]] is stable at D = I and unstable at D = diag(2, 1).
- So which states the physiology can occupy, and whether it settles at all, depends on rates. The model has none.
- **Recorded.**
  - SS:345: "D cancels at steady state".
  - Item 40 (4): "that is stability under equal response rates, which is the criterion registered, and its
    dependence on unequal rates is disclosed" (PR:4029-4030).
  - Its addition of 7 December 2026 puts the test on "the continuous-time condition", "The session's reasoning from
    linear stability theory, not a source reading" (PR:4038-4043).
  - The Fable deflation record: "until timescales exist any criterion is a convention"
    (`docs/records/2026-11/deflation_multistart_2026-11-24.md:205-206`).
- **Handling.** Registered and disclosed, not built. As built the question cannot arise: the clamp makes D(J - I)
  stable for every D (history.md 3 (ii), by Gershgorin).
- **Numerical reason.** Equal rates is a convention forced by having no timescales (the deflation record). It is
  disclosed in `PR`. I found no `OD` row stating why the physiological version, sourced rates, is not used. Node-class
  rates are an open Fable item (FP's 1.2 rate table is "an order-of-magnitude assignment by class, and nothing in the
  repository tests it", FP:37).
- **Sign and ranking.** Yes where it bites. A ring the physiology holds stable but the model calls oscillating is read
  "at the centre of the oscillation" (PR:4033): a cycle the real system does not have. The centre's value depends on
  the step size: "0.876, 0.475, 0.194 and 0.097 at steps 0.1, 0.05, 0.02 and 0.01"
  (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:146-147`, planted networks, history for the undamped rule).

**d2. Multistability and which branch is taken.**
- **Departure.** Where the physiology has several stable states, the one occupied depends on history. The decided
  model reads the branch from rest as exposure rises.
- **Recorded.** "Left out is a state only another history reaches, such as an earlier dose or a stressor, which the
  model does not hold; that is a registered limitation" (PR:4050-4051). Row 9.138: "No method makes the search
  complete" (OD:259). As built: "excluded by the contraction bound as built" (SS:374).
- **Handling.**
  - Item 40 (5) registered, not built.
  - 9.138 deferred (OD:259).
  - Count 5 of `experiments/measure_saturation_counts.py` (positive-feedback cycles) is coded and not run, and is owed
    before the build (37f, PR:3153-3154; 9.81 status, OD:201).
  - The clock genes' edges are in the graph (NI:30; EQ item 23: 124 edges among 20 clock genes on the 12 November v5
    files).
- **Numerical reason.** Reading only the branch from rest is a ruling (40 (5), the owner: "R11 yes, a"), not stated as
  numerical. 9.138's deferral is not stated as numerical either.
- **Sign and ranking.** Yes in principle: the other branch can carry other symptoms; 37f's own premise was "it could
  be the case that the symptoms show up for both steady states in the bistable switch" (PR:3146; item 40 (5) keeps it where the ramp visits both states, PR:4048). "Whether any label
  depends on these dynamics is unmeasured" (SS:374).

**d3. The ramp at a fold.**
- **Departure.** Past a fold the jump lands on whichever state the flow reaches. Derived (definition.md 3.4 (b)): the
  flow depends on the rates, so the landing state can too. No example was built.
- **Recorded.** "the jump is what the dynamics do, and it is kept and flagged" (PR:4031-4032). The pilot found:
  - "A fold whose bistable range falls wholly between two levels is crossed, and the jump kept, without the flag",
    pinned by `tests/test_exposure_ramp.py`;
  - "Anderson mixing did not make the jump" (pilot record :80-86).
- **Handling.** Registered, not built; the pilot covered planted networks only.
- **Sign and ranking.** A jump between branches can change which symptoms are read. How often it happens on the graph
  is unmeasured.

**d4. Oscillation and no stable state.**
- **Departure.** The decided readout reads an oscillating level at its centre, "each node halfway between the highest
  and the lowest value it takes over one cycle" (PR:4033-4034), and "The centre of a cycle is not a steady state"
  (PR:4035).
- Excitability is outside the registered claim: "a fixed-point model cannot represent excitability, and the
  electrical layer's seven voltage-gated feedback loops are therefore read at their settled value and not as an action
  potential" (PR:1341-1342). An action potential also needs space, which the graph lacks (EQ:1409-1410).
- **Handling.** Registered, not built. EQ item 23: "Not started. Waits on the root-finder" (EQ:1415). "How many
  perturbations would have no stable root is unknown until the unclamped root-finder exists, and it may be none"
  (EQ:1405-1406).
- **Numerical reason.** The centre reading is ruled ("middle point of the oscillation"), not numerical. The
  subthreshold claim is a scope statement.
- **Sign and ranking.** A symptom produced by firing, a transient or a cycle's peak cannot be read from a centre or a
  settled value; a centre can sit on either side of rest. Whether labels depend on it needs a Fable pass.

### (e) Time scales: acute against chronic, and which time each edge stands for

**The departure.** Every relation's gain is a steady-state sensitivity ("under the metabolic control reading, an
elasticity times a flux share", SS:192), and the settle point solves all of them together. The decided steady state is
therefore "already the infinitely-chronic reading of every process the graph holds" (CE:50-51). A label observed at a
finite time after exposure begins reads a different object:
- some relations have finished at that time;
- some have not started;
- some processes the graph does not hold have begun.

**What the repository records about the time each relation stands for.**
- No relation carries a timescale. "a round is not physical time while the relations carry no timescale"
  (PR:3151); "No step of the encoder is a physical time, as built or as decided" (CE:34).
- The project's timescale record (summarised in EQ item 6) finds that membership depends on the observation time: "at
  about two hours the proposed slow set is defensible and transcription already straddles, while at about six weeks
  transcription is fast and `encodes` straddles, inverting it" (EQ:387-389). On v5, "the relations that straddle
  about 2 h hold 42.9 per cent of v5's stored edges" (EQ:414-416, counted 7 November 2026 on the v5 files of that
  date).
- The label-class table (SS:353-357, from FP 3.1 to 3.3, derivations that are not evidence):
  - germline variant: "full fixed point", missing "developmental residue, episodic decompensation";
  - chronic exposure: "full fixed point of the mean dose", missing "receptor adaptation loops";
  - acute: "fast-subsystem fixed point, transcription and `encodes` frozen", missing "nodes whose relaxation time is
    near the observation time".
- Item 40 (3), the registered assumption: "The network is taken to settle quickly compared with how fast a drug's
  exposure changes ... It is weakest where the graph holds slow nodes, such as transcriptional and adaptive ones,
  whose timescales are not sourced" (PR:4019-4022).

**e1. Acute labels read too far.**
- An acute adverse event is read at the full fixed point, with transcription and `encodes` at completion (SS:357).
- **Handling.** Not built and not ruled. Three proposals exist:
  - FP's R2 (nested fixed points; never run);
  - EQ item 6 (parked; the owner's rulings have no decision ids, EQ:424-426);
  - CE's plateau readings: the "acute" family with slow relations held at rest is "recommended" (CE:55-64).

  All sit under 9.118, "the owner's, after the two passes report" (OD:238).
- **Sign.** Derived: where a slow relation reverses a fast effect, as in a negative feedback through transcription,
  the full and acute fixed points differ in sign at the nodes in between. FP's R2 predicted such sign differences
  "at a nonempty set of label-bearing nodes" (FP:299). That was never measured, and the record is not evidence.

**e2. Adaptation and receptor regulation are absent.**
- **Recorded.**
  - "It contains no receptor adaptation" (SS:194, the field h).
  - NI case 4, "the largest unrepresented piece of pharmacology in the study" (NI:26).
  - Row 9.118: "having no exposure duration, no receptor number and no plasticity" (OD:238).
- RP's measured magnitudes (tens of per cent within days, RP:43-48) and its limits: number "restores 5 to 10 per cent
  of an 80 per cent blockade" (RP:78-79), and "no default sign is safe" (RP:49-53).
- **Handling.** 9.118 ruled "to try representing both". The design is open. Two Fable recommendations, not ruled:
  - CE: plateau readings acute, adapted and lowered;
  - RP: a receptor-amount node acting as a product.
- **Sign.** Yes, by CE 0.6: tardive dyskinesia and parkinsonism are "reached by the same DRD2 antagonism edge with the
  same sign" (EQ:779-780). They separate only by the lowered reading, "where the sign at the receptor flips" (CE:67).

**e3. Gene expression.** The graph holds `encodes` and `regulates_transcription_of`, so a perfect graph's settle point
includes their full effect. That is right for the lifelong reading (FP 3.1, derivation) and too much for acute labels
(e1). No separate handling.

**e4. Structural change, development, damage and latching.**
- Not representable as a reversible steady state at all. CE: "Two of the literature's other accounts (cumulative
  damage, and plasticity that latches) need something a reversible slow state cannot give" (CE:69-70). SS:355
  "developmental residue, episodic decompensation" for germline variants.
- **Handling.** A recorded limit only (SS:355; CE 0.6). Not registered. No exploration item covers development.
- **Sign and ranking.** A developmental residue is by definition not in the adult steady state, so a germline label
  that comes from development could be read with any sign. Which labels these are needs a Fable pass.

**Numerical reason for the family.** Reading one equilibrium for every label class is the owner's ruling of 12
October 2026 ("It goes to a fixed point to simulate steady state", PR:1337-1338), refined by item 40. It is not a
numerical choice. Leaving rates out has a stated reason, "until timescales exist any criterion is a convention"
(deflation record :205-206), and the rate table is unsourced (FP:37).

### (f) Homeostatic set points and integral control

**The departure, derived in definition.md 3.1 item 9 and 3.2 (c) to (d).**
- A node with integral feedback holds its steady state at its set point whatever the sustained input (the integral
  feedback row of definition.md's table: x1 = 0 for every u). Its integrator has J_zz = 0, so it has no row of the
  model's G.
- As built, the seed is held at no less than about 0.53 of its input (|x_s| >= |v_s| / 1.9), so no perfect
  adaptation can be represented, and every non-seed is at most 0.9 times the largest seed.
- Derived here for the decided design. Its continuous-time form is dh/dt = Phi(h) - h, so every node relaxes toward
  Phi with a built-in self-decay. A pure integrator z' = x1 can be written in that form only by a self-edge of gain
  exactly 1 on z, a neutral direction of the Jacobian. At such a state I - J_Phi is singular, and the steady states
  are not isolated, which is the same obstacle EQ item 6 meets for conserved totals ("non-isolated roots and a zero
  eigenvalue", EQ:455-456). Nothing registered builds such a node.

**Recorded.**
- SS:370 (case 4): "a linear negative-feedback loop already gives partial adaptation, and integral feedback gives
  perfect adaptation: "integral control in some form is necessary for a robust implementation of perfect adaptation"
  ([Yi et al. 2000])". Whether and where that applies to the graph's nodes has not been checked.
- CE:65-66: "A linear negative-feedback loop can cancel a blockade at most; it cannot overshoot while the exposure is
  held".
- RP section 6.1: after stopping, the benzodiazepine site "passes through and overshoots ... One slow state cannot
  pass through its set point (2.4), so that finding, if it stands, needs a second" (RP:696-698).
- 9.112's pump-clamped sensitivities, (c5) above: the repository's one case where a homeostat is integrated out
  into fixed weights.

**Handling.** Recorded as a limit (SS:370 says "Partly"). Not registered and not queued as its own item. Item 12's
amount node and item 11's plateau readings are the nearest designs (9.118, the owner's).

**Numerical reason.** The contraction excludes the integrator (b2), and OD:267 justifies the contraction for the
linear build. I found no `OD` row that weighs integral control itself under the modelling rule.

**Sign and ranking.** Yes in principle. A node the physiology returns to its set point carries nothing downstream at
steady state, while the model passes at least about half the seed's push onward (derived above). That changes which
modules a perturbation engages. Where in the graph's systems perfect or near-perfect adaptation holds needs a Fable
pass (definition.md section 4, item 2).

### (g) Averaging across cells, cell classes and compartments

**The departure.** One lane per cell class stands for every cell of that class, one node per compartment for every
copy of that compartment, and one value per node for every region. The physiological response of a tissue is an
average over heterogeneous cells. The response at the average cell is not that average, and this holds even in the
linear model.

**g1. Within a class, derived here (numbers checked inline).**
- *Linear model.* The steady state is linear in the input and nonlinear in the parameters. For x = u / (1 - g) with
  half the cells at g = 0.5 and half at 0.9, the mean response is (2 + 10)/2 = 6.0 u. The response at the mean gain
  0.7 is 3.33 u. So no single per-class gain reproduces both the class-mean response and the per-cell physiology. The
  "perfect parameter" for a lane is a different number from any cell's.
- *Saturating model, as decided.* For S = tanh with inputs 0.2 and 1.8, the mean of the responses is 0.572 and the
  response at the mean input is 0.762.
- If the cells split into ones that rise and ones that fall, the sign of the mean depends on the curvature of each
  half. So this can change sign, not only size.
- **Recorded.** Not found. A grep of `docs/` for within-class heterogeneity, "average cell", "Jensen" and
  "heterogene" finds no passage on within-class heterogeneity of the response. `docs/experiment_design.md:32` speaks
  of averaging over patients, which is (h). **Not recorded.**

**g2. Between classes.**
- **Recorded.**
  - The classes interact only through the extracellular pool: "One lane's response reaches another only through the
    shared extracellular pool and the expansion W" (SS:244).
  - The pool takes an unweighted mean over the pooled classes (`share_extracellular_pool`, LRE:1881-1887,
    `.mean(dim=2)`). Whether a mean weighted by each class's share of the pool, or another rule, is physiological is
    not recorded; the code's comment says only that mixing unattenuated states "is closer to a pool that is
    physically shared" (LRE:354-356).
  - Expression enters after the loop through the limiting-step bottleneck, which "conditions the magnitude of a
    class's response on its expression and no longer conditions the route" (LRE:352-353). It "overstates: ... a
    contribution that arrived through a thin route is credited at the widest route's ceiling" (LRE:358-361). It is "a
    registered choice and not a correction" (LRE:357).
- **Handling.** Built and registered (`class_weight_rule` `limiting_step`). 37f (6) moves the bottleneck inside the
  loop, at a place not stated (definition.md 2.1, point 5).
- **Numerical reason.** The comment gives the reason for factoring b out of the loop as avoiding compounding along a
  path (LRE:345-348): a modelling argument, not a numerical one. The pool's equal weighting carries no stated reason.

**g3. Regions.**
- **Recorded.**
  - "Headroom stays one value per node and not one per region ... the reason of record is compute and sourcing"
    (PR:3102-3104).
  - Row 9.136 holds the rest of the regional structure: "for the owner, after item 37n is built; nothing of it is
    built" (OD:257). Its costs: "each group is a full propagation over the adjacency, so run time grows with the group
    count" (OD:257).
- **Numerical reason.** Partly compute. It is justified in `PR` 37e and its costs are in OD:257, which is the
  modelling rule's form.

**g4. Compartments.**
- The pH weight is applied after the loop, so "the pH weight carries nowhere: a collapse of lysosomal pH cannot change
  the field at any cytosolic node" (NI:60). 37f (6) moves it inside (registered, not built).
- At cytosolic H+ "the settled field is of order 1e-11" (SS:372), because the divisor dilutes it. That makes the
  compartment's state a share-weighted average of thousands of inputs rather than a balance (b3).

**Sign and ranking for the family.** Yes in principle: g1's sign argument, and NI's point that a post-loop factor
cannot route. How heterogeneous the classes are in the quantities that matter needs a Fable pass. The regional split
is the owner's (9.136).

### (h) Variation between people

**The departure.** There is no single physiological settle point. The repository already names parameters that differ from
person to person: genotype at the target, in the background and through the clearing enzymes (9.107, 9.108),
zygosity (EQ item 20) and plasma binding, whose reference is healthy adults with disease multipliers beside it (37j).
The labels pool over many people. The model has one parameter set, so one settle point per perturbation. Its prediction P is
"Whether the gene or drug is associated with the symptom ... It is not an incidence rate, since the labels are present
or absent" (SS:204).

**Derived here.**
- A population's chance of showing a symptom is the mean over people of P(theta), not P at the mean theta. g1's
  arithmetic applies: with x = u / (1 - g), a population split between g = 0.5 and g = 0.9 has mean response 6.0 u
  against 3.33 u at the mean.
- Because the head is a noisy-OR over modules, a symptom reported in a minority with an extreme parameter (a poor
  metaboliser, a susceptible genotype) can be a positive label that the population-mean settle point does not produce
  at all.
- So even perfect "typical" parameters give the wrong presence for such labels. A label of this kind is then fitted by
  moving the shared parameters, which moves other predictions too.

**Recorded.**
- `docs/experiment_design.md:32`: "A diagnosis-level mechanism averages over patients whose shared symptom may come
  from different causes" (the project's motivation, about diagnoses rather than parameters).
- Genotype through the clearing enzyme, row 9.107 (OD:227):
  - (a) the combined perturbation (an enzyme allele with a medication) is ruled admitted and on by default, not built;
  - (b) the `clears` edges go into the registered v5 graph once EQ item 24's Fable pass has expanded the table;
  - (c) "whether metaboliser status may stand for a genotype at all" is queued for a Fable pass;
  - "Q4 source the symptoms": the combination carries the poor-metaboliser subgroup's reported symptoms (OD:227).
- Genotype at the target or in the background, row 9.108: "Neither is representable today, because a drug's seed does
  not read any state" (OD:228). The owner's (a) to (c) are open. NI case 10 (NI:32).
- EQ item 24: the clearing table "is a pharmacogenomic biomarker" list, not which enzyme clears which compound
  (EQ:1429-1431). Not started, sourcing on Fable (EQ:1471).
- EQ item 20: "every gene perturbation is a complete knockout at magnitude 1" (EQ:1219-1221); zygosity is not
  represented. Not started (EQ:1266).
- Binding: `fu` "stays a constant in the confirmatory model", with a measured range carried as bounds only for a few
  compounds (37j `[R 4]`, ruled 3 December 2026, PR:3353-3356). The reference is "a healthy-adult reference with the
  disease multipliers recorded beside it" (37j, PR:3336-3337). EQ item 17 (a modulated free fraction) is parked.

**Handling.** Partly registered and not built (9.107 (a) and (b), 37k). Partly open (9.107 (c), 9.108). Partly queued
(EQ items 17, 20, 24 and 25).

**Numerical reason.** None is stated for using one parameter set. It is the model's form. I found no `OD` row that
weighs a population of parameter sets (a mixture or random effects over people) against the single set under the
modelling rule. That reflects what I searched for, not proof that none exists.

**Sign and ranking.** Yes for subgroup-driven labels: presence changes (derived above). How many labels come from a
susceptible minority needs a Fable pass, and the 9.107 sourcing pass covers the clearing-enzyme part.

### (i) The readout: symptoms that come from transients or withdrawal, against what the labels record

**The departure.** The head reads one state, or the maximum over steady states along the dose ramp as decided. A
symptom that the physiology produces in other ways cannot be produced by reading a steady state under held exposure:
- during the approach to the steady state (first-dose effects, a seizure);
- after the exposure stops (withdrawal, rebound);
- from a peak of the dosing cycle;
- from a firing pattern.

Even a perfect steady state would mispredict these labels.

**What the labels record.**
- Present or absent associations, not incidence and mostly not time (SS:204).
- EQ item 11 asks "Which labels carry an onset or a duration that a duration-aware readout could be scored on (SIDER
  and OnSIDES carry little; trial time frames and FAERS onset fields are candidates)" (EQ:801-802).
- RP 6.2 counted withdrawal or rebound terms in raw SIDER 4.1 by entry receptor class (5 December 2026; not on any
  evidence table), for example:
  - DRD2: 5 of 19 admitted compounds;
  - HTR2A: 7 of 16;
  - GABA_A: 5 of 10;
  - OPRM1: 8 of 8;
  - beta-adrenoceptors: 0 of 4.

  Its reading: "On the labels held today, no test with any power" (RP:723-724). "A withdrawal term is a syndrome, not
  a construct" (RP:738). An antagonist's label can describe withdrawal precipitated in someone adapted to another
  compound, "the registered limitation of item 40 (5), "a state only another history reaches"" (RP:741-744).

**Recorded and handled.**
- Per-round readings are excluded from the prediction: "Rest and the steady state are the only points of a trajectory
  that do not depend on timing ... A peak over rounds would mostly read those three" (PR:3997-4001). This is item 40's
  answer to 37f `[R 5]`.
- Excitability is outside the claim (PR:1341-1342; d4).
- The extracellular K+ clearance: "A design that cannot express that clearance cannot express a seizure or
  spreading-depolarisation transient either" (EQ item 11, EQ:809-810).
- The readout pools a signed sum over a module, "so a rise and a fall inside one module can cancel" (SS:201). That is
  a readout property, which a perfect settle point would inherit.
- The decided readout is "each symptom's highest logit over the levels" (PR:4014-4016). A symptom of the lowest dose
  and one of the highest are read the same way, so dose-specific labels do not exist to score against ("labels not
  being dose-resolved", 37k, PR:3368-3369).
- **Handling.** Transients and withdrawal are not built and not registered. CE's "lowered" plateau reading is
  recommended for withdrawal and "first reported beside the prediction" (CE:55-64), under 9.118, the owner's. The
  crosswalk of withdrawal terms to constructs is "a crosswalk decision not taken" (RP:739-740).

**Numerical reason.** The exclusion of per-round readings is reasoned physiologically: they read the step size, not
physiology (PR:3997-4001). Not numerical.

**Sign and ranking.** Yes for withdrawal: CE 0.6, the sign at the receptor flips only in the lowered reading (CE:67).
For the other transient classes, which labels are transient-driven needs a Fable pass and the label crosswalk.

### (j) Pharmacokinetics: dosing that swings between peak and trough

**The departure.**
- The input is held constant: "u carries the perturbation at its nodes at every step" (LRE:16). Its meaning is "A
  chronic exposure: a lifelong change in gene dosage, or steady drug occupancy at a maintenance dose" (SS:191).
- In the 21 October record, a chronic treatment is the limit of a compound "already at its mean steady-state
  concentration with the swing between doses removed" (FP:60, a derivation, not evidence).
- The 21 October record treats chronic dosing as periodic forcing, "The forcing is periodic with mean c_bar u and
  harmonics" (FP:178, a derivation, not evidence). For the built linear model the time-average of the response equals the response to the
  mean input exactly (definition.md 3.5 (5)). "Rates reappear only in the dosing harmonics, where D^-1 multiplies
  i omega" (SS:351), which matter for peak-driven (acute) labels.
- For the decided saturating model the mean is no longer exact. Derived in history.md 3 (v): with tanh the cycle means
  are 0.673 and 0.739 against a fixed point of 0.840 at the mean exposure. The expansion <x> = x*(u_bar) + (1/2)
  x*''(u_bar) <(u - u_bar)^2> + ... differs at second order in the swing (definition.md 3.5 (5)).
- So once 37f is built, the full-exposure settle point is neither the dosing cycle's mean nor its peak.

**What else in the PK chain is fixed at a constant.**
- Today a compound enters at 1 on its own node "whatever their dose" (SS:371).
- As decided, occupancy enters, `occupancy = C / (C + Kd)` (PR:2488), at the "therapeutic input" (PR:4005-4006), and
  "Dose enters through concentration rather than a therapeutic-index scale, labels not being dose-resolved, and a
  concentration sweep gives the multiple readouts" (37k, PR:3368-3369).
- Clearance is "registered in the confirmatory model ... through one universal clearance node" (PR:3355-3356), not
  built.
- `fu` "stays a constant" (PR:3353).
- Brain exposure is a binary admission gate: "a drug is admitted when ... its measured whole-brain Kp,uu,brain is at
  or above 0.1" (EQ:1625-1627). Row 9.123 finds the values taken from ChEMBL "are not brain-to-plasma ratios"
  (OD:243).
- The study sheet records the PK layer as "decided in outline ... treat Kp,uu,brain as the binding constraint"
  (SS:430).
- Competition for a clearing enzyme couples two perturbations: "unlike every other edge this one couples two
  perturbations rather than describing one" (EQ:1500-1501). It is a ratio, so family b4 again.

**Recorded and handled.**
- The dosing swing is FP's R3 (harmonic reading at the dosing frequency, FP:301). It was never run and never ruled.
- Item 40's ramp is a dose axis, not a dosing cycle (CE:34-40; history.md 2 (c)).
- Exposure in the brain: EQ item 28 (graded exposure in place of the gate) and EQ item 29 (measured Kp,uu,brain), not
  started (item 29's Fable pass "stopped by an automated check before the pass ran", EQ:1665); row 9.123 open.
- Clearance: 37k registered, not built; the v5 `clears` edges wait on EQ item 24's Fable pass (PR:3375-3392).
- EQ item 25 (competition), not started (EQ:1507).

**Numerical reason.** The constant input is a modelling choice: "the full fixed point of the mean dose" (SS:356). It
is exact for the linear model and is not stated as numerical. The binary Kp,uu gate was set "off the beta blockers'
distribution" on 12 October 2026 (EQ:1627-1628), a threshold choice. I found no `OD` justification of the gate
against the graded version under the modelling rule; EQ item 28 proposes that revisit.

**Sign and ranking.** Ranking yes for peak-driven labels: the 21 October record's R3 contrasts regimens by their
peak-to-mean ratio, "once-daily immediate-release quetiapine (2.6) against the fluoxetine pair (1.0 to 1.1)" (FP:301,
not evidence). Sign is possible only through a saturating or adaptive node, where the peak and the mean fall on
different sides of a fold or a set point (derived). Which labels are peak-driven needs a Fable pass.

### (k) Added: the system's boundary, which is held fixed

**The departure.** A perfect graph still has an edge. Everything outside its node set is held at rest by construction:
the field there is zero. Some nodes inside it are also pinned:
- unseeded entry nodes are absent ("zero for an entry node the perturbation is not seeded on", LRE:1871-1872);
- "Inputs the perturbation never moves sit at their resting level, so they do not dilute the change arriving from the
  moved ones" (SS:188, which calls this "the 9.16 modelling choice, not an established fact");
- the extracellular ion pools take "weight 0 from neuronal currents at the registered steady-state readout" (OD:232);
- currency metabolites send nothing (c4).

The physiological steady state closes loops through whatever lies beyond that boundary. Derived here: any feedback
through a node held at rest is cut, so the settle point is the steady state of the subsystem with its boundary
clamped. FP made the same point in its own terms: "h* is the settling of a subset of the physiology" (FP:332, a
derivation, not evidence).

**One loop that is cut by design, derived from the structure.** Symptoms are read and never fed back: "v5 has no
symptom nodes" (EQ:241). So a symptom that itself changes the physiology
cannot move the settle point. Whether any such loop matters for the labels needs a Fable pass.

**Recorded.**
- The graph's scope: neuronal and glial classes, plus "four peripheral endocrine classes join the cell-class weights"
  (OD:196, 9.76).
- The extracellular pools' "closed-space values and clearance times kept for 9.118" (OD:232).
- FP:332.

I found no passage that lists the boundary conditions together as a departure. **Not recorded as a family.**

**Numerical reason.**
- The extracellular weight 0 is a physiological reading of the steady state (clearance acts).
- The currency rule is interpretive or numerical (c4).
- The scope of the graph is a design decision.

**Sign and ranking.** Any loop closed outside the boundary can flip a sign at the nodes it returns to (derived:
removing a negative feedback loop turns a cancelled effect into an uncancelled one). Which loops exist outside the
graph is a Fable question.

### (l) Added: space and excitability

**The departure.** Each node is well mixed. There is no diffusion, no geometry and no membrane-potential dynamics
beyond the settled `VM_c`. So effects that the physiology produces through space or through firing are not in any
steady state the model can read:
- a spreading depolarisation;
- conduction;
- regional differences beyond 37n.

**Recorded.**
- PR:1341-1342 (the subthreshold claim).
- EQ:1409-1410: "An action potential needs fast gating kinetics and, for conduction, space (9.128: "spatial and
  suprathreshold"), which the graph does not carry".
- EQ:809-810 (the K+ transient).
- 9.136 (regions, the owner's; OD:257).
- 9.112: "the shunt is a change in the gain of `VM_c`'s other inputs and no edge into a scalar `VM_c` represents it,
  under any option below" (OD:232). EQ item 10 is parked.

**Handling.** A registered scope limit (item 7's claim) and queued items (EQ 10, 23). Not registered for change.

**Numerical reason.** No; a scope statement.

**Sign and ranking.** For firing-driven symptoms the steady state is the wrong object entirely (d4). Which labels
those are needs a Fable pass.

---

## 2. Choices made for a numerical or analytical reason, and whether `OD` justifies them

CLAUDE.md's rule allows a numerical choice "only with a stated justification of why the physiological version is not
used, recorded with the decision in `docs/open_decisions.md`". Each row below is a choice behind one of the families
above. "In `OD`?" says whether I found that justification in a decision row. A grep that finds nothing is not proof
that nothing exists.

| choice | family | reason given | where the reason is | justification under the rule in `OD`? |
| --- | --- | --- | --- | --- |
| linear encoder as the tested model | a, b4 | closed form, so a label's sensitivity to a disputed edge needs no training run | `configs/registered_rules.json:28` | the physiological version is decided (37f); the interim is justified at OD:267 (9.157) |
| 0.9 gain clamp | b2, f | contraction, "without which the iteration has no fixed point" | PR:1339; PR:4126-4127 (item 42 (1)) | yes for the linear build: OD:267 "a linear map ... without the 0.9 gain clamp ... can have no stable state"; removed by 37f (5) |
| share normalisation (`forward_cone` divisor) | b3, c2 | "a numerical requirement for the contraction, not physiology" | PR:2196-2198, PR:2640 | interim only, OD:267. The share reading itself has no `OD` justification; item 28 says it "cannot be justified as physiology"; its replacement is unstated |
| one gain per relation per channel | b1 | parameter budget: "the least that lets a relation scale and sign its messages" | `docs/label_source_review.md:2208-2210` (12 October 2026) | **not found** |
| stoichiometric coefficients read for sign only | c2 | none stated | PR:2220-2223 ("This item changes the counting of reactions, not of molecules") | **not found**; item 20's per-edge demand is registered and unbuilt |
| currency metabolites send nothing | c4, k | hub proximity: currency nodes "make any path- or propagation-based feature a measure of hub proximity rather than mechanism" | `tag_currency_metabolites.py:3-6` (assumption A9) | **not found** as a justification under the 21 October rule; rows 9.67, 9.71 and 9.114 handle cases |
| no moiety constraint | c1 | a projection "breaks the max-norm contraction"; roots become non-isolated | EQ:453-456 (Opus design pass, unconfirmed) | **not in `OD`**; the owner's rulings "have no decision id yet" (EQ:424) |
| equal response rates in the stability test | d1 | no sourced timescales; "any criterion is a convention" | PR:4029-4030; deflation record :205-206 | disclosed in `PR`; **no `OD` row** weighs sourced rates against the convention |
| branch from rest only | d2 | the owner's ruling (40 (5)); search deferred (9.138) | PR:4045-4051; OD:259 | a ruling, not numerical; registered as a limitation |
| limiting-step bottleneck after the loop | g2 | multiplying by b each round "compounds by construction" | LRE:344-348, :357 | a modelling argument; registered, not numerical |
| unweighted mean at the extracellular pool | g2 | none stated | LRE:1881-1887 | **not found** |
| headroom one value per node, not per region | g3 | "compute and sourcing" | PR:3102-3104; OD:257 (9.136) | yes: the cost is stated in 37e and 9.136 |
| calcium per-open-channel basis | c5 | "a sourcing limit and not a numerical choice" | PR:3070 | not numerical, by its own statement |
| constant input at the mean exposure | j | "the full fixed point of the mean dose" | SS:356 | not stated as numerical; exact only for the linear model |
| Kp,uu,brain as a binary gate at 0.1 | j | threshold set "off the beta blockers' distribution" | EQ:1625-1628 | **not found**; EQ item 28 proposes the graded version |
| `fu` constant | h, j | the owner's ruling, `[R 4]` option (c) | PR:3353-3356 | a ruling; the measured swing is carried as bounds where measured |

Four of these choices rest on a numerical or interpretive reason with no justification in `OD` under the rule:
- one gain per relation;
- the sign-only stoichiometry;
- the currency rule;
- the unweighted pool mean.

The moiety constraint's numerical obstacle is recorded only in `EQ`. The share normalisation's numerical reason is
recorded in `PR`, and `OD` justifies only its interim use. Whether any of this needs a row is the owner's; this pass
records the gap and does not open a row.

---

## 3. Checks that exist or are planned, and what each can and cannot see

None of these compares the settle point with a physiological steady state. Each checks either the solver, or the
model against data generated by the model's own form, or a property of the graph.

**1. R0, the rate-invariance check.**
- **Status.** Named in SS:22 as "the cheapest experiment nobody has run". FP:291-293 proposes it. "R0 was never run",
  and "as written R0 would not measure the registered model ... needs code that does not exist" (FP:27, FP:293).
- **Would detect.** FP gives its point: "the encoder's real loop has the mixture, the extracellular pool averaging,
  the presence mask and the bottleneck multiply, any of which could break the homogeneity the argument needs"
  (FP:291). So it would find a bug, or a part of the loop that depends on rates or iteration.
- Derived here: since 9.157 the settle point is defined as the root of F(h) = h (PR:4123-4127), and nothing in F
  carries a rate. On the built code R0 therefore reduces to checking that the root does not depend on the solver's
  path: Anderson mixing against plain relaxation against a per-node-step relaxation.
- **Cannot detect.** Any family of section 1. By theorem, rates do not move the location. After 37f, an R0 run on
  *stability* (unequal rates against the equal-rate test, d1) would see something real. Nothing plans that variant.

**2. FP's R1 to R5** (FP:295-321). None was run, the record is not evidence, and R2 and R3 are not ruled.
- R1, a gain-ratio sweep, and R5, per-edge elasticities, would show whether relation-level gains can fit a sign check
  (b1, a). But "no sign check exists on the current graph" (FP:320).
- R2, nested fixed points, would show where acute and full readings differ in sign (e1).
- R3, the harmonic reading, is the dosing swing (j).
- R4, node rates, is d1 and e.

**3. 9.81's counts** (`experiments/measure_saturation_counts.py`). Coded, not run, owed on v5 before the saturation
build.
- Count 2 counts where the settled linear state leaves [-1, headroom]. It is the only existing measure of how often
  the linear settle point leaves the physiological range (a). It cannot say how far the true state differs: it reads
  the linear state against bounds and is not a nonlinear solve.
- Count 5 counts positive and negative feedback cycles (d2, d4, f). It gives candidates for multistability,
  oscillation and adaptation, not their loop gains.
- Count 4 counts cones reaching proton nodes (g4).
- Count 3 is not defined (the owner's: commit `398f500`, OD:201).

**4. The exposure-ramp pilot** (item 40 (7); `docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md`;
`tests/test_exposure_ramp.py`).
- **Would detect.** Whether the ramp rule follows its own map: branch from rest, fold flag, oscillation centre, the
  gradient. It is checked against that map's own reference solution and its ODE. It found the step-size dependence
  and the unflagged fold between levels (d3, d4).
- **Cannot detect.** Whether the map is the physiology. The planted networks are "test values, not sourced,
  registered or physiological" (pilot :45-47). The confirmatory-graph half waits on v5.

**5. Solver tests** (`tests/test_linear_response_root_finder.py`, and `tests/test_reversible_reactions.py` for item 27's
signs).
- **Would detect.** That the root found is F's fixed point to tolerance, and that the derived relations carry their
  signs.
- **Cannot detect.** Any departure of F from the physiology.

**6. The planted head and module checks, 9.158 to 9.161.**
- **Would detect.** Whether the head, the module reduce, the link price and the growth rule recover structure planted
  in synthetic worlds.
- **Cannot detect.** Any settle-point departure, by construction. The worlds' fields are "the truncated linear
  response h = sum over t = 0..R of (g A)^t u" (`experiments/run_planted_module_readout_test.py:14`, built at :265 and
  :306), with every edge at one gain (9.161, OD:271). The data come from the model's own class, so a structural
  departure is absent from them.

**7. The comparative checks** (`configs/comparative_checks.csv`). The `enzyme_activity` checks "test nothing trained"
(OD:227). They read a direction built into an edge's sign, so they test the graph's signs, not the settle point.

**8. Counts proposed in rows and records, not taken.**
- 9.110: "the genes with both a loss-of-function and a gain-of-function perturbation labelled" (OD:230). This would
  show whether labels can see the dosage asymmetry of (a).
- RP 6.4's node-level tests: signs and sizes at D2 and the beta-adrenoceptors, "none needing a label" (RP:759-775) (e2,
  f).
- CE's plateau design is "testable without symptom labels first" (CE:63-64).
- 9.16 measured the union and per-seed divisors on v4 (OD:132; history).

**9. Item 1, sensitivity-matrix rank** (SS:426). This is identifiability of sign-disputed edges, not a departure of
the settle point.

---

## 4. Gaps: checks that are missing

Each gap is stated as what a check would measure. None is designed here beyond a sketch, and choosing to build one is
the owner's.

**G1. No comparison with the exact steady state of a known nonlinear system, which is the owner's thought experiment
made operational.**
- Generate data from a mechanistic system whose structure the model is then given exactly: the same graph, every edge
  and sign right. Its dynamics have the kinds of section 1:
  - Michaelis-Menten or Hill edges with per-edge elasticities;
  - a conserved moiety;
  - an integral controller;
  - a product (a modulator) and a conjunction;
  - unequal rates;
  - a bistable loop;
  - a population of parameter sets;
  - a periodic input.
- Fit the model's parameters to the system's exact steady states (or to symptom labels planted from them), then report
  per family:
  - the distance between the model's best settle point and the true one;
  - the sign agreement at nodes;
  - the change in symptom ranking.
- This separates "perfect graph, best parameters" from "the model's form". No existing check does it:
  - the planted checks generate from the linear class (section 3, check 6);
  - the pilot compares a rule with its own map (section 3, check 4);
  - R0 tests rate invariance, which holds by theorem (section 3, check 1).

  The numbers in sections 1 (a), (b3), (g) and (h) are scalar toys of this kind and are not a check.

**G2. No measure of the shared-gain error (b1).** Fit one gain per relation to a planted world with per-edge
elasticities and report the residual. Definition.md 3.1's dimension count says the residual is nonzero in general.
Its size on the graph's structure is unmeasured.

**G3. No population check (g1, h).** Generate data from a mixture of parameter sets and compare the single-set model's
best fit with the mixture's mean and with its noisy-OR "any member" label.

**G4. No rate-dependent stability check after 37f (d1).** Classify each settled level under the registered equal-rate
test and under a set of unequal rate assignments, and count disagreements. It needs node-class rates, which are a Fable
item.

**G5. No dosing-cycle check after 37f (j).** Compare each level's settle point with the mean and the peak of the
periodic response of the same map.

**G6. No moiety-violation count (c1).** On the settled field, count moiety forms that move in the same direction where
conservation forbids it. Moiety membership is the obstacle (EQ:449-450), so a first count could use the hand-extended
families EQ item 6 recommends.

**G7. No label-side identifiability check for any family.** 9.81's count 3, the labelled contrasts that "can separate a
saturation in the field from the head's", is undefined (OD:201). Without it, no check says whether the labels can
reveal any departure. A departure the labels cannot see changes the explanation (the modules) without changing the
score.

---

## 5. Needs a Fable pass

Each item is a question about physiology or the literature that decides whether a family changes signs or rankings on
this project's labels. None is answered here. Items that definition.md section 4 already lists are marked.

1. Which edges saturate in the perturbation range, with what elasticity at rest (K and S0), and of what form. Row 9.81
   (3) already calls compiling the list research (a, b1; definition.md 4.9).
2. Whether steady-state path gains in fractional units exceed 1, and loop gains exceed 0.81, in the pathways the graph
   holds (b2, f; definition.md 4.1 and 4.2).
3. Where integral or near-perfect adaptation holds in the graph's systems, and around which nodes (f).
4. Which moieties are conserved over each label class's observation time, and their families. Item 6's timescale
   licence and atom-mapping obstacle apply (c1).
5. How heterogeneous cells within a class are in the quantities that set the response (g1). How far responses differ
   between people for the study's perturbations beyond the clearing enzymes, and which labels come from susceptible
   minorities (h). 9.107 (c)'s pass is queued for the metaboliser part.
6. Node-class relaxation rates, for the stability test (d1) and the acute partition (e1). FP's table is "an
   order-of-magnitude assignment" that nothing tests (FP:37).
7. Which labels are transient-, withdrawal-, peak- or firing-driven, and which reflect development, damage or
   latching rather than a reversible steady state (e4, i, j, l). This needs the crosswalk of withdrawal terms to
   constructs (RP:738-740).
8. Which feedback loops the labelled symptoms close outside the graph's boundary (k).
9. Whether the metabolic-control reading of a gain as "an elasticity times a flux share" (SS:345) holds for
   signalling, electrical, transcriptional and binding relations, which decides whether rates truly drop out of the
   location for those relations (definition.md 4.5).

---

## 6. Discrepancies found in the repository (recorded, not fixed; this pass is read-only)

1. **Row 9.108 places the bottleneck inside the propagation.** OD:228, read at `7386978` on 31 October 2026: "The
   limiting-step bottleneck is a product rule inside the propagation and is on by default".
   - At HEAD the bottleneck multiplies the settled state once, after the loop (LRE:1757-1766; LRE:347-348, "the
     bottleneck is factored out of the loop and multiplies the settled state once").
   - NI's section 2 puts it "after the loop" (NI:53-55).
   - I did not check the code of 31 October 2026, so this may be a statement that was true then. If it was not, the
     row's argument that seeds "do not" simply add loses one of its three places. The other two, the aggregator's
     non-additivity and the presence mask with the cone divisor, stand as written.
2. **Item 6 of `EQ` contradicts itself on sourcing.** "it needs no literature sourcing" (EQ:402) against the
   design pass, "so it does need sourcing, contrary to "needs no literature sourcing" above" (EQ:454). The pass flags
   this itself. The earlier sentence is left standing in a living document.
3. **SS:191 describes the input u as "steady drug occupancy at a maintenance dose".** As built, occupancy is not an
   input: "Occupancy (not a model input)" (SS:228), and "154 of 222 drugs enter at 1 ... whatever their dose" (SS:371).
   The physiological-meaning column describes the decided reading (37h) without saying so.
4. **No `OD` justification under the modelling rule for four numerical or interpretive choices** (section 2): one gain
   per relation, sign-only stoichiometry, the currency rule and the unweighted pool mean. Recorded as a gap, not a
   stale text.
5. history.md section 5 and definition.md section 5 already list the study sheet's retired numbers (SS:351, :398,
   :410), item 23's stale "noisy-OR", and the prototype's stepped stability test. They are not repeated here.

---

## 7. What is the owner's

- Whether any departure in section 1 is admitted as a stated limit of the confirmatory model, or opened as work. Most
  are already recorded as limits or open rows: 9.81, 9.104 (b), 9.108, 9.110, 9.118, 9.136, 9.138, and EQ items 6, 10,
  11, 12, 17, 18, 19, 20, 23, 24, 25 and 28.
- Whether the four choices of section 2 without an `OD` justification need rows under the modelling rule.
- Whether a check of the G1 kind is wanted, and on which families first. Building it is engineering. Choosing the
  planted mechanisms' forms and reading the result is research.
