# fix_round1.progress.md: resolving critic.md findings in owner_questions_1208.md (8 December 2026)

Task: edit owner_questions_1208.md to resolve the findings in critic.md (sections 1 to 4) plus a line-number note.
Collation only; no outside source. Records read in the worktree at df43906c (docs/records/2026-12/).
Backups: fix_round1_work/owner_questions_1208.before.md and fix_round1_work/compile_work.before/.

## Step 1 (start)
- Read critic.md, compile.progress.md, compile_work/render_sheet.py and load_entries.py. The sheet is produced by
  render_sheet.py from the e_g*.txt entry files and the g2/g9 structured JSON. Numbers are assigned by position in
  SECTIONS, so new entries and the move of No. 201 need a frozen number map to keep every existing number.
- Next: check that the script reproduces the sheet as it stands, then edit the script and entry files.
- Checked: render_sheet.py reproduces owner_questions_1208.md byte for byte (diff empty) before any edit.

## Step 2 (records read for the new entries; worktree at df43906c, these records unchanged since fee608e3)
- Nax record: Salgado-Mozo licence l.248-259 (address l.258-259); Hiyama 2002 l.700-705; Grob 2004 l.706-712; recheck 3.6
  l.106-116 (Tremblay 2011; "bears on 7.3", which is No. 69). Not read section lines: 7.3 at l.456-474, short answer 5 at
  l.734-737 (for restructuring Nos. 69 and 70).
- pH compartment record: section 9 item 10, lu2008dual at l.952-955; recheck l.146-148, 268-269, 388-389.
- pH isozymes record: section 6 item 12, kornhuber2015secretory at l.909-913; recheck l.92-98.
- pH predictors record: section 7, l.716-724; section 9 "Still open", item 4 at l.893-894 (the critic's l.891-892 is
  item 3; checked at fee608e3 too); check l.122-124 (C-5); recheck l.124-125 and l.223-224.
- pH curation record: section 13 M1 at l.670-674; check l.95-99 and l.180; recheck l.90. M2 is already No. 2989-line
  entry (cur.q10).
- Golgi record: Q4 l.610-622 (bold "**Q4. ...**" dropped in No. 77); head l.29-38 and "Still open" l.742-743 (No. 78).
- pH compartment section 7 l.736-808: question 3 l.768-774, the open part at l.774.
- docs/status.md at a7c4d4f8: 9.151 in "Waiting on the owner (58)"; 9.97 and 9.135 in "Owed by a session first"; "v5"
  appears only in draft file names; no gate named.
- Bracketed text in quotation blocks: Nos. 69, 70, 77, 78 are the collator's; Nos. 134, 143, 144, 150, 159, 195 are the
  records' own markers (checked by grep in the records).
- Next: write compile_work/fixes_round1.py (quotation fixes, asserted), e_fix1.txt (7 new entries), edit render_sheet.py.

## Step 3 (plan fixed; edits begin)
- Emphasis check (fix_round1_work/tools/check_quotes.py, emphasis kept): beyond the critic's ten, No. 174 (i21.wang) drops
  "**...**" and No. 77 (golgi.Q4) drops "**Q4. ...**". All other non-exact pieces are the sheet's "Section N (lines ...):"
  labels outside quotation marks.
- Numbers: compile_work/numbers_round0.json freezes the 203 numbers as first rendered; new entries take 204 to 210 in
  the order Salgado-Mozo, Hiyama, Grob, Tremblay, lu2008dual, kornhuber2015secretory, gado2025machine.
- No. 201 (cmp.q3) goes to section 3.4 after No. 100, "Answered in part", with the open part (l.774) quoted.
- Entry files: e_g1.txt (golgi.Q4, golgi.reading), e_g3.txt (nax.b, nax.pdf), e_g7.txt (pred.q3, pred.q6) edited in
  place; the g2 JSON entries (i21.*) are corrected by compile_work/fixes_round1.py at load time (asserted), so the
  collator's JSON stays as given. New entries in compile_work/e_fix1.txt.
- Done: e_g1/e_g3/e_g7 quotation edits (Nos. 69, 70, 77, 78 restructured into the sheet's labelled form "Section N
  (lines ...): "..."", no bracketed collator text left; Nos. 103 and 124 bold restored); compile_work/fixes_round1.py
  (Nos. 1, 10, 12, 13, 17, 21, 83, 173, 174); compile_work/e_fix1.txt (7 entries); load_entries.py loads both (210).
- check_quotes.py after these edits: every non-exact piece left is a "Section N (lines ...):" label; every quoted piece in
  the 7 new entries (question, context, since) is found exactly, emphasis included.
- Next: render_sheet.py (numbering, section 2 title and opening, No. 201 move and open part, No. 200 note, notice 4.5,
  line-number line, counts).
- render_sheet.py edited (tools/edit_render.py, tools/edit_render2.py): frozen numbers from numbers_round0.json,
  NEW_IDS 204-210; section 2 title and opening; S2_BY_RECORDS asserted 23 (Nos. 1, 2, 3, 9, 13-23, 28-35); No. 201 in
  3.4 after No. 100 with OPEN_PART; No. 200 note; notice 4.5; opening counts, the added-numbers line and the line-number
  line. Rendered: 210 entries; sections 2: 65, 3: 104, 4: 37, 5: 4.
- Next: diff against the before copy, check every old number is unchanged, read the changed parts, wording rules.

## Step 4 (rendered and checked; done)
- Re-rendered owner_questions_1208.md: 210 entries (3,680 lines); sections 2: 65, 3: 104, 4: 37 (+ notice 4.5), 5: 4.
- Every number 1-203 has the same heading as before (script check against fix_round1_work/owner_questions_1208.before.md);
  new Nos. 204-210; out-of-order positions only where intended (201 after 100; 204-207 after 177; 208-210 after 190).
- check_quotes.py: no emphasis difference left; the only non-exact pieces are "Section N (lines ...):" labels. No
  bracketed collator text left in a question block. Bold and backtick marks balance on every line.
- critic_work/parse_sheet.py parses 210 entries. No line holds the banned word. New prose has no comma before the last
  "and"/"or" of a list (clause commas in the opening and section 2 removed too).
- Prose changes: opening (counts, emphasis sentence, labels sentence), added-numbers line, line-number line (fee608e3;
  item 21 record +9 after 795 at df43906c, via 523e7cd9), section 2 title and opening, 3.4 opening ("with No. 201"),
  4 opening (notice), 4.5 notice (pH curation M1), 5 opening ("Nos. 99, 184 and 201"), notes on Nos. 200, 201, 204,
  207, 210.
