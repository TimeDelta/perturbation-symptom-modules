"""refute_math_checks.py: an independent re-derivation of the claims of math.md (M1-M19) and design.md (Z1-Z12).

Opus 5.5, 9 December 2026. Not research: mathematics only. Every number is a test value, not physiology, except Q28,
which reads the build's own constants through mechanistic_pathway_learning/graph/membrane_potential.py (read only).
Imports no sibling script of this folder. Run from anywhere: python -I refute_math_checks.py
Check ids are Q1 to Q36; the report refute_math.md cites them.
"""
import sys

import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(1209)
WORKTREE = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208"


def hdr(t):
    print("\n== " + t)


def mm(x, e):
    """Per-edge Michaelis-Menten map of 9.81 note (2): f(x) = e x / (1 + (1 - e) x)."""
    return e * x / (1 + (1 - e) * x)


def mmp(x, e):
    return e / (1 + (1 - e) * x) ** 2


def mm_inv(t, e):
    return t / (e - (1 - e) * t)


# ------------------------------------------------------------------------------------------------------------------
hdr("Q1 (M1) log-slope of a Michaelis-Menten factor; linear-coordinate slope at complete loss")
worst, smin, smax, conc = 0.0, 1.0, 0.0, -np.inf
for e in np.linspace(0.02, 1.0, 50):
    phi = lambda z: z - np.logaddexp(np.log(e), np.log1p(-e) + z) if e < 1 else z   # stable form of log(1 + f)
    for x in np.concatenate([-1 + np.logspace(-9, -0.3, 40), np.linspace(-0.4, 50, 200)]):
        z = np.log1p(x)
        h = 1e-6 * max(1.0, abs(z))
        num = (phi(z + h) - phi(z - h)) / (2 * h)
        ana = e / (1 + (1 - e) * x)
        worst = max(worst, abs(num - ana))
        smin, smax = min(smin, ana), max(smax, ana)
        h2 = 1e-3
        conc = max(conc, phi(z + h2) - 2 * phi(z) + phi(z - h2))
print(f"max |finite difference - e/(1+(1-e)x)| = {worst:.1e}; slope range on grid [{smin:.5f}, {smax:.6f}]; "
      f"largest second difference of phi {conc:.1e} (<= 0: concave)")
e = 0.1
print(f"phi(z) - z at z = -8, e = 0.1: {np.log1p(mm(np.expm1(-8.0), e)) + 8:.4f}; -log e = {-np.log(e):.4f}")
print(f"linear-coordinate slope at x = -1: 1/e = {1 / 0.067:.3f} at e = 0.067, {mmp(-1.0, 0.5):.3f} at e = 0.5; "
      f"ratio to the slope at rest 1/e^2 = {1 / 0.067 ** 2:.1f} at e = 0.067 (9.81 note (2) says 'about 225')")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q2 (M2) P1 against the normalised independent-binding rate law v = k E prod S_i/(K_i + S_i)")
worst = 0.0
for _ in range(3000):
    n = rng.integers(1, 5)
    K, S0 = rng.uniform(0.05, 20, n), rng.uniform(0.05, 20, n)
    x, yE = rng.uniform(-1, 4, n), rng.uniform(-1, 3)
    S = S0 * (1 + x)
    exact = (1 + yE) * np.prod(S / (K + S)) / np.prod(S0 / (K + S0)) - 1
    p1 = (1 + yE) * np.prod(1 + mm(x, K / (K + S0))) - 1
    worst = max(worst, abs(exact - p1) / max(1.0, abs(exact)))
print(f"largest relative error over 3000 cases: {worst:.1e}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q3 (M3) first-order agreement at rest, and where it fails")


def jac_hess(F, n, h=1e-4):
    J = np.array([(F(h * np.eye(n)[i]) - F(-h * np.eye(n)[i])) / (2 * h) for i in range(n)])
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            ei, ej = h * np.eye(n)[i], h * np.eye(n)[j]
            H[i, j] = (F(ei + ej) - F(ei - ej) - F(-ei + ej) + F(-ei - ej)) / (4 * h * h)
    return J, H


ee = np.array([0.8, 0.5, 0.3])
P1 = lambda x: np.prod(1 + mm(x, ee)) - 1
SUM = lambda x: np.sum(mm(x, ee))
J1, H1 = jac_hess(P1, 3)
Js, Hs = jac_hess(SUM, 3)
print(f"P1 vs sum of the same maps (w = 1): Jacobian diff {np.abs(J1 - Js).max():.1e}; Hessian diff off-diagonal "
      f"{np.round((H1 - Hs)[np.triu_indices(3, 1)], 4)} (e_i e_j = {np.round([0.4, 0.24, 0.15], 4)}); "
      f"diagonal diff {np.abs(np.diag(H1 - Hs)).max():.1e}")
W, s = np.array([0.5, -0.4, 0.2]), np.array([0.4, 0.3, 0.05])
R1 = lambda x: np.dot(W, x) / (1 + np.dot(s, x))
R1sum = lambda x: np.sum(W * x / (1 + s * x))
Jr, Hr = jac_hess(R1, 3)
Jrs, Hrs = jac_hess(R1sum, 3)
pred = -(np.outer(W, s) + np.outer(s, W))
np.fill_diagonal(pred, 0)
print(f"R1 vs sum of its edge maps: Jacobian diff {np.abs(Jr - Jrs).max():.1e}; Hessian diff - predicted "
      f"-(W_i s_j + W_j s_i) off-diagonal: {np.abs((Hr - Hrs) - pred).max():.1e}")
# ALL-OF minimum: directional derivative at rest is min_k d_k, which is not linear in d, so there is no Jacobian.
MIN = lambda x: np.min(1 + x) - 1
t = 1e-6
dd = {"(1,0)": np.array([1.0, 0.0]), "(0,1)": np.array([0.0, 1.0]), "(1,1)": np.array([1.0, 1.0]),
      "(-1,0)": np.array([-1.0, 0.0]), "(1,-1)": np.array([1.0, -1.0])}
dirs = {k: (MIN(t * v) - MIN(0 * v)) / t for k, v in dd.items()}
print("ALL-OF minimum, one-sided directional derivatives at rest: " + ", ".join(f"{k}: {v:+.3f}" for k, v in dirs.items())
      + f"; additivity fails: D(1,0) + D(0,1) = {dirs['(1,0)'] + dirs['(0,1)']:+.3f} vs D(1,1) = {dirs['(1,1)']:+.3f}")
# R3 at lambda = 0 against the decided pool with finite weights: first-order response differs (math.md's own M9)
for yp in (0.002, 0.2):
    e = 0.5
    r3 = mm_inv(yp, e)                              # exact balance, one consumer, y_E = 0
    lin = yp / e
    dec = {d: d * yp / (1 + d * e) for d in (1.0, 10.0, 100.0)}
    print(f"R3 (lambda 0, one consumer e 0.5) at y_p = {yp}: exact {r3:.6f}, linearised {lin:.6f}; decided pool a = d "
          f"= 1, 10, 100: {dec[1.0]:.6f}, {dec[10.0]:.6f}, {dec[100.0]:.6f}; ratio decided(a=d=1)/exact "
          f"{dec[1.0] / r3:.4f}")
# SITE with a compound absent at rest (design row 8) against the decided input "occupancy is the magnitude"
for th0 in (0.2, 0.5, 0.8):
    for occ in (0.001, 0.01):
        a_c = occ / (1 - occ)
        site = 1 / (1 + (1 - th0) * a_c) - 1
        print(f"  agonist resting occupancy {th0}, blocker occupancy {occ}: SITE {site:+.6f}; decided input {-occ:+.6f}; "
              f"ratio {site / -occ:.4f} (1 - theta0 = {1 - th0:.2f})")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q4 (M4) S1: enzyme +/-50% with substrate -/+50%")
