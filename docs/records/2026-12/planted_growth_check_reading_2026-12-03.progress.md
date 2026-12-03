# Progress log: reading of the planted growth check (9.161), 3 December 2026

Fable pass (model claude-fable-5-2). Worktree `growth-check-9161` at 58e20db. Every number is from synthetic
worlds built by `experiments/run_planted_growth_check.py`; none is a measurement on the v5 graph.

- Step 0. Log opened. Next: read row 9.161, 9.158 (8)-(12), 9.150, the script, the page and the build log.
- Step 1. Read row 9.161, 9.158 (8) to (12) with its "Proposed and not ruled" and "Open" lists, 9.150, the whole of
  `experiments/run_planted_growth_check.py`, the page `docs/generated/planted_growth_check.md` (all 431 lines) and the
  build log. Noted for checking: (i) the page's "matched" counts grown modules, not planted modules recovered, so with
  `every_node` it exceeds 8 (32.3 at kappa 4); recovered planted modules must be counted from `per_planted`. (ii) World
  1's column correlation gives every node, background too, a shared 5-factor component, so background nodes really
  resemble each other. (iii) the participation ratio at c = 0 is far below n (59.6 at noise 0.5, n 1000), so it counts
  the planted structure and the sampling of 600 nodes as column dependence. (iv) in World 2 the random groups for a
  pruned arm are drawn fresh with the kept sizes and are not themselves selected by the labels. (v) the JSON holds
  measures, not the grown modules, so anything on re-flips or similarities needs the worlds rebuilt from their seeds.
  Next: tables from the JSON (`growth_reading_json_tables.py`).
- Step 2. Wrote and ran `docs/records/2026-12/growth_reading_json_tables.py` (reads the JSON only). Showed:
  World 1, c = 0, floor n, local_peaks: recovered (best-match Jaccard >= 0.5) 8.0 of 8 at noise 0.5 and 1 from n = 100
  (7.3 and 3.3 at n = 30); noise 2: 0.0, 0.7, 7.0, 7.0 at n = 30, 100, 300, 1000. c = 0.5 and 0.9, floor n: recovery
  falls to 0 to 1.3 from n = 300 with the largest module at 369 to 581 of 600 nodes. Floor effective_n at c > 0: precision
  0.92 to 1.00 but recall 0.09 to 0.81; recovered 5.7 to 7.7 only at noise 0.5, c = 0.5, n >= 100. At c = 0 the
  effective n is far below n (59.6 at noise 0.5, n 1000; 355 at noise 2), near N n / (N + n) at noise 2 (375).
  Sign agreement is 1.00 in every module of the effective_n arms; below 1 only with the n floor (50 and 51 of 108
  worlds), and falls with the best match's size (0.993 at sizes 2 to 10, 0.875 above 100).
  At noise 0.5, n 1000, c 0, floor n: precision 0.86 and largest module 19, so two planted modules merge through
  their shared node. World 2: recovered at kappa 1 / 2 / 4, local_peaks, n, no pruning: 2.3 and 2.0 / 4.0 and 3.7 /
  6.0 and 6.3 (P 300 and 1000); every_node: 2.7, 2.7 / 5.0, 4.7 / 7.0, 6.7. Grown minus random AUROC without pruning:
  +0.020 (sd 0.022, 14 of 18 worlds) local_peaks n; +0.002 (9 of 18) every_node n; no trend with kappa. With pruning
  +0.08 to +0.12, 18 of 18, at kappa 1 as much as at kappa 4. Grown minus true: -0.04 to -0.07 unpruned at every
  kappa. True modules kept by the pruning: 5 to 8 of 8 at P 300, 8 of 8 at P 1000. Pruning keeps 5.7 to 14.7 of 64 to
  86 (local_peaks) and at kappa 4 with every_node keeps mostly one-node modules (54 of 59, 77 of 79).
  Next: rebuild World 1 worlds from their seeds to measure the similarities the floor has to separate, the re-flips
  and the shared-node merge (`growth_reading_world1_probe.py`).
- Step 3. Wrote `growth_reading_world1_probe.py` (rebuilds the 108 World 1 worlds with the check's own functions;
  measures members' and background nodes' similarity to the true centroid against both floors, counts re-flips with a
  copy of grow_module asserted equal to it, regrows with signs fixed at admission, counts merges through the shared
  node) and launched it on 4 workers; it writes `growth_reading_world1_probe.json` after every world.
  Slow on the worlds with giant modules.
