# Ion currency nodes: resting concentrations, buffering and regulation constants from the literature (decision 9.114)

Research pass of 5 December 2026, on Fable (claude-fable-5-2) throughout; no fallback occurred. Progress log:
`ion_currency_constants_buffering_2026-12-05.progress.md` beside this file. Not registered, not pushed.

**What this is for.** Row 9.114 of `docs/open_decisions.md` records the owner's proposal (7 November 2026) to fix the
currency edges from the literature instead of learning them, and the owner's ruling that the graph counts and
mappings wait for the signalling layer while "reading the constants and buffering capacities from the literature does
not depend on the graph and may go ahead". This record is that reading for the four ion currency nodes, Ca2+, Na+, K+
and Cl-. **No graph was opened and no number here is a measurement on a graph.** Nothing here is a ruling; where a
finding bears on how the row could be decided it is marked "for the owner".

**How it was read.** Open-access full texts through Europe PMC's REST service on `www.ebi.ac.uk`
(`experiments/read_public_page.py`, one request a second), abstracts through Europe PMC core records, GtoPdb's REST
API on `www.guidetopharmacology.org` (key injected by the proxy), one Consensus search and seven PubMed connector
calls. Saved copies are in `data/raw/public_pages/ion_currency_2026-12-05/` (under `data/raw/`, so not committed):
`index.json` there maps each PMCID to its saved file and SHA-256, and `gtopdb/index.jsonl` each GtoPdb address to its
time and SHA-256. Section 7 lists what was read in full, what as abstract only, and what could not be read.

**Reading the tables.** "Full text" means the value was read in the article's text or table. "Abstract" means it was
read in the abstract only, so preparation details outside the abstract (temperature above all) were not seen and are
written "not in the part read". A value quoted from a review is marked "compiled" and names the primary the review
cites; a review repeating a primary is one source, not two. Under the uniform-method rule of `CLAUDE.md`, every row
carries its method and preparation, and each table ends with which comparisons are method-dependent.

## 1. Question 1: cytosolic free concentrations at rest

| # | Ion | Value | Units | Cell type | Preparation | Temperature | Method | Source | Second source |
|---|---|---|---|---|---|---|---|---|---|
| 1.1 | Ca2+ | 32-59 | nM | pyramidal neuron, proximal apical dendrite (the abstract; Matthews and Dietrich 2015 class it as CA1; species not in the part read) | preparation not in the part read | not in the part read | two-photon, single-wavelength indicator calibrated at saturation | Maravall et al. 2000, abstract | row 1.2 (other laboratory, other method) |
| 1.2 | Ca2+ | 57 +/- 8 | nM | CA1 pyramidal neuron, apical dendrite (species not captured) | acute slice, whole cell, just outside the pipette tip (n = 35 cells for the dendritic average) | recording temperature not captured; the readout is stated insensitive over 19-36 C | two-photon fluorescence lifetime imaging of OGB-1 | Zheng et al. 2015, full text | row 1.1 |
| 1.3 | Ca2+ | 82.4 +/- 15.8 (mean, SD; n = 223 cells) | nM | layer 2/3 neurons, somatosensory cortex (species not captured) | in vivo | body temperature (in vivo) | OGB-1 lifetime imaging | Zheng et al. 2015, full text | none read |
| 1.4 | Ca2+ | 83 +/- 36 (mean, SD; n = 417) | nM | dendritic spine heads, CA1 pyramidal | acute slice | as 1.2 | OGB-1 lifetime imaging | Zheng et al. 2015, full text | none read |
| 1.5 | Ca2+ | 70 | nM | neuron, "typical rest" | compiled | n/a | compiled (Table 1 of the review) | Raimondo et al. 2015, full text | rows 1.1-1.4 bracket it |
| 1.6 | Na+ | 8.9 +/- 3.8 (mean, SD) | mM | hippocampal neurons (rat) | dissociated culture, CO2/HCO3- saline, 3 mM K+ | not in the part read | SBFI fluorescence ratio imaging | Rose and Ransom 1997, abstract | row 1.7 |
| 1.7 | Na+ | 10 | mM | neuron, "typical rest" | compiled; the review cites Dietzel et al., Diarra et al. and Rose and Konnerth, not row 1.6 | n/a | compiled | Raimondo et al. 2015, full text | row 1.6 |
| 1.8 | Na+ | 14.6 +/- 4.9 (mean, SD) | mM | hippocampal astrocytes (rat) | culture, CO2/HCO3- saline, 3 mM K+ | not in the part read | SBFI-AM ratio imaging | Rose and Ransom 1996, abstract | row 1.9 |
| 1.9 | Na+ | 10-17 | mM | astrocytes | compiled (Kirischuk et al. 2012; Rose and Karus 2013; Felix et al. 2020) | n/a | compiled | Felix et al. 2020 review, full text | row 1.8 |
| 1.10 | Na+ | about 25 (activity) | mM | glial cells, olfactory cortex (guinea pig) | brain slice, cells with resting potential beyond -80 mV | not in the part read | ion-sensitive microelectrode; an activity, not a concentration | Ballanyi, Grafe, ten Bruggencate 1987, abstract | disagrees with 1.8-1.9, see note |
| 1.11 | K+ | 93.6 +/- 14.9 (activity; n = 14) | mM | hypoglossal (XII) neurons (adult rat) | in vitro (the title); slice not stated in the part read | not in the part read | K+-selective microelectrode; an activity | Jiang and Haddad 1991, abstract | none independent (1.12 cites it) |
| 1.12 | K+ | 96 | mM | neuron, "typical rest" | compiled from row 1.11 | n/a | compiled | Raimondo et al. 2015, full text | same primary as 1.11; the review prints 96 where the abstract gives 93.6 |
| 1.13 | K+ | "around 140" | mM | neurons | a premise cited in the paper's introduction, not its measurement | n/a | cited value | Groschup et al. 2024, full text | none read |
| 1.14 | K+ | 133 +/- 1 | mM | astrocytes | preparation not in the part read | not in the part read | optical K+ imaging with in situ calibration | Rimmele and Chatton 2014, abstract | none read |
| 1.15 | K+ | about 66 (activity) | mM | glial cells, olfactory cortex (guinea pig) | brain slice | not in the part read | ion-sensitive microelectrode; an activity | Ballanyi et al. 1987, abstract | disagrees with 1.14, see note |
| 1.16 | Cl- | 6 +/- 2 | mM | layer 2/3 cortical neurons (adult mouse) | in vivo, anaesthetised and awake; no somato-dendritic gradient found | body temperature (in vivo) | SuperClomeleon ratio imaging, two-photon | Boffi et al. 2018, abstract (through Consensus) | row 1.17 |
| 1.17 | Cl- | 7 | mM | neuron, "typical rest" | compiled; the review cites Raimondo et al. and Ellender et al. | n/a | compiled | Raimondo et al. 2015, full text | row 1.16 |
| 1.18 | Cl- | 5.2 | mM | adult neuron | the steady state of a biophysical model, called "a typical baseline [Cl-]i for adult neurons"; with it [Na+]i 14.0 and [K+]i 122.9 mM | n/a | model value, not a measurement | Duesterwald et al. 2018, full text | rows 1.16-1.17 |
| 1.19 | Cl- | about 6 (activity) | mM | glial cells, olfactory cortex (guinea pig) | brain slice | not in the part read | ion-sensitive microelectrode; an activity | Ballanyi et al. 1987, abstract | none read |

Notes on the table.

- **Calcium.** Two laboratories and two optical methods put resting dendritic Ca2+ in CA1 pyramidal neurons at
  32-59 nM and 57 nM; the in vivo and spine values are higher (82-83 nM), which Zheng et al. attribute to network
  activity absent from quiescent slices. Row 9.114's own "70 nM" matches the compiled value of row 1.5. Comparing the
  slice and the in vivo numbers is a comparison across preparations and is method-dependent.
