# pH-optimum planted controls 2 and 3 (decision 9.135): results

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> What is true of it, read from its own logs and the workflow journal (`ph-controls-1207`, `wf_3b89a48a-18f`, started 7
> December 2026 at 15:17 UTC): the build of controls 2 and 3 and its adversarial code review were engineering on Opus 5.5
> (`claude-opus-5-5`), as the page says. The page sets no number against the criteria. Both finished (build log step 12;
> review log step 11).
>
> The review is the build's independent check. Its findings and their reruns are the section "Review of 7 December 2026".
> Its log is filed as `ph_optimum_controls_results_2026-12-07.review.progress.md`, and its scripts and logs are in
> `ph_optimum_controls_results_2026-12-07/review_checks/`.
>
> The workflow's Fable reading did not run (Fable limit). The reading was done on 8 December 2026 and is filed as
> `docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md`, with its check and recheck. Its section 1 recomputes
> this page's tables from `control2.json` and `control3.json` and says what reproduced. The Fable report the controls were
> designed from, `E_identifiability_control.md` in the session's scratch directory, is recorded on `main` as
> `docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.md`, written from it with its check's corrections.
>
> The code is on the branch `ph-controls-1207`, on origin as `backup/2026-12-08/ph-controls-1207` (head `4b3b3806`). Every
> commit the page names is on it: `eb838355`, `5adfec55`, `185088ff`, `d3189131`, `d54b86c6`, `81543e45`, `9835b068`,
> `7f10717c`, `3fc599ea`, `28e9d131` and `0f4d6be9`.
> The worktree `/home/user/perturbation-symptom-modules/.claude/worktrees/wf_3b89a48a-18f-1` was the session's checkout
> of it.
>
> The folder `/tmp/claude-0/.../scratchpad/ph_controls_1207/` and the bare file names the page gives in it name the
> session's working copy. Each is filed under the same name in `docs/records/2026-12/ph_optimum_controls_results_2026-12-07/`,
> with these exceptions. The build log `build.progress.md` is `ph_optimum_controls_results_2026-12-07.progress.md`, and
> the review log `review.progress.md` is `ph_optimum_controls_results_2026-12-07.review.progress.md`. JSON outputs over 1 MB
> are filed gzip-compressed (`gzip -9 -n`) as `<name>.json.gz`: `gunzip -k` gives back the exact bytes, whose SHA-256 the
> folder's `SHA256SUMS` lists. `control2.json` (13,469,990 bytes) and `control3.json` (16,798,032 bytes) are filed although
> each is over 10 MB uncompressed, because the reading of 8 December cannot be reproduced without them: its scripts take
> them as arguments.
>
> Not filed: the per-part folders `control2.parts/`, `control3.parts/` and `control2_d54b86c6.parts/`, every record of
> which is in the filed JSON beside it (216 of 216, 324 of 324 and 216 of 216). Nor the parts of runs set aside or
> stopped, which the page reads nothing from and the branch's commits can run again: `control3_b_before_normalisation.parts/`
> (72 of its 116 fits are in the filed `control3_b_expected.json`) and `control2_stopped_9835b068.parts/`. Nor
> `control2_summary_head.md`, byte-identical to the filed `control2_summary.md`, or the binary profiler dump `prof.out`.

Engineering pass, 7 December 2026, with an adversarial review the same day whose fixes were run again (the section
"Review of 7 December 2026", below the criteria). Criteria committed before the first run in `eb838355`. Branch
`ph-controls-1207` (local, not pushed), worktree `/home/user/perturbation-symptom-modules/.claude/worktrees/wf_3b89a48a-18f-1`. Script
`experiments/ph_optimum_planted_controls.py`, tests `tests/test_ph_optimum_planted_controls.py`. Small planted worlds only:
no real symptom label is read and no real graph is loaded. The numbers below are measured on planted worlds built by the
script, not on any release of the project's graph. Nothing here interprets a result for a decision.

Naming. The brief's Control 2 (output Jacobian and mirror check) is the Fable report's C1, and the brief's Control 3
(planted recovery with a null world) is the report's C2 (`E_identifiability_control.md`, section 6).

## Criteria stated before the run

Proposed by the session's brief of 7 December 2026, **not ruled by the owner**. Copied word for word, and committed in
the script's docstring before the first run:

- Control 2: if the (centre, width) pair has rank one, or the mirror changes no output, for most proteins of a world, the pair is
  not identifiable there and the centre would be frozen (at rest, or the weight normalised at rest) for those proteins.
- Control 3: if side-of-rest accuracy in world A is near one half, or the drift of learned centres from rest in world B is as large
  as the recovered offsets in world A, the learned centre is not recovering an optimum.

This pass (engineering, on Opus 5.5) does not set the measured numbers against these criteria: interpreting a
measurement for a decision is research under the repository's rules, and is left to a Fable pass or the owner. The
tables carry the columns the criteria name ("rank <= 1 or mirror-blind"; side-of-rest accuracy; world B drift beside
world A's offsets), and the facts listed under each control say where a column's level is set by construction. Since
the review the same columns are also read at other rank tolerances and beside the second solution, and those readings
are not the criteria either.

## Review of 7 December 2026: what changed and why

An adversarial code review (engineering, Opus 5.5; progress log `review.progress.md`, checks in `review_checks/`) went
through the build at `5adfec55`. The fixes are in three commits on `ph-controls-1207`: `185088ff` (findings 1-8),
`d3189131` (finding 9) and `4b3b3806` (finding 10). `7f10717c` adds one reporting column, the training loss at the start
of each fit. All four are local and not pushed. Control 2 was run again from `185088ff`. Of control 3's 324 fits,
115 world A and B clean fits are from `185088ff` and the other 209, every world B fit among them, from `4b3b3806`. World
A and B clean compute the same at both commits, and three of the kept fits rerun at `4b3b3806` came out identical (see
"Code and runs" and the facts under control 3). Every table and fact below this section comes from those runs. The page as it stood before the review is
kept as `results_before_review_5adfec55.md`, with its raw output as `control2_d54b86c6.json` (and `.parts`) and
`control3_81543e45.json`; none of it is cited below except where a sentence says "before the review".

Checked and found sound, by running the code as well as reading it:

- **The criteria came first.** They were committed in `eb838355` (15:25 UTC), word for word as the brief gives them, before
  `81543e45` (16:07) and before the first run (control 3, 16:11:43). The text at the branch head is the same.
- **The Jacobian is in the right variables and at the right point.** It is in c and s, at the seed. Against central
  differences on world 0 at c = r_p + 1, the largest relative difference was 1.4e-6 for the implicit Jacobian of
  inside/normalised/live/edge, and 4e-8 for the other arms checked (`check_jacobian_fd.py`). The test of the implicit
  Jacobian now also covers its derivative in the per-compartment sensitivity.
- **The normalised form is exactly 1 at rest.** `exp(-(d^2 + 2 d (rest - c))/s^2)` equals w(d)/w(0) exactly, so it is 1 at
  d = 0.
- **The live arms are live.** Their sensitivity is nonzero in every compartment.
- **The inside arms propagate inside the solve.** Moving one protein's centre changed 90 reactions, 40 metabolites and 5
  proton nodes of world 0. Post-loop, the same move changed only its one reaction node.
- **The mirror is about the right rest.** It is taken about each compartment's own rest.
- **The random draws are separate and all vary with the world seed.** The start sides, the planted sides, the labels, the
  split and the head each come from their own generator.
- **The group counts are reported.** They are 25 / 12 / 10, as the brief asks; it named no sizes.
- **The labels do not leak the truth into the fit.** The fit gets neither the planted centres, widths or sides, nor world
  B's multipliers or per-slot centres. It does get the planted head, gains and sensitivity; that is a best case (minor
  items below).
- **World B's null cannot be fitted through a switch left on.**
  - Every world B fit has the head gate fixed.
  - With edge gates on, the gates enter as shares of the target's gated in-degree (`entry_values`). So they can take up
    how the multipliers differ among the edges into one target, but not the level the multipliers share.
  - The relation gains can take up only part of that level (minor item below).

Findings that changed the numbers or how they read (1-8 fixed in `185088ff`, 9 in `d3189131`, 10 in `4b3b3806`):

1. **Control 2: one rank tolerance decided the answer.**
   - **What was wrong.** The rank was counted at a single tolerance (1e-7 on unit-norm columns). In the run before the
     review, inside/raw/inert/edge with the untrained head at c = r_p +/- 1, most of the pairs counted rank two were close
     to rank one: 89% (two resting values) and 77-80% (three or more) had sigma2/sigma1 below 1e-3. In 40 (head, seed, arm,
     group) cells, 30-100% were below 1e-2. So the criterion's column read 0.00 there at 1e-7, but at 1e-3 it would read
     most of the group.
   - **The fix.**
     - Each protein carries the pair's two singular values and the part of the pair outside the gate span.
     - The rank, the criterion's share and the gate span are read at 1e-7, 1e-4 and 1e-2 (the second table under each
       heading).
     - Each protein also carries the Cramer-Rao standard error of its centre, in pH units. It assumes one Bernoulli label
       per (perturbation, symptom), drawn from the model's own probabilities, and it is read four ways: width held; width
       free; also the gates of the protein's nodes free (M1); and also its compartments' log-sensitivities free (M2).
     - The standard error needs no tolerance. Rothenberg 1971, cited in the Fable report's section 5, defines local
       identifiability as a nonsingular information matrix; for a Bernoulli likelihood that matrix is built from
       predicted probabilities, not from labels.
2. **Control 2: at c = r_p, the mirror was counted as mirror-blind.**
   - **What was wrong.** At the seed c = r_p, a one-compartment protein's mirror is its own centre. Its mirror reading was
     therefore zero by construction, and the criterion's column read 1.00 for the group in every arm.
   - **The fix.** A mirror about the centre's own rest is no longer tested. Those proteins are counted under "proteins with
     no mirror at this seed", and they enter the criterion's share by their rank alone.
3. **Control 2: a protein at two resting values has two solutions, and the mirror cannot see the second.**
   - **What was wrong.** Section 2 of the Fable report says so, and the brief says the controls must respect it. At c =
     r_p +/- 1, 7 or 8 of the 12 two-compartment proteins per world have a second solution inside the width bounds. On
     world 0 it left every output of inside/raw/inert/edge exactly unchanged (`check_alias.py`). Yet the table read that
     group as "mirror-blind 0.00, rank 2".
   - **The fix.**
     - The second solution's largest output change is now read beside the mirror.
     - A new column reads "rank <= 1, mirror- or second-solution-blind".
     - The stated criterion's own column ("rank <= 1 or mirror-blind") is kept as it was defined.
4. **Control 3: the three held-out losses compared different perturbations.**
   - **What was wrong.** The fitted loss and the centres-at-rest loss each left out any held-out perturbation that did not
     settle under that model; the planted loss did not. In the run before the review, 33 finite fits left out 1 to 34 of
     60 held-out perturbations under the fitted parameters. So the fitted, planted and M4 columns, and the M4 table,
     compared different sets.
   - **The fix.** All three losses are now over every held-out perturbation; an unsettled one enters at its last iterate,
     and the count is in the table. The losses over only the perturbations that settled under all three are kept in the
     JSON (`held_out_losses_over_settled_under_all`).
5. **Control 3: the training loss was over a set the parameters chose.**
   - **What was wrong.** Each step left out the training perturbations that did not settle within 400 iterations, so the
     current parameters decided what was in the loss. Up to 50 of 180 were left out at some step. In 14 of 15 Bernoulli
     fits of inside/normalised/live/node, every one was left out at some step; the loss became NaN, and so did the
     parameters.
   - **The fix.**
     - Every labelled training perturbation now stays in the loss at its last iterate, as the package's encoder loop
       returns its last state.
     - A step whose loss is not finite is rejected, undone and retaken at half the rate. The rate doubles back after each
       accepted step.
     - The table gives the unsettled counts at the start and at the end, and the number of rejected steps.
   - **A first version was dropped.** It also rejected any step that left a perturbation unsettled. On world 0 it rejected
     142 of 300 steps and froze the fit on perturbations that settled in just over 400 iterations. That is an iteration
     budget running out, not a failure (`review_checks/time2_*.log`).
6. **Control 3: world B's pH signal and drive were far weaker than world A's.**
   - **What was wrong.** World B took world A's live sensitivity and the readout scale of world A's head. Both had been set
     on the field without the multipliers, and the multipliers (U(0.3, 1.0) on every edge) shrink the field. On world seeds
     0-2, B's largest proton fraction fell from 0.9 to 0.08-0.37, and the perturbations that move some compartment by 0.1
     pH or more fell from 59-93 to 8-26 (`check_world_b_shift.py`). So B's drift was read on labels with a pH signal
     several times weaker than A's and B clean's.
   - **The fix.** Each planted world now takes its sensitivity and its head's readout scale from its own field; gates,
     links and leaks are unchanged.
   - **After the fix**, at `4b3b3806` (`check_world_b_shift_after.py`), the largest proton fraction is 0.9 in every
     compartment of A, B and B clean. The perturbations that move some compartment by 0.1 pH or more number 59 / 93 / 74
     in A and B clean, and 69 / 72 / 103 in B (world seeds 0 / 1 / 2).
   - **Finding 10 came out of this fix.** With B's own sensitivity, the level its multipliers removed showed up at the
     start of the fit.
7. **Control 3: the rows with the head gate free measured overfitting.**
   - **What was wrong.** With all 6 x 244 gates free and no penalty, the Bernoulli fit on world 0, post_loop/raw/inert,
     took the training loss from 0.634 to 0.561, while the held-out loss rose to 0.725 against the planted model's 0.624.
     27% of the off-support gate logits rose from -6 to above -3 (`check_gate_free.py`). Freeing only the 768 gates of the
     weighted nodes still overfit (`check_gate_restricted.py`).
   - **The fix.** The Bernoulli fits with the head gate free are kept, as the brief's switch. World A is now also fitted
     with the gate free on the planted probabilities ("expected labels, head gate free"). That reads M1 (can the gates take
     the static discount?) without the overfitting.
8. **Control 3: the drift per (protein, compartment) has a floor.**
   - **What was wrong.** For a protein in several compartments, no shared centre sits at every rest, so |c - r_k| per slot
     cannot reach 0. An unmoved start reads 0.717 / 0.719 for groups two and three, in world B as in world A.
   - **The fix.** Beside it, |c - r_p| per protein is now read in both worlds; it has no floor.
9. **Control 3: in world B, the edge gates fit the labels' noise.**
   - **What was wrong.** The 9.57-style gates (one per stated edge, 460-488 per world) are free and unpenalised, so they
     behave as the head gates do (finding 7). In the run before the review, 33 (world seed, arm) pairs had both of world
     B's fits end finite. Turning the gates on lowered the training loss in 31 of them (median by 0.024) and raised the
     held-out loss in 30 (median by 0.012). With the gates on, the held-out loss was above the planted model's in 32.
     On the normalised inert arms, whose centres cannot move, the gates alone took world seed 0's training loss from
     0.661 to 0.634, and its held-out loss from 0.640 to 0.647 (planted model 0.637). So B's drift with the gates on was
     read under a fit to noise.
   - **The fix** (`d3189131`).
     - World B is also fitted on its planted probabilities, with edge gates off and on; its drift has a second table.
     - A table of each world B fit's training and held-out losses stands beside the drift.
     - The same commit makes world B's drift table select by labels.
     - It also removes the pipe characters that `185088ff` had written into that table's header, which broke the markdown
       table.
10. **Control 3: world B's multipliers lowered each relation's level, not only the gains edge by edge.**
    - **What was wrong.** The brief asks world B for "edge-by-edge gain differences inside a relation". The multipliers
      were drawn from U(0.3, 1.0) and used as drawn, so they also lowered every relation's level, by about 0.65.
      Compounded along paths, B's largest proton deviations were 0.09 to 0.41 of A's (`check_b_level.py`).
    - **Why it mattered.** Once B took its own sensitivity and head scale (finding 6), the fit was handed them, as world
      A's fit is handed A's. But the fit does not have the multipliers, so on its start field the largest proton fraction
      was 5.5 to 10.2, and 29 to 56 of 240 perturbations did not settle within 400 iterations
      (inside/normalised/live/node). In B's fits on planted probabilities from `d3189131`, every iterated live arm
      started with 21 to 43 of 180 training perturbations unsettled, and its relation gains ended at 0.95 to 1.05 of the
      planted ones. So B's drift in those arms was read from an over-driven start.
    - **The fix** (`4b3b3806`).
      - Each draw is divided by the mean of its relation's draws. The gains still differ edge by edge inside a relation
        (0.44 to 1.68), but each relation keeps its level.
      - The fit's start then reaches a largest fraction of 0.94 to 2.34, with 0 to 16 of 240 unsettled.
      - The planted world B settles in every perturbation, and the propagation stays contractive: spectral radius 0.42
        to 0.47, against world A's 0.41 to 0.43 (`check_b_radius.py`).
    - **Every world B fit was run again**; the B fits made before this fix are set aside
      (`control3_b_before_normalisation.parts/`).

Minor, not fixed (they do not change a number, but they bear on how the numbers read):

- **World A's recovery is a best case.** The fit is given the planted head (readout, bias, links, and the gates when they
  are fixed), the planted relation gains as its start, and the planted sensitivity, which the package learns. So M2 is not
  exercised in control 3; control 2's fourth standard error now measures it.
- **The edge arm's "perturbations moved" count is set by the planted world's design.** A weighted protein's own field
  moves under a median of 9-11 of the 240 perturbations (range 3-49). That is because only 7-10 of the 47 weighted
  proteins receive a signalling edge (10 per world), and only 17-21 of their genes a transcription factor (6 per world)
  (`check_protein_reach.py`). The count does not measure how many perturbations reach a protein in the project's graph.
- **World B's multipliers still change each compartment's level.** Even with each relation's level kept (finding 10),
  edge-by-edge differences compound along paths. B's largest proton deviation per compartment is 0.38 to 2.62 of world
  A's, and the fit's start field, which has no multipliers, reaches a largest proton fraction of up to 2.34 under B's
  sensitivity. That is a property of the null as planted, and the relation gains can take up part of it.
- **No spread is given, except in the M4 table.** Each cell is a mean over three world seeds, with one label draw and one
  start per seed.
- **A fit reports its last step, not its best, and some end above their start.** 20 of the 324 fits end with a training
  loss above their first step's, all in the normalised live inside arms with the head gate fixed (largest rise 0.054).
  Before `7f10717c` the table showed only the end, so this could not be seen; the start now stands beside it. In those
  fits the most training perturbations unsettled at some step has a median of 11, against 5 in the other 34 fits of the
  same arms. Whether an unsettled perturbation's last iterate causes the jumps was not checked. Which step a fit should
  report is a design choice and is left as it is.

## Code and runs

- **Code: control 2.** Control 2 was run from commit `185088ff` on `ph-controls-1207`, the review's first fixes.
- **Code: control 3.**
  - Control 3 was first run from `185088ff`, started at 20:11:48 UTC. The 72 world B fits on planted probabilities that
    `d3189131` adds (finding 9) were run beside it from `d3189131`, by `review_checks/run_b_expected.py`, from 20:30:16
    to 22:01 UTC.
  - Reading those fits found finding 10. So the run of `185088ff` was stopped at 22:09 UTC, after 231 fits.
  - Its 92 world A and 23 B clean fits are kept: their computation is the same at every later commit.
  - Its 44 world B fits and the 72 of `d3189131` were set aside, unread (`control3_b_before_normalisation.parts/`).
  - Control 3 was then run again from `4b3b3806`, from 22:12:26 UTC. That run read the 115 kept fits from
    `control3.parts/` and made the other 209, every world B fit among them.
  - Each fit in `control3.json` carries the commit that ran it (`code_version`).
