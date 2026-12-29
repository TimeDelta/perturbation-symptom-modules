"""Count what each candidate definition of a boundary node (decision 9.137) marks on a released graph.

Decision 9.137 asks what a boundary node is. This counts, on one graph directory, the reactions and nodes that each
definition put to the owner on 29 December 2026 would mark, so the definitions can be compared by size and by what
they are made of. It measures nothing about modules: no profile, no growth and no label is read.

The definitions counted:

- any_compartment_transition: a reaction whose `compartment` names more than one compartment (the owner's question,
  "Why not a compartment transition?").
- plasma_membrane_crossing: such a reaction with the extracellular compartment "e" among them.
- narrow_relation_types: the targets of `regulates_release`, the reactions that carry a `changes_ion_pool` or
  `driving_force` edge, and the `membrane_potential` node (the report of 27 December 2026, with `clears`, `sequesters`
  and `voltage_gates` dropped as that session's check found they are not outputs).
- ligand_crossing_any_protein: a plasma-membrane crossing that moves an extracellular metabolite with a `binds`,
  `activates` or `inhibits` edge into any protein or protein entity, joined with the narrow set.
- ligand_crossing_typed_receptor: the same, the protein restricted to one the graph's own relations type as a
  receptor: a source of `couples_primary` or `couples_secondary` (a G-protein-coupled receptor), a catalyst of an
  ion-flux reaction, directly or through a `member_of` protein entity (a channel), or a protein entity an
  "endogenous ligand" edge points into (a curated presynaptic receptor). Nuclear receptors and receptor tyrosine
  kinases have no such relation in the graph, so this typing leaves them out; the output says so.

Usage, from the checkout's root:
  PYTHONPATH=. python docs/records/2026-12/boundary_node_candidates_2026-12-29/count_candidates.py \
      data/releases/v0.5/graph_full docs/records/2026-12/boundary_node_candidates_2026-12-29/counts.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

EXTRACELLULAR_COMPARTMENT = "e"
LIGAND_RELATIONS = ("binds", "activates", "inhibits")
ION_FLUX_RELATIONS = ("changes_ion_pool", "driving_force")
COUPLING_RELATIONS = ("couples_primary", "couples_secondary")
ENDOGENOUS_LIGAND_EVIDENCE_PREFIX = "endogenous ligand"


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compartments_of(compartment_field: str | None) -> tuple[str, ...]:
    """The compartments a reaction's `compartment` field names, which the build writes joined by ';'."""
    if not compartment_field:
        return ()
    return tuple(sorted(part for part in compartment_field.split(";") if part))


def with_direct_neighbours(node_ids: set[str], edges: pd.DataFrame) -> set[str]:
    """The nodes and every node that shares an edge with one of them, direction ignored."""
    neighbours_downstream = set(edges.loc[edges.source_id.isin(node_ids), "target_id"])
    neighbours_upstream = set(edges.loc[edges.target_id.isin(node_ids), "source_id"])
    return node_ids | neighbours_downstream | neighbours_upstream


