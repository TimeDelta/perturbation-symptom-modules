# Decision 9.99 pass, batch 5: ADORA1, ADRB2, CCKAR, CRHR1, FFAR1, GPR4, GRM5, MCHR1, MLNR, NPSR1, NTSR1, P2RY1, S1PR4

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/g_alpha_9_99/batch5_report.md`,
> filed with the same name in `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27/`; the record of the
> filing, with the eight batches side by side, is
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`. Model: Fable 5.2, by its header and log; no
> fallback is logged. Finished (its log's last step). Independent check: `batch5_check.md` beside it (Fable 5.2,
> finished): by line, confirmed 214, corrected 0, not found 0; the corrections are in the check and are not applied
> here or in `batch5.csv`. Saved pages are not copied: they are listed with address, time and SHA-256 in
> `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27_pages_manifest.tsv`. Names relative to the scratch
> folder (`batch5.csv`, scripts, logs) are filed beside this file under the same names; absolute paths
> `/tmp/claude-0/...` name the session's working copy.

27 November 2026. Model: Fable 5.2 (`claude-fable-5-2`). Table read: `configs/admitted_receptor_g_alpha_coupling.csv`
in the working tree of that day. Nothing in the repository was edited (`git status --short` empty after the pass).
No measurement on a graph was taken or is cited; none is owed by this batch's questions.

Files, all under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/`:
`batch5.csv` (454 lines), `batch5_report.progress.md` (the log, 15 steps), `batch5_scripts/build_batch5_csv.py`
(every verdict and quotation), `batch5_pages/` (saved pages, GtoPdb JSON, attempt logs).

## 1. What was read, and how much of it

- **Rows**: 142 table rows over the 13 receptors, 43 receptor-PMID pairs (43 distinct PMIDs). MLNR's six rows carry no
  PMID (`nan`).
- **Abstracts**: all 43, through the PubMed connector. Every PMID exists and is on the right receptor family; this
  batch has no broken or misdirected PMID and no "not about this receptor" verdict.
- **Full text, 5 of 43**: Jockers 1994 (PMID 7798201; first 39,611 of 48,743 characters, through the Discussion),
  Cordeaux 2004 (15302686; PMC page), Briscoe 2003 (12496284; whole), Bernier 2006 (16790440; first 39,881 of 48,761
  characters, through the Discussion), Amar 1986 (3011505; whole). Three of these were returned inline by the Consensus
  connector and are not saved to disk (Jockers, the second part of Briscoe, Amar 1986); the log holds their quotations.
- **Abstract only, 38 of 43.** No PMC copy exists for 40 of the 43; the two other PMC pages (Chen 1993, Oury-Donat
  1995) are scans that hold the abstract and reference list only. The Consensus connector blocked 15 DOIs; publishers
  answered HTTP 403 to 13 and gave a redirect stub to 8 (`batch5_pages/publisher_attempts_log.txt`).
- **GtoPdb** (REST API, HTTP 200 with the environment's key for all 13 targets; `batch5_pages/gtopdb_target_<id>_transduction.json`):
  read as the second source. It annotates no species on any mechanism.

**Rule used on abstract-only papers.** "does not support" when the abstract states the paper's coupling findings and
they are for another family, or states a negative; "unread" when the abstract states no coupling finding at all. So a
"does not support" with `held = abstract` is a statement about the abstract, and the full text could still differ.
Section 3 keeps the rows that fail on full text apart from those that fail on abstracts.

**Text addressed to an AI assistant**: none met in any page, abstract or API answer.

## 2. One thing for the session before anything else: the page reader follows redirects past a robots rule

`experiments/read_public_page.py` checks the robots file of the host it is given and then follows redirects. Given
`https://doi.org/<doi>` for PMIDs 15221007 (Sin 2004), 12629551 (Itoh 2003) and 10421368 (Saito 1999), it saved the
`www.nature.com` article pages; asked for those `www.nature.com/articles/...` addresses directly, it answers "the
site's robots file disallows this address for automated readers". **I did not open the three pages.** They are in
`batch5_pages/not_read_fetched_past_robots_by_redirect/` with a `WHY.txt`; the three papers stay at abstract only and
nothing in this batch rests on them. I changed nothing in the script. What to do with the files and the script is the
session's and the owner's.

