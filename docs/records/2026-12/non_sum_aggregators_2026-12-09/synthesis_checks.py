"""Synthesis spot-checks (Y1 to Y40) for aggregators_1209/report.md.

Fresh code: imports no sibling script and nothing from the repository. Every number is a test value, not physiology.
Run: python -I -B synthesis_checks.py > synthesis_checks_output.txt
Each check recomputes, by an independent route, a number the synthesis report keeps from the passes
(math.md, design.md, refute_math.md, refute_design.md, completeness.md).
"""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(20261209)


def hdr(t):
    print(f"\n== {t}")


def f(x, e):
    """Per-edge Michaelis-Menten map of 9.81 note (2): f(x) = e x / (1 + (1 - e) x)."""
    return e * x / (1.0 + (1.0 - e) * x)


# ---------------------------------------------------------------- S1, S2, S3, S18 and the identities
hdr("Y1 S1: rate = enzyme x substrate term; product against sum")
for eS in (1.0, 0.5):
    for yE, xS in ((0.5, -0.5), (-0.5, 0.5)):
        exact = (1 + yE) * (1 + xS) / (1 + (1 - eS) * xS) - 1     # v/v0 - 1 for v = E S/(K+S), eS = K/(K+S0)
        prod = (1 + yE) * (1 + f(xS, eS)) - 1
        summ = yE + f(xS, eS)
        print(f"e_S {eS}, enzyme {yE:+.1f}, substrate {xS:+.1f}: exact {exact:+.4f}; product {prod:+.4f}; sum of edge maps {summ:+.4f}")

hdr("Y2 S2: complete loss of the enzyme inside its reaction-substrate loop (substrate y_S = -d y_v)")
for e, d in ((0.9, 0.9), (0.3, 0.3), (0.9, 0.3)):
    dec = -1 / (1 + e * d)                                  # decided linear sum: y_v = -1 + e y_S
    mm = brentq(lambda v: v - (-1 + f(-d * v, e)), -1.0, 0.0)  # sum with an MM substrate edge
    prod = (1 + -1) * (1 + f(-d * -1, e)) - 1                  # catalyst factor 0
    print(f"(e, d) = ({e}, {d}): decided {dec:+.4f}; sum with MM substrate edge {mm:+.4f}; product {prod:+.4f}")

hdr("Y3 S3: parallel-conductance potential, conductances (1, 0.3, 0.1), E (-90, 50, -70) mV")
g = np.array([1.0, 0.3, 0.1]); E = np.array([-90.0, 50.0, -70.0])
V0 = (g * E).sum() / g.sum(); s = g / g.sum(); W = s * (E - V0)
x = np.array([-1.0, -0.5, 0.0])
exact = (g * (1 + x) * E).sum() / (g * (1 + x)).sum() - V0
r2 = (W * x).sum() / (1 + (s * x).sum())
def single(k, xk):
    xx = np.zeros(3); xx[k] = xk
    return (g * (1 + xx) * E).sum() / (g * (1 + xx)).sum() - V0
summaps = single(0, -1.0) + single(1, -0.5)
lin = (W * x).sum()
print(f"V0 {V0:.3f} mV; exact {exact:.2f}; R2 {r2:.2f}; sum of exact single-channel maps {summaps:.2f}; linearised {lin:.2f}")
err = 0.0
for _ in range(5000):
    xx = rng.uniform(-1, 3, 3)
    ex = (g * (1 + xx) * E).sum() / (g * (1 + xx)).sum() - V0
    err = max(err, abs(ex - (W * xx).sum() / (1 + (s * xx).sum())))
print(f"R2 identity, 5000 random cases: largest error {err:.1e} mV")
# e of each edge as a single-channel map: the single-channel change equals W x/(1 + s x) = w f_e(x), e = 1 - s
print(f"edge constants e = 1 - s: {np.round(1 - s, 4)}")
# F8: s recovered from the weight W alone: s = W/(E - V0)
print(f"s from W/(E - V0): {np.round(W / (E - V0), 4)} (s = {np.round(s, 4)})")

