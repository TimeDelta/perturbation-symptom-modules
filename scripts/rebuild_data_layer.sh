#!/bin/bash
# Rebuild data/processed in a new container, in dependency order, from the pinned downloads.
#
# data/raw, data/processed and runs/ are not in git, so a new container starts with none of them. This is the chain
# that was run on 10 October 2026 to get the confirmatory inputs back, with the commands the documents left out
# (docs/data_layer_rebuild.md gives what each step reproduced and what it did not). Every step is skipped when its
# output exists, so the script can be rerun after a stop. The one exception, since 12 December 2026, is an output
# that predates amendment item 37b's region rule, which step() below sets aside and builds again. Run it from the
# repository root:
#
#   bash scripts/rebuild_data_layer.sh            # graphs, evidence tables, label selections, drug entry nodes, and the
#                                                   # evidence sources that record absences (trial arms, FAERS, IMPC)
#   bash scripts/rebuild_data_layer.sh slice        # the shared steps below, then the monogenic slice tables the
#                                                   # slice-era tests read (the slice block takes minutes; the shared
#                                                   # steps take hours where their outputs are missing)
#   bash scripts/rebuild_data_layer.sh descriptors  # then the node descriptors and cell-class weights (the ESM-2
#                                                   # embeddings are 103 batches of two to four minutes each on one
#                                                   # core, run as one process per core, and the 9.63 GB of brain atlas
#                                                   # files scripts/fetch_raw_sources.sh --with-cellxgene fetches)
#   bash scripts/rebuild_data_layer.sh fine         # then the v5 tables on the fine symptom constructs (decision 9.58; an hour)
#   bash scripts/rebuild_data_layer.sh brenda       # then the derived BRENDA table, from the split graph the
#                                                   # graphs stage built (decision 9.88; minutes)
#
# Every stage, not only the default one, first runs the shared steps that sit outside the `if [ "$stage" = ... ]`
# blocks, each one whose output is missing: the raw fetches (scripts/fetch_raw_sources.sh, the ChEMBL passes, the
# UniProt, GO, ChEBI and Reactome fetches and the OnSIDES identifier bridge), the base graph and its manganese and
# neuronal variants, the Open Targets statements, the v3 and v4 evidence tables and label selections, and the FDA label
# fetches. Only the blocks under a stage guard belong to one stage. So the times given above for a stage hold only on a
# disk that already holds the shared outputs; on a fresh disk any stage, `slice` included, runs hours of fetches and
# builds first and writes the graph and evidence directory names the registered rebuild will write, the trap decision
# 9.106 records. The slice block itself copies data/processed/graph and data/processed/evidence from data/releases/v0.4
# (graph and evidence_slice_sweeps), builds the manganese and neuronal variants of that graph, and builds its gene and
# protein split with experiments/build_gene_protein_split.py, which also reads the UniProt proteome
# (data/raw/uniprot/uniprot_human_reviewed.tsv.gz), the Reactome export (data/raw/reactome/current) and
# data/raw/chembl/targets.json.
#
# Since 4 December 2026 every stage that runs to its end then runs experiments/report_build_exclusions.py, which writes
# docs/generated/build_exclusions.md from whatever the stages have written so far: what was left out, how many, and why.
# A stage stopped earlier (under set -e, a failed step) does not reach it.
#
# From 27 November to 4 December 2026 the raw fetch, the first shared step, stopped every stage: the HPA release
# decision 9.155 pinned names 48 single-nucleus cluster types that CELL_CLASS_OF_CLUSTER_TYPE
# (mechanistic_pathway_learning/graph/brain_expression_descriptors.py) did not map, so experiments/check_hpa_downloads.py
# failed, scripts/fetch_raw_sources.sh exited 1 and, under set -e, the rebuild stopped there, before the base graph.
# Since 4 December 2026 each of the 48 types has a class or is ruled into none (9.155 (6) to (13)), so the check and the
# base graph read the release. The brain classes are then 17 (graph/siletti_cluster_classes.brain_cell_class_table),
# purkinje_neuron among them, which reads the atlas aggregate the raw fetch brings; the descriptors stage no longer
# builds a dopaminergic class from the atlas (the class is HPA's own type, 9.155 (8)) and its cell-class weights add
# the classes that stay atlas-derived, which since 12 December 2026 are put on HPA's scale by HPA's own normalisation
# from HPA's per-cluster file, a build input the raw fetch brings (9.155 (15), ruled 7 December 2026); until then they
# were scaled against the mean over the HPA brain classes.
#
# Library versions matter for the file hashes: the tables of data/releases/v0.4 were written by pandas 2.3.3 and
# pyarrow 25.0.1, and with those two the rebuilt tables that have a recorded hash and no fitted column match it
# (docs/data_layer_rebuild.md). Install them before running:  pip install "pandas==2.3.3" "pyarrow==25.0.1"
set -euo pipefail
repository_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repository_root"
export PYTHONPATH=. OMP_NUM_THREADS="${OMP_NUM_THREADS:-1}"
stage="${1:-graphs}"
processed="data/processed"
log_directory="$processed/rebuild_logs"
mkdir -p "$log_directory"

# The preflight (experiments/check_rebuild_inputs.py): lists the step outputs that already exist and so will be
# skipped (and the graphs among them that predate item 37b's region rule, which step() sets aside and rebuilds), and
# refuses to start when one of them is older than a table that builds it. Both traps have cost a build:
# decision 9.106 records that an unasked build of 20 October 2026 wrote the directory names the real v5 will write, so
# a rebuild on that disk keeps its graphs; and the derived BRENDA table feeds build_neuronal_graph_variant.py, so
# regenerating it after a neuronal graph is built leaves that graph describing the old table while the skip rule keeps
# it. Set REBUILD_SKIP_PREFLIGHT=1 to run anyway, which is the deliberate override.
if [ "${REBUILD_SKIP_PREFLIGHT:-0}" != "1" ]; then
  python experiments/check_rebuild_inputs.py || {
    echo "rebuild: the preflight refused; fix the above, or set REBUILD_SKIP_PREFLIGHT=1 to run anyway" >&2
    exit 1
  }
fi

step() {
  # step OUTPUT_PATH DESCRIPTION COMMAND...   runs the command unless OUTPUT_PATH exists
  local output_path="$1" description="$2"
  shift 2
  # Since 12 December 2026 an existing output under data/processed is first checked for amendment item 37b's region
  # rule: a graph whose nodes carry brain_expression_known but not hpa_brain_region_max was built before it, and an
  # output built from a graph set aside for that reason is stale with it. Such an output is moved to
  # $processed/predates_region_rule (kept, not deleted, as the rebuild deletes nothing itself) and the step builds it
  # again; anything else is kept as before. experiments/set_aside_predating_graphs.py has the rules.
  if [ -e "$output_path" ] && [ "${output_path#"$processed"/}" != "$output_path" ]; then
    python experiments/set_aside_predating_graphs.py --processed-dir "$processed" "$output_path" -- "$@" \
      || { echo "FAILED   the region-rule check of $description ($output_path); see above" >&2; exit 1; }
  fi
  if [ -e "$output_path" ]; then
    echo "present  $description ($output_path)"
    return 0
  fi
  echo "building $description"
  "$@" > "$log_directory/$(basename "$output_path").log" 2>&1 || { echo "FAILED   $description; see $log_directory/$(basename "$output_path").log" >&2; exit 1; }
}