def marked_node_sets(nodes: pd.DataFrame, edges: pd.DataFrame) -> tuple[dict[str, set[str]], dict]:
    """(the node ids each definition marks, by the definition's name; the intermediate sets the report names).

    Split out of count_candidates on 29 December 2026 so that structural_base_rates.py, in this folder, marks nodes
    by the same code that produced counts.json; the counts it writes were checked unchanged after the split."""
    node_type_of = nodes.set_index("node_id").node_type

    reactions = nodes[nodes.node_type == "reaction"].copy()
    reactions["compartments"] = reactions.compartment.apply(compartments_of)

    crossing_reactions = reactions[reactions.compartments.apply(len) > 1]
    plasma_membrane_reactions = crossing_reactions[
        crossing_reactions.compartments.apply(lambda names: EXTRACELLULAR_COMPARTMENT in names)]
    internal_crossing_reactions = crossing_reactions[
        crossing_reactions.compartments.apply(lambda names: EXTRACELLULAR_COMPARTMENT not in names)]
    any_transition_ids = set(crossing_reactions.node_id)
    plasma_membrane_ids = set(plasma_membrane_reactions.node_id)

    release_reaction_ids = set(edges.loc[edges.relation_type == "regulates_release", "target_id"])
    ion_flux_edges = edges[edges.relation_type.isin(ION_FLUX_RELATIONS)]
    ion_flux_reaction_ids = (set(ion_flux_edges.source_id) | set(ion_flux_edges.target_id)) & set(reactions.node_id)
    membrane_potential_ids = set(nodes.loc[nodes.node_type == "membrane_potential", "node_id"])
    narrow_ids = release_reaction_ids | ion_flux_reaction_ids | membrane_potential_ids

    extracellular_metabolite_ids = set(
        nodes.loc[(nodes.node_type == "metabolite") & (nodes.compartment == EXTRACELLULAR_COMPARTMENT), "node_id"])
    ligand_edges = edges[
        edges.relation_type.isin(LIGAND_RELATIONS)
        & edges.source_id.isin(extracellular_metabolite_ids)
        & edges.target_id.map(node_type_of).isin(["protein", "protein_entity"])]
    ligands_of_any_protein = set(ligand_edges.source_id)

    coupled_receptor_ids = set(edges.loc[edges.relation_type.isin(COUPLING_RELATIONS), "source_id"])
    ion_flux_catalyst_ids = set(edges.loc[
        (edges.relation_type == "catalyzed_by") & edges.target_id.isin(ion_flux_reaction_ids), "source_id"])
    members_of_ion_flux_entities = set(edges.loc[
        (edges.relation_type == "member_of") & edges.target_id.isin(ion_flux_catalyst_ids), "source_id"])
    presynaptic_receptor_ids = set(edges.loc[
        edges.evidence_source.fillna("").str.startswith(ENDOGENOUS_LIGAND_EVIDENCE_PREFIX), "target_id"])
    typed_receptor_ids = (coupled_receptor_ids | ion_flux_catalyst_ids | members_of_ion_flux_entities
                          | presynaptic_receptor_ids)
    ligands_of_typed_receptors = set(ligand_edges.loc[ligand_edges.target_id.isin(typed_receptor_ids), "source_id"])

    def plasma_membrane_reactions_moving(metabolite_ids: set[str]) -> set[str]:
        touching = edges[(edges.source_id.isin(metabolite_ids) & edges.target_id.isin(plasma_membrane_ids))
                         | (edges.target_id.isin(metabolite_ids) & edges.source_id.isin(plasma_membrane_ids))]
        return (set(touching.source_id) | set(touching.target_id)) & plasma_membrane_ids

    marked = {
        "any_compartment_transition": any_transition_ids,
        "plasma_membrane_crossing": plasma_membrane_ids,
        "narrow_relation_types": narrow_ids,
        "ligand_crossing_any_protein": plasma_membrane_reactions_moving(ligands_of_any_protein) | narrow_ids,
        "ligand_crossing_typed_receptor": plasma_membrane_reactions_moving(ligands_of_typed_receptors) | narrow_ids,
    }
    intermediate = {
        "reactions": reactions,
        "crossing_reactions": crossing_reactions,
        "internal_crossing_reactions": internal_crossing_reactions,
        "release_reaction_ids": release_reaction_ids,
        "ion_flux_reaction_ids": ion_flux_reaction_ids,
        "membrane_potential_ids": membrane_potential_ids,
        "extracellular_metabolite_ids": extracellular_metabolite_ids,
        "ligands_of_any_protein": ligands_of_any_protein,
        "ligands_of_typed_receptors": ligands_of_typed_receptors,
        "typed_receptor_ids": typed_receptor_ids,
    }
    return marked, intermediate


