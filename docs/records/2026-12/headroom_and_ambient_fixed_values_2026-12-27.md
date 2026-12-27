# Headroom fallback, ambient serotonin and the peptide bands: what stands in place of a learned value

Class: record. Recorded 27 December 2026. Append only.

**Filing note.** This is a Fable pass (Fable 5.2 throughout, no fallback) for decision 9.191, whose row
(`docs/open_decisions.md:301`) rules that "most of the learnable parameters of the physiology graph go and the
values they stood for are fixed at what their sources give", the edge gates excepted, with the rest of the
exception list open. The owner asked that each candidate be put to a Fable pass. This pass was given three
blocks and one question for each: if the value is no longer learned from the labels, what does the physiology
lose, and what stands in its place (a sourced point value, a sourced range propagated through the calculation,
or keeping it learned). The blocks are (a) amendment item 37f (4)'s learned headroom per relation type,
(b) ambient serotonin learned inside 0.7 to 2.8 nM, and (c) the peptide receptor bands of the R8 ruling.
**It finished**: each block has a recommendation. What it could not do is stated where it applies: the full
texts of the two serotonin papers were refused by their hosts, and block (a)'s count cannot be taken because
the sourced headroom tables do not exist yet. It edits no other file. The repository was read at commit
3eb2d8f4. The progress log is `headroom_and_ambient_fixed_values_2026-12-27.progress.md`; saved pages are
under `data/raw/public_pages/fable_2026-12-27/headroom_ambient/` (untracked).

**How to read it.** A quotation from a source carries its address or identifier, its saved file and SHA-256
in the section "Sources and how each was read". A reading of the repository carries path:line. "Mine" marks
arithmetic done here, given in full. "My reading" marks a judgement. "Needs further sourcing" marks a claim
this pass did not source. Abstracts and full texts read through the PubMed connector are, according to
PubMed, the articles linked by DOI in that section.

**The three recommendations in one place.**

