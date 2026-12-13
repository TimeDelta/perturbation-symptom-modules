# S2 progress log: decision 9.135 controls 2 and 3 read against the criteria

- 2026-12-08 (start). Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Fable: proceed.
- Read the brief, the queue README (both State sections) and owner_answers_1208.md. No earlier S2 log or record existed.
- Next: read ph_controls_1207/results.md in full (criteria, review, worlds, deviations, control 2, control 3).
- Read results.md lines 1-418 (criteria, review findings 1-10, minor items, code and runs, worlds, deviations 1-18). Next: control 2 section lines 419-1012.
- Read results.md control 2 preamble and facts (lines 419-520) and the first tables. Saved the script at the branch head
  (`git show ph-controls-1207:experiments/ph_optimum_planted_controls.py`) as S2_script_ph-controls-1207.py beside this log; read
  numerical_rank, pair_singular_values, residual_singular_values, centre_standard_errors, second_solution, control2_aggregate.
- RECOMPUTE control 2 (record folder docs/records/2026-12/ph_optimum_controls_reading_2026-12-08/recompute_control2.py, outputs
  control2_cells.csv, control2_whole_world.csv, control2_recompute.log): from per-protein fields only. 0 differences from the JSON's
  by_group; the page's "36 of 216 cells move by 0.25 or more" reproduces exactly (list in the log). Page second-table cells
  compared: see log for the count.
- Note for the reading: singular values are of two unit-norm columns, so sigma2 <= tol is a bound on the ANGLE between dP/dc and
  dP/ds (sigma2^2 = 1 - |cos|): 1e-2 is about 0.8 degrees, 1e-4 about 0.008 degrees, 1e-7 is rounding level. The rank says nothing of the
  columns' size (norms 1e-4 to 1e-2); the standard error does.
- Next: whole-world shares ("most proteins of a world") and standard errors per arm; then control 3 section (line 1013 on).
- Page's second tables vs my recomputation: 4,104 printed cells compared (rank, criterion, wider column, gate span at three tolerances;
  four standard errors; no-mirror and second-solution counts), 0 differ (control2_recompute.log).
- Whole-world shares (control2_whole_world.csv; my reading, the page gives only per-group): raw inert arms read 25/47 = 0.532 at 1e-7
  in every world and seed from the one-resting-value group alone (rank 0 at c = r_p, rank exactly 1 at +/-1: a single static discount
  cannot carry two parameters). So "most of a world" by bare majority is met in the raw inert arms at every tolerance, and that
  majority is the worlds' group mix 25/12/10, which the build chose. Live arms: 0 at 1e-7 and 1e-4 (one protein excepted in
  inside/normalised/live/edge); at 1e-2 up to 0.53 (untrained, inside/raw/live/edge, seed 0, c = r_p - 1).
- Standard errors (control2_standard_errors.py/.txt): see file. Headline: no protein in any arm reaches 0.5 pH with the nuisance free;
  planted head, width held: some below 1 pH (smallest 0.40). Untrained head: smallest 5.9 with width held.
- Next: control 3 section of results.md (line 1013 on).
- Read results.md control 3 preamble, facts and M4 header (lines 1013-1152) and world A Bernoulli/head-gate-fixed table (1153-1192).
  Showed: side-of-rest accuracy 0.44-0.56 (one), 0.51-0.76 (two), 0.52-0.79 (three or more); the page's own fact gives an UNMOVED
  start 0.45 / 0.71 / 0.76, so the per-slot accuracy's chance level is not one half for groups two and three (geometry of r_p as
  the mean of rests). Centre-offset correlation -0.20 to 0.35. Held-out loss fitted >= planted in most arms.
- Next: inspect control3.json, recompute side-of-rest accuracy per slot and a per-protein side-of-r_p accuracy; then B drift tables,
  M4 table, loss tables.
