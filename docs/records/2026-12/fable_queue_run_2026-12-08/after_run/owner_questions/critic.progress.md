# critic.progress.md: completeness check of owner_questions_1208.md (8 December 2026)

Task: for each of the 19 records (and its .check.md, .recheck.md), search independently of the sheet for questions to the
owner ("owner", "question", "Q-", "to decide", "ruling"); compare with the sheet. Report: questions missing; inexact
quotations (both wordings); entries under "Blocks the v5 rebuild" without the record or docs/status.md saying so; items
placed as answered whose cited ruling does not answer them. Do not edit the sheet. Collation only; no outside source.
Records: /home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/

## Step 1 (start)
- Listed the 19 records from g1.md to g9.md. Sheet: 3567 lines, 203 entries (compile.progress.md).
- Next: parse the sheet into entries (number, record, label, section, quoted question, cited lines).
- Parsed the sheet (critic_work/parse_sheet.py): 203 entries; sections 2: 65, 3: 103, 4: 30, 5: 5 (matches the sheet's own counts).
- Verbatim check (critic_work/verbatim.py): every quoted passage occurs in its record, check or recheck; the misses are
  collator brackets ("[Full sentence, lines ...]", "[...]", "[Still open, l.742-743:]") inside the blockquote, not
  wording differences. Entries 1, 10, 12, 13, 17, 21, 83, 103, 124, 173 match only once ** or backticks are removed.
- docs/status.md (worktree, regenerated at 523e7cd9; same lists as at fee608e3): 9.151, 9.165 etc. under "Waiting on
  the owner"; 9.97, 9.135, 9.162, 9.166 under "Owed by a session first..."; no line names the v5 rebuild or any gate.
- The worktree HEAD is 523e7cd9 (after the sheet): it added 9 lines (a bibliography note, no question) to the item21
  record at line 796, so the sheet's item21 line numbers after 795 refer to fee608e3. Checks below use the records as
  at fee608e3 (critic_work/at_fee608e3/).
- Coverage script (critic_work/coverage.py): keyword lines of each record/check/recheck not quoted in the sheet and not
  inside a range the sheet cites; 582 lines to read by hand.
- MAR11311 record: read section 7 (l.436-537), sections 8-9 and the corrections; check l.185-235; recheck l.241-301.
  The 13 sheet entries cover every owner question found. Nothing missing.
- Next: Golgi, nax, gpx, 9166, cyclase.
- Golgi: read head l.18-38, sections 6-7 (l.405-477), section 10 (l.592-622), recheck keyword lines. 8 entries cover Q1-Q4,
  question 29's options, section 7's single pool, the session's reading, licences. Nothing missing.
- Nax: read sections 3 (l.252-262), 7.4, 9, 10, 12 (l.696-716), corrections; check/recheck keyword lines. The 4 entries
  cover the questions. NOT in the sheet: four "for the owner to open" addresses (rec l.258-259 jneurosci 43/49/8306 for
  the licence of Salgado-Mozo 2023; rec l.704-705 doi 10.1038/nn0602-856 Hiyama 2002; rec l.711-712 doi
  10.1523/JNEUROSCI.3720-03.2004 Grob 2004; recheck 3.6 l.113-114 doi 10.1152/jn.00417.2010 Tremblay 2011, which
  "bears on 7.3"). The sheet carries such addresses for MAR (No. 171), Golgi (172), item21 (83), cyclase (178-180),
  G1 (194), G2 (195), G3cr (196). Report as a consistency gap.
- GPX: section 8 q1-q4, section 9 "For the session at filing": 5 entries; nothing missing.
- 9166: section 7 q1, q2, section 6 last paragraph: 3 entries; check/recheck add none. Nothing missing.
- Next: cyclase.
- Cyclase: section 0 (l.28-56) and section 6 (l.577-625) read; 9 questions plus 3 copy requests = the 12 entries. Nothing missing.
- pH curation: section 10 (10 questions + 5b) = 11 entries. Not carried: check M1 ("for the session to tell the owner":
  rest.uniprot.org/help/license read by a plain shell request, not the reader; record l.670-674, check l.94-99, 180,
  recheck minor 9 l.90). A notice, not a question (g5 also set it aside). Mention only.
- pH controls reading: section 8 Q1-Q10 = 10 entries; check/recheck add none. Nothing missing.
- Next: the four pH records of 7 December.
- pH compartment: section 7 (l.740-808), section 6 head, section 9 items 10-11 read; check l.136, recheck lists ("2 (in
  part) and 4 to 8"). 9 entries cover q1-q8 and the section 9 proposal. NOT carried: lu2008dual's licence "for the
  owner to open" (rec l.950-955; recheck l.148, 268, 388), two addresses. g6 set it aside as "not a question"; same
  inconsistency as nax.
- Section 5 (answered) read in full (sheet l.3269-3357). No. 201 (compartment q3): the record's own note (l.771-774)
  says "Whether that mean pools the near-neutral compartments is not in the row"; the cited ruling does not answer that
  part, and No. 100 only asks the owner to confirm a reading, so the open part is not "put again" as the section's
  header promises. No. 200: answered by 9.135 only on the pass's reading, carried as No. 100 (sheet says so). Nos. 199,
  202, 203: the cited rulings answer what the sheet says they answer.
- Next: isozymes, predictors, identifiability.
- pH isozymes: section 4.5 q1-q5 and 7.4 q1-q2 = 7 entries; recheck section 8 "None new". NOT carried: kornhuber2015secretory
  licence unverified, "the address for the owner to open is https://doi.org/10.1515/hsz-2015-0109" (rec l.911-913;
  recheck round 1 l.96-98). Same class as nax and compartment.
- pH predictors: section 6 q1-q6, section 9 items (C-2 Venus README, B1 Consensus quote, OSTI copy for the filing
  session) = 9 entries. NOT carried: "The address for the owner to open is https://doi.org/10.1038/s42256-025-01026-6"
  (rec l.723-724, l.891-892; check l.124; recheck l.124-125, 223-224) for gado2025machine's typeset wording. g7 set it
  aside as "not a choice"; same class as above.
- pH identifiability: section 7 q1-q4, section 9 peer review, Status sentence, saved pages = 7 entries; recheck
  section 6 adds none. Nothing missing.
- Next: planted, label view.
- Planted: section 8 q1-q6 ("None gates the rebuild") plus the two unlabelled = 8 entries; check/recheck add none. Nothing missing.
- Label view: section 7 q1-q5 = 5 entries; check l.69-72 adds none. Nothing missing.
- Next: item21 (54 entries).
- Item21: section 12 table (fee608e3 l.830-905) mapped line by line to Nos. 10, 12-57, 71, 199; plus Nos. 1, 11, 83,
  173, 174; record's other owner phrases (l.84-97, 152, 174, 197, 225, 382, 415, 444, 489, 1066, 1089-1093, 1335,
  1555, 1763, 1771, 1835) all fall inside an entry. Nothing missing.
