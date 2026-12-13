"""The two stopping statuses scripts/fetch_raw_sources.sh gained on 27 November 2026, after the raw fetch of 23
November brought a Human Protein Atlas release the build cannot read (docs/data_layer_rebuild.md): SHORT, for a body
too small to be a real download, and UNREADABLE, when experiments/check_hpa_downloads.py cannot read the HPA files
with the build's own readers.

The fetch function is taken from the script itself and run by bash against file:// addresses, so the test exercises
the code the script runs rather than a copy of it. Since 4 December 2026 the 48 cluster types of the pinned release take
a class or none (decision 9.155), so the release reads, and the check also names a missing ruled type and a Purkinje type
whose reads cannot be recovered. Since 12 December 2026 it also reads HPA's per-cluster file, a build input under
decision 9.155 (15), with the class builders' own reader.
"""
import hashlib
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd
import pytest

from experiments.check_hpa_downloads import problems_reading_hpa_brain_clusters, problems_reading_hpa_downloads
from mechanistic_pathway_learning.graph.brain_expression_descriptors import CELL_CLASS_OF_CLUSTER_TYPE, CLUSTER_TYPES_IN_NO_CLASS
from mechanistic_pathway_learning.graph.siletti_cluster_classes import PURKINJE_CLUSTER_TYPE

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
FETCH_SCRIPT_TEXT = (REPOSITORY_ROOT / "scripts" / "fetch_raw_sources.sh").read_text()


def fetch_function_and_threshold() -> str:
    """The script's SHORTEST_PLAUSIBLE_DOWNLOAD_BYTES assignment and its fetch() function, as bash source."""
    threshold_line = re.search(r"^SHORTEST_PLAUSIBLE_DOWNLOAD_BYTES=\d+$", FETCH_SCRIPT_TEXT, re.MULTILINE).group(0)
    function_text = re.search(r"^fetch\(\) \{\n.*?^\}\n", FETCH_SCRIPT_TEXT, re.MULTILINE | re.DOTALL).group(0)
    return threshold_line + "\n" + function_text


def run_fetch(tmp_path: Path, source_bytes: bytes, recorded_sha256: str = "-") -> tuple[int, str, Path]:
    """Run the script's fetch() on one file:// source; return its exit status, the report's status and the destination."""
    source_path = tmp_path / "source.bin"
    source_path.write_bytes(source_bytes)
    destination_path = tmp_path / "raw" / "download.bin"
    report_path = tmp_path / "report.tsv"
    report_path.write_text("path\tbytes\tsha256\trecorded_sha256\tstatus\n")
    bash_source = (f"set -uo pipefail\nreport_path='{report_path}'\n{fetch_function_and_threshold()}\n"
                   f"fetch '{destination_path}' 'file://{source_path}' '{recorded_sha256}'\n")
    completed = subprocess.run(["bash", "-c", bash_source], capture_output=True, text=True)
    report_status = report_path.read_text().splitlines()[-1].split("\t")[-1]
    return completed.returncode, report_status, destination_path


def test_a_short_body_with_no_recorded_hash_is_set_aside_and_stops(tmp_path):
    exit_status, report_status, destination_path = run_fetch(tmp_path, b"error\n")
    assert (exit_status, report_status) == (1, "SHORT")
    assert not destination_path.exists()
    assert destination_path.with_name(destination_path.name + ".short").read_bytes() == b"error\n"


def test_a_short_body_whose_hash_is_the_recorded_one_is_kept(tmp_path):
    small_but_pinned = b"x" * 10
    exit_status, report_status, destination_path = run_fetch(
        tmp_path, small_but_pinned, hashlib.sha256(small_but_pinned).hexdigest())
    assert (exit_status, report_status) == (0, "fetched")
    assert destination_path.read_bytes() == small_but_pinned


def test_a_body_at_the_threshold_is_an_ordinary_download(tmp_path):
    threshold = int(re.search(r"^SHORTEST_PLAUSIBLE_DOWNLOAD_BYTES=(\d+)$", FETCH_SCRIPT_TEXT, re.MULTILINE).group(1))
    exit_status, report_status, destination_path = run_fetch(tmp_path, b"y" * threshold)
    assert (exit_status, report_status) == (0, "fetched")
    assert destination_path.stat().st_size == threshold


