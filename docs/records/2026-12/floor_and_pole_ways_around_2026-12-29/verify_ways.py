"""Numerical checks of the ways around the floor and pole problem. Every number here is a test value, not sourced."""
import math, random
random.seed(20261229)

def activating_edge(deviation, free_fraction):
    """9.81 note (2): f(x) = e x / (1 + (1 - e) x), e = K / (K + S0), the free fraction at rest."""
    return free_fraction * deviation / (1.0 + (1.0 - free_fraction) * deviation)

def inhibiting_edge(deviation, occupied_fraction):
    """One-site inhibition as a deviation: (1 + rho) / (1 + rho (1 + x)) - 1 = -e_i x / (1 + e_i x), e_i = S0 / (S0 + K)."""
    return -occupied_fraction * deviation / (1.0 + occupied_fraction * deviation)

print("V1. The inhibiting edge's own law, from the binding isotherm")
for resting_level, inhibition_constant in ((1.0, 5.0), (1.0, 1.0), (4.0, 1.0)):
    rho = resting_level / inhibition_constant
    occupied = rho / (1.0 + rho)
    factor = lambda x: (1.0 + rho) / (1.0 + rho * (1.0 + x))
    worst = max(abs((factor(x) - 1.0) - inhibiting_edge(x, occupied)) for x in (-1.0, -0.5, 0.0, 0.7, 3.0, 50.0, 1e6))
    step = 1e-6
    numeric_slope = (inhibiting_edge(step, occupied) - inhibiting_edge(-step, occupied)) / (2 * step)
    log_level = math.log(resting_level)
    activity = lambda level: 1.0 / (1.0 + level / inhibition_constant)
    elasticity = (math.log(activity(math.exp(log_level + step))) - math.log(activity(math.exp(log_level - step)))) / (2 * step)
    print(f"  S0/K={rho:4.2f}: e_i={occupied:.4f}; identity error {worst:.1e}; at x=-1: {inhibiting_edge(-1.0, occupied):+.4f} (= rho {rho:.4f}); "
          f"x->inf: {inhibiting_edge(1e12, occupied):+.6f}; pole at x={-1.0/occupied:+.3f}; rest slope {numeric_slope:+.6f} vs -e_i {-occupied:+.6f}; "
          f"d ln(activity)/d ln(inhibitor) at rest {elasticity:+.6f}")

print("\nV2. Note (2)'s formula with a minus sign is a different function, and breaks the floor")
resting_level, inhibition_constant = 1.0, 5.0
free = inhibition_constant / (inhibition_constant + resting_level)
occupied = resting_level / (inhibition_constant + resting_level)
for deviation in (0.0, 1.0, 4.0, 20.0, 1e6):
    print(f"  x={deviation:>9.1f}: -f_e(x) with e=K/(K+S0)={free:.3f} -> {-activating_edge(deviation, free):+9.4f}   own law with e_i={occupied:.3f} -> {inhibiting_edge(deviation, occupied):+9.4f}")
print(f"  rest slopes: {-free:+.4f} against {-occupied:+.4f}; the two agree only at S0 = K")

print("\nV3. Is the floor kept from rest? 2,000 random networks, 60 nodes, plain and damped rounds, seed entered as a factor")
def build_network(node_count):
    network = []
    for node in range(node_count):
        in_edges = []
        for _ in range(random.randint(1, 6)):
            source = random.randrange(node_count)
            if random.random() < 0.35:
                in_edges.append(("inhibit", source, random.uniform(0.05, 0.95)))
            else:
                in_edges.append(("activate", source, random.uniform(0.05, 0.95)))
        operator = "product" if random.random() < 0.6 else "routes"
        shares = [random.random() for _ in in_edges]
        total = sum(shares)
        network.append((operator, in_edges, [share / total for share in shares]))
    return network

def by_type_round(state, network, seed_factor):
    updated = []
    for node, (operator, in_edges, shares) in enumerate(network):
        messages = [activating_edge(state[source], constant) if kind == "activate" else inhibiting_edge(state[source], constant)
                    for kind, source, constant in in_edges]
        if operator == "product":
            ratio = 1.0
            for message in messages:
                ratio *= 1.0 + message
        else:
            ratio = 1.0 + sum(share * message for share, message in zip(shares, messages))
        updated.append(seed_factor[node] * ratio - 1.0)
    return updated

