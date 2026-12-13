## Review of 7 December 2026: what changed and why

An adversarial code review (engineering, Opus 5.5; progress log `review.progress.md`, checks in `review_checks/`) went
through the build at `5adfec55`. The fixes are commit `185088ff` on `ph-controls-1207` (local, not pushed). Both controls
were run again from it; every table below this section is from those runs. The page as it stood before the review is
kept as `results_before_review_5adfec55.md`, with its raw output as `control2_d54b86c6.json` (and `.parts`) and
`control3_81543e45.json`; nothing in it is cited below.

Checked and found sound (by running, not only reading):

- The criteria were committed in `eb838355` (15:25 UTC) word for word as the brief gives them, before `81543e45`
  (16:07) and before the first run (control 3, 16:11:43); the text at the branch head is the same.
- The Jacobian is in the right variables (c and s) at the right point: against central differences on world 0 at
  c = r_p + 1, the largest relative difference was 1.4e-6 for the implicit Jacobian of inside/normalised/live/edge and
  4e-8 for the others checked (`check_jacobian_fd.py`).
- The normalised form `exp(-(d^2 + 2 d (rest - c))/s^2)` is w(d)/w(0) exactly, 1 at d = 0; the live arms' sensitivity
  is nonzero in every compartment; the inside arms propagate (moving one protein's centre changed 90 reactions, 40
  metabolites and 5 proton nodes of world 0, against its one reaction node post-loop).
- The mirror is taken about each compartment's own rest; the start sides, the planted sides, the labels, the split and
  the head draw from separate generators, all varied by the world seed; the group counts (25 / 12 / 10) are reported
  as the brief asks (it named no sizes); world B's fit is not handed the planted multipliers or per-slot centres.

Findings that changed the numbers or how they read, each fixed in `185088ff`:

1. **Control 2: the rank tolerance decided the answer.** The rank was counted at one tolerance (1e-7 on unit-norm
   columns). In the run before the review, of the pairs counted rank two, 89% (group two) and 77-80% (three or more)
   had sigma2/sigma1 below 1e-3 in inside/raw/inert/edge with the untrained head at c = r_p +/- 1, and in 40 (head,
   seed, arm, group) cells 30-100% were below 1e-2: the criterion's column was 0.00 there at 1e-7 and would be most of
   the group at 1e-3. Now each protein carries the pair's two singular values and its part outside the gate span, the
   rank, the criterion's share and the gate span are read at 1e-7, 1e-4 and 1e-2 (second table under each heading),
   and each protein carries the Cramer-Rao standard error of its centre in pH units for one Bernoulli label per
   (perturbation, symptom) drawn from the model's own probabilities, with the width held, free, with the gates of its
   nodes free (M1), and with those and its compartments' log-sensitivities free (M2). The standard error needs no
   tolerance (Rothenberg 1971, cited in the Fable report's section 5: local identifiability is a nonsingular
   information matrix, which for a Bernoulli likelihood needs predicted probabilities, not labels).
2. **Control 2: the mirror at c = r_p was counted as mirror-blind.** At the seed c = r_p a one-compartment protein's
   mirror is its own centre, so the reading was zero by construction and the criterion's column read 1.00 for the
   group in every arm. A mirror about the centre's own rest is now not tested; such proteins are counted in "proteins
   with no mirror at this seed" and enter the criterion's share by their rank alone.
3. **Control 2: two resting values leave two solutions, which the mirror cannot see.** Section 2 of the Fable report
   says so and the brief says the controls must respect it. At c = r_p +/- 1, 7 or 8 of the 12 two-compartment
   proteins per world have the second solution inside the width bounds, and on world 0 it left every output of
   inside/raw/inert/edge exactly unchanged (`check_alias.py`), while the table read that group "mirror-blind 0.00,
   rank 2". The second solution's largest output change is now read beside the mirror, with a column "rank <= 1,
   mirror- or second-solution-blind". The stated criterion's own column ("rank <= 1 or mirror-blind") is kept as it was
   defined.
