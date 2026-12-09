> **Note by the session that committed this record, 30 November 2026** (not part of the Fable pass's text): committed at
> the owner's request ("yes push it and commit the Fable report too"). The pass wrote this report in the session's scratch
> space; the scripts and outputs it calls "beside this report" are in
> `docs/records/2026-11/planted_module_readouts_reading_2026-11-30/`, except `fits.json`, `fits2.json` and `fits3.json`
> (5.3 MB of fitted values together), which `fits.py`, `fits2.py` and `fits3.py` write again. Its progress log is
> `planted_module_readouts_reading_2026-11-30.progress.md`. Both are as the pass wrote them, apart from the model's version name. The set-readout report it cites by section
> (`.../scratchpad/fable_set_readouts_2026-11-30/report.md`) is not in the repository.

# Fable pass: reading the planted readout test for decision 9.158 (30 November 2026)

Model: Fable throughout; no fallback. No tracked file was edited. No page was fetched; the
literature cited is the session's set-readout report of the same day
(`.../scratchpad/fable_set_readouts_2026-11-30/report.md`, "the set-readout report"), by its section numbers.
No text addressed to an AI assistant was met.

**What every number here is measured on.** A synthetic graph built by
`experiments/run_planted_module_readout_test.py` (600 nodes, a ring with shortcuts), seeds 0 to 2. The run's numbers
are from `docs/generated/planted_module_readouts.json`, generated 30 November 2026 at commit 5ed39d1. Numbers marked
"this pass" were measured by this pass on the same worlds, 30 November 2026, with the tracked script at HEAD 6db1f75
(the script and the encoder are unchanged since 5ed39d1), by the scratch scripts beside this report. None of it is a
measurement on the project's graph (v5 or any other) or on the encoder, and none is evidence about them.

**Notation.** Spearman = the correlation between a readout's activation logit and the planted value z on the test
rows that reach the true module, mean over a kind's four modules; per-seed values are given as [seed 0, seed 1,
seed 2]. "300 rows" and "1200 rows" are the training sizes. With three seeds, "holds per seed" means the same sign in
all three worlds; it is not a significance test, and three worlds cannot support one.

## Short answers

1. **The readout.** The results support the menu alone as a predictor on four of its five statistics (Spearman 0.92
   to 1.00 per seed at churn 0, AUROC on reached rows at the planted ceiling), with three limits the seeds resolve:
   it does not select the median (0.59 to 0.68, 0 of 12 modules), its mixture weights do not identify the planted
   statistic except the maximum, and it has no even statistic. They do not support member weights as tested: no
   gain on the menu's kinds or on type_weighted (one cell of six), a contrast gain in two worlds of three ([0.98
   0.69 0.39] against [0.32 0.00 0.37]) that comes from one shared signed type weight and falls under churn, and a
   conjunction gain that is a sign gate imitating a magnitude. They do not support the convolution: no recovery
   gained, recovery of the menu's own kinds lost at churn 0 in all three worlds, and an AUROC gain under churn that
   is on unreached rows only. This pass found that the conjunction kind is mostly magnitude (type-blind mean |x|
   tracks it at [0.83 0.73 0.84], above every fitted readout) and that the menu plus two even statistics, with no
   member weights, recovers it at [0.82 0.74 0.84]. Unresolved by three seeds: the contrast under member weights,
   type_weighted, and every gain smaller than about 0.03.
2. **The reached offset.** It does not bear against 9.158 (3). The control's whole AUROC gap is a step the planted
   world puts at the reach boundary (a reached module with value 0 has a symptom rate of about 0.4, an unreached
   one 0.05); on reached rows the control and the menu are identical. A learned offset at |h| = 1e-10 would be the
   less physiological form (inference). What the result does point at is that signed statistics read an unreached
   module and a reached module whose members cancel as the same value, which an even statistic separates without a
   step.
3. **Churn.** The test's churn is random noise in which members are read, around correct modules of fixed identity.
   It says nothing about churn as exploration. Separated by this pass: training under churn costs the menu almost
   nothing (trained at 40% churn, read on true members, mean kind [0.99 0.99 0.94] against [0.95 0.98 0.93]); the
   fall in the run's tables is the scoring on a churned set (20% of members swapped gives about 0.72 to 0.80, 40%
   about 0.55, whatever the training). So churn in training is tolerated, and differing membership in the module
   that is finally read is costly; whether exploration is a benefit needs a test with wrong modules to improve. The
   conjunction rise does not hold per seed as one rise: 0 to 0.2 is seed 1 alone leaving a failed fit, 0.2 to 0.4
   is seeds 0 and 2, and it is a move toward a type-blind magnitude with no gain in AUROC.
4. **Limits.** Three synthetic worlds, one symptom per module, random churn around the truth, node type given as an
   input, a planted step at reach, one start for the mixture. Section 4.2 lists ten further measurements, smallest
   first; the ninth (wrong starting modules, re-formed against fixed) is the one the owner's churn question needs.

Every reading above that goes beyond a number is this pass's inference and is marked so where it is made.

## 0. Check of the session's account of the first run (0c18cff)

