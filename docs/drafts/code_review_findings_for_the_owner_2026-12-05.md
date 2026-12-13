# Code review findings left for the owner (draft, 5 December 2026)

A draft for the owner: the correctness bugs that the code review of 5 December 2026 (wave 7) found in the code landed
on `main` since `9a16108` (wave 6, 28 November 2026), read at `f7daf230`, and did not fix, because each fix would
change a registered value in `configs/registered_rules.json`, a number or a sentence on a committed page under
`docs/generated/`, a count a build writes, or a ruled behaviour. The bugs whose fix changes none of these (stale comments and docstrings among them) were fixed with
tests in the commit that adds this draft; its message lists them. The 27 findings of
`docs/drafts/code_review_findings_for_the_owner_2026-11-28.md` are not repeated. Each entry gives the file and line,
what is wrong, the failure case, how it was checked and what a fix would change; the reproductions are in the
session's scratchpad, outside the repository. This is engineering work on Opus: no outside source was read, and nothing
here has been ruled. The working log is `docs/drafts/code_review_wave7_2026-12-05.progress.md`.

## Findings

There are 4 findings: 1 medium, 3 low. None changes a registered value; each fix would change a number or the text
of a committed page, or a count a build writes.

### 1. Medium: `experiments/run_planted_head_checks_rerun.py`, `kept_by_price`, the `subset_code` branch (about line 720)

**What is wrong.** The subset code prices a kept set of k links out of M by ln(M + 1) + ln C(M, k). For a fixed k the
best set is the k links of highest score (gain less number cost), so the exact minimum is the k that maximises the
running sum of score_(k) - ln((M - k + 1) / k). The code instead keeps links in order of score while each exceeds
ln((M - k + 1) / k) and stops at the first that does not. Both the scores and that increment fall with k (the
increment is 0 at k = (M + 1) / 2 and negative beyond), so the running sum can rise again after a step that does not
pay, and the greedy pass returns the first local optimum. Until this review the module docstring, `kept_by_price` and
two sentences the page prints said the code was "solved exactly"; that wording is corrected (the code is not), and the
committed page keeps it until it is written again.

**When it fails.** (i) The arm `b: subset_code, no number cost`: every gain is at least 0 and ln C(M, M) = 0, so for any
kept set S of k links, the sum of gains over S minus ln C(M, k) is at most the sum over all M links; the exact minimum
opens all 192 links in every static fit, where the greedy pass keeps 21 to 50 per world. The page's row (300: 19 of 178
strong out, 107 of 155 weak out, 140 of 1587 chance in) is the greedy answer; the code's minimum would be 0 and 0 out
and 1587 of 1587 in. (ii) `b: subset_code, uniform, P_kept (min)`, world seed 0 at 300 training perturbations: the
marginals run ... +0.376, -0.030, +0.038 ...; the greedy pass keeps 9 links (8 strong out), the exact minimum 11 (6
strong out), so the page's cell "90 of 178" would read 88 of 178. `P_cancels` and `P_kept (harmonic)` under the uniform
prior give the same keeps either way on the saved data; the arcsine rows were not checked, since their per-link code is
not saved in `docs/generated/planted_head_checks_rerun.json`.

**How it was checked.** Reviewer A reproduced both cases on the gains saved in the committed JSON, and the greedy counts
match the saved counts. The session recomputed case (ii) on the same JSON (8 strong out greedy, 6 exact) and checked the
bound in (i) by the argument above.

**What a fix would change.** An exact solution (k = argmax over k of the running sum, keep the top k) changes the
layer-1 price table of `docs/generated/planted_head_checks_rerun.md` (at least the two rows above and their three-state
rows) and the test `tests/test_planted_head_checks_rerun.py::test_the_subset_code_keeps_links_while_the_next_ones_code_length_is_paid`,
which pins the greedy answer on a case where it is not the minimum (gains 50 and 0.5 and ten 0s, M = 12: keeping one
link scores 47.5, keeping all twelve 50.5). How the code is minimised is not ruled: the decision log does not describe
the subset code's minimisation. A reading for the owner, not settled here: ln C(M, k) is symmetric in k and M - k, so
without a number cost the code's minimum opens every link.

### 2. Low: `docs/generated/planted_head_checks_rerun.md`, layer 1 and the reversal table (written by `experiments/run_planted_head_checks_rerun.py`)

