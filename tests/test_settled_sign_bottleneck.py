"""The limiting-step bottleneck over routes of the settled sign (decisions 4.12, 4.12b and 8.3; option (a), the owner,
14 October 2026: "Unless it's a large effect, I'd stick with option a."), built behind
LinearResponseEncoder(bottleneck_route_sign="settled_sign"). The default, "unsigned", is the bottleneck amendment item 20
registers, and stays the default until the owner rules the amendment that would change it.

The design 4.12b settled: two channels per class, a positive-route and a negative-route bottleneck, an edge of sign -1
swapping which channel feeds which; each seed entering the channel of its own sign; and the ceiling at a node read from
the channel of the node's settled sign. Three attempts on 14 October 2026 were reverted without being committed (commit
49632ebd records them): two sign-bookkeeping errors, the first of which chose the channel on the settled sign alone, as
if every seed entered the positive-route channel, and so zeroed every node downstream of a knockout in an
all-activating region; and a third in which a knockout still zeroed. Each has a test here, beside a knockout, a
sign-flipped path, a path with two negative edges and the unchanged behaviour when every edge is positive."""
import numpy as np
import pytest
import torch

from mechanistic_pathway_learning.models.edge_gates import EdgeGates, HardConcreteEdgeGates
from mechanistic_pathway_learning.models.linear_response_encoder import BOTTLENECK_ROUTE_SIGNS, LinearResponseEncoder

ACTIVATES, INHIBITS, DRIVES, BINDS, TARGETS = "activates", "inhibits", "drives", "binds", "targets"
RELATIONS = [ACTIVATES, INHIBITS, DRIVES, BINDS, TARGETS]
# 0 -> 1 -> 3 and 0 -> 2 -> 3, then 3 -> 4, every edge activating
DIAMOND = [(0, 1, ACTIVATES, 1.0), (1, 3, ACTIVATES, 1.0), (0, 2, ACTIVATES, 1.0), (2, 3, ACTIVATES, 1.0), (3, 4, ACTIVATES, 1.0)]
# the same diamond with the route through node 2 inhibitory at its second step, and its first step on a relation of its
# own, so the gains of the two routes can be set apart
SIGN_FLIPPED_DIAMOND = [(0, 1, ACTIVATES, 1.0), (1, 3, ACTIVATES, 1.0), (0, 2, DRIVES, 1.0), (2, 3, INHIBITS, -1.0), (3, 4, DRIVES, 1.0)]
# gene 0 catalyses reaction 1 (substrate 2 -> product 3); product 3 is the substrate of reaction 4, which makes 5
METABOLIC_RELATIONS = ["substrate_of", "product_of", "catalyzed_by", BINDS]
METABOLIC = [(0, 1, "catalyzed_by", 1.0), (2, 1, "substrate_of", 1.0), (1, 3, "product_of", 1.0), (3, 4, "substrate_of", 1.0),
             (4, 5, "product_of", 1.0), (6, 0, BINDS, 1.0)]


def build(edges, num_nodes, weights, route_sign="settled_sign", relations=RELATIONS, gain_logits=None, **options):
    """An encoder over the edges (source, target, relation, sign); route_sign None leaves the argument at its default."""
    torch.manual_seed(0)
    if route_sign is not None:
        options["bottleneck_route_sign"] = route_sign
    encoder = LinearResponseEncoder(
        num_nodes, relations,
        edge_source=torch.tensor([edge[0] for edge in edges]), edge_target=torch.tensor([edge[1] for edge in edges]),
        edge_relation=torch.tensor([relations.index(edge[2]) for edge in edges]),
        edge_sign=torch.tensor([float(edge[3]) for edge in edges]),
        node_features=torch.eye(num_nodes), node_state_dim=4, cell_class_weights=weights, **options)
    if gain_logits:
        with torch.no_grad():
            for name, logit in gain_logits.items():
                encoder.gain_logit[encoder.relation_names.index(name)] = logit
    return encoder


def seeds(*pairs):
    """One perturbation of (node, signed magnitude) seeds."""
    index = torch.tensor([[node for node, _ in pairs]])
    sign_and_magnitude = torch.tensor([[[1.0 if value >= 0 else -1.0, abs(value)] for _, value in pairs]])
    return index, sign_and_magnitude


def respond(encoder, perturbation, num_steps=None):
    with torch.no_grad():
        return encoder.response(*perturbation, num_steps=num_steps)[0]  # [N, C]


def tables(encoder, perturbation, rounds=None):
    with torch.no_grad():
        return encoder.signed_route_bottleneck(*perturbation, rounds=rounds)[:, :, 0]  # [2, N, C]: positive, negative


def test_the_registered_unsigned_bottleneck_is_the_default_and_an_unknown_rule_is_refused():
    assert BOTTLENECK_ROUTE_SIGNS == ("unsigned", "settled_sign")
    assert build(DIAMOND, 5, torch.ones(5, 1), route_sign=None).bottleneck_route_sign == "unsigned"
    with pytest.raises(ValueError):
        build(DIAMOND, 5, torch.ones(5, 1), route_sign="settled")


