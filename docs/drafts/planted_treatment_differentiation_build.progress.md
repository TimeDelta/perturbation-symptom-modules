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

## 7 December 2026: the changes ruled on 7 December

Engineering on any model; the numbers are reported, not interpreted. Worktree `.claude/worktrees/test1-1207`, local
branch `test1-rulings-1207` from `6f9a41db` (where decision 9.162 records the owner's 7 December rulings on test 1:
the paragraph "Test 1 was read on Fable on 5 December 2026"). Nothing pushed. What is to be built, from 9.162 and
section 5 of `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md`: (1) a potency-varied
reliever set (matched dose times a factor in 0.1 to 10) with agreement with the planted truth beside the own rank;
(2) the module-free reading as a comparator; (3) reversed-sign compounds; (4) the sign-blind derivation as a
deliberately broken one; (5) fault 1, `calibrated_dose` searching up from dose zero for the first crossing; (6) fault
2, the negative control's description; (7) the page saying what its rows establish and what test 1 is said to show.
Not ruled and not changed: the construct weighting, the opposition unit, the primary reading, the default seeds and
couplings.

### Step 7.1: read

- Read row 9.162's paragraph of 7 December, sections 1.2 to 1.6, 3.1 to 3.3, 4 and 5 of the reading, and the probes
  `world_probe.py` and `refused_pattern.py` (the potency draw there: factor 10 ** uniform(-1, 1) per reliever, one
  stream per world; the module-free reading: minus the sum over training rows of cosine(compound's scaled field, the
  row's) times the row's centred mean label over the construct; the sign-blind derivation: `derived_relief(-|drive|)`;
  the reversed-sign compounds: minus the relievers' sources).
- Next: implement in `experiments/run_planted_treatment_differentiation.py`; `derived_relief.py` needs no new option
  (the sign-blind derivation passes `-|drive|` to it).

### Step 7.2: the code (uncommitted)

- `experiments/run_planted_treatment_differentiation.py`:
  - fault 1: new `first_crossing_dose` (a log grid of 10 points per decade over [1e-12, 1e6], evaluated in one
    call; the first grid step on which the value goes from above the target to at or below it is the bracket; 60
    bisections on log t inside it); `calibrated_dose` now calls it, its docstring no longer states monotonicity and
    says what the bisection over the whole range did until 7 December 2026.
  - new compound sets in `RELIEVER_SETS`, appended after the two of 5 December so that their pooled nulls keep their
    streams: `potency_varied` (`potency_varied_relievers`: factor 10 ** uniform(-1, 1) per reliever on the new
    `POTENCY_STREAM` = 46,000; `TreatmentSettings.potency_factor_span` = 10) and `reversed_sign`
    (`reversed_sign_compounds`).
  - new rows: `module_free` (`module_free_relief`) and the sign-blind derivation (`sign_blind_relief`, key
    `SIGN_BLIND`, primary reading, every arm and set); `agreement_with_truth` (mean Spearman over classes; share of
    classes whose top compound is among the truth's top) on every row and set; `control_drive_range` recorded per
    world as `negative_control_planted_drive`.
  - fault 2: the module docstring, `every_module_relievers`' docstring, the CHOICES entry and the page's text on the
    control rewritten (each module's three sources dosed to give beta alone; added, they reach other modules; the
    null valid because compound d has no tie to class d); LEFT_OUT updated.
  - item 7: page sections "What test 1 is said to show" (the 7 December wording of 9.162) and "What the rows
    establish"; new tables "Direction", "Agreement with the planted truth", "The negative control's planted drive";
    a "Ruled on 7 December 2026" list (also in the JSON as `ruled_on_7_december_2026`). The module docstring's first
    paragraph now carries the ruled description of what test 1 shows.
- Smoke run (seed 0, kappa 2, 120 nodes, 80 training, 5 epochs) writes the page: 11 s.
- A scratch comparison of the old calibration (bisection over the whole range, copied from 6f9a41db) against the
  new one on every pattern of seeds 0 to 4, 5 and 8 at both couplings is running.
- Next: tests, then the comparison's result.

### Step 7.3: does the chosen dose change at seeds 0 to 4? (7 December 2026)

- Scratch script (not kept): for every pattern the run calibrates (8 relievers and 64 control patterns per world),
  the dose by the old calibration (the bisection over [1e-12, 1e6] of commit 6f9a41db, 80 steps) against the new
  one, at seeds 0 to 4, 5 and 8, kappa 1 and 4, 1000 training perturbations, 600 nodes. Measured on synthetic worlds
  only. 16 min.
- Printed: at every world of seeds 0 to 4 and both couplings, the largest relative difference between the two doses
  is 0.0 (the same floating-point dose for all 72 patterns of each world), so no reliever's or control pattern's dose
  changes and no number of the page's cells of 5 December can move through the calibration. The old calibration
  refuses one pattern at seed 5, kappa 1 (`one_module_each`, module 0) and one at seed 8, kappa 4
  (`every_module_equally`, compound 5, module 0); the new one calibrates both. Seed 5 kappa 4 and seed 8 kappa 1:
  no refusal and no difference.
- Tests: `tests/test_planted_treatment_differentiation.py` extended (first crossing of a non-monotone value against
  the old bisection, which converges on the last falling crossing; refusals; the calibrated dose is the first on a
  fine grid below it; seeds 5 and 8 at full size no longer raise; the control's drive range; the potency-varied set;
  the reversed-sign set; the sign-blind derivation; the module-free reading; agreement with the truth; the tiny run's
  new sections and JSON keys). 27 passed in 127 s (the two full-size worlds take 18 s and 62 s, while the comparison
  ran beside them). ruff: all checks passed.
- Next: `tests/test_derived_relief.py` and `tests/test_documentation_process.py`; commit the code; run the script.

### Step 7.4: the page regenerated (7 December 2026)

- Code committed at `75e9b324` (on `test1-rulings-1207`), then the page's own command,
  `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 4`: seeds 0 to 4, kappa 1 and
  4, 1000 training and 1000 test perturbations, 600 nodes, 10 worlds; stamp at commit 75e9b324 (clean). 324 s, against
  73 s for the page of 5 December (57 s for the first run at e888a50): the machine was shared (load average 18 on 4 cores from other sessions' jobs); a profile of one
  world alone (seed 3, kappa 4) took 30 s, of which 17.7 s is the calibration's 4,392 field evaluations. Wrote
  `docs/generated/planted_treatment_differentiation.md` and `.json`. Synthetic worlds only; nothing on v5.
- Against the page of 5 December (its JSON kept in scratch before the run): all 260 own-rank lists and relief
  matrices of the two old compound sets are bit-identical, every exact p is equal, and all 52 old pooled cells have
  the same mean rank, normalised score and pooled p. Every reliever and control source size is identical. So no
  number of the old page moved; what changed is the text and the added rows.
- New rows, primary reading, mean own rank over 5 worlds (kappa 1 / kappa 4), reported, not interpreted:
  potency-varied set: planted truth 1.12 / 1.02, planted 1.10 / 1.02, true modules 1.10 / 1.05, grown 2.20 / 2.10,
  module-free 1.73 / 1.68. Reversed-sign set: planted truth 8.00 / 8.00, planted 8.00 / 8.00, true modules
  8.00 / 7.97, grown 6.95 / 7.03, module-free 7.25 / 7.33. Module-free on the relievers 1.75 / 1.68 (grown 2.05 /
  1.98), on the control 4.70 / 4.72. Sign-blind derivation on the relievers and on the reversed-sign set alike:
  planted 1.00 / 1.02, true modules 1.00 / 1.05, grown 1.80 / 1.85; on the control 4.62 to 5.05.
- Agreement with the planted truth (mean Spearman over classes, then over worlds; kappa 1 / 4): relievers: planted
  0.88 / 0.91, true modules 0.84 / 0.83, grown 0.53 / 0.66, module-free 0.72 / 0.69; potency-varied: planted
  0.87 / 0.90, true modules 0.85 / 0.80, grown 0.51 / 0.66, module-free 0.65 / 0.64. Top compound is the truth's
  (share of classes), potency-varied: planted 0.97 / 1.00, true modules 0.97 / 0.97, grown 0.68 / 0.65, module-free
  0.55 / 0.62.
- The negative control's planted drive over the five worlds: -9.1 to -1.3 at kappa 1, -5.35 to +3.19 at kappa 4
  (each module's sources alone: -2.944); sd across the modules within a compound 0.534 and 0.375.
- Next: seeds 0 to 9 at both couplings as a check, written to the scratchpad only (running); then the test files
  and the commit of the page.

### Step 7.5: seeds 0 to 9 at both couplings, a check (7 December 2026; numbers here only, not on the page)

- `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 4 --seeds 0 1 2 3 4 5 6 7 8 9`
  with `--markdown-output` and `--json-output` in the session's scratchpad (not kept), code at 75e9b324 (the stamp
  reads `-dirty` only because this log was being appended to): all 20 worlds ran, 501 s on the shared machine,
  exit 0. Seeds 5 (kappa 1) and 8 (kappa 4), where the run stopped before 7 December, now run. Synthetic worlds
  only; nothing on v5.
- Seeds 5 to 9, primary reading, mean own rank over 5 worlds (kappa 1 / kappa 4), reported, not interpreted:
  relievers: planted truth 1.00 / 1.00, planted 1.00 / 1.00, true modules 1.00 / 1.02, grown 1.80 / 1.70,
  module-free 1.32 / 1.43; every one of the 5 worlds at exact p <= 0.05 for each of these rows at both couplings.
  Negative control: 4.28 to 4.67 at kappa 1, 4.47 to 5.30 at kappa 4; no world at p <= 0.05 except the module-free
  reading at kappa 4 (1 of 5). Potency-varied: planted truth 1.02 / 1.18, planted 1.02 / 1.00, true modules
  1.02 / 1.10, grown 1.93 / 1.73, module-free 1.32 / 1.45. Reversed-sign: planted truth 8.00 / 8.00, planted
  8.00 / 8.00, true modules 8.00 / 7.97, grown 7.20 / 7.30, module-free 7.67 / 7.58. Sign-blind derivation (relievers
  and reversed-sign alike): planted 1.00 / 1.00, true modules 1.00 / 1.07, grown 1.38 / 1.48.
- Seeds 5 to 9, mean Spearman with the planted truth (kappa 1 / 4), relievers: planted 0.92 / 0.93, true modules
  0.87 / 0.80, grown 0.57 / 0.65, module-free 0.82 / 0.82; potency-varied: planted 0.89 / 0.91, true modules
  0.88 / 0.81, grown 0.57 / 0.65, module-free 0.77 / 0.76.
- Seeds 5 to 9, the negative control's planted drive: -4.68 to -1.99 at kappa 1, -4.83 to +1.99 at kappa 4.
- Pooled over seeds 0 to 9, relievers, primary reading: grown 1.925 / 1.837, module-free 1.538 / 1.550. The
  module-free 1.538 at kappa 1 differs from the record's and decision 9.162's 1.56 (the probe's 1.5625) only through
  seed 5, kappa 1, whose relievers the probe redrew after a refused calibration while this script keeps the first
  crossing: 1.25 here against 1.5 in the probe (world_probe.json); the other nine worlds agree. At seed 8, kappa 4
  the negative control is likewise not the probe's (the probe redrew it): module-free 3.62 (exact p 0.049) against
  the probe's 4.25; that is the one control world at p <= 0.05 above. Reported, not interpreted.
- The three test files after the regeneration: `tests/test_planted_treatment_differentiation.py`,
  `tests/test_derived_relief.py`, `tests/test_documentation_process.py`: 112 passed in 420 s.
- Next: commit the page, its JSON and this log on `test1-rulings-1207`. Not pushed; the regenerated pages of the
  decision log are not this build's. When the build lands on `main`, the landing session updates row 9.162's status
  cell (which says the 7 December items are "ruled 7 December 2026, not built") and the 9.162 entry of
  `configs/decision_status.json` (its reason, "test 1's changes ruled on 7 December 2026 are owed as a build", and its
  `row_sha256`) to say the build landed, at the landed commit, with the page; then regenerates the pages in a commit
  of their own (the two-commit rule).

### Step 7.6: the review's findings checked and fixed (7 December 2026)

- Eighteen findings from three reviewers of `bd7d9d2b`, each checked against the code, `git log` or a run before it
  was acted on. All held; none changes a number. Fixed in `experiments/run_planted_treatment_differentiation.py`:
  the module docstring's quotes (the sign-blind derivation "2 yes", the module-free reading "that's a good control";
  "5.3: yes" is the potency arm's); the dated history of the control's description (`git log -S "opposes every
  module equally"`: removed by 632ae087 on 5 December 2026, not 7 December; the page of 5 December still said "in
  which no differentiation exists"), in the module docstring and the RULED_ON_7_DECEMBER item; the potency factors'
  stream (only the log-uniform distribution is the probe's; the stream is POTENCY_STREAM, not the probe's
  `[seed, 91000, 2]`, so the potency-varied numbers are not section 3.3's), in the docstring and CHOICES; the cause of
  the non-monotone dose response marked as the reading's inference in calibrated_dose's docstring; the page's gloss
  of the module-free reading (minus the cosine-weighted centred labels, so a compound relieves what the
  perturbations it is the opposite of induce); "own compound" and "by the row's relief" in the primary-table and
  per-class headers; the Run bullet's matched dose given its antecedent; the "Ruled on 7 December 2026" list
  introduced as "built here, with what stays unruled" and pointing to the section "What test 1 is said to show".
- In this log: 73 s for the page of 5 December (57 s was the first run at e888a50); the 1.538 against 1.56 note and
  the landing session's 9.162 status update added to step 7.5.
- Run to check the 1.538 finding: `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 2
  --seeds 5 8` into the session's scratchpad (not kept), code as at `bd7d9d2b` plus text-only edits: 4 worlds, exit
  0, 65 s. Module-free on the relievers at seed 5, kappa 1: 1.25 (exact p 2.5e-05); module-free on the control at
  seed 8, kappa 4: 3.62 (exact p 0.049). Synthetic worlds only; nothing on v5.
- Next: ruff, the three test files, commit the code and this log, regenerate the page with its own command
  (`PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 4`), check that only text,
  stamp and run time moved, commit the page.

### Step 7.7: the page regenerated after the review's fixes (7 December 2026)

- Text fixes committed at `6a24f4e4`. ruff: all checks passed. `tests/test_planted_treatment_differentiation.py` and
  `tests/test_derived_relief.py`: 47 passed in 98 s; `tests/test_documentation_process.py`: 65 passed in 196 s.
- `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --workers 4` (the page's own command):
  seeds 0 to 4, kappa 1 and 4, 10 worlds, exit 0, 216 s; stamp at commit 6a24f4e4 (clean). Synthetic worlds only;
  nothing on v5.
- Against the page at `bd7d9d2b` (JSON compared key by key): 16 differences, all in the stamp, the commit, the run
  times and the three changed text entries (two of RULED_ON_7_DECEMBER, one of CHOICES); no measured number moved.
  The Markdown differs in the same text and in the headers and bullets edited in step 7.6.
- Next: commit the page, its JSON and this log on `test1-rulings-1207`. Not pushed; on landing, the 9.162 status
  update of step 7.5 is owed.
