# HPA cell-class build of decision 9.155: progress log

Engineering pass started 4 December 2026 (Opus 5.5, worktree branch `worktree-agent-a613a697cd46adcb8`, branched
from `main` at `5461e1d`). The task: build what decision 9.155 rules (parts (1) and (6) to (16), ruled 27 November
and 3 and 4 December 2026), the cell class of each of the 48 single-nucleus cluster types of the pinned HPA release
in `CELL_CLASS_OF_CLUSTER_TYPE` and the class builds (6) to (13), so that the raw fetch of
`scripts/rebuild_data_layer.sh` stops failing. Engineering only: no source is interpreted here; every mapping is
taken from the owner's rulings in row 9.155 and the records it names. Part (15), how the atlas-derived classes are
put on HPA's scale, is open and is not built; the present scaling is kept for those classes.

This log is appended after every file read, change and test run: what was read or done, what it showed, and the next
step.

## Log

- Step 1. `bash scripts/resume_jobs.sh --status`: "resume_jobs: no registered jobs", so no job runs
  `scripts/rebuild_data_layer.sh` and its header may be edited. Read row 9.155 of `docs/open_decisions.md` (8,918
  characters): parts (6) to (16) as listed above; "owed before a rebuild: the mapping of (6) to (13) in
  `CELL_CLASS_OF_CLUSTER_TYPE` and the class builds". Next: read the 3 December record's mapping table and section
  10, and the 4 December Purkinje record.
- Step 2. Read `docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` (all, with section 10) and
  `docs/records/2026-12/hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md` (all). The 48 types and their
  classes are in the 3 December record's section 7 table; under 9.155 (12) "schwann cells" is left out (no class) and
  under (10) "serotonergic" is pooled into no class, so 46 types take 17 classes. Purkinje option E: (H + R) / 2, H
  HPA's published "cerebellar purkinje cells" profile (11 nuclei), R the other 31 nuclei of atlas cluster 314 (the
  cluster's reads less H's, over HPA's genes; H's reads recoverable from the type table by its one-read step). Read
  `brain_expression_descriptors.py` and `siletti_cluster_classes.py` on `main`, and the parked branch's two commits
  (`f87ab5a`, `c739bcb`, based on `91bc9b8`): they add 397, 314, 334, 432 as cluster classes, the three cholinergic
  subcluster classes from the Splatter h5ad, and six pituitary lineage classes from HPA's single-cell-type table.
  Since `91bc9b8`, `main` changed `siletti_cluster_classes.py` (docstring only), `fetch_raw_sources.sh`,
  `build_physiology_graph.py` and `docs/data_sources.md`. Next: read every caller of the class table and the
  dopaminergic step.
- Step 3. Read every caller of the class table: `experiments/build_brain_expression_descriptors.py`,
  `build_cell_class_weights.py`, `write_expression_tables.py`, `check_hpa_downloads.py`,
  `build_dopaminergic_expression.py`, `measure_ambient_rna_hpa.py`, `write_descriptor_column_doc.py`,
  `graph/build_physiology_graph.py` (`load_cell_class_expression`), `scripts/rebuild_data_layer.sh` (the descriptors
  stage runs `build_dopaminergic_expression.py` before the descriptors) and `scripts/fetch_raw_sources.sh` (passes
  `--with-dopaminergic-reference` to the check under `--with-cellxgene`). Since `dopaminergic_neuron` is HPA's type
  under 9.155 (8), the atlas column of the dopaminergic step would collide with it, and the step's reference type
  ("splatter") is not in the pinned release, so the descriptors stage would stop there and the fetch under
  `--with-cellxgene` would report UNREADABLE. Next: measure the Purkinje read recovery on the pinned files.
