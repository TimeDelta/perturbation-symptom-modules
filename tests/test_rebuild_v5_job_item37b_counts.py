"""The step of scripts/rebuild_v5_job.sh that takes item 37b's counts (scripts/take_item37b_counts.sh) once its last
stage has ended, on the graphs the job built, each counted alone with no "before" build (reworked after the owner's
ruling of 9 December 2026, "Count on v5 only"; on main since 12 December 2026).

The job is run in a sandbox: a temporary directory laid out as the repository, holding copies of the two scripts, a
stub scripts/rebuild_data_layer.sh that writes empty graph directories (the graphs stage the six graphs it builds, the
fine stage the v5 compound graph), each marked with the call that wrote it, and logs each stage it is asked for, and a
stub experiments/compare_expression_rebuild.py that logs each graph it is asked to count and records the directory it
was given and the call that built it. So the place of the count step after the last stage, the graphs it reads, a
relaunch, a failed count, a failed stage and the refused argument are checked without a build. The step's real list is
held to the job's and the rebuild script's own by the first test, and the last test runs the count script with the real
compare_expression_rebuild.py on a small graph, so that the options the script passes are ones the counter takes.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
JOB_SCRIPT = REPOSITORY_ROOT / "scripts" / "rebuild_v5_job.sh"
COUNT_SCRIPT = REPOSITORY_ROOT / "scripts" / "take_item37b_counts.sh"
REBUILD_SCRIPT = REPOSITORY_ROOT / "scripts" / "rebuild_data_layer.sh"
V5_COMPOUND_GRAPH = "graph_full_neuronal_split_binders_drugs_v5"
STAGE_CALLS = ["rebuild graphs", "rebuild brenda", "rebuild graphs", "rebuild descriptors", "rebuild fine"]

pytestmark = pytest.mark.skipif(shutil.which("bash") is None, reason="the job is a bash script")


def default_graphs() -> list[str]:
    """The graphs scripts/take_item37b_counts.sh counts when none is named."""
    block = re.search(r"^default_graphs=\(\n(.*?)\n\)", COUNT_SCRIPT.read_text(), flags=re.MULTILINE | re.DOTALL)
    assert block, "default_graphs=( ... ) is not in scripts/take_item37b_counts.sh"
    return block.group(1).split()


def graphs_stage_3_deletes() -> list[str]:
    block = re.search(r"^graphs_on_the_old_table=\(\n(.*?)\n\)", JOB_SCRIPT.read_text(), flags=re.MULTILINE | re.DOTALL)
    assert block, "graphs_on_the_old_table=( ... ) is not in scripts/rebuild_v5_job.sh"
    return re.findall(r'"\$processed/([A-Za-z0-9_]+)"', block.group(1))


def graphs_of_the_graphs_stage() -> list[str]:
    return [graph for graph in default_graphs() if graph != V5_COMPOUND_GRAPH]


def test_the_counts_cover_the_seven_graphs_the_job_deletes_and_builds_again():
    """The default list is the job's delete list, the v5 compound graph included, and each is a step output of the
    rebuild script; the v5 compound graph is built under the fine stage's guard, as the stub below builds it, so it is
    counted only because the step runs after stage 6 (the job's header, "The counts of item 37b")."""
    rebuild = REBUILD_SCRIPT.read_text()
    assert default_graphs() == graphs_stage_3_deletes() and V5_COMPOUND_GRAPH in default_graphs()
    for graph in default_graphs():
        assert f'step "$processed/{graph}/nodes.parquet"' in rebuild, graph
    v5_step = rebuild.index(f'step "$processed/{V5_COMPOUND_GRAPH}/nodes.parquet"')
    fine_guard = rebuild.index('if [ "$stage" = "fine" ]; then')
    assert fine_guard < v5_step and 'if [ "$stage" = "graphs" ]' not in rebuild[fine_guard:v5_step]


STUB_REBUILD = """#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo "rebuild $1" >> calls.log
if [ "${STUB_REBUILD_FAILS:-}" = "$1" ]; then exit 3; fi
call="call $(wc -l < calls.log)"
if [ "$1" = "graphs" ]; then
  for graph in {graphs}; do mkdir -p "data/processed/$graph"; echo "$call" > "data/processed/$graph/nodes.parquet"; done
fi
if [ "$1" = "fine" ]; then
  mkdir -p "data/processed/{v5}"; echo "$call" > "data/processed/{v5}/nodes.parquet"
fi
"""

STUB_COMPARE = """import argparse, json, os, sys
from pathlib import Path
parser = argparse.ArgumentParser()
for name in ("--graph", "--output"):
    parser.add_argument(name, required=True)
arguments = parser.parse_args()
with open("calls.log", "a") as log:
    log.write(f"count {Path(arguments.graph).name}\\n")
if os.environ.get("STUB_COMPARE_FAILS") == "1":
    sys.exit(1)
nodes = Path(arguments.graph) / "nodes.parquet"
Path(arguments.output).write_text(json.dumps({"graph": str(Path(arguments.graph).resolve()), "built_by": nodes.read_text().strip()}))
"""


@pytest.fixture
def sandbox(tmp_path) -> Path:
    root = tmp_path / "repository"
    (root / "scripts").mkdir(parents=True)
    (root / "experiments").mkdir()
    shutil.copy(JOB_SCRIPT, root / "scripts" / JOB_SCRIPT.name)
    shutil.copy(COUNT_SCRIPT, root / "scripts" / COUNT_SCRIPT.name)
    stub = STUB_REBUILD.replace("{graphs}", " ".join(graphs_of_the_graphs_stage())).replace("{v5}", V5_COMPOUND_GRAPH)
    (root / "scripts" / "rebuild_data_layer.sh").write_text(stub)
    (root / "experiments" / "compare_expression_rebuild.py").write_text(STUB_COMPARE)
    return root


def environment_with_python(directory: Path, **extra: str) -> dict[str, str]:
    """The environment without DRY_RUN, with `python` on the PATH being the interpreter running this test."""
    environment = {key: value for key, value in os.environ.items() if key != "DRY_RUN"}
    bin_directory = directory / "bin"
    bin_directory.mkdir(exist_ok=True)
    python_link = bin_directory / "python"
    if not python_link.exists():
        python_link.symlink_to(sys.executable)
    environment["PATH"] = f"{bin_directory}{os.pathsep}{environment.get('PATH', '')}"
    environment.update(extra)
    return environment


def run_job(root: Path, *arguments: str, dry_run: bool = False, **extra: str) -> subprocess.CompletedProcess:
    if dry_run:
        extra["DRY_RUN"] = "1"
    return subprocess.run(["bash", str(root / "scripts" / JOB_SCRIPT.name), *arguments], cwd=root.parent,
                          env=environment_with_python(root.parent, **extra), capture_output=True, text=True, timeout=120)


def calls(root: Path) -> list[str]:
    return (root / "calls.log").read_text().splitlines()


def summary_rows(counts: Path) -> list[list[str]]:
    return [line.split("\t") for line in (counts / "summary.tsv").read_text().splitlines() if not line.startswith("#")]


def test_the_dry_run_lists_the_count_step_after_stage_6_and_runs_nothing(sandbox):
    result = run_job(sandbox, dry_run=True)
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    position = {key: next(index for index, line in enumerate(lines) if line.startswith(key))
                for key in ("  1. graphs", "  6. fine", "  then item 37b counts", "  then: runs/jobs/rebuild_v5.done")}
    assert position["  1. graphs"] < position["  6. fine"] < position["  then item 37b counts"] < position["  then: runs/jobs/rebuild_v5.done"]
    assert lines[position["  then item 37b counts"]] == "  then item 37b counts: bash scripts/take_item37b_counts.sh data/processed runs/rebuild/v5/counts_37b"
    assert "marker runs/rebuild/v5/counts_37b.done, log runs/rebuild/v5/counts_37b.log: would run" in result.stdout
    assert V5_COMPOUND_GRAPH in lines[position["  then item 37b counts"] + 2]
    assert not (sandbox / "runs").exists() and not (sandbox / "data").exists() and not (sandbox / "calls.log").exists(), "a dry run creates nothing"


def test_the_counts_are_taken_once_after_the_last_stage_on_the_graphs_it_left(sandbox):
    result = run_job(sandbox)
    assert result.returncode == 0, result.stderr
    graphs = default_graphs()
    assert calls(sandbox) == STAGE_CALLS + [f"count {graph}" for graph in graphs]
    counts = sandbox / "runs/rebuild/v5/counts_37b"
    for graph in graphs:
        record = json.loads((counts / f"{graph}.json").read_text())
        assert record["graph"] == str((sandbox / "data" / "processed" / graph).resolve())
        # the graphs stage 4 built (the third call), not stage 1's, which stage 3 deleted; the v5 graph is stage 6's
        assert record["built_by"] == ("call 5" if graph == V5_COMPOUND_GRAPH else "call 3"), graph
    assert summary_rows(counts)[0] == ["graph", "status", "detail"]
    assert [row[:2] for row in summary_rows(counts)[1:]] == [[graph, "counted"] for graph in graphs]
    assert (sandbox / "runs/rebuild/v5/counts_37b.done").exists() and (sandbox / "runs/jobs/rebuild_v5.done").exists()
    assert "done     item 37b counts: runs/rebuild/v5/counts_37b/summary.tsv" in result.stdout

    # a relaunch takes nothing again: every stage's marker and the count step's are there
    (sandbox / "calls.log").unlink()
    (sandbox / "runs/jobs/rebuild_v5.done").unlink()
    again = run_job(sandbox)
    assert again.returncode == 0 and not (sandbox / "calls.log").exists()
    assert "skipped  item 37b counts: runs/rebuild/v5/counts_37b.done exists" in again.stdout
    assert (sandbox / "runs/jobs/rebuild_v5.done").exists()


def test_a_failed_count_is_logged_the_job_writes_its_done_marker_and_a_second_run_takes_the_counts(sandbox):
    result = run_job(sandbox, STUB_COMPARE_FAILS="1")
    assert result.returncode == 0, result.stderr
    assert "FAILED   item 37b counts, exit 1; the job still writes its done marker" in result.stderr
    assert (sandbox / "runs/jobs/rebuild_v5.done").exists() and not (sandbox / "runs/jobs/rebuild_v5.failed").exists()
    assert not (sandbox / "runs/rebuild/v5/counts_37b.done").exists()
    assert "failed   graph_full_neuronal" in (sandbox / "runs/rebuild/v5/counts_37b.log").read_text()
    assert calls(sandbox)[:len(STAGE_CALLS)] == STAGE_CALLS

    # running the job again skips every stage by its marker and takes the counts, whose marker is missing
    (sandbox / "calls.log").unlink()
    again = run_job(sandbox)
    assert again.returncode == 0, again.stderr
    assert calls(sandbox) == [f"count {graph}" for graph in default_graphs()]
    assert (sandbox / "runs/rebuild/v5/counts_37b.done").exists() and (sandbox / "runs/jobs/rebuild_v5.done").exists()


def test_a_failed_stage_ends_the_job_before_the_counts(sandbox):
    result = run_job(sandbox, STUB_REBUILD_FAILS="fine")
    assert result.returncode == 3
    assert (sandbox / "runs/jobs/rebuild_v5.failed").read_text().startswith("stage 6 (fine) exited 3")
    assert not (sandbox / "runs/jobs/rebuild_v5.done").exists() and not (sandbox / "runs/rebuild/v5/counts_37b.done").exists()
    assert not any(line.startswith("count ") for line in calls(sandbox))


def test_the_job_refuses_an_argument_and_says_so_in_its_failed_marker(sandbox, tmp_path):
    """The step read a before build from the job's first argument until 12 December 2026; a registration that still
    gives one stops at once, with the failed marker the harness never relaunches, and a done marker an earlier run left
    is removed, since scripts/resume_jobs.sh reads the done marker first and would report the refused run as done."""
    (tmp_path / "before_build").mkdir()
    (sandbox / "runs/jobs").mkdir(parents=True)
    (sandbox / "runs/jobs/rebuild_v5.done").write_text("an earlier run\n")
    result = run_job(sandbox, str(tmp_path / "before_build"))
    assert result.returncode == 64 and "takes no argument" in result.stderr
    assert "the job takes no argument" in (sandbox / "runs/jobs/rebuild_v5.failed").read_text()
    assert not (sandbox / "runs/jobs/rebuild_v5.done").exists(), "a refused run leaves no done marker of an earlier run"
    assert not (sandbox / "calls.log").exists() and not (sandbox / "runs/rebuild").exists()
    shutil.rmtree(sandbox / "runs")
    dry = run_job(sandbox, str(tmp_path / "before_build"), dry_run=True)
    assert dry.returncode == 64 and not (sandbox / "runs").exists(), "a dry run with an argument creates nothing"


def test_a_new_rebuild_waits_for_the_build_tables_to_move_and_one_under_way_does_not(sandbox):
    """The owner ruled the build tables into configs/ at the next rebuild (20 November 2026), and the one behind v0.5
    ran without the move because nothing in the job named it."""
    failed_marker = sandbox / "runs" / "jobs" / "rebuild_v5.failed"
    (sandbox / "configs").mkdir(exist_ok=True)
    moved_paths = sandbox / "configs" / "moved_paths.json"
    moved_paths.write_text('{"moves": [], "planned": [{"from": "docs/a.csv", "to": "configs/a.csv", "phase": 3}, {"from": "docs/b.md", "to": "docs/drafts/b.md", "phase": 2}]}')
    assert "would REFUSE to start: 1 build tables" in run_job(sandbox, dry_run=True).stdout and not failed_marker.exists()

    refused = run_job(sandbox)
    assert refused.returncode == 65 and "--phase 3 --apply" in refused.stderr
    assert "nothing was run" in failed_marker.read_text() and not (sandbox / "calls.log").exists()

    stage_directory = sandbox / "runs" / "rebuild" / "v5"
    stage_directory.mkdir(parents=True, exist_ok=True)
    (stage_directory / "1_graphs.done").write_text("an earlier start\n")
    assert run_job(sandbox).returncode == 0 and not failed_marker.exists(), "a rebuild under way is resumed"

    (stage_directory / "1_graphs.done").unlink()
    assert run_job(sandbox, REBUILD_BEFORE_THE_MOVE="1").returncode == 0
    (stage_directory / "1_graphs.done").unlink()
    moved_paths.write_text('{"moves": [], "planned": [{"from": "docs/b.md", "to": "docs/drafts/b.md", "phase": 2}]}')
    assert run_job(sandbox).returncode == 0, "once phase 3 is moved the job starts"


def test_the_count_script_counts_the_graphs_it_finds_and_marks_a_missing_one(sandbox, tmp_path):
    build = tmp_path / "build"
    present = [graph for graph in default_graphs() if graph != "graph_full_neuronal_split"]
    for graph in present:
        (build / graph).mkdir(parents=True)
        (build / graph / "nodes.parquet").write_text("built\n")
    output = tmp_path / "counts"
    result = subprocess.run(["bash", str(sandbox / "scripts" / COUNT_SCRIPT.name), str(build), str(output)], cwd=tmp_path,
                            env=environment_with_python(tmp_path), capture_output=True, text=True, timeout=60)
    assert result.returncode == 1, result.stderr
    rows = {row[0]: row[1] for row in summary_rows(output)[1:]}
    assert rows == {graph: ("missing" if graph == "graph_full_neuronal_split" else "counted") for graph in default_graphs()}
    assert sorted(path.stem for path in output.glob("*.json")) == sorted(present)
    assert f"# build {build.resolve()}" in (output / "summary.tsv").read_text()


def test_the_count_script_refuses_a_build_that_is_not_a_directory_and_a_short_command(tmp_path):
    output = tmp_path / "counts"
    result = subprocess.run(["bash", str(COUNT_SCRIPT), str(tmp_path / "not_built"), str(output)], capture_output=True, text=True, timeout=60)
    assert result.returncode == 1 and "is not a directory" in result.stderr and not output.exists()
    usage = subprocess.run(["bash", str(COUNT_SCRIPT), str(tmp_path)], capture_output=True, text=True, timeout=60)
    assert usage.returncode == 64 and "usage:" in usage.stderr


def test_the_count_script_runs_the_real_counter_on_a_small_graph(tmp_path):
    """The script and experiments/compare_expression_rebuild.py --graph agree on the options and the record."""
    graph = tmp_path / "build" / V5_COMPOUND_GRAPH
    graph.mkdir(parents=True)
    pd.DataFrame({"node_id": ["GENE:SLC6A4", "GENE:KCNK1", "PROTEIN:SLC6A4", "MAR_K", "VM_c"],
                  "node_type": ["gene", "gene", "protein", "reaction", "membrane_potential"],
                  "gene_symbol": ["SLC6A4", "KCNK1", "SLC6A4", None, None],
                  "brain_expressed": [True, False, False, False, False],
                  "brain_expression_known": [True, False, False, False, False]}).to_parquet(graph / "nodes.parquet")
    pd.DataFrame({"source_id": ["GENE:KCNK1", "MAR_K"], "target_id": ["MAR_K", "VM_c"],
                  "relation_type": ["catalyzed_by", "driving_force"]}).to_parquet(graph / "edges.parquet")
    pd.DataFrame({"perturbation_id": ["CID1"], "drug_node_id": ["DRUG:CID1"], "target_node_id": ["PROTEIN:SLC6A4"], "sign": [-1.0],
                  "magnitude": [1.0]}).to_parquet(graph / "drug_entry_nodes.parquet")
    output = tmp_path / "counts"
    result = subprocess.run(["bash", str(COUNT_SCRIPT), str(tmp_path / "build"), str(output), V5_COMPOUND_GRAPH],
                            env=environment_with_python(tmp_path), capture_output=True, text=True, timeout=120)
    assert result.returncode == 0, result.stdout + result.stderr
    record = json.loads((output / f"{V5_COMPOUND_GRAPH}.json").read_text())
    assert record["gene_nodes_by_brain_expressed"]["counts"] == {"expressed": 1, "not_expressed": 0, "unknown": 1}
    assert record["pores"]["pores"] == ["MAR_K"] and record["catalysts"]["by_gene_value"] == {"unknown": 1}
    assert record["drug_target_sites"]["brain_site"] == [["CID1", "PROTEIN:SLC6A4", "SLC6A4", "expressed"]]
    assert [row[:2] for row in summary_rows(output)[1:]] == [[V5_COMPOUND_GRAPH, "counted"]]
