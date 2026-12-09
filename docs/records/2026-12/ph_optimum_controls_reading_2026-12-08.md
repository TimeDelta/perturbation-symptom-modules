# Decision 9.135: the planted pH-optimum controls 2 and 3, read against their criteria

Fable reading, 8 December 2026 (model: Fable 5.2, `claude-fable-5-2`; research under the repository's rule on models).
It reads the engineering pass of 7 December 2026 (Opus 5.5), whose results page says of itself: "This pass
(engineering, on Opus 5.5) does not set the measured numbers against these criteria: interpreting a measurement for a
decision is research under the repository's rules, and is left to a Fable pass or the owner." This is that pass. It
proposes and does not rule; it edits no decision row, registered document, config, code or diagram, and it does not
gate the v5 rebuild.

**The graph every number here was measured on.** Three planted worlds built by
`experiments/ph_optimum_planted_controls.py` on the local branch `ph-controls-1207` (not pushed): 53 genes, 53
proteins, 91 to 93 reactions, 40 metabolites, five compartments, 240 perturbations, 8 symptoms. Control 2 was run
from commit `185088ff` on 7 December 2026, 20:02 UTC; control 3's 324 fits from `185088ff` (115) and `4b3b3806` (209)
the same day. **Nothing here is measured on v5 or on any release of the project's graph**, and no real symptom label
was read. Where this record says "the worlds" it means those three.

**What was read.** The results page `results.md` (185 kB) in full for its prose, criteria, review, worlds, deviations
and facts, with its tables read partly on the page and partly through recomputation (section 1 says which cells);
`control2.json` and
`control3.json`; the script at the branch head; the Fable report the controls were designed from
(`E_identifiability_control.md`, sections 0 to 2 and 4 to 7) and its verification (K5 to K7, M1 to M6); row 9.135 of
`docs/open_decisions.md` on `origin/main` at `5a6cd996`. The page and its inputs are in the session's scratch folder
`ph_controls_1207/` and are not in the repository; the record of report E is being written under another brief.
**No literature was newly read.** Rothenberg 1971 (local identifiability as a nonsingular information matrix) is
cited through report E, which read its abstract; this record rests nothing on it beyond what the standard error
below is by arithmetic, and adds no bibliography entry.

**The row this reading serves** (row 9.135, `origin/main` `5a6cd996`; the sentences quoted are the row's, and the owner's own words are the ones the row itself puts in quotation marks): an enzyme with no measured optimum in
any species takes "an optimum and a width learned per protein and shared across every compartment the protein acts
in"; "The owner doubts that the sharing pins the pair ("even i'm skeptical of it"), and on 7 December 2026 approved
two label-blind controls on planted worlds: an output Jacobian and mirror check, and planted recovery with a null
world." The criteria below were **proposed by the session's brief of 7 December 2026 and are not ruled by the
owner**; they were committed in `eb838355` (15:25 UTC) before anything ran:

- "Control 2: if the (centre, width) pair has rank one, or the mirror changes no output, for most proteins of a
  world, the pair is not identifiable there and the centre would be frozen (at rest, or the weight normalised at
  rest) for those proteins."
- "Control 3: if side-of-rest accuracy in world A is near one half, or the drift of learned centres from rest in
  world B is as large as the recovered offsets in world A, the learned centre is not recovering an optimum."

Words used below. **Arm**: one of the twelve builds of the weight, named `where/form/deviation/attachment`:
where the weight sits (`post_loop`, or `inside` the solve), its form (`raw`, or `normalised` to 1 at rest), the
deviation term (`inert`, the as-built state, or `live`), and for the inside arms whether it sits on the catalysis
`edge` or the reaction `node`. **Group**: proteins by number of distinct resting pH values of their compartments, one
(25 per world), two (12), three or more (10). **r_p**: the mean resting pH of a protein's compartments, where the
owner ruled the learned optimum starts. **Head**: the readout from the field to symptom probabilities, either
`untrained` (the package's gate as constructed) or `planted` (the head that generated the labels). **Bernoulli
labels**: one 0/1 draw per (perturbation, symptom), the brief's labels; **expected labels**: the planted
probabilities themselves as targets, the limit of infinitely many label draws.

## 0. Short answers

1. **Control 2, as the criterion's column is defined (rank at most one at 1e-7, or mirror-blind).** With the
   deviation inert, the one-resting-value group meets it in every arm, world and seed of the centre (share 1.00), and
   under the normalised form every group does (share 1.00, by construction: nothing depends on the pair). With the
   deviation live, no group meets it in any arm (share 0.00 at 1e-7, one protein excepted). Under the raw inert form
   the groups at two and at three or more resting values read 0.00 at 1e-7. Over a whole world the raw inert arms
   read 25 of 47 = 0.53 in every configuration, which is the worlds' own group mix.
2. **The answer turns on the tolerance in 36 of 216 cells, and the tolerance measures an angle, not a size.** The
   rank is taken on unit-length columns, so it measures only the angle between the centre's and the width's effect
   and is blind to how small both are. The build also printed a reading that has no tolerance, the standard error of
   the centre. It is not the criterion's column, and whether it is read in the criterion's place, beside it or not at
   all is the owner's choice (section 8, Q1 and Q3). What it reads: **with the head's gates free, no protein in any
   arm, world, seed or head has a centre located to within 1 pH unit** by one label per (perturbation, symptom). In the three raw inert arms the error is infinite to
   rounding for every one of the 47 proteins, at two and at three or more resting values as much as at one: the
   head's per-node gates reproduce the centre's effect exactly, so there the sharing across compartments pins
   nothing. In the six live arms it is finite and large (planted head: median 809 pH units, smallest 2.0).
3. **Control 3, first clause (side of rest in world A).** On Bernoulli labels the fitted centre is on the planted
   side of r_p for 335 of 675 one-value proteins (0.50), 188 of 324 two-value (0.58) and 164 of 270 three-or-more
   (0.61), pooled over the nine arms whose centres can move; a start that never moves scores 0.45, 0.58 and 0.67 on
   the same proteins. The page's per-slot accuracy reads 0.50 / 0.66 / 0.71, but its level for a centre left at r_p
   is 0.71 and 0.73 in the two larger groups, not one half. So on the labels the brief asked for, the fit does no
   better than not moving, in every group. On expected labels it reads 0.60 / 0.78 / 0.90: the side is recoverable
   in the infinite-data limit for proteins at two or more resting values, and for one-value proteins only in the
   normalised live arms (0.75 to 0.81 against 0.45 to 0.57 in the raw arms, head gate fixed).
4. **Control 3, second clause (world B's drift beside world A's offsets).** In the null world, where no optimum is
   planted, the learned centres end a median 0.15 to 1.02 pH units from r_p in the raw arms and 0.2 to 4.1 in the
   normalised live arms; world A's fitted offsets are 0.70 to 1.12 and 0.76 to 3.73, its planted ones 0.87 to 1.07.
   B's drift is at least half of A's fitted offset in 22 of the 27 (arm, group) cells that can move, and at least
   equal in 12. It stays that large on expected labels (at least half in 27 of 27), and for one-value proteins,
   where the null is exactly representable, it is 0.39 to 0.67 in the raw arms with no label noise at all: the
   centre is taking up the planted gain differences.
5. **Whether the two criteria come out against the learned pair depends on readings the owner has not chosen, and
   none is chosen here.** Each line below names the reading it rests on.
   - **Control 2** reads no labels. As written, at 1e-7 and by group, it goes against the pair (share 1.00) for the
     one-value group in the six arms with the deviation inert, and for every group in the three normalised inert
     arms, where it does so by construction and so counts neither way (section 4, point 1). **The arms and groups
     that pass control 2 as written** (share 0.00): every group in the six live arms, one protein excepted, and the
     two-value and three-or-more groups in the three raw inert arms. By whole world at a bare majority the raw inert
     arms fail (0.53, the worlds' own group mix) and the live arms pass. Under the standard error with the gates
     free, which is not the criterion (Q3), no arm has a protein located to within 1 pH.
   - **Control 3**, on Bernoulli labels (the brief's), in the nine arms whose centres can move; the three normalised
     inert arms cannot move a centre and count neither way. The first clause is met in every group if "near one
     half" means "no better than an unmoved centre", and in the one-value group alone if it is read literally of the
     page's per-slot column, where the larger groups read 0.66 and 0.71. The second clause is met in 22 of the 27
     (arm, group) cells if "as large as" means at least half of world A's fitted offset, in 12 if it means at least
     equal, and in no group of `inside/normalised/live/node` with world B against world A. On expected labels the
     first clause is not met for proteins at two or more resting values (section 3.6).
   - Two things bear on how far either answer carries: the worlds lean *towards* identifiability in most respects
     (section 5); and one arm family, normalised with the deviation live, is the only one in which a centre's side is
     carried by anything a gate or a gain cannot imitate, and it is also the family whose fits ran away on Bernoulli
     labels in two of its three arms (fitted offsets of 2 to 4 pH units and a held-out loss above the planted
     model's), and the only family in which fits ended above their start by more than 1e-6, the page's threshold (20
     of them; nine more fits, in the three normalised inert arms, end above their start by 9e-14 to 8e-13, which is
     rounding).
6. **What is not shown.** That a learned optimum fails on v5: the worlds are 53 proteins with a planted head. That
   the normalised live form works: its side-of-rest recovery exists only on expected labels. Which reading of
   "most", "near one half" and "as large as" the criteria take: those are the owner's (section 8).

## 1. What was recomputed, and what reproduced

Everything below was computed from the per-protein records of `control2.json` and the per-protein and per-slot
records of `control3.json`, not from the group summaries those files also carry. The scripts and their output are in
the folder `ph_optimum_controls_reading_2026-12-08/` beside this record.

| check | script and output | result |
|---|---|---|
| Control 2: rank, the criterion's share, the wider column and the gate span at 1e-7, 1e-4 and 1e-2, the four standard errors, the no-mirror and second-solution counts, per (head, seed, arm, group) and world | `recompute_control2.py`, `control2_recompute.log`, `control2_cells.csv` | 0 of the per-world values differ from the JSON's own summaries; 4,104 printed cells of the page's twelve second tables compared, 0 differ |
| "36 of the 216 cells move by 0.25 or more" between 1e-7 and 1e-2 | same log, which lists them | 36, the same cells |
| Control 2 run again for two configurations at the branch head `4b3b3806` (world 0, planted head, `post_loop/raw/live`, c = r_p + 1; world 1, untrained head, `inside/raw/inert/edge`, c = r_p - 1) | `rerun_one_configuration.py`, `.log`, `.json`, `rerun_sigma2_detail.log` | every norm, singular value above rounding, mirror change and standard error below 1e12 agrees to a relative 1e-11 or better; a standard error of 1e12 or more (a rounding-level residual) is compared only as being that large in both runs, which every such value is, and not to 1e-11; the smaller singular values of the one-value proteins differ at the level of 1e-16 against 2e-16, which changes no count at any tolerance |
| Control 3: side-of-rest accuracy per slot, per fit and group | `recompute_control3.py`, `control3_recompute.log` | 0 of 432 differ from the JSON's summaries; 144 of 144 printed cells agree |
| Control 3: the M4 table | `make_record_tables.py`, `table_control3_m4.md` | all 48 cells identical to the page's |
| Control 3: fits ending above their start by more than 1e-6 (the page's threshold); unsettled counts; non-finite fits; rejected steps | `control3_recompute.log` | 20 of 324, split as the page says (15 edge, 5 node; largest rise 0.0537); unsettled most 3 / 11 / 17 (A), 10 / 17 / 24 (B), 4 / 15 / 15 (B clean) at the start, the end and at some step, held-out 3 / 7 / 4; 0 non-finite; 0 rejected |
| Control 3: head gate free under Bernoulli labels | same | training 0.520 to 0.586; held-out 0.7015 to 0.7638 against the planted model's 0.617 to 0.632 (the page prints the lower end as 0.702; section 6) |

Read on the page and not recomputed: control 2's main tables (norms, singular-value ratios, mirror changes,
perturbations moved, seconds), control 3's width, slope and discount columns, and the world B loss table.

Added by this reading, and not on the page: the criterion's share over a whole world
(`control2_whole_world.csv`); the distribution of the standard error over proteins
(`control2_standard_errors.py`, `.txt`); the side of r_p per protein, and what a centre left exactly at r_p scores
per slot; world B's drift as a ratio of world A's; pooled correlations and errors (`control3_recompute.log`). The
tables in sections 2 and 3 are written by `make_record_tables.py`.

## 2. Control 2 against its criterion

### 2.1 What the criterion leaves open

The sentence has four words whose meaning decides the answer, none of them ruled: **"most"** (a majority, or
something stronger); **"of a world"** (of all 47 weighted proteins, or of each group); **"rank one"** (the column
counts rank at most one, so a pair with no effect at all, rank zero, counts too; and at which tolerance); and **the
point at which it is read** (three seeds of the centre, c = r_p and r_p +/- 1, and two heads). The tables give every
combination; this section reads each without choosing.

### 2.2 The criterion's share per cell

Each cell is the share of the group's proteins with rank at most one **or** mirror-blind, at tolerances
1e-7 / 1e-4 / 1e-2, mean over the three worlds. A protein with no testable mirror enters by its rank alone.

| arm | group | untrained head: c = r_p | c = r_p + 1 | c = r_p - 1 | planted head: c = r_p | c = r_p + 1 | c = r_p - 1 |
|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.14 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.39 |
| post_loop/raw/inert/own_field | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.20 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.31 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.17 |
| post_loop/raw/live/own_field | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.07 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| post_loop/normalised/inert/own_field | three or more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| post_loop/normalised/live/own_field | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.56 | 0.00 / 0.42 / 0.94 | 0.00 / 0.44 / 0.94 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.06 |
| inside/raw/inert/edge | three or more | 0.00 / 0.03 / 0.83 | 0.00 / 0.27 / 1.00 | 0.00 / 0.17 / 1.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.41 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.39 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.42 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 |
| inside/raw/live/edge | three or more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/normalised/inert/edge | three or more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.03 | 0.01 / 0.04 / 0.60 | 0.00 / 0.00 / 0.47 | 0.00 / 0.00 / 0.03 | 0.01 / 0.04 / 0.61 | 0.00 / 0.00 / 0.51 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.03 |
| inside/normalised/live/edge | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.50 | 0.00 / 0.00 / 0.44 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.06 |
| inside/raw/inert/node | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.30 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.37 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 |
| inside/raw/live/node | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/normalised/inert/node | three or more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.07 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 |
| inside/normalised/live/node | three or more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 |

Read by arm family:

- **Normalised, deviation inert (three arms).** 1.00 in every cell. This is by construction (section 4): the weight
  is exactly 1 at rest and the deviation is exactly 0, so no output depends on either parameter. It says what report
  E's section 7 already said in words: "under the normalised form nothing can be [learned]" while the deviation is
  inert.
- **Raw, deviation inert (three arms; the as-built state with a per-protein centre added).**
  - One resting value: 1.00 in every cell. At c = r_p the pair has no first-order effect (rank zero: the Gaussian is
    flat at its peak). At c = r_p +/- 1 it has rank exactly one, in all 150 (protein, world, seed) readings per arm:
    a single static discount cannot carry two parameters. This is report E's algebra (its section 2) confirmed on
    the build, in every arm including the two inside the solve.
  - Two resting values: 0.00 at 1e-7 everywhere. At 1e-4 it stays 0.00 except `inside/raw/inert/edge` under the
    untrained head (0.42 to 0.44 at c = r_p +/- 1); at 1e-2 and c = r_p +/- 1 it is 0.31 to 0.94 under the untrained
    head and 0.06 to 0.39 under the planted head.
  - Three or more: 0.00 at 1e-7; at 1e-2 and c = r_p +/- 1, 0.27 to 1.00 (untrained) and 0.03 to 0.23 (planted).
- **Deviation live (six arms).** 0.00 at 1e-7 and at 1e-4 in every cell but one (`inside/normalised/live/edge`, one
  value, c = r_p + 1: 0.01 and 0.04, one and three proteins of 75). At 1e-2 the one-value group reads 0.31 to 0.43
  in the raw live arms and 0.47 to 0.61 in `inside/normalised/live/edge` at c = r_p +/- 1 (0.01 to 0.23 in the
  other two normalised live arms); the other groups read 0.00 to 0.42 (untrained) and 0.00 to 0.17 (planted).

**"Proteins with no mirror at this seed."** At c = r_p the 25 one-value proteins of each world have no mirror to
test (their mirror is the centre itself): 75 per (head, arm), 1,800 readings in all, and none at c = r_p +/- 1. So at
c = r_p the mirror half of the criterion is silent for 25 of 47 proteins, and their share there is their rank alone:
1.00 in the six inert arms (rank zero) and 0.00 in the six live arms (rank two).

### 2.3 Over a whole world

The criterion says "for most proteins of a world". Taking all 47 weighted proteins of a world together, the share
runs as below over the nine (world, seed of the centre) configurations of each arm and head; the number in brackets
is how many of the nine exceed one half.

| arm | untrained head: 1e-7 | 1e-4 | 1e-2 | planted head: 1e-7 | 1e-4 | 1e-2 |
|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | 0.53 to 0.53 (9) | 0.53 to 0.53 (9) | 0.53 to 0.70 (9) | 0.53 to 0.53 (9) | 0.53 to 0.53 (9) | 0.55 to 0.77 (9) |
| post_loop/raw/live/own_field | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.34 (0) | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.38 (0) |
| post_loop/normalised/inert/own_field | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) |
| post_loop/normalised/live/own_field | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.04 (0) | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.02 (0) |
| inside/raw/inert/edge | 0.53 to 0.53 (9) | 0.53 to 0.77 (9) | 0.79 to 1.00 (9) | 0.53 to 0.53 (9) | 0.53 to 0.53 (9) | 0.53 to 0.62 (9) |
| inside/raw/live/edge | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.53 (2) | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.34 (0) |
| inside/normalised/inert/edge | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) |
| inside/normalised/live/edge | 0.00 to 0.02 (0) | 0.00 to 0.04 (0) | 0.00 to 0.43 (0) | 0.00 to 0.02 (0) | 0.00 to 0.04 (0) | 0.00 to 0.40 (0) |
| inside/raw/inert/node | 0.53 to 0.53 (9) | 0.53 to 0.53 (9) | 0.53 to 0.77 (9) | 0.53 to 0.53 (9) | 0.53 to 0.53 (9) | 0.53 to 0.62 (9) |
| inside/raw/live/node | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.49 (0) | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.34 (0) |
| inside/normalised/inert/node | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) | 1.00 to 1.00 (9) |
| inside/normalised/live/node | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.17 (0) | 0.00 to 0.00 (0) | 0.00 to 0.00 (0) | 0.00 to 0.15 (0) |

The raw inert arms read exactly 25 of 47 = 0.532 at 1e-7 in every configuration: the one-value group and nothing
else. A bare majority is therefore met there at every tolerance, and it is met **because the build drew 25
one-value proteins of 47** (the brief named no sizes). With 23 it would not be. In Human-GEM 2.0.1, by report E's
count of 7 December 2026, 1,688 of 2,290 catalysing genes (73.7%) sit at one resting value, so the same per-group
shares on that mix would give about 0.74, not 0.53; that is arithmetic on a count of a model file, not a measurement
on a graph. In the live arms no world reaches one half at 1e-7 or 1e-4, and two of nine do at 1e-2 in one arm
(`inside/raw/live/edge`, untrained head, 0.51 and 0.53).

### 2.4 The second-solution column (beside the criterion, not part of it)

A protein at two resting values has a second (centre, width) with the same static discounts in both compartments
(report E, section 2). Inside the width bounds it exists for 23 of the 36 two-value proteins (8 / 7 / 8 per world)
at c = r_p +/- 1, and for none at c = r_p. In each of the six inert arms all 23 leave every output unchanged to
1e-12; in each of the six live arms none does. Counting those proteins too, the two-value group in the raw inert
arms reads (1e-7 / 1e-4 / 1e-2):

| arm | untrained head: c = r_p + 1 | c = r_p - 1 | planted head: c = r_p + 1 | c = r_p - 1 |
|---|---|---|---|---|
| post_loop/raw/inert/own_field | 0.64 / 0.64 / 0.89 | 0.64 / 0.64 / 0.89 | 0.64 / 0.64 / 0.83 | 0.64 / 0.64 / 0.86 |
| inside/raw/inert/edge | 0.64 / 0.94 / 1.00 | 0.64 / 0.94 / 1.00 | 0.64 / 0.64 / 0.72 | 0.64 / 0.64 / 0.67 |
| inside/raw/inert/node | 0.64 / 0.64 / 0.94 | 0.64 / 0.64 / 0.97 | 0.64 / 0.64 / 0.72 | 0.64 / 0.64 / 0.67 |

So under the raw inert form 64% of the two-value proteins (23 of 36) are two-fold ambiguous at any tolerance, which
the criterion's own column reads as 0.00 because the mirror it tests is not the ambiguity these proteins have. No
other group or arm family changes.

### 2.5 The standard error of the centre: the reading with no tolerance

For each protein the build computed the Cramer-Rao standard error of its centre in pH units, for one Bernoulli label
per (perturbation, symptom) drawn from the configuration's own probabilities (240 x 8 = 1,920 labels, less the
perturbations left out), four ways: the width held; the width free; the width and the head gates of the protein's
reaction and protein nodes free; and those and its compartments' sensitivities free. It is a lower bound on the
error of any unbiased estimate from that many labels at that point, it uses no rank tolerance, and each parameter
freed can only raise it. One label per output is also the regime of the real data (a compound either carries a
symptom label or does not), so the figure needs no scaling to be read, only the caveat that the worlds have 1,920
outputs and a planted head.

Medians at c = r_p + 1 as the page gives them (mean over the worlds of the group's median), and the best protein
under the planted head. "r" is a value of 1e12 or more, the reciprocal of a residual at rounding level: the freed
parameters reproduce the centre's column and the centre is not locally identifiable in that reading. The normalised
inert arms are left out; every one of their readings is infinite.

| arm | group | untrained head: width held / width free / gates free / sensitivities free | planted head: the same four | planted head: smallest over proteins, worlds and seeds (width held; all free) | planted head: proteins below 1 pH (width held; all free) of |
|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 89.9 / r / r / r | 105 / r / r / r | 0.55; r | 19; 0 of 225 |
| post_loop/raw/inert/own_field | two | 110 / 3686 / r / r | 59.2 / 1165 / r / r | 0.53; r | 10; 0 of 108 |
| post_loop/raw/inert/own_field | three or more | 70.1 / 2508 / r / r | 2.13 / 123 / r / r | 0.49; r | 30; 0 of 90 |
| post_loop/raw/live/own_field | one | 93.9 / 4669 / 2.6e4 / 3.1e4 | 107 / 3006 / 1.1e4 / 1.1e4 | 0.56; 2.43 | 20; 0 of 225 |
| post_loop/raw/live/own_field | two | 109 / 1508 / 1.2e4 / 1.3e4 | 59.0 / 764 / 2891 / 2935 | 0.54; 8.38 | 11; 0 of 108 |
| post_loop/raw/live/own_field | three or more | 68.6 / 934 / 4321 / 5182 | 2.09 / 12.5 / 167 / 171 | 0.49; 4.18 | 28; 0 of 90 |
| post_loop/normalised/live/own_field | one | 1136 / 1.0e4 / 1.9e4 / 2.3e4 | 458 / 5603 / 7185 / 7318 | 0.59; 2.49 | 5; 0 of 225 |
| post_loop/normalised/live/own_field | two | 861 / 3595 / 6141 / 7066 | 508 / 1139 / 1396 / 1406 | 1.95; 8.80 | 0; 0 of 108 |
| post_loop/normalised/live/own_field | three or more | 466 / 1417 / 2873 / 3778 | 18.2 / 55.8 / 115 / 117 | 1.48; 8.16 | 0; 0 of 90 |
| inside/raw/inert/edge | one | 75.9 / r / r / r | 12.3 / r / r / r | 0.51; r | 23; 0 of 225 |
| inside/raw/inert/edge | two | 96.7 / 3.7e5 / r / r | 10.3 / 37.4 / r / r | 0.52; r | 11; 0 of 108 |
| inside/raw/inert/edge | three or more | 57.6 / 1.7e5 / r / r | 1.84 / 7.49 / r / r | 0.41; r | 28; 0 of 90 |
| inside/raw/live/edge | one | 81.6 / 6502 / 2.4e5 / 2.4e5 | 10.6 / 497 / 2095 / 2157 | 0.51; 2.82 | 21; 0 of 225 |
| inside/raw/live/edge | two | 96.7 / 3086 / 4.9e4 / 4.9e4 | 10.3 / 33.7 / 1113 / 1114 | 0.53; 26.9 | 12; 0 of 108 |
| inside/raw/live/edge | three or more | 58.8 / 2219 / r / 4.2e11 | 1.81 / 6.80 / 305 / 307 | 0.40; 4.61 | 28; 0 of 90 |
| inside/normalised/live/edge | one | 2398 / 6.6e5 / 5.0e7 / 5.0e7 | 248 / 4.4e4 / 5.9e4 / 5.9e4 | 1.36; 2.79 | 0; 0 of 225 |
| inside/normalised/live/edge | two | 803 / 6413 / 2.5e4 / 2.5e4 | 92.8 / 487 / 749 / 751 | 2.58; 10.5 | 0; 0 of 108 |
| inside/normalised/live/edge | three or more | 586 / 2465 / r / r | 27.8 / 87.7 / 154 / 155 | 2.00; 8.96 | 0; 0 of 90 |
| inside/raw/inert/node | one | 81.9 / r / r / r | 14.3 / r / r / r | 0.51; r | 20; 0 of 225 |
| inside/raw/inert/node | two | 99.1 / 4745 / r / r | 11.5 / 45.0 / r / r | 0.52; r | 10; 0 of 108 |
| inside/raw/inert/node | three or more | 59.7 / 2964 / r / r | 1.93 / 7.91 / r / r | 0.40; r | 29; 0 of 90 |
| inside/raw/live/node | one | 87.5 / 8934 / 3.1e4 / 4.1e4 | 11.9 / 375 / 1092 / 1102 | 0.52; 2.85 | 19; 0 of 225 |
| inside/raw/live/node | two | 99.1 / 1550 / 1.4e4 / 1.6e4 | 11.6 / 32.6 / 713 / 727 | 0.53; 21.6 | 10; 0 of 108 |
| inside/raw/live/node | three or more | 60.4 / 1098 / 4929 / 6670 | 1.91 / 7.29 / 206 / 214 | 0.40; 4.98 | 29; 0 of 90 |
| inside/normalised/live/node | one | 1973 / 8.0e4 / 1.7e5 / 2.1e5 | 169 / 5793 / 7287 / 7431 | 1.37; 2.84 | 0; 0 of 225 |
| inside/normalised/live/node | two | 854 / 6501 / 1.1e4 / 1.3e4 | 83.5 / 520 / 623 / 634 | 2.77; 10.7 | 0; 0 of 108 |
| inside/normalised/live/node | three or more | 589 / 2289 / 6433 / 8821 | 28.1 / 74.9 / 120 / 122 | 2.15; 8.60 | 0; 0 of 90 |

Pooled over the three worlds and three seeds (`control2_standard_errors.txt`):

| head | arms | free | readings | smallest | 5th centile | median (see the note under the table) | below 0.5 pH | below 1 pH | at rounding or infinite |
|---|---|---|---|---|---|---|---|---|---|
| planted | six live | width held | 2,538 | 0.40 | 0.84 | 31 | 5 | 183 | 0 |
| planted | six live | width free | 2,538 | 0.64 | 3.8 | 247 | 0 | 10 | 1 |
| planted | six live | width and gates free | 2,538 | 2.0 | 24.5 | 809 | 0 | 0 | 1 |
| planted | six live | and sensitivities free | 2,538 | 2.4 | 27 | 820 | 0 | 0 | 1 |
| planted | three raw inert | width held | 1,269 | 0.40 | 0.64 | 10.6 | 5 | 180 | 225 |
| planted | three raw inert | width free | 1,269 | 0.64 | 2.4 | r | 0 | 10 | 675 |
| planted | three raw inert | width and gates free | 1,269 | r | r | r | 0 | 0 | 1,269 |
| untrained | six live | width held | 2,538 | 5.9 | 29.5 | 279 | 0 | 0 | 0 |
| untrained | six live | width and gates free | 2,538 | 99 | 715 | 12,000 | 0 | 0 | 263 |
| untrained | three raw inert | width held | 1,269 | 6.0 | 21 | 118 | 0 | 0 | 225 |
| untrained | three raw inert | width and gates free | 1,269 | r | r | r | 0 | 0 | 1,269 |

The median column is the usual median (the mean of the two middle values of an even count), recomputed on 8
December 2026 after the check. `control2_standard_errors.py` prints the upper of the two middle values, so its
`.txt` reads 248, 810, 821 and 280 where this table reads 247, 809, 820 and 279; the other rows agree to the figures
printed.

What this shows, in the order the four readings free things:

1. **With everything else held at the truth**, a centre is located to within 1 pH unit for 183 of 2,538 readings
   in the live arms (7%) and 180 of 1,269 in the raw inert arms (14%), under the planted head only; the best is
   0.40. Under the untrained head none is, the best being 5.9.
2. **Freeing the width** removes the one-value proteins in the raw inert arms entirely (675 of 675 at rounding:
   the rank-one pair of section 2.2) and leaves 10 readings below 1 pH in each family, all in the three-or-more
   group.
3. **Freeing the head's gates** takes every protein of every group in the raw inert arms to rounding level: 1,269
   of 1,269 under each head. This is the verification's item M1 measured: with the deviation inert, a static
   discount on a node is reproduced by that node's gates, and each compartment's discount sits on its own nodes. So
   in the as-built state **the sharing across compartments does not pin the pair for the proteins at two, or at
   three or more, resting values either**, once the gates are learned, which in the registered model they are (measured here on the script's one-channel
   copy of the head; section 5.4 says what that does and does not carry to the package's encoder). The
   gate-span column says the same at every tolerance (1.00 with the protein node's gates). In the live arms the
   smallest error is then 2.0 pH and the median 809.
4. **Freeing the sensitivities** (item M2) changes little beyond that: medians rise by a few per cent, the
   smallest to 2.4.

A standard error of 809 pH units means the labels of one such world do not constrain the centre at all on the scale
that matters (planted offsets are 0.5 to 1.5). With n independent replicates of every label it falls by the square
root of n: reaching 0.5 pH from the planted-head live median with the gates free would take about (809 / 0.5)^2, 2.6
million replicates, and from the best protein's 2.0, sixteen. Real labels have no replicates. These are local
figures at c = r_p +/- 1 and r_p with width 1.5; control 3 is the non-local check, and agrees (section 3.5).

### 2.6 Where the answer turns on the tolerance, and what the tolerance measures

In 36 of the 216 cells the criterion's share at 1e-2 exceeds that at 1e-7 by 0.25 or more
(`control2_recompute.log` lists them). The largest are `inside/raw/inert/edge` under the untrained head: two values
0.00 / 0.42 to 0.44 / 0.94 at c = r_p +/- 1 and 0.00 / 0.00 / 0.56 at c = r_p; three or more 0.00 / 0.17 to 0.27 /
1.00 and 0.00 / 0.03 / 0.83. Sixteen of the 36 are one-value cells in live arms (0.00 at 1e-7 and, but for two
cells, at 1e-4; 0.31 to 0.61 at 1e-2). Only 3 of the 216 move by 0.25 or more already at 1e-4, all in
`inside/raw/inert/edge` under the untrained head at c = r_p +/- 1.

The singular values are of two columns each scaled to length one, so the smaller one is a function of the angle
between the centre's and the width's effect alone: it is at or below 1e-2 when the two directions are within about
0.8 of a degree, at or below 1e-4 within about 0.008 of a degree, and at 1e-7 only when they coincide to rounding.
Two consequences:

- **1e-7 is a test for exact collinearity.** It finds the algebraic cases (one static discount; a zero derivative)
  and nothing else. A pair at 1 degree apart whose every output moves by 1e-4 counts as rank two.
- **No tolerance sees size.** The median norm of the centre's column over all 1,920 outputs is 3e-4 to 3e-3 in the
  first table the page prints (untrained head, c = r_p); the rank is the same whether it is 1e-3 or 1e3. The
  standard error is the reading that combines the angle, the size and the nuisance parameters, which is why it
  separates what the three tolerances blur: under the planted head `inside/raw/live/node`, three or more, reads
  0.00 at all three tolerances and has a median error of 206 pH with the gates free.

### 2.7 Control 2 read against its criterion

- **As written, at the tolerance the column was defined with (1e-7), by group.** The pair "is not identifiable" for
  the one-value group whenever the deviation is inert (every arm, every seed, both heads), and for every group under
  the normalised inert form. It is identifiable by this test for every group whenever the deviation is live, and
  for the two-value and three-or-more groups under the raw inert form.
- **By whole world.** Majority reading: met in the raw inert arms (0.53) and the normalised inert arms (1.00), not
  in the live arms. Any stricter reading of "most" (two thirds, three quarters): met in the normalised inert
  arms at every tolerance, and in the raw inert arms only in some configurations and only at 1e-2 (0.53 to 1.00), or at 1e-4
  in the one arm `inside/raw/inert/edge` under the untrained head (0.53 to 0.77).
- **At 1e-4**: as at 1e-7, except `inside/raw/inert/edge` under the untrained head, where the two larger groups
  start to fail (0.17 to 0.44).
- **At 1e-2**: under the untrained head the raw inert arms' larger groups mostly fail in the edge arm (0.56 to
  1.00) and partly elsewhere (0.27 to 0.50 at c = r_p +/- 1); under the planted head they mostly do not (0.03 to
  0.39). The one-value group in the live arms reads 0.31 to 0.61 at c = r_p +/- 1.
- **By the standard error with the gates free**: the criterion's conclusion ("not identifiable there") holds for
  every protein of the raw inert arms exactly, and in the live arms the pair is identifiable in the formal sense
  (the information matrix is nonsingular for all but one reading under the planted head) and not in any practical
  one (no reading below 2 pH).
- **What the criterion's column misses**, both in the direction of reading the pair as identifiable when it is not:
  the two-value proteins' second solution (section 2.4), and the gates (section 2.5, point 3). Its 0.00 for the two
  larger groups under the raw inert form is therefore not evidence that the sharing pins them.

## 3. Control 3 against its criterion

324 fits: 3 worlds x 12 arms x 9 fits (world A on Bernoulli and on expected labels, each with the head gate fixed
and free; world B, the null, on both kinds of label with edge gates off and on; world B clean on Bernoulli labels).
Every fit ended finite and no step was rejected. Each world has 240 perturbations, 180 in training and 60 held out
(176 to 178 and 58 to 60 in world A's two normalised live inside arms, where some planted perturbations do not
settle and have no label), so a fit sees about 1,440 labels.

### 3.1 What the criterion leaves open

**"Side-of-rest accuracy"**: the page's column is per (protein, compartment) slot, about each compartment's own
rest; a per-protein reading about r_p is the other candidate, and they differ (section 3.2). **"Near one half"**: no
number. **"As large as"**: no number, and "the recovered offsets in world A" can mean the fitted offsets (what was
recovered) or the planted ones (what there was to recover); the tables carry both. **Which labels**: the brief asked
for Bernoulli labels; the build added expected labels to separate what noise hides from what the form hides.
**Which arm**: twelve, of which three cannot move a centre at all.

### 3.2 Side of rest in world A

The page's column, and beside it the count of proteins whose fitted centre is on the planted side of r_p, pooled
over the three worlds (75, 36 and 30 proteins per arm). Each cell: per-slot accuracy; per-protein hits.

| arm | Bernoulli, head gate fixed: one | two | three or more | Bernoulli, head gate free: one | two | three or more | expected, head gate fixed: one | two | three or more | expected, head gate free: one | two | three or more |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | 0.56; 42/75 | 0.68; 19/36 | 0.79; 22/30 | 0.57; 43/75 | 0.62; 16/36 | 0.79; 19/30 | 0.49; 37/75 | 0.72; 24/36 | 0.86; 26/30 | 0.48; 36/75 | 0.65; 20/36 | 0.88; 24/30 |
| post_loop/raw/live/own_field | 0.49; 37/75 | 0.72; 22/36 | 0.77; 21/30 | 0.52; 39/75 | 0.65; 23/36 | 0.79; 21/30 | 0.53; 40/75 | 0.79; 26/36 | 0.88; 25/30 | 0.53; 40/75 | 0.72; 22/36 | 0.90; 27/30 |
| post_loop/normalised/inert/own_field | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 |
| post_loop/normalised/live/own_field | 0.55; 41/75 | 0.53; 20/36 | 0.51; 14/30 | 0.55; 41/75 | 0.50; 16/36 | 0.53; 13/30 | 0.75; 56/75 | 0.88; 25/36 | 0.91; 26/30 | 0.68; 51/75 | 0.89; 28/36 | 0.92; 25/30 |
| inside/raw/inert/edge | 0.49; 37/75 | 0.64; 21/36 | 0.72; 18/30 | 0.51; 38/75 | 0.62; 19/36 | 0.74; 18/30 | 0.47; 35/75 | 0.82; 31/36 | 0.90; 28/30 | 0.48; 36/75 | 0.72; 32/36 | 0.90; 27/30 |
| inside/raw/live/edge | 0.47; 35/75 | 0.74; 25/36 | 0.74; 18/30 | 0.43; 32/75 | 0.64; 20/36 | 0.71; 18/30 | 0.57; 43/75 | 0.81; 29/36 | 0.91; 28/30 | 0.55; 41/75 | 0.72; 31/36 | 0.91; 29/30 |
| inside/normalised/inert/edge | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 |
| inside/normalised/live/edge | 0.51; 38/75 | 0.51; 16/36 | 0.64; 18/30 | 0.48; 36/75 | 0.53; 15/36 | 0.61; 17/30 | 0.81; 61/75 | 0.88; 28/36 | 0.88; 25/30 | 0.84; 63/75 | 0.96; 32/36 | 0.90; 26/30 |
| inside/raw/inert/node | 0.52; 39/75 | 0.65; 23/36 | 0.72; 18/30 | 0.53; 40/75 | 0.68; 16/36 | 0.75; 20/30 | 0.45; 34/75 | 0.79; 31/36 | 0.91; 28/30 | 0.41; 31/75 | 0.69; 25/36 | 0.90; 28/30 |
| inside/raw/live/node | 0.44; 33/75 | 0.76; 24/36 | 0.75; 18/30 | 0.41; 31/75 | 0.68; 18/36 | 0.73; 20/30 | 0.55; 41/75 | 0.79; 30/36 | 0.91; 28/30 | 0.60; 45/75 | 0.72; 26/36 | 0.91; 29/30 |
| inside/normalised/inert/node | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 | 0.45; 34/75 | 0.71; 21/36 | 0.76; 20/30 |
| inside/normalised/live/node | 0.44; 33/75 | 0.69; 18/36 | 0.71; 17/30 | 0.45; 34/75 | 0.68; 17/36 | 0.77; 17/30 | 0.75; 56/75 | 0.85; 29/36 | 0.91; 28/30 | 0.79; 59/75 | 0.88; 31/36 | 0.91; 27/30 |

**The level that means "no information" is not one half in the per-slot column.** For a protein in several
compartments r_p is the mean of their rests, so where r_p lies relative to each compartment's rest is fixed by
geometry, and a planted centre 0.5 to 1.5 away from r_p usually lies on the same side of a distant compartment's
rest as r_p does. A centre left exactly at r_p scores 51 of 72 slots (0.71) in the two-value group and 77 of 105
(0.73) in the three-or-more group; the page states the same thing as its unmoved start, 0.45 / 0.71 / 0.76 (the
three normalised inert rows above, whose centres are within 1e-15 of their start, r_p +/- 0.05 with the sign drawn
at random). The per-protein side of r_p has one half as its chance level; the unmoved start happens to score 34 of
75, 21 of 36 and 20 of 30 on it.

Pooled over the nine arms whose centres can move (the arms share worlds, proteins and labels, so the pooled counts
are not independent draws and no interval is put on them; a single arm's 36 or 30 proteins carry a 95% interval of
about +/- 0.16):

| labels, head gate | one: per slot | per protein | two: per slot (a centre at r_p: 0.71) | per protein | three or more: per slot (at r_p: 0.73) | per protein |
|---|---|---|---|---|---|---|
| Bernoulli, fixed | 0.50 | 335/675 = 0.50 | 0.66 | 188/324 = 0.58 | 0.71 | 164/270 = 0.61 |
| Bernoulli, free | 0.49 | 334/675 = 0.49 | 0.62 | 160/324 = 0.49 | 0.72 | 163/270 = 0.60 |
| expected, fixed | 0.60 | 403/675 = 0.60 | 0.81 | 253/324 = 0.78 | 0.90 | 242/270 = 0.90 |
| expected, free | 0.60 | 402/675 = 0.60 | 0.77 | 247/324 = 0.76 | 0.91 | 242/270 = 0.90 |
| unmoved start (any labels) | 0.45 | 34/75 = 0.45 | 0.71 | 21/36 = 0.58 | 0.76 | 20/30 = 0.67 |

Reading:

- **Bernoulli labels (the brief's).** One value: 0.50, in every arm between 0.44 and 0.56. Two values: per protein
  0.58, the same as the unmoved start; per slot 0.66, below what a centre at r_p scores. Three or more: per protein
  0.61 against the start's 0.67; per slot 0.71 against 0.73 and 0.76. No arm is clearly above its baseline in any
  group; the two normalised live arms `post_loop` and `inside/edge` fall below it (per slot 0.51 to 0.64 in the two
  larger groups).
- **Is the fitted centre nearer the truth than r_p is?** On Bernoulli labels with the head gate fixed, for 498 of
  1,269 proteins (0.39): 0.35 / 0.42 / 0.47 by group. The median error of the fitted centre is 1.17 pH units against
  0.97 for a centre left at r_p (1.93 in the normalised live arms). The pooled correlation between planted and
  fitted offsets from r_p is +0.02; the page's per-group correlations run from -0.20 to +0.35. On these labels
  fitting the centre is worse than leaving it at its start.
- **Expected labels (infinite data).** The side is right for 0.78 and 0.90 of the two-value and three-or-more
  proteins, and the fitted centre is nearer the truth than r_p for 0.77 and 0.89 of them (251 of 324 and 241 of 270), with a median error of
  0.45 and 0.23 pH. So for proteins at several resting values the form does carry the centre, and what control 3's
  Bernoulli rows show is a shortage of information, not an impossibility; the fit was started at the planted gains,
  head and sensitivity, though, which is a best case (section 4). For one-value proteins the side is right for 0.45
  to 0.57 in each raw arm, inert or live, and for 0.75 to 0.81 in the three normalised live arms: only the
  normalised form with a live deviation carries a one-value protein's side, as report E's section 0 argued (the
  slope at rest is what a deviation model can see, and the raw form's static discount is the same on both sides).
- **Head gate free.** On Bernoulli labels the fit overfits through the gates (section 3.5) and the side of rest is
  no better (0.49 / 0.49 / 0.60). On expected labels it is as with the gate fixed. That second result is not
  evidence that the gates leave the centre alone: the gates start at their planted values and the targets are the
  planted probabilities, so the fit starts where the gates need no change. Control 2's third standard error is the
  measurement of what the gates can absorb (section 2.5).

### 3.3 World B's drift beside world A's offsets

Median over proteins of |fitted centre - r_p|, mean over the three worlds; this is the reading the review added
because it has no floor (the per-slot offset cannot reach zero for a protein in several compartments). World B
plants every centre at its compartment's rest and gain differences edge by edge inside each relation; B clean has
no gain differences. Bernoulli labels, head gate fixed, the nine arms that can move a centre:

| arm | group | B, edge gates off | B, edge gates on | B clean | A fitted | A planted | B off over A fitted | B off over A planted |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.732 | 1.349 | 0.979 | 1.010 | 0.865 | 0.72 | 0.85 |
| post_loop/raw/inert/own_field | two | 0.881 | 0.688 | 0.689 | 1.122 | 1.072 | 0.78 | 0.82 |
| post_loop/raw/inert/own_field | three or more | 0.811 | 0.607 | 0.785 | 0.923 | 0.870 | 0.88 | 0.93 |
| post_loop/raw/live/own_field | one | 0.946 | 1.180 | 0.933 | 1.116 | 0.865 | 0.85 | 1.09 |
| post_loop/raw/live/own_field | two | 0.740 | 0.888 | 0.740 | 0.805 | 1.072 | 0.92 | 0.69 |
| post_loop/raw/live/own_field | three or more | 0.772 | 0.755 | 0.752 | 0.961 | 0.870 | 0.80 | 0.89 |
| post_loop/normalised/live/own_field | one | 3.634 | 2.833 | 2.723 | 2.671 | 0.865 | 1.36 | 4.20 |
| post_loop/normalised/live/own_field | two | 4.113 | 3.186 | 3.703 | 3.728 | 1.072 | 1.10 | 3.84 |
| post_loop/normalised/live/own_field | three or more | 2.859 | 2.187 | 2.509 | 2.451 | 0.870 | 1.17 | 3.29 |
| inside/raw/inert/edge | one | 0.147 | 6.7e-06 | 0.390 | 0.730 | 0.865 | 0.20 | 0.17 |
| inside/raw/inert/edge | two | 0.938 | 0.509 | 0.623 | 0.720 | 1.072 | 1.30 | 0.87 |
| inside/raw/inert/edge | three or more | 1.017 | 0.489 | 0.949 | 0.758 | 0.870 | 1.34 | 1.17 |
| inside/raw/live/edge | one | 0.702 | 0.359 | 0.571 | 0.699 | 0.865 | 1.00 | 0.81 |
| inside/raw/live/edge | two | 0.736 | 0.628 | 0.652 | 0.710 | 1.072 | 1.04 | 0.69 |
| inside/raw/live/edge | three or more | 0.851 | 0.322 | 0.885 | 0.842 | 0.870 | 1.01 | 0.98 |
| inside/normalised/live/edge | one | 1.746 | 1.323 | 2.137 | 1.888 | 0.865 | 0.92 | 2.02 |
| inside/normalised/live/edge | two | 3.360 | 2.788 | 3.989 | 2.862 | 1.072 | 1.17 | 3.13 |
| inside/normalised/live/edge | three or more | 1.262 | 1.799 | 2.688 | 2.686 | 0.870 | 0.47 | 1.45 |
| inside/raw/inert/node | one | 0.814 | 3.6e-07 | 0.798 | 0.997 | 0.865 | 0.82 | 0.94 |
| inside/raw/inert/node | two | 0.861 | 0.460 | 0.651 | 0.696 | 1.072 | 1.24 | 0.80 |
| inside/raw/inert/node | three or more | 0.931 | 0.482 | 0.929 | 0.910 | 0.870 | 1.02 | 1.07 |
| inside/raw/live/node | one | 0.799 | 0.423 | 0.791 | 0.850 | 0.865 | 0.94 | 0.92 |
| inside/raw/live/node | two | 0.749 | 0.704 | 0.636 | 0.732 | 1.072 | 1.02 | 0.70 |
| inside/raw/live/node | three or more | 0.861 | 0.588 | 0.931 | 0.934 | 0.870 | 0.92 | 0.99 |
| inside/normalised/live/node | one | 0.306 | 0.368 | 0.838 | 1.038 | 0.865 | 0.29 | 0.35 |
| inside/normalised/live/node | two | 0.210 | 0.275 | 1.071 | 0.966 | 1.072 | 0.22 | 0.20 |
| inside/normalised/live/node | three or more | 0.288 | 0.301 | 0.863 | 0.759 | 0.870 | 0.38 | 0.33 |

The same on expected labels (no B clean was fitted on expected labels):

| arm | group | B, edge gates off | B, edge gates on | A fitted | A planted | B off over A fitted | B off over A planted |
|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.388 | 0.305 | 0.536 | 0.865 | 0.72 | 0.45 |
| post_loop/raw/inert/own_field | two | 0.501 | 0.695 | 0.536 | 1.072 | 0.93 | 0.47 |
| post_loop/raw/inert/own_field | three or more | 0.744 | 0.454 | 0.791 | 0.870 | 0.94 | 0.85 |
| post_loop/raw/live/own_field | one | 0.561 | 0.382 | 0.649 | 0.865 | 0.87 | 0.65 |
| post_loop/raw/live/own_field | two | 0.484 | 0.682 | 0.585 | 1.072 | 0.83 | 0.45 |
| post_loop/raw/live/own_field | three or more | 0.844 | 0.522 | 0.776 | 0.870 | 1.09 | 0.97 |
| post_loop/normalised/live/own_field | one | 2.316 | 0.969 | 0.442 | 0.865 | 5.24 | 2.68 |
| post_loop/normalised/live/own_field | two | 2.374 | 1.463 | 0.678 | 1.072 | 3.50 | 2.21 |
| post_loop/normalised/live/own_field | three or more | 2.191 | 1.312 | 0.990 | 0.870 | 2.21 | 2.52 |
| inside/raw/inert/edge | one | 0.641 | 0.269 | 0.646 | 0.865 | 0.99 | 0.74 |
| inside/raw/inert/edge | two | 0.605 | 0.366 | 0.671 | 1.072 | 0.90 | 0.56 |
| inside/raw/inert/edge | three or more | 0.808 | 0.421 | 0.853 | 0.870 | 0.95 | 0.93 |
| inside/raw/live/edge | one | 0.433 | 0.337 | 0.620 | 0.865 | 0.70 | 0.50 |
| inside/raw/live/edge | two | 0.501 | 0.370 | 0.730 | 1.072 | 0.69 | 0.47 |
| inside/raw/live/edge | three or more | 0.834 | 0.487 | 0.819 | 0.870 | 1.02 | 0.96 |
| inside/normalised/live/edge | one | 1.404 | 1.407 | 0.658 | 0.865 | 2.13 | 1.62 |
| inside/normalised/live/edge | two | 2.409 | 2.419 | 0.978 | 1.072 | 2.46 | 2.25 |
| inside/normalised/live/edge | three or more | 1.875 | 1.404 | 0.619 | 0.870 | 3.03 | 2.15 |
| inside/raw/inert/node | one | 0.674 | 0.125 | 0.659 | 0.865 | 1.02 | 0.78 |
| inside/raw/inert/node | two | 0.510 | 0.349 | 0.656 | 1.072 | 0.78 | 0.48 |
| inside/raw/inert/node | three or more | 0.675 | 0.367 | 0.809 | 0.870 | 0.83 | 0.78 |
| inside/raw/live/node | one | 0.549 | 0.387 | 0.578 | 0.865 | 0.95 | 0.64 |
| inside/raw/live/node | two | 0.547 | 0.553 | 0.686 | 1.072 | 0.80 | 0.51 |
| inside/raw/live/node | three or more | 0.718 | 0.497 | 0.789 | 0.870 | 0.91 | 0.82 |
| inside/normalised/live/node | one | 0.510 | 0.271 | 0.616 | 0.865 | 0.83 | 0.59 |
| inside/normalised/live/node | two | 0.609 | 0.306 | 0.773 | 1.072 | 0.79 | 0.57 |
| inside/normalised/live/node | three or more | 0.650 | 0.273 | 0.870 | 0.870 | 0.75 | 0.75 |

Counts over the 27 (arm, group) cells:

| world B's drift is | Bernoulli, gates off | Bernoulli, gates on | B clean (Bernoulli) | expected, gates off | expected, gates on |
|---|---|---|---|---|---|
| at least world A's fitted offset | 12 | 4 | 10 | 9 | 8 |
| at least half of world A's fitted offset | 22 | 20 | 27 | 27 | 20 |
| at least world A's planted offset | 9 | 8 | 12 | 6 | 6 |
| at least half of world A's planted offset | 23 | 17 | 26 | 22 | 13 |

Reading:

- **On Bernoulli labels the null world's centres move about as far as world A's.** In the six raw arms B's drift
  with the gates off is 0.72 to 1.34 of A's fitted offset in 17 of 18 cells (the exception: `inside/raw/inert/edge`,
  one value, 0.20). The five cells below half are that one and four in the two inside normalised live arms.
- **B clean moves as far too.** With no gain differences planted, label noise alone moves the centres a median
  0.39 to 0.98 pH from r_p in the raw arms. For the one-value group B clean is an exactly representable null (the
  planted centre is the rest, and one shared centre can sit there), so its 0.39 to 0.98 is what noise does to a
  centre with nothing to find. World A's fitted offsets in the same cells are 0.70 to 1.12. On Bernoulli labels,
  then, a fitted offset in world A cannot be told from noise by its size.
- **On expected labels the drift does not go away.** With no label noise, B's centres still end 0.39 to 0.84 pH
  from r_p in the raw arms with the edge gates off, 0.69 to 1.09 of A's fitted offsets. For the one-value group,
  where the only thing the fit cannot represent is the planted gain differences, the drift is 0.39 to 0.67: this
  is the centre absorbing gain differences, the leak the criterion's second clause was written to detect. With
  the edge gates on it falls to 0.13 to 0.39 in that group (the gates take up part of the differences) and to 0.35
  to 0.70 in the others.
- **Edge gates on, Bernoulli labels.** The drift is smaller in 15 of the 18 raw cells (to zero for the one-value
  group in the two raw inert inside arms, where the page notes the centres end at r_p) and larger in the three
  `post_loop` cells (up to 1.35), but the same fits
  reach a lower training loss than with the gates off in all 36 pairs and a higher held-out loss in 34, and their
  held-out loss is above the planted model's in 35 of 36 (the page, its lines on world B's gates; no training loss
  of the planted model was computed for world B, so the fits are not compared with it in training). A smaller
  drift under a fit that gains in training and loses held out is not a cleaner null.
- **The normalised live arms.** `post_loop` and `inside/edge`: B's drift is 1.3 to 4.1 pH and A's fitted offsets
  1.9 to 3.7, against planted 0.87 to 1.07; both worlds' centres run far from r_p, and the comparison says only
  that. `inside/normalised/live/node` is the one arm where B's drift is clearly below A's on Bernoulli labels (0.21
  to 0.31 against 0.76 to 1.04), but B clean in the same arm drifts 0.84 to 1.07, and on expected labels B's drift
  is 0.51 to 0.65 against A's 0.62 to 0.87; and 5 of that arm's 27 fits end above their start.

### 3.4 The M4 ablation

Held-out loss with every fitted centre set to r_p, minus the fitted model's (mean over the worlds, [smallest,
largest]); positive means the fitted centres helped on held-out perturbations.

| arm | Bernoulli, head gate fixed | Bernoulli, head gate free | expected, head gate fixed | expected, head gate free |
|---|---|---|---|---|
| post_loop/raw/inert/own_field | -0.0012 [-0.0051, +0.0023] | -0.0040 [-0.0055, -0.0010] | +0.0016 [+0.0013, +0.0021] | +0.0007 [+0.0005, +0.0010] |
| post_loop/raw/live/own_field | +0.0009 [-0.0010, +0.0026] | +0.0082 [-0.0002, +0.0156] | +0.0018 [+0.0013, +0.0021] | +0.0010 [+0.0007, +0.0012] |
| post_loop/normalised/inert/own_field | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| post_loop/normalised/live/own_field | -0.0188 [-0.0375, +0.0079] | -0.0335 [-0.0565, -0.0097] | +0.0002 [+0.0001, +0.0003] | +0.0002 [+0.0001, +0.0003] |
| inside/raw/inert/edge | +0.0014 [-0.0015, +0.0033] | +0.0101 [+0.0039, +0.0185] | +0.0019 [+0.0016, +0.0022] | +0.0008 [+0.0005, +0.0011] |
| inside/raw/live/edge | -0.0004 [-0.0029, +0.0031] | +0.0169 [+0.0071, +0.0271] | +0.0020 [+0.0017, +0.0022] | +0.0008 [+0.0006, +0.0010] |
| inside/normalised/inert/edge | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| inside/normalised/live/edge | -0.0318 [-0.0409, -0.0243] | -0.0175 [-0.0347, -0.0050] | +0.0002 [+0.0001, +0.0004] | +0.0002 [+0.0000, +0.0004] |
| inside/raw/inert/node | +0.0006 [-0.0015, +0.0017] | -0.0001 [-0.0012, +0.0012] | +0.0019 [+0.0017, +0.0022] | +0.0008 [+0.0005, +0.0011] |
| inside/raw/live/node | -0.0008 [-0.0026, +0.0001] | +0.0023 [-0.0016, +0.0060] | +0.0019 [+0.0018, +0.0021] | +0.0008 [+0.0006, +0.0011] |
| inside/normalised/inert/node | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| inside/normalised/live/node | -0.0003 [-0.0019, +0.0016] | -0.0023 [-0.0098, +0.0015] | +0.0001 [+0.0001, +0.0002] | +0.0002 [+0.0000, +0.0006] |

On Bernoulli labels with the head gate fixed the change is positive in 11 of the 27 fits of the nine moving arms
(median -0.0009): the fitted centres do not help held-out prediction, and in two normalised live arms they hurt it
(-0.019 and -0.032, on a loss near 0.62 to 0.65). With the head gate free the larger positive values in the raw
inside edge arms (+0.010, +0.017) are read under fits whose held-out loss is about 0.07 above the planted
model's, and say nothing about recovery. On expected labels the change is positive in 27 of 27 and small, +0.0001
to +0.002: the centres carry something real in the infinite-data limit, worth at most two thousandths of a nat
per label in these worlds.

### 3.5 Bernoulli against expected labels, the head gate free against fixed, and the unsettled fits

- **Bernoulli against expected.** The two differ only in label noise. Recovery is absent on the first (pooled
  correlation +0.02; fitted centre nearer the truth than r_p for 0.39) and partial on the second (+0.42; 0.70).
  Control 2 predicts this: under the planted head with the width free, which is control 3's setting with the head
  gate fixed, the median standard error of a centre from 1,920 labels is 247 pH and 10 of 2,538 readings are below
  1 pH. The two controls agree, by different routes.
- **Head gate free under Bernoulli labels.** Training loss 0.520 to 0.586 and held-out loss 0.7015 to 0.764 by arm,
  against the planted model's 0.617 to 0.632 on the same held-out set, above it in all 36 fits; the share of gate
  logits above -3 rises from the planted 0.05 to 0.26 to 0.39 (the page). The 6 x 244 free gates fit the noise.
  Those rows measure overfitting and are not a reading of M1; the expected-label rows with the gate free and
  control 2's third standard error are.
- **The 20 fits that end above their start by more than 1e-6**, the page's threshold. With no threshold 29 do: the
  other nine are the three normalised inert arms in world A on expected labels with the head gate free, whose
  training loss ends 9e-14 to 8e-13 above its first step's, which is rounding. The 20 are all in
  `inside/normalised/live/edge` (15) and
  `inside/normalised/live/node` (5), head gate fixed: world A Bernoulli 3 of 3 and 1 of 3; world B Bernoulli 3 and
  3 (edge), 1 and 1 (node); B clean 3 and 1; B expected 1 and 2 (edge), 0 and 1 (node). The largest rise is 0.054.
  A fit reports its last step. So `inside/normalised/live/edge`'s Bernoulli rows in sections 3.2 and 3.3 are from
  fits that did not descend, and are not readings of recovery or of drift; the node arm's are from fits of which
  most did.
- **Unsettled perturbations** occur only in the four live inside arms: at most 3 at the start and 11 at the end of
  176 to 180 training perturbations in world A (17 at some step), 10 and 17 in world B (24), 4 and 15 in B clean
  (15); held out, at most 3, 7 and 4 of 58 to 60. They enter each loss at their last iterate. In the 20 rising fits
  the page reports a median of 11 unsettled at some step against 5 in the same arms' other fits, and did not test
  whether that causes the rise. Up to a tenth of a fit's training set is therefore scored on a field that had not
  converged in those arms, which is a second reason, beside the rising fits, to give the normalised live inside
  arms' control 3 numbers less weight than the other arms'.
- **The fitted centres are not bounded.** In world A on Bernoulli labels the largest |fitted centre - r_p| is 11.6
  pH units and a tenth exceed 3.1; the width is bounded (0.7 to 2.8) and the centre is not.

### 3.6 Control 3 read against its criterion

- **First clause, on Bernoulli labels**: side-of-rest accuracy is one half for the one-value group and at the
  level of an unmoved centre for the other two, on either way of counting. If "near one half" is meant as "no
  better than chance", the clause is met in every group; if it is meant literally of the page's per-slot column,
  the two larger groups read 0.66 and 0.71, which is not near one half and is nonetheless no information.
- **First clause, on expected labels**: not met for proteins at two or more resting values (0.78, 0.90); met for
  one-value proteins in the raw arms (0.45 to 0.57) and not in the normalised live arms (0.75 to 0.81).
- **Second clause**: met on Bernoulli labels on any reading of "as large as" down to one half (22 or 23 of 27
  cells), and in 9 to 12 of 27 at full size; on expected labels met at one half in 22 to 27 of 27 with the edge
  gates off. It is not met in `inside/normalised/live/node` on Bernoulli labels with B against A, and is met there
  with B clean against A.
- **Together**, with the criterion's "or", for the nine arms whose centres can move (the three normalised inert
  arms cannot move a centre and count neither way; section 4, point 1), on the brief's labels:
  - If "near one half" is read as "no better than an unmoved centre", the first clause is met in every group of
    those nine arms, and the criterion's conclusion (the learned centre "is not recovering an optimum") follows for
    all of them in these worlds.
  - If it is read literally of the page's per-slot column, the first clause is met for the one-value group only
    (0.44 to 0.56 in every arm), and the two larger groups rest on the second clause. With "as large as" at one
    half of world A's fitted offset that is met in 15 of their 18 cells, the exceptions being
    `inside/normalised/live/edge`, three or more (0.47), and both larger groups of `inside/normalised/live/node`
    (0.22 and 0.38); at full size it is met in 10 of the 18.
  - Which reading applies is the owner's (Q4 and Q5). On expected labels the first clause is not met for
    multi-value proteins while the second is still met at one half (27 of 27 cells with the edge gates off),
    because the null's gain differences move the centres even without noise.

