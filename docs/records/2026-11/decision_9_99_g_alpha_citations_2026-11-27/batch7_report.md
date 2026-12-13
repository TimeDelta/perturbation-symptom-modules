# Decision 9.99 pass, batch 7: ADRA2A, BDKRB2, CASR, CYSLTR1, FZD1, HTR2C, HTR5A, HTR6, OPRK1, P2RY11, PROKR2, SMO, TAAR1

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch7_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch7_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 283, corrected 5, not found 0; the corrections are in the check and are not applied
> here or in `batch7.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch7.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

27 November 2026. Model: Fable 5.2 (`claude-fable-5-2`). Table read: `configs/admitted_receptor_g_alpha_coupling.csv`
in the working tree of that day. Nothing in the repository was edited (`git status --short` empty after the pass), and
nothing is removed or recommended here: section 3 says what each source supports. No measurement on a graph was taken
or is cited, and none is owed by this batch's questions.

Files, all under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/`:
`batch7.csv` (502 lines), `batch7_report.progress.md` (the log, 17 steps),
`batch7_scripts/build_batch7_csv.py` (every verdict, quotation and note), `batch7_pages/` (saved pages, full texts,
GtoPdb JSON, attempt logs).

Abstracts are from PubMed (PubMed connector, 27 November 2026); each paper's DOI is given at its first mention below
and in the `note` column of the table.

## 1. What was read, and how much of it

- **Rows**: 138 table rows over the 13 receptors; 44 receptor-PMID pairs, 44 distinct PMIDs. Every receptor carries
  one citation list on all its rows.
- **Abstracts**: all 44. Every PMID exists. One is on another receptor (section 2).
- **Full text, 9 of 44**: Liao & Homcy 1993 (PMID 8227332, whole), Gohla 1999 (10364236, first 38,838 of 48,386
  characters), Gao & Wang 2006 (16672224, whole), Gao & Wang 2007 (17595165, first 39,852 of 66,713 characters),
  Wang 2005 (15923619, whole), Hurley 1998 (9720796, whole), Monnier 2009 (18826963, whole), Borowsky 2001 (11459929,
  whole), Moises 1994 (7931552, first 38,875 of 82,667 characters). **All but Liao and Moises were read by sentence
  search over the saved text, not line by line**; the search terms are in the log. Liao 1993 and the Moises part were
  returned inline by the Consensus connector and are not saved to disk; the log holds their quotations.
- **Abstract only, 35 of 44.** Three PMC pages are scans with abstract and references only (LaMorte 1993, Liao 1993,
  Conn 1986). Six PMC pages answered a check that the visitor is human and were left unread (Wang 2005, Hurley 1998,
  Qi 2001, Riobo 2006, Grudt 1993, Moises 1994); for three of those the Consensus connector served the text. Europe
  PMC's full-text service timed out or answered HTTP 500 on every request (nine requests, transient, not a refusal).
  The Consensus connector blocked 13 DOIs and holds no text for 4. Publishers: `www.pnas.org` HTTP 403, Wiley HTTP 403
  twice, `molpharm.aspetjournals.org` disallowed by its robots file. Each refusal was respected; the logs are
  `batch7_pages/pmc_attempts_log.txt` and `batch7_pages/publisher_attempts_log.txt`. No address was requested through
  `doi.org`, because batch 5 found that the reader follows a redirect past the target's robots file.
- **GtoPdb** (REST API, HTTP 200 with the environment's key for all 13 targets;
  `batch7_pages/gtopdb_target_<id>_transduction.json`, SHA-256 in `gtopdb_sha256.txt`). No species is annotated on any
  mechanism. I also read the abstracts of the 14 papers GtoPdb cites for these receptors' second families that the
  table does not carry (section 4); nothing is added to anything from them.

