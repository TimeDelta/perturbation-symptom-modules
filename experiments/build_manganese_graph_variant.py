"""Build the manganese graph variant (mechanistic_pathway_learning/graph/manganese_extension.py) of a graph directory:
<graph-dir>_manganese with nodes, edges and relation types extended and a summary of what was connected.

Input: data/raw/uniprot/uniprot_human_manganese_cofactor.tsv.gz, the reviewed human proteins whose UniProt cofactor
annotation names Mn(2+) (pinned beside it). Node descriptors of the variant, when needed, are built with
experiments/build_node_descriptors.py --graph-dir <graph-dir>_manganese.

On a graph whose nodes carry the brain expression columns, every reaction of the finished table takes its brain
expression value and flag again from the catalysis edges that table holds
(build_physiology_graph.propagate_brain_expression_to_reactions, decision 9.169), so a transport reaction added here
takes them from its transporter genes, as experiments/build_neuronal_graph_variant.py does on its own finished table.
A gene node added here (manganese_extension.GENES_ADDED_WHEN_ABSENT: SLC30A10, when the graph lacks it) carries no
expression value in this table, so MAR_MN2_EXPORT, which SLC30A10 alone catalyses, then takes none here; the neuronal
variant attaches the values to every gene node of its table (amendment item 37b). A graph without those columns (the
slice lineage, copied from data/releases/v0.4) is written without them.

Usage:
  python experiments/build_manganese_graph_variant.py --graph-dirs data/processed/graph data/processed/graph_full
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.build_physiology_graph import propagate_brain_expression_to_reactions
from mechanistic_pathway_learning.graph.manganese_extension import add_manganese, manganese_enzymes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dirs", type=Path, nargs="+", default=[Path("data/processed/graph"), Path("data/processed/graph_full")])
    parser.add_argument("--cofactor-table", type=Path, default=Path("data/raw/uniprot/uniprot_human_manganese_cofactor.tsv.gz"))
    arguments = parser.parse_args()
    required, alternative = manganese_enzymes(pd.read_csv(arguments.cofactor_table, sep="\t"))
    for graph_directory in arguments.graph_dirs:
        output_directory = graph_directory.parent / f"{graph_directory.name}_manganese"
        output_directory.mkdir(parents=True, exist_ok=True)
        nodes, edges = pd.read_parquet(graph_directory / "nodes.parquet"), pd.read_parquet(graph_directory / "edges.parquet")
        relation_types = json.loads((graph_directory / "relation_types.json").read_text())
        new_nodes, new_edges, new_relations, summary = add_manganese(nodes, edges, relation_types, required)
        if {"brain_median_tpm_max", "brain_expressed"} <= set(new_nodes.columns):  # decision 9.169's rule on the finished table
            new_nodes = propagate_brain_expression_to_reactions(new_nodes, new_edges)
        new_nodes.to_parquet(output_directory / "nodes.parquet")
        new_edges.to_parquet(output_directory / "edges.parquet")
        (output_directory / "relation_types.json").write_text(json.dumps(new_relations, indent=1) + "\n")
        summary.update(source_graph=str(graph_directory), proteins_requiring_manganese=len(required), proteins_accepting_manganese_among_other_metals=len(alternative),
                       nodes_added=len(new_nodes) - len(nodes), edges_added=len(new_edges) - len(edges))
        (output_directory / "manganese_extension_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
        print(output_directory, json.dumps({key: value for key, value in summary.items() if key != "cofactor_enzymes_absent_from_graph"}, indent=1))


if __name__ == "__main__":
    main()
