"""Scratch-only extraction of the pore reactions of amendment item 37a from a built neuronal graph (6 December 2026).

Reads the official build directory (nodes.parquet, edges.parquet, neuronal_variant_summary.json), the capture of the
identical build (capture.json, from capture_neuronal_build.py) for each reaction's participants as written and the pore
gene sets, and the Reactome exports (for the pathway each reaction came from). Writes the five CSVs and a counts JSON.

Usage (from the repository worktree, PYTHONPATH=.):
  python extract_pore_list.py <build dir> <capture.json> <reactome dir> <output dir>
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.membrane_potential import mixed_pore_class_of_gene
from mechanistic_pathway_learning.graph.protein_descriptors import CHANNEL_ACTIVITY_OF_ION, ION_CHANNEL_ACTIVITY
from mechanistic_pathway_learning.graph.reactome_import import parse_reactome_sbml, reactome_export_paths

build_dir, capture_path, reactome_dir, out_dir = (Path(argument) for argument in sys.argv[1:5])
VM = "VM_c"
# as experiments/build_neuronal_graph_variant.py names them (INORGANIC_IONS and IONS_WITHOUT_A_HUMAN_GEM_CHARGE)
ION_OF_BASE = {"MAM02519": "Na+", "MAM02200": "K+", "MAM01413": "Ca2+", "MAM01442": "Cl-", "MAM02482": "Mg2+",
               "MAM02144": "Cl- (Reactome)"}
POOL_ALIAS = {"MAM02144": "MAM01442"}  # ION_POOL_ALIASES
TERM_OF_ION = dict(CHANNEL_ACTIVITY_OF_ION)

nodes = pd.read_parquet(build_dir / "nodes.parquet")
edges = pd.read_parquet(build_dir / "edges.parquet")
summary = json.loads((build_dir / "neuronal_variant_summary.json").read_text())
capture = json.loads(capture_path.read_text())
pore_genes = set(capture["pore_genes"])
genes_by_ion = {ion: set(genes) for ion, genes in capture["pore_genes_by_ion"].items()}

node = nodes.set_index("node_id")
name_of = node.display_name.astype(str).to_dict()
base_of = node.base_metabolite_id.to_dict()
letter_of = node.compartment.astype(str).to_dict()

# Reactome reaction -> the exports (pathway stable ids) that hold it
pathways_of_reaction = defaultdict(set)
for path in reactome_export_paths(reactome_dir):
    _, reactions = parse_reactome_sbml(path.read_text())
    for reaction in reactions:
        pathways_of_reaction[f"RCT_{reaction.reaction_id}"].add(path.stem)

# catalyst genes from the graph: GENE:x -catalyzed_by-> reaction, or GENE:x -member_of-> RCTE_y -catalyzed_by-> reaction
members = defaultdict(set)
for source, target in zip(edges.source_id[edges.relation_type == "member_of"], edges.target_id[edges.relation_type == "member_of"]):
    if str(source).startswith("GENE:"):
        members[target].add(source[5:])
catalysis = edges[edges.relation_type == "catalyzed_by"]
catalyst_entities = defaultdict(set)
for source, target in zip(catalysis.source_id, catalysis.target_id):
    catalyst_entities[target].add(source)


def graph_catalyst_genes(reaction):
    genes = set()
    for source in catalyst_entities.get(reaction, ()):
        genes |= {source[5:]} if str(source).startswith("GENE:") else members.get(source, set())
    return genes


def ion_name(base):
    return ION_OF_BASE.get(base, base)


def channel_ion(base):
    """the ion whose channel term applies (Reactome's chloride takes chloride's)"""
    return ION_OF_BASE.get(POOL_ALIAS.get(base, base))


def signed(amounts):
    return "; ".join(f"{ion_name(base)} {amount:+g}" for base, amount in sorted(amounts.items(), key=lambda item: ion_name(item[0])))


def ion_participants(participants):
    rows = [f"{role} {ion_name(base)}[{letter}] x{amount:g}" for role, base, letter, amount in participants if base in ION_OF_BASE]
    return "; ".join(rows)


def graph_direction(reaction, base):
    """inward / outward / mixed / none, from the reaction's substrate_of and product_of edges on this ion's c and e nodes
    in the built graph (pool nodes included), after construction (c)"""
    inward = outward = 0
    substrate = edges[(edges.relation_type == "substrate_of") & (edges.target_id == reaction)].source_id
    product = edges[(edges.relation_type == "product_of") & (edges.source_id == reaction)].target_id
    for participant in substrate:
        if base_of.get(participant) == base:
            inward += letter_of.get(participant) == "e"
            outward += letter_of.get(participant) == "c"
    for participant in product:
        if base_of.get(participant) == base:
            inward += letter_of.get(participant) == "c"
            outward += letter_of.get(participant) == "e"
    return "inward" if inward and not outward else "outward" if outward and not inward else "mixed" if inward else "none"


def pool_direction(reaction, base):
    """the changes_ion_pool edge into the cytosolic pool of this ion's pool, when the reaction has one"""
    pool = f"NEURON_{POOL_ALIAS.get(base, base)}c"
    rows = edges[(edges.source_id == reaction) & (edges.target_id == pool) & (edges.relation_type == "changes_ion_pool")]
    if rows.empty:
        return ""
    return "inward" if rows.sign.iloc[0] > 0 else "outward"


