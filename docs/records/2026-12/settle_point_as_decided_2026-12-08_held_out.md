# held_out: what a fit on held-out perturbations can and cannot absorb in the as-decided settle point

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** What a fit on held-out perturbations can and cannot absorb in the as-decided settle point, on the
> owner's third point. One of six passes of the session's analysis of the as-decided settle point (8 December 2026); the
> filing note of `settle_point_as_decided_2026-12-08.md` (the synthesis) says what the six are, what the owner said, and
> where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 21).
>
> **Independent checks.** `settle_point_as_decided_2026-12-08.check.md` (adversarial, Opus 5.5) held 8 of its 16 items
> and partly held 8, refuting none. The body is not corrected for it; the synthesis keeps what survived.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, `settle_point_decided_1208/`, "this
> folder") name its working copy, which is not kept; the filing note of `settle_point_as_decided_2026-12-08.md` gives
> the filed name of each, and its scripts and outputs are under `settle_point_as_decided_2026-12-08/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at `666599cc` (on
> `main`). Several of its scripts name the session's worktree or scratch folder by absolute path; to run one again,
> point those paths at a checkout of the commit read and at the work folder.

Opus, 8 December 2026. Not research: every statement is a reading of the repository (path:line, quoted), mathematics
derived here (marked, with a numerical check), or marked "needs a Fable pass".

Worktree read: `/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208` at HEAD `666599cc`, read
only. Abbreviations: `PR` docs/preregistration.md, `OD` docs/open_decisions.md, `SS` docs/study_sheet.md, `RR`
configs/registered_rules.json, `LRE` mechanistic_pathway_learning/models/linear_response_encoder.py, `RMM`
experiments/run_main_model.py. Scripts and outputs of this pass are `held_out_toys.py`, `held_out_toys2.py`, `held_out_toys3.py` and
`held_out_toys_cprime_choice.py`, with `held_out_toys_output.txt`, `held_out_toys2_output.txt`,
`held_out_toys3_output.txt` and `held_out_toys_cprime_choice_output.txt`, in this folder. The prior reports of this morning (`../settle_point_1208/definition.md`, `inventory.md`,
`refute_counter.md`, `refute_evidence.md`) and this afternoon's sibling reports (`departures.md`, `open_choices.md` in
this folder) were read first; every claim used from them was re-read in the repository or re-derived here.

## 0. Scope, as the owner set it

- **Only the as-decided design**: amendment items 37f, 37g, 37h, 37k, 40 and 42, and rows 9.81, 9.112, 9.118, 9.138,
  9.153, 9.157 and 9.158, with the study sheet's as-decided passages. The built model enters only where the as-decided
  text keeps a part of it unchanged (the head's training rows, the split, the reach rule).
- **Excluded**: one gain per relation and every parameter-count or dimension-count argument. No item below rests on
  either. Where a toy uses a shared parameter, the parameter is the input weight, the entry gain, a learned headroom, a
  head weight or a fallback offset, never the sharing of a relation gain across edges.
- **The question**: the owner's third point, "As for the registered test, I would argue that a better fit to the true
  physiology is what's needed for the task", read against item 38, which makes the claim held-out prediction.
- **Withdrawn claims are not repeated** (`refute_evidence` 5): no amplification bound without fixed units, no claim
  that the head "cannot restore" a downstream node, no scalar averaging example, no "non-isolated roots" for integral
  feedback, and the sign check is not called the only or a current check against physiology.

## 1. What is held out, and what the head and the encoder can learn from training perturbations (part (a))

### 1.1 The claim and the test

- **The claim** (item 38 (a), `PR:3587-3591`): "For perturbations held out of training whole (genes by the registered
  disease-cluster grouping, drugs by item 25's target rule), the registered model ranks the labelled
  perturbation-symptom pairs above the unlabelled ones, within each symptom (macro) and pooled (micro), better than
  the best of the six registered baselines." It is a claim about labels: "The claim is about labels" (`PR:3591`), and
  "`induces` ... is not an assertion that the perturbation causes the symptom" (`PR:3593-3594`).
- **The test** is H1 unchanged (item 38 (b), `PR:3598-3600`): "the macro, micro and both within-strata readings of
  the tested model minus the best registered baseline of each reading, above zero on the held-out set, decided by the
  paired interval with no magnitude floor". H2 then asks whether "the content of the graph carries the prediction"
  against a rewired graph (`PR:3602-3604`). Both are read on labels. The level is one-sided 0.05 (`RR:16-18`), the
  bootstrap is over leakage groups (`RR:46-49`), and a symptom enters the macro average with at least five held-out
  positives (`RR:56-59`) and one training positive (item 25 b2, `PR:1958-1961`).
- **Derived here: what the macro reading can see.** AUPRC within a symptom depends only on the order of the held-out
  perturbations' scores for that symptom. So any change to the settle point that leaves, for every scored symptom,
  the order of the held-out scores unchanged leaves every macro reading unchanged; the micro reading also needs the
  order across symptoms kept. This is the invariance the rest of this report turns on. (Checked by the exact zeros of toys A1, A4' and
  A5, section 2.6.)

### 1.2 What is held out

- **Drugs**: a partition of the mechanism targets is drawn, and "a drug is held out whole when any of its targets is
  in it" (item 25 (a), `PR:1874-1878`): "The drug is never trained on, and at test time it is presented complete, so
  **the label is exact**". The registered size is one seventh of each side (`RR:41-44`, `held_out_fraction`).
- **Genes**: by "the registered disease-cluster grouping" (`PR:3587-3588`). The code also has a grouping that joins a
  drug with "every labelled gene it targets and every drug that shares a target node with it" (group_by
  "disease_cluster_and_targets", `mechanistic_pathway_learning/evaluation/experiment_data.py:290-291`); which grouping
  the confirmatory draw passes I did not check.
- **How much of a held-out drug's mechanism is new.** "a held-out drug carries at least one mechanism training never
  saw, and **61.2 percent of its mechanisms are new on average** ... the other 38.8 percent of a held-out drug's
  targets do appear in training through other drugs, so the model knows part of its mechanism" (`PR:1915-1918`). The
  strictest stratum, held-out drugs none of whose targets appears in training, is "**21.2 percent of the held-out
  side**" (item 25c, `PR:1978-1980`). These are measurements of 13 October 2026 on the table of that day, quoted here
  as the registration's own description of the rule, not as numbers about the confirmatory draw, which has not been
  made (decision 1.1 open, `OD:21`).
- **A leak the registration records.** On a gene/protein split graph, "a drug seeds its targets' protein nodes and a
  gene perturbation seeds its gene node, so no seed matches, and the gene perturbation of a held-out protein target
  stays in training unless the gene side's own rule happens to draw it"
  (`mechanistic_pathway_learning/evaluation/target_held_out_split.py:22-26`); the options that would close it are
  built and "**none is ruled**" (same file, `:32-35`). So a held-out drug's target protein can be driven in training
  by the loss of its own gene.
- **What is not held out.** "It does not cover the graph" (item 38 (c), `PR:3609`): the graph, the held-out drugs'
  mechanism edges and every sourced input (affinities, concentrations, headrooms) are built over every perturbation
  before the draw.

### 1.3 What the encoder can learn from training perturbations, as decided

All of these are fitted to the training rows' labels only; the held-out labels enter no loss, no early stopping (the
validation fold is one of the seven grouped folds of the training side, `RR:66-69`) and no propensity (item 34d's
r(t, s) is "the cell's labelled share on the fit rows", `PR:2665-2666`).

| learned quantity | as decided | where | shared across perturbations? |
| --- | --- | --- | --- |
| relation gains | unclamped; parameterisation open | 37f (5), `PR:3139`; `open_choices` C6 | yes (named only so the list is complete; no argument below uses their sharing) |
| per-channel input weight | kept from the build as far as I read; `exp(log_input_weight)` | `LRE:1106-1107`; `open_choices` C10 | yes, every perturbation |
| entry gain of the mechanism edges | kept from the build as far as I read | `LRE:1708` | yes, every drug |
| headroom per relation type | learned "only for the unsourced values" | 37f (4), `PR:3135-3138` | yes, every node of the relation type without a sourced headroom |
| receptor affinities and the D2 headroom | "learned from the first build, inside their clamps" | 37g, `PR:3187-3188` | yes, every perturbation that moves that receptor |
| occupancy of an unsourced compound-target pair | "starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value" | 37h, `PR:3218-3219` | **no: the offset belongs to one compound's pair** |
| per-node output gate | sigmoid of a linear map of node features | `LRE:1113-1117`, `LRE:1975` | weights shared; value per node |
| the saturation's form and slope | open ("Michaelis-Menten or Hill") | 37f (1), `PR:3132-3133`; `open_choices` C1-C3 | open |

A parameter with "no bound of any kind stays fixed" (37g, `PR:3167-3168`), so it learns nothing from any
perturbation.

### 1.4 What the head can learn from training perturbations, as decided (row 9.158)

- **Module membership** is grown each epoch from node profiles "formed over the training rows" (9.158 (4), `OD:268`),
  profiles "from responses only" (9.158 (7)), by absolute cosine similarity with members "flipped before averaging"
  (9.158 (8)), up to the description-length floor (9.158 (10)).
- **Module support** is limited by the reach rule: "No module of the tested model holds a node that fewer than two
  perturbation sources of a run's training rows can reach" (item 39, `PR:3893-3894`), the sources being "those of the
  training rows only" and never "a row of the validation or test fold of that fit, or of the held-out set" (39 (e),
  `PR:3942-3945`).
- **The reading**: a pointwise layer "one set of weights per node type and no bias" (9.158 (14)); per module a query of
  two numbers whose first key is "the size of its value, |v|, with no parameter" (9.158 (18)), a scale and a bias;
  hard-concrete links per module and symptom (9.158 (16)); leaks per symptom.
- **The prediction** is "each symptom's highest logit over the levels" (item 40 (2), `PR:4014-4016`), and a drug's
  profile columns are "the states behind its winning symptom logits, weighted" (9.158 (5)).

### 1.5 So, for a perturbation held out whole

- **Shared quantities transfer as fitted.** Every learned quantity in 1.3 and 1.4 except 37h's per-pair offsets is
  shared, so a held-out perturbation is read with the values the training perturbations set.
- **Per-perturbation quantities do not.** A held-out compound's unsourced pairs keep their class value, because their
  offsets receive no gradient from any training row (derived here: a pair's offset enters only its own compound's
  input, and that compound has no training row). A training compound's offsets are fitted.
- **What the head can read of it** is limited to nodes that at least two training seeds reach, inside modules grown
  from training profiles. A node only held-out perturbations reach "is never module support" (39 (b), `PR:3916`).

## 2. Which settle-point errors fitting can absorb for a perturbation held out whole (part (b))

Everything in this section is **derived here**. The toys are in `held_out_toys.py`, `held_out_toys2.py` and
`held_out_toys3.py` (outputs `held_out_toys_output.txt`, `held_out_toys2_output.txt`, `held_out_toys3_output.txt`), 20
synthetic worlds each. They stand for no pathway.

### 2.1 Two senses of "absorbed", and the condition for each

Write x*(p) for the physiological steady state of perturbation p (in some fixed node units), h(p; theta) for the
decided settle point with encoder parameters theta, and S_s(h; phi) for the head's score of symptom s with head
parameters phi. Training fits (theta, phi) on the training perturbations' labels.

- **Absorbed in the score**: for the held-out perturbations, the fitted model orders the scores of every symptom as
  the head would if it read x* itself (the oracle). Item 38's macro reading then cannot tell the two apart (1.1).
- **Absorbed in the state**: the fitted h(q; theta-hat) is close to x*(q) at the held-out perturbation q.

**Condition for absorption in the score** (derived here). It holds when both:

1. **Representable**: some (theta, phi) makes S_s(h(p; theta); phi) = g_s(S_s(x*(p); phi*)) for every perturbation p,
   training and held-out alike, with each g_s strictly increasing. The map g_s may differ by symptom; it may not
   differ by perturbation.
2. **Identified**: the training perturbations' labels select that (theta, phi), that is, no other parameter value
   fits the training rows as well while ordering the held-out ones differently.

Fitting then recovers it, in the limit of many training rows. A shared error can fail (1) because the head cannot
undo it inside a module, and a parameter can fail (2) because no training perturbation exercises it. The toys below
take one failure at a time.

**Absorption in the score does not imply absorption in the state.** In toy A1 the held-out settle point is off by 70
per cent at every node and the held-out AUPRC is identical to the oracle's (2.2). This is the gap the owner's third
point names.

### 2.2 Shared errors: absorbed only where they amount to a monotone transform of each symptom's score (toy A)

The same map is applied to every perturbation's true state; only the head (a scale and a bias per symptom, 9.158
(18)) is refitted on training rows.

| toy | error, the same for every perturbation | held-out AUPRC, model minus oracle | held-out state error |
| --- | --- | --- | --- |
| A1 | one global scale, h = 0.3 x* | +0.0000 (exact) | 0.700 |
| A5 | every member of every second module with the wrong sign | +0.0000 (exact) | 0.804 |
| A4' | one scale per module, modules disjoint | +0.0000 (exact) | 0.498 |
| A4 | one scale per module, modules overlapping (9.158 (9) allows overlap) | -0.043 | 0.454 |
| A2 | one scale per node, c_i ~ lognormal(0, 0.7), mean reduce | -0.046 | 0.688 |
| A2b | the same, under the attention whose first key is \|v\| (9.158 (18)) | -0.049 | 0.688 |
| A3 | an odd monotone transform at every node, sign(x) \|x\|^0.5 | -0.122 | 1.267 |

(Oracle AUPRC 0.431 to 0.436; standard deviation of the difference over worlds 0.013 to 0.029 where nonzero.)

- **Exact absorption** (A1, A5, A4') happens when the error multiplies each module's value by one number. The fitted
  scale of that symptom undoes it, including its sign: a sign error uniform over a module's members is invisible
  (A5). Under 9.158 (8) the members are flipped by their own training profiles, so a member whose sign is wrong in
  every perturbation is re-flipped as well.
- **No absorption** where the error varies between members of one module (A2, A2b, A4 with overlap). The decided
  reading has "one set of weights per node type" (9.158 (14)) and a query of two numbers per module (9.158 (18)), so
  it cannot rescale members one by one. A per-node error is shared yet not representable by the fitted parameters,
  so it fails condition (1).
- **A3 is worse than its size suggests.** Under 9.158 (8) a member's sign is that of its mean over the training
  rows. An odd monotone transform keeps every value's sign but not the sign of a mean. In the toy, 121 of 800 member
  signs changed (`held_out_toys2_output.txt`), so the reduce adds members that should cancel. Any saturation that
  bends large responses more than small ones is of this kind.

**For the decided design.** A shared error of the settle point is absorbed in the score only where it acts on a
module's value as one increasing (or one decreasing) map. The candidates are a global scale of the field and errors
uniform over a module's members, such as a wrong input weight or a wrong entry gain. A per-node departure is not
absorbed, nor one whose shape differs between members, such as a saturation of the wrong form at some members (the
sibling report's D1 and D4). In all three exact cases the settle point stays wrong (A1: 70 per cent).

### 2.3 Perturbation-specific errors: not absorbed, and the loss grows with their spread (toy B)

Each perturbation's input is off by its own factor a_p, entered before the map (an input-size error), drawn the same
for training and held-out perturbations.

| toy | error | held-out AUPRC, model minus oracle | state error |
| --- | --- | --- | --- |
| B | a_p ~ lognormal(0, 0.25) | -0.042 | 0.209 |
| B | a_p ~ lognormal(0, 0.5) | -0.088 | 0.429 |
| B | a_p ~ lognormal(0, 1.0) | -0.165 | 0.936 |
| B2 | as B at 0.5, but the training perturbations' inputs corrected, as a fitted per-pair offset would | -0.041 | 0.429 |

- A factor that differs between perturbations cannot be written as one map g_s for all of them, so condition (1)
  fails whatever the training size.
- B2 shows what per-perturbation parameters do. Correcting the training perturbations' inputs moves the held-out
  difference from -0.088 to -0.041, since the head is then fitted on undistorted values. The held-out perturbations'
  own factors remain, and so does the -0.041.
  37h's per-pair offsets are of this kind: a held-out compound's unsourced pairs stay at their class value (1.5).

**Which departures of the decided design are perturbation-specific** (derived here; each is a function of the
perturbation's own mechanism, size or level, so it varies between held-out perturbations):

- **The input size.** A compound's input is its occupancy at its targets (item 29, `PR:2474`; 37h). An error in a
  held-out compound's affinity, concentration or clearance (37h, 37k) is its own. An unsourced pair of a held-out
  compound sits at the class value with no fitted offset (37h, `PR:3218-3219`).
- **A complete loss entered as an additive push** (the sibling report's D2; `refute_counter` M1). Re-derived here: in
  a reaction with enzyme term -1 and substrate loop gains e (substrate to reaction) and d (reaction to substrate),
  the additive form settles at y_v = -1 / (1 + e d) where the loss of the enzyme makes the flux -1. With e = d = 0.9
  that is -0.552, with e = d = 0.3 it is -0.917, and with e = 0.9 and d = 0.3 it is -0.787 (checked with numpy). This
  holds with each edge's coefficient exactly right. So the attenuation is a factor set by each knocked-out reaction's
  own loop, a toy-B error at the seed, and the floor at -1 (37f (2)) does not remove it.
- **The level at which each symptom's maximum falls** (item 40 (2), `PR:4014-4016`). Where saturation moves that
  level, the error moves with it, and it differs between compounds.
- **Flags and readings that belong to one perturbation**: a fold's jump, an oscillation's centre (item 40 (4),
  `PR:4030-4037`) and a gene's branch where several stable states exist (item 40 (1), `PR:4008-4009`; the sibling
  report's D16).

### 2.4 A mechanism no training perturbation exercises: not identified, so it stays where it started (toy C)

A learned headroom H is shared by the held-out target nodes, standing for 37f (4)'s "learned headroom per relation
type" on unsourced nodes. In the truth those nodes saturate at H = 0.3; the model starts at H = 3. Other
perturbations reach them only weakly. The modules never hold them, as item 39 requires of a node only held-out seeds
drive.

| toy | split | training NLL at H = 3 minus at H = 0.3 | H after fitting | held-out AUPRC, model minus oracle | state error |
| --- | --- | --- | --- | --- | --- |
| C | by target (item 25's kind), H left at 3 | under 0.005 nats in every world | not identified; a gradient from 3 does not move | -0.010 | 0.499 |
| C' | the same, H at the training grid's minimiser (kept at 3 where the grid's best is within 0.001 nats of it) | spread over the whole grid at most 0.0047 nats (median 0.0012) | 0.1 in 5 of 20 worlds, by chance; 3 otherwise | -0.008 | 0.432 |
| C' | at random (training rows also seed the targets) | 77 nats (7 to 206) | 0.2 to 0.3 | -0.000 | 0.019 |
| C'' | by target, each module member fed by a held-out target | 0.000 nats | stays at 3 | -0.054 | 0.688 |

- **The same error is absorbed or not depending only on whether training perturbations exercise the parameter.**
  Under a random split the training rows pin H, and the held-out error vanishes. Under the target split the training
  likelihood is flat in H, so a gradient from the starting value does not move, and the held-out error stays.
- **In the decided design** the candidates are:
  - **37f (4)'s per-relation-type headroom**, at a node kind that only held-out compounds push near its ceiling. With
    a soft saturation of slope 1 at rest, the headroom changes a state by a term of order (z / H)^2 relative to z (for
    H tanh(z/H), z - z^3 / (3 H^2)), so weak drives carry almost no information about it.
  - **Target-specific quantities of held-out compounds none of whose targets is in training**, the "21.2 percent of
    the held-out side" of item 25c (`PR:1978-1980`, a measurement of 13 October 2026). These include 37h's offsets and
    any learned 37g affinity at a target only those compounds reach.
  - **A fold, a second stable state or an oscillation** that only a held-out exposure ramp crosses (item 40 (4) and
    (5)). The parameters placing it are then fitted only for where training ramps go.
- **The registration's own leak works the other way.** On the split graph a held-out compound's target protein can be
  driven in training by its own gene's loss (1.2). That exercises the target's downstream mechanism, so part of what
  this subsection calls unexercised is exercised by a gene. The options closing the leak are not ruled.

### 2.5 Errors at nodes only held-out perturbations reach

- **They are never read directly.** Item 39 counts reach "from the rows a model is trained on" (`PR:3942-3945`), and
  a node below a reach of 2 "is never module support" (`PR:3916`). 9.158 (4) forms profiles "over the training rows".
  So no module holds such a node, and an error there changes no score unless it propagates to a read node.
- **When it propagates, it is a toy-C error.** Its parameters are not identified by training, and toy C'' shows it
  costing 0.054 of held-out AUPRC with a training likelihood flat to 0.001 nats.
- **When it does not propagate, it is invisible to every label reading.** It is absorbed in the score trivially and
  is still a departure of the state. No registered reading would ever see it.

### 2.6 The invariances the held-out score rests on (checked)

- **Rank invariance of the macro reading** (1.1). It is confirmed by the exact zeros of A1, A5 and A4'.
- **Module growth reads |cos| between node profiles over training rows** (9.158 (8), (10)). Derived here:
  cos(c_i a, c_j b) = sign(c_i c_j) cos(a, b), so |cos| is unchanged by any per-node scale. Checked: the largest
  change over node pairs is 1.4e-15 for A2 (per-node scale). It is 0.40 for A3 (per-node square root), with Spearman
  0.82 between the two sets of entries, and 0.13 for B (per-perturbation factors, sd 0.5), Spearman 0.93
  (`held_out_toys_output.txt`, toy F). So a per-node scale error leaves the modules exactly as they would be. It still
  costs score through the reduce (A2). A nonlinear distortion or a perturbation-specific one also changes which
  modules form.

### 2.7 The converse: a better fit to physiology is not sufficient for a better label score (toy G')

- **The setup.** Labels carry, besides the physiology, a reporting path driven by a perturbation attribute rho that
  is unrelated to the state (standing for literature popularity). Compare the exact settle point x* with one
  displaced along rho by a fixed pattern on the read nodes.

  | displacement | held-out AUPRC, model minus exact physiology | state error |
  | --- | --- | --- |
  | x* + 0.05 rho | +0.044 | 0.280 |
  | x* + 0.1 rho | +0.032 | 0.560 |
  | x* + 0.2 rho | +0.018 | 1.120 |
  | x* + 0.4 rho | +0.009 | 2.240 |

  (`held_out_toys3_output.txt`.)
- **The result.** A settle point 28 per cent away from the physiology out-scores the physiology on held-out labels.
  If any shared parameter can produce such a displacement, fitting to labels pulls the settle point away from
  physiology.
- **What the decided design does about it.** The decided likelihood is built to keep reporting out of f. It carries a
  labelling propensity with "one popularity slope learned when a literature table is named" (item 34d,
  `PR:2665-2666`), and the head's f is "the probability that the link is real"
  (`mechanistic_pathway_learning/models/positive_unlabelled_likelihood.py:9-12`). Whether one slope and the cell
  constants carry all of the labels' non-physiological structure is unmeasured. H1 also compares against
  popularity baselines (`PR:3600-3602`).
- **The labels are not steady states.** A label is a union over doses, times and people (`refute_counter` section 6,
  item 9, which I re-read and keep). So even an exact steady state is not the gold standard for the label score.

### 2.8 Summary of part (b)

| kind of settle-point error | absorbed in the held-out score? | absorbed in the state? | toy |
| --- | --- | --- | --- |
| uniform over each module's members (global scale, input weight, entry gain, a module-wide sign) | yes, exactly | no | A1, A4', A5 |
| shared but varying between members of a module (per-node scale, wrong saturation form, overlap) | no | no | A2, A2b, A3, A4 |
| perturbation-specific (input size, complete-loss attenuation, peak level, fold, centre, gene branch) | no; the loss grows with the spread | no | B, B2 |
| in a mechanism only held-out perturbations exercise (headroom at their targets, their target-specific quantities, a fold only their ramps cross) | no: not identified, stays at its start | no | C', C'' |
| the same mechanism, exercised by training perturbations | yes, to the fit's accuracy | yes, if the form is right | C' random split |
| at nodes only held-out perturbations reach, not propagating to read nodes | trivially (never read) | no | 2.5 |
| displaced along a non-physiological correlate of the labels | rewarded, not merely absorbed | moves away | G' |

## 3. Checks that compare the model with physiology directly, and the ground truth each could use (part (c))

"Directly" means against a measured or sourced physiological quantity (a direction or size at a node, a dose at which
an effect appears), not against the symptom labels. Status is read from the repository on 8 December 2026.

**The current graph is not on this machine.** There is no `data/processed` directory in the main checkout and no
`graph_full_neuronal_split_binders_drugs_v5` build anywhere on disk; the only matches are test fixtures under
`/tmp/pytest-of-root`. No check below can be run on the current graph here until the rebuild of decision 1.2.

### 3.1 Checks against physiology

| # | check | status | what it compares | what it could see in the decided settle point | ground truth on disk |
| --- | --- | --- | --- | --- | --- |
| P1 | `experiments/check_linear_response_signs.py`, page `docs/generated/linear_response_sign_check.md` | built; run once, on the slice graph of 7 October 2026; retired as evidence by the owner on 27 October 2026 (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:17`, "they should not be counted as evidence of anything moving forward"); never run on a later graph | the sign of the **untrained** response at metabolites against the direction of the HPO laboratory-abnormality labels of monogenic genes ("Does the untrained linear response predict the direction of the metabolite changes measured in monogenic disease?", script :1). Pinned to `fixed_point_tolerance=None, input_weights="signed"` (script :49) and step counts 8, 32, 128 (:35) | sign errors at metabolites for gene losses, with no fitting, so nothing is absorbed. It cannot see magnitudes, compounds or non-metabolite nodes. It needs the saturating encoder to say anything about the decided design | **partly.** The terms need HPO's logical definitions in `hp-base.owl` (`mechanistic_pathway_learning/evidence/laboratory_abnormality_labels.py:4-9`; `docs/data_sources.md:66`), which are not in `data/raw/hpo` (only `hp.obo`, `phenotype.hpoa`, `genes_to_phenotype.txt`, `genes_to_disease.txt`). The label table `data/processed/laboratory_labels.parquet` is not on disk. Scale as history: 681 genes, 1,217 increased and 723 decreased pairs reaching the graph, in the "full data" column of `docs/generated/laboratory_label_coverage.md`, a page first committed on 7 October 2026 (`c68573cd`) that names no graph build or date in its text, so it describes the graphs of that day and not v5 |
| P2 | `mechanistic_pathway_learning/models/laboratory_readout.py` with `--laboratory-label-weight` | built; **off** in the registered model (default 0.0, `RMM:1970-1971`); used only by the development configurations `b3_*` with the sigmoid head (`experiments/run_main_model_batch.py:235-250`); "not implemented with" the refit (`RMM:2523-2524`) | an auxiliary loss on the training genes' measured metabolite directions, and on the held-out genes "sign agreement and AUROC" of the readout of the field (module docstring :1-10; `RMM:227-255`) | **the only built check that scores held-out perturbations against measured physiology.** Its readout is one linear map of the node state, shared by all nodes and without a bias (:4-6), so it tests direction up to one learned linear map. A global sign or scale error is absorbed (section 2.2); node-specific and perturbation-specific errors are not. Used as a loss, it would also pull the shared parameters toward measured directions | as P1 |
| P3 | Decision 9.81's count 2, `experiments/measure_saturation_counts.py` | coded, not run; owed on v5 before the saturation build (`PR:3153-3155`) | where the settled linear state falls below the floor at -1 or above a node's sourced headroom (script docstring, count 2). The headrooms are sourced physiology by 37e ("Headroom is (maximum - rest)/rest", `PR:3090`) | how often the linear settle point leaves the measured range, by seed, direct target and beyond. Once saturation is inside the loop (37f (1)-(4)) the state cannot leave the range by construction, so after the build the same count reads how often the bounds are active. It cannot say how far the true state differs | the sourced headrooms of 37e (`[P 13]`, `PR:3135`); I did not locate them as a file on disk |
| P4 | The node-level tests of the receptor-plasticity record, `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:759-772` (6.4, "none needing a label") | proposed by a Fable record; not run; the design of 9.118 is open ("the design is open", `OD:238`) | signs at D2 and the beta adrenoceptors, and a size: "The adapted amount at an input equal to 80 per cent blockade within 1.20 to 1.40" | whether an adaptive loop, once added, settles where the sourced plasticity says | the sizes are quoted in the record; no measurement file |
| P5 | `refute_counter` C3 (this morning, Opus): the model's own departure from -1 at each knocked-out gene's protein and reactions | proposed, not in the repository | the settled value at a complete loss against the -1 the repository's definition of a complete loss implies | the toy-B attenuation of 2.3 (y_v = -1 / (1 + e d)), and its spread across knockouts, which is what decides whether the held-out score can absorb it | none needed: the comparator is the repository's own definition |
| P6 | R1 and R5 of the 21 October record (`fixed_point_against_pharmacological_steady_state.md:295-305`) | proposed; never run; the record "should not be counted as evidence" (:17) | R1 sweeps relation gain ratios and R5 sets per-edge elasticities from BRENDA K_m and a brain concentration, both scored "held-out by gene" on the sign check | as P1, with a held-out split. Listed for completeness; this report draws nothing from R1's subject | as P1, plus `data/brenda` (a regulation subset, not K_m) |
| P7 | The comparative checks, `configs/comparative_checks.csv`, item 6 (`PR:1331-1333`) | built as a statement table (214 rows: 181 two-drug, 23 enzyme activity, 5 displacement, 5 carrier level); read after scoring | the model's predicted symptom with a carrier or a clearing enzyme lowered, or between two compounds, against a quoted label or paper. "Only the two-drug kind is a test of a model; the carrier, displacement and enzyme kinds go through relations no label varies and are reported without a verdict" | the direction of a perturbation-specific change (binding, clearance) through the decided 37j and 37k mechanisms. It is at the symptom level, so it tests the settle point only through the head | yes: the CSV, with its quotes |
| P8 | The physiology audit, `experiments/audit_physiology.py` with `configs/physiology_validation_set.csv` (decision 9.51) | built; last run 17 October 2026 on the v4 tables (`docs/generated/physiology_audit.md:3`) | the **graph and the evidence table** against 60 cited chains and negatives. It does not read the model | nothing about the settle point as built. Derived here: its PET-occupancy rows (for example haloperidol, DRD2, parkinsonism, "the risk of extrapyramidal side-effects was significantly increased in patients with occupancy above 80%", row 2) state a dose at which an effect appears. Item 40's ramp reads each symptom over occupancy levels k/N (`PR:4010-4011`), so the level at which a symptom's logit rises could be compared with such a threshold. That use is this report's suggestion and is not in the repository | yes: the CSV (60 rows; tier and citation per row) |
| P9 | A held-out benchmark of known routes, and a route-faithfulness test by ablation (`docs/records/2026-11/design_review_2026-11-20.md:227-238`) | proposed in a review; not ruled | the routes the model credits for a symptom against routes curated in advance | which nodes carry a held-out perturbation's effect, which the label score cannot see (section 2.1) | the 60-row set and the curated modules, both "curated in view of the graph, so the routes would have to be frozen" (:232) |

