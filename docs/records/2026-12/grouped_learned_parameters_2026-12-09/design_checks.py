"""Checks for design.md (grouping design for learned parameters, 9 December 2026).

Every number here is a test value, not physiology, unless a line says it reads the repository.
Derived here; imports nothing from the repository. Run: python -I -B design_checks.py > design_checks_output.txt
"""
import sys
import numpy as np

np.set_printoptions(precision=6, suppress=True)
rng = np.random.default_rng(20261209)


def hdr(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


def f(e, x):
    """9.81 (2)'s per-edge map, f_e(x) = e x / (1 + (1 - e) x)."""
    return e * x / (1.0 + (1.0 - e) * x)


def num_d(fun, x0=0.0, h=1e-5):
    return (fun(x0 + h) - fun(x0 - h)) / (2 * h)


def num_d2(fun, x0=0.0, h=1e-4):
    return (fun(x0 + h) - 2 * fun(x0) + fun(x0 - h)) / h ** 2


# ---------------------------------------------------------------------------------------------------------------
hdr("G1 FACTOR edge: where a group's gain sits, and whether it is the group's e")
# (a) gain as an exponent on a Michaelis-Menten factor: F = (1 + f_e(x))^g = ((1 + x)/(1 + (1 - e) x))^g
for g, e in [(1.0, 0.5), (1.5, 0.5), (0.7, 0.3), (2.0, 0.25)]:
    F = lambda x, g=g, e=e: (1 + f(e, x)) ** g
    s0 = num_d(F)
    c2 = num_d2(lambda x: np.log(F(x)))
    ceil = F(1e9)
    print(f"g={g:4.2f} e={e:4.2f}: slope at rest {s0:.6f} (g e = {g*e:.6f}); log-curvature {c2:.5f} "
          f"(-g e (2 - e) = {-g*e*(2-e):.5f}); ceiling {ceil:.5f} ((1-e)^-g = {(1-e)**-g:.5f}); F(-1) = {F(-1.0):.3g}")

# (b) four placements at gain 1.5, e 0.5, complete loss x = -1 (report 1.2 gives the first three)
g, e = 1.5, 0.5
print("\nplacements at g = 1.5, e = 0.5, x = -1 (factor value; 0 keeps the floor):")
print(f"  multiplier    1 + g f_e(x)     = {1 + g*f(e, -1.0):+.4f}")
print(f"  inside map    1 + f_e(g x)     = {1 + f(e, -1.5):+.4f}")
print(f"  exponent      (1 + f_e(x))^g   = {(1 + f(e, -1.0))**g:+.4f}")
print(f"  as e (g'=0.6) 1 + f_g'(x)      = {1 + f(0.6, -1.0):+.4f}   (f_e(-1) = -1 for every e > 0)")
# e above 1 has a pole on the rising side at x = 1/(e - 1)
e_big = 1.5
xs = np.array([1.0, 1.9, 1.99, 2.01, 3.0])
print(f"  as e with e = 1.5 (not admissible): f at x = {xs} -> {f(e_big, xs)}  (pole at x = 1/(e-1) = {1/(e_big-1):.2f})")

# (c) confounding at rest: pairs with the same g e
print("\nsame slope at rest (g e = 0.5), responses 1 + y at several x:")
xs = np.array([-0.9, -0.5, 0.01, 0.5, 1.0, 3.0])
for g, e in [(1.0, 0.5), (0.625, 0.8), (0.5, 1.0), (2.0, 0.25)]:
    print(f"  g={g:5.3f} e={e:4.2f}: {np.round((1 + f(e, xs))**g, 5)}")

# (d) the physiological single-substrate law v/v0 = (1 + x)/(1 + theta x), theta = S0/(K + S0)
theta = 0.5
xs = np.linspace(-1, 3, 4001)
exact = (1 + xs) / (1 + theta * xs)
for g, e in [(1.0, 1 - theta), (2.0, (1 - theta) / 2), (0.625, 0.8)]:
    err = np.max(np.abs((1 + f(e, xs)) ** g - exact))
    print(f"single-substrate law theta 0.5 against g={g:5.3f}, e={e:5.3f} (g e = {g*e:.3f}): max error over [-1, 3] {err:.3e}")

# (e) Fisher information of (g, e) at one factor, continuous readout with noise 0.05, 500 perturbations, planted g 1, e 0.5
def fim_factor(xs, g=1.0, e=0.5, sigma=0.05):
    h = 1e-6
    F = lambda g, e: (1 + f(e, xs)) ** g
    Jg = (F(g + h, e) - F(g - h, e)) / (2 * h)
    Je = (F(g, e + h) - F(g, e - h)) / (2 * h)
    J = np.stack([Jg, Je], 1)
    return J.T @ J / sigma ** 2


print("\nFisher information of (g, e), 500 perturbations, noise 0.05, planted g = 1, e = 0.5:")
for name, lo, hi in [("small U(-0.1,0.1)", -0.1, 0.1), ("moderate U(-0.5,0.5)", -0.5, 0.5), ("large U(-1,2)", -0.99, 2.0)]:
    xs = rng.uniform(lo, hi, 500)
    I = fim_factor(xs)
    cov = np.linalg.inv(I)
    se = np.sqrt(np.diag(cov))
    corr = cov[0, 1] / np.sqrt(cov[0, 0] * cov[1, 1])
    # SE of the product W = g e by the delta method
    grad = np.array([0.5, 1.0])
    seW = np.sqrt(grad @ cov @ grad)
    print(f"  {name:22s}: cond {np.linalg.cond(I):10.3e}; SE(g) {se[0]:.4f}, SE(e) {se[1]:.4f}, corr(g,e) {corr:+.5f}; SE(W = g e) {seW:.5f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G2 SUM edge: message g w f_e(x); g and w enter only as their product, at every x")
xs = rng.uniform(-0.99, 2.0, 500)
g, w, e = 0.8, 0.6, 0.5
h = 1e-6
M = lambda g, w, e: g * w * f(e, xs)
J = np.stack([(M(g + h, w, e) - M(g - h, w, e)) / (2 * h), (M(g, w + h, e) - M(g, w - h, e)) / (2 * h),
              (M(g, w, e + h) - M(g, w, e - h)) / (2 * h)], 1)
sv = np.linalg.svd(J, compute_uv=False)
print(f"singular values of d(message)/d(g, w, e) over 500 large perturbations: {sv}  (ratio smallest/largest {sv[-1]/sv[0]:.2e})")
print("so (g, w) is unidentified at every perturbation size: a learned group gain and a learned or sourced w are one parameter")

# ---------------------------------------------------------------------------------------------------------------
hdr("G3 SITE: one site, an agonist A and a competitor j; shares, a gain, and a parameterisation per group")
# exact occupancy: theta_A(x) = a(1+xA)/(1 + a(1+xA) + b(1+xj)); response = theta_A(x)/theta_A(0)
a, b = 1.5, 0.8
thA, thj = a / (1 + a + b), b / (1 + a + b)
xA, xj = rng.uniform(-1, 2, 1000), rng.uniform(-1, 2, 1000)
exact = (a * (1 + xA) / (1 + a * (1 + xA) + b * (1 + xj))) / thA
site = (1 + xA) / (1 + thA * xA + thj * xj)
print(f"theta_A {thA:.4f}, theta_j {thj:.4f}; max |exact - site form| {np.max(np.abs(exact - site)):.2e}")
WA, Wj = 1 - thA, -thj
print(f"slopes at rest W_A = 1 - theta_A = {WA:.4f}, W_j = -theta_j = {Wj:.4f}; s_A = 1 - W_A = {1-WA:.4f}, s_j = -W_j = {-Wj:.4f}")
# a group gain g as an exponent on the site factor: slopes (g(1-thA), -g thj); Jacobian of the two slopes in (g, thA, thj)
gg = 1.0
Jw = np.array([[1 - thA, -gg, 0.0], [-thj, 0.0, -gg]])
print(f"rank of d(W_A, W_j)/d(g, theta_A, theta_j) at rest: {np.linalg.matrix_rank(Jw)} of 3; null direction {np.linalg.svd(Jw)[2][-1]}")
# direct per-group theta with k members of one group at one site: k t can exceed 1
t, k = 0.4, 3
print(f"direct per-group theta t = {t} with k = {k} members at one site: free share 1 - k t = {1 - k*t:+.2f}; "
      f"denominator with every member at -1: {1 - k*t:+.2f} (pole crossed)")
# normalised per-group log-affinities: a_e = exp(l_group(e)), theta_e = a_e / (1 + sum a)
worst = 1.0
for trial in range(20000):
    kk = rng.integers(1, 11)
    groups = rng.integers(0, 4, kk)
    logits = rng.normal(0, 3, 4)
    av = np.exp(logits[groups])
    th = av / (1 + av.sum())
    worst = min(worst, 1 - th.sum())
    assert np.all(th > 0)
print(f"normalised per-group log-affinities, 20,000 random sites of 1 to 10 members in 4 groups: smallest free share {worst:.3e} (> 0 always)")
# two members of one group share one theta, whatever the site holds
logits = np.array([0.3, -1.0])
groups = np.array([0, 0, 1])
av = np.exp(logits[groups])
th = av / (1 + av.sum())
print(f"site with members of groups {groups}: theta {th} (same-group members equal)")
# gradient of theta with respect to a group's logit exists and is nonzero
h = 1e-6
lp = logits.copy(); lp[0] += h
thp = np.exp(lp[groups]) / (1 + np.exp(lp[groups]).sum())
print(f"d theta / d l_0 = {(thp - th) / h}")

# G3b per-relation gains read as site shares: agonist theta_A = 1 - g_A, competitors theta_j = g_j each
gA, gj = 0.6, 0.25
for kk in [1, 2, 3]:
    free = 1 - ((1 - gA) + kk * gj)
    print(f"G3b gains as site shares, agonist gain {gA}, {kk} competitor(s) of gain {gj}: free share {free:+.2f}"
          f"{'  (pole crossed when all fall to -1)' if free < 0 else ''}")
# the agonist alone at a site is a FACTOR with e = 1 - theta_A
xs = np.linspace(-1, 3, 2001)
print(f"G3b one-member site against a factor with e = 1 - theta_A: max diff {np.max(np.abs((1 + xs)/(1 + thA*xs) - (1 + f(1 - thA, xs)))):.2e}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G4 ROUTES (isozymes, parallel routes): shares that sum to 1 at each node from per-group logits")
def route_shares(logits, groups):
    z = np.exp(logits[groups] - logits[groups].max())
    return z / z.sum()


logits = np.array([0.7, -0.4, 1.2])
for groups in [np.array([0, 0, 0]), np.array([0, 1, 1]), np.array([0, 1, 2])]:
    pi = route_shares(logits, groups)
    h = 1e-6
    grads = []
    for gidx in range(3):
        lp = logits.copy(); lp[gidx] += h
        grads.append((route_shares(lp, groups) - pi) / h)
    print(f"groups {groups}: shares {np.round(pi, 4)} (sum {pi.sum():.12f}); d shares/d logit_0 {np.round(grads[0], 4)}")
print("all routes in one group: equal shares 1/k and zero gradient (the logit is unidentified)")
pi_true = np.array([0.6, 0.3, 0.1])
print(f"loss of route A: {-pi_true[0]:+.3f} at shares (0.6, 0.3, 0.1) against {-1/3:+.3f} at the equal shares one group gives")
# shares from expression within one cell class (a per-node quantity), against the as-built relative weight per gene
x_class = {"A": 40.0, "B": 5.0}       # nCPM of two isozymes' genes in class k (test values)
x_max = {"A": 40.0, "B": 5.0}         # each gene's highest class (test values: class k is each gene's top class)
w_built = {gname: x_class[gname] / (x_max[gname] + 1.0) for gname in x_class}   # brain_expression_weights.py:12-16's form
sh_built = np.array([w_built["A"], w_built["B"]]); sh_built /= sh_built.sum()
sh_ncpm = np.array([x_class["A"], x_class["B"]]); sh_ncpm /= sh_ncpm.sum()
print(f"isozymes A, B at 40 and 5 nCPM in class k (each gene's top class): shares from the as-built relative weights "
      f"{np.round(sh_built, 3)}, from nCPM within the class {np.round(sh_ncpm, 3)}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G5 pools: lambda, and the two relation gains it ties")
# balance at pool M: production flux p = (1 - lambda) consumers c + lambda sink; linearised: y_M = (y_p - (1 - lambda) y_c)/lambda
for lam in [0.05, 0.3, 0.8]:
    gp, gd = 1 / lam, (1 - lam) / lam
    print(f"lambda {lam:.2f}: product_of weight {gp:8.4f}, depletion weight {gd:8.4f}, difference {gp - gd:.12f}")
# a balance needs gp - gd = 1: untied per-relation gains break it
yp, yc = 0.4, -0.2
lam = 0.3
yM_true = (yp - (1 - lam) * yc) / lam
gp, gd = 1 / lam + 0.5, (1 - lam) / lam   # an untied fit
print(f"y_p {yp}, y_c {yc}, lambda {lam}: balance {yM_true:.4f}; untied gains (gp + 0.5) give {gp*yp - gd*yc:.4f}")
# exact nonlinear balance check at the linear sink: production (1 + y_p) = (1 - lambda)(1 + y_c) + lambda (1 + y_M)
print(f"exact balance residual with tied weights: {(1+yp) - ((1-lam)*(1+yc) + lam*(1+yM_true)):.2e}")
# a sigmoid lambda never reaches the balance lambda = 0
for l in [-5.0, -15.0, -30.0]:
    lam = 1 / (1 + np.exp(-l))
    print(f"lambda = sigmoid({l}) = {lam:.3e}: product_of weight 1/lambda = {1/lam:.3e}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G6 VM_c: per-pore conductance shares that sum to the ion's conductance")
s_K = (1 + 0.273) / 2   # the share implied by the prior report's Z2c denominator of -0.273 for two K+ pores at full weight
print(f"s_K implied by Z2c's -0.273: {s_K:.4f}")
print(f"as built (each of n K+ pores carries the whole K+ conductance), two blocked: denominator 1 - 2 s_K = {1 - 2*s_K:+.4f}")
for n in [2, 3, 5]:
    pi = np.full(n, 1 / n)
    print(f"  n = {n} pores, shares from one group logit (equal): two blocked: 1 - s_K (pi1 + pi2) = {1 - s_K*(pi[0]+pi[1]):+.4f}; all blocked: {1 - s_K*pi.sum():+.4f}")
# a gain g scaling every pore's conductance with the resting total kept at 1
sum_s = 1.0
for g in [0.8, 1.0, 1.2]:
    print(f"  gain {g} on every pore's conductance, every pore blocked, pores hold all the resting conductance: denominator 1 - g = {1 - g*sum_s:+.2f}")

# G6b the parallel-conductance law against the exact conductance-weighted mean, and a gain on it
gk = np.array([6.0, 0.5, 1.5, 2.0])          # resting conductances of three pores and a leak (test values)
Ek = np.array([-95.0, 60.0, -84.0, -60.0])   # reversal potentials (test values, mV)
V0 = (gk * Ek).sum() / gk.sum()
W = gk * (Ek - V0) / gk.sum()
sv = gk / gk.sum()
print(f"G6b V0 {V0:.4f} mV; W {np.round(W, 4)}; s = W/(E - V0) {np.round(W/(Ek - V0), 4)} = g/g_tot {np.round(sv, 4)}")
worst = 0.0
for trial in range(2000):
    x = rng.uniform(-1, 2, 4); x[3] = 0.0      # the leak does not move
    exact = (gk * (1 + x) * Ek).sum() / (gk * (1 + x)).sum() - V0
    law = (W * x).sum() / (1 + (sv * x).sum())
    worst = max(worst, abs(exact - law))
print(f"G6b law against the exact mean, 2,000 random pore changes: max |diff| {worst:.2e} mV")
for g in [0.8, 1.2]:
    x = np.array([-1.0, 0.0, 0.0, 0.0])
    exact = (gk * (1 + x) * Ek).sum() / (gk * (1 + x)).sum() - V0
    law_g = (g * W * x).sum() / (1 + (g * sv * x).sum())
    slope = g * W[0]
    print(f"G6b gain {g} on the pores' conductances, pore 0 blocked: {law_g:+.4f} mV against {exact:+.4f} (gain 1); slope at rest g W_0 = {slope:+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G7 reversible reaction, one-site law: (rho, theta_S, theta_P) against the two slopes the relation gains set")
def rev(xS, xP, rho, tS, tP):
    return ((1 + xS) - rho * (1 + xP)) / (1 - rho) / (1 + tS * xS + tP * xP)


rho, tS, tP = 0.4, 0.2, 0.1
WS = 1 / (1 - rho) - tS
WP = -rho / (1 - rho) - tP
print(f"rho {rho}, theta_S {tS}, theta_P {tP}: W_S {WS:.6f} (numeric {num_d(lambda x: rev(x, 0, rho, tS, tP)):.6f}), "
      f"W_P {WP:.6f} (numeric {num_d(lambda x: rev(0, x, rho, tS, tP)):.6f}); W_S + W_P = {WS+WP:.6f} = 1 - theta_S - theta_P")
Jr = np.array([[1 / (1 - rho) ** 2, -1, 0], [-1 / (1 - rho) ** 2, 0, -1]])
print(f"rank of d(W_S, W_P)/d(rho, theta_S, theta_P): {np.linalg.matrix_rank(Jr)} of 3; null direction {np.round(np.linalg.svd(Jr)[2][-1], 4)}")
# two parameter sets with the same slopes at rest
rho2 = 0.35   # chosen inside the admissible set (theta_S, theta_P >= 0); 0.5 gives theta_P < 0
tS2 = 1 / (1 - rho2) - WS
tP2 = -rho2 / (1 - rho2) - WP
print(f"second set with the same slopes: rho {rho2}, theta_S {tS2:.4f}, theta_P {tP2:.4f} "
      f"(admissible: {0 <= tS2 and 0 <= tP2 and tS2 + tP2 < 1})")
for xS, xP in [(-0.5, 0.0), (0.0, 1.0), (1.0, 1.0), (-0.9, 0.5)]:
    print(f"  xS {xS:+.1f} xP {xP:+.1f}: set 1 {rev(xS, xP, rho, tS, tP)-1:+.5f}, set 2 {rev(xS, xP, rho2, tS2, tP2)-1:+.5f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G8 cyclase ROUTES: pi_s is the slope of both stimulating edges at rest")
def cyc(mGs, mbg, other=0.0, pis=0.3):
    return (1 - pis) * (1 + other) + pis * (1 + mGs) * (1 + mbg) - 1


for pis in [0.3, 0.7]:
    print(f"pi_s {pis}: d/dm_Gs {num_d(lambda x: cyc(x, 0.0, pis=pis)):.6f}, d/dm_bg {num_d(lambda x: cyc(0.0, x, pis=pis)):.6f}, "
          f"cross term at (0.5, 0.5) {cyc(0.5, 0.5, pis=pis) - cyc(0.5, 0, pis=pis) - cyc(0, 0.5, pis=pis):.6f} (pi_s m m = {pis*0.25:.6f})")
print("so one learned pi_s ties the two relations' slopes: two free per-relation gains on those edges are one too many")

# ---------------------------------------------------------------------------------------------------------------
hdr("G9 Hill coefficient against a gain as an exponent")
def hill_ratio(x, n, th0):
    q = (1 + x) ** n
    return q / (1 + th0 * (q - 1))


th0 = 0.5
for g, n in [(2.0, 1.0), (1.0, 2.0)]:
    Fh = lambda x, g=g, n=n: hill_ratio(x, n, th0) ** g
    print(f"g {g}, n {n}, theta0 {th0}: slope at rest {num_d(Fh):.6f} (g n (1 - theta0) = {g*n*(1-th0):.6f}); "
          f"values at x = -0.5, 1, 3: {np.round([Fh(-0.5), Fh(1.0), Fh(3.0)], 5)}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G10 the seed's entry gain")
occ, ge = 0.9, 1.3
print(f"occupancy {occ}, entry gain {ge}: multiplier 1 - g u = {1 - ge*occ:+.4f}; exponent (1 - u)^g = {(1 - occ)**ge:+.4f}; "
      f"as sourced (g = 1) {(1 - occ):+.4f}")
print(f"slope at rest of (1 + u)^g: {num_d(lambda u: (1 + u) ** ge):.6f} (= g); so g and a common scale on the occupancies are one parameter at rest")

# ---------------------------------------------------------------------------------------------------------------
hdr("G11 operator categories: which perturbations tell them apart")
def all_of_min(ms):
    return np.min(1 + np.asarray(ms)) - 1


def all_of_prod(ms):
    return np.prod(1 + np.asarray(ms)) - 1


def routes_equal(ms):
    return np.mean(1 + np.asarray(ms)) - 1


def sum_form(ms):
    return np.sum(ms)


for ms in [[-1.0, 0, 0], [-0.4, 0, 0], [0.5, 0, 0], [-0.4, -0.4, 0], [-0.5, 0.5, 0], [-1.0, 0.8, 0]]:
    print(f"members {ms}: min {all_of_min(ms):+.4f}, product {all_of_prod(ms):+.4f}, OR (equal routes) {routes_equal(ms):+.4f}, sum {sum_form(ms):+.4f}")
print("one moving member: min = product = sum (all equal the member's change); OR differs (1/k of it).")
print("min and product differ only when two or more members move; AND and OR differ at one member.")
# one site against independent sites, two ligands (S18-style test values)
o1, o2 = 0.9, 0.8
indep = 1 - (1 - o1) * (1 - o2)
# one site: two competitors for one site, each at the concentration that gives o alone: occupancy of either
a1, a2 = o1 / (1 - o1), o2 / (1 - o2)
onesite = (a1 + a2) / (1 + a1 + a2)
print(f"two ligands at occupancies {o1}, {o2} alone: independent sites {indep:.4f}, one site {onesite:.4f}; "
      f"one ligand alone: both {o1:.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("G12 group sizes on a scratch build (illustration only; not the v5 graph and not the as-decided graph)")
try:
    import pandas as pd
    gdir = sys.argv[1] if len(sys.argv) > 1 else None
    if gdir:
        nodes = pd.read_parquet(gdir + "/nodes.parquet")
        edges = pd.read_parquet(gdir + "/edges.parquet")
        kind = dict(zip(nodes.node_id, nodes.node_type))
        edges = edges.assign(src_kind=edges.source_id.map(kind), tgt_kind=edges.target_id.map(kind))
        print(f"graph directory {gdir}: {len(nodes)} nodes, {len(edges)} edges; node types {sorted(nodes.node_type.unique())}")
        print(f"groups by relation: {edges.relation_type.nunique()}; by (relation, target kind): "
              f"{edges.groupby(['relation_type', 'tgt_kind']).ngroups}; by (source kind, relation, target kind): "
              f"{edges.groupby(['src_kind', 'relation_type', 'tgt_kind']).ngroups}")
        tab = edges.groupby(['src_kind', 'relation_type', 'tgt_kind']).size().sort_values(ascending=False)
        print(tab.to_string())
        # reactions with several catalysts: all of one relation, so a per-relation logit gives equal shares
        cat = edges[edges.relation_type == "catalyzed_by"]
        per_reaction = cat.groupby('target_id').size()
        print(f"catalyzed_by in-degree per target: share with 2 or more {np.mean(per_reaction.values >= 2):.3f}; max {per_reaction.max()}")
        if "stoichiometric_coefficient" in edges.columns:
            sc = edges.stoichiometric_coefficient.dropna()
            print(f"edges with a stoichiometric coefficient: {len(sc)}; share not 1: {np.mean(sc.values != 1.0):.3f}")
        if "weight" in edges.columns:
            wv = edges["weight"].fillna(1.0)
            print(f"edges with weight not 1: {int((wv != 1.0).sum())}")
except Exception as exc:  # a missing scratch build is not a failure of the derivations above
    print(f"G12 not run: {exc!r}")

print("\nall checks ran")
