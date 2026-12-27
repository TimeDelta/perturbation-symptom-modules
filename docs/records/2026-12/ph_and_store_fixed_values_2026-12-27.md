# The pH and calcium-store blocks under decision 9.191: what stands in place of each learned value

Class: record. Recorded 27 December 2026. Append only.

**Filing note.** This is a Fable pass (Fable 5.2, `claude-fable-5-2`, no fallback) for decision 9.191, started on the
owner's answer "Put each to a fable pass please". It was asked one question of three blocks of learned values: if
the value is no longer learned from the labels, what does the physiology lose, and what should stand in its place, a
sourced point value, a sourced range propagated through the calculation, or keeping it learned. The blocks are (a)
decision 9.135's pH optimum and width per protein, (b) the encoder's per-compartment pH sensitivity and pH-activity
width, (c) the per-store calcium sensitivity. **It finished**: each block has a recommendation and its cost. It rules
nothing and edits no other file of the repository. The repository was read at `3eb2d8f4` as the brief states; the
checkout holds no `.git` directory, so that hash is the brief's and was not checked here.

**What kind of claim each sentence is.** A quotation from a source carries its address, saved copy and SHA-256 in
section 5. A reading of the repository carries `path:line` and a short exact quotation. Numbers marked "measured
here" were computed on 27 December 2026 from the saved files of section 5, on model and database files, **not on any
built graph release**; their runs are named in the progress log beside this record
(`ph_and_store_fixed_values_2026-12-27.progress.md`). Anything else is marked "needs further sourcing". The saved
pages are in `data/raw/public_pages/ph_and_store_fixed_values_2026-12-27_pages/` (not in git, as `data/raw/` is not).

## 0. The three recommendations in one place

| Block | Is it a physiological quantity? | Recommendation | Is calibration learning? |
|---|---|---|---|
| (a) pH optimum and width per protein | Yes | **Sourced point value where a protein has one** (human, else the same protein in another vertebrate). **No pH weight at all for a protein with neither**, flagged, with the sourced spread of optima reported as the limit. The learned pair is dropped. | not applicable |
| (b) per-compartment pH sensitivity | No, as coded: a unit conversion | **Not learned. Set once by calibration over all training perturbations and frozen**, registered with its target as a stated assumption | **No**, with two conditions (section 2.3) |
| (b) per-compartment pH-activity width | Yes | **Fixed at the sourced 1.5**, the range 0.7 to 2.8 propagated as a second and third run, not learned | not applicable |
| (c) per-store calcium sensitivity | No, as coded: a unit conversion | **Not learned. The multiplier stays off as it ships; where it is switched on, calibrated once over all training perturbations and frozen** | **No**, same conditions |

## 1. Block (a): decision 9.135's pH optimum and width learned per protein

### 1.1 What is ruled, and what 9.191 does to it

Row 9.135 (`docs/open_decisions.md:256`) holds three steps for an enzyme's pH curve: the human protein's measured
optimum; failing that "the same protein measured in another species"; failing that "an optimum and a width learned per
protein and shared across every compartment the protein acts in", the optimum started "at the mean resting pH of the
compartments the protein appears in". Decision 9.191 (`docs/open_decisions.md:301`) places the third step under its
ruling, and its record says of it "not built, so this removes a build rather than a parameter"
(`docs/records/2026-12/learnable_graph_parameters_2026-12-27.md`, section 3, item 4). Decision 9.170
(`docs/open_decisions.md:280`) says what a parameter outside the learned set does: it "stays at the value it starts
from, its sourced value where one is sourced". Read literally, an uncurated protein would then sit for good at the
mean resting pH of its compartments, with a width whose start "wait[s] for the curation pass" and is not ruled.

### 1.2 The two counts the brief asked to be verified

