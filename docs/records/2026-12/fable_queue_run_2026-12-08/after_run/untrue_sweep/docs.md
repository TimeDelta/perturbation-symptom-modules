# Untrue sweep, living documents: what the filing of 8 December 2026 made untrue

Read on 8 December 2026 in the worktree `land-partD-1208` (HEAD `df43906c`, after the filing commits `fee608e3`,
`a7c4d4f8`, `523e7cd9` and `df43906c`). Rows 9.151 and 9.97 were read with their uncommitted changes. No file in the
worktree was edited. Progress log: `docs.progress.md` beside this file. The 313 bibliography keys the filing added
are listed in `docs_new_bib_keys.txt` beside it.

Scope: `docs/exploration_queue.md`, `docs/research_summary.md`, `docs/data_sources.md`,
`docs/label_source_review.md` (registered as class `record`, with dated sections), `docs/preregistration.md`
(amendment items only), `README.md`, `CLAUDE.md` and `docs/study_sheet.md`. The decision rows and
`configs/decision_status.json` are covered by the sibling sweeps (rows A and rows B) in this folder.

## Result in short

The filing made one text in these documents untrue: CLAUDE.md's waiver bullet. It names one waived pass, and since
the filing `main` also holds the records of a second one, the G3 check. No other living-document clause says that any
of the 19 filed passes is owed, running or queued, or gives a count the filing changed. The one document the filing
needed to change, `docs/data_sources.md` (the Human-GEM licence and the GTEx v10 pin), was already corrected in
`fee608e3` itself. The texts about P5, P7 and P9 stay true, since those passes were not filed. No study-sheet line was
made untrue. No `configs/decision_status.json` entry outside the rows the sibling sweeps cover names any of the 19
passes.

## 1. Made untrue

### 1.1 CLAUDE.md, "Models": the waiver bullet

- **Old** (occurs once in the file): `it is recorded, as 9.68 is.`
- **New:**

```
it is recorded, as 9.68 is. Since 8 December 2026 `main` also holds a second waived pass: the part of the G3 check
  of the treatment-data passes that ran on Opus 5.5 on 7 December 2026 under the owner's "finish the G3 check yourself",
  flagged where it is recorded (`docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md`) and
  rechecked on Fable on 8 December 2026 (`docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`), which
  says the recheck does not settle the rule; both questions are put to the owner in section 11 of the first.
```

