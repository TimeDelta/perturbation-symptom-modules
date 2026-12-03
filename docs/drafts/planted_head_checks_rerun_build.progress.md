# Progress log: build and run of the planted head checks rerun

Engineering pass (Opus 5.5), started 2 December 2026, in worktree `.claude/worktrees/agent-ac765bea8edf08318`, local
branch `planted-head-checks-rerun` off `e6a684e`. Not pushed; the session lands the branch. No interpretation of
results for 9.158, 9.159 or 9.160 here: that is a Fable reading's.

## Log

- Step 0 (2 Dec 2026): created this log and the branch. Next: read 9.159, 9.160, 9.158, 9.92 in full, then the two
  records and their scripts, then the two existing scripts.
- Step 1 (2 Dec 2026): `origin/main` was at `e6a684e`, but local `main` held three newer commits (b2a405b, 4404187,
  3e60865) with 9.160 (9) to (16), which the brief cites. Fast-forwarded the branch to local `main` at `3e60865`.
  Read rows 9.159 ((1) to (17), status: open which link value counts and the link form, after the rerun), 9.160
  ((1) to (16); status: open the prior on a link's strength, smoothing of R, which form of (4), the formula), 9.158
  ((1) to (19); (8) flip, (10) naming floor log2 N, (11) links count in the MDL cost, (16) hard-concrete link, (17)
  flip before pooling, (18) attention with keys |v| and learned per-type reading) and 9.92 (evidenced negatives:
  assessed-absent pairs enter as negatives where the rest of unlabelled pairs are soft/positive-unlabelled).
  Next: read the link-price and weak-links records and their scripts.
- Step 2 (2 Dec 2026): read `link_price_2026-12-02.md` sections 0 to 3, 7 and both additions (the price table of
  section 3 was measured in the misfitting fit and is not relied on); `weak_links_2026-12-02.md` sections 0, 1, 2.2,
  2.3, 3 and 4 (worlds A/B/C; B plants each placed link at 0.9 or 0.3 with probability 1/2; a well-specified fit
  takes the planted activations as known; the misfit of the price pass came from `planted_activation` multiplying by
  `module_reached` while the fitted form gives sigmoid(bias) on unreached rows). Read scripts `check_oracle.py`,
  `why_misspecified.py`, `limit_mimic.py`, `group_arm_ridge.py`, `pooling_worlds.py` (EB open rate by EM over the
  log Bayes factors = the "alike" arm, i.e. 9.160 (13)'s data-chosen open rate), `nml_link.py`. Read both existing
  scripts in full. Next: read the 1 Dec reading's check-B section (module reversal), HardConcreteNodeGate, the
  existing tests, the documentation process for a generated measurement page, then design.
- Step 3 (2 Dec 2026): read the 1 Dec reading's sections 3 and 4 (check A's collapse is the start and the cost from
  epoch 0; check B's as-ruled deficit is the planted convention; a whole module reverses under churn in ~10% of draws
  at 0.2), `HardConcreteNodeGate`, `tests/test_planted_head_checks.py`, the registry entry and topic rule of
  `docs/generated/planted_head_checks.md`. The existing topic rule `docs/planted_head_checks*.md` in
  `experiments/generate_docs_index.py` already matches `docs/generated/planted_head_checks_rerun.md` (topic_of strips
  the class directory), so no new pattern is needed for the index; noted for the report.

## Design (step 4, 2 Dec 2026), with every choice no ruling fixes marked CHOICE

Worlds (both checks): build_world's world, imported. The planted activation takes the head's form on every row,
sigmoid(4 (z - q75) / sd) with z = 0 where the module is not reached (9.160 (11)); q75 and sd still over the reaching
rows. Reach is kept only for counting P (9.160 (4)). Check A: K = 16 modules, S = 12 symptoms, links placed as
`planted_symptoms` places them, each placed link 0.9 or 0.3 with probability 1/2 (9.159 (2), as world B of the
weak-links pass). Labels yes/no, observed (9.160 (14), (15): no pooling, no grades).

Check A has two layers.
- Layer 1, the static price comparison in the fit that can represent the world (9.160 (12)): the head's form fitted
  jointly (scale, bias, links in [0, 1], leaks) by L-BFGS from the truth; representability = loss at the true
  parameters equals the planted loss, and the joint fit reaches it or below. Then, activations held at the joint fit,
  per symptom: the free fit of 16 links and the leak, each link's profile gain G, its number cost R (exact integral on
  a grid, every other link at the free fit), and every price arm's price; counts of planted links priced out and
  chance links admitted singly (the price pass's measure, now in a well-specified fit). CHOICE: single-link counts,
  as both earlier passes used, not a joint search per arm (a joint search per arm was too slow); the subset code is
  solved exactly for separable scores (sort, take while the marginal code length is paid).
- Layer 2, the trained head with hard-concrete links (9.158 (16), 9.159 (8) to (10), (16), (17)): Adam 0.02, one gate
  sample per epoch, full batch so an epoch is one step.

Price arms (all in nats internally; 1 bit = ln 2 nats):
- (a) original: (1/2) ln P per open link, P = all training perturbations.
- (b) choice cost readings (9.160 (2)), CHOICE of readings: `log_candidates` ln(K S) per open link (a link named among
  all K S candidate links, as 9.158 (10) names a member among N nodes); `log_symptoms` ln S per open link (a module
  names each link among the S symptoms); `subset_code` ln(M + 1) + ln C(M, k) for k open of M = K S (Grunwald and
  Roos 2019 Example 4, the price pass's D1).
- (b) number cost (9.160 (7)): R = -ln of the integral over l in [0, 1] of prior(l) exp(L(l) - L(l_max)), the link's
  own value integrated, every other link at its test-time value, module numbers and leak at their current values,
  recomputed once per epoch, held fixed with no gradient. CHOICE: other links at their test-time values (the stated
  model) rather than their expected values. Grid: 64-point midpoint rule on [0, 1] with the maximum refined by a
  parabola. Priors (CHOICE, open in 9.160): `uniform` Beta(1, 1); `arcsine` Beta(1/2, 1/2), the Jeffreys prior of a
  Bernoulli probability, which a link is.
- READINGS (both run, not settled): `P_cancels`: number cost = R (the exact integral already holds the (1/2) ln P term
  it replaces); `P_kept`: number cost = (1/2) ln P_ks + R. Under P_cancels the P forms of 9.160 (4) do not enter a
  link's price; under P_kept both forms are arms: `min` = min(n_yes, n_no), `harmonic` = n_yes n_no / n, counted over
  the training perturbations reaching the module as read that epoch.
- Gate arm and the number cost: READING: the gate arm also pays the number cost, its value being integrated as the
  strength (a link of 9.158 (16) is "the link probability itself"); recorded as a reading.
- Module numbers (9.160 (8)): scale and bias of check A pay the number cost only (exact integral, CHOICE prior
  normal sd 10), P_module = perturbations reaching the module (P_kept reading); held fixed per epoch with no gradient,
  so it is a constant in training and does not move the fit: computed at the end and added to the reported
  description length.
- (c) data-chosen open rate (9.160 (13)): one rate pi for all candidate links, re-estimated each epoch as the expected
  open share (static layer: EM over the Bayes factors, the weak-links pass's "alike" arm); choice cost per open link
  ln((1 - pi) / pi); number cost uniform, P_cancels (the Bayes factor of the weak-links pass).
- Smoothed R: one arm with R an exponential moving average across epochs (weight 0.9 on the earlier average), CHOICE.

Evidenced negatives (9.160 (16)), CHOICE of label model: positive-unlabelled. A pair's true outcome t ~ Bernoulli(p);
with probability eps it is assessed and observed as it is (yes: positive; no: evidenced negative); otherwise a yes is
labelled with propensity c and a no stays unlabelled. Likelihood terms: log p (positive), log(1 - p) (evidenced
negative), log(1 - c p) (unlabelled), c known. Arms: evidenced negatives used, or treated as unlabelled; c = 0.5,
eps in {0.1, 0.3}. Measured in layer 1: planted links kept at matched chance counts, by how many other planted
modules share the symptom.

Check B: build_world's world plus least_moved (as 1 Dec), plus CHOICE `spread` modules (9.159 (7), (14)) whose members
are synthetic nodes with x = d_p e_pi u_pi, e balanced +/-1 drawn per perturbation, u uniform(0.5, 1.5), d lognormal on
reaching rows; planted z = root mean square of the reached members' values (even, the same in both conventions).
Node state of C = 3 channels (9.159 (5)): channel 0 is the world's response, channels 1 and 2 truncated linear
responses at other gains and hop counts (CHOICE), state s = (x_vec @ E) * g_type, E and g fixed random. CHOICE: a
`state_weighted` kind, the mean of x weighted by exp(x on channel 1), so that a learned reading of the state has
something to find. Conventions (9.159 (4)): planted on unflipped responses, and on responses times the flip signs of
the true members. Arms: as ruled (keys |v| and a learned per-type reading of the signed state before the flip,
9.159 (15); flip; sign carried forward 9.159 (11)); unflipped (comparison); contrast, two heads with own scale
(9.159 (6), (12)); key bias per type (9.159 (13)). Sign carry-forward: CHOICE matching = for each module the previous
epoch's module with the highest Jaccard of membership (greedy, not one-to-one). Reversals reported for the carried
rule and the 1 Dec rule.
- Step 5 (2 Dec 2026): wrote the first part of `experiments/run_planted_head_checks_rerun.py` (worlds without the reach
  step, number cost, P forms, choice readings, price arms, layer 1). Smoke run of layer 1, seed 0, P = 300: the head's
  form at the true parameters gives the planted loss exactly (1788.6146 against 1788.6146 nats); the joint fit of
  every number goes 84 to 90 nats below it (236 free numbers at 300 rows). A comparison with the reach-step world needs
  the links held at the planted strengths (the weak-links pass's set-up), since a fit freeing the links absorbs the
  misfit (it went 21 nats below the reach-step world's planted loss): to add. Bugs fixed: the unlabelled term divided
  by zero at propensity 1; `subset_code` with no number cost. Layer 1 took 102 s for one world at P = 300: profiling.
- Step 6 (2 Dec 2026): the coordinator relayed decision 9.160 (17) (commit 76824c2 on local `main`); branch
  fast-forwarded to `a822b88`. New arm: each link open, closed or "not determinable from these labels", the last where
  the floor 1/2 exp(-2 B) of the weak-links record's section 2.3 (B the Bhattacharyya distance between the label
  distributions with and without the link, summed over rows) exceeds a cut-off. Build: the floor from the fitted model
  and from the planted truth, each against "oracle" (everything else fixed) and "mimic" (the symptom's other links and
  leak refitted to come closest, by fitting to the reference probabilities as `limit_mimic.py` does); three-state
  counts at cut-offs 0.05 and 0.25, both illustrative; how often the fitted-model state disagrees with the truth
  state. The bound is written as the record's derivation, unchanged. Plan: in layer 1 (static), all world-sizes if the
  time allows, else the mimic at 300 only, said on the page.
- Step 7 (2 Dec 2026): layer 2 and check B written; the runner appends every finished fit to
  `data/cache/planted_head_checks_rerun/runs.jsonl` (git ignores data/cache) so a stopped run resumes. Timings, one
  thread: scipy's L-BFGS-B ran about 7 times slower with the BLAS threads free (21.8 against 3.1 ms per symptom fit),
  so every worker limits them with threadpoolctl. Layer 1: about 45 s per world at P = 300 with the floors. Layer 2:
  about 15 s per fit at P = 300 and 42 s at P = 1200 (400 epochs of 10 steps); one smoke fit at P = 1200 under the
  reference price from half open, delay_then_ramp: 11 open, all planted, recall 0.69 of the 0.9 links and 0 of the 0.3
  links; the mostly open start at churn 0.2 was still shrinking at epoch 400 (0.44 switches per epoch). Check B: about
  90 to 150 ms per epoch at P = 1200 after writing the value and key as per-channel readings (the same numbers as
  reading the state) and gathering members node by node; first smoke (200 epochs, flipped, churn 0.2): reversals 0.003
  per epoch and module under the carried sign against 0.107 under the 1 December rule. DESIGN of the grid (cut for
  time, all stated on the page): layer 1, 10 worlds x {300, 1200}; layer 2, 3 worlds x 2 restarts x {300, 1200}: starts
  x schedules x forms x churn {0, 0.2} under the reference price, and every other trained price arm x form at the
  half-open start, delay_then_ramp, churn 0; check B, 3 seeds x {300, 1200} x 2 conventions, 600 epochs planned,
  arms with and without the flip at churn {0, 0.2, 0.4}, the contrast and key-bias arms at {0, 0.2}.
- Step 8 (2 Dec 2026): the coordinator relayed a Fable check of the two-point bound: the record's floor 1/2 exp(-2 B)
  stands; the same B gives a tighter floor 1 - sqrt(1 - exp(-2 B)) (Polyanskiy and Wu eq. 14.19; Sason and Verdu 2016
  Theorem 19), which form the readout uses being open. To do: three-state counts under both forms, both cut-offs, both
  alternatives (and both references); a note on the page that the floor bounds the error under the planted (or fitted)
  model plus the largest error over the models without the link, not either alone, and assumes labels independent
  across rows under both models.
- Step 9 (2 Dec 2026): both floor forms added (`two_point_floor(B, form)`, `half_exp` and `sqrt`); the three-state
  counts, not-determinable counts and drift are keyed by reference, alternative, form and cut-off; the page carries
  the note on what the floor bounds and its independence assumption. Tiny end-to-end smoke (1 world, P = 300, 12
  epochs, 127 fits) rendered every section. Check B set to 600 epochs to fit the time (1200 planned). Committed the
  script as 92c026c on branch `planted-head-checks-rerun`, then started the full run in the background at 19:02 UTC:
  `PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py --workers 4`, results appended to
  `data/cache/planted_head_checks_rerun/runs.jsonl` (ignored by version control), log `full_run.log` in the session's
  scratchpad. Grid: 776 fits (20 layer-1, 636 layer-2, 120 check-B); estimated 100 minutes. If stopped, rerun the
  same command: it skips finished fits. Next: tests, registry entry, the draft's registration, while it runs.
- Step 10 (2 Dec 2026, 19:08 UTC, while the run goes): wrote `tests/test_planted_head_checks_rerun.py`, 17 tests,
  15 s on one core beside the run (the longest a 6-epoch trained fit, 8 s). They check: the activation without the
  reach step is sigmoid(bias) on unreached rows and the 1 December activation on reached ones; the head's form at the
  true parameters gives the planted loss; the number cost against the closed form a ln l + b ln(1 - l) under the
  uniform (B(a + 1, b + 1)) and arcsine (B(a + 1/2, b + 1/2) / pi) priors, within 5e-3 nats; the number cost is not
  moved by the link's own value and is never negative; both P forms, and P = 1 for a module reached nowhere; the
  subset code's stopping rule; every schedule ends at the full cost; two empty open sets score 0 and are counted;
  a short trained fit in both link forms records both values of each link; the sign carried forward across a change
  of membership (where the 1 December rule reverses the module and the carried sign does not), the Jaccard matching,
  and the test-time signs against the last centroid; the per-channel readings equal reading the node state; the
  two-head contrast forms max - min = 4 on members of mean 0, which one head (a weighted mean) cannot exceed 2;
  `perturbation_sources` gives build_world's field; a short attention fit in both conventions with the spread
  modules half up and half down on every reached row; both floor forms. All 17 passed.
  Registered `docs/generated/planted_head_checks_rerun.md` (class generated, generator the script) beside
  `docs/generated/planted_head_checks.md`, and this log as a draft beside the last draft entry, in
  `configs/documentation_registry.json`. This log was committed in 92c026c before it was registered: a gap of one
  commit, reported. No new topic rule in `experiments/generate_docs_index.py`: its pattern `docs/planted_head_checks*.md`
  under "Models, pilots and results" already matches the new page once the class folder is stripped (`topic_of`).
  Next: wait for the run; then render on a clean tree, the generators, the full suite, commit.
- Step 11 (2 Dec 2026, 19:13 UTC): the coordinator reported that the suite hook, run when this pass's last turn ended,
  failed three tests of `tests/test_documentation_process.py`: the registry test, the status page and the file
  index. Rerun here: the registry test fails only because `docs/generated/planted_head_checks_rerun.md` is
  registered (d617240) but not yet tracked, the run not having written it; the other two because `docs/status.md`
  and `docs/file_index.md` were not regenerated. The fix is planned for after the run: commit the page, run
  `generate_status.py` and `generate_file_index.py` with `PYTHONPATH=.`, commit them, run the full suite again.
  `docs/open_decisions.md` is not edited; the coordinator regenerates the decision history when landing.
- Step 12 (2 Dec 2026, 20:05 UTC): 189 of 776 fits done after 62 minutes, with no error in the log. The 20 layer-1
  fits took 34 to 135 s each and the 120 check-B fits 21 to 191 s (P = 1200 about 120 s). The 49 layer-2 fits so far
  (P = 1200) took 24 to 160 s, median 65 s, about twice the 42 s timed alone in step 7. The cause is the shared
  machine: 4 cores, load average 6.6, with another session's `experiments/measure_root_finder.py` and a pytest run in
  the same container, so each of this run's four workers gets about half a core (`ps`, 20:04 UTC). At this rate the
  remaining 587 layer-2 fits take about 2.5 hours, ending near 22:30 UTC, about 3.5 hours in all against the 100 minutes
  planned. Nothing is cut: the grid stays as planned and the page will state the duration. Next: wait.
- Step 13 (2 Dec 2026, 21:02 UTC): the run was stopped by the session's limit on a background job, 7200 s, after 347
  of the 776 fits (log: last fit at 7191 s; the pool's semaphores left behind, no traceback). Finished: all 20 layer-1
  fits, all 120 check-B fits, and 207 of the 318 layer-2 fits at P = 1200 (worlds 0 and 1, both restarts; world 1
  restart 1 lacks 5 gate-times-strength fits; world 2 none). Not finished: 111 layer-2 fits at P = 1200 and all 318 at
  P = 300. The harness's instruction for a job stopped at the longest timeout allowed is not to restart it, so it was
  not restarted; the page is written from the saved fits and says what is missing. Rerunning the same command
  resumes from `data/cache/planted_head_checks_rerun/runs.jsonl`, which holds the 347 fits (git ignores it); this is
  left to the coordinator.
  Rendering changed for a page written from saved fits (no fitting code changed): `--render-only` had printed the
  summed fitting time divided by the workers as "wall time"; it now gives the run's wall time only when
  `--wall-seconds` states it, names the run that made the fits by `--fit-command`, adds a `--stop-note` to the cuts,
  counts the unfinished fits by layer and training size (`unfinished_text`, one new test), quotes the command line
  with `shlex.join`, and leaves out a layer-2 size with no finished fit instead of printing empty tables. 18 tests
  pass. Next: commit, render the page from the saved fits on a clean tree, regenerate the status page and the file
  index, the full suite, commit.
- Step 14 (2 Dec 2026, 21:16 UTC): the page's command line now names the stop note instead of repeating it
  (0124cd8). Rendered on a clean tree from the 347 saved fits: `PYTHONPATH=. python
  experiments/run_planted_head_checks_rerun.py --render-only --fit-command '--workers 4' --wall-seconds 7200
  --stop-note <the sentence on the stop>`, stamp at commit 0124cd8, which has the fitting code of 92c026c (only
  rendering changed since: `git diff 92c026c 0124cd8` touches `render_trained`, `render`, the two new helpers and
  `main`). Page 100 kB, JSON 6.1 MB (the predecessor's JSON is 2.6 MB; most of this one is check B's per-module records
  and layer 1's per-arm counts), committed as 190843e. Regenerated `docs/status.md`, `docs/README.md` (by
  `generate_status.py`) and `docs/file_index.md` (by `generate_file_index.py`) with `PYTHONPATH=.`, the clone not
  shallow; `tests/test_documentation_process.py` 65 passed; committed as 2660b56. `docs/open_decisions.md` not edited.
  Full suite at 2660b56, `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`: 2595 passed,
  51 skipped, 4 warnings in 396.12 s, exit 0. Next: commit this log, hand back.

- 3 December 2026, the full grid. The first full run was stopped before it finished; the owner asked that it be
  resumed and not rerun, its cache kept ("I wanted to cancel only the clearing of that cache. If it can be resumed
  within risking the experiment, then do so"). The fitting code is unchanged since the cached fits (only the page's
  rendering changed after them), so the run was resumed from the cache's 347 fits,
  `PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py --workers 4`, and fitted the other 429; the cache
  `data/cache/planted_head_checks_rerun/runs.jsonl` holds 776 fits, the whole grid. The page's "2806 s of wall time"
  is the resumed run's alone; its "39859 s of fitting in all" sums the fit times recorded for all 776. Page re-rendered
  at 05:28 UTC. Full suite on the re-rendered page: 2595 passed, 51 skipped, 4 warnings in 358.34 s, exit 0. Not
  read: interpreting the numbers is a research step for a Fable pass.

- 3 December 2026, the faults of the Fable reading fixed and layer 1 rerun (engineering, Opus 5.5). The owner: "fix
  them all, then rerun layer 1". The faults are section 8 of
  `docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md`; each was checked against the script first.
  Fixed (commit d35a3f4): 8.1, the page now says under "Every trained price arm" that the subset-code and data-chosen
  arms are one arm in training (psi(M - k + 1) - psi(k + 1) against ln((1 - pi) / pi), within 0.1 nat while 5 or more
  links are expected open), both kept; 8.2, the "as unlabelled" arm of the evidenced negatives is fitted with
  eps + (1 - eps) c (0.55, 0.65), the propensity its labels were made with, and the "used" arm keeps c, which is right
  for it (`evidenced_negatives_propensity`); 8.3, trained fits now save `expected_gate_values`,
  `test_time_gate_values` and `strength_values`, and the page says "expected value above 0.5" is not compared across
  link forms and that the 312 cached gate-times-strength fits lack the separate values; 8.5, check B's "test" reversal
  column is removed from the page with the reason (0 by construction, 0 of 5280 module records; a meaningful reading
  needs a reference the fits do not save), check B not refitted; 8.7, layer 1's joint fit runs until its loss falls
  by less than 0.001 nats over 1000 iterations, or L-BFGS-B's own convergence (ftol 0, gtol 1e-6), cap 100000
  iterations, each of its five joint fits recording iterations, convergence and why it stopped, with a table and the
  count at the cap on the page and the criterion under "Choices the session made" (a probe on four fits: 10871 to
  23445 iterations); 8.9, the run block says how many fits were fitted in the run and how many came from the results
  file, and what the wall time and the summed time each cover; 8.10, the low-gain planted counts are given by planted
  strength beside the total. Not changed: 8.8 (a finding) and 8.11 (by design), as the brief says; 8.4 and 8.6 were not
  in the brief. Tests added.
  The first rerun stopped at its first fit: `module_number_costs` took the logarithm of 0. Run to convergence, some
  modules' scales reach about 270 to 900 and biases -565 to -700, 30 to 90 prior standard deviations from 0, where the
  old grid's sum underflowed and missed the integrand's mass. Fixed (commit 384dbcf): `one_number_cost` integrates in
  log space over a union of grids about the fit, the Gaussian approximation's mode, 0 and the integrand's refined
  peak, plus even points over the stretch within 30 nats of the peak, with the log of the integrand linear between
  points; checked against Gaussian closed forms (within 1e-4 nats) and against a dense grid on 16 numbers of four
  converged fits (within 0.01 nats); the page's module-numbers table adds the median and greatest per module.
  The rerun: the cache was copied to `data/cache/planted_head_checks_rerun/runs.before_layer1_rerun_2026-12-03.jsonl`
  (776 fits, SHA-256 e6020b40...7dfe), the 20 layer-1 entries removed from `runs.jsonl` and nothing else; job keys are
  the job tuples alone, and a dry count gave 20 jobs to run, all layer 1, with the 636 layer-2 and 120 check-B fits
  reused. `PYTHONPATH=. python experiments/run_planted_head_checks_rerun.py --workers 4`, 14:03 to 15:08 UTC, 3909 s
  wall with 4 workers on a machine shared with another session's jobs (load about 8), 15457 s of fitting for the 20.
  The cache holds 776 fits again; its 756 layer-2 and check-B lines are identical to the backup's. Joint fits: 99 of
  100 converged (82 by the change in loss, 17 by L-BFGS-B's own rule); the one at the cap is the 1 December world's
  everything-fitted fit of world 9 at 1200; the two starts the layer is read at converged in all 40, in 5281 to 66064
  iterations. The page and its JSON were re-rendered by the run, stamp at 384dbcf. `generate_status.py` and
  `generate_file_index.py` changed only their stamp lines, which were discarded. Full suite on the re-rendered page,
  `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`: 2605 passed, 51 skipped, 4 warnings in
  282.46 s, exit 0. Not read: interpreting the numbers is a research step for a Fable pass.
