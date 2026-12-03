# Reading of the planted head checks rerun (decisions 9.159 and 9.160)

A research pass on Fable (claude-fable-5-2), 3 December 2026. It reads `docs/generated/planted_head_checks_rerun.md` and `.json` at commit 9fa9515 of branch `planted-head-checks-rerun` (the page's stamp names commit 9378722, the commit the run was generated at). Every number below is from that run: 776 fits on synthetic worlds built by `experiments/run_planted_head_checks_rerun.py`, run on 3 December 2026. Nothing here is measured on the project's graph or labels, and nothing is evidence about v5. Numbers not printed on the page were computed from the JSON by the scripts beside this file (`q1.py` and so on). The pass edited nothing in the repository.

Sizes that bound every statement: check A layer 1 has 10 worlds per training size; layer 2 has 3 worlds and 2 restarts, so 6 fits per cell, with 56 planted 0.9 links and 41 planted 0.3 links over the three worlds (16 and 18, 23 and 9, 17 and 14); check B has 3 seeds and four modules of each kind. A spread given as "a to b" is the range over the fits of a cell.

## 0. Short answers

Run: commit 9fa9515, synthetic worlds, 3 December 2026. Layer 2 counts are totals over 6 fits (3 worlds, 2 restarts; 112 planted 0.9 links and 82 planted 0.3 links); layer 1 counts are totals over 10 worlds (178 and 155).

1. **Which value of a link (9.159 (16)).** Under the gate form the test-time value and the expected value give the same open set: identical in 310 of 324 fits, differing by 21 fractional links in the other 14, so precision and recall are the same (ruled start, `delay_then_ramp`, reference price: precision 0.80 at 300 and 1.00 at 1200; recall of 0.9 links 0.66 and 0.77; of 0.3 links 0.06 and 0.00). The expected value "above 0" is not a usable set (77 to 99 unplanted links per fit at 1200). The expected value's AUROC gain is 0.00 at 300 and at most +0.03 at 1200. The run cannot choose between the values on the open set because they do not differ there; the difference it shows is exact zeros against a cut-off that would need registering.
2. **Gate against gate times strength (9.159 (17)).** Gate times strength finds more links of both strengths and admits more unplanted ones: at 1200, churn 0, 104 / 15 / 8 (0.9 found / 0.3 found / unplanted open) against 87 / 0 / 0; at 300, 85 / 14 / 39 against 75 / 4 / 23. It recovers the strengths at 1200 (median 0.90 and 0.32) and not at 300, and ends 114 to 163 nats lower on the same objective at 1200. At churn 0.2 its weak-link advantage is 3 against 0 and 4 against 2. The direction is consistent in every cell; the weak-link gain is small, and unplanted links it opens at 1200 sit at the same strength as the weak planted ones.
3. **Start and schedule (9.159 (8) to (10)).** With the half-open start, `none` ends empty in 6 of 6 fits at 300 and `ramp` in 0 of 6 (churn 0) and 4 of 6 (churn 0.2) with 0 to 4 links open at 300; only `delay_then_ramp` has no empty fit, restart Jaccard 0.62 to 1.00 by world (mean 0.80 to 0.94) and 0 to 3 epochs with a change in the 160 after burn-in. The movement measures alone rate the empty arms most stable, since closed links do not reopen. The open set is not the same across schedules (Jaccard 0.05 at 300, 0.44 at 1200), and `none` and `ramp` end 46 to 209 nats worse on the shared objective. The mostly open start is still shedding links at epoch 400. One delayed schedule was run, so stability across delayed schedules is not tested.
4. **The price (9.160).** In the representable fit every arm is close to a flat threshold on the gain; the arms differ in where it falls. Reference (`log_candidates`, uniform, P cancels): 86 / 6 kept with 3 chance links at 300, 167 / 25 with 0 at 1200. Original (1/2) ln P: 148 / 23 with 37, and 173 / 55 with 13. P kept: no fewer chance links at 1200 and 10 more 0.9 and 12 more 0.3 links out. Data-chosen rate: the most chance links (63 and 21). Separated: the choice-cost readings, original against ruled, P kept against P cancels. Not separated: uniform against arcsine, `min` against `harmonic`, R smoothed or not. The 0.3 links cannot be kept without chance links at either size (3 of 155 at zero chance at 300, 29 at 1200). In training, the `log_candidates` arms are indistinguishable at 300 across 5.3 to 8.7 nats of price, and the subset code and the data-chosen rate are the same arm.
5. **Evidenced negatives (9.160 (16)).** They add planted links at matched chance links, almost only on symptoms shared with two or more other planted modules (at 1200, eps 0.3, 2 chance links: 38 against 14 of 87 on symptoms with four or more others; 75 against 73 of 90 with at most one). The eps 0.3 size is overstated because the comparison arm is fitted with the wrong propensity; at eps 0.1 the totals are 85 against 77 at 300 and 212 against 187 at 1200. Layer 1 only, activations held at the fit from full labels.
6. **Not determinable (9.160 (17)).** At cut-off 0.05 with the fitted model: 160 to 180 of 192 candidates per world at 300 and 152 to 174 at 1200, because 95% to 99% of unplanted links fall in the state. Planted: 28 to 49 of the 178 0.9 links and 118 to 143 of the 155 0.3 links at 300 (oracle to mimic); 2 to 6 and 69 to 107 at 1200. The fitted model misstates the state of 45 of 178 0.9 links at 300 (mimic). As defined, "closed" almost disappears (71 of 1920 at 300 under the reference price).
7. **Check B.** At churn 0 each arm recovers its own convention's planting (as ruled 0.96 on the flipped planting at 1200 over six kinds, 0.34 to 0.51 on the unflipped; the unflipped arm the reverse). Under churn every flipping arm loses the module's sign: 11 of 72 modules read reversed at 1200 and churn 0.2, 24 at 0.4, while the mean absolute correlation stays 0.81 and 0.46; the unflipped arm loses none. The carried sign cuts reversals per epoch from 0.17 to 0.013 (churn 0.2) and from 0.27 to 0.03 (0.4) and does not prevent them. The contrast arm gains 0.30 on `type_contrast` and 0.16 on `type_conjunction` and nothing elsewhere; the key bias 0.17 on `type_contrast`. `state_weighted` is recovered like the mean, with no arm to attribute it to the several-channel state. `spread` is recovered by one unflipped head (0.98 to 0.99), so that kind does not test what 9.159 (14) meant it to.

What looks wrong is in section 8.

## 1. Which value of a link gives the better open set (9.159 (16))

**Answer: for the link that is its own gate the two values name the same open set, so the run gives no reason of precision or recall to prefer either; the differences are elsewhere.**

- Arm as ruled (gate form, half-open start), schedule `delay_then_ramp`, reference price `b: log_candidates, uniform, P_cancels`, 6 fits per cell. The set "test-time value above 0" and the set "expected value above t" are identical in all 24 fits for every t from 0.05 to 0.5 (and from 0.01 at 300 training perturbations). Precision and recall are therefore the same number under both values:

| training perturbations | churn | open | precision (range) | recall, 0.9 links (range) | recall, 0.3 links (range) |
|---|---|---|---|---|---|
| 300 | 0 | 17.0 | 0.80 (0.68 to 0.86) | 0.66 (0.59 to 0.74) | 0.06 (0.00 to 0.11) |
| 300 | 0.2 | 11.0 | 0.88 (0.76 to 1.00) | 0.47 (0.31 to 0.61) | 0.02 (0.00 to 0.07) |
| 1200 | 0 | 14.5 | 1.00 (all) | 0.77 (0.69 to 0.83) | 0.00 (all) |
| 1200 | 0.2 | 13.5 | 0.99 (0.92 to 1.00) | 0.71 (0.65 to 0.76) | 0.00 (all) |

- Over all 324 fits of the gate form (every start, schedule and price arm), the two sets differ in 14 fits, by 21 links in all, every one a link whose test-time value is strictly between 0 and 1 (75 such links in the 324 fits). No link is above 0.5 in expected value and closed at test time.
- The expected value read with the cut-off "above 0" is not a usable open set: the expected gate is exactly 0 only below a log alpha of about -6.4, and after 400 epochs many closed links had not fallen that far. In the cells above it adds 10 to 11 unplanted links per fit at 300 (precision 0.57 and 0.52) and 77 to 99 at 1200 (precision 0.25 and 0.21). It does reach 0.67 to 0.73 of the 0.3 links at 1200, but only by including about half of all 192 candidates. Among the links closed at test time, the size of the expected value does not rank planted above unplanted links (AUROC of that ranking 0.49 at 300 over 91 fits where it is defined, 0.51 at 1200 over 150; gate form), so no other cut-off on the expected value recovers weak links either. The greatest expected value on a test-closed link in any gate fit is 0.097.
- Prediction, the owner's "extra AUROC": at 300 the test AUROC is the same under both values in every cell (difference 0.00, range -0.01 to +0.02 over 162 gate fits). At 1200 the expected value gains up to +0.03 (0.566 to 0.594, gate, half-open, schedule `none`, churn 0), and only in arms where the test-time set is nearly empty (3 to 10 links) while 120 to 150 links keep a small expected value. In the ruled start with `delay_then_ramp` the gain is +0.01 at 1200 (0.651 to 0.658 at churn 0). So the extra AUROC exists, is small, comes from many links left slightly open and costs nothing in precision only if the open set is still read at a cut-off well above 0.
- For the gate-times-strength form the page's column "expected value above 0.5" is not comparable: the saved expected value is the expected gate times the strength, so a correctly learned 0.3 link cannot pass 0.5. That column's higher precision (0.99 against 0.94 at 1200, churn 0) and lower recall is this construction and not a property of the expected value. With the cut-off at 0.05 the expected set equals the test-time set in that form too.

**How sure.** The identity of the two sets under the gate form holds in every one of the 324 fits and does not rest on the choice of schedule or price. What the run cannot say is which value is better where they differ, because they almost never differ: 21 links. The practical difference the run does show is that the test-time value gives exact zeros and the expected value does not, so under the expected value "open" needs a registered cut-off. The gate and the strength were not saved apart, so for the gate-times-strength form the expected gate alone cannot be thresholded from the JSON.

## 2. The link as its own gate against gate times strength (9.159 (17), 9.160 (1))

**Answer: gate times strength finds more planted links of both strengths, recovers the two strengths at 1200 training perturbations, reaches a lower value of the same objective, and admits more unplanted links. On the weak links the gate form finds none at 1200. The advantage on weak links is small in absolute terms and mostly disappears at churn 0.2.**

Half-open start, `delay_then_ramp`, reference price; totals over the 6 fits of each cell (112 planted 0.9 links, 82 planted 0.3 links, 958 unplanted candidates):

| training perturbations | churn | gate: 0.9 found / 0.3 found / unplanted open | gate times strength: 0.9 / 0.3 / unplanted |
|---|---|---|---|
| 300 | 0 | 75 / 4 / 23 | 85 / 14 / 39 |
| 300 | 0.2 | 54 / 2 / 10 | 81 / 4 / 28 |
| 1200 | 0 | 87 / 0 / 0 | 104 / 15 / 8 |
| 1200 | 0.2 | 80 / 0 / 1 | 101 / 3 / 12 |

- Weak links, the case 9.159 (17) names. At 1200 and churn 0 the gate-times-strength form opens 2 or 3 of the weak links in each of the 6 fits and the gate form none in any; at 300 and churn 0 it opens more in 5 fits and ties in 1. At churn 0.2 it leads in 3 of 6 fits at 1200 (by one link each) and 2 of 6 at 300. Across every price arm trained in both forms (churn 0) the direction is the same: for example `a: (1/2) ln P` at 1200 gives 2 of 82 (gate) against 25 of 82.
- What the fit can support: in layer 1, where a link is a free strength, the reference price keeps 25 of 155 weak links at 1200 (16%) and 6 of 155 at 300 (4%). The gate-times-strength head's 15 of 82 at 1200 (18%) is at that level. (On the three trained worlds alone layer 1 keeps 5 of 41 weak links at 1200.) The gate form's 0 of 82 is below it.
- The strength is recovered at 1200. Learned value of the open links, gate times strength, churn 0: median 0.90 on planted 0.9 links (104 links, range 0.69 to 1.00) and 0.32 on planted 0.3 links (15 links, 0.23 to 0.75). The 8 unplanted links it opens have a median value of 0.27. At 300 the strength is not recovered: median 0.95 on 0.9 links, 0.70 on 0.3 links (range 0.30 to 1.00) and 0.99 on the 39 unplanted links.
- When the gate form does open a weak link (168 times over all 324 gate fits) the link is at 1 in 146 and fractional in 22, so it states a 0.3 link as 1 or as an unsettled gate. All 75 fractional gate links are on planted 0.3 links (22) or unplanted links (53), none on a 0.9 link.
- The same deterministic objective (likelihood at the test-time links plus the reference price) ends 114 to 163 nats lower under gate times strength in each of the 6 fits at 1200 and churn 0. At 300 it is mixed (-20 to +14 nats).
- The cost: more unplanted links. At 1200 and churn 0 gate times strength opens 8 in 6 fits (0, 0, 1, 1, 3, 3 by fit) against 0; at churn 0.2, 12 against 1; at 300, 39 against 23. Precision 0.94 against 1.00 at 1200 and 0.71 against 0.80 at 300 (churn 0).
- Stability does not separate the forms: restart agreement 0.99 against 0.94 at 1200 and 0.95 against 0.92 at 300 (churn 0), switches per epoch after burn-in 0.004 against 0.007 and 0.009 against 0.003.

**How sure.** The direction (more of both strengths found, more unplanted links admitted) holds in every cell and every price arm, so the run separates the forms on that. Three worlds is the sample; the two restarts of a world give nearly the same counts. The size of the weak-link advantage is 15 links of 82 at best. The run does not settle the form by itself because the choice turns on how an unplanted link at strength 0.27 is weighed against a weak planted link at 0.32: at 1200 the two are indistinguishable by value, which is the same limit layer 1 shows (section 4). Dependences: the reference price charges the gate form R integrated over the gate's value (a reading, not a ruling); the choice-only arm was run for the gate form only and changes little (90 of 112 and 0 of 82 at 1200); the strength starts at 0.88.

## 3. Which start and which cost schedule train stably (9.159 (8) to (10))

**Answer: with the half-open start as ruled, only `delay_then_ramp` passes 9.159 (10): no empty fit, restarts agree and the set has stopped moving. `none` and `ramp` fail by the empty-set rule at 300. The open set is not the same across the three schedules, so 9.159 (9)'s question is answered no.**

Gate form, half-open start, reference price; 6 fits per cell (3 worlds, 2 restarts); restart agreement is the Jaccard index per world:

| training perturbations | churn | schedule | fits with no open link | open at the end | restart Jaccard by world | switches per epoch after burn-in (range) | epochs with any change, of 160 | epochs since last change (least) |
|---|---|---|---|---|---|---|---|---|
| 300 | 0 | none | 6 of 6 | 0 | 0, 0, 0 | 0 | 0 | 336 (324) |
| 300 | 0 | ramp | 0 of 6 | 2.3 | 1.00, 0.50, 0.75 | 0 | 0 | 291 (260) |
| 300 | 0 | delay_then_ramp | 0 of 6 | 17.0 | 0.92, 0.92, 0.93 | 0.003 (0 to 0.006) | 0 to 1 | 157 (85) |
| 300 | 0.2 | none | 6 of 6 | 0 | 0, 0, 0 | 0 | 0 | 340 (335) |
| 300 | 0.2 | ramp | 4 of 6 | 0.3 | 0, 1.00, 0 | 0 | 0 | 295 (271) |
| 300 | 0.2 | delay_then_ramp | 0 of 6 | 11.0 | 0.62, 0.89, 0.90 | 0.007 (0 to 0.019) | 0 to 3 | 138 (60) |
| 1200 | 0 | none | 0 of 6 | 4.2 | 1.00, 0.86, 1.00 | 0 | 0 | 276 (261) |
| 1200 | 0 | ramp | 0 of 6 | 7.3 | 0.80, 0.80, 0.89 | 0 | 0 | 240 (230) |
| 1200 | 0 | delay_then_ramp | 0 of 6 | 14.5 | 0.92, 0.90, 1.00 | 0.007 (0 to 0.013) | 0 to 2 | 121 (68) |
| 1200 | 0.2 | none | 0 of 6 | 3.0 | 1.00, 1.00, 1.00 | 0 | 0 | 262 (238) |
| 1200 | 0.2 | ramp | 0 of 6 | 4.5 | 0.75, 0.57, 0.80 | 0 | 0 | 239 (207) |
| 1200 | 0.2 | delay_then_ramp | 0 of 6 | 13.5 | 0.92, 1.00, 0.85 | 0.006 (0 to 0.013) | 0 to 2 | 142 (91) |

- The two movement measures of 9.159 (10) rate the empty and near-empty arms as the most stable (no switch, 336 epochs unchanged), because a link that closes stays closed: the open count falls and then freezes, and in 627 of 636 fits it never rises after its peak (sampled every 20 epochs). The measures separate "still moving" from "frozen", not a good frozen set from a poor one. The empty-pair rule and the recall are what separate the schedules: `none` 0.00 and 0.21 of the 0.9 links at 300 and 1200 (churn 0), `ramp` 0.13 and 0.39, `delay_then_ramp` 0.66 and 0.77.
- The same objective ends at different values by schedule. Deterministic objective at the end against `delay_then_ramp`, gate form, half-open, churn 0: `none` +46 nats at 300 (range +26 to +67) and +209 at 1200 (+86 to +276); `ramp` +18 (+5 to +39) and +122 (+59 to +197). So the schedules do not find the same minimum by different paths: `none` and `ramp` stop at worse values of the objective they all share.
- Agreement of the open sets across the three schedules (page, same world, restart and start): half-open, gate, 0.05 at 300 and 0.44 at 1200 (churn 0), 0.01 and 0.41 at churn 0.2. The set is schedule-dependent.
- The other starts under `delay_then_ramp` (gate, churn 0). The built head's expected link: no empty fit, frozen (0 switches), fewer links (0.50 and 0.55 of the 0.9 links), restart Jaccard 0.67 to 0.89 at 300 and 0.56 to 1.00 at 1200; under `none` and `ramp` it is empty in 5 or 6 of 6 fits at 300, which repeats the 1 December result. Mostly open: the highest recall (0.72 and 0.88 of the 0.9 links, 0.21 and 0.22 of the 0.3 links) but it is still shedding links when training stops: 0.061 switches per epoch at 300 and 0.404 at 1200, a change in 37 to 51 of the 160 epochs after burn-in at 1200, last change 34 epochs before the end on average (least 4); its objective ends 38 and 93 nats above the half-open start's and it admits more unplanted links (35 and 26 over 6 fits against 23 and 0). By 9.159 (10) it has not trained stably within 400 epochs.
- Gate times strength gives the same ordering of schedules and starts (page tables).
- Trained set against layer 1's set at the same price, worlds 0 to 2 (churn 0, half-open, `delay_then_ramp`): at 300 the gate head opens 4 to 17 links per fit that layer 1's rule rejects (2 to 10 of them planted, the rest unplanted) and misses 1 to 3 it keeps; at 1200 it opens 0 to 3 that layer 1 rejects and misses 2 to 6 planted links per fit that layer 1 keeps, links whose layer-1 gain has a median of 13 nats against a price near 7.3. So the stable arm is stable at a set that is not the price's own set in the representable fit.

**How sure.** That `none` and `ramp` fail from the half-open start at 300 is unambiguous (6 of 6 and 4 of 6 empty fits at churn 0.2). That `delay_then_ramp` passes rests on session choices the page lists: 400 epochs, burn-in at 60% (epoch 240, only 40 epochs after the cost reaches full weight at epoch 200), one shape of delay (a quarter off, a quarter ramp), 10 steps per epoch, and the reference price only. The run has one delayed schedule, so it cannot say whether the open set is stable across delayed schedules of different lengths, which is the form of 9.159 (9)'s question that still matters once `none` and `ramp` are set aside. The run cannot say that the stable set is the objective's minimum, and the comparison with layer 1 suggests it is not.

## 4. The price comparison (9.160 (12), (13), (2), (4), (7))

**Answer: in the representable fit every arm is, to within a few links, a different threshold on one trade-off between planted links kept and chance links admitted; the data separate the arms by where the threshold falls and not by anything else. They separate the choice-cost readings, the original price from the ruled readings and P_kept from P_cancels. They do not separate the two priors, the two forms of P, or R smoothed from unsmoothed. No arm keeps most 0.3 links at either size.**

Layer 1, 10 worlds per size, 178 planted 0.9 links, 155 planted 0.3 links, 1587 unplanted candidates; kept and admitted, with the range over worlds of the count per world:

| arm | 300: 0.9 kept | 300: 0.3 kept | 300: chance in (per world) | 1200: 0.9 kept | 1200: 0.3 kept | 1200: chance in (per world) |
|---|---|---|---|---|---|---|
| a: (1/2) ln P (original) | 148 | 23 | 37 (1 to 6) | 173 | 55 | 13 (0 to 4) |
| b: log_symptoms, uniform, P_cancels | 128 | 15 | 22 (1 to 4) | 172 | 50 | 7 (0 to 3) |
| b: subset_code, uniform, P_cancels | 137 | 16 | 30 (1 to 6) | 173 | 57 | 15 (0 to 4) |
| b: log_candidates, uniform, P_cancels | 86 | 6 | 3 (0 to 1) | 167 | 25 | 0 |
| b: log_candidates, arcsine, P_cancels | 89 | 6 | 2 (0 to 1) | 167 | 24 | 0 |
| b: log_candidates, uniform, P_kept (min) | 72 | 3 | 0 | 157 | 13 | 0 |
| b: log_candidates, uniform, P_kept (harmonic) | 73 | 3 | 0 | 157 | 15 | 0 |
| b: log_candidates, no number cost | 102 | 8 | 6 (0 to 2) | 172 | 40 | 1 (0 to 1) |
| c: data-chosen rate, uniform | 149 | 28 | 63 (1 to 15) | 174 | 58 | 21 (0 to 6) |

- One trade-off. A flat threshold on the profile gain, pooled over the worlds, admitting the same number of chance links as an arm keeps within -17 to +7 links of what the arm keeps at 300 and within -6 to +3 at 1200, the P_kept arms at 1200 excepted. The number cost R has a correlation of 0.09 (300) and 0.04 (1200) with the gain and nearly the same distribution on planted and unplanted links (median 1.42 against 1.56 at 300, uniform prior), so in these worlds R raises the threshold by about 1.5 to 2.5 nats and does not help rank links. The frontier itself: with no chance link admitted, 79 of 178 and 3 of 155 at 300, 168 of 178 and 29 of 155 at 1200; with 13 chance links over the ten worlds, 122 and 13 at 300, 173 and 56 at 1200.
- The weak links are below the chance links, at any price. The best chance link per world gains 5.70 nats on average at 300 (greatest 7.95) and 4.26 at 1200 (6.59). The 0.3 links have a median gain of 0.52 nats at 300 (95 of 155 under 1 nat, 147 under ln 192 = 5.26) and 1.93 at 1200 (55 under 1 nat, 115 under 5.26). The 0.9 links: median 6.71 at 300 (15 under 1 nat, 76 under 5.26) and 27.9 at 1200 (2 under 1 nat, 6 under 5.26). The 0.9 links that gain under 1 nat sit on a symptom shared with 4 or 5 other planted modules (12 of 15 at 300, 2 of 2 at 1200), as the weak-links pass found for its worlds.
- Separated (paired over the 10 worlds): `log_symptoms` against `log_candidates` (fewer 0.9 links out in 10 of 10 worlds at 300, more chance links in in 10 of 10); the original price against the reference (10 of 10 on both at 300; at 1200 fewer 0.3 links out in 10 of 10, more chance in in 8); P_kept against P_cancels (more 0.9 links out in 8 worlds at 300, more 0.3 links out in 7 at 1200). P_kept at 1200 is dominated in this fit: both readings admit no chance link under `log_candidates`, and P_kept leaves out 10 more 0.9 links and 12 more 0.3 links. At 300 it removes the reference's 3 chance links at a cost of 14 more 0.9 links and 3 more 0.3 links.
- Not separated: uniform against arcsine prior (a difference in 0 to 4 worlds of 10, totals within 5 links, in both directions); `min` against `harmonic` P (a difference in at most 1 world); the data-chosen rate against the original price on planted links (it admits more chance links: 63 against 37 at 300, in 7 of 10 worlds, and 21 against 13 at 1200).
- The data-chosen rate (9.160 (13)) admits the most chance links of the ruled arms (63 and 21, up to 15 in one world at 300), unlike the weak-links pass's 0 to 4 of about 1590: these worlds hold the 0.3 links, which raise the fitted open rate.
- A module's own numbers (9.160 (8)): 8.41 nats per module with P cancelling and 13.92 with P kept at 300, 6.79 and 13.69 at 1200 (page). They are the same whichever links are open, so they bear on no comparison here.

Layer 2, the trained head (half-open, `delay_then_ramp`, churn 0; totals over 6 fits; 0.9 found of 112 / 0.3 found of 82 / unplanted open):

| arm | median price per link at the last epoch, nats, gate form: 300 / 1200 | 300: gate | 300: gate times strength | 1200: gate | 1200: gate times strength |
|---|---|---|---|---|---|
| b: log_candidates, uniform, P_cancels (reference) | 6.1 / 7.0 | 75 / 4 / 23 | 85 / 14 / 39 | 87 / 0 / 0 | 104 / 15 / 8 |
| the same, arcsine | 6.1 / 6.6 | 75 / 4 / 23 | 85 / 14 / 39 | 88 / 0 / 0 | 104 / 14 / 7 |
| the same, R smoothed | 6.1 / 7.0 | 75 / 4 / 23 | 85 / 14 / 39 | 87 / 0 / 0 | 104 / 15 / 8 |
| the same, P_kept (min) | 8.2 / 9.6 | 73 / 4 / 22 | 84 / 12 / 34 | 85 / 0 / 0 | 103 / 8 / 5 |
| the same, P_kept (harmonic) | 8.0 / 9.5 | 73 / 4 / 22 | 84 / 13 / 35 | 85 / 0 / 0 | 103 / 9 / 5 |
| b: log_candidates, no number cost | 5.26 | 77 / 4 / 24 | not run | 90 / 0 / 0 | not run |
| b: log_symptoms, uniform, P_cancels | 3.4 / 4.1 | 81 / 8 / 29 | 86 / 19 / 59 | 92 / 2 / 3 | 106 / 23 / 12 |
| a: (1/2) ln P | 2.85 / 3.55 | 82 / 11 / 29 | 86 / 20 / 61 | 91 / 2 / 3 | 106 / 25 / 12 |
| b: subset_code, uniform, P_cancels | see below | 87 / 18 / 81 | 89 / 32 / 128 | 98 / 11 / 18 | 110 / 44 / 33 |
| c: data-chosen rate, uniform | 2.6 / 3.5 | 87 / 18 / 82 | 89 / 32 / 129 | 98 / 11 / 18 | 110 / 44 / 33 |

- Three groups are separated in training, in the order layer 1 gives: the `log_candidates` arms; `log_symptoms` and the original price; the subset code and the data-chosen rate.
- Within the `log_candidates` group nothing is separated. Prior, smoothing of R, the reading of P and dropping the number cost move the totals by at most 2 links in the gate form at 300, although the price per link runs from 5.26 to 8.7 nats across them. In layer 1 that range of price moves 30 of the 0.9 links at 300 (102 kept to 72). So at 300 the trained open set is not set by the price within this range, and the layer-2 comparison cannot stand in for layer 1 there. At 1200 P_kept shows in the gate-times-strength form's weak links (8 or 9 against 15).
- R smoothed (9.160's open question) gives the same open sets as unsmoothed in every fit of both forms and sizes; it lowers the objective's change per epoch in the final window (2.0e-05 against 7.2e-05 at 300, gate). The run gives no reason against either.
- The subset code and the data-chosen rate are one arm in training. The script charges the data-chosen arm R + ln((1 - pi)/pi) per link with pi the mean open probability, and the subset code R per link plus ln C(M, k) on the expected open count k, whose derivative per link is ln((M - k)/k) to first order, the same number. Their rows agree to 1 link. This is the arithmetic of the two codes and not a fault, but the run has one fewer independent arm than its table shows. In training this arm admits the most unplanted links (81 over 6 gate fits at 300, 18 at 1200) and is the only price arm still switching at the end (0.27 per epoch at 300 and 0.48 at 1200, last change 17 to 32 epochs before the end on average, least 0 to 14), its price lower while many links are open (data-chosen arm: 0.7 to 1.8 nats at epoch 200 against 2.5 to 3.7 at the end).
- At 300 the trained head admits more unplanted links than layer 1 at the same price: 23 over 6 gate fits under the reference (3.8 per fit) where layer 1 admits 1 over the same three worlds.

**How sure.** Layer 1 is 10 worlds and its counts are by a link-by-link rule against the profile gain, not a joint search (a session choice); within that, the separations named hold in 7 to 10 of 10 worlds and the non-separations are differences in at most 4. Layer 1's activations are held at a joint fit that goes 73 to 87 nats below the planted loss on average, so its gains include fitted noise. The joint fit ran to its cap of 2000 iterations in the one world inspected (seed 0, 300); the fit from the truth and from a neutral start differ by 1 to 4 nats on average, so it is close but its convergence is not shown. Layer 2 is 3 worlds, one start, one schedule and churn 0 for every arm but the reference. The run supports choosing the level of the threshold; it does not support choosing among the prior, the form of P or smoothing, and it shows the weak links cannot be bought at any level without admitting chance links (0.3 links kept at zero chance: 3 of 155 at 300, 29 of 155 at 1200).

## 5. What the evidenced negatives add (9.160 (16))

**Answer: using the evidenced negatives keeps more planted links at the same number of chance links, and the gain falls almost entirely on links whose symptom is shared with two or more other planted modules, which is the co-active case 9.160 (16) asks about. The size at assessment rate 0.3 is overstated by a flaw in the comparison arm; at 0.1 the effect is smaller and less certain.**

Layer 1 only, 10 worlds, 333 planted links, a positive-unlabelled label model of the session's design (propensity 0.5, a share eps of pairs assessed). Planted links kept by the profile gain when at most 2 chance links per world are admitted, negatives used against negatives treated as unlabelled, with the worlds in which "used" keeps more / fewer:

| training perturbations | eps | used | as unlabelled | worlds more / fewer | fully observed labels |
|---|---|---|---|---|---|
| 300 | 0.1 | 85 | 77 | 5 / 1 | 159 |
| 300 | 0.3 | 113 | 76 | 10 / 0 | 159 |
| 1200 | 0.1 | 212 | 187 | 7 / 0 | 244 |
| 1200 | 0.3 | 208 | 154 | 9 / 1 | 244 |

By how many other planted modules share the link's symptom (at 2 chance links; used / as unlabelled / fully observed, of the links in the class):

| training perturbations | eps | 0 or 1 other (of 90) | 2 or 3 others (of 156) | 4 or more (of 87) |
|---|---|---|---|---|
| 300 | 0.1 | 46 / 42 / 56 | 32 / 27 / 76 | 7 / 8 / 27 |
| 300 | 0.3 | 50 / 47 / 56 | 50 / 23 / 76 | 13 / 6 / 27 |
| 1200 | 0.1 | 74 / 72 / 80 | 99 / 83 / 113 | 39 / 32 / 51 |
| 1200 | 0.3 | 75 / 73 / 80 | 95 / 67 / 113 | 38 / 14 / 51 |

- On links whose symptom has at most one other planted module the negatives add 2 to 4 links of 90 in every row: almost nothing. On links sharing a symptom with 2 or 3 others they add 5 to 28 links of 156, and with 4 or more, -1 to 24 of 87. The per-world difference is positive for the 2-or-3 class in 10 and 8 of 10 worlds at eps 0.3 (300 and 1200) and in 4 and 8 at eps 0.1; for the 4-or-more class in 6 and 6 at eps 0.3 and in 0 and 3 at eps 0.1.
- At 0 chance links the eps 0.1 result is not separated at 300 (56 against 52; 3 worlds up, 1 down) and weak at 1200 (176 against 160; 5 up, 3 down, one world contributing +10).
- The comparison arm is misspecified, by the script. A yes is coded positive when it is assessed or labelled, so a yes is labelled with probability eps + (1 - eps) x 0.5, which is 0.55 at eps 0.1 and 0.65 at eps 0.3, while both arms are fitted with propensity 0.5. The "used" arm's likelihood is still correct, because its unlabelled pairs are exactly the unassessed ones. The "as unlabelled" arm puts the assessed no's back among the unlabelled, where the correct propensity is 0.55 or 0.65, and fits them with 0.5. Its count falls from eps 0.1 to eps 0.3 at 1200 (187 to 154 at 2 chance links, 160 to 128 at 0) although it holds more labels, which is what that misfit would do. So part of the eps 0.3 difference is the baseline's misfit and not information in the negatives; the run does not say how much. I did not rerun it with the corrected propensity (the pass may not edit the repository and the worlds' label draws are not in the JSON).
- Used negatives never reach the fully observed reference: at 1200 and eps 0.3, 208 of 244 at 2 chance links; at 300, 113 of 159.

**How sure.** The direction, and that the benefit is on shared symptoms, is supported at both rates and sizes. The magnitude at eps 0.3 is not reliable for the reason above. Three further dependences: every arm holds the module activations at the joint fit made from the fully observed labels, so the measurement is of the links alone given known activations; the label model (propensity known to the fit, assessment at random) is the session's; and it is layer 1 only, with no trained arm.

## 6. How many links are reported as not determinable (9.160 (17))

**Answer: at the illustrative cut-off of 0.05, nearly all of them. With the fitted model standing in for the truth, as real labels would require, 160 to 180 of the 192 candidate links in each world at 300 training perturbations and 152 to 174 at 1200 are "not determinable", because almost every unplanted link is. Among planted links it is most of the 0.3 links and, at 300, a sixth to a quarter of the 0.9 links.**

Not-determinable links per world, floor `half_exp`, cut-off 0.05, range over the 10 worlds (total over worlds in brackets):

| training perturbations | model, alternative | all 192 candidates | planted (of 28 to 38) | 0.9 links (of 178) | 0.3 links (of 155) | unplanted (of 1587) |
|---|---|---|---|---|---|---|
| 300 | fitted, oracle | 160 to 170 | 10 to 21 | 0 to 7 (28) | 5 to 20 (118) | 1509 |
| 300 | fitted, mimic | 171 to 180 | 14 to 26 | 2 to 9 (49) | 6 to 23 (143) | 1562 |
| 300 | truth, oracle | 135 to 168 | 4 to 19 | 0 to 1 (1) | 4 to 19 (97) | 1383 |
| 300 | truth, mimic | 165 to 180 | 15 to 28 | 0 to 12 (58) | 9 to 23 (155) | 1540 |
| 1200 | fitted, oracle | 152 to 162 | 2 to 13 | 0 to 1 (2) | 1 to 12 (69) | 1510 |
| 1200 | fitted, mimic | 166 to 174 | 6 to 19 | 0 to 4 (6) | 3 to 19 (107) | 1578 |
| 1200 | truth, oracle | 141 to 160 | 0 to 4 | 0 (0) | 0 to 4 (19) | 1480 |
| 1200 | truth, mimic | 162 to 174 | 6 to 20 | 0 to 1 (1) | 6 to 20 (120) | 1569 |

- The `sqrt` form of the floor changes these counts by at most 2 links in a class at cut-off 0.05. At cut-off 0.25 the fitted-mimic counts are 14 / 105 / 1421 at 300 and 3 / 67 / 1508 at 1200 (0.9 / 0.3 / unplanted).
- The unplanted links. The floor compares the link at its strength with the link at 0. An unplanted link's fitted strength is at or near 0, so the two models are almost the same and the floor is near its greatest value: 95% to 99% of unplanted links are "not determinable" in every variant. Read so, the third state takes the place of "closed" for nearly every absent link. Under the reference price with the fitted mimic at 300, the 1920 candidates of the ten worlds are 95 open, 71 closed and 1754 not determinable; at 1200, 192 open, 37 closed and 1691 not determinable. This is the reading the page chose ("whatever the price decided"); under the other reading, where the third state replaces "closed" only, the count is the same less the open links with a high floor, which is 0 under the reference price at both sizes and 19 of the 0.9 links under the original price at 300.
- What would make "closed" sayable is a floor for a link of a stated strength, for example "a link of 0.3 here would have been seen". The run has that only for the planted links (the truth columns): against the oracle alternative a 0.3 link is not determinable in 97 of 155 cases at 300 and 19 of 155 at 1200, and against the mimic in 155 of 155 and 120 of 155. It does not compute it for the unplanted links, so the run cannot say how many absent links could be reported as closed to a stated strength.
- Oracle against mimic, the open choice of 9.160 (17): the mimic gives the higher count, as the weak-links pass found, by 21 more 0.9 links and 25 more 0.3 links at 300 and 4 and 38 at 1200 (fitted).
- The fitted model is an unreliable stand-in at 300. Fitted and true models disagree on the state of 45 of the 178 0.9 links under the mimic (18 not determinable from the fit only, 27 from the truth only) and 59 of the 155 0.3 links under the oracle (40 and 19). At 1200 the disagreement on 0.9 links is 5 (mimic) and 2 (oracle); on 0.3 links it is 33 (10 and 23, mimic) and 58 (54 and 4, oracle). For the 0.3 links against the oracle the fit errs toward "not determinable": the truth says 19 at 1200 and the fit 69.
- For comparison with 9.160 (10): the weak-links pass had 83 of 333 links of strength 0.9 over the mimic's cut-off at 300; here the truth-mimic count for the 0.9 links at 300 is 58 of 178, the same order.

**How sure.** The counts are exact for these worlds and are computed in layer 1 only, not for a trained head's links. Three things are open in 9.160 (17) and each moves the count: the cut-off (0.05 against 0.25 moves the 0.3 links from 143 to 105 at 300), the alternative (above) and what is done about links fitted at zero. The floor is the weak-links pass's own two-point bound, checked by one Fable pass and not against a textbook, and it assumes rows independent.

## 7. Check B: the attention (9.159 (4) to (7), (11) to (15))

**Answer: with fixed membership each arm recovers the functions planted in its own convention and not the other's, so the attention as ruled is right for a world that flips and wrong for one that does not, as on 1 December. Under churn the arm as ruled, and every arm that flips, loses the module's sign: it still orders perturbations but in the reverse direction for a share of modules. The sign carried forward cuts whole-module reversals by about ten times and does not prevent them. The contrast arm helps on the kinds it was added for and nowhere else; the key bias helps on one kind. The spread kind does not do its job: a single unflipped head recovers it.**

Spearman between the activation logit and the planted value, on the true members, mean over the kind's four modules and three seeds (page; sd over seeds 0.00 to 0.21 at churn 0):

| 1200 training perturbations, churn 0 | as ruled, planted unflipped | unflipped, planted unflipped | as ruled, planted flipped | unflipped, planted flipped | contrast, planted flipped | key bias, planted flipped |
|---|---|---|---|---|---|---|
| mean | 0.51 | 0.98 | 0.98 | 0.57 | 0.98 | 0.98 |
| signed_maximum_magnitude | 0.51 | 0.98 | 0.97 | 0.57 | 0.95 | 0.97 |
| median | 0.44 | 0.71 | 0.87 | 0.23 | 0.88 | 0.89 |
| signed_standard_deviation | 0.34 | 0.96 | 0.96 | 0.40 | 0.96 | 0.96 |
| power_mean | 0.42 | 0.98 | 0.98 | 0.44 | 0.97 | 0.98 |
| type_weighted | 0.39 | 0.65 | 0.77 | 0.38 | 0.77 | 0.81 |
| type_contrast | 0.40 | 0.20 | 0.08 | 0.39 | 0.38 | 0.25 |
| type_conjunction | 0.16 | 0.53 | 0.12 | 0.53 | 0.28 | 0.09 |
| least_moved | 0.23 | 0.33 | 0.42 | 0.27 | 0.33 | 0.45 |
| state_weighted | 0.39 | 0.99 | 0.99 | 0.49 | 0.96 | 0.97 |
| spread | 0.88 | 0.99 | 0.88 | 0.98 | 0.92 | 0.87 |

- The convention (9.159 (4)). On the six kinds a weighted mean can give (mean, signed maximum magnitude, median, signed standard deviation, power mean, state weighted; 72 modules), the arm as ruled reaches a mean of 0.96 on the flipped planting at 1200 and 0.34 to 0.51 by kind on the unflipped planting; the unflipped arm reaches 0.93 on the unflipped planting and 0.23 to 0.57 on the flipped. The two are mirror images. Which is right is a question about the physiology of a module's members and not one the run can answer. Members in the minority sign under the flip: 3.4 of 12 on average, 0 to 6.
- At 300 the arm as ruled is further from its own planting (0.65 over the 72 modules, against 0.90 for the unflipped arm on its own). The flipped planting uses the true members' signs formed from 1200 rows (a session choice), while the arm at 300 forms its signs from 300, so part of that gap is signs that differ between 300 and 1200 rows; the run does not separate this from having fewer labels.
- The node state of several channels (9.159 (5)) and `state_weighted`. The kind is recovered as well as the plain mean by the arm of the matching convention (0.99 against 0.98 at 1200, 0.94 against 0.95 at 300 for the unflipped arm). The second query number is larger on these modules than on the mean modules (mean absolute value 0.31 against 0.10, as ruled; 0.25 against 0.03, unflipped). The run has no arm without the second key (the one-number arm was the 1 December run's), so it cannot show that the reading of the state is what recovers the kind, or how far the planted value differs from a plain mean of the same members.
- The contrast arm (9.159 (6), (12)), paired with the arm as ruled module by module at churn 0. At 1200 on the flipped planting it is better on `type_contrast` by 0.30 (12 of 12 modules) and on `type_conjunction` by 0.16 (10 better, 2 worse), within 0.02 on the six weighted-mean kinds and lower on `least_moved` by 0.09 (3 better, 6 worse). At 300 it is better on `spread` by 0.20 and 0.25 (15 of 24 modules better, none worse) and at 1200 by 0.04 and 0.08. Its two scales take opposite signs on the kinds it helps (10 or 11 of 12 modules for `type_conjunction` and `spread`, 10 of 12 for `type_contrast` at 1200 flipped) and on none of the mean, median, signed standard deviation, power mean or state-weighted modules at 1200 flipped. It does not recover the two type kinds: 0.38 and 0.28 at 1200.
- The key bias (9.159 (13)), paired the same way: +0.17 on `type_contrast` at 1200 flipped (10 of 12 modules better, none worse), +0.04 on `type_weighted`, within 0.03 on every other kind at 1200; the mean over all 132 modules is +0.01 to +0.03 at churn 0. A small effect on one kind; the run does not make a case for it and does not show it is redundant either.
- The spread kind (9.159 (7), (14)). The unflipped arm recovers it at 0.98 to 0.99 in every seed, at both sizes and at every churn, with one head. 9.158 (19) records that the attention "cannot give spread"; that holds for weights that do not read the members' signed values. With 9.159 (15)'s second key, which reads the signed state, weights tilted toward the members that moved up make the weighted mean grow with the spread (inference from the script; its second query number on these modules is 0.24 on average). With the flip the same arm reaches 0.87 to 0.90 at 1200 and 0.53 to 0.82 at 300, and the contrast arm 0.85 to 0.99 at 1200 and 0.77 to 0.94 at 300. So this planting does not separate "spread" from "a weighted mean", and the run does not bear on 9.158's open item of an even statistic or the members' spread in the way 9.159 (7) intended. What it shows instead is that the flip, which gives each synthetic member a fixed and arbitrary sign here, removes most of the route a single head has to the spread.
- Kinds no arm recovers at 1200 and churn 0: `type_contrast` (best 0.46), `type_conjunction` (best 0.53, the unflipped arm), `least_moved` (best 0.45).

Churn and the module's sign (9.159 (11)). Per module, on the true members, the six weighted-mean kinds (72 modules per cell):

| training perturbations | churn | as ruled on the flipped planting: mean rho | mean absolute rho | modules below -0.2 | unflipped on the unflipped planting: mean rho | modules below 0.2 |
|---|---|---|---|---|---|---|
| 300 | 0 | 0.65 | 0.68 | 2 | 0.90 | 0 |
| 300 | 0.2 | 0.29 | 0.62 | 19 | 0.91 | 0 |
| 300 | 0.4 | 0.05 | 0.64 | 29 | 0.87 | 0 |
| 1200 | 0 | 0.96 | 0.96 | 0 | 0.93 | 0 |
| 1200 | 0.2 | 0.58 | 0.81 | 11 | 0.93 | 0 |
| 1200 | 0.4 | 0.01 | 0.46 | 24 | 0.90 | 0 |

- The page's means near zero under churn for the arm as ruled are an average of modules read the right way round and modules read reversed, not a loss of the function: at 1200 and churn 0.2 the mean absolute correlation is 0.81 while 11 of 72 modules are below -0.2 (9 of them below -0.6). The unflipped arm, on the same membership draws, has no module below 0.2 at any churn. The contrast and key-bias arms flip as well and fall the same way (page).
- The carried sign reduces reversals between consecutive epochs and does not remove them. Share of (epoch, module) pairs reversed, carried sign against the 1 December rule on the same draws: 0.013 to 0.014 against 0.17 to 0.18 at churn 0.2, and 0.027 to 0.032 against 0.27 to 0.28 at churn 0.4. That is about 8 reversals per module over the 599 epoch transitions at churn 0.2 and 16 to 19 at 0.4. Modules with no reversal at all: 62 of 132 at 1200 and churn 0.2, 7 of 132 at churn 0.4. Because the sign is carried, a reversal stays until the next one, and the readout's scale has to change sign after each.
- Reversals and reversed readings go together: at 1200 and churn 0.2, modules with no recorded reversal have a mean correlation of 0.83 (39 modules) and modules with at least one 0.29 (33 modules, mean absolute 0.75). At churn 0.4, 0.30 (4 modules) and 0.00 (68).
- The page's "test" column is 0.000 everywhere. It measures whether the test draw reverses against the last training epoch, and it shows that the test-time rule of 9.159 (11) does what it says. It does not measure whether the module is read with the sign the readout learned over training, which is what the table above shows failing.
- Reversal share by kind under the carried sign is highest for `spread` (0.050 to 0.075 at churn 0.2), whose members have no stable direction, and 0.002 to 0.014 for the other kinds at churn 0.2.

**How sure.** Three seeds, four modules of a kind per seed. The convention result is the same in every seed and both sizes. The loss of sign under churn is large and consistent across sizes (19 and 11 of 72 modules at churn 0.2; 29 and 24 at 0.4) and absent in the arm that does not flip, so it is the flip under churn and not the attention; attributing it to whole-module reversals rather than to members changing sign one at a time is supported by the split above but not proved, since the JSON holds a module's reversal share and not when its reversals fell. Dependences: churn here is random replacement around the true modules with identity kept, not modules re-formed from profiles; the matching across epochs is the session's (highest Jaccard index, not one to one) and 9.158 has ruled none; the contrast and key-bias arms were not run at churn 0.4.

## 8. What looks wrong or cannot be read as labelled

Checked against the script before listing; none is a fault in the fits themselves.

1. **The trained subset-code and data-chosen arms are one arm** (section 4). Their rows agree to one link at 300 and exactly at 1200 because the two costs have the same derivative per link. The layer-2 table has nine distinct price arms, not ten.
2. **The evidenced-negatives comparison arm is fitted with the wrong propensity** (section 5): a yes is labelled with probability 0.55 or 0.65 and the "as unlabelled" arm is fitted with 0.5. Its count falling as eps rises at 1200 is the visible sign. The "used" arm is unaffected.
3. **"Expected value above 0.5" is not comparable between the link forms** (section 1): for gate times strength the saved value is the product, so a 0.3 link cannot pass 0.5. The gate's expected value and the strength are not saved apart.
4. **The spread kind is recovered by one unflipped head at 0.98 to 0.99** (section 7), so it does not separate spread from a weighted mean as 9.159 (14) intended. The docstring's "a weighted mean with fixed weights stays near zero" is true and is not the case tested, the attention's weights not being fixed.
5. **The check-B "test" reversal column cannot be other than 0** in the sense that matters: the test signs are taken against the last epoch's centroid, which is the comparison the column makes. It reads as "no reversals at test" beside per-module correlations that are negative for 11 to 29 of 72 modules.
6. **Near-total "not determinable"** (section 6): 95% to 99% of unplanted links, because the floor for an unplanted link compares its fitted strength, near 0, with 0. The page states the choice; the consequence, that "closed" almost disappears, is not stated.
7. **Layer 1's joint fit stopped at its cap of 2000 iterations in 19 of the 20 fits** (both starts; one start of one fit stopped at 831). The two starts end 1 to 4 nats apart on average, so the fit is probably close, but the page does not report the cap being reached.
8. **Layer 1 and layer 2 disagree at 300 for the same price** (sections 3 and 4): the trained head opens 3.8 unplanted links per fit under the reference price where layer 1 admits 1 over the same three worlds, and its open set barely moves when the price goes from 5.26 to 8.7 nats. Not a fault, but the two layers are not two measurements of one thing at 300.
9. **The run block's times**: "2806 s of wall time with 4 workers, 39859 s of fitting" cannot both describe one session (4 x 2806 = 11224). The run was resumed from the cache of an earlier, partial run (commit 190843e holds a page from 347 fits); the fit code did not change between the two (the script's last change, 0124cd8, precedes both and touched rendering). The wall time is the resumed session's.
10. **The page's low-gain planted links (64 and 110 at 300; 28 and 57 at 1200) are not comparable with 9.160 (9)'s 7 and 32 and none**: these worlds hold 155 links of 0.3, which make up 55 of the 64, 95 of the 110, all 28 and 55 of the 57. For the 0.9 links alone the counts are 9 and 15 of 178 at 300 and 0 and 2 at 1200.
11. The page stamp names commit 9378722 and the branch head is 9fa9515: the first is the commit the page was generated at, and the second changed only the page, the JSON and the build log.

## Dated addition, 3 December 2026: the layer-1 rerun

A research pass on Fable (claude-fable-5-2), 3 December 2026, later the same day. The text above is kept as written; it describes the page at commit 9fa9515. This addition re-reads it against the page and JSON at commit 076cf76 (stamp 384dbcf), after three commits: d35a3f4 (the faults of section 8 that the session was asked to fix), 384dbcf (a module's number cost integrated in log space) and 076cf76 (layer 1 refitted with its joint fits run to convergence, the page re-rendered). Every number is from synthetic worlds built by `experiments/run_planted_head_checks_rerun.py` on 3 December 2026; nothing is measured on the project's graph or labels, and nothing is evidence about v5. "Old" is the JSON at 9fa9515 and "new" the JSON at 076cf76. The pass changed no code and not the page. Its scripts are `relayer1_*.py` in the folder beside this file, their outputs `relayer1_out_*.txt` there, and its log `planted_head_checks_rerun_reading_2026-12-03.relayer1.progress.md`.

What changed between the two JSONs: the 20 layer-1 records only. The 636 layer-2 and 120 check-B records are identical (compared record by record), so sections 1, 2, 3 and 7 can change only where they cite layer 1. In layer 1 two things changed at once: the joint fit behind every number (2000 iterations before, 5281 to 66064 now in the two starts the layer is read at), and the propensity of the evidenced-negatives comparison arm.

### A. The record's answers, one by one

**Section 0, items 1 to 3 and 7; sections 1, 3 and 7: stand.** They rest on layer 2 and check B, which did not change. Their layer-1 references:

- Section 2, "the reference price keeps 25 of 155 weak links at 1200 (16%) and 6 of 155 at 300": now 26 of 155 (17%) and 6. "On the three trained worlds alone layer 1 keeps 5 of 41 weak links at 1200": unchanged. Stands.
- Section 3, the trained set against layer 1's set on worlds 0 to 2: at 300 the gate head opens 4 to 17 links per fit that layer 1's rule rejects (2 to 10 planted) and misses 1 to 3 it keeps; at 1200 it opens 0 to 3 and misses 2 to 6 planted links (median layer-1 gain of the missed 0.9 links 12.98 nats, was 13.04). Unchanged but for world 0, where layer 1 now keeps 8 of 16 0.9 links at 300 (was 7) and one unplanted link at 1200 (was none). Stands.
- Section 4's layer-2 bullets: "that range of price moves 30 of the 0.9 links at 300 (102 kept to 72)" is now 31 (104 to 73); "layer 1 admits 1 over the same three worlds" at 300 is unchanged. Stand.

**Section 4 and item 4 of section 0 (the price): the answer stands; five numbers change, and one sub-claim no longer holds as worded.** New layer-1 table, as in section 4 (kept, and chance links with the range per world):

| arm | 300: 0.9 kept | 300: 0.3 kept | 300: chance in (per world) | 1200: 0.9 kept | 1200: 0.3 kept | 1200: chance in (per world) |
|---|---|---|---|---|---|---|
| a: (1/2) ln P (original) | 147 | 31 | 37 (1 to 6) | 173 | 58 | 15 (0 to 4) |
| b: log_symptoms, uniform, P_cancels | 128 | 13 | 22 (1 to 4) | 172 | 52 | 8 (0 to 3) |
| b: subset_code, uniform, P_cancels | 136 | 16 | 30 (1 to 6) | 173 | 57 | 19 (0 to 6) |
| b: log_candidates, uniform, P_cancels | 86 | 6 | 2 (0 to 1) | 168 | 26 | 1 (0 to 1) |
| b: log_candidates, arcsine, P_cancels | 89 | 5 | 1 (0 to 1) | 166 | 25 | 1 (0 to 1) |
| b: log_candidates, uniform, P_kept (min) | 73 | 3 | 0 | 157 | 13 | 0 |
| b: log_candidates, uniform, P_kept (harmonic) | 73 | 3 | 0 | 157 | 16 | 0 |
| b: log_candidates, no number cost | 104 | 8 | 8 (0 to 2) | 172 | 43 | 2 (0 to 2) |
| c: data-chosen rate, uniform | 147 | 30 | 63 (1 to 16) | 174 | 60 | 24 (0 to 8) |

- Largest moves from the old table: the original price keeps 31 of the 0.3 links at 300 (was 23); the reference admits a chance link at 1200 (was none) and 2 at 300 (was 3); the data-chosen rate admits 24 at 1200 (was 21) and the subset code 19 (was 15). Every other cell moved by at most 3.
- "One trade-off": stands for the arms that admit two or more chance links (against a flat threshold admitting as many, -17 to +7 links at 300 as before, and -3 to +2 at 1200). At 1200 the comparison can no longer be made for the arms that admit none or one: the greatest unplanted gain is now a single link at 7.37 nats with the next at 5.86, so a flat threshold "at one chance link" sits far below those arms' prices and they fall 12 to 22 links short of it. R still does not rank links (correlation with the gain 0.08 and 0.04; median 1.30 on 0.3 links against 1.58 on unplanted at 300).
- The frontier: with no chance link admitted, 84 of 178 and 5 of 155 at 300 (were 79 and 3), 165 and 26 at 1200 (were 168 and 29); with 13 chance links, 113 and 12 at 300 (were 122 and 13), 173 and 55 at 1200 (173 and 56). So "the 0.3 links cannot be kept without chance links (3 of 155 at zero chance at 300, 29 at 1200)" stands with 5 and 26.
- "The weak links are below the chance links": stands. Best chance link per world 5.88 nats on average at 300 (greatest 7.21; were 5.70 and 7.95) and 4.47 at 1200 (7.37; were 4.26 and 6.59). 0.3 links: median gain 0.61 at 300 (94 under 1 nat, 147 under 5.26) and 2.10 at 1200 (56 and 112). 0.9 links: median 6.84 at 300 (15 under 1 nat, 74 under 5.26) and 28.03 at 1200 (3 and 6); those under 1 nat sit on a symptom with 4 or 5 other planted modules in 12 of 15 and 3 of 3.
- Separated, paired over the 10 worlds: `log_symptoms` against `log_candidates` 10 of 10 on both counts at 300 (unchanged); the original price against the reference 10 of 10 on 0.9 links and chance links at 300, and at 1200 fewer 0.3 links out in 10 of 10 and more chance links in 9 (was 8); P_kept against P_cancels more 0.9 links out in 6 worlds at 300 (was 8) and more 0.3 links out in 7 at 1200 (unchanged). Stands; section 4's "7 to 10 of 10 worlds" becomes 6 to 10.
- **"P_kept at 1200 is dominated" no longer holds as worded.** It rested on both readings admitting no chance link. The reference now admits one, so at 1200 P_kept removes 1 chance link and leaves out 11 more 0.9 links and 13 more 0.3 links; at 300 it removes the reference's 2 chance links and leaves out 13 more 0.9 links and 3 more 0.3 links. The one chance link at 1200 is the 7.37-nat link of world 0, which the old fit had at 6.59 (B.2 below says where it comes from).
- Not separated: uniform against arcsine (a difference in at most 5 worlds, totals within 5 links, both directions); `min` against `harmonic` (at most 2 worlds); the data-chosen rate against the original price on planted links (it admits more chance links, 63 against 37 at 300 in 7 worlds, 24 against 15 at 1200). Stands.
- **A module's own numbers (9.160 (8)): the figures change.** The record gave 8.41 nats per module with P cancelling and 13.92 with P kept at 300, 6.79 and 13.69 at 1200. The page now gives 16.27 and 21.78, 18.76 and 25.66. The median per module barely moved (6.65 and 7.08; old 6.31 and 6.80); the mean is carried by a tail (greatest 186.68 and 1211.06 nats; 37 and 18 of 160 modules over 20 nats; without those the mean is 7.49 and 7.34). B.3 below says which modules. The statement that these numbers "bear on no comparison here" stands.
- "How sure": the joint fit is now 88.5 and 89.5 nats below the planted loss on average at 300 (from the truth, from neutral) and 79.8 and 76.0 at 1200; convergence lowered the better fit by 3.1 and 3.2 nats on average (0.8 to 6.8 by world). "Its convergence is not shown" is answered: all 40 fits of the two starts converged by the script's rule (27 by the change in loss, 13 by L-BFGS-B's own). The two starts did not come together: they end 2.95 nats apart on average at 300 (greatest 7.11) and 5.50 at 1200 (greatest 14.93), against 2.78 and 4.88 before (B.1).

**Section 5 and item 5 of section 0 (evidenced negatives): the direction stands; the size at eps 0.3 is about half what the record gave, as it suspected; where the gain falls is less sharp.** The comparison arm is now fitted with propensity 0.55 and 0.65 (stored in the JSON; I checked the three likelihood terms in `symptom_negative_log_likelihood` against the label model in `link_world`, and they match for both arms). Planted links kept at 2 chance links per world, of 333:

| training perturbations | eps | used | as unlabelled | worlds more / fewer | fully observed labels | old: used / as unlabelled |
|---|---|---|---|---|---|---|
| 300 | 0.1 | 89 | 74 | 5 / 3 | 162 | 85 / 77 |
| 300 | 0.3 | 113 | 94 | 7 / 2 | 162 | 113 / 76 |
| 1200 | 0.1 | 212 | 188 | 8 / 2 | 241 | 212 / 187 |
| 1200 | 0.3 | 207 | 188 | 9 / 0 | 241 | 208 / 154 |

By how many other planted modules share the link's symptom (used / as unlabelled / fully observed):

| training perturbations | eps | 0 or 1 other (of 90) | 2 or 3 others (of 156) | 4 or more (of 87) |
|---|---|---|---|---|
| 300 | 0.1 | 47 / 42 / 57 | 33 / 26 / 79 | 9 / 6 / 26 |
| 300 | 0.3 | 49 / 48 / 57 | 51 / 38 / 79 | 13 / 8 / 26 |
| 1200 | 0.1 | 74 / 72 / 79 | 101 / 86 / 113 | 37 / 30 / 49 |
| 1200 | 0.3 | 74 / 74 / 79 | 96 / 90 / 113 | 37 / 24 / 49 |

- The difference at eps 0.3 is 19 links at both sizes (was 37 and 54). The baseline no longer falls as eps rises (74 to 94 at 300; 188 and 188 at 1200), so the sign the record pointed to is gone.
- By sharing: 0 to 5 links of 90 with at most one other module (was 2 to 4), 6 to 15 of 156 with 2 or 3 others (was 5 to 28), 3 to 13 of 87 with 4 or more (was -1 to 24). The per-world difference is positive for the 2-or-3 class in 6 and 6 of 10 worlds at eps 0.3 (was 10 and 8) and 5 and 8 at eps 0.1; for the 4-or-more class in 5 and 6 at eps 0.3 and 2 and 3 at eps 0.1. So "almost only on shared symptoms" stands as a direction and is weaker than the record's tables showed: item 5's "38 against 14 of 87" at 1200 and eps 0.3 is now 37 against 24, and "75 against 73 of 90" is 74 against 74.
- At 0 chance links: 57 against 52 at 300 and eps 0.1 (3 worlds up, none down), 85 against 68 at eps 0.3 (7 up, 1 down), 179 against 164 at 1200 and eps 0.1 (5 up, 2 down, one world +9), 186 against 166 at eps 0.3 (6 up, 2 down).
- Not in the record: at 1200 the benefit does not grow with the assessment rate (24 links at eps 0.1, 19 at eps 0.3; the "used" arm 212 and 207), and at 300 it is 15 and 19.
- Used negatives still do not reach the fully observed labels (207 of 241 at 1200 and eps 0.3; 113 of 162 at 300). The three dependences the record lists stand; the first (activations held at the joint fit) matters more than it said (B.2).

**Section 6 and item 6 of section 0 (not determinable): stands; no count moves by more than 4 among planted links.** Fitted model, cut-off 0.05, `half_exp`: all 192 candidates per world 159 to 168 (oracle) and 171 to 179 (mimic) at 300, 153 to 161 and 165 to 174 at 1200 (the record: 160 to 180 and 152 to 174). Totals, 0.9 / 0.3 / unplanted:

| training perturbations | fitted, oracle | fitted, mimic | truth, oracle | truth, mimic |
|---|---|---|---|---|
| 300 | 28 / 115 / 1500 | 49 / 139 / 1560 | 1 / 97 / 1385 | 58 / 155 / 1541 |
| 1200 | 2 / 70 / 1509 | 6 / 105 / 1581 | 0 / 19 / 1478 | 1 / 120 / 1570 |

- Under the reference price with the fitted mimic: 94 open, 78 closed and 1748 not determinable of 1920 at 300 (were 95, 71, 1754); 195, 33 and 1692 at 1200 (192, 37, 1691). "Closed almost disappears" stands. Open links with a high floor: 0 under the reference at both sizes, 18 of the 0.9 links under the original price at 300 (was 19).
- Cut-off 0.25, fitted mimic: 15 / 104 / 1413 at 300 and 3 / 65 / 1500 at 1200. The `sqrt` form still differs by at most 2 in a class.
- Fitted against true model: unchanged on the 0.9 links (45 of 178 at 300 under the mimic, 18 and 27; 5 and 2 at 1200); on the 0.3 links 56 of 155 at 300 under the oracle (37 and 19; was 59), and at 1200 31 under the mimic (8 and 23) and 59 under the oracle (55 and 4). The truth says 19 at 1200 and the fit 70. So the fitted model's misstatement did not come from the fit stopping early.
- A correction to the record's wording, not caused by the rerun: "95% to 99% of unplanted links" holds for the fitted model (94.5% to 99.6% now); for the truth-oracle row at 300 it is 87% (1385 of 1587; 1383 before).

**Section 8.** 8.1: the page now says so under "Every trained price arm"; nothing was refitted. 8.2: fixed (above). 8.3: the page now says the column is not compared across forms; the 312 gate-times-strength fits on the page predate the change, so the expected gate alone still cannot be read for them. 8.5: the column is gone. 8.7: fixed (above). 8.9: the run block now adds up (3909 s of wall time with 4 workers for 15457 s of fitting). 8.10: the page gives the split, 63 (8; 55) under 0.1 nat and 109 (15; 94) under 1 nat at 300, 27 (0; 27) and 59 (3; 56) at 1200. 8.4, 8.6, 8.8 and 8.11 are as they were.

### B. What the record did not ask about and a reader of 9.160 needs

**B.1. The converged joint fit's activations are not the planted ones, and the layer is read at whichever start ends lower.** The JSON does not hold the fitted scales and biases, so `relayer1_scales.py` repeated the two joint fits of world 0 at both sizes with the script's own functions (the losses reproduce the JSON's to four decimals, and the gains exactly). In the fit the layer is read at, 9 of 16 modules at 300 and 6 of 16 at 1200 have a step for an activation (under a tenth of the training rows strictly between 0.01 and 0.99, where the planted activations have 78% to 96%), with scales up to 113 and 370 against planted 2 to 15 and biases down to -129 and -577. Four modules at each size correlate under 0.5 with their planted activation (0.13 to 0.45 at 300; 0.17 to 0.43 at 1200), and are active on a handful of rows: at 1200, modules 1, 4, 13 and 15 are on in 19, 12, 16 and 6 rows of 1200 where the planted activation is over 0.5 in 269 to 292. At 1200 the step modules are the five with no 0.9 link and one with a single 0.9 link; the ten others correlate with their planted activation at 0.93 or more. The fit from the truth start has no module under 0.54 at either size but ends 4.2 and 7.0 nats higher, so the layer is read at the neutral start in this world. The two starts' gains differ by more than 1 nat on 19 of 192 links at 300 and 14 at 1200, and their sets over ln 192 differ in 2 links and 1. This was already so in the old fit (after 2000 iterations: 7 and 5 step modules at the neutral start, the same four under 0.5); convergence sharpened it and did not cause it. Two worlds of twenty were inspected, both seed 0.

**B.2. The chance links of layer 1 come with those free activations.** `relayer1_truth_gains.py` computes the same profile gains with the module activations held at the planted ones (links and leaks free), for all 20 world-sizes. Pooled over the ten worlds:

| training perturbations | activations | best chance gain per world, mean (greatest) | unplanted links over 1 nat | flat ln 192: 0.9 / 0.3 / chance | flat (1/2) ln n: 0.9 / 0.3 / chance | no chance link: 0.9 / 0.3 | 13 chance links: 0.9 / 0.3 |
|---|---|---|---|---|---|---|---|
| 300 | old joint fit | 5.70 (7.95) | 202 | 102 / 8 / 6 | 148 / 23 / 37 | 79 / 3 | 122 / 13 |
| 300 | converged joint fit | 5.88 (7.21) | 209 | 104 / 8 / 8 | 147 / 31 / 37 | 84 / 5 | 113 / 12 |
| 300 | planted | 2.48 (4.94) | 32 | 82 / 2 / 0 | 119 / 7 / 3 | 86 / 2 | 151 / 23 |
| 1200 | old joint fit | 4.26 (6.59) | 123 | 172 / 40 / 1 | 173 / 55 / 13 | 168 / 29 | 173 / 56 |
| 1200 | converged joint fit | 4.47 (7.37) | 135 | 172 / 43 / 2 | 173 / 58 / 15 | 165 / 26 | 173 / 55 |
| 1200 | planted | 2.15 (3.47) | 33 | 169 / 34 / 0 | 173 / 44 / 0 | 173 / 44 | 176 / 75 |

- With the activations known no unplanted link passes ln 192 at either size, and the original price admits 3 and 0 chance links where layer 1 reports 37 and 15. The joint fit raises the gain of a 0.9 link by 1.7 and 2.0 nats on average and puts 169 and 85 unplanted links more than 1 nat above their gain at the planted activations (2 and 0 below).
- The modules with 0.3 links only (41 of 160) carry a disproportionate share: 14.3% of their unplanted links gain over 1 nat at the fit at 1200 against 6.4% on the other modules (2.1% on both at the planted activations), both unplanted links over ln 192 at 1200 are theirs, and of the 20 greatest unplanted gains 10 are theirs at 1200 and 8 at 300 (they hold 27% of the unplanted links).
- What this bears on in section 4: the ordering of the arms by chance links admitted is a statement about the price with freely fitted activations. The record's "its gains include fitted noise" is this, now with a size. The 0.3 links are few under either: with no chance link, 5 and 26 of 155 at the fit, 2 and 44 at the planted activations. The number cost R and the P_kept arms were not recomputed at the planted activations, so only the flat thresholds are compared.
- It bears on section 5 the same way: the evidenced-negatives arms and their fully observed reference (162 and 241 of 333 at 2 chance links per world) are measured at the joint fit's activations; at the planted activations the fully observed reference is 184 and 257.

**B.3. The module-number figures (9.160 (8)) now measure the runaway modules.** The heavy tail of B.1's steps is the tail of the table: module 15 of world 0 at 1200 (scale 160.8, bias -577.0, on in 6 rows) costs 1211.06 nats by itself. Over 20 nats: 14 of the 41 modules with 0.3 links only against 4 of the 119 others at 1200, 17 against 20 at 300; nine modules over 50 nats at 300 and four at 1200, in 5 and 4 of the ten worlds. The cost is taken one number at a time with the other held, under a normal prior of sd 10 on a scale and a bias the joint fit leaves unpenalised, so for these modules it reads mostly how far the fit ran, which the stopping rule sets. The median (6.65 and 7.08 nats per module) is the figure that describes a module whose activation the labels pin down.

**B.4. Layer 1's counts move by several links with the fit.** Between the old and the converged fit, gains correlate at 0.998 (300) and 0.9999 (1200) and no planted link at 1200 moved by 2 nats, yet the original price's 0.3 links at 300 went from 23 to 31, the zero-chance frontier from 79 to 84 and 168 to 165 of the 0.9 links, and the 13-chance frontier at 300 from 122 to 113. Differences between arms of fewer than about ten links pooled over the worlds are inside that movement unless they are paired and one-directional by construction (a higher price keeps a subset).

### C. What looks wrong

1. **"Converged" does not mean a stationary point for the step modules.** 27 of the 40 fits the layer is read at stopped because the loss fell by less than 0.001 nats in 1000 iterations, with scales still in the hundreds; the page itself notes the loss "still falling slowly" in its probe. The two starts end up to 14.9 nats apart, more than before. The loss is not bounded below in a scale that sharpens a step, so no cap would settle it; the fit has no penalty on scale or bias. The page's convergence table is accurate as a report of the rule; it should not be read as "one optimum was found".
2. **The mean in the module-numbers table is not a typical value** (B.3). The page gives the median and the greatest beside it, which is enough to see it; a reader taking 16.27 or 18.76 as "the cost of a module's two numbers" would be wrong by a factor of 2.5.
3. **The page's layer-1 heading still says "a fit that can represent the world".** The form can (the head's form at the true parameters reproduces the planted loss, +0.00). The fit the layer is read at is a different model from the planted one in a quarter to a half of the modules of the world inspected (B.1), and its chance links are its own (B.2). Nothing on the page says so.
4. **8.3 is fixed for future fits only**: no fit on this page has the gate and the strength apart.
5. **One figure of the record's section 6 was loose before the rerun** (the 87% cell, above).

None of these is an error of arithmetic in the page that I found: the tables I recomputed from the JSON (every arm, the evidenced negatives, the three states, the drift) agree with the page.