- **"15 of 31 non-lysosomal enzyme classes".** It cannot be verified from the repository. The phrase stands in row
  9.135 and in `docs/item37_rulings_draft_2026-11-13.md:1842` and nowhere else as a statement, and an earlier pass
  already recorded that "Neither pass found a record of how the 15-of-31 was counted" and that it was "entered in
  commit `fac771ef` (20 November 2026), with no list of the classes"
  (`docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.md:487-491`). I found no list either. What can be
  set beside it, from the model's own proteins: the curation pass counted, of the 252 Human-GEM proteins with a
  parsed UniProt optimum, those with an "optimum 0.5 or more from the resting pH of a compartment the protein sits
  in: 95 by UniProt's experimental compartments, 134 by Human-GEM's placements of its reactions, 149 by either"
  (`docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md`, section 1), which is 38% to 59%. Measured here on
  the same UniProt comments (script parse, 250 of 262 parsed): the stated optima have a median of 7.50, quartiles 6.50
  to 8.00, a tenth to ninetieth percentile of 5.29 to 8.75, and 30% lie within 0.5 of 7.2. So the direction and rough
  size of "15 of 31" hold on a larger, listed set, but the figure itself stays an unaudited statement.
- **"71 BRENDA rows over 25 EC numbers, median 1.47".** Also not verifiable. It is read at
  `mechanistic_pathway_learning/models/linear_response_encoder.py:448-450`: "a Fable pass of 20 November 2026 read 71
  BRENDA pH-range rows over 25 EC numbers and found a median w of 1.47 (interquartile range 1.06 to 1.82), and 0.7 and
  2.8 are their tenth and ninetieth percentiles". The curation pass searched for the rows and found them "Not
  traceable from what is in the repository" (its section 7); I searched the same phrases again and found no file
  holding the 71 rows or how each range became a width. The same pass read widths narrower than this: "9 measured
  values from 4 proteins, median 0.78", and 21 values with unassigned isozymes at "median 0.98, 0.60 to 2.24".

### 1.3 How far curation can reach (measured here, on the model file)

The model file is Human-GEM v2.0.1 `model/genes.tsv`: 2,848 gene rows, 2,839 distinct UniProt accessions. Each step
below is a count or a sample estimate; none is a curated value, and every row would still need its second source
under the standing rule on manual curation.

| Step | Proteins reached | Running share of 2,839 | How it was counted |
|---|---|---|---|
| 1. Human protein, UniProt pH comment | 262 | 9% | UniProt reviewed entries with a pH-dependence comment, joined by accession. Reproduces the curation pass's 262. 253 carry "Optimum pH ... number" wording; 46 have no EC number (the curation pass: "mostly transporters") |
| 2. Same protein in another vertebrate, UniProt pH comment | +135 | 14% | Non-human reviewed vertebrate entries with a pH comment whose primary gene symbol equals a Human-GEM symbol that has no human comment (132 with numeric wording; mouse 55 entries, rat 46, bovine 16, pig 8, chicken 7). **Gene symbol is a proxy for orthology, not an orthology call**, so this is a ceiling for the step until each pair is checked |
| 3. BRENDA human row that is not an assay pH and carries the protein's own accession | about +294 (147 to 537) | 24% (19% to 33%) | Sample: 40 proteins drawn at random from the 1,680 that have neither comment and a complete EC number; 7 of 40 qualify (Wilson 95% interval 0.09 to 0.32) |
| 4. BRENDA human non-assay row under the protein's EC number, isozyme not assigned | about +840 (591 to 1,089) in place of step 3 | 44% (35% to 52%) | 20 of 40 (0.35 to 0.65). **Each such row needs its paper read to decide which human isozyme was measured**; the earlier pass found that "The EC number is the wrong key" |
| 5. As step 4, or a non-assay row from a listed mammal | about +1,134 (874 to 1,343) in place of steps 3 and 4 | 54% (45% to 61%) | 27 of 40 (0.52 to 0.80). Same caveat, with the orthologue caveat added |
| Not reachable by any of these | at least 762, and 8 of 40 of the rest | at least 27%, and by the estimate about 46% | 762 proteins have no complete EC number and no comment, so no BRENDA table can be looked up for them. In the sample, 8 of 40 proteins had no non-assay row from any organism |

