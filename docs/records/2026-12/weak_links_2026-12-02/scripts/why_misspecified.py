"""Why the price pass's oracle form (sigmoid(scale * value + bias), value 0 where the module is not reached) cannot reach
the planted probabilities: compare its best possible activation with the planted activation, module by module."""
import sys, numpy as np, torch
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import LinkCheckSettings, link_check_world, planted_function_values, planted_activation
from experiments.run_planted_module_readout_test import WorldSettings, build_world
seed, P = int(sys.argv[1]), 300
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
world, sym = link_check_world(seed, 1200, P, ws, ls)
full = build_world(ws, 2200, seed)
act_planted = planted_activation(full.planted_value, full.planted_module_reached, ws)[:P]   # as planted_symptoms computes it (full world)
value = planted_function_values(world, slice(0, P), world.module_members)
print("planted_function_values equals world.planted_value on training rows:", bool(torch.allclose(value, world.planted_value[:P], atol=1e-6)))
reached = world.planted_module_reached[:P]
for k, kind in enumerate(world.module_kind):
    rv = full.planted_value[full.planted_module_reached[:, k], k]; q = torch.quantile(rv, 0.75); sd = rv.std()
    unreached = ~reached[:, k]
    a_form_unreached = torch.sigmoid(-4 * q / sd)   # what the oracle form gives a row with value 0 when scale, bias are the planted ones
    print(f"{k:2d} {kind:22s} reach {float(reached[:, k].float().mean()):.2f} planted threshold q {float(q):+.3f} sd {float(sd):.3f} | activation the form gives an unreached row {float(a_form_unreached):.3f} (planted: 0) | unreached rows {int(unreached.sum())}")
