"""Preregistration item 20, built 14 October 2026: the per-edge stoichiometric demand.

Until now `bottleneck_edge_demand` was None and every demand was 1, so a reaction consuming two molecules counted
as one - the owner's acetylcholine example. The graph build now writes `stoichiometric_coefficient` on its reaction
edges and the encoder maps it onto the bottleneck adjacency.

A `product_of` edge keeps demand 1 since decision 9.65, ruled by the owner on 14 December 2026 as an erratum to
item 32b: its source is the reaction, which the step does not consume, so its coefficient is a yield and not a cost.

A carrier edge takes the coefficient the graph states for it since decision 9.189, ruled by the owner on 24 December
2026: its consumer edge is charged under `cosubstrate_of` and its yield edge keeps demand 1 under `coproduct_of`. Until
then the coefficient was keyed by the graph's relation, found no entry and left every carrier entry at 1.
"""
from __future__ import annotations

import torch

from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder


def small_encoder() -> tuple[LinearResponseEncoder, dict]:
    """Four nodes: two substrates into one reaction, which makes one product."""
    relation_types = ["substrate_of", "product_of"]
    edges = {
        "edge_source": torch.tensor([0, 1, 2]),
        "edge_target": torch.tensor([2, 2, 3]),
        "edge_relation": torch.tensor([0, 0, 1]),
        "edge_sign": torch.tensor([1.0, 1.0, 1.0]),
    }
    encoder = LinearResponseEncoder(num_graph_nodes=4, relation_types=relation_types,
                                    node_features=torch.zeros((4, 1)), node_state_dim=2, **edges)
    return encoder, edges


def test_the_demand_starts_at_one_everywhere():
    encoder, _ = small_encoder()
    assert encoder.bottleneck_edge_demand is None, "the registered default before item 20 was built"


def test_a_stated_coefficient_reaches_the_bottleneck_entry():
    """Two molecules of node 0 per turnover, one of node 1."""
    encoder, edges = small_encoder()
    counts = encoder.set_bottleneck_edge_demand_from_edges(
        edges["edge_source"], edges["edge_target"], edges["edge_relation"],
        torch.tensor([2.0, 1.0, 3.0]))
    demand = encoder.bottleneck_edge_demand
    assert demand is not None and demand.shape == encoder.bottleneck_edge_source.shape
    stated = {}
    for position in range(len(demand)):
        key = (int(encoder.bottleneck_edge_relation[position]), int(encoder.bottleneck_edge_source[position]),
               int(encoder.bottleneck_edge_target[position]))
        stated[key] = float(demand[position])
    assert stated[(0, 0, 2)] == 2.0, "node 0 is consumed twice per turnover"
    assert stated[(0, 1, 2)] == 1.0
    assert stated[(1, 2, 3)] == 1.0, "the product_of edge states a yield of 3, which decision 9.65 does not charge"
    assert counts["entries_above_one"] == 1
    assert counts["largest_demand"] == 2.0
    assert counts["entries_left_at_one_for_a_stated_yield"] == 1


def test_a_derived_relation_keeps_demand_one():
    """`depletes_substrate` and `product_opposes` are built by the encoder, not stated by the graph."""
    encoder, edges = small_encoder()
    encoder.set_bottleneck_edge_demand_from_edges(
        edges["edge_source"], edges["edge_target"], edges["edge_relation"], torch.tensor([2.0, 1.0, 3.0]))
    stated_relations = {0, 1}
    for position in range(len(encoder.bottleneck_edge_demand)):
        if int(encoder.bottleneck_edge_relation[position]) not in stated_relations:
            assert float(encoder.bottleneck_edge_demand[position]) == 1.0


def test_a_product_of_edge_keeps_demand_one_because_its_coefficient_is_a_yield():
    """Decision 9.65, ruled 14 December 2026 (option (a)): on a `product_of` edge the source is the reaction, which
    the step does not consume, and the coefficient says how many copies of the product one turnover makes. Dividing
    by it would read a yield as a cost, so the entry keeps demand 1 whatever the graph states; the `substrate_of`
    side is item 20's registered reading and keeps its coefficient."""
    encoder, edges = small_encoder()
    counts = encoder.set_bottleneck_edge_demand_from_edges(
        edges["edge_source"], edges["edge_target"], edges["edge_relation"],
        torch.tensor([2.0, 1.0, 77243.0]))
    product_relation_row = encoder.relation_names.index("product_of")
    for position in range(len(encoder.bottleneck_edge_demand)):
        if int(encoder.bottleneck_edge_relation[position]) == product_relation_row:
            assert float(encoder.bottleneck_edge_demand[position]) == 1.0, "a yield is not a demand"
    assert counts["largest_demand"] == 2.0, "the lumped lipoprotein yield of decision 9.65 no longer sets the largest"
    assert counts["entries_left_at_one_for_a_stated_yield"] == 1
    assert counts["entries_clamped_up_from_a_fraction"] == 0, "a yield left at one was not clamped up"


