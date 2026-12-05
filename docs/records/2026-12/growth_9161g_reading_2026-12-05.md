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

## 0. Short answers

1. **Does the joined rule recover planted modules?** Where one fault is present, yes, and no better than its halves:
   with shared factors it is the adopted (g) in 108 of 108 World 1 worlds (6.08 / 6.25 / 6.22 of 8 at c = 0 / 0.5 /
   0.9 against 6.08 / 2.11 / 0.83 for the floor alone); with copied columns alone it falls back in 27 of 27 worlds
   and grows what the distinct columns alone grow (5.19 against 5.22; removal alone 2.96). Where both faults are
   present it fails: 2.33 and 0.00 of 8. In World 2 it never acts (R_0 is 0.00 to 0.02) and every arm is the floor
   alone, AUROC included (the page).
2. **The threshold.** 1.15 and 1.25 are barely told apart (they differ in 7 of 108 World 1 worlds, by 0.03 of a
   module), and neither is tested as the line between acting and not acting, because no world or resample on the
   page has R_0 between 1.03 and 1.58. The choice is stable across the worlds run and depends on the world in two
   ways: the level R settles at after removal rises with module strength and n (up to 1.16), and in World 2 R is
   near zero.
3. **Failures and costs.** The `no_decrease` test recovers 0.03 of 8 at c = 0.9 and should be dropped. Both faults
   together defeat the rule. With copies alone it recovers fewer planted modules than the uncorrected floor (−0.96)
   and buys precision (0.97 against 0.80) and the loss of 23.7 false modules a world. Independent columns, World 2's
   AUROC and the module counts are untouched. Separately, the adopted (g) as it stands halves recovery wherever R is
   high for a reason other than shared factors, bootstrap resamples included.
4. **What it rests on.** Synthetic worlds of one Gaussian kind on the design seeds. The propagation world does not
   exercise it, and the probe shows why that matters: there R's reference fails, copied columns halve recovery
   (2.11 against 4.06) and the rule does not see them. Centroid admission only; exact copies only on the page (the
   probe's class-correlated columns behave as copies do); the other reading of the row not run on the page (the
   probe ran it: it repairs the mixed case, 4.63 to 6.59 of 8 where the joined rule gets 0.00 to 3.00, on design and
   fresh seeds).
