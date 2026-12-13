# Progress log: ion currency constants and buffering (decision 9.114), 5 December 2026

Pass on Fable (claude-fable-5-2). Record: `ion_currency_constants_buffering_2026-12-05.md` beside this file.
Appended after every source read.

## Step 0 (5 December 2026)

- Read row 9.114 of `docs/open_decisions.md` in full (17,209 characters, by Python). Scope: Ca2+, Na+, K+, Cl-;
  constants and buffering from the literature; no graph counts.
- Next: check the reader script and the GtoPdb key, then question 2 (Ca2+ buffering reviews) first.

## Step 1: routes, and the Ca2+ buffering reviews

- Routes that work: Europe PMC REST on `www.ebi.ac.uk` through `experiments/read_public_page.py` (search, and
  `fullTextXML` for open-access articles), one request a second; saved pages in
  `data/raw/public_pages/ion_currency_2026-12-05/` (under `data/raw/`, so not committed; `index.json` there maps PMCID
  to the saved file and its SHA-256). GtoPdb REST answers 200 (key injected by the proxy; none in the environment).
- Refusals: `pmc.ncbi.nlm.nih.gov/articles/PMC2964180/` (check that the visitor is human; respected).
  Europe PMC `fullTextXML` for PMC2964180 answers 500 (not in the open-access subset); the PubMed connector's full-text
  tool returned an empty full text for it ("PMC sent no full text"). So **Schwaller 2010, Cold Spring Harb Perspect
  Biol 2:a004051 (PMID 20943758) is read as abstract only.**
- The PubMed connector's results carry a notice addressed to the AI ("Important Legal Requirement": attribute PubMed,
  give DOI links). Reported to the session; not acted on as an instruction. DOIs are given in the record anyway.
- READ in full text: Eisner, Neher, Taschenberger, Smith 2023, Physiol Rev 103:2767-2845, PMID 37326298, PMC11550887,
  doi 10.1152/physrev.00042.2022 (saved 6ae31c1f9749f038.txt). Tables 1, 2, 3 (Kd of PV 0.012 uM measured / 0.16 uM
  apparent at 1 mM Mg, CB-D28k 0.31-0.43, CR Kapp 1.38 n 1.5, CaM C-lobe Kapp 2.7 n 1.8, N-lobe 12.7 n 1.9, ATP
  2,496 uM apparent). Section 9.1: neuronal buffer power "typically in the range of 15-300; maximum values of ~2,000
  for Purkinje cell somata and dendrites"; calyx of Held 21 (immobile, Matthews method) vs 40-46; chromaffin fixed
  buffer Kd ~100 uM, ratio 40. Section 9.3: CB-D28k ~40 uM in DG granule cells (~160 uM sites), ~45 uM CA1 pyramidal,
  PV ~12 uM DG basket cells, ~565 uM cerebellar basket cell somata, Purkinje soma PV 116 uM and CB 208 uM.
- READ in full text: Matthews and Dietrich 2015, Front Cell Neurosci 9:48, PMID 25750615, PMC4335178, doi
  10.3389/fncel.2015.00048 (saved ec06a8142038d819.txt). Table 1: 44 rows of endogenous kappa by cell type with the
  method and the primary reference of each (CA1 spine 14-22 Sabatini 2002; L5 pyramidal 105-135 Helmchen 1996;
  Purkinje 2000 Fierro and Llano 1996; chromaffin 40-75; DG granule cell dendrite 90-300; etc.).
- Next: primary abstracts for the main kappa rows (Helmchen 1996, Fierro and Llano 1996, Maravall 2000, Sabatini 2002,
  Neher and Augustine 1992), then resting [Ca2+]i, then Na+, K+, Cl-.

## Step 2: primary abstracts for kappa; resting Ca2+; Na+ review