- RECOMPUTE control 3 (record folder recompute_control3.py -> control3_recompute.log), from per-slot and per-protein records only.
  Reproduced: 324 fits, 0 non-finite, 0 rejected steps; side-of-rest accuracy 0 of 432 per-fit group values differ from by_group, 144 of 144
  page cells agree; M4 table agrees with the page rows read; 20 fits end above their start with the page's breakdown (15 edge, 5 node;
  largest rise 0.0537, B clean seed 2 edge 0.6185 -> 0.6722); unsettled 3/11/17 (A), 10/17/24 (B), 4/15/15 (B clean), held-out 3/7/4;
  head gate free, Bernoulli: training 0.520-0.586, held-out 0.7015-0.7638 against planted 0.617-0.632 (page prints 0.702; the smallest
  arm mean is 0.7015, post_loop/raw/live).
- My added readings (not on the page):
  * per-protein side of r_p, pooled over the nine arms whose centres can move, Bernoulli/head gate fixed: one 335/675 = 0.496,
    two 188/324 = 0.580, three+ 164/270 = 0.607; unmoved start (normalised inert arms) reads 34/75 = 0.45, 21/36 = 0.58, 20/30 = 0.67.
    Per slot: one 0.496, two 0.659 (a centre left exactly at r_p scores 0.708), three+ 0.708 (0.733). So on Bernoulli labels the
    fit is at or below what not moving scores. Expected labels, gate fixed: protein side 0.597 / 0.781 / 0.896.
  * pooled centre-offset correlation (planted vs fitted c - r_p): Bernoulli +0.024 (fixed), +0.016 (free); expected +0.418, +0.455;
    median |fitted - planted centre| 1.17 pH Bernoulli, 0.49 expected.
  * world B drift |c - r_p| vs A: of 27 (arm, group) cells that can move, Bernoulli: B off >= A fitted in 12, >= half A fitted in 22,
    >= A planted in 9, >= half A planted in 23; B clean >= half A planted in 26. Expected: B off >= half A fitted 27/27, >= A planted 6.
  * M4 (centres to r_p) raises held-out loss in 11 of 27 Bernoulli fits (median change -0.0009), in 27 of 27 expected (median +0.0017).
  * fitted centres are unbounded: world A Bernoulli, largest |c - r_p| 11.6 pH, 10% above 3.1 pH.
- Next: read E_identifiability_control.md sections 2, 5, 6 and its verify (K1-K7, M1-M6); row 9.135 on origin/main; section 2 of the
  planted differentiation reading (manner); the design passes A/B/C for the real group mix; then write the record.
