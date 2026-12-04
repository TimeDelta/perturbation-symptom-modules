# Rebuild wiring of 4 December 2026: progress log

Engineering pass started 4 December 2026 (Opus 5.5, worktree branch `worktree-agent-a2e095203a58a21f3`, branched from
`main` at `5461e1d`). The coordinating session's brief: two ruled changes the v5 rebuild must carry, on separate
commits:

1. Decision 9.112 (and 9.113 riding on it): the registered `membrane_potential_build` in
   `configs/registered_rules.json` moves from `computed_from_the_pools` to `pores_and_clamped_pools`, and
   `scripts/rebuild_data_layer.sh` passes it on both `build_neuronal_graph_variant.py` calls. Before changing
   anything, check whether the `pores_and_clamped_pools` build needs a value item 37 leaves as a `[P n]` placeholder or
   a rule left as `[R n]`; if it does, stop this item and report which.
2. Decision 9.92 (c), ruled 4 December 2026: the v5 label selections pass `--statin-trial-negatives-as-negative` and
   `--admit-class-extrapolation`, with a comment that until pitavastatin is wired the flags enter nothing on v5, and
   that whether an extrapolated row may relabel a drug's own label positive is open to the owner under 9.92.

Not edited: `docs/open_decisions.md`, `docs/preregistration.md`, the study sheet. Engineering only; nothing here
interprets a measurement or a source.

This log is appended after every file read or test run: what was read, what it showed, and the next step.

## Log

- Step 1. `bash scripts/resume_jobs.sh --status`: "resume_jobs: no registered jobs", so no job is running
  `scripts/rebuild_data_layer.sh` and it may be edited. Created this log. Next: read rows 9.112 and 9.113 of
  `docs/open_decisions.md`, the 9.111 runbook, and item 37 (37a, 37c, 37d) of `docs/preregistration.md`.
- Step 2. Read row 9.112 of `docs/open_decisions.md` (line 232, 18,970 characters) in full. Its status column: "ruled
  (1) with (3), the carrier gap stated; its sub-questions all ruled 7 Nov; item 37 registered 23 Nov 2026, closing
  9.129, not this row; open: switching the registered `membrane_potential_build` to `pores_and_clamped_pools` (an
  `Amends:` trailer), then the rebuild". The body's "Registration" sentence: "a new value of
  `membrane_potential_build` (`MEMBRANE_POTENTIAL_BUILDS`, `reactome_import.py:135`), passed in both calls of
  `scripts/rebuild_data_layer.sh`, with an `Amends:` trailer and amendment item 37". Sub-rulings of 7 November 2026
  (extracellular pools weight 0; mixed pores at GHK reversal; permeability ratio then ideal reversal, disclosed; E_Cl
  kept, bicarbonate a stated limit) are in `docs/membrane_potential_constants.md`. Next: row 9.113.
- Step 3. Read row 9.113 (line 233, 15,031 characters) in full. Ruled 8 November 2026: calcium takes conductance edges
  like any other pore at the generic-neuron resting conductance, the thalamic exception stated and not built. Status:
  "ruled 8 Nov and coded 9 Nov in the `pores_and_clamped_pools` build (commit `1a0e891`); open: it reaches a graph only
  when the registered `membrane_potential_build` is switched (9.112) and the batched rebuild runs". So 9.113 needs no
  change of its own beyond the switch. Next: the 9.111 runbook.
- Step 4. "The 9.111 runbook": `docs/confirmatory_runbook.md` lines 41-58. Line 41-43 states as current "the registered
  rule `membrane_potential_build` is `computed_from_the_pools`, and `scripts/rebuild_data_layer.sh` passes it to every
  neuronal variant it builds"; lines 44-50 say the v5 builds of 5 and 12 November carry the old layer and "9.112's
  rebuild from `graph_full_neuronal` is still owed". Line 51-58 (9.111): pin the Reactome release before the held-out
  draw, read from `neuronal_variant_summary.json` (`reactome_pathways.reactome_release`). Nothing in the 9.111 bullet
  changes with the switch; lines 41-43 state the old value as current and are to be corrected with item 1. Next: item
  37 (37a, 37c, 37d) of `docs/preregistration.md`.
