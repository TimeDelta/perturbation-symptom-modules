# The interspecies pass owed by decision 9.102 (0)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/kpuu_9_102/report.md`. The
> interspecies pass owed by decision 9.102 (0); row 9.102 on `main` (8b0bd2ed) still lists it as owed. Nothing has
> been ruled on it.
>
> Model and state, from its log: a first pass on Fable 5.2 stopped after step 4 when the session reported a fallback
> to Opus 4.8 (the session's note of about 08:55 UTC says a safety-classifier message preceded it); a restarted pass
> on Fable 5.2 (log R1 to R14) rechecked what the first pass had read, finished, and logged no fallback. The harness
> refused the restarted pass's own write of this file (log R14, "Subagents should return findings as text, not write
> report files"), so the session wrote the text it handed back to disk as `report.md` at 07:44 UTC; the text is the
> Fable pass's. Log R13 lists what was not read (several full texts, Sato 2021's supplementary table, licences).
>
> **No independent check on Fable exists.** A check (log C0 to C10) read and verified its sources on Fable 5.2, then
> fell back to Opus 4.8 at 08:21:24 UTC and wrote its report on that model; the session renamed it, and it is filed as
> `decision_9_102_kpuu_interspecies_2026-11-27.check.written_after_fallback_to_opus48.md`, not to be relied on. A
> second check (`decision_9_102_kpuu_interspecies_2026-11-27.check2.progress.md`) stopped at its first step. A fresh
> Fable check is owed.
>
> Not copied: the saved pages (`pages/`), listed in `decision_9_102_kpuu_interspecies_2026-11-27_pages_manifest.tsv`
> (with the reader's request logs `_last_*.log` and `_q_*.log` that hold each page's address and time); a byte copy of
> the scratch folder is under `data/raw/public_pages/fable_passes_2026-11-27/kpuu_9_102/` (gitignored). The helper
> scripts and the list of PMIDs read are in `decision_9_102_kpuu_interspecies_2026-11-27/`. Scratch-relative names
> name the session's working copy; the log is filed as `decision_9_102_kpuu_interspecies_2026-11-27.progress.md`.

Restarted pass, Fable 5.2 (claude-fable-5-2), 27 November 2026. The first pass stopped when its model fell back from Fable; its last read and its candidate list were rechecked on Fable before anything here relied on them (progress log steps R3 and R4: every abstract quotation it logged was confirmed verbatim; none of the fallback-read abstracts meets a criterion). The pass is literature only: no number here was measured on any graph of this repository. Which gap the contingency turns on is the owner's question and is not answered here.

Where things were read: "PubMed abstract" is the PubMed connector's record; "full text" is the PubMed connector's full-text tool (PubMed Central); "index rendering" is the abstract as a search index (Consensus) displayed it, the PubMed record not opened. Progress log: `report.progress.md`; saved pages in `pages/`.

## 0. The short answer

1. **A measured human Kp,uu,brain with a human-measured fu,brain.** No study of healthy human brain with a human-measured fu,brain was found. What exists is of three kinds:
   - (a) Cerebral microdialysis in brain-injured patients, which measures unbound drug directly and needs no fu,brain: four single-drug studies read at abstract level (morphine, metronidazole, cefotaxime, doripenem).
   - (b) Surgical "phase 0" studies in brain-tumour patients that dialyse the patient tissue itself, so the binding term is human-measured, but in tumour tissue (ceritinib, AZD1775, niraparib, pamiparib).
   - (c) PET, where every study read took its fu,brain from an animal: Ridler 2014 (human V_T, monkey f_ND; "N/A" for human brain binding) and Schou 2015 (monkey V_T, rat fu,brain). The one paper that might hold PET against human brain homogenate, Summerfield 2008, is held as an abstract only.
