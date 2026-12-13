"""synth_checks.py: independent spot-checks for the synthesis report (grouped learned parameters, 9 December 2026).
Own code; imports nothing from the repository or from the passes' scripts. Test values only, not physiology.
Derivatives by complex step. Run: python -I -B synth_checks.py > synth_checks_output.txt"""
import numpy as np

H = 1e-30
rng = np.random.default_rng(91209)


def hdr(s):
    print("\n" + "=" * 100 + "\n" + s + "\n" + "=" * 100)


def f(x, e):
    return e * x / (1 + (1 - e) * x)


def sig(z):
    return 1 / (1 + np.exp(-z))


def cjac(fun, th):
    th = np.asarray(th, float)
    v = np.real(fun(th.astype(complex))).ravel()
    J = np.zeros((v.size, th.size))
    for j in range(th.size):
        t = th.astype(complex)
        t[j] += 1j * H
        J[:, j] = np.imag(fun(t)).ravel() / H
    return v, J


def fisher(p, J):
    return (J / (p * (1 - p))[:, None]).T @ J


def se(I, i=0):
    I = (I + I.T) / 2
    return float(np.sqrt(np.linalg.inv(I)[i, i]))


hdr("S1 the map's closed forms: f(-1,e) = -1; negative-sign factor 1 - f_e(x) = (1 + (1 - 2e) x)/(1 + (1 - e) x)")
es = np.array([0.1, 0.3, 0.5, 0.8, 1.0])
print("f(-1, e):", f(-1.0, es))
for e in (0.5, 0.8, 0.95):
    xs = np.array([1, 3, 10])
    closed = (1 + (1 - 2 * e) * xs) / (1 + (1 - e) * xs)
    print(f"e {e}: 1 - f at x 1, 3, 10 = {np.round(1 - f(xs, e), 4)}; closed form {np.round(closed, 4)}; "
          f"zero at x = 1/(2e - 1) = {1/(2*e-1) if e > 0.5 else np.inf:.4f}")

hdr("S2 the same-pore table's count: 52 populations over 56 pore reactions; s single-pore populations need s + 2(52 - s) <= 56")
smin = min(s for s in range(53) if s + 2 * (52 - s) <= 56)
print(f"smallest number of single-pore populations: {smin}; populations with two or more pores at most {52 - smin}")

hdr("S3 G1 (c): spread at x = -0.9 of four (g, e) pairs with g e = 0.5, F = (1 + f_e(x))^g")
pairs = [(1.0, 0.5), (0.625, 0.8), (0.5, 1.0), (2.0, 0.25)]
for x in (0.01, -0.9, 3.0):
    v = np.array([(1 + f(x, e)) ** g for g, e in pairs])
    print(f"x {x:+.2f}: values {np.round(v, 5)}; spread {v.max() - v.min():.5f}")

hdr("S4 identifiability fact 4: rank deficiency of log g_r + log e_G equals the components of the relation-group graph (own layouts)")
ok = 0
for trial in range(300):
    R, G = rng.integers(2, 6), rng.integers(2, 6)
    present = rng.random((R, G)) < rng.uniform(0.2, 0.8)
    for r in range(R):
        if not present[r].any():
            present[r, rng.integers(G)] = True
    for g in range(G):
        if not present[:, g].any():
            present[rng.integers(R), g] = True
    rows = []
    for r, g in zip(*np.nonzero(present)):
        v = np.zeros(R + G); v[r] = 1; v[R + g] = 1; rows.append(v)
    A = np.array(rows)
    deficiency = R + G - np.linalg.matrix_rank(A)
    parent = list(range(R + G))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for r, g in zip(*np.nonzero(present)):
        parent[find(r)] = find(R + g)
    comps = len({find(a) for a in range(R + G)})
    ok += deficiency == comps
print(f"deficiency == components in {ok} of 300 random layouts")

hdr("S5 ROUTES (refute R13): slopes pi_i e_i with pi from per-group logits (0, Delta); rank at rest of d(log slopes)/d(Delta, e_A, e_B)")
def slopes(th, comps):
    D, eA, eB = th
    out = []
    for nA, nB in comps:
        den = nA + nB * np.exp(D)
        out += [eA / den] * nA + [eB * np.exp(D) / den] * nB
    return np.array(out)
for comps in ([(2, 2)], [(2, 2), (1, 3)], [(2, 2), (4, 0), (0, 4)]):
    _, J = cjac(lambda t: slopes(t, comps), [0.5, 0.5, 0.5])
    print(f"node compositions {comps}: rank {np.linalg.matrix_rank(J, tol=1e-9)} of 3")

hdr("S6 depth (refute R11): one group e on every edge, logistic head per module learned (slope, bias), gain known 0.5; chains s->a->b,"
    " module reads b only; seeds at a only (depth 1) or half at s, half at a (two depths); own design, 40 chains, 10 perturbations each")
def draw(reg, n):
    if reg == "small": return rng.uniform(-0.1, 0.1, n)
    if reg == "moderate": return rng.uniform(-0.5, 0.5, n)
    return rng.uniform(-0.95, 3.0, n)
g = 0.5
for reg in ("small", "moderate", "large"):
    res = {}
    for design in ("depth 1", "two depths"):
        vals = []
        for rep in range(10):
            n = 400
            x = draw(reg, n)
            deep = (np.arange(n) % 2 == 0) if design == "two depths" else np.zeros(n, bool)
            def p_of(th):
                e, c, b = th
                a = np.where(deep, g * f(x, e), x)       # seed at s moves a through one edge; seed at a sets a
                bval = g * f(a, e)
                return sig(b + c * bval)
            p, J = cjac(p_of, [0.5, 5.0, -1.0])
            vals.append(se(fisher(p, J), 0))
        res[design] = np.median(vals)
    print(f"{reg:9s}: SE(e) depth 1 {res['depth 1']:.4g}; two depths {res['two depths']:.4g}")

