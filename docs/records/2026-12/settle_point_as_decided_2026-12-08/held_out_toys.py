"""Toy checks for held_out.md (Opus, 8 December 2026). Mathematics only: every network, number and label here is
synthetic and stands for no pathway. Run: python3 -I held_out_toys.py > held_out_toys_output.txt

A planted "physiology" gives each perturbation a true steady state x*(p). Symptoms are planted from fixed modules of
x* through a noisy-OR of one module each (link 0.9, leak 0.05). The model is given the true module memberships (so
module error is excluded) and a settle point h(p) that departs from x*(p) in one controlled way at a time. Members
are flipped by the sign of each member's mean over the training rows of the field being read (9.158 (8), (17)).
The head fitted on training perturbations is a scale and a bias per symptom on its module's value (9.158 (18)'s
scale and bias), by logistic regression. Held-out perturbations are drawn by a target partition in the manner of
item 25: a perturbation is held out when any of its seeds is one of the held-out target nodes (one seventh of nodes).
Modules never hold a held-out target node (in the manner of item 39: a node only held-out seeds drive is not read).

Reported per condition, averaged over WORLDS worlds:
  AUPRC      mean over symptoms of average precision on the held-out perturbations (item 38's macro reading, model
             only; symptoms with fewer than 5 held-out positives skipped, as minimum_positives_to_score does)
  spearman   mean over symptoms of Spearman(model score, true symptom probability) on the held-out perturbations
  state_err  ||h - x*|| / ||x*|| over the held-out perturbations (the settle-point error itself)
"""
from __future__ import annotations

import numpy as np
from scipy.stats import spearmanr
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, log_loss

N_NODES = 80
N_PERT = 1400
N_MODULES = 8
MEMBERS = 5
HELD_OUT_TARGET_FRACTION = 1 / 7
LEAK, LINK = 0.05, 0.9
WORLDS = 20


def make_world(seed: int, weak_into_targets: bool = False, random_split: bool = False):
    rng = np.random.default_rng(seed)
    mask = rng.random((N_NODES, N_NODES)) < 0.06
    np.fill_diagonal(mask, False)
    G = mask * rng.choice([-1.0, 1.0], size=mask.shape) * rng.uniform(0.3, 1.0, size=mask.shape)
    G *= 0.6 / max(abs(np.linalg.eigvals(G)))  # a stable linear core, spectral radius 0.6
    held_targets = rng.choice(N_NODES, size=int(round(N_NODES * HELD_OUT_TARGET_FRACTION)), replace=False)
    if weak_into_targets:
        G[held_targets, :] *= 0.05  # other perturbations reach the held-out targets only weakly
    U = np.zeros((N_PERT, N_NODES))
    seeds = []
    for p in range(N_PERT):
        k = rng.integers(1, 4)
        s = rng.choice(N_NODES, size=k, replace=False)
        U[p, s] = rng.choice([-1.0, 1.0], size=k) * rng.uniform(0.1, 1.0, size=k)
        seeds.append(s)
    held = np.array([np.isin(s, held_targets).any() for s in seeds])
    if random_split:  # the same share held out, but drawn at random, so training rows also seed the targets
        perm = rng.permutation(N_PERT)
        held = np.zeros(N_PERT, bool)
        held[perm[: int(round(0.256 * N_PERT))]] = True
    readable = np.setdiff1d(np.arange(N_NODES), held_targets)
    modules = [rng.choice(readable, size=MEMBERS, replace=False) for _ in range(N_MODULES)]
    return dict(G=G, U=U, held=held, held_targets=held_targets, modules=modules, seeds=seeds)


def settle(G, U, sat_nodes=None, H=np.inf, iters=300):
    """Steady state of h = N(G h + u): linear except that nodes in sat_nodes pass their total input through
    H tanh(./H). Plain iteration; a contraction here (rho(G) = 0.6, tanh 1-Lipschitz)."""
    X = np.zeros_like(U)
    for _ in range(iters):
        Z = X @ G.T + U
        if sat_nodes is not None and np.isfinite(H):
            Z[:, sat_nodes] = H * np.tanh(Z[:, sat_nodes] / H)
        X = Z
    return X


def truth_default(world):
    return np.tanh(settle(world["G"], world["U"]))  # a linear core, then a saturating map at every node


def member_signs(X, world):
    tr = ~world["held"]
    return [np.sign(X[tr][:, m].mean(0) + 1e-12) for m in world["modules"]]


def module_values(X, world, signs, pool="mean", q=2.0):
    vals = []
    for m, s in zip(world["modules"], signs):
        V = X[:, m] * s
        if pool == "mean":
            vals.append(V.mean(1))
        else:  # attention whose first key is |v| with no parameter (9.158 (18)), query q fixed
            w = np.exp(q * np.abs(V))
            w /= w.sum(1, keepdims=True)
            vals.append((w * V).sum(1))
    return np.stack(vals, 1)


