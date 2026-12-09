# Progress log: gate recount, 7 December 2026

Engineering measurement, read-only on the repository. Checkout /home/user/perturbation-symptom-modules/.claude/worktrees/land-1204 (origin/main expected cbdc395a). Model: Opus 5.5 (engineering; no source reading or interpretation for a decision).

## Step 0 (start)
- Created this log. Next: locate the pinned HPA regional file and its pin in scripts/fetch_raw_sources.sh on origin/main.

## Step 1: inputs located and hashed
- Pin read from `git show origin/main:scripts/fetch_raw_sources.sh` line 169: address https://www.proteinatlas.org/download/tsv/rna_brain_region_hpa.tsv.zip, SHA-256 a6cd5e1423085c56f673ee4771f5dbca9a0ef4ecb257d7efa3f06b7887b4340d; destination data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip.
- On disk: /home/user/perturbation-symptom-modules/data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip, 2,096,025 bytes, mtime 23 Nov 15:42, sha256 a6cd5e1423085c56f673ee4771f5dbca9a0ef4ecb257d7efa3f06b7887b4340d = pin. No other copy under the repo or worktrees (find). A scratch copy exists at questions1207/D_pages/region_zip/a6cd5e1423085c56.txt (same size); not used.
- GTEx: fetch_raw_sources.sh line 155 fetches it WITHOUT a hash pin (comment line 154 records only 8,846,936 bytes, from docs/alternative_sources.md row gtex). On disk: /home/user/perturbation-symptom-modules/data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz, 8,846,936 bytes (= recorded), sha256 b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294, which equals the hash recorded in docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md line 39 on origin/main.
- Next: read the HPA regional table for the seven genes.

## Step 2: HPA regional maxima (pinned a6cd5e14 file, member rna_brain_region_hpa.tsv dated 2026-11-10, 10,888,262 bytes)
- Columns: Gene, Gene name, Brain region, TPM, pTPM, nTPM. 11 regions x 20,162 genes (amygdala, basal ganglia, cerebellum, cerebral cortex, hippocampal formation, hypothalamus, medulla oblongata, midbrain, pons, spinal cord, thalamus). Values to one decimal.
- Rows saved: scratchpad/gate_recount_tools/hpa_rows.tsv; script scratchpad/gate_recount_tools/hpa_max.py (python -I).
- Maxima (TPM / pTPM / nTPM, region):
  - TRPA1 ENSG00000104321: 2.2 hippocampal formation / 3.2 hippocampal formation / 2.5 hippocampal formation
  - GABRR2 ENSG00000111886: 1.8 cerebellum / 3.0 cerebellum / 2.1 cerebellum = cerebral cortex (tie)
  - KCNK18 ENSG00000186795: 1.2 hypothalamus / 1.7 hypothalamus / 1.6 hypothalamus
  - KCNK17 ENSG00000124780: 1.2 midbrain / 1.7 midbrain / 1.3 thalamus
  - GABRR1 ENSG00000146276: 0.6 cerebellum / 1.0 cerebellum / 0.8 cerebellum  <-- pTPM reaches exactly 1.0
  - GABRR3 ENSG00000183185: 0.5 / 0.9 / 0.6, all cerebellum
  - KCNK16 ENSG00000095981: 0.3 medulla oblongata / 0.5 medulla oblongata / 0.3 medulla oblongata = midbrain = thalamus
- Spinal cord is never the maximum, so excluding it changes nothing.
- The four drafted values all match. New point: GABRR1 pTPM 1.0 in cerebellum (matters if the gate is >= 1 under pTPM and GABRR1 is a catalyst).
- Next: Reactome v98 held SBML exports, catalysts of the four reactions.

## Step 3a: Reactome v98 held exports
- /home/user/perturbation-symptom-modules/data/raw/_held_copies_2026-12-04/reactome_v98/: all 15 .sbml files match both ../SHA256SUMS and their .pin.json sha256 (fetched 2026-12-04T21:04Z from reactome.org/ContentService/exporter/sbml/).
- R-HSA-975449, 1299338, 1299359 are in R-HSA-112316.sbml (sha256 9f6c17cf2724e5ff6efdefd7853eee935e1bdf66e031350bf098274fe043b66e); R-HSA-9701055 in R-HSA-983712.sbml (sha256 94bfb70b0de714428207e1a583dbc6fd8b325cdba2502427b9e64371cdd8a2f3).
- Catalysts (SBO:0000013 modifiers):
  - 975449 "GABRR pentamers:GABA transports extracellular Cl- to cytosol": species_975448 "GABRR pentamers:GABA [plasma membrane]", Complex (5xP28476, CHEBI:59888, 5xA8MPY1, 5xP24046); hasPart P28476, A8MPY1, P24046.
  - 1299338 "Activation of TRESK": species_1299256 "TRESK homodimer", Complex (2xQ7Z418).
  - 1299359 "Activation of TALK": species_1299271 "TALK 1and 2", DefinedSet, hasPart Q96T55, Q96T54.
  - 9701055 "TRPA1 tetramer transports Ca2+ ...": species_9701182 "TRPA1 tetramer", Complex (4xO75762). Also a positive regulator (SBO:0000459, not a catalyst): species_5357794 RIPK1:RIPK3:MLKL oligomer (Q13546, Q9Y572, Q8NB16).