for eS in (1.0, 0.5):
    for xE, xS in ((0.5, -0.5), (-0.5, 0.5)):
        exact = (1 + xE) * (1 + mm(xS, eS)) - 1
        sm = xE + mm(xS, eS)
        r1 = (1.0 * xE + eS * xS) / (1 + 0.0 * xE + (1 - eS) * xS)
        print(f"e_S {eS}, enzyme {xE:+.1f}, substrate {xS:+.1f}: P1 {exact:+.4f}; sum of edge maps {sm:+.4f}; "
              f"shared denominator {r1:+.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q5 (M5) S2: complete loss of the enzyme inside its reaction-substrate loop")
for e, d in ((0.9, 0.9), (0.3, 0.3), (0.9, 0.3)):
    lin = -1 / (1 + e * d)
    g = lambda yv: -1 + mm(-d * yv, e) - yv     # per-edge MM on the substrate edge, linear depletion y_S = -d y_v
    mmroot = brentq(g, -1.0, 0.0)
    prod = (1 + -1.0) * (1 + mm(-d * -1.0, e)) - 1
    print(f"(e, d) = ({e}, {d}): decided linear sum {lin:.4f}; sum with MM substrate edge {mmroot:.4f}; product {prod:.4f}")
print(f"seed with regulators +0.3: additive {-1 + 0.3:+.2f}; factor {(1 - 1) * (1 + 0.3) - 1:+.2f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q6 (M6) S3 / R2 parallel-conductance potential")
g = np.array([1.0, 0.3, 0.1])
E = np.array([-90.0, 50.0, -70.0])
V0 = (g * E).sum() / g.sum()
sh = g / g.sum()
W = sh * (E - V0)
print(f"V0 {V0:.3f} mV; W {np.round(W, 3)}; e = 1 - s {np.round(1 - sh, 4)}")
Vx = lambda x: (g * (1 + x) * E).sum() / (g * (1 + x)).sum() - V0
R2 = lambda x: (W * x).sum() / (1 + (sh * x).sum())
x = np.array([-1.0, -0.5, 0.0])
print(f"channel 0 blocked, channel 1 half: exact {Vx(x):.2f}; R2 {R2(x):.2f}; sum of exact edge maps "
      f"{(W * x / (1 + sh * x)).sum():.2f}; linearised {(W * x).sum():.2f} mV")
w1 = w2 = 0.0
for _ in range(20000):
    x = rng.uniform(-1, 3, 3)
    w1 = max(w1, abs(Vx(x) - R2(x)))
    w2 = max(w2, abs(Vx(x) - (W * x / (1 + sh * x)).sum()))
print(f"20000 random cases: max |exact - R2| {w1:.1e} mV; max |exact - sum of edge maps| {w2:.2f} mV")
x = np.array([-0.7, 1.5, 0.0])
print(f"channels 0, 1 as edges only (channel 2 outside the graph), change (-0.7, +1.5): exact {Vx(x):.4f}; R2 "
      f"{(W[:2] * x[:2]).sum() / (1 + (sh[:2] * x[:2]).sum()):.4f}; sum of s over the two edges {sh[:2].sum():.3f}")
# a constant current outside the graph (a pump) leaves R2 exact with V0 the actual resting potential
Ip = -20.0
V0p = ((g * E).sum() + Ip) / g.sum()
Wp = sh * (E - V0p)
worst = 0.0
for _ in range(5000):
    x = rng.uniform(-1, 3, 3)
    ex = ((g * (1 + x) * E).sum() + Ip) / (g * (1 + x)).sum() - V0p
    worst = max(worst, abs(ex - (Wp * x).sum() / (1 + (sh * x).sum())))
print(f"with a constant current outside the graph (V0 {V0p:.2f} mV, not the passive {V0:.2f}): max |exact - R2 with "
      f"W = s (E - V0)| {worst:.1e} mV")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q7 (M7) R1: competition at one site, competitive inhibition, S18")
worst = 0.0
for _ in range(3000):
    n = rng.integers(2, 5)
    a0 = rng.uniform(0.01, 10, n)
    x = rng.uniform(-1, 4, n)
    th = a0 / (1 + a0.sum())
    exact = (a0[0] * (1 + x[0]) / (1 + (a0 * (1 + x)).sum())) / th[0] - 1
    Wv = -th.copy()
    Wv[0] = 1 - th[0]
    r1 = (Wv * x).sum() / (1 + (th * x).sum())
    worst = max(worst, abs(exact - r1))
    # the same through per-edge maps: e_j = 1 - theta_j, w_A = 1, w_j = -theta_j/(1-theta_j)
print(f"one-site competition, 3000 cases: max |exact - R1| {worst:.1e}")
worst = 0.0
for _ in range(3000):
    s0, i0 = rng.uniform(0.01, 10, 2)
    xS, xI = rng.uniform(-1, 4, 2)
    v = lambda s_, i_: s_ / (1 + i_ + s_)
    exact = v(s0 * (1 + xS), i0 * (1 + xI)) / v(s0, i0) - 1
    tS, tI = s0 / (1 + s0 + i0), i0 / (1 + s0 + i0)
    worst = max(worst, abs(exact - ((1 - tS) * xS - tI * xI) / (1 + tS * xS + tI * xI)))
print(f"competitive inhibition, 3000 cases: max error {worst:.1e}; joint slope at S0 = K, I0 = 2 Ki: "
      f"{1 - 1 / 4:.2f}; slope alone {1 - 1 / 2:.2f}")
a1, a2 = 9.0, 4.0
print(f"S18: joint occupancy {(a1 + a2) / (1 + a1 + a2):.4f}; independent sites {1 - (1 - 0.9) * (1 - 0.8):.2f}; summed 1.70")
for th0 in (0.5, 0.2):
    aL = th0 / (1 - th0)
    exact = (aL / (1 + aL + a1 + a2)) / th0 - 1
    form = 1 / (1 + (1 - th0) * (a1 + a2)) - 1
    print(f"endogenous agonist at resting occupancy {th0}: exact change {exact:.4f}; R1 form {form:.4f}")
print(f"three edges with fallback e = 0.5 at one site: sum s = {3 * 0.5}; two at -1: denominator {1 - 0.5 - 0.5:.1f}")
print(f"R1 with an e = 1 enzyme edge (s = 0) and e = 1 substrate: S1 gives {(0.5 - 0.5) / 1:.1f} and {(-0.5 + 0.5) / 1:.1f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q8 (M8) P2: routes")
worst = 0.0
for _ in range(1000):
    k = rng.integers(1, 5)
    pi = rng.dirichlet(np.ones(k))
    ek = rng.uniform(0.05, 1, k)
    x = rng.uniform(-1, 3, k)
    worst = max(worst, abs((pi * (1 + mm(x, ek))).sum() - 1 - (pi * mm(x, ek)).sum()))
print(f"one factor per route equals the share-weighted sum: max diff {worst:.1e}")
pi, yE, eS, xS = np.array([0.7, 0.3]), np.array([-1.0, 0.2]), 0.6, 0.8
print(f"isoforms sharing e_S = 0.6: {(pi * (1 + yE)).sum() * (1 + mm(xS, eS)) - 1:.4f}")
eiso = np.array([0.6, 0.2])
print(f"isoform-specific e (0.6, 0.2): {(pi * (1 + yE) * (1 + mm(xS, eiso))).sum() - 1:.4f}; one share-weighted e "
      f"{(pi * eiso).sum():.2f}: {(pi * (1 + yE)).sum() * (1 + mm(xS, (pi * eiso).sum())) - 1:.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q9 (M9) R3: balance, decided pool, log-integrator, capacity")


