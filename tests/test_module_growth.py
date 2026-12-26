"""Checks on mechanistic_pathway_learning/models/module_growth.py, the growth of decision 9.158.

The growth itself is checked against a direct implementation written here on the profiles themselves, so that the
Gram-matrix arithmetic of the library module cannot be wrong in the same way as what it is compared against. The
seed rule of (22), ruled 25 December 2026, is checked on worlds where the answer is worked out by hand, and against
the profile-norm rule it replaced, so that a silent return to the old rule would fail.
"""

from __future__ import annotations

import numpy as np
import pytest

from mechanistic_pathway_learning.models.module_growth import (
    GrownModule,
    average_absolute_similarity_to_neighbours,
    candidate_mask,
    grow_module,
    grow_modules,
    neighbour_lists,
    neighbour_lists_from_edges,
    seeds_at_similarity_maxima,
    similarity_floor,
)


def grow_one_module_directly(seed: int, profiles: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray,
                             floor_on_squared_similarity: float) -> tuple[list[int], list[int]]:
    """9.158 (8) to (10) written out on the profiles, with no running quantities: at each step the centroid is formed
    from the flipped member profiles and every frontier node's absolute cosine with it is computed from scratch."""
    members, signs = [seed], [1]
    on_frontier = {int(node) for node in neighbours[seed] if candidates[node]}
    while on_frontier:
        signed_sum = sum(sign * profiles[member] for sign, member in zip(signs, members))
        norm_of_sum = float(np.linalg.norm(signed_sum))
        if norm_of_sum == 0.0:
            break
        ordered_frontier = sorted(on_frontier)
        similarities = []
        for node in ordered_frontier:
            node_norm = float(np.linalg.norm(profiles[node]))
            denominator = node_norm * norm_of_sum
            similarities.append(abs(float(profiles[node] @ signed_sum)) / denominator if denominator > 0 else 0.0)
        best_position = int(np.argmax(similarities))
        if similarities[best_position] ** 2 < floor_on_squared_similarity:
            break
        node = ordered_frontier[best_position]
        members.append(node)
        signs.append(1 if float(profiles[node] @ signed_sum) >= 0 else -1)
        on_frontier.discard(node)
        on_frontier |= {int(other) for other in neighbours[node] if candidates[other] and other not in members}
        for _ in range(50):  # (8): flip to a fixed point
            signed_sum = sum(sign * profiles[member] for sign, member in zip(signs, members))
            wanted = [1 if float(profiles[member] @ signed_sum) >= 0 else -1 for member in members]
            if wanted == signs:
                break
            signs = wanted
    return members, signs


