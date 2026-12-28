# Pooling the edge gates by evidence class: the working behind decision 9.197

Class: record. Recorded 28 December 2026. Append only.

What this is: the derivations, the numbers and the literature behind the owner's ruling of 28 December 2026 that
neither shape of a pooled or hierarchical prior over the edge gates of decisions 9.57 and 9.62 is added. The ruling,
its date and the owner's words are in row 9.197 of `docs/open_decisions.md`; this record carries the working, so that
the row stays inside the 19,000-character ceiling of `tests/test_decision_log_integrity.py` (the owner, 21 December
2026: "just keep moving reasoning to records").

**The question, as the owner put it** (28 December 2026, in the session's task text; not otherwise in the repository):
"decision 9.57 puts a soft gate on each edge whose evidence can be classified. I am considering an additional
mechanism and I want to know whether it would actually benefit anything. I would rather hear no than a polite yes."
The mechanism: "add a mechanism that encourages similar outcomes for similar gate choices, so gates on similar edges
end up similar instead of each being pulled independently to its tier's fixed number. Two shapes it could take: each
gate shrinks toward a level learned for its group rather than a level fixed in the config; or the loss penalizes the
difference between gates that share a group. The edge's evidence classification would define the group." The owner
asked five questions, named the five answers' order and added "Go by the decision sheets and records rather than the
source, which is not kept current."

**Provenance and models.** The repository was read at commit `cdc733a` (28 December 2026, 16:27 UTC) and the ruling
recorded at `6e0a7f8`; `configs/edge_prior_tiers.csv` and rows 9.50, 9.57, 9.62 and 9.63 are byte-identical between
the two, checked by comparing each row's SHA-256 across the two commits. The repository reading and the derivations
of section 3 ran on Fable 5.2 and were finished on Opus; the arithmetic of sections 2 and 3 was computed in this
session and its output is quoted here. **The literature of section 4 ran in the claude.ai research tool, whose model
is not named to the session, and is flagged under CLAUDE.md "Models" as research run on another model.** Nothing in
the ruling rests on it: section 4 is corroboration, and a Fable pass rechecks it before any of its citations is built
on or claimed from. That pass kept no progress log in this repository, which departs from "Research passes keep their
work on disk"; its report is reproduced in substance in section 4 rather than filed beside this record, and no
`docs/references.bib` entry was made for any work it names, since each entry needs the verification CLAUDE.md
requires and none was done.

**Nothing here is a measurement on the current release.** Every count below is history on the October 2026 v4 build or
on the planted worlds of 16 and 17 October 2026, as each line says.

## 1. What the records say, against the premises the question stated

Four premises of the question differ from what the records hold. None of the four changes the answer; two of them
strengthen it.

- **The gate kind.** The question describes the soft gate of 9.57, `g_e = sigmoid(theta_e)` started at `p_e` with
  penalty `sum_e n_e KL(Bern(p_e) || Bern(g_e)) / W` (`docs/records/2026-10/edge_priors.md` section 3). That form is
  built, but since decision 9.62 option (e), decided and built the same evening of 16 October 2026, **hard concrete
  gates are the default kind whenever edge priors are on**: each tier's `(p, n)` becomes a binary prior
  `pi = sigmoid(n logit p)`, the stochastic pass pays `KL(Bern(q_e) || Bern(pi_e))`, a second pass trains the gates
  alone with the read-out in the forward pass, and both encoders read a closed gate as a deleted edge. The owner's
  study sheet describes the arms in the hard form. The answer is given for both kinds below.
- **The two measured numbers are properties of the prior, not of any fit.** Row 9.62 records that "pi is above 1/2 for
  all but 15 of the 163,276 gated edges" and that closing a curated edge costs 2.2 nats and a text-mined one 0.1.
  `docs/figures.md` section 12 states that the 15 are the edges an IntAct absence lowered, that the count is of
  17 October 2026 and that "it has not been measured on v5 since". The costs are `n logit p` read off the tier table,
  recomputed in section 2. Nothing was fitted to obtain either number, so neither tells how much the gates move.
- **No fit of the gates to real labels exists.** Row 9.195 (28 December 2026) states that "no fitted run exists on the
  rebuilt graph", and nothing in `docs/research_summary.md`, `docs/development_sessions.md`, the rows and records of
  9.57, 9.62 and 9.63 or the committed `runs/` folder records one. The only fitted-gate evidence is the planted-truth
  simulation of `docs/records/2026-10/edge_gate_simulation.md`.
- **The gated set is smaller than 163,276.** Since decision 9.63 (b), built 17 October 2026, a curated edge with at
  least two independent records of which one is human evidence is taken as known and carries no gate: 38,435 edges on
  v5, leaving 124,841 gated (`docs/records/2026-10/edge_priors.md` section 11).

A fifth point decides where the useful part of the idea already lives. **Tier values estimated from data are already
decided, by another route.** Row 9.63 option (d) is "the tier values estimated from data rather than set by hand, by
orthogonal validation (for the transcription tiers, transcription-factor knockdown data) or by a positive-unlabelled
classifier with curated edges as positives and a popularity feature", which the owner took on 16 October 2026 "as a
further control on top". It is not built. `docs/records/2026-10/knowledge_graph_practices_review.md` recommends
sampled recuration per tier and perturbation checks as its reference, and notes that only three of the resources read
calibrate their scores against a reference at all.

## 2. The tier table as it stands, recomputed

Computed in this session from `configs/edge_prior_tiers.csv` at `cdc733a`, with the pseudo-count
`n_e = s unit_strength min(max(r, 1), cap) ** tempering` at `s = 1`, `cap = 2` and `tempering = 0.5`, the hard-gate
prior `pi = sigmoid(n logit p)` of 9.62 sub-choice (iii) and the closing cost `n logit p` in nats.

| family | kind | p | unit | n (r = 1) | pi | cost | n (r >= 2) | pi | cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| signalling | curated | 0.90 | 1.0 | 1.000 | 0.900 | 2.197 | 1.414 | 0.957 | 3.107 |
| signalling | unreferenced | 0.70 | 0.5 | 0.500 | 0.604 | 0.424 | 0.707 | 0.645 | 0.599 |
| signalling | text_mined_only | 0.60 | 0.5 | 0.500 | 0.551 | 0.203 | 0.707 | 0.571 | 0.287 |
| transcription | curated | 0.85 | 1.0 | 1.000 | 0.850 | 1.735 | 1.414 | 0.921 | 2.453 |
| transcription | unreferenced | 0.70 | 0.5 | 0.500 | 0.604 | 0.424 | 0.707 | 0.645 | 0.599 |
| transcription | text_mined_only | 0.55 | 0.5 | 0.500 | 0.525 | 0.100 | 0.707 | 0.535 | 0.142 |
| transcription | factor_below_detection | 0.30 | 0.5 | 0.500 | 0.396 | -0.424 | 0.707 | 0.355 | -0.599 |
| transcription | nonhuman_only_evidence | 0.50 | 0.5 | 0.500 | 0.500 | 0.000 | 0.707 | 0.500 | 0.000 |
| enzyme_regulation | in_vitro | 0.60 | 0.5 | 0.500 | 0.551 | 0.203 | 0.707 | 0.571 | 0.287 |
| curated | curated | 0.90 | 1.0 | 1.000 | 0.900 | 2.197 | 1.414 | 0.957 | 3.107 |

The 2.197 and 0.100 reproduce the 2.2 and 0.1 nats of row 9.62. **The cost is also the margin to the read-out's
threshold**, since the read-out opens an edge when `q_e >= 1/2`: 0.100 nats for text-mined transcription, 0.203 for
text-mined signalling and in vitro enzyme regulation, 0.424 for unreferenced, and **zero for the nonhuman-only tier**.
Two tiers start below one half by design, `factor_below_detection` at 0.396 and nothing else; the
`nonhuman_only_evidence` row sits exactly at one half, which its own note in the table intends ("a hard gate starts
open at the margin and the data decides").

**A discrepancy, flagged and not resolved here.** The ten rows give **14** distinct `(p, n)` settings with the record
count capped at 2, where row 9.62 records that "the gated edges share 15 (prior, strength) settings" on the v4 graph.
The row's count was taken on the graph, where the Beta update for an IntAct absence makes settings the table alone
does not hold; the difference is not traced here, and nothing below rests on which number is right.

## 3. The derivations

Symbols: `theta_e` the gate logit, `g_e = sigmoid(theta_e)`, `p_k` the tier's number, `n_e` the pseudo-count,
`mu_k` a learned group level, `lambda` the weight of a difference penalty, `R` the gates of a group that the labels
reach, `U` the gates they do not, `N = R + U`, `m` a hyperprior strength, `pi_k` and `q_e` the hard-gate prior and
open probability, `E_e` the fall in data loss in nats when edge `e` alone is closed. The numbers in this section are
test values on toy cases computed in this session, not physiology and not measurements on any graph.

**The fact both shapes run into.** A gate the labels do not reach does not move: the gates' logits are their own
parameter group without weight decay, and "A gate the data does not reach has no data gradient and stays at its prior
(checked under AdamW at rates 1e-3 and 1e-2: no movement in 3,000 steps)" (`edge_priors.md` section 3). Row 9.63 puts
the same fact as "each gate learns only from the labels its own edge affects". So within a tier the fitted gates are a
small moved set and a large unmoved one, and the unmoved ones carry no information of their own.

**D1. Shape B adds no anchor; it stiffens the one that is there.** Every gate of a `(family, kind)` already shares the
anchor `p_k`, so closeness to the anchor already implies closeness to each other. To second order, with
`a_e = n_e p (1 - p)` and a common `a`, the present penalty is
`(a/2) [N (theta_bar - theta_0)^2 + sum_e (theta_e - theta_bar)^2]`, and a pairwise penalty is the same quantity up to
a factor, since `sum_{e<e'} (x_e - x_e')^2 = N sum_e (x_e - x_bar)^2`. Adding `(lambda/2) sum_e (theta_e - theta_bar)^2`
therefore changes one coefficient, from `a` to `a + lambda`, and leaves the anchor where it was. That is a larger
pseudo-count on deviations from the group mean, which the owner can already set with `s` or the unit strength.

Checked numerically on one group at `p = 0.6`, `n = 0.5`, with 20 reached gates whose label-preferred values average
0.31 and a convex stand-in for the labels' pull at strength `c = 2`. At `R / N = 0.10` the reached gates move from a
mean of 0.370 at `lambda = 0` to 0.472 at `lambda = 1` and 0.518 at `lambda = 1000`, while the unreached gates move
from 0.600 to 0.543 and 0.518. **At `R / N = 0.0020`, nearer the real graph's density, `lambda = 1000` leaves the
unreached gates at 0.598 and returns the reached gates to 0.598**: the penalty cancels what the few reached gates had
done and moves nothing else. At the label density the simulation records for the real graph, shape B is a way of
discarding the only signal the gates have.

**D2. Shape A, soft kind: the level is set by the reached gates and exported to the rest.** With `p_k` replaced by a
free `mu_k`, an unreached gate sits exactly at `mu_k` and so contributes nothing to its stationarity, which reduces to
`sum over reached gates of n_e (logit mu_k - logit g_e) = 0`. The config number drops out of the objective and
survives only as a starting value. Checked numerically on the same group: the level settled at 0.302 and took every
unreached gate with it, identically at `U = 0`, `U = 2,000` and `U = 200,000` (0.3017 at the last). With a hyperprior
`m KL(Bern(p_k) || Bern(mu_k))` the level interpolates, but `m` must be large against the summed pull of the reached
gates, `R n c / (n + c)`, which is 8 pseudo-counts in this case and not against `N`: `m = 8` gave 0.449, `m = 32`
gave 0.540 and `m = 128` gave 0.583 against the tier's 0.600. So the config number holds only when `m` is set per
group, which is one more value to choose on the development folds beside those 9.50 already owes.

**D3. What a learned level is, in each encoder.** In the linear-response reading an edge enters as a share at its
target, `sign w g / sum(w g)`, and a factor common to a node's inputs cancels: computed on a star of three inputs with
weights 1, 2 and 1, all in one tier, the shares are 0.25, 0.50 and 0.25 at a tier level of 0.60 and **identically**
0.25, 0.50 and 0.25 at 0.30. `mu_k` therefore has no gradient at a target whose gated inputs lie in one tier, and is
identified only where tiers mix or meet ungated edges at gate 1; on a mixed target (0.90, 0.60, 0.60) the shares are
0.333, 0.444 and 0.222, and moving the text-mined level to 0.30 makes them 0.500, 0.333 and 0.167. There `mu_k` is a
relative weight between evidence classes. In the message-passing reading the divisor is the in-degree, so `mu_k`
scales every message on the tier's edges: 0.200 at a level of 0.60 against 0.100 at 0.30 on a node of in-degree 3,
which is a gain per evidence class, collinear with any per-relation gain on the same edges. **In both readings a
learned level is a transmission magnitude assigned by evidence class**, which 9.57 excludes in the owner's own terms:
"a confidence is not a transmission magnitude (how much signal passes); it is a prior on whether the edge is there and
how far the fit may move it."

**D4. Shape A, hard kind: the level can close a whole tier.** A learned group prior satisfies
`pi_k = mean_e q_e` with `q_e = sigmoid(logit pi_k - E_e)`; an untouched edge has `E_e = 0`, so `q_e = pi_k` and it
drops out, leaving `pi_k` fixed by the touched edges alone. Computed on 300 touched edges whose `E_e` had standard
deviation 1 nat, starting from 0.525: a mean `E_e` of +0.06 nats moved the fixed point to 0.450, +0.2 nats to 0.213
and **+0.4 nats to 0, with no interior fixed point at all**; -1.0 nats sent it to 1. The same values came out at
`U = 0` and at `U = 15,000`. Because the read-out opens an edge only when `q_e >= 1/2`, a level that falls below one
half **closes every untouched edge of its tier at once**, and section 2 gives the margin: 0.100 nats for text-mined
transcription, 0.203 for text-mined signalling and in vitro enzyme regulation, and zero for the nonhuman-only tier.
A further consequence, derived and not checked numerically: in the binary pass the cost `-log Bern(z_e; pi_k)` with
`pi_k` learned beside point values `z_e` has its optimum in `pi_k` at the tier's open fraction, which with few closures
is near 1, and that raises the cost of every closure, so the joint optimum moves towards a tier that cannot be closed
at all.

**D5. Neither shape is borrowing strength.** Partial pooling needs units that each carry a little data. Here a tier's
gates are a small reached set and a large unreached one, so shape A exports the reached gates' preference to the
whole tier and shape B cancels it. And what the reached gates carry is the label fit's preference, which the project's
own record already declines to read as evidence about the graph: "A gate the fit closes says that, at this strength,
the fit predicted the labels better with less of that edge's signal. It is not evidence that the edge is absent"
(`edge_priors.md` section 7).

**D6. Where the variance would have to come from.** With the record count capped at 2, `n_e` takes two values per
tier, so a tier holds at most two distinct prior settings and there is no within-tier evidence variation for a group
level to summarise. A grouping that would justify tying gates is **shared provenance**, several edges resting on one
claim, paper or resource, because an evidence class shares a rate and not a fact. That is a session's observation and
was not put to the owner; `docs/records/2026-10/knowledge_graph_practices_review.md` already carries the related
finding that a paper behind more than 100 edges should count as one record of its own kind, which decision 9.70 (3)
built as `--curated-label-bulk-papers`.

## 4. What the literature pass adds

Flagged as above: run in the claude.ai research tool on a model not named to the session, corroboration only, no
bibliography entry made, a Fable recheck owed before anything here is built on or claimed from. Peer-review status is
as that pass reported it and was not verified by this session.

- **Shape B.** Difference penalties in print are introduced for structure an anchor does not already encode. The fused
  lasso is "designed for problems with features that can be ordered in some meaningful way" (Journal of the Royal
  Statistical Society Series B, 2005, doi 10.1111/j.1467-9868.2005.00490.x, abstract read), and the
  network-constrained penalty "encourages smoothness of the coefficients on the network" (Bioinformatics, 2008,
  doi 10.1093/bioinformatics/btn081, abstract read). A published comment on the latter found the compared procedures
  "perform considerably worse compared to the null model" on held-out data (Bioinformatics, 2008,
  doi 10.1093/bioinformatics/btn412, excerpt read). No paper states D1's identity, which is elementary algebra.
- **Shape A.** The models that learn a group inclusion probability all have units that each carry likelihood: the
  empirical-Bayes selection criteria of Biometrika, 2000 (doi 10.1093/biomet/87.4.731, abstract read); the group
  spike-and-slab lasso, whose per-group probability "will be estimated to be large if group g has important
  predictors" (Bioinformatics, 2018, doi 10.1093/bioinformatics/btx684, excerpt read); and a hierarchical
  spike-and-slab study that finds it "beneficial to borrow strength across groups when estimating the prior inclusion
  probability" only where groups carry concordant information (BMC Bioinformatics, 2022,
  doi 10.1186/s12859-022-04770-3, excerpts read). None covers a group most of whose members carry no data.
- **Degeneracy.** The variable-selection study of Annals of Statistics, 2010 (doi 10.1214/10-AOS792, excerpts of the
  author version read) reports that "the EB procedure gives the degenerate p̂=0 or p̂=1 solution much too often", and
  it estimates the inclusion probability by marginal maximum likelihood, where shape A would estimate it jointly with
  the gates, which is more exposed. Boundary estimates of group-level parameters with few informative groups are
  likewise documented: "Group-level variance estimates of zero often arise" when the number of groups is small
  (Psychometrika, 2013, doi 10.1007/s11336-013-9328-2, abstract read). This is D4's failure in a published form,
  though D4's own mechanism, the sign of the mean of `E_e`, was not found in print.
- **Partial pooling.** The template case had every unit's own observation: 45 at bats each, to "predict each player's
  batting average over the remainder of the season" (Journal of the American Statistical Association, 1975,
  doi 10.1080/01621459.1975.10479864, excerpts read).
