"""Write the Ensembl-indexed expression tables the brain descriptors and the cell-class weights were built from, so that a
rewired run can recompute its reactions' expression from rewired gene rules (mechanistic_pathway_learning/graph/
rewired_expression_features.py; run_main_model.py --recompute-reaction-expression-on-rewired-graph).

The tables are assembled exactly as experiments/build_brain_expression_descriptors.py and experiments/build_cell_class_weights.py
assemble them (GTEx brain and other maxima, HPA brain regions, and the brain classes of decision 9.155 with purkinje_neuron
completed from the atlas aggregate; the class table is build_cell_class_weights.assemble_class_expression itself, which
adds the peripheral endocrine classes of decision 9.76 and the classes that stay atlas-derived under 9.155 (15) unless
--no-peripheral-classes). Both tables carry the alias rows the two builds add (brain_expression_descriptors.
add_identifier_aliases: a row under a gene node's own Ensembl id that a table holds only under its symbol's id), so a
rewritten rule naming that id reads what the real run read; until 14 December 2026 neither build added them. Until 4
December 2026 the class columns were HPA's earlier 10 classes and the dopaminergic class of
experiments/build_dopaminergic_expression.py.
Before writing, the script recomputes the reaction rows of the descriptor table and of the weights from the graph's real
rules and refuses to write unless both equal the stored files, so the recomputation in a rewired run starts from the
inputs the real run read. Writes new files only; no file a running job reads is touched.

Usage:
  python experiments/write_expression_tables.py
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from experiments.build_cell_class_weights import assemble_class_expression
from mechanistic_pathway_learning.graph.brain_expression_descriptors import (
    DEFAULT_HPA_CELL_TYPE_PATH, add_identifier_aliases, assemble_gene_expression, cell_class_symbol_maps, descriptor_symbol_maps,
    read_hpa_cell_type_table, read_zipped_table)
from mechanistic_pathway_learning.graph.brain_expression_weights import ALL_CELLS_CLASS
from mechanistic_pathway_learning.graph.peripheral_cell_classes import DEFAULT_GEO_PINEAL_DIRECTORY
from mechanistic_pathway_learning.graph.siletti_cluster_classes import DEFAULT_HPA_BRAIN_CLUSTER_PATH, DEFAULT_SILETTI_AGGREGATE_PATH, DEFAULT_SILETTI_SPLATTER_PATH
from mechanistic_pathway_learning.graph.rewired_expression_features import rewired_reaction_brain_block, rewired_reaction_cell_class_weights


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph_full_neuronal"))
    parser.add_argument("--gtex", type=Path, default=Path("data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz"))
    parser.add_argument("--hpa-region", type=Path, default=Path("data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip"))
    parser.add_argument("--hpa-cluster-type", type=Path, default=DEFAULT_HPA_CELL_TYPE_PATH)
    parser.add_argument("--geo-pineal-dir", type=Path, default=DEFAULT_GEO_PINEAL_DIRECTORY, help="the pineal class's source, GEO GSE100472 (decision 9.76)")
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH,
                        help="the atlas aggregate: the atlas half of purkinje_neuron (decision 9.155 (13)) and the serotonergic and medial habenula classes")
    parser.add_argument("--siletti-splatter", type=Path, default=DEFAULT_SILETTI_SPLATTER_PATH, help="the source of item 37b's three cholinergic classes")
    parser.add_argument("--hpa-brain-cluster", type=Path, default=DEFAULT_HPA_BRAIN_CLUSTER_PATH,
                        help="HPA's per-cluster file of version 26.0: the scale of every atlas-derived class (decision 9.155 (15))")
    parser.add_argument("--no-peripheral-classes", action="store_true", help="the class table of the brain classes of decision 9.155 alone")
    parser.add_argument("--descriptors", type=Path, default=Path("data/processed/node_descriptors/full_neuronal_descriptors_brain_expression.parquet"))
    parser.add_argument("--cell-class-weights", type=Path, default=Path("data/processed/cell_class_weights/full_neuronal_cell_class_weights.parquet"))
    parser.add_argument("--gene-expression-output", type=Path, default=Path("data/processed/brain_expression/gene_expression_for_descriptors.parquet"))
    parser.add_argument("--class-expression-output", type=Path, default=Path("data/processed/brain_expression/class_expression_for_weights.parquet"))
    arguments = parser.parse_args()

    nodes = pd.read_parquet(arguments.graph_dir / "nodes.parquet")
    region_table = read_zipped_table(arguments.hpa_region)
    cell_type_table = read_hpa_cell_type_table(arguments.hpa_cluster_type)
    class_expression, class_sources, _ = assemble_class_expression(
        arguments.hpa_cluster_type,
        None if arguments.no_peripheral_classes else arguments.gtex, None if arguments.no_peripheral_classes else arguments.geo_pineal_dir,
        arguments.siletti_aggregate, arguments.siletti_splatter, atlas_derived_classes=not arguments.no_peripheral_classes,
        hpa_brain_cluster=arguments.hpa_brain_cluster)
    # the descriptors' class columns are the brain classes alone (experiments/build_brain_expression_descriptors.py), taken
    # before the weights' alias rows are added so that assemble_gene_expression adds the descriptors' own
    cell_class_table = class_expression[class_sources["brain_classes"]["classes"]].add_prefix("class_")
    cell_class_table = cell_class_table[cell_class_table.notna().any(axis=1)]
    gene_expression, _ = assemble_gene_expression(nodes, arguments.gtex, region_table, cell_class_table,
                                                  descriptor_symbol_maps(region_table, arguments.gtex, cell_type_table))
    class_expression, _ = add_identifier_aliases(class_expression, nodes, cell_class_symbol_maps(region_table, cell_type_table))

    rules = pd.Series(nodes.gene_reaction_rule.fillna("").to_numpy(), index=pd.Index(nodes.node_id, name="node_id"))
    is_reaction = (nodes.node_type == "reaction").to_numpy()
    stored_descriptors = pd.read_parquet(arguments.descriptors)
    recomputed_block = rewired_reaction_brain_block(nodes, rules, gene_expression).loc[nodes.node_id[is_reaction]]
    stored_block = stored_descriptors.loc[nodes.node_id[is_reaction], recomputed_block.columns]
    descriptor_difference = float(np.abs(recomputed_block.to_numpy(dtype=float) - stored_block.to_numpy(dtype=float)).max())
    stored_weights = pd.read_parquet(arguments.cell_class_weights)
    recomputed_weights = rewired_reaction_cell_class_weights(nodes, rules, class_expression, include_all_cells_class=ALL_CELLS_CLASS in stored_weights.columns)
    weight_difference = float(np.abs(recomputed_weights[stored_weights.columns].to_numpy(dtype=float)
                                     - stored_weights.loc[recomputed_weights.index].to_numpy(dtype=float)).max())
    summary = {"graph_dir": str(arguments.graph_dir), "reactions": int(is_reaction.sum()),
               "largest_difference_reaction_brain_block": descriptor_difference, "largest_difference_reaction_cell_class_weights": weight_difference,
               "gene_expression_rows": len(gene_expression), "class_expression_rows": len(class_expression)}
    print(json.dumps(summary, indent=1))
    if descriptor_difference > 1e-5 or weight_difference > 1e-6:
        raise SystemExit("the tables do not reproduce the stored reaction rows; not written")
    for table, path in ((gene_expression, arguments.gene_expression_output), (class_expression, arguments.class_expression_output)):
        if path.exists():
            raise SystemExit(f"{path} exists; written once (rewired runs record its hash)")
        path.parent.mkdir(parents=True, exist_ok=True)
        table.to_parquet(path)
    arguments.gene_expression_output.with_suffix(".summary.json").write_text(json.dumps(summary, indent=1) + "\n")


if __name__ == "__main__":
    main()
