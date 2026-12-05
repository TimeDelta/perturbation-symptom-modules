# Held branches made ready to land: progress log

Engineering pass (not research), started 5 December 2026 on Opus 5.5, in the worktree
`.claude/worktrees/agent-a7a547fe019adf3ca`. Brief: make the two branches held for the owner's rulings ready to land
the moment those come, by merging `origin/main` into each on a new local branch, registering their drafts, and running
the generators and the full suite. Commits are local; nothing is pushed. No open question of either branch is settled
here.

- A. `item37b-region-rule-build` (head `01a4a9c`) -> `item37b-ready`.
- B. `humangem-v211-adjudicated` (head `ac43b9b`) -> `humangem-v211-ready`.

## Log

- Step 1 (5 December 2026). `git fetch`; `origin/main` at `1fa8e83`; the clone is not shallow.
  `bash scripts/resume_jobs.sh --status`: 0 active jobs, so no script is being run by a job. Branch A is one commit
  ahead of `origin/main` (`01a4a9c`); branch B is six (`a987ef1` .. `ac43b9b`, including a merge of main at `cf7d65e`).
  Created `item37b-ready` from `01a4a9c` and merged `origin/main` with `--no-edit`: no conflict (merge commit
  `0db8fa0`). Next: register this log and `docs/drafts/item37b_region_rule_build.progress.md`; read the stale-graph
  test and the rebuild's skip rule.
- Step 2 (A). Read the data test (`tests/test_expression_after_the_last_gene_stage.py`, the last test), `step()` and the
  graph, descriptors and brenda stages of `scripts/rebuild_data_layer.sh`, `experiments/check_rebuild_inputs.py` (the
  preflight; it "changes nothing and runs no step") and `experiments/compare_expression_rebuild.py`, which needs the
  graph built *before* the region rule as its `--before`. Findings that shape the change:
  - A graph that predates the column is recognisable from its schema alone: it carries `brain_expression_known` (the
    slice lineage does not, and keeps no expression column by design) but not `hpa_brain_region_max`.
  - The builders of the split and the drug-entry graphs refuse an existing output without `--overwrite`, so a stale
    graph has to be out of the way before its step runs.
  - Deleting it would lose the "before" side of the owner's before-and-after comparison, and the brenda stage's
    precedent is that the script "deletes nothing itself". So the stale directory is moved aside, to
    `data/processed/predates_region_rule/<name>`, which the test's `graph*/nodes.parquet` glob does not reach.
  - Outputs outside a graph directory that were built from a graph rebuilt this way would be kept by the skip rule
    while describing the old graph: the descriptors stage's per-node tables and cell-class weights are keyed by the
    neuronal graph's nodes, and the region rule changes that node set (brain_expressed_symbols decides which
    Human-GEM reactions join the electrical layer). So a step whose command names, as an argument, a graph directory
    that was set aside, and whose output is older than the moment it was set aside, is stale too. A marker file
    `<name>.set_aside` beside the moved directory records that moment. Beyond the brief's letter; reported.
  Next: write the helper (`experiments/set_aside_predating_graphs.py`), call it from `step()`, change the test.