## 4. What is true by construction, and so counts neither for nor against

The review lists most of these; they are gathered here with the ones this reading adds (marked "added").

1. **The normalised inert arms.** The weight is exactly 1 at rest and the deviation exactly 0, so no output depends
   on the centre or the width. Control 2 reads zero norms, share 1.00 at every tolerance and an infinite error in
   all four readings; in control 3 every one of their 81 fits leaves every centre within 1e-15 of its start, so
   every row of theirs is the unmoved start and their M4 change is exactly zero. They show that the build matches
   the algebra, and they are the baseline for an unmoved centre; they are not a measurement of identifiability.
2. **A mirror about the centre's own rest.** At c = r_p a one-value protein's mirror is its own centre. Since the
   review it is not tested and the protein enters the criterion by rank alone (before the review it counted as
   mirror-blind and the column read 1.00 for the group in every arm).
3. **Rank zero at c = r_p under the raw inert form** (added). The static discount exp(-((r - c)/s)^2) is flat at
   its peak, so at c = r_p a one-value protein's pair has no first-order effect. That is a property of the point,
   not of the worlds, and it bears on the real fit: row 9.135 records that the learned optimum "starts at the mean
   resting pH of the compartments the protein appears in" (the row's sentence; the owner's words, 7 December 2026:
   "starting value: mean pH across compartments in which it appears"), which for a one-value protein is this point,
   where the
   raw inert form gives no gradient. The build starts its fits at r_p +/- 0.05 for that reason.
