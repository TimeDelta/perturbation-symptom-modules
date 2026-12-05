# Code review wave 7: working log (5 December 2026)

Engineering pass on Opus 5.5 (not research: no outside source is read). A correctness review of every `.py` and `.sh`
file changed on `origin/main` since `9a16108` (wave 6 landed, 28 November 2026), read at `f7daf230`. Branch
`code-review-wave7-2026-12-05` from `origin/main` at `f7daf230`. Committed locally, not pushed.

Rules of the pass: a bug is fixed here only when the fix is output-neutral (no registered value in
`configs/registered_rules.json`, no number on a committed page under `docs/generated/`, no decision's behaviour
changes); a stale comment or docstring is always fixed. Every other bug goes to
`docs/drafts/code_review_findings_for_the_owner_2026-12-05.md` with file, line, failure case and what a fix would
change. The 27 findings and seven other items of `docs/drafts/code_review_findings_for_the_owner_2026-11-28.md` are
not reported again. A study-sheet diagram that a fix touches is not stamped; its widget id goes in the report.

## Log

- 2026-12-05, step 1: branch created from `origin/main` at `f7daf230`; `git diff --stat 9a16108 origin/main -- '*.py'
  '*.sh'` lists 135 files, 17,163 lines added. Recorded reviews since `9a16108`: none of the code-review kind (`git log
  9a16108..origin/main` holds no "review fixes" commit; the fixes it does hold, `392ad24b` and `2bbccf2e`, are a Fable
  reading's faults and the growth check's own fixes, not a review). The wave 6 draft was read; its 27 findings touch
  three files in scope (`build_physiology_graph.py:620`, `load_open_targets_statements.py:178`,
  `assemble_evidence_table.py:399`), which are not reported again. This log and the findings draft registered as
  drafts. Next: the library code under `mechanistic_pathway_learning/`, then `experiments/`, `scripts/`, the hook,
  and the scripts kept with dated records.