def balance_root(yp, pis, yEs, es):
    cap = np.sum(pis * (1 + yEs) / np.where(es < 1, 1 - es, 1e-300))
    if 1 + yp >= cap - 1e-12:
        return None
    G = lambda y: np.sum(pis * (1 + yEs) * (1 + mm(y, es))) - (1 + yp)
    hi = 1.0
    while G(hi) < 0:
        hi *= 2
    return brentq(G, -1 + 1e-14, hi, xtol=1e-14)


for yp, yE, e in ((0.2, 0.0, 0.5), (0.0, -0.3, 0.5)):
    r = balance_root(yp, np.array([1.0]), np.array([yE]), np.array([e]))
    print(f"y_p {yp}, y_E {yE}, e {e}: exact {r:.4f} (closed form {mm_inv((1 + yp) / (1 + yE) - 1, e):.4f}); linearised "
          f"{(yp - yE) / e:.4f}; decided a = d = 1, 10, 100: "
          + ", ".join(f"{(d * yp - d * yE) / (1 + d * e):.4f}" for d in (1.0, 10.0, 100.0)))
pis, yEs = np.array([0.6, 0.4]), np.array([-0.5, 0.0])
for e1, y0, yp in ((0.5, 0.0, 0.1), (0.1, 0.0, 0.1), (0.05, 0.0, -0.95)):
    es = np.array([e1, 0.8])
    tgt = balance_root(yp, pis, yEs, es)
    C = lambda y: np.sum(pis * (1 + yEs) * (1 + mm(y, es)))
    z, n_log = np.log1p(y0), None
    for it in range(1, 20001):
        z = z + np.log1p(yp) - np.log(C(np.expm1(z)))
        if abs(np.expm1(z) - tgt) < 1e-12:
            n_log = it
            break
    y, n_add = y0, None
    for it in range(1, 201):
        y = y + (1 + yp) - C(y)
        if not np.isfinite(y) or y <= -1:
            n_add = f"left the domain at round {it}"
            break
        if abs(y - tgt) < 1e-12:
            n_add = f"converged in {it}"
            break
    print(f"two consumers, e = ({e1}, 0.8), y_p {yp}: root {tgt:.6f}; log update rounds {n_log}; additive: {n_add}")
for e1 in (0.05, 0.5):
    es, yy = np.array([e1, 0.8]), -0.99
    Cp = np.sum(pis * (1 + yEs) * mmp(yy, es))
    Cv = np.sum(pis * (1 + yEs) * (1 + mm(yy, es)))
    eps = np.sum(pis * (1 + yEs) * (1 + mm(yy, es)) * es / (1 + (1 - es) * yy)) / Cv
    print(f"at y = -0.99, e = ({e1}, 0.8): additive slope 1 - C' = {1 - Cp:.3f}; log slope 1 - eps_bar = {1 - eps:.3f}")
# the log update's slope approaches 1 as consumers saturate: not a uniform contraction
es = np.array([0.5])
for y in (1.0, 10.0, 100.0, 1000.0):
    eps = es[0] / (1 + (1 - es[0]) * y)
    print(f"  one consumer e 0.5 at y = {y:g}: log-update slope 1 - eps = {1 - eps:.4f}")
for yp in (0.5, 0.9, 0.99, 0.999):      # capacity of one consumer e 0.5 is 2, i.e. y_p < 1
    tgt = balance_root(yp, np.array([1.0]), np.array([0.0]), np.array([0.5]))
    z = 0.0
    for it in range(1, 2_000_001):
        z = z + np.log1p(yp) - np.log1p(mm(np.expm1(z), 0.5))
        if abs(np.expm1(z) - tgt) < 1e-8 * max(1, abs(tgt)):
            break
    print(f"  production {yp} against capacity 1.0 (e 0.5): root {tgt:.1f}; log-update rounds to 1e-8 rel: {it}")
print(f"capacity cases: sole consumer lost -> {balance_root(0.0, np.array([1.0]), np.array([-1.0]), np.array([0.5]))}; "
      f"lost consumer of share 0.8, other e 0.5 -> {balance_root(0.0, np.array([0.8, 0.2]), np.array([-1.0, 0.0]), np.array([0.5, 0.5]))}"
      f", other e 0.9 -> {balance_root(0.0, np.array([0.8, 0.2]), np.array([-1.0, 0.0]), np.array([0.5, 0.9])):.4f}")
print(f"at capacity: (y_E -0.5, e 0.5, y_p 0) -> {balance_root(0.0, np.array([1.0]), np.array([-0.5]), np.array([0.5]))}; "
      f"(y_E -0.3, e 0.3, y_p 0.2) -> {balance_root(0.2, np.array([1.0]), np.array([-0.3]), np.array([0.3]))}; "
      f"decided pool there: {(0 + 0.5) / 1.5:.4f}, {(0.2 + 0.3) / 1.3:.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q10 (M10) two stable states with products; the like-for-like sum")
E5 = 0.5


def prod_round(y, u2=0.0):
    return np.array([(1 + mm(y[1], E5)) * (1 + mm(y[2], E5)) - 1, (1 + u2) * (1 + mm(y[0], E5)) - 1, mm(y[0], E5)])


def sum_unit_clip(y, u2=0.0):        # the decided sum with the SAME rest Jacobian (w = 1), floor as a hard clip
    return np.array([max(-1.0, mm(y[1], E5) + mm(y[2], E5)), max(-1.0, u2 + mm(y[0], E5)), mm(y[0], E5)])


def soft_floor(sv):                   # an asymptotic floor: identity for s >= 0, s/(1 - s) below (C1 at 0)
    return sv if sv >= 0 else sv / (1 - sv)


def sum_unit_soft(y, u2=0.0):
    return np.array([soft_floor(mm(y[1], E5) + mm(y[2], E5)), soft_floor(u2 + mm(y[0], E5)), mm(y[0], E5)])


def sum_half(y, u2=0.0):              # math.md's comparator: shares (0.5, 0.5)
    return np.array([0.5 * mm(y[1], E5) + 0.5 * mm(y[2], E5), max(-1.0, u2 + mm(y[0], E5)), mm(y[0], E5)])


def flow(F, y, u2=0.0, T=400.0, dt=0.02):
    for _ in range(int(T / dt)):
        y = y + dt * (F(y, u2) - y)
        y = np.maximum(y, -1.0)
    return y


def numjac(F, y, h=1e-7):
    return np.array([(F(y + h * np.eye(3)[i]) - F(y - h * np.eye(3)[i])) / (2 * h) for i in range(3)]).T


for name, F in (("product", prod_round), ("sum w=1, clip floor", sum_unit_clip), ("sum w=1, soft floor", sum_unit_soft),
                ("sum shares 0.5 (math.md's)", sum_half)):
    Jrest = numjac(F, np.zeros(3))
    ends = {s0: np.round(flow(F, np.full(3, s0)), 4) for s0 in (-0.5, -0.7, -0.95)}
    # ramp u2 0 -> -0.95 -> 0
    y = np.zeros(3)
    for u2 in list(np.linspace(0, -0.95, 20)) + list(np.linspace(-0.95, 0, 20)):
        y = flow(F, y, u2, T=200.0)
    coll = F(np.full(3, -1.0))
    print(f"{name}: rest-Jacobian eigenvalues {np.round(np.sort(np.linalg.eigvals(Jrest).real), 4)}; collapse is a "
          f"fixed point: {np.allclose(coll, -1.0)}; flow ends from -0.5/-0.7/-0.95: {ends[-0.5]}, {ends[-0.7]}, "
          f"{ends[-0.95]}; after the ramp down and back: {np.round(y, 4)}")
