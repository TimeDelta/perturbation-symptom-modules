# Check of batch 1 of the decision 9.99 pass (ADCYAP1R1 ... S1PR2)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch1_check.md`, the
> independent check of `batch1_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch1_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch1_check.progress.md`. Work files (scripts, the list of units, the table below):
`batch1_check_work/`. Abstracts and two full texts were read through the PubMed connector (According to PubMed; DOIs
in section 7); the other full texts are the saved pages in `batch1_pages/`. No measurement on any graph is involved
and none is owed on v5. No text addressed to an AI assistant was met.

## 1. Result

- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` holds 142 rows for the 13 receptors,
  which expand to 534 (receptor, G alpha gene, family, role, citation) items. `batch1.csv` holds exactly those 534:
  none missing, none extra, none twice.
- **Lines checked: 348 of 534** - all 302 with verdict "does not support" (278) or "not about this receptor" (24),
  and every fifth of the other 232 in file order (46). They collapse to 94 distinct (receptor, citation, family,
  verdict, quotation) units over 44 PMIDs and the one title item.
- **Tally by line: confirmed 312, corrected 36, not found 0.**
- **Quotations:** every quotation on a checked line is in the source named, word for word, with one qualification
  (C1, 28 lines): the string is PubMed's rendering of the abstract, while the line names the saved PMC page. The two
  title-item lines checked (229, 297) carry no quotation, as the batch says.
- **PMIDs:** each of the 44 PMIDs is the paper its line describes (title, journal, year from the PubMed record).
- **Verdicts:** no verdict is overturned. Four corrections are additions or attributions (section 2), and five
  verdicts hold only as far as an abstract or an inference goes (section 3). One qualification falls on the report
  (R1, section 4).

## 2. Corrections (36 lines)

- **C1. 14691055 (lines for HCRTR1 Gq/11, Gi/o, Gs; 14 lines) and 20002100 (14 lines): where the string was read.**
  `where_read` names the saved PMC pages (`74a4ef0c2c72a526.html`, `f9696181e143b559.html`). The quoted strings carry
  PubMed's rendering - "OX(1) receptor", "OX(1) orexin receptors ... PLA(2) species ... Ca(2+) influx" - and are word
  for word in the PubMed abstracts. The saved pages read "OX1", "PLA2", "Ca2+" (subscripts), so the strings are on the
  pages only after that change. Correction: `where_read` should name the PubMed abstract for the string (the full
  text remains what was held). Verdicts unaffected: the saved full texts hold no toxin or G alpha test (searched for
  pertussis, cholera, G alpha names, YM-254890, UBO; only "G-protein-coupled" occurs).
- **C2. 8663363, ADCYAP1R1 Gq/11 (lines 3, 5, 7, 11): the quoted sentence is the second half of a pair.** The
  quotation is on the saved page (`bdde50bb7b367dc9.html`, Discussion) word for word. The sentence immediately before
  it is not on the line: "Their ability to couple to these two pathways suggests that these receptors are capable of
  coupling to both Gαs and Gαq/11 to stimulate AC and PLC, as demonstrated for the human thyrotropin, α2A-adrenergic
  receptors, dopamine (D2), bombesin, and vasopressin receptors (41–44)." So the authors name Gαq/11 first, as an
  inference from the two effector responses, and Gαs with βγ as the alternative. The note's "The authors leave the PLC
  arm's transducer open" is accurate; the line should carry both sentences. The verdict holds under the batch's own
  convention (an effector response with no transducer test); whether an authors' inference of this kind counts is the
  same question the report already leaves to the owner for the effector-only lines.
- **C3. 7796937, ADCYAP1R1 Gq/11 (lines 2, 4, 6, 10): the GtoPdb half of the note is incomplete.** The note says
  GtoPdb "cites this paper for PLC under 'G protein (identity unknown)'". The saved file
  (`gtopdb_target_370_transduction.json`) shows that, and also shows the same paper, with 8663363, cited on the primary
  mechanism "Gs family, Gq/G11 family" (effector: adenylyl cyclase stimulation). Quotation and verdict hold.

## 3. Verdicts that hold with a stated limit (counted as confirmed)

- **A1. 14623894, CALCR Gs (2 lines), "does not support".** Holds for the abstract, which has no coupling result.
  The abstract calls the ligand "A fully active salmon calcitonin analog" and the record's MeSH terms include "Cyclic
  AMP" and "COS Cells", so the unread full text (jbc.org, robots refusal) may hold a cAMP assay; under the batch's
  convention a cAMP rise is "supports (effector level)". The batch's note says the full text was not read. No
  quotation stands behind what the full text holds.
- **A2. 26582739, HCRTR1 (14 lines), "not about this receptor".** Holds for the experiments: title "OX2
  orexin/hypocretin receptor signal transduction in recombinant Chinese hamster ovary cells". The abstract does make
  a comparative statement about OX1 from earlier work: "the responses to OX2 activation by orexin-A were principally
  like those of OX1". Abstract only; full text not open.
- **A3. 2840317, ADRA2C Gs (2 lines), "does not support".** Holds for the abstract (a review of "receptors linked to
  inhibition of adenylate cyclase", nothing on Gs). The same abstract-only reading of the same review is given
  "unread" on the eight Gi/o lines. The two labels differ, the evidence held does not.
- **A4. 27237973, HCRTR1 (line 278 "supports" Gq/11; lines 210, 363 "unread" Gi/o).** Quotations found. The abstract
  says "human orexin receptors expressed in CHO-K1 cells" and does not name the subtype; the batch's note says so.
  That OX1 is among them has no quotation behind it.
- **A5. 17283075, S1PR2 Gq/11 (4 lines), "does not support".** All three quotations are on the saved page
  (`36a163eb74321657.html`). The paper's own data are against Gq here ("the lack of calcium response to S1P indicates
  that activation of Gq is unlikely"); its one sentence for Gq, "S1P2 can act through Gi, Gq, and G12/13 to stimulate
  a variety of pathways (30, 31, 33)", is secondhand, as the note says. A secondhand sentence in a review was counted
  as "supports" for FSHR (22666216); here a secondhand sentence in a primary paper is not. Both readings are stated in
  the batch; the difference is recorded here.

Other sampled "supports" lines rest on inference and say so in their notes; confirmed as labelled: 12702704 Gq/11
("PTX-insensitive (such as Gq/11) G-proteins"; the result is from HEK293A cells transfected with "either human orexin
receptor type 1 (OX1R) or type 2 (OX2R)", "through both types of orexin receptors"); 10934230 Gq/11 ("Gq-like", from
the toxin-insensitive half of the calcium response; the G16α sentence in that Discussion is about BLT1, as the note
warns); 16430869 Gi/o (co-immunoprecipitation, with "No changes in cAMP levels could be detected upon receptor
stimulation"); 9854026 Gs (a cAMP rise, no G protein named); 22266325 Gi/o (toxin and GPR18 knockdown each attenuate
NAGly-induced apoptosis, not combined).

Who the sentence is about, for the lines the batch marks as traps: 20622109 - the Gi is LPA1's ("through the LPA(1)
receptor/G(i) protein"), the Gq/11 is OGR1's; confirmed. 2553931 - alpha-2A (platelet, HT29) and alpha-2B (neonatal
rat lung, NG108) only; confirmed. 8132619 - Y2 lowers angiotensin- or bradykinin-induced phosphoinositide turnover
through a toxin-sensitive G protein, so it does not show Y2 coupling to Gq/11; confirmed. 15308651 - "only Y2 and Y4
receptors activated Gq", species rabbit from MeSH only; confirmed.

## 4. On the report (`batch1_report.md`)

- Tallies recomputed from the csv and confirmed: 278 / 136 / 70 / 26 / 24 lines; 56 effector-only lines, all "does not
  support"; rows 82 / 10 / 26 / 24.
- **R1. Section 3 marks only PTGER1 as failing "at abstract level only".** By what was held, the 26 all-fail rows are:
  ADCYAP1R1 Gq/11 (4) - one abstract (7796937) and one full text (8663363); ADRA2C Gs (2) - two abstracts (2553931,
  2840317); CALCR Gq/11 (4) - two abstracts (15692146, 14623894) and one full text (25815174); GPR18 Gq/11 (4) - two
  abstracts (16844083, 22266325); PTGER1 Gq/11 (4) and Gi/o (8) - one abstract (7766667). So 18 of the 26 rows
  (ADRA2C Gs, GPR18 Gq/11, PTGER1) fail on abstracts alone, not 12, and no row fails with every citation read in full.
- Second-source statements in the report checked against PubMed records and confirmed word for word: 10531408 (Roka
  1999, incl. "receptor density is in the physiological range"), 7532011 (Schwaner 1995; "G1 proteins" is PubMed's
  print), 36101495 (Proudman 2022, both quotations), 10806476 (publication type "Retracted Publication").
  GtoPdb's CALCR lists as the report gives them (saved file for target 43).
- Not checked (outside the lines sampled): the abstracts of 8732687, 11459804, 1646739; the GtoPdb comment for HCRTR1;
  the route refusals of section 4 beyond the saved index files.

## 5. Columns checked on the way

- 14691055 density: Results give whole-cell Bmax 34.4±2.0 and membrane 30.8±1.8 pmol/mg protein; the abstract assigns
  them the other way round. As the batch says.
- 8663363 density: "50,000–200,000 receptors/cell" (Table I legend) and "50,000–80,000 receptors/cell" for efficacy;
  the text also gives "≈ 10,000–200,000 receptors/cell" for the range in which efficacy did not change.
- 17050705: "pertussis toxin" occurs on the saved page only in the title of a cited reference. As the note says.
- 7766667 note quotations ("insensitive to U-73122"; "EP1-stimulated phosphatidylinositol hydrolysis is the result of
  extracellular Ca2+ influx") are in the abstract.

## 6. Every line checked

Line numbers are those of `batch1.csv` (header = line 1). Source = where this check found the quotation.

| csv lines | receptor | family | PMID | batch verdict | source | status | remark |
|---|---|---|---|---|---|---|---|
| 2, 4, 6, 10 | ADCYAP1R1 | Gq/11 | 7796937 | does not support | PubMed abstract | corrected | C3: quotation and verdict hold; the GtoPdb half of the note is incomplete |
| 3, 5, 7, 11 | ADCYAP1R1 | Gq/11 | 8663363 | does not support | saved page | corrected | C2: quotation found; the preceding sentence naming Gαq/11 is missing from the line; verdict holds under the batch's convention |
| 14, 16, 18, 22, 26, 28, 30, 32 | ADRA2C | Gi/o | 2553931 | not about this receptor | PubMed abstract | confirmed |  |
| 15, 29 | ADRA2C | Gi/o | 2840317 | unread | PubMed abstract | confirmed |  |
| 20, 24 | ADRA2C | Gs | 2553931 | not about this receptor | PubMed abstract | confirmed |  |
| 21, 25 | ADRA2C | Gs | 2840317 | does not support | PubMed abstract | confirmed | abstract level only; see caveat A3 |
| 34, 37, 40, 46 | CALCR | Gq/11 | 15692146 | does not support | PubMed abstract | confirmed |  |
| 35, 38, 41, 47 | CALCR | Gq/11 | 14623894 | does not support | PubMed abstract | confirmed |  |
| 36, 39, 42, 48 | CALCR | Gq/11 | 25815174 | does not support | saved page | confirmed |  |
| 44, 50 | CALCR | Gs | 14623894 | does not support | PubMed abstract | confirmed | abstract level only; see caveat A1 |
| 45, 51 | CALCR | Gs | 25815174 | does not support | saved page | confirmed |  |
| 52 | FSHR | Gq/11 | 22666216 | supports the family but not the gene | connector full text | confirmed |  |
| 57, 62 | FSHR | Gi/o | 22666216 | supports | connector full text | confirmed |  |
| 66, 68, 70, 80 | GPR18 | Gq/11 | 16844083 | does not support | PubMed abstract | confirmed |  |
| 67, 69, 71, 81 | GPR18 | Gq/11 | 22266325 | does not support | PubMed abstract | confirmed |  |
| 73, 85 | GPR18 | Gi/o | 22266325 | supports | PubMed abstract | confirmed |  |
| 78 | GPR18 | Gi/o | 16844083 | supports | PubMed abstract | confirmed |  |
| 90 | GPR68 | Gq/11 | 20622109 | supports | PubMed abstract | confirmed |  |
| 93, 97, 101, 121 | GPR68 | Gq/11 | 16787916 | does not support | PubMed abstract | confirmed |  |
| 96, 120 | GPR68 | Gq/11 | 12069813 | unread | PubMed abstract | confirmed |  |
| 102, 106, 110, 114, 122, 126, 130, 134 | GPR68 | Gi/o | 20622109 | does not support | PubMed abstract | confirmed |  |
| 103, 107, 111, 115, 123, 127, 131, 135 | GPR68 | Gi/o | 21907704 | does not support | PubMed abstract | confirmed |  |
| 105, 109, 113, 117, 125, 129, 133, 137 | GPR68 | Gi/o | 16787916 | does not support | PubMed abstract | confirmed |  |
| 108 | GPR68 | Gi/o | 12069813 | unread | PubMed abstract | confirmed |  |
| 138, 155, 172, 274 | HCRTR1 | Gq/11 | 12606634 | does not support | PubMed abstract | confirmed |  |
| 139, 156, 173 | HCRTR1 | Gq/11 | 12702704 | supports | PubMed abstract | confirmed |  |
| 140, 157, 174, 276 | HCRTR1 | Gq/11 | 12208495 | does not support | PubMed abstract | confirmed |  |
| 141, 158, 175, 277 | HCRTR1 | Gq/11 | 18488139 | does not support | PubMed abstract | confirmed |  |
| 143, 160, 177, 279 | HCRTR1 | Gq/11 | 26582739 | not about this receptor | PubMed abstract | confirmed | abstract level only; see caveat A2 |
| 145, 162, 179, 281 | HCRTR1 | Gq/11 | 14691055 | does not support | saved page | corrected | C1: string is PubMed's rendering, not the saved page's; verdict holds |
| 146, 163, 180, 282 | HCRTR1 | Gq/11 | 10880509 | does not support | PubMed abstract | confirmed |  |
| 148, 165, 182, 284 | HCRTR1 | Gq/11 | 15683363 | does not support | PubMed abstract | confirmed |  |
| 149, 166, 183, 285 | HCRTR1 | Gq/11 | 17050705 | does not support | saved page | confirmed |  |
| 150, 167, 184, 286 | HCRTR1 | Gq/11 | 9491897 | does not support | PubMed abstract | confirmed |  |
| 151, 168, 185, 287 | HCRTR1 | Gq/11 | 10498827 | does not support | saved page | confirmed |  |
| 152, 169, 186, 288 | HCRTR1 | Gq/11 | 20002100 | does not support | saved page | corrected | C1: string is PubMed's rendering, not the saved page's; verdict holds |
| 153, 170, 187, 289 | HCRTR1 | Gq/11 | 22550093 | does not support | PubMed abstract | confirmed |  |
| 189, 206, 223, 257, 308, 325, 342, 359 | HCRTR1 | Gi/o | 12606634 | does not support | PubMed abstract | confirmed |  |
| 190, 258, 343 | HCRTR1 | Gi/o | 12702704 | supports | PubMed abstract | confirmed |  |
| 191, 208, 225, 259, 310, 327, 344, 361 | HCRTR1 | Gi/o | 12208495 | does not support | PubMed abstract | confirmed |  |
| 192, 209, 226, 260, 311, 328, 345, 362 | HCRTR1 | Gi/o | 18488139 | does not support | PubMed abstract | confirmed |  |
| 194, 211, 228, 262, 313, 330, 347, 364 | HCRTR1 | Gi/o | 26582739 | not about this receptor | PubMed abstract | confirmed | abstract level only; see caveat A2 |
| 196, 213, 230, 264, 315, 332, 349, 366 | HCRTR1 | Gi/o | 14691055 | does not support | saved page | corrected | C1: string is PubMed's rendering, not the saved page's; verdict holds |
| 197, 214, 231, 265, 316, 333, 350, 367 | HCRTR1 | Gi/o | 10880509 | does not support | PubMed abstract | confirmed |  |
| 199, 216, 233, 267, 318, 335, 352, 369 | HCRTR1 | Gi/o | 15683363 | does not support | PubMed abstract | confirmed |  |
| 200, 217, 234, 268, 319, 336, 353, 370 | HCRTR1 | Gi/o | 17050705 | does not support | saved page | confirmed |  |
| 201, 218, 235, 269, 320, 337, 354, 371 | HCRTR1 | Gi/o | 9491897 | does not support | PubMed abstract | confirmed |  |
| 202, 219, 236, 270, 321, 338, 355, 372 | HCRTR1 | Gi/o | 10498827 | does not support | saved page | confirmed |  |
| 203, 220, 237, 271, 322, 339, 356, 373 | HCRTR1 | Gi/o | 20002100 | does not support | saved page | corrected | C1: string is PubMed's rendering, not the saved page's; verdict holds |
| 204, 221, 238, 272, 323, 340, 357, 374 | HCRTR1 | Gi/o | 22550093 | does not support | PubMed abstract | confirmed |  |
| 205, 222, 239, 273, 324, 341, 358, 375 | HCRTR1 | Gi/o | 18198212 | does not support | PubMed abstract | confirmed |  |
| 210, 363 | HCRTR1 | Gi/o | 27237973 | unread | PubMed abstract | confirmed | abstract does not name the subtype; see caveat A4 |
| 229 | HCRTR1 | Gi/o | Intracell | unread | saved page | confirmed | no quotation (unread); Crossref identification found on saved page 83ad96d7c153c621.txt |
| 240, 291 | HCRTR1 | Gs | 12606634 | does not support | PubMed abstract | confirmed |  |
| 241, 292 | HCRTR1 | Gs | 12702704 | does not support | PubMed abstract | confirmed |  |
| 242, 293 | HCRTR1 | Gs | 12208495 | does not support | PubMed abstract | confirmed |  |
| 243, 294 | HCRTR1 | Gs | 18488139 | does not support | PubMed abstract | confirmed |  |
| 245, 296 | HCRTR1 | Gs | 26582739 | not about this receptor | PubMed abstract | confirmed | abstract level only; see caveat A2 |
| 247, 298 | HCRTR1 | Gs | 14691055 | does not support | saved page | corrected | C1: string is PubMed's rendering, not the saved page's; verdict holds |
| 248, 299 | HCRTR1 | Gs | 10880509 | does not support | PubMed abstract | confirmed |  |
| 250, 301 | HCRTR1 | Gs | 15683363 | does not support | PubMed abstract | confirmed |  |
| 251, 302 | HCRTR1 | Gs | 17050705 | does not support | saved page | confirmed |  |
| 252, 303 | HCRTR1 | Gs | 9491897 | does not support | PubMed abstract | confirmed |  |
| 253, 304 | HCRTR1 | Gs | 10498827 | does not support | saved page | confirmed |  |
| 254, 305 | HCRTR1 | Gs | 20002100 | does not support | saved page | corrected | C1: string is PubMed's rendering, not the saved page's; verdict holds |
| 255, 306 | HCRTR1 | Gs | 22550093 | does not support | PubMed abstract | confirmed |  |
| 256, 307 | HCRTR1 | Gs | 18198212 | does not support | PubMed abstract | confirmed |  |
| 278 | HCRTR1 | Gq/11 | 27237973 | supports | PubMed abstract | confirmed | abstract does not name the subtype; see caveat A4 |
| 297 | HCRTR1 | Gs | Intracell | unread | saved page | confirmed | no quotation (unread); Crossref identification found on saved page 83ad96d7c153c621.txt |
| 317 | HCRTR1 | Gi/o | 16430869 | supports | PubMed abstract | confirmed |  |
| 378, 383 | LPAR3 | Gq/11 | 11040035 | unread | PubMed abstract | confirmed |  |
| 388, 391, 394, 409 | LTB4R2 | Gq/11 | 10889186 | does not support | PubMed abstract | confirmed |  |
| 389, 392, 395, 410 | LTB4R2 | Gq/11 | 10913347 | does not support | PubMed abstract | confirmed |  |
| 390 | LTB4R2 | Gq/11 | 10934230 | supports | connector full text | confirmed |  |
| 398, 401, 404, 407, 413, 416, 419, 422 | LTB4R2 | Gi/o | 10913347 | does not support | PubMed abstract | confirmed |  |
| 400 | LTB4R2 | Gi/o | 10889186 | supports | PubMed abstract | confirmed |  |
| 408, 417 | LTB4R2 | Gi/o | 10934230 | supports | connector full text | confirmed |  |
| 424, 429, 434, 459 | MTNR1A | Gq/11 | 7946354 | does not support | PubMed abstract | confirmed |  |
| 425, 430, 435, 460 | MTNR1A | Gq/11 | 15695169 | does not support | PubMed abstract | confirmed |  |
| 426 | MTNR1A | Gq/11 | 11698691 | unread | PubMed abstract | confirmed |  |
| 428, 433, 438, 463 | MTNR1A | Gq/11 | 11992626 | does not support | PubMed abstract | confirmed |  |
| 437 | MTNR1A | Gq/11 | 12957828 | unread | PubMed abstract | confirmed |  |
| 443, 448, 453, 458 | MTNR1A | Gi/o | 11992626 | supports | PubMed abstract | confirmed |  |
| 466, 471, 476, 481 | MTNR1A | Gi/o | 11698691 | unread | PubMed abstract | confirmed |  |
| 484, 486, 488, 498 | NPY2R | Gq/11 | 8132619 | does not support | PubMed abstract | confirmed |  |
| 489 | NPY2R | Gq/11 | 15308651 | supports the family but not the gene | PubMed abstract | confirmed |  |
| 494, 500 | NPY2R | Gi/o | 8132619 | supports | PubMed abstract | confirmed |  |
| 505 | NPY2R | Gi/o | 15308651 | supports the family but not the gene | PubMed abstract | confirmed |  |
| 508-510, 515 | PTGER1 | Gq/11 | 7766667 | does not support | PubMed abstract | confirmed |  |
| 511-514, 516-519 | PTGER1 | Gi/o | 7766667 | does not support | PubMed abstract | confirmed |  |
| 521, 527, 529, 533 | S1PR2 | Gq/11 | 17283075 | does not support | saved page | confirmed | see caveat A5 |
| 523 | S1PR2 | G12/13 | 17283075 | supports the family but not the gene | saved page | confirmed |  |
| 530 | S1PR2 | Gs | 9854026 | supports | PubMed abstract | confirmed |  |
| 531, 535 | S1PR2 | Gs | 17283075 | does not support | saved page | confirmed |  |

## 7. DOIs of the records read (PubMed)

10498827 [10.1038/sj.bjp.0702780](https://doi.org/10.1038/sj.bjp.0702780); 10880509 [10.1074/jbc.M002603200](https://doi.org/10.1074/jbc.M002603200); 10889186 [10.1074/jbc.C000382200](https://doi.org/10.1074/jbc.C000382200);
10913347 [10.1006/bbrc.2000.3153](https://doi.org/10.1006/bbrc.2000.3153); 10934230 [10.1084/jem.192.3.421](https://doi.org/10.1084/jem.192.3.421); 11040035 [10.1124/mol.58.5.895](https://doi.org/10.1124/mol.58.5.895);
11698691 [10.1126/stke.2001.107.pe39](https://doi.org/10.1126/stke.2001.107.pe39); 11992626 [10.1016/s0006-2952(01)00881-4](https://doi.org/10.1016/s0006-2952(01)00881-4); 12069813 [10.1016/s1388-1981(02)00140-3](https://doi.org/10.1016/s1388-1981(02)00140-3);
12208495 [10.1016/s0014-5793(02)03101-0](https://doi.org/10.1016/s0014-5793(02)03101-0); 12606634 [10.1124/jpet.102.048025](https://doi.org/10.1124/jpet.102.048025); 12702704 [10.1152/jn.00001.2003](https://doi.org/10.1152/jn.00001.2003);
12957828 [10.2741/1089](https://doi.org/10.2741/1089); 14623894 [10.1074/jbc.M307214200](https://doi.org/10.1074/jbc.M307214200); 14691055 [10.1038/sj.bjp.0705610](https://doi.org/10.1038/sj.bjp.0705610);
15308651 [10.1124/jpet.104.071415](https://doi.org/10.1124/jpet.104.071415); 15683363 [10.1042/BJ20041745](https://doi.org/10.1042/BJ20041745); 15692146 [10.1124/mol.104.008615](https://doi.org/10.1124/mol.104.008615);
15695169 [10.1016/j.neuropharm.2004.09.007](https://doi.org/10.1016/j.neuropharm.2004.09.007); 16430869 [10.1016/j.bcp.2005.12.021](https://doi.org/10.1016/j.bcp.2005.12.021); 16787916 [10.1074/jbc.M602191200](https://doi.org/10.1074/jbc.M602191200);
16844083 [10.1016/j.bbrc.2006.06.175](https://doi.org/10.1016/j.bbrc.2006.06.175); 17050705 [10.1523/JNEUROSCI.2609-06.2006](https://doi.org/10.1523/JNEUROSCI.2609-06.2006); 17283075 [10.1074/jbc.M609695200](https://doi.org/10.1074/jbc.M609695200);
18198212 [10.1096/fj.07-098723](https://doi.org/10.1096/fj.07-098723); 18488139 [10.1007/s00018-008-8206-z](https://doi.org/10.1007/s00018-008-8206-z); 20002100 [10.1111/j.1476-5381.2009.00535.x](https://doi.org/10.1111/j.1476-5381.2009.00535.x);
20622109 [10.1152/ajpheart.00977.2009](https://doi.org/10.1152/ajpheart.00977.2009); 21907704 [10.1016/j.bbrc.2011.08.087](https://doi.org/10.1016/j.bbrc.2011.08.087); 22266325 [10.1016/j.bbrc.2012.01.027](https://doi.org/10.1016/j.bbrc.2012.01.027);
22550093 [10.1124/mol.112.078063](https://doi.org/10.1124/mol.112.078063); 22666216 [10.3389/fendo.2011.00045](https://doi.org/10.3389/fendo.2011.00045); 2553931 (no DOI in PubMed); 25815174 [10.1093/ckj/sfv011](https://doi.org/10.1093/ckj/sfv011);
26582739 [10.1016/j.cellsig.2015.11.009](https://doi.org/10.1016/j.cellsig.2015.11.009); 27237973 [10.1016/j.bbrc.2016.05.130](https://doi.org/10.1016/j.bbrc.2016.05.130); 2840317 [10.1096/fasebj.2.11.2840317](https://doi.org/10.1096/fasebj.2.11.2840317);
7766667 [10.1016/0304-4165(94)00182-w](https://doi.org/10.1016/0304-4165(94)00182-w); 7796937 [10.1016/0303-7207(94)03424-r](https://doi.org/10.1016/0303-7207(94)03424-r); 7946354 [10.1016/0896-6273(94)90055-8](https://doi.org/10.1016/0896-6273(94)90055-8);
8132619 (no DOI in PubMed); 8663363 [10.1074/jbc.271.29.17267](https://doi.org/10.1074/jbc.271.29.17267); 9491897 [10.1016/s0092-8674(00)80949-6](https://doi.org/10.1016/s0092-8674(00)80949-6); 9854026 (no DOI in PubMed);
10531408 [10.1124/mol.56.5.1014](https://doi.org/10.1124/mol.56.5.1014); 7532011 [10.1016/0167-4889(94)00198-n](https://doi.org/10.1016/0167-4889(94)00198-n); 10806476 [10.1038/35010529](https://doi.org/10.1038/35010529) (retracted);
36101495 [10.1002/prp2.1003](https://doi.org/10.1002/prp2.1003).