## 3. Rows by outcome

Counts by table row: **82** have at least one supporting citation, **12** have every citation failing, **48** are
pending (42 on an unread paper, 6 with no citation). Line verdicts: supports 9; supports the family but not the gene
204; does not support 155; not about this receptor 0; unread 86.

### 3a. Rows that every citation fails (12 rows, 3 receptors). I removed nothing.

All three are judged on abstracts; none of the papers was open in full.

| Receptor | Rows | Citations and why each fails | What GtoPdb cites instead |
|---|---|---|---|
| **CCKAR** | Gs, secondary: GNAS, GNAL | 8503909 (Ulrich 1993): only functional result is "a transient increase in intracellular calcium". 8343165 (de Weerth 1993): only "agonist stimulated increase in total inositol phosphates". Neither abstract mentions cAMP or Gs. | PMID 7678554 (Marino 1993), not in the table: rat pancreatic acini, native, "an increase in cAMP-dependent protein kinase activity"; no receptor subtype or G protein named in its abstract. |
| **MCHR1** | Gs, **primary**: GNAS, GNAL | 10421368: "through G(alpha)i and/or G(alpha)q proteins". 11108264: tests "Gi, Go, and Gq"; cAMP is inhibited. 11708774: "coupled only to PTX-sensitive G alpha(i)/G alpha(o)" in native cells. 12865333 (Pissios 2003): **a keyword trap** - "MCH also inhibits cAMP induction by the G(s)-coupled beta-adrenergic receptor"; the Gs of its title is the other receptor's pathway, and the paper says MCHR1 "couples to G(i) and G(q) proteins". | The same four papers; GtoPdb lists Gs in the mechanism but names only cyclase inhibition and phospholipase C as effectors. No source for Gs anywhere in the entry. |
| **P2RY1** | Gi/o, secondary: GNAI1-3, GNAO1, GNAZ, GNAT1-3 | 15509659 (Ding 2005): Gq only. 14742685 (Waldo & Harden 2004): reconstitution with "Galpha(q)beta(1)gamma(2)", "Galphaq and Galpha11". GtoPdb's own comment reads this paper as a negative: "coupled to G alpha q and G alpha 11, but not G alpha 0, G alpha i1, G alpha i2 or G alpha i3" (the curators' sentence; not checked against the full text). | PMIDs 16957090 and 18689674, neither in the table, and neither abstract names a G protein; the comment's reference, Marcet 2004 (14742736), is the endogenous hamster receptor in CFTR-expressing CHO cells, where "the P2Y1R response was completely PTX-sensitive". |

In all three the table's secondary-family rows carry GtoPdb's citations for the *primary* mechanism: the HRH2 defect.

### 3b. Rows with no citation (6 rows)

**MLNR**: Gq/11 (GNAQ, GNA11, GNA14, GNA15) and G12/13 (GNA12, GNA13), all primary. The table field is `nan` and
GtoPdb's entry (target 297) has an empty reference list and no comment. These are rows "left with no source" before
any paper is read. No search for a source was made in this pass beyond GtoPdb.

### 3c. Rows pending on an unread paper (42 rows)

