"""Independent numerical checks for refute.md (Opus 5.5, 8 December 2026). Test values only, nothing physiological.
Written fresh: it does not import the sibling scripts. Run: python3 -I refute_checks.py > refute_checks_output.txt
Labels R1.. match refute.md.
"""
import numpy as np
from scipy.optimize import brentq, fsolve, minimize_scalar, least_squares
from scipy.integrate import solve_ivp, quad
from scipy.stats import norm

np.set_printoptions(precision=4, suppress=True)
tanh = np.tanh


def S(x, H=1.0, n=2.0):  # the pilot's stand-in; H=1, n=2 is tanh
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0


def dS(x, H=1.0, n=2.0):
    e = np.exp(-n * x)
    return (1.0 + H) * H * n * e / (1.0 + H * e) ** 2


def mm(x, e):  # Michaelis-Menten edge in fractional units (OD:201)
    return e * x / (1.0 + (1.0 - e) * x)


def hdr(t):
    print("\n" + "=" * 8 + " " + t)


# ------------------------------------------------------------------ R1 D1
hdr("R1 D1 ridge test; composite node-of-edge maps")
rng = np.random.default_rng(7)
pts = rng.uniform(-0.8, 1.5, size=(5, 2))
print("product (1+x)(1+y)-1: F_x/F_y = (1+y)/(1+x) at 5 points:", np.round((1 + pts[:, 1]) / (1 + pts[:, 0]), 3))
print("stand-in check S(.,1,2) == tanh:", np.allclose(S(np.linspace(-3, 3, 7)), tanh(np.linspace(-3, 3, 7))))
for yE in [0, 0.5, 1.0]:
    print(f"ceiling of E*g(S) with H=1 at y_E={yE}: {(1 + yE) * 2 - 1:.2f}")
# composite: N(f1(x)+f2(y)) with N = exp(s)-1, f = ln(1+x): equals the product exactly
x, y = pts[:, 0], pts[:, 1]
comp = np.exp(np.log1p(x) + np.log1p(y)) - 1
print("exp-node of log-edges equals product, max err:", np.abs(comp - ((1 + x) * (1 + y) - 1)).max())
# for a Hill/stand-in node N (H=3,n=1) the needed inner function N^-1((1+x)(1+y)-1) is not additively separable: mixed partial
H, n = 3.0, 1.0
Ninv = lambda z: -np.log(((1 + H) / (z + 1) - 1) / H) / n  # inverse of S(.,H,n), valid for -1 < z < H
G = lambda x, y: Ninv((1 + x) * (1 + y) - 1)
h = 1e-4
for (a, b) in [(-0.3, -0.2), (0.2, 0.1), (-0.5, 0.4)]:
    mix = (G(a + h, b + h) - G(a + h, b - h) - G(a - h, b + h) + G(a - h, b - h)) / (4 * h * h)
    print(f"stand-in node H=3,n=1: d2/dxdy of N^-1(product) at ({a},{b}) = {mix:+.4f} (0 needed for N(f1+f2))")

# ------------------------------------------------------------------ R2 D2
hdr("R2 D2 complete loss in a reaction-substrate loop")
for e, d in [(0.9, 0.9), (0.3, 0.3), (0.9, 0.3)]:
    print(f"e={e}, d={d}: linear y_v={-1 / (1 + e * d):.4f}, y_S={d / (1 + e * d):.4f}; exact -1, {d}")
e = d = 0.9
yv = fsolve(lambda v: v - tanh(-1 + e * (-d * v)), -0.5)[0]
print(f"tanh on the reaction only: y_v={yv:.4f}, y_S={-d * yv:.4f}")
sol = fsolve(lambda z: [z[0] - tanh(-1 + e * z[1]), z[1] - tanh(-d * z[0])], [-0.5, 0.4])
print(f"tanh on both nodes: y_v={sol[0]:.4f}, y_S={sol[1]:.4f}")
print(f"tanh(-1)={tanh(-1):.4f}, tanh(-3)={tanh(-3):.4f}; MM f(-1) for e=0.3,0.75: {mm(-1, 0.3):.4f}, {mm(-1, 0.75):.4f}")

