"""Checks of experiments/run_planted_growth_check.py, the planted check of the growth rule (decision 9.161).

The check is only evidence about 9.158 (8) to (10) if its growth does what the rulings say: similarity is the absolute
cosine with a centroid formed from profiles flipped to agree with it (8); a module grows from its seed one connected
node at a time, the most similar adjacent candidate first, while s^2 >= 1 - N^(-2/n) (9), (10); seeds grow on their
own, so modules overlap, and a module of one node is kept (9); a node 9.150's reach rule excludes, or an entry node,
is never a seed or a member and growth does not pass through it; identical modules are kept once. The script runs
growth on the Gram matrix of the profiles; grow_directly below states the rule on the profiles themselves, and the
two are checked to agree. A smoke run of the script on a tiny grid closes the file; no full run is made here.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pytest

from experiments.run_planted_growth_check import (
    ADMISSION_ARMS,
    FLOOR_ARMS,
    PRUNING_ARMS,
    SEED_ARMS,
    GrowthWorld,
    GrownModule,
    PlantSettings,
    RatioRule,
    admission_profiles,
    candidate_nodes,
    copied_columns_world,
    first_world,
    flip_signs_from_largest,
    floors_for,
    grow_connected_set,
    grow_modules,
    grow_ratio_rule_arms,
    growth_measures,
    growth_seeds,
    in_training_rms_units,
    is_connected,
    label_log_likelihood,
    local_peak_seeds,
    main,
    module_signed_mean,
    neighbour_lists,
    normalised_propagation,
    participation_ratio,
    plant_modules,
    planted_mean,
    prune_by_description_length,
    ratio_rule_decision,
    ratio_rules,
    ratio_sequence,
    reach_counts,
    resample_agreement,
    residual_profiles,
    run_first_world,
    run_second_world,
    second_world,
    similarity_floor,
    spectral_radius,
    unrelated_ratio,
)
from experiments.run_planted_module_readout_test import WorldSettings

SMALL_GRAPH = WorldSettings(num_nodes=120, num_test_perturbations=60)


def path_neighbours(num_nodes: int) -> list[np.ndarray]:
    adjacency = np.zeros((num_nodes, num_nodes))
    for node in range(num_nodes - 1):
        adjacency[node, node + 1] = adjacency[node + 1, node] = 1.0
    return neighbour_lists(adjacency)


def at_angle(degrees: float) -> np.ndarray:
    return np.array([math.cos(math.radians(degrees)), math.sin(math.radians(degrees))])


def grow_directly(seed: int, profiles: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray,
                  floor_s2: float) -> tuple[list[int], list[int]]:
    """The rule of 9.158 (8) to (10) on the profiles, with no Gram matrix and no running sums."""
    members, signs = [seed], [1.0]
    while True:
        centroid = np.mean([sign * profiles[member] for member, sign in zip(members, signs)], axis=0)
        frontier = sorted({int(node) for member in members for node in neighbours[member]
                           if candidates[node] and int(node) not in members})
        if not frontier or np.linalg.norm(centroid) == 0:
            break
        similarity = []
        for node in frontier:
            denominator = np.linalg.norm(profiles[node]) * np.linalg.norm(centroid)
            similarity.append(abs(profiles[node] @ centroid) / denominator if denominator > 0 else 0.0)
        best = int(np.argmax(similarity))
        if similarity[best] ** 2 < floor_s2:
            break
        node = frontier[best]
        members.append(node)
        signs.append(1.0 if profiles[node] @ centroid >= 0 else -1.0)
        while True:
            centroid = np.mean([sign * profiles[member] for member, sign in zip(members, signs)], axis=0)
            wanted = [1.0 if profiles[member] @ centroid >= 0 else -1.0 for member in members]
            if wanted == signs:
                break
            signs = wanted
    return members, [int(sign) for sign in signs]


# ---------------------------------------------------------------------------------------------------------------------
# The floor of (10) and its arms
# ---------------------------------------------------------------------------------------------------------------------

def test_the_floor_is_one_minus_n_to_the_minus_two_over_n():
    assert similarity_floor(100, 2) == pytest.approx(0.99)
    assert similarity_floor(600, 1000) == pytest.approx(1 - math.exp(-2 * math.log(600) / 1000))
    assert similarity_floor(1, 30) == 0.0  # one candidate costs nothing to name
    with pytest.raises(ValueError):
        similarity_floor(10, 0)


@pytest.mark.parametrize("degrees, joins", [(29.0, True), (31.0, False)])
def test_a_candidate_joins_exactly_when_its_squared_similarity_reaches_the_floor(degrees, joins):
    # four candidates and two columns: s^2 >= 1 - 4^(-1) = 0.75, so the boundary is at 30 degrees
    profiles = np.stack([at_angle(0.0), at_angle(degrees), at_angle(90.0), at_angle(90.0)])
    neighbours = path_neighbours(2) + [np.array([], dtype=int), np.array([], dtype=int)]
    floor_s2 = similarity_floor(4, 2)
    assert floor_s2 == pytest.approx(0.75)
    modules, _ = grow_modules(profiles, neighbours, np.ones(4, dtype=bool), np.array([0]), floor_s2)
    assert modules[0].members == ((0, 1) if joins else (0,))


def test_the_effective_n_is_n_for_uncorrelated_columns_and_counts_duplicated_columns_once():
    columns = np.array([[1.0, 1.0, 1.0], [-1.0, 1.0, -1.0], [1.0, -1.0, -1.0], [-1.0, -1.0, 1.0]])  # centred, orthogonal
    assert participation_ratio(columns) == pytest.approx(3.0)
    assert participation_ratio(np.concatenate([columns, columns], axis=1)) == pytest.approx(3.0)
    assert participation_ratio(np.concatenate([columns, columns[:, :1]], axis=1)) < 4.0


def test_the_effective_n_arm_raises_the_floor_for_correlated_columns():
    world = first_world(0, 1.0, 100, 0.9, SMALL_GRAPH, PlantSettings())
    floors = floors_for(world)
    assert floors["candidates"] == SMALL_GRAPH.num_nodes and floors["columns"] == 100
    assert floors["effective_columns"] < 100
    assert floors["effective_n"] > floors["n"] == pytest.approx(similarity_floor(SMALL_GRAPH.num_nodes, 100))


# ---------------------------------------------------------------------------------------------------------------------
# The flip of (8)
# ---------------------------------------------------------------------------------------------------------------------

def test_an_anticorrelated_neighbour_joins_with_the_opposite_sign():
    profiles = np.stack([at_angle(0.0), -at_angle(5.0)])
    modules, _ = grow_modules(profiles, path_neighbours(2), np.ones(2, dtype=bool), np.array([0]), 0.5)
    assert modules[0].members == (0, 1) and modules[0].signs == (1, -1)


def test_the_centroid_is_formed_from_the_flipped_profiles():
    # 1 is nearly the negative of 0, and 2 equals 0: with the flip the centroid lies along 0 and 2 joins at
    # similarity 1; without it the centroid would be nearly orthogonal to 2
    profiles = np.array([[1.0, 0.05], [-1.0, 0.05], [1.0, 0.0]])
    modules, _ = grow_modules(profiles, path_neighbours(3), np.ones(3, dtype=bool), np.array([0]), 0.5)
    assert modules[0].members == (0, 1, 2)
    assert modules[0].signs == (1, -1, 1)
    assert modules[0].admitted_similarity[-1] == pytest.approx(1.0, abs=1e-2)


def test_a_member_admitted_earlier_is_flipped_again_when_the_centroid_moves():
    # 1 (small, at 80 degrees) joins 0 (at 0 degrees) with sign +1; 2 (at -60 degrees) joins with sign +1 and turns
    # the centroid to about -27 degrees, more than 90 degrees from 1, so 1's sign becomes -1 when the flip is repeated
    profiles = np.stack([at_angle(0.0), 0.1 * at_angle(80.0), at_angle(-60.0)])
    floor_s2 = 0.0
    modules, _ = grow_modules(profiles, path_neighbours(3), np.ones(3, dtype=bool), np.array([0]), floor_s2)
    direct_members, direct_signs = grow_directly(0, profiles, path_neighbours(3), np.ones(3, dtype=bool), floor_s2)
    assert modules[0].members == (0, 1, 2) and modules[0].signs == (1, -1, 1)
    assert list(modules[0].members) == direct_members and list(modules[0].signs) == direct_signs
    assert dict(zip(modules[0].members, modules[0].signs))[1] == -1


def test_every_member_agrees_in_sign_with_the_final_centroid():
    world = first_world(1, 1.0, 30, 0.0, SMALL_GRAPH, PlantSettings())
    modules, _ = grow_modules(world.profiles, world.neighbours, world.candidates, np.arange(SMALL_GRAPH.num_nodes), 0.1)
    for module in modules:
        members, signs = np.asarray(module.members), np.asarray(module.signs)
        centroid = (signs[:, None] * world.profiles[members]).mean(axis=0)
        assert np.all(np.where(world.profiles[members] @ centroid >= 0, 1, -1) == signs)


def test_the_flip_from_the_largest_member_makes_an_opposed_pair_add():
    profiles = np.array([[2.0, 0.0], [-1.0, 0.1], [0.5, 0.0]])
    signs = flip_signs_from_largest(profiles, np.array([0, 1, 2]))
    assert list(signs) == [1, -1, 1]


# ---------------------------------------------------------------------------------------------------------------------
# Growth one connected node at a time, overlap, one-node modules, deduplication, seeds
# ---------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("correlation, floor_s2", [(0.0, None), (0.9, None), (0.0, 0.05)])
def test_the_gram_growth_agrees_with_the_direct_rule_and_every_module_is_connected(correlation, floor_s2):
    world = first_world(2, 1.0, 30, correlation, SMALL_GRAPH, PlantSettings())
    floor = floors_for(world)["n"] if floor_s2 is None else floor_s2
    modules, _ = grow_modules(world.profiles, world.neighbours, world.candidates, np.arange(SMALL_GRAPH.num_nodes), floor)
    grown = {module.seed: module for module in modules}
    for module in modules:
        assert is_connected(module.members, world.neighbours)
    for seed in range(0, SMALL_GRAPH.num_nodes, 7):
        members, signs = grow_directly(seed, world.profiles, world.neighbours, world.candidates, floor)
        found = [module for module in modules if set(module.members) == set(members)]
        assert found, f"seed {seed}: the direct rule grew {members}"
        if seed in grown:
            assert list(grown[seed].members) == members and list(grown[seed].signs) == signs


def test_the_gram_growth_agrees_with_the_direct_rule_on_propagated_profiles():
    world = second_world(0, 2.0, 80, 80, SMALL_GRAPH, PlantSettings()).growth
    floor = floors_for(world)["n"]
    modules, _ = grow_modules(world.profiles, world.neighbours, world.candidates, np.flatnonzero(world.candidates), floor)
    by_seed = {module.seed: module for module in modules}
    for seed in np.flatnonzero(world.candidates)[::9]:
        members, signs = grow_directly(int(seed), world.profiles, world.neighbours, world.candidates, floor)
        assert any(set(module.members) == set(members) for module in modules)
        if int(seed) in by_seed:
            assert list(by_seed[int(seed)].members) == members and list(by_seed[int(seed)].signs) == signs


def test_a_non_adjacent_node_never_joins_however_similar():
    profiles = np.array([[1.0, 0.0], [1.0, 0.1], [0.0, 1.0], [1.0, 0.0]])  # 3 equals 0 but is adjacent to nothing
    neighbours = path_neighbours(3) + [np.array([], dtype=int)]
    modules, _ = grow_modules(profiles, neighbours, np.ones(4, dtype=bool), np.array([0]), 0.5)
    assert modules[0].members == (0, 1)


def test_a_seed_with_no_similar_neighbour_is_a_one_node_module():
    profiles = np.stack([at_angle(0.0), at_angle(90.0), at_angle(0.0)])
    modules, multiplicity = grow_modules(profiles, path_neighbours(3), np.ones(3, dtype=bool), np.array([1]), 0.5)
    assert [module.members for module in modules] == [(1,)] and multiplicity == [1]


def test_two_seeds_grow_on_their_own_and_can_take_the_same_node():
    # 1 lies between 0 and 2 (45 degrees from each); at s^2 >= 0.4 it joins either seed, and the centroid of 0 and 1
    # is 67.5 degrees from 2, which then stays out
    profiles = np.stack([at_angle(0.0), at_angle(45.0), at_angle(90.0)])
    modules, _ = grow_modules(profiles, path_neighbours(3), np.ones(3, dtype=bool), np.array([0, 2]), 0.4)
    assert [set(module.members) for module in modules] == [{0, 1}, {1, 2}]


def test_identical_modules_are_kept_once_with_the_number_of_seeds_that_grew_them():
    profiles = np.stack([at_angle(0.0), at_angle(3.0), at_angle(6.0)])
    modules, multiplicity = grow_modules(profiles, path_neighbours(3), np.ones(3, dtype=bool), np.array([0, 1, 2]), 0.5)
    assert [set(module.members) for module in modules] == [{0, 1, 2}] and multiplicity == [3]
    assert modules[0].seed == 0


def test_local_peaks_are_strict_and_read_among_candidate_neighbours():
    neighbours = path_neighbours(4)
    profiles = np.array([[1.0], [3.0], [2.0], [5.0]])
    assert list(local_peak_seeds(profiles, neighbours, np.ones(4, dtype=bool))) == [1, 3]
    assert list(local_peak_seeds(np.array([[2.0], [2.0], [1.0], [1.0]]), neighbours, np.ones(4, dtype=bool))) == []
    # with 1 excluded, 0 has no candidate neighbour and 2 is compared with 3 alone
    excluded = np.array([True, False, True, True])
    assert list(local_peak_seeds(profiles, neighbours, excluded)) == [0, 3]
    assert list(growth_seeds("every_node", profiles, neighbours, excluded)) == [0, 2, 3]


# ---------------------------------------------------------------------------------------------------------------------
# The reach rule of 9.150 and the entry exclusion
# ---------------------------------------------------------------------------------------------------------------------

def test_reach_counts_count_distinct_source_nodes_within_the_hops():
    adjacency = np.zeros((5, 5))
    for node in range(4):
        adjacency[node, node + 1] = adjacency[node + 1, node] = 1.0
    counts = reach_counts(adjacency, np.array([0, 0, 4]), hops=2)  # a source drawn twice counts once
    assert list(counts) == [1, 1, 2, 1, 1]
    assert list(candidate_nodes(5, counts)) == [False, False, True, False, False]


def test_entry_nodes_are_never_candidates():
    entry = np.array([False, True, False])
    assert list(candidate_nodes(3, entry_nodes=entry)) == [True, False, True]
    assert list(candidate_nodes(3, np.array([5, 5, 1]), entry_nodes=entry)) == [True, False, False]


def test_a_node_the_reach_rule_excludes_is_never_a_seed_or_a_member_and_is_not_passed_through():
    profiles = np.ones((3, 2))
    candidates = np.array([True, False, True])
    neighbours = path_neighbours(3)
    with pytest.raises(ValueError):
        grow_modules(profiles, neighbours, candidates, np.array([1]), 0.0)
    modules, _ = grow_modules(profiles, neighbours, candidates, growth_seeds("every_node", profiles, neighbours, candidates), 0.0)
    assert [module.members for module in modules] == [(0,), (2,)]
    assert list(growth_seeds("local_peaks", np.array([[1.0], [9.0], [2.0]]), neighbours, candidates)) == [0, 2]


# ---------------------------------------------------------------------------------------------------------------------
# The worlds
# ---------------------------------------------------------------------------------------------------------------------

def test_planted_modules_are_connected_disjoint_but_for_one_shared_node_per_pair():
    world = first_world(3, 1.0, 30, 0.0, SMALL_GRAPH, PlantSettings())
    members, shared = world.planted_members, world.shared
    assert len(members) == PlantSettings().num_modules and len(shared) == PlantSettings().shared_pairs
    for module in members:
        assert len(set(module.tolist())) == PlantSettings().members_per_module and is_connected(module, world.neighbours)
    for first, second, node in shared:
        assert set(members[first].tolist()) & set(members[second].tolist()) == {node}
    for first, second in [(a, b) for a in range(len(members)) for b in range(a + 1, len(members))]:
        if (first, second) not in [(a, b) for a, b, _ in shared]:
            assert not set(members[first].tolist()) & set(members[second].tolist())
    for signs in world.planted_signs:
        assert set(signs.tolist()) == {-1, 1}


def test_planting_on_a_path_shares_the_node_the_pair_was_seeded_at():
    settings = PlantSettings(num_modules=2, members_per_module=3, shared_pairs=1)
    members, shared = plant_modules(path_neighbours(9), settings, np.random.default_rng(0))
    (first, second, node), = shared
    assert (first, second) == (0, 1) and set(members[0].tolist()) & set(members[1].tolist()) == {node}
    assert members[1][0] == node


def test_a_seeds_settings_share_its_graph_and_modules():
    first = first_world(4, 0.5, 30, 0.0, SMALL_GRAPH, PlantSettings())
    second = first_world(4, 2.0, 100, 0.5, SMALL_GRAPH, PlantSettings())
    assert all(np.array_equal(a, b) for a, b in zip(first.planted_members, second.planted_members))
    assert first.profiles.shape == (SMALL_GRAPH.num_nodes, 30) and second.profiles.shape == (SMALL_GRAPH.num_nodes, 100)


def test_grow_connected_set_stays_inside_the_allowed_nodes():
    neighbours = path_neighbours(6)
    allowed = np.array([True, True, True, False, True, True])
    group = grow_connected_set(neighbours, 3, allowed, np.random.default_rng(0), start=0)
    assert sorted(group.tolist()) == [0, 1, 2]
    assert grow_connected_set(neighbours, 4, allowed, np.random.default_rng(0), start=0) is None


def test_the_coupling_keeps_the_uncoupled_spectral_radius():
    world = second_world(1, 4.0, 80, 80, SMALL_GRAPH, PlantSettings())
    description = world.description
    assert description["gain_factor"] < 1.0
    assert description["coupled_spectral_radius_before_scaling"] * description["gain_factor"] == pytest.approx(
        description["uncoupled_spectral_radius"])
    uncoupled = second_world(1, 1.0, 80, 80, SMALL_GRAPH, PlantSettings())
    assert uncoupled.description["gain_factor"] == 1.0
    assert spectral_radius(normalised_propagation(uncoupled.adjacency, SMALL_GRAPH.propagation_gain)) == pytest.approx(
        description["uncoupled_spectral_radius"])


def test_world_two_labels_take_the_heads_form_with_a_module_that_does_not_move_off():
    settings = WorldSettings(num_test_perturbations=60)  # 600 nodes, so a module is out of reach on some rows
    world = second_world(0, 2.0, 80, 80, settings, PlantSettings())
    growth = world.growth
    value = module_signed_mean(world.scaled_response, world.reached, growth.planted_members, growth.planted_signs)
    still = value == 0
    assert still.any()
    expected = 1 - (1 - settings.planted_leak) * (1 - settings.planted_link * PlantSettings().planted_off_activation)
    assert np.allclose(world.planted_probability[still], expected)
    for k in range(value.shape[1]):  # monotone in z
        assert np.all(np.diff(world.planted_probability[np.argsort(value[:, k]), k]) >= -1e-12)
    assert world.labels.shape == world.planted_probability.shape == (80 + 60, PlantSettings().num_modules)


def test_the_module_value_is_the_signed_mean_of_the_reached_members_and_zero_when_none_is_reached():
    values = np.array([[1.0, 2.0, 3.0], [1.0, 2.0, 3.0]])
    reached = np.array([[True, True, False], [False, False, False]])
    result = module_signed_mean(values, reached, [np.array([0, 1, 2])], [np.array([1, -1, 1])])
    assert result[:, 0].tolist() == [pytest.approx(-0.5), 0.0]


def test_the_head_reads_values_in_training_rms_units():
    values = np.array([[3.0, 0.0], [4.0, 0.0], [10.0, 1.0]])
    scaled = in_training_rms_units(values, 2)
    assert scaled[:2, 0] == pytest.approx(np.array([3.0, 4.0]) / math.sqrt(12.5)) and scaled[2, 1] == 1.0


# ---------------------------------------------------------------------------------------------------------------------
# The pruning and the measures
# ---------------------------------------------------------------------------------------------------------------------

def test_the_pruning_gain_is_the_exact_likelihood_difference_and_a_module_that_adds_nothing_goes():
    generator = np.random.default_rng(0)
    activation = generator.random((200, 2))
    links = np.array([[0.9, 0.0], [0.0, 0.0001]])  # module 0 drives symptom 0; module 1 barely touches symptom 1
    leak = np.array([0.05, 0.05])
    probability = 1 - (1 - leak) * np.prod(1 - links[None] * activation[:, :, None], axis=1)
    labels = (generator.random(probability.shape) < probability).astype(float)
    kept, removals = prune_by_description_length(activation, links, leak, labels, np.array([3, 3]), 100, 200)
    assert kept == [0] and [removal["module"] for removal in removals] == [1]
    full = np.log1p(-leak) + np.log1p(-links[None] * activation[:, :, None]).sum(axis=1)
    without = np.log1p(-leak) + np.log1p(-links[0][None] * activation[:, :1])
    exact = (label_log_likelihood(full, labels) - label_log_likelihood(without, labels)) / math.log(2)
    assert removals[0]["gain_bits"] == pytest.approx(exact)
    assert removals[0]["cost_bits"] == pytest.approx(3 * math.log2(100))  # no link above the threshold


def test_the_pruning_keeps_a_module_whose_gain_exceeds_its_cost_and_counts_open_links():
    generator = np.random.default_rng(1)
    activation = (generator.random((400, 1)) < 0.3).astype(float)
    links = np.array([[0.9, 0.6]])
    leak = np.array([0.05, 0.05])
    probability = 1 - (1 - leak) * (1 - links * activation)
    labels = (generator.random(probability.shape) < probability).astype(float)
    kept, removals = prune_by_description_length(activation, links, leak, labels, np.array([2]), 50, 400)
    assert kept == [0] and removals == []
    kept, removals = prune_by_description_length(activation, links, leak, labels, np.array([200]), 50, 400)
    assert kept == [] and removals[0]["cost_bits"] == pytest.approx(200 * math.log2(50) + 2 * 0.5 * math.log2(400))


def test_growth_measures_on_a_known_case():
    from experiments.run_planted_growth_check import GrownModule

    world = GrowthWorld(path_neighbours(6), np.zeros((6, 1)), np.ones(6, dtype=bool),
                        [np.array([0, 1, 2]), np.array([2, 3, 4])], [np.array([1, -1, 1]), np.array([1, 1, 1])], [(0, 1, 2)])
    modules = [GrownModule((0, 1, 5), (-1, 1, 1), 0, (0.9, 0.9), False), GrownModule((2, 3, 4), (1, 1, 1), 2, (0.9, 0.9), False),
               GrownModule((5,), (1,), 5, (), False)]
    measures = growth_measures(world, modules)
    first, second = measures["per_planted"]
    assert first["jaccard"] == pytest.approx(0.5) and first["precision"] == pytest.approx(2 / 3) and first["recall"] == pytest.approx(2 / 3)
    assert first["sign_agreement"] == 1.0  # both signs reversed: one sign for the whole module
    assert second["jaccard"] == 1.0 and second["sign_agreement"] == 1.0
    assert measures["modules"] == 3 and measures["modules_of_two_or_more"] == 2
    assert measures["grown_modules_matched"] == 2 and measures["planted_recovered"] == 2
    assert measures["spurious"] == 1 and measures["spurious_of_two_or_more"] == 0
    assert measures["shared_node_in_both"] == [False]  # node 2 is in module 1's best match only


def test_grown_modules_matched_counts_grown_but_planted_recovered_is_capped_by_the_planted_modules():
    # one planted module, two grown modules that both match it: grown_modules_matched counts the grown ones (2) and so
    # could read as a recovery of more than the planted set, while planted_recovered counts the planted modules (1)
    world = GrowthWorld(path_neighbours(6), np.zeros((6, 1)), np.ones(6, dtype=bool),
                        [np.array([0, 1, 2, 3, 4])], [np.array([1, 1, 1, 1, 1])], [])
    modules = [GrownModule((0, 1, 2, 3), (1, 1, 1, 1), 0, (0.9, 0.9, 0.9), False),
               GrownModule((1, 2, 3, 4), (1, 1, 1, 1), 1, (0.9, 0.9, 0.9), False)]
    measures = growth_measures(world, modules)
    assert measures["grown_modules_matched"] == 2  # both grown modules clear MATCHED_JACCARD (Jaccard 4/5 = 0.8)
    assert measures["planted_recovered"] == 1  # only one planted module exists


def test_the_min_to_members_arm_is_more_restrictive_than_the_centroid():
    # a path 0-1-2-3 of unit profiles 20 degrees apart: the centroid drifts and admits all four, but node 3's minimum
    # cosine with the members (its cosine with node 0, cos 60 = 0.5) fails the floor, so min_to_members stops at three
    neighbours = path_neighbours(4)
    profiles = np.array([at_angle(0.0), at_angle(20.0), at_angle(40.0), at_angle(60.0)])
    candidates = np.ones(4, dtype=bool)
    seeds = np.array([0])
    floor_s2 = 0.3  # between cos(60)^2 = 0.25 and cos(40)^2 = 0.587
    centroid, _ = grow_modules(profiles, neighbours, candidates, seeds, floor_s2, "centroid")
    restricted, _ = grow_modules(profiles, neighbours, candidates, seeds, floor_s2, "min_to_members")
    assert set(centroid[0].members) == {0, 1, 2, 3}
    assert set(restricted[0].members) == {0, 1, 2}  # node 3 refused: its minimum cosine with the members is below the floor
    assert len(restricted[0].signs) == len(restricted[0].members)  # signs filled for the sign-agreement measure


def test_the_shared_factor_admission_projects_out_the_top_components_of_the_candidate_profiles():
    # every node loads on one shared direction with a per-node amplitude (high across-node variance), plus small noise;
    # projecting out the top component removes that direction from every profile
    generator = np.random.default_rng(0)
    shared = np.array([1.0, 0.0, 0.0, 0.0, 0.0])
    amplitude = generator.normal(0.0, 10.0, size=20)
    profiles = amplitude[:, None] * shared[None, :] + 0.01 * generator.standard_normal((20, 5))
    candidates = np.ones(20, dtype=bool)
    residual = admission_profiles(profiles, candidates, "shared_factor", 1)
    assert np.std(profiles @ shared) > 1.0  # the shared direction carries most of the variance before projection
    assert np.std(residual @ shared) < 0.1  # and almost none after
    # centroid and min_to_members leave the profiles untouched
    assert np.array_equal(admission_profiles(profiles, candidates, "centroid", 1), profiles)
    assert np.array_equal(admission_profiles(profiles, candidates, "min_to_members", 1), profiles)


def test_world_two_signs_and_labels_do_not_move_with_the_training_size():
    # the 3 December 2026 reading's fault 3: the planted signs and labels must be fixed for a world, independent of how
    # many training perturbations are drawn (the flip of (8) is taken on the full largest training set)
    small = second_world(0, 2.0, 60, 120, SMALL_GRAPH, PlantSettings())
    large = second_world(0, 2.0, 120, 120, SMALL_GRAPH, PlantSettings())
    assert all(np.array_equal(a, b) for a, b in zip(small.growth.planted_signs, large.growth.planted_signs))
    test_rows = SMALL_GRAPH.num_test_perturbations
    assert np.array_equal(small.labels[60:], large.labels[120:])  # the shared test rows
    assert np.allclose(small.planted_probability[60:], large.planted_probability[120:])


def test_resample_agreement_compares_modules_of_two_or_more_and_the_planted_best_matches():
    resampled = [[{0, 1, 2}, {5}], [{0, 1}, {6}]]
    agreement = resample_agreement(resampled, [np.array([0, 1, 2])])
    assert agreement["modules"] == pytest.approx(2 / 3)  # each resample's one larger module against the other's
    assert agreement["planted"] == pytest.approx(2 / 3)
    assert resample_agreement([[{0}], [{1}]], [np.array([0, 1])])["modules"] is None


# ---------------------------------------------------------------------------------------------------------------------
# The follow-up of 9.161 (g): the ratio rule
# ---------------------------------------------------------------------------------------------------------------------

PROBE = Path(__file__).resolve().parents[1] / "docs" / "records" / "2026-12" / "growth_reading_2026-12-04_median_rule_probe.json"
FOLLOW_UP = RatioRule(1.25, "limit", "n_over_ratio")
GUARDED = RatioRule(1.25, "no_decrease", "n_over_ratio")
ADOPTED = RatioRule(1.25, "limit", "remove_to_limit")


def shared_factor_profiles(seed: int = 0) -> np.ndarray:
    """300 nodes x 100 independent columns plus three strong factors every node carries, with its own loadings."""
    generator = np.random.default_rng(seed)
    factors = np.linalg.qr(generator.standard_normal((100, 3)))[0].T
    return generator.standard_normal((300, 100)) + 3.0 * generator.standard_normal((300, 3)) @ factors * 10.0


def test_the_ratio_divides_the_median_squared_cosine_by_the_beta_median_of_independent_profiles():
    from scipy.stats import beta
    rows = np.array([[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 1.0, 1.0], [1.0, 1.0, 1.0]])
    unit = rows / np.linalg.norm(rows, axis=1, keepdims=True)
    squared = [(unit[i] @ unit[j]) ** 2 for i in range(4) for j in range(i + 1, 4)]
    assert unrelated_ratio(rows, 3) == pytest.approx(np.median(squared) / beta.median(0.5, 1.0))
    # a zero row has cosine 0 with every row rather than failing
    assert np.isfinite(unrelated_ratio(np.vstack([rows, np.zeros(3)]), 3))


def test_the_ratio_is_about_one_for_independent_profiles_and_counts_repeated_columns():
    generator = np.random.default_rng(0)
    assert unrelated_ratio(generator.standard_normal((300, 100)), 100) == pytest.approx(1.0, abs=0.05)
    repeated = np.tile(generator.standard_normal((300, 25)), (1, 4))  # 25 distinct columns, each four times
    assert 100 / unrelated_ratio(repeated, 100) == pytest.approx(25.0, rel=0.1)


def test_ratio_rule_decision_takes_each_branch():
    # within the threshold at R_0: nothing removed, (10) unchanged
    assert ratio_rule_decision([1.1, 0.9], 100, FOLLOW_UP) == {"removed": 0, "floor_columns": 100.0, "branch": "within_threshold"}
    # the first k at or below the threshold is removed, the floor at n
    assert ratio_rule_decision([5.0, 3.0, 1.25, 1.0], 100, FOLLOW_UP) == {"removed": 2, "floor_columns": 100.0, "branch": "removed"}
    # never reached: the follow-up removes nothing and uses n / R_0; (g) as adopted removes to the limit
    never = [4.0, 4.1, 4.2, 4.3]
    assert ratio_rule_decision(never, 100, FOLLOW_UP) == {"removed": 0, "floor_columns": 25.0, "branch": "fell_back_limit"}
    assert ratio_rule_decision(never, 100, ADOPTED) == {"removed": 3, "floor_columns": 100.0, "branch": "limit_reached"}
    # R rising before it falls: the limit test removes to the threshold, the no_decrease test falls back at the rise
    rising = [8.0, 9.0, 10.0, 1.0]
    assert ratio_rule_decision(rising, 100, FOLLOW_UP)["removed"] == 3
    assert ratio_rule_decision(rising, 100, GUARDED) == {"removed": 0, "floor_columns": 12.5, "branch": "fell_back_no_decrease"}
    # a step that leaves R equal counts as not lowering it
    assert ratio_rule_decision([3.0, 3.0, 1.0], 30, GUARDED)["branch"] == "fell_back_no_decrease"


def test_the_threshold_and_the_largest_removal_set_where_the_rule_stops():
    ratios = [3.0, 1.2, 1.1, 1.0]
    assert ratio_rule_decision(ratios, 50, RatioRule(1.25))["removed"] == 1
    assert ratio_rule_decision(ratios, 50, RatioRule(1.15))["removed"] == 2
    # only the first largest_removal removals are looked at, however many ratios were computed
    assert ratio_rule_decision(ratios, 50, RatioRule(1.15, largest_removal=1))["branch"] == "fell_back_limit"
    assert ratio_rule_decision(ratios, 50, RatioRule(1.15, "limit", "remove_to_limit", largest_removal=1))["removed"] == 1


def test_a_ratio_rule_is_one_of_the_settings_run():
    with pytest.raises(ValueError):
        RatioRule(1.25, "no_decrease", "remove_to_limit")  # (g) as adopted has no near-copy test
    with pytest.raises(ValueError):
        RatioRule(1.25, "nearest", "n_over_ratio")
    with pytest.raises(ValueError):
        RatioRule(0.9)
    names = [rule.name for rule in ratio_rules([1.25, 1.15], ["limit", "no_decrease"], [1.25], 12)]
    assert len(names) == len(set(names)) == 5
    assert names[-1] == "remove_to_limit, threshold 1.25"


def test_removal_takes_out_the_shared_factors_and_the_residual_is_orthogonal_to_what_is_removed():
    profiles = shared_factor_profiles()
    candidates = np.ones(len(profiles), dtype=bool)
    ratios, components = ratio_sequence(profiles, candidates, 12)
    assert len(ratios) == 13 and components.shape == (12, 100)
    assert ratios[0] > 10 and ratios[3] == pytest.approx(1.0, abs=0.05)
    for rule in (FOLLOW_UP, ADOPTED):
        assert ratio_rule_decision(ratios, 100, rule) == {"removed": 3, "floor_columns": 100.0, "branch": "removed"}
    residual = residual_profiles(profiles, components, 3)
    assert np.abs(residual @ components[:3].T).max() < 1e-9
    assert residual_profiles(profiles, components, 0) is profiles


def test_removal_does_not_lower_the_ratio_of_repeated_columns_and_the_follow_up_falls_back_to_n_over_r():
    generator = np.random.default_rng(1)
    repeated = np.tile(generator.standard_normal((300, 25)), (1, 4))
    ratios, _ = ratio_sequence(repeated, np.ones(300, dtype=bool), 12)
    assert min(ratios[1:]) > 1.25
    for rule in (FOLLOW_UP, GUARDED):
        decision = ratio_rule_decision(ratios, 100, rule)
        assert decision["removed"] == 0 and decision["branch"].startswith("fell_back")
        assert decision["floor_columns"] == pytest.approx(100 / ratios[0])
    assert ratio_rule_decision(ratios, 100, ADOPTED) == {"removed": 12, "floor_columns": 100.0, "branch": "limit_reached"}


def test_the_ratio_is_measured_on_the_candidates_only():
    profiles = shared_factor_profiles()
    candidates = np.zeros(len(profiles), dtype=bool)
    candidates[:150] = True
    profiles_changed = profiles.copy()
    profiles_changed[150:] = 1.0  # non-candidates made identical to each other: R on every node would rise
    assert ratio_sequence(profiles_changed, candidates, 4)[0] == pytest.approx(ratio_sequence(profiles, candidates, 4)[0])


def test_rules_that_decide_alike_share_one_growth_and_the_floor_follows_the_decision():
    world = first_world(0, 1.0, 30, 0.0, SMALL_GRAPH, PlantSettings())
    repeated, _ = copied_columns_world(0, 1.0, 40, 0.0, 4, SMALL_GRAPH, PlantSettings())
    for growth_world in (world, repeated):
        grown, decisions, ratios = grow_ratio_rule_arms(growth_world, ["local_peaks", "every_node"], [FOLLOW_UP, GUARDED, ADOPTED])
        candidates = int(growth_world.candidates.sum())
        for name, decision in decisions.items():
            assert decision["floor_s2"] == pytest.approx(similarity_floor(candidates, decision["floor_columns"]))
            for seed_arm in ("local_peaks", "every_node"):
                modules, _ = grown[(seed_arm, name)]
                assert all(is_connected(module.members, growth_world.neighbours) for module in modules)
        for seed_arm in ("local_peaks", "every_node"):
            if decisions[FOLLOW_UP.name] == decisions[GUARDED.name]:
                assert grown[(seed_arm, FOLLOW_UP.name)] is grown[(seed_arm, GUARDED.name)]


def test_with_nothing_removed_and_the_floor_at_n_the_rule_grows_what_the_ruled_rule_grows():
    world = first_world(0, 1.0, 30, 0.0, SMALL_GRAPH, PlantSettings())
    rule = RatioRule(1000.0)  # R_0 is always within this threshold, so nothing is removed and the floor stays at n
    grown, decisions, _ = grow_ratio_rule_arms(world, ["local_peaks"], [rule])
    assert decisions[rule.name]["branch"] == "within_threshold"
    seeds = growth_seeds("local_peaks", world.profiles, world.neighbours, world.candidates)
    ruled, _ = grow_modules(world.profiles, world.neighbours, world.candidates, seeds, similarity_floor(120, 30))
    assert [module.members for module in grown[("local_peaks", rule.name)][0]] == [module.members for module in ruled]


def test_copied_columns_world_repeats_the_distinct_columns_of_the_same_world():
    repeated, distinct = copied_columns_world(1, 1.0, 40, 0.5, 4, SMALL_GRAPH, PlantSettings())
    plain = first_world(1, 1.0, 10, 0.5, SMALL_GRAPH, PlantSettings())
    assert np.array_equal(distinct.profiles, plain.profiles)
    assert np.array_equal(repeated.profiles, np.tile(plain.profiles, (1, 4)))
    assert all(np.array_equal(a, b) for a, b in zip(repeated.planted_members, plain.planted_members))
    with pytest.raises(ValueError):
        copied_columns_world(1, 1.0, 30, 0.5, 4, SMALL_GRAPH, PlantSettings())


def test_the_rule_reproduces_the_4_december_probe():
    # docs/records/2026-12/growth_reading_2026-12-04_median_rule_probe.json: R_0 ... R_12 and the removal and recovery
    # of its median_rule_125 (9.161 (g) as adopted) on two of its cheaper worlds, at its 600 nodes
    probe = {(run["seed"], run["noise"], run["columns"], run["column_correlation"]): run
             for run in json.loads(PROBE.read_text())["runs"]}
    for key in ((0, 1.0, 30, 0.0), (0, 1.0, 30, 0.5), (3, 0.5, 100, 0.9)):
        world = first_world(*key, WorldSettings(num_nodes=600), PlantSettings())
        grown, decisions, ratios = grow_ratio_rule_arms(world, ["local_peaks"], [ADOPTED])
        assert ratios == pytest.approx(probe[key]["ratios"], abs=1e-9)
        assert decisions[ADOPTED.name]["removed"] == probe[key]["removed"]["1.25"]
        measures = growth_measures(world, grown[("local_peaks", ADOPTED.name)][0])
        assert measures["planted_recovered"] == probe[key]["arms"]["median_rule_125"]["planted_recovered"]
        assert planted_mean(measures, "precision") == pytest.approx(probe[key]["arms"]["median_rule_125"]["precision"])


def test_the_rule_reproduces_the_4_december_near_copy_world():
    # docs/records/2026-12/growth_reading_2026-12-04_replicate_columns.txt, seed 0: 75 distinct columns repeated 4 times
    repeated, _ = copied_columns_world(0, 1.0, 300, 0.0, 4, WorldSettings(num_nodes=600), PlantSettings())
    grown, decisions, ratios = grow_ratio_rule_arms(repeated, ["local_peaks"], [FOLLOW_UP])
    assert round(ratios[0], 2) == 4.04 and round(300 / ratios[0], 1) == 74.2
    assert decisions[FOLLOW_UP.name]["branch"] == "fell_back_limit"
    measures = growth_measures(repeated, grown[("local_peaks", FOLLOW_UP.name)][0])
    assert (measures["planted_recovered"], measures["largest_module"], measures["spurious_of_two_or_more"]) == (8, 10, 0)
    assert planted_mean(measures, "precision") == pytest.approx(1.0)


def strip_seconds(run: dict) -> dict:
    return {key: value for key, value in run.items() if key not in ("seconds", "ratio_rule")}


def test_adding_the_ratio_rule_leaves_the_other_arms_unchanged():
    settings = PlantSettings(resamples=2, head_epochs=5)
    rules = ratio_rules([1.25], ["limit", "no_decrease"], [1.25], 12)
    first = (1, 0, 1.0, 30, 0.5, SMALL_GRAPH, settings, list(SEED_ARMS), list(FLOOR_ARMS), list(ADMISSION_ARMS))
    without, with_rule = run_first_world(first + ([], 1)), run_first_world(first + (rules, 1))
    assert strip_seconds(without) == strip_seconds(with_rule)
    assert without["ratio_rule"]["arms"] == [] and len(with_rule["ratio_rule"]["arms"]) == 2 * len(rules)
    assert len(with_rule["ratio_rule"]["resamples"]) == 2
    second = (2, 0, 2.0, 60, 60, SMALL_GRAPH, settings, list(SEED_ARMS), list(FLOOR_ARMS), list(PRUNING_ARMS))
    without, with_rule = run_second_world(second + ([],)), run_second_world(second + (rules,))
    assert strip_seconds(without) == strip_seconds(with_rule)
    arms = with_rule["ratio_rule"]["arms"]
    assert len(arms) == 2 * len(rules) and all(arm["connected"] and len(arm["auroc"]) == 8 for arm in arms)
    assert all(arm["random_groups"] == arm["modules"] for arm in arms)


# ---------------------------------------------------------------------------------------------------------------------
# A smoke run on a tiny grid
# ---------------------------------------------------------------------------------------------------------------------

def test_a_tiny_run_writes_the_page_and_the_json(tmp_path):
    markdown, json_path = tmp_path / "page.md", tmp_path / "page.json"
    main(["--seeds", "0", "--world1-noise", "1.0", "--world1-columns", "30", "--world1-correlations", "0", "0.5",
          "--world2-couplings", "1", "2", "--world2-training-sizes", "80", "--resamples", "2", "--head-epochs", "5",
          "--num-nodes", "120", "--test-perturbations", "60", "--workers", "1",
          "--markdown-output", str(markdown), "--json-output", str(json_path)])
    page = markdown.read_text()
    assert "do not edit by hand" in page.splitlines()[0]
    assert "Nothing here is measured on v5" in page
    for heading in ("What the run leaves out", "## Readings the session chose between", "## Choices the session made",
                    "## World 1", "## World 2", "### Seeds `local_peaks`, floor `n`", "### Seeds `every_node`, floor `effective_n`"):
        assert heading in page
    record = json.loads(json_path.read_text())
    assert len(record["world1_runs"]) == 2 and len(record["world2_runs"]) == 2
    assert {(arm["seed_arm"], arm["floor_arm"], arm["pruning_arm"]) for arm in record["world2_runs"][0]["arms"]} == {
        (seed_arm, floor_arm, pruning_arm) for seed_arm in ("local_peaks", "every_node") for floor_arm in ("n", "effective_n")
        for pruning_arm in ("none", "description_length")}
    for run in record["world1_runs"] + record["world2_runs"]:
        assert all(arm["connected"] for arm in run["arms"])
    assert record["commit"] in record["stamp"] and record["date"] in record["stamp"]
    # the ratio rule (the follow-up of 9.161 (g)): its section, its proposals, the near-copy worlds and its records
    for heading in ("## The follow-up of 9.161 (g): the ratio rule as an arm of the check",
                    "### Proposals for the owner: the rule's open choices and the values run",
                    "### World 1: the rule's decisions", "### Near-copy columns, each column repeated 4 times: the rule's decisions",
                    "### World 2: the rule's decisions", "### World 2, ratio rule `n_over_ratio, test no_decrease, threshold 1.15`, seeds `every_node`",
                    "### Near-copy columns (4 copies), seeds `local_peaks`, the distinct columns alone"):
        assert heading in page
    names = [rule["name"] for rule in record["ratio_rule"]["rules"]]
    assert names == ["n_over_ratio, test limit, threshold 1.25", "n_over_ratio, test no_decrease, threshold 1.25",
                     "n_over_ratio, test limit, threshold 1.15", "n_over_ratio, test no_decrease, threshold 1.15",
                     "remove_to_limit, threshold 1.25"]
    assert len(record["world1_copy_runs"]) == 2 * 3  # two column correlations, three near-copy column counts
    for run in record["world1_runs"] + record["world1_copy_runs"] + record["world2_runs"]:
        assert set(run["ratio_rule"]["decisions"]) == set(names)
        assert {(arm["seed_arm"], arm["rule"]) for arm in run["ratio_rule"]["arms"]} == {
            (seed_arm, name) for seed_arm in ("local_peaks", "every_node") for name in names}
        assert all(arm["connected"] for arm in run["ratio_rule"]["arms"])
        assert len(run["ratio_rule"]["resamples"]) == 2
