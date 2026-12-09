"""Identifiability of grouped learned parameters from binary labels (pass of 9 December 2026).

Test values only, not physiology. Synthetic graphs with the decided readout's character: binary present/absent labels
from a noisy-OR head on module values (noisy_or_pathway_module_model.py:17 and :232-233), whole perturbations.
Checks I1 ... I9; each prints its own header. Standard errors are asymptotic (inverse Fisher information at the planted
values, nuisance parameters learned unless stated), with profile-likelihood widths and replicate fits in I4.
"""
import sys
import time
import numpy as np
from scipy.optimize import minimize

T0 = time.time()
np.seterr(over="ignore", divide="ignore", invalid="ignore")
rng = np.random.default_rng(20261209)


def hdr(s):
    print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)


def f(x, e):
    """9.81 note (2)'s per-edge map (OD:201)."""
    return e * x / (1 + (1 - e) * x)


def sig(z):
    return 1 / (1 + np.exp(-z))


def logit(p):
    return np.log(p / (1 - p))


def jac(fun, theta, h=1e-6):
    p0 = fun(theta)
    J = np.empty((p0.size, theta.size))
    for j in range(theta.size):
        a, b = theta.copy(), theta.copy()
        a[j] += h
        b[j] -= h
        J[:, j] = (fun(a) - fun(b)).ravel() / (2 * h)
    return p0.ravel(), J


def fisher_binary(p, J):
    w = 1 / np.clip(p * (1 - p), 1e-12, None)
    return (J * w[:, None]).T @ J


def se_of(I, idx, tol=1e-10):
    """SE of the parameters idx with every other parameter of I learned. inf where a null direction of I loads on it."""
    I = (I + I.T) / 2
    ev, V = np.linalg.eigh(I)
    top = ev.max()
    if top <= 0:
        return np.full(np.atleast_1d(idx).size, np.inf), 0.0
    keep = ev > tol * top
    cov = (V[:, keep] / ev[keep]) @ V[:, keep].T
    null = V[:, ~keep]
    out = []
    for i in np.atleast_1d(idx):
        if null.shape[1] and np.abs(null[i]).max() > 1e-4:
            out.append(np.inf)
        else:
            out.append(float(np.sqrt(cov[i, i])))
    return np.array(out), float(ev.min() / top)


def se_lin(I, vec, tol=1e-10):
    """SE of the linear combination vec . theta with every parameter of I learned; inf where a null direction loads on it."""
    I = (I + I.T) / 2
    ev, V = np.linalg.eigh(I)
    top = ev.max()
    if top <= 0:
        return np.inf
    keep = ev > tol * top
    null = V[:, ~keep]
    if null.shape[1] and np.abs(null.T @ vec).max() > 1e-4 * np.linalg.norm(vec):
        return np.inf
    cov = (V[:, keep] / ev[keep]) @ V[:, keep].T
    return float(np.sqrt(vec @ cov @ vec))


def fmt(v):
    v = np.atleast_1d(v)
    return ", ".join("inf" if not np.isfinite(a) else f"{a:.3g}" for a in v)


# ---------------------------------------------------------------- the head (decided character): noisy-OR over modules
K_MOD, S_SYM = 2, 4


def head_default(c=5.0):
    cvec = np.array([c, -c])
    b = np.array([-1.0, -1.0])
    link = np.full((K_MOD, S_SYM), -3.0)
    link[0, :2] = 1.0
    link[1, 2:] = 1.0
    leak = np.full(S_SYM, -2.5)
    return np.concatenate([cvec, b, link.ravel(), leak])


N_HEAD = 2 * K_MOD + K_MOD * S_SYM + S_SYM


def noisy_or(M, hp):
    c, b = hp[:K_MOD], hp[K_MOD:2 * K_MOD]
    L = sig(hp[2 * K_MOD:2 * K_MOD + K_MOD * S_SYM].reshape(K_MOD, S_SYM))
    leak = sig(hp[2 * K_MOD + K_MOD * S_SYM:])
    a = sig(c[None, :] * M + b[None, :])
    log_no = np.log1p(-leak)[None, :] + np.log1p(-np.clip(a[:, :, None] * L[None], 0, 1 - 1e-12)).sum(1)
    return 1 - np.exp(log_no)


def draw_sizes(regime, n, r=rng):
    if regime == "small":
        return r.uniform(-0.1, 0.1, n)
    if regime == "moderate":
        return r.uniform(-0.5, 0.5, n)
    if regime == "large":
        return r.uniform(-0.95, 3.0, n)
    if regime == "losses":
        return -np.ones(n)
    if regime == "losses+small":
        return np.where(r.random(n) < 0.5, -1.0, r.uniform(-0.1, 0.1, n))
    if regime == "losses+large":
        return np.where(r.random(n) < 0.5, -1.0, r.uniform(-0.95, 3.0, n))
    raise ValueError(regime)


REGIMES = ["small", "moderate", "large", "losses", "losses+small", "losses+large"]

