# fix_verify_round3.progress.md: third verification of owner_questions_1208.md (8 December 2026)

Task: verify that the round 3 edits (and rounds 1-2) resolve critic.md and fix_verify_round2.md. Collation only; no
outside source. Records: worktree land-partD-1208 at df43906c, docs/records/2026-12/ (item 21 record: lines after 795
are 9 lower than at fee608e3). Run on Opus 5.5. Work folder: fix_verify_round3_work/.

## Step 1 (start)
- Read critic.md, fix_verify_round2.md, fix_round3.progress.md (not relied on).
- Next: read the sheet's opening and section 2; export item 21 record at fee608e3; write a find tool.

## Step 2 (tools and section 2 sources)
- Exported all records filed in fee608e3 to fix_verify_round3_work/at_fee608e3/. Item 21 record: lines 1-795 identical
  at df43906c; lines 796+ at fee608e3 = lines 805+ at df43906c (diff check). Wrote tools/find.py (whitespace-normalised
  search within a line range; pieces split at "..." checked separately).
- Row 9.151 = docs/open_decisions.md line 261, md5 72b7770d at fee608e3, a7c4d4f8 and df43906c (saved row9151.txt).
- status.md: at a7c4d4f8 stamped fee608e3; at df43906c stamped 523e7cd9; only line 3 differs between them. 9.151 in
  "Waiting on the owner (58)" (line 21). "v5" occurs only in draft file names at line 78, among them
  `docs/drafts/v5_blockers_for_the_owner_2026-12-06.md` (a draft awaiting the owner). Note for the report.
- Item 21 record l.339: "| MAR20212, MAR20214, MAR20215 (added) | Ca2+ | the three merged calcium-store steps | 1116 | yes,
  section 5 |"; l.340 Golgi pair MAR20213, MAR20216 = P6. Row 9.151 body: "the five calcium-store reactions MAR20212 to
  MAR20216". Golgi record head (l.20-24): "This record proposes nothing for the graph and rules nothing"; serves 9.151
  step (3) and sheet question 29 (the Golgi pair only).
- Observation: section 2 places Nos. 24-27 (M1-M4, sheet q.29's three merged steps) with the rebuild on the sheet's
  reading; section 3.2 places the Golgi half of sheet q.29 (Nos. 72-78) under "not the rebuild" citing the same row
  status clause. Distinction available (P6 proposes nothing; P2 drafts PROPOSED rows in 5.5) but unstated. Minor.

## Step 3 (Nos. 204-207, Nax record and recheck at df43906c; Nax record unchanged since fee608e3)
- No. 204: question quotes l.250-252 and l.258-259 exact (bold marks included); context quotes l.249-250, 257-258, 697,
  252 exact; HTTP 403 at l.231 holds; section 3 spans l.214-260 so "section 3, Licence" right.
- No. 205: l.703-705 exact; l.700-703 (two pieces) exact; l.716, l.698-699 exact.
- No. 206: l.711-712 exact; l.706-711 (three pieces) exact; l.694-695; recheck l.115-116 exact.
- No. 207: recheck l.112-114 exact; l.108-112 exact; record l.713-714 exact; l.730 exact; recheck section is "3.6"
  under Round 1, section 3. "The filed record does not carry ... the address": the record carries the DOI
  10.1152/jn.00417.2010 at l.320 and in its bib draft l.635, but not as an address for the owner. Nit only.
- Next: Nos. 208-210.

## Step 4 (Nos. 208-210)
- No. 208: compartment record l.952-955 exact (bold included); l.605 heading, l.895 and l.898 pieces, l.959-960 exact;
  recheck l.146-147, 268-269, 388-389 exact. Item 10 runs l.918-962 in section 9 (l.882).
- No. 209: isozymes l.909-910 and l.911-913 exact (bold included); l.857-859, l.1012-1013 (section 7.3 at l.1004),
  l.892 "added 8 December 2026, B8" exact; recheck round 1 section 3 (l.78) l.97-98 exact.
- No. 210: predictors l.723-724, l.893-894 exact; l.716, 718-719, 722-723, 726, 727-728, 899-900 exact; check C-5
  l.122-124 exact; recheck l.124-125 and l.223-224 hold the address.
- All seven added requests hold. Next: parse the sheet; check the critic's ten quotations and Nos. 69, 70, 77, 78.

## Step 5 (critic's quotations, collator notes, No. 201, counts)
- Wrote tools/parse.py. Sheet: 210 entries, Nos. 1-210 each once; sections 2/3/4/5 = 65/104/37/4; subsections 2.1-2.5
  = 2/7/27/21/8. Per-record counts equal the opening's list (sum 210). 23 tied by records (1, 2, 3, 9, 13, 15-23,
  28-35, and 14) and 42 others (4-8, 10-12, 24-27, 36, 37-57, 58-65): both right.