4. **Rank exactly one at c = r_p +/- 1 for one-value proteins under the raw inert form, and the output-blind second
   solutions of two-value proteins in the inert arms.** Both are algebra of the form (report E, section 2) and hold
   on any graph. The control confirms the build has the algebra; the count it gives on the worlds (25 of 47; 23 of
   36) is the worlds' design.
5. **The whole-world share 0.53** in the raw inert arms is the group mix 25 / 12 / 10 (added; section 2.3).
6. **The per-slot baselines** (added in part): a centre at r_p scores 0.71 and 0.73 on the per-slot side of rest
   in the two larger groups, and reads 0.717 and 0.719 on the per-slot drift, in world B as in world A (the
   review's finding 8).
7. **World A's recovery is a best case.** The fit is given the planted head (readout, bias, links, and the gates
   when they are fixed), the planted relation gains as its start, and the planted sensitivity, which the package
   would learn. Item M2 (the slope confounded with a learned sensitivity) is therefore not exercised in any fit,
   only in control 2's fourth standard error.
8. **The head gate free on expected labels starts at its optimum** (added; section 3.2): gates at their planted
   values, targets the planted probabilities. That the gates do not move is not evidence they cannot absorb the
   centre.
9. **The pH shifts are set by the build**: each world's sensitivity is scaled so that the largest proton fraction
   is 0.9, which makes the largest alkalinising shift +1 pH and the largest acidifying one -0.28, and moves some
   compartment by 0.1 pH or more under 59 to 93 of 240 perturbations in world A and 69 to 103 in world B.