# ------------------------------------------------------------------ R3 D3 / C17
hdr("R3 D3/C17 parallel conductance: node map vs edge MM map")
g = np.array([1.0, 0.3, 0.1]); E = np.array([-90.0, 50.0, -70.0]); gt = g.sum(); V0 = g @ E / gt


def exact(fvec):
    gg = g * (1 - np.asarray(fvec)); return gg @ E / gg.sum() - V0


def linear(fvec):
    return -(np.asarray(fvec) * g * (E - V0) / gt).sum()


print("V0", round(V0, 4), "factors g_tot/(g_tot-g_k):", np.round(gt / (gt - g), 4))
for k in range(3):
    f = np.zeros(3); f[k] = 1
    print(f"full block ch{k}: exact {exact(f):.4f}, linear {linear(f):.4f}")
t = linear([0, 0, 1.0]); f0 = brentq(lambda q: linear([q, 0, 0]) - t, 1e-9, 1)
print(f"same linear {t:.4f}: ch2 full exact {exact([0, 0, 1]):.4f}; ch0 at {f0:.4f} exact {exact([f0, 0, 0]):.4f}")
# edge MM with e_k = 1 - g_k/g_tot and weight w_k = g_k (E_k - V0)/(g_tot - g_k): exact for any single-channel change
for k in range(3):
    s = g[k] / gt; w = g[k] * (E[k] - V0) / (gt - g[k]); errs = []
    for f in [0.1, 0.5, 0.9, 1.0, -0.5, -2.0]:  # f < 0 opens the channel
        fv = np.zeros(3); fv[k] = f
        errs.append(abs(w * mm(-f, 1 - s) - exact(fv)))
    print(f"ch{k}: edge MM e={1 - s:.4f}, slope at rest w*e={w * (1 - s):.4f} vs 9.112 linear weight {g[k] * (E[k] - V0) / gt:.4f}; max err over blocks/openings {max(errs):.2e}")
fv = np.array([1.0, 0.5, 0.0])
edge_sum = sum(g[k] * (E[k] - V0) / (gt - g[k]) * mm(-fv[k], 1 - g[k] / gt) for k in range(3))
print(f"two channels at once (ch0 full, ch1 half): exact {exact(fv):.4f}, sum of exact edge maps {edge_sum:.4f}, linear {linear(fv):.4f}")
s3 = 0.3
print(f"C17 factor at share 0.3: {1 / (1 - s3):.4f}")

# ------------------------------------------------------------------ R4 D5
hdr("R4 D5 conserved moiety: exact, symmetric leak, asymmetric leak")
for a in [0.2, 0.5, 0.8]:
    b = 1 - a
    for y1 in [-1.0, -0.2]:
        ex = -b * y1 / (1 + b * y1)
        eps = 1e-6
        rs = 1 - eps
        sym = np.linalg.solve(np.eye(2) - rs * np.array([[0, 1], [1, 0.0]]), rs * np.array([-y1, y1]))
        rA, rB = 1 - eps * a, 1 - eps * b
        asym = np.linalg.solve(np.eye(2) - np.array([[0, rA], [rB, 0.0]]), np.array([-rA * y1, rB * y1]))
        ev = np.abs(np.linalg.eigvals(np.array([[0, rA], [rB, 0.0]])))
        print(f"a={a}, y1={y1}: exact y_A={ex:+.4f}; linearised exact -b*y1={-b * y1:+.4f}; symmetric leak {sym[0]:+.4f}; "
              f"asymmetric leak (1-eps*a, 1-eps*b) {asym[0]:+.4f}, max|eig| {ev.max():.7f}; a*yA+b*yB asym {a * asym[0] + b * asym[1]:+.2e}")
