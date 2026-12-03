# Build log: the planted check of the growth rule (decision 9.161)

The working log of the engineering session that builds and runs `experiments/run_planted_growth_check.py` for decision
9.161 (the owner, 3 December 2026: "Add a planted check of the growth rule"; on the design, "Q1 yes, Q2 fixed profiles
is fine"). Kept under the owner's rule of 18 November 2026 that a pass keeps its work on disk; appended after every
build step, test run and run step. Engineering only: interpreting the check's numbers is a research step for a Fable
pass and is not done here.

Worktree `.claude/worktrees/growth-check-9161`, branch `growth-check-9161`, started from origin/main `fb6921c`; pushed
to `growth-check-9161-wip`, never to `main`.

## Log

- 2026-12-03, step 1. Read rows 9.161 (the design (a) to (f)), 9.158 ((1), (3), (4), (8) to (12), its "Proposed and
  not ruled" paragraph and its open list), 9.150 (the reach rule) and 9.160 (11) (planted activation in the head's
  own form, no reach step) of `docs/open_decisions.md`; read `experiments/run_planted_module_readout_test.py`
  (build_world, ring_with_shortcuts, truncated_linear_response, grow_connected_module) and
  `experiments/run_planted_head_checks.py` (the flip of (8), BUILT_INITIAL_LINK_LOGIT, page conventions), and the
  rerun page's section conventions on the branch `planted-head-checks-rerun` ("What the run leaves out", "Readings
  the session chose between", "Choices the session made"). The machine is shared with a refit of another planted
  check (load about 7 on 4 CPUs at 13:57). Next: write the growth function and time it on World 1 and World 2.
- 2026-12-03, step 2. Wrote `experiments/run_planted_growth_check.py` (growth of 9.158 (8) to (10), the arms of 9.161
  (d), World 1 and World 2, the measures of 9.161 (c), the head, the pruning and the page). Timing on seed 0 under
  the shared load: World 1 at noise 1, n 1000, column correlation 0.9 took 120 s for the four growth arms, the n-floor
  arms growing modules of about 590 of 600 nodes; growth rewritten on the Gram matrix of the profiles (O(N) a step),
  the same modules in 21 s. World 2 at kappa 4, 1000 training perturbations, one resample: 174 s, the head fits taking
  most of it; growth there takes about 0.1 s per arm set. Next: check World 2's labels.
- 2026-12-03, step 3. World 2's labels with build_world's activation sigmoid(4 (z - q75) / sd) were mostly noise:
  z is about 0 on most rows (q25 to q75 within 0.01 of 0 for module 0, seed 0), so a module that does not move had
  activation about 1/2, planted AUROC 0.58 to 0.76 at kappa 1 and 0.56 to 0.67 at kappa 4. Changed to the head's
  form sigmoid(alpha z + beta) with beta = logit(0.05) and alpha = -beta / q90(z) over every row: planted AUROC 0.76
  to 0.82, prevalence about 0.17. Recorded under "Choices". Next: check the head can reach the planted slope.
- 2026-12-03, step 4. A head on the raw module values at Adam 0.02, 300 epochs, underfit the planted slope (training
  loss 0.370 against the planted model's 0.317 at kappa 4, seed 0, 1000 training perturbations). With each module's
  value divided by its training RMS (a fixed reparametrisation of the scale) and Adam 0.05: 0.333 (kappa 4), 0.318
  against 0.318 (kappa 2, 300), 0.298 against 0.309 (kappa 1, 300). Adopted and recorded under "Choices". Next:
  write the tests.
- 2026-12-03, step 5. Wrote `tests/test_planted_growth_check.py` (35 tests: the floor and its arms, the flip including
  a re-flip of an earlier member, the Gram growth against a direct statement of the rule on World 1 and World 2
  profiles, connectedness, overlap, one-node modules, deduplication, local peaks, the reach rule and entry exclusion,
  the planting, the coupling's spectral radius, World 2's labels, the pruning's exact gain, the measures, and a smoke
  run). 35 passed. A tiny run (120 nodes, seeds 0 and 1) wrote a page with every section. Added a control: how many
  true modules the proposed pruning keeps when applied to the head fitted on them. Timing of one World 1 growth set
  per (noise, n, c) at seed 0: about 56 s per noise level, so World 1 is about 3000 CPU-s with 5 resamples; World 2
  about 2000 CPU-s; the full grid fits about 25 to 45 minutes on 4 workers under the shared load, so nothing is cut.
  `tests/test_documentation_process.py`: the status page and the file index are out of date (regenerated after the
  run); the rest passed. Registered this log in `configs/documentation_registry.json`. Next: commit the work in
  progress, push it to `growth-check-9161-wip`, and launch the full run in the background.
- 2026-12-03, step 6. Committed the work in progress as `f8ffbd1` and pushed it to `growth-check-9161-wip`. Launched
  the full run at about 14:30 (`PYTHONPATH=. python experiments/run_planted_growth_check.py --workers 4`: World 1 at
  noise 0.5, 1, 2, n 30, 100, 300, 1000, column correlation 0, 0.5, 0.9; World 2 at kappa 1, 2, 4 and 300 and 1000
  training perturbations; seeds 0, 1, 2; 5 resamples; 108 + 18 worlds), its log in the session's scratchpad
  (`growth9161/full_run.log`). The stamp is read before the run, so this log's appends do not mark it dirty. Next:
  wait for the run, then regenerate the status page and the file index and run the full suite.
- 2026-12-03, step 7. Stopped that run after 16 s: the log append of step 6 was written while the run was still
  importing, before its stamp is read, so the stamp could have said "-dirty". Committing this log and relaunching,
  with no tracked file touched until the stamp has been read.
- 2026-12-03, step 8. Relaunched the run at 14:28 on `d433c4c` (pool started 14:28; the stamp is read before the
  pool). Registered `docs/generated/planted_growth_check.md` in `configs/documentation_registry.json` while it runs.
  Found two docstring names that are not symbols in the script, HEAD_EPOCHS and RESAMPLES (they are
  PlantSettings.head_epochs and PlantSettings.resamples); to be corrected once the run has finished, not while its
  workers run.
- 2026-12-03, step 9. The run finished at 15:15, exit 0, in 2866 s with 4 workers (about 48 minutes, the machine
  shared with another planted check's refit at a load of 5 to 10): 108 World 1 worlds and 18 World 2 worlds, the full
  grid, nothing cut. Its page `docs/generated/planted_growth_check.md` is stamped at commit `d433c4c`, clean; its JSON
  is 2.6 MB, about the size of `docs/generated/planted_head_checks.json`. In its records every grown module is
  connected and no module reached the flip's pass limit. Then corrected the two docstring names (HEAD_EPOCHS and
  RESAMPLES read PlantSettings.head_epochs and PlantSettings.resamples); no behaviour changed, so the page stands for
  the committed script. Next: regenerate the status page and the file index, run the full suite.
- 2026-12-03, step 10. Regenerated `docs/status.md`, `docs/README.md` (written by generate_status.py) and
  `docs/file_index.md`: more than the stamp line changed (the new draft and page counted and listed), so they are
  kept. The first regeneration ran before the page was staged and reported it as registered but untracked; staged
  it and regenerated. The docs index put both new documents under "Other documents"; added
  `docs/planted_growth_check*.md` to the "Models, pilots and results" rule of TOPICS in
  `experiments/generate_docs_index.py`, beside `docs/planted_head_checks*.md`. Next: the full suite.
- 2026-12-03, step 11. Full suite (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`): 2615
  passed, 51 skipped, in 298 s. Next: commit the page, its JSON, the registrations, the regenerated pages and this
  log, and push to `growth-check-9161-wip`. Interpreting the page is a research step for a Fable pass and is not done
  here.
