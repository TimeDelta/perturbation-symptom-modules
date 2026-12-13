# Verification of fix round 1 on owner_questions_1208.md (8 December 2026)

Verdict: **fix**. Three findings remain material. They are listed first: emphasis, No. 201 and a sentence in section 2.
Four minor points follow.

Collation only; no outside source read. Records read in the worktree `land-partD-1208` at `df43906c` (= `origin/main`).
The item 21 record was also read as filed at `fee608e3` (`fix_verify_round1_work/item21_at_fee608e3.md`). Row 9.151
was read at `a7c4d4f8` and at `df43906c`; it is line 261 in both. `docs/status.md` was read at both commits. The fix
log was not relied on: every quotation below was found again in the record. Scripts:
`fix_verify_round1_work/tools/findq.py` finds a quotation with whitespace normalised and gives its lines.
`tools/parse.py` parses the sheet. `tools/emph_check2.py` and `tools/emph_check3.py` compare emphasis marks by
maximal common runs. The before/after diff is `fix_verify_round1_work/diff.txt` and the log is
`fix_verify_round1.progress.md`. Run on Opus 5.5.

## Material findings

### 1. The opening now says "emphasis marks included"; ten question blocks still drop the record's marks

The fix changed the opening from "(some quotations drop the record's bold marks)", which was true, to "Each question
is quoted as its record words it, emphasis marks included". The fix restored the marks only where the critic or the
fix pass had listed them. These question blocks still drop them (each checked at the line the entry cites):

| No. | Sheet | Record |
|---|---|---|
| 26 | line 444: "Question M3 for the owner." | "**Question M3 for the owner.**" (item 21, l.444) |
| 27 | line 489: "Question M4 for the owner (options, not chosen)." | "**Question M4 for the owner (options, not chosen).**" (l.489) |
| 35 | "Options (C12, one answer for the five unless the owner splits them)" | "*Options (C12, one answer for the five unless the owner splits them):*" (l.1042-1043) |
| 73 | Q1. Does an undifferentiated human neuroblastoma line ... of option (iii)? | "**Q1. ... of option (iii)?**" (Golgi, l.595) |
| 74 | Q2. If the pair is kept in any form, ... supports? | "**Q2. ... supports?**" (l.598) |
| 75 | Q3. If a Golgi pool is chosen (option i), ... stand for? | "**Q3. ... stand for?**" (l.606) |
| 101 | Whether a predictor has any role for an enzyme with no measured optimum. | "**...**" (predictors, l.637) |
| 102 | If one is used, which. | "**If one is used, which.**" (l.648) |
| 104 | Whether a neutral prediction is to be trusted less ... acidic compartment. | "**...**" (l.659-660) |
| 105 | Whether the thin human evidence is enough, or a check is wanted first. | "**...**" (l.663) |

The section 6 copies of Nos. 26 and 101 drop the marks too. No other question block differs from its record in
emphasis. The sweep flagged Nos. 70, 78 and 201 as well, but each of those was a false hit: another file's copy, the
label outside the quotation, and a run carried over into the next line's `*`. Fix: restore the marks in the ten
blocks and the two section 6 copies, or put the admission back in the opening. The marks of Nos. 1, 10, 12, 13, 17,
21, 77, 83, 103, 124, 173 and 174 are now right.

### 2. No. 201's open part is not put as a question

No. 201 now sits in section 3.4, marked "Answered in part". Both quotations are exact: lines 768-770, and the open
part at line 774. But the sheet introduces the open part as "Open part, put again as a question in the record's
words", and the words that follow are a statement: "Whether that mean pools the near-neutral compartments is not in
the row." No record asks the owner whether the starting mean pools the near-neutral compartments. No. 100 asks only
whether the reading "bears on the starting value and not on a centre" is right. So the label claims something the
quoted words do not do, and the open part is still not asked. Fix: change the label to say that the record states
the gap and does not ask it. Then add the question in a note marked as this sheet's wording, for example: "Open part,
in this sheet's words: whether the mean resting pH that the learned optimum starts at pools the near-neutral
compartments." A smaller point: the open-part label cites "lines 771-774", but the sentence is at line 774 alone.

### 3. Section 2's opening says the records call it "the rebuild"; the cyclase record says "the v5 rebuild"

The sentence is "The records say "the rebuild"; row 9.151 calls it "the v5 rebuild"." The MAR11311 and item 21
records never say "v5". The cyclase record does: its section 3 heading (line 465) reads "does the v5 rebuild wait
for it?", line 469 reads "Whether the v5 rebuild waits for the owner's rulings ...", and question 8 (line 616) reads
"does v5 wait for these rulings". No. 2 quotes all of this, and section 2.5 uses the same phrase. The sentence
predates the fix, but it is in the passage that must say what the records say and no more. Fix: "The MAR11311 and
item 21 records say "the rebuild"; the cyclase record and row 9.151 say "the v5 rebuild"."

The rest of section 2's title and opening holds:

- Both sentences quoted from row 9.151 are exact at line 261.
- The MAR11311 record's "What blocks the rebuild / Q-A, and Q-B if Q-A is (ii) or (iv)" is at lines 534-536.
- "a finding the session needs before the rebuild" is at item 21 line 183.
- The count of 23 is Nos. 1, 2, 3, 9, 13-23 and 28-35. The count of 42 is Nos. 4-8, 10-12, 24-27 and 36, placed by
  the row, plus Nos. 37-57 and 58-65, held on a condition.
