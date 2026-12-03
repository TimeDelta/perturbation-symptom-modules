# Layer-1 refit with the activation price of decision 9.160

An engineering pass, 3 December 2026. It adds decision 9.160's activation price to the layer-1 joint fit of
`experiments/run_planted_head_checks_rerun.py` and refits the 20 layer-1 (`static`) fits (10 world seeds, each at 300
and 1200 training perturbations). Layer 2 and check B are not refitted and are unchanged. This is not research: no
number here is interpreted for decision 9.160; that is a later Fable pass's to make. The worlds are synthetic (9.160
(5)), so nothing here is measured on the project's graph or labels and nothing is evidence about v5.

**Correction, 4 December 2026:** "planted 2 to 15" below, in the opening paragraph and in the table's planted
column, is world 0's range only. Over the ten worlds the planted scales run 2.2 to 43.4, and the fitted maxima 28.4
and 38.5 belong to one module planted at 38.6 (found by the Fable reading of 4 December 2026,
`r9160_reading_2026-12-04.md`). The figures below are left as first written.

The refit answers the runaway the reading's dated addition found: the layer-1 joint fit minimised the Bernoulli loss
over every scale, bias, link and leak with no penalty on scale, so sigmoid(scale z + bias) sharpened into a step
(scales to 113 and 370 against planted 2 to 15) and manufactured most of layer 1's chance links
(`planted_head_checks_rerun_reading_2026-12-03.md`, dated addition B.1 and B.2). The committed page
`docs/generated/planted_head_checks_rerun.md` and `.json` are left as the record of the 076cf76 run; the refitted
records are in `layer1_refit_2026-12-03.json` beside this file (the 20 `static` records, with the fitted scales and
biases and a step summary added by this pass). The pass reproduces the reading's B.2 "converged joint fit" and "planted
activations" rows exactly (every cell below for those two settings matches B.2), which checks the pipeline.

## 1. The price form (the single documented choice)

The activation price is the description-length cost, in nats, of each module's two activation numbers -- its scale and
its bias -- under a normal prior of standard deviation 10 about 0. For one number v it is the ideal code length
`-ln N(v; 0, 10^2) = 0.5 (v / 10)^2 + ln(10 sqrt(2 pi))`; the price is this summed over the scale and the bias of every
module (`activation_description_length` in `experiments/run_planted_head_checks_rerun.py`). It grows with the square of
a number's magnitude, so a scale that sharpens the sigmoid into a step is no longer free.

This is the MAP form of the same sd-10 normal prior that decision 9.160 (8) already assumes for a module's scale and
bias, and that `module_number_costs` reports per module as the exact integral R; per number it is exactly minus the
`log_prior` of `one_number_cost`. It is the activation half of 9.160's open-link price, which the owner set as "both
flat link price per open link plus activation price combined": the flat per-open-link half is charged, unchanged, in
the scoring by `per_link_price` (the price arms); the activation half is added to the loss the joint fit minimises, so
the layer-1 objective is the summed Bernoulli loss in nats plus this price (`joint_fit`). sd 10 is the magnitude 9.160
(8) names; it is kept as the single choice and not tuned to the numbers below.

## 2. Is the runaway gone? Yes

