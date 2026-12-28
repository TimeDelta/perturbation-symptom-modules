# Most learnable parameters of the physiology graph are removed: the working behind decision 9.191

Class: record. Recorded 27 December 2026. Append only.

What this is: the parameter inventory, the candidate list and the consequences behind the owner's ruling of
27 December 2026 that most of the physiology graph's learnable parameters go, the edge gates excepted, with
which others stay not yet clarified. The ruling itself, its date and the owner's words are in row 9.191 of
`docs/open_decisions.md`; this record carries the working, so that the row stays inside the
19,000-character ceiling of `tests/test_decision_log_integrity.py` (the owner, 21 December 2026: "just keep
moving reasoning to records").

**Provenance and model.** The ruling is the owner's, given in a claude.ai session on 27 December 2026. The
inventory in section 2 was first read on Opus and was wrong in one load-bearing place: it counted the
module support gates as a live block, which decision 9.158 (6) removed on 30 November 2026, and the owner
corrected it ("there aren't any module support gates any longer so you already failed the analysis"). It
also read the proposal as covering fixed structure and as covering all of it, which the owner corrected
twice more ("I meant except for the gates", "I mean learnable ones", "And I said MOST not ALL"). Section 2
as it now stands, and the candidate list of section 3, are a reading on Fable 5.2 of 27 December 2026 at
`cb278ac4`, against rows 9.158, 9.160, 9.167, 9.170, 9.181 and amendment items 37f to 37j. Nothing here is
a physiological claim and no literature was read for it: every count is from the study sheet's parameter
charts or from the shapes in `mechanistic_pathway_learning/models/`, and every candidate is quoted from the
registration or the decision log.

## 1. What the owner ruled, in their words

Across the session of 27 December 2026: the proposal was "removing most of the graph-level params and
sticking to the encoder and prediction head"; then "I meant except for the gates"; then "I mean learnable
ones"; then "And I said MOST not ALL"; then "I'm gonna rule this with the 'not all' part yet to be
clarified."

So what is ruled is the direction and one exception. What is not ruled is the rest of the exception list,
which section 3 lists as candidates for the owner to take one by one, under the standing rule that related
decisions are decided individually (`CLAUDE.md`, "Modelling").

## 2. Where the learnable parameters are

Counts from the study sheet's charts `12_parameter_count_as_built` and `12a_parameter_count_as_decided`
(`docs/study_sheet.md`, "Where the parameters are"), taken from the argument defaults in
`experiments/run_main_model.py` and the shapes in `models/`, on the v5 drug graph of 5 November 2026, with
no fitted model: N 49,834, R 28 relations, C 17 channels, D 32, M 8 modules, S 39 symptoms, F 162 feature
columns.

As decided before this ruling, with 9.158's growth built and the supports gone, the sheet puts the total at
"about 7,560 against 405,908 as built", with these blocks:

| block | count as decided | where it lives |
| --- | --- | --- |
| node gate `G, g` | F x D + D = 5,216 | encoder output gate |
| module attention, readout, links and leaks | 1,223 at 8 modules, 84 more each | prediction head |
| channel expansion `W` | C x D = 544 | encoder |
| relation gains | R x C = 476 | encoder, one gain a relation a channel |
| headrooms and affinity fallbacks | at most 22 + 45, class count open | physiology graph |
| entry gains | 1 entry relation x C = 17 | encoder |
| input weights | C = 17 | encoder |
| pH optimum and width per protein | 2 per protein with no measured optimum | physiology graph, 9.135, not built |

Two readings follow, and they are why the ruling's effect is not mainly a count. First, the sheet's own
sentence already holds: "the physiology is almost parameter-free and the head is almost all of the budget".
The physiology graph's own learnable blocks are the smallest in the table, bar the per-protein pH pairs,
whose number is not known until the optima are curated. Second, the blocks this ruling reaches are the ones
whose job is to absorb error that the sourced values do not explain, which is what decision 9.170 ranks them
by and what amendment item 37g's clamp rule exists to bound.

## 3. The candidates, for the owner to rule one by one

**Kept, ruled.** The edge gates of decisions 9.57 and 9.62. Decision 9.170 already holds that they "are
learned in any case and are never candidates", so this ruling leaves them where they were.

**Removed by the ruling, as the session reads it.** Each is a learnable value of the physiology graph that
a source bounds rather than states:

1. Amendment item 37g's affinities, "learned from the first build, inside their clamps", each started at
   its range's midpoint.
2. Amendment item 37h's occupancy split: an unsourced share "learned from the class median in log space
   with a per-drug offset and a soft clamp".
3. Amendment item 37j's plasma-binding share, which takes "the same replacement for the uniform fallback as
   the occupancy", and its offset per medication.
4. Decision 9.135's pH optimum and width learned per protein with no measured optimum, two per such
   protein; not built, so this removes a build rather than a parameter.
5. Amendment item 37f (4)'s "learned headroom per relation type as the fallback where no value is sourced".
6. The ambient levels learned inside their evidence ranges: serotonin at 0.7 to 2.8 nM, seeded at 1.4 nM,
   and the peptide receptor bands of item 37f's R8 ruling.
7. The encoder's per-node physiology blocks: `log_ph_sensitivity` and `ph_activity_width_logit`, two per
   compartment with a proton node, and `log_store_sensitivity`, one per calcium store.

**Not placed by the session; the "not all" the owner left open.** Three, with the reason each is unclear:

1. **The 476 relation gains.** They are per relation and per channel, not per edge or per node, so they sit
   on the encoder's side of the sentence the owner used ("sticking to the encoder and prediction head"). But
   amendment item 37f (7) keeps "unclamped gains" for the root-finder, and decision 9.97's option (c) has a
   relation gain learn the resting-Gs weight from the data, so fixing them reverses two rulings. Under the
   0.9 cap a fixed gain is also a chosen contraction, which `CLAUDE.md` classes as a numerical choice
   needing its own justification. Once per-edge saturation is built, the slope `K/(K + S0)` is sourced and a
   gain of 1 is the physiological reading, which is the record of 9 December 2026's position for several
   table rows (`docs/records/2026-12/grouped_learned_parameters_2026-12-09.md`).
2. **The per-pore conductances at `VM_c`.** The owner's own exception of 9 December 2026: "the
   no-learned-per-edge rule is about params that would apply to almost all edges. a few dozen conductance
   edges should be fine as long as they're constrained by sourced values." They are decision 9.170's first
   case.
3. **HTR1A.** Its published range and its depletion null disagree, and item 37g widened the clamp "to span
   the dispute rather than confining the learned value to the contradicted region", so 0.2 nM to 9 nM. Fixed
   at a point it would have to be fixed inside a disputed interval; the alternative item 37j already allows
   is to carry the spread and propagate it.

## 4. What the ruling does to the rows and items it touches

- **Decision 9.170** ruled on 25 December 2026 that the values learned per edge or per pair before
  9 December 2026, naming 37g's affinities, 37h's per-pair offset and 37j's offset per medication, "are
  tested under the criterion and not removed automatically, a failure coming back to the owner as a
  finding". This ruling removes most of them by rule instead, so that sentence is overtaken for whatever
  this ruling reaches, and the two need reconciling. Which parts of 9.170 survive depends on the exception
  list: with few candidates left, its threshold X, its scaled-support measurement on the v5 graph, its
  subset search and the exception to amendment item 52 (3) that its input-side leak needs may all fall away.
  The reconciliation is owed and is not made here.
- **Decision 9.167** stands unchanged. Its saturation constants are sourced and unlearned already, and
  9.170's ground for that, that "learning a measured value inside bounds would spend a parameter to move
  away from the measurement", is the same ground as this ruling's.
- **Decision 9.181**'s account of what "as initialized" holds changes: fewer of the frozen arm's values are
  random draws once these parameters are fixed at their sourced or seeded values, so what that arm measures
  moves with the exception list. Its amendment is owed before the folds are drawn and should be written
  after the list is settled.
- **The study sheet's parameter charts** `12a_parameter_count_as_decided` and `12b_effective_parameters`
  both show these blocks and both owe a redraw. Neither can be redrawn yet: the as-decided count of the
  physiology graph's learnable parameters is not determined until the exception list is, and a chart drawn
  now would state a count the ruling does not fix. The correction is therefore not clear-cut in the sense of
  `CLAUDE.md`'s rule on a text a landing makes untrue, and it waits for the owner rather than going in with
  this landing.

## 5. The risk the session recorded with it

The signal the removed parameters carried does not disappear; it moves to the edge gates, which stay
learnable. Decision 9.170 states the mechanism: a gate and a parameter on the same edge are "parallel to
first order", so where the gate multiplies that message alone the two changes are the same change. With the
parameter fixed, a constant set at the wrong end of its sourced range can be answered only by closing the
edge, and a thinly evidenced gate, by the design of `models/edge_gates.py`, "moves easily". A planted check
before the build would measure it: fix one constant at the wrong end of its range and count the closures of
planted-true edges against a run with the constant at its right end. This is the session's proposal, not a
ruling.

A second consequence, recorded and not ruled: decision 9.158 (20) reads each module's profile from the
settled response "before the channel expansion and before the output gate", so only parameters inside the
propagation move a profile. With the physiology graph's parameters fixed, a profile changes between epochs
only when an edge gate changes, plus the movement of a drug's winning level under 9.158 (5). That narrows
the cause of the churn that 9.158 (1) smooths and that (12) and (21) stop training on, and it bears on
questions 1 to 3 and 9 of `docs/drafts/growth_wiring_questions_2026-12-26.md`. Whether the narrowing is
wanted is the owner's: 9.158 (1) records that profiles changing between epochs is "the point".

## 6. The per-pore conductances are learned within their sourced bounds (added 28 December 2026)

**The ruling.** On 27 December 2026 the per-pore conductances at `VM_c` were the one block of 9.191 held back, the
owner answering "Delay. Tell me more". On 28 December 2026 they ruled it: **"Learn them within the bounds"**. So
that block joins the exception list and is learned, within its sourced bounds, rather than fixed by the build. Row
9.191's delay clause is replaced by the ruling; the 19,000-character ceiling of
`tests/test_decision_log_integrity.py` left the row 113 characters of room, which is why the delay's own wording
now survives only here and in `docs/decision_history.md`.

**It completes the owner's own earlier exception, rather than cutting across it.** Row 9.191 already quoted them, 9
December 2026, on this very block: "a few dozen conductance edges should be fine as long as they're constrained by
sourced values". "Within the bounds" is that condition again, so the two readings agree and nothing recorded on 9
December is overtaken.

**What it does to 9.170.** Section 4 above recorded that 9.170's threshold X, its scaled-support measurement on the
v5 graph and its subset search "may all fall away" once the exception list was settled, because with few candidates
left there would be nothing to rank. This ruling is the first entry on that list, so for this block they do not fall
away: they are owed. That changes the standing of the measurement this session reported as blocked on 28 December
(`docs/records/2026-12/two_measurements_blocked_2026-12-28.md`), which rests on the exception list being open. It
does not unblock it: HTR1A is still unplaced and the rest of the list is unruled, so the candidate set is still not
fixed.

**A condition the ruling does not itself meet.** 9.170's test (1) admits a parameter as a candidate "only when a
source bounds it". A conductance edge with no sourced bound therefore cannot be learned under that criterion, and
the ruling cannot supply the bound. How many of the conductance edges at `VM_c` carry one is **not established
here**, and no count is written into the repository for it: a figure of 58 edges was relayed to this session and is
not verified, and verifying it needs a built graph, which this container does not hold.

**Literature relayed with the ruling and deliberately not recorded.** Measured conductance values for sodium in
substantia nigra somata, a per-class contrast between dopaminergic and GABAergic neurons, and a modelling value for
astrocyte Kir4.1 were relayed to this session with their citations. None is written into this record or anywhere
else in the repository, for two reasons. Turning a source into a claim is research, which runs on Fable, and this
session is on Opus (`CLAUDE.md`, "Models"). And the relay itself said the quotations came from abstracts and
open-access text "as a search returned them, not re-read at the publisher". A Fable pass owes the reading before
any figure of this kind is committed or a bound is written on an edge.

**9.191 is not closed by this.** HTR1A remains unplaced, the rest of the exception list is unruled, and the study
sheet's charts `12a_parameter_count_as_decided` and `12b_effective_parameters` still cannot be redrawn, for the
reason section 4 gives: the as-decided count is not determined until the whole list is. The amendment registering
which parameters are learned stays owed and takes its number when it is written.
