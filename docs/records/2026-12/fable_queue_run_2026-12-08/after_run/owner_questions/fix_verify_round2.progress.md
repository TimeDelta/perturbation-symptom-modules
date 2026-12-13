# fix_verify_round2.progress.md: independent verification of fix round 2 on owner_questions_1208.md (8 December 2026)

Task: check the sheet against the records for the critic's and verify round 1's findings; do not trust the fix log.
Collation only; no outside source. Records: worktree land-partD-1208 at df43906c, docs/records/2026-12/. Work dir:
fix_verify_round2_work/. Run on Opus 5.5.

## Step 1 (start)
- Read critic.md, fix_verify_round1.md, fix_round1.progress.md, fix_round2.progress.md.
- Next: read the sheet's opening and section 2; check git state of worktree.

## Step 2 (section 2 against row 9.151, status.md and the records)
- Row 9.151 is line 261 of docs/open_decisions.md at df43906c. Both sentences section 2 quotes from it are exact
  ("**MAR11311 is read before it is ruled, and the rebuild waits for it** (the owner, 7 December 2026: "option c")" and
  "the rebuild waits for the pass and for the owner's rulings on what it proposes (the owner, asked whether it waits for
  the pass alone or for their rulings too: "my rulings")"). The row says "before the v5 rebuild" once and "the rebuild" elsewhere.
- docs/status.md at a7c4d4f8 stamped fee608e3, at df43906c stamped 523e7cd9; only line 3 differs; 9.151 in "Waiting on
  the owner (58)" at line 21 in both; "v5"/"rebuild" only in draft file names (line 78). Sheet's sentence holds.
- "v5": no hit in the MAR11311 or item 21 record; cyclase record lines 53, 465, 469, 616. Sheet's sentence holds.
- MAR11311 lines 534-536 hold "What blocks the rebuild" / "Q-A, and Q-B if Q-A is (ii) or (iv)." Item 21 line 183 holds
  "a finding the session needs before the rebuild (F1)".
- FINDING: item 21 record (fee608e3) line 171 "| MAR00052 (group 2) |", line 83 "MAR00052, MAR04696 and MAR08544 are among
  the 155 and are read in group 2"; section 3 "Group 1 of the 155: the 18 removals" = R1-R7 and R9-R19 (18). R8 (No. 14)
  is MAR00052, a group 2 removal. Section 2's opening says "Nos. 13 to 23 and 28 to 35 are the group 1 removals and the
  changed reactions ..., which both options of No. 1 include"; section 2.3's opening says "the group 1 removals (Nos. 13
  to 23)". Both put No. 14 in group 1 against the record. The count of 23 still holds (No. 14 is tied by its own words).
- Next: counts and per-record counts; numbering vs earlier render.

## Step 3 (counts, numbering, the seven added requests, the listed quotations)
- Counts (tools/parse.py): 210 entries, numbers 1-210 each once; sections 2/3/4/5 = 65/104/37/4; per-record counts match
  the opening's list (sum 210).
- Numbering: every heading of Nos. 1-203 identical to the first render (fix_round1_work/owner_questions_1208.before.md);
  No. 201 moved from section 5 to 3; no other entry changed section. Question blocks changed since the first render:
  Nos. 1, 10, 12, 13, 17, 21, 26, 27, 35, 69, 70, 73-75, 77, 78, 83, 101-105, 124, 173, 174, 201 (qdiff_r0_now.txt).
  Each change read: emphasis restored, labels moved outside quotation marks, a cut split into separately quoted parts,
  or a line cite corrected; no wording of a record changed. No. 201 gained a second quoted line (line 774) and the
  sheet-worded question, outside the quotation block and marked as the sheet's.