# undamped round of the gain-1 cycle from rest: two-cycle whose midrange is the unweighted solution
y1 = -1.0; hh = np.zeros(2); tr = []
for _ in range(10):
    hh = np.array([hh[1] - y1, hh[0] + y1]); tr.append(hh.copy())
tr = np.array(tr); print("undamped round of exact gain-1 cycle, iterates:", tr[:4].tolist(), "midrange", (tr.max(0) + tr.min(0)) / 2)

# ------------------------------------------------------------------ R5 D6
hdr("R5 D6 integral feedback")
J2 = np.array([[0, -1.0, 0], [1.0, 0, 1.0], [0, 1.0, 0]])
print("z<->w loop J_Phi eigenvalues", np.round(np.linalg.eigvals(J2), 6))
for u in [0.3, 0.8]:
    sol = fsolve(lambda q: [q[0] - (u - q[1]), q[1] - tanh(q[2] + q[0]), q[2] - tanh(q[1])], [0, u, u])
    solmm = fsolve(lambda q: [q[0] - (u - q[1]), q[1] - mm(q[2] + q[0], 1.0), q[2] - mm(q[1], 1.0)], [0, u, u])
    print(f"u={u}: tanh on z,w -> x={sol[0]:.4f}; MM with e=1 (no ceiling, the identity) -> x={solmm[0]:.2e}")
for L in [0.9, 0.99]:
    J = np.array([[0, -1.0, 0], [1.0, 0, L], [0, L, 0]]); q = np.linalg.solve(np.eye(3) - J, [1.0, 0, 0])
    print(f"edge gains {L} (loop {L * L:.4f}): x/u = {q[0]:.4f}")

# ------------------------------------------------------------------ R6 D8, D9, D10
hdr("R6 D8 D9 D10 arithmetic")
print("D8 net flux 1 -> -1 fractional change", (-1 - 1) / 1)
print("D9 (1+h)w-1 vs hw: h=0,w=.5:", 0.5 - 1, 0.0, "; h=.4,w=.5:", 1.4 * .5 - 1, .4 * .5)
print("D9 series 0.5*0.5 =", 0.25, "min 0.5; parallel 0.4+0.4 =", 0.8, "max 0.4")
s = np.array([2.0, 0.0])
print(f"D10 mean of tanh {tanh(s).mean():.4f}; tanh of mean {tanh(s.mean()):.4f}; tanh of 0.9/0.1 weighted sum x2 {tanh(2 * (0.9 * 2 + 0.1 * 0)):.4f}; tanh(0.9*2) {tanh(1.8):.4f}")

# ------------------------------------------------------------------ R7 D12 / C13
hdr("R7 D12/C13 ring bounds")


def kc(d):
    d = np.asarray(d, float); s1 = d.sum(); s2 = d[0] * d[1] + d[0] * d[2] + d[1] * d[2]; p = d.prod()
    return s1 * s2 / p - 1  # Routh-Hurwitz for prod(s+d_i) + k p = 0


def maxre(k, d):
    c = k ** (1 / 3); G = np.array([[0, 0, -c], [c, 0, 0], [0, c, 0]])
    return np.linalg.eigvals(np.diag(d) @ (G - np.eye(3))).real.max()


for d in [(1, 1, 1), (1, 1, 10), (1, 3, 9), (0.1, 1, 10)]:
    print(f"rates {d}: Hurwitz bound {kc(d):.4f}; eig check at bound-0.1 {maxre(kc(d) - 0.1, d):+.4f}, +0.1 {maxre(kc(d) + 0.1, d):+.4f}")
