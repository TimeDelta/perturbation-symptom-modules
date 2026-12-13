# Refutation of the grouped-parameter design and identifiability passes

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The refutation of the design (`grouped_learned_parameters_2026-12-09_design.md`) and the
> identifiability pass (`grouped_learned_parameters_2026-12-09_identifiability.md`) on grouped learned parameters; one
> of four passes of the session's answer of 9 December 2026. The filing note of
> `grouped_learned_parameters_2026-12-09.md` (the synthesis) says what the four are, what the owner said, and where each
> scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 17).
>
> **Checked in turn.** No pass checked this check; the synthesis kept what it found and re-ran its scripts.
>
> **Since.** Later the same day the owner wrote: "Right. I wasn't suggesting to LEARN the aggregation operator. Just
> specifying it by type" (14:05 UTC); "also, for the future, i'm not going to be suggesting learning that many extra
> things in an already data-sparse setting" (14:25 UTC; made a rule in CLAUDE.md by commit `8b0bd2ed`); "but i mean the
> exact constants in the saturation function would be different per edge, physiologically" (15:03 UTC); and "yes please"
> (15:15 UTC) to the plan in which each edge's saturation constant is sourced and none is learned. That plan is recorded
> in `docs/open_decisions.md` separately from this filing (drafted as row 9.167); the draft of that row leaves to the
> owner whether an edge with no sourced resting concentration takes a value for a group or stays linear. The learned
> group values designed here answer the question as put at 07:15 UTC.
>
> **Paths.** Names of the session's scratch directory in it (`grouped_params_1209/`, `aggregators_1209/`, absolute
> `/tmp/...` paths) name its working copy, which is not kept; the filing note of
> `grouped_learned_parameters_2026-12-09.md` gives the filed name of each, and its scripts and outputs are under
> `grouped_learned_parameters_2026-12-09/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `666599cc` (on `main`). Several of its scripts name the session's worktree
> or scratch folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the
> work folder.

Refutation pass, Opus 5.5, 9 December 2026. **This is not research** under CLAUDE.md "Models". No literature and no
web page was read, and nothing physiological is asserted from memory. Every statement here is one of three kinds:

- a reading of the repository, cited path:line with a short exact quotation;
- mathematics derived here, marked "derived here" and checked in `refute_checks.py`;
- an item marked **needs a Fable pass**.

Every number is a test value on a synthetic design, not physiology, unless the line says it reads the repository or a
build.

**Read.**
- The worktree `record-answers-1208` at `666599cc` (= origin/main). It was read only and is unchanged (`git status`
  clean, HEAD `666599cc` after the run).
- `design.md` and `identifiability.md` in this directory, with their outputs (`design_checks_output.txt`,
  `identifiability_checks_output.txt`, `identifiability_cites_output.txt`).
- The structure of `identifiability_checks.py`, so as to rebuild its designs. Nothing from it was imported.
- The previous workflow's `aggregators_1209/report.md`: sections 0, 1.1 to 1.3, 2.1, 3.2, 3.6 to 3.8, 6, 7 and 8.
- `aggregators_1209/math.md`: sections 1 and 2.6.

**Files**, all in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/grouped_params_1209/`:
- this report, `refute.md`, and its log, `refute.progress.md`;
- `refute_checks.py`, with its output in `refute_checks_output.txt`. It checks R1 to R3, R9 to R16 and R20 to R22.
  It uses numpy only and complex-step derivatives (exact to machine precision). It sets no eigenvalue threshold and
  takes its own random draws;
- `refute_cites.py`, with its output in `refute_cites_output.txt`. It was run from the worktree root and holds 117
  quotations: every repository quotation of the two reports, plus the ones this report adds. 116 are found at their
  cited lines.

**Abbreviations** are those of `design.md`:
- PR `docs/preregistration.md`;
- OD `docs/open_decisions.md`, cited by line (a decision row is one line);
- SS `docs/study_sheet.md`;
- LRE `mechanistic_pathway_learning/models/linear_response_encoder.py`;
- NOH `mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py`;
- ED `mechanistic_pathway_learning/evaluation/experiment_data.py`;
- RI `mechanistic_pathway_learning/graph/reactome_import.py`;
- REC `docs/records/2026-12/item37a_pore_reactions_2026-12-06.md`.

"D" marks `design.md` and "I" marks `identifiability.md`. In quotations, "[compound]" stands for the word the owner
asked not to be used.

**Verdicts.**
- **holds**: the claim survives the checks.
- **corrected**: the claim stands only with the stated change or condition.
- **refuted**: the claim is false as written, or nothing on disk supports it. That is the default where support is
  missing.

## 0. The answer in brief

**The arithmetic of both passes reproduces.** Their recommendations do not all survive. Three table rows (T1, T2,
T7), and 9.154's offsets under one reading of `[R 9]`, learn a value edge by edge, or would, without saying so. Several identifiability claims in identifiability.md's section 0 hold only
for a depth-1 graph and for a head that the project does not have as built.

**Reproduced independently (section 6).**
- design.md: every G-check (G1 to G12). The one slip is G1 (c)'s spread at x = -0.9, which is 0.22, not 0.21.
- identifiability.md: I1, I3, I5 (Q18), I6 A and B, and the I8 and I9 forms. My own draws come within Monte Carlo
  noise, for example:
  - I3: 0.2805 against 0.281 and 75.83 against 75.6;
  - Q18: 0.502 against 0.504;
  - I6 B: 0.7395 to 0.7406 against 0.746 to 0.747.
- Repository quotations: 116 of the 117 checked sit at their cited lines. The one miss is identifiability Q5's
  "PR:3167", for words that run on to line 3168.

