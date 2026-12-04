# Build exclusion report: progress log

Engineering pass started 4 December 2026 (Opus 5.5, worktree branch `build-exclusion-report`). The owner's request
(4 December 2026): "can you please add to the build a step that identifies how many of which things get excluded for
what reasons? like how many drugs get excluded because of no kp,uu,bbb?"

This log is appended after every file read or test run: what was read, what it showed, and the next step.

## Log

- Step 1. `bash scripts/resume_jobs.sh --status`: "resume_jobs: no registered jobs", so no job is running a shell
  script and `scripts/rebuild_data_layer.sh` may be edited. Created local branch `build-exclusion-report`. Next: read
  `scripts/rebuild_data_layer.sh` for the stage order.
- Step 2. Read `scripts/rebuild_data_layer.sh` (467 lines). Stage order: raw fetches; graphs (base graph
  `graph_full`, gene identifier map, manganese, neuronal, gene/protein split, plasma binders); Open Targets statements;
  evidence v3 (OnSIDES reports, assembler, label selection) and v3_parkinsonism; v4 (OnSIDES reports, assembler with
  --max-drug-targets 0, two label selections); FDA label fetches; drug entry node variants and edge evidence (graphs
  stage); absence sources (trial arms, FAERS, IMPC; graphs stage); slice; descriptors; fine stage (v5: OnSIDES reports,
  assembler with the 9.117 drug wiring, reliability table, two label selections, drug entry v5, absence sources at the
  fine level, mouse and cross-species sources, literature rekey, trial outcomes); brenda. The script ends `echo "done:
  $stage"`; no step after the fine block reads all outputs. Next: find which of these write summary JSONs or manifests
  with exclusion reasons and counts (grep for summary writers).
- Step 3. Read `experiments/build_onsides_reports.py` (all) and `load_onsides_label_events.py` lines 150-349. The
  OnSIDES stage writes `<output-dir>/onsides_summary.json` (`counts.statements`, `counts.ingredients_without_bridge`,
  `counts.disqualified` {reason: count}, `counts.qualifying_reports/ingredients/perturbations`,
  `chembl_action_conflicts.drug_target_pairs_withheld/resolved`, `curated_wiring`). `counts.disqualified` counts
  STATEMENTS (report rows), not drugs. Reasons in code: excluded_by_curation, no_chembl_parent,
  chembl_action_conflict_unresolved (ACTION_CONFLICT_REASON), no_single_mechanism_target, no_atc_code,
  atc_not_nervous_system / atc_not_admitted, combination_label_only, target record missing (TARGET_RECORD_MISSING_REASON),
  no_graph_node. `onsides_reports.parquet` has per-row `disqualified_reason`, `ingredient_id`, `perturbation_id`,
  `qualifies`, so drug-level counts can be derived from it. `ingredients_without_bridge` also counts statements (+1 per
  statement). Next: the SIDER route in the assembler (`assemble_evidence_table.py`, `load_drug_label_events.py`).