The fitted activation scales are bounded and most modules are no longer steps. A step module is one with fewer than a
tenth of the training rows strictly between activations 0.01 and 0.99 (the reading's B.1 definition).

| training perturbations | greatest fitted scale, before (B.1) / refit | planted scale | step modules, refit | world 0 steps, before (B.1) / refit |
|---|---|---|---|---|
| 300 | up to 113 / 28.4 | 2 to 15 | 29 of 160 (18%) | 9 of 16 / 4 of 16 |
| 1200 | up to 370 / 38.5 | 2 to 15 | 9 of 160 (6%) | 6 of 16 / 4 of 16 |

The joint fits now converge: 49 of 50 at 300 (one `with_reach_step` fit of world 1 stopped on a failed line search,
not the fit the layer is read at) and 50 of 50 at 1200, in 1003 to 5245 iterations, where the unpenalised fits ran 5281
to 66064 and did not reach a stationary point in the step modules (the reading's C.1). A module's own numbers (9.160
(8)) are no longer carried by the runaway tail: the mean cost per module is 5.40 and 6.38 nats with P cancelling (page:
16.27 and 18.76), the greatest 11.90 and 15.19 (page: 186.68 and 1211.06). The scales are bounded but not pinned to the
planted ones: the sd-10 prior costs under 1 nat for a scale up to about 14, so a module can still sharpen to the tens.

## 3. New counts beside the reading's section 4 and B.2

Pooled over the 10 worlds (178 planted 0.9 links, 155 planted 0.3 links, 1587 unplanted). Each cell is 0.9 kept / 0.3
kept / chance (unplanted) in, by the same flat thresholds and pooled frontier the reading's B.2 uses (the original
price is the flat (1/2) ln n threshold; ln 192 = ln(K S); a frontier at c chance links sets one threshold admitting c
unplanted links over all worlds). "Converged" and "planted" are the reading's B.2 rows, reproduced here.

### 300 training perturbations

| activation setting | (1/2) ln n (2.85): 0.9/0.3/chance | ln 192 (5.26): 0.9/0.3/chance | frontier: no chance (0.9/0.3) | frontier: 13 chance (0.9/0.3) |
|---|---|---|---|---|
| converged joint fit (page, no price) | 147 / 31 / 37 | 104 / 8 / 8 | 84 / 5 | 113 / 12 |
| regularised joint fit (refit, with price) | 142 / 23 / 27 | 103 / 5 / 3 | 84 / 5 | 125 / 16 |
| planted activations | 119 / 7 / 3 | 82 / 2 / 0 | 86 / 2 | 151 / 23 |

### 1200 training perturbations

| activation setting | (1/2) ln n (3.55): 0.9/0.3/chance | ln 192 (5.26): 0.9/0.3/chance | frontier: no chance (0.9/0.3) | frontier: 13 chance (0.9/0.3) |
|---|---|---|---|---|
| converged joint fit (page, no price) | 173 / 58 / 15 | 172 / 43 / 2 | 165 / 26 | 173 / 55 |
| regularised joint fit (refit, with price) | 173 / 54 / 11 | 172 / 40 / 2 | 167 / 29 | 173 / 56 |
| planted activations | 173 / 44 / 0 | 169 / 34 / 0 | 173 / 44 | 176 / 75 |

Headline: under the original price (the (1/2) ln n threshold) the chance (unplanted) links admitted fall from 37 to 27
at 300 and from 15 to 11 at 1200; under the ln 192 threshold from 8 to 3 at 300 and 2 to 2 at 1200. The best chance
gain per world (mean, greatest) falls from 5.88 (7.21) to 4.92 (7.00) at 300 and 4.47 (7.37) to 3.93 (6.28) at 1200,
and the unplanted links gaining over 1 nat from 209 to 173 and 135 to 114. The reduction is toward the
planted-activation baseline (3 and 0 chance) but does not reach it: with the scales bounded but not pinned, the free
links still pick up some chance structure. Layer-1 counts move by several links with the fit (the reading's B.4), so
these are the numbers of the committed `layer1_refit_2026-12-03.json` and are stable only to a few links.

## 4. Method

Run from the repository root of a worktree on branch `layer1-refit`:

```
PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py --checks static \
  --static-seeds 0 1 2 3 4 5 6 7 8 9 --training-sizes 300 1200 --workers 4
```

The 20 `static` records are in `layer1_refit_2026-12-03.json`. The comparison against the page's converged fit and the
planted activations reuses the flat-threshold and pooled-frontier definitions of
`planted_head_checks_rerun_reading_2026-12-03/relayer1_truth_gains_compare.py`; the planted-activation gains were
regenerated with `relayer1_truth_gains.py` in that folder (no joint fit, unaffected by this change) and match B.2
exactly. The code change is in `experiments/run_planted_head_checks_rerun.py` (`activation_description_length`,
`joint_fit`, `static_layer`) with its test in `tests/test_planted_head_checks_rerun.py`; `head_form_loss` and the
per-link scoring are unchanged.
