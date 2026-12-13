"""The root-finder of decision 9.157 in the linear-response encoder (models/root_finder.py,
LinearResponseEncoder.solve_to_the_fixed_point): Anderson mixing per column forward, implicit differentiation backward.

It must land on the fixed point the iteration converges to, give the gradients autograd gives through the iteration
unrolled to convergence, start from rest, report a solve that does not settle and differentiate its last
state as though it were the fixed point, handle an empty batch and a zero input, let a node whose settled value is zero
finish through the absolute tolerance (within a column, and in a perturbation's sum of its seed columns under
forward_cone), hold every node and channel to its own allowance, give each perturbation the result it has alone,
whatever its batch, keep no per-round graph, and leave a set number of rounds (num_steps, or fixed_point_tolerance
None) exactly as it was; and solve in float64 whatever the parameters' format (the owner's ruling of 2 December 2026),
refusing a format coarser than the parameters'. The comparisons run in float64 so that a disagreement is the solver's
and not the number format's."""
from __future__ import annotations

import copy
import math

import numpy as np
import pytest
import torch
from torch import Tensor

from mechanistic_pathway_learning.models import linear_response_encoder
from mechanistic_pathway_learning.models.edge_gates import EdgeGates, HardConcreteEdgeGates
from mechanistic_pathway_learning.models.linear_response_encoder import CONE_NORMALISATIONS, DEFAULT_SOLVE_DTYPE, LinearResponseEncoder
from mechanistic_pathway_learning.models.root_finder import anderson_by_column, settle_ratio, settled_by_column_norm, settled_by_node

NUM_NODES = 40
RELATIONS = ["activates", "inhibits", "substrate_of", "product_of", "binds", "targets"]
ENTRY_NODES = (0, 1, 2)
# a batch of four perturbations: two seeds each, one padded slot, one zero magnitude, and seeds on the entry nodes
SEEDS = torch.tensor([[4, 7], [0, 20], [1, -1], [30, 2]])
INPUTS = torch.tensor([[[1.0, 1.0], [-1.0, 0.5]], [[1.0, 1.0], [1.0, 2.0]], [[-1.0, 1.0], [0.0, 0.0]], [[1.0, 0.3], [1.0, 1.0]]])
# the iteration unrolled to convergence, the oracle every root-finder result is compared with: a set number of
# rounds from h(0) = u, enough that the state no longer moves in float64 (checked against fewer rounds below)
REFERENCE_ROUNDS = 800
REFERENCE = dict(fixed_point_tolerance=None, num_propagation_steps=REFERENCE_ROUNDS)
# the root-finder at a tight absolute tolerance and high caps (atol 1e-15, below the ruled 1e-12), so the comparison reads the solver
TIGHT_ROOT_FINDER = dict(fixed_point_tolerance=1e-11, fixed_point_absolute_tolerance=1e-15, max_propagation_steps=500,
                         adjoint_tolerance=1e-12, adjoint_max_iterations=1000)


def random_edges(with_entry_edges: bool):
    generator = torch.Generator().manual_seed(11)
    source = torch.randint(0, NUM_NODES, (200,), generator=generator)
    target = torch.randint(0, NUM_NODES, (200,), generator=generator)
    relation = torch.randint(0, 5, (200,), generator=generator)
    sign = torch.where(relation == 1, -1.0, 1.0)
    keep = ~torch.isin(source, torch.tensor(ENTRY_NODES))  # only a drug's mechanism edges leave an entry node
    source, target, relation, sign = source[keep], target[keep], relation[keep], sign[keep]
    if with_entry_edges:  # each drug node's mechanism edges, of both signs
        source = torch.cat([source, torch.tensor([0, 0, 1, 2])])
        target = torch.cat([target, torch.tensor([10, 11, 12, 13])])
        relation = torch.cat([relation, torch.full((4,), RELATIONS.index("targets"))])
        sign = torch.cat([sign, torch.tensor([1.0, -1.0, 1.0, -1.0])])
    return source, target, relation, sign


def configuration_keywords(name: str) -> tuple[bool, dict]:
    """(with entry edges, encoder keywords) for each configuration the root-finder is checked on."""
    generator = torch.Generator().manual_seed(5)
    classes = torch.rand(NUM_NODES, 3, generator=generator)
    pool = torch.rand(NUM_NODES, generator=generator) < 0.2
    entry = torch.zeros(NUM_NODES, dtype=torch.bool)
    entry[list(ENTRY_NODES)] = True
    compartment = torch.full((NUM_NODES,), -1)
    compartment[5:15], compartment[15:25] = 0, 1
    store = torch.full((NUM_NODES,), -1)
    store[25:30] = 0
    return {
        "plain": (False, {}),
        "cross-relation mixture": (False, dict(cross_relation_aggregator="softmax_mixture", node_type_index=torch.arange(NUM_NODES) % 3)),
        "entry nodes and presence": (True, dict(entry_node_mask=entry, entry_relation_names=("targets",))),
        "product rule and extracellular pool": (False, dict(cell_class_weights=classes, extracellular_pool_nodes=pool, channels_per_cell_class=2,
                                                            class_weight_rule="product")),
        "limiting step, pool, pH and store": (False, dict(cell_class_weights=classes, extracellular_pool_nodes=pool, channels_per_cell_class=2,
                                                          ph_proton_node_index=torch.tensor([5, 15]), ph_compartment_of_node=compartment,
                                                          store_pool_node_index=torch.tensor([25]), store_of_node=store)),
        "forward_cone": (False, dict(normalisation="forward_cone")),
        "forward_cone_union with entry nodes": (True, dict(normalisation="forward_cone_union", entry_node_mask=entry, entry_relation_names=("targets",))),
        "soft edge gates": (False, dict(edge_gates="soft")),
    }[name]


CONFIGURATIONS = ("plain", "cross-relation mixture", "entry nodes and presence", "product rule and extracellular pool",
                  "limiting step, pool, pH and store", "forward_cone", "forward_cone_union with entry nodes", "soft edge gates")


def build(name: str, dtype=torch.float64, **settings) -> LinearResponseEncoder:
    """The configuration's encoder in dtype, with its gains pushed toward the contraction bound so that the iteration
    is slow, as on a real graph, and every other parameter moved off its starting value so that each one's gradient is
    exercised; one seed, so two calls with the same name build the same encoder."""
    with_entry_edges, keywords = configuration_keywords(name)
    edges = random_edges(with_entry_edges)
    if keywords.get("edge_gates") == "soft":
        generator = np.random.default_rng(3)
        keywords["edge_gates"] = EdgeGates(np.ones(len(edges[0]), dtype=bool), generator.uniform(0.3, 0.95, len(edges[0])), np.ones(len(edges[0])))
    torch.manual_seed(5)
    features = torch.randn(NUM_NODES, 4, generator=torch.Generator().manual_seed(3))
    encoder = LinearResponseEncoder(NUM_NODES, RELATIONS, *edges, features, 6, **keywords, **settings).to(dtype)
    with torch.no_grad():
        encoder.gain_logit.add_(2.0)
        for parameter_name, parameter in encoder.named_parameters():
            if parameter_name != "gain_logit":
                parameter.add_(0.1 * torch.randn(parameter.shape, generator=torch.Generator().manual_seed(7), dtype=parameter.dtype))
    if encoder.ph_proton_node_index is not None:  # move the pH and store weights off exactly 1, so they read the settled state
        with torch.no_grad():
            encoder.log_ph_sensitivity.fill_(1.0)
            encoder.log_store_sensitivity.fill_(0.5)
    return encoder


