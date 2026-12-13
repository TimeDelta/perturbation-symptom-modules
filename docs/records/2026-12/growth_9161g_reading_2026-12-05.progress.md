# Progress log: reading of the ratio rule's arm (9.161 (g) follow-up), 5 December 2026

Pass on Fable (claude-fable-5-2), in worktree `agent-a8979f447751c4f0a`, started from `eb5e5bc8`.
Record: `growth_9161g_reading_2026-12-05.md`. Appended to after every reading or probe.

## Step 0 (start)
- Worktree clean at `eb5e5bc8`. Next: read row 9.161 whole, 9.158 (8)-(12), the build log.

## Step 1 (read: decision rows, build log, the 4 December reading, the page's head and decisions tables)
- Read row 9.161 whole (7,101 characters, by Python), 9.158 (8) to (12), the build log
  `docs/drafts/growth_9161g_arm_build.progress.md`, `growth_reading_2026-12-04.md` whole, and the page
  `docs/generated/planted_growth_check.md` lines 1-58 and 587-730 (stamp: 2026-12-05 at `70521085`).
- First observations from the page's "World 1: the rule's decisions" tables (to be checked on the JSON):
  - On the worlds, test `limit` at 1.25 decides exactly as `remove_to_limit` at 1.25 in all 36 cells (never falls
    back). Test `no_decrease` falls back to n / R_0 in every world at c = 0.9 (floor's column count 4.6 to 5.2).
  - On the bootstrap resamples R_0 is about 2 at c = 0 (1.58 to 2.68) and every `n_over_ratio` rule falls back in
    15 of 15 resamples in every cell, c = 0 included; `remove_to_limit` removes 12 in 15 of 15. A resample drawn with
    replacement is itself a near-copy world. So the resample-agreement columns of the rule's arms measure the
    fallback, not the removal.
- Next: the JSON's structure, then compact tables per family from the JSON.

## Step 2 (tables from the page's JSON; script and output saved)
- Wrote `growth_9161g_reading_2026-12-05_json_tables.py`, output `growth_9161g_reading_2026-12-05_json_tables.txt`
  (the page's JSON at `70521085`, aggregated; nothing run). What it shows (recovered of 8, `local_peaks`, mean over
  the worlds of a family):
  - World 1 (36 worlds a column correlation c): floor alone 6.08 / 2.11 / 0.83 at c 0 / 0.5 / 0.9; adopted (g)
    (`remove_to_limit` 1.25) 6.08 / 6.25 / 6.22; joined (`n_over_ratio`, `limit`, 1.25) 6.08 / 6.25 / 6.22, the same
    as (g) in 108 of 108 worlds (it never falls back on a World 1 world); joined with `no_decrease` 6.08 / 6.25 /
    0.03: at c 0.9 R rises at the first removal in 36 of 36 worlds, so that test falls back to n / R_0 (about 5
    columns) and recovers nothing.
  - Resamples: every bootstrap resample of World 1 has R_0 of 1.58 or more (mean 2.02 at c 0), so every
    `n_over_ratio` rule falls back in 540 of 540 resamples and (g) removes 12 in 540 of 540. Resample agreement
    (modules / planted) at c 0: joined 0.71 / 0.71, (g) 0.28 / 0.41, floor alone 0.49 / 0.73.
  - Near-copy worlds (27 a c): c 0: floor alone 6.15 (precision 0.80, 23.7 false modules of two or more), (g) 2.96
    (0.75, 32.7), joined 5.19 (0.97, 0.1), distinct columns alone 5.22 (0.97, 0.1). c 0.5: 1.07, 3.33, 2.33, (2.63).
    c 0.9: 0.11, 4.26, 0.00, (1.04). The joined rule falls back in 81 of 81; with shared factors as well (c > 0) its
    n / R_0 is 0.02 to 0.5 of the distinct columns and it recovers little or nothing.
  - World 2 (18 worlds): R_0 is 0.00 to 0.02, every rule is within the threshold in 18 of 18 worlds and 90 of 90
    resamples, so every rule's modules are the floor-alone modules and the AUROC is identical (0.720); only the
    random-group control differs (its own stream). World 2 does not exercise the rule.
  - Thresholds: 1.15 and 1.25 decide differently in 7 of 108 World 1 worlds (five at n 30, where 1.25 stops at 4),
    recovered differs in 2 of them (1 against 3, 3 against 2); no world in any family has R_0 between 1.03 and 1.58.
- Open points a probe could settle: (1) n / R_0 alone in every family (the page has it only where a rule falls
  back); (2) the reading of the row the page lists as not run (keep what removal lowered, then n over the residual's
  R) on the mixed worlds, where the joined rule fails; (3) copies that are not exact; (4) why R is near 0 in World 2
  and whether the rule could see near-copy perturbations there.
- Next: commit, then write the probe.

## Step 3 (probe written and launched; record's header and section 1 written)
- Probe `growth_9161g_reading_2026-12-05_probe.py`, committed at `587d0c29` before its run so its stamp names a
  commit that holds it. Rules: floor alone, adopted (g) and joined regrown (checked against the page world by
  world), `n_over_r_alone`, and `composed` (this pass's wording of the reading of the row the page lists as not run:
  remove the fewest components that bring R within a factor 1.25 of the lowest R any removal up to 12 reaches; the
  floor's columns n if that R is at most 1.25, else (n - k) / R_k). Worlds: World 1 (108, with the page's own
  resamples), near-copy (81), class-correlated columns (162: blocks of 4 at rho 0.5, 0.7, 0.9, c 0 and 0.5, this
  pass's construction), World 2 (18: zero share, R against a permuted reference, R on the scaled response, R and
  growth with every column repeated 4 times). `local_peaks` only. 369 jobs on 4 workers.
- A try on five worlds before the launch (scratchpad, not saved as results): near-copy c 0.5, noise 1, n 300, seed
  0: composed removes 5 then uses 68.4 columns and recovers 7 of 8 (joined 1, (g) 5 with 35 false modules); World 2
  kappa 4 P 300 seed 0: median squared cosine 1.6e-8, R_0 1.1e-5, 0.19 against a permuted reference, zero share 0.53.
- The machine is at a load of 13 on 4 CPUs from other sessions; 50 of 369 jobs after 414 s.
- Wrote the record's header and section 1 (the page's comparison by family). Next: sections 2 to 4 from the page
  while the probe runs, then the probe's section.