- Step 4. Read `assemble_evidence_table.py` lines 740-1182 and `load_monogenic_phenotype_annotations.py`
  `monogenic_evidence_reports` (456-510). The assembler writes `<output-dir>/evidence_summary.json` and
  `unmapped_records.parquet`. SIDER route (lines 876-915): (a) an event whose drug is in --excluded-drug-perturbations
  is skipped with `continue`, no count; (b) a rejected indication row (9.124) skipped, no count; (c) a drug failing
  `has_dominant_target` or `has_admitted_atc_code` skipped with `continue`, NO reason and NO count recorded anywhere
  (this is the SIDER counterpart of OnSIDES' no_single_mechanism_target / atc_not_nervous_system / no_atc_code);
  (d) a drug with targets but no graph node goes to `unmapped_records.parquet`, counted as `unmapped` in the summary
  (rows, not drugs; drugs derivable from the parquet's perturbation_id). Gene route: a gene not in the graph is skipped
  with `continue`, no count; a row whose disease prefix is neither OMIM nor ORPHA is counted as
  `reports.reports_dropped_unknown_provenance`. Summary also lists `excluded_drug_perturbations` (file and the curated
  list itself) and `chembl_action_conflicts.drug_target_pairs_withheld`. Next: label selection.
- Step 5. Read `experiments/build_label_selection.py` (all 408 lines). Writes a `.summary.json` beside each selection
  parquet (the output path with its suffix replaced, e.g. `label_selection/better_v2_full_v5.summary.json`). Keys:
  `positive_pairs`, `kept_pairs`, `set_aside_pairs`, `set_aside_reasons` {reason with numbers replaced by "x below":
  count}, `mask_never_above_placebo` or `never_above_placebo_as_negative` {`kept_pairs_set_aside`, ...},
  `masked_negative_pairs` (+ by type, by symptom), `evidenced_negative_sources.phenopacket` (only with
  --phenopacket-counts) and `evidenced_negative_sources.statin_trials` (`pairs_left_out_as_extrapolation` list,
  `pairs_whose_drug_is_in_this_table`, `pairs_in_table`, `label_positives_relabelled`, `grade_c_masks_replaced`,
  `rows_added_for_unlabelled_pairs`; only with --statin-trial-negatives-as-negative). The rebuild passes neither the
  Phenopacket nor the statin flags, so those blocks are absent from every selection the rebuild writes. (The Bash tool
  refused two heredoc appends to this log as too complex; entries are appended with the Edit tool from here on.)
  Next: `phenopacket_store.py` and the counts builder.
- Step 6. Read `mechanistic_pathway_learning/evidence/phenopacket_store.py` (docstring, status constants lines 98-122,
  `individual_status_table` 396-442, `pair_counts`, `clean_negative_pairs`) and `experiments/build_phenopacket_counts.py`
  (docstring, lines 94-121). The counts builder writes `<output-dir>/phenopacket_summary.json` with individuals left
  out (`left_out_no_gene`, `left_out_several_genes`, `left_out_structural_variant_without_gene`,
  `left_out_gene_not_in_graph`, `phenopackets`, `individuals_on_graph_genes`) and `statements_by_status` over the eight
  STATUSES (observed, absent_root_exclusion, absent_study_complete, absent_ancestor_exclusion,
  narrow_exclusion_not_counted, observed_in_carved_out_descendant, exclusion_below_minimum_age, exclusion_age_unknown),
  plus `exclusion_rule` (which absent statuses enter n; default root_or_study_complete, so absent_ancestor_exclusion
  is left out under the default). Its usage names `data/processed/phenopacket_store_v5` (allele key) and
  `phenopacket_store_v04`. NO step of `scripts/rebuild_data_layer.sh` runs `build_phenopacket_counts.py` (grep of
  scripts/ finds only the fetch comment), so in a rebuild this section is "not built". Next: the central-action rule.
- Step 7. Read `experiments/apply_central_action_rule.py` (all). VERDICTS = ("admitted", "below the Kp,uu,brain
  threshold", "target only, no measured Kp,uu,brain", "no brain-expressed target"). Writes
  `configs/centrally_acting_drugs.csv` (per drug: verdict, already_admitted), `docs/generated/central_action_rule.md`
  and `data/processed/label_review/central_action_rule.json` (by_verdict, new_by_verdict). Docstring: "Measurement and
  a table; no evidence table, graph or model is changed"; "an admission rule for drugs the nervous-system filter left
  out", not a filter on drugs already in. Grep of *.py/*.sh/*.json/*.yaml/*.csv: no build code reads
  `centrally_acting_drugs.csv`; the script is not a step of `rebuild_data_layer.sh`. The build's admission route is
  `configs/admitted_atc_prefixes.csv` (read by `read_admitted_atc_prefixes`, passed by the fine stage as
  --admitted-atc-prefixes): group N plus six substances named one by one under rule 14 (metoclopramide A03FA01,
  codeine R05DA04, hydrocodone R05DA03, cyclobenzaprine M03BX08, dextromethorphan R05DA09, prazosin C02CA01).
  Committed table, read with pandas: 924 candidates, 222 already_admitted; by verdict admitted 110, below threshold 28,
  target only 619, no brain-expressed target 167; not already admitted: 40, 24, 492, 146 (matches the committed page).
  Last written by commit bb9895c (12 October 2026). The stale-table sentence is in row 9.123 (not 9.117) of
  `docs/open_decisions.md`: "The committed table `configs/centrally_acting_drugs.csv` is now stale and is not
  hand-edited"; six drugs lose their only value (alprazolam, clonidine, metformin, neostigmine, sulfasalazine,
  mitoxantrone), diclofenac falls below the threshold, eighteen medians fall and cannot be recomputed; the addition of
  11-12 November excludes `umemori2022` (donepezil, galantamine, clomipramine lose their value); "None of it can be
  applied here": the corpus is absent, so the table "cannot be regenerated". Next: the graph stages and the absence
  sources, for drop reasons and counts.
- Step 8. Grepped every stage script for summary writes, then read the graph ones.
  `build_physiology_graph.py` (lines 401-462, 630-680, 770-830) writes `graph_summary.json`: `brain_expression`
  carries `transcription_edges_dropped_factor_unexpressed` and `transcription_factors_dropped` (decision 9.76 gate)
  and `signaling_layer_counts` carries `receptor_g_alpha_edges_dropped_as_unlisted` (coupling filter),
  `overrides_skipped_because_the_source_no_longer_agrees`, `overrides_never_matched`. Not counted: edges dropped at
  line 785 because an endpoint is not a node; self-loops skipped in the signaling layer. `build_gene_protein_split.py`
  writes `split_summary.json` with `entries_left_out` {symbol: entries} and `gene_nodes_kept_without_a_protein_node`.
  `build_drug_entry_node_variant.py` + `graph/drug_entry_nodes.py` write `drug_entry_summary.json`:
  `drug_perturbations`, `drug_nodes_added`, `drugs_without_a_seed_in_this_graph` (list), 
  `drugs_with_a_seed_absent_from_this_graph` (list), `carrier_genes_without_a_node`, `enzyme_genes_without_a_node`,
  `known_carriers_of_drugs_absent_from_this_graph`. Next: gene identifier map and the absence-source summaries.
- Step 9. Read the summary writers of the remaining stages. Trial arms (`clinical_trial_adverse_events.py` 255-290,
  `write_summary` 435): `clinical_trial_summary.json` `totals` sums per-drug counts incl.
  `arms_excluded_for_another_study_drug`, `non_excess_below_exposure_floor`,
  `absences_left_out_not_systematically_assessed`, `studies` vs `studies_with_usable_arms`, `terms` vs
  `terms_on_a_symptom`. FAERS (`faers_disproportionality.py` 140-158, 223): `faers_summary.json` `totals` incl.
  `indication_confounded`, `neither`, `reactions_with_drug` vs `reactions_on_a_symptom`. IMPC (205-262, 279):
  `impc_summary.json` `counts` incl. `no_one_to_one_human_gene`, `human_gene_not_in_graph`,
  `negatives_blocked_by_a_hit`. MGI (`mgi_mouse_phenotypes.py`): `not_one_gene_or_allele_unresolved`,
  `no_one_to_one_human_gene`, `human_gene_not_in_graph`, `absences_blocked_by_a_call`, written to
  `mgi_literature<suffix>/mgi_literature_summary.json` and `mgi_screen<suffix>/...` under `counts`. SFARI:
  `genes_without_a_one_to_one_mouse_orthologue`, `genes_not_in_graph`, `row_untested`,
  `absences_not_read_for_a_narrow_test`, `absences_blocked_by_a_call_of_the_model` in `sfari<suffix>/sfari_summary.json`.
  Cross-species (`build_cross_species_reports.py` DIRECTORY_OF_SOURCE, 9 directories): `<name>_summary.json` `counts`
  incl. `no_one_to_one_human_gene_in_the_graph`, `human_gene_not_in_graph`, `absences_blocked_by_a_call_of_the_fish`
  / `_of_the_gene`. Literature rekey (`rekey_summary.json`) renames rows and drops none. Open Targets scoping
  (`scope_open_targets_symptom_labels.py` 170-205): `curated_terms_set_aside` (by class), `rows_no_symptom_pattern_catches.rows`.
  Gene identifier map summary records mapping coverage, no drops. Next: how generated pages are registered and checked.
- Step 10. Read `configs/documentation_registry.json` (generated entries: `class` generated + `generator`; drafts:
  `class` draft + `recorded` + `what`), `mechanistic_pathway_learning/documentation.py` (`provenance_stamp` must be
  in the first five lines; backticked paths under TRACKED_ROOTS must exist, runtime roots such as data/processed/ are
  left out), `tests/test_documentation_process.py` (test list), `experiments/generate_docs_index.py` TOPICS (a page
  matched with its class directory stripped; I will add `docs/build_exclusion*.md` to "Documentation and jobs", which
  holds `docs/data_layer_rebuild.md`). Read the committed configs the page can count without a build:
  `configs/excluded_drug_perturbations.csv` (2 rows: neostigmine, pyridostigmine), `configs/rejected_sider_indications.csv`
  (3 rows), `configs/admitted_atc_prefixes.csv` (group N + 6 substances), `configs/statin_trial_negatives.csv` (21 rows;
  `in_the_trials` False for pitavastatin and cerivastatin, 6 rows). `has_dominant_target`
  (`map_drug_targets_to_graph_nodes.py` 646): with max 0 or None any drug with at least one target passes, so under
  --max-drug-targets 0 (v4, v5) `no_single_mechanism_target` means no mechanism target at all. Tests reading the
  rebuild script: `test_check_rebuild_inputs.py` (step outputs), `test_registration_matches_the_code.py`
  (--membrane-potential), the decision/item reference guards. Next: write `experiments/report_build_exclusions.py`.
- Step 11. Read the graph-variant summaries' keys: `graph_full_manganese/manganese_extension_summary.json`
  (`transporters_absent_from_graph`, `cofactor_enzymes_absent_from_graph`); `graph_full_neuronal/neuronal_variant_summary.json`
  (from `reactome_import.import_reactome_layer` 780-794: `nodes_deleted`, `edges_removed`,
  `vesicular_shortcut_reactions_deleted`, `human_gem_reactions_replaced_by_curated_ones`, `misplaced_catalysis_removed`,
  `entity_members_removed`, `excluded_by_the_ion_matched_test`, `pores_without_a_conductance_edge`,
  `small_molecules_without_human_gem_metabolite`; plus `release_regulation.conflicting_signs_left_out` (list) and
  `rows_without_a_release_reaction`, `oxidative_regulation.conflicting_signs_left_out`,
  `brenda_enzyme_regulation.skipped` {metabolite_absent, enzyme_absent, relation_unknown, already_present,
  duplicate_within_brenda}); plasma binders write `<graph>_binders/plasma_binder_summary.json`
  (`binder_genes_absent_from_graph`, `cargo_not_mapped_to_human_gem`, `cargo_without_an_extracellular_node`); the
  v5 drug-entry summary adds `allele_targets_absent_from_this_graph`. Trial outcomes
  (`clinical_trial_outcomes.build_reports`, `fetch_clinicaltrials_outcomes.py` 100-119): totals `outcome_measures`,
  `crosswalked`, `placebo_controlled`, `compared`, `undecided` (dropped from the report table). Checked that
  `experiments.apply_central_action_rule` (VERDICTS, OUTPUT_TABLE) and `experiments.build_label_selection`
  (`read_statin_trial_negatives`) import in under half a second, so the report uses the code's own constants and rule.
  The decision-reference guard matches only "decision N.N" and the item guard "item N". Now writing the script.
- Step 12. Wrote `experiments/report_build_exclusions.py` (49 sections in four groups: drugs, label selection, graph
  build, report sources; a generic reader for the stages whose exclusions sit in one summary JSON, `SummarySource`
  with `RecordedKey` / `RecordedDifference`; specific readers for the committed admission lists, the central-action
  table, the OnSIDES route (statements from the summary, drugs read off `onsides_reports.parquet` rows, and of those the
  drugs `evidence_records.parquet` does not hold), the assembler, the label selections, the statin table and the
  Phenopacket counts). The stale-table passages of row 9.123 are quoted from `docs/open_decisions.md` at run time
  (regex on each passage's bold opening), so the page cannot go stale against the log; tested: row 9.123, six
  passages found. Ran it on this disk (no data/processed): "3 of 49 sections built; 5 gaps"; preview at the
  scratchpad. Committed-config counts: central-action table 924 candidates (110/28/619/167; not already admitted
  40/24/492/146; 152 already admitted the rule would turn away; the six substances of the admitted list all
  "admitted"); statin table 6 of 21 pairs left out as extrapolation. Rendering dedupes notes and gaps repeated
  across tables. Next: tests with fixtures.
- Step 13. Rechecked `bash scripts/resume_jobs.sh --status` ("no registered jobs") and `ps` (no rebuild running), then
  edited `scripts/rebuild_data_layer.sh`: a block before `echo "done: $stage"` that runs the report unconditionally
  (not a `step`, since the skip rule would keep an earlier run's page), logging to `rebuild_logs/build_exclusions.log`
  and failing only when the report itself crashes; and a header paragraph saying every stage that runs to its end then
  runs it. `bash -n` passes. Next: tests.
- Step 14. Wrote `tests/test_report_build_exclusions.py` (28 tests: the missing-input path for every section and for
  the configs, the command line with and without a processed directory, the generic reader (ints, lists, mappings,
  per-entry reasons, derived differences, absent and optional keys), each graph and report-source reader, the
  admission configs, the central-action counts and the stale-row quotation (fixture and real log), the committed
  table's counts adding up, the OnSIDES drug-level counts with and without the report and evidence tables, the
  assembler, label selection grouping and flag blocks, the statin table, the Phenopacket statuses under two exclusion
  rules, the page's dedupe of shared notes and gaps, a guard that every summary key read is written somewhere in the
  code, and the rebuild's invocation after its last step). Ran them: 28 passed in 4.68s. Next: register the page and
  this log, add the docs-index pattern, generate the page, run the generators and the full suite.
- Step 15. Registered this log (draft) and added `docs/build_exclusion*.md` to the "Documentation and jobs" topic of
  `experiments/generate_docs_index.py`; reran the new tests with `tests/test_check_rebuild_inputs.py` and
  `tests/test_registration_matches_the_code.py` (81 passed). Committed the code as 90a1f4e on branch
  `build-exclusion-report`. Generated `docs/generated/build_exclusions.md` on the clean tree at 90a1f4e ("3 of 49
  sections built; 5 gaps"; no JSON, since data/processed does not exist here) and registered it as generated. Next:
  commit the page, run the index generators in their own commit, then the full suite.
- Step 16. Committed the page and its registration as dec8b09. The clone is not shallow. Ran the six generators
  (status, decision history, amendment history, registered core, file index, docs index): decision history, amendment
  history and registered core changed only in their stamp lines and were restored; `docs/README.md`,
  `docs/file_index.md` and `docs/status.md` changed in content (the two new documents). Started the full suite
  (`PYTHONPATH=. python -m pytest -q -p no:cacheprovider`; pytest-xdist is not installed, so it runs serially). Next:
  read its result, then commit the regenerated pages.
- Step 17. While the suite ran, read `curated_label_events.curated_label_reports` (lines 75-87) to check the page's
  claim that a label drug qualifies only with an admitted ATC code: the curated label rows of v5 take no ATC test, and
  a row whose drug has no graph node is dropped with no count. Stopped the suite (at about 10 per cent, nothing
  failed so far) to correct the code first rather than test a tree about to change: the admitted-prefixes note now
  says "a SIDER or OnSIDES drug" and names the curated rows; the central-action note names the curated rows as the
  other way in and says "No step of the build reads the table"; a sixth gap records the dropped curated rows. The 28
  tests pass. Set aside the regenerated index pages (restored) so the page's stamp is taken on a clean tree. Next:
  commit the fix, regenerate the page, commit it, run the generators, commit them, run the full suite.
- Step 18. Committed the fix as 45aa7fd, regenerated the page on the clean tree ("3 of 49 sections built; 6 gaps")
  and committed it as 3bd26d1, ran the six generators (decision history, amendment history and registered core again
  stamp-only, restored) and committed `docs/README.md`, `docs/file_index.md` and `docs/status.md` as 4f2a51f. Started
  the full suite on the final tree (log in the session scratchpad, `full_suite.log`). Next: read its result.
- Step 19. The full suite on 4f2a51f (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`):
  "2 failed, 2697 passed, 51 skipped, 4 warnings in 396.18s (0:06:36)", exit 1. The two failures are
  `tests/test_study_sheet_diagrams_current.py::test_the_diagram_was_checked_against_what_it_depicts_now[64d7b2e6-81e2]`
  and `[d282955a-f81a]`, each "was checked before these changed: ['file:scripts/rebuild_data_layer.sh']": the two
  pipeline diagrams declare the rebuild script, which this branch changed. The coordinator ruled that they are left to
  the parent session, unstamped and with the registry unedited, since a stamp asserts the diagram was checked against
  the doc. No other test failed. Next: commit this log and report.
