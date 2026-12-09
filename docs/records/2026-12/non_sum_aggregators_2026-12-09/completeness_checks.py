"""Completeness checks X1-X14 for completeness.md (aggregators_1209). Derived here; every number is a test value, not
physiology. Run with:  python -I -B completeness_checks.py  (no bytecode is written into the read-only worktree).
X5 and X6 call the repository's own exposure-ramp prototype and root-finder at 666599cc, imported from the worktree.
"""
import sys

import numpy as np
from scipy.optimize import brentq, fsolve

WORKTREE = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208"
sys.path.insert(0, WORKTREE)
np.set_printoptions(precision=4, suppress=True)


def hdr(text):
    print("\n=== " + text)


def f(x, e):
    """9.81 note (2)'s Michaelis-Menten edge map in fractional units, f(-1) = -1, slope e at rest."""
    return e * x / (1.0 + (1.0 - e) * x)


def hill(x, n, theta):
    """A Hill factor in fractional units: occupancy (1+x)^n/(K^n+(1+x)^n) over its resting value theta = 1/(1+K^n)."""
    Kn = (1.0 - theta) / theta
    occ = (1.0 + x) ** n / (Kn + (1.0 + x) ** n)
    return occ / theta - 1.0


# ---------------------------------------------------------------------------------------------------------------
hdr("X1 group-level floor and where a shared gain sits in a factor")
# (a) two SUM groups whose inhibitors drive them below zero (w = -1, fallback e = 0.8, inhibitor source at +4)
m = -1.0 * f(4.0, 0.8)
group = 1.0 + m
print(f"(a) inhibitory message w f_e(4), w=-1, e=0.8: {m:.4f}; group 1 + m = {group:.4f} (below zero activity)")
for k in (1, 2, 3):
    y = group ** k - 1.0
    print(f"    {k} such group(s) in one product: y = {y:+.4f}; node floor max(y,-1) = {max(y, -1.0):+.4f}; "
          f"group floor max(A,0) first gives {max(group, 0.0) ** k - 1.0:+.4f}")
# (b) a learned shared gain g on factor edges at a complete loss of the source (x = -1), three placements
for g in (1.5,):
    for e in (1.0, 0.5):
        mult = 1.0 + g * f(-1.0, e)                    # gain multiplies the message (item 42 (1)'s place)
        inside = 1.0 + f(g * -1.0, e) if e < 1 / g + 1e-12 or True else float("nan")  # gain inside the map
        expo = (1.0 + f(-1.0, e)) ** g                 # gain as an exponent (math M17)
        print(f"(b) g={g}, e={e}: factor with g as multiplier {mult:+.4f}, inside the map {inside:+.4f}, "
              f"as exponent {expo:+.4f}")
    two = (1.0 + g * f(-1.0, 1.0)) ** 2 - 1.0
    three = (1.0 + g * f(-1.0, 1.0)) ** 3 - 1.0
    print(f"    two factors at complete loss, g={g} as multiplier: y = {two:+.4f}; three: {three:+.4f} "
          f"(node floor gives {max(three, -1):+.4f}); one alone: {(1 + g * -1.0) - 1:+.4f}")
# (b') seed as a factor with a learned entry gain or input weight above 1/occupancy
occ, g_entry = 0.9, 1.3
u = -occ * g_entry
print(f"(b') seed factor 1 + g u with occupancy {occ}, entry gain {g_entry}: {1 + u:+.4f}; "
      f"times a second factor at -0.5 (factor 0.5): y = {(1 + u) * 0.5 - 1:+.4f}; "
      f"times a lost factor (-0.17 x 0 ... ) see (b)")
# (c) voltage_gates linear message in mV inside a regulation group (weight 1, shared gain per mV)
for gain_per_mV in (0.02, 0.05):
    for dV in (-10.0, -25.0, -60.0):
        print(f"(c) voltage_gates gain {gain_per_mV}/mV, dV = {dV:+.0f} mV: regulation group 1 + g dV = "
              f"{1 + gain_per_mV * dV:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X2 Hill factors: log-slope, recovery of the constant from W, per-node n, inhibitors steeper than -1")
