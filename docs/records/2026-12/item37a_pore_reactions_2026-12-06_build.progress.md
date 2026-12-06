# Progress log: pore reactions of amendment item 37a (engineering pass, 6 December 2026)

Report: build_report.md (same directory). Appended after every command that produced a finding.

## 17:03 UTC  step 0: start
- Scratch dir created: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/pores37a
- land-1204 worktree HEAD b7dd161e; commit 4fc91c9c exists ("Regenerate pages after decision 9.112's record move").
- Next: verify SHA256SUMS of held copies.

## 17:05 UTC  step 1: held-copy checksums
- Ran `sha256sum -c SHA256SUMS` in data/raw/_held_copies_2026-12-04: all 43 listed files OK (exit 0). Output: sha256sums_check.txt.
- Every file in the held dir is listed except README.txt and SHA256SUMS themselves.
- reactome_v98/pathways.json: release "98", 15 pathways; each SBML matches pathways.json sha256, its .pin.json sha256, and byte count; fetched 2026-12-04T21:04:13Z..21:04:24Z from https://reactome.org/ContentService/exporter/sbml/<id>.xml.
- Next: read the code (reactome_import.py pore test, build scripts, rebuild_data_layer.sh) and make the worktree.

## 17:04 UTC  step 2: worktree and code read
- `git worktree add --detach .../pores37a/wt 4fc91c9c` done; HEAD 4fc91c9c. data/raw did not exist in it; made symlink wt/data/raw -> /home/user/perturbation-symptom-modules/data/raw.
- Code read (at 4fc91c9c): rebuild_data_layer.sh lines ~108-125 (graph_full -> gene_identifier_map -> graph_full_manganese -> graph_full_neuronal with computed_from_the_pools; this pass uses pores_and_clamped_pools instead, per brief).
- build_manganese_graph_variant.py writes sibling <graph-dir>_manganese (nodes, edges, relation_types, manganese_extension_summary.json); no graph_summary.json.
- build_neuronal_graph_variant.py writes nodes/edges/relation_types + neuronal_variant_summary.json (NOT graph_summary.json). Summary keys: conductance_edges, pores_without_a_conductance_edge (= pores_unclassified), excluded_by_the_ion_matched_test (= carriers_excluded), pores_reoriented_to_the_flux_at_rest. pores_unsettled is not in the summary: it raises ValueError after the loop.
- Pore test (reactome_import.py, lines ~808-848 in this checkout): moved ions & catalyst_genes ∩ pore_genes(GO:0005216); mixed class via mixed_pore_class_of_gene over sorted catalyst genes; else single ion in (Na+,K+,Cl-,Ca2+) with catalyst in that ion's channel-term set.
- Reactome catalysts are RCTE_ entities; genes reach them by member_of. Catalyst genes for listing = members of catalyst entities (Reactome) or GENE: catalyzed_by sources (Human-GEM, curated).
- Next: inputs (Human-GEM version, UniProt compare, GO download).

