# fix_verify_round1.progress.md: independent check of fix round 1 on owner_questions_1208.md (8 December 2026)

Task: check that the fixes resolve critic.md; read records myself, not the fix log. Collation only; no outside source.
Records: /home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/ (HEAD).
Run on Opus 5.5 (collation against repository records; no outside source read).

## Step 1 (start)
- Read critic.md and fix_round1.progress.md. Backups of the earlier sheet exist in fix_round1_work/.
- Next: confirm worktree HEAD, locate the records, read the sheet's opening, section 2 and the seven new entries.

## Step 2 (diff and the four Nax entries)
- Worktree HEAD df43906c; `git diff fee608e3 HEAD -- docs/records/2026-12/` touches only the item 21 record (+9 lines).
- Diff of the sheet before/after saved as fix_verify_round1_work/diff.txt (hunks: opening, counts, section 2 title and
  opening, emphasis restorations, Nos. 69/70/77/78 restructured, No. 201 moved, Nos. 204-210 and 4.5 added).
- No. 204 (Salgado-Mozo licence): every quotation found in nax record at the cited lines (250-252, 258-259, 249-250,
  257-258 within 252-258, 697). Correct.
- No. 205 (Hiyama 2002): quotes at 703-705, 700-703 (ellipsis for the hash), 716, 698-699. Correct.
- No. 206 (Grob 2004): quotes at 711-712, 694-695, 706-711 (two ellipses), recheck 115-116. Correct.
- No. 207 (Tremblay 2011): recheck 112-114 and 108-112, record 713-714 and 730. Correct. The filed record's
  corrections table (739-768) carries no Tremblay route, so "Since it was asked" is right.
- Next: pH compartment, isozymes, predictors records for Nos. 208-210; then No. 201 and the 4.5 notice.

## Step 3 (Nos. 208-210; the critic's table)
- Wrote fix_verify_round1_work/tools/findq.py (whitespace-normalised search, '...' as a gap, reports line range).
- No. 208 (lu2008dual): question at 952-955 exact; context quotes at 895/898, 959-960, recheck 146-148 exact; heading
  5.4 at line 605 right. "Since" field attributes one wording to "lines 146-148, 268-269 and 388-389", but that wording
  is at 268-269 and 388-389 only; 146-148 reads "is unverified (routes tried, ...). For the owner to open:". Minor.
- No. 209 (kornhuber2015secretory): 909-913 (with ellipsis), 857-859 (item 9 starts 848), 1012-1013, recheck 97-98,
  "added 8 December 2026, B8" at 892: all exact.
