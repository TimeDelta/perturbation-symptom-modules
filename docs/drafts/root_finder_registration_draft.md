# Draft: the amendment of item 7 and the settle tolerance, for the root-finder of decision 9.157

A draft for the owner. Written on 2 December 2026 by the engineering pass that finished the build of
decision 9.157's root-finder (branch `worktree-agent-a49c9376b576bfed0`, pushed as `root-finder-9157-wip`); its working log is
`docs/drafts/root_finder_build.progress.md`. Decision 9.157's status reads "owed with the build: the amendment of item 7
and the settle tolerance, proposed to the owner"; this is that draft.

**Update, 7 December 2026.** The owner ruled the settle tolerance and the removal of damping: no damping, rtol 1e-12 and
atol 1e-12 ("i don't want damping any more"; "originally i had the rtol around 1e-12 and 1e-10. what about using
those?"). Part 1's clauses below are updated to the ruled values and the guarantee, and the amendment is registered as
**item 42** of `docs/preregistration.md` in the commit that lands the root-finder (9.157 (a)); the earlier claim that
nothing in `docs/preregistration.md` is edited no longer holds. **Part 2 is kept as history**: its tables are the
2 December 2026 measurement at the then-provisional rtol 1e-3, read for the owner's ruling, and are not re-measured.

**Which model wrote it, and what that means here.** The pass did not run on Fable. CLAUDE.md ("Models") counts "interpreting
a measurement for a decision" as research, which is done on Fable. Part 1 (what the build does, in the registration's
words), part 3 (the settings the code runs on and why, as engineering) and part 4 (the documents) are engineering.
**Part 2 is a placeholder for a Fable pass**: it holds the measured numbers only, each with its graph, code commit and
date, and no reading of what they imply for the tolerance.

## 1. The amendment of item 7 (draft wording)

The item's number is taken when it is registered (the fine-symptom-list draft holds 41 provisionally).