def count_candidates(graph_directory: Path) -> dict:
    nodes = pd.read_parquet(graph_directory / "nodes.parquet")
    edges = pd.read_parquet(graph_directory / "edges.parquet")
    number_of_nodes = len(nodes)
    marked, intermediate = marked_node_sets(nodes, edges)
    reactions = intermediate["reactions"]
    number_of_reactions = len(reactions)
    crossing_reactions = intermediate["crossing_reactions"]
    internal_crossing_reactions = intermediate["internal_crossing_reactions"]
    release_reaction_ids = intermediate["release_reaction_ids"]
    ion_flux_reaction_ids = intermediate["ion_flux_reaction_ids"]
    membrane_potential_ids = intermediate["membrane_potential_ids"]
    extracellular_metabolite_ids = intermediate["extracellular_metabolite_ids"]
    ligands_of_any_protein = intermediate["ligands_of_any_protein"]
    ligands_of_typed_receptors = intermediate["ligands_of_typed_receptors"]
    typed_receptor_ids = intermediate["typed_receptor_ids"]

    def has_gene_rule(reaction_frame: pd.DataFrame) -> pd.Series:
        return reaction_frame.gene_reaction_rule.fillna("").str.len() > 0

    def definition_summary(marked_ids: set[str]) -> dict:
        marked_reactions = reactions[reactions.node_id.isin(marked_ids)]
        reached = with_direct_neighbours(marked_ids, edges)
        return {
            "marked_nodes": len(marked_ids),
            "marked_reactions": len(marked_reactions),
            "marked_reactions_share_of_reactions": round(len(marked_reactions) / number_of_reactions, 4),
            "marked_reactions_with_gene_rule": int(has_gene_rule(marked_reactions).sum()),
            "marked_reactions_without_gene_rule": int((~has_gene_rule(marked_reactions)).sum()),
            "marked_or_adjacent_nodes": len(reached),
            "marked_or_adjacent_share_of_nodes": round(len(reached) / number_of_nodes, 4),
            "marked_reactions_by_subsystem": marked_reactions.subsystem.fillna("(none)").value_counts().head(8).to_dict(),
        }

    display_name_of = nodes.set_index("node_id").display_name
    return {
        "graph_directory": str(graph_directory),
        "inputs_sha256": {name: file_sha256(graph_directory / name) for name in ("nodes.parquet", "edges.parquet")},
        "nodes": number_of_nodes,
        "edges": len(edges),
        "reactions": number_of_reactions,
        "crossings_by_compartment_set": {
            ";".join(names): int(count) for names, count in crossing_reactions.compartments.value_counts().head(12).items()},
        "internal_crossings_not_touching_extracellular": len(internal_crossing_reactions),
        "release_reactions": sorted(display_name_of[reaction_id] for reaction_id in release_reaction_ids),
        "ion_flux_reactions": len(ion_flux_reaction_ids),
        "membrane_potential_nodes": sorted(membrane_potential_ids),
        "extracellular_metabolites": len(extracellular_metabolite_ids),
        "extracellular_metabolites_binding_any_protein": len(ligands_of_any_protein),
        "extracellular_metabolites_binding_a_typed_receptor": len(ligands_of_typed_receptors),
        "typed_receptor_ligand_names": sorted(display_name_of[metabolite_id] for metabolite_id in ligands_of_typed_receptors),
        "typed_receptors": len(typed_receptor_ids),
        "typing_leaves_out": "nuclear receptors and receptor tyrosine kinases, which no relation of the graph types",
        "definitions": {name: definition_summary(node_ids) for name, node_ids in marked.items()},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("graph_directory", type=Path)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    counts = count_candidates(arguments.graph_directory)
    arguments.output.write_text(json.dumps(counts, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for definition_name, summary in counts["definitions"].items():
        print(f"{definition_name}: {summary['marked_reactions']} reactions "
              f"({summary['marked_reactions_share_of_reactions']:.1%}), "
              f"{summary['marked_or_adjacent_share_of_nodes']:.1%} of nodes marked or adjacent")


if __name__ == "__main__":
    main()
