"""Diagnostics for check A (read-only use of the repository's code; nothing is written to the repository).
Usage: python diag_a.py <world_seed> <num_training> <churn>
For one world: (1) the objective at the planted link set with the links held at 1 (and at 0.9), scale/bias/leak fitted;
(2) the leak-only likelihood; (3) traces and variants of the hard-concrete arm."""
import sys, math, json
import numpy as np, torch
from torch import nn
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import (LinkCheckHead, LinkCheckSettings, link_check_world, planted_function_values,
    entry_loss, log_alpha_with_expected_gate, PROBABILITY_FLOOR)
from experiments.run_planted_module_readout_test import WorldSettings, churned_members
torch.set_num_threads(1)
seed, P, churn = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
world, sym = link_check_world(seed, 1200, P, ws, ls)
K, S = sym.planted_links.shape
planted = torch.from_numpy(sym.planted_links)
rows = slice(0, P); labels = sym.symptom_labels[rows]; entries = P * S; price = 0.5 * math.log(P)
out = {"seed": seed, "P": P, "churn": churn, "planted": int(planted.sum()), "price_nats": price}
SHIFT = (2/3) * math.log(0.1/1.1)

def prob(scale, bias, leak_logit, value, links):
    act = torch.sigmoid(scale * value + bias)
    if links.dim() == 2: links = links[None]
    term = (links * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
    return -torch.expm1(nn.functional.logsigmoid(-leak_logit) + torch.log1p(-term).sum(dim=1))

def base_leak():
    b = labels.mean(dim=0).clamp(1e-3, 1 - 1e-3); return (torch.log(b) - torch.log1p(-b)).clone()

# (2) leak only
b = labels.mean(dim=0).clamp(1e-3, 1-1e-3)
out["leak_only_lik_per_entry"] = float(entry_loss(b[None].expand_as(labels), labels) / entries)
# planted probability's own likelihood (the floor the labels allow)
out["planted_probability_lik_per_entry"] = float(entry_loss(sym.symptom_probability[rows], labels) / entries)

# (1) oracle links, churn as given
def oracle(link_value, epochs=2000):
    torch.manual_seed(0); g = np.random.default_rng([seed, 99])
    scale = nn.Parameter(torch.ones(K)); bias = nn.Parameter(torch.zeros(K)); leak = nn.Parameter(base_leak())
    opt = torch.optim.Adam([scale, bias, leak], lr=0.02); links = planted.float() * link_value
    last = []
    for e in range(epochs):
        value = planted_function_values(world, rows, churned_members(world, churn, g))
        loss = entry_loss(prob(scale, bias, leak, value, links), labels) / entries
        opt.zero_grad(); loss.backward(); opt.step(); last.append(loss.item())
    return float(np.mean(last[-50:]))
for lv in (1.0, 0.9):
    lik = oracle(lv)
    out[f"oracle_links_at_{lv}"] = {"lik_per_entry": lik, "objective_per_entry": lik + price * int(planted.sum()) / entries,
                                     "gain_over_leak_only_nats_per_link": (out["leak_only_lik_per_entry"] - lik) * entries / int(planted.sum())}

# (3) hard-concrete variants
def fit(name, init_log_alpha, epochs=2000, sampling="epoch", price_factor=1.0, bias_init=0.0, lr=0.02, trace_every=100, restart=0, freeze_gate_epochs=0):
    torch.manual_seed(1000 * seed + restart); g = np.random.default_rng([seed, restart, 1_000_003])
    scale = nn.Parameter(torch.ones(K)); bias = nn.Parameter(torch.full((K,), bias_init)); leak = nn.Parameter(base_leak())
    log_alpha = nn.Parameter(torch.full((K, S), init_log_alpha) + 0.01 * torch.randn(K, S))
    opt = torch.optim.Adam([scale, bias, leak, log_alpha], lr=lr)
    trace = []; grad_nonzero_share = []
    for e in range(epochs):
        value = planted_function_values(world, rows, churned_members(world, churn, g))
        shape = (P, K, S) if sampling == "row" else (K, S)
        u = torch.rand(shape).clamp(1e-6, 1 - 1e-6)
        s = torch.sigmoid((torch.log(u) - torch.log1p(-u) + log_alpha) / (2/3))
        gate = (s * 1.2 - 0.1).clamp(0, 1)
        lik = entry_loss(prob(scale, bias, leak, value, gate), labels)
        expected_open = torch.sigmoid(log_alpha - SHIFT).sum()
        obj = (lik + price_factor * price * expected_open) / entries
        opt.zero_grad(); obj.backward()
        if e < freeze_gate_epochs: log_alpha.grad.zero_()
        if sampling == "epoch": grad_nonzero_share.append(float(((gate > 0) & (gate < 1))[planted].float().mean()))
        opt.step()
        if e % trace_every == 0 or e == epochs - 1:
            with torch.no_grad():
                test = (torch.sigmoid(log_alpha) * 1.2 - 0.1).clamp(0, 1); op = test > 0
                det = float(entry_loss(prob(scale, bias, leak, value, test), labels) / entries)
                trace.append({"epoch": e, "log_alpha_planted_mean": float(log_alpha[planted].mean()), "log_alpha_planted_max": float(log_alpha[planted].max()),
                              "log_alpha_unplanted_mean": float(log_alpha[~planted].mean()), "open": int(op.sum()), "open_planted": int((op & planted).sum()),
                              "det_lik": det, "det_objective": det + price * int(op.sum()) / entries,
                              "bias_mean": float(bias.mean()), "scale_mean": float(scale.mean())})
    last = trace[-1]
    rec = {"name": name, "open": last["open"], "open_planted": last["open_planted"], "recall": last["open_planted"] / int(planted.sum()),
           "precision": (last["open_planted"] / last["open"]) if last["open"] else None, "det_lik": last["det_lik"], "det_objective": last["det_objective"],
           "share_of_epochs_planted_link_has_likelihood_gradient_first100": float(np.mean(grad_nonzero_share[:100])) if grad_nonzero_share else None,
           "trace": trace}
    print(name, {k: v for k, v in rec.items() if k != "trace"}, flush=True)
    return rec
la3 = log_alpha_with_expected_gate(1 / (1 + math.exp(3.0)))
V = []
V.append(fit("as_built_from_sigmoid_minus3", la3))
V.append(fit("as_built_from_half_open", 0.0))
V.append(fit("from_half_open_8000_epochs", 0.0, epochs=8000, trace_every=500))
V.append(fit("from_minus3_8000_epochs", la3, epochs=8000, trace_every=500))
V.append(fit("from_minus3_row_sampling", la3, sampling="row"))
V.append(fit("from_half_open_row_sampling", 0.0, sampling="row"))
V.append(fit("from_half_open_no_price", 0.0, price_factor=0.0))
V.append(fit("from_minus3_no_price", la3, price_factor=0.0))
V.append(fit("from_half_open_bias_minus3", 0.0, bias_init=-3.0))
V.append(fit("from_open_plus2_row_sampling", 2.0, sampling="row"))
out["variants"] = V
json.dump(out, open(f"diag_a_seed{seed}_P{P}_churn{churn}.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "variants"}, indent=1))
