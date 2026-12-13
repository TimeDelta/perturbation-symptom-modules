# Progress log: root-finder build of decision 9.157 (amendment item 40 (4))

Engineering pass, started 2 December 2026, not on Fable, in the worktree
`.claude/worktrees/agent-a49c9376b576bfed0`, branch `worktree-agent-a49c9376b576bfed0`.
Appended after every step, per CLAUDE.md "Research passes keep their work on disk".

## Step 0 (2 December 2026): orientation

- Branch head `8f820fb` (WIP of the earlier build, no progress log), base `5ed39d1`; local `main` is `e8bccb2`.
- Merge base of the branch and `main` is `5ed39d1`.
- Next: read row 9.157, items 7, 37f and 40 of `docs/preregistration.md`, the registered encoder entries and
  `tests/test_registration_matches_the_code.py`; then review the WIP diff.

## Step 0b (2 December 2026): the rulings read

- Row 9.157 of `docs/open_decisions.md` (main `e8bccb2`), split on unescaped pipes; status "decided 30 November 2026 by
  the session ...; not built; owed with the build: the amendment of item 7 and the settle tolerance, proposed to the
  owner". Points that bind this build: root-finder on the linear-response encoder as it stands; (a) per-node test
  |change| <= rtol*|value| + atol, proposed; (b) `normalisation` rule and the 0.9 gain clamp stay (their removal moves
  to the saturation commit); (c) no exposure ramp; (d) start from `models/exposure_ramp.py` (Anderson mixing, the
  fallback to the plain relaxation, the adjoint solve); (e) no warm start from an earlier epoch.
- Item 7 (prereg line 1335): "Both encoders iterate until the relative change falls below **1e-3**"; contraction
  bound; 23 steps at the bound. Item 24 notes item 7 is met by the linear-response encoder only (MP does not hold the
  input on). Item 37f (7): "the damped iteration replaced by a root-finder with implicit differentiation, started
  from rest". Item 40 (4): "accelerated by Anderson mixing. The backward pass differentiates implicitly, with a
  matrix-free iterative solve". Item 40 (6) still says the `forward_cone` rule leaves "in the commit that builds the
  solver, as 37f says", while 37f's text was moved by 9.157 to the saturation commit: a living-document
  inconsistency to list, not to edit here.