# third (unstable) state of the product network: a = 1 + y1 solves 9 a^2 - 10 a + 1 = 0
print(f"product network: interior non-rest root y1 = {1 / 9 - 1:.4f}; collapse Jacobian (one-sided, inside the domain)"
      f" eigenvalues {np.round(np.linalg.eigvals(np.array([[0, 0, 0], [2, 0, 0], [2, 0, 0.0]])), 3)}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q11 (math 3.3) single cycles of factors: interior root iff prod(1+u)/prod e > 1; collapse stable iff not")
bad, n = 0, 0
for _ in range(400):
    L = rng.integers(2, 5)
    es = rng.uniform(0.05, 1.0, L)
    us = rng.uniform(-0.9, 1.0, L)
    G = np.prod(1 + us) / np.prod(es)
    if abs(np.log(G)) < 1e-3:
        continue

    def comp(z):
        for i in range(L):
            phi_i = z - np.logaddexp(np.log(es[i]), np.log1p(-es[i]) + z) if es[i] < 1 else z
            z = phi_i + np.log1p(us[i])
        return z

    grid = np.linspace(-60, 40, 6001)
    v = np.array([comp(zz) - zz for zz in grid])
    roots = int(np.sum(v[:-1] * v[1:] < 0))
    n += 1
    bad += int((roots == 1) != (G > 1)) + int(roots > 1)
print(f"{n} random cycles (L 2..4): cases contradicting 'one interior root iff G > 1, never two': {bad}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q12 (M11) negative loop through a product node")
for e, d, yE in ((0.5, 1.0, 0.0), (0.9, 1.6, 0.0), (0.9, 1.6, -0.5), (0.9, 1.6, -0.9)):
    gfun = lambda yS: 0.3 - d * ((1 + yE) * (1 + mm(yS, e)) - 1) - yS
    yS = brentq(gfun, -1 + 1e-12, 50)
    L = -d * (1 + yE) * mmp(yS, e)
    st, conv = np.zeros(2), None
    for it in range(1, 2001):
        st = np.array([(1 + yE) * (1 + mm(st[1], e)) - 1, 0.3 - d * st[0]])
        if np.abs(st - np.array([(1 + yE) * (1 + mm(yS, e)) - 1, yS])).max() < 1e-12:
            conv = it
            break
    ev = np.linalg.eigvals(np.array([[-1.0, (1 + yE) * mmp(yS, e)], [-d, -1.0]]))
    # the decided sum of the same maps: y_v = y_E + f(y_S)
    yS_sum = brentq(lambda t: 0.3 - d * (yE + mm(t, e)) - t, -1 + 1e-12, 50)
    print(f"e {e}, d {d}, y_E {yE}: root y_S {yS:.4f}; product loop gain {L:+.3f}; undamped rounds {conv}; J - I "
          f"eigenvalues {np.round(ev, 3)}; sum-of-maps loop gain {-d * mmp(yS_sum, e):+.3f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q13 (new) existence lost by gain modulation: a positive loop that is sub-unit at rest, through an e = 1 factor")
# E: protein induced by the product pool P (SUM, gain g); v: reaction = catalyst factor x activator factor; P = v (sink only)
gg, eA = 0.8, 0.5
for uA in (0.0, 0.2, 0.5, 1.0, 3.0):
    F = mm(uA, eA)
    s_sum = F / (1 - gg)                                   # decided sum of the same maps: v = E + f(A), E = g P, P = v
    thr = gg * (1 + F)
    yv = 0.0
    div = None
    for it in range(1, 3001):                              # product round with the floor as a clip on every node
        E = max(-1.0, gg * yv)
        yv = max(-1.0, (1 + E) * (1 + F) - 1)
        if yv > 1e8:
            div = it
            break
    print(f"activator u_A {uA}: f(u_A) {F:.3f}; decided sum settles at v = {s_sum:.4f}; product loop gain g (1 + f) = "
          f"{thr:.3f}: " + (f"no fixed point in [-1, inf), the round passes 1e8 at round {div}" if div else
                           f"settles at v = {yv:.4f} (closed form F/(1 - g(1+F)) = {F / (1 - thr):.4f})"))

# ------------------------------------------------------------------------------------------------------------------
hdr("Q14 (M12) gradients at a factor of zero (torch)")
try:
    import torch
    a = torch.tensor([0.0, 1.3, 0.4], dtype=torch.float64, requires_grad=True)
    torch.prod(a).backward()
    g1 = a.grad.numpy().copy()
    a2 = torch.tensor([0.0, 0.0, 0.4], dtype=torch.float64, requires_grad=True)
    torch.prod(a2).backward()
    a3 = torch.tensor([0.0, 1.3, 0.4], dtype=torch.float64, requires_grad=True)
    torch.exp(torch.log(a3).sum()).backward()
    print(f"torch {torch.__version__}: prod grad at (0, 1.3, 0.4) {g1}; at (0, 0, 0.4) {a2.grad.numpy()}; "
          f"exp(sum log) grad {a3.grad.numpy()}")
    xE = torch.tensor(-1.0, dtype=torch.float64, requires_grad=True)
    xS = torch.tensor(0.5, dtype=torch.float64, requires_grad=True)
    y = (1 + xE) * (1 + 0.5 * xS / (1 + 0.5 * xS)) - 1
    y.backward()
    print(f"P1 node, enzyme lost, substrate +0.5 (e 0.5): y {y.item():.4f}; dy/dx_E {xE.grad.item():.4f}, dy/dx_S {xS.grad.item():.4f}")
except Exception as exc:
    print("torch not usable:", exc)

# ------------------------------------------------------------------------------------------------------------------
hdr("Q15 (M13) the floor")
X = rng.uniform(-1, 5, (100000, 3))
EE = rng.uniform(0.01, 1, (100000, 3))
p1 = np.prod(1 + mm(X, EE), axis=1) - 1
print(f"P1, 100000 random states: min y {p1.min():.4f}")
mins = []
for _ in range(100000):
    n_ = 3
    a0 = rng.uniform(0.01, 10, n_)
    th = a0 / (1 + a0.sum())
    x = rng.uniform(-1, 5, n_)
    Wv = -th.copy()
    Wv[0] = 1 - th[0]
    mins.append((Wv * x).sum() / (1 + (th * x).sum()))
print(f"R1 with occupancy-consistent (W, s), 100000 states: min y {min(mins):.4f}")
print(f"factor with w > 1: (1 + 1.5 f(-1)) = {1 + 1.5 * mm(-1.0, 0.5):+.2f}; two such factors at -1: product "
      f"{(1 + 1.5 * mm(-1.0, 0.5)) ** 2 - 1:+.3f} (one alone at -1 with the other at rest: {(1 + 1.5 * mm(-1.0, 0.5)) - 1:+.3f})")
print(f"inhibitor w f_e with w = -theta/(1-theta), e = 1 - theta, theta 0.5, x = 50: 1 + w f = {1 - mm(50.0, 0.5):.4f}; "
      f"1/(1 + theta x) = {1 / 26:.4f}")
print(f"reversible net flux, forward 2, reverse 1, substrate -50%, product +100% (mass action): "
      f"{(2 * 0.5 - 1 * 2.0) / (2 - 1) - 1:+.2f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q16 (M14, Z10) ceilings and headroom")
for H in (0.5, 2.0, 9.0):
    e = H / (1 + H)
    print(f"H {H}: e {e:.4f}; ceiling e/(1-e) {e / (1 - e):.4f}")