- **Gates.** The hard concrete paper's own grouping device is a hard tie, "simply share the gate between all of the
  members of the group" (ICLR 2018, arXiv 1712.01312, excerpts read), not a learned group prior, and the pass found no
  successor that learns a per-group prior probability or a per-group `lambda` for gates.
- **Reliability by source, in practice.** Systems that assign reliability by evidence source measure it against a
  reference rather than learning it downstream: the INDRA belief model lets "parameters to be either manually set or
  estimated from curation data" (Molecular Systems Biology, 2023, doi 10.15252/msb.202211325, excerpts read), and
  STRING's channel scores are "derived by benchmarking the performance of the predictions against a common reference
  set" (Nucleic Acids Research, 2005, excerpts read). Designs that learn per-source weights beside a downstream task
  report overfitting or weights that collapse, and none compared the learned weights with measured reliability.
- **Modular inference.** The case for keeping an upstream module out of a downstream fit: "for regular use of certain
  modularizations" (Bayesian Analysis, 2009, doi 10.1214/09-BA404, excerpts read); where the downstream link is
  speculative "we may prefer to use only information from Z to estimate ϕ" (Statistics and Computing, 2015,
  doi 10.1007/s11222-014-9503-z, excerpts read); and calibration without a discrepancy term "may lead to biased and
  over-confident parameter estimates" (Inverse Problems, 2014, doi 10.1088/0266-5611/30/11/114007, abstract read).
  This is the same literature the pass of 27 December 2026 read for decision 9.154
  (`docs/records/2026-12/error_offsets_and_contested_gates_2026-12-27.md` section 1.2), reaching the same place.
