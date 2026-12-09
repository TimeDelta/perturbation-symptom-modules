# Check of batch 4 of the decision 9.99 pass (ADRA2B ... VIPR1)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch4_check.md`, the
> independent check of `batch4_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch4_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch4_check.progress.md`. Work files (scripts, the list of units, the table of section 6):
`batch4_check_work/`. Abstracts were read through the PubMed connector (according to PubMed; DOIs in section 7). The
PMC full texts and the Fukusumi/Jiang text are the saved pages in `batch4_pages/`. Holst 2004, which the batch read
through the Consensus connector and could not save, was re-read whole through the same connector (0 credits charged;
the passages checked are in `batch4_check_pages/consensus_15383539_excerpts.txt`). No measurement on any graph is
involved and none is owed on v5. No text addressed to an AI assistant was met on any page; the PubMed connector's
responses carry a notice to the tool's user requiring attribution to PubMed and DOI links, reported here and not
otherwise acted on.

## 1. Result

- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` (working tree, unmodified against HEAD,
  27 November 2026) holds 136 rows for the 13 receptors, which expand to 420 (receptor, G alpha gene, family, role,
  citation) items. `batch4.csv` holds exactly those 420: none missing, none extra, none twice.
- **Lines checked: 223 of 420** - all 174 with verdict "does not support" (162) or "not about this receptor" (12),
  and every fifth of the other 246 in file order (49). They collapse to 79 distinct (receptor, citation, family,
  verdict, quotation) units over all 44 PMIDs.
- **Tally by line: confirmed 223, corrected 0, not found 0.** Of the 223, 38 lines (11 units) hold with a stated
  limit (section 3).
- **Quotations:** every quotation on a checked line is in the source its line names, word for word, apart from the
  renderings of section 4 (Greek letters written out, "+/-" for "±"), which are not counted as corrections.
- **PMIDs:** each of the 44 PMIDs is the paper its line describes (title, journal, year, authors from the PubMed
  record), and for every receptor the batch's PMIDs are the reference list of the primary transduction record in the
  saved GtoPdb file (ADRA2B's record lists two more that the table does not carry: 36101495 and one without a PMID).
- **Verdicts:** none is overturned. Two sentences of the report are qualified (R1, R2, section 5).
- **The broken reference (MRGPRD, PMID 15037631, 12 lines): confirmed on every point** (section 2).

## 2. The broken references of the report's section 3

1. **MRGPRD, 15037631 (csv lines 253, 255, 257, 267 Gq/11; 259, 261, 263, 265, 269, 271, 273, 275 Gi/o): confirmed,
   "not about this receptor".** PubMed's record for 15037631 is Qi X, Tang J, Pramanik R, Schultz RM, Shirasawa S,
   Sasazuki T, Han J, Chen G, "p38 MAPK activation selectively induces cell death in K-ras-mutated human colon cancer
   cells through regulation of vitamin D receptor", J Biol Chem 279(21):22138-44, doi 10.1074/jbc.M313964200,
   e-published 22 March 2004. Title, abstract and MeSH terms name no G-protein-coupled receptor. The saved GtoPdb
   file for target 152 (`batch4_pages/gtopdb_target_152_transduction.json`) carries the same PMID with the same
   authors and title, so the wrong PMID is in GtoPdb's own entry, as the batch says.
   The candidate the batch names is also as described: PubMed's record for 15037633 is Shinohara T, Harada M, Ogi K,
   et al., "Identification of a G protein-coupled receptor specifically responsive to beta-alanine", J Biol Chem
   279(22):23559-64, doi 10.1074/jbc.M314240200, e-published 22 March 2004. Abstract: "We isolated a cDNA encoding an
   orphan G protein-coupled receptor, TGR7, which has been recently reported to correspond to MrgD." and "In
   addition, beta-alanine decreased forskolin-stimulated cAMP production in cells expressing TGR7, suggesting that
   TGR7 couples with G proteins Gq and Gi." The saved Crozier 2007 page cites it for this coupling: "thus suggesting
   coupling to Gq and Gi proteins (Shinohara et al., 2004)" (Introduction, `batch4_pages/45c2ea3ca839348f.html`), and
   its reference list holds "Shinohara T, Harada M, Ogi K, ...". That 15037633 is the paper GtoPdb meant is the
   batch's inference ("almost certainly"); no source states it, and the evidence for it is what is listed here.
2. **GPR17, 16990797 on the Gq/11 rows (lines 169, 172, 175, 190): confirmed.** On the saved page
   (`batch4_pages/ef79c0f2bd4dc43d.html`, PMC1589991) the strings Gq, Gαq, G11 and q/11 occur 0 times. Results:
   "as P2Y12,13,14 and CysLT1 receptors can also couple to phospholipase C and increase intracellular calcium
   ([Ca2+]i) likely via Gi-protein βγ subunits (...), responses of GPR17 were also investigated by single-cell
   calcium imaging." and "GPR17 is coupled to Gi proteins and, in a similar way to many GPCRs (Milligan and Kostenis,
   2006), leading to both adenylyl cyclase inhibition and [Ca2+]i increases." The GtoPdb file for target 88 lists
   16990797 and 19625605 under its secondary Gq/G11 mechanism. Limit L7.
3. **GPR39, 15383539 on the Gs rows (lines 209, 211): confirmed, and now on the whole text.** Discussion: "Because
   there is no indication that these receptors couple through G s and cAMP, it is likely that the CRE activation is
   mediated through a G q pathway and various down-stream kinases (29,30)." "these receptors" are the ghrelin
   receptor, the neurotensin receptor (NT-R2) and GPR39, named in the sentence before. The batch read the first
   39,274 of 74,628 characters; this check read the remainder (rest of the Discussion, figure legends, references):
   it holds no Gs or cAMP statement for GPR39. GtoPdb's file for target 105 lists this paper alone under "Gs family,
   G12/G13 family" and its comment credits Gαs to references 2577 and 2578 (16284174, 16959833).
4. **SUCNR1, 23770096 and 26386312 on the Gq/11 rows (lines 302, 305, 308, 323; 300, 303, 306, 321): confirmed.**
   23770096 abstract: "These results show that GPR91 when expressed in HEK293s cells couples exclusively through the
   Gαi pathway and acts through Gαi not only to inhibit cAMP production but also to increase intracellular Ca(2+) in
   an inositol phosphate dependent mechanism via PLCβ activation." GtoPdb's file for target 166: "Several authors
   were unable to confirm the activation of the Gq/G11 in transfected HEK293 cells", citing references 33423 and
   33418 (23770096, 26386312), with 15141213 the only reference of the Gq/G11 mechanism. Limit L5 for 26386312.
5. **MAS1 (lines 243-246, 248-251): confirmed.** GtoPdb's file for target 150 reads "Transducer Gi is linked to the
   effector cAMP inhibition." with no reference tag, and 22003054 is the entry's only mechanism reference. The
   22003054 abstract reports "constitutive coupling to the G(q) protein" and nothing on Gi/o.
6. **The four sentences a keyword sweep would misattribute: confirmed.** Buccioni 2011: the Introduction sentence on
   P2Y1, 2, 4, 6 and 11 is the saved page's only occurrence of Gαq, PLC, calcium or pertussis toxin. Maillet 2003:
   "Rac activation results from activation of Rap1 through the cAMP guanine nucleotide-exchange factor (GEF) Epac1"
   and "the Gs-coupled serotonin 5-HT(4) receptor". Laniyonu 1988: "the tachykinin inhibition of
   isoproterenol-induced cAMP synthesis and this inhibition was abolished by pertussis toxin". Van Rampelbergh 1997
   (9223629): "the PACAP I and PACAP II VIP1 receptors probably activated the phospholipase C through G proteins of
   the G(q), and of the G(i)/G(o) families, respectively"; pertussis toxin "markedly inhibited the response of the
   cells expressing the PACAP II VIP1 receptor", so Gq is the PACAP I receptor's and Gi/Go the VIP1 receptor's.

## 3. Verdicts that hold with a stated limit (counted as confirmed; 38 lines)

- **L1. ADRA2B, 2840317, Gs, "does not support" (lines 9, 13).** The abstract is of a general review ("Receptors
  linked to inhibition of adenylate cyclase: additional signaling mechanisms") and names no receptor; the sentence
  quoted is about that whole class. On the Gi/o lines the batch marks the same paper "unread" for that reason. So for
  this paper the Gs verdict is a reading of an abstract the batch itself treats as too general to judge the receptor,
  and the full text is not held. The other ADRA2B citation (2553931) fails on its abstract.
- **L2. VIPR1, 8074647, Gq/11 and Gi/o, "does not support" (lines 367, 371, 375, 399; 379, 383, 387, 395, 407, 411,
  415, 419).** The abstract reports a second response, "dose-dependent increases in intracellular calcium
  concentrations ([Ca2+]i)", and concludes "recombinant and native human VIP1 receptors both couple to two distinct
  signal transduction pathways within a single cell type". It names no G protein, toxin or inositol phosphate, and by
  the report's stated convention a calcium rise alone identifies no family. The verdict holds on the abstract; this is
  the one paper of the four whose full text (not held) could bear on these rows.
- **L3. CNR1, 1902257 (lines 67, 89 Gs; 100 Gi/o).** The abstract names "specific G-protein-linked receptors" for
  aminoalkylindoles and never the cannabinoid receptor; that the site is CB1 is the batch's note, with no quotation
  behind it (the paper is GtoPdb's reference for CB1). The Gs verdict does not depend on it.
- **L4. CNR1, 7777206, Gi/o, "supports the family but not the gene" (lines 52, 129).** The evidence is activation of
  a co-expressed "G-protein-gated inwardly rectifying K+ channel (GIRK1)" in oocytes; a potassium channel is not among
  the effectors the report's convention lists (cyclase, inositol phosphates). The note says "Weak support".
- **L5. SUCNR1, 26386312, Gq/11, "does not support" (lines 300, 303, 306, 321).** The abstract is silent on Gq/11;
  "Following analyses of SUCNR1 signaling pathways" shows the full text (not held) has pathway data. The line's case
  against the coupling is GtoPdb's comment, not a sentence of the paper.
- **L6. GNRHR, 8058044, Gi/o, "does not support" (lines 151, 153, 155, 157, 161, 163, 165, 167).** The quoted
  sentence prints "G12 alpha"; the batch reads it as Gi2 alpha because the abstract describes it as transducing
  "inhibitory regulation ... of adenylyl cyclase". On either reading the sentence reports no change on agonist
  treatment and gives no Gi/o coupling.
- **L7. GPR17, 16990797, Gq/11 (lines 169, 172, 175, 190).** The page refers the calcium data in part to
  "Supplementary Figure 5 and Supplementary Results", which are not on the saved page.
- **L8. QRFPR, 12960173 (lines 280; 288, 296).** Held to character 39,180 of 46,381; the quotation and the binding
  density are inside the part held.

Also abstract-only, as the report states for all 38 such papers: every other "does not support" outside GPR17, GPR39
and QRFPR (CNR1, GNRHR, HTR4, MAS1, TACR1, VIPR1, ADRA2B, SUCNR1). 2849052 and 7965722 are truncated by PubMed
("ABSTRACT TRUNCATED AT 400 WORDS", "... AT 250 WORDS").

## 4. Renderings (not corrections)

- Quotations from the saved PMC pages write Greek letters and symbols out: "G alpha q", "G alpha i" (page: "Gαq",
  "Gαi", 21773766); "beta gamma", "[35S]GTPgammaS" ("βγ", "[35S]GTPγS", 16990797); "uM", "beta-alanine", "+/-",
  "G i/o" ("μm", "β-alanine", "±", "Gi/o", 17442834).
- 23770096: the PubMed connector returns "Gαi" and "PLCβ" where the batch writes "Galpha i" and "PLCbeta".
  30853914 (a note): "Gαi-adenylyl cyclase" against the batch's "G alpha i-adenylyl cyclase".
- The Consensus texts carry extraction glyphs ("Ca 2ϩ", "G␣ q", "G i/o and Gq") that the batch writes plainly.
- 8058044: "G12 alpha" is PubMed's own string and the batch keeps it (L6).

## 5. The report

- **R1 (section 7, "Owed").** Two of the four PMC ids whose retry is listed as owed are not table citations:
  PMC6793808 is Glass & Felder 1997 (9204917, GtoPdb's Gs reference for CB1; PubMed record) and PMC3259865 is Shemesh
  2008 (18854305, cited in GtoPdb's MAS1 comment; the batch's own progress log, line 92). The report does not say
  which papers the ids are. PMC525583 (1315042) and PMC1917575 (2169944) are table citations.
- **R2 (sections 3 and 5, GPR39 Gs "full text").** The batch held 39,274 of 74,628 characters; section 1 says so,
  section 5's table says "full text". The remainder was read by this check and changes nothing (section 2, item 3).
- Tallies recomputed from the csv and equal to the report's: 6 / 220 / 162 / 12 / 20 lines; 136 rows, of which 96
  supported, 36 with every citation failing (the eight groups of the report's section 5), 4 pending; 6 papers in full
  text. The six "supports" lines are BDKRB1 GNAQ, GNA11, GNAI1, GNAI2 and GNRHR GNAQ, GNA11.
- Statements about papers outside the table that were checked and are as the report gives them: Eason 1992
  (1322406), Proudman 2022 (36101495, saved text), Glass & Felder 1997 (9204917), Rhee 1998 (9751186), Ponimaskin
  2002 (11923294), Canals 2006 (16611642), Burghi 2019 (30853914), Holst 2007 (16959833), Van Rampelbergh 1997
  (9223629), Shinohara 2004 (15037633), and GtoPdb's comments for targets 26, 150, 166, 256, 9, 105.
- Not checked: MacKenzie 1996 (8993443) and McCulloch 2001 (11353814), described only in the report; "Consensus holds
  no text for it" for 1370820; the refusals, which were not repeated (the logs in `batch4_pages/` record them).

## 6. Every unit checked

"Quotation found in" is where this check found the string. L-numbers refer to section 3.

| # | receptor | PMID | family | batch verdict | csv lines | quotation found in | mark |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ADRA2B | 2553931 | Gi/o | supports the family but not the gene | 6, 20 | PubMed abstract | confirmed |
| 2 | ADRA2B | 2553931 | Gs | does not support | 8, 12 | PubMed abstract | confirmed |
| 3 | ADRA2B | 2840317 | Gs | does not support | 9, 13 | PubMed abstract | confirmed (L1) |
| 4 | ADRA2B | 2840317 | Gi/o | unread | 15 | PubMed abstract | confirmed |
| 5 | BDKRB1 | 9111052 | Gi/o | supports | 25 | PubMed abstract | confirmed |
| 6 | BDKRB1 | 9111052 | Gi/o | supports the family but not the gene | 30 | PubMed abstract | confirmed |
| 7 | CNR1 | 2869405 | Gi/o | supports the family but not the gene | 35, 112 | PubMed abstract | confirmed |
| 8 | CNR1 | 9242259 | Gi/o | supports the family but not the gene | 40, 117 | PubMed abstract | confirmed |
| 9 | CNR1 | 8954083 | Gi/o | does not support | 42, 53, 64, 86, 108, 119, 130, 141 | PubMed abstract | confirmed |
| 10 | CNR1 | 7556170 | Gi/o | does not support | 44, 55, 66, 88, 110, 121, 132, 143 | PubMed abstract | confirmed |
| 11 | CNR1 | 1315042 | Gi/o | supports the family but not the gene | 47, 124 | PubMed abstract | confirmed |
| 12 | CNR1 | 7777206 | Gi/o | supports the family but not the gene | 52, 129 | PubMed abstract | confirmed (L4) |
| 13 | CNR1 | 8781498 | Gi/o | supports the family but not the gene | 59, 136 | PubMed abstract | confirmed |
| 14 | CNR1 | 7775459 | Gi/o | supports the family but not the gene | 65, 142 | PubMed abstract | confirmed |
| 15 | CNR1 | 1902257 | Gs | does not support | 67, 89 | PubMed abstract | confirmed (L3) |
| 16 | CNR1 | 2869405 | Gs | does not support | 68, 90 | PubMed abstract | confirmed |
| 17 | CNR1 | 1315042 | Gs | does not support | 69, 91 | PubMed abstract | confirmed |
| 18 | CNR1 | 8781498 | Gs | does not support | 70, 92 | PubMed abstract | confirmed |
| 19 | CNR1 | 10362691 | Gs | does not support | 71, 93 | PubMed abstract | confirmed |
| 20 | CNR1 | 7472417 | Gs | does not support | 72, 94 | PubMed abstract | confirmed |
| 21 | CNR1 | 9242259 | Gs | does not support | 73, 95 | PubMed abstract | confirmed |
| 22 | CNR1 | 7777206 | Gs | does not support | 74, 96 | PubMed abstract | confirmed |
| 23 | CNR1 | 8954083 | Gs | does not support | 75, 97 | PubMed abstract | confirmed |
| 24 | CNR1 | 7775459 | Gs | does not support | 76, 98 | PubMed abstract | confirmed |
| 25 | CNR1 | 7556170 | Gs | does not support | 77, 99 | PubMed abstract | confirmed |
| 26 | CNR1 | 10362691 | Gi/o | supports the family but not the gene | 82 | PubMed abstract | confirmed |
| 27 | CNR1 | 1902257 | Gi/o | supports the family but not the gene | 100 | PubMed abstract | confirmed (L3) |
| 28 | CNR1 | 7472417 | Gi/o | supports the family but not the gene | 105 | PubMed abstract | confirmed |
| 29 | GNRHR | 8898346 | Gq/11 | supports the family but not the gene | 148 | PubMed abstract | confirmed |
| 30 | GNRHR | 8898346 | Gi/o | does not support | 150, 152, 154, 156, 160, 162, 164, 166 | PubMed abstract | confirmed |
| 31 | GNRHR | 8058044 | Gi/o | does not support | 151, 153, 155, 157, 161, 163, 165, 167 | PubMed abstract | confirmed (L6) |
| 32 | GPR17 | 21773766 | Gq/11 | does not support | 168, 171, 174, 189 | PMC page | confirmed |
| 33 | GPR17 | 16990797 | Gq/11 | does not support | 169, 172, 175, 190 | PMC page | confirmed (L7) |
| 34 | GPR17 | 19625605 | Gq/11 | supports the family but not the gene | 173 | PubMed abstract | confirmed |
| 35 | GPR17 | 21773766 | Gi/o | supports the family but not the gene | 180, 192 | PMC page | confirmed |
| 36 | GPR17 | 19625605 | Gi/o | supports the family but not the gene | 185, 197 | PubMed abstract | confirmed |
| 37 | GPR17 | 16990797 | Gi/o | supports the family but not the gene | 202 | PMC page | confirmed |
| 38 | GPR39 | 15383539 | Gq/11 | supports the family but not the gene | 207 | Consensus text | confirmed |
| 39 | GPR39 | 15383539 | Gs | does not support | 209, 211 | Consensus text | confirmed |
| 40 | HTR4 | 2849052 | G12/13 | does not support | 212, 219 | PubMed abstract | confirmed |
| 41 | HTR4 | 2314390 | G12/13 | does not support | 213, 220 | PubMed abstract | confirmed |
| 42 | HTR4 | 1319906 | G12/13 | does not support | 214, 221 | PubMed abstract | confirmed |
| 43 | HTR4 | 2169944 | G12/13 | does not support | 215, 222 | PubMed abstract | confirmed |
| 44 | HTR4 | 1311410 | G12/13 | does not support | 216, 223 | PubMed abstract | confirmed |
| 45 | HTR4 | 7965722 | G12/13 | does not support | 217, 224 | PubMed abstract | confirmed |
| 46 | HTR4 | 12819788 | G12/13 | does not support | 218, 225 | PubMed abstract | confirmed |
| 47 | HTR4 | 1319906 | Gs | supports the family but not the gene | 228 | PubMed abstract | confirmed |
| 48 | HTR4 | 7965722 | Gs | does not support | 231, 238 | PubMed abstract | confirmed |
| 49 | HTR4 | 2314390 | Gs | supports the family but not the gene | 234 | PubMed abstract | confirmed |
| 50 | MAS1 | 22003054 | Gq/11 | supports the family but not the gene | 240 | PubMed abstract | confirmed |
| 51 | MAS1 | 22003054 | Gi/o | does not support | 243, 244, 245, 246, 248, 249, 250, 251 | PubMed abstract | confirmed |
| 52 | MRGPRD | 15037631 | Gq/11 | not about this receptor | 253, 255, 257, 267 | PubMed abstract | confirmed |
| 53 | MRGPRD | 17442834 | Gq/11 | supports the family but not the gene | 254 | PMC page | confirmed |
| 54 | MRGPRD | 15037631 | Gi/o | not about this receptor | 259, 261, 263, 265, 269, 271, 273, 275 | PubMed abstract | confirmed |
| 55 | MRGPRD | 17442834 | Gi/o | supports the family but not the gene | 264, 274 | PMC page | confirmed |
| 56 | QRFPR | 12960173 | Gq/11 | supports the family but not the gene | 280 | Consensus text | confirmed (L8) |
| 57 | QRFPR | 12714592 | Gi/o | does not support | 283, 285, 287, 289, 293, 295, 297, 299 | Consensus text | confirmed |
| 58 | QRFPR | 12960173 | Gi/o | supports the family but not the gene | 288, 296 | Consensus text | confirmed (L8) |
| 59 | SUCNR1 | 26386312 | Gq/11 | does not support | 300, 303, 306, 321 | PubMed abstract | confirmed (L5) |
| 60 | SUCNR1 | 23770096 | Gq/11 | does not support | 302, 305, 308, 323 | PubMed abstract | confirmed |
| 61 | SUCNR1 | 26386312 | Gi/o | supports the family but not the gene | 309 | PubMed abstract | confirmed |
| 62 | SUCNR1 | 23770096 | Gi/o | supports the family but not the gene | 314, 326 | PubMed abstract | confirmed |
| 63 | SUCNR1 | 15141213 | Gi/o | unread | 319, 331 | PubMed abstract | confirmed |
| 64 | TACR1 | 20504688 | Gq/11 | supports the family but not the gene | 336, 341, 346 | PubMed abstract | confirmed |
| 65 | TACR1 | 20504688 | Gs | does not support | 351, 361 | PubMed abstract | confirmed |
| 66 | TACR1 | 2461321 | Gs | does not support | 352, 362 | PubMed abstract | confirmed |
| 67 | TACR1 | 12065752 | Gs | supports the family but not the gene | 353 | PubMed abstract | confirmed |
| 68 | TACR1 | 8903968 | Gs | does not support | 355, 365 | PubMed abstract | confirmed |
| 69 | TACR1 | 1370820 | Gq/11 | supports the family but not the gene | 359 | PubMed abstract | confirmed |
| 70 | VIPR1 | 8390245 | Gq/11 | does not support | 366, 370, 374, 398 | PubMed abstract | confirmed |
| 71 | VIPR1 | 8074647 | Gq/11 | does not support | 367, 371, 375, 399 | PubMed abstract | confirmed (L2) |
| 72 | VIPR1 | 208077 | Gq/11 | does not support | 368, 372, 376, 400 | PubMed abstract | confirmed |
| 73 | VIPR1 | 8791009 | Gq/11 | does not support | 369, 373, 377, 401 | PubMed abstract | confirmed |
| 74 | VIPR1 | 8390245 | Gi/o | does not support | 378, 382, 386, 394, 406, 410, 414, 418 | PubMed abstract | confirmed |
| 75 | VIPR1 | 8074647 | Gi/o | does not support | 379, 383, 387, 395, 407, 411, 415, 419 | PubMed abstract | confirmed (L2) |
| 76 | VIPR1 | 208077 | Gi/o | does not support | 380, 384, 388, 396, 408, 412, 416, 420 | PubMed abstract | confirmed |
| 77 | VIPR1 | 8791009 | Gi/o | does not support | 381, 385, 389, 397, 409, 413, 417, 421 | PubMed abstract | confirmed |
| 78 | VIPR1 | 8074647 | Gs | supports the family but not the gene | 391 | PubMed abstract | confirmed |
| 79 | VIPR1 | 208077 | Gs | supports the family but not the gene | 404 | PubMed abstract | confirmed |

## 7. Sources

According to PubMed (records read through the PubMed connector, 27 November 2026). DOIs of the table citations that
have one: 208077 [10.1073/pnas.75.6.2772](https://doi.org/10.1073/pnas.75.6.2772); 1315042
[10.1073/pnas.89.9.3825](https://doi.org/10.1073/pnas.89.9.3825); 1319906
[10.1016/0014-2999(92)90272-6](https://doi.org/10.1016/0014-2999(92)90272-6); 2169944
[10.1111/j.1476-5381.1990.tb14108.x](https://doi.org/10.1111/j.1476-5381.1990.tb14108.x); 2461321
[10.1016/0014-5793(88)80365-x](https://doi.org/10.1016/0014-5793(88)80365-x); 2840317
[10.1096/fasebj.2.11.2840317](https://doi.org/10.1096/fasebj.2.11.2840317); 7472417
[10.1523/JNEUROSCI.15-10-06552.1995](https://doi.org/10.1523/JNEUROSCI.15-10-06552.1995); 7556170
[10.1111/j.1432-1033.1995.tb20780.x](https://doi.org/10.1111/j.1432-1033.1995.tb20780.x); 7775459
[10.1074/jbc.270.23.13973](https://doi.org/10.1074/jbc.270.23.13973); 7777206
[10.1016/0304-3940(95)11289-9](https://doi.org/10.1016/0304-3940(95)11289-9); 8074647
[10.1006/bbrc.1994.2160](https://doi.org/10.1006/bbrc.1994.2160); 8390245
[10.1006/bbrc.1993.1658](https://doi.org/10.1006/bbrc.1993.1658); 8781498
[10.1016/0006-2952(96)00419-4](https://doi.org/10.1016/0006-2952(96)00419-4); 8791009
[10.1016/0014-2999(96)00096-9](https://doi.org/10.1016/0014-2999(96)00096-9); 8898346
[10.1016/0303-7207(96)03868-3](https://doi.org/10.1016/0303-7207(96)03868-3); 8903968
[10.3109/10799899509045244](https://doi.org/10.3109/10799899509045244); 8954083
[10.1006/bbrc.1996.1757](https://doi.org/10.1006/bbrc.1996.1757); 9111052
[10.1074/jbc.272.17.11420](https://doi.org/10.1074/jbc.272.17.11420); 9242259
[10.1152/jn.1997.78.1.43](https://doi.org/10.1152/jn.1997.78.1.43); 10362691
[10.1152/ajpheart.1999.276.6.H2085](https://doi.org/10.1152/ajpheart.1999.276.6.H2085); 12065752
[10.1124/mol.62.1.30](https://doi.org/10.1124/mol.62.1.30); 12714592
[10.1074/jbc.M302945200](https://doi.org/10.1074/jbc.M302945200); 12819788
[10.1038/ncb1007](https://doi.org/10.1038/ncb1007); 12960173
[10.1074/jbc.M305270200](https://doi.org/10.1074/jbc.M305270200); 15037631
[10.1074/jbc.M313964200](https://doi.org/10.1074/jbc.M313964200); 15141213
[10.1038/nature02488](https://doi.org/10.1038/nature02488); 15383539
[10.1074/jbc.M407676200](https://doi.org/10.1074/jbc.M407676200); 16990797
[10.1038/sj.emboj.7601341](https://doi.org/10.1038/sj.emboj.7601341); 17442834
[10.1523/JNEUROSCI.4932-06.2007](https://doi.org/10.1523/JNEUROSCI.4932-06.2007); 19625605
[10.1152/ajpcell.00658.2008](https://doi.org/10.1152/ajpcell.00658.2008); 20504688
[10.1016/0197-0186(91)90180-l](https://doi.org/10.1016/0197-0186(91)90180-l); 21773766
[10.1007/s11302-011-9245-8](https://doi.org/10.1007/s11302-011-9245-8); 22003054
[10.1152/ajpheart.00723.2011](https://doi.org/10.1152/ajpheart.00723.2011); 23770096
[10.1016/j.febslet.2013.05.067](https://doi.org/10.1016/j.febslet.2013.05.067); 26386312
[10.1016/j.bcp.2015.09.010](https://doi.org/10.1016/j.bcp.2015.09.010). PubMed gives no DOI for 1311410, 1370820,
1902257, 2314390, 2553931, 2849052, 2869405, 7965722 and 8058044.

Papers outside the table: 15037633 [10.1074/jbc.M314240200](https://doi.org/10.1074/jbc.M314240200); 9223629
[10.1016/s0167-4889(97)00028-1](https://doi.org/10.1016/s0167-4889(97)00028-1); 30853914
[10.3389/fphar.2019.00146](https://doi.org/10.3389/fphar.2019.00146); 16611642
[10.1074/jbc.M601121200](https://doi.org/10.1074/jbc.M601121200); 16959833
[10.1210/en.2006-0933](https://doi.org/10.1210/en.2006-0933); 9204917
[10.1523/JNEUROSCI.17-14-05327.1997](https://doi.org/10.1523/JNEUROSCI.17-14-05327.1997); 11923294
[10.1074/jbc.M112216200](https://doi.org/10.1074/jbc.M112216200); 9751186
[10.1046/j.1471-4159.1998.71041525.x](https://doi.org/10.1046/j.1471-4159.1998.71041525.x); 36101495
[10.1002/prp2.1003](https://doi.org/10.1002/prp2.1003); 1322406 (no DOI in PubMed).

Saved pages used: `batch4_pages/f3692694d0bdbc17.html` (PMC3224640), `ef79c0f2bd4dc43d.html` (PMC1589991),
`45c2ea3ca839348f.html` (PMC6672314), `c392dc9e803cf775.html` (PMC6578016), `f2129675f872132b.html` (PMC392646),
`28b174511a0829be.txt` (PMC9471048), `consensus_fukusumi2003_jiang2003.txt`, the 13 `gtopdb_target_*` and 16
`gtopdb_ref_*` JSON files, and the three attempt logs. Saved by this check:
`batch4_check_pages/consensus_15383539_excerpts.txt` (sha256 37551ec7...; excerpts, not the whole text).

## 8. Owed

- Nothing on any graph.
- Unchanged from the batch: full text of He 2004 (15141213) and of Pugliese 2009 (19625605); full texts of the 38
  papers held by abstract, of which Sreedharan 1994 (8074647, L2) and Limbird 1988 (2840317, L1) are the two whose
  text bears on rows listed as failing on every citation.
- The confirmation, by a source that says so, that 15037633 is the paper GtoPdb's MRGPRD entry meant.