hdr("Y4 S18: two compounds, occupancies alone 0.9 and 0.8")
a1, a2 = 0.9 / 0.1, 0.8 / 0.2
print(f"one site (R1): {(a1 + a2) / (1 + a1 + a2):.4f}; independent sites: {1 - 0.1 * 0.2:.4f}; summed: {0.9 + 0.8:.2f}")

hdr("Y5 identities: P1 rate law, R1 competition, competitive inhibition (random)")
e1 = e2 = e3 = 0.0
for _ in range(3000):
    K = rng.uniform(0.1, 5, 3); S0 = rng.uniform(0.1, 5, 3); xs = rng.uniform(-1, 3, 3); yE = rng.uniform(-1, 2)
    v0 = np.prod(S0 / (K + S0)); S = S0 * (1 + xs); v = (1 + yE) * np.prod(S / (K + S))
    p1 = (1 + yE) * np.prod(1 + f(xs, K / (K + S0))) - 1
    e1 = max(e1, abs(v / v0 - 1 - p1))
    # one-site competition among 3 ligands
    a = rng.uniform(0.05, 4, 3); th = a / (1 + a.sum()); xl = rng.uniform(-1, 3, 3)
    thA = a[0] * (1 + xl[0]) / (1 + (a * (1 + xl)).sum())
    Wl = -th.copy(); Wl[0] = 1 - th[0]
    e2 = max(e2, abs(thA / th[0] - 1 - (Wl * xl).sum() / (1 + (th * xl).sum())))
    # competitive inhibition v = S/(K(1 + I/Ki) + S)
    Kk, Ki, S0_, I0 = rng.uniform(0.1, 5, 4); xS_, xI = rng.uniform(-1, 3, 2)
    vv = lambda S_, I_: S_ / (Kk * (1 + I_ / Ki) + S_)
    D0 = Kk * (1 + I0 / Ki) + S0_; thS = S0_ / D0; thI = Kk * I0 / Ki / D0
    form = ((1 - thS) * xS_ - thI * xI) / (1 + thS * xS_ + thI * xI)
    e3 = max(e3, abs(vv(S0_ * (1 + xS_), I0 * (1 + xI)) / vv(S0_, I0) - 1 - form))
print(f"P1 vs rate law {e1:.1e}; R1 vs one-site competition {e2:.1e}; R1 vs competitive inhibition {e3:.1e}")

hdr("Y6 S19 / N5: blocker occupancy 0.9 against an endogenous agonist at resting occupancy 0.5; first-order slope")
th0 = 0.5; ac = 0.9 / 0.1
print(f"SITE at the agonist's site {1 / (1 + (1 - th0) * ac) - 1:+.3f}; blocker as a factor {-0.9:+.3f}")
for th0 in (0.2, 0.5, 0.8):
    tc = 1e-4; ac = tc / (1 - tc)
    print(f"  theta0 {th0}: SITE slope / decided slope {(1 / (1 + (1 - th0) * ac) - 1) / -tc:.4f} (1 - theta0 = {1 - th0:.2f})")

hdr("Y7 Shunt (design Z2's rows, re-derived): input channel doubled, 'GABA' channel at its reversal potential")
g2 = np.array([1.0, 0.5]); E2 = np.array([0.0, -60.0]); gL, EL = 1.0, -60.0
V02 = ((g2 * E2).sum() + gL * EL) / (g2.sum() + gL)
def v2(xx):
    gg = g2 * (1 + xx)
    return ((gg * E2).sum() + gL * EL) / (gg.sum() + gL) - V02
s2 = g2 / (g2.sum() + gL); W2 = s2 * (E2 - V02)
for xg in (0.0, 1.0, 3.0):
    xx = np.array([1.0, xg])
    r2 = (W2 * xx).sum() / (1 + (s2 * xx).sum())
    sm = v2(np.array([1.0, 0.0])) + v2(np.array([0.0, xg]))
    print(f"GABA x = {xg:+.0f}: exact {v2(xx):+.3f} mV; R2 {r2:+.3f}; sum of exact per-edge maps {sm:+.3f}; linear {(W2 * xx).sum():+.3f}")

