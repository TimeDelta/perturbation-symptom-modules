# The owner's settle-point worry: every earlier instance, and what each one settled

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** One of five passes of the session's answer to the owner's settle-point worry of 8 December 2026; the
> filing note of `settle_point_as_built_2026-12-08.md` (the inventory) says what the five are, what the owner answered,
> and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes, after one restart. The first pass stopped before writing the report; a restarted pass (the heading
> "Restart" in its log) read the stopped pass's log in full, checked that the commits since its HEAD (`7aa58713`, a
> local commit on no origin branch) changed none of the files read but row 9.97, re-read every passage it quotes at
> `b2e857f7` (on `main`), and finished.
>
> **Independent check.** No pass checked this report as a whole. The evidence check
> (`settle_point_as_built_2026-12-08.check_evidence.md`) recomputed the numbers of its section 3 (iii) and found they
> hold (its log, step 7); the two adversarial checks were of the inventory and the definition.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, "this scratch folder", `/tmp/...`)
> name its working copy, which is not kept; the filing note of `settle_point_as_built_2026-12-08.md` gives the filed
> name of each. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commits its
> header names (`b2e857f7` and `a40bc539` are on `main`; `7aa58713` is on no origin branch).

Prepared 8 December 2026 for the owner's message of that day: "i know i've mentioned this before but the more i think
about it the more it worries me: even if every parameter were perfect and the graph was perfectly constructed, the
settle point still wouldn't be the physiological settle point".

**How this was made.** A read-only pass on Claude Opus 5.5, not Fable, so under CLAUDE.md ("Models") it does no
research: no outside source was read, and nothing here states physiology or literature from memory. It reports what
the repository's records, decision rows, registered amendments, study sheet, code and commit messages say, each with
path:line and a short verbatim quote. Mathematics marked "derived here" is the pass's own and is written out. Anything
that needs the literature is marked "needs a Fable pass". The repository read is the worktree
`/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208` at `b2e857f7` (origin/main plus two
local commits); nothing in it was edited. This is a restarted pass: it read the stopped pass's progress log first,
checked that the three commits since that pass's HEAD (`7aa58713`) change none of the files read except row 9.97 of
`docs/open_decisions.md` (so the line numbers below hold), and re-read every passage quoted here. Line numbers of
`docs/open_decisions.md` are the line of the whole row; each row is one physical line.

## 0. The answer in brief

The worry has been raised, in the owner's words or in a close form, on thirteen occasions between 10 October and 7
December 2026 (section 1, entries 1 to 8 and 10 to 15; entries 7 and 8 are one exchange, and entry 9 is the ruling on
the answers). Its closest earlier wordings are the owner's of 21 October 2026, "What about the fact that the fixed
point isn't the pharmacological steady state? It's the final settling of the physiology as a whole. How does that play
into this?" (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:5`), and of mid-November 2026,
"that's the other thing that's really been bothering me is the forced contraction into a fixed point that doesn't
necessarily represent the steady state" (`docs/item37_rulings_draft_2026-11-13.md:258-259`).

**What a recorded ruling has already settled.** (1) The model reads a steady state, not a number of rounds (item 7,
12 October). (2) The numerical side: the settle point is the model's own fixed point, found by an undamped root-finder
to a per-node tolerance of 1e-12, and damping "never moved the fixed point" (item 42 and decision 9.157, ruled 7
December, built 8 December). (3) Saturation, a floor and headroom go inside the fixed point, the 0.9 clamp goes, and
several steady states are admitted (item 37f, registered 23 November, not built). (4) What is read when the model has
several states, or none: the branch continued from rest along a rising exposure, a fold jump kept, an oscillation read
at its centre, and the per-round readings not a prediction (item 40, registered 24 November, not built). (5) Three
limitations are registered rather than solved: the network is taken to settle fast compared with the exposure's rise
(item 40 (3)); stability is judged under equal response rates with the dependence on unequal rates disclosed (item 40
(4)); a state that only another history reaches is not read (item 40 (5)). (6) Chronic exposure and receptor-number
plasticity are to be represented (decision 9.118, 7 November); the design is not ruled. (7) The two October records
on the fixed-point readout (20 and 21 October) are "not ... evidence of anything moving forward" (ruling of 27 October).

