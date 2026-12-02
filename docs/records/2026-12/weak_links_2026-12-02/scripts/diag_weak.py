"""Why are some planted links (all planted at 0.9) worth < 0.1 nat at P = 300? Read-only on the repository.
For each planted link (k, s): the price pass's worth (from its JSON), and from the TRUE planted model:
  kl_remove  = sum over training rows of KL(Bern(p_true) || Bern(p_without link))   expected nats an oracle gains by keeping it
  info rows  = sum of the link's activation over rows; rows where activation > 0.5
  others     = number of other planted modules on the same symptom, and the largest correlation of this module's
               activation with one of theirs
  base       = symptom's label rate
Usage: python diag_weak.py <seed> <P> <price_json> <out_json>"""
import sys, json, math
import numpy as np, torch
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import LinkCheckSettings, link_check_world, planted_activation
from experiments.run_planted_module_readout_test import WorldSettings
seed, P = int(sys.argv[1]), int(sys.argv[2]); price = json.load(open(sys.argv[3])); out = sys.argv[4]
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
world, sym = link_check_world(seed, 1200, P, ws, ls)
act = planted_activation(world.planted_value, world.planted_module_reached, ws)[:P].double().numpy()  # NOTE: quantile over trimmed world rows
pl = sym.planted_links; K, S = pl.shape
link = pl * ws.planted_link
def p_of(L):
    return 1 - (1 - ws.planted_leak) * np.exp(np.log1p(-L[None] * act[:, :, None]).sum(axis=1))
p_true = p_of(link)
def kl(p, q):
    p = np.clip(p, 1e-9, 1 - 1e-9); q = np.clip(q, 1e-9, 1 - 1e-9)
    return p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))
worth = np.array(price["free_strength_oracle_0.9"]["per_link"]["worth_refit"])
rows = []
lab = sym.symptom_labels[:P].numpy()
for k, s in zip(*np.nonzero(pl)):
    L = link.copy(); L[k, s] = 0
    q = p_of(L)[:, s]
    others = [j for j in np.flatnonzero(pl[:, s]) if j != k]
    corr = max([abs(np.corrcoef(act[:, k], act[:, j])[0, 1]) for j in others], default=0.0)
    # share of this link's active rows where another planted module of the symptom is also active
    a = act[:, k]; oth = 1 - np.prod([1 - 0.9 * act[:, j] for j in others], axis=0) if others else np.zeros(P)
    rows.append(dict(k=int(k), s=int(s), kind=world.module_kind[k], worth=float(worth[k, s]), kl_remove=float(kl(p_true[:, s], q).sum()),
                     act_sum=float(a.sum()), act_rows=int((a > 0.5).sum()), reach=float(world.planted_module_reached[:P, k].float().mean()),
                     n_other=len(others), max_corr=float(corr), covered=float((a * oth).sum() / max(a.sum(), 1e-9)), base=float(lab[:, s].mean())))
rows.sort(key=lambda r: r["worth"])
json.dump(rows, open(out, "w"), indent=1)
print(f"seed {seed} P {P}: planted {len(rows)}")
print(" k  s kind              worth  E[KL]  act_sum act>.5 reach others maxcorr covered base")
for r in rows:
    print(f"{r['k']:2d} {r['s']:2d} {r['kind'][:16]:16s} {r['worth']:6.2f} {r['kl_remove']:6.2f} {r['act_sum']:7.1f} {r['act_rows']:5d} {r['reach']:5.2f} {r['n_other']:4d} {r['max_corr']:7.2f} {r['covered']:7.2f} {r['base']:5.2f}")