**Verdict rule, fixed before the table was built.** *supports*: the paper identifies this row's G alpha gene for this
receptor (subunit-specific antibody, knock-down, reconstitution with the named subunit). *supports the family but not
the gene*: the family is supported (toxin, family-level antibody, or the family's usual effector: cyclase inhibition
for Gi/o, a cyclic AMP rise for Gs, phospholipase C, inositol phosphates or store calcium for Gq/11) without resolving
this gene. *does not support*: the text read states its coupling or signalling findings and they are for another
family, or it states a negative for this family or gene, or it only restates others' coupling as background.
*unread*: the abstract states no coupling or signalling result for the receptor and no full text was obtained. A
"does not support" with `held = abstract` is a statement about the abstract; the full text could differ.

**Effector-level support is weak support**, and the `note` column says so line by line: a cyclic AMP or calcium
response shows an arm exists, not which transducer carries it, which is the point 9.79 made for HRH2. Lines resting on
a channel readout alone (three OPRK1 papers) and on calcium mobilisation alone are flagged in their notes.

**Counts.** Lines: supports 20; supports the family but not the gene 233; does not support 221; not about this
receptor 14; unread 14. Rows: 105 with at least one supporting citation; **29 with every citation failing**; 4 with
two citations failing and the third unread.

**Text addressed to an AI assistant**: none met in any page, abstract or API answer.

## 2. Two things for the session before the per-receptor reading