def test_the_script_stops_on_the_new_statuses_and_checks_hpa_after_fetching_it():
    assert re.search(r"grep -q -P '\\t\(FAILED\|SHORT\|UNREADABLE\)\$' \"\$report_path\"", FETCH_SCRIPT_TEXT)
    second_hpa_fetch = FETCH_SCRIPT_TEXT.index('fetch "$hpa_cluster_type_table_path"')
    hpa_check = FETCH_SCRIPT_TEXT.index("experiments/check_hpa_downloads.py --region-table")
    unreadable_row = FETCH_SCRIPT_TEXT.index("UNREADABLE\\n' \"$hpa_cluster_type_table_path\"")
    assert second_hpa_fetch < hpa_check < unreadable_row


def write_zipped_table(path: Path, table: pd.DataFrame) -> Path:
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(path.stem, table.to_csv(sep="\t", index=False))
    return path


@pytest.fixture
def region_table_path(tmp_path):
    return write_zipped_table(tmp_path / "rna_brain_region_hpa.tsv.zip", pd.DataFrame({
        "Gene": ["ENSG01", "ENSG01"], "Gene name": ["A", "A"], "Brain region": ["cerebellum", "pons"],
        "TPM": [1.0, 2.0], "pTPM": [1.0, 2.0], "nTPM": [1.0, 2.0]}))


def release_table(cluster_types: list[str], purkinje_values: tuple[float, ...] = (2.4, 4.8, 0.0)) -> pd.DataFrame:
    """A cluster-type table holding the named types for three genes, each at 3.0 nCPM, except the Purkinje type, whose
    values are whole numbers of one-read steps as one cluster's are (siletti_cluster_classes.hpa_type_reads)."""
    rows = []
    for cluster_type in cluster_types:
        values = purkinje_values if cluster_type == PURKINJE_CLUSTER_TYPE else (3.0, 3.0, 3.0)
        for gene_index, value in enumerate(values):
            rows.append({"Gene": f"ENSG0{gene_index}", "Gene name": f"G{gene_index}", "Cluster type": cluster_type, "nCPM": value})
    return pd.DataFrame(rows)


RULED_CLUSTER_TYPES = sorted(set(CELL_CLASS_OF_CLUSTER_TYPE) | set(CLUSTER_TYPES_IN_NO_CLASS))


def test_the_release_decision_9155_rules_on_reads(tmp_path, region_table_path):
    cluster_type_table_path = write_zipped_table(tmp_path / "rna_single_nuclei_cluster_type.tsv.zip", release_table(RULED_CLUSTER_TYPES))
    assert problems_reading_hpa_downloads(region_table_path, cluster_type_table_path) == []


def test_a_cluster_type_the_code_does_not_map_is_named(tmp_path, region_table_path):
    cluster_type_table_path = write_zipped_table(tmp_path / "rna_single_nuclei_cluster_type.tsv.zip",
                                                 release_table(RULED_CLUSTER_TYPES + ["a cluster type of a later release"]))
    problems = problems_reading_hpa_downloads(region_table_path, cluster_type_table_path)
    assert len(problems) == 1
    assert "cluster types with no cell class" in problems[0]
    assert "a cluster type of a later release" in problems[0]


def test_a_release_without_a_ruled_type_is_named(tmp_path, region_table_path):
    """A release that drops or renames a type 9.155 rules on passes hpa_cell_class_table, which refuses only an unknown
    type, and would build without it; the check names it (4 December 2026)."""
    without = [cluster_type for cluster_type in RULED_CLUSTER_TYPES if cluster_type != "orexinergic"]
    cluster_type_table_path = write_zipped_table(tmp_path / "rna_single_nuclei_cluster_type.tsv.zip", release_table(without))
    problems = problems_reading_hpa_downloads(region_table_path, cluster_type_table_path)
    assert problems == [f"{cluster_type_table_path}: no rows of cluster types decision 9.155 rules on: ['orexinergic']"]


def test_a_purkinje_type_that_is_not_one_clusters_reads_is_named(tmp_path, region_table_path):
    """purkinje_neuron needs HPA's Purkinje reads back from the published values (9.155 (13)); values that are not whole
    numbers of one step are named at fetch time."""
    cluster_type_table_path = write_zipped_table(tmp_path / "rna_single_nuclei_cluster_type.tsv.zip",
                                                 release_table(RULED_CLUSTER_TYPES, purkinje_values=(2.4, 4.8, 7.2, 9.6, 12.0, 13.2, 0.0)))
    problems = problems_reading_hpa_downloads(region_table_path, cluster_type_table_path)
    assert len(problems) == 1 and PURKINJE_CLUSTER_TYPE in problems[0] and "not one cluster's counts" in problems[0]