- **The control reproduces the first run's menu to the digit.** `menu_without_reached_offset` in the corrected run
  has the Spearman and AUROC of the first run's `menu` in every cell compared (for example mean kind, 300 rows, AUROC
  0.709 / 0.667 / 0.646 at churn 0 / 0.2 / 0.4 in both pages). So the menu's only change between the runs is the
  offset. Holds.
- **"The whole gap was the unreached perturbations."** Holds, and this pass can say where it comes from (section 2):
  the planted probability's AUROC is 0.783 over all test rows for the mean kind and 0.739 over reached rows only; the
  true z itself, scored under the value-0 rule with no fitting, gets 0.718 over all rows, about the control's fitted
  0.709 (this pass, `world_diag.json`).
- **"The convolution alone could tell reached from unreached."** Consistent with the pages: the first run's
  convolution AUROC on the menu kinds (0.770 mean, 0.770 maximum, 0.695 median, 300 rows, churn 0) is what the
  corrected `menu` with the offset gets (0.772, 0.801, 0.687). Its first-run lead was the offset, not the
  convolution.
- **Signed type weights started at exactly zero.** Consistent: type_contrast under member weights was 0.23 (0.20)
  in the first run and is 0.68 (0.24) in the corrected one (300 rows, churn 0).

## 1. The readout: what the results support for 9.158

Three seeds are three worlds; the 300-row and 1200-row fits of a seed share the world and the starting weights, so
they are not independent replicates. Training size changes almost nothing anywhere in the tables, so size is not
what limits any readout in this test.

### 1.1 The menu alone

