# S3 check progress log: independent check of planted_treatment_differentiation_reading_2026-12-08.md

- 2026-12-08, start. Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Fable: proceed.
- Read the brief (S3_test1_reading_1207_build.md) and the pass's progress log. No earlier check log or check report
  existed: first run. Next: read the record in full.
- Read the record in full (sections 0-9, 52 kB). It cites no paper, web page or licence; its sources are the
  registered page + JSON, the 5 December reading, row 9.162 and its own scripts/outputs. So the check is: quotations
  (owner, page, 5 Dec reading), cells recomputed independently, saved scripts rerun, rulings, brief coverage.
- Row 9.162 read from origin/main (saved S3chk_row9162.txt; identical to the worktree's row). Every owner quotation in
  the record's header is in the row verbatim ("5.3: yes", the module-free control sentence, "2 yes", "1 yes", "5.5: yes
  to both fixes", "5.6 correct", "will only validate the method not the model", the narrowing sentence, the "stay
  open" sentence). ONE EXCEPTION: section 4 choice 3 says 'the owner ruled that agreement be "reported beside the own
  rank"': those words are the page's ("What the rows establish"/"Ruled") paraphrase; the row has "reporting agreement
  ... beside the own rank ("5.3: yes")" and the owner's words are "5.3: yes". Minor (attribution of a quoted phrase).
- Page and 5 Dec quotations: all found verbatim (control description x2, "cannot fail for a faulty derivation",
  "the method's ceiling", "(sd over worlds)", "where the truth is still own-first", rec 1 and 2 wordings, "the case
  it cannot lose", "a half-active module under a sigmoid"), except section 5 point 5 quotes "as extreme as the design
  can show" where the 5 Dec reading (line 545) has "as extreme as this design can show". Minor misquote (one word).
  The page's "Choices the session made" has nine bullets, as the record says.
- Next: JSON structure, then my own recomputation of the record's cells (independent of json_tables.py).
- Wrote S3_check_work/recompute.py (my own rank/Spearman/top/regret/paired code, not json_tables.py) and ran it on the
  page JSON, the record's seeds_5_to_9.json and both -> S3_check_work/recompute.txt. Compared with the record:
  * every cell of the tables in 1.1, 1.2, 1.3, 2.2, 3.1, 3.2 matches to rounding (page seeds); seeds 5-9 and 0-9
    figures match (1.93/1.84, 1.54/1.55, 1.32/1.43, 1.80/1.70, 1.59/1.66, 2.06/1.91, 1.06/1.01, drive extremes).
  * counts match: truth own-first 35+39=74 of 80; six exceptions all rank 2, factor <= 0.528; planted follows in 5 of 6;
    module-free first in 3 of 6; grown last 3/2, fifth+ 5/5; seeds 0-9 last 9, fifth+ 18 (max own relief 0.0014),
    own<=0 in 12; 79/55 of 80 firsts; mirror 80/80 and 160/160; factors (min .114, med .525, max 8.55, 20<0.2, 14>5,
    40 distinct); negative control 2 of 170, 7 of 340; paired t / Wilcoxon p values; per-world better/equal/worse.
  * FINDING (reading, not a number): section 0 point 4 and 1.3 say no grown/module-free difference "is separable from
    zero" at five or ten worlds. On the potency-varied set over seeds 0-9 the record's own comparison (+0.54/+0.35,
    module-free never worse in 20 worlds) gives paired t p 0.016/0.037 and Wilcoxon 0.031/0.016 (my computation); the
    record gives p values for the matched set only. The sentence holds for the matched dose, not for the varied set.
  * minor: 1.1 point 3 "upper tail <= 0.05 in every world of every row" excludes the sign-blind rows (upper tail 1).
- Next: fix_probe.txt and extra_tables.txt against the record; rerun json_tables.py, extra_tables.py; rerun seeds 5-9.
- Reran the record's json_tables.py (three invocations) and extra_tables.py from a copy in S3_check_work/rerun/:
  all four outputs are byte-identical to the record's saved .txt files.
- Reran the unchanged script on seeds 5-9 (55 s, 4 workers, commit 2961b5a5) -> S3_check_work/rerun/chk_seeds_5_to_9.*:
  all 60,968 numbers equal the record's seeds_5_to_9.json (max difference 0). Seeds 5 and 8 run.
- fix_probe.txt read against the record: 160/1,280 patterns all dosed, two old refusals (reliever seed 5 kappa 1 module 0;
  control seed 8 kappa 4 module 0), 61/59 and 515/482 rising, 5.3e-15, own drive -19.4..-0.35 / -24.4..-0.34, seed 8
  class 0 cells (-9.81, +8.43, truth -0.113, +0.35, +6.9, +0.15, +3.8): all as the record says. Checked by my own
  build of the world: planted modules 0 and 1 share node 362 at seed 8 kappa 4 (the record's "shares a node"); joint
  weight of a 2-of-3 module = 0.0408/0.7411 = 5.5% (my arithmetic), 1/0.055 = 18. fix_probe.py rerun started in the
  background from the copy (about 9 min), to compare with the saved fix_probe.txt.
- 5 December figures the record cites (1.56/1.55, 1.93/1.84, 1.59/1.66, 7.08/7.16, 2.02/1.82, 1.04/1.04, 1.77/1.86,
  0.82-0.88 vs 0.65-0.73, 0.01-100 probe set, median size 1, -9.1..-1.3, -5.35..+3.19): all in the 5 December record.
  Module-free rank lists against world_probe.json: 18 of 20 worlds identical; the two that differ are seed 5 kappa 1
  (relievers 1.25 vs 1.50) and seed 8 kappa 4 (control 3.62 vs 4.25), the two redrawn worlds. As the record says.
- tests/test_derived_relief.py + tests/test_planted_treatment_differentiation.py: 47 passed. Wording rule: 0
  occurrences in the record and its folder's .py/.txt. Page: reversed rows read "1" and "0 of 5"; module_free control
  "1 of 5" at kappa 1; 5 December page (b510c83b) matched cells 2.05, 1.00, 1.00 as cited; per-world p <= 0.05 in
  10 of 10 worlds for every primary row on both sets.
- FINDING 2 (reading): section 0 point 2 "the grown arm's misses are sign errors of the grown modules", section 7
  "(their signs)" and question 6 "the sign-blind reading recovers most of the gap". My count over seeds 0-9 (160
  classes, grown, matched): 42 classes not first; the sign-blind derivation ranks the own compound first in 5 of those
  42 and loses 7 of the 118 the built one had first; the 9 last-ranked (all own relief < 0) get sign-blind ranks
  1,1,2,2,4,4,5,5,5. The whole net gain of sign-blind (41 rank units) comes from the 18 fifth-or-worse classes (+45;
  the other 142 classes -4). Against the true-module arm the sign-blind derivation closes 0.34 of 0.93 (kappa 1)
  and 0.18 of 0.81 (kappa 4) of the grown arm's shortfall: 37% and 22%, not "most". So: the worst misses are sign
  misses (supported); "the misses are sign errors" and "most of the gap" are not supported as worded; and no probe
  of the grown modules' signs was run (the record's own question 6 (a) proposes it), so the mechanism is inference
  and is not marked as such in sections 0 and 7.
- Next: wait for fix_probe; run fresh seeds 10-14 as an out-of-sample look (seeds 5-9 were already in the 5 Dec probe).
- fix_probe.py rerun from the copy finished: fix_probe.txt and fix_probe.json byte-identical to the record's.
- FINDING 3: section 3.1 says of the missing two-module world "The page lists this under what the run leaves out". The
  page's list (eight items; also `left_out` in the JSON) has no such item; the nearest is "the constructs are the
  planted symptom sets, not sets the method finds". grep of the page for two-module / one module / favour: nothing.
  So the statement about the page is not borne out, and the omission belongs in the record's section 5 list.
- Next: fresh seeds 10-14 with the unchanged script (neither the build nor the 5 Dec probe saw them), to my folder.
- Fresh seeds 10-14 run (65 s, commit 2961b5a5) -> S3_check_work/chk_seeds_10_to_14.{json,_page.md,_run.log}.
  grown 2.15/1.43, module-free 1.55/1.40, sign-blind grown 1.62/1.50, derived arms 1.00; potency grown 2.17/1.62,
  module-free 1.62/1.40; control 2 of 170. Seeds 0-14 grown minus module-free matched +0.46 (t p 0.004) / +0.20 (0.15);
  varied +0.54 (0.002) / +0.31 (0.017). Seeds 0-9 varied (the record's own sample): t p 0.016/0.037, Wilcoxon 0.031/0.016.
- Record folder checksums unchanged by the check; no tracked file changed.
- Report written: docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.check.md. Verdict: fix.
  Blocking B1 (separable from zero), B2 (sign errors / most of the gap), B3 (page said to list the two-module cap).
  Six minor. Still on Fable at the end. DONE.
