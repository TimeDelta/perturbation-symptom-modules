"""Diagnostics for check B (read-only use of the repository's code).
Worlds: 'original' (as built: planted functions on unflipped responses) and 'flipped_planted' (the same world with every
planted function taken over the members' responses multiplied by the sign 9.158 (8)/(17) gives them, signs from the true
members' profiles over the 1200 training rows; labels redrawn from a generator of their own).
Extra arms on the original world: signs forced to +1 for the key-bias arm (= an unflipped attention with a type key bias)."""
import sys, json, math, multiprocessing
import numpy as np, torch
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
import experiments.run_planted_head_checks as hc
from experiments.run_planted_module_readout_test import WorldSettings, PlantedWorld, build_world, trimmed_world

def flipped_planted_world(seed, P):
    ws = WorldSettings(); total = 1200 + ws.num_test_perturbations
    world = hc.with_least_moved_modules(build_world(ws, total, seed), ws, seed)
    members = torch.from_numpy(world.module_members)
    signs = hc.member_signs(world, slice(0, 1200), world.module_members, 3)  # [K, M]
    values, reached = world.scaled_response[:, members] * signs[None], world.reached[:, members]
    member_type = torch.from_numpy(world.node_type)[members]
    z = torch.stack([hc.module_value_of_kind(kind, values[:, k], reached[:, k], member_type[k]) for k, kind in enumerate(world.module_kind)], dim=1)
    act = hc.planted_activation(z, world.planted_module_reached, ws)
    prob = 1.0 - (1.0 - ws.planted_leak) * (1.0 - ws.planted_link * act)
    g = np.random.default_rng([seed, 19_000])
    labels = torch.from_numpy(g.random(prob.shape) < prob.numpy()).float()
    w = PlantedWorld(world.signed_adjacency, world.node_type, world.module_members, world.module_kind, world.module_boundary,
                     world.scaled_response, world.reached, z, world.planted_module_reached, prob, labels)
    return trimmed_world(w, P, ws.num_test_perturbations)

def job(spec):
    torch.set_num_threads(1)
    world_name, arm, churn, P, seed, epochs, force_unflipped = spec
    world = flipped_planted_world(seed, P) if world_name == "flipped_planted" else hc.attention_check_world(seed, 1200, P, WorldSettings())
    real = hc.member_signs
    try:  # the patch is undone after the fit, and each worker runs one job only (maxtasksperchild=1), so no other job sees it
        if force_unflipped:
            hc.member_signs = lambda *a, **k: torch.ones_like(real(*a, **k))
        r = hc.fit_attention_check(world, arm, churn, P, seed, hc.AttentionCheckSettings(epochs=epochs))
    finally:
        hc.member_signs = real
    r["flipped_members_by_real_signs"] = [int(x) for x in (real(world, slice(0, P), world.module_members, 3) < 0).sum(dim=1)]
    r.update({"world": world_name, "epochs": epochs, "force_unflipped": force_unflipped})
    return r

if __name__ == "__main__":
    specs = []
    for seed in (0, 1, 2):
        for churn in (0.0, 0.2):
            for arm in hc.ATTENTION_ARMS:
                specs.append(("flipped_planted", arm, churn, 1200, seed, 300, False))
        specs.append(("original", "attention_with_type_key_bias", 0.0, 1200, seed, 300, True))
        specs.append(("original", "attention_unflipped", 0.0, 1200, seed, 1200, False))
        specs.append(("flipped_planted", "attention_as_ruled", 0.0, 1200, seed, 1200, False))
        specs.append(("flipped_planted", "attention_with_type_key_bias", 0.0, 1200, seed, 1200, False))
    out = []
    with multiprocessing.get_context("spawn").Pool(3, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(job, specs):
            out.append(r); print(r["world"], r["arm"], r["churn_rate"], r["seed"], r["epochs"], r["force_unflipped"], flush=True)
            json.dump(out, open("diag_b.json", "w"), indent=1)