Wb = np.array([[0, -2.1513, 0.6018], [-0.2587, 0, -1.9126], [1.3007, -0.3389, 0]])  # placeholder replaced below
# reverse case: search a zero-diagonal W stable at equal rates and unstable at some rates (fresh seed)
rng = np.random.default_rng(11); found = None
for _ in range(200000):
    W = rng.normal(0, 1.2, (3, 3)); np.fill_diagonal(W, 0)
    if np.linalg.eigvals(W - np.eye(3)).real.max() >= -0.3: continue
    for _ in range(30):
        dd = np.exp(rng.uniform(-3, 3, 3)); m = np.linalg.eigvals(np.diag(dd) @ (W - np.eye(3))).real.max()
        if m > 0.1: found = (W, dd, m); break
    if found: break
W, dd, m = found
print("reverse case (fresh seed): equal-rate max Re", round(np.linalg.eigvals(W - np.eye(3)).real.max(), 4), "rates", np.round(dd, 3), "max Re", round(m, 4))

# ------------------------------------------------------------------ R8 D13 toggle
hdr("R8 D13 toggle landing by rates")
c = 2.5
tog = lambda t, h, d: [d[0] * (tanh(-c * h[1]) - h[0]), d[1] * (tanh(-c * h[0]) - h[1])]
for start in [(0.30, 0.27), (0.30, 0.20)]:
    out = []
    for d in [(1, 1), (1, 10), (10, 1)]:
        so = solve_ivp(tog, (0, 200), start, args=(d,), rtol=1e-10, atol=1e-12); out.append(tuple(np.round(so.y[:, -1], 3)))
    print("start", start, "landings at rates (1,1),(1,10),(10,1):", out)

# ------------------------------------------------------------------ R9 D14 two-node loop
hdr("R9 D14 two-node negative loop")
Wn = np.array([[0, -2.0], [2.0, 0]]); u2 = np.array([0.4, 0.0]); F2 = lambda q: tanh(Wn @ q + u2)
fp = fsolve(lambda q: F2(q) - q, [0.1, 0.1]); J = np.diag(1 - tanh(Wn @ fp + u2) ** 2) @ Wn; ev = np.linalg.eigvals(J)
print("steady state", np.round(fp, 4), "J_Phi eig", np.round(ev, 4), "continuous-time eig", np.round(ev - 1, 4))
q = np.zeros(2); tr = []
for _ in range(4000): q = F2(q); tr.append(q)
tr = np.array(tr[-400:]); print("undamped round midrange", np.round((tr.max(0) + tr.min(0)) / 2, 4), "range", np.round(tr.max(0) - tr.min(0), 4))
for step in [0.5, 0.2, 0.05]:
    q = np.zeros(2); tr = []
    for _ in range(int(3000 / step)): q = q + step * (F2(q) - q); tr.append(q)
    tr = np.array(tr[-int(300 / step):]); print(f"step {step}: late range {np.round(tr.max(0) - tr.min(0), 5)}")
so = solve_ivp(lambda t, q: F2(q) - q, (0, 200), [0, 0], rtol=1e-10, atol=1e-12); print("flow at equal rates ends", np.round(so.y[:, -1], 4))

# ------------------------------------------------------------------ R10 D16 planted mixed-sign system
hdr("R10 D16 planted mixed-sign system (sibling's W, u, H=10, n=2)")
H6, n6 = 10.0, 2.0
W6 = np.array([[0, 1.754, 1.515], [0.351, 0, 1.414], [0, -3.799, 0]]); u6 = np.array([-3.0, 0, 0])
F6 = lambda z, lam=1.0: S(W6 @ z + lam * u6, H6, n6)
so = solve_ivp(lambda t, z: F6(z) - z, (0, 400), np.zeros(3), rtol=1e-11, atol=1e-13)
print("flow from rest at full input (equal rates) ends", np.round(so.y[:, -1], 4))
for d in [(1, 5, 1), (5, 1, 1), (1, 1, 5)]:
    so = solve_ivp(lambda t, z: np.asarray(d) * (F6(z) - z), (0, 400), np.zeros(3), rtol=1e-10, atol=1e-12)
    print(f"flow rates {d} ends", np.round(so.y[:, -1], 4))
