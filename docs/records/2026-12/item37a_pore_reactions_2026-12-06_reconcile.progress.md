# Progress log: reconcile_report.md (pore reactions of item 37a, reconciliation pass, 6 December 2026)

Engineering pass, read only on the repository. Writes only under the pores37a scratchpad.

## Step 0 (6 Dec 2026)
- Read pore_counts.json of the scratch build (graph: pores37a/build/graph_full_neuronal_pores, measured 2026-12-06):
  56 pore reactions (Human-GEM 3, Reactome 45, curated 8); 260 distinct catalyst genes; conductance weight sum 685.36 mV;
  21 carriers excluded; 9 unclassified; 0 unsettled; MAR01527 passed the pore test but was deleted.
- Next: read build_report.md and pore_reactions.csv.

## Step 1 (6 Dec 2026)
- Read build_report.md (scratch build at 4fc91c9c, graph pores37a/build/graph_full_neuronal_pores, 6 Dec 2026): 56 pore
  reactions listed in section 7 (45 Reactome, 8 curated, 3 Human-GEM); 260 distinct catalyst genes in the graph, 259 at
  build time (GABRD on RCT_975340 differs). Section 6 says the repository holds no list of the 12 Nov reactions.
- Next: read decision rows 9.112, 9.113, 9.129, 9.132, preregistration item 37a, rulings draft, records.

## Step 2 (6 Dec 2026): repository documents read (land-1204 at 75f5d8bb = 4fc91c9c + 3 commits; the 3 commits touch no graph code, `git diff --stat 4fc91c9c HEAD`)
- Rows saved: reconcile/row_9.112.txt, row_9.113.txt, row_9.129.txt, row_9.132.txt.
- 9.129 (12 Nov dry run at commit 22e7e6e9, neuronal variant of data/processed/graph_full_manganese of 4 Nov): 56 conductance
  edges, 685.2 mV, pool edges 2.296 mV; single-ion Na 3, K 16, Cl 11 (with GABA_A and glycine receptor), Ca 7; 21 sodium
  carriers turned away (SLC1A4 17, SLC1A1 2, SLC17A3 1, SLC9C1 1). 10 Nov pass: 26 carriers on v5 (5 SLC5A8, below 1 TPM).
  Names no 56-list. "267 catalyst genes of the 56 pore reactions" (screen of 13 Nov, against TCDB/UniProt).
- 9.112 names RCT_975340, RCT_975389, RCT_975449, MAR05433 (4 of 10 conductive-channel reactions on 4 Nov graph_full_neuronal),
  RCT_1296046 (written as influx), six chloride channels written as efflux (unnamed), MAR05990 KCC2, MAR04956 NKCC1 (carriers).
  Construction (c) coded in 450fa62c (6 Dec).
- 9.113 names calcium pores on v5: MAR_CAV1_CALCIUM, MAR_CAV3_CALCIUM, RCT_210420, MAR_ORAI_CALCIUM, RCT_9701055, RCT_9701141,
  RCT_3295579; calcium-written mixed: RCT_432164, RCT_622326, RCT_629595, RCT_975311, RCT_9648983, RCT_451311, RCT_399712;
  RCT_8949703 NCX3, MAR07631/07632/01529/07630/00119/07629 carriers.
- preregistration 37a names RCT_629595, RCT_3295579, RCT_2684901, MAR_SODIUM_LEAK, MAR06534, RCT_432164; "267 catalyst
  genes of the 56 pore reactions"; 47 populations (37a vii).
- rulings draft s.10-11: 17 Nov same-pore table "52 populations over the 56 pore reactions (65 pore nodes after the ruled
  splits)"; the table itself is not in the repository (item37a_pass_check_2026-11-28.md s.1, s.6, s.8 item 6).
- item37a_pass_check_2026-11-28.md table rows name: RCT_629595, RCT_3295579, RCT_3295580, MAR05433 ("and two Reactome"),
  RCT_2684901, RCT_2730664, MAR_SODIUM_LEAK, RCT_1296043, MAR_HCN_CURRENT, RCT_975311, RCT_9648983, MAR_P2X_CATION_ENTRY,
  RCT_399712, RCT_451311, RCT_432164, RCT_975449, RCT_975340, RCT_975389, RCT_2671885, MAR_ENAC_SODIUM, MAR_ORAI_CALCIUM,
  MAR_NAV_SODIUM, RCT_210420, MAR_CAV1..., MAR06534.