- Next: map UniProt accessions to gene symbols from a file on disk (HGNC / UniProt), not from memory.

## Step 3b: UniProt -> gene via HGNC on disk
- /home/user/perturbation-symptom-modules/data/raw/hgnc/hgnc_complete_set.txt (sha256 2b4224ea..dc03 = its pin.json; HGNC monthly 2026-10-02), column uniprot_ids:
  P28476 GABRR2 ENSG00000111886; A8MPY1 GABRR3 ENSG00000183185; P24046 GABRR1 ENSG00000146276; Q7Z418 KCNK18 ENSG00000186795; Q96T55 KCNK16 ENSG00000095981; Q96T54 KCNK17 ENSG00000124780; O75762 TRPA1 ENSG00000104321; regulator only: Q13546 RIPK1, Q9Y572 RIPK3, Q8NB16 MLKL. All Approved. Ensembl ids equal those in the HPA rows.
- So catalyst gene members: 975449 {GABRR1, GABRR2, GABRR3}; 1299338 {KCNK18}; 1299359 {KCNK16, KCNK17}; 9701055 {TRPA1}.
- Next: read docs/records/2026-12/item37a_pore_reactions_2026-12-06.md section 4 point 1 on origin/main.

## Step 3c: comparison with the 6 December record (origin/main cbdc395a)
- docs/records/2026-12/item37a_pore_reactions_2026-12-06.md section 4 point 1: four Reactome pores with no catalyst at >= 1 TPM in a GTEx brain tissue: RCT_9701055 (TRPA1 0.069), RCT_975449 (GABRR1 0.084, GABRR2 0.563, GABRR3 0), RCT_1299338 (KCNK18 0.188), RCT_1299359 (KCNK16 0.032, KCNK17 0.538); "With the gate applied to every source the list would hold 52."
- The record's .csv lists the same catalyst genes and entities (RCTE_975448, RCTE_1299256, RCTE_1299271, RCTE_9701182) as my SBML reading: agreement.
- Note: TRPA1 also catalyses RCT_3295579 (TRPs transport extracellular Ca2+, 17 genes), which has other catalysts and is not among the four.
- Next: GTEx v10 brain maxima for the seven genes.

## Step 4: GTEx v10 brain maxima (file sha256 b951fd32..8294, 8,846,936 bytes; 13 Brain_* columns incl. Spinal_cord_cervical_c-1)
- Script scratchpad/gate_recount_tools/gtex_max.py, output scratchpad/gate_recount_tools/gtex_out.txt. Matched by unversioned Ensembl id.
- Max over the 13 Brain_ columns (TPM, file precision): TRPA1 0.069235 (Cortex); GABRR1 0.0843585 (Cerebellum); GABRR2 0.562788 (Cerebellum); GABRR3 0 (all); KCNK18 0.188421 (Nucleus accumbens); KCNK16 0.031613 (Spinal cord c-1; 0.016398 without spinal cord); KCNK17 0.538113 (Putamen). No tissue >= 1 for any of the seven. Agrees with the record's section 4 point 1 to its rounding.
- Next: item37b-ready branch, experiments/build_neuronal_graph_variant.py around line 500, and the GTEx brain-tissue definition in the code.