for n, theta in [(1, 0.2), (2, 0.2), (2, 0.5), (3, 0.2)]:
    xs = np.linspace(-0.999, 20, 200001)
    yv = hill(xs, n, theta)
    logslope = np.gradient(np.log1p(yv), np.log1p(xs))
    slope0 = (hill(1e-7, n, theta) - hill(-1e-7, n, theta)) / 2e-7
    print(f"Hill n={n}, theta={theta}: slope at rest {slope0:.4f} (n(1-theta) = {n * (1 - theta):.4f}); "
          f"largest log-slope {logslope.max():.4f}; f(-1) = {hill(-1.0, n, theta):+.4f}; "
          f"ceiling {1 / theta - 1:.3f}")
# best Michaelis-Menten factor for a Hill (n = 2, theta = 0.2) factor, over x in [-1, 3]
xs = np.linspace(-1, 3, 4001)
target = hill(xs, 2, 0.2)
best = min(((np.abs(f(xs, e) - target).max(), e) for e in np.linspace(0.01, 1.0, 991)))
print(f"best MM factor (e in (0,1]) for Hill n=2, theta=0.2 on [-1,3]: e = {best[1]:.3f}, largest error {best[0]:.4f}; "
      f"the Hill slope at rest 1.6 lies outside MM's (0,1]")
# two regulators of one node with different cooperativity, one per-node n
for n_node in (1.0, 1.5, 2.0):
    errs = []
    for n_true in (1.0, 2.0):
        theta = 0.3
        W = n_true * (1 - theta)
        theta_node = 1 - W / n_node  # recovered from W with the node's n
        if not 0 < theta_node < 1:
            errs.append(float("nan"))
            continue
        errs.append(np.abs(hill(xs, n_node, theta_node) - hill(xs, n_true, theta)).max())
    print(f"one per-node n = {n_node}: largest error on the n=1 edge {errs[0]:.4f}, on the n=2 edge {errs[1]:.4f} "
          f"(theta recovered from W = n_true (1 - theta), resting theta 0.3; nan = no admissible theta)")
# inhibitory MM factor 1/(1 + theta x) with W = -theta: a sourced W below -1 puts the pole inside the domain
for W in (-0.5, -0.9, -1.5):
    th = -W
    pole = -1.0 / th
    print(f"inhibitor factor 1/(1 + theta x), theta = -W = {th}: pole at x = {pole:+.4f} "
          f"({'inside' if pole > -1 else 'outside'} the domain x >= -1); factor at x = -0.6: {1 / (1 + th * -0.6):+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X3 the bottleneck b inside the loop against S2's exact -1 under the rule")
# reaction R = catalyst factor (seed -1) x substrate factor; substrate pool S with sink share lam outside the graph:
# 1 + y_S = (1 + y_P) / (lam + (1 - lam)(1 + y_R)), production y_P = 0 (row 10 at lam > 0)
lam, eS, b = 0.3, 0.9, 0.4


def solve_S2(placement):
    def resid(v):
        yR, yS = v
        mS = f(yS, eS)
        if placement == "none":
            R = (1 + -1.0) * (1 + mS) - 1
        elif placement == "b times node deviation":
            R = b * ((1 + -1.0) * (1 + mS) - 1)
        elif placement == "b on every message":
            R = (1 + b * -1.0) * (1 + b * mS) - 1
        elif placement == "b on the seed only":
            R = (1 + b * -1.0) * (1 + mS) - 1
        elif placement == "b on the activity, (1+y)=b*prod+(1-b)":
            R = b * ((1 - 1.0) * (1 + mS)) + (1 - b) - 1
        S = 1.0 / (lam + (1 - lam) * (1 + yR)) - 1
        return [R - yR, S - yS]
    return fsolve(resid, [-0.5, 0.5], xtol=1e-13)