print(f"P1 ceiling e = (0.5, 0.75): {1 / (0.5 * 0.25) - 1:.2f}; sum of maps {0.5 / 0.5 + 0.75 / 0.25:.2f}; R1 agonist "
      f"ceiling at theta 0.2: {1 / 0.2 - 1:.2f}")
print(f"same node ceiling with admissible e: (0.6, 0.6875) -> {1 / (0.4 * 0.3125) - 1:.2f}; Z10's (0.875, 0.0) uses "
      f"e = 0, whose map f_0(x) = {mm(3.0, 0.0):.1f} for every x (a dead edge), outside 9.81's e in (0, 1]")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q17 (M15) integrators: S15 and where saturation sits")


def settle3(R, u, T=4000.0, dt=0.01):
    h = np.zeros(3)
    for _ in range(int(T / dt)):
        h = h + dt * (R(h, u) - h)
    return h


for gl in (1.0, 0.98):
    xs = [settle3(lambda h, u: np.array([u - h[1], gl * h[2] + h[0], h[1]]), u)[0] for u in (0.3, -0.5)]
    print(f"additive S15, gain {gl}: x at u = 0.3, -0.5: {np.round(xs, 5)}; closed form (1-g)u/(2-g): "
          f"{np.round([(1 - gl) * 0.3 / (2 - gl), (1 - gl) * -0.5 / (2 - gl)], 5)}")
e = 0.9
cases = {"MM on node z's whole sum and on w (math.md's M15)": lambda h, u: np.array([u - h[1], mm(h[2] + h[0], e), mm(h[1], e)]),
         "MM on the path edges w->z and z->w only": lambda h, u: np.array([u - h[1], mm(h[2], e) + h[0], mm(h[1], e)]),
         "MM on the sensor edge x->z only": lambda h, u: np.array([u - h[1], h[2] + mm(h[0], e), h[1]])}
for lab, R in cases.items():
    print(f"{lab}, u = 0.3: x = {settle3(R, 0.3)[0]:.5f}")
for u in (-0.5, 0.3, 2.0, -0.99):
    zz = 0.0
    for _ in range(200):
        zx = np.log1p(u) - zz
        zz = zz + zx
    print(f"multiplicative integrator u = {u}: y_x = {np.expm1(zx):.1e}, y_z = {np.expm1(zz):.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q18 (M16) identification of the blend lambda; sensitivity to the head")


def se_lambda(m1, m2, kind, b0=-1.0, b1=3.0, sig=0.05):
    dy = m1 * m2
    y = m1 + m2 + dy
    if kind == "cont":
        I = np.sum(dy ** 2) / sig ** 2
    else:
        p = 1 / (1 + np.exp(-(b0 + b1 * y)))
        if kind == "known":
            I = np.sum(p * (1 - p) * b1 ** 2 * dy ** 2)
        else:
            Gm = np.stack([np.ones_like(y), y, b1 * dy], 1)
            Fm = (Gm * (p * (1 - p))[:, None]).T @ Gm
            I = Fm[2, 2] - Fm[2, :2] @ np.linalg.solve(Fm[:2, :2], Fm[:2, 2])
    return np.inf if I <= 0 else 1 / np.sqrt(I)


N = 500
for lab, lo, hi in (("small", -0.1, 0.1), ("moderate", -0.5, 0.5), ("large", -1.0, 2.0)):
    reps = []
    for _ in range(50):
        m1, m2 = rng.uniform(lo, hi, N), rng.uniform(lo, hi, N)
        reps.append([se_lambda(m1, m2, "cont"), se_lambda(m1, m2, "known"), se_lambda(m1, m2, "learned"),
                     se_lambda(m1, m2, "known", b1=1.0), se_lambda(m1, m2, "known", b1=10.0)])
    r = np.median(np.array(reps), axis=0)
    print(f"{lab}: N {N}, median over 50 draws: continuous {r[0]:.3g}; binary head known (b1 3) {r[1]:.3g}; learned "
          f"{r[2]:.3g}; head known b1 1: {r[3]:.3g}; b1 10: {r[4]:.3g}")
m1 = rng.uniform(-1, 2, N)
print(f"one input moving: continuous SE {se_lambda(m1, np.zeros(N), 'cont')}")
for lab, lo, hi in (("moderate", -0.5, 0.5), ("small", -0.1, 0.1)):
    fl = []
    for _ in range(20):
        m1, m2 = rng.uniform(lo, hi, N), rng.uniform(lo, hi, N)
        ys, yq = m1 + m2, (1 + m1) * (1 + m2) - 1
        i, j = np.triu_indices(N, 1)
        fl.append(np.mean(np.sign(ys[i] - ys[j]) != np.sign(yq[i] - yq[j])))
    print(f"{lab}: share of pairs reordered between lambda 0 and 1: median {np.median(fl):.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q19 (M17) exponents and where a shared gain sits")
print(f"(1 + x)^2 at x = 2: {(1 + 2.0) ** 2 - 1:.1f}; slope at rest 2")
for gn in (1.5, 0.5):
    print(f"gain {gn}: exponent form at complete loss {0.0 ** gn - 1:+.2f}; multiplier form 1 + g f(-1) - 1 = "
          f"{gn * mm(-1.0, 0.5):+.2f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q20 (M18) generalised mean; conserved pair")
pi = np.array([0.5, 0.3, 0.2])
md = np.array([0.4, -0.3, 0.2])
for p in (0.5, 2.0, 3.0):
    for t in (0.1, 0.05, 0.025):
        m = t * md
        Mp = (pi * (1 + m) ** p).sum() ** (1 / p) - 1
        M1 = (pi * m).sum()
        var = (pi * (m - M1) ** 2).sum()
        rem = Mp - M1 - (p - 1) / 2 * var
        if t == 0.1:
            r0 = rem
        print(f"  p {p}, t {t}: (M_p - M_1)/var {(Mp - M1) / var:.4f} (target (p-1)/2 = {(p - 1) / 2}); remainder ratio "
              f"to t = 0.1: {rem / r0:.4f} (t^3 scaling gives {(t / 0.1) ** 3:.4f})")
print(f"geometric mean, shares (0.5, 0.3, 0.2): {np.prod((1 + md) ** pi) - 1:.4f}; product {np.prod(1 + md) - 1:.4f}; "
      f"equal shares {np.prod((1 + md) ** (1 / 3)) - 1:.4f}")
worst = 0.0
for _ in range(2000):
    kf0, kr0 = rng.uniform(0.05, 5, 2)
    yf, yr = rng.uniform(-0.99, 3, 2)
    A0 = kr0 / (kf0 + kr0)
    A = kr0 * (1 + yr) / (kf0 * (1 + yf) + kr0 * (1 + yr))
    a, b = A0, 1 - A0
    worst = max(worst, abs(A / A0 - (1 + yr) / (1 + a * yr + b * yf)))
print(f"conserved pair: max error of 1 + y_A = (1+y_r)/(1 + a y_r + b y_f), a = A0/T: {worst:.1e}; a 0.2, forward "
      f"lost: {(1 + 0) / (1 + 0.2 * 0 + 0.8 * -1) - 1:.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q21 (M19) inhibitory factor log-slope, and the contraction certificate")
for th in (0.5, 0.9):
    print(f"theta {th}: |log-slope| theta(1+x)/(1+theta x) at x = -1, 0, 1, 10, 200: "
          f"{[round(th * (1 + x) / (1 + th * x), 4) for x in (-1.0, 0.0, 1.0, 10.0, 200.0)]}")
