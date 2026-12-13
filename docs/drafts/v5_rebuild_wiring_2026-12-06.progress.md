
## Step 1: decision 9.92 (c), the statin flags (done, commit 7c203575)

- Read row 9.92 in full. Status cell on main: "(a) to (d) ruled 4 December 2026, not built (`scripts/rebuild_data_layer.sh`,
  and pitavastatin's wiring as a perturbation); (e)'s Fable search parked ...".
- `git show --stat b35038d8`: touches docs/drafts/rebuild_wiring_2026-12-04.progress.md, experiments/build_label_selection.py,
  experiments/report_build_exclusions.py, scripts/rebuild_data_layer.sh. All within the allowed list.
- `git cherry-pick b35038d8`: only conflict the modify/delete of docs/drafts/rebuild_wiring_2026-12-04.progress.md;
  resolved by `git rm`. Every name the added comments use exists here (configs/statin_trial_negatives.csv,
  apply_statin_trial_negatives in experiments/build_label_selection.py, load_experiment_data in
  mechanistic_pathway_learning/evaluation/experiment_data.py).
- Correction made in the same commit: the two report strings of experiments/report_build_exclusions.py said the
  rebuild passes the statin flag "since 4 December 2026"; on main it passes it from this commit, so they now say
  "since 6 December 2026". The message carries the cherry-pick note.
- tests/test_label_negative_sources.py and tests/test_report_build_exclusions.py: 48 passed.
- Next: step 2, `git show --stat e3fd235d`.

## Step 2: decision 9.92 (a) and (b), the Phenopacket counts step (STOPPED)

- `git show --stat e3fd235d` touches, besides the allowed files (scripts/rebuild_data_layer.sh,
  experiments/build_label_selection.py, experiments/report_build_exclusions.py, tests/test_label_negative_sources.py,
  docs/drafts/rebuild_wiring_2026-12-04.progress.md), two files outside the list:
  - configs/symptom_minimum_assessment_age.csv: the `status` column of every row changes from "the owner's to
    confirm" to a record of the approval of 4 December 2026 (no age changes; the commit message says the reader uses
    neither column);
  - mechanistic_pathway_learning/evidence/phenopacket_store.py: one docstring sentence, "the table is the owner's to
    confirm" becomes "the owner approved the table as proposed on 4 December 2026, decision 9.92 (b), where until then
    it was theirs to confirm".
- The procedure says to STOP the step on extra files, so e3fd235d is not cherry-picked.
- Read-only check (`git merge-tree --write-tree --merge-base e3fd235d^ HEAD e3fd235d`): it would conflict on the
  progress log (modify/delete, as expected) and on experiments/report_build_exclusions.py (the label-selection note
  whose date step 1 changed from 4 to 6 December 2026); scripts/rebuild_data_layer.sh merges cleanly at this point.
- Next: step 3, regenerate docs/generated/build_exclusions.md (its statin line only can change, step 2 being stopped).

## Step 3: docs/generated/build_exclusions.md regenerated (done, commit 0ffd843e)