for placement in ("none", "b times node deviation", "b on every message", "b on the seed only",
                  "b on the activity, (1+y)=b*prod+(1-b)"):
    yR, yS = solve_S2(placement)
    print(f"b = {b}, {placement:40s}: reaction {yR:+.4f}, substrate {yS:+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X4 a rising factor pushes a three-node negative ring past the oscillation threshold (FM4's unrun counterpart)")
theta, a, bb = 0.75, 2.83, 2.83   # loop slope at rest -theta a bb = -6.01: stable at equal rates (threshold 8)


def ring(y, uA, form):
    y1, y2, y3 = y
    inh = 1.0 / (1.0 + theta * y3)        # inhibitory factor, slope -theta at rest
    act = 1.0 + f(uA, 0.5)                # the node's other factor, held
    if form == "product":
        n1 = act * inh - 1.0
    else:                                 # the decided sum of the same edge maps
        n1 = (act - 1.0) + (inh - 1.0)
    return np.array([n1, a * y1, bb * y2])


def jac(fun, y, *args):
    J = np.zeros((3, 3))
    for j in range(3):
        h = np.eye(3)[j] * 1e-7
        J[:, j] = (fun(y + h, *args) - fun(y - h, *args)) / 2e-7
    return J


for form in ("product", "sum"):
    for uA in (0.0, 0.3, 0.6, 1.0, 2.0):
        y = fsolve(lambda v: ring(v, uA, form) - v, np.zeros(3), xtol=1e-13)
        ev = np.linalg.eigvals(jac(ring, y, uA, form) - np.eye(3))
        print(f"{form:7s} u_A={uA:3.1f}: fixed point {y}, residual {np.abs(ring(y, uA, form) - y).max():.1e}, "
              f"largest real part of J - I {ev.real.max():+.4f} ({'oscillates' if ev.real.max() > 0 else 'stable'})")

# ---------------------------------------------------------------------------------------------------------------
hdr("X5 the repository's exposure-ramp prototype (ER, item 40) on product rounds")
import torch  # noqa: E402

from mechanistic_pathway_learning.models.exposure_ramp import (  # noqa: E402
    ExposureRampSettings, exposure_fractions, run_exposure_ramp)

torch.set_default_dtype(torch.float64)
settings = ExposureRampSettings(step_size=1.0, anderson_memory=5, anderson_regularization=1e-10, settle_tolerance=1e-10,
                                anderson_iteration_cap=200, relaxation_iteration_cap=3000, stability_probe_steps=20,
                                state_match_tolerance=1e-6, cycle_tolerance=1e-6, cycle_iteration_cap=3000,
                                adjoint_tolerance=1e-10, adjoint_iteration_cap=500, warm_start_after_oscillation="cycle_centre")


def tf(x, e):
    return e * x / (1.0 + (1.0 - e) * x)


# (a) FM4's loop: v = (1 + g P)(1 + f(u_A)) - 1, P = v (sink outside the graph), g = 0.8; floor as a clip
g4 = 0.8


def loop_product(h, u):
    v = (1 + g4 * h[0:1]) * (1 + tf(u[0:1], 0.5)) - 1
    return torch.clamp(v, min=-1.0)


def loop_sum(h, u):
    v = g4 * h[0:1] + tf(u[0:1], 0.5)
    return torch.clamp(v, min=-1.0)


for name, fmap in (("product", loop_product), ("decided sum", loop_sum)):
    ramp = run_exposure_ramp(fmap, torch.zeros(1), torch.tensor([1.0]), exposure_fractions(10, False), settings)
    kinds = [lv.kind[0] for lv in ramp.levels[1:]]
    states = [float(lv.state[0]) for lv in ramp.levels[1:]]
    print(f"(a) {name:11s}: levels' kinds {''.join(kinds)} (s settled, o oscillating, u unresolved); "
          f"states {np.round(states, 3)}; unresolved levels {ramp.unresolved_levels}")


