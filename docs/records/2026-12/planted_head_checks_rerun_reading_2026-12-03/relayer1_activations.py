"""One world of layer 1 in detail, from the two joint fits saved by `relayer1_scales.py`: how far each fit's module
activations are from the planted ones, the same after 2000 iterations (the cap of the run at commit 9fa9515), and the
profile gains at each start's activations, to see how far layer 1's counts turn on which start is read.

Run from the repository root: PYTHONPATH=. python <this file> <seed> <num_training> <saved fits .pt>"""
import json, math, sys
import numpy as np
import torch
from threadpoolctl import threadpool_limits

import experiments.run_planted_head_checks_rerun as rr
from relayer1_common import NEW_PATH, load

seed, size = int(sys.argv[1]), int(sys.argv[2])
fits = torch.load(sys.argv[3])
torch.set_num_threads(1)
with threadpool_limits(1):
    settings = rr.LinkRerunSettings()
    world_settings = rr.WorldSettings(modules_per_kind=rr.LinkCheckSettings.modules_per_kind)
    lw = rr.link_world(seed, 1200, size, world_settings, settings)
    train = slice(0, size)
    module_value = lw.world.planted_value[train].double()
    labels = lw.symptom_labels[train].double()
    K, S = lw.planted_strength.shape
    P = lw.planted_strength
    truth = {"scale": lw.true_scale.double(), "bias": lw.true_bias.double(), "links": torch.from_numpy(P).double(),
             "leak_cost": torch.full((S,), -math.log1p(-lw.leak), dtype=torch.float64)}
    base_rate = labels.mean(dim=0).clamp(1e-3, 1 - 1e-3)
    neutral = {"scale": torch.ones(K, dtype=torch.float64), "bias": torch.zeros(K, dtype=torch.float64),
               "links": torch.full((K, S), 0.3, dtype=torch.float64), "leak_cost": -torch.log1p(-base_rate)}
    short = {"from_truth, 2000 iterations": rr.joint_fit(module_value, labels, truth, iterations=2000),
             "from_neutral, 2000 iterations": rr.joint_fit(module_value, labels, neutral, iterations=2000)}
    allfits = {**{k + ', converged': v for k, v in fits.items()}, **short}
    true_act = lw.activation[train].double()
    planted_loss = float(rr.entry_loss(lw.symptom_probability[train].double(), labels))
    print('world', seed, 'size', size, 'planted loss %.2f' % planted_loss)
    acts = {}
    for name, f in allfits.items():
        a = torch.sigmoid(f['scale'] * module_value + f['bias'])
        acts[name] = a
        corr = np.array([np.corrcoef(a[:, k].numpy(), true_act[:, k].numpy())[0, 1] if a[:, k].std() > 0 else float('nan') for k in range(K)])
        steps = int((((a > 0.01) & (a < 0.99)).sum(0) < 0.1 * size).sum())
        print(f'{name:32s} loss minus planted %+.2f; modules whose activation is a step (under a tenth of the rows between 0.01 and 0.99): %d of %d; correlation with the planted activation per module: median %.2f, under 0.5 in %d, least %.2f; mean absolute difference from the planted activation %.3f' % (
            f['loss'] - planted_loss, steps, K, np.nanmedian(corr), int((corr < 0.5).sum()), np.nanmin(corr), float((a - true_act).abs().mean())))
        print('      per module correlation:', np.round(corr, 2).tolist())
    labels_np = labels.numpy()
    rows = [rr.observed_rows(labels_np[:, s]) for s in range(S)]
    G = {}
    for name, f in allfits.items():
        G[name] = rr.profile_gains(acts[name].numpy(), rows, f['links'].numpy(), f['leak_cost'].numpy())[0]
    G['planted activations'] = rr.profile_gains(true_act.numpy(), rows, P.astype(float), np.full(S, -math.log1p(-lw.leak)))[0]
    _, ST, _, _ = load(NEW_PATH)
    rec = [r for r in ST if r['seed'] == seed and r['num_training'] == size][0]
    page = np.array(rec['gains'])
    best = min(fits, key=lambda k: fits[k]['loss']) + ', converged'
    print('the page reads', best, '; greatest absolute difference of its gains from the JSON\'s: %.4f' % np.abs(G[best] - page).max())
    for name, g in G.items():
        ch = np.sort(g[P == 0])[::-1]
        out = f'{name:32s} best chance gain %.2f; unplanted over 1 nat %d' % (ch[0], (g[P == 0] > 1).sum())
        for t, tn in ((0.5 * math.log(size), 'half ln n'), (math.log(192), 'ln 192')):
            out += ' | %s: 0.9 kept %d of %d, 0.3 kept %d of %d, chance %d' % (tn, ((g > t) & (P == 0.9)).sum(), (P == 0.9).sum(), ((g > t) & (P == 0.3)).sum(), (P == 0.3).sum(), ((g > t) & (P == 0)).sum())
        out += ' | above every chance link: 0.9 %d, 0.3 %d' % (((g > ch[0]) & (P == 0.9)).sum(), ((g > ch[0]) & (P == 0.3)).sum())
        print(out)
    a, b = [k for k in G if k.endswith('converged')]
    d = G[a] - G[b]
    print('gains at the two converged starts: correlation %.3f; differ by over 1 nat on %d of 192 links (planted %d), over 2 nats on %d; the sets over ln 192 differ in %d links, over half ln n in %d' % (
        np.corrcoef(G[a].ravel(), G[b].ravel())[0, 1], (abs(d) > 1).sum(), ((abs(d) > 1) & (P > 0)).sum(), (abs(d) > 2).sum(),
        ((G[a] > math.log(192)) != (G[b] > math.log(192))).sum(), ((G[a] > 0.5 * math.log(size)) != (G[b] > 0.5 * math.log(size))).sum()))