## 17:05 UTC  step 3: inputs
- Human-GEM data/raw/Human-GEM/model/Human-GEM.yml: version 2.0.1, date 2026-03-26 (the v2.0.1 tag pinned by scripts/fetch_raw_sources.sh; that script pins the tag, not SHA-256s). SHA-256s: xml 6ce49b62..., yml 3b944902..., genes.tsv 7b37ce03..., metabolites.tsv c31439f9..., reactions.tsv e47947c5... (full in report). The held Human-GEM_worktree_copy is 2.1.1 and is NOT used.
- UniProt: data/raw/uniprot/uniprot_human_reviewed.tsv.gz is ABSENT (and its .pin.json too); data/raw/uniprot holds only uniprot_human_manganese_cofactor.tsv.gz. So no comparison possible; the held copy agent_ad1bb_raw/uniprot/uniprot_human_reviewed.tsv.gz (sha 2e424af8..., UniProt 2026_04 of 04-November-2026, fetched 2026-12-04T21:46:36Z) is used.
- Missing under data/raw: geo/GSE100472 (owner-supplied pineal source; builder's help says an absent path builds classes without pineal), chebi/, reactome/current, gene_ontology/. Present: omnipath x3, gtex v10 gct, hpa single-nuclei zip, siletti aggregate + splatter, uniprot manganese cofactor.
- Next: download GO files.

## 17:06 UTC  step 3b: GO downloaded, other inputs hashed; base build launched
- GO: curl of current.geneontology.org 2026-12-06T17:05:44Z..17:05:47Z into raw/gene_ontology/. goa_human.gaf.gz sha256 db472faf...a46a30 (15,041,996 bytes, Last-Modified Thu, 28 May 2026 21:18:27 GMT, !date-generated: 2026-05-21T08:10); go-basic.obo sha256 b08d45b2...a3bcc (32,227,785 bytes, Last-Modified Sat, 08 Aug 2026 22:27:06 GMT, data-version: releases/2026-07-26). Both hashes EQUAL those docs/data_sources.md line 65 records (fetched 2026-10-07). Headers saved beside the files.
- ChEBI held chebi_core.obo.gz: data-version chebi/258, date 04:12:2026 12:27.
- Hashes of omnipath x3, gtex, hpa zip, manganese cofactor table, siletti aggregate recorded (report section 2).
- Launched: python -m mechanistic_pathway_learning.graph.build_physiology_graph --output-dir build/graph_full (log logs/graph_full.log).
- Next: wait for base build; meanwhile hash splatter h5ad and config tables.

## 17:07 UTC  step 4: base graph built
- build_physiology_graph ran 2026-12-06T17:06:23Z..17:07:00Z, exit 0. Output build/graph_full (nodes 33,971: 12,878 reactions, 12,627 genes, 8,466 metabolites; edges 245,211). Log logs/graph_full.log.
- geo_pineal: null (data/raw/geo/GSE100472 absent; built without the pineal class, as the builder's help allows). Cell classes read: 25.
- For comparison only: held agent_ad1bb graph_full of 4 Dec 2026 has the same node counts and 245,229 edges (18 more). Not investigated (not on the pore path).
- Config table hashes in logs/config_tables.sha256.
- Next: manganese variant.

## 17:07 UTC  step 5: manganese variant built
- build_manganese_graph_variant.py --graph-dirs build/graph_full: 17:07:28Z..17:07:29Z, exit 0; wrote sibling build/graph_full_manganese (nodes +9, edges +101; 95 proteins requiring Mn, 186 accepting). Log logs/manganese.log.
- Next: neuronal variant with --membrane-potential pores_and_clamped_pools.

## 17:08 UTC  step 6: neuronal pores build done, NO pores_unsettled raise
- build_neuronal_graph_variant.py ... --membrane-potential pores_and_clamped_pools: 17:07:35Z..17:07:48Z, exit 0. Output build/graph_full_neuronal_pores (nodes.parquet, edges.parquet, relation_types.json, neuronal_variant_summary.json). Log logs/neuronal.log (only pandas FutureWarnings on concat).
- Summary: conductance_edges by class = 5-HT3 2, AMPA 4, Ca2+ 7, Cl- 11, HCN 2, K+ 16, NALCN 2, NMDA 1, Na+ 3, Nav 1, P2X 1, TRPM4/5 1, kainate 2, nicotinic neuronal 3 -> 56 in all.
- pores_without_a_conductance_edge (pores_unclassified): 9. excluded_by_the_ion_matched_test (carriers_excluded): 21. pores_reoriented_to_the_flux_at_rest: 9. human_gem_pore_edges_turned 0. reactome_reactions 919, species 1930, curated 23.
- No ValueError, so step 4 of the brief (scratch-only collect-instead-of-raise change) is NOT needed and was not made.
- Next: capture run (scratch wrapper outside the repo, monkeypatching nothing that changes behaviour, only recording) to get each reaction's participants as written; verify its outputs equal the official build's; then write the CSVs.

## 17:09 UTC  step 7: capture run verified
- tools/capture_neuronal_build.py (scratch, outside the repo) ran the unchanged builder via runpy with recording wrappers: 17:08:29Z..17:08:42Z, exit 0. Output build/graph_full_neuronal_pores_capture + build/capture.json.
- nodes.parquet (36,884 x 21), edges.parquet (261,053 x 7), relation_types.json and neuronal_variant_summary.json all EQUAL the official build's. So the capture is of the same build.
- capture: 1,306 reaction records; conductance_edge_for_a_pore called 57 times, 56 edges made: the 57th is MAR01527 (Human-GEM "Sodium Transport (Uniport)"), classified HCN (first sorted catalyst with a class is HCN1) but deleted as replaced by the curated split, so add_edge returned False. Flux signs recorded for 56.
- pore gene sets: GO:0005216 438 genes; Na+ 49, K+ 122, Cl- 73, Ca2+ 120.
- Edges into VM_c: 59 driving_force = 56 from reactions + 3 pool edges (NEURON_MAM01442c, NEURON_MAM02200c, NEURON_MAM02519c). VM_c sends 9 voltage_gates edges.
- Next: write extraction script and CSVs.

## 17:12 UTC  step 8: extraction run
- tools/extract_pore_list.py on build/graph_full_neuronal_pores + build/capture.json + reactome_v98 -> pore_reactions.csv, pore_catalyst_genes.csv, pore_carriers_excluded.csv, pores_unclassified.csv, pores_unsettled.csv (header only), pore_counts.json. Log logs/extract.log.
- 56 pore reactions: Human-GEM 3, Reactome 45, curated 8. Class counts equal the summary's conductance_edges.
- Distinct catalyst genes 260 (225 of them GO:0005216). Conductance weight sum 685.359 mV (signed sum +182.713 mV; 29 positive, 27 negative edges).
- Pool edges into VM_c: 3 (Na+ c -1 x 1.306 mV; K+ c -1 x 0.0938 mV; Cl- c +1 x 0.896 mV), sum 2.296 mV.
- Orientation cross-check (computed after-(c) direction vs graph participant edges and changes_ion_pool edges): 0 mismatches.
- 1 reaction whose graph catalyst genes differ from the build-time set: inspect next.

## 17:14 UTC  step 9: checks
- RCT_975340's graph catalyst list has GABRD, which the build-time pore test did not see: GABRD joins RCTE_975268 by a member_of edge with evidence "curated dead-end mechanism, decision 9.71 (...)", added by add_curated_mechanisms AFTER import_reactome_layer. Graph-derived distinct catalyst genes 260; build-time distinct 259.
- pore_catalyst_genes.csv: 225 of 260 carry GO:0005216; brain_expressed True 177, False 30, NaN 53 (NaN = gene node without expression attributes).
- Siletti splatter sha256 37d97ae5... recorded. Output hashes recorded (report section 9).
- Nothing written under data/raw since 17:03 UTC (find -newermt); main checkout and land-1204 have clean git status; wt git status clean.
- Next: write the report.
- 17:16 UTC: report sections 1-4 written (inputs, commands, errors). Next: counts, the table, the summary lists.
- 17:18 UTC: report sections 5-7 written; corrected a pathway count I had typed before counting (now 32 R-HSA-112316, 13 R-HSA-983712, from the CSV). Next: sections 8-10 (summary lists, catalyst genes, files).
- 17:20 UTC: report sections 8-11 written; carriers_excluded rows all have no catalyst with the moved ion's term (checked in CSV: 21 x '(none)'; 20 Human-GEM, 1 Reactome). Report complete.
