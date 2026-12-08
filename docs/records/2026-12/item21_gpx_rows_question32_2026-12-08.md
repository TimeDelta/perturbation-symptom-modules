# Item 21: the glutathione peroxidase rows of sheet question 32 (MAR02559 and MAR02545), sourced enzyme by enzyme

Pass P10 of the Fable queue, 8 December 2026. Model: Fable 5.2 (`claude-fable-5-2`), research under CLAUDE.md "Models".
This record proposes; it rules nothing. Nothing under `configs/`, no decision row, no code and no diagram was touched.
The rows are in section 7 and, as a file the table's own loader has parsed, in
`item21_gpx_rows_question32_2026-12-08_rows.csv` beside this record. Saved pages are in
`item21_gpx_rows_question32_2026-12-08_pages/`; the progress log is
`fable_queue_1208/P10_gpx_rows.progress.md` in the session's scratch folder.

## 1. What was asked

Decision 9.151's sweep of 24 November 2026 (`docs/records/2026-11/item21_human_gem_sweep_2026-11-24.md`, section 8)
proposed nine rows for three reactions the pinned Human-GEM 2.0.1 writes as a "hydrolysis" of the hydroxy acid:
MAR02559 (15(S)-HpEPE), MAR02545 (5(S)-HpEPE) and MAR01389 (15-HpETrE). Sheet question 32 put the gene rule to the
owner. The owner, 8 December 2026 (as `questions1207/owner_answers_1208.md`, D4, records it): **"option b"**, the gene
rule GPX1 or GPX2 or GPX4, where the sweep had proposed GPX1 or GPX4; and for MAR01389, whose own substrate was not
measured, **"hold out"**: none of its three rows is proposed here.

The task: source each of GPX1, GPX2 and GPX4 on each of the two substrates, two sources where possible, saying
plainly where a gene rests on analogy; confirm the three Ensembl identifiers on two sources; re-read the equation and
name rows against their sources; write the six rows as `configs/human_gem_corrections.csv` would hold them; bring to
the owner anything the sources contradict.

## 2. What the owner should see first

Three things the sources say that the rows of 24 November did not, each recorded in the rows' notes:

1. **GPX2's part is not supported by a measurement above the blank on either substrate.** The one paper that measured
   it (Schwarz et al. 2023) draws GPX2's bars for 5(S)-, 12(S)- and 15(S)-HpEPE in the colour its legend reserves for
   "very low basal changes in NADPH consumption compared to blank values (< two times higher than blank)" (Fig. 4B),
   and in the 15(S)-HpEPE traces (Fig. 3G) the GPX2 curve lies on the blank. UniProt's curators, reading the same
   paper, gave both reactions to GPX1 and GPX4 and **not** to GPX2. What stands for GPX2 is two sentences of the paper
   without a figure, the class reaction, and an analogue from another laboratory (linoleic acid hydroperoxide). The
   sweep's row had said "very low" and quoted "to a certain extent"; the under-twice-the-blank mark and UniProt's
   omission are new. The rows carry the rule the owner ruled, with this stated in the note.
2. **The paper disagrees with itself on 5(S)-HpEPE in a second place.** The sweep recorded that Table 1 names the
   5(S)-HpEPE row with the 15(S) compound's full name. That one is now settled as a copying error (the supplier's
   insert for the order number is the 5(S) compound). But in Fig. S3G, the only traces shown for 5(S)-HpEPE, the curve
   in the blank's colour falls fastest, the GPX2 curve next, then GPX4's, and the GPX1 curve least. The traces are raw
   extinction at unequal enzyme amounts ("10 nM GPX1, 115 nM GPX2 or 120 nM GPX4", the Fig. S3 legend), so GPX1's
   falling less than GPX4's is what Fig. 4's per-milligram activities predict at those amounts, as in Fig. 3G. What
   cannot be squared with Fig. 4 is the blank-coloured trace falling fastest and GPX2's falling faster than both
   others. Either the panel's colours are mislabelled or the traces shown do not show reduction above the blank. The
   paper's text and Fig. 4 are what MAR02545's enzyme row rests on, and no product was identified for this substrate.
3. **No second measurement exists for any of the three enzymes on either substrate** in what five searches found. Every
   enzyme assignment in the six rows rests on Schwarz et al. 2023 alone; the second sources are by analogy and say so.

The questions these raise are in section 8.

## 3. Sources read on 8 December 2026

Citations 1 to 5 are according to PubMed, read through the PubMed connector, with Europe PMC where stated.

