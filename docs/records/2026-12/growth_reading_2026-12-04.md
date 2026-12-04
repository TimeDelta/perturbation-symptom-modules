# Fable pass: reading the rerun of the planted growth check for 9.158's open growth items

4 December 2026. Model: Fable (claude-fable-5-2). Worktree `growth-reading`, branch from `origin/growth-fixes-wip` at
commit `6649152`. Read: the engineering note `docs/records/2026-12/growth_fixes_2026-12-03.md`, the page
`docs/generated/planted_growth_check.md` and its JSON (regenerated at `f361fd5` on 3 December 2026), the script
`experiments/run_planted_growth_check.py`, the earlier reading
`docs/records/2026-12/planted_growth_check_reading_2026-12-03.md`, and rows 9.158 and 9.161 of
`docs/open_decisions.md`. The check's code, its page, `docs/open_decisions.md` and `docs/preregistration.md` are not
changed by this pass.

**What every number here is measured on.** Synthetic worlds built by `experiments/run_planted_growth_check.py` on a
600-node ring with shortcuts. Nothing here is measured on the project's graph (no release, no v5 build), so nothing
here says what the growth rule does there. Numbers marked "the page" are from the page's JSON (seeds 0 to 2, run on 3
December 2026 at `f361fd5`); numbers marked "this pass" were computed on 4 December 2026 at `6649152` by the scripts
beside this file, which import the check's functions unchanged and write only into this folder:

- `growth_reading_2026-12-04_json_tables.py` (output `.txt`): tables from the page's JSON.
- `growth_reading_2026-12-04_world1_probe.py` (output `.json`): the 108 World 1 worlds rebuilt, with other choices of
  which directions are projected out before the cosine (sections 1.1 to 1.3).
- `growth_reading_2026-12-04_median_rule_probe.py` (output `.json`): 216 World 1 worlds, seeds 0 to 5, with a
  data-decided count of the components removed; seeds 3 to 5 are worlds no run had built before the rule was fixed.
- `growth_reading_2026-12-04_replicate_columns.py` (output `.txt`): three worlds of this pass's own construction, in
  which columns are near-copies of each other (section 1.6).
- `growth_reading_2026-12-04_probe_tables.py` (output `.txt`): the tables of the probes.

**This pass recommends and does not rule.** Each section says what the evidence supports, how sure three seeds let it
be, and what was not run. A sentence that goes beyond a number is marked as inference.

**Which statements rest on World 1 and `local_peaks` alone.** Everything about the two new admission arms
(shared-factor removal and min-to-members) and everything from this pass's probe: sections 1 and 3 in full. Neither
arm was run in World 2, with `every_node` seeds, or with a head. Section 2 (pruning) rests on World 2 alone. Section 4
(seeds) uses both worlds, with the centroid admission only.

Terms as in the earlier reading: a planted module is **recovered** when its best-matching grown module has a Jaccard
index of at least 0.5 with it (at most 8); the **n floor** is 9.158 (10)'s s² ≥ 1 − N^(−2/n); c is World 1's column
correlation, the share of every node's variance that lies in 5 factors common to all columns.

## 0. Short answers

1. **The floor's correction (9.158 (10)).** Removing shared factors is the right operation and the arm as built is
   not the version to adopt. Given the true factors, the correlated worlds recover as the independent ones do (6.31
   and 6.25 of 8 at c = 0.5 and 0.9 against 6.24 at c = 0, six seeds). The built arm falls short of that for two
   reasons that can both be repaired: its count of 5 is fixed, and the count is decisive in both directions (3 of the
   5 removed is as bad as none, 8 loses half, and at c = 0 each component removed costs: 6.08, 5.58, 4.89, 3.92, 2.22
   for 0, 1, 2, 3, 5); and its bad cell comes from taking the components of the raw profiles, where strong modules
   outweigh the shared factors (on unit-length profiles the cell goes from 4.4 to 7.8 of 8). **An adaptive rule is
   the answer, but not one keyed to the participation ratio**, which reads 20 to 356 at c = 0 and so cannot say that
   columns are independent. A statistic that asks the floor's own question does: R, the median squared cosine over
   node pairs against its value for independent columns, is 0.98 to 1.03 in all 72 worlds at c = 0 and 2.2 to 199 at
   c > 0. Removing unit-length components until R ≤ 1.25 removes none at c = 0 and five at c > 0, and on fresh seeds
   recovers 6.39 / 6.14 / 6.28 of 8 at c = 0 / 0.5 / 0.9, against 6.39 / 6.14 / 6.31 with the true factors, 6.39 /
   1.89 / 0.67 for the ruled floor and 2.19 / 5.47 / 5.42 for the built arm. Limits: World 1 and `local_peaks` only;
   and columns correlated as near-copies of each other need the other correction (n / R in the floor), which three
   worlds here illustrate and no arm tests (section 1).