- `docs/status.md` lists 9.151 among the 58 rows "Waiting on the owner". It names "v5" or "rebuild" only in draft
  file names. The word "other" is gone.

## Minor points

- **No. 208, "Since it was asked".** One wording is quoted for "lines 146-148, 268-269 and 388-389". It occurs at
  268-269 and 388-389 only. Lines 146-148 read "is unverified (routes tried, by three passes now: ...). For the owner
  to open: ...", which the entry already quotes in its Context. Cite 268-269 and 388-389 for the quotation.
- **Section 6, No. 78.** Its line is now cut in the middle of a word: "(t [...]". Before the fix it was whole. The
  section says long quotations are "cut at a sentence". No. 17's line was cut in mid-sentence before the fix ("Hum
  [...]") and still is ("or keep the [...]").
- **Elision marks.** In question blocks the sheet marks its own cuts with "..." (Nos. 77 and 174, and Nos. 204-210 in
  their quoted fields). The records also use "..." in their own text, for example Nax line 707, "PMC6729411 ...
  Some publishers". The opening does not say that "..." in a quotation marks words the sheet left out. One sentence
  would settle it. Section 6 does say this for its "[...]".
- **Line details.** These were not introduced by the fix:
  - No. 210 cites "(line 722)" for words that run over lines 722-723.
  - No. 69's "Where" gives question lines 463-465, and its block gives 463-464.
  - No. 21's quotation is on line 291 of the cited 290-291.
  - The sheet gives `docs/status.md` as "(generated at `fee608e3`)". That is true of the copy at `a7c4d4f8`. On
    `main` the stamp now reads `523e7cd9`, and the lists are unchanged.

## What was checked and holds

- **The seven added requests (Nos. 204-210).** Every quotation in their question, context and since fields is in the
  named file at the cited lines. The exceptions are the No. 208 attribution and the No. 210 line point above.
  - No. 204: Nax lines 250-252, 258-259, 249-250, 257-258 and 697.
  - No. 205: Nax lines 703-705, 700-703, 716 and 698-699.
  - No. 206: Nax lines 711-712, 694-695 and 706-711, and recheck lines 115-116.
  - No. 207: recheck 3.6 lines 112-114 and 108-112, and Nax lines 713-714 and 730. The filed record's corrections
    table (lines 739-768) carries no Tremblay route, so the entry's "Since" field is right.
  - No. 208: compartment record lines 952-955, 895-898 and 959-960, the heading of 5.4 at line 605, and recheck
    lines 146-148.
  - No. 209: isozymes record lines 909-913 and 857-859 (item 9 starts at line 848), 1012-1013 and 892, and recheck
    lines 97-98.
  - No. 210: predictors record lines 723-724, 893-894 (item 4; line 891 is item 3), 716, 718-719, 725-728 and
    899-900, check lines 122-124, and recheck lines 124-125 and 223-224.
- **The critic's table.** Every listed quotation now matches its record character for character at the cited lines.
  For the item 21 record these are Nos. 1, 10, 12, 13, 17, 21, 83 and 173, read at `fee608e3`. For the predictors
  record they are Nos. 103 and 124. The fix pass's extra No. 174 also matches.
- **Collator text.** No question block now holds bracketed collator text. Nos. 69, 70, 77 and 78 now give each
  quotation a label outside the quotation marks, and every piece is exact:
  - No. 69: Nax lines 463-464 and 734-736.
  - No. 70: Nax lines 736-737 and 236-238.
  - No. 77: Golgi lines 610 and 620-622, and 573-574.
  - No. 78: Golgi lines 33-35 and 742-743.
- **The 4.5 notice.** The quotations are exact: the curation record at lines 670-674 and its check at lines 95-98.
  Check line 180 and recheck line 90 say what the notice says, and No. 181 is M2's question.
- **Numbering and wording.**
  - Nos. 1-203 keep their headings and numbers. No. 201 is the only entry that moved.
  - Question blocks changed only in Nos. 1, 10, 12, 13, 17, 21, 69, 70, 77, 78, 83, 103, 124, 173, 174 and 201. In
    each the record's words are kept: marks were restored, or quotations were relabelled or made longer. None was
    reworded. No. 200 changed only in its note.
- **Counts.**
  - The sheet holds 210 entries. Sections 2, 3, 4 and 5 hold 65, 104, 37 and 4.
  - The opening's per-record counts match the entries' "Record:" lines.
  - Nos. 204-207 close section 4.1 and Nos. 208-210 close section 4.3.
  - The line-number paragraph is right: `523e7cd9` added 9 lines after line 795 of the item 21 record, and line 891
    is now line 900.
- **Coverage.** Every "owner to open" or "address for the owner" in the 19 records, their checks and their rechecks
  was searched. Every address is in the sheet or is carried by reference, as the Golgi table is in No. 172.
- **Wording.** The new prose has no comma before a list's last "and" or "or". It has no inflated adjective, and it
  does not use the word the project avoids.
