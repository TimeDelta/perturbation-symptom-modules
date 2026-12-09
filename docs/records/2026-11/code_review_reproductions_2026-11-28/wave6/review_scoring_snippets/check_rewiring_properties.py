import numpy as np
from collections import Counter
from mechanistic_pathway_learning.evaluation.negative_controls import (fast_degree_preserving_rewiring, reciprocated_relations,
    degree_preserving_rewiring, rewire_walk_graph)
rng = np.random.default_rng(0)
problems = []
for trial in range(40):
    num_nodes = rng.integers(8, 40)
    # relation 0 directed, relation 1 undirected stored both ways, relation 2 fixed
    directed = {(int(a), int(b)) for a, b in rng.integers(0, num_nodes, size=(rng.integers(5, 60), 2)) if a != b}
    undirected = {tuple(sorted((int(a), int(b)))) for a, b in rng.integers(0, num_nodes, size=(rng.integers(5, 60), 2)) if a != b}
    one_way_in_undirected = {(int(a), int(b)) for a, b in rng.integers(0, num_nodes, size=(3, 2)) if a != b and tuple(sorted((int(a), int(b)))) not in undirected}
    edges, relation = [], []
    for e in directed: edges.append(e); relation.append(0)
    for a, b in undirected: edges += [(a, b), (b, a)]; relation += [1, 1]
    for e in one_way_in_undirected: edges.append(e); relation.append(1)
    for e in list(directed)[:3]: edges.append(e); relation.append(2)
    edge_index = np.array(edges).T; relation = np.array(relation)
    rewired = fast_degree_preserving_rewiring(edge_index, relation, num_swaps_per_edge=20, random_seed=trial, draws_per_batch=97,
                                              undirected_relations=[1], fixed_relations=[2])
    for r in (0, 1, 2):
        before, after = edge_index[:, relation == r], rewired[:, relation == r]
        if Counter(before[0].tolist()) != Counter(after[0].tolist()) or Counter(before[1].tolist()) != Counter(after[1].tolist()):
            problems.append((trial, r, "degree changed"))
        pairs = list(zip(after[0].tolist(), after[1].tolist()))
        if len(set(pairs)) != len(pairs): problems.append((trial, r, "duplicate edge"))
        if any(a == b for a, b in pairs): problems.append((trial, r, "self loop"))
    if not (rewired[:, relation == 2] == edge_index[:, relation == 2]).all(): problems.append((trial, 2, "fixed moved"))
    after1 = set(zip(rewired[0, relation == 1].tolist(), rewired[1, relation == 1].tolist()))
    reciprocal_before = sum((b, a) in set(zip(edge_index[0, relation == 1].tolist(), edge_index[1, relation == 1].tolist())) for a, b in zip(edge_index[0, relation == 1].tolist(), edge_index[1, relation == 1].tolist()))
    reciprocal_after = sum((b, a) in after1 for a, b in after1)
    if reciprocal_after < reciprocal_before: problems.append((trial, 1, f"reciprocity {reciprocal_before}->{reciprocal_after}"))
    walk = rewire_walk_graph(num_nodes, edge_index[0], edge_index[1], num_swaps_per_edge=20, random_seed=trial)
    real = rewire_walk_graph(num_nodes, edge_index[0], edge_index[1], num_swaps_per_edge=0)
    def neighbours(p):
        c = Counter()
        for a, b in p.T.tolist():
            c[a] += 1
            if a != b: c[b] += 1
        return c
    if neighbours(walk) != neighbours(real): problems.append((trial, "walk", "neighbour count changed"))
    if len({tuple(sorted(x)) for x in walk.T.tolist()}) != walk.shape[1]: problems.append((trial, "walk", "duplicate pair"))
print("problems:", problems[:10], "of", len(problems))
