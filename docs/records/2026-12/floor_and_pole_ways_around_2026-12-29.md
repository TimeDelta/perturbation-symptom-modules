# Ways around the floor and the pole: where a state can leave a saturating edge's domain, and what removes the problem

Class: record. Recorded 29 December 2026. Append only.

**Filing note.** The owner asked, of the finding that the recommended saturation form breaks below an argument of
-1, "can you please check for ways around this?". This is the session's own reading, on Fable 5.2 (the owner
switched the session to it before asking; `get_session` reported `claude-fable-5-2` as set and as last served).
**Nothing is applied**: no row, registered sentence or line of code is changed. The repository was read at
`origin/main` 541f80c7; the graph measured is the v0.5 release (v5 rebuild of 14 December 2026, 49,652 nodes, 274,506
edges). No literature was read in this pass: each formula below is derived here from the one-site binding isotherm
and checked numerically, and the scripts and their outputs are in the folder beside this file. Each claim is marked
**Read** (the repository, with its path), **Measured** (v0.5), **Derived** (here, with the check that ran) or
**Judgement**. Every number in a derivation's check is a test value, not sourced.

## 0. The answer in brief

Yes, and the best one needs no guard and no new constant. **A state can leave the domain only through a
subtraction.** Where inhibition and consumption enter as what they physically are, the occupancy of a site or a
division by a capacity, every operation in the round is a product, a quotient or a share-weighted sum of non-negative
quantities, and the floor at -1 becomes a theorem instead of a rule to enforce. Four additions make that work, and
none is a learned parameter:

1. **An inhibiting edge takes its own law**, whose constant is the fraction of the site occupied at rest,
   S0 / (S0 + K). That is the complement of the K / (K + S0) decision 9.167's plan computes for every edge, so the
   plan's formula is wrong for a Ki edge as written (section 3.1).
2. **Nodes combine by type**, as decision 9.168 proposes: a product or a shared site for the factors of one rate, a
   share-weighted sum for parallel routes. Under either the floor holds, so it does not wait on the passes 9.168 owes
   (3.2).
3. **The state is carried as the ratio to rest, q = 1 + h, not as the deviation h.** It is the same model. In ratio
   form the floor held exactly in floating point; in deviation form rounding of 2e-16 at the floor put states below
   it in 902 of 2,000 test networks and, in one, sent the run from rest to a different steady state (3.5).
4. **The accelerator, not the model, is what can still step outside**, in 4.06 percent of one-step proposals in the
   test, so the root-finder takes a rule: an accelerated step with a negative ratio is refused and the plain round
   taken, which cannot leave the domain (section 4).

The guards (a clip, an asymptote) remain as the fallback. Each is a numerical choice that the project's first rule
asks to be justified, and the clip misreads two inhibited groups as a partial loss (section 5).

## 1. What was already on record, and a correction to this session

**Read.** Decision 9.167, ruled 9 December 2026 (`docs/open_decisions.md`): "Saturation acts on the edge, and the
nodes that integrate take none", with the edge map of 9.81's note (2), f(x) = e x / (1 + (1 - e) x), e = K / (K + S0).
Decision 9.168, raised by the owner the same day and not ruled: "Aggregation other than a sum inside the fixed point,
the operator specified by type". Its analysis, `docs/records/2026-12/non_sum_aggregators_2026-12-09.md`, already
holds the pole ("The registered root-finder reports a root beyond an edge map's pole as settled (-12.112486, where
the root in the domain is -0.887514), so the solver needs a domain test"), that "A product of non-negative factors
with w <= 1 keeps y >= -1", and that "The floor binds only in SUM groups with negative weights and on reversible net
flux". It proposes a clip per group, max(0, A_g), and leaves the floor's enforcement to the owner as its question 10.

