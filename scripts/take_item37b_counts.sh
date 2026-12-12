#!/usr/bin/env bash
# The counts of amendment item 37b (`[P 2]` of docs/preregistration.md), taken on one build alone: for each graph
# directory of the build, experiments/compare_expression_rebuild.py --graph, read-only on the build, with no "before"
# build to compare it with. scripts/rebuild_v5_job.sh calls it once its last stage has ended, on the graphs the job
# built. Written 7 December 2026 to compare a build of main from before 37b with the job's stage-1 graphs, and on main
# in that form from 9 to 12 December 2026, it was reworked to count one build after the owner's ruling of
# 9 December 2026 ("Count on v5 only"; decision 9.171 (3)); the rework landed on 12 December 2026.
#
# Usage, from any directory (the paths are resolved before the script moves to the repository root):
#   bash scripts/take_item37b_counts.sh BUILD_DIR OUTPUT_DIRECTORY [GRAPH...]
#
# BUILD_DIR is laid out as data/processed is, one directory per graph. GRAPH defaults to the seven graphs the job builds
# (default_graphs below, the list graphs_on_the_old_table of scripts/rebuild_v5_job.sh): the six the graphs stage of
# scripts/rebuild_data_layer.sh builds and the v5 compound graph, graph_full_neuronal_split_binders_drugs_v5, which its
# fine stage builds.
#
# What is counted is compare_expression_rebuild.py's count of one build (its docstring, "One build alone"): the gene
# nodes by their brain_expressed value (expressed, not expressed, unknown), the pores (the reactions with an edge into
# VM_c) and the catalysts the graph holds, and each drug's mechanism targets at a brain site against a plasma site. The
# last needs drug_entry_nodes.parquet in the graph, so of the seven default graphs the four compound graphs give it:
# graph_full_neuronal_split_binders_drugs (the v3 table), _drugs_v4, _drugs_v4_enzymes and _drugs_v5.
#
# Writes, under OUTPUT_DIRECTORY (outside data/: compare_expression_rebuild.py refuses an output under it):
#   <graph>.json   compare_expression_rebuild.py's record: the date, the graph's path, the SHA-256 of every table it
#                  read, the counts and the lists behind them
#   summary.tsv    one row per graph: graph, status (counted, missing, failed), detail; after header lines that give the
#                  date, the build's resolved path and the commit of the code that took the counts (marked -dirty when
#                  tracked files had uncommitted changes)
# A graph's earlier <graph>.json is removed before it is counted again, so a file that is there is this run's.
#
# Exit status: 0 when every graph was counted; 1 when BUILD_DIR is not a directory (nothing is written then), or when a
# graph is missing from it or its count failed (the other graphs are still counted); 64 on a usage error.
set -uo pipefail

if [ "$#" -lt 2 ]; then
  echo "usage: $0 BUILD_DIR OUTPUT_DIRECTORY [GRAPH...]" >&2
  exit 64
fi
build_argument="$1"
output_argument="$2"
shift 2

if [ ! -d "$build_argument" ]; then
  echo "failed: the build $build_argument is not a directory, so item 37b's counts are not taken" >&2
  exit 1
fi
build="$(cd "$build_argument" && pwd -P)"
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
  graph_full_neuronal_split_binders_drugs_v5
)
if [ "$#" -gt 0 ]; then
  graphs=("$@")
else
  graphs=("${default_graphs[@]}")
fi

summary="$output/summary.tsv"
commit="$(git rev-parse HEAD 2>/dev/null || echo unknown)"
# a tree with uncommitted changes to tracked files is marked, as the generated pages' stamps mark it
if [ -n "$(git status --porcelain --untracked-files=no 2>/dev/null)" ]; then commit="$commit-dirty"; fi
{
  echo "# item 37b's counts on one build (scripts/take_item37b_counts.sh, compare_expression_rebuild.py --graph)"
  echo "# date $(date -u +%Y-%m-%dT%H:%M:%SZ); code at commit $commit"
  echo "# build $build"
  printf 'graph\tstatus\tdetail\n'
} > "$summary"

status=0
for graph in "${graphs[@]}"; do
  record="$output/$graph.json"
  rm -f -- "$record"
  if [ ! -e "$build/$graph/nodes.parquet" ]; then
    printf '%s\tmissing\tno nodes.parquet in the build\n' "$graph" >> "$summary"
    echo "missing  $graph: no nodes.parquet in the build"
    status=1
    continue
  fi
  echo "counting $graph"
  if python experiments/compare_expression_rebuild.py --graph "$build/$graph" --output "$record"; then
    printf '%s\tcounted\t%s\n' "$graph" "$record" >> "$summary"
  else
    exit_status=$?
    rm -f -- "$record"
    printf '%s\tfailed\tcompare_expression_rebuild.py exited %s\n' "$graph" "$exit_status" >> "$summary"
    echo "failed   $graph: compare_expression_rebuild.py exited $exit_status"
    status=1
  fi
done
echo "summary: $summary (exit $status)"
exit "$status"
