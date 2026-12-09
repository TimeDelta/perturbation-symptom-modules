# Reproductions of the code-review findings of 28 November 2026

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). This page was written by the filing; it lists what is in the folder
> `code_review_reproductions_2026-11-28/` beside it and adds nothing to the findings, which are on `main` in
> `docs/drafts/code_review_findings_for_the_owner_2026-11-28.md`. That draft says "the reproductions are in the
> session's scratchpad, outside the repository"; they are filed here.
>
> Engineering, not research (the draft: "This is engineering work: no outside source was read"). The scripts were
> written by the review, verification, check and fix agents of waves 5 and 6 on 28 November 2026; the session's
> transcripts of those agents show Opus 5.5 (`claude-opus-5-5`). Scratch copies: `wave5_2026-11-28/`
> (`review_evidence_repro/`, `review_infra_repro/`, `verify_evaluation/`, `verify_evidence/`, `verify_graph/`,
> `verify_infra_e2e/`) and `wave6_2026-11-28/` (`verify_evidence_loaders/` and the `*_snippets/` folders), filed under
> `wave5/` and `wave6/` with the same names.
>
> Not copied: run outputs and temporary trees (`tmp*/`, `runs_*/`, `out/`, `run_seed_variance*/`), patched copies of
> repository files (`f2_tree/`, `patched_tree/`, `patched_scorer/`), the clone `verify_runner_clone/`, bytecode, the
> self-signed certificates and keys of the reader's end-to-end test, and one 53 MB IMPC extract; all of these are
> rebuildable from git and the scripts. The scripts run against the repository at the reviewed commits (`c24727c` for
> wave 5, `7d0003c` for wave 6) and name absolute paths of the session's machine.

The findings, numbered as in the draft, and the filed scripts the draft names for each (16 of 27; the
others were verified by reading the code or by scripts the draft does not name, which are in the folder under the
reviewer's and verifier's names):

| No. | severity | where | scripts named by the draft |
|---|---|---|---|
| 1 | High | `mechanistic_pathway_learning/evidence/clinical_trial_adverse_events.py:211` | `wave6/verify_evidence_loaders/f1_reach.py`, `wave6/verify_evidence_loaders/f1_check.py` |
| 2 | High | `mechanistic_pathway_learning/evidence/impc_knockout_phenotypes.py:258` | `wave6/verify_evidence_loaders/f2_check.py` |
| 3 | High | `mechanistic_pathway_learning/graph/build_physiology_graph.py:620` | `wave6/verify_graph_core_snippets/v1_reaction_brain_value.py` |
| 4 | High | `experiments/score_confirmatory.py:467` | `wave6/review_scoring_snippets/demo_seed_variance.py` |
| 5 | Medium | `experiments/measure_leakage_only_adversary.py:138` | `wave5/verify_evaluation/f3_degree_in_one_draw.py` |
| 6 | Medium | `mechanistic_pathway_learning/evidence/load_open_targets_statements.py:178` | `wave5/verify_evidence/f1_end_to_end_assemble.py` |
| 7 | Medium | `mechanistic_pathway_learning/evidence/assemble_evidence_table.py:399` | `wave6/verify_data_labels_snippets/v_f8_graph_compound_targets.py`, `wave6/verify_data_labels_snippets/v_f8_group_ids_through_aggregate.py` |
| 8 | Medium | `mechanistic_pathway_learning/graph/reactome_import.py:769` | `wave6/verify_graph_core_snippets/v2_import_drops_a_sign.py` |
| 9 | Medium | `mechanistic_pathway_learning/models/relational_message_passing_encoder.py:797` | `wave6/verify_models_snippets/f1_one_round_jacobian.py` |
| 10 | Medium | `mechanistic_pathway_learning/models/linear_response_encoder.py:1424` | none named in the draft |
| 11 | Medium | `experiments/run_main_model.py:2795` | `wave6/review_runner_snippets/best_state_restore.py` |
| 12 | Medium | `experiments/run_main_model.py:1922` | none named in the draft |
| 13 | Medium | `experiments/run_main_model.py:469` | none named in the draft |
| 14 | Medium | `experiments/run_baselines.py:310` | `wave6/verify_scoring_snippets/check_f2_through_split_graph.py` |
| 15 | Low | `mechanistic_pathway_learning/evaluation/target_held_out_split.py:107` | `wave5/verify_evaluation/f4_two_sided_gene_side.py` |
| 16 | Low | `mechanistic_pathway_learning/evaluation/experiment_data.py:579` | none named in the draft |
| 17 | Low | `mechanistic_pathway_learning/evaluation/experiment_data.py:317` | `wave6/verify_data_labels_snippets/v_f3_through_the_loader.py` |
| 18 | Low | `mechanistic_pathway_learning/evidence/symptom_constructs.py:448` | `wave6/verify_data_labels_snippets/v_f5_every_tie.py` |
| 19 | Low | `mechanistic_pathway_learning/evidence/mgi_mouse_phenotypes.py:178` | none named in the draft |
| 20 | Low | `mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py:290` | `wave6/verify_models_snippets/f4_relieves_links_cost.py` |
| 21 | Low | `experiments/run_main_model.py:2984` | none named in the draft |
| 22 | Low | `experiments/run_main_model.py:1815` | none named in the draft |
| 23 | Low | `experiments/run_main_model.py:2816` | none named in the draft |
| 24 | Low | `experiments/run_main_model.py:2414` | none named in the draft |
| 25 | Low | `experiments/run_main_model.py:1766` | none named in the draft |
| 26 | Low | `experiments/run_baselines.py:222` | `wave6/review_scoring_snippets/check_overlapping_holdouts.py` |
| 27 | Low | `experiments/score_confirmatory.py:398` | none named in the draft |
