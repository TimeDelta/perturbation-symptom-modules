# Review progress: adversarial code review of the pH-optimum planted controls 2 and 3 (7 December 2026)

Engineering review on Opus 5.5 (no interpretation of results for a decision). Worktree
/home/user/perturbation-symptom-modules/.claude/worktrees/wf_3b89a48a-18f-1, branch ph-controls-1207, reviewed at 5adfec55.

## Step 0 (reading), 19:35 UTC
- Read results.md (all sections), build.progress.md, the script (all 1263 lines), the Fable report sections 0-2, 5-8
  and verify K7, M1-M4, the workflow brief (ph-controls-1207-wf_3b89a48a-18f.js: build, review, read prompts).
- Criteria: eb838355 (15:25 UTC) holds the criteria word for word, before 81543e45 (16:07) and the control 3 run
  (16:11:43). Text identical at HEAD. Development runs (timing, trial fits) fall between eb838355 and 81543e45.
- Group counts: the brief names groups (one, two, three or more) but no sizes; 25 / 12 / 10 reported. Isozyme pairs
  are in one compartment with different planted optima in world A (brief allows this).
- Candidate findings to check by running: (1) control 3 held-out losses of fitted / planted / centres-at-rest are taken
  over different perturbation sets when the fitted or at-rest iteration does not settle (control3.json:
  held_out_unconverged_fitted up to 34 of 60 for a finite fit); (2) head gate free frees all 6 x 244 gates with no
  penalty, held-out loss 0.70-0.79 (> ln 2): overfit; (3) control 2 rank tolerance 1e-7 against median sigma2/sigma1
  of 1.5e-4 to 7e-3 in several arms; gate-span reading at the same tolerance; (4) mirror at c = r_p is c itself for
  one-compartment proteins, which puts 1.00 in the criterion column by construction; (5) world B drift per
  (protein, compartment) slot has a geometric floor for proteins in several compartments (unmoved start 0.717/0.719);
  (6) training loss over a parameter-dependent subset (non-settled perturbations dropped each step); the package's
  loop keeps the last iterate instead.
- Machine load now about 1 (4 cores, 15 GB free). Next: run the tests, then check each candidate by running.

## Step 1 (checks by running), 19:40-19:55 UTC (scripts in review_checks/)
- Tests: 22 pass at 5adfec55 (5 s).
- Jacobians against central differences, world 0, c = r_p + 1, untrained head (check_jacobian_fd.py): largest
  relative difference 1.4e-6 (inside/normalised/live/edge, implicit), 4e-8 (inside/raw/live/node implicit; post-loop
  live and inside raw inert, forward mode). Correct variables and point.
- Inside placement propagates (check_jacobian_fd.py): moving protein 10's centre changes 90 reactions, 40 metabolites
  and 5 proton nodes in inside/raw/inert/node; post-loop changes only its reaction node 141. Not post-loop in disguise.
- Normalised form: exp(-(d^2 + 2 d (rest - c))/s^2) equals w(d)/w(0) and is exactly 1 at d = 0 (algebra; the inert
  normalised arms have exactly zero Jacobian). Live arms: sensitivity nonzero in every compartment (world tables).
- Rank tolerance (control2.json at d54b86c6): of pairs counted rank 2 at 1e-7, the share with sigma2/sigma1 below 1e-3
  is 0.89 (two) and 0.77-0.80 (three or more) for inside/raw/inert/edge with the untrained head at c = r_p +/- 1, and
  0.05-0.24 in several live arms; below 1e-2 it reaches 0.3-1.0 in 40 (head, seed, arm, group) cells. The criterion
  column is decided by the tolerance. CHANGES RESULTS.
- Second solution (check_alias.py): at c = r_p +/- 1, 7 or 8 of the 12 two-compartment proteins per world have the
  other solution of section 2 inside the width bounds; on world 0, inside/raw/inert/edge, each leaves every output
  exactly unchanged (largest change 0.0), while control 2 reports that group mirror-blind 0.00 and rank 2.
  CHANGES HOW THE NUMBERS READ.
- Head gate free (check_gate_free.py, post-loop raw inert, world 0): train loss 0.634 -> 0.561 while held-out 0.725
  against planted 0.624; 27% of the 1,392 off-support gate logits rose from -6 to above -3. Freeing only the 768 gates
  of the weighted nodes (check_gate_restricted.py) still overfits (held-out 0.719 / 0.714); with expected labels and
  gates free the held-out loss equals the planted model's (0.6298, 0.6306). The Bernoulli head-gate-free rows measure
  overfitting, not M1. CHANGES HOW THE NUMBERS READ.