5. **Recommendation.** Run something further first: World 2 with the faults planted and a reference for R that fits
   propagation profiles; the composed reading as an arm; R on the project's profiles. Settle now, if wished: drop
   `no_decrease`, keep 1.25. Do not adopt the joined rule as built as "the rule doing both"; if (g) must be run in
   the meantime, the joined rule with `limit` and 1.25 is the safer of the two the page holds. Nine questions for
   the owner are in section 7.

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
at c = 0.9, where it recovers 0.03 of 8. The probe runs it everywhere (section 5): 6.08 / 2.89 / 0.03 in World 1 at c = 0 / 0.5 / 0.9.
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
fallback, n / R_0 with the shared factors charged to the columns, which recovers little (2.89 and 0.03 on the worlds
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

## 4. What the result rests on, and what it does not show

The page's "left out" list, item by item where it bears on the rule, with what each limit leaves open. Numbers
marked "the probe" are this pass's (section 5 describes the probe).

1. **Synthetic worlds only; R is not measured on the project's own profiles, which do not exist yet.** This leaves
   open whether the rule would ever act on real profiles, and the probe makes the gap wider than the 4 December
   reading took it to be. That reading expected R on the real profiles to say which fault they have. But R's
   reference is independent Gaussian entries, and in World 2, the one family whose profiles come from propagation as
   the project's will, R_0 is 0.00001 to 0.022 (the page and the probe): the median pair of nodes is about fifty
   to a hundred thousand times less alike than the reference says unrelated nodes should be. The probe measured why,
   as far as three numbers go: 0.43 to 0.53 of the profile entries are exactly zero (the reach rule); the entries
   are heavy-tailed (on the scaled response x that the head reads, R_0 is 0.014 to 0.78); and unrelated nodes share
   fewer perturbations than chance (against a reference made by permuting each node's own entries across the columns,
   R is 0.19 to 0.51). R also falls as the coupling rises (kappa 4: 0.00001 to 0.00035). So an R far below 1 on the
   project's profiles would not mean their columns are independent; it would mean the reference does not describe
   them. **What R is measured against on propagation profiles has to be settled before any rule keyed to R is
   relied on there**, and it is tied to an item 9.158 still lists as open, which representation of the response
   forms a profile.
2. **World 2 has no near-copy perturbations.** Left open: whether the rule sees copies where R starts near zero. The
   probe repeated every World 2 training column four times. R_0 becomes 0.00004 to 0.087, the joined rule (and the
   probe's composed rule) is within its threshold in 18 of 18 worlds and does nothing, and the floor at n = 4 P does
   real harm: 2.11 of 8 recovered against 4.06 on the distinct columns (fewer in 15 of 18, more in none), precision
   0.39 against 0.63 (lower in 18 of 18), largest module 67 against 21. **In the propagation world the fault the
   follow-up is about is present and costly, and the rule is blind to it.** A reference taken from the profiles
   themselves does not rescue it as tried: the permuted-reference ratio falls under copies (0.008 to 0.43) where it
   should rise fourfold. No arm of the page and no rule in the probe handles this case.
3. **Exact copies, not copies that carry noise of their own.** Left open: whether n / R counts columns rightly when
   columns are correlated without being identical, as the responses to compounds of one class would be. The probe's
   class-correlated worlds (blocks of 4, correlation rho with the block's first column) say it does where the columns
   are otherwise independent: R_0 is 1.48, 2.11 and 3.25 at rho 0.5, 0.7 and 0.9 against the derived 1.47, 2.10 and
   3.20, removal does not bring it to 1.25, and the fallback recovers 6.81, 6.56 and 5.59 with 0.1 false modules
   against the floor alone's 7.00, 7.07 and 6.52 with 1.3, 6.0 and 14.5 (section 5). Still open: classes of unequal
   size; copies in World 2; and compounds of one class that also move the same nodes, where the column correlation
   and the node structure are one fact and not two.
4. **Centroid admission only; `min_to_members` is not run with the rule.** 9.161 (i) keeps min-to-members as an arm
   until one admission rule is chosen before the held-out evaluation. Removal changes the similarity every admission
   rule reads and n / R changes the floor both use, and the 4 December reading found min-to-members growing 41 to 52
   small false modules a world under shared factors. Left open: if the one option chosen under (i) is
   min-to-members, the correction has never been run with it.
5. **No pruning.** 9.161 (h) dropped it, so this is the design and not a gap. What it leaves is the count: every arm
   hands the head what growth leaves, 78 modules a world in World 2 under `local_peaks` and 255 under `every_node`,
   about 65 single nodes a world in World 1, and the rule changes none of that.
6. **"Keeping the components whose removal lowered R before the rule falls back, with the floor at n over the
   residual's R, is not run."** This is the other reading of the row's words, and it is the one the page's own
   failure asks for. With copies and shared factors together R falls under removal to the copies' level and stops
   there (the page, seed 0, noise 1, n = 300, c = 0.5: 17.2, 15.3, 12.7, 9.6, 7.1, then 4.31, 4.36, ...; with copies
   alone it never falls: 4.04, 4.09, ... 4.58). The probe ran it (section 5).
7. **Modules are formed once from fixed profiles.** Under 9.158 (1) the profiles are a moving average and modules are
   re-formed each epoch, so the rule's decision (how many components, which column count) is taken again each epoch.
   Left open: whether that decision is steady from epoch to epoch or flips between branches near a threshold, which
   would move every module at once. Nothing on the page bears on it.
8. **One column per perturbation, not 9.158 (5)'s weighted columns.** Under (5) a compound's columns are the states
   behind its winning symptom logits, weighted so that the compound counts once in total, and (10) records that n is
   then the number of columns. Several states of one compound are near-copy columns by construction (inference; not
   run), so the fault the follow-up addresses is expected in the design and not only possible, once 37f's encoder
   gives a compound more than one column. R as built is unweighted; how the weights enter R and n is not defined.
9. **The resamples.** Drawn with replacement, they hold repeated columns (R_0 about 2), so on the page they test the
   rules' behaviour on copies and not the stability of the modules (section 1). Left open: 9.158 (12)'s stability
   test needs a resampling that the correction does not read as a fault, or a correction that handles it.
10. **Seeds 0 to 2, five shared factors of equal strength, largest removal 12.** The page's worlds are the seeds on
    which 1.25 was set (the 4 December reading tested removal alone on seeds 3 to 5; the page has no fresh seeds).
    Every World 1 world has exactly five factors, all strong enough for R to drop from 4 or more to about 1 at the
    fifth. Left open: more factors than the largest removal, where the joined rule would fall back to n / R_0 with
    the factors charged to the columns (the row that recovers 0.03); and weak or unequal factors, whose removal
    lowers R gradually and gives the threshold a real decision to take.

## 5. The probe: n over R alone, the other reading of the row, and columns that are not exact copies

Everything in this section is the probe's (measured on 5 December 2026 at `587d0c29`, seeds 0 to 2, and at
`76ca4a39`, seeds 3 to 5; the check's code is `70521085`'s at both), `local_peaks` seeds, centroid admission, one
growth per world. The probe regrows the floor alone, (g) and the joined rule and gets the page's arms in every world
(recovered, modules, largest module and false modules equal in 567 of 567 world-arms), so its other rules differ from
the page's only in the decision taken.

Two rules are added:

- **n over R alone** (`n_over_r_alone`): never removes; the floor's column count is n / R_0 when R_0 is above 1.25.
- **The composed rule** (`composed`), this pass's wording of the reading the page lists as not run, with the one
  threshold T = 1.25 used twice. Within T at R_0, nothing is done. Otherwise the fewest components k are removed
  that bring R_k within a factor T of the lowest R any removal up to 12 reaches; then the floor's column count is n
  if R_k is at most T, and (n − k) / R_k if it is not. Where removal reaches about 1 this is (g); where removal
  lowers nothing, k is 0 and it is n / R_0; where removal lowers R to a level above T, both are applied. **How it was
  set, so the test can be read for what it is:** it was worded after this pass had read the page's R_k on seeds 0 to
  2 and before any growth under it was run; nothing in it was changed after its first run. Seeds 3 to 5 were built
  afterwards.

One kind of world is added, **class-correlated columns**: World 1 with its n columns in blocks of 4, each column
after a block's first replaced by rho times the first plus √(1 − rho²) times itself. No column is a copy; a pair of
unrelated nodes then sees n / (1 + 1.5 rho² + 1.5 rho⁴) independent columns (derivation: n² over the sum of the
squared column correlations).

Mean recovered of 8, precision, false modules a world; seeds 0 to 2; 36 worlds a row in World 1 and 27 elsewhere:

| family | floor alone | removal alone, (g) | the joined rule | n over R alone | the composed rule |
|---|---|---|---|---|---|
| World 1, c = 0 | 6.08, 0.96, 0.1 | 6.08, 0.96, 0.1 | 6.08, 0.96, 0.1 | 6.08, 0.96, 0.1 | 6.08, 0.96, 0.1 |
| World 1, c = 0.5 | 2.11, 0.45, 14.5 | 6.25, 0.96, 0.4 | 6.25, 0.96, 0.4 | 2.89, 0.97, 0.1 | 6.25, 0.96, 0.4 |
| World 1, c = 0.9 | 0.83, 0.23, 13.4 | 6.22, 0.94, 0.2 | 6.22, 0.94, 0.2 | 0.03, 0.97, 0.0 | 6.22, 0.94, 0.2 |
| exact copies, c = 0 | 6.15, 0.80, 23.7 | 2.96, 0.75, 32.7 | 5.19, 0.97, 0.1 | 5.19, 0.97, 0.1 | 5.19, 0.97, 0.1 |
| exact copies, c = 0.5 | 1.07, 0.20, 14.4 | 3.33, 0.68, 33.0 | 2.33, 0.99, 0.1 | 2.33, 0.99, 0.1 | **5.07, 0.97, 0.3** |
| exact copies, c = 0.9 | 0.11, 0.07, 3.7 | 4.26, 0.68, 32.1 | 0.00, 1.00, 0.0 | 0.00, 1.00, 0.0 | **5.00, 0.99, 0.2** |
| class-correlated, rho 0.5, c = 0 | 7.00, 0.96, 1.3 | **3.07**, 0.96, 1.2 | 6.81, 0.98, 0.1 | 6.81, 0.98, 0.1 | 6.81, 0.98, 0.1 |
| class-correlated, rho 0.7, c = 0 | 7.07, 0.94, 6.0 | **3.96**, 0.94, 6.6 | 6.56, 0.99, 0.1 | 6.56, 0.99, 0.1 | 6.56, 0.99, 0.1 |
| class-correlated, rho 0.9, c = 0 | 6.52, 0.86, 14.5 | **3.74**, 0.85, 22.2 | 5.59, 0.98, 0.1 | 5.59, 0.98, 0.1 | 5.59, 0.98, 0.1 |
| class-correlated, rho 0.5, c = 0.5 | 1.56, 0.28, 15.0 | 4.11, 0.91, 1.5 | 3.00, 0.97, 0.0 | 3.00, 0.97, 0.0 | **6.59, 0.97, 0.1** |
| class-correlated, rho 0.7, c = 0.5 | 1.37, 0.27, 15.4 | 4.78, 0.87, 6.8 | 2.89, 0.97, 0.0 | 2.89, 0.97, 0.0 | **6.22, 0.98, 0.1** |
| class-correlated, rho 0.9, c = 0.5 | 1.22, 0.24, 14.8 | 4.56, 0.78, 22.7 | 2.74, 0.96, 0.0 | 2.74, 0.96, 0.0 | **5.52, 0.98, 0.1** |

What the probe shows on seeds 0 to 2:

- **n over R alone** is the floor alone under independent columns, the right correction under copies or
  class-correlated columns, and the wrong one under shared factors: 2.89 and 0.03 of 8 at c = 0.5 and 0.9 against
  6.25 and 6.22 (fewer than the joined rule in 26 and 32 of 36 worlds). It cures the giant module (largest 5.8 and
  1.5 nodes) by a floor so high that almost nothing joins. This answers the comparison asked for: each half alone
  fails in the other half's family, and the joined rule as built is each half in its own family.
- **Removal alone, the adopted (g), is harmful wherever R is high for a reason other than shared factors**, not
  merely unrepaired there. With columns correlated in blocks and no shared factor at all it removes 12 components in
  81 of 81 worlds and recovers 3.07, 3.96 and 3.74 where doing nothing recovers 7.00, 7.07 and 6.52. At rho 0.5 the
  fault it is reacting to is mild (R_0 1.48; the floor alone grows 1.3 false modules a world) and its reaction costs
  3.9 modules.
- **The composed rule equals the joined rule wherever the joined rule works and repairs the two families where it
  fails.** It takes the same decision as the joined rule in 108 of 108 World 1 worlds and in all 108 single-fault
  copy and class-correlated worlds (27 exact-copy worlds at c = 0 and 81 class-correlated at c = 0). With both faults
  it removes 3 to 5 components and then counts the columns from the residual's R: 5.07 and 5.00 with exact copies
  (the joined rule 2.33 and 0.00; never fewer than the joined rule in any of the 54 worlds, more in 39), which is
  what copies alone allow (5.19 at c = 0), and 6.59, 6.22 and 5.52 with class-correlated columns (the joined rule
  3.00, 2.89, 2.74; more in 62 of 81, fewer in none), which is what class correlation alone allows (6.81, 6.56,
  5.59). Precision is 0.97 to 0.99 and false modules 0.1 to 0.3 a world throughout. Against (g) it recovers more in
  every mixed family (+0.74 to +2.48) without (g)'s 1.5 to 33 false modules.
- **Its column count is close and errs low.** With exact copies it is 0.95 to 1.00 of the distinct columns at c = 0
  and 0.64 to 0.98 (means 0.84 and 0.87) at c = 0.5 and 0.9, the low end at n = 100, where the residual's R after
  five removals is about 5 and not 4. With class-correlated columns at c = 0.5 it is 0.65, 0.46 and 0.28 of n against
  the derived 0.68, 0.48 and 0.31.
- **On the page's own resamples it gives the first measure of modules grown on a residual.** On World 1's resamples
  it removes 4 or 5 components and then uses about n / 2 columns (179 of 180 resamples at c = 0.5, 180 of 180 at
  c = 0.9; none removed at c = 0). Resample agreement, modules / planted: 0.71 / 0.71, 0.67 / 0.69 and 0.70 / 0.70 at
  c = 0, 0.5 and 0.9, level across c, where (g) gives 0.28 to 0.38 / 0.41 to 0.56 and the floor alone 0.49 to 0.65 /
  0.50 to 0.73 (the page).
- **In World 2 it is as silent as the joined rule**, with and without copied columns (section 4, point 2). The
  composed rule answers the mixed case in World 1; it does not answer World 2.

## 6. Where this run agrees and disagrees with the 4 December reading

Agrees:

- The page reproduces that reading's adaptive removal on the design seeds exactly (6.08 / 6.25 / 6.22 of 8 at c = 0 /
  0.5 / 0.9) with the check's own code, and extends it to `every_node` seeds (6.39 / 6.44 / 6.39) with nothing
  changing in direction.
- Its three near-copy worlds hold up as 27: n / R_0 is the distinct column count within 5%, the fallback grows what
  the distinct columns alone grow in 26 of 27 worlds, and removal alone runs to its limit and does harm.
- 1.25 against 1.15: nothing on the page speaks against its preference for 1.25.

Disagrees, or corrects:

1. **"A rule that does both (remove while that lowers R to the threshold; otherwise remove nothing and use n / R in
   the floor) is what the two results point to"** (its section 1.6, point 1; the wording row 9.161 (g) took). Built
   as worded, the rule alternates between the two repairs, and with both faults present it takes the wrong one:
   2.33 and 0.00 of 8. The two results point to applying both in turn, which that reading did not consider and the
   page lists as not run.
