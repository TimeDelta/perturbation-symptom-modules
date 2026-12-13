# Decision 9.99 pass, batch 3: ADRA1A, AGTR1, EDNRB, FPR2, FZD7, GHSR, GPER1, LPAR1, LPAR5, PROKR1, PTGIR, PTH1R, RXFP1, TSHR

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch3_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch3_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 253, corrected 0, not found 0; the corrections are in the check and are not applied
> here or in `batch3.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch3.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

Fable pass of 27 November 2026 (model claude-fable-5-2). Nothing in the repository was edited and no row was removed.
Table: `batch3.csv` (460 lines, one per coupling row and citation; written by `batch3_scripts/make_batch3_csv.py`).
Progress log: `batch3_report.progress.md`. Saved pages: `batch3_pages/`. Abstracts were read through the PubMed
connector (According to PubMed; DOIs are in section 5).

## 1. What was read, and how the verdicts are used

- The table read is `configs/admitted_receptor_g_alpha_coupling.csv` as committed in the checkout on 27 November 2026:
  140 coupling rows for these 14 receptors, 43 distinct PMIDs and two EDNRB list items that are titles, not PMIDs.
- **Held**: 9 papers in full text (8006586, 8662841, 24032637, 22117076, 20556829, 9600933, 16774927, 11886876,
  20664520), 33 by abstract only, 3 not at all (17191385, which has no abstract in PubMed, and the two title items).
  Four full texts came through the Consensus connector's full-text tool (4 credits charged): 24032637, 16774927,
  8662841, 11886876; that route is a connector, not one the owner has named as the PubMed full-text tool is, so it is
  flagged here. Three of the nine (8006586, 8662841, 11886876) and the second half of 24032637 were returned inline
  and are not on disk; their quotations are in the progress log.
- **Refusals respected and recorded** (none worked around): PMC human check for PMC3952798, PMC1615858, PMC1751412,
  PMC2799245; Wiley 403 (two addresses); OUP 403 (two); Blood 403; jbc.org and pharmrev.aspetjournals.org robots files.
  Europe PMC's fullTextXML answered HTTP 500 for the four PMC ids outside its open-access subset (transient by the
  reader's rule; the same in batch 1).
- **GtoPdb** answered HTTP 500 (a server database fault, not "key is missing") on the first attempt and HTTP 200 for
  all 14 targets on the retry, with the proxy-injected key. Its transduction entries are saved and summarized in the
  progress log, step 6. **The table's citation column is GtoPdb's primary-mechanism reference list copied to every
  row**: for ADRA1A, GHSR, GPER1, PROKR1, PTGIR and PTH1R, GtoPdb's secondary mechanism has its own references, and
  the ones that differ (ten papers) are not in the table. Their abstracts were read and are in the log, step 15.
- **Verdict convention**: batch 1's, kept so the batches count together, and stated in the docstring of
  `batch3_scripts/make_batch3_csv.py`. "supports" = evidence for the family in this receptor, and the paper names this
  gene or resolves none; "supports the family but not the gene" = the paper names other genes of the family, or the
  evidence is pertussis-toxin sensitivity and the row is GNAZ. An effector response with no transducer test
  (phospholipase C, calcium, Rho) is "does not support" with a note starting `EFFECTOR-ONLY` (24 lines). A cAMP rise
  or cAMP inhibition with no toxin test is "supports" with "Effector level" in the note. A research paper whose
  abstract reports its findings and is silent on the family is "does not support" with `ABSTRACT-ONLY` in the note; a
  review whose abstract does not enumerate couplings, a paper with no abstract, and a title item are "unread". **These
  choices are the passes', not a ruling.** One addition of this batch: toxin-insensitive calcium plus inositol
  phosphates, read by the authors as Gq (Lin 2002, Martucci 2006), is given a family-level "supports" with "By
  inference" in the note, since a toxin test was run.
- **Claims with no quotation behind them** (also marked in the csv notes): that "the fMLP receptor" of Jiang 1996 and
  of Lad 1985 is FPR1 and not FPR2; that vzg-1 in Fukushima 1998 is the mouse gene; that a species taken from MeSH is
  the receptor's species where the abstract does not say; the conversion of Lin 2002's Bmax to sites per cell.
- **Counts over the 460 lines**: does not support 164 (22 on a full text, 142 on an abstract; 24 effector-only);
  supports 107; supports the family but not the gene 81; unread 70; not about this receptor 38.
- **Counts over the 140 coupling rows**: 61 have at least one "supports"; 41 have family-level support only; 24 have
  every citation failing (10 on full texts alone, 14 with at least one citation held by abstract only); 14 have no
  supporting citation among those read and at least one unread.
- No measurement on any graph was taken or is needed by these questions; nothing is owed on v5.
- No text addressed to an AI assistant was met on any page read. (The PubMed connector's output carries its own
  attribution notice to the caller; it is followed in section 5.)

## 2. Per receptor

### GHSR (Gq/11 primary; Gi/o secondary; G12/13 secondary)
- **Every citation fails, both read in full: all 10 secondary rows** - Gi/o (GNAI1, GNAI2, GNAI3, GNAO1, GNAZ, GNAT1,
  GNAT2, GNAT3) and G12/13 (GNA12, GNA13).
  - 20556829 is Stevens & Parsi 2010, "Endoscopic ultrasound for the diagnosis of chronic pancreatitis": **not about
    the receptor**; "ghrelin" does not occur in its full text. The wrong PMID is GtoPdb's own (its reference list for
    target 246 carries it).
  - 22117076 (Damian et al. 2012, human GHS-R1a purified into lipid discs) reports a **negative for Gi**: "Such an
    increase was specific of Gαq, because no significant change in GTPγS was observed with the two other Gα subtypes,
    i.e. Gαi and Gαs (supplemental Data S3)" (Results). G12, G13 and Rho do not occur in it.
  - GtoPdb's secondary references that the table lacks: 15905359 (no G protein in its abstract) and 21402696
    (Sivertsen 2011, COS/HEK cells: a biased agonist "did not signal through the serum response element, conceivably
    the Gα(12/13) pathway"). Neither abstract names Gi/o.
- Supported: GNAQ, by 22117076, **reconstituted and transfected only** (squid Gαq; HEK293T), which the ruling of
  2 November 2026 holds too weak to stand alone. GNA11, GNA14, GNA15: family only.

### PROKR1 (Gq/11 primary; Gs secondary)
- **Every citation fails: the 2 Gs rows** (GNAS, GNAL). 11886876 (Lin et al. 2002, human receptor, full text) states a
  negative: "Finally neither GPR73a nor GPR73b had an effect on stimulation or inhibition of adenylate cyclase (data
  not shown)" (Results). 12427552 and 16299550 fail on their abstracts, which name no cAMP response. GtoPdb's Gs
  reference is 15772293 (Chen 2005, COS cells, "induce cAMP accumulation in PKR-expressing cells"), not in the table.
- Supported: Gq/11 by inference from toxin insensitivity. 16299550 (Martucci 2006) is **native**: mouse macrophages,
  PKR-1 knockout, "not pertussis-toxin sensitive, but ... completely prevented by ... U73122, suggesting a G(q)
  protein". 11886876 is heterologous, human, Bmax "11.2 ± 2.27 fmol/10^5 cells" in COS-7. GNAQ named; GNA11, GNA14,
  GNA15 family only.

### GPER1 (Gi/o primary; Gs secondary)
- **Every citation fails, on abstracts: the 2 Gs rows.** The three citations are GtoPdb's Gi/Go list; 11043579 and
  15090535 report a "pertussis toxin-sensitive pathway" and 15705806 names no G protein. GtoPdb's Gs references are
  15539556 (Thomas 2005, GPR30-transfected HEK293 membranes: "activation of a stimulatory G protein") and 11773440
  (Filardo 2002, adenylyl cyclase in MCF-7 and SKBR3, endogenous, and in transfected MDA-MB-231); neither is in the
  table.
- Supported: Gi/o at family level by toxin (11043579, 15090535; human; SKBR3 endogenous and transfected MDA-MB-231,
  the abstracts not saying in which the toxin was used). GNAZ family only. 15705806 does not support Gi/o
  (effector-only, abstract).

### PTGIR (Gs primary; Gq/11 secondary; Gi/o secondary)
- **Every citation fails, on abstracts: the 4 Gq/11 rows.** 7511597 (mouse receptor in CHO) is effector-only:
  "increased cAMP level and generated inositol phosphates". 7532011 examined Gs and Gi only. GtoPdb's Gq reference is
  12016224 (Miggin & Kinsella 2002), **a retracted publication** (GtoPdb and PubMed), and GtoPdb's comment reads "Gq
  signalling has been reported in heterologous expression systems but it is unclear whether this coupling occurs
  widely in native cells or tissues".
- Supported: Gs by both. Gi/o (secondary) by 7532011, **native**: membranes of the human HEL line, "the IP receptor
  activates both Gi and Gs proteins", by GTP azidoanilide labelling; density not stated; the receptor is assigned by
  agonist selectivity (cicaprost, iloprost). GNAI1-3 supported, the other five family only. 7511597 does not support
  Gi/o (abstract).

### LPAR1 (Gi/o, Gq/11, G12/13, all primary)
- **Every citation fails as read: the 4 Gq/11 rows and the 2 G12/13 rows**, all effector-only or less.
  - 9600933 (Fukushima 1998, full text): no phospholipase C or calcium measurement at all; the G12/13 arm is Rho, and
    the authors write "Although we could not demonstrate direct coupling of VZG-1 to other G proteins" (Results).
  - 11040035 (Ishii 2000, abstract only, mouse receptor in rat B103): "inositol phosphate production" and "cell
    rounding", with no transducer test in the abstract. Its full text is not open and could change this.
- Supported: Gi/o. 9600933: toxin-sensitive GTPγS binding and Gαi3 immunoprecipitation in transfected cells, and the
  toxin-sensitive response also in TSM, "a neuroblast cell line endogenously expressing vzg-1". GNAI3 named.

### FPR2 (Gi/o primary; Gq/11 secondary)
- **No support read for the 4 Gq/11 rows; one citation unread.** 8006586 (full text): the response was abolished by
  toxin and Gq does not occur. 8389617: no (abstract). 8662841 and 2983319 are about "the fMLP receptor", not
  FPR2/ALX, and 8662841 states a negative for that receptor: "the C5a and fMLP receptors do not couple to Gαq/11".
  11689885 (CD38-deficient mouse neutrophils; abstract names no G protein) and 17191385 (a CD38 review, no abstract,
  unread) are GtoPdb's only Gq references; its comment is "Many of these receptors also couple to Gq in addition to
  Gi proteins", a sentence about a group of receptors.
- Supported: Gi/o by 8006586 (human receptor in CHO, "~2,000 LXA4 receptors per cell", toxin; native neutrophil
  responses toxin-sensitive) and 8389617 (native HL-60 and neutrophils, receptor identified by ligand). GNAZ family
  only. Four of the six citations give FPR2's Gi/o rows nothing.

### AGTR1 (Gq/11 primary; Gi/o primary)
- **Unread for the 8 Gi/o rows**: the one citation, 10977869 (de Gasparo 2000), is held by abstract only, and the
  abstract says "AT(1) receptors are predominantly coupled to G(q/11)" and nothing of Gi/o. Routes closed: ASPET
  robots file, an Elsevier DOI stub, Consensus blocked, no PMC copy. The address for the owner:
  https://doi.org/10.1016/s0031-6997(24)01458-3
- Supported: GNAQ, GNA11 (review, secondhand); GNA14, GNA15 family only.

### ADRA1A (Gq/11 primary; G12/13 secondary)
- **Unread for the 2 G12/13 rows**: both citations are reviews held by abstract (14609720 names G(q/11) only; 11337028
  names no family). GtoPdb's primary paper for G13 is 14761886 (Kawanabe 2004: CHO stably expressing α1A, dominant
  negative G13 inhibited, G12 did not), heterologous, not in the table.
- Supported: GNAQ, GNA11 by 14609720; GNA14, GNA15 family only. 11337028 unread for Gq/11.

### EDNRB (Gq/11, Gi/o, Gs, all primary)
- No row fails on every citation. One primary paper carries all three families: 7882989 (Takigawa 1995, COS-7), "both
  ET(A) and ETB receptors are able to couple to Gq, G11, Gs and Gi2" - **each under co-transfection of the Gα
  subunit**, the Gi2 effect seen only then. Gene-level support: GNAQ, GNA11, GNAS, GNAI2; the other ten rows family
  only.
- Unread: 9226297 (review; its one G-protein sentence bundles ET(A) and ET(B)) and the two title items (a 1998
  Springer book and Handb Exp Pharmacol 152:115-140, neither in PubMed).

### FZD7 (Gi/o primary; Gs primary)
- Supported, secondhand, by the one citation (24032637, IUPHAR Review 3, read in full): GNAS ("an association between
  FZD7 and Gαs and possibly Gαo", mouse muscle, co-immunoprecipitation) and GNAO1 ("In E. coli experiments, WNT-5A
  induced FZD7-dependent Gαo activation", plus toxin in Xenopus embryos). The other eight rows family only.
- The E. coli source, Katanaev & Buestorf 2009, is without peer review (a Nature Precedings preprint and a meeting
  abstract, per Crossref); CLAUDE.md's rule on such papers bears on it. Stated, not ruled.
- Trap for a keyword sweep: the review's sentence naming Gαi1, Gαi2 and negatives for Gαz, Gαs, Gαq, Gα12 is about
  FZD1.

### LPAR5 (Gq/11 primary; G12/13 primary)
- Supported by the one citation (16774927, Lee 2006, full text), by G-protein minigenes: GNAQ, GNA11, GNA12, GNA13;
  GNA14, GNA15 family only. Heterologous only: human receptor in rat B103 cells, "single-copy" expression, no Bmax.

### PTH1R (Gs primary; Gq/11 secondary)
- Supported: Gs by all four; Gq/11 by 8732687 (all four genes named, each under Gα co-transfection, COS-7) and
  9704578. 8082781 (effector-only) and 17040990 (an NMR study of Gαs) do not support Gq/11.
- **Second question, and it is Zhu's pattern**: 9704578 labelled Gαq/11 at "400,000 receptors/cell" and not at
  "40,000 receptors/cell", and in native rat ROS 17/2.8 cells PTH labelled Gαs "but not ... G alpha q/11 or G alpha
  i". GtoPdb also cites 10856878 (Esbrit 2000: rat Walker 256 cells, endogenous receptor, "90 000 sites/cell",
  coupling to Gα q/11), a native observation the table lacks.

### RXFP1 (Gs primary; Gi/o primary)
- Supported: Gs by 12 of 13 citations (most at effector level); Gi/o by four - 15956719, 16569707 and 19029286 (Gαi3
  and GαoB, HEK293T transfectants) and 20664520 (full text), which adds **native** evidence by toxin in HeLa cells and
  primary rat cardiac fibroblasts. GNAZ family only. Nine citations give the Gi/o rows nothing; 15956721 supports
  neither family.

### TSHR (Gs primary; Gq/11 secondary)
- Supported by the one citation (8188646, abstract): **native human thyroid membranes**, TSH activated "two forms of
  Gs ... as well as of Gq and G11". GNAS, GNAQ, GNA11 supported; GNAL, GNA14, GNA15 family only. Density not stated.

## 3. Rows that 9.99's removal rule reaches, or may reach (nothing removed)

| Receptor | Rows | State |
|---|---|---|
| GHSR | Gi/o x8, G12/13 x2 (secondary) | every citation fails, both read in full |
| PROKR1 | Gs x2 (secondary) | every citation fails; one full-text negative, two abstracts |
| GPER1 | Gs x2 (secondary) | every citation fails, on abstracts |
| PTGIR | Gq/11 x4 (secondary) | every citation fails, on abstracts (one effector-only) |
| LPAR1 | Gq/11 x4, G12/13 x2 (primary) | every citation fails as read, all effector-only; one paper abstract only |
| FPR2 | Gq/11 x4 (secondary) | no support read; 17191385 unread |
| AGTR1 | Gi/o x8 (primary) | the one citation unread beyond its abstract |
| ADRA1A | G12/13 x2 (secondary) | both citations unread beyond their abstracts |

For GPER1, PROKR1, PTGIR, ADRA1A and GHSR, GtoPdb holds other references for the same coupling that the table does
not carry (section 1); whether a row with a failing citation list and a second source elsewhere is "left with no
source" is the owner's to read.

## 4. Second question: rows that are secondary, or a second family

| Receptor, family | System | Species | Density |
|---|---|---|---|
| TSHR Gq/11 | native (thyroid membranes) | human | not stated |
| PTGIR Gi/o | native (HEL membranes) | human | not stated |
| PTH1R Gq/11 | heterologous (COS-7 with Gα; HEK) | human; not stated | 400,000/cell yes, 40,000/cell no; native rat cells no |
| PROKR1 Gq/11 (primary) | native and heterologous | mouse; human | 11.2 fmol/10^5 cells (COS-7) |
| RXFP1 Gi/o | heterologous, and native by toxin | human; rat | not stated |
| FPR2 Gi/o (primary) | heterologous and native | human | ~2,000/cell (CHO); ~1,800/cell (neutrophil) |
| GPER1 Gi/o (primary) | both, not separated in abstracts | human | not stated |
| LPAR1 Gi/o | heterologous and one endogenous line | mouse gene, rat cells | no Bmax |
| LPAR5 Gq/11, G12/13 | heterologous | human in rat cells | "single-copy"; no Bmax |
| EDNRB all three | heterologous, Gα co-transfected | not stated (MeSH: Rats) | not stated |
| FZD7 Gs, Gi/o | review: co-IP; E. coli; Xenopus | mouse; not stated; Xenopus | not stated |
| GHSR Gq/11 (primary) | reconstituted; HEK293T | human receptor, squid Gαq | not stated |
| the failing or unread rows of section 3 | no supporting observation read | | |

## 5. Sources (According to PubMed)

Full text: Fiore 1994 [doi](https://doi.org/10.1084/jem.180.1.253); Jiang 1996
[doi](https://doi.org/10.1074/jbc.271.23.13430); Dijksterhuis 2014 [doi](https://doi.org/10.1111/bph.12364); Damian
2012 [doi](https://doi.org/10.1074/jbc.M111.288324); Stevens 2010 [doi](https://doi.org/10.3748/wjg.v16.i23.2841);
Fukushima 1998 [doi](https://doi.org/10.1073/pnas.95.11.6151); Lee 2006
[doi](https://doi.org/10.1074/jbc.M603670200); Lin 2002 [doi](https://doi.org/10.1074/jbc.M202139200); Halls & Cooper
2010 [doi](https://doi.org/10.1038/emboj.2010.168).

Abstract only: 14609720 [doi](https://doi.org/10.1016/j.lfs.2003.07.008); 11337028
[doi](https://doi.org/10.1016/s0163-7258(00)00092-9); 10977869 (no DOI in PubMed); 9226297
[doi](https://doi.org/10.1159/000159219); 7882989 [doi](https://doi.org/10.1111/j.1432-1033.1995.tb20236.x); 8389617
(no DOI in PubMed); 2983319 [doi](https://doi.org/10.1073/pnas.82.3.869); 11689885
[doi](https://doi.org/10.1038/nm1101-1209); 15705806 [doi](https://doi.org/10.1126/science.1106943); 11043579
[doi](https://doi.org/10.1210/mend.14.10.0532); 15090535 [doi](https://doi.org/10.1074/jbc.M403588200); 11040035
[doi](https://doi.org/10.1124/mol.58.5.895); 12427552 [doi](https://doi.org/10.1016/s0167-4781(02)00546-8); 16299550
[doi](https://doi.org/10.1038/sj.bjp.0706467); 7511597 (no DOI); 7532011
[doi](https://doi.org/10.1016/0167-4889(94)00198-n); 8732687 [doi](https://doi.org/10.1210/mend.10.5.8732687); 8082781
[doi](https://doi.org/10.1016/0014-5793(94)00878-7); 9704578 [doi](https://doi.org/10.1385/ENDO:8:2:201); 17040990
[doi](https://doi.org/10.1529/biophysj.106.094813); 17509748 [doi](https://doi.org/10.1016/j.mce.2007.04.001);
11517286 [doi](https://doi.org/10.1093/molehr/7.9.799); 15956719 [doi](https://doi.org/10.1196/annals.1282.042);
16569707 [doi](https://doi.org/10.1124/mol.105.021691); 19029286 [doi](https://doi.org/10.1124/mol.108.051227);
18805799 [doi](https://doi.org/10.1093/molehr/gan051); 10935549 [doi](https://doi.org/10.1210/mend.14.8.0510);
11809971 [doi](https://doi.org/10.1126/science.1065654); 10235632
[doi](https://doi.org/10.1016/s0167-0115(99)00007-5); 15956721 [doi](https://doi.org/10.1196/annals.1282.044);
15604116 [doi](https://doi.org/10.1210/me.2004-0279); 12595573 [doi](https://doi.org/10.1210/me.2002-0284); 8188646
(no DOI). Not held: 17191385 [doi](https://doi.org/10.1007/978-0-387-34814-8_12).

GtoPdb's further references, abstracts only: 14761886 [doi](https://doi.org/10.1152/ajpcell.00359.2003); 14736339
[doi](https://doi.org/10.1186/1471-2121-5-4); 15539556 [doi](https://doi.org/10.1210/en.2004-1064); 11773440
[doi](https://doi.org/10.1210/mend.16.1.0758); 15905359 [doi](https://doi.org/10.1210/me.2005-0059); 21402696
[doi](https://doi.org/10.1074/jbc.M110.173237); 9054374 [doi](https://doi.org/10.1074/jbc.272.11.6882); 10856878
[doi](https://doi.org/10.1677/joe.0.1660011); 15772293 [doi](https://doi.org/10.1124/mol.105.011619); 12016224
[doi](https://doi.org/10.1074/jbc.M203353200) (retracted).

## 6. What a later pass could still do

- Full texts not open here: de Gasparo 2000 (AGTR1 Gi/o), Hague 2003 and Michelotti 2000 (ADRA1A G12/13), Ishii 2000
  (LPAR1 Gq/11 and G12/13), Partida-Sanchez 2001 and 2007 (FPR2 Gq/11), Namba 1994 and Schwaner 1995 (PTGIR),
  Allgeier 1994 (TSHR density), Schwindinger 1998 (PTH1R), Martucci 2006, the two EDNRB title items.
- The primary papers behind the FZD7 review's sentences (von Maltzahn 2012; Winklbauer 2001), not read.
- Licences of the pages read were not verified in this pass; quotation only.