def plant_labels(world, Xtrue, rng):
    Zt = module_values(Xtrue, world, member_signs(Xtrue, world))
    q90 = np.quantile(np.abs(Zt), 0.9, axis=0)
    beta = np.log(0.05 / 0.95)
    act = 1 / (1 + np.exp(-((-beta / q90) * Zt + beta)))
    prob = 1 - (1 - LEAK) * (1 - LINK * act)
    return rng.random(prob.shape) < prob, prob


def fit(Xmodel, Y, world, pool="mean", train_mask=None):
    tr = ~world["held"] if train_mask is None else train_mask
    Zm = module_values(Xmodel, world, member_signs(Xmodel, world), pool=pool)
    clfs, nll = [], 0.0
    for k in range(N_MODULES):
        clf = LogisticRegression(C=1e6, max_iter=3000).fit(Zm[tr, k:k + 1], Y[tr, k])
        nll += log_loss(Y[tr, k], clf.predict_proba(Zm[tr, k:k + 1])[:, 1], normalize=False)
        clfs.append(clf)
    return Zm, clfs, nll


def score(Zm, clfs, Y, prob, world):
    held = world["held"]
    aps, rhos = [], []
    for k, clf in enumerate(clfs):
        s = clf.decision_function(Zm[held, k:k + 1])
        if Y[held, k].sum() >= 5:
            aps.append(average_precision_score(Y[held, k], s))
        rhos.append(spearmanr(s, prob[held, k]).correlation)
    return np.mean(aps), np.nanmean(rhos)


def rel_err(Xm, Xt, held):
    return np.linalg.norm(Xm[held] - Xt[held]) / np.linalg.norm(Xt[held])


def report(label, rows):
    o = np.array(rows)
    print(f"{label:70s} AUPRC oracle {o[:,0].mean():.4f} model {o[:,1].mean():.4f} diff {o[:,1].mean()-o[:,0].mean():+.4f} "
          f"(sd over worlds {np.std(o[:,1]-o[:,0]):.4f}) | spearman oracle {o[:,2].mean():.3f} model {o[:,3].mean():.3f} | "
          f"state_err {o[:,4].mean():.3f}")


def run(label, make_model, pool="mean", worlds=WORLDS, **world_kw):
    rows = []
    for w in range(worlds):
        world = make_world(1000 + w, **world_kw)
        Xt = truth_default(world)
        Y, prob = plant_labels(world, Xt, np.random.default_rng(5000 + w))
        Xm = make_model(world, Xt)
        Zo, co, _ = fit(Xt, Y, world, pool)
        Zm, cm, _ = fit(Xm, Y, world, pool)
        so, sm = score(Zo, co, Y, prob, world), score(Zm, cm, Y, prob, world)
        rows.append((so[0], sm[0], so[1], sm[1], rel_err(Xm, Xt, world["held"])))
    report(label, rows)


def per_node_scale(world, X):
    return X * np.random.default_rng(7).lognormal(0, 0.7, N_NODES)


def per_module_scale(world, X):
    c = np.ones(N_NODES)
    r = np.random.default_rng(8)
    for m in world["modules"]:
        c[m] = r.lognormal(0, 1.0)  # one factor for all members of a module (modules may overlap: last one wins)
    return X * c


def module_uniform_sign(world, X):
    c = np.ones(N_NODES)
    for m in world["modules"][::2]:
        c[m] = -1.0  # every member of every second module has the wrong sign
    return X * c


def input_factor(sd):
    def make(world, X):
        a = np.random.default_rng(11).lognormal(0, sd, (N_PERT, 1))
        return np.tanh(settle(world["G"], a * world["U"]))  # the input of each perturbation off by its own factor
    return make


def toy_B2(sd, worlds=WORLDS):
    """Per-perturbation offsets fitted: training perturbations enter at their true size (as a fitted per-pair offset of
    37h would let them), held-out ones keep the error (their offsets get no gradient)."""
    rows = []
    for w in range(worlds):
        world = make_world(1000 + w)
        Xt = truth_default(world)
        Y, prob = plant_labels(world, Xt, np.random.default_rng(5000 + w))
        a = np.random.default_rng(11).lognormal(0, sd, (N_PERT, 1))
        a[~world["held"]] = 1.0
        Xm = np.tanh(settle(world["G"], a * world["U"]))
        Zo, co, _ = fit(Xt, Y, world)
        Zm, cm, _ = fit(Xm, Y, world)
        so, sm = score(Zo, co, Y, prob, world), score(Zm, cm, Y, prob, world)
        rows.append((so[0], sm[0], so[1], sm[1], rel_err(Xm, Xt, world["held"])))
    report(f"B2 as B (sd {sd}) but training inputs corrected by fitted offsets", rows)