2. **"R tells them apart by whether removal brings it down."** True of each fault alone. With both, removal does
   bring R down, from 17 to 4.3, and the rule as built still falls back because 4.3 is not 1.25. What tells the
   faults apart is the level R settles at under removal, not whether it falls.
3. **The guard "stop when removal no longer lowers R", which "covers that case in principle"** (points 1 and 3).
   Tested as the `no_decrease` setting, it is the worst arm on the page (0.03 of 8 at c = 0.9), because under strong
   factors R rises before it falls.
4. **n / R as a repair of recovery.** Its three worlds (noise 1, n = 300) read 8, 7, 7 against the floor alone's 8,
   7, 6, which looks like a small gain. Over 27 worlds the corrected floor recovers fewer planted modules than the
   floor alone (−0.96 on average; fewer in 12, more in 10), and what it repairs is precision (0.97 against 0.80) and
   false modules (0.1 against 23.7). The three worlds were a cell where the cost did not show.
5. **The run it asked for before ruling** ("the adaptive rule as an arm of the check itself (both seed arms, the
   resamples, World 2 with the head)") has now been done, and two of its three parts turn out not to be tests of the
   rule: a bootstrap of the columns is a near-copy world, so the resamples measure the rules on copies; and in World
   2 R is near zero, so the rule never acts and the head reads the floor-alone modules.
