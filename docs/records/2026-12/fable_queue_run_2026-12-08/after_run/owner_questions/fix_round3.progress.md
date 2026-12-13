# fix_round3.progress.md: third fix round on owner_questions_1208.md (8 December 2026)

Task: resolve critic.md and fix_verify_round2.md findings in owner_questions_1208.md (five items in the brief). Collation
only; no outside source. Records: worktree land-partD-1208 at df43906c, docs/records/2026-12/. Run on Opus 5.5.
Backups: fix_round3_work/owner_questions_1208.before.md and fix_round3_work/compile_work.before/.

## Step 1 (start)
- Read critic.md, fix_verify_round2.md, fix_round1.progress.md, fix_round2.progress.md. Rounds 1 and 2 already added
  Nos. 204-210, notice 4.5, the section 2 retitle, the No. 201 move and the line-number line. Verify round 2 leaves one
  material finding (No. 14 described as a group 1 removal; the record files MAR00052 in group 2) and three minor points
  (section 2.4 quoting the sheet as the record; calcium-store reactions listed as open in row 9.151; "the pass row 9.151
  names" should be "orders").
- Next: check render_sheet.py reproduces the sheet; then check each of the brief's five items in the sheet as it stands.
- Checked: compile_work/render_sheet.py reproduces owner_questions_1208.md byte for byte before any round 3 edit.

## Step 2 (state of the brief's five items in the sheet as it stands; records read at fee608e3 / df43906c)
- Item 1: Nos. 204-210 present (end of 4.1 and 4.3); notice 4.5 (pH curation M1) present. Verify round 2 found every
  quotation exact. No change planned.
- Item 2: emphasis restored and Nos. 69, 70, 77, 78 carry labels outside the quotation marks (verify round 2). No
  change planned.
- Item 3: section 2 title "Placed with the v5 rebuild: 23 by their records, 42 by row 9.151 or on a condition"; status.md
  sentence reads "lists 9.151 among the 58 rows waiting on the owner and names no gate of the v5 rebuild". Left: the
  verify round 2 material finding. Item 21 record at fee608e3 (fix_round3_work/item21_fee608e3.md): l.83 "MAR00052,
  MAR04696 and MAR08544 are among the 155 and are read in group 2"; l.121 group 1 = "the 18 removals that touch a
  transmitter or ion node"; l.127 heading "(and MAR00052, read with them)"; l.171 "| MAR00052 (group 2) |"; l.183
  "a finding the session needs before the rebuild (F1)"; l.738 group 2 = 12 incl. MAR00052. So No. 14 (R8) is not a
  group 1 removal; S2 intro and 2.3 intro say it is.
- Row 9.151 (docs/open_decisions.md l.261, identical at fee608e3 and df43906c, md5 72b7770d): status column ends "owed
  before the rebuild: a Fable pass on MAR11311's sources and the other transmitter and calcium changes, then the owner's
  rulings on what it proposes; open: the calcium-store reactions, the GitHub pages, how removed reactions are counted
  and the nine proposed rows"; body: "A Fable pass reads each against its sources, two where possible, before the v5
  rebuild" (so "orders", not "names").
- Section 2.4 entries Nos. 37-57: each "What waits on it" says "this removal is in group 2 [37-39] / group 3 [40-57],
  not group 1" (sheet's collated words, not the record's). MAR00052 (No. 14) is the one group 2 removal in 2.3.
- Item 4: No. 201 in 3.4, answered in part, open part quoted (compartment l.774) and asked in sheet's words, marked;
  No. 200 note says it is answered only if No. 100 is confirmed. No change planned.
- Item 5: line-number paragraph present ("the sheet's line 891 is line 900 there"). No change planned.
- Next: edit S2_INTRO, the 2.3 and 2.4 intros in render_sheet.py; add asserts; re-render; diff.

## Step 3 (edits; compile_work/render_sheet.py only, no entry file changed)
- S2_INTRO: "Nos. 13, 15 to 23 and 28 to 35 are the group 1 removals and the changed reactions ..., which both options
  of No. 1 include. No. 14 is MAR00052 with its twin MAR07634. MAR00052 is a group 2 removal, which the record reads
  with group 1 (its section 3.1) and calls "a finding the session needs before the rebuild" (line 183)." Added after
  "which places Nos. 10 to 12, 24 to 27 and 36": the row's status column lists the calcium-store reactions under
  "open" and not under "owed before the rebuild" (quoted exactly from row 9.151 l.261); Nos. 24 to 27 are the record's
  questions on the three merged calcium-store steps (its section 5: MAR20212, MAR20214 and MAR20215, line 339) and are
  placed on this sheet's reading that they are among what the pass proposes. (Checked item 21 l.339 and section 5
  headings 5.1-5.4: M1 SERCA, M2 SPCA, M3 ER release, M4 TMCO1.)
- 2.3 intro: "the pass row 9.151 orders"; "the group 1 removals and MAR00052 of group 2 at No. 14 (Nos. 13 to 23)".
- 2.4 intro: "This sheet's entries for these note that each removal is in group 2 or group 3, not group 1." plus
  "MAR00052 is the one group 2 removal placed in section 2.3, at No. 14, because the record calls MAR00052 and its
  twin MAR07634 "a finding the session needs before the rebuild"."
- Opening: "after two checks of the sheet" -> "after three checks of the sheet" (critic, verify rounds 1 and 2).
- New assert: num of i21.R8 and i21.R9 are 14 and 15, and S2_INTRO holds "Nos. 13, 15 to 23 and 28 to 35".

## Step 4 (checks; done)
- Re-rendered: 210 entries; sections 2: 65, 3: 104, 4: 37 (+ notice 4.5), 5: 4. Every "#" heading identical to the
  before copy (no number changed). Diff (fix_round3_work/diff.txt): four lines changed (opening l.3, section 2 l.37,
  2.3 l.199, 2.4 l.642); no question block changed.
- Quotations in the changed prose: "a finding the session needs before the rebuild" at item 21 l.183; the status
  quotation found whole in row 9.151 l.261 (script check).
- fix_round2_work/tools/qcheck.py on the new sheet: 232 pieces, the same 3 known joins (Nos. 11, 12, 199) and no other.
- Bold and backtick marks balance on every line; the avoided word occurs 0 times; no comma before a final "and"/"or"
  in the new prose (the comma first written in 2.3 before "and MAR00052" removed).