2. **Pruning.** The evidence backs dropping the pruning step as proposed. Like for like it does not prefer grown
   modules to random connected groups (+0.014, sd 0.028, 13 of 18 worlds; −0.003 at P 300, +0.031 at P 1000, against
   +0.020 without pruning), it costs test AUROC (−0.040; lower in 17 of 18), it loses planted modules and it removes
   true ones at P 300. The cost of (9) and (11) is ruled and is not what the run tested (section 2).
3. **Min-to-members** is not preferable to removal done right in any cell but one of 36, and there by 0.17 of a
   module. Against the built shared-factor arm it wins only where that arm's own faults are (c = 0 and the bad cell).
   Its one advantage is that it does not merge two modules through a shared node at n = 1000 (precision 0.97 against
   0.92), paid for by lower recall and by 41 to 52 small false modules a world with correlated columns (section 3).
4. **Seeds.** Nothing new in direction: `every_node` never recovers fewer and recovers a third of a module to one
   module more, from three to seven times as many modules and for no AUROC. Its one measured harm belongs to the
   pruning. The seed arms have not been compared under any removal of shared factors (section 4).

## 1. The floor's correction for correlated columns (9.158 (10))

World 1 and `local_peaks` only, n floor, centroid admission; no resamples, no head, no World 2. "Seeds 0 to 2" are
the page's 108 worlds; "seeds 3 to 5" are 108 worlds built for this pass. This pass's rebuild gives the page's counts
for the centroid arm and for the shared-factor arm in all 108 worlds (no mismatch), so the arms below differ from the
page's only in which directions are projected out.

### 1.1 Is removal the right operation? Yes: with the true factors it restores the independent case

In World 1 the correlated columns are 5 factors that every node, background included, carries. Projecting the world's
own 5 factors out of every profile (the `oracle` arm, which the rule could not do on real data) and growing by the
ruled rule on what is left:

| mean recovered of 8 (precision), six seeds, 72 worlds a column | c = 0 | c = 0.5 | c = 0.9 |
|---|---|---|---|
| ruled rule (centroid, n floor) | 6.24 (0.97) | 2.00 (0.44) | 0.75 (0.23) |
| true factors removed | 6.24 (0.97) | 6.31 (0.97) | 6.25 (0.96) |

With the factors gone the worlds at c = 0.5 and 0.9 are recovered as the world at c = 0 is, and the largest module
is 11 nodes on average where it was 250 and 371 (seeds 0 to 2). This is what the earlier reading said would be needed and could not
show ("only a similarity that sets the common factors aside could, and none was run"). So the failure of (10)'s
floor in these worlds is not a wrong number of columns: the floor is right for the residual and wrong for the raw
profile.

### 1.2 The arm as built: the count of components is decisive in both directions