6. **"R on the real profiles would say"** which fault they have (point 5). Only if the Gaussian reference describes
   them. In World 2 it does not (section 4, point 1), and there R says nothing even when every column is repeated
   four times.
7. **Removal alone where R is high for another reason.** That reading recorded that removal "does harm" in its three
   near-copy worlds; row 9.161 (g) records only that near-copy columns "are not repaired by removal". The page and
   the probe show the stronger statement holds generally: (g) as adopted halves the recovery of the floor alone under
   exact copies (2.96 against 6.15), under mild class correlation (3.07 against 7.00 at rho 0.5, the probe) and on
   every bootstrap resample.

Not retested here: leaving the floor at n after removal instead of n − k (that reading's section 1.5); the oracle
removal of the true factors; min-to-members.

### 5.1 The same on fresh seeds (the probe, seeds 3 to 5, measured at `76ca4a39`)

These 351 worlds were built after the composed rule was worded and are not on the page. Mean recovered of 8,
precision, false modules a world:

| family | floor alone | removal alone, (g) | the joined rule | n over R alone | the composed rule |
|---|---|---|---|---|---|
| World 1, c = 0 | 6.39, 0.98, 0.2 | 6.39, 0.98, 0.2 | 6.39, 0.98, 0.2 | 6.39, 0.98, 0.2 | 6.39, 0.98, 0.2 |
| World 1, c = 0.5 | 1.89, 0.42, 14.7 | 6.14, 0.98, 0.6 | 6.14, 0.98, 0.6 | 2.69, 0.98, 0.1 | 6.14, 0.98, 0.6 |
| World 1, c = 0.9 | 0.67, 0.22, 13.7 | 6.28, 0.97, 0.2 | 6.28, 0.97, 0.2 | 0.11, 0.97, 0.0 | 6.28, 0.97, 0.2 |
| exact copies, c = 0 | 5.74, 0.79, 22.7 | 3.22, 0.72, 32.5 | 5.33, 0.99, 0.2 | 5.33, 0.99, 0.2 | 5.33, 0.99, 0.2 |
| exact copies, c = 0.5 | 0.59, 0.18, 14.3 | 3.33, 0.67, 33.8 | 2.44, 0.98, 0.1 | 2.44, 0.98, 0.1 | **4.63, 0.99, 0.2** |
| exact copies, c = 0.9 | 0.04, 0.05, 2.3 | 4.44, 0.69, 31.7 | 0.07, 0.97, 0.0 | 0.07, 0.97, 0.0 | **5.15, 0.99, 0.1** |
| class-correlated, rho 0.5, c = 0 | 7.15, 0.97, 1.7 | 3.15, 0.96, 1.6 | 6.81, 0.98, 0.1 | 6.81, 0.98, 0.1 | 6.81, 0.98, 0.1 |
| class-correlated, rho 0.7, c = 0 | 7.07, 0.94, 5.9 | 3.59, 0.95, 6.9 | 6.44, 0.99, 0.1 | 6.44, 0.99, 0.1 | 6.44, 0.99, 0.1 |
| class-correlated, rho 0.9, c = 0 | 6.41, 0.84, 15.4 | 3.85, 0.86, 22.6 | 5.74, 0.99, 0.1 | 5.74, 0.99, 0.1 | 5.74, 0.99, 0.1 |
| class-correlated, rho 0.5, c = 0.5 | 1.37, 0.27, 15.1 | 4.15, 0.91, 1.4 | 2.74, 0.97, 0.2 | 2.74, 0.97, 0.2 | **6.44, 0.98, 0.1** |
| class-correlated, rho 0.7, c = 0.5 | 1.30, 0.24, 15.2 | 4.59, 0.90, 6.8 | 2.56, 0.97, 0.2 | 2.56, 0.97, 0.2 | **6.00, 0.98, 0.1** |
| class-correlated, rho 0.9, c = 0.5 | 0.89, 0.21, 14.6 | 4.63, 0.80, 22.3 | 2.41, 0.97, 0.2 | 2.41, 0.97, 0.2 | **5.26, 0.98, 0.2** |

- Every direction of section 5 holds on the fresh seeds, and the means are within 0.5 of a module of the design
  seeds'. World 1's row for removal (6.39 / 6.14 / 6.28) is the 4 December reading's own fresh-seed row, to the
  digit, from the check's code.
- The composed rule takes the joined rule's decision in all 108 World 1 worlds and all 108 single-fault worlds
  again, and a different one in the 135 mixed worlds. There it recovers more than the joined rule in 101, the same
  in 31 and **fewer in 3** (all three with exact copies at c = 0.5; on the design seeds, fewer in none), by +2.19 to
  +5.07 modules a family. Against (g) it recovers more by +0.63 to +2.30 a family, but not world for world: with
  class-correlated columns at rho 0.9 and c = 0.5 it is more in 14 and fewer in 11 of 27. What separates the two
  there is not the count but what comes with it: (g) recovers its modules at precision 0.80 beside 22.3 false
  modules a world, the composed rule at 0.98 beside 0.2.
- Its column count with exact copies is 0.95 to 1.00 of the distinct columns at c = 0 and 0.63 to 0.97 (means 0.85
  and 0.87) with shared factors as well, as on the design seeds.

### 5.2 What the probe does not show

- `local_peaks` only; no `every_node`, no head, no World 2 in which it acts. Resamples for World 1 on seeds 0 to 2
  only.
- The composed rule is one wording, by the pass that then tested it, and it has two arbitrary parts: the same 1.25
  for "near the lowest R" as for "near 1", and the lowest R taken over at most 12 removals. Neither was varied. With
  more shared factors than the largest removal its "lowest R" would not be the settled level.
- Its worlds are World 1's: five equal factors every node carries, blocks of exactly 4, Gaussian entries. The mixed
  case it repairs is a mixture of the two faults this check already knew how to plant.
- The probe is not an arm of the check and has no tests of its own beyond the comparison with the page (0
  differences in 567 world-arms). A number from it should not be cited as the check's.

## 7. Recommendation

Recommended, not ruled; the decision is the owner's. Of the three courses asked about (adopt the joined rule with a
stated threshold; keep the adopted (g) unchanged; run something further first), this pass recommends **running
something further first**, and says below what, and what could be settled now without it.