| Receptor | Rows | What is known | Unread, and why |
|---|---|---|---|
| **FFAR1** | Gi/o secondary (8), Gs secondary (2) | Briscoe 2003, full text, fails both. Gs is an explicit negative: "the receptor was unable to increase cAMP levels through a G alpha s-coupled pathway in response to ETA (data not shown)". Gi/o: "PTX did not inhibit the induction of luciferase activity"; a "small PTX-sensitive inhibitory component ... the identification of which is unclear at present". Kotarsky 2003 (abstract): calcium only. | Itoh 2003 (12629551): abstract names no G protein; nature.com disallows by robots; Consensus blocked. GtoPdb's Gs and Gi/Go citations (16254037 native rat beta-cells; 15695516 human breast cancer lines) are not in the table. |
| **GPR4** | all 16, all primary: Gs 2, Gi/o 8, Gq/11 4, G12/13 2 | One citation, Sin 2004 (15221007). Abstract: "Overexpression of GPR4 or TDAG8 in HEK293 cells led to transcriptional activation from SRE- and CRE-driven promoters". No G protein named. | Full text: nature.com disallows by robots; Consensus blocked. GtoPdb's comment credits Gs, G12/13 and Gq to three other papers (12955148, 17462861, 20211729) and gives **no source for Gi/o**; none of the three abstracts reports Gi/o. |
| **GRM5** | all 14: Gq/11 primary 4, Gi/o secondary 8, Gs secondary 2 | Two reviews of the whole mGluR family (7623957, 9131252); abstracts name no subtype and no G protein. GtoPdb's comment says cyclase stimulation is reported "although it is not yet known whether this effect is due to mGlu5 or mGlu1 or both", and that Gi/Go coupling is "of group-I mGlu receptors" - the curators' words, neither specific to mGlu5. | Both full texts closed (Consensus blocked; publisher 403 or redirect stub). |
| **NPSR1** | Gs secondary (2) | Bernier 2006, full text (82%): calcium mobilization only, no cAMP assay. Xu 2004 (abstract): "inducing mobilization of intracellular Ca2+". | Tancredi 2007 (17696420): abstract names no assay; publisher 403. GtoPdb's Gs citations (14757815, 16144971) are not in the table. |

### 3d. Rows a citation supports (82 rows), with the answer to question 2 where it applies

"Family" below means "supports the family but not the gene". Nine lines resolve a gene: ADORA1 GNAI1, GNAI2, GNAI3,
GNAO1 (Jockers); ADRB2 GNAS (Seifert 1998; Wenzel-Seifert 2002); P2RY1 GNAQ, GNA11 (Waldo & Harden); CRHR1 GNA15
(Pohl 2001, by co-expressed G alpha 16 only).

