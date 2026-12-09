## Review of 7 December 2026: what changed and why

An adversarial code review (engineering, Opus 5.5; progress log `review.progress.md`, checks in `review_checks/`) went
through the build at `5adfec55`. The fixes are in three commits on `ph-controls-1207`: `185088ff` (findings 1-8),
`d3189131` (finding 9) and `4b3b3806` (finding 10). `7f10717c` adds one reporting column, the training loss at the start
of each fit. All four are local and not pushed. Control 2 was run again from `185088ff`. Of control 3's 324 fits,
115 world A and B clean fits are from `185088ff` and the other 209, every world B fit among them, from `4b3b3806`. World
A and B clean compute the same at both commits, and three of the kept fits rerun at `4b3b3806` came out identical (see
"Code and runs" and the facts under control 3). Every table and fact below this section comes from those runs. The page as it stood before the review is
kept as `results_before_review_5adfec55.md`, with its raw output as `control2_d54b86c6.json` (and `.parts`) and
`control3_81543e45.json`; none of it is cited below except where a sentence says "before the review".

Checked and found sound, by running the code as well as reading it:

- **The criteria came first.** They were committed in `eb838355` (15:25 UTC), word for word as the brief gives them, before
  `81543e45` (16:07) and before the first run (control 3, 16:11:43). The text at the branch head is the same.
- **The Jacobian is in the right variables and at the right point.** It is in c and s, at the seed. Against central
  differences on world 0 at c = r_p + 1, the largest relative difference was 1.4e-6 for the implicit Jacobian of
  inside/normalised/live/edge, and 4e-8 for the other arms checked (`check_jacobian_fd.py`). The test of the implicit
  Jacobian now also covers its derivative in the per-compartment sensitivity.
- **The normalised form is exactly 1 at rest.** `exp(-(d^2 + 2 d (rest - c))/s^2)` equals w(d)/w(0) exactly, so it is 1 at
  d = 0.
- **The live arms are live.** Their sensitivity is nonzero in every compartment.
- **The inside arms propagate inside the solve.** Moving one protein's centre changed 90 reactions, 40 metabolites and 5
  proton nodes of world 0. Post-loop, the same move changed only its one reaction node.
- **The mirror is about the right rest.** It is taken about each compartment's own rest.
- **The random draws are separate and all vary with the world seed.** The start sides, the planted sides, the labels, the
  split and the head each come from their own generator.
- **The group counts are reported.** They are 25 / 12 / 10, as the brief asks; it named no sizes.
- **The labels do not leak the truth into the fit.** The fit gets neither the planted centres, widths or sides, nor world
  B's multipliers or per-slot centres. It does get the planted head, gains and sensitivity; that is a best case (minor
  items below).
- **World B's null cannot be fitted through a switch left on.**
  - Every world B fit has the head gate fixed.
  - With edge gates on, the gates enter as shares of the target's gated in-degree (`entry_values`). So they can take up
    how the multipliers differ among the edges into one target, but not the level the multipliers share.
  - The relation gains can take up only part of that level (minor item below).

Findings that changed the numbers or how they read (1-8 fixed in `185088ff`, 9 in `d3189131`, 10 in `4b3b3806`):

1. **Control 2: one rank tolerance decided the answer.**
   - **What was wrong.** The rank was counted at a single tolerance (1e-7 on unit-norm columns). In the run before the
     review, inside/raw/inert/edge with the untrained head at c = r_p +/- 1, most of the pairs counted rank two were close
     to rank one: 89% (two resting values) and 77-80% (three or more) had sigma2/sigma1 below 1e-3. In 40 (head, seed, arm,
     group) cells, 30-100% were below 1e-2. So the criterion's column read 0.00 there at 1e-7, but at 1e-3 it would read
     most of the group.
   - **The fix.**
     - Each protein carries the pair's two singular values and the part of the pair outside the gate span.
     - The rank, the criterion's share and the gate span are read at 1e-7, 1e-4 and 1e-2 (the second table under each
       heading).
     - Each protein also carries the Cramer-Rao standard error of its centre, in pH units. It assumes one Bernoulli label
       per (perturbation, symptom), drawn from the model's own probabilities, and it is read four ways: width held; width
       free; also the gates of the protein's nodes free (M1); and also its compartments' log-sensitivities free (M2).
     - The standard error needs no tolerance. Rothenberg 1971, cited in the Fable report's section 5, defines local
       identifiability as a nonsingular information matrix; for a Bernoulli likelihood that matrix is built from
       predicted probabilities, not from labels.