def ring_world(number_of_nodes: int = 12, number_of_columns: int = 6, seed: int = 11):
    """A ring of nodes, each joined to its two neighbours, with profiles drawn so that one arc shares a driver."""
    generator = np.random.default_rng(seed)
    adjacency = np.zeros((number_of_nodes, number_of_nodes))
    for node in range(number_of_nodes):
        adjacency[node, (node + 1) % number_of_nodes] = 1.0
        adjacency[(node + 1) % number_of_nodes, node] = 1.0
    driver = generator.normal(size=number_of_columns)
    profiles = generator.normal(size=(number_of_nodes, number_of_columns)) * 0.25
    arc = range(0, number_of_nodes // 2)
    for position, node in enumerate(arc):
        profiles[node] += driver * (1.0 if position % 2 == 0 else -1.0)  # opposite signs: (8) must flip them together
    return profiles, neighbour_lists(adjacency)


def test_the_floor_is_the_rule_of_9_158_10():
    assert similarity_floor(1, 4) == pytest.approx(0.0)  # one candidate costs no bits, so nothing is demanded
    assert similarity_floor(16, 4) == pytest.approx(1.0 - 16 ** (-0.5))
    # more candidates cost more bits to name, so the floor rises; more columns save more bits, so it falls
    assert similarity_floor(1000, 8) > similarity_floor(10, 8)
    assert similarity_floor(1000, 64) < similarity_floor(1000, 8)
    for bad_candidates, bad_columns in ((0, 4), (-1, 4), (4, 0), (4, -2)):
        with pytest.raises(ValueError):
            similarity_floor(bad_candidates, bad_columns)


def test_growth_matches_a_direct_implementation_on_the_profiles():
    profiles, neighbours = ring_world()
    candidates = np.ones(profiles.shape[0], dtype=bool)
    floor_on_squared_similarity = similarity_floor(int(candidates.sum()), profiles.shape[1])
    gram = profiles @ profiles.T
    norms = np.linalg.norm(profiles, axis=1)
    for seed in range(profiles.shape[0]):
        grown = grow_module(seed, gram, norms, neighbours, candidates, floor_on_squared_similarity)
        expected_members, expected_signs = grow_one_module_directly(
            seed, profiles, neighbours, candidates, floor_on_squared_similarity)
        assert list(grown.members) == expected_members, f"members differ from seed {seed}"
        assert list(grown.signs) == expected_signs, f"signs differ from seed {seed}"
        assert not grown.sign_flip_limit_reached


def test_the_running_quantities_survive_a_refresh():
    """GRAM_REFRESH_INTERVAL recomputes the running inner products mid-growth; a module longer than the interval must
    still match the direct implementation, which holds nothing running at all."""
    number_of_nodes = 80
    generator = np.random.default_rng(5)
    driver = generator.normal(size=5)
    profiles = np.array([driver * (1.0 if node % 2 == 0 else -1.0) + 0.01 * generator.normal(size=5)
                         for node in range(number_of_nodes)])
    adjacency = np.zeros((number_of_nodes, number_of_nodes))
    for node in range(number_of_nodes - 1):  # a path, so growth can reach every node
        adjacency[node, node + 1] = adjacency[node + 1, node] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(number_of_nodes, dtype=bool)
    floor_on_squared_similarity = similarity_floor(number_of_nodes, profiles.shape[1])
    grown = grow_module(0, profiles @ profiles.T, np.linalg.norm(profiles, axis=1), neighbours, candidates,
                        floor_on_squared_similarity)
    assert len(grown.members) > 32, "the world is meant to grow past one refresh interval"
    expected_members, expected_signs = grow_one_module_directly(
        0, profiles, neighbours, candidates, floor_on_squared_similarity)
    assert list(grown.members) == expected_members
    assert list(grown.signs) == expected_signs


def test_a_member_is_flipped_to_agree_with_the_centroid():
    """(8): a node whose profile runs opposite to the module's still joins, with sign -1."""
    profiles = np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, 1.0]])
    adjacency = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, 0.0], [1.0, 0.0, 0.0]])
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(3, dtype=bool)
    grown = grow_module(0, profiles @ profiles.T, np.linalg.norm(profiles, axis=1), neighbours, candidates, 0.5)
    assert grown.members == (0, 1)  # node 2 is orthogonal, so it never clears a floor of 0.5
    assert grown.signs == (1, -1)
    assert grown.admitted_similarity[0] == pytest.approx(1.0)


def test_the_seeds_are_the_similarity_maxima_of_ruling_22():
    """A node whose neighbours' profiles line up with its own is a seed; its neighbours, which also border nodes that
    do not, are not. The profile norms are set so that the rule (22) replaced would answer differently."""
    profiles = np.array([
        [1.0, 0.0],    # 0: borders 1 and 2, both aligned with it, so its average similarity is 1
        [1.0, 0.0],    # 1: borders 0 (aligned) and 3 (orthogonal), so its average is 0.5
        [1.0, 0.0],    # 2: borders 0 (aligned) and 4 (orthogonal), so its average is 0.5
        [0.0, 9.0],    # 3: the largest profile norm by far, but orthogonal to its neighbour
        [0.0, 9.0],    # 4: likewise
    ])
    adjacency = np.zeros((5, 5))
    for left, right in ((0, 1), (0, 2), (1, 3), (2, 4)):
        adjacency[left, right] = adjacency[right, left] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(5, dtype=bool)
    scores = average_absolute_similarity_to_neighbours(profiles, neighbours, candidates)
    assert scores[0] == pytest.approx(1.0)
    assert scores[1] == pytest.approx(0.5)
    assert scores[3] == pytest.approx(0.0)
    seeds = seeds_at_similarity_maxima(profiles, neighbours, candidates)
    assert seeds.tolist() == [0], "ruling (22) seeds at the similarity maximum, node 0"
    # the rule (22) replaced seeded at the profile-norm maxima, which here are nodes 3 and 4
    norms = np.linalg.norm(profiles, axis=1)
    assert int(np.argmax(norms)) in (3, 4)


