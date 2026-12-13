# Check of batch 8 of the decision 9.99 pass (ADORA2A ... TACR2)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch8_check.md`, the
> independent check of `batch8_report.md` (filed beside it). Model: Fable 5.2, by its header and log; finished. Its
> work files are in `batch8_check_work/` beside it, without the text extracted from saved pages; the pages it saved
> are listed in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`.

Fable check of 27 November 2026 (model claude-fable-5-2). Nothing in the repository and neither batch file was
edited. Progress log: `batch8_check.progress.md` (14 steps). Work files: `batch8_check_work/` (units.py, units.json,
match_epmc.py, fulltext.py, table.py, table.md, epmc_records.txt, the two extracted full texts). Pages:
`batch8_check_pages/` (the Europe PMC search answer and the Palanche excerpts). Abstracts were read through the PubMed
connector (according to PubMed; DOIs in section 7) and matched by script against the Europe PMC records of the same
PMIDs, fetched in one request with `experiments/read_public_page.py` (robots allowed, HTTP 200, SHA-256
b8ef95ee...a83e). Full texts: Dalrymple 2011 and Yanagida 2009 from the saved PMC pages (digests recomputed and equal
to those the lines name); Palanche 2001 re-read through the Consensus connector (0 credits). One full text was sought
and not obtained: Hoang 2003 (Consensus: "blocked: not open access"; no PMC copy). No refusal was worked around. No
measurement on any graph is involved; none is owed on v5. No text addressed to an AI assistant was met on any page;
the PubMed connector's responses carry a notice to the tool's user requiring attribution to PubMed and DOI links,
reported here and not otherwise acted on.

## 1. Result

- **Broken references: the report's list stands.** The four that are broken as references (not merely unsupportive):
  P2RY6, 6 rows, no citation (`nan`); ADRB3, 10 rows, a third citation that is a title with no identifier; ADRB3,
  10 rows, PMID 9717730, not about the beta3-adrenoceptor; LTB4R, 12 rows, PMID 9504401, a paper about the
  cysteinyl-leukotriene receptor. Each was re-read here and holds (section 2). Every one of the 41 PMIDs on a checked
  line, and 12037135, exists and is the paper its note names (title, journal, year, volume, pages, authors; section 7).
- **Coverage: confirmed.** `configs/admitted_receptor_g_alpha_coupling.csv` (working tree unmodified against HEAD
  342c8b8, 27 November 2026) holds 136 rows for the 14 receptors, which expand on `|` to 464 (receptor, G alpha
  gene, family, role, citation) items. `batch8.csv` holds exactly those 464: none missing, none extra, none twice.
- **Lines checked: 236 of 464** - all 158 "does not support", all 22 "not about this receptor", and every fifth of
  the other 284 in file order (56: 41 "supports the family but not the gene", 15 "unread"; no "supports" line fell
  in the sample). They collapse to 80 units (receptor, citation, family, verdict, quotation) over 41 PMIDs, the
  ADRB3 title and the P2RY6 `nan`.
- **Tally by line: confirmed 222, corrected 14, not found 0.** All 14 corrections are to a note; no verdict is
  overturned. 50 of the 222 confirmed lines hold with a stated limit (section 4).
- **Quotations:** every quotation on a checked line is in the source its line names, word for word. The 71 abstract
  units match the Europe PMC abstract character for character after markup and whitespace are stripped. The three
  full-text quotations match apart from renderings ("chimeric alpha subunit" for the page's "chimeric α subunit";
  the Consensus text's spacing in "IP 3" and "(4 -10)"). Every ellipsis is marked by the batch; one of them skips a
  sentence that bears on the verdict (C1).
- **Report counts** recomputed from the csv and matched: 3 "supports" (lines 327, 372, 445), 205 family, 158 "does
  not support", 22 "not about this receptor", 76 unread; by row 98 supported, 18 with every line failing (CYSLTR2 8,
  ADORA2A 4, C5AR1 4, PTGFR 2), 20 pending (ADRB3 8, P2RY6 6, CNR2 2, LPAR2 2, LPAR6 2).

Of the 180 failing lines, 160 rest on an abstract alone and 20 on a saved full text (Dalrymple 2011, Yanagida 2009).
For an abstract-only line "confirmed" means: the abstract states the paper's coupling findings and they are for
another family, or states a negative, or (the batch's convention) reports only a calcium rise or a reporter with no G
protein named. The full text could differ; the batch's section 6 lists those papers as owed.

## 2. The broken references, each re-read

- **ADRB3, PMID 9717730, lines 9, 12, 15 ... and 18, 24 (10 lines): confirmed "not about this receptor".** PubMed:
  Large V et al., "Hormone-sensitive lipase expression and activity in relation to lipolysis in human fat cells", J
  Lipid Res 1998;39(8):1688-95. The abstract is about "the relationship between the levels of HSL protein and mRNA
  expressions and the lipolytic capacity"; lipolysis was "induced by catecholamines, an adenylyl cyclase activator
  forskolin, and a cyclic AMP analogue dibutyryl cAMP". No beta3-adrenoceptor in title, abstract or MeSH (MeSH has
  "Isoproterenol"). GtoPdb lists it (reference 1030) under ADRB3's Gs mechanism, so the citation comes from upstream.
- **LTB4R, PMID 9504401, 12 lines (359 ... 389 ...): confirmed "not about this receptor".** PubMed: Capra V et al.,
  "Pharmacological characterization of the cysteinyl-leukotriene antagonists CGP 45715A (iralukast) and CGP 57698 in
  human airways in vitro", Br J Pharmacol 1998;123(3):590-8. The abstract's receptor is "the CysLT receptor labelled
  by LTD4"; leukotriene B4 and BLT do not occur in title, abstract or MeSH. GtoPdb reference 19576 under target 267.
- **ADRB3, the title citation, lines 16 and 25 sampled: "unread" holds; note corrected (C3, section 3).**
- **P2RY6, line 434 sampled: confirmed.** The table cell is `nan`; the saved GtoPdb JSON for target 326 has
  `"refs": []` on the Gq/G11 primary mechanism.

The other items of the report's section 3 are papers that exist and are about the receptor but do not carry the row
(items 5 to 9). Those re-read here and confirmed, judging who the sentence is about:

- **LHCGR, 10493819, Gq/11 (4 lines):** the sentence is about the murine LH receptor in Sf9 cells: "coinfection with
  baculoviruses encoding alpha q or alpha 11 did not reproduce the PLC activation by the LH receptor. Thus, the
  murine LH receptor activates adenylyl cyclase via Gs and PLC via selective coupling to Gi2." An explicit negative.
- **HCRTR2, 11549701, Gq/11 (4 lines) and GNAO1 (line 244); 11600545, GNAO1 (line 245):** the sentences are about
  human adrenal membranes in which only "orexin type 2 receptor mRNA" was found ("None of the other CRH receptor
  variants or orexin type 1 receptor were detected"): "orexin A (100 nM) increased the labeling of G(s) and G(i),
  but not G(o) and G(q)" (fetal); "increased the labeling of G(s), G(q), and, to a lesser degree, G(i), but not
  G(o)" (adult). Explicit negatives (L6).
- **LTB4R, 9742207, GNAQ and GNA11 (lines 360, 402):** about the cloned LTB4 receptor in COS-7: cells "were unable to
  produce LTB4-induced inositol phosphates (IPs) in spite of the presence of endogenous Galphai, Galphaq and
  Galpha11 proteins"; title "... but not alphaq or alpha11 G-protein subunits".
- **LPAR6, 19386608, Gs (lines 339, 345):** about p2y5 in B103 cells; no cAMP rise without the Gs/13 chimera and
  "no p2y5-dependent activation of the zif268 or the CRE promoter". Full text, saved page.
- **CNR2, 7651369, Gs (lines 72, 86):** about human CB2 in CHO-K1: agonists "did not increase either cAMP
  production or Ca2+ mobilization".
- **Another family's reference** (ADORA2A 8995267; C5AR1 2123189; CNR2's Gi/o papers on Gs; CYSLTR2's two on Gi/o;
  PTGFR's two on Gs): each abstract reports only the other family, as the batch says.

## 3. Corrections (14 lines, all to notes)

- **C1. LPAR6, PMID 19386608 (Yanagida 2009), Gi/o, lines 330, 333, 336, 342, 348, 351, 354, 357.** The note says
  "A conjecture only; the paper measured no Gi/o coupling". The saved full text shows a measurement behind the
  conjecture, in the sentences the Gs quotation's ellipsis skips (Results, "Adenylyl Cyclase Activation by p2y5
  through a Gs/13 Chimeric Protein"): "However, when the cells transfected with Gs/13 were treated with PTX, LPA
  significantly increased the cAMP level in a dose-dependent manner (Fig. 5). In B103-vector cells, there was no
  significant change in cAMP levels even after the transfection of Gs/13 and treatment with PTX (Fig. 5)." The
  authors' reading (Discussion) is the line's quotation: "PTX-sensitive G proteins (possibly Gi/o family G proteins)
  might modulate the signaling of p2y5, although the precise mechanism is unclear". So the source supports: a
  p2y5-dependent pertussis toxin effect was measured (rat B103 cells, receptor and chimera both transfected); the
  authors do not claim Gi/o coupling. Corrected note: "the paper measured a p2y5-dependent pertussis toxin effect
  (cAMP rise through Gs/13 only after PTX; none in vector cells) and calls Gi/o involvement possible and the
  mechanism unclear". The verdict "does not support" stands on the authors' own words. For comparison, the batch
  counts pertussis toxin enhancing a cAMP response as family support on the GPR12 lines (Uhlenbrock 2002), where
  the authors assert the coupling. No row changes: all eight LPAR6 Gi/o rows are carried by Lee 2009 (19679818).
- **C2. LPAR6, PMID 18297070 (Pasternack 2008), lines 326, 332, 341, 350 sampled.** The note says "the saved page
  does not let me confirm reference 30 is this paper". It does: the reference list of the saved PMC2719412 page reads
  "30. Pasternack S. M., von Kügelgen I., Aboud K. A., Lee Y. A., Rüschendorf F., Voss K., Hillmer A. M., Molderings
  G. J., Franz T., Ramirez A., Nürnberg P., Nöthen M. M., Betz R. C. ( 2008) Nat. Genet. 40, 329– 334", which is PMID
  18297070 (PubMed: Nat Genet 2008;40(3):329-34). So Yanagida's two sentences - "Pasternack et al. (30) showed
  LPA-induced CRE-directed luciferase activation in Chinese hamster ovary cells expressing p2y5" and "Pasternack et
  al. (30) also showed a similar enhancing effect of PTX in reporter gene assays of p2y5" - are about this paper.
  They remain second-hand; "unread" holds. The same note is on the unsampled lines of this citation.
- **C3. ADRB3, the title citation, lines 16 and 25 sampled.** The verdict text says "a 1999 title only", and the
  note gives GtoPdb reference 1029 as "(Skeberdis VA, Jurevicius J, Fi..., 1999, pmid null)". The saved
  `batch8_pages/gtopdb_target_30_transduction.json` holds the rest: `"title": "Biophys J", "year": 1999, "volume":
  "76", "pages": "A343-A343", "authors": "Skeberdis VA, Jurevicius J, Fischmeister R"`. A single page numbered A343
  in Biophysical Journal volume 76 is, by its pagination, a meeting abstract (my reading; no quotation behind it,
  and the item itself was not seen). PubMed holds no 1999 record for Skeberdis (search "Skeberdis[Author] AND
  1999[pdat]": 0), as the batch says. The note's "the one PubMed record by these authors on the subject is PMID
  18704193" is short by one: PubMed also holds 24531741 (Treinys, Zablockaitė, Gendvilienė, Jurevičius, Skeberdis
  2014, J Membr Biol 247(4):309-18, human ventricle; two of the three authors). 18704193 (J Clin Invest
  2008;118(9):3219-27) shares all three authors and the subject, human atrial myocytes; neither is the cited item.
  "unread" holds. The same note is on the eight unsampled lines.

## 4. Lines that hold with a stated limit (50 lines)

- **L1. HCRTR2, 12702704 (Hoang 2003), Gq/11 family, lines 186, 250.** The HEK293A cells carried "either human
  orexin receptor type 1 (OX1R) or type 2 (OX2R)", and the biphasic response was "through both types of orexin
  receptors"; the pertussis toxin sentence that carries the line does not say which receptor the toxin test used,
  and "such as Gq/11" is the authors' inference from insensitivity. Full text not obtained here.
- **L2. CYSLTR2, 10851239, Gq/11 (4 lines); HCRTR2, 12606634, Gq/11 (4 lines).** "does not support" rests on the
  batch's convention that a calcium rise alone is not counted; both abstracts report calcium responses of the
  row's receptor and nothing against the family.
- **L3. LTB4R, 15363951 (Sabirsh 2004), Gq/11 (4 lines).** The abstract says more than a calcium rise: "BLT1
  receptor activation resulted in IP3 mediated calcium release from intracellular stores". It reports no inositol
  phosphate measurement, toxin or G protein, so the line holds under the convention; the attribution to IP3 is the
  authors'.
- **L4. LTB4R, 9742207, Gi/o family, lines 390, 414 sampled.** The quotation on the line holds no alpha i result;
  the support is the title alone, as the note says.
- **L5. LHCGR, 8702611 (Gilchrist 1996), lines 298, 306.** The quoted sentence ("coupled, presumably via Gs and
  Gq") is the abstract's introductory statement about the receptor, not a finding; the paper's data are cAMP and
  inositol phosphate induction by the rat receptor. The note says "effector only".
- **L6. HCRTR2, 11549701 (10 lines: 188, 196, 204, 252, 244, 260, 268, 276, 284, 292).** The labelling is in native
  adrenal membranes after orexin A; that it is OX2R rests on OX1R not being detected. The G(q) negative is applied
  to GNA11, GNA14 and GNA15 as well; the abstract does not say which alpha subunits the label resolves.
- **L7. TACR2, 8903968 (Stratowa 1995), 6 lines.** "does not support" rests on the convention that a reporter alone
  is not counted; the abstract's "receptors coupled to the IP3/DAG signal transduction pathway" is its premise.
- **L8. CNR2 Gi/o primary, 8819477 and 12084572 (16 lines).** Abstract-only failures on the receptor's primary
  family: guanine nucleotide sensitivity of binding, and MAP kinase activation with no toxin named.

## 5. Statements of the report to qualify

- R1. Section 4, LPAR6: "Yanagida offers only 'possibly Gi/o'" - with a measured pertussis toxin effect behind it
  (C1).
- R2. Section 3 item 2 and section 6 ("The 1999 Skeberdis item, if a copy exists"): GtoPdb gives its place,
  Biophys J 76:A343 (C3).
- R3. Section 4, LPAR6, "Pasternack 2008 is unread": true, and what Yanagida 2009 reports of it (a CRE reporter
  response in CHO cells; a pertussis toxin enhancement) can now be tied to this PMID (C2). Both bear on the pending
  LPAR6 Gs rows and are second-hand.

## 6. Units checked

| Unit | csv lines | Receptor | Citation | Family, role | Batch verdict | Quotation found in | Result |
|---|---|---|---|---|---|---|---|
| 1 | 2,3,4,6 | ADORA2A | 8995267 | Gq/11, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 2 | 8,11,14,20,26,29,32,35 | ADRB3 | 14551227 | Gi/o, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 3 | 9,12,15,21,27,30,33,36 | ADRB3 | 9717730 | Gi/o, secondary | not about this receptor | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 4 | 16 | ADRB3 | title (Skeberdis 1999) | Gi/o, secondary | unread | no quotation; table cell and saved GtoPdb JSON | corrected, note only (C3); verdict stands |
| 5 | 18,24 | ADRB3 | 9717730 | Gs, primary | not about this receptor | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 6 | 25 | ADRB3 | title (Skeberdis 1999) | Gs, primary | unread | no quotation; table cell and saved GtoPdb JSON | corrected, note only (C3); verdict stands |
| 7 | 38,39,40,45 | C5AR1 | 2123189 | Gq/11, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 8 | 41,47 | C5AR1 | 2123189 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 9 | 52,59,66,80,94,101,108,115 | CNR2 | 8819477 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L8) |
| 10 | 53,60,67 | CNR2 | 8647116 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 11 | 56,63,70,84,98,105,112,119 | CNR2 | 12084572 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L8) |
| 12 | 71,85 | CNR2 | 7565624 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 13 | 72,86 | CNR2 | 7651369 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 14 | 73,87 | CNR2 | 8819477 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 15 | 74,88 | CNR2 | 8647116 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 16 | 75,89 | CNR2 | 8679694 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 17 | 77,91 | CNR2 | 12084572 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 18 | 79 | CNR2 | 7651369 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 19 | 92,99,106,113 | CNR2 | 7565624 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 20 | 120 | CYSLTR2 | 21753081 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 21 | 121,123,125,135 | CYSLTR2 | 10851239 | Gq/11, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L2) |
| 22 | 126,128,130,132,136,138,140,142 | CYSLTR2 | 21753081 | Gi/o, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 23 | 127,129,131,133,137,139,141,143 | CYSLTR2 | 10851239 | Gi/o, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 24 | 145 | GPR12 | 17078925 | Gi/o, primary | unread | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 25 | 146,150,154,162,170,174,178,182 | GPR12 | 17284443 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 26 | 152,172 | GPR12 | 12574419 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 27 | 156,164 | GPR12 | 12574419 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 28 | 159 | GPR12 | 12220620 | Gs, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 29 | 166 | GPR12 | 17284443 | Gs, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 30 | 179 | GPR12 | 12220620 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 31 | 184,192,200,248 | HCRTR2 | 12606634 | Gq/11, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L2) |
| 32 | 186,250 | HCRTR2 | 12702704 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed (L1) |
| 33 | 188,196,204,252 | HCRTR2 | 11549701 | Gq/11, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L6) |
| 34 | 193 | HCRTR2 | 21378163 | Gq/11, primary | family | saved PMC page, Results | confirmed |
| 35 | 199 | HCRTR2 | 18599270 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 36 | 206 | HCRTR2 | 9491897 | Gq/11, primary | unread | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 37 | 208,216,224,240,264,272,280,288 | HCRTR2 | 12606634 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 38 | 209,217,225,241,265,273,281,289 | HCRTR2 | 21378163 | Gi/o, primary | does not support | saved PMC page, Results | confirmed |
| 39 | 211,219,227,243,267,275,283,291 | HCRTR2 | 12208495 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 40 | 214,222,230 | HCRTR2 | 9491897 | Gi/o, primary | unread | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 41 | 232,256 | HCRTR2 | 12606634 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 42 | 233,257 | HCRTR2 | 21378163 | Gs, primary | does not support | saved PMC page, Results | confirmed |
| 43 | 234,258 | HCRTR2 | 12702704 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 44 | 235,259 | HCRTR2 | 12208495 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 45 | 239 | HCRTR2 | 18599270 | Gs, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 46 | 244 | HCRTR2 | 11549701 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L6) |
| 47 | 245 | HCRTR2 | 11600545 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 48 | 260 | HCRTR2 | 11549701 | Gs, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed (L6) |
| 49 | 268,276,284,292 | HCRTR2 | 11549701 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed (L6) |
| 50 | 297,299,301,305 | LHCGR | 10493819 | Gq/11, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 51 | 298 | LHCGR | 8702611 | Gq/11, secondary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed (L5) |
| 52 | 306 | LHCGR | 8702611 | Gs, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed (L5) |
| 53 | 311 | LPAR2 | 11040035 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 54 | 316,321 | LPAR2 | 11040035 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 55 | 326 | LPAR6 | 18297070 | G12/13, primary | unread | PubMed abstract (connector) and Europe PMC abstract | corrected, note only (C2); verdict stands |
| 56 | 330,333,336,342,348,351,354,357 | LPAR6 | 19386608 | Gi/o, primary | does not support | saved PMC page, Discussion | corrected, note only (C1); verdict stands |
| 57 | 332,341,350 | LPAR6 | 18297070 | Gi/o, primary | unread | PubMed abstract (connector) and Europe PMC abstract | corrected, note only (C2); verdict stands |
| 58 | 337,343 | LPAR6 | 19679818 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 59 | 339,345 | LPAR6 | 19386608 | Gs, primary | does not support | saved PMC page, Results (two places) | confirmed |
| 60 | 358 | LTB4R | 12615958 | Gq/11, primary | unread | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 61 | 359,365,371,401 | LTB4R | 9504401 | Gq/11, primary | not about this receptor | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 62 | 360,402 | LTB4R | 9742207 | Gq/11, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 63 | 362,368,374,404 | LTB4R | 15363951 | Gq/11, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L3) |
| 64 | 367 | LTB4R | 10601267 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 65 | 375 | LTB4R | 9177352 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 66 | 377,383,389,395,407,413,419,425 | LTB4R | 9504401 | Gi/o, primary | not about this receptor | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 67 | 380,386,392,398,410,416,422,428 | LTB4R | 15363951 | Gi/o, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 68 | 382,406 | LTB4R | 12615958 | Gi/o, primary | unread | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 69 | 390,414 | LTB4R | 9742207 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed (L4) |
| 70 | 397,421 | LTB4R | 10601267 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 71 | 429 | LTB4R | 9177352 | Gi/o, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 72 | 434 | P2RY6 | nan | Gq/11, primary | unread | no quotation; table cell and saved GtoPdb JSON | confirmed |
| 73 | 439 | PTGFR | 8179609 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 74 | 442,446 | PTGFR | 9462300 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 75 | 443,447 | PTGFR | 8179609 | Gs, secondary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 76 | 448 | TACR2 | 11459843 | Gq/11, primary | family | Consensus re-read, Results | confirmed |
| 77 | 450,453,456,462 | TACR2 | 8903968 | Gq/11, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L7) |
| 78 | 455 | TACR2 | 9826060 | Gq/11, primary | family | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 79 | 458,464 | TACR2 | 9826060 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed |
| 80 | 459,465 | TACR2 | 8903968 | Gs, primary | does not support | PubMed abstract (connector) and Europe PMC abstract | confirmed (L7) |

Citations: Europe PMC and PubMed agree on author, title, journal, year, volume and pages for all 41 PMIDs
(`batch8_check_work/epmc_records.txt`).

## 7. Sources

According to PubMed (records read 27 November 2026 through the PubMed connector). DOIs:
8995267 [10.1074/jbc.272.1.337](https://doi.org/10.1074/jbc.272.1.337);
14551227 [10.1210/en.2003-0857](https://doi.org/10.1210/en.2003-0857);
9717730, 2123189, 7565624, 7651369, 8819477 (no DOI in the PubMed record);
8647116 [10.1111/j.1432-1033.1996.0704p.x](https://doi.org/10.1111/j.1432-1033.1996.0704p.x);
8679694 [10.1016/0167-4781(96)00047-4](https://doi.org/10.1016/0167-4781(96)00047-4);
12037135 [10.1124/pr.54.2.161](https://doi.org/10.1124/pr.54.2.161);
12084572 [10.1016/s0167-4781(02)00341-x](https://doi.org/10.1016/s0167-4781(02)00341-x);
21753081 [10.1096/fj.10-177030](https://doi.org/10.1096/fj.10-177030);
10851239 [10.1074/jbc.M003490200](https://doi.org/10.1074/jbc.M003490200);
12574419 [10.1523/JNEUROSCI.23-03-00907.2003](https://doi.org/10.1523/JNEUROSCI.23-03-00907.2003);
17078925 [10.1016/j.bbamem.2006.09.026](https://doi.org/10.1016/j.bbamem.2006.09.026);
17284443 [10.1074/jbc.M700911200](https://doi.org/10.1074/jbc.M700911200);
12220620 [10.1016/s0898-6568(02)00041-4](https://doi.org/10.1016/s0898-6568(02)00041-4);
12606634 [10.1124/jpet.102.048025](https://doi.org/10.1124/jpet.102.048025);
21378163 [10.1074/jbc.M111.223537](https://doi.org/10.1074/jbc.M111.223537);
12702704 [10.1152/jn.00001.2003](https://doi.org/10.1152/jn.00001.2003);
12208495 [10.1016/s0014-5793(02)03101-0](https://doi.org/10.1016/s0014-5793(02)03101-0);
11549701 [10.1210/jcem.86.9.7849](https://doi.org/10.1210/jcem.86.9.7849);
11600545 [10.1210/jcem.86.10.7921](https://doi.org/10.1210/jcem.86.10.7921);
9491897 [10.1016/s0092-8674(00)80949-6](https://doi.org/10.1016/s0092-8674(00)80949-6);
18599270 [10.1016/j.cellsig.2008.05.010](https://doi.org/10.1016/j.cellsig.2008.05.010);
8702611 [10.1074/jbc.271.32.19283](https://doi.org/10.1074/jbc.271.32.19283);
10493819 [10.1021/bi990755m](https://doi.org/10.1021/bi990755m);
11040035 [10.1124/mol.58.5.895](https://doi.org/10.1124/mol.58.5.895);
19679818 [10.1152/ajpgi.00191.2009](https://doi.org/10.1152/ajpgi.00191.2009);
18297070 [10.1038/ng.84](https://doi.org/10.1038/ng.84);
19386608 [10.1074/jbc.M808506200](https://doi.org/10.1074/jbc.M808506200);
12615958 [10.1124/pr.55.1.8](https://doi.org/10.1124/pr.55.1.8);
9504401 [10.1038/sj.bjp.0701636](https://doi.org/10.1038/sj.bjp.0701636);
9742207 [10.1042/bj3350015](https://doi.org/10.1042/bj3350015);
10601267 [10.1074/jbc.274.52.37087](https://doi.org/10.1074/jbc.274.52.37087);
15363951 [10.1016/j.ejphar.2004.07.060](https://doi.org/10.1016/j.ejphar.2004.07.060);
9177352 [10.1038/42506](https://doi.org/10.1038/42506);
9462300 [10.1530/jrf.0.1110309](https://doi.org/10.1530/jrf.0.1110309);
8179609 [10.1006/bbrc.1994.1515](https://doi.org/10.1006/bbrc.1994.1515);
11459843 [10.1074/jbc.M104363200](https://doi.org/10.1074/jbc.M104363200);
9826060 [10.1007/pl00005270](https://doi.org/10.1007/pl00005270);
8903968 [10.3109/10799899509045244](https://doi.org/10.3109/10799899509045244);
and, for C3, 18704193 [10.1172/JCI32519](https://doi.org/10.1172/JCI32519) and
24531741 [10.1007/s00232-014-9635-2](https://doi.org/10.1007/s00232-014-9635-2).

Not peer-reviewed sources: none cited. Owed: the full texts the batch lists, plus Hoang 2003 for L1. No measurement
on graph v5 is owed.