print("so '|psi'| <= 0.5 everywhere' (the bound math_checks.py M19 uses for theta 0.5) is false; the global bound is 1")
B_glob = np.array([[0, 1.0, 0], [0, 0, 1.0], [1.0, 0, 0]])
print(f"global bounds (1, 1, 1): rho(B) = {max(abs(np.linalg.eigvals(B_glob))):.4f} (no certificate)")
# region-restricted certificate for math.md's ring: y1 = (1+u1)(1+f(y2)) - 1; y2 = (1+u2)/(1+0.5 y3) - 1;
# y3 = (1+u3)/(1+0.5 y1) - 1, u = (-0.3, 0.4, 0) (math_checks.py M19's values)
u1, u2, u3 = -0.3, 0.4, 0.0
lo, hi = np.full(3, -1.0), np.full(3, 1e6)
for _ in range(200):                                     # shrink an invariant box by interval iteration
    n_lo = np.array([(1 + u1) * (1 + mm(lo[1], 0.5)) - 1, (1 + u2) / (1 + 0.5 * hi[2]) - 1, (1 + u3) / (1 + 0.5 * hi[0]) - 1])
    n_hi = np.array([(1 + u1) * (1 + mm(hi[1], 0.5)) - 1, (1 + u2) / (1 + 0.5 * lo[2]) - 1, (1 + u3) / (1 + 0.5 * lo[0]) - 1])
    lo, hi = np.maximum(lo, n_lo), np.minimum(hi, n_hi)
b12 = max(0.5 / (1 + 0.5 * lo[1]), 0.5 / (1 + 0.5 * hi[1]))
b23 = max(0.5 * (1 + y) / (1 + 0.5 * y) for y in (lo[2], hi[2]))
b31 = max(0.5 * (1 + y) / (1 + 0.5 * y) for y in (lo[0], hi[0]))
Bloc = np.array([[0, b12, 0], [0, 0, b23], [b31, 0, 0]])
print(f"invariant box after 1 round from [-1, inf): lo {np.round(lo, 4)}, hi {np.round(hi, 4)} (box shrinks to the point)")
# a box reached after one round from the whole domain (not shrunk further), for a fair certificate:
lo1 = np.array([(1 + u1) * (1 + mm(-1.0, 0.5)) - 1, (1 + u2) / (1 + 0.5 * 1e9) - 1, (1 + u3) / (1 + 0.5 * 1e9) - 1])
hi1 = np.array([(1 + u1) * (1 / 0.5) - 1, (1 + u2) / 0.5 - 1, (1 + u3) / 0.5 - 1])
print(f"box after one round from the whole domain: lo {np.round(lo1, 3)}, hi {np.round(hi1, 3)}")
# after two rounds
lo2 = np.array([(1 + u1) * (1 + mm(lo1[1], 0.5)) - 1, (1 + u2) / (1 + 0.5 * hi1[2]) - 1, (1 + u3) / (1 + 0.5 * hi1[0]) - 1])
hi2 = np.array([(1 + u1) * (1 + mm(hi1[1], 0.5)) - 1, (1 + u2) / (1 + 0.5 * lo1[2]) - 1, (1 + u3) / (1 + 0.5 * lo1[0]) - 1])
b12 = 0.5 / (1 + 0.5 * lo2[1])
b23 = 0.5 * (1 + hi2[2]) / (1 + 0.5 * hi2[2])
b31 = 0.5 * (1 + hi2[0]) / (1 + 0.5 * hi2[0])
B2 = np.array([[0, b12, 0], [0, 0, b23], [b31, 0, 0]])
print(f"box after two rounds: lo {np.round(lo2, 3)}, hi {np.round(hi2, 3)}; bounds on it ({b12:.3f}, {b23:.3f}, "
      f"{b31:.3f}); rho(B) = {max(abs(np.linalg.eigvals(B2))):.4f}")
ends = []
for _ in range(30):
    z = rng.uniform(-10, 5, 3)
    for _ in range(600):
        y = np.expm1(z)
        z = np.log1p(np.array([(1 + u1) * (1 + mm(y[1], 0.5)) - 1, (1 + u2) / (1 + 0.5 * y[2]) - 1, (1 + u3) / (1 + 0.5 * y[0]) - 1]))
    ends.append(np.expm1(z))
ends = np.array(ends)
print(f"30 starts in z in [-10, 5]^3: spread {np.ptp(ends, axis=0).max():.1e}; fixed point {np.round(ends[0], 4)}")
# a 2-factor product node's log-row sum near complete loss: up to 2, not 1
x = -0.999
print(f"product of two MM factors (e 0.1) at x = ({x}, {x}): log-row sum {2 * 0.1 / (1 + 0.9 * x):.4f}")
# sum node with shares summing to 1 and no input: log-row sum <= 1; with an additive loss input it is unbounded
worst = 0.0
for _ in range(20000):
    k = rng.integers(1, 5)
    w = rng.dirichlet(np.ones(k))
    ek = rng.uniform(0.05, 1, k)
    x = rng.uniform(-0.999, 5, k)
    fk = mm(x, ek)
    yv = (w * fk).sum()
    rows = w * (1 + x) * mmp(x, ek) / (1 + yv)
    worst = max(worst, rows.sum())
print(f"shares summing to 1, no input: largest log-row sum over 20000 states {worst:.4f}")
yv_u = lambda u_, x_: u_ + mm(x_, 0.5)
u_, x_ = -0.6, -0.5
print(f"with an additive input u = -0.6 and one edge (e 0.5) at x = -0.5: log-row sum "
      f"{(1 + x_) * mmp(x_, 0.5) / (1 + yv_u(u_, x_)):.3f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q22 (Z2) R2 with pool routes: exact only with the exact Nernst change as the pool message")
kT = 26.7    # RT/F in mV near 37 C, a test value
g = np.array([1.0, 0.3, 0.1])
E = np.array([-90.0, 50.0, -70.0])
V0 = (g * E).sum() / g.sum()
sh = g / g.sum()
W = sh * (E - V0)
for xin in (-0.1, -0.5, 0.5, 1.0):        # intracellular concentration of ion 0 (a cation; E = kT ln(out/in))
    dE_exact = -kT * np.log1p(xin)
    dE_lin = -kT * xin
    x = np.array([-0.5, 0.0, 0.0])         # channel 0 half blocked at the same time
    Ek = E.copy()
    Ek[0] += dE_exact
    exact = (g * (1 + x) * Ek).sum() / (g * (1 + x)).sum() - V0
    r2 = lambda dE: ((W * x).sum() + sh[0] * dE + sh[0] * x[0] * dE) / (1 + (sh * x).sum())
    print(f"ion-0 inside {xin:+.1f}, channel 0 half blocked: exact {exact:+.3f} mV; R2 + cross term with the exact "
          f"Nernst message {r2(dE_exact):+.3f}; with the linearised message {r2(dE_lin):+.3f}; with an MM message "
          f"(e 0.5) {r2(-kT * mm(xin, 0.5)):+.3f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q23 (Z1) sequesters as a SITE: free fraction under carrier changes, total held")
worst = 0.0
for _ in range(2000):
    n_ = rng.integers(1, 4)
    b = rng.uniform(0.05, 20, n_)
    fu = 1 / (1 + b.sum())
    sc = (1 - fu) * b / b.sum()
    x = rng.uniform(-1, 3, n_)
    worst = max(worst, abs((1 + b.sum()) / (1 + (b * (1 + x)).sum()) - 1 - (1 / (1 + (sc * x).sum()) - 1)))
print(f"max error {worst:.1e}; fu 0.1, carrier halved: exact {(10) / (1 + 9 * 0.5) - 1:+.4f}; linear edge {0.9 * 0.5:+.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q24 (Z3) reversible reaction: signed routes against the one-site reversible law (shared denominator)")
rho, eS, eP = 0.5, 0.5, 0.5
print(f"routes, independent saturation, rho 0.5, S -50%, P +100%: "
      f"{((1 + mm(-0.5, eS)) - rho * (1 + mm(1.0, eP))) / (1 - rho) - 1:+.4f}")