**Why not adopt the joined rule as built** (`n_over_ratio`, test `limit`, threshold 1.25). It is the adopted (g) in
every World 1 and World 2 world on the page and it repairs copied columns, so on the page it is never worse than (g)
except where both faults are present. But there it recovers 2.33 and 0.00 of 8 (the page), and that case is not a
corner: a set of profiles with a network-wide factor and with compounds of one class is the case one would expect
(inference), and 9.158 (5) will itself give one compound several columns. A rule adopted as "the one doing both"
that does one or the other would be relied on for exactly the case it fails.

**Why not keep (g) unchanged as the rule relied on.** (g) stands as ruled, and nothing here says its removal is
wrong where shared factors are the fault: the page confirms it. What the page and the probe add is that (g) without
a second half is unsafe to run, not only incomplete: wherever R is above 1.25 for another reason it removes 12
components and loses about half the planted modules (2.96 against 6.15 with copies, the page; 3.07 against 7.00 with
mild class correlation, the probe; every bootstrap resample, the page). The row already says the second half is
needed "before it is relied on"; this is the measured size of that caution.

**What to run first**, in the order that would change the decision most:

1. **World 2 with the two faults planted, and a reference for R that fits propagation profiles.** This is the larger
   gap. Every form of the rule is silent in World 2 because R is 0.00001 to 0.022 there, it stays silent when every
   column is repeated four times, and that repetition halves recovery (the probe). Until R, or whatever replaces it,
   reads about 1 on unrelated nodes of a propagation world and rises under planted copies and planted shared
   factors, no version of the correction can be said to work on the kind of profile the project will have. This
   needs a design step, not only an arm: what the reference is, and on which representation of the response (9.158's
   open item). The probe's one attempt, permuting each node's entries, is recorded as not working.