- **Potassium is the weakly measured one.** The only direct neuronal measurement found is an activity from a K+
  electrode (93.6 mM), and the "140 mM" in recent papers is a cited premise. An electrode reports activity; with an
  activity coefficient near 0.75 (a textbook figure, not read in a source here) 94 mM activity is about 125 mM
  concentration, which would reconcile the two, but that conversion is this record's and not a source's. **Rows 1.11
  and 1.13-1.14 are not comparable as they stand (activity against concentration): method-dependent.** The same
  holds for the glial activities of rows 1.10, 1.15 and 1.19 against the optical concentrations of rows 1.8 and 1.14:
  Na+ 25 against 14.6 mM and K+ 66 against 133 mM are disagreements recorded here and not settled; species,
  preparation and method all differ.
- **Chloride.** In vivo imaging (6 +/- 2 mM) and the compiled 7 mM agree. Chloride is the ion whose resting value
  depends most on the cell and its age (KCC2 deletion raised it to about 26 +/- 8 mM in the same study), so a single
  node value is a choice of population.
- **Sodium.** 8.9 mM (culture, SBFI) and the compiled 10 mM agree for neurons; astrocytes sit higher, 10-17 mM.

## 2. Question 2: buffering

### 2a. Calcium: endogenous buffer capacity (kappa_S, the ratio of bound to free Ca2+ changes)

Rows 2.1-2.16 are from Table 1 of Matthews and Dietrich 2015 (full text), which names the primary and the method of
each; where the primary's abstract was also read, its wording is the second source. Temperature is not a column of
that table and was seen for one row only.

| # | Value (kappa_S) | Cell type | Preparation | Temperature | Method (as the review classes it) | Source | Second source |
|---|---|---|---|---|---|---|---|
| 2.1 | 14-22 | CA1 pyramidal spine | acute slice | not in the part read | added buffer; dye loading | Sabatini et al. 2002, in Matthews and Dietrich 2015 | Sabatini abstract: "low endogenous Ca2+ buffer capacity" (no number) |
| 2.2 | 28-32 | CA1 pyramidal dendrite | acute slice | not in the part read | added buffer; dye loading | Sabatini et al. 2002, in the review | Rozsa et al. 2004 in the same table: 27 |
| 2.3 | 44-80 | CA1 pyramidal proximal apical dendrite | acute slice | not in the part read | dye loading, single wavelength | Maravall et al. 2000, abstract | **disagrees in range** with the review's rows for the same paper: 41-101 (adult) and 24-68 (juvenile) |
| 2.4 | 168-207 | CA1 pyramidal dendrite | acute slice | 37 C (abstract: transients "at 37 degrees C") | added buffer (fura-2 20-250 uM); bolus loading | Helmchen, Imoto, Sakmann 1996, in the review | abstract read, holds no kappa value |
| 2.5 | 105-135 | layer 5 pyramidal neuron dendrite | acute slice | as 2.4 | as 2.4 | Helmchen et al. 1996, in the review | none read |
| 2.6 | 19 (spine), 62 (dendrite) | cortical pyramidal neuron | acute slice | not in the part read | added buffer, 20-30 min | Cornelisse et al. 2007, in the review | none read |
| 2.7 | 185 | layer 2/3 pyramidal neuron | acute slice | not in the part read | added buffer; dye loading | Kaiser et al. 2001, in the review | none read |
| 2.8 | 285 | cortical bitufted interneuron | acute slice | not in the part read | added buffer; dye loading | Kaiser et al. 2001, in the review | none read |
| 2.9 | 90-124; 150-300 | dentate granule cell dendrite | acute slice; calbindin knockout for the lower range | not in the part read | added buffer at 40 min and at 8 min | Matthews et al. 2013, in the review | Stocca et al. 2008 in the same table: 150-300 adult, 50-100 juvenile; Mueller et al. 2005: 200 (soma, immunohistochemistry) |
| 2.10 | 17-25 (Kd 0.5 uM) | dentate granule cell axon | acute slice | not in the part read | added buffer | Jackson and Redman 2003, in the review | none read |
| 2.11 | 202-214 | dentate gyrus basket cell (parvalbumin) | acute slice | not in the part read | added buffer, 20-30 min | Aponte et al. 2008, in the review | none read |
| 2.12 | 15-33; 28-31 | hippocampal O-LM interneuron | acute slice | not in the part read | dye loading; added buffer | Liao and Lien 2009; Matthews et al. 2013, in the review | the two primaries agree |
| 2.13 | about 2000 (P15); about 900 (P6) | cerebellar Purkinje cell (rat) | acute slice | not in the part read | titration against fura-2 at 1.75-3.5 mM | Fierro and Llano 1996, abstract | Matthews and Dietrich: 2000; Maeda et al. 1999 (culture): 1200-2000; Eisner et al. 2023: "maximum values of ~2,000" |
| 2.14 | 21 (immobile and slowly mobile only); 40-46; 26-71 | calyx of Held terminal | acute brainstem slice | not in the part read | several recordings at different dye concentrations after washout (21); original added-buffer procedure (40-46; 26-71) | Eisner et al. 2023, full text (21 and 40-46) | Helmchen et al. 1997 in Matthews and Dietrich: 26-71 |
| 2.15 | 96-117 (juvenile); 176 (adult); Kd 0.2-0.3 uM | substantia nigra dopamine neuron | acute slice | not in the part read | dye loading | Foehring et al. 2009, in the review | none read |
| 2.16 | 40; 40; 75; 30-55 | bovine adrenal chromaffin cell | isolated cells | not in the part read | flash photolysis (40, Kd about 100 uM); perforated patch after loading (40); dye loading and unloading (75); flux against free Ca2+ (30-55) | Xu et al. 1997; Zhou and Neher 1993; Neher and Augustine 1992; Naraghi et al. 1998, in the review | Eisner et al. 2023: fixed buffer Kd "~100 uM", ratio 40; Neher and Augustine abstract: "98-99% of the Ca2+ entering the cell normally is taken up by this buffer" (kappa 49-99) |
| 2.17 | 15-300 typical; about 2000 maximum | neurons and neuroendocrine cells | summary statement | n/a | compiled | Eisner et al. 2023, full text, section 9.1 | the rows above |

What kappa_S means for the edge the row proposes. With total and free calcium related by
d[Ca]total = (1 + kappa_S) d[Ca]free, a pool's sensitivity to a calcium flux is 1/(1 + kappa_S): 0.048 at kappa 20
(a spine), 0.0099 at 100 (a pyramidal dendrite), 0.0005 at 2000 (a Purkinje cell). Eisner et al. state the same
range in their words: "the fraction of free Ca2+ in the cytosol varies typically between ~0.3% and ~7% of total
[Ca2+]i at equilibrium but can be as low as 0.05%".

Method-dependence (all from the two reviews, full text). The added-buffer and dye-loading methods do not need the
cell's volume but do not say which buffer is counted; mobile buffers wash out during whole-cell recording
(calbindin-D28k "with a time constant of ~10 min"), so a value depends on how long the cell was dialysed, and the
calyx of Held gives 21 by one procedure and 40-46 by another. Matthews and Dietrich mark most rows "no check of
gamma" (the extrusion rate was assumed constant). **So differences between cell types measured in different
laboratories are method-dependent unless the same procedure was used; the within-paper contrasts (spine against
dendrite in rows 2.1-2.2 and 2.6, P6 against P15 in row 2.13, pyramidal against bitufted in rows 2.7-2.8) are the
ones that are one method.** kappa_S is also a function of [Ca2+]: it falls as buffers saturate, so each value holds
near rest.

### 2b. Calcium: the main buffers, their Kd and their concentrations