Two things the table shows. First, **without reading papers one protein in seven can get a sourced optimum**; with
BRENDA rows that name the protein, about one in four. Second, **reaching half is a different kind of work**: about
840 to 1,130 proteins whose row has to be assigned to an isozyme by reading the paper, at the pace the curation pass
reported for its first tranche (29 proteins, two rounds, with 13 still resting on one source). In the 35 BRENDA tables
read here, 429 of 1,215 rows (35%) are "assay at" rows, which are an assay pH and not an optimum; the curation pass
found 39% in its 70 tables.

How good is a value from another species? Not measured here. The earlier pass found no systematic comparison and six
single-enzyme cases: "three agree, two differ, one agrees roughly"
(`docs/records/2026-12/ph_optimum_isozymes_and_brenda_2026-12-07.md`, finding 6). So step 2 is ruled and reachable,
and its error is unsourced: needs further sourcing.

### 1.4 What happens to the rest, plainly

About half the enzymes, and at least a quarter of them with certainty, will have no sourced optimum whatever the
effort. For those, with the learned pair gone, there are three things the model could do. None is a repair of the
defect; they differ in what false statement each makes.

1. **The fixed start value** (9.170 read literally): the mean resting pH of the protein's compartments. For a protein
   in one compartment this is exactly the defect row 9.135 ruled is to be repaired: the curve is centred on the
   compartment's resting pH. For a protein in compartments of different resting pH (the curation pass counts 205 such
   proteins by experimental location) it is worse than the defect in one respect: the mean sits away from every
   compartment, so the protein takes a constant discount in each. Arithmetic, mine: a protein in the cytosol (7.2) and
   the lysosome (4.7) gets a centre of 5.95, 1.25 from both, and a weight of exp(-(1.25/1.5)^2) = 0.50 in both at the
   seeded width, or 0.04 at the lower bound of 0.7. No source says such a protein works at half rate everywhere.
2. **No pH weight** for a protein with no sourced optimum: weight 1, the row flagged "pH response not sourced". The
   earlier pass described this option as one that "makes no false claim about where its optimum lies, at the cost of
   treating it as insensitive, which is also a claim" (`ph_optimum_isozymes_and_brenda_2026-12-07.md`, section 4.3).
3. **Keep the pair learned** for these proteins as the exception to 9.191.

On option 3, the repository's own controls already bear on it, on planted worlds only ("Nothing here is measured on
v5"): "with the head's gates free, no protein in any arm, world, seed or head has a centre located to within 1 pH
unit"; on the labels the brief asked for "the fit does no better than not moving, in every group"; and in the world
with no optimum planted "the centre is taking up the planted gain differences"
(`docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md`, section 0, answers 2 to 4). The owner's own words
in the row are "even i'm skeptical of it". So what the physiology loses by dropping the learned pair is, on the
evidence in the repository, a value the labels were not shown to be able to find, and that on small worlds built to
favour finding it. That is not proof it would fail on v5.

One more fact narrows the difference between options 1 and 2. As built, the pH sensitivity is never calibrated, so
"in a run the sensitivity keeps its starting value and the ceiling is inert" (`linear_response_encoder.py:1505-1506`).
While that holds, a centre acts only as a constant factor per protein and compartment, and for a one-compartment
protein centred at rest that factor is 1: options 1 and 2 are then the same model for those proteins, and differ only
for the multi-compartment ones, where option 1 adds the unsourced discount.

### 1.5 Recommendation for block (a), and its cost

**Drop the learned pair. A protein with a sourced optimum (human, else the same protein in another vertebrate) takes
it as a point value. A protein with none takes no pH weight and is flagged, instead of being frozen at the mean
resting pH.** The spread of sourced optima is reported with the result as the size of what is not modelled: on the
model's own 250 parsed human values, a mean absolute distance of 1.06 pH units from 7.2 (measured here; a script
parse, which the curation pass warns "misses a second value in the same sentence"). A sourced range propagated per
protein is not recommended as the main run, because for an uncurated protein the only range available is that of all
enzymes, which is as wide as the pH scale the weight acts on (tenth to ninetieth percentile 5.29 to 8.75); it fits a
robustness run in which the uncurated centres are drawn from that spread.

