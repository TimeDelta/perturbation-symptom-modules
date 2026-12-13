# Independent check of `ph_optimum_curation_9135_2026-12-08.md` (decision 9.135, pass S1)

Checked 8 December 2026 on Fable 5.2 (claude-fable-5-2), no fallback. The check wrote this report and its progress log
(`ph_optimum_curation_9135_2026-12-08.check.progress.md`) and nothing else; the record, its CSV, its bibliography
drafts and its saved pages were read and not edited. Working files of the check are in the session scratchpad under
`fable_queue_1208/S1_check_work/`.

**Verdict: fix.** Five findings are blocking and all five can be corrected in the record and the CSV without new
curation. Stage 1 reproduces exactly, every licence sentence is on its page, every source quotation was found, and the
record rules nothing. What is wrong is one misread quotation, two counts or lists that do not reproduce, one claim
about what a full text holds, and one headline that says more than was done.

## 1. What was checked and held

- **Stage 1 counts.** The 29 saved UniProt batch pages all match the SHA-256 in the pass's index; rebuilt from them:
  2,867 rows, all organism 9606, 2,864 reviewed. Copies of `stage1_parse.py` and `stage1_counts.py` rerun on the
  rebuilt rows give a `stage1_counts.json` identical to the pass's. `genes.tsv` hashes (`7b37ce03...`, `3d56ce63...`),
  the Human-GEM 2.1.1 checkout at `6812be2a` dated 2026-10-07, and the reaction counts 12,877 and 12,748 are confirmed.
  My own recounts confirm 2,560 / 966 and 2,534 / 965, the 370 / 369 reactions naming the tranche, the tranche sizes
  149 / 12 / 91 / 10, the 13 substrate-, direction- or form-dependent proteins, and 17 against 12 by the CSV's own
  `independent_papers` column (but see finding B3).
- **The owner's words.** All 17 quoted strings of the brief and the record are in row 9.135 on `origin/main` at
  `5a6cd996`.
- **Licences.** UniProt: the two footer lines are in `03bbbf4bf65c3263.txt` (lines 291 and 292). HPA: the sentence is
  in `d42a414190930de7.html`. BRENDA: the CC BY 4.0 line and "Release 2026.1 (March 2026)" are in
  `c561681aef41bfe5.html`. HPA 26.0, 2026.11.11, Ensembl 109 are in `75dc39a3eb19594c.html` and
  `2c371b785aa480c2.html`.
- **Quotations.** 165 distinct quoted strings of the record and the CSV were searched in the saved pages and the
  pass's working files. Every source quotation was found there except those read through the PubMed connector with no
  saved copy, which I read again through the connector (section 4): all are as quoted.
- **BRENDA rows.** Each of the 60 or so rows the CSV cites (value, accession, comment, literature id) is in the
  saved tables as described, and each literature id resolves to the paper named. Section 8's counts (297 human rows;
  pH Optimum 266, 105 "assay at", 82 with an accession, 17 with a list, 31 with an accession and not assay; pH Range
  31, 3, 14) reproduce.
- **Widths.** All nine `w` values and all five rows of the distribution table reproduce from the stated formula
  (numpy percentiles, linear interpolation), as do 1e-7 and 0.03 in section 9 and "about an eighth" in the FPGS row.
- **Localisation.** The UniProt terms with their evidence codes, the HPA columns and the Human-GEM placements of all
  29 proteins match the saved answers; HPA holds subcellular data for 19 and none for the 10 named.
- **Identifiers.** Twelve PMIDs checked against PubMed exist with the DOI, journal, volume and pages given
  (section 4). PubMed holds no DOI for Kurys 1989 and Wu 1993, as the record says.
- **The brief's questions.** All five the brief requires are asked (questions 1 to 5), with five more. Every section
  the brief lists is present. The BRENDA archive is asked for and was not downloaded. No preprint is cited.
- **Rules nothing.** I found no choice presented as settled that the owner has not made; the pass's own choices (the
  1.6 threshold, leaving transporters out, dropping "assay at" rows per pass B) are stated as its own.

## 2. Blocking findings