The built arm removes the top 5 principal components whatever the world. Sweeping the count (seeds 0 to 2, mean
recovered of 8 over 36 worlds; the largest module's mean size in brackets):

| components removed | 0 | 1 | 2 | 3 | 5 (the built arm) | 8 | 13 |
|---|---|---|---|---|---|---|---|
| c = 0 | 6.08 (10) | 5.58 (12) | 4.89 (14) | 3.92 (14) | 2.22 (13) | 0.00 (2) | 0.00 |
| c = 0.5 | 2.11 (250) | 2.11 (249) | 2.33 (246) | 2.56 (231) | 5.42 (16) | 2.89 (29) | 0.00 |
| c = 0.9 | 0.83 (371) | 0.61 (379) | 0.36 (408) | 0.22 (435) | 5.50 (14) | 3.17 (20) | 0.00 |

- Too few is as bad as none: with 3 of the 5 removed the runaway is intact (largest module 231 and 435). Too many
  removes the modules themselves: at 8 half the recovery is gone, at 13 all of it. At c = 0 there is nothing shared,
  so every component removed is a module's driver or noise, and each one costs.
- So the built arm's 7 to 8 of 8 at c > 0 depends on the arm having been given the world's own number, 5, and its
  cost at c = 0 (2.22 against 6.08) is the cost of applying that number where it is wrong. **The arm cannot be
  adopted with a fixed count**: on real profiles nobody knows the count, and the table says an error of two either
  way loses most of the benefit.

### 1.3 The one bad cell is how the components are taken, not the removal

The built arm takes the principal components of the raw candidate profiles. A node with a large response then counts
for more, and at noise 0.5 the members of a planted module are the largest profiles in the world. There the top 5
raw components hold 0.88 to 0.90 of the true shared subspace at c = 0.5 (0.976 or more in every world at noise 1 and
2), the fifth raw eigenvalue is only 1.8 to 2.8 times the sixth, and the arm removes part of the modules and leaves
part of the factors. Taking the components of the profiles scaled to unit length, so that a node counts once
whatever its size, as it does in the cosine:

| noise 0.5, c 0.5 or 0.9, n 300 or 1000 (24 worlds, six seeds) | recovered of 8 | precision | largest module |
|---|---|---|---|
| ruled rule | 0.25 | 0.05 | 520 |
| built arm (raw components, 5) | 4.38 | 0.63 | 40 |
| unit-length components, 5 | 7.83 | 0.90 | 16 |
| true factors removed | 7.96 | 0.93 | 15 |

At c = 0.9 the raw components hold 0.992 of the subspace and still lose (5.7 and 3.7 of 8 at n = 300 and 1000, seeds
0 to 2, against 8.0 and 8.0): at n = 1000 the floor is a cosine of 0.113, and a hundredth of a factor that
every node shares is enough to pass it. Over all cells at c > 0 with n from 100 (six seeds), the built arm recovers 6.20,
the unit-length version 7.04 and the true factors 7.11.

### 1.4 What can say that the columns are correlated: not the participation ratio

The suggestion was to remove shared factors only when the columns are correlated, keyed to the participation ratio
the check already computes. The page's values of it (the JSON's `effective_columns`, 36 worlds per row):

| | participation ratio, range | n = 30 | n = 100 | n = 300 | n = 1000 |
|---|---|---|---|---|---|
| c = 0 | 19.5 to 355.9 | 19.5 to 28.7 | 38.0 to 85.2 | 46.3 to 194.7 | 56.9 to 355.9 |
| c = 0.5 | 9.2 to 19.5 | 9.2 to 12.8 | 12.6 to 17.0 | 13.2 to 18.7 | 14.4 to 19.5 |
| c = 0.9 | 4.8 to 6.1 | 4.8 to 5.5 | 5.6 to 6.0 | 5.6 to 6.0 | 5.7 to 6.1 |

With independent columns it reads 57 of 1000 when the modules are strong, and as a share of n it runs from 0.06 to
0.96 at c = 0 against 0.01 to 0.43 at c = 0.5. The two overlap; the only thing separating c = 0 from c = 0.5 in this
grid is the bare value 19.5, which both reach, and a world with a little less correlation than 0.5 would sit inside
the independent range. The reason is the one the earlier reading gave (its section 1.3): the ratio counts the planted
modules as dependence and is capped by the number of nodes. **So the participation ratio cannot be the key.**

What the floor's derivation needs to know is narrower: whether two unrelated nodes' profiles are as dissimilar as
two independent vectors of n entries would be. That can be measured directly. Let **R** be the median, over all
pairs of candidate nodes, of the squared cosine of their profiles, divided by the median that independent profiles
of n columns would give. The median is used because pairs inside one module are 0.2% of the pairs here and should
not move it. R = 1 means unrelated nodes look unrelated; n / R is the number of independent columns as a pair of
unrelated nodes sees them. Measured (this pass, all six seeds):

| | R before any removal | n / R at n = 30, 100, 300, 1000 | R with the first 4 unit-length components removed | with 5 | with 8 |
|---|---|---|---|---|---|
| c = 0 (72 worlds) | 0.983 to 1.029 | 30, 100, 300, 1000 within 3% | | | |
| c = 0.5 (72) | 2.17 to 49.2 | 13, 19, 20, 22 | 1.11 to 10.9 | 0.99 to 1.16 | 0.98 to 1.17 |
| c = 0.9 (72) | 5.95 to 199 | 4.7, 5.1, 5.1, 5.2 | 3.57 to 255 | 1.00 to 1.17 | 0.99 to 1.15 |