| claim | evidence (kind, readout, churn, rows; per seed [s0 s1 s2]) | resolved by the seeds? |
|---|---|---|
| The menu recovers the value of four of its own five statistics. | mean, signed maximum magnitude, signed standard deviation, power mean; `menu`; churn 0; 300 rows: Spearman mean [0.95 0.98 0.93], max [1.00 1.00 1.00], sd 0.95 (sd over seeds 0.02), power 0.98 (0.01). AUROC on reached rows at the planted ceiling: 0.729 / 0.739, 0.757 / 0.757, 0.749 / 0.760, 0.757 / 0.762 (menu / planted; this pass). | Yes, all three. |
| It does not show the menu identifies which statistic a module uses. | The run's selection table: the largest mixture weight is on the planted statistic in 100% of max modules, and in 17%, 42%, 8% (300 rows) and 0%, 50%, 0% (1200 rows) of mean, sd and power-mean modules. On the true members, with no fitting, those four statistics track each other's planted value at 0.84 to 0.98 (this pass, `stat_diag.py`), so a wrong choice still scores 0.9. | Yes. |
| It does not recover the median, although the menu holds it. | median; `menu`; churn 0: Spearman [0.62 0.63 0.59] at 300 rows, [0.68 0.64 0.59] at 1200; planted statistic chosen in 0 of 12 modules at both sizes. The plain mean of the true members tracks the median at 0.64 (this pass), so the fit reads about the mean. The labels do separate them (AUROC on reached rows: true median 0.651, true mean 0.616; fitted menu 0.611). | Yes, all three, both sizes. |
| It cannot form "this member counts more". | type_weighted; `menu`; churn 0; 300 rows: [0.60 0.65 0.57], which is what the plain mean of all members gives (0.64, this pass). | Yes. |
| It cannot form a contrast between types. | type_contrast; `menu`; churn 0; 300 rows: [0.32 0.00 0.37]; AUROC 0.663 against planted 0.780. | Yes (low in all three; seed 2's AUROC 0.764 is the exception to look at). |
| It cannot form an unsigned magnitude. | type_conjunction; `menu`; every churn and size: Spearman within 0.06 of 0 in all 18 seed cells; AUROC 0.539 against 0.713. All five statistics are odd in x (signed), the planted value is even (built from absolute values), and the planted response signs are symmetric. | Yes. |

Reading (inference). The first two rows together say the menu works as a predictor on its own kinds but its mixture
weights are not a description of the module: except for the maximum, the statistic a module ends on is not the one
planted. That bears on any plan to report "this module's reduce is X". The set-readout report's Binkowski et al.
(section 11) suggest the weights of an ensemble of fixed readouts "might be further analyzed to assess the
contribution of each readout method"; this test is a case where that analysis would mislead. The median row is a
selection failure of the mixture as proposed (weights started near the mean, entmax annealed to sparsemax), not a
data limit, since 1200 rows do not help and the labels do separate median from mean; the report's LAF authors
describe the same difficulty for a fixed library, which "needs to be able to both learn the identity mapping and
select the correct aggregator among the candidates" (section 5). Whether another start or schedule selects the
median was not tested.

### 1.2 The menu with member weights

| claim | evidence | resolved? |
|---|---|---|
| Member weights change nothing on the menu's own kinds or on type_weighted. | `menu_and_member_weights` minus `menu`, AUROC, every churn and size: within 0.02 in every seed cell for the five menu kinds; type_weighted within 0.014 except one cell (below). Spearman slightly lower on the median (churn 0.2, 300 rows: [-0.11 -0.02 -0.05]; churn 0.4: [-0.09 -0.13 -0.09]). | Yes (no gain; a small loss on the median under churn in all three seeds). |
| They do not recover "this member counts more". | type_weighted; churn 0: 300 rows [0.58 0.68 0.55] against menu [0.60 0.65 0.57]; 1200 rows [0.60 0.91 0.58] against [0.59 0.70 0.58]. One cell of six recovers it (seed 1, 1200 rows). | Unresolved in the favourable direction: one cell of six; five of six show no gain. |
| They recover the type contrast in some worlds, through the signed type-weighted mean. | type_contrast; churn 0: 300 rows [0.98 0.69 0.39], 1200 rows [0.98 0.92 0.27], against menu [0.32 0.00 0.37] and [0.33 0.16 0.40]. AUROC gain over menu at 300 rows [+0.13 +0.11 +0.00]. The learned signed type weights (this pass): seed 0 [0.97 -0.89 -0.03 0.01], seed 1 [0.88 -0.45 0.07 -0.22], seed 2 [-0.23 0.21 0.32 0.34], near its random start with the planted signs reversed. | Unresolved: two worlds of three. In seed 2 nothing is gained at either size. |
| The contrast does not survive churn well. | type_contrast; member weights; 300 rows; churn 0 / 0.2 / 0.4: seed 0 0.98 / 0.76 / 0.54; seed 1 0.69 / 0.33 / 0.13; seed 2 0.39 / 0.01 / 0.07. Gain over menu at churn 0.2: [+0.57 +0.19 -0.40]. Part of this is training itself (read on true members, this pass: seed 0 0.98 / 0.90 / 0.80; seed 2 0.39 / 0.08 / -0.01). | Direction resolved (falls in all three); the gain over the menu under churn is unresolved (signs differ). |
| The gain on type_conjunction is a magnitude, not a conjunction. | See 1.4. Spearman 300 rows, churn 0 / 0.2 / 0.4: [0.48 -0.01 0.49] / [0.51 0.51 0.49] / [0.66 0.55 0.69]. | The gain over the menu is resolved from churn 0.2 up; what it is a gain of is the point of 1.4. |

Reading (inference). The only planted function the member weights add in this test is the contrast, and they add it
through the one part that is not a member weight in the usual sense: a single signed weight per node type, shared by
every module. The planted world is the easiest case for that part (all four contrast modules contrast the same two
types, and the node type is given as an input), and it still fails in one world of three by its starting values. The
non-negative weight network, the part the set-readout report's attention-pooling literature describes ("the
influence of each instance on the target is not necessarily equal", Set Transformer, section 6), learned in 8 of 9
fits a gate on the sign of the response that is nearly the same for all four node types (this pass; for example
seed 0, churn 0, weight at x = -2 / +2: type 0 0.00 / 12.25, type 1 0.00 / 7.83, type 3 0.00 / 0.02), not a weight
by member. It did not learn "type 0 counts more" where that was planted.

### 1.3 The menu with member weights and a convolution among members

| claim | evidence | resolved? |
|---|---|---|
| The convolution recovers no planted function the member weights miss. | Spearman, convolution minus member weights: type_weighted 300 rows churn 0 [+0.10 -0.16 +0.04]; type_contrast [-0.15 -0.79 +0.15] (300), [-0.50 -0.86 +0.02] (1200); type_conjunction churn 0 [-0.04 +0.58 -0.03] (the +0.58 is seed 1, where the member-weight fit failed, 1.4). | No gain resolved anywhere; on the contrast it is worse in two worlds of three. |
| At churn 0 it damages recovery of the menu's own kinds. | convolution minus member weights, Spearman, churn 0: max [-0.16 -0.27 -0.19] (300), [-0.32 -0.16 -0.12] (1200); sd [-0.13 -0.12 -0.13], [-0.35 -0.05 -0.11]; power mean [-0.08 -0.12 -0.16], [-0.26 -0.06 -0.11]. AUROC on max: [-0.03 -0.05 -0.02]. | Yes, all three seeds, both sizes. |
| Under churn 0.4 with 1200 rows its AUROC is a little higher. | convolution minus menu, AUROC, 1200 rows, churn 0.4: mean [+0.00 +0.04 +0.04], max [+0.04 +0.01 +0.04], median [+0.04 +0.01 +0.02], power [+0.04 +0.02 +0.04], type_weighted [+0.02 +0.01 +0.05]; no Spearman gain in the same cells (max [+0.05 -0.06 +0.06] against member weights). At 300 rows the signs are mixed. | Same sign in three seeds at 1200 rows only; what it is a gain of is tested in 2.3. |

Reading (inference). Nothing in this test supports the convolution for 9.158. Its one consistent gain is an AUROC
of 0.01 to 0.04 under the heaviest churn, without a gain in recovery of the planted value; section 2.3 reports
whether that gain is on the reached rows or on the reached-against-unreached step. The literature the session
gathered points the same way without settling it: interactions among elements matter when the answer depends on
them, and "such sets already had sufficient information for classification, diminishing the need to model complex
interactions among points" (Set Transformer, section 6); and the report found no study "where the pooled set's
membership changes during training" (section 11), so there is no published expectation for the churn cells.

### 1.4 The conjunction kind measures magnitude, and an even statistic recovers it better than member weights

The planted type_conjunction value is min(largest |x| over reached type-0 members, largest |x| over reached type-1
members). It is built from absolute values, so it is even in x; every statistic of the menu is odd. This pass
measured, on the three worlds and with no fitting (`world_diag.py`), how well summaries that ignore node type track
it on the true members (Spearman with z over reached test rows, mean over the kind's four modules, [s0 s1 s2]):

| type-blind summary of the reached true members | Spearman with planted conjunction z |
|---|---|
| mean of \|x\| | [0.83 0.73 0.84] |
| largest \|x\| | [0.82 0.75 0.85] |
| number of reached members | [0.77 0.84 0.85] |
| mean of the positive parts, max(x, 0) | [0.64 0.59 0.75] |
| best fitted readout in the run (member weights, churn 0.4, 300 rows) | [0.66 0.55 0.69] |

z is exactly 0 on 25%, 33% and 37% of the reached rows (one of the two types not reached), so a large part of its
ranking is "how much of the module was reached". The largest |x| alone, as a score, has AUROC [0.680 0.670 0.752]
against the planted probability's [0.701 0.677 0.760].

So no readout in the run comes as close to the planted conjunction as a summary that knows nothing about types. The
member-weight readouts get their 0.5 to 0.7 by the sign gate of 1.2: the weighted statistics read the positive
responses only, which is the fourth row of the table. Their logit's Spearman with the type-blind mean |x| rises with
training churn exactly as its Spearman with z does ([0.50 -0.02 0.52], [0.53 0.56 0.53], [0.68 0.68 0.81] at churn
0, 0.2, 0.4, read on true members), while the partial Spearman with z given mean |x| stays at [0.13 0.00 0.15],
[0.14 0.15 0.12], [0.13 0.11 0.22] (this pass, `fits_analysis.txt`).

A direct check (this pass; scratch class `MenuWithUnsigned` in `fits.py`: the `menu` readout with the reached
offset plus two even statistics over the reached members, mean |x| and largest |x|; no member weights, no
convolution; same loop, seeds and rows as the run):

| type_conjunction, 300 rows, churn 0 | Spearman, read on true members | AUROC, as the run scores it | planted AUROC |
|---|---|---|---|
| menu | [-0.01 0.01 -0.00] | [0.513 0.486 0.617] | [0.701 0.677 0.760] |
| menu and member weights | [0.48 -0.01 0.49] | [0.619 0.491 0.717] | |
| menu, member weights and convolution | [0.44 0.57 0.46] | [0.638 0.651 0.720] | |
| menu plus two even statistics | [0.82 0.74 0.84] | [0.677 0.670 0.753] | |

Under churn the even-statistic readout holds its recovery (trained at churn 0.4, read on true members [0.82 0.74
0.84]; read on members churned at 0.4, [0.78 0.69 0.79]); its mixture on the conjunction modules is entirely mean
|x| and largest |x|; and on the other seven kinds its AUROC at churn 0 and 300 rows is within 0.015 of the menu's (type_contrast 0.649
against 0.663). One cell goes the other way: trained at churn 0.4, seed 2, its recovery of the mean kind on true
members is 0.69 against the menu's 0.94. At 1200 rows, churn 0: [0.82 0.75 0.84], AUROC 0.702 against planted 0.713.

What this does and does not show (inference). It shows the run's type_conjunction row is evidence that the menu
lacks an even statistic, and is not evidence for member weights or for a convolution. It does not show that an
even statistic recovers a conjunction: the remaining gap (0.74 to 0.84 against 1) is the part that needs the types,
and no readout tested closes it. A planted kind that separates the two, for example a conjunction whose type-blind
magnitude is held equal, was not in the test.

### 1.5 Summary for the three options

- **The menu alone**: supported as a predictor for mean, signed maximum, signed standard deviation and power mean
  (three worlds of three, both sizes). Three limits are resolved by the seeds: it does not select the median; its
  mixture weights do not identify the planted statistic except for the maximum; it cannot express an even function
  of the responses.
- **The menu with member weights**: not supported as tested. No gain on the menu's kinds or on type_weighted (one
  cell of six); a gain on the contrast in two worlds of three, through the shared signed type weight and not
  through the weight network, falling under churn; the conjunction gain is the sign gate standing in for a missing
  even statistic.
