# Pore reactions of amendment item 37a: build report

Engineering pass, 6 December 2026 (17:03 to about 17:21 UTC). Not research: nothing here interprets the list for any
decision; that is for a later Fable pass. Progress log: `build_report.md.progress.md` beside this file.

**Graph the numbers were measured on:** a scratch build made today, 6 December 2026, at repository commit `4fc91c9c`
(detached worktree `pores37a/wt`), directory
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/pores37a/build/graph_full_neuronal_pores`
(Human-GEM 2.0.1, Reactome release 98 exports of 4 December 2026, ChEBI 258, UniProt 2026_04, GO 2026-07-26 ontology
with the GAF of 2026-05-21, `--membrane-potential pores_and_clamped_pools`). It is NOT the graph decision 9.129's dry
run of 12 November 2026 used (the neuronal variant from `graph_full_manganese` of 4 November 2026), which is not on
this machine; the counts of that dry run are quoted in section 6 only as history beside this build's.

## 1. Held-copy checksums

`sha256sum -c SHA256SUMS` in `data/raw/_held_copies_2026-12-04`: **all 43 listed files OK** (exit 0; output in
`sha256sums_check.txt`). Every file in that directory is listed except `README.txt` and `SHA256SUMS` itself.
`reactome_v98/pathways.json` says `"reactome_release": "98"` and lists 15 pathways; for each, the SBML's SHA-256 equals
the value in `pathways.json` and in the file's `.pin.json`, and its byte count matches. Fetched
2026-12-04T21:04:13Z to 21:04:24Z from `https://reactome.org/ContentService/exporter/sbml/<id>.xml`.

## 2. Inputs

| Input | Path | SHA-256 | Version / note |
|---|---|---|---|
| Human-GEM SBML | data/raw/Human-GEM/model/Human-GEM.xml | 6ce49b620391f0ad76be24fdbdfc884fa376ff534dd3813c95abbe9d8c66fa5e | Human-GEM.yml says `version: 2.0.1`, date 2026-03-26: the `v2.0.1` tag scripts/fetch_raw_sources.sh pins (it pins the tag, no SHA-256) |
| Human-GEM YAML | data/raw/Human-GEM/model/Human-GEM.yml | 3b944902a44f5f0e9dfcf23f8b9b4a54891bfb85ae711f8540e72ffbfcfa1f9a | 2.0.1 |
| Human-GEM genes | data/raw/Human-GEM/model/genes.tsv | 7b37ce037f4f1e2a01d92547145ffadccd792ec4d84a82632c84ed39fa2fb3de | 2.0.1 |
| Human-GEM metabolites | data/raw/Human-GEM/model/metabolites.tsv | c31439f997a6d4a68ba6d00971243a600d1c9523b736d876b285a8f8a4c9ab34 | 2.0.1 |
| Human-GEM reactions | data/raw/Human-GEM/model/reactions.tsv | e47947c5934b69aed12ad30c45b0049ffc39b40da06e92e557c04500bf4a7834 | 2.0.1 (not read by these three builds as far as their arguments show; listed for completeness) |
| Reactome v98 (15 SBML + pathways.json) | data/raw/_held_copies_2026-12-04/reactome_v98 | per file in SHA256SUMS; pathways.json 11312e34bec197921619f0667bd0a8212f409fd1d8978698a00771b6f8ba340a | release 98, fetched 2026-12-04 |
| ChEBI | data/raw/_held_copies_2026-12-04/chebi/chebi_core.obo.gz | 24b3211eda5f4f1201cb59a50de12ed09efa70d2395933033a5a774a09fdf76b | `data-version: chebi/258`, date 04:12:2026 12:27 |
| UniProt reviewed human proteome | data/raw/_held_copies_2026-12-04/agent_ad1bb_raw/uniprot/uniprot_human_reviewed.tsv.gz | 2e424af8c40e60eb8d68a770df83cf806eadde0947adda09fefebda33bc1a1d8 | pin: `x_uniprot_release` 2026_04 (04-November-2026), fetched 2026-12-04T21:46:36Z. **Comparison not possible**: `data/raw/uniprot/uniprot_human_reviewed.tsv.gz` and its `.pin.json` are absent from the disk (data/raw/uniprot holds only the manganese cofactor table), so the held copy, the only one, was used |
| GO annotations | scratchpad/pores37a/raw/gene_ontology/goa_human.gaf.gz | db472faff1785878521693af62646546cea6af4a386609dd01c72c0554a46a30 | downloaded today with curl from https://current.geneontology.org/annotations/goa_human.gaf.gz (2026-12-06T17:05:44Z); 15,041,996 bytes; Last-Modified Thu, 28 May 2026 21:18:27 GMT; `!date-generated: 2026-05-21T08:10`. Same SHA-256 as docs/data_sources.md records (fetched 2026-10-07) |
| GO ontology | scratchpad/pores37a/raw/gene_ontology/go-basic.obo | b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc | downloaded today (17:05:47Z); 32,227,785 bytes; Last-Modified Sat, 08 Aug 2026 22:27:06 GMT; `data-version: releases/2026-07-26`. Same SHA-256 as docs/data_sources.md records |
| OmniPath signalling | data/raw/omnipath/omnipath_interactions.tsv | ce72177f5d9d9675e7e0c22cd61ffb742f4bc9466789f4c3a92707e5ab4cd54a | default of build_physiology_graph |
| CollecTRI | data/raw/omnipath/collectri_interactions.tsv | 17047c17abffd3733eb3f4528b352b9fba9a191f7aed6612862df04bcac60dc0 | default |
| OmniPath small molecule | data/raw/omnipath/small_molecule_protein.tsv | 02a9cc1223a6c1e5b67b343633d8b6b407207895e3c6f0fd26b5a6bb9888f9d5 | default |
| GTEx v10 median TPM | data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz | b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294 | default of the base and neuronal builds (brain-expressed catalysts) |
| HPA single-nuclei cluster types | data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip | b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf | default |
| Siletti cluster aggregate | data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom | 98e60952faecbdefd9d3461fef9930b1f158be2c8dc3dd0d8887243d213ae129 | default |
| Siletti CELLxGENE splatter | data/raw/siletti_cellxgene/supercluster_splatter.h5ad | 37d97ae58bb007a8baabe5e57be7c4e0917679f90f21fcc257e0aad35ca02fc0 | default |
| GEO GSE100472 (pineal) | data/raw/geo/GSE100472 | absent | **not on the disk**; the base builder's help says an absent path builds the classes without the pineal; its summary records `geo_pineal: null` |
| Manganese cofactor table | data/raw/uniprot/uniprot_human_manganese_cofactor.tsv.gz | 460c2facd24208d75ea37f47f6b48c2d94a78bb272be93cb545b4035ecb47444 | default of the manganese step |
| Committed tables read at 4fc91c9c | configs/curated_edge_sign_overrides.csv; configs/admitted_receptor_g_alpha_coupling.csv; configs/brenda_metabolite_enzyme_regulation.csv; configs/human_gem_corrections.csv; docs/curated_presynaptic_receptors.csv; docs/curated_oxidant_targets.csv; docs/curated_oxidant_sources.csv; docs/curated_dead_end_mechanisms.csv; docs/curated_alternative_members.csv | 555c900b...; ea98bf6c...; 9567fbaa...; c08c550e...; b18f67a0...; 1e463e26...; 66362577...; f4814556...; 9ff0cb38... (full values in logs/config_tables.sha256) | from the worktree at 4fc91c9c |

