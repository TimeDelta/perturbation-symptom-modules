# S3 progress log: test-1 reading of the 7 December 2026 build (decision 9.162)

- 2026-12-08, start. Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Fable: proceed.
- Read the brief, the queue README (both State sections) and owner_answers_1208.md. Nothing in the 8 December
  answers changes test 1; row 9.162's quoted words in the brief are the owner's rulings this reading keeps to.
- No earlier S3 progress log or record existed: this is a first run, not a restart.
- Next: read docs/generated/planted_treatment_differentiation.md and .json in the worktree.
- Read docs/generated/planted_treatment_differentiation.md in full (generated 2026-12-07 at commit f44c5045; seeds 0-4,
  kappa 1 and 4). First notes, to be checked against the JSON:
  (a) grown one_module_each 2.05 / 1.98, module_free 1.75 / 1.68 (kappa 1 / 4): module-free is ahead of grown on own rank
      at both couplings, as the 5 December probe found (1.56/1.55 vs 1.93/1.84 on seeds 0-9).
  (b) module_free potency_varied at kappa 4 has per-class ranks identical to one_module_each in all 5 worlds (the
      cosine is scale-free): the module-free reading cannot see dose; its Spearman with the truth falls 0.72->0.65,
      0.69->0.64.
  (c) sign-blind: reliever and reversed twin identical (1.00/1.00, 1.80/1.80, 1.85/1.85) and on grown the sign-blind
      own rank (1.80, 1.85) is BETTER than as built (2.05, 1.98).
  (d) module_free every_module_equally, kappa 1, seed 0: exact p 0.0045 (1 of 5 worlds at p<=0.05) on the negative control.
  (e) mean_link readings are much worse under potency_varied even on the planted model (1.88, 2.50 at kappa 1).
- Next: read the earlier reading (5 December) sections 2-5, then the script and derived_relief.py, then the JSON.
- Read the 5 December reading in full (sections 0-5), derived_relief.py, the script's docstring and functions up to
  main (first_crossing_dose, calibrated_dose, the four compound sets, sign_blind_relief, module_free_relief,
  agreement_with_truth, differentiation, pooled_results), and the run log test1_regen_1207.log (ten worlds, 179 s).
  JSON structure read: runs[] hold relief matrices for every row, reading and compound set, potency_factors, and
  agreement_with_truth per cell; pooled[] the pooled cells.
- Record folder created: docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/ .
- Starting probe run (the script unchanged, its own CLI, outputs redirected into the record folder):
  PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --seeds 5 6 7 8 9 --workers 4
    --markdown-output <folder>/seeds_5_to_9_page.md --json-output <folder>/seeds_5_to_9.json  (log: seeds_5_to_9_run.log)
  Purpose: point 2 (do seeds 5 and 8 now run) and an out-of-build-sample check of the new rows.