- Abstracts read through Europe PMC core records (saved): Helmchen, Imoto, Sakmann 1996 (PMID 8789126; 37 C stated;
  kappa not in abstract); Fierro and Llano 1996 (PMID 8930830; "Ca2+ binding ratio was approximately 2000" at P15,
  "approximately 900" at P6, rat Purkinje, fura-2 titration); Maravall et al. 2000 (PMID 10777761; "Resting [Ca2+] was
  32-59 nM in the proximal apical dendrite", "endogenous buffering capacity (44-80)"; note Matthews and Dietrich's
  table gives 41-101 adult and 24-68 juvenile for the same paper: a difference between abstract and table ranges, to be
  recorded beside the row); Sabatini, Oertner, Svoboda 2002 (PMID 11832230; no number in abstract); Neher and
  Augustine 1992 (PMID 1331424; "98-99% of the Ca2+ entering the cell normally is taken up by this buffer").
- READ full text: Zheng et al. 2015, Neuron 88:277-288, PMID 26494277, PMC4622934 (saved 1d6413a364a1e661.txt). OGB-1
  FLIM, two-photon, acute slices: CA1 pyramidal dendrites "57 +/- 8 nM" just outside the pipette tip; in vivo L2/3
  somatosensory cortex "82.4 +/- 15.8 nM" (mean, SD, n = 223); spine heads "83 +/- 36 nM" (n = 417). Readout stated
  insensitive to temperature 19-36 C.
- READ full text: Felix, Delekate, Petzold, Rose 2020, Front Physiol 11:871, PMID 32903427, PMC7435049 (saved
  bbf0ae2a44703812.txt). Astrocyte [Na+]i "between 10 and 17 mM"; "endogenous buffer systems for Na+ are apparently
  absent and [Na+]i is kept in the mM (not nM) range"; GIRK EC50 "between 27 and 44 mM Na+ (Ho and Murrell-Lagnado,
  1999)"; G-protein dissociation "half-maximal effect at 14 mM Na+ (Rishal et al., 2003)", Xenopus oocytes; delayed
  rectifier K+ channels blocked by internal Na+ at 30 mM (Schwann cells) and >30 mM (OPCs).
- Next: neuronal Na+ (Rose and Ransom 1997 and later FLIM), Na,K-ATPase Na+ and K+ affinities, K+, Cl-.

## Step 3: Na+ at rest; Na,K-ATPase affinities

- Abstract (Europe PMC, saved): Rose and Ransom 1997, J Physiol 499:573-587, PMID 9130155: cultured rat hippocampal
  neurones, SBFI ratio imaging, "baseline [Na+]i of 8.9 +/- 3.8 mM (mean +/- S.D.)", CO2/HCO3- saline, 3 mM K+.
  Temperature not in the abstract.
- Abstract: Rose and Ransom 1996, J Physiol 491:291-305, PMID 8866855: cultured rat hippocampal astrocytes, SBFI-AM,
  "Baseline [Na+]i was 14.6 +/- 4.9 mM (mean +/- S.D.)".
- Abstract: Crambert et al. 2000, J Biol Chem 275:1976-1986, PMID 10636900: nine human Na,K-ATPase isozymes in Xenopus
  oocytes; apparent internal Na+ affinity alpha1 > alpha2 > alpha3; no numbers in abstract.
- Meyer et al. 2022 J Neurosci 42:552-566 (PMID 34872928): abstract holds no baseline number; `fullTextXML` for
  PMC8805620 answers 500 (not open access through Europe PMC). Eitelmann et al. 2025 Bio Protoc (PMC11825299) read,
  no baseline value stated in text. NOT obtained: a FLIM baseline for neuronal [Na+]i.
- READ full text: Larsen, Stoica, MacAulay 2016, Front Physiol 7:141, PMID 27148079, PMC4841311 (saved
  97396dd213b1b89e.txt). NKA: alpha/beta1 apparent K+ affinities "in the 1-2 mM range"; alpha2beta2 K'm "3-5 mM";
  apparent Na+ affinities of alpha1 and alpha2 with beta1 "K'ms centered around 10-16 mM"; alpha3 "values centered
  around K'm of 30 mM, when determined in sided systems with physiological intracellular K+"; alpha2beta2 Na+ "around
  7-8 mM"; NKCC1 apparent K+ affinity "~25 mM".