**What no recorded ruling settles.** Whether the 27 October ruling retires the derivations those records rest on,
among them that relaxation rates cannot move a fixed point (decision 9.104 (b), the owner's, open). Which equilibrium
each kind of label reads, and how observation time enters (an acute, fast-subsystem reading; the slow set as a
function of observation time, exploration queue item 6, three rulings with no decision id; plateau readings,
recommended on 5 December and not ruled; all under 9.118). The swing between doses, which the fixed point of the mean
exposure discards (proposal R3 of the 21 October record, never ruled). How several steady states are searched for
(9.138, deferred). Whether any label depends on multistability or oscillation (unmeasured). And the general claim in
today's wording, that a perfectly parameterised model on a perfectly built graph would still settle somewhere other
than the physiology: no row, amendment or ruling states or rejects it. The nearest recorded answers are derivations
and recommendations the owner has not ruled on, and they agree with the owner in part (sections 2 to 4).

## 1. The instances, in date order

Each entry gives the date, the owner's words where a record quotes them, what the session answered, where it was
recorded, and what is still open. "Not evidence" means the owner's ruling of 27 October 2026 (entry 9).

**1. 10 October 2026: convergence "for physiological correctness".** The owner, on running message passing to a
steady state: "Same round count is fine I guess but wouldn't convergence be preferred for physiological correctness?"
(`docs/records/2026-10/drug_entry_nodes.md:357`). *Answered*: "Convergence is the better target, for the reason the
user gave" (`:363`); then "a correction: rates drop out at a steady state. With a damped update the settled state
satisfies state = update(state) whatever the damping" (`:387-388`); "What a time scale can do is choose which
equilibrium is read: a fast equilibrium ... and a full equilibrium with every relation active" (`:389-391`); and among
the limits, "a unique steady state rules out switch-like responses" (`:410-411`). *Recorded*: decision F of that
record; commits `1d8009cf` and `d88bab07` ("Rates drop out at a steady state ... what a time scale can choose is which
equilibrium is read, a fast one with transcription and expression frozen and a full one"); research summary row
`docs/research_summary.md:352`. *Open then*: the third encoder and the two equilibria, "Proposed, not built"
(`d88bab07`). The third encoder was later refused (entry 2); the fast-and-full idea returns in entries 4 and 11 and is
still not built or ruled.

**2. 12 October 2026: eight rounds are "not physiological"; the fixed point "to simulate steady state".** The owner:
"I also thought we did away with only having 8 propagation steps, opting instead for convergence as steady state
reading" (`docs/research_summary.md:408`); "Don't make it a third encoder. Use the convergence instead of 8 steps. 8
steps is arbitrary, not physiological." (`:413`); "Propagation window is settled. It goes to a fixed point to simulate
steady state" (`docs/preregistration.md:1336-1338`). *Recorded and built*: amendment item 7, commit `02cc15b9`. Item
7 also fixes what the claim is: "**The claim this supports is the subthreshold steady state**: a fixed-point model
cannot represent excitability" (`docs/preregistration.md:1341-1342`). *Ruled*: yes (the owner's words). Item 7's
stopping rule was replaced for the linear encoder by item 42 (entry 15); the claim stands ("The claim item 7
supports, the subthreshold steady state, stands", `docs/preregistration.md:4168`).

**3. 20 October 2026: alternatives to reading at a fixed point.** The owner "asked for alternatives to reading the
physiology graph at a fixed point, wanted the steady-state and transient regimes in one model"
(`docs/development_sessions.md:679-681`; no verbatim question is quoted). *Answered* by the Fable record
`docs/records/2026-10/steady_state_readout_alternatives.md`, which lists five things the fixed point cannot say,
among them "(iii) it is the same object for a perturbation present for an hour and for one present for life" and
"(v) it exists only because the gains are bounded" (`:39`); its 1.9 calls "rates drop out" "correct and it is the
whole problem" (`:107`); its 3.5: "The owner's intuition is correct for a definable subset of the drug labels:
tolerance, withdrawal, rebound, supersensitivity and peak-concentration adverse events" (`:347`). *Status*: not
evidence (`:11-35`). Row 9.84 cites "the steady-state concern recorded on 20 October" (`docs/open_decisions.md:204`).

**4. 21 October 2026: "the fixed point isn't the pharmacological steady state".** The owner: "What about the fact
that the fixed point isn't the pharmacological steady state? It's the final settling of the physiology as a whole. How
does that play into this?" (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:5`). *Answered*
by that Fable 5.1 record. Its brief (`:48`): "no assignment of relaxation rates to nodes, however heterogeneous, moves
any fixed point the encoder computes"; rates enter only through which nodes have relaxed by the observation time and
through the dosing swing. Its criticism of the framing (`:332`): "h* is the settling of a subset of the physiology",
which "stop[s] at protein abundance"; for chronic labels "what it lacks for this class is not time but process"
(`:178`). Its agreement with the owner (`:326`): "The fixed point is not the pharmacokinetic steady state ... an acute
label is then a different object from the full fixed point". It proposed R0 to R5 (section 5); none was run. *Status*:
"Nothing in this record is to be cited as evidence going forward" (`:17`); its own split says the derivations "stand"
but "None of it is evidence" (`:33`), and "which reading holds is the owner's to say" (`:44`), now decision 9.104
(b). *Open*: 9.104 (b); and the record's own unknowns (`:380`), whether the real loop is positively homogeneous (R0)
and whether any label-bearing node changes sign between the acute and full fixed points (R2).

**5. 21 October 2026: saturation inside the fixed point (decision 9.81).** Raised by the owner because the pH
ceiling "is modeling an asymptote" that "won't fit a normal linear encoder" (`docs/open_decisions.md:201`). The row's
inventory is "of where linearity, not the steady state, is the constraint" (`:201`, `docs/nonlinearity_inventory.md`).
Item 37f dates the owner's "saturation has to exist within the fixed point to properly represent physiology, right?"
to "21 October 2026 and again while the conductance edges were being sized" (`docs/preregistration.md:3126-3127`).
*Ruled*: option (a), registered as item 37f on 23 November 2026 ("yes to all three, root-finder and learned
fallback"). *Status*: "ruled and registered, not built"; owed before the build, "this row's four counts and the
positive-feedback cycle count" on the v5 rebuild, and the definition of count 3 (`docs/open_decisions.md:201`).

**6. 21 to 25 October 2026: a "non steady state regime".** The owner, in decision 9.96 (the row dates its rulings 21
and 25 October): "Then I have to start on the non steady state regime soon", and on 25 October "Just keep the term making I
guess and it'll start the non steady state regime elsewhere" (`docs/open_decisions.md:216`). The row's argument: "at
the fixed point rates are unidentifiable against about 3,910 observations" (record section 6.3). Decision 9.84 waits on
it: "nothing owed until a non-steady-state regime exists" (`docs/open_decisions.md:204`). *Recorded*: no decision row
of its own; `docs/development_sessions.md:458` says the owner "moved the non-steady-state regime to its own session".
No later row or record starts a regime by that name (grep of `docs/`); the nearest successors are entries 12 and 13.

**7. 25 to 27 October 2026: time scales, damping and observation time.** The owner "corrected the sheet's reading of
'channels settle at different time scales' as a claim about rounds; it marks a physiological limitation tied to the
gains" (`docs/development_sessions.md:735-736`); the session's answer: "Damping is a degenerate half-life, inert at
the fixed point because `(I − G)⁻¹u` holds for any positive per-node step; rates can enter only through which
relations are held fast or slow" (`:737-739`). The owner "proposed that what matters is which side of an observation
time each relation falls on" (`:739`), which became exploration queue item 6 (`docs/exploration_queue.md:373-464`,
tagged 26 October) and `docs/records/2026-10/relation_timescale_ordering_2026-10-26.md`. *Open*: "What would need an
owner ruling, none of which has a decision id yet: ... whether the slow set becomes a function of the observation
time rather than a list" (`docs/exploration_queue.md:424-426`); the item says of itself "Nothing here moves the full
fixed point" (`:421`). Item 6 is parked.

**8. 26 October 2026: the timescale ordering.** Part of entry 7: the owner's question "about pulling timeframe
ranges per edge type" (`docs/exploration_queue.md:375-376`). The record binned the relations at about 2 hours, 6 weeks
and 1 year and found the proposed slow set "holds only near 2 hours, inverts by 6 weeks"
(`docs/development_sessions.md:742-743`). It rests on the 21 October derivations, so its standing is also under 9.104
(b) (`:751-752`).

**9. 27 October 2026: the ruling that retired the answers as evidence.** The owner: "but that's based on at best a v4
graph, right?", then "please fix those records you committed to main. they should not be counted as evidence of
anything moving forward. they aren't even well controlled measurements that were ensured to be on bug-free code,
etc." and at 14:13 "ANY numbers from that time are to have the same treatment"
(`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:17`; `docs/development_sessions.md:690-697`).
*Recorded*: dated status sections in both records; decision 9.103 closed; decision 9.104 open. 9.104 (b): "Whether
the ruling reaches the derivations ... (the invariance of the fixed point to relaxation rates, the rounds-as-half-lives
arithmetic, the per-label-class partition into fast and slow)"; status "the owner's ... (b) say whether the
derivations are retired ... Nothing is built or changed on any of these until they answer" (`docs/open_decisions.md:224`).
*Open*: all of 9.104.

**10. 4 November 2026: the forced mirror (linearity).** The owner: "i guess my biggest issue with the oddness is the
forced symmetry in magnitude" (`docs/open_decisions.md:230`, decision 9.110), and the same day proposed specialised
encoders so that "things like saturation be directly modellable by the encoder without the downside of breaking
oddness" (`:201`, 9.81, addition of 4 November). The Fable design review then found "Multistability (case 8) is
excluded by the contraction, by design" (`:201`). *Ruled in part*: 37f (2), a floor at -1 for every node, breaks the
mirror on the loss side (`docs/study_sheet.md:373`). 9.110 itself, "whether a loss-gain asymmetry enters, and where",
is the owner's (`configs/decision_status.json`).

**11. 6 and 7 November 2026: read-out timing, chronic exposure, receptor number.** The owner, 6 November: "the
contraction coefficient should either be different for each drug or be removed completely and find a way to determine
read out timings" (`docs/exploration_queue.md:791-793`); 7 November, on whether to represent chronic exposure or
receptor-number plasticity: "I want to try representing both" (`docs/open_decisions.md:238`, decision 9.118), with the
owner's own proposal of "readings at each propagation round that the perturbation reaches back to a previously
visited node". *Answered* by two Fable design passes of 5 December 2026, neither ruled:
`docs/records/2026-12/chronic_exposure_design_2026-12-05.md` ("This record rules nothing", `:5`) and
`docs/records/2026-12/receptor_plasticity_design_2026-12-05.md`. The first says "No step of the encoder is a physical
time, as built or as decided" (`:34`), "What the registered readout lacks for late-onset effects is mostly process,
then history, and only last time. The steady state the encoder solves is already the infinitely-chronic reading of
every process the graph holds" (`:50-51`), recommends "plateau readings" (acute, adapted, lowered; `:55-64`) and states
its limit: "A linear negative-feedback loop can cancel a blockade at most; it cannot overshoot while the exposure is
held" (`:65-66`). *Open*: "the design is yours" (9.118, `configs/decision_status.json`).

**12. Mid-November 2026 (the exchange around 16 November): "forced contraction into a fixed point that doesn't
necessarily represent the steady state".** The owner: "that's the other thing that's really been bothering me is the
forced contraction into a fixed point that doesn't necessarily represent the steady state", then "saturation has to
exist within the fixed point to properly represent physiology, right?" (`docs/item37_rulings_draft_2026-11-13.md:258-260`;
the draft records the owner's words of 13 to 20 November and dates the adjacent ruling 16 November, 18:24 UTC,
`:269`). *Answered*: the session "agreed for this project's large perturbations (knockouts, high occupancy), noting
that the encoder applies its nonlinearities after the fixed point, and that a saturating operator is the physiological
stabiliser the gain clamp stands in for" (`:260-262`), and that "the damping sets the transient only"; the owner: "the
.9 gain clamp is what i meant by removing the damping" (`:267-268`). *Ruled*: item 37f (1) to (7), registered 23
November (`docs/preregistration.md:3125-3166`). Not built.

**13. 17 to 19 November 2026: non-steady-state dynamics and several steady states.** The owner: "part of the purpose
of moving away from the single fixed point with forced damping (via gain clamp) is to allow modeling of
non-steady-state dynamics"; "instead of clamped gains for the root-finder, it will still allow unclamped gains and
finding of multiple steady states"; "i'm wary to force a single steady state to be the predictor because it could be
the case that the symptoms show up for both steady states in the bistable switch"; "definitely option a"; "keep only
stable roots" (`docs/item37_rulings_draft_2026-11-13.md:291-313`). *Ruled*: 37f (7) (stable roots only, noisy-OR
across them). *Left open in 37f*: "a round is not physical time while the relations carry no timescale"
(`docs/preregistration.md:3151`). The search was deferred to decision 9.138 on 19 November and deferred again on 24
November ("9.138 defer"; "Nothing of it is built", `docs/open_decisions.md:259`). Exploration queue item 23
(`docs/exploration_queue.md:1366-1418`, tagged 20 November, "not asked for by the owner") takes up the case with no
stable steady state; "Not started".

**14. 24 November 2026: "read only points that which the dynamics being read actually happen".** The owner, on what
replaces the fixed point: "What about just solving for step of maximum activation for each module?", then whether it
"still read[s] only points that which the dynamics being read actually happen", and, offered steady states solved along
a slow rise of the exposure, "yes that matches" (`docs/preregistration.md:3991-3995`; decision 9.153,
`docs/open_decisions.md:263`). *Answered*: "A round is not physical time while the relations carry no timescale ...
Rest and the steady state are the only points of a trajectory that do not depend on timing" (`docs/preregistration.md:3997-3999`).
*Ruled*: item 40. Its registered limitation (3): "The network is taken to settle quickly compared with how fast a
drug's exposure changes ... It is weakest where the graph holds slow nodes, such as transcriptional and adaptive ones,
whose timescales are not sourced" (`:4019-4022`). (4): "that is stability under equal response rates, which is the
criterion registered, and its dependence on unequal rates is disclosed" (`:4029-4030`; the owner's "Other three draft
points confirmed", `:4008-4009`). (5): "the branch from rest is read" ("R11 yes, a"); "Left out is a state only another
history reaches, such as an earlier dose or a stressor, which the model does not hold; that is a registered
limitation" (`:4045-4051`). An oscillation is read at "middle point of the oscillation" (`:4034`). *Status*:
"ruled 24 November 2026 and registered as item 40; not built" (`docs/open_decisions.md:263`). The Fable comparison of
24 November says of the stability criterion "No source read settles this, and it is the owner's to rule ... until
timescales exist any criterion is a convention" (`docs/records/2026-11/deflation_multistart_2026-11-24.md:199-206`);
item 40 (4) then registered the equal-rate criterion as a disclosed convention.

**15. 30 November to 7 December 2026: what "settled" means numerically.** The owner: "shouldn't it be max relative
change in node activation between rounds?" (30 November), "i don't want damping any more" and "originally i had the
rtol around 1e-12 and 1e-10. what about using those?" (7 December) (`docs/preregistration.md:4145-4147`, item 42;
`docs/open_decisions.md:267`, 9.157). *Ruled and built*: an undamped round solved by a root-finder, settled when
|F(h) - h| <= rtol |h| + atol at every node with rtol = atol = 1e-12; damping "never moved the fixed point" (`:4139`);
built on main 8 December (`e0c314d7..2961b5a5`). Item 42 states that this build is still the clamped, unique fixed
point: "In this build only, the 0.9 gain clamp and the `normalisation` divisor stay ... with them the map is a
contraction with one fixed point" and "from the saturation commit on the solver does not assume uniqueness"
(`:4126-4130`). *Owed*: 37f's saturation commit and re-measuring M on v5 (`docs/open_decisions.md:267`).

