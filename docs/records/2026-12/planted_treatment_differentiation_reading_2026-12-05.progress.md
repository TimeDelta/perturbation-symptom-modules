# Progress log: reading of test 1 of decision 9.162 (planted treatment differentiation), 5 December 2026

Pass on Fable (claude-fable-5-2). Worktree branch `worktree-agent-a9fa45cd8d9c38120`, at commit `f7daf230`.
Report: `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md`.
Probes: `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05/`.

## Steps

1. Started. Created this log and the probe directory. Next: read CLAUDE.md's 5 December wording rule, row 9.162 and
   the 5 December addition to 9.131.
2. Read CLAUDE.md "Wording in replies and briefs" (5 December 2026): committed documents keep the word; the report to
   the session uses "compound"/"treatment". Read row 9.162 (`docs/open_decisions.md` line 272) and the 5 December
   additions to 9.131 (line 251): test 1 = method validity on planted worlds with a negative control, "validates the
   method and not the model"; relief derived by route (b), not applied to the registered head.
3. Read `mechanistic_pathway_learning/models/derived_relief.py` (whole file). relief = w[C,K] @ o[D,K].T; weighting
   `joint` (default) or `mean_link`; opposition `activation_fall` (default, 1/2 - sigmoid(drive)) or `logit`.
   Next: the generated page, then the script.
4. Read `docs/generated/planted_treatment_differentiation.md` (whole page; generated 2026-12-05 at commit 2765586,
   seeds 0-4, kappa 1 and 4, 1000 train/1000 test, 600 nodes, 300 head epochs, 12 symptoms, 8 classes). Primary
   reading: planted and true_modules arms mean own rank 1.00-1.02; grown 2.05 (kappa 1) and 1.98 (kappa 4), 5.4 and
   5.6 of 8 ranked first; negative control 4.45-5.03 with pooled p 0.46-0.95; mean_link on grown 3.00 / 2.80.
   Induces fit: grown AUROC 0.70/0.71 vs true 0.78; planted recovered 1.6 (kappa 1) and 6.0 (kappa 4) of 8.
   Noted to check: pooled p 5e-05 is the floor of 20000 draws; how "own reliever" is defined in the control.
   Next: the script.
5. Read `experiments/run_planted_treatment_differentiation.py` (whole file, 720 lines). Points to follow up:
   (a) negative control: reliever index d has no relation to class d by construction (members drawn afresh, every
   module hit), so the control is exchangeable whatever the derivation does: it checks the statistic, and no
   derivation, right or wrong, can fail it. To confirm by probe with deliberately broken derivations.
   (b) the reliever's sources sit on planted members and its dose is calibrated on the planted module and half-way
   value, so planted drive on the own module is beta = -2.94 for all: at that drive activation_fall (0.45) is not
   saturated, so the two opposition units cannot differ much in this run.
   (c) the control's doses are calibrated per module "alone"; superposition and the log scaling make the summed
   drives unequal (small matter for a null; to measure).
   (d) pooled p 5e-05 = 1/20001 is the floor; exact p 2.5e-05 = 1/40320.
6. Read `docs/drafts/planted_treatment_differentiation_build.progress.md` (whole). Points: step 4, with fixed size 1.0
   the planted oracle's own rank was 1.75 at seed 0 kappa 4 and planted drives ran -100 to -60,000 logits; step 4-5,
   the readings (joint vs mean link vs geometric; logit vs fall) were compared in scratch on seeds 0-2 at kappa 4,
   which are among the worlds of the final run, and the primary reading was chosen after that comparison; the dose
   matching was introduced after the fixed dose failed in the planted model. Page stamp says commit 2765586, the log
   says e888a50 (to check: a rebase?). Next: the two test files, then the form of the earlier readings.
7. Read `tests/test_derived_relief.py` (whole) and `tests/test_planted_treatment_differentiation.py` (test names and
   the reliever tests, lines 95-134): the functions are checked by hand cases; the reliever test asserts the own
   planted drive equals beta to 1e-6. `git log` of the page: rerun on main's commit by b510c83b, hence stamp 2765586
   against the log's e888a50; the numbers agree with the log's step 8.
8. Read the headings and the opening of the two earlier readings for the form (what every number is measured on, the
   probe list, section 0 short answers, numbered sections, a "what looks wrong" section, inference marked).
   Next: read the growth check's functions the script imports (second_world, module_signed_mean,
   in_training_rms_units, ModuleHead, scored_head), then probes.
9. Read in `experiments/run_planted_growth_check.py`: PlantSettings, SecondWorld, module_signed_mean, second_world,
   ModuleHead, fit_head, in_training_rms_units, scored_head, grow_every_arm; and truncated_linear_response of
   `experiments/run_planted_module_readout_test.py`. Training sources are lognormal(0, 0.5) in size (median 1),
   REACHED_THRESHOLD 1e-10, response scale 0.01, 5 hops. The head's scale is unconstrained in sign.
