"""Review check (7 December 2026): spectral radius of the propagating matrix (planted gains) for world A, world B as
built and world B with its multipliers normalised to mean 1 within each relation."""
import sys
import numpy as np
import torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m

for seed in (0, 1, 2):
    world = m.make_world(seed); layout = m.layout_of(world)
    built = m.planted_world(world, layout, "B", seed)["edge_multiplier"]
    relation = torch.as_tensor(world.stated["relation"])
    normalised = built.clone()
    for r in relation.unique():
        normalised[relation == r] = built[relation == r] / built[relation == r].mean()
    entries = world.entries
    n = int(max(int(entries["target"].max()), int(entries["source"].max()))) + 1
    out = []
    for multiplier in (None, built, normalised):
        values = m.entry_values(world, layout, m.planted_gain(), multiplier, None)
        matrix = np.zeros((n, n))
        np.add.at(matrix, (entries["target"].numpy(), entries["source"].numpy()), values.detach().numpy())
        out.append(round(float(np.abs(np.linalg.eigvals(matrix)).max()), 3))
    print(seed, "spectral radius A / B built / B normalised", out, flush=True)