reoriented_text = {}
for line in summary["pores_reoriented_to_the_flux_at_rest"]:
    reoriented_text[line.split(" ", 1)[0]] = line.split("): ", 1)[1] if "): " in line else line

into_vm = edges[(edges.target_id == VM) & (edges.relation_type == "driving_force")]
reaction_ids = set(nodes.node_id[nodes.node_type == "reaction"])
pore_edges = into_vm[into_vm.source_id.isin(reaction_ids)]
pool_edges = into_vm[~into_vm.source_id.isin(reaction_ids)]
gates = edges[(edges.source_id == VM) & (edges.relation_type == "voltage_gates")].set_index("target_id").sign.to_dict()

rows, mismatches = [], []
for edge in pore_edges.itertuples(index=False):
    reaction = edge.source_id
    record, pore = capture["reactions"][reaction], capture["pores"][reaction]
    written = {base: float(amount) for base, amount in record["moved_inward_as_written"].items()}
    flux = capture["flux_signs"].get(reaction, {})
    after = {}
    for base, amount in written.items():
        if base in flux:
            after[base] = abs(amount) * (-flux[base]["pore_ion_flux_sign"])
        else:
            after[base] = amount
    for base, amount in after.items():
        expected = "inward" if amount > 0 else "outward"
        seen = graph_direction(reaction, base)
        pool_seen = pool_direction(reaction, base)
        if seen not in (expected, "none") or (pool_seen and pool_seen != expected):
            mismatches.append(f"{reaction} {ion_name(base)}: computed {expected}, participant edges {seen}, pool edge {pool_seen or '-'}")
    genes_graph = graph_catalyst_genes(reaction)
    genes_build = set(record["catalyst_genes"])
    source = record["source"]
    pore_class = pore["pore_class"] or f"single ion ({pore['single_ion']})"
    ion_term_subsets = []
    for ion in sorted({channel_ion(base) for base in written}):
        if ion in genes_by_ion:
            ion_term_subsets.append(f"{ion} {TERM_OF_ION[ion]}: {', '.join(sorted(genes_graph & genes_by_ion[ion])) or '(none)'}")
        else:
            ion_term_subsets.append(f"{ion}: (no channel term registered)")
    rows.append({
        "reaction_id": reaction,
        "source": source,
        "reactome_pathways": ";".join(sorted(pathways_of_reaction.get(reaction, ()))) if source == "Reactome" else "",
        "reaction_name": name_of.get(reaction, ""),
        "subsystem": node.subsystem.get(reaction),
        "ion_participants_as_written": ion_participants(record["participants"]),
        "ions_moved_as_written": signed(written),
        "ions_moved_after_construction_c": signed(after),
        "pore_class": pore_class,
        "conductance_sign": edge.sign,
        "conductance_weight_mv": edge.weight,
        "conductance_evidence": edge.evidence_source,
        "reoriented": "yes" if reaction in reoriented_text else "no",
        "reoriented_ions": reoriented_text.get(reaction, ""),
        "voltage_gates_sign": gates.get(reaction, ""),
        "n_catalyst_genes": len(genes_graph),
        "catalyst_genes": ", ".join(sorted(genes_graph)),
        "catalyst_genes_GO_0005216": ", ".join(sorted(genes_graph & pore_genes)),
        "catalyst_genes_moved_ion_channel_term": "; ".join(ion_term_subsets),
        "catalyst_genes_build_time_differ": "" if genes_graph == genes_build else
            f"graph only: {', '.join(sorted(genes_graph - genes_build)) or '-'}; build only: {', '.join(sorted(genes_build - genes_graph)) or '-'}",
        "catalyst_entities": ", ".join(sorted(catalyst_entities.get(reaction, ()))),
    })
