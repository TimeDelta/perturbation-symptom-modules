"""Second set of toy checks for held_out.md (Opus, 8 December 2026); imports the world of held_out_toys.py.
Mathematics only; synthetic. Run: python3 held_out_toys2.py > held_out_toys2_output.txt (from this folder)."""
from __future__ import annotations

import numpy as np
from scipy.stats import spearmanr

import held_out_toys as T


def disjoint_world(seed):
    world = T.make_world(seed)
    rng = np.random.default_rng(seed + 77)
    readable = np.setdiff1d(np.arange(T.N_NODES), world["held_targets"])
    order = rng.permutation(readable)
    world["modules"] = [order[k * T.MEMBERS:(k + 1) * T.MEMBERS] for k in range(T.N_MODULES)]
    return world


def run_world(label, world_fn, make_model, worlds=T.WORLDS, truth=T.truth_default):
    rows = []
    for w in range(worlds):
        world = world_fn(1000 + w)
        Xt = truth(world)
        Y, prob = T.plant_labels(world, Xt, np.random.default_rng(5000 + w))
        Xm = make_model(world, Xt)
        Zo, co, _ = T.fit(Xt, Y, world)
        Zm, cm, _ = T.fit(Xm, Y, world)
        so, sm = T.score(Zo, co, Y, prob, world), T.score(Zm, cm, Y, prob, world)
        rows.append((so[0], sm[0], so[1], sm[1], T.rel_err(Xm, Xt, world["held"])))
    T.report(label, rows)


def flip_disagreements(worlds=T.WORLDS):
    """How often an odd monotone per-node transform changes a member's assigned sign (sign of its training mean)."""
    changed, total = 0, 0
    for w in range(worlds):
        world = T.make_world(1000 + w)
        Xt = T.truth_default(world)
        Xm = np.sign(Xt) * np.abs(Xt) ** 0.5
        st, sm = T.member_signs(Xt, world), T.member_signs(Xm, world)
        for a, b in zip(st, sm):
            changed += int((a != b).sum())
            total += a.size
    print(f"A3 flip check: members whose assigned sign differs between x* and sign(x*)|x*|^0.5: {changed} of {total}")


def toy_C_fitted(random_split, worlds=T.WORLDS, H_true=0.3, H_init=3.0):
    grid = [0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 3.0, np.inf]
    rows = []
    for w in range(worlds):
        world = T.make_world(1000 + w, weak_into_targets=True, random_split=random_split)
        S = world["held_targets"]
        Xt = T.settle(world["G"], world["U"], S, H_true)
        Y, prob = T.plant_labels(world, Xt, np.random.default_rng(5000 + w))
        nlls = {H: T.fit(T.settle(world["G"], world["U"], S, H), Y, world)[2] for H in grid}
        best = min(nlls, key=nlls.get)
        if random_split is False and abs(nlls[H_init] - nlls[best]) < 1e-3:
            best = H_init  # a flat profile: gradient descent from H_init does not move
        Xm = T.settle(world["G"], world["U"], S, best)
        Zo, co, _ = T.fit(Xt, Y, world)
        Zm, cm, _ = T.fit(Xm, Y, world)
        so, sm = T.score(Zo, co, Y, prob, world), T.score(Zm, cm, Y, prob, world)
        rows.append((so[0], sm[0], so[1], sm[1], T.rel_err(Xm, Xt, world["held"])))
    T.report(f"C' H at the training fit ({'random' if random_split else 'target'} split)", rows)


def toy_C_strong(worlds=T.WORLDS, H_true=0.3, H_init=3.0):
    """As toy C, target split, but the held-out targets feed the module members strongly, so the unread saturating
    nodes upstream of the modules carry more of the score (item 39: they are never module support)."""
    rows, dnll = [], []
    for w in range(worlds):
        world = T.make_world(1000 + w, weak_into_targets=True)
        S = world["held_targets"]
        G = world["G"].copy()
        rng = np.random.default_rng(900 + w)
        for m in world["modules"]:
            for i in m:
                G[i, rng.choice(S)] = rng.choice([-1.0, 1.0]) * 0.6  # each member hears one held-out target
        world["G"] = G * min(1.0, 0.9 / max(abs(np.linalg.eigvals(G))))
        Xt = T.settle(world["G"], world["U"], S, H_true)
        Y, prob = T.plant_labels(world, Xt, np.random.default_rng(5000 + w))
        n3 = T.fit(T.settle(world["G"], world["U"], S, H_init), Y, world)[2]
        n03 = T.fit(Xt, Y, world)[2]
        dnll.append(n3 - n03)
        Xm = T.settle(world["G"], world["U"], S, H_init)
        Zo, co, _ = T.fit(Xt, Y, world)
        Zm, cm, _ = T.fit(Xm, Y, world)
        so, sm = T.score(Zo, co, Y, prob, world), T.score(Zm, cm, Y, prob, world)
        rows.append((so[0], sm[0], so[1], sm[1], T.rel_err(Xm, Xt, world["held"])))
    print(f"C'' strong feed: training NLL(H_init) - NLL(H_true) mean {np.mean(dnll):.3f} nats (max {np.max(dnll):.3f})")
    T.report("C'' unread saturating targets feeding every module member, H left at H_init", rows)


def toy_G(worlds=T.WORLDS, gamma=0.5):
    """Labels carry a component unrelated to the physiology (a reporting path driven by a perturbation attribute rho,
    standing for literature popularity). Compare the exact settle point with one distorted along rho."""
    for kappa in (0.0, 0.5, 1.0, 2.0):
        rows = []
        for w in range(worlds):
            world = T.make_world(1000 + w)
            Xt = T.truth_default(world)
            r = np.random.default_rng(3000 + w)
            rho = r.normal(0, 1, (T.N_PERT, 1))
            Zt = T.module_values(Xt, world, T.member_signs(Xt, world))
            q90 = np.quantile(np.abs(Zt), 0.9, axis=0)
            beta = np.log(0.05 / 0.95)
            act = 1 / (1 + np.exp(-((-beta / q90) * Zt + beta)))
            report_path = gamma / (1 + np.exp(-(2 * rho - 1)))
            prob = 1 - (1 - T.LEAK) * (1 - T.LINK * act) * (1 - report_path)
            Y = np.random.default_rng(5000 + w).random(prob.shape) < prob
            Xm = Xt * np.exp(kappa * rho)  # the settle point inflated along rho, the same factor at every node
            Zo, co, _ = T.fit(Xt, Y, world)
            Zm, cm, _ = T.fit(Xm, Y, world)
            so, sm = T.score(Zo, co, Y, prob, world), T.score(Zm, cm, Y, prob, world)
            rows.append((so[0], sm[0], so[1], sm[1], T.rel_err(Xm, Xt, world["held"])))
        T.report(f"G  labels with a reporting path; settle point x* exp({kappa} rho)", rows)


if __name__ == "__main__":
    print("== A4 with disjoint modules (overlap allowed by 9.158 (9) is what breaks the exact case) ==")
    run_world("A4' one scale per module, disjoint modules", disjoint_world, T.per_module_scale)
    run_world("A2' per-node scale, disjoint modules (control)", disjoint_world, T.per_node_scale)
    flip_disagreements()
    print()
    print("== C with the headroom at its training fit ==")
    toy_C_fitted(False)
    toy_C_fitted(True)
    toy_C_strong()
    print()
    print("== G: a better fit to physiology is not sufficient for a better label score ==")
    toy_G()