# =====================================================================================================================
def sec_I1():
    hdr("I1 the per-edge map: what a perturbation of size x can say about e (derived here, checked here)")
    es = np.array([0.1, 0.3, 0.5, 0.8, 1.0])
    print("f(-1, e) for e =", es, "->", f(-1.0, es), " (a complete loss passes every edge map as -1, whatever e: OD:201)")
    xs = np.array([-0.9, -0.5, -0.1, 0.1, 0.5, 2.0])
    e0 = 0.5
    dfde_fd = (f(xs, e0 + 1e-6) - f(xs, e0 - 1e-6)) / 2e-6
    dfde_cf = xs * (1 + xs) / (1 + (1 - e0) * xs) ** 2
    print("df/de at e 0.5, finite difference:", np.round(dfde_fd, 6))
    print("df/de closed form x(1+x)/(1+(1-e)x)^2:", np.round(dfde_cf, 6), " max |diff|", f"{np.abs(dfde_fd - dfde_cf).max():.2e}")
    resid = dfde_cf - f(xs, e0) / e0
    resid_cf = e0 * xs ** 2 / (1 + (1 - e0) * xs) ** 2
    print("df/de - f/e (the part a free scale cannot absorb):", np.round(resid, 6), "; closed form e x^2/(1+(1-e)x)^2:",
          np.round(resid_cf, 6), f" max |diff| {np.abs(resid - resid_cf).max():.2e}")
    print("so with the scale known the information on e grows like x^2 near rest (df/de ~ x), with a free scale like x^4")
    for x in [0.2, 0.1, 0.05, 0.025]:
        # continuous readout c f(x, e) + noise, one observation at +x and one at -x, sigma 1: Fisher for (c, e)
        xx = np.array([x, -x])
        c0 = 1.0
        Jc = f(xx, e0)
        Je = c0 * xx * (1 + xx) / (1 + (1 - e0) * xx) ** 2
        I = np.array([[Jc @ Jc, Jc @ Je], [Jc @ Je, Je @ Je]])
        se_known = 1 / np.sqrt(I[1, 1])
        se_free = np.sqrt(np.linalg.inv(I)[1, 1])
        print(f"  x = +-{x}: SE(e) scale known {se_known:.4g} (x * SE = {x * se_known:.4g}); scale free {se_free:.4g} "
              f"(x^2 * SE = {x ** 2 * se_free:.4g})")
    x_loss = np.array([-1.0, 0.1, -0.1])
    Jc = f(x_loss, e0)
    Je = x_loss * (1 + x_loss) / (1 + (1 - e0) * x_loss) ** 2
    I = np.array([[Jc @ Jc, Jc @ Je], [Jc @ Je, Je @ Je]])
    print(f"  one complete loss plus +-0.1, scale free: SE(e) {np.sqrt(np.linalg.inv(I)[1, 1]):.4g} (against "
          f"{np.sqrt(np.linalg.inv(np.array([[Jc[1:] @ Jc[1:], Jc[1:] @ Je[1:]], [Jc[1:] @ Je[1:], Je[1:] @ Je[1:]]]))[1, 1]):.4g} without the loss): "
          "the loss pins the scale, the small perturbations then read e")


    # =====================================================================================================================


# Depth-1 design: E edges, edge i from its own source s_i to its own target t_i, one relation (gain g), weight w = 1,
# target i in module i % 2; each perturbation moves one source by x (a seed, held), the head reads the modules.
def depth1_setup(E, n_per_edge, regime, r=rng, e_true=None, g=0.5, c=5.0):
    edge_of = np.repeat(np.arange(E), n_per_edge)
    x = draw_sizes(regime, edge_of.size, r)
    e_true = np.full(E, 0.5) if e_true is None else e_true
    return dict(E=E, edge_of=edge_of, x=x, module=np.arange(E) % K_MOD, theta=np.concatenate([e_true, [g], head_default(c)]))


def depth1_probs(theta, d, form="mult"):
    E = d["E"]
    e, g, hp = theta[:E], theta[E], theta[E + 1:]
    ei = e[d["edge_of"]]
    if form == "mult":
        y = g * f(d["x"], ei)
    elif form == "exp":  # (1 + f)^g with 1 + f = (1 + x)/(1 + (1 - e)x) written exactly, so a loss gives 0^g = 0
        y = ((1 + d["x"]) / (1 + (1 - ei) * d["x"])) ** g - 1
    elif form == "inside":
        y = f(g * d["x"], ei)
    M = np.zeros((d["x"].size, K_MOD))
    M[np.arange(d["x"].size), d["module"][d["edge_of"]]] = y
    return noisy_or(M, hp)


def depth1_fisher(d, form="mult"):
    p, J = jac(lambda t: depth1_probs(t, d, form), d["theta"])
    return fisher_binary(p, J)


def group_fisher(I_full, E, groups, learn_g, learn_head):
    """Fisher information of (group e's, [g], [head]) from the per-edge Fisher I_full: a group's column is the sum of
    its edges' columns (chain rule); edges in no group keep their e known (fixed)."""
    T = np.zeros((I_full.shape[0], 0))
    for gidx in groups:
        v = np.zeros(I_full.shape[0])
        v[gidx] = 1.0
        T = np.column_stack([T, v])
    if learn_g:
        v = np.zeros(I_full.shape[0]); v[E] = 1.0
        T = np.column_stack([T, v])
    if learn_head:
        for j in range(E + 1, I_full.shape[0]):
            v = np.zeros(I_full.shape[0]); v[j] = 1.0
            T = np.column_stack([T, v])
    return T.T @ I_full @ T


def group_se(I_full, E, groups, learn_g, learn_head):
    """SE of each group's e (see group_fisher)."""
    return se_of(group_fisher(I_full, E, groups, learn_g, learn_head), np.arange(len(groups)))


def sec_I2():
    hdr("I2 (a) per-edge learned e (the reference the owner excluded): SE of one edge's e, depth-1 design, 100 edges, "
        "noisy-OR head (c 5), planted e 0.5, g 0.5; median over 10 draws")
    print("nuisance settings: N0 head and gain known; N1 head learned, gain known; N2 head and gain learned")
    for n in [2, 10, 50]:
        for regime in REGIMES:
            rows = {"N0": [], "N1": [], "N2": [], "all": []}
            for rep in range(10):
                d = depth1_setup(100, n, regime)
                I = depth1_fisher(d)
                rows["N0"].append(group_se(I, 100, [np.array([0])], False, False)[0][0])
                rows["N1"].append(group_se(I, 100, [np.array([0])], False, True)[0][0])
                rows["N2"].append(group_se(I, 100, [np.array([0])], True, True)[0][0])
                if n == 10 and rep < 3:
                    se_all_edges = group_se(I, 100, [np.array([i]) for i in range(100)], False, True)[0]
                    rows["all"].append(np.median(se_all_edges))
            extra = f"; all 100 edges per-edge learned with the head (N1): median SE {np.median(rows['all']):.3g}" if rows["all"] else ""
            print(f"n {n:>2} perturbations on the edge, {regime:>12}: SE(e_edge) N0 {fmt(np.median(rows['N0']))}, "
                  f"N1 {fmt(np.median(rows['N1']))}, N2 {fmt(np.median(rows['N2']))}{extra}")
    print("an edge that no training perturbation moves (its movers all held out whole) has no information: SE inf, and its "
          "per-edge value stays where it was initialised")



