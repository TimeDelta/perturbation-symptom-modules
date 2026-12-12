"""The before-and-after counts of the expression rebuild, from two graph directories (an engineering comparison,
read-only on both), and, with --graph, the same quantities counted on one graph directory alone.

Why. The item 37 rulings draft, section 8 (c), ruled on 16 November 2026: expression values are attached after the
last build stage that adds gene nodes, built in one rebuild with section 7's region rule, and "the before-and-after
counts (genes whose flag changes, pores and catalysts, drug targets moving from a plasma to a brain site) shown to the
owner once the rebuild has run". This script takes those counts from the build before and the build after:

- **Genes whose flag changes.** `brain_expressed` per gene node, matched by node id, an unknown flag read as not
  expressed, since "Every step that gates on `brain_expressed` reads unknown as not expressed" (the same section):
  how many turn expressed and how many turn not expressed, how many unknowns became known, and the nodes present in
  one build only, counted apart. A built graph stores the flag as a boolean that is False for a gene in no expression
  table, and records the unknown in `brain_expression_known` (graph/build_physiology_graph.annotate_brain_expression),
  so a gene is unknown when that column is False or the flag is missing; a table without the column reads the missing
  flag alone. Before 9 December 2026 only the missing flag was read, so on a built graph every gene counted as known
  and no unknown was ever reported as becoming known.
- **Pores and catalysts.** The pores of each build, a reaction with an edge into VM_c (a conductive pore's
  conductance edge), and the catalysts, the sources of `catalyzed_by` edges, with those added and removed, and the
  catalysts whose gene's flag changes. The edges into VM_c are also counted by their source's node type, because a
  build whose conductance edges come from the neuronal pools rather than from reactions has no pores by this rule and
  would otherwise be recorded as a build with none: on graph_full_neuronal_split_binders_drugs_v5 (12 November 2026)
  all 6 edges into VM_c are `driving_force` from metabolite pool nodes, so its pore count is 0. The catalysts a flag
  change cannot reach are counted apart: the rule matches a catalyst by its own gene_symbol, and 316 of that build's
  3,181 catalysts are `protein_entity` nodes (complexes) with no symbol, so no flag change is ever reported for them.
- **Drug targets moving from a plasma to a brain site.** A drug's mechanism target (the target_node_id of
  `drug_entry_nodes.parquet`) is at a brain site when its gene symbol is brain-expressed and at a plasma site
  otherwise, the site rule of experiments/measure_target_occupancy.py (brain_expressed_genes), which reads the flag
  by symbol, so a protein node takes its gene's: the targets that move in each direction, and the drugs that hold one.

The lists are given in full beside the counts, sorted, so the owner can read which genes, pores, catalysts and drugs
moved.

**One build alone (--graph, added 12 December 2026 for scripts/take_item37b_counts.sh, which takes item 37b's `[P 2]`
counts this way, as the owner ruled on 9 December 2026: "Count on v5 only" (decision 9.171 (3)); the two-build
comparison above is kept, and only its tests call it).** The same quantities read on one graph directory, with no build
to compare it with (single_build_counts): the gene nodes by their brain_expressed value (expressed, not expressed,
unknown, by the rule above), with the unknown ones listed; the pores and the catalysts the graph holds, with the edges
into VM_c by source type, the catalysts by node type and by their gene's value, read through their own gene_symbol as
above; and each drug's mechanism targets at a brain site against a plasma site, by the same site rule, each target with
its gene's value, so that a plasma site held by a gene whose expression is unknown is told from one held by a gene that
is not expressed. Both sites' (drug, target) pairs are listed in full.

Usage:
  PYTHONPATH=. python experiments/compare_expression_rebuild.py --before <graph directory> --after <graph directory> \\
      --output <path outside data/>
  PYTHONPATH=. python experiments/compare_expression_rebuild.py --graph <graph directory> --output <path outside data/>
"""
from __future__ import annotations

import argparse
import collections
import json
import time
from pathlib import Path

import pandas as pd

from experiments.measure_saturation_counts import refuse_output_under_data, sha256_of
from experiments.measure_target_occupancy import brain_expressed_genes

MEMBRANE_POTENTIAL_NODE = "VM_c"
CATALYSIS_RELATION = "catalyzed_by"
DRUG_ENTRY_FILE = "drug_entry_nodes.parquet"
EXPRESSION_KNOWN_COLUMN = "brain_expression_known"  # the column annotate_brain_expression separates an unknown gene by
NODE_COLUMNS = ["node_id", "node_type", "gene_symbol", "brain_expressed"]


