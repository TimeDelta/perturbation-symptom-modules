# Progress log: independent recount of the 37a pore reactions (6 December 2026)

Graph checked: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/pores37a/build/graph_full_neuronal_pores (scratch build of 6 December 2026).

## Step 1 (start)
- Created recount/ and this log. Next: read build_report.md and its progress log.

## Step 2: build report and its progress log read
- Build claims: 56 pore reactions (Human-GEM 3, Reactome 45, curated 8), carriers_excluded 21, pores_unclassified 9, unsettled 0; MAR01527 passed the pore test but its edge was refused (deleted reaction). Graph = scratch build 6 Dec 2026 at commit 4fc91c9c, wt/ worktree.
- Next: read the pore rule in wt/mechanistic_pathway_learning/graph/reactome_import.py (read only) and build_neuronal_graph_variant.py.

## Step 3: rule read (wt/ at 4fc91c9c, read only)
- reactome_import.import_reactome_layer: reaction_records = every Reactome reaction (catalyst genes = union of member_of genes of its catalyst species, built from the Reactome member_of edges only, before add_curated_mechanisms/add_alternative_members), every curated reaction (its catalysts), and Human-GEM reactions from read_human_gem_participants(ion bases Na,K,Ca,Cl,Mg) whose catalysts (after HUMAN_GEM_CATALYSIS_REMOVED and vesicular removal) include >=1 brain-expressed gene (GTEx brain max median TPM >= 1). The gate is per reaction, Human-GEM only; Reactome/curated are not gated.
- Pore test: moved (ions_moved_inward over ion_set = Na,K,Ca,Cl,Mg,MAM02144) non-empty AND catalyst_genes & GO:0005216 set. Then pore_class = first mixed class over sorted(all catalyst genes); single_ion = the one ion name after alias MAM02144->MAM01442, if in IONS_WITH_A_CONDUCTANCE_TERM. class -> edge; single ion w/o ion term -> carriers_excluded; single ion with term -> edge; else pores_unclassified. add_edge refuses deleted nodes (MAR01527).
- Entity member removals (37a iii, v; mucolipins) via REACTOME_ENTITY_MEMBERS_REMOVED in experiments/build_neuronal_graph_variant.py.
- Next: read membrane_potential.py (mixed classes, IONS_WITH_A_CONDUCTANCE_TERM, weights) and inspect graph columns.

## Step 4: graph and inputs inspected (6 Dec 2026)
- Graph: nodes 36,884 (reaction 13,804; gene 12,817; metabolite 8,581; protein_entity 1,681), edges 261,053; driving_force 59; voltage_gates 9.
- Edge columns: source_id, target_id, relation_type, sign, evidence_source, stoichiometric_coefficient (Human-GEM only; NaN on Reactome/curated), weight.
- Build-time catalyst provenance in graph: member_of evidence "Reactome entity member" 6,711 (build-time); 16 "curated alternative member for VAMP2" and 1 "curated dead-end mechanism, decision 9.71" (GABRD) added after the pore pass; catalyzed_by into MAR\d: 1 edge "curated dead-end mechanism, decision 9.68" added after the pore pass; catalyzes_reverse_transport 3 (SLC6A2/3/4 efflux, curated).
- Reoriented participant edges carry the note "re-oriented to the pore's flux at rest" (seen on RCT_2684901), so the as-written direction can be restored from the graph.
- Human-GEM corrections table (configs/human_gem_corrections.csv) touches no ion species (Na/K/Ca/Cl/Mg), so a raw parse of Human-GEM.xml gives the ion participants the build read.
- GTEx v10 gct columns are Brain_* (13). Brain gate in build: symbol set with max Brain_* median TPM >= 1 (Description column), applied per Human-GEM reaction only (needs >=1 brain-expressed catalyst).
- GO set rule (protein_descriptors.genes_annotated_with_go_terms): aspect F, not NOT, propagated is_a+part_of, symbol = UniProt 'Gene Names (primary)' of the GAF accession.
- Next: write recount/recount_pores.py (own code; imports only mixed_pore_class_of_gene from wt).

