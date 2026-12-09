# Decision 9.99 pass, batch 1: ADCYAP1R1, ADRA2C, CALCR, FSHR, GPR18, GPR68, HCRTR1, LPAR3, LTB4R2, MTNR1A, NPY2R, PTGER1, S1PR2

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch1_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch1_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 312, corrected 36, not found 0; the corrections are in the check and are not applied
> here or in `batch1.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch1.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

Fable pass of 27 November 2026 (model claude-fable-5-2). Nothing in the repository was edited and no row was removed.
Table: `batch1.csv` (534 lines, one per coupling row and citation; written by `make_csv.py` beside it). Progress log:
`batch1_report.progress.md`. Saved pages: `batch1_pages/`. Abstracts were read through the PubMed connector
(According to PubMed; DOIs are in section 5).

## 1. What was read, and how the verdicts are used

- The table read is `configs/admitted_receptor_g_alpha_coupling.csv` as committed in the checkout on 27 November 2026:
  142 coupling rows for these 13 receptors, 45 distinct PMIDs and one HCRTR1 list item that is a title, not a PMID.
- **Held**: 9 papers in full text (8663363, 25815174, 22666216, 10934230, 17283075, 14691055, 17050705, 10498827,
  20002100), 36 by abstract only, 1 not at all (the title item). No measurement on any graph was taken or is needed
  by these questions; nothing is owed on v5.
- **Verdict convention** (stated because the five verdicts leave room): "supports" = the paper gives evidence for the
  family in this receptor and either names this gene or resolves no gene; "supports the family but not the gene" =
  the paper names other genes of the family (Gi2, Gq, Gαs, G13), or its evidence is pertussis-toxin sensitivity and
  the row is GNAZ, which that toxin cannot show (quotation from Yokomizo et al. 2000 in the csv). A phospholipase C
  or calcium response with no transducer test is given "does not support" and its note starts `EFFECTOR-ONLY`,
  following 9.79's reading that such a response shows the arm and not which G protein carries it; 56 lines are of
  this kind and are listed apart below so the owner can treat them differently. A cAMP rise (Gs) or cAMP inhibition
  (Gi/o) with no toxin test is given "supports" with "Effector level" in the note. **These two choices are this
  pass's, not a ruling.**
- **Claims without a quotation behind them**: whether YM-254890 and UBO-QIC act on G15 (flagged in the csv notes, not
  read); that the rat/sheep/mouse species given from MeSH terms are the receptor's species where the abstract does
  not say so (marked "per MeSH").
- **Counts over the 534 lines**: does not support 278 (56 of them effector-only); supports 136; unread 70; supports
  the family but not the gene 26; not about this receptor 24.
- **Counts over the 142 coupling rows**: 82 have at least one "supports"; 10 have family-level support only; 26 have
  every citation failing; 24 have no supporting citation among those read and at least one unread.

## 2. Per receptor

### ADCYAP1R1 (Gs primary, Gq/11 primary)
- **Every citation fails: the 4 Gq/11 rows** (GNAQ, GNA11, GNA14, GNA15), both citations effector-only. 7796937 (CHO,
  abstract): IP3 and calcium at 100-fold more peptide than cAMP, no G protein identified. 8663363 (human receptor in
  NIH/3T3, full text): the authors leave the transducer open, "Alternatively, these receptors may couple to a single G
  protein such as Gαs with subsequent stimulation of AC and PLC by disassociated βγ-subunits" (Discussion), at
  "50,000–200,000 receptors/cell". GtoPdb's own entry files the PLC arm under "G protein (identity unknown)".
- Supported: the 2 Gs rows, at effector level (cAMP), heterologous, by both papers.
- Unread: none.

### ADRA2C (Gi/o primary, Gs secondary)
- **Every citation fails: the 2 Gs rows** (GNAS, GNAL). 2553931 is about the alpha-2A and alpha-2B subtypes in HT29 and
  NG108 cells, not alpha-2C. 2840317 is a 1988 review of receptors linked to inhibition of adenylate cyclase; its
  abstract has nothing on Gs (full text not open). GtoPdb lists no Gs mechanism for this receptor on 27 November 2026.
- **No supporting citation read: the 8 Gi/o rows.** 2553931 is not about this receptor; 2840317 is unread for these
  rows (general abstract, names no receptor).
- Second source: GtoPdb's third citation, absent from the table, is Proudman et al. 2022 (PMID 36101495, abstract):
  human alpha-2A, -2B and -2C in CHO cells are "Gi-coupled receptors", and "For Gs-mediated responses to be observed,
  both a system with high receptor reserve and high agonist intrinsic efficacy were required" - heterologous, human,
  density not given in the abstract; its PMC page answered with a human check.

### CALCR (Gs primary, Gq/11 secondary)
- **Every citation fails: the 4 Gq/11 rows.** 15692146 measured cAMP only (COS-7); 14623894 is photoaffinity mapping
  (abstract; jbc.org refused by robots); 25815174, read in full, has one sentence naming a G protein and no coupling
  statement. The table's Gq/11 rows carry GtoPdb's Gs list; GtoPdb's Gq/G11 list is 11459804, 8732687, 25815174,
  1646739. From their abstracts: 8732687 (Offermanns 1996) is COS-7 co-transfection of the receptor with Gαq, Gα11,
  Gα14, Gα15, Gα16 (heterologous, transducer supplied); 11459804 (mouse TtT/GF cells, native) shows PKA, PKC and a
  Gi/Go arm and no Gq test; 1646739 (rat hepatocytes) shows calcium inflow and no G protein.
- Supported: the 2 Gs rows by 15692146 only (effector level, heterologous); 14623894 and 25815174 do not support them.
- Unread: none.

### FSHR (Gs, Gi/o, Gq/11 all primary; one citation, a review, read in full)
- No row fails. Gs: GNAS supported ("FSHR functionally couples to Gαs subunit"), GNAL family only. Gi/o: supported
  secondhand ("pertussis toxin-sensitive pathways upon activation by certain hormonal variants ... or in particular
  developmental stage"), GNAZ family only. Gq/11: GNAQ supported only as "FSHR directly interacts with Gαq subunit
  overexpressed in granulosa cells", the other three genes family only; the review itself gives a non-Gq route for
  the IP3 response (Gαh/tissue transglutaminase and PLCδ).
- Second question, Gi/o and Gq/11: the review states no species, system or density and aggregates "data even if
  they were generated in different cellular models". The primary papers behind those sentences (Arey 1997, Crépieux
  2001, Quintana 1994, Escamilla-Hernandez 2008b, Lin 2006) were not read.

### GPR18 (Gi/o primary, Gq/11 primary)
- **Every citation fails: the 4 Gq/11 rows.** 16844083 shows a calcium rise in transfected cells with no transducer
  test (effector-only); 22266325 has nothing on Gq/11.
- Supported: Gi/o, by pertussis toxin in transfected CHO (16844083, human) and in RAW264.7 macrophages with GPR18
  siRNA (22266325, native, mouse); GNAZ family only.

### GPR68 (Gq/11 primary, Gi/o primary)
- Supported: the 4 Gq/11 rows, native human cells in both papers (20622109 aortic, 21907704 airway smooth muscle;
  siRNA plus inhibitors).
- **No supporting citation read: the 8 Gi/o rows.** 20622109 fails and is the misattribution trap for this
  receptor: its Gi belongs to LPA1 ("through the LPA(1) receptor/G(i) protein"). 21907704 and 16787916 (abstract;
  jbc.org refused) have nothing on Gi/o. 12069813 is unread (abstract names no G protein, full text not open); it is
  a review of OGR1 as a sphingosylphosphorylcholine receptor, and the primary paper for that claim, PMID 10806476,
  is marked "Retracted Publication" in PubMed.

### HCRTR1 (Gq/11, Gi/o, Gs all primary; 17 items)
- No row fails. Gq/11: 18198212 (Gαq-deficient fibroblasts; GNAQ), 16430869 (co-immunoprecipitation of Gq/G11;
  a Gαs/16 chimera), 27237973 (UBO-QIC in CHO-K1), 12702704 (inferred from toxin insensitivity). Gi/o: 12702704
  (partly pertussis-toxin-sensitive GIRK current in transfected HEK293A) and 16430869 (co-immunoprecipitation).
  Gs: 27237973 ("The low-potency AC activation fully depended on Gs") and 16430869 (co-immunoprecipitation).
- Second question, Gi/o and Gs (GtoPdb's transducer field for this receptor is Gq/G11 alone; Gi and Gs are only in
  its comment): every supporting observation is heterologous (HEK293, CHO-K1), human receptor where stated, density
  not stated in those abstracts; 16430869 reports "No changes in cAMP levels could be detected upon receptor
  stimulation". The one density in the list is 14691055's CHO-K1 line, Bmax 30.8 to 34.4 pmol/mg protein.
- Fail on every row they sit on: ten papers that show calcium, phospholipase or lipid-messenger responses with no
  transducer test (12606634, 12208495, 18488139, 14691055, 10880509, 17050705, 10498827, 20002100, 22550093; and
  9491897, whose abstract has no signalling statement) and 15683363 (β-arrestin). 26582739 is about OX2, not OX1.
- Unread: 27237973 for the Gi/o rows (abstract reports the cyclase inhibition was UBO-QIC-sensitive and gives no
  toxin result); the title item, identified through Crossref as Kukkonen & Åkerman 2005, a chapter in "Hypocretins"
  (doi:10.1007/0-387-25446-3_14), no PubMed record.

### LPAR3 (Gi/o primary, Gq/11 primary; one citation, abstract only)
- Supported: Gi/o at effector level (inhibition of forskolin-induced cAMP), mouse receptor expressed by retrovirus in
  rat B103 cells, density not stated.
- Unread: the 4 Gq/11 rows - the abstract says "could couple to multiple G-proteins" and reports inositol phosphate
  production but names no G protein; Mol Pharmacol full text not open.

### LTB4R2 (Gi/o primary, Gq/11 secondary)
- No row fails. Gi/o: 10889186 (abstract) and 10934230 (full text), pertussis-toxin-sensitive chemotaxis in CHO.
  GNAZ is named by 10934230, by inference: cyclase inhibition was toxin-insensitive, "These results indicate that
  BLT2 uses Gz".
- Gq/11 (secondary), second question: supported by 10934230 alone and by inference ("Gq-like", from the
  toxin-insensitive half of the calcium response); heterologous, human receptor in CHO-K1, density not stated
  (clones "with high expression"). Trap: its G16α sentence is about BLT1.
- 10913347 (genomic organisation) supports no row.

### MTNR1A (Gi/o primary, Gq/11 secondary)
- Supported: Gi/o, by 7946354 (pertussis toxin, sheep receptor in NIH 3T3), 15695169 and 11992626 (cAMP inhibition
  in CHO).
- **No supporting citation read: the 4 Gq/11 rows.** 7946354 and 15695169 have nothing on them (and are not
  GtoPdb's Gq/G11 citations); 11992626 is effector-only (PI hydrolysis 40-60% over basal in CHO, density not stated in
  the abstract); the two reviews 11698691 and 12957828 are unread (abstracts name no transducer; one full text not
  open, the other's free PDF address answered HTTP 404).
- Second source: GtoPdb's Gq/G11 list holds 10531408 (Roka 1999, not in the table), whose abstract assigns the
  phospholipase C arm to Gi: "G(i)-dependent, pertussis toxin-sensitive signaling pathways, i.e., inhibition of
  adenylyl cyclase and stimulation of phospholipase Cbeta; the latter on condition that G(q) is coactivated"
  (HEK293, human receptor, "receptor density is in the physiological range").

### NPY2R (Gi/o primary, Gq/11 secondary)
- No row fails. Gi/o: 8132619 (pertussis toxin, endogenous Y2 in human SMS-KAN cells) and 15308651 (Gi2 named).
- Gq/11 (secondary), second question: supported by 15308651 alone, GNAQ named ("only Y2 and Y4 receptors activated
  Gq"), native smooth muscle cells, rabbit per MeSH, density not stated in the abstract; GNA11, GNA14, GNA15 family
  only. 8132619 does not support Gq/11 and reads the other way (Y2 inhibits phosphoinositide turnover through a
  toxin-sensitive G protein). GtoPdb cites 15308651 alone for Gq/G11, as found here.

### PTGER1 (Gq/11 primary, Gi/o secondary; one citation, abstract only)
- **Every citation fails, at abstract level: all 12 rows.** 7766667 (mouse EP1 in CHO) reports calcium entry
  "through a pathway independent of phospholipase C activation" and identifies no G protein; its abstract has
  nothing on Gi/o. Full text (Biochim Biophys Acta 1995) not open, so this is an abstract-level failure.
- Second source: GtoPdb cites a different paper for Gi/Go, Schwaner et al. 1995 (PMID 7532011, not in the table):
  HEL cell membranes (endogenous receptors, human), sulprostone-stimulated GTPase pertussis-toxin-sensitive, EP1 and
  EP3 not separated.

### S1PR2 (Gq/11, G12/13, Gs all primary)
- No row fails, but the two citations disagree on Gs. 9854026 (abstract; rat receptor per MeSH in CHO): IP and
  calcium "only 30% inhibited by pertussis toxin", Rho-dependent stress fibres, and "an increase in the cellular cAMP
  content" - all effector-level inference, no G protein named. 17283075 (full text; endogenous receptor in mouse
  RAW 264.7): G13 by siRNA and shRNA (GNA13 supported, GNA12 family only), and it reads against Gs and gives nothing
  for Gq/11: "S1P by itself does not activate Gs"; "the lack of calcium response to S1P indicates that activation of
  Gq is unlikely".
- The table has no Gi/o row for S1PR2, though 9854026 reports a pertussis-toxin-sensitive MAPK response; recorded,
  not a matter for this rule.

## 3. Rows for decision 9.99's removal rule (nothing removed)

Every citation on the row fails (26 rows): ADCYAP1R1 Gq/11 (4, effector-only); ADRA2C Gs (2); CALCR Gq/11 (4);
GPR18 Gq/11 (4, one citation effector-only); PTGER1 Gq/11 (4) and Gi/o (8), both at abstract level only.

No supporting citation among those read, with at least one unread (24 rows; the rule does not yet apply): ADRA2C
Gi/o (8); GPR68 Gi/o (8); MTNR1A Gq/11 (4); LPAR3 Gq/11 (4).

For ADCYAP1R1, GPR18 and PTGER1 the failure rests on the effector-only convention of section 1; if a calcium or
inositol phosphate response is taken as support for Gq/11, those rows have a citation.

## 4. Routes that refused or failed

- `pmc.ncbi.nlm.nih.gov` answered a human check for PMC1219937 (9854026), PMC11131856 (18488139), PMC1134986
  (15683363) and PMC9471048 (36101495) after five pages had been read; not retried or worked around. Second routes:
  Europe PMC fullTextXML (HTTP 500 for each id outside its open-access subset; a timeout for PMC3364461) and the
  PubMed connector full-text tool (no full text sent for PMC1219937 and PMC2526465; not tried for PMC11131856 and
  PMC1134986, so those two remain open to a later pass by that route).
- Robots refusals: `www.jbc.org` (16787916; taken to hold for 14623894, 10889186, 8132619, 10880509, not requested),
  `www.cell.com` (9491897). HTTP 404: `article.imrpress.com` (12957828).
- GtoPdb's REST API answered HTTP 200 for all 13 targets with the proxy-supplied key
  (`batch1_pages/gtopdb_target_<id>_transduction.json`).
- No text addressed to an AI assistant was met on any page.

## 5. DOIs of the papers cited above (PubMed)

7796937 [10.1016/0303-7207(94)03424-r](https://doi.org/10.1016/0303-7207(94)03424-r); 8663363 [10.1074/jbc.271.29.17267](https://doi.org/10.1074/jbc.271.29.17267);
2553931 (no DOI in PubMed); 2840317 [10.1096/fasebj.2.11.2840317](https://doi.org/10.1096/fasebj.2.11.2840317); 36101495 [10.1002/prp2.1003](https://doi.org/10.1002/prp2.1003);
15692146 [10.1124/mol.104.008615](https://doi.org/10.1124/mol.104.008615); 14623894 [10.1074/jbc.M307214200](https://doi.org/10.1074/jbc.M307214200); 25815174 [10.1093/ckj/sfv011](https://doi.org/10.1093/ckj/sfv011);
11459804 [10.1210/endo.142.8.8328](https://doi.org/10.1210/endo.142.8.8328); 8732687 [10.1210/mend.10.5.8732687](https://doi.org/10.1210/mend.10.5.8732687); 1646739 [10.1016/0303-7207(91)90246-o](https://doi.org/10.1016/0303-7207(91)90246-o);
22666216 [10.3389/fendo.2011.00045](https://doi.org/10.3389/fendo.2011.00045); 16844083 [10.1016/j.bbrc.2006.06.175](https://doi.org/10.1016/j.bbrc.2006.06.175); 22266325 [10.1016/j.bbrc.2012.01.027](https://doi.org/10.1016/j.bbrc.2012.01.027);
20622109 [10.1152/ajpheart.00977.2009](https://doi.org/10.1152/ajpheart.00977.2009); 21907704 [10.1016/j.bbrc.2011.08.087](https://doi.org/10.1016/j.bbrc.2011.08.087); 12069813 [10.1016/s1388-1981(02)00140-3](https://doi.org/10.1016/s1388-1981(02)00140-3);
16787916 [10.1074/jbc.M602191200](https://doi.org/10.1074/jbc.M602191200); 10806476 [10.1038/35010529](https://doi.org/10.1038/35010529) (retracted);
12606634 [10.1124/jpet.102.048025](https://doi.org/10.1124/jpet.102.048025); 12702704 [10.1152/jn.00001.2003](https://doi.org/10.1152/jn.00001.2003); 12208495 [10.1016/s0014-5793(02)03101-0](https://doi.org/10.1016/s0014-5793(02)03101-0);
18488139 [10.1007/s00018-008-8206-z](https://doi.org/10.1007/s00018-008-8206-z); 27237973 [10.1016/j.bbrc.2016.05.130](https://doi.org/10.1016/j.bbrc.2016.05.130); 26582739 [10.1016/j.cellsig.2015.11.009](https://doi.org/10.1016/j.cellsig.2015.11.009);
14691055 [10.1038/sj.bjp.0705610](https://doi.org/10.1038/sj.bjp.0705610); 10880509 [10.1074/jbc.M002603200](https://doi.org/10.1074/jbc.M002603200); 16430869 [10.1016/j.bcp.2005.12.021](https://doi.org/10.1016/j.bcp.2005.12.021);
15683363 [10.1042/BJ20041745](https://doi.org/10.1042/BJ20041745); 17050705 [10.1523/JNEUROSCI.2609-06.2006](https://doi.org/10.1523/JNEUROSCI.2609-06.2006); 9491897 [10.1016/s0092-8674(00)80949-6](https://doi.org/10.1016/s0092-8674(00)80949-6);
10498827 [10.1038/sj.bjp.0702780](https://doi.org/10.1038/sj.bjp.0702780); 20002100 [10.1111/j.1476-5381.2009.00535.x](https://doi.org/10.1111/j.1476-5381.2009.00535.x); 22550093 [10.1124/mol.112.078063](https://doi.org/10.1124/mol.112.078063);
18198212 [10.1096/fj.07-098723](https://doi.org/10.1096/fj.07-098723); 11040035 [10.1124/mol.58.5.895](https://doi.org/10.1124/mol.58.5.895); 10889186 [10.1074/jbc.C000382200](https://doi.org/10.1074/jbc.C000382200);
10913347 [10.1006/bbrc.2000.3153](https://doi.org/10.1006/bbrc.2000.3153); 10934230 [10.1084/jem.192.3.421](https://doi.org/10.1084/jem.192.3.421); 7946354 [10.1016/0896-6273(94)90055-8](https://doi.org/10.1016/0896-6273(94)90055-8);
15695169 [10.1016/j.neuropharm.2004.09.007](https://doi.org/10.1016/j.neuropharm.2004.09.007); 11698691 [10.1126/stke.2001.107.pe39](https://doi.org/10.1126/stke.2001.107.pe39); 12957828 [10.2741/1089](https://doi.org/10.2741/1089);
11992626 [10.1016/s0006-2952(01)00881-4](https://doi.org/10.1016/s0006-2952(01)00881-4); 10531408 [10.1124/mol.56.5.1014](https://doi.org/10.1124/mol.56.5.1014); 8132619 (no DOI in PubMed);
15308651 [10.1124/jpet.104.071415](https://doi.org/10.1124/jpet.104.071415); 7766667 [10.1016/0304-4165(94)00182-w](https://doi.org/10.1016/0304-4165(94)00182-w); 7532011 [10.1016/0167-4889(94)00198-n](https://doi.org/10.1016/0167-4889(94)00198-n);
9854026 (no DOI in PubMed); 17283075 [10.1074/jbc.M609695200](https://doi.org/10.1074/jbc.M609695200).