@pytest.mark.parametrize("sign", [1.0, -1.0])
def test_with_every_edge_positive_the_settled_sign_rule_is_the_registered_rule(sign):
    """Every route of an activation is positive and every route of a knockout negative, so the channel the settled sign
    selects is the one holding every route, and its bottleneck is the unsigned one, bit for bit."""
    weights = torch.rand(5, 2, generator=torch.Generator().manual_seed(1))
    signed = build(DIAMOND, 5, weights)
    unsigned = build(DIAMOND, 5, weights, route_sign="unsigned")
    assert torch.equal(respond(signed, seeds((0, sign))), respond(unsigned, seeds((0, sign))))
    positive, negative = tables(signed, seeds((0, sign)))
    with torch.no_grad():
        registered = unsigned.class_bottleneck(torch.tensor([[0]]))[:, 0, :]
    assert torch.equal(positive if sign > 0 else negative, registered)
    assert torch.count_nonzero(negative if sign > 0 else positive) == 0


def test_a_knockout_in_an_all_activating_region_is_not_zeroed_downstream():
    """The first failure of 14 October 2026: with the channel chosen on the settled sign alone, a knockout found no
    negative route in an all-activating region and its response went to zero at every node past the seed (on that
    day's diamond fixture, from (-0.104, -0.077, -0.077, -0.057, -0.042) to (-0.104, 0, 0, 0, 0)). The knockout's seed
    enters the negative-route channel, so its own routes set its ceiling."""
    weights = torch.tensor([[1.0], [0.1], [0.4], [1.0], [0.5]])
    knockout = respond(build(DIAMOND, 5, weights), seeds((0, -1.0)))[:, 0]
    unweighted = respond(build(DIAMOND, 5, torch.ones(5, 1)), seeds((0, -1.0)))[:, 0]
    assert bool((knockout < 0).all())
    assert torch.allclose(knockout, unweighted * torch.tensor([1.0, 0.1, 0.4, 0.4, 0.4]))
    positive, negative = tables(build(DIAMOND, 5, weights), seeds((0, -1.0)))
    assert torch.count_nonzero(positive) == 0
    assert torch.allclose(negative[:, 0], torch.tensor([1.0, 0.1, 0.4, 0.4, 0.4]))


def test_a_knockout_read_after_an_activation_of_the_same_seed_takes_its_own_cached_tables():
    """A knockout still zeroed, the third failure's symptom, has a second route in through the cache: keyed on the seeds
    alone, as the unsigned cache is, a knockout read after an activation of the same gene would take the activation's
    tables, whose negative-route channel is empty. The key carries each seed's sign."""
    weights = torch.tensor([[1.0], [0.1], [0.4], [1.0], [0.5]])
    encoder = build(DIAMOND, 5, weights)
    activation = respond(encoder, seeds((0, 1.0)))[:, 0]
    knockout = respond(encoder, seeds((0, -1.0)))[:, 0]
    assert len(encoder.signed_route_bottleneck_cache) == 2
    assert torch.allclose(knockout, -activation) and bool((knockout < 0).all())
    again = respond(encoder, seeds((0, -1.0)))[:, 0]
    assert torch.equal(again, knockout) and len(encoder.signed_route_bottleneck_cache) == 2


def test_a_knockout_through_a_derived_negative_edge_raises_the_substrate_under_the_registered_configuration():
    """A knockout of the enzyme lowers the reaction, and the reaction's depletes_substrate edge (sign -1, derived by the
    encoder) raises its substrate: the route into the substrate is positive although the seed is negative. Run under
    the registered forward_cone normalisation, extracellular pool and reversible reactions, so a sign the derived
    relations carry is not lost on the way."""
    weights = torch.tensor([[1.0, 1.0], [0.6, 0.0], [0.7, 1.0], [0.8, 1.0], [0.9, 1.0], [0.5, 1.0], [1.0, 1.0]])
    pool = torch.tensor([False, False, False, True, False, False, False])
    options = dict(relations=METABOLIC_RELATIONS, normalisation="forward_cone", extracellular_pool_nodes=pool,
                   reversible_reactions=torch.tensor([False, True, False, False, True, False, False]))
    signed = respond(build(METABOLIC, 7, weights, **options), seeds((0, -1.0)))
    unweighted = respond(build(METABOLIC, 7, torch.ones(7, 2), **options), seeds((0, -1.0)))
    assert signed[2, 0] > 0 and signed[1, 0] < 0 and signed[3, 0] < 0  # the substrate rises, the reaction and product fall
    # class 0: the substrate's only route is 0 -> 1 -> 2, its bottleneck min(1, 0.6, 0.7)
    assert signed[2, 0] == pytest.approx(float(unweighted[2, 0]) * 0.6)
    # class 1 cannot run reaction 1 and so has no route to the substrate, but reaches the pooled product through class 0
    assert signed[2, 1] == 0 and signed[3, 1] != 0 and signed[4, 1] != 0