- `configs/registered_rules.json` (main): **no entry exists for the encoder's damping, tolerance or maximum rounds.**
  The rules are floor_rule, alpha_one_sided, tested_models, robustness_models, held_out_fraction, bootstrap_unit,
  num_bootstrap, minimum_positives_to_score, normalisation, validation_fold_rule, label_likelihood,
  membrane_potential_build, module_support_minimum_reach. `tests/test_registration_matches_the_code.py` has no test of
  item 7. The test that asserts item 7 is `tests/test_linear_response_encoder.py` (line ~646, "Amendment item 7 of 12
  October 2026 ...", reading `DEFAULT_FIXED_POINT_TOLERANCE`). So the brief's expectation that
  `test_registration_matches_the_code.py` fails on item 7 does not hold on main; to be checked after the build.
- No code files changed on main since the WIP base `5ed39d1` in the encoder or trainer (diff 5ed39d1..main touches
  other scripts and tests only), so the rebase should be clean.
- Next: review the WIP diff (root_finder.py, encoder, trainer, test file) and the prototype exposure_ramp.py.

## Step 1 (2 December 2026): review of the WIP `8f820fb` against the rulings

Read in full: `mechanistic_pathway_learning/models/root_finder.py` (223 lines), the encoder diff, the trainer diff,
`tests/test_linear_response_root_finder.py` (416 lines), and the prototype `models/exposure_ramp.py`
(`anderson_fixed_point`, `plain_relaxation`, `_settle`, `relaxation_growth_rate`, `_implicitly_differentiated_state`).

**Right.**
- `root_finder.py`: Anderson mixing type II per column (each perturbation, or each cone column, its own
  coefficients and its own settle test), so a column's result does not depend on its batch-mates; the per-node mixed
  test |F(h) - h| <= rtol |h| + atol of 9.157 (a), F being the damped round, so F(h) - h is the owner's "change in node
  activation between rounds"; forward under `torch.no_grad`; implicit gradient by a hook on one re-attached
  application of the map, J^T applied matrix-free by reverse-mode products, adjoint solved by the same Anderson mixing,
  and it raises when the adjoint does not settle (as the prototype). Mixing parameter 1 on the damped round is the
  prototype's step 0.5 on the undamped map: same fixed point. Adjoint algebra checked: with F_d = (1-d) I + d G,
  w = g + J_d^T w gives w = (1/d)(I - J_G^T)^-1 g and (dF_d/dtheta)^T w = (dG/dtheta)^T (I - J_G^T)^-1 g, the implicit
  gradient of the undamped steady state. Correct.
- Encoder: one `propagation_round` closure used by every path, so the root-finder and the fixed-round path apply the
  same map; starts from rest (zeros) with no state carried between calls (9.157 (e)); the plain fallback runs from
  rest (the prototype's fallback is from the same warm start, which here is rest); the bottleneck's `rounds=` reading
  is only taken on the fixed-round path, so it is unaffected; the cone walk's dtype follows the matrix (float64 works).
- Tests: agreement with the long damped iteration on eight configurations in float64; implicit gradients against
  autograd through the unrolled damped iteration in float64; the zero-node fixture; per-column independence; no
  per-round graph; flip gradients reach the collected gated values; the cap records non-settling; settings checked.

**Wrong or missing.**
1. **The root-finder is opt-in and the default stays the damped iteration** (`fixed_point_solver="damped_iteration"`),
   and the trainer never selects it, so no run would use it. 37f (7) reads "replaced", 9.157 "built first". To fix:
   the root-finder is the forward pass whenever the encoder runs to a fixed point.
2. **Non-convergence is a flag read from the last call only.** Nothing warns, and the run record's
   `propagation_reached_the_cap` reads the last batch's call, so a batch that failed mid-training is lost. To fix:
   a warning naming the unsettled columns and the residual, plus a cumulative count on the encoder for the run record.
3. **No test that it starts from rest**, and none of an empty batch or an all-zero input (only docstrings say so).
4. **`fixed_point_tolerance`'s value is not read under the root-finder** ("fixed_point_tolerance's value is then not
   read"), so the trainer's registered `--fixed-point-tolerance 1e-3` would be a switch whose number does nothing. To
   fix: make it the per-node test's relative part, carrying item 7's number to the per-node form, with the absolute
   part a separate setting.
5. **The caps are the damped iteration's 60**, chosen for the whole-batch Frobenius test at 1e-3 (23 rounds at the
   bound). Under the per-node test with atol 1e-12 the plain relaxation at contraction 0.95 per round needs hundreds
   of rounds (ln 1e-12 / ln 0.95 ~ 540), so the fallback as capped can rarely settle what Anderson did not. To set from
   the measurement.
6. **The Gram matrix's inner products are taken in the state's dtype** and only then cast to float64; in float32 the
   mixing system is less accurate than the comment says. To fix: take the products in float64.
7. **Stability (item 40 (4)) is not checked.** The prototype keeps an Anderson state only when the relaxation
   contracts at it. On the encoder as it stands the map is a contraction (gains bounded by the 0.9 clamp, rows of the
   normalised absolute adjacency summing to at most 1; 9.157 (b) keeps both in this build for that reason), so its
   fixed point is unique and stable and the check would only cost evaluations. It belongs to the saturation build.
   To record in a comment, not to build here.
8. **Stale comments**: the encoder's module docstring ("after num_propagation_steps the field approaches the fixed
   point ... damping sets the transient only"), the trainer's `--fixed-point-tolerance` help, and
   `experiments/measure_saturation_counts.py`, whose `every_batch_settled` reads `propagation_steps_taken <
   max_propagation_steps`, which under the root-finder counts map evaluations.
9. The WIP test `test_the_default_and_the_num_steps_path_are_unchanged_bit_for_bit` pins the damped default; it has
   to change with item 1, keeping the bit-for-bit check of the fixed-round path.

Next: rebase onto local `main` (`e8bccb2`).

## Step 2 (2 December 2026): rebase

- `git rebase main`: clean, no conflicts. Local `main` had moved on by one commit since the brief, to `dbaa408` (a
  Fable pass on decision 9.160 (17)), so the branch now sits on `dbaa408`; the WIP is `d4d63b6`. History linear.
- `dbaa408`'s message records that "only release v0.4 of 6 October 2026 is on this machine" and the owner's answer to
  wait for the rebuild. `ls data/releases` shows `v0.4` alone (33,964 nodes, 255,367 edges in `graph_full`); no
  `data/processed` build directory exists. v0.4 predates the decisions that changed the graph (decision 9.82), so the
  measurement of step 5 runs on a synthetic graph of the current graph's size and says so.
- Machine: 4 CPUs, 15 GB memory, no GPU, torch 2.15.0.

## Step 3 design choices (2 December 2026), before the code

- **The root-finder is the forward pass whenever the encoder runs to a fixed point** (`fixed_point_tolerance` set,
  `num_steps` None). The `fixed_point_solver` switch of the WIP is removed: 37f (7) reads "replaced".
- **What survives of the damped iteration, and why.**
  (a) The damped round itself, `propagation_round`: it is the map whose fixed point is solved (with damping 0.5 it is
  the forward-Euler step of dh/dt = F(h) - h, item 40), so it stays as the map.
  (b) The plain relaxation inside the root-finder, as its fallback when Anderson mixing does not settle a column:
  9.157 (d) names "the fallback to the plain relaxation" as part of the prototype, and item 40 (4) defines stable as
  "the relaxation settles on the state".
  (c) A set number of damped rounds from h(0) = u (`num_steps`, or `fixed_point_tolerance` None): a transient reading
  at a chosen round, not a solve of the steady state. The measurement scripts that read a chosen round and many test
  fixtures use it; run long in float64 it is the tests' oracle for the fixed point. Item 40 rules that per-round
  readings are not a registered prediction, so nothing registered reads it.
  **Removed:** the whole-batch relative Frobenius stopping rule. It is what 37f (7) replaces, and it made a
  perturbation's stopping round depend on its batch-mates.
- **`fixed_point_tolerance` becomes the per-node test's relative part** (rtol), so the registered 1e-3 keeps its
  number and changes its norm; `fixed_point_absolute_tolerance` is the absolute part. Both provisional until the owner
  rules (the draft of step 6).
- **Caps.** `max_propagation_steps` caps Anderson mixing's map evaluations; `max_relaxation_steps` caps the fallback.
  Defaults set from the measurement of step 5.
- **Non-convergence is reported**: a `RuntimeWarning` naming the unsettled columns and the worst node's change
  against its allowance, `propagation_settled` False, and cumulative counts on the encoder that the trainer's run
  record reads (`propagation_unsettled_calls`), so a batch that failed mid-run is not lost to the last call.
- **Stability check of item 40 (4) not built**: the map is a contraction on this build (review item 7), so the
  fixed point is unique and stable. Stated in a comment; it belongs to the saturation build.
- **A run trained before this build** is rebuilt under the root-finder, which reaches the same fixed point to within
  the tolerances; no exact replay of the old stopping rule is kept.

## Step 3 (2 December 2026): the build, code written

- `models/root_finder.py`: Gram inner products now taken in float64 (review item 6); `settle_ratio` added for the
  report of an unsettled column; an empty state returns at once with no map evaluation; the docstring states the
  stability deferral (review item 7) and that the fixed point, hence the implicit gradient, does not depend on the
  damping (the pool's mean and the presence mask are projections the fixed point lies in, so
  h* = P((1-d) h* + d(m + u)) reduces to h* = P(m + u) for every d).
- `models/linear_response_encoder.py`: `fixed_point_solver` and the WIP's `settle_*` / `anderson_max_iterations`
  arguments removed; `fixed_point_tolerance` is the per-node rtol, `fixed_point_absolute_tolerance` the atol,
  `max_propagation_steps` Anderson's cap, `max_relaxation_steps` the fallback's; the root-finder runs whenever
  `fixed_point_tolerance` is set and `num_steps` is None; the fixed-count path is a set number of damped rounds from
  h(0) = u with `propagation_settled` None; the Frobenius stopping rule and `FIXED_POINT_NORM_EPSILON` are gone. An
  unsettled column raises a `RuntimeWarning` with the worst change-to-allowance ratio, and `propagation_calls` /
  `propagation_unsettled_calls` count over the encoder's life. An empty batch returns rest with no evaluation.
  `cached_class_bottleneck` returns an empty [N, 0, K] for an empty batch (it raised "stack expects a non-empty
  TensorList" before, a pre-existing failure the empty-batch test reaches). Module docstring, the "Running to a
  fixed point" block, `response` and `solve_to_the_fixed_point` docstrings rewritten.
- `experiments/run_main_model.py`: `--fixed-point-absolute-tolerance` and `--max-relaxation-steps` added and passed;
  `--fixed-point-tolerance` and `--max-propagation-steps` help rewritten; the run record gains
  `propagation_settled`, `propagation_calls`, `propagation_unsettled_calls`, and `propagation_reached_the_cap` reads
  the unsettled count. **Found while rewriting that line:** on `main` the message-passing branch of
  `propagation_reached_the_cap` read `propagation_steps_taken` and `max_propagation_steps`, which that encoder does not
  have, so it was `0 >= 0`, always True under a tolerance; it now reads the encoder's `rounds_taken` against
  `max_message_passing_rounds`.
- Smoke test (toy 30-node graph): settles in 18 map evaluations, adjoint in 14; zero input settles at the first
  evaluation with a zero response; an empty batch returns [0, N, C] with no evaluation.
- Next: rewrite `tests/test_linear_response_root_finder.py` for the new API, adding the tests of starting from rest,
  of an empty batch and of a zero input, then run it.

## Step 4 (2 December 2026): tests

- `tests/test_linear_response_root_finder.py` rewritten for the new API. Kept from the WIP: agreement with the damped
  iteration on eight configurations; implicit gradients against autograd through the unrolled damped iteration; the
  zero-node fixture; per-column independence; no per-round graph; flip gradients; settings checks. Changed: the oracle
  is now a set number of rounds (800) from h(0) = u in float64, checked converged against 700 rounds (agree to 1e-13 of
  the largest response), since the Frobenius stopping rule is gone; the bit-for-bit check now covers the fixed-count
  path only, against a copy of the pre-build fixed-count code. Added: `test_the_root_finder_starts_from_rest` (the
  first state the map reads is all zeros; with both caps at one evaluation the response is one round from rest,
  damping times u on the plain configuration, not one round from u; a second call starts from rest again);
  `test_an_empty_batch_and_a_zero_input` (empty batch: [0, N, D] with no map evaluation; zero input and a
  padding-only perturbation: zero response, settled at the first evaluation, zero gradients); the non-convergence test
  now asserts the `RuntimeWarning`, the change-to-allowance ratio above 1 and the cumulative counts; the zero-node test
  with atol 0 now asserts the warning (neither Anderson nor the fallback settles the zero node).
- **The machine is shared**: four multiprocessing workers and another pytest of other sessions were running. With
  torch's four threads under that load, 10 rounds on the 40-node fixture took 1.6 s; with `OMP_NUM_THREADS=1`,
  100 rounds took 4 ms. So tests and measurements here run on one thread.
- Result (one thread): `tests/test_linear_response_root_finder.py` 44 passed in 7.7 s. The affected files
  (`test_linear_response_encoder`, `test_registered_defaults`, `test_measure_saturation_counts`,
  `test_diagnose_module_supports`, `test_hard_edge_gates`, `test_edge_gates`, `test_forward_cone_normalisation`,
  `test_exposure_ramp`, `test_drug_entry_nodes`, `test_allele_entry_nodes`): 210 passed, 1 failed:
  `tests/test_linear_response_encoder.py::test_the_propagation_runs_to_a_fixed_point_and_reports_the_rounds_it_took`,
  the test of registered item 7 ("both encoders iterate until the relative change falls below 1e-3"): it compares the
  root-finder's state with a damped transient of k + 1 rounds from u, k being map evaluations, and finds a relative
  change of 0.044. A pending failure for the amendment of item 7; not edited.
- Stale comments fixed (step 7 of the brief, done with the code): `linear_response_encoder.py` (module docstring, the
  "Running to a fixed point" block, the limiting-step paragraph on bounding by rounds), `exposure_ramp.py` ("the
  damped iteration the linear-response encoder runs today"), `measure_tissue_saturation.py` (history now dated to 2
  December), `tests/test_diagnose_module_supports.py` ("the encoder's fixed point stops on the batch's relative
  change"), `measure_limiting_step_rule.py` (its report said the bottleneck "is taken over that many rounds", already
  stale on `main` since the cached bottleneck takes every route), `measure_saturation_counts.py` (`every_batch_settled`
  now reads `propagation_settled`; the record names atol and the fallback cap). **Not fixed:** the figure text of
  `experiments/make_explanatory_figures.py` ("linear response, to a fixed point (tolerance 1e-3, at most 60 rounds)"),
  because changing it means regenerating a committed figure; recorded in the commit message.
- `experiments/measure_root_finder.py` written (the measurement of step 5) and tried on a 2,000-node synthetic graph:
  the pre-build encoder's cone walk raises in float64 ("expected scalar type Double but found Float", the dtype bug the
  WIP fixed), so the damped iteration is measured in float32 only, the format every run used. Peak memory is read by
  resetting VmHWM through /proc/self/clear_refs in a fresh subprocess per solver.
- Next: commit the code, then run the measurement on the 50,000-node synthetic graph.

## Step 4b (2 December 2026): code committed; measurement launched

- WIP folded: `git reset --soft dbaa408`, then one commit `7978361` ("Decision 9.157: the linear-response encoder's
  fixed point is found by a root-finder") holding the code, the tests, the measurement script, this log and its
  registry entry. Local `main` has moved on again (to `c9c349b`); the branch is rebased onto it at the end.
- Launched in the background, one thread each (the machine is shared), the WIP-free code at `7978361` against the
  damped iteration at `dbaa408`: `experiments/measure_root_finder.py --threads 1 --repeats 2 --gains init` and then
  `--gains fixed:0.85`, writing `docs/drafts/root_finder_measurement_init_gains_2026-12-02.json` and
  `docs/drafts/root_finder_measurement_gain085_2026-12-02.json`; logs in the session scratchpad `measure/`.
  Synthetic graph: 50,000 nodes, 270,000 edges, seed 0; forward_cone; 4 channels; batch 16; atol 1e-12, 1e-10, 1e-9,
  1e-8, 1e-7 at rtol 1e-3, float32 and float64; memory in float32.
- Small trial (2,000 nodes, 11,000 edges, init gains, one thread), for the record only: the damped iteration stopped
  at 10 rounds with a median relative error of 0.14 and a largest of 38.7 over the entries above 1e-6 of their
  column's largest response; the root-finder at atol 1e-12 took 52 evaluations in float32 (23 in float64) with a
  median relative error of 1.8e-7 (5.0e-8) and a largest of 4.2e-4 (1.2e-4); at atol 1e-8, 17 evaluations and a
  largest relative error of 0.022. No reach disagreement at 1e-10 in any. Peak memory rise over forward and backward:
  155 MB damped, 98 MB root-finder.
- Next, while it runs: draft the registration (step 6) and list the living documents and the flagged diagrams (step 7).

## Step 5a (2 December 2026): Anderson memory and regularization, a sweep on a 5,000-node synthetic graph

- Why: the WIP's comment claimed memory 5 and regularization 1e-8 were chosen "on small synthetic graphs on 30
  November 2026" with numbers that are on no disk and could not be checked, so they were removed and the choice
  re-measured. Graph: `synthetic_graph(5000, 27000, seed 0)` of `experiments/measure_root_finder.py` (synthetic, not a
  project graph); batch of 16 from `perturbation_batch`; forward_cone, 4 channels; rtol 1e-3; caps 3000 and 1; one
  thread; map evaluations of Anderson mixing to settle every column (all settled). Output:
  `docs/drafts/root_finder_mixing_sweep_2026-12-02.json`. The scratch script, verbatim in substance:
  for gains in (init, fixed:0.85), dtype in (float32, float64), atol in (1e-12, 1e-10), memory in (0, 2, 5, 10), reg in
  (0, 1e-8, 1e-6) (memory 0 only with reg 0): build(LinearResponseEncoder, graph, gains, dtype, fixed_point_tolerance=1e-3,
  fixed_point_absolute_tolerance=atol, max_propagation_steps=3000, max_relaxation_steps=1, anderson_memory=memory,
  anderson_regularization=reg); response under no_grad; record anderson_map_evaluations.
- Evaluations (memory 0 is the plain relaxation; m = memory, r = regularization):

  | gains | dtype | atol | m0 | m2 r0/1e-8/1e-6 | m5 r0/1e-8/1e-6 | m10 r0/1e-8/1e-6 |
  |---|---|---|---|---|---|---|
  | init | float32 | 1e-12 | 45 | 41/42/42 | 54/53/50 | 85/70/74 |
  | init | float32 | 1e-10 | 40 | 30/32/31 | 29/31/31 | 32/36/39 |
  | init | float64 | 1e-12 | 45 | 28/28/28 | 22/22/25 | 21/28/33 |
  | init | float64 | 1e-10 | 40 | 24/24/24 | 19/19/20 | 18/24/29 |
  | 0.85 | float32 | 1e-12 | 51 | 46/47/50 | 49/52/55 | 76/68/74 |
  | 0.85 | float32 | 1e-10 | 46 | 34/34/34 | 32/28/31 | 28/29/34 |
  | 0.85 | float64 | 1e-12 | 51 | 34/34/34 | 28/28/29 | 25/29/34 |
  | 0.85 | float64 | 1e-10 | 46 | 30/30/30 | 25/25/25 | 22/24/30 |

- Reading (engineering, for the default only): in float64 Anderson mixing halves the plain relaxation's evaluations
  (memory 5, 1e-8: 22 against 45, 28 against 51); in float32 at atol 1e-12 it gains nothing or loses (53 against 45, 52
  against 51), because the test there asks nodes to settle at float32's rounding noise, where mixing cannot reduce the
  residual further and the plain relaxation lands on states float32 cannot move; at atol 1e-10 in float32 it gains a
  third (28 to 31 against 46). Memory 5 with 1e-8 is kept as the default: the quickest or within about 30 percent of
  it everywhere but float32 at atol 1e-12, where memory 2 is quickest. The contraction is fast on this graph even at
  gain 0.85 (51 plain rounds to atol 1e-12), so how much the mixing buys on the real graph depends on its spectral
  radius, which this graph does not share.

## Step 5b (2 December 2026): Anderson's per-step cost cut; the first 50,000-node run stopped and relaunched

- The first 50,000-node run (init gains, code `7978361`) gave, before it was stopped: the damped iteration 10 rounds,
  3.4 s forward, 7.6 s forward and backward; the root-finder in float32 at atol 1e-12, 52 evaluations, 49.5 s forward,
  57.9 s forward and backward. Profiled (one thread, load average about 6.5 on 4 processors): 13.8 s of the 39 s were
  the map and 25.1 s Anderson's own work, 0.48 s a step against 0.27 s for a map evaluation. Micro-benchmarks on a
  [50000, 32, 4] float32 tensor: a product summed over two strided axes in float64 took 66 ms, against 15 ms when the
  contiguous channel axis is summed first in float32 and the node axis in float64 (and 3e-5 against 2.7e-3 absolute
  error on sums of about 860 relative to a float64 reference); the settle test's strided `all` took 78 ms.
- Changed in `root_finder.py`: `_per_column` reduces the last (contiguous) axis first, a sum in the state's dtype over
  the channels and the rest accumulated in float64; `settled_by_node` uses in-place operations; memory 0 keeps no
  history and computes no Gram matrix; the mixing accumulates in place. Root-finder tests: 44 passed. Profile after:
  Anderson's own work 11.6 s over 47 steps (0.25 s a step), the map 13.3 s; the plain relaxation (memory 0) 15.8 s in
  all.
- The running measurement had imported the code before the change, so it was stopped (`pkill`), to be relaunched on
  the committed code. Its partial log (init gains) also showed, for the record: float32 at atol 1e-10, 1e-9, 1e-8,
  1e-7: 37, 22, 16, 14 evaluations; largest relative error over entries above 1e-6 of the column's largest response
  4.6e-4, 2.7e-3, 0.020, 0.10; reach disagreements at 1e-10: 0, 0, 0, 1. float64 at atol 1e-12: 23 evaluations,
  largest relative error 2.5e-5. The damped iteration: median relative error 0.15, largest 21, 45 reach disagreements
  among 775,216 reached entries.
- **Zero-node fixture in float32** (`tests/test_linear_response_root_finder.py::zero_node_encoder`, a node whose exact
  value is zero by cancellation): with Anderson mixing at every atol from 1e-12 to 1e-7 the column *passes* the settle
  test with the zero node at 1.2e-8 (4.8e-8 at 1e-7): the float32 map has a fixed point there, F(h) = h to the last
  bit, 1.2e-8 away from the exact one, so no settle tolerance can bring that node under the reach threshold of 1e-10.
  The plain relaxation happened to land at 8.2e-13 at atol 1e-12. In float64 the zero node is at 1.3e-12 at atol 1e-12
  and at 1e-10 at atol 1e-10. So the float32 limit is the number format's, not the solver's or the tolerance's; for the
  draft.

## Step 5c (2 December 2026): the 50,000-node measurement, untrained gains

- Run: `OMP_NUM_THREADS=1 PYTHONPATH=. python -W ignore experiments/measure_root_finder.py --threads 1 --repeats 2
  --before-commit dbaa408 --gains init --output docs/drafts/root_finder_measurement_init_gains_2026-12-02.json`, on code
  `341e044`, the damped iteration read from `dbaa408` (the base, every run before the build). Graph: **synthetic**,
  `synthetic_graph(50000, 270000, seed 0)`, 50,000 nodes, 270,000 edges (42,973 negative), ten relations; not a project
  graph: the v5 rebuild is not on this machine and `data/releases` holds v0.4 alone, which predates the decisions that
  changed the graph. Batch 16 (32 seed columns under forward_cone), 4 channels, the untrained gain draw. One thread on a
  shared machine (load average about 5 to 6 on 4 processors from other sessions' jobs), so the seconds are comparable
  with each other and not with an idle machine. Reference: float64, rtol 1e-12, atol 1e-18, 52 evaluations, settled;
  775,216 (column, node) entries above the reach threshold 1e-10.
- Errors are against the reference: largest |difference|; largest and median relative difference over reference entries
  above 1e-6 of their column's largest response; reach disagreements = entries on the other side of 1e-10.

  | solver | evaluations | forward s | forward+backward s | largest abs | largest rel | median rel | reach disagreements |
  |---|---|---|---|---|---|---|---|
  | damped iteration before the build (float32, Frobenius 1e-3) | 10 rounds | 3.8 | 5.8 | 9.0e-4 | 20.9 | 0.147 | 45 |
  | root-finder float32, atol 1e-12 | 47 + 0 | 24.5 | 33.5 | 7.6e-8 | 4.1e-5 | 1.7e-7 | 0 |
  | root-finder float32, atol 1e-10 | 34 + 0 | 18.4 | 25.3 | 7.6e-8 | 3.7e-4 | 6.6e-7 | 0 |
  | root-finder float32, atol 1e-9 | 21 + 0 | 11.0 | 17.7 | 7.6e-8 | 3.9e-3 | 3.7e-6 | 1 |
  | root-finder float32, atol 1e-8 | 16 + 0 | 8.2 | 15.6 | 1.4e-7 | 2.0e-2 | 2.3e-5 | 0 |
  | root-finder float32, atol 1e-7 | 14 + 0 | 7.2 | 14.2 | 4.2e-7 | 0.10 | 1.3e-4 | 1 |
  | root-finder float64, atol 1e-12 | 23 + 0 | 27.6 | 42.8 | 7.5e-9 | 2.5e-5 | 1.8e-8 | 0 |
  | root-finder float64, atol 1e-10 | 20 + 0 | 24.6 | 40.3 | 7.5e-9 | 3.3e-4 | 4.8e-7 | 0 |
  | root-finder float64, atol 1e-9 | 18 + 0 | 23.0 | 43.1 | 9.0e-9 | 1.8e-3 | 2.6e-6 | 1 |
  | root-finder float64, atol 1e-8 | 15 + 0 | 18.5 | 35.2 | 1.3e-7 | 2.1e-2 | 2.5e-5 | 0 |
  | root-finder float64, atol 1e-7 | 14 + 0 | 17.9 | 36.1 | 4.3e-7 | 0.10 | 1.3e-4 | 1 |

  Every root-finder setting settled within Anderson mixing (no fallback), with no warning; every adjoint solve took 14
  evaluations. The root-finder against the damped iteration: median relative difference 0.15, largest 14.7, 44 to 46
  reach disagreements, the damped iteration's own error (it stopped after 10 rounds, when the whole batch's Frobenius
  change fell below 1e-3, while far nodes were still moving).
- Peak resident memory rise over a forward and backward pass, float32, fresh subprocess: damped iteration 2,475 MB
  (autograd kept its 10 rounds); root-finder at atol 1e-12, 1,378 MB.
- Reading (engineering): the root-finder is about 6 times slower than the damped iteration it replaces at the same
  float32 (24.5 s against 3.8 s forward) because it does 47 evaluations where the damped iteration stopped at 10, and
  each costs about 0.52 s (the map about 0.27 s, Anderson's own work about 0.25 s); the damped iteration's 10 rounds
  were 10 rounds short of a fixed point by 15 percent at the median node. float64 halves the evaluations but costs
  more per evaluation on this machine, so it is no quicker. With Anderson's cap at 60 the untrained draw leaves 13
  evaluations of headroom at atol 1e-12. Next: the run at every gain 0.85, then the caps.

## Where the pass stopped (2 December 2026, about 20:05 UTC): handed back on the caller's request, unfinished

- Running in the background, not to be disturbed (its memory subprocesses re-read
  `experiments/measure_root_finder.py` and the encoder from this worktree at the end, so neither file may be edited
  until it ends): the gain-0.85 run, `--gains fixed:0.85 --output
  docs/drafts/root_finder_measurement_gain085_2026-12-02.json`, log ending "gain085 exit N" in the scratchpad's
  `measure/gain085.log`. Its reference took 56 evaluations (52 at the untrained draw).
- Not done: Anderson's cap and the fallback's cap (provisional 60 and 60; the pass's leaning was to keep 60 for
  Anderson, shared with message passing through `--max-propagation-steps`, and raise the fallback's, pending the
  gain-0.85 run); the comment placeholders `ATOL_NOTE`, `CAPS_NOTE`, `MIXING_NOTE` in
  `mechanistic_pathway_learning/models/linear_response_encoder.py` "Running to a fixed point"; parts 2 and 3 of
  `docs/drafts/root_finder_registration_draft.md` (`PART2_PLACEHOLDER`, `PART3_PLACEHOLDER`; unfinished texts in
  `docs/drafts/root_finder_registration_draft.part2_unfinished.md` and `.part3_unfinished.md`, untracked, numbers
  still to fill); moving the measurement JSONs to `docs/generated/`; a planned plain-relaxation (memory 0) against
  Anderson run at 50,000 nodes, since in float32 at atol 1e-12 Anderson took as many evaluations as the plain
  relaxation on the 5,000-node sweep at about twice the cost per evaluation; the rebase onto `main` (now `6f91cd6`);
  the generators; the full suite; the diagram check after the rebase.

## Resumed (2 December 2026, 20:05 UTC) on the coordinator's message

- Steps asked: the gain-0.85 table; root-cause and fix `test_the_propagation_runs_to_a_fixed_point_and_reports_the_rounds_it_took`
  (no skip or xfail); fill ATOL_NOTE, CAPS_NOTE, MIXING_NOTE (tolerances provisional, pending the owner; caps as leaned,
  with why); move the measurement JSONs to `docs/generated/`, register and commit; draft part 2 holds only measured
  numbers with graph, commit and date, no reading (a Fable pass takes it); part 3 finished where engineering; nothing
  registered, `docs/preregistration.md`, `docs/open_decisions.md`, `configs/registered_rules.json` untouched; rebase onto
  local main only when told (it is at a248bea, waiting on a suite), stop on a conflict; generators and diagram check
  after the rebase, no stamping; `configs/study_sheet_diagrams.json` entries depicting 9.157 list the root-finder's file,
  in a commit of its own; the full suite; no push.
- The gain-0.85 run is still going (reference 56 evaluations; damped iteration 13 rounds, median relative error 0.089,
  largest 29.8, 93 reach disagreements). The encoder and the measurement script stay unedited until it ends.

## Step 6b (2 December 2026): the item-7 test root-caused and corrected

- `tests/test_linear_response_encoder.py::test_the_propagation_runs_to_a_fixed_point_and_reports_the_rounds_it_took`
  failed with a relative change of 0.044 against 1e-3. Cause, measured on the test's 6-node chain (float32,
  total_in_degree, damping 0.5): the root-finder settled in 9 map evaluations (Anderson mixing from rest), and the test
  then compared its result with `response(num_steps=10)`, which is ten damped rounds from h(0) = u. Before the build that
  was the same iteration one round further on; since the build `num_steps` is the transient reading from h(0) = u, a
  different sequence, and `propagation_steps_taken` counts the solve's map evaluations, so the 0.044 is the transient's
  distance at round 10 from the fixed point (0.061 at round 9, 0.0016 at round 18, 0 at round 60 against round 2000),
  not a change between rounds of the solve. Its cap check (`max_propagation_steps=1` gives 1 round) likewise predates
  the fallback: with the default fallback the solve settled after 1 + 26 evaluations.
- Not a code fault: the settled state passes the per-node test by construction. Corrected what the test asserts: it
  records the settled state and the damped round handed to `attach_implicit_gradient` (monkeypatched), applies one more
  round to the settled state, and checks the per-node allowance at every node and item 7's whole-state relative change
  below 1e-3; checks the response is that round applied to the settled state; caps both Anderson mixing and the
  fallback at 1 and checks 2 evaluations, `propagation_settled` False and the RuntimeWarning; `num_steps` gives
  `propagation_settled` None. Passes.
- Measured on the way, for the record: the settled state is 1.1e-3 from the fixed point (relative, whole state; per node
  at most 1.9e-3), against the converged transient at round 2000. The settle test bounds the change of one damped round,
  not the distance to the fixed point; this is a number for part 2's placeholder, not read here.

## Step 7 (2 December 2026): the gain-0.85 run, the owner's ruling on the format, and a correction

- **The gain-0.85 run** (`docs/drafts/root_finder_measurement_gain085_2026-12-02.json`, to move to `docs/generated/`):
  the same synthetic graph and code `341e044` as step 5c, with every relation's gain at 0.85. Reference: float64, 56
  evaluations, 775,126 entries reached.

  | solver (whole encoder in the format named) | evaluations | forward s | forward+backward s | largest abs | largest rel | median rel | reach disagreements |
  |---|---|---|---|---|---|---|---|
  | damped iteration before the build (float32) | 13 rounds | 5.4 | 8.5 | 1.4e-3 | 29.8 | 0.089 | 93 |
  | root-finder float32, atol 1e-12 | 58 + 0 | 32.5 | 44.4 | 5.8e-8 | 6.0e-5 | 2.6e-7 | 0 |
  | root-finder float32, atol 1e-10 | 31 + 0 | 17.0 | 25.3 | 5.8e-8 | 1.4e-3 | 1.4e-6 | 2 |
  | root-finder float32, atol 1e-9 | 24 + 0 | 12.6 | 20.1 | 5.8e-8 | 4.1e-3 | 7.5e-6 | 11 |
  | root-finder float32, atol 1e-8 | 20 + 0 | 8.4 | 17.5 | 9.4e-8 | 2.8e-2 | 4.2e-5 | 52 |
  | root-finder float32, atol 1e-7 | 18 + 0 | 8.8 | 19.2 | 4.8e-7 | 0.20 | 3.5e-4 | 77 |
  | root-finder float64, atol 1e-12 | 30 + 0 | 34.1 | 56.1 | 7.5e-9 | 1.1e-4 | 6.7e-8 | 0 |
  | root-finder float64, atol 1e-10 | 25 + 0 | 29.2 | 46.7 | 7.5e-9 | 1.3e-3 | 1.1e-6 | 3 |
  | root-finder float64, atol 1e-9 | 23 + 0 | 25.4 | 46.3 | 1.6e-8 | 5.5e-3 | 7.2e-6 | 12 |
  | root-finder float64, atol 1e-8 | 20 + 0 | 22.8 | 41.7 | 9.6e-8 | 3.0e-2 | 4.4e-5 | 56 |
  | root-finder float64, atol 1e-7 | 18 + 0 | 20.2 | 38.4 | 4.8e-7 | 0.20 | 3.5e-4 | 75 |

  Every root-finder setting settled within Anderson mixing, no warning; every adjoint took 18 evaluations. Peak memory
  rise, float32 forward and backward: damped iteration 3,148 MB, root-finder (atol 1e-12) 1,480 MB. Anderson mixing's
  58 evaluations at float32, atol 1e-12, are 2 under the cap of 60.
- **The owner's ruling, relayed by the coordinator** (2 December 2026): "(b) float64 and keep 1e-10", asked whether to
  raise 9.158 (3)'s reach threshold to 1e-7 in float32 or to solve in float64 and keep 1e-10. Built: `DEFAULT_SOLVE_DTYPE
  = torch.float64`, the constructor's `solve_dtype`, the trainer's `--solve-dtype` (float64, float32 or parameters).
  The solve casts the input to float64, so every state the map reads and writes, Anderson's history, the settle test
  and the adjoint are in float64; the coefficients are computed in the parameters' format and promoted; the stored
  adjacency is cast for the sparse product, and gated values likewise; the response is cast back to the parameters'
  format at the end of `response()`, after the seed-column sum, the bottleneck and the weights. A set number of rounds
  stays in the parameters' format (bit for bit as before). The fallback's cap is raised from 60 to 300 (comment and
  draft part 3 say why); Anderson's stays 60 (shared with message passing through `--max-propagation-steps`).
- **Correction (2 December 2026, added after the fact; step 5b's entry is left as written).** Step 5b read the zero
  node's 1.2e-8 in float32 as "the number format's" floor of the solve, "the float32 map has a fixed point there,
  F(h) = h to the last bit". That reading was wrong about the cause. Measured on the branch with the float64 solve
  (fixture `zero_node_encoder`, one thread): float32 parameters with a float32 solve, node 3 at 1.19e-8 (atol 1e-12)
  and 1.2e-8 (atol 1e-10); float32 parameters with a float64 solve, 1.25e-8 at both; float64 parameters with a float64
  solve, 4.9e-13 (zero nodes at most 1.3e-12) at atol 1e-12 and 1.0e-10 at atol 1e-10. The fixture is zero only for
  gain_a = gain_b ** 2 exactly (0.36 and 0.6), which float32 gains cannot hold: under float32 parameters node 3's exact
  value is about 1.25e-8, and the float64 solve finds it. So the floor was the parameters' rounding, not the solve's
  arithmetic. A second fixture, `exact_zero_encoder` (two routes with gains a then b against b then a, zero for any
  gains the parameters hold), separates the two: float32 solve 1.19e-8 after 110 evaluations, float64 solve exactly 0
  after 5. The coordinator was told at once; they are holding the 9.157 record and putting the corrected cause to the
  owner, and the parameters' format stays as it is unless the owner asks for float64 parameters.
- Tests: `exact_zero_encoder` and `test_in_the_default_float64_solve_a_node_that_is_exactly_zero_settles_below_the_reach_threshold`
  (float32 parameters, default solve: states float64, response float32, zero nodes below 1e-10); 
  `test_the_solve_runs_in_float64_whatever_the_parameters_format` over the eight configurations (float32 parameters
  against the whole encoder in float64: response within 1e-5 of the largest, gradients float32 and within 1e-4; solve
  None reads float32 states; a set number of rounds stays float32); `test_the_solve_format_is_checked`;
  `zero_node_encoder`'s docstring says what it reads under float32 parameters; the item-7 test checks the settled state
  is float64 and compares the response after the cast.

## Step 8 (2 December 2026, about 20:30 UTC): the float64 solve committed and measured

- Committed `4413162` (the float64 solve, the fallback's cap 300, the comments, the tests, the measurement scripts, the
  three JSONs moved to `docs/generated/`). The tests touching the encoder or the trainer (46 files): 611 passed, before
  the commit.
- The zero-node fixtures and item 7's chain: `docs/generated/root_finder_zero_node_fixtures_2026-12-02.json` (code
  `4413162`, `experiments/measure_zero_node_fixtures.py`). Among them: the chain settles 1.13e-3 from its fixed point over
  the whole state and 1.87e-3 at the worst node, in either solve format (9 evaluations); under float32 parameters with
  a float32 solve, `zero_node_encoder`'s plain relaxation lands node 3 at 1.8e-16 (atol 1e-12), while the float64 solve
  of the same parameters puts it at 1.25e-8, which is the exact value of the float32-parameter model, so the plain
  float32 relaxation's near-zero is a rounding coincidence and not accuracy.
- Running (code `4413162`, both at once on one thread each): the 50,000-node measurement with float32 parameters and
  the solve in float64 and in float32, atol 1e-12 and 1e-10, Anderson memory 5 and 0 (the plain relaxation), and peak
  memory for the float64 and the float32 solve, at the untrained gains and at every gain 0.85. Outputs:
  `docs/generated/root_finder_measurement_float64_solve_init_gains_2026-12-02.json` and `..._gain085_2026-12-02.json`.
- A slip, recorded: a first launch of the gain-0.85 run lost its working directory and its log variable in a
  backgrounded subshell, so it ran from the main checkout, where the script does not exist, and exited at once with
  "can't open file". It wrote nothing but its 156-byte error log, at `/f64_gain085.log` (outside the repository); a
  removal of that file was refused by the shell's safety check, so it is left for the owner. It was relaunched from
  this worktree with absolute paths.

## Step 9 (2 December 2026, about 20:55 UTC): the float64 solve at 50,000 nodes

- Both runs ended (exit 0), code `4413162`, the same synthetic graph and batch as step 5c, float32 parameters, one
  thread each, run side by side. Outputs: `docs/generated/root_finder_measurement_float64_solve_init_gains_2026-12-02.json`
  and `..._gain085_2026-12-02.json`. Atol 1e-12 unless said; "plain" is Anderson memory 0, forward and adjoint.

  | gains | solver | evaluations (adjoint) | forward s | forward+backward s | largest rel | median rel | reach disagreements | peak memory rise |
  |---|---|---|---|---|---|---|---|---|
  | init | damped iteration before the build | 10 rounds | 3.6 | 6.3 | 21 | 0.15 | 45 | 2,401 MB |
  | init | float64 solve (the default) | 23 (14) | 27.7 | 43.3 | 2.5e-5 | 7.1e-8 | 0 | 2,167 MB |
  | init | float64 solve, plain | 45 (23) | 37.0 | 55.3 | 9.8e-4 | 7.8e-8 | 0 | |
  | init | float64 solve, atol 1e-10 | 20 (14) | 23.2 | 38.5 | 3.3e-4 | 4.8e-7 | 0 | |
  | init | float32 solve | 47 (14) | 23.6 | 28.6 | 4.1e-5 | 1.7e-7 | 0 | 1,378 MB |
  | init | float32 solve, plain | 45 (23) | 14.3 | 22.2 | 9.8e-4 | 1.9e-7 | 0 | |
  | 0.85 | damped iteration before the build | 13 rounds | 5.3 | 8.7 | 30 | 0.089 | 93 | 3,099 MB |
  | 0.85 | float64 solve (the default) | 30 (18) | 33.1 | 51.8 | 1.1e-4 | 1.8e-7 | 0 | 2,167 MB |
  | 0.85 | float64 solve, plain | 55 (26) | 42.0 | 61.0 | 9.8e-4 | 1.8e-7 | 0 | |
  | 0.85 | float64 solve, atol 1e-10 | 25 (18) | 27.4 | 44.3 | 1.3e-3 | 1.1e-6 | 3 | |
  | 0.85 | float32 solve | 58 (18) | 27.9 | 36.8 | 6.0e-5 | 2.6e-7 | 0 | 1,480 MB |
  | 0.85 | float32 solve, plain | 55 (26) | 16.5 | 26.1 | 9.8e-4 | 2.7e-7 | 0 | |

  (The atol 1e-10 rows with the plain relaxation, and the float32 solve at atol 1e-10, are in the JSONs and in the
  draft's part 2.) Engineering notes, no tolerance read: the default is about 7.6 times the damped iteration's forward
  time at the untrained gains (27.7 s against 3.6 s) and about 0.9 times its peak memory; in float64 Anderson mixing
  halves the plain relaxation's evaluations and saves about a quarter of its time, while in float32 the plain
  relaxation is the quicker; Anderson's 23 and 30 evaluations leave room under the cap of 60.
- Filled in the encoder's comment (the caps and the mixing) and the draft: part 2 is now the numbers only (2.1 to 2.4,
  each with its source JSON, code, date and gains), part 3 the settings as built. The two unfinished part files are
  removed (untracked, this pass's own).

## Step 10 (2 December 2026, about 21:07 UTC): rebased onto main

- Local `main` had reached `origin/main` at `eb6f765` (checked by `git fetch` and `git merge-base --is-ancestor`), so the
  branch was rebased onto it: no conflict (the branch and `main` change no file in common since `dbaa408`). The
  commits took new hashes, and the files the measurements ran are byte for byte the same at each pair (checked with
  `git diff --stat` over `mechanistic_pathway_learning`, the two measurement scripts, the trainer and the two test
  files): `7978361` is now `ebf4db9`, `341e044` is `c333de9`, `430680a` is `e210a38`, `2da8185` is `d1becaa`,
  `4413162` is `5f59f7b`, `f341b19` is `24bbe94`. The JSONs and this log keep the hashes as recorded; the code comments
  now cite the measurement files, which name the commit they ran, rather than a hash a later rebase would change again.
  Decision 9.157's row on `main` cites `341e044`, which after landing is `c333de9` (reported to the coordinator).
- `experiments/generate_docs_index.py` gains `docs/root_finder_*.md` under "Models, pilots and results", the topic the
  docs index needs for this log (and for the draft, when it is committed).

## Step 11 (2 December 2026, about 21:15 UTC): registry, pages, diagram check

- `8dcae4d`: `configs/study_sheet_diagrams.json`, the seven entries naming 9.157 list `models/root_finder.py` (diagrams
  20cf5467-e80b, 14499161-f021, 64d7b2e6-81e2; passages .14955, .20413, .28782, .13809). Nothing stamped.
- `f861a7f`: the pages regenerated (README, file index, status; the decision history, amendment history and registered
  core changed only in their stamps and are left as committed). Documentation tests: 78 passed.
- `PYTHONPATH=. python experiments/check_study_sheet_diagrams.py` (exit 1, nothing stamped) flags 11 diagrams
  (d282955a-f81a, 2d0e94ac-2bbc, 081c3c6e-6907, 20cf5467-e80b, 14499161-f021, c642a74c-b09e, 098c9a09-8f0f,
  15448121-6479, a93e9443-3774, 64d7b2e6-81e2, 682dd4a6-8d52) and 18 passages (mtp7zsmsxgy .14749, .14955, .20142,
  .20413, .20783, .31403, .32942, .21164, .28782, .24431, .36327, .2802, .3159, .11532, .11974, .13809, .47359,
  .37586): the encoder, `run_main_model.py` and the root-finder's module changed since each was checked. .13809 is new
  to the list, through the root-finder's module added to its entry.
- Next: the full suite.

## Step 12 (2 December 2026, about 21:16 UTC): the full suite, and the handback

- `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider` at `216d8cc` (OMP_NUM_THREADS=2, the machine
  being shared): 29 failed, 2602 passed, 51 skipped, in 252 s. All 29 failures are
  `tests/test_study_sheet_diagrams_current.py`, the 11 diagrams and 18 passages of step 11, waiting on the doc's
  correction and re-stamping. Nothing else fails; item 7's test passes.
- The draft `docs/drafts/root_finder_registration_draft.md` stays untracked and unregistered, as asked: part 1 (the
  amendment's wording), part 2 (numbers only, for a Fable pass), part 3 (the settings as built), part 4 (documents).
  When it is committed its register entry is needed; its topic is already in `experiments/generate_docs_index.py`.