@pytest.mark.parametrize("name", CONFIGURATIONS)
def test_the_root_finder_reaches_the_fixed_point_of_the_iteration(name):
    """The map is the round itself, so its fixed point is the state the iteration converges to: the two
    agree to float64's precision, on every configuration, after everything that reads the settled state."""
    reference, solver = build(name, **REFERENCE), build(name, **TIGHT_ROOT_FINDER)
    with torch.no_grad():
        expected = reference.response(SEEDS, INPUTS.double())
        fewer = reference.response(SEEDS, INPUTS.double(), num_steps=REFERENCE_ROUNDS - 100)
        observed = solver.response(SEEDS, INPUTS.double())
    scale = float(expected.abs().max())
    assert float((fewer - expected).abs().max()) <= 1e-13 * scale, "the oracle has converged: 100 more rounds move nothing"
    assert solver.propagation_settled and solver.propagation_solve_record["plain_map_evaluations"] == 0, \
        "Anderson mixing settles every column itself"
    assert float((observed - expected).abs().max()) <= 1e-9 * scale
    # and it gets there in fewer map evaluations than the plain relaxation takes to the same tolerances
    plain = build(name, **{**TIGHT_ROOT_FINDER, "anderson_memory": 0})
    with torch.no_grad():
        plain.response(SEEDS, INPUTS.double())
    assert solver.propagation_steps_taken < plain.propagation_steps_taken


@pytest.mark.parametrize("name", CONFIGURATIONS)
def test_the_implicit_gradients_match_autograd_through_the_iteration_unrolled_to_convergence(name):
    """dL/dtheta for every trainable parameter the response reads, against autograd unrolled through the
    iteration run to convergence in float64."""
    reference, solver = build(name, **REFERENCE), build(name, **TIGHT_ROOT_FINDER)
    readout = torch.randn(len(SEEDS), NUM_NODES, reference.propagation_channels, generator=torch.Generator().manual_seed(2), dtype=torch.float64)

    def gradients(encoder):
        response = encoder.response(SEEDS, INPUTS.double())
        loss = (response * readout).sum() + response.pow(2).sum()
        parameters = [parameter for parameter in encoder.parameters() if parameter.requires_grad]
        return torch.autograd.grad(loss, parameters, allow_unused=True)

    expected, observed = gradients(reference), gradients(solver)
    assert solver.adjoint_solve_record and all(entry["settled"] for entry in solver.adjoint_solve_record)
    compared = 0
    for expected_gradient, observed_gradient in zip(expected, observed):
        assert (expected_gradient is None) == (observed_gradient is None)
        if expected_gradient is not None and float(expected_gradient.abs().max()) > 0:
            assert float((observed_gradient - expected_gradient).abs().max()) <= 1e-8 * float(expected_gradient.abs().max())
            compared += 1
    assert compared >= 2


def first_states_the_map_reads(encoder) -> list[Tensor]:
    """Wraps encoder.adjacency_product to keep the dense state each call multiplies, in call order."""
    states = []
    original = encoder.adjacency_product

    def recorded(layout, dense, gated_values):
        states.append(dense.detach().clone())
        return original(layout, dense, gated_values)

    encoder.adjacency_product = recorded
    return states


def capture_the_solve(monkeypatch) -> list[tuple]:
    """Wraps the encoder module's attach_implicit_gradient to keep, per root-finder call, the map and the state the
    forward solve returned (the iterate that passed its settle test, or the last one), so a test can read the map at
    that state."""
    captured = []
    original = linear_response_encoder.attach_implicit_gradient

    def capturing(fixed_point_map, fixed_point, *arguments, **keywords):
        captured.append((fixed_point_map, fixed_point.detach().clone()))
        return original(fixed_point_map, fixed_point, *arguments, **keywords)

    monkeypatch.setattr(linear_response_encoder, "attach_implicit_gradient", capturing)
    return captured


@pytest.mark.parametrize("name", ["plain", "forward_cone", "product rule and extracellular pool"])
def test_the_root_finder_starts_from_rest(name):
    """37f (7): "started from rest". The first state the map reads is the zero state, not the input the pre-root-finder
    iteration started from; and with both caps at one evaluation the solve returns rest, so the response is one round
    from rest, damping times the input, and not one round from the input."""
    encoder = build(name)
    states = first_states_the_map_reads(encoder)
    with torch.no_grad():
        encoder.response(SEEDS, INPUTS.double())
    assert len(states) > 1 and float(states[0].abs().max()) == 0.0
    assert all(float(state.abs().max()) > 0 for state in states[1:3]), "and moves off rest after it"

    capped = build(name, max_propagation_steps=1, max_relaxation_steps=1)
    with pytest.warns(RuntimeWarning, match="did not reach its fixed point"), torch.no_grad():
        one_from_rest = capped.response(SEEDS, INPUTS.double())
    with torch.no_grad():
        one_from_the_input = capped.response(SEEDS, INPUTS.double(), num_steps=1)
    if name == "plain":  # no node weight, pool or presence: one round from rest is damping * u
        sustained = capped.sustained_input(SEEDS, INPUTS.double())  # [B, N, C]
        assert torch.allclose(one_from_rest, capped.damping * sustained, rtol=0.0, atol=1e-15)
    assert not torch.allclose(one_from_rest, one_from_the_input)
    # no state is carried from one call to the next (9.157 (e)): a second call starts from rest again
    states.clear()
    with torch.no_grad():
        encoder.response(SEEDS, INPUTS.double())
    assert float(states[0].abs().max()) == 0.0


@pytest.mark.parametrize("name", ["plain", "forward_cone", "limiting step, pool, pH and store", "entry nodes and presence"])
def test_an_empty_batch_and_a_zero_input(name):
    """An empty batch returns an empty response without evaluating the map; a zero input, or a perturbation whose seeds
    are all padding, is already at its fixed point, rest, so it settles at the first evaluation with a zero response,
    and its gradient is zero and defined."""
    encoder = build(name)
    states = first_states_the_map_reads(encoder)
    empty = encoder(torch.zeros(0, 2, dtype=torch.long), torch.zeros(0, 2, 2, dtype=torch.float64))
    assert empty.shape[0] == 0 and empty.shape[1] == NUM_NODES and not states
    assert encoder.propagation_settled and encoder.propagation_steps_taken == 0

    zero = encoder.response(SEEDS, torch.zeros_like(INPUTS, dtype=torch.float64))
    assert float(zero.detach().abs().max()) == 0.0 and encoder.propagation_settled
    assert encoder.propagation_steps_taken == 1
    parameters = [parameter for parameter in encoder.parameters() if parameter.requires_grad]
    gradients = torch.autograd.grad(zero.sum(), parameters, allow_unused=True)
    assert all(gradient is None or float(gradient.abs().max()) == 0.0 for gradient in gradients)

    padding_only = encoder.response(torch.tensor([[-1, -1]]), torch.ones(1, 2, 2, dtype=torch.float64))
    assert float(padding_only.detach().abs().max()) == 0.0 and encoder.propagation_settled