# --- raw sources ----------------------------------------------------------------------------------------------------
bash scripts/fetch_raw_sources.sh
step data/raw/onsides/v3.1.1/parquet/product_adverse_effect.parquet "OnSIDES tables as parquet" python scripts/convert_onsides_to_parquet.py
# UniChem and ChEMBL answer within a time budget per call; the mapped count stops rising after two or three passes
if [ ! -e data/raw/chembl/targets.json ] || [ ! -e data/raw/chembl/.complete ]; then
  for pass in 1 2 3 4; do python experiments/fetch_chembl_drug_targets.py | tail -1; done
  touch data/raw/chembl/.complete
fi
step data/raw/uniprot/uniprot_human_reviewed.tsv.gz "UniProt proteome, GO, hp-base.owl and ChEBI" python experiments/fetch_node_descriptor_sources.py
# the release Reactome serves, until the lockbox is drawn (decision 9.111); the fetch links data/raw/reactome/current to it
step data/raw/reactome/current/pathways.json "Reactome pathway exports, the release Reactome serves" python experiments/fetch_reactome_pathways.py
step data/raw/uniprot/uniprot_plasma_binders.tsv.gz "UniProt plasma binder annotations" python experiments/fetch_plasma_binder_annotations.py
# the organelle channel annotations of decision 9.75. Nothing in the build reads this file: the four curated reactions
# that rest on it are written out in experiments/build_neuronal_graph_variant.py, and
# tests/test_organelle_channel_annotations.py checks them against it, so where the step sits does not matter. Until
# 20 November 2026 no step fetched it (it was fetched once, by hand, on 20 October), so on a rebuilt disk that test
# was skipped
step data/raw/uniprot/uniprot_organelle_channels.tsv.gz "UniProt organelle channel annotations" python experiments/fetch_organelle_channel_annotations.py
step data/raw/plasma_protein_binding/fraction_unbound_database.xlsx "fraction-unbound database" python experiments/fetch_fraction_unbound_database.py
# about 45 minutes uncached (RxNav, UniChem and ChEMBL at a few requests a second); it also extends data/raw/chembl/targets.json,
# which the gene and protein split reads, so it comes before the split
step data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json "OnSIDES identifier bridge" python experiments/fetch_onsides_identifier_bridge.py

# --- graphs ---------------------------------------------------------------------------------------------------------
# The base graph is built, not copied from the release (16 October 2026, decision 9.53). The copy kept the release's
# row order but also kept its physiology: the physiology audit found the copied graph without the 15,853 mirror edges'
# removal (item 27, decision 4.10), the 33 GRK and arrestin sign corrections, the receptor-to-G-alpha coupling filter
# (9.23), the currency-tag fixes and the stoichiometric coefficients (item 20), all built after the release of 6 October.
# The builder now orders a reaction's catalysing genes by id, so the build is reproducible across containers.
step "$processed/graph_full/nodes.parquet" "base graph (build_physiology_graph, deterministic order)" \
  python -m mechanistic_pathway_learning.graph.build_physiology_graph --output-dir "$processed/graph_full"
step "$processed/literature/gene_identifier_map.parquet" "gene identifier map" python -m mechanistic_pathway_learning.evidence.gene_identifier_map
step "$processed/graph_full_manganese/nodes.parquet" "manganese variant" python experiments/build_manganese_graph_variant.py --graph-dirs "$processed/graph_full"
# This step reads configs/brenda_metabolite_enzyme_regulation.csv, the committed derived table, so the graph it
# writes describes whichever version of that table is on disk now. The table is regenerated by the brenda stage,
# which cannot run before this one (it needs the split graph built below); see that stage for the ordering.
# The membrane-potential build passed here and in the slice stage is the registered membrane_potential_build of
# configs/registered_rules.json, asserted by tests/test_registration_matches_the_code.py: pores_and_clamped_pools
# since 13 December 2026 (decisions 9.112 and 9.113), computed_from_the_pools from 26 October 2026 until then. It finds
# the conductive pores in the GO files the "UniProt proteome, GO, hp-base.owl and ChEBI" step above fetches, and
# refuses to build without them.
step "$processed/graph_full_neuronal/nodes.parquet" "neuronal and oxidative variant" \
  python experiments/build_neuronal_graph_variant.py --base-graph-dir "$processed/graph_full_manganese" --output-dir "$processed/graph_full_neuronal" \
    --membrane-potential pores_and_clamped_pools
if [ "$stage" = "graphs" ]; then
  # without the descriptor tables; the descriptors stage builds the split again with them, and its nodes and edges are the same
  step "$processed/graph_full_neuronal_split/nodes.parquet" "gene and protein split" \
    python experiments/build_gene_protein_split.py --graph-dir "$processed/graph_full_neuronal" --output-dir "$processed/graph_full_neuronal_split"
  step "$processed/graph_full_neuronal_split_binders/nodes.parquet" "plasma binder variants" \
    python experiments/build_plasma_binder_variant.py --graph-dirs "$processed/graph_full_neuronal" "$processed/graph_full_neuronal_split" --markdown-output none
fi

# --- evidence and label selection -----------------------------------------------------------------------------------
# The Open Targets target-safety statements (amendment item 12d, decision 8.5 on option (a): the class enters the
# Dawid-Skene reliability fit as reports on items that already carry a positive report, and reaches no grade and no
# label). The statements are keyword-matched from the curation's own wording and do not depend on the graph, which the
# script reads only for a count in its summary. The v4 and v5 assembler calls below take the table as
# --open-targets-scoped-rows. Until 24 November 2026 this script neither built the table nor passed the flag, so no
# table it built carried the class. Every assembler call in this script but one takes the assembler's default
# --weighting grade, under which the fit sets the reliability_posterior column and no observation's weight, so there
# the class moves that column and adds its rows to evidence_reports.parquet; the one is evidence_full_v5_reliability
# (--weighting reliability, since 24 November 2026), where the fit also sets each pair's weight. Since 24 November 2026
# a statement joins by its direction (load_open_targets_statements.perturbations_of_target_by_direction): inhibition
# the bare gene symbol, activation the "<gene>|gain_of_function" allele, so on v4, which has no such allele, an
# activation statement joins nothing. On v4 the bare symbol of a gene that --seed-gain-of-function-genes-positive seeds
# +1 still takes that gene's inhibition statements, so there an inhibition statement can join a perturbation that
# raises its target (found in the review of 28 November 2026 and left for the owner, since the fix changes what the v4
# build writes). The two v3 tables are not passed it: they reproduce builds that predate the
# decision of 13 October 2026, which the preregistration enters "at the v4 rebuild".
open_targets_rows="$processed/off_target_scoping/open_targets_symptom_rows.parquet"
# the step names its output in full, not by the variable, so experiments/check_rebuild_inputs.py can resolve it
step "$processed/off_target_scoping/open_targets_symptom_rows.parquet" "Open Targets target-safety statements" \
  python experiments/scope_open_targets_symptom_labels.py --graph-dir "$processed/graph_full" \
    --output "$processed/off_target_scoping/open_targets_symptom_labels.json" --rows-output "$open_targets_rows"