2. **Control 2: at c = r_p, the mirror was counted as mirror-blind.**
   - **What was wrong.** At the seed c = r_p, a one-compartment protein's mirror is its own centre. Its mirror reading was
     therefore zero by construction, and the criterion's column read 1.00 for the group in every arm.
   - **The fix.** A mirror about the centre's own rest is no longer tested. Those proteins are counted under "proteins with
     no mirror at this seed", and they enter the criterion's share by their rank alone.
3. **Control 2: a protein at two resting values has two solutions, and the mirror cannot see the second.**
   - **What was wrong.** Section 2 of the Fable report says so, and the brief says the controls must respect it. At c =
     r_p +/- 1, 7 or 8 of the 12 two-compartment proteins per world have a second solution inside the width bounds. On
     world 0 it left every output of inside/raw/inert/edge exactly unchanged (`check_alias.py`). Yet the table read that
     group as "mirror-blind 0.00, rank 2".
   - **The fix.**
     - The second solution's largest output change is now read beside the mirror.
     - A new column reads "rank <= 1, mirror- or second-solution-blind".
     - The stated criterion's own column ("rank <= 1 or mirror-blind") is kept as it was defined.
4. **Control 3: the three held-out losses compared different perturbations.**
   - **What was wrong.** The fitted loss and the centres-at-rest loss each left out any held-out perturbation that did not
     settle under that model; the planted loss did not. In the run before the review, 33 finite fits left out 1 to 34 of
     60 held-out perturbations under the fitted parameters. So the fitted, planted and M4 columns, and the M4 table,
     compared different sets.
   - **The fix.** All three losses are now over every held-out perturbation; an unsettled one enters at its last iterate,
     and the count is in the table. The losses over only the perturbations that settled under all three are kept in the
     JSON (`held_out_losses_over_settled_under_all`).
5. **Control 3: the training loss was over a set the parameters chose.**
   - **What was wrong.** Each step left out the training perturbations that did not settle within 400 iterations, so the
     current parameters decided what was in the loss. Up to 50 of 180 were left out at some step. In 14 of 15 Bernoulli
     fits of inside/normalised/live/node, every one was left out at some step; the loss became NaN, and so did the
     parameters.
   - **The fix.**
     - Every labelled training perturbation now stays in the loss at its last iterate, as the package's encoder loop
       returns its last state.
     - A step whose loss is not finite is rejected, undone and retaken at half the rate. The rate doubles back after each
       accepted step.
     - The table gives the unsettled counts at the start and at the end, and the number of rejected steps.
   - **A first version was dropped.** It also rejected any step that left a perturbation unsettled. On world 0 it rejected
     142 of 300 steps and froze the fit on perturbations that settled in just over 400 iterations. That is an iteration
     budget running out, not a failure (`review_checks/time2_*.log`).
6. **Control 3: world B's pH signal and drive were far weaker than world A's.**
   - **What was wrong.** World B took world A's live sensitivity and the readout scale of world A's head. Both had been set
     on the field without the multipliers, and the multipliers (U(0.3, 1.0) on every edge) shrink the field. On world seeds
     0-2, B's largest proton fraction fell from 0.9 to 0.08-0.37, and the perturbations that move some compartment by 0.1
     pH or more fell from 59-93 to 8-26 (`check_world_b_shift.py`). So B's drift was read on labels with a pH signal
     several times weaker than A's and B clean's.
   - **The fix.** Each planted world now takes its sensitivity and its head's readout scale from its own field; gates,
     links and leaks are unchanged.
   - **After the fix**, at `4b3b3806` (`check_world_b_shift_after.py`), the largest proton fraction is 0.9 in every
     compartment of A, B and B clean. The perturbations that move some compartment by 0.1 pH or more number 59 / 93 / 74
     in A and B clean, and 69 / 72 / 103 in B (world seeds 0 / 1 / 2).
   - **Finding 10 came out of this fix.** With B's own sensitivity, the level its multipliers removed showed up at the
     start of the fit.
7. **Control 3: the rows with the head gate free measured overfitting.**
   - **What was wrong.** With all 6 x 244 gates free and no penalty, the Bernoulli fit on world 0, post_loop/raw/inert,
     took the training loss from 0.634 to 0.561, while the held-out loss rose to 0.725 against the planted model's 0.624.
     27% of the off-support gate logits rose from -6 to above -3 (`check_gate_free.py`). Freeing only the 768 gates of the
     weighted nodes still overfit (`check_gate_restricted.py`).
   - **The fix.** The Bernoulli fits with the head gate free are kept, as the brief's switch. World A is now also fitted
     with the gate free on the planted probabilities ("expected labels, head gate free"). That reads M1 (can the gates take
     the static discount?) without the overfitting.