**So two things this session wrote earlier today were not new.** The saturation pass's recommended form,
y = H u / (H + 1 + u), is 9.81's note (2) under e = H / (H + 1) (**Derived**: substituting gives H x / (H + 1 + x)
identically), reached independently by a pass that was told to read no project file. And the blocker this session
then reported as its own finding, that the form breaks below -1 on a signed sum, is the pole 9.168's analysis
recorded on 9 December; this session also tested it on a node's summed input, where 9.167 puts the map on each edge.
What that analysis does not hold, and this record adds: the constant of an inhibiting edge, that the floor is safe
under either candidate law and so under a product fallback, the unsourced inhibiting edge, the ratio form, and a
solver rule with a guarantee.

## 2. Where the problem can arise on the graph

**Measured** (v0.5; `measure_v05.py`). 29,375 of 274,506 edges carry a negative sign, 10.70 percent. By what the
relation is:

| family | relations (negative edges) | count | share |
| --- | --- | --- | --- |
| A. inhibition at a site | `inhibits` 19,690; `regulates_release` 65; `g_alpha_regulates_effector` 45; `oxidatively_modifies` 22 | 19,822 | 67.5% |
| B. transcriptional repression | `regulates_transcription_of` | 8,068 | 27.5% |
| C. the perturbation's own entry | `targets` | 640 | 2.2% |
| D. a drain on a pool or on a compound's free level | `changes_ion_pool` 516; `changes_redox_pool` 153; `sequesters` 121; `clears` 23 | 813 | 2.8% |
| E. the membrane potential | `driving_force` 30; `voltage_gates` 2 | 32 | 0.1% |

6,716 nodes (13.53 percent) have at least one negative in-edge, **3,834 have two or more**, 1,672 have five or more,
and the largest has 414 (the neuronal extracellular sodium pool, family D). The second figure matters: bounding each
inhibiting message at -1 is not enough where two of them are added.