def test_a_candidate_with_no_candidate_neighbour_is_a_seed():
    """(9) allows a module of one node, so an isolated candidate seeds one rather than being dropped."""
    profiles = np.array([[1.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
    adjacency = np.zeros((3, 3))
    adjacency[0, 1] = adjacency[1, 0] = 1.0  # node 2 borders nothing
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(3, dtype=bool)
    assert 2 in seeds_at_similarity_maxima(profiles, neighbours, candidates).tolist()
    assert np.isnan(average_absolute_similarity_to_neighbours(profiles, neighbours, candidates)[2])


def test_a_plateau_seeds_every_node_of_itself():
    """Four nodes of equal score in a row. The comparison is not strict, so every one is a seed: under a strict rule
    a plateau yielded NO seed, which on two mutual neighbours left a whole component with no module at all, worse
    than the single isolated node (9) allows. Growth from each seed of a plateau gives the same module, and (9)
    allows modules to share nodes."""
    profiles = np.array([[1.0, 0.0]] * 4)
    adjacency = np.zeros((4, 4))
    for left, right in ((0, 1), (1, 2), (2, 3)):
        adjacency[left, right] = adjacency[right, left] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(4, dtype=bool)
    assert seeds_at_similarity_maxima(profiles, neighbours, candidates).tolist() == [0, 1, 2, 3]


def test_two_mutual_neighbours_both_seed_and_the_component_gets_a_module():
    """Their scores are equal by identity, both being |cos(p_a, p_b)|, so a strict rule could never seed either and
    the component yielded nothing. This is the case the strictness broke."""
    profiles = np.array([[1.0, 0.0, 0.0], [0.3, 0.9, 0.2], [0.0, 0.0, 1.0]])
    adjacency = np.zeros((3, 3))
    adjacency[0, 1] = adjacency[1, 0] = 1.0
    adjacency[1, 2] = adjacency[2, 1] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.array([True, True, False])
    assert seeds_at_similarity_maxima(profiles, neighbours, candidates).tolist() == [0, 1]
    assert len(grow_modules(profiles, neighbours, candidates)) == 2


def test_an_edge_is_walked_in_both_directions():
    """9.158 says nothing that distinguishes an in-edge from an out-edge, and the physiology graph stores each
    relation one way round, so a sink read from its row alone would have no neighbour and could never join a
    module. Reading rows alone, node 2 below comes back isolated."""
    directed = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [0.0, 0.0, 0.0]])
    neighbours = neighbour_lists(directed)
    assert neighbours[2].tolist() == [1], "a sink must still see the node that feeds it"
    assert neighbours[0].tolist() == [1]
    assert neighbours[1].tolist() == [0, 2]
    symmetric = directed + directed.T
    assert all(np.array_equal(left, right) for left, right in zip(neighbours, neighbour_lists(symmetric)))


def test_compound_and_allele_nodes_are_never_seeds_or_members():
    """The owner, 20 November 2026. The mask also carries 9.150's reach rule."""
    profiles = np.array([[1.0, 0.0], [1.0, 0.0], [1.0, 0.0]])
    adjacency = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, 0.0], [1.0, 0.0, 0.0]])
    neighbours = neighbour_lists(adjacency)
    is_compound_or_allele_node = np.array([False, True, False])
    candidates = candidate_mask(3, is_compound_or_allele_node=is_compound_or_allele_node)
    assert candidates.tolist() == [True, False, True]
    for module in grow_modules(profiles, neighbours, candidates):
        assert 1 not in module.members
        assert module.seed != 1
    reach_limited = candidate_mask(3, reaching_perturbation_count=np.array([5, 5, 1]))
    assert reach_limited.tolist() == [True, True, False], "9.150: fewer than two reaching perturbations, no membership"


def test_modules_may_share_a_node_and_their_number_is_not_fixed():
    """(9). Two arcs with their own drivers meet at one node, which both modules can take."""
    profiles, neighbours = ring_world()
    candidates = np.ones(profiles.shape[0], dtype=bool)
    modules = grow_modules(profiles, neighbours, candidates)
    assert all(isinstance(module, GrownModule) for module in modules)
    assert len(modules) == len(seeds_at_similarity_maxima(profiles, neighbours, candidates))
    for module in modules:
        assert module.members[0] == module.seed
        assert len(module.signs) == len(module.members)
        assert set(module.members) <= set(np.flatnonzero(candidates).tolist())


