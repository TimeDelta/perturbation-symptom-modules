# Verification of fix round 2 on owner_questions_1208.md (8 December 2026)

Verdict: **fix**. One material finding is left. It is in the opening of section 2 and the opening of section 2.3, and
two clauses would correct it. Every other point the critic and verify round 1 raised now holds. Three minor points
follow the finding.

This was collation only; no outside source was read. The records were read in the worktree `land-partD-1208` at
`df43906c`. The item 21 record was also read as filed at `fee608e3` (`fix_verify_round2_work/at_fee608e3/item21.md`),
and the sheet's line numbers for it were checked there. The fix log was not relied on. Every quotation below was found
again in its record with these tools in `fix_verify_round2_work/tools/`:

- `find.py` finds a quotation, with whitespace normalised, at the cited lines.
- `sweep.py` covers each question block with runs of its record family and checks the emphasis marks next to each run.
- `parse.py` and `show.py` parse the sheet.

The progress log is `fix_verify_round2.progress.md`. Run on Opus 5.5.

## Material finding

### No. 14 is described as a group 1 removal; the record puts MAR00052 in group 2

The section 2 opening says: "Nos. 13 to 23 and 28 to 35 are the group 1 removals and the changed reactions of the item
21 record, which both options of No. 1 include; the record calls No. 14 "a finding the session needs before the
rebuild"." The section 2.3 opening repeats the grouping: "the group 1 removals (Nos. 13 to 23)".

No. 14 is R8, MAR00052 with its twin MAR07634. The item 21 record (at `fee608e3`) files MAR00052 in group 2:

- line 83: "MAR00052, MAR04696 and MAR08544 are among the 155 and are read in group 2"
- line 171: "| MAR00052 (group 2) |"
- line 738: "| removed, group 2 (ordering proxy) | 12 | **12** (section 3.1 for MAR00052; section 15) |"

Group 1 is "the 18 removals that touch a transmitter or ion node" (section 3 heading, line 121). These are R1 to R7 and
R9 to R19, which are Nos. 13 and 15 to 23. MAR00052 is only "read with them" (heading of 3.1, line 127). MAR07634's
gene change is not one of the 22 changed reactions under the two lists (section 4, lines 319-343). It is counted only
under L1 (b) (line 834; No. 10).

So neither option of No. 1, as worded, includes No. 14. No. 14 belongs among the 23 only because of its own words in the
record ("a finding the session needs before the rebuild", line 183). The count of 23 is right; the description is
wrong. It fails the test that section 2's opening say what the records say and no more. A reader might also take the
title of section 2.4, "the group 2 and group 3 removals", to cover every group 2 removal, but MAR00052 is in section 2.3.

Fix:

- **Section 2 opening.** "Nos. 13, 15 to 23 and 28 to 35 are the group 1 removals and the changed reactions of the item
  21 record, which both options of No. 1 include. No. 14 is MAR00052, a group 2 removal, which the record calls "a
  finding the session needs before the rebuild"."
- **Section 2.3 opening.** "the group 1 removals, and MAR00052 of group 2 at No. 14 (Nos. 13 to 23)".
- **Section 2.4.** Optionally, a clause saying that MAR00052 (No. 14) is the one group 2 removal placed in 2.3.

## Minor points

- **Section 2.4 opening quotes the sheet as if it were the record.** It reads: "The record's entries for these say
  "this removal is in group 2 (or group 3), not group 1"". The record holds no "not group 1" (0 hits at `fee608e3`).
  The quoted words are the sheet's own "What waits on it" text, merged with "(or group 3)". This sentence predates the
  fixes, but it is collator text in quotation marks attributed to "the record's". Fix: "This sheet's entries for these
  note that each removal is in group 2 or group 3, not group 1."
- **The calcium-store reactions.** The section 2 opening says that row 9.151's "my rulings" sentence "places Nos. 10 to
  12, 24 to 27 and 36". Row 9.151's status line (line 261) separates two things:
  - "owed before the rebuild: a Fable pass on MAR11311's sources and the other transmitter and calcium changes, then
    the owner's rulings on what it proposes"
  - "open: the calcium-store reactions, the GitHub pages, how removed reactions are counted and the nine proposed rows"

  No. 24's note gives the reading ("placed here because they are what the pass proposes for those reactions"), so a
  reader of the entry is told. The opening could add a clause saying that the row lists the calcium-store reactions as
  open, so that Nos. 24 to 27 are placed by this sheet's reading of "what it proposes".
- **Section 2.3: "the pass row 9.151 names".** The row orders "A Fable pass" and does not name this record. The
  record's own title ("Decision 9.151, step (3): ...") ties it to the row. "the pass row 9.151 orders" would be exact.

## What was checked and holds

