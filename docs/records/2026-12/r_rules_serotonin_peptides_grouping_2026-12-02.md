# Evidence for the owner's rulings on [R 8] and [R 9]

Fable research pass, 2 December 2026 (model: Fable 5.2 throughout). Nothing here fills either rule. Judgements are
marked "my reading". No number here was measured on a graph build; all values are from the literature or from the
repository's own records, which are named.

## Part 1. [R 8], first half: ambient serotonin

### 1.1 The question as the repository states it

- `docs/preregistration.md` line 3382: "**`[R 8]` keeps its number and stays open**: ambient serotonin, where
  microdialysis and voltammetry disagree by a factor this registration does not split, and the peptide receptor bands.
  Both were deferred by the owner on 19 November 2026 and neither is filled here."
- `docs/item37_rulings_draft_2026-11-13.md` line 957 (section 13, 18 November 2026): "**Withdrawn the same day:** that
  serotonin was settled at 1.4 nM for P32 and P33 (it is unruled: 1.4 nM by microdialysis against 52 to 77 nM by
  voltammetry; only the mismatch between P32 and P33 is a fix)"; line 2003: "Ambient serotonin (1.4 nM against 52 to
  77 nM; the P32/P33 mismatch fixed either way)".
- What depends on it (`docs/records/2026-11/item37g_pass_check_2026-11-28.md`, section 3): the HTR1A depletion-null
  bound "is proportional to the ambient concentration, which is unruled (`[R 8]`): at Talbot's 0.2 nM it is 1.3 nM; at
  the draft's 52-77 nM it is 325-481 nM", against "K at or above about 9 nM at 1.4 nM ambient". HTR2A's bound
  "needs the owner's ambient value and a threshold first".
- **Options put to the owner: none is recorded.** The tracked files hold the two numbers and the deferral, not a list
  of options. The pass files of 17 to 19 November (the ambient table with rows P32 and P33, "the voltammetry pass",
  `affinity_end_2026-11-17.md`) are not on disk. What P32 and P33 are is therefore not recoverable from the
  repository; from context they are two rows of that pass's table that used different serotonin values.

### 1.2 The measurements, by method

| Method | Value | Species, state | Region | Source |
|---|---|---|---|---|
| Zero-net-flux (ZNF) microdialysis | 1.4 ± 0.4 nM | mouse, unanaesthetised, SERT+/+ | frontal cortex | Mathews et al. 2004, abstract |
| ZNF microdialysis | 2.8 ± 1 nM | same | striatum | Mathews et al. 2004, abstract |
| ZNF microdialysis | 0.7 nM | rat, unanaesthetised | nucleus accumbens | Tao, Ma and Auerbach 2000, abstract |
| ZNF microdialysis | 1.3 nM | rat, unanaesthetised | dorsal raphe | Tao, Ma and Auerbach 2000, abstract |
| Microdialysis (as cited by Talbot 2012; primaries not read) | "approximately 0.2 nM" | awake non-human primate | cortex | Talbot et al. 2012, Discussion, citing Bradberry and Rubino 2004 and Smith et al. 2000 |
| FSCAV | 64.9 ± 2.3 nM (n = 15, weighted mean ± SE) | mouse, urethane | hippocampus CA2 | Abdalla et al. 2017, abstract and Results |
| FSCAV | 62.5 ± 1.8 nM males (n = 17), 60.4 ± 1.8 nM females (n = 18) | mouse, urethane | hippocampus CA2 | Saylor et al. 2019, Results |
| FSCAV (one animal, fast variant) | 34.20 ± 0.26 nM before escitalopram | mouse, anaesthetised | hippocampus CA2 | Witt et al. 2022, Results |
| N-MCSWV | 52 ± 5.8 nM (n = 20, ± SEM) | rat, urethane | substantia nigra pars reticulata | Shin et al. 2021, abstract and Results |

Quotations:
- Mathews et al. 2004 (J Neurosci Methods 140:169, PMID 15589347, abstract; PubMed and Europe PMC agree): "a gene
  dose-dependent increase in extraneuronal 5-HT was observed in striatum (2.8 +/- 1, 9.4 +/- 1 and 18 +/- 3 nM) and
  frontal cortex (1.4 +/- 0.4, 3.5 +/- 0.9 and 14 +/- 1 nM) in SERT(+/+), SERT(+/-) and SERT(-/-) mice, respectively."
  **My reading: this is the source of the repository's 1.4 nM** (frontal cortex of wild-type mice); the repository
  does not name it.
- Tao, Ma and Auerbach 2000 (J Pharmacol Exp Ther 294:571, PMID 10900234, abstract): "In NAcc, baseline 5-HT was 0.7
  nM, and levels increased to a maximum of 3.1 nM during infusion of the SSRI citalopram. Baseline 5-HT in DRN was
  greater, 1.3 nM".
- Abdalla et al. 2017 (Anal Chem 89:9703, PMID 28795565, full text PMC5837047): "In 15 mice, the weighted average
  extracellular serotonin level was 64.9 ± 2.3 nM"; the three drug cohorts' fitted baselines are 65.2, 58.8 and 71.5 nM
  (its equations 2 to 4).