## Step 4 (record's sections 2 and 3 written, from the page)
- Section 2 (threshold): no world or resample on the page has R_0 between 1.03 and 1.58, so 1.15 and 1.25 are not
  told apart as the test at R_0; as the stopping value they differ in 7 of 108 World 1 worlds, recovered in 2 (mean
  +0.03 for 1.15 at c 0.5). Residual R at the right count by cell (the page): 1.00 to 1.03 at n <= 100, up to 1.07,
  and 1.12 to 1.16 at noise 0.5, n 1000. R_4 at n 30, c 0.5: 1.111, 1.177, 1.203, 1.204, 1.229, 1.245, 1.262, 1.263,
  1.294. `no_decrease` at 1.15 falls back in one c 0.5 world (seed 1, noise 0.5, n 1000; 20.3 columns; recovers 7
  against 5).
- Section 3 (failures and costs), from the tables file.
- Near-copy worlds' R_k (the page, seed 0, noise 1): at c 0 R rises with every removal (n 100: 4.18 to 7.33); at
  c 0.5 and 0.9 it falls to its lowest at k = 5 (5.00, 5.01 at n 100; 4.31, 4.28 at n 300; 4.17, 4.17 at n 1000) and
  rises after. So the residual's R after five removals is the copies' 4, which is what the `composed` rule reads.
- World 2's R_0 on the page, exact: 1.1e-5 to 0.0217.
- Probe still running (machine loaded). Next: commit; then the probe's output.

## Step 5 (the probe's run: 1,684 s at `587d0c29`; output saved)
- Saved: `growth_9161g_reading_2026-12-05_probe.json` (369 records) and `.txt` (tables). Check against the page:
  floor alone, (g) and joined regrown by the probe differ from the page's arms in 0 of 567 world-arms.