hdr("S7 per-node gates (refute R15): depth 1, 100 edges, k 20 share e, the other 80 known (e 0.5); one logistic module reads"
    " sum_i gate_i t_i; n 10 perturbations per edge; gates fixed at 0.5 (head slope and bias learned) or learned one per node"
    " (head bias learned, slope fixed as the gauge, since a common gate scale and the slope are one parameter)")
for reg in ("moderate", "large"):
    out = {}
    for gates in ("fixed", "learned"):
        vals = []
        for rep in range(10):
            E, k, n = 100, 20, 10
            grp = rng.choice(E, k, replace=False)
            x = draw(reg, E * n)
            node = np.repeat(np.arange(E), n)
            def p_of(th):
                e = np.full(E, 0.5) + 0j
                e[grp] = th[0]
                if gates == "learned":
                    c, b, gv = 5.0, th[1], th[2:]
                else:
                    c, b, gv = th[1], th[2], np.full(E, 0.5) + 0j
                t = g * f(x, e[node])
                return sig(b + c * gv[node] * t)
            th0 = [0.5, -1.0] + [0.5] * E if gates == "learned" else [0.5, 5.0, -1.0]
            p, J = cjac(p_of, th0)
            vals.append(se(fisher(p, J), 0))
        out[gates] = np.median(vals)
    print(f"{reg:9s}: SE(e_G) gates fixed {out['fixed']:.4g}; gates learned per node {out['learned']:.4g}")

hdr("S8 a group value against a sourced per-edge value (refute R14 / identifiability I8): RMS error of g f(x, e) at held-out x;"
    " group value by least squares over the training design (an approximation to the likelihood minimiser); test values")
for sigma in (0.25, 0.5, 1.0):
    z = rng.normal(0, sigma, 4000)
    e_true = sig(z)
    xt = rng.uniform(-0.5, 0.5, 40)
    grid = np.linspace(0.05, 1.0, 1901)
    sse = [np.sum((g * f(xt[None, :], e_true[:, None]) - g * f(xt[None, :], eg)) ** 2) for eg in grid]
    e_star = grid[int(np.argmin(sse))]
    line = f"sigma {sigma}: group e* {e_star:.3f}"
    for x in (0.5, 2.0):
        tgt = g * f(x, e_true)
        err_g = np.sqrt(np.mean((g * f(x, e_star) - tgt) ** 2))
        errs = []
        for tau in (0.35, 0.7):
            e_src = sig(z + rng.normal(0, tau, z.size))
            errs.append(np.sqrt(np.mean((g * f(x, e_src) - tgt) ** 2)))
        line += f"; x {x}: target RMS {np.sqrt(np.mean(tgt**2)):.4f}, group {err_g:.4f}, sourced tau 0.35 {errs[0]:.4f}, tau 0.7 {errs[1]:.4f}"
    print(line)

hdr("S9 refute_math Q18 / identifiability I5: one node, both inputs U(-0.5, 0.5), N 500, mixture lambda 1, logistic head b0 -1 known")
for b1 in (1.0, 3.0, 10.0):
    vals = []
    for rep in range(50):
        m1, m2 = rng.uniform(-0.5, 0.5, 500), rng.uniform(-0.5, 0.5, 500)
        def p_of(th):
            lam = th[0]
            y = (1 - lam) * (m1 + m2) + lam * ((1 + m1) * (1 + m2) - 1)
            return sig(-1.0 + b1 * y)
        p, J = cjac(p_of, [1.0])
        vals.append(se(fisher(p, J)))
    print(f"b1 {b1:4.1f}: SE(lambda) head known, median over 50 draws {np.median(vals):.3f}")
m1 = rng.uniform(-0.5, 0.5, 100)
_, J = cjac(lambda th: (1 - th[0]) * (m1 + 0) + th[0] * ((1 + m1) * 1 - 1), [0.3])
print(f"one moving input: max |dy/dlambda| = {np.abs(J).max():.2e}")

hdr("S10 identifiability fact 2 and 3 closed forms: two observations at +-x, unit noise, continuous readout")
for x in (0.1, 0.05):
    e = 0.5
    d = np.array([x * (1 + x) / (1 + (1 - e) * x) ** 2, -x * (1 - x) / (1 - (1 - e) * x) ** 2])
    fv = np.array([f(x, e), f(-x, e)])
    se_known = 1 / np.sqrt(d @ d)
    r = d - fv * (fv @ d) / (fv @ fv)       # the part a free scale cannot absorb
    se_free = 1 / np.sqrt(r @ r)
    print(f"x {x}: SE(e) scale known {se_known:.4f} (x SE {x*se_known:.4f}); scale free {se_free:.4g} (x^2 SE {x*x*se_free:.4f})")

hdr("S11 learning g beside e multiplies SE(e) by (identifiability I6 table, small row): ratios")
for a, b in ((13.7, 0.525), (26.6, 0.519), (13.6, 0.524), (23.4, 0.843)):
    print(f"{a}/{b} = {a/b:.1f}")

hdr("S12 shrinkage weight on an edge's own data, sigma^2/(sigma^2 + SE^2) in logit units (identifiability 8), SE_logit = SE_e / (e(1-e))")
for sigma in (0.5, 1.0):
    for se_e in (1.11, 0.55):
        se_l = se_e / 0.25
        print(f"sigma {sigma}, SE(e) {se_e}: weight on the edge's own data {sigma**2/(sigma**2 + se_l**2):.3f}")
print("\nall synthesis checks ran")