**Measured, exploratory.** On the encoder as built, the state is below -1 at 224 of 123,782,436 (perturbation,
node) pairs, **every one of them at a seed**, the largest by 0.5 (2,493 perturbations, v0.5, the run of
`experiments/measure_saturation_counts.py` with `--gains init --ceiling none --cycle-edges stored
--max-cycle-length 4` recorded in `item_37f_build_gate_2026-12-29.md`; that run was a check that the script works and
is not a record of decision 9.81's count 2). **Judgement**: the built round keeps the floor away from the seeds
because the registered divisor makes each node a weighted mean and the 0.9 clamp shrinks it, and those are the two
things item 37f withdraws. So the floor is not a problem today and becomes one in the commit that puts saturation in.

**Measured.** A reaction node, whose net flux may reverse and so legitimately pass -1, is read by `product_of`,
`changes_ion_pool`, `changes_redox_pool` and `driving_force`, and by three `activates` edges, all from the two TRIC
potassium countercurrent reactions, neither marked reversible. 5,665 of 13,686 reaction nodes are marked reversible.

## 3. Way 1: remove the subtraction

### 3.1 The inhibiting edge's own law

**Derived.** An inhibitor at level I acting at one site with constant K leaves the fraction 1 / (1 + I / K) of the
activity. As a ratio to rest, with rho = S0 / K and q the inhibitor's ratio to its resting level S0, that is
(1 + rho) / (1 + rho q). Writing e_i = rho / (1 + rho) = **S0 / (S0 + K)**, the fraction of the site occupied at
rest, the factor is 1 / ((1 - e_i) + e_i q), and as a deviation it is

    g(x) = -e_i x / (1 + e_i x),   x = q - 1.

It runs from +rho with the inhibitor absent to -1 as it grows without bound, its slope at rest is -e_i, and its pole
is at x = -1 / e_i, which lies below -1 for every e_i in (0, 1). **Checked** (`verify_ways.py`, V1): the identity to
1e-15 for S0/K of 0.2, 1 and 4; the rest slope equal to d ln(activity) / d ln(inhibitor) to six places.

**This is not 9.81's note (2) with a minus sign.** -f_e(x) with e = K / (K + S0) and g(x) agree only where S0 = K.
At S0/K = 0.2 the signed form has rest slope -0.833 where the binding law gives -0.167, and falls to -5 where the
law stops at -1 (V2). **Read**: 9.167's plan names "K, the saturation constant (Km, Ka or Ki)" under the one formula
e = K / (K + S0), and the resting-concentration pass of 12 December is titled for "the saturation constant
e = K / (K + S0)"; neither gives an inhibiting edge a formula of its own. So for a Ki edge the plan computes the
complement of the right constant. The K and S0 it sources are the right ones; only the fraction differs.

**Judgement.** Families A and B, 94.9 percent of the negative edges, are this law, with a sourced Hill coefficient
where one exists. Whether repression is one site per regulator is among the questions 9.168 owes to Fable.

### 3.2 Combining by type, and the floor as a theorem

**Derived.** Carry each node as its ratio to rest q >= 0. An activating edge contributes q / (e + (1 - e) q), an
inhibiting edge 1 / ((1 - e_i) + e_i q), a seed the factor 1 + u with u >= -1. Let a node be a product of its
factors, a shared denominator over them, or a sum of them weighted by shares that are not negative. Then:

- every factor is a quotient of non-negative numbers, and every node a product or a non-negatively weighted sum of
  them, so the round maps the set of non-negative states into itself;
- rest (every q = 1) is in that set, so every plain round from rest stays in it, and a damped step, being a weighted
  mean of two of its points, stays too;
- every denominator is then at least e or 1 - e_i, so no pole is reached.

The shares must add to one only so that rest is a steady state, not for the floor. **Checked** (`verify_ratio.py`):
2,000 random networks of 60 nodes, products and share-weighted sums, 35 percent of edges inhibiting, seeds including
a complete loss; the lowest ratio over every round was exactly 0.0 and none was negative. The signed sum of the same
edges fell below -1 in 1,986 of the 2,000, as far as -6.7 million (`verify_ways.py`, V3).

**The edge law alone does not do it.** With each inhibiting message bounded at -1, two inhibitors added give -1.996
and five -4.990; multiplied they give -0.999996 and -1.000000 (V4). 3,834 nodes of v0.5 are in that position.

**Judgement, and a change to the record's fallback.** The 9 December analysis combines a rate's regulators by a SUM
"(the non-competitive fallback)", justified because "the graph does not record the operator" and the sum "is exact
to first order where the true law is a product or a site". A product of the regulators' factors is exact to the same
order, is the law of independent sites, and keeps the floor, where the sum is the one place the analysis found the
floor to bind. So the product, not the sum, is the fallback that the project's first rule favours; no clip per group
is then needed for regulators. Which nodes are a product and which a shared site stays 9.168's Fable question, and
**either answer keeps the floor**, so the floor does not wait on it.

### 3.3 An inhibiting edge with nothing sourced

**Read.** 9.167's plan: "Where S0 is not sourced, the edge stays linear". **Derived.** For an activating edge that
is safe, since w x is at least -w. For an inhibiting edge it is the unsafe case: -w x has no lower bound. The
one-site law has a single constant, fixed by its slope at rest, so the inhibiting edge whose rest slope is w is
g with e_i = w and nothing else; it adds no parameter and agrees with the linear edge to first order (at w = 0.8:
-0.074 against -0.080 at x = 0.1, and -0.762 against -3.2 at x = 4; V5). It needs w below one, which a fraction is.
**Judgement**: this keeps what the linear edge states, its slope, and drops only what no inhibitor does, which is
take an activity below zero.

### 3.4 The seed as a factor

**Read.** The 9 December analysis's row 13 already makes the seed a factor (1 + u). **Measured**: the seeds are the
only place the built round breaks the floor today (section 2). A complete loss then gives exactly -1 whatever the
node's inputs, which an added -1 does not.

### 3.5 Carry the ratio, not the deviation

**Derived.** The deviation form computes an edge's denominator as 1 + (1 - e) x, which at the floor is 1 - (1 - e)
and not e: at e = 0.1 it evaluates to 0.09999999999999998, so f(-1) comes out as -1.0000000000000002. The map's
slope at the floor is 1 / e, so each further edge multiplies that error by up to 1 / e. The ratio form,
q / (e + (1 - e) q), has no subtraction for q >= 0.

**Checked** (`verify_ratio.py`, `verify_gap.py`, `verify_gap_final.py`, `verify_trial_606.py`). Same networks, same model, both
forms: the ratio form never produced a negative ratio; the deviation form went below -1 in 902 of the 2,000
networks, as far as -1.00000013. Of the 1,777 whose plain round settles, 1,776 ended at the same state in both
forms. **One did not**: its deviation run first passed the floor at round 33, by 2.2e-16, and ended with one node at
-1 where the ratio run has +32.9. The deviation run's end state satisfies the round to 4e-15, with five ratios within
2e-13 of zero, so that network very probably has a second steady state there, and the rounding decided which one the
run from rest reached. Item 42 (5) registers that "the branch from rest is
read", so this is the reading the registration depends on. **Judgement**: one case in 1,777 random test networks
says it can happen, not how often it would on the graph. The ratio form is a representation of the same model with
the same steady states, so it displaces no physiological version; its justification is this result.

## 4. Way 2: the solver

**Checked.** A one-step accelerated proposal (Anderson mixing with a memory of one) had a negative component in
4,618 of 113,814 proposals, 4.06 percent, on networks whose plain rounds never left the domain. **Read**: the
registered root-finder's own instance is the -12.112486 above. **Derived**: by 3.2 the plain and the damped round
cannot leave the domain, so the rule "refuse an accelerated step with any negative ratio and take the plain round"
never evaluates the map outside its domain. It guarantees the domain, not convergence. Working in ln q would make
the domain the whole line, at the cost of a complete loss sitting at minus infinity; not examined further here.

## 5. Way 3: the guards, kept as the fallback

| guard | constant it needs | what it costs |
| --- | --- | --- |
| a clip on each group, max(0, A_g) (the 9 December analysis, 1.2) | none | no gradient where it binds; the analysis shows it must be per group, since two groups at -0.778 otherwise read as a partial loss of -0.395 |
| a clip on the node or on a map's argument | none | the same, and it does not see two negative groups |
| an asymptotic floor | a sharpness, which no measurement gives | a value chosen for the solver |

**Judgement.** Each is a numerical device, and the project's first rule allows one "only with a stated justification
of why the physiological version is not used". With 3.1 to 3.4 the physiological version exists for 94.9 percent of
the negative edges, so a guard's justification would have to rest on the rest, or on the cost of amending.

## 6. What this does not settle

1. **Shares.** A share-weighted sum needs each route's share of the resting flux, the "flux share" of the study
   sheet's "a steady-state gain is an elasticity times a flux share". They are not held (the settle-point analysis's
   open choice O4). An equal split keeps the floor and is a convention that would need its own justification.
