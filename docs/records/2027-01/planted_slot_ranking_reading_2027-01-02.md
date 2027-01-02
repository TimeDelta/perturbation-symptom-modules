# Reading of the planted check of residual-ranked module slots (decision 9.213), 2 January 2027

A reading on Fable, by the session that built the check, of `docs/generated/planted_slot_ranking_check.md` as
generated on 2 January 2027 at commit `d2d64af6`. **Every number here is of synthetic planted worlds** (World 2 of
the planted growth check of decision 9.161, with a labelling process planted over it). None is measured on a release
or build of the project's graph or on its labels, and none is evidence about them. The recommendations at the end are
the session's and rule nothing.

The numbers that are not on the generated page (the pooled means, the comparisons by seed and the module sizes) were
computed from `docs/generated/planted_slot_ranking_check.json` by the two scripts in
`docs/records/2027-01/planted_slot_ranking_reading_2027-01-02/`: `tabulate_by_arm.py` (given the JSON's path) and
`by_seed_and_module_sizes.py` (run from the repository's root with `PYTHONPATH=.`).

## 1. What was asked

The owner proposed on 30 December 2026 "tying the module growth to their ability to the improve the score on examples
that were previously marked wrong like a boosting algorithm", preferred the use that ranks which grown modules take
the head's slots "while keeping the description length admission floor", and asked whether "we can tune the hyper
params like weight cap in the planted worlds". Row 9.213 records the check against the rows. This reading answers
three questions from the run:

1. Does ranking the grown modules by the labels' residual give the slots to the planted modules?
2. Does a cap on the weight one labelled pair carries matter once some labels are false reports, and where is it best?
3. Is the boosting part, the extra weight on what the head gets wrong, what helps?

## 2. The run

36 worlds: seeds 0 to 5, coupling kappa 1, 2 and 4, and 300 and 1000 training perturbations, each under a planted
false-report rate b of 0, 0.02, 0.05 and 0.1 and a labelling propensity pi of 1 and 0.5. Growth by the ruled rule
leaves 45 to 70 distinct modules for 8 slots. The 24 worlds at kappa 2 and 4 are the ones whose planted modules
co-move; in them a grown module matching a planted one (Jaccard index at least 0.5) exists for 4.83 of the 8 planted
modules on average, which is the most any ranking can place. The 12 worlds at kappa 1 are the control with no extra
coupling, where 1.58 of 8 are available.

At pi = 1 the planted b of 0.02, 0.05 and 0.1 make 9, 19 and 32 per cent of the labelled pairs false reports; at
pi = 0.5 they make 16, 31 and 47 per cent, and about 48 per cent of the real links carry no label. For comparison
only: the registered per-pair rates of `configs/label_false_report_rates.csv` have a median of 0.41 over 962 pairs.
That file states a rate for a labelled pair, which is nearer the planted share of false reports than the planted b.

**The 24 coupled worlds are not 24 independent draws.** They are 6 seeds, each at two couplings and two training
sizes, and a seed's graph, planted modules and labelling draws are shared across those four. Counts of worlds below
are given with the 6 per-seed means beside them where a claim rests on them.

## 3. What the run shows

### 3.1 Residual ranking places planted modules far above chance, and below a plain likelihood ranking

Planted modules given a slot, coupled worlds, mean over all 8 label conditions (of 4.83 available):

| arm | given a slot | test AUROC |
|---|---|---|
| `random` | 0.95 | 0.565 |
| `uncapped` | 2.58 | 0.643 |
| `cap_2` | 3.09 | 0.662 |
| `sourced_contamination` | 2.94 | 0.654 |
| `sourced_generative_strongest_symptom` | 3.18 | 0.664 |
| `largest` (reads no label) | 3.29 | 0.652 |
| `likelihood_gain` | 3.85 | 0.683 |
| `best_match` (the ceiling for 8 slots) | 4.83 | 0.695 |
| `every_grown_module` (no slot limit) | n/a | 0.698 |
| `planted_modules` | n/a | 0.776 |

Every residual arm is below `likelihood_gain` on the planted modules placed, in 19 to 23 of the 24 coupled worlds, and
on test AUROC, in 21 to 24 of 24. For the best capped arm, `cap_2`, the difference by seed is -0.19, -1.47, -0.66,
-0.25, -1.44 and -0.56 planted modules and -0.011 to -0.042 AUROC, negative in all six seeds. The control worlds agree:
1.18 of 1.58 for `likelihood_gain` against 0.67 to 0.88 for the residual arms.

`likelihood_gain` fits one head on every grown module and keeps the eight whose removal would cost the training
labels' code length most, every pair at weight one. It is the comparator nearest to the pruning that decision 9.161
(h) dropped, in forward form.

**What this comparison does not isolate.** `likelihood_gain` differs from the residual arms in two ways at once: it
ranks from one joint fit instead of filling slots one at a time, and it scores a module by its exact gain at the
fitted activation instead of by a linear covariance with the weights. So the run shows that this residual ranking is
worse than that likelihood ranking. It does not show which of the two differences is responsible.

### 3.2 The cap matters under false reports, and it is best where the boosting weight is nearly switched off

Planted modules given a slot, coupled worlds, by planted false-report rate (both propensities pooled):

| arm | b = 0 | b = 0.02 | b = 0.05 | b = 0.1 |
|---|---|---|---|---|
| `uncapped` | 2.90 | 2.75 | 2.50 | 2.17 |
| `cap_1` | 3.02 | 3.10 | 3.08 | 2.88 |
| `cap_2` | 3.12 | 3.15 | 3.15 | 2.94 |
| `cap_4` | 3.10 | 3.15 | 3.00 | 2.88 |
| `cap_8` | 2.98 | 2.85 | 2.73 | 2.60 |
| `cap_16` | 2.96 | 2.88 | 2.65 | 2.58 |
| `sourced_generative` | 2.90 | 2.96 | 2.83 | 2.73 |
| `sourced_contamination` | 2.90 | 3.02 | 3.06 | 2.79 |
| `likelihood_gain` | 3.92 | 3.83 | 3.81 | 3.83 |

- The uncapped ranking loses a quarter of what it places as b rises from 0 to 0.1 (2.90 to 2.17). The arms capped at
  1, 2 or 4 lose 0.14 to 0.22. This is the sensitivity to label noise the first reply to the owner warned of, and the
  cap the owner proposed does bound it.
- Caps of 1, 2 and 4 are indistinguishable from one another: a flat region, with 8 and 16 between it and no cap.
  `cap_2` against `uncapped`, by seed: +0.56, +0.28, +0.78, +0.34, +0.03 and +1.06 planted modules, positive in all
  six; at b = 0.1 alone the six are +1.13, +0.38, +1.00, 0.00, -0.25 and +2.38, and at b = 0 alone +0.25, +0.13,
  +0.63, 0.00, -0.13 and +0.50.
- **The best caps are the ones that remove the boosting.** The uncapped weight of a labelled positive is
  (1 - f) / f, which is above 1 whenever the head scores the pair below one half, and labels here are rare, so under
  `cap_1` nearly every labelled positive carries the same weight whether the head gets it right or wrong. The arms
  that keep the emphasis on what the head gets wrong (`uncapped`, `cap_16`, `cap_8`) are the worst at every b,
  including b = 0, where no label is false. In these worlds the extra weight on hard examples did not help anywhere.
- `likelihood_gain` does not move with b (3.92 to 3.83).

### 3.3 The sourced cap: the generative reading barely binds, the contamination reading lands near the tuned cap

`sourced_generative` uses the likelihood's own weight at the planted b, bounded at (1 - b) pi / b: 49, 19 and 9 at
pi = 1. The fitted head seldom scores a labelled positive low enough for a bound that loose to bind, so the arm sits
close to `uncapped` (+0.28 planted modules over all conditions; by seed +0.31, +0.28, +0.25, +0.13, -0.03, +0.72).
`sourced_contamination` reads the rate as the share of labelled pairs that are false reports, which gives bounds of
about 10, 4 and 2 at pi = 1, and it tracks the tuned caps once b is 0.02 or more (3.02, 3.06 and 2.79 against
`cap_2`'s 3.15, 3.15 and 2.94). At b = 0 both sourced arms are the uncapped arm by construction, and the uncapped arm
is a little below the capped ones there too.

So a cap that needs no tuned number exists and does most of what the tuned cap does, under one of the two readings of
the false-report rate. Which reading amendment item 47's rate supports is a question about that item which this
check cannot answer; the registered rate is stated of a labelled pair.

### 3.4 The largest modules do as well as the residual ranking where coupling is planted, and that is the world's doing

`largest` reads no label and places 3.29 of 4.83 in the coupled worlds, above every residual arm, with test
AUROC inside their range. It is not a finding about size. At kappa 4 the grown modules that match a planted module
have a median of 10 members against 4 for the rest (90th percentile 6), and at kappa 2 the medians are 12 against 8:
the extra coupling that makes a planted module findable also makes it large. In the control worlds, where nothing is
coupled more tightly, the medians are 11.5 against 13, and `largest` places 0.08 of 1.58, below `random`'s 0.20.
The comparison is also unstable across seeds (`cap_2` against `largest`: +0.16, -1.19, -0.25, +0.22, -1.09, +0.94).

### 3.5 The slot limit costs more than any ranking recovers

The head that reads every grown module, about 60 of them, has a higher test AUROC than any eight-slot arm the labels
could choose: 0.698 against 0.683 for `likelihood_gain` in the coupled worlds (by seed +0.031, +0.018, +0.021,
+0.007, +0.013, +0.001) and 0.688 against 0.648 in the control worlds (higher in 12 of 12). It matches the eight-slot
ceiling `best_match` in the coupled worlds (0.698 against 0.695) and exceeds it in the control worlds (0.688 against
0.645), where few planted modules are available to match and the signal sits in modules that overlap them only
partly. No description-length price for a module or a link is charged in this check, so this says what the slot limit
costs in prediction and nothing about what an unlimited head costs in description length or in the number of modules
a reader has to interpret.

### 3.6 Fewer labels weaken every label-reading ranking

At 300 training perturbations and pi = 0.5 `likelihood_gain` places 2.42 to 3.08 of 4.75 and the residual arms 1.50
to 2.58, against 3.58 for `largest`. At 1000 training perturbations `likelihood_gain` holds at 4.17 to 4.33 of 4.92
under pi = 0.5. The project's labels are sparse, so the small-sample cells are the ones nearer its situation, and in
them no ranking that reads the labels is reliable.

### 3.7 One pooling result that this world cannot judge

`sourced_generative_strongest_symptom`, which scores a module by its largest covariance over the symptoms instead of
their sum, is the best residual arm (3.18; against `uncapped` by seed +0.75, +0.78, +0.69, +0.09, +0.72, +0.59) and
holds at b = 0.1 (3.12). Every World 2 symptom is driven by exactly one planted module, which is the case the largest
covariance is suited to, so the world favours it by construction and the result is not read as a choice of pooling.

### 3.8 What the cap does to the false reports' weight is small

Under `uncapped` at b = 0.1 the false reports carry 45 per cent of the labelled positives' weight, against about 40
per cent of the labelled pairs (32 and 47 per cent at the two propensities). Under `cap_1` they carry 42 per cent.
The cap moves that share by three points while it moves the planted modules placed by 0.7, so the share of weight on
false reports is not what explains the cap's effect. What does (for instance the concentration of weight on a few
pairs, which was not measured) is not established by this run.

## 4. Limits

- Synthetic worlds only, one pass, modules formed once. Nothing here tests re-forming each epoch, the matching across
  epochs, or whether a module that holds a slot keeps it, which is where a residual ranking could oscillate.
- One module per symptom, which bears on 3.7 and may bear on how well any ranking works.
- b and pi are uniform and are given to the head as planted. Item 47's rate differs by pair, and a head given a wrong
  rate was not run.
- The candidate score, the pair weight and the grids are the session's (listed on the page). A residual ranking with
  another score could do better, and 3.1's comparison does not isolate the weighting.
- Six seeds, shared across coupling and training size.
- The Fahlman and Lebiere quotation in the script's docstring is from the session's memory of the paper, which was
  not read for this build and is not in `docs/references.bib`. Long and Servedio 2010 was likewise not read; its
  Crossref record exists (doi 10.1007/s10994-009-5165-z).

## 5. The session's recommendations, which rule nothing

1. **Do not adopt a boosting weight for the slots.** In these worlds the emphasis on what the head gets wrong was the
   worst setting at every false-report rate, including none, and the best cap was the one that removed it.
2. **If the labels rank the slots at all, the plain likelihood gain is the candidate, not the residual.** It placed
   more planted modules in 19 to 23 of 24 coupled worlds, did not move with the false-report rate, and needs no cap.
   It is close to the pruning 9.161 (h) dropped, so taking it up would reopen that ruling in a narrower form (which
   modules the head reads, not which modules exist), and the owner would have to say so.
3. **Before either, look at whether the slots should be limited.** The unlimited head predicted best here, and 9.158
   (9) already rules the number of modules unfixed. Whether a fixed number of slots survives is point 6 of question 1
   of the growth wiring sheet and is the owner's.
4. **A weight cap, should one be wanted elsewhere, belongs at 1 to 4 on these worlds**, and the contamination reading
   of the sourced rate gives nearly the same result with no tuned number once any false report is planted.
5. **One further run would settle what 3.1 leaves open**: a residual arm that scores a candidate by its exact gain
   from a short fit, so that the stagewise order is the only difference from `likelihood_gain`. It is about as much
   compute again. It is not recommended unless the owner still wants a boosting weight after reading this.
