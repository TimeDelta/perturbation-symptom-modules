# Check of batch 3 of the decision 9.99 pass (ADRA1A ... TSHR)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch3_check.md`, the
> independent check of `batch3_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch3_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch3_check.progress.md`. Work files (scripts, the list of units, the table of section 6):
`batch3_check_work/`. Pages and excerpts saved by this check: `batch3_check_pages/`. Abstracts were read through the
PubMed connector (according to PubMed; DOIs in section 7). The PMC pages of Damian 2012, Stevens & Parsi 2010,
Fukushima 1998 and Lad 1985, the Lee 2006 text and the first part of the FZD review are the saved pages in
`batch3_pages/`. The four texts the batch read inline and could not save were re-read whole: Fiore 1994 through the
PubMed connector's full-text tool (PMC2191537), Jiang 1996, Lin 2002 and the second part of the FZD review through the
Consensus connector (0 credits charged); the passages checked are saved as excerpts in `batch3_check_pages/`. No
measurement on any graph is involved and none is owed on v5. No text addressed to an AI assistant was met on any page;
the PubMed connector's responses carry a notice to the tool's user requiring attribution to PubMed and DOI links,
reported here and not otherwise acted on.

## 1. Result

- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` (working tree, 27 November 2026) holds 140
  rows for the 14 receptors, which expand to 460 (receptor, G alpha gene, family, role, citation) items, the two EDNRB
  title items included. `batch3.csv` holds exactly those 460: none missing, none extra, none twice.
- **Lines checked: 253 of 460** - all 202 with verdict "does not support" (164) or "not about this receptor" (38), and
  every fifth of the other 258 in file order (51). They collapse to 81 distinct (receptor, citation, family, verdict,
  quotation) units over all 43 PMIDs but 20664520 (no line of it fell in the sample) and both title items.
- **Tally by line: confirmed 253, corrected 0, not found 0.** Of the 253, 182 lines hold with a stated limit
  (section 3); 120 of those carry only the general limit that the verdict was drawn from an abstract (L4).
- **Quotations:** every quotation on a checked line is in the source its line names, word for word, apart from the
  renderings of section 4. The 9 sampled lines with no quotation are "unread" lines that claim none.
- **PMIDs:** each of the 43 PMIDs is the paper its line describes (title, journal, year, authors from the PubMed
  record), and for every receptor the batch's citation items are the reference list of the primary transduction
  mechanism in the saved GtoPdb file.
- **Verdicts:** none is overturned. No sentence of the report is qualified; its tallies recompute exactly (section 5).
- **The broken reference (GHSR, PMID 20556829, 14 lines): confirmed on every point** (section 2).

## 2. The broken references

1. **GHSR, 20556829 (csv lines 165, 171, 173, 183 Gq/11; 167, 169 G12/13; 175, 177, 179, 181, 185, 187, 189, 191
   Gi/o): confirmed, "not about this receptor". A wrong PMID.** PubMed's record for 20556829 is Stevens T, Parsi MA,
   "Endoscopic ultrasound for the diagnosis of chronic pancreatitis", World J Gastroenterol 16(23):2841-50, 21 June
   2010, doi 10.3748/wjg.v16.i23.2841, PMC2887579. Its abstract opens with the batch's quotation, "Endoscopic
   ultrasound (EUS) has become a well accepted test for the diagnosis of chronic pancreatitis.", and its title,
   abstract and MeSH terms name no receptor. On the saved full text (`batch3_pages/2279a244408f75c9.html`) the strings
   ghrelin, GHS, "G protein", "G-protein", secretagogue and "growth hormone" occur 0 times each. The saved GtoPdb file
   for target 246 (`batch3_pages/gtopdb_target_246_transduction.json`) lists the same PMID under its primary Gq/G11
   mechanism with authors "Stevens T, Parsi MA" and journal "World J Gastroenterol", so the wrong PMID is in GtoPdb's
   own entry, as the batch says. Neither the batch nor this check found which paper GtoPdb meant; no source read
   states it. What the wrong PMID costs: with it gone, GHSR's 14 coupling rows rest on one table citation, 22117076.
2. **GHSR, 22117076 on the Gi/o and G12/13 rows (lines 174, 176, 178, 180, 184, 186, 188, 190; 166, 168): confirmed,
   "does not support".** On the saved page (`batch3_pages/fc10a20484b4bb4e.html`, PMC3281683), Results: "As shown in
   Fig. 3B, a significant increase in GTPγS binding to Gαq was observed in the presence of the purified ligand-free
   GHS-R1a receptor, as compared with the binding measured in the absence of the receptor. Such an increase was
   specific of Gαq, because no significant change in GTPγS was observed with the two other Gα subtypes, i.e. Gαi and
   Gαs (supplemental Data S3)." The strings G12, G13, Gα12, Gα13, Rho, RhoA and SRE occur 0 times. So every one of
   the 10 secondary GHSR rows has both table citations failing, as the report says. Limit L7.
3. **FPR2, 8662841 and 2983319 (lines 84, 90, 96, 126 and 85, 91, 97, 127 Gq/11; 102, 108, 114, 120, 132, 138, 144,
   150 and 103, 109, 115, 121, 133, 139, 145, 151 Gi/o): confirmed, "not about this receptor", with limit L1.** Both
   PMIDs are the papers named (Jiang et al. 1996, J Biol Chem 271(23):13430-4, "Pertussis toxin-sensitive activation
   of phospholipase C by the C5a and fMet-Leu-Phe receptors"; Lad et al. 1985, PNAS 82(3):869-73, "Association of the
   N-formyl-Met-Leu-Phe receptor in human neutrophils with a GTP-binding protein sensitive to pertussis toxin").
   They are not wrong PMIDs: they are GtoPdb's own references for FPR2/ALX (target 223). The sentences are about "the
   fMLP receptor" / "the fMet-Leu-Phe receptor"; neither paper says which gene, and the strings FPRL1, FPR2 and
   lipoxin do not occur in Jiang 1996 (whole text re-read). The batch marked its reading that this is FPR1 as having
   no quotation behind it. This check adds one from a table citation of the same receptor, Fiore et al. 1994
   (PMC2191537), which treats the two as separate cDNAs: "transient expression of plasmid DNAs for orphan receptors
   (i.e., denoted pINF114, plNF154) and formyl peptide receptor (FPR)" (Materials and Methods); "CHO cells transfected
   with plNF114 display specific binding with LXA4 (Ka ~5 nM), and, for purposes of direct comparison, those
   transfected with FPR (right) displayed high affinity binding for its ligand FMLP" (Results); "The 2.4-2.6-kb band
   is also FMLP-like, but distinct from LXA4 receptor" (Results). pINF114 is the lipoxin A4 receptor of that paper
   (today FPR2/ALX). That quotation shows the usage of the period; it does not say which cDNA Jiang 1996 transfected
   or which receptor Lad 1985's neutrophil membranes carried, so that step stays unquoted.
4. **PTGIR, GtoPdb's Gq reference 12016224 (named in the notes of lines 274, 276, 278, 290; not a table citation):
   confirmed retracted.** PubMed's record for 12016224 (Miggin SM, Kinsella BT, J Biol Chem 277(30):27053-64, doi
   10.1074/jbc.M203353200) carries the article type "Retracted Publication".
5. **FZD7, the source behind the review's E. coli sentence (lines 155, 160): confirmed as the batch describes.**
   Crossref's record for doi 10.1038/npre.2009.2765.1 (saved `batch3_check_pages/b7dcee796396ca06.txt`) is Katanaev &
   Buestorf, "Frizzled Proteins are bona fide G Protein-Coupled Receptors", container "Nature Precedings", dated 9
   January 2009. Whether a peer-reviewed version exists was not searched by the batch or by this check. Limit L6.

## 3. Limits on confirmed lines

- **L1 (24 lines; FPR2, 8662841 and 2983319).** "Not about this receptor" rests on reading "the fMLP receptor" as FPR
  (FPR1). No sentence in either paper says so; item 3 above gives the nearest quotation.
- **L2 (12 lines; FPR2, 11689885, lines 86, 92, 98, 128 and 104, 110, 116, 122, 134, 140, 146, 152).** The abstract
  is about mouse neutrophils stimulated with fMLP and names neither a formyl peptide receptor subtype nor a G protein.
  The batch calls this "does not support" where it calls the two fMLP papers of L1 "not about this receptor"; the two
  labels are applied to the same kind of sentence. Either label leaves the rows without support from this paper. Its
  full text was not read by the batch or by this check.
- **L3 (24 lines; the EFFECTOR-ONLY lines: GPER1 15705806 Gi/o; LPAR1 11040035 Gq/11 and G12/13, 9600933 G12/13;
  PTGIR 7511597 Gq/11; PTH1R 8082781 Gq/11).** Each sentence is about this receptor and reports the effector response
  of the family (inositol phosphates, calcium, phospholipase C, Rho-dependent shape change). "Does not support"
  follows the passes' convention that an effector response without a transducer test does not count; the report says
  that convention is the passes' and not a ruling. Under the opposite reading these 24 lines would be effector-level
  support, which would change the state of LPAR1 Gq/11 (4 rows), LPAR1 G12/13 (2 rows) and PTGIR Gq/11 (4 rows) in
  the report's section 3.
- **L4 (120 lines).** Verdict drawn from the abstract alone; the full text was not open to the batch. Confirmed as a
  statement about the abstract.
- **L5 (10 lines; RXFP1, 15956721, lines 375, 401 Gs and 336, 349, 362, 388, 414, 427, 440, 453 Gi/o).** The quoted
  sentence, "However, relaxin did not increase cAMP production in MCF-7 cells.", is about endogenous relaxin receptors
  in MCF-7 cells, and the Gi/o verdict is unaffected. For Gs, the same abstract opens "Relaxin stimulates cAMP
  production and activation of ERK and PI3K in THP-1 cells." and ends with "synergistic stimulation of cAMP by relaxin
  and forskolin" under type V adenylyl cyclase, "which is activated by PKCζ". The batch counts a cAMP rise in THP-1
  cells as effector-level "supports" for Gs on 15604116 and 17509748; here it reads the THP-1 sentence as background
  and the type V response as PKCζ-mediated. The reading is tenable and changes no row (RXFP1's Gs rows have other
  support). The csv note of the Gi/o lines repeats its ABSTRACT-ONLY sentence twice. The PubMed connector's full-text
  tool returns no text for PMC2799245.
- **L6 (2 lines; FZD7, 24032637, lines 155, 160).** Family-level support is secondhand (a review), and one of its
  three statements cites a Nature Precedings posting of 9 January 2009. The other two are the Xenopus sentence
  (pertussis toxin; Winklbauer et al. 2001) and "an association between FZD7 and G α s and possibly G α o"
  (co-immunoprecipitation; von Maltzahn et al. 2012).
- **L7 (10 lines; GHSR, 22117076 Gi/o and G12/13).** The Gαi negative is in a reconstituted system with one
  subtype ("Gαi2 and Gβ1γ2 were produced"); the data are in supplemental Data S3, not read. Go, Gz and the
  transducins were not tested, and G12/13 was not tested at all, so for those the paper is silent, not negative.
- **L8 (2 lines; LPAR5, 16774927, lines 250, 255).** The quoted conclusion names Gq ("GPR92 couples to G q"); G11 is
  covered by the minigene's label, "Gq/11 (MGLQLNLKEYNLV)". The saved text runs words together at the quotation
  ("PTX hadnoeffectoncalciumlevels(Fig.5 D ). Theseresultsindicatethat").

## 4. Renderings not counted as corrections

- Greek letters and subscripts restored from the connector's substitute glyphs (Jiang 1996, Lin 2002: "G␣ q/11",
  "G i/o"; the FZD review: "G α o").
- Fiore 1994 is OCR of a scan; the batch normalized "observedwhen la- beled", "37~" and "plNF114", and says so.
- 7532011's PubMed record prints "G1 proteins" for Gi; the batch quotes it as printed and notes it.

## 5. The report

Recomputed from `batch3.csv`: 164 / 107 / 81 / 70 / 38 lines; "does not support" = 22 on a full text and 142 on an
abstract, 24 effector-only; 140 rows = 61 with a "supports", 41 family only, 24 with every citation failing (GHSR
Gi/o 8 and G12/13 2, GPER1 Gs 2, LPAR1 Gq/11 4 and G12/13 2, PROKR1 Gs 2, PTGIR Gq/11 4; 10 on full texts alone),
14 unread (ADRA1A G12/13 2, AGTR1 Gi/o 8, FPR2 Gq/11 4). All match. The report's statements about GtoPdb's secondary
references (targets 22, 221, 223, 246, 331, 335, 345) match the saved files, and its quotations from the abstracts of
14761886, 15539556, 11773440, 15905359, 21402696 and 15772293 are word for word in today's PubMed records. Lin 2002's
"11.2 ± 2.27 fmol/10^5 cells" is as printed and is 67,400 sites per cell by arithmetic.

Not checked: the 10 lines of 20664520 (none sampled); Schwindinger 1998 and Esbrit 2000 beyond the abstract of the
first; 9054374, 10856878, 14736339; the licences of the pages.

## 6. Units checked

L-codes are the limits of section 3. "csv lines" are file line numbers (header = line 1).

| # | Receptor | Citation | Family | csv lines | Batch verdict | Quotation | Result |
|---|---|---|---|---|---|---|---|
| 1 | ADRA1A | 14609720 | G12/13 | 6 | unread | found verbatim | confirmed |
| 2 | ADRA1A | 11337028 | Gq/11 | 11 | unread | found verbatim | confirmed |
| 3 | AGTR1 | 10977869 | Gq/11 | 16 | supports the family but not the gene | found verbatim | confirmed |
| 4 | AGTR1 | 10977869 | Gq/11 | 21 | supports | found verbatim | confirmed |
| 5 | EDNRB | 9226297 | Gq/11 | 26 | unread | found verbatim | confirmed |
| 6 | EDNRB | Endothelin receptors a | Gq/11 | 31 | unread | no quotation (nothing read) | confirmed |
| 7 | EDNRB | Cell signalling by end | Gq/11 | 36 | unread | no quotation (nothing read) | confirmed |
| 8 | EDNRB | 7882989 | Gi/o | 41, 81 | supports the family but not the gene | found verbatim | confirmed |
| 9 | EDNRB | 9226297 | Gi/o | 46, 66 | unread | found verbatim | confirmed |
| 10 | EDNRB | Endothelin receptors a | Gs | 51 | unread | no quotation (nothing read) | confirmed |
| 11 | EDNRB | Cell signalling by end | Gi/o | 56, 76 | unread | no quotation (nothing read) | confirmed |
| 12 | EDNRB | 7882989 | Gq/11 | 61 | supports | found verbatim | confirmed |
| 13 | EDNRB | Endothelin receptors a | Gi/o | 71 | unread | no quotation (nothing read) | confirmed |
| 14 | FPR2 | 8006586 | Gq/11 | 82, 88, 94, 124 | does not support | found verbatim | confirmed |
| 15 | FPR2 | 8389617 | Gq/11 | 83, 89, 95, 125 | does not support | found verbatim | confirmed (L4) |
| 16 | FPR2 | 8662841 | Gq/11 | 84, 90, 96, 126 | not about this receptor | found verbatim | confirmed (L1) |
| 17 | FPR2 | 2983319 | Gq/11 | 85, 91, 97, 127 | not about this receptor | found verbatim | confirmed (L1) |
| 18 | FPR2 | 11689885 | Gq/11 | 86, 92, 98, 128 | does not support | found verbatim | confirmed (L2, L4) |
| 19 | FPR2 | 8389617 | Gi/o | 101 | supports | found verbatim | confirmed |
| 20 | FPR2 | 8662841 | Gi/o | 102, 108, 114, 120, 132, 138, 144, 150 | not about this receptor | found verbatim | confirmed (L1) |
| 21 | FPR2 | 2983319 | Gi/o | 103, 109, 115, 121, 133, 139, 145, 151 | not about this receptor | found verbatim | confirmed (L1) |
| 22 | FPR2 | 11689885 | Gi/o | 104, 110, 116, 122, 134, 140, 146, 152 | does not support | found verbatim | confirmed (L2, L4) |
| 23 | FPR2 | 8006586 | Gi/o | 112, 136 | supports | found verbatim | confirmed |
| 24 | FPR2 | 17191385 | Gi/o | 123, 147 | unread | no quotation (nothing read) | confirmed |
| 25 | FZD7 | 24032637 | Gi/o | 155, 160 | supports the family but not the gene | found verbatim | confirmed (L6) |
| 26 | GHSR | 20556829 | Gq/11 | 165, 171, 173, 183 | not about this receptor | found verbatim | confirmed |
| 27 | GHSR | 22117076 | G12/13 | 166, 168 | does not support | found verbatim | confirmed (L7) |
| 28 | GHSR | 20556829 | G12/13 | 167, 169 | not about this receptor | found verbatim | confirmed |
| 29 | GHSR | 22117076 | Gq/11 | 170 | supports the family but not the gene | found verbatim | confirmed |
| 30 | GHSR | 22117076 | Gi/o | 174, 176, 178, 180, 184, 186, 188, 190 | does not support | found verbatim | confirmed (L7) |
| 31 | GHSR | 20556829 | Gi/o | 175, 177, 179, 181, 185, 187, 189, 191 | not about this receptor | found verbatim | confirmed |
| 32 | GPER1 | 15705806 | Gi/o | 192, 195, 198, 204, 210, 213, 216, 219 | does not support | found verbatim | confirmed (L3) |
| 33 | GPER1 | 11043579 | Gi/o | 196, 217 | supports | found verbatim | confirmed |
| 34 | GPER1 | 15705806 | Gs | 201, 207 | does not support | found verbatim | confirmed (L4) |
| 35 | GPER1 | 11043579 | Gs | 202, 208 | does not support | found verbatim | confirmed (L4) |
| 36 | GPER1 | 15090535 | Gs | 203, 209 | does not support | found verbatim | confirmed (L4) |
| 37 | GPER1 | 15090535 | Gi/o | 206 | supports | found verbatim | confirmed |
| 38 | LPAR1 | 9600933 | Gq/11 | 222, 228, 230, 240 | does not support | found verbatim | confirmed |
| 39 | LPAR1 | 11040035 | Gq/11 | 223, 229, 231, 241 | does not support | found verbatim | confirmed (L3) |
| 40 | LPAR1 | 9600933 | G12/13 | 224, 226 | does not support | found verbatim | confirmed (L3) |
| 41 | LPAR1 | 11040035 | G12/13 | 225, 227 | does not support | found verbatim | confirmed (L3) |
| 42 | LPAR1 | 11040035 | Gi/o | 233, 245 | supports | found verbatim | confirmed |
| 43 | LPAR1 | 9600933 | Gi/o | 238 | supports the family but not the gene | found verbatim | confirmed |
| 44 | LPAR5 | 16774927 | Gq/11 | 250, 255 | supports | found verbatim | confirmed (L8) |
| 45 | PROKR1 | 12427552 | Gq/11 | 256, 259, 262, 268 | does not support | found verbatim | confirmed (L4) |
| 46 | PROKR1 | 11886876 | Gq/11 | 263 | supports the family but not the gene | found verbatim | confirmed |
| 47 | PROKR1 | 12427552 | Gs | 265, 271 | does not support | found verbatim | confirmed (L4) |
| 48 | PROKR1 | 11886876 | Gs | 266, 272 | does not support | found verbatim | confirmed |
| 49 | PROKR1 | 16299550 | Gs | 267, 273 | does not support | found verbatim | confirmed (L4) |
| 50 | PTGIR | 7511597 | Gq/11 | 274, 276, 278, 290 | does not support | found verbatim | confirmed (L3) |
| 51 | PTGIR | 7532011 | Gq/11 | 275, 277, 279, 291 | does not support | found verbatim | confirmed (L4) |
| 52 | PTGIR | 7511597 | Gi/o | 280, 282, 284, 288, 294, 296, 298, 300 | does not support | found verbatim | confirmed (L4) |
| 53 | PTGIR | 7532011 | Gi/o | 283 | supports | found verbatim | confirmed |
| 54 | PTGIR | 7511597 | Gs | 292 | supports | found verbatim | confirmed |
| 55 | PTGIR | 7532011 | Gi/o | 301 | supports the family but not the gene | found verbatim | confirmed |
| 56 | PTH1R | 8082781 | Gq/11 | 303, 307, 311, 319 | does not support | found verbatim | confirmed (L3) |
| 57 | PTH1R | 17040990 | Gq/11 | 305, 309, 313, 321 | does not support | found verbatim | confirmed (L4) |
| 58 | PTH1R | 8732687 | Gq/11 | 310 | supports | found verbatim | confirmed |
| 59 | PTH1R | 17040990 | Gs | 317 | supports the family but not the gene | found verbatim | confirmed |
| 60 | PTH1R | 9704578 | Gs | 324 | supports | found verbatim | confirmed |
| 61 | RXFP1 | 17509748 | Gi/o | 326, 339, 352, 378, 404, 417, 430, 443 | does not support | found verbatim | confirmed (L4) |
| 62 | RXFP1 | 11517286 | Gi/o | 327, 340, 353, 379, 405, 418, 431, 444 | does not support | found verbatim | confirmed (L4) |
| 63 | RXFP1 | 19029286 | Gi/o | 331, 409 | supports the family but not the gene | found verbatim | confirmed |
| 64 | RXFP1 | 18805799 | Gi/o | 332, 345, 358, 384, 410, 423, 436, 449 | does not support | found verbatim | confirmed (L4) |
| 65 | RXFP1 | 10935549 | Gi/o | 333, 346, 359, 385, 411, 424, 437, 450 | does not support | found verbatim | confirmed (L4) |
| 66 | RXFP1 | 11809971 | Gi/o | 334, 347, 360, 386, 412, 425, 438, 451 | does not support | found verbatim | confirmed (L4) |
| 67 | RXFP1 | 10235632 | Gi/o | 335, 348, 361, 387, 413, 426, 439, 452 | does not support | found verbatim | confirmed (L4) |
| 68 | RXFP1 | 15956721 | Gi/o | 336, 349, 362, 388, 414, 427, 440, 453 | does not support | found verbatim | confirmed (L5, L4) |
| 69 | RXFP1 | 15604116 | Gi/o | 337, 350, 363, 389, 415, 428, 441, 454 | does not support | found verbatim | confirmed (L4) |
| 70 | RXFP1 | 12595573 | Gi/o | 338, 351, 364, 390, 416, 429, 442, 455 | does not support | found verbatim | confirmed (L4) |
| 71 | RXFP1 | 15956719 | Gi/o | 354 | supports | found verbatim | confirmed |
| 72 | RXFP1 | 11517286 | Gs | 366 | supports | found verbatim | confirmed |
| 73 | RXFP1 | 18805799 | Gs | 371 | supports | found verbatim | confirmed |
| 74 | RXFP1 | 15956721 | Gs | 375, 401 | does not support | found verbatim | confirmed (L5, L4) |
| 75 | RXFP1 | 12595573 | Gs | 377 | supports the family but not the gene | found verbatim | confirmed |
| 76 | RXFP1 | 17509748 | Gs | 391 | supports | found verbatim | confirmed |
| 77 | RXFP1 | 19029286 | Gs | 396 | supports | found verbatim | confirmed |
| 78 | RXFP1 | 15604116 | Gs | 402 | supports | found verbatim | confirmed |
| 79 | RXFP1 | 15956719 | Gi/o | 432 | supports the family but not the gene | found verbatim | confirmed |
| 80 | RXFP1 | 16569707 | Gi/o | 446 | supports the family but not the gene | found verbatim | confirmed |
| 81 | TSHR | 8188646 | Gq/11 | 458 | supports the family but not the gene | found verbatim | confirmed |

## 7. Sources (according to PubMed)

Re-read in full text by this check: Fiore 1994 [doi](https://doi.org/10.1084/jem.180.1.253) (PMC2191537); Jiang 1996
[doi](https://doi.org/10.1074/jbc.271.23.13430); Lin 2002 [doi](https://doi.org/10.1074/jbc.M202139200); Dijksterhuis
2014 [doi](https://doi.org/10.1111/bph.12364). On saved pages: Damian 2012
[doi](https://doi.org/10.1074/jbc.M111.288324); Stevens & Parsi 2010 [doi](https://doi.org/10.3748/wjg.v16.i23.2841);
Fukushima 1998 [doi](https://doi.org/10.1073/pnas.95.11.6151); Lee 2006 [doi](https://doi.org/10.1074/jbc.M603670200);
Lad 1985 [doi](https://doi.org/10.1073/pnas.82.3.869).

Abstracts: 14609720 [doi](https://doi.org/10.1016/j.lfs.2003.07.008); 11337028
[doi](https://doi.org/10.1016/s0163-7258(00)00092-9); 10977869 (no DOI in PubMed); 9226297
[doi](https://doi.org/10.1159/000159219); 7882989 [doi](https://doi.org/10.1111/j.1432-1033.1995.tb20236.x); 8389617
(no DOI); 11689885 [doi](https://doi.org/10.1038/nm1101-1209); 17191385
[doi](https://doi.org/10.1007/978-0-387-34814-8_12); 15705806 [doi](https://doi.org/10.1126/science.1106943); 11043579
[doi](https://doi.org/10.1210/mend.14.10.0532); 15090535 [doi](https://doi.org/10.1074/jbc.M403588200); 11040035
[doi](https://doi.org/10.1124/mol.58.5.895); 12427552 [doi](https://doi.org/10.1016/s0167-4781(02)00546-8); 16299550
[doi](https://doi.org/10.1038/sj.bjp.0706467); 7511597 (no DOI); 7532011
[doi](https://doi.org/10.1016/0167-4889(94)00198-n); 8082781 [doi](https://doi.org/10.1016/0014-5793(94)00878-7);
17040990 [doi](https://doi.org/10.1529/biophysj.106.094813); 8732687 [doi](https://doi.org/10.1210/mend.10.5.8732687);
9704578 [doi](https://doi.org/10.1385/ENDO:8:2:201); 8188646 (no DOI); 17509748
[doi](https://doi.org/10.1016/j.mce.2007.04.001); 11517286 [doi](https://doi.org/10.1093/molehr/7.9.799); 19029286
[doi](https://doi.org/10.1124/mol.108.051227); 18805799 [doi](https://doi.org/10.1093/molehr/gan051); 10935549
[doi](https://doi.org/10.1210/mend.14.8.0510); 11809971 [doi](https://doi.org/10.1126/science.1065654); 10235632
[doi](https://doi.org/10.1016/s0167-0115(99)00007-5); 15956721 [doi](https://doi.org/10.1196/annals.1282.044);
15604116 [doi](https://doi.org/10.1210/me.2004-0279); 12595573 [doi](https://doi.org/10.1210/me.2002-0284); 15956719
[doi](https://doi.org/10.1196/annals.1282.042); 16569707 [doi](https://doi.org/10.1124/mol.105.021691); 20664520
[doi](https://doi.org/10.1038/emboj.2010.168).

Not table citations: 12016224 [doi](https://doi.org/10.1074/jbc.M203353200) (retracted); 15772293
[doi](https://doi.org/10.1124/mol.105.011619); 21402696 [doi](https://doi.org/10.1074/jbc.M110.173237); 15905359
[doi](https://doi.org/10.1210/me.2005-0059); 14761886 [doi](https://doi.org/10.1152/ajpcell.00359.2003); 15539556
[doi](https://doi.org/10.1210/en.2004-1064); 11773440 [doi](https://doi.org/10.1210/mend.16.1.0758).
