# Verification of fix round 3 on owner_questions_1208.md (8 December 2026)

Verdict: **resolved**. Nothing material is left. Every finding of the critic and of verify round 2 now holds against
the records. Five minor points follow. None of them is a misquotation or a statement that a record or row 9.151
contradicts.

This was collation only; no outside source was read. The records were read in the worktree `land-partD-1208` at
`df43906c`, which is `origin/main` and holds `fee608e3`. Every record filed in `fee608e3` was also exported as filed
(`fix_verify_round3_work/at_fee608e3/`). For the item 21 record, lines 1-795 are identical in both commits. Lines 796
and after at `fee608e3` are lines 805 and after at `df43906c`. `523e7cd9` is the only commit since `fee608e3` that
changed the record. The fix log was not relied on. Tools are in `fix_verify_round3_work/tools/`:

- `find.py` finds a quotation, with whitespace normalised, inside the cited lines. Parts split at "..." are found
  separately.
- `parse.py` splits the sheet into entries.
- `sweep.py` covers every question block with 6-word runs of its record, check, recheck and folder. Emphasis marks and
  backticks are kept, so a dropped mark shows up as an uncovered word.

The progress log is `fix_verify_round3.progress.md`. Run on Opus 5.5.

## What was checked and holds

### The seven added requests (Nos. 204-210)

Every quotation in the question, context and since fields is exact, marks included, at the lines cited. Every file
and section named is right.

- **No. 204** (Nax record): lines 250-252 and 258-259; context lines 231, 249-250, 252, 257-258 and 697. Section 3
  runs from line 214 to line 260.
- **No. 205**: lines 703-705, 700-703, 698-699 and 716.
- **No. 206**: lines 711-712, 706-711 and 694-695; recheck lines 115-116.
- **No. 207**: recheck 3.6, lines 108-114; record lines 713-714 and 730.
- **No. 208** (compartment record): lines 952-955, inside section 9 item 10 (lines 918-962); lines 605, 895, 898 and
  959-960; recheck lines 146-147, 268-269 and 388-389.
- **No. 209** (isozymes record): lines 909-913, inside section 6 item 12 (from line 892, "added 8 December 2026,
  B8"); lines 857-859; section 7.3 lines 1012-1013; recheck round 1 section 3, lines 97-98.
- **No. 210** (predictors record): lines 723-724 and 893-894; lines 716, 718-719, 722-723, 726-728 and 899-900; check
  C-5, lines 122-124; recheck lines 124-125 and 223-224.

### The critic's quotations

Each is exact, character for character, emphasis and backticks included:

- Nos. 1, 10, 12, 13, 17, 21 (line 291), 83 and 173 in the item 21 record at `fee608e3`.
- Nos. 103 and 124 in the predictors record.
- Nos. 26, 27, 35 and 174, which verify round 1 added, and Nos. 101, 102, 104 and 105.

The sweep over all 210 question blocks leaves only labels and table cells shorter than six words uncovered:

- Every "Section 12 (line N)" quotation equals its table cell at `fee608e3`. No. 30 quotes the start of its cell,
  stopping before "; C6b".
- Nos. 9, 11, 125, 142, 169 and 199 were checked by hand.
- Bold and backtick marks pair on every line of the sheet.

### Collator text

- Nos. 69, 70, 77 and 78 give each quotation a label that stands outside the quotation marks. Each quoted part is exact:
  Nax lines 463-464, 734-736, 736-737 and 236-238; Golgi lines 610, 620-622, 573-574, 33-35 and 742-743.
- No question block holds collator text inside quotation marks.
- In No. 201, the record's words are in block quotes and the sheet's question is plain text, marked "in this sheet's
  words and not the record's".
- In the other fields, the bracketed text inside quotation marks is the records' own, for example "enter[s]" (MAR11311
  line 447) and "[fix, 8 December]".

### Section 2's title and opening

- Row 9.151 is line 261 of `docs/open_decisions.md`. It is byte-identical at `fee608e3`, `a7c4d4f8` and `df43906c`.
  The three quotations from it are exact: the MAR11311 sentence, the "my rulings" sentence and the status column.
- The status column does list "the calcium-store reactions" under "open:" and not under "owed before the rebuild:".
- Item 21 line 339 names the three merged steps MAR20212, MAR20214 and MAR20215. Section 5 holds M1 to M4.
- No. 14: line 183 holds "a finding the session needs before the rebuild (F1)". Lines 83, 171 and 738 put MAR00052 in
  group 2. Section 3.1's heading reads it "with them". The section 2 opening, the 2.3 opening and the 2.4 opening now
  say this. The 2.4 sentence no longer presents the sheet's words as the record's.
- The 23 entries the records tie to the rebuild are Nos. 1, 2, 3, 9, 13, 14, 15-23 and 28-35. The other 42 are Nos.
  4-8, 10-12, 24-27, 36, 37-57 and 58-65. Both counts are right.