| Block | Recommendation | Stands in its place |
|---|---|---|
| (a) 37f (4) | Not learned. Remove the learned fallback. | Where sourced siblings exist, their median, fixed (the owner's S2 ruling of 20 November 2026); otherwise no ceiling, and the edge stays linear as 9.167's plan already says for an unsourced constant. |
| (b) ambient serotonin | Not learned. | 1.4 nM fixed; 0.7 to 2.8 nM propagated, labelled as a spread across regions, species and laboratories and not as error bars on 1.4 nM. |
| (c) peptide bands | Not learned. | Per peptide: the recovery-corrected estimate, fixed, where one study gives the dialysate level and the recovery of the same probe; the dialysate level recorded as a floor. Orexin A is a case for the owner (section 3.5). Where only a dialysate level is sourced, no ambient value. |

Each reverses or changes registered wording, so each needs an amendment; the costs are in each section.

## 1. Block (a): amendment item 37f (4)'s learned headroom per relation type

### 1.1 What is registered and what was ruled

- The item: "(4) a learned headroom per relation type as the fallback where no value is sourced, and none
  where no ceiling exists" (`docs/preregistration.md:3223-3224`), with the owner's narrowing "sorry. i meant
  per-relation-type. and only for the unsourced values is good for that per-relation learned fallback"
  (`:3224-3225`). Headroom is "(maximum - rest)/rest" (`:3178`).
- The owner's first words for it: "just use the per-relation-type version as a learned default fallback
  ceiling unless there's no ceiling" (`docs/item37_rulings_draft_2026-11-13.md:263-264`).
- The R8 ruling leans on it: where no peptide level is sourced, "the receptor takes 37f (4)'s learned
  per-relation-type fallback headroom" (`docs/preregistration.md:3657`).
- Nothing of it is built. `experiments/measure_saturation_counts.py:60`: "The sourced headroom tables are
  item 37's [P 13] and do not exist yet."

### 1.2 "At most 22": verified as the v4 relation count, and stale

- The figure: "the 28 pore populations with no sourced resting fraction take the per-relation-type fallback
  (at most 22 parameters across the whole graph, against 28 for a per-channel fallback and 52 for one per
  pore)" (`docs/item37_rulings_draft_2026-11-13.md:711-713`; also `:587`).
- Its origin: one parameter per relation type, on the graph the registered models read on 16 October 2026,
  which had "268,954 edges of 22 relations" (`docs/graph_summary.md:5`). No other derivation of 22 is in the
  repository (`grep` for "at most 22" over `docs/`, 27 December 2026: the two draft lines, the study sheet's
  chart and the 27 December record that copies it).
- **It no longer matches the graph.** The study sheet's own header gives "R 28" for the graph of 5 November
  (`docs/study_sheet.md:444`) and still prints "at most 22 + 45; the class count is open" (`:497`). Measured
  here on release v0.5 (`data/releases/v0.5/graph_full/edges.parquet`, whose MANIFEST calls it the "v5
  rebuild of 14 December 2026"; measured 27 December 2026): 26 relation types over 274,506 edges. So by the
  draft's own reasoning the ceiling is 26 on the release on this machine or 28 on the sheet's graph, not 22.
  Which of 26 and 28 is the current count is for the session to reconcile; this pass did not trace the
  difference.

### 1.3 How many relation types would actually take the fallback: not countable today

- The count needs two things that do not exist: the sourced headroom tables, `[P 13]`, and "the scoping of
  which node kinds can take a sourced headroom" (`docs/preregistration.md:3242`; owed before the build,
  `:4184`). The pass that held the pore populations' resting fractions,
  `headroom_channels_pools_2026-11-17.md`, "is not on this machine"
  (`docs/records/2026-11/item37e_pass_check_2026-11-28.md:236`).
- What the repository does fix is that the number is well under the relation count. Decision 9.167's note
  lists as linear, with no saturation, "`encodes`, `regulates_transcription_of`, `member_of`, `product_of`,
  `driving_force`", and "`targets` and `binds` already saturated through occupancy at the input"
  (`docs/open_decisions.md:277`). The nine populations sourced as unbounded take "**no ceiling**"
  (`docs/item37_rulings_draft_2026-11-13.md:713-714`).
- The only population the draft names for the fallback is "the 28 pore populations with no sourced resting
  fraction" (`:711`). Which relation type carries a pore population's headroom is not stated there. Needs
  further sourcing from the repository once `[P 13]` exists.
- **So the honest statement is: at most the relation count (26 or 28), in practice a handful, and unknown
  until `[P 13]` is filled.**

### 1.4 Is a learned per-relation-type headroom a physiological quantity?

My reading: no. It is a stand-in for values not yet sourced, and the repository's own text says so in four
places.

1. **The quantity it replaces is defined per population, and item 37e spends a paragraph making it so.** A
   ceiling is cut by "the share of the population that can open without first hyperpolarising"; rest counts
   "spontaneous plus agonist-driven openings"; a Hill coefficient is "sourced and not assumed to be 1"; each
   curve is read at one resting potential (`docs/preregistration.md:3180-3190`). None of these is a property
   of a relation type. A relation type on release v0.5 pools tens of thousands of unrelated edges (`activates`
   69,214; `inhibits` 19,690; measured as in 1.2).
2. **The sourced headrooms the repository already holds span orders of magnitude.** Whether any two of
   them would share a relation type is not established here (it needs `[P 13]`'s scoping), but the size of
   the spread is the point. Nine pore populations have "resting fractions 10^3 to 10^6 below their ceilings"
   (`docs/item37_rulings_draft_2026-11-13.md:713-714`); D2 has "a headroom of 8.1 with bounds 3.8 and 11.5"
   (`docs/preregistration.md:3286`); HTR1A's bound is "headroom at or above 6.4"
   (`docs/item37_rulings_draft_2026-11-13.md:597`). One learned number per relation cannot be near all of
   them, so what it would fit is whatever reduces label loss.
3. **The owner called it a default and limited it to the unsourced**: "a learned default fallback ceiling",
   "only for the unsourced values". And of the unbounded populations the draft records the worry that "a
   learned ceiling for them could fit one closer than the sources allow, which would be less physiological"
   (`:714-716`). The same worry holds for the unsourced ones: nothing stops the fit from placing a ceiling
   where no measurement would.
4. **Item 37g, read literally, already fixes it.** "A learned parameter is clamped to whatever bound its own
   evidence supplies, and one with no bound of any kind stays fixed" (`docs/preregistration.md:3255-3256`). The
   fallback applies exactly where nothing is sourced, so it has no evidence bound by construction. The
   9 December record noticed this: "37g read literally would fix every relation gain, 37f (4)'s learned
   fallback and 9.97's pi_s" (`docs/records/2026-12/grouped_learned_parameters_2026-12-09.md:401`).

### 1.5 What the physiology loses if it is not learned

- **Where a real ceiling exists and is unsourced, the node has none**, so its response to a large input keeps
  growing where the population would saturate. The direction is known (too large a response at large
  perturbations) and the size is not. This is the loss, and it is a real one: the reason 37f exists is the
  owner's "saturation has to exist within the fixed point to properly represent physiology, right?"
  (`docs/preregistration.md:3215-3216`).
- **A learned per-relation value would not repair that loss**, on the reasons of 1.4: it would put one common
  ceiling on populations whose true ceilings differ by orders of magnitude.
- **A numerical consequence, stated because `CLAUDE.md` asks for it.** With the 0.9 clamp removed, an
  unsaturated loop may have no stable state: decision 9.157's note says "a linear map without the divisor can
  have no stable state" (`docs/preregistration.md:3249-3250`). The fallback would have supplied a stabiliser at
  unsourced nodes. That is a numerical reason to keep it, not a physiological one, and my reading is that it
  does not justify a learned value: the stand-in below gives a fixed ceiling wherever siblings are sourced,
  and the remaining cases should be counted before the build (9.81's counts), not hidden by a fitted number.

### 1.6 What should stand in its place

The owner has already ruled the shape, for "the unbounded fallback parameters (S2)" on 20 November 2026:
"bounds from sourced siblings where they exist; a single shared offset for what remains; and a fixed value
where even that is not identified", with "**"Fixed" is fixed at the sourced siblings' median**, not at a number
chosen for the purpose" (`docs/item37_rulings_draft_2026-11-13.md:1737-1742`). Under 9.191 the first two
branches are learned and go; the last is what remains:

- **Where sourced siblings exist** (populations of the same kind, by whatever class `[P 13]`'s scoping
  defines, not by relation type): the siblings' median, fixed, with the siblings' spread recorded and
  propagated as item 37j asks of a range ("either bounds on a learned param or propagated through a
  calculation", `docs/preregistration.md:3408-3409`).
- **Where none exist**: no ceiling. Under 9.167's plan this is already the rule on the edge: "Where S0 is not
  sourced, the edge stays linear" (`docs/open_decisions.md:277`). The row is marked unsourced so that `[P 13]`
  knows what it owes.
- **Not kept learned.** A sourced point value is not available by definition; a sourced range is not
  available either; so of the three forms the brief offers, only "a fixed value from the nearest sourced
  evidence, else none" is open.

### 1.7 Whether this settles 37f (4)

**It settles one half and leaves the other.**

- Settled, if the owner accepts it: 37f (4)'s fallback is not learned. That follows from 9.191 and from 37g's
  own sentence, and it does not depend on where the ceiling sits. Decision 9.167 (ii) had it turn "on whether
  the node keeps a ceiling"; the learned half no longer turns on that.
- Left open, and still the owner's in row 9.167: "what a node's headroom does" (a check on the edge constant,
  e = H / (1 + H), or a second ceiling on the node). That decides where the fixed stand-in of 1.6 sits, and
  whether a node with unsourced headroom and sourced in-edge constants needs a stand-in at all. This pass did
  not take it up.
- Also left: the class that defines "siblings". It is the same open question as 9.167's "the class for a
  median Km" and should be answered once for both.

### 1.8 Recommendation and its cost

**Remove the learned fallback of 37f (4). In its place: the sourced siblings' median, fixed, where siblings
exist; otherwise no ceiling and a linear edge, marked unsourced.**

Cost to the owner:
- An amendment: 37f (4)'s sentence, item 40 (6)'s restatement ("the headroom and its fallback",
  `docs/preregistration.md:4179-4180`) and the last clause of the R8 ruling (`:3657`) all name the learned
  fallback.
- The study sheet's "at most 22 + 45" loses its 22 (and the 22 was stale in any case; section 1.2).
- `[P 13]` loses its safety net: every population left unsourced is now visibly without a ceiling, so the
  sourcing job the owner called "very large" decides more than it did.
- The stability question of 1.5 has to be counted on the built graph before the saturation commit, not
  absorbed.
- One decision stays with the owner: what a node's headroom does (row 9.167).

## 2. Block (b): ambient serotonin, learned inside 0.7 to 2.8 nM

### 2.1 What is registered

"Ambient serotonin takes option A: 1.4 nM, zero-net-flux microdialysis in the frontal cortex of awake mice
(Mathews et al. 2004). **It is learned inside its evidence range, 0.7 to 2.8 nM** (the four zero-net-flux
values, two laboratories and two species), seeded at 1.4 nM; the owner: "learned serotonin only if it has
known bounds, else fixed", and on the wording shown, "Yes for serotonin range learn""
(`docs/preregistration.md:3648-3652`). The 3 December record chose the value and left this half open: "Whether
the value is fixed or learned is not part of A to E" (`docs/records/2026-12/r8_choice_2026-12-03.md`,
section 1.1).

### 2.2 What the four values are

Read again for this pass, both as abstracts (the full texts were refused; section "Sources").

- Mathews et al. 2004: "a gene dose-dependent increase in extraneuronal 5-HT was observed in striatum (2.8
  +/- 1, 9.4 +/- 1 and 18 +/- 3 nM) and frontal cortex (1.4 +/- 0.4, 3.5 +/- 0.9 and 14 +/- 1 nM) in
  SERT(+/+), SERT(+/-) and SERT(-/-) mice, respectively."
- Tao, Ma and Auerbach 2000: "In NAcc, baseline 5-HT was 0.7 nM, and levels increased to a maximum of 3.1 nM
  during infusion of the SSRI citalopram. Baseline 5-HT in DRN was greater, 1.3 nM".

So the four values are **four brain regions**: mouse frontal cortex 1.4, mouse striatum 2.8, rat nucleus
accumbens 0.7, rat dorsal raphe 1.3. No region was measured by both laboratories and no laboratory measured
both species. The range's two ends are not measurements of the region of record (frontal cortex): the low end
is a rat's nucleus accumbens and the high end a mouse's striatum.

### 2.3 Method variation or biological spread? It cannot be separated, and both are in it

**The spread inside one laboratory is no larger than that laboratory's own error.** Mathews' striatum and
cortex differ by 1.4 nM with standard errors of 1 and 0.4, so the standard error of the difference is 1.08 nM
and the difference is 1.3 of them (mine: sqrt(1^2 + 0.4^2) = 1.077; 1.4 / 1.077 = 1.30). The abstract gives
neither n nor a test of that contrast; needs further sourcing from the full text. Tao's two values carry no
error in the abstract. So at the level read, the two-fold steps that make up the range are not distinguishable
from sampling error.

**Real biological differences in the zero-net-flux baseline do exist**, from abstracts found by a PubMed search
of 27 December 2026:
- By genotype, in the registered source itself: 1.4, 3.5 and 14 nM in frontal cortex across the three
  transporter genotypes (quoted above).
- By mouse strain: strains carrying one allele of tryptophan hydroxylase 2 "had less dialysate 5-HT in the
  medial prefrontal cortex and dorsal hippocampus (DH) (20-40% reduction)" than the others, and
  "Extracellular 5-HT estimated by the zero-net flux method confirmed the result of conventional
  microdialysis." (Calcagno et al. 2007, abstract).
- By rat line: "significant line differences were observed with high basal 5-HT release in P rats, low 5-HT
  release in NP rats, and intermediate 5-HT levels in Wistar rats" (Smith and Weiss 1999, abstract; nucleus
  accumbens, no-net-flux).

