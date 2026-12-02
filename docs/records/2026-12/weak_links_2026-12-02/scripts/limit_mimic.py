"""A limit no method can pass with the labels alone, per planted link, when the other links of the symptom and its leak
are NOT known. For planted link (k, s): the closest model without it (link at 0; the other 15 links in [0, 1] and the
leak free) is found by fitting to the true probabilities (cross-entropy with soft labels = KL to the truth). A method that
decides 'open' or 'closed' for (k, s) must be right both when the truth is the planted model and when it is that mimic,
and for two fixed distributions P, Q of the labels any test has  P(error | P) + P(error | Q) >= (1/2) exp(-2 BD(P, Q)),
BD the Bhattacharyya distance (Le Cam). Reported: KL* and BD* to the mimic, beside the oracle KL and BD (all else known)
and the realised profile gain G from pool_*.json. Usage: python limit_mimic.py <kind> <seed> <P> <pool_json> <out_json>"""
import sys, json
src = open(__file__.replace("limit_mimic.py", "pooling_worlds.py")).read().split("GRID = np.linspace")[0]
pool_json, out_json = sys.argv[4], sys.argv[5]
sys.argv = sys.argv[:4] + ["/dev/null"]
exec(src.replace("p_of_truth = ", "p_of_truth_unused = "))          # the world, the labels y, activations a, fit()
p_true = 1 - (1 - ws.planted_leak) * np.exp(np.log1p(-strength[None] * a[:, :, None]).sum(axis=1))
pool = json.load(open(pool_json)); G = np.array(pool["G"]); KL0 = np.array(pool["KL"]); BD0 = np.array(pool["BD"])
rows = []
for k, s in zip(*np.nonzero(planted)):
    p = p_true[:, s]
    start = (np.where(np.arange(K) == k, 0.0, strength[:, s]), -np.log1p(-ws.planted_leak))
    best = None
    for st in (start, None):
        ll, l, c = fit(p, {int(k): 0.0}, st)
        if best is None or ll > best[0]: best = (ll, l, c)
    _, l, c = best
    q = 1 - np.exp(-c + np.log1p(-np.minimum(l[None] * a, 1 - 1e-6)).sum(axis=1))
    q = np.clip(q, 1e-9, 1 - 1e-9)
    kl = float((p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))).sum()); bd = float(-np.log(np.sqrt(p * q) + np.sqrt((1 - p) * (1 - q))).sum())
    rows.append(dict(k=int(k), s=int(s), strength=float(strength[k, s]), G=float(G[k, s]), KL_oracle=float(KL0[k, s]), BD_oracle=float(BD0[k, s]), KL_mimic=kl, BD_mimic=bd,
                     others_on_symptom=int(planted[:, s].sum() - 1), label_rate=float(y[:, s].mean())))
json.dump(rows, open(out_json, "w"))