Also searched and not counted as instances: the struck rows 9.77 and 9.129 (steady state mentioned only in passing),
decision 9.83 (the message-passing encoder forgets a gene perturbation at its fixed point; deferred), and the owner's
"multiple loops to get to steady state" (`docs/item37_rulings_draft_2026-11-13.md:602`), which is about the cost of
branching on affinity ranges. The question sheet of 8 December (`docs/records/2026-12/owner_question_sheet_2026-12-08.md`,
210 questions) holds no question on the fixed point. `docs/development_sessions.md` has no entries after 27 October
2026, and `docs/research_summary.md` no rows after 24 October, so instances 10 to 15 are known from the rows,
amendments and records only.

## 2. What the answers say, part by part

Today's sentence grants perfect parameters and a perfect graph and still expects a gap. The records name ten
separate ways the model's settle point could differ from the physiology's. For each: what the records say, and
whether a recorded ruling covers it. (A "derivation" below is the records' own and carries the 27 October status: not
evidence, with 9.104 (b) open on whether it stands at all.)

**(a) Rates and time: the records argue this is not a gap at the full fixed point.** Under the reading in which a gain
is dimensionless ("an elasticity times a flux share"), "The fixed point (I - G)^(-1) u_tilde contains no D. This holds
for any positive diagonal D ... the argument never used linearity, only convergence"
(`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:132`). Under the other reading, with
absolute couplings held fixed, rates do change the fixed point (`:126-130`); the record argues from metabolic control
analysis that the dimensionless reading is the physical one (`:136-148`, a reading of the literature on Fable).
The study sheet teaches this as concept 2, "Why relaxation rates cannot move it" (`docs/study_sheet.md:343-357`).
*Ruling*: none on the derivation; 9.104 (b) asks whether it is retired. The owner's own instruction of 12 October
(entry 2) is the ruling that the model reads a steady state at all.

