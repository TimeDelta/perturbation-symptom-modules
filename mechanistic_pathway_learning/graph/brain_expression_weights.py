"""Per-node cell-class weights for the cell-class propagation channels of the linear-response encoder.

Cell types enter propagation without copying the graph (the user's direction of 7 October 2026: "separate edge types
for different cell types"). Every cell class gets its own propagation channel over the same edges, and in class k
every node's response, and the perturbation's input at the perturbed node, is multiplied by the node's weight w_k at
each step. A response arriving at node t is so scaled by w_k(t), and along a path by the product of the weights of
the nodes it passes through: a reaction a cell class does not express neither holds nor passes the response in that
class's channel. This is the same as giving each class its own copy of every relation with edge weights set by the
destination's expression, but stored as one weight per node and class, so the graph keeps one adjacency and a class
costs one more column in the sparse product (LinearResponseEncoder, cell_class_weights).

The weight of a gene in class k is its expression relative to its highest class, with a half-saturation at the Human
Protein Atlas detection threshold of 1 nCPM:

    w_k(g) = x_k(g) / (max_j x_j(g) + 1)

so a gene's own top class gets nearly 1 (TH in dopaminergic neurons: 388 / 389), a class at a fiftieth of the top gets
about 0.02 (MBP in dopaminergic neurons, where its 112 nCPM is likely ambient RNA against 5,606 in oligodendrocytes;
both examples are the classes built before 4 December 2026, the dopaminergic one then atlas cluster 395), and
a gene at a few nCPM everywhere stays below 1 everywhere (2 nCPM in every class gives 2 / 3). The relative form follows
the specificity of a gene across classes rather than its absolute level, because pseudobulk single-nucleus profiles
carry ambient RNA that gives most genes a few nCPM in every class. Ambient RNA in brain single-nucleus data is
documented by Caglayan et al. 2022 ("pervasive neuronal ambient RNA contamination in all glial cell types unless glia
and neurons are physically separated prior to sequencing"; doi:10.1016/j.neuron.2022.09.010) and its size by Janssen
et al. 2023 ("on average 3-35% of the total counts (UMIs) per cell", mouse kidney; doi:10.1186/s13059-023-02978-x);
both in docs/references.bib. In the HPA table of the release read until 23 November 2026, measured on 24 October 2026 by experiments/measure_ambient_rna_hpa.py,
SNAP25 reads 43 to 118 nCPM in oligodendrocytes, astrocytes and microglia, and 62.9 percent of expressed genes are at
1 nCPM or more in all 34 cluster types (which does not by itself separate ambient RNA from broad expression).

A class's value for a gene is its largest nCPM over the class's cluster types (brain_expression_descriptors
.hpa_cell_class_table), taken gene by gene. A ratio of two genes' class values can therefore pair different cluster
types: in the release read until 23 November 2026 the excitatory VAMP1 share read 0.166 that way (VAMP1 from the lower rhombic lip, VAMP2 from thalamic
neurons), against a median of 0.047 over the forebrain excitatory cluster types (decision 9.68). Complex gates are
barely affected: the minimum over subunits of class maxima exceeds the maximum over cluster types of the minimum by
more than 1.5 times in 0.4 percent of Human-GEM "and"-rule and class pairs (24 October 2026, on a scratch graph).

Reactions take their class expression from the Human-GEM gene rule (minimum over "and", maximum over "or", as for the
descriptors: brain_expression_descriptors.evaluate_gene_rule) on the raw nCPM, then the same relative weight. Nodes
that carry no expression get weight 1 in every class, so a class channel does not block what nothing is known about:
metabolites (shared by every cell that holds them), the Reactome protein entities, the membrane potential, genes absent
from the expression tables and reactions whose rule names no known gene (transport, exchange and spontaneous
reactions). An all_cells class of weight 1 everywhere can be added, which gives the original propagation as one of the
channels, so a model with cell classes contains the model without them.

A protein complex takes the expression of its **limiting member**, per class (the owner, 13 October 2026, decision
4.2: "Taking the complex's limiting member weight per type makes sense i think but only if it applies at the
complex itself"). A complex is a `protein_entity` node that its members reach by `member_of` and that reaches
reactions by `catalyzed_by`, `activates`, `inhibits` and `substrate_of`, so a response travels gene -> complex ->
reaction and crosses the complex node. Placing the weight there gates every path through it exactly once, which is
what a complex is: an obligate subunit a class does not express shuts it in that class however abundant the others
are. Leaving the members to carry it alone, which is what happened before, gates each path by whichever member it
arrived through, so an abundant subunit lets the response past while another is missing - a maximum over the
members where a complex is a minimum.

**The minimum is taken on the raw nCPM and the relative weight formed afterwards**, which is the same order the
reactions use: a complex is the "and" of its subunits and `evaluate_gene_rule` already takes "and" as a minimum
over raw expression. Taking it the other way round, as a minimum over the members' relative weights, composes a
specificity measure across subunits rather than an availability: two subunits with different top classes then pull
each other down in every class, and only 45 percent of complexes keep any class at 0.9 or above, against 69
percent under the registered order (docs/generated/complex_limiting_member_weight.md). A complex available nowhere is a
complex nothing propagates through anywhere.

A member with a curated alternative (decision 9.68 (a): VAMP1 beside VAMP2 as the vesicle SNARE,
docs/curated_alternative_members.csv) is a disjunction inside the complex: the pair counts as one member whose raw
expression is the larger of the two, and the minimum is taken over members afterwards. Without that, the alternative
joining 16 vesicle entities would set their gate to its own level in every class where it is the scarcer paralog,
which would shut release for the primary's routes too.

Extracellular metabolites (Human-GEM compartment "e") can be marked as one pool shared by every class
(extracellular_pool_nodes): a transmitter released by one class then reaches the receptors of every other class.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import SymbolMaps, evaluate_gene_rule, gene_node_ensembl_ids, held_identifiers

DETECTION_THRESHOLD_NCPM = 1.0
ALL_CELLS_CLASS = "all_cells"
EXTRACELLULAR_COMPARTMENT = "e"


def relative_expression_weights(class_expression: pd.DataFrame, half_saturation: float = DETECTION_THRESHOLD_NCPM) -> pd.DataFrame:
    """x_k / (max_j x_j + half_saturation) per row; rows with no value in any class stay missing."""
    values = class_expression.astype(float).clip(lower=0.0)
    return values.div(values.max(axis=1) + half_saturation, axis=0)


COMPLEX_NODE_TYPE = "protein_entity"
MEMBER_RELATION = "member_of"


def complex_limiting_member_expression(nodes: pd.DataFrame, member_edges: pd.DataFrame, class_expression: pd.DataFrame,
                                       symbol_to_ensembl: SymbolMaps = None,
                                       alternative_groups: list[frozenset[str]] | None = None) -> pd.DataFrame:
    """Per complex node and class, the minimum raw nCPM over the members that have one. Decision 4.2.

    Indexed by complex node_id, one column per class, and a complex no member of which carries expression is absent
    from the result rather than present at zero, so the caller leaves it at weight 1 - the same convention the
    encoder already uses for a reaction whose rule names no known gene.

    The minimum is on the raw expression, not on the members' relative weights: a complex is the "and" of its
    subunits and evaluate_gene_rule already reads "and" that way, so this keeps the two aggregations in the same
    order. See the module docstring for what the other order costs.

    alternative_groups: sets of gene node ids that are alternatives for one member (decision 9.68 (a): VAMP1 beside
    VAMP2; graph/curated_mechanisms.py). Within a complex the members of one group count as one member whose raw
    expression is the largest of theirs, the "or" of evaluate_gene_rule, before the minimum over members.

    A member gene node reads class_expression by gene_node_ensembl_ids with the table's held ids, as node_cell_class_weights
    reads it."""
    classes = list(class_expression.columns)
    is_gene = (nodes.node_type == "gene").to_numpy()
    gene_ensembl = gene_node_ensembl_ids(nodes, symbol_to_ensembl, held_identifiers(class_expression))
    expression_of_gene_node = class_expression.reindex(gene_ensembl[is_gene].to_numpy())
    expression_of_gene_node.index = pd.Index(nodes.node_id[is_gene], name="node_id")

    complex_nodes = set(nodes.node_id[nodes.node_type == COMPLEX_NODE_TYPE])
    edges_into_complexes = member_edges[(member_edges.relation_type == MEMBER_RELATION)
                                        & member_edges.target_id.isin(complex_nodes)]
    members = edges_into_complexes.join(expression_of_gene_node, on="source_id", how="inner")
    if members.empty:
        return pd.DataFrame(columns=classes, index=pd.Index([], name="node_id"))
    group_of_gene = {gene: "|".join(sorted(group)) for group in (alternative_groups or []) for gene in group}
    members = members.assign(member_key=members.source_id.map(lambda gene: group_of_gene.get(gene, gene)))
    # the "or" inside a group first (one value per complex and member, the largest), then the "and" over members
    limiting = members.groupby(["target_id", "member_key"])[classes].max().groupby(level="target_id").min()
    limiting.index.name = "node_id"
    return limiting.dropna(how="all")


def node_cell_class_weights(nodes: pd.DataFrame, class_expression: pd.DataFrame, symbol_to_ensembl: SymbolMaps = None,
                            half_saturation: float = DETECTION_THRESHOLD_NCPM, include_all_cells_class: bool = True,
                            member_edges: pd.DataFrame | None = None,
                            alternative_groups: list[frozenset[str]] | None = None) -> pd.DataFrame:
    """node_id-indexed weights in [0, 1], one column per class of class_expression (an Ensembl-indexed nCPM table), plus
    ALL_CELLS_CLASS when include_all_cells_class; see the module docstring for which nodes get what.

    member_edges: the graph's edge table, used only for its `member_of` rows, which give each protein complex the
    expression of its limiting member (decision 4.2). Omitted, every complex keeps weight 1 in every class, which
    is the behaviour before that decision. alternative_groups: see complex_limiting_member_expression.

    A gene node reads class_expression by gene_node_ensembl_ids with the table's held ids: its own Ensembl id when the
    table holds it, else the first id its symbol resolves to through symbol_to_ensembl (one map or a sequence) that the
    table holds. Reactions read the rows their rules name, alias rows included
    (brain_expression_descriptors.add_identifier_aliases). Until 14 December 2026 a gene node whose own id the table
    lacked read nothing, although the table might hold the gene under another id."""
    classes = list(class_expression.columns)
    weights = pd.DataFrame(1.0, index=pd.Index(nodes.node_id, name="node_id"), columns=classes)

    is_gene = (nodes.node_type == "gene").to_numpy()
    gene_ensembl = gene_node_ensembl_ids(nodes, symbol_to_ensembl, held_identifiers(class_expression))[is_gene]
    gene_weights = relative_expression_weights(class_expression, half_saturation).reindex(gene_ensembl.to_numpy())
    weights.loc[is_gene, classes] = gene_weights.fillna(1.0).to_numpy()

    if member_edges is not None:
        limiting = complex_limiting_member_expression(nodes, member_edges, class_expression, symbol_to_ensembl, alternative_groups)
        if len(limiting):
            complex_weights = relative_expression_weights(limiting, half_saturation)
            # fillna(1.0) as the gene and reaction branches do: a class in which the complex's members carry no
            # value has nothing to say about it, and the frame's own default for "nothing to say" is 1.0. Until
            # 26 December 2026 this branch alone assigned the weights without it, so such a class was left NaN
            # while every other node type fell back to 1.0, and the NaN then multiplied that class's response.
            weights.loc[complex_weights.index, classes] = complex_weights[classes].fillna(1.0).to_numpy()

    is_reaction = (nodes.node_type == "reaction").to_numpy()
    rules = nodes.gene_reaction_rule[is_reaction].fillna("").to_numpy()
    reaction_expression = pd.DataFrame({class_name: [evaluate_gene_rule(rule, class_expression[class_name].dropna().to_dict()) for rule in rules]
                                        for class_name in classes})
    weights.loc[is_reaction, classes] = relative_expression_weights(reaction_expression, half_saturation).fillna(1.0).to_numpy()
    if include_all_cells_class:
        weights[ALL_CELLS_CLASS] = 1.0
    return weights


def extracellular_pool_nodes(nodes: pd.DataFrame) -> np.ndarray:
    """Boolean per node: an extracellular metabolite (Human-GEM compartment "e")."""
    return ((nodes.node_type == "metabolite") & (nodes.compartment.fillna("") == EXTRACELLULAR_COMPARTMENT)).to_numpy()
