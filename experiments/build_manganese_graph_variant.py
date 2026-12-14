"""Build the manganese graph variant (mechanistic_pathway_learning/graph/manganese_extension.py) of a graph directory:
<graph-dir>_manganese with nodes, edges and relation types extended and a summary of what was connected.

Input: data/raw/uniprot/uniprot_human_manganese_cofactor.tsv.gz, the reviewed human proteins whose UniProt cofactor
annotation names Mn(2+) (pinned beside it). Node descriptors of the variant, when needed, are built with
experiments/build_node_descriptors.py --graph-dir <graph-dir>_manganese.

On a graph whose nodes carry the brain expression columns (build_physiology_graph annotated it), the expression
values are attached to the finished table, as experiments/build_neuronal_graph_variant.py attaches them to its own
(attach_expression_after_the_last_gene_node, amendment item 37b): every gene node takes its values from the expression
tables, so a gene node added here (manganese_extension.GENES_ADDED_WHEN_ABSENT: SLC30A10, when the graph lacks it)
carries them too, and every reaction then takes its brain expression value and flag from the catalysis edges the
finished table holds (build_physiology_graph.propagate_brain_expression_to_reactions, decision 9.169), so the transport
reactions added here take their transporters', MAR_MN2_EXPORT SLC30A10's among them. The options of the expression
tables and thresholds are the neuronal builder's, with the same defaults. A graph without those columns (the slice
lineage, copied from data/releases/v0.4) is written without them, and no table is read.

Until 14 December 2026 this builder only gave the reactions their catalysts' values (from 12 December 2026, decision
9.169), so SLC30A10 carried no value in this table and MAR_MN2_EXPORT took none, while
tests/test_expression_after_the_last_gene_stage.py's guard on the built graphs failed on graph_full_manganese, the
first graph of this kind built under item 37b (the v5 rebuild of 13 December 2026). The neuronal variant attached the
values again in its own table, so the graphs built from this one did not differ.

Usage:
  python experiments/build_manganese_graph_variant.py --graph-dirs data/processed/graph data/processed/graph_full
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from experiments.build_neuronal_graph_variant import attach_expression_after_the_last_gene_node
from mechanistic_pathway_learning.graph.build_physiology_graph import (
    BRAIN_EXPRESSION_MINIMUM_TPM,
    DEFAULT_CELL_CLASS_EXPRESSION_PATH,
    DEFAULT_GEO_PINEAL_DIRECTORY,
    DEFAULT_GTEX_MEDIAN_TPM_PATH,
    DEFAULT_HPA_BRAIN_REGION_PATH,
    DEFAULT_SILETTI_AGGREGATE_PATH,
    DEFAULT_SILETTI_SPLATTER_PATH,
    DETECTION_THRESHOLD_NCPM,
    HPA_BRAIN_REGION_THRESHOLD_COLUMN,
    HPA_BRAIN_REGION_VALUE_COLUMNS,
    load_expression_tables,
)
from mechanistic_pathway_learning.graph.manganese_extension import add_manganese, manganese_enzymes
from mechanistic_pathway_learning.graph.siletti_cluster_classes import DEFAULT_HPA_BRAIN_CLUSTER_PATH


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dirs", type=Path, nargs="+", default=[Path("data/processed/graph"), Path("data/processed/graph_full")])
    parser.add_argument("--cofactor-table", type=Path, default=Path("data/raw/uniprot/uniprot_human_manganese_cofactor.tsv.gz"))
    # the expression tables and thresholds, read only for a graph whose nodes carry the expression columns: the options
    # of experiments/build_neuronal_graph_variant.py, with its defaults, which are the base build's
    parser.add_argument("--brain-expression", type=Path, default=DEFAULT_GTEX_MEDIAN_TPM_PATH)
    parser.add_argument("--hpa-brain-region", type=Path, default=DEFAULT_HPA_BRAIN_REGION_PATH)
    parser.add_argument("--hpa-brain-region-column", choices=HPA_BRAIN_REGION_VALUE_COLUMNS, default=HPA_BRAIN_REGION_THRESHOLD_COLUMN)
    parser.add_argument("--minimum-brain-tpm", type=float, default=BRAIN_EXPRESSION_MINIMUM_TPM)
    parser.add_argument("--cell-class-expression", type=Path, default=DEFAULT_CELL_CLASS_EXPRESSION_PATH)
    parser.add_argument("--geo-pineal-dir", type=Path, default=DEFAULT_GEO_PINEAL_DIRECTORY)
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH)
    parser.add_argument("--siletti-splatter", type=Path, default=DEFAULT_SILETTI_SPLATTER_PATH)
    parser.add_argument("--hpa-brain-cluster", type=Path, default=DEFAULT_HPA_BRAIN_CLUSTER_PATH)
    parser.add_argument("--cell-class-detection-threshold-ncpm", type=float, default=DETECTION_THRESHOLD_NCPM)
    arguments = parser.parse_args()
    expression_tables = None  # read once, for the first graph that carries the expression columns
    required, alternative = manganese_enzymes(pd.read_csv(arguments.cofactor_table, sep="\t"))
    for graph_directory in arguments.graph_dirs:
        output_directory = graph_directory.parent / f"{graph_directory.name}_manganese"
        output_directory.mkdir(parents=True, exist_ok=True)
        nodes, edges = pd.read_parquet(graph_directory / "nodes.parquet"), pd.read_parquet(graph_directory / "edges.parquet")
        relation_types = json.loads((graph_directory / "relation_types.json").read_text())
        new_nodes, new_edges, new_relations, summary = add_manganese(nodes, edges, relation_types, required)
        base_is_annotated = "brain_expression_known" in nodes.columns
        if base_is_annotated and expression_tables is None:
            expression_tables = load_expression_tables(
                arguments.brain_expression, arguments.hpa_brain_region, arguments.hpa_brain_region_column, arguments.cell_class_expression,
                arguments.geo_pineal_dir, arguments.siletti_aggregate, arguments.siletti_splatter, arguments.hpa_brain_cluster)
        # amendment item 37b on the finished table, which ends with decision 9.169's rule for every reaction
        new_nodes, expression_annotation = attach_expression_after_the_last_gene_node(
            new_nodes, new_edges, expression_tables, base_is_annotated, arguments.minimum_brain_tpm, arguments.cell_class_detection_threshold_ncpm)
        new_nodes.to_parquet(output_directory / "nodes.parquet")
        new_edges.to_parquet(output_directory / "edges.parquet")
        (output_directory / "relation_types.json").write_text(json.dumps(new_relations, indent=1) + "\n")
        summary.update(source_graph=str(graph_directory), proteins_requiring_manganese=len(required), proteins_accepting_manganese_among_other_metals=len(alternative),
                       nodes_added=len(new_nodes) - len(nodes), edges_added=len(new_edges) - len(edges), expression_annotation=expression_annotation)
        (output_directory / "manganese_extension_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
        print(output_directory, json.dumps({key: value for key, value in summary.items() if key != "cofactor_enzymes_absent_from_graph"}, indent=1))


if __name__ == "__main__":
    main()