- Next: K+ at rest, Cl- at rest and its buffering stand-in.

## Step 4: K+ and Cl- at rest; GtoPdb

- Abstract: Jiang and Haddad 1991, J Neurophysiol 66:103-111, PMID 1919660: adult rat hypoglossal neurons in brainstem
  slices, K+-selective microelectrodes, intracellular K+ activity "93.6 +/- 14.9" mM at rest (n = 14 analysed). An
  activity, not a concentration.
- Abstract: Rimmele and Chatton 2014, PLoS One 9:e109243, PMID 25275375, PMC4183569: cultured astrocytes, PBFI-type
  optical imaging with in situ calibration, "resting [K+]i at 133 +/- 1 mM".
- Abstract: Ballanyi, Grafe, ten Bruggencate 1987, J Physiol 382:159-174, PMID 2442359: glial cells, guinea-pig
  olfactory cortex slices, ion-sensitive microelectrodes: "aiK, aiNa and aiCl were about 66, 25 and 6 mM" (activities).
- READ full text: Groschup et al. 2024, Sci Rep 14:13753, PMID 38877089, PMC11178854 (saved 73983ccf3564e392.txt):
  states neuronal [K+]i "around 140 mM" as a cited premise (not its own measurement); sensor Kd 27 mM in vitro, 60 mM
  in cells.
- READ full text: Raimondo et al. 2015, Front Cell Neurosci 9:419, PMID 26539081, PMC4612498 (saved
  b30c0c5932dbc705.txt). Table 1, "typical rest": K+ 96 mM in / 4 mM out (cites Jiang and Haddad, whose abstract gives
  93.6: small disagreement, to record), Na+ 10 mM / 145 mM, Ca2+ 70 nM / 2 mM, Cl- 7 mM / 145 mM, pH 7.2 / HCO3- 15 mM.
- READ full text: Arosio and Ratto 2014, Front Cell Neurosci 8:258, PMC4148895 (saved 7933c24742b7ba90.txt): sensor
  Kd tables (Clomeleon 87-167 mM, SuperClomeleon 8.1-21.2 mM, ClopHensor 13.1-49 mM); no resting [Cl-]i table.
- READ full text: Duesterwald et al. 2018, eLife 7:e39575, PMID 30260315, PMC6200395 (saved 7a14f70af1195232.txt):
  model steady state [Cl-]i 5.2 mM "a typical baseline [Cl-]i for adult neurons", [Na+]i 14.0, [K+]i 122.9, impermeant
  anions 154.9 mM (model values, not measurements). Argues impermeant anions set volume, not the Cl- driving force.
- Rahmati et al. 2018 Front Cell Neurosci 12:101 (PMC5938380) read by search: no resting values in mM found.
- Consensus search (one call): Boffi et al. 2018, Front Cell Neurosci 12:7, doi 10.3389/fncel.2018.00007, abstract:
  SuperClomeleon two-photon in vivo, L2/3 neurons of adult mice, "average resting [Cl-]i of 6 +/- 2 mM", KCC2 deletion
  "approximately 26 +/- 8 mM". The Consensus result also carried instructions addressed to the AI (citation format);
  reported, not acted on.
- NOT READ: Sulis Sato et al. 2017 PNAS (PMC5642681) and Glykys et al. 2014 Science (PMC4220679): Europe PMC
  `fullTextXML` 500 for both (not open access there); abstracts hold no numbers.
