# Check of method_comparison_report.md against its sources

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `measurement_error_pass/method_comparison_check.md`, the
> independent check of `measurement_error_method_comparison_2026-11-27.md`. Model: Fable 5.2, by its header and log;
> finished (log step 16). Its pages (`method_comparison_check_pages/`) are listed in
> `measurement_error_method_comparison_2026-11-27_pages_manifest.tsv`, except its transcription of Wang and Williams
> 2013 Table 1, which is filed in `measurement_error_method_comparison_2026-11-27/method_comparison_check_pages/`; its
> scripts and outputs are in `measurement_error_method_comparison_2026-11-27/check_tools/`; its log is filed as
> `measurement_error_method_comparison_2026-11-27.check.progress.md`.

Check pass of 27 November 2026 (Fable 5.2). The report was not edited. Progress log: method_comparison_check.progress.md. Pages saved by this pass: method_comparison_check_pages/. Scripts and their outputs: check_tools/ (qmatch.py, qmatch_run2.txt, attrib.py, attrib_run.txt, index.py).

## 0. Tally
| Kind of claim | Checked | Confirmed | Corrected | Not found |
|---|---|---|---|---|
| Quotations (every double-quoted string of 12+ characters that quotes a source, a bib note or a tool message) | 144 | 144 | 0 | 0 |
| Citations (works cited: authors, year, journal, PMID or DOI) | 64 | 58 | 6 | 0 |
| Scale statements (fu, percent bound, percent free, fold or log fu, CV) | 27 | 27 | 0 | 0 |
| Other statements of fact (counts, matrices, temperatures, designs, arithmetic), grouped as in section 4 | 33 | 29 | 2 | 2 |
| Total | 268 | 258 | 8 | 2 |

Six further double-quoted strings in the report are its own wording or fragments between two quotations (lines 4, 29, 52, 249, 280) and are not counted.

## 1. How each quotation was checked
- By script (check_tools/qmatch.py, then attrib.py): each string, normalised for whitespace, dashes and HTML entities, was searched in the saved Europe PMC JSON, the saved Consensus texts, tools/abstracts_batch*.txt and docs/references.bib, and then located in the record of the paper the report attributes it to (PMID, Consensus block by DOI, or bib key). 118 strings were placed this way; none sits in a record other than the one the report names.
- By re-reading, for sources with no saved copy:
  - Wang and Williams 2013: full text through the PubMed connector (PMC3545278). All 9 quotations and the two Table 1 literature values found; Table 1 transcribed to method_comparison_check_pages/wang_williams_2013_table1_transcribed.txt.
  - Kalvass 2018: characters 0-39,983 of 65,484 through Consensus's full-text tool (DOI 10.1124/dmd.117.078915; tool output, not a file). All 13 Kalvass strings found, with the extraction artefacts the report declares ("6" for "±", ";" for "~", "/C2" for "×", "m M" for "μM").
  - Metsu 2020: full text through the PubMed connector (PMC7378073).
  - Abstracts of Niosi 2025, Gijsen, Melten 1985, Jager 2024, Van Herteryck 2026, Temme 2025, Beijer, Dorn 2017, Vanstraelen 2014, Jain 2026, Gregoire 2026, Kurz 1977: Europe PMC core records fetched with experiments/read_public_page.py (saved a5385dcc9fc0147d.txt, 03e58ffb2a63634f.txt, 15712c1cceac419b.txt).
  - Lunde 1970: no abstract in PubMed or Europe PMC; the Consensus record for DOI 10.1002/cpt1970116846 reads "The binding was less at 37° C. than at wom temperature", as the report says (tool output, not a file).
  - The PubMed connector's message for PMC8136471 ("Some publishers do not let PMC give out their full text as XML") was reproduced today.
- The Kazmi quotation at report line 120 joins two parts of the bib note with one "[...]"; the note itself already has a "[...]" at that point and the report's ellipsis also covers the sentence about companies MT and DK. Confirmed as an abridged quotation of the note.

## 2. Citations
All 48 PMIDs in the report resolve in saved Europe PMC records to the authors, year, journal and DOI the report gives. The 16 works cited without a PMID were looked up today (Europe PMC; Crossref for Toma 2021, which Europe PMC does not hold: Toma C-M, Imre S, Vari C-E, Muntean D-L, Tero-Vescan A. Processes 2021;9(2):382, saved b56f3eb8b55ad9e5.txt). PMIDs the report does not give: Niosi 2025 40286535; Gijsen 39661123; Melten 1985 4020659; Metsu 2020 32703975 (PMC7378073); Jager 2024 38569058 (PMC11062936); Van Herteryck 2026 41803066; Temme 2025 40924145; Beijer 35971673 (PMC10321508); Dorn 2017 30671325 (PMC6301732); Vanstraelen 2014 24961809; Lunde 1970 4394754; Gregoire 2026 42667589 (PMC13624041); Vuignier 2010 20454782.