2. **A rodent- or primate-against-human Kp,uu,brain comparison over more than a handful of compounds, with an agreement statistic.** None was found.
   - The multi-compound sources with a human leg are prediction models scored against literature values (Sato 2021: 28 compounds in the human model, 79% within 3-fold, AAFE 1.79; Liu and Kosugi 2023: 71% and 64% within 2-fold). Sato's human values were in part computed with rat or monkey binding fractions.
   - The direct comparisons are a handful of compounds each and have a human CSF or occupancy leg, not a brain leg (Feng 2018, four compounds).
   - Measured multi-compound comparisons exist only between animals (Kido 2022, 19 drugs; Trapa 2019, 133 compounds; Langthaler 2023, held).
3. **A between-laboratory figure for fu,brain.** Still none. Three PubMed searches and a semantic search of 40 records returned no interlaboratory or ring study of fu,brain as of 27 November 2026, so the row's record of 27 October 2026 still holds. The nearest things are within-laboratory:
   - Di 2011's statement that cross-species correlations "were not significantly different from the interassay correlation with the same species".
   - The held Gustafsson 2019 inter-day CV.
   - Two single laboratories reporting agreement with published values without a statistic (Holm and Linnet 2016; Nirogi 2020).

## 1. Human Kp,uu,brain

### 1.1 Microdialysis in patients (unbound concentration measured directly; no fu,brain enters)

All four were read as PubMed abstracts only. All are in acutely brain-injured intensive-care patients, the limit the held `shannon2013microdialysis` states. Bears on: the **translation gap** (they are human values an animal value could be set against); none makes that comparison itself in its abstract.

| Source | Drug, subjects | Quoted figure |
|---|---|---|
| Ederoth P, Tunblad K, Bouw R, Lundberg CJF, Ungerstedt U, Nordström CH, Hammarlund-Udenaes M. 2004. Br J Clin Pharmacol 57(4):427-35. PMID 15025740, PMC1884477, doi 10.1046/j.1365-2125.2003.02032.x | morphine, 7 traumatic brain injury patients | "The area under the concentration-time curve (AUC) ratio of unbound morphine in brain tissue to plasma was 0.64 (95% confidence interval 0.40, 0.87) in 'better' brain tissue [...], 0.78 (0.49, 1.07) in 'worse' brain tissue" |
| Frasca D, Dahyot-Fizelier C, Adier C, Mimoz O, Debaene B, Couet W, Marchand S. 2014. Antimicrob Agents Chemother 58(2):1019-23. PMID 24277041, PMC3910815, doi 10.1128/AAC.01760-13 | metronidazole, 4 patients | "mean metronidazole unbound brain/plasma AUC0-τ ratio equal to 102% ± 19% (ranging from 87 to 124%)" |
| Dahyot-Fizelier C, Frasca D, Grégoire N, Adier C, et al. 2013. Antimicrob Agents Chemother 57(6):2738-42. PMID 23571541, PMC3716118, doi 10.1128/AAC.02570-12 | cefotaxime, 5 patients | "mean cefotaxime unbound brain-to-plasma area under the curve ratio equal to 26.1 ± 12.1%" |
| Poeppl W, Zeitlinger M, Donath O, Wurm G, Müller M, Botha F, Illievich UM, Burgmann H. 2012. Int J Antimicrob Agents 39(4):343-5. PMID 22325119, doi 10.1016/j.ijantimicag.2011.11.019 | doripenem, 5 patients | "AUC(brain)/AUC(plasma) was 0.17 in one patient and 0.01 in the remaining four patients" |

Also seen, figure not in the abstract: Ullah S et al. 2020, Neurocrit Care 33(3):740-748, PMID 32219679, PMC7736006 (piperacillin, 10 haemorrhagic stroke patients). Morphine is the only one of these that is a central nervous system drug.

### 1.2 Patient tissue with a human-measured binding fraction (brain tumour, surgical studies)

Bears on: the **translation gap**, with the caveat that the tissue is tumour and the barrier in enhancing tumour is disrupted.

