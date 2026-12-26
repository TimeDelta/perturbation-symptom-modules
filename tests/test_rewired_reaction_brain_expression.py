"""Checks on rewired_expression_features.rewired_reaction_brain_expression, decision 9.169 as ruled on 25 December
2026 ("Recompute both").

The point of the control is that nothing about the real wiring survives into the rewired arm. So the checks are not
that the function returns some value, but that the value it returns is the one the REWIRED catalysts give and not
the one the real catalysts gave: a world is built where the two differ for every reaction, and the recomputed
columns are compared against both.
"""

from __future__ import annotations

import numpy as np
import pytest
import pandas as pd

from mechanistic_pathway_learning.graph.build_physiology_graph import propagate_brain_expression_to_reactions
from mechanistic_pathway_learning.graph.rewired_expression_features import (
    rewired_catalysis_edges,
    rewired_reaction_brain_expression,
)


def small_world():
    """Two reactions and two genes, wired so that swapping the catalysts swaps both the value and the flag.

    GENE:HIGH is flagged and carries 100 TPM; GENE:LOW is not flagged and carries 1. Before the rewiring HIGH
    catalyses REACTION:A and LOW catalyses REACTION:B; after it they are swapped.
    """
    nodes = pd.DataFrame({
        "node_id": ["GENE:HIGH", "GENE:LOW", "REACTION:A", "REACTION:B"],
        "node_type": ["gene", "gene", "reaction", "reaction"],
        "brain_median_tpm_max": [100.0, 1.0, np.nan, np.nan],
        "brain_expressed": [True, False, False, False],
        "brain_expression_known": [True, True, False, False],
    })
    node_index = {node_id: position for position, node_id in enumerate(nodes.node_id)}
    before = np.array([[node_index["GENE:HIGH"], node_index["GENE:LOW"]],
                       [node_index["REACTION:A"], node_index["REACTION:B"]]])
    after = np.array([[node_index["GENE:LOW"], node_index["GENE:HIGH"]],
                      [node_index["REACTION:A"], node_index["REACTION:B"]]])
    catalysis = np.array([True, True])
    relation_names = np.array(["catalyzed_by", "catalyzed_by"], dtype=object)
    return nodes, before, after, catalysis, relation_names


def test_the_recomputed_columns_follow_the_rewired_catalysts_and_not_the_real_ones():
    nodes, before, after, catalysis, relation_names = small_world()
    # the caller reads nodes.parquet, which already carries the real wiring's values on its reaction rows, so the
    # recompute is given that table and its counts compare the rewired result against the real one
    real = propagate_brain_expression_to_reactions(
        nodes, rewired_catalysis_edges(nodes, before, catalysis, relation_names))
    rewired, counts = rewired_reaction_brain_expression(real, after, catalysis, relation_names)

    by_real = real.set_index("node_id")
    by_rewired = rewired.set_index("node_id")
    # the real wiring: A takes HIGH's 100 and its flag, B takes LOW's 1 and no flag
    assert by_real.loc["REACTION:A", "brain_median_tpm_max"] == 100.0
    assert bool(by_real.loc["REACTION:A", "brain_expressed"]) is True
    assert by_real.loc["REACTION:B", "brain_median_tpm_max"] == 1.0
    assert bool(by_real.loc["REACTION:B", "brain_expressed"]) is False
    # the rewired wiring: both swap, which is what the control is for
    assert by_rewired.loc["REACTION:A", "brain_median_tpm_max"] == 1.0
    assert bool(by_rewired.loc["REACTION:A", "brain_expressed"]) is False
    assert by_rewired.loc["REACTION:B", "brain_median_tpm_max"] == 100.0
    assert bool(by_rewired.loc["REACTION:B", "brain_expressed"]) is True
    assert counts["reactions_whose_brain_expressed_flag_changed"] == 2
    assert counts["reactions_whose_brain_expression_value_changed"] == 2
    # one reaction is flagged in each arm: the rewiring moves which one, and that is invisible in the total, so a
    # count of flagged reactions is no check at all that the control did its work
    assert counts["reactions_flagged_before"] == 1 and counts["reactions_flagged_after"] == 1