**(b) Observation time: the records agree with the owner.** "an acute label is then a different object from the full
fixed point" (`...steady_state.md:326`); for an acute label "The right object is not an early round ... It is the
quasi-steady state of the fast subsystem with the slow variables held at baseline, evaluated at the concentration at
t_obs" (`:182`). The 5 December record's "acute" plateau family is the same object
(`docs/records/2026-12/chronic_exposure_design_2026-12-05.md:55-58`). *Ruling*: none. Not built; under 9.118 and
exploration item 6, whose rulings have no decision id.

**(c) The swing between doses: the records agree with the owner.** The encoder's input is "the limit of a drug already
at its mean steady-state concentration with the swing between doses removed" (`...steady_state.md:60`); section 4
derives how much of the swing each node sees; proposal R3 (a peak reading) was never run or ruled. *Ruling*: none.
Item 40 (1) ramps exposure up to "the drug's therapeutic input" (`docs/preregistration.md:4004-4006`), which is a dose
axis, not a dosing cycle.

**(d) Linearity: agreed, and ruled, not built.** "the linear response is a steady state and linear, which is accurate
for small changes, and a knockout is not small" (`docs/records/2026-10/drug_entry_nodes.md:409-410`). Ruled as item
37f (saturation, floor at -1, headroom inside the loop). Not built: "Still owed: item 37f's saturation commit"
(`docs/open_decisions.md:267`). The mirror between loss and gain (9.110) is broken on the loss side by the floor; the
rest of 9.110 is open.