- Step 4. Wrote `growth_reading_world2_probe.py` (chance level of the Jaccard measures from random connected groups of
  the grown sizes; growth on scaled x, on unit-length profiles, with fixed signs; the label form against
  build_world's; the head on the true modules among random groups, at 1000 epochs, and the pruning applied to a pool
  of random groups; link thresholds 0.5, 0.1, 0.01; reach exclusions). One world tried first (seed 0, kappa 4, P 300):
  growth on scaled x recovers 2 of 8 against 7 on raw h (local_peaks; 2 against 8 every_node); grown pruned AUROC
  0.661 against a pruned random pool's 0.662; 74 of 83 grown modules have no link above 0.5; 1000 epochs overfit
  (train loss 0.258, test 0.491, against 0.358 and 0.382 at 300); build_world's form puts activation 0.498 at z = 0;
  no node excluded by reach (smallest reach 31). Launched on all 18 worlds. Next: read both probes'
  outputs when they finish; meanwhile start the report.
- Step 5. Added `extras()` to `growth_reading_json_tables.py` and saved its output as `growth_reading_json_tables.txt`.
  Showed: the 7 best matches of precision 1 with a sign wrong are all at c = 0.9 with the n floor, sizes 2 to 4; at
  c = 0 the sharing pairs grow as one module (best match of 15 or more) in 7 of 12 at noise 0.5, n 1000, floor n, and
  in 0 or 1 of 12 elsewhere, never with the effective-n floor; shared node in both at c = 0, floor n, local_peaks: 0.28,
  0.61, 0.89, 1.00 at n = 30, 100, 300, 1000; World 2: 0.06 to 0.19 in every arm. World 2 one-node modules before
  pruning, seed 0, local_peaks n: 0 at kappa 1, 17 and 24 of 83 and 80 at kappa 4; every_node n: 141 and 274 of 419 and 430.
- Step 6. Wrote `growth_reading_probe_tables.py`. The World 2 probe finished (18 worlds). Showed:
  A. chance level (random connected groups of the grown sizes, 20 draws): local_peaks n, Jaccard grown / chance mean:
  0.38 / 0.30 and 0.37 / 0.26 at kappa 1; 0.49 / 0.28, 0.48 / 0.29 at kappa 2; 0.56 / 0.20, 0.61 / 0.23 at kappa 4;
  recovered grown / chance: 2.3 / 0.7, 2.0 / 0.2; 4.0 / 0.6, 3.7 / 0.6; 6.0 / 0.2, 6.3 / 0.2.
  B. growth on scaled x: recovered 0.0 to 2.0 with mean module sizes 19 to 144 (raw h: 2.0 to 6.3, sizes 3.7 to 19.6);
  unit-length profiles: within about 1 module of raw h; signs fixed at admission: the same recovery in every cell;
  re-flips 14 in 13,026 admissions.
  C. z is within 0.1 sd of 0 on 62% to 82% of rows; build_world's form would give activation 0.43 to 0.50 at z = 0
  and prevalence 0.37 to 0.41 against 0.17.
  D. grown pruned minus a pruned random pool: +0.007 (sd 0.032, grown higher in 9 of 18), against the page's +0.096
  for its unselected random groups; true modules among the random pool minus true alone: -0.008 (sd 0.016); grown
  minus true among the pool: -0.053 (sd 0.020); 1000 epochs at P 300: test loss 0.47 to 0.48 against 0.38 to 0.39 at
  300 epochs; 57 to 76 of 64 to 85 grown modules have no link above 0.5; kept set the same at threshold 0.1 in 16 of
  18 worlds, at 0.01 in 8 of 18.
  E. no node excluded by reach in any world or resample (smallest reach 30).
  Next: the World 1 probe's tables when it finishes; write sections 5 and 6 of the report meanwhile.
- Step 7. Wrote and ran `growth_reading_world2_link_threshold.py` (seeds every_node, floor n; kappa 1 and 4; output
  `growth_reading_world2_link_threshold.txt`). Showed: at kappa 4 the pruning keeps 16 to 23 (P 300) and 32 to 90
  (P 1000) modules of which 12 to 20 and 26 to 89 are one-node modules holding no planted member, and none or one of
  those has a link above 0.5; counting a link above 0.1 or 0.01 changes the kept count by at most 5; charging every
  module its 8 links leaves 4 to 6 and 7 to 14 kept, 0 to 3 and 1 to 13 of them one-node, the recovered count
  unchanged. So the result is not sensitive to 0.5 against 0.1 or 0.01 but to links below the threshold being free.
  At kappa 1 no one-node module is kept at any threshold.