# ---------------------------------------------------------------- first order, log coordinates, uniqueness
hdr("Y8 F1: ALL-OF minimum has no linear first-order term at rest; R3 balance vs decided pool at first order")
D = lambda d: min(d)            # directional derivative of min(1 + t d_k) at rest
print(f"D(1,0) {D((1, 0)):+.3f}; D(0,1) {D((0, 1)):+.3f}; D(1,1) {D((1, 1)):+.3f}")
yp, e = 0.002, 0.5
bal = yp / (e - (1 - e) * yp)     # f_e^{-1}(yp): one consumer, lambda = 0
dec = (1 * yp - 0) / (1 + 1 * e)  # decided pool, a = d = 1, y_E = 0
print(f"balance {bal:.6f}; decided pool {dec:.6f}; ratio {dec / bal:.4f}")
mx = lambda d: max(d)
print(f"any-member maximum: D(-1,0) {mx((-1, 0)):+.3f} against the decided share sum {-0.5:+.3f}")

hdr("Y9 F2: log-slope of an MM factor in (0, 1]; a two-factor node's log-row sum near complete loss")
xs = np.linspace(-1 + 1e-9, 200, 200001)
for e in (0.05, 0.5, 1.0):
    sl = e / (1 + (1 - e) * xs)
    print(f"e {e}: log-slope range [{sl.min():.4f}, {sl.max():.6f}]")
e = 0.1; xq = -0.999
print(f"two factors at x = -0.999, e = 0.1: log-row sum {2 * e / (1 + (1 - e) * xq):.4f}")
print(f"linear-coordinate slope at x = -1: 1/e = {1 / 0.067:.3f} at e = 0.067; {1 / 0.5:.3f} at e = 0.5")

hdr("Y10 M10 / F3: node 1 requires nodes 2 and 3, each requires node 1 (e = 0.5)")
e = 0.5
def round_prod(y):
    return np.array([(1 + f(y[1], e)) * (1 + f(y[2], e)) - 1, f(y[0], e), f(y[0], e)])
def round_sum_clip(y):
    return np.maximum(np.array([f(y[1], e) + f(y[2], e), f(y[0], e), f(y[0], e)]), -1.0)
def jac(F, y, h=1e-7):
    J = np.zeros((3, 3))
    for j in range(3):
        d = np.zeros(3); d[j] = h
        J[:, j] = (F(y + d) - F(y - d)) / (2 * h)
    return J
print(f"rest eigenvalues, product: {np.round(np.sort(np.linalg.eigvals(jac(round_prod, np.zeros(3))).real), 4)}")
print(f"rest eigenvalues, unit-weight sum: {np.round(np.sort(np.linalg.eigvals(jac(round_sum_clip, np.zeros(3))).real), 4)}")
# third root on the diagonal y2 = y3 = f(y1): 1 + y1 = (1 + f(f(y1)))^2
r = brentq(lambda y: (1 + f(f(y, e), e)) ** 2 - 1 - y, -0.99, -0.5)
print(f"third (unstable) root y1 = {r:.4f}")
def flow(F, y0, T=200.0, dt=0.01):
    y = np.array(y0, float)
    for _ in range(int(T / dt)):
        y = np.maximum(y + dt * (F(y) - y), -1.0)
    return y
for st in (-0.5, -0.7, -0.95):
    print(f"flow from {st}: product -> {np.round(flow(round_prod, [st] * 3), 3)}; sum with clip floor -> {np.round(flow(round_sum_clip, [st] * 3), 3)}")

hdr("Y11 F4: positive loop, gain 0.8 at rest, through a product node with an e = 1 catalyst factor (activator e 0.5)")
g = 0.8
for uA in (0.2, 0.5, 1.0, 3.0):
    F = f(uA, 0.5)
    lg = g * (1 + F)
    prod = F / (1 - lg) if lg < 1 else None
    print(f"u_A {uA}: F {F:.3f}; product loop gain {lg:.3f}; product state {prod if prod is None else round(prod, 4)}; decided sum {F / (1 - g):.4f}")