- **The menu with member weights and a convolution**: not supported. No recovery gained; recovery of the menu's own
  kinds lost at churn 0 in all three worlds; a small AUROC gain under churn 0.4 at 1200 rows (2.3).
- **A fourth reading the results raise**: the menu with one or two even statistics. 9.158 (2) dropped the plain
  standard deviation because it is even ("it reports the same dispersion whichever way the field moves"). This test
  cannot say whether a module's symptom may depend on how strongly the module is perturbed whichever way it moves;
  that is a question of physiology for the owner, and under CLAUDE.md "Modelling" it is decided on its own case and
  not by this test. The test says only that, if it may, the ruled menu cannot represent it and member weights are a
  poor substitute. The plain standard deviation itself was not fitted here; mean |x| and largest |x| were.

## 2. The reached offset, and 9.158 (3) "module not reached has value 0"

### 2.1 The result

Without the offset (`menu_without_reached_offset`, which is 9.158 (3) as ruled) the AUROC over all test rows is
0.06 to 0.09 below the menu with the offset on the menu's kinds, in every seed (300 rows, churn 0, control / menu /
planted): mean 0.709 / 0.772 / 0.783; maximum 0.730 / 0.801 / 0.800; median 0.601 / 0.687 / 0.723; sd 0.738 /
0.775 / 0.786; power mean 0.739 / 0.797 / 0.804. Per seed for the mean kind: control [0.741 0.708 0.678], menu
[0.755 0.767 0.793]. Spearman on reached rows is unchanged (0.95 and 0.95), as it must be, since the offset is a
constant on those rows.

