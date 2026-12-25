# Amendment item 54: the intellectual disability loss weight (drafted 25 December 2026, registered 25 December 2026)

**Status.** **Registered on 25 December 2026 as amendment item 54**, on the owner's "looks good. preregister it".
The readings R1 to R6 below were put to the owner in this document and registering it took them as confirmed; R1,
a rule recomputed per run rather than a fixed 0.0854, is the one that decides the item's form. No `Amends:`
trailer and no entry in `configs/registered_rules.json`, following item 12, whose weight sits in the
preregistration without one; whether it should gain one is still open for the owner.

**What it was written from.** `main` at commit `0e5195d2`, fetched and read 25 December 2026. I read decision 9.61 in
full, decisions 9.58 and 1.1, amendment items 12, 12a, 12b, 12c and 12d (the only registered loss weight and the
precedent this item follows), item 51, `configs/registered_rules.json` (fifteen rules) and the
`minimum_positives_to_score` entry with its correction of 23 December 2026. I measured the construct sizes myself on
`data/releases/v0.5/evidence_full/evidence_records.parquet`. I did not read the model source, under the owner's
standing rule of 15 December 2026 that the code is never the most up-to-date thing.

**Item number.** 54. On `main` at `0e5195d2` the registered items are 1 to 53 and 55 to 57, so 54 is the one gap in
the sequence, and it is the number this item was earmarked for when 9.61 was ruled. Several sessions register at the
same time, so the number is re-read immediately before the registering commit.

---

## The item as it would be added to `docs/preregistration.md`

Amendment, [date of registration], written before any lockbox run and before the held-out set has been drawn
(decision 1.1 is open).

**54. Intellectual disability's contribution to the training objective is scaled to a median construct's, by a rule
computed on the table each run trains on and not by a fixed number** (decision 9.61, the owner, 23 December 2026,
choosing option (c) of that row: "keep them and weight the construct's loss share to that of a median construct").
Decision 9.61 holds the ruling and is the authority for this item. **[R1, R2, R3]**

**a. Why.** Intellectual disability was separated from cognitive impairment under decision 9.58 so that a merge of
the two would be an output of the model and not an input. Separating it made it the largest construct in the table.
Measured on release v0.5 on 23 December 2026: **1,815 kept label pairs of 9,834, 18.46 per cent of the table**, about
twice cognitive impairment's 890, and **848 perturbations carry it as their only label, 30 per cent of the 2,805**.
Decision 9.61 recorded 1,620 pairs and 734 genes on the v5 tables of 16 October 2026; the figures above replace those
and are the ones the ruling was made on. The objective therefore takes nearly a fifth of its labelled signal from one
construct, while the macro average gives that construct one share of forty-two. The owner ruled that the genes stay
and the share is scaled, rather than the genes being dropped (option (b)) or the construct held out (option (d)).

**b. The rule.** For intellectual disability, the per-record loss weight of every one of its labelled positive pairs
is multiplied by