- `PYTHONPATH=. python experiments/report_build_exclusions.py` (no data/processed here: "3 of 49 sections built; 0
  gaps", as on the page it replaces, which was written at 4fe6ee8 on 5 December 2026 without data either).
- The statin "Stage" line now reads "which the rebuild passes to the two v5 selections alone, with
  --admit-class-extrapolation (decision 9.92 (c), since 6 December 2026)". The Phenopacket lines still say no step
  runs the counts script, which is true on this branch since step 2 stopped.
- The page also took up generator and script changes made since 4fe6ee8 (v5 step names, shared FAERS and
  cross-species notes, gaps-list wording).
- Next: step 4.

## Step 4: the fine stage's trial-outcome step reads v5 (done, commit 961fcc9f)

- scripts/rebuild_data_layer.sh: `--evidence-dir "$processed/evidence_full_v4"` -> `"$processed/evidence_full_v5"`
  for experiments/fetch_clinicaltrials_outcomes.py (its docstring lines 13-14: v5 for the fine level, v4 only with
  --symptom-level coarse). Comment rewritten: v5 compounds, per-drug cache, dated history ("Until 6 December 2026 this
  step read evidence_full_v4, ..."), and the /api/ robots question 9.92 leaves to the owner (the fetcher imports API
  from experiments/fetch_clinicaltrials_adverse_events.py, `https://clinicaltrials.gov/api/v2/studies`).
- tests/test_clinical_trial_outcomes.py: new test
  test_the_fine_stage_of_the_rebuild_reads_the_v5_evidence_table_in_every_step. Run BEFORE the fix: FAILED ("Extra
  items in the left set: '\"$processed/evidence_full_v4\"'"). After: 8 passed. bash -n passes. The step was not run.
- Checked: the preflight (experiments/check_rebuild_inputs.py) has no entry for this output, so a v4-built
  clinical_trial_outcomes on a disk is kept by the skip rule until deleted (said in the commit message).
- Next: step 5, the v5 carrier table (read item 37j, the placeholders, the script comments, data_sources.md line 88).

## Step 5: the v5 carrier table (done, commit 30b79c1c)

- Read: docs/preregistration.md "How to read the placeholders" and item 37j ("Every carrier identity, share, free
  fraction and acid dissociation constant still to be sourced is `[P 14]`"); scripts/rebuild_data_layer.sh around the
  drug-entry steps (the v3/v4 label fetches are shared steps; v3 and v4 tables committed, written by hand) and the v5
  graph step (read `--carrier-table configs/drug_plasma_carriers_v4.csv`); docs/data_sources.md openFDA row (line 88).
- Precondition (i): `git grep drug_plasma_carriers_v4` and carrier-table across docs/ configs/ experiments/ scripts/:
  no row, comment, record or registration says v5 keeps v4's table on purpose (mentions are the v4 steps, the
  drug-exposure table generator's constant, exploration_queue item 17's description, label_source_review's v4 note,
  two November/December records). Holds.
- Precondition (ii): fetch_fda_label_protein_binding.py takes --evidence-dir (cache under data/raw/fda_labels);
  scope_label_plasma_binder_coverage.py takes --evidence-dir, --carrier-table, --document. Holds.
- Uniform method: the reader changed once after the v4 table (cf396f30, 14 October 2026, subject guard), whose message
  says "a regression over all 39 recorded carrier sentences changes nothing"; the v4 table's last commit is 47a3f375
  (11 October). Not re-verified here (no label cache on this disk).
- Added two fine-stage steps after the v5 evidence-table step (marker data/raw/fda_labels/.complete_v5; output
  configs/drug_plasma_carriers_v5.csv with page docs/generated/label_plasma_binders_v5.md) and pointed the v5 graph
  step at the v5 table. Placed before the reliability-weighted table so it does not touch the lines e3fd235d changes.
- Tests: tests/test_check_rebuild_inputs.py's "all outputs under data/" now allows that one committed table by name;
  my step-4 test strips quotes (the bash -c fetch names the directory unquoted). Rebuild tests 66 passed;
  tests/test_documentation_process.py + tests/test_decision_log_integrity.py: 74 passed.
- Page not registered: an entry for an untracked file fails
  test_every_tracked_document_is_registered_and_every_entry_is_tracked ("registered but not tracked by git").
- Next: step 6, the preflight.

## Step 6: the rebuild preflight (done, commit b055b6eb)

- step_outputs expands `$graph` from the `for graph in ...; do` words and the evidence_build steps at each
  `evidence_build "<suffix>"` call (in run order); raises ValueError on a form it cannot read. Real script: 72 step
  outputs, 72 resolved, dynamic []. Other loops in the script (one-line `for pass`, `for shard`, `for required`) are
  tracked for nesting only.
- Inputs confirmed by grep of the build code: human_gem_corrections.csv, curated_edge_sign_overrides.csv,
  admitted_receptor_g_alpha_coupling.csv read by build_physiology_graph.py (defaults; the graph_full step passes
  none of the flags) -> new "graph_full" key (couplings moved out of "neuronal": build_neuronal_graph_variant.py does
  not read them). curated_dead_end_mechanisms.csv and curated_alternative_members.csv: build_neuronal_graph_variant.py
  defaults (and build_cell_class_weights.py for the second) -> "neuronal". drug_plasma_carriers.csv: v3 drug graph
  (default --carrier-table); drug_plasma_carriers_v4.csv: v4 and v4_enzymes graphs; neomorphic_alleles.csv: v5 drug
  graph (--neomorphic-alleles) and the v5 assembler (default under --allele-perturbations). None dropped. Keyed per
  graph rather than under "drugs" to avoid false refusals.
- Not listed: the v5 carrier table (not in the tree until committed). build_node_descriptors.py also reads the
  Human-GEM corrections; its outputs (node_descriptors/...) hold "neuronal" but not "graph_full", so a corrections
  change is not flagged there (noted, not changed: outside the listed set).
- docs/file_index.md (generated) will differ: check_rebuild_inputs.py now names two more docs/ CSVs.
- Tests: tests/test_check_rebuild_inputs.py 58 passed.
- Next: step 7, scripts/rebuild_v5_job.sh.

## Step 7: scripts/rebuild_v5_job.sh (done, commit 5a358d30; not registered)

- Model: runs/fetch_raw_sources_job.sh in the main checkout (read only; runs/ is not in git) and docs/job_harness.md.
- Stage names from scripts/rebuild_data_layer.sh's own argument handling: `stage="${1:-graphs}"`, blocks for graphs,
  slice, descriptors, fine, brenda.
- Delete stage: the mapper writes the table on every run (map_brenda_regulation_to_graph.py line 205, pairs.to_csv),
  so the preflight would refuse stage 4 on every output holding "neuronal" regardless of a content change -> delete
  unconditionally: the brenda message's six directories, plus graph_full_neuronal_split_binders_drugs_v5 and the
  per-node tables node_descriptors/full_neuronal_* and cell_class_weights/full_neuronal_* (brain-expression tables
  belong: the preflight's "neuronal" key matches them and the descriptors stage rewrites them). The slice's
  graph_neuronal is not deleted (header says the job stops on it).
- Gap found (not fixed; the brenda stage's message lives in scripts/rebuild_data_layer.sh): its DOWNSTREAM list omits
  the v5 drug graph and the per-node tables.
- Checks: bash -n OK; DRY_RUN=1 exit 0, six stages in order, runs/ not created; resume_jobs.sh's case pattern
  (&&, |, ;, >, <, $(, backtick, quotes) does not match "bash scripts/rebuild_v5_job.sh".
- Next: step 8, row 9.92's status cell and configs/decision_status.json.

## Step 8: the decision log (done, commit 6eb764ba)

- Row 9.92, status cell, one uniquely-anchored replacement (anchor asserted to occur once): "(a) to (d) ruled 4 December
  2026, not built (`scripts/rebuild_data_layer.sh`, and pitavastatin's wiring as a perturbation)" -> "(a) to (d) ruled
  4 December 2026, not built: since 6 December 2026 `scripts/rebuild_data_layer.sh` passes (c)'s flags, ... (commit
  7c203575), and (a) and (b)'s Phenopacket counts step and flags are not yet in it; pitavastatin's wiring as a
  perturbation is not built". Written for (c) alone because step 2 stopped. The open questions are unchanged word for
  word. Nothing about rule 14.
- configs/decision_status.json via `check_decision_status.py --set 9.92 owner "..."`: class kept, build clause updated.
- tests/test_decision_log_integrity.py + tests/test_decision_status_current.py: 18 passed.

## Study-sheet guard (no stamp, no doc edit)

- `pytest tests/test_study_sheet_diagrams_current.py`: 2 failed, 60 passed. Both on
  `file:scripts/rebuild_data_layer.sh` (no decision row they depict changed; 9.92 is depicted by none):
  - d282955a-f81a "From perturbation to symptom score in seven stages" (built): shows "As built: v5 drug graph of 12 Nov
    (49,864 nodes), with 9.117 and 9.121, before 9.112", "2. Graph build, six steps / full, manganese, neuronal,
    gene/protein split, / plasma binders, drug entry and neomorphic allele nodes (v5)", "6. Labels / Drug, monogenic,
    curated labels / Counted-once PU loss". Stays true: it describes the build of 12 November, and nothing was built.
  - 64d7b2e6-81e2 "Seven stages, as decided (9.117, 9.121)": shows "Ruled 8 to 24 Nov, not built", the same stage-2
    and stage-6 text, and "plasma carriage weighs a sequesters edge (item 37j)". Stays true: the v5 carrier table
    changes which drugs get a carrier edge, not the stage or the rule it shows; the labels box names no source of
    negatives.

## Final

- Committing this log. Test summary in the structured result.
- Final run (tests/test_documentation_process.py, test_decision_log_integrity.py, test_decision_status_current.py,
  test_check_rebuild_inputs.py, test_clinical_trial_outcomes.py, test_label_negative_sources.py,
  test_report_build_exclusions.py, test_open_targets_reaches_the_rebuild.py, test_registration_matches_the_code.py):
  216 passed, 2 failed, both pages not regenerated here: test_the_decision_history_is_current (the 9.92 commit) and
  test_the_file_index_is_current (the new job script, and check_rebuild_inputs.py now naming two docs/ CSVs). This
  log is untracked during that run; once committed, its registration is owed (configs/documentation_registry.json).

## Review fix: the progress log's registration (6 December 2026)

- Finding verified: configs/documentation_registry.json held no entry for this log after commit 780ab210, so
  tests/test_documentation_process.py::test_every_tracked_document_is_registered_and_every_entry_is_tracked failed on
  it, while every other docs/drafts/*.progress.md on main is registered with class "draft" (for example
  docs/drafts/growth_9161g_arm_build.progress.md).
- Fixed: one entry added at the end of the register (written by `registry_text`, so only its own five lines change):
  class "draft", recorded 2026-12-06, and a "what" that names the steps done and says that step 2 (the Phenopacket
  counts step of 9.92 (a) and (b)) stopped. Not written by `register_documents.py --add-missing`, whose guessed class
  and "confirmed": false the suite would refuse until edited.
- Next: run tests/test_documentation_process.py; the failures expected are the pages not regenerated here.
- Ran tests/test_documentation_process.py and tests/test_decision_log_integrity.py: 71 passed, 3 failed, all pages not
  regenerated here (the session regenerates them at landing): test_the_decision_history_is_current (the 9.92 commit),
  test_the_file_index_is_current, and test_the_status_page_and_the_readme_block_are_current. The last also failed
  before this fix (the same run at 780ab210 failed 4: these three and the registration test), there on docs/status.md
  alone; with the new entry `generate_status.py --check` also names docs/README.md, whose index lists every
  registered document. The registration test passes.

## Round 2, step 1: decision 9.92 (a) and (b) taken (6 December 2026)

- Checked the two files outside the first brief before taking e3fd235d. configs/symptom_minimum_assessment_age.csv:
  parsed both versions with csv; header and every column but `status` identical on all 46 rows, and the status changes
  only from "... the owner's to confirm" to "... approved by the owner 4 December 2026 (decision 9.92 (b))" (two
  proposal dates, 22 October and 7 November). This branch's copy equals e3fd235d's parent. Row 9.92 records the
  ruling ("min ages approved"). mechanistic_pathway_learning/evidence/phenopacket_store.py: one docstring sentence ("the
  table is the owner's to confirm" becomes the approval of 4 December 2026). Nothing else changes in either.
- `git cherry-pick e3fd235d`: modify/delete on docs/drafts/rebuild_wiring_2026-12-04.progress.md resolved by `git rm`
  (the held branch's log is not on this branch); content conflict in experiments/report_build_exclusions.py resolved by
  keeping step 1's "since 6 December 2026" and dating the Phenopacket wiring the same way, in the label-selection note
  and in the comment above PHENOPACKET_COUNT_DIRECTORIES (the held commit said 4 December). Also dated the new test's
  docstring "Until 6 December 2026" (it said 4 December). scripts/rebuild_data_layer.sh merged cleanly.
- tests/test_label_negative_sources.py::test_the_rebuild_passes_the_ruled_flags_to_the_v5_selections_and_no_other
  passes; it checks `--statin-trial-negatives-as-negative` and `--admit-class-extrapolation` of (c) on both v5
  selections and on no other, as well as the Phenopacket flags of (a) and the counts step's narrow rule and order.
  Mutation check: removing the statin flag from the first v5 selection makes it fail; restored.
  tests/test_label_negative_sources.py + test_report_build_exclusions.py: 49 passed; test_check_rebuild_inputs.py,
  test_clinical_trial_outcomes.py, test_registration_matches_the_code.py: 82 passed; `bash -n` passes.
- Commit 169bc642. Slip: `git cherry-pick --continue` was run with the held commit's own message, so the note the
  brief asks for ("Cherry-picked from e3fd235d on the held branch worktree-agent-a2e095203a58a21f3; that branch's
  9.112 switch is not taken.") and the conflict resolution are in the message of the commit holding this entry, not in
  169bc642's; not amended (the brief allows new commits only).
- Next: regenerate docs/generated/build_exclusions.md (step 2).

## Round 2, step 2: docs/generated/build_exclusions.md regenerated (6 December 2026)

- `PYTHONPATH=. python experiments/report_build_exclusions.py` at ba6553d6: no data/processed, 3 of 49 sections built
  (as before). The phenopacket_store_v5 Stage line now names the fine stage; phenopacket_store_v04's still says no
  rebuild step runs the counts script (true). Commit 5b7d4f2a.

## Round 2, step 3: the review's minor findings (6 December 2026)

- Preflight. Read experiments/build_phenopacket_counts.py: besides data/raw inputs (archive, hp.obo, HGNC, Orphadata
  products 6 and 1, Gene2Phenotype) and graph_full's nodes, it reads the committed configs/symptom_minimum_assessment_age.csv
  (--minimum-ages), docs/symptom_crosswalk_fine.csv (--crosswalk) and, under its default --key allele,
  configs/allele_mechanism_adjudications.csv and configs/neomorphic_alleles.csv (allele_keys). The v5 assembler reads the
  adjudications too (assemble_evidence_table, mechanism_adjudications_path under --allele-perturbations), which nothing
  watched. The fine crosswalk is read by onsides_v5, evidence_full_v5 (both), phenopacket_store_v5, the two v5
  selections (under their placebo flags), clinical_trials_v5 and faers_v5; the literature rekey reads the coarse one and
  the outcome fetcher reads the fine one only with --symptom-level coarse.
- Added to INPUTS_OF_OUTPUT, each keyed to the outputs whose step reads it: better_v2_full_v5 (statin table, fine
  crosswalk), phenopacket_store_v5 (age table, fine crosswalk, adjudications, neomorphic alleles), evidence_full_v5
  (adjudications and fine crosswalk added to the neomorphic alleles), onsides_v5, clinical_trials_v5, faers_v5 (fine
  crosswalk). Comment states the limit: staleness is not followed from the counts or the v5 evidence table to the
  selections; the coarse and IMPC crosswalks are not watched. New test
  test_the_v5_label_tables_are_watched_for_every_committed_table_their_steps_read, mutation-checked (statin table,
  age table). tests/test_check_rebuild_inputs.py: 75 passed. Real script: 73 step outputs, all resolved. Commit b2281769.
- Job header: scripts/rebuild_v5_job.sh now says stage 1 runs the placebo-arm fetcher (ClinicalTrials.gov
  /api/v2/studies) for v4's drugs, stage 6 runs it and the outcome fetcher for v5's (stage 4 finds stage 1's output
  built), openFDA labels are fetched among the shared steps (v3, v4 drugs; stage 1 on a fresh disk) and in stage 6 (v5),
  and FAERS (openFDA's event endpoint) in stages 1 and 6. Read from scripts/rebuild_data_layer.sh and the fetchers'
  endpoint constants. `bash -n` and DRY_RUN=1 pass. Commit 9d7b8ef2.

## Round 2, step 4: the brenda stage's delete list (6 December 2026)

- Verified: the resolved step outputs holding "neuronal" (the key the preflight watches the BRENDA table under) are the
  six graphs, graph_full_neuronal_split_binders_drugs_v5 (fine), node_descriptors/full_neuronal_* and
  cell_class_weights/full_neuronal_* (descriptors and fine), graph_full_neuronal/node_descriptors.parquet (inside a
  listed directory) and the slice's graph_neuronal. The DOWNSTREAM message listed only the six graphs.
- Fixed the message (adds the v5 drug graph and the two globs to its rm -rf; rerun graphs, descriptors, fine in that
  order, each that had been run; the slice graph named apart with its own delete and the slice stage), the comment above
  the stage, and the v5 job's header and array comment (which said the message leaves those out). The heredoc prints
  the globs literally (checked by rendering it). New test
  test_the_brenda_stage_lists_every_output_the_preflight_watches_the_table_for; fails on HEAD's script and with the v5
  graph removed. Commit a24b311b.
- Checked and left: experiments/build_complex_descriptors.py reads both neuronal graphs by default, but only protein
  entity nodes and member_of edges; the table's relations are activates, cofactor_of and inhibits. Not changed either:
  the unchanged-table branch says nothing needs rebuilding, while the mapping rewrites the table on every run, so the
  preflight's mtime check refuses the next run anyway (noted in the commit message).

## Round 2, step 5: row 9.92 and configs/decision_status.json (6 December 2026)

- One uniquely-anchored replacement (asserted once) in 9.92's status cell: "and (a) and (b)'s Phenopacket counts step
  and flags are not yet in it" became the counts step and (a)'s three flags passed to the same two selections (commit
  169bc642), beside (c)'s (7c203575); "(a) to (d) ruled 4 December 2026, not built:" kept; every open question kept word
  for word; nothing on rule 14. `check_decision_status.py --set 9.92 owner ...` with the build clause updated, class
  kept. tests/test_decision_log_integrity.py + test_decision_status_current.py: 18 passed. Commit ec146bff.
- The cell names 7c203575 and 169bc642; a landing rebase changes both, and the cell must then follow.

## Round 2, final run (6 December 2026)

- tests/test_documentation_process.py, test_decision_log_integrity.py, test_decision_status_current.py,
  test_check_rebuild_inputs.py, test_label_negative_sources.py, test_report_build_exclusions.py,
  test_clinical_trial_outcomes.py, test_registration_matches_the_code.py, test_open_targets_reaches_the_rebuild.py at
  a9593f1c: 234 passed, 3 failed, all pages not regenerated here: test_the_decision_history_is_current,
  test_the_status_page_and_the_readme_block_are_current (docs/status.md, docs/README.md) and
  test_the_file_index_is_current. tests/test_study_sheet_diagrams_current.py: 2 failed (d282955a-f81a, 64d7b2e6-81e2,
  both on file:scripts/rebuild_data_layer.sh alone), 60 passed; not re-stamped, as instructed.

## Round 3: the round-2 review's items for this branch (6 December 2026)

- Brief: six items (registry wording; the v5 job's header (a) to (c); the brenda message's expression tables; the
  preflight's limit sentence; 9.92's letters and the v5 scope in experiments/build_label_selection.py; two test gaps).
  Not in it: experiments/generate_docs_index.py (the landing session adds the topic rule), the page generators, stamps.
- Verified before editing: e3fd235d and b35038d8 are contained only in the local branch
  worktree-agent-a2e095203a58a21f3 (`git branch -a --contains`), both committed 4 December 2026; the registry's "what"
  names e3fd235d and says the pass "wrote the v5 carrier table", which does not exist (the fine stage's step writes it).
  experiments/write_expression_tables.py reads graph_full_neuronal, node_descriptors/full_neuronal_descriptors_brain_expression.parquet
  and cell_class_weights/full_neuronal_cell_class_weights.parquet by default (all on the brenda list), writes
  brain_expression/gene_expression_for_descriptors.parquet (its step's marker) and class_expression_for_weights.parquet,
  and refuses to overwrite either; neither path holds "neuronal". docs/data_layer_rebuild.md records the 12 November
  deletion by hand. Row 9.92's ruling letters: (a) the three Phenopacket flags, (b) the minimum ages, (c) the statin flag
  with class extrapolation, (d) the 0.5 fallback power, (e) the Fable search; build_label_selection.py lines 187 and 349
  call the frequency use "(b)".
- Next: item 3 (brenda message, comment, test, and the job's delete stage, which its header ties to the message).
- Items 2 and 3 done (commit 7ab3413f). The brenda message and its comment list the two expression tables; the v5 job's
  stage 3 deletes them too (its header ties stage 3 to the message's list, so leaving them out of the job would have
  made the header false), so its "earlier build" list names the v5 selections with their .summary.json files,
  phenopacket_store_v5 and clinical_trial_outcomes only. Header (a): the markers' removal cites docs/job_harness.md's
  "active" rule; (b): fetch_raw_sources.sh's page fetchers (SFARI Gene's gene list, ChEMBL's web service) run in every
  stage (read: they do not skip on a held copy), the shared fetch steps on a fresh disk, iCite in stages 1 and 6, the
  CELLxGENE files in stage 5. Verified the label selection writes `<output>.summary.json` (line 409) and the outcome
  fetcher writes three files into data/processed/clinical_trial_outcomes. New helper test reads defaults written
  `default=Path("data/processed/...")`; on origin/main's list and with the two tables removed it reports both
  unlisted. Tests: test_check_rebuild_inputs, test_registration_matches_the_code, test_report_build_exclusions,
  test_clinical_trial_outcomes, test_label_negative_sources: 150 passed. bash -n and DRY_RUN=1 pass.
- Next: item 4 (the preflight's limit sentence).
- Item 4 done (commit ff41359f): the comment above INPUTS_OF_OUTPUT and the module docstring say only the listed inputs
  are watched, and name the committed tables the step command lines read that are not (coarse crosswalk, IMPC
  crosswalks, the v5 assembler's rejected indications, curated label events and Open Targets fine constructs, the
  $drug_wiring configs of 9.117 and 9.121 on the assembler and v5 OnSIDES lines, and the scale crosswalk the outcome
  step reads by default), listed by a script over the step lines with $drug_wiring expanded and checked against
  docs/data_layer_rebuild.md's 12 November list (which holds all of them but the Open Targets constructs and the
  coarse crosswalk). Comments only. test_check_rebuild_inputs: 77 passed.
- Item 5 done (commit 3ff3c4de): apply_phenopacket_frequency's docstring and --phenopacket-frequency's help say (a),
  phenopacket_negative_rows names its flag and (a), the statin flag's help says (c); the module docstring and the
  ruled-flags test's docstring say the ruling switches the flags on and that passing them to the v5 selections alone
  is the rebuild's own choice since 6 December 2026. The test name describes the rebuild and was kept.
- Item 6 done (commit cbb0a2d7): the ruled-flags test asserts every variable a v5 selection names is assigned on an
  earlier line (moving phenopacket_flags below the selections fails it; restored), and that the counts step passes the
  minimum ages. New test test_the_v5_drug_graph_reads_the_v5_carrier_table_the_fine_stage_writes_before_it; three
  mutations (graph on the v4 table, writer after the graph, writer before the evidence table) each fail it.
  test_check_rebuild_inputs + test_label_negative_sources: 91 passed.
- Item 1 done (commit e87e8cce): the registry's "what" names the held branch of 4 December 2026 for both cherry-picks,
  without hashes, and says the carrier steps will write the table. This log keeps its hashes as a dated record.
- Final run: tests/test_decision_log_integrity.py, test_decision_status_current, test_registration_matches_the_code,
  test_report_build_exclusions, test_clinical_trial_outcomes, test_open_targets_reaches_the_rebuild: 83 passed.
  tests/test_documentation_process.py: 62 passed, 3 failed, the generated pages not regenerated here
  (test_the_decision_history_is_current, test_the_status_page_and_the_readme_block_are_current,
  test_the_file_index_is_current). tests/test_study_sheet_diagrams_current.py: 2 failed (64d7b2e6-81e2, d282955a-f81a,
  on file:scripts/rebuild_data_layer.sh), 60 passed; not re-stamped. tests/test_docs_index.py's topic rule for this log
  is the landing session's (experiments/generate_docs_index.py not edited). bash -n and DRY_RUN=1 pass.
