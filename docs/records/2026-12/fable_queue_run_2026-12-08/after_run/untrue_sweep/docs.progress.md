# Progress log: sweep of living documents for texts made untrue by the 8 December 2026 filing

Scope: docs/exploration_queue.md, docs/research_summary.md, docs/data_sources.md, docs/label_source_review.md,
docs/preregistration.md (amendment items only), README.md, CLAUDE.md, docs/study_sheet.md, in the worktree
/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208 (read only).

## Step 1 (started)
- Set up; worktree HEAD df43906c. Next: read the 19 records' status sections, then grep the living documents.

## Step 2: filing commits and first greps (8 December 2026)
- Read `git show fee608e3` message: besides the records it changed docs/data_sources.md (Human-GEM licence row now
  cites P1 section 1; GTEx v10 row size and SHA-256), scripts/fetch_raw_sources.sh, docs/records/2026-11/item21 sweep
  (dated correction), references.bib (286 entries). 523e7cd9 added P2's 27 entries (total 313). a7c4d4f8/df43906c
  regenerate pages. No living document other than data_sources.md was touched by the filing.
- Registry classes: label_source_review.md is class `record` (dated sections); the other seven are `living`.
- Sibling sweeps in this folder (rows_a, rows_b) cover the decision-log rows; this sweep covers the living documents.
- research_summary.md: no clause about any of the 19 passes, 9.135/9.162/9.165/9.166, or the nosology tests (grep).
- data_sources.md row 101 (resting pH): "not built until the optima are curated per protein (ruled 7 December
  2026)" stays true (S1 is a first return, tranche 1 of 29 of 262 proteins). Human-GEM row already cites P1 (filed).
- exploration_queue.md item 21 status ("Swept ... Ruled ... as decision 9.151 ... Not built.") names no owed pass:
  stays true. Lines 225-235 (9.97 status in item 4): dated "As this line read on 4 November 2026" and "Added 27
  November 2026": history, stays true.
- preregistration 37a (v) second amendment of 7 December 2026: "A Fable pass reads Noland et al. 2022 ... and a second
  source ...; the node's class, or its having no conductance edge, follows from what they show, is recorded here with
  both sources and is built directly ... Not built." P3 filed (nax_scn7a_pore_class_2026-12-08.md): proposes no
  conductance edge (7.2), with question 7.3 to the owner (option b). Candidate: present-tense "A Fable pass reads" is a
  procedure; decide whether to add a dated clause. Next: read P3 section 13 and 10; study sheet; label_source_review.

## Step 3: the scope files read against the records (8 December 2026)
- P3 sections 7, 10, 13 read: no conductance edge (option c) proposed, question 7.3 (option b) and the author-site PDF
  question put to the owner; section 10 offers 37a (v) wording "for the session to place and show the owner". Decision:
  37a (v)'s "A Fable pass reads ... is recorded here ... built directly" is a rule of procedure, not a statement that
  the pass is owed; it stays literally true, and the recording it requires is now owed by the session (Part D). Listed
  under checked_and_still_true with that note, no replacement.
- P1 head and Q-C read: question 27 (TRPV5/TRPV6) left to the owner. 37a's "TRPV5 and TRPV6 stay out until a pass shows
  one of them on a central cell class" stays true (they stay out; the pass shows tissue-level evidence only, the owner
  rules). Working-tree 9.151 (8 December addition) read: MAR11311 takes no genes; rebuild waits on group 1 and changed
  reactions; Fable answers Nos. 5-36. Item 21 status in the queue states the 24 November ruling: stays true.
- 37h's "SCN7A stays in a family of its own pending its own check" is the ChEMBL affinity family check, not P3: true.
- Study sheet: no line names any of the 19 passes. Line 414 ("the 24 October table, which still awaits its Fable
  recheck") was stale since 28 November (cyclase_edges_9_97_questions_2026-12-07.md B11, owner question), not made
  untrue by this filing; P4 tests G beta gamma, not the Gi sensitivity the line names. Observation only.
- CLAUDE.md "Models", bullet "One case ran under a waiver ... (recorded 27 October 2026)": the filing landed on main a
  second waived pass (the Opus part of the G3 check, 7 December 2026, "finish the G3 check yourself"), flagged in the
  G3 record (lines 10-21) and rechecked on Fable (treatment_data_g3_check_recheck_2026-12-08.md lines 3-5, 58-60); the
  G3 record's section 11 (lines 1082-1095) puts both open waiver questions to the owner. Candidate replacement:
  append a dated sentence at the unique anchor "it is recorded, as 9.68 is.". Pre-existing staleness noted, not
  filing-made: "no reading on Opus now does" was already untrue for the Opus designs of items 6, 7 and 9 (20 November
  2026, "needs verification on Fable", exploration_queue.md lines 441, 563, 698).
- Bibliography: 313 keys added (list in docs_new_bib_keys.txt here). Sections for P1, P4, P6, S1, A, B, C, E, G1, G3
  and P2. Not added: P3's (section 11 "owed"), and item 9's five sources (exploration_queue line 728 stays true).
- P5, P7, P9 texts: queue intro, items 24 ("Not started."), 29 ("Neither has been read on Fable"), 37k, study-sheet
  9.92 line, data_sources EMA row: all stay true. research_summary.md, README.md: nothing about the 19 passes.
- Next: verify anchors, write the report docs.md.

## Step 4: report written (8 December 2026)
- Anchor `it is recorded, as 9.68 is.` occurs once in CLAUDE.md (checked again). Worktree status unchanged by this
  sweep (only the session's own uncommitted changes). Status-entry search over decision_status.json outside the rows
  sweeps' ids: none touched. Diagram registry: passage mtp7zsmsxgy.13026 depicts 9.97 (working-tree change trips the
  guard); diagram 88631e83-33d4 lists item 37a; no diagram source draws Nax, SCN7A, NALCN or TRPV.
- Report: docs.md beside this log. Done.
