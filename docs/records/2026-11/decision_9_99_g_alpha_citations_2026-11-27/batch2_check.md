# Check of batch 2 of the decision 9.99 pass (ADGRG1 ... S1PR3)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch2_check.md`, the
> independent check of `batch2_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch2_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch2_check.progress.md`. Work files (scripts, the list of units, the table of section 6):
`batch2_check_work/`. Abstracts and one full text were read through the PubMed connector (according to PubMed; DOIs
in section 7); two full texts were re-read through the Consensus connector (0 credits charged; saved in
`batch2_check_pages/`); the other full texts are the saved pages in `batch2_pages/`. No measurement on any graph is
involved and none is owed on v5. No text addressed to an AI assistant was met on any page; the PubMed connector's
responses carry a notice to the tool's user requiring attribution to PubMed and DOI links, reported here and not
otherwise acted on.

## 1. Result

- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` (working tree, 27 November 2026) holds
  152 rows for the 13 receptors, which expand to 534 (receptor, G alpha gene, family, role, citation) items.
  `batch2.csv` holds exactly those 534: none missing, none extra, none twice.
- **Lines checked: 303 of 534** - all 246 with verdict "does not support" (224) or "not about this receptor" (22),
  and every fifth of the other 288 in file order (57). They collapse to 86 distinct (receptor, citation, family,
  verdict, quotation) units over all 45 PMIDs.
- **Tally by line: confirmed 271, corrected 32, not found 0.**
- **Quotations:** every quotation on a checked line is in the source, word for word, with one correction (C1, 12
  lines: the string is PubMed's rendering of the abstract while the line names the saved PMC page, which prints
  Greek letters) and two renderings that are not counted as corrections (section 4).
- **PMIDs:** each of the 45 PMIDs is the paper its line describes (title, journal, year, authors from the PubMed
  record), and for every receptor the batch's PMIDs equal the reference list of the primary transduction record in
  the saved GtoPdb file.
- **Verdicts:** no verdict is overturned. The five corrections are to where a string was read, a `held` value, two
  notes and a system/species column (section 2). Six verdicts hold with a stated limit (section 3). One sentence of
  the report is qualified (R1, section 5).

## 2. Corrections (32 lines)

- **C1. 10323586, OPRM1 (csv lines 214, 231, 248, 333 Gq/11; 265, 282, 299, 316, 350, 367, 384, 401 Gi/o; 12
  lines): where the string was read.** `where_read` names the saved PMC page (`batch2_pages/651ac953d341517a.html`).
  The page reads "This study indicates that μ-opioid receptors, but not δ- or κ-opioid receptors, modulate somatic
  calcium channel currents in mouse PAG neurons." (Summary, point 6). The quoted string, "mu-opioid receptors, but
  not delta- or kappa-opioid receptors", is PubMed's rendering and is word for word in the PubMed abstract.
  Correction: name the PubMed abstract for the string, or quote the page's own letters; the full text remains what
  was held. Verdict unaffected: the saved full text holds no pertussis toxin and names no G alpha; "G-protein" occurs
  only where other groups' work is cited (e.g. "a number of studies have demonstrated δ-opioid receptor stimulation
  of G-protein activity in mouse PAG (see Garzon et al., 1997)", Discussion).
- **C2. 6143332, ADRB1 Gi/o (csv lines 17, 33 in the sample; the same value is on all 10 lines of this PMID):
  `held`.** The column reads "abstract". The PubMed record reads "[Abstract not available]", `where_read` says
  "record without abstract", and the report's own table (section 1) puts this paper under "nothing (no abstract, no
  full text)". Correction: `held` should say that nothing is held. Verdict ("unread") unaffected.
- **C3. 12496346, OPRM1 Gq/11 (csv lines 218, 235, 252, 337): the note refers to a quotation the line does not
  carry.** The note says "Gi/o appears only as framing (the quoted Introduction sentence ...)"; the quotation field
  of these four lines is empty. The sentence is on the Gi/o lines of the same paper and is on the saved page word for
  word (`batch2_pages/0867c505030143dc.html`, Introduction). Correction: carry the sentence on these lines or drop
  "quoted". Verdict unaffected: the saved page has no Gq/11 statement and no transducer experiment.
- **C4. 12574419, GPR6 Gs (csv lines 88, 92): same defect.** The note ends "The quoted sentence is about GPR12 in
  Xenopus oocytes"; the quotation field is empty (the sentence is on the Gi/o lines). Verdict unaffected.
- **C5. 14500680, PTAFR (csv lines 441, 446, 451, 476 Gq/11; 456, 461, 466, 471, 481, 486, 491, 496 Gi/o; 12
  lines): system and species columns carry the wording of the other Lukashova paper.** They read "both per abstract
  (monocytic cell lines; transfected COS-7)" and "human". That fits 11309383, whose abstract says "the monocytic cell
  lines U937 and MonoMac-1" and "the human PAF receptor (PAFR)". The 14500680 abstract names one line, "the monocytic
  cell line MonoMac-1 as well as in COS-7 cells transfected with PAFR and Jak2 cDNAs", and does not state the
  receptor's species (its MeSH terms include "Humans"). Quotation and verdict hold.

## 3. Verdicts that hold with a stated limit (counted as confirmed)

- **A1. 8637576, OPRM1 (12 lines), "not about this receptor".** Holds for the record: title "Modulation of Ca2+
  channels by G-protein beta gamma subunits"; the abstract's only receptor agonist is noradrenaline ("occludes
  modulation of N-type channels by noradrenaline"); MeSH has "Norepinephrine" and no opioid term. Abstract only; what
  the full text holds has no quotation behind it. GtoPdb does list this PMID on the mu receptor's primary record
  (`gtopdb_319_transduction.json`), so it is the paper the table cites.
- **A2. 12574419, GPR6 (10 lines), "not about this receptor".** Holds on the saved full text: "GPR6" occurs four
  times, each as a relative of GPR12 (phylogenetic tree; "57% and 58% with the orphan receptors GPR3 and GPR6,
  respectively"); no GPR6 experiment. The quoted Gi/o sentence follows "we excluded Gq as α subunit" and both are
  about GPR12 in oocytes (Results, Fig. 3C).
- **A3. 12496346, OPRM1 Gi/o (8 lines), "does not support", beside 9030567 Gi/o, "supports the family".** Both rest
  on framing and neither has a toxin or G alpha experiment in what was read: 9030567's abstract opens "While acute
  activation of inhibitory Gi/o-coupled receptors leads to inhibition of adenylyl cyclase" and then reports the mu
  receptor inhibiting cyclase isozymes; 12496346 says "receptors coupled to Gi/o (18)" of GIRK2-null mice in general
  and "inhibitory G protein-coupled receptor agonists" of morphine and clonidine. The batch states both readings in
  its notes; the difference in label is recorded here.
- **A4. 9013884, PTGER4 Gi/o (8 lines), "does not support".** Holds, judging who the sentence is about: the receptor
  assayed is the hybrid "containing the N-terminal main portion of the Gi-coupled rat EP(3beta)R including the 7th
  transmembrane domain and the intracellular C-terminal domain of the Gs-coupled human EP4R", and "the hybrid
  receptor behaved both in binding and in functional coupling characteristics as the native rat EP(3beta)R". No EP4
  receptor is assayed. Abstract only.
- **A5. 9915816, CXCR1 Gq/11 (4 lines), "does not support".** Holds: Galphaqz5 "resembles Galphai in susceptibility
  to activation by Gi-coupled receptors", and the abstract sets Gi-coupled receptors against "receptors coupled to
  two other G proteins, Gs and Gq". Abstract only.
- **A6. Abstract-level "does not support" where the abstract speaks against or beside the row.** 7595566 Gq/11
  ("those of Gq, G12, or G13 inhibited the opioid response"; PubMed's abstract ends "(ABSTRACT TRUNCATED AT 250
  WORDS)"); 8863832 Gq/11 ("but not to the alpha subunits of other G proteins"; which others is not in the
  abstract); 7494457 Gq/11 (phospholipase C "through Gi1 alpha"); 12915402 Gi/o ("had no effect on basal or
  forskolin-stimulated cAMP levels"); 14617636 Gi/o ("pertussis toxin-insensitive G alpha(q)"); 11309383 and 14500680
  (G-protein-independent Tyk2 and Jak2 activation, no family named). Each holds for the abstract; full texts unread,
  as each note says.

The silent-abstract lines (ADGRG1 21768377 Gq/11; ADRB1 12106601 Gi/o; CXCR1 12627953 Gq/11; FZD6 16936075; GPR6
19059244 Gi/o; MRGPRX2 16979137; OPRM1 9030567, 8643659, 8097884, 8752140, 12519790, 7643119, 2440052, 8863841,
7746271, 7996199, 8700117 on Gq/11 and 12519790, 2440052, 7996199 on Gi/o; S1PR3 10383399 G12/13) were each read
against the PubMed abstract: none names the row's family for the receptor. On full text: LPAR4 12724320 (the only
occurrence of Gq/11 or G12/13 is the Introduction sentence about "These three G protein-coupled receptors",
Edg-2/LPA1, Edg-4/LPA2 and Edg-7/LPA3; "Rho" does not occur; the Gi/o inference is drawn for mock-transfected cells,
"suggesting the existence of endogenous LPA receptors coupling with pertussis toxin-sensitive G protein (Gi/o)");
PTAFR 22570732 Gq/11 (no occurrence of Gq, G11, phospholipase C or "insensitive" in the saved XML).

Sampled "supports" and "supports the family" lines confirmed as labelled: 23001883 G12/13 GNA13 (review,
secondhand, "likely couples"); 12106601 Gs GNAS (receptor-Gs-alpha fusion); 10188995, 9915816, 12627953 CXCR1 Gi/o;
19059244 GPR6 Gs; 12915402 MRGPRX2 Gq/11 (inferred from Ca2+); 15823563 MRGPRX2 Gi/o; 9030567, 7643119, 8700117,
8752140, 7494457, 7746271, 8643659, 8863832 OPRM1 Gi/o at family level; 8863841 (the toxin experiment in the
abstract is on the delta agonist DPDPE, the conclusion covers both receptors, as the note says); 7595566 GNAI3 and
GNAZ and 8097884 GNAO1 at gene level; 9575824 OXTR both families; 14617636 PTAFR Gq/11; 16920964 and 22570732 PTAFR
Gi/o; 10383399 S1PR3 Gi/o (weak, as the note says); 10488065 S1PR3 (human Edg-3: "The cDNAs encoding full-length
human Edg-3 and rat Edg-5/H218"; G12 not reported for Edg-3). The sampled "unread" lines (6143332; the four GRM1
reviews; 10795906 for Gi/o) match their records: no abstract, or an abstract that names no transducer family for the
row.

## 4. Renderings, not counted as corrections

- **23001883 (line of GNA13).** The connector's full text reads "GPR56 likely couples to Gα12/13 to activate RhoA.
  Indeed, the expression of the dominant negative mutant of Gα13 blunted ..." (section "Collagen III mediated GPR56
  signaling"); the batch writes "Galpha12/13", "Galpha13". Otherwise word for word. The sentence does not itself name
  the cells; "NIH 3T3 as host cells that express an abundance of endogenous GPR56" is two paragraphs earlier, about
  the RhoA pull-down of the same reference 58.
- **12724320 and 10488065.** The Consensus text carries extraction glyphs and spacing ("Ca 2ϩ", "ϳ2-fold",
  "G i/o"); the batch's strings are the same sentences with those normalised ("Ca2+", "~2-fold", "Gi/o").

## 5. The report (`batch2_report.md`)

- Counts recomputed from the csv and all match: lines 18 / 196 / 224 / 22 / 74; rows 12 / 72 / 14 / 32 / 22 with
  the receptor split given (LPAR4 14; FZD6 12, GPR6 8, OPRM1 4, PTGER4 8; ADRB1 8, GRM1 14); OPRM1 Gq/11 68 lines;
  GRM1 56 lines; 7 pairs in full text.
- Section 3's table agrees with the saved GtoPdb files for every target (primary and secondary reference lists and
  the comments quoted).
- **R1.** OPRM1 paragraph: "Three of the 17 were read in full (10323586, 12496346, and the PMC page of 7996199,
  which holds the abstract only)". Two were read in full; the third is, as the same sentence says, an abstract. The
  csv has it right (`held` = abstract for 7996199), and section 1 of the report lists two.
- The report's section 1 lists 6143332 as "nothing" held, which is right; the csv column differs (C2).

## 6. Table of units

One row per (receptor, citation, family, verdict, quotation) unit; csv line numbers count the header as line 1.

| receptor | PMID | family | verdict | csv lines | n | quotation found in | status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ADGRG1 | 21768377 | Gq/11 | does not support | 2, 8, 10, 12 | 4 | no quotation on the line | confirmed |
| ADGRG1 | 23001883 | G12/13 | supports | 7 | 1 | PubMed connector full text (Galpha for Gα) | confirmed |
| ADRB1 | 12106601 | Gi/o | does not support | 14, 16, 18, 22, 26, 28, 30, 32 | 8 | no quotation on the line | confirmed |
| ADRB1 | 6143332 | Gi/o | unread | 17, 33 | 2 | no quotation on the line | corrected (C2) |
| ADRB1 | 12106601 | Gs | supports | 24 | 1 | PubMed abstract | confirmed |
| CXCR1 | 9915816 | Gq/11 | does not support | 34, 37, 40, 55 | 4 | PubMed abstract | confirmed |
| CXCR1 | 12627953 | Gq/11 | does not support | 36, 39, 42, 57 | 4 | no quotation on the line | confirmed |
| CXCR1 | 10188995 | Gi/o | supports the family but not the gene | 44 | 1 | PubMed abstract | confirmed |
| CXCR1 | 9915816 | Gi/o | supports the family but not the gene | 49, 61 | 2 | PubMed abstract | confirmed |
| CXCR1 | 12627953 | Gi/o | supports the family but not the gene | 54, 66 | 2 | PubMed abstract | confirmed |
| FZD6 | 16936075 | Gq/11 | does not support | 70-72, 77 | 4 | PubMed abstract | confirmed |
| FZD6 | 16936075 | Gi/o | does not support | 73-76, 78-81 | 8 | PubMed abstract | confirmed |
| GPR6 | 12574419 | Gi/o | not about this receptor | 82, 84, 86, 90, 94, 96, 98, 100 | 8 | saved page | confirmed |
| GPR6 | 19059244 | Gi/o | does not support | 83, 85, 87, 91, 95, 97, 99, 101 | 8 | no quotation on the line | confirmed |
| GPR6 | 12574419 | Gs | not about this receptor | 88, 92 | 2 | no quotation on the line | corrected (C4) |
| GPR6 | 19059244 | Gs | supports the family but not the gene | 93 | 1 | PubMed abstract | confirmed |
| GRM1 | 9974152 | Gq/11 | unread | 106 | 1 | no quotation on the line | confirmed |
| GRM1 | 9131252 | Gq/11 | unread | 111 | 1 | no quotation on the line | confirmed |
| GRM1 | 19112153 | Gi/o | unread | 116, 156 | 2 | no quotation on the line | confirmed |
| GRM1 | 7623957 | Gi/o | unread | 121 | 1 | no quotation on the line | confirmed |
| GRM1 | 9974152 | Gs | unread | 126 | 1 | no quotation on the line | confirmed |
| GRM1 | 9131252 | Gi/o | unread | 131, 151 | 2 | no quotation on the line | confirmed |
| GRM1 | 19112153 | Gq/11 | unread | 136 | 1 | no quotation on the line | confirmed |
| GRM1 | 7623957 | Gs | unread | 141 | 1 | no quotation on the line | confirmed |
| GRM1 | 9974152 | Gi/o | unread | 146 | 1 | no quotation on the line | confirmed |
| LPAR4 | 12724320 | Gq/11 | does not support | 158, 161-162, 168 | 4 | Consensus full text, re-read and saved | confirmed |
| LPAR4 | 12724320 | G12/13 | does not support | 159-160 | 2 | Consensus full text, re-read and saved | confirmed |
| LPAR4 | 12724320 | Gi/o | does not support | 163-165, 167, 170-173 | 8 | Consensus full text, re-read and saved | confirmed |
| MRGPRX2 | 12915402 | Gq/11 | supports the family but not the gene | 175, 196 | 2 | PubMed abstract | confirmed |
| MRGPRX2 | 16979137 | Gq/11 | does not support | 176, 179, 182, 197 | 4 | PubMed abstract | confirmed |
| MRGPRX2 | 15823563 | Gi/o | supports the family but not the gene | 183 | 1 | PubMed abstract | confirmed |
| MRGPRX2 | 12915402 | Gi/o | does not support | 184, 187, 190, 193, 199, 202, 205, 208 | 8 | PubMed abstract | confirmed |
| MRGPRX2 | 16979137 | Gi/o | does not support | 185, 188, 191, 194, 200, 203, 206, 209 | 8 | PubMed abstract | confirmed |
| OPRM1 | 9030567 | Gq/11 | does not support | 210, 227, 244, 329 | 4 | no quotation on the line | confirmed |
| OPRM1 | 8643659 | Gq/11 | does not support | 211, 228, 245, 330 | 4 | no quotation on the line | confirmed |
| OPRM1 | 8097884 | Gq/11 | does not support | 212, 229, 246, 331 | 4 | no quotation on the line | confirmed |
| OPRM1 | 7595566 | Gq/11 | does not support | 213, 230, 247, 332 | 4 | PubMed abstract | confirmed |
| OPRM1 | 10323586 | Gq/11 | does not support | 214, 231, 248, 333 | 4 | PubMed abstract (not the saved page as written) | corrected (C1) |
| OPRM1 | 8752140 | Gq/11 | does not support | 215, 232, 249, 334 | 4 | no quotation on the line | confirmed |
| OPRM1 | 8637576 | Gq/11 | not about this receptor | 216, 233, 250, 335 | 4 | PubMed abstract | confirmed |
| OPRM1 | 12519790 | Gq/11 | does not support | 217, 234, 251, 336 | 4 | PubMed abstract | confirmed |
| OPRM1 | 12496346 | Gq/11 | does not support | 218, 235, 252, 337 | 4 | no quotation on the line | corrected (C3) |
| OPRM1 | 7643119 | Gq/11 | does not support | 219, 236, 253, 338 | 4 | no quotation on the line | confirmed |
| OPRM1 | 8863832 | Gq/11 | does not support | 220, 237, 254, 339 | 4 | PubMed abstract | confirmed |
| OPRM1 | 2440052 | Gq/11 | does not support | 221, 238, 255, 340 | 4 | PubMed abstract | confirmed |
| OPRM1 | 8863841 | Gq/11 | does not support | 222, 239, 256, 341 | 4 | no quotation on the line | confirmed |
| OPRM1 | 7746271 | Gq/11 | does not support | 223, 240, 257, 342 | 4 | no quotation on the line | confirmed |
| OPRM1 | 7996199 | Gq/11 | does not support | 224, 241, 258, 343 | 4 | PubMed abstract | confirmed |
| OPRM1 | 7494457 | Gq/11 | does not support | 225, 242, 259, 344 | 4 | PubMed abstract | confirmed |
| OPRM1 | 8700117 | Gq/11 | does not support | 226, 243, 260, 345 | 4 | no quotation on the line | confirmed |
| OPRM1 | 9030567 | Gi/o | supports the family but not the gene | 261, 363 | 2 | PubMed abstract | confirmed |
| OPRM1 | 10323586 | Gi/o | does not support | 265, 282, 299, 316, 350, 367, 384, 401 | 8 | PubMed abstract (not the saved page as written) | corrected (C1) |
| OPRM1 | 8637576 | Gi/o | not about this receptor | 267, 284, 301, 318, 352, 369, 386, 403 | 8 | PubMed abstract | confirmed |
| OPRM1 | 12519790 | Gi/o | does not support | 268, 285, 302, 319, 353, 370, 387, 404 | 8 | PubMed abstract | confirmed |
| OPRM1 | 12496346 | Gi/o | does not support | 269, 286, 303, 320, 354, 371, 388, 405 | 8 | saved page | confirmed |
| OPRM1 | 7643119 | Gi/o | supports the family but not the gene | 270, 372 | 2 | PubMed abstract | confirmed |
| OPRM1 | 2440052 | Gi/o | does not support | 272, 289, 306, 323, 357, 374, 391, 408 | 8 | PubMed abstract | confirmed |
| OPRM1 | 7996199 | Gi/o | does not support | 275, 292, 309, 326, 360, 377, 394, 411 | 8 | PubMed abstract | confirmed |
| OPRM1 | 8700117 | Gi/o | supports the family but not the gene | 277, 379 | 2 | PubMed abstract | confirmed |
| OPRM1 | 8752140 | Gi/o | supports the family but not the gene | 283, 385 | 2 | PubMed abstract | confirmed |
| OPRM1 | 7494457 | Gi/o | supports the family but not the gene | 293, 395 | 2 | PubMed abstract | confirmed |
| OPRM1 | 7595566 | Gi/o | supports | 298 | 1 | PubMed abstract | confirmed |
| OPRM1 | 7746271 | Gi/o | supports the family but not the gene | 308, 410 | 2 | PubMed abstract | confirmed |
| OPRM1 | 8097884 | Gi/o | supports | 314 | 1 | PubMed abstract | confirmed |
| OPRM1 | 8863841 | Gi/o | supports the family but not the gene | 324 | 1 | PubMed abstract | confirmed |
| OPRM1 | 8643659 | Gi/o | supports the family but not the gene | 347 | 1 | PubMed abstract | confirmed |
| OPRM1 | 8863832 | Gi/o | supports the family but not the gene | 356 | 1 | PubMed abstract | confirmed |
| OPRM1 | 7595566 | Gi/o | supports | 400 | 1 | PubMed abstract | confirmed |
| OXTR | 9575824 | Gq/11 | supports the family but not the gene | 416 | 1 | PubMed abstract | confirmed |
| OXTR | 10795906 | Gi/o | unread | 421, 431 | 2 | no quotation on the line | confirmed |
| OXTR | 9575824 | Gi/o | supports the family but not the gene | 426, 436 | 2 | PubMed abstract | confirmed |
| PTAFR | 11309383 | Gq/11 | does not support | 440, 445, 450, 475 | 4 | PubMed abstract | confirmed |
| PTAFR | 14500680 | Gq/11 | does not support | 441, 446, 451, 476 | 4 | PubMed abstract | corrected (C5) |
| PTAFR | 22570732 | Gq/11 | does not support | 442, 447, 452, 477 | 4 | no quotation on the line | confirmed |
| PTAFR | 14617636 | Gq/11 | supports the family but not the gene | 444 | 1 | PubMed abstract | confirmed |
| PTAFR | 14617636 | Gi/o | does not support | 454, 459, 464, 469, 479, 484, 489, 494 | 8 | PubMed abstract | confirmed |
| PTAFR | 11309383 | Gi/o | does not support | 455, 460, 465, 470, 480, 485, 490, 495 | 8 | PubMed abstract | confirmed |
| PTAFR | 14500680 | Gi/o | does not support | 456, 461, 466, 471, 481, 486, 491, 496 | 8 | PubMed abstract | corrected (C5) |
| PTAFR | 16920964 | Gi/o | supports the family but not the gene | 458, 483 | 2 | PubMed abstract | confirmed |
| PTAFR | 22570732 | Gi/o | supports the family but not the gene | 472, 497 | 2 | saved page | confirmed |
| PTGER4 | 9013884 | Gi/o | does not support | 498-500, 502, 504-507 | 8 | PubMed abstract | confirmed |
| S1PR3 | 10383399 | G12/13 | does not support | 510, 512 | 2 | no quotation on the line | confirmed |
| S1PR3 | 10488065 | G12/13 | supports the family but not the gene | 511 | 1 | Consensus full text, re-read and saved | confirmed |
| S1PR3 | 10488065 | Gq/11 | supports the family but not the gene | 517 | 1 | Consensus full text, re-read and saved | confirmed |
| S1PR3 | 10383399 | Gi/o | supports the family but not the gene | 522, 532 | 2 | PubMed abstract | confirmed |
| S1PR3 | 10488065 | Gq/11 | supports | 527 | 1 | Consensus full text, re-read and saved | confirmed |

## 7. Sources

According to PubMed (records fetched 27 November 2026 through the connector, not saved to disk by the tool):
21768377 [doi](https://doi.org/10.1073/pnas.1104821108), 23001883 [doi](https://doi.org/10.1007/s12035-012-8343-0)
(full text PMC3538897), 12106601 [doi](https://doi.org/10.1016/s0006-2952(02)00924-3), 6143332
[doi](https://doi.org/10.1152/physrev.1984.64.2.661), 9915816 [doi](https://doi.org/10.1074/jbc.274.5.2824), 10188995
[doi](https://doi.org/10.1038/sj.bjp.0702329), 12627953 [doi](https://doi.org/10.1021/bi026783d), 16936075
[doi](https://doi.org/10.1242/dev.02517), 12574419 [doi](https://doi.org/10.1523/JNEUROSCI.23-03-00907.2003),
19059244 [doi](https://doi.org/10.1016/j.febslet.2008.11.033), 9974152
[doi](https://doi.org/10.1016/s0165-0173(98)00050-2), 9131252
[doi](https://doi.org/10.1146/annurev.pharmtox.37.1.205), 19112153 [doi](https://doi.org/10.1124/pr.108.000166),
7623957 [doi](https://doi.org/10.1016/0028-3908(94)00129-g), 12724320 [doi](https://doi.org/10.1074/jbc.M302648200),
15823563 [doi](https://doi.org/10.1016/j.bbrc.2005.03.088), 12915402 [doi](https://doi.org/10.1074/jbc.M302456200),
16979137 [doi](https://doi.org/10.1016/j.bbrc.2006.08.177), 9030567 [doi](https://doi.org/10.1074/jbc.272.8.5040),
8643659 [doi](https://doi.org/10.1073/pnas.93.4.1486), 8097884 [doi](https://doi.org/10.1073/pnas.90.9.4062), 7595566
[doi](https://doi.org/10.1046/j.1471-4159.1995.65062682.x), 10323586 [doi](https://doi.org/10.1038/sj.bjp.0702457),
8752140 [doi](https://doi.org/10.1046/j.1471-4159.1996.67031309.x), 8637576 [doi](https://doi.org/10.1038/380258a0),
12519790 [doi](https://doi.org/10.1074/jbc.M206709200), 12496346 [doi](https://doi.org/10.1073/pnas.0136822100),
7643119 [doi](https://doi.org/10.1046/j.1471-4159.1995.65031403.x), 2440052
[doi](https://doi.org/10.1073/pnas.84.15.5487), 7996199 [doi](https://doi.org/10.1523/JNEUROSCI.14-12-07608.1994),
7494457 [doi](https://doi.org/10.1016/0169-328x(95)00077-6), 9575824
[doi](https://doi.org/10.1152/ajpendo.1998.274.4.E634), 10795906
[doi](https://doi.org/10.1111/j.1469-445x.2000.tb00007.x), 16920964
[doi](https://doi.org/10.4049/jimmunol.177.5.3242), 14617636 [doi](https://doi.org/10.1074/jbc.M304497200), 11309383
[doi](https://doi.org/10.1074/jbc.M100720200), 14500680 [doi](https://doi.org/10.4049/jimmunol.171.7.3794), 22570732
[doi](https://doi.org/10.1371/journal.pone.0036632), 9013884 [doi](https://doi.org/10.1016/s0014-5793(96)01468-8),
10383399 [doi](https://doi.org/10.1074/jbc.274.27.18997), 10488065 [doi](https://doi.org/10.1074/jbc.274.39.27351);
8863832, 8863841, 7746271 and 8700117 (Mol Pharmacol) have no DOI in their PubMed records.

Saved: `batch2_pages/` (the batch's pages, re-read), `batch2_check_pages/consensus_12724320_10488065.txt` (sha256
47309d52bc36346f111cd410e815ad524ccb49d1bad3204a09aa60c6e6f02a5f).

## 8. Limits of this check

- The PubMed abstracts were matched by eye, not by script, since the connector's output is not saved to disk.
- An abstract-level verdict was checked against the abstract only; this check read no full text the batch had not
  read. No route refused during the check, and no page was requested with `experiments/read_public_page.py`.
- Of the 231 lines not in the sample, none was read.
