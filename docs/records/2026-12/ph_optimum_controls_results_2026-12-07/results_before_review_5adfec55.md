# pH-optimum planted controls 2 and 3 (decision 9.135): results

Engineering pass, 7 December 2026. Criteria committed before the first run in `eb838355`. Branch `ph-controls-1207` (local, not pushed), worktree
`/home/user/perturbation-symptom-modules/.claude/worktrees/wf_3b89a48a-18f-1`. Script
`experiments/ph_optimum_planted_controls.py`, tests `tests/test_ph_optimum_planted_controls.py`. Small planted worlds only:
no real symptom label is read and no real graph is loaded. The numbers below are measured on planted worlds built by the
script, not on any release of the project's graph. Nothing here interprets a result for a decision.

Naming. The brief's Control 2 (output Jacobian and mirror check) is the Fable report's C1, and the brief's Control 3
(planted recovery with a null world) is the report's C2 (`E_identifiability_control.md`, section 6).

## Criteria stated before the run

Proposed by the session's brief of 7 December 2026, **not ruled by the owner**. Copied word for word, and committed in
the script's docstring before the first run:

- Control 2: if the (centre, width) pair has rank one, or the mirror changes no output, for most proteins of a world, the pair is
  not identifiable there and the centre would be frozen (at rest, or the weight normalised at rest) for those proteins.
- Control 3: if side-of-rest accuracy in world A is near one half, or the drift of learned centres from rest in world B is as large
  as the recovered offsets in world A, the learned centre is not recovering an optimum.

