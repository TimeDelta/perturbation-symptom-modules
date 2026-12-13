# Three small items owed before the v5 rebuild: working log (5 December 2026)

Engineering pass on Opus 5.5 (not research: no new source is read; licence cells are copied from the Fable record of
4 December 2026). Branch `v5-small-items-2026-12-05` from `origin/main` at `1fa8e83`. Committed locally, not pushed.

Items:

1. `docs/data_sources.md` rows 24 and 25 (the HPA release 26.0 downloads): licence and version cells from
   `docs/records/2026-12/v5_rebuild_research_2026-12-04.md` section 1.4 (decision 9.155 (4)); the quotation in
   `docs/label_source_review.md` section 11 if that is where they are kept; 9.155's status cell; the status check.
2. `experiments/report_build_exclusions.py` and `docs/generated/build_exclusions.md`: the six uncounted drop sites,
   counted where that can be done without changing which rows are dropped; tests.
3. Stale status entries of 9.26 and 9.132 (`docs/open_decisions.md`, `configs/decision_status.json`).

## Log

- 2026-12-05, step 0: branch created and renamed; this log started and registered as a draft in
  `configs/documentation_registry.json`. Next: read the record's section 1.4, rows 24 and 25 and section 11.
- step 1 (item 1, read): `docs/records/2026-12/v5_rebuild_research_2026-12-04.md` section 1.4 holds four proposed
  cells (licence and version for rows 24 and 25 of `docs/data_sources.md`, file lines 29 and 30). Rows 24 and 25 read
  as the record says ("CC BY 4.0, verified 20 October 2026 ..." and "... again 28 November 2026 (the quote in the row
  above)"). The row-25 cell's "the quote of the atlas aggregate row" is row 37 (file line 37); "as the row below
  records" is row 26 (file line 31), which does record the two unread routes. `docs/label_source_review.md` is a record
  "extended by new sections"; section 11 is the 11 October re-reading, and later licence quotations went into dated
  sections of their own (47, with HPA at 47.2 on 28 November; 48). So the 4 December quotation goes in a new section 49,
  not inside section 11. CLAUDE.md's pointer ("section 11") is older than that convention; not edited (owner's file).
- step 2 (item 3, read): 9.26's last cell says "Two things still to do" and then "**Both routes built 14 October**"
  (commit `39af298`, `experiments/map_brenda_regulation_to_graph.py`); the rebuild wires it (`scripts/rebuild_data_layer.sh`
  stage `brenda`); the triage of 24 November classed it A, nothing owed. Its status class is "session", reason "the
  ChEBI route over the unmatched ligand names, and the class-level records": both are the two routes built on 14
  October. Class should be "record".
  9.132's middle cell lists "the drug-target screen's ChEMBL identifier-cache repair" as owed (registered 23 November
  2026, commit `a0582b9`); the repair was built 20 November 2026 in commit `f71a3aa` (`configs/chembl_parent_corrections.csv`,
  184 rows on ChEMBL_37, read by `read_pubchem_to_chembl`, guard tests `tests/test_chembl_parent_corrections.py`).
  The same claim stands in `docs/preregistration.md` (amendment of 23 November, "What it owes"); out of scope, reported.
  9.132's class "owner" ([R 8]) stands. Next: write the item-1 cells.