@pytest.mark.parametrize("activating_logit, inhibiting_logit, expected_sign, expected_ceiling", [
    (3.0, -6.0, 1.0, 0.1),   # the response travels the thin activating route
    (-6.0, 3.0, -1.0, 0.9),  # the response travels the wide inhibitory route
])
def test_a_sign_flipped_route_sets_the_ceiling_only_where_the_response_has_its_sign(activating_logit, inhibiting_logit, expected_sign,
                                                                                    expected_ceiling):
    """Decision 4.12's objection: under the unsigned rule the ceiling at node 3 comes from the well-expressed inhibitory
    route through node 2 (0.9) even where the response travels the thin activating one through node 1 (0.1). Under the
    settled-sign rule node 3 takes the bottleneck of the routes of its own sign, and node 4 inherits it."""
    weights = torch.tensor([[1.0], [0.1], [0.9], [1.0], [1.0]])
    gains = {ACTIVATES: activating_logit, INHIBITS: inhibiting_logit, DRIVES: 3.0}
    signed = respond(build(SIGN_FLIPPED_DIAMOND, 5, weights, gain_logits=gains), seeds((0, 1.0)))[:, 0]
    unsigned = respond(build(SIGN_FLIPPED_DIAMOND, 5, weights, route_sign="unsigned", gain_logits=gains), seeds((0, 1.0)))[:, 0]
    unweighted = respond(build(SIGN_FLIPPED_DIAMOND, 5, torch.ones(5, 1), gain_logits=gains), seeds((0, 1.0)))[:, 0]
    assert torch.sign(unweighted[3]) == expected_sign and torch.sign(unweighted[4]) == expected_sign
    assert signed[3] == pytest.approx(float(unweighted[3]) * expected_ceiling)
    assert signed[4] == pytest.approx(float(unweighted[4]) * expected_ceiling)
    assert unsigned[3] == pytest.approx(float(unweighted[3]) * 0.9)  # the registered rule credits the wide route either way
    positive, negative = tables(build(SIGN_FLIPPED_DIAMOND, 5, weights, gain_logits=gains), seeds((0, 1.0)))
    assert torch.allclose(positive[:, 0], torch.tensor([1.0, 0.1, 0.9, 0.1, 0.1]))
    assert torch.allclose(negative[:, 0], torch.tensor([0.0, 0.0, 0.0, 0.9, 0.9]))


def test_a_knockout_on_the_sign_flipped_route_swaps_the_channels():
    weights = torch.tensor([[1.0], [0.1], [0.9], [1.0], [1.0]])
    activation = tables(build(SIGN_FLIPPED_DIAMOND, 5, weights), seeds((0, 1.0)))
    knockout = tables(build(SIGN_FLIPPED_DIAMOND, 5, weights), seeds((0, -1.0)))
    assert torch.equal(activation[0], knockout[1]) and torch.equal(activation[1], knockout[0])


@pytest.mark.parametrize("sign", [1.0, -1.0])
def test_two_negative_edges_make_a_positive_route(sign):
    """0 -| 1 -| 2 -> 3: an activation lowers node 1 and raises nodes 2 and 3, so the route into node 2 enters the
    negative-route channel at node 1 and swaps back at node 2. A knockout mirrors it."""
    chain = [(0, 1, INHIBITS, -1.0), (1, 2, INHIBITS, -1.0), (2, 3, ACTIVATES, 1.0)]
    weights = torch.tensor([[1.0], [0.5], [0.3], [0.8]])
    signed = respond(build(chain, 4, weights), seeds((0, sign)))[:, 0]
    unweighted = respond(build(chain, 4, torch.ones(4, 1)), seeds((0, sign)))[:, 0]
    assert torch.equal(torch.sign(unweighted), sign * torch.tensor([1.0, -1.0, 1.0, 1.0]))
    assert torch.allclose(signed, unweighted * torch.tensor([1.0, 0.5, 0.3, 0.3]))
    positive, negative = tables(build(chain, 4, weights), seeds((0, sign)))
    same_sign, opposite_sign = (positive, negative) if sign > 0 else (negative, positive)
    assert torch.allclose(same_sign[:, 0], torch.tensor([1.0, 0.0, 0.3, 0.3]))
    assert torch.allclose(opposite_sign[:, 0], torch.tensor([0.0, 0.5, 0.0, 0.0]))


# an agonised seed 0 and an antagonised seed 5 in two regions that meet at node 8
MIXED = [(0, 1, ACTIVATES, 1.0), (1, 2, ACTIVATES, 1.0), (5, 6, ACTIVATES, 1.0), (6, 7, ACTIVATES, 1.0), (2, 8, ACTIVATES, 1.0),
         (7, 8, ACTIVATES, 1.0)]
MIXED_WEIGHTS = torch.tensor([[1.0], [0.2], [1.0], [1.0], [1.0], [1.0], [0.9], [1.0], [1.0]])