- **Mehta S et al. 2022**, Clin Cancer Res, doi 10.1158/1078-0432.CCR-21-1096, PMID 34702773 (PMID from a DOI search, mapping by date order, to be confirmed). Index rendering. Ceritinib, 10 patients, LC-MS/MS on resected tissue.
  - "Ceritinib was highly bound to human plasma protein [median fraction unbound (Fu), 1.4%] and to brain tumor tissue (median Fu, 0.051% and 0.045% in gadolinium-enhancing and -nonenhancing regions respectively)".
  - "Median unbound tumor-to-plasma ratios were 2.86 and 0.33 in enhancing and nonenhancing tumor, respectively."
- **Sanai N et al. 2018**, Clin Cancer Res 24(16):3820-8, doi 10.1158/1078-0432.CCR-17-3348, PMID 29798906 (as above). Index rendering. AZD1775, 20 glioblastoma patients, contrast-enhancing tumour.
  - "median unbound tumor-to-plasma concentration ratio of 3.2".
  - "In contrast to recent preclinical data, our phase 0 study [...] indicates good human brain tumor penetration" (the preclinical study was in mice): a one-compound human-against-mouse disagreement, in tumour.
- **Knight W, Margaryan T, Sanai N, Tovmasyan A. 2024**, J Pharm Biomed Anal 245:116150, PMID 38657366, doi 10.1016/j.jpba.2024.116150. PubMed abstract. Niraparib. "Equilibrium dialysis experiments revealed the fractions unbound of 0.05 and 0.16 for niraparib in human brain and plasma, respectively"; the Kp,uu itself is "Initial results", no number.
- **Jiang J et al. 2022**, Biomed Chromatogr 36(12):e5478, PMID 35938683, PMC10316684, doi 10.1002/bmc.5478. PubMed abstract. Pamiparib, method paper for total and unbound drug in human plasma and brain tumour; no ratio in the abstract.
- The held `zou2025kpuu` compiles "18 drugs measured from human glioblastoma tumors"; not re-read.
- Conference abstracts (brigimadlin, infigratinib, BDTX-1535, abemaciclib) were seen and not used. Brigimadlin's human Kp,uu uses "unbound fraction (fu): 0.654% (rat brain slice)".

### 1.3 PET through Kp,uu = (f_ND/f_P) x V_ND

- **Ridler K et al. 2014**, EJNMMI Res 4(1):66, PMID 26116126, PMC4452589, doi 10.1186/s13550-014-0066-y. Full text (read by the stopped pass while still on Fable, its step 4). [11C]GSK1034702, 4 healthy men (3 with usable arterial data) and 2 baboons.
  - The paper states the identity ("V_T = f_P/f_ND" under passive diffusion) and why the human term is missing: "it is not possible to measure fND directly".
  - Table 4 gives human brain tissue binding as "N/A"; "Monkey brain f_ND (=0.17) data was used for both human and baboon estimation."
  - Human cortex V_T 4.9 against f_P/f_ND 2.6; primate 4.0 against 3.4.
  - "The difference between V_T and f_P/f_ND is most likely due to experimental noise in the PET and equilibrium dialysis assays".
  - Derived by the pass, not stated by the authors: Kp,uu about 1.9 in human and 1.2 in baboon.
  - **Does not meet criterion 1** (the fu,brain is monkey). Bears on the translation gap (one compound, primate against human within about 2-fold) and carries an author remark on noise.
