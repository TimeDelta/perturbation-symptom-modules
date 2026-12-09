# Check of batch 5 of the decision 9.99 pass (ADORA1 ... S1PR4)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch5_check.md`, the
> independent check of `batch5_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch5_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch5_check.progress.md` (12 steps). Work files: `batch5_check_work/` (units.py, units.json,
table.py, table.md, cordeaux.txt). Abstracts were read through the PubMed connector (according to PubMed; DOIs in
section 6). Full texts: Cordeaux 2004 from the saved PMC page; Briscoe 2003 (first part) and Bernier 2006 (first
part) from the saved Consensus text; the rest of both, and Jockers 1994 and Amar 1986, which the batch could not
save, re-read through the Consensus connector (0 credits charged; passages checked are saved in
`batch5_check_pages/consensus_excerpts_briscoe2003_amar1986.txt`). The three nature.com pages in
`batch5_pages/not_read_fetched_past_robots_by_redirect/` were not opened by this check either. No measurement on any
graph is involved; none is owed on v5. No text addressed to an AI assistant was met on any page; the PubMed
connector's responses carry a notice to the tool's user requiring attribution to PubMed and DOI links, reported here
and not otherwise acted on.

## 1. Result

- **Broken references: none in this batch.** Each of the 43 PMIDs exists and is the paper its lines describe (title,
  journal, year, volume, first page and authors from the PubMed record; section 6), and each is about the receptor
  of its row or that receptor's family. No line carries "not about this receptor", and none should. The one row
  group with no reference at all is MLNR (6 rows; table field `nan`, GtoPdb target 297 lists none).
- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` (working tree, unmodified against HEAD,
  27 November 2026) holds 142 rows for the 13 receptors, which expand to 454 (receptor, G alpha gene, family, role,
  citation) items. `batch5.csv` holds exactly those 454: none missing, none extra, none twice. The only difference
  is a label: MLNR's citation field is `nan` in the table and `none` in the batch.
- **Lines checked: 214 of 454** - all 155 with verdict "does not support" (there is no "not about this receptor"
  line), and every fifth of the other 299 in file order (59: 39 "supports the family but not the gene", 2
  "supports", 18 "unread"). They collapse to 83 distinct (receptor, citation, family, verdict, quotation) units over
  all 43 PMIDs and the MLNR rows.
- **Tally by line: confirmed 214, corrected 0, not found 0.** Of the 214, 30 lines (10 units) hold with a stated
  limit (section 3).
- **Quotations:** every quotation on a checked line is in the source its line names, word for word, apart from
  renderings (Greek letters written out; OCR subscripts in Jockers 1994 and "CAMP", "1 PM" in Amar 1986 normalised;
  two ellipses, which the batch marks, over the chemical names in PMID 14711933).
- **Verdicts:** none is overturned. Three statements of the report are qualified (R1 to R3, section 4).
- **Report counts** recomputed from the csv and matched: 82 rows with a supporting line, 12 with every line failing
  (CCKAR Gs 2, MCHR1 Gs 2, P2RY1 Gi/o 8), 48 pending (FFAR1 10, GPR4 16, GRM5 14, NPSR1 Gs 2, MLNR 6); 9 "supports",
  204 family, 155 "does not support", 86 unread.

Of the 155 "does not support" lines, 28 rest on full text (Jockers 1994, Briscoe 2003, Bernier 2006, Amar 1986) and
127 on abstracts alone. For an abstract-only line "confirmed" means: the abstract
states the paper's coupling findings and they are for another family, or states a negative. That is the batch's own
rule (report section 1) and the full text could differ; the papers are listed in the report's section 6 as owed.

## 2. How each verdict was judged

For every unit: (a) the PMID's PubMed record against the paper the note names; (b) the quotation, searched in the
source the line names; (c) who the sentence is about - the receptor of the row, an orthologue, another receptor, or
background cited from other work; (d) whether the sentence, so read, carries the verdict.

Cases where (c) decided the reading, all as the batch has them:

- **MCHR1, PMID 12865333 (Pissios 2003), Gs, lines 260, 272: confirmed "does not support".** The abstract's "MCH also
  inhibits cAMP induction by the G(s)-coupled beta-adrenergic receptor" is about the beta-adrenergic receptor; of
  MCHR1 the same abstract says it "couples to G(i) and G(q) proteins". The "G(s)" of the title is the pathway MCHR1
  acts against. PubMed's MeSH for the paper carries "GTP-Binding Protein alpha Subunits, Gs".
- **ADORA1, PMID 7798201 (Jockers 1994), Gq/11, lines 2, 4, 6, 18: confirmed.** The inositol trisphosphate sentence
  is in the Introduction and cites references 8-10; it is background, not a finding. The subunits tested are Gi
  alpha-1, -2, -3, Go alpha and Gs alpha (short and long); no Gq-family subunit.
- **ADORA1, PMID 7798201, Gs, lines 14, 20: confirmed**, an explicit negative about the recombinant human receptor:
  "rGs alpha-S and rGs alpha-L did not promote high affinity binding of 125I-HPIA" (Results, "G Protein Specificity
  of the Recombinant Receptor"; abstract: "while Gs alpha was inactive").
- **FFAR1, PMID 12496284 (Briscoe 2003), Gs, lines 166, 175, and Gi/o, 8 lines: confirmed** on full text. Gs: "the
  receptor was unable to increase cAMP levels through a G alpha s-coupled pathway in response to ETA (data not
  shown)" (Discussion). Gi/o: "PTX did not inhibit the induction of luciferase activity by ETA" (Results); the
  "small PTX-sensitive inhibitory component" sentence follows in the Discussion as the batch quotes it.
- **NTSR1, PMID 3011505 (Amar 1986), lines on Gi/o and Gs: confirmed**; the Introduction's "decreased the
  prostaglandin E1-stimulated cAMP concentration by 55% [6]" is about N1E115 cells and reference 6 (Bozou 1986),
  not about HT29 cells or this paper's data. See L4.
- **P2RY1, PMID 15509659 (Ding 2005), Gi/o: confirmed.** The abstract's Gi-coupled receptor is P2Y12, used as a
  chimera donor; every result on P2Y1 is "G(q)".
- **CRHR1 Gq/11, ten papers: confirmed.** Each abstract reports cAMP only for a CRF1 receptor (human, rat, mouse,
  Xenopus, sheep, tree shrew, rhesus monkey; Chang 1993 unstated), and Pohl 2001's calcium-activated chloride
  response is for the chum salmon receptor with G alpha 16 co-expressed (L8).
- **NPSR1, PMID 16790440 (Bernier 2006), Gs, lines 305, 311: confirmed, and the batch's limit is closed.** The batch
  read 82% of the text; this check read the remainder (chars 39,881-48,761: the Figure 8 legend and the reference
  list). The paper holds no cAMP assay and no mention of Gs, cyclase or pertussis toxin; its functional assay is
  calcium mobilization.

## 3. Lines that hold with a stated limit (30 lines, 10 units)

- **L1 (unit 1; lines 2, 4, 6, 18).** `where_read` says "Results and Discussion"; the quoted sentence is in the
  Introduction, as the line's own note says. Verdict unaffected.
- **L2 (unit 21; lines 88, 99, 110, 132; PMID 9863624, Myers 1998).** PubMed marks this abstract "(ABSTRACT
  TRUNCATED)". "The abstract reports cAMP only" is true of the part PubMed holds.
- **L3 (unit 62; lines 334, 376; PMID 3040912, Amar 1987, Gq/11 "supports the family").** Effector only, and the same
  abstract says pertussis toxin "negatively" modulated that IP3 formation, the sentence the batch also uses to
  support Gi/o (line 404). One pertussis-toxin-sensitive IP3 response is thus counted toward two
  families. The batch's note says the paper "does not show a pertussis-toxin-insensitive, Gq-type transducer"; the
  abstract does not say how much of the response the toxin removed. The verdict holds by the batch's
  effector-only convention and no further.
- **L4 (units 65, 71; Gi/o lines 338, 345, 352, 366, 387, 394, 401, 408; Gs lines 359, 380; PMID 3011505).** "Does not support" holds: the paper offers nothing for Gi/o or Gs. As a negative it is narrow:
  only basal cAMP and cGMP were measured (section 2.4, 3.2); stimulated cAMP, the condition under which Bozou 1986
  saw inhibition in N1E115 cells, was not tested. The batch's note says so. See R1.
- **L5 (units 8, 9; lines 35, 67, 43; PMID 14711933, Li 2004).** The sentence is about the beta2-adrenoceptor only
  through procaterol's selectivity, in rat tissue that the same abstract shows to hold all three beta subtypes;
  Gi/o rests on NF 023 alone. The batch states all of this.
- **L6 (unit 70; lines 358, 379; PMID 1328536, Watson 1992, Gs).** The quotation is the cyclase-inhibition negative;
  for Gs the line rests on the abstract reporting no stimulation of cAMP, not on a stated negative. The same
  laboratory's Yamada 1993 (PMID 8380559, not in the table) reports the stimulation in the same clone, as the note
  says; that abstract was read here and holds the sentence quoted.
- **L7 (unit 81; lines 437, 439; PMID 12875654, Kohno 2003, G12/13).** Abstract only: a pertussis-toxin-sensitive
  migration through Cdc42, no G12/13 protein named. Full text not open to the batch or to this check.
- **L8 (unit 23; lines 91, 102, 135; PMID 11711031, Pohl 2001, GNAQ, GNA11, GNA14).** Confirmed: the coupling is
  made by co-expressed G alpha 16 and shows nothing for the other three genes.

## 4. Statements of the report that are qualified

- **R1 (section 3d, NTSR1 Gi/o "Against"; section 4, "Negatives sitting on the rows they contradict: ... NTSR1 Gi/o
  (Watson; Amar 1986)" and "NTSR1 Gs (Amar 1986)").** Watson 1992 is a negative on the test that would show it
  ("did not inhibit cyclic AMP levels stimulated by forskolin"). Amar 1986 is not that test: basal cyclic
  nucleotides only. "Contradicts" is stronger than Amar 1986 supports for Gi/o; "reports no effect on basal cAMP"
  is what it supports. For Gs the basal measurement is the relevant one and the statement stands.
- **R2 (section 3d, NTSR1 Gq/11 "All seven (family)").** True by the effector-only convention; Amar 1987 is the
  weakest of the seven for the reason in L3.
- **R3 (section 1, "Full text, 5 of 43 ... Bernier 2006 (first 39,881 of 48,761 characters)").** No longer a limit:
  the remainder holds only a figure legend and references (section 2).

Not sampled, read in passing, no change proposed: line 52 (ADRB2 GNAS "supports", PMID 12106601) rests on a paper
whose new experiments are on the beta1-adrenoceptor, the beta2 data being "previously published data"; line 113
(CRHR1 GNA15 "supports", PMID 11711031) rests on co-expressed G alpha 16 with a salmon receptor. The batch's notes
state both.

## 5. Every unit checked

"family" = "supports the family but not the gene". Units are numbered in file order of their first line.

| Unit | csv lines | Receptor | PMID | Family, role | Batch verdict | Quotation found in | Result |
|---|---|---|---|---|---|---|---|
| 1 | 2,4,6,18 | ADORA1 | 7798201 | Gq/11, secondary | does not support | Jockers full text, Introduction (Consensus re-read) | confirmed (L1) |
| 2 | 9,27 | ADORA1 | 15302686 | Gi/o, primary | family | saved PMC page, abstract | confirmed |
| 3 | 14,20 | ADORA1 | 7798201 | Gs, secondary | does not support | Jockers full text, Results (Consensus re-read) | confirmed |
| 4 | 15 | ADORA1 | 15302686 | Gs, secondary | family | saved PMC page, Results | confirmed |
| 5 | 22 | ADORA1 | 7798201 | Gi/o, primary | family | PubMed abstract | confirmed |
| 6 | 30,34,38,46,54,58,62,66 | ADRB2 | 9716378 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 7 | 32,36,40,48,56,60,64,68 | ADRB2 | 12106601 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 8 | 35,67 | ADRB2 | 14711933 | Gi/o, secondary | family | PubMed abstract | confirmed (L5) |
| 9 | 43 | ADRB2 | 14711933 | Gs, primary | family | PubMed abstract | confirmed (L5) |
| 10 | 50 | ADRB2 | 9716378 | Gs, primary | supports | PubMed abstract | confirmed |
| 11 | 57 | ADRB2 | 6143332 | Gi/o, secondary | unread | no quotation held; PubMed record read | confirmed |
| 12 | 73 | CCKAR | 8343165 | Gq/11, primary | family | PubMed abstract | confirmed |
| 13 | 76,80 | CCKAR | 8503909 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 14 | 77,81 | CCKAR | 8343165 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 15 | 82,93,104,126 | CRHR1 | 7692441 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 16 | 83,94,105,127 | CRHR1 | 8274282 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 17 | 84,95,106,128 | CRHR1 | 8243338 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 18 | 85,96,107,129 | CRHR1 | 8243652 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 19 | 86 | CRHR1 | 8536612 | Gq/11, secondary | family | PubMed abstract | confirmed |
| 20 | 87,98,109,131 | CRHR1 | 9326293 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 21 | 88,99,110,132 | CRHR1 | 9863624 | Gq/11, secondary | does not support | PubMed abstract | confirmed (L2) |
| 22 | 89,100,111,133 | CRHR1 | 9851694 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 23 | 91,102,135 | CRHR1 | 11711031 | Gq/11, secondary | does not support | PubMed abstract | confirmed (L8) |
| 24 | 92,103,114,136 | CRHR1 | 14761672 | Gq/11, secondary | does not support | PubMed abstract | confirmed |
| 25 | 112 | CRHR1 | 11145609 | Gq/11, secondary | unread | PubMed abstract | confirmed |
| 26 | 118 | CRHR1 | 8243652 | Gs, primary | family | PubMed abstract | confirmed |
| 27 | 123 | CRHR1 | 11145609 | Gs, primary | unread | PubMed abstract | confirmed |
| 28 | 137 | CRHR1 | 7692441 | Gs, primary | family | PubMed abstract | confirmed |
| 29 | 142 | CRHR1 | 9326293 | Gs, primary | family | PubMed abstract | confirmed |
| 30 | 147 | CRHR1 | 14761672 | Gs, primary | family | PubMed abstract | confirmed |
| 31 | 152 | FFAR1 | 12565875 | Gq/11, primary | family | PubMed abstract | confirmed |
| 32 | 157,160,163,169,178,181,184,187 | FFAR1 | 12496284 | Gi/o, secondary | does not support | saved Consensus text, Results | confirmed |
| 33 | 158,161,164,170,179,182,185,188 | FFAR1 | 12565875 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 34 | 159,183 | FFAR1 | 12629551 | Gi/o, secondary | unread | no quotation held; PubMed record read | confirmed |
| 35 | 166,175 | FFAR1 | 12496284 | Gs, secondary | does not support | Briscoe Discussion (Consensus re-read) | confirmed |
| 36 | 167,176 | FFAR1 | 12565875 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 37 | 172 | FFAR1 | 12496284 | Gq/11, primary | family | Briscoe Discussion (Consensus re-read) | confirmed |
| 38 | 192 | GPR4 | 15221007 | G12/13, primary | unread | PubMed abstract | confirmed |
| 39 | 197,202 | GPR4 | 15221007 | Gi/o, primary | unread | PubMed abstract | confirmed |
| 40 | 207 | GRM5 | 9131252 | Gq/11, primary | unread | PubMed abstract | confirmed |
| 41 | 212,232 | GRM5 | 7623957 | Gi/o, secondary | unread | PubMed abstract | confirmed |
| 42 | 217,227 | GRM5 | 9131252 | Gi/o, secondary | unread | PubMed abstract | confirmed |
| 43 | 222 | GRM5 | 7623957 | Gq/11, primary | unread | PubMed abstract | confirmed |
| 44 | 237 | MCHR1 | 11708774 | Gq/11, primary | family | PubMed abstract | confirmed |
| 45 | 242,266 | MCHR1 | 10421368 | Gq/11, primary | family | PubMed abstract | confirmed |
| 46 | 247,275 | MCHR1 | 11108264 | Gi/o, primary | family | PubMed abstract | confirmed |
| 47 | 252,280 | MCHR1 | 12865333 | Gi/o, primary | family | PubMed abstract | confirmed |
| 48 | 257,285 | MCHR1 | 11708774 | Gi/o, primary | family | PubMed abstract | confirmed |
| 49 | 258,270 | MCHR1 | 10421368 | Gs, primary | does not support | PubMed abstract | confirmed |
| 50 | 259,271 | MCHR1 | 11108264 | Gs, primary | does not support | PubMed abstract | confirmed |
| 51 | 260,272 | MCHR1 | 12865333 | Gs, primary | does not support | PubMed abstract | confirmed |
| 52 | 261,273 | MCHR1 | 11708774 | Gs, primary | does not support | PubMed abstract | confirmed |
| 53 | 290,295 | MLNR | none | Gq/11, primary | unread | table field and saved GtoPdb JSON (no quotation) | confirmed |
| 54 | 300 | NPSR1 | 17696420 | Gq/11, primary | unread | PubMed abstract | confirmed |
| 55 | 305,311 | NPSR1 | 16790440 | Gs, secondary | does not support | saved Consensus text, Experimental Procedures | confirmed |
| 56 | 306 | NPSR1 | 17696420 | Gs, secondary | unread | no quotation held; PubMed record read | confirmed |
| 57 | 307,313 | NPSR1 | 15312648 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 58 | 314 | NTSR1 | 1331689 | Gq/11, primary | family | PubMed abstract | confirmed |
| 59 | 319 | NTSR1 | 3018165 | Gq/11, primary | family | PubMed abstract | confirmed |
| 60 | 324 | NTSR1 | 3011505 | Gq/11, primary | family | Amar 1986 Discussion (Consensus re-read) | confirmed |
| 61 | 329,371 | NTSR1 | 11042263 | Gq/11, primary | family | PubMed abstract | confirmed |
| 62 | 334,376 | NTSR1 | 3040912 | Gq/11, primary | family | PubMed abstract | confirmed (L3) |
| 63 | 335,342,349,363,384,391,398,405 | NTSR1 | 1331689 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 64 | 337,344,351,365,386,393,400,407 | NTSR1 | 1328536 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 65 | 338,345,352,366,387,394,401,408 | NTSR1 | 3011505 | Gi/o, secondary | does not support | Amar 1986 section 3.2 (Consensus re-read) | confirmed (L4) |
| 66 | 340,347,354,368,389,396,403,410 | NTSR1 | 3018165 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 67 | 346 | NTSR1 | 8528577 | Gi/o, secondary | family | PubMed abstract | confirmed |
| 68 | 356,377 | NTSR1 | 1331689 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 69 | 357,378 | NTSR1 | 11042263 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 70 | 358,379 | NTSR1 | 1328536 | Gs, secondary | does not support | PubMed abstract | confirmed (L6) |
| 71 | 359,380 | NTSR1 | 3011505 | Gs, secondary | does not support | Amar 1986 section 3.2 (Consensus re-read) | confirmed (L4) |
| 72 | 360 | NTSR1 | 8528577 | Gs, secondary | family | PubMed abstract | confirmed |
| 73 | 361,382 | NTSR1 | 3018165 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 74 | 362,383 | NTSR1 | 3040912 | Gs, secondary | does not support | PubMed abstract | confirmed |
| 75 | 392 | NTSR1 | 11042263 | Gi/o, secondary | family | PubMed abstract | confirmed |
| 76 | 404 | NTSR1 | 3040912 | Gi/o, secondary | family | PubMed abstract | confirmed |
| 77 | 413 | P2RY1 | 14742685 | Gq/11, primary | supports | PubMed abstract | confirmed |
| 78 | 418,420,422,424,428,430,432,434 | P2RY1 | 15509659 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 79 | 419,421,423,425,429,431,433,435 | P2RY1 | 14742685 | Gi/o, secondary | does not support | PubMed abstract | confirmed |
| 80 | 426 | P2RY1 | 15509659 | Gq/11, primary | family | PubMed abstract | confirmed |
| 81 | 437,439 | S1PR4 | 12875654 | G12/13, primary | does not support | PubMed abstract | confirmed (L7) |
| 82 | 441,451 | S1PR4 | 12875654 | Gi/o, primary | family | PubMed abstract | confirmed |
| 83 | 446 | S1PR4 | 12761884 | Gi/o, primary | family | PubMed abstract | confirmed |

## 6. The 43 PMIDs, each confirmed as the paper cited

According to PubMed (connector, 27 November 2026). First author, year, journal, volume:first page, DOI.

| PMID | Paper | Receptor |
|---|---|---|
| 7798201 | Jockers 1994, J Biol Chem 269:32077 (PubMed gives no DOI; pii S0021-9258(18)31603-X) | ADORA1 |
| 15302686 | Cordeaux 2004, Br J Pharmacol 143:705, [10.1038/sj.bjp.0705925](https://doi.org/10.1038/sj.bjp.0705925) | ADORA1 |
| 9716378 | Seifert 1998, Eur J Biochem 255:369, [10.1046/j.1432-1327.1998.2550369.x](https://doi.org/10.1046/j.1432-1327.1998.2550369.x) | ADRB2 |
| 12106601 | Wenzel-Seifert 2002, Biochem Pharmacol 64:9, [10.1016/s0006-2952(02)00924-3](https://doi.org/10.1016/s0006-2952(02)00924-3) | ADRB2 |
| 14711933 | Li 2004, J Pharmacol Exp Ther 308:1111, [10.1124/jpet.103.060145](https://doi.org/10.1124/jpet.103.060145) | ADRB2 |
| 6143332 | Stiles 1984, Physiol Rev 64:661, [10.1152/physrev.1984.64.2.661](https://doi.org/10.1152/physrev.1984.64.2.661) (no abstract) | ADRB2 |
| 8503909 | Ulrich 1993, Biochem Biophys Res Commun 193:204, [10.1006/bbrc.1993.1610](https://doi.org/10.1006/bbrc.1993.1610) | CCKAR |
| 8343165 | de Weerth 1993, Biochem Biophys Res Commun 194:811, [10.1006/bbrc.1993.1894](https://doi.org/10.1006/bbrc.1993.1894) | CCKAR |
| 7692441 | Chen 1993, Proc Natl Acad Sci U S A 90:8967, [10.1073/pnas.90.19.8967](https://doi.org/10.1073/pnas.90.19.8967) | CRHR1 |
| 8274282 | Chang 1993, Neuron 11:1187, [10.1016/0896-6273(93)90230-o](https://doi.org/10.1016/0896-6273(93)90230-o) | CRHR1 |
| 8243338 | Perrin 1993, Endocrinology 133:3058, [10.1210/endo.133.6.8243338](https://doi.org/10.1210/endo.133.6.8243338) | CRHR1 |
| 8243652 | Vita 1993, FEBS Lett 335:1, [10.1016/0014-5793(93)80427-v](https://doi.org/10.1016/0014-5793(93)80427-v) | CRHR1 |
| 8536612 | Yu 1996, Endocrinology 137:192, [10.1210/endo.137.1.8536612](https://doi.org/10.1210/endo.137.1.8536612) | CRHR1 |
| 9326293 | Dautzenberg 1997, J Neurochem 69:1640, [10.1046/j.1471-4159.1997.69041640.x](https://doi.org/10.1046/j.1471-4159.1997.69041640.x) | CRHR1 |
| 9863624 | Myers 1998, Mol Cell Endocrinol 144:21, [10.1016/s0303-7207(98)00157-9](https://doi.org/10.1016/s0303-7207(98)00157-9) | CRHR1 |
| 9851694 | Palchaudhuri 1998, Eur J Biochem 258:78, [10.1046/j.1432-1327.1998.2580078.x](https://doi.org/10.1046/j.1432-1327.1998.2580078.x) | CRHR1 |
| 11145609 | Arai 2001, Endocrinology 142:446, [10.1210/endo.142.1.7879](https://doi.org/10.1210/endo.142.1.7879) | CRHR1 |
| 11711031 | Pohl 2001, Eur J Pharmacol 430:193, [10.1016/s0014-2999(01)01391-7](https://doi.org/10.1016/s0014-2999(01)01391-7) | CRHR1 |
| 14761672 | Oshida 2004, Life Sci 74:1911, [10.1016/j.lfs.2003.08.035](https://doi.org/10.1016/j.lfs.2003.08.035) | CRHR1 |
| 12496284 | Briscoe 2003, J Biol Chem 278:11303, [10.1074/jbc.M211495200](https://doi.org/10.1074/jbc.M211495200) | FFAR1 |
| 12565875 | Kotarsky 2003, Biochem Biophys Res Commun 301:406, [10.1016/s0006-291x(02)03064-4](https://doi.org/10.1016/s0006-291x(02)03064-4) | FFAR1 |
| 12629551 | Itoh 2003, Nature 422:173, [10.1038/nature01478](https://doi.org/10.1038/nature01478) | FFAR1 |
| 15221007 | Sin 2004, Oncogene 23:6299, [10.1038/sj.onc.1207838](https://doi.org/10.1038/sj.onc.1207838) | GPR4 |
| 7623957 | Pin & Duvoisin 1995, Neuropharmacology 34:1, [10.1016/0028-3908(94)00129-g](https://doi.org/10.1016/0028-3908(94)00129-g) | GRM5 |
| 9131252 | Conn & Pin 1997, Annu Rev Pharmacol Toxicol 37:205, [10.1146/annurev.pharmtox.37.1.205](https://doi.org/10.1146/annurev.pharmtox.37.1.205) | GRM5 |
| 10421368 | Saito 1999, Nature 400:265, [10.1038/22321](https://doi.org/10.1038/22321) | MCHR1 |
| 11108264 | Hawes 2000, Endocrinology 141:4524, [10.1210/endo.141.12.7833](https://doi.org/10.1210/endo.141.12.7833) | MCHR1 |
| 11708774 | Saito 2001, Biochem Biophys Res Commun 289:44, [10.1006/bbrc.2001.5926](https://doi.org/10.1006/bbrc.2001.5926) | MCHR1 |
| 12865333 | Pissios 2003, Endocrinology 144:3514, [10.1210/en.2002-0004](https://doi.org/10.1210/en.2002-0004) | MCHR1 |
| 16790440 | Bernier 2006, J Biol Chem 281:24704, [10.1074/jbc.M603691200](https://doi.org/10.1074/jbc.M603691200) | NPSR1 |
| 17696420 | Tancredi 2007, J Med Chem 50:4501, [10.1021/jm0706822](https://doi.org/10.1021/jm0706822) | NPSR1 |
| 15312648 | Xu 2004, Neuron 43:487, [10.1016/j.neuron.2004.08.005](https://doi.org/10.1016/j.neuron.2004.08.005) | NPSR1 |
| 1331689 | Hermans 1992, Brain Res Mol Brain Res 15:332, [10.1016/0169-328x(92)90126-v](https://doi.org/10.1016/0169-328x(92)90126-v) | NTSR1 |
| 11042263 | Gailly 2000, FEBS Lett 483:109, [10.1016/s0014-5793(00)02095-0](https://doi.org/10.1016/s0014-5793(00)02095-0) | NTSR1 |
| 1328536 | Watson 1992, J Neurochem 59:1967, [10.1111/j.1471-4159.1992.tb11035.x](https://doi.org/10.1111/j.1471-4159.1992.tb11035.x) | NTSR1 |
| 3011505 | Amar 1986, FEBS Lett 201:31, [10.1016/0014-5793(86)80565-8](https://doi.org/10.1016/0014-5793(86)80565-8) | NTSR1 |
| 8528577 | Oury-Donat 1995, Br J Pharmacol 116:1899, [10.1111/j.1476-5381.1995.tb16680.x](https://doi.org/10.1111/j.1476-5381.1995.tb16680.x) | NTSR1 |
| 3018165 | Snider 1986, J Neurochem 47:1214, [10.1111/j.1471-4159.1986.tb00742.x](https://doi.org/10.1111/j.1471-4159.1986.tb00742.x) | NTSR1 |
| 3040912 | Amar 1987, J Neurochem 49:999, [10.1111/j.1471-4159.1987.tb09986.x](https://doi.org/10.1111/j.1471-4159.1987.tb09986.x) | NTSR1 |
| 15509659 | Ding 2005, Am J Physiol Cell Physiol 288:C559, [10.1152/ajpcell.00401.2004](https://doi.org/10.1152/ajpcell.00401.2004) | P2RY1 |
| 14742685 | Waldo & Harden 2004, Mol Pharmacol 65:426, [10.1124/mol.65.2.426](https://doi.org/10.1124/mol.65.2.426) | P2RY1 |
| 12761884 | Graeler 2003, J Cell Biochem 89:507, [10.1002/jcb.10537](https://doi.org/10.1002/jcb.10537) | S1PR4 |
| 12875654 | Kohno 2003, Genes Cells 8:685, [10.1046/j.1365-2443.2003.00667.x](https://doi.org/10.1046/j.1365-2443.2003.00667.x) | S1PR4 |

For every receptor the table's PMIDs are the reference list of the primary transduction record in the saved GtoPdb
file (`batch5_pages/gtopdb_target_<id>_transduction.json`); the quotations of GtoPdb comments in the notes of the
checked lines are in those files as quoted.

Papers outside the table that the notes of checked lines or the report quote, also read (PubMed abstracts) and found
as quoted: 7678554 (Marino 1993, FEBS Lett 316:48, [10.1016/0014-5793(93)81734-h](https://doi.org/10.1016/0014-5793(93)81734-h));
14742736 (Marcet 2004, J Pharmacol Exp Ther 309:533, [10.1124/jpet.103.063396](https://doi.org/10.1124/jpet.103.063396));
8380559 (Yamada 1993, Eur J Pharmacol 244:99, [10.1016/0922-4106(93)90064-g](https://doi.org/10.1016/0922-4106(93)90064-g));
3010077 (Bozou 1986, Mol Pharmacol 29:489; PubMed gives no DOI).

## 7. Not done, and owed

- The 240 lines outside the sample (every "supports the family", "supports" and "unread" line not falling on a
  fifth) were not checked line by line; their PMIDs and abstracts were all read, since every PMID has a sampled line.
- Full texts the batch lists as owed (its section 6) stay owed; this check opened no new full text except the
  remainder of Bernier 2006. The 127 abstract-only "does not support" lines carry that limit.
- A claim with no quotation behind it in this file: none. Arithmetic re-done here: 45 fmol per 10^6 cells is about
  27,000 sites per cell, and 740 fmol per 10^6 cells about 4.4 x 10^5, as the batch has them.
- No measurement on graph v5 is needed by anything in this batch.