# (b) M10's network, node 1 requires nodes 2 and 3, both require node 1, e = 0.5; a loss ramp on node 2 to -0.95
def m10(h, u):
    y1, y2, y3 = h[0:1], h[1:2], h[2:3]
    return torch.cat([(1 + tf(y2, 0.5)) * (1 + tf(y3, 0.5)) - 1,
                      (1 + u[1:2]) * (1 + tf(y1, 0.5)) - 1,
                      (1 + u[2:3]) * (1 + tf(y1, 0.5)) - 1])


def m10_sum(h, u):  # the decided sum of the same maps, w = 1 (FM3's like-for-like comparator), floor as a clip
    y1, y2, y3 = h[0:1], h[1:2], h[2:3]
    out = torch.cat([tf(y2, 0.5) + tf(y3, 0.5), u[1:2] + tf(y1, 0.5), u[2:3] + tf(y1, 0.5)])
    return torch.clamp(out, min=-1.0)


for full in (-0.6, -0.95):
    for name, fmap in (("product", m10), ("sum + clip", m10_sum)):
        ramp = run_exposure_ramp(fmap, torch.zeros(3), torch.tensor([0.0, full, 0.0]), exposure_fractions(10, False), settings)
        out = []
        for lv in ramp.levels[1:]:
            out.append(f"{lv.exposure_fraction:.1f}:{lv.kind[0]}{'F' if lv.fold_jump else ''}{float(lv.state[0]):+.3f}")
        print(f"(b) u2 full {full:+.2f}, {name:10s}: node 1 by level (F = fold flagged): " + " ".join(out))

# ---------------------------------------------------------------------------------------------------------------
hdr("X6 the repository's root-finder (RF anderson_by_column) leaving the domain y >= -1")
from mechanistic_pathway_learning.models.root_finder import anderson_by_column, settled_by_node  # noqa: E402

lam6, e6 = 0.05, 0.9
seen = {}


def s2_round(h):
    """S2 under the rule: reaction = catalyst factor (seed u_E) x substrate factor; substrate pool with sink share lam.
    The map is applied as written: an iterate below -1 is passed through, as anderson_by_column does."""
    yR, yS = h[0], h[1]
    R = (1 + seen["uE"]) * (1 + tf(yS, e6)) - 1
    S = 1.0 / (lam6 + (1 - lam6) * (1 + yR)) - 1
    seen["min"] = min(seen["min"], float(h.min()))
    return torch.stack([R, S])


for uE in (-0.9, -0.97, -0.995):
    for memory in (0, 5):
        seen.update(uE=uE, min=0.0)
        sol = anderson_by_column(lambda h: s2_round(h.squeeze(1)).unsqueeze(1), torch.zeros(2, 1), column_dim=1,
                                 memory=memory, regularization=1e-12,
                                 column_settled=lambda x, v: settled_by_node(x, v, 1e-12, 1e-12, 1), iteration_cap=400)
        st = sol.state.squeeze(1)
        print(f"u_E={uE:+.3f} memory={memory}: settled {bool(sol.settled.all())} after {sol.map_evaluations} evaluations; "
              f"state ({float(st[0]):+.5f}, {float(st[1]):+.4f}); lowest entry of any iterate {seen['min']:+.4f}"
              f"{'  <- below the floor' if seen['min'] < -1 else ''}; finite {bool(torch.isfinite(st).all())}")


# the log-coordinate balance node (row 10 at lambda = 0) under Anderson mixing: z <- z + log P - log C
def balance_round(h, cap):
    """One consumer at Michaelis-Menten e = 0.5 on the pool, production +0.6 held: z <- z + log(1.6) - log(1 + f(y_M))."""
    yM = h[0]
    C = 1 + tf(yM, 0.5)
    seen["min"] = min(seen["min"], float(C))
    znew = torch.log1p(yM) + np.log(1.6) - torch.log(C)
    return torch.expm1(znew).unsqueeze(0)