# docs/symptom_crosswalk.csv holds parkinsonism, the 24th symptom, so these commands build the table with it. The table
# docs/records/2026-10/drug_targets_any_type.md calls v3 is the same build on the crosswalk of commit 821cef5.
evidence_build() {
  # evidence_build SUFFIX CROSSWALK
  local suffix="$1" crosswalk="$2"
  step "$processed/onsides_v3$suffix/onsides_reports.parquet" "OnSIDES reports v3$suffix" \
    python experiments/build_onsides_reports.py --crosswalk "$crosswalk" --output-dir "$processed/onsides_v3$suffix" \
      --markdown-output "$log_directory/onsides_v3$suffix.md" --evidence-dir "$processed/evidence_full_v3$suffix"
  step "$processed/evidence_full_v3$suffix/evidence_records.parquet" "evidence table v3$suffix" \
    python -m mechanistic_pathway_learning.evidence.assemble_evidence_table --crosswalk "$crosswalk" --graph-dir "$processed/graph_full" \
      --output-dir "$processed/evidence_full_v3$suffix" --extra-reports "$processed/onsides_v3$suffix/onsides_reports.parquet" \
      --onsides-bridge data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json
  step "$processed/label_selection/better_v2_full_v3$suffix.parquet" "label selection better_v2 on v3$suffix" \
    python experiments/build_label_selection.py --evidence-dir "$processed/evidence_full_v3$suffix" --mask-grades C \
      --output "$processed/label_selection/better_v2_full_v3$suffix.parquet"
}
git show 821cef5:docs/symptom_crosswalk.csv > "$log_directory/symptom_crosswalk_before_parkinsonism.csv" 2>/dev/null \
  || echo "commit 821cef5 is not in this clone (git fetch --depth=400 origin main); the table without parkinsonism is skipped"
if [ -s "$log_directory/symptom_crosswalk_before_parkinsonism.csv" ]; then
  evidence_build "" "$log_directory/symptom_crosswalk_before_parkinsonism.csv"
fi
evidence_build "_parkinsonism" docs/symptom_crosswalk.csv

# --- evidence table v4: the label changes the user approved on 10 and 11 October 2026 ---------------------------------
# docs/label_source_review.md, sections 8, 9 and 13: a gene whose every causal association is a gain of function is
# seeded with sign +1, and a kept drug pair never more frequent on the drug than on placebo is set aside. A drug is
# admitted whatever the number of its mechanism targets (--max-drug-targets 0: amendment item 1(a), built 24 October
# 2026), and no drug is set aside for joining leakage blocks: the bridging rule of items 1(b) and 16 is withdrawn by
# item 33, so orphenadrine is in. Every table built before 24 October 2026 carries the three-target limit, and this
# script's steps skip an output that exists, so the limit leaves a table only when it is rebuilt from scratch.
# No held-out set is drawn on this table yet and nothing registered reads it.
step "$processed/onsides_v4/onsides_reports.parquet" "OnSIDES reports v4" \
  python experiments/build_onsides_reports.py --crosswalk docs/symptom_crosswalk.csv --output-dir "$processed/onsides_v4" \
    --markdown-output "$log_directory/onsides_v4.md" --evidence-dir "$processed/evidence_full_v4" --max-drug-targets 0
step "$processed/evidence_full_v4/evidence_records.parquet" "evidence table v4" \
  python -m mechanistic_pathway_learning.evidence.assemble_evidence_table --crosswalk docs/symptom_crosswalk.csv --graph-dir "$processed/graph_full" \
    --output-dir "$processed/evidence_full_v4" --extra-reports "$processed/onsides_v4/onsides_reports.parquet" \
    --onsides-bridge data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json --max-drug-targets 0 --seed-gain-of-function-genes-positive \
    --open-targets-scoped-rows "$open_targets_rows"
step "$processed/label_selection/better_v2_full_v4.parquet" "label selection better_v2 on v4, never-above-placebo pairs set aside" \
  python experiments/build_label_selection.py --evidence-dir "$processed/evidence_full_v4" --mask-grades C --mask-never-above-placebo \
    --output "$processed/label_selection/better_v2_full_v4.parquet"
# the alternative the user is deciding on (11 October 2026): the same pairs counted as negatives in place of being set aside
step "$processed/label_selection/better_v2_full_v4_placebo_negative.parquet" "label selection better_v2 on v4, never-above-placebo pairs as negatives" \
  python experiments/build_label_selection.py --evidence-dir "$processed/evidence_full_v4" --mask-grades C --never-above-placebo-as-negative \
    --output "$processed/label_selection/better_v2_full_v4_placebo_negative.parquet"

# --- drug entry nodes -----------------------------------------------------------------------------------------------
step data/raw/fda_labels/.complete "FDA label protein-binding sentences" bash -c "python experiments/fetch_fda_label_protein_binding.py --evidence-dir $processed/evidence_full_v3 && touch data/raw/fda_labels/.complete"
step data/raw/fda_labels/.complete_v4 "FDA label protein-binding sentences for the drugs v4 adds" bash -c "python experiments/fetch_fda_label_protein_binding.py --evidence-dir $processed/evidence_full_v4 && touch data/raw/fda_labels/.complete_v4"
# configs/drug_plasma_carriers.csv and configs/drug_plasma_carriers_v4.csv are committed. experiments/scope_label_plasma_binder_coverage.py rewrites
# each from the label sentences and the fraction-unbound database, with --evidence-dir naming the table whose drugs are read (the label cache holds
# more drugs than any one table). The v5 table is written by the same two scripts in two steps of the fine stage, below, since 6 December
# 2026; until then the v5 drug graph read the v4 table. The committed v3 and v4 tables were read from labels found by the search
# experiments/fetch_fda_label_protein_binding.py made before 14 December 2026, and are not rewritten. The variant holds the drug nodes, their mechanism edges and the carriers'
# sequestration edges; both arms of the ablation are read from it (run_main_model.py --drug-entry nodes or targets).
if [ "$stage" = "graphs" ]; then
  step "$processed/graph_full_neuronal_split_binders_drugs/nodes.parquet" "drug entry nodes on the confirmatory graph" \
    python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v3_parkinsonism"
  step "$processed/graph_full_neuronal_split_binders_drugs_v4/nodes.parquet" "drug entry nodes on the confirmatory graph, for the v4 table" \
    python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v4" \
      --carrier-table configs/drug_plasma_carriers_v4.csv --output-dir "$processed/graph_full_neuronal_split_binders_drugs_v4"
  # the same graph with a clearance edge from each drug's clearing enzyme (configs/drug_clearing_enzymes.csv); read by the comparative checks only
  step "$processed/graph_full_neuronal_split_binders_drugs_v4_enzymes/nodes.parquet" "drug entry nodes with clearance edges, for the v4 table" \
    python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v4" \
      --carrier-table configs/drug_plasma_carriers_v4.csv --clearing-enzymes configs/drug_clearing_enzymes.csv \
      --output-dir "$processed/graph_full_neuronal_split_binders_drugs_v4_enzymes"
  # the species of the papers behind curated edges (NIH iCite), which the edge evidence reads to take curated edges with human
  # evidence as known (decision 9.63 (b)); cached and resumable, so a failed batch fails the step and a rerun asks only for what is missing
  step data/raw/icite/.complete "species of the curated edges' papers (NIH iCite)" \
    bash -c "python experiments/fetch_icite_species.py && touch data/raw/icite/.complete"
  # per-edge evidence beside each graph a model reads (decision 9.57): a side table, so no graph file or hash moves
  for graph in graph_full_neuronal graph_full_neuronal_split_binders_drugs graph_full_neuronal_split_binders_drugs_v4 graph_full_neuronal_split_binders_drugs_v4_enzymes; do
    step "$processed/$graph/edge_evidence.parquet" "per-edge evidence of $graph" python experiments/build_edge_evidence.py --graph-dir "$processed/$graph"
  done