**Refuted or corrected on the seven points the task names.**

1. **Learning edge by edge in disguise.**
   - **T7's "learned per pore population" is per edge.** The record of 6 December gives "52 populations over the 56
     pore reactions" (REC:116-117). So at least 48 populations hold one pore each (derived here).
   - **T2 learns per edge for compounds.** Its compound row rests on 37h's per-pair offset. 37h's fallback is in any
     case "not used for receptor ligands at all" (PR:3226-3227), and receptor sites are among T2's cases (rows 5
     and 14).
   - **T1's evidence bound learns per edge.** T1 calls for an "evidence bound where a K and S0 range is sourced".
     Under 37g, "The affinities are learned from the first build, inside their clamps" (PR:3187-3188). A sourced
     per-edge range therefore becomes a per-edge learned value.
   - **Both passes' lists for the owner miss two per-edge learned quantities already registered or ruled:**
     - 37g's per-pair learned affinities;
     - 9.122's "one categorical gate per contested pair" (OD:242).
   - **Both passes miss the most direct precedent for grouping.** In 37i the owner replaced per-isoform gates with "one
     binary gate per [compound]" shared over the isoforms (PR:3267-3269).
   - **No group-size floor.** Neither pass says what happens to a group of one or two edges. A group of one is a
     per-edge learned value. The scratch build's smallest groups hold 2 and 4 edges.

2. **Keys.** Every key the passes call held is loaded, and compartment is loaded too (ED:742). But `reversible` and
   `subsystem` are constant on every Reactome reaction: `reversible=False, subsystem="Reactome"` (RI:590). So T9's keys
   do not separate Reactome reactions, and rho cannot reach a Reactome reversible reaction as built.