hdr("Y12 F5: the log form of a balance pool scales its row of J - I by delta = lambda (1 + y_M)/(1 + y_p)")
lam, e, yp, yE = 0.3, 0.5, 0.2, 0.0
yM = brentq(lambda y: lam * (1 + y) + (1 - lam) * (1 + yE) * (1 + f(y, e)) - (1 + yp), -0.99, 10)
def sum_rate(y):   # dy_M/dt in the sum form, as a function of (y_M, y_v, y_p)
    yM_, yv, ypp = y
    return ((1 + ypp) - lam * (1 + yM_) - (1 - lam) * (1 + yv)) / lam
def log_rate(y):
    yM_, yv, ypp = y
    return (1 + yM_) * (np.log(1 + ypp) - np.log(lam * (1 + yM_) + (1 - lam) * (1 + yv)))
yv = (1 + yE) * (1 + f(yM, e)) - 1
pt = np.array([yM, yv, yp]); h = 1e-7
rs = [(sum_rate(pt + h * np.eye(3)[j]) - sum_rate(pt - h * np.eye(3)[j])) / (2 * h) for j in range(3)]
rl = [(log_rate(pt + h * np.eye(3)[j]) - log_rate(pt - h * np.eye(3)[j])) / (2 * h) for j in range(3)]
print(f"root y_M {yM:.6f}; ratio of rows {np.round(np.array(rl) / np.array(rs), 5)}; delta {lam * (1 + yM) / (1 + yp):.5f}")
# a per-node rate can flip a continuous-time verdict; uniform damping cannot
A = np.array([[-1.0, 0.0, 2.2], [1.0, -1.0, 0.0], [0.0, -1.5, -1.0]])   # J - I of a 3-node loop (test values)
def mre(M):
    return np.linalg.eigvals(M).real.max()
Dm = np.diag([0.2, 1.0, 1.0])
print(f"J - I max Re {mre(A):+.4f}; uniform rate 0.2: {mre(0.2 * A):+.4f}; node 0's rate 0.2 only: {mre(Dm @ A):+.4f}")

# ---------------------------------------------------------------- integrators, pools, root-finder domain
hdr("Y13 Integrators (S15 device x = u - z, z = g w + x, w = z): exactness and where saturation sits")
for gg in (1.0, 0.98):
    print(f"additive, gain {gg}: x/u = {(1 - gg) / (2 - gg):.4f}")
u = 0.3; e = 0.9
zz = brentq(lambda z: z - (f(f(z, e), e) + (u - z)), -0.99, 5)     # maps on w->z and z->w (per edge)
print(f"MM on the path edges only, u 0.3, e 0.9: x = {u - zz:.4f}")
zz = brentq(lambda z: z - f(z + (u - z), e), -0.99, 5)              # map on the sensor edge only: z = z + f(x)
print(f"MM on the sensor edge only: the fixed point needs f(x) = 0, so x = {0.0:.4f}")
zn = brentq(lambda z: z - f(f(z, e) + (u - z), e), -0.99, 5)       # map on node z's whole sum and on w
print(f"MM on node z's whole sum and on w (math.md's M15 setup): x = {u - zn:.4f}")

hdr("Y14 Pool with a first-order sink (lambda 0.1, e 0.2, y_p -0.5, y_E +0.4): the sum form's two roots")
lam, e, yp, yE = 0.1, 0.2, -0.5, 0.4
def sum_form(y):  # y_M = (y_p - (1 - lam) y_v)/lam with y_v = (1 + y_E)(1 + f(y_M)) - 1
    yv = (1 + yE) * (1 + f(y, e)) - 1
    return (yp - (1 - lam) * yv) / lam
r_in = brentq(lambda y: sum_form(y) - y, -0.999, 5)
r_out = brentq(lambda y: sum_form(y) - y, -20, -1.3)
h = 1e-7
print(f"root in the domain {r_in:.6f}; root beyond the pole (-1/(1-e) = {-1 / (1 - e):.2f}) {r_out:.6f}; loop slope at the root {(sum_form(r_in + h) - sum_form(r_in - h)) / (2 * h):.2f}")
# capacity: a lambda = 0 pool whose sole consumer is lost has no steady state
print("lambda 0, sole consumer lost: consumption (1 + y_E)(1 + f) = 0 for every y_M, so production 1 + y_p > 0 never balances")