def gene_flags(nodes: pd.DataFrame) -> pd.DataFrame:
    """Per gene node (indexed by node_id): expressed, the brain_expressed flag with unknown read as False, and known (module
    docstring): a gene is unknown when its brain_expression_known is False, where the table has that column, or its flag
    is missing."""
    genes = nodes[nodes.node_type == "gene"].set_index("node_id")
    known = genes.brain_expressed.notna()
    if EXPRESSION_KNOWN_COLUMN in genes.columns:
        known &= genes[EXPRESSION_KNOWN_COLUMN].astype("boolean").fillna(False).astype(bool)
    return pd.DataFrame({"expressed": genes.brain_expressed.where(known, False).astype(bool), "known": known})


def flag_changes(before: pd.DataFrame, after: pd.DataFrame) -> dict:
    """Gene nodes whose brain_expressed flag changes between two nodes tables (module docstring), unknown read as False
    (gene_flags)."""
    old, new = gene_flags(before), gene_flags(after)
    common = old.index.intersection(new.index)
    turned_on = sorted(common[(~old.expressed[common]) & new.expressed[common]])
    turned_off = sorted(common[old.expressed[common] & (~new.expressed[common])])
    became_known = sorted(common[(~old.known[common]) & new.known[common]])
    return {"genes_in_both": int(len(common)), "turned_expressed": turned_on, "turned_not_expressed": turned_off,
            "unknown_became_known": became_known, "counts": {"turned_expressed": len(turned_on), "turned_not_expressed": len(turned_off),
                                                              "unknown_became_known": len(became_known)},
            "genes_only_before": int(len(old.index.difference(new.index))), "genes_only_after": int(len(new.index.difference(old.index)))}


def pores_and_catalysts(edges: pd.DataFrame, nodes: pd.DataFrame) -> tuple[set[str], set[str], dict[str, int]]:
    """(pores: reactions with an edge into VM_c, catalysts: sources of catalyzed_by edges, the edges into VM_c by
    "<relation> from <source node type>") of one build.

    The third tells a build with no pore from a build whose conductance edges enter VM_c from somewhere else (module
    docstring, "Pores and catalysts")."""
    type_of = dict(zip(nodes.node_id, nodes.node_type))
    into = edges[edges.target_id == MEMBRANE_POTENTIAL_NODE]
    pores = {source for source in into.source_id if type_of.get(source) == "reaction"}
    catalysts = set(edges.source_id[edges.relation_type == CATALYSIS_RELATION])
    by_source = collections.Counter(f"{relation} from {type_of.get(source)}" for source, relation in zip(into.source_id, into.relation_type))
    return pores, catalysts, dict(sorted(by_source.items()))


def set_change(before: set[str], after: set[str]) -> dict:
    added, removed = sorted(after - before), sorted(before - after)
    return {"before": len(before), "after": len(after), "added": added, "removed": removed, "added_count": len(added), "removed_count": len(removed)}


def target_site_changes(entries_before: pd.DataFrame, entries_after: pd.DataFrame, symbol_before: dict, symbol_after: dict,
                        brain_genes_before: set[str], brain_genes_after: set[str]) -> dict:
    """The (drug, target) pairs of both builds whose site moves between plasma and brain, by the site rule."""
    def pairs(entries: pd.DataFrame, symbol_of: dict) -> dict[tuple[str, str], str]:
        return {(drug, target): symbol_of.get(target, "") for drug, target in zip(entries.perturbation_id, entries.target_node_id)}

    old, new = pairs(entries_before, symbol_before), pairs(entries_after, symbol_after)
    to_brain, to_plasma = [], []
    for pair in sorted(set(old) & set(new)):
        was_brain, is_brain = old[pair] in brain_genes_before, new[pair] in brain_genes_after
        if not was_brain and is_brain:
            to_brain.append([*pair, new[pair]])
        elif was_brain and not is_brain:
            to_plasma.append([*pair, new[pair]])
    return {"pairs_in_both": len(set(old) & set(new)), "pairs_only_before": len(set(old) - set(new)), "pairs_only_after": len(set(new) - set(old)),
            "plasma_to_brain": to_brain, "brain_to_plasma": to_plasma,
            "counts": {"plasma_to_brain_pairs": len(to_brain), "plasma_to_brain_targets": len({target for _, target, _ in to_brain}),
                       "plasma_to_brain_drugs": len({drug for drug, _, _ in to_brain}), "brain_to_plasma_pairs": len(to_plasma),
                       "brain_to_plasma_drugs": len({drug for drug, _, _ in to_plasma})}}