3. **The gain read as e.**
   - **Holds at a positive FACTOR.** The single-substrate law is exact (2.2e-16).
   - **Floor.** The claim that this placement "keeps the floor at every value" holds for positive signs only. A
     negative-sign factor 1 - f_e(x) falls below zero once x > 1/(2e - 1), for e > 1/2 (R2).
   - **ROUTES (design 3.1), corrected.** Wherever the route shares are themselves learned (T6 between groups, T7,
     T11's pi_s), the gain read as e is a second learned value on the slope pi e:
     - mixed-only nodes leave rank 2 of 3 at rest;
     - SE(Delta) rises from 0.60 to 2.82 at moderate sizes;
     - the cyclase's (pi_s, e_Gs, e_bg) has rank 2 of 3 (R3, R13).
   - **SITE.** Fixing the gain at 1 holds for the multiplier placement too, which design.md did not check: rank 2 of
     3, and 1 - g = -0.20 at g = 1.2.
   - **T5 contradicts design.md's own rule in 1.1** by learning e beside the gain at SUM edges.

4. **Shares.** Every proposed parameterisation sums to 1 and keeps the floor (R3), so that point **holds**. But I7's
   "no curvature is needed" holds only while each route's e is known (R13).

5. **Identifiability claims with an unstated condition.**
   - **Depth 1.** identifiability.md's section 0 says the "groups' common level is not identified at small or moderate
     sizes ... about 75 whatever k". That is a depth-1 result:
     - with seeds at two depths, one all-edge group has SE 0.69 at moderate sizes and 0.23 at large ones (R11);
     - the pass's own I6 C and I9 give 0.19 and 0.45 to 0.78.
   - **The head.** The synthetic head has one slope per module. The as-built head has "One learnable [0, 1] gate per
     (pathway module, graph node)" (NOH:44). With those gates learned, the group e's SE rises from 0.56 to 2.93 at
     moderate sizes (R15). As decided, 9.158 removes the supports (SS:160) and reduces each module by attention over
     its members (OD:268). Neither head is the synthetic one.
   - **Head slope 5** is unstated in section 0. At slope 15, 75.6 becomes 4.03.
   - **Two results in (f) reverse.**
     - With a spread of sigma 0.25 the group beats a sourced value of factor 1.4 (0.0145 against 0.0203).
     - Per-edge learning beats the group from about 100 large perturbations per edge, or about 1,000 moderate ones (R14).
   - **"14 to 50" should read 26 to 51** in section 6.
   - **"inf" is a threshold verdict.** The underlying standard errors are of order 1e4 to 1e5, not infinite (R20).

6. **Registration.**
   - identifiability.md 1.1 equates 37f (4)'s headroom with an edge's e as if derived. That is the open edge reading,
     and 37f (3)'s headroom is "per node" (PR:3134-3135).
   - identifiability.md calls `power_mean` a registered precedent, but "The mixture is not in the registered model"
     (NI:78).
   - design.md 5.4 says 9.154 "fits every sourced per-edge constant". It fits only values whose source states a spread
     (OD:264), and with `[R 9]` set at a publication it can be one offset per value.

7. **The owner's words.** Both passes read them within "I meant no learned per edge" and "The edges could be grouped
   or something with learned params", so this point **holds**. One wording overreaches slightly: identifiability.md
   1.1 says a group parameter "is allowed". "Could be ... or something" is a suggestion. 37g's bound rule and the
   one-by-one rule still apply to each grouping.

## 1. Does any recommendation learn a value edge by edge? (task point 1)

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1.1 | D 0: "Every quantity the operator table uses can meet 'no learned per edge'" | **corrected** | True only once 1.2 to 1.5 below are changed. As written, three rows (T1, T2, T7) learn a value per edge for some edges. |
| 1.2 | D T7: the conductance share is "learned per pore population ... only between populations" | **refuted** as a group value | The same-pore table of 17 November 2026 gave "52 populations over the 56 pore reactions" (REC:116-117), and that table "is held nowhere either" (REC:117). Derived here: with s single-pore populations, s + 2(52 - s) <= 56, so s >= 48. A logit per population is a logit per pore edge for at least 48 of the 52. Only T7's other option, "fixed equal split", meets "no learned per edge". |
| 1.3 | D T2: for compounds, "37h's class fallback already applies (PR:3218-3223)" | **refuted** | 37h's fallback carries "a per-pair offset shrunk toward the class value" (PR:3219), one learned value per `targets` edge, which design.md flags itself (5.3, Q1). And receptor sites are among T2's cases (rows 5 and 14), where 37h says "The fallback is not used for receptor ligands at all" and "no value for receptor ligands: send to sourcing" (PR:3226-3227). So T2's compound row rests either on a per-edge learned offset or on a fallback the owner withheld. |
| 1.4 | D T1 constraint column: "Evidence bound where a K and S0 range is sourced" | **corrected**: it learns per edge | 37g learns sourced values inside their evidence: "The affinities are learned from the first build, inside their clamps" (PR:3187-3188), and "elsewhere a learned affinity is clamped to its own published range" (PR:3194-3195). K and S0 are per edge (9.81 (3), OD:201), so an e learned inside a sourced range is a learned value per edge. Under "no learned per edge", a per-edge sourced range would have to be fixed at a point, which departs from 37g's registered practice. That is a question for the owner (section 8, Q-A), not a design default. |
| 1.5 | D 1.1: the rule "a sourced value carries no learned parameter on top of it (9.154's error offsets aside)" | **corrected** | The confounding argument behind it (G1, G2) is sound for a *second* learned value on one slope. But 37g's registered practice is to learn a sourced value inside its bound, and that is one learned value, not two (PR:3187-3188, 3194-3195). The rule as written excepts 9.154 and not 37g, so it contradicts a registered item without saying so. Reworded, it holds: "no second learned value beside a sourced or group-learned one". |
| 1.6 | D 5.3 and Q1; I 11 Q1: the per-edge learned quantities already in the design are "37h's per-pair affinity offset ..., 9.57's per-edge gate logits ..., and ... 37j's per-[compound] offset" | **corrected**: the list is incomplete | Missing: 37g's per-pair learned affinities (PR:3187-3188), and 9.122's "one categorical gate per contested pair" (OD:242), which learns a choice per pair of competing edges. Both were ruled before 9 December, like 37h. |
| 1.7 | Both passes: the registered precedents for a learned value shared by a group of edges (D: 37f (4), the gain, 9.154, 9.80 (a); I: 37f (4), the gain, `power_mean`, 37g, 37h, 37j) | **corrected**: the closest precedent is missing | In 37i the owner was asked "whether one gate per [compound] shared across the central isoforms should replace the per-isoform gates" and answered "Yes" (PR:3267-3268); "So the registered form is one binary gate per [compound]" (PR:3269). That is the owner replacing a per-edge learned value with one learned value shared by a group of edges, on 20 November 2026. It also carries a registered identifiability rule: the gates "stay subject to its identifiability screen after the held-out draw" (PR:3274-3275). |
| 1.8 | D 5.4: 9.154 "fits every sourced per-edge constant here (K and S0 for e, W, conductances, occupancies)" | **corrected** | 9.154's condition (1) gives "A half-width only where the source states a spread", and "A value whose source states no spread stays fixed" (OD:264). Its grouping is open: "what counts as one source (a publication, a method within a publication, a laboratory across publications, or a method across laboratories) is the owner's to rule" (OD:264). Derived here: with `[R 9]` at "a publication", a publication that supplies one value gets one learned offset for one edge. So 9.154 can itself be per-edge learning, depending on `[R 9]`. Also missing from design.md: the row was "Recorded 27 November 2026 without the owner having read the row" (OD:264). |
| 1.9 | D 5.3: 37j's offset is "one offset per compound, shared by that compound's edges, so a group value rather than a per-edge one" | **holds, with a condition** | 37j: "a per-[compound] offset" (PR:3307). For a compound with one carrier edge the offset is per edge. |
| 1.10 | Neither pass sets a size floor for a group | **gap** (derived here) | A group of one edge is a per-edge learned value; a group of two is nearly so. On the scratch build (illustration only, not v5), the smallest groups under (source kind, relation, target kind) hold 2 edges (`g_beta_gamma_conditionally_stimulates_effector`) and 4 (metabolite `inhibits` gene) (R16, reproducing G12). Crossing a key with cell class or with a 37h-style class can only shrink groups. A rule is needed: merge a group below a minimum size into its parent key, or fix its value. That is for the owner. |
| 1.11 | D T6: isozyme shares learned per group "unless ... a key that differs between them" | **holds** (and is sharper than stated) | Derived here: the `catalyzed_by` edges into one reaction share relation, sign, source kind and target kind. A held key that differs between them is in practice the gene itself, which is per edge. So per-group logits can never separate the isozymes of one reaction without learning per edge. Fixed equal shares, or per-node sourced expression shares, are the only options, as T6 says. |
| 1.12 | I (a) to (f): nothing proposed learns per edge | **holds** | (a) is the excluded reference. (f)'s "shrunk to group" is 37h's pattern, flagged in I 11 Q1. |

## 2. Is each grouping key held on the edge or node? (task point 2)

| # | Key (as claimed) | Verdict | Evidence |
| --- | --- | --- | --- |
| 2.1 | relation, sign, stoichiometric coefficient, node kind, reversible, subsystem (D 1.4) | **holds** for loading | ED:715, 717-718, 722, 723, 724-725 and 738 load them (quotations checked). Weight: "Absent column, or an absent value in it, means weight 1" (ED:688-689). |
| 2.2 | D T10: "node kind x compartment, held" | **holds**; D 1.4's table omits it | `node_compartment=nodes.compartment...` (ED:742). |
| 2.3 | D T9: rho grouped by `reversible` (ED:717-718), subsystem (ED:738), node kind | **corrected** | Every Reactome reaction is built with `reversible=False, subsystem="Reactome"` (RI:590). As built, then: (i) no Reactome reaction carries the reversible flag, so rho reaches Human-GEM reactions only; (ii) subsystem puts every Reactome reaction in one group. The keys are held but say nothing for Reactome reactions. Any change would come from the source's reversibility, which needs a build change (engineering) and a Fable question on which Reactome reactions are reversible. On the scratch build, which holds Human-GEM reactions only, 5,713 of 12,878 reactions are flagged reversible, across 146 subsystems (R16). |
| 2.4 | D T1, T2 and I I9: target kind | **holds** | The target's node kind (ED:715). On the scratch build it adds no group to relation type (11 and 11 groups, R16). The as-decided graph is not on disk, as design.md says. |
| 2.5 | D n2: cell class through the channel | **holds** | `"--channels-per-cell-class", type=int, default=1` (RMM:1988); without classes, `--propagation-channels` defaults to 4 (RMM:2031). |
| 2.6 | D 1.4: pore population, 37h's class, gene rule, Reactome entity class and a value's source are not held | **holds** | MDT:69: "which is not built and which nothing reads yet". The same-pore table "is held nowhere either" (REC:117). |

## 3. Is the gain the group's e, or a second value? (task point 3)

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 3.1 | D 1.2 / 3.1: at a FACTOR edge the single-substrate law equals 1 + f_e(x) with e = 1 - theta | **holds** | Derived here: (1 + x)/(1 + theta x) = 1 + f_{1 - theta}(x). Max error 2.2e-16 over [-1, 3], and 0.0902 and 0.1730 for the two other pairs with g e = 0.5 (R2). |
| 3.2 | D 0 and 1.2: the gain placed as e "keeps the floor at every value, since f_e(-1) = -1" | **corrected**: positive sign only | It holds for 1 + f_e(x) with x >= -1. For a negative-sign factor, 1 - f_e(x) falls below 0 once x > 1/(2e - 1), for e > 1/2. At e = 0.8 it is -0.50 at x = 3 and -1.67 at x = 10 (R2). The non-competitive law 1/(1 + a x) stays positive, and it equals 1 - f_e only at e = a = 1/2 (R2: 0.4000 both at x = 3 for e = 0.5; -0.5000 against 0.4 at e = 0.8). The rows T1 lists are positive-sign edges, so the table is not broken as written. But a FACTOR of stored sign -1 needs its own form, which is **needs a Fable pass** for the physiology and derived here for the floor. Related: the only unsigned relation is `binds` (LRE:140), whose gain is a tanh of either sign (LRE:1307). Read as e it would need a different transform. `binds` sits in a SUM group, so this does not arise in the table. |
| 3.3 | D 3.2: at a SITE the gain is fixed at 1 | **holds**, and more strongly than shown | design.md checked only the exponent placement (rank 2 of 3). As a multiplier on the site's deviation, the slopes g(1 - theta_A) and -g theta_j again give rank 2 of 3. The ligand's loss then reads 1 - g: +0.20 at g 0.8 and -0.20 at g 1.2, below the floor (R3). |
| 3.4 | D 3.3: at `VM_c` the gain is fixed at 1 | **holds**; the numbers depend on a placement design.md states | +15.14 and +42.17 mV hold with the gain inside both numerator and denominator (R3). As a plain multiplier on the message they are +19.68 and +29.52, with no pole. Either way the slope at rest is g W against a held W (MP:233), so the gain duplicates a held value. |
| 3.5 | D 3.1: "Inside ROUTES the slope is pi e ... the gain as e still covers e, and pi comes from T6" | **corrected** | Derived here: where pi is itself learned (per-group logits that separate groups, T6 and I7; T7's populations; T11's pi_s), the route's gain-as-e is a second learned value on the slope pi e. At rest, (Delta, e_A, e_B) give rank 2 of 3 on nodes that all have one composition (2A + 2B). Rank 3 returns only with a second composition (1A + 3B) or with single-group nodes (R13). Fisher check, head known, 100 mixed nodes, 5 perturbations per route: SE(Delta) at moderate sizes is 0.60 with e known and 2.82 with e learned (1.25 with 20 single-group nodes beside them); at small sizes, 3.15 against 81.8. Cyclase: (pi_s, e_Gs, e_bg) has rank 2 of 3 at rest (R3). T11's tie ("the Gs edge's gain must be tied to it") was derived with linear stimulating edges (G8). With T1's saturation on those edges the row has three values for two slopes. |
| 3.6 | D T5: e at SUM edges "Learned per relation type (37f (4))", beside T4's gain w "Learned per relation x channel" | **corrected**: it contradicts D 1.1 | Two learned values on one slope, g w e, are exactly what 1.1's rule forbids: "Two learned parameters on one slope are confounded". T5's redundancy column itself says they "separate only away from rest". identifiability.md (d) gives the cost: near rest, correlation -0.999 and SE(e) multiplied 26 to 51 times (see 6.9). So T5's learned option needs 1.1's exception stated, or e fixed at SUM edges until the data are shown to hold large perturbations. design.md's "fixed at 1 meanwhile" is the safe reading. |
| 3.7 | D 1.1 / G2: "a learned group gain and a learned or sourced w are one parameter" | **corrected** (wording) | The zero singular value holds only with both learned (R: trivial, slope g w). With w sourced and fixed, g is identified. The point is then that g silently rescales a sourced value, which belongs under 37g or 9.154, not under identifiability. |
| 3.8 | D 3.1 and I 6: with the gain as a multiplier, (g, e) are confounded at rest | **holds** | Rank 1 at rest (trivial). I6 B reproduced: mult, moderate, 0.1116 against 0.5262, corr -0.977; losses+small, 0.7395 against 0.7406, corr -0.056 (R22). |
| 3.9 | I 1.1, I 0 (d), I 6: "a learned headroom per relation type is a group-learned e with groups = relation types (derived here from OD:201)" | **corrected** | The ceiling of one edge map is e/(1 - e) = K/S0 (derived; OD:201 "f rises toward K / S0"). But 37f's headroom is the node's: "(3) a sourced upward headroom per node wherever one can be sourced" (PR:3134-3135), with (4) its fallback. Whether it becomes a constraint on the edges is open: aggregators report question 5, design.md Q6, and FD9's three conditions (aggregators report 3.8). So identifiability.md's equality holds only under that open edge reading. design.md states the condition ("If read on the edge"); identifiability.md does not. |

## 4. Do the share parameterisations sum to 1 and keep the floor? (task point 4)

| # | Parameterisation | Verdict | Evidence |
| --- | --- | --- | --- |
| 4.1 | ROUTES: pi_k = exp(l_grp(k)) / sum over the node's routes (D 1.3; I 7, with held weights omega) | **holds** | Sum 1.000000000000. Derived: 1 + y = sum pi_i (1 + m_i) >= 0 whenever every m_i >= -1. Within one group the gradient is exactly 0 (R3). |
| 4.2 | SITE: theta_e = a_e / (1 + sum a), a = exp(l_grp) (D 1.3, T2) | **holds** | The free share 1/(1 + sum a) > 0 (smallest over 20,000 random sites: 6.8e-7, R3; design.md had 1.5e-6 on its own draws). Derived: for x >= -1 the denominator 1 + sum theta x >= the free share > 0, so there is no pole. The site form against exact one-site occupancy agrees to 4.4e-16 (R3). The direct per-group theta of 0.4 at k = 3 gives -0.20, and the per-relation gains read as shares give +0.35, +0.10 and -0.15 (R3), as design.md says. |
| 4.3 | `VM_c`: shares of each ion's conductance, normalised per ion (D 1.3, T7) | **holds** per ion | Derived: blocking any set of one ion's pores leaves 1 + sum s x >= 1 - s_ion (0.3635 for K+, R3). Across ions the bound is 1 minus the sum of the blocked ions' s. It reaches 0 only when every pore is blocked and the pores hold the whole resting conductance, which is a real singularity (no conductance), not an artefact. What fails is T7's *learned* option (1.2 above), not the normalisation. |
| 4.4 | Pool: weights 1/lambda and (1 - lambda)/lambda (D T10) | **holds** | Their difference is 1 to 1e-12. Balance 1.8000 against untied 2.0000. sigmoid(-30) gives a weight of 1.07e13, so lambda = 0 must be a category (R3). |
| 4.5 | I 7: "Shares are slopes at rest, unlike e ... So no curvature is needed" | **corrected** | It holds while each route's e (and gain) is known. With a learned e on the routes, grouped with the shares, see 3.5 (R13). |

## 5. Do the identifiability claims depend on an unstated condition? (task point 5)

| # | Claim | Verdict | Unstated condition, and evidence |
| --- | --- | --- | --- |
| 5.1 | I 0 (b): "When every edge's e is learned in groups, the groups' common level is not identified at small or moderate sizes: one group's SE stays about 75 whatever k" | **corrected** | **Depth 1, and head slope 5.** In a chain whose modules read only the last node, with seeds at two depths (no module reads a seeded node), one group holding every edge, head learned and gain known, SE(e) is 3.47 (small), 0.69 (moderate) and 0.23 (large). The same design with seeds at one depth gives 5.1e4, 75.3 and 1.80 (R11). The pass's own I6 C gives 0.191 at moderate sizes, and its I9 (a graph with loops, every edge grouped by relation type, gains known) gives 0.45 to 0.78. At head slope 15, its own I3 gives 4.03, not 75. Section 4.2 does say "seeds entering at different depths (I6 C)" pin the scale. Sections 0 and 10 drop that. |
| 5.2 | I 0 and I 10, "Must be sourced or fixed": "the common level of the groups, unless sourced edges pin the scale" | **corrected** | Add "or seeds entering at different depths relative to the modules", as 5.1 shows. At moderate sizes the level is then weakly located (SE about 0.5 to 0.8 on (0, 1]), not unidentified. |
| 5.3 | The synthetic head (I 1.3): a readout slope and bias per module, the module value a sum over its nodes | **corrected**: an unstated head | As built, the head has "One learnable [0, 1] gate per (pathway module, graph node)" (NOH:44), and in evaluation the gate "is the mean of the training gate distribution" (NOH:56), which stays fractional. With these per-node gates learned (planted 0.5), depth 1, k = 20, the other edges' e known: SE(e_G) is 0.56 against 2.93 at moderate sizes, 0.142 against 0.435 at large, and 0.19 against 0.24 at losses+large (R15). A loss at the group's own edge pins its node's gate (fact 1), so losses+large suffers least. So in I3 and I8, "the other edges' e known (sourced)" pins the scale only where no per-node gate stands between. As decided, 9.158 removes the supports ("Under 9.158 (adopted 30 November 2026, not built) the supports go", SS:160). Its reduce is "an attention over the members" (OD:268), and "Each module's readout weight of D entries becomes a scale and a bias" (OD:268). That scale and bias matches the synthetic head. The attention reduce does not match a sum, except where one member is reached. identifiability.md names neither head. |
| 5.4 | I 0 (a), (b), (e): the SEs quoted (1.14, 0.25; 1.29, 0.28, 0.08; 0.71, 0.44; 0.40, 0.135) | **corrected** (conditions) | Each holds at noisy-OR head slope 5, which section 0 does not state; sections 3, 4 and 7 do. At slope 15 (I3): 0.435 (small, k 20) and 0.111 (moderate). Re-derived at slope 5: 1.315, 0.2805, 0.0767; at 15: 0.4409, 0.1098, 0.0807 (R10). |
| 5.5 | I 0 (c): "Sharing helps as 12.5 / sqrt(k n)" | **corrected** (conditions) | The constant holds for the logistic head at b1 = 3, b0 = -1, with the head learned and both inputs moved by U(-0.5, 0.5) (I 5 states this; section 0 does not). It falls as b1 rises: Q18 gives 0.502 against 0.251 at b1 3 and 10 (R12). |
| 5.6 | I 0 (f): "A sourced value within a factor 1.4 beats it everywhere tested" | **corrected** | True of the two spreads tested (sigma 0.5 and 1). With sigma 0.25 the group wins: RMS error 0.0145 against 0.0203 at x = +0.5, and 0.045 against 0.066 at x = +2 (R14). Derived condition: the group is better when the within-group spread is smaller than the source's error (sigma below about tau). |
| 5.7 | I 0 (f): "Per-edge learning is worse than the group" | **corrected** (n per edge) | True at n = 10 perturbations per edge. With the head known and sigma 0.5, per-edge learning reaches the group's error (0.0274 at x = +0.5) at about n = 1,000 moderate perturbations per edge (0.0267) or about 100 large ones (0.0205) (R14). It remains excluded by the owner. The ranking is a property of the data, not of the method. |
| 5.8 | I 0 (a), I 3, I 4, I 9: "inf" | **holds** substantively; **corrected** in wording | It is a threshold verdict: eigenvalues below 1e-10 of the largest, with a finite-difference Jacobian (identifiability_checks.py `se_of`). With complex-step derivatives and no threshold the SEs are finite but of order 1e4 to 1e5. Examples: k 100, small, 5.18e4 (eigenvalue ratio 3e-15); every edge learned, small, a median of 8.1e4 (R20). The exactly zero cases (no training perturbation moves the edge; the target reaches no module; losses only at the seed's own edge, by fact 1) are genuinely infinite. |
| 5.9 | I 6: "learning g multiplies SE(e) by 14 to 50" | **corrected**: 26 to 51 | From I 6's own small-size row: 13.7/0.525 = 26.1, 26.6/0.519 = 51.3, 13.6/0.524 = 26.0, 23.4/0.843 = 27.8. |
| 5.10 | I 6: "Complete losses separate them in the multiplier form, and only there" | **corrected** | Inside the map, a loss reads f(-g, e) = -g e / (1 - (1 - e) g). Its gradient in (g, e), (-0.889, -0.444) at (0.5, 0.5), is not parallel to the slope's (0.5, 0.5) (derived here). So a loss together with any slope reading separates g and e in principle. At these test values it does so weakly (I6 B: 1.46 with losses+small) and well with losses+large (0.0621, against the multiplier's 0.0525). "Only there" holds for the exponent placement, where a loss gives 0^g. |
| 5.11 | D 4: math 2.6 (d)'s SE of lambda, "0.529 to 0.591 ... at moderate perturbations", and the parallel pass's 75.6 and [0.167, 1.0] | **corrected** | The first depends on a head slope math.md never stated, which the aggregators report already records as dropped (its section 8: "depends on an unstated head slope"). The other two are depth-1 results (5.1). |
| 5.12 | D 1.1 / G1 (e): corr(g, e) -0.9998, -0.994, -0.984 | **holds as stated in 1.1** | They hold for a continuous readout with noise 0.05, 500 perturbations and those ranges (re-derived: -0.99981, -0.99433, -0.98516; SE(g) 3.965, 0.1461, 0.0367; R2). design.md's section 0 drops the "continuous readout". The project's labels are binary, and the binary analogue is I6 B's exponent column (corr -1.000, -0.994, -0.986). |

## 6. Numbers re-derived independently

All come from `refute_checks.py`: my own code and draws, complex-step derivatives, and no threshold. Random-draw
numbers agree to Monte Carlo noise. Where an exact identity is checked, the difference is at machine precision.

| Claim | Theirs | Re-derived (check) | Verdict |
| --- | --- | --- | --- |
| G1 placements at g 1.5, e 0.5, x -1 | -0.5, -2.0, 0, 0; pole at x = 2 | same (R2) | holds |
| G1 (d) law against (1 + f)^g | 2.2e-16, 0.090, 0.173 | 2.220e-16, 0.0902, 0.1730 (R2) | holds |
| G1 (c) spread of four pairs with g e 0.5 | 1e-5 at 0.01; 0.21 at -0.9; 0.49 at +3 | 1.9e-5; **0.22**; 0.485 | corrected (0.22) |
| G1 (e) corr and SE(g), continuous readout | -0.9998/-0.994/-0.984; 3.95/0.145/0.036 | -0.99981/-0.99433/-0.98516; 3.965/0.1461/0.0367 (R2) | holds |
| G3 / G3b | -0.20; +0.35/+0.10/-0.15; rank 2 of 3; site form 6.7e-16 | same; 4.4e-16 (R3) | holds |
| G4 | 1/3 each, zero gradient; -0.600 against -0.333; 0.539/0.461 against 0.889/0.111 | same; BEW:15's w = x/(max + 1) gives 40/41 and 5/6 (R3) | holds |
| G5 | difference 1; 1.8000 against 2.0000; 1.069e13 | same (R3) | holds |
| G6 / G6b | 0.6365, 0.3635, -0.273; law 3.5e-14 mV; +15.14/+24.60/+42.17 | same; own conductances 3.9e-14 mV (R3) | holds (placement, 3.4) |
| G7 | W_S 1.4667, W_P -0.7667; rho 0.35 set (0.0718, 0.2282); -0.815 against -0.761 | same (R3) | holds |
| G9 / G10 / G11 | 0.444 against 0.400; -0.170, 0.050; 0.9286, 0.9800 | same (R3) | holds |
| G12 (scratch build) | 11 / 11 / 13 groups; 0.567, 175; 78,956, 0.085 | same (R16); smallest groups 2 and 4 edges | holds (illustration) |
| I1 | f(-1) = -1; 4e-11; 0.707, 1.414; 141 to 7.1 | 1.7e-16 (complex step); 0.7089, 1.4124; 141.2 to 7.107 (R1) | holds |
| I3, slope 5, k 20 | 1.29 / 0.281 / 0.0796 | 1.315 / 0.2805 / 0.0767 (R10) | holds |
| I3, slope 5, k 100 | inf / 75.6 / 1.81 | 5.18e4 / 75.83 / 1.812 (R10) | holds (5.8 for "inf") |
| I3, slope 15 | 0.435, 0.111, 4.03, 0.472 | 0.4409, 0.1098, 4.083, 0.4738 (R10) | holds |
| I3 scaling SE x sqrt(k n), moderate | 3.65 to 3.95 | 3.74 to 3.97 (R10) | holds |
| I5 Q18 | 1.229/0.504/0.252 known; 1.302/0.561/0.339 learned | 1.223/0.502/0.251; 1.317/0.562/0.338 (R12) | holds |
| I5 one input | exactly 0 | 1.8e-16 (R12) | holds |
| I5 `power_mean` at p 1, 1.01, 1.02, 1.05, 1.1 | 0.1233, 0.1839, 0.2446, 0.3469, 0.37 | 0.123333, 0.183861, 0.244633, 0.346939, 0.369184 (R21) | holds |
| I6 A, deficiency = components | 4 layouts | 200 of 200 random layouts (R9) | holds |
| I6 B (mult, exp) | 0.111 to 0.523; 0.746 to 0.747 (-0.056); 0.044 to 0.053; exp 0.733 to 37.6 | 0.1116 to 0.5262; 0.7395 to 0.7406 (-0.056); 0.0443 to 0.0525; exp 0.7382 to 37.96 (R22) | holds |
| I7 | slopes at rest; SE 0.322 (head known, k 100, moderate, linear routes) | 0.597 with routes of e 0.5, consistent with a slope half as large (R13) | holds; see 3.5 |
| I8 | sourced 1.4 beats group; per-edge worst | reproduced at sigma 0.5 and 1; reversed at sigma 0.25 and at n of about 100 to 1,000 per edge (R14) | corrected (5.6, 5.7) |
| I9 | 0.45 to 0.78 and 2.2 to 3.8 (moderate) | not re-run on their graph. A two-depth chain gives the same form (R11) | form holds |
| I4 (replicate fits) | quantiles and profiles | **not re-derived** (fits on simulated labels) | not checked |
| I 0: "SE 0.5 to 6 at k = 100" with large sizes; "5 to 130" small or moderate | from I5 | consistent with I5's printed values (0.514 to 5.79; 4.79 to 128) | holds |

## 7. Registration (task point 6)

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 7.1 | D 5.1: 37f (4) generalised in its quantity and its group, each an amendment; both halves kept | **holds** | PR:3135 and PR:3137 quotations checked. design.md's reading of the headroom on the edge is conditional ("If read on the edge"). |
| 7.2 | I 1.1: 37f (4)'s headroom *is* a group e by relation type | **corrected** | See 3.9. 37f (3) is "per node" (PR:3134-3135). |
| 7.3 | D 1.5 and Q3, I Q5: whether a definitional bound counts under 37g | **holds** as a question | PR:3167-3168 and 3170-3171 checked. 37g lists evidential bounds only: "the published range ..., a depletion null ..., and a measured occupancy" (PR:3172-3173). identifiability.md's citation "PR:3167" should read 3167-3168. |
| 7.4 | Both: 37g read only as "clamped ... or fixed" | **corrected** | 37g also *learns* sourced values per pair inside their clamps (PR:3187-3188, 3194-3195). That is the per-edge learned quantity both passes' Q1 lists miss (1.6). |
| 7.5 | D 5.3, I 1.1: 37h learns "a per-pair offset shrunk toward the class value" per `targets` edge | **holds** | PR:3218-3219; class at PR:3220-3221; one `targets` edge per seeded node (DEN:7). |
| 7.6 | D T2: 37h's fallback applies to compounds at sites | **refuted** | PR:3226-3227 (1.3). Also unread by design.md, and bearing on T2's endogenous-ligand group affinity as a related decision taken on its own: "no uniform fallback. it's too non-physiological" (PR:3215-3216). A group value per relation x target kind is close to the uniform fallback the owner rejected for compounds. Whether that ruling reaches endogenous ligands is the owner's, not this pass's. |
| 7.7 | D 5.3 and 5.2: 37j learns a per-[compound] offset; 9.57's gates are built and unregistered; 9.97 option C (8 November) precedes 37g (18 November) | **holds** | PR:3306-3307; OD:200 and OD:177 ("built;"); OD:217 "Ruled later on 8 November 2026"; PR:3168 "The owner, 18 November 2026". |
| 7.8 | D 5.3: OD:256, "withdrawing the rule against per-node parameters" | **holds** with a citation note | OD:256's own words are "The rule against per-node parameters does not bar a per-protein parameter". The withdrawal is stated at SS:160: "The design rule that once ruled out every per-node parameter was withdrawn on 7 December 2026 (9.135)". |
| 7.9 | D 5.5: 9.80 (a) as the ruled form of a tie between group values | **holds** | OD:200. The same row offered "(c) per-edge strengths" (OD:200), and the owner ruled (a). That is consistent with "no learned per edge" but is not a ruling on it. |
| 7.10 | I 1.1: `power_mean`'s "learned exponent per node type" as a registered precedent | **corrected** | "The mixture is not in the registered model" (NI:78), as design.md's T16 says. The parameter is per node type *and channel*: `torch.zeros(num_node_types, propagation_channels)` (LRE:614). |
| 7.11 | D 5.4: 9.154 | **corrected** | See 1.8. |
| 7.12 | Neither pass: 37i and 9.122 | **gap** | 37i is the registered grouping precedent (1.7), with the identifiability screen after the held-out draw (PR:3274-3275). 9.122 learns a categorical gate per contested pair (OD:242). Its row records the owner's plan to harvest "localized perturbations of any two properties with a path between on this graph so that things are better constrained, which will improve the identifiability of the gates" (OD:242). That plan is the kind of data identifiability.md (c) and design.md section 4 say a blend or a min-against-product choice needs. Neither pass cites it. |

## 8. The owner's words (task point 7), and what this adds for the owner

### 8.1 Readings

| # | Reading | Verdict | Why |
| --- | --- | --- | --- |
| 8.1.1 | D header, I 1.1: "a sourced per-edge constant is allowed; a learned parameter is not set edge by edge" | **holds** | Asked to choose between no learned parameter per edge and no per-edge quantity of any kind, the owner answered "I meant no learned per edge". The first half follows by elimination. |
| 8.1.2 | D header: a learned parameter "may be shared by a group of edges" | **holds** | "The edges could be grouped or something with learned params". |
| 8.1.3 | I 1.1: "a learned parameter shared by a group of edges is allowed" | **corrected** (slightly beyond the words) | "Could be ... or something" is a suggestion, not a ruling that admits any grouping. Each grouping is "decided one by one" (CLAUDE.md, Modelling), and 37g still governs whether a group value with no evidence bound may be learned. design.md keeps both (Q3, Q7). |
| 8.1.4 | D 5.3: the 9 December words were said "Of the non-sum aggregators", so whether they reach 37h or 9.57 is open | **holds** | That scope is the task text's. Neither pass answers the question, and both flag it. |
| 8.1.5 | D 1.1's rule, D 0's "Every quantity ... can meet", D 4's recommendation (c) | **holds** as proposals | Each is marked derived or proposed and is not attributed to the owner. On their content, see 1.1, 1.5 and 3.6. |

### 8.2 Questions the two passes do not put, which this refutation adds

- **Q-A.** 37g learns sourced affinities per pair "inside their clamps" (PR:3187-3188). Does "no learned per edge" reach
  that practice? If not, may a per-edge sourced range for K and S0 likewise be learned inside its bounds, which is
  T1's "evidence bound"? If it does, such values are fixed at a point.
- **Q-B.** What is the smallest group a learned value may have? A group of one edge is a per-edge learned value. This
  bears at once on T7's pore populations (at least 48 of 52 are single pores, REC:116-117) and on 9.154 under `[R 9]`.
- **Q-C.** 9.122's categorical gate per contested pair (OD:242): is it "per edge" in the owner's sense? It learns one
  choice among competing edges.
- **Q-D.** At ROUTES with learned shares (T6 between groups, T7, T11), may the routes' e also be learned? At rest the
  two are one value (3.5). If not, which is fixed?
- **Q-E.** Does 37h's "no uniform fallback. it's too non-physiological" (PR:3215-3216) also bear on a group affinity
  for endogenous ligands (T2)? It is a related decision, decided on its own.

These sit beside design.md's Q1 to Q13 and identifiability.md's Q1 to Q6, all of which hold as questions. Two of them
need a wording fix: identifiability.md's Q5 citation should read PR:3167-3168, and its Q2 premise is the open edge
reading of 37f (4) (3.9).

## 9. What this pass did not establish

- **Nothing about the v5 or as-decided graph.** Every SE here, as in the two passes, is on a synthetic design. The
  scratch build of 4 December 2026 (gene, metabolite and reaction nodes only) is an illustration, not evidence about
  v5.
- **I4's replicate fits and profiles, and I9 on the pass's own random graph, were not re-run.** R11 checks the depth
  effect on a separate design.
- **The 9.158 attention head was not modelled.** 5.3 shows only that the as-built per-node gates change the depth-1
  results, and that the as-decided reduce is not the synthetic sum.
- **Whether a negative-sign FACTOR occurs in the table once each row is settled, and with which law, needs a Fable
  pass.** 3.2 establishes only the floor arithmetic.
- **Which Reactome reactions are reversible, and whether that can be read from the source, needs a Fable pass.** The
  build change itself is engineering.
- **Whether the pore populations of the 17 November table are still 52**: that table "is held nowhere" (REC:117), so
  the count of singletons rests on the record's quotation of it.