- **Code: the tables.** The tables were written at `4b3b3806`. `7f10717c` (reporting only) adds the training loss at the
  start to control 3's world A table, and `d3189131` adds the world B tables.
- **The criteria came first.** The criteria commit `eb838355` precedes every commit that ran anything.
- **History: the runs before the review, 7 December 2026.**
  - Control 3 ran from `81543e45`, and control 2 from `d54b86c6`.
  - Two earlier control 2 runs were stopped, and nothing from them is reported. One ran from `81543e45` and was stopped
    after 52 of 216 configurations (`control2_stopped_81543e45.log`). The other ran from `9835b068` and was stopped after
    3 of 6 parts (`control2_stopped_9835b068.parts/`).
  - Between those runs and the review:
    - `9835b068` added the implicit-function-theorem Jacobian and per-part saving;
    - `28e9d131` changed the summary only;
    - `d54b86c6` added the second gate-span reading;
    - `0f4d6be9` made control 3 save each fit as it finishes;
    - `3fc599ea` counted non-finite fits in the summary;
    - `5adfec55` changed the module docstring only.
  - Their output is kept beside this page (see the review section) and is not cited.
- **Machine.** Every run was made on 7 December 2026 with single-threaded processes (`--threads 1`). The runs of
  `185088ff` had three processes per control, with both controls running at once. The run of `4b3b3806` had four
  processes (`--jobs 4`), most of it after control 2 had ended.
  - The container is a shared four-core machine. Its load stood near 10 to 18 while both controls ran, from these runs
    and other sessions' work (`review.progress.md`, steps 3, 4 and 7).
  - So the wall times below are upper bounds on what the arms cost on an idle machine.
- `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control2 --world-seeds 0 1 2 --jobs 3 --output control2.json`
  (heads untrained and planted; seeds c = r_p, r_p + 1, r_p - 1; s = 1.5)
- `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control3 --world-seeds 0 1 2 --jobs 4 --output control3.json`
  (at `4b3b3806`; the run of `185088ff` was the same with `--jobs 3`)
  (300 steps, Adam 0.05 on centres and width logits, 0.02 on gain logits, cosine to 1%, held-out share 0.25)
