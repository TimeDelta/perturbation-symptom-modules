"""For each menu kind: how well does each of the five statistics of the TRUE members (no fitting) track the planted z, and predict the labels on reached rows? Also the sixth: type-0 mean for type_weighted."""
import numpy as np, torch
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
import experiments.run_planted_module_readout_test as T
ws = T.WorldSettings(); acc = {}
for seed in (0, 1, 2):
    w = T.build_world(ws, 2200, seed); rows = slice(1200, None)
    mi = torch.from_numpy(w.module_members); x = w.scaled_response[rows][:, mi]; r = w.reached[rows][:, mi]
    for k, kind in enumerate(w.module_kind):
        rk = w.planted_module_reached[rows, k].numpy(); z = w.planted_value[rows, k].numpy(); y = w.labels[rows, k].numpy()
        for s in T.MIXTURE_STATISTICS:
            v = T.masked_statistic(x[:, k], r[:, k], s, 3.0 if s == "power_mean" else 1.0).numpy()
            acc.setdefault((kind, s), []).append((spearmanr(v[rk], z[rk]).statistic, roc_auc_score(y[rk], v[rk])))
        acc.setdefault((kind, "planted z"), []).append((1.0, roc_auc_score(y[rk], z[rk])))
kinds = list(dict.fromkeys(k for k, _ in acc))
print("rows: planted kind; columns: statistic of the true members. Spearman with z / AUROC on reached rows (mean over 12 modules)")
cols = list(T.MIXTURE_STATISTICS) + ["planted z"]
print(" " * 27 + " ".join(f"{c[:14]:>14s}" for c in cols))
for kind in kinds:
    print(f"{kind:26s} " + " ".join(f"{np.mean([a for a, _ in acc[(kind, c)]]):5.2f} / {np.mean([b for _, b in acc[(kind, c)]]):.3f}" for c in cols))