- Saylor et al. 2019 (Front Neurosci 13:362, PMID 31110471, full text PMC6499219): "average ambient serotonin levels
  [62.5 ± 1.8 nM in males and 60.4 ± 1.8 nM in females".
- Shin et al. 2021 (Anal Chem 93:16987, PMID 34855368, full text PMC9393895): "The average tonic serotonin levels were
  52 ± 5.8 nM (n = 20 rats, ±SEM). These levels are 10-fold higher than those reported in previous microdialysis
  studies."
- **The repository's "52 to 77 nM"**: the 52 matches Shin et al. 2021. I did not find a published 77 nM; the highest
  group baseline I read is 71.5 nM (Abdalla 2017, desipramine cohort). The origin of 77 is unknown to me.

What every voltammetric value has in common: a urethane-anaesthetised rodent, one laboratory lineage per method (FSCAV:
the Hashemi laboratory; N-MCSWV: the Mayo Clinic/Hanyang group), in vitro calibration, and an electrode positioned
where stimulation evokes the largest serotonin release. What every microdialysis value has in common: an awake animal
and a probe some 200 µm or more across. I found **no study that measured serotonin by both methods in the same animal
or region**, no voltammetric tonic value from an awake animal or a primate, and no human value by either method
(searches: PubMed and Europe PMC, 2 December 2026; not exhaustive).

### 1.3 The published explanations for the disagreement

1. **Spatial scale and probe damage** (the voltammetry authors' own explanation). Abdalla et al. 2017, Results:
   "Previous reports of ambient serotonin with microdialysis in different brain regions have estimated extracellular
   serotonin in low nanomolar to 10s of nanomolar. Our value is slightly above this range. Our method is performed on
   a fundamentally different spatial scale. For example, commercial microdialysis probes typically have a diameter of
   200 μm and are 2 mm in length, whereas CFMs are 7 μm in diameter and 150 μm in length. The tissue volume impacted
   by a CFM is orders of magnitude smaller than that of a typical microdialysis probe and because we optimize the
   electrode's placement based on stimulated serotonin release, the electrode is in a "hot spot" (area of high
   serotonin activity), accounting for slightly higher levels." Note that this sentence gives **two** explanations:
   the probe reads low (damage), and the electrode reads high relative to the regional mean (hot-spot placement).
2. **The trauma-layer model, worked out for dopamine, not serotonin.** Bungay et al. 2003 (J Neurochem 86:932, PMID
   12887691, abstract): "A post-implantation traumatized layer with reduced uptake and no release can reconcile the
   discrepancy between DA uptake measured by microdialysis and voltammetry. The model predicts that this trauma layer
   would cause the DA extraction fraction obtained from microdialysis in vivo calibration techniques, such as
   no-net-flux, to differ from the DA relative recovery and lead to an underestimation of the DA extracellular
   concentration in the surrounding normal tissue." Borland et al. 2005 (J Neurosci Methods 146:149, PMID 15975664,
   abstract): "a gradient of dopamine release and uptake activity extends at least 220 microm from microdialysis
   probes". Against a large correction, Chen 2005 (J Neurochem 92:46, PMID 15606895, abstract): "the microdialysis ZNF
   method indeed underestimates the extracellular dopamine concentration, although not by as much as had been thought.
   Chronic microdialysis damages both neurotransmitter release and uptake, but it does so in a somewhat relative and
   proportional way for both processes. Thus the validity of the microdialysis ZNF method is not seriously
   undermined." For dopamine Chen's estimate is "7-20 nm", a factor of roughly 2 to 4 over ZNF values, not 40.
   **I found no trauma-layer model fitted to serotonin.**
3. **Uptake kinetics.** In the Bungay model the size and even the direction of the ZNF error depend on how far uptake
   and release are each impaired near the probe, so the error is specific to each transmitter's uptake. This is the
   ground item 37e itself gives ("whose bias depends on each transmitter's uptake kinetics").
4. **Calibration of the electrode.** The voltammetric numbers rest on an in vitro calibration applied to an in vivo
   signal. Holmes et al. 2021 (Anal Chem 93:10762, PMID 34328714, abstract; same laboratory as FSCAV): "electrodes
   that had been exposed to the in vivo environment were more sensitive to evoked and ambient dopamine", with "a
   2-fold increase in sensitivity to evoked serotonin". Shin et al. 2021, Introduction, on the rival method:
   "Unfortunately, FSCAV has not been entirely successful in eliminating capacitive components in the background
   currents to allow precise quantification of tonic serotonin levels." So the two voltammetric groups do not fully
   accept each other's calibration, although their numbers agree within about 25 per cent.
5. **What "ambient" averages over.** Abdalla et al. 2017: "The temporal scale of FSCV allows it to measure phasic
   changes whereas microdialysis can measure tonic or basal changes in the brain. Conversely, FSCAV is an average of
   both." So by its authors' account FSCAV includes phasic release that a dialysate collected over minutes from a
   damaged zone may not.
6. **Anaesthesia** is a difference no source I read offers as an explanation: all voltammetry is under urethane, all
   microdialysis awake. Unexamined, as far as I found.

### 1.4 Read against item 37e's uniform-method rule

The rule (`docs/preregistration.md` lines 2977 to 2988): "where a quantity enters a comparison between populations the
method is uniform across them, or the difference is recorded as method-dependent and not read as physiology; where a
better-sourced value exists for only a few populations, both are recorded and the uniform one is used." Amended: "the
rule applies where the method's bias is plausibly a common monotone transform across the populations compared, which
holds for temperature and for the liquid-junction potential and fails for quantitative microdialysis across
transmitters, whose bias depends on each transmitter's uptake kinetics; where it is not, each population takes its
best evidence, the method is recorded on its row, and cross-method comparisons are marked method-dependent."