def sec_I3():
    hdr("I3 (b) a group-learned e shared by k edges: SE(e_group) against k and n, depth-1 design (100 edges, the other "
        "edges' e known), noisy-OR head; median over 10 draws")
    for c in [5.0, 15.0]:
        print(f"-- head readout slope c = {c}")
        for regime in REGIMES:
            line = []
            for k in [1, 5, 20, 100]:
                vals = {"N0": [], "N1": [], "N2": []}
                for rep in range(10):
                    d = depth1_setup(100, 10, regime, c=c)
                    I = depth1_fisher(d)
                    gidx = np.arange(k)
                    vals["N0"].append(group_se(I, 100, [gidx], False, False)[0][0])
                    vals["N1"].append(group_se(I, 100, [gidx], False, True)[0][0])
                    vals["N2"].append(group_se(I, 100, [gidx], True, True)[0][0])
                line.append(f"k {k:>3}: N0 {fmt(np.median(vals['N0']))} N1 {fmt(np.median(vals['N1']))} N2 {fmt(np.median(vals['N2']))}")
            print(f"{regime:>12} (n 10 per edge) | " + " | ".join(line))
    print("-- scaling check: SE x sqrt(k n) should be constant if information adds over edges and perturbations (N1, c 5)")
    for regime in ["moderate", "losses+large", "small"]:
        out = []
        for k, n in [(1, 10), (5, 10), (20, 10), (100, 10), (20, 2), (20, 50)]:
            v = []
            for rep in range(10):
                d = depth1_setup(100, n, regime)
                I = depth1_fisher(d)
                v.append(group_se(I, 100, [np.arange(k)], False, True)[0][0])
            out.append(f"(k {k}, n {n}) {np.median(v) * np.sqrt(k * n):.3g}")
        print(f"{regime:>12}: SE * sqrt(k n): " + "; ".join(out))
    print("-- every edge in a group (100 edges in 100/k groups of k, all learned), head learned, gain known (N1), c 5: SE of "
          "one group's e, and SE of the log-ratio log e_G1 - log e_G2 of two groups (median over 10 draws; with k = 1 the two "
          "edges are read by the same module)")
    for regime in REGIMES:
        out = []
        for k in [1, 5, 20, 50, 100]:
            one, ratio = [], []
            for rep in range(10):
                d = depth1_setup(100, 10, regime)
                I = depth1_fisher(d)
                groups = [np.arange(i, i + k) for i in range(0, 100, k)]
                Ig = group_fisher(I, 100, groups, False, True)
                one.append(se_of(Ig, [0])[0][0])
                if k < 100:
                    v = np.zeros(Ig.shape[0])
                    other = 2 if k == 1 else 1  # with k = 1, edge 2 is read by the same module as edge 0 (edge 1 is not)
                    v[0], v[other] = 1 / 0.5, -1 / 0.5
                    ratio.append(se_lin(Ig, v))
            out.append(f"k {k:>3}: SE(e_G) {fmt(np.median(one))}, SE(log ratio) {fmt(np.median(ratio)) if ratio else '-'}")
        print(f"{regime:>12} | " + " | ".join(out))
    print(f"[elapsed {time.time() - T0:.0f} s]")


# =====================================================================================================================
def nll_binary(p, yobs):
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -np.sum(yobs * np.log(p) + (1 - yobs) * np.log1p(-p))


def fit_group_e(d, yobs, gidx, e_fixed=None, theta_start=None):
    """MLE of (e_group, head) with the other edges' e and the gain held; e_fixed fixes e_group (a profile point)."""
    E = d["E"]
    base = d["theta"].copy() if theta_start is None else theta_start.copy()

    def unpack(z):
        t = base.copy()
        if e_fixed is None:
            t[gidx] = z[0]
            t[E + 1:] = z[1:]
        else:
            t[gidx] = e_fixed
            t[E + 1:] = z
        return t

    z0 = np.concatenate([[base[gidx[0]]], base[E + 1:]]) if e_fixed is None else base[E + 1:].copy()
    bounds = ([(0.01, 1.0)] if e_fixed is None else []) + [(None, None)] * N_HEAD
    res = minimize(lambda z: nll_binary(depth1_probs(unpack(z), d).ravel(), yobs), z0, method="L-BFGS-B",
                   bounds=bounds, options=dict(maxiter=500))
    return res.fun, unpack(res.x)


def sec_I4():
    hdr("I4 profile likelihood and replicate fits for a group e (depth-1, 100 edges, n 10 per edge, head learned, "
        "gain known; labels simulated from the planted model; 95% profile interval where 2 * drop in log-likelihood "
        "<= 3.84, searched on e in [0.01, 1])")
    r = np.random.default_rng(77)
    grid = np.concatenate([np.linspace(0.01, 0.2, 5), np.linspace(0.25, 1.0, 16)])
    for k, regime in [(20, "small"), (20, "moderate"), (20, "losses+large"), (100, "losses+large"), (100, "large")]:
        d = depth1_setup(100, 10, regime, r=r)
        p = depth1_probs(d["theta"], d).ravel()
        yobs = (r.random(p.size) < p).astype(float)
        gidx = np.arange(k)
        I = depth1_fisher(d)
        se = group_se(I, 100, [gidx], False, True)[0][0]
        best, th = fit_group_e(d, yobs, gidx)
        ehat = th[gidx[0]]
        prof = np.array([fit_group_e(d, yobs, gidx, e_fixed=eg, theta_start=th)[0] for eg in grid])
        best = min(best, prof.min())  # numerical guard: the optimum is the lowest value found
        inside = grid[2 * (prof - best) <= 3.84]
        lo, hi = inside.min(), inside.max()
        print(f"k {k:>3}, {regime:>12}: e_hat {ehat:.3f} (planted 0.5); Fisher SE {fmt(se)} (Wald 95% width "
              f"{fmt(2 * 1.96 * se)}); profile 95% interval on the grid [{lo:.2f}, {hi:.2f}]"
              f"{' = the whole searched range' if lo <= 0.01 and hi >= 1.0 else ''}; 2 * drop at the grid ends "
              f"{2 * (prof[0] - best):.2f} (e 0.01), {2 * (prof[-1] - best):.2f} (e 1.0)")
    for k, regime in [(20, "losses+large"), (100, "losses+large"), (100, "large")]:
        print(f"-- replicate fits: 30 label draws on one design, k {k}, {regime}; spread of e_hat against Fisher SE")
        d = depth1_setup(100, 10, regime, r=r)
        p = depth1_probs(d["theta"], d).ravel()
        gidx = np.arange(k)
        se = group_se(depth1_fisher(d), 100, [gidx], False, True)[0][0]
        est = []
        for rep in range(30):
            yobs = (r.random(p.size) < p).astype(float)
            est.append(fit_group_e(d, yobs, gidx)[1][0])
        est = np.array(est)
        q = np.quantile(est, [0.05, 0.25, 0.5, 0.75, 0.95])
        print("   e_hat quantiles (5, 25, 50, 75, 95%):", np.round(q, 3), f"; share at the bound 1.0: {np.mean(est > 0.999):.2f}; "
              f"share at the bound 0.01: {np.mean(est < 0.011):.2f}")
        print(f"   mean e_hat {est.mean():.3f}, SD {est.std(ddof=1):.3f}, IQR/1.349 {(q[3] - q[1]) / 1.349:.3f}, Fisher SE "
              f"{fmt(se)}; share within planted +- 1.96 SE {np.mean(np.abs(est - 0.5) <= 1.96 * se):.2f}")
    print(f"[elapsed {time.time() - T0:.0f} s]")