10. Probe 1 written and run: `json_tables.py` -> `json_tables.txt` (from the page's JSON only). Shows:
    - reliever doses are 3e-06 to 0.009 (kappa 1: medians about 0.004; kappa 4: about 0.0004 to 0.001), against
      training sources of median size 1: the matched dose is 100 to 300,000 times smaller than a training source;
    - planted arm: own relief 0.333, the largest other reliever at most 0.83 of it and usually about 0.05;
    - grown arm: the 10 classes of 80 ranked 5 or worse all have own relief about 0 or below (6 of 80 own relief <= 0):
      the own reliever is read as doing nothing there, not as outranked by a stronger one;
    - grown, kappa 1: Jaccard >= 0.5 classes (8) mean rank 1.12, the 32 others 2.28; kappa 4: 1.93 (30) vs 2.10 (10);
    - true modules, kappa 4, seed 2, class 7: own relief 0.001 (half-way value 0.000137, dose 3e-06);
    - negative control: 1 of 130 arm-by-reading-by-world cells at exact p <= 0.05 (min 0.040).
11. Probe 2 written: `world_probe.py` (worlds rebuilt with the script's functions; standard measures, scale, drives,
    broken derivations, inducers, dose variants, construct variants, upstream relievers, a no-module baseline, weight
    concentration). A single-world trial run (seed 0, kappa 4) is running. Next: check it, then run seeds 0-9.
12. Trial of probe 2 on one world (seed 0, kappa 4; 47 s single-threaded; output kept only in the session scratchpad,
    superseded by the full run). It reproduces the page for that world (planted 1.0, true modules 1.0, grown 2.0).
    What it showed, to be confirmed over all worlds:
    - control relievers do NOT oppose every module equally: planted drive on a module from -5.35 to +3.19 (intended
      -2.94 on each), sd across modules within a reliever 1.03; the sources of the eight modules superpose. The null
      still holds by exchangeability (reliever index is unrelated to class), but the page's sentence is not what is built;
    - sign_ignored derivation still ranks own relievers first (1.12 / 1.12 / 1.75): the positive arm does not test the
      sign; sign_flipped gives 8.0; links permuted gives chance; every broken derivation is at chance on the control;
    - inducers (sign reversed): own rank 8.0 / 8.0 / 7.0 under the primary reading, so the derivation does read sign;
    - true-module head: own drive -0.03 to -1.9 against the planted -2.94 (fitted scale does not recover alpha);
      grown head: 37 of 80 scales negative, a reliever drives 0 to 2 grown modules by more than 0.1 logit;
    - doses x1000 or unit size: the planted truth itself no longer ranks own first (1.625); Spearman with the truth in
      the planted arm: joint/activation_fall 0.85-0.87, joint/logit 0.65-0.69, mean_link/logit 0.22-0.30;
    - random dose factors: mean_link fails in the planted arm itself (1.88 / 2.12 for 0.1-10 / 0.01-100);
    - upstream relievers (sources on non-member neighbours): truth 1.0, true modules 1.0, grown 2.0;
    - the no-module baseline: own rank 2.0 (the grown arm's is 2.0), control 5.1, inducers 7.0.
13. Report: opening written (what the numbers are measured on, the probes). Probe 3 written: `probe_tables.py`.
    Full run of probe 2 over seeds 0-9 started in the background (the machine is shared; load average 12 on 4 cores).
    Next: when it ends, run probe_tables.py, then write sections 0-6.
14. First full run of probe 2 stopped with an error after three worlds (seeds 0, 1, 2 at kappa 1; about 300 s a
    world on the shared machine, nothing written): the script's own `one_module_relievers` refused on one of seeds
    5 to 7 at kappa 1 ("the pattern cannot take module 0 to minus its half-way value", calibrated_dose, script line
    249-250). So the check as built stops on a seed outside 0-4: a finding for section 7 (it changes no number on the
    page, but the script cannot be rerun on that seed). Probable cause, to check: with the log-scaled response, three
    reversed sources at a very large dose do not always lower the module's mean (the other members' propagated fields
    can carry the planted sign), so the value is not monotone in the dose.
    Probe changed: where calibrated_dose refuses a pattern, the pattern is redrawn from the same stream and the redraw
    counted (with no refusal the relievers are the script's own); one JSON per world under `world_probe_runs/`, written
    as each world ends, a finished world not rerun. Restarted in the background for seeds 0-9.
    Next: while it runs, write the report's sections that rest on the page and probe 1.
15. Report: section 1.1 to 1.4 written (the arms, the negative control, the mean-link arm) from the page and probe 1.
    Section 0 is a placeholder until the end. Probe 2: 4 of 20 worlds done (about 420 s a world under load).
    Next: section 1.5 and sections 2 to 4 need probe 2's tables.
16. Probe 2 finished for seeds 0-9, both couplings (20 worlds; `world_probe_runs/` and `world_probe.json`). Probe 3
    run: `probe_tables.txt`. Main numbers (seeds 0-9 unless said; sd over worlds in the file):
    - check against the page: 260 rank lists of seeds 0-4 compared, 0 differ;
    - calibrated_dose refused a pattern at seed 5 kappa 1 (one_module_each) and seed 8 kappa 4 (the control): the
      script as built stops on those worlds;
    - new seeds 5-9, primary reading: grown 1.80 (kappa 1) and 1.70 (kappa 4), true modules 1.00 and 1.02, control
      4.28-5.15, no control world at p <= 0.05; mean_link still worse (grown 2.42, 2.70; true modules 1.12, 2.12);
    - doses: matched dose median 0.0039 (kappa 1), 0.00052 (kappa 4) against a training source's 1; largest |x| of a
      reliever 0.40 / 0.07 against 5.1 for a training perturbation;
    - fitted own drive in the true-module head: kappa 1 median -3.01 (range -4.47 to -0.22); kappa 4 median -1.08
      (range -2.89 to -0.003), 20% weaker than -0.5;
    - control planted drives: kappa 1 from -9.1 to -1.3; kappa 4 from -5.35 to +3.19 (intended -2.944 on each);
    - broken derivations: sign_flipped 8.0/8.0/7.1; sign_ignored 1.00/1.00/1.59 (kappa 1) and 1.01/1.06/1.66
      (kappa 4), i.e. in the grown arm BETTER than the sign-reading derivation (1.93, 1.84); links permuted 4.3-4.6;
      every broken derivation at chance on the control;
    - inducers: 8.0 / 8.0 / 7.1 (exactly 9 minus the reliever rank: the derivation is antisymmetric in the drive);
    - doses x10 to x1000 and unit size: the planted truth's own rank rises to 1.09-1.94; Spearman with truth in the
      planted arm stays 0.82-0.90 for activation_fall and falls to 0.65-0.84 for joint/logit and 0.40-0.71 for
      mean_link/logit; random factor 0.01-100: planted arm own rank joint/fall 1.25, joint/logit 1.5-1.6,
      mean_link/fall 2.4, mean_link/logit 2.9;
    - constructs with a symptom dropped or a foreign one added: joint still ahead of mean_link on the fitted heads;
    - upstream relievers: refused in 4 of 20 worlds (one module each); in the other 16, true modules 1.02 / 1.08,
      grown 2.05 / 2.01;
    - the no-module baseline: 1.56 / 1.55 on the positive set against the grown arm's 1.93 / 1.84; control 4.7;
    - joint concentrates the weight: top module's share median 0.95-0.97 (true modules), 0.73-0.78 (grown);
      mean_link 0.35 and 0.19-0.20.
17. Probe 4 written and started: `refused_pattern.py` (the refused pattern's dose response; is the planted value
    monotone in the dose). Next: write section 1.5 and section 2.
18. Probe 4 run: `refused_pattern.txt`. At seed 5, kappa 1, module 0's first pattern has a planted value that falls
    to -0.895 at dose 1 and then rises to +1.65 at dose 1e6 (12 of 26 half-decade steps rise); the target -0.151 is
    crossed twice, near dose 0.005 and near dose 100. So a valid dose exists and calibrated_dose refuses only because
    its guard looks at the value at the largest dose (script line 249-250) and assumes the value is monotone in the
    dose. At seeds 0 (both couplings) all eight patterns are monotone.
19. Report: section 1.5 (what the probe adds: new seeds, broken derivations, inducers, fitted drives, Spearman, the
    no-module baseline) and 1.6 (shown / not shown) written. Next: section 2 (are the worlds a fair test).
20. Read `mean_and_spread` (experiments/run_planted_head_checks.py line 650-652): the page's "(sd over worlds)" is the
    population sd (np.std, ddof 0) of five worlds. Located the lines for the faults section: calibrated_dose 243-255
    (docstring's "the value falls from 0 as t grows" at 246, the guard at 249-250), one_module_relievers 258,
    every_module_relievers 271-274 ("so every reliever opposes every module equally"), script docstring 39-42, page
    text built at line 599 ("in which no differentiation exists").
21. Report: section 2 written (2.1 to 2.10, fairness). Next: section 3 (the three design choices), 4 (faults),
    5 (recommendations), then section 0.
22. Report: section 3 written (3.1 weighting, 3.2 opposition unit, 3.3 dose, 3.4 whether a varied run is needed). Next: section 4 (faults), 5 (recommendations), section 0, then a pass over cross-references and numbers.
23. Report: section 4 (faults and labels: five items, none changes a number on the page) and section 5 (recommendations) written. Next: fix the cross-references and three numbers in sections 1.2, 1.3, 1.5 and 1.6 (noted while checking against the tables), then write section 0.
24. Report: section 0 (short answers) written; cross-references and the numbers noted at step 23 corrected (158 of
    160, the grown head's negative scales as averages, the share of classes ranked first); the opening's probe list
    completed (the probe's one departure from the script, probe 4). `world_probe_runs/` removed (its content is
    `world_probe.json`). The pass is complete; committed locally, not pushed, not registered.
