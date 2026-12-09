# Decision 9.99 pass, batch 6: ADORA2B, CHRM2, CRHR2, FFAR2, GALR2, GPR55, HTR2A, NPY4R, OPN4, P2RY2, PTGER3, RXFP2, S1PR5

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch6_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch6_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 249, corrected 10, not found 0; the corrections are in the check and are not applied
> here or in `batch6.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch6.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

27 November 2026. Research pass on Fable 5.2 (claude-fable-5-2). Nothing in the repository was edited and no row was
removed. The table read is the committed `configs/admitted_receptor_g_alpha_coupling.csv` in the checkout on this date.
No graph measurement was taken or needed; none is owed on v5 by this batch.

Files: `batch6.csv` (462 lines, one per table row and PMID), `batch6_scripts/build_batch6_csv.py` (every verdict and
quotation), `batch6_report.progress.md` (step log), `batch6_pages/` (saved pages, GtoPdb JSON, attempt logs).

## 1. What was read, and how far

- 140 table rows, 44 receptor-PMID pairs (39 papers, plus one broken PMID).
- Abstracts: all 44, through the PubMed connector (according to PubMed; each DOI is in the progress log, step 4).
- Full text: 5 of 44. Ryberg 2007 (17876302), Bailes & Lucas 2013 (23554393) and Lewis 2001 (11416224) from their PMC
  pages; Le Poul 2003 (12711604, first 39,780 of 49,919 characters) and Brown 2003 (12496283, first 39,558 of 46,419)
  through the Consensus connector (2 credits charged), both read by targeted search and not end to end. The other 39
  are held by abstract only, so **every "does not support" on them is a reading of the abstract**. Three PMC pages
  (Feoktistov 1995, Lovenberg 1995, Kishimoto 1995) are scanned articles whose page text is the abstract and reference
  list only.
- Second source: GtoPdb's REST API answered HTTP 200 with the environment's key for all 13 transduction entries and 5
  reference lookups (saved as JSON). What each entry cites is in section 5.
- Refusals, respected: PMC pages for PMC409917 (Kawamura 2004) and PMC2713722 (Liao 2007, not a table citation)
  answered with a check that the visitor is human. Europe PMC's full-text service timed out twice (not a refusal); a
  retry is owed for PMC409917. The PubMed connector returned no full text for PMC2095107 and PMC409917.
- No text addressed to an AI assistant was met on any page. No preprint is cited.

Convention, the same as batch 4's: where a paper shows the family's canonical effector response (cyclase inhibition or
stimulation, inositol phosphates) and neither names nor tests a G protein, the line reads "supports the family but not
the gene" and its note says "effector only". A calcium rise alone is not counted as identifying a family unless the
paper itself attributes it to the family with a toxin control. Whether effector-only evidence meets row 9.99's
standard is not decided here.

## 2. Counts

| verdict | lines |
| --- | --- |
| supports | 13 |
| supports the family but not the gene | 228 |
| does not support | 185 |
| not about this receptor | 24 |
| unread | 12 |

By table row (140): 116 have at least one supporting citation; **24 have every citation failing**; none is pending on
an unread paper alone. The 12 unread lines are three receptor-PMID pairs whose abstracts name no assay direction
(CRHR2 9199241 and 9717834 on the Gs rows; NPY4R 9210181 on the Gi/o rows); each of those rows has other support.

## 3. Broken references

1. **GALR2, PMID 9578584, on all 14 rows: the PMID is another paper.** PubMed's record is Davis TM, McFail-Isom L,
   Keane E, Williams LD, "Melting of a DNA hairpin without hyperchromism", Biochemistry 37(19):6975-8,
   doi:10.1021/bi980047l. No receptor is in it. GtoPdb's own reference 20476 for target 244 carries the same PMID with
   the authors "Davis TM, McFail-Isom L,", so the error is GtoPdb's and GPCRdb and the table inherited it. The paper
   meant is almost certainly **PMID 9578554**, Wang S, Hashemi T, Fried S, Clemmons AL, Hawes BE, "Differential
   intracellular signaling of the GalR1 and GalR2 galanin receptor subtypes", Biochemistry 37(19):6711-7,
   doi:10.1021/bi9728405: same journal, same issue, PMIDs one digit apart, and GtoPdb's comment cites reference 20476
   for exactly what that abstract says ("GalR2 is capable of stimulating signaling which is consistent with activation
   of Go, Gq/G11, and Gi"; CHO and COS-7 cells; nothing on G12/13). Abstract only; no PMC copy.
2. **GPR55, PMID 17876302 (Ryberg 2007), on the four Gq/11 rows: the paper argues against Gq** (full text, Results):
   "No agonist-mediated calcium signalling was detected when compared to untransfected cells suggesting that Gq was
   not coupling to GPR55." It is the only citation those rows carry. GtoPdb's comment credits Gq and G12 to another
   paper, Lauckner et al. 2008 (PMID 18263732, transiently transfected HEK293), not in the table.
3. **CHRM2, PMIDs 7608168 and 2841607, on the Gs and Gq/11 rows: they are GtoPdb's Gi/o references.** GtoPdb's
   secondary mechanism cites 17065363 (Michal 2007) and 17392404 (Griffin 2007), neither in the table. A trap in
   Peralta 1988: its cAMP elevation is about HM1 and HM4, not HM2.
4. **CRHR2, all nine PMIDs, on the Gq/11 rows: they are GtoPdb's Gs references** (cloning papers measuring cAMP).
   GtoPdb's one Gq/11 reference, 15450949 (Dautzenberg 2004), is not in the table.
5. **P2RY2, PMIDs 17609252 and 17291397, on the Gi/o and G12/13 rows: they are GtoPdb's Gq/11 references.** GtoPdb's
   secondary references, 16186116 (Bagchi 2005) and 17452627 (Liao 2007), are not in the table.
6. **RXFP2, PMID 12506116 (Sudo 2003), on all 10 rows: a paper about LGR7 (RXFP1).** "H3 relaxin activates LGR7 but
   not LGR8"; its abstract reports no signalling of LGR8.
7. **RXFP2, GNAI3 row, PMID 16569707 (Halls 2006): the G alpha i3 in the abstract is RXFP1's**, and GtoPdb's comment
   says "RXFP2 couples to Gs and GOB but unlike RXFP1 does not couple to Gi3". The row keeps family-level support from
   Kawamura 2004 ("the inhibitory G protein").
8. **CRHR2, PMID 9326293 (Dautzenberg 1997): Xenopus receptors, and the abstract's cAMP assay is on the type 1
   receptor.** It supports neither CRHR2 family on its abstract.
9. Inside GtoPdb's GALR2 comment, not in the table: reference 20558 ("reviewed in") resolves to PMID 17604017, a Wnt
   signalling paper (Lassiter 2007, Dev Biol), and reference 20559 to PMID 7427106, "Tardive dyskinesia" (Elmes 1980,
   Br Med J). In its GPR55 comment the tags 11667 and 11668 look swapped (11667 is Lauckner 2008, 11668 a 2007 review).

## 4. Per receptor

Rows are named by family and role; counts are table rows. "Fails" means every citation on the row reads "does not
support" or "not about this receptor". Decision 9.99's removal rule applies to such rows; nothing was removed.

**ADORA2B** (Gs primary 2, Gq/11 secondary 4). Every citation fails: none. Supported: all 6, by both papers, family
only. Second question for Gq/11: Linden 1999, human, heterologous HEK 293 at ">20,000 fmol/mg protein" and native
HMC-1 mast cells (density not stated), "coupled to both G(q/11) and G(s)"; Feoktistov 1995, native HMC-1 (human mast
cell line, endogenous receptor), inositol phosphates and calcium "through a cholera and pertussis toxin-insensitive
mechanism", density not stated. No G alpha identified in either abstract.

**CHRM2** (Gi/o primary 8, Gq/11 secondary 4, Gs secondary 2). **Every citation fails: the 2 Gs rows** (abstracts).
Supported: Gi/o 8 (Migeon 1995 names Gi alpha-1, -2, -3 and Go alpha: "supports" on GNAI1, GNAI2, GNAI3, GNAO1).
Gq/11 4 rows rest on one line of Peralta 1988 alone, effector only and weak: HM2 "poorly activate[s] PI hydrolysis",
heterologous, human receptor, density not stated, no G protein named, no toxin.

**CRHR2** (Gs primary 2, Gq/11 secondary 4). **Every citation fails: the 4 Gq/11 rows** (eight abstracts and Lewis
2001 in full: no phospholipase C, inositol phosphate, calcium or Gq statement in any). Supported: Gs 2, effector only
(cAMP), by Lovenberg 1995 (rat), Kishimoto 1995 (mouse; background sentence), Lewis 2001 (rat, mouse; transfected CHO
and endogenous in rat A7r5 cells), Stenzel 1995 (mouse), Liaw 1996 (human), Palchaudhuri 1999 (tree shrew). Unread on
Gs: Valdenaire 1997 and Kostich 1998 (abstracts name no assay).

**FFAR2** (Gq/11 primary 4, Gi/o secondary 8). Every citation fails: none. Supported: Gq/11 by Le Poul 2003 and Brown
2003 (pertussis-toxin-insensitive inositol phosphates and calcium; Le Poul also in native human neutrophils); Gi/o by
the same two. Second question for Gi/o: heterologous only. Le Poul: human receptor in CHO-K1, "coupled negatively to
adenylyl cyclase through a Pertussis toxin-sensitive G protein (G i/o class)", density not stated (no binding assay);
its one native observation, neutrophil calcium, "was not sensitive to PTX". Brown: yeast chimeras with five C-terminal
residues of G alpha i1 and i3, G alpha o1 co-transfected in HEK293T, GIRK in oocytes. Nilsson 2003 supports neither
(calcium alone).

**GALR2** (Gq/11 primary 4, Gi/o secondary 8, G12/13 secondary 2). Every citation fails: none. Supported: Gq/11 by six
papers (family only). Gi/o by Fathi 1998 (human receptor in HEK-293, heterologous, density not stated) and Wittau 2000
(human; photoaffinity labelling in H69 small cell lung cancer membranes with the endogenous receptor, plus transfected
HEK293 and a chimeric G alpha in COS-7; density not stated). **G12/13 rests on Wittau 2000 alone**: H69 cells, "G(q),
G(i), and G(12)", RhoA activation; a human tumour line, density not stated. GtoPdb's own comment lists the table's
Smith 1997 and Pang 1998 as finding no change in cAMP, and calls the second coupling "somewhat controversial". One
PMID is broken (section 3, item 1).

**GPR55** (Gq/11 primary 4, G12/13 primary 2). **Every citation fails: the 4 Gq/11 rows**; the one paper argues
against Gq (full text). Supported: G12/13, "supports" on GNA13 (peptide and antibody block of GTPgammaS binding), family
only on GNA12 (not tested). Heterologous, human receptor in HEK293s, no density reported: "GPR55 appears to be G13
coupled at least in the recombinant systems we have tested."

**HTR2A** (Gq/11 primary 4, Gi/o secondary 8). Every citation fails: none. Supported: Gq/11 by Day 2002 (native rat
prefrontal neurons, G alpha q named, but 5-HT2A or 2C) and Garnovskaya 1995. **Gi/o rests on Garnovskaya 1995 alone**:
native, rat, the receptor "endogenous to cultured rat glomerular mesangial cells", cyclase inhibition "(> 50%)
sensitive to pertussis toxin, implicating Gi alpha or Go alpha subunits", density not stated.

**NPY4R** (Gi/o primary 8, Gq/11 secondary 4). Every citation fails: none. Supported: Gi/o by Misra 2004 ("supports" on
GNAI2: "activated preferentially Gi2") and Voisin 2000 (human in CHO, Bmax 1.44 pmol/mg). **Gq/11 rests on Misra 2004
alone**: native, rabbit smooth muscle cells co-expressing Y1, Y2 and Y4, "only Y2 and Y4 receptors activated Gq",
density not stated. Unread on Gi/o: Walker 1997 (abstract gives no direction for cAMP).

**OPN4** (Gq/11 primary 4, Gi/o primary 8). Every citation fails: none. Supported: both families by Bailes & Lucas 2013
in full text, family only: human melanopsin transiently expressed in HEK293, heterologous, density not stated; calcium
pertussis-toxin-insensitive, a "small but reproducible" pertussis-toxin-sensitive fall in cAMP. The authors: "robust
Gq/11 signalling, while exhibiting some ability to interact with Gi/o". No G alpha identified; nothing specific to
transducin for the human pigment.

**P2RY2** (Gq/11 primary 4, Gi/o secondary 8, G12/13 secondary 2). **Every citation fails: the 8 Gi/o rows and the 2
G12/13 rows** (abstracts). Supported: Gq/11, "supports" on GNAQ and GNA11 from both papers (Taboubi 2007, human
keratinocytes, G alpha q/11 siRNA; Yamamoto 2007, mouse ventricular myocytes, anti-Gq/11 antibody), family only on
GNA14 and GNA15. GtoPdb's secondary references, not in the table, are both the human receptor transfected into 1321N1
cells.

**PTGER3** (Gi/o primary 8, Gq/11 secondary 4). **Every citation fails: the 4 Gq/11 rows, on the convention above**
(abstracts). The one second-pathway observation is An 1994: human isoforms in transfected CHO cells, pertussis toxin
"completely blocked the decrease in [cAMP]i, but not the increase in [Ca2+]i"; calcium only, no G protein named,
density not stated. A reader who counts a toxin-insensitive calcium rise would read that line as family-level,
heterologous support. Supported: Gi/o by all four (An, human in CHO; Schwaner 1995, native human HEL membranes, EP1
and EP3 together; Satoh 1999, mouse; Neuschaefer-Rube 1997, rat and a hybrid).

**RXFP2** (Gs primary 2, Gi/o primary 8). Every citation fails: none. Supported: Gs by Halls 2006 ("supports" on GNAS),
Halls 2005, Hsu 2002 and Kumagai 2002 (effector only; Kumagai also in native gubernacular cells); Gi/o by Halls 2006
("supports" on GNAO1, "GalphaoB"; "does not support" on GNAI3) and Kawamura 2004 (native germ cells, "the inhibitory G
protein"). Sudo 2003 is not about this receptor.

**S1PR5** (Gi/o primary 8, G12/13 primary 2). Every citation fails: none. Supported: Gi/o by both papers; **G12/13 by
Malek 2001 alone** ("supports" on GNA12: "activated G(i/o) and G12 but not Gs and G(q/11)"; family only on GNA13). Both
papers are the rat receptor in transfected cells; no native observation, no density, no human receptor.

## 5. GtoPdb transduction entries (second source)

All 13 answered. Where the table's list differs from what GtoPdb cites per mechanism: CHRM2 (secondary refs 17065363,
17392404 absent from the table), CRHR2 (15450949 absent; "So far only conclusively shown for recombinant expression
systems"), GALR2 (9281594 absent; 9578584 wrong), P2RY2 (16186116, 17452627 absent), PTGER3 (19769944 absent), HTR2A
and NPY4R (GtoPdb cites one paper for the secondary family; the table copies the whole list). For ADORA2B, FFAR2,
GPR55, OPN4, RXFP2 and S1PR5 GtoPdb itself cites one list for both families. OPN4's comment: "G protein coupling was
assessed using heterologous expression in HEK293 cells". The full list is in the progress log, step 3.

## 6. Owed

- Full texts not open to the reader: Peralta 1988 (CHRM2 Gq/11 and Gs), An 1994 (PTGER3 Gq/11), Garnovskaya 1995
  (HTR2A Gi/o), Misra 2004 (NPY4R Gq/11), Wittau 2000 (GALR2 G12/13), Malek 2001 and Im 2000 (S1PR5), Linden 1999
  (ADORA2B), Kawamura 2004 (RXFP2; PMC page refused, Europe PMC retry owed).
- The papers GtoPdb cites and the table lacks were read by abstract only and are asserted on no row.
- The unfetched ends of Le Poul 2003 and Brown 2003.