- Held-out sets (control3.json): fitted held-out loss is over the held-out perturbations that settle under the fitted
  parameters, the planted and at-rest ones over their own sets; 33 finite fits have 1 to 34 of 60 held-out
  perturbations unsettled under the fitted parameters, so fitted / planted / M4 compare different sets. CHANGES RESULTS.
- Next: write the fixes (control 2: singular values, tolerance sweep, Fisher standard error, mirror n/a, second
  solution; control 3: fixed training set with step rejection, common held-out set, expected labels with gate free,
  per-protein offset from r_p, saved gates), test, time, rerun.

## Step 2 (fixes written, uncommitted), 20:00-20:30 UTC
- Control 2: pair_singular_values, residual singular values beyond the gate span, readings at RANK_TOLERANCES
  (1e-7, 1e-4, 1e-2), centre_standard_errors (Cramer-Rao, one Bernoulli label per output: width fixed / free / with the
  gates / with the gates and the compartments' log-sensitivities, item M2), the mirror at a compartment's own rest not
  tested (None), second_solution for two resting values; implicit Jacobian also in the sensitivity (test extended).
  Smoke run on the small world: second solutions output-blind in inert arms (2 of 3 at c = r_p + 1).
- Control 3: fixed training set with rejected steps (rate halved after a rejection; bit-identical steps where nothing
  fails to settle), held-out losses over the perturbations settled under fitted, planted and at-rest models, world A
  expected labels with the head gate free, |c - r_p| per protein, fitted edge gates and head-gate logits saved.
- New finding (check_world_b_shift.py): world B's multipliers shrink the largest proton fraction from 0.9 to 0.08-0.37
  and the perturbations moving some compartment by >= 0.1 pH from 59-93 to 8-26 (world seeds 0-2), with world A's
  sensitivity; the planted head's readout was also scaled on world A's field. So world B's labels carry a much weaker pH
  signal and a weaker drive than A's and B clean's. CHANGES RESULTS. Fix: live_sensitivity and planted_head take the
  planted world's edge multipliers (world A and B clean unchanged).
- Tests: 28 passed after the first batch (180 s); rerunning with the sensitivity Jacobian and the world B test.
- Timing fit (inside/normalised/live/node, world 0 A Bernoulli, new fit) running: review_checks/time_fit_node.log.

## Step 3 (fit guard revised, fixes committed, control 2 relaunched), 20:00 UTC
- First guard (reject a step that leaves a training perturbation unsettled within 400 iterations) froze the full-world
  fits: inside/normalised/live/node and /edge, world 0 A Bernoulli, rejected 142-143 of 300 steps and the training loss
  stopped after about 30 steps, on 1-5 perturbations that settle in just over the budget (time2_*.log). Dropped: the
  iteration budget is not a failure. Revised: every labelled training perturbation stays in the loss at its last
  iterate (the package's encoder loop returns its last state), a step is rejected only when the loss is not finite, and
  the rate recovers after accepted steps. Held-out losses: all three over every held-out perturbation (last iterate),
  with the settled-under-all losses kept in the JSON.
- 29 tests pass (91 s on the loaded machine; other sessions' suites hold the load near 10). ruff passes.
- Committed 185088ff. Saved the pre-review outputs as control2_d54b86c6.json (+ .parts), control3_81543e45.json,
  results_before_review_5adfec55.md.
- 20:02:49 UTC: control 2 relaunched from 185088ff (--jobs 3) -> control2.json, log control2_review.log.
- Timing fits of the revised loop running: review_checks/time3_*.log. Next: control 3 launch once they look sane.

## Step 4 (control 3 relaunched), 20:12 UTC
- Revised-loop timing (time3_*.log, world 0 A Bernoulli): inside/normalised/live/node now ends finite (was NaN): 0
  rejected steps, 8 of 176 training perturbations unsettled at the end, training loss 0.624 at the start and 0.636
  at the end (the gradient through unsettled iterates is not a descent direction; reported, not hidden); edge arm 0
  rejected, 6 unsettled at the end. About 280-310 s per fit at load 10.
- 20:11:48 UTC: control 3 relaunched from 185088ff (--jobs 3) -> control3.json, parts in control3.parts/, log
  control3_review.log. 252 fits (world A expected labels with the head gate free added).
- Check: world A exact-arm fits reproduce the pre-review fits exactly (largest centre difference 0.0); world B fits
  differ (own head scale), B clean identical.
- Summary-only change (not yet committed): world A tables show the training loss at the start beside the end.

## Step 5 (waiting on the reruns), 20:17 UTC
- Committed 7f10717c: the world A table reads the training loss at the start (first history entry) beside the end;
  reporting only, docstring of summarise_control3 updated. ruff passes; the summary test passes.
- review_checks/check_world_b_shift_after.py (log check_world_b_shift_after.log), at 7f10717c: with each world's own
  sensitivity, the largest proton fraction is 0.9 in every compartment of A, B and B clean, and the perturbations moving
  some compartment by 0.1 pH or more are A 59 / 93 / 74, B 62 / 86 / 82, B clean 59 / 93 / 74 (world seeds 0 / 1 / 2);
  B with A's sensitivity (before the review) 9 / 26 / 8. The fix does what it was for.
- World B switches: every B fit has the head gate fixed; with edge gates on, the gates enter as shares of the target's
  gated in-degree (entry_values), so they can take the multipliers' differences among the edges into one target but
  not their common level (mean 0.65), and nothing in B's fit is handed the multipliers or the per-slot centres; the fit
  is handed B's own planted sensitivity and head, as world A's fit is handed A's (best case, minor item).
- m4_table.py docstring corrected (the change is over every held-out perturbation, not the settled ones).
- Next: wait for control2.json / control3.json with code_version 185088ff; summarise; rewrite results.md.

## Step 6 (edge gates on in world B fit noise; d3189131), 20:27 UTC
- Partial rerun (world seed 0) and the run before the review: in world B the edge gates, free and unpenalised, fit the
  labels' noise. Before the review, of the 33 (seed, arm) pairs with both B fits finite, the gates lowered the training
  loss in 31 (median 0.024) and raised the held-out loss in 30 (median 0.012); held-out above the planted model's in 32.
  Normalised inert arms (centres cannot move), seed 0: training 0.661 -> 0.634, held-out 0.640 -> 0.647, planted 0.637.
  Same kind as finding 7. CHANGES HOW B-ON READS. Fix: world B also fitted on its planted probabilities, edge gates off
  and on (72 fits), and a world B loss table. Also: the B drift table did not select by labels, and the header that
  185088ff wrote held "|c - r_p|" with the table's own separators (broke the markdown); both fixed.
- 30 tests pass at d3189131 (197 s). Committed 7f10717c (reporting) and d3189131.
- Check: rerun fits vs the pre-review fits, world seed 0 so far: every world A fit of an exact arm and every B clean fit
  identical (centre difference 0); world A inside/raw/live/edge Bernoulli differs (1.35 largest centre difference: 3
  perturbations were unsettled at some step, so the old loss had left them out); world B fits differ (own scale).
- 20:27:04 UTC: review_checks/run_b_expected.py started (d3189131, --jobs 3): the 72 world B expected-label fits into
  control3.parts/, log control3_b_expected.log. When it and the main run end, assemble with the CLI at d3189131.
- 7f10717c: 29 tests passed (246 s).
- 20:27 start failed: run_b_expected.py had no main guard, so each spawn worker re-ran it and the pool failed
  (RuntimeError, bootstrapping); killed it and its three orphaned workers (the main runs' six workers untouched; no
  part written). Added the guard; restarted at 20:30:16 UTC (d3189131, --jobs 3), log control3_b_expected.log.

## Step 7 (first rerun part read), 21:25 UTC
- control2.parts/part_1_untrained.json (world 1, untrained head) read with review_checks/inspect2_review.py and the
  summary: at c = r_p the 25 one-compartment proteins have no mirror (criterion share by rank alone: 1.00 inert, 0.00
  live); at c = r_p +/- 1, 7 of 12 two-compartment proteins have a second solution inside the bounds, all 7 output-blind
  in every inert arm and none in the live arms; inside/raw/inert/edge two/three: rank <= 1 share 0.00 / 0.42 / 0.92 and
  0.00 / 0.50 / 1.00 at 1e-7 / 1e-4 / 1e-2 (c = r_p + 1). Standard errors with the untrained head are of order 1e2 pH
  with the width fixed (one label per output; the head reads little), 1e16-1e17 where the pair is rank one to rounding
  (a residual at machine precision), inf for the normalised inert arms. The summary prints as designed.
- Progress at 21:23: control 2 106 of 216, control 3 87 of 252, B expected 41 of 72. Inside live fits take 900-1,100 s
  at load 18.

## Step 8 (world B level; 4b3b3806; control 3 relaunched), 22:12 UTC
- The B expected run (d3189131) ended at 22:01 (5,438 s, 72 fits, none non-finite). Reading it showed, in every
  iterated live arm, 21-43 of 180 training perturbations unsettled at the start and relation gains at 0.95-1.05 of the
  planted ones; inert arms lowered some gains to 0.25-0.5.
- review_checks/check_b_level.py (log check_b_level.log): world B's multipliers as drawn (U(0.3, 1.0)) lowered every
  relation's level (mean 0.65); B's largest proton deviations were 0.09-0.41 of A's. With 185088ff's own-field
  sensitivity and head scale, the fit's unmultiplied start field reached a largest proton fraction of 5.5-10.2 and left
  29-56 of 240 perturbations unsettled (inside/normalised/live/node). The brief asks for "edge-by-edge gain differences
  inside a relation". CHANGES RESULTS (B's drift in the iterated arms read from an over-driven start; finding 6's fix
  made it visible). Fix: divide each draw by its relation's mean: B/A deviation ratios 0.38-2.62, start fraction
  0.94-2.34, 0-16 unsettled, planted B settles (0 unsettled); spectral radius 0.42-0.47 (A 0.41-0.43;
  check_b_radius.py).
- Committed 4b3b3806 (30 tests pass, 73 s). Stopped the main control 3 run of 185088ff at 22:09 (231 parts; killed its
  three workers). Set the 116 world B parts (Bernoulli 44, expected 72; fitted on the old multipliers) aside in
  control3_b_before_normalisation.parts/; kept 92 world A and 23 B clean parts (computation unchanged).
- 22:12:26 UTC: control 3 relaunched at 4b3b3806 (--jobs 4) -> control3.json; it reads the 115 kept parts and fits the
  other 209. Log control3_review2.log (the stopped run's log stays as control3_review.log).

## Step 9 (control 2 rerun done), 22:15 UTC
- control2.json: code 185088ff, started 20:02:49 UTC, 7,896 s, 216 configurations. Tables written to
  results_new_parts/tables2.md (summarise at 4b3b3806); facts from review_checks/inspect2_review.py (log
  inspect2_review.log) written into results_new_parts/control2_head.md.
- Protein by protein against control2_d54b86c6.json: every norm, rank, ratio, moved count and gate-span rank identical;
  mirror readings changed only where the mirror is at the centre's own rest (1,800 now untested, were 0) and for 54
  three-or-more readings (min over the other mirrors, were 0).
- Second solutions at c = r_p +/- 1: 8 / 7 / 8 per world, all output-blind in the 6 inert arms, none in the 6 live arms.
  36 of 216 cells move by 0.25 or more between the criterion's share at 1e-7 and at 1e-2.

## Step 10 (control 3 rerun done; facts), 23:20 UTC
- control3.json: run of 4b3b3806 from 22:12:26 UTC, 3,277.5 s (four processes); 324 fits, 115 kept from 185088ff (92 A,
  23 B clean) and 209 from 4b3b3806. Tables written to results_new_parts/tables3.md (summarise at 4b3b3806), M4 table to
  results_new_parts/m4_raw.md (review_checks/m4_table.py); facts from review_checks/inspect3_review.py (log
  inspect3_review.log).
- 0 non-finite fits, 0 rejected steps (before the review: 14 of 216 non-finite).
- review_checks/check_kept_fits_reproduce.py (log check_kept_fits_reproduce.log): three kept 185088ff fits (world seed 0:
  A post_loop/raw/inert Bernoulli fixed; A inside/raw/inert/node expected free; B clean post_loop/normalised/live) rerun
  at 4b3b3806 came out bit-identical (centres, widths, gains, losses).
- Normalised inert arms: every centre within 1e-15 of its start (81 fits); expected-label A fits there flat to 1e-6.
- Unsettled only in the four live inside arms (train end at most 11 A / 17 B / 15 B clean; held-out 3 / 7 / 4). World A
  normalised live inside arms leave 2-6 planted-unsettled perturbations unlabelled (held-out 58-60).
- 20 fits end with training loss above start (all normalised live inside, head gate fixed; largest +0.054); their largest
  unsettled count median 11 vs 5 in the other 34 fits of those arms. Recorded as a minor item (last step reported, not
  best; cause not checked).
- Head gate free: Bernoulli held-out 0.702-0.764 vs planted 0.617-0.632, gate-logit share above -3 0.26-0.39 (planted
  0.049-0.050); expected within 0.0001 of planted, share 0.049-0.060.
- World B gates on vs off: Bernoulli lowers train 36/36 (median 0.029), raises held-out 34/36 (median 0.018); expected:
  33/36 lower train (0.002), 6/36 raise held-out.

## Step 11 (results.md assembled), 23:30 UTC
- results_new_parts/: control3_head.md facts and seconds filled; code.md machine note and control 3 command (--jobs 4);
  deviation 14 rewritten with the rerun's wall times (history dated); progress-log references named
  (build.progress.md / review.progress.md); worlds heading says A and B clean unchanged at 4b3b3806; review.md run
  provenance corrected (115 kept + 209 new) and a minor item on rising training losses added; m4.md intro written.
- assemble.py run from results_before_review_5adfec55.md (identical to the old results.md), header rewrapped, no
  placeholders left; results.md replaced. Nothing pushed. Next: final report (StructuredOutput).