- Next: read drafts/item37_pass_checks_for_the_owner_2026-11-28.md, git grep for all RCT_/MAR ids in records near "pore",
  and look for the 27 Nov pass files on disk (data/raw/public_pages/fable_passes_2026-11-27/item37a/).

## Step 3 (6 Dec 2026): where each of today's 56 ids is named in the repository (land-1204 HEAD 75f5d8bb)
- `git grep -lw <id>` for each id (study_sheet_figures excluded): output reconcile/today_ids_where.txt.
- 33 of the 56 are named in at least one tracked file; 23 are named in none (pending check of context and of
  docs/study_sheet_figures): MAR06058, RCT_399711, RCT_420980, RCT_438037, RCT_451310, RCT_2744228, RCT_2744242,
  RCT_2744349, RCT_2744361, RCT_9659568, RCT_1013020, RCT_1296024, RCT_1296035, RCT_1296037, RCT_1296039, RCT_1296127,
  RCT_1296348, RCT_1299297, RCT_1299318, RCT_1299338, RCT_1299359, RCT_1369017, RCT_2672334.
- Next: extract every RCT_/MAR id from the pore-context documents and subtract today's 56.

## Step 4 (6 Dec 2026): ids near pore keywords in every tracked file (reconcile/context_scan.py)
- Scanned all tracked .md/.py/.csv/.json/.txt/.bib/.sh/.jsx outside data/, docs/generated/, docs/study_sheet_figures/ for
  RCT_/MAR ids within 250 characters of pore|channel|conductance|driving_force|VM_c|carrier test|ion-matched|single-ion.
  Output: reconcile/pore_context_ids.tsv (92 ids: 31 of today's 56, 61 others), windows in pore_context_windows_not_today.txt.
- The 61 others, read one by one: none is named as a plasma-membrane pore reaction of the conductance-edge set. They are
  carriers or pumps (MAR04956 NKCC1, MAR05990 KCC2, MAR05429 pump, MAR00119/07629 PMCA, MAR07630-07632/01529 exchangers,
  RCT_8949703 NCX3), organellar channels or store releases (RCT_2855020 RYR, RCT_169683 ITPR, RCT_2685505 TPCN, RCT_427910
  SERCA, MAR_TRIC_A/B_POTASSIUM, MAR_TMEM175_POTASSIUM, MAR_TRPML_CALCIUM_RELEASE), binding or release reactions
  (RCT_420724 CASR, RCT_210430, RCT_210444, MAR_HISTAMINE_*), gene-free reversible Human-GEM reactions (MAR08976 K
  Transport, MAR11311 Ca2+ diffusion; v5_pore_flux_9112c draft), Human-GEM upstream-change records, and synthetic test ids
  (RCT_500, RCT_700-705, MAR_TEST*, MAR_KIR, MAR_NAV, MAR_HCN_SODIUM, MARK0002/MARN0002).
- One is a pore reaction the build removes: MAR01527 (Human-GEM "Sodium Transport (Uniport)"), deleted by
  REPLACED_HUMAN_GEM_REACTIONS and replaced by MAR_NAV_SODIUM, MAR_HCN_CURRENT, MAR_SODIUM_LEAK, MAR_ENAC_SODIUM.
- Next: read membrane_potential_constants.md near line 576, drafts/item37_pass_checks_for_the_owner, v5_pore_flux draft;
  then the git log -p of the five code files since 2026-11-12.

## Step 5 (6 Dec 2026): code changes since 12 Nov 2026 on the five named files (git log, land-1204)
- The dry run of 9.129 is at 22e7e6e9 (2026-11-12T21:55Z). Later commits touching the five files:
  reactome_import.py: 2c3696d1 (27 Nov), d448c58d, 7412ae63 (27 Nov), 450fa62c, 6504b452, 08779e7d, 6d8a19e6 (6 Dec).
  membrane_potential.py: 5c50c3d7 (20 Nov), b6f3b8d7 (23 Nov), 2c3696d1, 7412ae63 (27 Nov), 3002bf58 (28 Nov), 450fa62c (6 Dec).
  protein_descriptors.py: none after 22e7e6e9. curated_mechanisms.py: none since 12 Nov.
  build_neuronal_graph_variant.py: 4c9ec119 (20 Nov, Human-GEM corrections), 2c3696d1, 8cd37276 (27 Nov), 450fa62c,
  d2f49c97 (37o merge), 6d8a19e6, 2cb1f315, 64cad551, b91a6db1 (6 Dec).
- 2c3696d1 (27 Nov): (a) MIXED_PORE_PERMEABILITIES: nicotinic P_K/P_Na 1.2 -> 1.23 (weight 18.83 -> 18.80 mV), NALCN 1.0 ->
  1.2/1.3 (19.09 -> 19.19 mV); (b) REACTOME_ENTITY_MEMBERS_REMOVED gains CHRNA1 (RCTE_629600, 629592, 629586, 629581),
  CHRND/CHRNE/CHRNG (RCTE_629590, 629576), TRPC4AP, TRPV5, TRPV6 (RCTE_3295582): 7 genes out of pore catalyst entities.
- Next: check those 7 genes against today's catalyst list and the raw SBML; then inspect the other commits' diffs.

## Step 6 (6 Dec 2026): rerun of the neuronal build with the code of 22e7e6e9 (the dry run's commit) on today's inputs
- Extracted the tree at 22e7e6e9 with `git archive 22e7e6e9 | tar -x` into reconcile/src_22e7e6e9 (read only on the repo).
- data/raw inside it is a symlink mirror made with `cp -rs` of /home/user/perturbation-symptom-modules/data/raw (real
  directories, symlinked files), so a new file written by the build lands in scratch.
- Base graph: today's pores37a/build/graph_full_manganese (built at 4fc91c9c); the same explicit inputs as today's build.
- Ran (17:27:23Z to 17:27:33Z, exit 0; log reconcile/build_22e7e6e9/neuronal.log) `PYTHONPATH=. python
  experiments/build_neuronal_graph_variant.py --base-graph-dir pores37a/build/graph_full_manganese --output-dir
  reconcile/build_22e7e6e9/graph_full_neuronal_pores --reactome-dir <held>/reactome_v98 --chebi-obo <held>/chebi/chebi_core.obo.gz
  --uniprot-table <held>/agent_ad1bb_raw/uniprot/uniprot_human_reviewed.tsv.gz --go-annotations pores37a/raw/gene_ontology/goa_human.gaf.gz
  --go-ontology pores37a/raw/gene_ontology/go-basic.obo --membrane-potential pores_and_clamped_pools` from reconcile/src_22e7e6e9.
  Nothing new under the real data/raw (find -newer: none); no non-symlink file written in the mirror.
- Extractor reconcile/tools/pores_of_graph.py on both graphs (pores_today.json, pores_22e7e6e9.json):
  today (4fc91c9c code): 56 pores, 260 distinct catalyst genes, 685.3595 mV, pools 2.296 mV, 9 voltage_gates.
  22e7e6e9 code, same inputs: 56 pores, 267 distinct catalyst genes, 685.2497 mV (685.2 as 9.129 records), pools 2.296 mV, 9 gates.
  So the 12 Nov dry run's three numbers (56, 685.2, 267) are reproduced by the 12 Nov code on today's inputs.
- Next: compare the two graphs reaction by reaction, gene by gene, weight by weight.
- Comparison (reconcile/pores_22e7e6e9.json vs pores_today.json): the same 56 reaction ids; no sign, evidence or
  voltage_gates difference; pool edges equal. Differences: weight of RCT_2730664 and MAR_SODIUM_LEAK (NALCN) 19.0854 ->
  19.1936 mV; RCT_622325, RCT_622326, RCT_629595 (nicotinic) 18.8317 -> 18.7961 mV; catalyst genes lost: RCT_3295579
  TRPC4AP, TRPV5, TRPV6; RCT_622325 CHRND, CHRNE, CHRNG; RCT_622326 and RCT_629595 CHRNA1. Genes only in the old graph:
  CHRNA1, CHRND, CHRNE, CHRNG, TRPC4AP, TRPV5, TRPV6 (7); 267 - 7 = 260. Weight: 2 x 0.1082 - 3 x 0.0356 = +0.1098 mV.
- Next: attribute to a single commit by building at 2c3696d1^ and 2c3696d1.

## Step 7 (6 Dec 2026): attribution to one commit
- Built the neuronal variant (same inputs and base) with the trees of 18ce04cf (= 2c3696d1^) and 2c3696d1, each from
  `git archive`, 17:28Z, both exit 0; logs reconcile/build_<commit>/neuronal.log; nothing new under the real data/raw.
- 18ce04cf: 56 pores, 267 genes, 685.2497 mV. 2c3696d1: 56 pores, 260 genes, 685.3595 mV. So commit 2c3696d1 (27 Nov
  2026, items 37d and 37a (iii)/(v)) alone accounts for 267 -> 260 and 685.25 -> 685.36 mV on these inputs.

## Step 8 (6 Dec 2026): inputs of the 12 Nov dry run against today's
- data/raw/reactome and data/processed are not on this machine, so the 12 Nov inputs cannot be read.
- docs/data_sources.md (UniProt row): the 12 Nov graphs read UniProt 2026_04 fetched 4 Nov 2026 by paged search,
  8,376,727 bytes, sha256 7314cf58...; today's held copy is 2026_04 fetched 4 Dec 2026 by stream, 8,297,806 bytes,
  sha256 2e424af8.... Same release, different bytes.
- Reactome: the 12 Nov dry run read data/raw/reactome/current = v98 fetched 4 Nov (9.111). The rulings draft appendix
  (13 Nov Fable pass) records R-HSA-112316.sbml v98 sha256 9f6c17cf...b66e, the same 8+4 characters as today's held
  R-HSA-112316 (9f6c17cf2724...b66e). No repository record holds the 4 Nov hash of R-HSA-983712 or the other 13 exports.
- GO: today's GAF and ontology have the SHA-256 docs/data_sources.md records (fetched 2026-10-07), per build_report.md.
- Base graph: 12 Nov used graph_full_manganese of 4 Nov; today's is built at 4fc91c9c. Not on disk to compare.
- Since the 12 Nov code on today's inputs gives 56 / 685.2497 mV / 267 genes, and the same class split and carrier
  list 9.129 records, no input difference shows in these counts; reaction identities on 12 Nov cannot be checked.

## Step 9 (6 Dec 2026): evidence strings, build-time gene count, MAR01527
- pores_of_graph.py first read a non-existent `evidence` column (the edge table has `evidence_source`); fixed and rerun on
  all four graphs (counts unchanged). Evidence strings differ on 5 reactions only: NALCN E_rev +2.2 -> +4.0 mV
  (RCT_2730664, MAR_SODIUM_LEAK); nicotinic E_rev -2.1 -> -2.7 mV (RCT_622325, RCT_622326, RCT_629595). Classes equal.
- Member_of gene edges into pore catalyst entities: 22e7e6e9 graph 268 (267 "Reactome entity member" + GABRD's curated
  dead-end edge, 9.71); today 260 (259 + GABRD). So 267 is the graph-based distinct count under the 12 Nov code; by the
  build report's subtraction (GABRD joins after the pore test), the build-time count would be 266 (not captured).
- Summary keys only in today's build: pores_reoriented_to_the_flux_at_rest, human_gem_pore_edges_turned (450fa62c and
  6504b452/08779e7d, 6 Dec), reactome_small_molecules_merged_into_human_gem (d2f49c97). entity_members_removed 3 -> 16.
  These change no pore membership, weight, sign, gene set, gate or pool edge (2c3696d1 graph = today's on all of them).

## Step 10 (6 Dec 2026): base graph at the 12 Nov code - FAILED
- Tried the whole chain at 22e7e6e9 (build_physiology_graph, then manganese, then neuronal) on today's raw inputs,
  17:31Z, into reconcile/build_22e7e6e9_full. The base build exited 1: `ValueError: cluster types with no cell class:
  ['astrocytes', 'bergmann glia', ...]` from brain_expression_descriptors.hpa_cell_class_table (the HPA file on disk is
  the release decision 9.155 moved to on 27 Nov; the 22e7e6e9 code does not know its cluster types). Manganese and
  neuronal then exited 1 for want of a base. So the effect of base-graph code changes since 12 Nov cannot be isolated on
  today's inputs; the neuronal-step comparison (Step 6-7) uses today's base for both. Nothing new under data/raw.

## Step 11 (6 Dec 2026): report written
- reconcile_report.md written (sections 1-9). Checked: the two summaries' pores_without_a_conductance_edge,
  excluded_by_the_ion_matched_test and conductance_edges lists are equal between the 22e7e6e9 rebuild and today's build.
- Done; result returned to the launching session.
