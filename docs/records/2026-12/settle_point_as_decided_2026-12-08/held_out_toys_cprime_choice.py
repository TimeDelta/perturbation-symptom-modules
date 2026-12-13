"""Which H toy C' (target split) ended at, per world, and the largest |NLL difference| over the grid."""
import numpy as np
import held_out_toys as T
grid = [0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 3.0, np.inf]
chosen, spread = [], []
for w in range(T.WORLDS):
    world = T.make_world(1000 + w, weak_into_targets=True, random_split=False)
    S = world["held_targets"]
    Xt = T.settle(world["G"], world["U"], S, 0.3)
    Y, prob = T.plant_labels(world, Xt, np.random.default_rng(5000 + w))
    nlls = {H: T.fit(T.settle(world["G"], world["U"], S, H), Y, world)[2] for H in grid}
    best = min(nlls, key=nlls.get)
    if abs(nlls[3.0] - nlls[best]) < 1e-3:
        best = 3.0
    chosen.append(best)
    spread.append(max(nlls.values()) - min(nlls.values()))
print("chosen H per world:", chosen)
print("max over worlds of (max - min training NLL over the grid):", max(spread), "nats; median", float(np.median(spread)))
