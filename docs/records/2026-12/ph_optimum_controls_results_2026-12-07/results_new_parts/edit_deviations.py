"""Rewrite the deviations section for the review of 7 December 2026 (scratch; anchored replacements, each must match once)."""
import sys
path_in, path_out = sys.argv[1], sys.argv[2]
text = open(path_in).read()

edits = [
    # 3: the sensitivity is set on each planted world's own field
    ("""**Deviation live** fixes the sensitivity per compartment from the
   planted world (largest fraction 0.9) in both the planted and the fitted model; the sensitivity is not learned, so
   verify item M2's confound (slope times a learned per-compartment sensitivity) is **not exercised**.""",
     """**Deviation live** fixes the sensitivity per compartment from the
   planted world's own field (largest fraction 0.9) in both the planted and the fitted model. Before the review, world B
   took world A's (finding 6). The sensitivity is not learned, so verify item M2's confound (slope times a learned
   per-compartment sensitivity) is **not exercised** in control 3. Since the review, control 2's fourth standard error
   reads it (deviation 12)."""),
    # 6: world B takes its own sensitivity and readout scale
    ("""World B's gain differences are a
   factor U(0.3, 1.0) on every stated edge (derived edges take their parent's), so they also lower the overall gain.""",
     """World B's gain differences are a
   factor U(0.3, 1.0) on every stated edge (derived edges take their parent's), so they also lower the overall gain.
   Since the review, each planted world takes its live sensitivity, and its head's readout scale, from its own field.
   World B's are therefore set with its multipliers. Before the review, world B took world A's (finding 6)."""),
    # 7: mirror at the centre's own rest not tested; second solution
    ("""its mirror is taken about **each** compartment's rest, the smallest of the
   resulting largest output changes reported (one mirror that changes nothing is enough to make the pair ambiguous).
   At c = r_p a one-compartment protein's mirror is itself, so its mirror reading there is trivially zero.""",
     """its mirror is taken about **each** compartment's rest, and the smallest of the
   resulting largest output changes is reported (one mirror that changes nothing is enough to make the pair ambiguous).
   A mirror about a rest equal to c is c itself, and since the review it is not tested (finding 2). Before the review it
   read zero by construction and counted as mirror-blind. A protein none of whose mirrors is tested has no mirror
   reading, and it enters the criterion's share by its rank alone. For a protein at two resting values, the second
   (c, s) with the same static discount in both compartments is read beside the mirror when its width is inside the
   S3a bounds (finding 3)."""),
    # 10: non-convergence
    ("""Control 2 leaves a perturbation out when it
    does not settle within 1,000 steps at the seed; control 3 gives no label to a perturbation whose planted state does
    not settle within 3,000 steps and leaves out of a step's loss one that does not settle within 400 under the current
    fit. Every such count is in the tables.""",
     """Control 2 leaves a perturbation out when it
    does not settle within 1,000 steps at the seed. Control 3 gives no label to a perturbation whose planted state does
    not settle within 3,000 steps. Since the review, control 3 keeps every labelled perturbation in each step's loss and
    in the held-out losses, at its last iterate after 400 steps when it has not settled (findings 4 and 5). Before the
    review, it left such a perturbation out. Every such count is in the tables."""),
    # 12: Jacobian also in the sensitivity
    ("""The brief names neither; the implicit form is the derivative of the fixed
    point itself, and the stepped form was too slow on the loaded machine (deviation 14).""",
     """The brief names neither; the implicit form is the derivative of the fixed
    point itself, and the stepped form was too slow on the loaded machine (deviation 14). Since the review the same
    Jacobian is also taken in the per-compartment sensitivity, for the fourth standard error (item M2). There it is in
    the log of the sensitivity, so that the free sensitivity stays positive."""),
    # 13: per-protein readings
    ("""13. **Control 2's per-protein readings** (the two norms, the rank, the singular-value ratio, the mirror's largest output
    change for each compartment, the counts of perturbations moved, the rank beyond the gate columns, in two readings: deviation 16) are in
    `control2.json` for every protein; the tables give their medians and shares by group, averaged over the three world
    seeds.""",
     """13. **Control 2's per-protein readings** are in `control2.json` for every protein; the tables give their medians and
    shares by group, averaged over the three world seeds. They are:
    - the two norms, the rank, the singular-value ratio and the pair's two singular values;
    - the mirror's largest output change for each compartment, and the second solution with its largest output change;
    - the counts of perturbations moved;
    - the rank beyond the gate columns, in two readings (deviation 16), and the pair's residual singular values beyond
      each;
    - the four standard errors of the centre.

    The second solution, the residual singular values and the standard errors were added in the review."""),
    # 15: M4 over every held-out perturbation
    ("""and reads the held-out loss again (column
    "centres set to rest (M4)" beside "fitted"); the change is the difference of the two.""",
     """and reads the held-out loss again (column
    "centres set to rest (M4)" beside "fitted"); the change is the difference of the two. Since the review, both losses
    are over every held-out perturbation (finding 4)."""),
    # 16: gate span at three tolerances
    ("""Both readings are reported ("reactions / reactions and
    protein"), and a test checks the algebra on the small world.""",
     """Both readings are reported ("reactions / reactions and
    protein"), and a test checks the algebra on the small world. Since the review, the second reading is also given at
    tolerances 1e-4 and 1e-2, from the pair's residual singular values beyond the span (finding 1)."""),
    # 17: tests
    ("""17. **Tests and pushing.** Only `tests/test_ph_optimum_planted_controls.py` was run, as the brief says (22 passed at
    `3fc599ea` and again at `5adfec55`, 4 s on the idle machine); the repository's full suite was not run, and the branch is not pushed or merged.""",
     """17. **Tests and pushing.** Only `tests/test_ph_optimum_planted_controls.py` was run, as the brief says. Before the
    review, 22 tests passed at `3fc599ea` and again at `5adfec55` (4 s on the idle machine). After it, TESTS_AFTER. The
    repository's full suite was not run, and the branch is not pushed or merged."""),
    # 18: non-finite fits, now guarded
    ("""18. **Non-finite fits are reported as they ended.** The inside-the-solve normalised live node-attached arm's Bernoulli
    fits diverged (control 3 facts below). The fit has no guard against a step that makes the iteration diverge (no
    step rejection, no clipping), so the result is the arm's behaviour under this fit, as the brief's "report
    non-convergence" asks; a guarded fit would be a change of method and was not run.""",
     """18. **A step whose loss is not finite is rejected (since the review).** Before the review the fit had no guard. In the
    run before the review, 14 of 15 Bernoulli fits of the inside-the-solve normalised live node-attached arm ended
    non-finite. That was not a divergence of the iteration: every training perturbation had been left out of the loss at
    some step (finding 5). Now every labelled perturbation stays in the loss, and a step whose loss is not finite is undone
    and retaken at half the rate, which doubles back after each accepted step. The count of rejected steps is in the
    tables. Where nothing fails, the steps are those of a plain fit: the world A fits of the exact arms reproduce the
    fits made before the review exactly. A fit that still ends non-finite is reported as it ended."""),
]
for old, new in edits:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"anchor found {count} times: {old[:80]!r}")
    text = text.replace(old, new)
open(path_out, "w").write(text)
print("ok")
