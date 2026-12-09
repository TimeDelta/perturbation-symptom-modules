"""refute_checks.py: independent re-derivations for the refutation of design.md and identifiability.md
(grouped learned parameters, 9 December 2026). Imports nothing from the repository or from the passes' scripts.
Derivatives are complex-step (exact to machine precision) unless a line says otherwise. Test values only."""
import sys, time
import numpy as np

T0 = time.time()
H = 1e-30  # complex step


def hdr(s):
    print("\n" + "=" * 110 + "\n" + s + "\n" + "=" * 110)


def f(x, e):
    return e * x / (1 + (1 - e) * x)


def sig(z):
    return 1 / (1 + np.exp(-z))


def cjac(fun, theta):
    """complex-step Jacobian of a vector function; returns (value, J)"""
    theta = np.asarray(theta, dtype=float)
    v0 = np.real(fun(theta.astype(complex)))
    J = np.zeros((v0.size, theta.size))
    for j in range(theta.size):
        t = theta.astype(complex)
        t[j] += 1j * H
        J[:, j] = np.imag(fun(t)).ravel() / H
    return v0.ravel(), J


def fisher_bin(p, J):
    return (J / (p * (1 - p))[:, None]).T @ J


def se_full(I, idx=0):
    """SE from the full inverse (no threshold); also the smallest/largest eigenvalue ratio"""
    I = (I + I.T) / 2
    ev = np.linalg.eigvalsh(I)
    try:
        cov = np.linalg.inv(I)
        se = np.sqrt(cov[idx, idx]) if cov[idx, idx] > 0 else np.inf
    except np.linalg.LinAlgError:
        se = np.inf
    return se, ev.min() / ev.max()


def corr_from(I, i, j):
    C = np.linalg.inv((I + I.T) / 2)
    return C[i, j] / np.sqrt(C[i, i] * C[j, j])


def draw(regime, n, r):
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


# --------------------------------------------------------------------------------------------------------------- R1
def R1():
    hdr("R1 the per-edge map (identifiability facts 1 to 3, I1): closed forms and the +-x SE identities")
    es = np.array([0.1, 0.3, 0.5, 0.8, 1.0])
    print("f(-1, e) =", f(-1.0, es))
    e = 0.5
    xs = np.array([-0.9, -0.5, -0.1, 0.1, 0.5, 2.0])
    dfde_cs = np.imag(f(xs, e + 1j * H)) / H
    closed = xs * (1 + xs) / (1 + (1 - e) * xs) ** 2
    print("df/de complex-step vs x(1+x)/(1+(1-e)x)^2: max diff %.2e" % np.abs(dfde_cs - closed).max())
    resid = closed - f(xs, e) / e
    print("df/de - f/e vs e x^2/(1+(1-e)x)^2: max diff %.2e" % np.abs(resid - e * xs ** 2 / (1 + (1 - e) * xs) ** 2).max())
    for x in [0.2, 0.1, 0.05]:
        X = np.array([x, -x])
        a = X * (1 + X) / (1 + (1 - e) * X) ** 2  # d/de of c f at c = 1
        b = f(X, e)  # d/dc
        se_known = 1 / np.sqrt(a @ a)
        I = np.array([[a @ a, a @ b], [a @ b, b @ b]])
        se_free = np.sqrt(np.linalg.inv(I)[0, 0])
        print(f"x = +-{x}: SE(e) scale known {se_known:.4g} (x SE {x * se_known:.4f}); scale free {se_free:.4g} (x^2 SE {x * x * se_free:.4f})")
    X = np.array([0.1, -0.1, -1.0])
    a = X * (1 + X) / (1 + (1 - e) * X) ** 2
    a[2] = 0.0  # df/de at x = -1 is exactly 0
    b = f(X, e)
    I = np.array([[a @ a, a @ b], [a @ b, b @ b]])
    print(f"one loss plus +-0.1, scale free: SE(e) {np.sqrt(np.linalg.inv(I)[0, 0]):.4g}")


