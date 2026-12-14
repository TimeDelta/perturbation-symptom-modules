# The v5 graph checked against physiology on a slice of its edges, with the owner's four answers (14 December 2026)

A claude.ai session, 14 December 2026, asked by the owner: "can you please check the v.5 physiology graph rebuild for
deviations from the true physiology?". The readings of sources and of measurements were done on Fable
(`claude-fable-5-2`); the two prompts that had the build session export files were written on Sonnet 5.5, which is
engineering (CLAUDE.md, "Models"). The session could not reach the build's disk. It first read the curated tables the
graph is built from, at `main` `a19ce2f`, and then a slice of the built graph's edges that the build session exported
and the owner attached. This record gives what the slice shows, the two findings that were new, the corrections of the
session's own earlier statements, and the owner's four answers. The working log is
`v5_slice_physiology_audit_2026-12-14.progress.md`. Decisions 9.177 and 9.178 record the answers.

## 1. What was read, and what was not

- **The graph**: `data/processed/graph_full_neuronal_split_binders`, the v5 build of 14 December 2026. Every number
  below was measured on it on 14 December 2026, through the slice, unless it says otherwise.
- **The slice**: four files the owner attached at 16:45 UTC, written by the build session.

  | file | bytes | SHA-256 |
  |---|---|---|
  | `schema.txt` | 3,025 | `37115b2d808b597447f8dfb8ec239212f7125b29d8c82ee9ac0fe24d967136eb` |
  | `counts.txt` | 3,096 | `7960f57fe71f991c0b1e6c556e6b4c459e2d6f72b1661656253bdc471a4552a8` |
  | `slice_edges.csv` | 244,219 | `9d622f88e4f2e20711ff3b40f5ca93675424f101e4e443ca6d8ff714b821d55b` |
  | `slice_nodes.csv` | 12,124 | `bad02f006b147412924ed7c0d5012cbb840451e347557d4d312d18aa4c3199f0` |

  `slice_nodes.csv` holds the 107 nodes matched for 31 gene symbols and the reaction `MAR04454`: ACO1, ACO2, GABBR1,
  GABBR2, CALCRL, P2RY12, ADORA2A, ADRA1A, ADRA2C, GRM4, GRM7, GRM8, DRD2, CHRM2, NPSR1, HCRTR1, HCRTR2, TACR1, TACR2,
  ADCYAP1R1, LPAR1, MCHR1, GNAI1, GNAI2, GNAI3, GNAO1, GNAS, GNAQ, GNA11, GNA12 and GNA13. `slice_edges.csv` holds every
  edge with an endpoint among those nodes, 2,138 of the graph's 273,126. `counts.txt` gives the whole graph's nodes by
  type and edges by relation type and sign.
- **That the slice is of that build** rests on the owner's word and on the counts: `counts.txt` gives 49,392 nodes
  (reaction 13,686, gene 12,819, protein 12,718, metabolite 8,490, protein entity 1,678, membrane potential 1), the
  counts of the graph explorer's `graph_info` file for the same build. The export's manifest was not attached.
- **The slice files are not committed.** 1,667 of the 2,138 rows have OmniPath as their evidence source, and decision
  9.164 leaves open what the public repository publishes from OmniPath's resources.
- **The curated tables** were read at `main` `a19ce2f`. `main` was at `c0fc4c7` when this record was written; that
  commit changes none of the files read here.
- **Not seen**: the full node and edge tables, the evidence tables, and the output of the repository's own audits on
  v5 (`experiments/audit_physiology.py`, `audit_channel_conduction.py`, `audit_transporter_connectivity.py`,
  `check_linear_response_signs.py`). `docs/generated/physiology_audit.md` is stamped 17 October 2026 on the v4 graph, so
  no audit page exists for v5. Sources were read as abstracts.

## 2. The findings

