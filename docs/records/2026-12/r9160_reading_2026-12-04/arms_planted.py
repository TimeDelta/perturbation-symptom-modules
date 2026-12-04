"""Every layer-1 price arm scored with the module activations held at the planted ones (links and leaks free): the
same scoring as `static_layer` of experiments/run_planted_head_checks_rerun.py, with the joint fit replaced by the
truth. Also stores, per world-size, the refit's fitted activation's correlation with the planted activation per
module (from fit_scale and fit_bias of layer1_refit_2026-12-03.json). No joint fit is run.

Run from the repository root: PYTHONPATH=. python <this file> <refit json> <output json>"""
import json, math, sys
import numpy as np
import torch
from threadpoolctl import threadpool_limits

import experiments.run_planted_head_checks_rerun as rr

refit = {(r['seed'], r['num_training']): r for r in json.load(open(sys.argv[1]))['runs']}
torch.set_num_threads(1)
out = {}
with threadpool_limits(1):
    settings = rr.LinkRerunSettings()
    world_settings = rr.WorldSettings(modules_per_kind=rr.LinkCheckSettings.modules_per_kind)
    for seed in range(10):
        for size in (300, 1200):
            lw = rr.link_world(seed, 1200, size, world_settings, settings)
            train = slice(0, size)
            labels = lw.symptom_labels[train].double()
            module_value = lw.world.planted_value[train].double()
            K, S = lw.planted_strength.shape
            activation = lw.activation[train].double()
            gains, free_links, leak_costs, log_likelihoods = rr.profile_gains(
                activation.numpy(), [rr.observed_rows(labels.numpy()[:, s]) for s in range(S)],
                lw.planted_strength.astype(float), np.full(S, -math.log1p(-lw.leak)))
            links = torch.from_numpy(free_links)
            lc = torch.from_numpy(leak_costs)
            leak_logit = torch.log(-torch.expm1(-lc)) + lc
            grid_values = rr.link_log_likelihood_grid(activation, links, leak_logit, labels, rr.strength_grid())
            known = torch.from_numpy(np.broadcast_to(log_likelihoods, (K, S)).copy())
            number = {p: rr.number_cost(grid_values, p, known) for p in rr.STRENGTH_PRIORS}
            reached = lw.world.planted_module_reached[train]
            n_yes, n_no = rr.label_counts_on_reaching_rows(reached, labels)
            p_counts = {f: rr.label_count_p(n_yes, n_no, f) for f in rr.P_FORMS}
            kept = {arm.name: rr.kept_by_price(arm, gains, number, p_counts, size).astype(int).tolist() for arm in rr.static_price_arms()}
            r = refit[(seed, size)]
            fitted = torch.sigmoid(torch.tensor(r['fit_scale'], dtype=torch.float64) * module_value + torch.tensor(r['fit_bias'], dtype=torch.float64))
            corr = [float(np.corrcoef(fitted[:, k].numpy(), activation[:, k].numpy())[0, 1]) for k in range(K)]
            out[f'{seed} {size}'] = {
                'gains': gains.round(4).tolist(), 'planted_strength': lw.planted_strength.tolist(), 'kept': kept,
                'number_cost_uniform': number['uniform'].numpy().round(4).tolist(),
                'p_min': p_counts['min'].numpy().tolist(), 'p_harmonic': p_counts['harmonic'].numpy().round(3).tolist(),
                'true_scale': lw.true_scale.tolist(), 'true_bias': lw.true_bias.tolist(),
                'fitted_planted_activation_correlation': corr,
                'fitted_rows_on': (fitted > 0.5).sum(dim=0).tolist(), 'planted_rows_on': (activation > 0.5).sum(dim=0).tolist(),
                'reached_rows': reached.sum(dim=0).tolist()}
            print(seed, size, flush=True)
            json.dump(out, open(sys.argv[2], 'w'))
