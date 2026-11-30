"""Scratch diagnostics on the planted worlds (no fits). Fable pass 30 Nov 2026. Reads tracked code, edits none."""
import numpy as np, torch, json
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
import experiments.run_planted_module_readout_test as T
ws = T.WorldSettings()
out = {}
for seed in (0, 1, 2):
    w = T.build_world(ws, 1200 + 1000, seed)
    rows = slice(1200, None)
    mi = torch.from_numpy(w.module_members); mt = torch.from_numpy(w.node_type)[mi]
    x = w.scaled_response[rows][:, mi]; r = w.reached[rows][:, mi]
    z = w.planted_value[rows]; mr = w.planted_module_reached[rows]; p = w.planted_probability[rows]; y = w.labels[rows]
    print(f"--- seed {seed}")
    for k, kind in enumerate(w.module_kind):
        rk = mr[:, k].numpy()
        zz = z[rk, k]
        thr = torch.quantile(w.planted_value[w.planted_module_reached[:, k], k], ws.planted_activation_quantile)
        sd = w.planted_value[w.planted_module_reached[:, k], k].std()
        act0 = torch.sigmoid(ws.planted_activation_steepness * (0 - thr) / sd).item()  # activation of a reached module whose value is 0
        yk = y[:, k].numpy()
        rate_unreached = yk[~rk].mean(); 
        small = rk & (z[:, k].abs().numpy() < 0.1 * float(sd))
        rate_small = yk[small].mean() if small.sum() else float('nan')
        auc_all = roc_auc_score(yk, p[:, k].numpy()); auc_reached = roc_auc_score(yk[rk], p[rk, k].numpy())
        # value-0 rule with the true function: score = z (0 when unreached), best monotone readout of planted z itself
        auc_value0 = roc_auc_score(yk, z[:, k].numpy())
        rec = dict(seed=seed, k=k, kind=kind, unreached=float((~rk).mean()), act_at_zero=act0, label_rate_unreached=float(rate_unreached),
                   label_rate_reached_small=float(rate_small), n_small=int(small.sum()), auc_planted_all=auc_all, auc_planted_reached=auc_reached, auc_true_z_value0=auc_value0)
        if kind == "type_conjunction":
            xa = x[:, k].abs() * r[:, k]
            cnt = r[:, k].sum(-1).float(); mx = xa.max(-1).values; mean_abs = xa.sum(-1) / cnt.clamp_min(1)
            pos_mean = (x[:, k].clamp_min(0) * r[:, k]).sum(-1) / cnt.clamp_min(1)
            f0 = (r[:, k] & (mt[k] == 0)).any(-1); f1 = (r[:, k] & (mt[k] == 1)).any(-1); both = (f0 & f1)
            rec.update(frac_z_zero=float((zz == 0).float().mean()), n_type0=int((mt[k]==0).sum()), n_type1=int((mt[k]==1).sum()),
                       sp_count=spearmanr(cnt[rk], zz).statistic, sp_maxabs=spearmanr(mx[rk], zz).statistic, sp_meanabs=spearmanr(mean_abs[rk], zz).statistic,
                       sp_posmean=spearmanr(pos_mean[rk], zz).statistic, sp_both=spearmanr(both[rk].float(), zz).statistic,
                       sp_maxabs_given_both=spearmanr(mx[both], z[both, k]).statistic, sp_meanabs_given_both=spearmanr(mean_abs[both], z[both, k]).statistic,
                       auc_maxabs=roc_auc_score(yk, mx.numpy()), auc_meanabs=roc_auc_score(yk, mean_abs.numpy()), auc_both=roc_auc_score(yk, both.float().numpy()))
            # same type-blind candidates read on churned member sets
            for rho in (0.2, 0.4):
                g = np.random.default_rng(1234 + seed); vals = {"maxabs": [], "meanabs": [], "count": []}
                for _ in range(5):
                    cm = torch.from_numpy(T.churned_members(w, rho, g))
                    xc = w.scaled_response[rows][:, cm[k]].abs() * w.reached[rows][:, cm[k]]; cc = w.reached[rows][:, cm[k]].sum(-1).float()
                    vals["maxabs"].append(spearmanr(xc.max(-1).values[rk], zz).statistic); vals["meanabs"].append(spearmanr((xc.sum(-1)/cc.clamp_min(1))[rk], zz).statistic)
                    vals["count"].append(spearmanr(cc[rk], zz).statistic)
                for name, v in vals.items(): rec[f"sp_{name}_churn{rho}"] = float(np.mean(v))
        out.setdefault(kind, []).append(rec)
json.dump(out, open(__file__.replace("world_diag.py", "world_diag.json"), "w"), indent=1, default=float)
print("kind: unreached frac | act of reached module at z=0 | label rate unreached | label rate reached |z|<0.1sd | AUROC planted all / reached-only / true z under value-0 rule (means over 12 modules)")
for kind, recs in out.items():
    m = lambda key: np.nanmean([r[key] for r in recs])
    print(f"{kind:26s} {m('unreached'):.3f} | {m('act_at_zero'):.3f} | {m('label_rate_unreached'):.3f} | {m('label_rate_reached_small'):.3f} | {m('auc_planted_all'):.3f} / {m('auc_planted_reached'):.3f} / {m('auc_true_z_value0'):.3f}")
print("type_conjunction per seed: frac z==0 among reached; Spearman of z with type-blind summaries on true members")
for seed in (0,1,2):
    recs = [r for r in out["type_conjunction"] if r["seed"] == seed]
    keys = ["frac_z_zero","sp_both","sp_count","sp_maxabs","sp_meanabs","sp_posmean","sp_maxabs_given_both","sp_meanabs_given_both","sp_maxabs_churn0.2","sp_maxabs_churn0.4","sp_meanabs_churn0.2","sp_meanabs_churn0.4","sp_count_churn0.2","sp_count_churn0.4","auc_maxabs","auc_meanabs","auc_both","auc_planted_all"]
    print(seed, " ".join(f"{key}={np.mean([r[key] for r in recs]):.3f}" for key in keys))
    print("   types (n0,n1):", [(r["n_type0"], r["n_type1"]) for r in recs])
