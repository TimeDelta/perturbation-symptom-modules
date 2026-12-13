"""Non-sum aggregators under per-edge Michaelis-Menten saturation: checks M1 to M17 (Opus 5.5, 9 Dec 2026).

Not research: every number is a test value, not physiology. State units are the decided fractional deviation from rest
(y = -1 is complete loss). The per-edge map is f_e(x) = e x / (1 + (1 - e) x), e in (0, 1] (OD:201, 9.81 (2)).
An edge carries (w, e); its message is w f_e(x); its slope at rest is W = w e and its curvature share is s = 1 - e.
Fresh code: imports no sibling script.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

np.set_printoptions(precision=4, suppress=True)
rng = np.random.default_rng(20261209)


def hdr(t):
    print("\n== " + t)


def f(x, e):
    """Per-edge Michaelis-Menten map in fractional units."""
    return e * x / (1 + (1 - e) * x)


def finv(t, e):
    """Inverse of f_e on its range (-1, e/(1-e))."""
    return t / (e - (1 - e) * t)


# ---------------------------------------------------------------------------------------------------------------
hdr("M1 log-elasticity of a Michaelis-Menten factor: d log(1+f)/d log(1+x) = e/(1+(1-e)x), in (0, 1]")
worst = 0.0
lo, hi = 1.0, 0.0
for e in [0.02, 0.067, 0.3, 0.5, 0.9, 1.0]:
    for x in np.concatenate([-1 + np.logspace(-6, -0.01, 40), np.linspace(-0.5, 50, 200)]):
        z = np.log1p(x)
        hstep = 1e-6
        num = (np.log1p(f(np.expm1(z + hstep), e)) - np.log1p(f(np.expm1(z - hstep), e))) / (2 * hstep)
        ana = e / (1 + (1 - e) * x)
        worst = max(worst, abs(num - ana))
        lo, hi = min(lo, ana), max(hi, ana)
print(f"max |numerical - closed form| over the grid = {worst:.1e}; range of the log-elasticity on the grid: "
      f"[{lo:.4f}, {hi:.6f}]")
for e in [0.067, 0.5]:
    xs = np.array([-0.999999, -0.9, -0.5, 0.0, 1.0, 10.0])
    print(f"e={e}: linear slope f'(x) = e/(1+(1-e)x)^2 at x={xs}: {np.round(e / (1 + (1 - e) * xs) ** 2, 4)} "
          f"(1/e = {1 / e:.3f}); log slope {np.round(e / (1 + (1 - e) * xs), 4)}")
zs = np.linspace(-8, 8, 2001)
for e in [0.1, 0.5, 0.9]:
    phi = np.log1p(f(np.expm1(zs), e))
    d2 = np.diff(phi, 2)
    print(f"e={e}: phi(z) = log(1+f(e^z-1)) concave on z in [-8, 8]: max second difference {d2.max():.2e} (<= 0); "
          f"phi(z) - z at z=-8 is {phi[0] - zs[0]:.4f}, -log e = {-np.log(e):.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M2 P1 equals the normalised rate law v = k E prod_i S_i/(K_i+S_i), with e_i = K_i/(K_i+S_i0); E is the e=1 factor")
worst = 0.0
for _ in range(2000):
    n = rng.integers(1, 4)
    K = rng.lognormal(0, 1, n)
    S0 = rng.lognormal(0, 1, n)
    x = rng.uniform(-1, 4, n)
    yE = rng.uniform(-1, 2)
    v = lambda E, S: E * np.prod(S / (K + S))
    exact = v(1 + yE, S0 * (1 + x)) / v(1.0, S0) - 1
    e = K / (K + S0)
    p1 = (1 + f(yE, 1.0)) * np.prod(1 + f(x, e)) - 1
    worst = max(worst, abs(exact - p1))
print(f"2000 random (K, S0, x, y_E): max |exact - P1| = {worst:.1e}; f_1(x) = x exactly: {f(0.37, 1.0) == 0.37}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M3 first-order agreement and second-order difference at rest (finite differences)")


def jac_hess(F, n, h=1e-4):
    J = np.zeros(n)
    H = np.zeros((n, n))
    for i in range(n):
        ei = np.eye(n)[i] * h
        J[i] = (F(ei) - F(-ei)) / (2 * h)
        for j in range(n):
            ej = np.eye(n)[j] * h
            H[i, j] = (F(ei + ej) - F(ei - ej) - F(-ei + ej) + F(-ei - ej)) / (4 * h * h)
    return J, H


e3 = np.array([0.8, 0.5, 0.3])
w3 = np.array([1.0, 1.0, 1.0])
SUM = lambda x: np.sum(w3 * f(x, e3))
P1 = lambda x: np.prod(1 + f(x, e3)) - 1
Js, Hs = jac_hess(SUM, 3)
Jp, Hp = jac_hess(P1, 3)
print("sum of edge maps: J =", Js, " H =\n", Hs)
print("P1 product:       J =", Jp, " H =\n", Hp)
print("H_P1 - H_sum (off-diagonal should be e_i e_j):\n", Hp - Hs, "\n e_i e_j =\n", np.outer(e3, e3) - np.diag(e3 ** 2))
W = np.array([2.0, -1.5, 0.7])
s = np.array([0.4, 0.2, 0.1])
RF = lambda x: np.sum(W * x) / (1 + np.sum(s * x))
EM = lambda x: np.sum(W * x / (1 + s * x))
Jr, Hr = jac_hess(RF, 3)
Je, He = jac_hess(EM, 3)
print("shared denominator R: J =", Jr, "; sum of edge maps: J =", Je)
print("H_R - H_edgemaps:\n", Hr - He, "\n -(W_i s_j + W_j s_i) off the diagonal:\n",
      -(np.outer(W, s) + np.outer(s, W)) * (1 - np.eye(3)))
pi = 0.7
P2 = lambda x: pi * ((1 + f(x[0], e3[0])) * (1 + f(x[1], e3[1])) - 1) + (1 - pi) * f(x[2], e3[2])
Jq, Hq = jac_hess(P2, 3)
print("P2, route 1 = factors {0,1} share 0.7, route 2 = factor {2} share 0.3: J =", Jq,
      " (= share x e:", np.array([pi * e3[0], pi * e3[1], (1 - pi) * e3[2]]), ")")
print("P2 cross term H[0,1] =", round(Hq[0, 1], 4), "(share x e0 x e1 =", pi * e3[0] * e3[1], "); H[0,2] =", round(Hq[0, 2], 6))
for lam in [0.0, 0.5, 1.0]:
    G = lambda x, lam=lam: (1 - lam) * SUM(x) + lam * P1(x)
    Jg, Hg = jac_hess(G, 3)
    print(f"G mixture lambda={lam}: J = {Jg}; H[0,1] = {Hg[0, 1]:.4f} (lambda e0 e1 = {lam * e3[0] * e3[1]:.4f})")

# ---------------------------------------------------------------------------------------------------------------
hdr("M4 S1: rate = enzyme x substrate term; enzyme +/-50% with substrate -/+50%")
for eS in [1.0, 0.5]:
    for yE, xS in [(0.5, -0.5), (-0.5, 0.5)]:
        K, S0 = (np.inf, 1.0) if eS == 1.0 else (1.0, 1.0)
        exact = (1 + yE) * ((1 + xS) if eS == 1.0 else (S0 * (1 + xS) / (K + S0 * (1 + xS))) / (S0 / (K + S0))) - 1
        p1 = (1 + yE) * (1 + f(xS, eS)) - 1
        sm = yE + f(xS, eS)
        rf = (yE + eS * xS) / (1 + 0.0 * yE + (1 - eS) * xS)
        print(f"e_S={eS} (y_E, x_S)=({yE:+.1f},{xS:+.1f}): exact {exact:+.4f} | P1 {p1:+.4f} | sum of edge maps {sm:+.4f}"
              f" | shared denominator {rf:+.4f} | G lambda=0.5 {0.5 * sm + 0.5 * p1:+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M5 S2: complete loss of the enzyme inside its reaction-substrate loop")
for e, d in [(0.9, 0.9), (0.3, 0.3), (0.9, 0.3)]:
    lin = -1 / (1 + e * d)
    # decided per-edge MM sum, additive seed: y_v = -1 + f_e(y_S), y_S = -d y_v
    g = lambda yv: -1 + f(-d * yv, e) - yv
    mm = brentq(g, -1, 0)
    # P1, seed as a factor of the reaction: (1 + y_E)(1 + f_e(y_S)) with y_E = -1
    p1 = (1 + -1.0) * (1 + f(d, e)) - 1
    # additive seed at the gene node with regulators pushing +0.3, then P1 at the reaction
    yE_add = -1 + 0.3
    yE_fac = (1 - 1.0) * (1 + 0.3) - 1
    print(f"e={e}, d={d}: decided linear y_v={lin:.4f} (prior S2) | decided per-edge MM sum {mm:.4f} | P1 {p1:.4f}, "
          f"y_S = {-d * p1:.4f}")
print(f"gene node with regulators +0.3: additive seed y_E = {yE_add:+.2f}; seed as a factor y_E = {yE_fac:+.2f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M6 S3 / R2: parallel-conductance potential, test g=(1,0.3,0.1), E=(-90,50,-70) mV")
g = np.array([1.0, 0.3, 0.1])
E = np.array([-90.0, 50.0, -70.0])
V0 = g @ E / g.sum()
sh = g / g.sum()
Wk = sh * (E - V0)
ek = 1 - sh
exactV = lambda x: (g * (1 + x)) @ E / (g * (1 + x)).sum() - V0
Rform = lambda x: np.sum(Wk * x) / (1 + np.sum((1 - ek) * x))
edgemaps = lambda x: np.sum((Wk / ek) * f(x, ek))
linrow = lambda x: np.sum(Wk * x)
X = rng.uniform(-1, 3, (20000, 3))
X[0] = [-1, -1, 0]
errR = max(abs(exactV(x) - Rform(x)) for x in X)
errE = max(abs(exactV(x) - edgemaps(x)) for x in X)
print(f"V0 = {V0:.3f} mV; W_k = {np.round(Wk, 3)} mV (= 9.112's g_i(E_i-V)/g_total); e_k = 1 - s_k = {np.round(ek, 4)}")
print(f"20000 random multi-channel changes in [-1,3]^3: max |exact - R-form| = {errR:.1e} mV; "
      f"max |exact - sum of edge maps| = {errE:.2f} mV")
x = np.array([-1.0, -0.5, 0.0])
print(f"S3 (ch0 full block, ch1 half block): exact {exactV(x):.2f} | R-form {Rform(x):.2f} | sum of exact edge maps "
      f"{edgemaps(x):.2f} | linearised row {linrow(x):.2f} mV")
# only channels 0 and 1 are graph edges; channel 2 (a leak) is not: the R-form over the two edges is still exact
x2 = np.array([-0.7, 1.5, 0.0])
print(f"leak not in the graph, two edges moved (-0.7, +1.5): exact {exactV(x2):.4f}, R-form over the two edges "
      f"{np.sum(Wk[:2] * x2[:2]) / (1 + np.sum(sh[:2] * x2[:2])):.4f} mV; sum of s over the two edges = {sh[:2].sum():.3f} < 1")

# ---------------------------------------------------------------------------------------------------------------
hdr("M7 S18 / R1: competition at one site")
ta, tb = 0.9, 0.8
a, b = ta / (1 - ta), tb / (1 - tb)
print(f"inputs: occupancies alone 0.9 and 0.8 -> affinity ratios a = theta/(1-theta) = {a:.1f}, {b:.1f}")
print(f"total compound occupancy: summed {ta + tb:.2f} | one site (R-form) {(a + b) / (1 + a + b):.4f} | "
      f"independent sites 1-(1-ta)(1-tb) {1 - (1 - ta) * (1 - tb):.4f}")
for l in [1.0, 0.25]:
    th0 = l / (1 + l)
    exact = (l / (1 + l + a + b)) / th0 - 1
    rform = 1 / (1 + (1 - th0) * (a + b)) - 1
    print(f"endogenous agonist l={l} (resting occupancy {th0:.3f}): exact change {exact:.4f}; R-form from (theta_L0, "
          f"inputs) {rform:.4f}; decided sum of inputs {-ta - tb:.2f} (floor -1)")
worst = 0.0
for _ in range(2000):
    Ks, Ki, S0, I0 = rng.lognormal(0, 1, 4)
    xS, xI = rng.uniform(-1, 4, 2)
    v = lambda S, I: S / (Ks * (1 + I / Ki) + S)
    exact = v(S0 * (1 + xS), I0 * (1 + xI)) / v(S0, I0) - 1
    den = Ks * (1 + I0 / Ki) + S0
    thS, thI = S0 / den, Ks * I0 / Ki / den
    rf = ((1 - thS) * xS - thI * xI) / (1 + thS * xS + thI * xI)
    worst = max(worst, abs(exact - rf))
print(f"competitive inhibition v = Vmax S/(K(1+I/Ki)+S), 2000 random cases: max |exact - R-form| = {worst:.1e}")
Ks, Ki, S0, I0 = 1.0, 1.0, 1.0, 2.0
den = Ks * (1 + I0 / Ki) + S0
print(f"edge e of S with the inhibitor present at rest: joint 1 - theta_S = {1 - S0 / den:.4f}; "
      f"K/(K+S0) ignoring it = {Ks / (Ks + S0):.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M8 P2: parallel routes (isoforms) with resting shares from the decided edge weights")
pis = np.array([0.7, 0.3])
eS = 0.6
yEs = np.array([-1.0, 0.2])
xS = 0.8
p2 = np.sum(pis * (1 + yEs)) * (1 + f(xS, eS)) - 1
exact = np.sum(pis * (1 + yEs) * (1 + f(xS, eS))) - 1
print(f"shared substrate constant: P2 = (sum_r pi_r (1+y_Er)) (1+f(x_S)) - 1 = {p2:.4f}; route sum = {exact:.4f}")
eSr = np.array([0.6, 0.2])
exact2 = np.sum(pis * (1 + yEs) * (1 + f(xS, eSr))) - 1
fact = np.sum(pis * (1 + yEs)) * (1 + f(xS, np.sum(pis * eSr))) - 1
print(f"isoform-specific constants e=(0.6,0.2): routes {exact2:.4f}; factored with one share-weighted e {fact:.4f}")
xx = rng.uniform(-1, 3, (1000, 3))
ww = np.array([0.5, 0.3, 0.2])
ee = np.array([0.9, 0.4, 0.7])
d = max(abs(np.sum(ww * ((1 + f(x, ee)) - 1)) - np.sum(ww * f(x, ee))) for x in xx)
print(f"P2 with one factor per route equals the decided sum of edge maps: max difference {d:.1e}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M9 R3: a pool set by production = consumption, consumption depending on the pool")


def balance(yp, pis_c, yE_c, e_c):
    """Exact pool deviation: sum_c pi_c (1+yE_c)(1+f_c(y)) = 1 + yp; None if no root."""
    cap = np.sum(pis_c * (1 + yE_c) / np.where(e_c < 1, 1 - e_c, 1e-300))
    if 1 + yp >= cap:
        return None
    gfun = lambda y: np.sum(pis_c * (1 + yE_c) * (1 + f(y, e_c))) - (1 + yp)
    hi = 1.0
    while gfun(hi) < 0:
        hi *= 2
    return brentq(gfun, -1 + 1e-15, hi, xtol=1e-14)


for yp, yE, e in [(0.2, 0.0, 0.5), (0.0, -0.3, 0.5), (0.0, -0.3, 0.9), (0.2, -0.3, 0.3), (0.0, -0.5, 0.5)]:
    ex = balance(yp, np.array([1.0]), np.array([yE]), np.array([e]))
    lin_exact = (yp - yE) / e
    dec = {dd: (dd * yp - dd * yE) / (1 + dd * e) for dd in [1.0, 10.0, 100.0]}
    if ex is None:
        print(f"one consumer, y_p={yp:+.1f}, y_E={yE:+.1f}, e={e}: production reaches the consumer's capacity "
              f"(1+y_E)/(1-e) = {(1 + yE) / (1 - e):.3f}: no finite steady state; decided pool (a=d=1) "
              f"{dec[1.0]:.4f}")
        continue
    closed = finv((1 + yp) / (1 + yE) - 1, e)
    print(f"one consumer, y_p={yp:+.1f}, y_E={yE:+.1f}, e={e}: exact {ex:.4f} (closed form f_e^-1 {closed:.4f}); "
          f"linearised exact {lin_exact:.4f}; decided additive pool y_M = (a y_p - d y_E)/(1 + d e) with a = d = "
          f"1, 10, 100: {dec[1.0]:.4f}, {dec[10.0]:.4f}, {dec[100.0]:.4f}")
print("decided pool: the consumer term d/(1+d e) equals 1/e for no finite d (it would need 0 = 1); it approaches "
      "1/e as d -> infinity, a proportional controller turning into an integrator")
# multiplicative (log) integrator update and the additive one
for e, y0, yp in [(0.5, 0.0, 0.1), (0.1, 0.0, 0.1), (0.1, -0.9, 0.1), (0.05, 0.0, -0.95)]:
    pis_c, yE_c, e_c = np.array([0.6, 0.4]), np.array([-0.5, 0.0]), np.array([e, 0.8])
    target = balance(yp, pis_c, yE_c, e_c)
    cons = lambda y: np.sum(pis_c * (1 + yE_c) * (1 + f(y, e_c)))
    z = np.log1p(y0)
    for it in range(1, 5001):
        z = z + np.log1p(yp) - np.log(cons(np.expm1(z)))
        if abs(np.expm1(z) - target) < 1e-12:
            break
    y = y0
    div = None
    for it2 in range(1, 201):
        y = y + (1 + yp) - cons(y)
        if y <= -1 or not np.isfinite(y) or abs(y) > 1e6:
            div = it2
            break
        if abs(y - target) < 1e-12:
            break
    eps_bar = np.sum(pis_c * (1 + yE_c) * (1 + f(target, e_c)) * (e_c / (1 + (1 - e_c) * target))) / cons(target)
    print(f"two consumers (shares 0.6, 0.4; y_E=(-0.5, 0); e=({e},0.8)), y_p={yp}, start {y0}: balance {target:.6f}; log update converged in "
          f"{it} rounds (rate 1 - eps_bar = {1 - eps_bar:.4f}); additive update y += P - C(y): "
          + (f"left the domain at round {div}" if div else f"converged in {it2} rounds")
          + f"; additive slope at the start 1 - C'(y0) = {1 - np.sum(pis_c * (1 + yE_c) * e_c / (1 + (1 - e_c) * y0) ** 2):.3f}")
for e, yy in [(0.05, -0.99), (0.5, -0.99)]:
    pis_c, yE_c, e_c = np.array([0.6, 0.4]), np.array([-0.5, 0.0]), np.array([e, 0.8])
    Cp = np.sum(pis_c * (1 + yE_c) * e_c / (1 + (1 - e_c) * yy) ** 2)
    C = np.sum(pis_c * (1 + yE_c) * (1 + f(yy, e_c)))
    eps = np.sum(pis_c * (1 + yE_c) * (1 + f(yy, e_c)) * e_c / (1 + (1 - e_c) * yy)) / C
    print(f"slopes of the integrator updates at y={yy}, e=({e},0.8): additive 1 - C'(y) = {1 - Cp:.3f}; "
          f"log update 1 - eps_bar = {1 - eps:.3f}")
print("complete loss of the sole consumer: capacity 0 < production -> no steady state:",
      balance(0.0, np.array([1.0]), np.array([-1.0]), np.array([0.5])))
for eo in [0.5, 0.9]:
    r = balance(0.0, np.array([0.8, 0.2]), np.array([-1.0, 0.0]), np.array([0.5, eo]))
    print(f"lost consumer of share 0.8; remaining share 0.2 with e={eo}: capacity {0.2 / (1 - eo):.2f}; pool "
          + ("has no steady state" if r is None else f"rises to y = {r:.4f}"))

# ---------------------------------------------------------------------------------------------------------------
hdr("M10 existence and uniqueness: loops through product nodes")
ea, eb = 0.5, 0.5
for u1, u2 in [(0.0, 0.0), (-0.3, 0.0), (-0.6, -0.6)]:
    c = np.log1p(u1) + np.log1p(u2)
    zf = lambda z: np.log1p(f(np.expm1(np.log1p(f(np.expm1(z), eb)) + np.log1p(u2)), ea)) + np.log1p(u1) - z
    grid = np.linspace(-30.0123, 10.0077, 4000)  # no grid point falls exactly on rest
    vals = np.array([zf(zz) for zz in grid])
    roots = [brentq(zf, grid[i], grid[i + 1], xtol=1e-14) for i in range(len(grid) - 1) if vals[i] * vals[i + 1] < 0]
    gain0 = (1 + u1) * (1 + u2) / (ea * eb)
    print(f"2-node positive product loop, e=(0.5,0.5), u=({u1},{u2}): c1+c2={c:.3f} vs log(ea eb)={np.log(ea * eb):.3f};"
          f" interior roots y1 = {np.round(np.expm1(roots), 4)}; collapse (-1,-1) is a fixed point, loop gain there "
          f"{gain0:.3f} ({'stable' if gain0 < 1 else 'unstable'})")
# decided per-edge MM sum, unit weights: rest and collapse
print(f"decided sum, y1=f_a(y2), y2=f_b(y1), e=0.5: rest and (-1,-1) are both fixed points: f(-1) = {f(-1.0, 0.5)}; "
      f"loop gain at collapse 1/(ea eb) = {1 / (ea * eb):.1f} (unstable)")


def auto3(y, u, es):
    y1, y2, y3 = y
    return np.array([(1 + f(y2, es[0])) * (1 + f(y3, es[1])) - 1,
                     (1 + u[1]) * (1 + f(y1, es[2])) - 1,
                     (1 + u[2]) * (1 + f(y1, es[3])) - 1])


es = (0.5, 0.5, 0.5, 0.5)
zero = np.zeros(3)
Jr = np.zeros((3, 3))
for j in range(3):
    hj = np.eye(3)[j] * 1e-6
    Jr[:, j] = (auto3(hj, zero, es) - auto3(-hj, zero, es)) / 2e-6
print("3-node autocatalytic net (node 1 requires nodes 2 and 3; both require node 1), e=0.5 everywhere:")
print("  round Jacobian at rest eigenvalues", np.round(np.linalg.eigvals(Jr), 4), "-> continuous-time rates",
      np.round(np.linalg.eigvals(Jr - np.eye(3)).real, 4))
Jc = np.zeros((3, 3))
yc = -np.ones(3)
for j in range(3):
    hj = np.eye(3)[j] * 1e-7
    Jc[:, j] = (auto3(yc + hj, zero, es) - auto3(yc, zero, es)) / 1e-7
print("  round Jacobian at collapse (-1,-1,-1):\n", np.round(Jc, 4), "\n  eigenvalues", np.round(np.linalg.eigvals(Jc), 4))
sc = lambda yy: (1 + f(f(yy, 0.5), 0.5)) ** 2 - 1 - yy
grid = np.linspace(-0.999999, 0.5, 20001)
vals = np.array([sc(v) for v in grid])
mids = [brentq(sc, grid[i], grid[i + 1]) for i in range(len(grid) - 1) if vals[i] * vals[i + 1] < 0]
print("  interior fixed points of the reduced map y1 -> (1+f(f(y1)))^2 - 1:", np.round(mids, 6))
flow = lambda t, y, u: auto3(y, u, es) - y
for start in [np.array([-0.5, -0.5, -0.5]), np.array([-0.7, -0.7, -0.7]), np.array([-0.95, -0.95, -0.95])]:
    sol = solve_ivp(flow, (0, 400), start, args=(zero,), rtol=1e-10, atol=1e-12)
    print(f"  flow from {start}: ends at {np.round(sol.y[:, -1], 6)}")
y = np.zeros(3)
for u2 in list(np.linspace(0, -0.95, 20)) + list(np.linspace(-0.95, 0, 20)):
    y = solve_ivp(flow, (0, 400), y, args=(np.array([0, u2, 0.0]),), rtol=1e-10, atol=1e-12).y[:, -1]
print(f"  ramp of u2 from 0 to -0.95 and back to 0, relaxed by the flow at each level: ends at {np.round(y, 6)} "
      "(rest was (0,0,0))")
dsum = lambda t, y: np.array([0.5 * f(y[1], 0.5) + 0.5 * f(y[2], 0.5), f(y[0], 0.5), f(y[0], 0.5)]) - y
sol = solve_ivp(dsum, (0, 400), np.array([-0.95, -0.95, -0.95]), rtol=1e-10, atol=1e-12)
print(f"  the same net with node 1 a decided share-weighted sum (0.5, 0.5) of the same edge maps: flow from -0.95 ends at "
      f"{np.round(sol.y[:, -1], 6)}; loop gain at collapse 0.5*2*2 + 0.5*2*2 = {0.5 * 2 * 2 + 0.5 * 2 * 2:.1f} (unstable)")

# ---------------------------------------------------------------------------------------------------------------
hdr("M11 mixed network: negative loop through a product node (reaction x substrate pool)")
for e, d, yE in [(0.5, 1.0, 0.0), (0.9, 1.6, 0.0), (0.9, 1.6, -0.5), (0.9, 1.6, -0.9)]:
    yp = 0.3
    # reaction: (1+yE)(1+f(yS)) - 1; substrate pool (decided additive): yS = yp - d * yv
    F = lambda h: np.array([(1 + yE) * (1 + f(h[1], e)) - 1, yp - d * h[0]])
    root = brentq(lambda yS: yp - d * ((1 + yE) * (1 + f(yS, e)) - 1) - yS, -1 + 1e-12, 50)
    yv = (1 + yE) * (1 + f(root, e)) - 1
    loop = -d * (1 + yE) * e / (1 + (1 - e) * root) ** 2
    h = np.zeros(2)
    ok = None
    for it in range(1, 2001):
        h = F(h)
        if h[1] <= -1:
            h[1] = -1
        if np.max(np.abs(h - np.array([yv, root]))) < 1e-12:
            ok = it
            break
    print(f"e={e}, d={d}, y_E={yE}: unique root y_S={root:.4f}, y_v={yv:.4f}; loop gain at the root {loop:.4f}; "
          f"undamped round {'converged in ' + str(ok) + ' rounds' if ok else 'did not converge in 2000 rounds'}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M12 gradients: a factor at zero, log(0), and computing without singularity")
import torch

a = torch.tensor([0.0, 1.3, 0.4], dtype=torch.float64, requires_grad=True)
torch.prod(a).backward()
print("torch.prod backward at factors (0, 1.3, 0.4):", a.grad.numpy(), " leave-one-out products:", [1.3 * 0.4, 0, 0])
a2 = torch.tensor([0.0, 0.0, 0.4], dtype=torch.float64, requires_grad=True)
torch.prod(a2).backward()
print("two zero factors:", a2.grad.numpy())
a3 = torch.tensor([0.0, 1.3, 0.4], dtype=torch.float64, requires_grad=True)
torch.exp(torch.log(a3).sum()).backward()
print("the same product through exp(sum(log)):", a3.grad.numpy(), "(log(0) = -inf gives nan)")
x = torch.tensor([-1.0, 0.5], dtype=torch.float64, requires_grad=True)
e_t = torch.tensor([1.0, 0.5], dtype=torch.float64)
y = torch.prod(1 + e_t * x / (1 + (1 - e_t) * x)) - 1
y.backward()
print("P1 node, enzyme lost (x_E = -1, e = 1) and substrate +0.5 (e = 0.5): y =", y.item(), "; dy/dx =", x.grad.numpy())

# ---------------------------------------------------------------------------------------------------------------
hdr("M13 the floor at -1")
X = rng.uniform(-1, 20, (100000, 3))
ee = rng.uniform(0.01, 1, (100000, 3))
prodmin = np.min(np.prod(1 + f(X, ee), axis=1) - 1)
th = rng.uniform(0, 0.33, (100000, 3))
r1min = np.min((1 + X[:, 0]) / (1 + np.sum(th * X, axis=1)) - 1)
print(f"P1 with MM factors over 100000 random states: min y = {prodmin:.3e} (>= -1); R1 with sum theta < 1: min y = {r1min:.3e}")
inh = lambda x, t: 1 / (1 + t * x)
print(f"an inhibitor as a factor 1/(1+theta x) at x = 50, theta = 0.5: {inh(50, 0.5):.4f} (> 0); as a negative addend "
      f"1 - theta x/(1+theta x)... w f form with w=-theta/(1-theta): 1 + w f_(1-theta)(50) = {1 + (-0.5 / 0.5) * f(50, 0.5):.4f}")
yS, yP = -0.5, 1.0
print(f"net-flux group (forward 2, reverse 1 at rest; substrate -50%, product +100%): 1 + (2(1+yS) - (1+yP) - 1)/1 - 1 = "
      f"{(2 * (1 + yS) - (1 + yP)) / 1 - 1:.2f} (below -1: the net flux reverses)")
sfb = np.array([0.5, 0.5, 0.5])
den = 1 + np.sum(sfb * np.array([-1, -1, 0.0]))
print(f"R-form with a fallback e = 0.5 on three edges (sum s = {sfb.sum()}): two inputs at -1 give a denominator {den}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M14 headroom under per-edge saturation")
for H in [0.5, 2.0, 9.0]:
    e = H / (1 + H)
    print(f"single MM edge with sourced headroom H={H}: e = H/(1+H) = {e:.4f}; ceiling f(inf) = e/(1-e) = "
          f"{f(1e12, e):.4f}")
es2 = np.array([0.5, 0.75])
print(f"P1 node with factors e=(0.5, 0.75): ceiling prod 1/(1-e) - 1 = {np.prod(1 / (1 - es2)) - 1:.2f}; numerically "
      f"{np.prod(1 + f(1e12, es2)) - 1:.2f}; the sum of the same edge maps tops out at {np.sum(f(1e12, es2)):.2f}")
thA = 0.2
print(f"R1 agonist with resting occupancy {thA}: ceiling 1/theta - 1 = {1 / thA - 1:.2f}; numerically "
      f"{(1 + 1e12) / (1 + thA * 1e12) - 1:.2f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M15 integrators (S15) under additive and multiplicative aggregation")
for gl in [1.0, 0.98]:
    xs = []
    for u in [0.3, -0.5]:
        h = np.zeros(3)
        for _ in range(20000):
            h = h + 0.1 * (np.array([u - h[1], gl * h[2] + h[0], h[1]]) - h)
        xs.append(h[0])
    print(f"S15 additive, loop gain {gl}: x at u=0.3, -0.5: {np.round(xs, 5)}")
e = 0.9
for label, rnd in [("MM on z and w (the integrator's own path)", lambda h, u: np.array([u - h[1], f(h[2] + h[0], e), f(h[1], e)])),
                   ("MM on the sensor edge x -> z only", lambda h, u: np.array([u - h[1], h[2] + f(h[0], e), h[1]]))]:
    h = np.zeros(3)
    for _ in range(40000):
        h = h + 0.05 * (rnd(h, 0.3) - h)
    print(f"{label}, u=0.3: x = {h[0]:.5f}")
for u in [-0.5, 0.3, 2.0, -0.99]:
    zx, zz = 0.0, 0.0
    for _ in range(20000):
        zx = np.log1p(u) - zz
        zz = zz + 0.5 * zx
    print(f"multiplicative: 1+y_x = (1+u)/(1+y_z), z integrates log(1+y_x); u={u}: y_x = {np.expm1(zx):.2e}, "
          f"y_z = {np.expm1(zz):.4f}")
print("u = -1 (complete loss of the input): 1+y_x = 0 for every z, so log(1+y_x) = -inf and the integrator has no fixed point")

# ---------------------------------------------------------------------------------------------------------------
hdr("M16 G: a learned mixture lambda (sum vs product), what data identify it")
N = 500


def info(x1, x2, kind, beta0=-1.0, beta1=3.0, sigma=0.05):
    m1, m2 = x1, x2
    ysum = m1 + m2
    yprod = (1 + m1) * (1 + m2) - 1
    y = yprod  # planted lambda = 1
    dy = yprod - ysum  # = m1 m2, the only place lambda acts
    if kind == "continuous":
        return np.sum(dy ** 2) / sigma ** 2
    p = 1 / (1 + np.exp(-(beta0 + beta1 * y)))
    if kind == "binary_known_head":
        return np.sum(p * (1 - p) * beta1 ** 2 * dy ** 2)
    # binary with beta0, beta1 learned too: Schur complement of the 3x3 Fisher matrix
    G = np.stack([np.ones_like(y), y, beta1 * dy], 1)
    F = (G * (p * (1 - p))[:, None]).T @ G
    return F[2, 2] - F[2, :2] @ np.linalg.solve(F[:2, :2], F[:2, 2])


for lab, (x1, x2) in {
    "small, both inputs move (U(-0.1,0.1))": (rng.uniform(-0.1, 0.1, N), rng.uniform(-0.1, 0.1, N)),
    "moderate, both move (U(-0.5,0.5))": (rng.uniform(-0.5, 0.5, N), rng.uniform(-0.5, 0.5, N)),
    "large, both move (U(-1,2))": (rng.uniform(-1, 2, N), rng.uniform(-1, 2, N)),
    "only one input moves (U(-1,2), 0)": (rng.uniform(-1, 2, N), np.zeros(N)),
}.items():
    out = []
    for kind in ["continuous", "binary_known_head", "binary_learned_head"]:
        I = info(x1, x2, kind)
        out.append("inf" if I <= 1e-300 else f"{1 / np.sqrt(I):.3g}")
    print(f"{lab}: SE(lambda) with N={N}: continuous (sigma 0.05) {out[0]}; binary, head known {out[1]}; "
          f"binary, head learned {out[2]}")
x1, x2 = rng.uniform(-0.5, 0.5, N), rng.uniform(-0.5, 0.5, N)
ys, yp = x1 + x2, (1 + x1) * (1 + x2) - 1
i, j = np.triu_indices(N, 1)
flips = np.mean(np.sign(ys[i] - ys[j]) != np.sign(yp[i] - yp[j]))
print(f"moderate perturbations: share of perturbation pairs whose order differs between lambda=0 and lambda=1: {flips:.4f}")
x1s, x2s = rng.uniform(-0.1, 0.1, N), rng.uniform(-0.1, 0.1, N)
ys, yp = x1s + x2s, (1 + x1s) * (1 + x2s) - 1
print(f"small perturbations: share of pairs reordered: {np.mean(np.sign(ys[i] - ys[j]) != np.sign(yp[i] - yp[j])):.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M17 exponents: stoichiometry and where a shared gain sits")
x = np.array([-1.0, -0.5, 0.5, 2.0])
print("mass action v = k S^2: factor (1+x)^2 at x =", x, "->", (1 + x) ** 2 - 1, "; slope at rest 2, outside e in (0,1]")
for gr in [0.5, 1.5]:
    print(f"shared relation gain g={gr} on a required factor (e=0.6) at x=-1: as an exponent (1+f)^g - 1 = "
          f"{(1 + f(-1.0, 0.6)) ** gr - 1:.4f}; as a multiplier 1 + g f - 1 = {gr * f(-1.0, 0.6):.4f}; slopes at rest "
          f"{gr * 0.6:.2f} both")

# ---------------------------------------------------------------------------------------------------------------
hdr("M18 two side results: the generalised mean's second order, and a conserved pair as a shared denominator")
pis3 = np.array([0.5, 0.3, 0.2])
for p in [1.0, 0.0, -1.0, 3.0]:
    worst = 0.0
    for t in [1e-2, 5e-3]:
        m = t * np.array([1.0, -2.0, 0.5])
        gm = np.exp(np.sum(pis3 * np.log1p(m))) if p == 0 else np.sum(pis3 * (1 + m) ** p) ** (1 / p)
        second = (p - 1) / 2 * (np.sum(pis3 * m ** 2) - np.sum(pis3 * m) ** 2)
        worst = max(worst, abs((gm - 1 - np.sum(pis3 * m)) - second) / t ** 3)
    print(f"generalised mean of factors, exponent p={p}: |remainder after the second-order term| / t^3 <= {worst:.3f} "
          f"(bounded: the expansion (p-1)/2 Var_pi(m) holds)")
m = np.array([0.4, -0.3, 0.2])
print(f"p -> 0 is the share-weighted geometric mean prod (1+m_i)^pi_i - 1 = {np.prod((1 + m) ** pis3) - 1:.4f}; the "
      f"required-factor product prod (1+m_i) - 1 = {np.prod(1 + m) - 1:.4f}")
for a_sh in [0.2, 0.5]:
    b_sh = 1 - a_sh
    kf, kr = b_sh, a_sh
    for yf, yr in [(-1.0, 0.0), (-0.5, 0.3), (1.0, -0.2)]:
        exact = (kr * (1 + yr) / (kf * (1 + yf) + kr * (1 + yr))) / a_sh - 1
        rform = (b_sh * yr - b_sh * yf) / (1 + a_sh * yr + b_sh * yf)
        print(f"conserved pair A <-> B, resting share of A a={a_sh}: forward capacity {yf:+.1f}, reverse {yr:+.1f}: "
              f"exact y_A {exact:+.4f}, shared denominator {rform:+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("M19 log-slope of an inhibitory factor, and a weighted-norm contraction certificate in log coordinates")
worst, mx = 0.0, 0.0
for th in [0.1, 0.5, 0.9]:
    for x in np.concatenate([-1 + np.logspace(-6, -0.01, 30), np.linspace(-0.5, 200, 300)]):
        z, hh = np.log1p(x), 1e-6
        psi = lambda zz: -np.log1p(th * np.expm1(zz))
        num = (psi(z + hh) - psi(z - hh)) / (2 * hh)
        ana = -th * (1 + x) / (1 + th * x)
        worst, mx = max(worst, abs(num - ana)), max(mx, abs(ana))
print(f"inhibitory factor 1/(1+theta x): log-slope -theta(1+x)/(1+theta x); max |FD - closed form| {worst:.1e}; "
      f"largest |slope| on the grid {mx:.4f} (< 1)")
# net: z1 = phi_0.5(z2) + log(1+u1); z2 = psi_0.5(z3) + log(1+u2); z3 = psi_0.5(z1) + log(1+u3)
# bound matrix B: |phi'| <= 1, |psi'| <= 0.5 everywhere -> rho(B) = (1*0.5*0.5)^(1/3)
B = np.array([[0, 1.0, 0], [0, 0, 0.5], [0.5, 0, 0]])
rho = max(abs(np.linalg.eigvals(B)))
phi = lambda zz, e: np.log1p(f(np.expm1(zz), e))
psi = lambda zz, t: -np.log1p(t * np.expm1(zz))
uu = np.log1p(np.array([-0.3, 0.4, 0.0]))
Fz = lambda z: np.array([phi(z[1], 0.5) + uu[0], psi(z[2], 0.5) + uu[1], psi(z[0], 0.5) + uu[2]])
ends = []
for _ in range(30):
    z = rng.uniform(-10, 5, 3)
    for _ in range(400):
        z = Fz(z)
    ends.append(z)
ends = np.array(ends)
print(f"3-node net (one MM factor, two inhibitory factors, theta 0.5): rho(B) = {rho:.4f} < 1; plain iteration from 30 "
      f"random starts in [-10,5]^3: spread of end points {np.ptp(ends, axis=0).max():.1e}; fixed point y = "
      f"{np.round(np.expm1(ends[0]), 6)}")
