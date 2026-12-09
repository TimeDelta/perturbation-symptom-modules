- **Every fit ended finite, and no step was rejected.** None of the 324 fits is non-finite and no step was rejected.
  Before the review, 14 of 216 fits had ended non-finite, all in inside/normalised/live/node with Bernoulli labels.
- **The kept fits compute the same at the branch head.** Three of the 115 fits kept from `185088ff` were run again at
  `4b3b3806` (world seed 0: A post_loop/raw/inert Bernoulli with the head gate fixed, A inside/raw/inert/node on expected
  labels with the head gate free, and B clean post_loop/normalised/live). Every centre, width, gain and loss came out
  identical (`review_checks/check_kept_fits_reproduce.py`).
- **In the normalised inert arms nothing moves the centres.** In all 81 of their fits, every fitted centre is within
  1e-15 of its start, r_p +/- 0.05.
  - An unmoved start reads, in world A, a side-of-rest accuracy of 0.45 / 0.71 / 0.76 and a median abs offset of
    0.050 / 0.717 / 0.719 (one / two / three or more), with |c - r_p| at 0.050 in every group.
  - The same values stand in every column of world B's drift tables for those arms.
  - On expected labels in world A (18 fits, head gate fixed and free), their training loss is the same at every step to
    1e-6. There the centres and widths change no output, and the fit starts at the planted gains, head and sensitivity,
    so it starts at the planted probabilities.
- **Unsettled perturbations occur only in the four live inside-the-solve arms.**
  - Training perturbations unsettled at the end, most in one fit: 11 of 176-180 in world A, 17 in world B
    (inside/raw/live/edge, Bernoulli labels, edge gates on) and 15 in B clean (inside/normalised/live/edge).
  - At some step of a fit, the most were 17 (A), 24 (B) and 15 (B clean).
  - Held-out perturbations unsettled under the fit, most in one fit: 3 (A), 7 (B) and 4 (B clean), of 58-60.
  - World B's fits start with up to 10 training perturbations unsettled; A's and B clean's with up to 3 and 4.
- **Some planted perturbations have no label.** In world A's two normalised live inside arms, some perturbations do not
  settle under the planted parameters: 6 / 2 / 3 per world seed (edge) and 6 / 6 / 5 (node). They have no label and are
  left out of training and held-out alike, so there the held-out set is 58 to 60 and the training set 176 to 178. No
  other arm or world has any.
- **20 fits end with a training loss above their first step's** (by more than 1e-6). All are in the normalised live
  inside arms with the head gate fixed:
  - inside/normalised/live/edge, 15: world A Bernoulli 3 of 3; B Bernoulli with edge gates off 3 and on 3; B clean 3; B
    expected off 1 and on 2;
  - inside/normalised/live/node, 5: one each of A Bernoulli, B Bernoulli off and on, B expected on, and B clean.
  - The largest rise is 0.054 (B clean, world seed 2, edge: 0.6185 to 0.6722). The rises come as jumps between logged
    steps that the later, smaller steps do not undo.
  - A fit reports its parameters at the last step, not its best.
  - The most training perturbations unsettled at some step has a median of 11 in these 20 fits, against 5 in the other
    34 fits of the same two arms.
- **With the head gate free and Bernoulli labels (world A), every arm's fit runs below the planted model on training and
  above it on held-out.**
  - The training loss falls to 0.520-0.586 (means over the seeds).
  - The held-out loss rises to 0.702-0.764, against the planted model's 0.617-0.632 on the same held-out set. It is
    above the planted model's in all 36 fits.
  - The share of head gate logits above -3 rises to 0.26-0.39, against 0.049-0.050 in the planted head.
- **With the head gate free on expected labels (world A)**, the fitted held-out loss is the planted model's to within
  0.0001 in every fit, and the share of gate logits above -3 is 0.049-0.060.
- **World B, edge gates on against off** (36 (world seed, arm) pairs for each kind of label, from `control3.json`):
  - On Bernoulli labels, turning the gates on lowered the training loss in all 36 (median by 0.029) and raised the
    held-out loss in 34 (median by 0.018). The held-out loss is above the planted model's in 35 with the gates on and in
    24 with them off.
  - On expected labels, the gates lowered the training loss in 33 (median by 0.002) and raised the held-out loss in 6
    (median change -0.0017). The held-out loss is above the planted model's in all 36 either way.
  - For comparison, on Bernoulli labels the held-out loss is above the planted model's in 22 of world A's 36 fits with
    the head gate fixed, and in 23 of B clean's 36.
- **In world B's raw inert inside arms with edge gates on, the one-compartment centres end at r_p.** On Bernoulli
  labels the group's median |c - r_p| is 6.7e-06 (edge) and 3.6e-07 (node), against 0.147 and 0.814 with the gates off.
  On expected labels it is 0.269 and 0.125. For such a protein the raw static weight, exp(-((r - c)/s)^2), is largest at
  c = r_p.
- **Wall time per arm** (27 fits each, four processes):
  - The 115 kept fits ran beside control 2 at a load near 18. The rest ran after control 2 ended, at a lower load that
    was not recorded.
  - Post-loop arms: 2.3-2.6 min in all (5.1-5.9 s per fit on average).
  - Inside inert arms: 1.9-4.1 min (4.3-9.0 s; the longest single fit 33 s).
  - Inside live arms: raw node 69 min, normalised node 77 min, raw edge 98 min, normalised edge 147 min (153 to 326 s
    per fit on average; the longest single fit 859 s).