def zero_node_encoder(dtype, **settings) -> LinearResponseEncoder:
    """Node 3 is reached by two routes, 0 -a-> 1 -c-> 3 (+) and 0 -b-> 7 -b-> 2 -c-> 3 (-), with the gain of a equal to
    the square of b's (0.36 and 0.6), so its settled value is exactly zero in exact arithmetic, and so are those of the
    chain 3 -> 4 -> 5 -> 6 after it; but the two routes arrive at different rounds, so the node moves on the way. The
    zero needs the gains in float64: float32 gains cannot hold gain_a = gain_b ** 2 exactly, and under them node 3's
    exact value is about 1.25e-8 (exact_zero_encoder is the fixture whose zero survives float32 parameters)."""
    relations = ["route_a", "route_b", "route_c"]
    edges = [(0, 1, 0, 1.0), (0, 7, 1, 1.0), (7, 2, 1, 1.0), (1, 3, 2, 1.0), (2, 3, 2, -1.0), (3, 4, 2, 1.0), (4, 5, 2, 1.0), (5, 6, 2, 1.0)]
    torch.manual_seed(0)
    encoder = LinearResponseEncoder(8, relations, torch.tensor([edge[0] for edge in edges]), torch.tensor([edge[1] for edge in edges]),
                                    torch.tensor([edge[2] for edge in edges]), torch.tensor([edge[3] for edge in edges]), torch.eye(8), 4,
                                    propagation_channels=2, **settings).to(dtype)
    with torch.no_grad():  # the gain is 0.9 * sigmoid(logit)
        for relation, gain in enumerate((0.36, 0.6, 0.8)):
            encoder.gain_logit[relation] = math.log((gain / 0.9) / (1.0 - gain / 0.9))
    return encoder


def test_a_node_whose_settled_value_is_zero_finishes_through_the_absolute_tolerance():
    """A purely relative test can fail to end at a node whose settled value is zero, since its value sits at the
    rounding noise and |F(h) - h| <= rtol * |h| asks the noise to fall below rtol of itself. The demonstration pins the
    pre-ruling damped round (damping 0.5) and a loose rtol (1e-3): the damped round converges slowly enough that node 3
    is still at its arithmetic noise at the cap, so with atol 0 neither Anderson mixing nor the plain fallback settles
    it and the call is reported. With the absolute part, at the registered default (undamped, rtol and atol 1e-12), it
    settles and the zero nodes are read at that tolerance's scale."""
    seed, injection = torch.tensor([[0]]), torch.tensor([[[1.0, 1.0]]], dtype=torch.float64)
    relative_only = zero_node_encoder(torch.float64, fixed_point_tolerance=1e-3, fixed_point_absolute_tolerance=0.0, damping=0.5)
    with pytest.warns(RuntimeWarning, match="did not reach its fixed point"), torch.no_grad():
        relative_only.response(seed, injection)
    assert relative_only.propagation_solve_record["columns_settled"] == 0
    assert relative_only.propagation_solve_record["largest_change_to_allowance_unsettled"] > 1.0

    with_absolute = zero_node_encoder(torch.float64)  # the registered default settle tolerance (rtol and atol 1e-12)
    with torch.no_grad():
        settled = with_absolute.response(seed, injection)[0]
    assert with_absolute.propagation_settled
    assert with_absolute.propagation_solve_record["columns_settled_by_anderson"] == 1
    assert float(settled[[3, 4, 5, 6]].abs().max()) < 1e-10, "the zero nodes stay below the reach threshold of 9.158 (3)"
    assert float(settled[[1, 2]].abs().min()) > 0.1, "the two routes themselves carry the response"


def exact_zero_encoder(dtype, **settings) -> LinearResponseEncoder:
    """Node 3 is reached by two routes with the same gains in the other order, 0 -a-> 1 -b-> 2 -c-> 3 (+) and
    0 -b-> 4 -a-> 5 -c-> 3 (-), so its settled value, and those of 6 and 7 after it, is exactly zero for whatever gains
    the parameters hold, float32 included. Only the arithmetic moves it off zero, since the two routes multiply the same
    factors in another order. zero_node_encoder's zero is of another kind: it needs gain_a = gain_b ** 2 exactly, which
    float32 gains cannot hold, so under float32 parameters its node 3 is not zero in the model at all."""
    relations = ["route_a", "route_b", "route_c"]
    edges = [(0, 1, 0, 1.0), (1, 2, 1, 1.0), (2, 3, 2, 1.0), (0, 4, 1, 1.0), (4, 5, 0, 1.0), (5, 3, 2, -1.0), (3, 6, 2, 1.0), (6, 7, 2, 1.0)]
    torch.manual_seed(0)
    encoder = LinearResponseEncoder(8, relations, torch.tensor([edge[0] for edge in edges]), torch.tensor([edge[1] for edge in edges]),
                                    torch.tensor([edge[2] for edge in edges]), torch.tensor([edge[3] for edge in edges]), torch.eye(8), 4,
                                    propagation_channels=2, **settings).to(dtype)
    with torch.no_grad():  # the gain is 0.9 * sigmoid(logit)
        for relation, gain in enumerate((0.37, 0.61, 0.8)):
            encoder.gain_logit[relation] = math.log((gain / 0.9) / (1.0 - gain / 0.9))
    return encoder


def test_in_the_default_float64_solve_a_node_that_is_exactly_zero_settles_below_the_reach_threshold():
    """The owner, 2 December 2026: "(b) float64 and keep 1e-10", over raising decision 9.158 (3)'s reach threshold to
    1e-7 for a float32 solve. With the parameters in float32, as the trainer runs them, the default solve runs in
    float64, and at the atol of 1e-12 the nodes of exact_zero_encoder that are exactly zero under those
    parameters settle below the reach threshold of 1e-10 in the response, which returns in float32. (Measured on 2
    December 2026: 0 in the float64 solve after 5 evaluations, against 1.19e-8 in a float32 solve after 110. The float64
    solve removes the rounding of the arithmetic, not that of the parameters: zero_node_encoder's node 3, zero only for
    gain_a = gain_b ** 2 exactly, reads about 1.25e-8 under float32 parameters in either format, which is the exact value
    of the model those parameters define; it is read below 1e-10 with float64 parameters, in the test above.)"""
    assert DEFAULT_SOLVE_DTYPE == torch.float64
    encoder = exact_zero_encoder(torch.float32)  # every setting at its default
    assert encoder.solve_dtype == torch.float64 and encoder.fixed_point_absolute_tolerance == 1e-12
    states = first_states_the_map_reads(encoder)
    with torch.no_grad():
        settled = encoder.response(torch.tensor([[0]]), torch.tensor([[[1.0, 1.0]]]))[0]
    assert all(state.dtype == torch.float64 for state in states), "every state the solve visits is in float64"
    assert settled.dtype == torch.float32, "the response is returned in the parameters' format"
    assert encoder.propagation_settled
    assert float(settled[[3, 6, 7]].abs().max()) < 1e-10, "the zero nodes stay below the reach threshold of 9.158 (3)"
    assert float(settled[[2, 5]].abs().min()) > 0.01, "the two routes themselves carry the response"


