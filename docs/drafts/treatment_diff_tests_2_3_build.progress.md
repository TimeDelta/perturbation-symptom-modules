# Treatment differentiation, tests 2 and 3 of decision 9.162: build progress log

Working log for the engineering pass that builds the scoring code for tests 2 and 3 of decision 9.162 (test 2: the
model's derived relief against treatment distinctions that clinical guidelines draw; test 3: against item-level
effects reported by trials), checked on synthetic inputs only, so that the Fable sourcing passes have a fixed format to
deliver into. Engineering, not research (CLAUDE.md, "Models"): no external source is fetched or read, and no real
compound, guideline or trial is put into any file. Choices that 9.162 does not set are made parameters with defaults
and listed here and on the page as proposals for the owner, not decisions. Appended after each step.

## Step 1 (5 December 2026): branch

- Local branch `treatment-diff-tests-2-3-2026-12-05` from `origin/main` at `f7daf230`, in the agent worktree. Nothing
  pushed.
- Read row 9.162 and the 5 December 2026 additions to 9.131 ("Out for now" and "Built 5 December 2026") in
  `docs/open_decisions.md`, `mechanistic_pathway_learning/models/derived_relief.py`,
  `experiments/run_planted_treatment_differentiation.py` and
  `docs/drafts/planted_treatment_differentiation_build.progress.md`. What 9.162 sets for tests 2 and 3: (2) "whether
  the modules separate presentations that current guidelines treat differently, a known-answer check against knowledge
  outside the training labels"; (3) "whether each compound's derived relief profile matches published trial analyses
  that report effects per symptom item"; relief derived by route (b), nothing trained on relief. It sets no statistic,
  no tie rule, no coding of a guideline's ranking or of an item effect, no unit of comparison: each is open here.
- Next: read test 1's page and tests, the documentation registry and the docs index topics.

## Step 2 (5 December 2026): what the build reads, and the design