4. **Control 3: the three held-out losses compared different perturbations.** The fitted and centres-at-rest losses
   left out each held-out perturbation that did not settle under that model; the planted one did not. In the run before
   the review, 33 finite fits had 1 to 34 of 60 held-out perturbations left out under the fitted parameters, so the
   fitted / planted / M4 columns and the M4 table compared different sets. All three are now over every held-out
   perturbation (an unsettled one at its last iterate, counted in the table); the losses over the perturbations settled
   under all three are kept in the JSON (`held_out_losses_over_settled_under_all`).
5. **Control 3: the training loss was over a set the parameters chose.** Each step left out the training perturbations
   that did not settle within 400 iterations; up to 50 of 180 were left out at some step, and in 14 of 15 Bernoulli fits
   of inside/normalised/live/node every one was left out at some step, the loss became NaN and so did the parameters.
   Every labelled training perturbation now stays in the loss at its last iterate, as the package's encoder loop
   returns its last state, and a step whose loss is not finite is rejected, undone and retaken at half the rate (the
   rate doubling back after each accepted step); unsettled counts at the start and the end and the rejected steps are in
   the table. A first version that also rejected steps leaving a perturbation unsettled was tried and dropped: on world
   0 it rejected 142 of 300 steps and froze the fit on perturbations that settled in just over 400 iterations, an
   iteration budget rather than a failure (`review_checks/time2_*.log`).
6. **Control 3: world B's pH signal and drive were far weaker than world A's.** World B took world A's live sensitivity
   and its head's readout scale, both set on the field without the multipliers; the multipliers (U(0.3, 1.0) on every
   edge) shrink the field, so B's largest proton fraction fell from 0.9 to 0.08-0.37 and the perturbations moving some
   compartment by 0.1 pH or more from 59-93 to 8-26 on world seeds 0-2 (`check_world_b_shift.py`). B's drift was
   therefore read on labels with a several-fold weaker pH signal than A's and B clean's. Each planted world now takes
   its sensitivity and its head's readout scale from its own field (gates, links and leaks unchanged).
7. **Control 3: the head-gate-free rows measured overfitting.** With all 6 x 244 gates free and no penalty, the
   Bernoulli fit on world 0, post_loop/raw/inert, took the training loss from 0.634 to 0.561 while the held-out loss rose
   to 0.725 against the planted model's 0.624; 27% of the off-support gate logits rose from -6 to above -3
   (`check_gate_free.py`); freeing only the 768 gates of the weighted nodes still overfit (`check_gate_restricted.py`).
   The Bernoulli head-gate-free fits are kept as the brief's switch, and world A is now also fitted with the gate free on
   the planted probabilities ("expected labels, head gate free"), which reads M1 (can the gates take the static
   discount) without the overfitting.
8. **Control 3: the drift per (protein, compartment) has a floor.** For a protein in several compartments no shared
   centre sits at every rest, so |c - r_k| per slot cannot reach 0 (an unmoved start reads 0.717 / 0.719 for groups two
   and three), in world B as in world A. Beside it, |c - r_p| per protein, which has no floor, is now read in both
   worlds.

Minor, not fixed (they do not change a number; they bear on how one reads):

- The fit is given the planted head (readout, bias, links, gates when fixed), the planted relation gains as its start
  and the planted sensitivity, which the package learns (M2 is not exercised in control 3; control 2's fourth standard
  error now measures it). World A's recovery is therefore a best case.
- The edge arm's "perturbations moved" count is set by the planted world's design: a weighted protein's own field moves
  under a median of 9-11 of 240 perturbations (range 3-49), because only 7-10 of the 47 weighted proteins receive a
  signalling edge (10 per world) and 17-21 of their genes a transcription factor (6 per world) (`check_protein_reach.py`).
  It is not a measurement of how many perturbations reach a protein in the project's graph.
- World B's multipliers have mean 0.65, so they lower the overall gain as well as differing edge by edge (deviation 6);
  the relation gains, bounded by the contraction 0.9, can take up only part of that.
- Each cell is a mean over three world seeds with one label draw and one start per seed; no spread is given except in
  the M4 table.