| | finding | what the v5 slice carries | class |
|---|---|---|---|
| 1 | Peroxynitrite into ACO1 | two edges of opposite sign into the same protein | new; ruled (section 5) |
| 2 | Gi/o alpha subunits into phospholipase C beta | 16 `activates` +1 edges, OmniPath | new; sourcing ruled (section 5) |
| 3 | GABA-B coupling | untyped `activates` edges, the larger share out of GABBR1; two receptor nodes in parallel | confirmed; open |
| 4 | ADORA2A on GABA release | one -1 edge into the one GABA release reaction | confirmed; ruled (section 5) |
| 5 | ADRA1A on three release reactions | three +1 edges whose rows say the subtype was not resolved | confirmed; for the no-analogy sweep |
| 6 | Annotated receptors with no coupling edge | NPSR1 and GRM8 none; GRM4 one unsigned `binds` | recorded (9.22); the v5 retake in part |
| 7 | Gi/o alpha subunits into the cyclases | all 36 edges at -1, 6 contradicted and 19 unsourced among them | recorded (9.97), kept by ruling |
| 8 | ADRA2C, GRM4, GRM7 and GRM8 as autoreceptors | absent | recorded as unverified candidates |
| 9 | Everything else checked | section 3.9 | consistent |

## 3. Each finding

### 3.1 Peroxynitrite into ACO1

17 edges touch the ACO1 gene, the ACO1 protein or `MAR04454` (citrate hydroxymutase, cytosol). Two run from
peroxynitrite (`MAM02714c`) into `PROTEIN:ACO1`: `oxidatively_modifies`, sign +1, "curated oxidative modification (PMID
12044177)", and `inhibits`, sign -1, from BRENDA. The protein's one signed out-edge is `catalyzed_by` into `MAR04454`.
`mechanistic_pathway_learning/graph/oxidative_regulation.py` defines the curated sign as "the effect of the
modification on the protein's activity", so +1 raises the one activity the node has in the graph, aconitase.

The row of `docs/curated_oxidant_targets.csv` gave `effect_sign` 1 with the mechanism "Fe-S cluster disassembly
converts cytosolic aconitase into the IRE-RNA-binding form IRP1 (aconitase activity falls, RNA-binding activity
rises)". Its source, Cairo et al. 2002 (`cairo2002nitric`, abstract only), reports "concomitant inactivation of
aconitase and activation of IRP-1". So the +1 was the sign of the RNA-binding function, which has no edge in the
graph, and the opposite of the sign of the function that has one. The four ACO2 rows of the same table are -1 and the
slice carries them as -1.

A search of `docs/`, `configs/`, `mechanistic_pathway_learning/` and `experiments/` for ACO1, IRP1 and IRP-1 found
the gene in that row and nowhere else, and neither `docs/open_decisions.md`, `docs/preregistration.md` nor `CLAUDE.md`
names it.

### 3.2 Gi/o alpha subunits into phospholipase C beta

27 edges run from nine G alpha proteins into PLCB1 to PLCB4, all `activates` +1 from OmniPath, 16 of them from GNAI1,
GNAI2, GNAI3 and GNAO1. The sources read put the Gi/o route to PLC beta on the beta gamma dimer, and a purified-protein
study found that the Gi and Go alpha subunits stimulated no PLC isoform. The edges, the sources and a status for each
pair are in `g_protein_plc_beta_edges_2026-12-14.md`.

### 3.3 GABA-B coupling

GABBR1 and GABBR2 are not in `configs/admitted_receptor_g_alpha_coupling.csv`, so the filter of decision 9.23 leaves
their OmniPath edges as they came: `PROTEIN:GABBR1` into GNAI1 and GNAO1, and `PROTEIN:GABBR2` into GNAI1, all
`activates` +1. DRD2 and CHRM2, which the table annotates, carry `couples_primary` edges. The sign into Gi/o is right.
Two things are not:

- **The attribution between the subunits.** Robbins et al. 2001 (`robbins2001gabab2`, abstract only) state that
  GABA-B1 binds agonists and identify residues of GABA-B2 that are critical for coupling: "ligand binding to one
  heterodimer subunit can induce signal transduction through the second partner". The graph gives the larger share of
  the coupling to GABBR1. Decision 9.23 notes that the source sheet gives GABBR1 no transducer.
- **Two receptor nodes in parallel.** `RCPT_GABBR1` and `RCPT_GABBR2` are each activated by GABA and each inhibit six
  release reactions at -1. The same abstract states that the receptor needs both subunits, as a heterodimer,
  for functional expression. As two parallel nodes, the loss of one subunit halves the effect where the physiology
  loses all of it. `docs/preregistration.md` registers a test that
  a class's obligate partners are present; whether it covers these two nodes could not be told from the slice.

