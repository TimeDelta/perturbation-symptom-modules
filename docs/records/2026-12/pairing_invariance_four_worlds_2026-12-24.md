# The class rule's leaf code and counterfactual pairing: four checks and the planted worlds of decision 9.187

24 December 2026. Assessment on Fable 5.2 (no fallback occurred), in the project thread "Assess pairing-invariant MDL
suggestion". **Class: record.** It holds the grounds and measurements behind decision 9.187. No leaf code is changed
or adopted by it.

**No number here is a measurement on any graph.** Every number is from toy data in synthetic model units: 1,000
synthetic cases, two binary baseline symptoms X1 and X2, two treatments A and B, 20 seeds unless stated, run on 24
December 2026 against `fit_nosology` of `mechanistic_pathway_learning/models/simulated_nosology.py` at main `4333c32`.
The scripts are in `pairing_invariance_four_worlds_2026-12-24/scripts/`, exported from the cells that produced the
numbers.

## 1. The question

The owner forwarded an outside assistant's suggestion: the categorical leaf code of `fit_nosology` codes the whole
distribution of the paired contrast (relief on B minus relief on A for one simulated case), so a class can be bought
by a difference in how the two responses are paired, which no randomised trial can check. The suggestion was a
Gaussian code on the mean contrast with one residual scale. Two further rounds followed, with the outside assistant's
replies and its archive `Four_Worlds.zip` (SHA-256 `11ccf51d6e35c24428f82c4ce402682b13968fc00fae3ff00c1539b86abc9a64`,
supplied by the owner, not committed). Its scorer and captured outputs were read; its scripts were not run.

## 2. The identification fact

Abadie and Cattaneo 2018 (`abadie2018econometric`), p. 471: "Because, even in a randomized experiment, the two
potential outcomes are never both realized for the same unit, the joint distribution of (Y1, Y0) is not identified."
Read on the copy at `https://conference.nber.org/confer/2021/SI2021/ac.pdf` (seventh page of that copy, saved
24 December 2026, SHA-256 `73a104bb71daf6ec38a1af2752783d7893a78bef08f15ce8537dd0a93a6bb8cc`; the saved copy stays out
of git). The same page states what is identified: quantile treatment effects "depend only on the marginal
distributions of Y1 and Y0".

In the simulator the pairing is not an assumption: each arm is computed from the same inputs, so the pairing is the
model's physiology. The reason a class rule does not use it is that a class resting on it cannot be validated in
CATIE, not a numerical one. That reason is recorded in row 9.187 as the physiology-first rule asks.

## 3. Measurements

Pairing schemes: the responses to B are permuted among the cases of one baseline presentation, at random, by the same
rank as A, by the opposite rank, or by the same rank where X2 is absent and the opposite rank where it is present
("mixed"). Each arm's outcome distribution within a presentation is unchanged by all four.

**3.1 First check** (`check_1_first_assessment.py`; one outcome column, the leaf and tree logic copied from
`fit_nosology`). With a mean reversal of plus or minus 0.08 on X1: the current categorical code chose X1 in 20, 20 and
18 of 20 seeds under random, same-rank and opposite-rank pairing, and X2 in 20 of 20 under mixed pairing. With no
effect at all it chose one class under the three uniform schemes and X2 in 20 of 20 under mixed pairing. A Gaussian
code with one fixed scale (0.05, 0.1, 0.2 or 0.4) chose X1 in 20 of 20 and one class under the null, under every
scheme. The residual SD of the contrast within the X1 classes was 0.018 (same rank), 0.206 (random) and 0.296
(opposite rank), so a scale estimated from paired residuals depends on the pairing.

**3.2 Second check** (`check_2_scales_and_rank_matching.py`; four worlds, generator with clipping to [0, 1]).

| World | Wanted | Current code | Gaussian, one scale from pooled arm variances | Gaussian, scale per class | Rank-matched histogram |
|---|---|---|---|---|---|
| Mean reversal on X1 | X1 | X1 in 20, 20, 14; X2 in 20 (mixed) | X1 in 20 under each scheme | X1 in 20, 20, 4; X1 in 14 and X2 in 6 (mixed) | X1 in 6 under each scheme |
| Both arms' spread differs by X2 equally | one class | X2 in 20, 0, 20, 20 | one class | X2 in 20 under each scheme | one class |
| Spread crosses over by X2, equal means | X2 | one class in 20, 20, 20; X2 in 20 (mixed) | one class | one class in 20, 20, 20, 10 | one class |
| Null | one class | one class in 20, 20, 20; X2 in 20 (mixed) | one class | one class in 20, 20, 20, 8 | one class |

