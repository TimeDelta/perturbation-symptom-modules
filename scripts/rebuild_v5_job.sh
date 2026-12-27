#!/usr/bin/env bash
# The v5 data-layer rebuild as one resumable job, in the order its stages need (written 6 December 2026):
#
#   1. graphs        bash scripts/rebuild_data_layer.sh graphs: the shared steps, the base graph through the split
#                    graph on the committed BRENDA table, the v3 and v4 tables and drug graphs
#   2. brenda        bash scripts/rebuild_data_layer.sh brenda: regenerates configs/brenda_metabolite_enzyme_regulation.csv
#                    from the split graph stage 1 built (decision 9.88)
#   3. delete        deletes the graphs built on the old table, the per-node tables of those graphs and the two
#                    expression tables built from them (below)
#   4. graphs again  the graphs stage on the regenerated table
#   5. descriptors   bash scripts/rebuild_data_layer.sh descriptors: node descriptors and cell-class weights
#   6. fine          bash scripts/rebuild_data_layer.sh fine: the v5 tables on the fine constructs, once
#   then             bash scripts/take_item37b_counts.sh: item 37b's counts on the seven graphs the job built, each
#                    counted alone (added 12 December 2026; below). It is a step, not a numbered stage, and it gates
#                    nothing: a failure is logged and the job writes its done marker all the same
#
# Why stage 3 deletes unconditionally. The brenda stage prints what to delete only when the table's content changed, but
# experiments/map_brenda_regulation_to_graph.py writes the table on every run, so its modification time is always newer
# than the graphs stage 1 built, and the preflight that opens every stage (experiments/check_rebuild_inputs.py) compares
# modification times only: it would refuse stage 4 on any output holding "neuronal" that is older than the table,
# changed or not. So stage 3 deletes, whatever the table's content, the outputs of the graphs, descriptors and fine
# stages that the brenda stage's message lists (since 6 December 2026 every one whose path holds "neuronal", and the
# two expression tables built from them; until then the message left out the last three sets below): the six graphs
# graph_full_neuronal, graph_full_neuronal_split, graph_full_neuronal_split_binders and its drugs, drugs_v4 and
# drugs_v4_enzymes variants; the v5 drug graph graph_full_neuronal_split_binders_drugs_v5 (the fine stage's, present
# when an earlier build left one on the disk); the per-node tables of the neuronal graphs,
# data/processed/node_descriptors/full_neuronal_* (the brain-expression descriptors) and
# data/processed/cell_class_weights/full_neuronal_* (the cell-class weights), which the descriptors stage writes again
# in stage 5; and the two expression tables experiments/write_expression_tables.py builds from those per-node tables,
# data/processed/brain_expression/gene_expression_for_descriptors.parquet and class_expression_for_weights.parquet,
# which stage 5 also writes again (their paths do not hold "neuronal", so the preflight would not refuse on them, but
# the skip rule would keep them). It does not delete the protein embeddings, the protein and complex descriptors, or
# anything the slice stage builds: a slice graph data/processed/graph_neuronal on the disk also reads the BRENDA table
# (the brenda stage's message names it apart), so stage 4's preflight refuses on it, the job stops with its failed
# marker, and a person decides. Stage 3 has its own marker, written once the deletion is done, so a relaunch never
# deletes again once stage 4 has started.
#
# The counts of item 37b, after the last stage. Item 37b's counts (`[P 2]` of docs/preregistration.md) are taken on the
# graphs this job built, with no "before" build: once stage 6 has ended, whether it ran or was skipped, the job runs
# scripts/take_item37b_counts.sh on data/processed, which counts each of the seven graphs of graphs_on_the_old_table
# below alone, with experiments/compare_expression_rebuild.py --graph: the six that stage 4 builds on the regenerated
# BRENDA table and the v5 compound graph, graph_full_neuronal_split_binders_drugs_v5, which stage 6 builds. Each count
# gives the gene nodes by their brain_expressed value (expressed, not expressed, unknown), the pores and the catalysts
# the graph holds, and each drug's mechanism targets at a brain site against a plasma site, the last on the four
# compound graphs, which hold drug entry nodes. The counts do not isolate 37b's change: they count what the final graphs
# hold. The step writes runs/rebuild/v5/counts_37b/ (a record per graph and summary.tsv), logs to
# runs/rebuild/v5/counts_37b.log, and writes the marker runs/rebuild/v5/counts_37b.done once every graph is counted.
# It does not run once that marker exists; delete the marker to take the counts again. The step was written on
# 7 December 2026 to compare a build of main from before 37b with this job's stage-1 graphs, right after stage 1 and
# before stage 3 deleted them (the owner, 7 December 2026: "option a"), and was on main in that form, reading the before
# build from the job's first argument, from 9 to 12 December 2026. It was reworked to count the final graphs alone after
# the owner's ruling of 9 December 2026 ("Count on v5 only"; decision 9.171 (3)); the rework landed on 12 December 2026,
# and the job has taken no argument since.
#
# Why a failure does not stop the job. The counts disclose what the final graphs hold, for the owner to read; nothing
# waits on them (item 37b: "the code is committable before them"), and no registered rule makes them a gate of the
# rebuild. So a failed count is logged, on the job's output and in the step's log, and the job writes its done marker
# all the same. The harness does not relaunch a done job, so the counts are taken again by running the job again, which
# skips every stage by its marker and runs the step, whose marker is missing.
#
# Markers. Each stage writes runs/rebuild/v5/<n>_<stage>.done when it ends with status 0 and logs to
# runs/rebuild/v5/<n>_<stage>.log; a stage whose marker exists is skipped, so a relaunch continues where the job stopped
# (each stage of scripts/rebuild_data_layer.sh also skips a step whose output exists). The job writes
# runs/jobs/rebuild_v5.done when every stage is done and the count step has ended, and runs/jobs/rebuild_v5.failed,
# naming the stage and its exit status, when one fails; the harness never relaunches a failed job. Both are removed
# when the job starts, so that a marker an earlier run left never stands for this one: docs/job_harness.md counts a
# registered job as active only while it is running or unfinished with neither marker. runs/ is not in git. The count
# step after stage 6 has its own marker, runs/rebuild/v5/counts_37b.done, written only when it counted every graph; a
# failure writes none and stops nothing, and the job writes runs/jobs/rebuild_v5.done after the step whatever its
# result, so the job's markers do not depend on it. A stage that fails ends the job before the step, which then takes no
# count.
#
# The build tables that still sit in docs/. The owner ruled on 20 November 2026 that the tables a build reads move from
# docs/ to configs/ "at the next data-layer rebuild" (phase 3 of configs/moved_paths.json), because a moved file has a
# new modification time and the preflight would call every build on the disk stale. The rebuild behind release v0.5
# (15 December 2026) ran without the move, since nothing named it here. So the job refuses to start a new rebuild, one
# with no stage 1 marker, while phase 3 has files to move: move them first with
#   PYTHONPATH=. python experiments/move_documents.py --phase 3 --apply
# then regenerate the pages, run the suite, commit and push (CLAUDE.md, Documents and Pushing), and start the job.
# REBUILD_BEFORE_THE_MOVE=1 starts it anyway. A relaunch of a rebuild already under way is not refused.
#
# DRY_RUN=1 bash scripts/rebuild_v5_job.sh prints the stages in order, each with its command, its marker and whether it
# would run or be skipped, then the count step with its command, its marker and whether it would run, and runs nothing,
# creates nothing and deletes nothing.
#
# What the stages query, for the owner to read before the go-ahead. First, the fetches every stage shares. Each stage
# of scripts/rebuild_data_layer.sh begins with scripts/fetch_raw_sources.sh, which downloads the pinned files of
# docs/data_sources.md from their providers and skips each one already on the disk, but whose two page fetchers,
# experiments/fetch_sfari_mouse_models.py (SFARI Gene's gene list, and the pages its manifest does not pin) and
# experiments/fetch_chembl_rat_behaviour.py (ChEMBL's web service), query their sites in every stage. Then come the
# shared fetch steps its header lists, each run only while its output is missing, so on a fresh disk stage 1 runs them
# and the later stages find them done: experiments/fetch_chembl_drug_targets.py (ChEMBL and UniChem),
# experiments/fetch_node_descriptor_sources.py (UniProt, Gene Ontology, hp-base.owl and ChEBI),
# experiments/fetch_reactome_pathways.py (Reactome's ContentService, past reactome.org's robots rule on the owner's
# go-ahead of 6 December 2026; CLAUDE.md, Reading sources), experiments/fetch_plasma_binder_annotations.py and
# experiments/fetch_organelle_channel_annotations.py (UniProt), experiments/fetch_fraction_unbound_database.py
# (figshare), experiments/fetch_onsides_identifier_bridge.py (RxNav, UniChem and ChEMBL) and the gene identifier map,
# mechanistic_pathway_learning.evidence.gene_identifier_map (HGNC). The graphs stage (stage 1; stage 4 finds its
# marker) and the fine stage (stage 6) each run experiments/fetch_icite_species.py (NIH iCite) once, and the
# descriptors stage (stage 5) runs scripts/fetch_raw_sources.sh --with-cellxgene, which adds the CELLxGENE brain atlas
# files (9.63 GB). The count step after stage 6 queries nothing: it reads the graphs on the disk.
#
# Then the queries this wiring bears on. ClinicalTrials.gov's /api/v2/studies, which the site's robots file disallows
# for every reader; the owner allowed the trial fetchers' queries of /api/ on 6 December 2026, with the go-ahead to
# register and start this job (CLAUDE.md, Reading sources; decision 9.92). Stage 1 (the graphs stage) runs
# experiments/fetch_clinicaltrials_adverse_events.py for the drugs of the v4 table, and stage 6 (fine) runs it for the
# drugs of the v5 table, then experiments/fetch_clinicaltrials_outcomes.py for the same drugs; each queries every drug
# its cache under data/raw does not hold yet, which on a fresh disk is every drug. Stage 4 reruns the graphs stage and
# finds stage 1's trial output built, so it queries nothing there. openFDA's drug labels (api.fda.gov/drug/label.json),
# for the protein-binding sentences the carrier tables are read from: experiments/fetch_fda_label_protein_binding.py
# runs among the steps every stage shares, for the drugs of the v3 and v4 tables (so in stage 1 on a fresh disk), and in
# stage 6 for the drugs of the v5 table. openFDA's adverse-event endpoint (api.fda.gov/drug/event.json) is queried by
# the FAERS steps of stages 1 and 6.
#
# A disk holding an earlier build. Every step of scripts/rebuild_data_layer.sh is skipped while its output exists, and
# stage 3 deletes only what the brenda stage's message lists, so the outputs below, which the wiring of 6 December 2026
# changes and the message does not list, would be kept from an earlier build, and the new flags and steps would not
# reach them. The job does not delete them; on such a disk, delete them before starting it:
#   rm -f data/processed/label_selection/better_v2_full_v5.parquet \
#     data/processed/label_selection/better_v2_full_v5.summary.json \
#     data/processed/label_selection/better_v2_full_v5_placebo_negative.parquet \
#     data/processed/label_selection/better_v2_full_v5_placebo_negative.summary.json
#   rm -rf data/processed/phenopacket_store_v5 data/processed/clinical_trial_outcomes
# The two v5 label selections, because their steps now pass (c)'s statin flags and (a)'s Phenopacket flags of decision
# 9.92; the Phenopacket counts, because no rebuild step wrote phenopacket_store_v5 before 6 December 2026, so one on the
# disk was built by hand, with whatever graph, crosswalk, rule and ages that run used; and the trial outcome reports,
# which until this wiring were built for the drugs of evidence_full_v4 and are now built for those of evidence_full_v5
# (the per-drug cache under data/raw/clinicaltrials_outcomes is kept, and only the drugs it does not hold are queried).
# The v5 drug graph, which now reads the v5 carrier table, and the two brain-expression tables are deleted by stage 3;
# the v5 carrier table and its label fetch (configs/drug_plasma_carriers_v5.csv and the marker
# data/raw/fda_labels/.complete_v5) are new, so no earlier build left them.
#
# What this script does not do. It never commits and never pushes. The files the stages write into the tree (the
# regenerated BRENDA tables and docs/generated/brenda_regulation_mapping.json from stage 2; the v5 carrier table
# configs/drug_plasma_carriers_v5.csv and its page from stage 6; docs/generated/build_exclusions.md, which every stage
# rewrites; the generated page of the trial outcome step) are committed by a session afterwards, which also registers
# the new generated pages, runs the page generators and the suite (CLAUDE.md, Documents and Pushing). It is not
# registered yet. The owner's go-ahead of 6 December 2026 ("1 go ahead") lets a session register it with
# scripts/resume_jobs.sh and start it once the held branches of docs/drafts/v5_blockers_for_the_owner_2026-12-06.md
# (section 1, item 2) have landed; the harness's own check-ins still wait for the owner before a next stage ("starting
# no next stage without the owner's go-ahead in their own message", docs/job_harness.md). The registration is one
# simple command, as the harness requires, with no argument:
#   bash scripts/resume_jobs.sh --register rebuild_v5 "bash scripts/rebuild_v5_job.sh" \
#     runs/jobs/rebuild_v5.done runs/jobs/rebuild_v5.failed \
#     "v5 rebuild: graphs, brenda, delete, graphs, descriptors, fine, item 37b counts"
# The job refuses an argument and writes its failed marker saying so, so that a registration with an argument (such as
# the before build the count step read until 12 December 2026) stops at once and is not relaunched at every check-in.
# The session that registers it enables the check-in routines bound to itself (docs/job_harness.md). Commit the code it
# runs before starting it, and never edit this script, scripts/take_item37b_counts.sh or scripts/rebuild_data_layer.sh
# while it runs (CLAUDE.md, Jobs).
set -uo pipefail
repository_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repository_root"

