"""Refined-MDL (asymptotic NML) price of one link as a real parameter in [0,1]: ln int_0^1 sqrt(J(l) / 2 pi) dl, J(l) the
Fisher information for the link's strength summed over the P training rows, everything else at the oracle fit (planted
links at 0.9). This is eq. (15) of Grunwald & Roos 2019 with k = 1 and uniform luckiness, n I(l) written as J(l).
Usage: python nml_link.py <seed> <P> <out.json>   (run after link_prices.py; reuses its definitions)"""
import sys, math, json, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "link_prices.py")).read().split("def nml_bernoulli")[0]
exec(src)
full = planted.float() * 0.9
scale, bias, leak, lik_full = oracle_fit(full)
act = torch.sigmoid(scale * value + bias).double()
term = (full[None].double() * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
log_surv_all = nn.functional.logsigmoid(-leak.double())[None] + torch.log1p(-term).sum(dim=1)
log_surv_without = log_surv_all[:, None, :] - torch.log1p(-term)
n = 2000; mid = (torch.arange(n).double() + 0.5) / n
tot = torch.zeros(K, S, dtype=torch.double); a = act[:, :, None]
for l in mid:
    la = (l * a).clamp(max=1 - PROBABILITY_FLOOR)
    p = (-torch.expm1(log_surv_without + torch.log1p(-la))).clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
    J = ((1 - p) * a ** 2 / (p * (1 - la) ** 2)).sum(dim=0)
    tot += torch.sqrt(J / (2 * math.pi)) / n
price = torch.log(tot).numpy(); pl = sym.planted_links.astype(bool)
q = lambda v: [float(x) for x in np.percentile(v, [0, 25, 50, 75, 100])]
out = {"seed": seed, "P": P, "nml_link_price_nats_planted_min_q1_med_q3_max": q(price[pl]), "nml_link_price_nats_unplanted_min_q1_med_q3_max": q(price[~pl]),
       "half_ln_P": 0.5 * math.log(P), "per_link": price.round(3).tolist()}
prev = json.load(open(outpath.replace("nml_link", "link_prices")))
worth = np.array(prev["free_strength_oracle_0.9"]["per_link"]["worth_refit"]); gain = np.array(prev["free_strength_oracle_0.9"]["per_link"]["gain_hat"])
out["planted_worth_refit_below_price"] = int((worth[pl] < price[pl]).sum()); out["unplanted_1d_gain_above_price"] = int((gain[~pl] > price[~pl]).sum())
json.dump(out, open(outpath, "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "per_link"}))