- Critic's ten quotations (Nos. 1, 10, 12, 13, 17, 21, 83, 103, 124, 173) plus 174, 26, 27, 35: every piece exact
  with marks, item 21 record at fee608e3, predictors at df43906c.
- Nos. 69, 70, 77, 78: labels stand outside the quotation marks; each quoted piece exact (Nax l.463-464, 734-736,
  736-737, 236-238; Golgi l.610, 620-622, 573-574, 33-35, 742-743). Golgi Q1-Q3 and No. 72, 76 exact.
- No. 201: question 3 (l.768-770) exact; l.774 exact, quoted apart; the open part put as a question marked "in this
  sheet's words and not the record's"; row 9.135 quotations at l.256 exact; context l.352-354 and 701 exact; recheck
  lists 2 (in part) and 4-8 for the owner (l.150, 270, 390): holds.
- Groups of Nos. 13-57 match the record (group 2 = R20-R30 + MAR00052; group 1 = R1-R7, R9-R19).
- Next: compare numbering and question blocks with the earlier renders.

## Step 6 (numbering, wording, sweep, section 6)
- Headings of Nos. 1-203 identical to the first render (fix_round1_work/owner_questions_1208.before.md); only No. 201
  changed subsection (None -> 3.4). Round 3 changed no entry text (fix_round3_work before-copy vs now: 0 entries).
- Question blocks changed since the first render: Nos. 1, 10, 12, 13, 17, 21, 26, 27, 35, 69, 70, 73-75, 77, 78, 83,
  101-105, 124, 173, 174, 201. Read before/now side by side (qdiff_r0_now.txt): marks restored, labels moved outside
  the quotation marks, quotes split, line numbers corrected, No. 201 gains the l.774 quotation. No rewording.
- tools/sweep.py (6-token windows against record + check + recheck + folder, marks kept, straight quotes removed):
  uncovered tokens are only labels and short table cells. Every "Section 12 (line N)" cell quotation equals its cell
  at fee608e3 (No. 30 is a prefix of its cell, ending before "; C6b"). Short blocks Nos. 9, 11, 125, 142, 169, 199
  checked by hand: exact.
- Bold and backtick marks balance on every line; the avoided word: 0 occurrences.
- Section 6: 76 copies; 65 full, 11 cut at a sentence end with " [...]"; every label matches its heading.
- Section openings 2.2, 2.5, 3.1, 3.2, 3.4: quotations exact (MAR11311 l.534-537; row 9.97 l.217; row 9.135 l.256;
  controls l.7-8; row 9.151 l.261). Row 9.151 says "the rebuild" 8 times and "the v5 rebuild" once.
- Next: collator text in other fields; prose wording; write report.

## Step 7 (prose, remaining checks, verdict)
- Sheet prose (opening, section openings, notes): every ", and" / ", or" hit joins clauses or two items; no comma
  before the last item of a list of three or more. No inflated adjective ("key" at l.3457 is the table key).
- Bracketed text inside quotations outside the question blocks: "enter[s]" (No. 6) is the record's own (MAR11311 l.447);
  the others are the records' "[c]", "[r]", "[fix, 8 December]", "[added after the check, C-3]" and similar.
- 523e7cd9 is the only commit after fee608e3 that changed the item 21 record; origin/main = df43906c and holds fee608e3.
- Section 3.2 quotation "until the Golgi pair is ruled (P6)" exact at item 21 l.415.
- Verdict: resolved. Five minor points for the report (Golgi half of sheet question 29 placed apart from Nos. 24-27
  without a stated reason; "which places Nos. 10 to 12, 24 to 27 and 36" before the qualification; status.md lists
  the draft v5_blockers_for_the_owner_2026-12-06.md; row 9.151 says "the rebuild" 8 times and "the v5 rebuild" once;
  No. 207 "does not carry ... the address" while the record holds the DOI at l.320 and l.635).
- Next: write fix_verify_round3.md.

## Step 8 (done)
- Wrote fix_verify_round3.md: verdict resolved, five minor points. Checked the report for the avoided word and for a
  comma before a final and/or.