dry_run="${DRY_RUN:-0}"
stage_directory="runs/rebuild/v5"
done_marker="runs/jobs/rebuild_v5.done"
failed_marker="runs/jobs/rebuild_v5.failed"
processed="data/processed"

# The job takes no argument (header, "The counts of item 37b" and the registration): one is refused, and outside a dry
# run a done marker an earlier run left is removed, since scripts/resume_jobs.sh reads the done marker first and would
# report the refused run as done, and the failed marker says why, so that the harness does not relaunch the job at
# every check-in
if [ "$#" -gt 0 ]; then
  echo "FAILED   scripts/rebuild_v5_job.sh takes no argument (given: $*); register it as \"bash scripts/rebuild_v5_job.sh\"" >&2
  if [ "$dry_run" != "1" ]; then
    mkdir -p runs/jobs
    rm -f "$done_marker"
    printf 'refused at %s: the job takes no argument (given: %s); nothing was run\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*" > "$failed_marker"
  fi
  exit 64
fi

# The number of build tables phase 3 of configs/moved_paths.json has still to move (header, "The build tables")
build_tables_to_move=0
if [ -e configs/moved_paths.json ]; then
  build_tables_to_move="$(python -c 'import json; print(sum(entry["phase"] == 3 for entry in json.load(open("configs/moved_paths.json"))["planned"]))')" \
    || { echo "FAILED   configs/moved_paths.json cannot be read" >&2; exit 65; }
