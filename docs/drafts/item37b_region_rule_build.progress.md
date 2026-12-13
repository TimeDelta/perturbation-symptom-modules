# Item 37b code build: progress log

Engineering pass (not research), started 4 December 2026 on Opus 5.5, in a worktree on the local branch
`item37b-region-rule-build` from `origin/main` at `7e195de`. Brief: build amendment item 37b's two code parts (the
GTEx-or-HPA region rule, and the annotation order defect with its test). No rebuild is run.

## Log

- Step 1 (4 December 2026). Created the branch from `origin/main` `7e195de`. Next: read `docs/preregistration.md`
  item 37b, `docs/item37_rulings_draft_2026-11-13.md` sections 7 and 8, `configs/registered_rules.json`.
- Step 2. Read `docs/preregistration.md` item 37b (lines 2874-2895), `docs/item37_rulings_draft_2026-11-13.md` sections 7
  (lines 190-210) and 8 (c) (lines 242-250), and `configs/registered_rules.json`. Findings: the ruled text says "reaches
  the threshold in any brain region of GTEx or of HPA's regional bulk" and nowhere names the HPA side's unit or value;
  `configs/registered_rules.json` holds no expression threshold at all (its 13 rules are floor_rule to
  module_support_minimum_reach), so `brain_expression_minimum_tpm` is the build default (1.0) of
  `build_physiology_graph`, not a registered rule. Also read `docs/drafts/brain_expression_pipeline_map.md` (27
  November 2026, the engineering map of part (c): every stage that adds gene nodes, every reader, three ways to fix).
  Next: read `experiments/build_neuronal_graph_variant.py`, `scripts/rebuild_data_layer.sh`, the HPA regional file's
  columns, and the existing tests.