# a ramp of 20 levels, each level solved by the FLOW (small step), warm-started
for step in [0.5, 0.05]:
    z = np.zeros(3)
    for lam in np.linspace(0.05, 1.0, 20):
        for _ in range(int(400 / step)): z = z + step * (F6(z, lam) - z)
    print(f"20-level ramp, each level relaxed at step {step}: ends {np.round(z, 4)}")
z = np.zeros(3)
for lam in np.linspace(0.05, 1.0, 20):
    so = solve_ivp(lambda t, q: F6(q, lam) - q, (0, 300), z, rtol=1e-10, atol=1e-12); z = so.y[:, -1]
print("20-level ramp, each level by the continuous flow (solve_ivp): ends", np.round(z, 4))

# ------------------------------------------------------------------ R11 D17 hysteresis (sibling's loop)
hdr("R11 D17 falling ramp")
Hm, nm = 20.0, 0.5; a = 1.6
Fm = lambda q, u: np.array([S(a * q[1] + u, Hm, nm), S(a * q[0], Hm, nm)])
q = np.zeros(2)
for u in np.linspace(0.025, 0.5, 20):
    so = solve_ivp(lambda t, z: Fm(z, u) - z, (0, 400), q, rtol=1e-9, atol=1e-11); q = so.y[:, -1]
up = q[0]
for u in np.linspace(0.5, 0.0, 21):
    so = solve_ivp(lambda t, z: Fm(z, u) - z, (0, 400), q, rtol=1e-9, atol=1e-11); q = so.y[:, -1]
print(f"after rise x={up:.3f}; after fall to u=0 x={q[0]:.3f} (rest 0)")

# ------------------------------------------------------------------ R12 D19, D20, D21
hdr("R12 D19 D20 D21")
base = -0.5; s0 = np.arctanh(base)
print(f"D19: push -0.5 from rest {tanh(-0.5):.4f}; from baseline -0.5 {tanh(s0 - 0.5) - base:.4f}; push +0.5 from +0.5 {tanh(np.arctanh(0.5) + 0.5) - 0.5:.4f}")
for w in [0.01, 1.0, 100.0]:
    T = 2 * np.pi / w
    rhs = lambda t, x: -(1 + 0.8 * np.sin(w * t)) * x + 1.0
    t_end = max(60.0, 40 * T)
    so = solve_ivp(rhs, (0, t_end), [1.0], max_step=min(T / 200, 0.05), rtol=1e-9, atol=1e-11, dense_output=True)
    tt = np.linspace(t_end - 10 * T if 10 * T < t_end else 0, t_end, 20001) if T < 1e3 else np.linspace(t_end - T, t_end, 20001)
    m = so.sol(tt)[0].mean()
    print(f"D20 w={w}: time-mean x = {m:.4f}; effective constant rate reproducing it for every u (linear in u): k_eff = {1 / m:.4f}")
print("D20 slow limit analytic 1/sqrt(1-0.64) =", round(1 / np.sqrt(0.36), 4))
th = np.linspace(0, 2 * np.pi, 200001)[:-1]; cc = 1 + 0.8 * np.sin(th); occ = cc / (cc + 1)
print(f"D21 occupancy mean {occ.mean():.4f}, at mean 0.5, peak {1.8 / 2.8:.4f}, trough {0.2 / 1.2:.4f}; tanh(2 occ): mean {tanh(2 * occ).mean():.4f}, at mean {tanh(1.0):.4f}, max {tanh(2 * 1.8 / 2.8):.4f}")
Ceff = brentq(lambda C: C / (C + 1) - occ.mean(), 0.01, 10)
print(f"D21 an effective concentration {Ceff:.4f} reproduces the mean occupancy exactly; second-step gap tanh(2*mean occ) {tanh(2 * occ.mean()):.4f} vs mean {tanh(2 * occ).mean():.4f}")

