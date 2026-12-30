# Agomelatine: the rows' fractions checked against the two papers (30 December 2026)

A research pass on Fable 5.2 (claude-fable-5-2) throughout: the reading by a first pass that stopped when its model
changed (progress log steps 1 to 17), this report and its judgement by a restarted pass (steps 18 on). Repository at
commit `5a6b8f63` on `main`. Nothing was fetched and no code, config or decision row was changed. The log is
`agomelatine_fractions_checked_2026-12-30.progress.md`. Both sources are the owner's, read in full with `pdfplumber`
and never committed, under `data/raw/owner_supplied/2026-12-29/`:

- **Song 2014**: Song L, Du Q, Jiang X, Wang L. J Clin Pharm Ther 2014;39:204-209, PMID 24372004, DOI
  10.1111/jcpt.12118. `EBSCO-FullText-12_29_2026__4_.pdf`, 7 pages, SHA-256 begins `07de91dbe7488e1b`. The version
  of record; journal page numbers.
- **Saiz-Rodriguez 2019**: Saiz-Rodríguez M, Ochoa D, Belmonte C, Román M, Vieira D, Zubiaur P, Koller D, Mejía G,
  Abad-Santos F. J Psychopharmacol, PMID 30789308, DOI 10.1177/0269881119827959.
  `Chen_2019_JPsychopharmacol_agomelatine_polymorphisms.pdf`, 22 pages, SHA-256 begins `f39a1606e7658f68`. **The
  accepted manuscript from CSIC's repository, not the version of record**: every quotation below is from that
  manuscript, by its own page numbers ("ms p."). "Chen" in the file name is not an author.

The rows checked are the three agomelatine rows of
`docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv` (lines 9 to 11): CYP1A2 `main`
"90%", CYP2C19 `minor` and CYP2C9 `minor` "10% (2C9 and 2C19 together)". `configs/drug_clearing_enzymes.csv` holds
no agomelatine row.

## 1. Summary

**The 90 per cent for CYP1A2 is in both papers, with the 10 per cent for CYP2C9 and CYP2C19 together, and in neither
is it a measurement.** Each states it in its Introduction as cited background. Neither ran an in-vitro experiment, a
mass-balance study or an inhibitor study, and neither cites a primary one. So the rows' figure is **neither confirmed
nor corrected by these papers: it is repeated**.

**Its kind**: a share of metabolism by enzyme, as a regulator's document states it. What it was measured from **is not
stated in anything read**. It is not a share of dose from mass balance and not a fold change of exposure.

**Where each paper got it.** Song's paragraph cites the EMA's CHMP assessment report for Valdoxan, the provider behind
the row's own source (the Valdoxan product information). Saiz-Rodriguez's paragraph cites a narrative review (Buoli
et al. 2017), which this pass did not read.

**What the papers do measure** is exposure by CYP1A2 genotype (both), and by CYP2C9 and CYP2C19 genotype
(Saiz-Rodriguez): genotype-to-exposure associations (section 4), not shares of clearance.

**Judgement** (section 6): the 90 per cent may stay on the row under decision 9.207 as a sourced fraction, marked by
its kind and as **one source**. The two papers are not second sources for the figure.

## 2. Every figure, with its page and kind

Kinds: **B** stated as cited background, not measured in the paper; **G** genotype-to-exposure, measured in the
paper; **P** a pharmacokinetic value measured in the paper; **A** assigned by the authors, not measured.