def test_a_mixed_sign_perturbation_seeds_each_seed_into_the_channel_of_its_own_sign():
    """The second finding of 14 October 2026: a perturbation that agonises one target and antagonises another has no
    single sign to measure a route against. Seeded per seed it needs none. Each region takes its own seed's ceiling, and
    node 8, where the two meet, takes the ceiling of the seed whose sign it settles at."""
    agonist_dominant = seeds((0, 3.0), (5, -1.0))
    signed = respond(build(MIXED, 9, MIXED_WEIGHTS), agonist_dominant)[:, 0]
    unweighted = respond(build(MIXED, 9, torch.ones(9, 1)), agonist_dominant)[:, 0]
    assert bool((unweighted[[0, 1, 2, 8]] > 0).all()) and bool((unweighted[[5, 6, 7]] < 0).all())
    expected = torch.tensor([1.0, 0.2, 0.2, 0.0, 0.0, 1.0, 0.9, 0.9, 0.2])  # nodes 3 and 4 are unconnected
    assert torch.allclose(signed, unweighted * expected)
    antagonist_dominant = seeds((0, 1.0), (5, -3.0))
    signed = respond(build(MIXED, 9, MIXED_WEIGHTS), antagonist_dominant)[:, 0]
    unweighted = respond(build(MIXED, 9, torch.ones(9, 1)), antagonist_dominant)[:, 0]
    assert unweighted[8] < 0 and signed[8] == pytest.approx(float(unweighted[8]) * 0.9)


def test_the_ceiling_stays_odd_positively_homogeneous_and_zero_without_input_but_is_piecewise_linear():
    """What the rule keeps: the ceiling does not depend on the input's size, so the response stays positively
    homogeneous of degree one and zero without input; and flipping every seed swaps the two channels and the settled
    sign together, so the response stays odd. What it gives up, and the registered rule kept: for a fixed set of seeds
    the unsigned ceiling is fixed, so the response is linear in the seeds' magnitudes; under the settled-sign rule the
    ceiling at node 8 follows which seed dominates there, so the response is linear only piecewise."""
    encoder = build(MIXED, 9, MIXED_WEIGHTS)
    mixed = seeds((0, 3.0), (5, -1.0))
    doubled = seeds((0, 6.0), (5, -2.0))
    flipped = seeds((0, -3.0), (5, 1.0))
    assert torch.allclose(respond(encoder, doubled), 2.0 * respond(encoder, mixed), atol=1e-6)
    assert torch.allclose(respond(encoder, flipped), -respond(encoder, mixed))
    assert torch.count_nonzero(respond(encoder, (torch.tensor([[-1]]), torch.tensor([[[1.0, 1.0]]])))) == 0
    first, second, total = seeds((0, 3.0), (5, -1.0)), seeds((0, 1.0), (5, -3.0)), seeds((0, 4.0), (5, -4.0))
    unsigned = build(MIXED, 9, MIXED_WEIGHTS, route_sign="unsigned")
    assert torch.allclose(respond(unsigned, first) + respond(unsigned, second), respond(unsigned, total), atol=1e-6)
    assert not torch.allclose(respond(encoder, first) + respond(encoder, second), respond(encoder, total), atol=1e-6)


CONFIGURATIONS = {
    "metabolic, total_in_degree": dict(relations=METABOLIC_RELATIONS),
    "metabolic, forward_cone, reversible, pool": dict(
        relations=METABOLIC_RELATIONS, normalisation="forward_cone",
        reversible_reactions=torch.tensor([False, True, False, False, True, False, False]),
        extracellular_pool_nodes=torch.tensor([False, False, False, True, False, False, False])),
    "metabolic, softmax mixture": dict(relations=METABOLIC_RELATIONS, cross_relation_aggregator="softmax_mixture"),
    "metabolic, signed input weights": dict(relations=METABOLIC_RELATIONS, input_weights="signed"),
    "metabolic, binds gains of both signs within a class": dict(relations=METABOLIC_RELATIONS, channels_per_cell_class=3),
    "metabolic, binds gains of both signs within a class, pool": dict(
        relations=METABOLIC_RELATIONS, channels_per_cell_class=3,
        extracellular_pool_nodes=torch.tensor([False, False, False, True, False, False, False])),
    "metabolic, every sign permuted": dict(relations=METABOLIC_RELATIONS, edge_signs="permuted"),
}


@pytest.mark.parametrize("configuration", list(CONFIGURATIONS))
@pytest.mark.parametrize("perturbation", [((0, 1.0),), ((0, -1.0),), ((6, 1.0), (2, -2.0)), ((6, -1.0), (4, 0.5), (2, 1.5))])
def test_with_every_weight_one_no_sign_bookkeeping_error_can_zero_a_response(configuration, perturbation):
    """The guard against all three failures at once. Wherever the response is nonzero some route of its sign reached
    the node, since every statistic the encoder combines messages with takes the sign of a message it was given; with
    every class weight 1 that route's bottleneck is 1, so the settled-sign rule must leave the response exactly as the
    unsigned rule does. A seed put in the wrong channel, an edge sign not swapped, or an input weight's or a learned
    gain's sign left out, each zeroes some node here. Each encoder here is fresh, so a stale cached table cannot occur;
    the cache has tests of its own below, and edge gates have test_under_edge_gates_a_slot_of_both_signs_takes_the_sign_
    of_its_more_open_edge, the same guard on a gated fixture."""
    options = dict(CONFIGURATIONS[configuration])
    classes = 2
    weights = torch.ones(7, classes)
    signed_encoder = build(METABOLIC, 7, weights, **options)
    unsigned_encoder = build(METABOLIC, 7, weights, route_sign="unsigned", **options)
    if "binds gains of both signs" in configuration:
        with torch.no_grad():  # the channels of each class disagree about the binding edge's sign
            for encoder in (signed_encoder, unsigned_encoder):
                encoder.gain_logit[encoder.relation_names.index(BINDS)] = torch.tensor([1.0, -1.0, 2.0, -2.0, 0.5, 1.5])
        assert signed_encoder.signed_route_bottleneck_unit() == "channel"
    if options.get("input_weights") == "signed":
        with torch.no_grad():  # one class carries the perturbation with its sign flipped
            for encoder in (signed_encoder, unsigned_encoder):
                encoder.input_weight.copy_(torch.tensor([-0.7, 0.4]))
    perturbation = seeds(*perturbation)
    signed, unsigned = respond(signed_encoder, perturbation), respond(unsigned_encoder, perturbation)
    assert torch.count_nonzero(unsigned) > 0
    assert torch.equal(signed, unsigned)


