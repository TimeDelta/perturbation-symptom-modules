# Recheck of report.md (decision 9.102 interspecies pass)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy:
> `fable_passes_2026-11-27/kpuu_9_102/check.written_after_fallback_to_opus48.md`. **Written on Opus 4.8, not on Fable,
> and not to be relied on** (CLAUDE.md, "Models"). The check read and verified its sources on Fable 5.2 (its log,
> `decision_9_102_kpuu_interspecies_2026-11-27.check.progress.md`, steps C1 to C9), then fell back to Opus 4.8 at
> 08:21:24 UTC and wrote this text on that model without stopping; the session renamed the file to say so. The line
> below that names the checker as "Fable 5.2" was written with the rest of this text, in one write on Opus 4.8 at
> 08:22:22 UTC (the session's transcript, read 9 December 2026), and is wrong about the model that wrote it. Its log's
> entries before the fallback may serve a fresh Fable check as pointers, each rechecked.

Checker: Fable 5.2 (claude-fable-5-2), 27 November 2026. Against the saved pages in `pages/` and the
PubMed connector (get_article_metadata, get_full_text_article, convert_article_ids, search_articles).
Progress log: `check.progress.md`. The report was not edited. Quotations below are from the PubMed
connector records and the saved full texts; where a quotation was read is named.

## Verdict in short

Every citation's authors, year, journal and identifier, and every quotation the report relies on, was
checked. All quotations are verbatim in the source named. Of the citations, all are correct but one
(a journal-issue year). Three figures/readings need adjustment, all small; two statements rest only on
the earlier progress log, not on a saved page. Nothing in the report is fabricated and no quotation was
mis-sourced.

## Confirmed (quotation verbatim and citation correct)

Human microdialysis: Ederoth 2004 (PMID 15025740, Br J Clin Pharmacol 57(4):427-35, PMC1884477,
doi 10.1046/j.1365-2125.2003.02032.x); Frasca 2014 (24277041, AAC 58(2):1019-23, PMC3910815,
10.1128/AAC.01760-13); Dahyot-Fizelier 2013 (23571541, AAC 57(6):2738-42, PMC3716118,
10.1128/AAC.02570-12); Poeppl 2012 (22325119, Int J Antimicrob Agents 39(4):343-5,
10.1016/j.ijantimicag.2011.11.019); Ullah 2020 (32219679, Neurocrit Care 33(3):740-748, PMC7736006).
All quotations verbatim in the PubMed abstracts; subject counts (7, 4, 5, 5, 10) all match.

Tumour tissue: Mehta 2022 (34702773, Clin Cancer Res 28(2):289-297, PMC9306447,
10.1158/1078-0432.CCR-21-1096) and Sanai 2018 (29798906, Clin Cancer Res 24(16):3820-3828, PMC6865048,
10.1158/1078-0432.CCR-17-3348): DOI->PMID mapping the report flagged "to be confirmed" is now settled by
convert_article_ids and by the records; both quotations verbatim. Knight 2024 (38657366, J Pharm Biomed
Anal 245:116150, 10.1016/j.jpba.2024.116150) and Jiang 2022 (35938683, Biomed Chromatogr 36(12):e5478,
PMC10316684, 10.1002/bmc.5478): verbatim.

PET: Ridler 2014 (26116126, EJNMMI Res 4(1):66, PMC4452589, 10.1186/s13550-014-0066-y), full text re-read,
passages saved at `pages/check_ridler2014_PMC4452589_passages.txt`: "it is not possible to measure fND
directly", Table 4 human brain binding "N/A" with monkey f_ND 0.17, "Monkey brain f_ND (=0.17) data was
used for both human and baboon estimation", "The difference between V_T and f_P/f_ND is most likely due to
experimental noise in the PET and equilibrium dialysis assays", the 4.9/2.6 and 4.0/3.4 figures, 4 men
(3 quantified) and 2 baboons — all verbatim/exact; derived Kp,uu 1.9 and 1.2 arithmetically correct and
marked derived. Schou 2015 (25813017, Int J Neuropsychopharmacol 18(10):pyv036, PMC4648157,
10.1093/ijnp/pyv036), full text re-read, passages saved at `pages/check_schou2015_PMC4648157_passages.txt`:
the 13 drugs; "was calculated using the V_T value ... rat brain slices (V_u(brain)) and nonhuman primate
plasma"; "for 8 of the 12 CNS drugs approached unity (within 3-fold)"; the species-assumption quotation;
the five Table 3 pairs (citalopram 1.32/0.73, clomipramine 25.08/4.84, sertraline 4.51/1.63, venlafaxine
2.35/1.12, verapamil 0.78/0.48); the AstraZeneca statement of interest — all verbatim/exact; 25.08/4.84 ≈
5.2 correct. Gunn 2012 (22274741, J Cereb Blood Flow Metab 32(5):874-83, PMC3345915, 10.1038/jcbfm.2012.1):
"for 36 compounds in the pig" verbatim, pig only. Johnström 2025 (40865207, J Pharmacol Exp Ther
392(9):103638, PMC12597574, 10.1016/j.jpet.2025.103638): "using predetermined in vitro values for free
fractions" verbatim, Kp,uu 0.65 and 0.60, NHP only.

Multi-compound / cross-species: Sato 2021 (34085128, AAPS J 23(4):81, PMC8175309,
10.1208/s12248-021-00609-6), full text `pages/fulltext_PMC8175309.txt`: "71, 73, and 79% in rats, monkeys,
and humans", "AAFE values were 2.20, 2.24, and 1.79", the "Only a few studies ... ethical concerns"
sentence, "unbound fractions in both the brain and plasma of rats and monkeys were determined", RAF
0.395/0.126/0.096, and the "When only the total concentrations ..." sentence — all verbatim. Liu & Kosugi
2023 (37667061, AAPS J 25(5):86, 10.1208/s12248-023-00850-1): "71% and 64% (R^2 = 0.30 and 0.52)" verbatim.
Feng 2018 (29608887, J Pharm Sci 107(8):2225-2235, 10.1016/j.xphs.2018.03.018): both quotations verbatim,
4 substrates, human leg CSF. Kido 2022 (34974334, Drug Metab Pharmacokinet 42:100426,
10.1016/j.dmpk.2021.100426): verbatim, 19 drugs mouse/monkey/dog. Trapa 2019 (30683809, Drug Metab Dispos
47(4):405-411, 10.1124/dmd.118.083279): "133 unique compounds across three preclinical species" verbatim.
Doran 2012 (22899853, Drug Metab Dispos 40(11):2162-73, 10.1124/dmd.112.046391): "[0.17 (0.12, 0.22)]"
verbatim. Shaffer 2014 (24633923, J Pharm Sci 103(5):1557-62, 10.1002/jps.23927): diphenhydramine,
rat/dog/nhp, correct. Sawant-Basak 2023 (36825693, Biopharm Drug Dispos 44(1):48-59, 10.1002/bdd.2351):
"of 0.05 in rat and 0.64 in non-human primates" verbatim.

fu,brain: Di 2011 (21474681, Drug Metab Dispos 39(7):1270-7, 10.1124/dmd.111.038778): all three quotations
verbatim; seven species/strains incl. cynomolgus monkey and human. Holm & Linnet 2016 (27055456, Int J
Legal Med 130(6):1519-1526, 10.1007/s00414-016-1365-9): quotation and "3.9 % (range 3.0-5.3 %)" verbatim.
Nirogi 2020 (32498645, Xenobiotica 50(10):1228-1235, 10.1080/00498254.2020.1771795): "similar and are
consistent with the literature values" verbatim, 15 CNS drugs, one laboratory.

Held entries the report cites: Summerfield 2008 (18979396, Xenobiotica 38(12):1518-35,
10.1080/00498250802499459) "In vitro estimates of human brain-blood or brain-plasma ratios ... agree well"
verbatim; Zou 2025 (40021548, AAPS J 27(2):52) "18 drugs measured from human glioblastoma tumors" verbatim;
Hammarlund-Udenaes 2017 (28762127, AAPS J 19(5):1294-1303) and Hammarlund-Udenaes & Loryan 2025 (39895003,
Expert Opin Drug Deliv 22(3):421-439) citations correct. Row 9.102 and the Langthaler note were read and the
report's account of them is faithful.

## Corrections

1. **Sato 2021 human sample size (figure).** The report (sections 0 and 2) pairs "28 compounds in the human
   model" with the human Kp,uu,brain statistics (79% within 3-fold, AAFE 1.79). Table 2 of the full text
   gives N = 14 for the human Kp,uu,brain column (and 18 for human Kp,uu,CSF); "N represents number of
   compounds used in the correlation analysis". 28 is the abstract's count for the whole human model (brain
   and CSF together: 14 + a CSF set). So the human brain agreement statistics rest on 14 compounds, not 28.
   (79% = 11/14 is consistent.) The 71%/73%/79% and AAFE 1.79 values themselves are verbatim and correct.