def carrier_encoder() -> tuple[LinearResponseEncoder, dict]:
    """Five nodes: a carrier (0) and a main substrate (3) into one reaction (1), which makes a product (2) and returns
    the carrier's other form (4). The edges 0 -> 1 and 1 -> 4 are the carrier's."""
    relation_types = ["substrate_of", "product_of"]
    edges = {
        "edge_source": torch.tensor([0, 3, 1, 1]),
        "edge_target": torch.tensor([1, 1, 2, 4]),
        "edge_relation": torch.tensor([0, 0, 1, 1]),
        "edge_sign": torch.tensor([1.0, 1.0, 1.0, 1.0]),
    }
    encoder = LinearResponseEncoder(num_graph_nodes=5, relation_types=relation_types, node_features=torch.zeros((5, 1)),
                                    node_state_dim=2, cofactor_edges=torch.tensor([True, False, False, True]), **edges)
    return encoder, edges


def demand_by_relation_and_edge(encoder: LinearResponseEncoder) -> dict:
    return {(encoder.relation_names[int(encoder.bottleneck_edge_relation[position])],
             int(encoder.bottleneck_edge_source[position]), int(encoder.bottleneck_edge_target[position])):
            float(encoder.bottleneck_edge_demand[position]) for position in range(len(encoder.bottleneck_edge_demand))}


def test_a_carrier_consumer_edge_takes_its_stated_coefficient():
    """Decision 9.189, ruled 24 December 2026: a carrier's `substrate_of` edge sits in the stack under `cosubstrate_of`,
    and its stated coefficient follows it there. Before, the coefficient was keyed by the graph's relation, found no
    entry and the carrier stayed at demand 1 while the main substrate beside it was charged (wave 6 finding 10)."""
    encoder, edges = carrier_encoder()
    counts = encoder.set_bottleneck_edge_demand_from_edges(
        edges["edge_source"], edges["edge_target"], edges["edge_relation"], torch.tensor([2.0, 3.0, 1.0, 1.0]))
    demand = demand_by_relation_and_edge(encoder)
    assert demand[("cosubstrate_of", 0, 1)] == 2.0, "the carrier is consumed twice per turnover"
    assert demand[("substrate_of", 3, 1)] == 3.0
    assert counts["carrier_consumer_entries_above_one"] == 1
    assert counts["entries_with_a_stated_coefficient"] == 4, "every stated edge finds its entry, the carrier's two included"


def test_a_carrier_yield_edge_keeps_demand_one():
    """A carrier's `product_of` edge sits under `coproduct_of`, and decision 9.65's "demand 1 on every `product_of`
    edge" covers it: its coefficient is a yield. Without `coproduct_of` in the registered rule, the repair of decision
    9.189 would have charged it."""
    encoder, edges = carrier_encoder()
    counts = encoder.set_bottleneck_edge_demand_from_edges(
        edges["edge_source"], edges["edge_target"], edges["edge_relation"], torch.tensor([2.0, 3.0, 1.0, 5.0]))
    demand = demand_by_relation_and_edge(encoder)
    assert demand[("coproduct_of", 1, 4)] == 1.0, "a yield is not a demand, on a carrier as on any product"
    assert demand[("product_of", 1, 2)] == 1.0
    assert counts["entries_left_at_one_for_a_stated_yield"] == 1
    assert counts["largest_demand"] == 3.0


def test_a_mismatched_coefficient_count_is_refused():
    encoder, edges = small_encoder()
    try:
        encoder.set_bottleneck_edge_demand_from_edges(edges["edge_source"], edges["edge_target"],
                                                      edges["edge_relation"], torch.tensor([2.0]))
    except ValueError as error:
        assert "one per edge" in str(error)
    else:
        raise AssertionError("a coefficient per edge is required")


def test_a_fractional_coefficient_is_clamped_to_one_and_counted():
    """Human-GEM writes half a molecule of O2. A demand below 1 would raise availability across a step and take the
    bottleneck out of [0, 1], which `set_bottleneck_edge_demand` refuses, so the fraction is clamped and reported -
    clamping being a deviation from the stoichiometry rather than a reading of it."""
    encoder, edges = small_encoder()
    counts = encoder.set_bottleneck_edge_demand_from_edges(edges["edge_source"], edges["edge_target"],
                                                            edges["edge_relation"], torch.tensor([0.5, 0.25, 1.0]))
    assert float(encoder.bottleneck_edge_demand.min()) >= 1.0
    assert counts["entries_clamped_up_from_a_fraction"] == 2
    assert counts["entries_above_one"] == 0