R reads 1 at c = 0 at every noise level and every n, where the participation ratio read anything from 20 to 356. At
c > 0 it is far from 1 until the fifth component is out, drops to about 1 there, and stays flat afterwards.

### 1.5 A rule that takes its count from R, tested on fresh worlds

The rule (`median_rule_125` in the probe): take the principal components of the unit-length candidate profiles;
remove them one at a time, in order, until R ≤ 1.25 on the residual; grow by the ruled rule on the residual with the
ruled floor. When R is at most 1.25 to begin with, nothing is removed and the rule is the ruled one unchanged.

How the threshold was set, so the test can be read for what it is: after computing R (and no recovery) on seeds 0 to
2. No threshold puts every one of those worlds at the true count, because the largest R with 5 removed (1.158) is
above the smallest with 4 removed (1.111, at n = 30). Two values were fixed before anything else was run: 1.25, which
errs by stopping one short at n = 30, and 1.15 as a check on sensitivity. Seeds 3 to 5 were built afterwards.

Mean recovered of 8 (precision), 36 worlds per entry:

| | seeds 0 to 2: c = 0 | c = 0.5 | c = 0.9 | seeds 3 to 5 (fresh): c = 0 | c = 0.5 | c = 0.9 |
|---|---|---|---|---|---|---|
| ruled rule | 6.08 (0.96) | 2.11 (0.45) | 0.83 (0.23) | 6.39 (0.98) | 1.89 (0.42) | 0.67 (0.22) |
| built arm (raw, 5) | 2.22 (0.80) | 5.42 (0.89) | 5.50 (0.90) | 2.19 (0.78) | 5.47 (0.91) | 5.42 (0.91) |
| true factors removed | 6.08 (0.96) | 6.47 (0.97) | 6.19 (0.95) | 6.39 (0.98) | 6.14 (0.97) | 6.31 (0.96) |
| **R ≤ 1.25 rule** | 6.08 (0.96) | 6.25 (0.96) | 6.22 (0.94) | 6.39 (0.98) | 6.14 (0.98) | 6.28 (0.97) |
| R ≤ 1.15 rule | 6.08 (0.96) | 6.28 (0.96) | 6.22 (0.94) | 6.39 (0.98) | 6.06 (0.97) | 6.11 (0.95) |
| R ≤ 1.25, floor at n − k | 6.08 (0.96) | 6.08 (0.96) | 6.11 (0.95) | 6.39 (0.98) | 6.00 (0.98) | 6.08 (0.97) |
| min-to-members (section 3) | 5.17 (0.98) | 4.44 (0.89) | 3.14 (0.71) | 5.36 (0.99) | 4.50 (0.89) | 3.33 (0.72) |

- **On the fresh seeds the rule removes nothing in 36 of 36 worlds at c = 0 and five components in 36 of 36 at c =
  0.9; at c = 0.5 five in 28 and four in 8, all eight at n = 30.** At c = 0 it is therefore the ruled rule, world for
  world: the cost of the built arm under independent columns is gone, not reduced. Stopping one short at n = 30 costs
  nothing measurable: in the 14 worlds of the six seeds where it happens the rule recovers 3.14, and so do five
  unit-length components and the true factors.
- At c > 0 it matches the true factors: against them it recovers more in 3, the same in 64 and fewer in 5 of the 72
  fresh worlds (mean 0.00 and −0.03 of a module at c = 0.5 and 0.9). Against the ruled rule it recovers more in 59
  of those 72 and fewer in 3 (+4.25 and +5.61 modules).
- **The threshold has to leave room.** At 1.15 the rule runs past five in 3 of the 72 fresh worlds (to 7 or 8, all
  at noise 0.5, n = 1000, where R settles near 1.15) and recovers 6.7 and 6.0 where 1.25
  recovers 8.0 and 8.0. A rule that does not stop removes modules (section 1.2), so the failure to guard against is
  running on, not stopping one short.
- **The floor is left at n.** Recomputing it for the n − k columns that remain is the tidier reading and recovers a
  little less (−0.14 to −0.19 of a module at c > 0, fewer in 8 of 72 fresh worlds and more in none), most of it at
  n = 30. The evidence does not ask for it.

How sure. The direction of every comparison in the table holds on the design seeds and on the fresh ones separately,
and the fresh seeds reproduce the design seeds' means within 0.35 of a module. Each entry is 36 worlds. What the test
does not make sure of is below.

### 1.6 What this does not show