- Raw output: `control2.json` (its parts in `control2.parts/`), `control3.json` (each fit in `control3.parts/`), and the
  world descriptions `world_0.json` to `world_2.json`. All are in this directory
  (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/`).

## The planted worlds (world seeds 0, 1, 2; code `81543e45`; worlds A and B clean unchanged at `4b3b3806`)

Five compartments, resting pH from `graph/compartment_resting_ph.py`: cytosol 7.2, mitochondrion 8.0, lysosome 4.7,
Golgi 6.4, peroxisome 7.0, each with its own proton node (a currency node: receives, does not send).

| world seed | genes | proteins | reactions | metabolites | stated edges | propagating entries | catalysis slots | isozyme reactions | perturbations (single / two-gene) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 53 | 53 | 93 | 40 | 460 | 595 | 85 | 4 | 240 (106 / 134) |
| 1 | 53 | 53 | 92 | 40 | 488 | 630 | 84 | 4 | 240 (106 / 134) |
| 2 | 53 | 53 | 91 | 40 | 468 | 599 | 83 | 4 | 240 (106 / 134) |

pH-weighted proteins per group (the same in every seed by construction): **one** resting value 25 (5 pumps, 16
enzymes, 4 isozyme partners), **two** 12, **three or more** 10; 47 in all. The other 6 proteins are transcription
factors and carry no pH weight. Every protein's field also moves under perturbations of other genes (factors and
signalling edges), as in v5.

How far each compartment's pH moves under the live arm's sensitivity, in world A and B clean. The sensitivity is set
so that the largest |sensitivity x proton deviation| over the world's perturbations is 0.9. Shifts are in pH units on
the unweighted field, and the counts are of the 240 perturbations:

| seed | compartment (rest) | below 1e-9 | [1e-9, 0.01) | [0.01, 0.1) | [0.1, 0.5) | >= 0.5 | largest acidifying / alkalinising |
|---|---|---|---|---|---|---|---|
| 0 | c (7.2) | 0 | 220 | 7 | 10 | 3 | -0.279 / +1.000 |
| 0 | m (8.0) | 11 | 138 | 67 | 22 | 2 | -0.279 / +1.000 |
| 0 | l (4.7) | 5 | 199 | 21 | 11 | 4 | -0.279 / +1.000 |
| 0 | g (6.4) | 7 | 201 | 29 | 1 | 2 | -0.279 / +1.000 |
| 0 | x (7.0) | 15 | 185 | 30 | 5 | 5 | -0.279 / +1.000 |
| 1 | c (7.2) | 0 | 182 | 25 | 27 | 6 | -0.279 / +0.881 |
| 1 | m (8.0) | 4 | 162 | 49 | 20 | 5 | -0.279 / +0.993 |
| 1 | l (4.7) | 0 | 130 | 71 | 37 | 2 | -0.273 / +1.000 |
| 1 | g (6.4) | 6 | 193 | 27 | 11 | 3 | -0.279 / +1.000 |
| 1 | x (7.0) | 10 | 195 | 14 | 18 | 3 | -0.279 / +0.999 |
| 2 | c (7.2) | 9 | 188 | 31 | 8 | 4 | -0.279 / +0.983 |
| 2 | m (8.0) | 14 | 112 | 95 | 15 | 4 | -0.279 / +0.863 |
| 2 | l (4.7) | 44 | 108 | 75 | 10 | 3 | -0.279 / +1.000 |
| 2 | g (6.4) | 15 | 135 | 54 | 33 | 3 | -0.279 / +1.000 |
| 2 | x (7.0) | 6 | 156 | 54 | 22 | 2 | -0.243 / +1.000 |

Largest shift over all five compartments, per perturbation: seed 0: 104 below 0.01, 77 in [0.01, 0.1), 43 in
[0.1, 0.5), 16 at 0.5 or more; seed 1: 76 / 71 / 75 / 18; seed 2: 55 / 111 / 58 / 16. The graph is connected
through transport and signalling, so on the exact solve almost every perturbation moves every proton node by some
nonzero amount; most by less than 0.01 pH. The largest shifts are the pumps' losses (alkalinising, up to +1 pH); the
logarithm caps the matching gains at -0.28 pH (a fraction of +0.9).

Since the review, world B takes its sensitivity from its own field, the field its multipliers change (finding 6). Its
multipliers are normalised within each relation (finding 10).

- **Its largest proton fraction** is then 0.9 in every compartment, as in world A
  (`review_checks/check_world_b_shift_after.py`, run at `4b3b3806`).
- **The perturbations that move some compartment by 0.1 pH or more** number 69 / 72 / 103 in world B, against 59 / 93 /
  74 in world A and B clean (world seeds 0 / 1 / 2).
- **Before the review**, world B used world A's sensitivity and its multipliers as drawn, and it had 9 / 26 / 8.

## How the build reads the brief: choices made here, and deviations

Each of these is a choice of this build, stated so that a reader can weigh the numbers; none is a ruling.

1. **The propagation is a compact float64 copy in the script, on one channel**, not the package's
   `LinearResponseEncoder` (putting the weight inside the solve would have meant copying its loop).
   `tests/test_ph_optimum_planted_controls.py::test_the_unweighted_field_is_where_the_package_encoder_settles` checks that
   with the weight off it settles where `LinearResponseEncoder.response` does (total_in_degree, decision 4.11 weights,
   derived depletes_substrate, non-propagating protons), to float32 tolerance. The package runs several channels with
   per-channel gains and a channel expansion; this copy has one channel and no output gate.
2. **The head is the noisy-OR head's form with a deterministic gate** (sigmoid of a logit) instead of a sampled hard
   concrete gate, so that Jacobians are defined. The *untrained* head (the brief's) takes the package's
   `HardConcreteNodeGate` as constructed (log-alpha -1 and its default noise 0.01, expected gate). On one channel its
   gates are nearly equal on every node, so it reads little more than each module's sum of the field; a first build
   with exactly equal gates gave rank one for every inside-the-solve pair for that reason alone (development finding,
   step 4 of `build.progress.md`). Control 2 is therefore also run with the **planted head** (sparse supports, gates in
   (0.5, 0.95), off-support gates sigmoid(-6)), which is not in the brief.
3. **Deviation inert** is d = 0 exactly, not a reproduction of "deviations of order 1e-11", which is a code comment's
   figure with no graph version (verify K7 ii). **Deviation live** fixes the sensitivity per compartment from the
   planted world's own field (largest fraction 0.9) in both the planted and the fitted model. Before the review, world B
   took world A's (finding 6). The sensitivity is not learned, so verify item M2's confound (slope times a learned
   per-compartment sensitivity) is **not exercised** in control 3. Since the review, control 2's fourth standard error
   reads it (deviation 12).
4. **Where the weight sits.** Post-loop: on the settled field of each catalysed reaction node only (as built the
   compartment weight multiplies every node of the compartment; a per-protein weight has no meaning on a metabolite).
   A reaction's weight, post-loop and in the node-attached arm, is the mean of its catalysts' weights. In the
   edge-attached arm the weight multiplies the catalysis message (gain x share x weight x protein field) and is not
   renormalised as a share; in the node-attached arm it multiplies every message into the reaction.
5. **9.57-style edge gates** are put on every stated edge, metabolic ones included (the built layout leaves Human-GEM's
   metabolic edges ungated), enter as a share of the target's gated in-degree as in the encoder, start at 0.5 and carry
   no prior penalty: the most absorbing version.
6. **World B's null is planted per (protein, compartment)**: one shared centre cannot sit at the rest of two
   compartments, so for proteins in several compartments the planted curve is centred at each compartment's own rest
   (the as-built centring) and the shared-centre fit is misspecified there. "B clean" (no gain differences) is run as
   the baseline for the drift that label noise and that misspecification produce. World B's gain differences are a
   factor on every stated edge, and derived edges take their parent's.
   - **Since the review**, the factor is drawn from U(0.3, 1.0) and divided by the mean of its relation's draws, so the
     gains differ edge by edge inside a relation while each relation keeps its level (finding 10). Before the review the
     draws were used as drawn, which also lowered every relation's level, by about 0.65.
   - **Since the review**, each planted world also takes its live sensitivity, and its head's readout scale, from its own
     field, so world B's are set with its multipliers. Before the review, world B took world A's (finding 6).
7. **r_p**, the protein's resting value, is the mean of its compartments' values for a protein in several; control 2's
   seeds are c = r_p and r_p +/- 1, and its mirror is taken about **each** compartment's rest, and the smallest of the
   resulting largest output changes is reported (one mirror that changes nothing is enough to make the pair ambiguous).
   A mirror about a rest equal to c is c itself, and since the review it is not tested (finding 2). Before the review it
   read zero by construction and counted as mirror-blind. A protein none of whose mirrors is tested has no mirror
   reading, and it enters the criterion's share by its rank alone. For a protein at two resting values, the second
   (c, s) with the same static discount in both compartments is read beside the mirror when its width is inside the
   S3a bounds (finding 3).
8. **Fits** start every centre at r_p +/- 0.05 (sign at random, independent of the planted side), because a centre at
   exactly rest has no gradient under the raw form; widths at 1.5; relation gains learned from the planted values; the
   head fixed at its planted values except the per-node gate when that switch is on; 300 full-batch Adam steps with a
   cosine schedule (a trial with a fixed rate let the training loss rise between 300 and 1,000 steps). World A's
   planted widths are drawn from U(0.8, 2.6), inside the S3a bounds; offsets from r_p are U(0.5, 1.5) on a random side.
9. **World A with expected labels** (the planted probabilities as soft targets, the infinite-data limit) is added
   beside the Bernoulli labels the brief asks for, to separate what the labels' noise hides from what the form hides.
10. **Non-convergence is reported, not hidden.** Inside the solve with the weight normalised and the deviation live,
    some perturbations do not settle: at seed 0 with c = r_p + 1, 16 of 240 kept a relative change near 0.41 per step
    with a bounded field after 3,000 damped steps (a sustained oscillation). Control 2 leaves a perturbation out when it
    does not settle within 1,000 steps at the seed. Control 3 gives no label to a perturbation whose planted state does
    not settle within 3,000 steps. Since the review, control 3 keeps every labelled perturbation in each step's loss and
    in the held-out losses, at its last iterate after 400 steps when it has not settled (findings 4 and 5). Before the
    review, it left such a perturbation out. Every such count is in the tables.
11. **Groups** are by number of distinct resting values; in these worlds every compartment has its own value, so the
    groups are one, two, and three or four compartments.
12. **Control 2's Jacobian** is taken by forward-mode differentiation where the fixed point is an exact solve (every
    post-loop arm, and the inside arms with the deviation inert), and by the implicit function theorem at the fixed
    point where the solve is iterated (inside, live): dh/dtheta = (I - dG/dh)^-1 dG/dtheta per perturbation, G the
    undamped map, whose fixed point the damped iteration reaches. A test checks it against forward-mode differentiation
    through enough damped steps to settle. The brief names neither; the implicit form is the derivative of the fixed
    point itself, and the stepped form was too slow on the loaded machine (deviation 14). Since the review the same
    Jacobian is also taken in the per-compartment sensitivity, for the fourth standard error (item M2). There it is in
    the log of the sensitivity, which is what the package learns (`log_ph_sensitivity`).
13. **Control 2's per-protein readings** are in `control2.json` for every protein; the tables give their medians and
    shares by group, averaged over the three world seeds. They are:
    - the two norms, the rank, the singular-value ratio and the pair's two singular values;
    - the mirror's largest output change for each compartment, and the second solution with its largest output change;
    - the counts of perturbations moved;
    - the rank beyond the gate columns, in two readings (deviation 16), and the pair's residual singular values beyond
      each;
    - the four standard errors of the centre.

    The second solution, the residual singular values and the standard errors were added in the review.
14. **Wall time.** The brief asks for minutes per arm. The machine is shared (four cores, load near 10 to 18 during
    the review's runs).
    - In control 3, a fit of an inside-the-solve live arm took 153 to 326 s on average per arm, the longest single fit
      859 s. Each arm has 27 fits (three world seeds, nine fits each), so those four arms took 69 to 147 minutes each, not
      minutes.
    - Every other arm's fits took 4 to 9 s on average (the longest 33 s), 1.9 to 4.1 minutes per arm.
    - Control 2 took 11 to 58 minutes per arm (18 configurations).
    - The seconds columns give the mean per configuration or per fit.
    - Development timings on a less loaded machine were about seven times shorter (`build.progress.md`, step 4).
    - Before the review, 7 December 2026: on a load of 3 to 20, the four inside live arms took 75 to 200 minutes each for
      18 fits (250 to 665 s per fit on average, the longest 2,002 s).
15. **M4's ablation** sets every fitted centre to r_p (for a protein in several compartments, the mean of their rests)
    after the world A fit, keeping the fitted widths, gains and gates, and reads the held-out loss again (column
    "centres set to rest (M4)" beside "fitted"); the change is the difference of the two. Since the review, both losses
    are over every held-out perturbation (finding 4).
16. **Which gates the pair is read against.** The brief asks for the head's per-node gate Jacobian columns beside the
    pair without naming the nodes. The build first took the gates of the reaction nodes the protein's weight sits on.
    With the deviation inert, a static weight inside the solve changes every field by a fixed vector times the field it
    multiplies: the reaction's own field for the node-attached weight, the protein's own field for the edge-attached
    one (the derivative of (I - A)^-1 u in one row or entry of A). So the node arm's pair lies in its reactions' gate
    span, and the edge arm's needs the protein node's gates. Both readings are reported ("reactions / reactions and
    protein"), and a test checks the algebra on the small world. Since the review, the second reading is also given at
    tolerances 1e-4 and 1e-2, from the pair's residual singular values beyond the span (finding 1). This was found by reading the stopped run's parts
    (`build.progress.md`, step 8), before any reported number.
17. **Tests and pushing.** Only `tests/test_ph_optimum_planted_controls.py` was run, as the brief says.
    - Before the review, 22 tests passed at `3fc599ea` and again at `5adfec55` (4 s on the idle machine).
    - After it, 29 passed at `185088ff` and at `7f10717c`, and 30 at `d3189131` and at `4b3b3806` (73 to 246 s on the
      loaded machine).
    - The repository's full suite was not run, and the branch is not pushed or merged.
18. **A step whose loss is not finite is rejected (since the review).** Before the review the fit had no guard. In the
    run before the review, 14 of 15 Bernoulli fits of the inside-the-solve normalised live node-attached arm ended
    non-finite. That was not a divergence of the iteration: every training perturbation had been left out of the loss at
    some step (finding 5). Now every labelled perturbation stays in the loss, and a step whose loss is not finite is undone
    and retaken at half the rate, which doubles back after each accepted step. The count of rejected steps is in the
    tables. Where nothing fails, the steps are those of a plain fit: the world A fits of the exact arms reproduce the
    fits made before the review exactly. A fit that still ends non-finite is reported as it ended.

## Control 2: output Jacobian and mirror check (code `185088ff`, run 7 December 2026)

**The run.** It ran on 7 December 2026, started at 20:02:49 UTC and took 7,896 s in all (three processes). It
covers 216 configurations: 3 world seeds x 2 heads x 12 arms x 3 seeds of the centre. Each configuration is over every
pH-weighted protein of its world (47).

**Where the tables come from.** The raw output is `control2.json`. The tables are
`PYTHONPATH=. python experiments/ph_optimum_planted_controls.py summarise control2.json`, run at `4b3b3806` and copied
unchanged. Each cell is the mean, over the three world seeds, of a per-world median or share over the group's proteins.
Under each heading there are two tables: the main table, and a second table of the readings that do not hang on one
rank tolerance (added in the review).

Columns of the main table:

- **median norm dP/dc, dP/ds**: the Euclidean norm of the derivative of the symptom probability in c_p and in s_p, taken
  over every (perturbation, symptom) output.
- **rank 0 / 1 / 2**: the share of the group's proteins whose two columns have that many singular values above 1e-7.
  Each column is first scaled to unit norm, and a column below 1e-12 is dropped as zero.
- **median sigma2/sigma1**: the smaller singular value over the larger (0 where a column is zero).
- **mirror-blind**: the share of proteins for which replacing c_p by its mirror, about the rest of some compartment
  other than one at c_p itself, changes no output by more than 1e-12.
- **median largest mirror change**: for each protein, the largest output change under each tested mirror; the smallest
  of these over its compartments; then the median over the proteins that have a tested mirror.
- **rank <= 1 or mirror-blind**: the share the stated criterion for control 2 names, at tolerance 1e-7. A protein with no
  tested mirror enters it by its rank alone.
- **pair inside gate span**: the share of proteins whose two columns add no rank beyond the head's per-node gate
  columns. It is read twice: with the gates of the protein's reaction nodes, and with those together with the gates of
  the protein's own node (deviation 16).
- **median perturbations moved**: the median over proteins of how many perturbations (of 240, less those left out) have
  some symptom with |dP/dc_p| above 1e-6, and above 1e-4.
- **unsettled perturbations left out**: the largest number, over the three world seeds, of perturbations whose iteration
  did not settle within 1,000 damped steps at the seed. Only the normalised, live, inside-the-solve arms have any.
- **seconds**: the mean wall time of one configuration (all 47 proteins, mirrors included) on the loaded machine.

Columns of the second table:

- **rank <= 1 at 1e-07 / 0.0001 / 0.01**: the share of proteins whose smaller singular value (unit-norm columns) is at
  or below each tolerance.
- **rank <= 1 or mirror-blind at ...**: the stated criterion's share at each tolerance. The mirror reading does not
  depend on the tolerance.
- **rank <= 1, mirror- or second-solution-blind at ...**: the same, also counting a protein whose second solution
  (two resting values, width inside the bounds) changes no output by more than 1e-12. This column is beside the
  criterion, not part of it.
- **pair inside gate span (reactions and protein) at ...**: the share of proteins whose pair's largest singular value
  outside that gate span (unit-norm columns) is at or below each tolerance.
- **median standard error of c, pH**: the Cramer-Rao standard error of c_p. It assumes one Bernoulli label per (read
  perturbation, symptom), drawn from the configuration's own predicted probabilities; it uses no labels and no rank
  tolerance. It is read four ways:
  1. with s_p held;
  2. with s_p free;
  3. with s_p and the gates of the protein's reaction and protein nodes free (M1);
  4. with those and the log-sensitivities of the protein's compartments free (M2).

  "inf" means that the free parameters reproduce the centre's column exactly: c_p is then not locally identifiable
  in that reading.
- **proteins with no mirror at this seed**: summed over the three world seeds.
- **second solutions inside the width bounds / of them output-blind**: summed over the three world seeds. Only proteins
  at two resting values have a second solution.

Facts that bear on reading the tables (measured, not interpreted):

- **Every reading other than the mirror is unchanged by the review.** Checked protein by protein against the run before
  the review (`control2_d54b86c6.json`), every norm, rank, singular-value ratio, count of perturbations moved and
  gate-span rank is identical. The mirror readings changed in two ways:
  - 1,800 readings are no longer tested: the 25 one-compartment proteins per world at c = r_p, in each of the 24 (head,
    arm) configurations. Before the review they were tested and read 0.
  - 54 readings of three-or-more proteins whose r_p equals one of their compartments' rests now take the smallest
    change over their other compartments' mirrors. Before the review they read 0.
- **At c = r_p the one-compartment group has no mirror** (25 proteins per world). So its "rank <= 1 or mirror-blind" share
  is its rank alone: 1.00 in the six inert arms (rank 0) and 0.00 in the six live arms (rank 2).
- **The second solution.** At c = r_p +/- 1, 8 / 7 / 8 of the 12 two-compartment proteins (world seeds 0 / 1 / 2) have a
  second solution inside the width bounds. This holds in every arm and under both heads.
  - In each of the six inert arms, every one of them changes no output by more than 1e-12.
  - In each of the six live arms, none of them is output-blind.
  - At c = r_p no two-compartment protein has a second solution inside the bounds.
- **The tolerance.** In 36 of the 216 (head, seed, arm, group) cells, the criterion's share at 1e-2 exceeds its share at
  1e-7 by 0.25 or more.
  - The largest are inside/raw/inert/edge with the untrained head at c = r_p +/- 1: 0.00 at 1e-7, 0.42-0.44 at 1e-4 and
    0.94 at 1e-2 for two resting values; 0.00, 0.17-0.27 and 1.00 for three or more.
  - With the planted head, the cells that move are mostly one-compartment proteins in the live arms (0.00 at 1e-7, 0.31
    to 0.61 at 1e-2), and post_loop/raw/inert two (0.00 at 1e-7, 0.33-0.39 at 1e-2).
- **The standard errors are for one Bernoulli label per (read perturbation, symptom)**: 240 perturbations x 8 symptoms,
  less those left out. With n independent replicates of every label they would be smaller by the square root of n.
  - Infinite: in every reading of the normalised inert arms, where the pair has zero derivative, and for the
    one-compartment proteins at c = r_p in the raw inert arms (rank 0).
  - A value of 1e15 or more is the reciprocal of a residual at rounding level, which is rank one to machine precision,
    not a finite measurement.
  - In the live arms at c = r_p +/- 1, the medians with the width held were 1.3 to 2,400 pH, varying by head, group and
    arm. Freeing more parameters can only raise a protein's standard error. Freeing the width, then the gates, then the
    sensitivities raised the medians, in some cells to the rounding level above.
- **Unsettled perturbations (left out).** These occur only in the normalised live arms inside the solve, and are the same
  as before the review and under both heads:
  - at c = r_p + 1: 16 / 18-19 / 18-20 of 240 in world seeds 0 / 1 / 2 (edge / node);
  - at c = r_p: 5, in world seed 1 only;
  - at c = r_p - 1: 1, in world seed 1 only.
- **Wall time per arm** (18 configurations each, at a load of about 10 to 18):
  - post-loop arms: 22-37 min;
  - inside inert arms: 11-34 min;
  - inside live arms: 30-58 min (the raw edge and normalised edge arms the longest, about 190 s per configuration).

<!-- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/control2.json: code 185088ff, run 2026-12-07 20:02:49 UTC -->

Control 2, untrained head, seed c = r_p +0, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 83.5 |
| post_loop/raw/inert/own_field | two | 12.0 | 3.1e-04 | 0.003 | 0.00 | 0.00 | 1.00 | 0.841 | 0.00 | 5.8e-04 | 0.00 | 1.00 / 1.00 | 118.5 / 0.0 | 0 | 83.5 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.002 | 0.009 | 0.00 | 0.00 | 1.00 | 0.125 | 0.00 | 1.5e-04 | 0.00 | 1.00 / 1.00 | 143.8 / 5.3 | 0 | 83.5 |
| post_loop/raw/live/own_field | one | 25.0 | 4.8e-04 | 9.8e-05 | 0.00 | 0.00 | 1.00 | 0.434 | 0.00 | - | 0.00 | 0.00 / 0.00 | 21.7 / 0.7 | 0 | 101.3 |
| post_loop/raw/live/own_field | two | 12.0 | 5.2e-04 | 0.003 | 0.00 | 0.00 | 1.00 | 0.711 | 0.00 | 5.7e-04 | 0.00 | 0.00 / 0.00 | 116.5 / 0.5 | 0 | 101.3 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.003 | 0.009 | 0.00 | 0.00 | 1.00 | 0.146 | 0.00 | 2.2e-04 | 0.00 | 0.00 / 0.00 | 145.8 / 5.7 | 0 | 101.3 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.5 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.5 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.5 |
| post_loop/normalised/live/own_field | one | 25.0 | 4.8e-04 | 9.7e-05 | 0.00 | 0.00 | 1.00 | 0.413 | 0.00 | - | 0.00 | 0.00 / 0.00 | 21.7 / 0.7 | 0 | 141.0 |
| post_loop/normalised/live/own_field | two | 12.0 | 5.7e-04 | 3.1e-04 | 0.00 | 0.00 | 1.00 | 0.386 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.00 | 38.2 / 0.8 | 0 | 141.0 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 8.6e-04 | 0.00 | 0.00 | 1.00 | 0.464 | 0.00 | 7.8e-05 | 0.00 | 0.00 / 0.00 | 48.7 / 2.3 | 0 | 141.0 |
| inside/raw/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.3 |
| inside/raw/inert/edge | two | 12.0 | 2.8e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.007 | 0.00 | 6.7e-04 | 0.00 | 0.00 / 1.00 | 10.2 / 0.0 | 0 | 99.3 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.001 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 6.0 | 0 | 99.3 |
| inside/raw/live/edge | one | 25.0 | 5.9e-04 | 4.1e-05 | 0.00 | 0.00 | 1.00 | 0.399 | 0.00 | - | 0.00 | 0.00 / 0.16 | 7.7 / 0.7 | 0 | 239.8 |
| inside/raw/live/edge | two | 12.0 | 5.9e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.270 | 0.00 | 6.7e-04 | 0.00 | 0.00 / 0.14 | 10.5 / 1.3 | 0 | 239.8 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.104 | 0.00 | 2.1e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 6.0 | 0 | 239.8 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.6 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.6 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.6 |
| inside/normalised/live/edge | one | 25.0 | 5.7e-04 | 4.1e-05 | 0.00 | 0.00 | 1.00 | 0.384 | 0.00 | - | 0.00 | 0.00 / 0.17 | 8.0 / 0.7 | 5 | 205.3 |
| inside/normalised/live/edge | two | 12.0 | 6.1e-04 | 2.5e-04 | 0.00 | 0.00 | 1.00 | 0.361 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.14 | 9.3 / 0.8 | 5 | 205.3 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.001 | 0.00 | 0.00 | 1.00 | 0.416 | 0.00 | 9.1e-05 | 0.00 | 0.00 / 0.30 | 9.0 / 2.3 | 5 | 205.3 |
| inside/raw/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 113.2 |
| inside/raw/inert/node | two | 12.0 | 4.1e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.433 | 0.00 | 5.7e-04 | 0.00 | 1.00 / 1.00 | 117.3 / 0.5 | 0 | 113.2 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.082 | 0.00 | 1.3e-04 | 0.00 | 1.00 / 1.00 | 140.5 / 6.2 | 0 | 113.2 |
| inside/raw/live/node | one | 25.0 | 5.1e-04 | 7.5e-05 | 0.00 | 0.00 | 1.00 | 0.537 | 0.00 | - | 0.00 | 0.00 / 0.00 | 18.0 / 0.7 | 0 | 145.0 |
| inside/raw/live/node | two | 12.0 | 6.7e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.436 | 0.00 | 5.7e-04 | 0.00 | 0.00 / 0.00 | 116.3 / 1.2 | 0 | 145.0 |
| inside/raw/live/node | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.156 | 0.00 | 2.1e-04 | 0.00 | 0.00 / 0.00 | 142.5 / 6.7 | 0 | 145.0 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.1 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.1 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.1 |
| inside/normalised/live/node | one | 25.0 | 5.1e-04 | 7.5e-05 | 0.00 | 0.00 | 1.00 | 0.494 | 0.00 | - | 0.00 | 0.00 / 0.00 | 22.3 / 0.7 | 5 | 99.9 |
| inside/normalised/live/node | two | 12.0 | 5.7e-04 | 2.8e-04 | 0.00 | 0.00 | 1.00 | 0.377 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 40.0 / 0.8 | 5 | 99.9 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.001 | 0.00 | 0.00 | 1.00 | 0.501 | 0.00 | 9.1e-05 | 0.00 | 0.00 / 0.00 | 50.0 / 2.3 | 5 | 99.9 |

Control 2, untrained head, seed c = r_p +0: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1486.09 / 1577.53 / 9.9e+16 / 9.9e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 187.30 / 1245.89 / 4.9e+16 / 4.9e+16 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1823.68 / 3215.65 / 6928.28 / 6987.45 | 75 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 978.16 / 1123.07 / 6044.79 / 6943.09 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 150.95 / 902.64 / 3784.42 / 4821.68 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1835.59 / 3240.03 / 7365.94 / 7484.40 | 75 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 972.38 / 2321.33 / 4719.25 / 5620.28 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 574.55 / 879.52 / 2543.46 / 3271.91 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.56 | 0.00 / 0.00 / 0.56 | 0.00 / 0.00 / 0.56 | 1.00 / 1.00 / 1.00 | 1843.93 / 1.6e+05 / 1.1e+18 / 1.1e+18 | 0 | 0 / 0 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.03 / 0.83 | 0.00 / 0.03 / 0.83 | 0.00 / 0.03 / 0.83 | 1.00 / 1.00 / 1.00 | 158.62 / 6.0e+04 / 8.7e+16 / 8.7e+16 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.16 / 0.16 / 0.16 | 1829.98 / 6640.67 / 4.9e+04 / 4.9e+04 | 75 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.14 / 0.14 / 0.17 | 743.74 / 2677.03 / 3.6e+04 / 3.6e+04 | 0 | 0 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.30 / 0.30 / 0.37 | 152.06 / 1799.57 / 1.9e+13 / 7.0e+12 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.17 / 0.17 / 0.17 | 1771.93 / 6055.29 / 3.1e+04 / 3.1e+04 | 75 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.14 / 0.14 / 0.14 | 812.78 / 3772.93 / 1.2e+04 / 1.2e+04 | 0 | 0 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.30 / 0.30 / 0.33 | 531.90 / 2394.68 / 6.0e+12 / 1.5e+12 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1108.77 / 1526.64 / 1.3e+17 / 1.3e+17 | 0 | 0 / 0 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 159.12 / 1278.70 / 4.2e+16 / 4.2e+16 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.01 | 1722.61 / 3012.64 / 8326.05 / 8786.76 | 75 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 677.95 / 1153.07 / 7976.11 / 8294.09 | 0 | 0 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.07 | 154.08 / 872.07 / 4785.86 / 5813.90 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1714.89 / 3024.55 / 7510.28 / 8102.82 | 75 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 848.83 / 2537.44 / 4241.46 / 4931.92 | 0 | 0 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 533.56 / 986.49 / 2690.86 / 3352.84 | 0 | 0 / 0 |

Control 2, untrained head, seed c = r_p +1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 3.5e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 95.3 / 10.0 | 0 | 98.2 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.005 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 120.8 / 7.7 | 0 | 98.2 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.007 | 0.008 | 0.00 | 0.00 | 1.00 | 0.017 | 0.00 | 1.7e-04 | 0.00 | 1.00 / 1.00 | 149.8 / 9.5 | 0 | 98.2 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.020 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 94.0 / 10.0 | 0 | 104.6 |
| post_loop/raw/live/own_field | two | 12.0 | 0.005 | 0.005 | 0.00 | 0.00 | 1.00 | 0.044 | 0.00 | 4.1e-04 | 0.00 | 0.00 / 0.00 | 121.0 / 7.5 | 0 | 104.6 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.007 | 0.008 | 0.00 | 0.00 | 1.00 | 0.052 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 149.7 / 9.7 | 0 | 104.6 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 61.2 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 61.2 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 61.2 |
| post_loop/normalised/live/own_field | one | 25.0 | 6.5e-04 | 6.7e-04 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.0 / 0.3 | 0 | 137.8 |
| post_loop/normalised/live/own_field | two | 12.0 | 6.1e-04 | 0.001 | 0.00 | 0.00 | 1.00 | 0.136 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 38.5 / 1.3 | 0 | 137.8 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.233 | 0.00 | 2.2e-04 | 0.00 | 0.00 / 0.00 | 50.3 / 2.7 | 0 | 137.8 |
| inside/raw/inert/edge | one | 25.0 | 0.006 | 0.004 | 0.00 | 1.00 | 0.00 | 1.8e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.0 | 0 | 69.0 |
| inside/raw/inert/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 1.5e-04 | 0.00 | 3.9e-04 | 0.00 | 0.00 / 1.00 | 10.7 / 8.7 | 0 | 69.0 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.008 | 0.010 | 0.00 | 0.00 | 1.00 | 2.9e-04 | 0.00 | 2.0e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 9.7 | 0 | 69.0 |
| inside/raw/live/edge | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.011 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.16 | 9.7 / 8.7 | 0 | 196.9 |
| inside/raw/live/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.016 | 0.00 | 4.1e-04 | 0.00 | 0.00 / 0.14 | 10.7 / 8.8 | 0 | 196.9 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.008 | 0.010 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 3.4e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 9.5 | 0 | 196.9 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 115.4 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 115.4 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 115.4 |
| inside/normalised/live/edge | one | 25.0 | 4.8e-04 | 6.2e-04 | 0.00 | 0.01 | 0.99 | 0.005 | 0.00 | 1.9e-04 | 0.01 | 0.00 / 0.28 | 7.0 / 0.3 | 19 | 216.2 |
| inside/normalised/live/edge | two | 12.0 | 5.8e-04 | 7.6e-04 | 0.00 | 0.00 | 1.00 | 0.124 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.14 | 9.2 / 0.8 | 19 | 216.2 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.123 | 0.00 | 2.6e-04 | 0.00 | 0.00 / 0.30 | 8.8 / 2.2 | 19 | 216.2 |
| inside/raw/inert/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 4.6e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 81.0 / 11.3 | 0 | 130.9 |
| inside/raw/inert/node | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.009 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 98.0 / 8.0 | 0 | 130.9 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.007 | 0.009 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 2.4e-04 | 0.00 | 1.00 / 1.00 | 138.0 / 10.0 | 0 | 130.9 |
| inside/raw/live/node | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 80.0 / 11.0 | 0 | 104.1 |
| inside/raw/live/node | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.036 | 0.00 | 3.9e-04 | 0.00 | 0.00 / 0.00 | 98.3 / 7.8 | 0 | 104.1 |
| inside/raw/live/node | three_or_more | 10.0 | 0.007 | 0.009 | 0.00 | 0.00 | 1.00 | 0.042 | 0.00 | 3.7e-04 | 0.00 | 0.00 / 0.00 | 139.0 / 9.8 | 0 | 104.1 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 51.0 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 51.0 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 51.0 |
| inside/normalised/live/node | one | 25.0 | 4.6e-04 | 5.8e-04 | 0.00 | 0.00 | 1.00 | 0.019 | 0.00 | 1.9e-04 | 0.00 | 0.00 / 0.00 | 20.7 / 0.3 | 20 | 112.7 |
| inside/normalised/live/node | two | 12.0 | 5.0e-04 | 8.3e-04 | 0.00 | 0.00 | 1.00 | 0.114 | 0.00 | 1.1e-04 | 0.00 | 0.00 / 0.00 | 36.0 / 0.8 | 20 | 112.7 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.002 | 0.00 | 0.00 | 1.00 | 0.141 | 0.00 | 2.6e-04 | 0.00 | 0.00 / 0.00 | 42.7 / 2.3 | 20 | 112.7 |

Control 2, untrained head, seed c = r_p +1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 89.90 / 1.5e+17 / 4.6e+16 / 4.6e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.64 / 0.64 / 0.89 | 1.00 / 1.00 / 1.00 | 109.66 / 3685.84 / 7.9e+16 / 7.9e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 1.00 / 1.00 / 1.00 | 70.09 / 2508.14 / 2.8e+16 / 2.8e+16 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.08 | 93.89 / 4669.33 / 2.6e+04 / 3.1e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.06 | 109.36 / 1508.12 / 1.2e+04 / 1.3e+04 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.03 | 68.61 / 934.09 / 4321.06 / 5181.63 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.04 | 1135.67 / 1.0e+04 / 1.9e+04 / 2.3e+04 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 861.35 / 3594.71 / 6141.32 / 7066.43 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 466.07 / 1417.14 / 2872.62 / 3778.49 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 75.89 / 2.0e+17 / 4.1e+16 / 4.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.42 / 0.94 | 0.00 / 0.42 / 0.94 | 0.64 / 0.94 / 1.00 | 1.00 / 1.00 / 1.00 | 96.65 / 3.7e+05 / 6.2e+16 / 6.2e+16 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.27 / 1.00 | 0.00 / 0.27 / 1.00 | 0.00 / 0.27 / 1.00 | 1.00 / 1.00 / 1.00 | 57.61 / 1.7e+05 / 5.1e+16 / 5.1e+16 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.41 | 0.00 / 0.00 / 0.41 | 0.00 / 0.00 / 0.41 | 0.16 / 0.16 / 0.49 | 81.59 / 6501.87 / 2.4e+05 / 2.4e+05 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.14 / 0.14 / 0.28 | 96.69 / 3086.09 / 4.9e+04 / 4.9e+04 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 0.30 / 0.30 / 0.37 | 58.81 / 2219.21 / 3.9e+12 / 4.2e+11 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.01 / 0.04 / 0.60 | 0.01 / 0.04 / 0.60 | 0.01 / 0.04 / 0.60 | 0.28 / 0.28 / 0.29 | 2398.28 / 6.6e+05 / 5.0e+07 / 5.0e+07 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.14 / 0.14 / 0.14 | 803.38 / 6413.37 / 2.5e+04 / 2.5e+04 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.30 / 0.30 / 0.33 | 586.31 / 2465.28 / 1.0e+14 / 4.3e+13 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 81.86 / 6.9e+16 / 4.0e+16 / 4.0e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.50 | 0.00 / 0.00 / 0.50 | 0.64 / 0.64 / 0.94 | 1.00 / 1.00 / 1.00 | 99.10 / 4744.97 / 4.7e+16 / 4.7e+16 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 1.00 / 1.00 / 1.00 | 59.70 / 2964.39 / 1.7e+16 / 1.7e+16 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.25 | 87.47 / 8934.50 / 3.1e+04 / 4.1e+04 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.19 | 99.13 / 1550.22 / 1.4e+04 / 1.6e+04 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.07 | 60.43 / 1097.89 / 4929.23 / 6669.69 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.03 | 1972.51 / 8.0e+04 / 1.7e+05 / 2.1e+05 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 853.83 / 6501.42 / 1.1e+04 / 1.3e+04 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 588.81 / 2289.15 / 6433.32 / 8820.98 | 0 | 0 / 0 |

Control 2, untrained head, seed c = r_p -1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 3.3e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 96.3 / 10.0 | 0 | 81.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 124.3 / 9.0 | 0 | 81.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.006 | 0.011 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 5.0e-04 | 0.00 | 1.00 / 1.00 | 154.8 / 10.2 | 0 | 81.3 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.026 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 95.7 / 10.0 | 0 | 86.7 |
| post_loop/raw/live/own_field | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.039 | 0.00 | 4.2e-04 | 0.00 | 0.00 / 0.00 | 125.0 / 8.5 | 0 | 86.7 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.006 | 0.011 | 0.00 | 0.00 | 1.00 | 0.044 | 0.00 | 6.0e-04 | 0.00 | 0.00 / 0.00 | 155.0 / 9.5 | 0 | 86.7 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 112.2 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 112.2 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 112.2 |
| post_loop/normalised/live/own_field | one | 25.0 | 3.6e-04 | 5.7e-04 | 0.00 | 0.00 | 1.00 | 0.047 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.0 / 0.7 | 0 | 108.1 |
| post_loop/normalised/live/own_field | two | 12.0 | 5.1e-04 | 7.2e-04 | 0.00 | 0.00 | 1.00 | 0.150 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 37.5 / 0.5 | 0 | 108.1 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.179 | 0.00 | 3.1e-04 | 0.00 | 0.00 / 0.00 | 46.7 / 2.3 | 0 | 108.1 |
| inside/raw/inert/edge | one | 25.0 | 0.006 | 0.004 | 0.00 | 1.00 | 0.00 | 1.9e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.0 | 0 | 82.5 |
| inside/raw/inert/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 1.6e-04 | 0.00 | 4.3e-04 | 0.00 | 0.00 / 1.00 | 10.7 / 8.7 | 0 | 82.5 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 3.7e-04 | 0.00 | 5.2e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 9.0 | 0 | 82.5 |
| inside/raw/live/edge | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.16 | 9.7 / 9.3 | 0 | 183.5 |
| inside/raw/live/edge | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 4.4e-04 | 0.00 | 0.00 / 0.14 | 10.7 / 8.8 | 0 | 183.5 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.016 | 0.00 | 5.8e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 9.0 | 0 | 183.5 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 120.0 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 120.0 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 120.0 |
| inside/normalised/live/edge | one | 25.0 | 4.8e-04 | 6.7e-04 | 0.00 | 0.00 | 1.00 | 0.007 | 0.00 | 2.8e-04 | 0.00 | 0.00 / 0.16 | 8.0 / 0.3 | 1 | 229.8 |
| inside/normalised/live/edge | two | 12.0 | 5.3e-04 | 7.2e-04 | 0.00 | 0.00 | 1.00 | 0.118 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.14 | 9.2 / 0.5 | 1 | 229.8 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.147 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.30 | 9.2 / 2.7 | 1 | 229.8 |
| inside/raw/inert/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 5.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 73.7 / 11.3 | 0 | 117.0 |
| inside/raw/inert/node | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.009 | 0.00 | 4.1e-04 | 0.00 | 1.00 / 1.00 | 105.3 / 9.0 | 0 | 117.0 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 6.0e-04 | 0.00 | 1.00 / 1.00 | 144.7 / 11.0 | 0 | 117.0 |
| inside/raw/live/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.015 | 0.00 | 9.8e-05 | 0.00 | 0.00 / 0.00 | 73.3 / 11.0 | 0 | 107.2 |
| inside/raw/live/node | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.025 | 0.00 | 4.3e-04 | 0.00 | 0.00 / 0.00 | 104.5 / 9.0 | 0 | 107.2 |
| inside/raw/live/node | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.037 | 0.00 | 6.5e-04 | 0.00 | 0.00 / 0.00 | 143.5 / 11.0 | 0 | 107.2 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 46.0 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 46.0 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 46.0 |
| inside/normalised/live/node | one | 25.0 | 4.0e-04 | 5.4e-04 | 0.00 | 0.00 | 1.00 | 0.034 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.7 / 0.7 | 1 | 129.3 |
| inside/normalised/live/node | two | 12.0 | 5.3e-04 | 7.8e-04 | 0.00 | 0.00 | 1.00 | 0.135 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.00 | 39.0 / 0.7 | 1 | 129.3 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.159 | 0.00 | 3.6e-04 | 0.00 | 0.00 / 0.00 | 48.7 / 2.7 | 1 | 129.3 |

Control 2, untrained head, seed c = r_p -1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 89.73 / 1.8e+17 / 4.9e+16 / 4.9e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.64 / 0.64 / 0.89 | 1.00 / 1.00 / 1.00 | 100.82 / 3702.60 / 5.1e+16 / 5.1e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 1.00 / 1.00 / 1.00 | 79.98 / 1477.54 / 3.0e+16 / 3.0e+16 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.09 | 92.56 / 3060.02 / 8.8e+04 / 9.7e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 100.09 / 1466.07 / 1.5e+04 / 1.7e+04 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.20 | 77.77 / 1019.86 / 6444.07 / 7860.81 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.00 | 2048.33 / 3.1e+04 / 6.0e+04 / 6.9e+04 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1072.26 / 6257.95 / 1.0e+04 / 1.2e+04 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 657.20 / 2092.81 / 3830.76 / 5110.01 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 75.73 / 1.8e+17 / 4.1e+16 / 4.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.44 / 0.94 | 0.00 / 0.44 / 0.94 | 0.64 / 0.94 / 1.00 | 1.00 / 1.00 / 1.00 | 87.85 / 3.5e+05 / 8.0e+16 / 8.0e+16 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.17 / 1.00 | 0.00 / 0.17 / 1.00 | 0.00 / 0.17 / 1.00 | 1.00 / 1.00 / 1.00 | 64.62 / 7.5e+04 / 2.3e+16 / 2.3e+16 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.16 / 0.17 / 0.47 | 78.97 / 4278.52 / 3.2e+05 / 3.2e+05 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.42 | 0.00 / 0.00 / 0.42 | 0.00 / 0.00 / 0.42 | 0.14 / 0.14 / 0.28 | 87.53 / 2773.14 / 1.9e+04 / 1.9e+04 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.30 / 0.30 / 0.47 | 63.22 / 3745.30 / 4.7e+12 / 1.2e+12 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.47 | 0.00 / 0.00 / 0.47 | 0.00 / 0.00 / 0.47 | 0.16 / 0.16 / 0.16 | 1942.45 / 1.8e+05 / 6.5e+06 / 6.5e+06 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.14 / 0.14 / 0.14 | 921.95 / 6555.14 / 2.7e+04 / 2.7e+04 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.30 / 0.30 / 0.30 | 518.69 / 3868.91 / 1.1e+13 / 5.8e+12 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 82.69 / 8.7e+16 / 4.8e+16 / 4.8e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.44 | 0.00 / 0.00 / 0.44 | 0.64 / 0.64 / 0.97 | 1.00 / 1.00 / 1.00 | 88.07 / 5521.43 / 5.0e+16 / 5.0e+16 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.30 | 0.00 / 0.00 / 0.30 | 0.00 / 0.00 / 0.30 | 1.00 / 1.00 / 1.00 | 70.27 / 1421.69 / 2.0e+16 / 2.0e+16 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.33 | 83.16 / 4455.06 / 1.5e+05 / 1.7e+05 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.25 | 87.97 / 1891.62 / 2.4e+04 / 2.6e+04 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.30 | 69.18 / 1171.66 / 1.5e+04 / 2.2e+04 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.00 | 1893.12 / 3.3e+04 / 8.2e+04 / 8.3e+04 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 908.44 / 5117.90 / 9448.20 / 1.1e+04 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 523.42 / 1747.46 / 4477.56 / 5535.05 | 0 | 0 / 0 |

Control 2, planted head, seed c = r_p +0, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 81.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.044 | 0.018 | 0.00 | 0.00 | 1.00 | 0.409 | 0.00 | 6.0e-04 | 0.00 | 1.00 / 1.00 | 158.2 / 38.7 | 0 | 81.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.277 | 0.211 | 0.00 | 0.00 | 1.00 | 0.146 | 0.00 | 0.007 | 0.00 | 1.00 / 1.00 | 213.3 / 111.0 | 0 | 81.3 |
| post_loop/raw/live/own_field | one | 25.0 | 7.6e-04 | 1.6e-04 | 0.00 | 0.00 | 1.00 | 0.459 | 0.00 | - | 0.00 | 0.00 / 0.00 | 33.3 / 1.3 | 0 | 95.6 |
| post_loop/raw/live/own_field | two | 12.0 | 0.046 | 0.019 | 0.00 | 0.00 | 1.00 | 0.364 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 158.0 / 39.0 | 0 | 95.6 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.281 | 0.224 | 0.00 | 0.00 | 1.00 | 0.182 | 0.00 | 0.014 | 0.00 | 0.00 / 0.00 | 213.3 / 111.7 | 0 | 95.6 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 59.6 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 59.6 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 59.6 |
| post_loop/normalised/live/own_field | one | 25.0 | 7.6e-04 | 1.6e-04 | 0.00 | 0.00 | 1.00 | 0.459 | 0.00 | - | 0.00 | 0.00 / 0.00 | 33.3 / 1.3 | 0 | 122.5 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.002 | 0.002 | 0.00 | 0.00 | 1.00 | 0.281 | 0.00 | 9.3e-04 | 0.00 | 0.00 / 0.00 | 67.5 / 8.3 | 0 | 122.5 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.030 | 0.041 | 0.00 | 0.00 | 1.00 | 0.255 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 136.8 / 33.7 | 0 | 122.5 |
| inside/raw/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 94.1 |
| inside/raw/inert/edge | two | 12.0 | 0.089 | 0.050 | 0.00 | 0.00 | 1.00 | 0.268 | 0.00 | 0.008 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 94.1 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.306 | 0.239 | 0.00 | 0.00 | 1.00 | 0.235 | 0.00 | 0.019 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 94.1 |
| inside/raw/live/edge | one | 25.0 | 0.003 | 2.4e-04 | 0.00 | 0.00 | 1.00 | 0.367 | 0.00 | - | 0.00 | 0.00 / 0.00 | 9.7 / 6.7 | 0 | 180.5 |
| inside/raw/live/edge | two | 12.0 | 0.091 | 0.052 | 0.00 | 0.00 | 1.00 | 0.275 | 0.00 | 0.009 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 180.5 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.313 | 0.251 | 0.00 | 0.00 | 1.00 | 0.259 | 0.00 | 0.021 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 180.5 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 108.0 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 108.0 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 108.0 |
| inside/normalised/live/edge | one | 25.0 | 0.004 | 2.5e-04 | 0.00 | 0.00 | 1.00 | 0.370 | 0.00 | - | 0.00 | 0.00 / 0.00 | 9.7 / 6.3 | 5 | 151.2 |
| inside/normalised/live/edge | two | 12.0 | 0.008 | 0.007 | 0.00 | 0.00 | 1.00 | 0.158 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 10.7 / 7.2 | 5 | 151.2 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.029 | 0.032 | 0.00 | 0.00 | 1.00 | 0.282 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 10.8 / 8.8 | 5 | 151.2 |
| inside/raw/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 97.9 |
| inside/raw/inert/node | two | 12.0 | 0.088 | 0.049 | 0.00 | 0.00 | 1.00 | 0.248 | 0.00 | 0.005 | 0.00 | 1.00 / 1.00 | 189.7 / 72.0 | 0 | 97.9 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.303 | 0.233 | 0.00 | 0.00 | 1.00 | 0.226 | 0.00 | 0.019 | 0.00 | 1.00 / 1.00 | 222.7 / 115.7 | 0 | 97.9 |
| inside/raw/live/node | one | 25.0 | 0.004 | 6.8e-04 | 0.00 | 0.00 | 1.00 | 0.513 | 0.00 | - | 0.00 | 0.00 / 0.00 | 55.0 / 8.0 | 0 | 96.4 |
| inside/raw/live/node | two | 12.0 | 0.089 | 0.052 | 0.00 | 0.00 | 1.00 | 0.275 | 0.00 | 0.010 | 0.00 | 0.00 / 0.00 | 189.2 / 72.2 | 0 | 96.4 |
| inside/raw/live/node | three_or_more | 10.0 | 0.310 | 0.248 | 0.00 | 0.00 | 1.00 | 0.240 | 0.00 | 0.019 | 0.00 | 0.00 / 0.00 | 222.2 / 114.5 | 0 | 96.4 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 31.9 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 31.9 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 31.9 |
| inside/normalised/live/node | one | 25.0 | 0.004 | 7.7e-04 | 0.00 | 0.00 | 1.00 | 0.491 | 0.00 | - | 0.00 | 0.00 / 0.00 | 58.0 / 8.7 | 5 | 68.5 |
| inside/normalised/live/node | two | 12.0 | 0.009 | 0.008 | 0.00 | 0.00 | 1.00 | 0.212 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 103.3 / 17.8 | 5 | 68.5 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.030 | 0.035 | 0.00 | 0.00 | 1.00 | 0.387 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 156.8 / 39.7 | 5 | 68.5 |

Control 2, planted head, seed c = r_p +0: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.14 | 0.00 / 0.00 / 0.14 | 0.00 / 0.00 / 0.14 | 1.00 / 1.00 / 1.00 | 319.60 / 443.97 / 8.8e+16 / 8.8e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 1.00 / 1.00 / 1.00 | 1.62 / 33.81 / 1.6e+15 / 1.6e+15 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 717.69 / 1743.69 / 2640.96 / 2704.33 | 75 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 296.32 / 392.71 / 2113.32 / 2135.19 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1.62 / 12.81 / 252.06 / 254.77 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 720.65 / 1742.16 / 2675.67 / 2718.03 | 75 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 632.29 / 1013.19 / 1475.35 / 1478.08 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 27.39 / 70.47 / 151.16 / 154.77 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 7.11 / 17.89 / 9.8e+15 / 9.8e+15 | 0 | 0 / 0 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1.57 / 5.42 / 1.3e+15 / 1.3e+15 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.00 | 187.56 / 453.41 / 729.70 / 729.96 | 75 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.17 | 7.14 / 15.30 / 570.48 / 573.70 | 0 | 0 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.13 | 1.54 / 4.82 / 230.88 / 231.60 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 167.14 / 466.01 / 735.62 / 735.79 | 75 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 63.52 / 346.88 / 437.32 / 437.75 | 0 | 0 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 26.15 / 64.51 / 113.24 / 113.43 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 7.43 / 19.43 / 6.8e+15 / 6.8e+15 | 0 | 0 / 0 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1.58 / 5.48 / 1.7e+15 / 1.7e+15 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 124.04 / 254.29 / 272.72 / 272.83 | 75 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 7.49 / 17.26 / 359.24 / 362.87 | 0 | 0 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.10 | 1.54 / 4.78 / 81.92 / 83.10 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 112.02 / 182.13 / 206.50 / 213.84 | 75 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 58.99 / 186.28 / 245.96 / 250.10 | 0 | 0 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 26.12 / 50.49 / 72.95 / 74.22 | 0 | 0 / 0 |

Control 2, planted head, seed c = r_p +1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 1.00 | 0.00 | 2.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 117.0 / 14.3 | 0 | 87.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.036 | 0.007 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 155.7 / 36.5 | 0 | 87.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.309 | 0.162 | 0.00 | 0.00 | 1.00 | 0.050 | 0.00 | 0.017 | 0.00 | 1.00 / 1.00 | 212.0 / 98.8 | 0 | 87.3 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.020 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 116.0 / 13.7 | 0 | 104.6 |
| post_loop/raw/live/own_field | two | 12.0 | 0.036 | 0.007 | 0.00 | 0.00 | 1.00 | 0.051 | 0.00 | 8.3e-04 | 0.00 | 0.00 / 0.00 | 154.5 / 36.5 | 0 | 104.6 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.299 | 0.170 | 0.00 | 0.00 | 1.00 | 0.083 | 0.00 | 0.027 | 0.00 | 0.00 / 0.00 | 212.5 / 98.8 | 0 | 104.6 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.4 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.4 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.4 |
| post_loop/normalised/live/own_field | one | 25.0 | 0.001 | 0.001 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 5.9e-04 | 0.00 | 0.00 / 0.00 | 33.0 / 1.3 | 0 | 123.0 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.004 | 0.003 | 0.00 | 0.00 | 1.00 | 0.122 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 66.8 / 9.7 | 0 | 123.0 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.041 | 0.061 | 0.00 | 0.00 | 1.00 | 0.177 | 0.00 | 0.012 | 0.00 | 0.00 / 0.00 | 136.7 / 35.2 | 0 | 123.0 |
| inside/raw/inert/edge | one | 25.0 | 0.054 | 0.036 | 0.00 | 1.00 | 0.00 | 1.9e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.7 | 0 | 86.6 |
| inside/raw/inert/edge | two | 12.0 | 0.062 | 0.044 | 0.00 | 0.00 | 1.00 | 0.158 | 0.00 | 0.003 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 86.6 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.315 | 0.205 | 0.00 | 0.00 | 1.00 | 0.185 | 0.00 | 0.034 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 86.6 |
| inside/raw/live/edge | one | 25.0 | 0.058 | 0.036 | 0.00 | 0.00 | 1.00 | 0.011 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 9.7 / 9.7 | 0 | 170.8 |
| inside/raw/live/edge | two | 12.0 | 0.062 | 0.043 | 0.00 | 0.00 | 1.00 | 0.162 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 170.8 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.307 | 0.206 | 0.00 | 0.00 | 1.00 | 0.185 | 0.00 | 0.036 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 170.8 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 128.9 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 128.9 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 128.9 |
| inside/normalised/live/edge | one | 25.0 | 0.002 | 0.003 | 0.00 | 0.01 | 0.99 | 0.005 | 0.00 | 0.003 | 0.01 | 0.00 / 0.01 | 9.3 / 4.3 | 19 | 160.1 |
| inside/normalised/live/edge | two | 12.0 | 0.006 | 0.010 | 0.00 | 0.00 | 1.00 | 0.142 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 10.2 / 6.8 | 19 | 160.1 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.024 | 0.029 | 0.00 | 0.00 | 1.00 | 0.154 | 0.00 | 0.006 | 0.00 | 0.00 / 0.00 | 10.5 / 8.8 | 19 | 160.1 |
| inside/raw/inert/node | one | 25.0 | 0.048 | 0.032 | 0.00 | 1.00 | 0.00 | 3.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 137.7 / 42.3 | 0 | 103.8 |
| inside/raw/inert/node | two | 12.0 | 0.058 | 0.044 | 0.00 | 0.00 | 1.00 | 0.138 | 0.00 | 0.003 | 0.00 | 1.00 / 1.00 | 180.3 / 61.7 | 0 | 103.8 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.306 | 0.194 | 0.00 | 0.00 | 1.00 | 0.174 | 0.00 | 0.033 | 0.00 | 1.00 / 1.00 | 216.8 / 105.7 | 0 | 103.8 |
| inside/raw/live/node | one | 25.0 | 0.052 | 0.033 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 136.7 / 42.3 | 0 | 67.5 |
| inside/raw/live/node | two | 12.0 | 0.058 | 0.044 | 0.00 | 0.00 | 1.00 | 0.150 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 179.5 / 62.5 | 0 | 67.5 |
| inside/raw/live/node | three_or_more | 10.0 | 0.304 | 0.199 | 0.00 | 0.00 | 1.00 | 0.177 | 0.00 | 0.035 | 0.00 | 0.00 / 0.00 | 217.2 / 105.7 | 0 | 67.5 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 27.7 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 27.7 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 27.7 |
| inside/normalised/live/node | one | 25.0 | 0.003 | 0.004 | 0.00 | 0.00 | 1.00 | 0.018 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 54.3 / 8.3 | 20 | 86.0 |
| inside/normalised/live/node | two | 12.0 | 0.007 | 0.010 | 0.00 | 0.00 | 1.00 | 0.134 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 96.7 / 17.3 | 20 | 86.0 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.024 | 0.034 | 0.00 | 0.00 | 1.00 | 0.163 | 0.00 | 0.006 | 0.00 | 0.00 / 0.00 | 145.7 / 35.2 | 20 | 86.0 |

Control 2, planted head, seed c = r_p +1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 105.08 / 2.7e+17 / 1.2e+17 / 1.2e+17 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.64 / 0.64 / 0.83 | 1.00 / 1.00 / 1.00 | 59.22 / 1165.41 / 8.3e+16 / 8.3e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 1.00 / 1.00 / 1.00 | 2.13 / 122.60 / 1.9e+15 / 1.9e+15 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.04 | 106.64 / 3005.65 / 1.1e+04 / 1.1e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.00 | 58.97 / 763.96 / 2891.34 / 2934.98 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 2.09 / 12.46 / 166.74 / 170.67 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.00 | 457.68 / 5602.86 / 7184.72 / 7317.78 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 508.44 / 1139.08 / 1395.72 / 1405.70 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 18.21 / 55.76 / 114.52 / 117.05 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 12.30 / 2.7e+16 / 1.3e+16 / 1.3e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.64 / 0.64 / 0.72 | 1.00 / 1.00 / 1.00 | 10.25 / 37.42 / 9.5e+15 / 9.5e+15 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.84 / 7.49 / 2.1e+15 / 2.1e+15 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.31 | 10.62 / 496.86 / 2095.29 / 2156.75 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.11 | 10.29 / 33.72 / 1113.00 / 1113.69 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.17 | 1.81 / 6.80 / 305.23 / 307.43 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.01 / 0.04 / 0.61 | 0.01 / 0.04 / 0.61 | 0.01 / 0.04 / 0.61 | 0.01 / 0.03 / 0.04 | 247.58 / 4.4e+04 / 5.9e+04 / 5.9e+04 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.00 | 92.85 / 487.13 / 749.06 / 751.02 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 27.77 / 87.70 / 154.01 / 155.31 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 14.33 / 2.3e+16 / 1.1e+16 / 1.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.64 / 0.64 / 0.72 | 1.00 / 1.00 / 1.00 | 11.51 / 45.04 / 6.0e+15 / 6.0e+15 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.93 / 7.91 / 2.0e+15 / 2.0e+15 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.17 | 11.90 / 374.82 / 1091.70 / 1101.51 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 11.61 / 32.59 / 713.25 / 726.77 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1.91 / 7.29 / 206.10 / 214.30 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.00 | 169.40 / 5793.13 / 7286.57 / 7430.94 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 83.45 / 519.50 / 622.68 / 633.79 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 28.06 / 74.93 / 120.32 / 122.16 | 0 | 0 / 0 |

Control 2, planted head, seed c = r_p -1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 1.00 | 0.00 | 2.0e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 116.3 / 14.3 | 0 | 91.7 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.069 | 0.086 | 0.00 | 0.00 | 1.00 | 0.015 | 0.00 | 5.1e-04 | 0.00 | 1.00 / 1.00 | 160.3 / 40.2 | 0 | 91.7 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.335 | 0.334 | 0.00 | 0.00 | 1.00 | 0.097 | 0.00 | 0.023 | 0.00 | 1.00 / 1.00 | 214.8 / 118.3 | 0 | 91.7 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.024 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 116.3 / 14.3 | 0 | 93.5 |
| post_loop/raw/live/own_field | two | 12.0 | 0.069 | 0.086 | 0.00 | 0.00 | 1.00 | 0.033 | 0.00 | 8.8e-04 | 0.00 | 0.00 / 0.00 | 160.8 / 40.0 | 0 | 93.5 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.349 | 0.339 | 0.00 | 0.00 | 1.00 | 0.102 | 0.00 | 0.032 | 0.00 | 0.00 / 0.00 | 214.3 / 118.2 | 0 | 93.5 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 80.6 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 80.6 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 80.6 |
| post_loop/normalised/live/own_field | one | 25.0 | 5.7e-04 | 8.4e-04 | 0.00 | 0.00 | 1.00 | 0.054 | 0.00 | 5.9e-04 | 0.00 | 0.00 / 0.00 | 33.0 / 1.3 | 0 | 108.1 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.096 | 0.00 | 4.8e-04 | 0.00 | 0.00 / 0.00 | 66.7 / 8.3 | 0 | 108.1 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.022 | 0.047 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.012 | 0.00 | 0.00 / 0.00 | 136.3 / 32.8 | 0 | 108.1 |
| inside/raw/inert/edge | one | 25.0 | 0.053 | 0.035 | 0.00 | 1.00 | 0.00 | 2.0e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.7 | 0 | 105.7 |
| inside/raw/inert/edge | two | 12.0 | 0.106 | 0.118 | 0.00 | 0.00 | 1.00 | 0.126 | 0.00 | 0.004 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 105.7 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.370 | 0.360 | 0.00 | 0.00 | 1.00 | 0.138 | 0.00 | 0.043 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 105.7 |
| inside/raw/live/edge | one | 25.0 | 0.057 | 0.038 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 9.7 / 9.7 | 0 | 185.2 |
| inside/raw/live/edge | two | 12.0 | 0.105 | 0.117 | 0.00 | 0.00 | 1.00 | 0.126 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 185.2 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.370 | 0.360 | 0.00 | 0.00 | 1.00 | 0.141 | 0.00 | 0.049 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 185.2 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 96.3 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 96.3 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 96.3 |
| inside/normalised/live/edge | one | 25.0 | 0.004 | 0.005 | 0.00 | 0.00 | 1.00 | 0.008 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 9.7 / 6.3 | 1 | 183.1 |
| inside/normalised/live/edge | two | 12.0 | 0.007 | 0.007 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 10.7 / 7.3 | 1 | 183.1 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.028 | 0.054 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.015 | 0.00 | 0.00 / 0.00 | 11.0 / 9.0 | 1 | 183.1 |
| inside/raw/inert/node | one | 25.0 | 0.047 | 0.031 | 0.00 | 1.00 | 0.00 | 3.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 131.7 / 41.3 | 0 | 88.0 |
| inside/raw/inert/node | two | 12.0 | 0.088 | 0.102 | 0.00 | 0.00 | 1.00 | 0.128 | 0.00 | 0.004 | 0.00 | 1.00 / 1.00 | 180.2 / 59.0 | 0 | 88.0 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.366 | 0.360 | 0.00 | 0.00 | 1.00 | 0.178 | 0.00 | 0.042 | 0.00 | 1.00 / 1.00 | 217.0 / 116.7 | 0 | 88.0 |
| inside/raw/live/node | one | 25.0 | 0.052 | 0.035 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 132.0 / 41.0 | 0 | 77.5 |
| inside/raw/live/node | two | 12.0 | 0.087 | 0.102 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 179.2 / 58.7 | 0 | 77.5 |
| inside/raw/live/node | three_or_more | 10.0 | 0.380 | 0.361 | 0.00 | 0.00 | 1.00 | 0.178 | 0.00 | 0.048 | 0.00 | 0.00 / 0.00 | 216.5 / 118.0 | 0 | 77.5 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 23.2 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 23.2 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 23.2 |
| inside/normalised/live/node | one | 25.0 | 0.004 | 0.005 | 0.00 | 0.00 | 1.00 | 0.034 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 61.3 / 9.0 | 1 | 112.6 |
| inside/normalised/live/node | two | 12.0 | 0.008 | 0.012 | 0.00 | 0.00 | 1.00 | 0.099 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 105.5 / 19.3 | 1 | 112.6 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.030 | 0.056 | 0.00 | 0.00 | 1.00 | 0.162 | 0.00 | 0.017 | 0.00 | 0.00 / 0.00 | 158.3 / 41.5 | 1 | 112.6 |

Control 2, planted head, seed c = r_p -1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 105.24 / 2.2e+17 / 1.3e+17 / 1.3e+17 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.39 | 0.64 / 0.64 / 0.86 | 1.00 / 1.00 / 1.00 | 53.99 / 1107.86 / 7.3e+16 / 7.3e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.20 | 0.00 / 0.00 / 0.20 | 0.00 / 0.00 / 0.20 | 1.00 / 1.00 / 1.00 | 1.44 / 62.56 / 1.5e+15 / 1.5e+15 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.04 | 107.86 / 1386.30 / 3.8e+04 / 3.9e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.08 | 53.92 / 725.78 / 4436.71 / 4443.99 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.10 | 1.37 / 29.66 / 494.49 / 496.62 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.00 | 961.80 / 1.4e+04 / 2.5e+04 / 2.6e+04 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 703.66 / 1756.59 / 2186.22 / 2191.42 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 34.55 / 187.16 / 275.68 / 286.04 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 12.37 / 3.0e+16 / 1.3e+16 / 1.3e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.64 / 0.64 / 0.67 | 1.00 / 1.00 / 1.00 | 11.74 / 36.66 / 9.7e+15 / 9.7e+15 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.32 / 4.78 / 1.1e+15 / 1.1e+15 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.32 | 10.84 / 545.21 / 2273.26 / 2277.96 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.19 | 11.81 / 29.50 / 1279.41 / 1284.21 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.30 | 1.32 / 5.04 / 370.83 / 376.35 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.51 | 0.00 / 0.00 / 0.51 | 0.00 / 0.00 / 0.51 | 0.00 / 0.00 / 0.00 | 133.93 / 1.3e+04 / 1.7e+04 / 1.7e+04 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 71.12 / 686.30 / 903.69 / 904.70 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 24.38 / 123.65 / 209.11 / 209.61 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 14.37 / 2.3e+16 / 1.1e+16 / 1.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.64 / 0.64 / 0.67 | 1.00 / 1.00 / 1.00 | 14.74 / 39.31 / 8.2e+15 / 8.2e+15 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.31 / 4.85 / 1.2e+15 / 1.2e+15 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.23 | 11.64 / 351.64 / 2966.04 / 3072.70 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.19 | 14.84 / 30.11 / 1226.58 / 1241.83 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.27 | 1.28 / 4.95 / 348.49 / 357.14 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.00 | 126.29 / 2198.87 / 2660.69 / 2731.36 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 61.64 / 401.66 / 501.17 / 515.43 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 23.00 / 95.71 / 121.54 / 123.76 | 0 | 0 / 0 |

## Control 3: planted recovery, null world and M4 (fits by code `185088ff` and `4b3b3806`, run 7 December 2026)

**The runs.** Both ran on 7 December 2026 (see "Code and runs"):

- 115 fits from `185088ff`: every world A and B clean fit that had finished by 22:09 UTC;
- the other 209 fits from `4b3b3806`, every world B fit among them, started at 22:12:26 UTC and taking 3,277.5 s
  (four processes).

**The fits.** 324 fits in all, 3 world seeds x 12 arms x 9 fits:

- world A with Bernoulli labels and with the planted probabilities ("expected labels"), each with the head gate fixed
  and free;
- world B with Bernoulli labels and with expected labels, each with edge gates off and on;
- world B clean, with Bernoulli labels.

**Where the tables come from.** The raw output is `control3.json`, written by the run of `4b3b3806` from
`control3.parts/`, with each fit's commit in its `code_version`. The tables are
`PYTHONPATH=. python experiments/ph_optimum_planted_controls.py summarise control3.json`, run at `4b3b3806`, and the M4
table is `review_checks/m4_table.py`. Each cell is the mean over the three world seeds of a per-world median, share or
correlation over the group's proteins or (protein, compartment) slots.

Columns of the world A tables:

- **side-of-rest accuracy**: the share of (protein, compartment) slots whose fitted centre is on the same side of that
  compartment's rest as the planted centre ("-" where every fit of the cell ended non-finite).
- **median abs offset planted / fitted**: the median over slots of |centre - compartment rest|.
- **median abs c - r_p planted / fitted**: the median over proteins of |centre - r_p|; it has no floor (finding 8).
- **centre offset correlation**: the correlation, over proteins, of the planted and the fitted c_p - r_p.
- **median abs width error, slope error, discount error**: |fitted - planted| of s_p, of the slope 2(c - r)/s^2 per
  slot, and of the static discount exp(-((r - c)/s)^2) per slot. **Slope correlation** is over slots.
- **training loss: start / end**: the mean Bernoulli cross-entropy over the labelled training perturbations, at the first
  step and at the end. An unsettled perturbation enters at its last iterate.
- **held-out loss**: the same loss on the held-out quarter of the perturbations, against the labels the fit used. It is
  given for the fitted model, the planted model, and the fitted model with every centre set to r_p (M4). All three are
  over every held-out perturbation.
- **held-out unsettled**: the most held-out perturbations, over the seeds, that did not settle within 400 steps under the
  fit, and with the centres at r_p.
- **training unsettled at the start / at the end**: the most training perturbations, over the seeds, that did not
  settle within 400 steps at the first step and at the end.
- **rejected steps**: the most steps, over the seeds, that were rejected because the loss was not finite.
- **non-finite fits**: fits that ended with a non-finite centre, width or held-out loss.
- **seconds**: the mean wall time of one fit on the loaded machine.

World B tables:

- **The drift tables** (one for Bernoulli labels, one for expected labels) give the median over slots of
  |fitted centre - that compartment's rest| (the planted value is 0 for every slot), and the median over proteins of
  |fitted c - r_p|.
  - Columns: edge gates off and on, and (Bernoulli only) B clean.
  - Beside them: world A's fitted and planted values on the same labels, with the head gate fixed.
- **The loss table** gives each world B fit's training loss at the start and the end, and its held-out loss beside the
  planted model's (finding 9).

Facts that bear on reading the tables (measured, not interpreted):

- **Every fit ended finite, and no step was rejected.** None of the 324 fits is non-finite and no step was rejected.
  Before the review, 14 of 216 fits had ended non-finite, all in inside/normalised/live/node with Bernoulli labels.
- **The kept fits compute the same at the branch head.** Three of the 115 fits kept from `185088ff` were run again at
  `4b3b3806` (world seed 0: A post_loop/raw/inert Bernoulli with the head gate fixed, A inside/raw/inert/node on expected
  labels with the head gate free, and B clean post_loop/normalised/live). Every centre, width, gain and loss came out
  identical (`review_checks/check_kept_fits_reproduce.py`).
- **In the normalised inert arms nothing moves the centres.** In all 81 of their fits, every fitted centre is within
  1e-15 of its start, r_p +/- 0.05.
  - An unmoved start reads, in world A, a side-of-rest accuracy of 0.45 / 0.71 / 0.76 and a median abs offset of
    0.050 / 0.717 / 0.719 (one / two / three or more), with |c - r_p| at 0.050 in every group.
  - The same values stand in every column of world B's drift tables for those arms.
  - On expected labels in world A (18 fits, head gate fixed and free), their training loss is the same at every step to
    1e-6. There the centres and widths change no output, and the fit starts at the planted gains, head and sensitivity,
    so it starts at the planted probabilities.
- **Unsettled perturbations occur only in the four live inside-the-solve arms.**
  - Training perturbations unsettled at the end, most in one fit: 11 of 176-180 in world A, 17 in world B
    (inside/raw/live/edge, Bernoulli labels, edge gates on) and 15 in B clean (inside/normalised/live/edge).
  - At some step of a fit, the most were 17 (A), 24 (B) and 15 (B clean).
  - Held-out perturbations unsettled under the fit, most in one fit: 3 (A), 7 (B) and 4 (B clean), of 58-60.
  - World B's fits start with up to 10 training perturbations unsettled; A's and B clean's with up to 3 and 4.
- **Some planted perturbations have no label.** In world A's two normalised live inside arms, some perturbations do not
  settle under the planted parameters: 6 / 2 / 3 per world seed (edge) and 6 / 6 / 5 (node). They have no label and are
  left out of training and held-out alike, so there the held-out set is 58 to 60 and the training set 176 to 178. No
  other arm or world has any.
- **20 fits end with a training loss above their first step's** (by more than 1e-6). All are in the normalised live
  inside arms with the head gate fixed:
  - inside/normalised/live/edge, 15: world A Bernoulli 3 of 3; B Bernoulli with edge gates off 3 and on 3; B clean 3; B
    expected off 1 and on 2;
  - inside/normalised/live/node, 5: one each of A Bernoulli, B Bernoulli off and on, B expected on, and B clean.
  - The largest rise is 0.054 (B clean, world seed 2, edge: 0.6185 to 0.6722). The loss rises in jumps between logged
    steps (every 30 steps), and in most of the 20 it stays near the raised level to the end.
  - A fit reports its parameters at the last step, not its best.
  - The most training perturbations unsettled at some step has a median of 11 in these 20 fits, against 5 in the other
    34 fits of the same two arms.
- **With the head gate free and Bernoulli labels (world A), every arm's fit runs below the planted model on training and
  above it on held-out.**
  - The training loss falls to 0.520-0.586 (means over the seeds).
  - The held-out loss rises to 0.702-0.764, against the planted model's 0.617-0.632 on the same held-out set. It is
    above the planted model's in all 36 fits.
  - The share of head gate logits above -3 rises to 0.26-0.39, against 0.049-0.050 in the planted head.
- **With the head gate free on expected labels (world A)**, the fitted held-out loss is the planted model's to within
  0.0001 in every fit, and the share of gate logits above -3 is 0.049-0.060.
- **World B, edge gates on against off** (36 (world seed, arm) pairs for each kind of label, from `control3.json`):
  - On Bernoulli labels, turning the gates on lowered the training loss in all 36 (median by 0.029) and raised the
    held-out loss in 34 (median by 0.018). The held-out loss is above the planted model's in 35 with the gates on and in
    24 with them off.
  - On expected labels, the gates lowered the training loss in 33 (median by 0.002) and raised the held-out loss in 6
    (median change -0.0017). The held-out loss is above the planted model's in all 36 either way.
  - For comparison, on Bernoulli labels the held-out loss is above the planted model's in 22 of world A's 36 fits with
    the head gate fixed, and in 23 of B clean's 36.
- **In world B's raw inert inside arms with edge gates on, the one-compartment centres end at r_p.** On Bernoulli
  labels the group's median |c - r_p| is 6.7e-06 (edge) and 3.6e-07 (node), against 0.147 and 0.814 with the gates off.
  On expected labels it is 0.269 and 0.125. For such a protein the raw static weight, exp(-((r - c)/s)^2), is largest at
  c = r_p.
- **Wall time per arm** (27 fits each, four processes):
  - The 115 kept fits ran beside control 2 at a load near 18. The rest ran after control 2 ended, at a lower load that
    was not recorded.
  - Post-loop arms: 2.3-2.6 min in all (5.1-5.9 s per fit on average).
  - Inside inert arms: 1.9-4.1 min (4.3-9.0 s; the longest single fit 33 s).
  - Inside live arms: raw node 69 min, normalised node 77 min, raw edge 98 min, normalised edge 147 min (153 to 326 s
    per fit on average; the longest single fit 859 s).

M4 ablation, world A: held-out loss with every centre set to r_p minus the fitted model's held-out loss (mean over the
three world seeds, [smallest, largest]); positive means setting the centres to rest raised the held-out loss. Both losses
are over every held-out perturbation (finding 4). From `control3.json`'s `held_out_loss_change_centres_at_rest`, by
`review_checks/m4_table.py`. The fourth column is new in the review (finding 7). Before the review, the six Bernoulli fits
of inside/normalised/live/node ended non-finite and this table had no value for them.

| arm | Bernoulli, head gate fixed | Bernoulli, head gate free | expected labels, head gate fixed | expected labels, head gate free |
|---|---|---|---|---|
| post_loop/raw/inert/own_field | -0.0012 [-0.0051, +0.0023] | -0.0040 [-0.0055, -0.0010] | +0.0016 [+0.0013, +0.0021] | +0.0007 [+0.0005, +0.0010] |
| post_loop/raw/live/own_field | +0.0009 [-0.0010, +0.0026] | +0.0082 [-0.0002, +0.0156] | +0.0018 [+0.0013, +0.0021] | +0.0010 [+0.0007, +0.0012] |
| post_loop/normalised/inert/own_field | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| post_loop/normalised/live/own_field | -0.0188 [-0.0375, +0.0079] | -0.0335 [-0.0565, -0.0097] | +0.0002 [+0.0001, +0.0003] | +0.0002 [+0.0001, +0.0003] |
| inside/raw/inert/edge | +0.0014 [-0.0015, +0.0033] | +0.0101 [+0.0039, +0.0185] | +0.0019 [+0.0016, +0.0022] | +0.0008 [+0.0005, +0.0011] |
| inside/raw/live/edge | -0.0004 [-0.0029, +0.0031] | +0.0169 [+0.0071, +0.0271] | +0.0020 [+0.0017, +0.0022] | +0.0008 [+0.0006, +0.0010] |
| inside/normalised/inert/edge | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| inside/normalised/live/edge | -0.0318 [-0.0409, -0.0243] | -0.0175 [-0.0347, -0.0050] | +0.0002 [+0.0001, +0.0004] | +0.0002 [+0.0000, +0.0004] |
| inside/raw/inert/node | +0.0006 [-0.0015, +0.0017] | -0.0001 [-0.0012, +0.0012] | +0.0019 [+0.0017, +0.0022] | +0.0008 [+0.0005, +0.0011] |
| inside/raw/live/node | -0.0008 [-0.0026, +0.0001] | +0.0023 [-0.0016, +0.0060] | +0.0019 [+0.0018, +0.0021] | +0.0008 [+0.0006, +0.0011] |
| inside/normalised/inert/node | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| inside/normalised/live/node | -0.0003 [-0.0019, +0.0016] | -0.0023 [-0.0098, +0.0015] | +0.0001 [+0.0001, +0.0002] | +0.0002 [+0.0000, +0.0006] |

<!-- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/control3.json: code 4b3b3806, run 2026-12-07 22:12:28 UTC -->

Control 3, world A, bernoulli labels, head gate fixed (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | median abs c - r_p planted / fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | training loss: start / end | held-out loss: fitted | planted | centres set to rest (M4) | held-out unsettled under the fit / with centres at r_p (most) | training unsettled at the start / at the end (most) | rejected steps (most) | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.56 | 0.865 | 1.010 | 0.865 / 1.010 | 0.11 | 0.501 | 2.206 | 0.01 | 0.335 | 0.6338 / 0.6240 | 0.6318 | 0.6298 | 0.6305 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.6 |
| post_loop/raw/inert/own_field | two | 0.68 | 1.034 | 1.212 | 1.072 / 1.122 | -0.05 | 0.685 | 2.292 | 0.10 | 0.428 | 0.6338 / 0.6240 | 0.6318 | 0.6298 | 0.6305 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.6 |
| post_loop/raw/inert/own_field | three_or_more | 0.79 | 1.054 | 1.134 | 0.870 / 0.923 | 0.29 | 0.430 | 1.460 | 0.50 | 0.220 | 0.6338 / 0.6240 | 0.6318 | 0.6298 | 0.6305 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.6 |
| post_loop/raw/live/own_field | one | 0.49 | 0.865 | 1.116 | 0.865 / 1.116 | 0.08 | 0.886 | 2.704 | -0.03 | 0.355 | 0.6345 / 0.6239 | 0.6318 | 0.6314 | 0.6327 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/live/own_field | two | 0.72 | 1.034 | 1.233 | 1.072 / 0.805 | 0.15 | 0.659 | 2.619 | 0.25 | 0.359 | 0.6345 / 0.6239 | 0.6318 | 0.6314 | 0.6327 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/live/own_field | three_or_more | 0.77 | 1.054 | 1.105 | 0.870 / 0.961 | 0.28 | 0.527 | 1.609 | 0.47 | 0.236 | 0.6345 / 0.6239 | 0.6318 | 0.6314 | 0.6327 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/normalised/live/own_field | one | 0.55 | 0.865 | 2.671 | 0.865 / 2.671 | 0.15 | 0.992 | 9.398 | 0.07 | 0.689 | 0.6210 / 0.6066 | 0.6399 | 0.6181 | 0.6211 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.5 |
| post_loop/normalised/live/own_field | two | 0.53 | 1.034 | 3.823 | 1.072 / 3.728 | -0.04 | 0.738 | 9.493 | 0.13 | 0.528 | 0.6210 / 0.6066 | 0.6399 | 0.6181 | 0.6211 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.5 |
| post_loop/normalised/live/own_field | three_or_more | 0.52 | 1.054 | 2.559 | 0.870 / 2.451 | -0.15 | 0.713 | 5.822 | 0.09 | 0.510 | 0.6210 / 0.6066 | 0.6399 | 0.6181 | 0.6211 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.5 |
| inside/raw/inert/edge | one | 0.49 | 0.865 | 0.730 | 0.865 / 0.730 | -0.03 | 0.661 | 1.644 | -0.07 | 0.388 | 0.6356 / 0.6232 | 0.6318 | 0.6314 | 0.6331 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.1 |
| inside/raw/inert/edge | two | 0.64 | 1.034 | 0.977 | 1.072 / 0.720 | 0.03 | 0.766 | 1.494 | 0.24 | 0.350 | 0.6356 / 0.6232 | 0.6318 | 0.6314 | 0.6331 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.1 |
| inside/raw/inert/edge | three_or_more | 0.72 | 1.054 | 1.033 | 0.870 / 0.758 | 0.29 | 0.486 | 1.899 | 0.47 | 0.270 | 0.6356 / 0.6232 | 0.6318 | 0.6314 | 0.6331 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.1 |
| inside/raw/live/edge | one | 0.47 | 0.865 | 0.699 | 0.865 / 0.699 | -0.03 | 0.902 | 2.075 | 0.05 | 0.359 | 0.6356 / 0.6229 | 0.6333 | 0.6321 | 0.6329 | 1 / 0 | 0 / 3 | 0 | 0 of 3 | 276.3 |
| inside/raw/live/edge | two | 0.74 | 1.034 | 0.928 | 1.072 / 0.710 | 0.10 | 0.810 | 1.678 | 0.28 | 0.353 | 0.6356 / 0.6229 | 0.6333 | 0.6321 | 0.6329 | 1 / 0 | 0 / 3 | 0 | 0 of 3 | 276.3 |
| inside/raw/live/edge | three_or_more | 0.74 | 1.054 | 1.089 | 0.870 / 0.842 | 0.33 | 0.579 | 1.826 | 0.47 | 0.244 | 0.6356 / 0.6229 | 0.6333 | 0.6321 | 0.6329 | 1 / 0 | 0 / 3 | 0 | 0 of 3 | 276.3 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 9.2 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 9.2 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 9.2 |
| inside/normalised/live/edge | one | 0.51 | 0.865 | 1.888 | 0.865 / 1.888 | -0.04 | 0.830 | 4.465 | -0.05 | 0.425 | 0.6198 / 0.6381 | 0.6488 | 0.6177 | 0.6169 | 3 / 1 | 3 / 11 | 0 | 0 of 3 | 474.6 |
| inside/normalised/live/edge | two | 0.51 | 1.034 | 2.965 | 1.072 / 2.862 | -0.20 | 0.709 | 6.983 | -0.12 | 0.466 | 0.6198 / 0.6381 | 0.6488 | 0.6177 | 0.6169 | 3 / 1 | 3 / 11 | 0 | 0 of 3 | 474.6 |
| inside/normalised/live/edge | three_or_more | 0.64 | 1.054 | 2.762 | 0.870 / 2.686 | 0.14 | 0.660 | 5.795 | 0.07 | 0.422 | 0.6198 / 0.6381 | 0.6488 | 0.6177 | 0.6169 | 3 / 1 | 3 / 11 | 0 | 0 of 3 | 474.6 |
| inside/raw/inert/node | one | 0.52 | 0.865 | 0.997 | 0.865 / 0.997 | -0.09 | 0.737 | 2.885 | -0.10 | 0.445 | 0.6352 / 0.6235 | 0.6322 | 0.6315 | 0.6328 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.4 |
| inside/raw/inert/node | two | 0.65 | 1.034 | 0.931 | 1.072 / 0.696 | 0.22 | 0.712 | 1.437 | 0.40 | 0.407 | 0.6352 / 0.6235 | 0.6322 | 0.6315 | 0.6328 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.4 |
| inside/raw/inert/node | three_or_more | 0.72 | 1.054 | 1.128 | 0.870 / 0.910 | 0.33 | 0.481 | 1.956 | 0.46 | 0.244 | 0.6352 / 0.6235 | 0.6322 | 0.6315 | 0.6328 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.4 |
| inside/raw/live/node | one | 0.44 | 0.865 | 0.850 | 0.865 / 0.850 | 0.04 | 0.868 | 2.467 | 0.09 | 0.416 | 0.6360 / 0.6238 | 0.6332 | 0.6322 | 0.6323 | 3 / 0 | 0 / 3 | 0 | 0 of 3 | 178.9 |
| inside/raw/live/node | two | 0.76 | 1.034 | 0.837 | 1.072 / 0.732 | 0.31 | 0.715 | 1.485 | 0.45 | 0.355 | 0.6360 / 0.6238 | 0.6332 | 0.6322 | 0.6323 | 3 / 0 | 0 / 3 | 0 | 0 of 3 | 178.9 |
| inside/raw/live/node | three_or_more | 0.75 | 1.054 | 1.122 | 0.870 / 0.934 | 0.35 | 0.553 | 1.737 | 0.45 | 0.222 | 0.6360 / 0.6238 | 0.6332 | 0.6322 | 0.6323 | 3 / 0 | 0 / 3 | 0 | 0 of 3 | 178.9 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.9 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.9 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0.6172 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.9 |
| inside/normalised/live/node | one | 0.44 | 0.865 | 1.038 | 0.865 / 1.038 | -0.07 | 0.658 | 2.034 | 0.06 | 0.315 | 0.6214 / 0.6232 | 0.6187 | 0.6194 | 0.6183 | 2 / 0 | 0 / 8 | 0 | 0 of 3 | 231.4 |
| inside/normalised/live/node | two | 0.69 | 1.034 | 1.090 | 1.072 / 0.966 | 0.12 | 0.487 | 1.869 | 0.28 | 0.397 | 0.6214 / 0.6232 | 0.6187 | 0.6194 | 0.6183 | 2 / 0 | 0 / 8 | 0 | 0 of 3 | 231.4 |
| inside/normalised/live/node | three_or_more | 0.72 | 1.054 | 0.922 | 0.870 / 0.759 | 0.20 | 0.497 | 1.092 | 0.50 | 0.290 | 0.6214 / 0.6232 | 0.6187 | 0.6194 | 0.6183 | 2 / 0 | 0 / 8 | 0 | 0 of 3 | 231.4 |

Control 3, world A, bernoulli labels, head gate free (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | median abs c - r_p planted / fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | training loss: start / end | held-out loss: fitted | planted | centres set to rest (M4) | held-out unsettled under the fit / with centres at r_p (most) | training unsettled at the start / at the end (most) | rejected steps (most) | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.57 | 0.865 | 0.580 | 0.865 / 0.580 | 0.05 | 0.575 | 1.833 | -0.05 | 0.334 | 0.6338 / 0.5550 | 0.7019 | 0.6298 | 0.6979 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/inert/own_field | two | 0.62 | 1.034 | 0.736 | 1.072 / 0.788 | 0.05 | 0.679 | 1.100 | 0.21 | 0.390 | 0.6338 / 0.5550 | 0.7019 | 0.6298 | 0.6979 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/inert/own_field | three_or_more | 0.79 | 1.054 | 0.963 | 0.870 / 0.889 | 0.41 | 0.494 | 1.000 | 0.59 | 0.264 | 0.6338 / 0.5550 | 0.7019 | 0.6298 | 0.6979 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/live/own_field | one | 0.52 | 0.865 | 1.053 | 0.865 / 1.053 | -0.06 | 0.923 | 2.914 | -0.03 | 0.475 | 0.6345 / 0.5547 | 0.7015 | 0.6314 | 0.7096 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.8 |
| post_loop/raw/live/own_field | two | 0.65 | 1.034 | 0.947 | 1.072 / 0.914 | 0.28 | 0.522 | 1.340 | 0.38 | 0.337 | 0.6345 / 0.5547 | 0.7015 | 0.6314 | 0.7096 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.8 |
| post_loop/raw/live/own_field | three_or_more | 0.79 | 1.054 | 0.930 | 0.870 / 0.836 | 0.42 | 0.628 | 1.208 | 0.51 | 0.213 | 0.6345 / 0.5547 | 0.7015 | 0.6314 | 0.7096 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.8 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.0 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.0 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.0 |
| post_loop/normalised/live/own_field | one | 0.55 | 0.865 | 2.618 | 0.865 / 2.618 | 0.05 | 0.965 | 8.131 | 0.06 | 0.720 | 0.6210 / 0.5204 | 0.7638 | 0.6181 | 0.7303 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.8 |
| post_loop/normalised/live/own_field | two | 0.50 | 1.034 | 3.438 | 1.072 / 3.390 | -0.14 | 0.795 | 8.838 | 0.03 | 0.646 | 0.6210 / 0.5204 | 0.7638 | 0.6181 | 0.7303 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.8 |
| post_loop/normalised/live/own_field | three_or_more | 0.53 | 1.054 | 2.521 | 0.870 / 2.431 | -0.04 | 0.734 | 5.923 | 0.20 | 0.527 | 0.6210 / 0.5204 | 0.7638 | 0.6181 | 0.7303 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.8 |
| inside/raw/inert/edge | one | 0.51 | 0.865 | 5.5e-05 | 0.865 / 5.5e-05 | 0.13 | 0.458 | 0.770 | 0.05 | 0.292 | 0.6356 / 0.5590 | 0.7036 | 0.6314 | 0.7137 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.6 |
| inside/raw/inert/edge | two | 0.62 | 1.034 | 0.612 | 1.072 / 0.698 | -0.09 | 0.541 | 1.302 | 0.21 | 0.406 | 0.6356 / 0.5590 | 0.7036 | 0.6314 | 0.7137 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.6 |
| inside/raw/inert/edge | three_or_more | 0.74 | 1.054 | 0.977 | 0.870 / 0.700 | 0.16 | 0.656 | 1.359 | 0.38 | 0.378 | 0.6356 / 0.5590 | 0.7036 | 0.6314 | 0.7137 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.6 |
| inside/raw/live/edge | one | 0.43 | 0.865 | 0.457 | 0.865 / 0.457 | 0.14 | 0.815 | 1.698 | 0.23 | 0.322 | 0.6356 / 0.5588 | 0.7062 | 0.6321 | 0.7231 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 269.1 |
| inside/raw/live/edge | two | 0.64 | 1.034 | 0.748 | 1.072 / 0.457 | 0.08 | 0.621 | 1.345 | 0.29 | 0.345 | 0.6356 / 0.5588 | 0.7062 | 0.6321 | 0.7231 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 269.1 |
| inside/raw/live/edge | three_or_more | 0.72 | 1.054 | 1.115 | 0.870 / 0.804 | 0.25 | 0.688 | 1.563 | 0.43 | 0.310 | 0.6356 / 0.5588 | 0.7062 | 0.6321 | 0.7231 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 269.1 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 14.4 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 14.4 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 14.4 |
| inside/normalised/live/edge | one | 0.48 | 0.865 | 1.957 | 0.865 / 1.957 | -0.09 | 0.804 | 4.802 | -0.03 | 0.592 | 0.6198 / 0.5862 | 0.7267 | 0.6177 | 0.7092 | 2 / 1 | 3 / 11 | 0 | 0 of 3 | 488.9 |
| inside/normalised/live/edge | two | 0.53 | 1.034 | 3.446 | 1.072 / 3.453 | -0.10 | 0.738 | 11.460 | 0.03 | 0.515 | 0.6198 / 0.5862 | 0.7267 | 0.6177 | 0.7092 | 2 / 1 | 3 / 11 | 0 | 0 of 3 | 488.9 |
| inside/normalised/live/edge | three_or_more | 0.61 | 1.054 | 2.407 | 0.870 / 2.342 | 0.19 | 0.652 | 6.069 | 0.24 | 0.431 | 0.6198 / 0.5862 | 0.7267 | 0.6177 | 0.7092 | 2 / 1 | 3 / 11 | 0 | 0 of 3 | 488.9 |
| inside/raw/inert/node | one | 0.53 | 0.865 | 0.006 | 0.865 / 0.006 | 0.28 | 0.454 | 0.996 | 0.27 | 0.390 | 0.6352 / 0.5602 | 0.7046 | 0.6315 | 0.7045 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.7 |
| inside/raw/inert/node | two | 0.68 | 1.034 | 0.606 | 1.072 / 0.739 | 0.15 | 0.613 | 1.152 | 0.26 | 0.370 | 0.6352 / 0.5602 | 0.7046 | 0.6315 | 0.7045 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.7 |
| inside/raw/inert/node | three_or_more | 0.75 | 1.054 | 0.954 | 0.870 / 0.672 | 0.29 | 0.613 | 1.286 | 0.36 | 0.360 | 0.6352 / 0.5602 | 0.7046 | 0.6315 | 0.7045 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.7 |
| inside/raw/live/node | one | 0.41 | 0.865 | 0.305 | 0.865 / 0.305 | -0.11 | 0.832 | 1.390 | -0.01 | 0.315 | 0.6360 / 0.5602 | 0.7081 | 0.6322 | 0.7104 | 2 / 0 | 0 / 4 | 0 | 0 of 3 | 186.5 |
| inside/raw/live/node | two | 0.68 | 1.034 | 0.554 | 1.072 / 0.708 | 0.28 | 0.574 | 1.478 | 0.43 | 0.316 | 0.6360 / 0.5602 | 0.7081 | 0.6322 | 0.7104 | 2 / 0 | 0 / 4 | 0 | 0 of 3 | 186.5 |
| inside/raw/live/node | three_or_more | 0.73 | 1.054 | 1.056 | 0.870 / 0.772 | 0.32 | 0.626 | 1.399 | 0.43 | 0.328 | 0.6360 / 0.5602 | 0.7081 | 0.6322 | 0.7104 | 2 / 0 | 0 / 4 | 0 | 0 of 3 | 186.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.1 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.1 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6202 / 0.5426 | 0.7148 | 0.6174 | 0.7148 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.1 |
| inside/normalised/live/node | one | 0.45 | 0.865 | 0.854 | 0.865 / 0.854 | -0.02 | 0.641 | 1.531 | 0.07 | 0.240 | 0.6214 / 0.5555 | 0.7131 | 0.6194 | 0.7108 | 3 / 0 | 0 / 11 | 0 | 0 of 3 | 261.3 |
| inside/normalised/live/node | two | 0.68 | 1.034 | 0.964 | 1.072 / 0.910 | 0.04 | 0.428 | 1.319 | 0.35 | 0.315 | 0.6214 / 0.5555 | 0.7131 | 0.6194 | 0.7108 | 3 / 0 | 0 / 11 | 0 | 0 of 3 | 261.3 |
| inside/normalised/live/node | three_or_more | 0.77 | 1.054 | 0.830 | 0.870 / 0.610 | 0.20 | 0.406 | 0.983 | 0.59 | 0.270 | 0.6214 / 0.5555 | 0.7131 | 0.6194 | 0.7108 | 3 / 0 | 0 / 11 | 0 | 0 of 3 | 261.3 |

Control 3, world A, expected labels, head gate fixed (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | median abs c - r_p planted / fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | training loss: start / end | held-out loss: fitted | planted | centres set to rest (M4) | held-out unsettled under the fit / with centres at r_p (most) | training unsettled at the start / at the end (most) | rejected steps (most) | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.49 | 0.865 | 0.536 | 0.865 / 0.536 | -0.09 | 0.491 | 0.556 | -0.11 | 0.100 | 0.6355 / 0.6318 | 0.6322 | 0.6322 | 0.6339 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.3 |
| post_loop/raw/inert/own_field | two | 0.72 | 1.034 | 0.838 | 1.072 / 0.536 | 0.39 | 0.431 | 0.633 | 0.52 | 0.174 | 0.6355 / 0.6318 | 0.6322 | 0.6322 | 0.6339 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.3 |
| post_loop/raw/inert/own_field | three_or_more | 0.86 | 1.054 | 0.957 | 0.870 / 0.791 | 0.63 | 0.215 | 0.287 | 0.87 | 0.045 | 0.6355 / 0.6318 | 0.6322 | 0.6322 | 0.6339 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.3 |
| post_loop/raw/live/own_field | one | 0.53 | 0.865 | 0.649 | 0.865 / 0.649 | 0.07 | 0.433 | 0.721 | 0.19 | 0.146 | 0.6356 / 0.6320 | 0.6329 | 0.6329 | 0.6347 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.9 |
| post_loop/raw/live/own_field | two | 0.79 | 1.034 | 0.898 | 1.072 / 0.585 | 0.42 | 0.488 | 0.760 | 0.57 | 0.174 | 0.6356 / 0.6320 | 0.6329 | 0.6329 | 0.6347 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.9 |
| post_loop/raw/live/own_field | three_or_more | 0.88 | 1.054 | 0.979 | 0.870 / 0.776 | 0.54 | 0.239 | 0.310 | 0.72 | 0.071 | 0.6356 / 0.6320 | 0.6329 | 0.6329 | 0.6347 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.1 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.1 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.1 |
| post_loop/normalised/live/own_field | one | 0.75 | 0.865 | 0.442 | 0.865 / 0.442 | 0.58 | 0.436 | 0.436 | 0.48 | 0.163 | 0.6190 / 0.6188 | 0.6219 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.7 |
| post_loop/normalised/live/own_field | two | 0.88 | 1.034 | 1.087 | 1.072 / 0.678 | 0.43 | 0.280 | 0.384 | 0.65 | 0.162 | 0.6190 / 0.6188 | 0.6219 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.7 |
| post_loop/normalised/live/own_field | three_or_more | 0.91 | 1.054 | 1.106 | 0.870 / 0.990 | 0.87 | 0.209 | 0.239 | 0.89 | 0.079 | 0.6190 / 0.6188 | 0.6219 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.7 |
| inside/raw/inert/edge | one | 0.47 | 0.865 | 0.646 | 0.865 / 0.646 | -0.08 | 0.409 | 0.587 | -0.27 | 0.030 | 0.6371 / 0.6327 | 0.6328 | 0.6328 | 0.6347 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.7 |
| inside/raw/inert/edge | two | 0.82 | 1.034 | 0.894 | 1.072 / 0.671 | 0.75 | 0.383 | 0.281 | 0.74 | 0.045 | 0.6371 / 0.6327 | 0.6328 | 0.6328 | 0.6347 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.7 |
| inside/raw/inert/edge | three_or_more | 0.91 | 1.054 | 0.993 | 0.870 / 0.853 | 0.75 | 0.155 | 0.182 | 0.91 | 0.034 | 0.6371 / 0.6327 | 0.6328 | 0.6328 | 0.6347 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.7 |
| inside/raw/live/edge | one | 0.57 | 0.865 | 0.620 | 0.865 / 0.620 | 0.25 | 0.434 | 0.335 | 0.14 | 0.040 | 0.6371 / 0.6327 | 0.6329 | 0.6329 | 0.6349 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 187.5 |
| inside/raw/live/edge | two | 0.81 | 1.034 | 0.919 | 1.072 / 0.730 | 0.69 | 0.362 | 0.331 | 0.69 | 0.050 | 0.6371 / 0.6327 | 0.6329 | 0.6329 | 0.6349 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 187.5 |
| inside/raw/live/edge | three_or_more | 0.91 | 1.054 | 0.985 | 0.870 / 0.819 | 0.76 | 0.162 | 0.174 | 0.91 | 0.034 | 0.6371 / 0.6327 | 0.6329 | 0.6329 | 0.6349 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 187.5 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 15.2 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 15.2 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 15.2 |
| inside/normalised/live/edge | one | 0.81 | 0.865 | 0.658 | 0.865 / 0.658 | 0.57 | 0.429 | 0.265 | 0.66 | 0.147 | 0.6194 / 0.6192 | 0.6216 | 0.6216 | 0.6218 | 1 / 1 | 3 / 3 | 0 | 0 of 3 | 245.1 |
| inside/normalised/live/edge | two | 0.88 | 1.034 | 1.092 | 1.072 / 0.978 | 0.70 | 0.244 | 0.444 | 0.85 | 0.133 | 0.6194 / 0.6192 | 0.6216 | 0.6216 | 0.6218 | 1 / 1 | 3 / 3 | 0 | 0 of 3 | 245.1 |
| inside/normalised/live/edge | three_or_more | 0.88 | 1.054 | 1.061 | 0.870 / 0.619 | 0.72 | 0.155 | 0.300 | 0.89 | 0.087 | 0.6194 / 0.6192 | 0.6216 | 0.6216 | 0.6218 | 1 / 1 | 3 / 3 | 0 | 0 of 3 | 245.1 |
| inside/raw/inert/node | one | 0.45 | 0.865 | 0.659 | 0.865 / 0.659 | -0.03 | 0.372 | 0.583 | -0.27 | 0.050 | 0.6371 / 0.6328 | 0.6328 | 0.6328 | 0.6346 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| inside/raw/inert/node | two | 0.79 | 1.034 | 0.934 | 1.072 / 0.656 | 0.70 | 0.358 | 0.366 | 0.71 | 0.066 | 0.6371 / 0.6328 | 0.6328 | 0.6328 | 0.6346 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| inside/raw/inert/node | three_or_more | 0.91 | 1.054 | 0.985 | 0.870 / 0.809 | 0.75 | 0.197 | 0.204 | 0.90 | 0.042 | 0.6371 / 0.6328 | 0.6328 | 0.6328 | 0.6346 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| inside/raw/live/node | one | 0.55 | 0.865 | 0.578 | 0.865 / 0.578 | 0.20 | 0.424 | 0.467 | 0.07 | 0.061 | 0.6371 / 0.6328 | 0.6329 | 0.6329 | 0.6348 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 89.1 |
| inside/raw/live/node | two | 0.79 | 1.034 | 0.913 | 1.072 / 0.686 | 0.67 | 0.399 | 0.351 | 0.70 | 0.063 | 0.6371 / 0.6328 | 0.6329 | 0.6329 | 0.6348 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 89.1 |
| inside/raw/live/node | three_or_more | 0.91 | 1.054 | 0.983 | 0.870 / 0.789 | 0.75 | 0.189 | 0.210 | 0.90 | 0.043 | 0.6371 / 0.6328 | 0.6329 | 0.6329 | 0.6348 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 89.1 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.0 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.0 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.0 |
| inside/normalised/live/node | one | 0.75 | 0.865 | 0.616 | 0.865 / 0.616 | 0.51 | 0.479 | 0.437 | 0.51 | 0.153 | 0.6209 / 0.6208 | 0.6220 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 120.6 |
| inside/normalised/live/node | two | 0.85 | 1.034 | 1.020 | 1.072 / 0.773 | 0.68 | 0.254 | 0.247 | 0.80 | 0.113 | 0.6209 / 0.6208 | 0.6220 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 120.6 |
| inside/normalised/live/node | three_or_more | 0.91 | 1.054 | 1.060 | 0.870 / 0.870 | 0.80 | 0.195 | 0.288 | 0.91 | 0.096 | 0.6209 / 0.6208 | 0.6220 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 120.6 |

Control 3, world A, expected labels, head gate free (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | median abs c - r_p planted / fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | training loss: start / end | held-out loss: fitted | planted | centres set to rest (M4) | held-out unsettled under the fit / with centres at r_p (most) | training unsettled at the start / at the end (most) | rejected steps (most) | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.48 | 0.865 | 0.218 | 0.865 / 0.218 | 0.07 | 0.446 | 0.626 | -0.01 | 0.200 | 0.6355 / 0.6318 | 0.6322 | 0.6322 | 0.6329 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/raw/inert/own_field | two | 0.65 | 1.034 | 0.768 | 1.072 / 0.383 | 0.17 | 0.419 | 0.855 | 0.49 | 0.270 | 0.6355 / 0.6318 | 0.6322 | 0.6322 | 0.6329 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/raw/inert/own_field | three_or_more | 0.88 | 1.054 | 0.893 | 0.870 / 0.472 | 0.73 | 0.245 | 0.433 | 0.82 | 0.123 | 0.6355 / 0.6318 | 0.6322 | 0.6322 | 0.6329 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/raw/live/own_field | one | 0.53 | 0.865 | 0.351 | 0.865 / 0.351 | 0.10 | 0.463 | 0.634 | -0.06 | 0.194 | 0.6356 / 0.6320 | 0.6329 | 0.6329 | 0.6339 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/live/own_field | two | 0.72 | 1.034 | 0.794 | 1.072 / 0.366 | 0.36 | 0.394 | 0.828 | 0.57 | 0.276 | 0.6356 / 0.6320 | 0.6329 | 0.6329 | 0.6339 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/raw/live/own_field | three_or_more | 0.91 | 1.054 | 0.905 | 0.870 / 0.613 | 0.76 | 0.251 | 0.405 | 0.84 | 0.109 | 0.6356 / 0.6320 | 0.6329 | 0.6329 | 0.6339 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.0 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.8 |
| post_loop/normalised/live/own_field | one | 0.68 | 0.865 | 0.344 | 0.865 / 0.344 | 0.42 | 0.468 | 0.548 | 0.33 | 0.196 | 0.6190 / 0.6188 | 0.6219 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/live/own_field | two | 0.89 | 1.034 | 1.030 | 1.072 / 0.558 | 0.57 | 0.291 | 0.469 | 0.69 | 0.146 | 0.6190 / 0.6188 | 0.6219 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/live/own_field | three_or_more | 0.92 | 1.054 | 0.970 | 0.870 / 0.744 | 0.83 | 0.185 | 0.323 | 0.85 | 0.087 | 0.6190 / 0.6188 | 0.6219 | 0.6219 | 0.6221 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 6.9 |
| inside/raw/inert/edge | one | 0.48 | 0.865 | 0.394 | 0.865 / 0.394 | 0.05 | 0.365 | 0.613 | 5.2e-04 | 0.163 | 0.6371 / 0.6327 | 0.6328 | 0.6328 | 0.6336 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.9 |
| inside/raw/inert/edge | two | 0.72 | 1.034 | 0.855 | 1.072 / 0.490 | 0.58 | 0.363 | 0.461 | 0.62 | 0.142 | 0.6371 / 0.6327 | 0.6328 | 0.6328 | 0.6336 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.9 |
| inside/raw/inert/edge | three_or_more | 0.91 | 1.054 | 0.816 | 0.870 / 0.576 | 0.79 | 0.256 | 0.343 | 0.85 | 0.107 | 0.6371 / 0.6327 | 0.6328 | 0.6328 | 0.6336 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.9 |
| inside/raw/live/edge | one | 0.55 | 0.865 | 0.424 | 0.865 / 0.424 | 0.25 | 0.377 | 0.469 | 0.31 | 0.141 | 0.6371 / 0.6327 | 0.6329 | 0.6329 | 0.6337 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 184.4 |
| inside/raw/live/edge | two | 0.72 | 1.034 | 0.862 | 1.072 / 0.481 | 0.54 | 0.373 | 0.446 | 0.60 | 0.143 | 0.6371 / 0.6327 | 0.6329 | 0.6329 | 0.6337 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 184.4 |
| inside/raw/live/edge | three_or_more | 0.92 | 1.054 | 0.818 | 0.870 / 0.559 | 0.82 | 0.252 | 0.310 | 0.87 | 0.103 | 0.6371 / 0.6327 | 0.6329 | 0.6329 | 0.6337 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 184.4 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 14.7 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 14.7 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 14.7 |
| inside/normalised/live/edge | one | 0.84 | 0.865 | 0.412 | 0.865 / 0.412 | 0.64 | 0.506 | 0.413 | 0.62 | 0.159 | 0.6194 / 0.6192 | 0.6216 | 0.6216 | 0.6218 | 1 / 1 | 3 / 3 | 0 | 0 of 3 | 260.9 |
| inside/normalised/live/edge | two | 0.96 | 1.034 | 0.955 | 1.072 / 0.668 | 0.85 | 0.428 | 0.263 | 0.82 | 0.115 | 0.6194 / 0.6192 | 0.6216 | 0.6216 | 0.6218 | 1 / 1 | 3 / 3 | 0 | 0 of 3 | 260.9 |
| inside/normalised/live/edge | three_or_more | 0.89 | 1.054 | 0.939 | 0.870 / 0.685 | 0.80 | 0.183 | 0.291 | 0.90 | 0.082 | 0.6194 / 0.6192 | 0.6216 | 0.6216 | 0.6218 | 1 / 1 | 3 / 3 | 0 | 0 of 3 | 260.9 |
| inside/raw/inert/node | one | 0.41 | 0.865 | 0.418 | 0.865 / 0.418 | -0.04 | 0.397 | 0.688 | -0.04 | 0.165 | 0.6371 / 0.6328 | 0.6328 | 0.6328 | 0.6335 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.4 |
| inside/raw/inert/node | two | 0.69 | 1.034 | 0.846 | 1.072 / 0.387 | 0.36 | 0.361 | 0.572 | 0.55 | 0.197 | 0.6371 / 0.6328 | 0.6328 | 0.6328 | 0.6335 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.4 |
| inside/raw/inert/node | three_or_more | 0.91 | 1.054 | 0.830 | 0.870 / 0.545 | 0.81 | 0.260 | 0.345 | 0.86 | 0.104 | 0.6371 / 0.6328 | 0.6328 | 0.6328 | 0.6335 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 7.4 |
| inside/raw/live/node | one | 0.60 | 0.865 | 0.402 | 0.865 / 0.402 | 0.35 | 0.406 | 0.486 | 0.37 | 0.169 | 0.6371 / 0.6328 | 0.6329 | 0.6329 | 0.6337 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 95.6 |
| inside/raw/live/node | two | 0.72 | 1.034 | 0.850 | 1.072 / 0.371 | 0.34 | 0.368 | 0.565 | 0.55 | 0.204 | 0.6371 / 0.6328 | 0.6329 | 0.6329 | 0.6337 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 95.6 |
| inside/raw/live/node | three_or_more | 0.92 | 1.054 | 0.834 | 0.870 / 0.537 | 0.85 | 0.257 | 0.308 | 0.87 | 0.104 | 0.6371 / 0.6328 | 0.6329 | 0.6329 | 0.6337 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 95.6 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | 0.865 / 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.0 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 1.072 / 0.050 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.0 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.870 / 0.050 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6189 / 0.6189 | 0.6216 | 0.6216 | 0.6216 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 5.0 |
| inside/normalised/live/node | one | 0.79 | 0.865 | 0.498 | 0.865 / 0.498 | 0.66 | 0.498 | 0.274 | 0.72 | 0.116 | 0.6209 / 0.6207 | 0.6219 | 0.6219 | 0.6222 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 120.2 |
| inside/normalised/live/node | two | 0.88 | 1.034 | 1.069 | 1.072 / 0.728 | 0.69 | 0.275 | 0.295 | 0.68 | 0.113 | 0.6209 / 0.6207 | 0.6219 | 0.6219 | 0.6222 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 120.2 |
| inside/normalised/live/node | three_or_more | 0.91 | 1.054 | 0.971 | 0.870 / 0.699 | 0.82 | 0.132 | 0.327 | 0.96 | 0.104 | 0.6209 / 0.6207 | 0.6219 | 0.6219 | 0.6222 | 0 / 0 | 0 / 0 | 0 | 0 of 3 | 120.2 |

Control 3, world B (null), bernoulli labels: median |fitted centre - compartment rest| over (protein, compartment) slots, and median |fitted c - r_p| over proteins (means over world seeds [0, 1, 2]); world A's fitted and planted values (bernoulli labels, head gate fixed) beside them

| arm | group | B off | B on | B clean | A fitted | A planted | median abs c - r_p: B off / B on / B clean | median abs c - r_p: A fitted / A planted | rejected steps (most: B off / B on / B clean) | non-finite fits (B off / B on / B clean) | seconds (B off / B on / B clean) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.732 | 1.349 | 0.979 | 1.010 | 0.865 | 0.732 / 1.349 / 0.979 | 1.010 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.6 / 4.6 / 5.7 |
| post_loop/raw/inert/own_field | two | 1.441 | 1.119 | 1.175 | 1.212 | 1.034 | 0.881 / 0.688 / 0.689 | 1.122 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.6 / 4.6 / 5.7 |
| post_loop/raw/inert/own_field | three_or_more | 1.095 | 1.074 | 1.005 | 1.134 | 1.054 | 0.811 / 0.607 / 0.785 | 0.923 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.6 / 4.6 / 5.7 |
| post_loop/raw/live/own_field | one | 0.946 | 1.180 | 0.933 | 1.116 | 0.865 | 0.946 / 1.180 / 0.933 | 1.116 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.1 / 4.3 / 7.1 |
| post_loop/raw/live/own_field | two | 1.271 | 1.119 | 1.085 | 1.233 | 1.034 | 0.740 / 0.888 / 0.740 | 0.805 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.1 / 4.3 / 7.1 |
| post_loop/raw/live/own_field | three_or_more | 1.083 | 1.116 | 1.020 | 1.105 | 1.054 | 0.772 / 0.755 / 0.752 | 0.961 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.1 / 4.3 / 7.1 |
| post_loop/normalised/inert/own_field | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0.050 / 0.050 / 0.050 | 0.050 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.1 / 4.0 / 5.9 |
| post_loop/normalised/inert/own_field | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0.050 / 0.050 / 0.050 | 0.050 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.1 / 4.0 / 5.9 |
| post_loop/normalised/inert/own_field | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0.050 / 0.050 / 0.050 | 0.050 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.1 / 4.0 / 5.9 |
| post_loop/normalised/live/own_field | one | 3.634 | 2.833 | 2.723 | 2.671 | 0.865 | 3.634 / 2.833 / 2.723 | 2.671 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.6 / 4.5 / 6.7 |
| post_loop/normalised/live/own_field | two | 3.748 | 3.219 | 3.797 | 3.823 | 1.034 | 4.113 / 3.186 / 3.703 | 3.728 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.6 / 4.5 / 6.7 |
| post_loop/normalised/live/own_field | three_or_more | 2.903 | 2.092 | 2.673 | 2.559 | 1.054 | 2.859 / 2.187 / 2.509 | 2.451 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.6 / 4.5 / 6.7 |
| inside/raw/inert/edge | one | 0.147 | 6.7e-06 | 0.390 | 0.730 | 0.865 | 0.147 / 6.7e-06 / 0.390 | 0.730 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 6.6 / 6.3 / 7.5 |
| inside/raw/inert/edge | two | 1.155 | 0.472 | 0.860 | 0.977 | 1.034 | 0.938 / 0.509 / 0.623 | 0.720 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 6.6 / 6.3 / 7.5 |
| inside/raw/inert/edge | three_or_more | 1.162 | 0.847 | 0.943 | 1.033 | 1.054 | 1.017 / 0.489 / 0.949 | 0.758 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 6.6 / 6.3 / 7.5 |
| inside/raw/live/edge | one | 0.702 | 0.359 | 0.571 | 0.699 | 0.865 | 0.702 / 0.359 / 0.571 | 0.699 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 210.4 / 222.5 / 256.7 |
| inside/raw/live/edge | two | 1.014 | 0.727 | 0.840 | 0.928 | 1.034 | 0.736 / 0.628 / 0.652 | 0.710 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 210.4 / 222.5 / 256.7 |
| inside/raw/live/edge | three_or_more | 1.095 | 0.925 | 0.942 | 1.089 | 1.054 | 0.851 / 0.322 / 0.885 | 0.842 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 210.4 / 222.5 / 256.7 |
| inside/normalised/inert/edge | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0.050 / 0.050 / 0.050 | 0.050 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.2 / 3.5 / 13.4 |
| inside/normalised/inert/edge | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0.050 / 0.050 / 0.050 | 0.050 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.2 / 3.5 / 13.4 |
| inside/normalised/inert/edge | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0.050 / 0.050 / 0.050 | 0.050 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 4.2 / 3.5 / 13.4 |
| inside/normalised/live/edge | one | 1.746 | 1.323 | 2.137 | 1.888 | 0.865 | 1.746 / 1.323 / 2.137 | 1.888 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 240.2 / 228.1 / 593.1 |
| inside/normalised/live/edge | two | 3.119 | 2.892 | 3.971 | 2.965 | 1.034 | 3.360 / 2.788 / 3.989 | 2.862 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 240.2 / 228.1 / 593.1 |
| inside/normalised/live/edge | three_or_more | 1.704 | 2.109 | 2.973 | 2.762 | 1.054 | 1.262 / 1.799 / 2.688 | 2.686 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 240.2 / 228.1 / 593.1 |
| inside/raw/inert/node | one | 0.814 | 3.6e-07 | 0.798 | 0.997 | 0.865 | 0.814 / 3.6e-07 / 0.798 | 0.997 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 2.6 / 2.8 / 7.2 |
| inside/raw/inert/node | two | 0.980 | 0.568 | 0.850 | 0.931 | 1.034 | 0.861 / 0.460 / 0.651 | 0.696 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 2.6 / 2.8 / 7.2 |
| inside/raw/inert/node | three_or_more | 0.992 | 0.814 | 1.038 | 1.128 | 1.054 | 0.931 / 0.482 / 0.929 | 0.910 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 2.6 / 2.8 / 7.2 |
| inside/raw/live/node | one | 0.799 | 0.423 | 0.791 | 0.850 | 0.865 | 0.799 / 0.423 / 0.791 | 0.850 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 142.3 / 157.5 / 238.7 |
| inside/raw/live/node | two | 0.926 | 0.729 | 0.855 | 0.837 | 1.034 | 0.749 / 0.704 / 0.636 | 0.732 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 142.3 / 157.5 / 238.7 |
| inside/raw/live/node | three_or_more | 1.034 | 0.898 | 0.999 | 1.122 | 1.054 | 0.861 / 0.588 / 0.931 | 0.934 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 142.3 / 157.5 / 238.7 |
| inside/normalised/inert/node | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0.050 / 0.050 / 0.050 | 0.050 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 2.7 / 2.7 / 5.3 |
| inside/normalised/inert/node | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0.050 / 0.050 / 0.050 | 0.050 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 2.7 / 2.7 / 5.3 |
| inside/normalised/inert/node | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0.050 / 0.050 / 0.050 | 0.050 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 2.7 / 2.7 / 5.3 |
| inside/normalised/live/node | one | 0.306 | 0.368 | 0.838 | 1.038 | 0.865 | 0.306 / 0.368 / 0.838 | 1.038 / 0.865 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 142.0 / 141.2 / 178.2 |
| inside/normalised/live/node | two | 0.753 | 0.770 | 1.168 | 1.090 | 1.034 | 0.210 / 0.275 / 1.071 | 0.966 / 1.072 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 142.0 / 141.2 / 178.2 |
| inside/normalised/live/node | three_or_more | 0.865 | 0.830 | 1.040 | 0.922 | 1.054 | 0.288 / 0.301 / 0.863 | 0.759 / 0.870 | 0 / 0 / 0 | 0 of 3 / 0 of 3 / 0 of 3 | 142.0 / 141.2 / 178.2 |

Control 3, world B (null), expected labels: median |fitted centre - compartment rest| over (protein, compartment) slots, and median |fitted c - r_p| over proteins (means over world seeds [0, 1, 2]); world A's fitted and planted values (expected labels, head gate fixed) beside them

| arm | group | B off | B on | A fitted | A planted | median abs c - r_p: B off / B on | median abs c - r_p: A fitted / A planted | rejected steps (most: B off / B on) | non-finite fits (B off / B on) | seconds (B off / B on) |
|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.388 | 0.305 | 0.536 | 0.865 | 0.388 / 0.305 | 0.536 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 4.4 / 4.8 |
| post_loop/raw/inert/own_field | two | 1.028 | 0.821 | 0.838 | 1.034 | 0.501 / 0.695 | 0.536 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 4.4 / 4.8 |
| post_loop/raw/inert/own_field | three_or_more | 1.207 | 0.877 | 0.957 | 1.054 | 0.744 / 0.454 | 0.791 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 4.4 / 4.8 |
| post_loop/raw/live/own_field | one | 0.561 | 0.382 | 0.649 | 0.865 | 0.561 / 0.382 | 0.649 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 4.9 / 4.5 |
| post_loop/raw/live/own_field | two | 1.078 | 0.836 | 0.898 | 1.034 | 0.484 / 0.682 | 0.585 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 4.9 / 4.5 |
| post_loop/raw/live/own_field | three_or_more | 1.154 | 0.971 | 0.979 | 1.054 | 0.844 / 0.522 | 0.776 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 4.9 / 4.5 |
| post_loop/normalised/inert/own_field | one | 0.050 | 0.050 | 0.050 | 0.865 | 0.050 / 0.050 | 0.050 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 3.8 / 4.4 |
| post_loop/normalised/inert/own_field | two | 0.717 | 0.717 | 0.717 | 1.034 | 0.050 / 0.050 | 0.050 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 3.8 / 4.4 |
| post_loop/normalised/inert/own_field | three_or_more | 0.719 | 0.719 | 0.719 | 1.054 | 0.050 / 0.050 | 0.050 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 3.8 / 4.4 |
| post_loop/normalised/live/own_field | one | 2.316 | 0.969 | 0.442 | 0.865 | 2.316 / 0.969 | 0.442 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 4.4 / 4.9 |
| post_loop/normalised/live/own_field | two | 2.232 | 1.925 | 1.087 | 1.034 | 2.374 / 1.463 | 0.678 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 4.4 / 4.9 |
| post_loop/normalised/live/own_field | three_or_more | 2.305 | 1.638 | 1.106 | 1.054 | 2.191 / 1.312 | 0.990 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 4.4 / 4.9 |
| inside/raw/inert/edge | one | 0.641 | 0.269 | 0.646 | 0.865 | 0.641 / 0.269 | 0.646 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 6.2 / 5.9 |
| inside/raw/inert/edge | two | 0.892 | 0.738 | 0.894 | 1.034 | 0.605 / 0.366 | 0.671 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 6.2 / 5.9 |
| inside/raw/inert/edge | three_or_more | 1.139 | 0.845 | 0.993 | 1.054 | 0.808 / 0.421 | 0.853 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 6.2 / 5.9 |
| inside/raw/live/edge | one | 0.433 | 0.337 | 0.620 | 0.865 | 0.433 / 0.337 | 0.620 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 190.6 / 168.6 |
| inside/raw/live/edge | two | 0.890 | 0.801 | 0.919 | 1.034 | 0.501 / 0.370 | 0.730 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 190.6 / 168.6 |
| inside/raw/live/edge | three_or_more | 1.084 | 0.817 | 0.985 | 1.054 | 0.834 / 0.487 | 0.819 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 190.6 / 168.6 |
| inside/normalised/inert/edge | one | 0.050 | 0.050 | 0.050 | 0.865 | 0.050 / 0.050 | 0.050 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 3.1 / 3.5 |
| inside/normalised/inert/edge | two | 0.717 | 0.717 | 0.717 | 1.034 | 0.050 / 0.050 | 0.050 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 3.1 / 3.5 |
| inside/normalised/inert/edge | three_or_more | 0.719 | 0.719 | 0.719 | 1.054 | 0.050 / 0.050 | 0.050 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 3.1 / 3.5 |
| inside/normalised/live/edge | one | 1.404 | 1.407 | 0.658 | 0.865 | 1.404 / 1.407 | 0.658 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 208.6 / 191.6 |
| inside/normalised/live/edge | two | 2.389 | 2.730 | 1.092 | 1.034 | 2.409 / 2.419 | 0.978 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 208.6 / 191.6 |
| inside/normalised/live/edge | three_or_more | 2.079 | 1.876 | 1.061 | 1.054 | 1.875 / 1.404 | 0.619 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 208.6 / 191.6 |
| inside/raw/inert/node | one | 0.674 | 0.125 | 0.659 | 0.865 | 0.674 / 0.125 | 0.659 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 2.6 / 3.0 |
| inside/raw/inert/node | two | 0.879 | 0.710 | 0.934 | 1.034 | 0.510 / 0.349 | 0.656 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 2.6 / 3.0 |
| inside/raw/inert/node | three_or_more | 1.027 | 0.806 | 0.985 | 1.054 | 0.675 / 0.367 | 0.809 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 2.6 / 3.0 |
| inside/raw/live/node | one | 0.549 | 0.387 | 0.578 | 0.865 | 0.549 / 0.387 | 0.578 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 141.4 / 146.3 |
| inside/raw/live/node | two | 0.823 | 0.772 | 0.913 | 1.034 | 0.547 / 0.553 | 0.686 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 141.4 / 146.3 |
| inside/raw/live/node | three_or_more | 1.059 | 0.850 | 0.983 | 1.054 | 0.718 / 0.497 | 0.789 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 141.4 / 146.3 |
| inside/normalised/inert/node | one | 0.050 | 0.050 | 0.050 | 0.865 | 0.050 / 0.050 | 0.050 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 2.7 / 2.9 |
| inside/normalised/inert/node | two | 0.717 | 0.717 | 0.717 | 1.034 | 0.050 / 0.050 | 0.050 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 2.7 / 2.9 |
| inside/normalised/inert/node | three_or_more | 0.719 | 0.719 | 0.719 | 1.054 | 0.050 / 0.050 | 0.050 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 2.7 / 2.9 |
| inside/normalised/live/node | one | 0.510 | 0.271 | 0.616 | 0.865 | 0.510 / 0.271 | 0.616 / 0.865 | 0 / 0 | 0 of 3 / 0 of 3 | 149.4 / 187.6 |
| inside/normalised/live/node | two | 0.876 | 0.863 | 1.020 | 1.034 | 0.609 / 0.306 | 0.773 / 1.072 | 0 / 0 | 0 of 3 / 0 of 3 | 149.4 / 187.6 |
| inside/normalised/live/node | three_or_more | 0.987 | 0.785 | 1.060 | 1.054 | 0.650 / 0.273 | 0.870 / 0.870 | 0 / 0 | 0 of 3 / 0 of 3 | 149.4 / 187.6 |

Control 3, world B: losses per fit (means over world seeds [0, 1, 2]; finite fits only)

| arm | world | labels | edge gates | training loss: start / end | held-out loss: fitted | planted | held-out unsettled under the fit (most) | training unsettled at the start / at the end (most) |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | B | bernoulli | off | 0.6355 / 0.6282 | 0.6367 | 0.6298 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | B | bernoulli | on | 0.6355 / 0.5970 | 0.6629 | 0.6298 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | B_clean | bernoulli | off | 0.6223 / 0.6147 | 0.6193 | 0.6174 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | B | expected | off | 0.6334 / 0.6299 | 0.6326 | 0.6301 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | B | expected | on | 0.6334 / 0.6280 | 0.6309 | 0.6301 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | B | bernoulli | off | 0.6365 / 0.6285 | 0.6388 | 0.6323 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | B | bernoulli | on | 0.6365 / 0.5976 | 0.6611 | 0.6323 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | B_clean | bernoulli | off | 0.6227 / 0.6142 | 0.6183 | 0.6188 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | B | expected | off | 0.6340 / 0.6304 | 0.6341 | 0.6314 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | B | expected | on | 0.6340 / 0.6284 | 0.6331 | 0.6314 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | B | bernoulli | off | 0.6354 / 0.6334 | 0.6315 | 0.6298 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | B | bernoulli | on | 0.6354 / 0.5985 | 0.6610 | 0.6298 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | B_clean | bernoulli | off | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | B | expected | off | 0.6322 / 0.6311 | 0.6334 | 0.6301 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | B | expected | on | 0.6322 / 0.6280 | 0.6309 | 0.6301 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | B | bernoulli | off | 0.6366 / 0.6215 | 0.6577 | 0.6323 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | B | bernoulli | on | 0.6366 / 0.5795 | 0.6808 | 0.6323 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | B_clean | bernoulli | off | 0.6205 / 0.6060 | 0.6392 | 0.6188 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | B | expected | off | 0.6331 / 0.6308 | 0.6382 | 0.6314 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | B | expected | on | 0.6331 / 0.6282 | 0.6349 | 0.6314 | 0 | 0 / 0 |
| inside/raw/inert/edge | B | bernoulli | off | 0.6358 / 0.6262 | 0.6357 | 0.6298 | 0 | 0 / 0 |
| inside/raw/inert/edge | B | bernoulli | on | 0.6358 / 0.5981 | 0.6628 | 0.6298 | 0 | 0 / 0 |
| inside/raw/inert/edge | B_clean | bernoulli | off | 0.6226 / 0.6123 | 0.6187 | 0.6174 | 0 | 0 / 0 |
| inside/raw/inert/edge | B | expected | off | 0.6336 / 0.6296 | 0.6323 | 0.6301 | 0 | 0 / 0 |
| inside/raw/inert/edge | B | expected | on | 0.6336 / 0.6280 | 0.6309 | 0.6301 | 0 | 0 / 0 |
| inside/raw/live/edge | B | bernoulli | off | 0.6361 / 0.6269 | 0.6361 | 0.6313 | 5 | 3 / 3 |
| inside/raw/live/edge | B | bernoulli | on | 0.6361 / 0.6123 | 0.6462 | 0.6313 | 7 | 3 / 17 |
| inside/raw/live/edge | B_clean | bernoulli | off | 0.6226 / 0.6130 | 0.6194 | 0.6185 | 3 | 0 / 3 |
| inside/raw/live/edge | B | expected | off | 0.6338 / 0.6300 | 0.6332 | 0.6308 | 5 | 3 / 5 |
| inside/raw/live/edge | B | expected | on | 0.6338 / 0.6287 | 0.6323 | 0.6308 | 2 | 3 / 8 |
| inside/normalised/inert/edge | B | bernoulli | off | 0.6354 / 0.6334 | 0.6315 | 0.6298 | 0 | 0 / 0 |
| inside/normalised/inert/edge | B | bernoulli | on | 0.6354 / 0.5985 | 0.6610 | 0.6298 | 0 | 0 / 0 |
| inside/normalised/inert/edge | B_clean | bernoulli | off | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0 | 0 / 0 |
| inside/normalised/inert/edge | B | expected | off | 0.6322 / 0.6311 | 0.6334 | 0.6301 | 0 | 0 / 0 |
| inside/normalised/inert/edge | B | expected | on | 0.6322 / 0.6280 | 0.6309 | 0.6301 | 0 | 0 / 0 |
| inside/normalised/live/edge | B | bernoulli | off | 0.6364 / 0.6564 | 0.6542 | 0.6313 | 6 | 10 / 12 |
| inside/normalised/live/edge | B | bernoulli | on | 0.6364 / 0.6429 | 0.6503 | 0.6313 | 6 | 10 / 9 |
| inside/normalised/live/edge | B_clean | bernoulli | off | 0.6202 / 0.6511 | 0.6553 | 0.6185 | 4 | 4 / 15 |
| inside/normalised/live/edge | B | expected | off | 0.6327 / 0.6336 | 0.6450 | 0.6308 | 6 | 10 / 11 |
| inside/normalised/live/edge | B | expected | on | 0.6327 / 0.6404 | 0.6518 | 0.6308 | 6 | 10 / 7 |
| inside/raw/inert/node | B | bernoulli | off | 0.6358 / 0.6265 | 0.6353 | 0.6298 | 0 | 0 / 0 |
| inside/raw/inert/node | B | bernoulli | on | 0.6358 / 0.5990 | 0.6608 | 0.6298 | 0 | 0 / 0 |
| inside/raw/inert/node | B_clean | bernoulli | off | 0.6225 / 0.6126 | 0.6186 | 0.6174 | 0 | 0 / 0 |
| inside/raw/inert/node | B | expected | off | 0.6337 / 0.6297 | 0.6325 | 0.6301 | 0 | 0 / 0 |
| inside/raw/inert/node | B | expected | on | 0.6337 / 0.6280 | 0.6309 | 0.6301 | 0 | 0 / 0 |
| inside/raw/live/node | B | bernoulli | off | 0.6362 / 0.6268 | 0.6363 | 0.6313 | 5 | 3 / 7 |
| inside/raw/live/node | B | bernoulli | on | 0.6362 / 0.6182 | 0.6397 | 0.6313 | 4 | 3 / 11 |
| inside/raw/live/node | B_clean | bernoulli | off | 0.6225 / 0.6128 | 0.6196 | 0.6185 | 2 | 0 / 5 |
| inside/raw/live/node | B | expected | off | 0.6338 / 0.6306 | 0.6335 | 0.6308 | 5 | 3 / 8 |
| inside/raw/live/node | B | expected | on | 0.6338 / 0.6291 | 0.6323 | 0.6308 | 2 | 3 / 4 |
| inside/normalised/inert/node | B | bernoulli | off | 0.6354 / 0.6334 | 0.6315 | 0.6298 | 0 | 0 / 0 |
| inside/normalised/inert/node | B | bernoulli | on | 0.6354 / 0.5985 | 0.6610 | 0.6298 | 0 | 0 / 0 |
| inside/normalised/inert/node | B_clean | bernoulli | off | 0.6202 / 0.6185 | 0.6172 | 0.6174 | 0 | 0 / 0 |
| inside/normalised/inert/node | B | expected | off | 0.6322 / 0.6311 | 0.6334 | 0.6301 | 0 | 0 / 0 |
| inside/normalised/inert/node | B | expected | on | 0.6322 / 0.6280 | 0.6309 | 0.6301 | 0 | 0 / 0 |
| inside/normalised/live/node | B | bernoulli | off | 0.6351 / 0.6357 | 0.6332 | 0.6313 | 4 | 10 / 8 |
| inside/normalised/live/node | B | bernoulli | on | 0.6351 / 0.6328 | 0.6364 | 0.6313 | 5 | 10 / 10 |
| inside/normalised/live/node | B_clean | bernoulli | off | 0.6203 / 0.6196 | 0.6188 | 0.6185 | 3 | 4 / 3 |
| inside/normalised/live/node | B | expected | off | 0.6327 / 0.6322 | 0.6344 | 0.6308 | 6 | 10 / 12 |
| inside/normalised/live/node | B | expected | on | 0.6327 / 0.6316 | 0.6341 | 0.6308 | 6 | 10 / 10 |