# --------------------------------------------------------------------------------------------------------------- R2
def R2():
    hdr("R2 design G1: placements, the single-substrate law, and (g, e) with a continuous readout")
    g, e, x = 1.5, 0.5, -1.0
    print(f"multiplier 1 + g f = {1 + g * f(x, e):+.4f}; inside 1 + f(g x) = {1 + f(g * x, e):+.4f}; "
          f"exponent (1 + f)^g = {(1 + f(x, e)) ** g:+.4f}; as e (0.6): 1 + f_0.6(-1) = {1 + f(-1.0, 0.6):+.4f}")
    print("e = 1.5: denominator 1 + (1 - e) x is zero at x =", 1 / (1.5 - 1))
    xs = np.linspace(-1, 3, 4001)
    theta = 0.5
    law = (1 + xs) / (1 + theta * xs)
    for gg, ee in [(1.0, 0.5), (2.0, 0.25), (0.625, 0.8)]:
        F = (1 + f(xs, ee)) ** gg
        print(f"  g {gg}, e {ee} (g e {gg * ee}): max |law - (1 + f)^g| over [-1, 3] = {np.abs(law - F).max():.3e}")
    # negative-sign factor: 1 - f_e(x) for a rising source
    print("negative-sign FACTOR 1 - f_e(x) (not checked by design.md):")
    for ee in [0.3, 0.5, 0.8, 0.95]:
        vals = [1 - f(xx, ee) for xx in (1.0, 3.0, 10.0, 1e6)]
        cross = 1 / (2 * ee - 1) if ee > 0.5 else np.inf
        print(f"  e {ee}: at x = 1, 3, 10, 1e6: " + ", ".join(f"{v:+.4f}" for v in vals) + f"; zero at x = {cross:.4g}")
    # non-competitive inhibition law as a factor, against 1 - f_e
    a = 0.5  # theta0/(1 + theta0) for resting inhibitor occupancy theta0 = 1 (I0/Ki = 1)
    for xx in [1.0, 3.0]:
        law_i = 1 / (1 + a * xx)
        print(f"  non-competitive inhibitor (I0/Ki 1, slope -0.5): factor at x {xx}: {law_i:.4f}; 1 - f_0.5(x): {1 - f(xx, 0.5):.4f}; 1 - f_0.8: {1 - f(xx, 0.8):.4f}")
    # Fisher of (g, e) for F = (1 + f_e(x))^g with noise 0.05, 500 perturbations
    r = np.random.default_rng(1)
    for name, lo, hi in [("small", -0.1, 0.1), ("moderate", -0.5, 0.5), ("large", -1.0, 2.0)]:
        cs = []
        ses = []
        for _ in range(20):
            X = r.uniform(lo, hi, 500)
            X = X[X > -1 + 1e-9]
            fun = lambda t: np.exp(t[0] * np.log(1 + t[1] * X / (1 + (1 - t[1]) * X)))
            _, J = cjac(fun, [1.0, 0.5])
            I = J.T @ J / 0.05 ** 2
            C = np.linalg.inv(I)
            cs.append(C[0, 1] / np.sqrt(C[0, 0] * C[1, 1]))
            ses.append([np.sqrt(C[0, 0]), np.sqrt(C[1, 1])])
        ses = np.median(np.array(ses), 0)
        print(f"  {name:9s} U({lo},{hi}): median over 20 draws corr(g, e) {np.median(cs):.5f}; SE(g) {ses[0]:.4g}; SE(e) {ses[1]:.4g}")


