"""Per-link prices under several codes, in the planted worlds of experiments/run_planted_head_checks.py (check A).
Read-only use of the repository; writes only its own JSON. Usage: python link_prices.py <world_seed> <P> <out.json>
World, oracle fit and "worth" follow diag_a.py / diag_a2.py of the reading of 1 December 2026 (links held at the planted
set at 0.9, scale/bias/leak fitted; worth = nats lost when one planted link is zeroed and the rest briefly refitted).
Added here: for EVERY candidate link (k, s), the one-dimensional likelihood curve in that link's strength l in [0, 1]
with everything else held at the oracle fit, which gives the gain at the best l, the gain at l = 1 (a link that is its
own gate, ruling (16)), the observed information at the best l, and the exact one-parameter marginal likelihood under a
uniform prior on [0, 1] (the quantity the Laplace/BIC term approximates)."""
import sys, math, json
import numpy as np, torch
from torch import nn
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import (LinkCheckSettings, link_check_world, planted_function_values, entry_loss, PROBABILITY_FLOOR)
from experiments.run_planted_module_readout_test import WorldSettings
torch.set_num_threads(2)
seed, P, outpath = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
world, sym = link_check_world(seed, 1200, P, ws, ls)
K, S = sym.planted_links.shape
planted = torch.from_numpy(sym.planted_links)
rows = slice(0, P); labels = sym.symptom_labels[rows].double(); M = K * S; k_planted = int(planted.sum())

def prob(scale, bias, leak_logit, value, links):
    act = torch.sigmoid(scale * value + bias)
    term = (links[None] * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
    return -torch.expm1(nn.functional.logsigmoid(-leak_logit) + torch.log1p(-term).sum(dim=1))
def base_leak():
    b = sym.symptom_labels[rows].mean(dim=0).clamp(1e-3, 1 - 1e-3); return (torch.log(b) - torch.log1p(-b)).clone()
value = planted_function_values(world, rows, world.module_members)
def oracle_fit(links, epochs=1500):
    torch.manual_seed(0)
    scale = nn.Parameter(torch.ones(K)); bias = nn.Parameter(torch.zeros(K)); leak = nn.Parameter(base_leak())
    opt = torch.optim.Adam([scale, bias, leak], lr=0.02)
    for e in range(epochs):
        loss = entry_loss(prob(scale, bias, leak, value, links), sym.symptom_labels[rows]); opt.zero_grad(); loss.backward(); opt.step()
    return scale.detach(), bias.detach(), leak.detach(), float(loss)

def analyse(link_value):
    full = planted.float() * link_value
    scale, bias, leak, lik_full = oracle_fit(full)
    # worth with brief refit (the reading's definition)
    worth = np.full((K, S), np.nan)
    for k, s in zip(*np.nonzero(sym.planted_links)):
        links = full.clone(); links[k, s] = 0.0
        sc = nn.Parameter(scale.clone()); bi = nn.Parameter(bias.clone()); le = nn.Parameter(leak.clone())
        opt = torch.optim.Adam([sc, bi, le], lr=0.01)
        for e in range(150):
            loss = entry_loss(prob(sc, bi, le, value, links), sym.symptom_labels[rows]); opt.zero_grad(); loss.backward(); opt.step()
        worth[k, s] = float(loss) - lik_full
    # one-dimensional curves for every candidate link
    act = torch.sigmoid(scale * value + bias).double()                         # [P, K]
    term = (full[None].double() * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)  # [P, K, S]
    log_surv_all = nn.functional.logsigmoid(-leak.double())[None] + torch.log1p(-term).sum(dim=1)  # [P, S] log(1-p)
    log_surv_without = log_surv_all[:, None, :] - torch.log1p(-term)          # [P, K, S] with link (k,s) removed
    grid = torch.linspace(0, 1, 401).double()
    ll = torch.empty(len(grid), K, S, dtype=torch.double)
    y = labels[:, None, :]
    for i, l in enumerate(grid):
        ls_ = log_surv_without + torch.log1p(-(l * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR))
        p = (-torch.expm1(ls_)).clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
        ll[i] = (y * torch.log(p) + (1 - y) * torch.log1p(-p)).sum(dim=0)
    ll0 = ll[0]; best, arg = ll.max(dim=0); lhat = grid[arg]
    gain_hat = (best - ll0).numpy(); gain_at_1 = (ll[-1] - ll0).numpy()
    # exact one-parameter marginal under a uniform prior on [0,1]: price = -ln int exp(ll(l) - ll(lhat)) dl
    rel = torch.exp(ll - best[None]); marg = torch.trapezoid(rel, grid, dim=0)
    price_exact = (-torch.log(marg)).numpy()
    # expected Fisher information for l at lhat, summed over the P rows: sum (dp/dl)^2 / (p (1-p)), dp/dl = (1-p) a / (1 - l a)
    lh = lhat[None]
    ls_ = log_surv_without + torch.log1p(-(lh * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR))
    p = (-torch.expm1(ls_)).clamp(PROBABILITY_FLOOR, 1 - PROBABILITY_FLOOR)
    a = act[:, :, None]
    fisher = ((1 - p) * a ** 2 / (p * (1 - (lh * a).clamp(max=1 - PROBABILITY_FLOOR)) ** 2)).sum(dim=0).numpy()
    price_laplace = 0.5 * np.log(np.maximum(fisher, 1e-12) / (2 * math.pi))
    interior = ((lhat > 0.02) & (lhat < 0.98)).numpy()
    return dict(link_value=link_value, lik_full=lik_full, worth_refit=worth, gain_hat=gain_hat, gain_at_1=gain_at_1, lhat=lhat.numpy(),
                price_exact=price_exact, fisher=fisher, price_laplace=price_laplace, interior=interior, act=act.numpy())

def nml_bernoulli(n):  # exact parametric complexity of the Bernoulli model at sample size n, nats
    from math import lgamma, log
    tot = 0.0
    for j in range(n + 1):
        lt = lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1) + (j * log(j / n) if j else 0.0) + ((n - j) * log((n - j) / n) if j < n else 0.0)
        tot += math.exp(lt)
    return math.log(tot)