for memory in (0, 5):
    seen.update(min=1.0)
    sol = anderson_by_column(lambda h: balance_round(h.squeeze(1), None).unsqueeze(1), torch.zeros(1, 1), column_dim=1,
                             memory=memory, regularization=1e-12,
                             column_settled=lambda x, v: settled_by_node(x, v, 1e-12, 1e-12, 1), iteration_cap=400)
    st = float(sol.state.squeeze())
    print(f"balance, production +0.6, one consumer e=0.5, memory={memory}: settled {bool(sol.settled.all())} after "
          f"{sol.map_evaluations}; state {st:+.6f} (exact {(0.6 / (0.5 - 0.5 * 0.6)):+.6f}); smallest consumer factor "
          f"seen {seen['min']:+.4f}; finite {np.isfinite(st)}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X7 multiplicities: the ligand read twice at RCPT_, and binds 2-cycles under amount x activity")
for l in (-0.5, 1.0):
    once = l
    twice = (1 + l) * (1 + l) - 1
    print(f"(a) ligand change {l:+.1f} with e = 1: protein (row 5) = {once:+.3f}; RCPT_ = protein factor x ligand factor "
          f"(row 8) = {twice:+.3f}, against {once:+.3f} with the ligand read once")
gb = 0.9
for e in (1.0, 0.5):
    for amt in (0.0, 0.10, 0.12):
        def pair(v):
            yA, yB = v
            return [(1 + amt) * (1 + gb * f(yB, e)) - 1 - yA, (1 + amt) * (1 + gb * f(yA, e)) - 1 - yB]
        # iterate the round from rest (the branch from rest)
        y = np.zeros(2)
        diverged = False
        for it in range(20000):
            ynew = np.array([(1 + amt) * (1 + gb * f(y[1], e)) - 1, (1 + amt) * (1 + gb * f(y[0], e)) - 1])
            ynew = np.maximum(ynew, -1.0)
            if np.abs(ynew).max() > 1e8:
                diverged = True
                break
            if np.abs(ynew - y).max() < 1e-13:
                y = ynew
                break
            y = ynew
        gain = (1 + amt) * gb * e
        print(f"(b) binds pair, gain {gb}, e = {e}, both amounts +{amt:.2f}: loop gain at rest (1+a)^2 (g e)^2 = "
              f"{gain ** 2:.4f}; {'no fixed point (passes 1e8 at round ' + str(it) + ')' if diverged else 'settles at ' + str(np.round(y, 4))}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X8 a shared extracellular pool that is a balance (lambda = 0): pooled balance against per-class copies and a mean")
pA, pB, cA, cB = 0.9, 0.1, 0.1, 0.9   # production and consumption shares by class, linear consumers
qA = -0.5                              # class A's production halved
pooled = (pA * (1 + qA) + pB) / (cA + cB) - 1
print(f"pooled balance (one node): {pooled:+.4f}")
print(f"per-class copies: class A's copy has production {pA} and consumption {cA} at rest, so it is not at rest "
      f"(net {pA - cA:+.2f}); class B's net {pB - cB:+.2f}. A per-class balance has no rest state unless each class "
      f"balances on its own; with equal shares the mean of per-class balances gives {((1 + qA) - 1 + 0) / 2:+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X9 a maximum for any-member sets (SS:369): first order at rest, against SUM and ROUTES")


def dmax(d):
    return max(1 + d[0], 1 + d[1]) - 1


for d in ((-1.0, 0.0), (0.0, -1.0), (-0.5, -0.5), (0.5, 0.0), (-1.0, -1.0)):
    t = 1e-6
    lin = (dmax((t * d[0], t * d[1]))) / t
    print(f"members {d}: max {dmax(d):+.3f}; directional derivative at rest {lin:+.3f}; decided share sum (1/2 each) "
          f"{(d[0] + d[1]) / 2:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X10 a complex target's magnitude spread over k subunits (MDT:30-31) under ALL-OF")