# --------------------------------------------------------------------------------------------------------------- R3
def R3():
    hdr("R3 design G3/G3b (SITE), G4 (ROUTES), G5 (pool), G6/G6b (VM_c), G7 (reversible), G8-G11")
    # site
    a = np.array([1.0, 0.5])  # [L]/K of agonist A and competitor j at rest -> theta = a / (1 + sum a)
    th = a / (1 + a.sum())
    xs = np.random.default_rng(2).uniform(-1, 3, (1000, 2))
    exact = (1 + xs[:, 0]) * (1 + a.sum()) / (1 + (a[None, :] * (1 + xs)).sum(1))
    form = (1 + xs[:, 0]) / (1 + (th[None, :] * xs).sum(1))
    print(f"site: theta {th.round(4)}; max |exact - (1 + x_A)/(1 + sum theta x)| {np.abs(exact - form).max():.2e}")
    print(f"direct per-group theta 0.4 at k = 3: free share {1 - 3 * 0.4:+.2f}")
    for k in (1, 2, 3):
        print(f"agonist gain 0.6 read as theta_A = 0.4, {k} competitor(s) of gain 0.25: free share {1 - 0.4 - 0.25 * k:+.2f}")
    # site with the gain as a multiplier on the deviation: floor at the ligand's loss
    for gg in (0.8, 1.2):
        print(f"site, gain {gg} as a multiplier on the deviation, agonist lost (y = -1): 1 + g y = {1 - gg:+.2f}")
    # normalised log-affinities: smallest free share over random sites
    r = np.random.default_rng(3)
    mins = []
    for _ in range(20000):
        k = r.integers(1, 11)
        l = r.normal(0, 3, 4)[r.integers(0, 4, k)]
        mins.append(1 / (1 + np.exp(l).sum()))
    print(f"normalised per-group log-affinities: smallest free share over 20,000 sites {min(mins):.3e} (> 0)")
    # rank at rest, gain as exponent on the site: slopes g(1 - thA), -g thj
    def slopes(t):
        g, tA, tj = t
        return np.array([g * (1 - tA), -g * tj])
    _, J = cjac(slopes, [1.0, 0.4545, 0.2424])
    print(f"site with a gain: rank of d(slopes)/d(g, theta_A, theta_j) = {np.linalg.matrix_rank(J)} of 3")
    # ROUTES shares
    for groups in ([0, 0, 0], [0, 1, 1]):
        l = np.array([0.0, -1.1])[groups] if groups != [0, 0, 0] else np.zeros(3)
        pi = np.exp(l) / np.exp(l).sum()
        print(f"routes groups {groups}: shares {pi.round(4)} sum {pi.sum():.12f}")
    def sh(l0):
        l = np.array([l0, l0, l0])
        return np.exp(l) / np.exp(l).sum()
    print("one group: d shares / d logit =", np.imag(sh(0.0 + 1j * H)) / H)
    print(f"loss of route A at shares (0.6, 0.3, 0.1): {-0.6:+.3f}; at equal shares {-1/3:+.3f}")
    wA, wB = 40 / (40 + 1), 5 / (5 + 1)  # BEW:15 w = x / (max_j x_j + 1) with the class the gene's top class
    print(f"BEW as-built weights normalised: {wA / (wA + wB):.3f}/{wB / (wA + wB):.3f}; nCPM within the class: {40 / 45:.3f}/{5 / 45:.3f}")
    # pool
    for lam in (0.05, 0.3, 0.8):
        print(f"lambda {lam}: 1/lambda - (1 - lambda)/lambda = {1 / lam - (1 - lam) / lam:.12f}")
    lam, yp, yc = 0.3, 0.4, -0.2
    print(f"balance (y_p - (1 - lam) y_c)/lam = {(yp - (1 - lam) * yc) / lam:.4f}; production gain + 0.5: {(1 / lam + 0.5) * yp - (1 - lam) / lam * yc:.4f}")
    print(f"sigmoid(-30) = {sig(-30.0):.4e}, 1/lambda = {1 / sig(-30.0):.4e}")
    # VM_c
    sK = (1 + 0.273) / 2
    print(f"s_K from 1 - 2 s_K = -0.273: {sK:.4f}; equal split, any K+ pores blocked: >= 1 - s_K = {1 - sK:.4f}")
    gk = np.array([0.6, 0.05, 0.15, 0.2])
    Ek = np.array([-95.0, 60.0, -84.0, -60.0])
    V0 = gk @ Ek / gk.sum()
    W = gk * (Ek - V0) / gk.sum()
    s = gk / gk.sum()
    worst = 0.0
    for _ in range(2000):
        x = r.uniform(-1, 3, 4)
        exact = (gk * (1 + x)) @ Ek / (gk * (1 + x)).sum() - V0
        law = (W @ x) / (1 + s @ x)
        worst = max(worst, abs(exact - law))
    print(f"VM_c (own test conductances, V0 {V0:.2f} mV): law vs exact mean, 2,000 random changes, max |diff| {worst:.2e} mV")
    Wd = np.array([-9.84, 6.93, -0.81, 3.72]); sd = np.array([0.6, 0.05, 0.15, 0.2])
    for gg in (0.8, 1.0, 1.2):
        x = np.array([-1.0, 0, 0, 0])
        print(f"  design's values, gain {gg} inside numerator and denominator, pore 0 blocked: {gg * (Wd @ x) / (1 + gg * (sd @ x)):+.4f} mV; "
              f"as a plain multiplier on the message: {gg * (Wd @ x) / (1 + sd @ x):+.4f} mV")
    # reversible
    def rev(rho, tS, tP, xS, xP):
        return ((1 + xS) - rho * (1 + xP)) / (1 - rho) / (1 + tS * xS + tP * xP) - 1
    rho, tS, tP = 0.4, 0.2, 0.1
    WS, WP = 1 / (1 - rho) - tS, -rho / (1 - rho) - tP
    rho2 = 0.35
    tS2, tP2 = 1 / (1 - rho2) - WS, -rho2 / (1 - rho2) - WP
    print(f"reversible: W_S {WS:.6f}, W_P {WP:.6f}; second set rho 0.35 theta_S {tS2:.4f} theta_P {tP2:.4f}")
    for xS, xP in [(-0.5, 0.0), (0.0, 1.0), (-0.9, 0.5)]:
        print(f"  xS {xS} xP {xP}: set 1 {rev(rho, tS, tP, xS, xP):+.5f}, set 2 {rev(rho2, tS2, tP2, xS, xP):+.5f}")
    # Hill vs gain exponent
    def hill(x, n, th0):
        a = th0 / (1 - th0)
        return (1 + x) ** n * (1 + a) / (1 + a * (1 + x) ** n)
    print(f"Hill n 2 theta0 0.5 at x -0.5: {hill(-0.5, 2, 0.5):.4f}; gain exponent 2 on n 1: {hill(-0.5, 1, 0.5) ** 2:.4f}")
    print(f"entry gain 1.3, occupancy 0.9: multiplier {1 - 1.3 * 0.9:+.4f}; exponent {(0.1) ** 1.3:.4f}")
    a1, a2 = 0.9 / 0.1, 0.8 / 0.2
    print(f"two ligands, occupancies 0.9, 0.8: one site {(a1 + a2) / (1 + a1 + a2):.4f}; independent {1 - 0.1 * 0.2:.4f}")
    # cyclase ROUTES with saturation on both stimulating edges: rank at rest of (pi_s, e_Gs, e_bg)
    def cyc(t):
        pis, eG, eb = t
        return np.array([pis * eG, pis * eb])
    _, J = cjac(cyc, [0.3, 0.5, 0.5])
    print(f"cyclase ROUTES, slopes (pi_s e_Gs, pi_s e_bg) against (pi_s, e_Gs, e_bg): rank {np.linalg.matrix_rank(J)} of 3")