So the level differs between animals for reasons that are physiology (synthesis, uptake). Mathews' mice and
Tao's rats differ in species, strain, region and laboratory at once.

**And the method's bias is itself expected to differ by region.** The uniform-method rule gives as its failing
case "quantitative microdialysis across transmitters, whose bias depends on each transmitter's uptake kinetics"
(`CLAUDE.md`, "Modelling"). The ground is uptake, and uptake differs between regions for one transmitter too:
- Bungay et al. 2003 (dopamine): "The model predicts that this trauma layer would cause the DA extraction
  fraction obtained from microdialysis in vivo calibration techniques, such as no-net-flux, to differ from the
  DA relative recovery and lead to an underestimation of the DA extracellular concentration in the surrounding
  normal tissue."
- Chefer et al. 2009, summarising Chen's work: relative recovery "may rise or fall with uptake inhibition in
  the tissue depending on the ratio of the remaining neurotransmitter release to that of uptake in the tissue
  trauma layer", so that "although no-net-flux microdialysis may not predict actual neurotransmitter levels, it
  does permit analysis of relative changes". (A Current Protocols unit whose peer review this pass did not
  determine, so it is cited beside Bungay 2003 and not alone.)
- Serotonin uptake differs even between two parts of one structure: "lower 5-HT uptake efficiency and lower
  membrane 5-HTT protein level were found in the ventral sub-region at baseline" of the mouse hippocampus (Li
  et al. 2024, abstract, no-net-flux). And Tao 2000's own subject is a regional difference in the response to
  reuptake block ("an approximately 6- to 7-fold increase in 5-HT in NAcc and frontal cortex, and an
  approximately 20-fold increase in DRN and median raphe").

**My reading.** No trauma-layer model has been fitted to serotonin (the 3 December record, section 1.6, and
this pass found none), so the size of a regional difference in bias is unknown. But the rule's own ground
applies: a zero-net-flux value's bias depends on the uptake where the probe sits, uptake differs between the
four regions, and so the comparison between the four values is method-dependent by the rule as written. They
may be listed side by side. Their spread should not be read as a physiological range of one quantity, and it
is not the error bar of the cortex value either. It is the only spread on record, which is a different thing.

### 2.4 Why learning inside it fits the wrong thing

1. **The range is not a bound on the quantity the node holds.** The node takes one value for the whole brain
   (`docs/preregistration.md:3190`, "Headroom stays one value per node and not one per region"). The range is
   region, species, strain, laboratory, sampling error and a region-dependent method bias mixed together
   (2.3). The labels are human. Nothing in the label fit can tell which point of a rodent between-region
   spread is right for a human whole-brain node.
2. **The uncertainty that matters most lies outside the range.** The 3 December record chose 1.4 nM "as the
   best evidence with a known direction of error, not as a true value": zero-net-flux "is expected to read low
   by a factor that has not been measured for serotonin" and voltammetry reads 40 to 77 nM (its sections 1.1
   to 1.3). A parameter confined to 0.7 to 2.8 nM cannot reach that error, so a learned value there would look
   more settled than the evidence is.