- **Nothing found that would overturn the above.** The pass reports no published result showing a learned group level
  for gates or edge indicators that is well identified and beneficial where most members carry no data, and none
  showing a within-group difference penalty adding information beyond a shared anchor. It did not cover Bayesian graph
  neural networks with block-model graph priors, so the absence is not proof.

## 5. The cost, if it were built anyway

- **Parameters.** Shape A adds one level per populated tier, eight of the ten rows on the October v4 build, and, if the
  config number is to keep any force, a hyperprior strength per tier (D2): up to ten more values to choose on the
  development folds, on top of the tier values, the global strength and the gate learning rate that 9.50 already owes.
  Shape B adds `lambda`. Both cut against the standing rule of CLAUDE.md, Modelling, that a design of the session's own
  adding learned parameters "says so and states why", in what the owner calls "an already data-sparse setting".
- **Identifiability.** `mu_k` and the per-edge logits are not separately identified on unreached edges, which equal
  `mu_k` whatever it is (D2). The project's own record of this failure class is rows 9.55 and 9.56, where a fitted
  per-group reliability collapsed to prevalences of 0.0055 and 0.0029 against 0.9998 and 0.9989 and was demoted to a
  diagnostic that sets no weight.
- **The encoders.** D3: no gradient at single-tier targets in the linear-response reading, a gain per evidence class
  in the message-passing reading, and a transmission magnitude by evidence class in both, which 9.57 excludes.