This pass (engineering, on Opus 5.5) does not set the measured numbers against these criteria: interpreting a
measurement for a decision is research under the repository's rules, and is left to a Fable pass or the owner. The
tables carry the columns the criteria name ("rank <= 1 or mirror-blind"; side-of-rest accuracy; world B drift beside
world A's offsets), and the facts listed under each control say where a column's level is set by construction.

## Code and runs

- Code: control 3 ran from commit `81543e45` and control 2 from commit `d54b86c6`, both on `ph-controls-1207` (the
  criteria commit `eb838355` precedes both). Between them, `9835b068` adds control 2's implicit-function-theorem
  Jacobian for the inside-the-solve live arms and per-part saving, and moves the message function to module level
  without changing what `settle` computes, so control 3's fits are the same computation at either commit; `28e9d131`
  changes the summary table only; `d54b86c6` adds a second gate-span reading (the protein node's gates beside its
  reactions', deviation 16). Two earlier control 2 runs were stopped and nothing from them is reported: one from
  `81543e45`, which differentiated forward through every damped step, after 52 of 216 configurations, because it would
  have taken about three hours on the loaded machine and saved nothing until its end (`control2_stopped_81543e45.log`);
  and one from `9835b068` after 3 of 6 parts, to add the second gate reading (`control2_stopped_9835b068.parts/`).
  After both runs began, `0f4d6be9` made control 3 keep each fit on disk as it finishes (a guard after the container
  killed another session's process for lack of memory; it changes no fit), and `3fc599ea` corrected control 3's
  summary for fits that end non-finite (reporting only). `5adfec55` is the branch head (after `3fc599ea` it changes the module docstring only); the control 2 tables were
  written at `d54b86c6` and are byte-identical when written at `3fc599ea`; the control 3 tables were written at
  `3fc599ea`.
  Runs of 7 December 2026, single-threaded processes (`--threads 1`, three processes per control) on a shared
  four-core container whose load stood between 3 and 20 from other sessions' work, so the wall times below are upper
  bounds on what the arms cost on an idle machine.
- `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control2 --world-seeds 0 1 2 --jobs 3` (heads
  untrained and planted; seeds c = r_p, r_p + 1, r_p - 1; s = 1.5)
- `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control3 --world-seeds 0 1 2 --jobs 3` (300 steps, Adam
  0.05 on centres and width logits, 0.02 on gain logits, cosine to 1%, held-out share 0.25)
- Raw output: `control2.json` (its parts in `control2.parts/`), `control3.json`, the world descriptions `world_0.json` to `world_2.json`, all in this
  directory (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/`).

## The planted worlds (world seeds 0, 1, 2; code `81543e45`)

Five compartments, resting pH from `graph/compartment_resting_ph.py`: cytosol 7.2, mitochondrion 8.0, lysosome 4.7,
Golgi 6.4, peroxisome 7.0, each with its own proton node (a currency node: receives, does not send).

| world seed | genes | proteins | reactions | metabolites | stated edges | propagating entries | catalysis slots | isozyme reactions | perturbations (single / two-gene) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 53 | 53 | 93 | 40 | 460 | 595 | 85 | 4 | 240 (106 / 134) |
| 1 | 53 | 53 | 92 | 40 | 488 | 630 | 84 | 4 | 240 (106 / 134) |
| 2 | 53 | 53 | 91 | 40 | 468 | 599 | 83 | 4 | 240 (106 / 134) |

pH-weighted proteins per group (the same in every seed by construction): **one** resting value 25 (5 pumps, 16
enzymes, 4 isozyme partners), **two** 12, **three or more** 10; 47 in all. The other 6 proteins are transcription
factors and carry no pH weight. Every protein's field also moves under perturbations of other genes (factors and
signalling edges), as in v5.

How far each compartment's pH moves under the live arm's sensitivity (largest |sensitivity x proton deviation| over
the world's perturbations set to 0.9; shifts in pH units on the unweighted field; counts of the 240 perturbations):

| seed | compartment (rest) | below 1e-9 | [1e-9, 0.01) | [0.01, 0.1) | [0.1, 0.5) | >= 0.5 | largest acidifying / alkalinising |
|---|---|---|---|---|---|---|---|
| 0 | c (7.2) | 0 | 220 | 7 | 10 | 3 | -0.279 / +1.000 |
| 0 | m (8.0) | 11 | 138 | 67 | 22 | 2 | -0.279 / +1.000 |
| 0 | l (4.7) | 5 | 199 | 21 | 11 | 4 | -0.279 / +1.000 |
| 0 | g (6.4) | 7 | 201 | 29 | 1 | 2 | -0.279 / +1.000 |
| 0 | x (7.0) | 15 | 185 | 30 | 5 | 5 | -0.279 / +1.000 |
| 1 | c (7.2) | 0 | 182 | 25 | 27 | 6 | -0.279 / +0.881 |
| 1 | m (8.0) | 4 | 162 | 49 | 20 | 5 | -0.279 / +0.993 |
| 1 | l (4.7) | 0 | 130 | 71 | 37 | 2 | -0.273 / +1.000 |
| 1 | g (6.4) | 6 | 193 | 27 | 11 | 3 | -0.279 / +1.000 |
| 1 | x (7.0) | 10 | 195 | 14 | 18 | 3 | -0.279 / +0.999 |
| 2 | c (7.2) | 9 | 188 | 31 | 8 | 4 | -0.279 / +0.983 |
| 2 | m (8.0) | 14 | 112 | 95 | 15 | 4 | -0.279 / +0.863 |
| 2 | l (4.7) | 44 | 108 | 75 | 10 | 3 | -0.279 / +1.000 |
| 2 | g (6.4) | 15 | 135 | 54 | 33 | 3 | -0.279 / +1.000 |
| 2 | x (7.0) | 6 | 156 | 54 | 22 | 2 | -0.243 / +1.000 |

Largest shift over all five compartments, per perturbation: seed 0: 104 below 0.01, 77 in [0.01, 0.1), 43 in
[0.1, 0.5), 16 at 0.5 or more; seed 1: 76 / 71 / 75 / 18; seed 2: 55 / 111 / 58 / 16. The graph is connected
through transport and signalling, so on the exact solve almost every perturbation moves every proton node by some
nonzero amount; most by less than 0.01 pH. The largest shifts are the pumps' losses (alkalinising, up to +1 pH); the
logarithm caps the matching gains at -0.28 pH (a fraction of +0.9).

## How the build reads the brief: choices made here, and deviations

Each of these is a choice of this build, stated so that a reader can weigh the numbers; none is a ruling.

1. **The propagation is a compact float64 copy in the script, on one channel**, not the package's
   `LinearResponseEncoder` (putting the weight inside the solve would have meant copying its loop).
   `tests/test_ph_optimum_planted_controls.py::test_the_unweighted_field_is_where_the_package_encoder_settles` checks that
   with the weight off it settles where `LinearResponseEncoder.response` does (total_in_degree, decision 4.11 weights,
   derived depletes_substrate, non-propagating protons), to float32 tolerance. The package runs several channels with
   per-channel gains and a channel expansion; this copy has one channel and no output gate.
2. **The head is the noisy-OR head's form with a deterministic gate** (sigmoid of a logit) instead of a sampled hard
   concrete gate, so that Jacobians are defined. The *untrained* head (the brief's) takes the package's
   `HardConcreteNodeGate` as constructed (log-alpha -1 and its default noise 0.01, expected gate). On one channel its
   gates are nearly equal on every node, so it reads little more than each module's sum of the field; a first build
   with exactly equal gates gave rank one for every inside-the-solve pair for that reason alone (development finding,
   step 4 of the progress log). Control 2 is therefore also run with the **planted head** (sparse supports, gates in
   (0.5, 0.95), off-support gates sigmoid(-6)), which is not in the brief.
3. **Deviation inert** is d = 0 exactly, not a reproduction of "deviations of order 1e-11", which is a code comment's
   figure with no graph version (verify K7 ii). **Deviation live** fixes the sensitivity per compartment from the
   planted world (largest fraction 0.9) in both the planted and the fitted model; the sensitivity is not learned, so
   verify item M2's confound (slope times a learned per-compartment sensitivity) is **not exercised**.
4. **Where the weight sits.** Post-loop: on the settled field of each catalysed reaction node only (as built the
   compartment weight multiplies every node of the compartment; a per-protein weight has no meaning on a metabolite).
   A reaction's weight, post-loop and in the node-attached arm, is the mean of its catalysts' weights. In the
   edge-attached arm the weight multiplies the catalysis message (gain x share x weight x protein field) and is not
   renormalised as a share; in the node-attached arm it multiplies every message into the reaction.
5. **9.57-style edge gates** are put on every stated edge, metabolic ones included (the built layout leaves Human-GEM's
   metabolic edges ungated), enter as a share of the target's gated in-degree as in the encoder, start at 0.5 and carry
   no prior penalty: the most absorbing version.
6. **World B's null is planted per (protein, compartment)**: one shared centre cannot sit at the rest of two
   compartments, so for proteins in several compartments the planted curve is centred at each compartment's own rest
   (the as-built centring) and the shared-centre fit is misspecified there. "B clean" (no gain differences) is run as
   the baseline for the drift that label noise and that misspecification produce. World B's gain differences are a
   factor U(0.3, 1.0) on every stated edge (derived edges take their parent's), so they also lower the overall gain.
7. **r_p**, the protein's resting value, is the mean of its compartments' values for a protein in several; control 2's
   seeds are c = r_p and r_p +/- 1, and its mirror is taken about **each** compartment's rest, the smallest of the
   resulting largest output changes reported (one mirror that changes nothing is enough to make the pair ambiguous).
   At c = r_p a one-compartment protein's mirror is itself, so its mirror reading there is trivially zero.
8. **Fits** start every centre at r_p +/- 0.05 (sign at random, independent of the planted side), because a centre at
   exactly rest has no gradient under the raw form; widths at 1.5; relation gains learned from the planted values; the
   head fixed at its planted values except the per-node gate when that switch is on; 300 full-batch Adam steps with a
   cosine schedule (a trial with a fixed rate let the training loss rise between 300 and 1,000 steps). World A's
   planted widths are drawn from U(0.8, 2.6), inside the S3a bounds; offsets from r_p are U(0.5, 1.5) on a random side.
9. **World A with expected labels** (the planted probabilities as soft targets, the infinite-data limit) is added
   beside the Bernoulli labels the brief asks for, to separate what the labels' noise hides from what the form hides.
10. **Non-convergence is reported, not hidden.** Inside the solve with the weight normalised and the deviation live,
    some perturbations do not settle: at seed 0 with c = r_p + 1, 16 of 240 kept a relative change near 0.41 per step
    with a bounded field after 3,000 damped steps (a sustained oscillation). Control 2 leaves a perturbation out when it
    does not settle within 1,000 steps at the seed; control 3 gives no label to a perturbation whose planted state does
    not settle within 3,000 steps and leaves out of a step's loss one that does not settle within 400 under the current
    fit. Every such count is in the tables.
11. **Groups** are by number of distinct resting values; in these worlds every compartment has its own value, so the
    groups are one, two, and three or four compartments.
12. **Control 2's Jacobian** is taken by forward-mode differentiation where the fixed point is an exact solve (every
    post-loop arm, and the inside arms with the deviation inert), and by the implicit function theorem at the fixed
    point where the solve is iterated (inside, live): dh/dtheta = (I - dG/dh)^-1 dG/dtheta per perturbation, G the
    undamped map, whose fixed point the damped iteration reaches. A test checks it against forward-mode differentiation
    through enough damped steps to settle. The brief names neither; the implicit form is the derivative of the fixed
    point itself, and the stepped form was too slow on the loaded machine (deviation 14).
13. **Control 2's per-protein readings** (the two norms, the rank, the singular-value ratio, the mirror's largest output
    change for each compartment, the counts of perturbations moved, the rank beyond the gate columns, in two readings: deviation 16) are in
    `control2.json` for every protein; the tables give their medians and shares by group, averaged over the three world
    seeds.
14. **Wall time.** The brief asks for minutes per arm. On this machine (load 3 to 20 from other sessions' work, four
    cores) a control 3 fit of an inside-the-solve live arm took 250 to 665 s on average per arm (the longest single
    fit 2,002 s), and each arm has 18 fits (three world seeds, six fits each), so those four arms took 75 to 200
    minutes each, not minutes; every other arm's fits took 5 to 12 s on average (the longest 21 s), 1.6 to 3.6 minutes per arm. Control 2 took
    10 to 45 minutes per arm (18 configurations). The seconds columns give the mean per configuration or per fit;
    development timings on a less loaded machine were about seven times shorter (progress log, step 4).
15. **M4's ablation** sets every fitted centre to r_p (for a protein in several compartments, the mean of their rests)
    after the world A fit, keeping the fitted widths, gains and gates, and reads the held-out loss again (column
    "centres set to rest (M4)" beside "fitted"); the change is the difference of the two.
16. **Which gates the pair is read against.** The brief asks for the head's per-node gate Jacobian columns beside the
    pair without naming the nodes. The build first took the gates of the reaction nodes the protein's weight sits on.
    With the deviation inert, a static weight inside the solve changes every field by a fixed vector times the field it
    multiplies: the reaction's own field for the node-attached weight, the protein's own field for the edge-attached
    one (the derivative of (I - A)^-1 u in one row or entry of A). So the node arm's pair lies in its reactions' gate
    span, and the edge arm's needs the protein node's gates. Both readings are reported ("reactions / reactions and
    protein"), and a test checks the algebra on the small world. This was found by reading the stopped run's parts
    (progress log, step 8), before any reported number.
17. **Tests and pushing.** Only `tests/test_ph_optimum_planted_controls.py` was run, as the brief says (22 passed at
    `3fc599ea` and again at `5adfec55`, 4 s on the idle machine); the repository's full suite was not run, and the branch is not pushed or merged.
18. **Non-finite fits are reported as they ended.** The inside-the-solve normalised live node-attached arm's Bernoulli
    fits diverged (control 3 facts below). The fit has no guard against a step that makes the iteration diverge (no
    step rejection, no clipping), so the result is the arm's behaviour under this fit, as the brief's "report
    non-convergence" asks; a guarded fit would be a change of method and was not run.

## Control 2: output Jacobian and mirror check (code `d54b86c6`, run 7 December 2026)

Run of 7 December 2026, started 17:08:30 UTC, 5,886 s in all (three processes); 216 configurations (3 world seeds x 2
heads x 12 arms x 3 seeds of the centre), each over every pH-weighted protein of its world (47). Raw output
`control2.json`; the tables are `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py summarise control2.json`
at `d54b86c6`, copied unchanged. Each cell is the mean over the three world seeds of a per-world median or share over
the group's proteins. Columns:

- **median norm dP/dc, dP/ds**: the Euclidean norm, over every (perturbation, symptom) output, of the derivative of the
  symptom probability in c_p and in s_p.
- **rank 0 / 1 / 2**: share of the group's proteins whose two columns, each scaled to unit norm (a column below 1e-12
  dropped as zero), have that many singular values above 1e-7. **median sigma2/sigma1**: the smaller over the larger
  singular value (0 where a column is zero).
- **mirror-blind**: share of proteins for which replacing c_p by its mirror about some compartment's rest changes no
  output by more than 1e-12; **median largest mirror change**: the median over proteins of the smallest, over the
  protein's compartments, of the largest output change under that mirror.
- **rank <= 1 or mirror-blind**: the share the stated criterion for control 2 names.
- **pair inside gate span**: share of proteins whose two columns add no rank beyond the head's per-node gate columns of
  the protein's reaction nodes, and of those nodes together with the protein's own node (deviation 16).
- **median perturbations moved**: the median over proteins of the number of perturbations (of 240, less those left
  out) with some symptom's |dP/dc_p| above 1e-6 and above 1e-4.
- **unsettled perturbations left out**: the largest, over the three world seeds, number of perturbations whose iteration
  did not settle within 1,000 damped steps at the seed (only the normalised, live, inside-the-solve arms have any).
- **seconds**: mean wall time of one configuration (all 47 proteins, mirrors included) on the loaded machine.

Facts that bear on reading the tables, measured, not interpreted:

- At c = r_p a one-compartment protein's mirror is c itself, so its mirror reading is zero by construction (deviation
  7). The same holds for a protein whose r_p equals one of its compartments' rests: proteins in cytosol, mitochondrion
  and Golgi (7.2, 8.0, 6.4; mean 7.2), which world seeds 1 (one protein) and 2 (two) have among their three-or-more
  group; that is the 0.10 mirror-blind share of that group at c = r_p.
- At c = r_p the raw weight has zero derivative in c and s for a one-compartment protein with the deviation inert
  (rank 0); the normalised weight with the deviation inert has zero derivative everywhere (rank 0 in every group and
  seed), as the tests' algebra says.
- Unsettled perturbations (left out), normalised live arms inside the solve: at c = r_p + 1, 16 / 18-19 / 18-20 of 240
  in world seeds 0 / 1 / 2 (edge / node); at c = r_p, 5 in world seed 1 only; at c = r_p - 1, 1 in world seed 1 only.
  The same perturbations are left out under both heads.
- Wall time per arm (18 configurations each): post-loop arms 16-20 min; inside inert arms 10-23 min; inside live arms
  26-45 min (the raw edge arm the longest at 150 s per configuration).

<!-- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/control2.json: code d54b86c6, run 2026-12-07 17:08:30 UTC -->

Control 2, untrained head, seed c = r_p +0, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 57.6 |
| post_loop/raw/inert/own_field | two | 12.0 | 3.1e-04 | 0.003 | 0.00 | 0.00 | 1.00 | 0.841 | 0.00 | 5.8e-04 | 0.00 | 1.00 / 1.00 | 118.5 / 0.0 | 0 | 57.6 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.002 | 0.009 | 0.00 | 0.00 | 1.00 | 0.125 | 0.10 | 6.9e-05 | 0.10 | 1.00 / 1.00 | 143.8 / 5.3 | 0 | 57.6 |
| post_loop/raw/live/own_field | one | 25.0 | 4.8e-04 | 9.8e-05 | 0.00 | 0.00 | 1.00 | 0.434 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 21.7 / 0.7 | 0 | 65.3 |
| post_loop/raw/live/own_field | two | 12.0 | 5.2e-04 | 0.003 | 0.00 | 0.00 | 1.00 | 0.711 | 0.00 | 5.7e-04 | 0.00 | 0.00 / 0.00 | 116.5 / 0.5 | 0 | 65.3 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.003 | 0.009 | 0.00 | 0.00 | 1.00 | 0.146 | 0.10 | 1.1e-04 | 0.10 | 0.00 / 0.00 | 145.8 / 5.7 | 0 | 65.3 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 43.7 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 43.7 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 43.7 |
| post_loop/normalised/live/own_field | one | 25.0 | 4.8e-04 | 9.7e-05 | 0.00 | 0.00 | 1.00 | 0.413 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 21.7 / 0.7 | 0 | 61.3 |
| post_loop/normalised/live/own_field | two | 12.0 | 5.7e-04 | 3.1e-04 | 0.00 | 0.00 | 1.00 | 0.386 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.00 | 38.2 / 0.8 | 0 | 61.3 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 8.6e-04 | 0.00 | 0.00 | 1.00 | 0.464 | 0.10 | 6.0e-05 | 0.10 | 0.00 / 0.00 | 48.7 / 2.3 | 0 | 61.3 |
| inside/raw/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 78.3 |
| inside/raw/inert/edge | two | 12.0 | 2.8e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.007 | 0.00 | 6.7e-04 | 0.00 | 0.00 / 1.00 | 10.2 / 0.0 | 0 | 78.3 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.001 | 0.10 | 6.7e-05 | 0.10 | 0.00 / 1.00 | 11.0 / 6.0 | 0 | 78.3 |
| inside/raw/live/edge | one | 25.0 | 5.9e-04 | 4.1e-05 | 0.00 | 0.00 | 1.00 | 0.399 | 1.00 | 0.000 | 1.00 | 0.00 / 0.16 | 7.7 / 0.7 | 0 | 137.4 |
| inside/raw/live/edge | two | 12.0 | 5.9e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.270 | 0.00 | 6.7e-04 | 0.00 | 0.00 / 0.14 | 10.5 / 1.3 | 0 | 137.4 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.104 | 0.10 | 1.1e-04 | 0.10 | 0.00 / 0.30 | 11.0 / 6.0 | 0 | 137.4 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 73.3 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 73.3 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 73.3 |
| inside/normalised/live/edge | one | 25.0 | 5.7e-04 | 4.1e-05 | 0.00 | 0.00 | 1.00 | 0.384 | 1.00 | 0.000 | 1.00 | 0.00 / 0.17 | 8.0 / 0.7 | 5 | 137.9 |
| inside/normalised/live/edge | two | 12.0 | 6.1e-04 | 2.5e-04 | 0.00 | 0.00 | 1.00 | 0.361 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.14 | 9.3 / 0.8 | 5 | 137.9 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.001 | 0.00 | 0.00 | 1.00 | 0.416 | 0.10 | 7.6e-05 | 0.10 | 0.00 / 0.30 | 9.0 / 2.3 | 5 | 137.9 |
| inside/raw/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 84.8 |
| inside/raw/inert/node | two | 12.0 | 4.1e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.433 | 0.00 | 5.7e-04 | 0.00 | 1.00 / 1.00 | 117.3 / 0.5 | 0 | 84.8 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.082 | 0.10 | 8.7e-05 | 0.10 | 1.00 / 1.00 | 140.5 / 6.2 | 0 | 84.8 |
| inside/raw/live/node | one | 25.0 | 5.1e-04 | 7.5e-05 | 0.00 | 0.00 | 1.00 | 0.537 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 18.0 / 0.7 | 0 | 162.6 |
| inside/raw/live/node | two | 12.0 | 6.7e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.436 | 0.00 | 5.7e-04 | 0.00 | 0.00 / 0.00 | 116.3 / 1.2 | 0 | 162.6 |
| inside/raw/live/node | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.156 | 0.10 | 1.2e-04 | 0.10 | 0.00 / 0.00 | 142.5 / 6.7 | 0 | 162.6 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.9 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.9 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.9 |
| inside/normalised/live/node | one | 25.0 | 5.1e-04 | 7.5e-05 | 0.00 | 0.00 | 1.00 | 0.494 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 22.3 / 0.7 | 5 | 88.5 |
| inside/normalised/live/node | two | 12.0 | 5.7e-04 | 2.8e-04 | 0.00 | 0.00 | 1.00 | 0.377 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 40.0 / 0.8 | 5 | 88.5 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.001 | 0.00 | 0.00 | 1.00 | 0.501 | 0.10 | 7.5e-05 | 0.10 | 0.00 / 0.00 | 50.0 / 2.3 | 5 | 88.5 |

Control 2, untrained head, seed c = r_p +1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 3.5e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 95.3 / 10.0 | 0 | 65.2 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.005 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 120.8 / 7.7 | 0 | 65.2 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.007 | 0.008 | 0.00 | 0.00 | 1.00 | 0.017 | 0.00 | 1.7e-04 | 0.00 | 1.00 / 1.00 | 149.8 / 9.5 | 0 | 65.2 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.020 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 94.0 / 10.0 | 0 | 49.7 |
| post_loop/raw/live/own_field | two | 12.0 | 0.005 | 0.005 | 0.00 | 0.00 | 1.00 | 0.044 | 0.00 | 4.1e-04 | 0.00 | 0.00 / 0.00 | 121.0 / 7.5 | 0 | 49.7 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.007 | 0.008 | 0.00 | 0.00 | 1.00 | 0.052 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 149.7 / 9.7 | 0 | 49.7 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 54.7 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 54.7 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 54.7 |
| post_loop/normalised/live/own_field | one | 25.0 | 6.5e-04 | 6.7e-04 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.0 / 0.3 | 0 | 48.7 |
| post_loop/normalised/live/own_field | two | 12.0 | 6.1e-04 | 0.001 | 0.00 | 0.00 | 1.00 | 0.136 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 38.5 / 1.3 | 0 | 48.7 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.233 | 0.00 | 2.2e-04 | 0.00 | 0.00 / 0.00 | 50.3 / 2.7 | 0 | 48.7 |
| inside/raw/inert/edge | one | 25.0 | 0.006 | 0.004 | 0.00 | 1.00 | 0.00 | 1.8e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.0 | 0 | 74.8 |
| inside/raw/inert/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 1.5e-04 | 0.00 | 3.9e-04 | 0.00 | 0.00 / 1.00 | 10.7 / 8.7 | 0 | 74.8 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.008 | 0.010 | 0.00 | 0.00 | 1.00 | 2.9e-04 | 0.00 | 2.0e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 9.7 | 0 | 74.8 |
| inside/raw/live/edge | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.011 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.16 | 9.7 / 8.7 | 0 | 152.6 |
| inside/raw/live/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.016 | 0.00 | 4.1e-04 | 0.00 | 0.00 / 0.14 | 10.7 / 8.8 | 0 | 152.6 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.008 | 0.010 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 3.4e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 9.5 | 0 | 152.6 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.1 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.1 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.1 |
| inside/normalised/live/edge | one | 25.0 | 4.8e-04 | 6.2e-04 | 0.00 | 0.01 | 0.99 | 0.005 | 0.00 | 1.9e-04 | 0.01 | 0.00 / 0.28 | 7.0 / 0.3 | 19 | 168.9 |
| inside/normalised/live/edge | two | 12.0 | 5.8e-04 | 7.6e-04 | 0.00 | 0.00 | 1.00 | 0.124 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.14 | 9.2 / 0.8 | 19 | 168.9 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.123 | 0.00 | 2.6e-04 | 0.00 | 0.00 / 0.30 | 8.8 / 2.2 | 19 | 168.9 |
| inside/raw/inert/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 4.6e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 81.0 / 11.3 | 0 | 99.1 |
| inside/raw/inert/node | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.009 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 98.0 / 8.0 | 0 | 99.1 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.007 | 0.009 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 2.4e-04 | 0.00 | 1.00 / 1.00 | 138.0 / 10.0 | 0 | 99.1 |
| inside/raw/live/node | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 80.0 / 11.0 | 0 | 133.5 |
| inside/raw/live/node | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.036 | 0.00 | 3.9e-04 | 0.00 | 0.00 / 0.00 | 98.3 / 7.8 | 0 | 133.5 |
| inside/raw/live/node | three_or_more | 10.0 | 0.007 | 0.009 | 0.00 | 0.00 | 1.00 | 0.042 | 0.00 | 3.7e-04 | 0.00 | 0.00 / 0.00 | 139.0 / 9.8 | 0 | 133.5 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 35.4 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 35.4 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 35.4 |
| inside/normalised/live/node | one | 25.0 | 4.6e-04 | 5.8e-04 | 0.00 | 0.00 | 1.00 | 0.019 | 0.00 | 1.9e-04 | 0.00 | 0.00 / 0.00 | 20.7 / 0.3 | 20 | 92.7 |
| inside/normalised/live/node | two | 12.0 | 5.0e-04 | 8.3e-04 | 0.00 | 0.00 | 1.00 | 0.114 | 0.00 | 1.1e-04 | 0.00 | 0.00 / 0.00 | 36.0 / 0.8 | 20 | 92.7 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.002 | 0.00 | 0.00 | 1.00 | 0.141 | 0.00 | 2.6e-04 | 0.00 | 0.00 / 0.00 | 42.7 / 2.3 | 20 | 92.7 |

Control 2, untrained head, seed c = r_p -1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 3.3e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 96.3 / 10.0 | 0 | 76.8 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 124.3 / 9.0 | 0 | 76.8 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.006 | 0.011 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 5.0e-04 | 0.00 | 1.00 / 1.00 | 154.8 / 10.2 | 0 | 76.8 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.026 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 95.7 / 10.0 | 0 | 49.5 |
| post_loop/raw/live/own_field | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.039 | 0.00 | 4.2e-04 | 0.00 | 0.00 / 0.00 | 125.0 / 8.5 | 0 | 49.5 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.006 | 0.011 | 0.00 | 0.00 | 1.00 | 0.044 | 0.00 | 6.0e-04 | 0.00 | 0.00 / 0.00 | 155.0 / 9.5 | 0 | 49.5 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.9 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.9 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.9 |
| post_loop/normalised/live/own_field | one | 25.0 | 3.6e-04 | 5.7e-04 | 0.00 | 0.00 | 1.00 | 0.047 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.0 / 0.7 | 0 | 49.2 |
| post_loop/normalised/live/own_field | two | 12.0 | 5.1e-04 | 7.2e-04 | 0.00 | 0.00 | 1.00 | 0.150 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 37.5 / 0.5 | 0 | 49.2 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.179 | 0.00 | 3.1e-04 | 0.00 | 0.00 / 0.00 | 46.7 / 2.3 | 0 | 49.2 |
| inside/raw/inert/edge | one | 25.0 | 0.006 | 0.004 | 0.00 | 1.00 | 0.00 | 1.9e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.0 | 0 | 72.9 |
| inside/raw/inert/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 1.6e-04 | 0.00 | 4.3e-04 | 0.00 | 0.00 / 1.00 | 10.7 / 8.7 | 0 | 72.9 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 3.7e-04 | 0.00 | 5.2e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 9.0 | 0 | 72.9 |
| inside/raw/live/edge | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.16 | 9.7 / 9.3 | 0 | 173.6 |
| inside/raw/live/edge | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 4.4e-04 | 0.00 | 0.00 / 0.14 | 10.7 / 8.8 | 0 | 173.6 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.016 | 0.00 | 5.8e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 9.0 | 0 | 173.6 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 54.8 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 54.8 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 54.8 |
| inside/normalised/live/edge | one | 25.0 | 4.8e-04 | 6.7e-04 | 0.00 | 0.00 | 1.00 | 0.007 | 0.00 | 2.8e-04 | 0.00 | 0.00 / 0.16 | 8.0 / 0.3 | 1 | 184.7 |
| inside/normalised/live/edge | two | 12.0 | 5.3e-04 | 7.2e-04 | 0.00 | 0.00 | 1.00 | 0.118 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.14 | 9.2 / 0.5 | 1 | 184.7 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.147 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.30 | 9.2 / 2.7 | 1 | 184.7 |
| inside/raw/inert/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 5.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 73.7 / 11.3 | 0 | 80.4 |
| inside/raw/inert/node | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.009 | 0.00 | 4.1e-04 | 0.00 | 1.00 / 1.00 | 105.3 / 9.0 | 0 | 80.4 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 6.0e-04 | 0.00 | 1.00 / 1.00 | 144.7 / 11.0 | 0 | 80.4 |
| inside/raw/live/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.015 | 0.00 | 9.8e-05 | 0.00 | 0.00 / 0.00 | 73.3 / 11.0 | 0 | 94.6 |
| inside/raw/live/node | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.025 | 0.00 | 4.3e-04 | 0.00 | 0.00 / 0.00 | 104.5 / 9.0 | 0 | 94.6 |
| inside/raw/live/node | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.037 | 0.00 | 6.5e-04 | 0.00 | 0.00 / 0.00 | 143.5 / 11.0 | 0 | 94.6 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 37.5 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 37.5 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 37.5 |
| inside/normalised/live/node | one | 25.0 | 4.0e-04 | 5.4e-04 | 0.00 | 0.00 | 1.00 | 0.034 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.7 / 0.7 | 1 | 111.5 |
| inside/normalised/live/node | two | 12.0 | 5.3e-04 | 7.8e-04 | 0.00 | 0.00 | 1.00 | 0.135 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.00 | 39.0 / 0.7 | 1 | 111.5 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.159 | 0.00 | 3.6e-04 | 0.00 | 0.00 / 0.00 | 48.7 / 2.7 | 1 | 111.5 |

Control 2, planted head, seed c = r_p +0, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 52.8 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.044 | 0.018 | 0.00 | 0.00 | 1.00 | 0.409 | 0.00 | 6.0e-04 | 0.00 | 1.00 / 1.00 | 158.2 / 38.7 | 0 | 52.8 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.277 | 0.211 | 0.00 | 0.00 | 1.00 | 0.146 | 0.10 | 0.007 | 0.10 | 1.00 / 1.00 | 213.3 / 111.0 | 0 | 52.8 |
| post_loop/raw/live/own_field | one | 25.0 | 7.6e-04 | 1.6e-04 | 0.00 | 0.00 | 1.00 | 0.459 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 33.3 / 1.3 | 0 | 71.7 |
| post_loop/raw/live/own_field | two | 12.0 | 0.046 | 0.019 | 0.00 | 0.00 | 1.00 | 0.364 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 158.0 / 39.0 | 0 | 71.7 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.281 | 0.224 | 0.00 | 0.00 | 1.00 | 0.182 | 0.10 | 0.013 | 0.10 | 0.00 / 0.00 | 213.3 / 111.7 | 0 | 71.7 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.6 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.6 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.6 |
| post_loop/normalised/live/own_field | one | 25.0 | 7.6e-04 | 1.6e-04 | 0.00 | 0.00 | 1.00 | 0.459 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 33.3 / 1.3 | 0 | 63.8 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.002 | 0.002 | 0.00 | 0.00 | 1.00 | 0.281 | 0.00 | 9.3e-04 | 0.00 | 0.00 / 0.00 | 67.5 / 8.3 | 0 | 63.8 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.030 | 0.041 | 0.00 | 0.00 | 1.00 | 0.255 | 0.10 | 0.004 | 0.10 | 0.00 / 0.00 | 136.8 / 33.7 | 0 | 63.8 |
| inside/raw/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 70.3 |
| inside/raw/inert/edge | two | 12.0 | 0.089 | 0.050 | 0.00 | 0.00 | 1.00 | 0.268 | 0.00 | 0.008 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 70.3 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.306 | 0.239 | 0.00 | 0.00 | 1.00 | 0.235 | 0.10 | 0.018 | 0.10 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 70.3 |
| inside/raw/live/edge | one | 25.0 | 0.003 | 2.4e-04 | 0.00 | 0.00 | 1.00 | 0.367 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 9.7 / 6.7 | 0 | 154.9 |
| inside/raw/live/edge | two | 12.0 | 0.091 | 0.052 | 0.00 | 0.00 | 1.00 | 0.275 | 0.00 | 0.009 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 154.9 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.313 | 0.251 | 0.00 | 0.00 | 1.00 | 0.259 | 0.10 | 0.019 | 0.10 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 154.9 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 48.8 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 48.8 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 48.8 |
| inside/normalised/live/edge | one | 25.0 | 0.004 | 2.5e-04 | 0.00 | 0.00 | 1.00 | 0.370 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 9.7 / 6.3 | 5 | 110.3 |
| inside/normalised/live/edge | two | 12.0 | 0.008 | 0.007 | 0.00 | 0.00 | 1.00 | 0.158 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 10.7 / 7.2 | 5 | 110.3 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.029 | 0.032 | 0.00 | 0.00 | 1.00 | 0.282 | 0.10 | 0.004 | 0.10 | 0.00 / 0.00 | 10.8 / 8.8 | 5 | 110.3 |
| inside/raw/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 69.5 |
| inside/raw/inert/node | two | 12.0 | 0.088 | 0.049 | 0.00 | 0.00 | 1.00 | 0.248 | 0.00 | 0.005 | 0.00 | 1.00 / 1.00 | 189.7 / 72.0 | 0 | 69.5 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.303 | 0.233 | 0.00 | 0.00 | 1.00 | 0.226 | 0.10 | 0.017 | 0.10 | 1.00 / 1.00 | 222.7 / 115.7 | 0 | 69.5 |
| inside/raw/live/node | one | 25.0 | 0.004 | 6.8e-04 | 0.00 | 0.00 | 1.00 | 0.513 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 55.0 / 8.0 | 0 | 126.7 |
| inside/raw/live/node | two | 12.0 | 0.089 | 0.052 | 0.00 | 0.00 | 1.00 | 0.275 | 0.00 | 0.010 | 0.00 | 0.00 / 0.00 | 189.2 / 72.2 | 0 | 126.7 |
| inside/raw/live/node | three_or_more | 10.0 | 0.310 | 0.248 | 0.00 | 0.00 | 1.00 | 0.240 | 0.10 | 0.018 | 0.10 | 0.00 / 0.00 | 222.2 / 114.5 | 0 | 126.7 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 30.1 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 30.1 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 30.1 |
| inside/normalised/live/node | one | 25.0 | 0.004 | 7.7e-04 | 0.00 | 0.00 | 1.00 | 0.491 | 1.00 | 0.000 | 1.00 | 0.00 / 0.00 | 58.0 / 8.7 | 5 | 70.6 |
| inside/normalised/live/node | two | 12.0 | 0.009 | 0.008 | 0.00 | 0.00 | 1.00 | 0.212 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 103.3 / 17.8 | 5 | 70.6 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.030 | 0.035 | 0.00 | 0.00 | 1.00 | 0.387 | 0.10 | 0.004 | 0.10 | 0.00 / 0.00 | 156.8 / 39.7 | 5 | 70.6 |

Control 2, planted head, seed c = r_p +1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 1.00 | 0.00 | 2.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 117.0 / 14.3 | 0 | 65.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.036 | 0.007 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 155.7 / 36.5 | 0 | 65.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.309 | 0.162 | 0.00 | 0.00 | 1.00 | 0.050 | 0.00 | 0.017 | 0.00 | 1.00 / 1.00 | 212.0 / 98.8 | 0 | 65.3 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.020 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 116.0 / 13.7 | 0 | 64.2 |
| post_loop/raw/live/own_field | two | 12.0 | 0.036 | 0.007 | 0.00 | 0.00 | 1.00 | 0.051 | 0.00 | 8.3e-04 | 0.00 | 0.00 / 0.00 | 154.5 / 36.5 | 0 | 64.2 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.299 | 0.170 | 0.00 | 0.00 | 1.00 | 0.083 | 0.00 | 0.027 | 0.00 | 0.00 / 0.00 | 212.5 / 98.8 | 0 | 64.2 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 62.7 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 62.7 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 62.7 |
| post_loop/normalised/live/own_field | one | 25.0 | 0.001 | 0.001 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 5.9e-04 | 0.00 | 0.00 / 0.00 | 33.0 / 1.3 | 0 | 66.8 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.004 | 0.003 | 0.00 | 0.00 | 1.00 | 0.122 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 66.8 / 9.7 | 0 | 66.8 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.041 | 0.061 | 0.00 | 0.00 | 1.00 | 0.177 | 0.00 | 0.012 | 0.00 | 0.00 / 0.00 | 136.7 / 35.2 | 0 | 66.8 |
| inside/raw/inert/edge | one | 25.0 | 0.054 | 0.036 | 0.00 | 1.00 | 0.00 | 1.9e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.7 | 0 | 73.2 |
| inside/raw/inert/edge | two | 12.0 | 0.062 | 0.044 | 0.00 | 0.00 | 1.00 | 0.158 | 0.00 | 0.003 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 73.2 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.315 | 0.205 | 0.00 | 0.00 | 1.00 | 0.185 | 0.00 | 0.034 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 73.2 |
| inside/raw/live/edge | one | 25.0 | 0.058 | 0.036 | 0.00 | 0.00 | 1.00 | 0.011 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 9.7 / 9.7 | 0 | 148.0 |
| inside/raw/live/edge | two | 12.0 | 0.062 | 0.043 | 0.00 | 0.00 | 1.00 | 0.162 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 148.0 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.307 | 0.206 | 0.00 | 0.00 | 1.00 | 0.185 | 0.00 | 0.036 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 148.0 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.1 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.1 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 53.1 |
| inside/normalised/live/edge | one | 25.0 | 0.002 | 0.003 | 0.00 | 0.01 | 0.99 | 0.005 | 0.00 | 0.003 | 0.01 | 0.00 / 0.01 | 9.3 / 4.3 | 19 | 127.7 |
| inside/normalised/live/edge | two | 12.0 | 0.006 | 0.010 | 0.00 | 0.00 | 1.00 | 0.142 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 10.2 / 6.8 | 19 | 127.7 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.024 | 0.029 | 0.00 | 0.00 | 1.00 | 0.154 | 0.00 | 0.006 | 0.00 | 0.00 / 0.00 | 10.5 / 8.8 | 19 | 127.7 |
| inside/raw/inert/node | one | 25.0 | 0.048 | 0.032 | 0.00 | 1.00 | 0.00 | 3.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 137.7 / 42.3 | 0 | 55.5 |
| inside/raw/inert/node | two | 12.0 | 0.058 | 0.044 | 0.00 | 0.00 | 1.00 | 0.138 | 0.00 | 0.003 | 0.00 | 1.00 / 1.00 | 180.3 / 61.7 | 0 | 55.5 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.306 | 0.194 | 0.00 | 0.00 | 1.00 | 0.174 | 0.00 | 0.033 | 0.00 | 1.00 / 1.00 | 216.8 / 105.7 | 0 | 55.5 |
| inside/raw/live/node | one | 25.0 | 0.052 | 0.033 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 136.7 / 42.3 | 0 | 102.8 |
| inside/raw/live/node | two | 12.0 | 0.058 | 0.044 | 0.00 | 0.00 | 1.00 | 0.150 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 179.5 / 62.5 | 0 | 102.8 |
| inside/raw/live/node | three_or_more | 10.0 | 0.304 | 0.199 | 0.00 | 0.00 | 1.00 | 0.177 | 0.00 | 0.035 | 0.00 | 0.00 / 0.00 | 217.2 / 105.7 | 0 | 102.8 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 29.9 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 29.9 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 29.9 |
| inside/normalised/live/node | one | 25.0 | 0.003 | 0.004 | 0.00 | 0.00 | 1.00 | 0.018 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 54.3 / 8.3 | 20 | 74.6 |
| inside/normalised/live/node | two | 12.0 | 0.007 | 0.010 | 0.00 | 0.00 | 1.00 | 0.134 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 96.7 / 17.3 | 20 | 74.6 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.024 | 0.034 | 0.00 | 0.00 | 1.00 | 0.163 | 0.00 | 0.006 | 0.00 | 0.00 / 0.00 | 145.7 / 35.2 | 20 | 74.6 |

Control 2, planted head, seed c = r_p -1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 1.00 | 0.00 | 2.0e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 116.3 / 14.3 | 0 | 71.7 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.069 | 0.086 | 0.00 | 0.00 | 1.00 | 0.015 | 0.00 | 5.1e-04 | 0.00 | 1.00 / 1.00 | 160.3 / 40.2 | 0 | 71.7 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.335 | 0.334 | 0.00 | 0.00 | 1.00 | 0.097 | 0.00 | 0.023 | 0.00 | 1.00 / 1.00 | 214.8 / 118.3 | 0 | 71.7 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.024 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 116.3 / 14.3 | 0 | 61.7 |
| post_loop/raw/live/own_field | two | 12.0 | 0.069 | 0.086 | 0.00 | 0.00 | 1.00 | 0.033 | 0.00 | 8.8e-04 | 0.00 | 0.00 / 0.00 | 160.8 / 40.0 | 0 | 61.7 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.349 | 0.339 | 0.00 | 0.00 | 1.00 | 0.102 | 0.00 | 0.032 | 0.00 | 0.00 / 0.00 | 214.3 / 118.2 | 0 | 61.7 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.3 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.3 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.3 |
| post_loop/normalised/live/own_field | one | 25.0 | 5.7e-04 | 8.4e-04 | 0.00 | 0.00 | 1.00 | 0.054 | 0.00 | 5.9e-04 | 0.00 | 0.00 / 0.00 | 33.0 / 1.3 | 0 | 64.1 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.096 | 0.00 | 4.8e-04 | 0.00 | 0.00 / 0.00 | 66.7 / 8.3 | 0 | 64.1 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.022 | 0.047 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.012 | 0.00 | 0.00 / 0.00 | 136.3 / 32.8 | 0 | 64.1 |
| inside/raw/inert/edge | one | 25.0 | 0.053 | 0.035 | 0.00 | 1.00 | 0.00 | 2.0e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.7 | 0 | 80.0 |
| inside/raw/inert/edge | two | 12.0 | 0.106 | 0.118 | 0.00 | 0.00 | 1.00 | 0.126 | 0.00 | 0.004 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 80.0 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.370 | 0.360 | 0.00 | 0.00 | 1.00 | 0.138 | 0.00 | 0.043 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 80.0 |
| inside/raw/live/edge | one | 25.0 | 0.057 | 0.038 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 9.7 / 9.7 | 0 | 136.1 |
| inside/raw/live/edge | two | 12.0 | 0.105 | 0.117 | 0.00 | 0.00 | 1.00 | 0.126 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 136.1 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.370 | 0.360 | 0.00 | 0.00 | 1.00 | 0.141 | 0.00 | 0.049 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 136.1 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 49.7 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 49.7 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 49.7 |
| inside/normalised/live/edge | one | 25.0 | 0.004 | 0.005 | 0.00 | 0.00 | 1.00 | 0.008 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 9.7 / 6.3 | 1 | 146.5 |
| inside/normalised/live/edge | two | 12.0 | 0.007 | 0.007 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 10.7 / 7.3 | 1 | 146.5 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.028 | 0.054 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.015 | 0.00 | 0.00 / 0.00 | 11.0 / 9.0 | 1 | 146.5 |
| inside/raw/inert/node | one | 25.0 | 0.047 | 0.031 | 0.00 | 1.00 | 0.00 | 3.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 131.7 / 41.3 | 0 | 53.0 |
| inside/raw/inert/node | two | 12.0 | 0.088 | 0.102 | 0.00 | 0.00 | 1.00 | 0.128 | 0.00 | 0.004 | 0.00 | 1.00 / 1.00 | 180.2 / 59.0 | 0 | 53.0 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.366 | 0.360 | 0.00 | 0.00 | 1.00 | 0.178 | 0.00 | 0.042 | 0.00 | 1.00 / 1.00 | 217.0 / 116.7 | 0 | 53.0 |
| inside/raw/live/node | one | 25.0 | 0.052 | 0.035 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 132.0 / 41.0 | 0 | 76.3 |
| inside/raw/live/node | two | 12.0 | 0.087 | 0.102 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 179.2 / 58.7 | 0 | 76.3 |
| inside/raw/live/node | three_or_more | 10.0 | 0.380 | 0.361 | 0.00 | 0.00 | 1.00 | 0.178 | 0.00 | 0.048 | 0.00 | 0.00 / 0.00 | 216.5 / 118.0 | 0 | 76.3 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 22.5 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 22.5 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 22.5 |
| inside/normalised/live/node | one | 25.0 | 0.004 | 0.005 | 0.00 | 0.00 | 1.00 | 0.034 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 61.3 / 9.0 | 1 | 84.7 |
| inside/normalised/live/node | two | 12.0 | 0.008 | 0.012 | 0.00 | 0.00 | 1.00 | 0.099 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 105.5 / 19.3 | 1 | 84.7 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.030 | 0.056 | 0.00 | 0.00 | 1.00 | 0.162 | 0.00 | 0.017 | 0.00 | 0.00 / 0.00 | 158.3 / 41.5 | 1 | 84.7 |

## Control 3: planted recovery, null world and M4 (fits by code `81543e45`, run 7 December 2026)

Run of 7 December 2026, started 16:11:43 UTC, 11,603 s in all (three processes); 216 fits (3 world seeds x 12 arms x
6 fits: world A Bernoulli labels with the head gate fixed and free, world A expected labels, world B with edge gates
off and on, world B clean). Raw output `control3.json`. The tables are
`PYTHONPATH=. python experiments/ph_optimum_planted_controls.py summarise control3.json` at `3fc599ea`, whose summary
recomputes each fit's by-group reading and counts non-finite fits (the fits themselves are those of `81543e45`; the
reading changed only for fits that ended non-finite, see below). Each cell is the mean over the three world seeds of a
per-world median, share or correlation over the group's proteins or (protein, compartment) slots. Columns:

- **side-of-rest accuracy**: share of (protein, compartment) slots whose fitted centre is on the same side of that
  compartment's rest as the planted centre ("-" where every fit of the cell ended non-finite).
- **median abs offset planted / fitted**: median over slots of |centre - compartment rest|.
- **centre offset correlation**: correlation over proteins of planted and fitted c_p - r_p.
- **median abs width error, slope error, discount error**: |fitted - planted| of s_p, of the slope 2(c - r)/s^2 per
  slot and of the static discount exp(-((r - c)/s)^2) per slot; **slope correlation** over slots.
- **held-out loss**: mean Bernoulli cross-entropy on the held-out quarter of the perturbations (against the same labels
  the fit used): the fitted model, the planted model, and the fitted model with every centre set to r_p (M4).
- **largest unconverged**: the most perturbations left out of one fit step's loss for not settling within 400 steps.
- **non-finite fits**: fits that ended with a non-finite centre, width or held-out loss.
- **seconds**: mean wall time of one fit on the loaded machine.
- World B table: median over slots of |fitted centre - that compartment's rest| (the planted value is 0 for every
  slot), with edge gates off and on and in world B clean, beside world A's fitted and planted values (Bernoulli labels,
  head gate fixed).

Facts that bear on reading the tables, measured, not interpreted:

- **Non-finite fits.** In the inside-the-solve, normalised, live, node-attached arm, 14 of the 15 Bernoulli-label fits
  ended non-finite (all but world seed 2, world B with edge gates on). In each, the training loss (logged every 30
  steps) first became NaN at a logged step between 60 and 180 of 300, in most after rising at the one or two logged
  steps before; at some step every training perturbation's iteration failed to settle within 400 steps (176 of 176 in
  world A, 180 of 180 in world B). The arm's three expected-label fits ended finite. No other arm has a non-finite
  fit. Before `3fc599ea` the summary read those fits' side-of-rest accuracy as 0.00, because the sign of NaN never
  matches; the tables below show "-", and a cell whose mean includes a non-finite fit shows "nan".
- **Normalised weight with the deviation inert** (three arms): the centre and the width get no gradient (control 2,
  rank 0), so every fitted centre stays at its start r_p +/- 0.05 and every width at 1.5. Those rows are therefore the
  readings of an unmoved start: side-of-rest accuracy 0.45 / 0.71 / 0.76 (one / two / three or more), median |fitted
  offset| 0.050 / 0.717 / 0.719. For a protein in several compartments the offset is taken from each compartment's
  rest, so a centre that does not move from r_p already sits on the planted side for some slots; the level an unmoved
  centre scores on these worlds is the one in those rows, not one half.
- **Normalised weight with the deviation live, Bernoulli labels** (post-loop, and inside edge-attached): the fitted
  centres moved far from rest. Median |fitted offset| 2.6 to 3.8 (head gate fixed; up to 5.2 with it free) against
  planted 0.87 to 1.05 in world A, and 2.2 to 4.9 in world B, whose planted offset is 0; the largest |c_p - r_p| in a
  post-loop Bernoulli-label fit was 7.2 to 12.7 pH (1.5 to 2.7 with expected labels). The fitted
  model's held-out loss was above the planted model's (post-loop 0.6399 against 0.6181; inside edge 0.6424 against
  0.6177) and above the same model with centres set to r_p (0.6211; 0.6198). With expected labels the same arms' median
  |fitted offset| was 0.44 to 1.11 and their held-out loss matched the planted model's to four decimals.
- **Head gate free** (Bernoulli labels): every arm with finite fits had a held-out loss of 0.70 to 0.79 against the
  planted model's 0.62 to 0.63, above the same arm's with the head gate fixed.
- **Unlabelled perturbations**: in world A the planted steady state did not settle within 3,000 steps for 2 to 6 of 240
  perturbations in the normalised live inside arms (seed 0: 6 and 6; seed 1: 2 and 6; seed 2: 3 and 5; edge and node),
  which therefore have no label; none elsewhere.
- **Wall time per arm** (18 fits each): post-loop arms 1.6 to 2.5 min in all (5 to 8 s per fit); inside inert arms 1.6
  to 3.6 min; inside live arms: raw node 75 min, raw edge 101 min, normalised edge 180 min, normalised node 200 min
  (250 to 665 s per fit on average, the longest single fit 2,002 s).

M4 ablation, world A: held-out loss with every centre set to r_p minus the fitted model's held-out loss (mean over the
three world seeds, [smallest, largest]); positive means setting the centres to rest raised the held-out loss. From
`control3.json`'s `held_out_loss_change_centres_at_rest` (scratch script `inspect_m4.py`, not in the repository):

| arm | Bernoulli, head gate fixed | Bernoulli, head gate free | expected labels |
|---|---|---|---|
| post_loop/raw/inert/own_field | -0.0012 [-0.0051, +0.0023] | -0.0040 [-0.0055, -0.0010] | +0.0016 [+0.0013, +0.0021] |
| post_loop/raw/live/own_field | +0.0009 [-0.0010, +0.0026] | +0.0082 [-0.0002, +0.0156] | +0.0018 [+0.0013, +0.0021] |
| post_loop/normalised/inert/own_field | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| post_loop/normalised/live/own_field | -0.0188 [-0.0375, +0.0079] | -0.0335 [-0.0565, -0.0097] | +0.0002 [+0.0001, +0.0003] |
| inside/raw/inert/edge | +0.0014 [-0.0015, +0.0033] | +0.0101 [+0.0039, +0.0185] | +0.0019 [+0.0016, +0.0022] |
| inside/raw/live/edge | +0.0011 [-0.0024, +0.0044] | +0.0151 [+0.0069, +0.0267] | +0.0020 [+0.0017, +0.0022] |
| inside/normalised/inert/edge | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| inside/normalised/live/edge | -0.0225 [-0.0367, +0.0005] | -0.0415 [-0.1051, +0.0029] | +0.0009 [+0.0001, +0.0021] |
| inside/raw/inert/node | +0.0006 [-0.0015, +0.0017] | -0.0001 [-0.0012, +0.0012] | +0.0019 [+0.0017, +0.0022] |
| inside/raw/live/node | -0.0007 [-0.0028, +0.0017] | +0.0041 [+0.0034, +0.0051] | +0.0019 [+0.0018, +0.0021] |
| inside/normalised/inert/node | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| inside/normalised/live/node | - (3 of 3 non-finite) | - (3 of 3 non-finite) | -0.0001 [-0.0005, +0.0001] |

<!-- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/control3.json: code 81543e45, run 2026-12-07 16:11:43 UTC -->

Control 3, world A, bernoulli labels, head gate fixed (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.56 | 0.865 | 1.010 | 0.11 | 0.501 | 2.206 | 0.01 | 0.335 | 0.6318 | 0.6298 | 0.6305 | 0 | 0 of 3 | 4.7 |
| post_loop/raw/inert/own_field | two | 0.68 | 1.034 | 1.212 | -0.05 | 0.685 | 2.292 | 0.10 | 0.428 | 0.6318 | 0.6298 | 0.6305 | 0 | 0 of 3 | 4.7 |
| post_loop/raw/inert/own_field | three_or_more | 0.79 | 1.054 | 1.134 | 0.29 | 0.430 | 1.460 | 0.50 | 0.220 | 0.6318 | 0.6298 | 0.6305 | 0 | 0 of 3 | 4.7 |
| post_loop/raw/live/own_field | one | 0.49 | 0.865 | 1.116 | 0.08 | 0.886 | 2.704 | -0.03 | 0.355 | 0.6318 | 0.6314 | 0.6327 | 0 | 0 of 3 | 7.2 |
| post_loop/raw/live/own_field | two | 0.72 | 1.034 | 1.233 | 0.15 | 0.659 | 2.619 | 0.25 | 0.359 | 0.6318 | 0.6314 | 0.6327 | 0 | 0 of 3 | 7.2 |
| post_loop/raw/live/own_field | three_or_more | 0.77 | 1.054 | 1.105 | 0.28 | 0.527 | 1.609 | 0.47 | 0.236 | 0.6318 | 0.6314 | 0.6327 | 0 | 0 of 3 | 7.2 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/live/own_field | one | 0.55 | 0.865 | 2.671 | 0.15 | 0.992 | 9.398 | 0.07 | 0.689 | 0.6399 | 0.6181 | 0.6211 | 0 | 0 of 3 | 8.0 |
| post_loop/normalised/live/own_field | two | 0.53 | 1.034 | 3.823 | -0.04 | 0.738 | 9.493 | 0.13 | 0.528 | 0.6399 | 0.6181 | 0.6211 | 0 | 0 of 3 | 8.0 |
| post_loop/normalised/live/own_field | three_or_more | 0.52 | 1.054 | 2.559 | -0.15 | 0.713 | 5.822 | 0.09 | 0.510 | 0.6399 | 0.6181 | 0.6211 | 0 | 0 of 3 | 8.0 |
| inside/raw/inert/edge | one | 0.49 | 0.865 | 0.730 | -0.03 | 0.661 | 1.644 | -0.07 | 0.388 | 0.6318 | 0.6314 | 0.6331 | 0 | 0 of 3 | 10.1 |
| inside/raw/inert/edge | two | 0.64 | 1.034 | 0.977 | 0.03 | 0.766 | 1.494 | 0.24 | 0.350 | 0.6318 | 0.6314 | 0.6331 | 0 | 0 of 3 | 10.1 |
| inside/raw/inert/edge | three_or_more | 0.72 | 1.054 | 1.033 | 0.29 | 0.486 | 1.899 | 0.47 | 0.270 | 0.6318 | 0.6314 | 0.6331 | 0 | 0 of 3 | 10.1 |
| inside/raw/live/edge | one | 0.48 | 0.865 | 0.772 | -0.02 | 0.953 | 1.959 | 0.04 | 0.383 | 0.6324 | 0.6321 | 0.6335 | 8 | 0 of 3 | 375.8 |
| inside/raw/live/edge | two | 0.74 | 1.034 | 0.954 | 0.08 | 0.783 | 1.785 | 0.25 | 0.354 | 0.6324 | 0.6321 | 0.6335 | 8 | 0 of 3 | 375.8 |
| inside/raw/live/edge | three_or_more | 0.73 | 1.054 | 1.068 | 0.34 | 0.574 | 1.878 | 0.47 | 0.244 | 0.6324 | 0.6321 | 0.6335 | 8 | 0 of 3 | 375.8 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 11.9 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 11.9 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 11.9 |
| inside/normalised/live/edge | one | 0.49 | 0.865 | 2.781 | -0.04 | 0.993 | 7.565 | -0.09 | 0.629 | 0.6424 | 0.6177 | 0.6198 | 44 | 0 of 3 | 581.3 |
| inside/normalised/live/edge | two | 0.56 | 1.034 | 3.657 | -0.04 | 0.756 | 9.275 | 0.01 | 0.540 | 0.6424 | 0.6177 | 0.6198 | 44 | 0 of 3 | 581.3 |
| inside/normalised/live/edge | three_or_more | 0.54 | 1.054 | 3.448 | 0.02 | 0.743 | 9.286 | 0.05 | 0.520 | 0.6424 | 0.6177 | 0.6198 | 44 | 0 of 3 | 581.3 |
| inside/raw/inert/node | one | 0.52 | 0.865 | 0.997 | -0.09 | 0.737 | 2.885 | -0.10 | 0.445 | 0.6322 | 0.6315 | 0.6328 | 0 | 0 of 3 | 8.0 |
| inside/raw/inert/node | two | 0.65 | 1.034 | 0.931 | 0.22 | 0.712 | 1.437 | 0.40 | 0.407 | 0.6322 | 0.6315 | 0.6328 | 0 | 0 of 3 | 8.0 |
| inside/raw/inert/node | three_or_more | 0.72 | 1.054 | 1.128 | 0.33 | 0.481 | 1.956 | 0.46 | 0.244 | 0.6322 | 0.6315 | 0.6328 | 0 | 0 of 3 | 8.0 |
| inside/raw/live/node | one | 0.47 | 0.865 | 0.859 | 0.06 | 0.900 | 2.473 | 0.12 | 0.440 | 0.6334 | 0.6322 | 0.6327 | 5 | 0 of 3 | 381.5 |
| inside/raw/live/node | two | 0.74 | 1.034 | 0.889 | 0.22 | 0.683 | 1.635 | 0.41 | 0.362 | 0.6334 | 0.6322 | 0.6327 | 5 | 0 of 3 | 381.5 |
| inside/raw/live/node | three_or_more | 0.72 | 1.054 | 1.095 | 0.34 | 0.544 | 1.859 | 0.46 | 0.249 | 0.6334 | 0.6322 | 0.6327 | 5 | 0 of 3 | 381.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.2 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.2 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.2 |
| inside/normalised/live/node | one | - | 0.865 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 757.1 |
| inside/normalised/live/node | two | - | 1.034 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 757.1 |
| inside/normalised/live/node | three_or_more | - | 1.054 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 757.1 |

Control 3, world A, bernoulli labels, head gate free (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.57 | 0.865 | 0.580 | 0.05 | 0.575 | 1.833 | -0.05 | 0.334 | 0.7019 | 0.6298 | 0.6979 | 0 | 0 of 3 | 5.5 |
| post_loop/raw/inert/own_field | two | 0.62 | 1.034 | 0.736 | 0.05 | 0.679 | 1.100 | 0.21 | 0.390 | 0.7019 | 0.6298 | 0.6979 | 0 | 0 of 3 | 5.5 |
| post_loop/raw/inert/own_field | three_or_more | 0.79 | 1.054 | 0.963 | 0.41 | 0.494 | 1.000 | 0.59 | 0.264 | 0.7019 | 0.6298 | 0.6979 | 0 | 0 of 3 | 5.5 |
| post_loop/raw/live/own_field | one | 0.52 | 0.865 | 1.053 | -0.06 | 0.923 | 2.914 | -0.03 | 0.475 | 0.7015 | 0.6314 | 0.7096 | 0 | 0 of 3 | 7.7 |
| post_loop/raw/live/own_field | two | 0.65 | 1.034 | 0.947 | 0.28 | 0.522 | 1.340 | 0.38 | 0.337 | 0.7015 | 0.6314 | 0.7096 | 0 | 0 of 3 | 7.7 |
| post_loop/raw/live/own_field | three_or_more | 0.79 | 1.054 | 0.930 | 0.42 | 0.628 | 1.208 | 0.51 | 0.213 | 0.7015 | 0.6314 | 0.7096 | 0 | 0 of 3 | 7.7 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 7.8 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 7.8 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 7.8 |
| post_loop/normalised/live/own_field | one | 0.55 | 0.865 | 2.618 | 0.05 | 0.965 | 8.131 | 0.06 | 0.720 | 0.7638 | 0.6181 | 0.7303 | 0 | 0 of 3 | 7.3 |
| post_loop/normalised/live/own_field | two | 0.50 | 1.034 | 3.438 | -0.14 | 0.795 | 8.838 | 0.03 | 0.646 | 0.7638 | 0.6181 | 0.7303 | 0 | 0 of 3 | 7.3 |
| post_loop/normalised/live/own_field | three_or_more | 0.53 | 1.054 | 2.521 | -0.04 | 0.734 | 5.923 | 0.20 | 0.527 | 0.7638 | 0.6181 | 0.7303 | 0 | 0 of 3 | 7.3 |
| inside/raw/inert/edge | one | 0.51 | 0.865 | 5.5e-05 | 0.13 | 0.458 | 0.770 | 0.05 | 0.292 | 0.7036 | 0.6314 | 0.7137 | 0 | 0 of 3 | 9.6 |
| inside/raw/inert/edge | two | 0.62 | 1.034 | 0.612 | -0.09 | 0.541 | 1.302 | 0.21 | 0.406 | 0.7036 | 0.6314 | 0.7137 | 0 | 0 of 3 | 9.6 |
| inside/raw/inert/edge | three_or_more | 0.74 | 1.054 | 0.977 | 0.16 | 0.656 | 1.359 | 0.38 | 0.378 | 0.7036 | 0.6314 | 0.7137 | 0 | 0 of 3 | 9.6 |
| inside/raw/live/edge | one | 0.44 | 0.865 | 0.435 | 0.12 | 0.778 | 1.548 | 0.22 | 0.284 | 0.7071 | 0.6321 | 0.7221 | 4 | 0 of 3 | 268.4 |
| inside/raw/live/edge | two | 0.67 | 1.034 | 0.800 | 0.17 | 0.567 | 1.349 | 0.33 | 0.309 | 0.7071 | 0.6321 | 0.7221 | 4 | 0 of 3 | 268.4 |
| inside/raw/live/edge | three_or_more | 0.74 | 1.054 | 1.070 | 0.24 | 0.688 | 1.458 | 0.43 | 0.302 | 0.7071 | 0.6321 | 0.7221 | 4 | 0 of 3 | 268.4 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 12.5 |
| inside/normalised/live/edge | one | 0.45 | 0.865 | 2.698 | -0.06 | 0.967 | 8.470 | -7.6e-04 | 0.738 | 0.7862 | 0.6177 | 0.7447 | 49 | 0 of 3 | 619.0 |
| inside/normalised/live/edge | two | 0.50 | 1.034 | 5.211 | -0.16 | 0.768 | 20.055 | -0.06 | 0.576 | 0.7862 | 0.6177 | 0.7447 | 49 | 0 of 3 | 619.0 |
| inside/normalised/live/edge | three_or_more | 0.62 | 1.054 | 2.751 | 0.23 | 0.679 | 6.901 | 0.15 | 0.462 | 0.7862 | 0.6177 | 0.7447 | 49 | 0 of 3 | 619.0 |
| inside/raw/inert/node | one | 0.53 | 0.865 | 0.006 | 0.28 | 0.454 | 0.996 | 0.27 | 0.390 | 0.7046 | 0.6315 | 0.7045 | 0 | 0 of 3 | 8.7 |
| inside/raw/inert/node | two | 0.68 | 1.034 | 0.606 | 0.15 | 0.613 | 1.152 | 0.26 | 0.370 | 0.7046 | 0.6315 | 0.7045 | 0 | 0 of 3 | 8.7 |
| inside/raw/inert/node | three_or_more | 0.75 | 1.054 | 0.954 | 0.29 | 0.613 | 1.286 | 0.36 | 0.360 | 0.7046 | 0.6315 | 0.7045 | 0 | 0 of 3 | 8.7 |
| inside/raw/live/node | one | 0.41 | 0.865 | 0.348 | -0.10 | 0.790 | 1.576 | -0.02 | 0.324 | 0.7082 | 0.6322 | 0.7123 | 4 | 0 of 3 | 261.5 |
| inside/raw/live/node | two | 0.68 | 1.034 | 0.563 | 0.28 | 0.576 | 1.484 | 0.43 | 0.314 | 0.7082 | 0.6322 | 0.7123 | 4 | 0 of 3 | 261.5 |
| inside/raw/live/node | three_or_more | 0.73 | 1.054 | 1.071 | 0.30 | 0.635 | 1.376 | 0.42 | 0.331 | 0.7082 | 0.6322 | 0.7123 | 4 | 0 of 3 | 261.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 5.9 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 5.9 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 5.9 |
| inside/normalised/live/node | one | - | 0.865 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 672.5 |
| inside/normalised/live/node | two | - | 1.034 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 672.5 |
| inside/normalised/live/node | three_or_more | - | 1.054 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 672.5 |

Control 3, world A, expected labels, head gate fixed (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.49 | 0.865 | 0.536 | -0.09 | 0.491 | 0.556 | -0.11 | 0.100 | 0.6322 | 0.6322 | 0.6339 | 0 | 0 of 3 | 5.6 |
| post_loop/raw/inert/own_field | two | 0.72 | 1.034 | 0.838 | 0.39 | 0.431 | 0.633 | 0.52 | 0.174 | 0.6322 | 0.6322 | 0.6339 | 0 | 0 of 3 | 5.6 |
| post_loop/raw/inert/own_field | three_or_more | 0.86 | 1.054 | 0.957 | 0.63 | 0.215 | 0.287 | 0.87 | 0.045 | 0.6322 | 0.6322 | 0.6339 | 0 | 0 of 3 | 5.6 |
| post_loop/raw/live/own_field | one | 0.53 | 0.865 | 0.649 | 0.07 | 0.433 | 0.721 | 0.19 | 0.146 | 0.6329 | 0.6329 | 0.6347 | 0 | 0 of 3 | 8.0 |
| post_loop/raw/live/own_field | two | 0.79 | 1.034 | 0.898 | 0.42 | 0.488 | 0.760 | 0.57 | 0.174 | 0.6329 | 0.6329 | 0.6347 | 0 | 0 of 3 | 8.0 |
| post_loop/raw/live/own_field | three_or_more | 0.88 | 1.054 | 0.979 | 0.54 | 0.239 | 0.310 | 0.72 | 0.071 | 0.6329 | 0.6329 | 0.6347 | 0 | 0 of 3 | 8.0 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 7.1 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 7.1 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 7.1 |
| post_loop/normalised/live/own_field | one | 0.75 | 0.865 | 0.442 | 0.58 | 0.436 | 0.436 | 0.48 | 0.163 | 0.6219 | 0.6219 | 0.6221 | 0 | 0 of 3 | 7.9 |
| post_loop/normalised/live/own_field | two | 0.88 | 1.034 | 1.087 | 0.43 | 0.280 | 0.384 | 0.65 | 0.162 | 0.6219 | 0.6219 | 0.6221 | 0 | 0 of 3 | 7.9 |
| post_loop/normalised/live/own_field | three_or_more | 0.91 | 1.054 | 1.106 | 0.87 | 0.209 | 0.239 | 0.89 | 0.079 | 0.6219 | 0.6219 | 0.6221 | 0 | 0 of 3 | 7.9 |
| inside/raw/inert/edge | one | 0.47 | 0.865 | 0.646 | -0.08 | 0.409 | 0.587 | -0.27 | 0.030 | 0.6328 | 0.6328 | 0.6347 | 0 | 0 of 3 | 10.0 |
| inside/raw/inert/edge | two | 0.82 | 1.034 | 0.894 | 0.75 | 0.383 | 0.281 | 0.74 | 0.045 | 0.6328 | 0.6328 | 0.6347 | 0 | 0 of 3 | 10.0 |
| inside/raw/inert/edge | three_or_more | 0.91 | 1.054 | 0.993 | 0.75 | 0.155 | 0.182 | 0.91 | 0.034 | 0.6328 | 0.6328 | 0.6347 | 0 | 0 of 3 | 10.0 |
| inside/raw/live/edge | one | 0.57 | 0.865 | 0.620 | 0.25 | 0.434 | 0.335 | 0.14 | 0.040 | 0.6329 | 0.6329 | 0.6349 | 0 | 0 of 3 | 184.7 |
| inside/raw/live/edge | two | 0.81 | 1.034 | 0.919 | 0.69 | 0.362 | 0.331 | 0.69 | 0.050 | 0.6329 | 0.6329 | 0.6349 | 0 | 0 of 3 | 184.7 |
| inside/raw/live/edge | three_or_more | 0.91 | 1.054 | 0.985 | 0.76 | 0.162 | 0.174 | 0.91 | 0.034 | 0.6329 | 0.6329 | 0.6349 | 0 | 0 of 3 | 184.7 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 12.5 |
| inside/normalised/live/edge | one | 0.87 | 0.865 | 0.580 | 0.70 | 0.414 | 0.221 | 0.76 | 0.118 | 0.6216 | 0.6216 | 0.6224 | 4 | 0 of 3 | 249.5 |
| inside/normalised/live/edge | two | 0.93 | 1.034 | 1.048 | 0.86 | 0.234 | 0.231 | 0.93 | 0.079 | 0.6216 | 0.6216 | 0.6224 | 4 | 0 of 3 | 249.5 |
| inside/normalised/live/edge | three_or_more | 0.93 | 1.054 | 1.027 | 0.92 | 0.108 | 0.094 | 0.98 | 0.023 | 0.6216 | 0.6216 | 0.6224 | 4 | 0 of 3 | 249.5 |
| inside/raw/inert/node | one | 0.45 | 0.865 | 0.659 | -0.03 | 0.372 | 0.583 | -0.27 | 0.050 | 0.6328 | 0.6328 | 0.6346 | 0 | 0 of 3 | 8.4 |
| inside/raw/inert/node | two | 0.79 | 1.034 | 0.934 | 0.70 | 0.358 | 0.366 | 0.71 | 0.066 | 0.6328 | 0.6328 | 0.6346 | 0 | 0 of 3 | 8.4 |
| inside/raw/inert/node | three_or_more | 0.91 | 1.054 | 0.985 | 0.75 | 0.197 | 0.204 | 0.90 | 0.042 | 0.6328 | 0.6328 | 0.6346 | 0 | 0 of 3 | 8.4 |
| inside/raw/live/node | one | 0.55 | 0.865 | 0.578 | 0.20 | 0.424 | 0.467 | 0.07 | 0.061 | 0.6329 | 0.6329 | 0.6348 | 0 | 0 of 3 | 102.5 |
| inside/raw/live/node | two | 0.79 | 1.034 | 0.913 | 0.67 | 0.399 | 0.351 | 0.70 | 0.063 | 0.6329 | 0.6329 | 0.6348 | 0 | 0 of 3 | 102.5 |
| inside/raw/live/node | three_or_more | 0.91 | 1.054 | 0.983 | 0.75 | 0.189 | 0.210 | 0.90 | 0.043 | 0.6329 | 0.6329 | 0.6348 | 0 | 0 of 3 | 102.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 4.9 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 4.9 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 4.9 |
| inside/normalised/live/node | one | 0.79 | 0.865 | 0.577 | 0.65 | 0.495 | 0.218 | 0.70 | 0.094 | 0.6222 | 0.6219 | 0.6221 | 3 | 0 of 3 | 178.1 |
| inside/normalised/live/node | two | 0.93 | 1.034 | 1.055 | 0.81 | 0.218 | 0.134 | 0.89 | 0.061 | 0.6222 | 0.6219 | 0.6221 | 3 | 0 of 3 | 178.1 |
| inside/normalised/live/node | three_or_more | 0.93 | 1.054 | 1.086 | 0.94 | 0.105 | 0.100 | 0.98 | 0.038 | 0.6222 | 0.6219 | 0.6221 | 3 | 0 of 3 | 178.1 |

Control 3, world B (null): median |fitted centre - compartment rest| over (protein, compartment) slots (means over world seeds [0, 1, 2]); world A's fitted and planted offsets (head gate fixed, Bernoulli labels) beside them

| arm | group | B, edge gates off | B, edge gates on | B clean | A fitted | A planted | B non-finite fits (off / on / clean) | B seconds (off / on / clean) |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.002 | 1.764 | 0.979 | 1.010 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 5.1 / 5.0 / 5.5 |
| post_loop/raw/inert/own_field | two | 1.230 | 1.125 | 1.175 | 1.212 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 5.1 / 5.0 / 5.5 |
| post_loop/raw/inert/own_field | three_or_more | 0.983 | 1.121 | 1.005 | 1.134 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 5.1 / 5.0 / 5.5 |
| post_loop/raw/live/own_field | one | 1.019 | 1.849 | 0.933 | 1.116 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.3 / 9.3 / 8.6 |
| post_loop/raw/live/own_field | two | 1.296 | 1.439 | 1.085 | 1.233 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.3 / 9.3 / 8.6 |
| post_loop/raw/live/own_field | three_or_more | 1.007 | 1.069 | 1.020 | 1.105 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.3 / 9.3 / 8.6 |
| post_loop/normalised/inert/own_field | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 7.5 / 7.0 |
| post_loop/normalised/inert/own_field | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 7.5 / 7.0 |
| post_loop/normalised/inert/own_field | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 7.5 / 7.0 |
| post_loop/normalised/live/own_field | one | 4.921 | 2.623 | 2.723 | 2.671 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.6 / 8.9 / 9.1 |
| post_loop/normalised/live/own_field | two | 4.870 | 2.698 | 3.797 | 3.823 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.6 / 8.9 / 9.1 |
| post_loop/normalised/live/own_field | three_or_more | 2.864 | 2.235 | 2.673 | 2.559 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.6 / 8.9 / 9.1 |
| inside/raw/inert/edge | one | 1.057 | 0.299 | 0.390 | 0.730 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 9.7 / 9.7 / 9.4 |
| inside/raw/inert/edge | two | 0.987 | 0.605 | 0.860 | 0.977 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 9.7 / 9.7 / 9.4 |
| inside/raw/inert/edge | three_or_more | 1.135 | 0.864 | 0.943 | 1.033 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 9.7 / 9.7 / 9.4 |
| inside/raw/live/edge | one | 1.095 | 0.840 | 0.717 | 0.772 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 302.5 / 504.4 / 388.3 |
| inside/raw/live/edge | two | 1.015 | 0.610 | 0.860 | 0.954 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 302.5 / 504.4 / 388.3 |
| inside/raw/live/edge | three_or_more | 1.174 | 0.918 | 0.907 | 1.068 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 302.5 / 504.4 / 388.3 |
| inside/normalised/inert/edge | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 12.2 / 13.1 / 10.8 |
| inside/normalised/inert/edge | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 12.2 / 13.1 / 10.8 |
| inside/normalised/inert/edge | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 12.2 / 13.1 / 10.8 |
| inside/normalised/live/edge | one | 3.351 | 2.648 | 3.462 | 2.781 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 543.9 / 835.0 / 760.5 |
| inside/normalised/live/edge | two | 4.234 | 2.809 | 3.974 | 3.657 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 543.9 / 835.0 / 760.5 |
| inside/normalised/live/edge | three_or_more | 3.094 | 2.517 | 3.935 | 3.448 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 543.9 / 835.0 / 760.5 |
| inside/raw/inert/node | one | 1.425 | 0.136 | 0.798 | 0.997 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 8.2 / 6.9 |
| inside/raw/inert/node | two | 0.964 | 0.418 | 0.850 | 0.931 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 8.2 / 6.9 |
| inside/raw/inert/node | three_or_more | 1.154 | 0.846 | 1.038 | 1.128 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 8.2 / 6.9 |
| inside/raw/live/node | one | 1.554 | 0.434 | 0.854 | 0.859 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 123.0 / 342.5 / 289.3 |
| inside/raw/live/node | two | 0.973 | 0.601 | 0.835 | 0.889 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 123.0 / 342.5 / 289.3 |
| inside/raw/live/node | three_or_more | 1.107 | 0.846 | 0.981 | 1.095 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 123.0 / 342.5 / 289.3 |
| inside/normalised/inert/node | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 4.5 / 4.8 / 4.9 |
| inside/normalised/inert/node | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 4.5 / 4.8 / 4.9 |
| inside/normalised/inert/node | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 4.5 / 4.8 / 4.9 |
| inside/normalised/live/node | one | nan | nan | nan | nan | 0.865 | 3 of 3 / 2 of 3 / 3 of 3 | 676.8 / 733.2 / 972.1 |
| inside/normalised/live/node | two | nan | nan | nan | nan | 1.034 | 3 of 3 / 2 of 3 / 3 of 3 | 676.8 / 733.2 / 972.1 |
| inside/normalised/live/node | three_or_more | nan | nan | nan | nan | 1.054 | 3 of 3 / 2 of 3 / 3 of 3 | 676.8 / 733.2 / 972.1 |