# =====================================================================================================================
def blend(m1, m2, lam):
    """math.md 2.6's mixture between the sum and the product of factors."""
    return (1 - lam) * (m1 + m2) + lam * ((1 + m1) * (1 + m2) - 1)


def genmean(ms, p, pis):
    """generalised mean of the factors 1 + m_i with shares pis (math.md 2.6 (a)); p = 0 is the geometric mean."""
    F = 1 + np.asarray(ms)
    if abs(p) < 1e-12:
        return np.exp(np.sum(pis[:, None] * np.log(F), 0)) - 1
    return np.sum(pis[:, None] * F ** p, 0) ** (1 / p) - 1


def logistic_head_se(y_fun, theta0, b0, b1, learn_head, n_interest=1):
    """Fisher SE of the first n_interest parameters for binary labels with logit b0 + b1 * y(theta)."""
    def probs(t):
        return sig(t[-2] + t[-1] * y_fun(t[:-2]))
    th = np.concatenate([theta0, [b0, b1]])
    p, J = jac(probs, th)
    I = fisher_binary(p, J)
    if not learn_head:
        I = I[:-2, :-2]
    return se_of(I, np.arange(n_interest))[0]


def sec_I5():
    hdr("I5 (c) a group-learned operator blend shared by k nodes")
    print("-- reproduce refute_math Q18 (math M16): one node, m1, m2 ~ U(-0.5, 0.5) moved together, N 500, planted lambda 1, "
          "logistic head b0 -1, median over 50 draws")
    r = np.random.default_rng(18)
    for b1 in [1.0, 3.0, 10.0]:
        known, learned = [], []
        for _ in range(50):
            m1, m2 = r.uniform(-0.5, 0.5, 500), r.uniform(-0.5, 0.5, 500)
            yf = lambda t: blend(m1, m2, t[0])
            known.append(logistic_head_se(yf, np.array([1.0]), -1.0, b1, False)[0])
            learned.append(logistic_head_se(yf, np.array([1.0]), -1.0, b1, True)[0])
        print(f"   head slope b1 {b1:>4}: SE(lambda) head known {np.median(known):.3f}, head learned {np.median(learned):.3f}")
    print("   (refute_math Q18: 0.506 (b1 3, known), 0.563 (b1 3, learned), 0.253 (b1 10), 1.24 (b1 1))")

    print("-- k nodes share lambda; each node gets n perturbations that move both its inputs (combined perturbations), "
          "m ~ U(-0.5, 0.5); logistic head per node (b1 3, b0 -1), head learned (one head shared); median over 20 draws")
    for n in [10, 50]:
        out = []
        for k in [1, 5, 20, 100]:
            v = []
            for _ in range(20):
                m1, m2 = r.uniform(-0.5, 0.5, k * n), r.uniform(-0.5, 0.5, k * n)
                v.append(logistic_head_se(lambda t: blend(m1, m2, t[0]), np.array([1.0]), -1.0, 3.0, True)[0])
            out.append(f"k {k}: {np.median(v):.3g} (x sqrt(k n) {np.median(v) * np.sqrt(k * n):.3g})")
        print(f"   n {n} per node: " + "; ".join(out))
    print("-- only one input of each node moves (every single-target perturbation whose seed reaches one input): the Fisher "
          "information on lambda is exactly 0")
    m1 = r.uniform(-1, 2, 500)
    print("   max |d y / d lambda| over 500 draws with m2 = 0:", f"{np.abs(blend(m1, 0 * m1, 1.0) - blend(m1, 0 * m1, 0.0)).max():.1e}")
    print("-- convergent paths: one seed s moves both inputs of node j through s -> a -> j and s -> b -> j (edge maps e 0.5, "
          "gain 0.5), so m_a = m_b = 0.5 f(x, 0.5); n perturbations per node, head b1 3 learned; median over 20 draws")
    for regime in ["small", "moderate", "large", "losses+large"]:
        out = []
        for k in [1, 5, 20, 100]:
            v = []
            for _ in range(20):
                x = draw_sizes(regime, k * 10, r)
                m = 0.5 * f(x, 0.5)
                v.append(logistic_head_se(lambda t: blend(m, m, t[0]), np.array([1.0]), -1.0, 3.0, True)[0])
            out.append(f"k {k}: {fmt(np.median(v))}")
        print(f"   {regime:>12}, n 10 per node: " + "; ".join(out))
    print("-- the same with the noisy-OR head on module values (k blended nodes split over the two modules; c 5; head "
          "learned), convergent paths, n 10 per node, median over 10 draws")
    for regime in ["moderate", "large", "losses+large"]:
        out = []
        for k in [2, 20, 100]:
            v = []
            for _ in range(10):
                x = draw_sizes(regime, k * 10, r)
                node = np.repeat(np.arange(k), 10)
                m = 0.5 * f(x, 0.5)

                def probs(t):
                    y = blend(m, m, t[0])
                    M = np.zeros((x.size, K_MOD))
                    M[np.arange(x.size), node % K_MOD] = y
                    return noisy_or(M, t[1:])
                th = np.concatenate([[1.0], head_default(5.0)])
                p, J = jac(probs, th)
                v.append(se_of(fisher_binary(p, J), [0])[0][0])
            out.append(f"k {k}: {fmt(np.median(v))}")
        print(f"   {regime:>12}: " + "; ".join(out))

    print("-- a generalised mean of the factors, 1 + y = (sum_i pi_i (1 + m_i)^p)^(1/p), shares (0.5, 0.5), planted p 1 "
          "(and 0), shared by k nodes; logistic head b1 3 learned, n 10 per node; median over 20 draws")
    pis = np.array([0.5, 0.5])
    for p0 in [1.0, 0.0]:
        for moving, regime in [("one input", "moderate"), ("one input", "large"), ("both inputs", "moderate"),
                               ("both inputs", "large")]:
            out = []
            for k in [1, 20, 100]:
                v = []
                for _ in range(20):
                    m1 = draw_sizes(regime, k * 10, r)
                    m2 = np.zeros_like(m1) if moving == "one input" else draw_sizes(regime, k * 10, r)
                    m1 = np.maximum(m1, -0.95)
                    m2 = np.maximum(m2, -0.95)
                    v.append(logistic_head_se(lambda t: genmean([m1, m2], t[0], pis), np.array([p0]), -1.0, 3.0, True)[0])
                out.append(f"k {k}: {fmt(np.median(v))}")
            print(f"   planted p {p0}, {moving:>11} moves, {regime:>8}: " + "; ".join(out))
    print("-- the encoder's existing power_mean (LRE:700-704), a learned exponent per node type: sum_r m_r |m_r|^(p-1) / "
          "sum_r |m_r|^(p-1) with |m| clamped at 1e-30; one relation's message moves, the other two are 0")
    for p in [1.0, 1.01, 1.02, 1.05, 1.1, 1.5, 3.0]:
        mm = np.array([0.37, 0.0, 0.0])
        mag = np.clip(np.abs(mm), 1e-30, None) ** (p - 1)
        print(f"   p {p}: value {np.sum(mm * mag) / np.sum(mag):.6f}")
    print("   (the mean 0.37/3 at p 1; the moving message itself, 0.37, from about p 1.1 on: the value depends on p only "
          "through the 1e-30 clamp, within about 0.1 of p = 1)")
    print(f"[elapsed {time.time() - T0:.0f} s]")