For the width of a curated protein with no measured width (the curation pass: "4 proteins of 29 have one"), the same
logic gives the sourced point 1.5 with 0.7 to 2.8 run beside it (section 2.4), until more widths are read.

The cost, in the owner's terms:

- **The defect of 9.135 is repaired for about one enzyme in seven now, one in four with BRENDA's accession rows, and
  for no more than about half at any effort.** For the rest it is not repaired; it is replaced by a declared absence
  of pH response. That is a retreat from "the centring is a defect and is repaired", and it is the owner's to accept.
  It departs from 9.170's sentence that an unlearned parameter keeps its start value, so it needs a ruling of its own.
- The option not recommended, the frozen mean, keeps 9.170's sentence and puts a constant unsourced discount on
  every multi-compartment enzyme without an optimum.
- The curation is the whole of the repair. The questions the curation pass left for the owner (its section 10: how
  far stage 2 goes, the BRENDA release, substrate- and direction-dependent optima, how a width is read) now decide
  the block, not a fallback behind it.
- Two questions the row leaves open still decide what a curated optimum does: "whether the weight is rescaled to 1
  at rest, whether the deviation term is made live". Without the first, the nine tranche proteins with alkaline
  optima are, in the curation pass's words, "nearly off at rest".
- Needs further sourcing: the error of an orthologue's optimum; the isozyme of each BRENDA row under steps 4 and 5;
  UniProt's licence was not re-read here (its help page returned the site's script fallback; `docs/data_sources.md:62`
  records CC BY 4.0); BRENDA's is recorded as verified at `docs/data_sources.md:18` ("CC BY 4.0, verified at the page
  the shipped README points to") and was not re-read.

## 2. Block (b): the per-compartment pH sensitivity and pH-activity width

### 2.1 What the code says

The weight is `w_pH = exp(-(delta pH / width) ** 2)` with `pH = resting pH - log10(1 + sensitivity * deviation)`
(`linear_response_encoder.py:427`). Two parameters per compartment with a proton node are built: `log_ph_sensitivity`,
started at zero (`:956`), and `ph_activity_width_logit` (`:962-963`).

On the sensitivity the comment block reads: "The sensitivity is learned per compartment because the model's
deviations are in arbitrary units, and PH_SENSITIVITY_TARGET_ARGUMENT is what calibrate_ph_sensitivity sets the
argument's root mean square to on the batch it is given, since an uncalibrated sensitivity against deviations of
order 1e-11 would leave the weight at exactly 1 with no gradient" (`:421-424`). The calibration's docstring: "The
model's deviations are in arbitrary units set by the input magnitudes and the gains, so there is no scale to derive
one from" (`:1502-1503`). And `graph/compartment_ph.py:50-51`: "Converting a deviation to pH units would need the
resting proton concentration per compartment and a scale from the model's arbitrary units to molar".

### 2.2 Is the sensitivity a physiological quantity?

**As coded, no. It is a unit conversion**, and the code says so three times. The parameter never appears alone: only
the product `sensitivity * deviation` enters, read as "the fractional change in [H+]" (`:1490`). Its job is to turn a
number in the propagation's units into a fraction of the resting proton concentration.

There is a physiological quantity behind that conversion, and it is measured: how far a compartment's pH moves for a
given proton load, the buffering power. In rat medullary neurons "Intrinsic buffering power (betaint) was the same in
neurons from all regions (46 mM/pH U)" (Ritucci et al. 1998, abstract); in rat dorsal vagal neurons "Intrinsic
intracellular buffering power was 18 mM per pH unit" (Trapp et al. 1996, abstract); in snail neurones "the mean value
for beta i was 10.4 +/- 0.6 mM" (Szatkowski and Thomas 1989, abstract). All three were read as abstracts only. But a
buffering power converts a proton load in mM into a pH change, and the model holds no proton load in mM: its proton
deviation is a number without a molar scale. So the sourced quantity cannot be put in the sensitivity's place as the
model stands. That it could be, once the state has units, is the point of section 2.5.