- Next: json_tables.py over the page's JSON (recompute cells; faults), while the run goes.
- json_tables.py written and run on the page's JSON -> <folder>/json_tables_page_seeds_0_to_4.txt. Shows:
  * FAULT CHECK: 680 stored cells recomputed from the stored relief matrices (own ranks, mean, first, exact p over 8!,
    Spearman, top agreement): 0 differ. 2,464 printed cells of the page (primary, per-class, direction, agreement,
    every-reading tables) against the recomputation: 0 outside rounding. 136 pooled cells: means identical, pooled p
    within 0.011 of an independent 20,000-draw p. So no number on the page is unsupported by its JSON.
  * reversed-sign relief is exactly minus the reliever's in every derived row and in module_free (<= 3e-16); own rank
    = 9 - reliever's in 80 of 80 classes in every row. So the reversed set is the mirror, as the 5 Dec reading said.
  * sign-blind, grown, matched: 1.80 / 1.85 vs as built 2.05 / 1.98; per world better in 2, equal 2, worse 1 (k1);
    better 2, equal 1, worse 2 (k4). On potency_varied grown: sign-blind 2.25 / 1.98 vs 2.20 / 2.10.
    NEW: sign-blind's Spearman with the truth on the matched set is far lower in planted/true arms (0.56, 0.58, 0.67,
    0.64 vs 0.88, 0.84, 0.91, 0.83) though its own rank is the same; on grown the gap is small (0.49 vs 0.53; 0.57 vs 0.66).
  * module_free vs grown, matched: grown minus module_free +0.30 at both kappas, sample sd 0.60 / 0.71 over 5 worlds;
    module_free better in 2 / 2 worlds, equal 2 / 1, worse 1 / 2. Ranked first: grown 5.4 / 5.6, module_free 5.0 / 5.0.
    Spearman: module_free 0.72 / 0.69, grown 0.53 / 0.66. Top agrees: grown 0.68 / 0.70, module_free 0.62 / 0.62.
    potency_varied: +0.47 / +0.42, module_free never worse (3 better 2 equal; 4 better 1 equal).
  * module_free is blind to dose: own-class relief ratio varied/matched 0.95-1.17 (k1), 0.98-1.05 (k4) though the
    doses differ by 0.11x to 8.6x; own-rank lists identical in 5 of 5 worlds at kappa 4.
  * potency: factors min 0.114 median 0.525 max 8.552; the SAME eight factors at both couplings of a seed (stream is
    seeded by the seed only) -> 40 distinct factors, not 80. Truth ranks the own compound first in 35 of 40 (k1) and
    39 of 40 (k4) classes; all six exceptions are rank 2 with own factor <= 0.53.
  * every reading under potency_varied (mean own rank / Spearman / top agrees) in section 4 of the output; joint
    better than mean_link in 5 of 5 worlds in every fitted arm; activation_fall vs logit: own rank equal or better in
    all arms but grown k4 (1 better 3 equal 1 worse), Spearman +0.01 to +0.05, mixed by world.
  * negative control: 2 of 170 cells at exact p <= 0.05 (module_free k1 seed 0 p 0.0045; grown joint/logit same world
    p 0.040); the planted truth in that world is 3.50 (p 0.12): the draw of that world's compounds, shared by its cells.
- Background run of seeds 5-9 finished (exit 0). Next: read its log, run json_tables on it and on seeds 0-9 together.
- Seeds 5-9 run: exit 0, ten worlds, 51 s elapsed (56 s wall) with 4 workers, at commit 2961b5a5 (stamp of the probe
  page). Seeds 5 (kappa 1) and 8 (kappa 4), which stopped the run before the fix, complete. Saved:
  <folder>/seeds_5_to_9.json, seeds_5_to_9_page.md, seeds_5_to_9_run.log.
- json_tables.py on it -> json_tables_probe_seeds_5_to_9.txt (680 cells, 0 differ; 2,464 printed cells, 0 outside
  rounding) and on both JSONs -> json_tables_seeds_0_to_9.txt. Seeds 0-9, primary reading, kappa 1 / kappa 4:
  grown 1.93 / 1.84 (the 5 Dec probe: 1.93 / 1.84); module_free 1.54 / 1.55 (probe 1.56 / 1.55); sign-blind grown
  1.59 / 1.66 (probe 1.59 / 1.66); reversed grown 7.08 / 7.16 (probe 7.08 / 7.16); module_free reversed 7.46 / 7.45
  (probe 7.44 / 7.45). Seeds 5-9 alone: grown 1.80 / 1.70 (probe 1.80 / 1.70), module_free 1.32 / 1.43.
  grown minus module_free over 10 worlds: +0.39 (sample sd 0.58) / +0.29 (0.52); module_free better in 5 / 6, equal
  2 / 1, worse 3 / 3. potency_varied: +0.54 / +0.35, module_free never worse in 20 worlds.
  Potency over seeds 0-9: planted joint/af 1.06 / 1.01, joint/logit 1.16 / 1.15, mean_link/af 1.70 / 1.70,
  mean_link/logit 2.31 / 2.35 (probe: 1.04 / 1.04, 1.10 / 1.16, 1.77 / 1.86, 2.42 / 2.58).
  Negative control over seeds 0-9: 7 of 340 cells at exact p <= 0.05.
  ODD CASE to look at: seed 8, kappa 4, class 0, potency_varied: own factor 3.403, the planted truth ranks the own
  compound LAST (8) while planted / true_modules / grown (joint/af) rank it first. Suspect the non-monotone dose
  response (the dose times 3.4 raising a module). Next: fix_probe.py rebuilds the worlds' relievers (no head) to
  check the calibration and this case.
