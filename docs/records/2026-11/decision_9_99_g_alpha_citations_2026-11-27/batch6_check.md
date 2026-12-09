# Check of batch 6 of the decision 9.99 pass (ADORA2B ... S1PR5)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch6_check.md`, the
> independent check of `batch6_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch6_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch6_check.progress.md`. Work files (scripts, the list of units, the table of section 6):
`batch6_check_work/`. Abstracts were read through the PubMed connector (according to PubMed; DOIs in section 7); the
full texts are the saved pages in `batch6_pages/`. No measurement on any graph is involved and none is owed on v5. No
text addressed to an AI assistant was met. No preprint is cited by any line.

## 1. Result

- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` holds 140 rows for the 13 receptors,
  which expand to 462 (receptor, G alpha gene, family, role, PMID) items. `batch6.csv` holds exactly those 462: none
  missing, none extra, none twice. The report's verdict counts (13, 228, 185, 24, 12) and its 24 rows with every
  citation failing (P2RY2 Gi/o 8 and G12/13 2, CRHR2 Gq/11 4, GPR55 Gq/11 4, PTGER3 Gq/11 4, CHRM2 Gs 2) recount
  the same from the file.
- **Lines checked: 259 of 462** - all 209 with verdict "does not support" (185) or "not about this receptor" (24),
  and every fifth of the other 253 in file order (50). They collapse to 85 distinct (receptor, PMID, family, verdict,
  quotation) units over all 44 PMIDs.
- **Tally by line: confirmed 249, corrected 10, not found 0.**
- **Quotations:** every quotation on a checked line is in the source named, word for word. One qualification (Q1):
  the Le Poul 2003 and Brown 2003 strings are read from a third party's text of the PDF, which renders Greek letters
  as glyph codes, so the batch's "G alpha 16", "GTPgammaS" are transliterations.
- **PMIDs:** each of the 44 PMIDs is the paper its line describes (title, first author, journal, year from the PubMed
  record). PMID 9578584 is the DNA-hairpin paper, as the batch says.
- **Verdicts:** one is corrected (C1, Sudo 2003 on RXFP2, 10 lines; the outcome can differ only on the 2 Gs lines,
  and no table row changes from supported to failing or back). Ten verdicts hold with a stated limit (section 3).
- **The report's broken references (its section 3): all nine items confirmed** against the PubMed records and the
  saved GtoPdb JSON, with one qualification to item 6 (C1). Section 4.

## 2. Correction (10 lines)

- **C1. PMID 12506116 (Sudo et al. 2003, J Biol Chem 278:7855-62), RXFP2, "not about this receptor": lines 389, 395,
  401, 413, 425, 431, 437, 443 (Gi/o) and 407, 419 (Gs).** The quotation is in the PubMed abstract word for word and
  the PMID is the paper. The label is too strong, and the note's "The abstract reports no signalling of LGR8 itself"
  leaves out a sentence of the same abstract: "Chimeric receptor LGR7/8 with the ectodomain from LGR7 but the
  transmembrane region from LGR8 maintains responsiveness to relaxin but was less responsive to H3 relaxin based on
  ligand stimulation of cAMP production." (PubMed abstract, read 27 November 2026 through the connector.) So the
  abstract does report a cAMP response carried by a receptor whose transmembrane region, the part that meets the G
  protein, is LGR8's (RXFP2's). It also states as background that "INSL3/Leydig insulin-like peptide specifically
  activates LGR8".
  - Gs lines (407 GNAL, 419 GNAS): what the abstract supports is an effector-level cAMP rise through an LGR7/LGR8
    chimera, heterologous, no G protein named. The batch counts comparable evidence elsewhere as "supports the family
    but not the gene": the rat EP3/human EP4 hybrid of Neuschaefer-Rube 1997 (line 371) and the "chimeric RXFP1/2
    receptors" of Halls 2005 (unit 81). Whether a chimera's cAMP response counts for RXFP2 is not settled here; the
    correction is that the line is not "not about this receptor". Both Gs rows keep other support either way.
  - Gi/o lines (8): nothing in the abstract bears on an inhibitory G protein, so the lines fail either way; the
    accurate label is "does not support".
  - Full text not open (no PMC copy in the PubMed record); the abstract is all that stands behind this.
  - Effect on the report: section 3 item 6 ("a paper about LGR7 (RXFP1) ... its abstract reports no signalling of
    LGR8") and section 4 ("Sudo 2003 is not about this receptor") need the same qualification.

## 3. Verdicts that hold with a stated limit (counted as confirmed)

- **L1. 7981210 (An 1994), PTGER3 Gq/11, "does not support" (lines 336, 340, 344, 364).** Holds only by the batch's
  convention that a calcium rise alone does not identify a family. The abstract: "Pertussis toxin treatment
  completely blocked the decrease in [cAMP]i, but not the increase in [Ca2+]i evoked by M&B 28767". The batch's note
  and report say this already, and that GtoPdb cites this paper for its Gq/G11 mechanism (confirmed in
  `gtopdb_target_342_transduction.json`: 7981210 and 19769944). The four PTGER3 Gq/11 rows fail on this line alone.
- **L2. 12684041 (Nilsson 2003), FFAR2 Gq/11 and Gi/o (12 lines).** Same convention: "the receptor mobilized
  intracellular calcium", no toxin, no G protein. Both families keep other support.
- **L3. 9326293 (Dautzenberg 1997), CRHR2 Gs and Gq/11 (6 lines).** Holds for the abstract: the cAMP sentence is about
  "xCRF-R1", and for Xenopus CRF-R2 the abstract gives binding only. Full text not open; no quotation stands behind
  what it holds for xCRF-R2.
- **L4. 7532011 (Schwaner 1995), PTGER3 (lines 337, 341, 345, 365 and the Gi/o lines sampled).** The sentences are
  about EP1 and EP3 together: "sulprostone, binds only to the EP1 and EP3 receptor subtypes" and "EP1 and EP3
  receptor subtypes activate G1 proteins" ("G1" is PubMed's text). The batch's report says "EP1 and EP3 together".
- **L5. 2841607 (Peralta 1988), CHRM2 Gq/11 (line 19, sampled).** "HM2 and HM3 mAChRs ... poorly activate PI
  hydrolysis" is the whole basis of the four CHRM2 Gq/11 rows; the batch says so. On the Gs lines (4 checked) the
  cAMP elevation in the quoted sentence is HM1's and HM4's, not HM2's, as the batch judged.
- **L6. 11976386 (Day 2002), HTR2A Gi/o (8 lines).** The quoted sentence is about "5-HT(2) receptors"; the abstract
  says the neurons had "5-HT(2A) or 5-HT(2C) receptor mRNA". Nothing on Gi/o either way, so the verdict holds.
- **L7. 15123806 (Kawamura 2004), RXFP2 Gs (2 lines).** Holds for the abstract ("activate the inhibitory G protein,
  thus leading to decreases in cAMP production"). The PubMed connector again returned no full text for PMC409917
  ("PMC sent no full text"), so what the full text holds is still unread.
- **L8. 10799507 (Im 2000), S1PR5 G12/13 (2 lines).** Holds for the abstract, which says "co-transfected with Edg-8
  and G protein DNAs" without naming them. Full text not open.
- **L9. 9013884 (Neuschaefer-Rube 1997), PTGER3.** The Gq in "EP1R are coupled to Gq, EP2 and EP4R to Gs and EP3R to
  Gi" is EP1's (4 Gq/11 lines, confirmed). The Gi/o line sampled (371) rests on a hybrid receptor, as its note says.
- **L10. 9199241, 9717834 (CRHR2 Gq/11) and 9210181 (NPY4R Gq/11), 12 lines.** The abstracts name no second
  messenger, or "[cAMP] radioimmunoassays" without direction; "does not support" holds for the abstract only.

Q1. 12711604 (Le Poul 2003) and 12496283 (Brown 2003), 5 lines sampled: fragments found in
`batch6_pages/consensus_lepoul2003_brown2003.txt`, under the heading "Intracellular Coupling of GPR41 and GPR43" for
Le Poul. The saved text reads "G␣ 16", "[ 35 S]GTP␥S" and "h GPR43"; the batch's strings differ from it only in those
glyphs and spaces. `where_read` already names the Consensus connector and the character range held.

## 4. The report's broken references (its section 3), item by item

1. **GALR2, PMID 9578584: confirmed.** PubMed: Davis TM, McFail-Isom L, Keane E, Williams LD, "Melting of a DNA hairpin
   without hyperchromism", Biochemistry 37(19):6975-8. GtoPdb target 244 carries reference 20476 with that PMID and
   those authors under both mechanisms (`gtopdb_target_244_transduction.json`). PMID 9578554 is Wang S, Hashemi T,
   Fried S, Clemmons AL, Hawes BE, "Differential intracellular signaling of the GalR1 and GalR2 galanin receptor
   subtypes", Biochemistry 37(19):6711-7, and its abstract holds "By contrast, GalR2 is capable of stimulating
   signaling which is consistent with activation of Go, Gq/G11, and Gi." That 9578554 is the paper GtoPdb meant is the
   batch's inference (same journal and issue, the PMIDs one digit apart, GtoPdb's comment matching the abstract); no
   source states it.
2. **GPR55, PMID 17876302 on the Gq/11 rows: confirmed.** The sentence is in Results on the saved PMC page; it is the
   only PMID on the six GPR55 rows; GtoPdb's reference 11667 is Lauckner 2008 (PMID 18263732), whose abstract holds
   "found the calcium increase to involve G(q), G(12), RhoA, actin, phospholipase C".
3. **CHRM2: confirmed.** GtoPdb target 14 cites 7608168 and 2841607 for Gi/Go only, and 17065363 and 17392404 for the
   secondary mechanism.
4. **CRHR2 Gq/11: confirmed.** GtoPdb target 213 cites 15450949 alone for Gq/G11, with the comment "So far only
   conclusively shown for recombinant expression systems". Lewis 2001's saved page holds no phospholipase, inositol,
   calcium, Gq or pertussis statement.
5. **P2RY2: confirmed.** GtoPdb target 324: primary 17609252, 17291397; secondary 16186116, 17452627.
6. **RXFP2, PMID 12506116: confirmed that the paper's subject is ligand activation of LGR7, with the qualification
   of C1** (a cAMP response through a chimera with LGR8's transmembrane region is in the abstract).
7. **RXFP2 GNAI3, PMID 16569707: confirmed.** "the ability of RXFP1 to recruit coupling to Galphai3"; GtoPdb target
   352: "unlike RXFP1 does not couple to G<sub>i3</sub>".
8. **CRHR2, PMID 9326293: confirmed** (L3).
9. **GtoPdb's own references: confirmed.** 20558 = PMID 17604017 (Lassiter 2007, Dev Biol, Wnt signalling); 20559 =
   PMID 7427106 (Elmes 1980, Br Med J, a letter, "Tardive dyskinesia"); 11667 = Lauckner 2008; 11668 = PMID 17906678
   (Brown 2007, review).

## 5. Not done, and owed

- Full texts still unread behind checked verdicts: Sudo 2003 (C1), Kawamura 2004 (L7), Dautzenberg 1997 (L3), Im 2000
  (L8), An 1994 (L1), Peralta 1988 (L5), and the CRHR2 and NPY4R abstracts of L10.
- The abstracts fetched in this check are not saved to disk by the connector; 14 of the 44 are the records in
  `batch6_pages/pubmed_metadata_batch3of3.json`. The comparison of the other abstract-held quotations was done by
  reading the connector's output against the batch's strings, not by a script.
- Columns other than verdict, quotation and PMID (system, species, receptor density) were read but not checked line
  by line.

## 6. Units checked

| unit | receptor | PMID | family | batch verdict | lines (file line numbers) | quotation found in | result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ADORA2B | 10496952 | Gq/11 | supports the family but not the gene | 6 | PubMed abstract | confirmed |
| 2 | ADORA2B | 7560091 | Gq/11 | supports the family but not the gene | 11 | PubMed abstract | confirmed |
| 3 | CHRM2 | 7608168 | Gq/11 | does not support | 14, 16, 18, 30 | PubMed abstract | confirmed |
| 4 | CHRM2 | 2841607 | Gq/11 | supports the family but not the gene | 19 | PubMed abstract | confirmed (L5) |
| 5 | CHRM2 | 7608168 | Gi/o | supports | 24 | PubMed abstract | confirmed |
| 6 | CHRM2 | 7608168 | Gs | does not support | 26, 32 | PubMed abstract | confirmed |
| 7 | CHRM2 | 2841607 | Gs | does not support | 27, 33 | PubMed abstract | confirmed |
| 8 | CHRM2 | 7608168 | Gi/o | supports the family but not the gene | 34 | PubMed abstract | confirmed |
| 9 | CHRM2 | 2841607 | Gi/o | supports the family but not the gene | 39 | PubMed abstract | confirmed |
| 10 | CRHR2 | 9326293 | Gq/11 | does not support | 42, 51, 60, 78 | PubMed abstract | confirmed (L3) |
| 11 | CRHR2 | 7846062 | Gq/11 | does not support | 43, 52, 61, 79 | PubMed abstract | confirmed |
| 12 | CRHR2 | 7755719 | Gq/11 | does not support | 44, 53, 62, 80 | PubMed abstract | confirmed |
| 13 | CRHR2 | 11416224 | Gq/11 | does not support | 45, 54, 63, 81 | saved page 50afe6f6cd06ebb3 | confirmed |
| 14 | CRHR2 | 7565810 | Gq/11 | does not support | 46, 55, 64, 82 | PubMed abstract | confirmed |
| 15 | CRHR2 | 8536644 | Gq/11 | does not support | 47, 56, 65, 83 | PubMed abstract | confirmed |
| 16 | CRHR2 | 9199241 | Gq/11 | does not support | 48, 57, 66, 84 | PubMed abstract | confirmed (L10) |
| 17 | CRHR2 | 9717834 | Gq/11 | does not support | 49, 58, 67, 85 | PubMed abstract | confirmed (L10) |
| 18 | CRHR2 | 10336722 | Gq/11 | does not support | 50, 59, 68, 86 | PubMed abstract | confirmed |
| 19 | CRHR2 | 9326293 | Gs | does not support | 69, 87 | PubMed abstract | confirmed (L3) |
| 20 | CRHR2 | 11416224 | Gs | supports the family but not the gene | 72 | saved page 50afe6f6cd06ebb3 | confirmed |
| 21 | CRHR2 | 10336722 | Gs | supports the family but not the gene | 77 | PubMed abstract | confirmed |
| 22 | CRHR2 | 8536644 | Gs | supports the family but not the gene | 92 | PubMed abstract | confirmed |
| 23 | FFAR2 | 12684041 | Gq/11 | does not support | 97, 100, 103, 118 | PubMed abstract | confirmed (L2) |
| 24 | FFAR2 | 12711604 | Gq/11 | supports the family but not the gene | 98 | saved Consensus text | confirmed (Q1) |
| 25 | FFAR2 | 12496283 | Gi/o | supports the family but not the gene | 105, 120 | saved Consensus text | confirmed (Q1) |
| 26 | FFAR2 | 12684041 | Gi/o | does not support | 106, 109, 112, 115, 121, 124, 127, 130 | PubMed abstract | confirmed (L2) |
| 27 | FFAR2 | 12711604 | Gi/o | supports the family but not the gene | 113, 128 | saved Consensus text | confirmed (Q1) |
| 28 | GALR2 | 9578584 | Gq/11 | not about this receptor | 133, 154, 161, 196 | PubMed abstract | confirmed |
| 29 | GALR2 | 9427506 | Gq/11 | supports the family but not the gene | 135 | PubMed abstract | confirmed |
| 30 | GALR2 | 9880084 | G12/13 | does not support | 139, 146 | PubMed abstract | confirmed |
| 31 | GALR2 | 9578584 | G12/13 | not about this receptor | 140, 147 | PubMed abstract | confirmed |
| 32 | GALR2 | 9685625 | G12/13 | does not support | 141, 148 | PubMed abstract | confirmed |
| 33 | GALR2 | 9427506 | G12/13 | does not support | 142, 149 | PubMed abstract | confirmed |
| 34 | GALR2 | 9832122 | G12/13 | does not support | 143, 150 | PubMed abstract | confirmed |
| 35 | GALR2 | 9305929 | G12/13 | does not support | 144, 151 | PubMed abstract | confirmed |
| 36 | GALR2 | 10980593 | G12/13 | supports the family but not the gene | 152 | PubMed abstract | confirmed |
| 37 | GALR2 | 9305929 | Gq/11 | supports the family but not the gene | 158, 200 | PubMed abstract | confirmed |
| 38 | GALR2 | 9832122 | Gq/11 | supports the family but not the gene | 164 | PubMed abstract | confirmed |
| 39 | GALR2 | 9880084 | Gi/o | does not support | 167, 174, 181, 188, 202, 209, 216, 223 | PubMed abstract | confirmed |
| 40 | GALR2 | 9578584 | Gi/o | not about this receptor | 168, 175, 182, 189, 203, 210, 217, 224 | PubMed abstract | confirmed |
| 41 | GALR2 | 9427506 | Gi/o | does not support | 170, 177, 184, 191, 205, 212, 219, 226 | PubMed abstract | confirmed |
| 42 | GALR2 | 9832122 | Gi/o | does not support | 171, 178, 185, 192, 206, 213, 220, 227 | PubMed abstract | confirmed |
| 43 | GALR2 | 9305929 | Gi/o | does not support | 172, 179, 186, 193, 207, 214, 221, 228 | PubMed abstract | confirmed |
| 44 | GALR2 | 9685625 | Gi/o | supports the family but not the gene | 176 | PubMed abstract | confirmed |
| 45 | GALR2 | 10980593 | Gi/o | supports the family but not the gene | 194, 215 | PubMed abstract | confirmed |
| 46 | GPR55 | 17876302 | Gq/11 | does not support | 230, 233, 234, 235 | saved page f828c30d78fdba2c | confirmed |
| 47 | GPR55 | 17876302 | G12/13 | supports the family but not the gene | 231 | saved page f828c30d78fdba2c | confirmed |
| 48 | HTR2A | 7651356 | Gq/11 | supports the family but not the gene | 239 | PubMed abstract | confirmed |
| 49 | HTR2A | 11976386 | Gi/o | does not support | 242, 244, 246, 248, 252, 254, 256, 258 | PubMed abstract | confirmed (L6) |
| 50 | HTR2A | 7651356 | Gi/o | supports the family but not the gene | 247, 255 | PubMed abstract | confirmed |
| 51 | NPY4R | 10640301 | Gq/11 | does not support | 261, 264, 267, 282 | PubMed abstract | confirmed |
| 52 | NPY4R | 9210181 | Gq/11 | does not support | 262, 265, 268, 283 | PubMed abstract | confirmed (L10) |
| 53 | NPY4R | 15308651 | Gq/11 | supports the family but not the gene | 266 | PubMed abstract | confirmed |
| 54 | NPY4R | 10640301 | Gi/o | supports the family but not the gene | 273, 285 | PubMed abstract | confirmed |
| 55 | NPY4R | 15308651 | Gi/o | supports the family but not the gene | 278, 290 | PubMed abstract | confirmed |
| 56 | NPY4R | 9210181 | Gi/o | unread | 295 | PubMed abstract | confirmed |
| 57 | OPN4 | 23554393 | Gi/o | supports the family but not the gene | 300, 305 | saved page cd0d8985db8e5e8d | confirmed |
| 58 | P2RY2 | 17609252 | G12/13 | does not support | 310, 312 | PubMed abstract | confirmed |
| 59 | P2RY2 | 17291397 | G12/13 | does not support | 311, 313 | PubMed abstract | confirmed |
| 60 | P2RY2 | 17609252 | Gq/11 | supports the family but not the gene | 314 | PubMed abstract | confirmed |
| 61 | P2RY2 | 17609252 | Gi/o | does not support | 318, 320, 322, 324, 328, 330, 332, 334 | PubMed abstract | confirmed |
| 62 | P2RY2 | 17291397 | Gi/o | does not support | 319, 321, 323, 325, 329, 331, 333, 335 | PubMed abstract | confirmed |
| 63 | P2RY2 | 17291397 | Gq/11 | supports | 327 | PubMed abstract | confirmed |
| 64 | PTGER3 | 7981210 | Gq/11 | does not support | 336, 340, 344, 364 | PubMed abstract | confirmed (L1) |
| 65 | PTGER3 | 7532011 | Gq/11 | does not support | 337, 341, 345, 365 | PubMed abstract | confirmed (L4) |
| 66 | PTGER3 | 10082673 | Gq/11 | does not support | 338, 342, 346, 366 | PubMed abstract | confirmed |
| 67 | PTGER3 | 9013884 | Gq/11 | does not support | 339, 343, 347, 367 | PubMed abstract | confirmed |
| 68 | PTGER3 | 7981210 | Gi/o | supports the family but not the gene | 352, 376 | PubMed abstract | confirmed |
| 69 | PTGER3 | 7532011 | Gi/o | supports the family but not the gene | 357, 381 | PubMed abstract | confirmed (L4) |
| 70 | PTGER3 | 10082673 | Gi/o | supports the family but not the gene | 362 | PubMed abstract | confirmed |
| 71 | PTGER3 | 9013884 | Gi/o | supports the family but not the gene | 371 | PubMed abstract | confirmed (L9) |
| 72 | RXFP2 | 15649866 | Gi/o | does not support | 385, 391, 397, 409, 421, 427, 433, 439 | PubMed abstract | confirmed |
| 73 | RXFP2 | 11809971 | Gi/o | does not support | 386, 392, 398, 410, 422, 428, 434, 440 | PubMed abstract | confirmed |
| 74 | RXFP2 | 12114498 | Gi/o | does not support | 388, 394, 400, 412, 424, 430, 436, 442 | PubMed abstract | confirmed |
| 75 | RXFP2 | 12506116 | Gi/o | not about this receptor | 389, 395, 401, 413, 425, 431, 437, 443 | PubMed abstract | corrected (C1) |
| 76 | RXFP2 | 16569707 | Gi/o | supports the family but not the gene | 390, 426 | PubMed abstract | confirmed |
| 77 | RXFP2 | 16569707 | Gi/o | does not support | 396 | PubMed abstract | confirmed |
| 78 | RXFP2 | 11809971 | Gs | supports the family but not the gene | 404 | PubMed abstract | confirmed |
| 79 | RXFP2 | 15123806 | Gs | does not support | 405, 417 | PubMed abstract | confirmed (L7) |
| 80 | RXFP2 | 12506116 | Gs | not about this receptor | 407, 419 | PubMed abstract | corrected (C1) |
| 81 | RXFP2 | 15649866 | Gs | supports the family but not the gene | 415 | PubMed abstract | confirmed |
| 82 | RXFP2 | 15123806 | Gi/o | supports the family but not the gene | 441 | PubMed abstract | confirmed |
| 83 | S1PR5 | 10799507 | G12/13 | does not support | 444, 446 | PubMed abstract | confirmed (L8) |
| 84 | S1PR5 | 10799507 | Gi/o | supports the family but not the gene | 450, 460 | PubMed abstract | confirmed |
| 85 | S1PR5 | 11069896 | Gi/o | supports the family but not the gene | 455 | PubMed abstract | confirmed |

Legend: C1 section 2; L1-L10 and Q1 section 3.

## 7. Sources (PubMed records read through the connector, 27 November 2026)

According to PubMed. ADORA2B: 10496952 (no DOI in the record), 7560091 [doi](https://doi.org/10.1172/JCI118245).
CHRM2: 7608168 [doi](https://doi.org/10.1074/jbc.270.27.16070), 2841607 [doi](https://doi.org/10.1038/334434a0).
CRHR2: 9326293 [doi](https://doi.org/10.1046/j.1471-4159.1997.69041640.x), 7846062
[doi](https://doi.org/10.1073/pnas.92.3.836), 7755719 [doi](https://doi.org/10.1073/pnas.92.4.1108), 11416224
[doi](https://doi.org/10.1073/pnas.121165198), 7565810 [doi](https://doi.org/10.1210/mend.9.5.7565810), 8536644
[doi](https://doi.org/10.1210/endo.137.1.8536644), 9199241 [doi](https://doi.org/10.1016/s0167-4781(97)00047-x),
9717834 [doi](https://doi.org/10.1210/mend.12.8.0145), 10336722
[doi](https://doi.org/10.1046/j.1365-2826.1999.00348.x). FFAR2: 12684041
[doi](https://doi.org/10.1016/s0006-291x(03)00488-1), 12711604 [doi](https://doi.org/10.1074/jbc.M301403200),
12496283 [doi](https://doi.org/10.1074/jbc.M211609200). GALR2: 9578584 [doi](https://doi.org/10.1021/bi980047l),
9578554 [doi](https://doi.org/10.1021/bi9728405), 9427506 [doi](https://doi.org/10.1016/s0169-328x(97)00210-6),
9880084 [doi](https://doi.org/10.1016/s0196-9781(98)00133-8), 9685625
[doi](https://doi.org/10.1016/s0169-328x(98)00116-8), 9832122
[doi](https://doi.org/10.1046/j.1471-4159.1998.71062252.x), 9305929 [doi](https://doi.org/10.1074/jbc.272.39.24612),
10980593 [doi](https://doi.org/10.1038/sj.onc.1203777). GPR55: 17876302 [doi](https://doi.org/10.1038/sj.bjp.0707460),
18263732 [doi](https://doi.org/10.1073/pnas.0711278105), 17906678 [doi](https://doi.org/10.1038/sj.bjp.0707481).
HTR2A: 7651356 (no DOI in the record), 11976386 [doi](https://doi.org/10.1152/jn.00843.2001). NPY4R: 10640301 (no
DOI in the record), 9210181 [doi](https://doi.org/10.1016/s0196-9781(97)00070-3), 15308651
[doi](https://doi.org/10.1124/jpet.104.071415). OPN4: 23554393 [doi](https://doi.org/10.1098/rspb.2012.2987). P2RY2:
17609252 [doi](https://doi.org/10.1096/fj.06-7476com), 17291397 [doi](https://doi.org/10.2170/physiolsci.RP011406).
PTGER3: 7981210 [doi](https://doi.org/10.1021/bi00252a016), 7532011
[doi](https://doi.org/10.1016/0167-4889(94)00198-n), 10082673 [doi](https://doi.org/10.1006/bbrc.1998.0161), 9013884
[doi](https://doi.org/10.1016/s0014-5793(96)01468-8). RXFP2: 15649866 [doi](https://doi.org/10.1124/jpet.104.080655),
11809971 [doi](https://doi.org/10.1126/science.1065654), 12114498 [doi](https://doi.org/10.1074/jbc.C200398200),
12506116 [doi](https://doi.org/10.1074/jbc.M212457200), 16569707 [doi](https://doi.org/10.1124/mol.105.021691),
15123806 [doi](https://doi.org/10.1073/pnas.0307061101). S1PR5: 10799507
[doi](https://doi.org/10.1074/jbc.275.19.14281), 11069896 [doi](https://doi.org/10.1074/jbc.M003964200). GtoPdb's
stray references: 17604017 [doi](https://doi.org/10.1016/j.ydbio.2007.05.032), 7427106
[doi](https://doi.org/10.1136/bmj.280.6209.255-b).