- **Schou M et al. 2015**, Int J Neuropsychopharmacol 18(10):pyv036, PMID 25813017, PMC4648157, doi 10.1093/ijnp/pyv036 (AstraZeneca and Karolinska; three authors declare AstraZeneca employment and shares). Full text. Monkeys only, 13 drugs (caffeine, citalopram, clomipramine, clozapine, diazepam, doxepin, morphine, nicotine, selegiline, sertraline, sulpiride, venlafaxine, verapamil).
  - The binding term is rodent: Kp,uu "was calculated using the V_T value obtained using PET and in vitro estimates of the fractions of unbound drug in rat brain slices (V_u(brain)) and nonhuman primate plasma".
  - "the unbound partition coefficient (K_p.uu) for 8 of the 12 CNS drugs approached unity (within 3-fold)".
  - "The application of V_u(brain) values, obtained from rat brain slices, to estimate K_p.uu in nonhuman primates is based on the assumption that there are no significant species differences [...] this independency requires further empirical confirmation."
  - The same V_T gives different Kp,uu by binding method (Table 3, rhesus, microdose, homogenate against slice): citalopram 1.32 / 0.73, clomipramine 25.08 / 4.84, sertraline 4.51 / 1.63, venlafaxine 2.35 / 1.12, verapamil 0.78 / 0.48.
  - No human leg and no comparison with human or rodent Kp,uu. Bears on neither gap directly. Its method-against-method spread (up to about 5-fold, a ratio derived by this pass) is a between-method figure inside one study, **not** a between-laboratory one.
- **Gunn RN et al. 2012**, J Cereb Blood Flow Metab 32(5):874-83, PMID 22274741, PMC3345915, doi 10.1038/jcbfm.2012.1. Abstract only: PET with equilibrium dialysis "for 36 compounds in the pig". No human data in the abstract. Full text not reached (the connector returned none; Europe PMC answered HTTP 500 twice, a transient status and not a refusal).
- **Johnström P et al. 2025**, J Pharmacol Exp Ther 392(9):103638, PMID 40865207, PMC12597574, doi 10.1016/j.jpet.2025.103638. PubMed abstract. Savolitinib, monkeys only, Kp,uu 0.65 and 0.60 "using predetermined in vitro values for free fractions"; no human leg.
- Held and not re-read:
  - `storelli2021ref` (three P-gp substrates against human PET).
  - `summerfield2008prediction`, abstract only: "In vitro estimates of human brain-blood or brain-plasma ratios [...] agree well with in vivo values derived from clinical PET and post-mortem studies". Its full text is the most likely place for PET set against human brain homogenate and remains unread.

## 2. Animal against human Kp,uu,brain over more than a handful of compounds

No such measured comparison with an agreement statistic was found. What was found, nearest first:

- **Sato S, Matsumiya K, Tohyama K, Kosugi Y. 2021**, AAPS J 23(4):81, PMID 34085128, PMC8175309, doi 10.1208/s12248-021-00609-6 (Takeda; held as `sato2021translational`, whose note carries no statistic). Full text of the main article read here; saved `pages/fulltext_PMC8175309.txt`; Supplemental Table 2 not reached.
  - It is a **prediction model** (in vitro efflux to Kp,uu), fitted to "68, 26, and 28 compounds" in rat, monkey and human, not a comparison of observed values between species.
  - "The percentages of compounds with K_p,uu,brain predicted within 3-fold variability were 71, 73, and 79% in rats, monkeys, and humans, respectively"; "The AAFE values were 2.20, 2.24, and 1.79 for K_p,uu,brain".
  - On the human data: "Only a few studies measuring K_p,uu,brain in humans exist and will remain limited because of ethical concerns (Supplemental Table 2)".
  - **A caveat for the translation gap.** "When only the total concentrations in plasma, CSF, and brain were available, [...] K_p,uu,CSF or K_p,uu,brain [was calculated] by using unbound fractions in the plasma and brain that were obtained internally", and the internal fractions were measured in rat and monkey only ("unbound fractions in both the brain and plasma of rats and monkeys were determined"). So some of its human Kp,uu,brain values rest on a non-human fu,brain, the same structure 9.100 records for Langthaler 2023's human leg. Which ones is in the unread supplement.
  - Species statement: the fitted MDR1 activity factors "were the highest in rats at 0.395, whereas those in monkeys and humans were comparable at 0.126 and 0.096".
