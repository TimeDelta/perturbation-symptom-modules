# Item 37a: the pore reactions of the `pores_and_clamped_pools` build (6 December 2026)

Asked by the owner on 6 December 2026: "for 37a, list the 56 pore reactions", in answer to whether the Reactome
release-98 exports fetched on 4 December 2026 may be used for the list. This record is engineering (on Opus): a scratch
build, a listing and two independent checks of it. It interprets nothing for amendment item 37a or its `[P 1]` slot
(the same-pore table and the population list), which is research and is for a Fable pass.

**The graph the list was measured on.** A scratch build of 6 December 2026, not a committed graph and not the rebuild:
the base graph, the manganese variant and the neuronal variant built with `--membrane-potential pores_and_clamped_pools`
from a worktree at commit `4fc91c9c` (`main` of that day), on Human-GEM 2.0.1 (the pin), the Reactome release-98 SBML
exports of 4 December 2026 (15 pathways, every SHA-256 matching its pin), ChEBI 258, UniProt 2026_04 and GO 2026-07-26
with the GAF of 2026-05-21 (the same files as `docs/data_sources.md` records). Inputs, SHA-256 values and commands are
in `item37a_pore_reactions_2026-12-06_build.md`. It differs from the rebuild in two inputs that are not on this container: the four GEO GSE100472
files (so the build has no pineal class, which is off the pore path) and the UniProt table under `data/raw/uniprot/`
(so the 4 December copy, the same release, was read). A "pore reaction" here is what the code makes one: a reaction
with a `driving_force` edge into `VM_c` under that build (`mechanistic_pathway_learning/graph/reactome_import.py`,
the pore test of amendment item 37 with the ion-matched carrier test of decision 9.129 (2)).

## 1. The count

56 pore reactions, the count decision 9.129 recorded for the dry run of 12 November 2026: 45 from Reactome (32 from
R-HSA-112316, Neuronal System, and 13 from R-HSA-983712, Ion channel transport), 8 curated and 3 from Human-GEM. By
class: single-ion K+ 16, Cl- 11, Ca2+ 7 and Na+ 3; mixed classes AMPA 4, nicotinic (neuronal) 3, 5-HT3 2, HCN 2, NALCN
2, kainate 2, NMDA 1, Nav 1, P2X 1 and TRPM4/5 1. The 56 conductance edges sum to 685.36 mV in magnitude (29 positive,
27 negative), and the three pool edges into `VM_c` add 2.296 mV. 260 distinct genes catalyse the 56 reactions. Nine
pores are turned by construction (c) of decision 9.112; no pore was left unsettled, so the build ran to the end without
the error construction (c) raises for a pore its rule does not settle. Beside the list the build turned away 21
reactions by the ion-matched carrier test (`item37a_pore_reactions_2026-12-06_carriers_excluded.csv`) and left 9 pores unclassified, moving more than
one ion with no named mixed class (`item37a_pore_reactions_2026-12-06_unclassified.csv`).

## 2. The list

