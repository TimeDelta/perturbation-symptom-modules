"""Reaction expression features that follow a rewired graph (H2's rewiring control; the user's decision of 8 October 2026).

Two node inputs of the confirmatory models carry gene expression onto reactions through the Human-GEM gene rules: the
reaction_brain descriptor block (brain_expression_descriptors.brain_expression_blocks) and the reactions' cell-class
weights (brain_expression_weights.node_cell_class_weights). A model trained on a rewired graph that keeps them still
learns which genes catalyse each reaction through its features, so the real-minus-rewired difference would leave out
part of what the wiring carries. Here a reaction's rule is rewritten onto its rewired catalysts, and both inputs are
recomputed from the rewritten rules with the functions that built them, so a reaction's expression in those two inputs is
that of the genes the rewired graph says catalyse it.

A protein complex's cell-class gate is recomputed the same way (decision 4.2b, the owner, 13 October 2026:
"Rewire the complex gates for that control"). Preregistration item 30 gives a complex the cell-class weight of its
limiting member, taken over its member_of edges, so that weight is a third input carrying expression through the
wiring. The rewiring already permutes member_of like every other relation, but the stored weights file keeps the real
gates, so before this a rewired run still carried the real complexes' expression structure through 1,523 nodes and
its rewired arm was not fully rewired. Here the gate is recomputed from the rewired membership: a complex takes the
limiting member of whichever genes the rewired graph says belong to it. Nothing else about a complex changes, and a
complex whose rewired members carry no expression falls back to weight 1, as item 30 already leaves the 158 complexes
whose real members carry none.

The two structural inputs that carry expression onto reactions are recomputed here too, since 26 December 2026,
**but not on a graph past the gene and protein split, which is the graph the registered model loads**: there the
catalysis edges run protein -> reaction and protein nodes carry no expression, so the recompute would erase the
feature instead of rewiring it and rewired_reaction_brain_expression refuses. Amendment item 61 (g) records what
is owed to reach that graph. Since
12 December 2026 (decision 9.169) the base build and the manganese and neuronal variants give each reaction of their
finished tables the largest GTEx brain value over the genes that catalyse it and the brain_expressed flag when any of
those genes carries it (build_physiology_graph.propagate_brain_expression_to_reactions), and the loader reads both as
structural node features (ExperimentData.node_brain_expression and node_brain_expressed). The owner ruled on 25
December 2026 that this control is to recompute both ("Recompute both", decision 9.169), and
rewired_reaction_brain_expression below does it by applying that same function to the rewired catalysis edges, so the
rule lives in one place and the two arms cannot drift apart. **What every rewired run before 26 December 2026 did**:
it kept the real graph's value and flag on each reaction, both following the real catalysts rather than the rewired
ones, so part of what the wiring carries stayed in the rewired arm.
On a graph built before 12 December 2026 no reaction carries the flag, and none carries the value except the reactions
of item 37a's split, which only the 37a branch's scratch builds held before then; for those graphs the flag is False on
every reaction in both arms and the value 0 on every other reaction, and the recompute changes nothing.

The catalysis relations for the expression rule are **both** of REACTION_CATALYSIS_RELATIONS - catalyzed_by and
catalyzes_reverse_transport, the relation of the curated reverse-transport reactions - and not catalyzed_by alone,
which is the set the gene rules above are rewritten over. The two differ: a reaction catalysed only through
catalyzes_reverse_transport takes a value and a flag from that catalyst but has no gene rule token rewritten for it.

Rewriting. A degree-preserving rewiring of catalyzed_by (gene or protein entity -> reaction) keeps every reaction's
number of catalysts. Per reaction the catalysts it keeps map to themselves and the others are paired in node order,
old with new (any pairing is one more random choice on top of the rewiring). Each gene token of the rule is replaced by
the Ensembl id of its paired new catalyst, or by a token that matches no gene when that catalyst has no Ensembl id of its
own (a Reactome protein entity, a gene named by symbol only), which evaluate_gene_rule skips as it skips any gene
without expression. The and/or structure of the rule is kept. A rule gene with no catalyzed_by edge to its reaction
(8 mentions on graph_full_neuronal) stays as it is. Intrinsic node properties (protein embeddings, metabolite and
reaction chemistry, a gene's own expression) are not wiring and stay as they are.
"""
from __future__ import annotations