fi

# --- evidence sources that record absences (15 October 2026) --------------------------------------------------------
# Placebo-controlled trial arms (ClinicalTrials.gov) and FAERS disproportionality (openFDA) for the drugs of the v4
# table; every response is cached under data/raw and the scripts resume. They join the table through --extra-reports.
if [ "$stage" = "graphs" ]; then
  step "$processed/clinical_trials/clinical_trial_reports.parquet" "placebo-controlled trial arms (ClinicalTrials.gov)" \
    python experiments/fetch_clinicaltrials_adverse_events.py --evidence-dir "$processed/evidence_full_v4"
  step "$processed/faers/faers_reports.parquet" "FAERS disproportionality (openFDA)" \
    python experiments/fetch_faers_disproportionality.py --evidence-dir "$processed/evidence_full_v4"
  # IMPC knockouts, mapped to human genes through HGNC and to the graph's gene nodes; positives from the assertions,
  # negatives from the statistical results (tested, no significant call); evidence class animal, grade D
  # No --mp-obo here, on purpose: this is the v4-era coarse table, and decision 9.93's descendant rule is built on the
  # v5 stage below, which is the current one. Giving it to this stage too would change a table the slice-era tests read,
  # and a measurement carries the graph it was taken on. Pass --mp-obo here if the v4 table is ever to be read afresh.
  step "$processed/impc/impc_reports.parquet" "IMPC knockout phenotypes (release 24.0)" \
    python experiments/build_impc_reports.py --graph-dir "$processed/graph_full"
fi

# --- the monogenic slice (pilot) tables the slice-era tests read ---------------------------------------------------
# data/processed/graph and data/processed/evidence are copied from the release, as graph_full was until 16 October
# 2026 (it is built since, decision 9.53); the manganese, neuronal and gene/protein-split variants are built on the
# slice graph the same way as on the full one.
if [ "$stage" = "slice" ]; then
  step "$processed/graph/nodes.parquet" "slice graph, from data/releases/v0.4" cp -r data/releases/v0.4/graph "$processed/graph"
  step "$processed/evidence/evidence_records.parquet" "slice evidence table, from data/releases/v0.4" cp -r data/releases/v0.4/evidence_slice_sweeps "$processed/evidence"
  step "$processed/graph_manganese/nodes.parquet" "manganese variant of the slice" python experiments/build_manganese_graph_variant.py --graph-dirs "$processed/graph"
  step "$processed/graph_neuronal/nodes.parquet" "neuronal and oxidative variant of the slice" \
    python experiments/build_neuronal_graph_variant.py --base-graph-dir "$processed/graph_manganese" --output-dir "$processed/graph_neuronal" \
    --membrane-potential pores_and_clamped_pools
  step "$processed/graph_split/nodes.parquet" "gene and protein split of the slice" \
    python experiments/build_gene_protein_split.py --graph-dir "$processed/graph" --output-dir "$processed/graph_split"
fi

if [ "$stage" = "descriptors" ]; then
  # --- node descriptors and cell-class weights ------------------------------------------------------------------------
  bash scripts/fetch_raw_sources.sh --with-cellxgene
  if [ ! -e "$processed/protein_embeddings/.complete" ]; then
    # One embedding process per core. nproc is read with OMP_NUM_THREADS and OMP_THREAD_LIMIT cleared, because GNU
    # nproc honours them and this script exports OMP_NUM_THREADS=1 at its top: read with it, nproc printed 1, so this
    # stage computed the 103 batches in one process whatever the core count (docs/data_layer_rebuild.md, 15 October
    # 2026: "103 batches a shard"), until it was found in the v5 rebuild on 14 December 2026. Each shard takes the
    # batches whose index modulo the shard count is its own and skips a batch already on the disk, so the files
    # written do not depend on the count.
    num_shards="$(env -u OMP_NUM_THREADS -u OMP_THREAD_LIMIT nproc)"
    shard_pids=()
    for shard in $(seq 0 $((num_shards - 1))); do
      OMP_NUM_THREADS=1 python experiments/compute_protein_embeddings.py --shard-index "$shard" --num-shards "$num_shards" > "$log_directory/esm_shard$shard.log" 2>&1 &
      shard_pids+=("$!")
    done
    # A bare `wait` returns 0 whatever the shards returned, which would write the completion marker over a failed
    # shard; so each shard is waited for by its pid, and a failure ends the stage once every shard has stopped.
    failed_shards=0
    for shard_pid in "${shard_pids[@]}"; do
      wait "$shard_pid" || failed_shards=$((failed_shards + 1))
    done
    if [ "$failed_shards" -gt 0 ]; then
      echo "$failed_shards of $num_shards ESM-2 embedding shards failed; see $log_directory/esm_shard*.log" >&2
      exit 1
    fi
    touch "$processed/protein_embeddings/.complete"
  fi
  descriptors="$processed/node_descriptors"
  step "$descriptors/protein_descriptors.parquet" "protein descriptors" \
    env OMP_NUM_THREADS=2 python experiments/build_protein_descriptors.py --slice-nodes data/releases/v0.4/graph/nodes.parquet --report "$log_directory/protein_descriptor_report.md"
  step "$descriptors/protein_descriptors_per_entry.parquet" "protein descriptors per UniProt entry" \
    env OMP_NUM_THREADS=2 python experiments/build_protein_descriptors.py --per-entry-only --slice-nodes data/releases/v0.4/graph/nodes.parquet --report "$log_directory/protein_descriptor_report.md"
  step "$descriptors/complex_descriptors.parquet" "descriptors of the Reactome protein entities" \
    env OMP_NUM_THREADS=2 python experiments/build_complex_descriptors.py --report "$log_directory/complex_descriptors.md"
  step "$processed/graph_full_neuronal/node_descriptors.parquet" "node descriptors of the merged neuronal graph (84 columns)" \
    python experiments/build_node_descriptors.py --graph-dir "$processed/graph_full_neuronal" --complex-descriptors "$descriptors/complex_descriptors.parquet"
  # Until 4 December 2026 a step here built the dopaminergic class from atlas cluster 395
  # (experiments/build_dopaminergic_expression.py); the class is HPA's own type since decision 9.155 (8), so the
  # descriptors and the weights read it from the HPA table and the step is not run.
  step "$descriptors/full_neuronal_descriptors_brain_expression.parquet" "brain expression descriptors of the merged neuronal graph" \
    python experiments/build_brain_expression_descriptors.py --graph-dir "$processed/graph_full_neuronal" --output "$descriptors/full_neuronal_descriptors_brain_expression.parquet"
  weights="$processed/cell_class_weights"
  step "$weights/full_neuronal_cell_class_weights.parquet" "cell-class weights of the merged neuronal graph (about 8 minutes)" \
    python experiments/build_cell_class_weights.py --graph-dir "$processed/graph_full_neuronal" --output "$weights/full_neuronal_cell_class_weights.parquet"
  step "$processed/brain_expression/gene_expression_for_descriptors.parquet" "expression tables for the rewired runs" python experiments/write_expression_tables.py
  # the split again, now with its descriptor table and cell-class weights; nodes and edges are the ones the graphs stage wrote
  step "$descriptors/full_neuronal_split_descriptors_brain_expression.parquet" "gene and protein split with its descriptor table and cell-class weights" \
    python experiments/build_gene_protein_split.py --graph-dir "$processed/graph_full_neuronal" --output-dir "$processed/graph_full_neuronal_split" --overwrite \
      --descriptor-table "$descriptors/full_neuronal_descriptors_brain_expression.parquet:$descriptors/full_neuronal_split_descriptors_brain_expression.parquet" \
      --cell-class-weights "$weights/full_neuronal_cell_class_weights.parquet:$weights/full_neuronal_split_cell_class_weights.parquet"
  step "$processed/graph_full_neuronal_split_binders/nodes.parquet" "plasma binder variants" \
    python experiments/build_plasma_binder_variant.py --graph-dirs "$processed/graph_full_neuronal" "$processed/graph_full_neuronal_split" --markdown-output none
  # the drug entry variant with a row per drug node in the descriptor table (zeros) and in the cell-class weights (ones)
  step "$descriptors/full_neuronal_split_drugs_descriptors_brain_expression.parquet" "drug entry nodes with their descriptor table and cell-class weights" \
    python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v3_parkinsonism" --overwrite \
      --descriptor-table "$descriptors/full_neuronal_split_descriptors_brain_expression.parquet:$descriptors/full_neuronal_split_drugs_descriptors_brain_expression.parquet" \
      --cell-class-weights "$weights/full_neuronal_split_cell_class_weights.parquet:$weights/full_neuronal_split_drugs_cell_class_weights.parquet"
  # the v4 drug graph's per-node tables: its drug nodes are those of the v4 table, 68 more than the variant above has,
  # so the registered configuration with descriptors could not run on it. --tables-only writes no graph file; the
  # cell-class weights are written last, so they mark the step done
  step "$weights/full_neuronal_split_drugs_v4_cell_class_weights.parquet" "per-node tables of the v4 drug graph" \
    python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v4" \
      --output-dir "$processed/graph_full_neuronal_split_binders_drugs_v4" --tables-only \
      --descriptor-table "$descriptors/full_neuronal_split_descriptors_brain_expression.parquet:$descriptors/full_neuronal_split_drugs_v4_descriptors_brain_expression.parquet" \
      --cell-class-weights "$weights/full_neuronal_split_cell_class_weights.parquet:$weights/full_neuronal_split_drugs_v4_cell_class_weights.parquet"