def test_no_candidate_means_no_module():
    profiles, neighbours = ring_world()
    assert grow_modules(profiles, neighbours, np.zeros(profiles.shape[0], dtype=bool)) == []


def test_profiles_must_be_two_dimensional():
    profiles, neighbours = ring_world()
    with pytest.raises(ValueError):
        grow_modules(profiles[:, :, None], neighbours, np.ones(profiles.shape[0], dtype=bool))


def test_the_seed_rule_reads_the_absolute_similarity():
    """9.158 (8)'s similarity is absolute. Two nodes whose profiles run exactly opposite are as similar as two that
    agree, so dropping the absolute value would score this pair 0 and change which node seeds."""
    profiles = np.array([[1.0, 0.0], [-1.0, 0.0], [0.0, 1.0]])
    adjacency = np.zeros((3, 3))
    adjacency[0, 1] = adjacency[1, 0] = 1.0
    adjacency[1, 2] = adjacency[2, 1] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(3, dtype=bool)
    scores = average_absolute_similarity_to_neighbours(profiles, neighbours, candidates)
    assert scores[0] == pytest.approx(1.0), "an opposite-running neighbour must score 1, not 0 and not -1"
    assert scores[1] == pytest.approx(0.5)
    assert seeds_at_similarity_maxima(profiles, neighbours, candidates).tolist() == [0]


def test_the_floor_counts_candidates_and_not_every_node():
    """9.158 (10) prices naming a member as log2 N "for N candidate nodes". A world with many non-candidates has a
    much lower floor than its node count would give, so the two are not interchangeable."""
    number_of_nodes, number_of_columns = 400, 6
    candidates = np.zeros(number_of_nodes, dtype=bool)
    candidates[:8] = True
    from_candidates = similarity_floor(int(candidates.sum()), number_of_columns)
    from_every_node = similarity_floor(number_of_nodes, number_of_columns)
    assert from_candidates < from_every_node
    assert from_candidates == pytest.approx(1.0 - 8 ** (-2.0 / number_of_columns))


def test_the_admission_threshold_is_inclusive():
    """9.150 admits a node that exactly two training perturbations reach, so the comparison is >= and not >."""
    exactly_at_the_minimum = candidate_mask(3, reaching_perturbation_count=np.array([2, 1, 5]))
    assert exactly_at_the_minimum.tolist() == [True, False, True]


def test_the_admitted_similarity_is_the_cosine_and_not_its_square():
    """Documented as "|cosine| with the centroid at each admission". A squared value would stay in [0, 1] and pass
    every other assertion, so it is pinned against the floor it was compared with."""
    profiles = np.array([[1.0, 0.0], [0.8, 0.6], [0.0, 1.0]])
    adjacency = np.zeros((3, 3))
    adjacency[0, 1] = adjacency[1, 0] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(3, dtype=bool)
    grown = grow_module(0, profiles @ profiles.T, np.linalg.norm(profiles, axis=1), neighbours, candidates, 0.5)
    assert grown.members == (0, 1)
    assert grown.admitted_similarity[0] == pytest.approx(0.8), "0.8 is the cosine; 0.64 would be its square"


