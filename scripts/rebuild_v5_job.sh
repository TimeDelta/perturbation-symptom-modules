#!/usr/bin/env bash
# The v5 data-layer rebuild as one resumable job, in the order its stages need (written 6 December 2026):
#
#   1. graphs        bash scripts/rebuild_data_layer.sh graphs: the shared steps, the base graph through the split
#                    graph on the committed BRENDA table, the v3 and v4 tables and drug graphs
#   then             bash scripts/take_item37b_counts.sh: item 37b's before-and-after counts on the graphs stage 1
#                    built, before stage 3 deletes them (added 7 December 2026; below). It is a step, not a numbered
#                    stage, and it gates nothing: a skip or a failure is logged and the job goes on to stage 2
#   2. brenda        bash scripts/rebuild_data_layer.sh brenda: regenerates configs/brenda_metabolite_enzyme_regulation.csv
#                    from the split graph stage 1 built (decision 9.88)
#   3. delete        deletes the graphs built on the old table, the per-node tables of those graphs and the two
#                    expression tables built from them (below)
#   4. graphs again  the graphs stage on the regenerated table
#   5. descriptors   bash scripts/rebuild_data_layer.sh descriptors: node descriptors and cell-class weights
#   6. fine          bash scripts/rebuild_data_layer.sh fine: the v5 tables on the fine constructs, once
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
# The counts of item 37b, between stage 1 and stage 3 (the owner, 7 December 2026, choosing "option a" for which graphs
# item 37b's "before" build is compared with). Item 37b's before-and-after counts (`[P 2]` of docs/preregistration.md:
# the gene nodes whose brain_expressed flag changes, the pores and catalysts, and the mechanism targets moving from a
# plasma to a brain site, as experiments/compare_expression_rebuild.py takes them) compare a build of the code before
# 37b with one after it. This job's final graphs would mix 37b with the BRENDA regeneration, because stage 3 deletes
# the graphs stage 1 built on the committed table and stage 4 builds them again on the regenerated one; its stage-1
# graphs, like the before build's, are built on the committed table. So right after stage 1, whether stage 1 ran or was
# skipped, the job runs scripts/take_item37b_counts.sh on the six graphs stage 1 builds, with the before build as its
# before and data/processed as its after. It writes runs/rebuild/v5/counts_37b/ (a record per graph and summary.tsv),
# logs to runs/rebuild/v5/1b_counts_37b.log, and writes the marker runs/rebuild/v5/1b_counts_37b.done once every
# graph is compared. It does not run once that marker exists, nor once stage 3's marker exists, the graphs it compares
# being gone then; delete its marker to take the counts again before stage 3.
#
# The before build is the job's first argument, else the environment variable BEFORE_37B_BUILD_DIR: a directory laid
# out as data/processed is, holding the graphs of a build of the code before 37b (by the option chosen, the graphs and
# fine stages of scripts/rebuild_data_layer.sh, run where they write a data/processed other than this one). Register
# the job with the argument: the harness relaunches a job from its command line alone (scripts/resume_jobs.sh), so a
# variable set in the session that registered it is gone at the first relaunch. With neither, with a path that is not a
# directory, or with this job's own data/processed, the step logs that it skipped and the job goes on; the counts can
# then not be taken from this job's stage-1 graphs, since stage 3 deletes them.
#
# Why a skip or a failure does not stop the job. The counts disclose what 37b changed, for the owner to read; nothing
# waits on them (item 37b: "the code is committable before them"), and no registered rule makes them a gate of the
# rebuild. So a failed count is logged, on the job's output and in the step's log, and the job goes on to stage 2; a
# relaunch before stage 3 tries again.
#
# What the step cannot count. The question put to the owner said the third count, the mechanism targets moving from a
# plasma to a brain site, reads the v5 compound graph, graph_full_neuronal_split_binders_drugs_v5. The fine stage builds
# that graph, and this job runs the fine stage as stage 6, after stage 3, so among the job's stage-1 graphs it does not
# exist: the third count on the v5 compound graph cannot be taken on stage-1 outputs, which the option chosen assumed it
# could. The step gives the third count on the three compound graphs stage 1 does build (on the v3 table, the v4 table,
# and the v4 table with clearance edges), each record named by its graph, and summary.tsv carries a not_taken row for
# the v5 graph. How the v5 count is taken is left to the owner; the stage order of this job is unchanged.
#
# Markers. Each stage writes runs/rebuild/v5/<n>_<stage>.done when it ends with status 0 and logs to
# runs/rebuild/v5/<n>_<stage>.log; a stage whose marker exists is skipped, so a relaunch continues where the job stopped
# (each stage of scripts/rebuild_data_layer.sh also skips a step whose output exists). The job writes
# runs/jobs/rebuild_v5.done when every stage is done, and runs/jobs/rebuild_v5.failed, naming the stage and its exit
# status, when one fails; the harness never relaunches a failed job. Both are removed when the job starts, so that a
# marker an earlier run left never stands for this one: docs/job_harness.md counts a registered job as active only while
# it is running or unfinished with neither marker. runs/ is not in git. The count step between stages 1 and 2 has its
# own marker, runs/rebuild/v5/1b_counts_37b.done, written only when it took every count; a skip or a failure writes none
# and stops nothing, so the job's markers do not depend on it.
#
# DRY_RUN=1 bash scripts/rebuild_v5_job.sh [BEFORE_BUILD_DIR] prints the stages in order, each with its command, its
# marker and whether it would run or be skipped, and the count step after stage 1 with the before build it would read
# or the reason it would skip, and runs nothing, creates nothing and deletes nothing.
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
# files (9.63 GB). The count step after stage 1 queries nothing: it reads the two builds' files on the disk.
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
# simple command, as the harness requires, with the before build of item 37b's counts as its argument (an absolute path
# with no space or quote in it, so that the command stays one simple command):
#   bash scripts/resume_jobs.sh --register rebuild_v5 "bash scripts/rebuild_v5_job.sh BEFORE_BUILD_DIR" \
#     runs/jobs/rebuild_v5.done runs/jobs/rebuild_v5.failed \
#     "v5 rebuild: graphs, item 37b counts, brenda, delete, graphs, descriptors, fine"
# Registered without the argument, the job runs every stage and the count step skips. The session that registers it
# enables the check-in routines bound to itself (docs/job_harness.md). Commit the code it runs before starting it, and
# never edit this script, scripts/take_item37b_counts.sh or scripts/rebuild_data_layer.sh while it runs (CLAUDE.md,
# Jobs).
set -uo pipefail
# The before build of item 37b's counts (header, "The before build"): the first argument, else BEFORE_37B_BUILD_DIR,
# made absolute before the script moves to the repository root, so that a relative path is read where it was given
before_37b_build_dir="${1:-${BEFORE_37B_BUILD_DIR:-}}"
if [ -n "$before_37b_build_dir" ]; then
  if [ -d "$before_37b_build_dir" ]; then
    before_37b_build_dir="$(cd "$before_37b_build_dir" && pwd -P)"
  else
    case "$before_37b_build_dir" in /*) ;; *) before_37b_build_dir="$PWD/$before_37b_build_dir" ;; esac
  fi
fi
repository_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repository_root"

dry_run="${DRY_RUN:-0}"
stage_directory="runs/rebuild/v5"
done_marker="runs/jobs/rebuild_v5.done"
failed_marker="runs/jobs/rebuild_v5.failed"
processed="data/processed"

# The graphs the brenda stage lists for deletion when its table changes; delete_the_graphs_on_the_old_table also
# deletes the per-node tables and the two expression tables the list names (expression_tables_on_the_old_table)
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

# Item 37b's counts, the step after stage 1 (header, "The counts of item 37b"): its output, log and marker, and the
# marker of the delete stage (stage 3), after which the graphs it compares are gone
counts_37b_directory="$stage_directory/counts_37b"
counts_37b_log="$stage_directory/1b_counts_37b.log"
counts_37b_marker="$stage_directory/1b_counts_37b.done"
delete_marker=""
number=0
for entry in "${stages[@]}"; do
  number=$((number + 1))
  if [ "${entry%%|*}" = "delete" ]; then delete_marker="$stage_directory/${number}_delete.done"; fi
done

# Why the count step would not run now, printed; nothing when it would run
reason_the_37b_counts_are_skipped() {
  if [ -e "$counts_37b_marker" ]; then
    echo "$counts_37b_marker exists"
  elif [ -e "$delete_marker" ]; then
    echo "stage 3 has deleted the graphs it compares ($delete_marker exists)"
  elif [ -z "$before_37b_build_dir" ]; then
    echo "no before build was given, neither as the job's first argument nor as BEFORE_37B_BUILD_DIR"
  elif [ ! -d "$before_37b_build_dir" ]; then
    echo "the before build $before_37b_build_dir is not a directory"
  elif [ -d "$processed" ] && [ "$before_37b_build_dir" = "$(cd "$processed" && pwd -P)" ]; then
    echo "the before build $before_37b_build_dir is this job's own $processed"
  fi
}

# The count step. It never stops the job: the counts disclose 37b's effect and gate nothing (header, "Why a skip or a
# failure does not stop the job"), so a skip or a failure is logged and the function returns 0 either way
take_the_item37b_counts() {
  local reason status
  reason="$(reason_the_37b_counts_are_skipped)"
  if [ -n "$reason" ]; then
    echo "skipped  item 37b counts: $reason"
    if [ ! -e "$counts_37b_marker" ] && [ ! -e "$delete_marker" ]; then
      echo "skipped at $(date -u +%Y-%m-%dT%H:%M:%SZ): $reason" >> "$counts_37b_log"
    fi
    return 0
  fi
  echo "running  item 37b counts: bash scripts/take_item37b_counts.sh $before_37b_build_dir $processed $counts_37b_directory; log $counts_37b_log"
  bash scripts/take_item37b_counts.sh "$before_37b_build_dir" "$processed" "$counts_37b_directory" > "$counts_37b_log" 2>&1
  status=$?
  case "$status" in
    0)
      date -u +%Y-%m-%dT%H:%M:%SZ > "$counts_37b_marker"
      echo "done     item 37b counts: $counts_37b_directory/summary.tsv"
      ;;
    2)
      echo "skipped  item 37b counts: $(tail -n 1 "$counts_37b_log")"
      ;;
    *)
      echo "FAILED   item 37b counts, exit $status; the job goes on, since the counts gate nothing; see $counts_37b_log" >&2
      ;;
  esac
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
    if [ "$name" = "graphs" ]; then
      reason="$(reason_the_37b_counts_are_skipped)"
      if [ -n "$reason" ]; then state="would be SKIPPED ($reason)"; else state="would run, before build $before_37b_build_dir"; fi
      echo "  then item 37b counts: bash scripts/take_item37b_counts.sh BEFORE_BUILD_DIR $processed $counts_37b_directory"
      echo "       marker $counts_37b_marker, log $counts_37b_log: $state; a skip or a failure stops nothing"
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
  # item 37b's counts, on the graphs stage 1 built (or found built), before stage 3 deletes them
  if [ "$name" = "graphs" ]; then take_the_item37b_counts; fi
done
date -u +%Y-%m-%dT%H:%M:%SZ > "$done_marker"
echo "done: every stage of the v5 rebuild"