# --------------------------------------------------------------------------------------------------------------- head
KM, SY = 2, 4


def head_default(c=5.0):
    link = np.full((KM, SY), -3.0)
    link[0, :2] = 1.0
    link[1, 2:] = 1.0
    return np.concatenate([[c, -c], [-1.0, -1.0], link.ravel(), np.full(SY, -2.5)])


NH = 2 * KM + KM * SY + SY


def noisy_or(M, hp):
    c, b = hp[0:KM], hp[KM:2 * KM]
    L = sig(hp[2 * KM:2 * KM + KM * SY].reshape(KM, SY))
    leak = sig(hp[2 * KM + KM * SY:])
    a = sig(c[None, :] * M + b[None, :])
    prod = np.prod(1 - a[:, :, None] * L[None], axis=1)
    return 1 - (1 - leak)[None, :] * prod


# depth-1 design (own implementation): E edges, edge i: own source -> own target, target i read by module i % 2
def d1_setup(E, n, regime, r, e_true=None, g=0.5, c=5.0, z=None):
    edge_of = np.repeat(np.arange(E), n)
    return dict(E=E, edge_of=edge_of, x=draw(regime, edge_of.size, r), mod=np.arange(E) % KM,
                e=np.full(E, 0.5) if e_true is None else e_true, g=g, hp=head_default(c),
                z=np.ones(E) if z is None else z)


def d1_probs(d, e, g, hp, z):
    y = g * f(d["x"], e[d["edge_of"]]) * z[d["edge_of"]]
    M = np.zeros((d["x"].size, KM), dtype=complex)
    M[np.arange(d["x"].size), d["mod"][d["edge_of"]]] = y
    return noisy_or(M, hp).ravel()


def d1_group_se(d, grp, learn_g=False, learn_head=True, learn_gates=False, form="mult"):
    """SE of the group's e (index 0) with the listed nuisances learned; complex-step Fisher, no threshold"""
    E = d["E"]
    t0 = [0.5]
    if learn_g:
        t0 += [d["g"]]
    if learn_head:
        t0 += list(d["hp"])
    if learn_gates:
        t0 += list(d["z"])
    t0 = np.array(t0, float)

    def fun(t):
        i = 1
        e = d["e"].astype(complex).copy()
        e[grp] = t[0]
        g = t[i] if learn_g else d["g"]
        i += int(learn_g)
        hp = t[i:i + NH] if learn_head else d["hp"].astype(complex)
        i += NH if learn_head else 0
        z = t[i:i + E] if learn_gates else d["z"].astype(complex)
        return d1_probs(d, e, g, hp, z)
    p, J = cjac(fun, t0)
    return se_full(fisher_bin(p, J), 0)