- step 2: the review split four ways. Three reviewer agents (Opus, engineering, report-only, each with its own
  findings file and progress log in the session's scratchpad, `reviewA/`, `reviewB/`, `reviewC/`): (A) the planted
  head checks and their rerun; (B) the growth check, the module readout test, the treatment differentiation check and
  `derived_relief.py`; (C) `experiments/report_build_exclusions.py` and the scripts kept with dated records. This
  session reviews the library code under `mechanistic_pathway_learning/`, the remaining `experiments/` files,
  `scripts/*.sh`, the Stop hook and the tests of those, and verifies every finding the agents return before acting on
  it. Next: `mechanistic_pathway_learning/graph/siletti_cluster_classes.py`.
- step 3 (read): `graph/siletti_cluster_classes.py`, `graph/brain_expression_descriptors.py`,
  `graph/brain_expression_weights.py`, `graph/peripheral_cell_classes.py`, `graph/build_physiology_graph.py`,
  `models/exposure_ramp.py`, the four evidence modules (`assemble_evidence_table.py`, `curated_label_events.py`,
  `load_monogenic_phenotype_annotations.py`, `load_open_targets_statements.py`), and the builders that call them
  (`experiments/build_brain_expression_descriptors.py`, `build_cell_class_weights.py`, `build_dopaminergic_expression.py`,
  `write_expression_tables.py`, `write_descriptor_column_doc.py`, `check_hpa_downloads.py`, `measure_ambient_rna_hpa.py`,
  `run_exposure_ramp_pilot.py`, `run_main_model_batch.py`, `make_explanatory_figures.py`,
  `fetch_record_identifier_crosswalk.py`) and `scripts/fetch_raw_sources.sh`, `scripts/rebuild_data_layer.sh` (diffs).
  Checked: the 46 + 2 cluster types and 17 classes the comments state (counted from the dict: 46 keys, 17 values, 2 in
  no class); `sider_disqualification_reason` against the OnSIDES `qualify_ingredient` order (same order and names);
  `hpa_factor_ncpm_per_cpm` (step x reads / 1e6, correct); `left_out_counts` against its callers; the removed symbols
  `add_dopaminergic_class` and `DOPAMINERGIC_CLASS_COLUMN` (no live reference left); the rebuild's new report step and
  its exits. No finding yet in these. Next: the documentation scripts (`generate_status.py`, `generate_docs_index.py`,
  `check_study_sheet_diagrams.py`, `extract_study_sheet_reads.py`, `build_study_sheet_copy.py`,
  `check_decision_status.py`) and the Stop hook.
- step 4 (read): the documentation scripts, `experiments/check_decision_status.py` (new), `generate_status.py` (the
  sort and the badge), `generate_docs_index.py`, `check_study_sheet_diagrams.py` (copy checks and `--revision`),
  `extract_study_sheet_reads.py` (new), `build_study_sheet_copy.py` (new), with
  `tests/test_decision_status_current.py`, `test_study_sheet_copy_current.py`, `test_study_sheet_diagrams_current.py`,
  `test_docs_index.py`, `test_decision_log_integrity.py`, `test_fetch_raw_sources_guards.py`,
  `test_fetch_trust_anchor.py`, `test_brain_expression_descriptors.py`, `test_brain_expression_weights.py` (diffs).
  The copy builder's placeholder and revision patterns agree with the checker's (`last from revision N,`); the badge's
  counts come from `decisions()`. No finding.
- step 5 (read and reproduced): `.claude/hooks/study_sheet_edit_guard.py` and `tests/test_study_sheet_edit_hook.py`.
  Finding: in `events_of_call`, a batch operation on a registered widget (a verb other than create) is logged as an
  "edit" whatever the connector answered, while an update counts only with the outcome "published"; the module
  docstring did not mention the batch-operation case at all. Reproduced (scratchpad `repro_hook_batch.py`): a batch
  answered `{"verdict": "deny"}`, and one whose ack's outcome is "staged", each log an edit, so the Stop hook holds
  the turn once with nothing to settle. Fixed here: the docstring, which now states the case as the code has it. Not
  fixed: the code, because the connector's per-operation ack format for a batch update is not documented in the
  repository (the connector's `topic.editing` guide does not give it), and narrowing the test could miss a real edit,
  which is worse for a guard than a false hold; listed for the owner. Next: wait for the three reviewers; meanwhile
  register this log and the findings draft.
- step 6: this log and `docs/drafts/code_review_findings_for_the_owner_2026-12-05.md` registered as drafts in
  `configs/documentation_registry.json`; `experiments/generate_docs_index.py` gains the topic pattern
  `docs/code_review_wave*.md` (the findings draft matches the existing `docs/code_review_findings_*.md`). The three
  reviewer agents stopped on a usage limit before finishing; their findings files and progress logs are on disk in the
  scratchpad. The session's turn resumed after the limit reset (the coordinator's message); next: read each reviewer's
  log and findings, and restart each from its last logged step.
- step 7: all three reviewers resumed with their context (SendMessage), each pointed at its own progress log's last
  step: A at decisions 9.159 and 9.160 and `run_planted_head_checks_rerun.py`; B at
  `tests/test_planted_treatment_differentiation.py` and the generated pages; C at the variant graphs' keys, the report
  sources and the record scripts. Meanwhile: read the findings each has logged so far and verify them.
- step 8 (verified and fixed): reviewer A's A1, checked against the code: `LinkCheckHead` starts every parameter at a
  fixed value except the hard-concrete gates (`HardConcreteNodeGate`'s `initial_log_alpha_noise`), so the sigmoid arm
  at churn 0 draws nothing and its three restarts are one fit; the page's restart Jaccard 1.00 (0.00) for that row is
  by construction (the reviewer read the identical objectives in `docs/generated/planted_head_checks.json`). The
  docstring of `experiments/run_planted_head_checks.py` said the restarts vary "the parameters' start": corrected. The
  page is not regenerated (its numbers are right; the note goes to the owner). Reviewer B's F1 to F3, checked: in
  `experiments/run_planted_module_readout_test.py` the module docstring named "the first readout" where `render`
  reports the `menu` readout (READOUTS[0] is the control since 30 November), and put the AUROC under "on the test
  perturbations that reach it" where `fit_and_score` scores it on every test row; `weighted_statistic`'s docstring said
  equal weights give the unweighted statistics, false for the median at an even count (lower middle against the mean
  of the two). All three docstrings corrected; a test added
  (`tests/test_planted_module_readouts.py::test_equal_weights_give_the_unweighted_median_only_at_an_odd_count`).
  Both runner files are depicted by study-sheet diagram `e14e5c78-5ab9`, whose guard now fails; not stamped (the
  brief). Reviewer C's F1 and F2 (`experiments/report_build_exclusions.py`, the drug-entry "(kept)" row and the two
  overlapping sign-override rows) checked against `graph/drug_entry_nodes.py:259-265` and
  `graph/build_physiology_graph.py:436-463`: both hold; the committed page builds neither section. Their fix waits
  for C's remaining findings on the same file. Next: wait for the reviewers.
- step 9 (verified and fixed): B's F4, `experiments/run_planted_growth_check.py`: the head paragraph said the true
  modules' signs are the flip on the training profiles; since `2bbccf2e` they are the planted signs, the flip on the
  full largest training set (lines 655-656, used at line 957); the random groups' are on the P training profiles
  (line 1007). Docstring corrected. B's F5, `experiments/run_planted_treatment_differentiation.py`: the negative
  control was said to oppose every module equally; B's reproduction, rerun here at 120 nodes, gives a planted drive
  of 0.56 to 1.28 times beta across modules (B: 0.44 to 3.09 at 600 nodes), because each module's sources spill onto
  the others. Module docstring and `every_module_relievers` corrected; test
  `test_the_negative_controls_drive_is_not_equal_across_modules` added. A's B1,
  `experiments/run_planted_head_checks_rerun.py` `kept_by_price`: the subset code is greedy (stops at the first link
  that does not pay) but the docstrings and two strings printed on the page called it exact; A's reproduction on the
  committed JSON, rerun here: world 0 at P 300 under `b: subset_code, uniform, P_kept (min)`, the greedy keeps 9 (8
  strong out) and the exact minimum 11 (6 strong out). Wording corrected in the module docstring, `kept_by_price` and
  the two page strings (no number changes; the committed page keeps the old wording until it is rerun); test
  `test_the_subset_code_is_greedy_and_stops_at_the_first_link_that_does_not_pay` added. The exact solution changes
  page numbers: for the owner (9.160 does not say how the code is solved). C's F3 to F5 read; to verify with the rest
  of C's findings on `report_build_exclusions.py`. Next: wait for the reviewers' handbacks.
- step 10 (B's handback, verified and fixed): B found nine (F1 to F9), none changing a committed number. F6: three
  openings (`models/derived_relief.py`, `experiments/run_planted_treatment_differentiation.py`,
  `tests/test_derived_relief.py`) put "derived, no relief labels trained" in the owner's mouth; row 9.162 records the
  answer as "3 b". Reworded so the quotation is "3 b" and the gloss is outside it. F7:
  `differentiation`'s p, past EXACT_PERMUTATION_LIMIT (9 classes and up), was the share of drawn assignments at or
  below the observed one, with the observed assignment not among them, so p could be 0 while the docstring said it was
  included; now (1 + count) / (1 + draws), as `pooled_differentiation` does; the exact branch (8 classes, the committed
  runs) is unchanged; test `test_a_drawn_null_counts_the_observed_assignment_in`. F8: the growth check's arm list
  still called `effective_n` and `description_length` open; a dated sentence says 9.161 (g) and (h) ruled them on 4
  December (read in row 9.161). F9: the readout page writer read the planted ceiling from READOUTS[0] and the mixture
  table from `menu` whatever `--readouts` ran; now the ceiling comes from the first readout run and the table is left
  out when `menu` was not run; with the default readouts the page is byte-identical to main's writer on synthetic runs
  (scratchpad `compare_render.py`); test `test_the_page_reads_the_planted_ceiling_whichever_readouts_were_run`. The
  unused `test_rows` at `tests/test_planted_growth_check.py:461` is left (not a fault). Next: A's and C's remaining
  findings.
- step 11 (A's B2, B3, N1, verified and fixed in `experiments/run_planted_head_checks_rerun.py`): two sentences the
  page prints were stale, the data-chosen rate said to run under the uniform prior in layer 1 (`static_price_arms`
  makes one arm per prior; only layer 2's arm is uniform; the module docstring's (c) likewise) and the joint fits said
  to stop on the loss (since `de9b9da9` they stop on the objective, loss plus activation price, as `joint_fit` says);
  `MOSTLY_OPEN_LOG_ALPHA`'s comment gave the expected gate at log alpha 2 as about 0.82, where
  `HardConcreteNodeGate.expected_gate` gives 0.857 (computed here); the "same arm in training" text bounded the
  subset code's derivative against the rate's within 0.1 nat "while 5 or more links are expected open", which needs 5
  or more closed too (computed here: 0.117 nat at k = 4 and at k = 188 of 192). All four are text; no number moves.
  Not fixed: A's B4 (the committed rerun page's layer 1 is the fit before `de9b9da9` added the activation price, while
  the docstring it points to describes the fit with it; deliberate per `layer1_refit_2026-12-03.md`, but the page
  carries no note) goes to the owner, since a note or a re-render means writing the page again. Next: A's and C's
  handbacks.
- step 12 (A's handback): A confirms B1 to B4 and N1 to N4 as logged. A's note that
  `tests/test_planted_head_checks_rerun.py::test_the_subset_code_keeps_links_while_the_next_ones_code_length_is_paid`
  pins the greedy answer (keeping all twelve links scores 50.5 against 47.5 for one) is right; the test describes the
  greedy and now agrees with the corrected docstring, and it goes into the owner's finding on B1 as the test to change
  with an exact solution. N3 fixed: the smoke test of `tests/test_planted_head_checks.py` asserted only that recall is
  not None (always so); it now checks recall and precision against the open and planted counts. N2 (the rerun's
  unflipped and flipped reversal rows are the same by construction, unstated on the page) goes to the owner with B4.
  N4 (a window of 40 differences against 39) is immaterial and left. Next: C's handback.
- step 13 (C's F1 to F6 and the weak tests, `experiments/report_build_exclusions.py`, verified and fixed): each
  checked against its writer: F1 at `graph/drug_entry_nodes.py:259-265` (a drug with no seed present is in both
  lists); F2 at `graph/build_physiology_graph.py:436-463` (the skipped count is per edge, and an override no edge took
  is also "never matched"; a plain self-interaction is a self-loop too); F3 at
  `evidence/faers_disproportionality.py:114-148` (`reactions_on_a_symptom` runs over the drug's list and the crosswalk
  background, so the derived row could be negative, reproduced in the new test); F4 (every MGI, SFARI and
  cross-species key the report reads dates from the writers' first commits of 24 October 2026, read with `git log -S`,
  so an absent key is a 0); F5 (the per-reason keys `not_read:`, `allele_not_read:`, `model_not_read:`,
  `row_dropped:`, `row_not_read:` and the two oxidative lists were never shown); F6 (the v5 step names carry " (fine
  constructs)" in `scripts/rebuild_data_layer.sh`). Fixed: rows relabelled (F1, F2, self-loop); the FAERS derived row
  dropped with a note (F3); `RecordedKey.zero_when_absent` and a new `RecordedPrefix` (F4, F5), the cross-species
  sources now reading each builder's own keys with a note that the paired sources share one builder's counts (found
  while checking F4: FlyBase classical and RNAi, ZFIN mutant and morpholino, WormBase variation and RNAi);
  `STEP_NAME_OF_TABLE` (F6); "None found." now "None listed." with a sentence that the list is kept by hand. The page
  written from no processed data differs from the committed one only in text (two step names, three notes and their
  pointers, the gaps lines; no number); the committed page is left to the next rebuild. Tests: the vacuous halves at
  `tests/test_report_build_exclusions.py` (the "never-above" note check and the empty gap loop) replaced by live
  checks; seven tests added. The key check (C's third weak test) now also checks the prefixes; its generic-key
  weakness is noted, not changed. Not fixed: SFARI's `rows_in_models_not_read` skips the models dropped for "model
  type and allele type disagree" (`sfari_mouse_models.py:233-235`), a count in a build output, for the owner. Next:
  C's handback, then the findings draft.
- step 14 (C's handback and the findings draft): C confirms F1 to F6 and the weak tests as logged, and adds R1 to R6 on
  the scripts kept with dated records (R6 none). R2 checked here (`run_batch.sh` passes 11 to `pooling_worlds.py`,
  whose comment says 6) and R5's docstring line read (line 25, "1.15 runs past 5 in one world"); the others rest on C's
  reruns. Dated records are not rewritten, so R1 to R5 go to the draft's other items and the commit message as stale
  comments not fixed. The 14 uncommitted files C saw in the worktree are this pass's own fixes. Also corrected: the
  sentence the treatment-differentiation page writer prints for the negative control ("in which no differentiation
  exists"), to the exchangeability reason B's F5 gives; the committed page keeps the old sentence until it is written
  again. The draft's findings are written: 4 (1 medium: the greedy subset code; 3 low: the rerun page's layer 1 and
  stale sentences, the negative control's construction, SFARI's `rows_in_models_not_read`), with the other items.
  Next: generators, full suite, commit.
- step 15 (generators, suite, commit): the five generators and the docs index run (stamps only, then the status page
  and the file index again once the two drafts were staged). Full suite (`set -o pipefail; PYTHONPATH=. python -m
  pytest -q -p no:cacheprovider`): 3244 passed, 51 skipped, 2 failed: the registry check, which wanted the two drafts
  tracked (passes once they are staged, with `tests/test_documentation_process.py` and `tests/test_docs_index.py`
  rerun: 78 passed), and `tests/test_study_sheet_diagrams_current.py` for diagram `e14e5c78-5ab9`, which depicts
  `run_planted_head_checks.py` and `run_planted_module_readout_test.py`, both changed here; not stamped, as the brief
  says, for the session to check. Committed locally on `code-review-wave7-2026-12-05`; not pushed.