- **The controls.** The permuted control shuffles the priors, probability and strength together, among the gated edges
  of each relation (`edge_priors.md` section 5). Under shape A the probability drops out of the objective, so that
  control loses its meaning and would have to shuffle group membership instead. The arms already refuse the registered
  forward-cone normalisation (9.16), so a learned level would add a second reason they cannot be registered.

## 6. The measurement that would settle it, if the owner ever wants it

The planted-truth harness of `docs/records/2026-10/edge_gate_simulation.md` already carries everything needed. Arms:
fixed tiers; shape A with and without a hyperprior; tiers set to the planted truth as an oracle; shape B at two values
of `lambda` as a check that it reproduces the fixed arm. Tier settings: calibrated, optimistic and pessimistic, as
that record defines them. Label regimes: 800 perturbations, and the real graph's ratio of 0.043 training positives per
gated edge. At least five worlds per cell, compared paired by world. Quantities per tier and world: the gap between
the level and the planted real share, `|mu_k - share|` against `|p_k - share|`; the read-out's closure precision and
the count of real edges closed; the number of closures; the held-out loss per label against the graph with every edge
open; and the number of worlds in which a tier's level leaves (0.01, 0.99) or crosses one half. A benefit would be:
under the mis-set tiers the learned arm closes most of the gap to the oracle on every tier in every world, lowers the
count of real edges closed, does not raise it under the calibrated setting, never collapses a tier and does not
predict held-out labels worse than leaving every edge open. A gain inside the attainable range that record measured,
0.0013 to 0.0060 nats per held-out label, would not count, nor would a result at 800 perturbations alone. One trap to
report rather than score: under the optimistic setting a text-mined level collapsing below one half would close that
whole tier and raise precision by default, which the collapse count separates from a real gain.

## 7. What this record does not do

- It rules nothing. The ruling is the owner's and is in row 9.197.
- It takes no measurement on release v0.5 or on any current build, and reruns none of the October simulations.
- It does not reproduce row 9.62's count of 15 `(prior, strength)` settings, and flags the difference from the ten
  rows' 14 in section 2 rather than resolving it.
- It adds no `docs/references.bib` entry and verifies no licence or peer-review status for the works of section 4.
- It does not read the Python source, by the owner's instruction.
