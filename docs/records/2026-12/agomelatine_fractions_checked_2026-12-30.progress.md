# Progress log: agomelatine fractions checked against the papers (30 December 2026)

Pass on Fable (claude-fable-5-2). Repository at commit 5a6b8f63 on `main`.

- Step 1. Read the agomelatine rows. `configs/drug_clearing_enzymes.csv` holds no agomelatine row (grep, no match).
  `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv` holds three (lines 9 to 11):
  CYP1A2 main "90% (SmPC ...)", CYP2C19 minor and CYP2C9 minor "10% (2C9 and 2C19 together)". The 90% is attributed
  in the row to the EMA Valdoxan SmPC, not to either paper. Next: read O6 and the role definitions, then the PDFs.
- Step 2. Read the role definitions (8 December record lines 152 to 155) and located O6 (line 915).
- Step 3. Extracted both PDFs page by page with pdfplumber (`python3 -I`); scratch text in /tmp only.
  SHA-256: EBSCO file 07de91dbe7488e1bf92cc739e954364736603477dd7305b9a2089f8cf78160a5 (7 pages);
  Chen_2019 file f39a1606e7658f681fbe79898a01a387b4af67b20cef5e37afae2aea0c4d17c9 (22 pages).
- Step 4. EBSCO file p.1 (journal p.204): identification confirmed. Running head "Journal of Clinical Pharmacy and
  Therapeutics, 2014, 39, 204-209 doi:10.1111/jcpt.12118", title "Effect of CYP1A2 polymorphism on the
  pharmacokinetics of agomelatine in Chinese healthy male volunteers", authors L. Song, Q. Du, X. Jiang, L. Wang.
  The 90% IS stated, Introduction p.204: "Following oral administration, agomelatine is primarily metabolized by the
  hepatic cytochrome P450 (CYP) isoenzyme CYP1A2 (90%). CYP2C9 and CYP2C19 are of minor importance (10%)." followed
  by a sentence ending in reference 2. A background statement, not a measurement of this study. Next: p.2-7, the
  reference list for ref 2, the tables of PK by genotype.
- Step 5. p.2 (journal p.205): methods only (25 mg single dose, 72 men, sampling to 7 h, PCR-RFLP). No fraction.
- Step 6. Song p.3 (journal p.206), Table 3, mean +/- SD of Cmax (ng/mL), AUC0-7, AUC0-inf (ng/mL.h) by CYP1A2 SNP:
  rs762551 CC n=9 23.63/24.61/24.84; AC n=32 13.80/14.56/14.68; AA n=31 7.97/7.83/7.98 (AA v CC significant).
  rs2069514 GG n=35 9.45/9.54/9.67; AG n=35 15.32/16.11/16.28 (not significant); AA n=2 17.13/16.14/16.30.
  rs2470890 CC n=54 14.85/15.33/15.50; CT n=17 5.51/5.58/5.69 (significant); TT n=1 5.71/7.00/7.10.
  rs2472304 GG n=51 15.45/16.02/16.19; AG n=20 5.39/5.30/5.40 (significant); AA n=1 5.71/7.00/7.10.
  The paper prints no fold change; any ratio is this pass's arithmetic. Oddity to record: the table labels
  rs2470890 CC "m/m" and TT "w/w" while the other three SNPs label the first row "w/w".
- Step 7. Song p.4 (journal p.207), Tables 4 and 5 (haplotypes). Table 5 AUC0-inf: h2 carriers n=29 6.31 v
  non-carriers n=43 17.62; h3 n=18 5.76 v 15.50; h4 n=37 16.28 v 9.67 (ns); h5 n=41 16.91 v 7.98; h1 n=3 3.82 v 13.47
  (not analysed). Discussion p.206: "As agomelatine is mainly metabolized by CYP1A2, any factors that may affect
  CYP1A2 activity may result in its changed pharmacokinetic process.10" (ref 10 = Gunes and Dahl 2008, a CYP1A2
  review).