fi

# --- evidence tables v5: the fine symptom constructs (decision 9.58, 16 October 2026) ---------------------------------
# docs/symptom_crosswalk_fine.csv is derived from the coarse crosswalk by experiments/build_fine_symptom_crosswalk.py
# (committed, held to a fresh build by tests/test_symptom_constructs.py). The same pipeline as v4, pointed at it: the
# label sources, the label selections, the three absence sources (their raw caches are per drug and are reused) and the
# release's literature table re-keyed to the namesake constructs (its raw cache is not on this disk). Until 8 November
# 2026 the drugs and their targets were those of v4; decision 9.117 adds the drug wiring below. Since 16 October the gene perturbations are alleles (decision 9.54: --allele-perturbations,
# with Orphadata product 1 and configs/neomorphic_alleles.csv), so the v5 tables have their own drug-entry graph, which
# adds the neomorphic alleles' nodes, with its per-node tables and its edge evidence.
if [ "$stage" = "fine" ]; then
  # Decision 9.117 (8 November 2026): the drugs the owner admitted that the label sources alone leave out. Group N plus
  # the rule-14 substances, lithium's ATC code from its other SIDER identifier, the curated mechanism targets of a drug
  # ChEMBL holds none for, and the identity overrides: the enantiomers that act differently from their racemate, or are not
  # known to act alike, filed as drugs of their own (9.121 C5),
  # and (decision 9.121) the ChEMBL parents that replace a stereo record without a mechanism row, which the assembler's
  # SIDER fallback reads as well; and (9.121 C3, C4) the curated targets of drugs no database holds a mechanism for and
  # the drugs excluded as acting outside the brain; and (9.117 group (ii), ruled 9 November 2026) the label rows curated
  # by hand for the drugs neither pinned source holds. --curated-drug-targets takes several files, so it stays last.
  drug_wiring="--admitted-atc-prefixes configs/admitted_atc_prefixes.csv --atc-code-supplements configs/atc_code_supplements.csv --perturbation-identity-overrides configs/perturbation_identity_overrides.csv --excluded-drug-perturbations configs/excluded_drug_perturbations.csv --curated-drug-targets configs/psychiatric_drug_additions_v4_draft.csv configs/curated_drug_targets.csv"
  step "$processed/onsides_v5/onsides_reports.parquet" "OnSIDES reports v5 (fine constructs)" \
    python experiments/build_onsides_reports.py --crosswalk docs/symptom_crosswalk_fine.csv --output-dir "$processed/onsides_v5" \
      --markdown-output "$log_directory/onsides_v5.md" --evidence-dir "$processed/evidence_full_v5" --max-drug-targets 0 $drug_wiring
  # --open-targets-scoped-rows (decision 8.5) joins a statement to the perturbation that moves its target the same
  # way, and to the construct that carries the statement's symptom name. An inhibition statement joins the gene's loss
  # of function or untyped allele (the bare gene symbol), an activation statement its "<gene>|gain_of_function" allele
  # (the owner, 24 November 2026: "1 yes please fix"; load_open_targets_statements.perturbations_of_target_by_direction),
  # and neither joins a neomorph. On these tables a statement joins the fine constructs its curated wording names,
  # by configs/open_targets_fine_constructs.csv (the owner, 24 November 2026: "Use a: Map statements by curated wording
  # to fine constructs"), so the statements on psychomotor_agitation, irritability_or_aggression and suicidality, which
  # have no fine namesake, join their wording's construct. The assembler's log prints the count that lands.
  step "$processed/evidence_full_v5/evidence_records.parquet" "evidence table v5 (fine constructs)" \
    python -m mechanistic_pathway_learning.evidence.assemble_evidence_table --crosswalk docs/symptom_crosswalk_fine.csv --graph-dir "$processed/graph_full" \
      --output-dir "$processed/evidence_full_v5" --extra-reports "$processed/onsides_v5/onsides_reports.parquet" \
      --onsides-bridge data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json --max-drug-targets 0 --allele-perturbations \
      --rejected-indications configs/rejected_sider_indications.csv --curated-label-events configs/curated_label_events.csv \
      --open-targets-scoped-rows "$open_targets_rows" --open-targets-fine-constructs configs/open_targets_fine_constructs.csv $drug_wiring
  # The plasma carriers of the v5 table's drugs, which its drug graph below reads to give a drug its carrier's
  # sequestration edge (the edge amendment item 37j weighs). openFDA's label protein-binding sentences for each drug of
  # evidence_full_v5 the label cache does not hold yet, then experiments/scope_label_plasma_binder_coverage.py over the
  # cached labels of this table's drugs and the pinned fraction-unbound database. Since 14 December 2026 the label search
  # also tries a drug's one RxNorm ingredient name and, for labels without harmonised openfda fields, their product data
  # (the fetch's docstring); a drug the earlier search found a label for is found by the same first query, so the v5 cache,
  # refetched that day for every v5 drug it held no label for (--refetch-without-a-label), holds one method's labels
  # across the table (CLAUDE.md, the uniform-method rule). A drug openFDA serves no label for is read from another
  # agency's label sentences, and an assessment report's only where those name no carrier (--second-agency-sentences,
  # decision 9.176, since 14 December 2026). The v3 and v4 tables were read before and are history. The table and its page are written into the tree, as v4's are, and committed by a session
  # after the rebuild. Until 6 December 2026 the v5 drug graph read the v4 table, so a drug that table does not hold took
  # no carrier. The rows read here for the drugs v5 adds are the reader's own; item 37j registers every carrier identity
  # still to be sourced as [P 14].
  step data/raw/fda_labels/.complete_v5 "FDA label protein-binding sentences for the drugs v5 adds" \
    bash -c "python experiments/fetch_fda_label_protein_binding.py --evidence-dir $processed/evidence_full_v5 && touch data/raw/fda_labels/.complete_v5"
  step configs/drug_plasma_carriers_v5.csv "plasma carriers of the v5 table's drugs, from the labels and the fraction-unbound database" \
    python experiments/scope_label_plasma_binder_coverage.py --evidence-dir "$processed/evidence_full_v5" \
      --carrier-table configs/drug_plasma_carriers_v5.csv --document docs/generated/label_plasma_binders_v5.md \
      --second-agency-sentences configs/second_agency_binding_sentences.csv
  # The same table with --weighting reliability: each pair's weight is the global scale times its Dawid-Skene posterior,
  # the registered default of configs/evidence_assembly.yaml (mode: learned_reliability) and of amendment item 12d
  # ("Under the registered default weighting the class's weight comes from the fit"). Since decision 9.90 the
  # registered loss reads no evidence weight, so only the --label-likelihood weighted arm reads this column; the table
  # above keeps --weighting grade for the fixed_grades arm. The owner, 24 November 2026, on building it although only
  # that arm reads it: "Build the table anyways". The global scale is the assembler's default of 1.0;
  # docs/experiment_design.md leaves it to validation-set tuning, which is not done here.
  step "$processed/evidence_full_v5_reliability/evidence_records.parquet" "evidence table v5, reliability weighting" \
    python -m mechanistic_pathway_learning.evidence.assemble_evidence_table --crosswalk docs/symptom_crosswalk_fine.csv --graph-dir "$processed/graph_full" \
      --output-dir "$processed/evidence_full_v5_reliability" --extra-reports "$processed/onsides_v5/onsides_reports.parquet" \
      --onsides-bridge data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json --max-drug-targets 0 --allele-perturbations \
      --rejected-indications configs/rejected_sider_indications.csv --curated-label-events configs/curated_label_events.csv \
      --open-targets-scoped-rows "$open_targets_rows" --open-targets-fine-constructs configs/open_targets_fine_constructs.csv --weighting reliability $drug_wiring
  # Phenopacket Store's case-level counts for the v5 tables (decision 9.92 (a) and (b), ruled 4 December 2026; the
  # owner: "9.92 switch on with narrow rule only" and "min ages approved"): k observed of n assessed per (allele,
  # construct), keyed as the v5 assembler keys monogenic labels (--key allele, the script's default) on graph_full's
  # gene nodes, under the narrow exclusion rule root_or_study_complete (broader ancestors not counted), an exclusion
  # counting only at or above the minimum ages of configs/symptom_minimum_assessment_age.csv. Both are the script's
  # defaults and are passed so the rebuild states them. The summary is written last, so it marks the step done.
  step "$processed/phenopacket_store_v5/phenopacket_summary.json" "Phenopacket Store counts at the fine level (decision 9.92)" \
    python experiments/build_phenopacket_counts.py --graph-dir "$processed/graph_full" --crosswalk docs/symptom_crosswalk_fine.csv \
      --exclusion-rule root_or_study_complete --minimum-ages configs/symptom_minimum_assessment_age.csv \
      --output-dir "$processed/phenopacket_store_v5"
  phenopacket_flags="--phenopacket-counts $processed/phenopacket_store_v5/phenopacket_pair_counts.parquet --phenopacket-exclusions-as-negative --phenopacket-frequency"
  # Both v5 selections take the counts (9.92 (a)): k and n beside each gene pair they cover; a pair with assessed
  # individuals, none observed, none observed in a carved-out descendant and no positive record of any grade becomes an
  # evidenced negative; and a gene pair HPO gives no frequency takes k/n and the 0.30 rule.
  # The statin-placebo negatives of decision 9.92 (c), ruled 4 December 2026 (the owner: "then turn on statins.
  # pitavastatin is included."): every (statin, symptom) of configs/statin_trial_negatives.csv becomes an evidenced
  # negative, and --admit-class-extrapolation lets in the statins none of the trials used (pitavastatin, cerivastatin),
  # each such row at the registered fallback power of 0.5 (9.92 (d)). UNTIL PITAVASTATIN IS WIRED AS A PERTURBATION
  # THESE FLAGS ENTER NOTHING ON V5: no statin is a perturbation of the v5 tables, so the selection carries the table's
  # rows and load_experiment_data places none of them (it counts them as named rows not placed); pitavastatin's wiring,
  # which 9.92 (c) also rules, is a separate step. OPEN TO THE OWNER under 9.92: whether a row entered by class
  # extrapolation may relabel the drug's own label positive for the same symptom, which apply_statin_trial_negatives in
  # experiments/build_label_selection.py does for every row of the table, extrapolated or not.
  step "$processed/label_selection/better_v2_full_v5.parquet" "label selection better_v2 on v5, never-above-placebo pairs set aside" \
    python experiments/build_label_selection.py --evidence-dir "$processed/evidence_full_v5" --crosswalk docs/symptom_crosswalk_fine.csv --mask-grades C --mask-never-above-placebo \
      --statin-trial-negatives-as-negative --admit-class-extrapolation $phenopacket_flags \
      --output "$processed/label_selection/better_v2_full_v5.parquet"
  step "$processed/label_selection/better_v2_full_v5_placebo_negative.parquet" "label selection better_v2 on v5, never-above-placebo pairs as negatives" \
    python experiments/build_label_selection.py --evidence-dir "$processed/evidence_full_v5" --crosswalk docs/symptom_crosswalk_fine.csv --mask-grades C --never-above-placebo-as-negative \
      --statin-trial-negatives-as-negative --admit-class-extrapolation $phenopacket_flags \
      --output "$processed/label_selection/better_v2_full_v5_placebo_negative.parquet"
  # The clearing enzymes, by amendment item 37k (registered 23 November 2026, decision 9.133):
  # "`configs/drug_clearing_enzymes.csv`, the 44 FDA pharmacogenetic rows, is applied in the next build, carrying out
  # a ruling of 11 October 2026 that was never built", and by its dated note of 7 December 2026, which rules that "the
  # next build" is the v5 rebuild and that the registered v5 graph takes the clears edges (the owner: "D22 option a. i)
  # yes"). So since 13 December 2026 the v5 drug graph takes each row marked gives_an_edge as a clears edge, sign -1,
  # from the enzyme to the drug it clears, the form of the ruling of 11 October 2026 ("Add the enzyme labels as the
  # carrier twin instead then", graph/drug_entry_nodes.py), which until then only the v4 _enzymes variant above
  # carried. The table read is the committed one, 23 of whose 44 rows give an edge. The same note has the v5 graph also
  # take a clears edge for each pair the Fable pass under item 24 of docs/exploration_queue.md sources; no row of that
  # pass is in the table. The table lists the FDA's pharmacogenetic associations, not which enzymes clear each drug,
  # and holds no CYP3A4 and no UGT row (item 24). 37k's own form, one universal clearance node on the dispersion model
  # with the seed split of 37h, is registered and not built: its quantities are item 37's [P 15].
  step "$processed/graph_full_neuronal_split_binders_drugs_v5/nodes.parquet" "drug entry nodes, neomorphic allele nodes and clearance edges for the v5 table" \
    python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v5" \
      --carrier-table configs/drug_plasma_carriers_v5.csv --neomorphic-alleles configs/neomorphic_alleles.csv \
      --clearing-enzymes configs/drug_clearing_enzymes.csv \
      --output-dir "$processed/graph_full_neuronal_split_binders_drugs_v5"
  step data/raw/icite/.complete_v5 "species of the papers behind the v5 graph's curated edges (NIH iCite)" \
    bash -c "python experiments/fetch_icite_species.py && touch data/raw/icite/.complete_v5"
  step "$processed/graph_full_neuronal_split_binders_drugs_v5/edge_evidence.parquet" "per-edge evidence of the v5 graph" \
    python experiments/build_edge_evidence.py --graph-dir "$processed/graph_full_neuronal_split_binders_drugs_v5"
  # its per-node tables need the split's, which the descriptors stage writes: after that stage, run this one again
  descriptors="$processed/node_descriptors"
  weights="$processed/cell_class_weights"
  if [ -e "$descriptors/full_neuronal_split_descriptors_brain_expression.parquet" ] && [ -e "$weights/full_neuronal_split_cell_class_weights.parquet" ]; then
    step "$weights/full_neuronal_split_drugs_v5_cell_class_weights.parquet" "per-node tables of the v5 drug graph" \
      python experiments/build_drug_entry_node_variant.py --graph-dir "$processed/graph_full_neuronal_split_binders" --evidence-dir "$processed/evidence_full_v5" \
        --output-dir "$processed/graph_full_neuronal_split_binders_drugs_v5" --tables-only \
        --descriptor-table "$descriptors/full_neuronal_split_descriptors_brain_expression.parquet:$descriptors/full_neuronal_split_drugs_v5_descriptors_brain_expression.parquet" \
        --cell-class-weights "$weights/full_neuronal_split_cell_class_weights.parquet:$weights/full_neuronal_split_drugs_v5_cell_class_weights.parquet"
  else
    echo "skipped  per-node tables of the v5 drug graph: the split's tables are not built yet (run the descriptors stage, then this stage again)"
  fi
  step "$processed/clinical_trials_v5/clinical_trial_reports.parquet" "placebo-controlled trial arms at the fine level" \
    python experiments/fetch_clinicaltrials_adverse_events.py --crosswalk docs/symptom_crosswalk_fine.csv --evidence-dir "$processed/evidence_full_v5" \
      --output-dir "$processed/clinical_trials_v5" --markdown-output "$log_directory/clinical_trial_arm_evidence_v5.md"
  step "$processed/faers_v5/faers_reports.parquet" "FAERS disproportionality at the fine level" \
    python experiments/fetch_faers_disproportionality.py --crosswalk docs/symptom_crosswalk_fine.csv --evidence-dir "$processed/evidence_full_v5" \
      --output-dir "$processed/faers_v5" --markdown-output "$log_directory/faers_disproportionality_evidence_v5.md"
  # --mp-obo gives IMPC the MP descendant rule MGI and RGD-rat already read it through (decision 9.93, "Apply it", the
  # owner, 25 December 2026; built 27 December 2026). The ontology is the same pinned file the step below reads, so this
  # stage gains no input it did not already need, and MGI's exclusions file applies to IMPC term for term
  # (tests/test_impc_knockout_phenotypes.py asserts every ancestor_in_crosswalk it names is in the fine crosswalk).
  step "$processed/impc_v5/impc_reports.parquet" "IMPC knockout phenotypes at the fine level" \
    python experiments/build_impc_reports.py --graph-dir "$processed/graph_full" --crosswalk configs/impc_symptom_crosswalk_fine.csv \
      --mp-obo data/raw/mgi/mp.obo \
      --output-dir "$processed/impc_v5" --markdown-output "$log_directory/impc_knockout_evidence_v5.md"
  # the mouse sources beyond IMPC (decision 9.93), next to impc_v5 and on the same crosswalk and graph genes; each
  # joins training only through --soft-prior-reports
  step "$processed/sfari_v5/sfari_reports.parquet" "MGI literature and screen annotations and SFARI mouse models at the fine level" \
    python experiments/build_mouse_source_reports.py --graph-dir "$processed/graph_full" --crosswalk configs/impc_symptom_crosswalk_fine.csv \
      --output-root "$processed" --suffix _v5
  # the species beyond mouse (decision 9.94), on the same graph genes
  step "$processed/rgd_rat_v5/rgd_rat_reports.parquet" "rat, fly, zebrafish and worm report sources at the fine level" \
    python experiments/build_cross_species_reports.py --graph-dir "$processed/graph_full" --crosswalk configs/impc_symptom_crosswalk_fine.csv \
      --drug-tables "$processed/evidence_full_v5/evidence_reports.parquet" --output-root "$processed" --suffix _v5
  step "$processed/literature_v5/literature_reports.parquet" "literature reports re-keyed to the fine namesakes" \
    python experiments/rekey_literature_to_fine.py --input data/releases/v0.4/literature/literature_reports.parquet --output "$processed/literature_v5/literature_reports.parquet"
  # Trial outcome measures (decision 9.60) at the fine constructs, for the compounds of the v5 table: the fetcher
  # queries each drug of evidence_full_v5 that has no file in the per-drug cache under data/raw/clinicaltrials_outcomes
  # and reads a cached drug from its file. Until 6 December 2026 this step read evidence_full_v4, so it queried v4's
  # drugs while naming the fine constructs, where the fetcher's own usage gives v4 only with --symptom-level coarse
  # (tests/test_clinical_trial_outcomes.py now holds every --evidence-dir of this stage to v5). Its queries go to
  # ClinicalTrials.gov's /api/v2/studies (the address it imports from the placebo-arm fetcher above), which the site's
  # robots file disallows for every reader; the owner allowed the trial fetchers' queries of /api/ on 6 December 2026
  # (CLAUDE.md, Reading sources; decision 9.92), for this step and the placebo-arm step alike.
  step "$processed/clinical_trial_outcomes/clinical_trial_outcome_reports.parquet" "trial outcome measures on crosswalked scales" \
    python experiments/fetch_clinicaltrials_outcomes.py --evidence-dir "$processed/evidence_full_v5"