On the reached rows alone the two readouts are the same and both are at the ceiling (this pass, control / menu /
planted, AUROC over reached test rows): mean 0.729 / 0.729 / 0.739; maximum 0.757 / 0.757 / 0.757; sd 0.749 / 0.749
/ 0.760; power mean 0.757 / 0.757 / 0.762; median 0.607 / 0.611 / 0.651 (the median's shortfall is 1.1, not the
offset). The session's account holds.

### 2.2 Where the gap comes from: a step the planted world puts at the reach boundary

The planted activation is sigmoid(4 (z - q75) / sd) multiplied by "the module is reached", with q75 the 75th
percentile and sd the standard deviation of z over the rows that reach the module. This pass computed what that
gives at the boundary (`world_diag.py`, mean over each kind's 12 modules):

| kind | planted activation of a reached module whose value is exactly 0 | label rate, reached test rows with \|z\| < 0.1 sd | label rate, unreached test rows |
|---|---|---|---|
| mean | 0.42 | 0.41 | 0.06 |
| signed maximum magnitude | 0.42 | 0.42 | 0.06 |
| median | 0.46 | 0.45 | 0.05 |
| signed standard deviation | 0.40 | 0.40 | 0.05 |
| power mean | 0.41 | 0.40 | 0.04 |
| type_weighted | 0.45 | 0.44 | 0.04 |
| type_contrast | 0.45 | 0.43 | 0.04 |
| type_conjunction | 0.36 | 0.37 | 0.06 |

An activation of 0.42 at z = 0 means the 75th percentile of z lies only about a tenth of a standard deviation
above zero. A module that is reached with a response of no size therefore has a symptom rate of
about 0.4 in the planted world, and a module that is not reached has the leak, about 0.05. The value-0 rule gives
both the value 0, so it cannot tell them apart; the true z itself, scored under that rule with nothing fitted, has
AUROC 0.718 on the mean kind, about the control's fitted 0.709, against 0.783 for the planted probability. The
control's gap is this step and nothing else.

### 2.3 The same step explains the convolution's AUROC gains

In the first run the convolution alone could represent the step (its output bias shifts every reached member), which
is the session's account. In the corrected run its remaining lead, under churn 0.4 at 1200 rows (1.3), is again on
the unreached rows (this pass, `fits2.json`; convolution minus menu, AUROC, per seed):

| kind | all test rows | reached test rows only |
|---|---|---|
| mean | [+0.004 +0.037 +0.035] | [-0.002 +0.009 +0.013] |
| signed maximum magnitude | [+0.039 +0.014 +0.039] | [+0.008 -0.008 +0.020] |
| median | [+0.041 +0.014 +0.020] | [+0.004 -0.014 -0.004] |
| power mean | [+0.037 +0.015 +0.038] | [+0.012 -0.003 -0.004] |
| type_weighted | [+0.022 +0.014 +0.050] | [+0.005 -0.005 +0.008] |

Inference: under churn the offset fires on whether the churned set is reached, which is not always whether the true
module is; the convolution has more ways to estimate the latter. Read on the true members, the convolution trained
at churn 0.4 recovers the menu's kinds worse than the menu does (Spearman difference: mean [-0.12 -0.25 -0.15],
maximum [-0.21 -0.38 -0.30]).

### 2.4 Bearing on 9.158 (3)

The offset result does not bear against 9.158 (3) as ruled. Three steps, each marked.

1. Measured: the whole effect is the planted step of 2.2. It is a property of how the test world was planted (the
   multiplication by "reached", and a threshold that sits almost at zero), not of the readouts, and the docstring
   says as much ("Whether the model itself needs it is a question for 9.158, not settled here").
