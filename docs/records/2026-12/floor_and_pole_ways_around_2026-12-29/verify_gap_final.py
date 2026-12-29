"""For trials where the plain round settles: do the two forms of one model end at the same state? Test values only."""
import math, random, sys
sys.path.insert(0, "/tmp/claude-0/s/913315976081/scratchpad/floor_ways")
from verify_ratio_lib import build_network, ratio_round, deviation_round
random.seed(20261229)
settled, same_end, different_end, deviation_not_finite = 0, 0, 0, 0
worst_final, worst_transient_then_same = 0.0, 0.0
examples = []
for trial in range(2000):
    network = build_network(60)
    seed_factor = [1.0] * 60
    for node in random.sample(range(60), 3):
        seed_factor[node] = 1.0 + random.choice((-1.0, -0.6, 0.8, 3.0))
    ratios, state = [1.0] * 60, [0.0] * 60
    transient = 0.0
    first_below = None
    for round_index in range(400):
        new_ratios = ratio_round(ratios, network, seed_factor)
        residual = max(abs(new - old) / (1.0 + abs(old)) for new, old in zip(new_ratios, ratios))
        ratios = new_ratios
        state = deviation_round(state, network, seed_factor)
        if first_below is None and min(state) < -1.0:
            first_below = (round_index, min(state) + 1.0)
        if all(math.isfinite(h) for h in state):
            transient = max(transient, max(abs((q - 1.0) - h) for q, h in zip(ratios, state)))
    if residual >= 1e-10:
        continue
    settled += 1
    if not all(math.isfinite(h) for h in state):
        deviation_not_finite += 1
        continue
    final_gap = max(abs((q - 1.0) - h) for q, h in zip(ratios, state))
    worst_final = max(worst_final, final_gap)
    if final_gap < 1e-6:
        same_end += 1
        worst_transient_then_same = max(worst_transient_then_same, transient)
    else:
        different_end += 1
        if len(examples) < 3:
            examples.append((trial, final_gap, first_below))
print(f"settled trials: {settled}")
print(f"  both forms end at the same state (within 1e-6): {same_end}; largest transient difference among those: {worst_transient_then_same:.3e}")
print(f"  the forms end at DIFFERENT states: {different_end}; largest final difference {worst_final:.3e}; deviation run not finite: {deviation_not_finite}")
for trial, gap, first_below in examples:
    print(f"    trial {trial}: final difference {gap:.3e}; deviation run first below -1 at round {first_below[0]} by {first_below[1]:.2e}" if first_below else f"    trial {trial}: final difference {gap:.3e}; never below -1")