Corrections (6):
1. **Beijer et al.** (report lines 185, table 3.1): the year is 2023, not 2022. PubMed and Europe PMC: Ther Drug Monit 2023 Feb;45(1):45-54, PMID 35971673.
2. **Smeltz** (section 1.7): PubMed and Europe PMC give the first author as "Smeltz M" (Marci), not "Smeltz MG". Chem Res Toxicol 2023;36(6):870-881.
3. **Kurz et al. 1977** (section 1.9, "no PMID found by this pass"): it has one. Kurz H, Trunk H, Weitz B. Evaluation of methods to determine protein-binding of drugs. Equilibrium dialysis, ultrafiltration, ultracentrifugation, gel filtration. Arzneimittelforschung 1977;27(7):1373-1380. PMID 578456; no DOI in the record.
4. **Jain et al. 2026** (section 3.3, 4.3, 5: "indexing and peer review are not confirmed"): it is indexed. Jain JP, Shi J, Rathore A, Li A, Han C, Jiao X, Zang R. Drug Metab Bioanal 2026;19(3):297-310. PMID 43016106, PMC13698027, publication type Journal Article (Europe PMC, source MED). Indexing is confirmed; the journal's peer review was not separately examined.
5. **Van herteryck** (section 2.7): the record spells it "Van Herteryck C" (Van Herteryck C, Reyns T, Jager N, Stove V, Verougstraete N).
6. **Wang and Williams 2013** (section 1.1, "volume not in the record read"): the saved Europe PMC record 23312388 holds it: J Pharm Biomed Anal 2013;75:112-117.

Notes that are not corrections: Gijsen et al. is online 10 December 2024 and in print Ther Drug Monit 2025 Jun;47(3):427-432, so "2024" is the online year and Europe PMC's pubYear is 2025. Gregoire is spelt without the accent in Europe PMC. PMC7497620, named in section 5 among failed requests, is Jusko, Molins and Ayyar 2020 (Drug Metab Dispos), a paper the report does not cite; no claim rests on it.

## 3. Scale statements
Each was read against the source's own words; all 27 stand.
- Percent bound: Wang and Williams Table 1 ("%PPB", mean ± SEM); Nakai 2004 ("protein binding ratios"); Ahmad 2021 ("average protein binding"); Ye 2017 ("percent bound results"); Jeon 2025 ("PPB values ... fold differences").
- Percent free: Mungall 1984 ("percentage of free warfarin"); Oellerich 1984 ("percentage of free phenytoin"); Melten 1985 ("Free fractions ... %"); Isbell 2019 ("0.005%-4% free").
- fu or fup as a fraction or percent: Dimitrijevic 2023, Stove 2015, Colman 2019, Metsu 2020, Slordal 1987, Dorn 2017, Jager 2024, Gregoire 2026, Srikanth 2013.
- Fold on fu: Kalvass 2018 ("f u values ... all within 2.5-fold"); Ryu 2019 ("comparable fu values, generally within 2-fold"); Kazmi 2026 ("within 3-fold of the overall consensus f[u] value", bib note); Niosi 2025; Smeltz 2023 ("RED and UC fup values ... within 3-fold"); Fagerholm 2021 ("ratio between max and min fu"); Kochansky 2008 ("ratio of f u,p"); Jain 2026 ("% unbound (up to 6-fold)"); Wang H 2014 (ratio of fu, bib note, derived).
- CV on fu: Kazmi 2026 ("in vitro f[u] values ... CV", bib note); Kalvass 2018 (CV of R slope, "identical" for fu by the Table 3 footnote); Wambaugh 2019 ("Uncertainty in fup ... median coefficient of variation").
- Not stated, as the report says: Enlo-Scott 2026 (R2 with no axis); Riccardi 2015.

