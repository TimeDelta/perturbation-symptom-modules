# Untrue sweep, rows B: what the filing of 8 December 2026 made untrue (rows 9.162, 9.165, 9.166, 9.92, 9.107, 9.76, 9.81 and the rest of the log outside rows A)

Read on 8 December 2026 in the worktree `land-partD-1208` (HEAD `df43906c`, filing commits `fee608e3`/`a7c4d4f8`/`523e7cd9`/`df43906c`; the uncommitted changes to 9.97 and 9.151 read as they stand). No file in the worktree was edited. Rows 9.97, 9.112, 9.131, 9.135 and 9.151 belong to the sibling sweep (rows A) and are not covered here.

## Made untrue: four texts in two rows, and two status entries

### 1. Row 9.162, status cell: the reading of test 1's build
- Old (occurs once): `the build's reading on Fable owed;`
- New: ``the build read on Fable on 8 December 2026 (`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md`), which rules nothing and puts six questions to the owner (its section 8);``
- Why: the reading is now filed. The record proposes and rules nothing. Its six questions (construct weighting, opposition unit, the module-free reading beyond test 1, additions to the page, a compound set that can worsen, the grown arm's sign misses) are the owner's. The cell's next clause, "the construct weighting and the opposition unit the owner's", stays true.
- Evidence: record line 1 (title), line 3 ("8 December 2026. Model: Fable"), line 7 ("This pass proposes and does not rule."), lines 690-729 (section 8; line 692 "Each is the owner's to rule ... None gates the rebuild."), line 830 ("The record still rules nothing."). Filed in `fee608e3`.

### 2. Row 9.162, status cell: tests 2 and 3 being sourced
- Old (occurs once, including the cell's closing pipe): `tests 2 and 3 being sourced |`
- New: ``tests 2 and 3 being sourced, the records of the treatment-data passes G1 to G3 filed on 8 December 2026 (`docs/records/2026-12/treatment_data_posted_item_results_2026-12-07.md`, `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`, `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md`, and the Fable recheck of the G3 check's Opus part, `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`), none of which rules anything; their questions to the owner are gathered in section 11 of the G3 record |``
- Why: "being sourced" meant these passes. The status entry of commit `2279c70f` read "tests 2 and 3 are being sourced (the treatment-data passes' last check and synthesis wait for Fable ...)". The passes are filed now. "Being sourced" is kept because the replacement does not claim that the sourcing is complete: the G3 record (line 26) says the test 2 guideline CSV is at commit `0d9e8533`, which is not on `origin/main`.
- Evidence: G1 line 5, G2 line 5 and G3 line 5 all read "It proposes and does not rule". G3 recheck lines 58-60: "it does not settle the rule". G1 line 607 and G2 line 684 say their questions are "gathered with the others at the end of the G3 record". G3 line 1082 is section 11, and line 1084 reads "None of these is ruled here." Filed in `fee608e3`.

### 3. Row 9.166, status cell: the Fable check of the recount
- Old (occurs once): `the justification's counts reworded on 8 December 2026 (recounted on Opus) are owed a Fable check before they are relied on`
- New: ``the justification's counts reworded on 8 December 2026 (recounted on Opus) checked on Fable on 8 December 2026 (`docs/records/2026-12/decision_9166_recount_check_2026-12-08.md`), which reproduces every figure under the recount's matching rule, finds two points inexact (the parenthesis "one gene matching differently", and the 181 of the 232 the row leaves to be read as disagreements, of which 15 are and 166 are undetermined) and rules nothing; the owner's: which wording goes into the row, and what is done for gene nodes that GTEx holds under an older symbol (the record's questions 1 and 2)``
- Why: the check is now filed. The row's passage itself is not changed. The record's section 6 offers the owner new wording, which "the session files ... only on the owner's confirmation", and option (c) of its question 1 says the row as worded "leaves no wrong number in the row". So only the clause saying the check is owed is replaced, and the replacement does not adopt the proposed wording or say that the counts may now be relied on.
- Evidence: record lines 4-6 ("This record is that check. It proposes; it rules nothing"), line 22 ("Every figure in the row's passage is reproduced"), section 1 (lines 20-37), section 7 (line 211 question 1; line 219 question 2), section 6 (line 174 heading). Filed in `fee608e3`.

### 4. `configs/decision_status.json`, entry 9.162: new class owner
- New reason: "test 1's build of 7 December 2026 read on Fable (docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md) and the records of the treatment-data passes G1 to G3 filed on 8 December 2026 (their questions gathered in section 11 of docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md), none of them ruling anything; the owner's: the construct weighting and the opposition unit, with the reading's four other questions, and the treatment-data records' questions"
- Why: both things the old reason said were owed are now filed. What is left in the row is the owner's.
- Caveat: if the session counts the row's "tests 2 and 3 being sourced" as work it still owes first (for example landing the test 2 guideline record, commit `0d9e8533`), the class stays session, with that clause leading the reason.

### 5. `configs/decision_status.json`, entry 9.166: class stays session
- New reason: "ruled 7 December 2026; built on item37b-ready, on main when that branch lands; the justification's counts reworded on 8 December 2026 (recounted on Opus) checked on Fable on 8 December 2026 (docs/records/2026-12/decision_9166_recount_check_2026-12-08.md: every figure reproduced, two points found inexact); open for the owner: which wording goes into the row, and gene nodes that GTEx holds under an older symbol (the record's questions 1 and 2)"
- Why: the clause saying the Fable check is owed is now untrue. The class stays session because the landing of `item37b-ready` is still owed. The entry was already session on that ground before the check was owed (commit `5fb9f9cd`). The record's two questions are added as open for the owner, in the same style as 9.97.

After the edits both rows change, so their `row_sha256` must be set again with `check_decision_status.py --set`.

## Checked and still true (no change)
- **9.162:** "(Fable passes scheduled for 5 December 2026)" is the history of the 5 December passes, which ran before this filing. "Test 1 was read on Fable on 5 December 2026" is still true. So are "The construct weighting ... and the opposition unit ... stay open" and "the construct weighting and the opposition unit the owner's", because S3 rules nothing. "In parallel: STAR\*D and CATIE access through a faculty lead recipient (9.131)" is still true, and G2's section 9 confirms the route.
- **9.165:** the row names no pass as owed. Point (6) stays the owner's "none". The D record (`label_view_audit_9165_2026-12-07.md`, filed in `fee608e3`) "does not reopen point (6)" (line 9), and its question 1 (line 636) sits beside the ruling: that is a question for the owner, not a text the filing made untrue. The status entry is still true. One note for the session: the row does not name the D record.
- **9.166:** the row's passage ("one gene matching differently", "renamed genes", "the pinned files") is left as it is. S6 finds these inexact but leaves the wording to the owner (section 6, last paragraph; question 1).
- **9.92:** "(e)'s Fable search parked" and "whether pitavastatin enters at all, and on what ground (put to the owner 7 December 2026)" are still true. P9 was not filed: it stopped on a fallback off Fable (`after_run/P9_round1_outcome.md`). The status entry is still true.
- **9.107:** these clauses are all still true, because P5 and P7 were not filed (both stopped on a fallback; `after_run/P5_round1_outcome.md` and `after_run/P7_round1_outcome.md`). The status entry, "(c) metaboliser status: a Fable pass first", is still true too.
  - "(c) queued for a Fable pass"
  - "item 24's Fable pass expands the table ... before the v5 rebuild builds the graph"
  - "folded into the item 24 / enzyme-table Fable pass (the item 37k coverage pass), shared with the Fable pass on (c)"
  - "queued a Fable pass to read before ruling"
  - "(c) stays open ... until that pass reports"
  - the status cell's "queued for a Fable pass before it is ruled" and "once item 24's Fable pass has expanded the table"
- **9.76:** no clause names a pass or record of this filing. The status entry is still true.
- **9.81:** "the per-edge list waits on a Fable pass the owner has not yet asked for" is still true: none of the 19 records compiles per-edge saturation constants, and S1 is per-protein pH optima under 9.135. "Option A, not yet ruled" is still true. The status entry is still true.
- **Rest of the log, outside rows A:** none of the 19 record names occurs outside 9.151. The Fable mentions near the subjects (in 9.68, 9.75, 9.80, 9.86, 9.88, 9.99, 9.113, 9.114, 9.122, 9.127, 9.130 and 9.132) are about earlier passes, and the P, S and G labels found elsewhere are other uses (the hypothesis P1, scenarios). No row outside rows A says a bibliography entry is owed.
- **Study sheet:** `docs/study_sheet.md` has no line on test 1's build reading, the treatment-data records or the 9.166 recount.

## Files
- Progress log: `rows_b.progress.md`.
- Verification script, applied to a scratch copy: `rows_b_work/replacements.py`. Its results: each old text occurs once; rows 9.162 (6,231 characters) and 9.166 (4,123 characters) keep three cells and paired bold markers; every record path exists.
- Outputs: `rows_b_work/row_9.162_after.txt`, `rows_b_work/row_9.166_after.txt` and `rows_b_work/replacements.json`.
