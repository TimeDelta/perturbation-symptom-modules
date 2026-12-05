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

## 2. The threshold (the page)

Three things are called the threshold's job, and the page tests them unequally.

**As the test at R_0 (act or do not act), no value between 1.04 and 1.5 is told from another.** The page's worlds
are bimodal in R_0: 0.98 to 1.03 with independent columns, 2.17 or more with shared factors, 4.01 or more with
copied columns, 1.58 or more on every bootstrap resample of World 1, and 0.00 to 0.02 in World 2. No world or
resample has R_0 between 1.03 and 1.58. So 1.15 and 1.25 take the same first decision in all 207 World 1 and
near-copy worlds, all 18 World 2 worlds and every resample, and the page cannot say where between the two modes the
line belongs. (Derivation, not measured: with exact copies R_0 is close to the sum of the squared numbers of copies
over n; doubling one column in ten gives R_0 = 1.18 and one in five gives 1.33, so 1.25 tolerates up to about one
column in seven being a second copy before the rule acts. Whether that dead band is wanted is a choice.)

**As the value removal stops at, 1.25 and 1.15 differ in 7 of 108 World 1 worlds and it barely shows.** Five are at
n = 30, c = 0.5, where R_4 is 1.18 to 1.245: 1.25 stops at 4 and 1.15 goes on to the true 5. Two are at noise 0.5,
n = 1000, where the residual settles at 1.153 and 1.158 with the right five removed: 1.25 stops at 5 and 1.15 runs on
to 6 and to 10. Recovered counts differ in 2 of the 7 (1 against 3 and 3 against 2 of 8, both at n = 30; mean +0.03
for 1.15 at c = 0.5, 0.00 elsewhere). The two run-ons cost nothing here (8 against 8, 5 against 5), where on the 4
December reading's fresh seeds three run-ons lowered two cells' means from 8.0 to 6.7 and 6.0. The page does not contradict that reading;
it has two run-ons where that had three, and these two happened not to remove a module.

**What bounds the threshold from below depends on the world.** The R that the residual settles at once the shared
factors are out is not 1 everywhere: by cell it is 1.00 to 1.03 at n ≤ 100, up to 1.07 at noise 0.5, n = 300 and
at noise 1, n = 1000, and 1.12 to 1.16 at noise 0.5, n = 1000 (the page; the 4 December reading saw 1.17). Strong
modules over many columns lift the median pair. A threshold has to sit above that level or the rule does not stop,
and how high that level is on real profiles is not known. From above, 1.25 sits between R_4 of 1.245 in one n = 30
world and 1.262 in another, so at n = 30 whether it stops at 4 or 5 is settled by the third decimal; the 4 December
reading found stopping one short at n = 30 harmless, and nothing here says otherwise.

**For the joined rule the threshold's failure is worse than for (g).** Under (g), a threshold below the residual's
level means running on to 12 components. Under the joined rule it means falling back to n / R_0 with the shared
factors charged to the columns, which is the row that recovers 0.03 of 8. The page shows one case: with the
`no_decrease` test at 1.15, seed 1, noise 0.5, n = 1000, c = 0.5 falls back (R_5 to R_8 are 1.158, 1.156, 1.155,
1.168) to 20 columns in place of 1000 (it happens to recover 7 against 5 there; the same fallback at c = 0.9
recovers nothing). With the `limit` test no World 1 world falls back at either threshold.

**So: stable across the worlds run, and not shown to be right.** Between 1.15 and 1.25 the evidence favours 1.25
only by the 4 December reading's three run-ons and by the margin above 1.158; this page adds no world that separates
them by more than 0.03 of a module. The choice does depend on the world in two ways the page shows: the level the
residual settles at rises with module strength and n, and in World 2 R is near zero, where no threshold of this kind
means anything (section 4).

## 3. Where the joined rule fails or costs (the page)

1. **The `no_decrease` test fails outright where the factors are strong.** At c = 0.9 R rises at the first removal in
   36 of 36 worlds (for example 194, 231, 274, 293, 208, then 1.15), because the first components taken out are not
   yet the whole shared subspace. The test reads that as "removal does not help", falls back to n / R_0 of about 5
   columns, and recovers 0.03 of 8 against 6.22 (fewer in 32 of 36 worlds, both seed arms). The 4 December reading
   proposed this guard as untested (its section 1.6, points 1 and 3); **tested, it is the worst arm on the page and
   should not be kept.** The build log had already found R rising at the first removal in the probe's JSON.
2. **Copied columns together with shared factors: 2.33 and 0.00 of 8** (section 1). The fallback's n / R_0 is right
   only when copies are the sole reason R is high.
3. **With copies alone it recovers fewer planted modules than doing nothing at n = 100 and n = 300** (3.22 against
   5.11 and 5.22 against 6.89), and loses overlap: the shared node is in both best matches in 0.46 of pairs against
   0.81 for the floor alone (0.48 for the distinct columns alone), recall 0.66 against 0.88. This is the price of an
   honest column count, not a fault of the rule: the floor alone reaches those modules with a floor four times too
   low, and pays with precision 0.80 and 22 to 25 false modules a world. Which side of that trade the project wants
   is a question for the owner (question 4).
4. **Independent columns: no cost on the worlds** (0 of 36 differ from the floor alone, either seed arm), and on
   their resamples the rule falls back to n / R_0 of about n / 2, which is what a bootstrap resample holds; resample
   agreement of modules rises from 0.49 to 0.71 and of planted modules is 0.71 against 0.73.
5. **World 2's held-out AUROC: no cost and no evidence.** The modules are identical to the floor alone's, so test
   AUROC is 0.720 in every arm (true modules 0.780) under `local_peaks` and 0.720 under `every_node`.
6. **Module counts: no change of note.** World 2: 77.7 modules a world, 73.0 of two or more, in every arm. World 1 at
   c > 0: the joined rule and (g) grow 73 to 74 modules of which 7 to 8 have two or more nodes, against 48 to 64 of
   two or more for the floor alone. Near-copy, c = 0: 6.4 of two or more against 32.6 (floor alone) and 46.1 ((g)).
   The count of single-node modules (about 65 a world) is untouched by any of this.
7. **What the joined rule repairs in (g)**, for the other side of the ledger: with copies alone (g) recovers 2.96
   against the joined rule's 5.19 and grows 32.7 false modules against 0.1; and on every bootstrap resample (g) runs
   to 12 removals (section 1).