def R10():
    hdr("R10 identifiability I3 re-derived (own code, complex-step, no eigenvalue threshold); median over 10 draws")
    for c in (5.0, 15.0):
        for regime in ("small", "moderate", "large"):
            for k in (20, 100):
                ses, ratios = [], []
                for dr in range(10):
                    r = np.random.default_rng(100 + dr)
                    d = d1_setup(100, 10, regime, r, c=c)
                    grp = np.sort(r.choice(100, k, replace=False))
                    se, ratio = d1_group_se(d, grp)
                    ses.append(se); ratios.append(ratio)
                print(f"  head slope {c:>4}, {regime:8s}, k {k:3d}, head learned, gain known: SE(e_G) median {np.median(ses):.4g} "
                      f"(min eigenvalue / max {np.median(ratios):.2e})")
    # scaling SE x sqrt(k n) at moderate, slope 5
    out = []
    for k, n in [(5, 10), (20, 10), (20, 50)]:
        ses = []
        for dr in range(10):
            r = np.random.default_rng(200 + dr)
            d = d1_setup(100, n, "moderate", r)
            grp = np.sort(r.choice(100, k, replace=False))
            ses.append(d1_group_se(d, grp)[0])
        out.append(f"(k {k}, n {n}) {np.median(ses) * np.sqrt(k * n):.3f}")
    print("  moderate, slope 5: SE x sqrt(k n): " + "; ".join(out))


def R15():
    hdr("R15 the as-built head has one learnable [0, 1] gate per (module, node) (NOH HardConcreteNodeGate); depth-1 group e "
        "with the other edges' e known, gates planted at 0.5 (interior), fixed or learned; median over 5 draws")
    for regime in ("moderate", "large", "losses+large"):
        for k in (20,):
            a, b = [], []
            for dr in range(5):
                r = np.random.default_rng(300 + dr)
                d = d1_setup(100, 10, regime, r, z=np.full(100, 0.5))
                grp = np.sort(r.choice(100, k, replace=False))
                a.append(d1_group_se(d, grp)[0])
                b.append(d1_group_se(d, grp, learn_gates=True)[0])
            print(f"  {regime:12s} k {k}: SE(e_G) gates fixed {np.median(a):.4g}; gates learned per node {np.median(b):.4g}")


def R11():
    hdr("R11 depth matters: every edge in ONE group, head learned, no edge sourced; chains s -> a -> b, the modules read b "
        "nodes only (no module reads a seeded node); seeds half at s, half at a (two depths) or all at a (depth 1)")
    for regime in ("small", "moderate", "large"):
        res = {}
        for design in ("two depths", "depth 1 only"):
            ses = []
            for dr in range(5):
                r = np.random.default_rng(400 + dr)
                C, n = 100, 10
                chain = np.repeat(np.arange(C), n)
                x = draw(regime, chain.size, r)
                deep = (r.random(chain.size) < 0.5) if design == "two depths" else np.zeros(chain.size, bool)
                mod = chain % KM
                g = 0.5

                def fun(t, learn_g=False):
                    e = t[0]
                    gg = t[1] if learn_g else g
                    hp = t[1 + int(learn_g):]
                    ya = gg * f(x, e)
                    yb = np.where(deep, gg * f(ya, e), gg * f(x, e))
                    M = np.zeros((x.size, KM), dtype=complex)
                    M[np.arange(x.size), mod] = yb
                    return noisy_or(M, hp).ravel()
                p, J = cjac(fun, np.concatenate([[0.5], head_default(5.0)]))
                ses.append(se_full(fisher_bin(p, J), 0)[0])
            res[design] = np.median(ses)
        print(f"  {regime:9s}: SE(e) two depths {res['two depths']:.4g}; depth 1 only {res['depth 1 only']:.4g}")


def R12():
    hdr("R12 identifiability I5 / refute_math Q18: one node, m1, m2 ~ U(-0.5, 0.5) moved together, N 500, lambda 1, "
        "logistic head b0 -1; median over 50 draws (own draws)")
    for b1 in (1.0, 3.0, 10.0):
        known, learned = [], []
        for dr in range(50):
            r = np.random.default_rng(500 + dr)
            m1, m2 = r.uniform(-0.5, 0.5, 500), r.uniform(-0.5, 0.5, 500)

            def fun(t):
                lam, b0, bb = t
                y = (1 - lam) * (m1 + m2) + lam * ((1 + m1) * (1 + m2) - 1)
                return sig(b0 + bb * y)
            p, J = cjac(fun, [1.0, -1.0, b1])
            I = fisher_bin(p, J)
            known.append(1 / np.sqrt(I[0, 0]))
            learned.append(np.sqrt(np.linalg.inv(I)[0, 0]))
        print(f"  b1 {b1:>4}: SE(lambda) head known {np.median(known):.3f}, head learned {np.median(learned):.3f}")
    m1 = np.random.default_rng(7).uniform(-0.5, 0.5, 500)
    y = lambda lam: (1 - lam) * m1 + lam * ((1 + m1) - 1)
    print(f"  one moving input (m2 = 0): max |d y / d lambda| = {np.abs(np.imag(y(1.0 + 1j * H)) / H).max():.1e}")