reached = (value != 0).numpy()                      # [P, K]
n_reached = reached.sum(axis=0)                     # per module
lab = sym.symptom_labels[rows].numpy()
events = np.array([[int(lab[reached[:, k], s].sum()) for s in range(S)] for k in range(K)])
nonevents = n_reached[:, None] - events
pl = sym.planted_links.astype(bool)
lnC = lambda n, k: math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
out = {"seed": seed, "P": P, "K": K, "S": S, "candidates": M, "planted": k_planted,
       "share_of_rows_each_module_is_reached": [float(x) for x in n_reached / P]}
A = analyse(0.9); B = analyse(1.0)
bic = 0.5 * math.log(P)
set_code_avg = (lnC(M, k_planted) + math.log(M + 1)) / k_planted
set_code_marginal_last = math.log((M - k_planted + 1) / k_planted)
prices = {  # nats per open link; a scalar, or a [K, S] array where the price differs by link
 "bic_half_ln_P": bic,
 "aic_1_nat": 1.0,
 "louizos_0.1_nat": 0.1,
 "nml_bernoulli_exact_at_P": nml_bernoulli(P),
 "half_ln_P_over_2pi": 0.5 * math.log(P / (2 * math.pi)),
 "half_ln_n_reached": 0.5 * np.log(np.maximum(n_reached, 1))[:, None] * np.ones((1, S)),
 "half_ln_min_events_nonevents_among_reached": 0.5 * np.log(np.maximum(np.minimum(events, nonevents), 1)),
 "laplace_fisher_uniform_prior": A["price_laplace"],
 "exact_marginal_uniform_prior": A["price_exact"],
 "set_code_average_per_link": set_code_avg,
 "set_code_plus_bic": set_code_avg + bic,
 "ebic_gamma_0.5": bic + 0.5 * lnC(M, k_planted) / k_planted,
 "ebic_gamma_1": bic + lnC(M, k_planted) / k_planted,
}
def summ(x, mask):
    v = np.asarray(x)[mask] if not np.isscalar(x) else np.array([x]); v = v[np.isfinite(v)]
    return {"min": float(v.min()), "median": float(np.median(v)), "max": float(v.max())}
