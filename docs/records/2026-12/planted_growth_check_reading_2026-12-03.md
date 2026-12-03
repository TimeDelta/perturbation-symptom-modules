# Fable pass: reading the planted check of the growth rule (decision 9.161)

3 December 2026. Model: Fable (claude-fable-5-2). Worktree `growth-check-9161`, read at commit `58e20db` (the script,
its tests, the page and its JSON; the page's stamp names `d433c4c`, the commit the run was made at). The check's code
and its page are not changed by this pass.

**What every number here is measured on.** Synthetic worlds built by `experiments/run_planted_growth_check.py` on a
600-node ring with shortcuts, three world seeds, on 3 December 2026. Nothing here is measured on the project's graph
(no release, no v5 build), so nothing here says what the growth rule does there. Numbers marked "the page" are from
`docs/generated/planted_growth_check.md` and its JSON; numbers marked "this pass" were computed today by the scripts
beside this file, which import the check's functions unchanged, rebuild its worlds from their seeds and write only
into this folder:

- `growth_reading_json_tables.py` (output `growth_reading_json_tables.txt`): tables from the page's JSON.
- `growth_reading_world1_probe.py` (output `growth_reading_world1_probe.json`): World 1 rebuilt; the similarities the
  floor has to separate, re-flips, signs fixed at admission, merges through a shared node.
- `growth_reading_world2_probe.py` (output `growth_reading_world2_probe.json`): World 2 rebuilt; the chance level of
  the match measures, growth on other profiles, the label form, the head and a like-for-like control of the pruning.
- `growth_reading_probe_tables.py` (output `growth_reading_probe_tables.txt`): the tables of the two probes.
- `growth_reading_world2_link_threshold.py` (output `.txt`): what the pruning keeps under other link thresholds.
- `growth_reading_world2_planted_signs.py` (output `.txt`): World 2's planted signs and labels at the two training
  sizes.

This pass does not say what the owner should rule. Each section gives the numbers, how sure three seeds let them be,
and which open item of 9.158 a reading would bear on. A sentence that goes beyond a number is marked as inference.

Terms. A planted module is **recovered** when its best-matching grown module has a Jaccard index of at least 0.5 with
it (counted per planted module, at most 8). This is not the page's "matched" column, which counts grown modules and
so counts one planted module several times when overlapping grown modules match it (32.3 "matched" of 8 planted at
kappa 4 with `every_node`). The **n floor** is 9.158 (10)'s s² ≥ 1 − N^(−2/n) with n the number of columns; the
**effective-n floor** replaces n by the participation ratio of the columns' correlation matrix.

## 0. Short answers

1. **World 1, independent columns: the rule works as its derivation says.** It recovers all 8 planted modules from
   n = 100 at noise 0.5 and 1 and 7 of 8 from n = 300 at noise 2, with precision 0.86 to 1.00; the floor sits just
   above the most similar background node in every cell and admits none. **With columns sharing common factors the
   ruled floor fails**: from n = 300 it grows one module of 369 to 581 of 600 nodes and recovers 0 to 1.3 of 8, worse
   with more columns. **The effective-n arm stops that and overcorrects**: precision near 1, but recall 0.09 to
   0.81, recovering 5.7 to 7.7 only at noise 0.5, c = 0.5; its count of columns is about half of what would just
   refuse the background, it moves the floor where columns are independent, and in most correlated cells no floor on
   raw cosine can separate members from background at all (section 1).
2. **The flip recovers signs wherever membership is recovered** (1.00 at c = 0 and in every effective-n module). An
   earlier member is never re-flipped with independent columns (0 of 4,614 admissions) and in about 1% of admissions
   inside runaway modules; fixing signs at admission changes no recovered count anywhere. **The shared node joins
   both modules given enough columns** (0.28, 0.61, 0.89, 1.00 of pairs at n = 30 to 1000), and at n = 1000 with low
   noise the two modules then merge through it (7 of 12) (section 2).
3. **Stability:** correct modules share 0.6 to 0.9 of their members across resamples under the ruled floor, and
   0.93 to 1.00 under the higher floor at n from 300; runaway modules and single nodes are among the most stable. The
   run holds no epochs, so it has no evidence on X (section 3).
4. **Seeds:** `every_node` never recovers fewer planted modules and recovers 0.3 to 1.4 more in marginal cells, at
   the price of two to five times as many modules in World 2, most of them near-duplicates; the head's AUROC is the
   same for both (section 4).
5. **World 2:** on raw-h profiles growth recovers 3.7 to 5.0 of 8 at kappa 2 and 6.0 to 7.0 at kappa 4, against 0.2
   to 1.5 for random connected groups of the same sizes; at kappa 1 it recovers 2.0 to 2.7 against 0.2 to 1.3, and
   covers the graph with patches of 11 to 20 nodes. **The head's AUROC does not tell grown modules from random
   groups** (+0.02, or 0.00 with `every_node`, at every kappa) and grown modules stay 0.04 to 0.07 below the true
   ones. **The pruning's apparent advantage over random groups (+0.08 to +0.12) is selection by the labels**: a pool
   of random groups pruned the same way scores the same (+0.007, sd 0.032). The pruning removes true modules at P
   300 (5 to 8 of 8 kept) and none at P 1000 (section 5).
6. **The session's choices.** The label form is sound and favours no module set. The choice that drives World 2 is
   the profile: on scaled x growth recovers 0 to 2 of 8. The participation ratio is the effective-n arm's result. The
   link threshold's value does not matter; links below it being free does. Re-flipping, unit-length centroids and N
   after exclusions change nothing (the reach rule excluded no node) (section 6).
7. **Faults:** the pruned arms' random-group control is not like for like; "matched" counts grown modules; World 2's
   planted signs and labels depend on the training size against the code's comment (135 of 720 planted signs and 7%
   of test labels differ between P 300 and P 1000); the reach rule is not exercised; the effective-n arm is not a
   correction for correlated columns as labelled; both sweeps (kappa, column correlation) change a second thing
   (section 7).

## 1. World 1: does the rule recover modules whose members co-move by construction?

Every number in sections 1 to 4 is from the 108 synthetic World 1 worlds: 8 planted modules of 10 members on 600
nodes, 520 or so background nodes of noise alone. Cells give the mean over the three seeds.

### 1.1 Independent columns (column correlation 0)

Planted modules recovered of 8, with the seeds' range, and the mean precision / recall of the best matches (the
page's JSON; `local_peaks`, n floor):