- **Section 2's title and the rest of its opening.**
  - Both sentences quoted from row 9.151 are exact at line 261 of `docs/open_decisions.md` at `df43906c`.
  - The MAR11311 record holds "What blocks the rebuild" / "Q-A, and Q-B if Q-A is (ii) or (iv)." at lines 534-536.
  - The item 21 record holds "a finding the session needs before the rebuild (F1)" at line 183.
  - "v5" occurs in neither the MAR11311 record nor the item 21 record. The cyclase record has it at lines 53, 465, 469
    and 616, so the sentence "The MAR11311 and item 21 records say "the rebuild"; the cyclase record and row 9.151 say
    "the v5 rebuild"" is right.
  - `docs/status.md` at `a7c4d4f8` is stamped `fee608e3`, and at `df43906c` it is stamped `523e7cd9`. Line 3 is the
    only line that differs. 9.151 is in "Waiting on the owner (58)" at line 21 in both. "v5" and "rebuild" occur only in
    draft file names (line 78). The sentence on status.md is exact.
  - No. 2's context (cyclase record lines 467-472) is exact.
- **No. 201.**
  - The open part is now asked as a question in this sheet's words. The question stands outside the quotation block
    and is marked "in this sheet's words and not the record's", and the opening names it as the one such question.
  - The record's statement is quoted separately, at line 774, and is exact. Question 3 at lines 768-770 is exact.
  - The quotations of row 9.135 (line 256) in Nos. 99 and 201 are exact.
- **The seven added requests (Nos. 204-210).** Every quotation in their question, context and since fields is exact at
  the cited lines, and every section named is right:
  - Nax record: lines 231, 249-259, 694-716 and 730; recheck 3.6, lines 106-116.
  - Compartment record: line 605 and lines 895-898 and 948-960 (item 10 starts at line 918); recheck lines 146-148,
    268-269 and 388-389.
  - Isozymes record: lines 857-859 and 892-913 (section 6) and 1012-1013 (section 7.3 starts at line 1004); recheck
    round 1, section 3, lines 97-98.
  - Predictors record: lines 716-728 (section 7) and 893-894 and 899-900 ("Still open after the recheck's
    corrections" at line 883); check C-5, lines 122-124; recheck lines 124-125 and 223-224.
  - No. 208's since-field now quotes only lines 268-269 and 388-389, and No. 210 cites lines 722-723.
- **Every quotation the critic listed, and verify round 1's ten.** Each is exact, emphasis included, at the cited
  lines:
  - Item 21 record at `fee608e3`: Nos. 1, 10, 12, 13, 17, 21 (line 291), 26, 27, 35 (lines 1042-1043), 83, 173 and 174.
  - Golgi record: Nos. 73-75 (lines 595, 598 and 606) and No. 77 (lines 610, 620-622 and 573-574).
  - Predictors record: Nos. 101-105 and 124.
- **The sweep over all 210 question blocks.** Only labels, quotation marks and short ids (MAR09941, TMCO1, MAR07629,
  and "with" in No. 199) are left uncovered. Three entries were flagged on emphasis, and each was a false hit:
  - Nos. 10 and 12: a label's words matched record text.
  - No. 201: a run carried into the record's next line, "*Overtaken".
  The opening's "emphasis marks included" holds.
- **Collator text.** No question block holds collator text inside quotation marks. Nos. 69, 70, 77 and 78 give each
  quotation a label outside the marks, and each piece is exact:
  - No. 69: Nax lines 463-464 and 734-736.
  - No. 70: Nax lines 736-737 and 236-238.
  - No. 78: Golgi lines 33-35 and 742-743.
  The only "[...]" in a question block is the G3 check-recheck record's own (No. 134), and no block holds a "...". The
  opening's paragraph on ellipses holds.
- **Notice 4.5.** The curation record lines 670-674 (section 13 starts at line 633), check lines 95-98 and 180, and
  recheck line 90 are exact.
- **Section 6.** Every copy is the question block in full or is cut at the end of a sentence and marked " [...]". The
  cut copies are Nos. 12, 17, 65, 70, 78, 80, 82, 90, 132, 144 and 166. No. 78 no longer cuts mid-word. The copies of
  Nos. 26 and 101 carry the record's marks. Every label matches its entry's heading.
- **Numbering and wording.**
  - Nos. 1-203 have the same headings as in the first render (`fix_round1_work/owner_questions_1208.before.md`).
    No. 201 is the only entry that changed section (5 to 3).
  - Question blocks changed since the first render: Nos. 1, 10, 12, 13, 17, 21, 26, 27, 35, 69, 70, 73-75, 77, 78, 83,
    101-105, 124, 173, 174 and 201 (`fix_verify_round2_work/qdiff_r0_now.txt`). In each, marks were restored, labels
    were moved outside the quotation marks, a cut was split into separately quoted parts or a line was corrected. No
    record's words were reworded.
- **Counts.**
  - 210 entries, Nos. 1-210, each once.
  - Sections 2, 3, 4 and 5 hold 65, 104, 37 and 4.
  - The per-record counts in the opening match the entries (they sum to 210).
  - Nos. 204-207 close section 4.1 and Nos. 208-210 close section 4.3.
  - The line-number paragraph holds: the item 21 record gained 9 lines after line 795, so the sheet's lines 891-892 are
    lines 900-901 at `df43906c`.
- **Wording.** In the prose added in rounds 1 and 2:
  - there is no comma before the last "and" or "or" of a list (the hits are commas between clauses);
  - there is no inflated adjective;
  - the avoided word does not occur anywhere in the sheet.