def test_a_gene_keeps_its_own_expression_through_the_recompute():
    """A gene's expression is its own property, not wiring, so the rewiring must not move it."""
    nodes, _, after, catalysis, relation_names = small_world()
    rewired, _ = rewired_reaction_brain_expression(nodes, after, catalysis, relation_names)
    genes = rewired[rewired.node_type == "gene"].set_index("node_id")
    assert genes.loc["GENE:HIGH", "brain_median_tpm_max"] == 100.0
    assert bool(genes.loc["GENE:HIGH", "brain_expressed"]) is True
    assert genes.loc["GENE:LOW", "brain_median_tpm_max"] == 1.0
    assert bool(genes.loc["GENE:LOW", "brain_expressed"]) is False


def test_an_identity_rewiring_changes_nothing():
    nodes, before, _, catalysis, relation_names = small_world()
    real = propagate_brain_expression_to_reactions(
        nodes, rewired_catalysis_edges(nodes, before, catalysis, relation_names))
    rewired, counts = rewired_reaction_brain_expression(real, before, catalysis, relation_names)
    pd.testing.assert_frame_equal(rewired, real)
    assert counts["reactions_whose_brain_expressed_flag_changed"] == 0


def test_both_catalysis_relations_are_read():
    """The expression rule reads catalyzed_by and catalyzes_reverse_transport; the gene rules are rewritten over
    catalyzed_by alone. A reaction catalysed only through the second relation must still take a value."""
    nodes, _, after, catalysis, _ = small_world()
    relation_names = np.array(["catalyzed_by", "catalyzes_reverse_transport"], dtype=object)
    rewired, counts = rewired_reaction_brain_expression(nodes, after, catalysis, relation_names)
    by_id = rewired.set_index("node_id")
    assert by_id.loc["REACTION:B", "brain_median_tpm_max"] == 100.0, "the reverse-transport catalyst was not read"
    assert counts["catalysis_edges_read_for_expression"] == 2


def test_a_reaction_with_no_rewired_catalyst_takes_nothing():
    nodes, _, after, catalysis, relation_names = small_world()
    orphan = pd.DataFrame({"node_id": ["REACTION:C"], "node_type": ["reaction"], "brain_median_tpm_max": [50.0],
                           "brain_expressed": [True], "brain_expression_known": [True]})
    with_orphan = pd.concat([nodes, orphan], ignore_index=True)
    rewired, _ = rewired_reaction_brain_expression(with_orphan, after, catalysis, relation_names)
    orphan_row = rewired.set_index("node_id").loc["REACTION:C"]
    assert np.isnan(orphan_row.brain_median_tpm_max), "a reaction with no catalyst must not keep a real value"
    assert bool(orphan_row.brain_expressed) is False
    assert bool(orphan_row.brain_expression_known) is False


def test_a_split_graph_is_refused_rather_than_having_its_features_erased():
    """On a graph past the gene and protein split the catalysis edges run protein -> reaction (23,558 of 23,922 on
    release v0.5's graph_full) and protein nodes carry no expression at all (0 of 12,718 have a value), so the
    propagation would give every reaction NaN and False. That erases the feature instead of rewiring it, which is
    worse than the leak the recompute exists to close, so the function refuses."""
    nodes = pd.DataFrame({
        "node_id": ["PROTEIN:P", "REACTION:R"],
        "node_type": ["protein", "reaction"],
        "brain_median_tpm_max": [np.nan, 100.0],
        "brain_expressed": [False, True],
        "brain_expression_known": [False, True],
    })
    after = np.array([[0], [1]])
    catalysis = np.array([True])
    relation_names = np.array(["catalyzed_by"], dtype=object)
    with pytest.raises(ValueError) as refusal:
        rewired_reaction_brain_expression(nodes, after, catalysis, relation_names)
    assert "gene and protein split" in str(refusal.value)
    # and the propagation it refuses to run really would have erased the value, which is why it refuses
    erased = propagate_brain_expression_to_reactions(
        nodes, rewired_catalysis_edges(nodes, after, catalysis, relation_names)).set_index("node_id")
    assert np.isnan(erased.loc["REACTION:R", "brain_median_tpm_max"])
    assert bool(erased.loc["REACTION:R", "brain_expressed"]) is False