| noise | n = 30 | n = 100 | n = 300 | n = 1000 |
|---|---|---|---|---|
| 0.5 | 7.3 [7, 8]; 0.94 / 0.93 | 8.0 [8, 8]; 1.00 / 1.00 | 8.0 [8, 8]; 1.00 / 1.00 | 8.0 [8, 8]; 0.86 / 1.00 |
| 1 | 3.3 [2, 4]; 1.00 / 0.46 | 8.0 [8, 8]; 1.00 / 0.99 | 7.7 [7, 8]; 0.94 / 0.96 | 8.0 [8, 8]; 0.98 / 1.00 |
| 2 | 0.0 [0, 0]; 0.96 / 0.10 | 0.7 [0, 2]; 1.00 / 0.20 | 7.0 [6, 8]; 1.00 / 0.82 | 7.0 [6, 8]; 0.89 / 0.89 |

- With independent columns the rule recovers the planted modules wherever the members' similarity to their module
  is above what chance gives among N nodes: all 8 from n = 100 at noise 0.5 and 1, and 7 of 8 from n = 300 at noise
  2. In the nine cells where it recovers 7 or more, modules of two or more nodes number 7.3 to 8.7 against 8 planted,
  and at most 0.3 of them hold no planted member.
  Below that (noise 2 at n = 30 and 100; noise 1 at n = 30) it recovers few or none, and what it does admit is right
  (precision 0.96 to 1.00): it misses members, it does not take noise.
- This is the floor doing what the description-length argument says. This pass measured, in each world, each
  member's |cosine| with the centroid of the other true members and each adjacent background node's |cosine| with
  the true centroid. At c = 0 the n floor admits 0.00 of the adjacent background nodes in every one of the 12 cells
  and sits just above the most similar of them (floor 0.589 against a largest background similarity of 0.53 at
  n = 30; 0.347 against 0.34 at n = 100; 0.204 against 0.19 at n = 300; 0.113 against 0.09 at n = 1000). It keeps
  1.00 of the members at noise 0.5 and 1 from n = 100, and at noise 2 keeps 0.09, 0.51, 0.94, 1.00 of them at n = 30,
  100, 300, 1000, where the members' median similarity is only 0.35 to 0.37. So with independent columns the floor
  refuses chance and keeps a member as soon as the member's similarity clears chance. Three seeds and 12 cells agree
  without exception, so this part is firm for these worlds.
- **The floor is a test against chance, not a size of effect.** It falls as n grows (0.589, 0.347, 0.204, 0.113)
  while a real similarity does not. At n = 1000 and noise 0.5 the precision drops to 0.86 because two planted
  modules that share one node are grown as one module of 19: 7 of the 12 sharing modules in that cell have a best
  match holding five or more members of the partner (this pass), against 0 to 3 of 12 in the other c = 0 cells. The
  shared node carries a tenth of the partner's driver into the centroid, which gives the partner's members a small
  real similarity, and at n = 1000 the floor is below it (inference from the construction; the count is measured).
  World 2 shows the same dependence on n in another form (modules of mean size 10.9 at 300 training perturbations and
  19.6 at 1000, section 5.1).

### 1.2 Correlated columns: how far they move the floor

World 1 makes columns correlated by giving every node's profile, background nodes included, a share c of its variance
in 5 factors common to all columns. So two background nodes are no longer unrelated: their |cosine| has a root mean
square of 0.20 to 0.27 at c = 0.5 and 0.38 to 0.41 at c = 0.9, whatever n is, against 0.032 at c = 0, n = 1000 (this
pass).

Recovered of 8, `local_peaks`, **n floor**, with the largest module's size in brackets (the page's JSON):

| noise | c | n = 30 | n = 100 | n = 300 | n = 1000 |
|---|---|---|---|---|---|
| 0.5 | 0.5 | 7.3 (17) | 5.3 (94) | 1.3 (419) | 0.3 (548) |
| 0.5 | 0.9 | 5.7 (53) | 0.3 (370) | 0.0 (540) | 0.0 (578) |
| 1 | 0.5 | 3.3 (10) | 5.7 (70) | 1.0 (407) | 0.0 (515) |
| 1 | 0.9 | 3.7 (27) | 0.3 (341) | 0.0 (529) | 0.0 (577) |
| 2 | 0.5 | 0.0 (3) | 1.0 (34) | 0.0 (369) | 0.0 (518) |
| 2 | 0.9 | 0.0 (22) | 0.0 (316) | 0.0 (521) | 0.0 (581) |

- With the n floor and correlated columns the rule fails, and fails worse the more columns there are: from n = 300
  every cell's largest module is 369 to 581 of the 600 nodes, recall is 0.59 to 1.00 (0.90 or more in 11 of the 12
  cells) and precision 0.02 to 0.24. The spurious modules of two or more members number 9 to 42 at n = 30 and 100.
- The measurement at the true centroid says why. The adjacent background nodes' similarity to a true centroid does
  not fall with n (c = 0.5: 90th percentile 0.32 to 0.46, largest 0.51 to 0.73; c = 0.9: 0.58 to 0.67 and 0.82 to
  0.92), while the n floor does, so the share of adjacent background nodes it would admit is 0.01 to 0.03, 0.13 to
  0.14, 0.32 to 0.35, 0.56 to 0.63 at n = 30, 100, 300, 1000 for c = 0.5, and 0.15 to 0.19, 0.40 to 0.42, 0.60 to
  0.68, 0.80 to 0.83 for c = 0.9. One admitted background node pulls the centroid toward the common factors, which
  every node shares, and growth then runs through the graph.