2. **The composed reading as an arm of the check**, in the owner's wording or the probe's: both seed arms, fresh
   seeds, the resamples, its two arbitrary parts varied (the factor for "near the lowest R", the largest removal),
   worlds with more factors than five and with weak factors, and the class-correlated and mixed families as families
   of the check. On the probe it equals the joined rule wherever the joined rule works and recovers 4.63 to 6.59 of
   8 at precision 0.97 to 0.99 where the joined rule recovers 0.00 to 3.00, on design and fresh seeds alike. That is
   a probe by the pass proposing the rule; it earns an arm, not a ruling.
3. **R on the project's own profiles once they exist**, as the row asks, read together with item 1 so that a value
   far below 1 is not taken for independence.

**What can be settled now from the page alone**, if the owner wishes:

- **Drop the `no_decrease` test.** It recovers 0.03 of 8 at c = 0.9 in both seed arms. No further run is needed.
- **Keep 1.25 rather than 1.15** as the value removal stops at. The page separates them by 0.03 of a module; the 4
  December reading's run-ons and the residual's level of up to 1.16 are the reasons, and they are weak ones. The
  threshold as the test at R_0 is untested between 1.03 and 1.58.
- **An interim form, if (g) is to be run before the further work is done.** The smallest change the page supports is
  the joined rule with the `limit` test at 1.25: world for world it is (g) in World 1 and World 2, and it stops (g)'s
  run to 12 components on copied columns and on resamples. Its failure with both faults present would need recording
  with it, as (g)'s near-copy limit was. This pass does not recommend relying on it; it is the better of the two
  rules the page holds.