# one-site reversible Michaelis-Menten: v = (S' - rho P')/(1 + sig S' + pi P'), S' = 1 + xS etc. (rates normalised)
worst_same, ePs = 0.0, []
for _ in range(2000):
    sig, pii = rng.uniform(0.05, 5, 2)
    rho = rng.uniform(0.05, 0.9)
    xS, xP = rng.uniform(-0.9, 2, 2)
    thS, thP = sig / (1 + sig + pii), pii / (1 + sig + pii)
    v = lambda S_, P_: (S_ - rho * P_) / (1 + sig * S_ + pii * P_)
    exact = v(1 + xS, 1 + xP) / v(1.0, 1.0) - 1
    WS, WP = 1 / (1 - rho) - thS, -rho / (1 - rho) - thP          # slopes at rest of the one-site law
    site = (WS * xS + WP * xP) / (1 + thS * xS + thP * xP)        # the SITE group with general W and s = theta
    worst_same = max(worst_same, abs(exact - site))
    # signed ROUTES fix pi_f = 1/(1-rho), pi_r = -rho/(1-rho); matching the slopes at rest needs
    ePs.append(WP / (-rho / (1 - rho)))                           # e_P = 1 + thP (1 - rho)/rho
print(f"one-site reversible law = SITE form with W = (1/(1-rho) - thS, -rho/(1-rho) - thP), s = (thS, thP): max error "
      f"{worst_same:.1e}; e_P that signed ROUTES would need to match its product slope: min {min(ePs):.3f} (> 1 in "
      f"every case: no admissible Michaelis-Menten edge)")
sig, pii, rho = 1.0, 1.0, 0.5
v = lambda S_, P_: (S_ - rho * P_) / (1 + sig * S_ + pii * P_)
print(f"example sigma = pi = 1, rho 0.5, S -50%, P +100%: one-site law {v(0.5, 2.0) / v(1.0, 1.0) - 1:+.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q25 (Z4) pool with a first-order sink: the decided sum is exact; lambda = 0 joint round")
for lam, e, yp, yE in ((0.3, 0.5, 0.2, 0.0), (0.1, 0.2, -0.5, 0.4)):
    bal = lambda yM: (1 - lam) * (1 + yE) * (1 + mm(yM, e)) + lam * (1 + yM) - (1 + yp)
    r = brentq(bal, -1 + 1e-12, 1e6)
    yc = (1 + yE) * (1 + mm(r, e)) - 1
    resid = abs((yp - (1 - lam) * yc) / lam - r)
    loop = -(1 - lam) / lam * (1 + yE) * mmp(r, e)
    # other roots of the sum form outside the domain
    h = lambda yM: (yp - (1 - lam) * ((1 + yE) * (1 + mm(yM, e)) - 1)) / lam - yM
    pole = -1 / (1 - e)
    grid = np.linspace(-40, -1.0001, 200001)
    vals = np.array([h(t) for t in grid])
    spur = [brentq(h, grid[i], grid[i + 1]) for i in range(len(grid) - 1)
            if vals[i] * vals[i + 1] < 0 and abs(vals[i]) < 1e3 and abs(vals[i + 1]) < 1e3]
    print(f"lambda {lam}, e {e}, y_p {yp}, y_E {yE}: root {r:.6f}; sum-form residual {resid:.1e}; loop slope {loop:.2f};"
          f" sum-form roots below -1: {np.round(spur, 3)} (pole of f at {pole:.2f})")
for e, yp in ((0.5, 0.2), (0.3, -0.5)):
    r = mm_inv((1 + yp) - 1, e)
    eps = e / (1 + (1 - e) * r)
    Jr = np.array([[1.0, -1 / (1 + yp)], [(1 + yp) * eps, 0.0]])
    print(f"lambda 0, e {e}, y_p {yp}: round eigenvalue moduli {np.round(np.abs(np.linalg.eigvals(Jr)), 4)}; "
          f"sqrt(eps) {np.sqrt(eps):.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q26 (new) the log form of a pool changes the registered continuous-time stability test (row scaling)")
# Derived: at a root, the log form's row of (J - I), written in y, equals the sum form's row times
# delta = lam (1 + y_M) / (1 + y_p), the sink's share of the outflow. Check the identity numerically, then search for
# a network that is stable with the sum form and unstable with the log form (or the reverse).
lam, e, yp, yE = 0.3, 0.5, 0.2, 0.0
r = brentq(lambda yM: (1 - lam) * (1 + yE) * (1 + mm(yM, e)) + lam * (1 + yM) - (1 + yp), -1 + 1e-12, 1e6)
yc = (1 + yE) * (1 + mm(r, e)) - 1
h = 1e-7
Fsum = lambda yM, yv, ypp: (ypp - (1 - lam) * yv) / lam - yM
Flog = lambda yM, yv, ypp: (1 + yM) * (np.log1p(ypp) - np.log((1 - lam) * (1 + yv) + lam * (1 + yM)))
rs = np.array([(Fsum(r + h, yc, yp) - Fsum(r - h, yc, yp)), (Fsum(r, yc + h, yp) - Fsum(r, yc - h, yp)),
               (Fsum(r, yc, yp + h) - Fsum(r, yc, yp - h))]) / (2 * h)
rl = np.array([(Flog(r + h, yc, yp) - Flog(r - h, yc, yp)), (Flog(r, yc + h, yp) - Flog(r, yc - h, yp)),
               (Flog(r, yc, yp + h) - Flog(r, yc, yp - h))]) / (2 * h)
print(f"row of J - I (d/dy_M, d/dy_v, d/dy_p): sum form {np.round(rs, 5)}; log form {np.round(rl, 5)}; ratio "
      f"{np.round(rl / rs, 5)}; predicted delta {lam * (1 + r) / (1 + yp):.5f}")
found = None
for trial in range(200000):
    n_ = 4
    Gm = rng.normal(0, 1.5, (n_, n_)) * (rng.random((n_, n_)) < 0.6)
    np.fill_diagonal(Gm, 0.0)
    A = Gm - np.eye(n_)
    if max(np.linalg.eigvals(A).real) >= -0.02:
        continue
    for delta in (0.5, 0.3, 0.1, 0.05):
        D = np.eye(n_)
        D[0, 0] = delta
        if max(np.linalg.eigvals(D @ A).real) > 0.02:
            found = (A, delta)
            break
    if found:
        break
if found:
    A, delta = found
    D = np.eye(4)
    D[0, 0] = delta
    print(f"found after {trial + 1} draws: J - I (sum form) max Re eig {max(np.linalg.eigvals(A).real):+.3f} (stable); "
          f"node 0's row scaled by delta {delta} (log form) max Re eig {max(np.linalg.eigvals(D @ A).real):+.3f} (unstable)")
    print("J - I =\n" + np.array2string(np.round(A, 3)))
else:
    print("no example found")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q27 (Z7, Z12) ALL-OF: minimum and product; soft minimum")
for ms in ((-0.5, -0.5), (-1.0, 0.0), (0.5, -0.2)):
    m = np.array(ms)
    print(f"members {ms}: min {np.min(1 + m) - 1:+.3f}; product {np.prod(1 + m) - 1:+.3f}; equal-share sum {m.mean():+.3f};"
          f" unit-weight sum {m.sum():+.3f}")
