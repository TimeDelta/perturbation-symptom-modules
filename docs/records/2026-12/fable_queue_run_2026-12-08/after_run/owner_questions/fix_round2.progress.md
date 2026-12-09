# fix_round2.progress.md: second fix round on owner_questions_1208.md (8 December 2026)

Task: resolve critic.md and fix_verify_round1.md findings in owner_questions_1208.md. Collation only; no outside source.
Records: worktree land-partD-1208 at df43906c, docs/records/2026-12/. Backups: fix_round2_work/owner_questions_1208.before.md
and fix_round2_work/compile_work.before/.

## Step 1 (start)
- Read critic.md, fix_verify_round1.md, fix_round1.progress.md, compile.progress.md. Round 1 already added Nos. 204-210,
  notice 4.5, the section 2 retitle, No. 201 move and the line-number line. Verify round 1 leaves: (1) ten question blocks
  (Nos. 26, 27, 35, 73, 74, 75, 101, 102, 104, 105) and section 6 copies of Nos. 26 and 101 drop emphasis while the opening
  says "emphasis marks included"; (2) No. 201's open part labelled as a question but is a statement; (3) section 2 sentence
  "The records say "the rebuild"" wrong for the cyclase record; minor: No. 208 attribution lines, No. 78 section 6 cut
  mid-word, elision "..." sentence, line details (No. 210, No. 69, No. 21, status.md stamp).
- Next: check render_sheet.py reproduces the sheet; then edit entry files and script.
- Checked: render_sheet.py reproduces the sheet byte for byte before any round 2 edit.

## Step 2 (records and repository state read; worktree at df43906c)
- Records changed since fee608e3: only the item 21 record, +9 lines after line 795 ("**Added 8 December 2026, on filing.**",
  bibliography note, commit 523e7cd9). Sheet's line-number paragraph is right.
- docs/status.md: at a7c4d4f8 stamped "at commit fee608e3"; at df43906c stamped "at commit 523e7cd9"; "Waiting on the owner (58)"
  lists 9.151 in both; neither names v5 or a rebuild outside draft file names (grep below).
- Emphasis: item 21 (fee608e3) l.444 "**Question M3 for the owner.**", l.489 "**Question M4 for the owner (options, not
  chosen).**", l.1042-1043 "*Options (C12, one answer for the five unless the owner splits them):*"; Golgi l.595, 598, 606
  "**Q1. ...?**", "**Q2. ...?**", "**Q3. ...?**"; predictors l.637, 648, 659-660, 663 bold sentences. All confirmed.
- No. 201: compartment record l.774 holds "Whether that mean pools the near-neutral compartments is not in the row." (alone);
  dated note runs 771-774. A statement, not a question.
- No. 208: recheck l.146-148 wording differs ("is unverified (routes tried, by three passes now: ..."); l.268-269 and 388-389
  read "The licence of `lu2008dual` is unverified; for the owner to open: ...". No. 210: "and the preprint is not the typeset
  article in any case" runs over predictors l.722-723. No. 69: question at Nax l.463-464 (Where says 463-465). No. 21: item 21
  l.291 holds the quoted sentence (sheet says 290-291).
- Ellipses (fix_round2_work/tools/ellipsis.py, out ellipsis_before.txt): 62 "..." are the sheet's cuts, 5 the records' own;
  records also use "[...]" themselves (G3 check-recheck l.285, 294). Question blocks with a sheet cut: Nos. 77, 174, 209 only.
  Plan: split those three into separately labelled quotations, so no question block holds a sheet cut; one opening sentence
  says so and says that in other fields "..." / "[...]" may be either, the cited lines settling which.
- Section 6: short_quote cuts mid-word when no sentence end lies past 120 chars (No. 78 "(t [...]"); also wraps labelled
  verbatims in outer quotes, putting "Section N (lines ...):" labels inside quotation marks. Plan: cut only at a sentence end
  with balanced marks; no outer quotes on a labelled verbatim.
- Next: write compile_work/fixes_round2.py, edit e_g1.txt, e_g3.txt, e_g7.txt, e_fix1.txt, render_sheet.py.
- Step 3: wrote compile_work/fixes_round2.py (M3, M4, C12 marks; Wang cut split; R17 line 291), wired into load_entries.py; edited e_g1 (Q1-Q3 bold, Q4 cut split, No. 78 label bold), e_g7 (Nos. 101, 102, 104, 105 bold), e_g3 (No. 69 Where 463-464), e_fix1 (No. 209 cut split, No. 208 since-field lines, No. 210 lines 722-723); render_sheet.py (section 2 status.md and v5 sentences, No. 201 open part label and sheet-worded question, note, section 6 cut and labels, opening). Rendered: 210 entries, sections 65/104/37/4.
- Fixes after reading the diff: No. 208 stray ")" and a list comma removed (e_fix1.txt); No. 201 open-part label made
  "(section 7, line 774, the end of the dated note to question 3 at lines 771-774)". Re-rendered.

## Step 4 (checks; done)
- Headings: all 210 "####" headings and all section/group headings identical to the before copy (numbers unchanged).
  Counts: 210 entries; sections 2: 65, 3: 104, 4: 37 (+ notice 4.5), 5: 4; critic_work/parse_sheet.py parses 210.
- fix_verify_round1_work/tools/emph_check3.py on the new sheet: only Nos. 70 and 201, the two false hits the verify pass
  named (another file's copy; a run carried into the next line's "*"). fix_round2_work/emph3_after.txt.
- fix_round2_work/tools/qcheck.py (each labelled piece of each question block, emphasis kept, in its record family):
  232 pieces, 3 not found whole, each a join of the sheet's (No. 11 outer quotation marks; No. 12 two table cells joined
  by '"; "'; No. 199 two cells joined by "with"); each part checked by eye against item 21 l.1554-1555, 881, 880.
- fix_round2_work/tools/brackets.py: the only bracketed text in question blocks is the records' own (Nos. 134, 143, 144,
  150, 159, 195). No question block holds a "..." of the sheet; the one "[...]" (No. 134) is G3 check-recheck l.294's own.
- Bold and backtick marks balance on every line. No line holds the avoided word. compile_work/verify_verbatim.py: only
  labels reported, as before.
- Diff: fix_round2_work/diff.txt.