- Read `docs/generated/planted_treatment_differentiation.md` (its head), `tests/test_planted_treatment_differentiation.py`,
  `configs/documentation_registry.json` (the entries of test 1's page and log), `experiments/generate_docs_index.py`
  (TOPICS: test 1's page is under "Models, pilots and results"), `mechanistic_pathway_learning/documentation.py`
  (`provenance_stamp`; the stamp must sit in the first five lines and the generator's name in the first six), and the
  identifier conventions of `configs/curated_drug_targets.csv` (`perturbation_id`) and
  `configs/symptom_construct_additions.csv` (`target_symptom`), which the schemas name as the identifiers a sourced row
  carries. `configs/study_sheet_diagrams.json` depicts neither derived_relief.py nor test 1, and this build changes
  neither, so no diagram is touched.
- Baseline suite started at `f7daf230` in the background.
- Design. The two tests read derived relief from `derived_relief` over a model readout: the compounds' module drives
  [D, K], the induces links [K, S] and leaks [S], with the compound and symptom identifiers. The registered head has
  no such readout yet (9.131's addition of 5 December: route (b) "is not applied to the registered head"), so the
  readout is a JSON file of its own format, and the synthetic run builds one from a planted world. Files:
  - `mechanistic_pathway_learning/evaluation/treatment_differentiation.py`: what both tests share (the readout and its
    loader, the provenance columns and their checks, the rejection report, relief of a construct, the assignment null).
  - `mechanistic_pathway_learning/evaluation/guideline_distinctions.py` (test 2) and
    `mechanistic_pathway_learning/evaluation/trial_item_effects.py` (test 3): each its schema, loader and scoring.
  - `mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py`: the planted world and the synthetic rows.
  - `experiments/run_guideline_distinctions_test.py` and `experiments/run_trial_item_effects_test.py`: the pages
    `docs/generated/treatment_differentiation_guideline_distinctions.md` and
    `docs/generated/treatment_differentiation_trial_item_effects.md`, the JSON beside each, and the synthetic input CSV
    beside each as a worked example of the format.
- Test 2's unit (proposal): a contrast the guideline itself draws, two presentations and two treatments, both
  treatments coded in both presentations by the same guideline, where the guideline's order of the two treatments
  differs between the presentations; the model agrees when its relief difference of the two treatments shifts between
  the presentations the same way (the sign of the difference in differences), which cancels a treatment's overall
  potency and a presentation's overall relievability. Score: the share of contrasts agreeing, chance 0.5. Null: the
  treatments' relief columns permuted (as test 1 permutes relievers over classes).
- Test 3's unit (proposal): one analysis, one arm against one comparator in one trial report, its item effects coded
  as improvement; the model's profile is the derived relief of each item's construct for the arm's compound (minus the
  comparator's, 0 for placebo). Score: the Spearman correlation of the two over the analysis's items, averaged per
  compound; null: the compounds permuted over the analyses (so items every compound improves do not pass it).
- Next: write the shared module and its tests.

## Step 3 (5 December 2026): the baseline, and a message from the coordinator

- Baseline suite at `f7daf230` (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider -x`, the log
  untracked): exit code 0, every test passed. Its summary line was cut by the `-qq` the command was run with, so the
  counts are not recorded; the full suite before the commit will give them.
- The coordinator wrote, after a usage-limit pause, that no progress log had been saved and asked for one to be
  started. This log was already on disk with steps 1 and 2 when the message came (written from step one, as the brief
  asks); it is continued here, nothing in it lost.
- Next: write the shared module and its tests.

## Step 4 (5 December 2026): the shared module

- Wrote `mechanistic_pathway_learning/evaluation/treatment_differentiation.py`: `ReliefReadout` (the readout JSON,
  format `relief_readout/1`, with `measured_on` naming the graph and model run, and `synthetic`), its `relief`
  (derived_relief over constructs given as symptom identifiers, reading (weighting, opposition), default test 1's
  primary `joint`/`activation_fall`); `PROVENANCE_COLUMNS` (`source`, `locator`, `quote`, `read_on`, `read_by`,
  `saved_copy`, `second_sources`, `note`); `read_rows` (a missing or unknown column, an empty file, or a mix of
  synthetic and sourced rows raises `InputFormatError`); the row checks; `assignment_null` (exact at most 50,000
  permutations, else drawn, p = (1 + count) / (1 + draws), as test 1).
- Next: test 2's module, `mechanistic_pathway_learning/evaluation/guideline_distinctions.py`.

## Step 5 (5 December 2026): the two test modules

- `mechanistic_pathway_learning/evaluation/guideline_distinctions.py` (test 2): `GUIDELINE_COLUMNS`,
  `load_guideline_rows` (row checks: required cells, `direction` for/against, `tier` a whole number from 1 on a `for`
  row and empty on an `against` row, the identifier lists, provenance; across rows: one symptom set per presentation,
  one compound set per treatment, one source per guideline, one row per guideline, presentation and treatment; with a
  readout, identifiers it holds; with the bibliography, a sourced `source` that is one of its keys),
  `score_guideline_distinctions` and `GuidelineScoring` with every choice a parameter, and `CHOICE_PROPOSALS`.
- `mechanistic_pathway_learning/evaluation/trial_item_effects.py` (test 3): `TRIAL_ITEM_COLUMNS`,
  `load_trial_item_rows` (row checks: one compound per arm, arm and comparator differ, `effect` a finite number,
  `effect_measure` from a fixed list, `improvement_is` positive/negative, optional standard error and counts; across
  rows: one trial, arm, comparator, time point, scale, measure, sign convention and source per analysis, one row per
  analysis and item, one symptom set per scale and item), `score_trial_item_effects` and `TrialItemScoring`, and
  `CHOICE_PROPOSALS`.
- Next: the synthetic world, then tests.

## Step 6 (5 December 2026): the synthetic world, and a first look on it

- `mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py`: 6 modules, 18 symptoms (3 per module,
  distinct random sets, link 0.9, background 0.02, leak 0.05), 10 compounds (own module drive -3, a second -1 with
  probability 0.5, a raised third +1 with probability 0.3, jitter 0.1); the planted truth computed apart from derived
  relief (a patient's modules half active, the fall of the noisy-OR probability of a construct's symptoms under the
  compound's drive, as test 1's planted truth); readouts planted, noisy (drive sd 1, link-logit sd 1) and unrelated
  (another world's arrays). Guideline rows: 3 guidelines, 4 of 6 presentations and 7 of 12 treatments each (10
  compounds alone and 2 groups of two), tiers by the planted truth, `against` below -0.02, the last guideline its first
  tier only. Trial rows: 2 scales of 8 items (1 or 2 symptoms), 1 or 2 analyses per compound, an active comparator
  with probability 0.2, population every module half active, effect 10 x truth (arm minus comparator), plus a common
  item effect against placebo and noise.
- Seeds 0 to 2, defaults, every row kept by the loaders. Test 2: planted 0.96 / 0.96 / 0.91 (p 5e-05 each, 167 to 177
  contrasts), noisy 0.84 / 0.94 / 0.71, unrelated 0.28 / 0.53 / 0.47 (p 0.91, 0.46, 0.62). Test 3 with the common item
  sd 1.0 and noise sd 0.5: planted 0.39 / 0.69 / 0.58, and seed 0's p was 0.064, so the planted signal was weak.
- Test 3 over seeds 0 to 4, 2,000 draws: with no noise and no common effect the planted mean correlation is 0.70 to
  0.92 (derived relief and the planted truth differ in form, mostly in how they order items the compound barely
  touches); with the common item sd 0.5 and noise sd 0.3, 0.44 to 0.81, p at most 0.027. Those two are the synthetic
  defaults now. They are settings of the generator, not of the scoring.
- Next: the tests.

## Step 7 (5 December 2026): test 2's run script and tests

- `experiments/run_guideline_distinctions_test.py`: `--synthetic` (per world seed: rows through the loader, every
  choice on the planted, noisy and unrelated readouts, and the shuffled inputs under the defaults) writing
  `docs/generated/treatment_guideline_distinctions_synthetic.md`, its `.json` and the first world's rows as
  `docs/generated/treatment_guideline_distinctions_synthetic_rows.csv`; or `--input CSV --readout JSON` (sourced),
  writing `docs/generated/treatment_guideline_distinctions.md` and `.json`, with every rejected row on the page. The
  synthetic and sourced pages have separate default paths, so a sourced run does not overwrite the synthetic check.
  The synthetic page opens, under its title, with the sentence that the inputs are synthetic and nothing on it is
  evidence.
- `assignment_null` now gives p NaN when the observed score is NaN (every contrast tied and dropped), where it gave 0.
- `tests/test_guideline_distinctions.py`: 22 tests, all pass in 5 s. Among them: the planted truth recovered exactly
  when the guideline is coded from derived relief itself (score 1.0, p the smallest attainable, under both units); the
  planted world recovered by the planted readout (score at least 0.85, p at most 0.001, seeds 0 to 2) and not by an
  unrelated one; shuffled compounds over treatments (200 shuffles) at chance (mean score within 0.05 of 0.5, p at most
  0.05 in at most 10 per cent, mean p 0.4 to 0.6) and shuffled tiers at chance; every rejection reason reported on its
  line; a tiny synthetic run and a sourced run of the script.
- Margins of the shuffle test, checked in scratch over three seeds (200 shuffles, 200 draws): mean score 0.501, 0.509,
  0.517; share of p at most 0.05: 0.05, 0.08, 0.04; mean p 0.50, 0.49, 0.47.
- Next: test 3's run script and tests.

## Step 8 (5 December 2026): test 3's run script and tests, and a fix to its null

- `experiments/run_trial_item_effects_test.py`: as test 2's, writing
  `docs/generated/treatment_trial_item_effects_synthetic.md`, its `.json` and
  `docs/generated/treatment_trial_item_effects_synthetic_rows.csv` (synthetic), or
  `docs/generated/treatment_trial_item_effects.md` and `.json` (sourced). Two shuffles of the inputs: the arm compounds
  permuted over the analyses (redrawn while an analysis would get its own comparator as its arm), and each analysis's
  effects permuted over its items.
- `tests/test_trial_item_effects.py`: 17 tests. Among them: the correlations match scipy's (Spearman, Pearson, Kendall
  tau-b, with ties); the planted truth recovered exactly when the effects are coded from derived relief itself (score
  1.0, p the smallest attainable, both statistics); the planted world recovered (seeds 0 to 4, default noise: score
  above its null mean by more than 0.15, p at most 0.05; no noise: score at least 0.6, p at most 0.01); shuffled
  compounds at chance (200 shuffles: mean of score minus null mean within 0.03, p at most 0.05 in at most 10 per
  cent, mean p 0.4 to 0.6); shuffled items at chance; a profile every compound shares passes the items null and not
  the compounds null; every rejection reason on its line; a tiny synthetic run and a sourced run.
- Found in scratch (seed 0, 200 shuffles): the compounds shuffle scored above its null by 0.017 with p at most 0.05 in
  10.5 per cent. Cause: the null drew permutations that give an analysis its own active comparator as its arm (profile
  zero, correlation undefined, counted 0), which the observed assignment never can, so the null sat low. Fixed:
  `assignment_null` takes `allowed`, and test 3's compounds null keeps only permutations in which no analysis gets its
  own comparator; `own_rank` leaves the comparator out of the ranking. After the fix, seeds 0, 1, 2, 4: mean excess
  0.000, -0.003, -0.013, -0.012; share of p at most 0.05: 0.085, 0.055, 0.035, 0.03; the items shuffle 0.045, 0.06,
  0.04, 0.045.
- ruff clean on every new file; both test files pass (39 tests).
- Next: register the pages and this log, add the docs-index topic, run both scripts, then the generators and the suite.

## Step 9 (5 December 2026): the code committed, the runs started

- Committed locally at `6b020a51`: the four modules, the two run scripts, the two test files, this log registered as
  a draft in `configs/documentation_registry.json`, and the docs-index patterns (`docs/treatment_guideline_distinctions*.md`,
  `docs/treatment_trial_item_effects*.md`, `docs/treatment_diff_tests_*.md`) under "Models, pilots and results" in
  `experiments/generate_docs_index.py`.
- Started `PYTHONPATH=. python experiments/run_guideline_distinctions_test.py --synthetic --workers 4` (seeds 0 to 4,
  20,000 draws, 100 shuffles per world at 1,000 draws). Test 3's run follows it.

## Step 10 (5 December 2026): test 2's synthetic run

- `PYTHONPATH=. python experiments/run_guideline_distinctions_test.py --synthetic --workers 4` at `6b020a51` (clean
  stamp): seeds 0 to 4, every row of every world kept by the loader (68, 71, 69, 69, 68), worlds 34 to 134 s each.
  Wrote `docs/generated/treatment_guideline_distinctions_synthetic.md`, `.json` and `_rows.csv`.
- Under the defaults, mean score (sd) over the 5 worlds, chance 0.5, 173 contrasts on average: planted 0.942 (0.023),
  p at most 1e-04 in every world; noisy 0.803 (0.082), p 0.0012 to 0.026; unrelated 0.517 (0.159), p 0.91, 0.46,
  0.62, 0.43, 0.025 (one world of five at p <= 0.05).
- Every choice keeps the planted readout at 0.87 to 0.98 and significant in every world; `coding = for_against` is the
  weakest (planted 0.872, noisy 0.719, significant in 2 of 5 worlds), `unit = within_presentation` the highest on the
  planted readout (0.978). The unrelated readout stays between 0.497 and 0.614 under every choice.
- Shuffled inputs, 500 (100 per world, 1,000 draws): mean score 0.510 (sd 0.152), p at most 0.05 in 5.6 per cent,
  mean p 0.481.
- Registered the page as generated. Next: commit, then test 3's run.

## Step 11 (5 December 2026): test 3's synthetic run

- `PYTHONPATH=. python experiments/run_trial_item_effects_test.py --synthetic --workers 4` at `801059d6` (clean
  stamp; the code is unchanged since `6b020a51`): seeds 0 to 4, every row of every world kept (117, 108, 104, 114,
  97), 15 analyses per world on average. Wrote `docs/generated/treatment_trial_item_effects_synthetic.md`, `.json` and
  `_rows.csv`.
- Under the defaults, mean score (sd) over the worlds against the mean null mean: planted 0.622 (0.138) against 0.212,
  p 0.037, 5e-05, 5e-05, 5e-05, 0.0042; noisy 0.368 (0.139) against 0.118, p at most 0.05 in 4 of 5; unrelated -0.087
  (0.109) against 0.014, p 0.21 to 1. The null mean is above 0 because of the item effect every compound shares,
  which is what the compounds null is for; under the items null it is 0.000.
- Every choice keeps the planted readout significant in every world: Pearson 0.706, Kendall 0.510, `own_rank` 2.69
  against a null of 5.39 (10 compounds), `per_analysis` 0.644; the readings differ by at most 0.014 on the planted
  readout.
- Shuffled inputs, 500 each (1,000 draws): compounds permuted, mean score 0.199 against a mean null mean 0.212, p at
  most 0.05 in 4.8 per cent, mean p 0.533; items permuted, mean score 0.000, null mean 0.001, p at most 0.05 in 3.0
  per cent, mean p 0.502. No shuffled row was rejected.
- Registered the page as generated. Next: commit, the generators, the full suite.

## Step 12 (5 December 2026): the generators and the full suite

- Committed test 3's page at `eb4c4b4e`; ran `generate_status.py`, `generate_decision_history.py`,
  `generate_amendment_history.py`, `generate_registered_core.py`, `generate_file_index.py` and
  `generate_docs_index.py` (the clone is not shallow: 207 decisions over 372 versions, 7 amendments); the docs index
  files this log and both pages under "Models, pilots and results". Committed at `07930c67`.
- Full suite at `07930c67`: 1 failed, 3272 passed, 51 skipped (27 min). The failure:
  `tests/test_documentation_process.py::test_the_code_names_only_items_the_registration_holds`, because a fictional
  rating-scale item in `tests/test_trial_item_effects.py` was labelled with the word item and a number, which the guard
  reads as an amendment item of `docs/preregistration.md`. Relabelled `q0`. `tests/test_documentation_process.py`
  and both new test files then pass (104 tests). The synthetic generator's item labels are written by an f-string and
  the guard reads only code, so they are left as they are.
- Next: commit, and the full suite again at the head.

## Step 13 (5 December 2026): the full suite passes; the proposals for the owner

- Full suite at `2e35a245` (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`): 3273 passed, 51
  skipped, exit 0. Nothing pushed.
- Proposals for the owner, none of them a decision (each is a parameter, its default proposed and the alternatives
  built; both synthetic pages list them under "Choices for the owner" and run every alternative):
  - Both tests: the reading of derived relief, `joint` / `activation_fall` (test 1's primary, already the owner's open
    choice from test 1).
  - Test 2: unit `interaction` (two presentations, two treatments whose order the guideline reverses or breaks; the
    sign of the model's difference in differences), against `within_presentation`; coding `ordinal` (`against` below
    every tier), against `first_tier` and `for_against`; tier distances never read; unlisted `missing`, against
    `below_every_listed` (a guideline's silence read as not preferring); ties `half` (tolerance 1e-12), against `drop`
    and `disagree`; aggregate `per_guideline`, against `per_contrast`; null `treatments`, against `presentations`;
    group relief `mean`, against `max`; guidelines that disagree scored as each draws them, their conflicts counted.
  - Test 3: unit one analysis (one arm against one comparator, one time point, one scale); effect coding as reported
    with its sign turned by `improvement_is`, one measure within an analysis; comparator subtracted, placebo and no
    treatment as zero drive; correlation `spearman`, against `pearson` and `kendall`; `min_items` 3; undefined
    correlation `zero`, against `drop`; statistic `mean_correlation`, against `own_rank`; aggregate `per_compound`,
    against `per_analysis`; null `compounds` (no analysis given its own comparator), against `items`; standard errors
    kept, not used.
  - Formats: `source` a key of `docs/references.bib` (checked in a sourced run), a file wholly synthetic or wholly
    sourced, the fixed `effect_measure` list, the readout format `relief_readout/1` and the sourced pages' paths
    (`docs/generated/treatment_guideline_distinctions.md`, `docs/generated/treatment_trial_item_effects.md`), apart
    from the synthetic pages.
- Not done here: the status cell of 9.162 in `docs/open_decisions.md` still says "tests 2 and 3 being sourced"; it is
  not edited, since what to record there is the owner's and the session's to confirm.
