# Engineering note: rerun of the planted growth check after the 3 December 2026 fixes (decision 9.161)

3 December 2026. Engineering pass (Claude Opus 4.8), not research: the numbers below are reported, not interpreted
for 9.158 or 9.161 (that is a Fable pass, CLAUDE.md "Models"). Everything here is measured on the synthetic worlds of
`experiments/run_planted_growth_check.py` (no release, no v5 graph). The "after" numbers are from
`docs/generated/planted_growth_check.{md,json}` regenerated at commit `f361fd5` on 2026-12-03 (full default sweep,
3 world seeds, 1488 s). The "before" numbers are the page the Fable reading read (branch `growth-check-9161-wip`,
page stamp `d433c4c`) and that reading, `docs/records/2026-12/planted_growth_check_reading_2026-12-03.md`.

The five changes are those the owner asked for after the reading; each is listed with the before/after numbers that
matter. World 1 recovery is "planted modules whose best match has Jaccard >= 0.5", of 8; precision/recall are the
mean over the planted modules of the best match's precision/recall; cells are the mean over the 3 world seeds.

## 1. World 2 signs/labels no longer move with the training size (reading fault 3)

Before: `second_world` took the flip of 9.158 (8) on the first `num_training` columns, so the planted signs and the
labels moved with the training size; the reading measured 135 of 720 planted members changing sign and a mean 7.4%
(4.4%-11.9%) of test labels differing between P 300 and P 1000, against the code's own comment.

After: the flip and the labels are taken over the full largest training set, fixed for a world. Verified directly on
the default worlds (600 nodes, seeds 0, 1, 2; kappa 1, 2, 4): the planted signs, the shared test-row labels and the
test-row planted probabilities are identical between the P 300 and P 1000 worlds of every seed and kappa (no
differences). The page's planted AUROC is now equal for P 300 and P 1000 within a seed where it was 0.789 vs 0.793.

## 2. The pruned arms get a like-for-like random-and-pruned control (reading fault 1)

Before, the random-group column for a pruned arm was a pool drawn with the sizes of the already-kept grown modules and
read whole (not pruned); the kept grown modules had been selected by the labels and the groups had not. The page's
pruned gap (grown minus random, `local_peaks`, n floor) was +0.075 at P 300 and +0.117 at P 1000.

After, the control is a pool with the sizes of all the grown modules (before pruning), pruned by the same
`prune_by_description_length` and refit. The pruned AUROC, grown vs random-and-pruned (`local_peaks`, n floor, mean
over symptoms then 3 seeds), with the kept counts:

| kappa | P | grown AUROC | random-and-pruned AUROC | grown - random | grown kept | random kept |
|---|---|---|---|---|---|---|
| 1 | 300 | 0.626 | 0.637 | -0.010 | 74.3 -> 5.7 | 74.3 -> 5.0 |
| 1 | 1000 | 0.685 | 0.653 | +0.032 | 64.0 -> 7.7 | 64.0 -> 6.7 |
| 2 | 300 | 0.666 | 0.654 | +0.012 | 82.3 -> 6.7 | 82.3 -> 6.7 |
| 2 | 1000 | 0.728 | 0.699 | +0.029 | 78.7 -> 9.7 | 78.7 -> 9.7 |
| 4 | 300 | 0.653 | 0.663 | -0.010 | 81.7 -> 9.3 | 81.7 -> 10.0 |
| 4 | 1000 | 0.722 | 0.689 | +0.033 | 85.0 -> 12.7 | 85.0 -> 15.0 |

So with the fixed control the pruned grown-minus-random difference is -0.010 to +0.033 (P 300: -0.010 to +0.012; P
1000: +0.029 to +0.033), against the before page's +0.075 (P 300) and +0.117 (P 1000); the random pool is pruned to
a count close to the grown one. The unpruned (`none`) difference in the same cells is +0.013 to +0.029. The
unpruned comparison is kept in the page beside the pruned one.

## 3. The "matched" count is split so it cannot read as a recovery of 8 (reading fault 2)

Before: one `matched` count per arm that counted grown modules clearing Jaccard 0.5; its maximum over all arms was 38,
readable as "recovered 38 of 8". After: `growth_measures` reports `planted_recovered` (planted modules whose best
match clears 0.5; maximum over all arms 8, never above the 8 planted) apart from `grown_modules_matched` (grown
modules clearing 0.5; maximum over all arms still 38, now labelled as grown modules). The page column is
"recovered of 8 / grown modules matched"; the number is kept, the label fixed.

## 4-5. The two new admission arms, against the n and effective-n floors (owner's / reading's suggestions)

Both new arms are grown for the `local_peaks` seed arm with each floor. shared_factor projects the top 5 principal
components of the candidate profiles out of every profile before the centroid cosine (the rule's estimate of the 5
shared latent column factors World 1 mixes in at weight sqrt(c); the true factors are not given to the rule, so at
c = 0 it removes the 5 highest-variance directions instead). min_to_members admits the frontier node whose minimum
|cosine| with the current members clears the floor, rather than its cosine with the centroid.

Recovered of 8 / precision, `local_peaks`, mean over 3 seeds, at column correlation c = 0, 0.5, 0.9, for the n-floor
baseline, the effective-n arm, and the two new arms on the n floor:

