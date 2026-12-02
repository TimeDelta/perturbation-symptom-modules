"""The price pass's oracle model (planted links held at 0.9; scale, bias per module and leak per symptom fitted), started
at the planted truth instead of at scale 1, bias 0, leak = label rate. If this reaches a loss at or below the true
model's, the price pass's fit (lik_full) was a poor optimum and its 'worth' was measured there.
Also: worth of each planted link from this start (link zeroed, 300 further steps), to compare with the price pass's.
Usage: python check_oracle_truth_start.py <seed> <P> <price_json>"""
import sys, json, math
import numpy as np, torch
from torch import nn
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import (LinkCheckSettings, link_check_world, planted_function_values, entry_loss, PROBABILITY_FLOOR)
from experiments.run_planted_module_readout_test import WorldSettings
torch.set_num_threads(1)
seed, P = int(sys.argv[1]), int(sys.argv[2]); price = json.load(open(sys.argv[3]))
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
world, sym = link_check_world(seed, 1200, P, ws, ls)
K, S = sym.planted_links.shape; rows = slice(0, P); y = sym.symptom_labels[rows]
value = planted_function_values(world, rows, world.module_members)
reached = world.planted_module_reached[rows]
full = torch.from_numpy(sym.planted_links).float() * 0.9
def prob(scale, bias, leak_logit, links):
    act = torch.sigmoid(scale * value + bias)
    term = (links[None] * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
    return -torch.expm1(nn.functional.logsigmoid(-leak_logit) + torch.log1p(-term).sum(dim=1))
s0 = torch.zeros(K); b0 = torch.zeros(K)
for k in range(K):
    rv = value[reached[:, k], k]; q = torch.quantile(rv, ws.planted_activation_quantile); sd = rv.std().clamp_min(1e-6)
    s0[k] = ws.planted_activation_steepness / sd; b0[k] = -ws.planted_activation_steepness * q / sd
def run(links, scale, bias, leak, steps, lr=0.005):
    scale = nn.Parameter(scale.clone()); bias = nn.Parameter(bias.clone()); leak = nn.Parameter(leak.clone())
    opt = torch.optim.Adam([scale, bias, leak], lr=lr); best = math.inf
    for e in range(steps):
        loss = entry_loss(prob(scale, bias, leak, links), y); opt.zero_grad(); loss.backward(); opt.step(); best = min(best, float(loss.detach()))
    return scale.detach(), bias.detach(), leak.detach(), best
leak0 = torch.full((S,), math.log(0.05 / 0.95))
true_loss = float(entry_loss(sym.symptom_probability[rows], y))
at_start = float(entry_loss(prob(s0, b0, leak0, full), y))
sc, bi, le, fitted = run(full, s0, b0, leak0, 2000)
print(f"seed {seed} P {P}: true model {true_loss:.2f} | oracle form at the planted values {at_start:.2f} | fitted from there {fitted:.2f} | price pass's lik_full {price['free_strength_oracle_0.9']['lik_full_nats']:.2f}")
print("fitted leaks", [round(float(torch.sigmoid(x)), 3) for x in le])
old = np.array(price["free_strength_oracle_0.9"]["per_link"]["worth_refit"]); new = np.full((K, S), np.nan)
for k, s in zip(*np.nonzero(sym.planted_links)):
    links = full.clone(); links[k, s] = 0.0
    new[k, s] = run(links, sc, bi, le, 300)[3] - fitted
pl = sym.planted_links
o = np.argsort(old[pl])
print("price pass worth (sorted):", np.round(old[pl][o], 2).tolist())
print("worth from the truth start, same order:", np.round(new[pl][o], 2).tolist())
print("planted links worth < 0.1 nat: price pass", int((old[pl] < 0.1).sum()), "| truth start", int((new[pl] < 0.1).sum()), "| < 1 nat:", int((old[pl] < 1).sum()), "|", int((new[pl] < 1).sum()), "| < 2.85:", int((old[pl] < 2.85).sum()), "|", int((new[pl] < 2.85).sum()))
json.dump(dict(seed=seed, P=P, true_loss=true_loss, at_start=at_start, fitted=fitted, worth_price_pass=np.where(pl, old, -999).tolist(), worth_truth_start=np.where(pl, new, -999).tolist()), open(sys.argv[4], "w"))