Sorted as the build's CSV is, by source and class. The conductance edge's sign is that of E - V_rest. The full columns
(ions as written and after construction (c), the evidence string, the GO:0005216 subset of the catalysts, the subset
with the moved ion's channel term, the catalyst entities) are in `item37a_pore_reactions_2026-12-06.csv`; one row per catalyst gene is in
`item37a_pore_reactions_2026-12-06_catalyst_genes.csv`.

| # | Reaction | Source | Name | Class | Conductance edge (mV) | Turned by construction (c) | `voltage_gates` | Catalyst genes |
|---|---|---|---|---|---|---|---|---|
| 1 | `MAR06058` | Human-GEM | transport of chloride (cytosol to extracellular) | single ion (Cl-) | −2.012 |  |  | SLC26A7, SLC26A9 |
| 2 | `MAR06534` | Human-GEM | transport of chloride (cytosol to extracellular) | single ion (Cl-) | −2.012 |  |  | SLC26A2, SLC26A7, SLC26A8, SLC26A9 |
| 3 | `MAR05433` | Human-GEM | transport of K+ (cytosol to extracellular) | single ion (K+) | −14.324 |  |  | ABCC8, ABCC9, KCNJ11, KCNJ8 |
| 4 | `RCT_9648983` | Reactome (R-HSA-112316) | HTR3A pentamer:5HT transports Na+,K+,Ca2+ | 5-HT3 | +18.954 | K+ written inward, moves outward at rest |  | HTR3A |
| 5 | `RCT_975311` | Reactome (R-HSA-112316) | HTR3 pentamers:5HT transport Na+,K+,Ca2+ | 5-HT3 | +18.954 | K+ written inward, moves outward at rest |  | HTR3A, HTR3B, HTR3C, HTR3D, HTR3E |
| 6 | `RCT_399711` | Reactome (R-HSA-112316) | Activation of Ca impermeable AMPA receptors | AMPA | +18.909 |  |  | GRIA1, GRIA2, GRIA3, GRIA4 |
| 7 | `RCT_399712` | Reactome (R-HSA-112316) | Activation of Ca permeable AMPA receptors | AMPA | +18.909 |  |  | GRIA1, GRIA3, GRIA4 |
| 8 | `RCT_420980` | Reactome (R-HSA-112316) | Activation of Ca permeable AMPA receptors | AMPA | +18.909 |  |  | GRIA1, GRIA3, GRIA4 |
| 9 | `RCT_438037` | Reactome (R-HSA-112316) | Membrane depolarization upon activation of Ca impermeable AMPA receptors | AMPA | +18.909 |  |  | GRIA1, GRIA2, GRIA3, GRIA4 |
| 10 | `RCT_1296043` | Reactome (R-HSA-112316) | Activation of HCN channels | HCN | +17.056 |  | −1 | HCN1, HCN2, HCN3, HCN4 |
| 11 | `RCT_2730664` | Reactome (R-HSA-983712) | UNC79:UNC80:NALCN transports Na+ extracellular region to cytosol | NALCN | +19.194 |  |  | NALCN, UNC79, UNC80 |
| 12 | `RCT_432164` | Reactome (R-HSA-112316) | Ca2+ influx into the post-synaptic cell | NMDA | +19.085 |  | +1 | ACTN2, CAMK2A, CAMK2B, CAMK2D, CAMK2G, DLG1, DLG2, DLG3, DLG4, GRIN1, GRIN2A, GRIN2B, GRIN2C, GRIN2D, LRRC7, NEFL |
| 13 | `RCT_3295580` | Reactome (R-HSA-983712) | TRPM4,5 transport extracellular Na+ to cytosol | TRPM4/5 | +19.085 |  |  | TRPM4, TRPM5 |
| 14 | `RCT_451310` | Reactome (R-HSA-112316) | Activation of Edited Kainate receptors | kainate | +18.909 |  |  | GRIK1, GRIK2 |
| 15 | `RCT_451311` | Reactome (R-HSA-112316) | Activation of Ca-permeable Kainate receptors | kainate | +18.909 |  |  | CALM1, DLG1, DLG3, DLG4, GRIK1, GRIK2, GRIK3, GRIK4, GRIK5, NCALD |
| 16 | `RCT_622325` | Reactome (R-HSA-112316) | Activation of highly sodium permeable postsynaptic nicotinic acetylcholine receptors | nicotinic, neuronal | +18.796 |  |  | CHRNA3, CHRNA4, CHRNB2, CHRNB4 |
| 17 | `RCT_622326` | Reactome (R-HSA-112316) | Activation of highly calcium permeable nicotinic acetylcholine receptors | nicotinic, neuronal | +18.796 |  |  | CHRNA2, CHRNA3, CHRNA4, CHRNA5, CHRNA6, CHRNB2, CHRNB3, CHRNB4 |
| 18 | `RCT_629595` | Reactome (R-HSA-112316) | Activation of highly calcium permeable postsynaptic nicotinic acetylcholine receptors | nicotinic, neuronal | +18.796 |  |  | CHRNA2, CHRNA3, CHRNA4, CHRNA5, CHRNA6, CHRNA7, CHRNA9, CHRNB2, CHRNB3, CHRNB4 |
| 19 | `RCT_210420` | Reactome (R-HSA-112316) | Ca2+ influx through voltage gated Ca2+ channels | single ion (Ca2+) | +0.012 |  | +1 | CACNA1A, CACNA1B, CACNA1E, CACNA2D2, CACNA2D3, CACNB1, CACNB2, CACNB3, CACNB4, CACNG2, CACNG4 |
| 20 | `RCT_3295579` | Reactome (R-HSA-983712) | TRPs transport extracellular Ca2+ to cytosol | single ion (Ca2+) | +0.012 |  |  | TRPA1, TRPC1, TRPC3, TRPC4, TRPC5, TRPC6, TRPC7, TRPM1, TRPM2, TRPM3, TRPM6, TRPM7, TRPM8, TRPV1, TRPV2, TRPV3, TRPV4 |
| 21 | `RCT_9701055` | Reactome (R-HSA-983712) | TRPA1 tetramer transports Ca2+ from extracellular region to cytosol | single ion (Ca2+) | +0.012 |  |  | TRPA1 |
| 22 | `RCT_9701141` | Reactome (R-HSA-983712) | TRPV1 transports Ca2+ from extracellular region to cytosol | single ion (Ca2+) | +0.012 |  |  | TRPV1 |
| 23 | `RCT_2684901` | Reactome (R-HSA-983712) | ANOs transport cytosolic Cl- to extracellular region | single ion (Cl-) | −2.012 | Cl- written outward, moves inward at rest |  | ANO1, ANO10, ANO2, ANO3, ANO4, ANO5, ANO6, ANO7, ANO8, ANO9 |
| 24 | `RCT_2744228` | Reactome (R-HSA-983712) | CLCN1/2/KA/KB transport cytosolic Cl- to extracellular region | single ion (Cl-) | −2.012 | Cl- written outward, moves inward at rest |  | BSND, CLCN1, CLCN2, CLCNKA, CLCNKB |
| 25 | `RCT_2744242` | Reactome (R-HSA-983712) | TTYH2/3 transport cytosolic Cl- to extracellular region | single ion (Cl-) | −2.012 | Cl- written outward, moves inward at rest |  | TTYH2, TTYH3 |
| 26 | `RCT_2744349` | Reactome (R-HSA-983712) | TTYH1 transports cytosolic Cl- to extracellular region | single ion (Cl-) | −2.012 | Cl- written outward, moves inward at rest |  | TTYH1 |
| 27 | `RCT_2744361` | Reactome (R-HSA-983712) | BESTs transport cytosolic Cl- to extracellular region | single ion (Cl-) | −2.012 | Cl- written outward, moves inward at rest |  | BEST1, BEST2, BEST3, BEST4 |
| 28 | `RCT_9659568` | Reactome (R-HSA-983712) | ANO1 transports cytosolic Cl- to extracellular region | single ion (Cl-) | −2.012 | Cl- written outward, moves inward at rest |  | ANO1 |
| 29 | `RCT_975340` | Reactome (R-HSA-112316) | GABR heteropentamers:GABA transport Cl- from extracellular region to cytosol | single ion (Cl-) | −2.012 |  |  | ARHGEF9, GABRA1, GABRA2, GABRA3, GABRA4, GABRA5, GABRA6, GABRB1, GABRB2, GABRB3, GABRD, GABRG2, GABRG3, GABRQ (graph only: GABRD; build only: -) |
| 30 | `RCT_975389` | Reactome (R-HSA-112316) | GLRA:GLRB:Gly transports extracellular Cl- to cytosol | single ion (Cl-) | −2.012 |  |  | GLRA1, GLRA2, GLRA3, GLRB |
| 31 | `RCT_975449` | Reactome (R-HSA-112316) | GABRR pentamers:GABA transports extracellular Cl- to cytosol | single ion (Cl-) | −2.012 |  |  | GABRR1, GABRR2, GABRR3 |
| 32 | `RCT_1013020` | Reactome (R-HSA-112316) | Activation of GIRK/Kir3 Channels | single ion (K+) | −14.324 |  |  | GABBR1, GABBR2, GNB1, GNB2, GNB3, GNB4, GNB5, GNG10, GNG11, GNG12, GNG13, GNG2, GNG3, GNG4, GNG5, GNG7, GNG8, GNGT1, GNGT2, KCNJ10, KCNJ12, KCNJ15, KCNJ16, KCNJ2, KCNJ3, KCNJ4, KCNJ5, KCNJ6, KCNJ9 |
| 33 | `RCT_1296024` | Reactome (R-HSA-112316) | Activation of ATP sensitive Potassium channels in neuroendocrine cells | single ion (K+) | −14.324 |  |  | ABCC8, KCNJ11, KCNJ8 |
| 34 | `RCT_1296035` | Reactome (R-HSA-112316) | Activation of Ca2+ activated Potassium channels with  Intermediate conductance | single ion (K+) | −14.324 |  |  | KCNN4 |
| 35 | `RCT_1296037` | Reactome (R-HSA-112316) | Activation of Ca2+ activated Potassium channels with large conductance | single ion (K+) | −14.324 |  | +1 | KCNMA1, KCNMB1, KCNMB2, KCNMB3, KCNMB4 |
| 36 | `RCT_1296039` | Reactome (R-HSA-112316) | Activation of Ca2+ activated Potassium channels with small conductance | single ion (K+) | −14.324 |  |  | KCNN1, KCNN2, KCNN3 |
| 37 | `RCT_1296045` | Reactome (R-HSA-112316) | Activation of Potassium transport channels | single ion (K+) | −14.324 |  |  | KCNJ1, KCNJ10, KCNJ16 |
| 38 | `RCT_1296046` | Reactome (R-HSA-112316) | KCNJs transport K+ from the extracellular region to cytosol | single ion (K+) | −14.324 | K+ written inward, moves outward at rest |  | KCNJ12, KCNJ14, KCNJ2, KCNJ4 |
| 39 | `RCT_1296127` | Reactome (R-HSA-112316) | Activation of voltage gated Potassium channels | single ion (K+) | −14.324 |  | +1 | KCNA1, KCNA10, KCNA2, KCNA3, KCNA4, KCNA5, KCNA6, KCNA7, KCNAB1, KCNAB2, KCNAB3, KCNB1, KCNB2, KCNC1, KCNC2, KCNC3, KCNC4, KCND1, KCND2, KCND3, KCNF1, KCNG1, KCNG2, KCNG3, KCNG4, KCNH1, KCNH2, KCNH3, KCNH4, KCNH5, KCNH6, KCNH7, KCNH8, KCNQ1, KCNQ2, KCNQ3, KCNQ4, KCNQ5, KCNS1, KCNS2, KCNS3, KCNV1, KCNV2 |
| 40 | `RCT_1296348` | Reactome (R-HSA-112316) | Activation of TWIK-related K+ channel (TREK) | single ion (K+) | −14.324 |  |  | KCNK10, KCNK2, KCNK4 |
| 41 | `RCT_1299297` | Reactome (R-HSA-112316) | Activation of THIK | single ion (K+) | −14.324 |  |  | KCNK13 |
| 42 | `RCT_1299304` | Reactome (R-HSA-112316) | Activation of tandem pore domain in a weak inwardly rectifying  K+ channels | single ion (K+) | −14.324 |  |  | KCNK1, KCNK6, KCNK7 |
| 43 | `RCT_1299318` | Reactome (R-HSA-112316) | Activation of TASK | single ion (K+) | −14.324 |  |  | KCNK3, KCNK9 |
| 44 | `RCT_1299338` | Reactome (R-HSA-112316) | Activation of TRESK | single ion (K+) | −14.324 |  |  | KCNK18 |
| 45 | `RCT_1299359` | Reactome (R-HSA-112316) | Activation of TALK | single ion (K+) | −14.324 |  |  | KCNK16, KCNK17 |
| 46 | `RCT_1369017` | Reactome (R-HSA-112316) | Activation of ATP sensitive Potassium channels in muscle cells | single ion (K+) | −14.324 |  |  | ABCC9, KCNJ11, KCNJ8 |
| 47 | `RCT_2671885` | Reactome (R-HSA-983712) | ASIC trimers:H+ transport extracellular Na+ to cytosol | single ion (Na+) | +24.560 |  |  | ASIC1, ASIC2, ASIC3, ASIC5 |
| 48 | `RCT_2672334` | Reactome (R-HSA-983712) | SCNN channels transport extracellular Na+ to cytosol | single ion (Na+) | +24.560 |  |  | SCNN1A, SCNN1B, SCNN1D, SCNN1G |
| 49 | `MAR_HCN_CURRENT` | curated | mixed sodium and potassium current through HCN channels | HCN | +17.056 |  | −1 | HCN1, HCN2, HCN3, HCN4 |
| 50 | `MAR_SODIUM_LEAK` | curated | sodium leak into the cytosol | NALCN | +19.194 |  |  | NALCN, SCN7A |
| 51 | `MAR_NAV_SODIUM` | curated | sodium entry through voltage-gated sodium channels | Nav | +22.767 |  | +1 | SCN10A, SCN11A, SCN1A, SCN2A, SCN3A, SCN4A, SCN5A, SCN8A, SCN9A |
| 52 | `MAR_P2X_CATION_ENTRY` | curated | cation entry through ATP-gated P2X receptors | P2X | +19.085 |  |  | P2RX1, P2RX2, P2RX3, P2RX4, P2RX5, P2RX6, P2RX7 |
| 53 | `MAR_CAV1_CALCIUM` | curated | calcium entry through L-type voltage-gated calcium channels (CaV1) | single ion (Ca2+) | +0.012 |  | +1 | CACNA1C, CACNA1D, CACNA1F, CACNA1S |
| 54 | `MAR_CAV3_CALCIUM` | curated | calcium entry through T-type voltage-gated calcium channels (CaV3) | single ion (Ca2+) | +0.012 |  | +1 | CACNA1G, CACNA1H, CACNA1I |
| 55 | `MAR_ORAI_CALCIUM` | curated | store-operated calcium entry through ORAI channels | single ion (Ca2+) | +0.012 |  |  | ORAI1, ORAI2, ORAI3 |
| 56 | `MAR_ENAC_SODIUM` | curated | sodium entry through epithelial sodium channels | single ion (Na+) | +24.560 |  |  | SCNN1A, SCNN1B, SCNN1D, SCNN1G |

## 3. How the list was checked

- **An independent recount** (`item37a_pore_reactions_2026-12-06_recount.md`, script `item37a_pore_reactions_2026-12-06_recount.py`) wrote its own test from the built graph,
  the GO files, GTEx and the Human-GEM SBML, importing only the registered mixed-class table, and found the same 56 with
  the same classes, the same 21 carriers and the same 9 unclassified. It checked all 56 rows field by field against the
  graph, recomputed every weight from the registered constants (single-ion K+ 14.3243, Na+ 24.5597, Cl- 2.0122 and
  Ca2+ 0.0120 mV; each mixed class through its GHK chord shares) and read five rows edge by edge.
- **A reconciliation with the record** (`item37a_pore_reactions_2026-12-06_reconcile.md`, per-reaction table `item37a_pore_reactions_2026-12-06_against_12_november_code.csv`)
  rebuilt the neuronal step on the same inputs with the code of 12 November 2026 (commit `22e7e6e9`, the dry run's), of
  `18ce04cf` and of `2c3696d1`. The code of 12 November reproduces every figure 9.129 recorded for the dry run (56 edges,
  685.2 mV, pool edges 2.296 mV, Na+ 3, K+ 16, Cl- 11, Ca2+ 7, 21 carriers) and 267 catalyst genes, and builds the same
  56 reaction ids as today. Two figures differ today, both from commit `2c3696d1` (27 November 2026): 260 genes instead
  of 267, because amendment item 37a (iii) takes CHRNA1, CHRND, CHRNE and CHRNG out of the nicotinic entities and 37a (v)
  takes TRPC4AP, TRPV5 and TRPV6 out of the TRP entity, no gene being added; and 685.36 mV instead of 685.25 mV, from
  item 37d's permeability ratios (NALCN 19.085 to 19.194 mV on two reactions, the neuronal nicotinic class 18.832 to
  18.796 mV on three). No later commit changes membership, weight, sign, genes, gates or pool edges; `450fa62c` turns
  the nine pores' ion edges and nothing else.
- **A limit.** The dry run of 12 November 2026 never wrote its list, and its own inputs (the base graph of 4 November
  and the Reactome files of that day) are not on this container, so that its 56 are these 56 is shown for its code on
  today's inputs and not for the run itself. The same-pore table of 17 November 2026 ("52 populations over the 56 pore
  reactions") is held nowhere either, so its reaction ids are unknown. Every pore reaction id any tracked file names is
  among today's 56; 23 of the 56 were named in no tracked file before this record.

## 4. Found on the way, for the owner or a later pass (nothing here is ruled or changed)

1. **The brain-expression gate applies to Human-GEM reactions only.** `reactome_import.py` admits a Human-GEM reaction
   when any of its catalysts reaches 1 TPM in a GTEx brain tissue and does not gate Reactome or curated reactions. Four
   Reactome pores have no catalyst at that level (the maximum of GTEx v10's brain medians, checked again for this
   record): `RCT_9701055` (TRPA1 0.069 TPM), `RCT_975449` (GABRR1 0.084, GABRR2 0.563, GABRR3 0), `RCT_1299338` (KCNK18
   0.188) and `RCT_1299359` (KCNK16 0.032, KCNK17 0.538). With the gate applied to every source the list would hold 52.
   Which is intended is not settled here; TRPA1's place was ruled on its own evidence ("keep TRPA1 with the stated
   rodent-only plus human mRNA note", item 37a).
2. **`MAR06534` is a single-ion chloride pore in this build** because bicarbonate is not a tracked ion; the code's
   comments record this as a limit. 37a's ruled split of it into a chloride pore node and a carrier node is not built.
3. **Member removals of 37a (v) that `experiments/build_neuronal_graph_variant.py` names as owed and not built**: the
   seven anoctamins ANO3, ANO4, ANO5, ANO7, ANO8, ANO9 and ANO10 on `RCT_2684901` and the six Kir2/4/5 genes KCNJ2,
   KCNJ4, KCNJ10, KCNJ12, KCNJ15 and KCNJ16 on `RCT_1013020` are still catalysts. The recount found that applying them
   changes no pore's membership or class and shortens those two rows' catalyst lists from 10 genes to 3 and from 29 to
   23.
4. **`MAR01527`** passes the pore test (class HCN) but takes no edge: the build deletes it in favour of the curated
   `MAR_HCN_CURRENT` split.
5. **One unmapped accession**: Q9UIU0, one of the 12 accessions of the catalyst entity of `RCT_210420`, is not in the
   reviewed UniProt 2026_04 table, so that row lists 11 genes. It was not looked up (that would be a source read).
6. **GABRD** joins `RCT_975340`'s catalysts after the pore test, through a curated dead-end edge (decision 9.71), so
   the pore test saw 259 genes and the graph holds 260.

## 5. Files

`item37a_pore_reactions_2026-12-06.csv` (the 56 rows), `item37a_pore_reactions_2026-12-06_catalyst_genes.csv`, `item37a_pore_reactions_2026-12-06_carriers_excluded.csv`, `item37a_pore_reactions_2026-12-06_unclassified.csv`,
`item37a_pore_reactions_2026-12-06_against_12_november_code.csv`; the three passes' reports with their progress logs (`item37a_pore_reactions_2026-12-06_build.md`,
`item37a_pore_reactions_2026-12-06_recount.md`, `item37a_pore_reactions_2026-12-06_reconcile.md`, each beside its `.progress.md`), which name their files by the scratch names
`pore_reactions.csv`, `pore_catalyst_genes.csv`, `pore_carriers_excluded.csv`, `pores_unclassified.csv` and
`reconcile/reaction_comparison.csv`; and the scripts `item37a_pore_reactions_2026-12-06_extract.py` (the listing), `item37a_pore_reactions_2026-12-06_capture.py` (a wrapper that
recorded the build's own calls without changing its output) and `item37a_pore_reactions_2026-12-06_recount.py`. The built graphs stay in the
session's scratch directory and are not committed.

## Added 7 December 2026: section 4, point 1 is ruled

The owner ruled that the brain-expression gate reaches a pore from every source ("i don't see why 37a wouldn't
extend", 6 December 2026; item 37a of `docs/preregistration.md`, amended 7 December 2026). The 52 of section 4,
point 1 is the count under GTEx alone, and with TRPA1 kept by its own ruling the gate leaves 53 of the 56. Under item
37b's region rule it removes none of the four, since each has a catalyst at 1 or more in HPA's regional bulk under
TPM, pTPM and nTPM (the amendment gives the values; recounted on the pinned files on 7 December 2026, not on a built
graph). Not built: the gate in `mechanistic_pathway_learning/graph/reactome_import.py` still reaches Human-GEM
reactions alone, on `main` and on the 37b branch.