def R9():
    hdr("R9 identifiability fact 4 / I6 A: rank deficiency of the at-rest log layout log g_r + log e_G against the number of "
        "connected components of the relation-group graph, 200 random layouts")
    r = np.random.default_rng(9)
    agree = 0
    for _ in range(200):
        R, Gn = r.integers(2, 6), r.integers(2, 8)
        cells = {(r.integers(R), r.integers(Gn)) for _ in range(r.integers(2, 12))}
        rows = []
        for (a, b) in cells:
            v = np.zeros(R + Gn); v[a] = 1; v[R + b] = 1; rows.append(v)
        A = np.array(rows)
        used_r = sorted({a for a, _ in cells}); used_g = sorted({b for _, b in cells})
        A = A[:, used_r + [R + b for b in used_g]]
        deficiency = A.shape[1] - np.linalg.matrix_rank(A)
        parent = {}
        def find(u):
            while parent.setdefault(u, u) != u:
                u = parent[u]
            return u
        for (a, b) in cells:
            parent[find(("r", a))] = find(("g", b))
        comps = len({find(("r", a)) for a, _ in cells})
        agree += int(comps == deficiency)
    print(f"  deficiency == components in {agree} of 200 layouts")


def R22():
    hdr("R22 identifiability I6 B re-derived: depth 1, one relation, one group of 100 edges, n 10 each, head KNOWN; "
        "SE(e) with g known and learned, corr; median over 10 draws")
    for form in ("mult", "exp"):
        for regime in ("moderate", "losses+small", "losses+large"):
            a, b, cc = [], [], []
            for dr in range(10):
                r = np.random.default_rng(600 + dr)
                d = d1_setup(100, 10, regime, r)
                x = d["x"]
                loss = x == -1.0

                def fun(t):
                    e, g = t
                    if form == "mult":
                        y = g * f(x, e)
                    else:
                        y = np.zeros(x.size, dtype=complex) - 1.0
                        xx = x[~loss]
                        y[~loss] = np.exp(g * np.log((1 + xx) / (1 + (1 - e) * xx))) - 1
                    M = np.zeros((x.size, KM), dtype=complex)
                    M[np.arange(x.size), d["mod"][d["edge_of"]]] = y
                    return noisy_or(M, d["hp"].astype(complex)).ravel()
                p, J = cjac(fun, [0.5, 0.5])
                I = fisher_bin(p, J)
                a.append(1 / np.sqrt(I[0, 0]))
                try:
                    C = np.linalg.inv(I)
                    b.append(np.sqrt(C[0, 0])); cc.append(C[0, 1] / np.sqrt(C[0, 0] * C[1, 1]))
                except np.linalg.LinAlgError:
                    b.append(np.inf); cc.append(np.nan)
            print(f"  {form:4s} {regime:12s}: SE(e) g known {np.median(a):.4g}; g learned {np.median(b):.4g}; corr {np.median(cc):+.3f}")