- `docs/status.md` at `a7c4d4f8` is stamped `fee608e3` and lists 9.151 in "Waiting on the owner (58)". At `df43906c` it
  is stamped `523e7cd9`, and only line 3 differs. "v5" occurs in neither the MAR11311 record nor the item 21 record, and
  four times in the cyclase record.
- The openings of sections 2.2, 2.5, 3.1, 3.2 and 3.4 quote exactly:
  - MAR11311 lines 534-537;
  - row 9.97 at line 217;
  - row 9.135 at line 256;
  - the controls reading, lines 7-8;
  - item 21 line 415.

### No. 201

- Question 3 (compartment lines 768-770) is exact.
- The record's statement at line 774 is quoted on its own, and the open part follows it as a question: "does the mean
  resting pH at which the learned optimum starts pool the near-neutral compartments?"
- The row 9.135 quotations at line 256 are exact.
- The recheck lists questions 2 (in part) and 4 to 8 for the owner (lines 150, 270 and 390), as the entry says.

### Counts

The sheet has 210 entries, Nos. 1-210, each once.

- Sections 2, 3, 4 and 5 hold 65, 104, 37 and 4.
- Subsections 2.1 to 2.5 hold 2, 7, 27, 21 and 8.
- The per-record counts in the opening equal the entries and sum to 210.
- Nos. 204-207 close section 4.1 and Nos. 208-210 close section 4.3.
- No. 201 is in section 3.4.
- Section 5 names Nos. 99, 184 and 201 as answered in part.

### Numbering and wording

- The headings of Nos. 1-203 are identical to the first render (`fix_round1_work/owner_questions_1208.before.md`).
  No. 201 is the only entry that moved.
- Round 3 changed no entry; it changed four lines of prose (diff against `fix_round3_work/owner_questions_1208.before.md`).
- Since the first render, 26 question blocks have changed (`fix_verify_round3_work/qdiff_r0_now.txt`). Each change
  restored marks, moved a label outside the quotation marks, split a quotation or corrected a line number; No. 201
  also gained the line 774 quotation. None reworded a record.
- Section 6 has 76 copies. 65 are full and 11 are cut at the end of a sentence with " [...]". Every label matches its
  entry's heading.

### Wording

- In the sheet's own prose, every comma before "and" or "or" joins clauses or two items. None comes before the last
  item of a list.
- There is no inflated adjective.
- The avoided word does not occur in the sheet.

## Minor points

1. **The two halves of sheet question 29 are placed apart, and section 3.2 does not say why.**
   - Row 9.151's one open item, "the calcium-store reactions" ("the five calcium-store reactions MAR20212 to MAR20216"
     in its body), covers both halves.
   - Section 2 holds M1 to M4 (Nos. 24-27, MAR20212, MAR20214 and MAR20215) "on this sheet's reading that they are
     among what the pass proposes".
   - Section 3, titled "not the rebuild", holds the Golgi pair (Nos. 72-78, MAR20213 and MAR20216). Its opening says
     that no decision row read for the sheet says the rebuild waits on them.
   - The item 21 record lists the Golgi pair among "the changed and added reactions under the two lists" (line 340,
     "**P6**; not read here"). So a reader who applies section 2's reading to it would place it in section 2.
   - The records hold the difference: the Golgi record "proposes nothing for the graph and rules nothing" (line 23),
     while the item 21 record drafts PROPOSED rows for the three merged steps (section 5.5). No. 24's note gives the
     reading, but section 3.2 does not.
   - A clause in the 3.2 opening would close this: "The Golgi record proposes nothing for the graph and rules nothing
     (its line 23), so the row's "the owner's rulings on what it proposes" places nothing of it with the rebuild; the
     three merged steps, for which the item 21 record drafts proposed rows, are at Nos. 24 to 27."
2. **"Which places Nos. 10 to 12, 24 to 27 and 36" comes before its qualification.** Two sentences later, the section
   2 opening says that Nos. 24-27 are placed on this sheet's reading, because the row lists them under "open". Writing
   "which places Nos. 10 to 12 and 36" would leave Nos. 24-27 to the sentence that gives their basis.
3. **`docs/status.md` and the v5 rebuild.** The sentence that status.md "names no gate of the v5 rebuild" is literally
   right. However, status.md line 78 lists `docs/drafts/v5_blockers_for_the_owner_2026-12-06.md` among the drafts
   awaiting the owner. A clause could say so.
4. **"Row 9.151 say[s] "the v5 rebuild"".** The row says "the v5 rebuild" once and "the rebuild" eight times. Twice
   it says "the rebuild" in the sentences the opening quotes. The sentence is true, but "row 9.151 says both" would be
   exact.
5. **No. 207, since-field.** "The filed record does not carry the route, the refusal or the address". The record holds
   the DOI 10.1152/jn.00417.2010 at line 320 and in its bibliography draft at line 635, though not as an address for
   the owner to open. "or an address for the owner to open" would be exact.
