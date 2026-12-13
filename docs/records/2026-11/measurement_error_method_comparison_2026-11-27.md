# Measurement error of the plasma unbound fraction: method comparison, reproducibility and systematic effects

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `measurement_error_pass/method_comparison_report.md`. Row
> 9.154 of `docs/open_decisions.md` on `main` (8b0bd2ed, read 9 December 2026) still lists the two passes it owes
> before the build (the stated-spread inventory and the method-comparison pass, `[P 25]`) as owed; this record is one
> of them as done on 27 November 2026, and nothing has been ruled on it.
>
> Model: Fable 5.2, by its header and its progress log (no fallback logged; the session's transcript of the workflow
> that ran the measurement-error passes holds Fable 5.2 messages only). Finished: log step 23 reads "Finished", and
> lists the open items a later pass would take up (full texts not reached, the Kazmi 2026 PDF not re-read, serum and
> anticoagulant effects not searched).
>
> Independent check: `measurement_error_method_comparison_2026-11-27.check.md` beside this record (Fable 5.2,
> finished): 268 claims checked, 258 confirmed, 8 corrected (six citation details, among them Beijer et al. dated 2023
> not 2022 and a PMID for Kurz et al. 1977, and two statements, among them that neither Kazmi's abstract nor its
> bibliography note says "human"), 2 not found. The corrections are in the check and are not applied to the text
> below.
>
> Not copied: the saved pages of `method_comparison_pages/` and `method_comparison_check_pages/` (Europe PMC records,
> Consensus full-text extracts), listed with address, time and SHA-256 in
> `measurement_error_method_comparison_2026-11-27_pages_manifest.tsv`; they stay on the machine where the pass ran, in
> the scratch folder only. Also not copied: `tools/abstracts_batch1.txt` and `abstracts_batch2.txt` (Europe PMC
> abstracts printed from the saved search pages), `tools/row9113.txt` (row 9.113 as it stood on 27 November), and the
> check's transcription of Wang and Williams 2013 Table 1 with seven of the article's sentences
> (`method_comparison_check_pages/wang_williams_2013_table1_transcribed.txt`, listed in the manifest), whose licence
> is unverified. The scripts and their outputs (`tools/epmc.py` and the check's `check_tools/`) are in the folder
> `measurement_error_method_comparison_2026-11-27/` with the same relative names.
>
> Licences: section 5 below says the per-compound numbers it transcribes from Wang and Williams 2013 and from Kalvass
> 2018 Table 3 "sit in this scratch report only" and asks that their licences be verified before any of them enters a
> data file. Filed, they are in the repository in this record's text (kept as written); their licences are still
> unverified as of 9 December 2026, and none of them is in a data file.
>
> Paths: names relative to the scratch folder `measurement_error_pass/` (the progress log, `tools/`, the page folders)
> name the session's working copy; the logs are filed as `measurement_error_method_comparison_2026-11-27.progress.md`
> and `measurement_error_method_comparison_2026-11-27.check.progress.md`.

Research pass of 27 November 2026 (Fable 5.2). Written section by section; the progress log is beside this file.

Conventions used below. Author lists, years, PMIDs and DOIs are as Europe PMC's records gave them on 27 November 2026 (saved JSON in the pages directory) unless a line says otherwise; volume and pages are given only where that record held them. "Held" says what was read and where. Quotations are verbatim from the place named. "Scale" says whether the statistic is on fu, on percent bound or on log fu. A line beginning "Recalculated by this pass" is arithmetic on a table of the paper, not a statement of its authors. fu = unbound fraction; ED = equilibrium dialysis; RED = rapid equilibrium dialysis device; UF = ultrafiltration; UC = ultracentrifugation.

## 1. Studies that measure the same compounds by two or more methods

### 1.1 Wang and Williams 2013 - UF (mass balance) against RED, 15 drugs in human plasma
- Citation: Wang C, Williams NS. A mass balance approach for calculation of recovery and binding enables the use of ultrafiltration as a rapid method for measurement of plasma protein binding for even highly lipophilic compounds. J Pharm Biomed Anal 2013, pages 112-117 (Europe PMC record; volume not in the record read). PMID 23312388, PMC3545278, DOI 10.1016/j.jpba.2012.11.018.
- Held: full text (author manuscript in PubMed Central), read through the PubMed connector's full-text tool on 27 November 2026.
- Methods compared: UF in Centrifree devices with mass-balance calculation, against RED; both against literature values.
- Compounds: 15 commercial drugs in human plasma (Table 1); 27 compounds in mouse plasma (Table 2). 10 uM, n = 3.
- Matrix: human plasma (and mouse plasma).
- Temperature and conditions: RED "agitated in a shaking water bath set at 100 rpm and 37°C for 4 hours" (section 2.2); UF "incubated along with the Centrifree® device at 37°C, 5% CO2 for 20 min" and "spun at 1000 × g for 5 min at RT" (section 2.3). pH was not controlled in RED: "The starting pH of the plasma used for the experiments reported here was pH 7.8. A minimal shift to pH 7.9 was noted after incubation of the Centrifree device at 37°C, 5% CO2; however, a more significant change was noted in the pH of the plasma in the RED device after four hour incubation at 37°C atmospheric CO2 to pH 8.2 (data not shown)" (section 3.3).
- Agreement statistic as stated: none numeric for human plasma. "In general, similar values were reported using both methods (Fig. 2)" (section 3.3); Fig. 2 is a regression of mouse-plasma percent bound. On the literature: "PPB values reported in the literature vary widely because of the use of different methods and variations in those methods" (section 3.2).
- Scale: percent bound (Table 1, mean ± SEM).
- Recalculated by this pass from Table 1 (fu = 100 - %PPB; human plasma): fu(UF)/fu(RED) has median 1.75 and geometric mean 2.04 over the 15 drugs; 10 of 15 are within 2-fold; the standard deviation of log10 of the ratio is 0.24. Percent bound is given to one decimal, so a fu of 0.2% or 0.4% is itself rounded by up to a quarter of its value.
- Highly bound drugs separately: the authors give none. Recalculated by this pass: for the six drugs with fu below 0.1 by either method the UF/RED ratios on fu are indomethacin 2.0 (0.4% against 0.2%), lovastatin 6.5 (2.6% against 0.4%), paclitaxel 4.4, tolbutamide 1.75, verapamil 3.6, warfarin 2.75 (1.1% against 0.4%); UF is the higher in every case.
- Systematic effects named by the authors: RED not at equilibrium at 4 h for larger molecules ("Only 22% of RMT5265, 29% of vinblastine, and 42% of verapamil had reached the opposite side of the membrane after four hours of incubation (data not shown)"), the pH shift quoted above, and instability over the longer RED incubation.
- Limits: RED here ran without pH control and without verified equilibrium, so the differences mix method with condition; the authors attribute them to RED.

### 1.2 Kalvass et al. 2018 - flux dialysis against reported values, 14 compounds, most below fu 0.01
- Citation: Kalvass JC, Phipps C, Jenkins GJ, Stuart P, Zhang X, Heinle L, Nijsen MJMA, Fischer V. Mathematical and experimental validation of flux dialysis method: an improved approach to measure unbound fraction for compounds with high protein binding and other challenging properties. Drug Metab Dispos 2018;46(4):458-469 (Europe PMC record). PMID 29437872, DOI 10.1124/dmd.117.078915.
- Held: full text in part - the first 40,000 of 65,484 characters (abstract, methods, results to the UCN-01 section), read through Consensus's full-text tool on 27 November 2026. The discussion was not read.
- Methods compared: flux dialysis (plasma against plasma, initial rate) against reported fu "obtained from conventional methods"; the reported values are from different laboratories and methods (Table 3 cites one reference per compound).
- Compounds: 14; 11 with discrete reported fu "ranging from 0.000013 to 0.22".
- Matrix: pooled human plasma ("typical lots consisted of a pool from 25 male donors").
- Temperature: "at 37 °C in a 5% CO2 atmosphere with shaking at 150 rpm for up to 120 hours" (Materials and Methods, Flux Dialysis Experiment).
- Agreement statistic: "The flux dialysis f u values for the 11 compounds were in good agreement with their reported f u values (all within 2.5-fold; R 2 = 0.980)" (abstract); "Flux dialysis f u values were highly correlated with ( r 2 = 0.980) and in good agreement (within ± 2.5-fold) with cited literature values obtained from other methods (Fig. 3)" (Results; the extracted text renders the sign as "6"). In the Kalvass quotations of this report the extraction artefacts are restored: "±" for "6", "~" for ";", "×" for "/C2", "μM" for "m M". Also: "All cited literature and flux dialysis f u values were also similar (i.e., discrete f u values within ~2-fold) to AbbVie historical equilibrium dialysis f u values (data not shown".
- Reproducibility: "R slope estimates were obtained with a median interday %CV (95%ile range) of 13% (2% -32%) (Table 3)"; the table footnote says "%CV values for flux dialysis f u are identical to Rslope %CV".
- Scale: fold on fu (that is, log fu); CV on fu.
- Highly bound drugs separately: the set is itself highly bound - 9 of the 11 compounds with discrete reported values have reported fu of 0.025 or less, and 8 have 0.016 or less (Table 3) - so the 2.5-fold bound is in effect a statement about fu below 0.1. Table 3 pairs (flux, reported): imipramine 0.14/0.13; quinidine 0.11/0.22; sertraline 0.035/0.016; glecaprevir 0.024/0.025; indomethacin 0.0094/0.010; nelfinavir 0.0028/0.0042; itraconazole 0.0021/0.0021; glyburide 0.0011/0.0010; UCN-01 0.000089/0.000073; amiodarone 0.000057/0.00014; venetoclax 0.000012/0.000013.
- Limits: 11 compounds; the comparator is a single literature value each; the flux method's scaling constant was fitted on these same 11 compounds ("The average P mem constant (95% prediction interval) estimated from 11 compounds with known f u was 75.2 (32 -150) × 10-6 cm/s"), so the 2.5-fold agreement is not an independent validation.

### 1.3 Ryu et al. 2019 - ED against UC, 10 drugs, all with fu below 0.01
- Citation: Ryu S, Riccardi K, Patel R, Zueva L, Burchett W, Di L. Applying two orthogonal methods to assess accuracy of plasma protein binding measurements for highly bound compounds. J Pharm Sci 2019. PMID 31419399, DOI 10.1016/j.xphs.2019.08.004. Pages 3745-3749 (Europe PMC record).
- Held: abstract only (Europe PMC, read 27 November 2026). Full text: Consensus's full-text tool answered "blocked: not open access"; the publisher page returned only an Elsevier redirect stub. The repository's bib note records the same outcome on 27 October 2026.
- Methods: equilibrium dialysis against ultracentrifugation, one laboratory (Pfizer).
- Compounds: "10 highly bound drugs (fu < 0.01)".
- Matrix and temperature: plasma; species and temperature are not stated in the abstract.
- Statistic: "The results show that the 2 very different methods yield comparable fu values, generally within 2-fold of each other" (abstract).
- Scale: fold on fu (log fu).
- Highly bound separately: yes, the whole study is below fu 0.01. "generally" is the authors' word; the abstract gives no count of exceptions, and the per-drug table is unread.

### 1.4 Kazmi et al. 2026 (IQ consortium) - three methods against a consensus, 20 compounds, all with fu below 0.01
- Citation: Kazmi F, Gradhand U, Gangl ET, Fricke R, Aldinger T, Chambers R, Donzelli M, Ferguson D, Francq BG, Harradine PJ, et al. (22 authors) Breaking the 1% unbound threshold: an IQ consortium whitepaper on the evaluation of plasma protein binding of highly bound compounds. Drug Metab Dispos 2026. PMID 42612543, DOI 10.1016/j.dmd.2026.100358.
- Held by this pass: abstract only (Europe PMC and Consensus, read 27 November 2026); Consensus full text "blocked: not open access"; publisher page gave a redirect stub. Held by the repository: the full text, read on Fable on 27 October 2026 from an owner-supplied PDF, recorded in the note of `kazmi2026iqconsortium` in `docs/references.bib` (read by this pass on 27 November 2026; file last committed 082941d, 25 November 2026). The PDF's directory is not in this checkout, so the quotations below marked "bib note" were not re-read against the paper today.
- Methods: equilibrium dialysis (all 11 companies; RED device 8, HTD device 3), flux dialysis (one company, 18 compounds), plasma P450 IC50 shift (one company, 8 compounds) (bib note).
- Compounds: "20 compounds highly bound to plasma proteins with fu values <1%" (abstract).
- Matrix: human plasma (the abstract says "plasma"; the bib note's title for the quantity is human fu,plasma). Temperature: not in the abstract or the bib note.
- Statistic, method against consensus: "100% within 3-fold; 90% within 2.1-fold; r2 >= 0.947" (bib note, quoting p. 5).
- Statistic, device within ED: the device effect is "minor", under 1.25-fold for 14 of 20 compounds, but for six compounds HTD values run "2.1-fold to 3.4-fold greater" than RED (bib note, quoting section 3.4, p. 9).
- Scale: fold on fu (log fu); average absolute fold error.
- Highly bound separately: yes, the whole study. Its between-laboratory figures are in section 2.1.

### 1.5 Enlo-Scott et al. 2026 - ED, UF and UC, 26 small molecules
- Citation: Enlo-Scott Z, Dudal V, Gredelj M, Shanmugalingam T, Klammers F, Bassani D, Umehara K, Keemink J. A framework for plasma protein binding: comparing methods for diverse small molecules and adapting for novel modalities. J Pharm Sci 2026. PMID 42309206, DOI 10.1016/j.xphs.2026.104367.
- Held: abstract only (Consensus and Europe PMC, read 27 November 2026). Not open access.
- Statistic: "Results demonstrated strong correlation between methods (R2 = 0.95), with ED data aligning closely with literature values (R2 = 0.97)" (abstract).
- Scale: not stated in the abstract (fu, percent bound or log fu); an R2 without its axis does not give a half-width. Species, temperature and any highly bound subset are not in the abstract.

### 1.6 Dimitrijevic et al. 2023 - RED, UF and UC, 12 substances
- Citation: Dimitrijevic D, Fabian E, Funk-Weyer D, Landsiedel R. Rapid equilibrium dialysis, ultrafiltration or ultracentrifugation? Evaluation of methods to quantify the unbound fraction of substances in plasma. Biochem Biophys Res Commun 2023. PMID 36812744, DOI 10.1016/j.bbrc.2023.02.021. Volume 651, pages 114-120 (Europe PMC record).
- Held: abstract only. Publisher page gave a redirect stub.
- Statistic: qualitative only. "Compared to RED or UF, UC resulted in a generally higher fu of lipophilic substances. fu obtained after RED and UF were more consistent with published data. For half of the substances, UC resulted in fu higher than the reference data. UF, RED and both UF and UC, resulted in lower fu of Flutamide, Ketoconazole and Colchicine, respectively" (abstract).
- Scale: fu. Plasma species and temperature are not in the abstract. No statistic for highly bound substances separately; the direction (UC higher for lipophilic substances) is the usable content.

### 1.7 Smeltz, Wambaugh and Wetmore 2023 - UC against RED, perfluoroalkyl substances (not drugs)
- Citation: Smeltz MG, Wambaugh JF, Wetmore BA. Plasma protein binding evaluations of per- and polyfluoroalkyl substances for category-based toxicokinetic assessment. Chem Res Toxicol 2023. PMID 37184865, PMC10506455, DOI 10.1021/acs.chemrestox.3c00003.
- Held: full text in part (characters 0-38,989 of 44,603 through Consensus's full-text tool, saved; read by targeted search, not end to end).
- Matrix: human plasma. Compounds: 71 PFAS by UC; a subset by RED.
- Statistic: "Omitting the 8 PFAS where fup was unmeasurable and/or equilibrium was not achieved in the RED assay, comparison of the 14 RED and UC fup values, showed that seven were within 3-fold of each other."
- Scale: fold on fu. Mostly highly bound ("over half of the PFAS showing PPB exceeding 99.5% (fup < 0.005)", abstract). These are not drugs, and the authors attribute RED failures to non-equilibrium for high-mass, lipophilic chemicals.

### 1.8 Nakai et al. 2004 - micro-scale UC against reported values, 10 drugs
- Citation: Nakai D, Kumamoto K, Sakikawa C, Kosaka T, Tokui T. Evaluation of the protein binding ratio of drugs by a micro-scale ultracentrifugation method. J Pharm Sci 2004. PMID 14999723, DOI 10.1002/jps.20012. Volume 93(4), pages 847-854 (Europe PMC record).
- Held: abstract only.
- Matrix: human plasma. Temperature: not in the abstract.
- Statistic: "Human plasma protein binding ratios of 10 drugs estimated by this method correlated well with reported values determined by other methods, such as ultrafiltration and equilibrium dialysis, with a correlation factor of 0.98 and a slope of 0.99."
- Scale: percent bound (protein binding ratio). A correlation on percent bound says little about fu for highly bound drugs.
- Highly bound, a modelled systematic term: "Contamination of albumin was 0.13% of that in plasma. Simulation analysis demonstrated that at an actual free fraction of 1% (protein binding ratio of 99%), the extent of overestimation of free fraction was just 13% and the apparent free fraction was 1.13%." This is a simulated one-sided bias of UC at fu 0.01, growing as fu falls.

### 1.9 Other multi-compound comparisons, abstract only, with what the abstract supports
| Study (PMID, DOI) | Comparison | n | Abstract's statistic, verbatim | Scale |
|---|---|---|---|---|
| Niosi et al. 2025, Drug Metab Dispos (DOI 10.1016/j.dmd.2025.100066) | presaturation ED, standard ED and an orthogonal approach; human plasma; 37 °C or 4 °C | 3 PROTACs with values (fu 0.00042 to 0.020) | "good concordance (1.1-fold to 2.7-fold difference) between the methods evaluated" | fold on fu; all highly bound; not conventional small molecules |
| Isbell et al. 2019, J Pharm Sci (30336155, 10.1016/j.xphs.2018.10.004) | equilibrium gel filtration, radiolabel against LC-MS/MS detection | not in abstract | "comparable results over the range of 0.005%-4% free, with a slope of 1.0 and a R2 = 0.93" | regression on percent free (axis scale not stated); one separation method, two detections |
| Ahmad et al. 2021, Bioanalysis (34275331, 10.4155/bio-2021-0109) | RED against SPME | 3 | "average protein binding across three concentrations by RED and SPME was 33.1 and 31.7% for metoprolol, 89.0 and 86.6% for propranolol and 99.2 and 99.0% for diclofenac" | percent bound; for diclofenac that is fu 0.8% against 1.0% (arithmetic by this pass) |
| Ferguson et al. 2019, Toxicol In Vitro (31195086, PMC6717004) - full text held, read by targeted search | RED against SPME, environmental chemicals | - | "for permethrin, SPME yielded Fub of near to 70%, while the RED device resulted in a value <1%"; "many high LogKOW non-pharmaceuticals fail to equilibrate in RED in protein-free controls" (abstract) | fu; a failure mode (non-equilibrium), not a spread |
| Waters et al. 2008, J Pharm Sci (18300299, 10.1002/jps.21317) | RED against standard ED, human plasma | 18 drugs | none numeric ("robust and accurate methodology") | - |
| Banker et al. 2003, J Pharm Sci (12712416, 10.1002/jps.10332) | 96-well ED against standard ED | 10 | none numeric | - |
| Zamek-Gliszczynski et al. 2011, J Pharm Sci (21213309, 10.1002/jps.22452) | ED of unlabelled drug against radiolabelled definitive values | 11 | none numeric ("in agreement") | - |
| Kieltyka et al. 2016, J Pharm Sci (26886323) | discrete and cassette UC against literature; serum | 20 | none numeric ("linear correlation with literature values") | - |
| Weiss and Gatlik 2014, J Pharm Sci (24375113, 10.1002/jps.23818) | equilibrium gel filtration against standard methods | 9 | none numeric; "The difficulty is not mostly assay sensitivity but rather experimental bias" for "fu < 2%" | - |
| Schuhmacher et al. 2004, J Pharm Sci (14999720, 10.1002/jps.10588) | Transil partitioning against erythrocyte partitioning, UF and ED | 8 (fu 0.018-35%) | "The results ... are identical" | - |
| Ye et al. 2017, J Pharm Biomed Anal (28365514) | automated against manual RED | 10 | "very similar" | percent bound |
| Jeon et al. 2025, Pharmaceutics (40006640, PMC11859236) - open; abstract and Consensus excerpts read | sequential UF against mass-balance UF (two UF variants) | 9 | "The fold differences ranged from 97.9% to 113.8%, with an average of 103.5%" | ratio of percent bound, not of fu |
| Kurz et al. 1977, Arzneimittelforschung (no PMID found by this pass) | ED, UF, UC, gel filtration; bovine plasma | - | "reproducibility differs only slightly within the four methods" | not human |
The full texts of the J Pharm Sci validation papers hold per-drug tables from which a ratio could be computed; none was reached.

### 1.10 Single-drug comparisons in human plasma or serum (abstract only unless marked)
| Study | Drug (approximate fu) | Methods, temperature | Verbatim result | Scale |
|---|---|---|---|---|
| Mungall et al. 1984, J Pharm Sci (6470938) | warfarin (fu about 0.005-0.01) | UF against ED, "37 degrees C and pH 7.45", patient plasma | "The HPLC procedure yielded a percentage of free warfarin by ultrafiltration of 0.969 +/- 0.203 and a value of 0.690 +/- 0.095 by equilibrium dialysis (p less than 0.05)" (7 patients); 12 further patients: "1.01 +/- 0.69 by ultrafiltration and 0.44 +/- 0.34 by equilibrium dialysis" | percent free; UF/ED = 1.4 and 2.3 (arithmetic by this pass). Highly bound. |
| Gijsen et al. 2024, Ther Drug Monit (DOI 10.1097/ftd.0000000000001294) | ceftriaxone (median unbound 14.5 of total 108.6 mg/L by ED) | UF "9500 g at 37°C for 30 minutes" against ED "37°C for 4 hours"; 32 samples, 28 ICU patients | "Bland-Altman analysis, with a mean relative bias of 43.3% and wide agreement limits (-21% to 108%)" | relative difference of unbound concentration, equal to a relative difference of fu. The only limits of agreement found by this pass. |
| Oellerich and Müller-Vahl 1984, Clin Pharmacokinet (6705428) | phenytoin (fu about 0.08) | UF (EMIT FreeLevel), UC, ED; about 40 patient sera | "ultrafiltration vs ultracentrifugation, y = 0.94x + 0.60%; ultrafiltration vs equilibrium dialysis, y = 1.02x - 0.60%"; "The mean value of the results obtained by ultracentrifugation was significantly about 8% lower than that observed with equilibrium dialysis" | percent free; fu below 0.1 |
| Melten et al. 1985, J Pharm Sci (DOI 10.1002/jps.2600740625) | phenytoin, phenobarbital | ED, UF, gel permeation | "Free fractions of phenytoin were 18.1 +/- 1.1, 17.0 +/- 2.1, and 19.4 +/- 1.2%, respectively"; phenobarbital "58.7 +/- 1.8, 58.3 +/- 1.5, and 55.1 +/- 1.7%" | percent free (matrix not stated in abstract) |
| Barré et al. 1985, Clin Chem (3917383) | valproic acid | ED, UF, UC; pooled serum and albumin solutions | "Results by ultracentrifugation differed from those by equilibrium dialysis and ultrafiltration, which agreed reasonably well with each other" | qualitative |
| Verbeeck and Cardinal 1985, Arzneimittelforschung (4026915) | phenytoin, salicylic acid, propranolol, pethidine, chlorpromazine | ED against bench-top UC | "only in the case of propranolol the actual binding values obtained by the two techniques were very similar. In the case of phenytoin, salicylic acid and pethidine, ultracentrifugation gave higher plasma binding values than equilibrium dialysis. Binding values obtained by the two methods for chlorpromazine were not correlated at all" | qualitative; direction of UC opposite to Dimitrijevic 2023 |
| Stove et al. 2015, Ther Drug Monit (25072945) | vancomycin (fu about 0.7) | UF at 4 °C and 37 °C against ED at 37 °C; 39 samples | "The median fu after ED was 72.5% [interquartile range (IQR), 68.7%-75.0%]. Ultrafiltration at 4°C and 37°C resulted in a median fu of 51.6% (IQR, 48.6%-54.8%) and 75.2% (IQR, 69.3%-78.6%), respectively" | fu; low binding |
| Colman et al. 2019, Ther Drug Monit (30633089) | piperacillin (fu about 0.9) | UF at 4 °C and 37 °C against ED | "There were no systematic or proportional differences between UF at 4°C and equilibrium dialysis at 4°C" | fu; low binding |
| Metsu et al. 2020, Sci Rep (DOI 10.1038/s41598-020-69102-y) - full text held | dolutegravir (fu about 0.006) | UF against ED at 25 and 37 °C | chosen UF condition "no statistically significant difference between UF and ED at 37°C"; the temperature result is in section 3.1 | fu; highly bound |

## 2. Reproducibility of fu within a method: between runs, sites and laboratories

### 2.1 Kazmi et al. 2026 (IQ consortium) - 11 companies, 20 compounds with fu below 0.01, equilibrium dialysis
- Citation and what is held: as section 1.4. Every quotation here is from the repository's bib note for `kazmi2026iqconsortium` (full text read on Fable on 27 October 2026), not re-read against the paper today.
- Design: 11 pseudonymised companies; ED by all 11 (RED device 8, HTD device 3); human plasma.
- Precision: "The in vitro f[u] values generally showed good intralab precision (CV < 30%), and the interlab precision was higher (average CV about 70%)" (Discussion, p. 10).
- Accuracy against the consensus value: "10 of 11 companies achieved >80% reported values within 3-fold of the overall consensus f[u] value derived from the 3 methods. Seven of 11 companies achieved an overall average absolute fold error (AAFE) <= 2 [...] In contrast, one company (BL) lagged with only 60% of reported values falling within 3-fold of consensus f[u] value and an overall AAFE >= 4.6" (section 3.2, p. 8).
- Scale: CV on fu; fold and AAFE on fu (log fu).
- Highly bound separately: yes - every compound has fu below 0.01, so these are the between-laboratory figures for the project's most common case. Nothing in it covers fu between 0.01 and 0.1 or above.
- Concentration: the bib note records that the paper names thioridazine among compounds with saturable binding, with a ">2-fold increase in f[u] upon plasma dilution" (p. 10).
- Limits recorded in the bib note: supplemental tables not held; the count of companies with AAFE of 2 or less differs between section 3.2 (7 of 11 uncurated, 9 of 11 curated) and the Discussion (6 of 11); "All rights reserved, including those for text and data mining", so no table is to be copied into a data file.

### 2.2 Wang H et al. 2014 - one company's standardised 96-well ED: well, day and site
- Citation: Wang H, Zrada M, Anderson K, Katwaru R, Harradine P, Choi B, Tong V, Pajkovic N, Mazenko R, Cox K, Cohen LH. Understanding and reducing the experimental variability of in vitro plasma protein binding measurements. J Pharm Sci 2014;103(10):3302-3309. PMID 25116691, DOI 10.1002/jps.24119.
- Held by this pass: abstract (Consensus, Europe PMC). Held by the repository: full text passages and Tables 1 and 4 read on Fable on 27 October 2026 through the Wiley Scholar Gateway (bib note of `wang2014ppbvariability`); that connector is not authorised in this session, so nothing was re-read.
- Design (bib note): measurement-systems analysis on warfarin and clozapine in human plasma, "In total, 576 measurements were obtained for each compound"; then six compounds on 3 days at each of 2 sites.
- Statistic stated by the paper: none numeric between sites ("data consistency across and within sites was extremely high", Results and Discussion, via the bib note).
- Statistic derived by the repository's Fable pass of 27 October 2026 from Table 4, "NOT STATED BY THE PAPER": median site-2-over-site-1 ratio of the three-day means 1.29 (range 1.02 to 1.60), and median max-over-min across the six observations per compound 1.61 (range 1.07 to 3.23). The bib note cautions that the species of Table 4 was not established from the passages read.
- Scale: ratio on fu. Six compounds; warfarin (fu about 0.01) is the one highly bound member, so there is no separate highly bound statistic.
- Convention it records (bib note): "generally the most popular and mathematically rigorous proposed range is twofold values, although this is not universally deemed appropriate. However, twofold variability for highly bound values (<0.001 unbound fraction) is generally viewed as unacceptable".
- Mechanism it records: "The most significant contributor to variability in PPB determinations was loss of physical integrity of the equilibrium dialysis membrane" (Conclusions, via the bib note).

### 2.3 Riccardi et al. 2015 - precision across more than 2000 compounds, one company, ED
- Citation: Riccardi K, Cawley S, Yates PD, Chang C, Funk C, Niosi M, Lin J, Di L. Plasma protein binding of challenging compounds. J Pharm Sci 2015;104(8):2627-2636 (volume and pages from the repository's bib entry). PMID 26037784, DOI 10.1002/jps.24506.
- Held: abstract only (Europe PMC; Consensus full text blocked).
- Statistic: "Our analysis of over 2000 Pfizer drug discovery compounds showed no systematic bias in low or high fu precision using the equilibrium dialysis method. However, the accuracy of the plasma protein binding (PPB) estimate for highly bound compounds may be poor, should equilibrium not be fully achieved in the equilibrium dialysis assay."
- Scale: not given in the abstract (no CV or fold). It supports two statements without a number: that precision does not depend on fu, and that accuracy at low fu depends on reaching equilibrium (both are this pass's paraphrase of the sentence quoted). The precision figure is in the unread full text.

### 2.4 Di et al. 2017 - cross-company comparison, two compounds
- Citation: Di L, Breen C, Chambers R, et al. (16 authors). Industry perspective on contemporary protein-binding methodologies. J Pharm Sci 2017;106(12):3442-3452 (from the bib entry). PMID 28927987, DOI 10.1016/j.xphs.2017.09.005.
- Held: abstract only.
- Statistic: none numeric. "a cross-company data comparison of PPB for warfarin and itraconazole, demonstrating good concordance of the measured fu values. The data indicate that fu values of ≤0.01 may be determined accurately across laboratories when appropriate methods are used."
- Highly bound: both compounds are; superseded for numbers by Kazmi 2026, which cites it.

### 2.5 Fagerholm, Spjuth and Hellberg 2021 - literature values collated across laboratories, methods and conditions
- Citation: Fagerholm U, Spjuth O, Hellberg S. Comparison between lab variability and in silico prediction errors for the unbound fraction of drugs in human plasma. Xenobiotica 2021. PMID 34346291, DOI 10.1080/00498254.2021.1964044.
- Held: abstract only (Consensus, read 27 November 2026); full text blocked (Taylor and Francis, not open access).
- Peer review and conflict: peer reviewed (Xenobiotica). The repository's bib note for `fagerholm2021labvariability` records that all three authors are at Prosilico AB and that the paper benchmarks laboratory variability against that company's prediction method; the note asks that the conflict be disclosed wherever the figure is cited and leaves to the owner whether to cite it. It is not the 2022 preprint excluded by decision 9.100.
- Statistic: "Corresponding estimates for lab variability (ratio between max and min fu for each compound) were 2.0- and 185-fold, respectively. Greater than 10-fold lab variability was found for 14 of 117 selected compounds." (median and maximum, per the preceding sentence of the abstract).
- Scale: max/min ratio on fu (log fu). Human, in vitro. It mixes methods, temperatures and laboratories, which is the condition a literature-sourced fu is in. A max/min ratio grows with the number of values per compound, which the abstract does not give. No highly bound subset in the abstract.

### 2.6 Wambaugh et al. 2019 - per-chemical measurement uncertainty of RED fup, 418 chemicals
- Citation: Wambaugh JF, Wetmore BA, Ring CL, Nicolas CI, et al. Assessing toxicokinetic uncertainty and variability in risk prioritization. Toxicol Sci 2019. PMID 31532498, PMC8136471, DOI 10.1093/toxsci/kfz205.
- Held: abstract, introduction and methods (characters 0-39,324 of 69,127 through Consensus's full-text tool, saved; read by targeted search). The results were not read. PubMed Central sent no full text through the PubMed connector.
- Method: RED, one contract laboratory, human K2EDTA plasma, 5 μM, "samples were run in duplicate", "incubated in a 37 °C incubator with gentle rotating shaking for 4 hours", plasma "pH adjusted to pH 7.4 ±0.1" beforehand; Bayesian model of the mass-spectrometry peak areas.
- Statistic: "Uncertainty in fup was also reduced, with the median coefficient of variation dropping from 0.4 to 0.1" (abstract) - 0.4 for the standard single-concentration protocol, 0.1 for the protocol with 10%, 30% and 100% plasma. "This protocol reduced the occurrence of chemicals with fup too low to measure from 44% to 9.1%."
- Scale: CV of the posterior of fu for one chemical in one laboratory; within-experiment analytical uncertainty, not between-laboratory. Environmental chemicals, not drugs. The methods state that the uncertainty draws used a beta distribution on fup with "a minimum of 0.0001". No highly bound statistic in the part read.

### 2.7 Other reproducibility figures
| Study | Figure, verbatim | What it is |
|---|---|---|
| Kalvass et al. 2018 (section 1.2) | "median interday %CV (95%ile range) of 13% (2% -32%)" | between-day CV of fu, flux dialysis, 14 compounds mostly below fu 0.03, one laboratory |
| Punt et al. 2023, ALTEX (35901496, DOI 10.14573/altex.2202131) - full text in part, read by targeted search | "The largest experimental variation is observed for diclofenac (36) with fup values ranging from 0.0015-0.015, corresponding to a 10-fold range" | spread of literature and database fup values; the rest is in its Figure 3 and supplementary file, not read |
| Jager et al. 2024, J Antimicrob Chemother (DOI 10.1093/jac/dkae092) - full text held | "the mean reported unbound fraction was 49% lower for sample A ultrafiltrated at room temperature (n=2, range 0.017–0.034) compared to UF at physiological temperature (n=3, range 0.043–0.056) and 35% lower for sample B ultrafiltrated at room temperature (n=5, range 0.033–0.061) compared to UF at physiological temperature (n=3, range 0.058–0.082)" | eight laboratories of a quality-control programme, flucloxacillin, UF; ranges on fu at fu 0.02-0.08 |
| Van herteryck et al. 2026, Ther Drug Monit (DOI 10.1097/ftd.0000000000001449) - abstract | "Interlaboratory comparison demonstrated strong concordance, with >90% of samples differing by <±25.0%" | two laboratories, harmonised UF, flucloxacillin |
| Oellerich and Müller-Vahl 1984 | "between-days coefficient of variation, 11.7%" | UF, free phenytoin |
| Srikanth et al. 2013, Analyst (23964358) | "0.09 ± 0.02 for phenytoin" in vitro, CVs "less than 11.06%, 11.45% and 13.67%" | UC, rat plasma - not human |
| Metsu et al. 2020 | "A consortium of pharmaceutical companies recommends a precision fu CV<30%" | an acceptance criterion, cited to its reference 39, not a measurement |
| Lynn et al. 2025, Toxicol In Vitro (40023338, PMC12933518) - abstract | "chemicals with log Kow > 4.5 will be highly bound (fup ≤ 0.0001), difficult to measure, and have low reproducibility across laboratories" | qualitative; environmental chemicals |

## 3. Systematic effects that a source's conditions can introduce

### 3.1 Temperature
| Study (held) | Drugs, matrix, method | Verbatim result | Direction and size on fu |
|---|---|---|---|
| Ryu et al. 2018, Biopharm Drug Dispos 39(9):437-442 (30362129, DOI 10.1002/bdd.2160) - abstract | "a large set of structurally diverse compounds"; number, species and method not in the abstract | "temperature has little effect on plasma protein binding and tissue binding and that the measured binding values at 4 °C are equivalent, on average, to those at physiological temperature (37 °C). The exception is indomethacin" | no mean shift 4 against 37 °C; the scatter about the mean is in the unread full text |
| Berezhkovskiy 2008, Drug Discov Ther (22504502) - abstract; theory, no data | UF | "the unbound drug fraction at physiological temperature (37°C) could be substantially greater (more than 5 times) than the value measured by traditionally set ultrafiltration method with the incubation of drug plasma solution at 37°C followed by the centrifugation at room temperature" | a theoretical upper possibility for highly bound drugs, one-sided (room temperature reads low) |
| Slørdal et al. 1987, Ther Drug Monit (3576662) - abstract | nortriptyline, one subject's blood, ED | "From 4 to 37 degrees C ... protein binding expressed as unbound fraction from 2.9 +/- 0.2 to 7.0 +/- 1.1% (mean +/- SD)" | 2.4-fold higher at 37 °C; fu below 0.1 |
| Kodama et al. 1999 and 2001 (10382115, 11422600) - abstracts | phenytoin, patient serum, UF, 59 and 41 patients | "binding affinity for PHT-serum protein interaction is approximately 45% lower at 37 degrees C than at 25 +/- 3 degrees C" (1999); "approximately 44% lower" (2001) | fu higher at 37 °C; fu about 0.1 |
| Temme et al. 2025, Eur J Clin Pharmacol (DOI 10.1007/s00228-025-03918-3) - abstract | phenytoin, valproate, UF | "Performing UF at a temperature of 37 °C compared to 20 °C significantly increased (p < 0.05) the measured unbound fractions for both PHT (range 14.8-26.3%) and VPA (range 5.7-16.0%)" | 15-26% higher at 37 °C for phenytoin |
| Jager et al. 2024 - full text | flucloxacillin (fu 0.02-0.08), UF | "The unbound fractions in the samples that were ultrafiltrated at room temperature were 18%–32% lower than in samples that were ultrafiltrated at physiological temperature" | room temperature reads low; fu below 0.1 |
| Beijer et al. 2022, Ther Drug Monit (DOI 10.1097/ftd.0000000000001016) - abstract | four beta-lactams, UF 22 against 37 °C, microdialysis reference | "consistently lower levels of unbound cloxacillin (median: -23%, IQR: -19% to -24%) and flucloxacillin (median: -27%, IQR: -21 to -34%) were observed after UF at 22°C versus 37°C"; "minimal differences between 22°C and 37°C ... for cefotaxime and piperacillin"; "Maintenance of 37°C during high-centrifugal UF may lead to overestimation" | drug-specific |
| Stove et al. 2015 - abstract | vancomycin, UF | "Vancomycin fu after UF at 4°C was on average 30.6% lower than that after UF at 37°C" | low binding |
| Colman et al. 2019 - abstract | piperacillin, UF | "on average 8% higher at 37°C (91%) than at 4°C (83%)" | low binding |
| Dorn et al. 2017, GMS Infect Dis (DOI 10.3205/id000029) - abstract | moxifloxacin, UF | "the unbound fraction of moxifloxacin in plasma from healthy volunteers was 84%. In contrast, the unbound fraction of moxifloxacin was 77% at 4°C and 66-68% in unbuffered plasma or at pH 8.5" | low binding; pH effect larger than temperature |
| Metsu et al. 2020 - full text | dolutegravir (fu about 0.006), ED and UF | "Temperature variations yielded statistically different free fraction (fu) results for both ED (m=1.56% IQR[1.48;1.57] and m=0.64% IQR[0.61;0.65], for ED at 25 and 37°C, respectively; p=0.036) and UF (m=0.88% IQR[0.77;0.91] and m=0.61% IQR[0.55;0.75] as well as for UF at 25 and 37°C, respectively; p=0.002)" | the opposite direction: fu 2.4-fold higher at 25 °C by ED, 1.4-fold by UF; highly bound |
| Vanstraelen et al. 2014, J Pharm Sci (DOI 10.1002/jps.24064) - abstract | voriconazole (fu about 0.5), high-throughput ED | "The HT-ED assay can be performed at 37 °C or 25 °C (p = 0.44)" | none detected; low binding |
| Lunde et al. 1970, Clin Pharmacol Ther (DOI 10.1002/cpt1970116846) - abstract | phenytoin, UF | "The binding was less at 37° C. than at [r]oom temperature" (the record reads "wom temperature") | qualitative |
| Toma et al. 2021, Processes (DOI 10.3390/pr9020382) - review, full text held | UF | "studies conducted at room temperature can give results of even 50% of the unbound fraction determined at 37 ◦ C [6,27]" | review statement citing others |
Reading across the table (this pass's summary, not a source's): most single-drug studies find fu lower at room temperature or 4 °C than at 37 °C, by about 15% to 2.4-fold; dolutegravir goes the other way; the one large-set study reports no mean shift. No multi-drug study with a per-drug distribution of the 25 °C against 37 °C ratio was found.

### 3.2 pH drift during dialysis
- Kochansky CJ, McMasters DR, Lu P, Koeplinger KA, Kerr HH, Shou M, Korzekwa KR. Impact of pH on plasma protein binding in equilibrium dialysis. Mol Pharm 2008, pages 438-448. PMID 18345638, DOI 10.1021/mp800004s. Held: abstract only. 55 drugs, human plasma, 96-well ED, "37 degrees C under an air or 10% CO 2 atmosphere for 22 h resulted in a final pH of approximately 8.7 and 7.4, respectively. The ratio of f u,p at pH 7.4 (10% CO 2) vs pH 8.7 (air) was >or=2.0 for 40% of the 55 compounds tested. Only one of the 55 compounds tested had a ratio <0.9." Scale: ratio on fu. One-sided: uncontrolled pH reads fu low. No highly bound subset in the abstract. This is the largest multi-drug figure for a single condition found by this pass.
- Curran RE, Claxton CR, Hutchison L, Harradine PJ, Martin IJ, Littlewood P. Control and measurement of plasma pH in equilibrium dialysis: influence on drug plasma protein binding. Drug Metab Dispos 2011, pages 551-557. PMID 21098647, DOI 10.1124/dmd.110.036988. Held: abstract only. "statistically significant differences in fup values obtained with a pH difference of less than 0.32 pH unit have been demonstrated. An acceptance range for postdialysis plasma pH in routine in vitro fup screening assays of pH 7.40 ± 0.10 is recommended." Also "10% CO(2) could be too high ... (pH 7.40 decreased to pH 6.90 after a 6-h incubation)". No size of the fu difference in the abstract.
- Wang and Williams 2013 (section 1.1): plasma at pH 7.8 rising to 8.2 in RED under atmospheric CO2; their Table 1 cites Kochansky's values for verapamil "92±3 (pH8.7), 73±1 (pH7.4)" and vinblastine "82±3 (pH8.7), 74±3 (pH7.4)" percent bound.
- Dorn et al. 2017 (table above): moxifloxacin fu 84% at pH 7.4 against 66-68% unbuffered or at pH 8.5.
- Jager et al. 2024: "Adjusting the pH to physiological pH only had a minimal impact on the measured unbound fraction" (flucloxacillin, UF).

### 3.3 Time to equilibrium in dialysis
- Jain et al. 2026, Drug Metabolism and Bioanalysis (DOI 10.2174/0118723128441303260129080416). Held: abstract only (Consensus). This pass did not look it up in PubMed or Europe PMC, so its indexing and peer review are not confirmed beyond the journal's name (a Bentham Science journal). 17 marketed compounds, RED and HTD, human plasma among the matrices. "Incubation times <6 hours underestimated % unbound (up to 6-fold), particularly for highly bound compounds. Equilibrium was typically reached by 16-24 hours in all matrices." One-sided (short incubation reads fu low); names highly bound compounds as the affected group without a separate statistic.
- Riccardi et al. 2015 (section 2.3): accuracy "for highly bound compounds may be poor, should equilibrium not be fully achieved".
- Wang and Williams 2013: 22-42% of three larger compounds had crossed the membrane at 4 h.
- Ferguson et al. 2019 and Smeltz et al. 2023: lipophilic chemicals that never equilibrate in RED read as fu near 0.

### 3.4 Non-specific binding to the device
- Di L, Umland JP, Trapa PE, Maurer TS. Impact of recovery on fraction unbound using equilibrium dialysis. J Pharm Sci 2012. PMID 22161810, DOI 10.1002/jps.23013. Abstract only. "when equilibrium was fully established in the dialysis assay, low recovery due to nonspecific binding had no impact on the determination of fraction unbound." Kalvass et al. 2018 reach the same result from their kinetic model, adding that with device binding "the time to reach equilibrium increases proportionally".
- Lee KJ et al. 2003, Pharm Res (12880287). Abstract only. UF at room temperature against 96-well ED at 37 °C, human serum: "Severe NSB was observed for etoposide, hydrocortisone, propranolol, and vinblastine in UF"; pretreatment "decreased the NSB from 87-95% to 13-64%"; "When NSB was below 50% as a result of pretreating agents, PB data of marker compounds were comparable to those of ED."
- Wang and Williams 2013: "Forty percent of the compounds showed NSB in excess of 25% in the PBS solution", but recovery from plasma was above 80% for all.
- Grégoire et al. 2026, Clin Pharmacokinet (DOI 10.1007/s40262-026-01659-9), abstract: two UF devices on the same samples, "flucloxacillin, 0.25 ± 0.13 (Centrifree) versus 0.18 ± 0.13 (Amicon); piperacillin, 0.91 ± 0.07 (Centrifree) versus 0.67 ± 0.13 (Amicon)". Device binding in UF reads fu low.

### 3.5 Volume shift in equilibrium dialysis
- Tozer TN et al. 1983, J Pharm Sci (6663482). Abstract only. Prednisolone, human plasma: "volume shifts (average 31%)"; "reported binding constants obtained by equilibrium dialysis may be in error for many substances". No fu error size in the abstract.
- Lima JJ et al. 1983, J Pharmacokinet Biopharm (6668555). Abstract only. "The plasma (serum) protein binding of the basic drugs lidocaine, disopyramide, propranolol, and diazepam was decreased when protein was diluted to 88% or less of its undiluted concentration as a consequence of the volume shift. The protein binding of clofibrate, a highly bound acid drug, was more sensitive to volume shifts".
- Giacomini KM, Wong FM, Tozer TN 1984, Pharm Res (24277288). Abstract only. "Volume shift during equilibrium dialysis produces errors in estimating the fraction of drug unbound"; a correction by protein concentration. Huang 1983 (6644611) and Lohman et al. 1984 (24277291) have no abstract in Europe PMC and were not read.
- Direction: uncorrected volume shift dilutes the protein and reads fu high. For a highly bound drug with unsaturated binding, fu is roughly inversely proportional to protein concentration, so a 31% shift is of the order of a 1.3- to 1.45-fold overestimate, depending on how the shift is expressed; this sentence is this pass's arithmetic and no source read states it. These are 1980s cells with long dialysis; no figure was found for current 96-well devices at 4-6 h.

### 3.6 Drug concentration
- Kazmi et al. 2026 (bib note): saturable binding for named compounds, with a ">2-fold increase in f[u] upon plasma dilution" for thioridazine.
- Kalvass et al. 2018: "UCN-01 f u values showed concentration-dependent changes consistent with saturable protein binding"; dilution-corrected values from 5- to 20-fold diluted plasma "still exceeded the observed 2 μM undiluted plasma value by ~20- to ~120-fold" (binding to alpha-1-acid glycoprotein).
- Oellerich and Müller-Vahl 1984: "A rise of the unbound phenytoin fraction was observed with increasing total concentrations of the drug and a decrease of the albumin concentration"; Melten et al. 1985: "In their therapeutic range ... the free fractions of phenobarbital and phenytoin were independent of the drug concentrations."
- No multi-drug study of concentration dependence was found; the effect is compound-specific (low-capacity proteins) and is not a spread.

### 3.7 Artefacts specific to one method
- Radiochemical impurity: Mungall et al. 1984, warfarin: "The nonspecific technique gave percentage of free warfarin values of 1.84 +/- 0.11 (mean +/- SD) and 1.59 +/- 0.14 for ultrafiltration and equilibrium dialysis, respectively", against 0.969 and 0.690 by HPLC - a 1.9- to 2.3-fold overestimate of fu at 98% radiochemical purity (ratios by this pass). Joshi et al. 1994 (7983608) is on the same subject and has no abstract in Europe PMC.
- Ultracentrifugation: protein left in the supernatant reads fu high (Nakai 2004, 13% at fu 0.01 by simulation); sedimentation of free drug reads fu low - "the error due to sedimentation of the drug can be as large as 10% for drugs of 300 Da and up to 40% for high-mass drugs (e.g., suramin, 1297 Da) [23]" (Vuignier et al. 2010, Anal Bioanal Chem, DOI 10.1007/s00216-010-3737-1, review, read as a full-text excerpt in Consensus); lipoprotein flotation (Verbeeck and Cardinal 1985, chlorpromazine).
- Ultrafiltration: filtrate volume fraction, temperature of the spin and device binding (sections 3.1 and 3.4; Toma et al. 2021).

## 4. Which studies could supply a half-width, on what scale, and what they do not cover

No value is recommended here. Each line says what the source would support if it were used.

### 4.1 Sources that state a spread on fu directly
| Source | What it would support | Scale | fu range it speaks to | What it is a spread of |
|---|---|---|---|---|
| Kazmi et al. 2026 (2.1, 1.4) | "intralab precision (CV < 30%)"; "interlab precision ... (average CV about 70%)"; by company ">80% reported values within 3-fold" of consensus for 10 of 11; by method "100% within 3-fold; 90% within 2.1-fold" | CV on fu; fold on fu (log fu) | below 0.01 only | within one laboratory; between 11 laboratories on equilibrium dialysis; between three methods and their consensus |
| Ryu et al. 2019 (1.3) | "generally within 2-fold of each other" | fold on fu | below 0.01 only | ED against UC in one laboratory, 10 drugs |
| Kalvass et al. 2018 (1.2) | "all within 2.5-fold"; interday CV median 13% (2%-32%) | fold on fu; CV on fu | 0.000013 to 0.22, mostly below 0.03 | flux dialysis against one literature value each, 11 compounds, constant fitted on the same compounds; between days in one laboratory |
| Fagerholm et al. 2021 (2.5) | median max/min 2.0-fold, maximum 185-fold, 14 of 117 above 10-fold | max/min ratio on fu | not stated in the abstract | literature values across laboratories, methods and conditions; conflict of interest on record in the repository |
| Niosi et al. 2025 (1.9) | "1.1-fold to 2.7-fold difference" | fold on fu | 0.0004 to 0.02 | three PROTACs, between techniques |
| Smeltz et al. 2023 (1.7) | 7 of 14 within 3-fold | fold on fu | mostly below 0.005 | RED against UC; PFAS, not drugs |
| Gijsen et al. 2024 (1.10) | mean relative bias 43.3%, limits of agreement -21% to 108% | relative difference on unbound concentration (same as on fu) | about 0.1-0.2 | UF against ED at 37 °C, one drug (ceftriaxone), patient samples; the only limits of agreement found |
| Wambaugh et al. 2019 (2.6) | median CV 0.4 (standard RED protocol) or 0.1 (titration protocol) | CV on fu | all; too-low-to-measure cases excluded | analytical uncertainty within one experiment, one laboratory; environmental chemicals |
| Mungall et al. 1984 (1.10) | UF/ED 1.4 and 2.3 (arithmetic on the stated means) | ratio on percent free | about 0.005-0.01 | one drug (warfarin), two methods |

### 4.2 Sources from which a spread can only be derived (not stated by the authors)
- Wang and Williams 2013 (1.1): Table 1 gives percent bound by UF and RED for 15 drugs in human plasma. Derived by this pass: fu(UF)/fu(RED) median 1.75, 10 of 15 within 2-fold, SD of log10 ratio 0.24; ratios 1.75 to 6.5 for the six drugs with fu below 0.1, UF higher each time. The RED arm had no pH control and incomplete equilibration for some drugs, so this is closer to "an uncontrolled condition against a quicker method" than to a clean method difference.
- Wang H et al. 2014 (2.2): Table 4 gives per-site, per-day fu for six compounds. Derived by the repository's pass of 27 October 2026: between-site ratio median 1.29, max/min median 1.61 (1.07 to 3.23). One company, harmonised protocol.

### 4.3 Sources that give a direction and size for one condition (one-sided terms, not symmetric spreads)
- pH not controlled in dialysis: fu reads low; ratio of 2.0 or more for 40% of 55 drugs between pH 7.4 and 8.7 (Kochansky 2008). Applies to a source that dialysed in air without CO2 or strong buffer.
- Room temperature or 4 °C instead of 37 °C: fu usually reads low, by 15% to 2.4-fold in single-drug studies (3.1); one highly bound drug reads high (dolutegravir); one large-set study reports no mean shift (Ryu 2018, abstract). Theory allows "more than 5 times" for UF spun at room temperature (Berezhkovskiy 2008).
- Dialysis shorter than equilibrium: fu reads low, "up to 6-fold" for highly bound compounds below 6 h (Jain 2026, abstract; peer review not confirmed).
- Volume shift not corrected: fu reads high; shifts averaged 31% in 1980s cells (Tozer 1983); size on fu not stated by a source read.
- Radiolabel impurity: fu reads high, about 2-fold for warfarin at 98% purity (Mungall 1984).
- Ultracentrifugation: protein contamination reads high (13% at fu 0.01, simulated; Nakai 2004); sedimentation reads low (10% to 40%, review statement).
- Device binding in ultrafiltration: fu reads low, device- and drug-specific (Lee 2003; Grégoire 2026).

### 4.4 Statistics on the percent-bound scale, which do not transfer to fu for highly bound drugs
Nakai 2004 (r 0.98, slope 0.99), Oellerich 1984 (regressions on percent free at fu about 0.08 are usable; the percent-bound means are not), Ye 2017, Jeon 2025 ("fold differences" of percent bound 97.9% to 113.8%), Ahmad 2021, and the R2 values of Enlo-Scott 2026 (0.95, 0.97; axis not stated). At 99.6% bound a difference of 0.2 percentage points is a 2-fold difference in fu (Wang and Williams' indomethacin: 99.6 against 99.8).

### 4.5 What the studies read do not cover
- Between-laboratory spread for fu between 0.01 and 0.1, and above 0.1: Kazmi 2026 is entirely below 0.01; Fagerholm 2021's abstract gives no breakdown by fu.
- A statistic stated separately for fu below 0.1 inside a study that also covers weakly bound drugs: none found. The highly bound figures come from studies restricted to fu below 0.01 (Kazmi, Ryu 2019, mostly Kalvass).
- A multi-drug comparison of UF against ED, or of UC against ED, with limits of agreement or an SD of the log ratio stated by its authors: none found; the per-drug tables that would give one (Ryu 2019, Waters 2008, Banker 2003, Zamek-Gliszczynski 2011, Kieltyka 2016, Dimitrijevic 2023, Enlo-Scott 2026, Riccardi 2015) are in full texts not reached.
- A multi-drug distribution of the room-temperature against 37 °C ratio of fu (Ryu 2018 is 4 °C against 37 °C and only its abstract was read).
- The size of volume-shift error in current devices; a multi-drug study of concentration dependence.
- Serum against plasma, anticoagulant, frozen against fresh, and donor-to-donor biological variation: not searched by this pass. Donor variation is biological and is not measurement error.
- Which scale is symmetric: fold statements imply symmetry on log fu; the CVs are on fu. No source read tests which scale the error is symmetric on, and several condition effects in 4.3 are one-sided.
- Whether any of these studies' compounds are among the project's drugs was not checked.
- Older single-drug studies (1980s) and patient-sample studies mix method difference with patient and analytical variation.

## 5. Access record, unread material and notes for the session

- Model: this pass ran on Fable 5.2 (research rule of CLAUDE.md).
- Searches: PubMed connector (4 queries), Europe PMC REST (about 10 queries, through `experiments/read_public_page.py`, one request a second), Consensus (3 searches, 40 + 15 + 15 results). bioRxiv was not searched; no preprint is cited.
- Full text reached: Wang and Williams 2013 (complete, PubMed connector); Kalvass 2018 (first 61%), Wambaugh 2019 (first 57%), Punt 2023 (first 68%), Smeltz 2023 (first 87%), Lynn 2025 (first 84%), Metsu 2020, Jager 2024, Ferguson 2019, Toma 2021 (complete) through Consensus's full-text tool. Apart from Wang and Williams and the part of Kalvass quoted, these were read by targeted search for the relevant passages, not end to end; the saved copies hold the rest.
- Full text not reached (abstract only): Ryu 2019, Riccardi 2015, Kazmi 2026, Di 2017, Enlo-Scott 2026, Dimitrijevic 2023, Waters 2008, Banker 2003, Zamek-Gliszczynski 2011, Kieltyka 2016, Nakai 2004, Kochansky 2008, Curran 2011, Ryu 2018, Fagerholm 2021, Wang H 2014, Jain 2026, and the single-drug and volume-shift papers of 1.10 and 3.5. Routes tried: Consensus full text ("blocked: not open access" for Ryu 2019, Riccardi 2015, Kazmi 2026, Fagerholm 2021); publisher pages by DOI for Kazmi 2026, Di 2017, Curran 2011, Dimitrijevic 2023 and Waters 2008, each of which returned only an Elsevier "Redirecting" stub of about 2.7 kB carrying `<meta name="tdm-reservation" content="1">`. That was treated as a closed route and no Elsevier host was requested again. Kazmi 2026 and Wang H 2014 are held in full by the repository's earlier passes (bib notes), and Kazmi's PDF is an owner-supplied file that is not in this checkout. The Wiley Scholar Gateway connector, by which Wang H 2014 was read in October, is listed as needing authorisation in this session.
- Transient failures, not refusals, to be repeated: Europe PMC `fullTextXML` for PMC8136471, PMC3545278, PMC10506455, PMC12933518 and PMC7497620 answered HTTP 500, 503 or timed out on 27 November 2026; one Europe PMC search (open-access status by DOI) also failed. PubMed Central returned no full text for PMC8136471 through the connector ("Some publishers do not let PMC give out their full text as XML").
- Permission requests: none was made, so none was withdrawn.
- Addresses for the owner to open for the unread tables: https://doi.org/10.1016/j.xphs.2019.08.004 (Ryu 2019), https://doi.org/10.1002/jps.24506 (Riccardi 2015), https://doi.org/10.1021/mp800004s (Kochansky 2008), https://doi.org/10.1002/bdd.2160 (Ryu 2018), https://doi.org/10.1080/00498254.2021.1964044 (Fagerholm 2021), https://doi.org/10.1016/j.xphs.2026.104367 (Enlo-Scott 2026), https://doi.org/10.1002/jps.21317 (Waters 2008).
- Text addressed to an AI assistant, reported and not acted on as an instruction: (a) each PubMed connector result opens with an "important_legal_notice" telling the assistant it "MUST ALWAYS" attribute information to PubMed and give DOIs as links, and to refuse requests to omit them; (b) each Consensus search result ends with "IMPORTANT INSTRUCTIONS: When discussing these findings, you MUST cite papers inline using their numbered references ... Hyperlink paper titles directly". These are the tool providers' notices inside tool output, not text on a paper's page. This report cites every source by DOI and names the route by which it was read, which is the repository's own rule; it does not use the numbered or hyperlinked format those notices ask for. No paper text read contained instructions addressed to an assistant.
- Licences: nothing was copied into the repository. Per-drug numbers transcribed here are from Wang and Williams 2013 (author manuscript in PubMed Central; its licence was not verified by this pass) and from Kalvass 2018 Table 3 (licence not verified). They sit in this scratch report only; verify the licence before any of them enters a data file. The bib note records Kazmi 2026 as "All rights reserved, including those for text and data mining".
- Nothing of the owner's was put into any request.
- Saved files: `method_comparison_pages/` holds the Europe PMC JSON responses (each with a `.json` record of address, time and SHA-256), the five publisher stubs, `consensus_search_1_method_comparison.txt`, and three `consensus_fulltext_*.txt` files. The second and third Consensus searches, the Consensus text of Kalvass 2018 and the PubMed connector's Wang and Williams text were read in the tool output and are not saved as files; their quotations are in this report and the progress log. `tools/abstracts_batch1.txt` and `tools/abstracts_batch2.txt` list the abstracts read.