**A citation on the wrong receptor.** PMID 10422787 on all 14 BDKRB2 rows is Jones et al. 1999, "Molecular
characterisation of cloned bradykinin **B1** receptors from rat and human"
([doi 10.1016/s0014-2999(99)00315-5](https://doi.org/10.1016/s0014-2999(99)00315-5)): "This report describes the
characterisation of cloned rat and human bradykinin B1 receptors in African green monkey kidney fibroblast (Cos-7)
cells" (abstract). B2 appears only as "known bradykinin B1 and B2 receptor ligands". The abstract reports no coupling
for any receptor. GtoPdb lists it (reference 1572) among BDKRB2's transduction references, so the error is upstream of
GPCRdb's sheet.

**Sentences a keyword sweep would misattribute**, as MAS1's precedent warns:
- BDKRB2, LaMorte 1993: the Gi2 result is thrombin's. "These data suggest that thrombin-induced mitogenesis requires
  both Gq and Gi2, whereas bradykinin needs only the former" (abstract).
- BDKRB2, Linder 1990: "Gs alpha" occurs once, about the recombinant Gi proteins being "without effect on adenylyl
  cyclase activity, either in the presence or absence of forskolin or Gs alpha" (abstract), not about a receptor.
- OPRK1, Schoffelmeer 1988: the cyclase result is for mu and delta. "the D-1 DA receptor-stimulated cyclic AMP efflux
  from striatal slices appeared to be inhibited by activation of mu as well as of delta receptors" (abstract); for
  kappa the abstract reports inhibition of dopamine release only.
- PROKR2, Chen 2005: "PKRs have been reported to couple to G(q) and G(i) proteins" (abstract) restates others' work.
- SMO, Kasai 2004: "Galphai has been thought to be responsible for transducing Shh signalling" (abstract) is
  background; the paper's finding is the G12 family.
- CASR, Huang 2004: the opening sentence listing Galphai and Galphaq coupling is background; the paper's own result is
  that the response it studies is independent of both.
- HTR2C, Day 2002: G alpha q is named, but for "5-HT(2)-class receptors", with "5-HT(2A) or 5-HT(2C) receptor mRNA" in
  the neurons (abstract); the receptor is not resolved.

## 3. Per receptor

Rows are named as family (role): genes. "Fails" means every citation on the row has the verdict *does not support* or
*not about this receptor*. Decision 9.99's removal rule applies to such rows; this pass removes nothing, and for each
it says how much of the failing rests on abstracts.

### ADRA2A (10 rows; GtoPdb id 25)

- **Fails**: none.
- **Supported, Gi/o (primary), 8 rows, family level**: Bylund & Ray-Prenger 1989 (PMID 2553931, abstract; native human
  HT29 cells; cyclic AMP attenuation, no G protein named); Jones, Halenda & Bylund 1991 (PMID 1847497, abstract;
  CHO; "Pretreatment with pertussis toxin attenuates inhibition at lower concentrations of epinephrine").
- **Supported, Gs (secondary), 2 rows, family level, by one abstract and weakly**: Jones 1991 reports "potentiation of
  cyclic AMP production by a different (pertussis toxin-insensitive) mechanism" (abstract). **The abstract does not
  name Gs.** Question 2: heterologous (CHO); species of the receptor gene not stated in the abstract; density not
  stated. The other two citations do not support Gs.
- **Unread**: Limbird 1988 (PMID 2840317, [doi 10.1096/fasebj.2.11.2840317](https://doi.org/10.1096/fasebj.2.11.2840317))
  on the 8 Gi/o rows. The abstract of this review names no receptor; Consensus blocked the full text.
- **GtoPdb**: cites the three table PMIDs for Gi/Go only. For Gs it cites Eason et al. 1992 (PMID 1322406, not in the
  table), whose abstract identifies Gs directly ("antisera directed against the carboxyl-terminal portion of Gs alpha
  blocked this functional alpha 2AR.Gs coupling"; CHO, "approximately 5 pmol/mg"), and Proudman et al. 2022 (PMID
  36101495, [doi 10.1002/prp2.1003](https://doi.org/10.1002/prp2.1003)): "For Gs-mediated responses to be observed,
  both a system with high receptor reserve and high agonist intrinsic efficacy were required" (abstract). GtoPdb's own
  comment: "The physiological significance of this mechanism is unknown."

### BDKRB2 (14 rows, all primary; GtoPdb id 42)

- **Fails: Gs (primary): GNAS, GNAL.** Seven citations do not support Gs and the eighth is the B1 paper. Two of the
  seven are on full text: Liao & Homcy 1993 ([doi 10.1172/JCI116818](https://doi.org/10.1172/JCI116818), read whole),
  where the Gq-family, Gi2 and Gi3 antisera together "produced a complete loss of BKR HABS (1.2 +/- 8.9 fmol/mg) and
  nearly abolished all of the bradykinin-stimulated GTPase activity" (Results) in native bovine endothelial cells, and
  Gohla 1999 ([doi 10.1074/jbc.274.25.17901](https://doi.org/10.1074/jbc.274.25.17901), 80% read), whose only cyclic
  AMP assay is a carbachol control. Five are on abstracts (Gutowski 1991, LaMorte 1993, Wilk-Blaszczak 1994, Ewald
  1989, Linder 1990), none of which mentions Gs coupling of a bradykinin receptor. GtoPdb gives the same eight
  references for one mechanism that bundles Gs, Gi/Go and Gq/G11, so it holds no separate source for Gs.
- **Supported, Gq/11, 4 rows**: gene level for GNAQ and GNA11 (Gutowski 1991, antiserum to "the common carboxyl termini
  of alpha q and alpha 11", NG108-15 membranes; LaMorte 1993, GNAQ, antibody microinjection,
  [doi 10.1083/jcb.121.1.91](https://doi.org/10.1083/jcb.121.1.91); Wilk-Blaszczak 1994,
  [doi 10.1016/0896-6273(94)90059-0](https://doi.org/10.1016/0896-6273(94)90059-0); Gohla 1999, G alpha q/G alpha
  11-deficient fibroblasts). No paper separates G alpha q from G alpha 11. GNA14 and GNA15 at family level only; Liao
  1993 places G alpha 15/16 outside what its antiserum detects.
- **Supported, Gi/o, 8 rows**: gene level for GNAI1, GNAI2, GNAI3, GNAO1 (Ewald 1989,
  [doi 10.1016/0896-6273(89)90185-2](https://doi.org/10.1016/0896-6273(89)90185-2), and Linder 1990, reconstitution
  into toxin-treated rat dorsal root ganglion neurons; Liao 1993, Gi2 and Gi3 antisera, native bovine endothelium).
  GNAT1-3 and GNAZ at family level only. **The citations disagree across tissues**: LaMorte 1993 reports a negative
  for Gi2 ("bradykinin needs only the former [Gq]"), and Wilk-Blaszczak 1994 that both bradykinin actions in NG108-15
  cells "are mediated by pertussis toxin-insensitive G proteins".
- **Not about this receptor**: PMID 10422787, all 14 rows (section 2).
- **Unread**: none.
- **A family the table has no row for**: G13. Wilk-Blaszczak 1994, "the inhibition of ICa,V by bradykinin is
  suppressed selectively by intracellular application of antibodies specific for G13" (abstract, native NG108-15);
  Gohla 1999, "B2 ... receptor-mediated stress fiber formation was dependent on Galpha13" (abstract, human B2
  microinjected into mouse fibroblasts).

### CASR (14 rows, all primary; GtoPdb id 54)

- **Fails**: none.
- **Supported, Gq/11, 4 rows, family level, effector only**: Chang 1998
  ([doi 10.1359/jbmr.1998.13.4.570](https://doi.org/10.1359/jbmr.1998.13.4.570); bovine receptor in oocytes, HEK 293,
  COS 7), Kifor 1997 ([doi 10.1359/jbmr.1997.12.5.715](https://doi.org/10.1359/jbmr.1997.12.5.715); bovine parathyroid
  cells and transfected HEK293), Nemeth & Scarpa 1986
  ([doi 10.1016/0014-5793(86)81427-2](https://doi.org/10.1016/0014-5793(86)81427-2); calcium mobilisation only, before
  the receptor was cloned). No citation names a Gq/11 protein.
- **Supported, Gi/o, 8 rows, family level**: Chen 1989 ([doi 10.1210/endo-124-1-233](https://doi.org/10.1210/endo-124-1-233);
  native bovine parathyroid cells; "Pertussis toxin (0.5 microgram/ml) totally blocks the inhibitory effects of Ca2+
  and Mg2+ on cAMP content", abstract; receptor not yet cloned) and Chang 1998 (fall in cyclic AMP, no toxin).
- **Supported, G12/13, 2 rows, family level, one abstract**: Huang 2004
  ([doi 10.1152/ajpcell.00229.2003](https://doi.org/10.1152/ajpcell.00229.2003)): "the CaR couples to Galpha12/13 to
  regulate PLD via a Rho-dependent mechanism" (abstract), by a p115RhoGEF RGS construct that does not separate G12
  from G13, in MDCK cells that "stably overexpress" the receptor; density not stated. **Kifor 1997 attributes the same
  phospholipase D response to protein kinase C** ("CaR-mediated activation of PLD depends largely upon stimulation of
  PKC"), and Huang reports protein kinase C "excluded": the two citations disagree on the mechanism.
- **Unread**: none. All five papers are abstract only.

### CYSLTR1 (12 rows; GtoPdb id 269)

- **Fails: Gi/o (secondary), all 8 rows.** Both citations are GtoPdb's Gq/G11 references. Lynch 1999
  ([doi 10.1038/21658](https://doi.org/10.1038/21658)) reports calcium mobilisation only. Sarau 1999
  ([doi 10.1124/mol.56.3.657](https://doi.org/10.1124/mol.56.3.657)) is an explicit negative: "LTD(4)-induced calcium
  mobilization in HEK-293 cells expressing the CysLT receptor was not affected by pertussis toxin" (abstract). Both
  are abstract only.
- **Supported, Gq/11 (primary), 4 rows, family level, effector only** (calcium mobilisation in transfected cells;
  toxin-insensitive in Sarau).
- **GtoPdb** cites three other papers for Gi/Go, none in the table, all on endogenous receptors in human cells and all
  partial: Capra 2003 (PMID 14518564; differentiated U937; calcium "only partially sensitive to pertussis toxin"),
  Pollock & Creba 1990 (PMID 1964390; U937; "reduced by only 50% by pertussis toxin"), Sjolander 1990 (PMID 2174431;
  Intestine 407; "the influx is regulated by a pertussis toxin-sensitive G-protein, but, the mobilization of Ca2+ is
  not"). Abstracts only; the last two predate the receptor's cloning.

### FZD1 (12 rows, all secondary; GtoPdb id 229)

- **Fails: Gq/11 (secondary): GNA11, one row, by direct negatives on full text.** Gao & Wang 2006
  ([doi 10.1074/jbc.M601112200](https://doi.org/10.1074/jbc.M601112200)): "Expression of constitutively active Q209L
  G alpha 11, in sharp contrast to expression of the G alpha q and G alpha o mutants, had no such effect on CK2
  activity" (Results). Gao & Wang 2007 ([doi 10.1074/jbc.M702106200](https://doi.org/10.1074/jbc.M702106200)):
  "Knockdown of G alpha 11, in contrast, has no effect on Wnt3a to stimulate the IP 5 response" (Results). Gazit 1999
  and Wang 2005 name no G protein. The family is supported through GNAQ; it is this one gene the sources test and
  find negative.
- **Supported, gene level: GNAQ and GNAO1**, by knock-down and constitutively active mutants in both Gao papers.
  GNA14, GNA15 and the other Gi/o genes at family level only. **GNAI2 has a gene-level negative in Gao 2006** ("KD of
  G alpha q or G alpha o, but not G alpha i2, blocks ..."); its row is carried only by Gao 2007's family-level Go
  result.
- **Question 2 (all rows are secondary)**: heterologous throughout. Rat Frizzled-1 in mouse F9 teratocarcinoma cells;
  untransfected F9 cells do not respond. **In Gao 2006 the G-protein experiments were run on a beta2-adrenergic
  receptor/rat Frizzled-1 chimera stimulated with isoproterenol**, not on Frizzled-1 with Wnt; Gao 2007 uses
  full-length rat Frizzled-1 with purified Wnt3a. Both show a functional requirement, not a receptor-G protein assay.
  Density not stated. No human receptor in either.
- **Do not support any row**: Gazit 1999 ([doi 10.1038/sj.onc.1202985](https://doi.org/10.1038/sj.onc.1202985),
  abstract) and Wang 2005 ([doi 10.1128/MCB.25.12.5022-5030.2005](https://doi.org/10.1128/MCB.25.12.5022-5030.2005),
  full text: no occurrence of G protein, G alpha, pertussis, Gq or Go). GtoPdb cites these two only for a mechanism it
  leaves without a transducer ("FZD/beta-catenin signalling").
- **GtoPdb's primary mechanism for FZD1 has an empty transducer field**; the Gi/Go and Gq/G11 annotation is its
  secondary mechanism, citing the two Gao papers. Its comment adds a Go GDP/GTP exchange result "in membranes from
  FZD1 overexpressing mammalian cells" (reference id 25108, not resolved to a PMID and not read).

### HTR2C (12 rows; GtoPdb id 8)

- **Fails**: none.
- **Supported, Gq/11 (primary), 4 rows, family level**: Lucaites 1996
  ([doi 10.1016/0024-3205(96)00423-7](https://doi.org/10.1016/0024-3205(96)00423-7); toxin-insensitive phospholipase
  C); Conn 1986 ([doi 10.1073/pnas.83.11.4086](https://doi.org/10.1073/pnas.83.11.4086); native rat choroid plexus,
  phosphatidylinositol turnover); Day 2002 ([doi 10.1152/jn.00843.2001](https://doi.org/10.1152/jn.00843.2001); G
  alpha q named, receptor not resolved between 5-HT2A and 5-HT2C, so recorded at family level).
- **Supported, Gi/o (secondary), 8 rows, family level, by one abstract**: Lucaites 1996. Question 2: heterologous
  (stably transformed AV12 cells); species of the receptor not stated in the abstract; **density 12 pmol/mg membrane
  protein, and the coupling is absent at low density**: "only the 5-HT2C receptor also coupled to inhibition of
  forskolin-stimulated cAMP production when expressed at high density (12 pmol/mg membrane protein)"; "When expressed
  at low density the 5-HT2C receptor potentiated forskolin-stimulated cAMP production by 2 fold" (abstract). This is
  the density dependence 9.109's caution describes, stated by the authors. The other two citations do not support
  Gi/o. GtoPdb cites the same single paper for Gi/Go.
- **Unread**: none. All three abstract only.

### HTR5A (12 rows; GtoPdb id 10)

- **Fails: Gq/11 (secondary), all 4 rows.** Hurley 1998 ([doi 10.1038/sj.bjp.0701928](https://doi.org/10.1038/sj.bjp.0701928),
  full text read): no calcium, inositol phosphate or phospholipase C measurement, and "Gq" does not occur. Francken
  1998 ([doi 10.1016/s0014-2999(98)00744-4](https://doi.org/10.1016/s0014-2999(98)00744-4), abstract) is an explicit
  negative: "no effect was detected on basal cyclic adenosine monophosphate levels, on intracellular Ca2+
  concentration or arachidonic acid release".
- **Supported, Gi/o (primary), 8 rows, family level**: Francken 1998 ("pertussis toxin pre-treatment abolished
  high-affinity binding, indicating coupling to G proteins of the Gi/Go family") and Hurley 1998 (GTP gamma S binding
  and cyclic AMP inhibition; human receptor in HEK-293 at 2.1 +/- 0.5 pmol/mg; "the data suggest coupling to these
  G-proteins may be weak").
- **GtoPdb** cites the two table PMIDs for Gi/Go only; for Gq/G11 it cites Noda 2003 (PMID 12558985,
  [doi 10.1046/j.1471-4159.2003.01518.x](https://doi.org/10.1046/j.1471-4159.2003.01518.x), not in the table): human
  receptor in rat C6 glioma, where "pretreatment with pertussis toxin" inhibited the calcium-dependent current
  (abstract). A toxin-sensitive IP3 arm is not evidence of Gq/11, which is no pertussis toxin substrate; the abstract
  names no Gq. Abstract only.

### HTR6 (6 rows; GtoPdb id 11)

- **Fails: Gq/11 (secondary), all 4 rows.** The one citation, Zhang 2003
  ([doi 10.1016/s0014-2999(03)01855-7](https://doi.org/10.1016/s0014-2999(03)01855-7), abstract), reports the
  opposite of the rows: calcium signalling "was facilitated by co-transfection of the 5-HT(6) receptor with the
  G(alphaq)/G(alphas) chimera, but not with the 5-HT(6) receptor alone". The calcium readout exists only through "a
  chimeric G-protein, comprising of G(alphaq) with the C-terminal five amino acids from G(alphas)". GtoPdb cites this
  same paper for its secondary Gq/G11 mechanism. Abstract only (Consensus blocked).
- **Supported, Gs (primary), 2 rows, family level**: the same paper ("the native coupling assay to cAMP"; "the
  C-terminal five amino acids of G(alphas) are the major determinant").

### OPRK1 (10 rows; GtoPdb id 318)

- **Fails: G12/13 (secondary): GNA12, GNA13.** None of the eight citations mentions G12, G13 or Rho; all eight are
  GtoPdb's Gi/Go references. Seven are on abstracts and one (Moises 1994) on the first 47% of the full text.
  **GtoPdb's own six references for its secondary "Gi/Go family, G12/G13 family" mechanism do not report G12/13
  either**, by their abstracts: Gi2 and Go (PMID 8863832), Gi1 (7494457), G16 (9572309), Gz (7875310), G beta-gamma
  (10646507), and an effect "independent of G(i)/G(o) proteins" through NHERF-1 (15070904). So no source for the
  G12/13 annotation was found at either level.
- **Supported, Gi/o (primary), 8 rows, family level**: toxin-level in Tallent 1994
  ([doi 10.1016/0306-4522(94)90570-3](https://doi.org/10.1016/0306-4522(94)90570-3); mouse receptor in PC-12) and
  Lawrence & Bidlack 1993 (PMID 8103800; native mouse R1.1 thymoma); cyclase inhibition in Attali & Vogel 1986 (PMID
  2828959) and Konkoy & Childers 1993 ([doi 10.1016/0006-2952(93)90394-c](https://doi.org/10.1016/0006-2952(93)90394-c));
  channel readouts only in Henry 1995 (PMID 7700253), Grudt & Williams 1993
  ([doi 10.1073/pnas.90.23.11429](https://doi.org/10.1073/pnas.90.23.11429)) and Moises 1994
  ([doi 10.1523/JNEUROSCI.14-10-05903.1994](https://doi.org/10.1523/JNEUROSCI.14-10-05903.1994)). No table citation
  resolves a Gi/o gene.
- **Does not support the Gi/o rows**: Schoffelmeer 1988
  ([doi 10.1016/0014-2999(88)90094-5](https://doi.org/10.1016/0014-2999(88)90094-5)); section 2.
- **Unread**: none.

### P2RY11 (6 rows; GtoPdb id 327)

- **Fails**: none.
- **Supported, Gq/11 (primary), 4 rows, and Gs (secondary), 2 rows, both family level, by one abstract**: Qi 2001
  ([doi 10.1038/sj.bjp.0703788](https://doi.org/10.1038/sj.bjp.0703788)). Question 2 for Gs: heterologous (human
  receptor stably in 1321N1 and CHO cells); density not stated in the abstract. The cyclic AMP response is partly
  secondary to phospholipase C by the authors' account: "activation of PKC and intracellular Ca(2+) mobilization as
  consequences of inositol lipid hydrolysis potentiates the capacity of ATP to increase cyclic AMP accumulation", and
  "coupling of hP2Y(11) receptors to adenylyl cyclase in these cell lines is much weaker than coupling to
  phospholipase C" (abstract). Gs is not named. Five routes to the full text were closed.
- **GtoPdb's** other Gs reference, Communi 1999 (PMID 10578132, not in the table), is also recombinant.

### PROKR2 (14 rows; GtoPdb id 336)

- **Fails: Gi/o (secondary), all 8 rows.** Chen 2005 ([doi 10.1124/mol.105.011619](https://doi.org/10.1124/mol.105.011619),
  abstract) only restates others' reports ("PKRs have been reported to couple to G(q) and G(i) proteins"). Monnier
  2009 ([doi 10.1093/hmg/ddn318](https://doi.org/10.1093/hmg/ddn318), full text read) holds neither Gi nor pertussis
  toxin. GtoPdb's Gi/Go reference is Lin 2002 (PMID 11751915, not in the table): native bovine adrenal endothelial
  cells, toxin-sensitive MAPK activation, **the receptor not identified** ("possibly through binding to a G-protein
  coupled receptor", abstract), so not assigned to PKR2 over PKR1.
- **Supported, Gq/11 (primary), 4 rows, family level, calcium only**: Chen 2005 and Monnier 2009 (murine receptor in
  HEK-293; "its ability to activate the Gq protein", the authors' reading of a calcium readout).
- **Supported, Gs (secondary), 2 rows, family level, by one abstract and weakly**: Chen 2005, "PKs not only stimulate
  Ca(2+) mobilization but also induce cAMP accumulation in PKR-expressing cells". Question 2: heterologous; species
  and cell line not stated in the abstract; density not stated; Gs not named, and the sentence does not say which PKR.
  Full text closed (robots file; Consensus blocked).
- **Unread**: none.

### SMO (10 rows, all primary; GtoPdb id 239)

- **Fails**: none.
- **Supported, Gi/o, 8 rows, family level, one abstract**: Riobo 2006
  ([doi 10.1073/pnas.0600880103](https://doi.org/10.1073/pnas.0600880103)): Smo "activates all members of the G(i)
  family". The abstract does not list the members tested, so no gene is read off it. Full text closed by five routes.
- **Supported, G12/13, 2 rows, family level, one abstract, and contradicted by the row's other citation**: Kasai 2004
  ([doi 10.1111/j.1356-9597.2004.00701.x](https://doi.org/10.1111/j.1356-9597.2004.00701.x)): "the G12 family of
  heterotrimeric G proteins and the small GTPase RhoA are involved in Shh/Smo-mediated cellular responses". Riobo
  2006: Smo "does not activate members of the G(s), G(q), and G(12) families". GtoPdb cites both papers for one
  bundled "Gi/Go family, G12/G13 family" mechanism. The disagreement is recorded, not settled, here.
- **Unread**: none; both abstract only.

### TAAR1 (6 rows; GtoPdb id 364)

- **Fails**: none strictly. **Gq/11 (secondary), 4 rows: two citations fail and the third is unread.** Borowsky 2001
  ([doi 10.1073/pnas.151105198](https://doi.org/10.1073/pnas.151105198), full text read) has no calcium, inositol
  phosphate or Gq result for TA1; Bunzow 2001 ([doi 10.1124/mol.60.6.1181](https://doi.org/10.1124/mol.60.6.1181),
  abstract) reports cyclic AMP only. GtoPdb gives **no reference** for its secondary Gq/G11 mechanism and describes it
  as an assay device: "RD-HGA16 cells express the promiscuous Gq protein G alpha16 that allows the coupling of TA1 to
  the mobilisation of intracellular calcium".
- **Supported, Gs (primary), 2 rows, family level**: Borowsky 2001, "TA1 couples to the stimulation of adenylate
  cyclase through a G alpha s G protein" (Discussion), inferred from cyclic AMP in oocytes and COS-7 cells
  ("presumably", "likely"); Bunzow 2001, rat receptor, cyclic AMP.
- **Unread**: Lindemann 2005 ([doi 10.1016/j.ygeno.2004.11.010](https://doi.org/10.1016/j.ygeno.2004.11.010)) on all
  6 rows. Its abstract is gene identification and nomenclature with no signalling result; Consensus blocked the full
  text and there is no PMC copy.

## 4. The rows every citation fails, in one place

| Receptor | Rows | Role | How the citations fail | Held |
| --- | --- | --- | --- | --- |
| BDKRB2 | Gs: GNAS, GNAL | primary | 7 report other families, 1 is a B1 paper | 2 full text, 6 abstract |
| CYSLTR1 | Gi/o: all 8 | secondary | 1 calcium only, 1 pertussis-toxin negative | 2 abstract |
| FZD1 | Gq/11: GNA11 | secondary | 2 direct negatives for G alpha 11, 2 name no G protein | 3 full text, 1 abstract |
| HTR5A | Gq/11: all 4 | secondary | 1 has no Gq/11 measurement, 1 calcium negative | 1 full text, 1 abstract |
| HTR6 | Gq/11: all 4 | secondary | the sole citation reports no calcium signal without a chimeric G protein | 1 abstract |
| OPRK1 | G12/13: GNA12, GNA13 | secondary | all 8 report Gi/o effects only | 1 full text (47%), 7 abstract |
| PROKR2 | Gi/o: all 8 | secondary | 1 restates others, 1 holds nothing on Gi | 1 full text, 1 abstract |

29 rows over 7 receptors. For CYSLTR1, HTR5A and PROKR2, GtoPdb cites other papers for the failing family (section 3);
for HTR6 it cites the same failing paper; for OPRK1 its own references do not report the family; for BDKRB2 it holds
no separate reference.

## 5. Owed

- **Full texts not obtained**, where a verdict rests on an abstract and could change: Jones 1991 (ADRA2A Gs; no DOI,
  no PMC); Lucaites 1996 (HTR2C Gi/o; species and the low density figure); Qi 2001 (P2RY11 Gs; density, whether Gs is
  identified); Chen 2005 (PROKR2 Gs and Gi/o); Riobo 2006 and Kasai 2004 (SMO; which Gi members, the system, and the
  G12 disagreement); Zhang 2003 (HTR6); Sarau 1999 and Lynch 1999 (CYSLTR1); Francken 1998 (HTR5A); Huang 2004 (CASR
  G12/13); the five BDKRB2 abstracts behind the Gs verdict. The owner could supply these, as for Hill 1997 and Zhu
  1994.
- **Unread**: Limbird 1988 and Lindemann 2005.
- **Partial full texts**: Gao 2007 (last 40%), Gohla 1999 (last 20%), Moises 1994 (last 53%).
- **Europe PMC** full text for PMC1567926, PMC1572546, PMC47996, PMC6577010, PMC1140585: transient failures only, to
  be requested again on the same host.
- **GtoPdb reference id 25108** (FZD1, Go GDP/GTP exchange) and the CYSLTR1 comment's reference ids 20917 and
  20922-20933 were not resolved to PMIDs or read.
- No source checked here states a receptor density in a human tissue for any second family, which is what 9.109's
  readmission rule for HRH2 asks for.
