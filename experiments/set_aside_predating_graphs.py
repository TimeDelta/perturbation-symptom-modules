"""Set aside, before its step runs, a rebuild output that predates amendment item 37b's region rule, so the step builds it
again rather than keep it. Called by step() in scripts/rebuild_data_layer.sh for every step whose output exists.

Why. scripts/rebuild_data_layer.sh skips a step whose output exists, which is what makes a rebuild resumable. A graph
built before item 37b's region rule (on main since 12 December 2026) has no hpa_brain_region_max column and was built under the rule before it
(brain_expressed from GTEx alone, and expression values attached before the last stage that adds gene nodes), so the
skip rule would keep it and tests/test_expression_after_the_last_gene_stage.py would fail on it. Two rules decide what
is stale; anything else is left as it is:

1. **A graph that predates the column.** The output is a graph's nodes.parquet in a directory directly under
   data/processed, and its nodes carry brain_expression_known but not hpa_brain_region_max. A graph with no
   brain_expression_known is the slice lineage, which carries no expression column by design and is never touched.
2. **An output built from a graph that rule 1 (or this rule) set aside.** The step's command names, as one of its
   arguments, a directory data/processed/<name> that was set aside, and the output is older than the moment it was set
   aside. Such an output was built from the graph before its rebuild: the descriptors stage's per-node tables and
   cell-class weights are keyed by the neuronal graph's nodes, and the region rule changes that node set (it decides
   which Human-GEM reactions join the electrical layer), and a graph variant built from a stale graph is stale with
   it. An output built after the moment, by this run or a later one, is kept.

Set aside, not deleted. The brenda stage's precedent is that the rebuild deletes nothing itself, and a set-aside graph
can still be compared with its rebuild (experiments/compare_expression_rebuild.py --before). Until 9 December 2026 it
was to be the "before" side of item 37b's before-and-after counts; since then those counts are taken on the v5 job's
final graphs alone (decision 9.171 (3); scripts/take_item37b_counts.sh). A graph directory moves to data/processed/predates_region_rule/<name>, with a marker
<name>.set_aside beside it whose modification time is the moment rule 2 compares against and whose text says why; any
other output moves to data/processed/predates_region_rule/<its path under data/processed>. Nothing named graph* is left
at the top of data/processed, so neither the data test's glob (graph*/nodes.parquet) nor a reader of
data/processed/*/edges.parquet reaches a set-aside copy. A destination that already exists is refused rather than
overwritten, so a copy is never lost; the operator moves it and reruns.

It imports nothing from the package, as experiments/check_rebuild_inputs.py does not, so the preflight can import it.
The column names are held to the package's own by tests/test_set_aside_predating_graphs.py.

Usage (from scripts/rebuild_data_layer.sh):
  PYTHONPATH=. python experiments/set_aside_predating_graphs.py --processed-dir data/processed OUTPUT -- COMMAND ARG...
It prints one line per output it sets aside and exits 0; a refusal exits 1.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import time
from pathlib import Path

# mechanistic_pathway_learning.graph.build_physiology_graph.HPA_BRAIN_REGION_NODE_COLUMN, and the flag every graph of
# the full lineage carries (annotate_brain_expression); not imported, so that the preflight imports nothing from the package
REGION_RULE_COLUMN = "hpa_brain_region_max"
EXPRESSION_COLUMN = "brain_expression_known"
SET_ASIDE_DIRECTORY = "predates_region_rule"
MARKER_SUFFIX = ".set_aside"


def node_columns(nodes_path: Path) -> set[str]:
    """The column names of a nodes.parquet, read from its schema without reading the table."""
    import pyarrow.parquet as parquet

    return set(parquet.read_schema(nodes_path).names)


def graph_predates_region_rule(nodes_path: Path) -> bool:
    """Rule 1 of the module docstring: the nodes carry expression columns but not the region rule's column."""
    columns = node_columns(nodes_path)
    return EXPRESSION_COLUMN in columns and REGION_RULE_COLUMN not in columns


def graph_directory_of(output: Path, processed: Path) -> Path | None:
    """The graph directory whose nodes.parquet this output is, or None when the output is anything else."""
    if output.name == "nodes.parquet" and output.parent.parent == processed:
        return output.parent
    return None


def set_aside_graphs_named(arguments: list[str], processed: Path) -> list[Path]:
    """The directories data/processed/<name> a command names as an argument and that have been set aside (a marker
    exists for them), in the order named."""
    named = []
    for argument in arguments:
        path = Path(argument)
        if path.parent == processed and (processed / SET_ASIDE_DIRECTORY / (path.name + MARKER_SUFFIX)).exists() and path not in named:
            named.append(path)
    return named


def stale_reason(output: Path, arguments: list[str], processed: Path) -> str | None:
    """Why this existing output is stale under the module docstring's two rules, or None when it is not."""
    graph = graph_directory_of(output, processed)
    if graph is not None and graph_predates_region_rule(output):
        return f"its nodes carry {EXPRESSION_COLUMN} but not {REGION_RULE_COLUMN}, so it was built before amendment item 37b's region rule"
    built_at = output.stat().st_mtime
    for source in set_aside_graphs_named(arguments, processed):
        marker = processed / SET_ASIDE_DIRECTORY / (source.name + MARKER_SUFFIX)
        if source != graph and built_at < marker.stat().st_mtime:
            return f"it was built from {source} before that graph was set aside and rebuilt under amendment item 37b's region rule"
    return None


def set_aside(output: Path, processed: Path, reason: str) -> Path:
    """Move a stale output under data/processed/predates_region_rule and return where it went: a graph's whole
    directory, with its marker written after the move, or the one output file. Refuses an existing destination."""
    graph = graph_directory_of(output, processed)
    moved = graph if graph is not None else output
    destination = processed / SET_ASIDE_DIRECTORY / moved.relative_to(processed)
    if destination.exists():
        raise SystemExit(f"set_aside_predating_graphs: {moved} is stale ({reason}), but {destination} already exists; "
                         "move one of them elsewhere and rerun the rebuild")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(moved), str(destination))
    if graph is not None:
        marker = processed / SET_ASIDE_DIRECTORY / (graph.name + MARKER_SUFFIX)
        marker.write_text(f"{graph} was set aside on {time.strftime('%Y-%m-%d %H:%M:%S %Z')} by "
                          f"experiments/set_aside_predating_graphs.py: {reason}. Outputs built from {graph} before this "
                          "file's modification time are set aside too when their step runs.\n")
    return destination


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--processed-dir", type=Path, default=Path("data/processed"))
    parser.add_argument("output", type=Path, help="the step's output path, which exists")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- and then the step's command and its arguments")
    arguments = parser.parse_args(argv)
    command = arguments.command[1:] if arguments.command[:1] == ["--"] else arguments.command
    processed, output = arguments.processed_dir, arguments.output
    if not output.exists() or processed not in output.parents:
        return 0
    reason = stale_reason(output, command, processed)
    if reason is not None:
        destination = set_aside(output, processed, reason)
        print(f"stale    {output}: {reason}; set aside to {destination}, so the step builds it again")
    return 0


if __name__ == "__main__":
    sys.exit(main())