from collections import defaultdict

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import RULE_TOKEN, brain_expression_blocks
from mechanistic_pathway_learning.graph.build_physiology_graph import (
    REACTION_CATALYSIS_RELATIONS,
    propagate_brain_expression_to_reactions,
)
from mechanistic_pathway_learning.graph.brain_expression_weights import (
    ALL_CELLS_CLASS,
    COMPLEX_NODE_TYPE,
    DETECTION_THRESHOLD_NCPM,
    MEMBER_RELATION,
    complex_limiting_member_expression,
    node_cell_class_weights,
    relative_expression_weights,
)

RULE_OPERATORS = {"(", ")", "and", "or"}
NO_EXPRESSION_TOKEN = "NO_EXPRESSION:{node}"


def substitute_rule_genes(rule: str, replacement: dict[str, str]) -> str:
    """The rule with every gene token found in replacement replaced; operators, parentheses and other genes kept."""
    return " ".join(replacement.get(token, token) if token not in RULE_OPERATORS else token for token in RULE_TOKEN.findall(rule))


def rewired_gene_reaction_rules(nodes: pd.DataFrame, edges_before: np.ndarray, edges_after: np.ndarray, catalysis: np.ndarray) -> tuple[pd.Series, dict]:
    """node_id-indexed rules of the reactions after the rewiring of catalyzed_by, and counts for the record.

    nodes: the graph's nodes table in node-index order (node_id, node_type, ensembl_gene_id, gene_reaction_rule);
    edges_before and edges_after: [2, E] node indices; catalysis: boolean per edge, the catalyzed_by edges."""
    ensembl = nodes.ensembl_gene_id.where(nodes.node_type.isin(("gene", "protein"))).to_numpy()  # protein: the catalyst on a split graph
    node_ids = nodes.node_id.to_numpy()

    def token(node: int) -> str:
        value = ensembl[node]
        return str(value) if isinstance(value, str) and value else NO_EXPRESSION_TOKEN.format(node=node_ids[node])

    catalysts_before, catalysts_after = defaultdict(set), defaultdict(set)
    for (source, target), (new_source, new_target) in zip(edges_before[:, catalysis].T.tolist(), edges_after[:, catalysis].T.tolist()):
        catalysts_before[target].add(source)
        catalysts_after[new_target].add(new_source)
    rules = nodes.gene_reaction_rule.fillna("").to_numpy()
    rewritten = pd.Series(rules, index=pd.Index(node_ids, name="node_id"), dtype=object)
    counts = {"reactions_with_a_rule": 0, "rules_changed": 0, "rule_genes_replaced": 0, "rule_genes_without_an_edge": 0,
              "rule_genes_replaced_by_a_catalyst_without_expression": 0}
    for reaction in np.flatnonzero((nodes.node_type == "reaction").to_numpy() & (rules != "")):
        counts["reactions_with_a_rule"] += 1
        before, after = catalysts_before.get(reaction, set()), catalysts_after.get(reaction, set())
        if len(before) != len(after):
            raise ValueError(f"reaction {node_ids[reaction]} has {len(before)} catalysts before the rewiring and {len(after)} after; not a degree-preserving rewiring")
        kept = before & after
        pairing = {old: old for old in kept} | dict(zip(sorted(before - kept), sorted(after - kept)))
        replacement = {token(old): token(new) for old, new in pairing.items()}
        rule_genes = {gene for gene in RULE_TOKEN.findall(rules[reaction]) if gene not in RULE_OPERATORS}
        counts["rule_genes_without_an_edge"] += len(rule_genes - set(replacement))
        changed = {gene for gene in rule_genes if replacement.get(gene, gene) != gene}
        counts["rule_genes_replaced"] += len(changed)
        counts["rule_genes_replaced_by_a_catalyst_without_expression"] += sum(replacement[gene].startswith("NO_EXPRESSION:") for gene in changed)
        if changed:
            counts["rules_changed"] += 1
            rewritten.iloc[reaction] = substitute_rule_genes(rules[reaction], replacement)
    return rewritten, counts