Two consequences of its being a unit conversion:

- **A unit is one number, and the code calibrates one per compartment.** A conversion from the model's units to a
  fraction of rest has no reason to differ between the cytosol and the mitochondrion. Calibrating each compartment
  to the same root mean square (`:1512-1514`) does more than convert units: it makes every compartment's typical pH
  shift equal by construction, and so removes whatever difference the propagation computed between a compartment the
  perturbations move a great deal and one they barely touch. That difference is physiology the graph did compute.
  Whether the per-compartment deviations differ by a little or by orders of magnitude on v5 is not measured.
- **The target is a physiological statement with no source.** `PH_SENSITIVITY_TARGET_ARGUMENT = 0.5` (`:434`) says
  the training perturbations move a compartment's proton concentration by a root mean square of 50%. Arithmetic,
  mine: +0.5 is a shift of -0.18 pH units and -0.5 a shift of +0.30. For scale, the one abstract read that reports
  shifts gives activity-evoked falls of "0.05-0.2 pH units" for tonic firing and "0.3", "0.33" and "up to 0.5 pH
  units" for strong stimuli in rat dorsal vagal neurons (Trapp et al. 1996), so 0.5 is not out of range, and sits
  toward the strong end. At the seeded width of 1.5 those shifts give weights of 0.986 and 0.960: **even calibrated,
  the ceiling changes a typical node's throughput by 1% to 4%**, and by 6% to 17% at the lower width bound of 0.7.

### 2.3 Is calibration learning under decision 9.191?

**No.** Three readings of the repository support it:

- It reads no label and takes no gradient. `calibrate_ph_sensitivity` runs under `torch.no_grad()` on a settled
  state (`:1510-1514`); its twin for the stores is called once, before the first step, on the response to the first
  training batch (`experiments/run_main_model.py:2971-2979`). Decision 9.191 removes values "learned" where the
  alternative is "fixed at what their sources give"; the ground it quotes is that "learning a measured value inside
  bounds would spend a parameter to move away from the measurement". A calibration spends no parameter on the labels.
- The owner has already drawn this line once. Decision 9.170's support is computed from the training perturbations,
  and the row records the owner's words that it "is based on the sourced perturbations, etc. (not the output but the
  input) so it's not completely unpinned by the labels". A calibration is the same kind of quantity: a statistic of
  the inputs.
- It does not track the outcome. Nothing in it can move toward a better fit.

**But it is not sourcing either, and two conditions make it clean:**

1. **It must be computed once over all training perturbations, not on the first batch.** As wired for the stores it
   uses `train_indices[: arguments.batch_size]` (`run_main_model.py:2975`), so the frozen value would depend on batch
   size and on which perturbations happen to come first, and would differ between the seven folds. Decision 9.170
   ruled the same question for its support, "Once, over all", on the ground that otherwise "the seven fits would be
   seven different models". The same input-side leak 9.170 accepts comes with it and should be stated with it.
2. **Both docstrings end "then let training move it"** (`:1500`, `:1538`). As written, calibration is an
   initialisation of a learned parameter. Under 9.191 the parameter becomes a buffer set once; the docstrings, the
   comment at `:421-424` and `graph/compartment_resting_ph.py:17` ("so the sensitivity stays learned") go stale in
   the same commit.

A third fact is not a condition but has to be decided: **the pH calibration has no caller.** "no trainer code calls
it ... so in a run the sensitivity keeps its starting value and the ceiling is inert" (`:1504-1506`); row 9.75 has
carried this since October as "the inert pH ceiling ... a registered-model matter". So "the value it starts from" is
a sensitivity of 1 against deviations the code puts at "order 1e-11", and 9.170 read literally freezes the ceiling
off for good. Removing the learning therefore forces the choice the row has left open: wire the calibration, or
accept that compartment pH does nothing in the model.

### 2.4 The width