| Receptor, rows | Supporting citation(s) | System, species, density (question 2) |
|---|---|---|
| **ADORA1** Gi/o primary (8) | Jockers 1994, full text: "Functional reconstitution was observed for all alpha i- and alpha o-subunits tested"; Cordeaux 2004 (family). Gz and transducins untested. | Not asked (primary). Jockers: recombinant human receptor in E. coli membranes, 0.2-0.4 pmol/mg, and native human cortex membranes with exogenous subunits. |
| **ADORA1** Gs secondary (2) | **Cordeaux 2004 only** (family; cAMP potentiation after pertussis toxin). **Jockers 1994 is a negative for Gs**: "rGs alpha-S and rGs alpha-L did not promote high affinity binding". | **Heterologous** (CHO), **human**, **3.05 +/- 0.17 pmol/mg protein**. No native observation. |
| **ADORA1** Gq/11 secondary (4) | **Cordeaux 2004 only** (family): "PTX-resistant inositol phosphate accumulation, indicative of Gq coupling"; the authors add "both Gi betagamma and Gq alpha subunits may contribute to this response". Jockers does not test it. | **Heterologous** (CHO), **human**, **3.05 pmol/mg**. No native observation. |
| **ADRB2** Gs primary (2) | Seifert 1998, Wenzel-Seifert 2002 (GNAS resolved, fusion proteins in Sf9), Li 2004 (family). Stiles 1984 unread (no abstract). | Not asked. |
| **ADRB2** Gi/o secondary (8) | **Li 2004 only** (family): "beta(2)-AR activates both G(s)alpha and G(i/o)alpha-protein subunits". Seifert and Wenzel-Seifert study Gs alone; Stiles 1984 unread. | **Native** (internal anal sphincter strips), **rat**, density **not stated**. Evidence is pharmacological (NF 023 against procaterol relaxation); no toxin, no subunit. Abstract only. |
| **CCKAR** Gq/11 primary (4) | Ulrich 1993 (calcium), de Weerth 1993 (inositol phosphates); family, effector only. | Not asked. Both human receptor in COS cells. |
| **CRHR1** Gs primary (2) | Ten of eleven papers (family; cAMP). Arai 2001 unread (binding only in abstract). Only Chen 1993 is clearly the human receptor; the rest are rat, mouse, chicken, Xenopus, sheep, tree shrew, salmon, monkey, and one unstated. | Not asked. All transfected cells. |
| **CRHR1** Gq/11 secondary (4) | **Yu 1996 only**, for the family: "stimulating inositol phosphate accumulation in COS-7 cells transfected with the cCRF-R". **Pohl 2001** for GNA15 alone: coupling "by co-expression with the G-protein alpha subunit, G(alpha16)". The other nine report cAMP only. | **Heterologous** both. **Chicken** receptor in COS-7 (Yu); **chum salmon** receptor in Xenopus oocytes (Pohl). Density **not stated**. **No human receptor and no native tissue.** GtoPdb: "So far only conclusively shown for recombinant expression systems"; its human citation (15450949, HEK293 yes, SK-N-MC no) is not in the table. |
| **FFAR1** Gq/11 primary (4) | Briscoe 2003, full text (family, from pertussis-toxin insensitivity); Kotarsky 2003 (calcium). | Not asked. |
| **MCHR1** Gi/o primary (8) | All four (family). Saito 2001 is native: human SK-MEL-37 cells, pertussis-toxin-sensitive. | Not asked. |
| **MCHR1** Gq/11 primary (4) | Hawes 2000 ("probably Gq type"), Saito 1999 ("G(alpha)i and/or G(alpha)q"), Saito 2001 and Pissios 2003 (family). | Not asked (primary), but recorded: **heterologous only** - CHO at **3.6 pmol/mg** (Hawes), CHO and 293 overexpression. In the one native cell tested, calcium "was not elicited by MCH" and the receptor "is coupled only to PTX-sensitive G alpha(i)/G alpha(o)" (Saito 2001). |
| **NPSR1** Gq/11 primary (4) | Bernier 2006 (full text), Xu 2004: calcium mobilization; family, effector only, no G protein named. | Not asked. |
| **NTSR1** Gq/11 primary (4) | All seven (family). Hermans 1992 and Gailly 2000 show pertussis-toxin insensitivity; Amar 1986 is the human endogenous receptor (HT29). | Not asked. |
| **NTSR1** Gi/o secondary (8) | Gailly 2000: "inactivation by pertussis toxin (PTx) resulted in a dramatic reduction of the NT-induced [(35)S]GTP gamma S binding". Oury-Donat 1995: "inhibited cyclic AMP accumulation induced by forskolin" in N1E115. Amar 1987: pertussis toxin "negatively" modulated IP3 formation. | Gailly: **heterologous** (CHO homogenates), **rat**, density **not stated**. Oury-Donat and Amar 1987: **native**, **mouse** N1E115, **not stated**. Against: Watson 1992, rat receptor in CHO at **~4.4 x 10^5 sites/cell**, "did not inhibit cyclic AMP levels"; Amar 1986, **human** HT29, native, 45 fmol/10^6 cells, "no effect on the basal concentration of both cAMP and cGMP". No human observation supports the rows. |
| **NTSR1** Gs secondary (2) | **Oury-Donat 1995 only** (family): "In CHO cells transfected with the rat neurotensin receptor, neurotensin stimulated IP1 and cyclic AMP formation with EC50 values of 3.0 ... and 72.2 +/- 20.7 nM". | **Heterologous** (CHO), **rat**, **not stated**. Effector only. GtoPdb's Gs citation (Yamada 1993, not in the table) used clone CHO-rNTR-10, which Watson 1992 measured at ~4.4 x 10^5 sites/cell. In native mouse cells the same abstract reports cAMP *inhibition*; in native human cells Amar 1986 reports no change. |
| **P2RY1** Gq/11 primary (4) | Waldo & Harden 2004 (GNAQ, GNA11 resolved; purified, reconstituted), Ding 2005 (family). | Not asked. |
| **S1PR4** Gi/o primary (8) | Graeler 2003 ("couples directly to Galpha(i)"), Kohno 2003 (pertussis-toxin-sensitive migration); family. | Not asked. Both transfected CHO; Jurkat overexpression. |
| **S1PR4** G12/13 primary (2) | **Graeler 2003 only** (family; "even more effectively to Galpha(12/13)-subunits"; the abstract does not separate 12 from 13). Kohno 2003 reports Cdc42, not a G12/13 protein. | Not asked. Heterologous (CHO-K1). |

