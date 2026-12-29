"""Why do the ratio and deviation runs of one model differ? Split the trials by whether the round settles. Test values only."""
import math, random, sys
sys.path.insert(0, "/tmp/claude-0/s/913315976081/scratchpad/floor_ways")
from verify_ratio_lib import build_network, ratio_round, deviation_round
random.seed(20261229)
settled_trials, unsettled_trials = 0, 0
gap_settled, gap_unsettled = 0.0, 0.0
below_floor_settled, below_floor_unsettled, lowest_settled = 0, 0, 0.0
for trial in range(2000):
    network = build_network(60)
    seed_factor = [1.0] * 60
    for node in random.sample(range(60), 3):
        seed_factor[node] = 1.0 + random.choice((-1.0, -0.6, 0.8, 3.0))
    ratios, state = [1.0] * 60, [0.0] * 60
    trial_gap, trial_below, trial_lowest = 0.0, False, 0.0
    for round_index in range(400):
        new_ratios = ratio_round(ratios, network, seed_factor)
        residual = max(abs(new - old) / (1.0 + abs(old)) for new, old in zip(new_ratios, ratios))
        ratios = new_ratios
        state = deviation_round(state, network, seed_factor)
        finite = [(q, h) for q, h in zip(ratios, state) if math.isfinite(h)]
        trial_gap = max(trial_gap, max(abs((q - 1.0) - h) for q, h in finite)) if finite else trial_gap
        if min(state) < -1.0:
            trial_below = True
            trial_lowest = min(trial_lowest, min(state))
    if residual < 1e-10:
        settled_trials += 1
        gap_settled = max(gap_settled, trial_gap)
        below_floor_settled += trial_below
        lowest_settled = min(lowest_settled, trial_lowest)
    else:
        unsettled_trials += 1
        gap_unsettled = max(gap_unsettled, trial_gap)
        below_floor_unsettled += trial_below
print(f"plain round settles (residual < 1e-10 after 400 rounds): {settled_trials} of 2000; does not: {unsettled_trials}")
print(f"settled trials:   largest difference between the two forms {gap_settled:.3e}; trials whose deviation run went below -1: {below_floor_settled}; lowest {lowest_settled!r}")
print(f"unsettled trials: largest difference between the two forms {gap_unsettled:.3e}; trials whose deviation run went below -1: {below_floor_unsettled}")