fi
if [ "$build_tables_to_move" -gt 0 ] && [ ! -e "$stage_directory/1_graphs.done" ] && [ "${REBUILD_BEFORE_THE_MOVE:-0}" != "1" ]; then
  move_first="$build_tables_to_move build tables still sit in docs/; move them to configs/ before a new rebuild: PYTHONPATH=. python experiments/move_documents.py --phase 3 --apply (or set REBUILD_BEFORE_THE_MOVE=1)"
  if [ "$dry_run" = "1" ]; then
    echo "DRY_RUN: the job would REFUSE to start: $move_first"
  else
    echo "FAILED   $move_first" >&2
    mkdir -p runs/jobs
    rm -f "$done_marker"
    printf 'refused at %s: %s; nothing was run\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$move_first" > "$failed_marker"
    exit 65
  fi
fi

# The graphs the brenda stage lists for deletion when its table changes; delete_the_graphs_on_the_old_table also
# deletes the per-node tables and the two expression tables the list names (expression_tables_on_the_old_table). Stages 4
# and 6 build the seven graphs again, and the count step after stage 6 counts them (the default list of
# scripts/take_item37b_counts.sh, held to this one by tests/test_rebuild_v5_job_item37b_counts.py)
graphs_on_the_old_table=(
  "$processed/graph_full_neuronal"
  "$processed/graph_full_neuronal_split"
  "$processed/graph_full_neuronal_split_binders"
  "$processed/graph_full_neuronal_split_binders_drugs"
  "$processed/graph_full_neuronal_split_binders_drugs_v4"
  "$processed/graph_full_neuronal_split_binders_drugs_v4_enzymes"
  "$processed/graph_full_neuronal_split_binders_drugs_v5"
)
expression_tables_on_the_old_table=(
  "$processed/brain_expression/gene_expression_for_descriptors.parquet"
  "$processed/brain_expression/class_expression_for_weights.parquet"
)