## Step 5a: item37b-ready (9aa2b720) code read
- experiments/build_neuronal_graph_variant.py l.495-500: load_expression_tables(arguments.brain_expression, arguments.hpa_brain_region, arguments.hpa_brain_region_column, ...); `brain_expressed_genes = brain_expressed_symbols(expression_tables, arguments.minimum_brain_tpm)`. CLI default --hpa-brain-region-column = HPA_BRAIN_REGION_THRESHOLD_COLUMN (l.415), --minimum-brain-tpm = BRAIN_EXPRESSION_MINIMUM_TPM (l.418).
- mechanistic_pathway_learning/graph/build_physiology_graph.py (item37b-ready) l.518 GTEX_BRAIN_TISSUE_PREFIX="Brain_", l.522 BRAIN_EXPRESSION_MINIMUM_TPM=1.0, l.538 HPA_BRAIN_REGION_VALUE_COLUMNS=("TPM","pTPM","nTPM"), l.539 HPA_BRAIN_REGION_THRESHOLD_COLUMN="TPM"; l.776-784 brain_expressed_symbols: GTEx brain_median_tpm_max >= min OR hpa_brain_region_max >= min (>=, inclusive). Docstring: "The neuronal variant's gate on Human-GEM reactions (graph/reactome_import.py, brain_expressed_genes) reads it."
- KEY: mechanistic_pathway_learning/graph/reactome_import.py (item37b-ready): Reactome records l.579 and curated records l.621 are added with NO expression test; only Human-GEM at l.656-658 `if reaction_id in letter_of_node and genes & brain_expressed_genes:`. Same structure on origin/main (l.682). So on item37b-ready the region rule reaches only Human-GEM reactions; the four Reactome pores are not gated under any column. The task's premise ("the catalyst gate for Reactome/curated pores reads the region rule") does not hold on this branch.
- Possible stale comment: reactome_import.py l.43-44 on item37b-ready: "A Human-GEM reaction counts only when a catalysing gene is expressed in brain (GTEx)" (37b reads GTEx or HPA).
- Next: check how load_expression_tables / annotate reads the HPA column (max over regions? spinal cord included?), diff origin/main..item37b-ready for reactome_import.py, and look for any downstream removal by brain expression.

## Step 5b: readers on item37b-ready
- 567c1ff (merge-base with origin/main, an ancestor of main) .. item37b-ready changes build_neuronal_graph_variant.py and build_physiology_graph.py only; reactome_import.py is unchanged by the 37b branch. The gate structure (Human-GEM only) is identical on origin/main (l.682) and item37b-ready (l.657).
- load_brain_expression (l.543-565): max over every GTEx column starting "Brain_" (13, spinal cord included). load_hpa_brain_region_expression (l.568-595): per Ensembl id, max of value_column over all regions in the file (11, spinal cord included). brain_expressed_symbols uses >= minimum_tpm (inclusive) on both.
- Next: run item37b-ready's own brain_expressed_symbols on the pinned files for TPM, pTPM, nTPM (code from `git archive item37b-ready` into scratch; no change to the repo).

## Step 5c: item37b-ready's own brain_expressed_symbols run on the pinned files
- Code: `git archive item37b-ready mechanistic_pathway_learning` into scratchpad/gate_recount_tools/code37b; script scratchpad/gate_recount_tools/run_gate.py; output scratchpad/gate_recount_tools/run_gate_out.txt.
- GTEx only (pre-37b set, 20,706 symbols): none of the seven genes.
- TPM (default; set 23,539): GABRR2, KCNK17, KCNK18, TRPA1. pTPM (23,943): GABRR1, GABRR2, KCNK17, KCNK18, TRPA1 (GABRR1 at exactly 1.0, admitted by >=). nTPM (23,703): GABRR2, KCNK17, KCNK18, TRPA1.
- Each of the four reactions has at least one catalyst in the set under every column.
- Next: check no other place on item37b-ready drops Reactome reactions by brain expression.

## Step 5d: no other gate
- git grep on item37b-ready: brain_expressed_genes reaches import_reactome_layer only (build_neuronal_graph_variant.py l.500, l.514); inside it only l.657 (Human-GEM). Other uses (measure_target_occupancy, label_review) are node flags for other measurements, not removal of pore reactions.
- The module docstring line "a catalysing gene is expressed in brain (GTEx)" is at origin/main l.52 and item37b-ready l.44; on the 37b branch it no longer describes the rule (GTEx or HPA).
- Worktree land-1204 shows pre-existing modifications (configs/decision_status.json, docs/data_sources.md, docs/drafts/ctd_notice_draft.md) that this pass did not make; nothing tracked was edited here.

## Step 6: conclusions written to the report
- Pre-37b GTEx test: all four would be removed IF gated; as coded (main and 37b) the gate does not reach Reactome, so none is removed.
- 37b region rule, each column: every reaction keeps at least one catalyst >= 1; none would be removed even if gated. As coded on item37b-ready none is removed, independent of column.
- Drafted numbers confirmed; wording point: "the catalysts ... reach" should be "at least one catalyst of each"; GABRR1 reaches exactly 1.0 pTPM.
- Report: scratchpad/gate_recount_1207.md. Done.
