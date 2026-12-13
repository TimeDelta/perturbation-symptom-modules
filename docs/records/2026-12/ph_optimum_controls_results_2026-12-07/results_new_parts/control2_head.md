## Control 2: output Jacobian and mirror check (code `185088ff`, run 7 December 2026)

**The run.** It ran on 7 December 2026, started at 20:02:49 UTC and took 7,896 s in all (three processes). It
covers 216 configurations: 3 world seeds x 2 heads x 12 arms x 3 seeds of the centre. Each configuration is over every
pH-weighted protein of its world (47).

**Where the tables come from.** The raw output is `control2.json`. The tables are
`PYTHONPATH=. python experiments/ph_optimum_planted_controls.py summarise control2.json`, run at `4b3b3806` and copied
unchanged. Each cell is the mean, over the three world seeds, of a per-world median or share over the group's proteins.
Under each heading there are two tables: the main table, and a second table of the readings that do not hang on one
rank tolerance (added in the review).

Columns of the main table:

- **median norm dP/dc, dP/ds**: the Euclidean norm of the derivative of the symptom probability in c_p and in s_p, taken
  over every (perturbation, symptom) output.
- **rank 0 / 1 / 2**: the share of the group's proteins whose two columns have that many singular values above 1e-7.
  Each column is first scaled to unit norm, and a column below 1e-12 is dropped as zero.
- **median sigma2/sigma1**: the smaller singular value over the larger (0 where a column is zero).
- **mirror-blind**: the share of proteins for which replacing c_p by its mirror, about the rest of some compartment
  other than one at c_p itself, changes no output by more than 1e-12.
- **median largest mirror change**: for each protein, the largest output change under each tested mirror; the smallest
  of these over its compartments; then the median over the proteins that have a tested mirror.
- **rank <= 1 or mirror-blind**: the share the stated criterion for control 2 names, at tolerance 1e-7. A protein with no
  tested mirror enters it by its rank alone.
- **pair inside gate span**: the share of proteins whose two columns add no rank beyond the head's per-node gate
  columns. It is read twice: with the gates of the protein's reaction nodes, and with those together with the gates of
  the protein's own node (deviation 16).
- **median perturbations moved**: the median over proteins of how many perturbations (of 240, less those left out) have
  some symptom with |dP/dc_p| above 1e-6, and above 1e-4.
- **unsettled perturbations left out**: the largest number, over the three world seeds, of perturbations whose iteration
  did not settle within 1,000 damped steps at the seed. Only the normalised, live, inside-the-solve arms have any.
- **seconds**: the mean wall time of one configuration (all 47 proteins, mirrors included) on the loaded machine.

Columns of the second table:

- **rank <= 1 at 1e-07 / 0.0001 / 0.01**: the share of proteins whose smaller singular value (unit-norm columns) is at
  or below each tolerance.
- **rank <= 1 or mirror-blind at ...**: the stated criterion's share at each tolerance. The mirror reading does not
  depend on the tolerance.
- **rank <= 1, mirror- or second-solution-blind at ...**: the same, also counting a protein whose second solution
  (two resting values, width inside the bounds) changes no output by more than 1e-12. This column is beside the
  criterion, not part of it.
- **pair inside gate span (reactions and protein) at ...**: the share of proteins whose pair's largest singular value
  outside that gate span (unit-norm columns) is at or below each tolerance.
- **median standard error of c, pH**: the Cramer-Rao standard error of c_p. It assumes one Bernoulli label per (read
  perturbation, symptom), drawn from the configuration's own predicted probabilities; it uses no labels and no rank
  tolerance. It is read four ways:
  1. with s_p held;
  2. with s_p free;
  3. with s_p and the gates of the protein's reaction and protein nodes free (M1);
  4. with those and the log-sensitivities of the protein's compartments free (M2).

  "inf" means that the free parameters reproduce the centre's column exactly: c_p is then not locally identifiable
  in that reading.
- **proteins with no mirror at this seed**: summed over the three world seeds.
- **second solutions inside the width bounds / of them output-blind**: summed over the three world seeds. Only proteins
  at two resting values have a second solution.

Facts that bear on reading the tables (measured, not interpreted):

- **Every reading other than the mirror is unchanged by the review.** Checked protein by protein against the run before
  the review (`control2_d54b86c6.json`), every norm, rank, singular-value ratio, count of perturbations moved and
  gate-span rank is identical. The mirror readings changed in two ways:
  - 1,800 readings are no longer tested: the 25 one-compartment proteins per world at c = r_p, in each of the 24 (head,
    arm) configurations. Before the review they were tested and read 0.
  - 54 readings of three-or-more proteins whose r_p equals one of their compartments' rests now take the smallest
    change over their other compartments' mirrors. Before the review they read 0.
- **At c = r_p the one-compartment group has no mirror** (25 proteins per world). So its "rank <= 1 or mirror-blind" share
  is its rank alone: 1.00 in the six inert arms (rank 0) and 0.00 in the six live arms (rank 2).
- **The second solution.** At c = r_p +/- 1, 8 / 7 / 8 of the 12 two-compartment proteins (world seeds 0 / 1 / 2) have a
  second solution inside the width bounds. This holds in every arm and under both heads.
  - In each of the six inert arms, every one of them changes no output by more than 1e-12.
  - In each of the six live arms, none of them is output-blind.
  - At c = r_p no two-compartment protein has a second solution inside the bounds.
- **The tolerance.** In 36 of the 216 (head, seed, arm, group) cells, the criterion's share at 1e-2 exceeds its share at
  1e-7 by 0.25 or more.
  - The largest are inside/raw/inert/edge with the untrained head at c = r_p +/- 1: 0.00 at 1e-7, 0.42-0.44 at 1e-4 and
    0.94 at 1e-2 for two resting values; 0.00, 0.17-0.27 and 1.00 for three or more.
  - With the planted head, the cells that move are mostly one-compartment proteins in the live arms (0.00 at 1e-7, 0.31
    to 0.61 at 1e-2), and post_loop/raw/inert two (0.00 at 1e-7, 0.33-0.39 at 1e-2).
- **The standard errors are for one Bernoulli label per (read perturbation, symptom)**: 240 perturbations x 8 symptoms,
  less those left out. With n independent replicates of every label they would be smaller by the square root of n.
  - Infinite: in every reading of the normalised inert arms, where the pair has zero derivative, and for the
    one-compartment proteins at c = r_p in the raw inert arms (rank 0).
  - A value of 1e15 or more is the reciprocal of a residual at rounding level, which is rank one to machine precision,
    not a finite measurement.
  - In the live arms at c = r_p +/- 1, the medians with the width held were 1.3 to 2,400 pH, varying by head, group and
    arm. Freeing more parameters can only raise a protein's standard error. Freeing the width, then the gates, then the
    sensitivities raised the medians, in some cells to the rounding level above.
- **Unsettled perturbations (left out).** These occur only in the normalised live arms inside the solve, and are the same
  as before the review and under both heads:
  - at c = r_p + 1: 16 / 18-19 / 18-20 of 240 in world seeds 0 / 1 / 2 (edge / node);
  - at c = r_p: 5, in world seed 1 only;
  - at c = r_p - 1: 1, in world seed 1 only.
- **Wall time per arm** (18 configurations each, at a load of about 10 to 18):
  - post-loop arms: 22-37 min;
  - inside inert arms: 11-34 min;
  - inside live arms: 30-58 min (the raw edge and normalised edge arms the longest, about 190 s per configuration).
