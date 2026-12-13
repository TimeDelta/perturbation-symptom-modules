## The planted worlds (world seeds 0, 1, 2; code `81543e45`; worlds A and B clean unchanged at `4b3b3806`)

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

How far each compartment's pH moves under the live arm's sensitivity, in world A and B clean. The sensitivity is set
so that the largest |sensitivity x proton deviation| over the world's perturbations is 0.9. Shifts are in pH units on
the unweighted field, and the counts are of the 240 perturbations:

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

Since the review, world B takes its sensitivity from its own field, the field its multipliers change (finding 6). Its
multipliers are normalised within each relation (finding 10).

- **Its largest proton fraction** is then 0.9 in every compartment, as in world A
  (`review_checks/check_world_b_shift_after.py`, run at `4b3b3806`).
- **The perturbations that move some compartment by 0.1 pH or more** number 69 / 72 / 103 in world B, against 59 / 93 /
  74 in world A and B clean (world seeds 0 / 1 / 2).
- **Before the review**, world B used world A's sensitivity and its multipliers as drawn, and it had 9 / 26 / 8.