**B1. PLA2G15: the quoted "no activity at pH 7.4" is not said of the wild type on three phosphatidylcholines.**
Record section 12: "The wild type showed 'no activity at pH 7.4' on three phosphatidylcholines"; CSV `width_how_read`:
"wild type shows 'no activity at pH 7.4' on POPC, OPPC and OMPC". The saved full text
(`connector_fulltext_PMC6027918.txt`) says: "When POPC or OPPC were used as substrates of the D13F variant, there was
no observed activity at pH 7.4"; "When OMPC was used, the WT, D13F, and D13A variants showed results similar to OPPC at
pH 4.5 with no activity at pH 7.4 (data not shown)"; and of the wild type on DOPC, "The transacylase activity of WT was
very low at pH 7.4". So the POPC and OPPC statement is about a variant, the OMPC one covers three forms with data not
shown, and on the one substrate with a figure the wild type is "very low", not absent. Also to say beside the row:
"the pH 4.5 optimum of LPLA_2_" stands in a sentence of hypothesis ("We hypothesized that the pH 4.5 optimum ... in
part reflects"), so the text cites the optimum rather than reporting it as this paper's measurement; the paper's own
pH data are its Fig. 3.

**B2. The tranche's definition and the transporter list do not reproduce.** Section 2 says the tranche is "the 29
non-transporter proteins whose parsed UniProt optimum lies 1.6 pH units or more from the resting pH" and that "six
transporters in the same range (SLC29A3, SLC7A5, SLC11A2, SLC22A4, SLC15A3, SLC44A1) were left out". In
`stage1_deviation_2.1.1.json` (identical on 2.0.1) the distances are SLC29A3 3.5, SLC7A5 1.6, SLC11A2 1.5, SLC22A4
1.0, SLC15A3 0.8, SLC44A1 0.5: one or two are in the range, not six. And ENPP2 (Q13822, optimum 9.0, secreted, 7.4)
is at 1.6 and is not a transporter, but is absent from the tranche: its distance is stored as 1.5999999999999996 while
POLN's and NEU2's 1.6 are stored as 1.6000000000000005, so a floating-point comparison split three proteins at the
same distance. Either the tranche is 30 proteins with ENPP2, or its rule is "above 1.6 as computed" and should say so.
Question 7 inherits the six-transporter list.

**B3. GLB1 is counted among the proteins with two papers, against the record's own definition.** The record defines
"two papers" as "two different primary papers". GLB1's second line is UniProt's "Optimum pH is 4.5-5.5" with no
evidence code and no paper (the CSV says so: "WEAK: the second line cites nothing"), yet its `independent_papers` is 2
and it is one of the 17. By the definition it is one paper: 16 proteins with two or more, 13 with one. The 12 named
in section 3, section 9 item 8, section 12 and the "twelve single-source proteins" owed a search all omit it.

**B4. Stage 3 is stated as done "from two sources" for 29 proteins; for 10 it rests on one.** The summary says "Stage
3 (localisation from two sources) is done for those 29". HPA holds no subcellular data for NEU4, HYAL1, MAN2B2, ACER3,
DAO, ASAH1, FPGS, PNPLA4, DSE and NEU2, the papers UniProt cites for the locations were not read, and no other source
was tried. The record gives the 10 names but nowhere says their localisation rests on one source or which second
sources were tried, which is what row 9.135 ("Each localisation is checked against a second independent source") and
the curation rule ask of a single-source row. The CSV rows of those 10 say only "no subcellular data". Three of them
(NEU4, MAN2B2, PNPLA4) are in the table of disagreements with Human-GEM on UniProt's word alone.

**B5. DAO: the text does hold the shape of the curve, so "digitising is the only way" is wrong for it.** Section 12:
"The text gives no fraction of maximal activity ... the curve is a figure", and under Widths, "for DAO, PLA2G15 and
GCK the width exists only in a figure, so option (c), digitising, is the only way those proteins get a measured
width." The legend of Figure 1 in the saved full text (`connector_fulltext_PMC5737116.txt`) reads: "the value at pH
8.0 was reported as 100%. Data points were interpolated based on the equation for three dissociations (pK_a_s of 5.7,
9.6, 10.2 and of 5.6, 7.9, 10.5 for D-alanine and D-serine, respectively)". Fitted dissociation constants are a fourth
way a source gives a width, beside (a), (b) and (c) of section 7, and it bears on question 4. The same sentence shows
the curve is not the Gaussian the model's `w` assumes.

## 3. Minor findings

- **M1. A page read outside the reader (the pass flagged it).** `rest.uniprot.org/help/license` was read by a plain
  shell request after five HTTP 500 answers to the reader. The standing rule names `experiments/read_public_page.py`.
  The UniProt licence does not depend on it: the flat-file footer, read through the reader, already carries the
  sentence. The saved copy (`shell_uniprot_help_license.json`, SHA-256 `5960c22b...`) has no sidecar with address and
  time. This is for the session to tell the owner.
- **M2. The UniProt release (2026_04) rests on response headers that are not saved.** Nothing on disk holds
  `x-uniprot-release`. The flat files' "04-NOV-2026" is consistent with it and is all that can be checked. Question 10
  cites the release.
- **M3. The GCK full text was not saved** ("read in the session, no copy saved"), against the rule that a full text
  read through the connector is saved as any other. I read it again (section 4); the three quotations are there.
  "It does not mention Xu et al. 1995" holds for the body text only: the connector's text carries no reference list
  and no Table S1, which is where the paper lists earlier assays. The Methods say 100 mM Tris or glycine, the legend
  of Fig. 1F says 200 mM; the row gives the Methods' figure without noting the difference.
- **M4. Side annotations.** Section 5 says the stage 1 answers hold 51 "Matrix side", 7 "Lumenal side" and 7
  "Intermembrane side". The saved answers hold 52, 9 (8 proteins) and 10 (9 proteins).
- **M5. Europe PMC answers.** Section 12 says "one timeout and five HTTP 500"; `r2_index.jsonl` holds one timeout and
  four HTTP 500. The second route was asked for two of the eight missing full texts only; the five *Biochemical
  Journal* scans were not asked for there.
- **M6. Bibliography drafts.** Section 11 says two works known only through BRENDA have no entry. Four more papers
  the rows cite as sources have none: Koncitikova 2019 (ALDH9A1, source 1), Korenc 2015 (CTSL), Malmstrom 1984 (DSE,
  source 2) and Paciotti 2017 (MAN2B1). The key `malmstrm1982biosynthesis` is mangled by the accent, as the one the
  record says it corrected was. The note of `atkinson1997cytosolic` does not state that its peer review is
  undetermined.
- **M7. Orlacchio 2001 is a Letter with no abstract** (PubMed publication type "Letter"). Its review status is not
  determined and section 11 does not list it with the chapters. It is not cited alone (Liao 1996 stands beside it),
  but it is MAN2B1's second paper, and its assignment to MAN2B1 is already the pass's inference.
- **M8. The 12 further widths.** Section 7 says they are "every other human pH Range row with a percent comment".
  Two such rows were left out without saying (EC 1.2.1.3 "8.5 - 10.5", whose percentages are relative to other
  isoenzymes, and EC 2.7.1.1 "7 - 9"), and the optimum each width is read "around" is not sourced in
  `width_observations.json`.
- **M9. Quotation of the owner in section 5.** "sourced localization ... Human-GEM's placements only where no source
  localises it" is set in quotation marks as "the owner's rule". Only "sourced localization" (and "sourced
  localization is fine") are the owner's words; the rest is the row's, which reads "Human-GEM's placements of its
  reactions only where no source localises it".
- **M10. Small wording.** "297 human rows over 35 EC numbers": the rows come from 31 of the 35. "228 EC numbers"
  counts complete EC numbers; with partial ones the 262 proteins carry 249. NEU2's BRENDA row "5.5" carries two
  literature ids (171181 and 718101), and the CSV names only Li 2011. FPGS's UniProt comment also cites PMID 17875718
  (Leil 2007), which the row does not mention. Section 9 item 7 says the nine alkaline-optimum proteins' compartments
  "rest at 7.0 to 7.2"; ACSL5 and FPGS are also mitochondrial (8.0) and ACER3 is in the Golgi (6.4). HSD17B2's
  "reduction 6 to 6.5" includes an "assay at" row (6.5).

## 4. Sources read again in this check

According to PubMed (connector, 8 December 2026; no copy is kept by the connector, the sentences checked are quoted
in the progress log):

- Maccarrone et al. 1998, PMID 9822713, [doi 10.1074/jbc.273.48.32332](https://doi.org/10.1074/jbc.273.48.32332):
  "The optimum pH and temperature for AnNH hydrolysis were 9.0 and 37 degreesC". As quoted.
- Shiozaki et al. 2014, PMID 24744226, [doi 10.1007/s10695-014-9940-9](https://doi.org/10.1007/s10695-014-9940-9):
  "Optimal pH of medaka neu4 sialidase was 4.6". As quoted.
- Bouley et al. 2019, PMID 30830753, [doi 10.1021/acs.biochem.8b01124](https://doi.org/10.1021/acs.biochem.8b01124):
  "exclusively at a neutral pH (between 6.5 and 8.0)". As quoted.
- Giancaspero et al. 2013, PMID 23946482, [doi 10.1074/jbc.M113.500066](https://doi.org/10.1074/jbc.M113.500066):
  as quoted; rat liver nuclei.
- Malmstrom and Aberg 1982, PMID 7092807, [doi 10.1042/bj2010489](https://doi.org/10.1042/bj2010489): indexed with
  "Animals" and "Cattle" and without "Humans"; abstract as quoted. The record's warning stands.
- Xu et al. 1995, PMID 7742312, [doi 10.1021/bi00018a011](https://doi.org/10.1021/bi00018a011): the abstract has no
  pH sentence, as the record says.
- Simcikova and Heneberg 2019, PMC6684659,
  [doi 10.1038/s41598-019-47883-1](https://doi.org/10.1038/s41598-019-47883-1), full text: the three quotations of
  the record are there.
- Kurys et al. 1989 (PMID 2925663, no DOI in PubMed); Wu et al. 1993 (PMID 8099587, no DOI in PubMed); Orlacchio et
  al. 2001, PMID 12013588, [doi 10.1007/pl00007827](https://doi.org/10.1007/pl00007827); Yi et al. 2022, PMID
  36048828, [doi 10.1371/journal.pone.0271540](https://doi.org/10.1371/journal.pone.0271540); Reitinger et al. 2009,
  PMID 19478093, [doi 10.1074/jbc.C109.004358](https://doi.org/10.1074/jbc.C109.004358); Leil et al. 2007, PMID
  17875718, [doi 10.1158/0008-5472.CAN-07-0156](https://doi.org/10.1158/0008-5472.CAN-07-0156): fields agree with
  the drafts.
- Full text asked again for PMC1351102, PMC2666589 and PMC1163673: "PMC sent no full text", as the record says.

No page was fetched from the web in this check; no robots rule or human check was met; no permission request was made
or left unanswered; no text addressed to an AI assistant was met; nothing of the owner's went into a request.

## 5. What the fix needs

1. Correct the PLA2G15 sentence in section 12 and the CSV's `width_how_read` to what the text says of each form and
   substrate, and note that the 4.5 is cited in the paper, not presented as measured there (B1).
2. State the tranche's rule as it was applied, add ENPP2 or say why it is out, and correct the transporter list in
   section 2 and question 7 (B2).
3. Set GLB1's `independent_papers` to 1 and the counts to 16 and 13 wherever they appear, and add GLB1 to the
   single-source list (B3).
4. Say in the summary and section 5 that the localisation of 10 of the 29 rests on UniProt alone, and name the
   second sources tried or not tried, in the record and in those CSV rows (B4).
5. Add the fitted dissociation constants of Murtas 2017 to the DAO row and to section 7 as a further way a source
   gives a width, and correct the sentence under Widths in section 12 and question 4 (B5).

The minor findings can be corrected in the same edit; M1 and M2 are for the session to pass to the owner.