def cross_seed_zero_encoder(route_lengths: str, dtype, normalisation: str = "forward_cone", **settings) -> LinearResponseEncoder:
    """One perturbation of two seeds, S1 (node 0, sign +) and S2 (node 1, sign -), whose contributions cancel at X (node
    4) and so along the chain X -> Y (5) -> Z (6): X is zero in the perturbation's response but not in either seed's
    column under forward_cone, where each seed has a column and the response is their sum. "equal": S1 -a-> P (2) -b-> X
    and S2 -b-> Q (3) -a-> X, the same gains in another order, so X is exactly zero for whatever gains the parameters
    hold, float32 included (exact_zero_encoder's zero, across two columns). "unequal": S1 -a-> P -c-> X and
    S2 -b-> Q -b-> R (7) -c-> X with gain_a = gain_b ** 2 (0.36 and 0.6), so the two arrive at different rounds and X
    moves on the way; that zero needs the gains in float64, as zero_node_encoder's does. Each column's divisor at X
    counts the one edge from its own cone, so the two contributions meet with the same weight."""
    relations = ["route_a", "route_b", "route_c"]
    if route_lengths == "equal":
        edges = [(0, 2, 0), (2, 4, 1), (1, 3, 1), (3, 4, 0), (4, 5, 2), (5, 6, 2)]
        gains = (0.37, 0.61, 0.8)
    else:
        edges = [(0, 2, 0), (2, 4, 2), (1, 3, 1), (3, 7, 1), (7, 4, 2), (4, 5, 2), (5, 6, 2)]
        gains = (0.36, 0.6, 0.8)
    torch.manual_seed(0)
    encoder = LinearResponseEncoder(8, relations, torch.tensor([edge[0] for edge in edges]), torch.tensor([edge[1] for edge in edges]),
                                    torch.tensor([edge[2] for edge in edges]), torch.ones(len(edges)), torch.eye(8), 4,
                                    propagation_channels=2, normalisation=normalisation, **settings).to(dtype)
    with torch.no_grad():  # the gain is 0.9 * sigmoid(logit)
        for relation, gain in enumerate(gains):
            encoder.gain_logit[relation] = math.log((gain / 0.9) / (1.0 - gain / 0.9))
    return encoder


@pytest.mark.parametrize("route_lengths, dtype", [("equal", torch.float32), ("unequal", torch.float64)])
def test_a_node_zero_by_cancelling_seed_columns_settles_below_the_reach_threshold(route_lengths, dtype):
    """Paragraph (3) of the draft amendment: "A perturbation has settled when, at every node and channel". Under
    forward_cone a perturbation's response is the sum of its seed columns, and the settle test reads that sum, so a node
    that two seeds' contributions cancel at settles at atol, as a zero within one column does, and stays below the reach
    threshold of 9.158 (3) at the provisional defaults (the "equal" fixture in float32 parameters, as the trainer runs
    them). A test of each seed column on its own, as the build first made it, leaves the node at the columns' own error:
    1.1e-6 for "equal" and 2.7e-4 for "unequal" at commit b4280f4 (3 December 2026). The columns of the perturbation
    settle together, at one evaluation."""
    seeds, inputs = torch.tensor([[0, 1]]), torch.tensor([[[1.0, 1.0], [-1.0, 1.0]]], dtype=dtype)
    encoder = cross_seed_zero_encoder(route_lengths, dtype)  # every setting at its default
    with torch.no_grad():
        response = encoder.response(seeds, inputs)[0]
    record = encoder.propagation_solve_record
    assert encoder.propagation_settled and record["columns"] == 2 and record["columns_settled_by_anderson"] in (0, 2)
    assert float(response[[4, 5, 6]].abs().max()) < 1e-10, "the zero nodes stay below the reach threshold of 9.158 (3)"
    assert float(response[2].abs().min()) > 0.1, "the routes themselves carry the response"
    # where a perturbation has one column, the sum is that column, and the same zero settles as it did before the change
    for normalisation in ("forward_cone_union", "total_in_degree"):
        one_column = cross_seed_zero_encoder(route_lengths, dtype, normalisation=normalisation)
        with torch.no_grad():
            assert float(one_column.response(seeds, inputs)[0][[4, 5, 6]].abs().max()) < 1e-10


@pytest.mark.parametrize("name", CONFIGURATIONS)
def test_the_solve_runs_in_float64_whatever_the_parameters_format(name):
    """With float32 parameters the root-finder solves in float64, forward and backward, and returns the response and
    the gradients in float32: they agree with the whole encoder in float64 to float32's precision. solve_dtype None
    solves in the parameters' format, as every run before the ruling did, and a set number of rounds stays in it."""
    encoder = build(name, dtype=torch.float32, **TIGHT_ROOT_FINDER)
    in_float64 = copy.deepcopy(encoder).to(torch.float64)
    readout = torch.randn(len(SEEDS), NUM_NODES, encoder.propagation_channels, generator=torch.Generator().manual_seed(2), dtype=torch.float64)

    def response_and_gradients(model, dtype):
        states = first_states_the_map_reads(model)
        response = model.response(SEEDS, INPUTS.to(dtype))
        loss = (response * readout.to(dtype)).sum()
        parameters = [parameter for parameter in model.parameters() if parameter.requires_grad]
        return states, response, torch.autograd.grad(loss, parameters, allow_unused=True)

    states, response, gradients = response_and_gradients(encoder, torch.float32)
    _, expected, expected_gradients = response_and_gradients(in_float64, torch.float64)
    assert states and all(state.dtype == torch.float64 for state in states)
    assert response.dtype == torch.float32 and encoder.propagation_settled
    scale = float(expected.abs().max())
    assert float((response.double() - expected).abs().max()) <= 1e-5 * scale
    compared = 0
    for gradient, expected_gradient in zip(gradients, expected_gradients):
        assert (gradient is None) == (expected_gradient is None)
        if gradient is not None and float(expected_gradient.abs().max()) > 0:
            assert gradient.dtype == torch.float32
            assert float((gradient.double() - expected_gradient).abs().max()) <= 1e-4 * float(expected_gradient.abs().max())
            compared += 1
    assert compared >= 2

    in_parameters_format = build(name, dtype=torch.float32, solve_dtype=None)
    states = first_states_the_map_reads(in_parameters_format)
    with torch.no_grad():
        in_parameters_format.response(SEEDS, INPUTS)
        assert states and all(state.dtype == torch.float32 for state in states)
        states = first_states_the_map_reads(encoder)  # the default float64 solve's encoder, on a set number of rounds
        encoder.response(SEEDS, INPUTS, num_steps=3)
    assert len(states) == 3 and all(state.dtype == torch.float32 for state in states)


