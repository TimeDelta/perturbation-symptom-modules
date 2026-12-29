# The two-stage reading for precipitated withdrawal, 28 December 2026

The grounds behind row 9.199 of `docs/open_decisions.md`. Written on Opus 5 after the session's model fell back from
Fable, so the reading of what the two design records mean is owed to a Fable pass before anything here is built or
claimed from (CLAUDE.md, "Models"). The quotations are from the repository's own records and from the decision log,
and each was checked word for word on 28 December 2026, which is a mechanical check and runs on Opus; no new source
was read. Repository state read at main `c348acec`.

## 1. The ruling

The owner, 28 December 2026, after ruling the same day that a precipitated-withdrawal label needs the
dependence-producing compound co-seeded: "i think it should be that the precipitated withdrawal symptoms first advance
the physio graph to the steady state (fixed point) under the drug (i.e. benzo) then turn off that seed and on the seed
for the competitive antagonist (i.e. flumazenil) in the same step and follow to the next steady state".

The co-seeding ruling it follows was given in the FAERS indication-pair curation, which is not in the repository; its
effect there is that such a label is a label on a combination perturbation
(`mechanistic_pathway_learning/evidence/combined_perturbations.py`) and never on the antagonist alone.

## 2. What the scheme needs that the encoder does not have

The second solve has to remember the first, and nothing in the tested encoder as built carries a state across the swap.
Row 9.157 records of the linear-response encoder that "the map as built is a contraction with one fixed point (gains
bounded by 0.9 in absolute value)", and
`mechanistic_pathway_learning/models/linear_response_encoder.py` says the same of itself: "gains are bounded by
contraction < 1, so the transition is a contraction in the max norm, the fixed point is unique". A contraction has one
fixed point, so starting the antagonist's solve from the first compound's settled state reaches the same state as
starting it from rest: written as two solves with nothing carried between them, the scheme returns the antagonist
alone and the first stage has no effect.

**Corrected on 29 December 2026.** As written on 28 December this section cited row 9.83's sentence that "the update
is bounded to a contraction, so the fixed point does not depend on the starting state". That row is about the
message-passing encoder, which decision 9.77 moved out of the tested family as a robustness reading, so the sentence
does not carry the point even though the point holds for the encoder that is tested. The correction came from the
FAERS indication-pair curation thread, not from the owner.

**And it holds only as built.** Amendment item 37f puts saturation in the loop, where a fixed point need not be
unique; its build is ruled and not made, 9.157 putting the root-finder first and 37f's saturation after it, with the
clamp and divisor removed in the same v5 build change (9.171 ruling 1). So on carrier 1 below the clamped node is
what carries the state, on carrier 2 the fold does it with no slow node at all, and neither can be measured on the
encoder as it stands.

Two things in the project can carry a state across the swap.

1. **A slow node clamped at its adapted value**, which is design C's *lowered* family in
   `docs/records/2026-12/chronic_exposure_design_2026-12-05.md`, section 5.2: "starting from the adapted state at full
   exposure, the slow nodes are clamped at their adapted values and the exposure is stepped back down through the same
   levels. The state after a dose reduction or a withdrawal, 'before the adaptation has reversed'." The owner's scheme
   is that family with the exposure replaced by the antagonist's own seed rather than stepped down to zero, which is
   the direction 9.118 already points at, so it may need no new mechanism beyond the antagonist variant of the lowered
   reading.
2. **A fold under amendment item 37f**, where a positive loop with saturation can be bistable and the state after the
   fold "persists when the exposure is lowered: persistence without any slow node" (the same record, section 4.3).

Registered item 40 (5) reads the branch from rest and names as a registered limitation "a state only another history
reaches, such as an earlier dose or a stressor, which the model does not hold". The owner's scheme is a state another
history reaches, so on either carrier the reading is an amendment of the tested model and not a reading the
registration already admits.

## 3. The sign is open for this pair

From `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md`, section 2.4, written by a Fable pass on
5 December 2026 (the quotations are that record's):

- Whether the number of the benzodiazepine site changes under chronic exposure is disputed between laboratories, and
  the 2012 review concludes that "a general central downregulation or even consistent region-specific changes in GABA
  A receptor expression after chronic benzodiazepine use are not supported by the literature". The record's own
  reading: "for this receptor a node that stands for number alone would have nothing agreed to hold."
- The adaptation it holds best supported is uncoupling, "a decreased ability of benzodiazepines to enhance GABA-induced
  IPSPs", which the record calls a change of gain with no change of number, reversed within minutes by an antagonist.
- After stopping, binding and function "pass through it and are *above* control at day 4". A state that relaxes at one
  rate toward a set point cannot pass through it, so this needs a second slow state or two processes of different
  speed, and it is one laboratory's finding in one species.
- The review separates the two things the lowered reading would join: "tolerance and withdrawal symptoms may
  constitute separate entities".

So the slow quantity the first stage would leave behind for this pair is a coupling gain, not a receptor number, and
under a competitive antagonist with no agonist present an uncoupled receptor is less responsive, which on its own
predicts *less* signalling and not the surge the clinical label describes. Whether the scheme reproduces the clinical
fact therefore turns on which quantity the slow node holds and on its sign, which are questions R4 and R5 of the item
12 record, both open; the check to run first is the label-free sign check of the chronic-exposure record's section 9.1,
point 3, "acute against adapted against lowered at the D2 node", which that record puts before any build and whose
section 9.1 also records that the lowered family "flips signs at every adapted receptor".
R3, "whether mu and delta opioid enter on antagonist evidence alone", is the same question for the opioid case.

## 4. What is owed

With 9.118's build and not before it, the build waiting until after 21 January 2027: the carrier chosen, the sign
check of R4 and R5, and a Fable recheck of section 2 and section 3 of this record.