**(e) Several steady states and history: ruled as a registered limitation.** Item 40 (5) reads the branch from rest;
"Left out is a state only another history reaches, such as an earlier dose or a stressor, which the model does not
hold; that is a registered limitation" (`docs/preregistration.md:4050-4051`). The search for other states is 9.138,
deferred. Under the build of 8 December the map is a contraction with one fixed point, so none of this can yet arise
(`docs/preregistration.md:4126-4130`).

**(f) Whether the physiology would settle on the state at all: ruled as a disclosed convention.** Item 40 (4) calls a
state stable under "equal response rates, which is the criterion registered, and its dependence on unequal rates is
disclosed" (`docs/preregistration.md:4029-4030`). The Fable comparison: "with per-node time constants, stability can
depend on them, so until timescales exist any criterion is a convention"
(`docs/records/2026-11/deflation_multistart_2026-11-24.md:204-206`). Exploration item 6's design pass of 20 November
(on Opus, unconfirmed): "Once several stable roots are kept, rates re-enter through the stability check"
(`docs/exploration_queue.md:457-458`). Section 3 (ii) shows the dependence goes both ways.

**(g) Settling fast compared with the exposure: ruled as a registered limitation.** Item 40 (3), quoted in entry 14.
It "is weakest where the graph holds slow nodes, such as transcriptional and adaptive ones, whose timescales are not
sourced" (`docs/preregistration.md:4019-4022`).

**(h) No steady state at all: ruled for oscillation, not for excitability.** An oscillating level is read at its centre
(item 40 (4)); "The centre of a cycle is not a steady state" (`docs/preregistration.md:4035`). Excitability is outside
the claim: "a fixed-point model cannot represent excitability" (`:1341-1342`). Exploration item 23 is "Not started".
The planted pilot of 27 November found that whether a state is reached by the stepped relaxation depends on the step
("A steady state itself does not depend on the step, but whether the stepped relaxation settles on it does",
`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:154-155`); item 40 (4)'s continuous-time stability test,
"once built", is the registered answer (`docs/preregistration.md:4038-4043`).