pore_table = pd.DataFrame(rows).sort_values(["source", "pore_class", "reaction_id"]).reset_index(drop=True)
out_dir.mkdir(parents=True, exist_ok=True)
pore_table.to_csv(out_dir / "pore_reactions.csv", index=False)

# the catalyst genes over the pore reactions
reactions_of_gene = defaultdict(set)
for row in rows:
    for gene in filter(None, row["catalyst_genes"].split(", ")):
        reactions_of_gene[gene].add(row["reaction_id"])
gene_rows = []
for gene, reactions in sorted(reactions_of_gene.items()):
    gene_node = f"GENE:{gene}"
    gene_rows.append({
        "gene": gene, "n_pore_reactions": len(reactions), "pore_reactions": ";".join(sorted(reactions)),
        "GO_0005216_monoatomic_ion_channel": gene in pore_genes,
        "GO_0005272_sodium_channel": gene in genes_by_ion.get("Na+", set()),
        "GO_0005267_potassium_channel": gene in genes_by_ion.get("K+", set()),
        "GO_0005254_chloride_channel": gene in genes_by_ion.get("Cl-", set()),
        "GO_0005262_calcium_channel": gene in genes_by_ion.get("Ca2+", set()),
        "mixed_pore_class_of_gene": mixed_pore_class_of_gene(gene) or "",
        "brain_median_tpm_max": node.brain_median_tpm_max.get(gene_node),
        "brain_expressed": node.brain_expressed.get(gene_node),
    })
pd.DataFrame(gene_rows).to_csv(out_dir / "pore_catalyst_genes.csv", index=False)

# the summary's lists
line_pattern = re.compile(r"^(\S+) \((.*)\): moves (.*)$")
excluded_rows = []
for line in summary["excluded_by_the_ion_matched_test"]:
    reaction, name, rest = line_pattern.match(line).groups()
    ion, _, listed = rest.partition(", catalysed by ")
    record = capture["reactions"].get(reaction, {})
    catalysts = set(record.get("catalyst_genes", ()))
    excluded_rows.append({"reaction_id": reaction, "source": record.get("source"), "reaction_name": name, "ion_moved": ion,
                          "ions_moved_as_written": signed({b: float(a) for b, a in record.get("moved_inward_as_written", {}).items()}),
                          "catalyst_genes_GO_0005216_as_listed": listed,
                          "catalyst_genes_all_build_time": ", ".join(sorted(catalysts)),
                          "catalyst_genes_with_ion_channel_term": ", ".join(sorted(catalysts & genes_by_ion.get(ion, set()))) or "(none)",
                          "summary_line": line})
