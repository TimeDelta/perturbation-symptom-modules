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
   step 4 of `build.progress.md`). Control 2 is therefore also run with the **planted head** (sparse supports, gates in
   (0.5, 0.95), off-support gates sigmoid(-6)), which is not in the brief.
3. **Deviation inert** is d = 0 exactly, not a reproduction of "deviations of order 1e-11", which is a code comment's
   figure with no graph version (verify K7 ii). **Deviation live** fixes the sensitivity per compartment from the
   planted world's own field (largest fraction 0.9) in both the planted and the fitted model. Before the review, world B
   took world A's (finding 6). The sensitivity is not learned, so verify item M2's confound (slope times a learned
   per-compartment sensitivity) is **not exercised** in control 3. Since the review, control 2's fourth standard error
   reads it (deviation 12).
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
   factor on every stated edge, and derived edges take their parent's.
   - **Since the review**, the factor is drawn from U(0.3, 1.0) and divided by the mean of its relation's draws, so the
     gains differ edge by edge inside a relation while each relation keeps its level (finding 10). Before the review the
     draws were used as drawn, which also lowered every relation's level, by about 0.65.
   - **Since the review**, each planted world also takes its live sensitivity, and its head's readout scale, from its own
     field, so world B's are set with its multipliers. Before the review, world B took world A's (finding 6).
7. **r_p**, the protein's resting value, is the mean of its compartments' values for a protein in several; control 2's
   seeds are c = r_p and r_p +/- 1, and its mirror is taken about **each** compartment's rest, and the smallest of the
   resulting largest output changes is reported (one mirror that changes nothing is enough to make the pair ambiguous).
   A mirror about a rest equal to c is c itself, and since the review it is not tested (finding 2). Before the review it
   read zero by construction and counted as mirror-blind. A protein none of whose mirrors is tested has no mirror
   reading, and it enters the criterion's share by its rank alone. For a protein at two resting values, the second
   (c, s) with the same static discount in both compartments is read beside the mirror when its width is inside the
   S3a bounds (finding 3).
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
    does not settle within 1,000 steps at the seed. Control 3 gives no label to a perturbation whose planted state does
    not settle within 3,000 steps. Since the review, control 3 keeps every labelled perturbation in each step's loss and
    in the held-out losses, at its last iterate after 400 steps when it has not settled (findings 4 and 5). Before the
    review, it left such a perturbation out. Every such count is in the tables.
11. **Groups** are by number of distinct resting values; in these worlds every compartment has its own value, so the
    groups are one, two, and three or four compartments.
12. **Control 2's Jacobian** is taken by forward-mode differentiation where the fixed point is an exact solve (every
    post-loop arm, and the inside arms with the deviation inert), and by the implicit function theorem at the fixed
    point where the solve is iterated (inside, live): dh/dtheta = (I - dG/dh)^-1 dG/dtheta per perturbation, G the
    undamped map, whose fixed point the damped iteration reaches. A test checks it against forward-mode differentiation
    through enough damped steps to settle. The brief names neither; the implicit form is the derivative of the fixed
    point itself, and the stepped form was too slow on the loaded machine (deviation 14). Since the review the same
    Jacobian is also taken in the per-compartment sensitivity, for the fourth standard error (item M2). There it is in
    the log of the sensitivity, which is what the package learns (`log_ph_sensitivity`).
13. **Control 2's per-protein readings** are in `control2.json` for every protein; the tables give their medians and
    shares by group, averaged over the three world seeds. They are:
    - the two norms, the rank, the singular-value ratio and the pair's two singular values;
    - the mirror's largest output change for each compartment, and the second solution with its largest output change;
    - the counts of perturbations moved;
    - the rank beyond the gate columns, in two readings (deviation 16), and the pair's residual singular values beyond
      each;
    - the four standard errors of the centre.

    The second solution, the residual singular values and the standard errors were added in the review.
14. **Wall time.** The brief asks for minutes per arm. The machine is shared (four cores, load near 10 to 18 during
    the review's runs).
    - In control 3, a fit of an inside-the-solve live arm took 153 to 326 s on average per arm, the longest single fit
      859 s. Each arm has 27 fits (three world seeds, nine fits each), so those four arms took 69 to 147 minutes each, not
      minutes.
    - Every other arm's fits took 4 to 9 s on average (the longest 33 s), 1.9 to 4.1 minutes per arm.
    - Control 2 took 11 to 58 minutes per arm (18 configurations).
    - The seconds columns give the mean per configuration or per fit.
    - Development timings on a less loaded machine were about seven times shorter (`build.progress.md`, step 4).
    - Before the review, 7 December 2026: on a load of 3 to 20, the four inside live arms took 75 to 200 minutes each for
      18 fits (250 to 665 s per fit on average, the longest 2,002 s).
15. **M4's ablation** sets every fitted centre to r_p (for a protein in several compartments, the mean of their rests)
    after the world A fit, keeping the fitted widths, gains and gates, and reads the held-out loss again (column
    "centres set to rest (M4)" beside "fitted"); the change is the difference of the two. Since the review, both losses
    are over every held-out perturbation (finding 4).
16. **Which gates the pair is read against.** The brief asks for the head's per-node gate Jacobian columns beside the
    pair without naming the nodes. The build first took the gates of the reaction nodes the protein's weight sits on.
    With the deviation inert, a static weight inside the solve changes every field by a fixed vector times the field it
    multiplies: the reaction's own field for the node-attached weight, the protein's own field for the edge-attached
    one (the derivative of (I - A)^-1 u in one row or entry of A). So the node arm's pair lies in its reactions' gate
    span, and the edge arm's needs the protein node's gates. Both readings are reported ("reactions / reactions and
    protein"), and a test checks the algebra on the small world. Since the review, the second reading is also given at
    tolerances 1e-4 and 1e-2, from the pair's residual singular values beyond the span (finding 1). This was found by reading the stopped run's parts
    (`build.progress.md`, step 8), before any reported number.
17. **Tests and pushing.** Only `tests/test_ph_optimum_planted_controls.py` was run, as the brief says.
    - Before the review, 22 tests passed at `3fc599ea` and again at `5adfec55` (4 s on the idle machine).
    - After it, 29 passed at `185088ff` and at `7f10717c`, and 30 at `d3189131` and at `4b3b3806` (73 to 246 s on the
      loaded machine).
    - The repository's full suite was not run, and the branch is not pushed or merged.
18. **A step whose loss is not finite is rejected (since the review).** Before the review the fit had no guard. In the
    run before the review, 14 of 15 Bernoulli fits of the inside-the-solve normalised live node-attached arm ended
    non-finite. That was not a divergence of the iteration: every training perturbation had been left out of the loss at
    some step (finding 5). Now every labelled perturbation stays in the loss, and a step whose loss is not finite is undone
    and retaken at half the rate, which doubles back after each accepted step. The count of rejected steps is in the
    tables. Where nothing fails, the steps are those of a plain fit: the world A fits of the exact arms reproduce the
    fits made before the review exactly. A fit that still ends non-finite is reported as it ended.

