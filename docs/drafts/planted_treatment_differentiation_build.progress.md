# Planted treatment-differentiation check (test 1): build progress log

Unregistered working log for the build of test 1 of the plan the owner approved on 5 December 2026: a planted-world
check of whether the method recovers classes that differ in treatment response (validates the method, not the model).
Relief route (b), ruled by the owner on 5 December 2026: derived, no relief labels trained. Engineering, not research.
Appended after each step.

## Step 1 (5 December 2026): branch

- Local branch `planted-treatment-differentiation` from `origin/main` at `83d7992`, in the agent worktree. Nothing
  pushed.
- Next: read the three planted-world scripts, the noisy-OR module model and decision 9.131 to its end.

## Step 2 (5 December 2026): read the planted worlds, the head and 9.131

- Read `experiments/run_planted_module_readout_test.py` (build_world, ring_with_shortcuts, truncated_linear_response),
  `experiments/run_planted_head_checks_rerun.py` (docstring and world builders), `experiments/run_planted_growth_check.py`
  (World 2: `second_world`, the growth rule, `ModuleHead`, `fit_head`, `scored_head`, `in_training_rms_units`,
  `module_signed_mean`, `flip_signs_from_largest`), `mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py`
  and decision 9.131 to its end (its last sentence: the head's `relieves` matrix is never fitted, and the two routes,
  training that relation or deriving relief as a compound's predicted effect opposing the modules that induce a
  construct, are each unbuilt and unvalidated).
- Choice of world: the growth check's World 2 is the only planted world with a whole pipeline (modules grown from the
  training profiles, then a head with a full module-by-symptom link matrix fitted to induces labels), and its modules
  carry member signs, so "the opposing sign" is defined (a reliever's source at member i has sign -sign_i). The readout
  test's module kinds include sign-blind functions (type_conjunction, signed_standard_deviation), for which a reversed
  sign is not an opposing effect, so that world is not used.
- Plan: World 2 world via `second_world` at one training size (so its rows are every row), symptoms replaced by a
  placement of 3 distinct symptoms of 12 per module (its own random stream), labels from the noisy-OR of World 2's
  activation form; three arms (planted oracle, head on the true modules, head on grown modules: local_peaks, floor n,
  centroid, no pruning); two reliever sets on the same fitted model (one module each; every module equally).
- Next: write the derivation in `mechanistic_pathway_learning/models/derived_relief.py` with its tests.

## Step 3 (5 December 2026): the derivation and its tests

- `mechanistic_pathway_learning/models/derived_relief.py`: `construct_induction_weight` (w [C, K], the mean over a
  construct's symptoms of each module's induces link) and `derived_relief` (relief [C, D] = -w Delta^T, Delta [D, K]
  the change a compound's predicted field makes to each module's activation logit against no perturbation). Signed (a
  drive raising an inducing module counts against), linear in the drive, logit units, no patient state, nothing
  trained, the `relieves` matrix unused. New file; the registered head is not touched.
- `tests/test_derived_relief.py`: 7 tests on hand-computed cases, all pass.
- Next: the planted check script, `experiments/run_planted_treatment_differentiation.py`.

## Step 4 (5 December 2026): first script and a first look at one world

- Wrote `experiments/run_planted_treatment_differentiation.py` (world, relievers, arms, rank statistic, exact and
  pooled permutation nulls, page and JSON). One world (seed 0, kappa 4, 1000 training perturbations) runs in 4.6 s.
- Seed 0, kappa 4, own-reliever ranks with relievers of 3 sources of size 1.0: planted oracle mean 1.75 (p 2e-4),
  true modules 1.12, grown 2.25; the negative control 4.25, 5.0, 4.5 (p 0.39, 0.80, 0.54).
- Found: the planted model's own drive on a reliever's module ranges from about -100 to -60,000 logits (seeds 0 to 2),
  because World 2 sets alpha = -beta / q90(z) and a reliever with sources on members moves z far past any training
  perturbation, and some modules have a q90 near SMALLEST_HALF_WAY. So reliever potency differs by orders of
  magnitude between modules, and with overlapping constructs a potent reliever of another class outranks a weak own
  reliever even in the planted model (the ceiling is not 1). In saturating units (the fall of activation from 1/2)
  everything any reliever reaches is fully shut, and the ranks tie.
- Scratch comparison (not committed, `readings.py` in the session scratchpad) over seeds 0 to 2 at kappa 4 of the
  derivation's readings: logit vs activation fall, and construct weight mean link vs joint (product over the
  construct's symptoms of 1 - (1 - leak)(1 - L)) vs geometric mean link. The joint and geometric weights ranked the
  own reliever first far more often than the mean link in every arm.
- Next: calibrate each reliever's dose so its planted value on its own module is -q90 of that module (planted drive
  = beta on every own module: a half-active module is taken to the off activation 0.05), and look again.

## Step 5 (5 December 2026): calibrated doses, and the derivation's readings compared

- Relievers now take a calibrated dose (`calibrated_dose`, bisection on log size): the size at which the reliever's
  sources alone give its module minus the module's planted half-way value q90, so the planted drive on its own module
  is beta = logit(0.05) = -2.94 for every reliever (a half-active module is taken to the off activation). The negative
  control's relievers take, on each module, the dose that alone gives that module minus its half-way value.
- Added in scratch a check of the planted ground truth itself: a class-k patient (module k at logit 0, every other
  module at rest, beta), the compound's planted drive added to every module's logit, relief = the fall of the
  construct's symptom probabilities under the planted noisy-OR. Seeds 0 to 2, kappa 4: own reliever first in every
  class (mean rank 1.0); the negative control 5.1, 5.75, 4.5 (chance 4.5). So the planted truth holds.