CALCRL into GNAS and P2RY12 into GNAI1, GNAI3, GNAO1 and GNAZ are untyped for the same reason and are in the family
their pharmacology expects.

### 3.4 ADORA2A on GABA release

`RCPT_ADORA2A` has three `regulates_release` edges, all citing PMID 21401497: +1 into glutamate and acetylcholine
release and -1 into `RCT_888589`, "Release of GABA at the synapse". The review, Sperlágh and Vizi 2011
(`sperlagh2011role`, abstract only), states that A2A stimulation "inhibits the release of GABA". In rat globus
pallidus slices the opposite sign is measured: Shindou et al. 2001 (`shindou2001adenosine`, abstract only) found that
an A2A agonist "enhanced IPSCs evoked by stimulation within the GP", with a rise in miniature IPSC frequency and no
change in amplitude, and Shindou et al. 2002 (`shindou2002presynaptic`, abstract only) describe "a presynaptic
facilitatory action of A(2A) receptors on GABAergic synaptic transmission" through adenylyl cyclase and protein kinase
A. The slice has one GABA release reaction and nothing that separates regions.

### 3.5 ADRA1A on three release reactions

`RCPT_ADRA1A` has `regulates_release` edges at +1 into serotonin release (PMID 25547714) and into GABA and glycine
release (PMID 10691235). The three rows of `docs/curated_presynaptic_receptors.csv` give the mechanism as "Gq (alpha1;
subtype not resolved in cited study)", so the gene was not named by the source, which the rule of 8 December 2026
excludes (CLAUDE.md, "No gene is chosen by analogy"). The rows predate the rule and fall to its sweep. One source that
does name a subtype in the dorsal raphe: Day et al. 2004 (`day2004differential`, abstract only) found alpha-1b mRNA
there, where "the vast majority of serotonergic neurons expressed both receptors" (5HT-1A and alpha-1b). Reactome's
own entities in the slice group the three subtypes as "ADRA1A,B,D".

### 3.6 Receptor coupling as built, beside the admitted table

The whole graph has 580 `couples_primary` and 86 `couples_secondary` edges (`counts.txt`), 666 in all. That is the
count the measurement of 27 November 2026 gave on the filter's inputs
(`docs/records/2026-11/zero_coupling_receptors_2026-11-27.md`: "976 before the filter, 666 after"). The admitted table
has 1,972 pairs over 253 receptors; the filter types an edge OmniPath supplies and adds none.

For the 20 receptors of the slice (a starred G alpha is `couples_secondary`):

