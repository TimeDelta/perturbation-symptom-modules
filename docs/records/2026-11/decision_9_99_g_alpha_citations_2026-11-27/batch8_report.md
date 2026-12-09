# Decision 9.99 pass, batch 8: ADORA2A, ADRB3, C5AR1, CNR2, CYSLTR2, GPR12, HCRTR2, LHCGR, LPAR2, LPAR6, LTB4R, P2RY6, PTGFR, TACR2

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch8_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch8_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 222, corrected 14, not found 0; the corrections are in the check and are not applied
> here or in `batch8.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch8.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

27 November 2026. Research pass on Fable 5.2 (claude-fable-5-2). Nothing in the repository was edited and no row was
removed. The table read is the committed `configs/admitted_receptor_g_alpha_coupling.csv` in the checkout on this date.
No graph measurement was taken or needed; none is owed on v5 by this batch.

Files: `batch8.csv` (464 lines, one per table row and citation), `batch8_scripts/build_batch8_csv.py` (every verdict
and quotation), `batch8_report.progress.md` (step log), `batch8_pages/` (saved pages, GtoPdb JSON, attempt logs).

## 1. What was read, and how far

- 136 table rows, 44 receptor-citation pairs: 42 PMIDs, one citation that is a title with no identifier (ADRB3), and
  P2RY6's six rows, whose citation cell holds the string `nan`.
- Abstracts: all 42 PMIDs, through the PubMed connector (according to PubMed; DOIs are in section 7).
- Full text: 3 of 42. Yanagida 2009 (19386608) and Dalrymple 2011 (21378163) from their PMC pages, by sentence search;
  Palanche 2001 (11459843) through the Consensus connector, first 39,928 of 53,406 characters read whole (1 credit).
  The other 39 are held by abstract only, so **every "does not support" on them is a reading of the abstract**.
- Second source: GtoPdb's REST API answered HTTP 200 with the environment's key for all 14 transduction entries (saved
  as JSON, digest in `batch8_pages/gtopdb_summary.txt`). What each cites is in section 5.
- Refusals, respected and not worked around: PMC pages for PMC6741930 (Ignatov 2003), PMC2763810 (Lee 2009),
  PMC1565194 (Capra 1998) and PMC1219746 (Gaudreau 1998) answered with a check that the visitor is human; HTTP 403
  from jneurosci.org (Ignatov), and by DOI for Ishii 2000, Gaudreau 1998 and Lee 2009. Consensus blocked Ishii 2000
  and Howlett 2002 (not open access). The PubMed connector returned no full text for PMC2719412.
- **A reader behaviour to know about**: for four Elsevier-hosted DOIs (Heise 2000, Howlett 2002, Large 1998, Sakurai
  1998) `read_public_page.py` reported `read: true`, but each saved page is a 2.6-3.0 kB "Redirecting ... Auto Article
  Locator" stub with no article text. They are not read and stay abstract-only.
- No text addressed to an AI assistant was met on any page. No preprint is cited.

Convention, the same as batches 4 and 6: where a paper shows the family's canonical effector response (cyclase
inhibition or stimulation, inositol phosphates) and neither names nor tests a G protein, the line reads "supports the
family but not the gene" and its note says "effector only". A calcium rise or a reporter alone is not counted unless
the paper itself attributes it to the family with a toxin control. Whether effector-only evidence meets row 9.99's
standard is not decided here.

## 2. Counts

| verdict | lines |
| --- | --- |
| supports | 3 |
| supports the family but not the gene | 205 |
| does not support | 158 |
| not about this receptor | 22 |
| unread | 76 |

By table row (136): 98 have at least one supporting citation; **18 have every citation failing**; 20 are pending on an
unread citation (6 of them P2RY6's rows, which carry no citation at all). The three gene-level "supports" are LPAR6
GNA13 (Yanagida 2009), LTB4R GNA15 (Gaudreau 1998, under co-transfection) and PTGFR GNAQ (Ito 1994, antibody).

## 3. Broken references

1. **P2RY6, all 6 rows: no citation.** The cell holds `nan`, a missing value written out as text. GtoPdb's Gq/11
   primary mechanism for target 326 lists no reference either; its G12/13 secondary mechanism cites 19008857 (Nishida
   2008, native mouse cardiomyocytes, abstract supports G alpha 12/13 at family level) and 19011163 (Wong 2009, whose
   abstract has nothing on G12/13).
2. **ADRB3, all 10 rows: the third citation is a title, not an identifier** - "b3-adrenergic regulation of cardiac
   L-type Ca2+ current in human atrial myocytes." It is GtoPdb reference 1029 (Skeberdis, Jurevicius, Fi..., 1999, pmid
   null). PubMed holds no record of it; the only PubMed record by these authors on the subject is PMID 18704193
   (2008), a different paper. Unread.
3. **ADRB3, PMID 9717730 (Large 1998), all 10 rows: not about the beta3-adrenoceptor.** It is a study of
   hormone-sensitive lipase expression in human fat cells; neither abstract nor MeSH names the receptor.
4. **LTB4R, PMID 9504401 (Capra 1998), all 12 rows: a paper about another receptor.** Cysteinyl-leukotriene
   antagonists and [3H]-LTD4 binding in human airways; leukotriene B4 and BLT1 do not occur in the abstract. GtoPdb
   itself lists it (reference 19576) under BLT1's transduction, so the error is upstream.
5. **LTB4R, PMID 9742207 (Gaudreau 1998), on the GNAQ and GNA11 rows: the title states the negative** - "Signalling
   through the leukotriene B4 receptor involves both alphai and alpha16, but not alphaq or alpha11 G-protein
   subunits." It supports GNA15 (alpha 16), with the G alpha co-transfected.
6. **LPAR6, PMID 19386608 (Yanagida 2009), on the two Gs rows: the "Gs" is a chimera reading out G13** (full text).
   "we applied Gs/13, a chimeric alpha subunit of Gs and G13 proteins that enables G13-coupling GPCRs to activate
   adenylyl cyclases (19). 1-Oleoyl-LPA again failed to induce any significant change in the intercellular cAMP level
   in B103-p2y5 cells with or without transfection of a Gs/13 expression vector" and "Reporter gene assays detected no
   p2y5-dependent activation of the zif268 or the CRE promoter (data not shown)." A keyword sweep for "Gs" or "cAMP
   accumulation" misattributes the abstract. GtoPdb's Gs comment has the same shape ("Increased intracellular calcium
   using a promiscuous Gs protein ... and reduced forskolin-stimulated cAMP").
7. **LHCGR, PMID 10493819 (Kuehn & Gudermann 1999), on the four Gq/11 rows: the paper argues against them.**
   "coinfection with baculoviruses encoding alpha q or alpha 11 did not reproduce the PLC activation by the LH
   receptor. Thus, the murine LH receptor activates adenylyl cyclase via Gs and PLC via selective coupling to Gi2."
   GtoPdb nevertheless lists it under the Gq/11 secondary mechanism. It supports Gi2, **a family for which the table
   holds no LHCGR row** (the shape MAS1's Gs showed).
8. **HCRTR2, PMIDs 11549701 and 11600545, on the GNAO1 row: each states the negative for G(o)** ("but not G(o)"), and
   11549701 also for G(q) in fetal adrenal ("increased the labeling of G(s) and G(i), but not G(o) and G(q)").
9. **A citation that is another family's reference**, copied across the receptor's rows (GtoPdb's own reference for
   the second family is absent from the table in each case):
   - ADORA2A Gq/11 rows carry 8995267 (Olah 1997), GtoPdb's Gs reference; GtoPdb's Gq/11 reference is 15306230.
   - ADRB3 Gi/o rows carry GtoPdb's Gs list; none of GtoPdb's seven Gi/o references is in the table.
   - C5AR1 Gq/11 rows carry 2123189 (Siciliano 1990, "Interaction between the C5a receptor and Gi"); GtoPdb's Gq/11
     reference is 7870028 (G alpha 16).
   - CNR2 Gs rows carry the seven Gi/o papers; GtoPdb's Gs references are 9751186 (not in the table) and 12037135.
   - CYSLTR2 Gi/o rows carry the two Gq/11 papers; GtoPdb's Gi/o reference is 13679572.
   - LHCGR Gq/11 rows lack GtoPdb's 15919743 (Donadeu & Ascoli 2005).
   - PTGFR Gs rows carry the two Gq/11 papers; GtoPdb gives the Gs mechanism no reference at all.
10. **HCRTR2, the 10 Gi/o and Gs rows are "primary" in the table, but GtoPdb's entry today names only the Gq/G11
    family as transducer**; Gi and Gs appear only in its comment.

## 4. Per receptor

Rows are counted as G alpha genes. "Fails" lists are the rows decision 9.99's removal rule applies to; nothing was
removed. System, species and density for each line are in `batch8.csv`.

**ADORA2A** (1 PMID). Supported: Gs x2 (family; Olah 1997, CHO, chimeric receptors, receptor species not in the
abstract; nothing on GNAL). **Every citation fails: Gq/11 secondary x4** (abstract-level). Second question: no paper on
the row reports the coupling, so system, species and density are not stated.

**ADRB3** (2 PMIDs and a title). Supported: Gs x2 (Chernogubova 2004, native mouse brown adipocytes, effector plus
cholera toxin). Gi/o secondary x8: both read citations fail (one has no Gi, one is not about the receptor) and the
third is the unidentifiable title, which GtoPdb lists under Gs only. Counted as pending on unread, not as failing.

**C5AR1** (1 PMID). Supported: Gi/o x8 (family; Siciliano 1990, native human neutrophil membranes, pertussis toxin).
**Every citation fails: Gq/11 secondary x4.**

**CNR2** (7 PMIDs). Supported: Gi/o x8 (Felder, Slipetz, Bouaboula with pertussis toxin; Shire effector only;
heterologous CHO, Bouaboula also HL60; Slipetz gives 24.1 pmol/mg in COS-M6). Gs secondary x2: six citations fail on
their abstracts - Slipetz argues against ("did not increase either cAMP production or Ca2+ mobilization") - and the
seventh, Howlett 2002, is a review whose abstract names no family and whose full text was not obtained. Pending.

**CYSLTR2** (2 PMIDs). Supported: Gq/11 x4 (Carnini 2011, native HUVEC, "coupled to a pertussis toxin-insensitive
G(q) protein"; Heise 2000 is calcium only and not counted). **Every citation fails: Gi/o secondary x8**; Carnini's
toxin result argues against Gi/o for the HUVEC calcium response.

**GPR12** (4 PMIDs). Supported: Gs x2 (Tanaka 2007; Uhlenbrock 2002) and Gi/o x8 (Ignatov 2003; Uhlenbrock 2002). All
of it is heterologous or overexpressed (CHO, frog oocytes, HEK293, receptor overexpressed in rat neurons), constitutive
for Gs, and Uhlenbrock's Gi evidence includes G alpha i overexpression. The review 17078925 is unread on both.

**HCRTR2** (8 PMIDs). Supported: Gq/11 x4, Gi/o x8, Gs x2. Native human evidence exists for all three: adrenal
membrane photoaffinity labelling (Karteris 2001 fetal: Gs and Gi, not Go, not Gq; Randeva 2001 adult: Gs, Gq, less
Gi, not Go). Heterologous: Tang 2008 (HEK-293, dominant negatives, all three), Hoang 2003 (HEK293A, toxin, Gi/o and
Gq/11), Holmqvist 2002 and Dalrymple 2011 (inositol phosphates only). GNAO1 has family-level support only from the
heterologous papers; both native papers report no G(o) labelling. Ammoun 2003 fails all rows; Sakurai 1998 is unread.

**LHCGR** (2 PMIDs). Supported: Gs x2 (both). Gq/11 secondary x4 rest on Gilchrist 1996 alone, effector only and in
its own words "presumably via Gs and Gq" (rat receptor in a cell line, density not stated); Kuehn 1999 (mouse receptor
in Sf9, 0.8 pmol/mg) fails them and argues against GNAQ and GNA11.

**LPAR2** (1 PMID). Supported: Gi/o x8 and Gq/11 x4, effector only (Ishii 2000, mouse receptor in rat B103 cells).
G12/13 x2 pending: the abstract reports cell rounding but names neither Rho nor G12/13, and the full text was refused.

**LPAR6** (3 PMIDs). Supported: G12/13 x2 (Yanagida 2009, GNA13 gene-resolved, human receptor in rat cells plus HUVEC
knockdown; Lee 2009) and Gi/o x8 (Lee 2009 only, pertussis toxin, CHO and hBRIE cells; Yanagida offers only "possibly
Gi/o"). Gs x2: Lee and Yanagida fail (item 6 above); Pasternack 2008 is unread. Pending.

**LTB4R** (6 PMIDs). Supported: Gi/o x8 (Yokomizo 1997, Haribabu 1999, Gaudreau 1998; all heterologous: CHO, RBL-2H3,
COS-7) and Gq/11 x4 at family level by effector-only evidence (Yokomizo, Haribabu), with GNA15 gene-resolved under
co-transfection. GNAQ and GNA11 are family-supported only by those effector-only papers, against Gaudreau's stated
negative. Capra 1998 is not about the receptor; Sabirsh 2004 fails; the review 12615958 is unread.

**P2RY6** (no citation). Six rows with nothing to read (item 1).

**PTGFR** (2 PMIDs). Supported: Gq/11 x4 (Carrasco 1997, native human granulosa-lutein cells, toxin-resistant; Ito
1994, CHO, Gq alpha antibody, GNAQ gene-resolved as far as the antibody goes). **Every citation fails: Gs secondary
x2**; GtoPdb gives that mechanism no reference.

**TACR2** (3 PMIDs). Supported: Gq/11 x4 (Catalioto 1998, toxin-insensitive IP3, CHO; Palanche 2001, IP3) and Gs x2 by
Palanche 2001 alone, effector only (calcium-independent cAMP accumulation in HEK 293 cells expressing an EGFP-tagged
receptor; no G protein named or tested; density not stated in the part read). Stratowa 1995 (a reporter) fails both.

## 5. GtoPdb transduction entries (REST API, 27 November 2026)

| target | primary | secondary | references not in the table |
| --- | --- | --- | --- |
| 19 ADORA2A | Gs: 8995267 | Gq/11: 15306230 | 15306230; comment's Golf reference id 735 |
| 30 ADRB3 | Gs: 14551227, 22654837, 9717730, 10433503, Skeberdis 1999 | Gi/o: 22654837, 22674024, 23388888, 14711933, 10433503, 10498836, 10974023 | all seven Gi/o; 22654837, 10433503 |
| 32 C5AR1 | "Gi/Go family, G protein (identity unknown)": 2123189 | Gq/11: 7870028 | 7870028 |
| 57 CNR2 | Gi/o: the table's seven | Gs: 9751186, 12037135 | 9751186 |
| 270 CYSLTR2 | Gq/11: 21753081, 10851239 | Gi/o ("p38 activation"): 13679572 | 13679572 |
| 86 GPR12 | "Gs family, Gi/Go family": the table's four | none | none |
| 322 HCRTR2 | Gq/11 only: the table's eight and five more | none | 27237973, 26582739, 27909990, 23902572, 23848055 |
| 254 LHCGR | Gs: 8702611, 10493819 | Gq/11: 15919743, 10493819 | 15919743 |
| 273 LPAR2 | Gi/o, Gq/11, G12/13: 11040035 | the same three families, no reference | none |
| 163 LPAR6 | Gs, Gi/o, G12/13: the table's three | none | none |
| 267 LTB4R | Gi/o, Gq/11: the table's six | none | none |
| 326 P2RY6 | Gq/11: no reference | G12/13: 19008857, 19011163 | both |
| 344 PTGFR | Gq/11: 9462300, 8179609 | Gs: no reference | none |
| 361 TACR2 | "Gs family, Gq/G11 family": the table's three | none | none |

The references not in the table were not read, except the abstracts of P2RY6's two.

## 6. Owed

- Full texts that would settle a pending or abstract-only row: Howlett 2002 (CNR2 Gs), Ishii 2000 (LPAR2 G12/13),
  Pasternack 2008 (LPAR6 Gs), Sakurai 1998 and the reviews 17078925 and 12615958, Heise 2000 (CYSLTR2), the last third
  of Palanche 2001; and Ignatov 2003, Lee 2009, Gaudreau 1998 and Capra 1998, whose PMC pages asked for a human.
- The 1999 Skeberdis item, if a copy exists.
- GtoPdb's references for the second families, none of which was read here beyond P2RY6's two abstracts.
- No measurement on graph v5 is owed by this batch.

## 7. Sources

According to PubMed (abstracts read 27 November 2026 through the PubMed connector). DOIs: 8995267
[10.1074/jbc.272.1.337](https://doi.org/10.1074/jbc.272.1.337); 14551227 [10.1210/en.2003-0857](https://doi.org/10.1210/en.2003-0857);
9717730 (no DOI in PubMed; pii S0022-2275(20)32199-4); 2123189 (no DOI); 7565624, 7651369, 8819477 (no DOI); 8647116
[10.1111/j.1432-1033.1996.0704p.x](https://doi.org/10.1111/j.1432-1033.1996.0704p.x); 8679694
[10.1016/0167-4781(96)00047-4](https://doi.org/10.1016/0167-4781(96)00047-4); 12037135
[10.1124/pr.54.2.161](https://doi.org/10.1124/pr.54.2.161); 12084572
[10.1016/s0167-4781(02)00341-x](https://doi.org/10.1016/s0167-4781(02)00341-x); 21753081
[10.1096/fj.10-177030](https://doi.org/10.1096/fj.10-177030); 10851239
[10.1074/jbc.M003490200](https://doi.org/10.1074/jbc.M003490200); 12574419
[10.1523/JNEUROSCI.23-03-00907.2003](https://doi.org/10.1523/JNEUROSCI.23-03-00907.2003); 17078925
[10.1016/j.bbamem.2006.09.026](https://doi.org/10.1016/j.bbamem.2006.09.026); 17284443
[10.1074/jbc.M700911200](https://doi.org/10.1074/jbc.M700911200); 12220620
[10.1016/s0898-6568(02)00041-4](https://doi.org/10.1016/s0898-6568(02)00041-4); 12606634
[10.1124/jpet.102.048025](https://doi.org/10.1124/jpet.102.048025); 21378163
[10.1074/jbc.M111.223537](https://doi.org/10.1074/jbc.M111.223537); 12702704
[10.1152/jn.00001.2003](https://doi.org/10.1152/jn.00001.2003); 12208495
[10.1016/s0014-5793(02)03101-0](https://doi.org/10.1016/s0014-5793(02)03101-0); 11549701
[10.1210/jcem.86.9.7849](https://doi.org/10.1210/jcem.86.9.7849); 11600545
[10.1210/jcem.86.10.7921](https://doi.org/10.1210/jcem.86.10.7921); 9491897
[10.1016/s0092-8674(00)80949-6](https://doi.org/10.1016/s0092-8674(00)80949-6); 18599270
[10.1016/j.cellsig.2008.05.010](https://doi.org/10.1016/j.cellsig.2008.05.010); 8702611
[10.1074/jbc.271.32.19283](https://doi.org/10.1074/jbc.271.32.19283); 10493819
[10.1021/bi990755m](https://doi.org/10.1021/bi990755m); 11040035
[10.1124/mol.58.5.895](https://doi.org/10.1124/mol.58.5.895); 19679818
[10.1152/ajpgi.00191.2009](https://doi.org/10.1152/ajpgi.00191.2009); 18297070
[10.1038/ng.84](https://doi.org/10.1038/ng.84); 19386608
[10.1074/jbc.M808506200](https://doi.org/10.1074/jbc.M808506200); 12615958
[10.1124/pr.55.1.8](https://doi.org/10.1124/pr.55.1.8); 9504401
[10.1038/sj.bjp.0701636](https://doi.org/10.1038/sj.bjp.0701636); 9742207
[10.1042/bj3350015](https://doi.org/10.1042/bj3350015); 10601267
[10.1074/jbc.274.52.37087](https://doi.org/10.1074/jbc.274.52.37087); 15363951
[10.1016/j.ejphar.2004.07.060](https://doi.org/10.1016/j.ejphar.2004.07.060); 9177352
[10.1038/42506](https://doi.org/10.1038/42506); 9462300
[10.1530/jrf.0.1110309](https://doi.org/10.1530/jrf.0.1110309); 8179609
[10.1006/bbrc.1994.1515](https://doi.org/10.1006/bbrc.1994.1515); 11459843
[10.1074/jbc.M104363200](https://doi.org/10.1074/jbc.M104363200); 9826060
[10.1007/pl00005270](https://doi.org/10.1007/pl00005270); 8903968
[10.3109/10799899509045244](https://doi.org/10.3109/10799899509045244); GtoPdb's 19008857
[10.1038/emboj.2008.237](https://doi.org/10.1038/emboj.2008.237) and 19011163
[10.1165/rcmb.2008-0020OC](https://doi.org/10.1165/rcmb.2008-0020OC).