- **Liu S, Kosugi Y. 2023**, AAPS J 25(5):86, PMID 37667061, doi 10.1208/s12248-023-00850-1 (Takeda). PubMed abstract. Prediction of human Kp,uu,brain from rat and monkey machine-learning models: "accuracy within 2-fold error was 71% and 64% (R^2 = 0.30 and 0.52), respectively". A prediction-against-observed statistic, not an observed species comparison.
- **Feng B et al. 2018**, J Pharm Sci 107(8):2225-2235, PMID 29608887, doi 10.1016/j.xphs.2018.03.018 (Pfizer). PubMed abstract.
  - "Four P-glycoprotein (P-gp) and breast cancer resistance protein (BCRP) substrates with human cerebrospinal fluid (CSF) concentrations"; unbound brain ratios measured in rat and monkey; the human leg is CSF.
  - "for P-gp substrates that are weak or non-BCRP substrates, improved brain penetration was observed in NHPs and humans than in rats. Overall, NHP appears to be more predictive of human brain penetration [...] than rat."
  - Four compounds, no agreement statistic.
- **Sawant-Basak A et al. 2023**, Biopharm Drug Dispos, doi 10.1002/bdd.2351, and **2016**, Xenobiotica, doi 10.3109/00498254.2016.1166531 (Pfizer). Index rendering. One compound each; the human leg is PET receptor occupancy, not a measured Kp,uu. PF-05212377: unbound brain to unbound plasma ratio "of 0.05 in rat and 0.64 in non-human primates", with the human occupancy potency matching the monkey's.
- **Animal against animal only** (these bear on the translation gap only by analogy):
  - Kido Y et al. 2022, Drug Metab Pharmacokinet 42:100426, PMID 34974334, doi 10.1016/j.dmpk.2021.100426. PubMed abstract. 19 drugs in mouse, monkey and dog: "the K_p,brain values of 7 compounds out of 12 P-gp substrates [...] in monkey and dog were more than three-fold higher than those in mice and a similar trend was observed in the brain-to-plasma unbound concentration ratios (K_p,uu,brain)".
  - Trapa PE et al. 2019, Drug Metab Dispos 47(4):405-411, PMID 30683809, doi 10.1124/dmd.118.083279. PubMed abstract. "133 unique compounds across three preclinical species"; a prediction framework, no human observed leg in the abstract.
  - Doran 2012 (doi 10.1124/dmd.112.046391) and Shaffer 2014 (doi 10.1002/jps.23927). Index rendering. Rat against dog and monkey, a few compounds; rat under-predicted large animals for the P-gp substrates risperidone and 9-hydroxyrisperidone ("0.17 (0.12, 0.22)").
- **On the fu,brain term alone**: Di L et al. 2011, Drug Metab Dispos 39(7):1270-7, PMID 21474681, doi 10.1124/dmd.111.038778 (Pfizer). PubMed abstract only.
  - Equilibrium dialysis in brain homogenate of seven species and strains including cynomolgus monkey and **human**: "the fractions unbound of the seven species and strains were strongly correlated with correlation coefficients ranging from 0.93 to 0.99"; "no correction is needed for extrapolation of fraction unbound from Wistar Han rat to the other species or strains".
  - This is a second, independent laboratory for what the held `summerfield2008prediction` (GlaxoSmithKline) states. The number of compounds is not in the abstract.
- Excluded and not relied on: the Fagerholm 2022 bioRxiv preprint on human Kp,uu,brain (9.100, 9.101) surfaced in every semantic search; nothing is asserted from it.

## 3. A between-laboratory figure for fu,brain

**None exists in what these searches reach, as of 27 November 2026; the row's statement still holds.**

Searches:
- PubMed for fu,brain or brain tissue binding with interlaboratory, cross-laboratory, multi-site, cross-company, consortium and reproducibility terms. The stopped pass: 20 records, none an interlaboratory study. This pass: 1 record, Nirogi 2020.
- Europe PMC title searches by the stopped pass (`pages/_q_fubrain_*.log`).
- A semantic search of 40 records (`pages/consensus_q3_interlab.txt`), every title read.

What comes nearest, none of it a between-laboratory statistic:

- Di 2011 (above): cross-species correlations "were not significantly different from the interassay correlation with the same species". One laboratory; the interassay coefficient itself is not in the abstract.
- Holm KMD, Linnet K. 2016, Int J Legal Med 130(6):1519-1526, PMID 27055456, doi 10.1007/s00414-016-1365-9. PubMed abstract. Equilibrium dialysis of **human** post-mortem brain: "showed good reproducibility for the previously published f_u values for eight common drugs (alprazolam, citalopram, codeine, methadone, morphine, diazepam, oxycodone, tramadol)". About 50 cases, median R-methadone f_u "3.9 % (range 3.0-5.3 %)". One laboratory set against the literature, qualitatively; the range is between individuals.
- Nirogi R et al. 2020, Xenobiotica 50(10):1228-1235, PMID 32498645, doi 10.1080/00498254.2020.1771795. PubMed abstract. 15 CNS drugs, "similar and are consistent with the literature values"; no statistic.
- Schou 2015 (section 1.3): the between-method spread of Kp,uu from one V_T.
- Held: `gustafsson2019regional` (inter-day CV below 20%, one laboratory).

Bears on: the **measurement-noise gap**, and only as within-laboratory or qualitative evidence. Nothing found bounds the between-laboratory spread of fu,brain or of Kp,uu,brain.

## 4. Which gap each source bears on

| Source | Translation gap | Measurement-noise gap |
|---|---|---|
| Ederoth 2004, Frasca 2014, Dahyot-Fizelier 2013, Poeppl 2012 (human microdialysis) | yes: human values, one drug each, patients | no |
| Mehta 2022, Sanai 2018, Knight 2024, Jiang 2022 (human tumour tissue) | yes, in tumour | no |
| Ridler 2014 | yes: one compound, monkey fu,brain | an author remark only |
| Schou 2015 | no human leg | between-method, not between-laboratory |
| Sato 2021, Liu and Kosugi 2023 | prediction statistics; human values partly on animal fu,brain | no |
| Feng 2018, Sawant-Basak 2016 and 2023 | yes: a handful, human leg is CSF or occupancy | no |
| Kido 2022, Trapa 2019, Doran 2012, Shaffer 2014 | animal against animal only | no |
| Di 2011 | yes, for the fu,brain term (human homogenate included) | within-laboratory only |
| Holm and Linnet 2016, Nirogi 2020 | Holm: human fu,brain values | qualitative agreement with literature, no figure |

## 5. Not done, and limits

- **Abstract only, full text unread:** Di 2011, Gunn 2012 (HTTP 500 twice, to retry at the same address), Feng 2018, Trapa 2019, Kido 2022, Liu and Kosugi 2023, Holm and Linnet 2016, the four microdialysis papers (three are in PubMed Central), Knight 2024, Jiang 2022.
- **Index rendering only:** Mehta 2022, Sanai 2018, Sawant-Basak 2016 and 2023, Doran 2012, Shaffer 2014.
- **Sato 2021's Supplemental Table 2**, which says which human Kp,uu,brain rest on a human fu,brain, was not reached.
- **Summerfield 2008's full text** stays the most likely holder of human PET against human brain homogenate.
- **Two reviews not opened** that may list human microdialysis values against rodent ones: Hammarlund-Udenaes 2017, AAPS J, doi 10.1208/s12248-017-0108-2, PMID 28762127; Hammarlund-Udenaes and Loryan 2025, Expert Opin Drug Deliv 22(3):421-439, PMID 39895003.
- **No licence was verified and no `docs/references.bib` entry was built.** Fields are from PubMed records except where marked index rendering. Subscripts in quotations are as the connector rendered them and are to be rechecked against typeset text before any is carried into a living document.
- **Not saved as files:** the Schou 2015 and Ridler 2014 full texts and the last three semantic searches came back inline; the progress log holds the quotations.
- **Text addressed to an AI assistant, reported and not acted on:** each Consensus result ends with "IMPORTANT INSTRUCTIONS" on how to cite its records, and each PubMed connector result carries a notice telling the assistant to attribute PubMed and link DOIs.