def test_the_check_run_as_the_fetch_script_runs_it(tmp_path, region_table_path):
    """experiments/check_hpa_downloads.py run as scripts/fetch_raw_sources.sh runs it (PYTHONPATH=. from the root, as a
    file, with no flag): exit 0 on a release that reads, exit 1 naming the problem on one that does not. The tests above
    call the function, so a main() or an import the script could not resolve would pass them."""
    readable = write_zipped_table(tmp_path / "readable.tsv.zip", release_table(RULED_CLUSTER_TYPES))
    unreadable = write_zipped_table(tmp_path / "unreadable.tsv.zip", release_table(RULED_CLUSTER_TYPES + ["splatter"]))
    environment = {"PYTHONPATH": ".", "PATH": "/usr/bin:/bin:/usr/local/bin"}
    for path, expected_status in ((readable, 0), (unreadable, 1)):
        completed = subprocess.run([sys.executable, "experiments/check_hpa_downloads.py", "--region-table", str(region_table_path),
                                    "--cluster-type-table", str(path)], cwd=REPOSITORY_ROOT, env=environment, capture_output=True, text=True)
        assert completed.returncode == expected_status, completed.stderr
    assert f"UNREADABLE {unreadable}: ValueError: cluster types with no cell class: ['splatter']" in completed.stderr


def test_the_script_runs_the_check_with_no_flag():
    """From 28 November to 4 December 2026 the script passed --with-dopaminergic-reference under --with-cellxgene; the
    dopaminergic class is HPA's own type since decision 9.155 (8) and the flag is gone from both."""
    check_line = next(line for line in FETCH_SCRIPT_TEXT.splitlines() if "experiments/check_hpa_downloads.py --region-table" in line)
    assert check_line.rstrip().endswith('--cluster-type-table "$hpa_cluster_type_table_path"; then')
    assert "hpa_check_dopaminergic_reference_flag" not in FETCH_SCRIPT_TEXT
    assert "--with-dopaminergic-reference" not in (REPOSITORY_ROOT / "experiments" / "check_hpa_downloads.py").read_text().split('"""')[2]


def test_the_script_fetches_hpas_per_cluster_file_and_checks_it():
    """9.155 (15): HPA's per-cluster file of version 26.0 is pinned by SHA-256 and read by the class builders' reader
    right after it is fetched, so a later release is reported UNREADABLE at fetch time."""
    fetch_line = FETCH_SCRIPT_TEXT.index('fetch "$hpa_brain_cluster_table_path" "https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip" '
                                         '6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6')
    check_line = FETCH_SCRIPT_TEXT.index('experiments/check_hpa_downloads.py --brain-cluster-table "$hpa_brain_cluster_table_path"')
    unreadable_row = FETCH_SCRIPT_TEXT.index("UNREADABLE\\n' \"$hpa_brain_cluster_table_path\"")
    assert fetch_line < check_line < unreadable_row


def test_the_per_cluster_check_names_what_the_reader_refuses(tmp_path):
    other_release = tmp_path / "rna_single_nuclei_brain_cluster.tsv.zip"
    with zipfile.ZipFile(other_release, "w") as archive:
        archive.writestr("rna_single_nuclei_brain_cluster.tsv", "Gene\tGene name\tBrain region\tCluster\tCell type\tRead count\tnCPM\n")
    problems = problems_reading_hpa_brain_clusters(other_release)
    assert len(problems) == 1 and "not HPA version 26.0's" in problems[0]
    assert problems_reading_hpa_brain_clusters(tmp_path / "absent.zip") == [f"{tmp_path / 'absent.zip'}: absent"]
    environment = {"PYTHONPATH": ".", "PATH": "/usr/bin:/bin:/usr/local/bin"}
    completed = subprocess.run([sys.executable, "experiments/check_hpa_downloads.py", "--brain-cluster-table", str(other_release)],
                               cwd=REPOSITORY_ROOT, env=environment, capture_output=True, text=True)
    assert completed.returncode == 1 and f"UNREADABLE {other_release}: ValueError" in completed.stderr
    completed = subprocess.run([sys.executable, "experiments/check_hpa_downloads.py", "--region-table", str(other_release)],
                               cwd=REPOSITORY_ROOT, env=environment, capture_output=True, text=True)
    assert completed.returncode == 2 and "go together" in completed.stderr
