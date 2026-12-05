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
