# Decision 9.99 pass, batch 2: ADGRG1, ADRB1, CXCR1, FZD6, GPR6, GRM1, LPAR4, MRGPRX2, OPRM1, OXTR, PTAFR, PTGER4, S1PR3

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch2_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch2_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 271, corrected 32, not found 0; the corrections are in the check and are not applied
> here or in `batch2.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch2.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

Research pass on Fable 5.2 (claude-fable-5-2), 27 November 2026. Nothing in the repository was edited and nothing is
removed by this pass. The table read is `configs/admitted_receptor_g_alpha_coupling.csv` as it stands in the working
tree on 27 November 2026: 152 rows for these 13 receptors, 45 receptor-PMID pairs, 534 row-PMID lines in
`batch2.csv`. Every verdict, quotation and note is in `batch2_scripts/build_batch2_csv.py`, which writes the CSV.
The step-by-step record is `batch2_report.progress.md`.

No question in this pass needs a measurement on a graph, so no v5 measurement is owed and release v0.4 was not used.

Abstracts were read through the PubMed connector (according to PubMed; DOIs are listed in section 5).

## 1. What was read, and how far

| held | receptor-PMID pairs | which |
| --- | --- | --- |
| full text | 7 | 23001883 (PubMed connector, PMC3538897); 12574419, 10323586, 12496346 (PMC pages, saved); 22570732 (Europe PMC XML, saved); 12724320, 10488065 (Consensus connector, by DOI) |
| abstract only | 37 | every other pair but one |
| nothing (no abstract, no full text) | 1 | 6143332 (ADRB1) |

**Refusals, respected and not worked around** (log: `batch2_pages/publisher_attempts_log.txt`):
`www.jbc.org`, `pharmrev.aspetjournals.org`, `molpharm.aspetjournals.org`, `journals.physiology.org` and
`europepmc.org/articles/...?pdf=render` by their robots files; `pmc.ncbi.nlm.nih.gov` by a check that the visitor is
human for PMC1565838, PMC3150909, PMC46446, PMC39966 and PMC298884 (it served PMC6741930, PMC140949, PMC1565931 and
PMC6576891, the last holding only the abstract of a scanned article); HTTP 403 from `journals.biologists.com`,
`www.jneurosci.org`, `www.pnas.org`, `febs.onlinelibrary.wiley.com`, `physoc.onlinelibrary.wiley.com`,
`journals.aai.org` and `www.sciencedirect.com`. The PubMed connector returned "PMC sent no full text" for nine of the
ten PMC ids asked. Europe PMC's `fullTextXML` timed out for the two non-open-access ids tried (transient, not a
refusal) and served the one open-access article. Second sources were tried for each paper before it was left at
abstract level; the routes are named in each line's note.

**Verdict rule used.** A primary paper whose abstract is silent on a row's family is "does not support", held
"abstract", with the note saying it is an abstract-level verdict; row 9.99 read Zhang et al. 2011 that way for MAS1.
A review whose abstract does not describe transduction, and whose full text could not be read, is "unread", because
a review's abstract is not a summary of what it holds. A paper with no abstract and no open full text is "unread".

**Text addressed to an AI assistant.** None on any page read. The PubMed connector's responses carry a notice
addressed to the tool's user requiring attribution to PubMed and DOI links; it is reported here and nothing else was
done on it beyond citing the source.

## 2. Counts

Lines of `batch2.csv` (one per table row and PMID), 534:

| verdict | lines |
| --- | --- |
| supports | 18 |
| supports the family but not the gene | 196 |
| does not support | 224 |
| not about this receptor | 22 |
| unread | 74 |

Table rows, 152:

| outcome for the row | rows |
| --- | --- |
| at least one citation supports it at gene level | 12 |
| at least one citation supports the family, none the gene | 72 |
| **every citation fails**, all read in full text | 14 (LPAR4) |
| **every citation fails**, at abstract level for at least one citation | 32 (FZD6 12, GPR6 8, OPRM1 4, PTGER4 8) |
| no citation supports it and at least one is unread | 22 (ADRB1 8, GRM1 14) |

## 3. GtoPdb as a second source

The REST API answered HTTP 200 for all 13 targets with the environment's key (no "API key is missing"), 27 November
2026; saved as `batch2_pages/gtopdb_<id>_transduction.json`, hashes in `batch2_pages/gtopdb_fetch_log.txt`.

**What it shows about the table's citation column.** GtoPdb keeps one reference list per transduction record, and a
receptor's primary and secondary records carry different lists. The table's `primary_pubmed_id` is the primary
record's list on every row, so each secondary row here carries the primary record's papers and not the papers GtoPdb
cites for it:

| receptor (target id) | GtoPdb primary record: transducers, refs | GtoPdb secondary record: transducers, refs | in the table? |
| --- | --- | --- | --- |
| ADGRG1 (186) | Gq/11, G12/13; 21768377, 23001883. Comment: "The downstream effectors of Gq/11 are unknown" | no transducer; 23001883 | primary list on all rows |
| ADRB1 (28) | Gs; 12106601, 6143332 | Gi/o; **14711933, 29167435** | secondary refs absent |
| CXCR1 (68) | Gi/o; 9915816, 10188995, 12627953 | Gq/11; 10188995, **8692878** | 8692878 absent |
| FZD6 (234) | Gi/o, Gq/11, G protein independent; 16936075. Comment cites references 25108, 24857, 14341 | Gi/o; **21128903** ("GTPgammaS-binding") | absent |
| GPR6 (85) | Gs, Gi/o; 12574419, 19059244 | none | same |
| GRM1 (289) | Gq/11; 9974152, 9131252, 19112153, 7623957 | Gs, Gi/o, G protein independent; the same four reviews. Comment: "Activation of the mGlu1 triggers the PTX-sensitive Gi/o signaling pathway in transfected cell lines, but its physiological role is unclear"; "Stimulation of adenylyl cyclase via mGlu1 has been reported in transfected cell lines ... and suggested in neuronal cells" | same |
| LPAR4 (94) | Gs, Gi/o, Gq/11, G12/13; 12724320. Comment cites references 11924, 11930 | none | same |
| MRGPRX2 (157) | Gi/o, Gq/11; 15823563, 12915402, 16979137 | none | same |
| OPRM1 (319) | Gi/o; the 17 PMIDs | Gq/11; **12077485, 9572309**. Comment: "G16 couples to the mu opioid receptor and activates PLC." | secondary refs absent |
| OXTR (369) | Gi/o, Gq/11; 10795906, 9575824 | Gi/o; 9575824, **9176188** | 9176188 absent |
| PTAFR (334) | Gi/o, Gq/11, G protein independent; the 5 PMIDs. Comment: "Other=Janus kinase/STAT" | none | same |
| PTGER4 (343) | Gs; 9013884 | Gi/o; **12566441, 15855407, 22002714, 22012553**. Comment: "A second EP4 signaling pathway is PI3K dependent via G protein Gi activation." | secondary refs absent |
| S1PR3 (277) | Gi/o, Gq/11, G12/13; 10383399, 10488065 | none | same |

The papers in bold were **not read** in this pass: the task was the table's own citations. They are the candidate
sources for the ADRB1, OPRM1 and PTGER4 secondary rows, whose present citations do not support them (section 4).
GtoPdb's `Reference id` numbers inside comments are its internal ids, not PMIDs, and were not resolved.

## 4. Per receptor

Species and system are as the source states them. "Abstract level" means the paper's full text was not read.

### ADGRG1 (GPR56). G12/13 primary, Gq/11 primary; 21768377 | 23001883

- **Supported.** G12/13 (GNA12, GNA13): both papers. Luo et al. 2011, abstract: "GPR56 couples to the
  Galpha(12/13) family of G proteins and activates RhoA pathway upon ligand binding." Singer et al. 2013 (review,
  full text, section "Collagen III mediated GPR56 signaling"): "the expression of the dominant negative mutant of
  Galpha13 blunted the activation of RhoA by recombinant collagen III [58]", in "NIH 3T3 as host cells that express
  an abundance of endogenous GPR56" (mouse cell line, endogenous receptor; density not stated). GNA13 at gene level,
  GNA12 at family level; the review's wording is "likely couples".
- **Supported only weakly.** Gq/11 (4 rows): 21768377's abstract is silent. 23001883's only Gq/11 statement is the
  legend of its Fig. 5b, "GPR56/CD81/Galphaq/11 signaling complex ... (adapted from [81])": a physical complex
  reported secondhand, with no agonist-driven activation, no effector, no system or species given in the review.
  Recorded as "supports the family but not the gene" with that qualification. GtoPdb's own comment: "The downstream
  effectors of Gq/11 are unknown". The primary paper behind the legend (the review's reference 81) is not in the
  table and was not read.
- **Every citation fails:** none. **Unread:** none.

### ADRB1. Gs primary, Gi/o secondary; 12106601 | 6143332

- **Supported.** Gs: Wenzel-Seifert et al. 2002, abstract: "we analyzed coupling of the Gly389-beta1AR to the
  G(s(alpha)) splice variants Gs(alpha)L and Gs(alpha)S using beta1AR-Gs(alpha) fusion proteins expressed in Sf9
  cells". Human receptor, heterologous, transducer fused to the receptor. GNAS at gene level (that Gs-alpha L and S
  are GNAS products is this pass's statement, without a quotation); GNAL at family level.
- **Gi/o secondary (8 rows): no citation supports them, and one is unread.** 12106601 is about Gs-alpha fusion
  proteins and its abstract is silent on Gi/o (abstract level). 6143332 (Stiles, Caron, Lefkowitz 1984, Physiol Rev
  64:661-743) is **unread**: PubMed holds no abstract, there is no PMC or Europe PMC copy, and
  `journals.physiology.org` is closed by its robots file. Question 2 (native or heterologous, species, density)
  cannot be answered from either. GtoPdb cites 14711933 and 29167435 for Gi/o, neither in the table.

### CXCR1. Gi/o primary, Gq/11 secondary; 9915816 | 10188995 | 12627953

- **Supported.** Gi/o, family level, by all three, all heterologous: HEK293 ("the Gi-coupled receptor for
  interleukin-8, CXCR1", pertussis toxin; 9915816), recombinant CHO ("inhibited by pertussis toxin (PTX),
  suggesting coupling to a Gi/Go protein"; 10188995), transfected RBL cells ("in a G(alpha)i-dependent manner";
  12627953). No Gi/o gene is resolved in any abstract.
- **Gq/11 secondary (4 rows): supported by one citation of three.** Hall et al. 1999 (10188995), abstract: "the
  calcium mobilization induced by IL-8 at CXCR1 was not fully inhibited by PTX, suggesting an interaction with a
  G-protein of the Gq family." **Question 2:** heterologous (recombinant CHO cells, HA-tagged receptor); species of
  the receptor and receptor density are **not stated in the abstract**, and the full text was refused by every route
  (connector, Europe PMC render, PMC page). It is an inference from incomplete toxin block; no Gq/11 protein was
  measured. 12627953 is silent on Gq/11.
- **Trap, 9915816.** It contains "Galphaqz5", a Gq chimera made to be activated like Gi ("resembles Galphai in
  susceptibility to activation by Gi-coupled receptors"). CXCR1 activating it is not Gq/11 coupling, and the
  abstract sets Gi-coupled receptors against "receptors coupled to two other G proteins, Gs and Gq". Verdict on the
  Gq/11 rows: does not support.
- **Every citation fails:** none. **Unread:** none.

### FZD6. Gi/o primary, Gq/11 primary; 16936075

- **Every citation fails: all 12 rows, at abstract level.** Borello et al. 2006 (Development 133:3723-32) is about
  canonical Wnt signalling and Myf5 in mouse somites: "the Wnt signal is transduced in muscle progenitor cells by at
  least two Frizzled (Fz) receptors (Fz1 and/or Fz6), through the canonical beta-catenin pathway". Its abstract and
  MeSH terms name no G protein of any family. The full text was refused (HTTP 403 at the publisher and at the DOI;
  no PMC or Europe PMC copy), so the verdict rests on the abstract.
- GtoPdb's comment for FZD6 rests on other references (its ids 25108, 24857, 14341) and its secondary Gi/o record
  on PMID 21128903; none is in the table and none was read.

### GPR6. Gs primary, Gi/o primary; 12574419 | 19059244

- **Supported.** Gs (2 rows), family level: Padmanabhan et al. 2009, abstract: "Confirmation of Gs-mediated
  constitutive activity in HEK293 cells and striatal neurons". Rat receptor, tagged; HEK293 and striatal neurons.
- **Every citation fails: the 8 Gi/o rows.** 12574419 (Ignatov et al. 2003, **read in full**) is a GPR12 paper and
  is **not about GPR6**: GPR6 occurs only as a relative ("57% and 58% with the orphan receptors GPR3 and GPR6,
  respectively"), and its G-protein sentence, "signal transduction is mediated by Gi or Go", is about GPR12 in
  Xenopus oocytes. It is not about GPR6 for the Gs rows either. 19059244 describes GPR6 as "a constitutively active
  Gs-coupled receptor" and its abstract is silent on Gi/o (abstract level; Wiley answered 403).

### GRM1. Gq/11 primary, Gs secondary, Gi/o secondary; 9974152 | 9131252 | 19112153 | 7623957

- **All 14 rows: unread, 56 lines.** The four citations are reviews (Anwyl 1999; Conn and Pin 1997; Ferraguti et
  al. 2008; Pin and Duvoisin 1995). None has a PMC or Europe PMC copy; `pharmrev.aspetjournals.org` is closed by
  robots and ScienceDirect answered 403. Their abstracts do not describe transduction by G-protein family. The
  nearest is Ferraguti et al. 2008: "Together with subtype 5, mGlu1 receptors constitute a subgroup of receptors
  that couple to phospholipase C and mobilize Ca(2+) from intracellular stores", which names the effector and not
  the transducer.
- **Question 2 for the Gs and Gi/o rows cannot be answered from the citations.** GtoPdb's secondary record, which
  cites the same four reviews, says both were "reported in transfected cell lines", Gs also "suggested in neuronal
  cells", and of Gi/o: "its physiological role is unclear". That is the curators' sentence, not a reading of the
  reviews.
- **Owed:** the four full texts, which need a route this pass did not have.

### LPAR4. Gs, Gi/o, Gq/11, G12/13, all primary; 12724320 (read in full)

Noguchi, Ishii, Shimizu 2003 (J Biol Chem 278:25600-6). Human receptor, heterologous throughout (RH7777, CHO, B103,
PC-12). Density: "a maximum binding capacity (Bmax) of 37.2 pmol/mg of protein" in transiently transfected RH7777
membranes; the CHO clones used for signalling were "clones highly expressing p2y9/GPR23" with no Bmax.

- **Supported.** Gs (2 rows), family level and tentatively: "It is, therefore, possible that p2y9/GPR23 is coupled
  with Gs", from cAMP accumulation in stable CHO clones. No G protein was measured.
- **Every citation fails: 14 rows, on the full text.**
  - Gi/o (8 rows): the paper has no Gi/o observation for this receptor, only a conjecture: "at lower concentrations
    of LPA, p2y9/GPR23 might inhibit the production of cAMP via Gi". The pertussis-toxin-sensitive cAMP decrease it
    reports is in mock-transfected cells ("endogenous LPA receptors coupling with pertussis toxin-sensitive G protein
    (Gi/o)"); in the receptor-expressing cells the toxin "further increased the cAMP levels".
  - Gq/11 (4 rows): the paper shows a Ca2+ rise ("enhanced ~2-fold by the stable expression of p2y9/GPR23" over
    mock CHO cells that respond themselves) and identifies no transducer for it.
  - G12/13 (2 rows): nothing.
- **Trap.** The paper's only mention of Gq/11 and G12/13 is about the Edg receptors: "they can mediate ... Ca2+
  mobilization through pertussis toxin-sensitive (Gi/o) and -insensitive G proteins (G12/13 and Gq/11/14)", where
  "they" are Edg-2/LPA1, Edg-4/LPA2 and Edg-7/LPA3.
- GtoPdb's comment cites two further references (its ids 11924, 11930), not in the table and not read.

### MRGPRX2. Gq/11 primary, Gi/o primary; 15823563 | 12915402 | 16979137

- **Supported.** Gq/11 (4 rows), family level, by two papers, both heterologous with the human receptor: Kamohara
  et al. 2005, "MrgX2 couples with not only G(alpha q) but also G(alpha i)"; Robas et al. 2003, "suggesting that
  this receptor is Gq-coupled". Gi/o (8 rows), family level, by Kamohara et al. 2005 alone (inhibition of
  forskolin-elevated cAMP and GTPgammaS binding).
- **The two papers disagree on Gi/o.** Robas et al. 2003: cortistatin "had no effect on basal or
  forskolin-stimulated cAMP levels". Recorded beside the rows, not settled.
- 16979137 (Tatemoto et al. 2006, mast cells): "the basic molecules activate G proteins through the Mas-related
  gene (Mrg) receptors on mast cells" names no family; does not support either family at abstract level.
- **Every citation fails:** none. All at abstract level.

### OPRM1. Gi/o primary, Gq/11 secondary; 17 PMIDs

- **Supported, Gi/o (12 rows).** Gene level for five genes:
  - GNAO1: Carter and Medzihradsky 1993 (8097884), native, SH-SY5Y human neuroblastoma membranes and rat striatum:
    "antibodies raised against distinct regions of the Go alpha sequence attenuated the effect of DAMGO by 50-60%";
    Murthy and Makhlouf 1996 (8863832), native intestinal smooth muscle: "selectively coupled to Gi2 and G(o)".
  - GNAI2: 8863832 (native); Chan et al. 1995 (7595566).
  - GNAI1, GNAI3, GNAZ: Chan et al. 1995 only, in HEK293 with the G-alpha subunits co-transfected ("all three forms
    of alpha i and both forms of alpha o were able to enhance the opioid response"; "enhanced significantly upon
    co-expression with the alpha subunit of Gz"); GNAI1 also Ueda et al. 1995 (7494457), oocytes with Gi1-alpha RNA
    co-injected. These are couplings seen with the transducer supplied, the qualification row 9.99 records for
    HRH2's GNA14 and GNA15.
  - GNAT1, GNAT2, GNAT3: family level only. **Trap:** Yoshimura et al. 1996 (8700117) uses "the alpha subunit of
    transducin" as a "scavenger of the beta gamma subunits", not as a transducer of the receptor.
  - Family level by pertussis toxin, all heterologous: 8643659, 8752140, 7643119, 8863841, 7746271, 8700117; and
    9030567 by framing ("inhibitory Gi/o-coupled receptors").
- **Every citation fails: the 4 Gq/11 secondary rows (68 lines).** No paper of the 17 reports Gq/11 coupling of the
  mu receptor. Two read against it: Chan et al. 1995, co-expressed "Gq, G12, or G13 inhibited the opioid response";
  Murthy and Makhlouf 1996, GTPgammaS binding "to the alpha subunits of Gi2 and G(o) but not to the alpha subunits
  of other G proteins", in native tissue. Three of the 17 were read in full (10323586, 12496346, and the PMC page of
  7996199, which holds the abstract only); the rest at abstract level, 7595566's abstract being truncated by PubMed
  at 250 words.
- **Traps.** Three abstracts carry phospholipase C or protein kinase C and assign them to Gi/o: 8863832 ("The beta
  gamma subunits of both G proteins activate PLC-beta 3"), 7494457 ("phospholipase C activation through Gi1 alpha"),
  8752140 (PKC involvement, responses "mediated by Gi or Go"). **8637576 (Herlitze et al. 1996) is not about this
  receptor**: G-beta-gamma and Ca2+ channels, with noradrenaline; no opioid in abstract or MeSH.
- **Papers that name no family** (does not support any row, native tissue): 10323586 (full text: no toxin, no
  G-alpha), 2440052, 7996199, 12496346 (full text: Gi/o as framing only), and 12519790 (PLD2 and ARF, HEK293).
- **Question 2 for the Gq/11 rows:** not answerable from the table's citations, since none supports the rows.
  GtoPdb's Gq/11 record cites 12077485 and 9572309 and says "G16 couples to the mu opioid receptor and activates
  PLC"; neither is in the table and neither was read. (G16 is the product of GNA15; stated by this pass without a
  quotation.)

### OXTR. Gq/11 primary, Gi/o secondary; 9575824 | 10795906

- **Supported.** Gq/11 (4 rows), family level: Strakova et al. 1998, "OTRs are coupled to both Gi and Gq/11, using
  immunoprecipitation of solubilized OTR complexes and ADP ribosylation"; Soloff et al. 2000 (review), "mediation
  via Gq" in "both rabbit amnion cells and Chinese hamster ovary cells stably transfected with the rat oxytocin
  receptor" - the one native-tissue statement for this receptor in the table's citations, in rabbit.
- **Gi/o secondary (8 rows): supported by one citation, family level.** Strakova et al. 1998, same sentence, with
  "partially inhibited by pertussis toxin (PTX), consistent with OTR-Gi coupling". **Question 2:** heterologous, CHO
  cells stably transfected with the **rat** receptor; receptor density **not stated in the abstract**; full text
  refused (`journals.physiology.org`, robots). No native-tissue Gi/o observation in either abstract.
- **Unread:** 10795906 for the Gi/o rows (review; abstract silent on Gi/o; Wiley answered 403).
- **Every citation fails:** none.

### PTAFR. Gi/o primary, Gq/11 primary; 16920964 | 14617636 | 11309383 | 14500680 | 22570732

- **Supported.** Gq/11: GNAQ at gene level in native human cells, Deo et al. 2004 (HUVEC): "PAF activated
  pertussis toxin-insensitive G alpha(q) protein upon binding to its seven transmembrane receptor"; and Brown et al.
  2006, PAFR-G-alpha-q fusion in RBL-2H3 cells. GNA11, GNA14, GNA15 at family level. Gi/o: GNAI3 at gene level from
  the PAFR-G-alpha-i3 fusion (Brown et al. 2006: "both G(i) and G(q) activate PI hydrolysis and exocytosis by this
  receptor"); family level in native human macrophages, Rios et al. 2012 (**read in full**): "pre-treatment with a
  PAFR antagonist and PTX inhibited the Akt phosphorylation (90% and 86% inhibition respectively)", the stimulus
  being oxidized LDL, and for PAF itself "this effect was also abrogated by PTX treatment".
- **Two citations support no G-alpha row:** 11309383 and 14500680 (Lukashova et al. 2001, 2003) report
  G-protein-**independent** Tyk2 and Jak2 activation ("PAFR mutants that could not couple to G-proteins were found
  to effectively mediate Tyk2 activation"). They are the source of GtoPdb's "G protein independent mechanism", for
  which the table has no row.
- **Every citation fails:** none. **Unread:** none.

### PTGER4. Gs primary, Gi/o secondary; 9013884

Neuschaefer-Rube et al. 1997 (FEBS Lett 401:185-90), abstract only (no open full text).

- **Gs (2 rows): asserted, not shown.** "EP1R are coupled to Gq, EP2 and EP4R to Gs and EP3R to Gi." The paper
  assays no EP4 receptor: its experiment is a rat EP3beta receptor carrying the human EP4 C-terminal domain, which
  "did not increase cAMP formation characteristic of Gs coupling". Recorded as "supports the family but not the
  gene" with that qualification; whether a background assertion meets row 9.99's standard is the owner's.
- **Every citation fails: the 8 Gi/o secondary rows, at abstract level.** The Gi coupling the paper reports belongs
  to the EP3beta body of the hybrid: "the hybrid receptor behaved both in binding and in functional coupling
  characteristics as the native rat EP(3beta)R". **Trap:** the title reads "The C-terminal domain of the Gs-coupled
  EP4 receptor confers agonist-dependent coupling control to Gi", which a keyword sweep would attach to EP4.
  Question 2 has no answer here because no EP4-Gi coupling is reported. GtoPdb cites four other papers for Gi/o
  (12566441, 15855407, 22002714, 22012553), none in the table, none read.

### S1PR3 (EDG-3). Gi/o, Gq/11, G12/13, all primary; 10383399 | 10488065

- **Supported.** Windh et al. 1999 (**read in full**), human Edg-3 in Sf9 cells with mammalian G proteins
  co-expressed, [35S]GTPgammaS binding to immunoprecipitated alpha subunits: "both Edg-3 and Edg-5 activated Gi2 in
  response to S1P"; "Gq was additionally activated by Edg-3 and Edg-5 but only in the presence of S1P"; "both Edg-3
  and Edg-5 activated G13 with S1P"; "Edg-3 and Edg-5 couple to Gi, Gq, and G13." Gene level for GNAI2, GNAQ and
  GNA13; family level for the other eleven rows. G12 is not reported for Edg-3. Density: "Expression of Edg-3 and
  Edg-5 was not quantified". Ancellin and Hla 1999 (abstract; Xenopus oocytes): "Galphaqi or Galphaq co-injection
  also potentiated the EDG-5 and EDG-3 mediated responses" supports Gq/11 (GNAQ, transducer supplied) and, weakly,
  Gi/o; silent on G12/13.
- **Kind of evidence.** Every observation is heterologous with the transducer supplied (Sf9 reconstitution; oocyte
  co-injection). No native-tissue observation for S1PR3 in either citation. All rows are primary, so question 2 was
  not asked of them; the system is recorded in the CSV all the same.
- **Trap, 10488065.** "other members of the Gi family (Gi1, Gi3, Go, and Gz; not shown)" and the density "650
  fmol/10^5 cells" are about Edg-1.
- **Every citation fails:** none. **Unread:** none.

## 5. Sources, with DOIs

Abstracts and records from PubMed. ADGRG1: 21768377 [doi](https://doi.org/10.1073/pnas.1104821108), 23001883
[doi](https://doi.org/10.1007/s12035-012-8343-0). ADRB1: 12106601
[doi](https://doi.org/10.1016/s0006-2952(02)00924-3), 6143332 [doi](https://doi.org/10.1152/physrev.1984.64.2.661).
CXCR1: 9915816 [doi](https://doi.org/10.1074/jbc.274.5.2824), 10188995 [doi](https://doi.org/10.1038/sj.bjp.0702329),
12627953 [doi](https://doi.org/10.1021/bi026783d). FZD6: 16936075 [doi](https://doi.org/10.1242/dev.02517). GPR6:
12574419 [doi](https://doi.org/10.1523/JNEUROSCI.23-03-00907.2003), 19059244
[doi](https://doi.org/10.1016/j.febslet.2008.11.033). GRM1: 9974152
[doi](https://doi.org/10.1016/s0165-0173(98)00050-2), 9131252 [doi](https://doi.org/10.1146/annurev.pharmtox.37.1.205),
19112153 [doi](https://doi.org/10.1124/pr.108.000166), 7623957 [doi](https://doi.org/10.1016/0028-3908(94)00129-g).
LPAR4: 12724320 [doi](https://doi.org/10.1074/jbc.M302648200). MRGPRX2: 15823563
[doi](https://doi.org/10.1016/j.bbrc.2005.03.088), 12915402 [doi](https://doi.org/10.1074/jbc.M302456200), 16979137
[doi](https://doi.org/10.1016/j.bbrc.2006.08.177). OPRM1: 9030567 [doi](https://doi.org/10.1074/jbc.272.8.5040),
8643659 [doi](https://doi.org/10.1073/pnas.93.4.1486), 8097884 [doi](https://doi.org/10.1073/pnas.90.9.4062), 7595566
[doi](https://doi.org/10.1046/j.1471-4159.1995.65062682.x), 10323586 [doi](https://doi.org/10.1038/sj.bjp.0702457),
8752140 [doi](https://doi.org/10.1046/j.1471-4159.1996.67031309.x), 8637576 [doi](https://doi.org/10.1038/380258a0),
12519790 [doi](https://doi.org/10.1074/jbc.M206709200), 12496346 [doi](https://doi.org/10.1073/pnas.0136822100),
7643119 [doi](https://doi.org/10.1046/j.1471-4159.1995.65031403.x), 2440052
[doi](https://doi.org/10.1073/pnas.84.15.5487), 7996199 [doi](https://doi.org/10.1523/JNEUROSCI.14-12-07608.1994),
7494457 [doi](https://doi.org/10.1016/0169-328x(95)00077-6); 8863832, 8863841, 7746271 and 8700117 (Mol Pharmacol)
have no DOI in their PubMed records. OXTR: 9575824 [doi](https://doi.org/10.1152/ajpendo.1998.274.4.E634), 10795906
[doi](https://doi.org/10.1111/j.1469-445x.2000.tb00007.x). PTAFR: 16920964
[doi](https://doi.org/10.4049/jimmunol.177.5.3242), 14617636 [doi](https://doi.org/10.1074/jbc.M304497200), 11309383
[doi](https://doi.org/10.1074/jbc.M100720200), 14500680 [doi](https://doi.org/10.4049/jimmunol.171.7.3794), 22570732
[doi](https://doi.org/10.1371/journal.pone.0036632). PTGER4: 9013884
[doi](https://doi.org/10.1016/s0014-5793(96)01468-8). S1PR3: 10383399 [doi](https://doi.org/10.1074/jbc.274.27.18997),
10488065 [doi](https://doi.org/10.1074/jbc.274.39.27351).

## 6. Limits of this pass

- 37 of 45 papers were held at abstract level. An abstract-level "does not support" says the abstract does not
  report the coupling; the full text might. This bears most on FZD6, GPR6's 19059244, PTGER4 and OPRM1's Gq/11
  rows. LPAR4's verdicts and GPR6's 12574419 rest on full text.
- The three full texts read through connectors (23001883, 12724320, 10488065) are not saved on disk; their
  quotations are in the progress log and the CSV. The two read through Consensus cost one credit each of the
  owner's plan.
- The connector's text of 12724320 and 10488065 stopped before the reference lists (39,816 of 46,736 and 39,982 of
  52,183 characters); the bodies, discussions and figure legends were complete.
- Statements made without a quotation behind them are marked where they occur: that Gs-alpha L and S are products
  of GNAS, and that G16 is the product of GNA15.
- Unread and owed: the five papers of section 2's last row (6143332; the four GRM1 reviews), 10795906 for Gi/o, and
  GtoPdb's secondary-record papers listed in bold in section 3.