1. **Only one kind of correlated column.** World 1's correlation is a few factors that every node shares, which is
   the kind a principal component removes. Columns can also be correlated by being near-copies of each other, as the
   responses to drugs of one class would be, without any node resembling another more than it should. This pass
   built three such worlds (the check's world at c = 0, noise 1, with 75 distinct columns each repeated four times,
   n = 300; not an arm of the check). There R is 4.04 before any removal and n / R is 74.1 to 74.2, the true 75; but
   removing components does not lower it (4.04 rising to 4.58 after 12), so the rule above runs to its limit and
   does harm (4, 5 and 7 of 8 recovered, 29 to 41 false modules of two or more). The other correction works there:
   nothing removed and the floor of (10) computed with n / R columns gives exactly what the 75 distinct columns give
   alone (8, 7, 7 of 8; precision 1.00, 1.00, 0.88; no false module), where the ruled floor at n = 300 gives 8, 7, 6
   with precision 0.81, 0.86, 0.69 and 21 to 26 false modules. So "correlated columns" is two faults with two
   repairs, and R tells them apart by whether removal brings it down. A rule that does both (remove while that lowers
   R to the threshold; otherwise remove nothing and use n / R in the floor) is what the two results point to. It has
   not been run as one rule, and its second half rests on three worlds.
2. **World 1, `local_peaks`, centroid admission, one growth per world.** Not run: `every_node` seeds; World 2, where
   co-movement comes from propagation and there is a head to read the modules; the bootstrap resamples, so nothing is
   known about the stability of modules grown on a residual; overlap beyond the two shared nodes.
3. **The threshold and the limit on the count are set on this grid.** R with the right count removed reaches 1.17
   here (strong modules, n = 1000). A world whose residual sits above 1.25 would run to the limit. The guard in point
   1 (stop when removal no longer lowers R) covers that case in principle and is untested.
4. **The count that matters may be the ratio of nodes to columns.** At n = 30 with 600 nodes the shared factors are
   only 1.1 to 5.4 times the largest eigenvalue that chance gives, against 13.6 to 40 at n = 1000. The project's
   graph has far more nodes than these worlds and the number of its profile columns was not looked up for this pass,
   so which end of this grid it resembles is not known here.
5. **Whether the project's profiles have shared factors, near-copy columns, both or neither is not known.** R on the
   real profiles would say: it costs one pass over the node pairs and needs no planted truth. That is a measurement
   on the current graph and encoder, which this pass did not have.
6. **What is removed is removed from the similarity only.** In these arms the seeds and the cosine read the
   residual; a module's members and signs are then what the head would read on the unchanged response. A factor that
   every node carries may be real physiology (the response of the whole network to any perturbation); setting it
   aside when asking which nodes belong together does not say it is noise, and it cannot tell one pathway from
   another. Under the project's rule that the version closest to physiology is used, this is the justification that
   would need recording with the decision, since the plain reading of (8) is the cosine of the profiles as they are.

### 1.7 Recommendation on (10)

Recommended, not ruled:

- **Do not adopt the shared-factor arm as built** (five raw components, always). Its benefit depends on knowing the
  count and its cost under independent columns is the whole of the recovery lost by a wrong count.
- **Adopt the operation in an adaptive form**: measure R; if it is near 1 leave the ruled floor alone; otherwise
  remove principal components of the unit-length profiles until R is near 1. On fresh worlds this equals the ruled
  rule under independent columns and equals the removal of the true factors under shared ones. The count is decided
  by R, not by the participation ratio and not by a fixed number.
- **Treat the near-copy case as the second half of the same correction** (n / R in the floor when removal does not
  bring R down), and have it built and tested as an arm before it is relied on.
- **Before ruling, two runs would settle what this pass could not**: the adaptive rule as an arm of the check itself
  (both seed arms, the resamples, World 2 with the head), and R measured on the project's own profiles once they
  exist.

## 2. Pruning: with the fair control, does it earn its place?

World 2 only (18 worlds: kappa 1, 2, 4; 300 and 1000 training perturbations; seeds 0 to 2), centroid admission, the
page's JSON; the differences are taken world by world (`growth_reading_2026-12-04_json_tables.txt`). "Pruned" is
9.158's proposal as the check implements it: one pass at a fixed head, then a refit.

Test AUROC, `local_peaks`, n floor, mean over the 8 symptoms and the 3 seeds:

| kappa | P | true modules | grown | random groups | grown, pruned | random, pruned | modules: grown → kept (random kept) | recovered of 8: before → after |
|---|---|---|---|---|---|---|---|---|
| 1 | 300 | 0.782 | 0.714 | 0.701 | 0.626 | 0.637 | 74.3 → 5.7 (5.0) | 2.3 → 0.7 |
| 1 | 1000 | 0.786 | 0.718 | 0.697 | 0.685 | 0.653 | 64.0 → 7.7 (6.7) | 2.0 → 1.7 |
| 2 | 300 | 0.779 | 0.723 | 0.695 | 0.666 | 0.654 | 82.3 → 6.7 (6.7) | 4.0 → 2.7 |
| 2 | 1000 | 0.782 | 0.739 | 0.722 | 0.728 | 0.699 | 78.7 → 9.7 (9.7) | 3.7 → 3.0 |
| 4 | 300 | 0.775 | 0.704 | 0.684 | 0.653 | 0.663 | 81.7 → 9.3 (10.0) | 6.0 → 3.7 |
| 4 | 1000 | 0.779 | 0.724 | 0.704 | 0.722 | 0.689 | 85.0 → 12.7 (15.0) | 6.3 → 5.7 |

Differences over the 18 worlds, mean (sd of the 18; worlds where positive):

| arm | grown − random, unpruned | grown − random, both pruned | at P 300 | at P 1000 | pruned − unpruned (grown) |
|---|---|---|---|---|---|
| `local_peaks`, n | +0.020 (0.021; 14) | +0.014 (0.028; 13) | −0.003 (0.020; 4 of 9) | +0.031 (0.025; 9 of 9) | −0.040 (0.031; 1) |
| `local_peaks`, effective n | +0.016 (0.018; 15) | +0.006 (0.028; 10) | +0.003 (0.024; 5 of 9) | +0.009 (0.033; 5 of 9) | −0.029 (0.025; 2) |
| `every_node`, n | +0.004 (0.012; 10) | −0.009 (0.034; 7) | −0.018 (0.028; 3 of 9) | +0.000 (0.038; 4 of 9) | −0.044 (0.033; 1) |
| `every_node`, effective n | +0.003 (0.013; 11) | −0.012 (0.027; 6) | −0.017 (0.034; 3 of 9) | −0.007 (0.017; 3 of 9) | −0.024 (0.028; 4) |

What the numbers say:

- **The fair control confirms the earlier reading's own control.** That reading measured +0.007 (sd 0.032) with its
  own random pool; the page now gives +0.014 (sd 0.028) for the same arm, and +0.006, −0.009 and −0.012 for the other
  three. The page's former +0.075 and +0.117 are gone in every arm.
- **Pruning does not make grown modules better than random ones.** In three of the four arms the pruned difference is
  within one standard deviation of zero and no larger than the unpruned one. The one place a pruned grown set beats a
  pruned random set consistently is `local_peaks`, n floor, at P 1000: +0.031, in 9 of 9 worlds, against +0.019 in 6
  of 9 without pruning. That is the only cell in the run that speaks for the pruning, it is one arm of four at one
  training size, and it is the size of the unpruned difference. At P 300 the same arm's unpruned advantage (+0.021, 8
  of 9) is gone after pruning (−0.003, 4 of 9).
- **Pruning costs test AUROC in every arm**: −0.024 to −0.044 on the grown modules, lower in 14 to 17 of 18 worlds;
  for `local_peaks`, n it is −0.065 at P 300 (0 of 9 higher) and −0.015 at P 1000 (1 of 9 higher). It moves the grown
  modules further from the true ones (true minus grown: +0.060 without pruning, +0.100 with).
- **What it keeps is set by the labels and the price, not by the growth.** A random pool of the same sizes is pruned
  to the same count (5.0 to 15.0 against 5.7 to 12.7), and the planted modules recovered among the kept fall in every
  cell (2.0 to 6.3 before, 0.7 to 5.7 after). With `every_node` at kappa 4, where growth recovers most (7.0 and 6.7),
  pruning leaves 1.0 and 3.3.
- **It removes true modules when they are given**, at P 300: 5, 5, 6; 5, 6, 8; 7, 7, 7 of 8 kept by seed at kappa 1,
  2, 4; all 8 at P 1000.

