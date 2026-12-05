"""The rebuild's rule for outputs that predate amendment item 37b's region rule (experiments/set_aside_predating_graphs.py,
called by step() in scripts/rebuild_data_layer.sh): a graph whose nodes carry brain_expression_known but not
hpa_brain_region_max, and every output built from such a graph before it was set aside, is moved under
data/processed/predates_region_rule and built again; everything else is kept as the skip rule always kept it."""
from __future__ import annotations

import os
import re
import subprocess
import time
from pathlib import Path

import pandas as pd
import pytest

from experiments.check_rebuild_inputs import predating_graphs
from experiments.set_aside_predating_graphs import (
    EXPRESSION_COLUMN,
    MARKER_SUFFIX,
    REGION_RULE_COLUMN,
    SET_ASIDE_DIRECTORY,
    main,
)
from mechanistic_pathway_learning.graph.build_physiology_graph import HPA_BRAIN_REGION_NODE_COLUMN

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def write_graph(directory: Path, *, expression: bool, region_column: bool) -> Path:
    columns = {"node_id": ["GENE:DPM1"], "node_type": ["gene"], "gene_symbol": ["DPM1"]}
    if expression:
        columns |= {"brain_median_tpm_max": [3.5], "brain_expression_known": [True], "brain_expressed": [True]}
    if region_column:
        columns[HPA_BRAIN_REGION_NODE_COLUMN] = [3.0]
    directory.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(columns).to_parquet(directory / "nodes.parquet")
    (directory / "edges.parquet").write_bytes(b"edges")
    return directory / "nodes.parquet"


def age(path: Path, seconds: float) -> None:
    """Make a file look built that many seconds ago."""
    then = time.time() - seconds
    os.utime(path, (then, then))


def test_the_column_names_are_the_packages_own():
    assert REGION_RULE_COLUMN == HPA_BRAIN_REGION_NODE_COLUMN
    assert EXPRESSION_COLUMN == "brain_expression_known"


def test_a_graph_that_predates_the_column_is_set_aside_with_a_marker(tmp_path, capsys):
    processed = tmp_path / "data" / "processed"
    nodes = write_graph(processed / "graph_full", expression=True, region_column=False)
    assert main(["--processed-dir", str(processed), str(nodes), "--", "python", "-m", "builder", "--output-dir", str(processed / "graph_full")]) == 0
    assert not (processed / "graph_full").exists(), "the step must find no output, so that it builds the graph again"
    kept = processed / SET_ASIDE_DIRECTORY / "graph_full"
    assert (kept / "nodes.parquet").exists() and (kept / "edges.parquet").read_bytes() == b"edges", "set aside, not deleted"
    marker = processed / SET_ASIDE_DIRECTORY / ("graph_full" + MARKER_SUFFIX)
    assert "region rule" in marker.read_text()
    assert "set aside to" in capsys.readouterr().out
    assert not list(processed.glob("graph*/nodes.parquet")), "the data test's glob does not reach a set-aside graph"


@pytest.mark.parametrize("expression, region_column", [(True, True), (False, False)], ids=["current", "slice-lineage"])
def test_a_current_graph_and_a_slice_graph_are_kept(tmp_path, expression, region_column):
    processed = tmp_path / "data" / "processed"
    nodes = write_graph(processed / "graph", expression=expression, region_column=region_column)
    main(["--processed-dir", str(processed), str(nodes), "--", "cp", "-r", "data/releases/v0.4/graph", str(processed / "graph")])
    assert nodes.exists() and not (processed / SET_ASIDE_DIRECTORY).exists()


def test_an_output_built_from_a_set_aside_graph_before_it_was_set_aside_is_set_aside_too(tmp_path):
    processed = tmp_path / "data" / "processed"
    nodes = write_graph(processed / "graph_full_neuronal", expression=True, region_column=False)
    weights = processed / "cell_class_weights" / "full_neuronal_cell_class_weights.parquet"
    other = processed / "cell_class_weights" / "unrelated.parquet"
    for path in (weights, other):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"old")
        age(path, 3600)
    main(["--processed-dir", str(processed), str(nodes), "--", "python", "x.py"])
    # the graph is rebuilt; an output built from it before then is stale, one that does not name it is kept
    write_graph(processed / "graph_full_neuronal", expression=True, region_column=True)
    command = ["--", "python", "experiments/build_cell_class_weights.py", "--graph-dir", str(processed / "graph_full_neuronal"), "--output", str(weights)]
    main(["--processed-dir", str(processed), str(weights), *command])
    assert not weights.exists()
    assert (processed / SET_ASIDE_DIRECTORY / "cell_class_weights" / weights.name).read_bytes() == b"old"
    main(["--processed-dir", str(processed), str(other), "--", "python", "y.py", "--graph-dir", str(processed / "graph_full_manganese")])
    assert other.exists()
    # rebuilt after the graph was set aside: kept, by this run and by every later one
    weights.write_bytes(b"new")
    main(["--processed-dir", str(processed), str(weights), *command])
    assert weights.read_bytes() == b"new"