The width is a physiological quantity: "the pH distance from the optimum at which activity falls to 1/e"
(`:445-446`). Its three numbers are stated as sourced (seed 1.5, bounds 0.7 and 2.8) and their rows cannot be traced
(section 1.2). Under 9.170 it stays at 1.5. What is lost by not learning it is small on the repository's own account:
it is one number shared by every enzyme of a compartment, "the fallback for enzymes with no sourced curve" (`:447`),
and under the recommendation of section 1.5 an enzyme with no sourced optimum takes no pH weight, so the
per-compartment width would then apply to nothing but curated enzymes that lack a measured width. The honest
treatment of its uncertainty is the range: run at 1.5, and report 0.7 and 2.8 beside it. The narrower widths the
curation pass read (median 0.78 to 0.98) say the lower end deserves the second run more than the upper.

### 2.5 What changes if the state is a fraction of rest

Row 9.118 rules that a receptor node's state "stays a **fraction of rest**" (the owner, 24 December 2026: "Keep the
fraction"), and row 9.110 records that "with the input weight fixed at 1 and the seed given as a fraction of activity
(a knockout is -1), the field is a fractional deviation". The brief's background adds that the owner answered "Not
learned, plus a learned-gains arm" for the relation gains, entry gains and input weights; I did not read that answer
in the repository and report it as the brief's. If the proton node's deviation is then a fraction of rest, the
"arbitrary units" reason falls away: the product in `:1490` is already a fractional change in [H+] and **the
sensitivity is 1 with nothing to calibrate**. Two cautions. As built the input weight starts at
`-0.5 * math.log(propagation_channels)` in the log (`:1168`), which is not 1, so this is the decided state and not
the built one. And a fractional proton deviation from a propagation with no buffers in it would overstate pH shifts,
which is where the buffering powers of section 2.2 would enter as sourced constants: needs further sourcing, and a
design, before it is claimed.

### 2.6 Recommendation for block (b), and its cost

**Neither parameter is learned. The width is fixed at the sourced 1.5, with 0.7 and 2.8 run beside it. The
sensitivity is set by calibration, once, over all training perturbations, frozen, and registered with its target.
Calibration is not learning under 9.191.** When the fractional state is built, the calibration is dropped for a
sensitivity of 1.

The cost, in the owner's terms:

- The size of the pH effect is then set by a convention (the target 0.5), not by a source and not by the data. The
  result should say so, and a second target would show how much rests on it.
- The pH calibration has to be wired, which makes the registered pH ceiling live for the first time. That changes
  the registered model's behaviour and is an amendment, not a tidy-up.
- Per-compartment calibration erases real differences between compartments in how far perturbations move their pH.
  **One question for the owner inside this block: one conversion factor for all compartments (the pure unit
  conversion, which keeps those differences) or one per compartment (as coded).** I lean to one factor, and would
  not choose before the per-compartment root mean squares are measured on v5, since a compartment whose deviations
  are orders of magnitude smaller would simply stay inert under a single factor.
- What is given up by not learning the sensitivity: the model's only way to find from the labels that pH matters
  more or less than the convention says. With the weight at 0.96 to 0.99 for a typical perturbation, that is a small
  thing to give up.

## 3. Block (c): the per-store calcium sensitivity

### 3.1 What the code says

`w_store = max(0, 1 + sensitivity * store deviation)` on the reactions that draw on a store, "linear because release
rises with luminal calcium until the store is empty, which is the floor" (`linear_response_encoder.py:438-440`). "The
sensitivity is learned per store and calibrated as the pH one is, for the same reason: deviations in arbitrary units"
(`:442-443`). One parameter per store, started at zero in the log (`:982`); `STORE_SENSITIVITY_TARGET_ARGUMENT = 0.5`
(`:444`). The multiplier is off by default (`experiments/run_main_model.py:2214`, `default=False`), as row 9.75 says:
"whether the multiplier earns its parameters is a measurement, not a claim, so it ships off". Unlike the pH one, its
calibration is wired (`run_main_model.py:2971-2979`).

### 3.2 Is it a physiological quantity?

