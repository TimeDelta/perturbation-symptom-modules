# Progress log: layer-1 refit with the activation price (decision 9.160)

Engineering task, worktree `.claude/worktrees/layer1-refit` (branch `layer1-refit`, from `origin/planted-head-checks-rerun-wip`),
pushed only to `layer1-refit-wip`. No research, no interpretation for the decision. Appended after every step.

## Step 0 (2026-12-03, start)
- Read `experiments/run_planted_head_checks.py` and `experiments/run_planted_head_checks_rerun.py`, and the Fable reading
  `docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md` (sections 4, B.1-B.2, the dated addition).
- Found: the "layer 1" the task names lives in `run_planted_head_checks_rerun.py` (`static_layer`, `joint_fit`), not in
  `run_planted_head_checks.py`. Layer 1 = 20 fits (10 worlds x sizes 300, 1200). `--checks static` runs only those.
- The runaway: `joint_fit` minimises `head_form_loss` (summed Bernoulli loss) over scale, bias, links, leak with no
  penalty on scale, so sigmoid(scale z + bias) sharpens into a step (scales to ~370) and inflates unplanted links' gains.
- Price constant already present: `MODULE_NUMBER_PRIOR_SD = 10.0` (9.160 (8)); `module_number_costs` reports the exact
  integral R post-hoc but it does not enter the fit. Plan: add the MAP form of that same normal prior to the joint-fit
  objective so it regularises the fit; the flat per-open-link price stays in the scoring (`per_link_price`), unchanged.
- Comparison targets (record, converged joint fit): original (1/2)ln P price admits 37 chance at 300, 15 at 1200;
  with planted activations, 3 and 0. B.2 flat thresholds (ln 192, (1/2)ln n), zero-chance / 13-chance frontiers.
## Next: implement the activation price in `joint_fit`; store fitted scales/steps in the static record.

## Step 1 (2026-12-03): code change
- Added `activation_description_length(scale, bias, prior_sd=MODULE_NUMBER_PRIOR_SD)` in run_planted_head_checks_rerun.py:
  per number 0.5 (v/sd)^2 + ln(sd sqrt(2pi)) = -log_prior of `one_number_cost`, summed over all modules' scale and bias.
  This is the activation half of 9.160's open-link price; sd 10 is the 9.160 (8) prior.
- `joint_fit` now minimises `head_form_loss + activation_description_length`; returns `loss` (Bernoulli alone), `objective`
  (minimised), `activation_price`. `head_form_loss` kept pure. Start chosen by lower `objective`. Stored fit_start,
  fit_scale, fit_bias, max_abs_fit_scale, activation_fractional_share, step_modules in the static record.
- Updated docstrings/comments (module docstring layer-1 + module-numbers paragraphs, joint_fit docstring, render
  representability + convergence prose) and the test (objective monotone; new price-form test). 29 unit tests pass.
- Smoke run world 0 size 300: max|scale| 13.64 (was up to 113/370 runaway), step_modules 3/16 (was 9), original-price
  chance_in 4. Fit converged in 2147 iters (was 5281-66064 for the runaway).

## Step 2 (2026-12-03): full refit launched
- Running `--checks static --static-seeds 0..9 --training-sizes 300 1200 --workers 4` to a scratch results/json; the main
  generated page is left untouched (layer 2 and check B unchanged). One static fit ~29 s at 300.
## Next: compute comparison tables (original price, flat ln 192 / (1/2)ln n, frontiers) and write note + JSON.

## Step 3 (2026-12-03): refit done, note written
- 20 static fits done (644 s, 4 workers). Pipeline validated: the committed-page "converged" and the regenerated
  "planted" B.2 rows reproduce the reading's dated-addition B.2 exactly (every cell).
- Result: runaway gone. max|scale| 28.4 (300) / 38.5 (1200) vs B.1's 113 / 370; step modules 29/160 (18%) and 9/160
  (6%); world 0 steps 9->4 (300) and 6->4 (1200). Joint fits converge in ~1000-5245 iters (was 5281-66064). Module
  number cost tail gone (greatest 11.9/15.2 vs page 186.7/1211.1).
- Original price chance-in: 37 -> 27 (300), 15 -> 11 (1200). ln 192 chance 8 -> 3 (300), 2 -> 2 (1200). Toward but
  not to the planted baseline (3/0), since the sd-10 prior bounds but does not pin the scales.
- Wrote docs/records/2026-12/layer1_refit_2026-12-03.{md,json}; registered the .md and .progress.md.
## Next: generators, docs tests, commit, full suite, push to layer1-refit-wip.