| # | Buffer | Value | Units | Cell type or material | Preparation | Temperature | Method | Source | Second source |
|---|---|---|---|---|---|---|---|---|---|
| 2.18 | parvalbumin | Kd 0.012 measured; 0.16 apparent at pH 7.2, 1 mM Mg2+ | uM | fish and frog muscle protein, chromaffin cell data (the review's footnotes) | purified protein | about 20 C | compiled from several studies | Eisner et al. 2023, Table 1 | none read independently |
| 2.19 | calbindin-D28k | Kapp 0.31, Hill slope 1.1 (pair constants 0.41 and 0.24); 0.434 apparent at 1 mM Mg2+ | uM | recombinant protein | in solution | 20 C | compiled | Eisner et al. 2023, Tables 1-2 | Faas et al. 2011, Table 1: Kd 0.393 uM at 35 C, Ca2+ uncaging; agree within temperature |
| 2.20 | calretinin | Kapp 1.38, Hill slope 1.5 (pair constants 2.8 and 0.068) | uM | recombinant protein | in solution | not in the part read | compiled | Eisner et al. 2023, Table 2 | none read |
| 2.21 | calbindin-D9k | Kapp 0.21, Hill slope 1.2 | uM | recombinant protein | in solution | not in the part read | compiled | Eisner et al. 2023, Table 2 | none read |
| 2.22 | calmodulin, C lobe | Kd(T) 27.8, Kd(R) 0.264, Kd(app) 2.7, nH 1.8 | uM | recombinant protein | in solution, 47-187 uM calmodulin | 35 C | fit of Ca2+ decay after uncaging | Faas et al. 2011, Table 1 | Eisner et al. 2023 Table 2 repeats it (one source) |
| 2.23 | calmodulin, N lobe | Kd(T) 193, Kd(R) 0.788, Kd(app) 12.7, nH 1.9 | uM | as 2.22 | as 2.22 | 35 C | as 2.22 | Faas et al. 2011, Table 1 | as 2.22 |
| 2.24 | ATP | Kd 170 measured; 2,496 apparent at pH 7.2, 1 mM Mg2+ | uM | small molecule | solution, corrected for intracellular conditions | 20 C | compiled | Eisner et al. 2023, Table 1 | none read |
| 2.25 | SERCA (as a buffer) | Kapp 0.41, Hill slope 1.9 | uM | pump protein | compiled | not in the part read | compiled | Eisner et al. 2023, Table 2 | none read |
| 2.26 | calbindin-D28k concentration | about 40 (about 160 uM sites) | uM | dentate granule cell | slice, dialysis with known recombinant protein then immunohistochemistry | n/a | calibrated immunofluorescence | Eisner et al. 2023, section 9.3 | Mueller et al. 2005 as cited in row 2.9 |
| 2.27 | calbindin-D28k concentration | about 45; about 47 | uM | CA1 pyramidal neuron; CA3 stratum radiatum interneuron | as 2.26 | n/a | as 2.26 | Eisner et al. 2023, section 9.3 | none read |
| 2.28 | parvalbumin concentration | about 12; about 565 | uM | dentate basket cell; cerebellar basket cell soma | as 2.26 | n/a | as 2.26 | Eisner et al. 2023, section 9.3 | none read |
| 2.29 | parvalbumin and calbindin-D28k concentration | 116 and 208 (232 and 832 uM sites) | uM | Purkinje cell soma | fixed tissue | n/a | calibrated immunogold counts | Eisner et al. 2023, section 9.3 | an earlier immunogold estimate in the same section: parvalbumin 50-100 uM |

A check that the two halves agree, written out. For one buffer at concentration B with n sites of dissociation
constant K, kappa = n B K / (K + c)^2 at free calcium c. Calbindin in a dentate granule cell: 160 uM sites,
K 0.31 uM, c 0.07 uM gives 160 x 0.31 / (0.38)^2 = 343; with K 0.434 (1 mM Mg2+), 160 x 0.434 / (0.504)^2 = 273.
The measured 150-300 of row 2.9 (adult granule cell dendrites) is that size, and its fall to 90-124 in the calbindin
knockout is the right direction. This is this record's arithmetic, on the sources' numbers.

### 2c. Sodium, potassium and chloride: what stands in for buffering

| # | Ion | Finding | Cell type | Source | Second source |
|---|---|---|---|---|---|
| 2.30 | Na+ | No buffer: "In contrast to the two prototypical ions involved in cellular signaling, Ca2+ and protons, endogenous buffer systems for Na+ are apparently absent and [Na+]i is kept in the mM (not nM) range." So kappa = 0 and a flux changes the free concentration by the amount entered divided by the volume. | astrocytes (the review's subject), stated generally | Felix et al. 2020, full text | none read that states it independently |
| 2.31 | K+ | **No source read states a K+ buffer or its absence.** The sources read treat [K+]i as set by fluxes and volume only (Duesterwald et al. 2018, a model; Raimondo et al. 2015). | neurons | not found | not found |
| 2.32 | Cl- | No chemical buffer is described; the stand-in in the sources is impermeant anions and cell volume, and the two sources read **disagree on what they do**. Glykys et al. 2014 (abstract): "local impermeant anions determine the homeostatic set point for [Cl-]". Duesterwald et al. 2018 (full text): impermeant anions set volume and "do not appreciably modify synaptic signaling properties, contrary to the interpretation of recent experiments (Glykys et al., 2014)"; cation-chloride cotransporters set the driving force. | neurons | Glykys et al. 2014, abstract | Duesterwald et al. 2018, full text (contradicts) |

So for Na+, K+ and Cl- the pool's sensitivity to a flux is the dilution term 1/volume, with no binding ratio in
front of it; the one explicit statement found is for Na+, and for K+ the absence of buffering is this record's
reading of what the sources do not say, not a quoted finding.

## 3. Question 3: regulation constants outside BRENDA

Constants for the targets row 9.114 names, then others that the sources tabulate. "Side" is the face of the membrane
the ion acts on, because several of the row's targets turn out to see the extracellular or a lumenal pool.

### 3a. Calcium

| # | Target | Constant | Value | Units | Side | Cell type and preparation | Temperature | Method | Source | Second source |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | calmodulin, C lobe | Kd(app), nH | 2.7, 1.8 | uM | cytosol | recombinant protein in solution | 35 C | Ca2+ uncaging, kinetic fit | Faas et al. 2011, Table 1 | Eisner et al. 2023 repeats it; no independent second |
| 3.2 | calmodulin, N lobe | Kd(app), nH | 12.7, 1.9 | uM | cytosol | as 3.1 | 35 C | as 3.1 | Faas et al. 2011 | as 3.1 |
| 3.3 | ANO1 (TMEM16A) | K1/2, Hill | 466 at +40 mV; 588 at -40 mV; about 4 | nM | cytosol | TMEM16A, excised inside-out patches (species and expression system not captured in the part read) | not in the part read | patch clamp, Ca2+ dose-response | Ni, Kuan, Chen 2014, full text | the same paper's survey: literature K1/2 "from <100 nM to >2 uM", splice variants differing 4-6 fold. GtoPdb holds no value (target 708, "Activator" only) |
| 3.4 | BEST1 (hBest1) | EC50, Hill | 141; 3.7 | nM | cytosol | human BEST1 transiently expressed in HEK-293; recording configuration not captured | not in the part read | patch clamp | Xiao et al. 2008, full text | "Kd of ~150 nM (for review see Hartzell et al., 2008)", quoted in the same paper; GtoPdb holds none |
| 3.5 | TTYH2, TTYH3 | none | **not anion channels; the Ca2+ they bind is extracellular** | n/a | extracellular | cryo-EM structures; channel recordings in cells | n/a | structure and electrophysiology | Li, Hoel, Brohawn 2021, abstract: "All TTYH structures lack ion conducting pathways and we do not observe TTYH2-dependent channel activity in cells. We conclude TTYHs are not pore forming subunits of anion channels" | Sukalskaia et al. 2021, full text: "we thus conclude that the TTYH family does not form ion channels". Against both: Suzuki and Mizuno 2004 (abstract), the original maxi-Cl- report |
| 3.6 | RYR2 | activation EC50, Hill; inactivation IC50, Hill | 0.26 uM, 3.0 (n = 22); 2.1 mM, 1.3 | uM, mM | cytosol | mouse RyR2 expressed in HEK293, single channels in planar bilayers | not in the part read | bilayer recording | Li and Chen 2001, full text | same paper, [3H]ryanodine binding: EC50 0.22 +/- 0.03 uM, Hill 2.6 (n = 6); GtoPdb: RyR2 inhibited above 1e-3 M |
| 3.7 | RYR3 | activation; inactivation | "at about 100 nM"; "at about 10 mM" | nM, mM | cytosol | rabbit RyR3 in HEK293, bilayers | not in the part read | bilayer recording | Chen et al. 1997, abstract | GtoPdb: RyR3 inhibited above 1e-3 M |
| 3.8 | RYR1 | inactivation | above 1e-4 M | M | cytosol | human, curated | n/a | curated range, no reference attached | GtoPdb, ligand 707 | none read |
| 3.9 | RyR (cerebellar, native) | range of maximal open probability | 1-100 | uM | cytosol | canine cerebellar ER vesicles in bilayers | not in the part read | bilayer recording | Bezprozvanny, Watras, Ehrlich 1991, abstract | none read |
| 3.10 | IP3 receptor (cerebellar, native) | Ca2+ of maximal open probability, bell-shaped | 0.2 | uM | cytosol | as 3.9 | not in the part read | as 3.9 | Bezprozvanny et al. 1991, abstract | GtoPdb lists human IP3R1 as activated at below 7.5e-4 M, no reference attached |
| 3.11 | NALCN | channel block pIC50 | 3.9 (126 uM) | - | **extracellular** | human NALCN complex, curated from PMID 32494638 (Chua et al. 2020) | n/a | curated | GtoPdb, ligand 707 | row 9.114 itself records Chua et al. 2020 as "IC50 319/132 uM" and the compartment as extracellular (read on Fable 7 November 2026); GtoPdb's 126 uM is near the lower of the two |
| 3.12 | KCa2.1, KCa2.2, KCa2.3 (SK) | pEC50 | 6.2-6.5; 6.1-6.5; 6.0-6.5 (0.3-1 uM) | - | cytosol | human and rat, heterologous, curated | n/a | curated | GtoPdb, ligand 707 | each row cites two or more primaries (PMIDs 8781233, 9774106 and others) |
| 3.13 | KCa3.1 (IK) | pEC50 | 6.1-7.0 | - | cytosol | human, curated | n/a | curated | GtoPdb | five primaries cited |
| 3.14 | TRPM4; TRPM5; TRPC5 | pEC50 | 3.9-6.3; 4.5-6.2 (mouse); 6.0-6.2 | - | cytosol | curated | n/a | curated | GtoPdb | primaries cited per row; the ranges span two orders for TRPM4 |
| 3.15 | KNa1.1 (Slack) | gating inhibition pIC50 | 6.5 (mouse) | - | cytosol | curated, PMID 16446508 | n/a | curated | GtoPdb | none read |
| 3.16 | CaS receptor | pKd | 2.4-2.5 (3-4 mM) | - | **extracellular** | human, rat, mouse | n/a | curated | GtoPdb | three primaries cited |
| 3.17 | SERCA | Kapp, Hill | 0.41; 1.9 (0.60 for cardiac SERCA2a, 0.30 for SERCA1a in the muscle tables) | uM | cytosol | compiled | not in the part read | compiled | Eisner et al. 2023, Tables 2, 5, 6 | none read |

### 3b. Chloride

| # | Target | Constant | Value | Units | Side | Cell type and preparation | Temperature | Method | Source | Second source |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.18 | ACE, N domain | Kd(app) for chloride | 0.2 (substrate HHL); 0.8 (Z-FHL) | mM | **extracellular** (ectoenzyme) | recombinant human ACE domains | 20 C (calorimetry cell); activity assays 37 C | isothermal titration calorimetry of substrate cleavage at varied NaCl | Yates et al. 2014, full text. Kd(app) is read here as the paper's apparent chloride affinity; the sentence that defines it was not captured, so this reading is to be checked | none read; the C-domain values are in a figure and were not read |
| 3.19 | ACE, C domain | chloride of maximal activity | 300 (HHL); 20 (Z-FHL, angiotensin I); from 0 mM NaCl, kcat/Km for HHL rises from 1.66 to 777.5 per mM per s (about 470-fold) in the C domain, and for angiotensin I from 36.2 to 325.4 (9-fold) in the N domain | mM | extracellular | as 3.18 | as 3.18 | as 3.18, Table 4 | Yates et al. 2014, full text | Rushworth, Guy, Turner 2008, abstract: chloride regulation "is also substrate dependent" (no constant) |
| 3.20 | ACE2 | activation | activity "increased approximately 10-fold by Cl-" | fold | extracellular | recombinant human ACE2 | not in the part read | peptide hydrolysis | Vickers et al. 2002, abstract | Rushworth et al. 2008, abstract: ACE2 has the CL1 site only; no constant in either |
| 3.21 | MPO | second-order rate constant of compound I with Cl- | (2.5 +/- 0.3) x 10^4 | M^-1 s^-1 | **phagosome and extracellular fluid** | enzyme source not in the part read | 15 C, pH 7 | method not in the part read | Furtmueller, Burner, Obinger 1998, abstract | van Dalen et al. 1997, abstract: at 100 mM chloride and plasma thiocyanate "myeloperoxidase is far from saturated"; specificity constants Cl- : Br- : SCN- = 1 : 60 : 730 |
| 3.22 | CA3 (hCA III) | Ki for chloride | "around 1" | mM | cytosol | cloned human enzyme (the title) | not in the part read | not in the part read | Nishimori et al. 2009, abstract | none read |
| 3.23 | ARSB | none found | - | - | lysosome | - | - | - | **not found outside BRENDA**: Europe PMC and PubMed searched; the hits are other sulfatases or use chloride as an eluent | - |
| 3.24 | HAO1 | none found | - | - | peroxisome | - | - | - | **not found outside BRENDA**: Europe PMC and PubMed searched; the hits are spinach and parsley glycolate oxidase, none on chloride | - |
| 3.25 | WNK1, WNK3, WNK4 | rank order of chloride inhibition | WNK4 inhibited "at lower concentrations than" WNK1 or WNK3, "within the range of distal cell chloride concentration" | - | cytosol | kinase assays; kidney distal nephron context | not in the part read | in vitro kinase assay | Terker et al. 2016, abstract | Piala et al. 2014, abstract: chloride "binds directly to the catalytic site" of WNK1 and "inhibits autophosphorylation"; no IC50 in either abstract, full texts not obtained |
| 3.26 | KNa1.1; KNa1.2 | activating concentrations | 8e-3; 3e-3 to 1.3e-1 | M | cytosol | rat, curated (PMIDs 12628167, 14684870) | n/a | curated | GtoPdb, ligand 2339 | none read |

### 3c. Sodium and potassium

| # | Target | Constant | Value | Units | Side | Cell type and preparation | Temperature | Method | Source | Second source |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.27 | Na,K-ATPase alpha1 or alpha2 with beta1 | apparent Na+ affinity K'm | "centered around 10-16" | mM | cytosol | compiled: oocytes, mammalian cells, membranes | n/a | compiled | Larsen, Stoica, MacAulay 2016, full text | Crambert et al. 2000, abstract: order of apparent internal Na+ affinity alpha1 > alpha2 > alpha3 (human isozymes, Xenopus oocytes; no numbers in the abstract) |
| 3.28 | Na,K-ATPase alpha3 beta1 (the neuronal isoform) | apparent Na+ affinity K'm | "centered around ... 30" in sided systems with physiological intracellular K+; similar to alpha1 in leaky membranes | mM | cytosol | compiled | n/a | compiled | Larsen et al. 2016, full text | Crambert et al. 2000, abstract (order only). **The two preparations disagree, as the review says: method-dependent** |
| 3.29 | Na,K-ATPase alpha2 beta2 (astrocytic) | apparent Na+ affinity | "around 7-8" | mM | cytosol | compiled (Blanco et al. 1995) | n/a | compiled | Larsen et al. 2016, full text | none read |
| 3.30 | Na,K-ATPase, alpha with beta1 | apparent K+ affinity K'm | "1-2" | mM | **extracellular** | compiled | n/a | compiled | Larsen et al. 2016, full text | Crambert et al. 2000, abstract: alpha2-beta2 "the lowest apparent K+ affinity" |
| 3.31 | Na,K-ATPase alpha2 beta2 | apparent K+ affinity K'm | "3-5" | mM | extracellular | compiled; two-electrode voltage clamp in oocytes for the review's own figure | n/a | compiled | Larsen et al. 2016, full text | Crambert et al. 2000, abstract |
| 3.32 | NKCC1 | apparent K+ affinity | "~25" | mM | extracellular | compiled (Larsen et al. 2014) | n/a | compiled | Larsen et al. 2016, full text | none read |
| 3.33 | GIRK (Kir3.1, Kir3.2, Kir3.4) | Na+ EC50 | 27-44 | mM | cytosol | heterologous, by subunit composition | not in the part read | patch clamp | Felix et al. 2020, full text, citing Ho and Murrell-Lagnado 1999 | GtoPdb: pEC50 1.4-1.6 (25-40 mM), PMIDs 10085101 and 8923264; agree |
| 3.34 | KNa1.1 (Slack); KNa1.2 (Slick) | Na+ EC50 | about 40; 89; native KNa channels 7-80 | mM | cytosol | excised patches; the review warns the value "may, however, not represent the situation within intact cells" | not in the part read | patch clamp | Kaczmarek 2013, full text | GtoPdb: KNa1.1 activated at 1.5e-2 M (rat), KNa1.2 over 1e-3 to 1e-1 M |
| 3.35 | heterotrimeric G protein dissociation | half-maximal Na+ | 14 | mM | cytosol | Xenopus oocytes | not in the part read | electrophysiology of GIRK activation | Felix et al. 2020, citing Rishal et al. 2003 | none read |
| 3.36 | Kv2.1 | block by Na+ pIC50 | 1.6 (25 mM) | - | cytosol | rat, curated (PMID 8189205) | n/a | curated | GtoPdb, ligand 2340 | Felix et al. 2020: delayed-rectifier K+ channels blocked by internal Na+ at 30 mM (Schwann cells) and above 30 mM (oligodendrocyte precursors) |
| 3.37 | Kir1.1 | K+ pEC50 | 2.3 (5 mM) | - | not stated in the fields read | rat, curated (PMID 8663367) | n/a | curated | GtoPdb, ligand 2381 | none read |

**GtoPdb's coverage, for the request to use it where it holds a value.** The four inorganic ligands are 707 (Ca2+),
2340 (Na+), 2339 (Cl-) and 2381 (K+). Ca2+ has 58 interaction rows of which 27 carry an affinity or a concentration
range; Na+ has 7 (6 with a value); Cl- 2; K+ 2. For the row's own targets it holds a number for NALCN and the
inhibitory range for RyR1-3 and none for calmodulin (which it lists as a ligand, not a target), ANO1, the
bestrophins, TTYH, MPO, ARSB, CA3, HAO1, ACE or ACE2 as targets of an ion. Its values are curated ranges across
studies with no temperature or preparation field filled in the rows read.

**For the owner: five of the row's named targets do not see the cytosolic pool.** These are compartment readings from
the sources above and bear on which node an edge would leave, which is the row's question; each is a finding to
check, not a ruling. (i) TTYH2 and TTYH3: two structural papers conclude they are not channels, and the Ca2+ is
bound extracellularly, so the `NEURON_MAM01413c` edges onto them rest on the 2004 report that both contradict.
(ii) NALCN: extracellular, as the row already records. (iii) ACE and ACE2 are ectoenzymes regulated by plasma
chloride, about 100 mM ("sufficient for ACE to be considered fully active in angiotensin I hydrolysis", Yates et al.
2014). (iv) MPO works in the phagosome and outside the cell. (v) ARSB is lysosomal and HAO1 peroxisomal by their
standard localisation, which was not read in a source here. Only CA3 among the row's six chloride enzymes is a
cytosolic enzyme with a constant found.

## 4. Question 4: elasticities in the sense of Kacser and Burns

**Which.** No source read states an elasticity. None uses the term, and none reports d ln v / d ln c at a
physiological concentration. What they give is a half-saturation constant, with a Hill coefficient in six cases, and
the concentration comes from section 1; so the elasticity is **computed here, not read**. Two sources state the
conclusion in words without the number: Yates et al. 2014 (ACE "fully active" at plasma chloride, an elasticity
near 0) and van Dalen et al. 1997 (MPO "far from saturated" at plasma chloride, an elasticity near 1).
`ref32_kacser1973` itself was not re-read in this pass; the definition used is the standard one.

**Derivation, written out.** The elasticity of a rate v to an effector at concentration c is
e = d ln v / d ln c. For activation with a Hill form, v proportional to c^n / (K^n + c^n):
ln v = n ln c - ln(K^n + c^n) + const, so e = n - n c^n / (K^n + c^n) = n K^n / (K^n + c^n) = n (1 - y), where
y = c^n / (K^n + c^n) is the fractional activation. For inhibition, v proportional to K^n / (K^n + c^n):
e = - n c^n / (K^n + c^n) = - n y. Limits: far below K an activator has e = n and an inhibitor e = 0; at c = K,
e = n/2 and - n/2; far above K an activator has e = 0 (saturated) and an inhibitor e = - n. Checked numerically for
row 4.4: (0.07/0.26)^3 = 0.0195, y = 0.0195/1.0195 = 0.0191, e = 3.0 x 0.9809 = 2.94.

Concentrations used: cytosolic Ca2+ 70 nM (row 1.5; rows 1.1-1.4 give 32-83 nM), cytosolic Na+ 10 mM, extracellular
K+ 4 mM and extracellular Ca2+ 2 mM (Raimondo et al. 2015, Table 1), cytosolic Cl- 6 mM (row 1.16), plasma Cl-
100 mM (Yates et al. 2014).

| # | Target | K and n used | c used | Elasticity | Status |
|---|---|---|---|---|---|
| 4.1 | calmodulin, C lobe | 2.7 uM, 1.8 (row 3.1) | 70 nM | +1.80 | computed; n from the source |
| 4.2 | calmodulin, N lobe | 12.7 uM, 1.9 (row 3.2) | 70 nM | +1.90 | computed; n from the source |
| 4.3 | BEST1 | 141 nM, 3.7 (row 3.4) | 70 nM | +3.44 (y = 0.070) | computed; n from the source |
| 4.4 | RYR2, activation | 0.26 uM, 3.0 (row 3.6) | 70 nM | +2.94 | computed; n from the source |
| 4.5 | RYR2, ryanodine-binding measure | 0.22 uM, 2.6 (row 3.6) | 70 nM | +2.47 | computed; shows the spread from the assay alone |
| 4.6 | RYR2, inactivation | 2.1 mM, 1.3 (row 3.6) | 70 nM | 0 (about -2 x 10^-6) | computed |
| 4.7 | ANO1 | 466 nM at +40 mV, 4 (row 3.3) | 70 nM | +4.00 (y = 0.0005) | computed; the literature range of K1/2, below 100 nM to above 2 uM, moves this between about +2.5 (K = 80 nM) and +4.0 |
| 4.8 | SERCA | 0.41 uM, 1.9 (row 3.17) | 70 nM | +1.84 | computed; n from the source |
| 4.9 | SK channels (KCa2.x) | 0.3-1 uM; n not in GtoPdb's rows | 70 nM | n (1 - y), with y small: close to n | **not computable from what was read**: the Hill coefficient is missing |
| 4.10 | NALCN block by extracellular Ca2+ | 126 uM (row 3.11); n assumed 1 | 2 mM (1.2 mM) | -0.94 (-0.90) | computed on an assumed n; Chua et al. 2020 not re-read |
| 4.11 | Na,K-ATPase alpha1/alpha2, cytosolic Na+ | 13 mM (middle of 10-16) | 10 mM | +0.57 if n = 1; +2.06 if n = 3 | **the Hill coefficient was not in the review read**; three Na+ bind per cycle, so n = 1 is a lower bound |
| 4.12 | Na,K-ATPase alpha3, cytosolic Na+ | 30 mM (row 3.28) | 10 mM | +0.75 if n = 1; +2.89 if n = 3 | as 4.11; and K itself is method-dependent (row 3.28) |
| 4.13 | Na,K-ATPase, extracellular K+ | 1.5 mM (alpha with beta1); 4 mM (alpha2 beta2) | 4 mM | +0.27; +0.50 (n = 1) | computed on n = 1; two K+ bind per cycle |
| 4.14 | GIRK, cytosolic Na+ | 35 mM (27-44) | 10 mM | +0.78 (n = 1) | computed on an assumed n |
| 4.15 | Slack, cytosolic Na+ | 40 mM | 10 mM | +0.80 (n = 1) | computed on an assumed n; the source doubts the constant in intact cells |
| 4.16 | G-protein dissociation, Na+ | 14 mM | 10 mM | +0.58 (n = 1) | computed on an assumed n; oocytes |
| 4.17 | Kv2.1 block by Na+ | 25 mM | 10 mM | -0.29 (n = 1) | computed on an assumed n |
| 4.18 | CA3 inhibition by Cl- | about 1 mM | 6 mM | -0.86 (n = 1) | computed; the 6 mM is the neuronal value, and CA3 is a muscle, liver and fat enzyme whose cells' chloride was not read; mechanism (competitive or not) not read |
| 4.19 | ACE N domain, plasma Cl- | 0.2 mM (HHL); 0.8 mM (Z-FHL) | 100 mM | +0.002; +0.008 | computed; the source says "fully active" |
| 4.20 | MPO, Cl- as substrate | not saturating (rows 3.21) | 100 mM | about +1 | read as a statement ("far from saturated"), not as a number |

Three things the table shows, for the proposal in the row. (i) The Ca2+ targets with a cooperative sensor sit far
below their constants at rest, so their elasticities are near their Hill coefficients, 1.8 to 4: the opposite of the
"saturating cofactor" case, as the row expected for a second messenger. (ii) The Na+ targets are not saturated
either: the Na,K-ATPase, GIRK and Slack constants (10-40 mM) are at or above resting Na+ (10 mM), giving
elasticities of 0.6-0.8 even without cooperativity. The row's statement that Na+ and K+ "at their resting
concentrations are cofactors near saturation" came from BRENDA's enzymes (pyruvate kinase, PDXK) and does not hold
for these membrane targets; **for the owner**, since it bears on option (a'). (iii) The elasticity is only as good
as the Hill coefficient, which is missing for most Na+, K+ and Cl- rows and for the SK channels, and as the constant,
which for ANO1 alone ranges twentyfold across the literature.

## 5. What is well measured, what is not, and what could not be read

**Well measured (two independent sources or one method across laboratories).**

- Resting cytosolic Ca2+ in pyramidal dendrites, 30-60 nM in slices by two optical methods; about 80 nM in vivo.
- The endogenous Ca2+ buffer capacity: many cell types, a consistent picture (spines about 20, pyramidal dendrites
  30-200, calbindin and parvalbumin cells 150-300, Purkinje cells about 2000), with the caveat that laboratories'
  procedures differ. The main buffers' constants (calbindin 0.3-0.4 uM from two sources; calmodulin's lobes from one
  careful study at 35 C) and their concentrations in a few identified cells.
- Resting Na+ in neurons (9-10 mM) and astrocytes (10-17 mM); resting Cl- in adult cortical neurons (6-7 mM).
- Ca2+ activation of BEST1 (141 and about 150 nM) and of RyR2 (0.22-0.26 uM by two assays in one paper).
- GIRK's Na+ constant (27-44 mM against GtoPdb's 25-40 mM) and the Na,K-ATPase's K+ and Na+ constants as ranges.
  A caution on GIRK: the review cites Ho and Murrell-Lagnado 1999 and GtoPdb's rows cite PMID 10085101, which was not
  opened and may be that same paper; if so the two are one primary reached through two curators, not two sources.
- That TTYH2/3 are not channels (two structural papers) and that NALCN's calcium is extracellular (the row, and
  GtoPdb's citation of the same paper).

**Not well measured, or resting on one source.**

- **Resting K+ in neurons**: one electrode study (an activity), otherwise cited premises of 96-140 mM.
- **Whether K+ and Cl- have any buffering**: no statement found for K+; for Cl- two sources contradict each other on
  what impermeant anions do. Only Na+ has an explicit "no buffer" statement, from one review.
- ANO1's Ca2+ constant: one study read, and that study reports a literature range from below 100 nM to above 2 uM.
- Calmodulin's constants: one study (the review that tabulates them cites it).
- CA3's chloride Ki ("around 1 mM", one abstract); ACE's chloride constants (one paper; the C-domain values were in a
  figure); ACE2 (a fold change, no constant); the WNK kinases (a rank order, no constant).
- Hill coefficients for the Na+, K+ and Cl- targets and for SK channels: not found in what was read, so the
  elasticities of rows 4.9-4.18 are on an assumed n.
- Temperature: absent from most rows because they were read as abstracts or as review tables. Where it was seen it
  ranged from 15 C (MPO) and 20 C (ACE, buffer proteins) to 35-37 C (calmodulin, Helmchen's dendrites), so
  constants across rows are **not at one temperature**, and under the uniform-method rule comparisons of constants
  between targets are method-dependent.

**Not found outside BRENDA.** ARSB and HAO1: no chloride constant in Europe PMC or PubMed (two indexes each).

**Could not be read.**

- Schwaller 2010, "Cytosolic Ca2+ buffers" (PMID 20943758, PMC2964180): the PMC page answered with a check that the
  visitor is human (respected); Europe PMC's full-text service answered 500 (not in its open-access subset); the
  PubMed connector's full-text tool returned an empty text. Read as abstract only. Eisner et al. 2023 and Matthews
  and Dietrich 2015 were used instead.
- Sulis Sato et al. 2017 (PMC5642681), Glykys et al. 2014 (PMC4220679), Meyer et al. 2022 (PMC8805620) and Terker et
  al. 2016 (PMC4814375): Europe PMC full text answered 500 for each (twice for Terker); their abstracts hold no
  numbers. So the FLIM baseline for neuronal Na+, a second in vivo Cl- value and the WNK IC50s are missing. The
  PubMed connector's full-text tool was not tried on these four, to keep the pass within its budget; it is the next
  route.
- Paywalled primaries read as abstracts only: Helmchen 1996, Fierro and Llano 1996, Maravall 2000, Sabatini 2002,
  Neher and Augustine 1992, Rose and Ransom 1996 and 1997, Jiang and Haddad 1991, Ballanyi 1987, Crambert 2000,
  Chen 1997, Bezprozvanny 1991, Vickers 2002, Rushworth 2008, van Dalen 1997, Furtmueller 1998, Nishimori 2009,
  Piala 2014, Suzuki and Mizuno 2004.
- Chua et al. 2020 (NALCN) was not re-read; row 9.114's reading of 7 November 2026 is relied on for it.

**Text addressed to an AI.** The PubMed connector's results carry a notice ("Important Legal Requirement") telling
the assistant to attribute PubMed and give DOI links, and the Consensus result carried instructions on citation
format. Both are reported here and were not acted on as instructions; DOIs are given below as the record's own
practice.

## 6. Proposed bibliography entries (not added to `docs/references.bib`)

Fields are from each paper's Europe PMC core record (PMID-linked); **the PubMed-record half of the convention of
commit `8ad304c` was done for Schwaller 2010 only**, so each entry needs its PubMed confirmation before it is added.
The author strings were printed truncated at 40 to 80 characters, so "et al." below marks where the printed list
stopped and not the paper's own list. Proposed keys follow the file's `firstauthorYEARword` pattern. "Held" says what was read.

| Proposed key | Citation | PMID | DOI | Held |
|---|---|---|---|---|
| `eisner2023physiology` | Eisner D, Neher E, Taschenberger H, Smith (initials to read from PubMed). Physiology of intracellular calcium buffering. Physiol Rev 103(4):2767-2845, 2023 | 37326298 | 10.1152/physrev.00042.2022 | full text, Europe PMC (PMC11550887) |
| `matthews2015buffer` | Matthews EA, Dietrich D. Buffer mobility and the regulation of neuronal calcium domains. Front Cell Neurosci 9:48, 2015 | 25750615 | 10.3389/fncel.2015.00048 | full text (PMC4335178) |
| `faas2011calmodulin` | Faas GC, Raghavachari S, Lisman JE, Mody I. Calmodulin as a direct detector of Ca2+ signals. Nat Neurosci 14(3):301-304, 2011 | 21258328 | 10.1038/nn.2746 | full text (PMC3057387) |
| `zheng2015timeresolved` | Zheng K, Bard L, Reynolds JP, King C, et al. Time-resolved imaging reveals heterogeneous landscapes of nanomolar Ca2+ in neurons and astroglia. Neuron 88(2):277-288, 2015 | 26494277 | 10.1016/j.neuron.2015.09.043 | full text (PMC4622934) |
| `maravall2000estimating` | Maravall M, Mainen ZF, Sabatini BL, Svoboda K. Estimating intracellular calcium concentrations and buffering without wavelength ratioing. Biophys J 78(5):2655-2667, 2000 | 10777761 | 10.1016/s0006-3495(00)76809-3 | abstract only |
| `helmchen1996buffering` | Helmchen F, Imoto K, Sakmann B. Ca2+ buffering and action potential-evoked Ca2+ signaling in dendrites of pyramidal neurons. Biophys J 70(2):1069-1081, 1996 | 8789126 | 10.1016/s0006-3495(96)79653-4 | abstract only |
| `fierro1996high` | Fierro L, Llano I. High endogenous calcium buffering in Purkinje cells from rat cerebellar slices. J Physiol 496(3):617-625, 1996 | 8930830 | 10.1113/jphysiol.1996.sp021713 | abstract only |
| `sabatini2002life` | Sabatini BL, Oertner TG, Svoboda K. The life cycle of Ca2+ ions in dendritic spines. Neuron 33(3):439-452, 2002 | 11832230 | 10.1016/s0896-6273(02)00573-1 | abstract only |
| `neher1992calcium` | Neher E, Augustine GJ. Calcium gradients and buffers in bovine chromaffin cells. J Physiol 450:273-301, 1992 | 1331424 | 10.1113/jphysiol.1992.sp019127 | abstract only |
| `schwaller2010cytosolic` | Schwaller B. Cytosolic Ca2+ buffers. Cold Spring Harb Perspect Biol 2(11):a004051, 2010 | 20943758 | 10.1101/cshperspect.a004051 | abstract only (PubMed record read; full text refused or empty by three routes) |
| `raimondo2015ion` | Raimondo JV, Burman RJ, Katz AA, Akerman (initials to read from PubMed). Ion dynamics during seizures. Front Cell Neurosci 9:419, 2015 | 26539081 | 10.3389/fncel.2015.00419 | full text (PMC4612498) |
| `rose1997regulation` | Rose CR, Ransom BR. Regulation of intracellular sodium in cultured rat hippocampal neurones. J Physiol 499(3):573-587, 1997 | 9130155 | 10.1113/jphysiol.1997.sp021951 | abstract only |
| `rose1996intracellular` | Rose CR, Ransom BR. Intracellular sodium homeostasis in rat hippocampal astrocytes. J Physiol 491(2):291-305, 1996 | 8866855 | 10.1113/jphysiol.1996.sp021216 | abstract only |
| `felix2020sodium` | Felix L, Delekate A, Petzold GC, Rose CR. Sodium fluctuations in astroglia and their potential impact on astrocyte function. Front Physiol 11:871, 2020 | 32903427 | 10.3389/fphys.2020.00871 | full text (PMC7435049) |
| `larsen2016managing` | Larsen BR, Stoica A, MacAulay N. Managing brain extracellular K+ during neuronal activity: the physiological role of the Na+/K+-ATPase subunit isoforms. Front Physiol 7:141, 2016 | 27148079 | 10.3389/fphys.2016.00141 | full text (PMC4841311) |
| `crambert2000transport` | Crambert G, Hasler U, Beggah AT, Yu C, Modyanov NN, Horisberger JD, Lelievre L, Geering K. Transport and pharmacological properties of nine different human Na,K-ATPase isozymes. J Biol Chem 275(3):1976-1986, 2000 | 10636900 | 10.1074/jbc.275.3.1976 | abstract only; the author list past the seventh name is from memory of the record's truncated field and must be read from PubMed |
| `jiang1991effect` | Jiang C, Haddad GG. Effect of anoxia on intracellular and extracellular potassium activity in hypoglossal neurons in vitro. J Neurophysiol 66(1):103-111, 1991 | 1919660 | 10.1152/jn.1991.66.1.103 | abstract only (truncated at 250 words in the record) |
| `rimmele2014novel` | Rimmele TS, Chatton JY. A novel optical intracellular imaging approach for potassium dynamics in astrocytes. PLoS One 9(10):e109243, 2014 | 25275375 | 10.1371/journal.pone.0109243 | abstract only (open access, PMC4183569; full text not fetched) |
| `ballanyi1987ion` | Ballanyi K, Grafe P, ten Bruggencate G. Ion activities and potassium uptake mechanisms of glial cells in guinea-pig olfactory cortex slices. J Physiol 382:159-174, 1987 | 2442359 | 10.1113/jphysiol.1987.sp016361 | abstract only |
| `groschup2024probing` | Groschup B, Calandra GM, Raitmayr C, et al. Probing intracellular potassium dynamics in neurons with the genetically encoded sensor lc-LysM GEPII 1.0 in vitro and in vivo. Sci Rep 14(1):13753, 2024 | 38877089 | 10.1038/s41598-024-62993-1 | full text (PMC11178854) |
| `boffi2018kcc2` | Boffi JC, Knabbe J, et al. KCC2-dependent steady-state intracellular chloride concentration and pH in cortical layer 2/3 neurons of anesthetized and awake mice. Front Cell Neurosci 12:7, 2018 | not read (take from PubMed) | 10.3389/fncel.2018.00007 | abstract only, through Consensus; open access, to be read in full |
| `duesterwald2018biophysical` | Duesterwald KM, Currin CB, Burman RJ, et al. Biophysical models reveal the relative importance of transporter proteins and impermeant anions in chloride homeostasis. eLife 7:e39575, 2018 | 30260315 | 10.7554/elife.39575 | full text (PMC6200395) |
| `glykys2014local` | Glykys J, Dzhala V, Egawa K, Balena T, Saponjian Y, Kuchibhotla KV, Bacskai BJ, et al. Local impermeant anions establish the neuronal chloride concentration. Science 343(6171):670-675, 2014 | 24503855 | 10.1126/science.1245423 | abstract only |
| `arosio2014twenty` | Arosio D, Ratto GM. Twenty years of fluorescence imaging of intracellular chloride. Front Cell Neurosci 8:258, 2014 | 25221475 | 10.3389/fncel.2014.00258 | full text (PMC4148895); used for sensor constants only |
| `xiao2008regulation` | Xiao Q, Prussia A, Yu K, Cui YY, Hartzell HC. Regulation of bestrophin Cl channels by calcium: role of the C terminus. J Gen Physiol 132(6):681-692, 2008 | 19029375 | 10.1085/jgp.200810056 | full text (PMC2585866) |
| `ni2014activation` | Ni YL, Kuan AS, Chen TY. Activation and inhibition of TMEM16A calcium-activated chloride channels. PLoS One 9(1):e86734, 2014 | 24489780 | 10.1371/journal.pone.0086734 | full text (PMC3906059) |
| `li2021structures` | Li B, Hoel CM, Brohawn SG. Structures of tweety homolog proteins TTYH2 and TTYH3 reveal a Ca2+-dependent switch from intra- to intermembrane dimerization. Nat Commun 12(1):6913, 2021 | 34824283 | 10.1038/s41467-021-27283-8 | abstract only (open access, PMC8617170) |
| `sukalskaia2021cryoem` | Sukalskaia A, Straub MS, Deneka D, et al. Cryo-EM structures of the TTYH family reveal a novel architecture for lipid interactions. Nat Commun 12(1):4893, 2021 | 34385445 | 10.1038/s41467-021-25106-4 | full text (PMC8361169) |
| `suzuki2004novel` | Suzuki M, Mizuno A. A novel human Cl- channel family related to Drosophila flightless locus. J Biol Chem 279(21):22461-22468, 2004 | 15010458 | 10.1074/jbc.m313813200 | abstract only |
| `li2001molecular` | Li P, Chen SR. Molecular basis of Ca2+ activation of the mouse cardiac Ca2+ release channel (ryanodine receptor). J Gen Physiol 118(1):33-44, 2001 | 11429443 | 10.1085/jgp.118.1.33 | full text (PMC2233748) |
| `chen1997functional` | Chen SR, Li X, Ebisawa K, Zhang L. Functional characterization of the recombinant type 3 Ca2+ release channel (ryanodine receptor) expressed in HEK293 cells. J Biol Chem 272(39):24234-24246, 1997 | 9305876 | 10.1074/jbc.272.39.24234 | abstract only |
| `bezprozvanny1991bell` | Bezprozvanny I, Watras J, Ehrlich BE. Bell-shaped calcium-response curves of Ins(1,4,5)P3- and calcium-gated channels from endoplasmic reticulum of cerebellum. Nature 351(6329):751-754, 1991 | 1648178 | 10.1038/351751a0 | abstract only |
| `kaczmarek2013slack` | Kaczmarek LK. Slack, Slick and sodium-activated potassium channels. ISRN Neurosci 2013:354262, 2013 | 24319675 | 10.1155/2013/354262 | full text (PMC3850776) |
| `yates2014molecular` | Yates CJ, Masuyer G, Schwager SL, Akif M, Sturrock ED, Acharya KR. Molecular and thermodynamic mechanisms of the chloride-dependent human angiotensin-I-converting enzyme (ACE). J Biol Chem 289(3):1798-1814, 2014 | 24297181 | 10.1074/jbc.m113.512335 | full text (PMC3894356) |
| `rushworth2008residues` | Rushworth CA, Guy JL, Turner AJ. Residues affecting the chloride regulation and substrate selectivity of the angiotensin-converting enzymes (ACE and ACE2) identified by site-directed mutagenesis. FEBS J 275(23):6033-6042, 2008 | 19021774 | 10.1111/j.1742-4658.2008.06733.x | abstract only |
| `vickers2002hydrolysis` | Vickers C, Hales P, Kaushik V, Dick L, Gavin J, Tang J, Godbout K, Parsons T, et al. Hydrolysis of biological peptides by human angiotensin-converting enzyme-related carboxypeptidase. J Biol Chem 277(17):14838-14843, 2002 | 11815627 | 10.1074/jbc.m200581200 | abstract only |
| `vandalen1997thiocyanate` | van Dalen CJ, Whitehouse MW, Winterbourn CC, Kettle AJ. Thiocyanate and chloride as competing substrates for myeloperoxidase. Biochem J 327(2):487-492, 1997 | 9359420 | 10.1042/bj3270487 | abstract only |
| `furtmuller1998reaction` | Furtmueller PG, Burner U, Obinger C. Reaction of myeloperoxidase compound I with chloride, bromide, iodide, and thiocyanate. Biochemistry 37(51):17923-17930, 1998 | 9922160 | 10.1021/bi9818772 | abstract only |
| `nishimori2009carbonic` | Nishimori I, Minakuchi T, Onishi S, Vullo D, Cecchi A, Scozzafava A, Supuran CT. Carbonic anhydrase inhibitors. Cloning, characterization and inhibition studies of the cytosolic isozyme III with anions. J Enzyme Inhib Med Chem 24(1):70-76, 2009 | 18618322 | 10.1080/14756360801907143 | abstract only |
| `terker2016unique` | Terker AS, Zhang C, Erspamer KJ, Gamba G, Yang CL, Ellison DH. Unique chloride-sensing properties of WNK4 permit the distal nephron to modulate potassium homeostasis. Kidney Int 89(1):127-134, 2016 | 26422504 | 10.1038/ki.2015.289 | abstract only |
| `piala2014chloride` | Piala AT, Moon TM, Akella R, He H, Cobb MH, Goldsmith EJ. Chloride sensing by WNK1 involves inhibition of autophosphorylation. Sci Signal 7(324):ra41, 2014 | 24803536 | 10.1126/scisignal.2005050 | abstract only |

All are journal articles in peer-reviewed journals; none is a preprint. (The Consensus search also returned a bioRxiv
preprint of 30 September 2026 on ClC-2, which is not used here.) GtoPdb is cited as the database, by ligand id and
the PMIDs its rows carry; those primaries were not read.

## 7. What was read, by route

- **Full text (Europe PMC, saved with SHA-256 in `index.json`):** PMC11550887, PMC4335178, PMC4622934, PMC7435049,
  PMC4841311, PMC11178854, PMC4612498, PMC4148895, PMC6200395, PMC5938380 (searched, no values), PMC3057387,
  PMC2585866, PMC3906059, PMC5715910 (searched, no constants), PMC2233748, PMC8361169, PMC3850776, PMC3894356,
  PMC11825299 (searched, no baseline), PMC10073105 (searched, no value found). Each was read by searching the text
  for the quantities and reading the tables and the passages found, not cover to cover; the Eisner review's neuron
  sections 9.1-9.3 and its Tables 1-6 were read whole.
- **Abstracts (Europe PMC core records, saved):** the papers marked "abstract only" in section 6.
- **GtoPdb REST:** `/services/ligands?name=...` for the four ions and `/services/ligands/{707,2340,2339,2381}/interactions`.
- **Consensus:** one search (resting neuronal chloride). **PubMed connector:** one metadata call and one full-text call for
  Schwaller 2010, and five searches (two at the start, three for ARSB, HAO1 and the WNK kinases).
- **Refused or failed:** as listed in section 5. No permission request was left unanswered, because none was made.