- Step 8. Noticed that the page's planted AUROC differs between P 300 and P 1000 (0.789 against 0.793) although
  second_world's comment says every training size reads the same planted probability. Wrote and ran
  `growth_reading_world2_planted_signs.py` (output `.txt`): the planted signs are the flip on the first P training
  columns, and between P 300 and P 1000 they are the same up to the module's sign in 23 of 72 modules (20 identical,
  3 wholly reversed); 135 of 720 members change sign; 4.4% to 11.9% of test labels differ between the two worlds of a
  seed and kappa (mean 7.4%). Members whose sign changes have a median |cosine| of 0.108 with the centroid of the
  other members at P 1000; the rest 0.275 (q10 0.077). So the planted modules of World 2 hold members that barely
  co-move with them, the "planted sign" of those is not defined by the world, and labels differ across training
  sizes. Section 7. Next: World 1 probe tables (97 of 108 worlds done).
- Step 9. The World 1 probe finished (108 worlds, no error; the copy of grow_module agreed with it wherever asserted);
  tables in `growth_reading_probe_tables.txt`. Showed, at the true centroid: c = 0: the n floor admits 0.00 of the
  adjacent background nodes in every cell and sits just above their largest similarity (0.589 against 0.53 at n 30;
  0.113 against 0.09 at n 1000); it keeps every member from n = 100 at noise 0.5 and 1 and 0.09, 0.51, 0.94, 1.00 of
  them at noise 2. c = 0.5: adjacent background similarity does not fall with n (q90 0.32 to 0.46, max 0.51 to 0.73),
  so the n floor admits 0.01 to 0.03, 0.13 to 0.14, 0.32 to 0.35, 0.56 to 0.63 of them at n = 30, 100, 300, 1000; c =
  0.9: 0.15 to 0.19, 0.40 to 0.42, 0.60 to 0.68, 0.80 to 0.83. The effective-n floor admits none anywhere and keeps
  0.63 to 0.92 of the members at noise 0.5, c 0.5; 0.17 to 0.46 at noise 1, c 0.5; 0.00 to 0.24 elsewhere at c > 0.
  A floor separating a module's members from its adjacent background exists for 7.0 to 8.0 of 8 modules at noise 0.5,
  c 0.5, for 1.7 to 4.7 at noise 1, c 0.5, and for 0 to 4 elsewhere at c > 0. The floor that would just refuse the
  most similar adjacent background node corresponds to n of about 36 to 45 at c 0.5 (n >= 100) and 11 at c 0.9; the
  participation ratio gives 16 to 18 and 6.
  Re-flips, local_peaks: none in 4,614 admissions at c = 0 (n floor) and none anywhere with the effective-n floor;
  with the n floor at c = 0.5 and 0.9, 4,612 of 535,987 and 10,403 of 871,909 admissions, all in the giant modules;
  growing with signs fixed at admission changes no recovered count in any cell and makes the giant modules a little
  smaller (540 to 483 at noise 0.5, n 300, c 0.9). Shared node at c = 0, n floor: 9, 24, 32, 33 of the 36
  sharing modules per n are recovered with the shared node in their match, at n = 30, 100, 300, 1000; pairs grown as one through it: 7 of 12 sides at noise 0.5, n 1000,
  15 of 144 over all c = 0 cells (3 of 144 with the effective-n floor).
  Next: write the report's sections 0 to 7 from the tables.
- Step 10. Wrote the report, sections 0 to 8, each number checked against `growth_reading_json_tables.txt`,
  `growth_reading_probe_tables.txt`, `growth_reading_world2_link_threshold.txt` and
  `growth_reading_world2_planted_signs.txt` as it was written (a dozen ranges corrected on the check). Registered the
  report and this log in `configs/documentation_registry.json` as records. Next: the generators, the documentation
  tests, the full suite, commit and push to `growth-check-9161-wip`.
- Step 11. Ran the five generators; kept `docs/status.md`, `docs/README.md` and `docs/file_index.md` (the two new
  records and the scripts and outputs beside them are counted and listed) and discarded the three pages that changed
  only in their stamp line. `tests/test_documentation_process.py`: 65 passed. Full suite
  (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`): 2615 passed, 51 skipped. Next: commit and
  push to `growth-check-9161-wip`. Nothing in the check's code or page was changed; the faults are in section 7 of
  the report.