def rewired_reaction_brain_block(nodes: pd.DataFrame, rules: pd.Series, gene_expression: pd.DataFrame) -> pd.DataFrame:
    """The reaction_brain_* columns recomputed from rules (node_id-indexed) and the Ensembl-indexed expression table the
    descriptors were built from (gene rows are not needed: only the reaction block is returned)."""
    rewired_nodes = nodes.assign(gene_reaction_rule=rules.reindex(nodes.node_id).to_numpy())
    blocks = brain_expression_blocks(rewired_nodes, gene_expression, symbol_to_ensembl=None)
    return blocks[[column for column in blocks.columns if column.startswith("reaction_brain_")]]


def rewired_reaction_cell_class_weights(nodes: pd.DataFrame, rules: pd.Series, class_expression: pd.DataFrame, include_all_cells_class: bool = True) -> pd.DataFrame:
    """Cell-class weights of the reactions (other rows unchanged by a rewiring) recomputed from rules."""
    rewired_nodes = nodes.assign(gene_reaction_rule=rules.reindex(nodes.node_id).to_numpy())
    weights = node_cell_class_weights(rewired_nodes, class_expression, symbol_to_ensembl=None, include_all_cells_class=include_all_cells_class)
    return weights[(nodes.node_type == "reaction").to_numpy()]


def rewired_catalysis_edges(nodes: pd.DataFrame, edges_after: np.ndarray, catalysis: np.ndarray,
                            relation_name_of_each_edge: np.ndarray) -> pd.DataFrame:
    """The catalysis edges the rewiring produced, as a (source_id, target_id, relation_type) table, keeping each
    edge's own relation name so that the expression rule sees the same relations it sees on the real graph."""
    node_ids = nodes.node_id.to_numpy()
    sources, targets = edges_after[:, catalysis]
    return pd.DataFrame({"source_id": node_ids[sources], "target_id": node_ids[targets],
                         "relation_type": np.asarray(relation_name_of_each_edge, dtype=object)[catalysis]})


def rewired_reaction_brain_expression(nodes: pd.DataFrame, edges_after: np.ndarray, catalysis: np.ndarray,
                                      relation_name_of_each_edge: np.ndarray) -> tuple[pd.DataFrame, dict]:
    """Each reaction's brain-expression value and flag recomputed from its rewired catalysts: decision 9.169, the
    owner on 25 December 2026, "Recompute both".

    The rule is not written again here. build_physiology_graph.propagate_brain_expression_to_reactions holds it for
    the real graph - the largest brain_median_tpm_max, and the largest HPA brain-region value where the nodes carry
    it, over the genes joined to the reaction by a relation of REACTION_CATALYSIS_RELATIONS, the flag when any of
    those genes is flagged, NaN and False for a reaction with no catalyst - and this applies that same function to
    the rewired catalysis edges. So the two arms read one implementation, and a later change to the rule reaches
    both. Gene rows keep their own values, as they must: a gene's expression is its own property and is not wiring.

    Returns the nodes table with the reaction rows recomputed, and counts for the run's record. The counts compare
    the recomputed reaction rows against the ones the nodes table came in with, which for the caller is the real
    graph's own propagation, read from nodes.parquet: that difference is what the control exists to make.
    """
    rewired_edges = rewired_catalysis_edges(nodes, edges_after, catalysis, relation_name_of_each_edge)
    # propagate_brain_expression_to_reactions finds the catalyst end by node_type == "gene", which holds in the base
    # build, where it runs BEFORE the gene and protein split. After the split the catalysis edges run
    # protein -> reaction (23,558 of 23,922 on release v0.5's graph_full) and protein nodes carry no expression at
    # all (0 of 12,718 have a value), so running it there would give every reaction NaN and False: it would ERASE
    # the feature rather than rewire it, which is worse than the leak this recompute exists to close. Refuse instead.
    node_type = nodes.drop_duplicates("node_id").set_index("node_id")["node_type"]
    source_type, target_type = rewired_edges.source_id.map(node_type), rewired_edges.target_id.map(node_type)
    joins_a_gene_to_a_reaction = (((source_type == "gene") & (target_type == "reaction"))
                                  | ((source_type == "reaction") & (target_type == "gene")))
    if len(rewired_edges) and not bool(joins_a_gene_to_a_reaction.any()):
        raise ValueError(
            "no catalysis edge joins a gene node to a reaction node, so this graph has been through the gene and "
            "protein split and its catalysts are protein nodes, which carry no expression. Recomputing here would "
            "set every reaction's brain value to NaN and its flag to False rather than rewiring them. Run the "
            "recompute on a graph whose catalysis edges still run gene -> reaction, or map each protein back to its "
            "gene first (decision 9.169; graph/gene_protein_split.py holds the assignment)")
    recomputed = propagate_brain_expression_to_reactions(nodes, rewired_edges)
    is_reaction = (nodes.node_type == "reaction").to_numpy()
    flag_before = (nodes.brain_expressed == True).to_numpy()[is_reaction]  # noqa: E712 - NaN rows become False
    flag_after = (recomputed.brain_expressed == True).to_numpy()[is_reaction]  # noqa: E712
    value_before = pd.to_numeric(nodes.brain_median_tpm_max, errors="coerce").to_numpy()[is_reaction]
    value_after = pd.to_numeric(recomputed.brain_median_tpm_max, errors="coerce").to_numpy()[is_reaction]
    both_nan = np.isnan(value_before) & np.isnan(value_after)
    counts = {
        "catalysis_edges_read_for_expression": int(catalysis.sum()),
        "reactions": int(is_reaction.sum()),
        "reactions_whose_brain_expressed_flag_changed": int((flag_before != flag_after).sum()),
        "reactions_flagged_before": int(flag_before.sum()),
        "reactions_flagged_after": int(flag_after.sum()),
        "reactions_whose_brain_expression_value_changed": int((~both_nan & (value_before != value_after)).sum()),
    }
    return recomputed, counts


