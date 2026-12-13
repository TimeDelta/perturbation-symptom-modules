<!-- A record: corrected by a dated addition, not by an edit. -->

# Chronic exposure as a represented quantity: the design pass of exploration item 11 (decision 9.118)

Research pass of 5 December 2026, on Fable (`claude-fable-5-2`) throughout; no fallback occurred. Read against the
worktree's `main` at `8d0137fd`. **This record rules nothing and changes no code, rule or registered document.** The
design is the owner's (row 9.118 of `docs/open_decisions.md`); what follows are candidate designs, what each needs and
costs, and a recommendation. Its progress log is `chronic_exposure_design_2026-12-05.progress.md` beside it, and the
pages it read are saved in `data/raw/public_pages/chronic_exposure_2026-12-05/` of the main checkout (not committed),
each with its address, time and SHA-256.

**Wording.** "Compound", "medication" or "treatment" is used in place of the word the 5 December 2026 wording rule
avoids. The word is kept only inside quotations, titles, file names, identifiers and field names, which cannot be
changed without breaking them.

**What was and was not measured.** No built graph and no `data/processed` directory exists on this container, so
**nothing here is measured on any graph**, and the count item 11 asks for (how often a field returns to a node it has
reached) is specified in section 7 and not taken. Two things were computed, neither on a graph: a count of
time-typed terms in the raw SIDER 4.1 file (section 6.3), and a numerical check of the derivation of section 4.2 on a
two-variable toy. Every number quoted from an earlier record carries that record's graph and date.

**Standing of two records this pass builds on.** `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md`
and `docs/records/2026-10/steady_state_readout_alternatives.md` were ruled "not ... evidence of anything" by the owner on
27 October 2026. Their measurements are not used. Two of their derivations are used, as derivations and marked where
they appear: that one round of the damped iteration is one half-life of every node at once (1.4 of the first), and
the nesting of a fast and a full steady state (3.4). Whether those derivations stand under the strict reading of that
ruling is the owner's open question, recorded in that record's status section; the arguments below that depend on
them are re-derived here in the form they need, so that they can be checked without it.

---

## 0. The answer in brief

1. **No step of the encoder is a physical time, as built or as decided.** As built (this checkout), a round advances
   every node by the same fraction of its own, unsourced, relaxation, so a round separates by graph distance and not by
   time. As decided, there are no rounds at all: decision 9.157 replaces them with a root-finder whose iterations are
   a solver's, and decision 9.153 reads steady states along a ramp of *exposure level*, which is a dose axis and not
   a time axis. Amendment item 40 already registers this: "A round is not physical time while the relations carry no
   timescale", and "Rest and the steady state are the only points of a trajectory that do not depend on timing".
2. **So the owner's proposal cannot be built as worded**, because the thing it reads (a propagation round) no longer
   exists in the forward pass and was ruled out of the prediction when it did (37f `[R 5]`, answered by item 40). What
   it was reaching for survives in another form: a field "reaching back to a previously visited node" is a feedback
   loop closing, and a reading before and after a loop closes is a reading of two steady states, one with the loop
   open and one with it closed. That needs no round and no timescale, only a statement of which loops are slow.
3. **The pharmacology literature's slow-feedback models have exactly that structure.** In the moderator model of
   tolerance, when the counter-regulating state is slow the response sits on three plateaux in turn: the acute one
   (the slow state still at rest), the adapted one, and after the input is removed a rebound (the slow state still
   adapted). Each is a steady state of a sub-system; none needs a rate. In the logarithmic coordinates the
   linear-response encoder is written in, that model is a two-edge signed loop, exactly linear.
4. **What the registered readout lacks for late-onset effects is mostly process, then history, and only last time.**
   The steady state the encoder solves is already the infinitely-chronic reading of every process the graph holds.
   It cannot show tardive dyskinesia because the graph holds no adaptive process at the D2 receptor (item 12's
   subject), and because the registered readout reads only the branch rising from rest, so a state that only a
   history reaches, such as exposure lowered after adaptation, is registered as not read (item 40 (5)).
5. **Recommendation (section 9): plateau readings.** Add no time axis. Mark the adaptive relations of item 12 as
   slow, and read each compound on up to three families of steady states that share every parameter: *acute* (slow
   relations held at rest), *adapted* (the registered readout, unchanged) and *lowered* (the slow states held at
   their adapted values while the exposure is ramped back down). The acute family joins item 40's hard maximum,
   which costs nothing in description length; the lowered family is first reported beside the prediction and
   scored on the labels that state a time course, and enters the prediction, if the owner wants it there, through
   one gate per symptom (tens of bits in all). A reading point learned per compound and symptom is not
   recommended at any stage: the description length charges it more than the labels can repay. The design costs
   no parameters beyond item 12's edges and up to three times the solves, and it is testable without symptom
   labels first.
6. **The limit to say out loud.** A linear negative-feedback loop can cancel a blockade at most; it cannot overshoot
   while the exposure is held. So plateau readings separate tardive dyskinesia from parkinsonism by the *lowered*
   reading (where the sign at the receptor flips), which fits the clinical facts that a dose increase masks tardive
   dyskinesia and a dose reduction worsens it, but does not by itself produce tardive dyskinesia under steady
   continued exposure, and says nothing about why it is "often irreversible". Two of the literature's other accounts
   (cumulative damage, and plasticity that latches) need something a reversible slow state cannot give.

---

## 1. What has changed since item 11 was written, and what each change does to its questions

Item 11 was written on 7 November 2026 against an encoder that iterated rounds and a head with one gate per module
and node. Five things have changed.

| change | what it is | what it does to item 11 |
| --- | --- | --- |
| Decision 9.153, amendment item 40 (24 November; rest ruling 30 November) | The prediction is each symptom's highest logit over the steady states at levels k/N of the full exposure, k = 1..N, on the branch continued from rest. Gene and allele perturbations have no ramp. | The readout is already a *set* of readings with a parameter-free rule for choosing among them (a hard maximum). "Which round should actually produce the symptoms" has a ruled answer for the dose axis; the question left is whether exposure *history* joins that set. Item 40 (3) and (5) register the two gaps this pass is about: "Chronic adaptation ... is represented only where the graph holds its edges", and "a state only another history reaches, such as an earlier dose or a stressor" is not read. |
| Decision 9.157 (30 November; float64 on 2 December) | The fixed point is found by a root-finder with Anderson mixing and implicit differentiation, built first on the linear encoder. Not in this checkout: `linear_response_encoder.py` at `8d0137fd` still runs the damped iteration. | Removes the object the owner's proposal reads. A root-finder's iterates are not rounds of propagation: Anderson mixing combines earlier residuals, so no iterate is "the field after k steps", and none is a state the physiology passes through. Sub-questions 1 to 3 of item 11 are therefore answered for loops and steady states, not for rounds (sections 2, 3 and 7). |
| The rest ruling (the owner, 30 November: "yes, rest doesn't count for the prediction either") | Rest is not among the levels the maximum is taken over. | A reading added by this pass that returns the system toward rest (a full withdrawal) must be defined so that it is not rest itself. The *lowered* reading of section 5.4 is not rest: the exposure is zero or reduced but the slow states are displaced, so the state differs from rest wherever an adaptive state reaches. Whether the fully withdrawn state counts as "rest" under the ruling is a question for the owner (section 10, Q5). |
| Decision 9.158 (adopted 30 November; attention reduce 1 December), replacing 9.119 | Modules have no support parameters. Members are grown each epoch from co-activation profiles over the training rows; a compound's profile columns are "the states behind its winning symptom logits, weighted". A module costs two query numbers, a scale, a bias and its open links. | Replaces the module-support record's seven options as the thing item 11's sixth question bears on. The question "how many readings per symptom each option can take without the parameter count growing" now has the answer "any number", and the bearing moves to the profiles (section 6.5). |
| 37f (registered direction, not built): saturation inside the fixed point, the 0.9 gain clamp removed | The field will not be linear once it is built; folds and oscillations become possible, and the ramp pilot of 27 November 2026 (planted networks only) shows a fold jump landing on another stable state. | Item 11 asks which exposure-duration models "can sit on a signed graph that is linear in the field". The answer is given twice in section 4: for the linear encoder as built, and for 37f's, where bistability gives the one kind of history dependence a steady-state model can hold. |

Not changed: the graph holds no exposure duration, no receptor amount and no adaptive relation; the labels of the
medication sources carry no onset (section 6.1).

---

## 2. Whether any step of the encoder corresponds to physical time

