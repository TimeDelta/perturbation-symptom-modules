"""Exploratory: the hard-concrete arm with the description-length price switched on only after a warm-up
(price 0 for the first `off` epochs, then a linear ramp to the full price over `ramp` epochs), at three churn rates.
Usage: python diag_a3.py <seed> <P>"""
import sys, math, json
import numpy as np, torch
from torch import nn
seed_, P_ = sys.argv[1], sys.argv[2]
res = []
for churn_ in ("0.0", "0.2", "0.4"):
    sys.argv = ["x", seed_, P_, churn_]
    exec(open("diag_a.py").read().split("# (2) leak only")[0])
    def fit_schedule(name, init_log_alpha, epochs=4000, off=1000, ramp=1000, restart=0):
        torch.manual_seed(1000 * seed + restart); g = np.random.default_rng([seed, restart, 1_000_003])
        scale = nn.Parameter(torch.ones(K)); bias = nn.Parameter(torch.zeros(K)); leak = nn.Parameter(base_leak())
        log_alpha = nn.Parameter(torch.full((K, S), init_log_alpha) + 0.01 * torch.randn(K, S))
        opt = torch.optim.Adam([scale, bias, leak, log_alpha], lr=0.02); hist = []
        for e in range(epochs):
            value = planted_function_values(world, rows, churned_members(world, churn, g))
            u = torch.rand(K, S).clamp(1e-6, 1 - 1e-6)
            gate = (torch.sigmoid((torch.log(u) - torch.log1p(-u) + log_alpha) / (2/3)) * 1.2 - 0.1).clamp(0, 1)
            factor = 0.0 if e < off else min(1.0, (e - off) / max(ramp, 1))
            obj = (entry_loss(prob(scale, bias, leak, value, gate), labels) + factor * price * torch.sigmoid(log_alpha - SHIFT).sum()) / entries
            opt.zero_grad(); obj.backward(); opt.step()
            if e % 250 == 0 or e == epochs - 1:
                with torch.no_grad():
                    test = (torch.sigmoid(log_alpha) * 1.2 - 0.1).clamp(0, 1); op = test > 0
                    hist.append((e, int(op.sum()), int((op & planted).sum()), int(((test > 0) & (test < 1)).sum())))
        with torch.no_grad():
            det = float(entry_loss(prob(scale, bias, leak, value, test), labels) / entries)
        r = {"name": name, "seed": seed, "P": P, "churn": churn, "planted": int(planted.sum()), "open": hist[-1][1], "open_planted": hist[-1][2],
             "fractional": hist[-1][3], "det_objective": det + price * hist[-1][1] / entries, "open_sets_over_last_1000_epochs": hist[-5:], "history": hist}
        print(json.dumps({k: v for k, v in r.items() if k != "history"}), flush=True); return r
    la3 = log_alpha_with_expected_gate(1 / (1 + math.exp(3.0)))
    res.append(fit_schedule("warmup_from_minus3", la3)); res.append(fit_schedule("warmup_from_half_open", 0.0))
json.dump(res, open(f"diag_a3_seed{seed_}_P{P_}.json", "w"), indent=1)