- **How far the floor is moved.** Put as the n at which 9.158 (10)'s formula would just refuse the most similar
  adjacent background node: about 36 to 45 at c = 0.5 for n from 100 to 1000, and about 11 at c = 0.9, against
  nominal n of 100 to 1000. So the understatement 9.158 (10) records ("lower than the code it stands for by an
  amount set by the effective number of columns") is here a factor of about 3 to 22 in n at c = 0.5 and 9 to 85 at c =
  0.9 (n from 100 to 1000), and it grows with n because the count that matters stops growing.
- **A caution on what this world tests.** In World 1 "correlated columns" and "background nodes that resemble each
  other and the drivers" are the same thing by construction. The floor is being asked to refuse nodes that really are
  similar to the centroid (through factors every node shares), not nodes that are similar by chance. Whether that is
  what correlated columns mean for real profiles is not something a synthetic world can say; it is the form of
  correlation the session chose (section 6.6).

### 1.3 The effective-n arm: does it fix it, or overcorrect?

Recovered of 8, `local_peaks`, **effective-n floor**, with mean recall in brackets (precision is 0.83 to 1.00 in
every cell, 0.91 or more in all but one):

| noise | c | n = 30 | n = 100 | n = 300 | n = 1000 |
|---|---|---|---|---|---|
| 0.5 | 0 | 7.7 (0.90) | 8.0 (0.98) | 8.0 (1.00) | 7.7 (0.96) |
| 0.5 | 0.5 | 2.3 (0.38) | 6.0 (0.74) | 5.7 (0.62) | 7.7 (0.81) |
| 0.5 | 0.9 | 0.3 (0.15) | 0.3 (0.15) | 0.0 (0.14) | 0.7 (0.18) |
| 1 | 0 | 3.0 (0.41) | 8.0 (0.94) | 7.7 (0.96) | 8.0 (1.00) |
| 1 | 0.5 | 0.0 (0.15) | 0.3 (0.16) | 1.0 (0.22) | 2.3 (0.30) |
| 1 | 0.9 | 0.0 (0.10) | 0.0 (0.10) | 0.0 (0.10) | 0.0 (0.11) |
| 2 | 0 | 0.0 (0.10) | 0.0 (0.15) | 5.7 (0.65) | 6.3 (0.83) |
| 2 | 0.5 or 0.9 | 0.0 (0.09 to 0.10) | 0.0 (0.08 to 0.09) | 0.0 (0.09 to 0.10) | 0.0 (0.10) |

- **It stops the runaway everywhere.** No giant module in any cell (largest 10 or fewer), no module of two or more without a
  planted member in 107 of the 108 worlds, sign agreement 1.00 in every module, and at the true centroid it admits 0.00
  of the adjacent background nodes in all 36 cells.
- **It overcorrects.** It is too high in three separate ways.
  1. *At c > 0 it is above the background by a wide margin.* The participation ratio is 16 to 18 at c = 0.5 and 6 at
     c = 0.9, about half the 36 to 45 and 11 that would just refuse the most similar adjacent background node, so the
     floor is 0.72 to 0.75 where 0.50 to 0.55 would do (c = 0.5, n from 100) and 0.94 where 0.82 to 0.83 would do
     (c = 0.9). It keeps 0.63 to 0.92 of the members at noise 0.5, c = 0.5 (recovering 5.7 to 7.7 of 8 from n = 100,
     against the n floor's 5.3, 1.3, 0.3), 0.17 to 0.46 at noise 1, c = 0.5, and 0.00 to 0.24 in every other
     correlated cell. Analytically the participation ratio of this design tends to 5 / c² as n grows (20 and 6.2),
     whatever n is; the measured 19.3 and 6.1 at noise 2, n = 1000 agree.
  2. *At c = 0 it moves the floor although the columns are independent.* With 600 nodes the participation ratio of
     independent columns cannot exceed about N n / (N + n) (28.6, 85.7, 200, 375 for n = 30, 100, 300, 1000), and the
     measured values at noise 2 are 28.5, 84.9, 193.8, 355.3. That is the estimator's sampling limit, not dependence.
  3. *It counts the planted modules as dependence.* At noise 0.5 and c = 0 it is 20.3, 39.2, 47.4, 59.6: the eight
     drivers are the largest directions in the columns' correlation, so the stronger the modules the fewer
     "effective" columns and the higher the floor (0.440 at n = 1000 against the n floor's 0.113).
  At c = 0 the cost is small while the modules are strong (noise 0.5 and 1: recovered within 0.3 of the n floor's)
  and visible when they are weak (noise 2: 0.0 against 0.7 at n = 100, 5.7 against 7.0 at n = 300, 6.3 against 7.0
  at n = 1000; recall 0.65 against 0.82 and 0.83 against 0.89 in the last two). It also has a benefit there that is not about correlation: with the higher
  floor the modules sharing a node are not grown as one (3 of 144 sharing modules over the c = 0 cells against 15 of
  144 with the n floor), because a higher floor is also a floor on real similarity.
- **Where no floor can work.** A single floor that keeps all of a module's members and refuses all of its adjacent
  background nodes (at the true centroid) exists for 7.0 to 8.0 of 8 modules at noise 0.5, c = 0.5; for 1.7 to 4.7
  at noise 1, c = 0.5; for 2.3 to 4.0 at noise 0.5, c = 0.9; and for fewer than 1 in the other correlated cells
  (this pass). So outside noise 0.5, c = 0.5, the failure of both arms is not a matter of where the floor sits: on
  raw cosine similarity the members and the background overlap. A correction to n cannot repair that; only a
  similarity that sets the common factors aside could, and none was run.
- How sure: the direction of every statement above holds in all three seeds of the cells named; the recovered counts
  carry a seed range of about 2 where they are between 1 and 7.

## 2. The flip (8) and overlap (9)

- **Signs are recovered wherever the module is.** Sign agreement of the planted members in the best match is 1.00
  in every module of every cell at c = 0, and in every module grown with the effective-n floor at any c (381 and 428
  module values in the two seed arms, none below 1). It is below 1 only with the n floor at c > 0 (50 and 51 of 108
  worlds have at least one such module), and there it falls with the size of the best match: 0.993 for best matches
  of 2 to 10 nodes, 0.973 for 11 to 20, 0.939 for 21 to 100, 0.875 above 100 (all arms pooled). The seven best
  matches that are wholly planted members and still carry a wrong sign are all at c = 0.9 with the n floor, modules
  of 2 to 4 nodes. So the flip does not fail on its own; it degrades inside modules that are already wrong, where the
  centroid is mostly the common factors.
- **Is an earlier member re-flipped?** With independent columns, never: 0 of 4,614 admissions (`local_peaks`, n
  floor, all 36 worlds at c = 0), and 0 of 5,274 admissions with the effective-n floor at any c. With the n floor at
  c = 0.5 and 0.9 an earlier member changes sign after 4,612 of 535,987 and 10,403 of 871,909 admissions (0.9% and
  1.2%), all in the runaway modules. In World 2, 14 of 13,026 admissions.
- **Does it matter?** Not for recovery. This pass regrew every `local_peaks` module with each sign fixed at admission
  (the reading the page names as not run). At c = 0 every one of 2,951 modules is identical. At c > 0 with the n
  floor 775 of 3,002 and 1,244 of 3,036 modules differ in membership, all of them runaway modules; the recovered
  count is the same in each of the 108 worlds, and the largest module is a little smaller with fixed signs (540
  against 483 at noise 0.5, n = 300, c = 0.9). In World 2 the recovered count and the mean Jaccard index are the same
  in every cell. So in these worlds the two readings of (8) cannot be told apart by any measure that matters, and
  re-flipping, where it occurs, slightly feeds a runaway that is already under way.
- **Overlap: the shared node.** At c = 0 with the n floor the shared node is in both planted modules' best matches in
  0.28, 0.61, 0.89, 1.00 of pairs at n = 30, 100, 300, 1000 (18 pairs per n; the page's JSON), and 9, 24, 32, 33 of
  the 36 sharing modules per n are both recovered and hold it (this pass). With the effective-n floor: 0.22, 0.39,
  0.72, 1.00, and 9, 19, 28, 31 of 36. So overlap works, and it takes more columns than membership does: the shared
  node carries two drivers, so its similarity to either centroid is lower than an ordinary member's (roughly 1/√2 of
  it at low noise, by construction). The price of holding it is the merge of section 1.1 once n is large. With correlated columns
  the column is not informative (it reads 1.00 because one module holds everything). In World 2 it is 0.06 to 0.19
  (section 5.1).

## 3. Stability across bootstrap resamples

The page reports, over 5 resamples of the columns, the mean best Jaccard index between the modules of two or more
members of two resamples ("modules") and between the two resamples' best matches of each planted module ("planted").

- **Where the modules are right, they are not identical across resamples under the n floor.** At c = 0, noise 0.5
  and 1, n from 100, where 7.7 to 8.0 of 8 are recovered, agreement is 0.59 to 0.63
  (modules) and 0.86 to 0.93 (planted) with `local_peaks`; with the effective-n floor it is 0.69 to 1.00 and 0.67 to
  1.00, reaching 1.00 / 1.00 at n = 1000. Part of the n floor's shortfall is the bootstrap itself: a resample of n
  columns with replacement holds about 0.63 n distinct columns but the floor is computed with n (the session's
  choice), so chance similarities are larger than the floor allows for and marginal nodes come and go. The
  effective-n floor is high enough to be untouched by that.
- **Where the modules are wrong, they can be very stable.** The runaway worlds score 0.75 to 0.89 (modules) and 0.61
  to 0.80 (planted) at n from 300 with c = 0.9, on the modules measure higher than the correct worlds score under the same floor, because
  one giant module is the best match of everything in every resample. The effective-n arm at noise 2 with c > 0
  scores 0.43 to 0.93 (planted, `local_peaks`) and 0.97 to 1.00 (`every_node`) while recovering nothing, because the
  best match of a planted module is one of its own nodes alone.
- **World 2:** 0.35 to 0.75 (modules) and 0.49 to 0.72 (planted) over the arms, without pruning; not measured with
  pruning.
- **What this bears on in 9.158 (12).** (a) Nothing here bears on X. X counts epochs over which re-formed modules stay
  the same while the profiles drift under the moving average of (1); the check forms modules once from fixed
  profiles (9.161 (e)), so it holds no epochs. (b) On "what counts as stable (identical membership, or a share of
  members unchanged)": under resampling of the perturbations, identical membership is met only in the cleanest cells
  with the higher floor; with the ruled floor even perfectly recovered modules share about 0.6 to 0.9 of their
  members with their counterpart. Resampling columns is a harsher change than one epoch's drift is likely to be, so
  this is an upper bound on the difficulty, not a measurement of it (inference). (c) A stability test cannot stand in
  for correctness: the most stable modules in the grid are the runaway ones and the single nodes.

## 4. Seeds: `local_peaks` against `every_node`

- **Missed modules.** At c = 0 with the n floor `every_node` recovers as many or more in every cell: the same in six
  cells (8.0 in five, 0.0 at noise 2, n = 30), and 7.7 against 7.3, 4.7 against 3.3, 8.0 against 7.7, 1.0
  against 0.7, 7.3 against 7.0, 8.0 against 7.0 in the others (noise 0.5 n 30; noise 1 n 30 and 300; noise 2 n 100,
  300, 1000). So local peaks miss 0.3 to 1.4 planted modules a world in the marginal cells and none in the
  clear ones. In World 2 `every_node` recovers 0.4 to 1.0 more of 8 (2.7, 2.7, 5.0, 4.7, 7.0, 6.7 against 2.3, 2.0,
  4.0, 3.7, 6.0, 6.3). With three seeds a difference of 0.3 to 1.0 is one or two modules in total per cell; the
  direction is the same in every cell, the size is not pinned down.
- **Duplicates.** At c = 0, 600 seeds give 528 to 535 distinct modules in the cells where recovery is complete: about
  521 single background nodes and 8 to 9 others. Every seed inside a planted module grows the same module, so the
  identical-set rule removes the duplicates and the result does not depend on which member is the seed. That is not
  so in World 2: 600 seeds give 137 to 407 distinct modules (n floor) against 64 to 85 from local peaks, most of
  them overlapping variants of each other that the identical-set rule does not remove. The page's "matched" column
  shows it: 18.0 to 32.3 grown modules match one of 8 planted modules at kappa 2 and 4.
- **Spurious modules.** At c = 0, modules of two or more nodes holding no planted member: 0.0 to 0.3 a world with
  `local_peaks` and 0.0 to 1.3 with `every_node` (n floor); with the effective-n floor none, but for one world with
  `every_node`. With
  correlated columns and the n floor both run away, and `every_node` returns about three times as many modules of
  two or more (183 to 224 against 57 to 75 at n from 300).
- **Downstream.** The head's test AUROC on the grown modules is the same for the two seed arms (0.703 to 0.739 against
  0.713 to 0.746 without pruning), from two to five times as many modules.
- **One-node modules are most of the count in both arms** (65 of 73 distinct modules with `local_peaks` at c = 0,
  noise 0.5, n = 100; 521 of 530 with `every_node`). 9.158 (9) allows them; the page's "spurious: all" column is
  therefore mostly background nodes that are seeds and admit nothing, and only its "two or more" half says anything
  about false modules.
## 5. World 2: modules made by propagation

Every number in this section is from the 18 synthetic World 2 worlds (kappa 1, 2, 4; 300 and 1000 training
perturbations; seeds 0 to 2). Cells give the mean over the three seeds.

### 5.1 What growth finds, against chance

Planted modules recovered of 8, without pruning (the page's JSON, recounted per planted module), and beside it what
random connected groups of the same sizes recover (this pass, 20 draws a world; mean, and the largest count any draw
of any seed reached):

| kappa | P | `local_peaks`, n floor: grown / chance (max) | best-match Jaccard grown / chance | `every_node`, n floor: grown / chance (max) | Jaccard grown / chance |
|---|---|---|---|---|---|
| 1 | 300 | 2.3 / 0.7 (2) | 0.38 / 0.30 | 2.7 / 1.3 (5) | 0.42 / 0.37 |
| 1 | 1000 | 2.0 / 0.2 (2) | 0.37 / 0.26 | 2.7 / 0.5 (2) | 0.39 / 0.33 |
| 2 | 300 | 4.0 / 0.6 (3) | 0.49 / 0.28 | 5.0 / 1.4 (4) | 0.56 / 0.39 |
| 2 | 1000 | 3.7 / 0.6 (2) | 0.48 / 0.29 | 4.7 / 1.5 (4) | 0.53 / 0.38 |
| 4 | 300 | 6.0 / 0.2 (2) | 0.56 / 0.20 | 7.0 / 0.6 (3) | 0.66 / 0.31 |
| 4 | 1000 | 6.3 / 0.2 (1) | 0.61 / 0.23 | 6.7 / 0.7 (2) | 0.67 / 0.33 |

- **Kappa 2 and 4.** Growth recovers about half of the planted modules at kappa 2 (3.7 to 5.0 of 8; seed range 3 to 6)
  and most at kappa 4 (6.0 to 7.0; seed range 5 to 8), far above the chance column in every seed. Precision of the
  best match is 0.58 to 0.87 and recall 0.63 to 0.82, so a recovered module is typically six to eight of the ten members
  with one to four outsiders, not the planted set. With the effective-n floor precision is higher and recall lower
  (kappa 4, P 1000, `every_node`: 0.94 and 0.73), and recovery is within one module of the n floor's. Three seeds
  give this to about one module either way.
- **Kappa 1.** The best-match Jaccard index, 0.37 to 0.42, looks like partial recovery but most of it is geometry: the
  planted modules and the grown modules are both small connected patches of the same ring, and random connected
  patches of the same sizes score 0.26 to 0.37. Growth is still 0.05 to 0.11 above those draws and recovers 2.0 to 2.7
  modules against 0.2 to 1.3. Two things could account for that and the run cannot separate them: the worlds'
  own description gives slightly more co-movement inside a planted module than across its boundary even at kappa 1
  (0.420 against 0.394 at P 300, 0.341 against 0.327 at P 1000, the page), and local-peak seeds spread the modules
  along the ring more evenly than independent random draws do, which by itself raises every planted module's best
  match. So at kappa 1 the Jaccard column should be read against about 0.3, not against 0.
- **What it grows at kappa 1.** Not nothing: 64 to 74 modules (`local_peaks`), none of one node, of mean size 10.9 at
  P 300 and 19.6 at P 1000, the largest 23 to 37 nodes. Adjacent nodes co-move through the propagation everywhere
  (mean |cosine| about 0.33 to 0.42 between neighbours) and the n floor is 0.204 and 0.113, so nearly every neighbour
  passes and the whole graph is covered by overlapping patches. Their size grows with the number of training
  perturbations (10.9 to 19.6 at kappa 1, 6.9 to 10.2 at kappa 2, 3.7 to 4.7 at kappa 4) because the floor falls with
  n while the neighbours' similarity does not; with the effective-n floor the sizes barely move (7.9 to 8.2, 5.1 to
  5.2). The same thing is seen in World 1 (section 1.1): the floor of (10) is a test that a similarity is not chance,
  and with enough columns any real similarity passes it, however small.
- **What kappa varied.** At kappa > 1 the check scales the gain down so that the spectral radius matches the
  uncoupled world's (factor 0.616 at kappa 2, 0.315 at kappa 4). The co-movement inside a planted module rises a
  little (0.420, 0.491, 0.511 at P 300) while the co-movement across its boundary falls by half (0.394, 0.291, 0.201).
  At kappa 4, 17 to 24 of about 82 `local_peaks` modules and 141 to 274 of about 425 `every_node` modules are single
  nodes (seed 0), against none at kappa 1. So recovery at kappa 4 is helped as much by the background going quiet as
  by the modules being tighter. Inference: "coupled more tightly inside" was implemented as "coupled more weakly
  outside, at a fixed total", and the two are not the same assumption about a pathway.
- **Signs.** Sign agreement of the best matches is 0.85 to 1.00; lower at P 1000 (0.85 to 0.92 at kappa 1) where the
  modules are larger and hold more outsiders. Re-flips are rare (14 in 13,026 admissions, this pass) and growing with
  signs fixed at admission recovers the same number of modules in every cell.
- **Overlap.** The node two planted modules share is in both best matches in 0.06 to 0.19 of pairs (36 pairs per arm,
  the page's JSON), against 1.00 in World 1 at n 1000. In World 2 a shared node is simply one more member for both
  modules' edges to pass through, and the best matches are six to eight members of ten, so missing any one given node
  is common; the run does not show overlap failing, only that the measure is near its floor here.

### 5.2 The head: grown, true and random modules

Test AUROC, mean over the 8 symptoms and the 3 seeds; `local_peaks`, n floor; the page for the first four columns,
this pass for the last two. The planted probability itself scores 0.783 to 0.793.

| kappa | P | true modules | grown (64 to 85 modules) | random groups of the same sizes (page) | true modules read among a random pool | grown, 1000 epochs |
|---|---|---|---|---|---|---|
| 1 | 300 | 0.781 | 0.712 | 0.685 | 0.772 | 0.689 |
| 1 | 1000 | 0.786 | 0.718 | 0.697 | 0.788 | 0.716 |
| 2 | 300 | 0.780 | 0.717 | 0.693 | 0.761 | 0.698 |
| 2 | 1000 | 0.782 | 0.739 | 0.722 | 0.784 | 0.736 |
| 4 | 300 | 0.773 | 0.703 | 0.691 | 0.749 | 0.690 |
| 4 | 1000 | 0.779 | 0.724 | 0.704 | 0.776 | 0.725 |

- **Grown against random, no pruning.** `local_peaks`, n floor: +0.020 over the 18 worlds (sd of the 18 differences
  0.022; grown higher in 14); this pass's own draw of random groups gives +0.019 (sd 0.018, 14 of 18). `every_node`: +0.002
  (sd 0.015; 9 of 18) with the n floor and +0.001 (sd 0.012; 11 of 18) with the effective-n floor. There is no trend with kappa in any arm (`local_peaks`, n:
  +0.024, +0.020, +0.016 at kappa 1, 2, 4). So with 64 to 520 modules the head predicts the labels about as well from
  random connected groups as from grown ones, and recovering 6 of 8 planted modules at kappa 4 buys no more AUROC
  than recovering 2 at kappa 1. The control does not separate the arms: that many overlapping groups cover every
  planted member several times, and the head, which reads a log-compressed response in which neighbours resemble each
  other, can assemble a symptom from whichever groups sit on its module.
- **Grown against true.** Grown modules score 0.04 to 0.07 below the true modules at every kappa. This pass checked
  whether the number of modules alone explains it: the 8 true modules read together with a pool of random groups of
  the grown sizes lose 0.017 (sd 0.019) at P 300 and 0.000 (sd 0.004) at P 1000. So at P 1000 the head finds the true
  modules among 70 others at no cost, and the grown modules' deficit there (0.04 to 0.07) is that none of them reads
  the planted value as the true module does, including at kappa 4 where 6 of 8 count as recovered. Inference: a
  Jaccard index of 0.5 to 0.7 is recovered by this pass's and the page's threshold, but one to four outsiders in a mean of
  about seven members change the signed mean enough to cost most of the gap between random and true.
- **The head's settings.** At P 300 the head overfits if trained on: at 1000 epochs the grown head's training loss
  falls from 0.35 to 0.36 down to 0.27 to 0.29, and its test loss rises from 0.38 to 0.39 up to 0.47 to 0.48 (AUROC down 0.013 to
  0.023); at P 1000 the two are level (test loss 0.364 to 0.390 against 0.370 to 0.397). So 300 epochs acts as early
  stopping at P 300, and every AUROC at P 300 for a large module set depends on that stopping point. The comparison
  between grown and random groups shares it, having the same count and sizes; the comparison with the 8 true modules does not.

### 5.3 The pruning arm, against its control

- **What it keeps.** From 64 to 85 `local_peaks` modules (n floor) the pruning keeps 5.7 to 12.7; the planted modules recovered
  among the kept fall from 2.0 to 6.3 to 0.7 to 5.7, most at P 300 (kappa 4: 6.0 to 2.0 at P 300, 6.3 to 5.7 at P
  1000). The removed modules have a median gain of 1.7 to 5.4 bits against a median cost of 28 to 185 bits.
- **Its control on the true modules.** Applied to the head fitted on the 8 true modules it keeps all 8 at P 1000 in
  all 9 worlds, and 5 to 8 at P 300 (6, 5, 7; 7, 7, 7; 6, 6, 8 by seed at kappa 1, 2, 4). A ten-member module with
  one link costs 96 bits here (10 log2 600 for the members, 4.1 for the link), which is 0.32 bits per training
  perturbation at P 300 and 0.10 at P 1000; at P 300 a true module, with a planted AUROC of 0.79, does not always earn
  that. So at P 300 the price removes true modules even when they are given, and the pruned arm's loss of recovery at
  P 300 is at least partly the price, not the growth.
- **The page's random-group column is not a control of the pruned arm.** For a pruned arm the page draws random
  groups with the sizes of the kept modules and reads them all. The kept grown modules were chosen by the training
  labels; the random groups were not. The page's gap (grown minus random +0.096, sd 0.037, 18 of 18 for `local_peaks`
  n; +0.077 to +0.116 in the other arms) is as large at kappa 1 (+0.074) as at kappa 4 (+0.097), which already says
  it is not about the planted coupling. This pass ran the like-for-like control: a pool of random connected groups
  with the sizes of all the grown modules, the same head, the same pruning, the same refit. Grown pruned minus random
  pool pruned: **+0.007 (sd 0.032; grown higher in 9 of 18 worlds)**; −0.010 (sd 0.031; 2 of 9) at P 300 and +0.024
  (sd 0.024; 7 of 9) at P 1000. The pruned random pool keeps as many groups (5.7 to 14.7) and 5.0 to 10.3 of them hold
  a planted member. So nearly all of the page's gap is the selection by the labels, which works as well on random
  groups; what is left for growth is about +0.02 at P 1000, the same size as without pruning.
- **`every_node` at kappa 4.** There the pruning keeps mostly single nodes: 15.0 of 18.7 kept at P 300 and 54.3 of
  58.7 at P 1000 are one-node modules, 16.3 and 54.3 of the kept hold no planted member, and the planted modules
  recovered fall from 7.0 and 6.7 to 1.0 and 3.3. Section 6.4 looks at why (the price of a one-node module).

## 6. The session's own choices: which could drive a result, and how far

Ordered by how much of a result rests on each, largest first. All numbers are from the synthetic worlds.

### 6.1 The profile: raw h, not the scaled x the head reads (drives World 2's recovery)

This is the choice with the largest effect in the run. This pass grew World 2's modules again with the profile taken
from the scaled response x = sign(h) log(1 + |h| / s) over the same training columns, the same seeds and the same
floor. Recovered of 8 (`local_peaks` / `every_node`):

| kappa | P | raw h (the check) | scaled x | mean module size, raw h / scaled x (`local_peaks`) |
|---|---|---|---|---|
| 1 | 300 | 2.3 / 2.7 | 0.0 / 0.3 | 10.9 / 48.3 |
| 1 | 1000 | 2.0 / 2.7 | 0.0 / 0.0 | 19.6 / 143.6 |
| 2 | 300 | 4.0 / 5.0 | 0.3 / 0.3 | 6.9 / 30.9 |
| 2 | 1000 | 3.7 / 4.7 | 0.0 / 0.0 | 10.2 / 78.9 |
| 4 | 300 | 6.0 / 7.0 | 2.0 / 2.0 | 3.7 / 19.4 |
| 4 | 1000 | 6.3 / 6.7 | 0.0 / 0.0 | 4.7 / 43.2 |

On the scaled response growth does not find the planted modules at any coupling: it grows patches of 19 to 144
nodes. Inference on why: the logarithm at scale 0.01 makes the many weak, distant responses nearly as large as the
few strong, near ones, so a node's profile is mostly the sign pattern of everything that reaches it, which
neighbours share. So everything section 5 says about growth finding modules at kappa 2 and 4 holds for profiles of
the raw response and is reversed for the scaled one. 9.158 leaves the representation open (the session recommended
the settled response before the expansion and the output gate); these worlds say the answer decides whether the rule
works, and they say nothing about which representation the project's encoder offers that behaves like h here.

### 6.2 The participation-ratio effective n (drives the whole effective-n arm)

Section 1.3. The estimator is the arm: at c > 0 it tends to 5 / c² whatever n is and puts the floor 0.11 to 0.23 above
the most similar adjacent background node; at c = 0 it is capped near N n / (N + n) by the 600 nodes and lowered
further by the planted modules themselves. In World 2, where the columns are independent perturbations, it reads
167 to 195 of 300 and 266 to 349 of 1000 (cap 200 and 375) and moves the floor from 0.204 to 0.25 to 0.27 and from
0.113 to 0.19 to 0.22. So the effective-n arm shows what a higher floor does (by a factor of 1.0 to 8, depending on the cell); it does not
show what a correct count of independent columns would do, and no arm in the run has one.

### 6.3 World 2's label form (sound; favours no module set; steeper than it looks)

The session dropped build_world's sigmoid(4 (z − q75) / sd) for sigmoid(α z + β) with β = logit(0.05) and
α = −β / q90(z).

- **The reason given holds.** The planted value z is within a tenth of its standard deviation of 0 on 62%, 74%, 82%
  of rows at kappa 1, 2, 4 (the module is unreached on 15% to 16%, and reached only weakly on most of the rest), and
  its 75th percentile is 0.018, 0.004, 0.0006. build_world's form would have given an activation of 0.43, 0.48, 0.50
  to a module with z = 0, a prevalence of 0.37 to 0.41, and on 47% to 66% of rows an activation above 0.25 at a value
  within a tenth of a standard deviation of 0 (this pass). That is a symptom switched on by a module that did not
  move. build_world's form also multiplies by whether the module is reached, the reach step 9.160 (11) rules out.
- **The new form is the head's own, and the head can represent it.** On the true modules the head reaches a test
  AUROC of 0.773 to 0.786 against the planted probability's 0.783 to 0.793, and a training loss of 0.311 to 0.325
  against the planted model's 0.313 to 0.321. An unmoved module has activation 0.05; prevalence is 0.170 to 0.173.
- **It does not favour grown, true or random modules.** All three are read by the same head through the same signed
  mean; the true modules are the ceiling by construction (the label is a function of their value), which is what a
  ceiling is for. The q90 is taken over every row, test rows included; it is one constant of the label, not
  something a head learns from.
- **Two things to know about it.** (a) It is steep. The half-way point q90(z) is 0.146, 0.083, 0.030 at kappa 1, 2,
  4 in units of x, which is a mean response |h| of about 0.0016, 0.0009, 0.0003 against source sizes of about 1, and
  α is 20, 36, 97 per unit of x. So a symptom is on whenever its module's weak signed mean is a little above zero,
  and is close to a step in the sign of that mean. The label changes with kappa in this way although the prevalence
  does not. (b) It responds to one direction only (z < 0 is off), with z's direction set by the flip on the true
  members' training profiles, which is not stable (section 7, fault 3).
- **What it does to the comparison.** Not a bias toward one arm, but a loss of contrast for all: a symptom is on in
  the tenth of rows where its module moves most, and there the module's neighbours move too, so a
  group that merely overlaps or adjoins the module reads much of the same signal. This is one reason the random
  groups score within 0.02 of the grown modules (inference).

### 6.4 A link counted nonzero above 0.5 (the value does not matter; links below it being free does)

- With `local_peaks`, 57 to 76 of the 64 to 85 grown modules have no link above 0.5 after 300 epochs, so most modules
  are charged for their members alone. Counting a link above 0.1 keeps the same modules in 16 of 18 worlds; above
  0.01, in 8 of 18, with a cell's mean kept count lower by at most 2.0 (this pass).
- With `every_node` at kappa 4 the pruning keeps 16 to 23 (P 300) and 32 to 90 (P 1000) modules, of which 12 to 20
  and 26 to 89 are single nodes; 13 to 22 and 26 to 89 of the kept hold no planted member; and at most one of the
  kept single nodes in any world has a link above 0.5. Moving the threshold to 0.1 or 0.01 changes the kept count by 5 at most. Charging every module for its 8 links
  whatever their size leaves 4 to 6 and 7 to 14 kept, 0 to 3 and 1 to 13 of them single nodes, with the same planted
  modules recovered among them and a test AUROC 0.01 to 0.07 lower.
- So the choice that matters is not 0.5 against another threshold but that a module whose links are all small is
  charged log2 600 = 9.2 bits for its one node and nothing for the ten numbers fitted for it. Inference, not checked
  further: with the gains "recomputed at the same fitted head", a module of small links and nearly constant
  activation acts as a share of the leak, and removing it without refitting costs a little on every row, which over
  2,400 to 8,000 row-and-symptom entries exceeds 9.2 bits. The gain is also a gain on the training rows, which with
  330 to 430 candidate modules is partly fit to noise at P 300 (section 5.2).

### 6.5 The head's training settings

- 300 epochs is an early stop at P 300 and makes no difference at P 1000 (section 5.2). The head has no penalty of
  its own in this check.
- Dividing each module's value by its training root mean square is a reparametrisation, as the page says; it was not
  varied here. The links start at logit −3 and the activations at 1/2 for every module, so a head of 400 modules
  starts with every symptom's probability near 1 and must first shut most modules; this was not measured separately.
- The count of modules by itself costs the true modules 0.017 of AUROC at P 300 and nothing at P 1000 (section 5.2).

### 6.6 How the two worlds were built

- **World 1's column correlation** is five factors shared by every column and every node. Section 1.2: this makes
  the background really similar to the drivers. A different form of dependence between columns (for example blocks
  of near-duplicate columns, as replicate perturbations would give, with background nodes still independent of each
  other within a block) would lower the count of independent columns without making background nodes resemble the
  centroid, and the n floor's failure and the size of any correction could both come out differently. Not run.
- **World 2's gain scaling** (section 5.1): matching the spectral radius turns kappa into "weaker outside" at least
  as much as "tighter inside". Without the scaling the response would grow with kappa instead; neither was compared.
- **World 2's planted modules** are random connected patches whose members need not co-move even at kappa 4: over
  all couplings, at P 1000, the |cosine| of a member with the centroid of the other nine has a median of 0.275 and
  a 10th percentile of 0.077 for the 585 of 720 members whose planted sign is stable, and a median of 0.108 for the
  other 135 (this pass; fault 3 of section 7), against a floor of 0.113. So a planted module here is partly members the rule
  ought not to admit by its own standard, and "recall" counts them as misses.

### 6.7 Choices that turned out not to matter

- **The centroid with re-flipping** against signs fixed at admission: no difference in any recovered count (section
  2). **The mean of raw profiles** against the mean of unit-length profiles (World 2, this pass): recovered within
  about one module either way (`local_peaks`: 1.7, 1.0, 4.3, 4.3, 5.7, 6.7 against 2.3, 2.0, 4.0, 3.7, 6.0, 6.3),
  no consistent direction.
- **N after exclusions.** Not exercised: no node is excluded by the reach rule in any World 2 world or in 20
  resamples of each (the least-reached node is reached by 30 distinct sources), there are no entry nodes, and World 1
  has no sources. N is 600 everywhere. As arithmetic, the floor is insensitive to it: at n = 300, halving N from 600
  to 300 moves the smallest admitted similarity from 0.204 to 0.193.
- **Matched at a Jaccard index of 0.5**: a recovered module in World 2 is typically six to eight of ten members;
  section 5.2 argues that this is not recovery in the sense the head needs.

## 7. What looks wrong, or cannot be read as labelled

Faults and mislabelled readings found. None is corrected here; the check's code and page are unchanged.

1. **The random-group column for the pruned arms is not a control of them.** The kept grown modules are selected by
   the training labels; the random groups are drawn afterwards and are not. Like for like, the gap of +0.08 to +0.12
   is +0.007 (sd 0.032) (section 5.3). The page's pruned rows should not be read as "pruned grown modules beat random
   groups".
2. **"Matched" counts grown modules, not planted ones**, and exceeds the 8 planted (up to 32.3). With `every_node` in
   World 2 it mostly counts near-duplicates. The count of planted modules recovered is in
   `growth_reading_json_tables.txt`.
3. **World 2's planted signs and labels depend on the training size, against the code's own comment.**
   `second_world` computes the planted signs by the flip on the first P training columns and then the labels from
   them, under a comment that says the labels are computed "over every row of the largest world, so every training
   size reads the same planted probability". Between P 300 and P 1000 the planted signs agree, up to the module's
   overall sign, in 23 of 72 modules (20 identical, 3 wholly reversed); 135 of 720 members change sign; and 4.4% to
   11.9% of the test labels differ between the two worlds of a seed and kappa (mean 7.4%; this pass,
   `growth_reading_world2_planted_signs.txt`). Consequences: P 300 and P 1000 are not the same task, so a difference
   between them is training size and a different set of labels together (the page's planted AUROC differs between
   them, 0.789 against 0.793, which the comment would rule out); and World 2's "sign agreement" compares the grown
   signs with planted signs that are themselves the flip's output on the same columns, so it measures agreement with
   the flip, not with a truth the world fixes. The members whose sign changes are the ones that barely co-move
   (median |cosine| 0.108 with the rest of their module).
4. **"The reach rule is exercised in World 2 only" overstates it.** It excludes no node in any world or resample
   (section 6.7). The rule and the reading of N are covered by the unit tests alone.
5. **The effective-n arm is not a correction for correlated columns as labelled**: it moves the floor at column
   correlation 0 (by its sampling cap and by the planted modules), and at c > 0 its value does not depend on n
   (section 1.3). Its rows show the effect of a higher floor.
6. **The resample-agreement columns cannot be read as quality.** They are highest for runaway modules and for
   single-node best matches (section 3), and under the n floor they are depressed by the resample counting duplicated
   columns in n.
7. **Kappa is not only "tighter inside"** (section 5.1), and **column correlation is not only "fewer independent
   columns"** (section 1.2). Both sweeps change a second thing that could carry the result.
8. **Sign agreement "up to one sign for the whole module" cannot fall below 0.5** and is reported on the planted
   members inside whatever the best match is, including a module of 500 nodes; the cell values below 0.9 (0.73 to 0.88, `local_peaks`) are in
   cells whose largest module has 22 to 581 nodes, all but one above 300.
9. **"Spurious: all" is mostly one-node modules**, which 9.158 (9) allows; only "two or more" is a count of false
   modules (section 4).
10. **The grown-against-true AUROC gap at P 300 mixes two things**, the modules and an unregularised head of 64 to
    520 modules stopped at 300 epochs (section 5.2).
11. **The pruning's "true modules kept" control passes at P 1000 and fails at P 300** (5 to 8 of 8). The pruned arms
    at P 300 therefore cannot be read as a test of the pruning rule separate from the price.

No fault was found in the growth function itself: this pass's direct copy of the rule grows the same modules and
signs as `grow_module` in every world where it was asserted (72 of the 108 World 1 worlds; the slowest 36 were
skipped), every grown module is connected, and no module reached the flip's pass limit.

## 8. What each reading bears on in 9.158's open items

This section gives no ruling; it lists which evidence each open item could draw on, and its limits. All of it is from
synthetic worlds and none of it is a statement about the v5 graph.

- **The floor's correction for correlated columns (10).** For leaving the floor as ruled: with independent columns
  it does exactly what its derivation says (section 1.1). Against: with columns that share common factors it fails
  completely from n of a few hundred, and worse with more columns (section 1.2); and even with independent columns it
  falls with n until small real similarities pass, which merged modules through a shared node at n = 1000 and grew
  World 2's modules with the number of perturbations (sections 1.1, 5.1). For a correction of the participation-ratio
  kind: it stops every runaway and keeps precision near 1. Against that one: it overcorrects by about a factor of two
  in n in the worlds built to test it, moves the floor where no correction is due, and in most correlated cells no
  floor on raw cosine could work at all (section 1.3). The evidence separates two questions the open item holds
  together: how many independent columns there are, and whether similarity should be measured after the factors
  every node shares are set aside. It bears on the second only by showing the need; nothing of that kind was run.
- **The seeds.** For local peaks: a fifth to a half as many modules for the same downstream AUROC, and no
  near-duplicates to carry into the head. For every node: it never recovers fewer planted modules and recovers 0.3 to
  1.4 more in marginal cells of World 1 and 0.4 to 1.0 more in World 2. Its cost is the near-duplicates in World 2,
  which identical-set removal does not touch, and with them the single-node modules the pruning then keeps at kappa
  4 (section 6.4). Neither arm changes the floor's failures.
- **The pruning.** As proposed and as implemented here it reduces 64 to 520 modules to 6 to 80 and changes the AUROC by
  +0.02 to −0.08 (the losses at P 300). It does not prefer grown modules to random connected groups (section 5.3), it removes
  true modules at P 300 when they are given (the control), and it keeps single nodes with small links at a price of
  one node each (section 6.4). The bit prices themselves (log2 N a member, half of log2 P a nonzero link) were not
  varied except for charging all links. What the run cannot say: how the pruning behaves inside training, removing
  one module at a time within an epoch with the head refit as it goes; the check prunes once at a fixed head.
- **X and the stability test of (12).** No evidence on X (no epochs in the check). On what counts as stable: identical
  membership across resamples of the perturbations is met only in the cleanest cells under the higher floor; a share
  of members is what correct modules reach (0.6 to 0.9). And stability does not imply the modules are right
  (section 3).
- **The profile's representation** (open in 9.158, a session choice here): in World 2 raw h recovers 2 to 7 of 8
  planted modules and scaled x recovers 0 to 2 (section 6.1). This is the largest dependence found, and it is on
  an item the check was not designed to test.
- **The flip of (8) and overlap of (9)**, which are ruled: nothing here speaks against either. The flip recovers
  signs wherever membership is recovered, the two readings of the centroid give the same modules, and a shared node
  joins both modules given enough columns. The one interaction to know is that overlap and a falling floor together
  merge modules (section 1.1).