- fix_probe.py written and run (9 min 25 s; rebuilds the 20 worlds' compounds with the script's functions, no head)
  -> <folder>/fix_probe.txt, fix_probe.json. Shows:
  * every one of 160 reliever patterns and 1,280 control patterns gets a dose; the pre-7-December calibration would
    refuse exactly two: the reliever of module 0 at seed 5 kappa 1, and a control pattern on module 0 at seed 8
    kappa 4 (the two the 5 Dec reading named). The script's dose equals the first crossing on a grid ten times finer
    (relative gap 0); no pattern crosses the target downward twice on the grid; 61 / 59 of 80 reliever patterns and
    515 / 482 of 640 control patterns have a planted value that rises somewhere along the dose axis (non-monotone is
    the rule). Planted own drive at the matched dose = beta within 5.3e-15 for all 160 relievers.
  * potency-varied: own planted drive -19.4 to -0.35 (k1), -24.4 to -0.34 (k4); no compound at factor > 1 has a
    weaker own drive than matched; none raises its own module. So within 0.1-10 the factor is a potency in the plain sense.
  * the odd case (seed 8, kappa 4, class 0, factor 3.403): the compound drives its own module 0 by -9.81 and module
    1 (which shares a node with module 0) by +8.43. Class 0's symptoms [2,4,7], class 1's [0,4,7] (two shared). The
    planted truth's relief of class 0 by it is -0.113 (a worsening, rank 8); the derivation on the planted model gives
    joint/af +0.35 (rank 1), joint/logit +6.9 (rank 1), mean_link/af +0.15, mean_link/logit +3.8. So `joint` discounts
    the HARM done through a partly-overlapping module exactly as it discounts its relief (5.5%), and the half-active
    convention caps a resting module's rise at 0.5 where the truth lets it rise 0.95. One class of 160; not on the
    page (seed 8). No reading gets the sign of this cell right.
- Next: the Opus summary's test-1 section (context only), a small extra table (regret, upper tail of the reversed
  set, true_modules vs module_free per world), then write the record section by section.
- Read the Opus summary's "Test 1: planted worlds" (context only, not relied on): it says the module-free control
  "does at least as well" (1.56 / 1.55 vs 1.93 / 1.84) and that seeds 5 and 8 wait on the dose fix. This pass: the
  first holds for the mean own rank and the Spearman, not for ranked-first, top agreement or regret (below); the
  second is now done (the fix is built and seeds 5 and 8 run).