- The probe's numbers (recovered of 8, `local_peaks`, seeds 0 to 2):
  - n over R alone, World 1: 6.08 / 2.89 / 0.03 at c 0 / 0.5 / 0.9 (joined 6.08 / 6.25 / 6.22).
  - `composed`: World 1 the same as joined and (g) in 108 of 108; near-copy c 0 the same as joined in 27 of 27;
    near-copy c 0.5: 5.07 (precision 0.97, 0.3 false modules) against joined 2.33 and (g) 3.33; c 0.9: 5.00 (0.99,
    0.2) against 0.00 and 4.26. Its floor's columns are 0.64 to 0.98 of the distinct columns (means 0.98, 0.84, 0.87).
    On World 1's resamples it removes 4 or 5 and then uses about n / 2 (179 of 180 at c 0.5, 180 of 180 at c 0.9);
    resample agreement modules / planted 0.71 / 0.71, 0.67 / 0.69, 0.70 / 0.70.
  - Class-correlated columns (not copies), c 0: R_0 1.48 / 2.11 / 3.25 at rho 0.5 / 0.7 / 0.9 against the derived
    1.47 / 2.10 / 3.20; removal does not bring R to 1.25 (lowest R_k 1.30 at rho 0.5). Floor alone 7.00 / 7.07 / 6.52
    with 1.3 / 6.0 / 14.5 false modules; (g) 3.07 / 3.96 / 3.74 (removes 12 in 81 of 81); joined = composed 6.81 /
    6.56 / 5.59 with 0.1 false. With c 0.5 as well: floor alone 1.56 / 1.37 / 1.22; (g) 4.11 / 4.78 / 4.56; joined
    3.00 / 2.89 / 2.74; composed 6.59 / 6.22 / 5.52.
  - World 2: zero share of profile entries 0.43 to 0.53; median squared cosine 1.7e-8 to 9.9e-6; R_0 1e-5 to 0.022;
    0.19 to 0.51 against a permuted reference; on the scaled response x 0.014 to 0.78 (0.32 to 0.88 permuted). With
    every column repeated 4 times R_0 is 4e-5 to 0.087, joined and composed are within the threshold in 18 of 18,
    and the floor at 4 P recovers 2.11 against 4.06 (fewer in 15 of 18), precision 0.39 against 0.63 (lower in 18 of
    18), largest module 67 against 21. The permuted reference moves the wrong way under copies (0.008 to 0.43).
- Correction to the record's section 1 owed: n over R alone at c 0.5 is 2.89, not the 1.75 written before the run.
- The `composed` rule was worded after reading the page's R_k on seeds 0 to 2, so its numbers above are on the
  seeds it was shaped on. Added `--fresh` to the probe (seeds 3 to 5, no resamples, no World 2); the rule's code is
  unchanged by the edit. Next: commit, launch the fresh run, write sections 4 and 5.

## Step 6 (sections 4, 5 and 6 written; fresh-seed run launched at `76ca4a39`)
- Section 4: the left-out list item by item, with the probe's World 2 numbers. Section 5: the probe on seeds 0 to 2.
  Section 6: agreement and seven points of disagreement with the 4 December reading.
- Checked on the probe's JSON: the composed rule and the joined rule take different decisions in 135 of 351 worlds,
  all of them the mixed worlds (54 exact-copy worlds at c > 0, 81 class-correlated at c 0.5); the same in all 108
  World 1 worlds and all 108 single-fault copy and class worlds.
- Fresh-seed run (`--fresh`, seeds 3 to 5, 351 worlds, no resamples) running in the background; output will be
  `growth_9161g_reading_2026-12-05_probe_fresh_seeds.json` and `.txt`. Next: its tables into section 5, then the
  recommendation and the owner's questions, then section 0.

## Step 7 (fresh-seed run: 729 s at `76ca4a39`; sections 5.1, 5.2, 7 and 0 written; record complete)
- Saved `growth_9161g_reading_2026-12-05_probe_fresh_seeds.json` (351 records, seeds 3 to 5) and `.txt`.
- Fresh seeds, recovered of 8: World 1 removal / joined / composed 6.39 / 6.14 / 6.28 (the 4 December reading's own
  fresh-seed row); exact copies c 0 / 0.5 / 0.9: joined 5.33 / 2.44 / 0.07, (g) 3.22 / 3.33 / 4.44, composed 5.33 /
  4.63 / 5.15; class-correlated at c 0.5, rho 0.5 / 0.7 / 0.9: joined 2.74 / 2.56 / 2.41, (g) 4.15 / 4.59 / 4.63,
  composed 6.44 / 6.00 / 5.26. Composed against joined over the 135 mixed worlds: more in 101, same in 31, fewer in
  3 (design seeds: fewer in none).
- Section 7: recommendation (run something further first) and nine questions for the owner. Section 0: short
  answers.
- Model: Fable (claude-fable-5-2) from the first step to the last; no fallback, no usage-limit refusal, no
  classifier stop.
- Not done: documents not registered and nothing pushed (as briefed); `every_node` and a head are not in the probe;
  no World 2 arm with a planted shared factor was built; the full test suite was not run (no code or registered
  document changed; the three documentation tests on unregistered documents are expected to fail).
