# Check of batch 7 of the decision 9.99 pass (ADRA2A ... TAAR1)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch7_check.md`, the
> independent check of `batch7_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch7_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch7_check.progress.md`. Work files (scripts, the list of units, the table of section 6):
`batch7_check_work/`. Liao 1993 excerpts: `batch7_check_pages/liao1993_consensus_excerpts.txt`. Abstracts were read
through the PubMed connector (according to PubMed; DOIs in section 7); the full texts are the saved pages in
`batch7_pages/`, and Liao & Homcy 1993, which the pass had not saved, was read again through the Consensus connector.
No measurement on any graph is involved and none is owed on v5. No preprint is cited by any line.

**Text addressed to an AI assistant or tool user**: each PubMed connector answer ends with an "important_legal_notice"
that tells whoever uses the tool to attribute PubMed and give DOI links, and to decline requests to drop them. It is
reported here and was not treated as an instruction; section 7 lists the DOIs as the earlier checks of this pass do.
Nothing of the kind was met in a saved page, an abstract or the GtoPdb JSON.

## 1. Result

- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` holds 138 rows for the 13 receptors,
  which expand to 502 (receptor, G alpha gene, family, role, PMID) items. `batch7.csv` holds exactly those 502: none
  missing, none extra, none twice. The report's verdict counts (20, 233, 221, 14, 14) and its row counts (105
  supported; 29 with every citation failing: BDKRB2 Gs 2, CYSLTR1 Gi/o 8, FZD1 GNA11 1, HTR5A Gq/11 4, HTR6 Gq/11 4,
  OPRK1 G12/13 2, PROKR2 Gi/o 8; 4 TAAR1 Gq/11 rows with two failing and one unread) recount the same from the file.
- **Lines checked: 288 of 502** - all 235 with verdict "does not support" (221) or "not about this receptor" (14),
  and every fifth of the other 267 in file order (53). They collapse to 96 distinct (receptor, PMID, family, verdict,
  quotation) units over all 44 PMIDs.
- **Tally by line: confirmed 283, corrected 5, not found 0.** Of the five, one is a verdict (C1, line 35) and four
  are a note on lines whose verdict holds (R1, lines 486, 489, 492, 498).
- **Quotations:** every quotation on a checked line is in the source named, word for word. One qualification (Q1):
  the Consensus full texts render Greek letters and subscripts as separate glyphs, so the batch's "G alpha q",
  "IP5", "B2" in full-text quotations are transliterations of "G 𝛂 q", "IP 5", "B 2".
- **PMIDs:** each of the 44 PMIDs is the paper its line describes (title, first author, journal, year, pages from the
  PubMed record). PMID 10422787 is the B1 receptor paper, as the batch says.
- **Verdicts:** one is corrected (C1). Seven kinds hold with a stated limit (section 3).
- **The report's broken references: confirmed**, with one qualification (R1). Section 4.

## 2. Corrections

- **C1. PMID 7946358 (Wilk-Blaszczak et al. 1994, Neuron 13:1215-24), BDKRB2, GNA11, "supports": line 35.** The
  quotation is in the PubMed abstract word for word and the PMID is the paper: "Antibodies raised against the
  homologous Gq and G11 proteins suppress only the activation of the K+ current; this suggested that at least two
  distinct G protein pathways transduce diverse effects of this transmitter." (PubMed abstract, read 27 November 2026
  through the connector.) The sentence is about bradykinin in "neuroblastoma-glioma hybrid cells"; the abstract does
  not name the B2 subtype, which the batch's species column says.
  - The label is stronger than the sentence. The batch's rule for "supports" is that the paper "identifies this row's
    G alpha gene" (subunit-specific antibody, knock-down, reconstitution). These antibodies are to Gq and G11
    jointly; the batch's own note on the line says "the two are not separated from each other". The sentence also
    restates an earlier result ("this suggested") and is not this paper's finding, which is G13.
  - The batch labels the same kind of evidence "supports the family but not the gene" elsewhere: the QL antiserum of
    Liao & Homcy 1993 on lines 34 (GNA11) and 98 (GNAQ), where the authors write "No distinction is made between Gaq,
    Gall, and Ga14 in this study since the COOH-terminal decapeptide sequence of Gaq and Ga,11 are identical"
    (Discussion; OCR spelling as returned by the Consensus connector).
  - What the sentence supports: Gq or G11, not which. Under the batch's rule that is "supports the family but not the
    gene". No table row changes between supported and failing, since the row is supported either way.
  - Not in the sample, and so not checked, but resting on the same joint evidence and marked "supports": lines 32 and
    96 (Gutowski 1991, an antiserum to "the common carboxyl termini of alpha q and alpha 11" that "had a broader
    specificity for this subfamily", PubMed abstract), line 99 (this same sentence on GNAQ) and lines 39 and 103
    (Gohla 1999, cells deficient in both G alpha q and G alpha 11). The report's "gene level for GNAQ and GNA11"
    (section 3, BDKRB2) depends on how these are read; it does say "No paper separates G alpha q from G alpha 11".
- **R1. PMID 11459929 (Borowsky et al. 2001), TAAR1, Gq/11, "does not support": lines 486, 489, 492, 498. The verdict
  holds; the note is corrected.** The note says GtoPdb "gives NO reference for its secondary Gq/G11 mechanism", and
  the report repeats it (section 3, TAAR1). In `batch7_pages/gtopdb_target_364_transduction.json` that mechanism's
  `refs` list is empty, but its comment cites two references: "RD-HGA16 cells express the promiscuous
  G<sub>q </sub>protein G<sub>&alpha;16</sub> that allows the coupling of TA<sub>1</sub> to the mobilisation of
  intracellular calcium <Reference id=19583/><Reference id=19584/>." The primary mechanism's comment adds "coupling
  to a promiscuous G&alpha;q has been observed, resulting in increased intracellular calcium concentration
  <Reference id=6993/>". So GtoPdb does point to three references for the calcium coupling, none of them a table
  PMID and none resolved to a PMID or read by the pass or by this check. The pass's own progress log (step for target
  364) records the two ids; the note and the report dropped them, and the report's Owed list does not carry them.

## 3. Verdicts that hold with a stated limit (counted as confirmed)

- **L1. 2462488 (Chen 1989), CASR Gq/11, "does not support" (lines 147, 162, 167, 192).** The note says "nothing on
  Gq/11 or phospholipase C". The abstract does report a calcium response that pertussis toxin does not remove: "the
  cytosolic Ca2+ level at 5 mM Ca2+ was about 60% higher in pertussis toxin-treated than in control cells (531 +/- 85
  vs. 326 +/- 35 nM; P less than 0.05)", described as "the extracellular Ca2+-induced rise in cytosolic Ca2+". It
  does not say whether the calcium is mobilised from stores, names no phospholipase C and no G protein, and the paper
  uses it only as a control. The verdict holds on that ground; the batch counts "mobilization of cellular Ca2+" in
  Nemeth & Scarpa 1986 as weak family-level support, which this abstract stops short of. All four CASR Gq/11 rows
  keep other support.
- **L2. Sentences that restate others' work (Huang 2004 on CASR Gq/11 and Gi/o, 12 lines; Chen 2005 on PROKR2 Gi/o,
  8 lines; Kasai 2004 on SMO Gi/o, 8 lines; Monnier 2009 on PROKR2 Gi/o and Gs, 10 lines).** Each quoted sentence
  names the family for this receptor, and each is background: "The Ca2+-sensing receptor (CaR) couples to multiple G
  proteins ..." followed by the paper's own result "independently of Galphai and Galphaq"; "PKRs have been reported
  to couple to G(q) and G(i) proteins"; "Galphai has been thought to be responsible"; "PROKR2 is a Gq-coupled
  receptor ... (17-19)". The verdicts hold by the batch's rule that a restatement is not support. For PROKR2 Gi/o
  this is the whole ground on which all 8 rows fail, with Monnier 2009 holding no Gi or pertussis toxin (confirmed in
  the saved PMC page: neither word occurs).
- **L3. 11976386 (Day 2002), HTR2C Gq/11, "supports the family but not the gene" (line 293).** The sentence is about
  "5-HT(2) receptors" in neurons with "5-HT(2A) or 5-HT(2C) receptor mRNA"; it does not say which of the two carries
  the response. The batch says so. The Gi/o lines (8) fail regardless.
- **L4. Channel readouts as Gi/o support, OPRK1 (lines 384, 424: Henry 1995; 390, 430: Grudt & Williams 1993; 407:
  Moises 1994).** The verdict rule lists toxin, a family-level antibody, or cyclase inhibition for Gi/o; a potassium
  or calcium current with no toxin is none of these. The batch flags the three papers as channel-only. The rows keep
  toxin-level support from Tallent 1994 and Lawrence & Bidlack 1993.
- **L5. Partial full texts.** Gohla 1999 (first 38,838 of 48,386 characters), Gao 2007 (first 39,852 of 66,713) and
  Moises 1994 (first 38,875 of 82,667, not saved by the pass) were read in part. The "does not support" lines on them
  (Gohla on BDKRB2 Gs; Moises on OPRK1 G12/13) are statements about the part read. In `gohla1999.txt` cAMP occurs
  four times, all in the carbachol/M2 control of Table I, and G alpha s only in the Introduction's list of families
  and a remark on a mutant; Moises was checked against its PubMed abstract only.
- **L6. Gao & Wang 2006, FZD1 (lines 240, 256, 272).** The G protein experiments are on a chimera: "F9 clones
  expressing 𝛃 2 AR/Rfz1 chimera were treated with antisense ODN targeting G 𝛂 q , G 𝛂 o , or G 𝛂 i2" (Results,
  `gao2006.txt`). The batch counts chimera results for FZD1 in both directions (support for GNAQ and GNAO1, negatives
  for GNA11 and GNAI2) and says so on every line. The GNA11 row fails on this negative and on Gao 2007's, which used
  full-length Frizzled-1: "Knockdown of G 𝛂 11 , in contrast, has no effect on Wnt3a to stimulate the IP 5 response"
  (Results, `gao2007.txt`).
- **L7. Calcium or inositol phosphate alone as Gq/11 support (lines 145, 160, 191, 215, 228, 440, 454).** No G
  protein is named in any of these abstracts; the batch marks each as effector-level. The receptor in Nemeth & Scarpa
  1986 (lines 145, 160) is not named, the paper predating its cloning.

## 4. The broken references

- **PMID 10422787 on all 14 BDKRB2 rows is a B1 receptor paper: confirmed.** PubMed record: Jones C, Phillips E,
  Davis C, et al. "Molecular characterisation of cloned bradykinin B1 receptors from rat and human." Eur J Pharmacol
  1999;374(3):423-33. The quotation is the abstract's first sentence. B2 occurs once, in "known bradykinin B1 and B2
  receptor ligands". The abstract reports binding, gene structure and Northern blots and no coupling for any
  receptor. GtoPdb target 42 lists it as referenceId 1572 in its one mechanism ("G<sub>s</sub> family,
  G<sub>i</sub>/G<sub>o</sub> family, G<sub>q</sub>/G<sub>11</sub> family"), with the other seven table PMIDs. The
  full text was not read by the pass or here, so "not about this receptor" is a statement about the title and
  abstract.
- **The 29 rows on which every citation fails: confirmed line by line** (all 235 failing lines are in the sample).
  - BDKRB2 Gs (GNAS, GNAL): none of the seven other citations reports Gs for a bradykinin receptor. Liao 1993, read
    whole again: no Gs experiment; the three antisera together "produced a complete loss of BKR HABS (1.2±8.9
    fmol/mg)" (Results). Linder 1990's one "Gs alpha" is about recombinant Gi proteins and adenylyl cyclase.
  - CYSLTR1 Gi/o (8): Lynch 1999 has calcium mobilisation only; Sarau 1999 "was not affected by pertussis toxin".
  - FZD1 GNA11 (1): two direct negatives (L6); Gazit 1999 and Wang 2005 name no G protein (`wang2005.txt` holds no
    "G protein", "heterotrimeric", "pertussis" or "Gq").
  - HTR5A Gq/11 (4): Francken 1998 "no effect was detected ... on intracellular Ca2+ concentration";
    `hurley1998.txt` holds no Gq, calcium, inositol or phospholipase.
  - HTR6 Gq/11 (4): Zhang 2003, calcium "but not with the 5-HT(6) receptor alone". GtoPdb target 11 cites this one
    paper for both its mechanisms.
  - OPRK1 G12/13 (2): none of the eight abstracts mentions G12, G13 or Rho. GtoPdb target 318's secondary
    "G<sub>i</sub>/G<sub>o</sub> family, G<sub>12</sub>/G<sub>13</sub> family" mechanism cites PMIDs 8863832, 7494457,
    9572309, 7875310, 10646507, 15070904, as the report says; the report's reading of those six abstracts was not
    rechecked here, since no line of the batch cites them.
  - PROKR2 Gi/o (8): L2.
- **Sentences the report says a keyword sweep would misattribute: all seven confirmed** against the abstracts
  (LaMorte 1993: Gi2 is thrombin's; Linder 1990; Schoffelmeer 1988: the cyclase result is "mu as well as of delta";
  Chen 2005; Kasai 2004; Huang 2004; Day 2002).
- **GtoPdb statements in the report: confirmed** against the 13 saved JSON files (their SHA-256 match
  `gtopdb_sha256.txt`), except R1. FZD1's primary mechanism has an empty transducer field and the four table PMIDs;
  its comment's reference 25108 is unresolved, as the report says.

## 5. Owed

- GtoPdb reference ids 19583, 19584 and 6993 (TAAR1 calcium coupling through G alpha 16 or a promiscuous G alpha q):
  not resolved to PMIDs, not read (R1). They are not table citations.
- Lines 32, 39, 96, 99, 103 ("supports" on joint Gq/G11 evidence): outside the sample; named under C1.
- Full texts behind abstract-level "does not support" verdicts, as the report's own section 5 lists. This check
  obtained none of them; it added only the second reading of Liao 1993.
- The tail of Gohla 1999, Gao 2007 and Moises 1994 (L5).
- No measurement on the current graph (v5) is needed by anything checked here.

## 6. Every line checked

Lines are file line numbers of `batch7.csv` (header = line 1). "PubMed abstract" means the record returned by the
PubMed connector on 27 November 2026; file names are in `batch7_pages/`.

| Unit | Receptor | PMID | Family | Batch verdict | Lines | Quotation found in | Mark |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ADRA2A | 2840317 | Gi/o | unread | 6, 30 | PubMed abstract | confirmed |
| 2 | ADRA2A | 2553931 | Gs | does not support | 11, 17 | PubMed abstract | confirmed |
| 3 | ADRA2A | 2840317 | Gs | does not support | 12, 18 | PubMed abstract | confirmed |
| 4 | ADRA2A | 1847497 | Gs | supports the family but not the gene | 13 | PubMed abstract | confirmed |
| 5 | ADRA2A | 2553931 | Gi/o | supports the family but not the gene | 20 | PubMed abstract | confirmed |
| 6 | ADRA2A | 1847497 | Gi/o | supports the family but not the gene | 25 | PubMed abstract | confirmed |
| 7 | BDKRB2 | 7946358 | Gq/11 | supports | 35 | PubMed abstract | corrected (C1): "supports the family but not the gene" |
| 8 | BDKRB2 | 10422787 | Gq/11 | not about this receptor | 36, 44, 52, 100 | PubMed abstract | confirmed |
| 9 | BDKRB2 | 2560387 | Gq/11 | does not support | 37, 45, 53, 101 | PubMed abstract | confirmed |
| 10 | BDKRB2 | 2159473 | Gq/11 | does not support | 38, 46, 54, 102 | PubMed abstract | confirmed |
| 11 | BDKRB2 | 7946358 | Gq/11 | supports the family but not the gene | 43, 51 | PubMed abstract | confirmed |
| 12 | BDKRB2 | 1657928 | Gi/o | does not support | 56, 64, 72, 88, 112, 120, 128, 136 | PubMed abstract | confirmed |
| 13 | BDKRB2 | 8458876 | Gi/o | does not support | 57, 73, 89, 113, 121, 129, 137 | PubMed abstract | confirmed |
| 14 | BDKRB2 | 7946358 | Gi/o | does not support | 59, 67, 75, 91, 115, 123, 131, 139 | PubMed abstract | confirmed |
| 15 | BDKRB2 | 10422787 | Gi/o | not about this receptor | 60, 68, 76, 92, 116, 124, 132, 140 | PubMed abstract | confirmed |
| 16 | BDKRB2 | 10364236 | Gi/o | supports the family but not the gene | 63, 127 | gohla1999.txt | confirmed (L5) |
| 17 | BDKRB2 | 8458876 | Gi/o | does not support | 65 | PubMed abstract | confirmed |
| 18 | BDKRB2 | 8227332 | Gi/o | supports | 74 | Consensus full text, read again (excerpts saved) | confirmed |
| 19 | BDKRB2 | 1657928 | Gs | does not support | 80, 104 | PubMed abstract | confirmed |
| 20 | BDKRB2 | 8458876 | Gs | does not support | 81, 105 | PubMed abstract | confirmed |
| 21 | BDKRB2 | 8227332 | Gs | does not support | 82, 106 | Consensus full text, read again (excerpts saved) | confirmed |
| 22 | BDKRB2 | 7946358 | Gs | does not support | 83, 107 | PubMed abstract | confirmed |
| 23 | BDKRB2 | 10422787 | Gs | not about this receptor | 84, 108 | PubMed abstract | confirmed |
| 24 | BDKRB2 | 2560387 | Gs | does not support | 85, 109 | PubMed abstract | confirmed |
| 25 | BDKRB2 | 2159473 | Gs | does not support | 86, 110 | PubMed abstract | confirmed |
| 26 | BDKRB2 | 10364236 | Gs | does not support | 87, 111 | gohla1999.txt | confirmed (L5) |
| 27 | BDKRB2 | 2560387 | Gi/o | supports | 93 | PubMed abstract | confirmed |
| 28 | BDKRB2 | 8227332 | Gq/11 | supports the family but not the gene | 98 | Consensus full text, read again (excerpts saved) | confirmed |
| 29 | BDKRB2 | 2159473 | Gi/o | supports the family but not the gene | 118 | PubMed abstract | confirmed |
| 30 | BDKRB2 | 8227332 | Gi/o | supports the family but not the gene | 138 | PubMed abstract | confirmed |
| 31 | CASR | 3755106 | Gq/11 | supports the family but not the gene | 145, 160 | PubMed abstract | confirmed (L7) |
| 32 | CASR | 2462488 | Gq/11 | does not support | 147, 162, 167, 192 | PubMed abstract | confirmed (L1) |
| 33 | CASR | 12954603 | Gq/11 | does not support | 148, 163, 168, 193 | PubMed abstract | confirmed (L2) |
| 34 | CASR | 9556057 | G12/13 | does not support | 149, 154 | PubMed abstract | confirmed |
| 35 | CASR | 3755106 | G12/13 | does not support | 150, 155 | PubMed abstract | confirmed |
| 36 | CASR | 9144337 | G12/13 | does not support | 151, 156 | PubMed abstract | confirmed |
| 37 | CASR | 2462488 | G12/13 | does not support | 152, 157 | PubMed abstract | confirmed |
| 38 | CASR | 9556057 | Gi/o | supports the family but not the gene | 169, 204 | PubMed abstract | confirmed |
| 39 | CASR | 3755106 | Gi/o | does not support | 170, 175, 180, 185, 195, 200, 205, 210 | PubMed abstract | confirmed |
| 40 | CASR | 9144337 | Gi/o | does not support | 171, 176, 181, 186, 196, 201, 206, 211 | PubMed abstract | confirmed |
| 41 | CASR | 12954603 | Gi/o | does not support | 173, 178, 183, 188, 198, 203, 208, 213 | PubMed abstract | confirmed (L2) |
| 42 | CASR | 2462488 | Gi/o | supports the family but not the gene | 182 | PubMed abstract | confirmed |
| 43 | CASR | 9144337 | Gq/11 | supports the family but not the gene | 191 | PubMed abstract | confirmed (L7) |
| 44 | CYSLTR1 | 10462554 | Gq/11 | supports the family but not the gene | 215 | PubMed abstract | confirmed (L7) |
| 45 | CYSLTR1 | 10391245 | Gi/o | does not support | 220, 222, 224, 226, 230, 232, 234, 236 | PubMed abstract | confirmed |
| 46 | CYSLTR1 | 10462554 | Gi/o | does not support | 221, 223, 225, 227, 231, 233, 235, 237 | PubMed abstract | confirmed |
| 47 | CYSLTR1 | 10391245 | Gq/11 | supports the family but not the gene | 228 | PubMed abstract | confirmed (L7) |
| 48 | FZD1 | 10557084 | Gq/11 | does not support | 238, 242, 246, 266 | PubMed abstract | confirmed |
| 49 | FZD1 | 15923619 | Gq/11 | does not support | 239, 243, 247, 267 | wang2005.txt and PubMed abstract | confirmed |
| 50 | FZD1 | 16672224 | Gq/11 | does not support | 240 | gao2006.txt | confirmed (L6) |
| 51 | FZD1 | 17595165 | Gq/11 | does not support | 241 | gao2007.txt | confirmed (L5) |
| 52 | FZD1 | 17595165 | Gq/11 | supports the family but not the gene | 249 | gao2007.txt | confirmed (L5) |
| 53 | FZD1 | 10557084 | Gi/o | does not support | 250, 254, 258, 262, 270, 274, 278, 282 | PubMed abstract | confirmed |
| 54 | FZD1 | 15923619 | Gi/o | does not support | 251, 255, 259, 263, 271, 275, 279, 283 | wang2005.txt and PubMed abstract | confirmed |
| 55 | FZD1 | 16672224 | Gi/o | does not support | 256 | gao2006.txt | confirmed (L6) |
| 56 | FZD1 | 17595165 | Gi/o | supports the family but not the gene | 261, 281 | gao2007.txt | confirmed (L5) |
| 57 | FZD1 | 16672224 | Gi/o | supports the family but not the gene | 272 | gao2006.txt | confirmed (L6) |
| 58 | HTR2C | 2940597 | Gq/11 | supports the family but not the gene | 288 | PubMed abstract | confirmed |
| 59 | HTR2C | 11976386 | Gq/11 | supports the family but not the gene | 293 | PubMed abstract | confirmed (L3) |
| 60 | HTR2C | 11976386 | Gi/o | does not support | 296, 299, 302, 305, 311, 314, 317, 320 | PubMed abstract | confirmed |
| 61 | HTR2C | 2940597 | Gi/o | does not support | 297, 300, 303, 306, 312, 315, 318, 321 | PubMed abstract | confirmed |
| 62 | HTR2C | 8809227 | Gi/o | supports the family but not the gene | 304, 313 | PubMed abstract | confirmed |
| 63 | HTR5A | 9720796 | Gq/11 | does not support | 322, 324, 326, 336 | hurley1998.txt and PubMed abstract | confirmed |
| 64 | HTR5A | 9865521 | Gq/11 | does not support | 323, 325, 327, 337 | PubMed abstract | confirmed |
| 65 | HTR5A | 9720796 | Gi/o | supports the family but not the gene | 330, 342 | hurley1998.txt and PubMed abstract | confirmed |
| 66 | HTR5A | 9865521 | Gi/o | supports the family but not the gene | 335 | PubMed abstract | confirmed |
| 67 | HTR6 | 12860470 | Gq/11 | does not support | 346, 347, 348, 350 | PubMed abstract | confirmed |
| 68 | HTR6 | 12860470 | Gs | supports the family but not the gene | 351 | PubMed abstract | confirmed |
| 69 | OPRK1 | 7700253 | G12/13 | does not support | 352, 360 | PubMed abstract | confirmed |
| 70 | OPRK1 | 7700508 | G12/13 | does not support | 353, 361 | PubMed abstract | confirmed |
| 71 | OPRK1 | 8103800 | G12/13 | does not support | 354, 362 | PubMed abstract | confirmed |
| 72 | OPRK1 | 2828959 | G12/13 | does not support | 355, 363 | PubMed abstract | confirmed |
| 73 | OPRK1 | 8381004 | G12/13 | does not support | 356, 364 | PubMed abstract | confirmed |
| 74 | OPRK1 | 2906610 | G12/13 | does not support | 357, 365 | PubMed abstract | confirmed |
| 75 | OPRK1 | 7902584 | G12/13 | does not support | 358, 366 | PubMed abstract | confirmed |
| 76 | OPRK1 | 7931552 | G12/13 | does not support | 359, 367 | PubMed abstract (the full-text part was not saved) | confirmed (L5) |
| 77 | OPRK1 | 8381004 | Gi/o | supports the family but not the gene | 372, 412 | PubMed abstract | confirmed |
| 78 | OPRK1 | 2906610 | Gi/o | does not support | 373, 381, 389, 397, 405, 413, 421, 429 | PubMed abstract | confirmed |
| 79 | OPRK1 | 8103800 | Gi/o | supports the family but not the gene | 378, 418 | PubMed abstract | confirmed |
| 80 | OPRK1 | 7700253 | Gi/o | supports the family but not the gene | 384, 424 | PubMed abstract | confirmed (L4) |
| 81 | OPRK1 | 7902584 | Gi/o | supports the family but not the gene | 390, 430 | PubMed abstract | confirmed (L4) |
| 82 | OPRK1 | 2828959 | Gi/o | supports the family but not the gene | 395 | PubMed abstract | confirmed |
| 83 | OPRK1 | 7700508 | Gi/o | supports the family but not the gene | 401 | PubMed abstract | confirmed |
| 84 | OPRK1 | 7931552 | Gi/o | supports the family but not the gene | 407 | PubMed abstract (the full-text part was not saved) | confirmed (L4) |
| 85 | P2RY11 | 11156592 | Gs | supports the family but not the gene | 435 | PubMed abstract | confirmed |
| 86 | PROKR2 | 15772293 | Gq/11 | supports the family but not the gene | 440, 454 | PubMed abstract | confirmed (L7) |
| 87 | PROKR2 | 15772293 | Gi/o | does not support | 444, 446, 448, 452, 458, 460, 462, 464 | PubMed abstract | confirmed (L2) |
| 88 | PROKR2 | 18826963 | Gi/o | does not support | 445, 447, 449, 453, 459, 461, 463, 465 | d9e0be5e4610f852.txt | confirmed (L2) |
| 89 | PROKR2 | 18826963 | Gs | does not support | 451, 457 | d9e0be5e4610f852.txt | confirmed (L2) |
| 90 | SMO | 16885213 | G12/13 | does not support | 467, 469 | PubMed abstract | confirmed |
| 91 | SMO | 14723707 | Gi/o | does not support | 470, 472, 474, 476, 478, 480, 482, 484 | PubMed abstract | confirmed (L2) |
| 92 | SMO | 16885213 | Gi/o | supports the family but not the gene | 471, 481 | PubMed abstract | confirmed |
| 93 | TAAR1 | 11459929 | Gq/11 | does not support | 486, 489, 492, 498 | 8e9162b91f69e7f6.txt | verdict confirmed; note corrected (R1) |
| 94 | TAAR1 | 11723224 | Gq/11 | does not support | 487, 490, 493, 499 | PubMed abstract | confirmed |
| 95 | TAAR1 | 15718104 | Gq/11 | unread | 494 | PubMed abstract | confirmed |
| 96 | TAAR1 | 11459929 | Gs | supports the family but not the gene | 501 | 8e9162b91f69e7f6.txt | confirmed |

## 7. Sources

According to PubMed (records read through the PubMed connector, 27 November 2026). PMIDs with no DOI in the record:
2553931, 1847497, 1657928, 2159473, 7700253, 8103800, 2828959.

- 2840317 [doi 10.1096/fasebj.2.11.2840317](https://doi.org/10.1096/fasebj.2.11.2840317)
- 8458876 [doi 10.1083/jcb.121.1.91](https://doi.org/10.1083/jcb.121.1.91)
- 8227332 [doi 10.1172/JCI116818](https://doi.org/10.1172/JCI116818)
- 7946358 [doi 10.1016/0896-6273(94)90059-0](https://doi.org/10.1016/0896-6273(94)90059-0)
- 10422787 [doi 10.1016/s0014-2999(99)00315-5](https://doi.org/10.1016/s0014-2999(99)00315-5)
- 2560387 [doi 10.1016/0896-6273(89)90185-2](https://doi.org/10.1016/0896-6273(89)90185-2)
- 10364236 [doi 10.1074/jbc.274.25.17901](https://doi.org/10.1074/jbc.274.25.17901)
- 9556057 [doi 10.1359/jbmr.1998.13.4.570](https://doi.org/10.1359/jbmr.1998.13.4.570)
- 3755106 [doi 10.1016/0014-5793(86)81427-2](https://doi.org/10.1016/0014-5793(86)81427-2)
- 9144337 [doi 10.1359/jbmr.1997.12.5.715](https://doi.org/10.1359/jbmr.1997.12.5.715)
- 2462488 [doi 10.1210/endo-124-1-233](https://doi.org/10.1210/endo-124-1-233)
- 12954603 [doi 10.1152/ajpcell.00229.2003](https://doi.org/10.1152/ajpcell.00229.2003)
- 10391245 [doi 10.1038/21658](https://doi.org/10.1038/21658)
- 10462554 [doi 10.1124/mol.56.3.657](https://doi.org/10.1124/mol.56.3.657)
- 10557084 [doi 10.1038/sj.onc.1202985](https://doi.org/10.1038/sj.onc.1202985)
- 15923619 [doi 10.1128/MCB.25.12.5022-5030.2005](https://doi.org/10.1128/MCB.25.12.5022-5030.2005)
- 16672224 [doi 10.1074/jbc.M601112200](https://doi.org/10.1074/jbc.M601112200)
- 17595165 [doi 10.1074/jbc.M702106200](https://doi.org/10.1074/jbc.M702106200)
- 2940597 [doi 10.1073/pnas.83.11.4086](https://doi.org/10.1073/pnas.83.11.4086)
- 11976386 [doi 10.1152/jn.00843.2001](https://doi.org/10.1152/jn.00843.2001)
- 8809227 [doi 10.1016/0024-3205(96)00423-7](https://doi.org/10.1016/0024-3205(96)00423-7)
- 9720796 [doi 10.1038/sj.bjp.0701928](https://doi.org/10.1038/sj.bjp.0701928)
- 9865521 [doi 10.1016/s0014-2999(98)00744-4](https://doi.org/10.1016/s0014-2999(98)00744-4)
- 12860470 [doi 10.1016/s0014-2999(03)01855-7](https://doi.org/10.1016/s0014-2999(03)01855-7)
- 7700508 [doi 10.1016/0306-4522(94)90570-3](https://doi.org/10.1016/0306-4522(94)90570-3)
- 8381004 [doi 10.1016/0006-2952(93)90394-c](https://doi.org/10.1016/0006-2952(93)90394-c)
- 2906610 [doi 10.1016/0014-2999(88)90094-5](https://doi.org/10.1016/0014-2999(88)90094-5)
- 7902584 [doi 10.1073/pnas.90.23.11429](https://doi.org/10.1073/pnas.90.23.11429)
- 7931552 [doi 10.1523/JNEUROSCI.14-10-05903.1994](https://doi.org/10.1523/JNEUROSCI.14-10-05903.1994)
- 11156592 [doi 10.1038/sj.bjp.0703788](https://doi.org/10.1038/sj.bjp.0703788)
- 15772293 [doi 10.1124/mol.105.011619](https://doi.org/10.1124/mol.105.011619)
- 18826963 [doi 10.1093/hmg/ddn318](https://doi.org/10.1093/hmg/ddn318)
- 16885213 [doi 10.1073/pnas.0600880103](https://doi.org/10.1073/pnas.0600880103)
- 14723707 [doi 10.1111/j.1356-9597.2004.00701.x](https://doi.org/10.1111/j.1356-9597.2004.00701.x)
- 11459929 [doi 10.1073/pnas.151105198](https://doi.org/10.1073/pnas.151105198)
- 11723224 [doi 10.1124/mol.60.6.1181](https://doi.org/10.1124/mol.60.6.1181)
- 15718104 [doi 10.1016/j.ygeno.2004.11.010](https://doi.org/10.1016/j.ygeno.2004.11.010)

Liao & Homcy 1993 full text: Consensus connector, get_full_text, DOI 10.1172/JCI116818, 27 November 2026.