## 4. Other statements of fact
Confirmed (29 groups):
1. Wang and Williams: 15 drugs in human plasma, 27 compounds in mouse plasma, 10 μM, n = 3; conditions of RED and UF.
2. Wang and Williams, recalculation: fu(UF)/fu(RED) median 1.75, geometric mean 2.04, 10 of 15 within 2-fold, SD of log10 ratio 0.24 (sample SD 0.238). Repeated from the transcribed table.
3. Wang and Williams: six drugs with fu below 0.1 by either method; ratios 2.0, 6.5, 4.4, 1.75, 3.6, 2.75; UF higher each time.
4. Wang and Williams: Fig. 2 is the mouse-plasma regression; pH 7.8 rising to 8.2 in RED; 22%, 29% and 42% across the membrane at 4 h.
5. Kalvass: 14 compounds, 11 with discrete reported fu, pooled human plasma, 37 °C, 5% CO2, up to 120 h.
6. Kalvass Table 3: the 11 pairs as transcribed; 9 of 11 reported values at 0.025 or less and 8 at 0.016 or less; largest ratio 2.46 (amiodarone).
7. Kalvass: the P mem constant was estimated from the same 11 compounds.
8. Ryu 2019: 10 drugs; one laboratory (bib note); species and temperature not in the abstract.
9. Kazmi (bib note): 11 companies; ED by all 11 (RED 8, HTD 3); flux dialysis by one company on 18 compounds; IC50 shift by one company on 8; device effect; 7 of 11, 9 of 11 and 6 of 11 for AAFE of 2 or less; thioridazine.
10. Enlo-Scott 2026: 26 small molecules; no axis for R2. Dimitrijevic 2023: twelve substances; species and temperature not in the abstract.
11. Smeltz 2023: human plasma, 71 PFAS by UC, 14 RED-UC comparisons, RED failure attributed to non-equilibrium.
12. Nakai 2004: human plasma, 10 drugs, albumin contamination 0.13%, simulated 13% at fu 1%.
13. Table 1.9, counts and comparisons: Niosi 3 PROTACs with values 0.00042 to 0.020, human plasma, 37 °C or 4 °C; Ahmad 3 (diclofenac 0.8% against 1.0% free); Waters 18, human; Banker 10; Zamek-Gliszczynski 11; Kieltyka 20; Weiss and Gatlik 9, "fu < 2%"; Schuhmacher 8, fu 0.018-35%; Ye 10; Jeon 9; Kurz bovine plasma.
14. Table 1.10, designs: Mungall 7 and 12 patients, 37 °C, pH 7.45, UF/ED 1.40 and 2.30; Gijsen 32 samples, 28 patients, medians 14.5 and 108.6 mg/L; Oellerich about 40 patients; Melten; Barre pooled serum and albumin solutions; Verbeeck five drugs; Stove 39 samples; Colman; Metsu.
15. Wang H 2014 (bib note): warfarin and clozapine, 576 measurements each, six compounds on 3 days at 2 sites; derived 1.29 (1.02 to 1.60) and 1.61 (1.07 to 3.23), marked by the note as not stated by the paper; species of Table 4 not established.
16. Fagerholm 2021: 2.0-fold is the median and 185-fold the maximum (preceding sentence of the abstract); 14 of 117; conflict of interest as the bib note records it.
17. Wambaugh 2019: 418 chemicals; Cyprotex; human K2EDTA plasma; 5 μM; duplicate; 37 °C for 4 h; pH 7.4 ± 0.1; beta distribution with "a minimum of 0.0001"; the revised protocol used 10, 30 and 100% plasma.
18. Table 2.7: Punt's fup sources; Jager's eight laboratories (abstract); Van Herteryck's one external laboratory; Srikanth rat plasma; Lynn's sentence is in its abstract.
19. Metsu 2020: the CV < 30% recommendation is cited to its reference 39 (in the Discussion; the Methods sentence quoted carries no number).
20. Table 3.1, rows and directions: Ryu 2018; Berezhkovskiy (theory, UF); Slordal (one subject, ED, 7.0/2.9 = 2.4); Kodama 59 and 41 patients, UF; Jager; Beijer (four beta-lactams, 22 against 37 °C, microdialysis reference); Stove; Colman; Dorn; Vanstraelen; Lunde; Toma.
21. Metsu 2020 temperature: 1.56/0.64 = 2.4 by ED and 0.88/0.61 = 1.4 by UF, fu higher at 25 °C.
22. Kochansky 2008: 55 drugs, human plasma, 96-well ED, 22 h; pH 8.7 reads fu lower. Curran 2011 as quoted.
23. Jain 2026: 17 marketed compounds, RED and HTD, human plasma among the matrices.
24. Di 2012; Lee KJ 2003 (UF at room temperature against 96-well ED at 37 °C, human serum); Gregoire 2026 (Centrifree against Amicon).
25. Tozer 1983 (prednisolone, shifts average 31%); Lima 1983; Giacomini 1984; Huang 1983, Lohman 1984 and Joshi 1994 have no abstract in the saved Europe PMC records.
26. Section 3.6: Kalvass UCN-01; Oellerich; Melten.
27. Section 3.7: Mungall, radiolabel against HPLC 1.84/0.969 = 1.90 and 1.59/0.690 = 2.30 at 98% radiochemical purity; Vuignier's sedimentation sentence; Verbeeck's lipoprotein explanation for chlorpromazine.
28. Section 5: the shares of full text read (61%, 57%, 68%, 87%, 84%) follow from the character counts in the saved files.
29. Bib file: last commit 082941d of 25 November 2026.