- Step 3. Read `experiments/build_neuronal_graph_variant.py`, `scripts/rebuild_data_layer.sh` (all of it),
  `mechanistic_pathway_learning/graph/manganese_extension.py`, `reactome_import.py` (add_node), `neurotransmission_regulation.py`,
  `gene_protein_split.py`, `drug_entry_nodes.py`, `tests/test_brain_expression_annotation.py`, and decision 9.155's row.
  Findings:
  - **The HPA column is open, by the record**: 9.155 (3) says "Which of the file's TPM, pTPM and nTPM columns meets the
    threshold is still open in 37b and is not settled by this row." The pinned file (HPA 26.0) has columns Gene, Gene
    name, Brain region, TPM, pTPM, nTPM (read from the main checkout's `data/raw/hpa/rna_brain_region_hpa/`). So the
    build takes the brief's fallback: the same threshold (`brain_expression_minimum_tpm`, 1.0) on both sides, the HPA
    column a named constant, and the question goes to the report.
  - The stages that add gene nodes are as the pipeline map of 27 November says, re-checked on `7e195de`: the base build
    (all before its annotation), manganese (SLC30A10 when absent), the neuronal builder (Reactome members, store sensors,
    curated catalysts and activators, release-regulation receptors). The split adds protein nodes, binders none, drug
    entry drug and allele nodes. So the neuronal builder is the last stage, in the graphs lineage and the slice lineage.
  - **A defect not in the brief**: `propagate_brain_expression_to_reactions` picks the gene end of a catalyzed_by edge
    as "the end found among the node ids", and every end is a node, so on a built graph (edges gene -> reaction) it takes
    the reaction as the gene and sets no reaction value. `data/releases/v0.4/graph_full/nodes.parquet` (in git): 0 of
    12,877 reactions carry `brain_median_tpm_max`, 12,460 of 12,627 genes do. The test fixture writes the edge reaction ->
    gene, the one direction under which it works. Fixing it changes the loader's reaction feature
    (`experiment_data.py`, node_brain_expression), so it is reported, not fixed; the docstrings are made to say so.
  Next: implement the region rule and the shared attachment in `build_physiology_graph.py`.
- Step 4. Changed `mechanistic_pathway_learning/graph/build_physiology_graph.py`: constants (`BRAIN_EXPRESSION_MINIMUM_TPM`,
  the default input paths, `HPA_BRAIN_REGION_VALUE_COLUMNS`, `HPA_BRAIN_REGION_THRESHOLD_COLUMN` = "TPM" with the open
  question in its comment, `HPA_BRAIN_REGION_NODE_COLUMN` = `hpa_brain_region_max`); `load_hpa_brain_region_expression`;
  `annotate_brain_expression` takes the HPA table and applies the region rule (`brain_expression_known` = in either
  table); `propagate_brain_expression_to_reactions` sets the flag on reactions only and records the direction defect in
  its docstring; new `ExpressionTables`, `load_expression_tables`, `brain_expressed_symbols`, `attach_expression_values`,
  `gene_nodes_missing_expression`; the build calls them; `--hpa-brain-region` and `--hpa-brain-region-column`. The
  transcription gate's rule is unchanged (9.76 names GTEx and the classes); its "brain-TPM gate would have dropped" and
  "unknown to both" counts now read GTEx's column explicitly, so the region rule does not change what they count, and a
  new count gives the edges the gate drops whose factor is brain-expressed on HPA alone. Existing tests pass (3).
  Next: `experiments/build_neuronal_graph_variant.py` attaches the values after its last node addition.
- Step 5. Changed `experiments/build_neuronal_graph_variant.py`: reads GTEx and HPA through `load_expression_tables`
  (the cell-class inputs too, only when the base graph carries expression columns), takes the brain-expressed catalysts
  from `brain_expressed_symbols` (the region rule; GTEx alone before), and, after its last node addition (the redox pools
  and the signalling-metabolite currency fix), calls the new `attach_expression_after_the_last_gene_node`, which attaches
  every expression column with `attach_expression_values`, raises if `gene_nodes_missing_expression` finds any gene node
  left without a value, and records the counts in `neuronal_variant_summary.json` (`expression_annotation`). A slice-lineage
  base graph (no expression columns; checked on `data/releases/v0.4/graph`) is written without them, as before. New
  options mirror the base build's (`--hpa-brain-region`, `--hpa-brain-region-column`, the cell-class inputs). ruff clean.
  Next: tests (fixture tests of the region rule and of the order defect; a source-order guard; a data test of built graphs).
- Step 6. Tests: `tests/test_expression_after_the_last_gene_stage.py` (the region rule on fixtures, TPM against nTPM; the
  refusal of a missing regional file; the ruled test on the build's stages: the base attachment, the manganese variant
  adding SLC30A10 and a neuronal-style blank KCNK1 row, the check failing on both in all three columns until the neuronal
  helper attaches the values; the slice lineage; an AST guard that no assignment of the node table follows the
  attachment in either builder; a data test of built graphs on disk, skipped here). 8 pass, 1 skipped, with the 3 of
  `tests/test_brain_expression_annotation.py`. A smoke run on the real pinned files (main checkout's `data/raw`, read only,
  script in the session scratchpad): the regional file has 20,162 genes over 11 regions; genes at 1 or more in some region
  by TPM 17,583, by pTPM 18,032, by nTPM 17,765 (a property of the file, not of a graph). On `data/releases/v0.4/graph_full`
  (in git, built 6 October 2026, history and not the current graph) the check finds no GTEx gap and the HPA column absent
  on 12,460 genes before attachment, and nothing after. Comments brought current in the readers of the flag:
  `experiment_data.py` (also the stale "reactions through their genes"), `measure_target_occupancy.py`,
  `apply_central_action_rule.py` (module and function docstrings), `report_build_exclusions.py` (the note's wording),
  `summarise_graph.py` (label), `tissue_representation_options.py`; `gene_protein_split.EXPRESSION_NODE_COLUMNS` takes
  the new column. ruff clean. Next: the full suite.
- Step 7. Full suite (before the last edits): 1 failed, 2715 passed, 52 skipped; the one failure is
  `tests/test_study_sheet_diagrams_current.py` for diagram `a644aab5-1739`, which depicts
  `mechanistic_pathway_learning/evaluation/experiment_data.py`, whose two comments changed (expected; not stamped, per the
  brief). Then: the neuronal summary records `expression_tables_read` once; `load_expression_tables` prints the
  missing-class-table line only for a path given; an end-to-end test of `build_physiology_graph` with Human-GEM stubbed
  (the written nodes carry the HPA column and the flag; the summary splits GTEx from HPA-alone). The data test was run
  by hand against a fake root holding `data/releases/v0.4/graph_full` (GTEx-only, no HPA column): it fails, naming
  12,460 gene nodes without `hpa_brain_region_max`, as it should on a graph built before this code. No rebuild was run.
  Docs left for the caller (not code comments, not edited): `docs/preregistration.md` line 1570 ("by the graph's own GTEx
  annotation"), `docs/experiment_design.md` line 124 ("brain_expressed (at least 1 TPM)", "reactions inheriting the
  largest value"). Next: the full suite again, then commit.
- Step 8. Full suite after the last edits: 1 failed (the same diagram `a644aab5-1739`), 2716 passed, 52 skipped. Committed
  on the local branch `item37b-region-rule-build` (not pushed), this log with it, unregistered as the brief asks. Open for
  the owner: the HPA column (TPM, pTPM or nTPM); whether 9.76's gate should keep a factor brain-expressed on HPA alone
  (the build now counts such edges); the reaction propagation defect; the two document passages above; the diagram stamp.
- 2026-12-12, step 9. Landed on `main` on 12 December 2026, by cherry-pick onto the landing branch `land-1212` (the
  owner's "Yes, land them" of 9 December 2026, decision 9.171 (4)), from the branch `item37b-ready` at `9aa2b720`:
  `01a4a9c8` as `9cf0bce2`, `90eb6f77` as `429a7846`, and the three log commits `605e4c3b`, `d0f99434` and `9aa2b720` as
  `261476c0`, `af9a0557` and `99780427`; the two merges of `main` into the branch and the two commits that only
  regenerated pages are not ported. The hashes in the steps above are the branch's. Where the branch met `main`: decision
  9.169's reaction rule (ends found by node type, the flag, `expression_below_detection` kept False on reactions) is
  kept and the HPA column is added to it; decision 9.155 (15)'s per-cluster file is threaded through
  `load_expression_tables` and the neuronal builder's `--hpa-brain-cluster`. The texts are dated by the landing and the
  HPA column is stated as the owner's ruling of 7 December 2026 (TPM) in `c3252bee`. The same day, `a90e5bd0` gives
  every reaction of the manganese variant's finished table its catalysts' brain value and flag, as the neuronal
  variant's attachment does for its own, and counts `catalyzes_reverse_transport` as catalysis (decision 9.169). The six
  pituitary lineage classes of item 37b are not built. No graph was built for the landing. Engineering only, no source
  interpreted.