**The modelling rule (the version closest to physiology is used; a numerical choice needs its justification
recorded).** Both halves are corrections to how much evidence the floor of (10) thinks it has, and neither changes
the response the head reads. Removal sets aside, in the similarity only, a factor every node carries; (g) already
records why. n over R does not touch the similarity at all: it says that four near-identical perturbations are not
four independent observations of which nodes move together. Counting them as four is the non-physiological reading,
since it lets the number of similar compounds in the training set, and not the nodes' behaviour, decide how easily a
node joins a module. If a second half is ruled, that is the justification this pass would record beside it. The
cost recorded with it should be the one in section 3, point 3: with copies alone the corrected floor recovers fewer
planted modules than the uncorrected one (−0.96 on the page) while removing its false modules (23.7 to 0.1).

### Questions for the owner

1. **The `no_decrease` test.** Drop it now? (This pass: yes; section 3, point 1.)
2. **The threshold.** Keep 1.25 as the value removal stops at? And is the dead band it implies as the test at R_0
   acceptable, about one column in seven being a second copy before the rule acts (a derivation; no world on the
   page has R_0 between 1.03 and 1.58)?
3. **The rule as built.** Three choices: (a) leave (g) as ruled and rely on neither until the further runs; (b) rule
   the joined rule (`limit`, 1.25) as an interim second half, with its failure under both faults recorded; (c) wait
   for the composed reading to be run as an arm and decide between them then. (This pass: (a) or (c); (b) only if
   (g) has to be run in the meantime.)