- Nos. 204-210: every quotation in question, context and since fields read at the cited lines (Nax record 249-259,
  694-716, 730; Nax recheck 106-116; compartment record 605, 893-898, 948-960; compartment recheck 146-148, 268-269,
  388-389; isozymes record 846-860, 888-914, 1004-1013; isozymes recheck 92-98; predictors record 714-729, 883-900;
  predictors check 118-124; predictors recheck 122-126, 221-225). All exact; sections named right (isozymes item 12 is
  section 6, 7.3 at 1004; predictors "Still open after the recheck's corrections" at 883). No. 208 since-field and No.
  210 line 722-723 now right.
- Critic's table and verify round 1's ten: all pieces exact at the cited lines with emphasis (tools/find.py, item 21 at
  fee608e3): Nos. 1, 10, 12, 13, 17, 21 (line 291), 26, 27, 35 (1042-1043), 73-75, 83, 101-105, 124, 173, 174.
  Nos. 69, 70, 77, 78 labelled pieces exact.
- Row 9.135 (line 256) quotations in Nos. 99 and 201 exact. Compartment record 768-774 holds No. 201's quotations.
- Next: sweep all question blocks for emphasis and for "..."/"[...]" of the sheet; section 6; prose rules.

## Step 4 (sweeps)
- tools/sweep.py: every question block covered by runs (>= 12 chars) of its record family (item 21 at fee608e3) with
  emphasis adjacency checked. Uncovered text is only labels, quotation marks and short ids (MAR09941, TMCO1, MAR07629,
  MAR03138 "with"). Emphasis flags: Nos. 10 and 12 (a label run matching record text; false), No. 201 (run carried into
  the next line's "*Overtaken"; false). sweep_out.txt.
- Ellipses in question blocks: one "[...]" (No. 134), the G3 check-recheck record's own. No "..." in any block.
- Section 6: every copy is the block in full or cut at a sentence end and marked " [...]" (11 cuts: Nos. 12, 17, 65,
  70, 78, 80, 82, 90, 132, 144, 166); labels match the headings. Copies of Nos. 26 and 101 carry the marks.
- Next: prose rules on text added in rounds 1 and 2; read new notes.
- 4.5 notice: curation record 670-674 (section 13 at 633), check 95-98 and 180, recheck 90: exact.
- Section 2.4 opening quotes "this removal is in group 2 (or group 3), not group 1" as "The record's entries"; the record
  holds no "not group 1" (0 hits); the words are the sheet's own field text, with "(or group 3)" merged. Pre-existing; minor.
- Row 9.151's status line: "owed before the rebuild: a Fable pass on MAR11311's sources and the other transmitter and
  calcium changes, then the owner's rulings on what it proposes; open: the calcium-store reactions, ...". The opening
  says the "my rulings" sentence "places" Nos. 24-27 (M1-M4); No. 24's note says the row lists the calcium-store
  reactions as not ruled and that they are placed as what the pass proposes. A reading, stated in the entry; minor.
- Item 21 record line 738: "| removed, group 2 (ordering proxy) | 12 | **12** (section 3.1 for MAR00052; section 15)".
  Confirms MAR00052 (R8, No. 14) is group 2.
- Next: list-comma check on prose added in rounds 1-2.
- List commas: new prose (rounds 1-2, prose_r0_now.diff) has no comma before a list's last "and"/"or"; the hits are
  clause commas. No inflated adjective found ("key" is the table's key). The avoided word: 0 hits in the sheet.
- Cyclase record 467-472 (No. 2's context) exact.

## Step 5 (verdict)
- Material: section 2's opening and section 2.3's opening put No. 14 (R8, MAR00052) among "the group 1 removals",
  which "both options of No. 1 include"; the record files MAR00052 in group 2 (lines 83, 171, 738), and MAR07634's
  change is outside the two lists (L1 (b) only). The count of 23 holds; the description does not.
- Minor: 2.4 opening quotes the sheet's own field text as "The record's entries"; the row's status line lists the
  calcium-store reactions as "open", apart from what is "owed before the rebuild" (No. 24's note states the reading);
  2.3's "the pass row 9.151 names" (the row orders "A Fable pass", not this record by name).
- Everything else checked holds. Verdict: fix. Report: fix_verify_round2.md.