fi

# --- the derived BRENDA table (decision 9.88) -------------------------------------------------------------------------
# Run it after the graphs stage:  bash scripts/rebuild_data_layer.sh brenda
#
# Why it is a stage of its own, and why it cannot run before the graphs stage. configs/brenda_metabolite_enzyme_regulation.csv
# is committed and experiments/build_neuronal_graph_variant.py reads it, so the neuronal graph describes whichever version
# of that table is on disk when its step runs. Regenerating the table needs a graph in the other direction:
# experiments/map_brenda_regulation_to_graph.py reads nodes.uniprot_entry and the metabolite nodes of a gene-and-protein
# split graph, and the split graph is built from the neuronal graph. Neither can be first. The handoff of 26 October 2026
# named the two ways out - "Either regenerate it before the v5 rebuild's neuronal step [...] or rebuild the downstream
# variants afterwards" - and this stage takes the second and makes it explicit. Before 2 November 2026 these commands were
# in no script: they sat in that handoff, to be run by hand between two automated steps, which is how a rebuild comes to
# describe a table nobody regenerated.
#
# So: the graphs stage builds through the split graph on the committed table; this stage regenerates the table from that
# split graph; and when the table changes it prints what to delete, so that reruns of the graphs, descriptors and fine
# stages build the neuronal graph and everything below it on the new table. It deletes nothing itself. The list is every
# step output whose path holds "neuronal", the key under which experiments/check_rebuild_inputs.py watches the table:
# the six graphs the graphs stage builds, the v5 drug graph of the fine stage, and the per-node tables under
# node_descriptors/full_neuronal_* and cell_class_weights/full_neuronal_* that the descriptors and fine stages write
# (the merged graph's node_descriptors.parquet sits inside graph_full_neuronal), with the slice stage's graph_neuronal,
# which reads the table too, named apart. It also lists the two expression tables of the descriptors stage,
# brain_expression/gene_expression_for_descriptors.parquet and class_expression_for_weights.parquet, which
# experiments/write_expression_tables.py builds from the merged graph and its per-node tables: their paths do not hold
# the key, so the preflight does not watch them, but the first is their step's marker and the script refuses to
# overwrite either, so a rerun left with them would keep tables describing the deleted per-node tables
# (docs/data_layer_rebuild.md records that the build of 12 November 2026 deleted them by hand for this reason). Until
# 6 December 2026 the list named the six graphs alone, so after a deletion by it the preflight refused the next run on
# the outputs it left and the expression tables were kept.
#
# The extraction reads the cut-down human subset rather than the 709,658,292-byte release, which gives byte-identical
# records (tests/test_brenda_human_subset.py holds that property; decision 9.88, 1 November 2026).
if [ "$stage" = "brenda" ]; then
  brenda_subset="data/brenda/brenda_2026_1_human_regulation_subset.json.gz"
  split_graph="$processed/graph_full_neuronal_split"
  derived_table="configs/brenda_metabolite_enzyme_regulation.csv"
  table_before="$processed/brenda_metabolite_enzyme_regulation_before_regeneration.csv"
  for required in "$brenda_subset" "$split_graph/nodes.parquet"; do
    [ -e "$required" ] || {
      echo "rebuild: the brenda stage needs $required. Run the graphs stage first; if the subset is missing, the owner" >&2
      echo "         supplies the BRENDA release and experiments/make_brenda_human_subset.py cuts it down (decision 9.88)." >&2
      exit 1
    }
  done
  cp "$derived_table" "$table_before"
  step "$processed/brenda_regulation_records.csv" "BRENDA regulation records from the human subset" \
    python experiments/extract_brenda_enzyme_regulation.py "$brenda_subset" --output "$processed/brenda_regulation_records.csv"
  # not a step: its output is a committed table, which always exists, so the skip rule would never run it. PYTHONPATH=.
  # because the mapper imports experiments.extract_brenda_enzyme_regulation; without it the stage failed on its first run
  # (4 November 2026) with "No module named 'experiments'"
  echo "building the derived BRENDA table from $split_graph"
  PYTHONPATH=. python experiments/map_brenda_regulation_to_graph.py \
    --regulation-records "$processed/brenda_regulation_records.csv" --graph-dir "$split_graph" \
    --output "$derived_table" --summary docs/generated/brenda_regulation_mapping.json \
    --no-inhibition-output configs/brenda_metabolite_enzyme_no_inhibition.csv \
    --no-activation-output configs/brenda_metabolite_enzyme_no_activation.csv \
    --compare-with "$table_before" > "$log_directory/brenda_metabolite_enzyme_regulation.log" 2>&1 || {
      echo "FAILED   the derived BRENDA table; see $log_directory/brenda_metabolite_enzyme_regulation.log" >&2
      exit 1
    }
  if cmp -s "$derived_table" "$table_before"; then
    echo "the derived BRENDA table is unchanged; the neuronal graph already describes it and nothing below it needs rebuilding"
  else
    cat <<DOWNSTREAM
