# compile.progress.md: compiling owner_questions_1208.md (8 December 2026)

Task: collate the 203 collected questions (19 records, groups g1 to g9) into one sheet. Collation only; no outside source.
Repository for context (read only): /home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208

## Step 1 (start)
- Counted the JSON entries given in the brief: 203 entries over 19 records (mar11311 13, golgi 8, item21_9151 54, nax 4,
  gpx 5, decision_9166 3, cyclase 12, ph curation 11, ph controls reading 10, ph compartment tracking 9, ph isozymes 7,
  ph predictors 9, ph identifiability 7, planted treatment reading 8, label view audit 5, treatment G1 5, G2 5, G3 18,
  G3 check-recheck 10).
- Structured JSON is on disk only for g2 (g2_work/structured_output.json) and g9 (g9_tools/structured_output.json).
- Next: read docs/status.md and the decision rows named (9.151, 9.135, 9.162, 9.165, 9.166, 9.131, 9.112, 9.75, 9.104, others).

## Step 2 (status and rows read)
- docs/status.md (generated at fee608e3): 9.151, 9.165 wait on the owner; 9.135, 9.162, 9.166 owed by a session first. It names no
  gate of the v5 rebuild by itself.
- Row 9.151 (l.261): "the rebuild waits for the pass and for the owner's rulings on what it proposes (the owner, asked whether it
  waits for the pass alone or for their rulings too: "my rulings")"; "MAR11311 is read before it is ruled, and the rebuild waits for
  it (the owner, 7 December 2026: "option c")"; methylcobalamin node and MAR03138 restored, ruled 7 December 2026; status: open "the
  calcium-store reactions, the GitHub pages, how removed reactions are counted and the nine proposed rows".
- Row 9.135 (l.256): ruled 7 December 2026 the fallback (other species first, then learned per protein shared across compartments),
  "curate per protein", start at mean resting pH, sourced localisation; open: width start and bounds, rescaling to 1 at rest,
  deviation term live.
- Row 9.162 (l.272): construct weighting and opposition unit stay open. Row 9.165 (l.275): point (6) closed 7 December "none".
- Row 9.166 (l.276): counts owed a Fable check. Row 9.97 (l.217): ADCY3/4/7/8 edges only where sourced, transfected alone not
  counting (7 December); "The edge changes and the evidence family wait for the batched rebuild"; GNB5 into ADCY5 unruled.
- Rows 9.131, 9.112, 9.75, 9.104, 9.161: nothing in them answers a collected question.
- Answered by a recorded ruling: item21 MAR03138 (9.151), compartment-tracking q1 and q3 (9.135 fallback), isozymes 4.5 q1 and q3
  (9.135, the parts put again as 7.4 q1 and q2). Answered in part: compartment q2, isozymes 4.5 q2.
- Next: write the 111 entries not on disk as JSON (g1, g3-g8 records), then render the sheet with a section map.

## Step 3 (entries written)
- compile_work/e_g1.txt: the 21 entries of the MAR11311 and Golgi records, copied from the brief's JSON (ids mar.*, golgi.*).
- Next: e_g3.txt (nax, gpx, 9166), e_g4.txt (cyclase), e_g5.txt (pH curation, controls reading), e_g6.txt (compartment,
  isozymes), e_g7.txt (predictors, identifiability), e_g8.txt (planted, label view).
- Wrote compile_work/e_g3.txt (12 entries: nax 4, gpx 5, 9166 3) and e_g4.txt (12 cyclase entries). Next: e_g5.txt.
- Wrote e_g5.txt (21: curation 11, controls reading 10) and e_g6.txt (16: compartment tracking 9, isozymes 7). Next: e_g7.txt, e_g8.txt.
- Wrote e_g7.txt (16: predictors 9, identifiability 7) and e_g8.txt (13: planted 8, label view 5). Next: loader and count check.
- Loader compile_work/load_entries.py: 203 entries, per-record counts match the brief. Next: verbatim check against the filed records.
- Verbatim check (compile_work/verify_verbatim.py): every quoted question of the 203 occurs in its filed record under
  docs/records/2026-12/ once emphasis marks are ignored; the 3 reported misses are the collators' joining text
  (". Section 5.3 heading (line 420):") or a split on a quotation mark, not a wording difference. Some collected quotes
  drop the record's ** marks.
- Placement decided (section 2: 65, section 3: 103, section 4: 30, section 5: 5). Next: render script.
- Read commit fee608e3's message (the filing of the 19 records): "The saved-page folders stay on disk and out of git
  (docs/records/2026-12/.gitignore), each pinned by a SHA-256 manifest beside its record and copied to
  data/raw/public_pages/fable_queue_2026-12-08/." No *_pages folder of the four records asking about saved files is
  tracked. A filing session's choice, not an owner ruling: the four saved-file questions stay in section 4 with a note.
- Next: render script compile_work/render_sheet.py.
- Rendered owner_questions_1208.md with compile_work/render_sheet.py (first pass). Next: read it through for placement, notes, wording rules.

## Step 4 (8 December 2026): revised and re-rendered

- render_sheet.py: cross-references now read "No. N" / "Nos. A to B" (refs() strips a preceding "question"); the cyclase note reads "Nos. 58 to 65"; the rc.lancet note keeps the record's "question 7" and adds "(see No. N)".
- Entry headings carry a short record name (SHORT map, 19 records), e.g. "#### 1. Item 21 transmitter and calcium record: unlabelled"; the opening lists each record with its short name and count, and explains "No. N", "question N" and "sheet question N".
- Serial commas removed from own prose: 2 intro, opening paragraph, groups 6.9 and 6.13. Two remaining matches are in collated "Where" fields (clause joins, kept as given).
- Banned word: no line of the sheet holds it.
- Re-rendered: owner_questions_1208.md, 3567 lines, 203 entries; sections 2: 65, 3: 103, 4: 30, 5: 5; 26 groups in section 6; every id placed once (asserted).
- Next: hand back the summary.
