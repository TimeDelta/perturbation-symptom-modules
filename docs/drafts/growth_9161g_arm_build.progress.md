# Build log: the arm of the planted growth check for the follow-up of decision 9.161 (g)

The working log of the engineering session that builds and runs, as an arm of
`experiments/run_planted_growth_check.py`, the rule that 9.161 (g) leaves to a follow-up: "a rule doing both (remove
while that brings the ratio to the threshold, otherwise use n over the ratio) has not been run as one rule, and is to be
built and tested as an arm, with its threshold, before it is relied on" (`docs/open_decisions.md`, row 9.161; the
owed item as `configs/decision_status.json` states it: "the follow-up of (g): the rule joining removal and n over the
ratio for near-copy columns, built and tested as an arm of the check with its threshold, then a Fable reading"). Kept
under the owner's rule of 18 November 2026 that a pass keeps its work on disk; appended after every step.
Engineering only: the numbers are not interpreted for any decision here, which is a research step for a later Fable
reading (CLAUDE.md, "Models").

Worktree `.claude/worktrees/agent-a62ae4a0b9e6808fb`, local branch `growth-9161g-arm-2026-12-05`, started from
origin/main `f7daf230`; not pushed.

## Log

- 2026-12-05, step 1. Created the branch from origin/main `f7daf230` and this log. Read row 9.161 in full ((a) to
  (i); (g) the adopted adaptive correction keyed to R, the median over pairs of candidate nodes of the squared cosine
  of their profiles divided by the median independent profiles of n columns would give, removal of principal
  components of the unit-length profiles one at a time while R is above 1.25, the floor left at n; and the follow-up:
  near-copy columns are not repaired by removal, n over R as the floor's column count repaired them in three worlds,
  a rule doing both to be built and tested as an arm with its threshold) and row 9.158 ((8) to (12), the proposed
  pruning, the open list, and its 4 December line pointing to 9.161 (g) to (i)). `configs/decision_status.json`
  gives 9.161 as class session with the owed follow-up quoted above. Next: read the growth check's script, its tests,
  the earlier build log and the two Fable readings.
- 2026-12-05, step 2. Read `experiments/run_planted_growth_check.py` (1430 lines; the arms are seed x floor x
  admission in World 1 and seed x floor x pruning in World 2; the adopted correction of (g) is not an arm of it, only
  of the reading's probe), `tests/test_planted_growth_check.py` (the smoke test asserts the exact set of World 2 arms,
  so the new arm is kept under its own JSON key), the earlier build log `docs/drafts/planted_growth_check_build.progress.md`
  (the stamp is read before the run, so the code is committed before launching and no tracked file is touched while
  the run imports), and the two Fable readings: `docs/records/2026-12/planted_growth_check_reading_2026-12-03.md` and
  `docs/records/2026-12/growth_reading_2026-12-04.md` with its probes. From the 4 December reading: R is the median
  over pairs of candidate nodes of the squared cosine divided by the median of Beta(1/2, (n - 1)/2)
  (`unrelated_ratio` of `growth_reading_2026-12-04_median_rule_probe.py`); the components are those of the mean-centred
  unit-length profiles; R_k on the residual uses n - k reference columns; the probe stops at the first R_k <= the
  threshold or at K_MAX = 12; thresholds 1.25 and 1.15 were set there; the near-copy world of
  `growth_reading_2026-12-04_replicate_columns.py` is World 1 at c = 0, noise 1, 75 distinct columns each repeated 4
  times (n = 300), seeds 0 to 2. Section 1.6 point 1 words the follow-up as "remove while that lowers R to the
  threshold; otherwise remove nothing and use n / R in the floor", point 3 names the guard "stop when removal no
  longer lowers R" as untested. The committed page was run at `f361fd5` (same content as main's `2bbccf2e`; the
  script and its imports are unchanged since), 1488 s on 4 workers, World 1 4399 CPU-s and World 2 1492 CPU-s.
  Checked the probe's JSON: in all 72 worlds at c = 0.9 (seeds 0 to 5) R rises at the first removal before it falls
  (for example 6.94, 7.56, 7.94, 7.29, 4.37, 1.01), so a guard that stops at the first removal not lowering R and a
  guard that asks whether removal reaches the threshold within the limit behave differently there; both are run as
  values of the parameter, neither picked. `experiments/run_planted_growth_check.py` is depicted by no study-sheet
  diagram (`configs/study_sheet_diagrams.json`: the growth diagrams 28b5ac4a-e053 and e14e5c78-5ab9 depict other
  files). Next: build the rule and its arm.