pd.DataFrame(excluded_rows).to_csv(out_dir / "pore_carriers_excluded.csv", index=False)

unclassified_rows = []
for line in summary["pores_without_a_conductance_edge"]:
    reaction, name, rest = line_pattern.match(line).groups()
    record = capture["reactions"].get(reaction, {})
    catalysts = set(record.get("catalyst_genes", ()))
    unclassified_rows.append({"reaction_id": reaction, "source": record.get("source"), "reaction_name": name, "ions_moved_listed": rest,
                              "ions_moved_as_written": signed({b: float(a) for b, a in record.get("moved_inward_as_written", {}).items()}),
                              "catalyst_genes_all_build_time": ", ".join(sorted(catalysts)),
                              "catalyst_genes_GO_0005216": ", ".join(sorted(catalysts & pore_genes)),
                              "summary_line": line})
pd.DataFrame(unclassified_rows, columns=["reaction_id", "source", "reaction_name", "ions_moved_listed", "ions_moved_as_written",
                                         "catalyst_genes_all_build_time", "catalyst_genes_GO_0005216", "summary_line"]
             ).to_csv(out_dir / "pores_unclassified.csv", index=False)

# The build raised no pores_unsettled ValueError, so this list is empty (the summary does not carry it; the build
# raises on a non-empty one).
pd.DataFrame(columns=["reaction_id", "reaction_name", "problems"]).to_csv(out_dir / "pores_unsettled.csv", index=False)

counts = {
    "graph": str(build_dir), "measured": "2026-12-06",
    "pore_reactions": len(pore_table),
    "by_source": pore_table.source.value_counts().sort_index().to_dict(),
    "by_class": pore_table.pore_class.value_counts().sort_index().to_dict(),
    "by_source_and_class": {f"{s} | {c}": int(n) for (s, c), n in pore_table.groupby(["source", "pore_class"]).size().items()},
    "summary_conductance_edges": summary["conductance_edges"],
    "distinct_catalyst_genes": len(reactions_of_gene),
    "distinct_catalyst_genes_GO_0005216": sum(gene in pore_genes for gene in reactions_of_gene),
    "conductance_weight_sum_mv": float(pore_edges.weight.sum()),
    "conductance_signed_sum_mv": float((pore_edges.weight * pore_edges.sign).sum()),
    "conductance_edges_positive": int((pore_edges.sign > 0).sum()), "conductance_edges_negative": int((pore_edges.sign < 0).sum()),
    "pool_edges_into_vm": [{"pool": s, "name": name_of.get(s), "sign": float(g), "weight_mv": float(w), "evidence": ev}
                           for s, g, w, ev in zip(pool_edges.source_id, pool_edges.sign, pool_edges.weight, pool_edges.evidence_source)],
    "pool_weight_sum_mv": float(pool_edges.weight.sum()),
    "pool_signed_sum_mv": float((pool_edges.weight * pool_edges.sign).sum()),
    "voltage_gates_edges_total": len(gates), "voltage_gated_pores": int(pore_table.voltage_gates_sign.ne("").sum()),
    "reoriented_pores": int(pore_table.reoriented.eq("yes").sum()),
    "carriers_excluded": len(excluded_rows), "pores_unclassified": len(unclassified_rows), "pores_unsettled": 0,
    "orientation_checks_failed": mismatches,
    "catalyst_gene_sets_differ_graph_vs_build_time": int(pore_table.catalyst_genes_build_time_differ.ne("").sum()),
    "pore_test_passed_but_reaction_deleted": sorted(set(capture["pores"]) - set(pore_table.reaction_id)),
    "go_sets": {"GO:0005216": len(pore_genes), **{f"{TERM_OF_ION[ion]} {ion}": len(genes) for ion, genes in genes_by_ion.items()}},
}
(out_dir / "pore_counts.json").write_text(json.dumps(counts, indent=1, default=str) + "\n")
print(json.dumps(counts, indent=1, default=str))