`data/raw` inside the worktree is a symlink to `/home/user/perturbation-symptom-modules/data/raw` (it did not exist
there). Nothing was written under `data/raw` (checked with `find -newermt "2026-12-06 17:03"`: no file), and the main
checkout and `land-1204` have clean `git status`.

## 3. Commands and timings

All from `pores37a/wt` (detached at `4fc91c9c`) with `PYTHONPATH=.`, Python 3.13.18, pandas 2.3.3, pyarrow 25.0.1.
`S` below is `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/pores37a`,
`H` is `/home/user/perturbation-symptom-modules/data/raw/_held_copies_2026-12-04`.

1. `git -C .../land-1204 worktree add --detach $S/wt 4fc91c9c`; `ln -s /home/user/perturbation-symptom-modules/data/raw $S/wt/data/raw`.
2. `python -m mechanistic_pathway_learning.graph.build_physiology_graph --output-dir $S/build/graph_full`:
   17:06:23Z to 17:07:00Z, exit 0 (log `logs/graph_full.log`). 33,971 nodes (12,878 reactions, 12,627 genes, 8,466
   metabolites), 245,211 edges. (For comparison only: the held `agent_ad1bb_graph_full_2026-12-04` has the same node
   counts and 245,229 edges, 18 more; not investigated, it is off the pore path.)
3. The rebuild's `gene_identifier_map` step between the base and manganese graphs was **not run**: it writes
   `data/processed/literature/gene_identifier_map.parquet`, which neither of the next two builds reads.
4. `python experiments/build_manganese_graph_variant.py --graph-dirs $S/build/graph_full`: 17:07:28Z to 17:07:29Z,
   exit 0. It writes the sibling `$S/build/graph_full_manganese` (nodes +9, edges +101; 95 proteins requiring Mn, 186
   accepting it among other metals). Log `logs/manganese.log`.
5. `python experiments/build_neuronal_graph_variant.py --base-graph-dir $S/build/graph_full_manganese --output-dir $S/build/graph_full_neuronal_pores --reactome-dir $H/reactome_v98 --chebi-obo $H/chebi/chebi_core.obo.gz --uniprot-table $H/agent_ad1bb_raw/uniprot/uniprot_human_reviewed.tsv.gz --go-annotations $S/raw/gene_ontology/goa_human.gaf.gz --go-ontology $S/raw/gene_ontology/go-basic.obo --membrane-potential pores_and_clamped_pools`:
   17:07:35Z to 17:07:48Z, **exit 0**. 36,884 nodes, 261,053 edges. It writes `neuronal_variant_summary.json`, not a
   `graph_summary.json` (the brief named the latter; the builder writes no such file). Log `logs/neuronal.log`: the
   ion charges line and three pandas FutureWarnings about concatenating empty or all-NA frames; no error.