# ------------------------------------------------------------------ R13 D22
hdr("R13 D22")
print(f"tail shares P(N(1,0.1)>1.2)={1 - norm.cdf(2):.4f}, P(N(0.8,0.5)>1.2)={1 - norm.cdf(0.8):.4f}")
cgrid = np.logspace(-2, 2, 400); mix = 0.5 * (cgrid / (cgrid + 0.3) + cgrid / (cgrid + 3))
res = least_squares(lambda p: p[0] * cgrid ** p[2] / (p[1] ** p[2] + cgrid ** p[2]) - mix, [1, 1, 1], bounds=([0, 1e-3, 0.1], [2, 100, 5]))
print(f"best single Hill to the mean of K=0.3 and K=3 curves (log grid): max abs err {np.abs(res.fun).max():.4f}")

# ------------------------------------------------------------------ R14 D23, D24, C11
hdr("R14 D23 D24 C11")
th = np.array([0.8, 0.33, 0.05])
print("theta(1-theta) shares", np.round(th * (1 - th) / (th * (1 - th)).sum(), 4), "fixed shares", np.round(th / th.sum(), 4))
K = (1 - th) / th
new = 0.9 / (0.9 + K); dth = th - new; print("10% fall: shares of change", np.round(dth / dth.sum(), 4))
for lam in [0.5, 0.1]:
    o = lam / (lam + K); print(f"lambda {lam}: direction {np.round(o / o.sum(), 4)}")
print(f"C11 occupancy 0.9 at full, level 1/4: scaled {0.9 / 4:.3f}, recomputed {(0.25) / (0.25 + 1 / 9):.3f}")

# ------------------------------------------------------------------ R15 D25 / C14 fold conditioning
hdr("R15 D25/C14 conditioning near a fold (saddle-node normal form x <- x + mu - x^2 written as Phi)")
for dmu in [1e-2, 1e-4, 1e-6]:
    xs = np.sqrt(dmu); Jv = 1 - 2 * xs  # Phi(x) = x + mu - x^2: J = 1 - 2x at the stable root x = sqrt(mu)
    print(f"distance {dmu:g}: 1/(1-J) = {1 / (1 - Jv):.1f}; residual 2e-12 -> distance {2e-12 / (1 - Jv):.2e}")

# ------------------------------------------------------------------ R16 C1 family
hdr("R16 C1: MM, Hill, stand-in; double-negative MM loop with the floor")
e = 0.75
print(f"MM e=0.75: f(-1)={mm(-1, e):.4f}, f'(0)={e}, ceiling e/(1-e)={e / (1 - e):.4f}")
n_, th_ = 2.0, 0.25; Kp = ((1 - th_) / th_) ** (1 / n_)
hill = lambda x: ((1 + x) ** n_ / (Kp ** n_ + (1 + x) ** n_)) / th_ - 1
print(f"Hill n=2 theta=0.25: f(-1)={hill(-1):.4f}, slope at rest {(hill(1e-6) - hill(-1e-6)) / 2e-6:.4f} (n(1-theta)={n_ * (1 - th_)})")
xx = np.linspace(-0.9, 3, 9)
print("E1 stand-in(ln(1+x)) - Hill form, max err:", np.abs(S(np.log1p(xx), 3.0, 2.0) - ((1 + 3.0) * (1 + xx) ** 2 / (3.0 + (1 + xx) ** 2) - 1)).max())
print(f"stand-in H=1,n=1 at -1: {S(-1, 1, 1):.4f}; input for -0.99: {brentq(lambda s: S(s, 1, 1) + 0.99, -20, 0):.3f}")
# two-node activating stand-in loop a=1.2, H=3, n=1
gloop = lambda x: S(1.2 * S(1.2 * x, 3, 1), 3, 1) - x
xs = np.linspace(-0.99, 2.99, 40001); v = gloop(xs); roots = xs[:-1][np.sign(v[:-1]) != np.sign(v[1:])]
print("stand-in two-node loop a=1.2,H=3,n=1: roots", np.round(roots, 3), "loop slope at rest", round((1.2 * 0.75) ** 2, 3))
# MM activating loop: no positive root
for g1, g2 in [(0.9, 1.2), (1.3, 1.3)]:
    e = 0.6; fl = lambda x: mm(g1 * mm(g2 * x, e), e) - x; xs = np.linspace(1e-3, 50, 50000); v = fl(xs)
    print(f"MM activating loop gains ({g1},{g2}), e=0.6, loop slope {g1 * g2 * e * e:.3f}: positive roots {int((np.sign(v[:-1]) != np.sign(v[1:])).sum())}")
