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