def test_the_pass_is_per_class_unless_the_channels_of_a_class_disagree_about_a_sign():
    assert build(METABOLIC, 7, torch.ones(7, 2), relations=METABOLIC_RELATIONS).signed_route_bottleneck_unit() == "class"
    tripled = build(METABOLIC, 7, torch.ones(7, 2), relations=METABOLIC_RELATIONS, channels_per_cell_class=3)
    with torch.no_grad():
        tripled.gain_logit[tripled.relation_names.index(BINDS)] = 1.0
    assert tripled.signed_route_bottleneck_unit() == "class"  # every channel reads the binding edge as activating
    with torch.no_grad():
        tripled.gain_logit[tripled.relation_names.index(BINDS), 1] = -1.0
    assert tripled.signed_route_bottleneck_unit() == "channel"


def test_a_learned_sign_that_flips_empties_the_cache_and_the_ceiling_follows_it():
    """A binding edge carries no sign of its own; its learned gain carries it, and can change sign while the model
    trains. The tables read that sign, so a cache kept across the flip would hold the old one: the response at the
    bound node would change sign and find its channel empty."""
    chain = [(0, 1, BINDS, 1.0), (1, 2, ACTIVATES, 1.0)]
    weights = torch.tensor([[1.0], [0.4], [0.7]])
    encoder = build(chain, 3, weights, gain_logits={BINDS: 2.0})
    reference = build(chain, 3, torch.ones(3, 1), gain_logits={BINDS: 2.0})
    before = respond(encoder, seeds((0, 1.0)))[:, 0]
    assert before[1] > 0 and before[1] == pytest.approx(float(respond(reference, seeds((0, 1.0)))[1, 0]) * 0.4)
    with torch.no_grad():
        for model in (encoder, reference):
            model.gain_logit[model.relation_names.index(BINDS)] = -2.0
    after = respond(encoder, seeds((0, 1.0)))[:, 0]
    assert after[1] < 0 and after[1] == pytest.approx(float(respond(reference, seeds((0, 1.0)))[1, 0]) * 0.4)
    assert after[2] < 0 and after[2] == pytest.approx(float(respond(reference, seeds((0, 1.0)))[2, 0]) * 0.4)


def test_an_antagonist_mechanism_edge_carries_its_sign_into_the_tables():
    """A drug's mechanism edges leave the adjacency and are added on their own; the tables walk them with their sign,
    so an antagonist's target and everything past it sit in the negative-route channel of an agonised drug node."""
    edges = [(0, 1, TARGETS, -1.0), (1, 2, ACTIVATES, 1.0), (2, 3, ACTIVATES, 1.0)]
    weights = torch.tensor([[1.0], [0.6], [0.3], [1.0]])
    options = dict(entry_node_mask=torch.tensor([True, False, False, False]), entry_relation_names=(TARGETS,))
    signed = respond(build(edges, 4, weights, **options), seeds((0, 1.0)))[:, 0]
    unweighted = respond(build(edges, 4, torch.ones(4, 1), **options), seeds((0, 1.0)))[:, 0]
    assert bool((unweighted[1:] < 0).all())
    assert torch.allclose(signed, unweighted * torch.tensor([1.0, 0.6, 0.3, 0.3]))


def test_the_signed_tables_settle_through_a_negative_cycle_and_count_no_route_past_the_rounds_given():
    """A widest route of one sign is a simple path in the graph of (node, sign) pairs, not in the graph itself: node 3's
    negative route goes round the loop 1 -> 2 -| 1 first. So the recurrence runs over twice the nodes, and a transient
    reading after k rounds counts no route longer than k edges."""
    looped = [(0, 1, ACTIVATES, 1.0), (1, 2, ACTIVATES, 1.0), (2, 1, INHIBITS, -1.0), (1, 3, ACTIVATES, 1.0)]
    weights = torch.tensor([[1.0], [0.8], [0.5], [0.9]])
    encoder = build(looped, 4, weights)
    positive, negative = tables(encoder, seeds((0, 1.0)))
    assert positive[3, 0] == pytest.approx(0.8) and negative[3, 0] == pytest.approx(0.5)
    assert torch.equal(torch.stack([positive, negative]), tables(encoder, seeds((0, 1.0)), rounds=50))
    after_three = tables(encoder, seeds((0, 1.0)), rounds=3)  # 0 -> 1 -> 2 -| 1 is three edges, so 3 is not yet reached
    after_four = tables(encoder, seeds((0, 1.0)), rounds=4)
    assert after_three[1, 3, 0] == 0 and after_three[1, 1, 0] == pytest.approx(0.5)
    assert after_four[1, 3, 0] == pytest.approx(0.5)