def test_a_graph_built_from_a_set_aside_graph_is_set_aside_even_when_it_has_the_column(tmp_path):
    """A variant built by the new code from a stale graph carries the column but describes the stale graph's content."""
    processed = tmp_path / "data" / "processed"
    base = write_graph(processed / "graph_full_manganese", expression=True, region_column=False)
    variant = write_graph(processed / "graph_full_neuronal", expression=True, region_column=True)
    age(variant, 3600)
    main(["--processed-dir", str(processed), str(base), "--", "python", "x.py"])
    main(["--processed-dir", str(processed), str(variant), "--", "python", "y.py", "--base-graph-dir", str(processed / "graph_full_manganese")])
    assert not variant.exists() and (processed / SET_ASIDE_DIRECTORY / ("graph_full_neuronal" + MARKER_SUFFIX)).exists()


def test_an_existing_destination_is_refused_and_nothing_moves(tmp_path):
    processed = tmp_path / "data" / "processed"
    nodes = write_graph(processed / "graph_full", expression=True, region_column=False)
    (processed / SET_ASIDE_DIRECTORY / "graph_full").mkdir(parents=True)
    with pytest.raises(SystemExit, match="already exists"):
        main(["--processed-dir", str(processed), str(nodes), "--", "python", "x.py"])
    assert nodes.exists()


def test_an_output_outside_the_processed_directory_is_never_touched(tmp_path):
    processed = tmp_path / "data" / "processed"
    raw = write_graph(tmp_path / "data" / "raw" / "graph_full", expression=True, region_column=False)
    main(["--processed-dir", str(processed), str(raw), "--", "python", "x.py"])
    assert raw.exists()


def test_the_preflight_lists_a_predating_graph_apart_from_the_skipped_outputs(tmp_path):
    processed = tmp_path / "data" / "processed"
    write_graph(processed / "graph_full", expression=True, region_column=False)
    write_graph(processed / "graph_full_neuronal", expression=True, region_column=True)
    write_graph(processed / "graph", expression=False, region_column=False)
    existing = ["data/processed/graph_full/nodes.parquet", "data/processed/graph_full_neuronal/nodes.parquet",
                "data/processed/graph/nodes.parquet"]
    assert predating_graphs(existing, root=tmp_path) == ["data/processed/graph_full/nodes.parquet"]


def test_the_rebuild_scripts_step_sets_a_predating_graph_aside_and_builds_it(tmp_path):
    """step() itself, cut out of scripts/rebuild_data_layer.sh and run in bash against a scratch data/processed: a
    predating graph is set aside and built again, a current one is reported present and its command is not run."""
    script = (REPOSITORY_ROOT / "scripts" / "rebuild_data_layer.sh").read_text(encoding="utf-8")
    step_function = re.search(r"^step\(\) \{\n.*?^\}\n", script, flags=re.MULTILINE | re.DOTALL).group(0)
    assert "set_aside_predating_graphs.py" in step_function
    processed = tmp_path / "data" / "processed"
    stale = write_graph(processed / "graph_full", expression=True, region_column=False)
    current = write_graph(processed / "graph_full_neuronal", expression=True, region_column=True)
    builder = ("import pandas as p, sys, pathlib; d = pathlib.Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True); "
               "p.DataFrame({'node_id': ['GENE:DPM1'], 'brain_expression_known': [True], 'hpa_brain_region_max': [3.0]}).to_parquet(d / 'nodes.parquet')")
    harness = "\n".join([
        "set -euo pipefail", f'processed="{processed}"', f'log_directory="{tmp_path / "logs"}"', 'mkdir -p "$log_directory"',
        step_function,
        f'step "$processed/graph_full/nodes.parquet" "base graph" python -c "{builder}" "$processed/graph_full"',
        'step "$processed/graph_full_neuronal/nodes.parquet" "neuronal" python -c "raise SystemExit(3)" --base-graph-dir "$processed/graph_full_manganese"',
    ])
    result = subprocess.run(["bash", "-c", harness], cwd=REPOSITORY_ROOT, capture_output=True, text=True,
                            env={**os.environ, "PYTHONPATH": str(REPOSITORY_ROOT)})
    assert result.returncode == 0, result.stdout + result.stderr
    assert "stale    " in result.stdout and "building base graph" in result.stdout
    assert "present  neuronal" in result.stdout, "a current graph is kept and its command not run"
    assert REGION_RULE_COLUMN in pd.read_parquet(stale).columns, "the step built the graph again"
    assert (processed / SET_ASIDE_DIRECTORY / "graph_full" / "nodes.parquet").exists() and current.exists()