2. Inference, from the ruling's own terms: under 9.158 (3) a member is reached when |h| exceeds 1e-10, a value the
   row describes as a floor on numerical noise ("the rounding noise of the number format ... below which a response
   is not a response"). A learned offset keyed to "any member reached" would make the symptom probability jump when
   a response crosses 1e-10. A response of 1e-9 and no response are the same physiological event, so a jump there is
   the less physiological form, and under CLAUDE.md "Modelling" it would need a stated justification. The value-0
   rule is the continuous form: for the mean, maximum and power mean, a module reached with responses that shrink to
   nothing has a value that shrinks to 0, which is the unreached value.
3. Inference, and the one thing the result does point at: under 9.158 (3) with a menu of signed statistics, an
   unreached module and a reached module whose members move in opposite directions and cancel both read about 0.
   Those are different physiological states. The planted world exaggerates the difference into a step at reach, but
   the confusion itself does not depend on the step. It is the same gap as 1.4 (no even statistic): mean |x| is 0
   for an unreached module, small for a barely reached one and large for a strongly perturbed one whose signed mean
   cancels, with no step anywhere.

A check of point 3 (this pass, `fits3.json`: the menu plus the two even statistics, without the offset, 300 rows,
churn 0). On type_conjunction, whose planted value is even, the value-0 rule needs no offset: AUROC over all rows
[0.683 0.670 0.753], mean 0.702, the same as with the offset (0.700) and against planted 0.713. On the signed kinds
the even statistics do not close the control's gap (mean 0.713 against the control's 0.709 and the menu's 0.772;
maximum 0.730, 0.730, 0.801), which is expected: there the planted step is at reach whatever the magnitude, and
only an offset can represent that. So an even statistic repairs the confusion of point 3 where the truth is
continuous in magnitude, and nothing short of an offset repairs it where the truth is a step at reach; which of the
two the physiology is like is the owner's question, and this pass's inference in point 2 is that a step at 1e-10 is
not.

## 3. Churn

The owner's question: "for the purposes of both nosology and symptom ideal alleviation target identification, isn't
the churn a benefit?"

### 3.1 What the test's churn is

At every epoch each module has round(rho x 12) of its true members replaced by nodes drawn at random from the
nodes adjacent to the true module; the test rows are read on one more such draw. The true modules never change,
module k stays module k, the replacements are drawn around the truth every time (they do not accumulate), and
nothing in the model chooses or learns the membership. So it is noise in which members are read, around a fixed and
correct grouping. Two things are folded into every churn column of the run: training on noisy sets, and scoring on
a noisy set.

### 3.2 Separating the two (this pass)

Each model was read on the true members and on freshly churned members (five draws), whatever churn it was trained
at (`fits_analysis.txt`; 300 rows; Spearman, [s0 s1 s2]).

| kind, readout | trained at churn | read on true members | read at churn 0.2 | read at churn 0.4 |
|---|---|---|---|---|
| mean, menu | 0 | [0.95 0.98 0.93] | [0.74 0.72 0.72] | [0.56 0.56 0.53] |
| | 0.2 | [0.95 0.98 0.93] | [0.75 0.73 0.72] | [0.56 0.56 0.54] |
| | 0.4 | [0.99 0.99 0.94] | [0.79 0.74 0.73] | [0.62 0.58 0.56] |
| signed maximum, menu | 0 | [1.00 1.00 1.00] | [0.80 0.73 0.77] | [0.55 0.57 0.57] |
| | 0.4 | [0.95 0.95 1.00] | [0.78 0.73 0.78] | [0.56 0.56 0.62] |
| median, menu | 0 | [0.62 0.63 0.59] | [0.48 0.53 0.46] | [0.43 0.35 0.45] |
| | 0.4 | [0.65 0.75 0.61] | [0.50 0.63 0.47] | [0.45 0.45 0.45] |
| type_contrast, member weights | 0 | [0.98 0.68 0.39] | [0.75 0.47 0.34] | [0.44 0.30 0.30] |
| | 0.4 | [0.80 0.62 -0.01] | [0.70 0.45 -0.02] | [0.48 0.26 -0.01] |
| type_conjunction, member weights | 0 | [0.48 -0.01 0.49] | [0.49 0.00 0.51] | [0.53 -0.01 0.53] |
| | 0.4 | [0.61 0.56 0.73] | [0.62 0.56 0.72] | [0.64 0.55 0.69] |

What it shows.

- **The fall with churn in the run's tables is almost all the scoring, not the training.** A menu trained under
  40% churn and read on the true members recovers the planted value as well as one trained without churn (mean
  [0.99 0.99 0.94] against [0.95 0.98 0.93]). Any model read on a set with 20% of members swapped drops to about
  0.72 to 0.80, and with 40% to about 0.55, whatever it was trained on. Resolved by the seeds (all three, small
  spread).
- **Training under churn costs little for the menu, and slightly helps two kinds.** Mean and median are a little
  better on true members after training at churn 0.4, in all three seeds (median [+0.03 +0.12 +0.02]); the maximum
  is a little worse in two ([-0.05 -0.05 0.00]). These are differences of a few hundredths in three worlds;
  the direction for the median is the same in all three, its size is not resolved.
- **It costs the contrast**: member weights, trained at 0 against 0.4, read on true members, [0.98 0.68 0.39]
  against [0.80 0.62 -0.01].

### 3.3 Does it say anything about churn as exploration, as against instability of the final modules?

About exploration: nothing, by construction. Exploration means the grouping can move toward one that predicts
better or is truer; here the grouping is correct from the first epoch and every draw moves away from it at random.
There is no state in the test in which churn could find anything. A test of exploration needs a world where the
starting modules are wrong and re-forming can improve them (section 4).