def test_the_solve_format_is_checked():
    with pytest.raises(ValueError, match="solve_dtype must be a floating-point torch dtype"):
        build("plain", solve_dtype=torch.int64)
    with pytest.raises(ValueError, match="solve_dtype must be a floating-point torch dtype"):
        build("plain", solve_dtype="float64")
    # a format coarser than the parameters' is refused, naming both: at construction (the parameters are created in
    # float32) and at the solve, after the parameters have been moved to a finer format
    with pytest.raises(ValueError, match=r"solve_dtype torch\.float16 is coarser than the parameters' format torch\.float32"):
        build("plain", dtype=torch.float32, solve_dtype=torch.float16)
    moved = build("plain", dtype=torch.float64, solve_dtype=torch.float32)
    with pytest.raises(ValueError, match=r"solve_dtype torch\.float32 is coarser than the parameters' format torch\.float64"):
        moved.response(SEEDS, INPUTS.double())
    with torch.no_grad():  # the parameters' own format is accepted, and a set number of rounds reads no solve_dtype
        assert build("plain", dtype=torch.float32, solve_dtype=torch.float32).response(SEEDS, INPUTS).dtype == torch.float32
        assert moved.response(SEEDS, INPUTS.double(), num_steps=2).dtype == torch.float64


def test_the_settle_tests_read_each_node_and_each_column():
    iterate = torch.tensor([[[1.0], [0.0]], [[0.0], [2.0]]])  # [nodes 2, columns 2, channels 1]
    value = torch.tensor([[[1.0005], [1e-13]], [[1e-13], [2.0]]])
    # column 0: node 0 within rtol, node 1 at zero within atol only; column 1: node 0 within atol, node 1 exact
    assert settled_by_node(iterate, value, 1e-3, 1e-12, column_dim=1).tolist() == [True, True]
    assert settled_by_node(iterate, value, 1e-3, 0.0, column_dim=1).tolist() == [False, False]
    assert settled_by_node(iterate, value, 1e-4, 1e-12, column_dim=1).tolist() == [False, True]
    # the ratio is at most 1 exactly where the test passes
    for relative, absolute in ((1e-3, 1e-12), (1e-3, 0.0), (1e-4, 1e-12)):
        ratio = settle_ratio(iterate, value, relative, absolute, column_dim=1)
        assert (ratio <= 1.0).tolist() == settled_by_node(iterate, value, relative, absolute, column_dim=1).tolist()
    assert settled_by_column_norm(iterate, value, 1e-3, column_dim=1).tolist() == [True, True]
    assert settled_by_column_norm(torch.zeros(2, 1), torch.zeros(2, 1), 1e-3, column_dim=1).tolist() == [True]
    # each channel against its own value: channel 0 is within rtol and channel 1, a hundredth of its size, is not, so
    # the column fails, where a test that pooled the node's channels (its largest change against its largest value)
    # would pass it
    two_channels, moved = torch.tensor([[[1.0, 0.01]]]), torch.tensor([[[1.0001, 0.01005]]])  # [nodes 1, columns 1, channels 2]
    assert settled_by_node(two_channels, moved, 1e-3, 1e-12, column_dim=1).tolist() == [False]
    assert settled_by_node(two_channels[..., :1], moved[..., :1], 1e-3, 1e-12, column_dim=1).tolist() == [True]
    assert float(settle_ratio(two_channels, moved, 1e-3, 1e-12, column_dim=1)[0]) > 1.0


def test_the_column_axis_may_count_from_the_end():
    """column_dim -1 is the last axis, as in torch, for every helper; an axis out of range raises."""
    iterate = torch.tensor([[1.0, 0.0], [0.0, 2.0]])  # [nodes 2, columns 2]
    value = torch.tensor([[1.0005, 1e-13], [1e-13, 2.0]])
    for relative in (1e-3, 1e-4):
        assert settled_by_node(iterate, value, relative, 1e-12, column_dim=-1).tolist() == \
            settled_by_node(iterate, value, relative, 1e-12, column_dim=1).tolist()
    assert settled_by_node(iterate, value, 1e-4, 1e-12, column_dim=-1).tolist() == [False, True]
    assert torch.equal(settle_ratio(iterate, value, 1e-4, 1e-12, column_dim=-1), settle_ratio(iterate, value, 1e-4, 1e-12, column_dim=1))
    assert settled_by_column_norm(iterate, value, 1e-3, column_dim=-1).tolist() == \
        settled_by_column_norm(iterate, value, 1e-3, column_dim=1).tolist()
    matrices = torch.tensor([[[0.5, 0.1], [0.0, 0.2]], [[0.1, 0.0], [0.3, 0.6]]], dtype=torch.float64)  # [columns, size, size]

    def linear_map(state):  # state [size, columns]
        return torch.einsum("bij,jb->ib", matrices, state) + 1.0

    def settle(column_dim):
        return lambda iterate, value: settled_by_node(iterate, value, 1e-10, 1e-14, column_dim=column_dim)

    from_the_end = anderson_by_column(linear_map, torch.zeros(2, 2, dtype=torch.float64), -1, 2, 1e-8, settle(-1), 100)
    counted = anderson_by_column(linear_map, torch.zeros(2, 2, dtype=torch.float64), 1, 2, 1e-8, settle(1), 100)
    assert torch.equal(from_the_end.state, counted.state) and from_the_end.map_evaluations == counted.map_evaluations
    with pytest.raises(IndexError, match="column_dim 2 is out of range"):
        settled_by_node(iterate, value, 1e-3, 1e-12, column_dim=2)


def channels_that_differ(name: str, **settings) -> LinearResponseEncoder:
    """The configuration's encoder with its channels made unlike: channel 0 fast (every relation's gain 0.2) and large,
    channels 1 to 3 slow (0.88, near the contraction bound) and a thousandth of its size (their input weight)."""
    encoder = build(name, **settings)
    with torch.no_grad():
        for channel, gain in enumerate((0.2, 0.88, 0.88, 0.88)):
            encoder.gain_logit[:, channel] = math.log((gain / encoder.maximum_gain) / (1.0 - gain / encoder.maximum_gain))
        encoder.log_input_weight.copy_(torch.log(torch.tensor([1.0, 1e-3, 1e-3, 1e-3], dtype=encoder.log_input_weight.dtype)))
    return encoder