# double-negative MM loop with a hard floor at -1 on each node: rest stable and a second stable state
e = 0.5; g1, g2 = 2.06, 1.9
floor = lambda s: np.maximum(s, -1.0)
Fd = lambda h: np.array([floor(-g1 * mm(h[1], e)), floor(-g2 * mm(h[0], e))])
print(f"double-negative MM loop e={e}, gains ({g1},{g2}): loop slope at rest {g1 * g2 * e * e:.4f} (<1: rest stable)")
for start in [(0.0, 0.0), (-1.0, 2.0), (0.5, -0.5)]:
    h = np.array(start, float)
    for _ in range(5000): h = h + 0.2 * (Fd(h) - h)
    print(f"  stepped flow from {start}: ends {np.round(h, 4)}, residual {np.abs(Fd(h) - h).max():.1e}")
# same with a soft floor: node map N(s) = -1 + log(1+exp(k(s+1)))/k (softplus floor), identity above
for kk in [20.0, 8.0]:
    sf = lambda s: -1 + np.logaddexp(0, kk * (s + 1)) / kk
    Fs = lambda h: np.array([sf(-g1 * mm(h[1], e)), sf(-g2 * mm(h[0], e))])
    h = np.array([-1.0, 2.0])
    for _ in range(20000): h = h + 0.2 * (Fs(h) - h)
    dsf = lambda s: 1 / (1 + np.exp(-kk * (s + 1)))
    dmm = lambda x: e / (1 + (1 - e) * x) ** 2
    J = np.array([[0, dsf(-g1 * mm(h[1], e)) * -g1 * dmm(h[1])], [dsf(-g2 * mm(h[0], e)) * -g2 * dmm(h[0]), 0]])
    print(f"  soft floor k={kk}: state {np.round(h, 4)}, J_Phi eig {np.round(np.linalg.eigvals(J), 4)}; rest J eig {np.round(np.linalg.eigvals(np.array([[0, -g1 * e * dsf(0)], [-g2 * e * dsf(0), 0]])), 4)}")
for rho in [0.2, 0.5, 0.9]:
    print(f"consumer inverse slope at rest rho={rho}: {1 / (1 - rho):.3f}")

# ------------------------------------------------------------------ R17 C2/C15 K3, K3b; C4 K7; C5; C7; C8; C9
hdr("R17 C2 C4 C5 C7 C8 C9")
e = 0.6
for (yE, yS) in [(-1, 0.5), (-1, 2.0), (0.5, -0.5)]:
    exactv = (1 + yE) * (1 + mm(yS, e)) - 1; add = yE + mm(yS, e); node = max(yE + e * yS, -1)
    print(f"(y_E,y_S)=({yE},{yS}): exact {exactv:+.4f}, edge-additive {add:+.4f}, node sum floored {node:+.4f}")
