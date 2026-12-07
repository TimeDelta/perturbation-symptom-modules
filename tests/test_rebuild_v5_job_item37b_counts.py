"""The step of scripts/rebuild_v5_job.sh that takes item 37b's before-and-after counts (scripts/take_item37b_counts.sh)
after stage 1 and before stage 3 deletes the stage-1 graphs (the owner, 7 December 2026: "option a").

The job is run in a sandbox: a temporary directory laid out as the repository, holding copies of the two scripts, a
stub scripts/rebuild_data_layer.sh that writes empty graph directories and logs each stage it is asked for, and a stub
experiments/compare_expression_rebuild.py that logs each graph it is asked to compare and records the two directories it
was given. So the order of the stages and of the count step, the directory each side of a count is read from, a relaunch
before stage 3, the skip without a before build and the job going on after a failed count are checked without a build.
The stage's real lists are held to the rebuild script's own by the first test.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
JOB_SCRIPT = REPOSITORY_ROOT / "scripts" / "rebuild_v5_job.sh"
COUNT_SCRIPT = REPOSITORY_ROOT / "scripts" / "take_item37b_counts.sh"
REBUILD_SCRIPT = REPOSITORY_ROOT / "scripts" / "rebuild_data_layer.sh"
V5_COMPOUND_GRAPH = "graph_full_neuronal_split_binders_drugs_v5"

pytestmark = pytest.mark.skipif(shutil.which("bash") is None, reason="the job is a bash script")


def default_graphs() -> list[str]:
    """The graphs scripts/take_item37b_counts.sh compares when none is named."""
    block = re.search(r"^default_graphs=\(\n(.*?)\n\)", COUNT_SCRIPT.read_text(), flags=re.MULTILINE | re.DOTALL)
    assert block, "default_graphs=( ... ) is not in scripts/take_item37b_counts.sh"
    return block.group(1).split()


def graphs_stage_3_deletes() -> list[str]:
    block = re.search(r"^graphs_on_the_old_table=\(\n(.*?)\n\)", JOB_SCRIPT.read_text(), flags=re.MULTILINE | re.DOTALL)
    assert block, "graphs_on_the_old_table=( ... ) is not in scripts/rebuild_v5_job.sh"
    return re.findall(r'"\$processed/([A-Za-z0-9_]+)"', block.group(1))


def test_the_counts_compare_the_graphs_stage_1_builds_and_stage_3_deletes_and_not_the_v5_compound_graph():
    """The default list is the delete list less the fine stage's v5 compound graph, each a step output of the rebuild
    script, and the v5 compound graph is built under the fine stage's guard: the reason the job's header gives for not
    counting it (the fine stage is the job's stage 6, after stage 3). If the graphs stage ever builds it, this fails and
    the header's paragraph "What the step cannot count" is out of date."""
    rebuild = REBUILD_SCRIPT.read_text()
    assert default_graphs() == [graph for graph in graphs_stage_3_deletes() if graph != V5_COMPOUND_GRAPH]
    for graph in default_graphs():
        assert f'step "$processed/{graph}/nodes.parquet"' in rebuild, graph
    v5_step = rebuild.index(f'step "$processed/{V5_COMPOUND_GRAPH}/nodes.parquet"')
    fine_guard = rebuild.index('if [ "$stage" = "fine" ]; then')
    assert fine_guard < v5_step and 'if [ "$stage" = "graphs" ]' not in rebuild[fine_guard:v5_step]


STUB_REBUILD = """#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo "rebuild $1" >> calls.log
if [ "$1" = "graphs" ]; then
  for graph in {graphs}; do mkdir -p "data/processed/$graph"; : > "data/processed/$graph/nodes.parquet"; done
fi
"""

STUB_COMPARE = """import argparse, json, os, sys
from pathlib import Path
parser = argparse.ArgumentParser()
for name in ("--before", "--after", "--output"):
    parser.add_argument(name, required=True)
arguments = parser.parse_args()
with open("calls.log", "a") as log:
    log.write(f"count {Path(arguments.after).name}\\n")
if os.environ.get("STUB_COMPARE_FAILS") == "1":
    sys.exit(1)
Path(arguments.output).write_text(json.dumps({"after_nodes_present": (Path(arguments.after) / "nodes.parquet").exists(),
                                              "before": arguments.before, "after": str(Path(arguments.after).resolve())}))
"""


@pytest.fixture
def sandbox(tmp_path) -> Path:
    root = tmp_path / "repository"
    (root / "scripts").mkdir(parents=True)
    (root / "experiments").mkdir()
    shutil.copy(JOB_SCRIPT, root / "scripts" / JOB_SCRIPT.name)
    shutil.copy(COUNT_SCRIPT, root / "scripts" / COUNT_SCRIPT.name)
    (root / "scripts" / "rebuild_data_layer.sh").write_text(STUB_REBUILD.replace("{graphs}", " ".join(default_graphs())))
    (root / "experiments" / "compare_expression_rebuild.py").write_text(STUB_COMPARE)
    return root


def before_build(tmp_path) -> Path:
    before = tmp_path / "before_build"
    for graph in default_graphs() + [V5_COMPOUND_GRAPH]:
        (before / graph).mkdir(parents=True)
        (before / graph / "nodes.parquet").write_bytes(b"")
    return before


def run_job(root: Path, *arguments: str, failing_compare: bool = False, dry_run: bool = False) -> subprocess.CompletedProcess:
    environment = {key: value for key, value in os.environ.items() if key not in ("BEFORE_37B_BUILD_DIR", "DRY_RUN")}
    # the stub compare runs under the interpreter running this test, as `python` on the PATH
    bin_directory = root.parent / "bin"
    bin_directory.mkdir(exist_ok=True)
    python_link = bin_directory / "python"
    if not python_link.exists():
        python_link.symlink_to(sys.executable)
    environment["PATH"] = f"{bin_directory}{os.pathsep}{environment.get('PATH', '')}"
    if failing_compare:
        environment["STUB_COMPARE_FAILS"] = "1"
    if dry_run:
        environment["DRY_RUN"] = "1"
    return subprocess.run(["bash", str(root / "scripts" / JOB_SCRIPT.name), *arguments], cwd=root.parent, env=environment,
                          capture_output=True, text=True, timeout=120)


def calls(root: Path) -> list[str]:
    return (root / "calls.log").read_text().splitlines()


def test_the_dry_run_lists_the_count_step_between_stage_1_and_stage_2(sandbox):
    result = run_job(sandbox, dry_run=True)
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    position = {key: next(index for index, line in enumerate(lines) if line.startswith(key))
                for key in ("  1. graphs", "  then item 37b counts", "  2. brenda", "  3. delete")}
    assert position["  1. graphs"] < position["  then item 37b counts"] < position["  2. brenda"] < position["  3. delete"]
    assert "would be SKIPPED (no before build was given" in result.stdout
    assert not (sandbox / "runs").exists() and not (sandbox / "calls.log").exists(), "a dry run creates nothing"


def test_without_a_before_build_the_step_skips_with_a_logged_line_and_every_stage_runs(sandbox):
    result = run_job(sandbox)
    assert result.returncode == 0, result.stderr
    assert "skipped  item 37b counts: no before build was given" in result.stdout
    assert (sandbox / "runs/jobs/rebuild_v5.done").exists() and not (sandbox / "runs/jobs/rebuild_v5.failed").exists()
    assert not (sandbox / "runs/rebuild/v5/1b_counts_37b.done").exists()
    assert "no before build was given" in (sandbox / "runs/rebuild/v5/1b_counts_37b.log").read_text()
    assert calls(sandbox) == ["rebuild graphs", "rebuild brenda", "rebuild graphs", "rebuild descriptors", "rebuild fine"]


def test_a_before_build_that_is_not_a_directory_is_skipped_too(sandbox, tmp_path):
    result = run_job(sandbox, str(tmp_path / "not_built"))
    assert result.returncode == 0, result.stderr
    assert f"skipped  item 37b counts: the before build {tmp_path / 'not_built'} is not a directory" in result.stdout
    assert (sandbox / "runs/jobs/rebuild_v5.done").exists()


def test_the_counts_are_taken_on_the_stage_1_graphs_before_stage_3_deletes_them(sandbox, tmp_path):
    before = before_build(tmp_path)
    result = run_job(sandbox, str(before))
    assert result.returncode == 0, result.stderr
    graphs = default_graphs()
    assert calls(sandbox) == (["rebuild graphs"] + [f"count {graph}" for graph in graphs]
                              + ["rebuild brenda", "rebuild graphs", "rebuild descriptors", "rebuild fine"])
    counts = sandbox / "runs/rebuild/v5/counts_37b"
    for graph in graphs:
        record = json.loads((counts / f"{graph}.json").read_text())
        assert record["after_nodes_present"] and record["before"] == str(before.resolve() / graph)
        # the after side is the job's own data/processed, the graphs stage 1 built, and not the before build again
        assert record["after"] == str((sandbox / "data" / "processed" / graph).resolve())
    rows = [line.split("\t") for line in (counts / "summary.tsv").read_text().splitlines() if not line.startswith("#")]
    assert rows[0] == ["graph", "status", "detail"]
    assert [row[:2] for row in rows[1:]] == [[graph, "compared"] for graph in graphs] + [[V5_COMPOUND_GRAPH, "not_taken"]]
    assert (sandbox / "runs/rebuild/v5/1b_counts_37b.done").exists() and (sandbox / "runs/jobs/rebuild_v5.done").exists()

    # a relaunch takes nothing again: every stage's marker and the count step's are there
    (sandbox / "calls.log").unlink()
    (sandbox / "runs/jobs/rebuild_v5.done").unlink()
    again = run_job(sandbox, str(before))
    assert again.returncode == 0 and not (sandbox / "calls.log").exists()
    assert "skipped  item 37b counts: runs/rebuild/v5/1b_counts_37b.done exists" in again.stdout


def test_a_relative_before_build_is_read_where_the_job_was_started(sandbox, tmp_path):
    """The job moves to the repository root, so a relative path is made absolute first, against the directory the job
    was started from (the harness starts it from the repository root, scripts/resume_jobs.sh)."""
    before = before_build(tmp_path)
    result = run_job(sandbox, os.path.relpath(before, tmp_path))
    assert result.returncode == 0, result.stderr
    record = json.loads((sandbox / "runs/rebuild/v5/counts_37b" / f"{default_graphs()[0]}.json").read_text())
    assert record["before"] == str(before.resolve() / default_graphs()[0])


def test_a_relaunch_after_stage_2_takes_the_counts_missed_before_stage_3_deletes_the_graphs(sandbox, tmp_path):
    """A count that did not finish (a failure, or the container replaced) is taken by a relaunch that finds stages 1
    and 2 done, on the graphs stage 1 left, before stage 3 deletes them."""
    stage_directory = sandbox / "runs/rebuild/v5"
    stage_directory.mkdir(parents=True)
    for marker in ("1_graphs.done", "2_brenda.done"):
        (stage_directory / marker).write_text("2026-12-07T00:00:00Z\n")
    for graph in default_graphs():
        (sandbox / "data/processed" / graph).mkdir(parents=True)
        (sandbox / "data/processed" / graph / "nodes.parquet").write_bytes(b"")
    result = run_job(sandbox, str(before_build(tmp_path)))
    assert result.returncode == 0, result.stderr
    assert calls(sandbox) == [f"count {graph}" for graph in default_graphs()] + ["rebuild graphs", "rebuild descriptors", "rebuild fine"]
    # each count saw its graph, so it ran before stage 3 deleted the graphs (stage 4's stub builds them again later)
    for graph in default_graphs():
        assert json.loads((stage_directory / "counts_37b" / f"{graph}.json").read_text())["after_nodes_present"], graph
    assert (stage_directory / "1b_counts_37b.done").exists() and "deleted: " in (stage_directory / "3_delete.log").read_text()


def test_a_failed_count_is_logged_and_the_job_goes_on(sandbox, tmp_path):
    result = run_job(sandbox, str(before_build(tmp_path)), failing_compare=True)
    assert result.returncode == 0, result.stderr
    assert "FAILED   item 37b counts, exit 1; the job goes on" in result.stderr
    assert (sandbox / "runs/jobs/rebuild_v5.done").exists() and not (sandbox / "runs/jobs/rebuild_v5.failed").exists()
    assert not (sandbox / "runs/rebuild/v5/1b_counts_37b.done").exists()
    assert "rebuild fine" in calls(sandbox)


def test_once_stage_3_has_run_the_step_does_not_compare_the_rebuilt_graphs(sandbox, tmp_path):
    """A relaunch after stage 3 must not count stage 4's graphs, built on the regenerated BRENDA table, as 37b's."""
    (sandbox / "runs/rebuild/v5").mkdir(parents=True)
    for marker in ("1_graphs.done", "2_brenda.done", "3_delete.done"):
        (sandbox / "runs/rebuild/v5" / marker).write_text("2026-12-07T00:00:00Z\n")
    result = run_job(sandbox, str(before_build(tmp_path)))
    assert result.returncode == 0, result.stderr
    assert "skipped  item 37b counts: stage 3 has deleted the graphs it compares" in result.stdout
    assert not any(line.startswith("count ") for line in calls(sandbox))


def test_the_count_script_alone_skips_without_a_before_build_and_writes_nothing(tmp_path):
    output = tmp_path / "counts"
    result = subprocess.run(["bash", str(COUNT_SCRIPT), "", str(tmp_path), str(output)], capture_output=True, text=True, timeout=60)
    assert result.returncode == 2 and "skipped: no before build was given" in result.stdout
    assert not output.exists()


def test_the_jobs_own_data_processed_is_not_taken_as_the_before_build(sandbox):
    (sandbox / "data" / "processed").mkdir(parents=True)
    result = run_job(sandbox, str(sandbox / "data" / "processed"))
    assert result.returncode == 0, result.stderr
    assert "is this job's own data/processed" in result.stdout
    assert not any(line.startswith("count ") for line in calls(sandbox))