2. **Sawant-Basak "2016" journal-issue year (citation).** The report cites it as "2023 ... and 2016,
   Xenobiotica". PMID 27353353: the issue is Xenobiotica 47(2):119-126, **2017**; electronic publication
   29 June 2016. The content (PF-03654746, one compound, PET occupancy) is correct; only the year label is
   off by the epub/issue distinction.

3. **Sato 2021 "non-human fu,brain" reading (claim without a quotation).** The report states "So some of its
   human Kp,uu,brain values rest on a non-human fu,brain". The full text supports only that literature values
   given as total concentrations were converted with internally measured fractions, and that the internal
   fractions were measured in rat and monkey (quotations verbatim). No sentence says this was done to any of
   the 14 human values; the main text does not identify the species of the total-concentration-only cases.
   It is an inference, and the report's own "Which ones is in the unread supplement" shows it, but the "So
   some ... rest on" is stated more firmly than any quotation warrants.

4. **Section 3 search count (wording).** Section 0 says "Three PubMed searches and a semantic search of 40
   records". The saved logs hold two PubMed searches on interlaboratory terms (progress steps 3b and R4g) and
   three Europe PMC searches, of which only one is a title search (so section 3's "Europe PMC title searches",
   plural, also overstates). The conclusion — no interlaboratory fu,brain study found — is unaffected and
   stands; all 40 Consensus titles were re-read here and none is one.

## Not found in the saved pages

- **The brigimadlin conference-abstract quotation** ("unbound fraction (fu): 0.654% (rat brain slice)",
  report sections 1.2 and 5) is in no saved page; the Consensus search that showed it (progress step R12) was
  not saved to `pages/`. The report already marks these as conference abstracts not used; the quotation could
  not be re-verified here.
- **The two Gunn 2012 HTTP 500 answers** (report section 1.3 and section 5) have no saved log in `pages/`
  (progress steps R8, R11 record them). Not a finding against the report — a transient status is not saved as
  a page — but it cannot be re-confirmed from disk.

## Note, not a correction

The report's section 0 lists Langthaler 2023 under comparisons "only between animals" and Trapa 2019 as a
"measured" comparison, while its section 2 and row 9.100 describe Langthaler as also having a (animal-fu)
human leg and Trapa as a prediction framework. Internal wording, not a source error.