e = d = 0.9
z = fsolve(lambda q: [q[0] - S(-1 + e * q[1], 3, 1), q[1] - S(-d * q[0], 3, 1)], [-0.4, 0.3])
print(f"K3b stand-in H=3,n=1 on both nodes: y_v={z[0]:.4f}; hard floor linear {-1 / (1 + e * d):.4f}")
print(f"K5b: a=0.9, u=0.1 settles at u/(1-a^2)={0.1 / (1 - 0.81):.4f}; a=1.1 diverges geometrically (1.21^200 = {1.21 ** 200:.1e})")
print("K6 no divisor unit weights:", [round(-0.5 * 0.8 * k, 2) for k in (1, 4, 40)])
print(f"K4 stand-in H=3,n=1: N(0.4*-5)={S(-2, 3, 1):.4f}, 0.4*N(-5)={0.4 * S(-5, 3, 1):.4f}; chain inside {0.5 * 0.8 * 0.5 * 0.8:.2f}, after {0.8 * 0.8 * 0.5:.2f}")
dlt = -0.5; dph = -np.log10(1 + dlt); wv = np.exp(-(dph / 0.5) ** 2)
dw = wv * (-2 * dph / 0.25) * (-1 / ((1 + dlt) * np.log(10)))
print(f"K13 w={wv:.4f}, dw/ddelta={dw:.4f}")

# ------------------------------------------------------------------ R18 held-out: input-weight error under saturation
hdr("R18 held-out: a wrong input weight is not a uniform scale once saturation is inside the loop")
rng = np.random.default_rng(3); Nn = 30
M = (rng.random((Nn, Nn)) < 0.1) * rng.choice([-1, 1], (Nn, Nn)) * rng.uniform(0.3, 1, (Nn, Nn)); np.fill_diagonal(M, 0)
M *= 0.6 / max(abs(np.linalg.eigvals(M)))
U = np.zeros((6, Nn))
for p in range(6): U[p, rng.choice(Nn, 2, replace=False)] = rng.choice([-1, 1], 2) * rng.uniform(0.3, 1, 2)


def settle(u, w, sat=True):
    hq = np.zeros(Nn)
    for _ in range(400): hq = tanh(M @ hq + w * u) if sat else M @ hq + w * u
    return hq


for sat in [False, True]:
    ratios = []
    for p in range(6):
        h1, h03 = settle(U[p], 1.0, sat), settle(U[p], 0.3, sat); mask = np.abs(h1) > 1e-3
        ratios.append(h03[mask] / h1[mask])
    allr = np.concatenate(ratios)
    print(f"{'saturating' if sat else 'linear'} loop, input weight 0.3 vs 1: h(0.3u)/h(u) over nodes and perturbations ranges {allr.min():.4f} to {allr.max():.4f}")
# flip rule: centroid sign (9.158 (8)) vs sign of the mean, under an odd monotone distortion sign(x)|x|^0.5
rng = np.random.default_rng(5); n_rows, n_mem, n_mod = 400, 5, 160
chg_mean = chg_cent = 0
for _ in range(n_mod):
    z0 = rng.normal(size=n_rows); X = np.outer(z0, rng.choice([-1, 1], n_mem) * rng.uniform(0.3, 1, n_mem)) + 0.8 * rng.normal(size=(n_rows, n_mem)) + rng.normal(0, 0.15, n_mem)
    Y = np.sign(X) * np.abs(X) ** 0.5
    def cent_signs(A):
        s = np.ones(A.shape[1])
        for _ in range(5):
            c_ = (A * s).mean(1); s = np.sign(A.T @ c_ + 1e-12)
        s *= s[0]; return s
    chg_mean += (np.sign(X.mean(0)) != np.sign(Y.mean(0))).sum(); chg_cent += (cent_signs(X) != cent_signs(Y)).sum()
print(f"member signs changed by sign|x|^0.5 over {n_mod * n_mem} members: sign-of-mean rule {chg_mean}, centroid rule {chg_cent}")
print(f"tanh expansion: H tanh(z/H) vs z - z^3/(3H^2) at z=0.3,H=3: {3 * tanh(0.1):.6f} vs {0.3 - 0.027 / 27:.6f}")
