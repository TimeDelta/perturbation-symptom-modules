"""How often does the flip of (8)/(17), as check B forms it, reverse a whole module's sign between churn draws?
For each module: signs on the true members (churn 0) as reference; over 200 churn draws at each rate, the share of the
retained true members whose sign agrees with the reference. A draw is a 'global reversal' when under half agree."""
import sys, json, numpy as np, torch
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
import experiments.run_planted_head_checks as hc
from experiments.run_planted_module_readout_test import WorldSettings, churned_members
out = {}
for seed in (0, 1, 2):
    world = hc.attention_check_world(seed, 1200, 1200, WorldSettings())
    rows = slice(0, 1200)
    ref = hc.member_signs(world, rows, world.module_members, 3).numpy()
    for churn in (0.2, 0.4):
        g = np.random.default_rng([seed, 777]); rev = np.zeros(len(world.module_kind)); partial = np.zeros(len(world.module_kind))
        draws = 200
        for _ in range(draws):
            members = churned_members(world, churn, g)
            signs = hc.member_signs(world, rows, members, 3).numpy()
            for k in range(len(world.module_kind)):
                kept = members[k] == world.module_members[k]
                agree = (signs[k][kept] == ref[k][kept]).mean()
                rev[k] += agree < 0.5; partial[k] += (agree >= 0.5) and (agree < 1.0)
        rev /= draws; partial /= draws
        out[f"seed{seed}_churn{churn}"] = {"mean_share_of_draws_with_global_reversal": float(rev.mean()), "modules_reversing_in_over_10pct_of_draws": int((rev > 0.1).sum()),
            "modules_never_reversing": int((rev == 0).sum()), "modules": len(rev), "mean_share_of_draws_with_some_member_sign_changed_without_reversal": float(partial.mean()),
            "per_module_reversal_share": [round(float(x), 2) for x in rev]}
        print(seed, churn, {k: v for k, v in out[f"seed{seed}_churn{churn}"].items() if k != "per_module_reversal_share"}, flush=True)
json.dump(out, open("diag_b_signs.json", "w"), indent=1)