**(i) Processes the graph lacks: the records say this is the main gap, and a perfect graph would close part of it.**
"h* is the settling of a subset of the physiology, and the chronic drug labels fail on it for lack of loops, not for
lack of time" (`...steady_state.md:332`); for chronic labels "The fix for this class is the loop curation ... after
which the full fixed point becomes the right object; a time axis adds nothing to it" (`:178`). The same record keeps two
limits that a better graph would not remove: "a developmental residue is not a steady state of the adult graph" and
"some laboratory terms are measured at episodic decompensation" (`:172`). The 5 December record adds that two accounts
of tardive dyskinesia, "cumulative damage, and plasticity that latches", "need something a reversible slow state
cannot give" (`docs/records/2026-12/chronic_exposure_design_2026-12-05.md:69-70`). Receptor adaptation is "not
represented anywhere" (`docs/study_sheet.md:370`). *Ruling*: 9.118 ("I want to try representing both"); design open.

**(j) The numerical settle point: ruled and built; not a source of the gap.** The root-finder solves the model's own
fixed point to rtol = atol = 1e-12, undamped; damping "never moved the fixed point" (`docs/preregistration.md:4139`).
What it settles to is the model's steady state; whether that is the physiology's is (a) to (i).

## 3. Derived here: what follows from the mathematics alone

None of this is evidence about the graph, and none of it uses a source. Each check was run inline with numpy on toy
systems in this pass; no file was written for it. Write the model's continuous-time form as
dh/dt = D (F(h, u) - h), with D a positive diagonal matrix of relaxation rates (any values) and F the encoder's round
(linear today, saturating under 37f).

**(i) The candidate settle points contain no rates, linear or not.** A steady state satisfies D (F(h*) - h*) = 0;
D is invertible, so F(h*) = h*, which contains no D. This is the records' "rates drop out" and item 42's "never moves
the fixed point", and it holds for a saturating F as well (the record says so at `...steady_state.md:132`). Check: a
five-node network with F = tanh(G h + u) settles on the same state to 1e-14 under D = I and under
D = diag(0.1, 1, 10, 0.5, 3).

**(ii) Whether the physiology would settle on a candidate does depend on the rates, once there is more than one or
the clamp is gone.** Near h*, d(dh)/dt = D (J - I) dh with J the Jacobian of F at h*. Stability needs every eigenvalue
of D (J - I) in the left half-plane, and D is in that matrix. Two toy cases show the dependence goes both ways:
- A three-node negative ring, x1' = k1(-x1 - c x3), x2' = k2(x1 - x2), x3' = k3(x2 - x3). Its characteristic polynomial
  is (s + k1)(s + k2)(s + k3) + c k1 k2 k3; by the Routh-Hurwitz test for a cubic it is stable exactly when
  (k1 + k2 + k3)(k1 k2 + k1 k3 + k2 k3) > (1 + c) k1 k2 k3. By the inequality of arithmetic and geometric means the
  left side divided by k1 k2 k3 is at least 9, with equality only at equal rates. So equal rates are the least stable
  assignment for this ring: the threshold is c < 8 at equal rates, c < 24.2 at rates (1, 1, 10) and c < 122.2 at
  (1, 10, 100). At c = 10 the largest real part is +0.077 at equal rates (unstable) and -0.5 at (1, 1, 10) (stable).
  An equal-rate criterion (item 40 (4)) would discard a state this ring settles on when its rates differ.
- The other direction, with J = [[2, -1], [2, -0.5]] (a self-gain of 2 on the first node, chosen to show the
  mathematics, not taken from the graph): D (J - I) has eigenvalues -0.25 +/- 0.66i at D = I (stable) and
  +0.25 +/- 0.97i at D = diag(2, 1) (unstable). An equal-rate criterion would admit a state that these unequal rates
  leave.
- As built on 8 December there is no such dependence. If every row of |J| sums below 1, which is what the docstring's
  "the transition is a contraction in the max norm" states for the clamped build
  (`mechanistic_pathway_learning/models/linear_response_encoder.py:29-31`), then each row of J - I has a negative
  diagonal entry J_ii - 1 whose size 1 - J_ii exceeds the sum of the off-diagonal sizes, and multiplying a row by
  d_i > 0 keeps that. By Gershgorin's theorem every eigenvalue of D (J - I) then has a negative real part, for every
  D. So the built model's single fixed point is stable under any rate assignment; the question in (ii) opens only when
  37f removes the clamp.
- Also from the ring: the undamped iteration h <- G h (no input) on that ring has spectral radius c^(1/3), 2.15 at
  c = 10, and converges only for c < 1, while the equal-rate continuous system is stable up to c < 8. This is the
  mismatch item 40 (4) records for strong negative feedback (`docs/preregistration.md:4038-4043`).