- Step 8. Song p.5 (journal p.208): CL/F 6769 +/- 8222 L/h, V/F 5930 +/- 6212 L, t1/2 0.88 +/- 0.58 h; "The absolute
  bioavailability of agomelatine is relatively low (<5% of a therapeutic oral dose), and agomelatine is primarily
  eliminated by liver metabolism". Reference 2, which the 90% sentence's paragraph cites: "EMEA. CHMP Assessment
  Report for Valdoxan. European Medicines Agency, Evaluation of Medicines for Human Use, Ref.: EMEA/65525, 2008".
  So Song's 90% is taken from the EMA assessment report, the same provider as the row's SmPC: not independent.
  No in vitro experiment, no mass balance and no inhibitor study in Song. Pages 6-7: references and EBSCO notice.
  Song is finished. Next: the Saiz-Rodriguez accepted manuscript, 22 pages.
- Step 9. Saiz-Rodriguez accepted manuscript (CSIC copy; manuscript page numbers). ms p.1: title "Polymorphisms in
  CYP1A2, CYP2C9 and ABCB1 affect agomelatine pharmacokinetics", authors Saiz-Rodriguez ... Abad-Santos: identity
  confirmed (the file name's "Chen" is not an author). ms p.2 abstract: 28 volunteers, single 25 mg dose, 9
  polymorphisms in CYP1A2, CYP2C9, CYP2C19, ABCB1.
- Step 10. ms p.3, Introduction: the 90% IS stated: "Agomelatine is metabolized in the liver by various cytochrome
  P450 (CYP) isoenzymes, about 90% of the drug is hydroxylazed by CYP1A2 while the remaining 10% is metabolized by
  demethylation via CYP2C9 and CYP2C19." [sic "hydroxylazed"]. The paragraph's next citation is (4), after "About 80%
  of the drug is eliminated through urinary excretion whereas a small amount of metabolites are excreted by faecal
  excretion (4)". Background, not this study's measurement. Also ms p.3: "Since CYP1A2 is the main enzyme responsible
  for the metabolism of agomelatine"; ms p.4: "although CYP2C9 and CYP2C19 metabolize a significant lower proportion
  of the drug". Note this version assigns reactions (hydroxylation to 1A2, demethylation to 2C9/2C19) that Song does
  not. Need ref 4, 7, 8 from the list.
- Step 11. ms p.4-6: methods. 36 in the trial, 28 genotyped; non-smokers; bioequivalence trial, reference formulation
  only, mean of two periods; AUC and Cmax adjusted for dose and weight; Cl/F = dose/AUCinf adjusted for weight.
  Next: ms p.7-22 (statistics, results, tables, references).
- Step 12. ms p.7-8: genotyping (CYP1A2*1C, *1F, *1B; CYP2C9*2, *3; CYP2C19*2, *3, *17; ABCB1 C3435T, C1236T,
  G2677T/A); CYP1A2 activity score from Table 1, since "there is no functionality table regarding the activity of
  CYP1A2 alleles that makes it easy to infer a phenotype". An inferred phenotype, not a measured one.
- Step 13. ms p.9-10 results text: CYP1A2 UM "a significant lower AUC and higher Vd/F and CL/F (figure 1)"; "CYP2C9
  IM/PM showed a lower Cl/F compared to NM in Caucasians"; multivariate: CYP2C9 IM/PM "a significant relationship
  towards a higher AUC and Cmax (table 5)"; "we found no significant association between polymorphisms in CYP2C19
  and agomelatine pharmacokinetics". Oddity on ms p.9: *1B allele frequency is given twice with different values
  ("lower in Caucasians (0.07) than in Latin (0.70)" then "0.6 in Caucasians but 0.2 in Latin"); the first is
  probably *1C but the manuscript says *1B; not settled here.
- Step 14. ms p.11-12 discussion: "Caucasians showed an approximately 50% less AUC compared to Latin"; "as CYP1A2
  isoenzyme plays a critical role in the hepatic metabolism of agomelatine"; DISAGREEMENT WITH SONG stated by the
  authors: "our results contradict the ones of Song et al., who performed a study in Chinese healthy volunteers, and
  did not find any difference in the pharmacokinetic parameters of CYP1A2*1C carriers compared to the wild-type
  (10)"; agreement on *1F and *1B. "Since CYP2C9 and CYP2C19 play a minor role in agomelatine metabolism, this
  finding could be irrelevant." Next: ms p.13-22 (references, Tables 1-5, figure).
- Step 15. ms p.13: limitations ("exploratory study ... interpreted with caution given the small sample size") and
  conclusions. ms p.14-16 references: ref 4 (the citation closing the paragraph that holds the 90%) = Buoli, Grassi,
  Serati, Altamura 2017, Expert Opin Pharmacother 18(13):1373-9, a review of agomelatine in generalised anxiety
  disorder; ref 7 = Freiesleben and Furczyk 2015 (liver injury review); ref 8 = Li et al. 2017 Chem Pharm Bull; ref 10
  = Song et al. 2014. So the manuscript's 90%/10% is second-hand from a review, not from a primary measurement and not
  from this study. Neither paper cites a primary in vitro or mass-balance study for the figure.
- Step 16. ms p.17, Table 1: allele values *1 = 1, *1C = 0.5, *1F = 1.5, *1B = 1.25; activity score 1-1.5 PM, 1.75-2.5
  NM/RM, 2.75-3 UM. Assigned by the authors, not measured. Next: Tables 2-5 on ms p.18-22.
- Step 17. ms p.18-22: Table 2 genotype frequencies; Table 3 PK by sex and ethnic group; Table 4 PK by genotype and
  inferred phenotype; Table 5 multivariate betas; Figure 1 box plots of AUC and Cl/F by CYP1A2 phenotype.
  Key numbers taken for the report (mean (SD)): Table 4 CYP1A2 phenotype AUC PM/IM n=3 532.3 (225.3), NM/RM n=15
  238.9 (164.9), UM n=10 198.9 (282.2)* ; Cl/F 10.0 / 31.2 / 59.6* L/h/kg; Cmax 415.9 / 186.7 / 192.6.
  CYP2C9 NM n=16 AUC 264.6, Cl/F 47.8; IM/PM n=12 AUC 244.6, Cl/F 27.4 (section sign = p<0.05 in Caucasians only).
  CYP2C19 NM / IM/PM / RM AUC 281.0 / 276.4 / 185.9, no star. Table 5: CYP1A2 PM/IM AUC p=0.004, Cmax p<0.001;
  CYP1A2 UM AUC p=0.052 (not below 0.05), Vd/F p=0.006, Cl/F p=0.004; CYP2C9 PM/IM AUC p=0.029, Cmax p=0.004.
  Table 5's CYP1A2 PM/IM AUC beta is printed "10577", inconsistent with the other log-scale betas; recorded as printed.
  Both papers now read in full. Next: write the report.

## STOP NOTE, 30 December 2026

A system notice in this session changed the model from Fable 5.2 (claude-fable-5-2) to Opus 5 (claude-opus-5). Under
CLAUDE.md ("Models": research is done on Fable; "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model") this pass stops here and writes nothing further.

**Exactly what is saved on disk at the stop:** this progress log alone, steps 1 to 17 above. The report file
`docs/records/2026-12/agomelatine_fractions_checked_2026-12-30.md` was NOT created: the reading was complete but the
report had not been started when the model changed. Every finding is in this log, in the steps above.

**What was read in full on Fable:** both supplied PDFs, page by page with pdfplumber.
- `data/raw/owner_supplied/2026-12-29/EBSCO-FullText-12_29_2026__4_.pdf`, 7 pages, SHA-256
  07de91dbe7488e1bf92cc739e954364736603477dd7305b9a2089f8cf78160a5, identification confirmed from its own first page
  as Song et al. 2014, J Clin Pharm Ther 39:204-209, doi:10.1111/jcpt.12118.
- `data/raw/owner_supplied/2026-12-29/Chen_2019_JPsychopharmacol_agomelatine_polymorphisms.pdf`, 22 pages, SHA-256
  f39a1606e7658f681fbe79898a01a387b4af67b20cef5e37afae2aea0c4d17c9, Saiz-Rodriguez et al., accepted manuscript.

**What a restarted Fable pass still has to do:** write the report from steps 1 to 17 (summary, the table of figures by
page and kind, the per-figure detail with the quotations already logged, and what was not checked), and judge whether
the rows need a correction. Nothing needs re-reading except to check a quotation against the PDF.

## RESTARTED PASS, 30 December 2026

Restarted on Fable 5.2 (claude-fable-5-2). Steps continue the numbering above.

- Step 18. Read this log, steps 1 to 17 and the stop note. No report file exists. Next: re-read the three proposed
  rows, decision 9.207 and option O6, then check each logged quotation word for word against the two PDFs.
- Step 19. Re-read the three rows (`proposed_clears_rows.csv` lines 9 to 11), decision 9.207 (`docs/open_decisions.md`
  line 318), O6 and the role definitions. Re-extracted both PDFs to /tmp only; SHA-256 of both files match step 3.
  Checked word for word against the PDFs: Song p.204 90% sentences (match; the reference mark 2 closes the following
  sentence, "...in pharmacokinetic studies.2"); Song p.206 "As agomelatine is mainly metabolized by CYP1A2..." (match);
  Song p.208 bioavailability sentence and reference 2 (match; reference prints "Ref.: EMEA/65525, 2008"); Song Table 3
  numbers (match); Saiz-Rodriguez ms p.3 90% sentence, "Since CYP1A2 is the main enzyme...", ms p.4, ms p.9-13
  quotations, ref 4, Tables 4 and 5 (match). One correction to step 13: the first *1B frequency reads "lower in
  Caucasians (0.07) than in Latin (0.70) (p=0.001)". New oddities seen: Table 4 prints a CYP2C19 IM/PM Cmax SD of
  "2111.7"; ms p.9 "CYP1A2 PM/IM had a significantly C max" lacks a word; CYP2C9 IM/PM raw AUC mean (244.6) is below
  NM (264.6) while the multivariate beta is positive.
- Step 20. Looked on disk for the row's own source and the document Song cites. `docs/references.bib` already holds
  `ema2008valdoxan`: CHMP assessment report EMEA/655251/2008, procedure EMEA/H/C/000915, 20 November 2008, 66 pages,
  SHA-256 begins 8f09ec9f37a40fbc, read 27 November and 14 December 2026 for brain entry and protein binding only
  (`configs/second_agency_binding_sentences.csv`, pages 9, 13, 15). Its saved copy
  (`data/raw/public_pages/second_agency_carriers_2026-12-14/pass_b/8f09ec9f37a40fbc.pdf`) and the SmPC's saved copy
  (`data/raw/public_pages/fable_2026-12-08_p5_ema/33ae8627c3852425.pdf`) are NOT on this container, so neither the
  row's SmPC 90% sentence nor the report's metabolism section was re-read. Song's "EMEA/65525" is one digit short of
  the project's EMEA/655251/2008; same title, year and procedure number 000915 in Song's address. Nothing fetched.
  Next: write the report, section by section.
- Step 21. Report started: header, sources, section 1 (summary) and section 2 (table of 19 figures by page and kind)
  written to `agomelatine_fractions_checked_2026-12-30.md`. Next: section 3 (the 90% and 10% in detail, quotations).
- Step 22. Report sections 3 (the 90% and 10% in detail) and 4 (genotype-to-exposure results of both papers, ratios
  marked as this pass's arithmetic) written. Checked: Saiz-Rodriguez's volunteers were non-smokers (ms p.5 exclusion
  list); a search of Song's text finds no statement of smoking status. Next: section 5 (disagreements, unsettled),
  section 6 (the judgement under 9.207 and what each row should hold), section 7 (not checked).
- Step 23. Report section 5 written (nine disagreements and oddities, none settled). Added from re-reading: all three
  CYP1A2 PM/IM volunteers in Saiz-Rodriguez were Latin (ms p.9), so phenotype and ethnic group are confounded; the
  genotyped cohort is "22 Caucasian, 5 Latin and 1 Black", 16 men and 12 women. Next: section 6, the judgement.
- Step 24. Report sections 6 (judgement under 9.207: a sourced fraction that may be used, one source and not two;
  what to read to reach the primary measurement; what each of the three rows should hold) and 7 (what was not
  checked) written. Next: a last read-through of the report for line count, wording and quotation accuracy.
- Step 25. Report tightened in place (header, summary, sections 3 to 7 shortened; no finding removed except the
  second bioavailability quotation and three of the Saiz-Rodriguez background phrases, which stay in steps 10 and 14
  above). Section 6.1 now says the use of the 90% is conditional on the SmPC sentence reading as the row quotes it,
  since that sentence could not be re-read here. Next: final checks of the file, then the hand-back.
- Step 26. Report finished: 246 lines, seven sections (the brief asked for about 200; the two tables of section 4 and
  the row table of 6.5 were kept whole). The figure table of section 2 now has 15 numbered rows. No "drug" outside
  quotations and file names. Nothing committed, nothing fetched, no code, config or decision row edited; the record is
  not registered in `configs/documentation_registry.json`. This restarted pass ran on Fable 5.2 (claude-fable-5-2)
  from step 18 to here; no system notice changed the model. Pass complete.
