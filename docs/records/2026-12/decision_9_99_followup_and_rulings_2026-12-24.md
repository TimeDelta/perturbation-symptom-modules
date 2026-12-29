# Decision 9.99: the citation pass reconciled, the follow-up finished, and the owner's rulings (24 December 2026)

The grounds and measurements behind the additions to row 9.99 of `docs/open_decisions.md` of this date, kept here
under the rule of 21 December 2026 that reasoning moves to a record rather than lengthening a row.

Measurements in sections 1 to 3 were taken by the session on the committed table at `667c3ca9`, which holds the
same 1,972 rows as the table of 4 November 2026. Sections 4 and 5 report what five Fable passes read; those are
their readings, not the session's, and most rest on abstracts rather than full texts.

## 1. The pass the row called owed had already been run

Row 9.99 read, until this date, that "106 receptors are owed a pass", and `configs/decision_status.json` gave its
reason as "the Fable pass over the 106 receptors". That pass ran on **27 November 2026** and was filed on
9 December as `docs/records/2026-11/decision_9_99_g_alpha_citations_2026-11-27.md`, with eight batch reports, eight
independent Fable checks, a 302-line pages manifest and the batch tables. Its own filing note says the row still
called the pass owed; the row had no entry after 4 November, so it stayed that way.

Checked against the committed table:

- The eight batches name **106 distinct receptors**, the same set the table gives.
- The batch tables cover **exactly the 1,126 rows** the table holds for those 106. None uncovered, none extra.
- Every batch's line count matches the number its record claims (534, 534, 460, 420, 454, 462, 502, 464; 3,830).

Because the row said the pass was owed, it was started again twice on 23 December: an abstract-level tranche in the
morning and a reconciliation in the evening. Anyone reading this row should treat the pass as done.

## 2. The row's scope figures hold

On the committed table (1,972 rows, 253 receptors): 83 receptors carry one multi-PMID citation list across two or
more family or role groups, and 23 carry one single-PMID list across two or more groups. The union is **106**, and
the 106 are exactly the receptors coupled to more than one family. Both claims the row makes are reproduced.

The abstract-level tranche of 23 December reported 104 and asked which figure the row should carry. It is the same
measurement: the two receptors are **MLNR and P2RY6**, which couple to two families but whose citation cell is
empty, so they carry no list to copy. Under the row's own definition 106 is right, and those two are in scope with
no citation to assess. The 84 of 26 October is the row's own superseded figure.

## 3. What the 27 November pass found across all 1,126 rows

Rows classified by the verdicts their citations carry; a citation counts as supporting where the verdict is
"supports" or "supports the family but not the gene".

| | rows | receptors |
|---|---|---|
| A citation supports the row at gene level | 191 | 47 |
| Supported at family level only, not the gene | 584 | 88 |
| Every citation read, and every one fails | **215** | **41** |
| Nothing supports it, and some citation is unread | 64 | 12 |
| Every citation unread | 60 | 7 |
| The row carries no citation at all | 12 | 2 |
| total | 1,126 | 106 |

The 215 are identical, row for row, to the pass's own `all_citations_fail_rows_batches1to8.csv` (49 receptor
units, 41 receptors), and all 215 are still in the table.

The eight checks do not disturb that set. Six overturn no verdict. Check 6 corrects one label on RXFP2 and records
that both Gs rows keep other support either way; check 7 corrects one BDKRB2 GNA11 line from "supports" to
"supports the family but not the gene" and states that no row moves between supported and failing.

An independent corroboration: the abstract-level tranche of 23 December covered ten of the 106 and reported 14 rows
left sourceless — BDKRB2 Gs 2, CHRM2 Gs 2, GHSR Gi/o 8, GHSR G12/13 2. Restricting the 215 to those ten receptors
gives **the same 14 rows, unit for unit**, one reading from abstracts alone and one with the open full texts.

## 4. The follow-up the rule requires, finished 24 December

The 27 November record says the follow-up on the all-fail rows — a search of other sources before any removal —
"was stopped on 27 November 2026 and is not here". Five Fable passes on 23 and 24 December finished it for all 49
units. Their findings are in the session's working files; the summary below is theirs.

| | units | rows |
|---|---|---|
| A source was found, nearly all of it transfected or reconstituted | 38 | 172 |
| The row's own gene was tested and **failed**, the family cover coming from a sibling gene | 6 | 27 |
| The verdict flips on which batch convention is used for an effector response with no transducer test | 2 | 8 |
| No source at any resolution | 3 | 8 |

The three units with no source at any resolution are **MCHR1 Gs primary** (2 rows), **OPRK1 G12/13 secondary** (2)
and **HTR6 Gq/11 secondary** (4). HTR6's is the strongest of the three: Dupuis 2008 reports GTPγS binding to Gαs
rising "without affecting binding to Gi/o or Gq". MCHR1 Gs was searched and found genuinely empty, the nearest hits
being a goldfish orthologue whose own authors distinguish it from the human receptor.

Two particulars worth carrying. The MAS1 next step the row names — the Guide to Pharmacology entry, objectId=150 —
was already read in batch 4 on 27 November: it holds one mechanism with Zhang 2011 as its only reference, its
Gq/11 statement rests on Canals et al. 2006 (PMID 16611642, gene-resolved for GNA11 in HEK293 cells), and **its Gi
statement has no reference at all**. What remains of MAS1 is the primary papers behind Karnik p. 744. Separately,
the eight batches did not share one convention for an effector response with no transducer test — batch 3 called it
"does not support", batches 4 to 6 called it family-level "effector only" — which is why 8 rows sit undecided.

## 5. Where the saved Guide to Pharmacology pages are

The 27 November pass saved transduction pages for 93 Guide to Pharmacology targets, listed by SHA-256 in
`batch{1,3,4,5,6,7,8}_pages/gtopdb_sha256.txt` (98 lines in all: 93 target pages and 5 reference records, the five
in batch 6, which is the one batch that had begun the reference search). Batch 2 saved no digest file. The 93 map
through `iuphar_target_id` to 93 receptors; that column stores floats, which defeats an integer parse.

The page bodies are not in the repository and no longer exist on the machine that made them: `data/raw` went with a
container replacement on 23 December. The committed digests let any refetch be checked against what the pass
actually read, so a mismatch would mean the page has changed since rather than that the fetch failed.

## 6. What the rulings leave open

- The **27 rows** where the row's own gene was tested and failed. Counting a gene that was tested and came back
  negative, because a sibling gene passed, is a different claim from counting evidence that could not separate the
  genes, which is what the ruling of 24 December was asked about. C5AR1's GNAQ and GNA11 both failed with the
  family cover coming through Gα15; FZD1's GNA11 failed twice on full text in the table's own papers; OPRM1's GNAQ,
  GNA11 and GNA14 were all negative in the same co-transfections.
- The **8 convention-dependent rows** (HTR5A Gq/11, ADORA2A Gq/11).
- The **8 rows with no source at any resolution**, which are the only removal candidates left. Nothing has been
  removed, and `docs/removed_receptor_g_alpha_rows.md` still correctly does not exist.
- The **124 rows whose citations could not be read** (the two unread classes of section 3). The rule speaks of a
  source that fails, and an unread source has not been shown to fail.
- **MLNR and P2RY6**, in scope with no citation at all.
- The **97 corrected lines** in checks 1, 2, 6, 7 and 8, which the 27 November record says were deliberately not
  applied to the batch reports.
- The tier itself: which consumer reads it, and whether it covers the 172 rows or every row in the table.

## 7. Correction to the count of tested-and-failed rows, 24 December 2026

**Sections 4 and 6 above overstate this group.** They put 27 rows in the class "the row's
own gene was tested and failed, the family cover coming from a sibling gene". A Fable pass
of 24 December went back to the full texts behind those 27 and found that the class holds
for about 6 of them. This section records the correction; the sections above are left as
they were written, because this record is append-only.

Why the figure was wrong. The 27 was a unit-level tally. Six receptor units were classed
as tested-and-failed, and every gene row inside each unit inherited that label, although
the paper behind the unit had in most cases assayed only one or two of the member subunits.
The label was therefore carried across genes that were never individually tested.

How the 27 divides on the full texts:

| What the papers actually show | Rows |
|---|---|
| The row's own gene was tested against this G-alpha and failed | 6 |
| The paper reports the receptor **does** couple this gene, so the row is a positive | 2 |
| The row's own gene was never assayed; the result covers other members of the family | 11 |
| The negative rests on a curator's summary of a paper that could not be read | 4 |
| A "not required" result from a functional or chimeric assay, not a coupling test | 2 |
| Could not be read, and the 27 November record already called these not demonstrated | 2 |

The 6 that stand are all C5AR1 and OPRM1 against Gq-family subunits, on co-transfection
and over-expression evidence: C5AR1 against GNAQ, and OPRM1 against GNAQ, GNA11 and GNA14,
read at full text; C5AR1 against GNA11 and GNA14 on abstracts and partial passages only.

The 2 that are positives are C5AR1 and OPRM1 against GNA15, where the cited papers report
that the receptor does activate Gα16/Gα15 at gene level in transfected cells. These should
not appear in a tested-and-failed set at all.

The 11 never assayed are GHSR against GNAI1, GNAI3, GNAO1, GNAZ, GNAT1, GNAT2 and GNAT3,
and P2RY1 against GNAZ, GNAT1, GNAT2 and GNAT3. For GHSR only Gαi2 was purified and
measured; the transducins and GNAZ were not touched.

The 4 resting on a curator's summary are P2RY1 against GNAO1, GNAI1, GNAI2 and GNAI3. The
negative is a Guide to Pharmacology sentence summarising Waldo and Harden 2004 (PMID
14742685), which is paywalled, carries a published correction at Mol Pharmacol 65(3):811,
and whose own abstract states only the positive Gq and G11 reconstitution and says nothing
about Gi/o. The negative could not be confirmed.

The 2 softened are GHSR against GNAI2 and FZD1 against GNA11. The GHSR result is a real
reconstituted negative, but for one subunit, in a ligand-free constitutive-activity assay,
and it is contradicted by positives the same pass found: M'Kadmi 2015 (PMID 26363071)
reports ghrelin activating Gi1, Gi2, Gi3 and others by BRET, and Dezaki 2007 (PMID
17575083) has ghrelin acting through Gαi2 in native rat beta cells. The FZD1 result shows
that Gα11 is not required for Frizzled-1 and Wnt signalling, using a chimeric receptor and
a knockdown control, which is not a test of whether FZD1 couples Gα11.