the derived BRENDA table CHANGED. The copy taken before this stage is $table_before.
experiments/build_neuronal_graph_variant.py read the old table, so the neuronal graph, every graph built from it and
their per-node tables describe it, and the preflight refuses the next run while any of them is older than the table.
The two expression tables experiments/write_expression_tables.py builds from those per-node tables describe it too,
and their step is skipped while they exist. Delete them all:
  rm -rf $processed/graph_full_neuronal $processed/graph_full_neuronal_split \\
         $processed/graph_full_neuronal_split_binders $processed/graph_full_neuronal_split_binders_drugs \\
         $processed/graph_full_neuronal_split_binders_drugs_v4 $processed/graph_full_neuronal_split_binders_drugs_v4_enzymes \\
         $processed/graph_full_neuronal_split_binders_drugs_v5 \\
         $processed/node_descriptors/full_neuronal_* $processed/cell_class_weights/full_neuronal_* \\
         $processed/brain_expression/gene_expression_for_descriptors.parquet $processed/brain_expression/class_expression_for_weights.parquet
and rerun, of these stages, each that had been run, in this order: the graphs stage (the graphs), the descriptors stage
(the per-node tables and the expression tables) and the fine stage (the v5 drug graph and its per-node tables), which
rebuild them on the new table:
  bash scripts/rebuild_data_layer.sh
  bash scripts/rebuild_data_layer.sh descriptors
  bash scripts/rebuild_data_layer.sh fine