for k in (1, 2, 3, 5, 8):
    seed = -1.0 / k
    print(f"k = {k}: each subunit seeded {seed:+.3f}; complex under SUM (shares 1/k) {seed:+.3f}, ALL-OF min {seed:+.3f}, "
          f"ALL-OF product {(1 + seed) ** k - 1:+.4f}; one subunit seeded -1 instead: min/product -1.000, SUM {-1 / k:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X11 store content counted twice: row 2's substrate factor and 9.75's multiplier both on")
for xs_ in (-0.5, 0.5):
    for e in (1.0, 0.7):
        s = 1.0
        row2 = 1 + f(xs_, e)
        mult = max(0.0, 1 + s * xs_)
        print(f"store {xs_:+.1f}, e={e}: release factor from row 2 {row2:.3f}; with 9.75's w = max(0, 1 + s x), s=1, "
              f"also applied: {row2 * mult:.3f} (store change read twice)")

# ---------------------------------------------------------------------------------------------------------------
hdr("X12 the combined-perturbation test cases under seed factors (tests/test_combined_perturbations.py:102-113)")
for name, parts in (("opposite", (1.0, -0.25)), ("cancelling", (1.0, -1.0)), ("both inhibit", (-0.5, -0.25))):
    s = sum(parts)
    prod = (1 + parts[0]) * (1 + parts[1]) - 1
    print(f"{name:12s} parts {parts}: summed seed (built and tested) {s:+.3f}; factor form {prod:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X13 a non-monotone factor in a loop: the pH gate as a factor on a proton-producing reaction")
width = 0.5
for offset in (0.0, 0.3):                    # resting pH below the gated protein's optimum by `offset` units


    def w(pH_shift):                         # activity at the optimum = 1; pH0 = optimum - offset
        return np.exp(-((pH_shift - offset) / width) ** 2)
    w0 = w(0.0)
    c = 3.0                                  # proton node rises c times the reaction's fractional flux change


    def loop(v, u):
        yH = max(c * v, -0.999999)
        dpH = -np.log10(1 + yH)
        return (1 + u) * w(dpH) / w0 - 1 - v

    for u in (-0.4, 0.4, 1.0):
        grid = np.linspace(-0.3333, 5, 40001)
        vals = np.array([loop(v, u) for v in grid])
        roots = [brentq(loop, grid[i], grid[i + 1], args=(u,)) for i in range(len(grid) - 1) if vals[i] * vals[i + 1] < 0]
        slopes = []
        for r in roots:
            hh = 1e-6
            slopes.append((loop(r + hh, u) - loop(r - hh, u)) / (2 * hh) + 1)
        print(f"pH offset {offset}, u {u:+.1f}: fixed points {np.round(roots, 4)}; loop slope there {np.round(slopes, 3)}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X14 under strict reading (ii) with the held weights (w = 1), a factor's slope at rest is its relation's e")
for e_rel in (0.3, 0.7):
    W_edges = [w_ * e_rel for w_ in (1.0, 1.0, 1.0)]
    print(f"relation fallback e = {e_rel}: every factor edge of that relation has slope at rest W = w e = {W_edges}; "
          f"FM8's e := W then returns e = {e_rel} for each, so no per-edge elasticity enters")
# ---------------------------------------------------------------------------------------------------------------
hdr("X4b the same ring with a linear inhibitory factor (e = 1 on the inhibitory edge), and item 40's ramp on it")


def ring_lin(y, uA, form):
    y1, y2, y3 = y
    inh = max(1.0 - theta * y3, 0.0)        # a linear factor, with a group floor at zero
    act = 1.0 + f(uA, 0.5)
    n1 = act * inh - 1.0 if form == "product" else (act - 1.0) + (inh - 1.0)
    return np.array([n1, a * y1, bb * y2])


for form in ("product", "sum"):
    for uA in (0.0, 0.3, 0.6, 1.0):
        y = fsolve(lambda v: ring_lin(v, uA, form) - v, np.zeros(3), xtol=1e-13)
        ev = np.linalg.eigvals(jac(ring_lin, y, uA, form) - np.eye(3))
        Fv = f(uA, 0.5)
        print(f"{form:7s} u_A={uA:3.1f} (factor 1 + F = {1 + Fv:.3f}): fixed point {y}, largest real part of J - I "
              f"{ev.real.max():+.4f} ({'oscillates' if ev.real.max() > 0 else 'stable'}); loop slope "
              f"{(-theta * a * bb * (1 + Fv)) if form == 'product' else -theta * a * bb:+.3f}")