def toy_C(random_split: bool, worlds=WORLDS, H_true=0.3, H_init=3.0):
    """A learned headroom H shared by the held-out target nodes (a 'relation type' of its own). Truth saturates them
    at H_true; the model starts at H_init. Training NLL profile over H says whether training rows identify H."""
    grid = [0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 3.0, np.inf]
    rows, dnll, picked = [], [], []
    for w in range(worlds):
        world = make_world(1000 + w, weak_into_targets=True, random_split=random_split)
        T = world["held_targets"]
        Xt = settle(world["G"], world["U"], T, H_true)
        Y, prob = plant_labels(world, Xt, np.random.default_rng(5000 + w))
        nlls = {}
        for H in grid:
            _, _, nll = fit(settle(world["G"], world["U"], T, H), Y, world)
            nlls[H] = nll
        dnll.append(nlls[H_init] - nlls[H_true])
        picked.append(min(nlls, key=nlls.get))
        Xm = settle(world["G"], world["U"], T, H_init)
        Zo, co, _ = fit(Xt, Y, world)
        Zm, cm, _ = fit(Xm, Y, world)
        so, sm = score(Zo, co, Y, prob, world), score(Zm, cm, Y, prob, world)
        rows.append((so[0], sm[0], so[1], sm[1], rel_err(Xm, Xt, world["held"])))
    split = "random split (training also seeds the targets)" if random_split else "target split (only held-out rows seed the targets)"
    print(f"C  {split}: training NLL(H_init={H_init}) - NLL(H_true={H_true}) = mean {np.mean(dnll):.2f} nats "
          f"(min {np.min(dnll):.2f}, max {np.max(dnll):.2f}); grid minimiser of training NLL per world: {picked}")
    report(f"C  model left at H_init = {H_init}, {('random' if random_split else 'target')} split", rows)


def toy_F(worlds=5):
    """Module growth reads |cos| between node profiles over training rows (9.158 (8), (10)). Which errors change it?"""
    for name, make in [("A1 global scale", lambda wd, X: 0.3 * X), ("A2 per-node scale", per_node_scale),
                       ("A3 per-node sqrt", lambda wd, X: np.sign(X) * np.abs(X) ** 0.5),
                       ("B per-perturbation input factor sd 0.5", input_factor(0.5))]:
        dmax, rho = [], []
        for w in range(worlds):
            world = make_world(1000 + w)
            Xt = truth_default(world)
            Xm = make(world, Xt)
            tr = ~world["held"]

            def abscos(X):
                P = X[tr].T  # node profiles over training rows
                n = np.linalg.norm(P, axis=1, keepdims=True) + 1e-15
                return np.abs((P / n) @ (P / n).T)
            Ct, Cm = abscos(Xt), abscos(Xm)
            iu = np.triu_indices(N_NODES, 1)
            dmax.append(np.max(np.abs(Ct[iu] - Cm[iu])))
            rho.append(spearmanr(Ct[iu], Cm[iu]).correlation)
        print(f"F  {name:42s} max |delta |cos|| over node pairs {np.mean(dmax):.2e}; Spearman of |cos| entries {np.mean(rho):.4f}")


if __name__ == "__main__":
    print("== Toy A: shared errors (one map for every perturbation), head refitted on training rows ==")
    run("A1 global scale h = 0.3 x*", lambda wd, X: 0.3 * X)
    run("A4 one scale per module, c_m ~ lognormal(0, 1), same for all perturbations", per_module_scale)
    run("A5 every member of every second module with the wrong sign", module_uniform_sign)
    run("A2 per-node scale c_i ~ lognormal(0, 0.7), mean reduce", per_node_scale)
    run("A2b per-node scale, |v|-keyed attention reduce (q = 2)", per_node_scale, pool="attention")
    run("A3 per-node monotone transform h = sign(x)|x|^0.5", lambda wd, X: np.sign(X) * np.abs(X) ** 0.5)
    print()
    print("== Toy B: perturbation-specific errors (each perturbation's input off by its own factor) ==")
    for sd in (0.25, 0.5, 1.0):
        run(f"B  input factor a_p ~ lognormal(0, {sd})", input_factor(sd))
    toy_B2(0.5)
    print()
    print("== Toy C: a learned headroom that only held-out perturbations exercise ==")
    toy_C(random_split=False)
    toy_C(random_split=True)
    print()
    print("== Toy F: which errors move the |cos| similarity that module growth reads ==")
    toy_F()