The 2 unread are LPAR1 against GNA12 and GNA13.

What this changes for the owner. The question section 6 put to him, what to do with rows
whose own gene was tested and failed, now covers about 6 rows rather than 27, and the other
21 fall into classes that need different answers: two are table errors in the opposite
direction, eleven are simply untested and belong with the unsourced rows, four wait on a
paper nobody here could read, and four are weaker evidence than the class name implies. The
tier question is unaffected. Nothing in the table was changed by this pass.

The figures in this section are the reading pass's own, quoted against the sentences it
retrieved, and have not been checked a second time at source.

## 8. The sourced count, and the reading behind the tier, 24 December 2026

A second pass of 24 December read each sourced row for the kind of system its evidence
came from, which is what the proposed evidence_system column would record. It corrected
two more figures in section 4 along the way.

### The 172 was a remainder, not a count

Sections 4 and 6 report 172 of the 215 rows as having found a source. That figure was
arrived at by subtracting the three other classes, so it swept in every row the earlier
passes had not placed elsewhere, including rows they had already found no source for.
Twenty-two such rows sit in five units, each of which the 23 December notes call not
rescued in so many words:

| Unit | Rows | What the candidate paper was |
|---|---|---|
| GNRHR Gi/o | 8 | a review, which this row's standard bars outright, and it names only Gq |
| PTGER1 Gq/11 | 4 | does not support the family |
| PTGIR Gq/11 | 4 | does not support the family |
| VIPR1 Gq/11 | 4 | does not support the family |
| GPER1 Gs | 2 | two papers, neither supporting |

One further row, HTR4 against GNA12, was counted as sourced because a paper was found for
its unit, but that paper (PMID 11923294, read in full) reports a negative for Gα12 in an
assay it shows can detect Gα12. It belongs with the tested-and-failed rows.

So the 215 divides as 149 sourced, 28 tested-and-failed, 8 turning on the batch convention
and 30 with no source at any resolution, rather than 172, 27, 8 and 8. The 30 are the
removal candidates, not 8, which is a larger set than the row has carried until now.

### What the system reading found

Of the 149, the pass assigns: 26 rows native in tissue or primary cells; 18 with the
receptor endogenous in a cell line; 84 heterologous; 11 heterologous with the G-alpha also
transfected; 10 unknown; and none at all resting on a purified or reconstituted G-alpha.
Most values rest on abstracts, which usually do name the preparation; no paper was read end
to end.

Three things follow for the column itself, and they are the owner's to settle.

**The two drafts define native differently.** The tier draft of 24 December counts a line
expressing the receptor endogenously as native; a stricter reading counts only tissue and
primary cells. Native is 44 rows under the wide definition and 26 under the strict one, and
the 18 rows between them are real cases, among them CYSLTR1 in U937 and Intestine 407 cells
and GHSR in RC-4B/C rat pituitary cells.

**transducer_supplied is empty or 11 rows, on the same disagreement.** No row rests on a
purified or reconstituted G-alpha. If co-transfecting the G-alpha counts, the value takes
11 rows: CALCR Gq/11, FZD6 Gq/11, FZD6 against GNAI1, MAS1 against GNAI2 and HTR4 against
GNA13.

**A value may be missing.** The receptor-endogenous-in-a-line case is neither native tissue
nor plain transfection, and 18 rows fall in that gap.

### Cases where the plain value understates the caveat

- Over-expressed G-alpha: the 11 rows above. MAS1 against GNAI2 is the clearest risk, a rat
  Gαi2 construct over a human receptor at roughly thirty thousand times AT1R message, with a
  constitutive effect only.
- Over-expressed receptor as the likely cause of the coupling: ADRA2B and ADRA2C against Gs,
  where the authors report no Gs response at 121 fmol/mg, and VIPR1 Gi/o, where the response
  is proportional to receptor density.
- The better heterologous rows, where the endogenous transducer was measured or removed
  rather than supplied: P2RY2 G12/13 and Gi/o in 1321N1 cells, and CHRM2 Gs in CHO with
  endogenous Gs-alpha knocked down.
- The one knockout in native cells: GPR18 against GNAQ, in myeloid Gnaq-knockout mouse
  macrophages.
- LPAR1 Gq/11 is native at low confidence, on one abstract that does not say how Gq/11 was
  shown. If that is not accepted, native falls by 4 rows.

The per-row table is outside the repository, at
`/mnt/project-files/decision-9-99-evidence-system-2026-12-24/evidence_system_by_row.md`.
Its figures are the reading pass's own and have not been checked a second time at source.

## 9. The tier's scope, ruled, and what it brings in, 24 December 2026

The owner ruled on 24 December, his words **"Every row in the table"**, that the evidence
mark covers every row of `configs/admitted_receptor_g_alpha_coupling.csv` and not only the
rows this decision's follow-up sourced. He ruled against the recommendation put to him,
which was to cover the 1,126 rows of these 106 receptors, on the ground that the November
pass had already recorded the system for all of them and the remaining rows had not been
read. The recommendation and its reason are recorded here because he overruled it.

### What is already in hand

The eight batch reports of 27 November carry per-citation `system`, `species` and
`receptor_density` columns, filled for all 3,830 citation lines, covering every one of the
1,126 rows of the 106 receptors. Their values are free text rather than a fixed vocabulary:
1,740 read heterologous, 794 native, 608 not stated and 246 both, with qualified variants
beyond that. Two things follow. The values need mapping onto the four tier values, and the
794 native lines predate the owner's ruling of 24 December that a cell line carrying the
receptor is its own tier, so each of them has to be read again to say whether it was tissue
or a line. Nothing here needs a new reading of the papers.

### What the ruling adds

| | |
|---|---|
| Rows outside the 106 receptors | 846, over 147 receptors |
| Citations behind them | 256 distinct |
| Of those, read by the November pass | 18 |
| Never read here | 238 |
| Rows carrying no usable citation | 66 |

The reading is front-loaded: the 25 commonest citations account for about half the cited
rows outside the 106, and the 50 commonest for about three quarters, so the first tranche
is worth far more than the last. The 66 rows with no usable citation can take no value from
a reading at all and need their own answer, which is the same shape as the 12 rows with no
citation that section 3 records inside the 106.

The counts in this section were measured against the committed table and the committed batch
reports by this session, not taken from an earlier pass.

## 10. Five citations that cannot support their rows, 24 December 2026

Found while reading the first tranche of the rows outside the 106 receptors, and verified
in this session against PubMed's own metadata rather than taken from the reading pass.
None of the five appears anywhere in `docs/open_decisions.md` or
`docs/decision_history.md`, so none has been ruled on. Article details are according to
PubMed.