Counts are seeds out of 20 in the order random, same rank, opposite rank, mixed. A scale recomputed in each candidate
class brings the pairing dependence back, because the sum of squared contrasts no longer cancels between trees, and
it buys a class from spread that both arms share. A histogram of contrasts, paired or rank-matched, cannot see the
crossover: swapping which arm is the consistent one flips the sign of a symmetric contrast and leaves its histogram
unchanged.

**3.3 Third check** (`check_3_repository_fit_quantile_code_power.py`).

- *The repository function itself.* `fit_nosology` takes as many relief columns as baseline symptoms, so checks 1
  and 2, with one column, did not run it as it is. With the supplied outcome in the first column and a second column
  of zeros, the mean reversal under random pairing gave one class in 20 of 20 seeds; with the second column a copy of
  the first it gave X1 in 20 of 20. One constant column costs 80.4 bits in one leaf of 1,000 and 141.0 bits in two
  leaves of 500, 60.6 bits more per split, because each leaf starts a fresh Dirichlet-categorical stream of 21 symbols
  for every column. This reproduces the outside record's change from +49.95 to -10.63 bits for seed 0.
- *An ordered quantile-contrast code* (the outside record's fifth candidate, implemented independently here): within
  each exact baseline presentation sort each arm, difference at equal ranks, keep lower-half and upper-half
  membership, and code each half's location in a leaf with one scale. With the scale set from the two arms' pooled
  variances it returned the wanted root in 80 of 80 fits (20 seeds by four schemes) on each of the four worlds, at
  steps of 0.1 and 0.2, identically across schemes. At a scale of 0.03 it split in 68 of 80 null fits and in 52 of
  80 fits of the shared-spread world. Ranked differences are not independent draws, so their own spread is not the
  scale; the scale rule decides whether the code passes.
- *Not reproduced.* The outside record reports 3 of 20 on the mean reversal at a step of 0.2. Its scorer codes each
  location as a whole grid step, so a shift of 0.08 rounds to zero at that step; the implementation here codes the
  location's cost as half the logarithm of the count and gave 80 of 80.
- *Power to detect a spread crossover in a trial* (idealised: arms of 330 and 333 split into two balanced classes,
  normal outcomes, one two-sided 5% test of the class-by-arm interaction in spread, 4,000 simulated trials each).
  For SD ratios of 1.10, 1.15, 1.20 and 1.25 reversing between classes: 0.397, 0.721, 0.911 and 0.982 with a test on
  log variances, and 0.355, 0.658, 0.867 and 0.964 with a test on absolute deviations from the median; at half the
  observations and a ratio of 1.20, 0.648 and 0.565. The second column matches the outside record's 36.3%, 65.6%,
  86.7%, 96.5% and 57.4%. The arm sizes are the outside record's reading of the CATIE phase 1 report and were not
  checked against it here.

## 4. Not checked

The outside record's 100 additional seeds per world, its 2,320 result rows, its earlier counts of 17, 33 and 26
arrangements, and the CATIE arm sizes.

## 5. What was built

`mechanistic_pathway_learning/evaluation/nosology_acceptance_worlds.py` holds five exact worlds (the four above and
the outside record's control in which arm A's level differs by X2 and B is 0.1 higher everywhere), the four pairing
schemes, and `acceptance_failures`, which lists every way a class rule fails: a wrong partition of the four
presentations, predictions that change with the pairing, a treatment swap that does not negate them, and classes that
change when four uninformative symptoms are added. `tests/test_nosology_acceptance_worlds.py` checks the fixtures and
the checker, shows the worlds can be passed by a rule that reads arm distributions alone, and pins that the existing
leaf code, the comparator, fails (11 failures on 24 December 2026).

## 6. Open

- The rule that fixes a candidate's residual scale in advance (3.3).
- How conditional quantiles are estimated when exact baseline presentations are sparse, which they will be with the
  full symptom vocabulary.
- Whether a class may rest on a difference in spread that the validation trial could not detect (3.3, power).
- The number of simulated cases is a free setting and code-length gains grow with it, so a complexity penalty means
  little until that number is tied to something, such as the validation trial's arm sizes. This is the session's
  observation, not part of the ruling.
- A treatment-effect partition by penalised fit is not new (the causal-tree literature; not reread for this record).