@pytest.mark.parametrize("name", ["plain", "forward_cone"])
def test_each_node_and_channel_of_a_settled_perturbation_is_within_its_own_allowance(name, monkeypatch):
    """Paragraph (3): a perturbation has settled when, at every node and channel, |F(h) - h| <= rtol |h| + atol. The
    state the solve returns is read with the map, at the provisional defaults, on an encoder whose channels differ
    (channels_that_differ): every entry of every perturbation's state (under forward_cone the sum of its seed columns)
    is within its own allowance, the small slow channels included, which a test that pooled a node's channels lets
    stop at about fifty times their allowance (48 to 50 times on this fixture, 3 December 2026)."""
    captured = capture_the_solve(monkeypatch)
    encoder = channels_that_differ(name)
    with torch.no_grad():
        encoder.response(SEEDS, INPUTS.double())
        assert encoder.propagation_settled and len(captured) == 1
        fixed_point_map, state = captured[0]
        value = fixed_point_map(state)
    if name == "forward_cone":  # each perturbation's state is the sum of its seed columns
        column_perturbation = encoder.cone_columns(SEEDS, INPUTS.double())[1]

        def summed(columns):
            empty = torch.zeros(columns.shape[0], len(SEEDS), columns.shape[2], dtype=columns.dtype)
            return empty.index_add(1, column_perturbation, columns)

        state, value = summed(state), summed(value)
    allowance = encoder.fixed_point_tolerance * state.abs() + encoder.fixed_point_absolute_tolerance
    assert bool(((value - state).abs() <= allowance * (1.0 + 1e-9)).all())
    assert float(state[..., 1:].abs().max()) > 1e-4 and float(state[..., 1:].abs().max()) < 1e-2 * float(state[..., 0].abs().max()), \
        "the small channels hold values far above atol and far below channel 0's"


@pytest.mark.parametrize("name", CONFIGURATIONS)
def test_no_perturbation_s_result_depends_on_its_batch(name):
    """9.157 (c): each perturbation settles on its own, so its response in the batch is the one it has alone, to
    float64's rounding, at the provisional defaults (where a stop decided for the whole batch would move a perturbation
    that settles early by up to the tolerance); the batch's perturbations settle at different evaluations alone."""
    encoder = build(name)
    alone, evaluations = [], []
    with torch.no_grad():
        together = encoder.response(SEEDS, INPUTS.double())
        for row in range(len(SEEDS)):
            alone.append(encoder.response(SEEDS[row : row + 1], INPUTS[row : row + 1].double())[0])
            evaluations.append(encoder.propagation_steps_taken)
    assert len(set(evaluations)) > 1, "the batch holds perturbations that settle at different evaluations"
    for row in range(len(SEEDS)):
        assert float((together[row] - alone[row]).abs().max()) <= 1e-13 * float(alone[row].abs().max())


def test_each_column_has_its_own_coefficients_and_settles_on_its_own():
    """x = A_b x + c_b per column: the solution of each column's linear system, and the batch takes as many map
    evaluations as its slowest column alone and no more, so a slow column neither delays nor disturbs a fast one."""
    generator = torch.Generator().manual_seed(4)
    size = 30
    fast = 0.3 * torch.rand(size, size, generator=generator, dtype=torch.float64) / size
    slow = torch.rand(size, size, generator=generator, dtype=torch.float64)
    slow = 0.97 * slow / torch.linalg.matrix_norm(slow, ord=2)
    matrices = torch.stack([fast, slow])  # [columns, size, size]
    constant = torch.randn(size, 2, generator=generator, dtype=torch.float64)  # [size, columns]

    def linear_map(state):  # state [size, columns]
        return torch.einsum("bij,jb->ib", matrices, state) + constant

    def settle(iterate, value):
        return settled_by_node(iterate, value, 1e-10, 1e-14, column_dim=1)

    together = anderson_by_column(linear_map, torch.zeros(size, 2, dtype=torch.float64), 1, 5, 1e-8, settle, 500)
    exact = torch.stack([torch.linalg.solve(torch.eye(size, dtype=torch.float64) - matrices[column], constant[:, column]) for column in range(2)], dim=1)
    assert bool(together.settled.all())
    assert torch.allclose(together.state, exact, rtol=1e-8, atol=1e-12)
    alone = []
    for column in range(2):
        def column_map(state, column=column):
            return matrices[column] @ state + constant[:, column : column + 1]
        alone.append(anderson_by_column(column_map, torch.zeros(size, 1, dtype=torch.float64), 1, 5, 1e-8, settle, 500))
    assert together.map_evaluations == max(solve.map_evaluations for solve in alone)
    assert alone[0].map_evaluations < alone[1].map_evaluations
    assert torch.allclose(together.state[:, :1], alone[0].state, rtol=1e-12, atol=0.0), "the fast column is the one it settles alone"
    # memory 0 is the plain iteration x <- F(x)
    plain = anderson_by_column(linear_map, torch.zeros(size, 2, dtype=torch.float64), 1, 0, 0.0, settle, 3)
    stepped = linear_map(linear_map(torch.zeros(size, 2, dtype=torch.float64)))
    assert torch.equal(plain.state, stepped) and plain.map_evaluations == 3 and not bool(plain.settled.any())
    # a state with no columns returns at once
    nothing = anderson_by_column(linear_map, torch.zeros(size, 0, dtype=torch.float64), 1, 5, 1e-8, settle, 10)
    assert nothing.map_evaluations == 0 and nothing.state.shape == (size, 0)