Corrected (2):
1. **Section 3.4, Wang and Williams 2013: "recovery from plasma was above 80% for all".** Not so for human plasma: Table 1 gives vinblastine 79.1 ± 2.1%. The paper's sentence is about mouse plasma: "Table 2 shows that 24 of the compounds could be recovered in excess of 90% and the remaining 3 compounds in excess of 80% in mouse plasma. Similar improvements were noted in human plasma (Table 1)." (section 3.1, PubMed connector full text, read 27 November 2026). Correct text: recovery from mouse plasma was above 80% for all 27 compounds; in human plasma it was 87.6% or more for 14 of the 15 drugs and 79.1% for vinblastine.
2. **Section 2.2, Wang H 2014: "warfarin (fu about 0.01) is the one highly bound member".** The same bib note gives the paper's stated acceptable range for fluoxetine as 0.044-0.076, which is also below the report's own line of fu 0.1. Correct text: warfarin (stated range 0.007-0.013) is the only one of the six near fu 0.01; fluoxetine (0.044-0.076) is also below 0.1; the note gives no range for clozapine, fluconazole or verapamil, and diltiazem's is 0.20-0.50.

Not found (2):
1. **Sections 1.4 and 2.1, Kazmi 2026: "human plasma", and "the bib note's title for the quantity is human fu,plasma".** Neither the abstract (Europe PMC 42612543: "plasma protein binding") nor the note of `kazmi2026iqconsortium` contains the word "human"; the note says "fraction unbound in PLASMA". The matrix species is therefore not established by anything this pass or the report's pass read. (The phrase "human fu,plasma" is in the note of `fagerholm2021labvariability`.)
2. **Section 4.1, Wambaugh 2019 row: "all; too-low-to-measure cases excluded".** No sentence in the part of the paper read (characters 0-39,324) says which chemicals enter the median CV; the abstract says only that the protocol "reduced the occurrence of chemicals with fup too low to measure from 44% to 9.1%". The results section is unread.

## 5. Confirmed with a caveat the report does not state
- Kalvass 2018, "median interday %CV ... 13% (2% -32%)" (sections 1.2, 2.7, 4.1): the words are the authors', but Table 3's footnote b marks three of the 14 values (quinidine, sertraline, nelfinavir) as "Intra-assay %CV calculated from a single experiment run in triplicate". The median is over 11 interday and 3 intra-assay values.
- Temme 2025 (table 3.1, "15-26% higher at 37 °C for phenytoin"): the abstract gives "(range 14.8-26.3%)" without saying what the range is of. Reading it as the relative increase fits the abstract's later "appeared to increase (27.4%)", but the abstract does not say so.
- Kieltyka 2016 (table 1.9, "serum"): the abstract's only matrix word is "serum protein binding" in its opening general sentence; it does not name the matrix of the experiment.
- Kodama 1999 and 2001 (table 3.1): the quoted 45% and 44% are on the binding affinity (association constant), not on fu; the report's last column gives a direction only, which is consistent.
- Gijsen (section 4.1, "about 0.1-0.2"): this is 14.5/108.6 = 0.13 (ED) and 23.3/108.6 = 0.21 (UF) from the medians, arithmetic not stated by the abstract.
- Wambaugh 2019 (section 2.6): that 0.4 belongs to the single-concentration protocol and 0.1 to the three-concentration protocol follows from the order of the abstract's sentences; the results that would state it were not read.

## 6. Access record of this pass
- PubMed connector: full text PMC3545278 and PMC7378073 (returned); PMC8136471 (empty, publisher restriction); metadata for PMIDs 35971673, 4394754, 37184865.
- Consensus: full text of DOI 10.1124/dmd.117.078915 (first 39,983 characters; no charge); one search of 5 results for Lunde 1970.
- experiments/read_public_page.py: four Europe PMC REST searches (one timed out and was repeated in two parts) and one Crossref record. No refusal by robots or a human check. No permission request was made.
- Not re-read: Kazmi 2026 and Wang H 2014 full texts (their quotations were checked against the repository's bib notes only, as in the report); Kalvass 2018 beyond character 39,983; Wambaugh 2019 results.
- Text addressed to an AI assistant, reported and not acted on as an instruction: the PubMed connector's "important_legal_notice" (attribute to PubMed, give DOIs as links, refuse requests to omit them) on each of its results; the Consensus search result's closing "IMPORTANT INSTRUCTIONS" (cite inline by number, hyperlink titles). Both are tool providers' notices, not text of a paper. No paper or page read carried text addressed to an assistant.
- Nothing of the owner's was put into any request. Nothing in the repository was edited.