def R13():
    hdr("R13 ROUTES: per-group share logits (identifiability I7, design 1.3/T6) when each route's edge also carries a "
        "learned e grouped with its share group; slopes at rest pi_i e_i")
    def slopes(t, layout):
        D, eA, eB = t
        out = []
        for nA, nB in layout:
            den = nA + nB * np.exp(D)
            if nA:
                out.append(eA / den)
            if nB:
                out.append(eB * np.exp(D) / den)
        return np.array(out)
    for name, layout in [("mixed nodes only (2A+2B)", [(2, 2)]), ("mixed (2A+2B) and (1A+3B)", [(2, 2), (1, 3)]),
                         ("mixed (2A+2B) plus single-group nodes (4A), (4B)", [(2, 2), (4, 0), (0, 4)])]:
        _, J = cjac(lambda t: slopes(t, layout), [0.5, 0.5, 0.5])
        print(f"  {name:48s}: rank of d(slopes)/d(Delta, e_A, e_B) at rest = {np.linalg.matrix_rank(J)} of 3")
    # Fisher with the head known: k mixed nodes, n 5 perturbations per route, routes' e known or learned
    for regime in ("small", "moderate", "large"):
        res = []
        for learn_e in (False, True):
            for singles in (0, 20):
                ses = []
                for dr in range(5):
                    r = np.random.default_rng(700 + dr)
                    nodes = [(2, 2)] * 100 + [(4, 0)] * (singles // 2) + [(0, 4)] * (singles // 2)
                    rows = []  # (node, nA, nB, route group, module)
                    for j, (nA, nB) in enumerate(nodes):
                        for q in range(nA + nB):
                            for _ in range(5):
                                rows.append((nA, nB, 0 if q < nA else 1, j % KM))
                    rows = np.array(rows)
                    x = draw(regime, len(rows), r)

                    def fun(t):
                        D = t[0]
                        eA, eB = (t[1], t[2]) if learn_e else (0.5, 0.5)
                        nA, nB, grp, mod = rows.T
                        den = nA + nB * np.exp(D)
                        pi = np.where(grp == 0, 1 / den, np.exp(D) / den)
                        y = pi * f(x, np.where(grp == 0, eA, eB))
                        M = np.zeros((x.size, KM), dtype=complex)
                        M[np.arange(x.size), mod] = y
                        return noisy_or(M, head_default(5.0).astype(complex)).ravel()
                    t0 = [0.5, 0.5, 0.5] if learn_e else [0.5]
                    p, J = cjac(fun, t0)
                    ses.append(se_full(fisher_bin(p, J), 0)[0])
                res.append(f"e {'learned' if learn_e else 'known'}, {singles} single-group nodes: {np.median(ses):.4g}")
        print(f"  {regime:8s} SE(Delta), head known, 100 mixed nodes: " + "; ".join(res))


def R14():
    hdr("R14 identifiability I8: a group value against a sourced per-edge value and per-edge learning, as the spread sigma, "
        "the sourced error tau and the perturbations per edge n vary (depth 1, head known, gain 0.5; own code)")
    hp = head_default(5.0)
    for sigma in (0.25, 0.5, 1.0):
        r = np.random.default_rng(800)
        E, n = 100, 10
        le = r.normal(0, sigma, E)
        e_true = sig(le)
        d = d1_setup(E, n, "moderate", r, e_true=e_true)
        p_true = np.real(d1_probs(d, e_true.astype(complex), 0.5, hp.astype(complex), np.ones(E, complex)))

        def nll(eg):
            pm = np.real(d1_probs(d, np.full(E, eg, dtype=complex), 0.5, hp.astype(complex), np.ones(E, complex)))
            return -(p_true * np.log(pm) + (1 - p_true) * np.log(1 - pm)).sum()
        grid = np.linspace(0.05, 1.0, 400)
        vals = [nll(v) for v in grid]
        e_star = grid[int(np.argmin(vals))]
        line = [f"sigma {sigma}: group e* {e_star:.3f}"]
        for xh in (0.5, 2.0):
            tgt = 0.5 * f(xh, e_true)
            err_g = np.sqrt(np.mean((0.5 * f(xh, e_star) - tgt) ** 2))
            srcs = []
            for tau in (0.35, 0.7):
                errs = []
                for dr in range(20):
                    rr = np.random.default_rng(900 + dr)
                    es = sig(le + tau * rr.normal(size=E))
                    errs.append(np.sqrt(np.mean((0.5 * f(xh, es) - tgt) ** 2)))
                srcs.append(np.mean(errs))
            line.append(f"x {xh}: RMS target {np.sqrt(np.mean(tgt ** 2)):.4f}, group {err_g:.4f}, sourced tau 0.35 {srcs[0]:.4f}, tau 0.7 {srcs[1]:.4f}")
        print("  " + "; ".join(line))
    # per-edge learning as n grows (head known), sigma 0.5, against the group at x = 0.5
    for regime in ("moderate", "large"):
        out = []
        for n in (10, 100, 1000, 3000):
            r = np.random.default_rng(810)
            E = 100
            le = r.normal(0, 0.5, E)
            e_true = sig(le)
            d = d1_setup(E, n, regime, r, e_true=e_true)
            ses = []
            for i in range(0, E, 10):  # every tenth edge, its own Fisher with the head known
                def fun(t):
                    e = e_true.astype(complex).copy(); e[i] = t[0]
                    return d1_probs(d, e, 0.5, hp.astype(complex), np.ones(E, complex))
                pp, J = cjac(fun, [e_true[i]])
                ses.append(1 / np.sqrt(fisher_bin(pp, J)[0, 0]))
            se_med = np.median(ses)
            errs = []
            for dr in range(20):
                rr = np.random.default_rng(950 + dr)
                eh = np.clip(e_true + se_med * rr.normal(size=E), 0.01, 1.0)
                errs.append(np.sqrt(np.mean((0.5 * f(0.5, eh) - 0.5 * f(0.5, e_true)) ** 2)))
            out.append(f"n {n}: per-edge SE {se_med:.3g}, RMS error at x 0.5 {np.mean(errs):.4f}")
        print(f"  {regime:8s} sigma 0.5 (the group's error at x 0.5 is in the line above): " + "; ".join(out))


def R20():
    hdr("R20 what 'inf' means in identifiability.md: the same depth-1 Fisher with complex-step derivatives and no threshold")
    for regime in ("small", "moderate"):
        ses, ratios = [], []
        for dr in range(5):
            r = np.random.default_rng(1000 + dr)
            d = d1_setup(100, 10, regime, r)
            se, ratio = d1_group_se(d, np.arange(100))
            ses.append(se); ratios.append(ratio)
        print(f"  k 100 (every edge, one group), head learned, {regime:8s}: SE(e_G) {np.median(ses):.4g}; eigenvalue ratio {np.median(ratios):.2e}")
    # every edge per-edge learned with the head, small and moderate: one draw (100 + 16 parameters)
    for regime in ("small", "moderate"):
        r = np.random.default_rng(1100)
        d = d1_setup(100, 10, regime, r)

        def fun(t):
            return d1_probs(d, t[:100], 0.5, t[100:], np.ones(100, complex))
        p, J = cjac(fun, np.concatenate([np.full(100, 0.5), d["hp"]]))
        I = fisher_bin(p, J)
        ev = np.linalg.eigvalsh((I + I.T) / 2)
        C = np.linalg.inv((I + I.T) / 2)
        se = np.sqrt(np.clip(np.diag(C)[:100], 0, None))
        print(f"  every edge's e learned with the head, {regime:8s}: eigenvalues below 1e-10 of the largest: {(ev < 1e-10 * ev.max()).sum()}; "
              f"smallest ratio {ev.min() / ev.max():.2e}; median per-edge SE without a threshold {np.median(se):.4g}")


def R21():
    hdr("R21 identifiability I5's reading of LRE:700-704 power_mean: one message 0.37, two zero messages clamped at 1e-30")
    m = np.array([0.37, 0.0, 0.0])
    for p in (1.0, 1.01, 1.02, 1.05, 1.1, 1.5):
        w = np.maximum(np.abs(m), 1e-30) ** (p - 1)
        print(f"  p {p}: {(m * w).sum() / w.sum():.6f}")


def R16(path):
    hdr("R16 design G12 recount on the scratch build (illustration only), and the smallest groups under each key")
    import pandas as pd
    nodes = pd.read_parquet(f"{path}/nodes.parquet")
    edges = pd.read_parquet(f"{path}/edges.parquet")
    kind = nodes.set_index("node_id").node_type if "node_id" in nodes.columns else nodes.set_index(nodes.columns[0]).node_type
    edges = edges.assign(sk=edges.source_id.map(kind), tk=edges.target_id.map(kind))
    print(f"  {len(nodes)} nodes, {len(edges)} edges, node types {sorted(nodes.node_type.unique())}")
    for key in (["relation_type"], ["relation_type", "tk"], ["sk", "relation_type", "tk"]):
        sizes = edges.groupby(key).size()
        print(f"  key {key}: {len(sizes)} groups; smallest sizes {sorted(sizes.tolist())[:4]}")
    cat = edges[edges.relation_type == "catalyzed_by"].groupby("target_id").size()
    print(f"  catalyzed_by in-degree: share >= 2 {np.mean(cat >= 2):.3f}, max {cat.max()}")
    if "stoichiometric_coefficient" in edges.columns:
        sc = edges.stoichiometric_coefficient.dropna()
        print(f"  stoichiometric coefficients held: {len(sc)}; share not 1: {np.mean(sc != 1):.3f}")
    if "subsystem" in nodes.columns and "reversible" in nodes.columns:
        rx = nodes[nodes.node_type == "reaction"]
        print(f"  reaction nodes: {len(rx)}; reversible True: {int(rx.reversible.astype('boolean').fillna(False).sum())}; "
              f"distinct subsystems {rx.subsystem.nunique()}")


if __name__ == "__main__":
    print("refute_checks.py, 9 December 2026; numpy", np.__version__, "; test values only, not physiology")
    build = sys.argv[1] if len(sys.argv) > 1 else None
    for name in ["R1", "R2", "R3", "R9", "R12", "R21", "R13", "R22", "R11", "R15", "R14", "R20", "R10"]:
        globals()[name]()
        print(f"[elapsed {time.time() - T0:.0f} s]")
    if build:
        R16(build)
    print("\nall checks ran")