# =====================================================================================================================
def d1rg_setup(rel, grp, n_per_edge, regime, r, g=None, e=None, c=5.0):
    E = rel.size
    R, G = rel.max() + 1, grp.max() + 1
    edge_of = np.repeat(np.arange(E), n_per_edge)
    g = np.full(R, 0.5) if g is None else g
    e = np.full(G, 0.5) if e is None else e
    return dict(E=E, R=R, G=G, rel=rel, grp=grp, edge_of=edge_of, x=draw_sizes(regime, edge_of.size, r),
                module=np.arange(E) % K_MOD, theta=np.concatenate([g, e, head_default(c)]))


def d1rg_probs(t, d, form="mult"):
    R, G = d["R"], d["G"]
    g, e, hp = t[:R], t[R:R + G], t[R + G:]
    gi, ei, x = g[d["rel"][d["edge_of"]]], e[d["grp"][d["edge_of"]]], d["x"]
    if form == "mult":
        y = gi * f(x, ei)
    elif form == "exp":  # exact 1 + f, as in depth1_probs
        y = ((1 + x) / (1 + (1 - ei) * x)) ** gi - 1
    else:
        y = f(gi * x, ei)
    M = np.zeros((x.size, K_MOD))
    M[np.arange(x.size), d["module"][d["edge_of"]]] = y
    return noisy_or(M, hp)


def components(rel, grp):
    """connected components of the bipartite graph of relation types and e-groups joined by graph edges."""
    R, G = rel.max() + 1, grp.max() + 1
    parent = list(range(R + G))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b in zip(rel, grp):
        parent[find(a)] = find(R + b)
    return len({find(a) for a in range(R + G)})