delete_the_graphs_on_the_old_table() {
  rm -rf -- "${graphs_on_the_old_table[@]}" || return 1
  rm -f -- "$processed"/node_descriptors/full_neuronal_* "$processed"/cell_class_weights/full_neuronal_* || return 1
  rm -f -- "${expression_tables_on_the_old_table[@]}" || return 1
  echo "deleted: ${graphs_on_the_old_table[*]} $processed/node_descriptors/full_neuronal_* $processed/cell_class_weights/full_neuronal_* ${expression_tables_on_the_old_table[*]}"
}

# name | command; the stage number orders the markers
stages=(
  "graphs|bash scripts/rebuild_data_layer.sh graphs"
  "brenda|bash scripts/rebuild_data_layer.sh brenda"
  "delete|delete_the_graphs_on_the_old_table"
  "graphs_again|bash scripts/rebuild_data_layer.sh graphs"
  "descriptors|bash scripts/rebuild_data_layer.sh descriptors"
  "fine|bash scripts/rebuild_data_layer.sh fine"
)

# Item 37b's counts, the step after stage 6 (header, "The counts of item 37b"): its output, log and marker
counts_37b_directory="$stage_directory/counts_37b"
counts_37b_log="$stage_directory/counts_37b.log"
counts_37b_marker="$stage_directory/counts_37b.done"
counts_37b_command="bash scripts/take_item37b_counts.sh $processed $counts_37b_directory"