- GtoPdb REST (`/services/ligands/{707,2340,2339,2381}/interactions`, saved under `gtopdb/` in the page directory with
  an index of address, time and SHA-256): Ca2+ 58 interactions, 27 with a value or range; Na+ 7 (6 with); Cl- 2; K+ 2.
  With values: KCa2.1-2.3 pEC50 6.0-6.5, KCa3.1 6.1-7.0, TRPM4 3.9-6.3, TRPM5 4.5-6.2, TRPC5 6.0-6.2, KNa1.1 gating
  inhibition pIC50 6.5 (mouse), NALCN channel block pIC50 3.9 (PMID 32494638), RyR1 antagonist > 1e-4 M, RyR2 and RyR3
  > 1e-3 M, CaS receptor pKd 2.4-2.5, 5-HT3A negative modulation 1e-4 to 1e-2 M; Na+: Kir3.1 pEC50 1.4-1.6, Kir3.2
  1.6, Kir3.4 1.4, Kv2.1 block pIC50 1.6 (rat), KNa1.1 activation at 1.5e-2 M; Cl-: KNa1.1 8e-3 M, KNa1.2 3e-3 to
  1.3e-1 M; K+: Kir1.1 pEC50 2.3 (rat). **GtoPdb holds no value for Ca2+ on CaCC/ANO1 (target 708, "Activator", no
  affinity), none for bestrophins or TTYH, and no activation constant for RyR.**
- Next: question 3 from primary abstracts and reviews: calmodulin, ANO1, BEST1, TTYH, RyR, then the chloride enzymes.

## Step 5: Ca2+ targets of the row (calmodulin, ANO1, BEST1, TTYH, RyR)

- READ full text: Faas, Raghavachari, Lisman, Mody 2011, Nat Neurosci 14:301-304, PMID 21258328, PMC3057387 (saved
  f1b3a474a6d61902.txt). Table 1, 35 C, caged-Ca2+ uncaging with recombinant protein in a cuvette-like chamber:
  calmodulin N lobe Kd(T) 193 uM, Kd(R) 0.788 uM, Kd(app) 12.7 uM, nH 1.9; C lobe Kd(T) 27.8 uM, Kd(R) 0.264 uM,
  Kd(app) 2.7 uM, nH 1.8; calbindin Kd 0.393 uM. (This is reference 187 of Eisner et al. 2023, whose Table 2 repeats
  2.7 and 12.7: one source, not two.)
- READ full text: Xiao, Prussia, Yu, Cui, Hartzell 2008, J Gen Physiol 132:681-692, PMID 19029375, PMC2585866 (saved
  0cb4705f6d452f18.txt): hBest1 in HEK-293, "activated by Ca2+ with an EC50 of 141 nM", Hill coefficient 3.7; and
  "Kd of ~150 nM (for review see Hartzell et al., 2008)".
- READ full text: Ni, Kuan, Chen 2014, PLoS One 9:e86734, PMID 24489780, PMC3906059 (saved f3629c8164121c34.txt):
  TMEM16A, excised inside-out patches, K1/2,Ca "466 nM and 588 nM at +40 mV and -40 mV", Hill ~4; literature range
  "from <100 nM to >2 uM"; splice variants differ 4-6 fold.
- Abstract: Li, Hoel, Brohawn 2021, Nat Commun 12:6913, PMID 34824283, PMC8617170: TTYH2/TTYH3 structures; Ca2+ is
  coordinated EXTRACELLULARLY; "All TTYH structures lack ion conducting pathways and we do not observe
  TTYH2-dependent channel activity in cells. We conclude TTYHs are not pore forming subunits of anion channels".
  Suzuki and Mizuno 2004 (PMID 15010458) is the original maxi-Cl- claim. Second structural paper to check: Sukalskaia
  et al. 2021 Nat Commun 12:4893 (PMC8361169).
- READ full text: Li and Chen 2001, J Gen Physiol 118:33-44, PMID 11429443, PMC2233748 (saved bc4088a8bacd7c02.txt):
  mouse RyR2 in HEK293, single channels in bilayers: activation EC50 0.26 uM, Hill 3.0 (n = 22); inactivation IC50
  2.1 mM, Hill 1.3; [3H]ryanodine binding EC50 0.22 +/- 0.03 uM, Hill 2.6.
- Abstract: Chen et al. 1997, J Biol Chem 272:24234-24246, PMID 9305876: rabbit RyR3 in HEK293, bilayers, "activated
  by Ca2+ at about 100 nM and inactivated at about 10 mM".