def fixed_rounds_as_built_before_the_root_finder(encoder, perturbation_node_index, perturbation_sign_and_magnitude, num_steps=None):
    """LinearResponseEncoder.response as it stood before decision 9.157's build (commit 5ed39d1, 30 November 2026), on
    its fixed-count path (num_steps given, or fixed_point_tolerance None), copied with self as encoder: the reference a
    set number of rounds must still equal bit for bit. The stopping rule that path never reached is left out."""
    cone_row_ratio = None
    if encoder.normalisation in CONE_NORMALISATIONS:
        sustained, column_perturbation, reached = encoder.cone_columns(perturbation_node_index, perturbation_sign_and_magnitude)
        cone_row_ratio = encoder.cone_row_ratio(reached)
    else:
        sustained = encoder.sustained_input(perturbation_node_index, perturbation_sign_and_magnitude)
        column_perturbation = None
    batch_size = sustained.shape[0]
    gain = encoder.relation_gain()
    num_relations = gain.shape[0]
    gated_values = encoder.gated_slot_values() if encoder.edge_gates is not None else None
    node_major_input = sustained.permute(1, 0, 2).contiguous()
    node_weight = None if encoder.channel_node_weight is None or encoder.class_weight_rule != "product" else encoder.channel_node_weight[:, None, :]
    if node_weight is not None:
        node_major_input = node_major_input * node_weight
    state = node_major_input
    presence = encoder.present_nodes(perturbation_node_index)
    if presence is not None and column_perturbation is not None:
        presence = presence[:, column_perturbation]
    entry_edge_gain = None
    if encoder.entry_gain_logit is not None and encoder.entry_edge_source.numel():
        entry_edge_gain = (encoder.entry_edge_signed_weight[:, None] * torch.sigmoid(encoder.entry_gain_logit)[encoder.entry_edge_relation])[:, None, :]
    row_gain = gain[encoder.row_relation_index][:, None, :] if encoder.cross_relation_mixture is None else None
    rounds = encoder.num_propagation_steps if num_steps is None else num_steps
    for _ in range(rounds):
        if row_gain is not None:
            row_messages = encoder.adjacency_product("compressed", state.reshape(encoder.num_graph_nodes, batch_size * encoder.propagation_channels), gated_values)
            row_messages = row_messages.view(-1, batch_size, encoder.propagation_channels) * row_gain
            if cone_row_ratio is not None:
                row_messages = row_messages * cone_row_ratio
            relation_messages = torch.zeros_like(state).index_add(0, encoder.row_target_index, row_messages)
        else:
            aggregated = encoder.adjacency_product("stacked", state.reshape(encoder.num_graph_nodes, batch_size * encoder.propagation_channels), gated_values)
            per_relation = aggregated.view(num_relations, encoder.num_graph_nodes, batch_size, encoder.propagation_channels) * gain[:, None, None, :]
            relation_messages = encoder.cross_relation_mixture(per_relation, encoder.relation_feeds_node, encoder.node_type_index)
        if entry_edge_gain is not None:
            relation_messages = relation_messages.index_add(0, encoder.entry_edge_target, state[encoder.entry_edge_source] * entry_edge_gain)
        if node_weight is not None:
            relation_messages = relation_messages * node_weight
        state = (1.0 - encoder.damping) * state + encoder.damping * (relation_messages + node_major_input)
        if encoder.extracellular_pool_nodes is not None:
            state = encoder.share_extracellular_pool(state)
        if presence is not None:
            state = state * presence
    if column_perturbation is not None:
        state = torch.zeros(encoder.num_graph_nodes, perturbation_node_index.shape[0], encoder.propagation_channels,
                            dtype=state.dtype, device=state.device).index_add(1, column_perturbation, state)
    if encoder.class_weight_rule == "limiting_step" and encoder.cell_class_node_weight is not None:
        bottleneck = encoder.class_bottleneck(perturbation_node_index, rounds=rounds)
        state = state * bottleneck.repeat_interleave(encoder.channels_per_cell_class, dim=2)
    settled = state
    if encoder.ph_proton_node_index is not None:
        state = state * encoder.compartment_ph_weight(settled)
    if encoder.store_pool_node_index is not None:
        state = state * encoder.calcium_store_weight(settled)
    return state.permute(1, 0, 2), rounds


@pytest.mark.parametrize("name", CONFIGURATIONS)
def test_a_set_number_of_rounds_is_unchanged_bit_for_bit(name):
    """A set number of rounds (num_steps, or fixed_point_tolerance None) is still the plain iteration from h(0) = u
    (damped only when a damping below 1 is set), computed by the same operations in the same order as before the build,
    in the number format every run uses, with the same gradients; and it reports no settling, since it runs no test."""
    for keywords, num_steps in ((dict(), 5), (dict(fixed_point_tolerance=None, num_propagation_steps=6), None)):
        encoder = build(name, dtype=torch.float32, **keywords)
        expected, expected_rounds = fixed_rounds_as_built_before_the_root_finder(encoder, SEEDS, INPUTS, num_steps)
        observed = encoder.response(SEEDS, INPUTS, num_steps=num_steps)
        assert torch.equal(observed, expected) and encoder.propagation_steps_taken == expected_rounds
        assert encoder.propagation_settled is None
        parameters = [parameter for parameter in encoder.parameters() if parameter.requires_grad]
        expected_gradients = torch.autograd.grad(expected.pow(2).sum(), parameters, allow_unused=True)
        observed_gradients = torch.autograd.grad(observed.pow(2).sum(), parameters, allow_unused=True)
        for expected_gradient, observed_gradient in zip(expected_gradients, observed_gradients):
            assert (expected_gradient is None and observed_gradient is None) or torch.equal(expected_gradient, observed_gradient)


def counting_adjacency_products(encoder):
    """Wraps encoder.adjacency_product to record, per call, whether autograd was recording."""
    calls = []
    original = encoder.adjacency_product

    def counted(*arguments, **keywords):
        calls.append(torch.is_grad_enabled())
        return original(*arguments, **keywords)

    encoder.adjacency_product = counted
    return calls


def test_the_root_finder_keeps_no_per_round_graph():
    """Unrolled, autograd records every round; under the root-finder the rounds run under no_grad and only the one
    application that re-attaches the settled state is recorded, plus, during the backward pass, the one evaluation
    whose reverse-mode products give J^T."""
    unrolled, solver = build("plain", fixed_point_tolerance=None, num_propagation_steps=30), build("plain")
    unrolled_calls, solver_calls = counting_adjacency_products(unrolled), counting_adjacency_products(solver)
    unrolled.response(SEEDS, INPUTS.double())
    response = solver.response(SEEDS, INPUTS.double())
    assert sum(unrolled_calls) == 30
    assert len(solver_calls) == solver.propagation_steps_taken + 1 and sum(solver_calls) == 1
    response.pow(2).sum().backward()
    assert sum(solver_calls) == 2 and len(solver.adjoint_solve_record) == 1


def test_flip_gradients_reach_the_collected_gated_values_through_the_implicit_pass():
    """collect_flip_gradients keeps the gated values of each forward and reads their gradient afterwards (decision
    9.62); the re-attached map reads that same tensor, so the root-finder's dL/dv equals the unrolled one's."""
    edges = random_edges(False)

    def gated_encoder(**settings):
        gates = HardConcreteEdgeGates(np.ones(len(edges[0]), dtype=bool), np.full(len(edges[0]), 0.8), np.ones(len(edges[0])))
        torch.manual_seed(5)
        encoder = LinearResponseEncoder(NUM_NODES, RELATIONS, *edges, torch.randn(NUM_NODES, 4, generator=torch.Generator().manual_seed(3)), 6,
                                        edge_gates=gates, **settings).double()
        with torch.no_grad():
            gates.log_alpha.copy_(torch.where(torch.arange(len(edges[0])) % 5 == 0, -20.0, 20.0))
            encoder.gain_logit.add_(2.0)
        gates.set_phase("binary")
        encoder.collect_flip_gradients = True
        encoder.reset_flip_collection()
        return encoder

    reference, solver = gated_encoder(**REFERENCE), gated_encoder(**TIGHT_ROOT_FINDER)
    for encoder in (reference, solver):
        encoder.response(SEEDS, INPUTS.double()).pow(2).sum().backward()
    expected, observed = reference.flip_collection[0].grad, solver.flip_collection[0].grad
    assert observed is not None and float(expected.abs().max()) > 0
    assert float((observed - expected).abs().max()) <= 1e-8 * float(expected.abs().max())
    assert torch.allclose(solver.flip_effect_estimates(), reference.flip_effect_estimates(), rtol=1e-7, atol=1e-12)