4. **Precision or recovery under copied columns.** With copied or class-correlated columns alone, the corrected floor
   recovers fewer planted modules than doing nothing (−0.96 with exact copies on the page; −0.19, −0.52 and −0.93 at
   rho 0.5, 0.7 and 0.9 in the probe) and removes nearly all false modules (23.7 to 0.1; 1.3, 6.0 and 14.5 to 0.1).
   Is that the side of the trade the project wants, including for mild correlation, where the floor alone grows
   only 1.3 false modules a world?
5. **The composed reading.** Build it as an arm of the check? If so, in the probe's wording (section 5) or another,
   and with which of its two arbitrary parts varied?
6. **World 2 and R's reference.** Should the follow-up be widened to (a) World 2 arms with copied perturbations and
   with a planted shared factor, and (b) a design step on what R is measured against, and on which representation
   of the response, for propagation profiles? (This pass: yes to both, and before item 5 if only one can be done.)
7. **Resampling.** A bootstrap of the columns reads as copies (R_0 about 2) and (g) removes 12 components on every
   resample. Should the stability test of 9.158 (12), and the check's own resamples, draw without replacement (a
   subsample), or should the correction be required to handle a bootstrap?
8. **Admission.** Should the correction be run with min-to-members before 9.161 (i)'s one admission rule is chosen,
   or only with whichever rule is chosen?
9. **Weighted columns.** Under 9.158 (5) one compound will have several weighted columns. How should the weights
   enter R and the column count? (Not urgent: until 37f's encoder is built a compound has one column.)
