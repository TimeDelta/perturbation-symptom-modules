# Resting concentrations S0 in brain for the saturation constant e = K / (K + S0): pass SAT-B, tier 1 in part (12 December 2026)

A research pass on Fable 5.2 for part (b) of decision 9.167's plan ("an edge's constant is sourced, not learned"; the
owner, 9 December 2026: "yes please"). It proposes and rules nothing. Table beside this record:
`saturation_resting_concentrations_2026-12-12.tsv` (62 rows: 41 with a value, 21 marked not sourced). Progress log:
`saturation_resting_concentrations_2026-12-12.progress.md`. **Corrected on 12 December 2026 by a fix pass on Fable
5.2** for the four blocking findings of the substance check (`saturation_resting_concentrations_2026-12-12.check.md`,
B1 to B4): Pi in section 5, ATP and NAD+ in section 6 and option 1, adenosine's range, and the human microdialysis
glutamate (unit, n, range). Each corrected place carries the date; the log is
`saturation_resting_concentrations_2026-12-12.fix.progress.md`. Saved pages, each with address, time and SHA-256:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SAT-B_pages/`
(texts read through the PubMed connector are saved there as excerpts, `connector_excerpts.md`).

**No graph was measured.** No v5 graph exists on this machine. What the graph holds is read from the code of this
worktree (read-only) and from Human-GEM v2.1.1 at `/home/user/sysbiochalmers/human-gem` (`git describe` v2.1.1;
`model/Human-GEM.yml`). The worktree's `scripts/fetch_raw_sources.sh` still pins v2.0.1, so the ids below are v2.1.1's
and are to be checked against the pin the rebuild uses.

## 1. Where the pass stopped

- **Tier 1, reached with a number:** ATP, creatine-phosphate, Pi (inside and outside cells), NAD+, NADH, pH (both
  sides), glutamate, glutamine, GABA, aspartate, glutathione, lactate, glucose, pyruvate (extracellular), acetyl-CoA
  (cytosol and mitochondria), extracellular dopamine and adenosine, extracellular K+ (measured, beside the model value
  the code holds).
- **Tier 1, read without a usable number:** free Mg2+ (three sources give a method or a figure; a value derived from
  one of them is in 4.2), cAMP (a value for other cell types only), vesicular glutamate (enrichment, no
  concentration), taurine (a ratio only), absolute interstitial Ca2+ and Mg2+ (figures only).
- **Tier 1, not reached:** Ca2+ in the endoplasmic reticulum and mitochondria, cGMP, free ADP and AMP, NADP+ and
  NADPH, the free cytosolic NAD+/NADH ratio, HCO3-, intracellular pyruvate, serotonin, acetylcholine, noradrenaline,
  adrenaline, histamine, glycine, D-serine, melatonin, anandamide, every vesicle-lumen pool, and any direct
  measurement by cell class.
- **Tier 2 (the metabolites the study's targets act on): not started.** It needs the list of targets joined to their
  ligand nodes, which is an engineering query on a built graph or on the curation tables; section 7 says how.
- **Tier 3: a plan only** (section 7).

The reading stopped on the pass's own budget, not on a refusal. Much of the reading went to finding that
magnetic-resonance papers print their concentrations in figures, not text (section 8).

## 2. What the code and Human-GEM hold (read, not measured)

- `mechanistic_pathway_learning/graph/tag_currency_metabolites.py`: `NEVER_CURRENCY_NAMES` has 27 names for 16
  molecules: glycine, D-serine, glutamate, aspartate, GABA, dopamine, serotonin, acetylcholine, noradrenaline,
  adrenaline, histamine, adenosine, taurine, glutamine, melatonin, anandamide.
- `mechanistic_pathway_learning/graph/membrane_potential.py`: `IONS_WITH_A_CONDUCTANCE_TERM = ("Na+", "K+", "Cl-",
  "Ca2+")`, and `RESTING_CONCENTRATION_MILLIMOLAR` already holds eight values: Na+ 145 / 14, K+ 3.5 / 122.9, Cl- 119 /
  5.2 (outside / cytosol; Düsterwald et al. 2018, a pump-leak model of a rodent neuron, so model values and not
  measurements) and Ca2+ 2.0 mM / 70 nM (Raimondo et al. 2015, a review table). So the ions' S0 exist in code for the
  neuron; they were not re-read here.
- Human-GEM v2.1.1 compartments: c, e, g, i, l, m, n, r, x. It has no vesicle compartment;
  `graph/reactome_import.py` adds one ("vesicle lumens become a vesicle compartment v") and neuronal pools named
  `NEURON_<id>`. Which `v` copies a build creates could not be read without a graph.
- Base ids (v2.1.1) are in the table's first column; GABA is named "4-aminobutyrate" (MAM00970), chloride MAM01442.

## 3. Method families, and what each one's number is

The uniform-method rule asks for one method across the nodes compared. S0 enters e beside a K, so every edge
compares S0 across nodes implicitly. The sources read fall into six families that do not measure the same quantity:

| Family | What the number is | Free or total | Compartment it can resolve | Nodes read |
|---|---|---|---|---|
| A. 31P-MRS, human, in vivo | mM per tissue volume, all cells | MR-visible: ATP mostly Mg-bound; NAD total; Pi free | inside against outside cells for pH; for Pi two pool sizes per tissue, not two concentrations (section 5) | ATP, PCr, Pi, NAD+, NADH, pH |
| B. 1H-MRS, human, in vivo | mM per tissue, all cells and all intracellular compartments, vesicles included | total | none | Glu, Gln, GABA, Asp, GSH, Lac, Glc, Asc, inositol, NAA, creatine |
| C. Microdialysis | extracellular, dialysable | free | extracellular only | glucose, lactate, pyruvate, glutamate, glutamine, GABA, aspartate, dopamine, adenosine, K+ |
| D. Ion-selective microelectrode | extracellular activity | free | extracellular only | K+, pH |
| E. Receptor current as a sensor | concentration at the receptor | free | the synaptic and perisynaptic space | glutamate |
| F. Assay of tissue or fractions, concentration calculated | content divided by water space | total | cytosol against mitochondria by fractionation | acetyl-CoA, choline |

Within A and within B a comparison across nodes is uniform (one sequence, one calibration, one voxel). Across families
it is not, and the table marks it: lactate is 0.8 mM by B (tissue) and 2.9 mM by C (extracellular, patients after
surgery), a difference that is method and compartment together and is **not read as a gradient**. Microdialysis across
transmitters is the rule's stated exception: each row takes its best evidence and carries its recovery method
(no net flux for dopamine; flow regression for the amino acids; in vitro calibration for adenosine; none stated for
the human bedside values).

## 4. Findings, tier 1

### 4.1 Measured (a number read in the source named)

**Energy pools, human occipital lobe, family A.** Zhu et al. 2021 (controls aged about 60, ATP calibrated against an
external phantom): ATP 2.82 ± 0.14 mM (n = 19), PCr 4.79 ± 0.34, Pi 1.01 ± 0.11, NAD+ 0.39 ± 0.02 (n = 8), NADH 0.09 ±
0.02, NAD+/NADH 4.52 ± 0.87, pH 7.035. Ren et al. 2015 (n = 12, aged 43 ± 15) takes ATP = 3 mM as its reference and
against it finds PCr 4.37 ± 0.39, intracellular Pi 0.85 ± 0.11 and extracellular Pi 0.30 ± 0.09 (each a peak area
scaled to the assumed 3 mM of ATP, from a non-localised acquisition: pool sizes per tissue, not concentrations in cell
water or in extracellular fluid; section 5), total NAD 0.28 ± 0.13, UDP-glucose 0.08, pH 6.99 inside and 7.38 outside.
Agreement between the two laboratories: PCr within 10%, Pi within 20%, total NAD 1.7-fold apart (0.48 against 0.28).
Guo et al. 2024: NAD "approximately 0.4 mM" over the whole brain.

**Amino acids and the rest of the 1H profile, human, family B.** van de Bank et al. 2015 (seven subjects, each twice
on four 7 T systems, corrected for relaxation and partial volume) is the one uniform table of this pass, in mM, grey
(posterior cingulate) / white (corona radiata): glutamate 9.4 / 7.2; glutamine 5.2 / 2.4; GABA 1.3 / 1.3; aspartate
3.8 / 2.9; glutathione 1.2 / 1.2; lactate 0.8 / 0.9; ascorbate 2.0 / 2.0; myo-inositol 6.4 / 6.2; NAA+NAAG 12.1 /
13.6; creatine + PCr 8.1 / 7.8; glucose + taurine (one fitted sum) 2.3 / 1.3. Glucose alone: 1.2 ± 0.5 µmol/g,
occipital, 4 T (Tkáč et al. 2009).

**Extracellular fluid.** Human frontal cortex awake, microdialysis at 0.3 µl/min (Reinstrup et al. 2000, abstract):
glucose 1.7 ± 0.9 mM, lactate 2.9 ± 0.9 mM, pyruvate 166 ± 47 µM, glutamate 16 ± 16 µM. The PubMed abstract prints the
glutamate in "mmol/L"; the unit is micromolar on a second source (corrected 12 December 2026; it was "not confirmed"):
Granerud et al. 2025, a scoping review of microdialysis in healthy brain tissue, lists Reinstrup's 16 ± 16 in its
Table 3 under "Glutamate (µmol/L)", with the same glucose, lactate and pyruvate values as the abstract. The review is
a secondary source for the same study, and the article itself was not read. The review also says "Glutamate levels
were measured in four patients" (of the study's nine), and tables three other human studies of glutamate in tissue
taken as healthy: 20.22 ± 3.39 µM (Kanthan 1995, mean ± SEM, temporal lobe, 2 µl/min), 1.66 ± 0.70 µM (Lindvall 2008,
awake, 1 µl/min), and 2.33 ± 1.97 and 2.84 ± 2.43 µM (Buchanan 2016, amygdala and hippocampus, awake, 5 µl/min). So
the human values span twelvefold (1.66 to 20.22 µM) across four studies with different probes, flow rates and
patients, none corrected for recovery; of that heterogeneity the review says it "makes it difficult to compare the
reported values". Those three papers were not read; the values are as the review tables them. Rat dentate gyrus,
dialysis with flow regression (Lerma et al. 1986): glutamate, aspartate and GABA 0.8 to 2.9 µM, glutamine 193.4 µM.
Rat hippocampal slice, NMDA-receptor current (Herman and Jahr 2007): glutamate "near 25 nM"; the same laboratory finds
nanomolar in nucleus accumbens (Chiu and Jahr 2017). Rat nucleus accumbens, no net flux (Parsons and Justice 1992):
dopamine 4.2 ± 0.2 nM. Awake rat striatum (Ballarin et al. 1991, abstract): adenosine 40 to 460 nM, the authors' range
("the physiological adenosine level in striatal extracellular space is in the range 40-460 nM"); 40 nM is their
resting estimate by in vitro calibration of the probe, and the abstract does not say what sets the upper end
(corrected 12 December 2026; this read "adenosine 40 nM"). Mouse cortex (Ding et al. 2016): K+ 4.00 ± 0.17 mM by
microdialysis and 4.16 ± 0.09 mM by microelectrode awake, 3.44 ± 0.11 mM asleep; pH 7.39.

### 4.2 Inferred (by the source or by this pass; not a direct measurement)

- **Acetyl-CoA**, a review's calculation from tissue content (Ronowska et al. 2018): "in the range of 10 and 7
  μmol/L" in neuronal mitochondria and cytoplasm; total, not free.
- **Free creatine** about 3.3 to 3.7 mM, this pass's subtraction of PCr (family A) from creatine + PCr (family B):
  cross-method, so method-dependent.
- **Tissue to extracellular ratios**, this pass's division of family B by family C: glutamine 5.2 mM / 0.19 mM = 27
  (Lerma's own figure is "less than 100"); glutamate 9.4 mM / 0.8 to 2.9 µM = 3,200 to 11,800 by dialysis, and 380,000
  against 25 nM. Cross-method and cross-species.
- **Free Mg2+ and the share of ATP that is MgATP** (added 12 December 2026; the derivation is the substance check's,
  recomputed here from the paper's text). Ren et al. 2015 give [Mg2+] = kd (δATP − δα−β) / (δα−β − δMgATP) (their Eq.
  10) with kd = 0.05 mM and limiting shifts 10.82 and 8.32 ppm, and their Table 1 prints α-ATP at −7.56 ± 0.02 and
  β-ATP at −16.15 ± 0.05 ppm, so δα−β = 8.59 and free Mg2+ = 0.05 × 2.23 / 0.27 = about 0.41 mM (0.34 to 0.52 mM for
  δα−β of 8.64 to 8.54). Their Eq. 11, [MgATP] = [Mg2+] / (kd + [Mg2+]) × [ATP], then puts about 89% of ATP as MgATP
  (87 to 91%), leaving about 11% uncomplexed. The paper's own Mg2+ value is in its Fig. 2b, not read, and the result
  turns on the calibration constants, so this is inferred, not a printed measurement.
- **Assigning a tissue average to the cytosolic copy.** Families A and B cannot separate cytosol from mitochondria,
  nucleus or vesicles, nor neurons from glia. The table writes them on the `c` copy as an assignment, not a finding.
- **A worked e, for illustration only** (both numbers from Ronowska et al. 2018, its Tables 1 and 2, not from BRENDA):
  acetyl-CoA at aspartate N-acetyltransferase, Km 58 µM and S0 about 10 µM (mitochondria), e = 58 / 68 = 0.85; at
  citrate synthase, Km 4.8 µM, e = 4.8 / 14.8 = 0.32. One node, two edges, e differing 2.7-fold: note (3) of 9.81
  ("the same metabolite can saturate one enzyme and sit far below the Km of another") shown on sourced numbers.

### 4.3 What no source read settles

1. **Extracellular glutamate** differs by three orders of magnitude by method: 25 nM (receptor current, slice), 0.8
   to 2.9 µM (rat dialysis), 1.7 to 20 µM (human dialysis, four studies as Granerud et al. 2025 tables them, a
   twelvefold span within the one method; Reinstrup's 16 µM is one of the four; corrected 12 December 2026, this
   read "16 µM (human bedside dialysis)"). The authors of the first argue the dialysis values
   cannot be what receptors see ("many receptors ... would be activated or desensitized"). e on every edge leaving
   extracellular glutamate turns on which is taken.
2. **Free against total** for the nucleotide pools. The whole-tissue NAD+/NADH of 4.5 is not the free cytosolic
   ratio that a dehydrogenase edge sees; no source for the free ratio, for free ADP or AMP, or for NADP(H) was read.
3. **Cell class.** No measurement by cell class in tissue was read. What was read: a neuronal marker (NAA) is uniform
   and glutamine, held to be glial, shows the largest grey/white ratio (2.2); acetyl-CoA in cell lines (microglial N9
   15.9, astroglial C6 4.5, cholinergic SN56 7.2 to 10.9 µM), which are lines, not cells in tissue. The intracellular
   chloride the code holds is neuronal, and decision 9.112 already records its per-class question.
4. **Free Mg2+ as a printed value** (a derived one is in 4.2), **cAMP in brain**, **vesicle-lumen concentrations**,
   **Ca2+ in the stores**: section 1.
5. **The unit of the human microdialysis glutamate**: closed on 12 December 2026. It is micromolar on Granerud et al.
   2025's Table 3, a secondary source; Reinstrup et al. 2000's own text is still the primary check. What stays open
   is which human value, if any, to take (point 1).
6. **Which ATP species each enzyme's Km refers to**, MgATP or uncomplexed ATP (added 12 December 2026): read for no
   edge. With about 89% of ATP as MgATP (4.2), S0 for an ATP edge is about 2.5 mM or about 0.3 mM of the 2.8 mM
   measured, by the answer. How much of NAD+ is bound: no source read says.

## 5. Compartment, region and cell class: what the evidence read supports

- **Compartment matters by orders of magnitude** for every transmitter read (tissue to extracellular 27-fold for
  glutamine, thousands-fold for glutamate); pH differs by 0.4 unit. One S0 per node cannot stand for both the `c` and
  the `e` copy. **Pi is not evidence for this** (corrected 12 December 2026; the sentence read "and by 2.8-fold for
  Pi"). Ren et al. 2015's 0.85 and 0.30 mM are each peak's area scaled to gamma-ATP taken as 3 mM, from a
  non-localised acquisition, and the authors call them "two distinct pools of Pi with an intensity ratio of ~ 1 : 3".
  They are pool sizes per tissue, and 2.8 is a ratio of amounts. The concentration in each pool's own water is the
  amount divided by the share of tissue volume the pool occupies, which no source read gives; divided so, the ratio
  shrinks and may reverse. So whether Pi is higher inside or outside cells is not shown, and 0.30 mM is not usable as
  S0 of the `e` copy as it stands. Cytosol against mitochondria was read for acetyl-CoA only (10 against 7 µM,
  calculated).
- **Region matters modestly for the pools read**: grey against white 1.3-fold for glutamate and aspartate, 2.2-fold
  for glutamine, none for GABA, glutathione, lactate, ATP or NAD; PCr higher in grey; acetyl-CoA 7.0 (cerebrum) to
  11.8 µM (thalamus), 1.7-fold. Emir et al. 2012 report "significant differences in neurochemical profiles" across
  six regions, numbers in figures (not read). Extracellular monoamines are regional by nature (a terminal field), and
  the one dopamine value is for nucleus accumbens.
- **Sleep and wake** move extracellular K+ by about 0.5 mM (4.0 to 4.2 awake, 3.4 asleep), which brackets the 3.5 mM
  the code holds.
- **Cell class**: not settled (4.3, point 3).

## 6. What this means for the plan of 9.167 (the pass's reading; nothing ruled)

- **Which S0 belongs beside K.** A Km is measured against the free substrate in the assay, so the S0 closest to
  physiology is the free concentration in the compartment and cell where the enzyme sits. Families C, D and E give
  that for the extracellular copies. Families A, B and F give tissue totals; for small molecules that are little
  bound (glutamate, glutamine, PCr, Pi, lactate, glucose) total is near free, though the tissue average still mixes
  cells and compartments, and vesicular glutamate is inside the total. For NADH (protein-bound) and acetyl-CoA (a
  total calculated from tissue content) the total overstates the free pool by an amount no source read gives. For
  NAD+ no source read says how much is bound, so whether its total overstates the free pool, and by how much, is not
  known. For ATP the amount is in a source read (corrected 12 December 2026; ATP stood with NADH in the sentence
  before): about 89% of it is MgATP (4.2). Which species an enzyme's Km refers to, MgATP or uncomplexed ATP, is a
  property of each assay and was read for no edge, so S0 on an ATP edge is near the total (about 2.5 of 2.8 mM) where
  the Km is for MgATP and about a tenth of it (about 0.3 mM) where it is for uncomplexed ATP.
- **A group value is not supported by the spread read.** Row 9.167 asks that a group value be "stated with how far
  the sourced values within the group spread". Within family B the values run from 0.8 to 12.1 mM (15-fold; 40-fold
  with scyllo-inositol at 0.3); within family A from 0.08 to 4.8 mM (60-fold); across the extracellular transmitters
  read from 4 nM (dopamine) to 193 µM (glutamine), 46,000-fold. A group median would be wrong by more than e is
  sensitive to on most edges.
- **Where S0 is far below K the edge is linear anyway** (e near 1), and where S0 is far above K the edge is near
  saturation (e near 0): the worked example shows both on one node. So the sourced S0 matter most for the abundant
  pools (glutamate, glutamine, ATP, PCr, NAA at millimolar), which is where family A and B are strongest.

## 7. Plan for the rest

- **Finish tier 1** (a second Fable pass, short): the not-reached list of section 1, starting with the sources named
  in section 8 as not opened. For the 1H-MRS pools, the meta-analysis table of Gudmundson et al. 2023 is the best
  uniform source and needs the owner to open its repository (section 8).
- **Tier 2.** Engineering first: from the curation tables or the v5 graph, list the metabolite nodes that are the
  ligand of an edge into a protein the study's treatments target (`substrate_of`, `cofactor_of`, metabolite
  `activates` / `inhibits`, transport), with their compartments. Then a Fable pass sources S0 for that list in the
  family order A or B (human, in vivo), then C with a stated recovery method, then F.
- **Tier 3**, the remaining Human-GEM metabolites (thousands of copies): no brain measurement exists for most. Three
  candidate uniform sources, none read in this pass, each to be appraised by a Fable pass before use: (i) HMDB's
  normal cerebrospinal-fluid concentrations as the extracellular stand-in; (ii) a single absolute-quantitation
  metabolomics dataset of mammalian cells as the intracellular stand-in (uniform method, not brain); (iii) rapidly
  frozen rodent brain assays for the glycolytic and TCA intermediates. Under 9.167's plan every node none of them
  covers leaves its edges linear.

## 8. Sources that failed, refused or were not opened

- github.com/agudmundson/mrs-database (the data behind Gudmundson et al. 2023): `experiments/read_public_page.py`
  answered HTTP 403; recorded as a refusal and not read around. Address for the owner:
  https://github.com/agudmundson/mrs-database
- Zhu et al. 2015 PNAS (PMC4352772): the PubMed connector returned no full text, Europe PMC answered 500 (retried),
  BioC "No result can be found"; second source used: Zhu et al. 2021, the same assay.
- Europe PMC's REST service timed out or answered 500 / 503 several times; each was retried on the same host, and
  NCBI's BioC service was the second source for full texts and abstracts.
- Values printed only in figures (not read): Tkáč 2009 Fig. 4, Emir 2012, Terpstra 2016 (1H profiles by region); Ren
  2015 Fig. 2b and Zhu 2021 Fig. 4 (free Mg2+); Ding 2016 figures and table S1 (absolute Ca2+ and Mg2+ outside cells).
- Erecińska and Silver 1994 (PMIDs 7972852, 7698493): no abstract in the service; not read.
- One Consensus search was made (abstracts and excerpts only; no Consensus full text was read or quoted).

## 9. Options for the owner

1. **What S0 means where free and total differ.** (a) Free concentration in the enzyme's compartment only; nodes
   with only a tissue total stay linear. Closest to physiology, smallest coverage. (b) Free where measured; the
   tissue total as a marked stand-in for the little-bound small molecules (glutamate, glutamine, GABA, aspartate,
   lactate, glucose, PCr, Pi), and linear for NADH and acetyl-CoA until a free value is sourced. (c) Total
   everywhere it is the only number, marked. The pass leans to (b) for those; (c) puts an overstatement of unknown
   size into e for NADH and acetyl-CoA.
   **ATP and NAD+ are not in (b)'s linear group; they are open** (corrected 12 December 2026; (b) had "linear for ATP,
   NAD(H), acetyl-CoA"). "Linear" is e = 1, the statement that S0 is far below K, which is the least supported
   choice for a pool measured at 2.8 mM, and section 6 says sourced S0 matter most for ATP. For ATP the question is
   which species each Km refers to, read for no edge: about 89% of ATP is MgATP (4.2), so the total overstates S0 by
   about 12% where the Km is for MgATP, and about ninefold where it is for uncomplexed ATP. The choices for the
   owner are the marked total, or the total times the MgATP share (about 2.5 mM), on every ATP edge until its Km's
   species is read, or each edge held until it is read. For NAD+ no source read says how much is bound (the
   bound-pool reason was read for NADH only), so its total is a stand-in of unknown bias: marked total, or held.
2. **Extracellular glutamate.** (a) The receptor-based 25 nM, the quantity a receptor or transporter edge sees, from
   rat slice. (b) A dialysis value, the same family as the other transmitters, but argued by (a)'s
   authors not to be what receptors see; human values exist but are not one value: 1.7 to 20 µM across four studies,
   none corrected for recovery (Reinstrup's 16 µM is one of them; 4.1), beside 0.8 to 2.9 µM in rat (corrected 12
   December 2026; this read "human available"). (c) Record both and leave glutamate's extracellular edges linear until
   ruled. The microdialysis exception of the uniform-method rule already lets each transmitter take its best
   evidence, so (a) does not break the rule.
3. **Intracellular copies other than `c`.** (a) The tissue value on `c` only, other copies linear; (b) the tissue
   value on every intracellular copy, marked as an assignment.
4. **Cell class and region.** (a) One S0 per node and compartment, tissue or grey-matter average, with the per-class
   question parked beside 9.112's; (b) grey and white kept as two values where read; (c) wait for per-class
   evidence before any S0 is used. The pass read no per-class measurement, so (a) or (b) is all the evidence carries.
5. **A group value where S0 is unsourced.** The spreads in section 6 argue for leaving such edges linear; the
   alternative is a group value per family with its 15- to 46,000-fold spread stated.
6. **Ions.** Keep the code's model values as S0 as well (one source for the electrical layer and the saturation
   constants), or take measured values where read (K+ outside 4.0 to 4.2 mM awake against the model's 3.5).

## 10. Works relied on (for the Opus licence and bibliography steps)

| Work | Identifier | Copy read | Used for |
|---|---|---|---|
| Zhu et al. 2021, Metabolites 11:145 | PMID 33804401, PMC8000945, doi 10.3390/metabo11030145 | Europe PMC full text (`258c43e229261324.txt`); its licence element reads CC BY 4.0 | ATP, PCr, Pi, NAD+, NADH, pH |
| Ren, Sherry, Malloy 2015, NMR Biomed 28:1455 | PMID 26404723, PMC4772768, doi 10.1002/nbm.3384 | PubMed connector full text (author manuscript), excerpts saved | PCr, the two Pi pools, NAD, pH; Eq. 10 and 11 and the Table 1 shifts (free Mg2+ and the MgATP share, re-read in full by the fix pass, 12 December 2026; excerpts `SAT-B_fix_pages/ren2015_excerpts.md`) |
| Guo et al. 2024, Front Neurosci | PMID 38911598, PMC11190064, doi 10.3389/fnins.2024.1389111 | BioC (`de8ec321716b161c.txt`); licence infon reads CC BY | NAD about 0.4 mM; grey against white |
| van de Bank et al. 2015, NMR Biomed 28:306 | PMID 25581510, doi 10.1002/nbm.3252 | BioC (`42527d9abbebc9d1.txt`) | the 1H-MRS table |
| Tkáč et al. 2009, Magn Reson Med 62:868 | PMID 19591201, PMC2843548, doi 10.1002/mrm.22086 | BioC (`ee7cde9ac16586f9.txt`) | glucose 1.2 µmol/g |
| Pouwels and Frahm 1998, Magn Reson Med | PMID 9438437, doi 10.1002/mrm.1910390110 | abstract, BioC (`14c19d961ebefcc9.txt`), first seen via Consensus | grey > white, qualitative |
| Emir et al. 2012, NMR Biomed | PMID 21766380, PMC3197892, doi 10.1002/nbm.1727 | BioC (`560b18093749b8b4.txt`) | regional differences, qualitative |
| Reinstrup et al. 2000, Neurosurgery 47:701 | PMID 10981758, doi 10.1097/00006123-200009000-00035 | abstract (PubMed connector) | human extracellular glucose, lactate, pyruvate, glutamate |
| Granerud et al. 2025, a scoping review of cerebral microdialysis values in healthy brain tissue (added 12 December 2026) | PMID 40055196, PMC11889025, doi 10.1007/s00701-025-06424-8 | BioC, read by the substance check and re-read by the fix pass (`SAT-B_check_pages/bd9b2b4e6da3c837.txt`, beside `SAT-B_pages/`); licence infon reads CC BY-NC-ND 4.0 | second, secondary source for Reinstrup's four values and the glutamate unit; n = 4 for glutamate; the other human glutamate values (Kanthan 1995, Lindvall 2008, Buchanan 2016, not read) |
| Hutchinson et al. 2015, Intensive Care Med | PMID 26194024, doi 10.1007/s00134-015-3930-y | BioC (`0a132cb94e80c180.txt`) | checked for the glutamate unit; holds none |
| Lerma et al. 1986, Brain Res | PMID 3790989 | abstract, BioC (`f19a33dbff9b5692.txt`) | rat extracellular amino acids |
| Herman and Jahr 2007, J Neurosci 27:9736 | PMID 17804634, PMC2670936, doi 10.1523/JNEUROSCI.3009-07.2007 | abstract (PubMed connector) | glutamate 25 nM |
| Chiu and Jahr 2017, Cell Rep 18:2576 | PMID 28297662, PMC5388241, doi 10.1016/j.celrep.2017.02.047 | abstract (PubMed connector) | nanomolar glutamate, second region |
| Parsons and Justice 1992, J Neurochem | PMID 1727431 | abstract, BioC (`f35008ab8bcad891.txt`) | dopamine 4.2 nM |
| Ballarin et al. 1991, Acta Physiol Scand | PMID 1877368 | abstract, BioC (`7d49765df00dca8c.txt`) | adenosine 40 to 460 nM (the authors' range; 40 nM the resting estimate) |
| Ding et al. 2016, Science 352:550 | PMID 27126038, doi 10.1126/science.aad4821 | BioC, author manuscript (`efa1844ec5a8312b.txt`) | extracellular K+, pH |
| Ronowska et al. 2018, Front Cell Neurosci 12 | PMID 30050410, doi 10.3389/fncel.2018.00169 | BioC (`1dbf6f4771b53ccb.txt`); licence infon reads CC BY | acetyl-CoA, choline, the Km of the worked example (a review; primary papers not read) |
| Koschinski and Zaccolo 2017, Sci Rep 7 | PMID 29074866, doi 10.1038/s41598-017-13021-y | BioC (`c7e8c602fe1ecf4c.txt`); licence infon reads CC BY 4.0 | cAMP about 1 µM, not brain |
| Burger et al. 1989, Neuron | PMID 2577130 | abstract, BioC (`cff7b6aed4ab2d2c.txt`) | vesicular glutamate, no number |
| Iotti et al. 1996, NMR Biomed | PMID 8842030 | abstract, BioC (`edca69cf92a706c7.txt`) | free Mg2+ method, no number |
| Gudmundson et al. 2023, Anal Biochem | PMID 37423487, PMC10561665, doi 10.1016/j.ab.2023.115227 | BioC (`724982e7f1195298.txt`) | named as the owed uniform source; no value taken |

Eight works rest on their abstract alone and say so above. Identifiers were checked against the saved copies'
own fields where the copy carries them (PMID, DOI, volume, first page); a volume or page the copy does not carry is
left out. The licence notes in this table are what the saved copies
print, recorded in passing; verifying them is the Opus step. Düsterwald et al. 2018 and Raimondo et al. 2015 are
cited from the code's comments and were not re-read.