So, to the question as put: after pruning, a grown set is not told from a pruned random connected set at P 300, and
is +0.03 better in one arm at P 1000, which pruning did not create. What pruning does deliver is the count: 6 to 13
modules in place of 64 to 85 (`local_peaks`). It delivers it for random groups equally, at a cost in AUROC, and the 6
to 13 kept are not the 8 planted.

**Recommendation: the evidence backs dropping the pruning step as proposed** (the removal of modules by the bits each
adds to the training labels' likelihood against its price). No measure in the run improves under it except the
number of modules, and three get worse (test AUROC, planted modules recovered, true modules kept at P 300).

What that recommendation does not cover, so that it is not read too widely:

- **The cost itself is ruled, and is not what failed.** 9.158 (9) allows one-node modules because "each module should
  also have a cost for its existence according to MDL", and (11) counts the nonzero links in that cost. The run tests
  one way of acting on the cost, a separate pass that deletes modules by a likelihood test; it does not test the cost
  inside training. Under (16) a link can be exactly zero, so a module all of whose links have closed predicts nothing
  and can be dropped with no test at all. Inference, not run: that is a pruning the head does by itself, and it may
  make a separate step unnecessary rather than merely unproven.
- **If the step is dropped, something else has to carry the count.** Without it `local_peaks` hands the head 64 to
  85 modules in World 2 and about 73 in World 1, of which about 65 are single nodes; `every_node` hands it 137 to
  520. The run says the head's AUROC does not suffer from that many (0.704 to 0.739 unpruned), but the nosology and
  the reading of modules do not want hundreds.
- **The test is weak in the direction of finding a benefit.** In World 2 the head barely tells grown from random
  modules even without pruning (+0.02), so a pruning that worked would have had little to show it with; the check
  prunes once at a fixed sigmoid head with a link counted as open above 0.5, where the design prunes one module at a
  time within an epoch with hard-concrete links; and the price as set removes true modules at P 300. Three seeds.
  The evidence is that the proposal shows no benefit here, not that no label-based pruning could.

## 3. The min-to-members arm: is it ever preferable to shared-factor removal?

World 1 and `local_peaks` only. The arm admits a node only if its smallest |cosine| with any current member clears
the floor.

- **Against the built shared-factor arm (the page, seeds 0 to 2)** it recovers more in 27 of 36 worlds at c = 0 (mean
  +2.94 modules) and fewer in 18 and 21 of 36 at c = 0.5 and 0.9 (−0.97, −2.36). The cells where its mean is higher
  are every cell at c = 0 that recovers anything, and noise 0.5 at c = 0.5 or 0.9 with n = 300 or 1000 (7.3, 7.7,
  6.7, 5.3 against 4.3, 2.3, 5.7, 3.7). Those are exactly the two places where the built arm is at fault: the wrong
  count at c = 0 (section 1.2) and the raw components in the bad cell (section 1.3).
- **Against removal with those two faults repaired (the R ≤ 1.25 rule, section 1.5)** it recovers more in 0, 1 and 0
  of the 36 fresh worlds at c = 0, 0.5 and 0.9, and fewer in 12, 19 and 29 (−1.03, −1.64, −2.94 modules). Over the
  six seeds its cell mean is higher in one cell of 36 (noise 0.5, c = 0.5, n = 1000: 7.67 against 7.50).
- **It does not repair the fault it is compared on.** With correlated columns it stops the giant module (largest 13
  nodes against 405 on average at c > 0 with n from 100, six seeds) but grows many small false ones: 40.9 and 51.6 modules of two or more nodes
  holding no planted member a world at c = 0.5 and 0.9, against 14.6 and 13.6 for the ruled rule and 0.5 and 0.2
  for the adaptive removal. Two background nodes that share the common factors pass a pairwise test as easily as
  they pass a test against a centroid; the rule only keeps such groups small. Its precision falls to 0.56 to 0.61 at
  c = 0.9, n = 1000.
- **Under independent columns it is the ruled rule with a higher bar**, since a member must resemble every other
  member and not their average: recovered 5.26 against 6.24 of 8 (six seeds), recall 0.65 against 0.79, and the cost
  falls where members are weakest (noise 2, n = 300: 2.3 and 2.7 against 7.0 and 7.3).
- **Its one advantage**: at c = 0 and n = 1000, where the ruled floor is low enough that two modules sharing a node
  are grown as one (the earlier reading, section 1.1), it keeps them apart: precision 0.97 against 0.92 and the
  largest module 10 against 14 (18 worlds). It pays for that in the overlap (9) asks for: the shared node is in both
  best matches in 0.44 of pairs against 0.67 at c = 0 (0.86 against 1.00 at n = 1000), and in 0.22 to 0.24 against
  the adaptive removal's 0.64 to 0.65 with correlated columns.

Inference, not measured: a pairwise rule assumes that every member of a module resembles every other. A module whose
members co-move along a chain, each with its neighbours more than with the far end, is the case a pathway under
propagation would give, and a centroid tolerates it where a minimum over members does not. The arm was not run in
World 2, which is the world that would show this.

**Recommendation: not as the admission rule, and not as the correction for (10).** It is preferable to the
shared-factor arm only as built. What it does show is worth keeping apart from the arm: the merging of modules
through a shared node at large n is a real effect of a floor that falls with n, and a pairwise condition stops it.
If that merging turns out to matter, it is a separate question from correlated columns and has other answers (a
floor that does not fall without limit, which the earlier reading raised).

## 4. Seeds: `local_peaks` against `every_node`

The owner is not ruling the seeds yet; this section says what the rerun adds. Centroid admission only: the two new
arms were grown with `local_peaks` alone, so nothing here says how the seed arms compare under shared-factor removal.

- **World 1 (108 worlds).** `every_node` recovers at least as many planted modules as `local_peaks` in every world,
  under either floor. With the n floor it recovers more in 8, 10 and 3 of the 36 worlds at c = 0, 0.5 and 0.9 (mean
  +0.31, +0.33, +0.11 modules) and the same in the rest. At c = 0 the cells where it gains are the marginal ones
  (noise 1, n = 30: 4.7 against 3.3; noise 2, n = 1000: 8.0 against 7.0) and its modules of two or more nodes with no
  planted member number 0.0 to 1.3 a world against 0.0 to 0.3.
- **World 2 (18 worlds), unpruned.** `every_node` recovers +0.72 more of 8 with the n floor (more in 11 of 18) and
  +1.22 with the effective-n floor (14 of 18), from 255 and 320 modules against 78 and 82. The head's test AUROC is
  the same (−0.000, sd 0.013, with the n floor; +0.006, sd 0.017, with the effective-n floor).
- **World 2, pruned.** The order reverses: after pruning `every_node` keeps fewer planted modules than `local_peaks`
  (−0.56 and −1.00 of 8), and at kappa 4 far fewer (1.0 against 3.7 at P 300, 3.3 against 5.7 at P 1000, n floor),
  because the pruning keeps its single nodes (the earlier reading, section 6.4).

What the rerun says, and it is the same as before the fixes: the fixed labels and the fixed control change no
direction here. `every_node` never loses a planted module and finds a third of a module to one module more; it pays
with three to seven times as many modules, most of them near-duplicates in World 2, and no gain in AUROC. Two things
are new. First, the one measured harm of `every_node` (recovery after pruning) belongs to the pruning: if the pruning
step is dropped (section 2), that harm goes with it, and what is left against `every_node` is the count of
near-duplicate modules, which identical-set removal does not touch. Second, the seed choice is small beside the
floor's: the largest seed effect in World 1 at c = 0 is 1.4 modules in one cell, against 7 to 8 modules for the admission
rule at c > 0 (section 1). So the run supports leaving the seeds unruled until the floor's correction is chosen, and
then running both seed arms under it, which has not been done.

## 5. What was looked for and not found, and what to hold loosely

- No fault was found in the rerun's three fixes as far as this pass rebuilt them: World 1's counts for the centroid
  and shared-factor arms reproduce exactly from the seeds (108 of 108 worlds for each), and the page's pruned
  control agrees with the earlier reading's independent one (+0.014 against +0.007, both within a standard deviation
  of zero).
- The engineering note's summary holds, with two readings added. Its "one bad cell" is a property of the arm's raw
  components and disappears with unit-length ones (section 1.3). Its "costs at c = 0 ... it removes 5 real
  directions" is right, and the sweep shows the same cost at c > 0 for a count that is too high (section 1.2).
- Everything in sections 1 and 3 is World 1, `local_peaks`, three or six seeds a cell, and a form of correlated
  column chosen by the session that built the check. The adaptive rule was shaped on the same kind of world it was
  tested on, with fresh seeds but not a fresh kind of world; the one other kind tried (near-copy columns) broke its
  first half, which is the reason section 1.6 lists it first.
- Nothing here is measured on the project's graph.