def test_the_steady_state_counts_a_route_of_up_to_twice_the_nodes_in_edges():
    """On the ring 0 -> 1 -> 2 -> 3 -| 0, node 3's negative route goes round the ring once before it arrives: seven
    edges on four nodes. A steady state taken over num_graph_nodes rounds, the unsigned pass's bound, would miss it."""
    ring = [(0, 1, ACTIVATES, 1.0), (1, 2, ACTIVATES, 1.0), (2, 3, ACTIVATES, 1.0), (3, 0, INHIBITS, -1.0)]
    weights = torch.tensor([[0.9], [0.8], [0.7], [0.6]])
    encoder = build(ring, 4, weights)
    settled = tables(encoder, seeds((0, 1.0)))
    assert torch.equal(settled, tables(encoder, seeds((0, 1.0)), rounds=50))
    assert torch.allclose(settled[1, :, 0], torch.tensor([0.6, 0.6, 0.6, 0.6]))
    assert tables(encoder, seeds((0, 1.0)), rounds=6)[1, 3, 0] == 0 and tables(encoder, seeds((0, 1.0)), rounds=7)[1, 3, 0] == pytest.approx(0.6)


def test_the_signed_tables_do_not_depend_on_the_batch_or_on_how_the_gather_is_chunked():
    weights = torch.rand(9, 3, generator=torch.Generator().manual_seed(2))
    encoder = build(MIXED, 9, weights)
    index = torch.tensor([[0, 5], [5, -1], [0, -1]])
    sign_and_magnitude = torch.tensor([[[1.0, 3.0], [-1.0, 1.0]], [[1.0, 1.0], [1.0, 1.0]], [[-1.0, 2.0], [1.0, 1.0]]])
    with torch.no_grad():
        one_column = encoder.signed_route_bottleneck(index, sign_and_magnitude, chunk=1)
        all_columns = encoder.signed_route_bottleneck(index, sign_and_magnitude, chunk=1024)
        cached = encoder.cached_signed_route_bottleneck(index, sign_and_magnitude)
        encoder.clear_class_bottleneck_cache()
        alone = encoder.cached_signed_route_bottleneck(index[1:2, :1], sign_and_magnitude[1:2, :1])
    assert torch.equal(one_column, all_columns) and torch.equal(cached, all_columns)
    assert torch.equal(alone[:, :, 0], all_columns[:, :, 1])


def test_the_signed_cache_is_emptied_when_the_demands_change():
    weights = torch.tensor([[1.0], [0.1], [0.4], [1.0], [0.5]])
    encoder = build(DIAMOND, 5, weights)
    first = respond(encoder, seeds((0, 1.0)))
    assert len(encoder.signed_route_bottleneck_cache) == 1
    demand = torch.ones(encoder.bottleneck_edge_source.shape[0])
    demand[[index for index, pair in enumerate(zip(encoder.bottleneck_edge_source.tolist(), encoder.bottleneck_edge_target.tolist()))
            if pair == (2, 3)]] = 2.0
    encoder.set_bottleneck_edge_demand(demand)
    assert len(encoder.signed_route_bottleneck_cache) == 0
    halved = respond(encoder, seeds((0, 1.0)))
    assert abs(halved[4, 0]) < abs(first[4, 0])


def test_the_pool_shares_each_channel_of_the_signed_tables_across_the_pooled_classes():
    """Class 1 cannot run reaction 1, so it reaches product 3 only through the pool; a knockout's product falls, so the
    route that has to be shared is in the negative-route channel."""
    weights = torch.ones(7, 2)
    weights[1, 1] = 0.0
    pool = torch.tensor([False, False, False, True, False, False, False])
    encoder = build(METABOLIC, 7, weights, relations=METABOLIC_RELATIONS, extracellular_pool_nodes=pool)
    positive, negative = tables(encoder, seeds((0, -1.0)))
    assert negative[3, 0] == 1.0 and negative[3, 1] == 1.0 and negative[4, 1] == 1.0
    assert positive[2, 1] == 0.0  # the substrate rises only in a class that runs the reaction
    knockout = respond(encoder, seeds((0, -1.0)))
    assert knockout[3, 1] < 0 and knockout[4, 1] < 0 and torch.allclose(knockout[3, 0], knockout[3, 1])


# 0 -> 1, then 1 -> 2 twice on one relation with signs +1 and -1 (one adjacency slot holding two graph edges of opposite
# sign, as regulates_transcription_of does 166 times in data/releases/v0.4/graph_full, an old release), then 2 -> 3
MIXED_SLOT = [(0, 1, ACTIVATES, 1.0), (1, 2, DRIVES, 1.0), (1, 2, DRIVES, -1.0), (2, 3, ACTIVATES, 1.0)]