def sec_I6():
    hdr("I6 (d) a group-learned e with the existing gain per relation (and channel): confounded at rest, separated how?")
    r = np.random.default_rng(6)
    print("-- A. at rest the response depends on (g, e) only through each edge's slope W = g_r w e_G (f'(0) = e, OD:201). "
          "Invisible directions at rest = (R + G) - rank of the log-incidence = connected components of the "
          "relation-group graph (derived here). Rank check, and the Fisher at x = +-0.003 (head and modules known) for "
          "eigenvalues below 1e-3 of the largest")
    cases = {
        "groups = relation types (3 relations)": (np.repeat([0, 1, 2], 20), np.repeat([0, 1, 2], 20)),
        "two groups inside each of 3 relations": (np.repeat([0, 1, 2], 20), np.repeat([0, 1, 2, 3, 4, 5], 10)),
        "3 groups crossing 3 relations (each group in two relations)": (np.repeat([0, 0, 1, 1, 2, 2], 10),
                                                                         np.repeat([0, 1, 1, 2, 2, 0], 10)),
        "3 groups crossing 3 relations (every pair present)": (np.repeat(np.arange(9) // 3, 7), np.repeat(np.arange(9) % 3, 7)),
    }
    for name, (rel, grp) in cases.items():
        R, G = rel.max() + 1, grp.max() + 1
        X = np.zeros((rel.size, R + G))
        X[np.arange(rel.size), rel] = 1
        X[np.arange(rel.size), R + grp] = 1
        deficiency = R + G - np.linalg.matrix_rank(X)
        d = d1rg_setup(rel, grp, 10, "small", r)
        d["x"] = np.where(r.random(d["x"].size) < 0.5, 0.003, -0.003)
        p, J = jac(lambda t: d1rg_probs(t, d), d["theta"])
        I = fisher_binary(p, J)[:R + G, :R + G]
        # in log coordinates, so that the scale of g and e does not decide the threshold
        th = d["theta"][:R + G]
        Il = I * np.outer(th, th)
        ev = np.linalg.eigvalsh(Il)
        print(f"   {name}: R {R}, G {G}; rank deficiency {deficiency}; components {components(rel, grp)}; Fisher "
              f"eigenvalues < 1e-3 of the largest: {(ev < 1e-3 * ev.max()).sum()}")

    print("-- B. depth-1, one relation and one group of 100 edges (n 10 each), head KNOWN (isolates g against e): SE(e) "
          "with g known, SE(e) and SE(g) with g learned, and corr(g_hat, e_hat); three placements of the gain; median "
          "over 10 draws")
    rel = np.zeros(100, int)
    grp = np.zeros(100, int)
    for form in ["mult", "exp", "inside"]:
        for regime in REGIMES:
            a, b, cg, co = [], [], [], []
            for _ in range(10):
                d = d1rg_setup(rel, grp, 10, regime, r)
                p, J = jac(lambda t: d1rg_probs(t, d, form), d["theta"])
                I = fisher_binary(p, J)[:2, :2]
                a.append(se_of(I[1:, 1:], [0])[0][0])
                se2 = se_of(I, [0, 1])[0]
                b.append(se2[1])
                cg.append(se2[0])
                if np.all(np.isfinite(se2)) and np.linalg.det(I) > 0:
                    C = np.linalg.inv(I)
                    co.append(C[0, 1] / np.sqrt(C[0, 0] * C[1, 1]))
            print(f"   {form:>6}, {regime:>12}: SE(e) g known {fmt(np.median(a))}; g learned: SE(e) {fmt(np.median(b))}, "
                  f"SE(g) {fmt(np.median(cg))}, corr {np.median(co) if co else float('nan'):+.3f}")

    print("-- C. depth-2 chains s -> a -> b, both edges of one relation and one group; module 0 reads b, module 1 reads a; "
          "half the perturbations seed s, half seed a (so seeds enter at two depths and the head's slopes cannot absorb "
          "W); 100 chains, n 10 per chain, head LEARNED, multiplier form: SE(e) with g known and with g learned, "
          "corr(g_hat, e_hat); median over 10 draws")
    for regime in REGIMES:
        a, b, co = [], [], []
        for _ in range(10):
            x = draw_sizes(regime, 1000, r)
            at_s = r.random(1000) < 0.5

            def probs(t):
                g, e, hp = t[0], t[1], t[2:]
                ya = np.where(at_s, g * f(x, e), x)
                yb = g * f(ya, e)
                return noisy_or(np.stack([yb, ya], 1), hp)
            th = np.concatenate([[0.5, 0.5], head_default(5.0)])
            p, J = jac(probs, th)
            I = fisher_binary(p, J)
            a.append(se_of(I[1:, 1:], [0])[0][0])
            sv = se_of(I, [0, 1])[0]
            b.append(sv[1])
            if np.all(np.isfinite(sv)):
                C = np.linalg.pinv(I)
                co.append(C[0, 1] / np.sqrt(C[0, 0] * C[1, 1]))
        print(f"   {regime:>12}: SE(e) g known {fmt(np.median(a))}; g learned {fmt(np.median(b))}, corr "
              f"{np.median(co) if co else float('nan'):+.3f}")
    print(f"[elapsed {time.time() - T0:.0f} s]")


# =====================================================================================================================
def sec_I7():
    hdr("I7 (e) per-node shares from group logits, normalised at each node: pi_i = omega_i exp(theta_G(i)) / sum over the "
        "node's in-routes; ROUTES node 1 + y = sum_i pi_i (1 + m_i); held per-edge weights omega = 1")
    r = np.random.default_rng(7)

    def setup(node_groups, n_per_route, regime):
        # node_groups: list of lists, the group of each in-route of each node
        route_node, route_grp = [], []
        for j, gs in enumerate(node_groups):
            for gg in gs:
                route_node.append(j)
                route_grp.append(gg)
        route_node, route_grp = np.array(route_node), np.array(route_grp)
        pr = np.repeat(np.arange(route_node.size), n_per_route)
        return dict(route_node=route_node, route_grp=route_grp, pr=pr, x=draw_sizes(regime, pr.size, r),
                    nn=len(node_groups))

    def probs(t, d, n_groups):
        th, hp = t[:n_groups], t[n_groups:]
        w = np.exp(th[d["route_grp"]])
        denom = np.zeros(d["nn"])
        np.add.at(denom, d["route_node"], w)
        pi = w / denom[d["route_node"]]
        y = pi[d["pr"]] * d["x"]  # one route moves per perturbation
        node = d["route_node"][d["pr"]]
        M = np.zeros((y.size, K_MOD))
        M[np.arange(y.size), node % K_MOD] = y
        return noisy_or(M, hp)

    print("-- a node whose in-routes all share one group: d pi / d theta = 0 exactly (shares 1/n whatever theta)")
    d = setup([[0, 0, 0]] * 10, 5, "losses")
    th = np.concatenate([[0.3, -0.2], head_default()])
    p, J = jac(lambda t: probs(t, d, 2), th)
    print(f"   max |dP/dtheta| over the labels: {np.abs(J[:, :2]).max():.1e}")
    print("-- all group logits shifted together: invisible (softmax invariance), so one group is the reference")
    d = setup([[0, 0, 1, 1]] * 20, 5, "losses")
    p, J = jac(lambda t: probs(t, d, 2), th)
    print(f"   |dP/dtheta_A + dP/dtheta_B| max {np.abs(J[:, 0] + J[:, 1]).max():.1e}")
    print("-- the contrast Delta = theta_B - theta_A (planted 0.5, i.e. a B route carries e^0.5 = 1.65 times an A route) "
          "from k mixed nodes (two A and two B routes each), n 5 perturbations per route, head learned; median over 10 "
          "draws; inf = the Fisher information is singular to machine precision in a direction that is mostly the head's "
          "parameters with a small loading on Delta)")
    for regime in ["small", "moderate", "losses", "losses+small", "losses+large"]:
        out = []
        for k in [1, 5, 20, 100]:
            v, vk = [], []
            for _ in range(10):
                d = setup([[0, 0, 1, 1]] * k + [[0, 0, 0, 0]] * 20, 5, regime)  # 20 pure nodes as well
                t0 = np.concatenate([[0.0, 0.5], head_default()])
                p, J = jac(lambda t: probs(t, d, 2), t0)
                I = fisher_binary(p, J)[1:, 1:]  # theta_A fixed at 0 as the reference
                v.append(se_of(I, [0])[0][0])
                vk.append(1 / np.sqrt(I[0, 0]))
            out.append(f"k {k}: {fmt(np.median(v))} (head known {fmt(np.median(vk))})")
        print(f"   {regime:>12}: " + "; ".join(out))
    print("-- which contrasts are identified: groups are joined when they meet at one node; a group that never shares a "
          "node with the reference has no identified contrast (groups A, B meet; C only with itself; D meets C)")
    d = setup([[0, 0, 1, 1]] * 20 + [[2, 2, 2]] * 20 + [[2, 3]] * 20, 5, "losses")
    t0 = np.concatenate([[0.0, 0.5, 0.2, -0.3], head_default()])
    p, J = jac(lambda t: probs(t, d, 4), t0)
    I = fisher_binary(p, J)
    Ired = I[1:, 1:]  # A is the reference
    se_v, _ = se_of(Ired, [0, 1, 2])
    v = np.zeros(Ired.shape[0]); v[2], v[1] = 1, -1
    print(f"   SE(theta_B - theta_A) {fmt(se_v[0])}; SE(theta_C - theta_A) {fmt(se_v[1])}; SE(theta_D - theta_A) "
          f"{fmt(se_v[2])}; SE(theta_D - theta_C) {fmt(se_lin(Ired, v))}")
    print(f"[elapsed {time.time() - T0:.0f} s]")


# =====================================================================================================================
def sec_I8():
    hdr("I8 (f) one group value standing in for heterogeneous true per-edge values: the error it leaves for a held-out "
        "perturbation, against a sourced per-edge value, per-edge learning (excluded) and shrinkage toward the group")
    r = np.random.default_rng(8)
    g = 0.5
    head = head_default(5.0)
    E, n = 100, 10
    x_test = np.array([-1.0, -0.9, -0.5, -0.1, 0.1, 0.5, 2.0])

    def head_probs(y, edge):
        M = np.zeros((y.size, K_MOD))
        M[np.arange(y.size), edge % K_MOD] = y
        return noisy_or(M, head)

    for sigma in [0.5, 1.0]:
        e_true = sig(0.0 + sigma * r.standard_normal(E))
        print(f"-- spread of the true values within the group: logit e ~ N(0, {sigma}^2), so the headroom e/(1 - e) = K/S0 "
              f"(OD:201) varies by a factor exp({sigma}) per SD; drawn e: median {np.median(e_true):.3f}, 10-90% "
              f"[{np.quantile(e_true, 0.1):.3f}, {np.quantile(e_true, 0.9):.3f}]")
        for train in ["small", "moderate", "losses+large"]:
            edge_of = np.repeat(np.arange(E), n)
            x = draw_sizes(train, edge_of.size, r)
            p_true = head_probs(g * f(x, e_true[edge_of]), edge_of)

            def expected_nll(eg):
                q = np.clip(head_probs(g * f(x, eg), edge_of), 1e-12, 1 - 1e-12)
                return -np.sum(p_true * np.log(q) + (1 - p_true) * np.log1p(-q))
            grid = np.linspace(0.02, 1.0, 491)
            vals = np.array([expected_nll(eg) for eg in grid])
            e_star = grid[np.argmin(vals)]
            # per-edge Fisher SE (head and gain known), for per-edge learning and for shrinkage
            se_edge = np.empty(E)
            for i in range(E):
                xi = x[edge_of == i]
                pp, J = jac(lambda t: head_probs(g * f(xi, t[0]), np.full(xi.size, i)), np.array([e_true[i]]))
                Ii = fisher_binary(pp, J)[0, 0]
                se_edge[i] = np.inf if Ii <= 0 else 1 / np.sqrt(Ii)
            # in logit units for shrinkage: d logit e / d e = 1/(e(1-e))
            se_logit = se_edge / (e_true * (1 - e_true))
            rows = []
            for xt in x_test:
                y_true = g * f(xt, e_true)
                err = {}
                err["group"] = g * f(xt, e_star) - y_true
                for tau in [0.35, 0.7]:
                    e_src = sig(logit(e_true) + tau * r.standard_normal(E))
                    err[f"sourced tau {tau}"] = g * f(xt, e_src) - y_true
                e_pe = np.clip(e_true + se_edge * r.standard_normal(E), 0.01, 1.0)
                e_pe = np.where(np.isfinite(se_edge), e_pe, 0.5)
                err["per-edge learned"] = g * f(xt, e_pe) - y_true
                # shrinkage in logit space toward the group value (prior SD sigma; known sigma, an upper bound on its benefit)
                w_data = np.where(np.isfinite(se_logit), sigma ** 2 / (sigma ** 2 + se_logit ** 2), 0.0)
                l_obs = logit(e_true) + np.where(np.isfinite(se_logit), se_logit, 0.0) * r.standard_normal(E)
                e_sh = sig(w_data * l_obs + (1 - w_data) * logit(e_star))
                err["shrunk toward group"] = g * f(xt, e_sh) - y_true
                rows.append((xt, {k: float(np.sqrt(np.mean(v ** 2))) for k, v in err.items()},
                             float(np.sqrt(np.mean(y_true ** 2)))))
            print(f"   trained on {train:>12} (n {n} per edge): group value e* {e_star:.3f}; per-edge SE median "
                  f"{np.median(se_edge):.3g}")
            for xt, rm, ysize in rows:
                print(f"      held-out x {xt:+.1f}: RMS target value {ysize:.4f}; RMS error " +
                      ", ".join(f"{k} {v:.4f}" for k, v in rm.items()))
    print("   (an edge whose movers are all held out has no training information: under per-edge learning it keeps its "
          "initial value, here 0.5, and under a group it takes the group value)")
    print(f"[elapsed {time.time() - T0:.0f} s]")


# =====================================================================================================================
def sec_I9():
    hdr("I9 a random graph with loops, settled to its fixed point: per-edge e against e grouped by relation type or by a "
        "crossing grouping, whole perturbations held out by seed node (PR:1875's rule in miniature)")
    r = np.random.default_rng(9)
    N, E, R = 80, 200, 4
    src = r.integers(0, N, E)
    dst = r.integers(0, N, E)
    ok = src != dst
    src, dst = src[ok], dst[ok]
    E = src.size
    rel = r.integers(0, R, E)
    sgn = np.where(r.random(E) < 0.7, 1.0, -1.0)
    kind = r.integers(0, 3, N)  # a crossing grouping: the target node's kind (3 kinds)
    cross = kind[dst]
    modules = [r.choice(N, 15, replace=False) for _ in range(K_MOD)]
    perturbable = r.choice(N, 60, replace=False)
    held_seeds = perturbable[:12]
    P = 400
    seed = r.choice(perturbable, P)
    train = ~np.isin(seed, held_seeds)
    print(f"   {N} nodes, {E} edges, {R} relation types, 70% positive signs; {P} single-seed perturbations, {train.sum()} "
          f"training, {(~train).sum()} held out whole (seeds in a held-out set of 12 nodes)")
    g0, e0 = 0.4, 0.5

    def settle(e_edge, g_rel, x, seeds, max_iter=400):
        B = x.size
        y = np.zeros((B, N))
        rows = np.arange(B)
        y[rows, seeds] = x
        mask = np.ones((B, N), bool)
        mask[rows, seeds] = False
        coef = sgn * g_rel[rel]
        for it in range(max_iter):
            msg = coef[None, :] * f(y[:, src], e_edge[None, :])
            new = np.zeros((B, N))
            np.add.at(new.T, dst, msg.T)
            new = np.maximum(new, -1.0)
            new[rows, seeds] = x
            diff = np.abs(new - y).max()
            y = new
            if diff < 1e-14:
                return y, it
        return y, -1

    for regime in ["moderate", "losses+large"]:
        x = draw_sizes(regime, P, r)
        e_edge = np.full(E, e0)
        g_rel = np.full(R, g0)
        y, it = settle(e_edge, g_rel, x, seed)
        floor_share = np.mean(y[np.ones_like(y, bool)] <= -1 + 1e-12)
        print(f"-- regime {regime}: settled in {it} iterations (-1 = not converged); share of node values at the floor "
              f"{floor_share:.4f}")
        xt, st = x[train], seed[train]
        moved = np.zeros(E, int)
        yt, _ = settle(e_edge, g_rel, xt, st)
        moved = (np.abs(yt[:, src]) > 0.02).sum(0)
        print(f"   training perturbations that move an edge's source by more than 0.02: median {np.median(moved):.0f}, "
              f"edges with none: {(moved == 0).sum()} of {E}")

        def probs(t):
            e_, g_, hp = t[:E], t[E:E + R], t[E + R:]
            yy, _ = settle(e_, g_, xt, st)
            M = np.stack([yy[:, m].sum(1) for m in modules], 1)
            return noisy_or(M, hp)
        th = np.concatenate([e_edge, g_rel, head_default(5.0)])
        t1 = time.time()
        p, J = jac(probs, th, h=1e-6)
        I = fisher_binary(p, J)
        print(f"   Jacobian {J.shape} in {time.time() - t1:.0f} s")
        zero = np.abs(J[:, :E]).max(0) < 1e-12
        reach = np.zeros(N, bool)  # nodes with a directed path to a module node
        frontier = set(np.concatenate(modules).tolist())
        reach[list(frontier)] = True
        changed = True
        while changed:
            changed = False
            for a_, b_ in zip(src, dst):
                if reach[b_] and not reach[a_]:
                    reach[a_] = True
                    changed = True
        print(f"   edges with exactly zero information: {zero.sum()} of {E}; of these, target reaches no module node: "
              f"{(zero & ~reach[dst]).sum()}; source never moved by a training perturbation: {(zero & (moved == 0)).sum()}")
        nh = N_HEAD

        def reduced(groups, learn_g):
            T = []
            for gidx in groups:
                v = np.zeros(th.size); v[gidx] = 1.0; T.append(v)
            if learn_g:
                for j in range(R):
                    v = np.zeros(th.size); v[E + j] = 1.0; T.append(v)
            for j in range(E + R, th.size):
                v = np.zeros(th.size); v[j] = 1.0; T.append(v)
            T = np.array(T).T
            return T.T @ I @ T

        Ipe = reduced([np.array([i]) for i in range(E)], False)
        se_pe = se_of(Ipe, np.arange(E))[0]
        Ipe1 = np.array([se_of(reduced([np.array([i])], False), [0])[0][0] for i in range(E)])
        print(f"   (a) per-edge e, all {E} learned with the head (gains known): SE median {fmt(np.median(se_pe))}; "
              f"share > 0.5: {np.mean(se_pe > 0.5):.2f}; share inf: {np.mean(~np.isfinite(se_pe)):.2f}")
        print(f"       one edge learned alone (the others known): SE median {fmt(np.median(Ipe1))}, 10% {fmt(np.quantile(Ipe1, 0.1))}; "
              f"share > 0.5: {np.mean(Ipe1 > 0.5):.2f}; share inf: {np.mean(~np.isfinite(Ipe1)):.2f}")
        groups_rel = [np.where(rel == j)[0] for j in range(R)]
        groups_cross = [np.where(cross == j)[0] for j in range(3)]
        for name, groups in [("by relation type (4 groups)", groups_rel), ("by target kind, crossing relations (3 groups)", groups_cross)]:
            sizes = [gg.size for gg in groups]
            se_g = se_of(reduced(groups, False), np.arange(len(groups)))[0]
            se_gg = se_of(reduced(groups, True), np.arange(len(groups)))[0]
            print(f"   (b) e grouped {name}, sizes {sizes}: SE gains known {fmt(se_g)}; gains learned {fmt(se_gg)}")
        print(f"   held-out check: edges moved (> 0.02) by held-out perturbations but by no training perturbation: "
              f"{((np.abs(settle(e_edge, g_rel, x[~train], seed[~train])[0][:, src]) > 0.02).sum(0) > 0)[moved == 0].sum()}")
    print(f"[elapsed {time.time() - T0:.0f} s]")


SECTIONS = ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I9"]
if __name__ == "__main__":
    print("identifiability_checks.py, 9 December 2026; numpy", np.__version__, "; test values only, not physiology")
    for name in (sys.argv[1:] or SECTIONS):
        globals()["sec_" + name]()
    print(f"\nall done in {time.time() - T0:.0f} s")