- No. 210 (gado2025machine): 723-724, 893-894 (item 4; critic's 891-892 is item 3), 716, 718-719, 725-728, 899-900,
  check 122-124, recheck 124-125 and 223-224: exact. "and the preprint is not the typeset article in any case" cited
  as line 722; it runs 722-723. Trivial.
- Item 21 record exported at fee608e3 (fix_verify_round1_work/item21_at_fee608e3.md). Critic's table Nos. 1, 10, 12,
  13, 17, 21, 83, 173 and the fixer's 174: every quotation now found exactly, emphasis included, at the cited lines
  (No. 21's quote sits on line 291 of the cited 290-291; No. 10's 84-87 includes the options; both pre-existing, trivial).
- Nos. 103 and 124 (predictors 656-658, 668-670): exact with bold.
- 523e7cd9 is the commit that added the 9-line note after line 795; origin/main = df43906c. The sheet's line-number
  paragraph is right.
- Next: Nos. 69, 70, 77, 78 (collator text), then No. 201, 4.5 notice, section 2, counts, numbering.

## Step 4 (Nos. 69, 70, 77, 78; numbering; emphasis sweep; No. 201)
- Nos. 69 (nax 463-464, 734-736), 70 (736-737, 236-238), 77 (golgi 610 + 620-622 with "...", 573-574), 78 (golgi
  33-35, 742-743): every quoted piece exact; labels now stand outside the quotation marks; no bracketed collator text.
- tools/parse.py on before/after: 203 -> 210 entries; Nos. 1-203 keep their headings; only No. 201 moved (5 -> 3.4).
  Section counts 65/104/37/4 match the opening; per-record counts in the opening match the Record: lines.
- Question blocks changed only for Nos. 1, 10, 12, 13, 17, 21, 69, 70, 77, 78, 83, 103, 124, 173, 174, 201 (all
  intended); body-only change No. 200 (note). No other question reworded.
- tools/emph_check.py over all 210 question blocks: no piece found only with emphasis stripped; every MISS was a parse
  artifact, each checked by hand (13, 14, 17, 21, 26, 27, 35, 78, 199, 201, 204, 210 to be checked: 14/26/27/35/199 next).
- No. 201: both quotations exact (768-770; 774). But the "Open part, put again as a question in the record's words"
  quotes a statement ("Whether that mean pools ... is not in the row."), not a question. Open part not asked. FINDING.
- Section 6: No. 78's cut is now mid-word "(t [...]" (new; was whole before) while the section says "cut at a
  sentence"; No. 17's cut was and is mid-sentence. Minor.
- Next: 14/26/27/35/199 by hand; row 9.151 and docs/status.md for section 2.

## Step 5 (emphasis sweep by maximal common runs)
- tools/emph_check2.py and emph_check3.py (record file first; lenient: flag only if no occurrence in the record family
  carries the same * ** ` counts). Real drops in question blocks, each confirmed at the cited line:
  No. 26 (item 21 l.444 "**Question M3 for the owner.**"), No. 27 (l.489 "**Question M4 ... chosen).**"),
  No. 35 (l.1042-1043 "*Options (C12, ... splits them):*"), Nos. 73/74/75 (Golgi l.595/598/606 "**Q1. ...?**",
  "**Q2. ...?**", "**Q3. ...?**"), Nos. 101/102/104/105 (predictors l.637/648/659/663, bold lead sentences).
  False positives: No. 70 (another file's copy), No. 78 (the label), No. 201 (run widened over the next line's *).
- So the opening's new claim "quoted as its record words it, emphasis marks included" is false for 10 entries. The
  earlier opening said "(some quotations drop the record's bold marks)", which was true. FINDING (regression).
- Next: row 9.151 and docs/status.md for section 2.

## Step 6 (section 2, status.md, 4.5 notice, coverage sweep)
- Row 9.151 is line 261 at a7c4d4f8 and at df43906c; both quoted sentences exact. The row uses "the v5 rebuild" once
  ("before the v5 rebuild") and "the rebuild" elsewhere.
- Records' use of "v5": the cyclase record says "the v5 rebuild" (lines 465, 469) and "does v5 wait" (616); the
  MAR11311 and item 21 records never say v5. So section 2's sentence "The records say "the rebuild"; row 9.151 calls
  it "the v5 rebuild"" is wrong for the cyclase record (pre-existing sentence, kept by the fix). FINDING.
- Title and counts: 23 = Nos. 1, 2, 3, 9, 13-23, 28-35; 42 = 4-8, 10-12, 24-27, 36 (13 by the row) + 37-57, 58-65
  (29 on a condition). Matches. MAR11311 record lines 534-536 and item 21 line 183 ("a finding the session needs
  before the rebuild") exact.
- docs/status.md: at a7c4d4f8 stamped fee608e3, at df43906c stamped 523e7cd9; otherwise identical. 9.151 in
  "Waiting on the owner (58)"; "v5"/"rebuild" occur only in draft file names. The sheet's sentence holds for the copy
  it read; the stamp on main now differs. Trivial.
- 4.5 notice: curation record 670-674, check 95-98 exact; check 180 and recheck 90 right; No. 181 is M2's question.
- Sweep of every "owner to open"/"address for the owner" in the 19 records, checks and rechecks: every address is in
  the sheet or carried by reference (No. 172 for the Golgi table). Nothing further missing.
- Section 6 copies: No. 26 and No. 101 also lack the record's bold there.
- Next: write fix_verify_round1.md; verdict "fix".

## Step 7 (done)
- Wrote fix_verify_round1.md: verdict fix. Material: (1) ten question blocks still drop emphasis while the opening now
  says "emphasis marks included" (Nos. 26, 27, 35, 73, 74, 75, 101, 102, 104, 105; section 6 copies of 26 and 101);
  (2) No. 201's open part is labelled "put again as a question" but is a statement, and no record asks it;
  (3) section 2's "The records say "the rebuild"" is wrong for the cyclase record. Minor: No. 208 attribution of one
  wording to 146-148; section 6 No. 78 cut mid-word; "..." elision not explained in the opening; small line points.