- Abstract: Bezprozvanny, Watras, Ehrlich 1991, Nature 351:751-754, PMID 1648178: canine cerebellar ER vesicles in
  bilayers; IP3R maximum Po at 0.2 uM free Ca2+; RyR maximal between 1 and 100 uM.
- Meissner 2017 J Gen Physiol 149:1065 (PMC5715910) searched: no activation constants in text found by search.
- Next: chloride enzymes (MPO, ARSB, CA3, HAO1, ACE, ACE2), WNK kinases; then Na+ and K+ targets (KNa1.1).

## Step 6: chloride enzymes, WNK, Na+ channels; searches that found nothing

- Full text: Sukalskaia et al. 2021 Nat Commun 12:4893 (PMC8361169, saved b4b401d05af33bdb.txt): "we thus conclude
  that the TTYH family does not form ion channels". Second source for Li, Hoel, Brohawn 2021.
- Full text: Yates et al. 2014 J Biol Chem 289:1798-1814 (PMC3894356, saved acd27157ff665a1e.txt): ACE, calorimetry
  cell 20 C, assays 37 C; N-domain Kd(app) 0.2 mM (HHL) and 0.8 mM (Z-FHL); maximal activity at 300 mM NaCl for the C
  domain with HHL, 20 mM for the others; Table 4 kcat/Km values; plasma chloride "100 mm average, sufficient for ACE
  to be considered fully active in angiotensin I hydrolysis". The sentence defining Kd(app) was not captured.
- Abstracts: van Dalen et al. 1997 (PMID 9359420; MPO "far from saturated", specificity 1:60:730); Furtmueller et al.
  1998 (PMID 9922160; compound I with Cl- 2.5e4 M-1 s-1, pH 7, 15 C); Rushworth et al. 2008 (PMID 19021774; no
  constant); Vickers et al. 2002 (PMID 11815627; ACE2 "increased approximately 10-fold by Cl-"); Nishimori et al. 2009
  (PMID 18618322; hCA III, chloride "K(I)s around 1 mM"); Terker et al. 2016 (PMID 26422504; rank order only); Piala
  et al. 2014 (PMID 24803536; mechanism only).
- Full text: Kaczmarek 2013 ISRN Neurosci (PMC3850776, saved 7e2e2d54dac21c2f.txt): Slack Na+ half-maximal "~40 mM"
  in excised patches, Slick 89 mM, native KNa 7-80 mM; "may, however, not represent the situation within intact cells".
- Found nothing: ARSB chloride constant (Europe PMC query, then PubMed: PMIDs 6950934, 7105, 3734935, none on ARSB
  and chloride kinetics); HAO1 chloride constant (Europe PMC 0 hits; PubMed PMIDs 1850628, 15253155, 8504801, 486182,
  plant enzymes, none on chloride). WNK IC50: PubMed 0 hits; Terker full text (PMC4814375) 500 twice.
- Untiet et al. 2023 Nat Commun (PMC10073105) searched for an astrocyte [Cl-]i value: none found by the search.

## Step 7: the record

- Record written: `ion_currency_constants_buffering_2026-12-05.md`, sections 1-7. Elasticities computed by the
  formulae derived in its section 4 (n(1 - y) for activation, -n y for inhibition); arithmetic rechecked by hand for
  every row. Twenty corrections made to the first draft where a preparation detail had been written from memory and
  not from the part read (species, expression system, recording configuration, truncated author lists).
- Not done: PubMed confirmation of the bibliography fields (Europe PMC core records only, except Schwaller 2010);
  full texts of Sulis Sato 2017, Glykys 2014, Meyer 2022, Terker 2016 (the PubMed connector's full-text tool is the
  route not yet tried for them); Chua 2020 not re-read; `ref32_kacser1973` not re-read.
- Committed locally; not pushed; not registered in `configs/documentation_registry.json` (as the brief says), so
  `tests/test_documentation_process.py` may name the two new files until the session registers them.