> **N. The linear-response encoder's steady state is solved by a root-finder, and a perturbation has settled when
> every node has (amends item 7; decision 9.157; builds the solver of 37f (7) and item 40 (4) on the linear encoder).**
> Item 7 registered that "both encoders iterate until the relative change falls below 1e-3". For the linear-response
> encoder the iteration is replaced, as 37f (7) rules ("the damped iteration replaced by a root-finder with implicit
> differentiation, started from rest") and item 40 (4) specifies ("accelerated by Anderson mixing. The backward pass
> differentiates implicitly, with a matrix-free iterative solve"), and built first on the encoder as it stands, before
> 37f's saturation, floor and headroom (decision 9.157, 30 November 2026).
>
> (1) **What is solved.** A fixed point of the encoder's round, h = P(sum_r gain_r S_r h + u), undamped since the
> owner's ruling of 7 December 2026, P being the extracellular pool's mean and the presence mask. **In this build only**, the 0.9 gain clamp and the
> `normalisation` divisor stay (9.157 (b)), because a linear map without them can have no stable state. With them the
> map is a contraction with one fixed point, the one item 7's iteration reached, so the solver can be checked against
> it. The registered design is otherwise: 37f (5) removes the clamp, and item 40 (5) admits several stable states and
> reads the branch continued from rest. From the saturation commit on, the solver does not assume uniqueness. The
> damping d, kept as a parameter for a transient reading, does not move a fixed point.
>
> (2) **How.** From rest (the zero state; no state is carried from an earlier call or epoch, 9.157 (e)), by Anderson
> mixing of the undamped round h <- sum_r gain_r (S_r h) + u, then the extracellular pool and the presence mask, with
> coefficients per perturbation (per seed column under the registered forward_cone
> normalisation), so that no perturbation's result depends on the batch it shares. The solve runs in float64, forward
> and backward, whatever the parameters' format, and the response returns in the parameters' format (the owner, 2
> December 2026: "(b) float64 and keep 1e-10"), so that a node that is exactly zero under the parameters settles below
> the reach threshold of 9.158 (3). A perturbation Anderson mixing has
> not settled within its cap is run by the plain undamped iteration from rest (9.157 (d)). Damping is removed (the
> owner, 7 December 2026: "i don't want damping any more"); it never moved the fixed point. The
> backward pass differentiates the fixed point implicitly: the adjoint system w = g + J^T w is solved matrix-free by
> the same mixing, J^T applied by reverse-mode products, so no per-round graph is kept.
>
> (3) **The stopping rule.** A perturbation has settled when, at every node and channel, the residual is at most rtol
> times the node's value plus atol: |F(h) - h| <= rtol |h| + atol, F the undamped round, so F(h) - h is the
> steady-state residual (the owner, 30 November 2026: "shouldn't it be max relative change in node activation between
> rounds?"). rtol is **1e-12** and atol is **1e-12** (the owner, 7 December 2026: "originally i had the rtol around
> 1e-12 and 1e-10. what about using those?"; 1e-12 keeps the reach-threshold guarantee below and 1e-10 does not),
> replacing item 7's registered 1e-3, the Frobenius norm of the whole batch, for the linear-response encoder; message
> passing keeps 1e-3 (clause (5)). The guarantee: while the gain clamp stands one round contracts by at most q = 0.9 in
> the max norm, so every node settles within (rtol M + atol)/(1 - q) of the fixed point, M the largest node; with
> rtol M + atol at most 1e-11 = 1e-10 (1 - q) no node crosses 9.158 (3)'s reach threshold of 1e-10. M is measured on
> `data/releases/v0.4/graph_full` (the graph on this machine, 7 December 2026: M = 0.50 at the untrained gains,
> `experiments/measure_root_finder.py --largest-node`), so rtol M + atol is 1.5e-12, inside the budget, which holds
> while M stays below about 10; M is re-checked on the v5 graph when it is built. atol is there because a purely
> relative test never ends at a node whose settled value is zero, which the negative edges allow (9.157 (a)).
>
> (4) **When it does not settle.** A perturbation that has settled neither within Anderson mixing's cap nor within the
> fallback's is not returned silently: a warning gives the worst node's change against its allowance, the run record
> counts the calls that left one unsettled, and its last state is differentiated as though it were the fixed point.
> **This holds until the saturation commit**, after which item 40 (4) replaces it: a level that does not settle is read
> at the centre of its oscillation, flagged, and its gradient is taken by unrolling one cycle. An adjoint solve that
> does not settle stops the run.
>
> (5) **What does not change.** The message-passing encoder keeps item 7's rule as registered (the relative change of
> its whole state below 1e-3): 9.157 builds the root-finder on the linear-response encoder only, and item 24 already
> records that message passing does not hold the perturbation on, so item 7 was met by the linear-response encoder
> only. The `normalisation` rule and the gain clamp stay until the commit that puts saturation inside the loop (9.157
> (b)). The claim item 7 supports, the subthreshold steady state, stands. A set number of rounds from h(0) = u stays
> available as a transient reading at a chosen round; it solves no steady state and is not a registered prediction
> (item 40, "Why the peak over iteration rounds is not used").
>
> (6) **History.** The measurement item 7 quotes ("1e-3 is reached at 23 steps" at the contraction bound, and 14 and
> 11 at gains of 0.7 and 0.5) is of the iteration this replaces; it stays as the record of that rule.
>
> It changes no label, split, baseline, head, threshold or level. It is outcome-blind: no held-out set has been drawn,
> decision 1.1 being open.

Where the registration's other text names the damped iteration as what is built, that text is the session's to
correct with the amendment; the places found are listed in part 4.

## 2. The settle tolerance: a placeholder for a Fable pass (numbers only)

Proposing the settle tolerance means reading measurements for a decision. That is research, and research is done on
Fable (CLAUDE.md, "Models"). This pass did not run on Fable, so it does not read the numbers below. It lists them, each with
its graph, code commit and date, for the Fable pass that will. Nothing here says which tolerance they favour.

**The graph of 2.1 to 2.3.** It is synthetic, not a project graph. The current graph (the v5 rebuild) is not on the
machine the build ran on: `data/releases` holds v0.4 alone, which predates the decisions that changed the graph. The
synthetic graph is `synthetic_graph(50000, 270000, seed 0)` of `experiments/measure_root_finder.py`:

- 50,000 nodes and 270,000 edges (42,973 of them negative) in ten relations, with heavy-tailed degrees;
- the encoder with forward_cone and 4 propagation channels, and no cell classes, gates, entry nodes or descriptors;
- a batch of 16 perturbations of one to three seeds each, 32 seed columns in all.

The machine was shared with other sessions' jobs (load average 5 to 6 on 4 processors), and each run used one thread.

**How the columns are read:**
- *Damped iteration:* the encoder at `dbaa408`, as every run before the build ran it.
- *Errors:* each against a float64 reference.
- *Largest rel and median rel:* over the reference entries above 1e-6 of their column's largest value.
- *Reach disagreements:* (column, node) entries on the other side of 9.158 (3)'s 1e-10 from the reference.
- *Seconds:* medians of two repeats.
- *Commits:* as each run recorded them, before the branch was rebased onto `main` on 2 December 2026. The measured
  files are unchanged across the rebase: `7978361` is now `ebf4db9`, `341e044` is `c333de9` and `4413162` is
  `5f59f7b`. A rebase when the branch lands would change them again, and `docs/drafts/root_finder_build.progress.md`
  (step 10) keeps the mapping.

In 2.3, a row with "Anderson memory 0" runs the plain relaxation forward and in the adjoint, since the adjoint takes
Anderson mixing's memory.

**A note of 3 December 2026 on 2.1 to 2.3.** These were measured with the settle test applied to each seed column on
its own. Since 3 December 2026 the test reads each perturbation's response, the sum of its seed columns (part 3, "The
settle test"), and the batch here has 32 seed columns in 16 perturbations, so the evaluation counts, timings and errors
of the root-finder's rows are of the earlier test. They have not been measured again.

### 2.1 Untrained gains, the whole encoder in one format (before the float64 solve)

Source: `docs/generated/root_finder_measurement_init_gains_2026-12-02.json`; code `341e044` (the damped iteration from
`dbaa408`); 2026-12-02; gains init; batch 16 (32 seed columns); one thread. Reference: float64, rtol 1e-12, atol 1e-18,
52 evaluations, 775,216 entries above 1e-10.

| solver | evaluations (Anderson + fallback; adjoint) | forward s | forward and backward s | largest abs | largest rel | median rel | reach disagreements |
|---|---|---|---|---|---|---|---|
| damped iteration before the build, float32 | 10 rounds | 3.8 | 5.8 | 9.0e-04 | 2.1e+01 | 1.5e-01 | 45 |
| root-finder rtol 1e-3, atol 1e-12, float32 | 47 + 0; 14 | 24.5 | 33.5 | 7.6e-08 | 4.1e-05 | 1.7e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float32 | 34 + 0; 14 | 18.4 | 25.3 | 7.6e-08 | 3.7e-04 | 6.6e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-09, float32 | 21 + 0; 14 | 11.0 | 17.7 | 7.6e-08 | 3.9e-03 | 3.7e-06 | 1 |
| root-finder rtol 1e-3, atol 1e-08, float32 | 16 + 0; 14 | 8.2 | 15.6 | 1.4e-07 | 2.0e-02 | 2.3e-05 | 0 |
| root-finder rtol 1e-3, atol 1e-07, float32 | 14 + 0; 14 | 7.2 | 14.2 | 4.2e-07 | 1.0e-01 | 1.3e-04 | 1 |
| root-finder rtol 1e-3, atol 1e-12, float64 | 23 + 0; 14 | 27.6 | 42.8 | 7.5e-09 | 2.5e-05 | 1.8e-08 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float64 | 20 + 0; 14 | 24.6 | 40.3 | 7.5e-09 | 3.3e-04 | 4.8e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-09, float64 | 18 + 0; 14 | 23.0 | 43.1 | 8.9e-09 | 1.8e-03 | 2.6e-06 | 1 |
| root-finder rtol 1e-3, atol 1e-08, float64 | 15 + 0; 14 | 18.5 | 35.2 | 1.3e-07 | 2.0e-02 | 2.5e-05 | 0 |
| root-finder rtol 1e-3, atol 1e-07, float64 | 14 + 0; 14 | 17.9 | 36.1 | 4.2e-07 | 1.0e-01 | 1.3e-04 | 1 |

Peak resident memory rise over a forward and backward pass (whole encoder in float32, each in a fresh process): before:
2,475 MB; root-finder rtol 1e-3, atol 1e-12: 1,378 MB.

### 2.2 Every gain at 0.85, the whole encoder in one format (before the float64 solve)

Source: `docs/generated/root_finder_measurement_gain085_2026-12-02.json`; code `341e044` (the damped iteration from
`dbaa408`); 2026-12-02; gains fixed:0.85; batch 16 (32 seed columns); one thread. Reference: float64, rtol 1e-12, atol
1e-18, 56 evaluations, 775,126 entries above 1e-10.

| solver | evaluations (Anderson + fallback; adjoint) | forward s | forward and backward s | largest abs | largest rel | median rel | reach disagreements |
|---|---|---|---|---|---|---|---|
| damped iteration before the build, float32 | 13 rounds | 5.4 | 8.5 | 1.4e-03 | 3.0e+01 | 8.9e-02 | 93 |
| root-finder rtol 1e-3, atol 1e-12, float32 | 58 + 0; 18 | 32.5 | 44.4 | 5.8e-08 | 6.0e-05 | 2.6e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float32 | 31 + 0; 18 | 17.0 | 25.3 | 5.8e-08 | 1.4e-03 | 1.4e-06 | 2 |
| root-finder rtol 1e-3, atol 1e-09, float32 | 24 + 0; 18 | 12.6 | 20.1 | 5.8e-08 | 4.1e-03 | 7.5e-06 | 11 |
| root-finder rtol 1e-3, atol 1e-08, float32 | 20 + 0; 18 | 8.4 | 17.5 | 9.4e-08 | 2.8e-02 | 4.2e-05 | 52 |
| root-finder rtol 1e-3, atol 1e-07, float32 | 18 + 0; 18 | 8.8 | 19.2 | 4.8e-07 | 2.0e-01 | 3.5e-04 | 77 |
| root-finder rtol 1e-3, atol 1e-12, float64 | 30 + 0; 18 | 34.1 | 56.1 | 7.5e-09 | 1.1e-04 | 6.7e-08 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float64 | 25 + 0; 18 | 29.2 | 46.7 | 7.5e-09 | 1.3e-03 | 1.1e-06 | 3 |
| root-finder rtol 1e-3, atol 1e-09, float64 | 23 + 0; 18 | 25.4 | 46.3 | 1.6e-08 | 5.5e-03 | 7.2e-06 | 12 |
| root-finder rtol 1e-3, atol 1e-08, float64 | 20 + 0; 18 | 22.8 | 41.7 | 9.6e-08 | 3.0e-02 | 4.4e-05 | 56 |
| root-finder rtol 1e-3, atol 1e-07, float64 | 18 + 0; 18 | 20.2 | 38.4 | 4.8e-07 | 2.0e-01 | 3.5e-04 | 75 |

Peak resident memory rise over a forward and backward pass (whole encoder in float32, each in a fresh process): before:
3,148 MB; root-finder rtol 1e-3, atol 1e-12: 1,480 MB.

### 2.3a Untrained gains, as built: float32 parameters, the solve in each format

Source: `docs/generated/root_finder_measurement_float64_solve_init_gains_2026-12-02.json`; code `4413162` (the damped
iteration from `dbaa408`); 2026-12-02; gains init; batch 16 (32 seed columns); one thread. Reference: float64, rtol
1e-12, atol 1e-18, 52 evaluations, 775,216 entries above 1e-10.

| solver | evaluations (Anderson + fallback; adjoint) | forward s | forward and backward s | largest abs | largest rel | median rel | reach disagreements |
|---|---|---|---|---|---|---|---|
| damped iteration before the build, float32 | 10 rounds | 3.6 | 6.3 | 9.0e-04 | 2.1e+01 | 1.5e-01 | 45 |
| root-finder rtol 1e-3, atol 1e-12, float64 solve, float32 parameters | 23 + 0; 14 | 27.7 | 43.3 | 3.0e-08 | 2.5e-05 | 7.1e-08 | 0 |
| root-finder rtol 1e-3, atol 1e-12, Anderson memory 0, float64 solve, float32 parameters | 45 + 0; 23 | 37.0 | 55.3 | 4.9e-04 | 9.8e-04 | 7.8e-08 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float64 solve, float32 parameters | 20 + 0; 14 | 23.2 | 38.5 | 3.0e-08 | 3.3e-04 | 4.8e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, Anderson memory 0, float64 solve, float32 parameters | 38 + 0; 23 | 32.3 | 50.2 | 4.9e-04 | 9.8e-04 | 9.5e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-12, float32 solve, float32 parameters | 47 + 0; 14 | 23.6 | 28.6 | 7.6e-08 | 4.1e-05 | 1.7e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-12, Anderson memory 0, float32 solve, float32 parameters | 45 + 0; 23 | 14.3 | 22.2 | 4.9e-04 | 9.8e-04 | 1.9e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float32 solve, float32 parameters | 34 + 0; 14 | 16.2 | 23.0 | 7.6e-08 | 3.7e-04 | 6.6e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, Anderson memory 0, float32 solve, float32 parameters | 38 + 0; 23 | 12.7 | 21.2 | 4.9e-04 | 9.8e-04 | 1.0e-06 | 0 |

Peak resident memory rise over a forward and backward pass (parameters in float32, each in a fresh process): before:
2,401 MB; root-finder rtol 1e-3, atol 1e-12, float64 solve: 2,167 MB; root-finder rtol 1e-3, atol 1e-12, float32 solve:
1,378 MB.

### 2.3b Every gain at 0.85, as built: float32 parameters, the solve in each format

Source: `docs/generated/root_finder_measurement_float64_solve_gain085_2026-12-02.json`; code `4413162` (the damped
iteration from `dbaa408`); 2026-12-02; gains fixed:0.85; batch 16 (32 seed columns); one thread. Reference: float64,
rtol 1e-12, atol 1e-18, 56 evaluations, 775,126 entries above 1e-10.

| solver | evaluations (Anderson + fallback; adjoint) | forward s | forward and backward s | largest abs | largest rel | median rel | reach disagreements |
|---|---|---|---|---|---|---|---|
| damped iteration before the build, float32 | 13 rounds | 5.3 | 8.7 | 1.4e-03 | 3.0e+01 | 8.9e-02 | 93 |
| root-finder rtol 1e-3, atol 1e-12, float64 solve, float32 parameters | 30 + 0; 18 | 33.1 | 51.8 | 2.6e-08 | 1.1e-04 | 1.8e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-12, Anderson memory 0, float64 solve, float32 parameters | 55 + 0; 26 | 42.0 | 61.0 | 4.9e-04 | 9.8e-04 | 1.8e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float64 solve, float32 parameters | 25 + 0; 18 | 27.4 | 44.3 | 2.6e-08 | 1.3e-03 | 1.1e-06 | 3 |
| root-finder rtol 1e-3, atol 1e-10, Anderson memory 0, float64 solve, float32 parameters | 46 + 0; 26 | 36.4 | 53.5 | 4.9e-04 | 1.6e-03 | 1.2e-06 | 2 |
| root-finder rtol 1e-3, atol 1e-12, float32 solve, float32 parameters | 58 + 0; 18 | 27.9 | 36.8 | 5.8e-08 | 6.0e-05 | 2.6e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-12, Anderson memory 0, float32 solve, float32 parameters | 55 + 0; 26 | 16.5 | 26.1 | 4.9e-04 | 9.8e-04 | 2.7e-07 | 0 |
| root-finder rtol 1e-3, atol 1e-10, float32 solve, float32 parameters | 31 + 0; 18 | 14.5 | 23.4 | 5.8e-08 | 1.4e-03 | 1.4e-06 | 2 |
| root-finder rtol 1e-3, atol 1e-10, Anderson memory 0, float32 solve, float32 parameters | 46 + 0; 26 | 13.7 | 22.1 | 4.9e-04 | 1.6e-03 | 1.3e-06 | 2 |

Peak resident memory rise over a forward and backward pass (parameters in float32, each in a fresh process): before:
3,099 MB; root-finder rtol 1e-3, atol 1e-12, float64 solve: 2,167 MB; root-finder rtol 1e-3, atol 1e-12, float32 solve:
1,480 MB.

### 2.4 The zero-node fixtures and item 7's chain

Source: `docs/generated/root_finder_zero_node_fixtures_2026-12-02.json`; code `4413162`; 2026-12-02; rtol 1e-3 and the
caps at their defaults. Largest |h| over the nodes that are zero (exactly, or for real-valued gains).

| fixture | parameters | solve | atol | Anderson memory | settled | evaluations | node 3 | largest zero node |
|---|---|---|---|---|---|---|---|---|
| `zero_node_encoder` | float32 | float32 | 1e-12 | 5 | True | 38 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float32 | 1e-12 | 0 | True | 121 | 1.8e-16 | 8.2e-13 |
| `zero_node_encoder` | float32 | float32 | 1e-10 | 5 | True | 36 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float32 | 1e-10 | 0 | True | 53 | 4.7e-14 | 1.0e-10 |
| `zero_node_encoder` | float32 | float32 | 1e-09 | 5 | True | 31 | 1.1e-08 | 1.1e-08 |
| `zero_node_encoder` | float32 | float32 | 1e-09 | 0 | True | 49 | 7.5e-13 | 1.1e-09 |
| `zero_node_encoder` | float32 | float32 | 1e-08 | 5 | True | 24 | 6.4e-09 | 6.4e-09 |
| `zero_node_encoder` | float32 | float32 | 1e-08 | 0 | True | 45 | 1.2e-11 | 1.1e-08 |
| `zero_node_encoder` | float32 | float32 | 1e-07 | 5 | True | 21 | 2.8e-08 | 4.8e-08 |
| `zero_node_encoder` | float32 | float32 | 1e-07 | 0 | True | 41 | 1.9e-10 | 1.0e-07 |
| `zero_node_encoder` | float32 | float64 | 1e-12 | 5 | True | 29 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-12 | 0 | True | 58 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-10 | 5 | True | 27 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-10 | 0 | True | 53 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-09 | 5 | True | 25 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-09 | 0 | True | 49 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-08 | 5 | True | 23 | 3.6e-09 | 6.9e-09 |
| `zero_node_encoder` | float32 | float64 | 1e-08 | 0 | True | 45 | 1.2e-08 | 1.2e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-07 | 5 | True | 21 | 7.0e-08 | 7.8e-08 |
| `zero_node_encoder` | float32 | float64 | 1e-07 | 0 | True | 41 | 1.2e-08 | 1.0e-07 |
| `zero_node_encoder` | float64 | float64 | 1e-12 | 5 | True | 32 | 4.9e-13 | 1.3e-12 |
| `zero_node_encoder` | float64 | float64 | 1e-12 | 0 | True | 122 | 8.1e-16 | 6.9e-13 |
| `zero_node_encoder` | float64 | float64 | 1e-10 | 5 | True | 27 | 9.2e-12 | 1.0e-10 |
| `zero_node_encoder` | float64 | float64 | 1e-10 | 0 | True | 54 | 1.4e-13 | 7.5e-11 |
| `zero_node_encoder` | float64 | float64 | 1e-09 | 5 | True | 25 | 1.2e-10 | 6.5e-10 |
| `zero_node_encoder` | float64 | float64 | 1e-09 | 0 | True | 49 | 3.3e-12 | 1.3e-09 |
| `zero_node_encoder` | float64 | float64 | 1e-08 | 5 | True | 23 | 8.9e-09 | 1.5e-08 |
| `zero_node_encoder` | float64 | float64 | 1e-08 | 0 | True | 45 | 4.1e-11 | 1.2e-08 |
| `zero_node_encoder` | float64 | float64 | 1e-07 | 5 | True | 21 | 8.3e-08 | 8.8e-08 |
| `zero_node_encoder` | float64 | float64 | 1e-07 | 0 | True | 41 | 4.9e-10 | 1.1e-07 |
| `exact_zero_encoder` | float32 | float32 | 1e-12 | 5 | True | 110 | 1.2e-08 | 1.2e-08 |
| `exact_zero_encoder` | float32 | float32 | 1e-12 | 0 | True | 50 | 1.2e-08 | 1.2e-08 |
| `exact_zero_encoder` | float32 | float32 | 1e-10 | 5 | True | 105 | 1.2e-08 | 1.2e-08 |
| `exact_zero_encoder` | float32 | float32 | 1e-10 | 0 | True | 45 | 1.2e-08 | 1.2e-08 |
| `exact_zero_encoder` | float32 | float32 | 1e-09 | 5 | True | 7 | 3.5e-10 | 5.3e-10 |
| `exact_zero_encoder` | float32 | float32 | 1e-09 | 0 | True | 22 | 7.3e-10 | 1.3e-09 |
| `exact_zero_encoder` | float32 | float32 | 1e-08 | 5 | True | 5 | 1.0e-09 | 1.6e-09 |
| `exact_zero_encoder` | float32 | float32 | 1e-08 | 0 | True | 17 | 6.1e-10 | 4.5e-09 |
| `exact_zero_encoder` | float32 | float32 | 1e-07 | 5 | True | 5 | 1.0e-09 | 1.6e-09 |
| `exact_zero_encoder` | float32 | float32 | 1e-07 | 0 | True | 17 | 6.1e-10 | 4.5e-09 |
| `exact_zero_encoder` | float32 | float64 | 1e-12 | 5 | True | 5 | 0.0e+00 | 0.0e+00 |
| `exact_zero_encoder` | float32 | float64 | 1e-12 | 0 | True | 17 | 1.0e-17 | 1.0e-17 |
| `exact_zero_encoder` | float32 | float64 | 1e-10 | 5 | True | 5 | 0.0e+00 | 0.0e+00 |
| `exact_zero_encoder` | float32 | float64 | 1e-10 | 0 | True | 17 | 1.0e-17 | 1.0e-17 |
| `exact_zero_encoder` | float32 | float64 | 1e-09 | 5 | True | 5 | 0.0e+00 | 0.0e+00 |
| `exact_zero_encoder` | float32 | float64 | 1e-09 | 0 | True | 17 | 1.0e-17 | 1.0e-17 |
| `exact_zero_encoder` | float32 | float64 | 1e-08 | 5 | True | 5 | 0.0e+00 | 0.0e+00 |
| `exact_zero_encoder` | float32 | float64 | 1e-08 | 0 | True | 17 | 1.0e-17 | 1.0e-17 |
| `exact_zero_encoder` | float32 | float64 | 1e-07 | 5 | True | 5 | 0.0e+00 | 0.0e+00 |
| `exact_zero_encoder` | float32 | float64 | 1e-07 | 0 | True | 17 | 1.0e-17 | 1.0e-17 |
| `exact_zero_encoder` | float64 | float64 | 1e-12 | 5 | True | 5 | 3.7e-18 | 3.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-12 | 0 | True | 17 | 7.0e-19 | 1.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-10 | 5 | True | 5 | 3.7e-18 | 3.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-10 | 0 | True | 17 | 7.0e-19 | 1.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-09 | 5 | True | 5 | 3.7e-18 | 3.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-09 | 0 | True | 17 | 7.0e-19 | 1.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-08 | 5 | True | 5 | 3.7e-18 | 3.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-08 | 0 | True | 17 | 7.0e-19 | 1.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-07 | 5 | True | 5 | 3.7e-18 | 3.7e-18 |
| `exact_zero_encoder` | float64 | float64 | 1e-07 | 0 | True | 17 | 7.0e-19 | 1.7e-18 |

*A note of 3 December 2026 on 2.4.* Each fixture is one perturbation of one seed, under the default `total_in_degree`
normalisation, so the change of that day to the settle test (part 3) does not touch the table. The change of the same
day to the fallback under Anderson memory 0 does touch two rows: the 121 and 122 evaluations of `zero_node_encoder` at
atol 1e-12 with memory 0 were Anderson mixing's 60 and the fallback's 61 and 62, repeated from rest. Under memory 0 the
fallback now continues the plain relaxation (part 3, "The caps"), which visits the same states, so the same two rows
read 61 and 62 evaluations with the same values (rerun on 3 December 2026 on the code of that change).

The six-node chain of item 7's test (float32 parameters, defaults), settled state against 2,000 damped rounds in
float64:

| solve | evaluations | relative distance, whole state | largest relative distance at a node |
|---|---|---|---|
| float64 | 9 | 1.1e-03 | 1.9e-03 |
| float32 | 9 | 1.1e-03 | 1.9e-03 |

## 3. The settings the build runs on (engineering; every value provisional)

What the code does, with the value each setting has on the branch and why. None is in
`configs/registered_rules.json`. Each is a constant of `mechanistic_pathway_learning/models/linear_response_encoder.py`.
rtol, atol, the two caps and the solve's number format are also flags of `experiments/run_main_model.py`
(`--fixed-point-tolerance`, `--fixed-point-absolute-tolerance`, `--max-propagation-steps`, `--max-relaxation-steps` and
`--solve-dtype`). Anderson mixing's memory and regularization and the adjoint solve's tolerance and cap have no flag:
the trainer runs them at the constants. rtol and atol are the settle tolerance owed to the owner (9.157 (a)) and are
**provisional, pending the owner's ruling**. The numbers measured for that ruling are in part 2.

**The settle test** (`root_finder.settled_by_node`). A perturbation passes when, at every node and channel of its
state, |F(h) - h| <= rtol |h| + atol, F being the damped round (`propagation_round`). Under forward_cone a
perturbation's state is the sum of its seed columns, which is its response: the test reads that sum, and its verdict is
given to each of the perturbation's columns, which are frozen together, while Anderson mixing keeps its coefficients
per column. So a node that is zero in the response because two seeds' contributions cancel settles at atol, as a zero
within one column does. From 2 to 3 December 2026 the test read each seed column on its own, which left such a node at
the columns' own error, above the reach threshold of 9.158 (3) on the forward_cone fixtures of
`tests/test_linear_response_root_finder.py` that now test it. The state returned is F applied once more to the iterate
that passed, with the parameters attached for the implicit backward pass. Two properties of the test as built, both
arithmetic and not readings of a measurement:

- Every state the solve visits lies in the range of P, the extracellular pool's mean and the presence mask. P is a
  linear projection, so F(h) - h = d (G(h) - h), where G(h) = P(sum_r gain_r S_r h + u) is the undamped round. The test
  is therefore |G(h) - h| <= (rtol |h| + atol) / d on the steady-state equation's own residual, and with d = 0.5 it holds
  that residual to twice rtol. The damping does not move the fixed point, but it scales the test.
- It bounds the change of one round, not the distance to the fixed point. For a contraction of factor q in the max
  norm the distance is at most the change divided by (1 - q), so at a node the distance can exceed rtol |h|.

**rtol = 1e-3** (`DEFAULT_FIXED_POINT_TOLERANCE`, `--fixed-point-tolerance`) is item 7's registered number, read per
node. **atol = 1e-12** (`DEFAULT_FIXED_POINT_ABSOLUTE_TOLERANCE`, `--fixed-point-absolute-tolerance`) is the first value
measured, below decision 9.158 (3)'s reach threshold of 1e-10. Both wait on the owner.

**The number format: float64** (`DEFAULT_SOLVE_DTYPE`, `--solve-dtype`), by the owner's ruling of 2 December 2026,
"(b) float64 and keep 1e-10", as relayed by the session. The solve runs in float64 whatever format the parameters are
in, and the parameters stay in their own format:

- *What is in float64.* Forward: the state the map reads and writes, Anderson mixing's history and the settle test.
  Backward: the adjoint and its transposed products.
- *How the map is computed.* Its coefficients (gains, divisors, gates and weights) are computed in the parameters'
  format and promoted exactly into the solve. The stored adjacency is copied to float64 for the product.
- *Why the response is cast back at the end.* It returns to the parameters' format at the end of `response()`, after
  the seed columns are summed and the bottleneck and the pH and store weights are applied, because those steps can
  cancel too. The cast does not bring back the arithmetic's error: float32 holds a small value to its relative
  precision, so a node at 1e-12 is read at 1e-12.
- *The other options.* `--solve-dtype parameters` solves in the parameters' format, as every run before the ruling
  did. A set number of rounds (the transient reading) runs in the parameters' format, bit for bit as before the build.

**What the float64 solve removes, and what it does not.** This corrects the reading that was put to the owner. The
1.2e-8 at the zero node of `zero_node_encoder` was read as a floor of float32 arithmetic in the solve. It is not. That
fixture is zero only when gain_a = gain_b ** 2 exactly, which float32 gains cannot hold. Under float32 parameters its
node 3 really is about 1.25e-8 in the model those parameters define, and the float64 solve finds exactly that.

- *Removed:* the rounding of the arithmetic. A node that is exactly zero under the parameters themselves
  (`exact_zero_encoder`) settles at 1.2e-8 in a float32 solve and at 0 in a float64 one (part 2, table 2.4).
- *Not removed:* the rounding of the parameters. A zero that holds only for real-valued gains needs float64 parameters
  as well.

The session has put this to the owner, and the parameters' format is unchanged unless the owner asks for float64
parameters.

**The caps.**

- *Anderson mixing: 60 map evaluations* (`DEFAULT_MAX_PROPAGATION_STEPS`, `--max-propagation-steps`), the cap the
  damped iteration had. It stays at 60 because the trainer's one flag sets both this cap and the message-passing
  encoder's round cap (`max_message_passing_rounds`). Message passing keeps item 7's rule as registered, and raising
  the cap would change its runs too. The headroom under 60 is small: on the synthetic graph of part 2, Anderson mixing
  took 47 evaluations at the untrained gains and 58 at every gain 0.85 (whole encoder in float32, atol 1e-12), and 23
  and 30 in the default, float32 parameters with a float64 solve (part 2, 2.3; measured with the settle test per seed
  column, see the note of 3 December 2026 in part 2). A graph that contracts more slowly sends more columns to the
  fallback, and the run record shows them.
- *The plain relaxation after it: 300 map evaluations* (`DEFAULT_MAX_RELAXATION_STEPS`, `--max-relaxation-steps`; 60
  in the build's first commits). A column reaches the fallback only when Anderson mixing has not settled it, and the
  plain relaxation from rest is the solver here with a convergence bound:
  - With every row of sum_r |S_r| at most one and the gains under the 0.9 clamp (the module docstring's bound), a damped
    round contracts by at most (1 - d) + 0.9 d = 0.95 in the max norm.
  - So after k rounds from rest a column is within 0.95^k of its largest settled value: 0.046 at 60 rounds and 2.1e-7
    at 300.
  - At 300 that is below rtol at every node whose value is at least 2.1e-4 of the largest.
  - The cost falls only on the columns that reach the fallback, and a column still unsettled after it is reported as
    before.
  - With Anderson memory 0, Anderson mixing is itself the plain relaxation from rest, so the fallback continues it from
    its next round instead of repeating it from rest (since 3 December 2026; before then it restarted from rest and
    repeated the first 60 evaluations).

**Anderson mixing: memory 5, regularization 1e-8** (`DEFAULT_ANDERSON_MEMORY`, `DEFAULT_ANDERSON_REGULARIZATION`). These
set how fast a solve settles, not where, since a column is accepted only by its settle test. In a sweep on a 5,000-node
synthetic graph they were the quickest, or within about 30 per cent of the quickest (2 December 2026, code `7978361`;
the data are in `docs/generated/root_finder_mixing_sweep_2026-12-02.json` and the table in
`docs/drafts/root_finder_build.progress.md`, step 5a). The exception was a float32 solve at atol 1e-12, where memory 2
was quickest and no setting beat the plain relaxation by much. On the 50,000-node graph, in the default float64 solve
at atol 1e-12, memory 5 took 23 and 30 evaluations (untrained gains, every gain 0.85) against the plain relaxation's
45 and 55 (part 2, 2.3). Both the sweep and these counts were measured with the settle test per seed column (the note
of 3 December 2026 in part 2). The Gram matrix and the mixing coefficients are computed in float64.

**The adjoint solve** (`DEFAULT_ADJOINT_TOLERANCE`, `DEFAULT_ADJOINT_MAX_ITERATIONS`) stops at a relative change of 1e-5
per column in the max norm, after at most 200 evaluations. An adjoint that does not settle stops the run with a
RuntimeError, because a gradient from an unsettled adjoint would be wrong with no sign of it.

**What a run records**:
- `propagation_steps_taken`: the last call's map evaluations.
- `propagation_settled`: whether the last call settled every perturbation.
- `propagation_calls` and `propagation_unsettled_calls`: cumulative over the run.
- `propagation_reached_the_cap`: true if any call left a perturbation unsettled.

The last call's solve record gives the evaluations of each solver and the columns each settled. For an unsettled call
it also gives the largest change at a node over its allowance, which the RuntimeWarning repeats.

## 4. What else describes the damped iteration as built (listed, not edited)

Found by searching the living documents for the iteration, its stopping rule and its caps on 2 December 2026. None is
edited by the build; correcting them is the session's.

- **`docs/preregistration.md`.**
  - Item 7 itself (part 1).
  - Item 37f's closing text, "the damped iteration in use needs the divisor to converge", and decision 9.157's note
    inside it. The root-finder is now what is in use, and it needs the divisor for the same reason (a contraction), so
    the reason stands with a new subject.
  - Item 37's closing paragraph and item 40 (6). They predate 9.157 (b), and `main` has since added to each a note that
    9.157 moved the `normalisation` rule's withdrawal to the commit that puts saturation inside the loop (commit
    `bae899e`), so they now read consistently with it.
  - Item 24's note that item 7 "is met by the linear-response encoder only" stays true, with the rule amended.
- **`docs/study_sheet.md`** (the Markdown copy of the owner's Claude Docs study sheet, which is the one to correct): the
  opening summary ("as built, the fixed point of a damped linear operator"), the pipeline lead ("settles, as built,
  through one damped linear operator"), the equations table's "Fixed point" row ("as built. Item 37f (not built)
  replaces this damped iteration with a root-finder"), concept 1, "The fixed point, as built" ("As built, the linear
  encoder repeats one update until the state stops moving: damping d = 0.5, the input re-added every round, tolerance
  1e-3, at most 60 rounds"), and "Item 37f's root-finder (registered 23 November 2026, not built) gives up that closed
  form" (the root-finder is now built on the linear map, which keeps its closed form; what gives it up is 37f's
  saturation).
- **`docs/nonlinearity_inventory.md`**, the fixed-point update: "tolerance 1e-3, at most 60 rounds".
- **`docs/figures.md`**, the model-pipeline figure's text "point (tolerance 0.001, at most 60 rounds)", and the figure
  itself, drawn by `experiments/make_explanatory_figures.py` (its label "linear response, to a fixed point (tolerance
  1e-3, at most 60 rounds)" now reads the root-finder's rtol and Anderson mixing's cap; not changed by the build, since
  changing it regenerates a committed figure).
- **`docs/open_decisions.md`**:
  - Decision 9.81's row (a record): "The gradient is taken by backpropagation through the unrolled loop
    (`LinearResponseEncoder.response`, at most 60 rounds)". The gradient is now implicit.
  - Decision 9.157's status still reads "not built; owed with the build: the amendment of item 7 and the settle
    tolerance".
  - Its row cites code `341e044` for the float64 solve's cost. After the rebase that commit is `c333de9`, with the same
    files.
- **`docs/research_summary.md`**: its rows of 10 and 12 October 2026 on the propagation window are dated history and
  stay as they are; it holds no current statement of the damped iteration, and gains a row for the build if the session
  records one there.
- **The study sheet's registry** (`configs/study_sheet_diagrams.json`) names `mechanistic_pathway_learning/models/
  linear_response_encoder.py` but not the new `mechanistic_pathway_learning/models/root_finder.py` for the diagrams
  and passages that depict the fixed point; CLAUDE.md asks that an entry list every code file its diagram depicts.

