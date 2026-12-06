#!/usr/bin/env bash
# The v5 data-layer rebuild as one resumable job, in the order its stages need (written 6 December 2026):
#
#   1. graphs        bash scripts/rebuild_data_layer.sh graphs: the shared steps, the base graph through the split
#                    graph on the committed BRENDA table, the v3 and v4 tables and drug graphs
#   2. brenda        bash scripts/rebuild_data_layer.sh brenda: regenerates configs/brenda_metabolite_enzyme_regulation.csv
#                    from the split graph stage 1 built (decision 9.88)
#   3. delete        deletes the graphs built on the old table, and the per-node tables of those graphs (below)
#   4. graphs again  the graphs stage on the regenerated table
#   5. descriptors   bash scripts/rebuild_data_layer.sh descriptors: node descriptors and cell-class weights
#   6. fine          bash scripts/rebuild_data_layer.sh fine: the v5 tables on the fine constructs, once
#
# Why stage 3 deletes unconditionally. The brenda stage prints what to delete only when the table's content changed, but
# experiments/map_brenda_regulation_to_graph.py writes the table on every run, so its modification time is always newer
# than the graphs stage 1 built, and the preflight that opens every stage (experiments/check_rebuild_inputs.py) compares
# modification times only: it would refuse stage 4 on any output holding "neuronal" that is older than the table,
# changed or not. So stage 3 deletes, whatever the table's content, the outputs of the graphs, descriptors and fine
# stages that the brenda stage's message lists (since 6 December 2026 every one whose path holds "neuronal"; until then
# the message left out the last two sets below): the six graphs graph_full_neuronal, graph_full_neuronal_split,
# graph_full_neuronal_split_binders and its drugs, drugs_v4 and drugs_v4_enzymes variants; the v5 drug graph
# graph_full_neuronal_split_binders_drugs_v5 (the fine stage's, present when an earlier build left one on the disk);
# and the per-node tables of the neuronal graphs, data/processed/node_descriptors/full_neuronal_* (the brain-expression
# descriptors) and data/processed/cell_class_weights/full_neuronal_* (the cell-class weights), which the descriptors
# stage writes again in stage 5. It does not delete the protein embeddings, the protein and complex descriptors, or
# anything the slice stage builds: a slice graph data/processed/graph_neuronal on the disk also reads the BRENDA table
# (the brenda stage's message names it apart), so stage 4's preflight refuses on it, the job stops with its failed
# marker, and a person decides. Stage 3 has its own marker, written once the deletion is done, so a relaunch never
# deletes again once stage 4 has started.
#
# Markers. Each stage writes runs/rebuild/v5/<n>_<stage>.done when it ends with status 0 and logs to
# runs/rebuild/v5/<n>_<stage>.log; a stage whose marker exists is skipped, so a relaunch continues where the job stopped
# (each stage of scripts/rebuild_data_layer.sh also skips a step whose output exists). The job writes
# runs/jobs/rebuild_v5.done when every stage is done, and runs/jobs/rebuild_v5.failed, naming the stage and its exit
# status, when one fails; the harness never relaunches a failed job. Both are removed when the job starts, as
# runs/fetch_raw_sources_job.sh does. runs/ is not in git.
#
# DRY_RUN=1 bash scripts/rebuild_v5_job.sh prints the stages in order, each with its command, its marker and whether it
# would run or be skipped, and runs nothing, creates nothing and deletes nothing.
#
# What the stages query, for the owner to read before the go-ahead. ClinicalTrials.gov's /api/v2/studies, which the
# site's robots file disallows for every reader; whether the trial fetchers may keep querying /api/ is a question
# decision 9.92 leaves to the owner, so starting this job is also an answer to it. Stage 1 (the graphs stage) runs
# experiments/fetch_clinicaltrials_adverse_events.py for the drugs of the v4 table, and stage 6 (fine) runs it for the
# drugs of the v5 table, then experiments/fetch_clinicaltrials_outcomes.py for the same drugs; each queries every drug
# its cache under data/raw does not hold yet, which on a fresh disk is every drug. Stage 4 reruns the graphs stage and
# finds stage 1's trial output built, so it queries nothing there. openFDA's drug labels (api.fda.gov/drug/label.json),
# for the protein-binding sentences the carrier tables are read from: experiments/fetch_fda_label_protein_binding.py
# runs among the steps every stage shares, for the drugs of the v3 and v4 tables (so in stage 1 on a fresh disk), and in
# stage 6 for the drugs of the v5 table. openFDA's adverse-event endpoint (api.fda.gov/drug/event.json) is queried by
# the FAERS steps of stages 1 and 6.
#
# What this script does not do. It never commits and never pushes. The files the stages write into the tree (the
# regenerated BRENDA tables and docs/generated/brenda_regulation_mapping.json from stage 2; the v5 carrier table
# configs/drug_plasma_carriers_v5.csv and its page from stage 6; docs/generated/build_exclusions.md, which every stage
# rewrites; the generated page of the trial outcome step) are committed by a session afterwards, which also registers
# the new generated pages, runs the page generators and the suite (CLAUDE.md, Documents and Pushing). It is not
# registered: registering it with scripts/resume_jobs.sh and starting it wait for the owner's go-ahead, as the harness's
# own check-ins wait for it before a next stage ("starting no next stage without the owner's go-ahead in their own
# message", docs/job_harness.md). Once the owner agrees, the registration is one simple command, as the harness requires:
#   bash scripts/resume_jobs.sh --register rebuild_v5 "bash scripts/rebuild_v5_job.sh" runs/jobs/rebuild_v5.done \
#     runs/jobs/rebuild_v5.failed "v5 rebuild: graphs, brenda, delete, graphs, descriptors, fine"
# and the session that registers it enables the check-in routines bound to itself (docs/job_harness.md). Commit the code
# it runs before starting it, and never edit this script or scripts/rebuild_data_layer.sh while it runs (CLAUDE.md, Jobs).
set -uo pipefail
repository_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repository_root"

dry_run="${DRY_RUN:-0}"
stage_directory="runs/rebuild/v5"
done_marker="runs/jobs/rebuild_v5.done"
failed_marker="runs/jobs/rebuild_v5.failed"
processed="data/processed"

# The graphs the brenda stage lists for deletion when its table changes; delete_the_graphs_on_the_old_table also
# deletes the per-node tables the list names
graphs_on_the_old_table=(
  "$processed/graph_full_neuronal"
  "$processed/graph_full_neuronal_split"
  "$processed/graph_full_neuronal_split_binders"
  "$processed/graph_full_neuronal_split_binders_drugs"
  "$processed/graph_full_neuronal_split_binders_drugs_v4"
  "$processed/graph_full_neuronal_split_binders_drugs_v4_enzymes"
  "$processed/graph_full_neuronal_split_binders_drugs_v5"
)

delete_the_graphs_on_the_old_table() {
  rm -rf -- "${graphs_on_the_old_table[@]}" || return 1
  rm -f -- "$processed"/node_descriptors/full_neuronal_* "$processed"/cell_class_weights/full_neuronal_* || return 1
  echo "deleted: ${graphs_on_the_old_table[*]} $processed/node_descriptors/full_neuronal_* $processed/cell_class_weights/full_neuronal_*"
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
    fi
  done
  echo "  then: $done_marker when every stage is done, or $failed_marker naming the stage that failed"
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
    continue
  fi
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
done
date -u +%Y-%m-%dT%H:%M:%SZ > "$done_marker"
echo "done: every stage of the v5 rebuild"