**As built** (`mechanistic_pathway_learning/models/linear_response_encoder.py` at `8d0137fd`): the update is
`h(t + 1) = (1 - damping) * h(t) + damping * (sum_r gain_r * (S_r h(t)) + u)` with damping 0.5, iterated until the
relative change falls below a tolerance. Its own docstring says "damping sets the transient only". Re-derived here:
with the couplings removed, each node's deviation from its target is multiplied by `(1 - damping)` per round, whatever
the node is. So one round moves a synaptic pool, a transcript and a protein abundance through the same fraction of
their own relaxations, which in physical time differ by many orders of magnitude (the node-class table of the
timescale record's parent, 1.2, a reading of literature, puts them from about a millisecond to days). There is no
instant at which all nodes have completed the same fraction of their own relaxation, so **the field after k rounds is
not the state of the physiology at any time**. What a round does order is graph distance: after k rounds the field
holds walks of length at most k from the seed.

**As decided.** Three statements, each already ruled or registered, settle it:

- Item 40: a peak over rounds "would mostly read" the equal response rates, the step size and the step input, none of
  which the model holds; "the per-round readings of the iteration are not a registered prediction".
- Decision 9.157: the forward pass is a root-finder. Its iterates are not a trajectory.
- Item 40 (1): the ramp's levels are "evenly spaced in the input's own units". The ramp orders states by exposure
  *level*, on the assumption (registered as a limitation in (3)) that "the network is taken to settle quickly compared
  with how fast a drug's exposure changes". A level is a dose, not a date: level 3 of 10 is the steady state at
  three tenths of the full exposure, whether that exposure is reached in an hour or a month.

**What the timescale record allows.** `docs/records/2026-10/relation_timescale_ordering_2026-10-26.md` is the
project's one record of physical ordering. It does not give rates as coefficients; it bins each *relation* as fast,
slow or straddling against three observation times (about 2 hours, 6 weeks, 1 year), and its main finding is that
"the partition is a function of the observation time rather than a list". Its relation counts are the v4 graph's
(17 October 2026) and it says so. Three things in it bear here:

- At about 1 year "every relation's bulk is FAST, which is the full fixed point; what tardive dyskinesia lacks is the
  adaptation loop the graph does not hold ..., not a partition". So for the late-onset case, time enters only through
  a process that is not in the graph.
- At about 2 hours the straddling band is "thousands of edges across at least five relations" (transcription's
  immediate-early tail, hour-scale metabolite pools, slow-off targets). So an acute reading defined by freezing
  everything slower than 2 hours has a large band that belongs to neither side, and the record's own judgement is
  that this reading is "the one least entitled to the limit the split rests on".
- Physical time therefore enters this model in one honest way: as **membership**, a statement per relation of whether
  it has relaxed by the time of observation. It cannot enter as a step count.

**The owner's remark of 6 November** ("the contraction coefficient should either be different for each drug or be
removed completely and find a way to determine read out timings") is answered by what has been ruled since: the
clamp is removed by 37f (5), and the "read out timings" are item 40's levels, which are exposure levels. What is
still open from it is exactly this pass: a reading point that depends on how long the exposure has lasted.

---

## 3. The owner's proposal, read for the design as it now stands

The proposal: "doing readings at each propagation round that the perturbation reaches back to a previously visited
node", the round that produces the symptoms chosen "maybe ... by using MDL".

**What cannot be kept.** The round. Sections 1 and 2: it is not in the decided forward pass and was not a time when it
was.

**What can.** "The perturbation reaches back to a previously visited node" names a structural fact that does not
depend on rounds: the perturbation's forward cone contains a directed cycle, a feedback loop. The physiological
content of "a reading at the return" is a reading of the response *before the loop has acted back* against the
response *after it has*. For a loop that is slow compared with the rest of the network, those are two steady states:
the steady state of the network with the loop's returning edge held at rest, and the steady state of the whole
network. Section 4.2 shows this is the structure pharmacology's own tolerance models have. So the proposal's surviving
form is: **one reading per slow loop state (open, closed), not one per round.**

Two cautions, both raised by the Opus session in row 9.118 and both borne out:

- *A return is not, in general, a slow event.* Many loops in the graph are fast (autoreceptor feedback within
  seconds, product inhibition within a catalytic cycle; the timescale record bins `regulates_release` and
  `product_opposes` as fast at every threshold). Reading "before the loop closes" for a fast loop reads a state
  that exists for milliseconds and that no label observes. Only loops through a slow relation give a reading a
  label could be scored on. So the loop readings need the membership of section 2, not just the graph's cycles.
- *How often returns happen decides whether structure alone can pick the readings.* If nearly every perturbation
  re-enters a visited node within a few steps, "a reading at each return" selects nothing. That is the count of
  section 7, which this pass could not take.

**The MDL choice of a reading point** is costed in section 5.3 below; in short, a choice learned per symptom is
affordable and a choice learned per compound and symptom is not, and neither is needed at first, because a maximum
over readings and an assignment by label metadata both cost nothing.

---

## 4. Exposure-duration models in pharmacology, and which can sit on the signed graph

### 4.1 The families

Read 5 December 2026; abstracts through PubMed and Europe PMC unless a line says full text. All are in peer-reviewed
journals. Mager, Wyska and Jusko 2003 review "classic as well as contemporary" mechanism-based models; the families
below are the ones item 11 names, with the primary source for each.

| family | what carries the time dependence | source |
| --- | --- | --- |
| Indirect response (turnover) | The response has its own production `k_in` and loss `k_out`; the compound inhibits or stimulates one of them. The response lags the concentration by the response's own turnover. | Dayneka, Garg and Jusko 1993; Jusko and Ko 1994 (both already in `docs/references.bib`) |
| Tolerance by a hypothetical antagonist or moderator | A counter-acting state builds up from the concentration or from the response and opposes the effect. | Porchet, Benowitz and Sheiner 1988 (in the bibliography); Gabrielsson and Peletier 2007 and 2008 |
| Pool or precursor depletion | The effect draws on a finite pool that refills slowly; tachyphylaxis and rebound follow from the pool. | named among the seven empirical models of Gårdmark et al. 1999 ("pool model and adaptive pool model") |
| Receptor regulation | The number or the coupling of the receptor changes under sustained occupancy; the gain changes, not the input. | item 12's subject; Burt, Creese and Snyder 1977; Samaha et al. 2007; Silvestri et al. 2000 |
| Slow compartment or transduction delay | A chain of transit steps or a slowly equilibrating effect site delays the response without changing its final level. | Mager, Wyska and Jusko 2003 (review; MeSH "Signal Transduction") |
| Sensitisation | The response grows with repeated exposure; where it persists after the exposure, a latched state. | Teo, Edwards and Bhatia 2012 for the dyskinesia case ("dopamine-receptor sensitization") |
| Cumulative, irreversible | Damage integrates exposure and does not decay. | the neurotoxic accounts of section 8 |

**A finding about choosing among them.** Gårdmark, Brynne, Hammarlund-Udenaes and Karlsson 1999 fitted seven empirical
tolerance models to each other's simulated data: "The effect-time course of each and every data set could be
described well by at least 2 different empirical tolerance models", so "without additional knowledge or assumptions,
it is unlikely that reliable mechanistic information can be deduced from the mere fact that 1 (or more) of these
models can describe the data". Read for this project: **a time course does not identify the mechanism of tolerance**,
even with dense data on one compound, and the labels here have no time course at all. The mechanism has to come from
the physiology the graph holds, and the readout's job is only to read it at the right states. This is the main
reason the recommendation adds no free temporal form.

### 4.2 The slow-feedback model has three plateaux, and is linear in logarithmic coordinates

Gabrielsson and Peletier 2008 (full text read at PubMed Central) define the model: the response R has "zero-order
turnover rate k_in and ... first-order fractional turnover rate k_out", and "a separate moderator M" whose "build-up
... is k_tol · R and loss is k_tol · M" and which "acts via inhibition of k_in on the production of response",
reducing "the production of R by a factor 1/M". For the slow-moderator case they write: "Case (i) k_tol << k_out: In
this case the moderator changes slowly compared to the response. Thus for an initial period M(t) ≈ M0 ... the
response quickly rises to a level that is almost equal to R_top"; and after washout the minimum tends to "R_bottom
as k_tol → 0".

*Derivation (this pass's; checked numerically, below).* With a stimulus S on production,
`dR/dt = k_in S / M - k_out R` and `dM/dt = k_tol (R - M)`, baseline `R0 = M0 = sqrt(k_in / k_out)`. Then:

- **acute** (M still at M0): `R = R0 S`;
- **adapted** (M = R): `R = R0 sqrt(S)`;
- **withdrawal** (S back to 1, M still at its adapted value): `R = R0 / sqrt(S)`.

In logarithms, with `x = log S`, the three are `x`, `x/2` and `-x/2`. That is the linear system `r = x - m`, `m = r`
(two signed edges: response to moderator +1, moderator to response -1, loop gain 1), read with the returning edge
held at rest, at the full steady state, and with the input removed while the slow node is held. For a general loop
gain κ the three are `x`, `x / (1 + κ)` and `-κ x / (1 + κ)`. The check
(`chronic_exposure_design_2026-12-05_three_plateaux_check.py`, output beside it) integrates the nonlinear model with
`k_tol / k_out` about 1e-4 for S = 0.2, 0.5, 2 and 4 and finds each plateau within 0.5 per cent of its formula, and
the response back at baseline after washout. It is a toy with test values and reads no graph.

Three consequences:

1. The linear-response encoder is written as the steady-state linear response of metabolic control analysis, whose
   gains "take the place of elasticities" (design 5.2), and an elasticity is a logarithmic derivative. So **the
   moderator model sits on the signed graph exactly, as one slow node and two edges**, with no approximation beyond
   the one the encoder already makes.
2. **The three plateaux are steady states of sub-systems**: of the network with the slow relation frozen, of the whole
   network, and of the network with the input lowered and the slow node clamped. They are placed by *which relation
   is slow*, not by any rate. This is the pharmacological form of the fast and full nesting the October record
   derived from Tikhonov's theorem (Kokotovic, Khalil and O'Reilly 1986 and Segel and Slemrod 1989, both in the
   bibliography; the first is a book whose review status is not determined, so it is cited here only beside the
   second and beside the numerical check).
3. **The sign at the adapted node flips only in the withdrawal reading.** While the input is held, a negative loop
   reduces the response toward zero and cannot cross it (`x / (1 + κ)` has the sign of `x` for any κ > 0). So a
   reversible slow feedback predicts tolerance during exposure and a rebound of opposite sign after it. This is the
   limit stated in 0.6 and it follows from the model, not from a choice.

### 4.3 Which family sits where

| family | on the linear encoder as built | what it needs | what a steady-state reading shows |
| --- | --- | --- | --- |
| Indirect response | Yes; it is what a node already is. Inhibition or stimulation of production or loss is the sign and the target of an edge, and `k_in / k_out` is the gain. | nothing new | The final level. The lag is invisible: a steady state does not know how long it took to reach. |
| Moderator or antagonist tolerance | Yes, exactly, in logarithmic coordinates (4.2). | A slow node and its two edges per adapting quantity, and the marking "slow". | Acute, adapted and withdrawal plateaux. |
| Pool depletion | Partly. The encoder already has `depletes_substrate` and carrier edges with a conserved-moiety treatment; the timescale record notes the fast layer lacks a sum-to-zero constraint across carrier forms. | No new node; a slow marking on the pool's synthesis edges. | Acute (pool full) and depleted. The existing GCH1 reading is of this kind. |
| Receptor regulation (a gain change) | Yes in logarithmic coordinates, where amount times occupancy becomes amount plus occupancy; no in linear ones. Under 37f's saturation the two are no longer additive near the floor (a receptor that is almost fully blocked is not rescued by more receptors in the same way). | item 12's amount node and adaptive edge | As the moderator model, with the amount as the slow node. |
| Transduction delay, slow effect compartment | Not at all, and need not: a pure delay has the same steady state. | nothing | Nothing. Only a kinetic model reads a delay. |
| Sensitisation that reverses | Yes, as a positive slow loop of gain below 1 (an amplified adapted plateau). | a slow node, positive edges | Acute and amplified plateaux. |
| Sensitisation that latches (hysteresis) | **No** on a linear field, whose fixed point is unique (the contraction argument quoted in 9.157). **Yes** under 37f: a positive loop with saturation can be bistable, and the ramp pilot's planted switch shows the branch from rest ending at a fold. | 37f's encoder, and a reading that comes back down the ramp | The state after the fold persists when the exposure is lowered: persistence without any slow node. |
| Cumulative irreversible damage | **No.** An integrator without decay has no steady state under a held input. | Duration as a number: the input would be exposure times time. | Nothing at steady state. It can enter only as a magnitude (section 5.6). |

So of item 11's three named families, time-dependent pharmacodynamics in the sense of a lag adds nothing to a
steady-state reading; tolerance and reversible sensitisation models sit on the linear graph as slow loops; and the
indirect-response model with a slow compartment *is* a slow loop when the compartment feeds back, and adds nothing
when it only delays.

---

## 5. The candidate designs

Sizes used for costs, each from the record named and not re-measured: 49,834 nodes and 17 propagation channels
(`docs/records/2026-11/module_support_reduction_2026-11-07.md`, v5 graph of 5 November 2026, measured 7 November);
2,447 perturbations with a counted pair (decision 9.90, v5 label tables of 22 October 2026); 230 compound
perturbations and 42 fine constructs (`docs/records/2026-11/tardive_dyskinesia_construct_2026-11-07.md`, 7 November).
They are for arithmetic only; the graph the confirmatory run uses will differ.

### 5.1 Summary

| | design | new process in the graph | new parameters | readings per compound | separates tardive dyskinesia from parkinsonism? |
| --- | --- | --- | --- | --- | --- |
| A | No change; the limitation reported | none | 0 | N levels (item 40) | No, and says so |
| B | The owner's proposal: readings where the field returns, the reading chosen by MDL | none | a learned index (5.3) | as worded, not defined under 9.157 | Only if a return coincides with the D2 loop, which the graph does not hold |
| C | **Plateau readings**: acute, adapted, lowered, on slow adaptive states | item 12's adaptive edges, marked slow | 0 for the readings; item 12's gains | up to 3N | By the lowered reading; not under steady continued exposure |
| D | Observation-time partition at several thresholds (about 2 h, 6 weeks, 1 year) | none; a membership table per threshold | 0 | N per threshold | No (at 1 year it is the full fixed point); it separates first-dose from steady-state effects |
| E | A kinetic model: a rate per relation, read at an observation time | optional | a rate per relation or node; an observation time per label | a trajectory | In principle, if the loop and its rate are in |
| F | Hysteresis only: a second ramp back down, under 37f | none | 0 | 2N | Only where a bistable loop lies on the route |
| G | Cumulative exposure as a magnitude (a duration covariate) | none | 1 or more | N | Only by fitting it, with no mechanism |

### 5.2 Each design

**A. No change.** The registered readout, with tardive dyskinesia reported as a construct the graph cannot separate
from parkinsonism (question 10 of the tardive dyskinesia record put this as the alternative).
*Needs*: nothing. *Costs*: nothing. *Labels that test it*: none; it is the baseline every other design is compared
with. *Limits*: the head must separate two constructs that enter at the same node with the same sign, which it can do
only through other targets of the same compounds, so any separation it shows is polypharmacology and not mechanism.
It is the right fallback if item 12 finds the adaptive edges cannot be sourced.

**B. Readings at returns, chosen by MDL (the owner's proposal).** *As worded*, it needs a propagation round, which
9.157 removes and item 40 keeps out of the prediction. It could be built only on the unclamped iteration 37f (7)
keeps beside the root-finder "for readings at each propagation round", as a reading reported beside the tested
model, and it would then read the three things item 40 lists (equal rates, step size, step input). *In its
structural form* (one reading per loop, open and closed) it becomes design C when the loops are restricted to slow
ones, and it has no physiological reading when they are not (section 3).
*Needs*: the count of section 7, to know whether returns select anything. *Costs*: the learned index of 5.3.
*Labels*: none specific. *Limits*: with no adaptive process in the graph, no return is the D2 adaptation, so it
cannot answer the case that raised it.

**C. Plateau readings (recommended; section 9).** A relation is marked *slow* when it stands for an adaptive process
that takes weeks (item 12's receptor-amount edges first). Each compound is then read on up to three families of
steady states, every one computed by the solver of item 40 (4) with the same gains:

- **acute**: the ramp from rest with the slow relations held at rest. The state "before adaptation".
- **adapted**: the ramp from rest with everything active. This is the registered readout of item 40, unchanged.
- **lowered**: starting from the adapted state at full exposure, the slow nodes are clamped at their adapted values
  and the exposure is stepped back down through the same levels. The state after a dose reduction or a withdrawal,
  "before the adaptation has reversed".

*Needs*: (i) the adaptive edges, which are item 12's to source and which are a graph change of their own; (ii) a
slow marking, one flag per relation or per edge, curated and so needing two sources per row (the manual curation
rule); (iii) a rule for combining the families (5.3 and section 9). *Parameters*: none for the readings. Item 12's
relation adds one gain per propagation channel if it is learned like the others (17 on the 7 November count), or
none if it is fixed from measured magnitudes under 37g's clamp rule. *Compute*: up to three ramps per compound. The
lowered family's clamp values depend on the parameters through the adapted solve, so a gradient through a lowered
reading needs two chained implicit solves; that is a build cost to be measured, not assumed.
*Labels that test it*: section 6.4. *Limits*: (1) section 4.2's: no overshoot while the exposure is held, so
tardive dyskinesia appears in the lowered reading only. (2) It reads fully separated timescales; an adaptation
half-finished when a label was observed lies between the acute and adapted plateaux and is read as one or the
other. (3) Three families triple the states a maximum is taken over, and a maximum can only raise a logit, so every
compound with an adaptive loop gains predicted symptoms of the opposite sign from its lowered reading unless the
combination rule restrains it. (4) Under 37f the receptor's floor at -1 makes amount and occupancy non-additive
near full blockade; the readings stay well defined (they are steady states of the nonlinear map) but 4.2's formulas
no longer give their sizes. (5) Gene and allele perturbations are lifelong and take the adapted reading only.

**D. Observation-time partition.** The masked steady state of the October record, generalised by the timescale
record: for each observation time, freeze the relations that have not relaxed by then. Design C's acute reading is
the special case with one slow class and one threshold.
*Needs*: a membership table per threshold. The timescale record supplies one at relation level for the v4 relation
set, with seven of its sources read through Consensus only and marked by that record as not to be relied on in a
registered document until re-read. *Parameters*: none. *Labels*: a first-dose label against a steady-state one
(orthostatic hypotension at first doses; an effect that abates). *Limits*: at about 2 hours the straddling band is
thousands of edges, so the reading there needs a per-edge table (transcript half-lives, slow-off targets) the project
does not hold; at about 1 year it changes nothing. It answers "acute against chronic" for processes the graph has
and does nothing for tardive dyskinesia. It is a separate decision from C and is better taken after C, because C's
single cut (weeks-scale adaptation against everything else) is the one place the timescales are cleanly separated.

**E. A kinetic model.** Give each relation (or node) a rate, integrate from rest under a dosing input, and read at
the label's observation time. This is the form closest to physiology, and under the modelling rule the reason it is
not recommended has to be stated (section 9.3). *Needs*: rates, which the timescale record could source only to
orders of magnitude and which span "nearly 10 orders of magnitude" within single relations; an observation time per
label, which the medication labels do not carry (6.1); and each compound's kinetics. *Parameters*: about one per
relation and channel at the least (28 relation rows on the 7 November count), none bounded by evidence, and 37g
rules that a parameter with no bound "stays fixed". *Labels*: only labels with an onset. *Limits*: Gårdmark et
al.'s finding (4.1) applies in full: with no time courses the rates are not identifiable, and a stiff system across
ten orders of magnitude is costly to integrate and to differentiate. Where the timescales are separated its
trajectory passes through C's plateaux, so C is what E predicts at the only times that do not depend on the unknown
rates.

**F. Hysteresis only.** Under 37f, read a second ramp from full exposure back down with nothing clamped. Where the
route holds a bistable loop, the state after a fold persists on the way down, and the down-ramp reads it.
*Needs*: 37f's encoder; nothing else. *Parameters*: none. *Labels*: persistence after stopping (a negative
dechallenge in FAERS, 6.2). *Limits*: on the linear encoder it is the identity (the fixed point is unique, so the
way down retraces the way up). Under 37f it reads only loops that happen to be bistable at the fitted gains; the
ramp pilot notes that a fold whose bistable range lies between two levels is crossed without its flag. It is the one
design here that can express "often irreversible", and it is the steady-state form of the plasticity account of
section 8. It composes with C: C's lowered family with nothing clamped is F.

**G. Cumulative exposure as a magnitude.** Scale a compound's input, or a head term, by a duration.
*Needs*: a duration per label. *Parameters*: at least one. *Limits*: it has no mechanism, and on a linear field a
scaled input scales every symptom alike, so it cannot change which symptom a compound produces. It is listed because
the irreversible accounts of section 8 integrate exposure and nothing else here does; it is not recommended.

### 5.3 What an MDL choice of a reading point would cost under design section 5.5

Design section 5.5 sets the total code length as model cost plus data cost, the model cost being "number of active
support nodes and nonzero links, each at a fixed cost". The code (`minimum_description_length_selection.py`) prices a
node at the cost of naming it, `log(num_graph_nodes)`; decision 9.158 proposes about log2 N bits per member and half
of log2 of the number of training perturbations per nonzero link (proposed there, not ruled). On the sizes above
those are 15.6 bits per member and 5.6 bits per link. A reading point chosen from L alternatives is a discrete
parameter, and under the same convention (the cost of naming one of L equally likely alternatives; Rissanen 1978 for
the principle, in the bibliography) it costs log2 L bits each time one is chosen.

| what is chosen | alternatives L | choices | bits | in the head's own currency |
| --- | --- | --- | --- | --- |
| a reading family per symptom (acute, adapted, lowered) | 3 | 42 | 67 | about 12 links |
| an on-off gate for the acute and for the lowered family, per symptom | 2 | 84 | 84 | about 15 links |
| a family and a level per symptom (3 families, 10 levels) | 30 | 42 | 206 | about 37 links, or 13 members |
| a round per symptom, as built (cap 60) | 60 | 42 | 248 | about 44 links |
| a reading family per compound and symptom | 3 | 9,660 | 15,311 | about 980 members |
| a round per compound and symptom | 60 | 9,660 | 57,061 | about 3,660 members |

Three observations.

- **A choice per symptom is cheap.** At most a few hundred bits against a data cost of thousands of labels: it would
  be repaid by a few dozen labels read correctly that were read wrongly before.
- **A choice per compound and symptom cannot be repaid.** It is charged on every compound-symptom pair, labelled or
  not, at 1.6 bits for three families. A pair saves bits only if its label is a positive the other readings got
  wrong, and the most a positive can save is about its own code length, of the order of 4 bits at a base rate of 5
  per cent (an illustrative rate, not a measured one); an unlabelled pair can save about 0.07 bits. So the choice
  breaks even only if more than a third of all compound-symptom pairs were positives the default reading missed,
  which the label tables rule out (4,446 positives over all 2,447 perturbations, 9.90, against 9,660 compound-symptom
  pairs). This is the arithmetic behind the Opus session's caution in row 9.118.
- **Two ways of choosing cost nothing, because nothing is transmitted.** Item 40's hard maximum is a function of the
  model's own outputs, not a parameter: the decoder recomputes it. And a reading assigned by the label's own metadata
  (a trial's time frame, a term that says "withdrawal") is data, not model. The maximum's cost appears elsewhere, in
  the data term: it can only raise logits, so every added family makes the unlabelled pairs a little more expensive.
  That is the right place for it to be charged, and it is why the families should not all enter one maximum without
  a check (section 9.2).

One interaction to record: decision 9.158 (11) charges a module for its nonzero links. If a link were made specific
to a reading family (a module that speaks to a symptom only in the lowered state), each such link would be a
separate link under that count, so reading-specific links are already priced and need no new rule.

---

## 6. Labels a duration-aware readout could be scored on, and the bearing on the modules

### 6.1 What the project holds now

Read from the code at `8d0137fd`; no table was available to count.

- The evidence-report schema has an `onset` column. **Every medication source writes it as `None`**: FAERS
  (`faers_disproportionality.py`), ClinicalTrials.gov adverse events and outcomes, OnSIDES, SIDER, PubTator. Only the
  monogenic loaders fill it (HPO's age of onset; a phenopacket's onset in years), and that is an age, not a time
  since exposure.
- FAERS is fetched as openFDA *count* queries (`experiments/fetch_faers_disproportionality.py`: "count of
  patient.reaction.reactionmeddrapt.exact"), so no per-report field is held.
- For trials, `clinical_trial_adverse_events.py` keeps each study's adverse-event `timeFrame` string in
  `study_descriptors`; it is carried, not parsed.
- So item 11's remark stands: SIDER and OnSIDES carry no onset. The one time-typed information they do carry is in
  the *names* of some terms (6.3).

### 6.2 Candidate sources of an onset or a duration

| source | what it carries | what it would cost | known limits |
| --- | --- | --- | --- |
| ClinicalTrials.gov outcome measures | A free-text time frame per outcome, usually an assessment week. Read through the Clinical Trials connector for NCT02274558 (KINECT 3): "Baseline and Week 6", "Week 6"; the design text gives 6 weeks placebo-controlled, 42 weeks more, and "Final follow-up assessments ... 4 weeks after the last dose". | A parser for week counts on outcomes the project already fetches (`clinical_trial_outcomes.py`). | It is the time of assessment, not of onset. It dates `relieves` labels well (trial endpoints) and adverse events poorly. Post-treatment follow-up windows exist in some trials and would be the cleanest test of a lowered reading, but how many study compounds have one is not counted. |
| ClinicalTrials.gov adverse-event module | A free-text collection window per study, already kept. | A parser. | An upper bound on exposure at the event, not an onset. Useful for one split only: short trials (days) against long ones. |
| FAERS per-report fields (openFDA) | `drugstartdate`, `drugenddate`, `drugtreatmentduration` with its unit, `drugcumulativedosagenumb` ("The cumulative dose taken until the first reaction was experienced"), `actiondrug` (withdrawn, dose reduced, dose increased, not changed), `drugadditional` ("Dechallenge outcome information—whether the event abated after product use stopped or the dose was reduced"), `drugrecurreadministration` (rechallenge), `reactionoutcome`. Read from openFDA's field reference, 5 December 2026. No reaction-onset date was found among openFDA's fields. | A new fetch by report rather than by count; openFDA allows 1,000 requests a day without a key (the fetch script's docstring). | Completeness is unknown here and is the first thing to measure. Spontaneous reports; the indication confound of the tardive dyskinesia record's Q7 applies. |
| FAERS quarterly files | The raw files hold "therapy timelines (THER)" beside the demographic, reaction, outcome, compound, source and indication tables (Qing et al. 2025, methods), from which published analyses compute a time to onset and fit a Weibull shape. | A new bulk source: licence to verify, a row in `docs/data_sources.md`, disk. | Cornelius, Sauzet and Evans 2012: the shape test is "most powerful at detecting signals that occur shortly after starting treatment"; Sauzet et al. 2013: success "may depend on the reporting time accurately reflecting the true event onset time". Late reactions are the case it is weakest for. |
| A time-course class per construct, curated from the literature | Aronson and Ferner 2003 (full text read) class time-dependent reactions as "rapid, first dose, early, intermediate, late, and delayed". "Early reactions occur early in treatment then abate with continuing treatment ... to which patients develop tolerance". "Late reactions occur rarely or not at all at the beginning of treatment, but the risk increases with continued or repeated exposure. Examples include ... tardive dyskinesia with dopamine receptor antagonists. Withdrawal reactions are late reactions that occur when a drug is withdrawn or its dose is reduced after prolonged treatment." | Hand curation, two sources per row. | It is authored knowledge about symptoms, the kind decision 9.63 is wary of. Better used to *check* what the fit chooses than to tell it. |

The DoTS classes map onto the readings one to one, which is the reason for the three families: an *early* reaction
that abates is larger in the acute reading than the adapted one; a *time-independent* one is equal in both; a
*late* one needs the adapted or the lowered reading; a *withdrawal* reaction is the lowered reading by definition;
and a *delayed* reaction ("even if the drug is withdrawn before the reaction appears") is beyond all three.

### 6.3 Time-typed terms in SIDER 4.1 (counted 5 December 2026 on the raw file; not on any evidence table)

`chronic_exposure_design_2026-12-05_sider_time_typed_terms.py`, output beside it. Preferred terms whose name states
a time course, by number of SIDER compounds (flat STITCH ids; SIDER holds 1,430 compounds with any side effect):

| preferred term | SIDER compounds | of the 110 rows of `configs/centrally_acting_drugs.csv` with verdict `admitted` |
| --- | --- | --- |
| Drug withdrawal syndrome | 57 | 20 |
| Withdrawal syndrome | 46 | 17 |
| Tardive dyskinesia | 42 | 22 |
| Drug dependence | 33 | 8 |
| Dependence | 28 | 11 |
| Drug tolerance | 16 | 8 |
| Drug withdrawal syndrome neonatal | 12 | 6 |
| Drug withdrawal convulsions | 5 | 4 |
| Withdrawal hypertension | 4 | 1 |
| Rebound effect | 2 | 1 |
| Tachyphylaxis | 2 | 0 |

48 of the 110 carry at least one such term. Three cautions. The 110 are a stand-in for the study compounds, taken
from a configuration file because the evidence table was not on the container; they are **not** the 230 compound
perturbations of v5 and these are not kept-pair counts. The name pattern is this pass's own; it also caught three
terms that are not time courses of this kind (Carbohydrate tolerance decreased, Withdrawal bleed, Abnormal
withdrawal bleeding), left out above. And a withdrawal *syndrome* is not a symptom construct: to score a lowered
reading on it, the term would have to be tied to the constructs the syndrome consists of, which is a crosswalk
decision (section 10, Q6). "Drug withdrawal convulsions" is the one term that names its symptom.

### 6.4 Which labels could test which design

| test | labels | design tested | needs |
| --- | --- | --- | --- |
| A label-free sign check: with the D2 adaptive loop in, the adapted reading shows less net D2 blockade than the acute one and more D2 receptor amount; the lowered reading shows D2 signalling above rest. | none (Burt et al. 1977: "a 20 to 25% increase in striatal dopamine receptor binding" in rats; Silvestri et al. 2000: binding potential up 34 per cent in nine patients, 14 days after withdrawal) | C | item 12's edges only; it could go in the comparative checks the October record proposed |
| Tardive dyskinesia against parkinsonism for the same compounds: does the fit read them on different families? | the tardive dyskinesia construct (about 20 kept pairs, estimated 7 November on `better_v2_full_v5`) and parkinsonism (109 kept pairs, same record) | C | the per-symptom gate or the maximum; the expectation, from DoTS and from Ward and Citrome 2018 (parkinsonism "within hours to weeks ... or if dosage ... is increased", tardive dyskinesia "after at least 3 months"), is written down before the fit |
| Withdrawal terms scored on the lowered reading | 6.3's terms, once tied to constructs | C | Q6 |
| Dechallenge: did the event abate when the compound was stopped or reduced? A dose-dependent effect should; a withdrawal-type or latched one should not. | FAERS `drugadditional` and `actiondrug` | C against F | a per-report fetch; completeness measured first |
| Short against long trials for one compound and symptom | trial time frames | D, and C's acute against adapted | a time-frame parser |
| Persistence after stopping | FAERS `reactionoutcome`; trial follow-up windows | F | 37f |

None of these is available today without new parsing or a new fetch, except the first.

### 6.5 The bearing on the module-support choice

Item 11 asked how many readings per symptom each option of the module-support record could take "without the
parameter count growing". That record's options (per-node gates, named sets, attention) have been overtaken by
decision 9.158, so the question is answered for both.

- **The parameter count does not grow with the number of readings under any of them**, as long as one head reads
  every state, which item 40 (2) already requires ("At each level the head maps the whole steady state to symptom
  logits"). A module is a set of nodes and a few numbers; it reads whatever state it is shown. The count would grow
  only if a module or a link were made specific to a reading, and that growth is priced link by link (5.3).
- **Under 9.158 the bearing is on the profiles, in two places.** (i) A compound's profile columns are "the states
  behind its winning symptom logits, weighted", with a compound counting once in total. More families mean more
  distinct winning states per compound, so more columns, each with less weight. (ii) The description-length floor of
  9.158 (10), s² >= 1 - N^(-2/n), falls as the number of columns n rises: on the sizes above it is an absolute cosine
  of 0.094 at n = 2,447, 0.066 at twice that and 0.054 at three times. A compound's acute, adapted and lowered states
  are strongly correlated (they differ only where a slow node reaches), which is the case the row already records as
  open ("the derivation treats the profile's entries as independent, which they are not"; 9.161 (g) on its
  correction). So adding families makes that correction matter more: without it, three correlated columns per
  compound would lower the floor as if they were three independent observations.
- **A consequence that helps.** Under 9.158 (8) a node that falls when its neighbour rises counts as similar. The
  receptor-amount node of an adaptive loop moves opposite to the receptor's signalling in the adapted reading and is
  what drives it in the lowered one, so the loop's nodes would co-activate across families and be grown into one
  module, which is the unit one would want a "D2 adaptation" module to be.
- The owner's requirement of 7 November that the count not grow is therefore met by C, D and F at zero, by B's
  per-symptom form at tens to hundreds of bits, and broken only by a per-pair choice.

---

## 7. The count item 11 asks for: what it would be and what it would decide

Not measured: no built graph exists on this container, and a count on an earlier graph would be history, not
evidence about the current one (decision 9.82). The measurement, for the session that has the v5 rebuild:

**Inputs.** The graph the encoder actually propagates on: the built edges plus the relations the encoder derives at
load time (`depletes_substrate`, `product_opposes`, `cosubstrate_of`, `coproduct_of`), with currency metabolites as
sinks, as the encoder treats them; and each perturbation's seed nodes from the evidence table. Reported with the
graph directory and the date.

**Counts.**

1. *Structure, once for the graph.* The strongly connected components of the directed graph: how many nodes lie in a
   component of more than one node, and the size of the largest. A field can return to a visited node only inside
   such a component.
2. *Per perturbation.* With d(v) the breadth-first distance of node v from the seed set: (a) whether the forward
   cone meets a non-trivial component at all; (b) the first round r1 at which an edge leads from the frontier to a
   node already reached, split into a **true return** (the target is an ancestor: a directed cycle closes) and a
   **reconvergence** (the target was reached by a shorter path that does not pass through the source: two routes of
   different length meeting, with no feedback); (c) from r1 until the cone stops growing, the share of rounds with
   at least one true return, and the number of distinct cycles closed.
3. *By relation and by sign.* For each true return, the relations on the cycle and the product of its edge signs.
   Item 40 (7) and 37f already owe "the positive-feedback cycle count on the v5 rebuild" before the build; this is
   the same computation, kept per perturbation. With the timescale record's bins, how many closed cycles pass
   through a relation that is slow or straddling at about 6 weeks.

**What it would decide.**

- If nearly every compound has a true return within about three rounds and at nearly every round after (what the
  Opus session expected: "a reading at each return is a reading at almost every round"), then returns select
  nothing, and design B has no structural form short of C. That is the expected outcome, because the metabolic layer
  alone puts a negative two-cycle (`substrate_of` with the derived `depletes_substrate`) at every reaction that has a
  substrate which is neither a currency metabolite nor a carrier.
- If true returns are few and specific per compound, B's structural form is viable as worded, and the returns
  themselves would list where a slow state could be placed.
- Whatever the first two show, count 3 is the useful one: **the number of negative cycles through a slow relation on
  each compound's route is the number of plateau families that compound can have** under design C. On the graph as
  it stands that number may be zero or near it for the receptor targets: the review of 14 October 2026 found "no
  closed adaptation loop **for any psychiatric receptor**" (`docs/records/2026-10/missing_physiology_review.md`,
  measured that day on `graph_full_neuronal`, an earlier graph, so history and not a statement about v5; it also
  found 94 of 116 GRK and arrestin edges into receptor genes signed as activating, a sign defect that would make
  any such cycle positive where physiology has it negative). Measured after item 12's edges are added, the count
  says how many compounds design C changes at all.
- The reconvergence count bears on something else: where two routes of different length and opposite sign meet, the
  response at the meeting node is a difference, which is where 9.157 (f)'s exact zeros come from.

---

## 8. The accounts of tardive dyskinesia, and the extracellular clearance timescale

### 8.1 Which accounts the literature holds

Item 11's known limit: "The DRD2 supersensitivity account of tardive dyskinesia is the held mechanism, not the only
one proposed, and the pass should say which accounts the literature holds before a design is chosen for one of
them." Read 5 December 2026. Every review read says the mechanism is not established: "the pathophysiology is only
partially understood" (Teo, Edwards and Bhatia 2012); "the pathophysiology of which is currently unknown" (Stegmayer,
Walther and van Harten 2018); "All these hypotheses have data both for and against them" (Casey 2000); "The above
hypotheses are not mutually exclusive and all may contribute" (Takeuchi, Mori and Tsutsumi 2022, full text).

| account | what it says | what a model needs to hold it | sources |
| --- | --- | --- | --- |
| 1. D2 receptor supersensitivity | Chronic blockade raises the number and the sensitivity of striatal D2 receptors. "the most widely accepted explanation" (Takeuchi 2022). Measured: "a 20 to 25% increase in striatal dopamine receptor binding" in rats (Burt et al. 1977); binding potential up 34 per cent in nine patients 14 days after withdrawal, the patient with the largest rise (98 per cent) developing "severe and persistent TD" (Silvestri et al. 2000); "20-40% increases in D2 receptor number and 100-160% increases in the proportion of D2 receptors in the high-affinity state" in rats during ongoing treatment (Samaha et al. 2007). | A slow adaptive state at the receptor (item 12) and a reading after it has adapted. | Takeuchi 2022; Stegmayer 2018; Kulkarni and Naidu 2003; Casey 2000; Ward and Citrome 2018 |
| 2. GABA insufficiency | Long-term treatment damages striatal GABAergic neurons; Takeuchi 2022's figure names the parvalbumin fast-spiking interneurons. "human studies using GABA agonists to treat TD have shown minimal effects" (same). | Cell loss: a state that integrates exposure and does not reverse. No steady-state reading holds it. | Takeuchi 2022; Casey 2000 ("GABA insufficiency"); Kulkarni and Naidu 2003 ("dysfunctions of striatonigral GABAergic neurons") |
| 3. Oxidative stress, neurotoxicity | Blockade is answered by "upregulating dopamine synthesis and metabolism", whose by-products "include hydrogen peroxide and oxygen free radicals"; lipid peroxidation and membrane damage follow (Takeuchi 2022). | Two parts. The first (blockade raises dopamine turnover, turnover raises oxidant production) is a route through relations the graph already has (`produces_oxidant`, `oxidatively_modifies`, the redox pools) and needs no duration. The second (damage accumulates) is irreversible, as for account 2. | Takeuchi 2022; Stegmayer 2018 ("supersensitivity of the dopamine receptors and oxidative stress"); Kulkarni and Naidu 2003 |
| 4. Maladaptive synaptic plasticity | "dopamine-receptor sensitization and altered function of the N-methyl-D-aspartate receptor produces maladaptive synaptic plasticity, which allows the encoding of abnormal motor programs" (Teo et al. 2012). | A state that latches: a bistable loop, which a linear field cannot hold and 37f's can (design F). | Teo, Edwards and Bhatia 2012 |
| 5. Dopamine and acetylcholine imbalance | "disturbed balance between dopamine and cholinergic systems" (Kulkarni and Naidu 2003). Clinically, anticholinergics relieve parkinsonism and "can make TD worse" (Ward and Citrome 2018); Takeuchi 2022 reports that in animals their chronic use "may increase dopamine D2 receptor sensitivity". | Nothing temporal: muscarinic antagonism with opposite signs on the two constructs. A discriminator the present graph can carry, if the compounds and the cholinergic route are in it. | Kulkarni and Naidu 2003; Ward and Citrome 2018; Takeuchi 2022 |
| 6. Excitotoxicity | Named among the "neurochemical hypotheses". | As account 2. | Kulkarni and Naidu 2003 |
| 7. The illness itself and inherited susceptibility | Dyskinesia in patients never treated (odds ratio 3.59 against healthy controls, in the meta-analysis Takeuchi 2022 cites); polymorphisms of DRD2 and DRD3 "have been associated with TD susceptibility in some studies", and polymorphisms of the VMAT2 gene "are reported to be associated with TD". | Not a mechanism of the compound: confounding by indication, and a susceptibility the model does not hold. | Takeuchi 2022 |

Casey 2000 is in a journal supplement and Takeuchi 2022 says it belongs to one; whether those articles were refereed
is not stated where they were read, so neither is cited alone above (the rule of 2 December 2026).

### 8.2 What the accounts ask of a design

**The clinical facts any account has to fit**, all from sources read in full text or abstract on 5 December 2026:

- Onset: parkinsonism "within hours to weeks of initiation ... or if dosage of the antipsychotic is increased";
  tardive dyskinesia "typically appearing after at least 3 months" (Ward and Citrome 2018).
- Dose changes run opposite ways: "increasing the dose of antipsychotics often results in initial improvement of TD
  symptoms, but the effect is only temporary", and patients "may experience a temporary worsening of TD symptoms
  (withdrawal-emergent dyskinesia) immediately following dose reduction, caused by increased dopamine stimulation
  resulting from a decrease in dopamine blockade" (Takeuchi 2022).
- Persistence: "this hypothesis cannot explain why TD is often irreversible, even when antipsychotics are stopped";
  after discontinuation "a complete resolution ... was achieved in 13% of 108 patients" (Takeuchi 2022).
- Sustained, not peak, exposure: in rats 8 weeks of haloperidol by minipump gave high vacuous chewing movements in
  43 per cent, the same daily doses by injection (peaks of 89 to 94 per cent occupancy, troughs of 0 to 17) in 8 per
  cent; "D2 occupancy levels ... must be high and sustained through the day" (Turrone et al. 2003; the same for
  olanzapine, Turrone et al. 2005). An animal model, and of the movement, not of the human disorder.
- Supersensitivity is not only a withdrawal phenomenon: "during ongoing treatment" haloperidol and olanzapine
  "progressively lose their efficacy" in rats "despite high levels of dopamine D2 receptor occupancy", reversibly
  "by an additional increase in antipsychotic dose" (Samaha et al. 2007).

**What follows for the designs.**

- Account 1 with the dose facts is what design C's lowered reading expresses: after adaptation, less blockade means
  D2 signalling above rest, the opposite sign from the acute reading at the same node. That gives the head what the
  tardive dyskinesia record said it lacks, a difference between the two constructs that comes from propagation.
- Turrone's finding says what drives the slow state: occupancy sustained over the day. In the model that is the
  steady state under the held input, which is how the encoder already enters a compound, so the adapted reading
  needs no dosing schedule. It also says an intermittently dosed compound adapts less, which the model cannot
  express; that is a stated limit.
- Samaha's finding marks the limit of 0.6. A linear loop can bring the blocked receptor back to rest but not past
  it. An illustrative size, **not a proposed value**: at the minipump occupancies of Turrone et al. 2003 (70 to 88
  per cent) the free fraction falls by 1.2 to 2.1 natural-log units; a 20 to 40 per cent rise in number restores
  0.18 to 0.34 of them (9 to 28 per cent of the blockade), and the shift to the high-affinity state another 0.69 to
  0.96, together 41 to 107 per cent. So number alone is a small part of the adaptation, and number with affinity
  state is about enough to cancel the blockade, which is what "treatment failure" is. (Both studies are in rats and
  from one laboratory but are different experiments, and reading the free fraction as the signalling deviation
  ignores dopamine's own rise, so the comparison is method-dependent in the sense of the uniform-method rule.) Item
  12 should therefore not source receptor *number* alone. And as the encoder is built, gains are bounded at 0.9, so a
  two-edge loop has gain at most 0.81 and can cancel at most 45 per cent; 37f removes that bound.
- Accounts 2, 3 (second part), 4 and 6 are why tardive dyskinesia persists, and no reversible slow state gives
  persistence. Account 4 can be held by design F under 37f. Accounts 2, 3 and 6 need an accumulated exposure, which
  only design G or a kinetic model holds. The recommendation leaves them as a stated limit.
- Accounts 3 (first part) and 5 need no duration at all and may already separate the two constructs: a route from
  D2 blockade to oxidant production, and opposite signs under muscarinic antagonism. Whether v5 holds those routes
  is a measurement for the session with the graph. They are worth taking before any readout change, because they
  cost nothing.
- Three of the kept inducers have no DRD2 entry (doxepin, fluoxetine, venlafaxine; the tardive dyskinesia record,
  v5, 7 November). Takeuchi 2022: for "tricyclic antidepressants, selective serotonin reuptake inhibitors or
  lithium ... the evidence for a causal relationship ... is weak, and a plausible mechanism ... is not known", and
  many such patients "also have past exposure to antipsychotics". So no design should be judged by whether it
  explains those three.

**The second case, gabapentin and pregabalin (decision 9.69).** Hendrich et al. 2008: the compound "inhibits calcium
currents ... only when applied chronically, but not acutely". That is not an adaptation to feedback; it is a slow
*forward* process (the trafficking of the channel subunit). If the graph carries the trafficking edge, the registered
steady state already reads the chronic effect, and what is missing is the acute reading in which it is absent:
design C's acute family, with the trafficking relation marked slow. So the two cases that raised item 11 ask for
different readings: tardive dyskinesia for the lowered one, gabapentin for the acute one.

### 8.3 The extracellular-clearance timescale

What row 9.118 and item 11 add: at the registered steady-state readout the extracellular pools take weight 0 from
neuronal currents; "before clearance acts (time constants of about 1 to 4 s for K+) they behave as a closed space",
where the kept K+ weight is -0.17 to -0.22 per µA/cm² (`docs/membrane_potential_constants.md`, the ruling of
7 November 2026; clearance constants 0.9 and 4.2 s from Ransom, Ransom and Sontheimer 2000, adult rat optic nerve).
The section states the gap: "no transient is carried".

How each design carries it:

- It is the mirror image of the adaptive case. Adaptation is a process *slower* than the network, read by freezing it
  for an acute reading. Clearance is a process slower than the membrane (milliseconds) but *faster than everything
  else* (seconds), and a pre-clearance reading freezes it the same way: the extracellular pools take their
  closed-space weights and the clearance relations are held at rest. So **the device of designs C and D covers it
  with a third class in the membership table** (membrane and channel relations; then clearance; then the rest; then
  adaptation), and a design with any other device (rounds, or a single learned reading point) does not.
- But a pre-clearance steady state is not what a seizure or a spreading depolarisation is. Those are runaway
  transients. The source already in the bibliography says what the closed space does: "A closed neuron system with
  functioning pumps but without ion regulation by glial cells or the vascular system is generally bistable" (Hübel
  and Dahlem 2014, read in full on 4 November 2026 for decision 9.112). In this project's terms that is a fold: under
  37f, a ramp solved on the closed-space sub-system could end at a fold and jump, and item 40 already keeps and
  flags such jumps. That is a conjecture about a reading nobody has built, to be tried on a planted network first.
- No label is observed on a clock of seconds, so nothing can score a pre-clearance reading by its timing; a seizure
  label would be read through the fold flag or not at all. For that reason the recommendation records the clearance
  class in the membership table and does not build a pre-clearance reading now.
- What the clearance timescale does rule out is treating the acute reading as "everything fast": even the acute
  family assumes clearance has acted. Each family should say which classes it takes as relaxed.

---

## 9. Recommendation

For the owner to rule on; nothing here is decided.

### 9.1 What is recommended

**Design C, plateau readings, in stages, with design A as the fallback and design F kept for after 37f.**

1. **Before any build: take the count of section 7** on the v5 rebuild, together with the positive-feedback cycle
   count item 40 (7) already owes, and check on the same graph whether the two duration-free routes of 8.2 exist
   (D2 blockade to oxidant production; muscarinic antagonism to the two constructs).
2. **With item 12: the adaptive edges, marked slow.** The readings need a process to read. Which receptors, from
   what measurements and with what sign is item 12's pass; this pass asks of it only that it source the adaptation
   as a whole (number and coupling), since number alone is a small share (8.2), and that each slow marking has two
   sources.
3. **A label-free check first** (6.4, first row): acute against adapted against lowered at the D2 node, signs
   compared with Burt 1977, Silvestri 2000 and the withdrawal-emergent dyskinesia of 8.2. If the signs come out
   wrong, the loop's own signs are wrong and nothing further is read.
4. **A planted test before the build, as item 40 (7) required for the ramp**: one slow negative loop and one bistable
   switch, checking that the three families behave as written, that the lowered reading's sign flip survives 37f's
   floor and headroom, and what the chained implicit solve costs.
5. **Combining the families** (each an amendment of item 40, since it changes what the prediction is read over):
   - the **acute** family joins item 40's maximum. It is a state the system does pass through as the exposure rises,
     earlier than the adapted one, so it fits the readout as ruled ("the steady states a perturbation passes
     through"), and for a compound with no slow relation on its route it is identical to the adapted family and
     costs one comparison;
   - the **lowered** family is at first *reported beside* the prediction and scored on the labels of 6.4, as 9.138's
     search became a robustness reading. It is a state "only another history reaches", which item 40 (5) registers
     as left out, and it flips signs at every adapted receptor, so putting it into the maximum untested would add
     opposite-sign symptoms to every adapting compound;
   - if the owner then wants it in the prediction, the costed way is a **gate per symptom** on whether the lowered
     family is read (at most 84 bits for both gates on 42 constructs, 5.3), with the expectation written down first
     (tardive dyskinesia and the withdrawal terms open it; parkinsonism does not), so that what the fit chooses is a
     test and not only a fit. A reading point chosen per compound and symptom is not recommended at any stage.
6. **Not now**: the 2-hour partition (design D), whose band is too wide for the tables the project holds; a
   pre-clearance reading (8.3); and any time axis (design E).

### 9.2 What the recommendation rests on

- **Registered statements of the project itself**: item 40's "Rest and the steady state are the only points of a
  trajectory that do not depend on timing", and its two registered limitations, which are exactly the acute/adapted
  and the history gaps.
- **One full-text source for the structure**: Gabrielsson and Peletier 2008's slow-moderator case, whose plateaux
  are the three families; the derivation of 4.2 and its numerical check on a toy.
- **One source for not fitting a temporal form**: Gårdmark et al. 1999, that tolerance models are interchangeable on
  time-course data (abstract only).
- **The clinical dose facts of 8.2** for the lowered reading (Takeuchi 2022 in full text, with Ward and Citrome 2018
  and Aronson and Ferner 2003 beside it), and the two rat experiments for what drives the slow state.
- **Arithmetic under design section 5.5** for the reading-point costs.

It rests on **no measurement on any graph**. Whether it changes any prediction depends on counts not yet taken:
how many compounds have a slow loop on their route once item 12's edges are in, and whether the lowered reading
separates the two constructs when fitted.

### 9.3 The justification the modelling rule asks for

The version closest to physiology is design E: physiology has rates and labels have dates. It is not recommended,
and the reasons are about evidence and not about numerical convenience: (i) the rates are not sourced beyond orders
of magnitude and vary by ten orders within one relation (the timescale record); (ii) no medication label the project
holds carries an observation time (6.1); (iii) even with a full time course the mechanism of tolerance is not
identifiable from it (Gårdmark et al. 1999); (iv) a rate with no bound from evidence would, under 37g, stay fixed, so
it could not be learned either. Design C is not an approximation chosen instead of E; it is the set of E's
predictions that do not depend on the unknown rates, valid where the slow process is much slower than the rest.
**Where that separation fails, C is wrong and says nothing about by how much**: a receptor adaptation that takes
weeks is mid-course at a 6 to 8 week trial endpoint, so the trial's `relieves` labels are observed between the acute
and adapted plateaux. That limit should be recorded with the decision if C is ruled in.

### 9.4 Known limits of the recommendation, in one place

1. No overshoot under held exposure: tardive dyskinesia under stable continued treatment is not produced (4.2, 8.2).
2. No persistence: "often irreversible" is not expressed without design F or an accumulated exposure (8.1).
3. Partial adaptation is read as one plateau or the other (9.3).
4. Intermittent dosing is not distinguished from continuous (8.2).
5. It does nothing until item 12's edges exist, and the earlier review found the existing desensitisation edges
   mostly mis-signed on an earlier graph (section 7).
6. No label the project holds today can score the lowered reading without new parsing, a new fetch or a crosswalk
   decision (6.4).
7. Under 9.158 it adds correlated profile columns, which makes the open correction of 9.158 (10) matter more (6.5).
8. The tardive dyskinesia mechanism itself is not established (8.1); a design that separates the two constructs by
   the supersensitivity account is a test of that account's sufficiency in this model, not a confirmation of it.

---

## 10. Questions for the owner

Each is its own decision (related decisions are decided one by one); none is ruled here.

- **Q1.** The direction: plateau readings (C), or another of A to G.
- **Q2.** Whether the acute family joins item 40's maximum (an amendment of item 40).
- **Q3.** Whether the lowered family enters the prediction, is reported beside it, or is gated per symptom.
- **Q4.** What is marked slow: item 12's adaptive relation alone (recommended), or also other weeks-scale processes
  such as the trafficking of the gabapentin case; and, separately, whether the 2-hour partition is pursued at all.
- **Q5.** Whether the fully withdrawn state (exposure zero, slow states still adapted) is "rest" under the ruling of
  30 November 2026 and so not read, or a state above rest. It is not the rest state: it differs from it wherever a
  slow node reaches.
- **Q6.** Whether withdrawal terms (6.3) are tied to symptom constructs so that a lowered reading can be scored on
  them, and by what rule.
- **Q7.** Whether to add label timing: a parser for trial time frames, and a per-report FAERS fetch for treatment
  duration and dechallenge fields, completeness measured first.
- **Q8.** Whether the irreversible accounts of tardive dyskinesia are accepted as a stated limit, or design F is
  taken up once 37f is built.
- **Q9.** That the count of section 7 is taken on the v5 rebuild, with the cycle count already owed.

---

## 11. Sources, how each was read, refusals

**Model.** Fable (`claude-fable-5-2`) for every reading and interpretation; no fallback.

**Routes.** Abstracts and bibliographic fields through the PubMed connector, each confirmed against its Europe PMC
core record, read with `experiments/read_public_page.py` at no more than one request a second and saved. Full texts:
Takeuchi 2022 through the PubMed connector's full-text tool, with the XML also saved from Europe PMC; Aronson and
Ferner 2003 and Gabrielsson and Peletier 2008 at `pmc.ncbi.nlm.nih.gov` with the reader (robots allowed); Qing et al.
2025 as Europe PMC XML, methods only. openFDA's field reference with the reader (the host serves no robots file).
One trial record through the Clinical Trials connector.

**Peer review** (the rule of 27 October 2026). No preprint was read. Every paper is in a peer-reviewed journal. Two
are supplement articles whose refereeing is not stated where read (Casey 2000; Takeuchi 2022) and are never cited
alone here. The openFDA field reference and the trial registry record are provider documentation, not literature.
Earlier records cited are named with their standing.

**Refusals and failures.**

- `clinicaltrials.gov/api/v2/studies/NCT02274558` was refused by the site's robots file for the reader. Respected.
  Second source: the Clinical Trials connector, which answered.
- Europe PMC's `fullTextXML` service answered HTTP 500 for PMC274067 and PMC2751452, three and two times, which the
  reader classes as transient and not a refusal. Both articles were read at PubMed Central itself, the archive of
  record, not a mirror of the failed page. The PubMed connector's full-text tool returned no text for PMC274067.
- No permission request was raised, so none was withdrawn. No licence question arose: no data source was added.
  openFDA's licence is not re-verified here and would have to be if Q7 leads to a new fetch.

**Text addressed to an AI assistant.** The PubMed connector's results carry a notice addressed to the assistant
requiring that PubMed be named as the source and that each article's DOI be given as a link. It is reported here
as the reading rules ask. This record names PubMed as its route and gives every DOI, which the bibliography
convention requires in any case. No page read carried such text.

**Not done.** No count on any graph (none exists here). No count of FAERS field completeness. The seven
Consensus-only sources of the timescale record were not re-read. Item 12's question (which receptors adapt, by how
much) was not taken up beyond the D2 numbers of 8.1. Mager, Wyska and Jusko 2003, Gårdmark et al. 1999 and Gabrielsson
and Peletier 2007 were read as abstracts only, so the per-family equations of 4.1 other than the moderator model's
are from their abstracts and from the entries already in the bibliography, not from full texts.

| source | identifier | read as | saved copy |
| --- | --- | --- | --- |
| Teo, Edwards, Bhatia 2012 | PMID 22865512 | abstract | `728e6991dd173083.txt` |
| Takeuchi, Mori, Tsutsumi 2022 | PMID 36312846, PMC9597038 | full text | `e92e5bb64a1d5acc.txt`, `c0732a70b2c8022e.txt` |
| Stegmayer, Walther, van Harten 2018 | PMID 29427000 | abstract | `4bacf8485288200c.txt` |
| Ward, Citrome 2018 | PMID 30027457, PMC6283785 | abstract | `08add67d839605db.txt` |
| Kulkarni, Naidu 2003 | PMID 12669107 | abstract | `f49a34131692b896.txt` |
| Casey 2000 | PMID 10739324 | abstract | `4cf98c3cc6d84d97.txt` |
| Aronson, Ferner 2003 | PMID 14630763, PMC274067 | full text | `52660056605b4c36.txt`, `021dd3b2e9344e6b.html` |
| Mager, Wyska, Jusko 2003 | PMID 12695336 | abstract | `3299c0b70230e532.txt` |
| Gårdmark et al. 1999 | PMID 10092960 | abstract | `f508ccdf547968aa.txt` |
| Gabrielsson, Peletier 2008 | PMID 18446507, PMC2751452 | full text | `589996a061042aa5.txt`, `cc654d2c71dc8132.html` |
| Gabrielsson, Peletier 2007 | PMID 17689227 | abstract | `64f9accb701d7d37.txt` |
| Samaha et al. 2007 | PMID 17360921 | abstract | `9fbab53a70d6cf78.txt` |
| Turrone et al. 2003 | PMID 12838271 | abstract | `5c05b9f179160879.txt` |
| Turrone et al. 2005 | PMID 15705357 | abstract | `12b9aaeb8710c386.txt` |
| Silvestri et al. 2000 | PMID 11057521 | abstract | `5a109e634f795298.txt` |
| Burt, Creese, Snyder 1977 (held) | PMID 847477 | abstract | `6cb7f011081e4c6d.txt` |
| Cornelius, Sauzet, Evans 2012 | PMID 22702641 | abstract | `09ceddfa8679c24b.txt` |
| Sauzet et al. 2013 | PMID 23673816 | abstract | `49e860da75b47517.txt` |
| Qing et al. 2025 | PMID 39985106, PMC11846250 | full text, methods | `b7fab18cf558e87d.txt`, `43f3421db0aee513.txt` |
| openFDA drug/event field reference | `open.fda.gov/fields/drugevent.yaml` | whole file | `996b436e63a25bb4.txt`, `1d44ca634861b936.html` |
| ClinicalTrials.gov NCT02274558 | Clinical Trials connector | record | not saved (connector result; quoted in 6.2) |

Saved copies are in `data/raw/public_pages/chronic_exposure_2026-12-05/` of the main checkout, each with a `.json`
beside it holding its address, time and SHA-256.

---

## 12. Bibliography entries proposed (not applied; `docs/references.bib` is unchanged)

Fields were read from each paper's PubMed record and agree with Europe PMC (5 December 2026). None of these DOIs
is in `docs/references.bib` today. Already held and cited above: `burt1977antischizophrenic`,
`hendrich2008pharmacological`, `dayneka1993comparison`, `jusko1994physiologic`, `porchet1988pharmacodynamic`,
`kokotovic1986singular`, `segel1989quasi`, `rissanen1978modeling`, `ransom2000activity`, `hubel2014dynamics`.

```bibtex
@article{teo2012tardive,
  author  = {Teo, James T. and Edwards, Mark J. and Bhatia, Kailash},
  title   = {Tardive dyskinesia is caused by maladaptive synaptic plasticity: a hypothesis},
  journal = {Movement Disorders},
  year    = {2012},
  volume  = {27},
  number  = {10},
  pages   = {1205--1215},
  doi     = {10.1002/mds.25107},
  pmid    = {22865512},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Review; peer-reviewed journal. Decision 9.118, docs/records/2026-12/chronic_exposure_design_2026-12-05.md section 8: "the pathophysiology is only partially understood"; "dopamine-receptor sensitization and altered function of the N-methyl-D-aspartate receptor produces maladaptive synaptic plasticity, which allows the encoding of abnormal motor programs".}
}

@article{takeuchi2022pathophysiology,
  author  = {Takeuchi, Hiroyoshi and Mori, Yasuhiro and Tsutsumi, Yuichiro},
  title   = {Pathophysiology, prognosis and treatment of tardive dyskinesia},
  journal = {Therapeutic Advances in Psychopharmacology},
  year    = {2022},
  volume  = {12},
  pages   = {20451253221117313},
  doi     = {10.1177/20451253221117313},
  pmid    = {36312846},
  pmcid   = {PMC9597038},
  note    = {FULL TEXT read on Fable through the PubMed connector's full-text tool on 5 December 2026; open access (Europe {PMC} isOpenAccess Y); fields confirmed against Europe {PMC}. The article says it belongs to a supplement and its refereeing is not stated where read, so it is never cited alone (the rule of 2 December 2026). Decision 9.118, the same record, section 8: three hypotheses (dopamine hypersensitivity, "the most widely accepted explanation"; GABA; reactive oxygen species), "not mutually exclusive"; "increasing the dose of antipsychotics often results in initial improvement of TD symptoms, but the effect is only temporary"; "this hypothesis cannot explain why TD is often irreversible, even when antipsychotics are stopped"; withdrawal-emergent dyskinesia "immediately following dose reduction".}
}

@article{stegmayer2018tardive,
  author  = {Stegmayer, Katharina and Walther, Sebastian and van Harten, Peter},
  title   = {Tardive dyskinesia associated with atypical antipsychotics: prevalence, mechanisms and management strategies},
  journal = {CNS Drugs},
  year    = {2018},
  volume  = {32},
  number  = {2},
  pages   = {135--147},
  doi     = {10.1007/s40263-018-0494-8},
  pmid    = {29427000},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Review; peer-reviewed journal. Decision 9.118, the same record, section 8: "the pathophysiology of which is currently unknown"; "Theories about the etiology of TD include supersensitivity of the dopamine receptors and oxidative stress, but other neurotransmitters and factors are probably involved"; risk factors include "the duration of antipsychotic use".}
}

@article{ward2018antipsychotic,
  author  = {Ward, Kristen M. and Citrome, Leslie},
  title   = {Antipsychotic-related movement disorders: drug-induced parkinsonism vs. tardive dyskinesia---key differences in pathophysiology and clinical management},
  journal = {Neurology and Therapy},
  year    = {2018},
  volume  = {7},
  number  = {2},
  pages   = {233--248},
  doi     = {10.1007/s40120-018-0105-0},
  pmid    = {30027457},
  pmcid   = {PMC6283785},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026 (open access, Europe {PMC} isOpenAccess Y; the full text was not read); fields confirmed against Europe {PMC}. Review; peer-reviewed journal. Decision 9.118, the same record, sections 6 and 8: drug-induced parkinsonism "within hours to weeks of initiation ... or if dosage of the antipsychotic is increased"; "TD onset is delayed, typically appearing after at least 3 months"; "anticholinergic medications can make TD worse".}
}

@article{kulkarni2003pathophysiology,
  author  = {Kulkarni, Shrinivas K. and Naidu, Pattipati S.},
  title   = {Pathophysiology and drug therapy of tardive dyskinesia: current concepts and future perspectives},
  journal = {Drugs of Today},
  year    = {2003},
  volume  = {39},
  number  = {1},
  pages   = {19--49},
  doi     = {10.1358/dot.2003.39.1.799430},
  pmid    = {12669107},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Review. Decision 9.118, the same record, section 8: hypotheses "include dopaminergic hypersensitivity, disturbed balance between dopamine and cholinergic systems, dysfunctions of striatonigral GABAergic neurons and excitotoxicity"; "the role of oxidative stress and structural abnormality".}
}

@article{casey2000tardive,
  author  = {Casey, D. E.},
  title   = {Tardive dyskinesia: pathophysiology and animal models},
  journal = {The Journal of Clinical Psychiatry},
  year    = {2000},
  volume  = {61 Suppl 4},
  pages   = {5--9},
  pmid    = {10739324},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}; no DOI in either record. A journal supplement whose refereeing is not stated where read, so it is never cited alone (the rule of 2 December 2026). Decision 9.118, the same record, section 8: "dopamine receptor hypersensitivity, GABA insufficiency, and/or structural abnormalities. All these hypotheses have data both for and against them."}
}

@article{aronson2003joining,
  author  = {Aronson, J. K. and Ferner, R. E.},
  title   = {Joining the {DoTS}: new approach to classifying adverse drug reactions},
  journal = {BMJ},
  year    = {2003},
  volume  = {327},
  number  = {7425},
  pages   = {1222--1225},
  doi     = {10.1136/bmj.327.7425.1222},
  pmid    = {14630763},
  pmcid   = {PMC274067},
  note    = {FULL TEXT read on Fable at PubMed Central (pmc.ncbi.nlm.nih.gov/articles/PMC274067/) on 5 December 2026; fields confirmed against Europe {PMC}. Decision 9.118, the same record, section 6: time-dependent reactions are "rapid, first dose, early, intermediate, late, and delayed"; "Late reactions occur rarely or not at all at the beginning of treatment, but the risk increases with continued or repeated exposure. Examples include many of the adverse effects of corticosteroids and tardive dyskinesia with dopamine receptor antagonists. Withdrawal reactions are late reactions that occur when a drug is withdrawn or its dose is reduced after prolonged treatment."}
}

@article{mager2003diversity,
  author  = {Mager, Donald E. and Wyska, Elzbieta and Jusko, William J.},
  title   = {Diversity of mechanism-based pharmacodynamic models},
  journal = {Drug Metabolism and Disposition},
  year    = {2003},
  volume  = {31},
  number  = {5},
  pages   = {510--518},
  doi     = {10.1124/dmd.31.5.510},
  pmid    = {12695336},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Review; the abstract names no model, so it is cited only for the existence of the families, beside their primary sources. Decision 9.118, the same record, section 4.}
}

@article{gardmark1999interchangeability,
  author  = {G{\aa}rdmark, M. and Brynne, L. and Hammarlund-Udenaes, M. and Karlsson, M. O.},
  title   = {Interchangeability and predictive performance of empirical tolerance models},
  journal = {Clinical Pharmacokinetics},
  year    = {1999},
  volume  = {36},
  number  = {2},
  pages   = {145--167},
  doi     = {10.2165/00003088-199936020-00005},
  pmid    = {10092960},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Decision 9.118, the same record, section 4.1: seven empirical tolerance models; "The effect-time course of each and every data set could be described well by at least 2 different empirical tolerance models"; "without additional knowledge or assumptions, it is unlikely that reliable mechanistic information can be deduced from the mere fact that 1 (or more) of these models can describe the data".}
}

@article{gabrielsson2008flexible,
  author  = {Gabrielsson, Johan and Peletier, Lambertus A.},
  title   = {A flexible nonlinear feedback system that captures diverse patterns of adaptation and rebound},
  journal = {The AAPS Journal},
  year    = {2008},
  volume  = {10},
  number  = {1},
  pages   = {70--83},
  doi     = {10.1208/s12248-008-9007-x},
  pmid    = {18446507},
  pmcid   = {PMC2751452},
  note    = {FULL TEXT read on Fable at PubMed Central (pmc.ncbi.nlm.nih.gov/articles/PMC2751452/) on 5 December 2026; fields confirmed against Europe {PMC}. Decision 9.118, the same record, section 4.2: the moderator model ("The build-up of the moderator is k tol · R and loss is k tol · M"; it reduces "the production of R by a factor 1/M") and its slow case, "Case (i) k tol << k out: In this case the moderator changes slowly compared to the response. Thus for an initial period M(t) ≈ M0", the response rising "to a level that is almost equal to R top". The plateau formulas in the record are the pass's derivation, checked numerically, not the paper's text.}
}

@article{gabrielsson2007nonlinear,
  author  = {Gabrielsson, Johan and Peletier, Lambertus A.},
  title   = {A nonlinear feedback model capturing different patterns of tolerance and rebound},
  journal = {European Journal of Pharmaceutical Sciences},
  year    = {2007},
  volume  = {32},
  number  = {2},
  pages   = {85--104},
  doi     = {10.1016/j.ejps.2007.06.001},
  pmid    = {17689227},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Decision 9.118, the same record, section 4: overshoot and rebound under stimulation or inhibition of the production and the loss term of a turnover model with feedback.}
}

@article{samaha2007breakthrough,
  author  = {Samaha, Anne-No{\"e}l and Seeman, Philip and Stewart, Jane and Rajabi, Heshmat and Kapur, Shitij},
  title   = {``Breakthrough'' dopamine supersensitivity during ongoing antipsychotic treatment leads to treatment failure over time},
  journal = {The Journal of Neuroscience},
  year    = {2007},
  volume  = {27},
  number  = {11},
  pages   = {2979--2986},
  doi     = {10.1523/JNEUROSCI.5416-06.2007},
  pmid    = {17360921},
  pmcid   = {PMC6672560},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026 (the full text was not read); fields confirmed against Europe {PMC}. Rat. Decision 9.118, the same record, section 8: "Treatment failure occurred despite high levels of dopamine D2 receptor occupancy by the antipsychotic and was at least temporarily reversible by an additional increase in antipsychotic dose"; "20-40% increases in D2 receptor number and 100-160% increases in the proportion of D2 receptors in the high-affinity state for dopamine".}
}

@article{turrone2003differential,
  author  = {Turrone, Peter and Remington, Gary and Kapur, Shitij and Nobrega, Jos{\'e} N.},
  title   = {Differential effects of within-day continuous vs. transient dopamine {D2} receptor occupancy in the development of vacuous chewing movements ({VCMs}) in rats},
  journal = {Neuropsychopharmacology},
  year    = {2003},
  volume  = {28},
  number  = {8},
  pages   = {1433--1439},
  doi     = {10.1038/sj.npp.1300233},
  pmid    = {12838271},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Rat, haloperidol for 8 weeks. Decision 9.118, the same record, section 8: "A total of 43% of rats given 0.25 and 1 mg/kg/day of HAL via minipump developed high VCMs compared to only 8% of the rats given the same doses via daily s.c. injections"; occupancy "must be high and sustained through the day".}
}

@article{turrone2005continuous,
  author  = {Turrone, Peter and Remington, Gary and Kapur, Shitij and Nobrega, Jos{\'e} N.},
  title   = {Continuous but not intermittent olanzapine infusion induces vacuous chewing movements in rats},
  journal = {Biological Psychiatry},
  year    = {2005},
  volume  = {57},
  number  = {4},
  pages   = {406--411},
  doi     = {10.1016/j.biopsych.2004.10.023},
  pmid    = {15705357},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Rat. Decision 9.118, the same record, section 8: olanzapine by minipump (51\% D2 occupancy) but not by daily injection (94\% peak occupancy) gave vacuous chewing movements.}
}

@article{silvestri2000increased,
  author  = {Silvestri, S. and Seeman, M. V. and Negrete, J. C. and Houle, S. and Shammi, C. M. and Remington, G. J. and Kapur, S. and Zipursky, R. B. and Wilson, A. A. and Christensen, B. K. and Seeman, P.},
  title   = {Increased dopamine {D2} receptor binding after long-term treatment with antipsychotics in humans: a clinical {PET} study},
  journal = {Psychopharmacology},
  year    = {2000},
  volume  = {152},
  number  = {2},
  pages   = {174--180},
  doi     = {10.1007/s002130000532},
  pmid    = {11057521},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Human, n = 9, [11C]raclopride 14 days after withdrawal, against antipsychotic-naive patients. Decision 9.118, the same record, section 8: "There was a significant increase in the D2 BP in both groups combined that reached 34\%"; "the patients showing the highest degree of D2 receptor upregulation (98\%) developed severe and persistent TD".}
}

@article{cornelius2012signal,
  author  = {Cornelius, Victoria R. and Sauzet, Odile and Evans, Stephen J. W.},
  title   = {A signal detection method to detect adverse drug reactions using a parametric time-to-event model in simulated cohort data},
  journal = {Drug Safety},
  year    = {2012},
  volume  = {35},
  number  = {7},
  pages   = {599--610},
  doi     = {10.2165/11599740-000000000-00000},
  pmid    = {22702641},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Decision 9.118, the same record, section 6.2: the Weibull shape parameter test; "most powerful at detecting signals that occur shortly after starting treatment".}
}

@article{sauzet2013illustration,
  author  = {Sauzet, Odile and Carvajal, Alfonso and Escudero, Antonio and Molokhia, Mariam and Cornelius, Victoria R.},
  title   = {Illustration of the {Weibull} shape parameter signal detection tool using electronic healthcare record data},
  journal = {Drug Safety},
  year    = {2013},
  volume  = {36},
  number  = {10},
  pages   = {995--1006},
  doi     = {10.1007/s40264-013-0061-7},
  pmid    = {23673816},
  note    = {Abstract only, read on Fable through the PubMed connector on 5 December 2026; fields confirmed against Europe {PMC}. Decision 9.118, the same record, section 6.2: "the success of this method may depend on the reporting time accurately reflecting the true event onset time".}
}

@article{qing2025realworld,
  author  = {Qing, Guangwei and Ye, Shiyi and Wei, Bo and Yang, Yuanjian},
  title   = {Real-world safety analysis of deutetrabenazine post-marketing: a disproportionality study leveraging the {FDA} {Adverse Event Reporting System} ({FAERS}) database},
  journal = {BMC Pharmacology and Toxicology},
  year    = {2025},
  volume  = {26},
  number  = {1},
  pages   = {41},
  doi     = {10.1186/s40360-025-00872-9},
  pmid    = {39985106},
  pmcid   = {PMC11846250},
  note    = {Abstract read through the PubMed connector and the methods read in the Europe {PMC} full-text XML on Fable, 5 December 2026; open access (Europe {PMC} isOpenAccess Y); fields confirmed against Europe {PMC}. Cited in decision 9.118's design record, section 6.2, only for what the raw FAERS files hold ("therapy timelines (THER)") and for the use of a Weibull model of time to onset; none of its findings is relied on.}
}
```