3. **It is not identified against the affinities, and under 9.191 it becomes their sink.** The same record,
   on a wider clamp: "a learned ambient value is not separately identifiable from those affinities, and what
   would settle it is the label fit, not evidence about serotonin" (section 1.4). Ambient serotonin is "the
   denominator of headroom at every serotonin receptor" (section 1.3). If 9.191 fixes the serotonin
   receptors' affinities, a learned ambient level is the one remaining free scalar across all of them, and
   every affinity's error flows into it. If the affinities stay learned, the two are confounded. Either way
   the fitted number is not a measurement of serotonin.
4. **Decision 9.170's ground applies as written.** "a sourced value being more than a bound, so learning a
   measured value inside bounds would spend a parameter to move away from the measurement"
   (`docs/open_decisions.md:280`). 1.4 nM is a sourced value with a region of record.

### 2.5 What the physiology loses if it is fixed

My reading: nothing that a fit could have supplied. What is lost is the freedom to move every serotonin
receptor's resting occupancy together by up to two-fold in either direction. That freedom would be used by
the labels, and the labels carry no information about extracellular serotonin that is separable from affinity
error (2.4, point 3). What is genuinely missing from the model (regional levels, the method's unknown low
bias) is missing in both versions.

### 2.6 What should stand in its place

- **1.4 nM, fixed**, as the 3 December record chose it and for its reasons, with the method on the row.
- **0.7 to 2.8 nM propagated through the calculation**, in the sense of item 37j: the quantities computed
  from the ambient level (each serotonin receptor's resting occupancy and headroom, and HTR1A's null bound,
  which "were computed at 1.4 nM", `r8_choice_2026-12-03.md` section 1.1) are also reported at 0.7 and at
  2.8 nM, and the fitted model's predictions are re-evaluated at the two ends as a sensitivity reading.
  **Labelled for what it is**: the spread of four regional values across two species and two laboratories,
  method-dependent between regions, and not a confidence interval.
- Beside the row, unused, as now: voltammetry 40 to 77 nM, and the flag that zero-net-flux is expected to
  read low.

### 2.7 Recommendation and its cost

**Ambient serotonin is not learned: 1.4 nM fixed, 0.7 to 2.8 nM propagated as a labelled sensitivity range.**