## Step 5: recount run 1 (recount/recount_pores.py; outputs recount/recount_log.txt, run1.log, recount_all_reactions.csv, recount_sets.json, recount_gated_out_human_gem.csv, recount_deleted_reactions.csv)
- Graph: scratch build graph_full_neuronal_pores of 6 Dec 2026. GO sets (own parse, UniProt primary names): GO:0005216 438; Na 49; K 122; Cl 73; Ca 120 (equal to the build's counts). The GAF symbol route adds 115 GO:0005216 symbols, all ComplexPortal complex names (none a gene).
- GTEx: 13 Brain_ columns; 20,706 symbols with max brain median TPM >= 1.
- Human-GEM.xml raw parse: 599 reactions with an inorganic-ion participant; graph ion participants (as written) equal the raw SBML for all of them (0 mismatches).
- RECOUNT: 56 pore reactions (Reactome 45, curated 8, Human-GEM 3); classes identical to the build; carriers_excluded 21; unclassified 9. Set differences recount vs pore_reactions.csv, vs graph driving_force edges, vs carriers CSV/summary, vs unclassified CSV/summary: ALL EMPTY. Class disagreements: none.
- Post-pass catalyst additions (VAMP1 on 14 Reactome reactions, GABRD on RCT_975340, MMACHC on MAR08613) change no outcome.
- Brain gate: 6 Human-GEM reactions would reach the GO:0005216 test but fail the gate (SLC6A4 MAR06244 -> would be unclassified; SLC5A8 x5 -> would be carriers_excluded). None would be a pore.
- Deleted reactions (20 in base graph, not in output): only MAR01527 would pass (class HCN), as the build reported.
- Next: near-miss scans (GO:0005216 genes linked not as catalysts; untracked ions; ion-like nodes under untracked base ids; Mg2+), member-removal counterfactuals, five-row check.

## Step 6: near-miss scans and counterfactuals (recount/near_misses.py -> recount/near_misses.txt)
- (a) reactions moving a tracked ion across the plasma membrane with a GO:0005216 gene attached only as stimulator/inhibitor or participant-entity member: 0.
- (b) untracked ions with a GO:0005216 catalyst: HCO3- (MAR01914, MAR04946 sulfate exchangers; MAR06534 Cl-/HCO3- which IS a pore, Cl- single ion; RCT_2752067 BEST HCO3-), H+ (SLC1A glutamate/aspartate x4, SLC9C1), NH4+ (MAR01529), Mn2+ (MAR_MN2_UPTAKE, manganese variant reaction, no tested source). Out of the tracked set by design.
- (c) Mg2+: only MAR09586, no GO:0005216 catalyst. No Mg2+ pore; the build's refusal for untracked charge never triggers.
- (d) all 37a (iii)/(v) and mucolipin member removals are applied in the graph (removed genes members of none of the 7 entities); putting them back changes no outcome or class. The owed 37a (v) removals the code names as not built (ANO3/4/5/7/8/9/10 on RCT_2684901; KCNJ2/4/10/12/15/16 on GIRK RCT_1013020) are NOT applied in this graph (all present as catalysts); applying them changes no outcome or class (ANO1/2/6 keep Cl- term; KCNJ3/5/6/9 keep K+ term).
- Next: brain TPM of the deciding genes of each pore; then full check of all 56 rows programmatically + 5 rows by hand; independent weight recompute.

## Step 7: all 56 rows checked against the graph (recount/check_rows.py -> recount/check_rows.txt)
- Every field of every row equal to the graph/recount: catalyst genes (graph), n, GO:0005216 subset, moved-ion channel-term subsets, ions moved as written and after (c), reoriented flag, conductance sign, weight (1e-5), evidence string, voltage_gates sign, catalyst entities, Reactome pathway (searched id="reaction_<n>" in the 15 v98 SBML). PROBLEMS: none.
- Single-ion weights by hand from the registered constants: Na +62.48 mV -> +1 x 24.5597; K -95.11 -> -1 x 14.3243; Cl -83.67 -> -1 x 2.0122; Ca +137.11 -> +1 x 0.0120 mV: equal to the graph. Mixed classes: E_rev by hand equal to each evidence string, sign +1 for all (all above -72.6 mV); weights equal the module's class value. Sum 685.3595 mV.
- Only build-time/graph catalyst difference among the 56: GABRD on RCT_975340 (the CSV records it).
- Next: by-hand readout of 5 rows from the raw edges; brain TPM of deciding genes.

## Step 8: five rows by hand, brain gate of deciding genes, directions (recount/five_rows.txt, brain_tpm_of_deciding_genes.csv, direction_check.py output)
- Five rows (MAR06534, RCT_975311, RCT_2744228, RCT_1296127, MAR_NAV_SODIUM) read edge by edge: catalysts, members, ions, re-oriented edges, driving_force sign/weight, voltage_gates, changes_ion_pool all agree with the CSV. Mixed weights by hand (GHK chord shares: Na 3.10241, K 0.59768) equal the graph (5-HT3 18.9544, Nav 22.7667, HCN 17.0561, ...).
- After-(c) direction of every ion of the 56 equals sign(z(V_rest-E)) by hand (Na, Ca, Cl in; K out); changes_ion_pool signs agree; re-oriented set (9) equals the summary's list; no non-pore carries the re-orientation note.
- Brain: 4 Reactome pores have NO catalyst >= 1 TPM in GTEx brain (RCT_9701055 TRPA1 0.07; RCT_975449 GABRR1-3 max 0.56; RCT_1299338 KCNK18 0.19; RCT_1299359 KCNK16/17 max 0.54). The code gates only Human-GEM reactions (reaction-level), so these are right under the code; they would drop if the gate were per gene for all sources.
- Next: check Reactome ion reactions with catalyst entities but no mapped genes (UniProt mapping losses); then write the report.

## Step 9: mapping and summary checks
- 919 RCT_ reaction nodes (= summary). Tested reactions moving a tracked ion across the PM: 425 (Human-GEM 356, Reactome 61, curated 8); none without a catalyst gene; 339 have catalysts but none with GO:0005216 (Human-GEM 327, Reactome 12: SLC6/SLC12/SLC5A7/SLC38A2 cotransporters, PMCA ATP2B1-4, H+/K+ ATPases, SLC9B1/C2).
- UniProt: 1,552 accessions in the 15 SBML; 2 not in the reviewed 2026_04 table: Q2F514 (an autophagy cargo entity, not on the ion path) and Q9UIU0, one of 12 accessions of species_210378 "Voltage Gated Ca2+ Channel" (catalyst of RCT_210420), so RCT_210420 lists 11 genes. Not identified (a lookup would be a source read). No effect on membership.
- Build report statements verified: 32 R-HSA-112316 + 13 R-HSA-983712; voltage_gates 9 (Reactome 5, curated 4), all onto pores; distinct catalyst genes 260 (225 GO:0005216), 259 build-time; 59 driving_force into VM_c = 56 + 3 pools; 29 positive, 27 negative, signed sum +182.7132 mV.
- Next: write recount_report.md.

## Step 10: report written (recount_report.md), 6 Dec 2026
- Verdict: agree, 56 = 56, same ids and classes; carriers 21 and unclassified 9 identical; no error found in the build's list. Corrected a count I had typed in the report before checking it (SLC1A4 carriers 17, not 18; checked against pore_carriers_excluded.csv).
- Read-only check: git status of main checkout, land-1204 and wt; files under data/raw newer than the pass start.
- Result: git status clean in the main checkout, land-1204 and wt; no file under data/raw newer than 17:18 UTC. Pass complete.