# The count step. It never stops the job: the counts gate nothing (header, "Why a failure does not stop the job"), so a
# failure is logged and the function returns 0 either way
take_the_item37b_counts() {
  local status
  if [ -e "$counts_37b_marker" ]; then
    echo "skipped  item 37b counts: $counts_37b_marker exists"
    return 0
  fi
  echo "running  item 37b counts: $counts_37b_command; log $counts_37b_log"
  bash scripts/take_item37b_counts.sh "$processed" "$counts_37b_directory" > "$counts_37b_log" 2>&1
  status=$?
  if [ "$status" -eq 0 ]; then
    date -u +%Y-%m-%dT%H:%M:%SZ > "$counts_37b_marker"
    echo "done     item 37b counts: $counts_37b_directory/summary.tsv"
  else
    echo "FAILED   item 37b counts, exit $status; the job still writes its done marker, since the counts gate nothing; see $counts_37b_log" >&2
  fi
  return 0
}

if [ "$dry_run" = "1" ]; then
  echo "DRY_RUN: the stages of the v5 rebuild in order; nothing is run, created or deleted"
  number=0
  for entry in "${stages[@]}"; do
    number=$((number + 1))
    name="${entry%%|*}"
    command="${entry#*|}"
    marker="$stage_directory/${number}_${name}.done"
    if [ -e "$marker" ]; then state="would be SKIPPED (marker exists)"; else state="would run"; fi
    echo "  $number. $name: $command"
    echo "       marker $marker, log $stage_directory/${number}_${name}.log: $state"
    if [ "$name" = "delete" ]; then
      echo "       deletes: ${graphs_on_the_old_table[*]}"
      echo "                $processed/node_descriptors/full_neuronal_* $processed/cell_class_weights/full_neuronal_*"
      echo "                ${expression_tables_on_the_old_table[*]}"
    fi
  done
  if [ -e "$counts_37b_marker" ]; then state="would be SKIPPED (marker exists)"; else state="would run"; fi
  echo "  then item 37b counts: $counts_37b_command"
  echo "       marker $counts_37b_marker, log $counts_37b_log: $state; a failure stops nothing"
  echo "       counts: ${graphs_on_the_old_table[*]}"
  echo "  then: $done_marker once every stage is done and the count step has ended, or $failed_marker naming the stage that failed"
  exit 0
fi

mkdir -p "$stage_directory" runs/jobs
rm -f "$done_marker" "$failed_marker"
number=0
for entry in "${stages[@]}"; do
  number=$((number + 1))
  name="${entry%%|*}"
  command="${entry#*|}"
  marker="$stage_directory/${number}_${name}.done"
  log="$stage_directory/${number}_${name}.log"
  if [ -e "$marker" ]; then
    echo "skipped  stage $number ($name): $marker exists"
  else
    echo "running  stage $number ($name): $command; log $log"
    # the command is one of the fixed entries above, split on spaces; the delete stage is the function of this script
    $command > "$log" 2>&1
    status=$?
    if [ "$status" -ne 0 ]; then
      printf 'stage %s (%s) exited %s at %s; see %s\n' "$number" "$name" "$status" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$log" > "$failed_marker"
      echo "FAILED   stage $number ($name), exit $status; see $log" >&2
      exit "$status"
    fi
    date -u +%Y-%m-%dT%H:%M:%SZ > "$marker"
  fi
done
# item 37b's counts, on the graphs the stages built (or found built); the done marker does not wait on their result
take_the_item37b_counts
date -u +%Y-%m-%dT%H:%M:%SZ > "$done_marker"
echo "done: every stage of the v5 rebuild"