Cost to the owner:
- **It reverses a ruling in the owner's own words.** "learned serotonin only if it has known bounds, else
  fixed" and "Yes for serotonin range learn" (6 December 2026). The bounds are known in the sense the owner
  meant, so the condition for learning is met; the case against is 9.191's and 9.170's ground and section
  2.3's finding about what the bounds are. Related decisions are decided one by one, so this is the owner's.
- One learned parameter goes.
- An amendment to the R8 note in item 37 (`docs/preregistration.md:3648-3652`).
- Two extra evaluations of the fitted model (at 0.7 and 2.8 nM) wherever a serotonin-dependent result is
  reported, and two extra columns in the headroom table.
- Nothing computed at 1.4 nM changes: HTR1A's 9 nM bound and the "headroom at or above 6.4" stand.
- Still owed, unchanged by this: the full texts of Mathews 2004 and Tao 2000 (n per region, probe, flow rate,
  the in vivo extraction fractions), which neither this pass nor the 3 December pass could read.

## 3. Block (c): the peptide receptor bands

### 3.1 What is registered

"where a peptide's extracellular level is sourced, its ambient value is a band from the measured dialysate
concentration to that concentration divided by the lowest sourced recovery for that peptide, learned inside
the band under 37g; where none is sourced, the receptor takes 37f (4)'s learned per-relation-type fallback
headroom" (`docs/preregistration.md:3654-3657`). The 3 December record that recommended it noted that "a
recovery is sourced for one peptide only" (its section 2.4), from abstracts.

### 3.2 Which peptides have a sourced recovery

Two full texts were read for this pass that the earlier passes held as abstracts.

**Zhou et al. 2015**, Table 2, in vitro relative recovery (per cent; probes "perfused at 0.5 μL/min and
placed in a stirred vial containing 1 nM peptide" in Ringer's solution), untreated probe then PEI-treated
probe:

| Peptide | Untreated | PEI-treated |
|---|---|---|
| α-MSH | 23 ± 3 | 27 ± 4 |
| β-endorphin, mouse sequence | 0.3 ± 0.3 | 11 ± 4 |
| CCK-4 | 49 ± 8 | 46 ± 4 |
| Deacetylated α-MSH | 0.7 ± 0.04 | 18 ± 4 |
| Dynorphin A (1-17) | 0.1 ± 0.04 | 8 ± 4 |
| Galanin | 0.7 ± 0.4 | 8 ± 2 |
| Orphanin FQ | 0.3 ± 0.2 | 16 ± 2 |
| Orexin A | 0.08 ± 0.05 | 0.2 ± 0.03 |
| Orexin B | 0.5 ± 0.3 | 10 ± 3 |
| Substance P | 12 ± 5 | 33 ± 6 |

Its Table 3, rat arcuate nucleus, n = 6, with the caption "Basal extracellular concentration was estimated
according to average in vitro recovery.":

| Peptide | Dialysate (pM) | Authors' extracellular estimate (pM) |
|---|---|---|
| Orexin A | 3.0 ± 0.7 | 1500 ± 350 |
| Orexin B | 2.3 ± 0.6 | 23 ± 6 |
| β-endorphin, mouse sequence | 2.5 ± 0.3 | 23 ± 3 |

**Li, Zubieta and Kennedy 2009**, Table 3, striatum of anaesthetised rats, with the note "Corrected
concentrations were calculated according to the average in vitro recovery and the dilution with addition of
acetic acid and trypsin.":

| Peptide | Basal dialysate (pM) | Basal, corrected (pM) |
|---|---|---|
| Met-enkephalin | 127 ± 16 | 308 ± 40 |
| Leu-enkephalin | 51 ± 9 | 110 ± 19 |
| Dynorphin A (1-8) | 78 ± 7 | 162 ± 15 |
| β-endorphin | 109 ± 7 | 299 ± 19 |

The per-peptide recovery behind Li's correction is not in the text as the connector returned it (its Figure
3A gives recovery against flow rate for Leu-enkephalin only); needs further sourcing from the figure or the
supporting information.

**Also on record, abstract only:** Met-enkephalin's "in vitro relative recovery ... of 63% at a dialysis
flow-rate of 0.6 microl/min" for one home-made probe (Shen, Lada and Kennedy 1997); Met-enkephalin-like
material "approximately ... (37 pM)" in nucleus accumbens of freely moving rats by radioimmunoassay, no
recovery in the abstract (Daugé et al. 1996); dynorphin B "around 20 pM" in fronto-parietal cortex, no
recovery in the abstract (You et al. 1997).

**So, for the ligands the 3 December record found the compounds' receptors need** (the enkephalins, the
dynorphins, β-endorphin, orexin A, orexin B and CGRP; its section 2.3, counted on release v0.4, which is
history):

| Ligand | Dialysate and same-probe recovery in one study? | Source |
|---|---|---|
| Orexin A | yes | Zhou 2015 |
| Orexin B | yes | Zhou 2015 |
| β-endorphin | yes, twice, and the two disagree (3.3) | Zhou 2015; Li 2009 |
| Met-enkephalin | yes (corrected value given; recovery itself not read) | Li 2009 |
| Leu-enkephalin | yes (same) | Li 2009 |
| Dynorphin A (1-8) | yes (same) | Li 2009 |
| Dynorphin B | dialysate only | You 1997, abstract |
| CGRP | nothing found | the 3 December record's Europe PMC search; not searched again here |

Every recovery above is **in vitro**. The one zero-net-flux (in vivo) estimate for any peptide on record is
angiotensin IV, 46 pM (Lanckmans et al. 2007, abstract, re-read for this pass), which is not among these
ligands.