def rewired_member_edges(nodes: pd.DataFrame, edges_after: np.ndarray, membership: np.ndarray) -> pd.DataFrame:
    """The member_of edges the rewiring produced, as a (source_id, target_id, relation_type) table.

    nodes in node-index order; edges_after [2, E] node indices; membership boolean per edge, the member_of edges."""
    node_ids = nodes.node_id.to_numpy()
    sources, targets = edges_after[:, membership]
    return pd.DataFrame({"source_id": node_ids[sources], "target_id": node_ids[targets],
                         "relation_type": MEMBER_RELATION})


def rewired_complex_cell_class_weights(nodes: pd.DataFrame, edges_after: np.ndarray, membership: np.ndarray,
                                       class_expression: pd.DataFrame,
                                       half_saturation: float = DETECTION_THRESHOLD_NCPM,
                                       include_all_cells_class: bool = True) -> tuple[pd.DataFrame, dict]:
    """Item 30's complex gates recomputed from the rewired member_of edges (decision 4.2b).

    Returns a row for **every** complex node, not only the ones the rewired membership gives a gate. That matters:
    a complex whose real members carry expression but whose rewired members do not would otherwise keep its real
    gate, and the real gate is exactly what this control exists to remove. Such a complex gets 1 in every class,
    which is what item 30 gives a complex with nothing known about its members."""
    classes = list(class_expression.columns)
    complex_nodes = nodes.node_id[nodes.node_type == COMPLEX_NODE_TYPE]
    member_edges = rewired_member_edges(nodes, edges_after, membership)
    limiting = complex_limiting_member_expression(nodes, member_edges, class_expression)
    gated = relative_expression_weights(limiting, half_saturation) if len(limiting) else \
        pd.DataFrame(columns=classes, index=pd.Index([], name="node_id"))
    weights = pd.DataFrame(1.0, index=pd.Index(complex_nodes, name="node_id"), columns=classes)
    shared = weights.index.intersection(gated.index)
    weights.loc[shared, classes] = gated.loc[shared, classes].to_numpy()
    if include_all_cells_class:
        weights[ALL_CELLS_CLASS] = 1.0
    counts = {"member_of_edges_rewired": int(membership.sum()),
              "complexes_with_a_rewired_gate": int(len(shared)),
              "complexes_left_flat_by_the_rewiring": int(len(weights) - len(shared))}
    return weights, counts