res = {}
for name, pr in prices.items():
    arr = pr if not np.isscalar(pr) else np.full((K, S), pr)
    res[name] = {"price_on_planted_links_nats": summ(arr, pl), "price_on_unplanted_links_nats": summ(arr, ~pl),
        # free-strength link (oracle at 0.9)
        "planted_worth_refit_below_price": int((A["worth_refit"][pl] < arr[pl]).sum()),
        "planted_1d_gain_below_price": int((A["gain_hat"][pl] < arr[pl]).sum()),
        "unplanted_1d_gain_above_price": int((A["gain_hat"][~pl] > arr[~pl]).sum()),
        # link that is its own gate (oracle at 1.0; a link is 0 or 1)
        "binary_planted_worth_refit_below_price": int((B["worth_refit"][pl] < arr[pl]).sum()),
        "binary_unplanted_gain_at_1_above_price": int((B["gain_at_1"][~pl] > arr[~pl]).sum())}
out["prices"] = res
out["set_code"] = {"ln_C_M_k_plus_ln_M_plus_1_nats": lnC(M, k_planted) + math.log(M + 1), "average_per_link_nats": set_code_avg, "marginal_cost_of_last_link_nats": set_code_marginal_last}
for tag, X in (("free_strength_oracle_0.9", A), ("binary_oracle_1.0", B)):
    out[tag] = {"lik_full_nats": X["lik_full"],
        "planted_worth_refit_nats": summ(X["worth_refit"], pl) | {"quartiles": [float(q) for q in np.percentile(X["worth_refit"][pl], [25, 50, 75])]},
        "planted_1d_gain_hat_nats": summ(X["gain_hat"], pl), "planted_lhat": summ(X["lhat"], pl),
        "planted_lhat_at_boundary_1": int((X["lhat"][pl] > 0.98).sum()), "planted_lhat_at_boundary_0": int((X["lhat"][pl] < 0.02).sum()),
        "unplanted_1d_gain_hat_nats": summ(X["gain_hat"], ~pl) | {"quantiles_50_90_99": [float(q) for q in np.percentile(X["gain_hat"][~pl], [50, 90, 99])]},
        "unplanted_gain_at_1_nats": summ(X["gain_at_1"], ~pl),
        "unplanted_lhat_at_0": int((X["lhat"][~pl] < 0.02).sum()), "unplanted_count": int((~pl).sum()),
        "fisher_planted": summ(X["fisher"], pl), "fisher_over_P_planted": summ(X["fisher"] / P, pl),
        "per_link": {"planted": pl.astype(int).tolist(), "worth_refit": np.where(np.isfinite(X["worth_refit"]), X["worth_refit"], -999).round(3).tolist(),
                     "gain_hat": X["gain_hat"].round(3).tolist(), "gain_at_1": X["gain_at_1"].round(3).tolist(), "lhat": X["lhat"].round(3).tolist(),
                     "fisher": X["fisher"].round(3).tolist(), "price_exact": X["price_exact"].round(3).tolist()}}
out["n_reached"] = n_reached.tolist(); out["events_among_reached"] = events.tolist()
json.dump(out, open(outpath, "w"), indent=1)
print(json.dumps({"seed": seed, "P": P, "planted": k_planted, "n_reached_min_med_max": [int(n_reached.min()), float(np.median(n_reached)), int(n_reached.max())]}))
for name, r in res.items():
    print(f"{name:45s} planted price med {r['price_on_planted_links_nats']['median']:.2f} [{r['price_on_planted_links_nats']['min']:.2f},{r['price_on_planted_links_nats']['max']:.2f}]  planted<price(refit) {r['planted_worth_refit_below_price']:2d}  unplanted>price {r['unplanted_1d_gain_above_price']:3d} | binary: {r['binary_planted_worth_refit_below_price']:2d} / {r['binary_unplanted_gain_at_1_above_price']:3d}")