| receptor | admitted pairs | typed edges in v5 | admitted and not typed in v5 | other edges into a G alpha |
|---|---|---|---|---|
| DRD2 | 8 | 5: GNAI1, GNAI2, GNAI3, GNAO1, GNAZ | GNAT1, GNAT2, GNAT3 | GNAI2 (binds) |
| CHRM2 | 14 | 7: GNA11*, GNA14*, GNA15*, GNAI1, GNAI3, GNAO1, GNAQ* | GNAI2, GNAL, GNAS, GNAT1, GNAT2, GNAT3, GNAZ | none |
| GABBR1 | 0 | none | none | GNAI1 (activates), GNAO1 (activates) |
| GABBR2 | 0 | none | none | GNAI1 (activates) |
| CALCRL | 0 | none | none | GNAS (activates) |
| P2RY12 | 0 | none | none | GNAI1, GNAI3, GNAO1, GNAZ (activates); GNAI2 (binds) |
| NPSR1 | 6 | none | GNA11, GNA14, GNA15, GNAL, GNAQ, GNAS | none |
| HCRTR1 | 14 | 7: GNA14, GNA15, GNAI1, GNAI3, GNAO1, GNAQ, GNAZ | GNA11, GNAI2, GNAL, GNAS, GNAT1, GNAT2, GNAT3 | none |
| HCRTR2 | 14 | 6: GNA14, GNAI1, GNAI3, GNAO1, GNAQ, GNAZ | GNA11, GNA15, GNAI2, GNAL, GNAS, GNAT1, GNAT2, GNAT3 | none |
| TACR1 | 6 | 6: GNA11, GNA14, GNA15, GNAL, GNAQ, GNAS | none | none |
| TACR2 | 6 | 4: GNA11, GNA14, GNA15, GNAQ | GNAL, GNAS | none |
| ADCYAP1R1 | 6 | 1: GNAS | GNA11, GNA14, GNA15, GNAL, GNAQ | none |
| LPAR1 | 14 | 11: GNA11, GNA12, GNA13, GNA14, GNA15, GNAI1, GNAI2, GNAI3, GNAO1, GNAQ, GNAZ | GNAT1, GNAT2, GNAT3 | none |
| MCHR1 | 14 | 6: GNAI1, GNAI3, GNAL, GNAO1, GNAQ, GNAS | GNA11, GNA14, GNA15, GNAI2, GNAT1, GNAT2, GNAT3, GNAZ | none |
| ADORA2A | 6 | 4: GNA14*, GNAL, GNAQ*, GNAS | GNA11, GNA15 | none |
| ADRA1A | 6 | 5: GNA11, GNA13*, GNA14, GNA15, GNAQ | GNA12 | none |
| ADRA2C | 10 | 4: GNAI1, GNAI3, GNAO1, GNAZ | GNAI2, GNAL, GNAS, GNAT1, GNAT2, GNAT3 | none |
| GRM4 | 8 | none | all eight Gi/o genes | GNA15 (binds) |
| GRM7 | 8 | 2: GNAI3, GNAO1 | GNAI1, GNAI2, GNAT1, GNAT2, GNAT3, GNAZ | none |
| GRM8 | 8 | none | all eight Gi/o genes | none |

Three annotated receptors of the slice have no typed coupling edge: NPSR1 and GRM8 have no edge into a G alpha at all,
and GRM4 has one unsigned `binds` edge into GNA15. The record of 27 November lists NPSR1 among the receptors with no
edge before the filter and GRM4 and GRM8 among the ten that lost every signed edge to it, GRM4 keeping a `binds` edge
into GNA15. So for these three the built v5 graph is as that record measured the inputs. **This is the retake decision
9.22 owes on v5 for three of its receptors and for the total, not for the rest.** ADCYAP1R1 keeps its Gs edge and none
of its admitted Gq/11 pairs; the two orexin receptors keep Gq/11 and Gi/o and no Gs pair.

### 3.7 Gi/o alpha subunits into the adenylyl cyclases

GNAI1, GNAI2, GNAI3 and GNAO1 each have a `g_alpha_regulates_effector` edge at -1 into each of ADCY1 to ADCY9, 36
edges, and GNAS one at +1 into each, 9 edges. By `configs/g_protein_cyclase_edge_evidence.csv` the 36 are 10
supported, 6 contradicted, 1 weakly sourced and 19 unsourced. All are kept under decision 9.97 and the ruling of 2
November 2026 it applies, "a negative from a reconstituted or transfected system removes no edge". No edge of the
slice lacks a row in that table.

### 3.8 The release regulators

`docs/curated_presynaptic_receptors.csv` has 95 rows over 89 distinct pairs of receptor gene and population, 24 at +1
and 65 at -1, and the whole graph has 89 `regulates_release` edges, 24 at +1 and 65 at -1 (`counts.txt`). The 27 rows
of the seven slice receptors with rows (DRD2, GABBR1, GABBR2, ADRA1A, ADORA2A, CHRM2, GRM7) map to 24 edges, and all 27
have their edge with the row's sign.

Absent from the slice, as the table has no row for them: ADRA2C on noradrenaline release, and GRM4, GRM7 and GRM8 on
glutamate release (GRM7 has its one edge into GABA release). All four are in
`docs/records/2026-11/curated_presynaptic_receptors_unverified.csv` as candidates left out for want of a verified
quotation, so their absence is recorded. The table's 36 receptor genes include no peptide receptor, the opioid
receptors among them; that was not source-checked here and is named as a place to look.

### 3.9 Checked and consistent