noise 0.5, n = 100:
| c | centroid, n | centroid, effective n | shared_factor, n | min_to_members, n |
|---|---|---|---|---|
| 0 | 8.0 / 1.00 | 8.0 / 1.00 | 3.0 / 0.65 | 8.0 / 1.00 |
| 0.5 | 5.3 / 0.67 | 6.0 / 1.00 | 8.0 / 0.92 | 8.0 / 0.97 |
| 0.9 | 0.3 / 0.11 | 0.3 / 1.00 | 8.0 / 0.95 | 6.7 / 0.81 |

noise 0.5, n = 1000:
| c | centroid, n | centroid, effective n | shared_factor, n | min_to_members, n |
|---|---|---|---|---|
| 0 | 8.0 / 0.86 | 7.7 / 0.96 | 4.0 / 0.59 | 7.7 / 0.96 |
| 0.5 | 0.3 / 0.06 | 7.7 / 1.00 | 2.3 / 0.45 | 7.7 / 0.82 |
| 0.9 | 0.0 / 0.02 | 0.7 / 1.00 | 3.7 / 0.58 | 5.3 / 0.56 |

noise 1.0, n = 100:
| c | centroid, n | centroid, effective n | shared_factor, n | min_to_members, n |
|---|---|---|---|---|
| 0 | 8.0 / 1.00 | 8.0 / 1.00 | 2.3 / 0.85 | 7.3 / 1.00 |
| 0.5 | 5.7 / 0.69 | 0.3 / 1.00 | 8.0 / 1.00 | 5.0 / 0.99 |
| 0.9 | 0.3 / 0.25 | 0.0 / 1.00 | 7.7 / 0.96 | 1.3 / 0.74 |

noise 1.0, n = 1000:
| c | centroid, n | centroid, effective n | shared_factor, n | min_to_members, n |
|---|---|---|---|---|
| 0 | 8.0 / 0.98 | 8.0 / 1.00 | 4.0 / 0.63 | 8.0 / 1.00 |
| 0.5 | 0.0 / 0.02 | 2.3 / 1.00 | 7.3 / 0.80 | 7.0 / 0.86 |
| 0.9 | 0.0 / 0.02 | 0.0 / 0.96 | 8.0 / 0.90 | 2.7 / 0.57 |

noise 2.0, n = 300:
| c | centroid, n | centroid, effective n | shared_factor, n | min_to_members, n |
|---|---|---|---|---|
| 0 | 7.0 / 1.00 | 5.7 / 1.00 | 0.3 / 0.92 | 2.3 / 1.00 |
| 0.5 | 0.0 / 0.21 | 0.0 / 0.96 | 8.0 / 1.00 | 1.3 / 0.84 |
| 0.9 | 0.0 / 0.07 | 0.0 / 0.92 | 7.0 / 0.93 | 0.7 / 0.65 |

noise 2.0, n = 1000:
| c | centroid, n | centroid, effective n | shared_factor, n | min_to_members, n |
|---|---|---|---|---|
| 0 | 7.0 / 0.89 | 6.3 / 0.91 | 3.0 / 0.76 | 6.0 / 0.90 |
| 0.5 | 0.0 / 0.02 | 0.0 / 1.00 | 7.7 / 0.93 | 2.3 / 0.72 |
| 0.9 | 0.0 / 0.02 | 0.0 / 0.96 | 7.7 / 0.94 | 1.7 / 0.58 |

Factual summary of these numbers (not an interpretation for the decision):
- At c = 0 the shared_factor arm recovers fewer modules than centroid, n (e.g. 2.3-4.0 vs 7.0-8.0), consistent with
  its removing 5 real directions when there is nothing shared; min_to_members, n matches centroid, n at c = 0 at
  n >= 100 and noise <= 1.0 (8.0 vs 8.0) but falls at small n or noise 2.0.
- At c = 0.5 and c = 0.9, where centroid, n collapses to 0-0.3 and centroid, effective n also reaches 0 at c = 0.9 in
  every cell shown, the shared_factor, n arm recovers 7.0-8.0 of 8 at noise 1.0 and 2.0 (n >= 100) with precision
  0.90-1.00. At noise 0.5, n >= 300 it is the exception: shared_factor, n recovers 2.3-3.7 at c = 0.5/0.9 while the
  effective-n arm recovers 5.7-7.7 at c = 0.5.
- min_to_members, n recovers more than centroid, n at c > 0 in several cells but less than shared_factor at c = 0.9
  (0.7-5.3) and with lower recall (0.40-0.83 at c >= 0.5 vs shared_factor's 0.81-1.00), consistent with its being
  more restrictive.
- The effective-n variants of both new arms (shared_factor, effective n and min_to_members, effective n) are in the
  page; they recover 0 in almost every c >= 0.5 cell. The noise 2.0 n = 30/100 and noise >= 1.0 n = 30 cells, where
  no arm recovers much, are in the page too.

## Housekeeping
- Full suite run from the worktree before pushing; see the commit. Page and JSON regenerated at `f361fd5`; the record
  pages (status, file index, etc.) regenerated with the two new records registered.