**What is wrong.** (a) The committed page (stamp `384dbcf`, 3 December 2026) was written before `de9b9da9` added 9.160's
activation price to the layer-1 joint fit. The page sends the reader to the runner's docstring for what each arm is,
and that docstring now describes the fit with the price, which the page's layer-1 numbers (representability, the price
arms, the three states, the evidenced negatives, the module number costs) were not made with. Keeping the page as the
record of the earlier run is deliberate (`docs/records/2026-12/layer1_refit_2026-12-03.md`, lines 17 and 18: the
refitted records are in `layer1_refit_2026-12-03.json`), but the page says nothing of it. (b) In "Whole-module
reversals", the unflipped and flipped rows are the same by construction (the flipped signs are formed from the
unflipped responses and the same churn draws), which the page does not say. (c) Until it is written again, the page
also keeps the four sentences this review corrected in the generator: "solved exactly" (finding 1), the data-chosen
rate "under the uniform prior" (one arm per prior in layer 1; only layer 2's is uniform), the joint fits stopping on
"the loss" (on the objective, the loss plus the activation price, since `de9b9da9`), and the 0.1-nat bound "while 5 or
more links are expected open" (5 or more closed too: 0.117 nat apart at k = 4 and at k = 188 of 192).

**How it was checked.** Reviewer A read the git history of the page and the runner; the session checked the four
sentences against `static_price_arms`, `joint_fit` and the digamma difference, computed.

**What a fix would change.** A dated note on the page, or layer 1 written again from the refit, means writing a
committed generated page; a full rerun also changes its numbers. Which one the page should carry is the owner's.

### 3. Low: `experiments/run_planted_treatment_differentiation.py`, `every_module_relievers` (about line 277), and `docs/generated/planted_treatment_differentiation.md`

**What is wrong.** The negative control was described as relievers that each "oppose every module equally", and the
page says it is the control "in which no differentiation exists". Each control reliever doses one set of sources per
module, each calibrated alone to give its module minus the half-way value; summed, each module's sources spill onto the
others (most between the modules that share a node), so a reliever's drive on a module is far from equal across
modules, and within a world the control relievers do differ in what they relieve.

**When it fails.** World seed 0 at kappa 1, 600 nodes and 1000 training perturbations: the planted drive per module runs
from 0.44 to 3.09 times beta across relievers and modules (module 2: 1.26 to 3.09; module 4: 0.44 to 1.08); at 120
nodes and 80 training perturbations, 0.56 to 1.28. The control's null stays valid, since the relievers are drawn alike
and so are exchangeable across classes; what was wrong is the stated reason, and "no differentiation" overstates it.

**How it was checked.** Reviewer B measured it at full size; the session measured the small world.

**What a fix would change.** The docstrings and the sentence the generator prints are corrected (output-neutral); the
committed page keeps "in which no differentiation exists" until it is written again. Calibrating the eight doses
jointly, so that each module's summed drive is exactly minus the half-way value, would make the description true and
change every negative-control number on the page; whether the control should be built that way is the owner's.

### 4. Low: `mechanistic_pathway_learning/evidence/sfari_mouse_models.py`, about line 234

**What is wrong.** Every branch that leaves a SFARI model unread adds its rows to `rows_in_models_not_read`, except the
one for "model type and allele type disagree", which counts the model under `model_not_read:` but not its rows.

**When it fails.** A SFARI build with such models writes a `rows_in_models_not_read` short by their rows, in
`sfari_summary.json`.

**How it was checked.** Read in the code (lines 214 to 239), found while checking reviewer C's F4; no SFARI data is on
this disk, so the size is not measured.

**What a fix would change.** One line; it changes a count the build writes into `sfari_summary.json` (no report row, no
registered value, no rule). The exclusion report does not read `rows_in_models_not_read`; it shows the models by reason.

## Other items left for the owner

- `.claude/hooks/study_sheet_edit_guard.py`, `events_of_call` (the batch branch): a batch operation on a registered
  widget, other than a create, is logged as an edit whatever the docs connector answered, while an update counts only
  when the answer's outcome is "published". So a refused batch, or one that only stages a draft, holds the session's
  stop once with "not read since the edit" and nothing to settle. Reproduced with a synthetic call (a batch answered
  `{"verdict": "deny"}`, and one whose ack's outcome is "staged": both log an edit). The module docstring, which did
  not mention batch operations on existing widgets, now states the behaviour as it is. The code is not changed: the
  connector's per-operation acknowledgement for a batch update is not documented in the repository or in the
  connector's editing guide, and a narrower test that missed a real edit would be worse for the guard than a needless
  hold. A fix would count the operation only when an allowed ack reports it published, once that format is known.
- `docs/generated/planted_head_checks.md`, check A, the row `sigmoid_links | 0`: its restart Jaccard, 1.00 (0.00), is
  1 by construction and not a measured stability. The sigmoid arm starts every parameter at a fixed value and, at churn
  0, draws no churn, so its three restarts are the same fit (the JSON beside the page holds identical final objectives
  for the three). The runner's docstring, which said the restarts vary "the parameters' start", is corrected; the page
  is not regenerated, and whether its note should say so, or the arm be given a random start (which would change its
  numbers), is the owner's.
- `docs/generated/build_exclusions.md`: the generator was corrected (relabelled rows, the FAERS difference of two
  counts over different sets dropped, absent defaultdict keys read as 0, per-reason skips shown, the v5 step names,
  "None found." now "None listed."), and none of the sections it changes is built on the committed page, which was
  written from no processed data (3 of 49 sections). Written again the same way, the page differs only in text: the two
  v5 step names, three notes with their pointers, and the closing gaps lines; no number. The committed page is left to
  the next rebuild, which writes it.
- `tests/test_report_build_exclusions.py::test_every_summary_key_the_report_reads_is_written_somewhere_in_the_code`
  checks only that each key the report reads occurs somewhere in the code, so a generic key (`rows`, `counts`,
  `totals`, `edges`, `skipped`, `neither`) passes on any file, and two keys that exist but count different sets (the
  FAERS pair whose difference the report printed until this review) pass too. It now also checks the per-reason prefixes; a check per stage would
  need each key tied to its writer, as `test_each_cross_species_source_reads_only_the_keys_its_builder_writes` now does
  for the cross-species builders.
- Scripts kept with dated records (reviewer C, read and in part rerun; the records are not rewritten, and no record's
  number is affected):
  - `docs/records/2026-12/hpa_siletti_monotone_2026-12-04/05_purkinje_options.py`, lines 6 and 7: the docstring says
    route C divides by the mean over the 18 class columns; the code uses the 17 other than `purkinje_neuron`. The
    record's figures come from `06_other_classes.py`, which uses all 18. `04_pairs.py`, line 73: "decile" over
    `pd.qcut(..., 5)`, which is quintiles.
  - `docs/records/2026-12/weak_links_2026-12-02/scripts/pooling_worlds.py`, the `GRID` line: the comment says the batch
    used 6 points and the default is 6; `run_batch.sh` passes 11, as the module docstring and the record say.
  - `docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03/`: `relayer1_truth_gains.py` says its JSON is
    for `relayer1_activations.py`, which does not read it (`relayer1_truth_gains_compare.py` and
    `relayer1_weak_only_modules.py` do); `relayer1_scales.py`'s usage line leaves out the optional third argument, the
    saved fits that `relayer1_activations.py` needs; and the "Run from the repository root" commands no longer repeat
    the record on the current code, since `de9b9da9` changed `joint_fit` (reviewer C: on the current code
    `relayer1_scales.py 0 300` prints loss 1706.54 against the record's 1700.34, and on `076cf76` it is byte-identical
    to `relayer1_out_scales_0_300.txt`). The usage lines would need to name the commit.
  - `docs/records/2026-12/planted_head_checks_reading_2026-12-01/diag_a2.py`: the comment above the refit loop says it
    refits this module's scale and bias and the leak for 60 steps as a lower bound; the code refits every module's
    scale, bias and leak for 150 steps, and a partial refit bounds the loss from above. The record's wording ("the rest
    refitted") fits the code. Whether a full refit would move the record's counts of links worth less than the price
    is not checked. A comment names a "spurious link worth" computation that is not in the script.
  - `docs/records/2026-12/growth_reading_2026-12-04_median_rule_probe.py`, line 25: "1.15 runs past 5 in one world";
    its JSON shows two (to 10 and to 6). The record does not repeat it. `growth_reading_world1_probe.py` says the copy
    of `grow_module` is asserted equal to the original, which is skipped on 36 of the 108 worlds; and
    `growth_reading_world2_probe.py`'s key `old_form_share_activation_above_half_at_small_value` holds the share above
    0.25, which its readers print correctly.
  - Reproducibility: several of these scripts read the main checkout or another worktree by a hard-coded path, and
    `planted_module_readouts_reading_2026-11-30/world_diag.py` writes its JSON beside itself, so a run in the checkout
    overwrites the committed record.
- `mechanistic_pathway_learning/evidence/cross_species_reports.py` and `experiments/build_cross_species_reports.py`:
  FlyBase classical and RNAi, ZFIN mutant and morpholino, and WormBase variation and RNAi each get one builder's counts
  in both summaries, so the counts in each summary cover the pair. The exclusion report now says so beside each; the
  summaries themselves do not.
