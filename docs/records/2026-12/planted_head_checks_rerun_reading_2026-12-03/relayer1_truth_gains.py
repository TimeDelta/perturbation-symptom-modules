"""Profile gains of layer 1 computed at the planted activations (the module activations known, links and leaks
free), for every world and training size, with the script's own `profile_gains`. No joint fit is run. Writes the
gains to a JSON file for `relayer1_activations.py`.

Run from the repository root: PYTHONPATH=. python <this file> <output json> [seeds...]"""
import json, math, sys, time
import numpy as np
import torch
from threadpoolctl import threadpool_limits

import experiments.run_planted_head_checks_rerun as rr

out_path = sys.argv[1]
seeds = [int(s) for s in sys.argv[2:]] or list(range(10))
torch.set_num_threads(1)
out = {}
with threadpool_limits(1):
    settings = rr.LinkRerunSettings()
    world_settings = rr.WorldSettings(modules_per_kind=rr.LinkCheckSettings.modules_per_kind)
    for seed in seeds:
        for size in (300, 1200):
            started = time.time()
            lw = rr.link_world(seed, 1200, size, world_settings, settings)
            train = slice(0, size)
            labels = lw.symptom_labels[train].double().numpy()
            S = labels.shape[1]
            activation = lw.activation[train].double().numpy()
            gains, links, leak_costs, _ = rr.profile_gains(activation, [rr.observed_rows(labels[:, s]) for s in range(S)],
                                                           lw.planted_strength.astype(float), np.full(S, -math.log1p(-lw.leak)))
            out[f'{seed} {size}'] = {'gains': gains.round(4).tolist(), 'links': links.round(4).tolist(),
                                     'planted_strength': lw.planted_strength.tolist()}
            print(seed, size, 'seconds %.1f' % (time.time() - started), flush=True)
            json.dump(out, open(out_path, 'w'))