- extra_tables.py written and run -> <folder>/extra_tables.txt. Shows (page seeds 0-4; then seeds 0-9):
  * regret (truth's best relief minus truth's relief of the row's top compound), matched: grown 0.101 / 0.097,
    module_free 0.124 / 0.127; potency: grown 0.050 / 0.067, module_free 0.089 / 0.085. Seeds 0-9: grown 0.087 / 0.089
    vs 0.096 / 0.108; potency 0.053 / 0.072 vs 0.063 / 0.076. So grown's first choice is level or slightly better.
  * paired over worlds, grown minus module_free mean own rank: page +0.30 / +0.30 (t p 0.32 / 0.40); seeds 0-9
    +0.39 / +0.29 (t p 0.064 / 0.113; Wilcoxon 0.10 / 0.07). module_free minus true_modules: page +0.75 / +0.65, >0 in
    5 of 5 at each kappa; seeds 0-9 +0.54 / +0.53, >0 in 9 of 10 at each (t p 0.009 / 0.003).
  * ranked first, seeds 0-4: grown 27 / 28 of 40, module_free 25 / 25; ranked last: grown 3 / 2, module_free 0 / 0.
  * reversed-sign upper-tail exact p <= 0.05 in every world, every row (largest 0.011, grown).
  * sign-blind Spearman with the truth lower than as built in every world on planted and true modules, in 3 of 5
    (6-7 of 10) on grown.
  * regret by reading, potency-varied, planted arm: joint/af 0.000, joint/logit 0.006 / 0.009, mean_link/af
    0.032 / 0.023, mean_link/logit 0.112 / 0.105.
- The check's own tests pass at the worktree commit: tests/test_derived_relief.py and the treatment-differentiation
  test file, 47 passed in 18 s.
- No web page or paper was read by this pass; no licence is relied on; no permission request was made.
- Next: write the record, section by section:
  docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md
- Record: header and section 0 (short answers) written.
- Record: sections 1 (the added rows: 1.1 reversed/sign-blind, 1.2 potency, 1.3 module-free) and 2 (the two fixes) written. Next: section 3 (the two open choices), 4 (session's choices), 5 (faults), 6 (against 5 Dec), 7 (nosology), 8 (questions).
- Two claims in section 1 checked and corrected in the record: (i) grown, seeds 0-9: own reliever ranked last in 9
  of 160 classes, all with own relief <= 0; own relief <= 0 in 12; fifth or worse in 18, all with own relief <= 0.002
  (page alone: 5 last, 10 fifth or worse, 6 with own relief <= 0, of 80). (ii) the built script's module-free rank
  lists equal the 5 Dec probe's (world_probe.json) in 18 of 20 worlds; they differ only at seed 5 kappa 1 (relievers,
  1.25 now vs 1.50) and seed 8 kappa 4 (control, 3.62 vs 4.25), the two worlds where the probe redrew a refused pattern.
- Record: sections 3 (open choices, with the seed 8 case and options), 4 (session's choices), 5 (faults), 6 (against 5 Dec), 7 (nosology plan), 8 (six questions), 9 (files) written. Next: verify remaining figures quoted in sections 3-7 (matched Spearman by reading, 79/55 of 80 firsts, dose maxima), read the record through once, check wording rule.
- Figures quoted in sections 3-7 checked against json_tables_*.txt, extra_tables.txt and fix_probe.txt; one
  statement corrected (joint vs mean_link per world: 5 of 5 on the potency-varied set and on grown at the matched
  dose; on true modules at the matched dose better in 3 and 4 of 5, equal in the rest; never worse).
- Wording rule checked over the record, the log, the scripts and outputs: no occurrence. No tracked file changed
  (git status: only untracked record files). Nothing committed or pushed.
- DONE. The record holds every section the brief asks for: short answers (0), the rows one by one with cells (1),
  the fixes (2), the two open choices with options (3), the session's choices (4), faults (5), what changed against
  the 5 December reading recommendation by recommendation (6), the nosology plan (7), six questions for the owner
  (8), files (9). Still on Fable (claude-fable-5-2) at the end; no fallback noticed.
  For the session: the record and its folder are unregistered and uncommitted; seeds_5_to_9.json is 2.1 MB and
  seeds_5_to_9_page.md carries the generator's "do not edit by hand" stamp (a probe output, not a registered page).

## Fix pass after the independent check (8 December 2026)

- Model: Fable (claude-fable-5-2), read from the system prompt. Task: re-check each of the check's eight findings
  (3 blocking, 5 minor) against the sources and correct the record. Read so far: the record in full. Next: the check
  report and its progress log, then recompute each figure.
- Read the check report and its progress log (docs/records/2026-12/..._2026-12-08.check.md, .check.progress.md).
- Ran the unchanged script on seeds 10 to 14 myself (commit 2961b5a5, 8 Dec 2026, 80 s, 4 workers) into the record's
  folder: seeds_10_to_14.json, seeds_10_to_14_page.md, seeds_10_to_14_run.log. No tracked file changed.
- Wrote fix_check.py in the record's folder (my own ranks, paired tests, counts; output fix_check.txt). Results:
  * B1 CONFIRMED. Grown minus module-free, potency-varied, seeds 0-9: +0.54 / +0.35, module-free better in 6 / 7,
    equal 4 / 3, worse 0; paired t p 0.016 / 0.037, Wilcoxon 0.031 / 0.016. Matched: 0.064 / 0.113, 0.102 / 0.070.
    Seeds 0-14 matched: +0.46 (t 0.004, Wilcoxon 0.010; the check printed 0.007, a difference in how zero
    differences are handled) / +0.20 (0.152, 0.114); varied +0.54 (0.002, 0.005) / +0.31 (0.017, 0.012).
    First-choice statistics, grown against module-free, no paired difference with p below 0.09 in any set:
    seeds 0-9 matched first 58 / 60 vs 57 / 54 of 80, top is the truth's 0.72 / 0.75 vs 0.71 / 0.68, regret
    0.087 / 0.089 vs 0.096 / 0.108; varied top 0.70 / 0.69 vs 0.66 / 0.68, regret 0.053 / 0.072 vs 0.063 / 0.076.
    Seeds 0-14 matched top 0.72 / 0.78 vs 0.71 / 0.70; varied 0.69 / 0.69 vs 0.66 / 0.71.
  * B2 CONFIRMED. Grown, matched, seeds 0-9, 160 classes: 42 not first (own relief <= 0 in 12, > 0 in 30; the 24 at
    ranks 2-4 all have own relief > 0); sign-blind first in 5 of the 42, loses 7 of the 118; 9 last (all own relief
    < 0), sign-blind ranks 1,1,2,2,4,4,5,5,5; net gain +41 = +45 on the 18 fifth-or-worse, -4 on the other 142.
    Share of the shortfall to true modules closed: 0.34 of 0.93 (36%; the check's 37% is from rounded figures) at
    kappa 1, 0.17 of 0.81 (22%) at kappa 4; to module-free 0.34 of 0.39, 0.17 of 0.29. Seeds 10-14: sign-blind
    1.62 / 1.50 against built 2.15 / 1.43 (ahead at kappa 1, behind at kappa 4).
  * B3 CONFIRMED. The page's "What the run leaves out" (lines 34-43; eight items, = left_out in the JSON) holds no
    item on one module per class / construct = one module's whole symptom set / no world favouring mean_link. One
    detail of the check's evidence is off: "one module" does occur on the page once, line 63 ("3 sources on members of
    one module", the relievers' description), not in the left-out list. The finding stands.
  * Minor 4 CONFIRMED: "reported beside the own rank" is the page's (lines 25, 49); row 9.162 on origin/main has
    'reporting agreement with the planted truth (...) beside the own rank ("5.3: yes")'.
  * Minor 5 CONFIRMED: the 5 December reading, line 545, has "as extreme as this design can show".
  * Minor 6 CONFIRMED: upper tail of the reversed set: as built, truth and module-free <= 0.05 in 20 of 20 worlds
    (largest 0.0111 grown, 0.0004 module-free); sign-blind rows 1.0 (grown sign-blind 0.992 to 1.0).
  * Minor 7 CONFIRMED: the 5 December reading's probe covered seeds 0 to 9 (its line 19, section 1.5).
  * Minor 8 CONFIRMED: truth's own relief mean 0.353 (seeds 0-4 and 0-9); true modules matched af 1.00 / 1.02,
    Spearman 0.842 / 0.832; logit 1.00 / 1.05, 0.836 / 0.837; planted matched logit minus af Spearman +0.006 / +0.012.
- Next: correct the record in place (it is unregistered and uncommitted; only the check has read it), with a section
  10 listing each correction.
- Record corrected in place (copy of the record before the fix: S3_fix_work/record_before_fix.md; the edits:
  S3_fix_work/apply_fix.py). Changed: header (correction note, fourth source "seeds 10 to 14", fix_check files);
  section 0 points 2 and 4; 1.1 points 3 and 4; 1.3 (mean-own-rank bullet, first-choice paragraph, "licenses" 2,
  "does not license" 1, control cells of seeds 10-14); 3.1 (the page does not list the one-module cap); 3.2 (row
  "true modules, matched", matched-dose sentence); 4 choice 3 (0.35; the quotation's attribution); 5 point 5 quote
  and new point 6; 6.2 on 2.8 and 2.9; 7 (replication, comparator); questions 4 (ii), (iii) and 6; 9 (files); new
  section 10 listing each correction and the two figures where mine differ from the check's (36% vs 37%; Wilcoxon
  0.010 vs 0.007, not traced).
- Re-read after the edits: the page's left-out list (lines 34-43), lines 25 and 49 ("reported beside the own rank"),
  row 9.162 on origin/main, the 5 December reading lines 19, 174-178, 545, 566-569. No "sign errors", "most of the
  gap" or unqualified "separable" left outside section 10's quotations. Wording rule: no occurrence in the record or
  fix_check files. No tracked file changed; nothing committed or pushed. The check report was not edited (no finding
  was wrong).
- For the session: seeds_10_to_14.json is 2.1 MB and seeds_10_to_14_page.md carries the generator's stamp (a probe
  output). No web page, paper, licence or permission request was involved. Still on Fable (claude-fable-5-2).
- DONE (fix pass).