6. Capture run, the same arguments with `--output-dir $S/build/graph_full_neuronal_pores_capture`, through
   `python $S/tools/capture_neuronal_build.py $S/build/capture.json <arguments>`: 17:08:29Z to 17:08:42Z, exit 0. This
   scratch script lives outside the repository, edits no file in it, and runs `experiments/build_neuronal_graph_variant.py`
   unchanged through `runpy` after wrapping four functions of `reactome_import` (`ions_moved_inward`,
   `conductance_edge_for_a_pore`, `pore_ion_flux_sign`, `import_reactome_layer`) so that each call is recorded and its
   value passed through unchanged; it is how each reaction's participants as written, the build-time catalyst genes and
   the GO pore-gene sets were read. **Its nodes.parquet, edges.parquet, relation_types.json and
   neuronal_variant_summary.json are equal to those of run 5** (pandas `equals`, byte comparison, dict comparison).
7. `python $S/tools/extract_pore_list.py $S/build/graph_full_neuronal_pores $S/build/capture.json $H/reactome_v98 $S`
   (log `logs/extract.log`): writes the five CSVs and `pore_counts.json`.

## 4. Errors and the pores_unsettled check

- **The neuronal build did not raise the `pores_unsettled` ValueError.** No pore was reversible, moved one ion both
  ways, or moved an ion without registered constants. `pores_unsettled.csv` therefore has a header and no rows.
- So **no scratch-only code change was made** (step 4 of the brief did not apply). The worktree's `git status` is clean.
- No command failed. Warnings: three pandas FutureWarnings (concat with empty or all-NA entries) in the neuronal build.
- Deviations from the rebuild, recorded: GEO GSE100472 absent (built without the pineal class); `data/raw/uniprot/uniprot_human_reviewed.tsv.gz` absent (held copy used, no comparison possible); gene identifier map step not run.

## 5. Counts (graph above, measured 6 December 2026)