- **Why.** The bullet is headed "One case ran under a waiver ... (recorded 27 October 2026)" and names only the 9.68
  SERPINA6 record. The filing (`fee608e3`) put on `main` the records of a second waived pass: the precedent, counts,
  conclusions and critic parts of the G3 check, run on Opus 5.5 under the owner's "finish the G3 check yourself". It
  also filed their Fable recheck. So the bullet's count is now wrong for `main`. The new sentence adds only what the
  records say. It rules neither open question: the recheck record says it "does not settle the rule", and the G3
  record puts both questions to the owner. The heading stays as it is, because it is dated ("recorded 27 October
  2026"), and the dated sentence carries the second case. If the session would rather change the heading, that is a
  change to the wording of an owner rule.
- **Evidence.**
  - `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md`, line 14: "**Opus 5.5, under the
    owner's waiver** ("finish the G3 check yourself", 7 December 2026)".
  - The same record, line 20: "**Every statement that came from the Opus check is flagged where it is recorded**".
  - The same record, section 11 (line 1082), questions 1 and 2 (lines 1088 and 1094): the two open waiver questions,
    "None of these is ruled here."
  - `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`, lines 3 to 5: it ran on Fable 5.2 and
    rechecks what "ran on Opus 5.5 on 7 December 2026 under the owner's waiver".
  - The same record, line 60: "it does not settle the rule".
  - Both records were added in `fee608e3`.
- **Caution for the session.** CLAUDE.md holds the owner's standing rules, and this sentence describes how an owner
  instruction was used. Under "The session's reading of the owner waits for the owner before it is pushed", show it
  to the owner before pushing.

## 2. Checked and still true

- `docs/exploration_queue.md`, opening paragraph: "with one exception since 7 December 2026: item 24's sourcing pass
  runs before the v5 rebuild". P5 (clearing-enzyme coverage) was not filed.
- `docs/exploration_queue.md`, item 24, "**Not started.** The sourcing is research and runs on Fable." P5 was not
  filed. A P5 draft exists in the session's scratch folder, but nothing of it is on `main`.
- `docs/exploration_queue.md`, item 29: "Neither has been read on Fable; nothing here is relied on." P9
  (pitavastatin's brain entry, 9.92) was not filed.
- `docs/exploration_queue.md`, item 21's status, and item 3 of the priority list. They state the 24 November ruling of
  9.151 and "Not built". Neither says an adjudication reading is owed. P1, P2, P6 and P10 are inputs to that
  adjudication, which stays the owner's. The working-tree 9.151 addition of 8 December does not contradict them.
- `docs/exploration_queue.md`, item 4's status on 9.97. Both clauses are dated ("As this line read on 4 November
  2026", "*Added 27 November 2026*"), so they read as history.
- `docs/exploration_queue.md`, item 9: "Five new sources need Fable verification and BibTeX entries." None of item 9's
  sources (Korshunov, Treberg, Kussmaul and Hirst, Starkov and Fiskum, Robb, Dröse and Brandt, Verkaart, Pitkanen) is
  among the 313 keys added.
- `docs/preregistration.md`, item 37a: "TRPV5 and TRPV6 stay out until a pass shows one of them on a central cell
  class". P1 (question 27) reports tissue-level evidence only and leaves the choice to the owner. Its section 7 Q-C
  gives options (a) to (c) and rules none. Both channels stay out.
- `docs/preregistration.md`, item 37a (v), second amendment of 7 December 2026: "A Fable pass reads Noland et al. 2022
  (PMC8931054) and a second source ...; the node's class, or its having no conductance edge, follows from what they
  show, is recorded here with both sources and is built directly". This is a rule of procedure and stays a correct
  statement of the rule, so it is not replaced here. Its own words now make the recording owed by the session:
  - P3 (`nax_scn7a_pore_class_2026-12-08.md`, sections 7.2 and 13) supports no conductance edge (sheet option (c)).
  - Its section 10 offers wording for this item "for the session to place and show the owner"; the Part D pores draft
    appears to be where it goes.
  - Its section 7.3 and short answer 5 put two questions to the owner: option (b), and the author-site PDF under the
    refusal rule.
- `docs/preregistration.md`, item 37h: "SCN7A stays in a family of its own pending its own check". This is the ChEMBL
  affinity-family check, not P3's conductance reading.
- `docs/preregistration.md`, item 37k's dated note: "a Fable pass under item 24 sources which enzymes clear each study
  medication ... the rebuild waits for the pass" and "The rows, their sources and their count are added to this item
  when the pass is done". P5 was not filed. Its clause on 9.107 (a) is "not yet built" and also stays true; P7
  (9.107 (c)) was not filed.
- `docs/preregistration.md`, item 37's "What it owes", which includes GTEx recorded as unverified. S6 relied on no new
  licence (its line 51), and the GTEx v10 row's licence cell is unchanged.
- `docs/data_sources.md`, Human-GEM row and GTEx v10 row: both already corrected by `fee608e3`.
- `docs/data_sources.md`, resting-pH row: "not built until the optima are curated per protein (ruled 7 December
  2026)". S1 is a first return: 29 of 262 proteins, and "the build of 9.135's repair cannot start from it yet".
- `docs/data_sources.md`, EMA row: "whose EPARs are **not yet read**". P5 was not filed.
- `docs/study_sheet.md`, checklist line on 9.92 (the statin row). P9 was not filed, and the question is the owner's.
- `docs/study_sheet.md`, the prose and equations-table passages on 9.135 ("once built", "not built"). The curation is
  partial and nothing is built.
- `docs/study_sheet.md`, "59 of the 131 open on 7 December 2026". The count is dated, and the filing changed no
  decision row.
- `docs/research_summary.md`: no clause about any of the 19 passes. Finding 17's "not yet built" for 9.112 is true.
- `README.md`: "9.112's change to that layer is not yet built" is true. "docs/references.bib holds the design
  document's reference list" is still literally true. It has been an incomplete description since 27 October, which
  was not caused by this filing.
- `docs/label_source_review.md` (class `record`), sections 40 and 43 on 9.97: dated readings of 1 and 2 November 2026.
  - "Candidates for the still-missing primary evidence" (AC7 and AC9) is framed by its date and stays a record of that
    reading.
  - "GNAZ-into-ADCY6 still rests on Sunahara's references 54 and 63, to be read directly": P4 does not test Gz.
- `CLAUDE.md`, the bullet "Research done on another model before this rule was recorded": unaffected.

## 3. Status entries

None proposed here. Every `configs/decision_status.json` entry that names a filed pass belongs to a row the sibling
sweeps cover:
- rows A: 9.97, 9.112, 9.131, 9.135 and 9.151;
- rows B: 9.162, 9.165, 9.166, 9.92, 9.107, 9.76 and 9.81.

A search of the other entries' reasons found none touched by the 19 records. These entries matched the search terms
but are not affected: 9.52, 9.88, 9.99, 9.102, 9.114, 9.118, 9.123, 9.127, 9.161 and 9.164.

## 4. Observations not made by this filing (for the session; nothing proposed)

1. **`docs/study_sheet.md` line 414, critique item 3**: "the 24 October table, which still awaits its Fable recheck".
   This has been stale since the recheck of 28 November 2026 and is an open owner question, B11 of
   `docs/records/2026-12/cyclase_edges_9_97_questions_2026-12-07.md` (wording waits for the owner). P4 tests G beta
   gamma, not the Gi sensitivity the line names, so the filing does not change it. It is not listed as a study-sheet
   line to correct.
2. **CLAUDE.md, the waiver bullet**: "no reading on Opus now does" was already untrue before the filing. The designs
   of items 6, 7 and 9 were done on Opus at the owner's request on 20 November 2026 and are marked "needs verification
   on Fable" (`docs/exploration_queue.md`, lines 441, 563 and 698).
3. **P3's bibliography entries.** Its section 11 is headed "Bibliography entries owed", and they are not among the 313
   keys added. P10, S2, S3, S6, G2 and D had no bibliography section added either. These are records, not living
   documents.
4. **The README badge.** `docs/generated/decisions_badge.svg` counts classes from `configs/decision_status.json`, so
   it changes once the rows sweeps' class changes land.
5. **The diagram guard and the working tree.**
   - The uncommitted change to row 9.97 will trip `tests/test_study_sheet_diagrams_current.py` for passage
     `mtp7zsmsxgy.13026` (concept 3, table `.13192`), which depicts 9.97.
   - No registered entry depicts 9.151.
   - When the session records P3's finding in item 37a (v), the item's fingerprint on diagram `88631e83-33d4`
     ("Membrane potential, as decided") changes. Its source does not draw Nax, SCN7A, NALCN or TRPV (a search of
     `docs/study_sheet_figures/sources/`), so it should need only a check and a re-stamp.
