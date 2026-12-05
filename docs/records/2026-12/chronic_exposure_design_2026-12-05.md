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
   their adapted values while the exposure is ramped back down). Choose among readings by the label's own metadata
   where it has any, and by item 40's hard maximum where it has none; a learned choice of reading point is not
   recommended, since it is the one option the description length charges for. This costs no parameters beyond item
   12's edges, up to three times the solves, and it is testable without symptom labels first.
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
affordable and a choice learned per compound and symptom is not, and neither is needed, because a maximum over
readings and an assignment by label metadata both cost nothing.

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