def gene_value_by_symbol(nodes: pd.DataFrame) -> dict[str, str]:
    """gene symbol -> "expressed", "not_expressed" or "unknown", from the gene nodes that carry the symbol (gene_flags):
    expressed when one of them is, unknown when none of them is known."""
    # gene_flags keeps the gene nodes' rows in their order, so the symbols are joined by position
    flags = gene_flags(nodes).assign(gene_symbol=nodes.gene_symbol[nodes.node_type == "gene"].to_numpy())
    flags = flags[flags.gene_symbol.map(lambda symbol: isinstance(symbol, str) and bool(symbol))]
    by_symbol = flags.groupby("gene_symbol").agg(expressed=("expressed", "any"), known=("known", "any"))
    return {symbol: "expressed" if expressed else "not_expressed" if known else "unknown"
            for symbol, expressed, known in zip(by_symbol.index, by_symbol.expressed, by_symbol.known)}


def target_sites(entries: pd.DataFrame, symbol_of: dict, brain_genes: set[str], value_of_symbol: dict[str, str]) -> dict:
    """The (drug, target) pairs of one build at a brain site and at a plasma site, by the site rule (module docstring),
    each as [drug, target, gene symbol, the gene's value]: "expressed", "not_expressed" or "unknown" (gene_value_by_symbol),
    "no_gene_symbol" for a target without a symbol, "no_gene_node" for a symbol that no gene node carries."""
    sites: dict[str, list] = {"brain": [], "plasma": []}
    for drug, target in sorted(set(zip(entries.perturbation_id, entries.target_node_id))):
        symbol = symbol_of.get(target)
        symbol = symbol if isinstance(symbol, str) else ""
        value = value_of_symbol.get(symbol, "no_gene_node") if symbol else "no_gene_symbol"
        sites["brain" if symbol in brain_genes else "plasma"].append([drug, target, symbol, value])
    counts = {}
    for site, rows in sites.items():
        counts.update({f"{site}_site_pairs": len(rows), f"{site}_site_targets": len({row[1] for row in rows}),
                       f"{site}_site_drugs": len({row[0] for row in rows})})
    return {"pairs": sum(len(rows) for rows in sites.values()), "counts": counts,
            "pairs_by_gene_value": {site: dict(sorted(collections.Counter(row[3] for row in rows).items())) for site, rows in sites.items()},
            "brain_site": sites["brain"], "plasma_site": sites["plasma"]}


def read_nodes(graph_directory: Path) -> pd.DataFrame:
    """The node columns the counts read, with brain_expression_known when the graph has it (gene_flags)."""
    import pyarrow.parquet as parquet

    path = graph_directory / "nodes.parquet"
    present = set(parquet.read_schema(path).names)
    return pd.read_parquet(path, columns=NODE_COLUMNS + [EXPRESSION_KNOWN_COLUMN] * (EXPRESSION_KNOWN_COLUMN in present))


def compare(before: Path, after: Path) -> dict:
    nodes_before = read_nodes(before)
    nodes_after = read_nodes(after)
    edges_before = pd.read_parquet(before / "edges.parquet", columns=["source_id", "target_id", "relation_type"])
    edges_after = pd.read_parquet(after / "edges.parquet", columns=["source_id", "target_id", "relation_type"])
    pores_before, catalysts_before, into_before = pores_and_catalysts(edges_before, nodes_before)
    pores_after, catalysts_after, into_after = pores_and_catalysts(edges_after, nodes_after)
    flags = flag_changes(nodes_before, nodes_after)
    symbol_after = dict(zip(nodes_after.node_id, nodes_after.gene_symbol))
    gene_of_symbol_changed = {symbol_after.get(node) for node in flags["turned_expressed"] + flags["turned_not_expressed"]}
    gene_of_symbol_changed = {symbol for symbol in gene_of_symbol_changed if isinstance(symbol, str) and symbol}
    type_after = dict(zip(nodes_after.node_id, nodes_after.node_type))
    without_symbol = sorted(catalyst for catalyst in catalysts_before & catalysts_after
                            if not isinstance(symbol_after.get(catalyst), str) or not symbol_after.get(catalyst))
    record = {"genes_whose_flag_changes": flags, "pores": set_change(pores_before, pores_after), "catalysts": set_change(catalysts_before, catalysts_after),
              "edges_into_membrane_potential": {"before": into_before, "after": into_after},
              "catalysts_whose_gene_flag_changes": sorted(catalyst for catalyst in catalysts_before & catalysts_after
                                                          if symbol_after.get(catalyst) in gene_of_symbol_changed),
              # the rule above matches a catalyst by its own gene_symbol, so a catalyst without one is outside it
              "catalysts_a_flag_change_cannot_reach": {"count": len(without_symbol),
                                                       "by_node_type": dict(sorted(collections.Counter(type_after.get(catalyst) for catalyst in without_symbol).items())),
                                                       "catalysts": without_symbol}}
    if (before / DRUG_ENTRY_FILE).exists() and (after / DRUG_ENTRY_FILE).exists():
        record["drug_target_sites"] = target_site_changes(
            pd.read_parquet(before / DRUG_ENTRY_FILE), pd.read_parquet(after / DRUG_ENTRY_FILE),
            dict(zip(nodes_before.node_id, nodes_before.gene_symbol)), symbol_after, brain_expressed_genes(before), brain_expressed_genes(after))
    else:
        record["drug_target_sites"] = f"not compared: {DRUG_ENTRY_FILE} is missing from one of the builds"
    return record