### 3.3 Is the band an uncertainty interval or a real range?

**An uncertainty interval, and a lopsided one. It is not a range of values the peptide takes.**

1. **Its two ends are one measurement and one correction of it.** The low end is the dialysate concentration,
   which nobody offers as the extracellular concentration: the 3 December record itself says "A dialysate
   concentration uncorrected for recovery is a lower bound on the extracellular concentration, not an estimate
   of it" (section 2.2). The high end is the authors' own point estimate. Nothing biological varies between
   them.
2. **The direction of the remaining error points out of the band, not into it.** "Diffusion in tissue is
   typically slower than in an aqueous solution. ... This means in vivo recovery of an analyte should be less
   than in vitro recovery of that analyte in a stirred solution held at 37°C." (Chefer et al. 2009; and
   "Although in vitro relative recovery estimates have been used to correct dialysate values, this method has
   proved imprecise"). Bungay 2003 gives the peer-reviewed form of the point for dopamine: the in vivo
   extraction fraction differs from the relative recovery. On that reasoning the true level is at or above the
   band's upper end. So a value learned "inside the band" can move only from the best estimate toward values
   the method says are too low. Whether tissue changes adsorption of a sticky peptide in the other direction
   is not sourced; needs further sourcing. Zhou's one in vivo check is qualitative: "the enhancement of
   recovery seen in vitro with PEI-modification was confirmed in the more complex in vivo environment."
3. **The band's width is set by membrane chemistry, not by the peptide's physiology.** In one study, in the
   same animals, orexin A's band is 500-fold wide (3.0 to 1500 pM) and orexin B's is 10-fold (2.3 to 23 pM)
   (mine: 1500 / 3.0 and 23 / 2.3), because orexin A's recovery was 0.2 per cent and orexin B's 10 per cent.
   The authors give the cause: "modification increased recovery only for peptides that carried net positive
   charge". Learning inside the bands would hand the labels fifty times more freedom at one orexin than at
   the other for a reason that is electrostatics at a dialysis membrane.
4. **"The lowest sourced recovery" can be the wrong probe's.** A recovery belongs to a probe. The lowest
   sourced recoveries in Zhou's Table 2 are the untreated probe's, and the dialysate of Table 3 was collected
   with PEI-treated probes ("We used the PEI-modified probes to monitor these three neuropeptides"). Applied as
   registered, the rule gives orexin B an upper end of 460 pM against the authors' 23 pM, β-endorphin 833 pM
   against 23 pM, and orexin A 3750 pM against 1500 pM (mine: 2.3 / 0.005, 2.5 / 0.003, 3.0 / 0.0008). The
   rule needs the recovery of the probe that produced the dialysate, whatever else is decided.
5. **Quantification adds error the band does not hold.** For orexin A the dialysate itself read "4.0 ± 1.0
   pM ... by external calibration and 10.1 ± 4.5 pM ... by standard addition", because a "matrix effect
   suppressed orexin A signal". Between animals, Li 2009 reports "the mean basal dialysate concentration of
   different rats tended to have larger RSDs for the enkephalins (42% for ME, 40% for LE ...)". And the two
   β-endorphin estimates differ thirteen-fold (23 pM, arcuate nucleus, detected as the intact peptide; 299 pM, striatum,
   anaesthetised, by a tryptic fragment; mine: 299 / 23), with Zhou reporting that the rat sequence "was not
   detected" and a mouse-sequence peptide was, so the two may not be the same analyte.

**Against the uniform-method rule.** The 3 December record already placed peptides with the rule's failing
case: "Recovery differs between peptides by adsorption ... so the bias is not a common transform" (section
2.2). Each peptide takes its best evidence, the method goes on its row, and a comparison between two peptides'
ambient levels or headrooms is marked method-dependent. Point 3 shows why that marking matters here: the
65-fold gap between orexin A's and orexin B's estimates (mine: 1500 / 23) is mostly the 50-fold gap between
their recoveries.

### 3.4 What the physiology loses if the band is not learned

My reading: nothing a fit could supply. A band that is an uncertainty interval of a method contains no
direction in which the labels know better than the measurement, and it is one-sided the wrong way (3.3,
point 2). What the model lacks with or without learning is what the 3 December record already wrote down: a
resting level "understates the tone an antagonist removes where release is state-dependent" (section 2.2).

### 3.5 What should stand in its place

Per peptide, as the uniform-method rule asks of quantities whose bias is not a common transform:

- **Where one study gives the dialysate level and the recovery of the same probe: the recovery-corrected
  estimate, fixed**, recorded as "at least" on the reasoning of 3.3 point 2, with the dialysate level
  recorded as the floor, the region and state on the row, and the interval from floor to estimate propagated
  through the receptor's resting occupancy and headroom as item 37j asks. That gives Met-enkephalin 308 pM,
  Leu-enkephalin 110 pM, dynorphin A (1-8) 162 pM (Li 2009, striatum, anaesthetised) and orexin B 23 pM (Zhou
  2015, arcuate nucleus). Each rests on one study; a second independent source is owed under `CLAUDE.md`'s
  curation rule and was not found here.
- **β-endorphin: two estimates, 23 and 299 pM, recorded as disagreeing**, not merged and not settled here
  (different region, state, assay and possibly analyte). For the owner or a follow-up pass.
