# Progress log: growth-check fixes (engineering, decision 9.161)

Engineering pass (Opus 4.8). Worktree `.claude/worktrees/growth-fixes`, branch `growth-fixes`, from
`origin/growth-check-9161-wip` (`9b44acb`). Pushes go to `growth-fixes-wip` only. Not research; no interpretation for
the decision. Follows the five changes in the caller's brief, based on sections 5-7 of
`docs/records/2026-12/planted_growth_check_reading_2026-12-03.md`.

## Step 0 (read)
- Read the reading (sections 5, 6, 7) and `experiments/run_planted_growth_check.py` (full), its test file and the
  generated JSON. Current full-run time: 2866 s with 4 workers, 108 World 1 worlds (0.4-0.8 s each) + 18 World 2
  worlds (28-32 s at P 300, 110-121 s at P 1000). World 2 dominated by head fits.
- Plan fixed:
  1. `second_world`: planted signs/labels computed on the full `largest_training` columns (fixed per world), not the
     first `num_training`; growth still reads the first `num_training` columns (that is the training set, correct).
  2. Pruned-arm control: a pool of random connected groups with the sizes of ALL grown modules, same head, pruned by
     the same `prune_by_description_length`, refit; unpruned comparison kept.
  3. `matched` -> `grown_modules_matched` (can exceed planted count) + add `planted_recovered` (<= num_modules).
  4. New admission arm `shared_factor`: grow on residual profiles after projecting out the top-L (L=5) principal
     components of the candidate profiles (the rule's estimate of the shared latent factors; true factors not given).
     World 1 only.
  5. New admission arm `min_to_members`: admit the frontier node whose minimum |cosine| to current members is largest,
     while that squared minimum >= floor; signs from the flip on the final members. World 1 only.
  World 2 keeps admission = centroid only (the new arms address World 1's correlated-column failure; the report asks
  for them at c = 0, 0.5, 0.9).

## Step 1 (Change 1: World 2 signs/labels)
- Edited `second_world`: planted signs now the flip of (8) on `field[:largest_training].T` (full training set), labels
  computed from those. Growth still reads `field[:num_training].T`. Updated inline comment, the module docstring and
  the `session_choices` text.
- VERIFIED: across seeds 0-2 and kappa 1,2,4, planted signs, test labels and test planted probability are now
  identical between P 300 and P 1000 (signs_equal/test_labels_equal/test_prob_equal all True). Fault 3 fixed.

## Step 2 (Changes 2,3,4,5 code)
- Change 3: `growth_measures` now returns `planted_recovered` (<= 8) and `grown_modules_matched` (can exceed 8), the
  old `matched` key removed. Header/cells/prose updated. Test updated + a test that the two differ when two grown
  modules match one planted.
- Change 4/5: added `ADMISSION_ARMS = (centroid, shared_factor, min_to_members)`, `admission_profiles` (projects out
  top-L=5 PCs of candidate profiles for shared_factor), `grow_module_min_to_members`, `grow_modules(... admission=)`
  dispatch. `grow_every_arm` now crosses seed x floor x admission; World 1 uses all three admission arms, World 2
  centroid only. CLI `--admission-arms`. Render loops + docstrings + session_choices updated. New tests added.
- Change 2: World 2 random control pool now drawn once per (seed,floor) arm with the sizes of ALL grown modules; for a
  pruned arm it is pruned by the same rule and refit. AUROC table gains a `random groups grown / kept` column.
- Full growth-check test file passes: 39 passed in ~51 s (smoke run exercises all new paths).

## Step 3 (optimize + guard + commit code)
- min_to_members made incremental (running min |cosine| per node, O(N m) not O(N m^2)); full-size n=1000 c=0.9 was
  otherwise >120 s. On 4 CPUs the every_node seed arm at correlated large n already dominates World 1, so the two new
  admission arms are grown for the local_peaks seed arm only (the comparison they serve); centroid keeps both seeds.
  Render skips the empty every_node x new-arm sections; docstrings/choices note this.
- Committed code as f361fd5 (clean tree, so the page stamps that commit; crash-safe before the long run).
- Launched full default run: `PYTHONPATH=. python experiments/run_planted_growth_check.py --workers 4`
  (log scratchpad/fullrun.log, task bybpuo22j). Writes docs/generated/planted_growth_check.{md,json}.
- Validated the number extractor (scratchpad/extract.py) on a tiny run: new JSON format OK, stamp = f361fd5.

## Step 4 (full run + numbers)
- Full default run regenerated docs/generated/planted_growth_check.{md,json} at commit f361fd5 in 1488 s (126 worlds).
- World 2 signs/labels: identical P300 vs P1000 across seeds 0-2, kappa 1/2/4 (verified). Before: 135/720 signs,
  mean 7.4% test labels differed.
- Pruned control (local_peaks, n floor): grown - random now -0.010 to +0.033 (P300 -0.010..+0.012; P1000 +0.029..
  +0.033), vs the before page's +0.075 (P300) / +0.117 (P1000). Random pool pruned to a count close to grown.
- matched: new max grown_modules_matched 38 (labelled as grown modules); planted_recovered max 8 (never above 8).
- New arms (local_peaks, recovered of 8 / precision): at c>=0.5 where centroid+n ~0 and centroid+effective_n = 0 at
  c=0.9, shared_factor+n recovers 7-8 of 8 at noise 1.0/2.0 (n>=100, precision 0.90-1.00); exception noise 0.5 n>=300
  (shared_factor+n low, effective_n higher at c=0.5). min_to_members+n recovers more than centroid+n at c>0 but less
  than shared_factor at c=0.9 (lower recall), i.e. more restrictive. At c=0 shared_factor+n recovers fewer (removes 5
  real dirs); min_to_members+n matches centroid+n at n>=100, noise<=1.0.
- Note written. Sequencing: commit content (registry+records+check page), regenerate doc pages at the clean HEAD,
  discard stamp-only changes, commit doc pages, run full suite, push to growth-fixes-wip.
