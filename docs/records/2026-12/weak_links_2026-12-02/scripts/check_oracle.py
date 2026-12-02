"""Is the price pass's oracle fit at the optimum? Compares its loss with the loss of the true planted probabilities and of
a longer fit. Usage: python check_oracle.py <seed> <P>"""
import sys, json, math
import numpy as np, torch
from torch import nn
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import (LinkCheckSettings, link_check_world, planted_function_values, entry_loss, planted_activation, PROBABILITY_FLOOR)
from experiments.run_planted_module_readout_test import WorldSettings
seed, P = int(sys.argv[1]), int(sys.argv[2])
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
world, sym = link_check_world(seed, 1200, P, ws, ls)
K, S = sym.planted_links.shape; rows = slice(0, P); y = sym.symptom_labels[rows]
value = planted_function_values(world, rows, world.module_members)
print("loss of the true planted probabilities:", float(entry_loss(sym.symptom_probability[rows], y)))
print("value: abs mean", float(value.abs().mean()), "sd per module", [round(float(v), 4) for v in value.std(dim=0)][:6])
full = torch.from_numpy(sym.planted_links).float() * 0.9
def prob(scale, bias, leak_logit, links):
    act = torch.sigmoid(scale * value + bias)
    term = (links[None] * act[:, :, None]).clamp(max=1 - PROBABILITY_FLOOR)
    return -torch.expm1(nn.functional.logsigmoid(-leak_logit) + torch.log1p(-term).sum(dim=1))
b = y.mean(dim=0).clamp(1e-3, 1 - 1e-3); leak0 = (torch.log(b) - torch.log1p(-b)).clone()
torch.manual_seed(0)
scale = nn.Parameter(torch.ones(K)); bias = nn.Parameter(torch.zeros(K)); leak = nn.Parameter(leak0.clone())
opt = torch.optim.Adam([scale, bias, leak], lr=0.02)
for e in range(20001):
    loss = entry_loss(prob(scale, bias, leak, full), y); opt.zero_grad(); loss.backward(); opt.step()
    if e in (1499, 3000, 6000, 12000, 20000): print("epoch", e + 1, "loss", round(float(loss), 2), "scale", [round(float(x), 1) for x in scale[:5]], "leak p", [round(float(torch.sigmoid(x)), 3) for x in leak[:4]])
act_true = planted_activation(world.planted_value, world.planted_module_reached, ws)[rows]
act_fit = torch.sigmoid(scale * value + bias).detach()
print("corr fitted vs planted activation per module:", [round(float(np.corrcoef(act_true[:, k], act_fit[:, k])[0, 1]), 2) for k in range(K)])
