"""Append brain region and brain cell-class expression (mechanistic_pathway_learning/graph/brain_expression_descriptors.py)
to a graph's node descriptor table, for --node-descriptors of experiments/run_main_model.py.

Writes a new table outside the graph directory, so the graph that running jobs read is not touched, and a JSON summary
beside it with the coverage of the gene and reaction blocks and the values of a few anchor genes.

The class columns are the brain classes of decision 9.155 (graph/siletti_cluster_classes.brain_cell_class_table): the
17 classes of HPA's cluster types, purkinje_neuron among them as the class 9.155 (13) rules, which needs the atlas
aggregate (--siletti-aggregate) and, for the scale of its atlas half, HPA's per-cluster file (--hpa-brain-cluster;
9.155 (15)); without either the Purkinje column is left out and the summary says so. The table stored
beside purkinje_neuron is written beside the output (<output>.purkinje_neuron.parquet) and its summary goes in the JSON.
The classes taken from the atlas alone (serotonergic, medial habenula, the three cholinergic ones) and the peripheral
classes are not descriptor columns; they are cell-class weights only (experiments/build_cell_class_weights.py), as the
noradrenergic atlas class was until 4 December 2026. Until 4 December 2026 class_dopaminergic_neuron came from
experiments/build_dopaminergic_expression.py (--dopaminergic-expression); it is HPA's own type since 9.155 (8).

A gene node reads each source table by its own Ensembl id when the table holds it, else by its symbol through that
table's maps in order (brain_expression_descriptors.descriptor_symbol_maps), and each table gets an alias row for a gene
node's own id it lacks but holds under its symbol's id (add_identifier_aliases), so the Human-GEM rules naming that id
read the same value; the summary lists the alias rows. Until 14 December 2026 a gene node took one id for every table
and the tables had no alias rows.

Usage:
  python experiments/build_brain_expression_descriptors.py --graph-dir data/processed/graph \
      --output data/processed/node_descriptors/slice_descriptors_brain_expression.parquet
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import (
    DEFAULT_HPA_CELL_TYPE_PATH, REGION_COLUMN_PREFIX, assemble_gene_expression, brain_expression_blocks, descriptor_symbol_maps,
    gene_node_ensembl_ids, held_identifiers, read_hpa_cell_type_table, read_zipped_table)
from mechanistic_pathway_learning.graph.siletti_cluster_classes import (
    DEFAULT_HPA_BRAIN_CLUSTER_PATH, DEFAULT_SILETTI_AGGREGATE_PATH, PURKINJE_CLASS, brain_cell_class_table, read_hpa_normalisation)

ANCHOR_GENES = ["PAH", "OTC", "CPS1", "GCH1", "TH", "DDC", "DBH", "MAOA", "COMT", "SLC6A3", "SLC18A2", "GAD1", "ALDH5A1",
                "ATP1A3", "SLC12A5"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph"))
    parser.add_argument("--base-descriptors", type=Path, default=None,
                        help="descriptor table to extend (default <graph-dir>/node_descriptors.parquet); --no-base-descriptors gives the brain blocks alone")
    parser.add_argument("--no-base-descriptors", action="store_true")
    parser.add_argument("--gtex", type=Path, default=Path("data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz"))
    parser.add_argument("--hpa-region", type=Path, default=Path("data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip"))
    parser.add_argument("--hpa-cluster-type", type=Path, default=DEFAULT_HPA_CELL_TYPE_PATH)
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH,
                        help="the adult human brain atlas's genes x clusters aggregate: the 31 nuclei of cluster 314 that purkinje_neuron "
                             "takes beside HPA's 11 (decision 9.155 (13)); an absent path leaves the Purkinje column out")
    parser.add_argument("--hpa-brain-cluster", type=Path, default=DEFAULT_HPA_BRAIN_CLUSTER_PATH,
                        help="HPA's per-cluster file of version 26.0: HPA's own normalisation, which puts purkinje_neuron's atlas half on "
                             "HPA's scale (decision 9.155 (15)); an absent path leaves the Purkinje column out")
    parser.add_argument("--output", type=Path, default=Path("data/processed/node_descriptors/slice_descriptors_brain_expression.parquet"))
    arguments = parser.parse_args()

    nodes = pd.read_parquet(arguments.graph_dir / "nodes.parquet")
    region_table = read_zipped_table(arguments.hpa_region)
    hpa_normalisation = read_hpa_normalisation(arguments.hpa_brain_cluster) if arguments.siletti_aggregate.exists() else None
    cell_type_table = read_hpa_cell_type_table(arguments.hpa_cluster_type)
    cell_class_table, purkinje_stored, class_summary = brain_cell_class_table(cell_type_table, arguments.siletti_aggregate, hpa_normalisation)
    symbol_maps_of_source = descriptor_symbol_maps(region_table, arguments.gtex, cell_type_table)
    gene_expression, alias_rows = assemble_gene_expression(nodes, arguments.gtex, region_table, cell_class_table, symbol_maps_of_source)
    blocks = brain_expression_blocks(nodes, gene_expression, symbol_maps_of_source=symbol_maps_of_source)
    # the id each gene node reads the region table by, for the counts and the anchors below
    region_columns_of_table = [column for column in gene_expression.columns if column.startswith(REGION_COLUMN_PREFIX)]
    region_ensembl = gene_node_ensembl_ids(nodes, symbol_maps_of_source["region_"], held_identifiers(gene_expression[region_columns_of_table]))
    gene_ensembl = region_ensembl[(nodes.node_type == "gene").to_numpy()]
    if arguments.no_base_descriptors:
        table = blocks
    else:
        base = pd.read_parquet(arguments.base_descriptors or arguments.graph_dir / "node_descriptors.parquet")
        table = pd.concat([base.loc[blocks.index], blocks], axis=1)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    table.to_parquet(arguments.output)
    if purkinje_stored is not None:
        purkinje_stored.to_parquet(arguments.output.with_suffix(f".{PURKINJE_CLASS}.parquet"))

    is_gene = (nodes.node_type == "gene").to_numpy()
    is_reaction = (nodes.node_type == "reaction").to_numpy()
    anchors = {}
    node_symbol_to_ensembl = dict(zip(nodes.gene_symbol[is_gene], gene_ensembl))
    for symbol in ANCHOR_GENES:
        ensembl = node_symbol_to_ensembl.get(symbol)
        if ensembl is None or ensembl not in gene_expression.index:
            anchors[symbol] = None
            continue
        raw = gene_expression.loc[ensembl]
        anchors[symbol] = {column: round(float(raw[column]), 1) for column in ["gtex_brain_max", "gtex_other_max"]}
        region_columns = [column for column in raw.index if column.startswith("region_")]
        class_columns = [column for column in raw.index if column.startswith("class_")]
        anchors[symbol]["top_region"] = str(raw[region_columns].astype(float).idxmax()) if raw[region_columns].notna().any() else None
        anchors[symbol]["top_cell_class"] = str(raw[class_columns].astype(float).idxmax()) if raw[class_columns].notna().any() else None
    summary = {
        "output": str(arguments.output), "graph_dir": str(arguments.graph_dir), "nodes": len(table), "columns": len(table.columns),
        "cell_classes": class_summary,
        "purkinje_neuron_stored": None if purkinje_stored is None else str(arguments.output.with_suffix(f".{PURKINJE_CLASS}.parquet")),
        "brain_columns": [column for column in blocks.columns],
        "gene_nodes": int(is_gene.sum()), "gene_nodes_without_own_ensembl_id": int(nodes.ensembl_gene_id[is_gene].isna().sum()),
        "gene_nodes_resolved_by_symbol": int((nodes.ensembl_gene_id[is_gene].isna() & gene_ensembl.notna().to_numpy()).sum()),
        "gene_nodes_with_expression": int(blocks.loc[is_gene, "gene_brain_has_expression"].sum()),
        "gene_nodes_with_a_value_per_source": {prefix: int((blocks.loc[is_gene, [f"gene_brain_{column}" for column in gene_expression.columns
                                                                                  if column.startswith(prefix)]] != 0).any(axis=1).sum())
                                               for prefix in symbol_maps_of_source},
        "alias_rows": alias_rows,
        "reaction_nodes": int(is_reaction.sum()),
        "reaction_nodes_with_rule": int((nodes.gene_reaction_rule[is_reaction].fillna("") != "").sum()),
        "reaction_nodes_with_expression": int(blocks.loc[is_reaction, "reaction_brain_has_expression"].sum()),
        "anchor_genes": anchors,
        "finite": bool(np.isfinite(table.to_numpy(dtype=float)).all()),
    }
    arguments.output.with_suffix(".summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: value for key, value in summary.items() if key != "brain_columns"}, indent=2))


if __name__ == "__main__":
    main()