- 2026-12-05, step 3. The coordinator relayed that the usage limit had reset and asked that this log be started; it
  already held steps 1 and 2 on disk (written before the pause), so the work continues from here. The design to
  build, each open choice a parameter: the rule (`ratio_rule_decision`) computes R_0 ... R_K on the candidate
  profiles (K = the largest removal, 12, the probe's K_MAX, capped at n - 2); within the threshold T at R_0 nothing is
  removed and the floor stays at n; otherwise components are removed one at a time and the first k with R_k <= T is
  taken with the floor at n (the half adopted in (g)); where removal does not bring R to T, the fallback applies.
  Values run: T 1.25 (row (g)) and 1.15 (the reading's sensitivity value); near-copy test `limit` (no R_k <= T within
  K removals: the row's "remove while that brings the ratio to the threshold, otherwise") and `no_decrease` (the
  reading's guard, section 1.6 points 1 and 3: fall back at the first removal that does not lower R); fallback
  `n_over_ratio` (remove nothing and set the floor's column count to n / R_0, the reading's words), and, as the
  reference, `remove_to_limit` at T 1.25 = (g) as adopted (no second half; the probe's median_rule_125, which removes
  K when T is never reached). Near-copy worlds: World 1 with each of n / r distinct columns repeated r = 4 times (the
  reading's construction, exact repeats), n 100, 300, 1000, every noise and column correlation, beside the ruled
  centroid arms and a distinct-columns reference. The rule's arms run with both seed arms and the resamples in World
  1, the near-copy worlds and World 2 (with the head and the random-group control; no pruning, which (h) dropped).
  The rule's results are kept under a JSON key of their own so the existing arms' records are untouched. Next: write
  the code.
- 2026-12-05, step 4. Wrote the rule into `experiments/run_planted_growth_check.py`: `RatioRule` (threshold,
  near_copy_test, fallback, largest_removal), `unit_rows`, `unrelated_ratio`, `ratio_sequence`, `ratio_rule_decision`,
  `residual_profiles`, `grow_ratio_rule_arms` (rules leaving the same removal and column count share one growth), the
  constants of the values run, and `copied_columns_world` (World 1 at n / r distinct columns, each repeated r times by
  np.tile). Checked against the reading's own outputs, at 600 nodes (scratchpad scripts `g9161/check_probe.py` and
  `g9161/check_replicate.py` in the session's scratchpad): on six World 1 worlds of the probe's JSON
  (`growth_reading_2026-12-04_median_rule_probe.json`; seeds 0, 1, 3, 4, 5; n 30 to 1000; c 0, 0.5, 0.9) R_0 ... R_12
  agree within 1.5e-11, and the removal count, planted modules recovered, precision and largest module of the
  `remove_to_limit` rule at 1.25 and 1.15 equal the probe's median_rule_125 and median_rule_115 in every world (the
  1.15 rule's run past five to 7 at seed 5, noise 0.5, n 1000, c 0.9 included). On the reading's three near-copy
  worlds (c 0, noise 1, 75 distinct columns x 4) R_0 ... R_12 and n / R_0 (74.2, 74.2, 74.1) equal
  `growth_reading_2026-12-04_replicate_columns.txt`; both `n_over_ratio` tests fall back and give 8, 7, 7 of 8 with
  precision 1.00, 1.00, 0.88 and no false module of two or more; `remove_to_limit` removes 12 and gives 4, 5, 7 with
  31, 29, 41 false modules; the ruled floor at n 300 gives 8, 7, 6 with precision 0.81, 0.86, 0.69: all as the
  reading's file. Next: wire the arm into the World 1, near-copy and World 2 runs and the page.
- 2026-12-05, step 5. Wired the arm into the runs and the page: `run_first_world` (job tuple gains the rules and the
  copy count; a near-copy world runs the centroid admission and the floor arms, the rule, and the growth on its
  distinct columns alone with the floor at n / r, no resamples; its resample stream adds the copy count to the key,
  World 1's own key is unchanged), `run_second_world` (the rule's arms read by the same head beside a random-group
  control of their own sizes from a separate stream, RATIO_GROUP_STREAM, so the other arms' draws are untouched; rules
  that grew the same modules share one head; no pruning), the resamples (the rule decided again on each from its own
  R; the resampled columns and rows are drawn once and shared with the other arms, so no draw is added), the CLI
  (`--ratio-thresholds`, `--near-copy-tests`, `--adopted-ratio-thresholds`, `--largest-removal`, `--world1-copies`,
  `--world1-copy-columns`), the JSON (`ratio_rule` under each run, `world1_copy_runs`, and a top-level `ratio_rule`
  with the rules and the proposals; the existing `arms` lists keep their exact set) and a page section placed after
  World 2 so the existing sections keep their place: proposals for the owner, the rule's decisions on the worlds and
  on their resamples, and growth (and in World 2 AUROC) tables per seed arm and rule. A tiny smoke run (120 nodes)
  wrote every section. Launched a timing run of the three heaviest worlds at full scale (World 2 kappa 4 P 1000, World
  1 noise 1 n 1000 c 0.9, its near-copy world) on 3 workers, which also compares the existing arms with the committed
  JSON; its log is `g9161/timing.log` in the session's scratchpad. Next: write the tests while it runs.
- 2026-12-05, step 6. Wrote 14 tests of the rule in `tests/test_planted_growth_check.py` (the ratio against its
  definition and on independent and repeated columns; every branch of `ratio_rule_decision`, the threshold and the
  largest removal; the settings allowed; removal of three planted shared factors with the residual orthogonal to what
  is removed; repeated columns not lowered by removal and the fallback to n / R_0; R measured on the candidates only;
  rules deciding alike sharing one growth; nothing removed and the floor at n growing what the ruled rule grows;
  `copied_columns_world`; the reproduction of the probe's R and median_rule_125 on three of its worlds and of the
  reading's near-copy world at seed 0; and adding the rule leaving every other arm's record unchanged in World 1 and
  World 2). The 19 tests selected by `-k "ratio or rule or copied or probe or near_copy or removal"` pass (75 s, the
  machine at a load of 10 to 13 on 4 CPUs from other sessions' suites and checks). Updated the module docstring (the
  ratio rule's paragraph, the near-copy worlds, the measures), registered this log in
  `configs/documentation_registry.json` as class draft, and added `docs/growth_9161g_*.md` to the "Models, pilots and
  results" topic of `experiments/generate_docs_index.py` beside `docs/growth_reading_*.md`. The timing run has printed
  nothing yet. Next: wait for it, then the rest of the test file and the commit before the full run.
- 2026-12-05, step 7. The whole test file passes (53 tests, 134 s under load); added checks of the ratio rule's
  section, its rules and its records to the existing smoke test (it runs the default near-copy worlds at 120 nodes;
  21 s). `ruff` finds nothing new (one F541 of mine fixed; the one remaining finding, an unused `test_rows` in
  `test_world_two_signs_and_labels_do_not_move_with_the_training_size`, predates this branch and is left). Stopped
  the timing run after about 9 minutes with no world finished (the machine at a load of 10 to 13 on 4 CPUs from other
  sessions); the full run itself reports each world's seconds and is compared with the committed page afterwards, so
  it is launched instead. Next: commit the code, tests, this log and the registrations, then launch the full run with
  the default grid (`PYTHONPATH=. python experiments/run_planted_growth_check.py --workers 4`), not touching a tracked
  file until its stamp has been read.
- 2026-12-05, step 8. Committed the code, the tests, this log and the registrations as `7b195191`. Launched the full
  run at 15:17 UTC on `7b195191`, detached (`setsid nohup`), `PYTHONPATH=. python experiments/run_planted_growth_check.py
  --workers 4`: the existing grid unchanged (World 1 noise 0.5, 1, 2, n 30, 100, 300, 1000, column correlation 0,
  0.5, 0.9; World 2 kappa 1, 2, 4 at 300 and 1000 training perturbations; seeds 0, 1, 2; 5 resamples; 108 + 18
  worlds) plus the ratio rule's five settings in every world and 81 near-copy worlds (4 copies, n 100, 300, 1000, every
  noise and column correlation, seeds 0 to 2). Its log is `g9161/full_run.log` in the session's scratchpad. The four
  workers were up at 15:17:33, after the stamp is read, before this entry was written. Next: wait for the run, then
  compare its existing sections and records with the committed page and JSON
  (`g9161/compare_pages.py`, against the committed files kept by git at `7b195191`).
- 2026-12-05, step 9. At 15:28 the run had finished no world yet: the machine stood at a load of about 19.5 on 4 CPUs
  (other sessions' full suites, generators and a planted check of their own), and each of the run's four workers had
  had about 70 CPU-seconds in 11 minutes. Nothing is cut: the run is left to finish. Next: wait for it.
- 2026-12-05, step 10. At 15:54 the run had finished 7 of 207 worlds in 35 minutes (World 2 at 1000 training
  perturbations took 822 to 1398 s each, World 2 at 300 about 207 s), the load still 14 to 23 on 4 CPUs from other
  sessions. Nothing is cut. Next: wait for the run's exit.
- 2026-12-05, step 11. At 16:35 the run had finished 39 of 207 worlds in 76 minutes: all 18 World 2 worlds (822 to
  1398 s each at 1000 training perturbations, 188 to 254 s at 300), the near-copy worlds at n 1000 and c 0 (13 to 23 s
  each) and at c 0.5 (352 to 575 s each), and three at c 0.9 (514 to 550 s each); the load had fallen to 5 to 10.
  Next: wait for the run's exit.
- 2026-12-05, step 12. The run finished at 17:36 UTC, exit 0, no traceback, in 8335 s with 4 workers (2 h 19 min; the
  machine shared at a load of 4 to 23 throughout): 108 World 1 worlds (8241 CPU-s in the jobs), 81 near-copy worlds
  (12544 CPU-s) and 18 World 2 worlds (12496 CPU-s). The page `docs/generated/planted_growth_check.md` (1924 lines) is
  stamped clean at `7b195191`; its JSON is 9.6 MB (3.4 MB before). In the records every one of the 2070 ratio-rule
  arms and the 486 near-copy reference arms is connected and no module reached the flip's pass limit. Compared with
  the committed page and JSON (`g9161/compare_pages.py`): the World 1 and World 2 sections (528 lines) are byte for
  byte identical; "Readings the session chose between" and "Choices the session made" are identical; every earlier
  "left out" item is kept; the 108 World 1 and 18 World 2 runs have identical `arms` and `floors` (and, in World 2,
  `description`) records, and the readings, choices and settings in the JSON are identical. What changed above the
  World 1 section: the stamp, the date and commit, two Run lines for the new arm, the run's seconds (1488 then, 8335
  now), and four "left out" items for the new arm. Noted, not fixed: the legend of the decision tables writes the third
  branch as "fell back to n / R_0" inside a list separated by " / ", which a reader has to count through; changing it
  means a rerun of 2 h or more, so it is left for the next regeneration. Next: the generators, the documentation
  test, the full suite, the commit.
- 2026-12-05, step 13. Ran the generators (`generate_status.py`, `generate_decision_history.py`,
  `generate_amendment_history.py`, `generate_registered_core.py`, `generate_file_index.py`, `generate_docs_index.py`).
  Kept `docs/status.md` (draft count 22 to 23), `docs/file_index.md` and `docs/README.md` (the new log listed under
  "Models, pilots and results", 94 to 95 documents there); dropped the decision history, amendment history and
  registered core, whose only change was the stamp line. `tests/test_documentation_process.py`,
  `tests/test_study_sheet_diagrams_current.py` and `tests/test_planted_growth_check.py` pass (180 tests): no
  study-sheet diagram depicts `experiments/run_planted_growth_check.py`, so no widget is flagged. Next: the full suite.
- 2026-12-05, step 14. Full suite (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`): 3248
  passed, 51 skipped, in 285 s. Next: commit the page, its JSON, the regenerated pages and this log on the local
  branch `growth-9161g-arm-2026-12-05` (not pushed). The numbers are not interpreted here; the Fable reading that
  9.161's status names is owed next.