def single_build_counts(graph: Path) -> dict:
    """The counts of one graph directory alone (module docstring, "One build alone")."""
    nodes = read_nodes(graph)
    edges = pd.read_parquet(graph / "edges.parquet", columns=["source_id", "target_id", "relation_type"])
    flags = gene_flags(nodes)
    value_of_symbol = gene_value_by_symbol(nodes)
    pores, catalysts, into = pores_and_catalysts(edges, nodes)
    symbol_of = dict(zip(nodes.node_id, nodes.gene_symbol))
    type_of = dict(zip(nodes.node_id, nodes.node_type))

    def gene_value(node: str) -> str:
        symbol = symbol_of.get(node)
        return value_of_symbol.get(symbol, "no_gene_node") if isinstance(symbol, str) and symbol else "no_gene_symbol"

    record = {"gene_nodes_by_brain_expressed": {"gene_nodes": int(len(flags)),
                                                "counts": {"expressed": int(flags.expressed.sum()), "not_expressed": int((flags.known & ~flags.expressed).sum()),
                                                           "unknown": int((~flags.known).sum())},
                                                "unknown": sorted(flags.index[~flags.known])},
              "pores": {"count": len(pores), "pores": sorted(pores)},
              "edges_into_membrane_potential": into,
              "catalysts": {"count": len(catalysts),
                            "by_node_type": dict(sorted(collections.Counter(str(type_of.get(catalyst)) for catalyst in catalysts).items())),
                            "by_gene_value": dict(sorted(collections.Counter(gene_value(catalyst) for catalyst in catalysts).items()))}}
    if (graph / DRUG_ENTRY_FILE).exists():
        record["drug_target_sites"] = target_sites(pd.read_parquet(graph / DRUG_ENTRY_FILE), symbol_of, brain_expressed_genes(graph), value_of_symbol)
    else:
        record["drug_target_sites"] = f"not counted: the graph has no {DRUG_ENTRY_FILE}"
    return record


def input_hashes(*directories: Path) -> dict[str, str]:
    """The SHA-256 of every table the counts read in the given graph directories."""
    return {str(path): sha256_of(path) for directory in directories
            for path in sorted(directory.glob("*.parquet")) if path.name in ("nodes.parquet", "edges.parquet", DRUG_ENTRY_FILE)}


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph", type=Path, help="one graph directory, counted alone (module docstring, \"One build alone\")")
    parser.add_argument("--before", type=Path, help="the graph directory built before the expression rebuild")
    parser.add_argument("--after", type=Path, help="the graph directory the expression rebuild wrote")
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    if arguments.graph is not None and (arguments.before is not None or arguments.after is not None):
        parser.error("--graph counts one build alone; give it without --before and --after")
    if arguments.graph is None and (arguments.before is None or arguments.after is None):
        parser.error("give --graph, or both --before and --after")
    refuse_output_under_data(arguments.output)
    if arguments.graph is not None:
        record = {"what": "the counts of one build (experiments/compare_expression_rebuild.py --graph)", "date": time.strftime("%Y-%m-%d"),
                  "graph": str(arguments.graph), "inputs_sha256": input_hashes(arguments.graph), **single_build_counts(arguments.graph)}
        arguments.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
        sites = record["drug_target_sites"]
        print(json.dumps({"genes": record["gene_nodes_by_brain_expressed"]["counts"], "pores": record["pores"]["count"],
                          "catalysts": record["catalysts"]["count"], "drug_target_sites": sites["counts"] if isinstance(sites, dict) else sites}, indent=1))
        return
    record = {"what": "the before-and-after counts of the expression rebuild (experiments/compare_expression_rebuild.py)", "date": time.strftime("%Y-%m-%d"),
              "before": str(arguments.before), "after": str(arguments.after), "inputs_sha256": input_hashes(arguments.before, arguments.after),
              **compare(arguments.before, arguments.after)}
    arguments.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    sites = record["drug_target_sites"]
    print(json.dumps({"genes": record["genes_whose_flag_changes"]["counts"], "pores": {k: record["pores"][k] for k in ("before", "after", "added_count", "removed_count")},
                      "catalysts": {k: record["catalysts"][k] for k in ("before", "after", "added_count", "removed_count")},
                      "drug_target_sites": sites["counts"] if isinstance(sites, dict) else sites}, indent=1))


if __name__ == "__main__":
    main()