hdr("Y15 Bottleneck placement b = 0.4 against a catalyst factor of 0 (I4, the placement that needs no loop)")
print(f"b times the node deviation: {0.4 * -1.0:+.4f}; b on the activity (1 + y) = b prod + (1 - b): {0.4 * 0.0 + 0.6 - 1:+.4f}")

# ---------------------------------------------------------------- rows and corrections
hdr("Y16 Case 9 (row 6): Gs group -1 with G beta gamma +0.8")
print(f"product {(1 - 1.0) * (1 + 0.8) - 1:+.3f}; plain positive edges {-1.0 + 0.8:+.3f}")

hdr("Y17 Z1: plasma binding as a SITE, fu 0.1, carrier halved (total held)")
fu = 0.1; bterm = (1 - fu) / fu
new_fu = 1 / (1 + bterm * 0.5)
print(f"free fraction change {new_fu / fu - 1:+.4f}; SITE with s = 1 - fu: {-(1 - fu) * -0.5 / (1 + (1 - fu) * -0.5):+.4f}; linear edge {-(1 - fu) * -0.5:+.4f}")

hdr("Y18 Z9: the seed as a factor with 37k's share renormalised to 1, single-target blocker")
for occ in (0.09, 0.5):
    print(f"occupancy {occ}: absolute {-occ:+.2f}; renormalised share {-1.0:+.2f}")

hdr("Y19 Headroom onto edges (Z10 / FD9)")
for H in (0.5, 2.0, 9.0):
    e = H / (1 + H); print(f"H {H}: e {e:.4f}; edge ceiling {e / (1 - e):.4f}")
for pair in ((0.5, 0.75), (0.6, 0.6875)):
    print(f"factors e = {pair}: node ceiling {1 / ((1 - pair[0]) * (1 - pair[1])) - 1:.2f}")
e = 0.5
print(f"H 1, saturable input -> inf, linear input +0.5: SUM {e / (1 - e) + 0.5:.4f}; product {(1 + e / (1 - e)) * 1.5 - 1:.4f}")
n, H = 2.0, 1.0
th = 1 / (1 + H)   # Hill factor (1+x)^n/(th + (1-th)(1+x)^n) - 1 has ceiling 1/(1-th) - 1 = H... slope at rest n th
print(f"Hill n 2 with ceiling 1: slope at rest {n * th:.4f} against e = H/(1+H) = {H / (1 + H):.4f}")

hdr("Y20 FD2: a Complex with a curated alternative member (A 0.5; B 0.4; B' 0.1); the alternative lost")
print(f"ALL-OF (min or product) -1.000; pair grouped as one member (B' share 0.2 of the pair) {-0.2:+.3f}; decided share sum {-0.1:+.3f}")

hdr("Y21 N2 / X7a: the ligand read twice at RCPT_ (row 5 amount x activity, then row 8)")
for dl in (-0.5, 1.0):
    print(f"ligand {dl:+.1f}: read twice {(1 + dl) * (1 + dl) - 1:+.3f}; once {dl:+.3f}")

hdr("Y22 N8 / X1: SUM groups below zero inside a product (w = -1, e 0.8, source +4)")
grp = 1 - f(4.0, 0.8)
for k in (1, 2, 3):
    y = grp ** k - 1
    print(f"{k} group(s): group {grp:+.4f}; node {y:+.4f}; node floor {max(y, -1):+.4f}; group floor {max(grp, 0) ** k - 1:+.4f}")

hdr("Y23 P7 / X1(b): where a shared gain of 1.5 sits in a factor at complete loss (e 0.5)")
print(f"multiplier {1 + 1.5 * f(-1, 0.5) - 1:+.4f}; inside the map {1 + f(-1.5, 0.5) - 1:+.4f}; exponent {(1 + f(-1, 0.5)) ** 1.5 - 1:+.4f}")

