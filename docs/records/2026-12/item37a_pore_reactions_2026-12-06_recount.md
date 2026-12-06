# Independent recount of the pore reactions of amendment item 37a

Checker pass (engineering), 6 December 2026. Progress log: `recount_report.md.progress.md` beside this file. Nothing
here interprets the list for a decision.

**Graph every number below was measured on:** the scratch build of 6 December 2026,
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/pores37a/build/graph_full_neuronal_pores`
(repository commit `4fc91c9c`, `--membrane-potential pores_and_clamped_pools`, Reactome v98 exports of 4 December 2026,
Human-GEM 2.0.1, GO 2026-07-26 ontology with the GAF of 2026-05-21, UniProt 2026_04). It is not the graph of decision
9.129's dry run of 12 November 2026.

## 1. Verdict

**The recount agrees with the build: 56 pore reactions, the same 56, with the same classes.** The recount also finds
the same 21 reactions excluded by the ion-matched test and the same 9 pores without a class. All three set differences
(recount against `pore_reactions.csv`, against the graph's `driving_force` edges into `VM_c`, and against the two
summary lists and their CSVs) are empty. Every field of all 56 rows matches the graph. **I found no error in the
build's list.** Section 6 gives three points that are not errors in the list but that a reader of it should know: the
brain-expression gate works differently from how the brief describes it, an anion exchanger is counted as a Cl-
pore, and one UniProt accession of the voltage-gated Ca2+ channel entity did not map.

| | recount | build |
|---|---|---|
| pore reactions | 56 (Reactome 45, curated 8, Human-GEM 3) | 56 (same) |
| by class | K+ 16, Cl- 11, Ca2+ 7, Na+ 3, AMPA 4, nicotinic neuronal 3, 5-HT3 2, HCN 2, NALCN 2, kainate 2, NMDA 1, Nav 1, P2X 1, TRPM4/5 1 | same |
| excluded by the ion-matched test | 21 | 21 (same ids) |
| pores without a conductance edge | 9 | 9 (same ids) |
| class disagreements | 0 | |

## 2. Method

My own script, `recount/recount_pores.py`. It does not run or copy the loop in `reactome_import.py`. I read that loop
(and `experiments/build_neuronal_graph_variant.py`) at `4fc91c9c` only to learn the rule. The only repository code the
script imports is the registered table, `membrane_potential.mixed_pore_class_of_gene`. Its inputs, all read only:

- **The built graph** (`nodes.parquet` and `edges.parquet`). A reaction's participants are its `substrate_of` and
  `product_of` edges. Each node carries `base_metabolite_id` and `compartment`. Stoichiometry comes from
  `stoichiometric_coefficient`, or is taken as 1 where that is empty (Reactome and curated reactions). For each pore,
  the edges that construction (c) swapped carry the note "re-oriented to the pore's flux at rest". The recount turns
  those edges back to get the direction as written, and also keeps the after-(c) direction the graph holds.
- **Tracked ions.** Na+ MAM02519, K+ MAM02200, Ca2+ MAM01413, Cl- MAM01442 and Mg2+ MAM02482 (`INORGANIC_IONS`), plus
  Reactome's chloride MAM02144. MAM02144 is counted as an ion and resolved to Cl- through the alias of decision 9.75
  (`ION_POOL_ALIASES`) before the single-ion test. An ion counts as moved when
  min(in e, out c) - min(in c, out e) is not zero.
- **Catalyst genes as the pore test saw them:**
  - Reactome: the genes joined to the reaction's catalyst entity by `member_of` edges with evidence "Reactome entity
    member".
  - Human-GEM: `catalyzed_by` edges from genes with evidence "Human-GEM GPR".
  - Curated: `catalyzed_by` and `catalyzes_reverse_transport` edges.
  - Left out: the later additions, which are the VAMP1 alternative member on 14 Reactome reactions, GABRD on RCT_975340
    (decision 9.71) and MMACHC on MAR08613 (decision 9.68). Run with these added, the recount changes no outcome.
- **GO sets.** I parsed `go-basic.obo` myself, propagating through is_a and part_of, and the GAF myself (aspect F, NOT
  rows excluded). Genes are named by the UniProt 2026_04 primary name of each GAF accession. The counts are GO:0005216
  438, GO:0005272 (Na+) 49, GO:0005267 (K+) 122, GO:0005254 (Cl-) 73 and GO:0005262 (Ca2+) 120, the same as the build's.
  Naming genes by the GAF's own symbol column instead adds 115 names to GO:0005216, all of them ComplexPortal complexes
  and none a gene.
- **Brain gate.** My own read of the GTEx v10 median-TPM file: 13 `Brain_` columns, giving 20,706 symbols with a
  maximum brain median TPM of 1 or more.
- **Human-GEM participants.** My own regex parse of `Human-GEM.xml`. 599 reactions have an inorganic-ion participant,
  and for every one of them the graph's ion participants as written equal the SBML's. `configs/human_gem_corrections.csv`
  touches no ion species.
- **Which reactions are tested** (the rule as read):
  - every Reactome reaction and every curated reaction;
  - a Human-GEM reaction only when it has an inorganic-ion participant in the SBML **and** at least one catalyst at 1 TPM
    or more in brain.

  A reaction that is tested and moves a tracked ion across c/e, with a catalyst in the GO:0005216 set, is a pore. It
  then goes through these steps:
  1. **Class.** It takes the first mixed class found over its sorted catalyst genes, if any.
  2. **Single ion.** Otherwise, if it moves one ion (after the alias) and that ion is Na+, K+, Cl- or Ca2+, it takes that
     ion only if a catalyst carries the ion's own term (decision 9.129 (2)). If no catalyst does, it is excluded.
  3. **Unclassified.** Anything else is a pore without a class.
- **Deleted reactions.** Reactions present in the input graph `graph_full_manganese` but absent from the output graph
  were recounted on the input graph's edges.

## 3. Comparison with the build's three lists

The recount finds no reaction in one set that is missing from another. The outputs are `recount/recount_sets.json`
and `recount/recount_log.txt`.

- `pore_reactions.csv` (56) = recount edges (56) = the graph's `driving_force` edges from reactions into `VM_c` (56).
  The other 3 of the 59 `driving_force` edges come from the pools NEURON_MAM02519c, NEURON_MAM02200c and NEURON_MAM01442c.
- `pore_carriers_excluded.csv` (21) = the summary's `excluded_by_the_ion_matched_test` (21) = the recount's exclusions
  (21): 20 Human-GEM (SLC1A4 17; SLC1A1 2, with MAR05330's SLC1A7 counted under it; SLC17A3 1), and RCT_2872463 (SLC9C1).
- `pores_unclassified.csv` (9) = the summary's `pores_without_a_conductance_edge` (9) = the recount's unclassified (9):
  - MAR01529, MAR07631, MAR07632 (SLC24A, moving Na+ and Ca2+, or Na+, Ca2+ and K+);
  - MAR04932, MAR05447, MAR07639, RCT_210404 (SLC1A glutamate/aspartate, K+ and Na+);
  - RCT_444008 (SLC6A4, Na+ and Cl-);
  - RCT_936897 (Na+/K+-ATPase, through FXYD1 and FXYD3).

## 4. What the gate, the deletion and the member removals do (accounted for)

- **Brain-expression gate** (code: `if reaction_id in letter_of_node and genes & brain_expressed_genes`). The gate
  applies per Human-GEM reaction, not per gene. A Human-GEM reaction with any catalyst at 1 TPM or more is tested with
  all of its catalysts, including those below 1 TPM. Reactome and curated reactions are not gated. Six Human-GEM
  reactions would pass the GO:0005216 test and are gated out (`recount/recount_gated_out_human_gem.csv`):
  - MAR06244 (SLC6A4, brain max 0.45 TPM), which would have been unclassified (it moves K+ and Na+);
  - MAR08515, MAR09874, MAR09896, MAR09900 and MAR09902 (SLC5A8, 0.27 TPM), which would have been excluded by the
    ion-matched test.

  None of the six would be a pore, so the gate removes nothing from the list.
- **MAR01527**, Human-GEM's "Sodium Transport (Uniport)", is deleted because the curated split replaces it
  (`REPLACED_HUMAN_GEM_REACTIONS`). On the input graph it passes the pore test with class HCN (HCN1 is the first of its
  sorted catalysts to have a class), and the build's `add_edge` refuses it. This is as the build reported. Of the other
  19 deleted reactions (vesicular shortcuts), none passes (`recount/recount_deleted_reactions.csv`).
- **Member removals that are built** (`REACTOME_ENTITY_MEMBERS_REMOVED`: the mucolipins, CHRNA1, CHRND, CHRNE and CHRNG
  under 37a (iii), and TRPC4AP, TRPV5 and TRPV6 under 37a (v)). None of the removed genes is a member of any of the seven
  named entities in the graph. With them put back, RCT_3295579 stays single ion (Ca2+), and RCT_622325, RCT_622326 and
  RCT_629595 stay nicotinic, neuronal: no outcome or class changes (`recount/near_misses.txt`).
- **37a (v) removals that the code says are owed and not built.** These are ANO3, ANO4, ANO5, ANO7, ANO8, ANO9 and ANO10
  on RCT_2684901, and the Kir2/4/5 genes on the GIRK reaction RCT_1013020 (KCNJ2, KCNJ4, KCNJ10, KCNJ12, KCNJ15,
  KCNJ16). All are present as catalysts in this graph. Applied, they change no outcome:
  - ANO1, ANO2 and ANO6 keep the Cl- term;
  - KCNJ3, KCNJ5, KCNJ6 and KCNJ9 keep the K+ term.

  They would shorten the catalyst lists of those two rows (10 genes to 3, and 29 to 23).

## 5. Direction (construction (c))

- **Ion directions.** After (c), every ion of every pore moves the way sign(z (V_rest - E)) sends it, computed by hand
  from the registered constants: Na+, Ca2+ and Cl- inward, K+ outward. Every `changes_ion_pool` edge of the pores has the
  matching sign. There are 0 mismatches (`recount/direction_check.py`).
- **Re-oriented reactions.** The recount's set of re-oriented reactions equals the summary's nine: RCT_1296046 (K+); the
  six Reactome Cl- efflux reactions RCT_2684901, RCT_2744228, RCT_2744242, RCT_2744349, RCT_2744361 and RCT_9659568; and
  the K+ of the two 5-HT3 reactions, RCT_9648983 and RCT_975311. No reaction outside the 56 carries the re-orientation
  note.
- **Pore membership.** The swap only changes the sign of a reaction's net movement, not whether it moves an ion, so it
  does not change which reactions are pores. The recount counts pores on the as-written direction, as the build does.

## 6. Row checks

- **All 56 rows, field by field** (`recount/check_rows.py`, `recount/check_rows.txt`). Each field was recomputed from
  the graph:
  - the catalyst genes, their count, the GO:0005216 subset, and the subset carrying the moved ion's own term;
  - the ions moved as written and after (c), and whether the reaction was re-oriented;
  - the conductance sign, weight and evidence string, and the `voltage_gates` sign;
  - the catalyst entities, and the Reactome export (the `id="reaction_<n>"` searched in the 15 v98 SBML).

  The result was **no problem**. The one difference between the graph's catalyst genes and those at build time is GABRD
  on RCT_975340, which the CSV already records in `catalyst_genes_build_time_differ`.
- **Weights by hand** from the registered constants:
  - Single ion: Na+ E +62.48 mV, giving +1 x 24.5597 mV; K+ -95.11, giving -1 x 14.3243; Cl- -83.67, giving -1 x 2.0122;
    Ca2+ +137.11, giving +1 x 0.0120.
  - Mixed classes, using the GHK chord shares (Na+ 3.10241, K+ 0.59768 per unit permeability): 5-HT3 E_rev -0.06 mV
    and 18.9544 mV; Nav +47.86 and 22.7667; HCN -22.90 and 17.0561; nicotinic neuronal -2.70 and 18.7961; AMPA and
    kainate -0.83 and 18.9090; NMDA, P2X and TRPM4/5 +2.17 and 19.0854; NALCN +4.04 and 19.1936.

  All equal the graph's edges. The 56 weights sum to 685.3595 mV, with 29 edges of sign +1 and 27 of sign -1 and a
  signed sum of +182.7132 mV.
- **Five rows read edge by edge** (`recount/five_rows.txt`): MAR06534, RCT_975311, RCT_2744228, RCT_1296127 and
  MAR_NAV_SODIUM. For each I read the participants (including the swapped edges), the catalysts and the entity members,
  `driving_force`, `voltage_gates` and `changes_ion_pool`. All agree with the CSV.
  - The 43 members of RCT_1296127 are those listed, and the `voltage_gates` sign is +1.
  - RCT_975311 has HTR3A to HTR3E with K+ turned outward.
  - RCT_2744228 has BSND, CLCN1, CLCN2, CLCNKA and CLCNKB with Cl- turned inward.
  - MAR_NAV_SODIUM has SCN1A to SCN5A, SCN8A to SCN11A, Nav class, and gates +1.
- **Other statements of the build report, confirmed:**
  - 32 pores come from R-HSA-112316 and 13 from R-HSA-983712;
  - there are 9 `voltage_gates` edges (Reactome 5, curated 4), all onto pores;
  - there are 260 distinct catalyst genes in the graph (225 carrying GO:0005216), 259 at build time;
  - there are 919 Reactome reaction nodes.

## 7. Points beside the list (not errors in it)

1. **The brief's description of the gate does not match the code.** The brief says genes below 1 TPM in GTEx brain
   never reach the pore test. The code gates only Human-GEM reactions, and as a whole (section 4). **Four Reactome
   pores have no catalyst at 1 TPM or more in GTEx brain:**
   - RCT_9701055 (TRPA1, maximum 0.07 TPM);
   - RCT_975449 (GABRR1 to GABRR3, maximum 0.56);
   - RCT_1299338 (TRESK, KCNK18 0.19);
   - RCT_1299359 (TALK, KCNK16 and KCNK17, maximum 0.54).

   Under the code they are right. A gate applied per gene to every source would leave 52. Which reading is intended is
   not for this pass to say (`recount/brain_tpm_of_deciding_genes.csv`). In every other pore, at least one of the
   genes that decide it (its class gene or its ion-term gene) is at 1 TPM or more.
2. **MAR06534 is an anion exchanger.** It is "transport of chloride (cytosol to extracellular)", catalysed by SLC26A2,
   SLC26A7, SLC26A8 and SLC26A9, and it moves 2 HCO3- out for each Cl- in. HCO3- is not a tracked ion, so the reaction
   is a single-ion Cl- pore. This is the limit the code's comment records for SLC26A7 and SLC26A8; it is stated here
   because the HCO3- stoichiometry is in the graph. Other reactions with an untracked ion and a GO:0005216 catalyst
   (HCO3-, H+, NH4+, Mn2+) are listed in `recount/near_misses.txt` (b). None of them is a pore in this list except
   MAR06534.
3. **One UniProt accession did not map.** Q9UIU0, one of the 12 accessions of Reactome's "Voltage Gated Ca2+ Channel"
   entity (species_210378, the catalyst of RCT_210420), is not in the reviewed UniProt 2026_04 table. RCT_210420
   therefore lists 11 genes. The pore stands on the other 11. I did not identify the accession, because looking it up
   would be a source read.

Also checked, with no effect on the list:

- No reaction moves Mg2+ across the plasma membrane with a GO:0005216 catalyst. The only Mg2+ reaction is MAR09586,
  which has none.
- No tested reaction that moves a tracked ion lacks a catalyst gene.
- No reaction has a GO:0005216 gene attached only as a stimulator, an inhibitor or a member of a participant entity.
- No reaction outside the tested sources would pass (MAR_MN2_UPTAKE moves Mn2+, which is not tracked).

## 8. Files (all under the scratch directory `pores37a/`)

| file | what |
|---|---|
| `recount/recount_pores.py` | the independent recount |
| `recount/near_misses.py`, `recount/near_misses.txt` | near-miss scans and member-removal counterfactuals |
| `recount/check_rows.py`, `recount/check_rows.txt` | all 56 rows against the graph, weights by hand |
| `recount/five_rows.py`, `recount/five_rows.txt` | five rows read edge by edge; mixed weights by hand |
| `recount/brain_gate.py`, `recount/brain_tpm_of_deciding_genes.csv` | brain expression of the genes that decide each pore |
| `recount/direction_check.py` | after-(c) directions, pool-edge signs, re-oriented set |
| `recount/recount_all_reactions.csv` | every reaction of the graph with the recount's outcome |
| `recount/recount_sets.json`, `recount/recount_log.txt`, `recount/run1.log` | the sets and their differences |
| `recount/recount_gated_out_human_gem.csv`, `recount/recount_deleted_reactions.csv` | gated-out and deleted reactions |

No file in the repository, in `data/raw`, in the main checkout or in `land-1204` was written. Nothing was committed or
pushed.
