"""Synthesis checks (Opus 5.5, 8 Dec 2026). Every value is a test value, not physiology.
Each block re-derives a worked example used in report.md. Fresh code: imports no sibling script."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize
np.set_printoptions(precision=4, suppress=True)
def hdr(t): print("\n== " + t)

hdr("S0 near-rest exactness: (I-G)^-1 u equals -J^-1 b when G = I + D^-1 J, D = -diag(J), u = D^-1 b")
rng = np.random.default_rng(1)
J = rng.normal(0, 0.5, (4, 4)); np.fill_diagonal(J, -rng.uniform(0.5, 3, 4))
D = -np.diag(J); G = np.eye(4) + J / D[:, None]; b = rng.normal(size=4)
print("diag(G) =", np.diag(G), " max |(I-G)^-1 D^-1 b - (-J)^-1 b| =",
      np.abs(np.linalg.solve(np.eye(4) - G, b / D) - np.linalg.solve(-J, b)).max())

hdr("S1 product (enzyme x substrate), fractional units: exact (1+x)(1+y)-1")
ex = lambda x, y: (1 + x) * (1 + y) - 1
for p in [(0.5, -0.5), (-0.5, 0.5), (0.5, 0), (0, -0.5)]:
    print(p, "exact", round(ex(*p), 4), " node N(x+y) with N(0)=0 gives N(", p[0] + p[1], ")")
print("edge-additive with exact single-input edges f1(x)=x, f2(y)=y: (0.5,-0.5) ->", 0.5 - 0.5)
N = lambda s: np.exp(s) - 1; f = lambda x: np.log1p(x)
print("composite N(f1+f2) with N = exp-1, f = ln(1+.): (0.5,-0.5) ->", round(N(f(0.5) + f(-0.5)), 12))
print("node N(a x + b y) fitting both (0.5,-0.5) and (-0.5,0.5) to -0.25 needs a = b, then N(0) = -0.25, not 0: impossible")

hdr("S2 complete loss inside a reaction-substrate loop (additive input -1)")
for e, d in [(0.9, 0.9), (0.3, 0.3), (0.9, 0.3)]:
    yv = -1 / (1 + e * d); ys = d / (1 + e * d)
    print(f"e={e}, d={d}: decided linear y_v={yv:.4f}, y_S={ys:.4f}; exact y_v=-1, y_S={d}")

hdr("S3 parallel-conductance potential (test g=(1,0.3,0.1), E=(-90,50,-70) mV)")
g = np.array([1.0, 0.3, 0.1]); E = np.array([-90.0, 50.0, -70.0]); V0 = g @ E / g.sum()
def exactV(fr):
    gg = g * (1 + np.asarray(fr)); return gg @ E / gg.sum() - V0
def linV(fr): return float(np.sum(g * np.asarray(fr) * (E - V0)) / g.sum())
def edgeMM(k, x):
    s = g[k] / g.sum(); e = 1 - s; w = g[k] * (E[k] - V0) / (g.sum() - g[k])
    return w * e * x / (1 + (1 - e) * x)
print("V0 =", round(V0, 3))
errs = [abs(exactV(np.eye(3)[k] * x) - edgeMM(k, x)) for k in range(3) for x in np.linspace(-1, 2, 31)]
print("single-channel changes: max |exact - edge MM| =", f"{max(errs):.1e}")
fr = [-1.0, -0.5, 0.0]
print("ch0 full block + ch1 half block: exact", round(exactV(fr), 2), " sum of exact edge maps",
      round(edgeMM(0, -1) + edgeMM(1, -0.5), 2), " linear", round(linV(fr), 2))

hdr("S4 net flux reversal and the floor")
print("v = vf - vr: vf=2, vr 1 -> 3: net 1 -> -1, fractional change", (2 - 3 - 1) / 1)

hdr("S5 pool shared by two classes, turnover shares 0.9 and 0.1; class A's release -50%")
print("mass balance (linear clearance):", 0.9 * -0.5 + 0.1 * 0, " equal-weight mean of lanes:", (-0.5 + 0) / 2)

hdr("S6 three-node negative ring: critical loop gain k, closed form (sum d)(sum d_i d_j)/(prod d) - 1")
def kc(d): d = np.array(d, float); return d.sum() * (d[0]*d[1] + d[0]*d[2] + d[1]*d[2]) / d.prod() - 1
def maxre(k, d):
    d = np.array(d, float); A = -np.eye(3); A[0, 2] = -k ** (1/3); A[1, 0] = k ** (1/3); A[2, 1] = k ** (1/3)
    return np.linalg.eigvals(np.diag(d) @ A).real.max()
print("kc equal:", kc([1, 1, 1]), " kc (1,1,10):", round(kc([1, 1, 10]), 4))
print("loop gain 10 at rest: max Re at equal rates", round(maxre(10, [1, 1, 1]), 4), "; at rates (1,1,10)", round(maxre(10, [1, 1, 10]), 4))

hdr("S7 mutual inhibition pair x'=d1(tanh(-2.5y)-x), y'=d2(tanh(-2.5x)-y), start (0.30,0.27)")
tog = lambda t, h, d: [d[0] * (np.tanh(-2.5 * h[1]) - h[0]), d[1] * (np.tanh(-2.5 * h[0]) - h[1])]
for d in [(1, 1), (1, 10), (10, 1)]:
    s = solve_ivp(tog, (0, 200), [0.30, 0.27], args=(d,), rtol=1e-10, atol=1e-12)
    print("rates", d, "-> lands at", np.round(s.y[:, -1], 3))

hdr("S8 midrange against time mean: a level at 1 for 10% of each cycle, 0 otherwise")
print("midrange", (1 + 0) / 2, " time mean", 0.1)

hdr("S9 hysteresis (two-node positive loop, test values; flow relaxed per level)")
def Sg(x, H=20.0, n=0.5): return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0
F = lambda h, u: np.array([Sg(1.6 * h[1] + u), Sg(1.6 * h[0])])
def flow(h, u):
    s = solve_ivp(lambda t, z: F(z, u) - z, (0, 400), h, rtol=1e-9, atol=1e-11); return s.y[:, -1]
h = np.zeros(2); jump = None
for u in np.linspace(0.025, 0.5, 20):
    h = flow(h, u)
    if jump is None and h[0] > 5: jump = round(u, 3)
top = h.copy()
for u in np.linspace(0.5, 0.0, 21): h = flow(h, u)
print("rise: jumps at u =", jump, " state at full", np.round(top, 3), "; after fall to u=0:", np.round(h, 3), "; rest is (0,0)")

hdr("S10 reference rest against a shifted baseline (node map tanh)")
print("push -0.5 from rest:", round(np.tanh(-0.5), 4), "; from baseline tanh(s0) = -0.5:",
      round(np.tanh(np.arctanh(-0.5) - 0.5) + 0.5, 4))

hdr("S11 dosing swing: C alternates 0.5 and 2 (K=1), then a second saturating step tanh(3 theta)")
th = lambda C: C / (C + 1); Cs = np.array([0.5, 2.0])
print("mean occupancy", th(Cs).mean(), " occupancy at mean C", round(th(Cs.mean()), 4), " at effective C=1:", th(1.0))
print("second step: time mean", round(np.tanh(3 * th(Cs)).mean(), 4), " at the mean occupancy", round(np.tanh(3 * 0.5), 4))

hdr("S12 heterogeneous subtypes: mean of (I-G_i)^-1 against one G on the same edges")
G1 = np.array([[0, 0, -0.9], [0.9, 0, 0], [0, 0.9, 0]]); G2 = np.array([[0, 0, -0.2], [0.2, 0, 0], [0, 0.2, 0]])
M = 0.5 * (np.linalg.inv(np.eye(3) - G1) + np.linalg.inv(np.eye(3) - G2)); Geff = np.eye(3) - np.linalg.inv(M)
print("G_eff =\n", Geff)
print("entries where both G_i are zero (incl. diagonal):", np.round(Geff[(G1 == 0) & (G2 == 0)], 4))
hill = lambda x, K, n=2: x**n / (K**n + x**n)
xs = np.linspace(0, 4, 401); mix = 0.5 * (hill(xs, 0.5) + hill(xs, 2.0))
obj = lambda p: np.max(np.abs(p[0] * hill(xs, abs(p[1]), abs(p[2])) - mix))
best = min((minimize(obj, x0, method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 20000}) for x0 in
            [[1, 1, 1], [1, 1, 1.5], [0.9, 1.2, 1.0], [1.1, 0.8, 1.2]]), key=lambda r: r.fun)
print("mean of Hill(K=0.5) and Hill(K=2), n=2: best single Hill (amplitude, K, n free) max error", round(best.fun, 4))

hdr("S13 occupancy split fixed before the loop: theta = (0.9, 0.5, 0.1); a small fall of the free level")
t = np.array([0.9, 0.5, 0.1])
print("decided shares theta/sum:", np.round(t / t.sum(), 4), " physiological d theta/d ln C = theta(1-theta), shares:",
      np.round(t * (1 - t) / (t * (1 - t)).sum(), 4))

hdr("S14 ramp direction: K = (1,10,100), full C = 10; a tenth of the exposure")
K = np.array([1.0, 10, 100]); th3 = lambda C: C / (C + K)
for C in [10.0, 1.0]:
    print(f"C={C}: occupancy {np.round(th3(C), 4)}, shares {np.round(th3(C) / th3(C).sum(), 4)}")
print("levels in input units keep shares", np.round(th3(10) / th3(10).sum(), 4), "; renormalised to 1, a single-target compound at occupancy 0.9 or 0.09 enters at 1")

hdr("S15 integral feedback: x = u - z, z = g w + x, w = z")
for gl in [1.0, 0.98, 0.81]:
    print(f"loop gain {gl}: x/u = {(1 - gl) / (1 - gl + 1):.4f}")
Jm = np.array([[0, -1, 0], [1, 0, 1], [0, 1, 0]], float)
print("Jacobian of the round at loop gain 1, eigenvalues:", np.round(np.linalg.eigvals(Jm), 4))
e = 0.9; f = lambda s: e * s / (1 + (1 - e) * s)
def rnd(h, u): x, z, w = h; return np.array([u - z, f(w + x), f(z)])
h = np.zeros(3)
for _ in range(20000): h = h + 0.1 * (rnd(h, 0.3) - h)
print("MM (e=0.9) on z and w, u=0.3: x =", round(h[0], 4))

hdr("S16 plasma binding: fu = 0.1 at rest (KP = 9), carrier -50%, share 1")
fu0 = 0.1; KP = 1 / fu0 - 1; fu1 = 1 / (1 + KP * 0.5)
print("decided edge -(1-fu) * y_P:", -(1 - fu0) * -0.5, "; total held fixed:", round(fu1 / fu0 - 1, 4), "; constant dosing, free-form elimination: 0")

hdr("S17 clearance: E1 clears 80% of A, E2 clears all of B; complete loss of E1 at constant dosing")
print("A level x", round(1 / 0.2, 3), "(+4.0); B unchanged; one clearance node carries one number for both")

hdr("S18 two compounds at one site (single-site competition): affinity ratios a = 9, b = 4")
a, bb = 9.0, 4.0
print("summed occupancies", a / (1 + a) + bb / (1 + bb), " joint", round((a + bb) / (1 + a + bb), 4))

hdr("S19 antagonist against the endogenous agonist: agonist l = 1, antagonist b = 9")
print("decided input -theta =", -9 / 10, "; exact fractional change of agonist occupancy", round((1 / 11) / 0.5 - 1, 4))

hdr("S20 threshold output r = max(0, V - 10) with V ~ Normal(settled, 5)")
from scipy.stats import norm
for mu in [5, 8, 12]:
    z = (mu - 10) / 5; m = 5 * norm.pdf(z) + (mu - 10) * norm.cdf(z)
    print(f"settled +{mu} mV: r at settled {max(0, mu - 10)}, mean r {m:.3f}")

hdr("S21 position: receptor K = 0.5 on c(x) = exp(-x), release doubled")
oc = lambda c: c / (c + 0.5)
for c, lab in [(1.0, "at the site"), (np.exp(-3), "3 length constants"), ((1 - np.exp(-10)) / 10, "well-mixed mean on [0,10]")]:
    print(f"{lab}: {oc(c):.3f} -> {oc(2 * c):.3f} ({oc(2 * c) / oc(c) - 1:+.0%})")

hdr("S22 one structure for every perturbation: chain 1->2->3, edge 1->2 weakened 0.5 -> 0.1, edge 2->3 0.5")
print("fixed graph (1, 0.5, 0.25)? input u1 = 1:", (1, 0.5, 0.25), " changed graph:", (1, 0.1, 0.05),
      " input needed at node 2 on the fixed graph:", 0.1 - 0.5)

hdr("S23 class lanes: T = e_X - e_Y (product rule); decided T = b (w_X - w_Y), b > 0")
for eX, eY in [(0.8, 0.2), (0.2, 0.8)]: print("class with e =", (eX, eY), "-> product rule", round(eX - eY, 2))
print("decided: sign(w_X - w_Y) is the same in every class")

hdr("S24 non-monotone dependence: y = x - x^2 against y = N(w x), N increasing")
print("x=0.25:", 0.25 - 0.0625, " x=1.5:", 1.5 - 2.25, " (decided: same sign at both for every w and increasing N)")