## 4. What the sources support, receptor by receptor, on question 2

Stated as what each source shows; no ruling is proposed.

- **Secondary-family rows whose only supporting citation is heterologous**: ADORA1 Gs and Gq/11 (CHO, human, 3.05
  pmol/mg); CRHR1 Gq/11 (COS-7 or oocytes, chicken or salmon, density not stated); NTSR1 Gs (CHO, rat, not stated).
- **Secondary-family rows with a native observation among their citations**: ADRB2 Gi/o (rat tissue, pharmacological);
  NTSR1 Gi/o (mouse N1E115 cells).
- **None of the secondary-family rows in this batch has a supporting citation that is both native and human.**
- **Negatives sitting on the rows they contradict**: ADORA1 Gs (Jockers), FFAR1 Gs and Gi/o (Briscoe), NTSR1 Gi/o
  (Watson; Amar 1986), NTSR1 Gs (Amar 1986), and by GtoPdb's reading P2RY1 Gi/o (Waldo & Harden).
- **A primary row with the secondary-family pattern**: MCHR1 Gq/11 is seen only on overexpression and is absent in the
  one native cell tested.

Densities are in pmol/mg or fmol per 10^6 cells except Watson 1992's sites per cell; Zhu 1994's thresholds (row 9.109)
are in sites per cell, so only the NTSR1 figure can be set against them without an assumption.

## 5. GtoPdb as second source: where it and the table part

| Receptor | Family | GtoPdb's citations | In the table? |
|---|---|---|---|
| ADORA1 | Gs, Gq/11 | 15302686 only | yes, with 7798201 added (a Gs negative) |
| ADRB2 | Gi/o | 14711933, 25298054 | first only; three Gs papers added |
| CCKAR | Gs | 7678554 | no |
| CRHR1 | Gq/11 | 8536612, 15450949 | first only; ten Gs papers added |
| FFAR1 | Gs, Gi/o | 16254037, 15695516 | neither |
| GPR4 | all four | 15221007; comment adds 12955148, 17462861, 20211729 | first only |
| GRM5 | Gs, Gi/o | 9974152, 9131252, 7623957 | last two |
| NPSR1 | Gs | 14757815, 16144971 | neither |
| NTSR1 | Gs, Gi/o | 2988544, 3010077, 11042263, 6329783, 8528577, 8380559 | 11042263 and 8528577 only |
| P2RY1 | Gi/o | 16957090, 18689674; comment 14742736 | none |
| MCHR1, S1PR4 | - | same lists as the table | yes |
| MLNR | - | none | - |

For CCKAR, FFAR1, NPSR1 and P2RY1 the table's secondary rows hold none of the papers GtoPdb gives for that family.
I read those GtoPdb papers by abstract only (log, step 13) and added them to nothing.

## 6. Owed

1. Full texts, in the order they decide rows: Itoh 2003 (FFAR1 Gi/o and Gs, 10 rows); Sin 2004 (GPR4, 16 rows);
   Conn & Pin 1997 and Pin & Duvoisin 1995 (GRM5, 14 rows); Tancredi 2007 and Xu 2004 (NPSR1 Gs); Waldo & Harden 2004
   (to check GtoPdb's Gi negative for P2RY1); Pissios 2003, Hawes 2000, Saito 1999, Saito 2001 (MCHR1 Gs, before those
   rows are treated as failed on more than abstracts); Ulrich 1993 and de Weerth 1993 (CCKAR Gs, same reason); Yu 1996
   and Li 2004 (density and method); Graeler 2003 (whether G alpha 12 and 13 are resolved); Stiles 1984.
   All were refused or closed by the routes tried, so each needs the owner to supply it or another route.
2. MLNR: a search for any source; none was made here.
3. The tail of Jockers 1994 and Bernier 2006 (figure legends and references) was not fetched.
4. The reader's redirect behaviour (section 2).
