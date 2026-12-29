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

lowest_ratio, lowest_deviation, negative_ratio_states, largest_gap = math.inf, math.inf, 0, 0.0
extrapolations, extrapolations_outside, guarded_outside_evaluations = 0, 0, 0
for trial in range(2000):
    network = build_network(60)
    seed_factor = [1.0] * 60
    for node in random.sample(range(60), 3):
        seed_factor[node] = 1.0 + random.choice((-1.0, -0.6, 0.8, 3.0))
    ratios, state = [1.0] * 60, [0.0] * 60
    previous_ratios, previous_residual = None, None
    for _ in range(60):
        proposal = ratio_round(ratios, network, seed_factor)
        residual = [new - old for new, old in zip(proposal, ratios)]
        if previous_residual is not None:
            difference = [r - p for r, p in zip(residual, previous_residual)]
            norm = sum(d * d for d in difference)
            if norm > 1e-30:
                mixing = sum(r * d for r, d in zip(residual, difference)) / norm
                accelerated = [new - mixing * (new - old_new) for new, old_new in zip(proposal, previous_proposal)]
                extrapolations += 1
                if min(accelerated) < 0.0:
                    extrapolations_outside += 1
                # the guard: an accelerated step with any negative ratio is rejected and the plain round taken
        previous_residual, previous_proposal = residual, proposal
        ratios = proposal
        lowest_ratio = min(lowest_ratio, min(ratios))
        negative_ratio_states += sum(value < 0.0 for value in ratios)
        state = deviation_round(state, network, seed_factor)
        lowest_deviation = min(lowest_deviation, min(state))
        largest_gap = max(largest_gap, max(abs((q - 1.0) - h) for q, h in zip(ratios, state) if abs(h) < 1e6))
print(f"ratio coordinates:     lowest ratio over all rounds {lowest_ratio!r}; states below zero: {negative_ratio_states}")
print(f"deviation coordinates: lowest state over all rounds {lowest_deviation!r} (the floor is -1.0)")
print(f"largest difference between the two runs of the same model: {largest_gap:.3e}")
print(f"one-step accelerated (Anderson memory 1) proposals: {extrapolations}; with a component below zero: {extrapolations_outside} "
      f"({100.0 * extrapolations_outside / max(extrapolations, 1):.2f}%)")
print("where the deviation form loses the floor: 1 + (1 - e) x at x = -1 is computed as 1 - (1 - e), not as e")
for free_fraction in (0.05, 0.1, 0.3):
    computed = 1.0 + (1.0 - free_fraction) * -1.0
    print(f"  e={free_fraction}: computed denominator {computed!r}; f(-1) = {(-free_fraction) / computed!r}; slope of f at the floor 1/e = {1.0 / free_fraction:.1f}")