**As coded, no: the same unit conversion**, by the code's own sentence. The physiological statement is in the form,
not in the parameter: release is proportional to store content and stops at empty. The repository's one source for
that is Gillespie and Fill 2008, quoted at `graph/calcium_stores.py:9-10`: the unit current of a release channel "is
defined by luminal [Ca2+], permeable ion composition and concentration, and pore selectivity and conductance". I did
not re-read that paper; the quotation is the repository's.

In a fractional state the conversion is again 1, and here the form itself says so: the floor "an empty store
releases nothing" is reached at `1 + sensitivity * deviation = 0`, and an empty store is a deviation of -1 of rest,
so the form is self-consistent only at a sensitivity of 1. Any other value puts "empty" somewhere a store is not
empty.

What a learned per-store value could have carried, and what is lost: a real difference between the four stores
(endoplasmic reticulum, mitochondrial matrix, intermembrane space, endolysosome) in how steeply release follows
content. No source in the repository gives such a difference: needs further sourcing. And the module states its own
limit: "with the store pool propagating, this multiplier is the second-order term" (`calcium_stores.py:28`).

The target carries the same kind of unsourced statement as the pH one, and a stronger one: a root mean square of 0.5
with a floor at -1 says a perturbation two standard deviations out empties the store.

### 3.3 Is calibration learning?

**No**, for the reasons of section 2.3, with the same two conditions, and the first is live here because this
calibration does run: it is taken on the first training batch of a fresh run, so today's value depends on batch size
and order.

### 3.4 Recommendation for block (c), and its cost

**Not learned. The multiplier stays off, as it ships. Where a run switches it on, the sensitivity is calibrated once
over all training perturbations and frozen; when the fractional state is built it is 1.**

The cost, in the owner's terms:

- Nothing changes in the default model: the block is off, and 9.191 removes a parameter that no registered run
  trains. The count for the parameter charts is zero for this block.
- Row 9.75's open item, "whether `--calcium-stores` earns its parameters, which needs a training run", changes
  meaning: with no parameter left to earn, the question becomes whether the fixed multiplier improves anything, and
  it can be asked with the multiplier on against off.
- What is given up: per-store differences in release steepness, for which no source is on file.

## 4. What this pass did not do

- It did not measure anything on v5 or any graph release. The per-compartment and per-store root mean squares of the
  settled deviations, which decide whether one conversion factor would leave some compartments inert, are owed.
- It did not check an orthologue pair, read a BRENDA paper, or curate a value. Section 1.3 is coverage, not curation.
- The BRENDA estimates rest on 40 proteins and the first complete EC number of each; the intervals are wide and say
  so. BRENDA's accession cell was matched by the protein's accession as a substring.
- The gene-symbol match of step 2 will include pairs that are not orthologues and miss orthologues named otherwise.
- The buffering sources were read as abstracts only, through the PubMed connector.
- Licences: none newly verified. Verifying a licence runs on Opus under `CLAUDE.md`; what was met is recorded in
  section 5.
- No page read carried text addressed to an AI assistant.

## 5. Sources, saved copies and what failed

Saved under `data/raw/public_pages/ph_and_store_fixed_values_2026-12-27_pages/`, each page with a `.json` beside it
holding its address, time and SHA-256, read with `experiments/read_public_page.py` unless marked.