10. **The edge arm's "perturbations moved"** counts follow from how many weighted proteins the build gave a
    signalling edge or a transcription factor (the review's minor item).
11. **World B's level.** Even with each relation's level kept, edge-by-edge differences compound along paths: B's
    largest proton deviation per compartment is 0.38 to 2.62 of A's, and the fit's start field reaches a largest
    fraction of up to 2.34 under B's sensitivity. Part of B's drift in the live arms is read from that start.

## 5. Are the worlds a fair test of the real case?

They are a fair test of one thing: whether a (centre, width) pair shared across a protein's compartments is carried
by symptom labels through this encoder and head, when everything else is known. They are generous to the learned
optimum in most of what concerns the model and the data's quality, and ungenerous in the amount of data and in two
switches. Each point says which way it leans. Nothing in this section is a measurement on v5.

### 5.1 Leaning towards identifiability (a failure here is informative; a pass would not transfer)

- **The group mix.** 53% / 26% / 21% of the weighted proteins sit at one / two / three or more resting values. In
  Human-GEM 2.0.1 report E counted 73.7% / 19.7% / 6.6% of 2,290 catalysing genes (7 December 2026; a model file,
  not a built graph, and every gene, not the fallback set). Row 9.135 now records that a protein's compartments
  are "the protein's sourced localisation, and Human-GEM's placements of its reactions only where no source
  localises it" (the row's sentence; the owner's words in it are "sourced localization is fine"). That removes
  copies Human-GEM makes and is expected to lower the multi-value share, but the direction is not measured: a
  source can also place a protein in a compartment Human-GEM does not, and neither report E, its verification nor
  the design pass on compartments counts it. The point rests on the Human-GEM count alone. The group the worlds
  over-represent is the only one the sharing can help.
- **Every compartment has its own resting value** (7.2, 8.0, 4.7, 6.4, 7.0), so every multi-compartment protein is
  a multi-value protein. In the repository's table several compartments share 7.2, and of the 602 multi-value
  genes report E found 483 spanning 0.5 pH or more and 190 spanning 1.0 or more.
- **The head, the gains and the sensitivity are handed to the fit** (section 4, point 7). The real fit learns the
  head, the gains, the edge gates and the per-compartment sensitivity at the same time as the centres.
- **The fitted model is the generating model** in world A. No real enzyme's pH curve is a Gaussian in a shared
  width, and no real label comes from this encoder.
- **The planted offsets are large and never small**: 0.5 to 1.5 pH from r_p on a random side, widths 0.8 to 2.6.
  Whether a real enzyme with no measured optimum sits that far from its compartments' mean is not known; an
  offset of 0.1 would be harder.
- **The deviation is live at a useful size in half the arms.** As built the deviation term is inert; the live arms
  assume a calibrated sensitivity that moves some compartment by 0.1 pH or more under a quarter to four tenths of
  the perturbations. No measurement on any graph says real perturbations do that.
- **Every gene is a perturbation target.** The 240 perturbations are 106 single-gene and 134 two-gene
  perturbations of 53 genes. The real perturbations are compounds acting on their targets; an enzyme with no
  measured optimum that no compound targets is moved only through the graph.
- **One channel, a deterministic gate, no output gate, no other learned pH parameters.** Fewer things that could
  imitate a centre than the package's encoder has.
- **Control 2's standard errors hold every other protein's pair, the relation gains and the head's readout
  fixed.** In a joint fit they can only be larger.

### 5.2 Leaning against identifiability (a failure here could be the worlds' and not the method's)

- **Few labels.** 240 perturbations x 8 symptoms, one draw, about 41 labels per learned centre (31 in training). The real data have
  more perturbations and more symptoms; they also have more centres to learn. The ratio for the real fallback set
  is not known until the curation says which proteins take the fallback. The expected-label rows are the worlds'
  answer to "what if labels were unlimited", and there the multi-value proteins recover.
- **The gates are in their most absorbing version**: an edge gate on every stated edge with no prior, and, where
  the head gate is free, all 6 x 244 node gates with no sparsity cost. The registered model's gates carry
  penalties and the edge gates sit on some relations only. The Bernoulli rows with a gate free measure that
  overfitting. (The rank and gate-span readings of control 2 do not depend on a penalty: a penalty changes which
  solution is preferred, not which are equivalent.)
- **The untrained head reads little more than each module's sum** (the build's deviation 2), which makes columns
  nearly parallel for a reason a trained head would not share. The cells that turn most on the tolerance are
  under it.