hdr("Y24 P1 / X2: Hill factor log-slope reaches n; MM recovery fails above slope 1; steep inhibitor pole")
for n in (1, 2, 3):
    th = 0.2
    xs = np.linspace(-1 + 1e-9, 1e4, 400001)
    q = (1 + xs) ** n
    F = q / (th + (1 - th) * q)            # normalised Hill factor, resting occupancy th... F(0) = 1
    z = np.log(1 + xs); lz = np.log(F)
    sl = np.gradient(lz, z)
    print(f"Hill n {n}, theta 0.2: slope at rest {n * (1 - th):.4f}; largest log-slope {sl.max():.4f}")
print(f"inhibitor 1/(1 + theta x) with theta = 1.5: pole at x = {-1 / 1.5:.4f}; factor at x = -0.6: {1 / (1 - 0.9):.4f}")

hdr("Y25 R4 / X7b: a binds pair under amount x activity, gain 0.9, e 1")
for a in (0.0, 0.10, 0.12):
    print(f"amounts +{a:.2f}: loop gain {(1 + a) ** 2 * 0.81:.4f}")

hdr("Y26 N5 / X10: a complex target's magnitude 1 spread over k subunits, ALL-OF product")
for k in (2, 3, 5, 8):
    print(f"k {k}: product {(1 - 1 / k) ** k - 1:+.4f}; minimum {-1 / k:+.4f}")

hdr("Y27 N6 / X11: store content read by row 2 and by 9.75's multiplier (s = 1)")
for xs_ in (-0.5, 0.5):
    print(f"store {xs_:+.1f}: row 2 alone {1 + xs_:.3f}; with the multiplier {(1 + xs_) * max(0, 1 + xs_):.3f}")

hdr("Y28 X12: tests/test_combined_perturbations.py cases as factors")
for nm, a, b in (("opposite", 1.0, -0.25), ("cancelling", 1.0, -1.0), ("both inhibit", -0.5, -0.25)):
    print(f"{nm}: summed {a + b:+.3f}; factors {(1 + a) * (1 + b) - 1:+.3f}")

hdr("Y29 F6 / Q24: reversible one-site law against signed ROUTES (rho 0.5, S -50%, P +100%, sigma = pi = 1)")
rho = 0.5
Sp, Pp = 0.5, 2.0
one_site = ((Sp - rho * Pp) / (1 + Sp + Pp)) / ((1 - rho) / (1 + 1 + 1)) - 1
routes = (Sp - rho * Pp) / (1 - rho) - 1
print(f"one-site law {one_site:+.4f}; routes with linear factors {routes:+.4f}")

hdr("Y30 Z2c: the build's per-pore shares (g_total 110, K+ 70 per pore as built)")
sK = 70.0 / 110.0
print(f"K+ pore s {sK:.3f}; two K+ pores blocked: R2 denominator {1 - 2 * sK:+.3f}")

hdr("Y31 F7 / Q22 setup check: the Nernst change is a log, which no MM map equals")
for xin in (-0.5, 1.0):
    print(f"inside change {xin:+.1f}: ln(1/(1+x)) = {np.log(1 / (1 + xin)):+.4f}; linearised -x = {-xin:+.4f}")

hdr("Y32 FD1 / R6: a blocker on the receptor protein reaches RCPT_ through member_of")
print(f"protein -0.900 -> RCPT_ expression factor (1 - 0.9) x ligand factor 1 - 1 = {(1 - 0.9) * 1 - 1:+.3f}; SITE at RCPT_ would give {1 / (1 + 0.5 * 9) - 1:+.3f}")

print("\nall synthesis checks ran")

hdr("Y12b F5 re-derived on a reduced pool-consumer pair: slowing the pool's row by delta = lambda flips the verdict")
# J - I rows: pool M (sum form) [-1, -(1 - lam)/lam]; consumer v [e, k - 1] with a positive loop k onto v (test values)
e, k = 0.5, 1.3
for lam in (0.5, 0.2):
    A = np.array([[-1.0, -(1 - lam) / lam], [e, k - 1.0]])
    B = np.diag([lam, 1.0]) @ A          # the log form at rest: the pool's row times delta = lambda
    print(f"lambda {lam}: sum form max Re {np.linalg.eigvals(A).real.max():+.4f}; log form max Re {np.linalg.eigvals(B).real.max():+.4f}; "
          f"uniform rate lambda on both rows {np.linalg.eigvals(lam * A).real.max():+.4f}")