**(iii) With perfect gains, a linear fixed point matches the true steady state only to first order in the
perturbation.** For smooth F with F(0, 0) = 0, h*(u) = (I - J0)^(-1) (dF/du) u + O(|u|^2), J0 the Jacobian at rest.
The linear model with exact gains reproduces the first term only. Scalar check, x = tanh(0.5 x + u) against its
linearisation x = u / (1 - 0.5): the linear value is too large by 0.03% at u = 0.01, 2.6% at 0.1, 45% at 0.5 and 123%
at 1.0. Inputs of size 1 are common in the encoder ("154 of 222 drugs carry total input 1",
`docs/study_sheet.md:371`, a count the sheet gives without naming its graph). How large the gap is on the real graph
is unmeasured and depends on 37f's maps.

**(iv) The ramp's reading is exact only in the limit of slow exposure, and the error scales with the node's relaxation
time.** For one node, dx/dt = k (f(u(t)) - x) with u rising at rate r, the first-order adiabatic expansion gives
x(t) = f(u(t)) - (r / k) f'(u(t)) + O((r / k)^2). Check at u = 0.1 t, t = 5, f = tanh: the lag is 0.0079 at k = 10
(predicted 0.0079), 0.084 at k = 1 (0.079), and 0.36 at k = 0.1, where the expansion no longer applies. This is item 40
(3)'s registered limitation in formula form: the error is the exposure's rate of change times the node's relaxation
time, and the relaxation times are not sourced.