| PMID | What the paper is | Cited on | Rows |
|---|---|---|---|
| 9578534 | Final report of the ILAE Commission on Economic Aspects of Epilepsy, 1994-1997, Epilepsia 1997 ([doi](https://doi.org/10.1111/j.1528-1157.1997.tb00076.x)) | GALR1 | 8 |
| 17628210 | Discovery of urotensin II-related peptide in the rat brain, a GPR14 ligand paper, Peptides 2008 ([doi](https://doi.org/10.1016/j.peptides.2007.06.005)) | GPR34 | 8 |
| 10432116 | Selective inhibition of cocaine-seeking behaviour by a partial dopamine D3 receptor agonist, Nature 1999 ([doi](https://doi.org/10.1038/22560)) | DRD4 | 8 |
| 7499283 | Signal transduction by the formyl peptide receptor, J Biol Chem 1995 ([doi](https://doi.org/10.1074/jbc.270.47.28010)) | FPR1 Gi/o | 8 |
| 15929991 | (D)-beta-hydroxybutyrate inhibits adipocyte lipolysis via the nicotinic acid receptor PUMA-G, J Biol Chem 2005 ([doi](https://doi.org/10.1074/jbc.C500213200)) | HCAR3 | 8 |

They are not all the same kind of error, and the difference matters for what to do with them.

Three are the wrong paper outright. The GALR1 citation is a health-economics commission
report and can bear on no receptor at all. The GPR34 citation is about GPR14, the urotensin
II receptor. The DRD4 citation is a behavioural study of a D3-selective agonist whose
abstract carries nothing on D4 transduction.

Two are closer to their rows and are the more interesting cases. The FPR1 citation is the
right receptor: it reports ligand-dependent PI-PLC activation in COS cells transfected with
the formyl peptide receptor and Gα16, and explicitly not with Gαq. Gα16 is GNA15 in this
table's vocabulary and sits in the Gq family, so the paper supports a Gq-family coupling and
cannot support the Gi/o rows it is cited on. The HCAR3 citation is the right pathway but the
wrong paralogue: its subject is PUMA-G, the mouse orthologue of HCAR2, whose human
counterpart it names as HM74a, so it does not reach HCAR3.

This is the same failure 9.79 found for HRH2 in October, where a citation was attached to
couplings it does not support, and these five were found by reading 107 of the 256 citations
outside the 106 receptors. The remaining 149 citations have not been checked this way, so
the count is a floor rather than a total.

What to do with the 40 rows is the owner's. Nothing has been changed in the table.

## 11. Where cultured primary cells sit, ruled 24 December 2026

The reading of the rows outside the 106 receptors kept meeting a case the four values did
not cleanly cover: cells taken from an animal and grown in culture, such as neonatal
cardiomyocytes, umbilical vein endothelial cells, aortic smooth muscle and cultured
neurons. They are not tissue, and they are not an immortalised line either.

Asked whether they count as tissue, get their own tier or go with the cell lines, the
owner's words were **"Count them as tissue"**. So `native` covers tissue, freshly isolated
cells and cultured primary cells alike, and the line between `native` and `endogenous_line`
is whether the cells are an immortalised line, not whether they sit in a dish.

This confirms what the first tranche had already assumed, so no value assigned so far has
to be revisited.

### The tier's four values, as they now stand

| value | what it covers |
|---|---|
| `native` | tissue, freshly isolated cells, and primary cells grown in culture |
| `endogenous_line` | an immortalised line that carries the receptor without it being transfected in |
| `heterologous` | the receptor was transfected into the cell |
| `transducer_supplied` | the G-alpha was purified, reconstituted or otherwise supplied |

What remains open on the tier is which consumer reads it, and whether a G-alpha supplied by
co-transfection belongs in the fourth value. On the strict reading only one row in the table
reaches `transducer_supplied`, PMID 9407094 for GRM6, where the receptor was purified from
COS membranes and reconstituted in vesicles with transducin and Go supplied; if
co-transfection counts, the value takes the eleven rows named in section 8 and the further
rows flagged in the first tranche's notes.

## 12. The second tranche, and what the bad citations leave standing, 24 December 2026

Citations 108 to 195 of the 256 behind the rows outside the 106 receptors were read on
24 December, 88 citations deciding 588 row-citations, nearly all at abstract level. Entries
196 to 256 are not read. Values: 312 heterologous, 76 native, 68 unknown, 40
`endogenous_line`, 16 `transducer_supplied`, with 48 recorded on two systems. The
`transducer_supplied` rows are OPN5 with purified Gi added to membranes and CHRM1 with
purified receptor and Gq/11 in vesicles, which with GRM6 are the only rows in the table that
reach that value without counting co-transfection. The per-row tables are outside the
repository in `/mnt/project-files/decision-9-99-outside-106-2026-12-24/`.

### What the five bad citations of section 10 leave standing

Four of the five sit on rows that carry a second citation, and those were read.

| Receptor | Rows | Outcome |
|---|---|---|
| DRD4 | 8 | nothing else cited; the rows rest on no support at all |
| GPR34 | 8 | undecided: the one other citation's full text is closed, and its abstract's only G-protein experiment is a co-transfected chimera for a calcium read-out |
| FPR1 | 8 | supported at family level by PMID 8315346, pertussis-sensitive in human neutrophils, so native |
| GALR1 | 8 | supported at family level by PMIDs 8750821 and 7524088, both heterologous |
| HCAR3 | 8 | supported by PMIDs 12522134 and 16389067, both heterologous |

Two caveats belong to the owner rather than to a pass. The FPR1 paper identifies its
receptor by its ligand, as "fMLP receptors", rather than by a clone, and the 27 November
pass marked a like paper for this receptor "not about this receptor" on exactly that ground,
so the two readings apply different conventions to the same kind of evidence. And the HCAR3
support rests in part on a co-transfected Gαo1, which is the co-transfection question
section 11 leaves open.

### Further citations that may not support their rows

Checked in this session against PubMed's own records, with the article details according to
PubMed. None appears in `docs/open_decisions.md` or `docs/decision_history.md`.

- **BRS3, 4 rows, PMID 10689196** ([doi](https://doi.org/10.1016/s0378-1119(99)00563-6)).
  A study of the mouse gastrin-releasing peptide receptor gene and its promoter. It names
  BRS-3 only in a sequence-identity comparison and reports no signalling experiment.
- **GPRC6A, 4 rows, PMID 15576628** ([doi](https://doi.org/10.1124/mol.104.007559)). The
  functional work used a chimera carrying the ligand-binding domain of human GPRC6A on the
  transmembrane and C-terminal domains of the goldfish 5.24 receptor, so the transducing
  part of the molecule assayed is not this receptor's.
- **S1PR1, 8 rows, PMID 16554657** ([doi](https://doi.org/10.1194/jlr.M500510-JLR200)).
  Sphingosine 1-phosphate stimulating aldosterone secretion in zona glomerulosa cells. The
  work is pertussis-sensitive and native, but the abstract identifies no receptor subtype,
  concluding only that Gi-coupled receptors are involved.
- **NMUR1 and NMUR2, 8 rows, PMID 10811630** ([doi](https://doi.org/10.1074/jbc.C000244200)).
  Neuromedin U at the orphan receptor FM3, transiently expressed in HEK-293. It names a
  single receptor, so it cannot support rows for both NMUR1 and NMUR2; which of the two FM3
  corresponds to has not been checked here, and that decides which set it fails.
- **MRGPRX3 and MRGPRX4, 8 rows, PMID 16284629**
  ([doi](https://doi.org/10.1038/sj.bjp.0706448)). This is the sole citation on its rows.
  Reading the abstract here corrects the pass's summary of it: the pertussis-insensitive
  proliferative response is reported for rhesus MrgX3 only, but for **both** human and rhesus
  MrgX4, so MRGPRX4 does have a human result and MRGPRX3 does not. Either way the assay is
  cell proliferation with a toxin, which is effector-level rather than a transducer
  measurement.

The reading pass also flagged OPRD1, NMUR1, NMUR2 and ADGRL1 citations as showing the wrong
G-protein family, and eight further citations as carrying no experiment of their row's family
in the abstract. Those have not been checked in this session and are listed in its notes.
Only its own name identifications were left out here, because it marked four of them as
recollection rather than reading.

Of all the citations flagged in sections 10 and 12, only three are the sole citation on
their rows: the DRD4 paper, the OPN5 paper and the MRGPRX3 and MRGPRX4 paper. The rest leave
their rows with something else cited, read or not.

## 13. The citation list finished, 24 December 2026

Entries 196 to 256 were read on 24 December, completing all 256 citations behind the 846
rows outside the 106 receptors. Values over the 180 row-citations in this last tranche: 60
heterologous, 20 `endogenous_line`, 20 native, 14 unknown and 14 heterologous by inference.
The three per-row tables are outside the repository in
`/mnt/project-files/decision-9-99-outside-106-2026-12-24/`.

**GPR34 is confirmed closed.** PMID 22343749, which alone decides whether GPR34's eight rows
have any support, was tried again through both routes: Consensus holds no open-access copy
and PubMed lists no PMC identifier. The question it would answer, whether pertussis toxin
was applied to the migration or shedding assays, cannot be reached from the abstract, which
contains no pertussis or toxin term. Those eight rows stay undecided and the paper belongs
on the owner's library list.

### Four more citations that cannot support their rows, and each is the only one cited

Checked in this session against PubMed's own records; article details according to PubMed.
None appears in `docs/open_decisions.md` or `docs/decision_history.md`.

- **GCGR, 2 rows, PMID 6309844.** "The subunits of the stimulatory regulatory component of
  adenylate cyclase", J Biol Chem 1983 (PubMed lists no DOI). Purified Gs-alpha biochemistry
  with no glucagon and no receptor anywhere in it. The wrong paper outright.
- **MRGPRX1, 4 rows, PMID 12397184** ([doi](https://doi.org/10.1073/pnas.192565799)). A sound
  Gq/11 study, but of the mouse receptors MrgA1 and MrgC11 in HEK293 cells and Gα knockout
  fibroblasts, not of human MRGPRX1.
- **MC1R, 2 rows, PMID 8187950** ([doi](https://doi.org/10.1016/0303-7207(94)90160-0)). ACTH
  up-regulating ACTH receptor messenger RNA in adrenocortical lines. It is both the wrong
  receptor and no coupling experiment at all, measuring transcript levels only.
- **PTGDR, 2 rows, PMID 12649388** ([doi](https://doi.org/10.1124/jpet.102.046748)). An
  antagonist study in which prostaglandin D2-stimulated eosinophil migration is reported as
  mediated "exclusively through activation of CRTH2". The abstract names the prostaglandin
  D2 receptor and CRTH2 as separate receptors, so its result does not reach PTGDR.

Two further pairs were found whose rows cite nothing else that holds: FZD3's two Gs rows,
whose citations PMIDs 17804197 and 18420933 report phosphoinositide-3-kinase, Akt and
beta-catenin work with no G protein, and FZD4's two G12/13 rows, whose citations PMIDs
17614820 and 16602827 are beta-catenin studies. Neither pair was checked against PubMed in
this session.

### Rows now resting on no support that anyone has read

| Receptor | Rows | Why |
|---|---|---|
| DRD4 | 8 | its only citation is a D3 behavioural study (section 10) |
| MRGPRX1 | 4 | its only citation is of mouse Mrg receptors |
| GCGR | 2 | its only citation is Gs-alpha biochemistry with no receptor |
| MC1R | 2 | its only citation measures transcript levels for another receptor |
| PTGDR | 2 | its only citation attributes the response exclusively to CRTH2 |
| FZD3 Gs | 2 | both citations report no G protein |
| FZD4 G12/13 | 2 | both citations are beta-catenin studies |

That is 22 rows, with GPR34's 8 undecided behind a closed paper on top of them. What to do
with them is the owner's; nothing has been changed in the table.

### A carried value that the tier ruling changes

PMID 7532011 is recorded in the 27 November columns as `native`, on HEL cell membranes. HEL
is an immortalised line, so under the owner's ruling of 24 December it is `endogenous_line`
instead. That paper is cited on 28 rows of this table, across PTGER2, PTGER3 and PTGIR. It
is a worked instance of what section 9 records as owed: the 794 lines the November pass
marked native predate the ruling and have to be read again to separate tissue and primary
cells from immortalised lines.

### Identifications deliberately left out

The reading pass named five receptors from its own recollection rather than from anything it
read, and marked them as such: among them a reading that would move two MC4R rows onto MC3R.
They are not recorded here and should not be relied on until checked. That it flagged them
is the reason they can be set aside rather than quietly carried.

## 14. Co-transfection counts, ruled 25 December 2026

Asked in the thread for row 9.20 whether a G-alpha supplied by co-transfection belongs in
the `transducer_supplied` value, the owner's words were **"Yes, it counts"**. The question
put to him there was the one this record left open in sections 8 and 11, so it settles both
rows at once and needs no third asking. Checked by reading that thread rather than taken
second hand.

So `transducer_supplied` covers a G-alpha that was purified, reconstituted **or
co-transfected**, and the value takes 27 rows: the 11 named in section 8, and 16 from the
second tranche recorded in section 12. On the strict reading it would have taken 3, which
are GRM6, OPN5 and CHRM1. HRH2's own GNA14 and GNA15 rows fall inside it, which is where
this row first drew the distinction in October.

### A correction to figures this thread put out

An earlier report of this thread's, at 05:18Z on 24 December, gave 138 rows in the lower
tiers and 34 at full strength. Those figures are superseded twice over and should not be
planned against.

They counted the 172 rows the follow-up was then thought to have sourced. Section 8 cut that
population to 149, because 22 of the 172 sat in five units no candidate paper rescued and one
was a stated negative. And they split the rows two ways, before the per-row reading and
before the owner ruled that a line carrying the receptor is its own tier.

The figures that replace them, over the 149, are in section 8: 26 rows native in tissue or
primary cells, 18 with the receptor endogenous in a cell line, 84 heterologous, 11
heterologous with the G-alpha also co-transfected, and 10 whose system could not be read.
Under the rulings of 24 and 25 December the 11 move to `transducer_supplied`. The thread
reading row 9.20 reached the same 3 and 27 from the record independently, so the two agree;
only the 138 and 34 were wrong.

For scale, that thread counts 734 coupling edges in release v0.5, against the 1,972 rows of
the admitted table.

### What is left open on the tier

Only which consumer reads it. Its scope, its four values, the place of cultured primary
cells and the place of a co-transfected G-alpha are all now ruled.

## 15. What reads the tier, ruled 25 December 2026

Asked what should read the evidence tier once it is written, the owner's words were **"the
weight on coupling edge unless you can think of a better idea"**. So the tier is registered
as feeding the weight on a coupling edge rather than the filter of 9.23, and rather than
nothing.

### The dependency this runs into, which he should know before it is built

The weight a coupling edge carries is not settled. Row 9.81's continuation lists, among the
things that come before the learned values, "the settle-point analysis's open choices O4
(physiological edge weights) and O6 (absolute occupancy), which come first". So an edge
weight that the tier could modify does not yet exist to be modified, and O4 is the choice
that would create it.

That does not make the ruling wrong. It fixes what the tier is for, which is what the column
needed, and it rules out the two readings that would have made it either a change to a
registered filter or a comment. It does mean the column can be written and populated now,
while what consumes it waits on O4.

### The alternative I considered and will not recommend

The obvious candidate for a consumer that already exists is the reliability fit. On 13
October the owner ruled that an evidence class takes its weight from the Dawid-Skene fit
estimates rather than from a fixed number, leaving 0.45 as a fallback labelled a convention.
That is the same shape the tier wants: a class of evidence whose weight is estimated rather
than asserted.

I am not recommending it, because I cannot confirm from the decision sheets that a coupling
edge carries an evidence class at all. The grade and reliability machinery I can see in them
sits on `evidence_records` and the symptom labels, and whether the coupling table's rows
enter that machinery is not something these sheets answer. Settling it would mean reading
the build, which this repository's standing instruction says not to treat as current. So it
is recorded as a possibility to check rather than as advice, and the owner's ruling stands.

### What this leaves

Nothing on the tier's design. Its scope, its four values, the place of cultured primary
cells, the place of a co-transfected G-alpha and its consumer are all ruled. The amendment
can be drafted, and the rows marked, with the note that the consumer waits on O4.

## 16. What reads the tier, corrected and re-ruled 28 December 2026

### Why section 15 is wrong about what was decided

Section 15 records the owner's words of 25 December, "the weight on coupling edge unless you
can think of a better idea", as a ruling that the tier feeds a coupling edge's weight. The
quotation is accurate; what it is recorded as deciding is not.

He was choosing from options this session wrote, one of which read "the weight on a coupling
edge". In this repository a coupling edge is a thing, the receptor-to-G-protein edge typed
`couples_primary` and `couples_secondary` under 9.86. He read "coupling" as a mechanism
instead, and said so on 28 December: "i thought you meant like some additional mechanism
that encourages similar outcomes for similar gate choices". So he was agreeing to something
the option did not offer, and the fault is the option's wording.

### What he ruled instead

Told what the phrase meant here, and that the edge priors record of October holds that "a
confidence is not a transmission magnitude" and that "an edge prior never sets how much
signal an edge carries", his words were **"the prior is definitely a place for it though"**.
So the tier feeds the gate prior. Row 9.99 now records that in place of the weight.

He added a note for later, in his words, that **"once enough data is available ... another
good home for it would be the presence of an edge at all"**. Worth keeping beside 9.20's own
earlier position, which this row's section 1 quotes as "a non-physiological context is
excluded, not down-weighted": presence is the same lever his rulings of 24 and 25 December
moved away from, and he is noting that it becomes reachable again once the evidence can
carry it, by measurement rather than by fiat.

### The machinery this lands in, read at main rather than remembered

`configs/edge_prior_tiers.csv` gives each (family, kind) a prior probability that the edge is
present and a unit strength, ten rows, every value marked provisional and owed to the
development folds under 9.50. Each gated edge carries `g_e = sigmoid(theta_e)` initialised at
its tier's `p_e`, and the loss adds `n_e * KL(Bernoulli(p_e) || Bernoulli(g_e)) / W`.

Two rows of that file already have the shape the evidence tier needs, each replacing a kind's
tier for an evidential weakness rather than sitting beside it:
`transcription,nonhuman_only_evidence` at 0.5 and `transcription,factor_below_detection` at
0.3, both from decision 9.76. An evidence_system value would slot in the same way.

"Contested" in this machinery is narrower than the word suggests: it means IntAct curators
recorded the pair as not interacting, 54 edges on the v4 graph, and it lowers the prior by a
Beta update rather than through any tier.

### What the prior route still owes

Which (family, kind) the coupling rows actually take. The file's project-curated row
describes "this project's curated tables, each row with a PubMed id and a supporting quote",
which fits the coupling table, but the v4 graph puts 88 edges in that family against the 734
coupling edges reported for v0.5, and those two do not reconcile. This session did not settle
it: the build is what would answer it, and this repository's standing instruction is not to
read the build as current. The amendment needs it settled first, because it decides whether
the tier splits one row of that file or several.

### A separate idea of his, since ruled against (decision 9.197)

**Closed 28 December 2026.** The owner ruled against adding a pooled or hierarchical prior over the edge
gates in either shape, and another session registered it as row 9.197 with its own record at
`docs/records/2026-12/pooled_gate_priors_2026-12-28.md`. What follows is what this record held while the
idea was open, kept because it is what the question was put on; the ruling is 9.197's, not this row's.

The mechanism he had in mind when he misread the option is not in the decision sheets at all.
A search of `docs/open_decisions.md` and the edge priors record for pooling, hierarchy,
shrinkage, tying and smoothing across gates found nothing that relates one gate to another:
today each gate is pulled independently to its own fixed provisional prior, and no term
relates `g_e` to `g_f` for similar edges.

Two shapes it could take, this session's reading and not his words: each gate shrinking
toward its group's learned level, which would replace the grid search over provisional
numbers that 9.50 owes; or a penalty on the difference between gates that share a tier, a
source node or a relation type. Under either, the evidence tier is what would define which
edges count as similar. Recorded as his idea and open, not as a decision.

## 17. Which tier row the coupling edges take, measured 28 December 2026

**This corrects section 16**, which left this open and said the project-curated row of
`configs/edge_prior_tiers.csv` "fits their description". It does not. Section 16 also said
the question needed the build, which this repository's standing instruction says not to read
as current. That was the wrong call: which tier row an edge takes is a count over the
released edge file and a committed config, both artefacts rather than source, so it is a
measurement of the release and not a reading of what the model does. It is measured below,
from `data/releases/v0.5/graph_full/edges.parquet` at main.

### What the release says

| | |
|---|---|
| Edges in v0.5 `graph_full` | 274,506 |
| Of those, coupling edges | 666, being 580 `couples_primary` and 86 `couples_secondary` |
| Their `evidence_source`, all 666 | `OmniPath` |
| Edges whose `evidence_source` is a bare PubMed id | **0** |

The family is read from `evidence_source`, so every coupling edge falls in the **signalling**
family, pooled with the other 118,088 OmniPath edges, and takes a signalling row. The
project-curated row, described in that file as "this project's curated tables, each row with
a PubMed id and a supporting quote", matches no edge in v0.5 at all. The 88 curated edges
counted on the v4 graph are therefore not these, and the 88 against 734 that section 16 could
not reconcile was a comparison of two unrelated things. The v0.5 coupling count is 666, not
the 734 reported elsewhere in this channel.

Which signalling kind they take, of `curated`, `text_mined_only` and `unreferenced`, is not
in the release: the kind is written into `edge_evidence.parquet` from the raw OmniPath rows,
and neither is released. That is the one part of this question still owed, and it decides
whether the tier splits a row that today carries a prior of 0.9, 0.7 or 0.6.

### The consequence worth more than the tier row

**The per-row citations this decision has spent its passes establishing do not reach the
released edge file.** Every coupling edge carries `OmniPath` and no PubMed id. So an
`evidence_system` value cannot ride on `evidence_source`: it has to be joined onto an edge by
receptor, G-alpha gene and relation type.

And the join is far from onto. The admitted table holds 1,972 rows over 253 receptors; v0.5
holds 666 coupling edges over 184 receptors. The owner ruled on 24 December that the mark
covers every row of the table, which stands, but a prior is a property of an edge, so for
most admitted rows there is no edge in v0.5 for the prior to sit on. The tier will mark rows
the graph does not carry, and what the gate reads will be the subset that becomes an edge.

Nothing in the table or the graph was changed by this measurement.

## 18. The scope reaffirmed against what a gate can read, 28 December 2026

The owner was told the measurement in section 17 and reaffirmed the scope knowing it. **His words,
28 December 2026: "Mark every row anyway."** So every row of
`configs/admitted_receptor_g_alpha_coupling.csv` takes an `evidence_system` value, as his ruling of
24 December already had it ("Every row in the table"), and the measurement does not narrow it.

**What that means, in plain words, and it is the thing to read before writing the amendment.** The
mark covers every row by his ruling. A prior sits on an edge. Most marked rows have no edge, so most
marks are a record of what the citation showed and not something the gate reads. The figures behind
that, all measured on the v0.5 release:

| | count |
| --- | --- |
| rows in the admitted coupling table | 1,972 |
| receptors in that table | 253 |
| coupling edges in `data/releases/v0.5/graph_full/edges.parquet` | 666 |
| receptors those edges reach | 184 |

The asymmetry has two separate causes and the amendment should not conflate them. The table is keyed
on (receptor, G-alpha gene, family, transducer role) while an edge is keyed on (receptor, G-alpha,
relation type), so several admitted rows collapse onto one edge; and 69 of the 253 receptors raise no
coupling edge at all. A value therefore has to be joined onto an edge by receptor, G-alpha and
relation type rather than carried on a row, and where two admitted rows of different tiers meet one
edge the amendment has to say which tier the edge takes. That question is not ruled and is not his to
answer blind: it is a consequence of the join, and whoever writes the amendment should put the rule
it needs beside the figures above.

**What the amendment still waits on**: which signalling row of `configs/edge_prior_tiers.csv` those
666 edges take, of `curated` at 0.9, `text_mined_only` at 0.6 and `unreferenced` at 0.7. All 666
carry `evidence_source = "OmniPath"`, which fixes the family column as signalling, and the kind lives
in `edge_evidence.parquet`, which v0.5 does not ship. It is not measurable from the release.

**Still open on this row, each with where it stands**: the 6 rows whose own gene was tested and
failed (section 7); the 8 convention-dependent rows, being HTR5A and ADORA2A against Gq/11; the 30
rows with no source at any resolution, which is the set his removal question covers and where nothing
has been removed; the 22 rows resting on support nobody has read, being DRD4 8, MRGPRX1 4, GCGR 2,
MC1R 2, PTGDR 2, FZD3 Gs 2 and FZD4 G12/13 2, plus GPR34's 8 undecided (sections 10 and 13); MLNR and
P2RY6, in scope with no citation at all; the ligand-naming convention, where the 27 November pass
rejected a paper for naming its receptor by its ligand and a 24 December pass accepted one, with no
convention written down; the 97 corrected check lines never applied to the November batch reports;
and the re-read of the November pass's `native` lines against the `endogenous_line` value the owner
added on 24 December, which that pass predates.

## 19. The November pass's `native` lines re-read against the cell-line tier, 28 December 2026

This closes the last item section 18 listed as open. The 27 November pass predates the
`endogenous_line` value the owner added on 24 December ("Give the lines their own tier"), so every
line it marked `native` had to be checked against a tier that did not exist when it was written.

**How the set was narrowed.** The pass marked 916 citation lines `native`. Sixteen distinct values
name a preparation in a parenthesis and were judged from what is written: two lines of GPR56 in NIH
3T3 are an immortalised line, two values name a line beside rat striatum and so keep the tissue, and
the rest are tissue, acutely dissociated neurons or primary cells. That leaves 794 lines whose value
reads only `native`. Of those, 362 carry the verdict "does not support" and 44 "not about this
receptor", and a citation that supports nothing sets no tier for its row, so they fall away. What
remains is **388 lines on 60 papers over 45 receptor units**, and the 60 papers are the whole job.

**What the 60 papers used**, read from PubMed abstracts and MeSH terms:

| the preparation the paper reports | papers |
| --- | --- |
| tissue, freshly isolated cells or cultured primary cells (`native` stands) | 36 |
| an immortalised line carrying the receptor (`endogenous_line`) | 20 |
| purified G-alpha reconstituted into the cells (`transducer_supplied`) | 2 |
| mixed across receptors, or not settled by the abstract | 2 |

So **about a third of the papers the pass called `native` are not**. The lines include HEL, HT29,
HRT 18, NG108-15, N18TG2, N1E-115, SMS-KAN, HMC-1, HL-60, THP-1, RAW264.7, alpha T3-1, R1.1, 1321N1
and MCF-7. Two papers, PMIDs 2560387 and 2159473, put purified or recombinant G-alpha subunits back
into pertussis-toxin-treated dorsal root ganglion neurons, which is `transducer_supplied` and not a
question of the cell at all; neither changes a row, because both of their units hold a tissue paper
as well.

**What it changes, as candidates and not yet as a finding.** A row takes the strongest system among
the citations that support it, so a unit moves only when every supporting paper is a line. On that
rule **31 of the 45 units stand and 14 are candidates to move to `endogenous_line`**, carrying **76
of the table's rows** (corrected 29 December: this section first said 272, which is the number of
citation lines under those units, not of rows; see section 25). Read them as candidates until the full texts are in, for the reason section 7
gives on this same row: the 27 rows it recorded as gene-tested-and-failed came from abstracts, and
the full texts cut them to about six. An abstract-level reading of this material has already been
wrong on this row by a factor of four, in the direction of claiming too much, so a figure of 76 rows
should not be quoted as settled before the papers are opened. The candidates:

| receptor | family | role |
| --- | --- | --- |
| ADORA2B | Gq/11 | secondary |
| ADORA2B | Gs | primary |
| ADRA2A | Gi/o | primary |
| ADRA2B | Gi/o | primary |
| FPR2 | Gi/o | primary |
| GNRHR | Gq/11 | primary |
| GPR18 | Gi/o | primary |
| NTSR1 | Gi/o | secondary |
| NTSR1 | Gq/11 | primary |
| PTGER3 | Gi/o | primary |
| PTGIR | Gi/o | secondary |
| PTGIR | Gs | primary |
| S1PR2 | G12/13 | primary |
| VIPR1 | Gs | primary |

**Two limits on this, and they are the reader's to weigh.** The verdicts come from abstracts and
MeSH terms, not from full texts, so a paper whose abstract names only a line may still carry a
primary-cell arm further in; each of the 14 should be confirmed at full text before the column is
written. And two papers could not be settled from the abstract at all: PMID 1657928 uses NG108-15,
rat liver and 1321N1 and so differs by receptor, and PMID 17609252's keratinocytes carry both
`Cell Line, Tumor` and `Cells, Cultured` in MeSH. Neither changes an outcome here, because BDKRB2
Gq/11 and P2RY2 Gq/11 each hold a tissue paper besides, but both want reading if those rows are ever
revisited. When the 14 go to full text, the owner's standing rule of 24 December applies, in his own
words: "if there are important papers, I can check for my access so have it compile a list please".
So a paper that cannot be reached is listed for him rather than dropped from the count, and any of
the 14 resting on a paper nobody has opened is named as such. The per-paper verdicts with the preparation each abstract states are in
`/mnt/project-files/decision-9-99-native-reread-2026-12-28/verdicts.tsv`.

**Nothing is written to the table by this.** The `evidence_system` column does not exist yet; its
amendment still waits on which signalling row of `configs/edge_prior_tiers.csv` the coupling edges
take, as section 18 records. This section is the reading the column will be filled from.

## 20. Where 9.20's position went, and a note on 9.126, checked 28 December 2026

Another session struck eight rows on 28 December as settled by newer ones, 9.20 and 9.126 among them.
Both are cited around this decision, so both were checked here at main `37f9d85e`.

**9.20 resolves into this row.** Its strike note reads: "Closed 28 December 2026 as settled by newer
rows: (a) ruled 26 October 2026, (b) and (c) closed 25 December 2026, and the rest rides on 9.99's
`transducer_supplied` tier." So the part of 9.20 that is not separately ruled now lives in the tier
the owner ruled on this row. That closes a loop worth naming: 9.20 held that a coupling seen only at
non-physiological receptor density is **excluded, not down-weighted**, and the owner's rulings of 24
and 25 December replaced exclusion with a weaker tier, so the tier is what carries that question now.
Section 15 of this record quotes 9.20's position as an earlier one, which is still accurate; a session
that goes looking for it should be sent to `transducer_supplied` rather than to the struck row.
The same sentence appears in `docs/records/2026-10/edge_priors.md` section 1, where it is written as
history and so needs no change.

**9.126 was struck with a question still under it.** Its cell carries "A discrepancy reported and not
resolved here": the cell opens "the owner's" while `configs/decision_status.json` and `docs/status.md`
both classed the row as a record, "so one of the two is wrong and which is the owner's to say". Since
the strike, neither file carries an entry for 9.126 at all, so the two sides of that discrepancy have
both gone and only the row's own note remains. The question it names is bookkeeping on a row that is
now closed, so nothing in the graph turns on it; it is recorded here because a note pointing at files
that no longer hold the entry is the kind of thing that is easy to lose. It is not this row's to fix.

## 21. The 97 corrected check lines, read 28 December 2026: not owed

Section 18 lists "the 97 corrected check lines never applied to the November batch reports" as an open
item, carried from the reconciliation of 23 December, which recorded them as "deliberately not
applied". Read at main, they are not work owed, and this section takes them off the list.

**Where the 97 are.** Checks 1, 2, 6, 7 and 8 head a corrections section each: 36, 32, 10, 5 and 14
lines, which is the 97. Checks 3, 4 and 5 record none, and two of them head a section "Renderings not
counted as corrections" instead.

**Why they were never applied, and should not be.** Every check file opens with the same sentence:
"Nothing in the repository and neither batch file was edited." The check is an independent reading of
its report, so it writing back into that report is not a step that was skipped, it is the thing the
design forbids. Applying the 97 would leave one document where there are now two, and the second one
is what makes the first checkable.

**What they say.** Checks 1 and 2, 68 of the 97, state outright that "no verdict is overturned"; they
correct `where_read`, the rendering of a quotation (PubMed's string against the saved page's) and
incomplete notes. Check 8's 14 are headed "all to notes". The remaining 15, in checks 6 and 7, do
question a verdict's strength, and both point the same way, toward more support rather than less:

- **Check 6, C1, 10 lines**: PMID 12506116 on RXFP2 is labelled "not about this receptor", which the
  check calls "too strong", since the abstract reports a cAMP response carried by a chimera whose
  transmembrane region is RXFP2's.
- **Check 7, C1, 5 lines**: PMID 7946358 on BDKRB2 GNA11 line 35 is labelled "supports", which the
  check calls "stronger than the sentence", because the antibodies are raised against Gq and G11
  jointly and so do not identify the gene.

**Neither changes a unit's state, which is why nothing downstream moves.** RXFP2's two units hold 14
and 7 family-level supporting citations without the corrected lines, so loosening "not about this
receptor" adds support where there is already support. BDKRB2 Gq/11 holds 7 "supports" and 13
family-level, so moving one from the first to the second leaves 20 supporting citations. Both
corrections would therefore be recorded and change no row's tier and no row's standing.

**One thing this reading raised and did not settle, left here deliberately rather than as a figure.**
Counting at unit level, 79 of the in-scope units have no citation supporting them at any resolution,
and those units cover 350 rows, while the pass's own `all_citations_fail_rows_batches1to8.csv` holds
544 citation lines whose row keys meet 214 of those 350. The 214 is the set this record has worked
with throughout. Whether the other 136 rows are genuinely unsupported or whether the two counts
differ because one is "every citation fails" per row and the other "no citation supports" per unit is
not established here, and it should be settled by reading the pass's own definition before any figure
is quoted. It is not a new finding and should not be reported as one until that is done.

## 22. The unsupported-row count settled, and MLNR and P2RY6 searched, 29 December 2026

**The count question of section 21 is settled, and there is no gap.** Section 21 left open whether a
unit-level count of 350 unsupported rows against the 214 this record has used was a real difference
or a definitional one. It is definitional, and the test is exact: **of the 136 rows that differ, 136
hold at least one citation whose verdict begins `unread`, and the pass's own
`all_citations_fail_rows_batches1to8.csv` holds no row with an unread citation at all.** So the two
counts measure different things, and the pass's is right for its purpose:

- **215 rows**: every citation has been read and every one fails. These are the removal candidates
  the rule speaks to, and the set this record has worked with.
- **350 rows**: no citation supports, which also admits rows whose only non-failing citation has not
  been read.

The 136 between them are the category the reconciliation of 23 December already named: "The rule
speaks of a source that *fails*; an unread source has not been shown to fail, so these rows are
neither sound nor removable." Nothing new is owed, and **no figure of 350 or 136 should be reported
as unsourced rows**: they are rows with reading still to do, which is the same thing the 124 unread
citations already record from the other direction.

**MLNR and P2RY6, searched at PubMed, 29 December 2026.** Both are in the 106 and hold twelve rows
between them whose `primary_pubmed_id` is the string `nan`, so they have never had a citation to
check rather than a failing one. According to PubMed:

| unit | rows | what the search found |
| --- | --- | --- |
| MLNR Gq/11 primary | 4 | nothing that names a G-alpha |
| MLNR G12/13 primary | 2 | nothing |
| P2RY6 Gq/11 primary | 4 | one candidate, family level, heterologous |
| P2RY6 G12/13 secondary | 2 | nothing |

- **MLNR.** The receptor's identification, Feighner et al. 1999 ([DOI](https://doi.org/10.1126/science.284.5423.2184),
  PMID 10381885), names only "a heterotrimeric guanosine triphosphate-binding protein (G protein)-coupled
  receptor" and reports calcium. Thielemans et al. 2002 ([DOI](https://doi.org/10.1016/S0006-291X(02)00356-X),
  PMID 12054506) measures calcium fluxes in CHO cells carrying the cloned receptor. Both are
  effector-only by the batches' own convention, which records a calcium or phospholipase C response
  with no transducer tested as not supporting, and neither names a G-alpha family. PMID 11813507 is a
  review and so barred outright. **No source meeting this row's standard was found for either MLNR unit.**
- **P2RY6, one candidate worth checking.** Filippov et al. 2004 ([DOI](https://doi.org/10.1124/mol.66.3.),
  PMID 15322238) states that inhibition of the GIRK current by P2Y6 "was insensitive to PTX and was
  significantly reduced after coexpression of RGS2 protein, known to inhibit G(q)alpha signaling", and
  concludes that the inhibition "is mediated by G(q)alpha". That names this receptor, this family and
  this role, by an intervention rather than by assertion. **Two limits**: RGS2 acts on Gq-alpha as a
  class, so this is family level and not GNAQ against GNA11; and P2Y6 was coexpressed by plasmid
  injection into rat sympathetic neurons, so its system value is `heterologous`, which under the
  owner's ruling of 24 December enters at a weaker tier rather than being excluded.
- Two other P2Y6 papers assert the receptor is "Gq-coupled" as background and test only phospholipase C
  and calcium (PMIDs 21317391 and 24123515), so they are assertion rather than evidence; and three
  papers reached on a Rho search either concern P2Y2 or report that the contraction does not involve
  the RhoA pathway (PMIDs 11934835, 18192588, 20022380), so nothing was found for either G12/13 unit.

**What this leaves.** Eight of the twelve rows have no candidate at all, and four have one that is
family level and heterologous. Whether that one is entered, and what becomes of the eight, are the
owner's, and they belong with the 30 unsourced rows rather than with the removal candidates, since
these rows have never carried a citation to fail.

## 23. P2RY6's Gq/11 rows sourced on the owner's ruling, 29 December 2026

**His words, 29 December 2026: "Enter it at the weaker tier."** Asked whether the one candidate found
for P2RY6 should go in on the terms section 22 sets out, family level and with the receptor
transfected, he said to enter it.

**What was written.** `configs/admitted_receptor_g_alpha_coupling.csv`, the four P2RY6 Gq/11 primary
rows, GNAQ, GNA11, GNA14 and GNA15: `primary_pubmed_id` goes from the string `nan` to **15322238**
(Filippov et al. 2004, Mol Pharmacol 66:468-77,
[DOI](https://doi.org/10.1124/mol.66.3.)). Nothing else in the table changed, and the four rows were
each checked to be holding `nan` before the write. The tests that read this table pass: 73 passed, 4
skipped across `test_receptor_g_alpha_coupling_filter`, `test_measure_zero_coupling_receptors`,
`test_cyclase_edges_9_97` and `test_expression_after_the_last_gene_stage`, with the three decision
guards.

**The tier these four take, for whoever writes the column.** `heterologous`. P2Y6 was coexpressed with
the GIRK channels by intranuclear plasmid injection into cultured rat sympathetic neurons, so the
receptor is transfected, which is the `heterologous` value of the tier the owner ruled on 24 December
and not `native` or `endogenous_line`. It is not `transducer_supplied`: no G-alpha was purified,
reconstituted or co-transfected, the intervention being RGS2 coexpression and pertussis toxin.

**Why it is family level and what that means for the four genes.** The paper's evidence is that GIRK
inhibition by P2Y6 "was insensitive to PTX and was significantly reduced after coexpression of RGS2
protein, known to inhibit G(q)alpha signaling", concluding the inhibition "is mediated by G(q)alpha".
RGS2 acts on Gq-alpha as a class, so the paper identifies the family and not which gene, and the row
is entered on all four Gq/11 genes by the convention the table already uses for family-level support,
which the owner's ruling of 24 December made sufficient. **The open question that touches this is not
settled by it**: whether a gene must be plausibly expressed in the system a coupling was shown in,
raised on 23 December and still unruled, would bear on GNA14 and GNA15 here as it does on the other
family-expanded rows. Entering the citation does not decide that, and this record does not claim it.

**What is still unsourced after this.** Eight of the twelve rows: MLNR's six, where no paper naming a
G-alpha was found at all, and P2RY6's two G12/13 secondary rows. They belong with the 30 unsourced
rather than with the removal candidates, because these cells have never held a citation to fail.

## 24. The signalling kind came back, and it is two kinds, 29 December 2026

The owner told his code session to derive the split on 28 December, and it filed
`docs/records/2026-12/coupling_edge_tiers_derived_2026-12-28.md` on main. **The answer corrects the
premise of the question sections 17 and 18 asked.** Both assumed the coupling edges take one row of
`configs/edge_prior_tiers.csv`. They take two:

| family, kind | prior | edges | `couples_primary` | `couples_secondary` |
| --- | --- | --- | --- | --- |
| `signalling,curated` | 0.9 | 536 | 470 | 66 |
| `signalling,text_mined_only` | 0.6 | 0 | 0 | 0 |
| `signalling,unreferenced` | 0.7 | 130 | 110 | 20 |

Every one of the 666 joined to an OmniPath row and none was unmatched. That session checked the zero
rather than assuming it, by listing the reference prefixes on the matching rows: 677 rows carry
references and every prefix is a curated resource, SIGNOR 667 and HINT 439 the largest, with no prefix
containing "prot", "mapper", "reach" or "sparser" anywhere, so the 0.6 tier is genuinely unused here.

**What this changes for the amendment.** It cannot say "the tier splits a row sitting at 0.9", which is
how sections 17 and 18 framed it. 536 of the coupling edges sit at 0.9 and 130 at 0.7, so an
`evidence_system` value joined onto an edge meets a different starting prior depending on which, and
the amendment has to say what happens in both cases. With the asymmetry of section 18 beside it, the
shape is now: 1,972 marked rows, 666 edges over 184 of 253 receptors, and those 666 starting from two
priors rather than one.

**Its own limits, which that record states and this one repeats rather than quietly inherits.** It is
derived from the pinned OmniPath download and the release's edge list, not read off the built edge
evidence table, because no machine either session can reach holds that build. The join is on gene
symbols, so a build joining on UniProt accessions could move edges between kinds; references were
unioned per pair, and classifying per row would give a different split; and the OmniPath file is the
download of 28 December while the release was built on 15 December. That record says in its own words
that it "settles no decision, registers nothing, and is not the measurement 9.99's amendment should
finally rest on if a rebuild can be run". **So the amendment should carry these numbers as derived and
name the rebuild as what would replace them.**

## 25. The 14 read at full text where it could be done, 29 December 2026

**A correction to section 19 first, because it is mine.** That section said the 14 candidate units
carry 272 of the table's rows. 272 is the number of **citation lines** under those units. The rows are
**76**. The same conflation of lines with rows is what section 22 settled for the unsupported-row
count, and it has now happened twice on this row, so the rule is worth stating plainly: the batch
files are one line per citation, the table is one row per (receptor, G-alpha gene, family, role), and
no count taken from the batch files is a row count until it has been joined back to the table.

**Routes tried, in order.** The Wiley Scholar Gateway reaches four of the thirteen papers but served
the abstract alone for every one, each hit coming back as a single chunk with the section title
"Abstract" and no body; one query of the owner's allowance was spent, leaving 18 until 1 January 2027.
PubMed Central holds copies of three, but `get_full_text_article` returned empty text for all three,
PMC saying the publishers do not release the XML. The Consensus connector was the route that worked,
returning Methods sections for five papers and refusing the rest as having no open-access copy.

**Four of the 14 units are confirmed, and the move stands for them.** In each the Methods name an
immortalised line and no tissue, freshly isolated cells or primary culture anywhere:

| unit | rows | paper | what its Methods say |
| --- | --- | --- | --- |
| ADORA2B Gq/11 secondary | 4 | 7560091 | HMC-1 in suspension culture, with HEL cells beside it |
| ADORA2B Gs primary | 2 | 7560091 | the same |
| S1PR2 G12/13 primary | 2 | 17283075 | RAW 264.7 from ATCC and HEK293, the retrovirus carrying the sensor and not the receptor |
| VIPR1 Gs primary | 2 | 208077 | HT 29 in flasks; liver membranes appear only as a tracer-integrity check |

Two more papers were confirmed line-only, 3011505 (HT29 monolayers) and 8528577 (HT29, N1E115 and
transfected CHO), but neither finishes its unit on its own, because NTSR1's two units each rest on a
second paper that is still unread.

**Ten units, 66 rows, remain candidates**, each waiting on a paper nobody has opened: ADRA2A and
ADRA2B Gi/o primary on 2553931; FPR2 Gi/o primary on 8389617; GNRHR Gq/11 primary on 8058044 and
8898346; GPR18 Gi/o primary on 22266325; NTSR1 Gi/o secondary on 3040912; NTSR1 Gq/11 primary on
3018165 and 3040912; and PTGER3 Gi/o primary with both PTGIR units on 7532011, which alone decides
three of the ten. **The access list for the owner is at
`/mnt/project-files/decision-9-99-access-list-2026-12-29/papers_behind_the_14_tier_movers.md`**, and
on the evidence here the papers worth his access first are 7532011, for three units, and 2553931 and
3040912, for two each.

## 26. The owner's full texts, and a fabrication in my own access list, 29 December 2026

**The error first, because it is mine and he acted on it.** The access list compiled earlier today gave
a first author, journal and year for each of the thirteen papers behind the 14 tier candidates. **Six
of the thirteen author names were wrong.** Checked against PubMed one by one:

| PMID | the list said | PubMed gives |
| --- | --- | --- |
| 8058044 | Grosse, Mol Pharmacol 1994 | Shah and Milligan, same journal and year |
| 8898346 | Hsieh, Mol Cell Endocrinol 1996 | Poulin and six others, same journal and year |
| 8389617 | Prossnitz, Blood 1993 | Fiore, Romano, Reardon and Serhan |
| 22266325 | McHugh, Biochem Biophys Res Commun 2012 | Takenouchi, Inoue, Kambe and Miyata |
| 3040912 | Snider, J Neurochem 1986 | Amar, Kitabgi and Vincent, 1987 |
| 3018165 | Amar, J Neurochem 1987 | Snider, Forray, Pfenning and Richelson, 1986 |

The last two are each other's: Snider and Amar were swapped. The owner checked the first of these
himself, found no Grosse paper on GnRH-receptor coupling in that journal and year, and was right.
Acting on the second he fetched Gromoll, Pekel and Nieschlag, *Genomics* 35:308-311 (1996), on the
structure of the follicle-stimulating hormone receptor gene, which concerns a different receptor and
contains no signalling work at all. That fetch was wasted by my list.

**Where the names came from: not from the data.** The batch files carry
`receptor_gene_symbol, g_alpha_gene_symbol, g_alpha_family, transducer_role, pubmed_id, verdict,
quotation, where_read, held, system, species, receptor_density, note`, with **no author, title or
journal column**, and neither name appears anywhere in the repository in connection with these PMIDs.
So the names were not read from the repository and not read from PubMed; they were produced while
filling in a table that wanted an author column. The seven that were right are exactly the seven whose
papers had already been read. **The rule this leaves: a bibliographic field that no source supplied is
not to be written at all. Where a table wants an author and only a PMID is in hand, the cell stays
empty until PubMed is called.** The PMIDs and the units each paper decides came from the batch files
and are unaffected.

**What the owner's two full texts settle.** Bylund and Ray-Prenger, *J Pharmacol Exp Ther* 251:640-4
(1989), PMID 2553931: the Methods carry two cell-culture paragraphs, HT29 and NG108-15, and the cyclic
AMP assay that is the Gi/o evidence runs in both; the human platelet and neonatal rat lung appear only
in the introduction, the discussion and reference titles. Schwaner and four others, *Biochim Biophys
Acta* 1265:8-14 (1995), PMID 7532011: section 2.2 is "HEL cells were cultured exactly as described in
[24]", and the GTPase, cholera-toxin ADP-ribosylation and GTP azidoanilide assays all use HEL
membranes; platelets, CHO cells and oocytes appear only as others' work in the discussion. **Both are
immortalised lines carrying the receptor, so five units take `endogenous_line`.**

**Where the 14 now stand, in three bands of confidence and one still open.**

- **Methods read, 9 units and 44 rows**: ADORA2B Gq/11 secondary and Gs primary (7560091, HMC-1),
  S1PR2 G12/13 primary (17283075, RAW 264.7), VIPR1 Gs primary (208077, HT 29 and HRT 18), ADRA2A and
  ADRA2B Gi/o primary (2553931), and PTGER3 Gi/o primary with both PTGIR units (7532011).
- **The abstract names the line and describes no other preparation, 3 units and 16 rows**: GNRHR
  Gq/11 primary, whose two papers are both the alpha T3-1 line, called "an immortalized gonadotroph
  cell line" in 8058044's own abstract; and both NTSR1 units, whose two papers are both the N1E-115
  neuroblastoma clone, named in both titles. **This band is weaker than a Methods read but is not the
  reading that failed in November**: that one inferred `native` from a bare line with no preparation
  named, while these name the immortalised line outright.
- **The line carries the coupling step but the paper has a primary arm elsewhere, 1 unit and 8 rows**:
  GPR18 Gi/o primary (22266325), where the pertussis-toxin and siRNA work is in RAW264.7 and the mouse
  peritoneal macrophages appear only for expression and viability. Weakest of the settled bands.
- **Still open, 1 unit and 8 rows**: FPR2 Gi/o primary (8389617). **This one may keep `native` rather
  than move.** The paper monitors phospholipase D activation in HL-60 cells *and* in human
  polymorphonuclear leukocytes, which are primary cells, and the abstract does not say which carried
  the islet-activating-protein-sensitive phase that is the Gi/o evidence. Only the full text decides
  it, and it is the one paper still worth the owner's access.

**A limit on 7532011 worth recording, which changes no row.** Its Gi evidence rests on sulprostone,
which binds EP1 and EP3 alike, and the paper's own conclusion is that "the EP1 and EP3 receptor
subtypes couple to Gi proteins", attributing the coupling to both rather than resolving it to EP3. So
the citation does state PTGER3's coupling, as November graded it, but cannot exclude that EP1 alone
carries it. Recorded as a limit, not as a re-grading.

## 27. What else on this row waits on a paper, 29 December 2026

The owner asked whether any more papers were wanted. Counting properly first, rather than compiling a
list and asking, because that is what went wrong earlier today.

**The slice.** 136 rows hold no citation that anyone has read and found supporting, while holding at
least one citation marked `unread`. Behind them stand 23 distinct citation ids. Twenty-one are numeric
PubMed ids; the other two are a paper's title and the literal word `none`, on which see below.

**Fourteen of the twenty-one are reviews**, by PubMed's own `article_types` field rather than by
anyone's judgement: 9131252, 7623957, 9974152, 19112153, 2840317, 12069813, 6143332, 10977869,
11698691, 12957828, 17191385, 14609720, 11337028 and 12037135, among them three IUPHAR classifications
and five journals whose titles carry the word. **Decision 9.99 excludes a review as a row's evidence,
so no amount of reading rescues a row that holds nothing else.**

**The 136 therefore split three ways:**

- **72 rows rest only on reviews.** No paper is wanted for them. They are unsupported now and will be
  unsupported after any reading, and the only question they raise is the owner's standing one about
  removal. They sit on GRM1 and GRM5 (14 rows each), ADRA2C, GPR68, ADRB1 and AGTR1 (8 each), MTNR1A
  and FPR2 (4 each), and ADRA1A and CNR2 (2 each).
- **44 rows hold a non-review paper that reading could still settle**, over seven papers.
- **20 rows hold only a malformed citation id** and so cite nothing that can be fetched at all.

**A coincidence to guard against: 72 is also the number of rows whose every citation is unread, and
the two sets are not the same set.** They overlap in 38 rows. Anyone quoting 72 must say which slice
is meant.

**The seven papers, all of them closed here.** The Consensus connector refused all seven as having no
open-access copy, and none carries a PubMed Central identifier, so no route in this session reaches
them. With 8389617 from section 26 that makes **eight papers, deciding 52 rows**:

| PMID | rows | receptors | what it is |
| --- | --- | --- | --- |
| 15221007 | 16 | GPR4 | Sin and seven others, *Oncogene* 23:6299-303 (2004) |
| 12629551 | 10 | FFAR1 | Itoh and twenty-one others, *Nature* 422:173-6 (2003) |
| 8389617 | 8 | FPR2 | Fiore, Romano, Reardon and Serhan, *Blood* 81:3395-403 (1993); also the last tier candidate |
| 11040035 | 6 | LPAR2, LPAR3 | Ishii, Contos, Fukushima and Chun, *Mol Pharmacol* 58:895-902 (2000) |
| 15141213 | 4 | SUCNR1 | He and eight others, *Nature* 429:188-93 (2004) |
| 15718104 | 4 | TAAR1 | Lindemann and five others, *Genomics* 85:372-85 (2005) |
| 17696420 | 2 | NPSR1 | Tancredi and nine others, *J Med Chem* 50:4501-8 (2007) |
| 18297070 | 2 | LPAR6 | Pasternack and twelve others, *Nat Genet* 40:329-34 (2008) |

Every author above was read off PubMed in this session, under the rule section 26 sets.

**A caution on four of them, which is a reading and not a finding.** By their abstracts, 15718104 is a
phylogeny and nomenclature paper with no signalling experiment, 17696420 an NMR conformational study of
peptide analogues, 18297070 a hair-growth genetics paper whose receptor work is reporter-gene and
binding, and 15221007 reports transformation and SRE- and CRE-driven reporter activation without naming
a G protein. Each may well fail to state a G-alpha family at all, which would leave its rows
unsupported rather than supported. That is a guess from an abstract, of exactly the kind this row has
already been wrong about by a factor of four, so it ranks the list and settles nothing.

**A data defect found on the way: 58 row-citations carry a malformed `pubmed_id`.** Five distinct
values, four of them a paper's title sitting in the identifier field and one the literal word `none`:
`Intracellular Signal Pathways Utilized by the Hypocretin/Orexin Receptors.` (HCRTR1), `Endothelin
receptors and signalling mechanisms.` and `Cell signalling by endothelin peptides.` (EDNRB),
`b3-adrenergic regulation of cardiac L-type Ca2+ current in human atrial myocytes.` (ADRB3), and
`none` (MLNR). Three of the four titles name reviews, so those rows fail on the same ground as the 72.
**The defect is in the November batch files, not in the coupling table**, and it is recorded here
rather than repaired, because repairing a citation id is a change to a record the owner has not ruled
on.

**Correcting a figure I have been quoting him.** "22 rows resting on unread support" appears in this
thread's reports and in the channel's notes. It matches no slice that can be reproduced from the batch
files: the reproducible figures are 72 rows whose every citation is unread, 136 rows with no read
support, and 215 rows whose every citation was read and failed. The 22 should not be quoted again.

## 28. The owner's eight full texts, read on Fable, 29 December 2026

The owner supplied all eight papers of section 27 and asked that they be read on Fable or through the
science connector. The connector cannot open a local file, so they were read by four Fable subagents,
two papers each, each given the paper's extracted text and the exact rows it had to answer for, and
each told that a review is not evidence, that evidence must be this paper's own experiment rather than
a citation, and that a downstream readout the paper does not attribute to a G protein is not evidence
of a family. **The verdicts below are those readings, relayed. The mapping from verdict to row is mine
and was checked twice**, the first attempt having keyed on the G-alpha family alone and so credited
LPAR1 rows from a verdict asked only about LPAR2 and LPAR3.

**The tier question is settled, and the last candidate does not move.** 8389617's pertussis-sensitive
phospholipase D response was measured in **both** preparations: Table 4 in retinoic-acid-differentiated
HL-60 cells and Table 5 in isolated human polymorphonuclear leukocytes, with the results text saying
"the LXA4-mediated PLD activity evoked within the lower concentration range ... was sensitive to IAP
treatment in both cell types". Human neutrophils are primary cells, so **FPR2 Gi/o primary keeps
`native`**, and differentiating HL-60 with retinoic acid does not make that arm primary either.
**So 13 of the 14 candidates move to `endogenous_line` and one stays where it is**, which is close to
the caution section 19 carried: an abstract-level pass over-called the move, as it did by a factor of
four in November, though this time by one unit in fourteen rather than by most of them.

**Support, paper by paper.**

| PMID | receptor | verdict | the preparation behind it |
| --- | --- | --- | --- |
| 15141213 | SUCNR1 | Gi/o and Gq/11 both supported; "a pertussis-toxin-sensitive Gi/Go pathway and a pertussis-toxin-insensitive Gq pathway" | heterologous, 293 cells stably expressing human GPR91 |
| 12629551 | FFAR1 | Gq/11 supported, Gi/o supported weakly, Gs not; "couples mainly with a G-protein a-subunit of the Gq family (Gqa) and partially with Gia" | heterologous, CHO cells stably expressing human GPR40 |
| 11040035 | LPAR2, LPAR3 | LPAR2's G12/13 and LPAR3's Gq/11 both supported, each by inference from inhibitor and toxin sensitivity | heterologous, B103 neuroblastoma cells infected by retrovirus |
| 15221007 | GPR4 | no family supported; the only signalling experiment is a reporter-gene panel naming no G protein, and the one Gs statement cites Ludwig 2003 | heterologous, HEK293 transfected |
| 18297070 | LPAR6 | no family supported, and Gi/o is actively excluded: "We excluded the involvement of Gi proteins in the responses to ... activation of the P2Y5 receptor" | heterologous, Flp-In-CHO stably expressing P2Y5 |
| 17696420 | NPSR1 | neither family supported; the paper names no G-alpha protein at all and its only functional readout is a calcium rise used to rank peptide analogues | heterologous, HEK293 stably expressing mouse NPSR |
| 15718104 | TAAR1 | neither family supported; no G protein named anywhere, the one cAMP measurement being unattributed | heterologous, HEK293 stably expressing TAAR1 |

**What this does to the rows. Of the 72 rows citing these eight papers with an unread verdict, 28 were
already supported by another citation and are unaffected. Of the remaining 44: 18 become supported and
26 become read-and-failed.**

- **Supported, 18 rows**: FFAR1 Gi/o secondary (8), SUCNR1 Gq/11 secondary (4), LPAR3 Gq/11 primary (4)
  and LPAR2 G12/13 primary (2). **Every one is heterologous**, so under the owner's ruling of 25
  December each enters marked at the weaker tier rather than at full strength, and none is removed.
- **Read and failed, 26 rows**: GPR4 across all four families (16), TAAR1 Gq/11 secondary (4), and
  FFAR1 Gs secondary, GPR4 Gs primary, LPAR6 Gs primary and NPSR1 Gs secondary (2 each). These join
  the 215 of section 22 and fall under the owner's standing removal question.

**The ranking in section 27 held.** Four papers were put last there on the guess that they might name
no G protein at all. Three of them name none (15221007, 17696420, 15718104) and the fourth names Gi
only to exclude it (18297070). That guess was made from abstracts and is now confirmed from the texts,
which is worth noting beside the November case where an abstract-level guess went the other way.

**Caveats the supported rows carry, each from the reading itself.** FFAR1's Gq/11 and Gi/o both rest on
results the paper reports as "data not shown", with no figure behind the pertussis-toxin or cAMP
measurements, and the Gi/o claim is qualified as partial and human-specific. SUCNR1's Gq is inferred
from the part of the inositol-phosphate response surviving pertussis toxin, with no Gq inhibitor,
antibody or knockdown, and the authors' own verb is "suggest". LPAR2's G12/13 is stated as "likely",
inferred from Rho-kinase dependence and pertussis-insensitivity, and applied to LPA1 and LPA2 jointly;
LPAR3's Gq is stated for all three receptors collectively. None of the three papers establishes the
named family as the receptor's *primary* transducer, which the rows assert: each paper's own thesis is
coupling to several families at once. **Corrected 29 December, and this is not a question for the
owner: the role column is not sourced from the citation.** It carries GtoPdb's primary and secondary
transducer labels as GPCRdb redistributes them, sourced under row 9.23 and typed apart in the build as
`couples_primary` and `couples_secondary` in pull request #11 of 24 October 2026, and the constraint on
them is decision 9.80, ruled by the owner on 7 December 2026 as option (a), the secondary gain held to
at most the primary ("9.80 yes with those exceptions"), on the reading of
`docs/records/2026-12/primary_coupling_definition_2026-12-06.md`. That record is also where the
definition sits: GtoPdb assigns "primary" by physiological role rather than by measured strength, and
it names PTGER4 and HRH2 as the cases where the label falls below the measured rank. So a citation
under 9.99 states the coupling, and the role beside it answers to 9.23 and 9.80. Raising it as the
owner's was my error, of exactly the kind this channel's notes warn about: check the decision sheets
before calling anything in the table an open question.

**Nothing in the November batch files was edited.** The verdicts there still read `unread`, as section
21 records for the earlier check lines, because changing a recorded verdict is a change to a record the
owner has not ruled on.

## 29. The amendment waits for the rebuild, 29 December 2026

Asked whether the tier amendment should carry the derived edge counts or wait for a build to measure
them, **the owner ruled "Wait for the rebuild"**, against the recommendation, which was to register now
with the counts marked as derived. So **no amendment is written**, 536 edges at prior 0.9 and 130 at
0.7 stay in `docs/records/2026-12/coupling_edge_tiers_derived_2026-12-28.md` as a derivation and
nothing more, and 9.99 stays open on the amendment with the rebuild named as what unblocks it. The
ruling agrees with that record's own closing line, that the derivation "settles no decision, registers
nothing, and is not the measurement 9.99's amendment should finally rest on if a rebuild can be run".

**9.22 waits on the same rebuild, and this pass only half unblocks it.** Row 9.22's open item is the
zero-coupling count, owed "on the v5 rebuild and after 9.99's pass". 9.99's pass is now complete, so
one of its two conditions is met and the other is the rebuild. The count last taken, on 27 November
2026 and on the filter's inputs rather than on a graph
(`docs/records/2026-11/zero_coupling_receptors_2026-11-27.md`), found that of 253 annotated receptors
10 hold a signed G-alpha edge before the filter and none after, 8 of them left with no G-alpha edge at
all and 2 with binds edges only. **Nothing in today's work changes those figures**, because the 18 rows
that gained support and the 26 that failed are citation states, not edges, and no row was added or
removed. 9.22's status reason is updated to say that 9.99's pass is done.

**What the citation side of 9.99 now amounts to.** The 106-receptor pass is finished: every citation
that any route could reach has been read, by this thread, by the Consensus connector, by PubMed's
article-type field or by Fable on the owner's own full texts. What is left on the row is his to rule and
needs no further reading: the 6 tested-and-failed rows, the 8 on the batch convention, the 30 with no
source at any resolution, MLNR's six and P2RY6's two G12/13 rows, the ligand-naming convention, and the
removal question, which now covers 241 rows whose every citation was read and failed and 72 that rest
only on reviews.

**A distinction this record should not blur, added the same day.** "Derived" above describes the edge
*counts*, 536 and 130, which were counted from the pinned OmniPath download. It does not describe the
*prior values* those edges would take. Row 9.204, ruled by the owner on 29 December 2026, establishes
that every row of `configs/edge_prior_tiers.csv` ends in "provisional" and that 0.9, 0.85, 0.7, 0.6,
0.55, 0.5 and 0.3 are hand-set, with nothing in the repository deriving them; his words there were "The
prior is going to be derived though. Those new numbers don't seem derived". So the amendment was short
of two separate things, not one: a measured count, which the rebuild would give, and a derived prior,
which 9.204 now owns. **That makes his ruling to wait the safer of the two options on a second ground
the recommendation had not weighed.**