- Step 5. Read item 37's preamble and 37a-37d of `docs/preregistration.md` (lines 2814-2959). Placeholders these
  sub-items leave: 37a `[P 1]` (the same-pore table and the population list); 37c `[P 3]` (each population's Pf) and
  `[P 4]` (the P_Ca/P_Na values and the re-derived calibration rows); 37d `[P 5]` (magnesium's ionised share and the
  quantities beside it) and `[P 6]` (the per-GluN2-class block constants, their second source, each class's
  permeability values). No `[R n]` in 37a, 37c or 37d. 37d says its two 12 November parts (pool edges in a conductance
  edge's unit; the ion-matched carrier test) "are coded in the `pores_and_clamped_pools` build alone". The preamble:
  "A value a rule still needs is written `[P n]` ... filling one needs no further ruling, only the measurement"; "A
  rule still unsettled is written `[R n]`, and only the owner's ruling fills it". Next: read what the
  `pores_and_clamped_pools` build in the code reads, to see whether any of it is a `[P n]` value or an `[R n]` rule.
- Step 6. Read what the `pores_and_clamped_pools` build reads: `mechanistic_pathway_learning/graph/reactome_import.py`
  (lines 95-180, 380-530, 680-740) and `mechanistic_pathway_learning/graph/membrane_potential.py` (all 510 lines), and
  `experiments/build_neuronal_graph_variant.py` lines 340-470. The build reads: Düsterwald et al. 2018's constants and
  leak conductances (item 35); `PUMP_CLAMPED_POOL_SENSITIVITY` (9.112 (f), ruled 4 November); the calcium resting
  conductance 6.3e-3 uS/cm2 (9.113, ruled 8 November); `MIXED_PORE_PERMEABILITIES` (ruled 7 November, with 37d's two
  corrected ratios 1.23 and 0.92 coded 27 November); the GO pore sets (`--go-annotations`, `--go-ontology`, defaults
  under `data/raw/gene_ontology/`, fetched at `scripts/rebuild_data_layer.sh` line 90 by
  `experiments/fetch_node_descriptor_sources.py`, before the graphs); and `REACTOME_ENTITY_MEMBERS_REMOVED` (37a
  (iii), applied under every build). It reads no same-pore table or population list (`[P 1]`: a reaction's class is
  still its first catalyst gene in sorted order that matches a mixed-pore prefix, and each pore reaction takes its own
  edge), no Pf (`[P 3]`) or P_Ca/P_Na (`[P 4]`, 37c's calcium-pool edge is not built), no magnesium ionised share
  (`[P 5]`) and no per-GluN2 block constant or permeability (`[P 6]`; NMDA is one class, P_K = P_Na assumed, the
  7 November fallback). Item 37's `[R n]`: per 9.132's status `[R 1]` filled, `[R 2]`-`[R 4]` and `[R 6]` ruled
  3 December, `[R 5]` answered by item 40, `[R 7]` withdrawn, `[R 8]` open (ambient serotonin and the peptide receptor
  bands, 37e/37h headroom); none is read by this build. **Check result: the build as coded needs no `[P n]` value and
  no `[R n]` rule, so item 1 proceeds.** What the switch does not bring: the parts of 37a (i), (ii), (iv), (v), 37c and
  37d's magnesium block and GluN2 split, which are the ones that would need `[P 1]`, `[P 3]`-`[P 6]`, are not in the
  build and stay registered-not-built. Observed, not acted on: `pore_ion_flux_sign` (9.112 (c) as corrected by 9.129
  (iii)) is defined in `membrane_potential.py` and called by nothing; the pore reactions' `changes_ion_pool` edges keep
  the direction Reactome writes. Next: find the `Amends:` trailer convention.
- Step 7. The `Amends:` convention: `docs/documentation_process.md` line 161 ("Write amendments to registered rules as
  `Amends:` trailers"); `experiments/generate_amendment_history.py`'s docstring gives the trailer form (`Amends:
  <rule id>`, then `From:` and `To:` lines, the rule id checked against `configs/registered_rules.json`); the
  `_amending` note of `configs/registered_rules.json` ("Change the value here in the same commit as the code").
  Precedents: `baec731` (decision 9.87, `Amends: membrane_potential_build`, no From/To) and `2cf88f0` (item 39,
  `Amends:` with `From:` and `To:`). The later, fuller form is used. `docs/amendment_history.md` is generated from the
  trailers, so it is regenerated in a commit of its own after the amending commit. Next: list every mention of the old
  value as current.
- Step 8. `git grep` for `computed_from_the_pools`, "item 35", "registered build" in code and documents. Code stating
  the old value as current: `configs/registered_rules.json:80`; `scripts/rebuild_data_layer.sh:120,250`;
  `tests/test_registration_matches_the_code.py:124-150`; `tests/test_reactome_import.py:318-334` (asserts the built
  variant under `computed_from_the_pools`, with the message "write those of {registered!r}");
  `mechanistic_pathway_learning/graph/reactome_import.py:158-165`; `membrane_potential.py:74-77, 250-252, 301-302`;
  `experiments/build_neuronal_graph_variant.py:126, 375-385` (help text); `experiments/generate_registered_core.py:157`
  (the page's sentence on which items the rule names). Mentions that are the build's own name in a list of builds, or
  unit tests of `computed_from_the_pools` passed explicitly, stay. Living documents stating it as current:
  `docs/confirmatory_runbook.md:41-50`, `docs/experiment_design.md:16-17` and `:182`, `docs/data_sources.md:103`,
  `docs/membrane_potential_constants.md:599-600`; dated descriptions of the November builds "with the registered
  `computed_from_the_pools`" in `README.md:40`, `docs/figures.md:27`, `docs/gene_protein_split.md:211`,
  `docs/nonlinearity_inventory.md:14`. No built graph is on this disk (`data/processed` absent), so the built-variant
  tests skip here. Next: make the item 1 changes.
- Step 9. Item 1 code changes made: `configs/registered_rules.json` (value `pores_and_clamped_pools`, a new `means`
  naming decisions 9.112, 9.113 and 9.129 and items 35, 37 and 37d, and a `superseded` list holding
  `computed_from_the_pools` and `computed_beside_the_reactions`); `scripts/rebuild_data_layer.sh` lines 120 and 250
  (the two calls; a comment above the graphs-stage step names the rule, its test and the GO files the build reads,
  worded so the test's `--membrane-potential` count is not disturbed); `tests/test_registration_matches_the_code.py`
  (test renamed `test_the_membrane_potential_takes_the_pores_and_the_clamped_pools_in_the_rebuild`, asserts the new
  value and that the old one is in `superseded`; no other file named the old test); `tests/test_reactome_import.py`
  (the built-variant test now asserts the pores build: only `driving_force` into `VM_c`, exactly the three cytosolic
  pool edges at `clamped_pool_edge_weights()`, the conductance edges counted by the summary, a Reactome pore among
  them; and three comments and two variable names that called the importer's default "the registered build", stale
  since 26 October 2026); `reactome_import.py` (the comment above `DEFAULT_MEMBRANE_POTENTIAL_BUILD`, the
  `POOLS_ADDED_BY_THE_COMPUTED_BUILD` comment, the importer's docstring on its default, and the calcium reason at the
  pool table that 9.113 corrected on 8 November and that was still stated there); `membrane_potential.py` (module
  docstring, the comment above `IONS_IN_THE_VOLTAGE_EQUATION`, `clamped_pool_edge_weights`' docstring, the comment
  above `MIXED_PORE_PERMEABILITIES`); `experiments/build_neuronal_graph_variant.py` (help text and the comment above
  the entity removals); `experiments/generate_registered_core.py` (the page's sentence on which items the rule
  names). Next: the living documents, then the targeted tests.
- Step 10. Living documents edited by anchored replacement: `docs/confirmatory_runbook.md` (the bullet stating the
  registered build, and the v5 bullet), `docs/experiment_design.md` (two places), `docs/data_sources.md` (the
  Düsterwald row's use cell), `docs/membrane_potential_constants.md` (the 27 November addition's last sentences), and
  "the registered" -> "the then-registered" in the dated descriptions of the November builds in `README.md`,
  `docs/gene_protein_split.md`, `docs/figures.md`, `docs/nonlinearity_inventory.md`. Left as written: row 17 of
  `docs/research_summary.md` ("The membrane-potential layer as registered carries the opposite of the electrical
  sign", a results claim, not engineering), `docs/literature_appraisal_staging.md:521` (dated, names no registration),
  records, drafts, and the three documents the brief excludes. The coordinator's message during this step adds two
  items, each on its own commit after the first two: 3, decision 9.92 (a) and (b), the phenopacket counts step and the
  ruled flags on the v5 label selections; 4, amendment item 37k, wire `--clearing-enzymes` into v5 only if 37k or a
  decision it cites says the current rows apply to the next build, else stop and report the deciding sentence. Next:
  targeted tests for item 1.
- Step 11. Targeted tests on item 1: `tests/test_registration_matches_the_code.py tests/test_reactome_import.py
  tests/test_chloride_charge_sum.py`: 64 passed, 6 skipped (the built-variant tests, no graph here). Committed
  `d5ba757` (the switch, `Amends: membrane_potential_build` with `From:`/`To:`) and `d4cad47` (the five generators
  rerun: amendment history, registered core, status and README, decision history, file index). Next: item 2, row 9.92
  of `docs/open_decisions.md` and `experiments/build_label_selection.py`.
- Step 12. Read row 9.92 (line 212, 11,249 characters) in full. "Ruled 4 December 2026": (a) the three Phenopacket
  flags on under `root_or_study_complete`, broader ancestors not counted; (b) the minimum ages approved as proposed;
  (c) `--statin-trial-negatives-as-negative` on with `--admit-class-extrapolation` for pitavastatin, and pitavastatin
  wired as a perturbation, "Until it is, the flags enter nothing on v5"; (d) an extrapolated row keeps the fallback
  power 0.5 ("As built this already holds"). Status: "(a) to (d) ruled 4 December 2026, not built
  (`scripts/rebuild_data_layer.sh`, and pitavastatin's wiring as a perturbation)"; open to the owner: "whether an
  extrapolated statin row may relabel the drug's own label positive". Read `experiments/build_label_selection.py`
  (docstring, `apply_statin_trial_negatives`, `with_evidenced_negative_sources`, `main`): under the statin flag every
  row of `configs/statin_trial_negatives.csv` is written into the selection (a positive relabelled, else a row added),
  whether or not its statin is a perturbation; `load_experiment_data`
  (`mechanistic_pathway_learning/evaluation/experiment_data.py` 604-640) places a row only where its perturbation is
  in the outcome matrix and counts the rest as `named_rows_not_placed`. The two v5 selections are
  `scripts/rebuild_data_layer.sh` lines 360-365 (`better_v2_full_v5`, `better_v2_full_v5_placebo_negative`). Next: add
  the two statin flags to both, with the comment the brief asks for.
- Step 13. Item 2 changes: `scripts/rebuild_data_layer.sh`, both v5 selections take `--statin-trial-negatives-as-negative
  --admit-class-extrapolation`, with a comment above them quoting 9.92 (c), saying the flags enter nothing on v5 until
  pitavastatin is wired (no statin is a perturbation, the loader places none of the rows) and that whether an
  extrapolated row may relabel the drug's own label positive is open to the owner under 9.92;
  `experiments/build_label_selection.py`'s docstring says the same beside the statin paragraph;
  `experiments/report_build_exclusions.py`'s two strings that said the rebuild does not pass the statin flag now say it
  passes it to the two v5 selections alone. Found while reading: `experiments/check_rebuild_inputs.py` compares
  modification times only, so a step whose output already exists is skipped whatever flags it now takes; existing v5
  label selections, and an existing `graph_full_neuronal` and everything built from it, are kept by the rebuild until
  deleted. Targeted tests (`test_report_build_exclusions.py`, `test_label_negative_sources.py`,
  `test_check_rebuild_inputs.py`, `test_registration_matches_the_code.py`): 93 passed. Next: commit item 2.
- Step 14. Committed item 2 as `b35038d`. Item 3 (the coordinator's message): read `experiments/build_phenopacket_counts.py`
  (all; output `phenopacket_store_v5/` by its own usage line, `--key allele` default for v5, `--graph-dir
  data/processed/graph_full`, `--exclusion-rule` default `root_or_study_complete`, `--minimum-ages` default
  `configs/symptom_minimum_assessment_age.csv`; writes the two parquets, then `phenopacket_summary.json` last). Its
  inputs are all fetched by `scripts/fetch_raw_sources.sh` (Phenopacket Store 0.1.27 archive line 224, hp.obo line
  119-120, HGNC line 248, Orphadata products 6 and 1 lines 209-212, Gene2Phenotype line 218). The report's
  `PHENOPACKET_COUNT_DIRECTORIES` reads `phenopacket_store_v5`, and `phenopacket_section` says "no step of
  scripts/rebuild_data_layer.sh runs it". `configs/symptom_minimum_assessment_age.csv` has a `status` column that
  read code does not use: 43 rows "proposed 22 October 2026 (decision 9.92); the owner's to confirm", 3 rows "proposed
  7 November 2026 with the parkinsonism row's floor (decision 9.92); the owner's to confirm"; 9.92 (b) approves "the
  minimum ages of `configs/symptom_minimum_assessment_age.csv` ... as proposed". Next: add the counts step to the
  fine stage, the three Phenopacket flags to both v5 selections, update the report strings and the status column.
- Step 15. Item 3 changes: `scripts/rebuild_data_layer.sh`, a new fine-stage step "Phenopacket Store counts at the fine
  level (decision 9.92)" (`build_phenopacket_counts.py --graph-dir "$processed/graph_full" --crosswalk
  docs/symptom_crosswalk_fine.csv --exclusion-rule root_or_study_complete --minimum-ages
  configs/symptom_minimum_assessment_age.csv --output-dir "$processed/phenopacket_store_v5"`, marked done by
  `phenopacket_summary.json`, written last), before the v5 selections, which now take `--phenopacket-counts
  .../phenopacket_pair_counts.parquet --phenopacket-exclusions-as-negative --phenopacket-frequency` through a
  `phenopacket_flags` variable; `configs/symptom_minimum_assessment_age.csv`, the `status` of all 46 rows gains
  "approved by the owner 4 December 2026 (decision 9.92 (b))" in place of "the owner's to confirm" (bytes replaced,
  CRLF line endings kept; a first attempt through `read_text` lost them and was reverted); the docstrings of
  `build_label_selection.py` and `phenopacket_store.py` (the age table "the owner's to confirm"); the report's
  Phenopacket section names the fine stage for `phenopacket_store_v5`, and its label-selection note says the rebuild
  passes both flags to the v5 selections alone. New test
  `test_the_rebuild_passes_the_ruled_flags_to_the_v5_selections_and_no_other` in `tests/test_label_negative_sources.py`.
  Targeted tests (the four files): 94 passed. Next: commit item 3, then item 4 (37k).
- Step 16. Committed item 3 as `e3fd235`. Item 4: read 37k of `docs/preregistration.md` in full. The sentence on the
  rows: "`configs/drug_clearing_enzymes.csv`, the 44 FDA pharmacogenetic rows, is applied in the next build, carrying
  out a ruling of 11 October 2026 that was never built: the build holds no `clears` edge, no drug-to-enzyme edge and no
  drug-to-metabolite edge, so no drug's metabolism is represented today". The ruled form: "one universal clearance
  node", "a separate edge from clearing enzyme to the clearance node for each substrate that the enzyme clears", the
  dispersion model, the seed split of 37h, quantities `[P 15]`; "Decision 9.133 records the ruling and is closed with
  its build owed." Next: row 9.133, the 11 October ruling, and what `drug_entry_nodes.py` builds from the rows.
- Step 17. Read row 9.133 (struck, closed 23 November 2026): status "the build, the enzyme table's application and
  `[P 15]`'s sourcing are owed", three owed things, the table's application listed apart from the clearance-node build;
  its body repeats 37k's sentence. Read `mechanistic_pathway_learning/graph/drug_entry_nodes.py` (docstring, constants,
  lines 300-325): the `clears` edge is the 11 October 2026 form, enzyme node -> drug node, sign -1, "the carrier's
  twin", built only when `--clearing-enzymes` is passed, appended last, the node table unchanged. Read
  `docs/records/2026-10/drug_entry_nodes.md` section "The clearance edge, 11 October 2026" (the ruling's words: "Add
  the enzyme labels as the carrier twin instead then"; 23 edges on the v4 table), item 27 of
  `docs/item37_rulings_draft_2026-11-13.md` (the same sentence as 37k), and items 24 and 25 of
  `docs/exploration_queue.md` (the table is FDA pharmacogenetic associations, not a clearance table: no CYP3A4, no UGT;
  not started). Rebuild: only the v4 `_enzymes` step passes the table (line ~217), "read by the comparative checks
  only"; the v5 drug-entry step does not. The v5 edge-evidence step already runs on the v4 `_enzymes` graph's `clears`
  edges in the graphs-stage loop, and the preflight's `INPUTS_OF_OUTPUT` already watches the table for every "drugs"
  output. **Reading:** 37k's sentence says the current rows apply to the next build, in the form of the 11 October
  ruling, and 9.133 lists the table's application apart from the clearance-node build that `[P 15]` holds up; nothing
  in 37k or 9.133 withdraws the 11 October edge. So the coordinator's condition for wiring is met, and item 4
  proceeds; the reading is flagged in the report for confirmation before a push. Next: wire it.
- Step 18. Item 4 changes: `scripts/rebuild_data_layer.sh`, the v5 drug-entry step takes `--clearing-enzymes
  configs/drug_clearing_enzymes.csv`, with a comment quoting 37k's sentence and saying which form is built (the
  11 October enzyme-to-drug `clears` edge), that 37k's clearance node is registered and not built (`[P 15]`), and that
  the table is pharmacogenetic associations with no CYP3A4 or UGT row (exploration queue item 24); its step
  description now names the clearance edges. The `--tables-only` step needs nothing (clearance edges add no node).
  `drug_entry_nodes.py`'s docstring and `docs/experiment_design.md` (the sentence on which builds carry a clearance
  edge) updated. New test `test_the_rebuild_passes_the_clearing_enzymes_to_the_v4_enzymes_and_v5_drug_graphs` in
  `tests/test_clearance_edges.py`. Targeted tests (five files): 99 passed. Next: commit item 4, then a small follow-up
  for the item-1 docstring in `tests/test_item37_rebuild_comparisons.py`, the generators and the full suite.
- Step 19. Committed item 4 as `a441419`; a follow-up `ec370c4` dated two test docstrings that described the November
  v5 build's membrane layer as current (`tests/test_item37_rebuild_comparisons.py`, `tests/test_chloride_charge_sum.py`;
  no assertion changed), missed by `d5ba757`. Regenerated `docs/generated/build_exclusions.md`
  (`report_build_exclusions.py --json none`; 3 of 49 sections, no data on this disk, as the committed page was) and the
  five pages, committed as `bd95364`. Full suite (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p
  no:cacheprovider`) at `bd95364`: see the next step.
- Step 20. Full suite at `bd95364`: 17 failed, 2684 passed, 51 skipped, 4 warnings in 631.15s. Fifteen are the
  study-sheet guards (ten diagrams, five passages) that declare a changed file or decision, left to the coordinator as
  the brief says. Two are this branch's: `tests/test_docs_index.py` (the progress log matched no rule of
  `experiments/generate_docs_index.py`'s `TOPICS`; it now falls under "Documentation and jobs" by
  `docs/rebuild_wiring_*.md`), and `test_the_registered_core_page_is_current`, because
  `experiments/generate_registered_core.py`'s `origin_of` sorted items by their number alone, so "37" and "37d", both
  named by the new rule text, came out in set order and the page could differ from run to run; the key is now the
  number and then the whole id (decisions too), and three runs under different `PYTHONHASHSEED` values gave the same
  page. Regenerated `docs/registered_core.md`, `docs/status.md`, `docs/README.md` and `docs/file_index.md`. Next:
  commit, rerun the suite.
- Step 21. Committed the two fixes and the pages as `f8c21d5`. Full suite (`set -o pipefail; PYTHONPATH=. python -m
  pytest -q -p no:cacheprovider`) at `f8c21d5`: "15 failed, 2686 passed, 51 skipped, 4 warnings in 1159.81s
  (0:19:19)", all fifteen the study-sheet guards (diagrams 236f9823-56fb, 2d0e94ac-2bbc, 64d7b2e6-81e2,
  7d950678-d77c, 88631e83-33d4, a2c305c9-428b, a644aab5-1739, a7538790-dcbd, d282955a-f81a, e45d7aa9-175e; passages
  mtp7zsmsxgy.13026, .1602, .36818, .37074, .37414), left to the coordinator as the brief says. Nothing pushed. Done;
  report handed back.