> w = (the median kept-positive count over the other constructs) / (intellectual disability's kept-positive count)

computed on the table the run trains on, taken over the constructs admitted by `minimum_positives_to_score`, and
written into the run's provenance with the two counts it came from. On release v0.5 the median is 155 and the count
1,815, so w is 0.0854, and the construct's share of the weighted objective falls from 18.46 per cent to 1.90 per cent.
The multiplier applies to the construct's labelled positives only. **[R4, R5]**

**c. What this does not change.**
- **The likelihood's form.** `label_likelihood` stays `positive_unlabelled` and every pair is still counted once at
  its code length. This item reweights that objective for one construct; it does not alter how a pair's code length
  is computed, and it is not a second likelihood.
- **The per-record weights already registered.** The multiplier composes with the grade weights and with the Open
  Targets class weight of items 12 and 12a, rather than replacing them. A pair keeps whatever weight its grade and
  class give it, scaled by w.
- **Scoring.** The macro average, `minimum_positives_to_score` and the floor rule are untouched. Intellectual
  disability is still scored, still with one share of the macro average, and no scored row is reweighted. Item 12b's
  distinction holds: this prices a construct in training and does nothing to how its labels are read in the lockbox.
- **The perturbation set, the leakage groups and the draw.** All 848 perturbations stay in the set and stay trainable.
  Nothing is withheld, so none of item 12c's "never scored" machinery applies, and decision 1.1's draw is not moved.
- **The symptom list.** Item 51's list of forty-two constructs is unchanged, and the coarse list stays a secondary
  descriptive reading.

**d. Why a rule and not a number.** Item 12 registered a loss weight as a fixed 0.45 and item 12a records what
happened: recomputed on a later table the agreement behind it fell from 0.7606 to 0.6418, which would have given 0.35,
and item 12d records that four constructions were tried and none returned the original figure. A fixed multiplier for
this construct would go the same way, because both of its inputs move with every rebuild: the fine rebuild owed under
9.58 and the rebuilds owed under items 48 and 49 all change the counts. A rule recomputed per run states the intent
the owner ruled on, which is parity with a median construct, and stays true across rebuilds; a number states a
snapshot of the December table. **[R1]**

**e. The limitation, registered with the rule.** This prices a construct by its size and not by the quality of its
evidence. Intellectual disability's pairs are not weaker than another construct's, pair for pair: HP:0001249 is among
the most annotated terms in HPO for monogenic disease, which is why the construct is large, and decision 9.61 records
that this is the size of the construct and not a mapping error. So the rule down-weights good evidence for being
plentiful, and it is registered as what it is: a guard on one construct dominating the objective, not a judgment that
its labels are less reliable. The alternative reading, that a construct's share should follow its evidence quality,
would need a different construction and is not registered here. **[R6]**

**f. What stays open and is deliberately not registered here.**
- **Any other construct.** The rule names intellectual disability alone. No general rule is registered for a
  construct that becomes large later, and none for the opposite case: anhedonia holds one kept pair on release v0.5,
  below the floor of five, so it is not scored at all, and nothing here up-weights a thin construct. **[R3]**
- **The merge the construct exists to test.** Decision 9.58's question, whether the data merges intellectual
  disability with cognitive impairment, is read from the fitted model's module-to-symptom structure. Scaling the
  training share changes what the fit sees and so could change that reading; the item states this rather than
  claiming the reading is unaffected.
- **Whether the weight is needed at all once the fine rebuild has run.** The counts above are release v0.5's. If a
  later table brings the construct closer to the median, w rises towards 1 by the rule itself and no decision is
  needed.

**g. Outcome-blindness.** Registered before any lockbox run and before the draw, decision 1.1 being open, so no
confirmatory result existed to see. This matters more here than for most items: the multiplier changes what the model
is fitted to, so registering it after a draw would be outcome-aware.

---

## The readings, for the owner to confirm

- **R1. A rule rather than a fixed number.** The owner's words are "weight the construct's loss share to that of a
  median construct", which names a target and not a figure. I read that as a rule recomputed per run. The
  alternative is to register 0.0854 now, as item 12 registered 0.45. I recommend the rule, because item 12a is the
  record of a fixed weight not surviving the table it was measured on. The owner may prefer the number, which is
  simpler to assert in a test and fixed for the confirmatory run whatever the rebuild does.
- **R2. "A median construct" means the median kept-positive count over the other constructs.** On release v0.5 the
  median is 155 whether or not intellectual disability is counted, so this reading does not bite today; it is fixed
  here because it could on another table. The alternative is the median over all forty-two, including the construct
  being scaled.
- **R3. The rule covers intellectual disability alone.** 9.61 is a row about one construct and option (c) is worded
  for it. Generalizing it to any construct above some share would be a wider change, and the thin-construct case is
  left alone. The owner may want one general rule instead, in which case this item should not be registered as it
  stands.
- **R4. The multiplier applies to labelled positives.** The positive-unlabelled likelihood also prices unlabelled
  pairs and evidenced negatives. I read "the construct's loss share" as what its own labels contribute, so the
  multiplier is on its positives. Whether a construct's unlabelled or negative terms should scale with it is a
  separate question, and nothing in the ruling touches it.
- **R5. It composes with the existing weights rather than replacing them.** A grade-A pair of this construct keeps
  grade A's weight, scaled by w. The alternative, setting the construct's records to a flat weight the way item 12
  sets the Open Targets class to 0.45 whatever its grade, would discard the grade distinction inside the construct.
- **R6. Registering the limitation.** Item 12 registers its limitation with its number, and I have followed that.
  The owner may think the limitation overstated: on another reading a construct that supplies a fifth of the signal
  while taking a forty-second of the score is simply mis-weighted, and the rule corrects that rather than penalising
  good evidence.

## For the commit that registers it (once the readings are confirmed)

- It is a commit that acts on a session's reading of the owner, so under the rule of 13 November 2026 it is shown to
  the owner and pushed only after they confirm.
- Re-read `docs/preregistration.md` on `main` immediately before numbering: several sessions register at once, and
  54 is a gap rather than the end of the sequence.
- The status cell of 9.61 needs a uniquely anchored replacement, not a rewrite of the row, saying the weight is
  registered as item 54; the row currently reads that the amendment is owed by a session.
- Whether `configs/registered_rules.json` gains a sixteenth rule is a question for the owner and is not assumed here.
  The fifteen rules hold values a run reads; this is a rule for computing one, which is closer to item 12's weight,
  and item 12 sits in the preregistration without a registered-rules entry. If it does gain one, the commit carries
  an `Amends:` trailer and the study-sheet diagram that declares `configs/registered_rules.json` will need its line.
- The generators under "Documents" in `CLAUDE.md`, run in a second commit after the change to
  `docs/open_decisions.md`, then `pytest tests/test_documentation_process.py -q` and the full suite. The pages must be
  regenerated one generator at a time from a clean tree, or four of the six carry a `-dirty` provenance stamp.
