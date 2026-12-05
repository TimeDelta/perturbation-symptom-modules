# Fable pass: reading the ratio rule's arm, the follow-up of decision 9.161 (g)

5 December 2026. Model: Fable (claude-fable-5-2) throughout; no fallback. Worktree `agent-a8979f447751c4f0a`, local
branch `worktree-agent-a8979f447751c4f0a`, started from `main` at `eb5e5bc8`; not pushed, documents not registered.

Read: row 9.161 of `docs/open_decisions.md` whole and 9.158 (8) to (12); the build log
`docs/drafts/growth_9161g_arm_build.progress.md`; the reading that proposed R, removal and n over R,
`docs/records/2026-12/growth_reading_2026-12-04.md`; the page `docs/generated/planted_growth_check.md` and its JSON
(committed at `2043f10f`, measured on 5 December 2026 at `70521085`), its ratio-rule section and its "left out" list;
`experiments/run_planted_growth_check.py` (its docstring, `ratio_sequence`, `ratio_rule_decision`,
`grow_ratio_rule_arms`, `run_first_world`). The check's code, its page, `docs/open_decisions.md` and
`docs/preregistration.md` are not changed by this pass.

**What every number here is measured on.** Synthetic worlds built by `experiments/run_planted_growth_check.py` on a
600-node ring with shortcuts. Nothing is measured on the project's graph (no release, no v5 build) or on the
project's own profiles, which do not exist yet, so nothing here says what the rule does there. Two sources, kept
apart in every table:

- **"the page"**: the page's JSON, measured on 5 December 2026 at `70521085`, seeds 0 to 2; aggregated by
  `growth_9161g_reading_2026-12-05_json_tables.py` (output `.txt`), which runs nothing. The page prints each cell's
  mean over its three seeds; the means over a family's worlds, the standard deviations across those worlds and the
  world-by-world counts below are this pass's arithmetic on the page's JSON.
- **"the probe"**: `growth_9161g_reading_2026-12-05_probe.py` (output `.json` and `.txt`), written and run by this
  pass on 5 December 2026 at `587d0c29` (the check's code there is `70521085`'s, unchanged), `local_peaks` seeds
  only. It imports the check's functions unchanged. Its rules and worlds are this pass's own and are in no arm of the
  check.

**This pass recommends and does not rule.** A sentence that goes beyond a number is marked as inference.

Terms as in the 4 December reading. A planted module is **recovered** when its best-matching grown module has a
Jaccard index of at least 0.5 with it (at most 8). The **floor** is 9.158 (10)'s s² ≥ 1 − N^(−2/n). **R** is the
median over pairs of candidate nodes of the squared cosine of their profiles divided by the median that independent
Gaussian profiles of n columns would give; R_k is R after k principal components of the unit-length profiles are
removed. c is World 1's column correlation, the share of every node's variance lying in 5 factors common to all
columns. A **false module** is a grown module of two or more nodes holding no planted member.

The arms compared, and what the page calls them:

| here | on the page | what it does |
|---|---|---|
| floor alone | `centroid`, floor `n` | 9.158 (8) to (10) as ruled, nothing else |
| removal alone, the adopted (g) | `remove_to_limit, threshold 1.25` | removes components until R ≤ 1.25, floor at n; where 12 removals do not reach 1.25 it has removed 12 |
| the joined rule | `n_over_ratio, test limit, threshold 1.25` | as (g) where removal reaches 1.25 within 12; otherwise removes nothing and puts n / R_0 columns in the floor |
| the joined rule, `no_decrease` | `n_over_ratio, test no_decrease, ...` | also falls back at the first removal that does not lower R |
| n over R alone | not an arm of the page | the probe's `n_over_r_alone`: never removes; n / R_0 columns in the floor when R_0 > 1.25 |

## 1. Does the joined rule recover planted modules? (the page)

Mean recovered of 8 over the worlds of a family (standard deviation across those worlds), then precision and, where
it matters, false modules a world. `local_peaks` seeds; `every_node` gives the same order in every row and is in the
tables file.

| family (worlds) | floor alone | removal alone, (g) | the joined rule | the joined rule, `no_decrease` | reference |
|---|---|---|---|---|---|
| World 1, c = 0 (36) | 6.08 (2.95), 0.96 | 6.08 (2.95), 0.96 | 6.08 (2.95), 0.96 | 6.08 (2.95), 0.96 | |
| World 1, c = 0.5 (36) | 2.11 (2.70), 0.45 | 6.25 (2.82), 0.96 | 6.25 (2.82), 0.96 | 6.25 (2.82), 0.96 | |
| World 1, c = 0.9 (36) | 0.83 (1.87), 0.23 | 6.22 (2.89), 0.94 | 6.22 (2.89), 0.94 | **0.03 (0.17)**, 0.97 | |
| near-copy, c = 0 (27) | 6.15 (1.85), 0.80, 23.7 false | **2.96 (2.28)**, 0.75, 32.7 false | 5.19 (3.33), 0.97, 0.1 false | 5.19 (3.33) | distinct columns alone: 5.22 (3.29), 0.97, 0.1 false |
| near-copy, c = 0.5 (27) | 1.07 (1.71), 0.20 | 3.33 (1.75), 0.68, 33.0 false | **2.33 (2.90)**, 0.99, 0.1 false | 2.33 (2.90) | |
| near-copy, c = 0.9 (27) | 0.11 (0.32), 0.07 | 4.26 (1.95), 0.68, 32.1 false | **0.00 (0.00)**, 1.00 | 0.00 (0.00) | |
| World 2 (18) | 4.06 (1.98) | 4.06 (1.98) | 4.06 (1.98) | 4.06 (1.98) | test AUROC 0.720 in every arm; true modules 0.780 |