def signed_sum_round(state, network, seed_addition):
    updated = []
    for node, (operator, in_edges, shares) in enumerate(network):
        total = 0.0
        for kind, source, constant in in_edges:
            message = activating_edge(state[source], constant)
            total += message if kind == "activate" else -message
        updated.append(total + seed_addition[node])
    return updated

lowest_by_type, lowest_signed, networks_signed_break, pole_crossings = 0.0, 0.0, 0, 0
for trial in range(2000):
    network = build_network(60)
    seeded = random.sample(range(60), 3)
    seed_factor = [1.0] * 60
    seed_addition = [0.0] * 60
    for node in seeded:
        change = random.choice((-1.0, -0.6, 0.8, 3.0))
        seed_factor[node] = 1.0 + change
        seed_addition[node] = change
    for damping in (1.0, 0.5):
        state = [0.0] * 60
        for _ in range(60):
            proposal = by_type_round(state, network, seed_factor)
            state = [(1 - damping) * old + damping * new for old, new in zip(state, proposal)]
            lowest_by_type = min(lowest_by_type, min(state))
    state = [0.0] * 60
    broke = False
    for _ in range(60):
        try:
            state = signed_sum_round(state, network, seed_addition)
        except ZeroDivisionError:
            pole_crossings += 1
            break
        if any(math.isnan(value) or abs(value) > 1e12 for value in state):
            pole_crossings += 1
            break
        if min(state) < -1.0 - 1e-9:
            broke = True
        lowest_signed = min(lowest_signed, min(state))
    networks_signed_break += broke
print(f"  operator by type (product or share-weighted routes, inhibitor on its own law): lowest state over all rounds {lowest_by_type:+.12f}")
print(f"  signed sum of the same edges, no divisor: {networks_signed_break} of 2000 networks go below -1; lowest finite state {lowest_signed:+.3e}; {pole_crossings} blow up past a pole")

print("\nV4. The inhibitor's own law is not enough by itself under a plain sum")
for inhibitor_count in (1, 2, 5):
    print(f"  {inhibitor_count} inhibitor(s) each raised 1000-fold, e_i=0.5: plain sum {sum(inhibiting_edge(999.0, 0.5) for _ in range(inhibitor_count)):+.4f}; "
          f"product {math.prod(1.0 + inhibiting_edge(999.0, 0.5) for _ in range(inhibitor_count)) - 1.0:+.6f}")

print("\nV5. An unsourced inhibiting edge: the linear edge against the factor with the same rest slope")
shared_gain = 0.8
for deviation in (0.1, 1.0, 4.0, 100.0):
    print(f"  x={deviation:>6.1f}: linear {-shared_gain * deviation:+9.3f}   factor with e_i = the gain {inhibiting_edge(deviation, shared_gain):+.4f}")

print("\nV6. The accelerator can leave the domain where the plain round cannot")
free_fraction, seed_change = 0.9, -0.95
def scalar_round(value):
    return (1.0 + seed_change) * (1.0 + activating_edge(activating_edge(value, free_fraction), free_fraction)) * 1.0 - 1.0 + 0.0 * value
first, second = 0.0, scalar_round(0.0)
third = scalar_round(second)
residual_first, residual_second = second - first, third - second
secant = second - residual_second * (second - first) / (residual_second - residual_first)
print(f"  rounds from rest: {first:+.4f}, {second:+.4f}, {third:+.4f} (all >= -1)")
print(f"  one secant (Anderson memory 1) step from the first two: {secant:+.4f}")
long_range = [-0.999 + 1e-3 * k for k in range(0, 2000)]
print(f"  the plain round maps every state in [-0.999, 1.0] to a state >= -1: {all(scalar_round(value) >= -1.0 for value in long_range)}")
print(f"  any damped step between two states >= -1 is >= -1 (a weighted mean): {all(((1 - a) * x + a * scalar_round(x)) >= -1.0 for x in long_range for a in (0.1, 0.5, 1.0))}")