- Next: the four treatment_data records.
- G1: section 11 q1-q5 = 5 entries; section 8 "open points" item 4 is q2's first form. G2: section 14 q1-q5 = 5; recheck
  R2.5 adds nothing new. G3: section 11 q1-q13 + 5 unlabelled = 18; "For the session, not the owner" line is carried via
  G3cr No. 197. G3cr: 10 entries map to s.0 pt 7, P10, K1, s.4 l.285-295, s.7, C8/K6. Nothing missing in the four.
- Rebuild statements outside item21/MAR/cyclase: only planted ("None gates the rebuild") and pH controls ("does not
  gate the v5 rebuild"); both are in section 3. No section 3/4 entry is one a record says blocks the rebuild.
- Section 2 entries whose own "What waits on it" says the record states no block: 5, 6, 7, 8, 10, 11, 12, 24-27, 36,
  37-57 (conditional on No. 1), 58-65 (conditional on No. 2). Placement rests on row 9.151 (open_decisions.md), not on
  the record or status.md. Group 1 and changed reactions (13, 15-23, 28-35) are implied by the record's own wording of
  No. 1 ("all 155 or group 1 and the changed reactions only"). status.md names no gate at all (sheet's intro says it
  "names no other gate", implying it names 9.151 as one).
- Next: list the emphasis-only differences precisely, then write critic.md.
- Swept all 19 records for "owner to open / address for the owner / owner can open": every such address is in the
  sheet except the seven of nax (4), compartment (1 pair), isozymes (1), predictors (1); grep of the sheet for each
  returns 0.
- Worktree HEAD moved to df43906c during the check (regenerated pages only); records unchanged since 523e7cd9.
- Wrote critic.md (sections 1-4). Done; handing back.