- **Orexin A: for the owner.** Its estimate is a 500-fold correction resting on a recovery of 0.2 ± 0.03 per
  cent, with a 2.5-fold calibration disagreement on top (mine: 10.1 / 4.0). Either (i) it takes 1500 pM like
  the others, flagged as the weakest row, or (ii) it is treated as unsourced and takes no ambient value until
  a better measurement exists. **My reading is (ii)**: a number that is 99.8 per cent correction is closer to
  an unsourced value than to a measurement, and (i) would put a 65-fold difference between the two orexins
  that is mostly method. The line I am drawing (a correction of some ten-fold accepted, one of 500-fold not)
  is my own and has no source; it is offered as a judgement to overrule.
- **Where only a dialysate level is sourced (dynorphin B), or nothing is (CGRP): no ambient value.** The
  dialysate level is recorded as a floor. With block (a)'s recommendation the receptor then takes no
  learned fallback: its edge stays linear under 9.167's plan, marked unsourced.
- **Not learned in any case.**

### 3.6 Recommendation and its cost

**The peptide bands are not learned. A peptide takes its recovery-corrected estimate as a fixed value where
one study gives both the dialysate level and that probe's recovery, with the dialysate level as a recorded
floor and the interval propagated; otherwise it takes no ambient value. The band's upper end uses the
recovery of the probe that produced the dialysate, not "the lowest sourced recovery".**

Cost to the owner:
- An amendment to the R8 note (`docs/preregistration.md:3654-3657`): "learned inside the band" goes, "the
  lowest sourced recovery" is corrected, and its last clause changes with block (a).
- At most six or seven learned values go (one per ligand with a band); the exact number waits on which
  ligands the current graph needs, which was last counted on release v0.4.
- Two things come to the owner that the learned band had been hiding: the orexin A choice, and the
  β-endorphin disagreement.
- Receptors whose ligand has no value (CGRP, dynorphin B, and orexin A under (ii)) have a linear edge and no
  resting occupancy, so an antagonist there has nothing to remove at rest. That is a registered-limit kind of
  loss, in a known direction, and it was already true of CGRP.
- Every value above is rodent, one region, one study, with an in vitro recovery. The rows say so.

## 4. What the three have in common

- In each block the learned range was not a range of the physiological quantity: a relation type is not a
  population (a); four regional values are not bounds on a whole-brain level (b); a dialysate level and its
  correction are one measurement (c). Decision 9.170's sentence fits all three: learning inside such bounds
  "would spend a parameter to move away from the measurement".
- In each the uniform-method rule says the same thing in a different place: the spread carries method, so it
  is recorded and propagated and not read, or fitted, as physiology.
- The three are still three decisions. Block (b) reverses a ruling in the owner's words and block (c) raises
  two questions the owner has not seen; neither follows from the other or from block (a).

## 5. Sources and how each was read

Saved under `data/raw/public_pages/fable_2026-12-27/headroom_ambient/` (untracked). Europe PMC records and
Crossref records were read with `experiments/read_public_page.py`; full texts and the remaining abstracts
through the PubMed connector, a permitted route (`CLAUDE.md`, "Reading sources"). Every quotation in sections
1 to 3 was checked by script to be word for word in its saved file.