About the two things the question joins, the test does separate them, and they come out differently (inference from
3.2):

- **Churn during training.** Tolerated. The readout's parameters learned on noisy sets are the parameters of the
  true module's function. That is a necessary condition for the owner's direction (modules that differ each epoch)
  and the test meets it, for the menu, with module identity held fixed. It is evidence that churn of this kind is
  not a harm to learning the readout; it is not evidence that it is a benefit.
- **Membership that differs when the module is read.** Costly, and by a known amount in this world: two sets that
  share 80% of their members give module values that agree at about 0.72 to 0.80 Spearman, and at 60% shared about
  0.55. For nosology and for naming a target, the module that is reported and read is the final one. If final
  modules differ by a fifth of their members between seeds, folds or epochs, they are not reading the same quantity.
  The same sensitivity is also the argument for the owner's side: if which members are in a module changes its
  value this much, then finding the right members is worth something, and a fixed wrong grouping would be wrong by
  as much. The test cannot say which of these dominates, because it never has a wrong grouping to improve.

The record's literature says the two can be had separately, and that the second needs its own procedure
(`docs/records/2026-11/module_supports_reformed_and_grown_2026-11-29.md`, part 2, read there and not re-read from
the sources by this pass): DeepCluster re-clusters every epoch and trains; cNMF reports a final set only by
consensus ("we run the factorization multiple times, filter outlier components ..., cluster the components over all
replicates combined, and take the cluster medians as our consensus estimates"; section 4); the nearest published
case, scBIG, found that "stable GRC-induced modules offer a more reliable structural prior than repeatedly adapting
clusters" (section 0); and Lange et al. found that grouping units by how they respond to inputs and by how they
affect outputs gives groupings with "little agreement" (section 4, abstract only). The last bears on the question's
two purposes: nosology groups by effect on symptoms and target identification by what responds to a perturbation,
and nothing here shows one churned grouping serves both. Part 3 of the record (the session's design notes, not
ruled) already proposes the separation: "Re-form during a first phase, then freeze membership and train to
convergence", with modules "reported by consensus across folds and seeds".

### 3.4 The rise of conjunction recovery with churn under member weights

The run's means, 300 rows: 0.32 (0.23), 0.50 (0.01), 0.63 (0.06) at churn 0, 0.2, 0.4. Per seed:

| rows | churn 0 | churn 0.2 | churn 0.4 |
|---|---|---|---|
| 300 | [0.48 -0.01 0.49] | [0.51 0.51 0.49] | [0.66 0.55 0.69] |
| 1200 | [0.58 0.04 0.59] | [0.61 0.59 0.57] | [0.66 0.56 0.73] |

It does not hold per seed as one rise. It is two different things.

1. **Churn 0 to 0.2 is one world's failed fit.** Seeds 0 and 2 are flat (0.48 to 0.51, 0.49 to 0.49; at 1200 rows
   0.58 to 0.61, 0.59 to 0.57). Seed 1 goes from about 0 to 0.5 at both sizes (which share the world and the start,
   so this is one case, not two). At churn 0 seed 1's shared weight network settled on a weight symmetric in the
   sign of the response (type 0: 11.5 at x = -2, 13.4 at x = +2), which leaves every weighted statistic odd in x and
   so blind to an even target; in the other eight fits at 300 rows it settled on the one-sided gate of 1.2 (this
   pass). So training noise moved one fit of three out of a solution that could not represent the target. That is a
   regularising effect of noise on one optimisation, in one world.
2. **Churn 0.2 to 0.4 is a real rise in two worlds, and it is a rise in magnitude, not in conjunction.** Seeds 0 and
   2 rise (+0.15, +0.20 at 300 rows; +0.06, +0.16 at 1200), seed 1 does not (+0.04, -0.03). It is an effect of
   training, not of scoring: trained at 0.4 and read on the true members the values are [0.61 0.56 0.73]. Over the
   same steps the logit's agreement with the type-blind mean |x| rises from [0.53 0.56 0.53] to [0.68 0.68 0.81],
   and its agreement with the planted value beyond mean |x| does not move (partial Spearman [0.14 0.15 0.12] to
   [0.13 0.11 0.22]). The weight network's gate becomes flatter over positive responses at churn 0.4, so the readout
   comes closer to a plain mean of positive parts, which by itself tracks the planted value at [0.64 0.59 0.75]
   (1.4). The prediction does not improve with it: AUROC at churn 0 / 0.2 / 0.4 is 0.619 / 0.636 / 0.653 in seed 0
   and 0.717 / 0.703 / 0.719 in seed 2.

What it indicates (inference). Not that churn helps a readout find a module's function. With the function it needs
missing from the menu, the member-weight readout approximates it by a gate, and noisier membership pushes that gate
toward a cruder, more even summary that happens to sit closer to this planted target. The readout that has the
even statistic is unmoved by churn in training ([0.82 0.74 0.84] at every training churn, 1.4). The one thing here
that is on the owner's side of the question is item 1: noise in training freed one fit from a bad solution. That
is the ordinary benefit of noise as a regulariser, seen once.

## 4. Limits, and the measurements that would settle the open points

