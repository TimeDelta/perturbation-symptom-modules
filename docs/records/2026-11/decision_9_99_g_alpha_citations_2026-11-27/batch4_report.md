# Decision 9.99 pass, batch 4: ADRA2B, BDKRB1, CNR1, GNRHR, GPR17, GPR39, HTR4, MAS1, MRGPRD, QRFPR, SUCNR1, TACR1, VIPR1

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch4_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch4_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 223, corrected 0, not found 0; the corrections are in the check and are not applied
> here or in `batch4.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch4.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

27 November 2026. Research pass on Fable 5.2 (claude-fable-5-2). Nothing in the repository was edited and no row was
removed. The table read is the committed `configs/admitted_receptor_g_alpha_coupling.csv` in the checkout on this date.
No graph measurement was taken or needed; none is owed on v5 by this batch.

Files: `batch4.csv` (420 lines, one per table row and PMID), `batch4_scripts/build_batch4_csv.py` (every verdict and
quotation), `batch4_report.progress.md` (step log), `batch4_pages/` (saved pages, GtoPdb JSON, attempt logs).

## 1. What was read, and how far

- 136 table rows, 44 receptor-PMID pairs (43 distinct papers plus one broken PMID).
- Abstracts: all 44, through the PubMed connector (according to PubMed; DOIs are in the progress log and the CSV notes).
- Full text: 6 of 44. Crozier 2007 (17442834), Ciana 2006 (16990797) and Buccioni 2011 (21773766) from their PMC pages;
  Jiang 2003 (12714592) whole, Fukusumi 2003 (12960173) first 39,180 of 46,381 characters and Holst 2004 (15383539)
  first 39,274 of 74,628 characters through the Consensus connector (3 credits charged; a fourth request returned no
  text and was not charged). The other 38 are held by abstract only, so **every "does not support" on them is a
  reading of the abstract**, as the MAS1 reading of 2 November 2026 was.
- Second source: GtoPdb's REST API answered HTTP 200 with the environment's key for all 13 transduction entries and for
  16 reference lookups (saved as JSON).
- Refusals, respected: PMC pages for PMC525583, PMC1917575, PMC6793808 (check that the visitor is human);
  journals.physiology.org, www.jbc.org and www.nature.com (robots file). Europe PMC's full-text service answered HTTP
  500/503 (busy, not a refusal) for eight PMC ids, twice for three of them; a retry is owed.
- No text addressed to an AI assistant was met on any page.
- Preprints: none cited.

A convention used in the verdicts: where a paper shows the family's canonical effector response (cyclase inhibition or
stimulation, inositol phosphates) and neither names nor tests a G protein, the line reads "supports the family but not
the gene" and its note says "effector only". Whether effector-only evidence meets row 9.99's standard is not decided
here. A calcium rise alone is not counted as identifying a family.

## 2. Counts

| verdict | lines |
| --- | --- |
| supports | 6 |
| supports the family but not the gene | 220 |
| does not support | 162 |
| not about this receptor | 12 |
| unread | 20 |

By table row (136): 96 have at least one supporting citation; **36 have every citation failing**; 4 are pending on one
unread paper.

## 3. Broken references

1. **MRGPRD, PMID 15037631, on all 12 rows: the PMID is another paper.** PubMed's record is Qi X, Tang J, Pramanik R,
   et al., "p38 MAPK activation selectively induces cell death in K-ras-mutated human colon cancer cells through
   regulation of vitamin D receptor", J Biol Chem 279(21):22138-44, doi:10.1074/jbc.M313964200. No GPCR is in it.
   GtoPdb's own entry for target 152 carries the same PMID with the authors "Qi X, Tang J, Pramanik R,", so the error
   is GtoPdb's and GPCRdb and the table inherited it. The paper meant is almost certainly **PMID 15037633**, Shinohara
   et al. 2004, J Biol Chem 279:23559-64, doi:10.1074/jbc.M314240200: same journal, same e-publication day (22 March
   2004), PMIDs two apart, and Crozier 2007 cites it for exactly this coupling ("thus suggesting coupling to G q and
   G i proteins (Shinohara et al., 2004)", Introduction). Its abstract: "beta-alanine decreased forskolin-stimulated
   cAMP production in cells expressing TGR7, suggesting that TGR7 couples with G proteins Gq and Gi" (CHO cells; human,
   rat and mouse receptors; abstract only, no PMC copy).
2. **GPR17, PMID 16990797 (Ciana 2006), on the Gq/11 rows: GtoPdb lists it under Gq/G11, but the string "Gq" does not
   occur in the article** (full text). The calcium response is attributed to Gi: "likely via Gi-protein beta gamma
   subunits" (Results).
3. **GPR39, PMID 15383539 (Holst 2004), on the Gs rows: the paper argues against Gs.** "Because there is no
   indication that these receptors couple through Gs and cAMP, it is likely that the CRE activation is mediated
   through a Gq pathway" (Discussion). GtoPdb's own comment credits Gs to two other papers (16284174, 16959833) while
   listing only this one as the mechanism's reference.
4. **SUCNR1, PMIDs 23770096 and 26386312, on the Gq/11 rows: GtoPdb itself cites both as failures to confirm Gq/11**
   ("Several authors were unable to confirm the activation of the Gq/G11 in transfected HEK293 cells"). Sundstrom
   2013's abstract: "couples exclusively through the Galpha i pathway".
5. **MAS1: GtoPdb's Gi statement has no reference at all** ("Transducer Gi is linked to the effector cAMP
   inhibition."); the entry's one mechanism reference is Zhang 2011, which reports Gq only.
6. Sentences a keyword sweep would misattribute: Buccioni 2011's only "G alpha q" sentence is about P2Y1, 2, 4, 6 and
   11, not GPR17; Maillet 2003 links 5-HT4 to Rac through cAMP, Epac1 and Rap1, not through G12/13; Laniyonu 1988's
   cyclic AMP result for tachykinins is pertussis-toxin-sensitive inhibition, not stimulation; Van Rampelbergh 1997
   (GtoPdb's VIPR1 secondary ref) assigns Gq to the PACAP I receptor and Gi/Go to the VIP1 receptor, "respectively".

## 4. Per receptor

Rows are named by family; gene lists are in `batch4.csv`.

### ADRA2B (10 rows; 2553931, 2840317)
- **Every citation fails: Gs secondary, GNAS and GNAL (2 rows).** Bylund 1989 measures only "attenuation of the cyclic
  AMP accumulation"; Limbird 1988 is a review of receptors "linked to inhibition of adenylate cyclase". Both abstract
  only. GtoPdb cites both for Gi/Go only; its Gs refs are 1322406 and 36101495, neither in the table.
- Supported: Gi/o primary (8 rows) by Bylund 1989, family only, effector only, in NG108 cells (mouse x rat, native
  alpha-2B), not human. Limbird 1988 is **unread** for these rows: its abstract names no receptor and no full text is
  open.
- Question 2, from GtoPdb's Gs refs (not table citations): heterologous only. Eason 1992 (abstract): "membranes from
  transfected CHO cells", "approximately 5 pmol/mg", Gs stimulation weakest for alpha2C2 (21.8%). Proudman 2022 (full
  text): CHO, human receptor, "likely due to its high expression of alpha2B-adrenoceptors (13 102 fmoL/mg protein)",
  and "both (1) system high receptor reserve and (2) agonist high intrinsic efficacy are required for alpha2-Gs-
  mediated responses to be observed"; an alpha2A line at 121 fmol/mg "had no Gs-stimulatory response at all". GtoPdb:
  "The physiological significance of this mechanism is unknown."

### BDKRB1 (12 rows; 9111052)
- No row fails. Austin 1997 (abstract) supports both families: "specific coupling of the receptor to Galphaq/11 and
  Galphai1,2". Gene level: GNAQ, GNA11, GNAI1, GNAI2 named (as unseparated pairs); the other 8 genes family only.
- System for both families: heterologous only, human receptor in CHO, "38 fmol/mg protein (approximately 40,000
  receptors/cell)". No native observation in the citation. Full text refused (jbc.org robots).

### CNR1 (10 rows; 11 PMIDs)
- **Every citation fails: Gs secondary, GNAS and GNAL (2 rows).** None of the 11 abstracts reports cyclase stimulation
  or Gs. GtoPdb's Gs refs are 9751186 and 9204917, neither in the table.
- Supported: Gi/o primary (8 rows) by 9 of 11, family only (pertussis toxin or "Gi/o"): 2869405, 1315042, 8781498,
  10362691, 7472417, 9242259, 7775459; effector only 1902257, 7777206. Failing on these rows too: 8954083 (a calcium
  transient, no G protein) and 7556170 (an mRNA distribution study).
- Question 2, from GtoPdb's Gs refs: Glass & Felder 1997 (abstract) is native and heterologous, rat striatal neurons
  in primary culture and CHO cells, where pertussis toxin "unmasked a cannabinoid receptor-mediated stimulatory effect
  on cAMP accumulation", "suggesting that this response was mediated through a Gs-type G-protein"; density not stated.
  Rhee 1998 (abstract) is COS cotransfection with cyclase isozymes and does not attribute the stimulation to Gs.

### GNRHR (12 rows; 8898346, 8058044)
- **Every citation fails: Gi/o secondary, all 8 rows.** Poulin 1996 names no G protein; Shah & Milligan 1994 reports
  the inhibitory G protein "not altered by agonist treatment". Both abstract only. GtoPdb cites both for Gq/11 only;
  its Gi ref is the review 15082521 (Millar 2004), not in the table, with the comment "GnRH receptor coupling to Gi
  has been demonstrated in several cancer cells, but also in rat pituitary cells."
- Supported: Gq/11 primary (4 rows). Shah & Milligan 1994 resolves GNAQ and GNA11 ("interact functionally with both
  Gq alpha and G11 alpha in alpha T3-1 cells"); GNA14 and GNA15 family only. Native, mouse gonadotrope line.

### GPR17 (12 rows; 21773766, 16990797, 19625605)
- No row fails every citation, but the Gq/11 secondary rows (4) rest on **one abstract sentence**: Pugliese 2009,
  "GPR17 coupled to Gi and, to a lesser extent, Gq proteins." Heterologous (human long isoform in 1321N1 cells);
  density and method not in the abstract; full text refused (robots). The other two citations fail on these rows on
  full text (section 3, items 2 and 6).
- Supported: Gi/o primary (8 rows) by all three, family only, all heterologous.

### GPR39 (8 rows; 15383539)
- **Every citation fails: Gs secondary, GNAS and GNAL (2 rows)**, on full text (section 3, item 3).
- Supported: Gq/11 primary (4 rows), family only, inositol phosphates in transiently transfected COS-7. G12/13
  secondary (2 rows), family only and by inference: "Y-27632 decreased the basal GPR39-mediated SRE activity by ~60%",
  "indicating that G12/13 is involved"; the abstract's wording is "in part, possibly".
- Question 2: G12/13 is heterologous only (human receptor, transiently transfected HEK293, a reporter gene), density
  not stated. Gs, per GtoPdb's comment, comes from 16284174 and 16959833 (Holst 2007 abstract: Zn2+ stimulated "cAMP
  production" "in GPR39-expressing cells as opposed to mock-transfected cells"), heterologous.

### HTR4 (4 rows; 7 PMIDs)
- **Every citation fails: G12/13 secondary, GNA12 and GNA13 (2 rows).** All seven are GtoPdb's Gs references; none
  mentions G12/13. Abstract only.
- Supported: Gs primary (2 rows) by 6 of 7, family only: effector only in native tissue (2849052, 2314390, 1319906,
  2169944 and 1311410, the last two human atrium) and by statement in 12819788. Torres 1994 (7965722) fails here too:
  an antagonist-potency study with no cAMP or G-protein statement in its truncated abstract.
- Question 2, from GtoPdb's ref 11923294 (Ponimaskin 2002, abstract; not in the table): heterologous only, "reconstitution
  of 5-HT(4(a)) receptor with different G proteins in Spodoptera frugiperda (Sf.9) cells" and transfected mammalian
  cells; species and density not in the abstract. It names G13 only, and GtoPdb's comment says "but not G12".

### MAS1 (12 rows; 22003054), continued from the addition of 2 November 2026
- **Every citation fails: Gi/o primary, all 8 rows** (already recorded on 2 November; unchanged).
- Supported: Gq/11 primary (4 rows), family only, transfected (already recorded).
- New: the GtoPdb entry (target 150) the addition named as the next step was read. It holds one mechanism, "Gi/Go
  family, Gq/G11 family", with Zhang 2011 as its only reference. Its Gq/11 statement rests on Canals 2006 (PMID
  16611642, abstract read): HEK293 cells with inducible MAS, "constitutive loading of [35S]guanosine 5'-O-
  (thiotriphosphate) onto the phospholipase Cbeta-linked G protein Galpha(11)" and blockade by YM-254890, so
  heterologous, and gene-resolved for GNA11. Its Gi statement has no reference. It adds "no G protein activation by
  MAS is observed upon stimulation with angiotensin-(1-7)".
- New: one candidate Gi/o source, in neither the table nor GtoPdb: Burghi et al. 2019 (PMID 30853914, Front Pharmacol,
  PMC6395383), "receptor coupling to G alpha i-adenylyl cyclase signaling pathway" in "MasR transfected cells"
  (abstract only; cell type, species and density not in the abstract).
- Still owed: the primary papers behind Karnik p. 744. The pinned PDF is not on this machine, so its reference list
  could not be read here.

### MRGPRD (12 rows; 17442834, 15037631)
- No row fails every citation; **15037631 is a broken reference on all 12** (section 3, item 1).
- Supported by Crozier 2007 (full text), family only: Gi/o by pertussis toxin in native rat DRG neurons ("couples
  predominantly to G i/o proteins"); Gq/11 by PLC inhibitors in transfected CHO cells, with only "a modest but
  significant effect" in the neurons. The receptor is rat throughout; density not stated.

### QRFPR (12 rows; 12960173, 12714592)
- No row fails. Fukusumi 2003 supports both families, family only: "These results suggest that AQ27 couples to G
  proteins, that is Gi/o and Gq, in CHO cells". Jiang 2003 supports Gq/11 only ("probably couples to Gq") and fails on
  the Gi/o rows (a pertussis-toxin negative on calcium).
- System: heterologous only, human receptor; CHO at "0.51 pmol mg-1 of protein" (Fukusumi), HEK293SFM transient
  (Jiang). So the Gi/o rows rest on one cAMP result in one transfected line, with no toxin.

### SUCNR1 (12 rows; 26386312, 15141213, 23770096)
- **Pending, not yet failing: Gq/11 secondary (4 rows).** Two of three citations fail (section 3, item 4); the third,
  He 2004 (15141213), is **unread**: its abstract has no coupling statement and no full text is open (no PMC copy;
  nature.com robots). It is the only paper GtoPdb cites for the Gq/G11 mechanism.
- Supported: Gi/o primary (8 rows) by 23770096 and 26386312, family only, heterologous (HEK293).
- Question 2 for Gq/11: what is held says heterologous HEK293 and against the coupling; GtoPdb: "the Phospholipase
  C-beta activation by Succinate receptor was mediated by G beta gamma".

### TACR1 (6 rows; 5 PMIDs)
- No row fails. Gq/11 (4 rows): all five, family only (effector only, except Martini 2002's statement). Gs (2 rows):
  two of five, family only, both heterologous: Nakajima 1992 (transfected CHO, "stimulation in both
  phosphatidylinositol (PI) hydrolysis and cyclic AMP formation", cAMP about tenfold less potent, Gs not named) and
  Martini 2002 (COS, "the normal Gq/G11 and Gs pathways"). Failing on the Gs rows: 20504688, 8903968 and 2461321 (the
  native-tissue paper, which reports cAMP inhibition).
- Both families are primary in the table. For Gs: heterologous only, species and density not in the abstracts.

### VIPR1 (14 rows; 8390245, 8074647, 208077, 8791009)
- **Every citation fails: Gi/o secondary (8 rows) and Gq/11 secondary (4 rows).** All four are GtoPdb's Gs references.
  Only Sreedharan 1994 reports a second pathway, a calcium rise with no G protein named, at "about 10(6) HVRs per
  cell" in transfectants and also in native HT29 cells. Abstract only.
- Supported: Gs primary (2 rows) by all four, family only, effector only (cAMP).
- Question 2, from GtoPdb's secondary refs (8993443, 9223629, 11353814; not in the table): heterologous. Van
  Rampelbergh 1997 (abstract): transfected CHO, "The maximal stimulation depended on the number of receptor
  expressed", Gi/Go for the VIP1 receptor. MacKenzie 1996 has no abstract in PubMed (title: COS 7 cells, pertussis
  toxin-sensitive). McCulloch 2001 is phospholipase D through ARF, not a G alpha. **None of the three abstracts
  supports Gq/11 for VIPR1.**

## 5. Rows every citation fails (decision 9.99's removal rule applies; nothing was removed)

| receptor | family, role | genes | basis |
| --- | --- | --- | --- |
| ADRA2B | Gs, secondary | GNAS, GNAL | abstracts |
| CNR1 | Gs, secondary | GNAS, GNAL | abstracts |
| GNRHR | Gi/o, secondary | all 8 | abstracts |
| GPR39 | Gs, secondary | GNAS, GNAL | full text |
| HTR4 | G12/13, secondary | GNA12, GNA13 | abstracts |
| MAS1 | Gi/o, primary | all 8 | abstract (recorded 2 November 2026) |
| VIPR1 | Gi/o, secondary | all 8 | abstracts |
| VIPR1 | Gq/11, secondary | all 4 | abstracts |

36 rows over 7 receptors. For ADRA2B, CNR1, GNRHR, HTR4 and VIPR1 the cause is the HRH2 defect exactly: GtoPdb holds
separate references for the second family, and the table carries the primary family's list on every row. Those other
references exist and were read by abstract (section 4); what each supports is stated there.

## 6. Unread

Two papers, 20 lines: Limbird 1988 (2840317) on ADRA2B's 8 Gi/o rows, and He 2004 (15141213) on SUCNR1's 12 rows.
Reasons are in section 4. Also not read in full: 36 further papers held by abstract only.

## 7. Owed

- Full text of He 2004 (Nature 429:188-93); SUCNR1's Gq/11 rows turn on it.
- Full text of Pugliese 2009 (Am J Physiol Cell Physiol 297:C1028-40); GPR17's Gq/11 rows rest on its abstract.
- A retry of Europe PMC's full-text service for PMC525583, PMC1917575, PMC6793808, PMC3259865.
- The Karnik 2017 reference list for MAS1 (the pinned PDF is not on this machine).
- No measurement on graph v5 is needed by any question here.