- **Pore reactions** (reactions with a `driving_force` edge into `VM_c`): **56**.
- By source: Reactome 45, curated 8, Human-GEM 3.
- By class (equal to the summary's `conductance_edges`): single ion K+ 16, single ion Cl- 11, single ion Ca2+ 7,
  single ion Na+ 3; AMPA 4, nicotinic neuronal 3, 5-HT3 2, HCN 2, NALCN 2, kainate 2, NMDA 1, Nav 1, P2X 1, TRPM4/5 1.

| source | classes |
|---|---|
| Reactome (45) | K+ 15, Cl- 9, Ca2+ 4, Na+ 2, AMPA 4, nicotinic neuronal 3, 5-HT3 2, kainate 2, HCN 1, NALCN 1, NMDA 1, TRPM4/5 1 |
| curated (8) | Ca2+ 3 (CaV1, CaV3, ORAI), Na+ 1 (ENaC), HCN 1, NALCN 1, Nav 1, P2X 1 |
| Human-GEM (3) | Cl- 2, K+ 1 |

- Every Reactome pore comes from one export: 32 from R-HSA-112316 (Neuronal System), 13 from R-HSA-983712 (Ion
  channel transport); none is in two exports (counted from `pore_reactions.csv`, column `reactome_pathways`).
- **Total conductance weight into VM_c: 685.359 mV** (sum of the 56 edge weights); signed sum +182.713 mV; 29 edges
  of sign +1, 27 of sign -1. By source: Reactome 564.313, curated 102.698, Human-GEM 18.349 mV.
- Weight per class (each edge's weight x count = sum): K+ 14.3243 x 16 = 229.189; Na+ 24.5597 x 3 = 73.679;
  Cl- 2.0122 x 11 = 22.134; Ca2+ 0.0120 x 7 = 0.084; AMPA 18.9090 x 4 = 75.636; nicotinic 18.7961 x 3 = 56.388;
  NALCN 19.1936 x 2 = 38.387; 5-HT3 18.9544 x 2 = 37.909; kainate 18.9090 x 2 = 37.818; HCN 17.0561 x 2 = 34.112;
  Nav 22.7667; NMDA 19.0854; P2X 19.0854; TRPM4/5 19.0854 mV. Signs: +1 for every mixed class, Na+ and Ca2+; -1 for
  K+ and Cl-.
- **Pool edges into VM_c: 3**, sum of weights 2.296 mV (signed -0.504 mV): Na+ cytosolic pool `NEURON_MAM02519c` sign -1
  weight 1.3062 mV; K+ cytosolic `NEURON_MAM02200c` sign -1 weight 0.0938 mV; Cl- cytosolic `NEURON_MAM01442c` sign +1
  weight 0.8959 mV (evidence "pump-clamped pool sensitivity times the linearised parallel-conductance coefficient ...").
  The three extracellular pools have weight 0 and no edge. So `VM_c` receives 59 `driving_force` edges in all.
- `voltage_gates` edges from VM_c: 9, all onto pore reactions (Reactome 5, curated 4).
- Pores re-oriented by construction (c): 9 (listed in section 7). `human_gem_pore_edges_turned`: 0.
- The computed after-(c) direction of every moved ion of every pore agrees with the built graph's substrate_of /
  product_of edges on that ion's c and e nodes and with its changes_ion_pool edge where one exists: 0 mismatches.
- **Distinct catalyst genes over the 56 pore reactions: 260** in the built graph (225 carry GO:0005216 or a
  descendant), **259 at build time** (the set the pore test saw). The one difference is GABRD on RCT_975340: it joins the
  GABA-A entity `RCTE_975268` by a `member_of` edge with evidence "curated dead-end mechanism, decision 9.71 (PMID
  33834705; PMID 17591544; PMID 19674049)", which `add_curated_mechanisms` adds after the Reactome import.
- GO sets the build read (UniProt 2026_04 symbols): GO:0005216 438 genes; GO:0005272 (Na+) 49; GO:0005267 (K+) 122;
  GO:0005254 (Cl-) 73; GO:0005262 (Ca2+) 120.
- Summary lists: `excluded_by_the_ion_matched_test` (carriers_excluded) 21; `pores_without_a_conductance_edge`
  (pores_unclassified) 9; pores_unsettled 0.
- One reaction passed the pore test and has no edge because it is deleted: **MAR01527** (Human-GEM "Sodium Transport
  (Uniport)", replaced by the curated split `REPLACED_HUMAN_GEM_REACTIONS`); `conductance_edge_for_a_pore` was called for
  it (class HCN, from HCN1, the first of its sorted catalysts with a class) and `add_edge` refused it.

## 6. Beside decision 9.129's dry run (history, another graph)

Decision 9.129 records a dry run of 12 November 2026 on the neuronal variant from `graph_full_manganese` of 4 November
2026: 56 conductance edges, 685.2 mV, and 267 catalyst genes screened for those 56 reactions. This build, on a different
graph (above), gives 56 edges, 685.359 mV and 260 (graph) or 259 (build-time) distinct catalyst genes. The repository
holds no list of the 12 November reactions to compare row by row (searched docs/, configs/, experiments/ for it), so
whether the two 56s are the same reactions is not established here.

## 7. The 56 pore reactions

Ions: signed amount moved inward (extracellular to cytosol is +, cytosol to extracellular is -), "as written" in the
source and "after (c)", after construction (c) of decision 9.112 as corrected by 9.129 (iii). "Cl- (Reactome)" is
Reactome's chloride entity MAM02144, which shares the chloride pool. Sign and weight are the conductance edge's; gates is
the `voltage_gates` sign from VM_c. The full rows (participants as written, evidence strings, every catalyst gene, the
GO:0005216 subset, the moved ion's channel-term subset, the catalyst entities) are in `pore_reactions.csv`.

| # | reaction | source (pathway) | name | class | ions as written | after (c) | sign | weight mV | gates | catalysts (n) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | MAR06058 | Human-GEM | transport of chloride (cytosol to extracellular) | single ion (Cl-) | Cl- +1 | Cl- +1 | -1 | 2.0122 |  | 2 |
| 2 | MAR06534 | Human-GEM | transport of chloride (cytosol to extracellular) | single ion (Cl-) | Cl- +1 | Cl- +1 | -1 | 2.0122 |  | 4 |
| 3 | MAR05433 | Human-GEM | transport of K+ (cytosol to extracellular) | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 4 |
| 4 | RCT_9648983 | Reactome (R-HSA-112316) | HTR3A pentamer:5HT transports Na+,K+,Ca2+ | 5-HT3 | Ca2+ +1; K+ +1; Na+ +1 | Ca2+ +1; K+ -1; Na+ +1 | 1 | 18.9544 |  | 1 |
| 5 | RCT_975311 | Reactome (R-HSA-112316) | HTR3 pentamers:5HT transport Na+,K+,Ca2+ | 5-HT3 | Ca2+ +1; K+ +1; Na+ +1 | Ca2+ +1; K+ -1; Na+ +1 | 1 | 18.9544 |  | 5 |
| 6 | RCT_399711 | Reactome (R-HSA-112316) | Activation of Ca impermeable AMPA receptors | AMPA | Na+ +1 | Na+ +1 | 1 | 18.9090 |  | 4 |
| 7 | RCT_399712 | Reactome (R-HSA-112316) | Activation of Ca permeable AMPA receptors | AMPA | Ca2+ +1 | Ca2+ +1 | 1 | 18.9090 |  | 3 |
| 8 | RCT_420980 | Reactome (R-HSA-112316) | Activation of Ca permeable AMPA receptors | AMPA | Na+ +1 | Na+ +1 | 1 | 18.9090 |  | 3 |
| 9 | RCT_438037 | Reactome (R-HSA-112316) | Membrane depolarization upon activation of Ca impermeable AMPA receptors | AMPA | Na+ +1 | Na+ +1 | 1 | 18.9090 |  | 4 |
| 10 | RCT_1296043 | Reactome (R-HSA-112316) | Activation of HCN channels | HCN | K+ -1 | K+ -1 | 1 | 17.0561 | -1 | 4 |
| 11 | RCT_2730664 | Reactome (R-HSA-983712) | UNC79:UNC80:NALCN transports Na+ extracellular region to cytosol | NALCN | Na+ +1 | Na+ +1 | 1 | 19.1936 |  | 3 |
| 12 | RCT_432164 | Reactome (R-HSA-112316) | Ca2+ influx into the post-synaptic cell | NMDA | Ca2+ +1 | Ca2+ +1 | 1 | 19.0854 | 1 | 16 |
| 13 | RCT_3295580 | Reactome (R-HSA-983712) | TRPM4,5 transport extracellular Na+ to cytosol | TRPM4/5 | Na+ +1 | Na+ +1 | 1 | 19.0854 |  | 2 |
| 14 | RCT_451310 | Reactome (R-HSA-112316) | Activation of Edited Kainate receptors | kainate | Na+ +1 | Na+ +1 | 1 | 18.9090 |  | 2 |
| 15 | RCT_451311 | Reactome (R-HSA-112316) | Activation of Ca-permeable Kainate receptors | kainate | Ca2+ +1 | Ca2+ +1 | 1 | 18.9090 |  | 10 |
| 16 | RCT_622325 | Reactome (R-HSA-112316) | Activation of highly sodium permeable postsynaptic nicotinic acetylcholine receptors | nicotinic, neuronal | Na+ +1 | Na+ +1 | 1 | 18.7961 |  | 4 |
| 17 | RCT_622326 | Reactome (R-HSA-112316) | Activation of highly calcium permeable nicotinic acetylcholine receptors | nicotinic, neuronal | Ca2+ +1 | Ca2+ +1 | 1 | 18.7961 |  | 8 |
| 18 | RCT_629595 | Reactome (R-HSA-112316) | Activation of highly calcium permeable postsynaptic nicotinic acetylcholine receptors | nicotinic, neuronal | Ca2+ +1 | Ca2+ +1 | 1 | 18.7961 |  | 10 |
| 19 | RCT_210420 | Reactome (R-HSA-112316) | Ca2+ influx through voltage gated Ca2+ channels | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 | 1 | 11 |
| 20 | RCT_3295579 | Reactome (R-HSA-983712) | TRPs transport extracellular Ca2+ to cytosol | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 |  | 17 |
| 21 | RCT_9701055 | Reactome (R-HSA-983712) | TRPA1 tetramer transports Ca2+ from extracellular region to cytosol | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 |  | 1 |
| 22 | RCT_9701141 | Reactome (R-HSA-983712) | TRPV1 transports Ca2+ from extracellular region to cytosol | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 |  | 1 |
| 23 | RCT_2684901 | Reactome (R-HSA-983712) | ANOs transport cytosolic Cl- to extracellular region | single ion (Cl-) | Cl- (Reactome) -1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 10 |
| 24 | RCT_2744228 | Reactome (R-HSA-983712) | CLCN1/2/KA/KB transport cytosolic Cl- to extracellular region | single ion (Cl-) | Cl- (Reactome) -1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 5 |
| 25 | RCT_2744242 | Reactome (R-HSA-983712) | TTYH2/3 transport cytosolic Cl- to extracellular region | single ion (Cl-) | Cl- (Reactome) -1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 2 |
| 26 | RCT_2744349 | Reactome (R-HSA-983712) | TTYH1 transports cytosolic Cl- to extracellular region | single ion (Cl-) | Cl- (Reactome) -1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 1 |
| 27 | RCT_2744361 | Reactome (R-HSA-983712) | BESTs transport cytosolic Cl- to extracellular region | single ion (Cl-) | Cl- (Reactome) -1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 4 |
| 28 | RCT_9659568 | Reactome (R-HSA-983712) | ANO1 transports cytosolic Cl- to extracellular region | single ion (Cl-) | Cl- (Reactome) -1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 1 |
| 29 | RCT_975340 | Reactome (R-HSA-112316) | GABR heteropentamers:GABA transport Cl- from extracellular region to cytosol | single ion (Cl-) | Cl- (Reactome) +1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 14 |
| 30 | RCT_975389 | Reactome (R-HSA-112316) | GLRA:GLRB:Gly transports extracellular Cl- to cytosol | single ion (Cl-) | Cl- (Reactome) +1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 4 |
| 31 | RCT_975449 | Reactome (R-HSA-112316) | GABRR pentamers:GABA transports extracellular Cl- to cytosol | single ion (Cl-) | Cl- (Reactome) +1 | Cl- (Reactome) +1 | -1 | 2.0122 |  | 3 |
| 32 | RCT_1013020 | Reactome (R-HSA-112316) | Activation of GIRK/Kir3 Channels | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 29 |
| 33 | RCT_1296024 | Reactome (R-HSA-112316) | Activation of ATP sensitive Potassium channels in neuroendocrine cells | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 3 |
| 34 | RCT_1296035 | Reactome (R-HSA-112316) | Activation of Ca2+ activated Potassium channels with  Intermediate conductance | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 1 |
| 35 | RCT_1296037 | Reactome (R-HSA-112316) | Activation of Ca2+ activated Potassium channels with large conductance | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 | 1 | 5 |
| 36 | RCT_1296039 | Reactome (R-HSA-112316) | Activation of Ca2+ activated Potassium channels with small conductance | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 3 |
| 37 | RCT_1296045 | Reactome (R-HSA-112316) | Activation of Potassium transport channels | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 3 |
| 38 | RCT_1296046 | Reactome (R-HSA-112316) | KCNJs transport K+ from the extracellular region to cytosol | single ion (K+) | K+ +1 | K+ -1 | -1 | 14.3243 |  | 4 |
| 39 | RCT_1296127 | Reactome (R-HSA-112316) | Activation of voltage gated Potassium channels | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 | 1 | 43 |
| 40 | RCT_1296348 | Reactome (R-HSA-112316) | Activation of TWIK-related K+ channel (TREK) | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 3 |
| 41 | RCT_1299297 | Reactome (R-HSA-112316) | Activation of THIK | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 1 |
| 42 | RCT_1299304 | Reactome (R-HSA-112316) | Activation of tandem pore domain in a weak inwardly rectifying  K+ channels | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 3 |
| 43 | RCT_1299318 | Reactome (R-HSA-112316) | Activation of TASK | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 2 |
| 44 | RCT_1299338 | Reactome (R-HSA-112316) | Activation of TRESK | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 1 |
| 45 | RCT_1299359 | Reactome (R-HSA-112316) | Activation of TALK | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 2 |
| 46 | RCT_1369017 | Reactome (R-HSA-112316) | Activation of ATP sensitive Potassium channels in muscle cells | single ion (K+) | K+ -1 | K+ -1 | -1 | 14.3243 |  | 3 |
| 47 | RCT_2671885 | Reactome (R-HSA-983712) | ASIC trimers:H+ transport extracellular Na+ to cytosol | single ion (Na+) | Na+ +1 | Na+ +1 | 1 | 24.5597 |  | 4 |
| 48 | RCT_2672334 | Reactome (R-HSA-983712) | SCNN channels transport extracellular Na+ to cytosol | single ion (Na+) | Na+ +1 | Na+ +1 | 1 | 24.5597 |  | 4 |
| 49 | MAR_HCN_CURRENT | curated | mixed sodium and potassium current through HCN channels | HCN | K+ -1; Na+ +1 | K+ -1; Na+ +1 | 1 | 17.0561 | -1 | 4 |
| 50 | MAR_SODIUM_LEAK | curated | sodium leak into the cytosol | NALCN | Na+ +1 | Na+ +1 | 1 | 19.1936 |  | 2 |
| 51 | MAR_NAV_SODIUM | curated | sodium entry through voltage-gated sodium channels | Nav | Na+ +1 | Na+ +1 | 1 | 22.7667 | 1 | 9 |
| 52 | MAR_P2X_CATION_ENTRY | curated | cation entry through ATP-gated P2X receptors | P2X | Na+ +1 | Na+ +1 | 1 | 19.0854 |  | 7 |
| 53 | MAR_CAV1_CALCIUM | curated | calcium entry through L-type voltage-gated calcium channels (CaV1) | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 | 1 | 4 |
| 54 | MAR_CAV3_CALCIUM | curated | calcium entry through T-type voltage-gated calcium channels (CaV3) | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 | 1 | 3 |
| 55 | MAR_ORAI_CALCIUM | curated | store-operated calcium entry through ORAI channels | single ion (Ca2+) | Ca2+ +1 | Ca2+ +1 | 1 | 0.0120 |  | 3 |
| 56 | MAR_ENAC_SODIUM | curated | sodium entry through epithelial sodium channels | single ion (Na+) | Na+ +1 | Na+ +1 | 1 | 24.5597 |  | 4 |

## 8. The summary's lists, verbatim

### Pores re-oriented to the flux at rest (9)

- RCT_1296046 (KCNJs transport K+ from the extracellular region to cytosol): K+ written inward, moves outward at rest
- RCT_2684901 (ANOs transport cytosolic Cl- to extracellular region): Cl- written outward, moves inward at rest
- RCT_2744228 (CLCN1/2/KA/KB transport cytosolic Cl- to extracellular region): Cl- written outward, moves inward at rest
- RCT_2744242 (TTYH2/3 transport cytosolic Cl- to extracellular region): Cl- written outward, moves inward at rest
- RCT_2744349 (TTYH1 transports cytosolic Cl- to extracellular region): Cl- written outward, moves inward at rest
- RCT_2744361 (BESTs transport cytosolic Cl- to extracellular region): Cl- written outward, moves inward at rest
- RCT_9648983 (HTR3A pentamer:5HT transports Na+,K+,Ca2+): K+ written inward, moves outward at rest
- RCT_9659568 (ANO1 transports cytosolic Cl- to extracellular region): Cl- written outward, moves inward at rest
- RCT_975311 (HTR3 pentamers:5HT transport Na+,K+,Ca2+): K+ written inward, moves outward at rest

### Excluded by the ion-matched test, carriers_excluded (21; pore_carriers_excluded.csv)

Each also lists every build-time catalyst gene and those with the moved ion's channel term (none, in every row).

- MAR04910 (transport of Na+ and Pi (cytosol to extracellular)): moves Na+, catalysed by SLC17A3
- MAR05305 (transport of alanine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05328 (transport of aspartate (cytosol to extracellular)): moves Na+, catalysed by SLC1A1
- MAR05330 (transport of glutamate (cytosol to extracellular)): moves Na+, catalysed by SLC1A1, SLC1A7
- MAR05604 (transport of alanine and serine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05609 (transport of alanine and cysteine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05614 (transport of alanine and threonine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05633 (transport of alanine and serine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05639 (transport of cysteine and serine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05644 (transport of serine and threonine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05708 (transport of alanine and cysteine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05709 (transport of cysteine and glutamine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05710 (transport of cysteine and serine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05717 (transport of asparagine and cysteine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05719 (transport of cysteine and threonine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05783 (transport of alanine and threonine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05785 (transport of serine and threonine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR05790 (transport of cysteine and threonine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR06377 (transport of cysteine (cytosol to extracellular)): moves Na+, catalysed by SLC1A4
- MAR07753 (Transport of Hydroxy-Proline): moves Na+, catalysed by SLC1A4
- RCT_2872463 (SLC9C1 exchanges Na+ for H+): moves Na+, catalysed by SLC9C1

### Pores without a conductance edge, pores_unclassified (9; pores_unclassified.csv)

- MAR01529 (Na+/Ca2+-NH4+ Antiport): moves ['Ca2+', 'Na+'] (as written: Ca2+ +1; Na+ -4; catalysts SLC24A1, SLC24A2; GO:0005216 among them: SLC24A1, SLC24A2)
- MAR04932 (transport of glutamate (cytosol to extracellular)): moves ['K+', 'Na+'] (as written: K+ -1; Na+ +3; catalysts SLC1A1, SLC1A2, SLC1A3, SLC1A6, SLC1A7; GO:0005216 among them: SLC1A1, SLC1A7)
- MAR05447 (transport of aspartate (cytosol to extracellular)): moves ['K+', 'Na+'] (as written: K+ -1; Na+ +3; catalysts SLC1A1, SLC1A2, SLC1A3, SLC1A6, SLC1A7; GO:0005216 among them: SLC1A1, SLC1A7)
- MAR07631 (transport of Ca2+ and K+ (cytosol to extracellular)): moves ['Ca2+', 'K+', 'Na+'] (as written: Ca2+ -1; K+ -1; Na+ +4; catalysts SLC24A1, SLC24A2, SLC24A3, SLC24A4, SLC24A5; GO:0005216 among them: SLC24A1, SLC24A2, SLC24A3, SLC24A4, SLC24A5)
- MAR07632 (transport of Ca2+ and Na+ (cytosol to extracellular)): moves ['Ca2+', 'Na+'] (as written: Ca2+ -1; Na+ +4; catalysts SLC24A1, SLC24A2; GO:0005216 among them: SLC24A1, SLC24A2)
- MAR07639 (transport of D-aspartate (cytosol to extracellular)): moves ['K+', 'Na+'] (as written: K+ -1; Na+ +3; catalysts SLC1A1, SLC1A2, SLC1A3, SLC1A6, SLC1A7; GO:0005216 among them: SLC1A1, SLC1A7)
- RCT_210404 (SLC1A1-3,6,7 exchange L-Glu, H+ and 3Na+ for K+): moves ['K+', 'Na+'] (as written: K+ -1; Na+ +3; catalysts SLC1A1, SLC1A2, SLC1A3, SLC1A6, SLC1A7; GO:0005216 among them: SLC1A1, SLC1A7)
- RCT_444008 (SLC6A4 co-transports 5HT, Cl-, Na+ from extracellular region to cytosol): moves ['Cl- (Reactome)', 'Na+'] (as written: Cl- (Reactome) +1; Na+ +1; catalysts SLC6A4; GO:0005216 among them: SLC6A4)
- RCT_936897 (ATP1A:ATP1B:FXYD exchanges 3Na+ for 2K+): moves ['K+', 'Na+'] (as written: K+ +2; Na+ -3; catalysts ATP1A1, ATP1A2, ATP1A3, ATP1A4, ATP1B1, ATP1B2, ATP1B3, FXYD1, FXYD2, FXYD3, FXYD4, FXYD6, FXYD7; GO:0005216 among them: FXYD1, FXYD3)

### pores_unsettled (0; pores_unsettled.csv, header only)

The build did not raise; no reaction was named.

## 9. Catalyst genes (pore_catalyst_genes.csv)

260 distinct genes catalyse the 56 pore reactions in the built graph (through `catalyzed_by` edges from a gene, or from a
Reactome entity whose `member_of` genes are listed). Per gene the file gives the pore reactions it catalyses, its GO flags
(GO:0005216 and the four ion channel terms, descendants included, from the GAF and ontology above with UniProt 2026_04
symbols), `mixed_pore_class_of_gene`, and the gene node's `brain_median_tpm_max` and `brain_expressed` (empty where the
gene node was added by the Reactome or curated layer and carries no expression attribute: 53 genes). 225 of the 260
carry GO:0005216. The per-reaction subsets (GO:0005216, and the channel term of each ion the reaction moves) are columns
of `pore_reactions.csv`. A few facts recorded without reading them for anything: MAR06058 and MAR06534 are named
"transport of chloride (cytosol to extracellular)" and are written in Human-GEM's SBML with Cl- consumed in e and
produced in c (column `ion_participants_as_written`); RCT_1296043 "Activation of HCN channels" moves K+ alone as written
and takes the HCN class; RCT_9648983 (HTR3A) has HTR3A as its only catalyst gene, and none of its catalysts carries the
channel term of any of the three ions it moves (it passes as a named mixed class, which is tested on GO:0005216 alone).

## 10. Scratch-only change

None to the repository's code: the build did not raise, so the collect-instead-of-raise change of the brief's step 4 was
not needed. The two scratch scripts are outside the repository: `tools/capture_neuronal_build.py` (records, changes no
value; its outputs equal the official build's) and `tools/extract_pore_list.py` (reads the build and writes the CSVs).

## 11. Files written

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/pores37a/`:

| file | SHA-256 | rows |
|---|---|---|
| pore_reactions.csv | 0177f98733399a95f4ac3d3bc52890b86dde5142b0311140295c3810f612b01e | 56 |
| pore_catalyst_genes.csv | d0ca2ecedf39c944634f1939f561da360e7bd6aaa7f2523ba13a87052c814b16 | 260 |
| pore_carriers_excluded.csv | 4f7779b788dadf24c0bc7488734eaa7fd5587a02a8a04b90a0c3806dd29bd55e | 21 |
| pores_unclassified.csv | a2297115ba62c7984f2e24166af7bfb30d533448443bea311eddfadba8b074fc | 9 |
| pores_unsettled.csv | c4722434fb28290e2e8e76a5ba8d95c70584d0d65f7b3600e68261f89407ce99 | 0 (header only) |
| pore_counts.json | 2f63f52a6f25feef06eb8a54313af3ad2d70c8464468d0ad5b8a2b067590e9d6 | counts of section 5 |
| build/graph_full_neuronal_pores/nodes.parquet | 2726bf244f3c2d4af4621c095bf7ccd8b2cf3bcbe907f0b556c85dbed5c045f2 | 36,884 |
| build/graph_full_neuronal_pores/edges.parquet | e96b0173c01f360c4f9f894efbbda6be27e4e48d1354851e9825e07a4d2093cc | 261,053 |
| build/graph_full_neuronal_pores/neuronal_variant_summary.json | 91324c7d89a0afccae336cc1c12d2dfce9e9f5e31a1e1125c6fcc64447b0dde1 | |
| build/graph_full_neuronal_pores/relation_types.json | f4946674ae22e0e44ea1667dbb40c399d121c15910acec1c6f43b3015e34889f | |
| build/capture.json | ec57cf8ea6f6075fcd659068e41196ffb8f425fcafc2c8be80ba6cf1a45e4372 | |
| tools/capture_neuronal_build.py | 6d9bb13efa5efd46edddc623c446fbaf8a9be594360aac8fab0cd6e65d18ed60 | |
| tools/extract_pore_list.py | 8bfbcec8339e7a6e99fb6026d3921ada4bedb82d8e1281892bed6556d02941ea | |

Also: `build/graph_full`, `build/graph_full_manganese`, `build/graph_full_neuronal_pores_capture`, `raw/gene_ontology/`
(the two GO files with their response headers), `logs/` (each command's log, start and end times, the config-table and
splatter hashes), `sha256sums_check.txt`, `report_tables.md` (the table of section 7). The worktree `wt/` (detached at
4fc91c9c, with the data/raw symlink) is left in place; nothing was committed or pushed.