def mixed_slot_gates(kind, positive_prior=0.9, negative_prior=0.2):
    """Gates on the two edges of the mixed slot; the other two edges are ungated."""
    gated = np.array([False, True, True, False])
    prior = np.array([np.nan, positive_prior, negative_prior, np.nan])
    count = np.array([0.0, 1.0, 1.0, 0.0])
    if kind == "soft":
        return EdgeGates(gated, prior, count)
    gates = HardConcreteEdgeGates(gated, prior, count)
    gates.set_phase("binary")
    return gates


@pytest.mark.parametrize("kind", ["soft", "hard"])
def test_under_edge_gates_a_slot_of_both_signs_takes_the_sign_of_its_more_open_edge(kind):
    """The every-weight-1 guard on a gated fixture. The propagation reads the gated values, the per-slot sum of sign *
    weight * gate, so a slot holding a +1 and a -1 edge of equal weight carries the sign of the more open edge, while the
    ungated adjacency's sign there is 0. Read from the ungated sign, the pass found no route past the slot and zeroed
    nodes 2 and 3 (review of 7 December 2026)."""
    signed_encoder = build(MIXED_SLOT, 4, torch.ones(4, 1), edge_gates=mixed_slot_gates(kind)).eval()
    unsigned_encoder = build(MIXED_SLOT, 4, torch.ones(4, 1), route_sign="unsigned", edge_gates=mixed_slot_gates(kind)).eval()
    assert signed_encoder.bottleneck_mixed_sign_entries.numel() == 1
    signed, unsigned = respond(signed_encoder, seeds((0, 1.0))), respond(unsigned_encoder, seeds((0, 1.0)))
    assert bool((unsigned[2:] != 0).all())
    assert torch.equal(signed, unsigned)


def test_a_soft_gate_that_moves_the_more_open_side_of_a_mixed_slot_empties_the_cache():
    """Soft gates move every step, so the sign a mixed slot carries can change while the tables are cached; the cache
    version carries those slots' gated signs."""
    weights = torch.tensor([[1.0], [0.5], [0.7], [0.4]])
    encoder = build(MIXED_SLOT, 4, weights, edge_gates=mixed_slot_gates("soft")).eval()
    reference = build(MIXED_SLOT, 4, torch.ones(4, 1), edge_gates=mixed_slot_gates("soft")).eval()
    before = respond(encoder, seeds((0, 1.0)))[:, 0]
    assert before[2] > 0 and before[2] == pytest.approx(float(respond(reference, seeds((0, 1.0)))[2, 0]) * 0.5)
    with torch.no_grad():
        for model in (encoder, reference):  # the negative edge is now the more open one
            model.edge_gates.logit.copy_(torch.logit(torch.tensor([0.2, 0.9])))
    after = respond(encoder, seeds((0, 1.0)))[:, 0]
    expected = respond(reference, seeds((0, 1.0)))[:, 0]
    assert after[2] < 0 and after[3] < 0
    assert after[2] == pytest.approx(float(expected[2]) * 0.5) and after[3] == pytest.approx(float(expected[3]) * 0.4)


# two routes into node 4: 0 -> 1 -> 4, short and thin, and 0 -> 2 -> 3 -> 4, longer and wide
SHORT_THIN_LONG_WIDE = [(0, 1, ACTIVATES, 1.0), (1, 4, ACTIVATES, 1.0), (0, 2, ACTIVATES, 1.0), (2, 3, ACTIVATES, 1.0), (3, 4, ACTIVATES, 1.0)]
SHORT_THIN_LONG_WIDE_WEIGHTS = torch.tensor([[1.0], [0.1], [0.9], [0.9], [1.0]])


def test_a_transient_reading_takes_the_tables_over_the_rounds_it_ran():
    """After two rounds node 4 has heard only the short, thin route, so its ceiling is that route's 0.1; the steady
    tables would credit it the long route's 0.9."""
    encoder = build(SHORT_THIN_LONG_WIDE, 5, SHORT_THIN_LONG_WIDE_WEIGHTS)
    unweighted = build(SHORT_THIN_LONG_WIDE, 5, torch.ones(5, 1))
    for rounds in (2, 3):
        transient = respond(encoder, seeds((0, 1.0)), num_steps=rounds)
        state = respond(unweighted, seeds((0, 1.0)), num_steps=rounds)
        with torch.no_grad():
            ceiling = encoder.settled_sign_ceiling(state[:, None, :], encoder.signed_route_bottleneck(*seeds((0, 1.0)), rounds=rounds))[:, 0, :]
        assert torch.allclose(transient, state * ceiling)
    assert respond(encoder, seeds((0, 1.0)), num_steps=2)[4, 0] == pytest.approx(float(respond(unweighted, seeds((0, 1.0)), num_steps=2)[4, 0]) * 0.1)
    assert tables(encoder, seeds((0, 1.0)))[0, 4, 0] == pytest.approx(0.9)


