"""Oracle objective and per-link worth for each world and training size (churn 0); plus two start/price variants.
Usage: python diag_a2.py <seed> <P> [variants]"""
import sys, math, json
import numpy as np, torch
from torch import nn
sys.argv, extra = sys.argv[:3] + ["0.0"], sys.argv[3:]
exec(open("diag_a.py").read().split("# (3) hard-concrete variants")[0])
# per-link worth at the oracle fit with links at 0.9: nats lost when one planted link is zeroed, other parameters refitted briefly
def oracle_fit(links, epochs=1500):
    torch.manual_seed(0)
    scale = nn.Parameter(torch.ones(K)); bias = nn.Parameter(torch.zeros(K)); leak = nn.Parameter(base_leak())
    opt = torch.optim.Adam([scale, bias, leak], lr=0.02)
    value = planted_function_values(world, rows, world.module_members)
    for e in range(epochs):
        loss = entry_loss(prob(scale, bias, leak, value, links), labels)
        opt.zero_grad(); loss.backward(); opt.step()
    return scale, bias, leak, value, float(loss)
full = planted.float() * 0.9
scale, bias, leak, value, lik_full = oracle_fit(full)
worth = []
for k, s in zip(*np.nonzero(sym.planted_links)):
    links = full.clone(); links[k, s] = 0.0
    # refit only the leak and this module's scale and bias from the oracle values (60 steps), a lower bound on the loss that is close
    sc = nn.Parameter(scale.detach().clone()); bi = nn.Parameter(bias.detach().clone()); le = nn.Parameter(leak.detach().clone())
    opt = torch.optim.Adam([sc, bi, le], lr=0.01)
    for e in range(150):
        loss = entry_loss(prob(sc, bi, le, value, links), labels); opt.zero_grad(); loss.backward(); opt.step()
    worth.append(float(loss) - lik_full)
worth = np.array(worth)
out["per_link_worth_nats"] = {"min": float(worth.min()), "quartiles": [float(q) for q in np.percentile(worth, [25, 50, 75])], "max": float(worth.max()),
                              "links_worth_less_than_price": int((worth < price).sum()), "links_worth_less_than_twice_price": int((worth < 2 * price).sum())}
# spurious link worth: the best single unplanted link added at 0.9 (gradient screen then refit the top 5)
with torch.no_grad(): pass
if extra:
    exec("def fit" + open("diag_a.py").read().split("def fit")[1].split("la3 = ")[0])
    la3 = log_alpha_with_expected_gate(1 / (1 + math.exp(3.0)))
    out["variants"] = [fit("from_minus3_no_price", la3, price_factor=0.0, trace_every=500), fit("from_plus2_epoch_sampling", 2.0, trace_every=500),
                       fit("from_plus2_epoch_sampling_6000", 2.0, epochs=6000, trace_every=500)]
json.dump(out, open(f"diag_a2_seed{seed}_P{P}.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "variants"}))