def ring_lin_torch(h, u):
    inh = torch.clamp(1.0 - theta * h[2:3], min=0.0)
    n1 = (1.0 + tf(u[0:1], 0.5)) * inh - 1.0
    return torch.clamp(torch.cat([n1, a * h[0:1], bb * h[1:2]]), min=-1.0)


try:
    run_exposure_ramp(ring_lin_torch, torch.zeros(3), torch.tensor([1.0]), exposure_fractions(10, False), settings)
except ValueError as err:
    print(f"ER with step_size 1 (the undamped round): refused at rest: {err}")
import dataclasses  # noqa: E402

settings_flow = dataclasses.replace(settings, step_size=0.05, settle_tolerance=1e-9, anderson_iteration_cap=2000,
                                    relaxation_iteration_cap=150000, cycle_iteration_cap=150000, stability_probe_steps=400,
                                    cycle_tolerance=1e-5)
ramp = run_exposure_ramp(ring_lin_torch, torch.zeros(3), torch.tensor([2.0]), exposure_fractions(10, False), settings_flow)
print("ER ramp, step_size 0.05 (near the flow), u_A 0 -> 2.0 on the product ring: " + " ".join(
    f"{lv.exposure_fraction:.1f}:{lv.kind[0]}{float(lv.state[0]):+.3f}" for lv in ramp.levels[1:]))

for uA in (0.0, 0.6):
    y = fsolve(lambda v: ring_lin(v, uA, "product") - v, np.zeros(3), xtol=1e-13)
    ev = np.linalg.eigvals(jac(ring_lin, y, uA, "product") - np.eye(3))
    mods = {step: np.abs(1 + step * ev).max() for step in (1.0, 0.05, 0.01)}
    print(f"product ring u_A={uA}: eigenvalues of J - I {np.round(ev, 4)}; largest modulus of the relaxation step "
          + ", ".join(f"{k}: {v:.4f}" for k, v in mods.items()) + " (above 1: the relaxation at that step moves away)")

# ---------------------------------------------------------------------------------------------------------------
hdr("X5c M10 as a gene perturbation (item 40: no ramp, the full level solved from rest)")
from mechanistic_pathway_learning.models.exposure_ramp import lifelong_perturbation_fractions  # noqa: E402

for full in (-0.3, -0.4, -0.6, -0.95):
    for name, fmap in (("product", m10), ("sum + clip", m10_sum)):
        ramp = run_exposure_ramp(fmap, torch.zeros(3), torch.tensor([0.0, full, 0.0]), lifelong_perturbation_fractions(), settings)
        lv = ramp.levels[-1]
        print(f"gene loss on node 2's input {full:+.2f}, {name:10s}: {lv.kind}, state {np.round(lv.state.numpy(), 4)}, solver {lv.solver}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X6b a harder case for RF's Anderson mixing: Z4's sum-form pool at lambda = 0.1 (loop slope -29.97)")
lamb, eb6, ypb, yEb = 0.1, 0.2, -0.5, 0.4
A_, D_ = 1 / lamb, (1 - lamb) / lamb


def z4_round(h):
    yM, yc = h[0], h[1]
    seen["min"] = min(seen["min"], float(yM))
    seen["pole"] = seen["pole"] or bool(yM <= -1 / (1 - eb6))
    yc_new = (1 + yEb) * (1 + tf(yM, eb6)) - 1
    yM_new = A_ * ypb - D_ * yc
    return torch.stack([yM_new, yc_new])


