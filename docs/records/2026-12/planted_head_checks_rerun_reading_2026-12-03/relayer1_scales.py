"""Repeats layer 1's two joint fits (from the truth, from the neutral start) for one world and training size, with
the script's own functions and nothing changed, to print what the page's JSON does not hold: each module's fitted
scale and bias, how many training rows its activation leaves strictly between 0.01 and 0.99, and the same for the
planted activation, beside the module's number cost from the JSON and its planted links.

Run from the repository root: PYTHONPATH=. python <this file> <seed> <num_training>"""
import json, math, sys
import numpy as np
import torch
from threadpoolctl import threadpool_limits

import experiments.run_planted_head_checks_rerun as rr
from relayer1_common import NEW_PATH, load

seed, size = int(sys.argv[1]), int(sys.argv[2])
torch.set_num_threads(1)
with threadpool_limits(1):
    settings = rr.LinkRerunSettings()
    world_settings = rr.WorldSettings(modules_per_kind=rr.LinkCheckSettings.modules_per_kind)
    lw = rr.link_world(seed, 1200, size, world_settings, settings)
    train = slice(0, size)
    module_value = lw.world.planted_value[train].double()
    labels = lw.symptom_labels[train].double()
    K, S = lw.planted_strength.shape
    truth = {"scale": lw.true_scale.double(), "bias": lw.true_bias.double(), "links": torch.from_numpy(lw.planted_strength).double(),
             "leak_cost": torch.full((S,), -math.log1p(-lw.leak), dtype=torch.float64)}
    base_rate = labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
    neutral = {"scale": torch.ones(K, dtype=torch.float64), "bias": torch.zeros(K, dtype=torch.float64),
               "links": torch.full((K, S), 0.3, dtype=torch.float64), "leak_cost": -torch.log1p(-base_rate)}
    fits = {"from_truth": rr.joint_fit(module_value, labels, truth), "from_neutral": rr.joint_fit(module_value, labels, neutral)}
_, ST, _, _ = load(NEW_PATH)
rec = [r for r in ST if r['seed'] == seed and r['num_training'] == size][0]
print('world', seed, 'size', size)
for name, f in fits.items():
    print(name, 'loss %.4f' % f['loss'], 'JSON loss %.4f' % rec['representability'][f'joint_fit_{name}_loss'], 'iterations', f['iterations'], f['stop'])
best = min(fits, key=lambda k: fits[k]['loss'])
print('the layer is read at', best)
true_act = torch.sigmoid(truth['scale'] * module_value + truth['bias'])
cost = rec['module_number_cost']['per_module_P_cancels']
P = np.array(rec['planted_strength'])
print('module | true scale, bias | fitted scale, bias (%s) | other start scale, bias | rows of %d with activation in (0.01, 0.99): truth, fit | rows active (>0.5): truth, fit | number cost | planted 0.9, 0.3 links | value sd' % (best, size))
other = [k for k in fits if k != best][0]
for k in range(K):
    f, o = fits[best], fits[other]
    a = torch.sigmoid(f['scale'][k] * module_value[:, k] + f['bias'][k])
    mid = lambda x: int(((x > 0.01) & (x < 0.99)).sum())
    print('%2d | %7.2f %8.2f | %9.2f %9.2f | %9.2f %9.2f | %4d %4d | %4d %4d | %8.2f | %d %d | %.3f' % (
        k, truth['scale'][k], truth['bias'][k], f['scale'][k], f['bias'][k], o['scale'][k], o['bias'][k],
        mid(true_act[:, k]), mid(a), int((true_act[:, k] > 0.5).sum()), int((a > 0.5).sum()), cost[k],
        int((P[k] == 0.9).sum()), int((P[k] == 0.3).sum()), float(module_value[:, k].std())))
torch.save({k: {kk: vv for kk, vv in v.items() if kk in ('scale', 'bias', 'links', 'leak_cost', 'loss')} for k, v in fits.items()},
           sys.argv[3] if len(sys.argv) > 3 else '/dev/null')