The spread across worlds is large in every row (about 3 of 8) because the grid runs from worlds where nothing can be
recovered (noise 2, n 30: 0 of 8 in every arm) to worlds where everything is; the comparisons below are therefore
made world by world.

What the page shows, family by family:

- **World 1, independent columns (c = 0).** R_0 is 0.98 to 1.03 in all 36 worlds, every rule is within its threshold
  and removes nothing, and every arm is the floor alone, world for world (0 of 36 differ). The joined rule costs
  nothing here.
- **World 1, shared factors (c = 0.5 and 0.9).** The joined rule never falls back: it removes 4 or 5 components at
  c = 0.5 (4 in 6 worlds, all at n = 30) and 5 in 36 of 36 at c = 0.9, and is the adopted (g) in **108 of 108 worlds**
  (0 differ, both seed arms). Against the floor alone it recovers +4.14 and +5.39 modules (more in 28 and 30 of 36,
  fewer in 3 and 1). So in the family (g) was adopted on, the page reproduces (g) on the design seeds with the check's
  own code (the 4 December reading: 6.08 / 6.25 / 6.22 on seeds 0 to 2) and adds `every_node` (6.39 / 6.44 / 6.39),
  and the second half of the joined rule is never exercised.
- **Near-copy columns alone (c = 0).** R_0 is 4.01 to 4.22 and n / R_0 is 0.95 to 1.00 of the distinct columns. The
  joined rule falls back in 27 of 27 worlds and grows what the distinct columns alone grow (the same recovered count
  in 26 of 27, one fewer in 1). Removal alone runs to 12 components in 27 of 27 and loses half the modules while
  growing 33 false ones: against the floor alone it recovers fewer in 23 of 27. **Against the floor alone the joined
  rule recovers fewer on average (−0.96; more in 10, fewer in 12 of 27)**: fewer at n = 100 (3.22 against 5.11) and
  n = 300 (5.22 against 6.89), more at n = 1000 (7.11 against 6.44). What it buys is precision 0.97 against 0.80 and
  0.1 against 23.7 false modules a world. This is the 4 December reading's result on 27 worlds in place of 3, and it
  is not a gain in recovered modules: the floor at n is too low by the factor of 4, and a floor that is too low
  recovers weak modules together with false ones (section 3).
- **Near-copy columns with shared factors (c = 0.5 and 0.9).** No arm on the page works. The joined rule falls back in
  54 of 54 worlds, and its n / R_0 then charges the shared factors to the column count: 0.07 to 0.51 of the distinct
  columns at c = 0.5 and 0.02 to 0.19 at c = 0.9, so the floor is far too high and it recovers 2.33 and 0.00 of 8.
  Removal alone recovers more (3.33 and 4.26; the joined rule recovers fewer in 16 and 26 of 27) but with precision
  0.68 and 32 to 33 false modules a world. **The joined rule handles each fault and not the two together.**
- **World 2.** R_0 is 0.00 to 0.02 in all 18 worlds and all 90 resamples. Every rule is within its threshold, removes
  nothing, and grows the floor-alone modules; recovered counts and test AUROC are identical in 18 of 18 worlds (the
  rule's random-group control comes from its own stream: grown minus random is +0.023 against +0.020 for the same
  grown modules). **World 2 does not test the rule; it only shows the rule staying silent** (section 4 says why that
  is not reassuring).

**n over R alone** is on the page only where a rule falls back: the near-copy rows above, and the `no_decrease` rule
at c = 0.9, where it recovers 0.03 of 8. The probe runs it everywhere (section 5): 6.08 / 1.75 / 0.03 in World 1.
It is the right correction for copies and the wrong one for shared factors.

**The resamples, where the joined rule and (g) do differ in World 1.** A bootstrap resample of the columns holds
repeated columns, so it is a near-copy world: R_0 is 1.58 to 2.68 (mean 2.02) on the resamples at c = 0. On all 540
World 1 resamples every `n_over_ratio` rule falls back and (g) removes 12. So:

| resample agreement, modules / planted, `local_peaks` (the page) | c = 0 | c = 0.5 | c = 0.9 |
|---|---|---|---|
| floor alone | 0.49 / 0.73 | 0.54 / 0.50 | 0.65 / 0.53 |
| removal alone, (g) | 0.28 / 0.41 | 0.35 / 0.49 | 0.38 / 0.56 |
| the joined rule | 0.71 / 0.71 | 0.72 / 0.70 | 0.79 / 0.80 |

Two readings follow, both inference from these counts. First, **the adopted (g) as it stands cannot be used inside a
bootstrap of the columns**: on every resample it runs to its limit and removes 12 components, at c = 0 as well, where
it removes none on the world itself. Any stability check by resampling perturbations (9.158 (12) leaves the form of
that check open) would measure this artefact. Second, the joined rule's agreement at c > 0 is the agreement of its
fallback, n / R_0 with the shared factors charged to the columns, which recovers little (1.75 and 0.03 on the worlds
themselves in the probe); it is agreement among mostly empty answers, and says nothing about the stability of
modules grown on a residual, which the 4 December reading asked for and which is still not measured on the page.