| # | Figure | Paper, page | Kind | What it is a figure of |
|---|---|---|---|---|
| 1, 2 | CYP1A2 "(90%)"; CYP2C9 and CYP2C19 "(10%)" | Song p.204 | B | share of metabolism, the 10 for the two together; basis unstated; paragraph cites the CHMP report |
| 3 | "about 90%" hydroxylated by CYP1A2 | Saiz-Rodriguez ms p.3 | B | share of the compound, by reaction; paragraph cites Buoli 2017 |
| 4 | "the remaining 10%" by CYP2C9 and CYP2C19 | Saiz-Rodriguez ms p.3 | B | the two together, by demethylation; same paragraph |
| 5 | bioavailability "<5%" | Song p.208; Saiz-Rodriguez ms p.3 | B | absolute oral bioavailability; not a share of clearance |
| 6 | "About 80%" eliminated in urine | Saiz-Rodriguez ms p.3 | B | route of excretion; no enzyme |
| 7 | AUC0-∞ by four CYP1A2 SNPs, 7.98 to 24.84 ng/mL·h | Song p.206, Table 3 | G | by genotype, 72 men; the numbers are in section 4 |
| 8 | AUC0-∞ by haplotype (h1 to h5) | Song p.207, Table 5 | G | CYP1A2 haplotype carriers against non-carriers; section 4 |
| 9 | CL/F 6769 ± 8222 L/h, V/F 5930 ± 6212 L, t1/2 0.88 ± 0.58 h | Song p.208 | P | all 72 volunteers, one 25 mg dose |
| 10 | AUC 532.3, 238.9, 198.9 ng·h/mL; Cl/F 10.0, 31.2, 59.6 L/h·kg | Saiz-Rodriguez ms p.20, Table 4 | G | inferred CYP1A2 phenotype PM/IM, NM/RM, UM; n = 3, 15, 10 |
| 11 | Cl/F by CYP2C9 phenotype: NM 47.8, IM/PM 27.4 L/h·kg | Saiz-Rodriguez ms p.20, Table 4 | G | n = 16, 12; marked p<0.05 in Caucasians only |
| 12 | AUC by CYP2C19 phenotype: 281.0, 276.4, 185.9 ng·h/mL | Saiz-Rodriguez ms p.20, Table 4 | G | NM, IM/PM, RM; n = 14, 7, 7; no association |
| 13 | multivariate β and p values | Saiz-Rodriguez ms p.21, Table 5 | G | section 4 |
| 14 | "approximately 50% less AUC" in Caucasians than Latin | Saiz-Rodriguez ms p.11 | G | by ethnic group; gone after correction for genotype |
| 15 | allele values *1 = 1, *1C = 0.5, *1F = 1.5, *1B = 1.25 | Saiz-Rodriguez ms p.17, Table 1 | A | the activity score behind the phenotype |

No figure in either paper is a share of dose from mass balance or a share of metabolism measured in vitro.

## 3. The 90 per cent and the 10 per cent, in detail

**Song 2014, Introduction, p.204** (figures 1 and 2):

> "Following oral administration, agomelatine is primarily metabolized by the hepatic cytochrome P450 (CYP) isoenzyme
> CYP1A2 (90%). CYP2C9 and CYP2C19 are of minor importance (10%). The exposure levels of unchanged agomelatine in
> plasma are characterized by a high inter- and intra-individual variability in pharmacokinetic studies.2"

The reference mark closes the third sentence, so reference 2 is the paragraph's citation. It reads (p.208) "EMEA. CHMP
Assessment Report for Valdoxan. European Medicines Agency, Evaluation of Medicines for Human Use, Ref.: EMEA/65525,
2008", with an address on `www.ema.europa.eu` under `human/000915/`. The abstract has the sentence without the figure
(the one the CYP1A2 row quotes). The Discussion (p.206) has "As agomelatine is mainly metabolized by CYP1A2, any
factors that may affect CYP1A2 activity may result in its changed pharmacokinetic process.10"; reference 10 is a
review of CYP1A2 (Gunes and Dahl 2008), not an agomelatine study.

**Saiz-Rodriguez 2019, accepted manuscript, Introduction, ms p.3** (figures 3, 4 and 6):

> "Agomelatine is metabolized in the liver by various cytochrome P450 (CYP) isoenzymes, about 90% of the drug is
> hydroxylazed by CYP1A2 while the remaining 10% is metabolized by demethylation via CYP2C9 and CYP2C19. It has at
> least four metabolites, but none of them has a pharmacological effect. These are conjugated with glucuronic acid
> and, thereafter, sulfonated. About 80% of the drug is eliminated through urinary excretion whereas a small amount of
> metabolites are excreted by faecal excretion (4)."

"hydroxylazed" is the manuscript's spelling. The paragraph's citation, (4), is "Buoli M, Grassi S, Serati M, Altamura
AC. Agomelatine for the treatment of generalized anxiety disorder. Expert Opin Pharmacother. 2017 Sep;18(13):1373–9."
(ms p.14). Also as background: "Since CYP1A2 is the main enzyme responsible for the metabolism of agomelatine" (ms
p.3) and "Since CYP2C9 and CYP2C19 play a minor role in agomelatine metabolism, this finding could be irrelevant."
(ms p.12).

**Same and different.** Both give 90 for CYP1A2 and 10 for CYP2C9 with CYP2C19 together; neither divides the 10.
Saiz-Rodriguez assigns a reaction to each (hydroxylation to CYP1A2, demethylation to the other two); Song assigns
none, nor does the sentence the row quotes from the product information, so the reactions rest on the unread review.