### 3.2 Checks that are not against physiology (listed because the brief names them)

| check | what it compares | why it cannot see a settle-point departure |
| --- | --- | --- |
| The planted checks of 9.158 to 9.161: `experiments/run_planted_module_readout_test.py`, `run_planted_head_checks.py`, `run_planted_head_checks_rerun.py`, `run_planted_growth_check.py`, `run_planted_treatment_differentiation.py` | the head, the links, the growth rule and derived relief against labels planted from a synthetic field | every field is "the truncated linear response h = sum over t = 0..R of (g A)^t u" with A "normalised symmetrically by degree" and one gain g (`run_planted_module_readout_test.py:14`, `:265-275`). The other four import that function (`run_planted_growth_check.py:182`, `:830`; `run_planted_head_checks_rerun.py:206`, `:1268`; `run_planted_treatment_differentiation.py:159`, `:256`). The data are drawn from a linear class and given to the head, so no structural departure of the settle point is present in them |
| The exposure-ramp pilot (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md`; `tests/test_exposure_ramp.py`) | the ramp rule against its own map and that map's ODE | the planted networks are "test values, not sourced, registered or physiological" (pilot :45-47) |
| Solver tests (`tests/test_linear_response_root_finder.py`) | the root found against F's fixed point | numerical only |
| R0 of the 21 October record | the fixed point under per-node rates against uniform rates | "Changes the steady state: no, by theorem" (record :291) |
| R2, R3, R4 of the 21 October record | validated on drug labels by stratum (R2, R3) or a rate table (R4) | label-side or input-side |
| `refute_counter` C1, C2 | sign-consistent routes and merges, from the graph alone | graph properties |
| `refute_counter` C4 | count 2 (P3 above) | as P3 |
| `refute_counter` C5 | the four H1 readings with a distorted settle point, on development labels | measures what the labels can see, which is section 2's question, not physiology |
| `refute_counter` C6 | the gene branch from the root-finder against a ramp; the stability of rest under fitted parameters | the model against itself |
| `refute_counter` C7 | compound input sizes on the v5 tables | input side |
| The inventory's G1 | the fitted model's settle point against the exact steady state of a planted mechanistic system with the model's exact graph | against a known nonlinear system, which is the owner's thought experiment run on synthetic physiology. Choosing the planted forms is research (inventory section 7). It answers how far "perfect graph, best parameters" sits from a given mechanism; it is not a measurement of human physiology |
| The occupancy calibration (item 5c, `PR:1259-1280`; `configs/occupancy_calibration.json`, 115 fitting compounds) | imputed occupancies against those computed from a measured unbound concentration | the input, not the settle point |
| Perturb-seq observations on regulation edges (decision 9.91; `mechanistic_pathway_learning/graph/perturbseq_responses.py:1-31`) | the sign of a knocked-down factor's direct target change against the edge's sign | graph evidence for one edge, in K562, "a chronic myeloid leukaemia line, not a neural one" (:25) |
| Row 9.110's proposed count of genes labelled for both a loss and a gain of function (`OD:230`) | label coverage | label-side |

### 3.3 Ground truth on disk that no registered check uses (derived here; each needs an owner's decision and, for its meaning, a Fable pass)

- **Mouse knockout clinical chemistry.** `data/raw/impc/statistical-results-ALL.csv.gz` (564 MB) has rows with
  `procedure_name` "Clinical Chemistry" and parameters such as Calcium, Albumin, Phosphorus, Total cholesterol,
  Glucose, Potassium, Sodium, Chloride, Iron, Triglycerides, Free fatty acids, Glycerol, Urea and Creatinine. Each row
  carries `genotype_effect_parameter_estimate`, `effect_size` and `p_value` columns (header and counts read
  here over the first 400,001 rows).
  - This is a measured direction and size at circulating metabolite nodes for gene knockouts, from one pipeline. That
    meets the uniform-method rule of `CLAUDE.md` ("A quantity compared across populations is measured by one method").
  - IMPC already enters the project as symptom evidence (`docs/data_sources.md:46`). Using its clinical chemistry as a
    settle-point check would need the rows used as labels kept apart.
  - It is mouse and peripheral. Mapping parameters to graph metabolites, and whether a mouse knockout's blood value
    stands for the human state the graph models, **need a Fable pass**.
- **Genome-wide knockdown transcriptomes.** `data/raw/replogle2022/K562_gwps_normalized_bulk_01.h5ad` (358 MB) holds,
  per knockdown, the z-score of every measured gene (`perturbseq_responses.py:5-8`).
  - The repository reads only direct factor-to-target edges from it. A settle-point check could compare the decided
    response at gene nodes two or more steps from the seed, which the edge evidence did not use.
  - K562 is not neural, and a CRISPRi knockdown is partial, so the input would be the measured knockdown size
    (`fold_expr`), not -1. Whether a K562 transcriptome says anything about the modelled brain classes **needs a
    Fable pass**.
- **Directional phenotype terms by name.** `data/raw/mgi/mp.obo` has 423 terms named "increased/decreased
  circulating ... level", and `data/raw/hpo/hp.obo` has 1,077 names beginning "Increased" or "Decreased" (counted
  here). Neither file holds the logical definitions that tie a term to a ChEBI entity (`mp.obo` has no
  `intersection_of` line), so mapping by name would be a weaker route than P1's.
- **What the brief asked for and is not on disk.** I found no compound-perturbation omics: no transcriptomic,
  metabolomic or proteomic response of human or brain tissue to a medication, and no microdialysis table in
  `data/raw`. A grep of `docs/data_sources.md` for "L1000", "LINCS", "connectivity map", "metabolom" and
  "microdialysis" finds nothing; "proteom" finds only the reference proteome and the Human Protein Atlas rows, which
  are not perturbation data. A grep is not proof of absence. The only compound-side physiology on disk is at the symptom level (P7) or the occupancy level (P8, the
  occupancy calibration).

## 4. Where the owner's argument holds, and where it needs qualifying (part (d))

The owner: "As for the registered test, I would argue that a better fit to the true physiology is what's needed for
the task." Below, "the task" is read two ways: the registered test (H1 on held-out labels, item 38) and the project's
purpose as the registration states it.

### 4.1 Where it holds

1. **The registered test cannot tell a physiological settle point from a wrong one whose error it absorbs.**
   - In toy A1 the held-out settle point is off by 70 per cent at every node, and in A5 half the modules' members
     have the wrong sign (state error 0.80). In both, every held-out AUPRC equals the oracle's to four decimals
     (2.2).
   - The registration says as much: "The claim is about labels" (`PR:3591`), "It does not cover the graph"
     (`PR:3609`), and causation "is not claimed" (item 38 (h)).
   - So passing H1 is not evidence that the settle point is physiological, and the owner is right that the test is
     not a test of the physiology.
2. **Under the registered split, the errors fitting cannot absorb are the ones the split is built to expose.**
   - Item 25 holds a drug out when any of its targets is held out, because "this is what puts a mechanism the model
     never trained on into every held-out drug" (`PR:1888-1889`).
   - Toy C shows that a mechanism only held-out perturbations exercise is not identified by training: the training
     likelihood is flat to 0.001 nats, the parameter stays where it started, and the held-out score loses up to 0.054
     (C''). The same error is absorbed under a random split (C', difference -0.0001).
   - Perturbation-specific errors (input size, complete-loss attenuation, peak level, fold, oscillation centre, gene
     branch) are not absorbed at any training size and cost 0.04 to 0.17 of held-out AUPRC in toy B. Per-perturbation
     corrections fitted on training rows do not transfer (B2).
   - For these, the only remedy is that the settle point be right before fitting: a better fit to the physiology in
     exactly the parts the held-out perturbations use alone. **For the registered task itself, the owner's argument
     holds for every error that is perturbation-specific, varies between a module's members, or sits in a mechanism
     no training perturbation exercises.**
3. **The project's stated purpose needs the state itself, not only its ranking.**
   - The one tested model was chosen because "only the linear-response encoder has a closed-form steady state, so
     only there can the sensitivity of a label to a sign-disputed edge ... be read without a training run"
     (`RR:28`).
   - The owner's reason for one tested model was "this is more about mechanistically identifiably predictive
     nosology" (`PR:2644`).
   - The modules are grown from settle-point profiles (9.158 (7)), and the nosology readout (item 26), P1's pathways
     and derived relief (decision 9.162) read the modules.
   - An error absorbed in the score can still change the modules: a per-node square root changes the |cos| entries
     by up to 0.40 (Spearman 0.82) and a perturbation-specific factor by 0.13 (0.93) (2.6). It can also change the
     signs members are flipped by (121 of 800 in A3).
   - And `CLAUDE.md` makes the physiological version the default: "The version closest to physiology is used"
     (`CLAUDE.md:25`).

### 4.2 Where it needs qualifying

1. **A better physiological fit is not necessary for all of H1.** Errors that act on each module's value as one
   increasing or decreasing map (a global scale, a wrong input weight or entry gain, a sign or scale uniform over a
   module's members) are absorbed exactly by the fitted scale and bias (A1, A4', A5). For the registered score only
   the order-relevant part of the physiology matters, and that part is smaller than the whole. This holds for the
   macro reading by the rank invariance of 1.1; the micro reading also needs the order across symptoms, and whether
   the per-symptom scale and bias restore it was not computed here.
2. **A better physiological fit is not sufficient for a better H1 either.**
   - The labels are not steady states. They are "present or absent" (`SS:204`) and not dose-resolved ("labels not
     being dose-resolved", `PR:3369`). A label is a union over doses, times and people (`refute_counter` section 6,
     item 9).
   - In toy G' a settle point displaced from physiology along a reporting variable (state error 0.28) out-scores the
     exact physiology by 0.044 of held-out AUPRC.
   - The decided likelihood is meant to keep reporting out of the head's f, through a propensity with "one popularity
     slope learned when a literature table is named" (`PR:2665-2666`). Whether that suffices is unmeasured.
   - So H1 cannot be used to detect a better physiological fit, and fitting to labels can pull a shared parameter
     away from physiology where any such reporting structure remains.
3. **Nothing in the registration measures physiological fit.**
   - The only built check that scores held-out perturbations against measured physiology is the laboratory readout
     (P2). It is off in the registered model (`RMM:1970-1971`) and not implemented with the refit (`RMM:2523-2524`).
   - The sign check (P1) was retired as evidence and ran on the slice graph only.
   - The other physiological checks of section 3.1 are proposals.
   - The ground truth on disk is directions at circulating metabolites and transcripts (3.3), and the human
     laboratory terms' logical definitions are not on disk.
   - So "a better fit to the true physiology" has no registered measure today. Making it part of the task would take
     an amendment, which is the owner's; a check, which is engineering; and, for what the ground truth means for the
     modelled brain states, a Fable pass.
4. **Magnitudes cannot be compared until the units are fixed.**
   - The decided floor and headroom read the state as a fractional deviation. Row 9.110 states the condition, "with
     the input weight fixed at 1 and the seed given as a fraction of activity (a knockout is -1), the field is a
     fractional deviation" (`OD:230`), and the row is open.
   - The input weight is learned as built (`LRE:1106-1107`), and I found no ruling that fixes it.
   - Directions can be compared now. Sizes need that ruling first.
5. **Part of what this report calls unexercised is exercised by a leak the registration records.** On the split
   graph a held-out drug's target can be driven in training by its own gene's loss
   (`target_held_out_split.py:22-26`), with the options that would close it "**none is ruled**". So how much H1 depends
   on a-priori physiology, rather than on what training absorbs, depends on an unruled choice.
6. **The claim's wording is the owner's.** Item 38's heading and (a) were accepted by the owner on 23 November 2026
   ("wording accepted", `PR:3578`). The owner's present point bears on what the task needs, not on what item 38
   claims. Whether the claim should change is theirs to decide.

### 4.3 In one paragraph

The owner's argument holds for the registered task wherever the settle-point error is perturbation-specific, varies
between a module's members, or lies in a mechanism or region only held-out perturbations reach. Fitting cannot absorb
those, and item 25's split is built to produce exactly that regime. It holds without qualification for the project's
stated purpose, which reads the settle point and the modules, not only the ranking. It needs qualifying in four ways:

- Errors uniform over each module's members are absorbed exactly, so H1 does not need them right.
- A better physiological fit does not guarantee a better H1, and H1 cannot detect one.
- Nothing registered measures physiological fit.
- Sizes cannot be compared until the units are ruled.

## 5. Needs a Fable pass

None of these is answered here.

1. **Which node kinds only held-out compounds would push near a ceiling**, and whether their headrooms are sourced
   or fall to 37f (4)'s learned fallback. This decides how much of toy C applies on v5. Which nodes held-out compounds
   reach is engineering once the draw exists; whether the ceilings are sourced is research.
2. **How widely the perturbation-specific factors spread**: the occupancy errors of 37h's class fallback against
   sourced values, and the substrate-loop gains at knocked-out reactions (2.3). Toy B's loss grows with the spread.
3. **Whether IMPC's clinical-chemistry parameters can stand for the modelled human states**, how to map them to
   graph metabolites, and whether mouse knockouts' blood values bear on brain-cell nodes (3.3).
4. **Whether K562 knockdown transcriptomes bear on any modelled brain class's regulation** beyond the edge evidence
   already taken from them (3.3).
5. **Whether the labels carry reporting structure beyond what one popularity slope captures** (2.7). That is the
   condition under which fitting to labels pulls the settle point away from the physiology.
6. **What a physiological comparator would be for a compound's settle point**, given that no compound-perturbation
   omics is on disk (3.3). The PET-occupancy thresholds of `configs/physiology_validation_set.csv` are one candidate
   at the dose level (P8). Their reading is research.

## 6. For the owner (none of this is ruled)

- **Whether the task should include a measured physiological fit beside H1.**
  - The built laboratory readout (P2) already scores held-out genes' metabolite directions. It is off in the
    registered model and not implemented with the refit.
  - Registering it as a descriptive reading, or as a loss, would be an amendment.
  - Using it as a loss would also move the fitted parameters, so it is a change to the tested model and not only to
    what is reported.
- **Whether the unit ruling of row 9.110** (input weight fixed at 1, seeds as fractions of activity) should come
  before any comparison of sizes (4.2, item 4).
- **Whether to close the gene/protein leak of item 25** (`target_held_out_split.py`, options built, none ruled). It
  decides how much of a held-out compound's mechanism training exercises (2.4).
- **Whether item 38's claim should change.** Its wording is the owner's (`PR:3578`).

## 7. Discrepancies noticed (recorded, not fixed; this pass is read-only)

1. **`docs/generated/laboratory_label_coverage.md` names no graph build and no date** in its 19 lines. Its first
   commit is `c68573cd`, 7 October 2026. `CLAUDE.md` asks that "A number is reported with the graph version ... and
   the date it was measured". The sign-check page has the same gap, which the 21 October record already notes ("The
   table carries no graph version and no provenance stamp").
2. **Item 25 (a)'s description of the gene side and the code differ on a split graph.** The code's docstring
   records it, with the date of its own correction (`target_held_out_split.py:20-31`). The registration's text was
   not changed with it, and the closing options are unruled. This is already recorded in the code. I add it here
   only because 2.4 depends on it.

## Summary

- **(a) What is held out, and what fitting learns.**
  - Item 38 claims held-out label ranking, "The claim is about labels" (`PR:3591`), for drugs held out whole by item
    25's target rule and genes by disease cluster. The graph is not held out (`PR:3609`).
  - Every learned quantity of the decided encoder and head is shared across perturbations, except 37h's per-pair
    occupancy offsets. So a held-out perturbation is read with training-fitted shared values, and its own unsourced
    pairs stay at their class value.
  - The head reads only nodes that at least two training seeds reach (item 39), inside modules grown from training
    profiles (9.158 (4)).
- **(b) What fitting can absorb** (derived; toys checked over 20 worlds each):
  - **Absorbed exactly in the score, not in the state:** errors uniform over each module's members (a global scale,
    a module-wide scale or sign). Held-out AUPRC is unchanged to four decimals with a 70 to 80 per cent state error.
  - **Not absorbed:**
    - shared errors that vary between members of a module: -0.044 to -0.122 of held-out AUPRC;
    - perturbation-specific errors: -0.042 to -0.165, growing with their spread, with per-perturbation corrections
      not transferring;
    - errors in mechanisms only held-out perturbations exercise: training likelihood flat to 0.001 nats, parameter
      left at its start, up to -0.054. The same error is absorbed under a random split.
  - Item 25's split is built to produce the unexercised case.
- **(c) Checks against physiology.**
  - The laboratory readout scores held-out genes against measured metabolite directions; it is built but off.
  - The sign check is retired, and was run on the slice graph only.
  - Count 2, the plasticity node tests, C3, R1 and R5, the comparative checks, the physiology audit and a route
    benchmark are proposals, symptom-level checks, or graph checks.
  - The planted checks, the ramp pilot, R0, R2 to R4, C1, C2 and C4 to C7 are not against physiology. G1 is against
    a synthetic mechanism.
  - On disk: IMPC clinical chemistry and K562 knockdown transcriptomes, which no settle-point check uses. HPO's
    logical definitions are not on disk, and there are no compound-perturbation omics.
- **(d) Verdict.**
  - **Holds:** the registered test cannot certify physiology, and for the registered task the owner is right about
    every non-absorbable error, which the split makes central.
  - **Qualified:** the uniform errors need not be right for H1; a better physiological fit is not sufficient for a
    better H1 (toy G': +0.044 for a displaced state); nothing registered measures physiological fit; sizes need row
    9.110's unit ruling first.