- Step 4. Probe (scratch script, not committed) on the main checkout's pinned files: HPA's "cerebellar purkinje
  cells" values are rounded to 0.1 nCPM, so the smallest non-zero value (2.4) is not the one-read step; refined by
  least squares over growing ranges the step is 2.385997 nCPM, every gene's value is within 0.0507 nCPM of a whole
  number of reads, H totals 565,070 reads (the 4 December record's figure) and HPA's factor is 1.34826. Atlas
  cluster 314: mean UMI x 42 nuclei is integral (largest deviation 2e-13); all 19,580 HPA genes are in the aggregate;
  R = 314 less H is never negative and totals 720,385 reads (the record's figure). Next: write the code.
- Design choices (engineering, each to be listed in the report):
  CHOICE 1. The two types in no class ("serotonergic", 9.155 (10); "schwann cells", (12)) are held in a separate
  mapping, `CLUSTER_TYPES_IN_NO_CLASS`, with the reason; `hpa_cell_class_table` leaves their rows out and still
  refuses a type in neither mapping.
  CHOICE 2. `hpa_cell_class_table` stays a function of HPA's table alone, so its `class_purkinje_neuron` is HPA's 11
  nuclei; the class of 9.155 (13) is formed after it from the aggregate (option E). With no aggregate the Purkinje
  column is left out, as every atlas-derived class is when its source is absent, rather than left at HPA's 11 nuclei,
  which is an option the owner did not rule.
  CHOICE 3. The scale of R and of the other atlas-derived classes is the route the code takes now (trimmed mean
  against the mean over the HPA brain classes), waiting on 9.155 (15). The reference leaves out every class with an
  atlas part, `purkinje_neuron` included, so R and the atlas classes are scaled against one reference whatever order
  the classes are joined in.
  CHOICE 4. The pituitary lineage classes of `f87ab5a` are not brought over: item 37b rules them and 9.155 does not
  touch them, but HPA's single-cell-type table they read is fetched and pinned by no script and is not on the disk, so
  bringing them over would drop the pituitary class from a rebuild. Stopped and listed.
  CHOICE 5. `experiments/build_dopaminergic_expression.py` is taken out of the rebuild and the fetch check, not
  deleted: whether it is kept as a check is not ruled (the 3 December record's section 6 names it as an option).
- Step 5. Wrote the mapping (`brain_expression_descriptors.py`: 46 types in `CELL_CLASS_OF_CLUSTER_TYPE`, 17
  classes; `CLUSTER_TYPES_IN_NO_CLASS`; `ATLAS_CLUSTER_RECORDED_BESIDE_CLASS`; `cluster_types_not_held`;
  `add_dopaminergic_class` and `DOPAMINERGIC_CLASS_COLUMN` removed) and rewrote `siletti_cluster_classes.py`: cluster
  classes 397 and 334, the parked branch's three cholinergic subcluster classes and `anndata_column` (from `f87ab5a` and
  `c739bcb`), `hpa_type_reads`, `purkinje_class`, `brain_cell_class_table`, `atlas_scale_reference`; cluster 398 and
  the parked 314 and 432 cluster classes dropped. Corrected two comments in `peripheral_cell_classes.py` that named the
  dopaminergic class's step, and added to `hpa_brain_pseudobulk`'s docstring what the 4 December record measured of it.
- Step 6. Smoke run on the pinned files (scratch script, not committed): 48 types, 46 mapped, 2 in no class, 17
  classes, no ruled type missing; the HPA table is 19,580 genes x 17 classes. Purkinje: H 565,070 reads, R 720,385,
  step 2.385997 nCPM, HPA factor 1.34826, R's factor by the present route 0.54768 CPM per nCPM, so R is put at 1.826 x
  its CPM where HPA's method gives 1.3031 x (the 4 December record): the present route reads R about 40 per cent above
  HPA's method on this reference, and PCP2 in the class is 779.7 nCPM where the record's E (both halves by HPA's method)
  is 636.4. This is the open question of 9.155 (15), not a defect of the build; it goes in the report. With GTEx the
  peripheral classes are thyroid, pancreatic islet and pituitary (no GEO pineal files in the main checkout); the atlas
  cluster classes serotonergic (1,316 nuclei, factor 0.6918) and medial habenula (1,998, factor 0.6955); 22 class
  columns before the cholinergic classes. Next: the build scripts.
- Step 7. Build scripts and their callers: `experiments/build_cell_class_weights.py` (`assemble_class_expression`
  returns the table, the summary and the table stored beside purkinje_neuron; `--siletti-splatter`; anchor genes PCP2,
  TPH2, HCRT, AVP, HDC, CHAT), `experiments/build_brain_expression_descriptors.py` (`--siletti-aggregate` replaces
  `--dopaminergic-expression` and `--no-dopaminergic-class`), `experiments/write_expression_tables.py`,
  `graph/build_physiology_graph.py` (`load_cell_class_expression` reads the same classes in the same order;
  `--siletti-splatter`), `experiments/check_hpa_downloads.py` (no flag; names an unmapped type, a ruled type the file
  lacks and a Purkinje type whose reads cannot be recovered), `scripts/fetch_raw_sources.sh` (the dopaminergic
  reference flag gone), `scripts/rebuild_data_layer.sh` (header paragraph; the dopaminergic step replaced by a dated
  comment; `bash scripts/resume_jobs.sh --status` showed no job before the edit). Comments and docstrings corrected in
  `make_explanatory_figures.py`, `measure_ambient_rna_hpa.py`, `run_main_model_batch.py`,
  `write_descriptor_column_doc.py`, `brain_expression_weights.py`, `build_dopaminergic_expression.py`. Every changed
  script imports.
- Step 8. Tests: `tests/test_brain_expression_descriptors.py` (the 48 types of the pinned release, the classes of
  9.155), `tests/test_fetch_raw_sources_guards.py` (the check on the ruled release), `tests/test_brain_expression_weights.py`
  (the atlas cluster classes, the parked branch's subcluster tests adapted, the Purkinje class, the wiring of the graph
  build and the weight builder): 27 + 10 + 10 pass; the related files, 142 pass.
- Step 9. `docs/data_sources.md`: the use cells of the HPA cluster-type row, the per-dissection row, the aggregate row
  and the cluster-400 row say what the code reads since 4 December 2026, the earlier use kept as history.
- Step 10. Smoke run of `assemble_class_expression` on the main checkout's pinned files (scratch script, not
  committed): 19,580 genes x 25 classes (17 brain, thyroid, pancreatic islet, pituitary, serotonergic, medial habenula,
  three cholinergic; no GEO pineal files on disk); Purkinje as in step 6; serotonergic 1,316 nuclei (factor 0.6918),
  medial habenula 1,998 (0.6955); striatal cholinergic 269 nuclei (1634: 67, 1635: 130, 1636: 72; factor 0.6539),
  NGFR-negative basal forebrain 217 (1637: 143, 1638: 74; 0.6754), NGFR-positive 283 (1640: 21, 1641: 131, 1642: 131;
  0.6026), all in cluster 400; PCP2 779.7 nCPM in purkinje_neuron. Next: commit, register this log, full suite.
- Step 11. Committed 03e67b6 (build scripts, tests, data_sources rows, registry entry for this log) and 0235385 (index
  pages; `experiments/generate_docs_index.py` files this log under "The physiology graph"). Full suite started.
- Step 12. Scan of the registered living, generated and frozen documents for the classes built before 4 December
  2026 (scratch script): corrected the weights row of `docs/data_sources.md` (line 82), added a dated note under figure
  4 of `docs/figures.md`, and a clause in `docs/gene_protein_split.md` item 5; `experiments/write_descriptor_column_doc.py`
  now discloses beside `class_other_inhibitory_neuron` the 31 Purkinje nuclei diluted in "tfap2b+ inhibitory" (9.155
  (13)). Left for the report (not mine to edit or needing a built table): `docs/preregistration.md` lines 68 and 167-168
  (the confirmatory specification's class list: ten HPA classes, the dopaminergic class, all cells), row 9.155's status
  cell ("owed before a rebuild: the mapping ... and the class builds") and its part (1) ("None of them is a key"),
  `docs/generated/node_descriptor_columns.md` (needs the rebuilt table), the study sheet's diagrams c642a74c-b09e and
  098c9a09-8f0f and passage mtp7zsmsxgy.36327 (lane counts), and `docs/research_summary.md` line 272 (a dated
  history row, left).
- Step 13. Committed the document corrections (the commit after 0235385); the generated pages were current with no
  content change. Full suite on that commit: "9 failed, 2702 passed, 51 skipped, 4 warnings in 1203.35s (0:20:03)",
  all nine failures in `tests/test_study_sheet_diagrams_current.py` (diagrams 098c9a09-8f0f, 15448121-6479,
  64d7b2e6-81e2, 682dd4a6-8d52, a93e9443-3774, c642a74c-b09e, d282955a-f81a, e45d7aa9-175e; passage
  mtp7zsmsxgy.36327), left to the session that started this pass as its brief says. Pass done; nothing pushed.