for memory in (0, 3, 5, 10):
    seen.update(min=0.0, pole=False)
    sol = anderson_by_column(lambda h: z4_round(h.squeeze(1)).unsqueeze(1), torch.zeros(2, 1), column_dim=1,
                             memory=memory, regularization=1e-12,
                             column_settled=lambda x, v: settled_by_node(x, v, 1e-12, 1e-12, 1), iteration_cap=500)
    st = sol.state.squeeze(1)
    print(f"memory {memory:2d}: settled {bool(sol.settled.all())} after {sol.map_evaluations}; state "
          f"({float(st[0]):+.6f}, {float(st[1]):+.6f}); lowest pool iterate {seen['min']:+.3f}; an iterate at or past "
          f"the map's pole x = -1/(1-e) = {-1 / (1 - eb6):.2f}: {seen['pole']}; finite {bool(torch.isfinite(st).all())}")
exact = brentq(lambda t: (1 - lamb) * (1 + yEb) * (1 + f(t, eb6)) + lamb * (1 + t) - (1 + ypb), -1 + 1e-12, 1e6)


def z4_round_clip(h):  # the same round with 37f (2)'s floor applied as a clip inside the map
    return torch.clamp(z4_round(h), min=-1.0)


for memory in (0, 5):
    seen.update(min=0.0, pole=False)
    sol = anderson_by_column(lambda h: z4_round_clip(h.squeeze(1)).unsqueeze(1), torch.zeros(2, 1), column_dim=1,
                             memory=memory, regularization=1e-12,
                             column_settled=lambda x, v: settled_by_node(x, v, 1e-12, 1e-12, 1), iteration_cap=500)
    st = sol.state.squeeze(1)
    print(f"floor as a clip, memory {memory}: settled {bool(sol.settled.all())} after {sol.map_evaluations}; state "
          f"({float(st[0]):+.6f}, {float(st[1]):+.6f}); lowest iterate {seen['min']:+.3f}")
print(f"exact balance root yM = {exact:+.6f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("X13b the pH factor loop with the proton node moving one for one with the flux (c = 1), and item 40's ramp")
for offset in (0.0, 0.3):
    def wfun(pH_shift, offset=offset):
        return np.exp(-((pH_shift - offset) / width) ** 2)
    w0 = wfun(0.0)

    def loop1(v, u):
        dpH = -np.log10(1 + v)
        return (1 + u) * wfun(dpH) / w0 - 1 - v

    for u in (-0.4, 0.4, 1.0):
        grid = np.linspace(-0.999, 20, 200001)
        vals = np.array([loop1(v, u) for v in grid])
        roots = [brentq(loop1, grid[i], grid[i + 1], args=(u,)) for i in range(len(grid) - 1) if vals[i] * vals[i + 1] < 0]
        slopes = [(loop1(r + 1e-6, u) - loop1(r - 1e-6, u)) / 2e-6 + 1 for r in roots]
        print(f"c = 1, pH offset {offset}, u {u:+.1f}: fixed points {np.round(roots, 4)}; round slope there {np.round(slopes, 3)}")

    def ph_torch(h, u, offset=offset, w0=w0):
        dpH = -torch.log10(torch.clamp(1 + h, min=1e-12))
        return torch.clamp((1 + u) * torch.exp(-((dpH - offset) / width) ** 2) / w0 - 1, min=-1.0)

    try:
        ramp = run_exposure_ramp(ph_torch, torch.zeros(1), torch.tensor([1.0]), exposure_fractions(10, False), settings)
        label = "step 1"
    except ValueError as err:
        print(f"ER with step_size 1, offset {offset}: refused at rest: {err}")
        ramp = run_exposure_ramp(ph_torch, torch.zeros(1), torch.tensor([1.0]), exposure_fractions(10, False), settings_flow)
        label = "step 0.05"
    print(f"ER ramp ({label}) u 0 -> 1, offset {offset}: " + " ".join(
        f"{lv.exposure_fraction:.1f}:{lv.kind[0]}{'F' if lv.fold_jump else ''}{float(lv.state[0]):+.3f}" for lv in ramp.levels[1:]))
print("done")