1. **Schwarz et al. 2023**, Redox Biol 59:102593, PMID 36608588,
   [doi:10.1016/j.redox.2022.102593](https://doi.org/10.1016/j.redox.2022.102593). Full text PMC9827380 re-read through
   the PubMed connector's full-text tool; figures 3, 4, S3 and S4 read as images from Europe PMC's supplementary-files
   service (`pages/4b709c6539674383.txt`, a zip). **Licence, verified on two routes:** the article's licence element on
   Europe PMC, "© 2023 The Authors ... This is an open access article under the CC BY license
   (http://creativecommons.org/licenses/by/4.0/)" (`pages/8d56eecd738eac04.txt`), and Crossref's record, licence for
   the version of record `http://creativecommons.org/licenses/by/4.0/` from 27 December 2022
   (`pages/2da747c53cdd8ffc.txt`). The PubMed connector's copyright record reads "All rights reserved" for this
   article; that is wrong, as it was for Fenckova et al. 2019. Two of the authors declare shares in the company that
   supplies the recombinant enzymes.
2. **UniProt P07203 (GPX1, entry version 251), P18283 (GPX2, entry version 216), P36969 (GPX4, entry version 236)**,
   flat files of 4 November 2026 read from `rest.uniprot.org` (`pages/7bfac9d00eabc340.txt`, `8caabe40901e204f.txt`,
   `b3fa0d1a42316891.txt`); each file's licence line: "Distributed under the Creative Commons Attribution (CC BY 4.0)
   License". They quote Rhea. Rhea's own site refused the reader by its robots file, so Rhea was read only as UniProt
   quotes it. UniProt cites Schwarz 2023 alone for the two reactions, so it is a curated reading of source 1 and not a
   second source.
3. **Archambault et al. 2018**, PLoS One 13:e0202424, PMID 30118527,
   [doi:10.1371/journal.pone.0202424](https://doi.org/10.1371/journal.pone.0202424), full text PMC6097673 on Europe PMC
   (`pages/f446cdf8d7f5d87a.txt`), CC BY 4.0 read in its licence element. Product and direction for 15-HEPE only.
4. **Powell, Gravel and Gravelle 1995**, J Lipid Res 36:2590-2598, PMID 8847485. Abstract only. Product and direction
   for 5-HEPE only.
5. By analogy, both abstracts only: **Sutherland et al. 2001**, Biochem J 353:91-100, PMID 11115402,
   [doi:10.1042/bj3530091](https://doi.org/10.1042/bj3530091) (GPX1 and GPX4 on 12-HpETE in human platelets and UT7
   cells); **Chu, Doroshow and Esworthy 1993**, J Biol Chem 268:2571-2576, PMID 8428933 (GPX2 on linoleic acid
   hydroperoxide).
6. **Cayman Chemical's product inserts** for items 42210 and 42710 (`pages/154766865dd8499f.pdf`,
   `21e6bfe10e912a39.pdf`), read only to identify the compounds behind the order numbers in Schwarz's Table 1. A
   supplier's sheet, not a measurement.
7. **HGNC REST and Ensembl REST** for the identifiers (section 5), used only to confirm three identifiers.
   **Licences.** HGNC: CC0, as the "HGNC complete set" row of `docs/data_sources.md` holds it, and read again on
   HGNC's licence page on 8 December 2026: "all data is released under the Creative Commons Public Domain (CC0)
   License" (`pages/cb361a81a09f2f5b.html`). Ensembl: its own legal page was refused by robots after a redirect
   (section 9), and the REST service's index states no terms (`pages/7cc479a2111ab69f.html`), so the terms were read
   where the provider also states them, in its paper (Yates et al. 2026, "Ensembl 2026", Nucleic Acids Res
   54(D1):D1053-D1060, PMID 41296548, PMC12807669,
   [doi:10.1093/nar/gkaf1239](https://doi.org/10.1093/nar/gkaf1239), full text on Europe PMC,
   `pages/e52be4507c29388b.txt`, itself CC BY 4.0): "All Ensembl data are made available under the EMBL-EBI Terms of
   Use and software under an Apache 2.0 license", and, under Data availability, "All Ensembl data is made available
   without restriction from our main website (https://www.ensembl.org) ... and programmatically
   (https://rest.ensembl.org, https://beta.ensembl.org/data/graphql)". EMBL-EBI's terms of use ("Last revised: 14th
   October 2026", `pages/f0e32be0b599c812.html`): "EMBL-EBI imposes no additional restriction on the use of the
   contributed data than those provided by the data owner, unless otherwise specified in these Terms of Use" and
   "EMBL-EBI expects attribution". No Creative Commons licence is named for Ensembl's data in what was read.
8. **The pinned model**, `data/raw/Human-GEM/model/Human-GEM.yml`, version 2.0.1, SHA-256 `3b944902…`, and the 2.1.1
   file in the session's scratch (`hg_update/v2.1.1`, SHA-256 `daee00ca…`).

## 4. Each enzyme on each substrate

Activities are read by eye from the bars of Fig. 4 and are approximate; the paper gives no table of them. All are from
one assay in one laboratory: recombinant human enzyme, glutathione-reductase-coupled NADPH consumption, 50 µM
hydroperoxide. The traces of Figs. 3 and S3 were taken at "10 nM GPX1, 115 nM GPX2 or 120 nM GPX4" (both legends), so
they show raw extinction at unequal enzyme amounts, while Fig. 4 gives activity per milligram of enzyme; a trace and
a bar are compared only with those amounts in mind. Taking the three proteins as of similar mass, the bars for
5(S)-HpEPE predict raw slopes in the order GPX4 (120 x 15), GPX1 (10 x 70), GPX2 (115 x 4), blank; for 15(S)-HpEPE
the same order (120 x 19, 10 x 57, 115 x 1), which is what Fig. 3G shows.

| | 15(S)-HpEPE (MAR02559) | 5(S)-HpEPE (MAR02545) |
|---|---|---|
| **GPX1** (ENSG00000233276) | **Measured on this substrate.** About 57 U/mg, solid bar; trace below the blank in Fig. 3G; product 15S-HEPE identified by UPLC-MS/MS (Fig. S4D, 26.5 ng against 4.7 ng from substrate alone). Second source: none on this substrate; Sutherland 2001 by analogy (12-HpETE), abstract only. | **Measured on this substrate**, by NADPH consumption only: about 70 U/mg, solid bar. No product identified. In Fig. S3G (10 nM GPX1) its trace falls least and the blank-coloured trace falls faster than every enzyme's, which the bar cannot be squared with (finding 2). Second source: none on this substrate; Sutherland 2001 by analogy. |
| **GPX4** (ENSG00000167468) | **Measured on this substrate.** About 19 U/mg, solid bar; the steepest trace in Fig. 3G; "Significant differences between GPX2 and GPX4 were only observed for H2O2, CHP, 15S-HpEPE and PCOOH". The text says the product was seen with each isoform; the chromatogram is shown for GPX1 only. Second source: none on this substrate; Sutherland 2001 by analogy. | **Measured on this substrate**, by NADPH consumption only: about 15 U/mg, solid bar. No product identified. In Fig. S3G (120 nM GPX4) its trace falls faster than GPX1's, as the amounts predict, but slower than the GPX2-coloured and the blank-coloured traces (finding 2). Second source: none on this substrate; Sutherland 2001 by analogy. |
| **GPX2** (ENSG00000176153) | **Not supported by a measurement above the blank.** "very low activity was found with GPX2-catalysed reduction of 15S-HpEPE (Fig. 3G)"; the trace lies on the blank; about 1 U/mg, drawn as under twice the blank. For it: "all of them could be reduced to a certain extent by any of the three GPX enzymes", and of the UPLC check, "There was no difference in retention time between the different GPX isoforms and only the amount of the product differed" (no GPX2 chromatogram shown). UniProt does not give GPX2 this reaction. Second source: none; Chu 1993 by analogy (linoleic acid hydroperoxide), abstract only. | **Not supported by a measurement above the blank.** "The activity of GPX2 against all three hydroperoxides derived from eicosapentaenoic acid (5S-, 12S-, and 15S-HpEPE) ... was very low"; about 4 U/mg, drawn as under twice the blank. In Fig. S3G (115 nM GPX2) the GPX2-coloured trace falls faster than GPX1's and GPX4's and slower than the blank-coloured one, which Fig. 4 does not predict (finding 2, not settled). For it: the one general sentence "to a certain extent by any of the three". No product check on this substrate. UniProt does not give GPX2 this reaction. Second source: none; Chu 1993 by analogy, abstract only. |

**UniProt, entry by entry.** RHEA:76707 (15(S)-HpEPE) and RHEA:76699 (5(S)-HpEPE) are on P07203 and P36969, each
"Evidence={ECO:0000269|PubMed:36608588}", "PhysiologicalDirection=left-to-right". P18283 (GPX2) carries, from the same
paper, the class reaction RHEA:19057 and seven specific ones (H2O2, tert-butyl hydroperoxide, cumene hydroperoxide,
13(S)-HpODE, 5(S)-HpETE, 12(R)-HpETE, 15(S)-HpETE) and no hydroperoxide of EPA, eicosadienoate or DHA. That follows
the paper's sentence, "The activity of GPX2 against all three hydroperoxides derived from eicosapentaenoic acid (5S-,
12S-, and 15S-HpEPE) and the hydroperoxides derived from eicosadienoic acid (15S-HpEDE) and docosahexaenoic acid
(17S-HpDHA) was very low", and not the colours of Fig. 4B bar for bar: UniProt's seven are GPX2's solid bars less one,
the 15S-HpEDE bar being drawn solid (about 1.3 U/mg) while UniProt gives GPX2 no eicosadienoate reaction. For the two
EPA substrates of this record the sentence, the pale bars and UniProt's omission agree.

**Where each gene rests on analogy, plainly.** GPX1 and GPX4: on their own substrate, one source, for both reactions;
the 5(S) measurement is the weaker (no product, and finding 2). GPX2: on neither substrate is there a measurement
above the paper's own blank mark; its place in the rule rests on the owner's ruling, on the paper's unshown
statements, and on analogy to substrates GPX2 did reduce (the arachidonate hydroperoxides in the same paper; linoleic
acid hydroperoxide in Chu 1993). The owner held MAR01389 out because its substrate was not measured at all; GPX2's
case here is different in kind (measured, and found under twice the blank) but it is the same question of what a row
may rest on, so it is put to the owner in section 8 and not decided here.

**Not asked, but it bears on what the edge does.** Schwarz: "GPX2 is specifically located in epithelial cells".
UniProt P18283: "Mostly in liver and gastrointestinal tract, not found in heart or kidney"; Chu 1993 found its mRNA
"in human liver and colon, and occasionally in human breast samples, but not other human tissues including kidney,
heart, lung, placenta, or uterus". None of the three names brain. No expression source was read for this pass.

**Searches for a second measurement** (all 8 December 2026): PubMed, glutathione peroxidase with the EPA hydroperoxide
names (2 hits: Sethi 1996, PMID 8759934, and Cepinskas 1994, PMID 8020692, both on air-oxidised lipid mixtures, no
named enzyme on a named hydroperoxide); PubMed, GPX2 with hydroperoxide substrate specificity and fatty acid (3 hits:
Schwarz 2023 and two non-mammalian enzymes); PubMed, the peroxidases with 5-HEPE or 15-HEPE (3 hits, oxylipin
profiling, no enzyme assay); Consensus, two searches of 20 results each (only Schwarz 2023 measures an EPA
hydroperoxide). So absence is reported after five searches on two indexes, not after one.

## 5. The Ensembl identifiers

| Gene | Ensembl id | UniProt flat file | HGNC REST | Ensembl REST |
|---|---|---|---|---|
| GPX1 | ENSG00000233276 | P07203: "Ensembl; ...; ENSG00000233276.9", "HGNC; HGNC:4553; GPX1" | HGNC:4553, Approved, ensembl_gene_id ENSG00000233276, UniProt P07203 | display_name GPX1, protein_coding, chromosome 3 |
| GPX2 | ENSG00000176153 | P18283: "ENSG00000176153.13", "HGNC:4554; GPX2" | HGNC:4554, Approved, ENSG00000176153, P18283 | display_name GPX2, protein_coding, chromosome 14 |
| GPX4 | ENSG00000167468 | P36969: "ENSG00000167468.20", "HGNC:4556; GPX4" | HGNC:4556, Approved, ENSG00000167468, P36969 | display_name GPX4, protein_coding, chromosome 19 |

All three agree on all three sources (`pages/a7f974f87b6f2799.txt`, `eddd3132a9f125ef.txt`, `8eeec6f58f33411f.txt`
for HGNC; `4d143c26b8842f4d.txt`, `2a494596098ad277.txt`, `f9054987c9009c4c.txt` for Ensembl). The rule is written in
ascending order of identifier, as the accepted rows of MAR02560 and MAR02571 write theirs:
`ENSG00000167468 or ENSG00000176153 or ENSG00000233276`. UniProt's flat files cite gene versions .9, .13 and .20; the
stable identifiers are what the rule holds. The licences of the three services are in section 3 (UniProt CC BY 4.0,
HGNC CC0, Ensembl under EMBL-EBI's terms of use).

## 6. The equation and name rows, re-read

**Pinned values**, re-read in the 2.0.1 file: MAR02559 "15(S)-HEPE hydrolysis", `MAM00376c + MAM02040c <=> MAM00379c
+ 2 MAM02039c`, no gene rule; MAR02545 "5(S)-HEPE hydrolysis", `MAM01039c + MAM02040c <=> MAM01041c + 2 MAM02039c`, no
gene rule. Both as the rows of 24 November hold them. Version 2.1.1 holds both unchanged.

**Species.** MAM00379c 15(S)-HpEPE and MAM01041c 5(S)-HpEPE (C20H29O4, −1); MAM00376c 15(S)-HEPE and MAM01039c
5(S)-HEPE (C20H29O3, −1); MAM02026c GSH (C10H16N3O6S, −1); MAM02027c GSSG (C20H30N6O12S2, −2); MAM02040c water.

**The corrected equations balance**: hydroperoxide + 2 GSH → hydroxy acid + GSSG + H2O is C40 H61 N6 O16 S2 at charge
−3 on each side. The stoichiometry is Rhea's as UniProt quotes it (RHEA:76707, RHEA:76699) and the pinned model's own
form for the arachidonate twin (MAR00960, one-way).

**Direction and product.** 15-HEPE: Schwarz identified it as the product of the GPX1 reaction; Archambault 2018 (another
laboratory) shows it is what human neutrophils and eosinophils make from EPA; the quotation in the row is verbatim but
for one Greek letter (the paper prints "dihomo-γ-linolenic acid"; the table is ASCII throughout, so the row spells
"gamma", and its cell now says so), and that paper names no reductant (it contains neither "peroxidase" nor
"glutathione"). 5-HEPE: not identified in Schwarz;
Powell 1995's abstract (another laboratory) has it as what human neutrophils make from EPA; both quotations in the row
are verbatim; still an abstract.

**Names.** "Glutathione: 15(S)-HpEPE oxidoreductase" and "Glutathione: 5(S)-HpEPE oxidoreductase" follow the pinned
model's "Glutathione: 5-HPETE oxidoreductase" (MAR00960) and "Glutathione: 15-HPETE oxidoreductase" (MAR00988) and
the accepted "Glutathione: 15(R)-HpEPE oxidoreductase" (MAR02560).

**Corrections to the 24 November rows carried into the new ones**: the licence of source 1 is now stated; the Table 1
discrepancy is settled by the supplier's insert; the Fig. S3G discrepancy is added; UniProt's reading is stated for
GPX2 as well as for GPX1 and GPX4; the second-source cell of the gene-rule rows names the searches made and the two
analogues read (the 24 November cell said Sutherland 2001 "was not read"; its abstract now is, its full text is not:
section 9).

**Checked mechanically.** The six rows, appended to a copy of `configs/human_gem_corrections.csv` in scratch, parse
with `read_human_gem_corrections` and apply to the pinned SBML with `correct_sbml_text` without a stale-value error:
both reactions come out one-way with the corrected equation, the new name and the three genes. This is a format
check, not a build.

## 7. The six proposed rows

As `configs/human_gem_corrections.csv` would hold them (nine columns: kind, row_id, column, pinned_value,
corrected_value, source_1, source_2, ruling, note). The file `item21_gpx_rows_question32_2026-12-08_rows.csv` is the
authoritative copy, written with a CSV writer; the block below is that file's six data lines.

```csv
reaction_equation,MAR02559,equation,MAM00376c + MAM02040c <=> MAM00379c + 2 MAM02039c,MAM00379c + 2 MAM02026c -> MAM00376c + MAM02027c + MAM02040c,"Schwarz et al. 2023, Redox Biol 59:102593, PMID 36608588, doi 10.1016/j.redox.2022.102593 (CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref; full text PMC9827380 read through the PubMed connector 24 November and again 8 December 2026, and Figs. 3, 4, S3 and S4 read on 8 December 2026 from Europe PMC's supplementary-files service; recombinant human GPX1, GPX2 and GPX4, glutathione-reductase-coupled NADPH assay, each hydroperoxide at 50 uM): 15(S)-HpEPE (Table 1, Cayman 42710) was a substrate; ""both GPX1 and GPX4 were able to reduce these five substrates, and GPX1 again showed higher efficiency"" (the five: 5S-, 12S- and 15S-HpEPE, 15S-HpEDE, 17S-HpDHA); the product was identified: ""the corresponding monohydroxylated fatty acids of 9S-HpODE, 13S-HpODE, 12-HpETE, 15S-HpEPE, and 17S-HpDHA were quantified by UPLC ... For 12-HETE, 15-HEPE, and 17-HDHA, only one specific peak was detectable"" (Fig. S4D, GPX1 reaction: 26.5 ng of 15S-HEPE against 4.7 ng from the substrate alone). UniProt P07203 GPX1 (entry version 251) and P36969 GPX4 (entry version 236), flat files read 8 December 2026, carry the reaction as RHEA:76707, ""(15S)-hydroperoxy-(5Z,8Z,11Z,13E,17Z)-eicosapentaenoate + 2 glutathione = (15S)-hydroxy-(5Z,8Z,11Z,13E,17Z)-eicosapentaenoate + glutathione disulfide + H2O"", PhysiologicalDirection left-to-right, on the evidence of this paper alone, so UniProt and Rhea are a curated reading of source_1 and not a second source","Archambault et al. 2018, PLoS One 13:e0202424, PMID 30118527 (another laboratory; full text XML PMC6097673 read on Europe PMC 24 November and again 8 December 2026, CC BY 4.0): ""The treatment of neutrophils and eosinophils with linoleic acid, dihomo-gamma-linolenic acid, arachidonic acid, eicosapentaenoic acid, docosahexaenoic acid and arachidonyl-ethanolamide, led to the synthesis of 13-HODE, 15-HETrE, 15-HETE, 15-HEPE, 14-HDHA/17-HDHA, and 15-hydroxy-AEA"" (verbatim but for one Greek letter: the paper prints it in ""dihomo-gamma-linolenic acid"", where this table, ASCII throughout, spells ""gamma""): the hydroxy acid is what human cells make from EPA through a 15-lipoxygenase, so it is the product of the step and not its substrate. The paper does not discuss the hydroperoxide or its reductant (searched for hydroperox, peroxidase, glutathione); the reductant rests on source_1","Question 32 (the owner, 8 December 2026: ""option b"", the gene rule GPX1 or GPX2 or GPX4; and for MAR01389 ""hold out"", so none of its three rows is proposed)","Exact substrate measured, product identified by UPLC-MS/MS. The equation balances on the pinned formulas and charges (C40 H61 N6 O16 S2, charge -3 on each side). Upstream rewrote this reaction the same way on its develop branch (issue #1173, pull request #1177, in no release as of 24 November 2026), citing RHEA:76707 and grading it ""moderate: Rhea of an analogue substrate""; RHEA:76707 is this substrate, not an analogue. In the pinned model the hydroperoxide is made by MAR02558 (from 15(R)-HpEPE) and this reaction is its only link to the hydroxy acid, written reversible with the hydroxy acid as nominal substrate, +2 in charge, so the graph's edges run from product to precursor. Human-GEM 2.1.1 still holds the pinned equation (re-read 8 December 2026)."
reaction_gene_rule,MAR02559,gene_reaction_rule,,ENSG00000167468 or ENSG00000176153 or ENSG00000233276,"Schwarz et al. 2023, Redox Biol 59:102593, PMID 36608588, doi 10.1016/j.redox.2022.102593 (CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref; full text PMC9827380 read through the PubMed connector 24 November and again 8 December 2026, and Figs. 3, 4, S3 and S4 read on 8 December 2026 from Europe PMC's supplementary-files service; recombinant human GPX1, GPX2 and GPX4, glutathione-reductase-coupled NADPH assay, each hydroperoxide at 50 uM), enzyme by enzyme on 15(S)-HpEPE (Table 1, Cayman 42710). GPX1 and GPX4: ""both GPX1 and GPX4 were able to reduce these five substrates, and GPX1 again showed higher efficiency""; Fig. 4, read by eye from the bars: GPX1 about 57 and GPX4 about 19 U/mg, both drawn solid; Fig. 3G: the GPX4 and GPX1 traces fall below the blank. GPX2: ""very low activity was found with GPX2-catalysed reduction of 15S-HpEPE (Fig. 3G)""; Fig. 3G: the GPX2 trace lies on the blank; Fig. 4B: about 1 U/mg, drawn in the transparent colour the legend defines as ""very low basal changes in NADPH consumption compared to blank values (< two times higher than blank)""; and ""Significant differences between GPX2 and GPX4 were only observed for H2O2, CHP, 15S-HpEPE and PCOOH"". For GPX2 the paper offers two sentences and no figure: ""all of them could be reduced to a certain extent by any of the three GPX enzymes"" (Discussion, of the 16 hydroperoxides other than PCOOH), and, of the UPLC check that included 15S-HpEPE, ""There was no difference in retention time between the different GPX isoforms and only the amount of the product differed"" (chromatograms shown for GPX1 only)","None independent on this substrate: the searches of 8 December 2026 (three PubMed, two Consensus) found no second measurement of any glutathione peroxidase on an EPA hydroperoxide. BY ANALOGY ONLY, from other laboratories, both read as ABSTRACTS: Sutherland et al. 2001, Biochem J 353:91-100, PMID 11115402 (human platelets and UT7 cells, 12-HpETE): ""In selenium-deficient UT7 cells, which were devoid of GPx-1 but not of PHGPx, the reduction of 12-HPETE was retained, albeit with a lower rate than in control cells containing GPx-1"", for GPX1 and GPX4; and Chu, Doroshow and Esworthy 1993, J Biol Chem 268:2571-2576, PMID 8428933 (GPX2 expressed in MCF-7 cells): ""Similar substrate specificities are found for GSHPx-1 and GSHPx-GI; they both catalyze the reduction of H2O2, tert-butyl hydroperoxide, cumene hydroperoxide, and linoleic acid hydroperoxide with glutathione"", for GPX2. Curated reading of source_1, not a second source: UniProt gives this reaction to GPX1 (P07203) and GPX4 (P36969) and NOT to GPX2 (P18283, entry version 216, flat file read 8 December 2026), whose fatty-acid reactions stop at 13(S)-HpODE, 5(S)-HpETE, 12(R)-HpETE and 15(S)-HpETE with the class reaction RHEA:19057","Question 32 (the owner, 8 December 2026: ""option b"", the gene rule GPX1 or GPX2 or GPX4; and for MAR01389 ""hold out"", so none of its three rows is proposed)","Rests on one source (CLAUDE.md, manual curation). GPX1 and GPX4 were measured reducing this substrate. GPX2'S PART IS NOT SUPPORTED BY A MEASUREMENT ABOVE THE BLANK ON THIS SUBSTRATE: source_1's own figures put it under twice the blank, and UniProt's curators, reading the same paper, did not give GPX2 this reaction; it is in the rule on the owner's ruling of option b, on the paper's two sentences quoted in source_1 and on the class reaction. Identifiers, each confirmed on three sources read 8 December 2026: ENSG00000233276 = GPX1 (HGNC:4553, UniProt P07203), ENSG00000176153 = GPX2 (HGNC:4554, UniProt P18283), ENSG00000167468 = GPX4 (HGNC:4556, UniProt P36969), on the UniProt flat files, HGNC REST and Ensembl REST. A ruling here is not precedent for MAR02560 and MAR02571 (CLAUDE.md, related decisions are decided one by one), which carry the nine-gene rule of MAR00988; the difference is recorded so the rows can be read together."
reaction_name,MAR02559,name,15(S)-HEPE hydrolysis,Glutathione: 15(S)-HpEPE oxidoreductase,"Schwarz et al. 2023, Redox Biol 59:102593, PMID 36608588, doi 10.1016/j.redox.2022.102593 (CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref; full text PMC9827380 read through the PubMed connector 24 November and again 8 December 2026, and Figs. 3, 4, S3 and S4 read on 8 December 2026 from Europe PMC's supplementary-files service; recombinant human GPX1, GPX2 and GPX4, glutathione-reductase-coupled NADPH assay, each hydroperoxide at 50 uM): 15(S)-HpEPE (Table 1, Cayman 42710) was a substrate; ""both GPX1 and GPX4 were able to reduce these five substrates, and GPX1 again showed higher efficiency"" (the five: 5S-, 12S- and 15S-HpEPE, 15S-HpEDE, 17S-HpDHA); the product was identified: ""the corresponding monohydroxylated fatty acids of 9S-HpODE, 13S-HpODE, 12-HpETE, 15S-HpEPE, and 17S-HpDHA were quantified by UPLC ... For 12-HETE, 15-HEPE, and 17-HDHA, only one specific peak was detectable"" (Fig. S4D, GPX1 reaction: 26.5 ng of 15S-HEPE against 4.7 ng from the substrate alone). UniProt P07203 GPX1 (entry version 251) and P36969 GPX4 (entry version 236), flat files read 8 December 2026, carry the reaction as RHEA:76707, ""(15S)-hydroperoxy-(5Z,8Z,11Z,13E,17Z)-eicosapentaenoate + 2 glutathione = (15S)-hydroxy-(5Z,8Z,11Z,13E,17Z)-eicosapentaenoate + glutathione disulfide + H2O"", PhysiologicalDirection left-to-right, on the evidence of this paper alone, so UniProt and Rhea are a curated reading of source_1 and not a second source","Archambault et al. 2018, PLoS One 13:e0202424, PMID 30118527 (another laboratory; full text XML PMC6097673 read on Europe PMC 24 November and again 8 December 2026, CC BY 4.0): ""The treatment of neutrophils and eosinophils with linoleic acid, dihomo-gamma-linolenic acid, arachidonic acid, eicosapentaenoic acid, docosahexaenoic acid and arachidonyl-ethanolamide, led to the synthesis of 13-HODE, 15-HETrE, 15-HETE, 15-HEPE, 14-HDHA/17-HDHA, and 15-hydroxy-AEA"" (verbatim but for one Greek letter: the paper prints it in ""dihomo-gamma-linolenic acid"", where this table, ASCII throughout, spells ""gamma""): the hydroxy acid is what human cells make from EPA through a 15-lipoxygenase, so it is the product of the step and not its substrate. The paper does not discuss the hydroperoxide or its reductant (searched for hydroperox, peroxidase, glutathione); the reductant rests on source_1","Question 32 (the owner, 8 December 2026: ""option b"", the gene rule GPX1 or GPX2 or GPX4; and for MAR01389 ""hold out"", so none of its three rows is proposed)","No water is split; the name follows MAR00960 and MAR00988, as the accepted MAR02560 row does"
reaction_equation,MAR02545,equation,MAM01039c + MAM02040c <=> MAM01041c + 2 MAM02039c,MAM01041c + 2 MAM02026c -> MAM01039c + MAM02027c + MAM02040c,"Schwarz et al. 2023, Redox Biol 59:102593, PMID 36608588, doi 10.1016/j.redox.2022.102593 (CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref; full text PMC9827380 read through the PubMed connector 24 November and again 8 December 2026, and Figs. 3, 4, S3 and S4 read on 8 December 2026 from Europe PMC's supplementary-files service; recombinant human GPX1, GPX2 and GPX4, glutathione-reductase-coupled NADPH assay, each hydroperoxide at 50 uM): 5(S)-HpEPE (Table 1, Cayman 42210) was a substrate; ""both GPX1 and GPX4 were able to reduce these five substrates, and GPX1 again showed higher efficiency"" (the five: 5S-, 12S- and 15S-HpEPE, 15S-HpEDE, 17S-HpDHA). The measurement is NADPH consumption; 5-HEPE was NOT among the products confirmed by UPLC (those were 9- and 13-HODE, 12-HETE, 15-HEPE, 17-HDHA). UniProt P07203 GPX1 (entry version 251) and P36969 GPX4 (entry version 236), flat files read 8 December 2026, carry the reaction as RHEA:76699, ""(5S)-hydroperoxy-(6E,8Z,11Z,14Z,17Z)-eicosapentaenoate + 2 glutathione = (5S)-hydroxy-(6E,8Z,11Z,14Z,17Z)-eicosapentaenoate + glutathione disulfide + H2O"", PhysiologicalDirection left-to-right, on the evidence of this paper alone, so UniProt and Rhea are a curated reading of source_1 and not a second source","Powell, Gravel and Gravelle 1995, J Lipid Res 36:2590-2598, PMID 8847485 (another laboratory; ABSTRACT ONLY, PubMed record re-read through the PubMed connector 8 December 2026, no PMC full text): ""The two major eicosanoids formed by neutrophils incubated with EPA in the presence of A23187 were 5-hydroxy-6,8,11,14,17-eicosapentaenoic acid (5-HEPE) and 5-oxo-EPE""; ""5-oxo-EPE is readily formed from EPA via 5-HEPE"": the hydroxy acid is what human neutrophils make from EPA, downstream of the 5-lipoxygenase, so it is the product of the step. The abstract names neither the hydroperoxide nor its reductant; the reductant rests on source_1","Question 32 (the owner, 8 December 2026: ""option b"", the gene rule GPX1 or GPX2 or GPX4; and for MAR01389 ""hold out"", so none of its three rows is proposed)","TWO DISCREPANCIES in source_1 on this substrate. (1) Its Table 1 gives the row abbreviated 5(S)-HpEPE the full name ""15S-hydroperoxy-5Z,8Z,11Z,13E,17Z-eicosapentaenoic acid"", the same name as the 15(S)-HpEPE row; the order number settles it: Cayman's insert for item 42210 (read 8 December 2026) reads ""5(S)-HpEPE ... Formal Name: 5S-hydroperoxy-6E,8Z,11Z,14Z,17Z-eicosapentaenoic acid"", so the name in the table is a copying error. (2) NOT SETTLED: in Fig. S3G, the only traces shown for 5S-HpEPE, the curve in the blank's colour falls fastest (about 0.99 to 0.77 in 5 min), the GPX2 curve next, then GPX4's, and the GPX1 curve least. The traces are raw extinction at unequal enzyme amounts, ""10 nM GPX1, 115 nM GPX2 or 120 nM GPX4"" (the Fig. S3 legend), so a GPX1 trace that falls less than GPX4's is what Fig. 4's per-milligram activities (GPX1 about 70, GPX4 about 15, GPX2 about 4 U/mg) predict at those amounts, as in Fig. 3G for 15S-HpEPE. What cannot be squared with Fig. 4 is the blank-coloured trace falling fastest and GPX2's falling faster than GPX1's and GPX4's; either the panel's colours are mislabelled or the traces shown do not show reduction above the blank. The text and Fig. 4 are what the row rests on. The equation balances on the pinned formulas and charges (C40 H61 N6 O16 S2, charge -3 on each side). Not on upstream's develop branch as of 24 November 2026: issue #1173 names MAR02545 among those ""left for the bile-acid and eicosanoid curation"". The pinned model writes the arachidonate twin this way already (MAR00960, 5(S)-HPETE + 2 GSH -> 5(S)-HETE + GSSG + H2O, one-way). In the pinned model the hydroperoxide is made by MAR02544 (ALOX5) and this reaction is its only link to the hydroxy acid, written reversible with the hydroxy acid as nominal substrate, +2 in charge, so the graph's edges run from product to precursor. Human-GEM 2.1.1 still holds the pinned equation (re-read 8 December 2026)."
reaction_gene_rule,MAR02545,gene_reaction_rule,,ENSG00000167468 or ENSG00000176153 or ENSG00000233276,"Schwarz et al. 2023, Redox Biol 59:102593, PMID 36608588, doi 10.1016/j.redox.2022.102593 (CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref; full text PMC9827380 read through the PubMed connector 24 November and again 8 December 2026, and Figs. 3, 4, S3 and S4 read on 8 December 2026 from Europe PMC's supplementary-files service; recombinant human GPX1, GPX2 and GPX4, glutathione-reductase-coupled NADPH assay, each hydroperoxide at 50 uM), enzyme by enzyme on 5(S)-HpEPE (Table 1, Cayman 42210). GPX1 and GPX4: ""both GPX1 and GPX4 were able to reduce these five substrates, and GPX1 again showed higher efficiency""; Fig. 4, read by eye from the bars: GPX1 about 70 and GPX4 about 15 U/mg, both drawn solid. GPX2: ""The activity of GPX2 against all three hydroperoxides derived from eicosapentaenoic acid (5S-, 12S-, and 15S-HpEPE) ... was very low""; Fig. 4B: about 4 U/mg, drawn in the transparent colour the legend defines as ""very low basal changes in NADPH consumption compared to blank values (< two times higher than blank)"". For GPX2 on this substrate the paper offers one general sentence: ""all of them could be reduced to a certain extent by any of the three GPX enzymes"" (Discussion, of the 16 hydroperoxides other than PCOOH). No product was identified for this substrate with any enzyme","None independent on this substrate: the searches of 8 December 2026 (three PubMed, two Consensus) found no second measurement of any glutathione peroxidase on an EPA hydroperoxide. BY ANALOGY ONLY, from other laboratories, both read as ABSTRACTS: Sutherland et al. 2001, Biochem J 353:91-100, PMID 11115402 (human platelets and UT7 cells, 12-HpETE): ""In selenium-deficient UT7 cells, which were devoid of GPx-1 but not of PHGPx, the reduction of 12-HPETE was retained, albeit with a lower rate than in control cells containing GPx-1"", for GPX1 and GPX4; and Chu, Doroshow and Esworthy 1993, J Biol Chem 268:2571-2576, PMID 8428933 (GPX2 expressed in MCF-7 cells): ""Similar substrate specificities are found for GSHPx-1 and GSHPx-GI; they both catalyze the reduction of H2O2, tert-butyl hydroperoxide, cumene hydroperoxide, and linoleic acid hydroperoxide with glutathione"", for GPX2. Curated reading of source_1, not a second source: UniProt gives this reaction to GPX1 (P07203) and GPX4 (P36969) and NOT to GPX2 (P18283, entry version 216, flat file read 8 December 2026), whose fatty-acid reactions stop at 13(S)-HpODE, 5(S)-HpETE, 12(R)-HpETE and 15(S)-HpETE with the class reaction RHEA:19057","Question 32 (the owner, 8 December 2026: ""option b"", the gene rule GPX1 or GPX2 or GPX4; and for MAR01389 ""hold out"", so none of its three rows is proposed)","Rests on one source (CLAUDE.md, manual curation), and that source disagrees with itself on this substrate: TWO DISCREPANCIES in source_1 on this substrate. (1) Its Table 1 gives the row abbreviated 5(S)-HpEPE the full name ""15S-hydroperoxy-5Z,8Z,11Z,13E,17Z-eicosapentaenoic acid"", the same name as the 15(S)-HpEPE row; the order number settles it: Cayman's insert for item 42210 (read 8 December 2026) reads ""5(S)-HpEPE ... Formal Name: 5S-hydroperoxy-6E,8Z,11Z,14Z,17Z-eicosapentaenoic acid"", so the name in the table is a copying error. (2) NOT SETTLED: in Fig. S3G, the only traces shown for 5S-HpEPE, the curve in the blank's colour falls fastest (about 0.99 to 0.77 in 5 min), the GPX2 curve next, then GPX4's, and the GPX1 curve least. The traces are raw extinction at unequal enzyme amounts, ""10 nM GPX1, 115 nM GPX2 or 120 nM GPX4"" (the Fig. S3 legend), so a GPX1 trace that falls less than GPX4's is what Fig. 4's per-milligram activities (GPX1 about 70, GPX4 about 15, GPX2 about 4 U/mg) predict at those amounts, as in Fig. 3G for 15S-HpEPE. What cannot be squared with Fig. 4 is the blank-coloured trace falling fastest and GPX2's falling faster than GPX1's and GPX4's; either the panel's colours are mislabelled or the traces shown do not show reduction above the blank. The text and Fig. 4 are what the row rests on. GPX1 and GPX4 rest on the text and Fig. 4. GPX2'S PART IS NOT SUPPORTED BY A MEASUREMENT ABOVE THE BLANK ON THIS SUBSTRATE: source_1's Fig. 4B puts it under twice the blank, no product was identified, and UniProt's curators, reading the same paper, did not give GPX2 this reaction; it is in the rule on the owner's ruling of option b, on the one general sentence quoted in source_1 and on the class reaction. Identifiers, each confirmed on three sources read 8 December 2026: ENSG00000233276 = GPX1 (HGNC:4553, UniProt P07203), ENSG00000176153 = GPX2 (HGNC:4554, UniProt P18283), ENSG00000167468 = GPX4 (HGNC:4556, UniProt P36969), on the UniProt flat files, HGNC REST and Ensembl REST. A ruling here is not precedent for MAR02560 and MAR02571 (CLAUDE.md, related decisions are decided one by one), which carry the nine-gene rule of MAR00988; the difference is recorded so the rows can be read together."
reaction_name,MAR02545,name,5(S)-HEPE hydrolysis,Glutathione: 5(S)-HpEPE oxidoreductase,"Schwarz et al. 2023, Redox Biol 59:102593, PMID 36608588, doi 10.1016/j.redox.2022.102593 (CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref; full text PMC9827380 read through the PubMed connector 24 November and again 8 December 2026, and Figs. 3, 4, S3 and S4 read on 8 December 2026 from Europe PMC's supplementary-files service; recombinant human GPX1, GPX2 and GPX4, glutathione-reductase-coupled NADPH assay, each hydroperoxide at 50 uM): 5(S)-HpEPE (Table 1, Cayman 42210) was a substrate; ""both GPX1 and GPX4 were able to reduce these five substrates, and GPX1 again showed higher efficiency"" (the five: 5S-, 12S- and 15S-HpEPE, 15S-HpEDE, 17S-HpDHA). The measurement is NADPH consumption; 5-HEPE was NOT among the products confirmed by UPLC (those were 9- and 13-HODE, 12-HETE, 15-HEPE, 17-HDHA). UniProt P07203 GPX1 (entry version 251) and P36969 GPX4 (entry version 236), flat files read 8 December 2026, carry the reaction as RHEA:76699, ""(5S)-hydroperoxy-(6E,8Z,11Z,14Z,17Z)-eicosapentaenoate + 2 glutathione = (5S)-hydroxy-(6E,8Z,11Z,14Z,17Z)-eicosapentaenoate + glutathione disulfide + H2O"", PhysiologicalDirection left-to-right, on the evidence of this paper alone, so UniProt and Rhea are a curated reading of source_1 and not a second source","Powell, Gravel and Gravelle 1995, J Lipid Res 36:2590-2598, PMID 8847485 (another laboratory; ABSTRACT ONLY, PubMed record re-read through the PubMed connector 8 December 2026, no PMC full text): ""The two major eicosanoids formed by neutrophils incubated with EPA in the presence of A23187 were 5-hydroxy-6,8,11,14,17-eicosapentaenoic acid (5-HEPE) and 5-oxo-EPE""; ""5-oxo-EPE is readily formed from EPA via 5-HEPE"": the hydroxy acid is what human neutrophils make from EPA, downstream of the 5-lipoxygenase, so it is the product of the step. The abstract names neither the hydroperoxide nor its reductant; the reductant rests on source_1","Question 32 (the owner, 8 December 2026: ""option b"", the gene rule GPX1 or GPX2 or GPX4; and for MAR01389 ""hold out"", so none of its three rows is proposed)","No water is split; the name follows MAR00960 and MAR00988, as the accepted MAR02560 row does"
```

The `ruling` cell repeats the owner's words as the session's record of 8 December gives them. That record is the
session's reading and was not yet on `main` when this pass ran; the cell should be checked against the row as it
lands.

## 8. Questions for the owner

1. **GPX2 in these two rules.** The ruling is option b and the rows carry it. The sources now show GPX2's reading on
   both substrates is under the paper's own twice-the-blank mark, and UniProt left GPX2 off both reactions. Options
   the sources support: (a) keep option b as ruled, with the note the rows carry; (b) GPX1 or GPX4 for both
   reactions, the sweep's original proposal, which is what was measured above the blank and what UniProt holds;
   (c) keep GPX2 on MAR02559 only, where the paper at least says the product was seen with each isoform, and not on
   MAR02545, where nothing but the general sentence speaks for it. Each reaction is its own decision.
2. **MAR02545 at all.** Its enzyme row rests on one paper whose only traces for this substrate cannot be squared with
   its bar chart (the blank-coloured trace falls fastest and GPX2's faster than GPX1's and GPX4's; finding 2), with no
   product identified. Options: (a) propose it as written, the discrepancy in the note; (b) hold
   MAR02545's gene-rule row, or all three of its rows, until the figure is explained or a second measurement is found;
   the equation and name rows could stand without the gene rule, since the direction rests on Powell 1995 and on the
   pinned model's own arachidonate twin, but then the reaction would be one-way with no enzyme. A question to the
   paper's corresponding author about Fig. S3G would settle it and is the owner's to send, not a session's.
3. **Whether MAR02560 and MAR02571 should be read again beside these.** They carry the nine-gene rule by analogy to
   the 15(S) substrate; six of those genes have no measurement on any EPA hydroperoxide in anything read, and GPX2's
   measurement on the 15(S) analogue is the under-twice-the-blank one. Not a precedent either way; recorded so the
   rows can be read together.
4. **The route to the figures.** `europepmc.org`'s robots file refused the figure addresses and the reader left them
   unread. The same provider's documented REST service on `www.ebi.ac.uk` (the supplementary-files call) is allowed by
   that host's robots file and returned the figures. This pass read that as the provider's programmatic service, which
   CLAUDE.md prefers, and not as a mirror; if the owner reads it otherwise, findings 1 and 2 rest on figures that
   should not have been opened, and the text-only evidence for them is: "very low" (twice), the Fig. 4 legend's
   definition of the transparent bars, and UniProt's omission. The rows depend on the route as the findings do: the
   `source_1` cell of all six rows names Figs. 3, 4, S3 and S4 as read; the `source_1` cells of the two gene-rule rows
   give values read from Fig. 3G and Fig. 4, and those of the MAR02559 equation and name rows the Fig. S4D amounts;
   the `note` cells of the two gene-rule rows and of the MAR02545 equation row rest on Fig. 4B and Fig. S3G. If the
   owner reads the route as closed, those cells are reworded to the text-only evidence before the rows are used.

## 9. What was refused, what was not done

- **Refused by robots, respected:** `europepmc.org/articles/PMC9827380/bin/*.jpg` (four figure addresses);
  `ars.els-cdn.com` (one figure address); `www.rhea-db.org` (a query for the two Rhea records);
  `europepmc.org/articles/PMC1221546?pdf=render` (Sutherland 2001's PDF). **Refused by the site (HTTP 403 after a
  redirect):** `doi.org/10.1042/bj3530091` to `portlandpress.com`.
- **Sutherland et al. 2001's full text was not read.** The PubMed connector returned no full text for PMC1221546 ("Some
  publishers do not let PMC give out their full text as XML"); Europe PMC's full-text XML call answered HTTP 500 and
  then timed out, both transient and retried once; Europe PMC lists the article as not open access; the two addresses
  above refused. Its abstract was read. It is an analogue only, so nothing in the rows rests on its full text.
- **Powell 1995 and Chu 1993 are abstracts only.** No full-text route was tried for them in this pass.
- **Figure values are read by eye** from bar charts; the paper publishes no numbers for the HpEPE bars. The colour
  order in Fig. S3G was checked by pixel colour along three columns of the image.
- **Upstream's develop branch was not re-read**; the rows' statements about issue #1173 and pull request #1177 (and
  the "moderate" grade quoted from it) are dated 24 November 2026 and are carried from the sweep unchecked. The check
  could not re-read them, and the fix round tried again on 8 December 2026: GitHub access to that repository is not
  enabled in the session, and `github.com/SysBioChalmers/Human-GEM/issues/1173` and `/pull/1177` answered the reader
  HTTP 403, a refusal, respected.
- **Ensembl's own legal page was refused by robots**: `www.ensembl.org/info/about/legal/disclaimer.html` redirects to
  `jun2026.archive.ensembl.org`, whose robots file disallows the address. The terms were read on the provider's paper
  and on EMBL-EBI's terms page instead (section 3, source 7).
- **For the session at filing.** None of the five papers of section 3 (PMIDs 36608588, 30118527, 8847485, 11115402,
  8428933), nor the Ensembl paper cited for the licence (PMID 41296548), has an entry in `docs/references.bib` on
  `origin/main`; building the entries is research and is left to the session's Fable pass for them. The record, its
  rows file and its pages folder are not yet in `configs/documentation_registry.json`. The `ruling` cell waits on the
  owner's confirmation of the session's reading (end of section 7). This pass edits none of those files.
- **No expression source was read** for GPX2 in brain.
- No permission request went unanswered. No text addressed to an AI assistant was met on any page.
- Nothing of the owner's went into any request.

## Corrections after the check (8 December 2026)

The independent check (`item21_gpx_rows_question32_2026-12-08.check.md`) found the record sound, with seven minor
points. Each was re-checked against its source and applied here in place; none is disputed. The fix round ran on Fable
5.2 (`claude-fable-5-2`); its log is `item21_gpx_rows_question32_2026-12-08.fix.progress.md` beside this record, and
the record and rows as they stood before it are in the session's scratch folder (`fable_queue_1208/P10_round2_prefix/`).
No conclusion, row value, gene rule or question's options changed; four row cells changed wording.

1. **Finding 1 (the Archambault quotation).** Re-read: `pages/f446cdf8d7f5d87a.txt` prints "dihomo-γ-linolenic acid".
   Section 6 now says the quotation is verbatim but for that Greek letter, and the `source_2` cell of the MAR02559
   equation and name rows says so after the quotation. The spelling "gamma" stays, the table being ASCII throughout
   (`configs/human_gem_corrections.csv` holds no non-ASCII character).
2. **Finding 2 (UniProt and the bars of Fig. 4B).** Re-read: Fig. 4B from the saved zip (`pages/4b709c6539674383.txt`)
   and UniProt P18283 (`pages/8caabe40901e204f.txt`). GPX2's 15S-HpEDE bar is solid and UniProt gives GPX2 no
   eicosadienoate reaction, so "That matches the paper's solid and transparent bars for GPX2" was not exact. Section 4
   now says UniProt's omissions follow the paper's "very low" sentence, quoted, and names the one bar that differs.
3. **Finding 3 (Fig. S3G and the enzyme amounts).** Re-read: the Fig. S3 and Fig. 3 legends in
   `pages/8d56eecd738eac04.txt` ("10 nM GPX1, 115 nM GPX2 or 120 nM GPX4 (48 nM GPX4 for PCOOH) were used to measure
   NADPH consumption") and panel G of Fig. S3 from the zip (blank-coloured trace fastest, then GPX2's, GPX4's, GPX1's).
   The record had called GPX1's trace falling least "the reverse of Fig. 4"; at those amounts that part is expected.
   What stands is the blank-coloured trace falling fastest and GPX2's falling faster than both others. Corrected in
   section 2 (finding 2), section 4 (the opening paragraph and the three cells of the 5(S) column), question 2 of
   section 8, and the `note` cell of the MAR02545 equation and gene-rule rows, which now quote the amounts. The
   finding's conclusion (not settled; either the colours are mislabelled or the traces show no reduction above the
   blank) is unchanged.
4. **Finding 4 (licences of HGNC REST and Ensembl REST).** Read on 8 December 2026 and added to section 3, source 7:
   HGNC's licence page (CC0, matching `docs/data_sources.md`); for Ensembl, whose legal page was refused by robots,
   the provider's paper (Yates et al. 2026, PMID 41296548) and EMBL-EBI's terms of use. Section 5 points to them and
   states the gene versions UniProt cites. Six pages were added to the pages folder (`cb361a81a09f2f5b.html`,
   `7cc479a2111ab69f.html`, `0fd69c390a2f303f.html`, `9e299c941dd50e2d.txt`, `e52be4507c29388b.txt`,
   `f0e32be0b599c812.html`, each with its `.json`).
5. **Finding 5 (the rows depend on the figure route too).** Checked against the six rows' cells; question 4 of
   section 8 now names the cells that cite the figures and says they would be reworded if the owner reads the route
   as closed. The rows themselves are not reworded: that waits on the owner's answer.
6. **Finding 6 (upstream statements carried from 24 November).** Tried again: GitHub access to the upstream repository
   is not enabled, and the two public pages answered the reader HTTP 403. Section 9 now says what was tried; the
   statements stay dated and unchecked.
7. **Finding 7 (for the session at filing).** Checked on `origin/main`: no entry for any cited paper in
   `docs/references.bib`, no registry entry for this record. Section 9 now lists both, with the `ruling` cell's wait
   on the owner's confirmation.

The rows file was rewritten with the same CSV writer settings; the block in section 7 is again that file's six data
lines, and the format check of section 6 was run again on the changed rows (they parse and apply to the pinned SBML as
before).