**Bioavailability** (figure 5), background in both: Song p.208, "The absolute bioavailability of agomelatine is
relatively low (<5% of a therapeutic oral dose), and agomelatine is primarily eliminated by liver metabolism". It
says the clearance is hepatic and nothing about which enzyme.

## 4. Genotype-to-exposure results (not shares of clearance)

Every number here is an association between a genotype and plasma exposure after one 25 mg oral dose in healthy
volunteers. Such an association is not by itself a clearing edge, and none is a fraction of clearance. Ratios are
this pass's arithmetic from the printed means; neither paper prints a fold change.

**Song 2014** (72 Chinese men; no statement of smoking status found; Table 3, p.206; mean AUC0-∞, ng/mL·h):

| CYP1A2 SNP | Reference group | Compared group | Ratio of means | The paper's test |
|---|---|---|---|---|
| rs762551 (*1F) | CC 24.84 (n=9) | AA 7.98 (n=31) | 0.32 | significant, P<0.05 |
| rs762551 (*1F) | CC 24.84 | AC 14.68 (n=32) | 0.59 | not significant |
| rs2069514 (*1C) | GG 9.67 (n=35) | AG 16.28 (n=35) | 1.68 | not significant |
| rs2470890 | CC 15.50 (n=54) | CT 5.69 (n=17) | 0.37 | significant, P<0.05 |
| rs2472304 | GG 16.19 (n=51) | AG 5.40 (n=20) | 0.33 | significant, P<0.05 |

Haplotype carriers against non-carriers (Table 5, p.207): h2 6.31 against 17.62, h3 5.76 against 15.50, h5 16.91
against 7.98, all significant; h4 16.28 against 9.67, not significant; h1 (n=3) not analysed. rs2470890 and rs2472304
were in complete linkage disequilibrium ("D’ = 1 and r2 = 1"), so the table's last two rows are nearly one
observation. The standard deviations are as large as the means throughout (CC 24.84 ± 22.28).

