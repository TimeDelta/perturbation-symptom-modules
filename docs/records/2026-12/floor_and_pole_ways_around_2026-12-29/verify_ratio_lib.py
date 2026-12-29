"""The same by-type model carried as the ratio to rest q = 1 + h, and what an accelerator does. Test values only."""
import math, random
random.seed(20261229)

def activating_factor(ratio, free_fraction):
    """1 + f(x) in ratio coordinates: q / (e + (1 - e) q). No subtraction for q >= 0."""
    return ratio / (free_fraction + (1.0 - free_fraction) * ratio)

def inhibiting_factor(ratio, occupied_fraction):
    """(1 + rho) / (1 + rho q) = 1 / ((1 - e_i) + e_i q). No subtraction for q >= 0."""
    return 1.0 / ((1.0 - occupied_fraction) + occupied_fraction * ratio)

def build_network(node_count):
    network = []
    for node in range(node_count):
        in_edges = [("inhibit" if random.random() < 0.35 else "activate", random.randrange(node_count), random.uniform(0.05, 0.95))
                    for _ in range(random.randint(1, 6))]
        shares = [random.random() for _ in in_edges]
        total = sum(shares)
        network.append(("product" if random.random() < 0.6 else "routes", in_edges, [share / total for share in shares]))
    return network

def ratio_round(ratios, network, seed_factor):
    updated = []
    for node, (operator, in_edges, shares) in enumerate(network):
        factors = [activating_factor(ratios[source], constant) if kind == "activate" else inhibiting_factor(ratios[source], constant)
                   for kind, source, constant in in_edges]
        combined = math.prod(factors) if operator == "product" else sum(share * factor for share, factor in zip(shares, factors))
        updated.append(seed_factor[node] * combined)
    return updated

def deviation_round(state, network, seed_factor):
    updated = []
    for node, (operator, in_edges, shares) in enumerate(network):
        messages = [(c * state[s] / (1.0 + (1.0 - c) * state[s])) if kind == "activate" else (-c * state[s] / (1.0 + c * state[s]))
                    for kind, s, c in in_edges]
        ratio = math.prod(1.0 + m for m in messages) if operator == "product" else 1.0 + sum(sh * m for sh, m in zip(shares, messages))
        updated.append(seed_factor[node] * ratio - 1.0)
    return updated