A slice graph $processed/graph_neuronal, if the slice stage built one, read the old table too; delete it, and rerun
that stage if the slice is wanted:
  rm -rf $processed/graph_neuronal
  bash scripts/rebuild_data_layer.sh slice
Then commit the regenerated table, regenerate the generated pages and run the suite. Decision 9.88 owes the owner the
count of absence rows that also exist as edges; docs/generated/brenda_regulation_mapping.json holds it.
DOWNSTREAM
  fi
fi

# --- what the build left out, and why (the owner, 4 December 2026) -------------------------------------------------
# "can you please add to the build a step that identifies how many of which things get excluded for what reasons?"
# experiments/report_build_exclusions.py reads the summaries the steps above wrote (and the committed configs that
# decide admission) and writes docs/generated/build_exclusions.md and $processed/build_exclusions.json: stage by stage,
# what was left out, how many, and the reason the code records. It runs after every stage, not as a step: the skip
# rule would keep the page of an earlier run. An output of a stage this run did not build, or that is absent for any
# other reason, makes its section say "not built in this run", so a missing input never fails the rebuild; a crash of
# the report itself does, as the brenda stage's mapper does.
echo "building the report of what the build left out (docs/generated/build_exclusions.md)"
python experiments/report_build_exclusions.py --processed-dir "$processed" > "$log_directory/build_exclusions.log" 2>&1 || {
  echo "FAILED   the report of what the build left out; see $log_directory/build_exclusions.log" >&2
  exit 1
}

echo "done: $stage"