### 4.1 What the test cannot speak to

- **The project's graph and encoder.** Everything is on a 600-node ring with shortcuts and a fixed five-hop linear
  response. Nothing here is a measurement on v5 or any release, and this pass attempted none. Reach in the test (a
  module is reached by 85% of perturbations, 58% of its members) is set by the ring and the hop limit.
- **Three worlds.** A seed fixes the world and the starting weights together, and the two training sizes share
  both. Differences that depend on one world (the contrast failing in seed 2, the conjunction failing in seed 1,
  type_weighted recovered once) cannot be attributed to the world or to the start.
- **One symptom per module and one module per symptom.** The noisy-OR never has to divide credit between modules,
  which is where a readout's errors and a churned membership would interact in the model.
- **Churn is random, around the truth, with identity given.** No clustering of profiles, no moving average, no
  matching of modules across epochs, no overlap between modules, no feedback from the loss to the grouping. The
  collapse and co-adaptation risks of the record's part 2 (sections 0 and 5) cannot occur.
- **Member weights are given their best case.** The node type that the planted functions depend on is an input,
  there are four types, and every contrast module contrasts the same pair. On the project's graph the feature a
  member's weight would depend on is not known, and one weight per node is what the direction removes.
- **The planted functions are few and partly confounded.** type_conjunction is mostly magnitude (1.4);
  type_weighted is tracked at 0.64 by the plain mean; mean, sd, power mean and maximum track each other at 0.84 to
  0.98, so the menu's five statistics are closer to two distinguishable ones here (the maximum-like group and the
  median).
- **The planted truth has a step at reach** (2.2), so every AUROC over all rows mixes recovery of the function with
  representing that step. Spearman on reached rows and AUROC on reached rows do not.
- **The mixture was tried with one start and one schedule** (weight 0.6 on the mean, entmax 1.5 annealed to
  sparsemax over 150 of 300 epochs), one learning rate, one channel, a threshold fixed at 1e-10, and labels planted
  with a link of 0.9 and symptom rates of 0.35 to 0.40 (this pass); how that compares with the project's labels was
  not checked.
- **Nothing about what a module means.** The test scores recovery of a planted value; it has no nosology and no
  targets, so it cannot score either purpose in the owner's question directly.

### 4.2 Further measurements, smallest first

1. **Put a type-blind baseline row in the run's tables**: for each kind, the Spearman and AUROC of the best
   statistic of the true members that uses no node type and no fitting (as `stat_diag.py` and `world_diag.py` do
   here). It shows at a glance which planted kinds test what they are named for. Minutes.
2. **Report AUROC on reached rows beside AUROC on all rows**, or plant the truth without the step (activation a
   function of z alone, unreached being z = 0). It removes the offset from every comparison. Minutes.
3. **Add even statistics to the test as a fifth readout** (done here in scratch, three seeds; it belongs in the
   tracked script if the owner wants it on record), including the plain standard deviation that 9.158 (2) dropped,
   since that is the one the ruling names. Settles whether 1.4 holds for that statistic too.
4. **The median.** Fit the menu on the median modules from other starts (weight on the median, uniform weights)
   and without annealing to sparsemax. Settles whether the menu as proposed can select a statistic that is in it, or
   whether the start near the mean decides the outcome. Twelve to twenty fits.
5. **Train-churn by read-churn in the tracked run** (3.2 did it for two readouts at 300 rows), so the published
   churn columns stop mixing the two.
6. **More worlds, with the world seed and the starting-weight seed varied separately** (ten worlds by three
   starts). Settles the three unresolved cells: the contrast under member weights (two of three), type_weighted
   (one of six), and whether seed 1's churn-0 failure is the world or the start.
7. **A conjunction that magnitude cannot fake** (one whose type-blind magnitude is held equal between the rows
   where it is on and the rows where it is off), and **contrasts between different type pairs in different
   modules**. Settles whether any readout here, the convolution included, recovers a function that truly needs
   which member is which. Until then the test has not shown such a function recovered by anything except the
   contrast through one shared type vector.
8. **More than one module per symptom**, so the noisy-OR has to share credit.
9. **Churn as exploration**: start each world from wrong modules (the true ones with a fixed fraction of members
   swapped, or random connected sets) and compare three arms: membership fixed wrong, membership re-formed during
   training by an actual rule (profiles, a moving average, growth along edges), and membership fixed true; score
   both prediction and the overlap of the final modules with the planted ones, and the agreement of final modules
   across restarts. This is the only design in this list that can show churn to be a benefit, and it is the one the
   owner's question needs. It depends on a re-forming rule, which 9.158 leaves open.
10. **On the project's graph**, once a build is available to a session: how far the reached sets of real modules
    differ between epochs and restarts, and what share of a module's members can change before its value, read on
    real perturbations, stops agreeing with itself. 3.2 gives the figure for the planted world (20% changed, about
    0.72 to 0.80); nothing here says what it is on v5.

**Added 9 December 2026:** the set-readout report this record cites, which line 7 says is not in the repository, is
filed as `docs/records/2026-11/set_and_graph_readouts_literature_2026-11-30.md`.
