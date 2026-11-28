"""Per-node cell-class weights for --cell-class-weights of experiments/run_main_model.py (the cell-class propagation
channels: mechanistic_pathway_learning/graph/brain_expression_weights.py).

Classes: the 10 Human Protein Atlas single-nucleus classes (brain_expression_descriptors.hpa_cell_class_table), the
dopaminergic class (experiments/build_dopaminergic_expression.py), the peripheral endocrine classes of
graph/peripheral_cell_classes.py (thyroid and pancreatic islet from the GTEx tissue medians and pineal from the six
human pineal glands of GEO GSE100472, each placed on the nCPM scale as that module states, and, since amendment item
37b, six pituitary lineage classes from HPA's single-cell-type table, --hpa-single-cell-type, in place of the GTEx
pituitary), the atlas classes of graph/siletti_cluster_classes.py (the noradrenergic class, cluster 398, of decision
9.76; the serotonergic, Purkinje, medial habenula and histaminergic classes, clusters 397, 314, 334 and 432, of item
37b; and item 37b's three cholinergic classes, summed from subclusters of cluster 400 in the atlas's Splatter file,
--siletti-splatter), and an all_cells class of weight 1. --no-peripheral-classes restores the eleven brain classes
(decision 9.76). A source that is absent builds without its classes, and the summary says which were read. Writes a parquet
indexed by node_id with one column per class, outside the graph directory, and a JSON summary with the weight
distribution per class and per node type, the weights of a few anchor genes and the peripheral scale factors.

Usage:
  python experiments/build_cell_class_weights.py --graph-dir data/processed/graph_full_neuronal \
      --output data/processed/cell_class_weights/full_neuronal_cell_class_weights.parquet
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import (
    add_dopaminergic_class, gene_node_ensembl_ids, hpa_cell_class_table, read_zipped_table, unambiguous_symbol_to_ensembl)
from mechanistic_pathway_learning.graph.brain_expression_weights import (
    DETECTION_THRESHOLD_NCPM, extracellular_pool_nodes, node_cell_class_weights)
from mechanistic_pathway_learning.graph.curated_mechanisms import (
    DEFAULT_ALTERNATIVE_MEMBERS_PATH, alternative_member_groups, read_alternative_members)
from mechanistic_pathway_learning.graph.peripheral_cell_classes import (
    DEFAULT_GEO_PINEAL_DIRECTORY, DEFAULT_GTEX_PATH, DEFAULT_HPA_SINGLE_CELL_TYPE_PATH, add_peripheral_classes)
from mechanistic_pathway_learning.graph.siletti_cluster_classes import (
    DEFAULT_SILETTI_AGGREGATE_PATH, DEFAULT_SILETTI_SPLATTER_PATH, add_atlas_cluster_classes, add_atlas_subcluster_classes)

ANCHOR_GENES = ["TH", "SLC6A3", "DDC", "GAD1", "SLC17A7", "AQP4", "MBP", "PAH", "OTC", "GCH1", "MAOA", "DRD2",
                "FOXE1", "CRX", "ALX3", "ALX1", "PHOX2A", "TBX1", "TPO", "AANAT", "INS", "PRL", "DBH", "SLC6A2", "PHOX2B"]  # the last thirteen: decision 9.76


def assemble_class_expression(hpa_cluster_type: Path, dopaminergic_expression: Path, gtex: Path | None, geo_pineal_directory: Path | None,
                              siletti_aggregate: Path | None = None, hpa_single_cell_type: Path | None = None,
                              siletti_splatter: Path | None = None) -> tuple[pd.DataFrame, dict]:
    """The Ensembl-indexed class expression table the weights are built from, columns named by class without the class_
    prefix, and the peripheral classes' summary. experiments/write_expression_tables.py assembles the same table."""
    class_expression = add_dopaminergic_class(hpa_cell_class_table(read_zipped_table(hpa_cluster_type)),
                                              pd.read_parquet(dopaminergic_expression)["ncpm_aligned"])
    class_expression, peripheral_summary = add_peripheral_classes(class_expression, gtex, geo_pineal_directory, hpa_single_cell_type)
    class_expression, peripheral_summary["atlas_cluster_classes"] = add_atlas_cluster_classes(class_expression, siletti_aggregate)
    class_expression, peripheral_summary["atlas_subcluster_classes"] = add_atlas_subcluster_classes(class_expression, siletti_splatter)
    class_expression.columns = [column.removeprefix("class_") for column in class_expression.columns]
    return class_expression, peripheral_summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph"))
    parser.add_argument("--hpa-region", type=Path, default=Path("data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip"),
                        help="only its symbol-to-Ensembl table is used, to place gene nodes named by symbol")
    parser.add_argument("--hpa-cluster-type", type=Path, default=Path("data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip"))
    parser.add_argument("--dopaminergic-expression", type=Path, default=Path("data/processed/brain_expression/dopaminergic_siletti_cluster395.parquet"))
    parser.add_argument("--gtex", type=Path, default=DEFAULT_GTEX_PATH, help="GTEx median TPM: the thyroid and pancreatic islet classes")
    parser.add_argument("--geo-pineal-dir", type=Path, default=DEFAULT_GEO_PINEAL_DIRECTORY,
                        help="GEO GSE100472 raw counts and NCBI annotation (owner-supplied): the pineal class; an absent path builds without it")
    parser.add_argument("--hpa-single-cell-type", type=Path, default=DEFAULT_HPA_SINGLE_CELL_TYPE_PATH,
                        help="HPA's single-cell-type table: the six pituitary lineage classes (amendment item 37b); an absent path builds without them")
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH,
                        help="the adult human brain atlas's genes x clusters aggregate: the noradrenergic_neuron class (cluster 398) and item 37b's "
                             "four cluster classes (397, 314, 334, 432); an absent path builds without them")
    parser.add_argument("--siletti-splatter", type=Path, default=DEFAULT_SILETTI_SPLATTER_PATH,
                        help="the atlas's CELLxGENE Splatter supercluster file (fetch_raw_sources.sh --with-cellxgene): item 37b's three cholinergic classes "
                             "from subclusters of cluster 400; an absent path builds without them")
    parser.add_argument("--no-peripheral-classes", action="store_true", help="the eleven brain classes alone, the table before decision 9.76 (the atlas classes left out too)")
    parser.add_argument("--half-saturation", type=float, default=DETECTION_THRESHOLD_NCPM)
    parser.add_argument("--no-all-cells-class", action="store_true")
    parser.add_argument("--no-complex-limiting-member", action="store_true",
                        help="leave every protein complex flat at weight 1, the behaviour before decision 4.2")
    parser.add_argument("--alternative-members-table", type=Path, default=DEFAULT_ALTERNATIVE_MEMBERS_PATH,
                        help="curated alternative members (decision 9.68 (a)); within a complex each primary and its alternatives count as one "
                             "member whose expression is the largest of theirs. Rows whose genes the graph lacks are ignored")
    parser.add_argument("--no-alternative-members", action="store_true",
                        help="take the complex minimum over every member, alternatives included, the behaviour before decision 9.68 (a)")
    parser.add_argument("--output", type=Path, default=Path("data/processed/cell_class_weights/slice_cell_class_weights.parquet"))
    arguments = parser.parse_args()

    nodes = pd.read_parquet(arguments.graph_dir / "nodes.parquet")
    region_table = read_zipped_table(arguments.hpa_region)
    symbol_to_ensembl = unambiguous_symbol_to_ensembl(region_table["Gene name"], region_table["Gene"])
    class_expression, peripheral_summary = assemble_class_expression(
        arguments.hpa_cluster_type, arguments.dopaminergic_expression,
        None if arguments.no_peripheral_classes else arguments.gtex, None if arguments.no_peripheral_classes else arguments.geo_pineal_dir,
        None if arguments.no_peripheral_classes else arguments.siletti_aggregate,
        None if arguments.no_peripheral_classes else arguments.hpa_single_cell_type,
        None if arguments.no_peripheral_classes else arguments.siletti_splatter)
    member_edges = None if arguments.no_complex_limiting_member else \
        pd.read_parquet(arguments.graph_dir / "edges.parquet", columns=["source_id", "target_id", "relation_type"])
    graph_nodes = set(nodes.node_id)
    alternative_groups = [] if arguments.no_alternative_members or not arguments.alternative_members_table.exists() else \
        [group for group in alternative_member_groups(read_alternative_members(arguments.alternative_members_table)) if group <= graph_nodes]
    weights = node_cell_class_weights(nodes, class_expression, symbol_to_ensembl, arguments.half_saturation,
                                      include_all_cells_class=not arguments.no_all_cells_class,
                                      member_edges=member_edges, alternative_groups=alternative_groups)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    weights.to_parquet(arguments.output)

    node_type = nodes.set_index("node_id").node_type.reindex(weights.index)
    is_gene = (node_type == "gene").to_numpy()
    gene_symbols = nodes.set_index("node_id").gene_symbol.reindex(weights.index)
    gene_ensembl = gene_node_ensembl_ids(nodes, symbol_to_ensembl)
    anchors = {}
    for symbol in ANCHOR_GENES:
        rows = weights[is_gene & (gene_symbols == symbol).to_numpy()]
        anchors[symbol] = None if rows.empty else {column: round(float(value), 3) for column, value in rows.iloc[0].items()}
    summary = {
        "output": str(arguments.output), "graph_dir": str(arguments.graph_dir), "classes": list(weights.columns),
        "half_saturation_ncpm": arguments.half_saturation, "peripheral_classes": peripheral_summary,
        "alternative_member_groups": [sorted(group) for group in alternative_groups],
        "gene_nodes": int(is_gene.sum()), "gene_nodes_with_expression": int(gene_ensembl[is_gene].isin(class_expression.index).sum()),
        "extracellular_pool_nodes": int(extracellular_pool_nodes(nodes).sum()),
        "mean_weight_by_node_type": {str(name): {column: round(float(value), 3) for column, value in group.mean().items()}
                                     for name, group in weights.groupby(node_type.to_numpy())},
        "fraction_below_0.1_by_node_type": {str(name): {column: round(float(value), 3) for column, value in (group < 0.1).mean().items()}
                                            for name, group in weights.groupby(node_type.to_numpy())},
        "anchor_genes": anchors,
    }
    arguments.output.with_suffix(".summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: summary[key] for key in ("output", "classes", "gene_nodes", "gene_nodes_with_expression", "extracellular_pool_nodes")}, indent=2))
    print(json.dumps(summary["fraction_below_0.1_by_node_type"], indent=1))
    print(json.dumps({symbol: summary["anchor_genes"][symbol] for symbol in ("TH", "AQP4", "PAH", "FOXE1", "CRX", "ALX3", "ALX1")}, indent=1))


if __name__ == "__main__":
    main()