**(v) Under steady repeated exposure, a linear model's mean is exact and a saturating model's is not.** Averaging
dh/dt = D (G h + u(t) - h) over one period of the periodic response gives 0 = G h_bar + u_bar - h_bar, so the response's
time average is exactly (I - G)^(-1) u_bar, the fixed point of the mean exposure. With saturation the average of the
response is not the response to the average. Check, x' = f(x, u(t)) - x with u = 0.8 (1 + sin wt): linear f gives a
mean of 1.6, the fixed point of the mean input, at both w = 0.05 and w = 5 (peaks 3.19 and 1.76); f = tanh(0.5 x + u)
gives means of 0.673 and 0.739 against a fixed point of the mean input of 0.840. So once 37f is built, the fixed point
of the mean exposure (item 40's full level) is no longer the mean of the physiology's dosing cycle, and the gap depends
on the dosing period, which the model does not hold. Peaks are outside the fixed point in either case.

**(vi) Where a fold jump lands is decided by a transient.** After the branch from rest ends at a fold, the state moves
along dh/dt = D (F - h) to whichever stable state's basin it is in. The fixed-point equations do not decide that, and
the solver relaxes with every node at the same pace. Whether unequal rates would land it on the same state is not
settled by anything in the repository; this pass did not construct an example either way.

So, derived here: with perfect gains and a perfect graph, the set of candidate settle points would still be
rate-free (i), but which candidate the physiology occupies, and whether it occupies one at all, depends on rates and
history (ii, iv, vi); a linear model's settle point is the physiology's only for small perturbations (iii); and under
saturation the settle point of the mean exposure is not the mean of a dosing cycle (v). Points (ii) to (vi) are
consistent with today's worry.

## 4. Today's worry: what is already answered by a recorded ruling, and what is not

Today's sentence has two halves: that the settle point is not the physiological settle point, and that this holds
"even if every parameter were perfect and the graph was perfectly constructed".

**Answered by a recorded ruling (an owner's ruling, recorded in a decision row or registered as an amendment; the
wording of the limitations is the registration's):**
- That the model reads a steady state rather than a number of rounds, and why ("8 steps is arbitrary, not
  physiological"; "It goes to a fixed point to simulate steady state"): item 7, 12 October.
- That the settle point is computed exactly for the model as it stands, with no damping and a tolerance of 1e-12 per
  node: item 42 and 9.157, 7 December, built 8 December. So the gap, if any, is not numerical.
- That saturation must sit inside the fixed point and the 0.9 clamp go: item 37f, 23 November (registered, not built).
- That several steady states are admitted, and which is read: the branch from rest along a rising exposure, a fold
  jump kept, an oscillation read at its centre, per-round readings not a prediction: 37f (7) as amended by item 40,
  24 November (registered, not built).
- That three of the ways the settle point can miss the physiology are accepted as registered limitations rather than
  solved: the network settling fast compared with the exposure (item 40 (3)), stability judged at equal rates with the
  dependence disclosed (item 40 (4)), and states only another history reaches left out (item 40 (5)).
- That chronic exposure and receptor-number plasticity are to be represented (9.118, 7 November), the design not ruled.
- That the October records on the fixed-point readout are not evidence (27 October).

**Not answered by any recorded ruling:**
- Today's general claim itself. No row, amendment or ruling states that a perfectly parameterised model on a perfect
  graph settles where the physiology does, or that it does not. The nearest recorded answers are not rulings: the 21
  October record's derivation that rates cannot move the fixed point and its per-label-class assignment (not evidence;
  9.104 (b) open), and the 5 December record's "The steady state the encoder solves is already the
  infinitely-chronic reading of every process the graph holds" (recommendation, not ruled). Read together, those
  records agree with today's worry for acute labels, for peak effects within a dosing cycle, for developmental and
  episodic labels and for irreversible processes, and disagree only on rates and time at the full fixed point, where
  they argue that a perfect graph's fixed point is the right object for lifelong and chronic labels.
- Whether the derivations stand at all: 9.104 (b), the owner's.
- Which equilibrium each label class reads, and so whether an acute or adapted reading exists: 9.118's design, the
  three rulings of exploration item 6 (no decision ids), the 5 December plateau recommendation, and the 21 October R2,
  none ruled.
- The swing within a dosing cycle (the 21 October R3; derived here (v)): never put as a decision.
- The search for other steady states: 9.138, deferred by the owner on 24 November.
- Whether the equal-rate stability convention should stay once the clamp is removed, given that unequal rates can
  move a verdict either way (derived here (ii)): item 40 (4) registers the convention and discloses its dependence;
  nothing records a reconsideration, and nothing asks for one.
- Whether any label depends on multistability, oscillation or a history the ramp does not visit: "Whether any label
  depends on these dynamics is unmeasured" (`docs/study_sheet.md:374`).
- The "non steady state regime" the owner meant to start elsewhere (9.96, 25 October): no row, record or session
  starts it under that name; items 37f and 40 took up part of it, and item 40 then ruled the per-round readings out of
  the prediction.

## 5. Discrepancies found while reading (not fixed: this pass is read-only)

1. **The study sheet still teaches retired numbers as correct.** `docs/study_sheet.md:351`: "So the HPO sign failure
   is a failure of gains, signs and structure, not of time."; `:398`, under "Corrected numbers", gives "0.593 over 83%
   of pairs against a 0.757 majority at convergence" as the correct value; `:410`: "at convergence the graph's signs
   predict symptom direction worse than always guessing the majority sign (0.593 against 0.757)". The record that
   line 398 cites says these fall: "the requoting of finding 10 as 0.593 against 0.757 ... corrected nothing"
   (`...steady_state.md:24`), "There is no HPO failure on record for the current graph" (`:29`), and the 6.5
   conclusion is "Withdrawn" (`:374`). A grep of the sheet finds no "not evidence" and no mention of 9.104. Under
   CLAUDE.md ("Documents"), a change to what the sheet says goes in as a suggestion or waits for the owner, and is
   then exported to `docs/study_sheet.md` in the same turn.
2. **An encoder comment may describe rounds that are no longer run.**
   `mechanistic_pathway_learning/models/linear_response_encoder.py:61`, "so the channels settle at different time
   scales", and `:1101`, "spread so channels start at different time scales". Since 9.157 (8 December) the forward pass
   solves the fixed point directly. The 20 October record called the phrase "true of the transient and irrelevant to
   the readout" (`docs/records/2026-10/steady_state_readout_alternatives.md:107`), and the owner read it on 25 to 27
   October as marking "a physiological limitation tied to the gains" (`docs/development_sessions.md:735-736`). Whether
   it is stale is a reading for the session that owns the code, under CLAUDE.md ("Code").
3. **Exploration item 23 predates the rulings it waits on.** `docs/exploration_queue.md:1373-1375` describes the
   readout as "several steady states combined by noisy-OR", which item 40 (5) replaced on 24 November; its candidate
   readings for an oscillation (`:1381-1385`) do not mention item 40 (4)'s ruling to read the centre; and its status,
   "Waits on the root-finder of the amendment" (`:1415`), does not record that the clamped root-finder landed on 8
   December while the unclamped one has not.
4. **No session summary after 27 October.** `docs/development_sessions.md` ends with the sessions of 20 to 27
   October, so instances 10 to 15 have no session entry; they are known from rows, amendments and records only.

## 6. What is left, and to whom

**Needs a Fable pass (research; this pass did not do it):**
- The relaxation times of the node classes, which set the size of item 40 (3)'s error (derived here (iv)) and of the
  dosing-cycle effect (v). The 21 October rate table is "an order-of-magnitude assignment by class, and nothing in the
  repository tests it" (`...steady_state.md:37`), and the record is not evidence.
- Whether the dimensionless reading of a gain, on which "rates drop out" rests, holds for every relation kind the
  graph uses (electrical, transcriptional, binding), not only the metabolic and synthesis-degradation cases the record
  argues (`...steady_state.md:136-148`).
- Which processes behind the labels are irreversible or history-dependent, so that no settle point of reversible
  processes stands in for them (the 5 December record names two accounts of tardive dyskinesia; its reading is
  Fable's, its use is the owner's).
- Whether any label class depends on multistability, oscillation or onset timing (a reading of the label sources,
  then a measurement).

**Needs the owner:** 9.104 (b); 9.118's design (plateau readings or another); exploration item 6's three rulings,
which have no decision ids; 9.138 when they choose to take it up; 9.110; and, if they wish, whether item 40 (4)'s
equal-rate convention is revisited once 37f is built.

**Engineering, any model:** 9.81's four counts and the positive-feedback cycle count on v5, owed before 37f is built;
a run of count 5 of `experiments/measure_saturation_counts.py`, coded and never run, for the negative-feedback cycles
(`docs/exploration_queue.md:1397-1402`); after 37f, a count of perturbations with several stable states, a fold or no
stable state. Interpreting any of these for a decision is research.