- With matched doses the planted oracle ranks every own reliever first under every reading (1.00). The fitted heads
  differ by reading. Mean own rank, seeds 0 / 1 / 2, kappa 4, activation-fall opposition: true modules, mean link
  1.88 / 1.00 / 2.12, joint 1.00 / 1.00 / 1.38; grown, mean link 2.88 / 1.62 / 2.62, joint 2.00 / 1.12 / 1.88. Logit
  and activation fall differ little at matched doses.
- Decision for the build: the library function carries two named readings of each open part, a construct weighting
  (`joint`: the rise in the probability of the construct's whole presentation when the module alone is fully active,
  over the leak alone; `mean_link`: the mean link over the construct's symptoms) and an opposition (`activation_fall`:
  1/2 - sigmoid(Delta), the fall from half activation, saturating; `logit`: -Delta). Primary: joint and
  activation_fall, the literal reading of "the modules that induce that construct" (the construct as a presentation)
  and the bounded one (a module cannot be shut more than fully). The check runs all four; the owner rules.
- Next: rewrite the library function and its tests, then the script's arms and page.

## Step 6 (5 December 2026): the library function, the script and the tests rewritten to the final design

- `mechanistic_pathway_learning/models/derived_relief.py`: `construct_induction_weight` (weightings `joint`, default,
  and `mean_link`), `module_opposition` (`activation_fall`, default, and `logit`) and `derived_relief`, relief =
  w o^T. `tests/test_derived_relief.py`: 20 tests, every case by hand, pass with warnings as errors.
- `experiments/run_planted_treatment_differentiation.py`: calibrated doses; the planted truth (`planted_patient`,
  class patients under the planted noisy-OR) beside the three arms; every reading of the derivation run, the primary
  (joint, activation_fall) reported in full; pooled p per coupling. `tests/test_planted_treatment_differentiation.py`:
  15 tests on a 120-node world and a tiny run, pass in 6 s. ruff clean.
- One world, seed 0, kappa 1, 1000 training perturbations: 18.7 s (the dose bisection). Planted truth 1.0 on the
  relievers of one module each and 3.5 (exact p 0.12) on the negative control; primary reading, own rank: planted
  1.00, true modules 1.00, grown 2.88; negative control 3.50, 3.38, 3.25. In the negative control the arms follow the
  planted truth's own chance ordering of that world, as they should.
- Next: commit the code, then run seeds 0 to 4 at kappa 1 and 4, 1000 training perturbations, 4 workers.

## Step 7 (5 December 2026): first full run stopped before it wrote anything; a fix

- Started the full run at commit 3339b7b and stopped it before any world finished (nothing written), to fix
  `planted_patient_relief`, which took the planted link as a literal 0.9 rather than the world's planted link (the
  same value, so no number would have changed). It now takes the planted links as an argument. The docstring's
  pointer to this log names its path. Tests and ruff pass.
- Next: commit, then the one full run.

## Step 8 (5 December 2026): the one full run, at commit e888a50

- `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 4`: seeds 0 to 4, kappa 1 and
  4, 1000 training and 1000 test perturbations, 600 nodes, 10 worlds, 57 s. Stamp at commit e888a50 (clean). Wrote
  `docs/generated/planted_treatment_differentiation.md` and `.json`.
- Primary reading (joint, activation_fall), pooled mean own rank over 5 worlds (chance 4.5; pooled p of 20,000 draws):
  kappa 1: planted truth 1.00 (p 5e-05), planted 1.00, true modules 1.00, grown 2.05 (p 5e-05; 5.4 of 8 classes
  ranked first); negative control 4.65 (p 0.68), 4.62 (0.66), 4.55 (0.57), 4.70 (0.73), no world at p <= 0.05.
  kappa 4: planted truth 1.00, planted 1.00, true modules 1.02, grown 1.98 (p 5e-05; 5.6 of 8); negative control
  4.85 (0.87), 4.72 (0.76), 4.45 (0.46), 5.03 (0.95), no world at p <= 0.05.
- Other readings: mean_link is worse on the fitted heads (true modules 1.15 / 1.62 at kappa 1 / 4 with
  activation_fall; grown 3.00 / 2.80); logit and activation_fall differ by at most 0.15. The planted arm is 1.00 under
  every reading. Negative control pooled p 0.057 to 0.97 across every arm and reading.
- Induces fit: test AUROC true modules 0.781 / 0.775, grown 0.701 / 0.713, planted 0.780 / 0.779 (kappa 1 / 4); grown
  modules 65.2 / 83.0, planted recovered 1.6 / 6.0 of 8.
- Grown arm failures are whole classes ranked 6 to 8 in some worlds (for example seed 0, classes 1 and 6 at kappa 1),
  not a general shift.
- Next: commit the page, the JSON and this log; run the full suite.

## Step 9 (5 December 2026): the full suite

- `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider` at 0a04eb8: 3 failed, 2743 passed, 51
  skipped (the baseline at 83d7992, before this work: 2711 passed, 51 skipped). The three failures are all in
  `tests/test_documentation_process.py` and all from the two new pages not being registered:
  `test_every_tracked_document_is_registered_and_every_entry_is_tracked` (names
  `docs/drafts/planted_treatment_differentiation_build.progress.md` and
  `docs/generated/planted_treatment_differentiation.md`), `test_the_status_page_and_the_readme_block_are_current` (the
  regenerated status page differs only by its stamp and a "Register defects: unregistered ..." line naming the same
  two pages; regenerated to check, then restored) and `test_the_file_index_is_current`. Left for the session that
  registers the pages and regenerates the index pages. No study-sheet stamp test fails.
