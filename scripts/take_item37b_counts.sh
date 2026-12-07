#!/usr/bin/env bash
# The before-and-after counts of amendment item 37b (`[P 2]` of docs/preregistration.md), taken on two builds: for each
# graph directory both builds hold, experiments/compare_expression_rebuild.py, read-only on both (written 7 December
# 2026 for scripts/rebuild_v5_job.sh, which calls it right after its stage 1, before its stage 3 deletes the graphs
# it compares).
#
# Usage, from any directory (the paths are resolved before the script moves to the repository root):
#   bash scripts/take_item37b_counts.sh BEFORE_BUILD_DIR AFTER_BUILD_DIR OUTPUT_DIRECTORY [GRAPH...]
#
# BEFORE_BUILD_DIR and AFTER_BUILD_DIR are laid out as data/processed is, one directory per graph. GRAPH defaults to the
# six graphs the graphs stage of scripts/rebuild_data_layer.sh builds (default_graphs below), the ones the job's
# stage 3 deletes (graphs_on_the_old_table in scripts/rebuild_v5_job.sh, less the fine stage's v5 compound graph).
#
# What is counted is compare_expression_rebuild.py's: the gene nodes whose brain_expressed flag changes, the pores (the
# reactions with an edge into VM_c) and catalysts, and the mechanism targets whose site moves between plasma and brain.
# The last needs drug_entry_nodes.parquet in both builds' copies of the graph, so of the six default graphs only the
# three compound graphs give it: graph_full_neuronal_split_binders_drugs (the v3 table), _drugs_v4 and
# _drugs_v4_enzymes. **The v5 compound graph is not among them.** graph_full_neuronal_split_binders_drugs_v5 is built
# by the fine stage, which scripts/rebuild_v5_job.sh runs as its stage 6, after stage 3 has deleted the graphs this
# script compares, so the count on it cannot be taken on the job's stage-1 graphs; with the default list, summary.tsv
# carries a row for it that says so (status not_taken). The question put to the owner on 7 December 2026 said the third
# count reads that graph; the job's header says what this means for the option the owner chose.
#
# Writes, under OUTPUT_DIRECTORY (outside data/: compare_expression_rebuild.py refuses an output under it):
#   <graph>.json   compare_expression_rebuild.py's record: the date, both graph paths, the SHA-256 of every table it
#                  read, the counts and the lists behind them
#   summary.tsv    one row per graph: graph, status (compared, missing, failed, not_taken), detail; after header lines
#                  that give the date, the two builds' resolved paths and the commit of the code that took the counts
#                  (marked -dirty when tracked files had uncommitted changes)
# A graph's earlier <graph>.json is removed before it is compared again, so a file that is there is this run's.
#
# Exit status: 0 when every graph was compared; 2 when there is no before build (BEFORE_BUILD_DIR empty or not a
# directory), in which case nothing is written and one line says why; 1 when a graph is missing from either build or its
# comparison failed (the other graphs are still compared); 64 on a usage error.
set -uo pipefail

if [ "$#" -lt 3 ]; then
  echo "usage: $0 BEFORE_BUILD_DIR AFTER_BUILD_DIR OUTPUT_DIRECTORY [GRAPH...]" >&2
  exit 64
fi
before_argument="$1"
after_argument="$2"
output_argument="$3"
shift 3

if [ -z "$before_argument" ]; then
  echo "skipped: no before build was given, so item 37b's counts are not taken"
  exit 2
fi
if [ ! -d "$before_argument" ]; then
  echo "skipped: the before build $before_argument is not a directory, so item 37b's counts are not taken"
  exit 2
fi
if [ ! -d "$after_argument" ]; then
  echo "failed: the after build $after_argument is not a directory" >&2
  exit 1
fi
before="$(cd "$before_argument" && pwd -P)"
after="$(cd "$after_argument" && pwd -P)"
mkdir -p "$output_argument" || exit 1
output="$(cd "$output_argument" && pwd -P)"

repository_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repository_root"
export PYTHONPATH=.

default_graphs=(
  graph_full_neuronal
  graph_full_neuronal_split
  graph_full_neuronal_split_binders
  graph_full_neuronal_split_binders_drugs
  graph_full_neuronal_split_binders_drugs_v4
  graph_full_neuronal_split_binders_drugs_v4_enzymes
)
if [ "$#" -gt 0 ]; then
  graphs=("$@")
  given_list=1
else
  graphs=("${default_graphs[@]}")
  given_list=0
fi

summary="$output/summary.tsv"
commit="$(git rev-parse HEAD 2>/dev/null || echo unknown)"
# a tree with uncommitted changes to tracked files is marked, as the generated pages' stamps mark it
if [ -n "$(git status --porcelain --untracked-files=no 2>/dev/null)" ]; then commit="$commit-dirty"; fi
{
  echo "# item 37b's before-and-after counts (scripts/take_item37b_counts.sh, experiments/compare_expression_rebuild.py)"
  echo "# date $(date -u +%Y-%m-%dT%H:%M:%SZ); code at commit $commit"
  echo "# before $before"
  echo "# after $after"
  printf 'graph\tstatus\tdetail\n'
} > "$summary"

status=0
for graph in "${graphs[@]}"; do
  record="$output/$graph.json"
  rm -f -- "$record"
  if [ ! -e "$before/$graph/nodes.parquet" ] || [ ! -e "$after/$graph/nodes.parquet" ]; then
    missing=""
    [ -e "$before/$graph/nodes.parquet" ] || missing="the before build"
    [ -e "$after/$graph/nodes.parquet" ] || missing="${missing:+$missing and }the after build"
    printf '%s\tmissing\tno nodes.parquet in %s\n' "$graph" "$missing" >> "$summary"
    echo "missing  $graph: no nodes.parquet in $missing"
    status=1
    continue
  fi
  echo "comparing $graph"
  if python experiments/compare_expression_rebuild.py --before "$before/$graph" --after "$after/$graph" --output "$record"; then
    printf '%s\tcompared\t%s\n' "$graph" "$record" >> "$summary"
  else
    exit_status=$?
    rm -f -- "$record"
    printf '%s\tfailed\tcompare_expression_rebuild.py exited %s\n' "$graph" "$exit_status" >> "$summary"
    echo "failed   $graph: compare_expression_rebuild.py exited $exit_status"
    status=1
  fi
done
if [ "$given_list" = "0" ]; then
  printf '%s\tnot_taken\t%s\n' graph_full_neuronal_split_binders_drugs_v5 \
    "the fine stage builds it, stage 6 of scripts/rebuild_v5_job.sh, after stage 3 deletes the graphs compared here" >> "$summary"
fi
echo "summary: $summary (exit $status)"
exit "$status"