- Read E_identifiability_control.md sections 0, 1, 2, 4, 5, 6, 7 and its verify K5-K7, M1-M6. Real mix (Human-GEM 2.0.1 genes, rerun
  7 Dec, report section 4): 1,688 of 2,290 (73.7%) at one resting value, 452 (19.7%) at two, 150 (6.6%) at three or more; only 483
  span 0.5 pH or more. Planted worlds: 25/12/10 of 47 = 53% / 26% / 21%. Row 9.135 on origin/main 5a6cd996 read for the owner's
  words (learned optimum starts at the mean resting pH; compartments from sourced localisation, which removes Human-GEM's copies).
- Read results.md world A expected-labels table (1235-1274) and the world B loss table (1399 on).
- RERUN of two control 2 configurations at the branch head 4b3b3806 from the worktree wf_3b89a48a-18f-1 (record folder
  rerun_one_configuration.py/.log/.json): see log lines below for the largest relative difference per reading against control2.json.
- Next: write the record (sections 0-8), then questions for the owner.
- Rerun result: both configurations reproduce control2.json to 1e-11 relative or better in every reading; the one large relative
  difference (sigma2, 0.45) is between rounding-level values (1e-16 against 2e-16) of one-resting-value proteins and changes no count at
  any tolerance (rerun_sigma2_detail.log).
- Tables for the record generated by make_record_tables.py (table_*.md in the record folder). M4 table: identical to the page's, 48 cells.
- RECORD started: docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md, header and section 0 (short answers) written.
- Next: sections 1 (reproduction), 2 (control 2), 3 (control 3), 4 (by construction), 5 (fairness), 6 (faults), 7 (the two open
  questions in the arms), 8 (questions for the owner), 9 (files).
- RECORD: sections 1 and 2 (control 2: 2.1-2.7) written. Next: section 3 (control 3).
- RECORD: section 3 (control 3: 3.1-3.6) written; recompute_control3.py extended (fitted centre nearer than r_p). Next: sections 4-9.
- RECORD: sections 4-9 written (by construction, fairness, faults, the two open questions, ten owner questions, files). Next: verify the numbers quoted in sections 4-8 against the logs; word check; final pass.
- Checked the numbers quoted in sections 2-8 against control2_recompute.log, control2_standard_errors.txt, control3_recompute.log and
  the table_*.md files; corrected slips (two-value expected 0.80 not 0.82; 3 not 6 cells moving at 1e-4; 5 not 4 rising fits in the
  node arm; ranges at c = r_p +/- 1 marked as such). Word check: the barred word does not occur in the record or its folder.
- DONE (8 December 2026). Record complete with every section the brief asks for: short answers; control 2 and control 3 against
  their criteria at 1e-7 / 1e-4 / 1e-2 with the cells; by construction; fairness; faults (9); the row's two open questions; ten
  questions for the owner; files. No source was fetched, no permission request was made, no literature newly read. Nothing was
  committed, pushed or edited outside the record, its folder and this log (the saved copy of the script beside this log,
  S2_script_ph-controls-1207.py, is a read-only extract of the branch head).
- For the session: the record awaits its independent check; the questions in its section 8 are the owner's.

## Fix pass after independent check (8 December 2026, model Fable 5.2, claude-fable-5-2)
- Step F0: model confirmed Fable. Reading record, check report, progress log. Next: re-check each finding.
- Step F1: re-checked all findings against sources. Confirmed: (blocking) section 2.7/Q1 contradict short answer 5 and 3.6; control3_recompute.log line 250 251/324=0.775; control3.json: 29 fits end above start, 20 by >1e-6 (15 edge, 5 node), other nine are the three normalised inert arms, world A, expected labels, head gate free, 9.4e-14 to 7.9e-13 (S2_fix_work/fix_check.out); results.md 1110-1113: gates lowered training loss in all 36 vs gates off; no planted-model training loss key in control3.json; control2_standard_errors.py uses values[count//2], usual medians 247.1/809.1/820.3 (fix_check2.out); rerun script sets difference 0 when both >=1e12; row 9.135 at origin/main: owner's words 'starting value: mean pH across compartments in which it appears', 'sourced localization is fine'; B clean >= half A fitted 27 of 27 (bclean_half.out); E verify line 151 'M1 rests on a docstring and a parameter shape, not on a traced forward pass'; no measurement of direction for sourced localisation in report E. All findings real; none refuted. Next: apply edits to record by anchored replacement.
- Step F2: record corrected in place by 29 uniquely-anchored replacements (S2_fix_work/apply_fix.py; the record before the fix is
  S2_fix_work/record_before_fix.md): short answers 2 and 5, 3.6 "Together", Q1 and Q7 made conditional on their readings and the arms
  and groups passing control 2 as written named; 5.1 "expected, not measured"; 0.78 -> 0.77; threshold 1e-6 on the 20 rising fits
  (29 without); 3.3 world B gates sentence now the page's (results.md 1110-1113); medians 248/810/821 -> 247/809/820 and, found in
  this pass, the untrained width-held 280 -> 279 (usual median 279.46); rerun 1e12 wording; two "owner ruled" quotations marked as the
  row's sentences with the owner's words beside them; "not computed" -> 27; "hold on any graph" narrowed to the algebra; section 9
  note on the scratch inputs. New counts added in 3.6 (15 and 10 of the larger groups' 18 cells) read from the record's own table of
  section 3.3 (ratios B off over A fitted).
- Step F3: section 10 (corrections after the check, dated 8 December 2026) appended to the record. No finding was shown wrong, so no
  line was added to the check report. No source fetched, no permission request made, no text addressed to an AI assistant met. The
  barred word: 0 occurrences in the record. Nothing committed, pushed or edited outside the record and this log.
- DONE (fix pass). Left for the session: the record's inputs (results.md, control2.json, control3.json) are in scratch
  ph_controls_1207/ and the code is on the unpushed local branch ph-controls-1207 (4b3b3806); the record's scripts in its folder still
  print the upper-middle "median" (the record notes it); the open readings are the owner's (section 8, Q1 to Q10).
