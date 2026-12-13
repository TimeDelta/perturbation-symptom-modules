"""Check that the Human Protein Atlas downloads can be read the way the graph build reads them, right after
scripts/fetch_raw_sources.sh fetches them (27 November 2026; the third, the per-cluster file, since 12 December 2026).

Written after the raw fetch of 23 November 2026 brought a new HPA release whose single-nucleus file names 48 cluster
types, none of them a key of CELL_CLASS_OF_CLUSTER_TYPE as it then stood, so hpa_cell_class_table raised and the rebuild
would have stopped at its base graph, which every stage runs first (docs/data_layer_rebuild.md, addition of 27 November
2026). The 48 types have had a class each, or none, since 4 December 2026 (decision 9.155 (6) to (13)). A hash pin
cannot catch a new release by itself, because proteinatlas.org serves the current release at an unversioned address.
This check runs the build's own readers, so it fails when the build would, and it fails at fetch time instead of
partway into a rebuild.

It reads, and changes nothing. It exits 1 and names the problem when the region file has no brain region, the
cluster-type file has a cluster type with no cell class, the file lacks one of the cluster types 9.155 rules on (which
the readers alone would let through, building without that type), or HPA's Purkinje type cannot be read back as one
cluster's reads, which purkinje_neuron needs (siletti_cluster_classes.hpa_type_reads; 9.155 (13)). With
--brain-cluster-table it reads HPA's per-cluster file as the class builders do (siletti_cluster_classes.
read_hpa_normalisation; 9.155 (15)) and exits 1 when that reader refuses it: bytes other than version 26.0's, or a
file on which HPA's factor is not reproduced as the constant over the TMM. scripts/fetch_raw_sources.sh then writes an
UNREADABLE row to its report and exits 1 at the end.

From 28 November to 4 December 2026 a flag, --with-dopaminergic-reference, also ran the reader of
experiments/build_dopaminergic_expression.py, which needs a "splatter" cluster type to scale atlas cluster 395 against;
the dopaminergic class is HPA's own type since 9.155 (8), the build no longer runs that step, and the flag is gone.

Usage:
  PYTHONPATH=. python experiments/check_hpa_downloads.py \
    --region-table data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip \
    --cluster-type-table data/raw/hpa/rna_single_nuclei_cell_type/rna_single_nuclei_cell_type.tsv.zip
  PYTHONPATH=. python experiments/check_hpa_downloads.py \
    --brain-cluster-table data/raw/hpa/rna_single_nuclei_brain_cluster/rna_single_nuclei_brain_cluster.tsv.zip
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mechanistic_pathway_learning.graph.brain_expression_descriptors import (
    cluster_types_not_held, hpa_cell_class_table, hpa_region_table, read_hpa_cell_type_table, read_zipped_table)
from mechanistic_pathway_learning.graph.siletti_cluster_classes import PURKINJE_CLUSTER_TYPE, hpa_type_reads, read_hpa_normalisation


def problems_reading_hpa_downloads(region_table_path: Path, cluster_type_table_path: Path) -> list[str]:
    """What stops the build's HPA readers on these two files, one message per problem; empty when both read."""
    problems = []
    try:
        region_columns = hpa_region_table(read_zipped_table(region_table_path)).columns
        if len(region_columns) == 0:
            problems.append(f"{region_table_path}: no brain region")
    except Exception as error:  # the build's own reader failed: report its message as it is
        problems.append(f"{region_table_path}: {type(error).__name__}: {error}")
    try:
        cluster_table = read_hpa_cell_type_table(cluster_type_table_path)
    except Exception as error:
        return problems + [f"{cluster_type_table_path}: {type(error).__name__}: {error}"]
    try:
        hpa_cell_class_table(cluster_table)
    except Exception as error:
        problems.append(f"{cluster_type_table_path}: {type(error).__name__}: {error}")
    not_held = cluster_types_not_held(cluster_table)
    if not_held:
        problems.append(f"{cluster_type_table_path}: no rows of cluster types decision 9.155 rules on: {not_held}")
    if PURKINJE_CLUSTER_TYPE not in not_held:
        try:
            hpa_type_reads(cluster_table, PURKINJE_CLUSTER_TYPE)
        except Exception as error:
            problems.append(f"{cluster_type_table_path}: {type(error).__name__}: {error}")
    return problems


def problems_reading_hpa_brain_clusters(brain_cluster_table_path: Path, **reader_options) -> list[str]:
    """What stops the class builders' reader of HPA's per-cluster file (read_hpa_normalisation, whose keyword options
    pass through), one message; empty when it reads."""
    if not Path(brain_cluster_table_path).exists():
        return [f"{brain_cluster_table_path}: absent"]
    try:
        read_hpa_normalisation(brain_cluster_table_path, **reader_options)
    except Exception as error:  # the build's own reader failed: report its message as it is
        return [f"{brain_cluster_table_path}: {type(error).__name__}: {error}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--region-table", type=Path, help="rna_brain_region_hpa.tsv.zip (with --cluster-type-table)")
    parser.add_argument("--cluster-type-table", type=Path, help="rna_single_nuclei_cell_type.tsv.zip, HPA's per-type table (with --region-table)")
    parser.add_argument("--brain-cluster-table", type=Path, help="rna_single_nuclei_brain_cluster.tsv.zip, HPA version 26.0 (decision 9.155 (15))")
    arguments = parser.parse_args()
    if (arguments.region_table is None) != (arguments.cluster_type_table is None):
        parser.error("--region-table and --cluster-type-table go together")
    if arguments.region_table is None and arguments.brain_cluster_table is None:
        parser.error("name the region and cluster-type tables, the per-cluster table, or both")
    problems = []
    if arguments.region_table is not None:
        problems += problems_reading_hpa_downloads(arguments.region_table, arguments.cluster_type_table)
    if arguments.brain_cluster_table is not None:
        problems += problems_reading_hpa_brain_clusters(arguments.brain_cluster_table)
    for problem in problems:
        print(f"UNREADABLE {problem}", file=sys.stderr)
    if not problems:
        print("the build's readers read the Human Protein Atlas downloads named")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