What the rule settles for serotonin, as I read it (my reading):
- It **removes the uniformity argument for microdialysis**. "Every other transmitter's ambient value is from
  microdialysis, so serotonin's must be" is exactly the case the amendment names as failing. So the rule does not
  select 1.4 nM.
- It does **not select the voltammetric value either**. It says serotonin "takes its best evidence" and leaves open
  which that is.
- It fixes two things whatever is chosen: the method is recorded on serotonin's row, and any comparison of serotonin's
  ambient level or headroom with another transmitter's is marked method-dependent.

Options the rule leaves open (none of these was put to the owner in the record; they are set out here for the ruling):

- **A. Microdialysis as serotonin's best evidence** (1.4 nM, or a stated region; range 0.2 to 2.8 nM across the
  values in 1.2). For: awake animals; four laboratories and three species within about one order of magnitude; the
  only primate value; ZNF needs no in vitro calibration of a sensor. Against: the probe-damage literature says it
  reads low by an unknown factor for serotonin (factor 2 to 4 for dopamine on Chen's estimate).
- **B. Voltammetry as serotonin's best evidence** (52 to 65 nM). For: far less tissue damage; two independent
  methods and laboratories agree. Against: urethane only; rodents only; electrode placed at a release hot spot by
  design, so the value is a local maximum and the node takes one value for the whole brain (headroom is "one value
  per node and not one per region", 37e); in vitro calibration disputed between the two groups.
- **C. A learned value inside a clamp that spans both** (37g: "a learned parameter is clamped to whatever bound its
  own evidence supplies"). The clamp would run from about 0.2 or 0.7 nM to about 65 nM, some two orders of magnitude.
  The owner ruled something of this shape for dopamine ("widen the lower bound of exported concentrations", rulings
  draft section 13), but related decisions are decided one by one, so that is not precedent.
- **D. A fixed value between them.** The registration says it "does not split" the factor, and I found no source that
  supports any particular intermediate value for serotonin; Chen's dopamine correction (2 to 4 times ZNF) would give
  roughly 3 to 6 nM if transferred, and transferring it across transmitters is what 37e's amendment warns against.
- **E. Region-specific values** are closed by 37e's one-value-per-node ruling unless that is reopened (decision
  9.136 holds the fuller regional structure).

### 1.5 Evidence bearing on the choice that the repository already holds

- **The depletion nulls.** On the draft's model (rise in tracer binding = 1 + C/K), the 5-HT1A null bound scales with
  C: K at or above 1.3 nM at 0.2 nM, about 9 nM at 1.4 nM, and 325 to 481 nM at 52 to 77 nM
  (`item37g_pass_check_2026-11-28.md`, section 3). GtoPdb's 5-HT1A range is 0.2 to 0.794 nM and one of its references
  measures 18.7 nM (same file, section 8). **My reading:** a 52 to 77 nM ambient level and the PET nulls cannot both
  be taken at face value together with any in vitro affinity; under option B the null bound exceeds every measured
  affinity by an order of magnitude or more, so either the nulls are not nulls (Zimmer et al. 2003 "disagrees with the
  null", per the item 37g pass report), the receptors the tracer sees are not exposed to the hot-spot concentration,
  or the voltammetric value is high. This is an internal-consistency argument, not a measurement.
- **Fold changes under reuptake block differ between methods.** Voltammetry: escitalopram gives "a plateau 1.5-fold
  higher than pre-treatment baseline" (Shin 2021) and 34.20 to 41.24 nM, 1.2-fold (Witt 2022, one animal).
  Microdialysis: local citalopram raises nucleus accumbens 5-HT from 0.7 to 3.1 nM, 4.4-fold (Tao 2000; local
  infusion, so not the same experiment). **My reading:** if this difference held under matched conditions, the two
  methods would differ by more than a multiplicative constant (an additive offset of some tens of nM in the
  voltammetric signal, or a floor effect in the dialysate, would each produce it), which is a second reason no single
  conversion factor can be registered. It is suggestive only: doses, routes and regions differ.

### 1.6 What remains unknown

- Which sources the earlier pass used for 1.4 and for 52 to 77 nM (the pass file is lost); what P32 and P33 are.
- Any same-animal comparison of the two methods for serotonin; any awake or primate voltammetric tonic value.
- The size, and for serotonin even the sign, of the ZNF error: no trauma-layer model has been fitted to serotonin
  that I found.
- Whether the voltammetric in vitro calibration holds in tissue.
- ZNF values in hippocampus (Guiard et al. 2008, PMID 17559709; David et al. 2004, PMID 15145704; Gardier et al.
  2003, PMID 12807420 report them, but the numbers are in full texts I did not reach), which would give the one
  same-region comparison with FSCAV's CA2.
- The primaries behind Talbot's 0.2 nM (Bradberry and Rubino 2004; Smith et al. 2000) were not read.
- Full texts not reached: Mathews 2004 and Tao 2000 (abstracts only); Abdalla et al. 2020 (PMC7279511; Europe PMC's
  full-text service answered HTTP 500 three times, a transient answer by the reader's rules, to be retried).

## Part 2. [R 8], second half: the peptide receptor bands

### 2.1 The question as the repository states it

Only the name survives. The phrase appears in five tracked places and is defined in none:
`docs/item37_rulings_draft_2026-11-13.md` line 1015 ("**Deferred** by the owner: ambient serotonin, the peptide
receptor bands, and how the calibrated regression scores a depletion study for a soft bound") and line 2004;
`docs/preregistration.md` line 3383; decision row 9.132; and the triage record of 24 November. `git log -S"peptide
receptor bands"` returns only the three commits that carry those lines. No tracked file says what a band is, which
peptides are meant, or what options were put to the owner, and the word "band" occurs nowhere else in the rulings
draft. The pass files that would say are not on disk.

**So the first thing owed to the owner is the question itself.** Two readings fit the context; I cannot tell from the
record which the owner deferred, and it may be both, since headroom is K/C and either term can carry a band.

- **Reading 1 (my reading, the likelier one from position): bands on the ambient concentration of peptide ligands.**
  The deferral sits in section 15, "Rulings of 19 November 2026 on the carrier share, ambient values and expression",
  beside ambient serotonin, and section 13 speaks of "the sixteen ambient values". A peptide's ambient level would
  then be a band (a range) and not a point, because the measurements do not support a point.
- **Reading 2: the clamp bands of learned affinities at peptide receptors.** 37g clamps a learned affinity "to
  whatever bound its own evidence supplies, which is the published range where only a range exists". For peptide
  receptors that published range is unusually wide and there are often several endogenous ligands; the item 37g check
  of 28 November lists as open "Which endogenous agonist's range is the clamp, where a receptor has several, is not
  stated in 37g" (`item37g_pass_check_2026-11-28.md`, section 8, point 3).

### 2.2 Which peptides are concerned, as far as the repository shows

From the item 37g pass's saved table of GtoPdb endogenous-ligand ranges
(`data/raw/public_pages/fable_passes_2026-11-27/item37g/gtopdb_ranges.csv`, GtoPdb release 2026.3.1 per that pass; 182
ranges over 104 receptors; a table of GtoPdb, not a measurement on a graph build): 88 of the 182 ranges, on 41 of
the 104 receptors, are peptide receptors. They are the vasopressin and oxytocin receptors (AVPR1A, AVPR1B, AVPR2,
OXTR), CRHR1 and CRHR2, the galanin receptors GALR1 and GALR2, GHSR, GNRHR, GRPR and NMBR, KISS1R, MC3R and MC4R,
MCHR1, MLNR, NPFFR1, NPY2R and NPY4R, NTSR1, OPRK1, PRLHR, RXFP1 to RXFP4, SSTR1 to SSTR5, TACR1 to TACR3, the
CALCRL/RAMP complexes, BDKRB1, EDNRB and GLP1R. 27 of the 41 carry ranges for more than one endogenous ligand. The
median range is 1.0 log10 unit wide (ten-fold) and the widest 3.1 (TACR1 for neurokinin A, pKi 9.3 to 6.2). The table
has **no row** for the orexin receptors HCRTR1 and HCRTR2 or for OPRM1 and OPRD1, so those have either a single value
or none in that table. Which of these 41 are in graph v5 as drug targets I did not measure (the item 37g check
records the same gap: "Which 45 receptors, and their reach: Open. Needs graph v5 and the 17 November table; neither
is here").

### 2.3 What sources exist

- **For affinities (reading 2):** GtoPdb's ranges as above, each with its PubMed identifiers in the saved table. The
  item 37g check found that a second source from ChEMBL needs mutant, non-human and functional records dropped, and
  that this was done for 13 ranges only ("Second source for 169 ranges: Open. Not attempted.").
- **For ambient levels (reading 1):** microdialysis with mass spectrometry or immunoassay, which reports dialysate
  concentrations in the picomolar range, uncorrected for a recovery that is low and differs between peptides:
  - Zhou et al. 2015 (Anal Chem 87:9802, PMID 26351736, abstract): treating the membrane "improved recovery by 1.2-
    to 80-fold", and "The method was demonstrated by determining orexin A, orexin B, and a novel isoform of rat
    β-endorphin in the arcuate nucleus. Dialysate concentrations were below 10 pM for these peptides."
  - Li, Zubieta and Kennedy 2009 (Anal Chem 81:2242, PMID 19196160, abstract): limits of detection "from 0.5 to 60
    pM"; met-enkephalin, leu-enkephalin, dynorphin A(1-8) and β-endorphin determined in rat striatum, while
    "Endomorphin 1 and 2 were below the detection limit of the method in vivo."
  - Van Wanseele et al. 2016 (Bioanalysis 8:1965, PMID 27554986, review, abstract): "Low microdialysis recoveries,
    aspecific adsorption and the presence of various multiply charged precursor ions during ESI-MS/MS detection
    hampers the in vivo quantification of these low abundant biomolecules."
  I found no zero-net-flux (recovery-corrected) measurement of a neuropeptide in brain and no second, non-dialysis
  method that gives an absolute extracellular concentration (search of 2 December 2026, not exhaustive).
- **My reading of what this implies:** dialysate levels of some picomolar against affinities of 0.01 to 10 nM put
  resting occupancy of most peptide receptors near zero and headroom in the hundreds to thousands, with one to two
  orders of magnitude of uncertainty from recovery alone. On 37e's amended rule peptides are another case where the
  microdialysis bias is not a common transform (recovery varies "1.2- to 80-fold" between peptides by adsorption, not
  by uptake), so each would take its best evidence with the method on its row.

### 2.4 Options, stated only as far as the readings allow

- Under reading 1: (a) a point value per peptide from dialysate, method recorded; (b) a band per peptide whose lower
  end is the dialysate value and whose upper end is that value divided by the lowest plausible recovery, with the
  value learned inside it under 37g; (c) no ambient value where none is sourced, the receptor then taking 37g's rule
  that "a parameter with no bound of any kind stays fixed"; (d) one band for the class "peptide", which 37e's amended
  rule argues against, recovery being peptide-specific.
- Under reading 2: (a) each receptor's own GtoPdb range for its principal endogenous ligand; (b) the union of the
  ranges over all its endogenous ligands; (c) one range per ligand-receptor pair, which needs the ligand resolved in
  the graph. Which ligand is "principal" is itself a curation step needing two sources (CLAUDE.md, manual curation).

### 2.5 What remains unknown

- What the owner was asked on 19 November 2026, and so which reading is right. Only the owner or the lost pass file
  can say.
- Which peptide receptors are drug targets in the current graph and how many labels they reach.
- Recovery-corrected extracellular concentrations for any neuropeptide; regional values; human values (CSF levels
  exist for several peptides but CSF is not the extracellular fluid at the receptor; not surveyed here).

## Part 3. [R 9]: what counts as one shared error source

### 3.1 The question as the repository states it

Decision row 9.154 (`docs/open_decisions.md`), condition 2: "**One offset per shared error source, with the grouping
rule ruled explicitly** `[R 9]`, which continues item 37's numbering of the rules only the owner fills: what counts as
one source (a publication, a method within a publication, a laboratory across publications, or a method across
laboratories) is the owner's to rule, and no session or build fills it." The row's status: "**waiting on the owner**:
the grouping rule `[R 9]`, and whether to register the row as an amendment item, which would amend 37g". The row was
"Recorded 27 November 2026 without the owner having read the row". The options put to the owner are the four in the
parenthesis; no evidence for any of them is recorded in the row.

The row's model, as it describes itself: "a measurement-error (errors-in-variables) model with tied nuisance
parameters: one offset per error source moves every value that source supplied, together, within a half-width. That
structure fits systematic error ... It does not fit random error, which is independent from value to value and which
one shared parameter cannot represent."

### 3.2 What the literature calls this, and how it groups

- **Measurement-error theory** separates random (classical) error from systematic error and says that correcting
  either needs outside information about the error. Keogh et al. 2020 (STRATOS, Stat Med 39:2197, abstract) review
  "the classical, linear, and Berkson models" and "types of ancillary studies required to provide information about
  such errors"; its second part (Shaw et al. 2020, abstract) covers the case where "there is only an external
  reference standard or partial (or no) information about the type or magnitude of the error". The row's
  method-comparison study is such an ancillary study.
- **Method-comparison studies** estimate a between-method bias and its spread (Bland and Altman 1986, Lancet 1:307,
  abstract: "comparison of a new measurement technique with an established one ... The use of correlation is
  misleading").
- **Interlaboratory metrology** models a laboratory effect added to the true value. Koepke et al. 2017 (Metrologia
  54:S34, abstract): "Measured values are often substantially over-dispersed by comparison with their individual,
  stated uncertainties, thus suggesting the existence of yet unrecognized sources of uncertainty (dark uncertainty).
  We contrast two different approaches ... One inflates the stated uncertainties by a multiplicative factor. The
  other adds laboratory-specific 'effects' to the value of the measurand." The second is the row's offset, grouped by
  laboratory.
- **Multilevel meta-analysis** nests estimates within studies within higher clusters. Van den Noortgate et al. 2013
  (Behav Res Methods 45:576, abstract): a "three-level" model "accounts for various sources of dependence within and
  across studies". Hedges, Tipton and Johnson 2010 (Res Synth Methods 1:39, abstract): independence "is violated when
  studies produce several estimates based on the same individuals or there are clusters of studies that are not
  independent (such as those carried out by the same investigator or laboratory)".
- **Bias modelling in evidence synthesis** gives each study, or each class of study, a bias parameter with a prior.
  Turner et al. 2009 (J R Stat Soc A 172:21, abstract): "we construct prior distributions to represent the biases in
  each study and perform a bias-adjusted meta-analysis ... the variance of the combined estimate was almost tripled."
  Welton et al. 2009 (J R Stat Soc A 172:119, abstract): "a bias model that incorporates between-study and
  between-meta-analysis heterogeneity in bias, and uncertainty in overall mean bias". So the literature has both a
  per-study offset (Turner) and a per-class offset with study-level scatter around it (Welton).

**My reading:** none of these fields uses a single flat grouping when more than one level is known to matter; the
standard form is nested (value within publication within laboratory) or crossed (laboratory by method). The row's
four candidates are the four single-level simplifications of that form.

### 3.3 Evidence on how much variance sits at each level

Pharmacological affinities (the best-documented case):
- **Repeated citation makes the publication a poor unit of independence.** Kramer et al. 2012 (J Med Chem 55:5165,
  abstract; already `kramer2012experimental` in `docs/references.bib`): ChEMBL "contains unit-transcription errors,
  undifferentiated stereoisomers, and repeated citations of single measurements (90% of all pairs)". Two publications
  reporting one value are often one measurement.
- **Between independent laboratories:** Kramer et al. 2012: "a mean error of 0.44 pK(i) units, a standard deviation
  of 0.54 pK(i) units". Kalliokoski et al. 2013 (PLoS One 8:e61007, full text, Table 3 and text): pairs from
  different laboratories, defined operationally ("Only keep pairs where the name overlap of the authors is zero to
  make sure that measurements are from different laboratories", after "Remove multiple values from identical
  publications"), differ with σ = 0.66 to 0.68 for pKi and 0.80 to 0.86 for pIC50, which "has to be divided by √2 in
  order to obtain the true σ of the individual measurements", so about 0.47 to 0.61 log units per measurement.
- **Within one laboratory over time:** the same paper: "IC50 values measured in the same laboratory usually show a
  better reproducibility. The standard deviation of the pIC50 values are σ = 0.22 for rolipram/PDE4D and σ = 0.17 for
  cilostamide/PDE3." Checked arithmetic (mine): 0.5² against 0.2² puts roughly five-sixths of the variance of a
  literature value between laboratories or assays, not within one laboratory's repeats. Two in-house systems only.
- **Between two assays inside one laboratory:** the same paper: "Although the assays have been run in the same lab on
  DHFR from the same species, the IC50 values of rattus norvegicus DHFR agree with R2 = 0.25 and MUE = 0.61." So a
  method within a laboratory can differ as much as two laboratories do.
- **Between methods, as a shared offset:** the same abstract: "Augmenting mixed public IC50 data by public Ki data
  does not deteriorate the quality of the mixed IC50 data, if the Ki is corrected by an offset ... a Ki-IC50
  conversion factor of 2 was found to be the most reasonable." A method-level offset, estimated across laboratories.
- **Assay metadata matched:** Landrum and Riniker 2024 (J Chem Inf Model 64:1560, abstract): with minimal curation
  "almost 65% of the points differ by more than 0.3 log units, 27% differ by more than one log unit"; requiring
  matching assay metadata gives "48% ... more than 0.3 log units, 13% by more than one log unit", with "similar
  amounts of noise when combining data from different literature Ki assays". Matching the method removes part of the
  disagreement and leaves most of it.

A designed study that crosses laboratory with method:
- Kramer J et al. 2020 (Sci Rep 10:5627, abstract): 12 drugs, four cardiac currents, "five APC platforms across 17
  sites. IC50 variability (25/75 percentiles) differed for drugs and currents (e.g., 10.4-fold for dofetilide block of
  hERG current ...). Within-platform variance predominated for 4 of 12 hERG blocking drugs and 4 of 6 hNav1.5 blocking
  drugs." So neither level dominates uniformly: site-to-site variance within one platform leads for some drugs and
  platform-to-platform variance for the others, and which one leads depends on the drug.

Physiological measurements:
- Tebaykin et al. 2018 (J Neurophysiol 119:1329, abstract; 509 articles): recorded method features "could explain up
  to 43% of the study-to-study variance in electrophysiological parameters, the majority of the variability was left
  unexplained"; and "some solution differences stem from recipe inheritance from advisor to advisee", a
  laboratory-lineage effect that crosses publications.
- Ambient serotonin (Part 1): two voltammetric laboratories using different waveforms agree within about 25 per cent
  (52 against 60 to 65 nM), four microdialysis laboratories span about one order of magnitude (0.2 to 2.8 nM, across
  regions and species), and the two method families differ 20- to 90-fold. Here almost all the variance is at the
  level of the method across laboratories (my reading of the table in 1.2).

Protein binding and clearance:
- Di et al. 2017 (J Pharm Sci 106:3442, review, abstract): "a cross-company data comparison of PPB for warfarin and
  itraconazole, demonstrating good concordance of the measured fu values ... fu values of ≤0.01 may be determined
  accurately across laboratories when appropriate methods are used." Small laboratory effect once the method is fixed
  and well run; two compounds.
- Gregoire et al. 2026 (Clin Pharmacokinet 65:1553, abstract): two ultrafiltration devices in one study give
  "piperacillin, 0.91 ± 0.07 (Centrifree) versus 0.67 ± 0.13 (Amicon)" but "tazobactam, 0.97 ± 0.08 ... versus 0.95 ±
  0.08", "depending on the drug". A within-method, within-publication difference that is **not the same for every
  drug**.
- Bowman and Benet 2019 (Pharm Res 36:113, abstract; 50 compounds, 14 papers): "Coefficients of variation were as
  high as 99.8% for individual compounds ... variations in experimental procedures (such as extent of shaking during
  incubation) may yield different predictions for the same compound."

General analytical chemistry:
- Horwitz and Albert 2006 (J AOAC Int 89:1095, abstract): the among-laboratory relative standard deviation follows
  "PRSDR (%) = 2C(-0.15)" and "is more or less independent of analyte, matrix, method, and time of publication". A
  laboratory-level variance component is the rule and not the exception.

What I did not find: a variance decomposition into publication, laboratory and method for unbound fraction, Kp,uu or
ambient transmitter levels, the quantities the row was written for.

### 3.4 The four candidate groupings

| Grouping | What it assumes | Evidence on variance at that level | Cost in parameters |
|---|---|---|---|
| **A publication** | Everything one paper reports shares one bias, and two papers are independent even from one laboratory. | Against independence: "repeated citations of single measurements (90% of all pairs)" (Kramer 2012); Kalliokoski 2013 drops same-publication and same-author pairs as dependent. Against one bias per paper: two assays in one laboratory "R2 = 0.25" (Kalliokoski 2013); two devices in one study (Gregoire 2026). | One per publication. Many groups of one value; a group of one is a per-value learned parameter inside its half-width. Needs each value traced to its originating paper, or one measurement gets two offsets. |
| **A method within a publication** | Each method or quantity in a paper has its own bias; nothing is shared across papers. | For: the same two findings (assays within a laboratory, devices within a study). Against: it ignores the laboratory-lineage and method-level components above. | The most parameters of the four, and the most groups of one. Least tying, so least able to move many edges together, and least constrained by the data. |
| **A laboratory across publications** | A laboratory's practice persists across its papers and methods. | For: between-laboratory σ about 0.5 log units against 0.2 within (Kalliokoski 2013); "recipe inheritance from advisor to advisee" (Tebaykin 2018); laboratory effects models are the metrology standard (Koepke 2017); the clustering unit Hedges 2010 names. Against: one laboratory's two assays can disagree (Kalliokoski 2013); for well-run PPB the laboratory effect was small (Di 2017). | Fewer than per publication. Needs a definition of "laboratory" (the literature's operational one is author overlap), which is a hand curation of every source and so needs two sources per row under CLAUDE.md. |
| **A method across laboratories** | The bias belongs to the method and is the same in every laboratory's hands **and for every analyte**. | For: Ki against IC50 "corrected by an offset ... factor of 2" (Kalliokoski 2013); serotonin's 20- to 90-fold method gap; a borrowed half-width from a method-comparison study (the row's condition 1) is a method-level quantity by construction. Against: method features explain "up to 43%" with "the majority ... unexplained" (Tebaykin 2018); matched assays still disagree (Landrum 2024); the bias is analyte-dependent (Gregoire 2026: "depending on the drug"; 37e: microdialysis bias "depends on each transmitter's uptake kinetics"). | Fewest: one per method, perhaps one or two dozen. Each offset moves the most edges at once; an offset on every equilibrium-dialysis unbound fraction is a near-global rescaling of free drug, which may not be separable from other global gains the model learns (my reading; untested). |

**A checked derivation on what any grouping can and cannot do** (mine). Write a sourced value as y = θ + b_g + e,
with θ the true value, b_g the offset of its group g and e independent error. (i) Where every quantity has one
source, as most graph values do, the measurements alone carry no information on b_g; only the model's fit to the
labels moves it, and only the half-width restrains it. The grouping therefore sets how many label-fitted free
directions the row adds: one per group. (ii) A single offset on a log scale moves every member by the same factor in
the same direction. That is exactly 37e's condition, "a common monotone transform across the populations compared".
Where 37e says the condition fails (microdialysis across transmitters), a method-level offset is the wrong shape by
the registration's own account. (iii) A group needs one bound. The row defines the half-width per value ("where the
source states a spread"); it does not say what bounds an offset shared by values with different stated spreads. Under
the two publication-level groupings this rarely arises; under the laboratory and method groupings it always does.

### 3.5 How the repository's measured values are sourced (from existing records; not the [P 25] inventory)

- **Unbound fraction from labels:** `configs/drug_label_protein_binding.csv`, 123 rows, each one sentence of one FDA
  label. 102 are a single value, 14 an upper and 7 a lower limit; 27 give a low and a high figure, which the row
  itself says is usually "a dependence on concentration, not an error bar". No row records a method or a laboratory:
  a label does not name the study behind its sentence. So for these values "publication" would mean the label, and
  laboratory and method are unknown without tracing each to its originator study.
- **Unbound fraction and brain partition from one paper:** `configs/kalvass2007_table2.csv`, 136 rows from Kalvass,
  Maurer and Pollack 2007: 34 plasma and 34 brain unbound fractions by equilibrium dialysis in that study, and 68
  brain-to-plasma ratios "literature or experimental". 67 rows print a "±". One publication, one laboratory, one
  method for 68 values and a mixture for the other 68: the four groupings give one, two or three, one, and one or more
  offsets respectively.
- **Carriers:** `configs/drug_plasma_carriers.csv`, 49 rows: 22 from labels, 18 from the Al-Qassabi et al. 2024
  compilation, 9 from both. A compilation is a publication that pools other laboratories' measurements.
- **Affinities:** GtoPdb ranges, each pooling several publications (their PubMed identifiers are in the item 37g
  pass's table), and ChEMBL records, which carry a document and an assay identifier but no laboratory.
- **Ambient concentrations:** one paper per ligand as far as the record shows; the table is lost.

**My reading:** the publication is the only level the repository's records identify today. Method is recorded for
some tables and laboratory for none, and labels and compilations hide both.

### 3.6 What remains unknown

- The variance split by level for unbound fraction, Kp,uu and ambient levels (3.3, last line).
- How many of the graph's fixed measured values state a spread at all: that is `[P 25]`, not done here. It decides
  whether the grouping matters in practice; if few values qualify, every grouping gives nearly the same few offsets.
- Whether offsets at the method level are identifiable beside the model's other global gains (untested).
- Full texts not read: Kramer 2012, Kramer J 2020, Tebaykin 2018, Di 2017, Bowman 2019, the statistics papers
  (abstracts only). Toman and Possolo 2009 and Thompson and Ellison 2011, the usual citations for laboratory-effects
  models and dark uncertainty, have no abstract in Crossref or OpenAlex and were not read; nothing here rests on them.

### 3.7 My reading (not a ruling), and where it meets the row's text

1. The evidence does not favour any one of the four as stated. Shared error is documented at the laboratory level,
   at the method level, and for a method within a laboratory, and which is largest varies by quantity and even by
   drug (Kramer J 2020). The closest single unit to what the literature treats as "one source" is **one measurement
   series: one method in one laboratory's hands**, which lies between the row's second and third candidates, with
   repeated citations traced back to it.
2. A method-level offset is best supported exactly where the row's condition 1 borrows a half-width from a
   method-comparison study, and worst supported where the method's bias is analyte-specific, which 37e already
   records for microdialysis.
3. **Where my reading contradicts the row.** (a) The row says the offset "fits systematic error" and "does not fit
   random error", but condition 1 sets the half-width from the spread the source states. A stated SD, SEM or
   confidence interval mostly measures random scatter between replicates or animals within the study, not the
   study's systematic bias; Koepke 2017 ("substantially over-dispersed by comparison with their individual, stated
   uncertainties") and Kalliokoski 2013 (0.2 within a laboratory against about 0.5 between) say stated spreads
   understate between-source error by a factor of two or more on a log scale. So the bound would be set by one kind
   of error and the parameter would represent the other. (b) "a stated standard deviation is used as it is" does not
   distinguish an SD of individual animals from a standard error of the mean, which differ by √n. (c) The row gives
   no bound for an offset shared by values with different half-widths (3.4, point iii). (d) The row's own example,
   the Ronfeld sertraline dialysis "at ambient temperature", is a method-condition error within one publication, the
   second candidate, while the row's phrase "everything one method or one laboratory measured" names the third and
   fourth.
4. On registering 9.154 as an amendment of 37g I offer no reading beyond this: the grouping rule and points (a) to
   (c) would need to be settled in the text that is registered, since each changes what is built.

## Part 4. Sources, routes and refusals

- **Routes.** PubMed connector (abstracts and metadata; full text of Abdalla 2017 and Shin 2021). Europe PMC's REST
  service: full texts through `experiments/read_public_page.py` (saved with address, time and SHA-256 under
  `data/raw/public_pages/fable_2026-12-02/r_rules_serotonin_grouping/`), and its search endpoint called directly from
  the shell for abstracts and for the bibliography check (records saved under `europepmc_records/`). Crossref's and
  OpenAlex's REST services, called directly from the shell, for two works PubMed was not asked for or does not hold
  (saved under `crossref_openalex/`). The direct calls did not go through the reader, so no robots file was read for
  `api.crossref.org` or `api.openalex.org`; they are the providers' documented programmatic services, about one
  request a second, with nothing of the owner's in any request.
- **Refusals by a site: none.** No robots refusal and no check that the visitor is human was met.
- **Transient failures (not refusals), to retry:** Europe PMC's `fullTextXML` answered HTTP 500 for PMC9393895 (Shin
  2021; read through the PubMed connector instead), PMC7279511 (Abdalla et al. 2020; not read) and PMC3656759 (Yang et
  al. 2013; not read). These are author manuscripts, which that endpoint may not serve at all.
- **Text addressed to an AI assistant:** none seen on any page. The PubMed connector's standing notice asks that
  PubMed be named and DOIs given, which the report does.
- **Peer review.** Every source cited is a journal article in a peer-reviewed journal; no preprint and no book is
  cited. Toman and Possolo 2009 and Thompson and Ellison 2011 are named as unread and carry no claim.
- **Second sources.** Each abstract quoted was read in PubMed (connector) and in Europe PMC, which are two renderings
  of one record and so one source; bibliographic fields were compared between the two. Independent second sources for
  the claims themselves: the voltammetric level rests on two methods from two groups (Abdalla 2017, Saylor 2019; Shin
  2021); the microdialysis level on three groups (Mathews 2004; Tao 2000; the primate work cited by Talbot 2012); the
  between-laboratory σ on Kramer 2012 and Kalliokoski 2013 (same authors, different data) and Landrum 2024
  (independent). Single-source claims: the trauma-layer mechanism for serotonin (none; dopamine only), device
  dependence of ultrafiltration (Gregoire 2026), the 43 per cent (Tebaykin 2018), the site-by-platform result (Kramer
  J 2020), the peptide dialysate levels (Zhou 2015, with Li 2009 for a different peptide set).
- **Bibliography drafts:** `final_entries.bib` beside this report, 30 entries; `docs/references.bib` was not edited.
  `kramer2012experimental` and Talbot 2012 are already in `docs/references.bib` and are reused, not redrafted.

## Filed 2 December 2026

Filed by the session to preserve the pass's work (the owner, 2 December 2026: "make sure it's pushed to remote"). Nothing here is ruled; `[R 8]` (ambient serotonin and the peptide receptor bands) and `[R 9]` (decision 9.154's grouping rule) stay open for the owner, and the options and the pass's readings above are evidence for that ruling. The pass's saved abstracts and records are kept on the machine under `data/raw/public_pages/fable_2026-12-02/r_rules_serotonin_grouping/`, which git does not track. The pass's 30 bibliography drafts are added to `docs/references.bib` in the same commit. For [R 9] the pass read Crossref and OpenAlex directly from the shell, without reading a robots file for api.crossref.org or api.openalex.org, paced at about one request a second; this is reported for the owner under the rule that a provider's documented API is paced by its stated rate.

## Dated addition, 2 December 2026: the owner on the direct calls to Crossref and OpenAlex

The owner, 2 December 2026, on the report above that the pass called Crossref's and OpenAlex's services without
reading a robots file: "The r9 fable robots thing is fine". The session read the two robots files afterwards, at
23:36 UTC. `https://api.openalex.org/robots.txt` reads "User-agent: *" and "Allow: /". `https://api.crossref.org/robots.txt`
answers HTTP 404 with "Route not found", so that host publishes no robots file. Neither disallows the paths the pass
called. The copies, with their SHA-256 values, are under
`data/raw/public_pages/fable_2026-12-02/r_rules_serotonin_grouping/robots_2026-12-02/`, which git does not track. No
e-mail address or other contact detail appears in the pass's saved records or logs.