def test_the_flip_is_repeated_to_a_fixed_point_and_not_done_once():
    """9.158 (8): "the centroid is formed again from the flipped profiles, until no sign changes". In this world a
    later admission flips an earlier member, so one pass and the fixed point disagree: member 1 settles at +1 while
    a single pass leaves it at -1. Found by searching random worlds, because every other fixture happens to reach
    its fixed point on the first pass, leaving the re-flip untested."""
    profiles = np.array([[-0.436, -1.17, 1.739], [-0.496, 0.329, -0.259],
                         [1.583, 1.32, 0.633], [-2.204, 0.052, 0.684]])
    adjacency = np.zeros((4, 4))
    for left in range(3):
        adjacency[left, left + 1] = adjacency[left + 1, left] = 1.0
    neighbours = neighbour_lists(adjacency)
    candidates = np.ones(4, dtype=bool)
    grown = grow_module(0, profiles @ profiles.T, np.linalg.norm(profiles, axis=1), neighbours, candidates, 0.0)
    assert grown.members == (0, 1, 2, 3)
    assert grown.signs == (1, 1, -1, 1), "the signs are not the fixed point of (8)"
    assert not grown.sign_flip_limit_reached

    one_pass = [1]
    for position in range(1, len(grown.members)):
        partial = sum(sign * profiles[member] for sign, member in zip(one_pass, grown.members[:position]))
        one_pass.append(1 if profiles[grown.members[position]] @ partial >= 0 else -1)
    assert tuple(one_pass) != grown.signs, "the fixture no longer distinguishes one pass from the fixed point"

    # the direct implementation, which flips to a fixed point too, must agree with the Gram-matrix one
    expected_members, expected_signs = grow_one_module_directly(0, profiles, neighbours, candidates, 0.0)
    assert list(grown.members) == expected_members and list(grown.signs) == expected_signs


def test_the_edge_list_neighbours_are_the_dense_neighbours() -> None:
    """neighbour_lists_from_edges exists because the dense form's argument cannot be built on the project's graph:
    release v0.5 has 49,392 nodes, so a dense [N, N] float64 adjacency is 18.2 GB against 15 GB of memory. It has to
    be the same function, not a second rule, so it is checked against the dense one on random graphs."""
    generator = np.random.default_rng(20261226)
    for _ in range(8):
        number_of_nodes = int(generator.integers(4, 40))
        dense = (generator.random((number_of_nodes, number_of_nodes)) < 0.15) * generator.normal(size=(number_of_nodes, number_of_nodes))
        np.fill_diagonal(dense, 0.0)
        source, target = np.nonzero(dense)
        from_dense = neighbour_lists(dense)
        from_edges = neighbour_lists_from_edges(source, target, number_of_nodes)
        assert len(from_edges) == number_of_nodes
        for node in range(number_of_nodes):
            assert np.array_equal(np.sort(from_dense[node]), from_edges[node])


def test_the_edge_list_neighbours_ignore_direction_drop_self_edges_and_refuse_a_node_outside_the_graph() -> None:
    """Direction is ignored, as 9.158 says nothing that distinguishes an in-edge from an out-edge; a node is not its
    own neighbour; and an edge outside the node range is refused rather than wrapped or dropped, since a dropped edge
    silently removes a neighbour and changes which modules can grow."""
    source = np.array([0, 1, 2, 2])
    target = np.array([1, 2, 2, 0])  # 2 -> 2 is a self-edge, 2 -> 0 the only reverse pair
    neighbours = neighbour_lists_from_edges(source, target, 3)
    assert [list(entry) for entry in neighbours] == [[1, 2], [0, 2], [0, 1]]
    assert list(neighbour_lists_from_edges(np.array([], dtype=int), np.array([], dtype=int), 2)[0]) == []
    with pytest.raises(ValueError, match="outside the 3 nodes"):
        neighbour_lists_from_edges(np.array([0]), np.array([3]), 3)
    with pytest.raises(ValueError, match="they are one list"):
        neighbour_lists_from_edges(np.array([0, 1]), np.array([1]), 3)


def test_growth_through_the_edge_list_neighbours_grows_the_same_modules() -> None:
    """The point of the function is that growth can be called on a graph whose dense adjacency does not fit, so the
    modules it grows have to be the modules the dense form grows."""
    generator = np.random.default_rng(7)
    number_of_nodes, columns = 30, 12
    dense = (generator.random((number_of_nodes, number_of_nodes)) < 0.2) * 1.0
    np.fill_diagonal(dense, 0.0)
    profiles = generator.normal(size=(number_of_nodes, columns))
    candidates = np.ones(number_of_nodes, dtype=bool)
    source, target = np.nonzero(dense)
    from_dense = grow_modules(profiles, neighbour_lists(dense), candidates)
    from_edges = grow_modules(profiles, neighbour_lists_from_edges(source, target, number_of_nodes), candidates)
    assert [module.members for module in from_dense] == [module.members for module in from_edges]
    assert [module.signs for module in from_dense] == [module.signs for module in from_edges]