2. **Reversible reactions.** A net flux is signed by nature. The 9 December analysis offers the one-site reversible
   law or two one-way routes, and asks the owner whether the floor stays on such nodes (its question 11, against item
   27). A reversed producer can still pull a pool below zero through a plain sum, so pools need its balance law.
   Not verified here.
3. **Families D and E**, 2.9 percent of the negative edges: a drain is a division by a capacity, which is the
   e_i = 1 member with no ceiling, and the membrane potential has the conductance law and a gating map. Named, not
   worked.
4. **Settling.** None of this makes the round converge; the saturation pass's finding stands that saturation gives
   boundedness and not convergence. A product also brings steady states of its own, as the one diverging test network
   shows.
5. **Nothing was measured on the graph beyond the counts of section 2.** The checks are on random test networks.
6. **No source was read.** The binding law is derived, not cited. The assignment of relations to families in
   section 2 is this session's reading of the relation names.

## 7. What adopting it would touch

Nothing here is registered or ruled. **Read**: 9.168 lists what adopting an operator by type would amend, item 37f
(1) and item 42 (1) first. Beside that list, this record would add, for the owner: 9.167's plan gains a second
formula, e_i = S0 / (S0 + K) for an inhibiting edge, and its "stays linear" gains an exception for one; the 9
December analysis's fallback among regulators becomes a product; the state is carried as a ratio; and the
root-finder refuses an accelerated step outside the domain.
