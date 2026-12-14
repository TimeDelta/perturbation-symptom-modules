"""Per-node cell-class weights for --cell-class-weights of experiments/run_main_model.py (the cell-class propagation
channels: mechanistic_pathway_learning/graph/brain_expression_weights.py).

Classes: the 17 brain classes of decision 9.155 (graph/siletti_cluster_classes.brain_cell_class_table: the classes of
HPA's single-nucleus cluster types, purkinje_neuron among them as the plain mean of HPA's 11 Purkinje nuclei and the
other 31 nuclei of atlas cluster 314, 9.155 (13)), the four peripheral endocrine classes of
graph/peripheral_cell_classes.py (thyroid, pancreatic islet and pituitary from the GTEx tissue medians, pineal from
the six human pineal glands of GEO GSE100472, each placed on the nCPM scale as that module states), the classes that
stay atlas-derived under 9.155 (15) (graph/siletti_cluster_classes.py: serotonergic and medial habenula, atlas clusters
397 and 334 of amendment item 37b, from --siletti-aggregate, and item 37b's three cholinergic classes, summed from
subclusters of cluster 400 in the atlas's Splatter file, --siletti-splatter), and an all_cells class of weight 1. The
atlas-derived classes, and the atlas half of purkinje_neuron, are put on HPA's scale by HPA's own normalisation (9.155
(15), ruled 7 December 2026), from HPA's per-cluster file of version 26.0 (--hpa-brain-cluster); without that file they
are left out and the summary says so. From 21 October to 12 December 2026 they were scaled against the mean over the
HPA brain classes instead.
--no-peripheral-classes builds the brain classes alone (the atlas-derived classes left out too). A source that is absent
builds without its classes, and the summary says which were read. Until 4 December 2026 the brain classes were the 10
classes of HPA's earlier release, the dopaminergic class of experiments/build_dopaminergic_expression.py and the
noradrenergic class of atlas cluster 398 (decision 9.76); the pituitary lineage classes of item 37b are not built yet,
their HPA single-cell-type table being fetched by no script. Writes a parquet indexed by node_id with one column per
class, outside the graph directory, the table stored beside purkinje_neuron (<output>.purkinje_neuron.parquet), and a
JSON summary with the weight distribution per class and per node type, the weights of a few anchor genes and the scale
factors.

A gene node reads the class table by its own Ensembl id when the table holds it, else by its symbol through the HPA
region table's map and then the HPA cell-type table's (brain_expression_descriptors.cell_class_symbol_maps), and the
table gets an alias row for a gene node's own id it lacks but holds under its symbol's id (add_identifier_aliases), so a
Human-GEM rule naming that id reads the same value. Until 14 December 2026 a gene node took its own id, else its symbol's
through the region map alone, and the table had no alias rows.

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
    DEFAULT_HPA_CELL_TYPE_PATH, add_identifier_aliases, cell_class_symbol_maps, gene_node_ensembl_ids, held_identifiers,
    read_hpa_cell_type_table, read_zipped_table)
from mechanistic_pathway_learning.graph.brain_expression_weights import (
    DETECTION_THRESHOLD_NCPM, extracellular_pool_nodes, node_cell_class_weights)
from mechanistic_pathway_learning.graph.curated_mechanisms import (
    DEFAULT_ALTERNATIVE_MEMBERS_PATH, alternative_member_groups, read_alternative_members)
from mechanistic_pathway_learning.graph.peripheral_cell_classes import DEFAULT_GEO_PINEAL_DIRECTORY, DEFAULT_GTEX_PATH, add_peripheral_classes
from mechanistic_pathway_learning.graph.siletti_cluster_classes import (
    CLUSTER_IDS_OF_CLASS, DEFAULT_HPA_BRAIN_CLUSTER_PATH, DEFAULT_SILETTI_AGGREGATE_PATH, DEFAULT_SILETTI_SPLATTER_PATH, PURKINJE_CLASS,
    SUBCLUSTER_IDS_OF_CLASS, add_atlas_cluster_classes, add_atlas_subcluster_classes, brain_cell_class_table, read_hpa_normalisation)

ANCHOR_GENES = ["TH", "SLC6A3", "DDC", "GAD1", "SLC17A7", "AQP4", "MBP", "PAH", "OTC", "GCH1", "MAOA", "DRD2",
                "FOXE1", "CRX", "ALX3", "ALX1", "PHOX2A", "TBX1", "TPO", "AANAT", "INS", "PRL", "DBH", "SLC6A2", "PHOX2B",  # from FOXE1 on: decision 9.76
                "PCP2", "TPH2", "HCRT", "AVP", "HDC", "CHAT"]  # markers of six classes of decision 9.155


def assemble_class_expression(hpa_cluster_type: Path, gtex: Path | None, geo_pineal_directory: Path | None,
                              siletti_aggregate: Path | None = None, siletti_splatter: Path | None = None,
                              atlas_derived_classes: bool = True,
                              hpa_brain_cluster: Path | None = None) -> tuple[pd.DataFrame, dict, pd.DataFrame | None]:
    """(the Ensembl-indexed class expression table the weights are built from, columns named by class without the class_
    prefix; a summary of every class source; the table stored beside purkinje_neuron, or None).

    The order is fixed: the brain classes (purkinje_neuron completed from siletti_aggregate), then the peripheral
    classes, scaled against the mean over the brain classes, then the classes that stay atlas-derived. Every atlas
    profile is put on HPA's scale by HPA's own method (9.155 (15)) from HPA's per-cluster file at hpa_brain_cluster,
    read once and only when an atlas source is given. atlas_derived_classes=False leaves the last classes out
    (--no-peripheral-classes); the aggregate is still read for purkinje_neuron, which is a brain class.
    experiments/write_expression_tables.py calls this, so the two assemble the same table."""
    atlas_sources = [path for path in (siletti_aggregate, siletti_splatter if atlas_derived_classes else None)
                     if path is not None and Path(path).exists()]
    hpa_normalisation = read_hpa_normalisation(hpa_brain_cluster) if atlas_sources else None
    class_expression, purkinje_stored, brain_summary = brain_cell_class_table(read_hpa_cell_type_table(hpa_cluster_type), siletti_aggregate, hpa_normalisation)
    class_expression, summary = add_peripheral_classes(class_expression, gtex, geo_pineal_directory)
    summary = {"brain_classes": brain_summary, "peripheral_classes": summary}
    class_expression, summary["atlas_cluster_classes"] = add_atlas_cluster_classes(
        class_expression, siletti_aggregate if atlas_derived_classes else None, CLUSTER_IDS_OF_CLASS, hpa_normalisation)
    class_expression, summary["atlas_subcluster_classes"] = add_atlas_subcluster_classes(
        class_expression, siletti_splatter if atlas_derived_classes else None, SUBCLUSTER_IDS_OF_CLASS, hpa_normalisation)
    class_expression.columns = [column.removeprefix("class_") for column in class_expression.columns]
    return class_expression, summary, purkinje_stored


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph"))
    parser.add_argument("--hpa-region", type=Path, default=Path("data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip"),
                        help="only its symbol-to-Ensembl table is used, the first of the two maps a gene node's symbol is read through "
                             "(brain_expression_descriptors.cell_class_symbol_maps)")
    parser.add_argument("--hpa-cluster-type", type=Path, default=DEFAULT_HPA_CELL_TYPE_PATH)
    parser.add_argument("--gtex", type=Path, default=DEFAULT_GTEX_PATH, help="GTEx median TPM: the thyroid, pancreatic islet and pituitary classes")
    parser.add_argument("--geo-pineal-dir", type=Path, default=DEFAULT_GEO_PINEAL_DIRECTORY,
                        help="GEO GSE100472 raw counts and NCBI annotation (owner-supplied): the pineal class; an absent path builds without it")
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH,
                        help="the adult human brain atlas's genes x clusters aggregate: the 31 nuclei of cluster 314 that purkinje_neuron takes "
                             "beside HPA's 11 (decision 9.155 (13)) and the serotonergic and medial habenula classes (clusters 397 and 334); an "
                             "absent path builds without them")
    parser.add_argument("--siletti-splatter", type=Path, default=DEFAULT_SILETTI_SPLATTER_PATH,
                        help="the atlas's CELLxGENE Splatter supercluster file (scripts/fetch_raw_sources.sh --with-cellxgene): item 37b's three "
                             "cholinergic classes from subclusters of cluster 400; an absent path builds without them")
    parser.add_argument("--hpa-brain-cluster", type=Path, default=DEFAULT_HPA_BRAIN_CLUSTER_PATH,
                        help="HPA's per-cluster file of version 26.0, pinned by scripts/fetch_raw_sources.sh: HPA's own normalisation, the scale of "
                             "the atlas-derived classes and of purkinje_neuron's atlas half (decision 9.155 (15)); an absent path builds without them")
    parser.add_argument("--no-peripheral-classes", action="store_true",
                        help="the brain classes of decision 9.155 alone, with neither the peripheral classes of decision 9.76 nor the classes that stay atlas-derived")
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
    symbol_to_ensembl = cell_class_symbol_maps(region_table, read_hpa_cell_type_table(arguments.hpa_cluster_type))
    class_expression, class_sources, purkinje_stored = assemble_class_expression(
        arguments.hpa_cluster_type,
        None if arguments.no_peripheral_classes else arguments.gtex, None if arguments.no_peripheral_classes else arguments.geo_pineal_dir,
        arguments.siletti_aggregate, arguments.siletti_splatter, atlas_derived_classes=not arguments.no_peripheral_classes,
        hpa_brain_cluster=arguments.hpa_brain_cluster)
    class_expression, alias_rows = add_identifier_aliases(class_expression, nodes, symbol_to_ensembl)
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
    purkinje_stored_path = arguments.output.with_suffix(f".{PURKINJE_CLASS}.parquet")
    if purkinje_stored is not None:
        purkinje_stored.to_parquet(purkinje_stored_path)

    node_type = nodes.set_index("node_id").node_type.reindex(weights.index)
    is_gene = (node_type == "gene").to_numpy()
    gene_symbols = nodes.set_index("node_id").gene_symbol.reindex(weights.index)
    gene_ensembl = gene_node_ensembl_ids(nodes, symbol_to_ensembl, held_identifiers(class_expression))
    anchors = {}
    for symbol in ANCHOR_GENES:
        rows = weights[is_gene & (gene_symbols == symbol).to_numpy()]
        anchors[symbol] = None if rows.empty else {column: round(float(value), 3) for column, value in rows.iloc[0].items()}
    summary = {
        "output": str(arguments.output), "graph_dir": str(arguments.graph_dir), "classes": list(weights.columns),
        "half_saturation_ncpm": arguments.half_saturation, "class_sources": class_sources,
        "purkinje_neuron_stored": None if purkinje_stored is None else str(purkinje_stored_path),
        "alternative_member_groups": [sorted(group) for group in alternative_groups],
        "alias_rows": alias_rows,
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
