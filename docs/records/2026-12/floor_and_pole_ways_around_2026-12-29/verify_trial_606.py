"""Trial 606: the one settled test network where the deviation and ratio forms of one model end apart. Test values only."""
import math, random, sys
sys.path.insert(0, "/tmp/claude-0/s/913315976081/scratchpad/floor_ways")
from verify_ratio_lib import build_network, ratio_round, deviation_round
random.seed(20261229)
for trial in range(607):
    network = build_network(60)
    seed_factor = [1.0] * 60
    for node in random.sample(range(60), 3):
        seed_factor[node] = 1.0 + random.choice((-1.0, -0.6, 0.8, 3.0))
ratios, state = [1.0] * 60, [0.0] * 60
for round_index in range(400):
    ratios = ratio_round(ratios, network, seed_factor)
    state = deviation_round(state, network, seed_factor)
print(f"ratio form:     lowest ratio {min(ratios)!r}, highest {max(ratios):.4f}")
print(f"deviation form: lowest state {min(state)!r}, highest {max(state):.4f}; states below -1: {sum(h < -1.0 for h in state)}")
below = [(node, h) for node, h in enumerate(state) if h < -1.0]
print("  states below the floor at the end:", [(node, round(h, 6)) for node, h in below][:6])
as_ratios = [1.0 + h for h in state]
image = ratio_round(as_ratios, network, seed_factor)
print(f"is the deviation form's end state a steady state of the model on q >= 0?  it holds a negative ratio: {min(as_ratios) < 0.0}; "
      f"residual if pushed through the ratio round anyway: {max(abs(a - b) for a, b in zip(image, as_ratios)):.3e}")
differing = sorted(((abs((q - 1.0) - h), node) for node, (q, h) in enumerate(zip(ratios, state))), reverse=True)[:4]
print("  largest differences by node:", [(node, round(gap, 4), round(ratios[node] - 1.0, 4), round(state[node], 4)) for gap, node in differing])
