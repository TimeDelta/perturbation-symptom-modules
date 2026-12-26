"""Module growth of decision 9.158: each epoch, modules grow from seeds along the graph's edges by the similarity of
the nodes' response profiles.

What it is for. 9.158 (adopted 30 November 2026, replacing 9.119's learned seed gates) rules that a module is no
longer a learned support over every node but a set grown each epoch from the nodes' response profiles: growth starts
at a seed and adds the most similar connected candidate one at a time until the floor of (10) stops it. Until this
module, no growth code existed outside experiments/run_planted_growth_check.py, which carries its own implementation
for the planted worlds of 9.161 and is left as it is; the confirmatory run needs growth on the real graph, so the
rules live here and the planted check keeps its own copy for the runs it has already reported. The independent
implementation these tests compare against is written out in tests/test_module_growth.py
(grow_one_module_directly), on the profiles themselves rather than on the Gram matrix; the planted check is not
imported there.

What is ruled, and where each rule comes from:

- (8) **Sign.** Similarity is the absolute cosine, and a member's profile is flipped to agree in sign with the
  module's centroid; the centroid is formed again from the flipped profiles until no sign changes. A module's own
  sign is kept from its match (9.159).
- (9) **Shape.** Modules may share nodes, a module may be one node, and their number is not fixed.
- (10) **The floor.** A candidate joins while s^2 >= 1 - N^(-2/n), for N candidates and n profile columns: the bits
  saved by naming it through the module reach the bits its name costs.
- (22) **The seeds**, ruled 25 December 2026: growth starts at the local maxima of a node's average absolute
  similarity, (8)'s, to its connected neighbours, "and not at the profile-norm maxima proposed on 30 November 2026"
  (the owner, 01:59Z: "Similarity maxima"). This module is where that ruling is first built:
  seeds_at_similarity_maxima implements it, and the profile-norm rule it replaced is not implemented here at all.
  experiments/run_planted_growth_check.py still carries the superseded rule as local_peak_seeds, under the arm name
  `local_peaks`, because its runs of 4 and 13 December 2026 were made with it and are reported as they were run.
- **Who may be a seed or a member.** Compound and allele nodes never are (the owner, 20 November 2026), and neither
  is a node that fewer than two training perturbations reach (9.150). Both are the caller's `candidates` mask, which
  candidate_mask builds.

What is not here. The pruning proposed on 30 November was dropped on 4 December 2026 (9.161 (h)): the modules are
what growth leaves. Removing the shared factors before growth (9.161 (g)) is the caller's step, on the profiles it
passes in; this module takes the profiles as given. Matching a module to the last epoch's, the attention that reads
it (9.158 (18), (19)) and the head are elsewhere.

Cost. The arithmetic runs on the Gram matrix of the profiles rather than on the profiles themselves, so one
admission costs O(N) and not O(m n): `running_inner_product` holds every node's inner product with the signed sum of
the members' profiles, which is m times the centroid and which the cosine does not see, and
`running_squared_norm` that sum's squared norm. Both are updated as a member joins or flips and recomputed from the
Gram matrix every GRAM_REFRESH_INTERVAL admissions so that rounding does not accumulate.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

MINIMUM_REACHING_PERTURBATIONS = 2  # 9.150: a node fewer than two training perturbations reach is never a member
SIGN_FLIP_PASS_LIMIT = 50  # (8)'s flip is repeated to a fixed point; a module that reaches this limit says so
GRAM_REFRESH_INTERVAL = 32  # the running inner products are recomputed from the Gram matrix this often
TIE_TOLERANCE = 1e-12  # two neighbours whose scores are equal by symmetry must both be able to seed


@dataclass(frozen=True)
class GrownModule:
    """One module as growth left it."""

    members: tuple[int, ...]  # in order of admission, the seed first
    signs: tuple[int, ...]  # +1 or -1 after the last flip of (8), aligned with members
    seed: int
    admitted_similarity: tuple[float, ...]  # |cosine| with the centroid at each admission after the seed
    sign_flip_limit_reached: bool


def similarity_floor(number_of_candidates: int, number_of_profile_columns: float) -> float:
    """The smallest s^2 at which a candidate joins, 9.158 (10): 1 - N^(-2/n), N candidates and n profile columns."""
    if number_of_candidates < 1 or number_of_profile_columns <= 0:
        raise ValueError("the floor needs at least one candidate and a positive number of profile columns")
    return 1.0 - number_of_candidates ** (-2.0 / number_of_profile_columns)


def neighbour_lists(adjacency: np.ndarray) -> list[np.ndarray]:
    """For each node, the nodes it shares an edge with, the direction and the gain ignored: growth walks the graph's
    edges, and 9.158 says nothing that distinguishes an in-edge from an out-edge.

    The adjacency is symmetrised, which is what "the direction ignored" requires and what the physiology graph
    needs: it stores each relation one way round, so 86 per cent of its ordered pairs have no reverse pair
    (release v0.5's graph_full, 38,488 of 272,012 measured 26 December 2026). Reading rows alone would give each
    node its out-edges only, and a sink - a reaction fed by catalysts, a gene read by a factor - would come back
    with no neighbour at all and could never join any module."""
    is_edge = (adjacency != 0)
    return [np.flatnonzero(row) for row in (is_edge | is_edge.T)]


def neighbour_lists_from_edges(edge_source: np.ndarray, edge_target: np.ndarray, number_of_nodes: int) -> list[np.ndarray]:
    """neighbour_lists from an edge list instead of a dense matrix, for a graph too large to hold one.

    **This is the only form that can be used on the project's own graph.** neighbour_lists above takes a dense
    [N, N] array, and release v0.5 has 49,392 nodes, so that array is 19.5 GB as float64 or 2.4 GB even as bool,
    against this container's 15 GB of memory: the caller cannot build the argument, let alone pass it. The encoder
    holds the edges as two index arrays (`bottleneck_edge_source` and `bottleneck_edge_target` of
    models/linear_response_encoder.py), which is what this takes.

    It is the same function as neighbour_lists, not a different rule: both ignore the direction and the gain, both
    symmetrise, and a test grows the same modules through each. An edge to or from a node outside [0, number_of_nodes)
    is refused rather than wrapped or dropped, since a silently dropped edge removes a neighbour and so changes which
    modules can grow. Self-edges are dropped: a node is not its own neighbour, and growth would otherwise offer a
    member to itself as a candidate.
    """
    source = np.asarray(edge_source).reshape(-1)
    target = np.asarray(edge_target).reshape(-1)
    if source.shape != target.shape:
        raise ValueError(f"edge_source holds {source.size} edges and edge_target {target.size}; they are one list")
    if number_of_nodes < 0:
        raise ValueError("number_of_nodes cannot be negative")
    if source.size:
        out_of_range = ((source < 0) | (source >= number_of_nodes) | (target < 0) | (target >= number_of_nodes))
        if out_of_range.any():
            first = int(np.flatnonzero(out_of_range)[0])
            raise ValueError(f"edge {first} runs between nodes {int(source[first])} and {int(target[first])}, "
                             f"outside the {number_of_nodes} nodes this graph has")
    keep = source != target  # a node is not its own neighbour
    both_ways_source = np.concatenate([source[keep], target[keep]])
    both_ways_target = np.concatenate([target[keep], source[keep]])
    order = np.argsort(both_ways_source, kind="stable")
    sorted_source, sorted_target = both_ways_source[order], both_ways_target[order]
    boundaries = np.searchsorted(sorted_source, np.arange(number_of_nodes + 1))
    return [np.unique(sorted_target[boundaries[node]:boundaries[node + 1]]) for node in range(number_of_nodes)]


def candidate_mask(number_of_nodes: int, reaching_perturbation_count: np.ndarray | None = None,
                   is_compound_or_allele_node: np.ndarray | None = None,
                   minimum_reaching_perturbations: int = MINIMUM_REACHING_PERTURBATIONS) -> np.ndarray:
    """[N] bool: the nodes that may be a seed or a member. A compound or allele node never may (the owner, 20
    November 2026) and neither may a node that fewer than `minimum_reaching_perturbations` training perturbations
    reach (9.150). `reaching_perturbation_count` None means the reach rule is not applied, which is for a world where
    every node is reached; on the real graph the caller passes the counts."""
    candidates = np.ones(number_of_nodes, dtype=bool)
    if reaching_perturbation_count is not None:
        candidates &= reaching_perturbation_count >= minimum_reaching_perturbations
    if is_compound_or_allele_node is not None:
        candidates &= ~is_compound_or_allele_node
    return candidates


def average_absolute_similarity_to_neighbours(profiles: np.ndarray, neighbours: list[np.ndarray],
                                              candidates: np.ndarray) -> np.ndarray:
    """[N]: for each candidate, the mean over its candidate neighbours of the absolute cosine between its profile and
    the neighbour's, which is (8)'s similarity. A candidate with no candidate neighbour, and every non-candidate,
    reads nan, so that it is never compared as a number; seeds_at_similarity_maxima treats the isolated candidate as
    a seed in its own right, as (9) allows a module of one node."""
    norms = np.linalg.norm(profiles, axis=1)
    scores = np.full(profiles.shape[0], np.nan)
    for node in np.flatnonzero(candidates):
        adjacent = neighbours[node]
        adjacent = adjacent[candidates[adjacent]]
        if adjacent.size == 0:
            continue
        denominator = norms[node] * norms[adjacent]
        # a profile of all zeros has no direction, so its cosine with anything is taken as 0 rather than undefined
        cosines = np.where(denominator > 0, np.abs(profiles[adjacent] @ profiles[node]) / np.where(denominator > 0, denominator, 1.0), 0.0)
        scores[node] = float(cosines.mean())
    return scores


def seeds_at_similarity_maxima(profiles: np.ndarray, neighbours: list[np.ndarray],
                               candidates: np.ndarray) -> np.ndarray:
    """9.158 (22), ruled 25 December 2026: the seeds are the local maxima of a node's average absolute similarity to
    its connected neighbours. A candidate is a seed when no candidate neighbour scores higher, within TIE_TOLERANCE;
    a candidate with no candidate neighbour is a seed on its own.

    **The comparison is not strict, and that is not a detail.** Under this rule ties are structural, not accidental:
    two candidates whose only candidate neighbour is each other have scores that are equal by identity, since both
    are |cos(p_a, p_b)|. A strict comparison gave such a pair no seed at all, and its whole component no module -
    worse treatment than the single isolated node (9) explicitly allows. The rule this one replaced compared profile
    norms (local_peak_seeds in experiments/run_planted_growth_check.py), which do not tie by symmetry, so strictness
    was harmless there and is not here. A plateau of equal scores therefore seeds every node of the plateau; growth
    from each is the same module, and (9) allows modules to share nodes."""
    scores = average_absolute_similarity_to_neighbours(profiles, neighbours, candidates)
    seeds = []
    for node in np.flatnonzero(candidates):
        adjacent = neighbours[node]
        adjacent = adjacent[candidates[adjacent]]
        if adjacent.size == 0:
            seeds.append(int(node))
            continue
        neighbour_scores = scores[adjacent]
        comparable = neighbour_scores[~np.isnan(neighbour_scores)]
        if np.isnan(scores[node]):
            continue
        if comparable.size == 0 or scores[node] >= comparable.max() - TIE_TOLERANCE:
            seeds.append(int(node))
    return np.asarray(seeds, dtype=int)


def grow_module(seed: int, gram: np.ndarray, norms: np.ndarray, neighbours: list[np.ndarray],
                candidates: np.ndarray, floor_on_squared_similarity: float) -> GrownModule:
    """One module grown from `seed` by 9.158 (8) to (10). See the module docstring for why the arithmetic runs on the
    Gram matrix. A tie in similarity goes to the lowest node index, since the frontier is held sorted."""
    number_of_nodes = gram.shape[0]
    is_member = np.zeros(number_of_nodes, dtype=bool)
    is_on_frontier = np.zeros(number_of_nodes, dtype=bool)
    members, admitted_similarity = [seed], []
    is_member[seed] = True
    signs = np.ones(1)
    running_inner_product = gram[:, seed].copy()
    running_squared_norm = float(gram[seed, seed])
    adjacent = neighbours[seed]
    is_on_frontier[adjacent[candidates[adjacent]]] = True
    sign_flip_limit_reached = False
    while True:
        frontier_nodes = np.flatnonzero(is_on_frontier)
        if frontier_nodes.size == 0 or running_squared_norm <= 0.0:
            break
        denominator = norms[frontier_nodes] * math.sqrt(running_squared_norm)
        similarity = np.where(denominator > 0,
                              np.abs(running_inner_product[frontier_nodes]) / np.where(denominator > 0, denominator, 1.0),
                              0.0)
        best = int(np.argmax(similarity))
        if similarity[best] ** 2 < floor_on_squared_similarity:
            break
        node = int(frontier_nodes[best])
        sign_of_new_member = 1.0 if running_inner_product[node] >= 0 else -1.0
        running_squared_norm += 2.0 * sign_of_new_member * running_inner_product[node] + gram[node, node]
        running_inner_product += sign_of_new_member * gram[:, node]
        members.append(node)
        admitted_similarity.append(float(similarity[best]))
        signs = np.append(signs, sign_of_new_member)
        is_member[node] = True
        is_on_frontier[node] = False
        adjacent = neighbours[node]
        is_on_frontier[adjacent[candidates[adjacent] & ~is_member[adjacent]]] = True
        member_index = np.asarray(members)
        # (8): every member flipped to agree with the centroid, the centroid formed again, until no sign changes
        for _ in range(SIGN_FLIP_PASS_LIMIT):
            wanted_signs = np.where(running_inner_product[member_index] >= 0, 1.0, -1.0)
            changed = wanted_signs != signs
            if not changed.any():
                break
            flipped, old_signs = member_index[changed], signs[changed]
            running_squared_norm += (-4.0 * float(old_signs @ running_inner_product[flipped])
                                     + 4.0 * float(old_signs @ gram[np.ix_(flipped, flipped)] @ old_signs))
            running_inner_product -= 2.0 * (gram[:, flipped] @ old_signs)
            signs = wanted_signs
        else:
            sign_flip_limit_reached = True
        if len(admitted_similarity) % GRAM_REFRESH_INTERVAL == 0:
            running_inner_product = gram[:, member_index] @ signs
            running_squared_norm = float(signs @ gram[np.ix_(member_index, member_index)] @ signs)
    return GrownModule(tuple(members), tuple(int(sign) for sign in signs), seed,
                       tuple(admitted_similarity), sign_flip_limit_reached)


def grow_modules(profiles: np.ndarray, neighbours: list[np.ndarray], candidates: np.ndarray,
                 seeds: np.ndarray | None = None) -> list[GrownModule]:
    """Every module of one epoch. Each module grows on its own from its seed (9), so a node may end up in several and
    the number of modules is whatever the seeds leave. `seeds` None takes the seeds of (22). The floor of (10) is
    computed once from the number of candidates and the number of profile columns, so every module of the epoch is
    judged against the same floor."""
    if profiles.ndim != 2:
        raise ValueError("profiles are [nodes, columns]")
    if seeds is None:
        seeds = seeds_at_similarity_maxima(profiles, neighbours, candidates)
    number_of_candidates = int(candidates.sum())
    if number_of_candidates == 0:
        return []
    floor_on_squared_similarity = similarity_floor(number_of_candidates, profiles.shape[1])
    gram = profiles @ profiles.T
    norms = np.linalg.norm(profiles, axis=1)
    return [grow_module(int(seed), gram, norms, neighbours, candidates, floor_on_squared_similarity)
            for seed in seeds]