- Step 3 (A). Built the rule. New `experiments/set_aside_predating_graphs.py` (imports nothing from the package, so the
  preflight can import it; its two column names are held to the package's by a test): rule 1, a graph's
  `nodes.parquet` directly under `data/processed` whose schema has `brain_expression_known` but not
  `hpa_brain_region_max`; rule 2, an output whose command names as an argument a `data/processed/<name>` that has a
  `predates_region_rule/<name>.set_aside` marker and that is older than the marker. A stale graph's directory moves to
  `data/processed/predates_region_rule/<name>` (marker written after the move); any other stale output moves to
  `predates_region_rule/<its path under data/processed>`; an existing destination is refused (exit 1), nothing moved.
  `step()` in `scripts/rebuild_data_layer.sh` calls it for every existing output under `$processed` before the skip
  test; the header and the preflight comment say so (the sentence the preflight's docstring quotes is kept).
  `experiments/check_rebuild_inputs.py` lists such graphs apart ("rebuilt") from the outputs it reports as skipped.
  Checked on the graphs in git: `data/releases/v0.4/graph_full` reads as predating, the slice `data/releases/v0.4/graph`
  does not. Rule 2 does not fire in the steady state: the descriptors stage's binders, built after the split was set
  aside, are newer than its marker, so the second split with `--overwrite` does not make them stale.
- Step 4 (A). The data test is now one case per graph directory on disk (`BUILT_GRAPHS`, a single
  `no-graph-on-disk` case when there is none); a graph that predates the column is skipped with a message naming
  the rebuild's rule, the slice lineage is skipped as before, and the GTEx tables are read once (module fixture) and
  only when a graph is checked. New `tests/test_set_aside_predating_graphs.py` (10 cases, including `step()` cut out of
  the script and run in bash on a scratch `data/processed`). Both files pass with
  `tests/test_check_rebuild_inputs.py` (43 passed, 1 skipped; then 10 passed). Registered both drafts after
  `docs/drafts/brain_expression_pipeline_map.md` (class draft) and gave them topics in `generate_docs_index.py`
  ("The physiology graph"; "Documentation and jobs"). Next: generators, full suite, commit.
- Step 5 (A). Committed `90eb6f7` (the rule, the tests, the registrations), ran the generators (CLAUDE.md
  "Documents", and `generate_docs_index.py`), discarded the stamp-only changes (`docs/amendment_history.md`,
  `docs/decision_history.md`, `docs/registered_core.md`) and committed the rest (`3e424d1`: `docs/status.md`,
  `docs/README.md`, `docs/file_index.md`). Full suite at `3e424d1` (`set -o pipefail; PYTHONPATH=. python -m pytest -q
  -p no:cacheprovider`): 3 failed, 2724 passed, 52 skipped, in 230 s. All three are study-sheet stamps, not stamped:
  `64d7b2e6-81e2` and `d282955a-f81a` depict `scripts/rebuild_data_layer.sh` (this pass's `step()` change), and
  `a644aab5-1739` depicts `mechanistic_pathway_learning/evaluation/experiment_data.py` (item 37b's own comment change,
  as its log of 4 December recorded). The data test ran as its `no-graph-on-disk` case (skipped; no `data/processed`
  here). Branch A is ready. Next: branch B, `humangem-v211-ready` from `ac43b9b`, merge `origin/main`.
- Step 6 (B). Created `humangem-v211-ready` from `ac43b9b` and merged `origin/main`, which had moved to `567c1ff` (five
  commits of test 1 of 9.162 since `1fa8e83`; none touches 9.151, 9.17 or 9.4). Conflicts only in generated pages
  (`docs/README.md`, `docs/file_index.md`, `docs/status.md`): main's text taken, to be regenerated; the registry and
  `generate_docs_index.py` merged without conflict and the registry parses. Merge commit `53748dd`. (This log is kept
  in the session scratchpad while branch B is checked out, and copied back to branch A at the end.) Read for B: the
  build log `docs/drafts/human_gem_v211_adjudicated_build.progress.md`, the record's sections 1d, 6 and 7, and main's
  rows 9.151, 9.17 and 9.4. What main's 9.151 says that the branch's text must agree with: chloride option A ruled
  on 5 December 2026 ("I accept fix A for chloride"), the remap 9.17 named as the fix, the arithmetic of 9.4 checked
  with MAM01442; and "The record's other step (3) items are not ruled: the five calcium-store reactions MAR20212 to
  MAR20216, methylcobalamin's label (CHEBI:28115), lines 74 and 79 of `configs/human_gem_corrections.csv` [main's
  numbering: the gene-rule rows of MAR20096 and MAR20097, lines 45 and 50 on the branch], and the GitHub pages the
  pass could not read." Found on the branch: the chloride comments agree; five places call the gene-rule rows
  "adjudicated" with no word that 9.151 lists their new effect as not ruled; the runbook's "Still open in step (3)"
  omits those rows and the GitHub pages; and the module docstring of `graph/build_physiology_graph.py` still says
  the MAR20096/MAR20097 rows "wait for adjudication" and that reading the model "raises at MAR20096 until then", stale
  since the branch's own `1b98e2e`. Next: those edits, the licence row, the registration.
- Step 7 (B). Edits, committed as `4645a11`: registered `docs/drafts/human_gem_v211_adjudicated_build.progress.md`
  (class draft, after the branch's other Human-GEM log) with the topic pattern `docs/human_gem_v211_*.md` ("The
  physiology graph"); added a dated row for Human-GEM v2.1.1 to the licence table of `docs/label_source_review.md`
  section 11.2, from the record's section 6 (the provider's words checked against the saved page
  `pages/bb5e0179a1e9bdb5.txt` and its `.json` beside it: headed "Attribution 4.0 International", operative title
  "Creative Commons Attribution 4.0 International Public License", sha256 `bb5e0179...531c`, address
  `raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.1.1/LICENSE.md`, read 2026-12-04T22:18:31Z), and a dated note
  under the table that its 11 October sentence calling CTD "the one source in this table that the study uses" is
  history; the record's own words "Attribution is the condition; the project already cites the model" are quoted there
  (the model is `ref15_robinson2020`). Text brought in line with 9.151: the corrections module docstring, two guard
  comments and one test docstring now say 9.151 lists the gene-rule rows of MAR20096 and MAR20097 as not ruled; the
  runbook's "Still open in step (3)" names them and the GitHub pages and says chloride was ruled; a dated line in item
  21 of `docs/exploration_queue.md`; the stale module docstring of `graph/build_physiology_graph.py` corrected. The
  chloride comments (`IONS_WITHOUT_A_HUMAN_GEM_CHARGE`, `ION_POOL_ALIASES`, `ION_CHEBI_TERM_OF_BASE`, the Reactome
  import and the chloride tests) already agreed with 9.151, 9.17 and 9.4 and were not changed. The touched test files
  pass (79 passed, 12 skipped).
- Step 8 (B). Generators run, stamp-only pages discarded, the rest committed (`c926094`). Full suite at `c926094`: first
  run 6 failed, 2744 passed, 53 skipped (341 s): `test_documentation_process.py::
  test_the_status_page_and_the_readme_block_are_current` and five study-sheet stamps. The status check passed when run
  by hand straight after (`generate_status.py --check`: current) and the file alone passed (65 passed); a second full
  run gave 5 failed, 2745 passed, 53 skipped (337 s), the five stamps only. So the status failure was transient, cause
  not found (no file of this worktree changed between the runs; a script in the session scratchpad was rewritten by
  another process meanwhile, which may mean another session was running generators). The five stamps, none stamped:
  `081c3c6e-6907`, `mtp7zsmsxgy.20783`, `mtp7zsmsxgy.28782` (on `graph/compartment_ph.py`, stale at the branch's base
  as its own log says) and `7d950678-d77c`, `a7538790-dcbd` (on `graph/reactome_import.py`, the branch's comment
  changes). Branch B is ready. Next: back to branch A, merge `origin/main` again (it moved to `567c1ff` after A's
  first merge), regenerate, suite, and copy this log back.
- Step 9 (A). Back on `item37b-ready`; this log copied back from the scratchpad. Merged `origin/main` (`567c1ff`) again,
  so the branch carries main's state as of this pass: conflicts only in `docs/README.md`, `docs/file_index.md` and
  `docs/status.md` (main's text taken, regenerated next); the registry and `generate_docs_index.py` merged without
  conflict. Merge commit `cfef67c`. Next: generators, suite.
- Step 10 (A). Generators run, stamp-only pages discarded, the rest committed (`4cb0fe3`). Full suite at `4cb0fe3`:
  3 failed, 2759 passed, 52 skipped, in 334 s; the same three study-sheet stamps as in step 5 (`64d7b2e6-81e2`,
  `d282955a-f81a` on `scripts/rebuild_data_layer.sh`; `a644aab5-1739` on `evaluation/experiment_data.py`), none
  stamped. Done: `item37b-ready` and `humangem-v211-ready` are local, not pushed. The two branches both change
  `experiments/build_neuronal_graph_variant.py`, `mechanistic_pathway_learning/graph/build_physiology_graph.py`,
  the registry and `generate_docs_index.py`, so whichever lands second merges `main` again.