| Work | Identifier | What was read | Saved file | SHA-256 |
|---|---|---|---|---|
| Mathews et al. 2004, J Neurosci Methods 140:169 | PMID 15589347, [10.1016/j.jneumeth.2004.05.017](https://doi.org/10.1016/j.jneumeth.2004.05.017) | abstract (Europe PMC record; PubMed agrees) | `529328bd97fb8953.txt` | 529328bd97fb895352ef0b7aadbb74b3ed7a36c2e9d27cc6e659cd77cf19e5fe |
| Tao, Ma and Auerbach 2000, J Pharmacol Exp Ther 294:571 | PMID 10900234 | abstract (Europe PMC record; PubMed agrees) | `6e3934b02aea0289.txt` | 6e3934b02aea02894a7b901f0bc865885fd67b07530cdde9a6ac4accf171d77b |
| Calcagno et al. 2007, J Neurochem 103:1111; Smith and Weiss 1999, J Pharmacol Exp Ther 288:1223; Li et al. 2024, Neuropharmacology 242:109766 | PMIDs 17666043, 10027862, 37858884; [10.1111/j.1471-4159.2007.04806.x](https://doi.org/10.1111/j.1471-4159.2007.04806.x), [10.1016/j.neuropharm.2023.109766](https://doi.org/10.1016/j.neuropharm.2023.109766) | abstracts (PubMed connector) | `pubmed_connector_znf_serotonin_search_14_records.json` | 2d9a93415ecd052cfc7e954986d99b8ec6f1b5dffd892f75b427c7d3909f76f1 |
| Zhou et al. 2015, Anal Chem 87:9802 | PMID 26351736, PMC5118035, [10.1021/acs.analchem.5b02086](https://doi.org/10.1021/acs.analchem.5b02086) | full text (PubMed connector) | `pubmed_connector_PMC5118035_zhou2015.json` | cdf1d9ff5c116ad3b3cd13a011b62bc97202f6e1f273700b96d74be06093b17d |
| Li, Zubieta and Kennedy 2009, Anal Chem 81:2242 | PMID 19196160, PMC2765559, [10.1021/ac802391b](https://doi.org/10.1021/ac802391b) | full text (PubMed connector) | `pubmed_connector_PMC2765559_li2009.json` | 4bfff21fbb058432107d19272b0fe48fbdcb5398cb3579c00255811b9054f527 |
| Chefer et al. 2009, "Overview of Brain Microdialysis", Current Protocols in Neuroscience | PMID 19340812, PMC2953244, [10.1002/0471142301.ns0701s47](https://doi.org/10.1002/0471142301.ns0701s47) | full text (PubMed connector) | `pubmed_connector_PMC2953244_chefer2009.json` | ba937f4501e5f6ff496fca1a6210146c8742618253a2f5cc9fc1bc1f4763f2be |
| Bungay et al. 2003, J Neurochem 86:932; Chen 2005, J Neurochem 92:46 | PMIDs 12887691, 15606895; [10.1046/j.1471-4159.2003.01904.x](https://doi.org/10.1046/j.1471-4159.2003.01904.x), [10.1111/j.1471-4159.2004.02848.x](https://doi.org/10.1111/j.1471-4159.2004.02848.x) | abstracts (PubMed connector) | `pubmed_connector_bungay2003_chen2005_records.json` | 04b96cb57544c47b52c661759b421936809b4ba608f9b87b5dc11597c696e76f |
| Daugé et al. 1996; Shen, Lada and Kennedy 1997; You et al. 1997; Lanckmans et al. 2007 | PMIDs 8752139, 9518176, 9151295, 17688302; [10.1046/j.1471-4159.1996.67031301.x](https://doi.org/10.1046/j.1471-4159.1996.67031301.x), [10.1016/s0378-4347(97)00436-2](https://doi.org/10.1016/s0378-4347(97)00436-2), [10.1007/pl00004986](https://doi.org/10.1007/pl00004986), [10.1002/jssc.200700159](https://doi.org/10.1002/jssc.200700159) | abstracts (PubMed connector, answer inline, no separate saved file) | none | none; **a saved copy is owed before anything is built from these four** |

**Refusals, respected.** Tao 2000's full text: `www.sciencedirect.com` answered HTTP 403;
`jpet.aspetjournals.org` disallows the reader by its robots file; `www.jpet.org`'s robots file answered HTTP
521, so its rules are not known and the page was not read. Mathews 2004's full text: Europe PMC lists it as
"Subscription required", and the DOI led only to Elsevier's linking page. Second route tried for both: the
Europe PMC record (no full text in Europe PMC for either). For the owner to open:
`https://doi.org/10.1016/s0022-3565(24)39108-6` (Europe PMC marks it "Free") and
`https://doi.org/10.1016/j.jneumeth.2004.05.017`.

**Transient answers, not refusals.** Europe PMC `fullTextXML` answered HTTP 500 for PMC5118035 and
PMC2765559; both were then read through the PubMed connector. Crossref answered HTTP 429 once and was
retried.

**Licences, as far as a Fable pass records them** (verifying a licence runs on Opus; these are what was met).
Crossref's records, saved as `9420863e92fa0774.txt`, `6fc9515318918258.txt`, `563a23b3da3a085e.txt`,
`0669c230e4281e64.txt` and `a8292dd87956c16c.txt`:
- Zhou 2015 and Li 2009: Crossref holds no licence entry, and the PubMed connector's copyright tool returned
  none for either PMC copy. **Unverified.** Routes tried: Crossref, the connector's copyright tool. Not tried:
  the licence statement on the PMC pages (`https://pmc.ncbi.nlm.nih.gov/articles/PMC5118035/`,
  `https://pmc.ncbi.nlm.nih.gov/articles/PMC2765559/`), for the owner or an Opus pass to open. Both are
  author manuscripts in PMC. Only short quotations and table values are taken from them here.
- Mathews 2004: Crossref holds text-and-data-mining entries only, which do not verify a licence. Abstract
  only was read.
- Chefer 2009 and Bungay 2003: Crossref holds a version-of-record entry pointing to Wiley's terms
  (`http://onlinelibrary.wiley.com/termsAndConditions#vor`, start dates 15 April 2009 and 28 July 2003), so
  neither is under an open licence.
- Tao 2000: no DOI in its PubMed record; the DOI Europe PMC lists was not checked at Crossref.

No text addressed to an AI assistant was met on any page.

## 6. Entries owed in docs/references.bib

Building an entry runs on Opus; this lists what is owed and what the pass that read each work can say for its
note.

- **New entries owed:** Chefer, Thompson, Zapata and Shippenberg 2009 (PMID 19340812; authors as Crossref's saved
  record `0669c230e4281e64.txt` lists them, to be confirmed against the PubMed record; full text read through the PubMed connector on
  27 December 2026; peer-review status of a Current Protocols unit not determined, so "never cited alone"
  applies until it is); Calcagno et al. 2007 (PMID 17666043, abstract only); Smith and Weiss 1999 (PMID
  10027862, abstract only); Li et al. 2024 (PMID 37858884, abstract only).
- **Notes to update on existing entries:** `zhou2015reducing` and `li2009practical` both say "ABSTRACT ONLY
  is held"; the full text of each was read through the PubMed connector on 27 December 2026 (PMC5118035,
  PMC2765559), Tables 2 and 3 of the first and Table 3 of the second being what this record uses.
- **Already present and unchanged:** `mathews2004gene`, `tao2000differential`, `bungay2003microdialysis`,
  `chen2005evidence`, `lanckmans2007nano`.
- **Cited by PMID only, abstract read, no entry:** 8752139, 9518176, 9151295. An entry is owed for any that a
  later record builds on.