| Source | Address | Read (UTC) | SHA-256 | Licence as recorded |
|---|---|---|---|---|
| Human-GEM v2.0.1 gene table | `https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.0.1/model/genes.tsv` | 2026-12-27 20:39:35 | `7b37ce037f4f1e2a01d92547145ffadccd792ec4d84a82632c84ed39fa2fb3de` | not read here; the repository's Human-GEM row in `docs/data_sources.md` governs |
| UniProt, reviewed entries with a pH-dependence comment, all organisms (5,734) | `https://rest.uniprot.org/uniprotkb/stream?query=(cc_bpcp_ph_dependence:*) AND (reviewed:true)&fields=accession,reviewed,gene_primary,organism_name,organism_id,ec,ph_dependence&format=tsv` | 20:40:10 | `ed5b25d478a6907d44484541a46af30d7aedbb8520b63fc7b8ecc4f80fadd43f` | CC BY 4.0 as `docs/data_sources.md:62` records; not re-read |
| The same, vertebrates (`taxonomy_id:7742`; 850) | as above with `AND (taxonomy_id:7742)` | 20:40:00 | `21cbdfc10607540f549bc5869c001328157acef74259218d4408db782298cfa9` | as above |
| UniProt, reviewed human entries with an EC number (4,616) | `https://rest.uniprot.org/uniprotkb/stream?query=(organism_id:9606) AND (reviewed:true) AND (ec:*)&fields=accession,gene_primary,ec&format=tsv` | 20:41:00 | `6560f62413f0d05c418a99716fae7a19eceebd01baa8af3f9cdb6a6b76ba7343` | as above |
| BRENDA pH Optimum tables, 35 sampled EC numbers and EC 3.1.3.2 as a test; pages state "Release 2026.1  (March 2026)" | `https://www.brenda-enzymes.org/all_enzymes.php?ecno=<EC>&table=pH_Optimum` | 20:41 to 20:45, 2 s apart | one per page in its `.json`; the 16-digit prefixes are in the progress log's fetch list | CC BY 4.0 as `docs/data_sources.md:18` records; not re-read |
| PubMed records of PMID 9756546, 2585301, 8930837 (abstracts), PubMed connector | connector answer saved as `pubmed_metadata_9756546_2585301_8930837_14973317.json` | about 20:47 (the connector gives no time; taken from the order of this pass's steps) | `244aa56e46f322ab23f87d88dc1837111cbd5a3b6507f670d0c76db687ad4b13` | abstracts quoted in short phrases; article licences not read |

Failed or not a finding: two UniProt requests answered HTTP 400 because I used a wrong field name
(`cc_bpcp_ph`), corrected to `cc_bpcp_ph_dependence`; `https://www.uniprot.org/help/license` answered 200 with the
site's script fallback page and no licence text (saved, SHA-256 prefix `ebc7d19b14d06213`), so UniProt's licence was
not re-read and the second route, the repository's own verified row, is cited instead; a PubMed search for a review
of brain pH regulation by author name returned nothing because the query was too long for PubMed's all-terms rule,
which is not evidence of absence, and the three primary abstracts were used instead. No site refused the reader and
no check that the visitor is human was met.

Scratch, not in the repository (`/home/claude/work/ph_store_pass/`): `orthologue_ph_hits.csv`,
`gem_proteins_coverage.csv`, `brenda_sample.csv`, `brenda_fetch.log`, `brenda_sample_result.csv`.

## Entries owed in docs/references.bib

Fields are from the PubMed records read through the connector; the Europe PMC confirmation the convention asks for,
and the building of the entries, are owed on Opus. Each note would say: abstract only, read 27 December 2026.

- `ritucci1998intracellular`: Ritucci NA, Chambers-Kersh L, Dean JB, Putnam RW. Intracellular pH regulation in
  neurons from chemosensitive and nonchemosensitive areas of the medulla. *Am J Physiol* 1998;275(4):R1152-63.
  doi 10.1152/ajpregu.1998.275.4.R1152. PMID 9756546.
- `szatkowski1989intrinsic`: Szatkowski MS, Thomas RC. The intrinsic intracellular H+ buffering power of snail
  neurones. *J Physiol* 1989;409:89-101. doi 10.1113/jphysiol.1989.sp017486. PMID 2585301. PMC1190433.
- `trapp1996acidosis`: Trapp S, Lückermann M, Brooks PA, Ballanyi K. Acidosis of rat dorsal vagal neurons in situ
  during spontaneous and evoked activity. *J Physiol* 1996;496(Pt 3):695-710. doi 10.1113/jphysiol.1996.sp021720.
  PMID 8930837. PMC1160857.

No entry is owed for UniProt, BRENDA or Human-GEM, which are data sources and belong in `docs/data_sources.md` if a
later step takes values from the files read here; this pass took counts only.