def test_an_input_weight_that_changes_sign_empties_the_cache_and_the_ceiling_follows_it():
    """Under input_weights "signed" a channel's input weight is learned and can cross zero; the seeds then enter the
    other table, so a cache kept across the crossing would leave them in the wrong one."""
    weights = torch.tensor([[1.0], [0.1], [0.4], [1.0], [0.5]])
    encoder = build(DIAMOND, 5, weights, input_weights="signed")
    reference = build(DIAMOND, 5, torch.ones(5, 1), input_weights="signed")
    with torch.no_grad():
        for model in (encoder, reference):
            model.input_weight.fill_(0.6)
    before = respond(encoder, seeds((0, 1.0)))[:, 0]
    assert bool((before > 0).all())
    with torch.no_grad():
        for model in (encoder, reference):
            model.input_weight.fill_(-0.6)
    after = respond(encoder, seeds((0, 1.0)))[:, 0]
    assert bool((after < 0).all()) and torch.allclose(after, -before)
    assert torch.allclose(after, respond(reference, seeds((0, 1.0)))[:, 0] * torch.tensor([1.0, 0.1, 0.4, 0.4, 0.4]))


def test_a_hard_gate_that_closes_takes_its_routes_out_of_the_tables_and_out_of_the_cache():
    """Closing the edge 0 -> 2 leaves node 4 only the thin route: the tables, cached or not, read 0 past the closed
    edge and 0.1 at node 4."""
    gated = np.array([False, False, True, False, False])
    gates = HardConcreteEdgeGates(gated, np.array([np.nan, np.nan, 0.9, np.nan, np.nan]), np.array([0.0, 0.0, 1.0, 0.0, 0.0]))
    gates.set_phase("binary")
    encoder = build(SHORT_THIN_LONG_WIDE, 5, SHORT_THIN_LONG_WIDE_WEIGHTS, edge_gates=gates).eval()
    open_tables = encoder.cached_signed_route_bottleneck(*seeds((0, 1.0)))[:, :, 0, 0]
    assert open_tables[0, 4] == pytest.approx(0.9) and len(encoder.signed_route_bottleneck_cache) == 1
    with torch.no_grad():
        gates.log_alpha.fill_(-20.0)
    closed_cached = encoder.cached_signed_route_bottleneck(*seeds((0, 1.0)))[:, :, 0, 0]
    closed_fresh = tables(encoder, seeds((0, 1.0)))
    assert torch.equal(closed_cached, closed_fresh[:, :, 0])
    assert closed_fresh[0, 2, 0] == 0 and closed_fresh[0, 3, 0] == 0 and closed_fresh[0, 4, 0] == pytest.approx(0.1)


def test_an_entry_node_the_perturbation_does_not_seed_carries_no_route_in_the_signed_tables():
    """A drug node can have incoming edges (sequestration, clearance); when the perturbation does not seed it, it is
    absent, so no route passes through it, as in the unsigned pass."""
    edges = [(0, 1, ACTIVATES, 1.0), (1, 2, ACTIVATES, 1.0), (2, 3, TARGETS, 1.0)]
    weights = torch.tensor([[1.0], [0.6], [1.0], [0.8]])
    encoder = build(edges, 4, weights, entry_node_mask=torch.tensor([False, False, True, False]), entry_relation_names=(TARGETS,))
    positive, negative = tables(encoder, seeds((0, 1.0)))
    assert torch.allclose(positive[:, 0], torch.tensor([1.0, 0.6, 0.0, 0.0])) and torch.count_nonzero(negative) == 0
    with torch.no_grad():
        assert torch.equal(encoder.class_bottleneck(torch.tensor([[0]]))[:, 0, :], torch.maximum(positive, negative))


def test_a_node_named_in_two_slots_enters_the_table_of_its_net_input_through_the_cache():
    """(+3, -1) on one node is a net input of +2: the cache key and the seeding take the sign of the sum of sign times
    magnitude, not of the signs alone, which sum to 0 here."""
    weights = torch.tensor([[1.0], [0.1], [0.4], [1.0], [0.5]])
    encoder = build(DIAMOND, 5, weights)
    twice = respond(encoder, seeds((0, 3.0), (0, -1.0)))[:, 0]
    assert list(encoder.signed_route_bottleneck_cache) == [((0, 1),)]
    once = respond(build(DIAMOND, 5, weights), seeds((0, 2.0)))[:, 0]
    assert bool((twice > 0).all()) and torch.allclose(twice, once)


def test_two_equal_and_opposite_edges_on_one_slot_carry_no_route_in_either_table():
    """They cancel in the adjacency, so the slot sends nothing and has sign 0: no route of either sign passes it, where
    the unsigned pass, which asks only whether an entry exists, counts one."""
    edges = [(0, 1, ACTIVATES, 1.0), (0, 1, ACTIVATES, -1.0), (1, 2, ACTIVATES, 1.0)]
    encoder = build(edges, 3, torch.tensor([[1.0], [0.6], [0.8]]))
    positive, negative = tables(encoder, seeds((0, 1.0)))
    assert torch.allclose(positive[:, 0], torch.tensor([1.0, 0.0, 0.0])) and torch.count_nonzero(negative) == 0
    with torch.no_grad():
        assert encoder.class_bottleneck(torch.tensor([[0]]))[1, 0, 0] == pytest.approx(0.6)
    assert torch.count_nonzero(respond(encoder, seeds((0, 1.0)))[1:]) == 0