- DRD2 and CHRM2 carry typed coupling into Gi/o, and CHRM2's secondary Gq/11 edges are typed secondary.
- The four ACO2 rows of the oxidant table are in the slice at -1.
- GNAQ and GNA11 each have `activates` edges into PLCB1 to PLCB4.
- The 14 reversal potentials printed on the explorer's v0.5 edge labels reproduce from the constants of
  `mechanistic_pathway_learning/graph/membrane_potential.py` within 0.04 mV. This was checked earlier in the session on
  the explorer's files, not on the slice.

## 4. Corrections of the session's own earlier statements

- **The cyclase evidence table is not a filter.** The audit prompt the session wrote for the build session said that
  no "contradicted" or "unsourced" pair should have an edge. That was wrong: decision 9.97 keeps all of them
  (section 3.7).
- **Agreement of the admitted table is not agreement of the graph.** The session reported that 91 of 103 transmitter
  receptors match their principal coupling. That was a check of the table. The graph carries 666 of its 1,972 pairs
  (section 3.6).
- **DRD2 into GNAI2 is typed.** The session's report of the slice to the owner said "DRD2 → GNAI2 is an unsigned
  `binds`". DRD2 has a `couples_primary` edge into GNAI2 and a `binds` edge beside it. The receptors of the slice that
  lack a typed GNAI2 edge their rows admit are CHRM2, HCRTR1, HCRTR2, MCHR1, ADRA2C, GRM4, GRM7 and GRM8.

## 5. The owner's four answers (14 December 2026, 18:04 UTC)

Each question is as the session put it and each answer as the owner gave it.

1. Asked "**ACO1:** flip the row to −1 to match the builder's definition, or drop it until an IRP1 function exists in
   the graph? I would flip it.", the owner answered "1 flip". **Done**: `effect_sign` of the peroxynitrite and ACO1 row
   of `docs/curated_oxidant_targets.csv` is -1; nothing else in the row is changed. The v5 build of 14 December 2026
   was made with +1, so the graph takes the -1 at its next build; `experiments/check_rebuild_inputs.py` lists that
   table among the inputs of the neuronal build.
2. Asked "**Gi/o alpha → PLC beta:** should these 16 edges get the same treatment the cyclase edges got (a sourced
   table and a ruling)?", the owner answered "2 yes". **Begun**: `g_protein_plc_beta_edges_2026-12-14.md` and its
   table, a first pass on abstracts. Nothing in the graph is changed.
3. Asked "**ADORA2A:** keep −1 as the review's general statement, or remove the row because the sign depends on
   region?", the owner answered "3 keep b/c the ROIs are going to be included in the next graph build". **Nothing is
   changed.**
4. Asked "**Record:** I can draft these findings as a dated record with `references.bib` entries for you to review
   before anything is pushed.", the owner answered "4 yes please but i don't need to review them". This record, the
   record of the phospholipase C beta edges and the bibliography entries were pushed without being shown first, on
   that answer. So were the decision rows, 9.177 and 9.178, which quote the questions and answers above and add no
   reading of them (CLAUDE.md, "Pushing").

## 6. Open after this record

- **GABA-B** (section 3.3): whether GABBR2, or both subunits, enter the admitted coupling table with their own sources,
  and whether the two receptor nodes become one. No question was put to the owner. Before one is, the obligate-partner
  test is to be read against the full graph.
- **ADRA1A** (section 3.5): three rows for the sweep of rows curated before the no-analogy rule.
- **Decision 9.22's retake** on the full v5 graph, for the receptors outside the slice.
- **The repository's own audits on v5**, which this record does not replace.
- **The phospholipase C beta edges**: the full texts, the pairs outside the slice and the owner's ruling
  (`g_protein_plc_beta_edges_2026-12-14.md`, sections 6 and 7).
- **A check of this record** by a pass that did not write it. Every source here was read as an abstract.

## 7. Sources

In `docs/references.bib`, each read as an abstract on 14 December 2026 through the PubMed connector, with the same
record saved from Europe PMC in `data/raw/public_pages/fable_2026-12-14_v5_slice_audit/252fdea71c6d9e7f.txt`:
`cairo2002nitric` (PMID 12044177), `robbins2001gabab2` (PMID 11588177), `shindou2001adenosine` (PMID 11306661),
`shindou2002presynaptic` (PMID 12010779), `sperlagh2011role` (PMID 21401497) and `day2004differential` (PMID 15174080).
The sources of the phospholipase C beta edges are listed in their own record.