- step 3 (item 1, written): rows 24 and 25 of `docs/data_sources.md` carry the record's four proposed cells (licence
  cells replaced whole; version cells with the release at the head, "The address served the same bytes on 4 December
  2026." before the history, and row 24's history naming version 25.1). Every quotation checked by script against
  the record: all present verbatim. One wording change from the proposal, a reference and not a fact: "This row and
  the two below" became "This row, the cluster-type row below and the single-cell-type row", because the per-cluster
  row was put between them on 4 December; for the same reason the single-cell-type row's "(the quote two rows above)"
  became "(the quote of the brain-regions row above)". New section 49 of `docs/label_source_review.md` holds the
  quotations and where each was read, copied from the record (each quote and hash checked by script against it).
  9.155's status cell: (4)'s cells written 5 December 2026; the per-type-file question of the record's section 1.5
  added as open for the owner (the version cell of row 25 states it as the owner's). `check_decision_status.py --set
  9.155 owner` with the reason updated.
- step 4 (item 3, written): 9.26's status cell opens with **nothing owed** and a dated note; class set to record.
  9.132's middle cell carries a dated correction beside the cache-repair claim, and its status cell excepts the
  repair; class stays owner, reason updated (--set).
- step 5 (study sheet): the edits made two diagrams stale, 098c9a09-8f0f (9.155) and 88631e83-33d4 (9.132). The doc
  reads revision 232 (the copy's export revision); both widgets read through the docs connector and saved with
  `experiments/extract_study_sheet_reads.py`: byte-identical to the stamped sources. Neither depicts the licence
  cells, the per-type file or the ChEMBL cache; both still read true ("of these only 9.155's lanes are built"; "what
  is owed is 9.132"). Stamped both at revision 232. The four study-sheet and decision tests pass. Next: commit the
  log and the documents, then item 2.
- step 6 (item 2, read): `docs/drafts/build_exclusion_report.progress.md` and the report's six gaps read. Each drop is
  made by a function whose kept rows can be left untouched while the dropped ones are collected, so all six can be
  counted without changing which rows are dropped:
  the SIDER route's qualification (one expression, `has_dominant_target and has_admitted_atc_code`, replaced by
  `sider_disqualification_reason`, which returns None exactly when that expression was true and otherwise the OnSIDES
  route's reason names); the SIDER route's excluded drugs and rejected indication rows (counted where they are
  skipped); the HPO annotations whose gene is not a graph gene (`monogenic_evidence_reports`, optional list); the
  curated label rows whose drug has no node (`curated_label_reports`, optional list); the Open Targets statements that
  join no item (`reliability_reports`, optional dict by reason); the base graph's join (`join_edge_layers` and
  `dropped_edge_counts`, the same expression moved into a function) and its signaling self-loops
  (`build_signaling_layer`'s counts gain `self_loops_skipped`).
- step 7 (item 2, written): the assembler writes `left_out` in evidence_summary.json (and `rejected_indications` when
  the flag is given); the graph writes `edges_dropped_without_a_node_at_an_end` and `self_loops_skipped` in
  graph_summary.json. `experiments/report_build_exclusions.py` reads them (ASSEMBLER_LEFT_OUT_RECORDED and three base
  graph keys); its two gap lists are removed; a summary written before 5 December 2026 shows "the key is not in the
  file" on the rows the build always writes. Tests: `tests/test_build_exclusion_counts.py` (new: the qualification
  grid against the old expression, each stage's kept rows unchanged with the counting and its counts, the summary
  read back through the report) and `tests/test_report_build_exclusions.py` (updated); the related loader, graph and
  Open Targets tests pass (112 passed, 2 skipped). The edit made two diagrams stale, 64d7b2e6-81e2 and d282955a-f81a
  (they depict `assemble_evidence_table.py` and `curated_label_events.py`); the doc reads revision 232, both widgets
  read and saved byte-identical to their stamped sources, neither depicts what a stage counts; stamped at 232.
  Next: commit the code, regenerate `docs/generated/build_exclusions.md`, run the generators and the full suite.
- step 8 (pages): `origin/main` had moved by five commits (test 1 of 9.162, to `567c1ff`); the branch was rebased onto
  it, `docs/generated/build_exclusions.md` regenerated at the rebased code commit (3 of 49 sections built, no
  `data/processed` here; 0 gaps). The clone was shallow at depth 1000 (1,099 commits reachable), so the history
  generators refused; `git fetch --unshallow origin main`, then every generator under "Documents" and
  `generate_docs_index.py`. The docs index filed this log under "Other documents": `docs/v5_small_items_*.md` added to
  the "Documentation and jobs" topic rule beside `docs/build_exclusion*.md`. Stamp-only pages discarded.
  Next: commit the pages, run the full suite.
- step 9 (suite): pages committed (`555c9696`); `check_decision_status.py` sorts every open row; the full suite at
  `555c9696`: 3234 passed, 51 skipped, exit 0 (6 min 14 s). Branch `v5-small-items-2026-12-05`, local, not pushed.