8. **Control 3: the drift per (protein, compartment) has a floor.**
   - **What was wrong.** For a protein in several compartments, no shared centre sits at every rest, so |c - r_k| per slot
     cannot reach 0. An unmoved start reads 0.717 / 0.719 for groups two and three, in world B as in world A.
   - **The fix.** Beside it, |c - r_p| per protein is now read in both worlds; it has no floor.
9. **Control 3: in world B, the edge gates fit the labels' noise.**
   - **What was wrong.** The 9.57-style gates (one per stated edge, 460-488 per world) are free and unpenalised, so they
     behave as the head gates do (finding 7). In the run before the review, 33 (world seed, arm) pairs had both of world
     B's fits end finite. Turning the gates on lowered the training loss in 31 of them (median by 0.024) and raised the
     held-out loss in 30 (median by 0.012). With the gates on, the held-out loss was above the planted model's in 32.
     On the normalised inert arms, whose centres cannot move, the gates alone took world seed 0's training loss from
     0.661 to 0.634, and its held-out loss from 0.640 to 0.647 (planted model 0.637). So B's drift with the gates on was
     read under a fit to noise.
   - **The fix** (`d3189131`).
     - World B is also fitted on its planted probabilities, with edge gates off and on; its drift has a second table.
     - A table of each world B fit's training and held-out losses stands beside the drift.
     - The same commit makes world B's drift table select by labels.
     - It also removes the pipe characters that `185088ff` had written into that table's header, which broke the markdown
       table.
10. **Control 3: world B's multipliers lowered each relation's level, not only the gains edge by edge.**
    - **What was wrong.** The brief asks world B for "edge-by-edge gain differences inside a relation". The multipliers
      were drawn from U(0.3, 1.0) and used as drawn, so they also lowered every relation's level, by about 0.65.
      Compounded along paths, B's largest proton deviations were 0.09 to 0.41 of A's (`check_b_level.py`).
    - **Why it mattered.** Once B took its own sensitivity and head scale (finding 6), the fit was handed them, as world
      A's fit is handed A's. But the fit does not have the multipliers, so on its start field the largest proton fraction
      was 5.5 to 10.2, and 29 to 56 of 240 perturbations did not settle within 400 iterations
      (inside/normalised/live/node). In B's fits on planted probabilities from `d3189131`, every iterated live arm
      started with 21 to 43 of 180 training perturbations unsettled, and its relation gains ended at 0.95 to 1.05 of the
      planted ones. So B's drift in those arms was read from an over-driven start.
    - **The fix** (`4b3b3806`).
      - Each draw is divided by the mean of its relation's draws. The gains still differ edge by edge inside a relation
        (0.44 to 1.68), but each relation keeps its level.
      - The fit's start then reaches a largest fraction of 0.94 to 2.34, with 0 to 16 of 240 unsettled.
      - The planted world B settles in every perturbation, and the propagation stays contractive: spectral radius 0.42
        to 0.47, against world A's 0.41 to 0.43 (`check_b_radius.py`).
    - **Every world B fit was run again**; the B fits made before this fix are set aside
      (`control3_b_before_normalisation.parts/`).

Minor, not fixed (they do not change a number, but they bear on how the numbers read):

- **World A's recovery is a best case.** The fit is given the planted head (readout, bias, links, and the gates when they
  are fixed), the planted relation gains as its start, and the planted sensitivity, which the package learns. So M2 is not
  exercised in control 3; control 2's fourth standard error now measures it.
- **The edge arm's "perturbations moved" count is set by the planted world's design.** A weighted protein's own field
  moves under a median of 9-11 of the 240 perturbations (range 3-49). That is because only 7-10 of the 47 weighted
  proteins receive a signalling edge (10 per world), and only 17-21 of their genes a transcription factor (6 per world)
  (`check_protein_reach.py`). The count does not measure how many perturbations reach a protein in the project's graph.
- **World B's multipliers still change each compartment's level.** Even with each relation's level kept (finding 10),
  edge-by-edge differences compound along paths. B's largest proton deviation per compartment is 0.38 to 2.62 of world
  A's, and the fit's start field, which has no multipliers, reaches a largest proton fraction of up to 2.34 under B's
  sensitivity. That is a property of the null as planted, and the relation gains can take up part of it.
- **No spread is given, except in the M4 table.** Each cell is a mean over three world seeds, with one label draw and one
  start per seed.
- **A fit reports its last step, not its best, and some end above their start.** 20 of the 324 fits end with a training
  loss above their first step's, all in the normalised live inside arms with the head gate fixed (largest rise 0.054).
  Before `7f10717c` the table showed only the end, so this could not be seen; the start now stands beside it. In those
  fits the most training perturbations unsettled at some step has a median of 11, against 5 in the other 34 fits of the
  same arms. Whether an unsettled perturbation's last iterate causes the jumps was not checked. Which step a fit should
  report is a design choice and is left as it is.