**Saiz-Rodriguez 2019** (28 genotyped of 36 in a bioequivalence trial, non-smokers, 16 men and 12 women, "22
Caucasian, 5 Latin and 1 Black"; AUC and Cmax "adjusted for dose and weight"; Table 4, ms p.20; mean (SD)):

| Gene, inferred phenotype | n | AUC, ng·h/mL | Cl/F, L/h·kg | Ratio to the normal group (AUC; Cl/F) |
|---|---|---|---|---|
| CYP1A2 PM/IM | 3 | 532.3 (225.3) | 10.0 (5.6) | 2.23; 0.32 |
| CYP1A2 NM/RM | 15 | 238.9 (164.9) | 31.2 (37.6) | reference |
| CYP1A2 UM | 10 | 198.9 (282.2)* | 59.6 (40.3)* | 0.83; 1.91 |
| CYP2C9 NM | 16 | 264.6 (275.1) | 47.8 (46.5) | reference |
| CYP2C9 IM/PM | 12 | 244.6 (172.5) | 27.4 (25.0)§ | 0.92; 0.57 |
| CYP2C19 NM | 14 | 281.0 (277.0) | 31.6 (24.7) | reference |
| CYP2C19 IM/PM | 7 | 276.4 (227.7) | 41.0 (46.1) | 0.98; 1.30 |
| CYP2C19 RM | 7 | 185.9 (135.6) | 52.1 (56.9) | 0.66; 1.65 |

"* p<0.05", "§ p<0.05 in Caucasians" (the table's notes). Multivariate (Table 5, ms p.21, as printed): CYP1A2 PM/IM
AUC "β=10577; p=0.004", Cmax "β=2.055; p<0.001"; CYP1A2 UM AUC "β=-0.589; p=0.052", Cl/F "β=1.002; p=0.004"; CYP2C9
PM/IM AUC "β=0.673; p=0.029", Cmax "β=0.903; p=0.004"; CYP2C19, no entry. In the text: "we found no significant
association between polymorphisms in CYP2C19 and agomelatine pharmacokinetics" (ms p.10).

**The CYP1A2 phenotype is inferred, not measured**: "CYP1A2 alleles were assigned an activity score based on their
functionality, as table 1 shows" (ms p.8; figure 15). The authors' own limit: "As this is an exploratory study, it is
of importance that these results are interpreted with caution given the small sample size." (ms p.13).

## 5. Disagreements and oddities, recorded and not settled

1. **CYP1A2*1C (rs2069514) between the papers.** Saiz-Rodriguez, ms p.11: "our results contradict the ones of Song et
   al., who performed a study in Chinese healthy volunteers, and did not find any difference in the pharmacokinetic
   parameters of CYP1A2*1C carriers compared to the wild-type (10)". Song's means point the same way (AG above GG,
   ratio 1.68) without significance. The two agree on *1F and on rs2470890.
2. **Phenotype and ethnic group are confounded in Saiz-Rodriguez**: "all the individuals considered CYP1A2 PM/IM were
   Latin" (ms p.9), three of five Latin volunteers. The authors read the group difference as genotype; n = 3 cannot
   separate them.
3. **CYP2C9 in Saiz-Rodriguez**: the raw mean AUC of IM/PM (244.6) is below NM (264.6), while the multivariate β for
   AUC is positive (0.673, p=0.029) and Cl/F is lower only "in Caucasians".
4. **The scale of exposure differs**: Song's mean AUC0-∞ is about 8 to 25 ng/mL·h, Saiz-Rodriguez's about 200 to 530
   ng·h/mL after adjustment "for dose and weight", which changes the unit; not compared here. Song remarks that its
   clearance and volume "may much higher than the previous reports" (p.208).
5. **Song, Table 3**: rs2470890 CC is labelled "m/m" and TT "w/w", the reverse of the other three SNPs; and the
   frequency column does not equal N/72 (rs762551 CC 12.1 printed, 9/72 = 12.5; rs2069514 GG 53.2 printed, 48.6).
6. **Saiz-Rodriguez's manuscript**: the CYP1A2*1B allele frequency is given twice (ms p.9), "lower in Caucasians
   (0.07) than in Latin (0.70) (p=0.001)" and "0.6 in Caucasians but 0.2 in Latin (p=0.056)", the first probably *1C;
   Table 5 prints the CYP1A2 PM/IM β for AUC as "10577", out of scale with every other β (0.06 to 2.1); Table 4
   prints a Cmax SD of "2111.7". The version of record, not read, may correct these.
7. **Song's citation number.** Song prints "EMEA/65525"; `docs/references.bib` (`ema2008valdoxan`) holds the report
   as EMEA/655251/2008, procedure EMEA/H/C/000915. Taken as one document with a digit dropped; not verified.
8. **The CYP1A2 row quotes two different sentences of the product information**: "metabolised mainly by cytochrome
   P450 1A2 (CYP1A2) (90%) and by CYP2C9/19 (10%)" in `fraction_or_size` and "Following oral administration,
   agomelatine is rapidly metabolised mainly via hepatic CYP1A2;" in `ema_quote`. Neither was re-read (section 7).

## 6. Judgement: the 90 per cent under decision 9.207, and what each row should hold

This is a recommendation. The owner rules; no row was changed.

**6.1 Is it a sourced fraction that may be used? Yes, on the regulator's document and not on these papers.** Decision
9.207 rules that "a sourced fraction is now used where one exists, role weights stand where none does, and each row
names its kind". A source states this share: the row quotes the Valdoxan product information for "(90%)" and "(10%)".
That is a stated share of metabolism, which is what 9.207 asks to be used, so the figure stays on the row, provided
the sentence reads as the row quotes it (not re-read here, section 7). What 9.207 also asks is the kind, and the
honest kind is narrower than O6's three: **a share of metabolism by enzyme stated by a regulator, basis not stated in
anything read**. It should not be labelled "in vitro" until a document read says so.

**6.2 Is it two sources? No: one.** The reasons, each from what was read:

- **Song is the same provider arriving a second time.** Its paragraph cites the EMA's CHMP assessment report for
  Valdoxan, and the row's source is the EMA's product information for the same product, written from the same
  dossier. CLAUDE.md counts "Two renderings of one document" as one source; a paper that repeats a provider's figure
  and cites that provider for it is the same case one step removed. Song measured nothing that bears on the figure.
- **Saiz-Rodriguez is not shown to be independent, and is not a measurement either way.** Its paragraph cites a
  narrative review (Buoli 2017) that this pass did not read, so where the review took the figure from is unknown. An
  identical 90 and 10 with the same pairing of CYP2C9 and CYP2C19 makes one lineage the likely reading, but that is
  an inference and is recorded as one. A review's restatement would not be a second measurement in any case.
- **So the figure rests on one provider.** Under the rule that manual curation takes more than one source, the row
  says so and names the second sources tried: these two papers, which repeat the figure. A single-source value is
  allowed by that rule when it is marked; it is not withdrawn.

**6.3 What the papers are second sources for.** Not the share, but the direction: in two independent cohorts CYP1A2
genotype moves exposure two- to three-fold, which agrees with `main`. That is a genotype-to-exposure association,
which is not by itself a clearing edge; here it stands beside a regulator's naming of the enzyme, and supports it.

**6.4 What a pass would have to read to reach the primary measurement.**

- **First, the CHMP assessment report for Valdoxan, EMEA/655251/2008, procedure EMEA/H/C/000915, 20 November 2008,
  66 pages**: its clinical pharmacokinetics section (metabolism, and "Pharmacokinetic interaction studies, In vitro",
  which `configs/second_agency_binding_sentences.csv` places on page 15). It is the document Song cites, and it is in
  `docs/references.bib` as `ema2008valdoxan`, read on 27 November and 14 December 2026 for brain entry and protein
  binding only. It would say whether the 90 and 10 come from in-vitro phenotyping and in what system, which fixes the
  kind. Its saved copy (`data/raw/public_pages/second_agency_carriers_2026-12-14/pass_b/8f09ec9f37a40fbc.pdf`) is
  absent from this container.
- **The primary measurement itself is the holder's (Les Laboratoires Servier) study in the authorisation dossier**,
  which that report summarises. Nothing read shows it was published, so reading the report still leaves one provider.
- **A second agency's reading of the same dossier** is the TGA's AusPAR for Valdoxan (PM-2009-00483-3-3, 21 October
  2010), already held for protein binding: a second agency, not an independent measurement.
- **An independent second source** would be a published in-vitro reaction-phenotyping study of agomelatine. Neither
  paper cites one, and this pass made no search for one.

**6.5 What each row should hold.** Three points follow the table.

| Row | Role | `fraction_or_size` | Sources | Note to add |
|---|---|---|---|---|
| CYP1A2 | `main`, unchanged | 90%, kept, with its kind: share of metabolism stated by the EMA product information, basis unstated, one provider | two for the role (EMA; two genotype studies agreeing in direction); **one for the figure** | Song's 90% cites the CHMP report and Saiz-Rodriguez's cites Buoli 2017, so neither is a second source for the figure; their own results are genotype-to-exposure (section 4) |
| CYP2C9 | `minor`, unchanged | 10% **jointly with CYP2C19**, same kind, one provider; no source divides it | EMA; one exploratory genotype study (12 carriers) agreeing in part | the association is significant for Cl/F in Caucasians only and in the model for AUC and Cmax, with raw AUC means the other way (section 5, item 3) |
| CYP2C19 | `minor`, kept on the EMA's naming alone | 10% **jointly with CYP2C9**, same kind, one provider | **one, not two**: the EMA product information | Saiz-Rodriguez found no association and Song did not genotype CYP2C19, so the literature read is recorded as not supporting, not counted as a source |

- **The joint 10 per cent is not divided.** No document read gives CYP2C9 or CYP2C19 a share of its own, and halving
  it would be a figure no source states. How a build carries a share stated for two enzymes together (one share on
  the pair, or the role weight for each inside it) is a design question this pass leaves to the owner.
- **CYP2C19 stays, in this pass's view, and that is the open membership point of the 8 December record, decided on
  its own case.** The EMA names the enzyme ("CYP2C9/19"), so no gene is chosen by analogy. A null in 28 volunteers,
  seven of them IM/PM, cannot tell an enzyme that carries part of a tenth of metabolism from one that carries none,
  so it is weak evidence against. But the row's `n_sources` of 2 counts a paper that does not support the row.
- **The reactions Saiz-Rodriguez assigns** are not put on a row from this reading: they rest on the unread review.

## 7. What was not checked

- **The row's own source.** The product information's "(90%)" sentence and the fluvoxamine figure were not re-read:
  the saved copy (`data/raw/public_pages/fable_2026-12-08_p5_ema/33ae8627c3852425.pdf` in the 8 December manifest) is
  not on this container, and nothing was fetched.
- **The CHMP assessment report's metabolism section**, the TGA AusPAR and **Buoli et al. 2017**: not read.
- **The version of record of Saiz-Rodriguez 2019** (33(4):522-531): not read. Its figure 1 was read by caption only.
- **No search for a primary in-vitro study** of agomelatine's enzymes; the brief was these two papers.
- **Licences** of the two papers were not looked at; both files are the owner's and stay out of git.
- This record is not yet registered in `configs/documentation_registry.json`, which a commit of it needs first.