m = np.array([-0.3, -0.31, 0.2])
tau = 0.05
wts = np.exp(-(1 + m) / tau) / np.exp(-(1 + m) / tau).sum()
print(f"soft minimum tau 0.05: gradient {np.round(wts, 2)}; largest shortfall below the minimum tau log 3 = {tau * np.log(3):.4f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q28 (Z2c) the build's per-pore shares and Millman's passive potential (read from membrane_potential.py)")
sys.path.insert(0, WORKTREE)
try:
    from mechanistic_pathway_learning.graph import membrane_potential as mp
    ions = ["Na+", "K+", "Cl-"]
    Gt = mp.total_resting_conductance_microsiemens_per_square_centimetre()
    gs = {i: mp.single_ion_pore_conductance_microsiemens_per_square_centimetre(i) for i in ions}
    Es = {i: mp.nernst_potential_millivolts(i) for i in ions}
    Vm = sum(gs[i] * Es[i] for i in ions) / Gt
    print(f"g_total {Gt}; per-pore s: " + ", ".join(f"{i} {gs[i] / Gt:.3f}" for i in ions)
          + f"; two K+ pores blocked: denominator {1 - 2 * gs['K+'] / Gt:+.3f}; passive Millman potential of the three "
          f"leaks {Vm:.2f} mV against V_rest {mp.resting_potential_millivolts()} mV")
except Exception as exc:
    print("could not read membrane_potential.py:", exc)

# ------------------------------------------------------------------------------------------------------------------
hdr("Q29 (Z5, Z6, Z9, Z11) small rows")
print(f"case 9, Gs -1 with beta gamma +0.8: product {(1 - 1) * 1.8 - 1:+.3f}; sum {-1 + 0.8:+.3f}")
print(f"blocker occupancy 0.9 vs agonist at 0.5: SITE {1 / (1 + 0.5 * 9) - 1:+.3f}; factor {-0.9:+.3f}")
print(f"expression -0.5, ligand -1 (e 0.5): product {(0.5) * (1 + mm(-1.0, 0.5)) - 1:+.3f}; sum {-0.5 + mm(-1.0, 0.5):+.3f}")
print(f"seed -0.5 with transcription +0.3: factor {(0.5) * 1.3 - 1:+.3f}; additive {-0.2:+.3f}")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q30 (Z8) typed toy, gene knocked out: rule against the decided sum (design_checks.py's stated toy, re-coded)")
eS_, lamS = 0.5, 0.3


def toy(rule, u):
    st = np.zeros(5)
    for _ in range(20000):
        G_, P_, R_, S_, Q_ = st
        if rule:
            new = np.array([(1 + u) - 1, (1 + G_) * 1.0 - 1, (1 + P_) * (1 + mm(S_, eS_)) - 1,
                            (0.0 - (1 - lamS) * R_) / lamS, R_])
        else:
            new = np.array([u, G_, P_ + mm(S_, eS_), (0.0 - (1 - lamS) * R_) / lamS, R_])
        st = 0.7 * st + 0.3 * new
    return st


print(f"rule (G, P, R, S, Q) {np.round(toy(True, -1.0), 4)}; decided sum {np.round(toy(False, -1.0), 4)}")

print("\nall checks ran")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q31 (new) at FACTOR, SITE and R2 edges the saturation constant is a function of the edge's weight W")
# FACTOR (route share 1, w = 1): W = e. SITE: agonist W_A = 1 - theta_A = e_A; competitor W_j = -theta_j, s_j = -W_j.
# R2: s_k = W_k / (E_k - V0). Rebuild each exact law from W alone (plus the operator and per-ion constants).
worst = 0.0
for _ in range(2000):
    K, S0 = rng.uniform(0.05, 20, 2)
    x = rng.uniform(-1, 4)
    Wf = K / (K + S0)                                   # the physiological weight (elasticity x share 1)
    exact = ((S0 * (1 + x)) / (K + S0 * (1 + x))) / (S0 / (K + S0)) - 1
    worst = max(worst, abs(exact - mm(x, Wf)))
print(f"FACTOR with e := W: max error against the single-substrate law {worst:.1e}")
worst = 0.0
for _ in range(2000):
    a0 = rng.uniform(0.01, 10, 3)
    th = a0 / (1 + a0.sum())
    Wv = np.array([1 - th[0], -th[1], -th[2]])         # held weights only
    sv = np.array([1 - Wv[0], -Wv[1], -Wv[2]])          # s recovered from W
    x = rng.uniform(-1, 4, 3)
    exact = (a0[0] * (1 + x[0]) / (1 + (a0 * (1 + x)).sum())) / th[0] - 1
    worst = max(worst, abs(exact - (Wv * x).sum() / (1 + (sv * x).sum())))
print(f"SITE with s recovered from W: max error {worst:.1e}")
g = np.array([1.0, 0.3, 0.1])
E = np.array([-90.0, 50.0, -70.0])
V0 = (g * E).sum() / g.sum()
Wk = g / g.sum() * (E - V0)
sk = Wk / (E - V0)
x = np.array([-1.0, -0.5, 0.0])
print(f"R2 with s = W/(E - V0): {(Wk * x).sum() / (1 + (sk * x).sum()):.2f} mV (exact 60.57)")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q32 (new) uniform damping leaves the verdict unchanged; a per-node rate does not")
A = np.array([[-1.0, -1.0, 2.0, 0.0], [0.398, -1.0, 0.0, 0.881], [0.0, 0.016, -1.0, -1.556], [1.823, -0.857, -1.615, -1.0]])
for d in (1.0, 0.5, 0.1):
    print(f"uniform damping d {d}: max Re eig of d (J - I) {max(np.linalg.eigvals(d * A).real):+.4f}")
for dl in (1.0, 0.5, 0.2):
    D = np.diag([dl, 1, 1, 1])
    print(f"node 0's rate {dl}: max Re eig {max(np.linalg.eigvals(D @ A).real):+.4f}")
print("\nQ31-Q32 ran")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q33 (Z4, design 4.4 and 5.3) balance node: continuous-time eigenvalues; a map on the production edge alone")
for e, yp, yE in ((0.5, 0.2, 0.0), (0.3, -0.5, 0.0), (0.8, 0.0, -0.5)):
    r = mm_inv((1 + yp) / (1 + yE) - 1, e)
    eps = e / (1 + (1 - e) * r)
    J = np.array([[0.0, -1 / (1 + yp)], [(1 + yp) * eps, -1.0]])    # d/dt (z_M, y_c), the consumer read from its node
    print(f"e {e}, y_p {yp}, y_E {yE}: root {r:.4f}; eps {eps:.4f}; eigenvalues {np.round(np.linalg.eigvals(J), 3)}")
print(f"map (e 0.5) on the production edge alone: consumer flux settles at f(0.6) = {mm(0.6, 0.5):.4f} against +0.6")

# ------------------------------------------------------------------------------------------------------------------
hdr("Q34 (M9 remainder) log-update rates at the root and the start at -0.9")
pis, yEs = np.array([0.6, 0.4]), np.array([-0.5, 0.0])
for e1, y0, yp in ((0.5, 0.0, 0.1), (0.1, 0.0, 0.1), (0.1, -0.9, 0.1)):
    es = np.array([e1, 0.8])
    tgt = balance_root(yp, pis, yEs, es)
    C = lambda y: np.sum(pis * (1 + yEs) * (1 + mm(y, es)))
    eps = np.sum(pis * (1 + yEs) * (1 + mm(tgt, es)) * es / (1 + (1 - es) * tgt)) / C(tgt)
    z = np.log1p(y0)
    for it in range(1, 20001):
        z = z + np.log1p(yp) - np.log(C(np.expm1(z)))
        if abs(np.expm1(z) - tgt) < 1e-12:
            break
    print(f"e = ({e1}, 0.8), start {y0}: rounds {it}; rate at the root 1 - eps_bar = {1 - eps:.4f}")