def test_a_solve_that_does_not_settle_is_reported_and_an_adjoint_that_does_not_settle_raises():
    """Not returned silently: a RuntimeWarning, propagation_settled False, the count over the encoder's calls, and the
    worst node's change against its allowance; a settled call afterwards leaves the count where it was."""
    capped = build("plain", max_propagation_steps=2, max_relaxation_steps=3)
    with pytest.warns(RuntimeWarning, match=r"4 of 4 columns unsettled after 2 evaluations of Anderson mixing and 3 of the plain relaxation"):
        capped.response(SEEDS, INPUTS.double())
    assert capped.propagation_settled is False and capped.propagation_steps_taken == 5
    assert capped.propagation_solve_record["plain_map_evaluations"] == 3
    assert capped.propagation_solve_record["largest_change_to_allowance_unsettled"] > 1.0
    assert (capped.propagation_calls, capped.propagation_unsettled_calls) == (1, 1)
    capped.max_propagation_steps = 500
    with torch.no_grad():
        capped.response(SEEDS, INPUTS.double())
    assert capped.propagation_settled and (capped.propagation_calls, capped.propagation_unsettled_calls) == (2, 1)

    starved = build("plain", adjoint_tolerance=1e-14, adjoint_max_iterations=1)
    with pytest.raises(RuntimeError, match="adjoint solve"):
        starved.response(SEEDS, INPUTS.double()).pow(2).sum().backward()
    assert starved.adjoint_solve_record[0]["settled"] is False


def test_a_state_that_has_not_settled_is_differentiated_as_though_it_were_the_fixed_point(monkeypatch):
    """Paragraph (4) of the draft amendment: a perturbation settled within neither cap is returned at its last iterate
    h and "its last state is differentiated as though it were the fixed point": the gradient is (dF/dtheta at h)^T w,
    w solving w = g + J^T w, the implicit gradient at h. It is checked against that formula with J formed densely by
    autograd and the adjoint system solved directly, and it differs from the gradient at the true fixed point, so it is
    the unsettled state's."""
    captured = capture_the_solve(monkeypatch)
    precise_adjoint = dict(adjoint_tolerance=1e-13, adjoint_max_iterations=2000)
    capped = build("plain", max_propagation_steps=3, max_relaxation_steps=2, **precise_adjoint)
    readout = torch.randn(len(SEEDS), NUM_NODES, capped.propagation_channels, generator=torch.Generator().manual_seed(2),
                          dtype=torch.float64)
    parameters = [parameter for parameter in capped.parameters() if parameter.requires_grad]
    with pytest.warns(RuntimeWarning, match="did not reach its fixed point"):
        response = capped.response(SEEDS, INPUTS.double())
    assert capped.propagation_settled is False
    observed = torch.autograd.grad((response * readout).sum(), parameters, allow_unused=True, retain_graph=True)
    assert len(capped.adjoint_solve_record) == 1 and capped.adjoint_solve_record[0]["settled"]

    fixed_point_map, state = captured[0]
    jacobian = torch.autograd.functional.jacobian(lambda flat: fixed_point_map(flat.view_as(state)).reshape(-1), state.reshape(-1))
    upstream = readout.permute(1, 0, 2).reshape(-1)  # under "plain" the response is F(h) itself, node-major in the map
    adjoint = torch.linalg.solve(torch.eye(state.numel(), dtype=torch.float64) - jacobian.T, upstream)
    expected = torch.autograd.grad(fixed_point_map(state), parameters, adjoint.view_as(state), allow_unused=True)
    settled = build("plain", **precise_adjoint)
    settled_parameters = [parameter for parameter in settled.parameters() if parameter.requires_grad]
    settled_loss = (settled.response(SEEDS, INPUTS.double()) * readout).sum()
    at_the_fixed_point = torch.autograd.grad(settled_loss, settled_parameters, allow_unused=True)
    compared = 0
    for gradient, expected_gradient, settled_gradient in zip(observed, expected, at_the_fixed_point):
        assert (gradient is None) == (expected_gradient is None)
        if gradient is not None and float(expected_gradient.abs().max()) > 0:
            scale = float(expected_gradient.abs().max())
            assert float((gradient - expected_gradient).abs().max()) <= 1e-9 * scale
            compared += 1
    assert compared >= 2
    departure = max(float((gradient - settled_gradient).abs().max() / settled_gradient.abs().max())
                    for gradient, settled_gradient in zip(observed, at_the_fixed_point)
                    if gradient is not None and float(settled_gradient.abs().max()) > 0)
    assert departure > 1e-3, "the gradient is the unsettled state's, not the fixed point's"


def test_with_anderson_memory_0_the_fallback_continues_the_plain_relaxation():
    """Memory 0 is the plain relaxation from rest, which is the fallback itself; so the fallback continues it from its
    next round rather than repeating it from rest. Cut at Anderson mixing's cap, the solve visits the states of one
    uncut run, takes as many evaluations, and returns the same state bit for bit."""
    one_run = build("plain", anderson_memory=0, max_propagation_steps=500)
    with torch.no_grad():
        expected = one_run.response(SEEDS, INPUTS.double())
    assert one_run.propagation_settled and one_run.propagation_steps_taken > 5
    cut = build("plain", anderson_memory=0, max_propagation_steps=5, max_relaxation_steps=500)
    with torch.no_grad():
        observed = cut.response(SEEDS, INPUTS.double())
    assert cut.propagation_settled and cut.propagation_solve_record["anderson_map_evaluations"] == 5
    assert cut.propagation_steps_taken == one_run.propagation_steps_taken
    assert torch.equal(observed, expected)


def test_the_adjoint_record_keeps_every_solve_since_the_last_call_began():
    """adjoint_solve_record is emptied in place by each call and receives each adjoint solve the backward pass runs, an
    earlier call's included: two calls differentiated together leave two entries, in the same list."""
    encoder = build("plain")
    record = encoder.adjoint_solve_record
    first = encoder.response(SEEDS[:2], INPUTS[:2].double())
    second = encoder.response(SEEDS[2:], INPUTS[2:].double())
    (first.pow(2).sum() + second.pow(2).sum()).backward()
    assert encoder.adjoint_solve_record is record and len(record) == 2 and all(entry["settled"] for entry in record)
    with torch.no_grad():
        encoder.response(SEEDS, INPUTS.double())
    assert encoder.adjoint_solve_record is record and record == []


@pytest.mark.parametrize("settings, message", [
    (dict(fixed_point_tolerance=0.0), "fixed_point_tolerance must be positive"),
    (dict(fixed_point_absolute_tolerance=-1.0), "fixed_point_absolute_tolerance must be zero or more"),
    (dict(max_propagation_steps=0), "max_propagation_steps must be at least 1"),
    (dict(max_relaxation_steps=0), "max_relaxation_steps must be at least 1"),
    (dict(anderson_memory=-1), "anderson_memory"),
    (dict(anderson_regularization=-1e-8), "anderson_regularization"),
    (dict(adjoint_tolerance=0.0), "adjoint_tolerance"),
])
def test_the_root_finder_settings_are_checked(settings, message):
    with pytest.raises(ValueError, match=message):
        build("plain", **settings)
