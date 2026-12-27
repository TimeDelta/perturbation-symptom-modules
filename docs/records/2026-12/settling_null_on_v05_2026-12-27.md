# The settling test's measure and its null, 27 December 2026

The second unblocked piece of the 9.158 growth wiring, after the candidate set. Question 3 of
`docs/drafts/growth_wiring_questions_2026-12-26.md` was blocked on code as well as on a ruling: "there is no adjusted
Rand index anywhere in the repository, and the textbook one is defined for partitions while 9.158 (9) allows
overlapping modules, so the measure itself needs settling with the margin". The measure is now built and its null
measured on the real graph, so the margin can be chosen against numbers. **The margin is still the owner's**, and so
is which of the two measures the rule takes.

**The graph this was taken on**: the v0.5 release's `graph_full`, 38,900 candidates by the reach rule measured the
same day, 30 pairs of control draws a shape, seed 20261227. Measured by `experiments/measure_settling_null.py`.

## 1. What was ruled, and what the row only proposed

9.158 (21) rules the shape of the test: the modules are settled when the agreement between consecutive epochs
exceeds that of a null formed by taking the random-connected-group control twice. The owner's words at 01:34Z on 25
December were "Agreement, calibrated by a null". The row then records the null's 95th percentile as the margin, and
is explicit that this came from the thread "on no card": it is a proposal, not his ruling.

## 2. Why the textbook index could not be used, and what was written instead

The adjusted Rand index is defined for partitions. 9.158 (9) rules that modules may share nodes, that a module may be
one node, and that their number is not fixed, so an epoch's modules are an overlapping family and not a partition.
`mechanistic_pathway_learning/evaluation/module_set_agreement.py` holds two measures:

- **`pair_agreement`**, the pair-counting index adjusted for chance. For a node pair the statistic is whether some
  module holds both; over all pairs that gives a 2x2 table between the epochs, and the index rescales the agreeing
  count so that chance maps to 0 and perfect agreement to 1. The derivation is written out in the function rather
  than cited, and **on a partition the index is the adjusted Rand index**: a test checks it against a contingency
  table computed by hand. What it discards is how many modules a pair shares, which is the price of reducing to the
  known case.
- **`best_match_agreement`**, the mean best Jaccard overlap with any module of the other epoch, symmetrised. This is
  the measure the planted growth check already reports. It keeps each module's identity but is not chance-adjusted.

## 3. The null, measured

Each row is two independent control draws of that shape, compared; 30 pairs a row.

| modules x size | pair 50th | pair 95th | pair 99th | best-match 50th | best-match 95th |
|---|---|---|---|---|---|
| 8 x 20 | -0.0000 | 0.0007 | 0.0011 | 0.0064 | 0.0153 |
| 8 x 100 | 0.0009 | 0.0018 | 0.0026 | 0.0141 | 0.0187 |
| 8 x 500 | 0.0093 | 0.0114 | 0.0128 | 0.0287 | 0.0326 |
| 32 x 20 | 0.0005 | 0.0020 | 0.0028 | 0.0182 | 0.0249 |
| 32 x 100 | 0.0040 | 0.0051 | 0.0059 | 0.0225 | 0.0254 |
| 32 x 500 | 0.0364 | 0.0411 | 0.0425 | 0.0338 | 0.0356 |
| 128 x 20 | 0.0031 | 0.0045 | 0.0045 | 0.0359 | 0.0388 |
| 128 x 100 | 0.0155 | 0.0169 | 0.0174 | 0.0320 | 0.0340 |

No control group failed to grow at any shape, so nothing in the table rests on a short draw.

## 4. What the numbers say for the ruling

**The proposed margin is permissive.** The null's 95th percentile is between 0.0007 and 0.0411 on the pair index and
between 0.0153 and 0.0388 on the best-match one. A stopping rule reading "agreement exceeds the null's 95th
percentile" therefore stops as soon as consecutive epochs agree above about 0.04 at worst, which two epochs of a
settling run would clear long before their modules stopped moving. If the intent of (21) is that training stops when
the modules have genuinely stopped changing, the margin will have to sit well above the null rather than just above
it, and that is a different ruling from the one the thread proposed.

**The null depends on the module shape, by a factor of about 60 on the pair index** (0.0007 at 8 modules of 20
against 0.0411 at 32 of 500). So a single constant margin is only safe if it is set at the top of the range; otherwise
the null has to be drawn for the shape a run actually produces, which this script does in about twenty minutes a
grid. Either reading is available; which one is wanted is part of the same ruling.

**The chance adjustment does what it should.** The pair index sits at -0.0000 for unrelated sets at the smallest
shape and stays near zero throughout, so it needs the null only to set a margin, not to be read at all. The
best-match index sits between 0.006 and 0.036 for the same unrelated sets, so it cannot be read without the null.
That is an argument for the pair index, not a ruling, and against it stands that it cannot see a module of one node
at all, which 9.158 (9) allows.

**The distributions are tight.** From the 50th to the 99th percentile each row moves very little - 0.0364 to 0.0425
at 32 x 500 - so the percentile chosen matters much less than how far above the null the margin is put.

## 5. A fix the measurement forced, worth recording

The control as `run_planted_growth_check.py` writes it rebuilds its frontier from every member on each addition,
which is quadratic in the module size. At 500 nodes a module it did not return in 18 minutes on this graph, so the
copy in `experiments/measure_settling_null.py` carries the frontier and updates it instead. The two draw from the
same set: a check over 200 seeds grows identical sets. The planted check's own copy is left as it is, its worlds
being small enough that it finishes, and because its runs are already reported.

## 6. What is still open

The margin and the choice of measure, both of which are the owner's. The eight other questions of the wiring sheet
stand as they were. And the null here is over control shapes, not over what growth actually produces: the real size
profile comes from the response profiles, which need a fitted run this container cannot do.