- **The fits are short and unpolished**: 300 full-batch steps, the last step reported, one start, and in the
  normalised live inside arms unsettled perturbations and fits that end above their start.
- **World B's gain differences are a factor of 0.44 to 1.68 on every stated edge.** How unequal real edges of one
  relation are is not measured; a milder null would drift less.

### 5.3 Not tested at all

- **The first fallback** the owner ruled, the same protein's optimum in another species (verification item M6),
  and any protein whose optimum is sourced and fixed. In the real model the sourced proteins of a compartment
  would help pin its sensitivity; in the worlds the sensitivity is simply given, which is more generous still.
- **The gain-only twin** (report E's C3): whether a learned centre does anything a free per-protein gain does not.
  Control 2's gate-span and third standard error answer it for the inert arms (it does not); no fit does.
- **The real graph**: thousands of reactions, the neuronal split, the trained head, the registered gates.
- **Spread.** Three worlds, one label draw and one start each; only the M4 table carries a range.

### 5.4 What follows for how far the reading carries

Because most of 5.1 favours the learned pair, the failures are the more transferable part. The algebraic one
(one-value proteins under an inert deviation) holds on any graph, being a property of the form. The absorption by
the gates was measured on the script's one-channel linear copy of the encoder and head only; that it carries to the
package's encoder, with several channels and hard-concrete gates, is the argument of the verification's item M1,
which by its own account "rests on a docstring and a parameter shape, not on a traced forward pass", and no pass
has traced it. The failure to recover on 1,440 labels happened with the head, gains and sensitivity known. The successes are the less
transferable part: side-of-rest recovery on expected labels needed unlimited labels, the planted head and a group
mix the real proteome does not have.

## 6. Faults and limits found in the page or the code (reported, not fixed)

Read for this: the whole page; in the script, `unit_columns`, `numerical_rank`, `pair_singular_values`,
`residual_singular_values`, `centre_standard_errors`, `second_solution`, `control2_aggregate`,
`control2_world_head`, `recovery_by_slot` and `control3_aggregate`. This was not a second code review, and the
Jacobians themselves were not re-derived; the two rerun configurations reproduce the saved numbers (section 1).

1. **The per-slot side-of-rest accuracy has no stated chance level.** The criterion compares it with one half; for
   the two larger groups a centre at r_p scores 0.71 and 0.73. The page gives the unmoved start in a fact, not in
   the table, and prints no per-protein side of r_p. Anyone reading the column against one half would read 0.66 to
   0.79 as recovery.
2. **No B clean fit on expected labels.** So for multi-value proteins the drift caused by the shared-centre
   misspecification alone (no noise, no gain differences) is not measured, and B's expected-label drift in those
   groups cannot be split between misspecification and gain differences. For the one-value group it can (there is
   no misspecification), which is what section 3.3 uses.
3. **The criterion for control 2 has no gate clause.** The verification's M1 said the check "must be taken at the
   head's output with the gate columns of the same nodes in the Jacobian, or it will report rank two for a pair
   the gates make redundant". The build computed the gate span and the gate-free standard error and printed them
   beside the criterion, but the criterion's column is the bare pair's rank; it reads 0.00 for proteins whose
   centre the gates reproduce exactly.
4. **The fitted centre is unbounded.** Fits reach 11.6 pH units from r_p. Whether the registered form bounds the
   centre is not stated in row 9.135.
5. **A fit reports its last step**, and 20 end above their start by more than 1e-6 (the page's own minor item). The Bernoulli rows
   of `inside/normalised/live/edge` are affected in every world (section 3.5).
6. **No spread** except in the M4 table (the page's own minor item): one label draw and one start per world.
7. **A rounding slip.** The page gives the held-out loss with the head gate free as "0.702-0.764"; the smallest
   arm mean is 0.70149 (`post_loop/raw/live`), which is 0.701 to three places.
8. **The standard error's label count differs from the fits'.** Control 2 assumes a label for each of the 240
   perturbations it reads; a control 3 fit trains on 180. The errors would be about 15% larger on 180.
9. **Control 2 leaves out the perturbations that do not settle** (up to 20 of 240 in the normalised live inside
   arms at c = r_p + 1); the page says so. Those are the perturbations with the largest pH response, so the
   reading there is on the milder ones.

None of these changes a number this record relies on; 1 and 3 change how two columns should be read, and are why
sections 2 and 3 read the standard error and the per-protein side beside them.

## 7. The row's two open questions, as the arms show them

Row 9.135 leaves open "whether the weight is rescaled to 1 at rest, whether the deviation term is made live". The
arms' raw/normalised and inert/live switches are those two questions. What each combination shows, on these worlds:

| | deviation inert (the as-built state) | deviation live (needs a calibrated sensitivity) |
|---|---|---|
| **raw** (not rescaled) | The centre acts only as a static discount per (protein, compartment). One-value proteins: the pair is rank at most one exactly. Two-value: 23 of 36 have an output-blind second solution. Every group: the head's gates reproduce the centre's effect exactly (error at rounding for 1,269 of 1,269). What is learned is a gain, and the gates can hold the same gain. Bernoulli fits: side of rest at baseline; null drift as large as world A's offsets. Expected fits: side right for 0.47 / 0.80 / 0.91 of proteins (one / two / three or more, the three arms pooled). | Formally identifiable (rank two at 1e-7 everywhere), practically not: planted head, gates free, median error 1,092 to 11,000 pH (one value), 713 to 2,891 (two), 167 to 305 (three or more) at c = r_p + 1. Fits read almost as the raw inert arms do in every table (expected labels: 0.55 / 0.79 / 0.90): under the raw form the static discount dominates and the live slope adds little. |
| **normalised** (rescaled to 1 at rest) | Nothing depends on the pair. Nothing is learned, no gradient exists, the centre stays where it starts. No claim about an optimum is made or testable. | The only combination in which a one-value protein's side is carried at all: expected labels, 0.75 to 0.81 against 0.45 to 0.57 raw. Errors with the gates free: 7,185 to 59,000 (one value), 623 to 1,396 (two), 115 to 154 (three or more), so no better located than under the raw live form, and worse for one-value proteins. On Bernoulli labels two of the three arms overfit through the centre (fitted offsets 1.9 to 3.7 pH against planted 0.87 to 1.07; held-out loss 0.640 and 0.649 against the planted model's 0.618; M4 negative), and the null's centres drift 0.2 to 4.1 pH. Inside the solve it also brings perturbations that do not settle (16 to 20 of 240 at c = r_p + 1 in control 2; an oscillation the build's deviation 10 describes) and all 20 fits that end above their start by more than 1e-6. |

Two things the table does not settle. First, the expectation in report E that normalising "removes the gain leak"
is borne out with the deviation inert (nothing leaks because nothing is learned) but not with it live: on expected
labels the one-value group's null drift is 0.43 to 0.56 pH in the raw live arms and 0.51, 1.40 and 2.32 in the
three normalised live arms (edge gates off). Second, whether a live deviation of the size the worlds use exists
in the real model is not known: the live arms are a state the build does not have.

## 8. Questions for the owner

Each gives the options the tables support and what follows under each. None is recommended.

**Q1. Are the two criteria adopted as written?** They were proposed by the session's brief and committed before
the run; the owner has not ruled them.
- (a) As written, with the numbers of Q2 to Q5 supplied.
- (b) Control 2's replaced or supplemented by a reading that includes the head's gates (fault 3) and has no
  tolerance: the standard error of the centre in pH units, with a stated set of free parameters and a stated
  threshold (Q3).
- (c) Control 3's first clause restated per protein about r_p and against the unmoved start, with "is the fitted
  centre nearer the planted one than r_p" beside it (fault 1).
- Under (a) at 1e-7 the live arms pass control 2, as do the two larger groups of the raw inert arms when it is
  read by group (Q2), and control 3 on Bernoulli labels reads as section 3.6 gives it, which turns on Q4 and Q5.
  Under (b), at 1 pH with the gates free, no arm passes control 2. Under (c) control 3 reads as under (a), with the two larger groups' 0.66 and 0.71 no
  longer mistakable for recovery.

**Q2. What does "most proteins of a world" mean?**
- (a) A majority of all weighted proteins of a world: met in the raw inert arms (0.53, the group mix) and the
  normalised inert arms (1.00); not in the live arms at 1e-7 or 1e-4.
- (b) A stated larger share (two thirds, three quarters): met in the normalised inert arms at every tolerance, and
  in the raw inert arms only at the looser tolerances and in some configurations (section 2.7).
- (c) Judged per group, since the criterion's consequence is "for those proteins": one-value proteins fail
  whenever the deviation is inert; the other groups do not fail at 1e-7 under the raw form.
- (d) Judged per protein (each protein frozen or learned by its own reading): possible from `control2.json`, and
  on a real graph only once the fallback set exists.
- A number for "most" matters only under (a) and (b); under (c) the shares are 0.00 or 1.00 at 1e-7.

**Q3. Which tolerance, or the standard error, is the reading the criterion takes?**
- (a) 1e-7, as the column was defined: a test of exact collinearity (section 2.6).
- (b) 1e-4: as (a) but for three cells of one arm under the untrained head.
- (c) 1e-2 (directions within about 0.8 of a degree): 36 cells move by 0.25 or more; the raw inert arms' larger
  groups fail under the untrained head and mostly pass under the planted head.
- (d) The standard error, which needs three further choices: which parameters are free (width; width and gates;
  width, gates and sensitivities), which head (the planted one is the only one resembling a trained head), and
  the threshold in pH units. Planted offsets are 0.5 to 1.5. At 1 pH with the gates free no protein passes in any
  arm; at 1 pH with only the width free, 10 of 2,538 live-arm readings pass, all at three or more resting values;
  with everything held, 183 of 2,538.
- A further choice under (d): whether the error is read for the worlds' 1,920 labels or scaled to the real label
  count, which this record does not have for the fallback set.

**Q4. What does "near one half" mean, and on which accuracy and labels?**
- Per slot (the page's column) or per protein about r_p; against one half, or against the unmoved start (0.45 /
  0.58 / 0.67 per protein; 0.71 and 0.73 per slot for a centre at r_p).
- A number: with 36 or 30 proteins per group and arm a 95% interval is about +/- 0.16, so a threshold tighter than
  that cannot be read from three worlds.
- Bernoulli labels (the brief's; every group at baseline) or expected labels (0.60 / 0.78 / 0.90). Taking expected
  labels as the test asks whether the form could ever recover the side; taking Bernoulli labels asks whether it
  does at this amount of data.

**Q5. What does "as large as" mean in the second clause?**
- The ratio (equal, or one half); against world A's fitted offsets or its planted ones; world B or B clean; edge
  gates off or on; Bernoulli or expected labels. The counts for each are in section 3.3. The clause is met at one
  half under every combination in at least 13 of 27 cells, and at full size in 4 to 12.

**Q6. What follows for a protein, or a group, that fails?** The criterion's own consequence is that "the centre
would be frozen (at rest, or the weight normalised at rest)". The owner has objected to the first: "i don't like
the idea of using the resting pH of the compartment as the optimum. that implies multiple optimal pH if the enzyme
is in multiple compartments".
- (a) **Freeze the centre at r_p**, the mean resting pH across the protein's compartments (the ruled starting
  value). One optimum per protein, so the objection's "multiple optimal pH" does not arise; but for a one-value
  protein r_p is its compartment's resting pH, and for the others it is a number no measurement supports. The
  width would still be free or fixed (not ruled). Under the raw form this asserts a discount in every compartment
  but one.
- (b) **Normalise the weight to 1 at rest for those proteins.** With the deviation inert the centre then does
  nothing and asserts nothing; with it live the centre acts only through a slope. This is the reading in which a
  protein with no sourced optimum carries no optimum, which is also what the normalised inert arms are.
- (c) **Keep the learned pair only for proteins at two, or three or more, resting values a stated distance apart**
  (report E's question 7.3), the rest handled by (a) or (b). The tables: on expected labels those groups recover
  the side (0.78, 0.90); on Bernoulli labels they do not; under the raw inert form the gates reproduce their
  centres exactly.
- (d) **Keep the learned pair for every such protein and do not read it as an optimum** (a nuisance parameter).
  The tables: on Bernoulli labels the fitted centres did not improve held-out loss (M4 positive in 11 of 27 fits)
  and were further from the truth than r_p for 61% of proteins; in the null they move as far as in world A.
- (e) **Give such a protein no pH weight at all** until an optimum is sourced. While the deviation is inert this
  is the same model as (b).
- Not tested by these controls, so not offered on their evidence: a centre drawn towards a predicted optimum (the
  design pass on predictors), and the other-species fallback.
- Under the project's rule that the version closest to physiology is used, the question (a) to (e) put is which of
  these is closest to physiology for a protein whose optimum nobody has measured; the controls say which of them
  the labels can support, not which is true.

**Q7. The two open questions of the row.** Section 7's table is what the arms show. The options:
- Rescaled to 1 at rest: yes (the centre says nothing until the deviation is live, and then acts as a slope; the
  registered "(0, 1]" property and form change, as report E's question 7.1 notes) or no (the centre acts as a
  static per-compartment discount, which the gates reproduce).
- Deviation made live: yes (it needs a calibrated sensitivity the build does not have; inside the solve it brought
  unsettled perturbations in these worlds; only with it can a normalised weight carry anything) or no (then under
  the normalised form nothing about pH is learned, and under the raw form what is learned is a gain).
- The two are not independent: of the four combinations, normalised with an inert deviation learns nothing by
  construction, and the other three each met control 3's criterion on Bernoulli labels for the one-value group on
  either reading of its first clause, and for the larger groups on the readings section 3.6 names.

**Q8. Is the learned centre bounded?** The width is (0.7 to 2.8); the centre is not, and fits reached 11.6 pH units
from r_p. Options: no bound; a bound in pH units about r_p; a bound to the physiological range of the protein's
compartments. The planted offsets were at most 1.5.

**Q9. Is more wanted before ruling?** Each is engineering to run and a reading to make; none was done here.
- The same controls at the real group mix (about 74 / 20 / 7) and with more perturbations and symptoms, to see
  where recovery on Bernoulli labels begins, if it does.
- Several label draws and starts per world, and the best step reported, so that a spread exists.
- B clean on expected labels (fault 2).
- The gain-only twin (report E's C3).
- Control 2 on the v5 graph's fallback set once the curation has named it: it is label-blind, costs no fit, and
  is the only one of these that would be a measurement on the current graph.

**Q10. The starting point.** The ruled start, r_p, is a point of zero gradient for a one-value protein under the
raw inert form (section 4, point 3); the build's fits start at r_p +/- 0.05 with a random sign. Whether a start
off r_p is part of the ruling matters only if the raw inert form is kept and the centre is learned.

## 9. Files

- This record: `docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md`.
- Beside it, in `docs/records/2026-12/ph_optimum_controls_reading_2026-12-08/`: `recompute_control2.py`,
  `control2_recompute.log`, `control2_cells.csv`, `control2_whole_world.csv`; `control2_standard_errors.py`, `.txt`;
  `recompute_control3.py`, `control3_recompute.log`; `rerun_one_configuration.py`, `.log`, `.json`,
  `rerun_sigma2_detail.log`; `make_record_tables.py` and the `table_*.md` it writes.
- Read, in the session's scratch folder and not in the repository: `ph_controls_1207/results.md`,
  `control2.json` (code `185088ff`), `control3.json` (code `185088ff` and `4b3b3806`), `review.progress.md`;
  `label_audit_ph_control_1207/E_identifiability_control.md` and `.verify.md`. The before-review material in that
  folder is history and is cited nowhere above. **None of this record's scripts can be run again once that scratch
  folder or the container is gone**: they take `results.md`, `control2.json` (13 MB) and `control3.json` (17 MB) as
  arguments, and the code that wrote those is on the unpushed branch below. Keeping them is for the session; this
  pass writes only the record.
- Code: branch `ph-controls-1207` (local, not pushed), head `4b3b3806`; the criteria commit `eb838355`.
- Progress log of this pass: `S2_9135_controls_2_3_reading.progress.md` in the session's `fable_queue_1208/`
  scratch folder.

## 10. Corrections after the independent check (8 December 2026)

The check (`ph_optimum_controls_reading_2026-12-08.check.md`, Fable 5.2) recomputed every table and count and found
them to stand; it raised one blocking finding of wording and six minor ones. Each was checked again against its
source by a second Fable pass the same day and found real, and the record, which had not been committed or read
beyond the check, was corrected in place. No number measured on the worlds changed except as listed.

1. **Short answers 2 and 5, section 3.6 "Together", and the matching lines of Q1 and Q7** (blocking). They stated
   that both criteria "come out against the learned pair", called the tolerance "the wrong instrument", and said the
   centre is not recovering an optimum "in every arm and group". Control 2 reads no labels and, as written at 1e-7,
   is passed by every group of the six live arms and by the two larger groups of the three raw inert arms (section
   2.7); three arms cannot move a centre and count neither way; and control 3's first clause is met for the larger
   groups on only one of the two readings of "near one half". Each statement is now conditional on its reading, the
   arms and groups that pass control 2 as written are named, and no reading is picked. The counts added in 3.6 (15
   and 10 of the larger groups' 18 cells) are read from the first table of section 3.3.
2. **Section 5.1**: "can only lower the multi-value share further" had no source; it now says the direction is
   expected and not measured.
3. **Section 3.2**: 0.78 corrected to 0.77 (251 of 324 = 0.775, `control3_recompute.log`).
4. **Sections 0, 1, 3.5, 6 and 7**: the count of 20 fits ending above their start now carries the page's threshold
   (more than 1e-6); without one, 29 do (recounted from `control3.json`: the other nine are the three normalised
   inert arms, world A, expected labels, head gate free, 9.4e-14 to 7.9e-13).
5. **Section 3.3**: "run below the planted model in training" was not on the page and cannot be computed for world
   B; replaced by what the page says (training loss lower than with the gates off in all 36; held-out loss higher
   in 34, and above the planted model's in 35).
6. **Section 2.5 and wherever the figures are used**: the pooled medians 248, 810 and 821 were the upper middle
   value; the usual medians are 247, 809 and 820 (recomputed from `control2.json`: 247.1, 809.1, 820.3), and the
   untrained head's 280 with the width held is 279 (279.46).
7. **Section 1**: rerun standard errors of 1e12 or more are compared only as both being that large.
8. **The header, sections 4 and 5.1**: two sentences given as what "the owner ruled" are row 9.135's summary
   sentences; the owner's words are now beside them.
9. **Section 3.3, counts table**: the "not computed" cell is 27 of 27 (B clean against half of world A's fitted
   offset, from the table above it).
10. **Sections 2.5 and 5.4**: "hold on any graph" is now said of the one-value algebra only; the absorption by the
    gates is marked as measured on the script's one-channel copy, with the verification's own caveat on M1.
11. **Section 9**: says that the record's scripts cannot be rerun once the scratch inputs are gone.

The working files of this correction (the record before it, the replacement script and the recounts) are in the
session's scratch folder, `fable_queue_1208/S2_fix_work/`.

**Added 9 December 2026: the controls' results page and raw outputs that section 9 reads in the scratch folder are
filed.** `ph_controls_1207/results.md` and `review.progress.md` are
`docs/records/2026-12/ph_optimum_controls_results_2026-12-07.md` and its `.review.progress.md`; `control2.json` and
`control3.json` are `control2.json.gz` and `control3.json.gz` in its folder (`gunzip -k` restores the exact bytes, whose
SHA-256 its `SHA256SUMS` lists), so this record's scripts can be run again: on 9 December 2026 `recompute_control2.py` and
`recompute_control3.py`, run on the filed copies, wrote logs identical to `control2_recompute.log` and
`control3_recompute.log` beside this record, and CSV files equal to these row for row.

**Added 9 December 2026: the code is on `main`.** `experiments/ph_optimum_planted_controls.py` and
`tests/test_ph_optimum_planted_controls.py` landed on `main` on 9 December 2026 as rebased copies of branch
`ph-controls-1207`'s commits, so their hashes there differ from the ones this record names. The commits named here,
`eb838355` to `4b3b3806`, which the run used, stay on `origin/backup/2026-12-08/ph-controls-1207`.
