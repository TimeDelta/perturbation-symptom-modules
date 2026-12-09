"""Numerical checks for departures.md (derived here; every number is a test value, not physiology).

Run: python3 checks.py > checks_output.txt
The repository is only imported (read-only) for the prototype's Anderson mixing in C9.
"""
import sys
import numpy as np
from scipy.optimize import brentq, fsolve, least_squares
from scipy.integrate import solve_ivp

np.set_printoptions(precision=4, suppress=True)
WT = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208"


def S(x, H=1.0, n=2.0):
    """The exposure-ramp pilot's stand-in saturation (pilot record :45-47): (1 + H)/(1 + H e^{-n x}) - 1.
    S(0) = 0, floor -1, ceiling H, slope at rest n H / (1 + H)."""
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0


def dS(x, H=1.0, n=2.0):
    e = np.exp(-n * x)
    return (1.0 + H) * H * n * e / (1.0 + H * e) ** 2


def header(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


# ---------------------------------------------------------------------------------------------------------------- C1
header("C1. Inputs combine as a sum through a one-argument map: ridge test, and M1 at a knocked-out reaction")
# Ridge test: F(x, y) = N(a x + b y) for some N, a, b implies F_x / F_y = a / b constant wherever F_y != 0.
rng = np.random.default_rng(0)
pts = rng.uniform(-0.9, 2.0, size=(5, 2))
prod = lambda x, y: (1 + x) * (1 + y) - 1          # enzyme x substrate-function, fractional
ratio = lambda x, y: (1 + x) / (1 + y) - 1         # production over consumer capacity, fractional
for name, F, Fx, Fy in [("product (1+x)(1+y)-1", prod, lambda x, y: 1 + y, lambda x, y: 1 + x),
                        ("ratio (1+x)/(1+y)-1", ratio, lambda x, y: 1 / (1 + y), lambda x, y: -(1 + x) / (1 + y) ** 2)]:
    r = [Fx(x, y) / Fy(x, y) for x, y in pts]
    print(f"{name}: F_x/F_y at 5 random points = {np.round(r, 4)} (not constant, so no N(a x + b y) equals it)")
# Additive per-edge maps f1(x) + f2(y) have F_xy = 0; the product has F_xy = 1.
print("product: F_xy = 1 everywhere, so no per-edge sum f1(x) + f2(y) equals it either")

# M1, isolated reaction-substrate pair. Exact (rate = E * gamma(S), complete loss y_E = -1): y_v = -1, y_S = d (linear depletion).
for e, d in [(0.9, 0.9), (0.5, 0.5), (0.9, 0.3)]:
    lin_v, lin_S = -1 / (1 + e * d), d / (1 + e * d)
    # decided form, stand-in S on both nodes, slope 1 at rest (H = 1, n = 2)
    sol = fsolve(lambda h: [h[0] - S(-1 + e * h[1]), h[1] - S(-d * h[0])], [-0.5, 0.5])
    print(f"e={e}, d={d}: exact y_v=-1, y_S={d}; linear sum h_v={lin_v:.4f}, h_S={lin_S:.4f}; "
          f"sum through stand-in S: h_v={sol[0]:.4f}, h_S={sol[1]:.4f}")
# the seed itself through a soft floor: S(-1) with slope 1 at rest
print(f"stand-in S(-1) (H=1, n=2) = {S(-1.0):.4f}; S(-3) = {S(-3.0):.4f}: a soft floor reaches -1 only as the input sum -> -inf")
# secant of a Michaelis-Menten edge at -1 (refute_counter's exact case): f(x) = e x / (1 + (1 - e) x)
for e in [0.1, 0.5, 0.9]:
    f = lambda x: e * x / (1 + (1 - e) * x)
    print(f"MM edge e={e}: f(-1) = {f(-1.0):.6f}, f(f(-1)) = {f(f(-1.0)):.6f}")

# Ceiling that depends on another node: v = E g(S), g saturating with max 1 + H_S over its resting value.
# Fractional headroom of v when E is raised by y_E: (1 + y_E)(1 + H) - 1, not the fixed H.
H = 1.0
for yE in [0.0, 0.5, 1.0]:
    print(f"ceiling of v = E g(S) with g's headroom {H}: true ceiling at y_E={yE}: {(1 + yE) * (1 + H) - 1:.2f}; decided per-node headroom: {H:.2f}")

# ---------------------------------------------------------------------------------------------------------------- C2
header("C2. M5: parallel-conductance potential under a full or partial block (test conductances and potentials)")
g = np.array([1.0, 0.3, 0.1])
E = np.array([-90.0, 50.0, -70.0])
V0 = (g @ E) / g.sum()
gt = g.sum()
print(f"test values g={g}, E={E} mV: V_rest = {V0:.3f} mV")


def exact_dV(k, f):
    gg = g.copy(); gg[k] *= (1 - f)
    return (gg @ E) / gg.sum() - V0


def linear_dV(k, f):
    return -f * g[k] * (E[k] - V0) / gt


for k in range(3):
    ex, li = exact_dV(k, 1.0), linear_dV(k, 1.0)
    print(f"full block of channel {k}: exact dV = {ex:8.3f}, linear conductance edge = {li:8.3f}, ratio = {ex / li:.4f} "
          f"(= g_tot/(g_tot-g_k) = {gt / (gt - g[k]):.4f})")
# two perturbations with the same linear value and different exact values: channel 2 full block, channel 1 partial
target = linear_dV(2, 1.0)
f1 = brentq(lambda f: linear_dV(1, f) - target, 1e-9, 1.0) if np.sign(linear_dV(1, 1.0) - target) != np.sign(linear_dV(1, 1e-9) - target) else None
if f1 is None:
    f0 = brentq(lambda f: linear_dV(0, f) - target, 1e-9, 1.0)
    print(f"channel 2 full block: linear {target:.4f}, exact {exact_dV(2, 1.0):.4f}; channel 0 at block {f0:.4f}: linear {linear_dV(0, f0):.4f}, exact {exact_dV(0, f0):.4f}")
else:
    print(f"channel 2 full block: linear {target:.4f}, exact {exact_dV(2, 1.0):.4f}; channel 1 at block {f1:.4f}: linear {linear_dV(1, f1):.4f}, exact {exact_dV(1, f1):.4f}")
# the reversal-potential route of a fully blocked channel: weight should fall to 0; linearised form keeps g_k/g_tot
print(f"weight on a change of E_0 after a full block of channel 0: exact 0, linearised {g[0] / gt:.4f}; "
      f"weight on E_1 rises from {g[1] / gt:.4f} to {g[1] / (gt - g[0]):.4f}")

# ---------------------------------------------------------------------------------------------------------------- C3
header("C3. Conserved moiety: a two-form cycle A <-> B, A + B = T")
for a in [0.5, 0.8, 0.2]:
    b = 1 - a
    for y1 in [-0.5, -1.0, 1.0]:
        yA = -b * y1 / (1 + b * y1); yB = a * y1 / (1 + b * y1)
        # decided linear G-form with loop gain (1 - eps) both ways (eps -> 0): h_A = -y1/(2 - eps), h_B = +y1/(2 - eps)
        eps = 1e-6
        G = (1 - eps) * np.array([[0, 1.0], [1.0, 0]])
        h = np.linalg.solve(np.eye(2) - G, np.array([-y1, y1]))
        print(f"a={a}, y1={y1:+.1f}: exact (yA, yB) = ({yA:+.4f}, {yB:+.4f}), conserved a*yA+b*yB = {a * yA + b * yB:+.1e}; "
              f"leaky G-form limit (hA, hB) = ({h[0]:+.4f}, {h[1]:+.4f}), a*hA+b*hB = {a * h[0] + b * h[1]:+.4f}")
G1 = np.array([[0, 1.0], [1.0, 0]])
print(f"eigenvalues of the exact cycle's G (equal-rate J_Phi at rest): {np.linalg.eigvals(G1)}; the registered test needs Re < 1 strictly")

# ---------------------------------------------------------------------------------------------------------------- C4
header("C4. Integral control in dh/dt = Phi(h) - h")
J1 = np.array([[0, -1.0], [1.0, 1.0]])  # self-edge form: Phi_x = u - z, Phi_z = z + x
print(f"self-edge form J_Phi eigenvalues {np.linalg.eigvals(J1)} (Re < 1: accepted); needs a self-edge of gain 1 on z")
J2 = np.array([[0, -1.0, 0], [1.0, 0, 1.0], [0, 1.0, 0]])  # (x, z, w): Phi_x = u - z, Phi_z = w + x, Phi_w = z
print(f"two-node integrator (z <-> w loop of gain 1, no self-edge) J_Phi eigenvalues {np.linalg.eigvals(J2)}; "
      f"max Re = {np.linalg.eigvals(J2).real.max():.4f}")
# steady state of the linear two-node version: x = 0 for every u
for u in [0.3, 0.8]:
    A = np.eye(3) - J2
    h = np.linalg.solve(A, np.array([u, 0, 0]))
    print(f"linear two-node integrator, u={u}: steady state (x, z, w) = {h} (perfect adaptation x = 0)")
# with the stand-in saturation (slope 1 at rest) on z and w
for u in [0.3, 0.8]:
    f = lambda h: [h[0] - (u - h[1]), h[1] - S(h[2] + h[0]), h[2] - S(h[1])]
    sol, info, ier, msg = fsolve(f, [0, u, u], full_output=True)
    print(f"saturating integrator nodes, u={u}: steady state (x, z, w) = {sol}, converged={ier == 1}: x != 0, adaptation lost")
# a leaky loop gain 0.99 (gain parameterisation bounded below 1): x = u (1 - L) / (1 - L + 1)?  solve directly
for Lg in [0.9, 0.99]:
    J = np.array([[0, -1.0, 0], [1.0, 0, Lg], [0, Lg, 0]])
    h = np.linalg.solve(np.eye(3) - J, np.array([0.5, 0, 0]))
    print(f"z <-> w loop gain {Lg ** 2:.4f} (each edge {Lg}): x/u = {h[0] / 0.5:.4f}")

# ---------------------------------------------------------------------------------------------------------------- C6
header("C6. The pool: per-lane map then equal mean, against one map of a share-weighted sum")
for s_lanes, shares in [((2.0, 0.0), (0.5, 0.5)), ((2.0, 0.0), (0.9, 0.1)), ((1.0, -1.0), (0.5, 0.5))]:
    s = np.array(s_lanes); w = np.array(shares)
    print(f"lane sums {s}, turnover shares {w}: mean of S over lanes = {S(s).mean():+.4f}; S of equal mean = {S(s.mean()):+.4f}; "
          f"S of share-weighted sum = {S(w @ s * len(s) / len(s)):+.4f}")

# ---------------------------------------------------------------------------------------------------------------- C7
header("C7a. Three-node negative ring: equal-rate bound 8, rates (1, 1, 10) bound 24.2")


def ring_maxre(k, d):
    G = np.zeros((3, 3)); c = k ** (1 / 3)
    G[1, 0] = c; G[2, 1] = c; G[0, 2] = -c
    return np.linalg.eigvals(np.diag(d) @ (G - np.eye(3))).real.max()


for d in [(1, 1, 1), (1, 1, 10)]:
    kc = brentq(lambda k: ring_maxre(k, d), 1.0, 1000.0)
    print(f"rates {d}: critical loop gain {kc:.4f}")

header("C7b. Stable at equal rates, unstable at some positive rates (zero-diagonal W, search)")
rng = np.random.default_rng(1)
found = None
for trial in range(200000):
    W = rng.normal(0, 1.2, size=(3, 3)); np.fill_diagonal(W, 0.0)
    if np.linalg.eigvals(W - np.eye(3)).real.max() >= -0.05:
        continue
    for _ in range(30):
        d = np.exp(rng.uniform(-3, 3, size=3))
        m = np.linalg.eigvals(np.diag(d) @ (W - np.eye(3))).real.max()
        if m > 0.05:
            found = (W, d, m)
            break
    if found:
        break
if found:
    W, d, m = found
    print(f"W =\n{W}\nmax Re eig(W - I) = {np.linalg.eigvals(W - np.eye(3)).real.max():.4f} (stable at equal rates); "
          f"rates {d}: max Re eig(D(W - I)) = {m:+.4f} (unstable)")
else:
    print("no example found")

header("C7c. Saturating negative ring: centre of the equal-rate cycle against the steady state at other rates")


def ring_rhs(t, h, d, c, u, H, n):
    s = np.array([-c * h[2] + u, c * h[0], c * h[1]])
    return np.asarray(d) * (S(s, H, n) - h)


H3, n3 = 3.0, 2.0
slope0 = n3 * H3 / (1 + H3)  # 1.5
for k_rest in [12.0, 30.0]:
    c = (k_rest ** (1 / 3)) / slope0   # loop gain at rest = (c * slope0)^3
    u = 0.3
    fp = fsolve(lambda h: S(np.array([-c * h[2] + u, c * h[0], c * h[1]]), H3, n3) - h, [0.1, 0.1, 0.1])
    Jfp = np.diag(dS(np.array([-c * fp[2] + u, c * fp[0], c * fp[1]]), H3, n3)) @ np.array([[0, 0, -c], [c, 0, 0], [0, c, 0]])
    kfp = -np.prod(np.diag(Jfp, -1)) * Jfp[0, 2]
    for d in [(1, 1, 1), (1, 1, 10)]:
        sol = solve_ivp(ring_rhs, (0, 400), [0, 0, 0], args=(d, c, u, H3, n3), max_step=0.02, rtol=1e-8, atol=1e-10)
        tail = sol.y[:, sol.t > 300]
        amp = tail.max(axis=1) - tail.min(axis=1)
        centre = (tail.max(axis=1) + tail.min(axis=1)) / 2
        stab = np.linalg.eigvals(np.diag(d) @ (Jfp - np.eye(3))).real.max()
        print(f"loop gain at rest {k_rest}, at the steady state {kfp:.2f}; rates {d}: max Re at steady state {stab:+.3f}; "
              f"late amplitude {amp}; midrange {centre}; steady state {fp}")

header("C7d. Undamped round against the continuous-time test: two-node negative loop")
c2 = 2.0  # |W| entries; with slope 1 at rest the loop gain at rest is 4
u2 = np.array([0.4, 0.0])
Wn = np.array([[0, -c2], [c2, 0]])
F2 = lambda h: S(Wn @ h + u2)
fp2 = fsolve(lambda h: F2(h) - h, [0.1, 0.1])
J2fp = np.diag(dS(Wn @ fp2 + u2)) @ Wn
ev = np.linalg.eigvals(J2fp)
print(f"steady state {fp2}; J_Phi eigenvalues {ev}: Re < 1 (registered test accepts), |lambda| = {abs(ev[0]):.3f} (undamped round diverges locally)")
h = np.zeros(2); traj = []
for it in range(4000):
    h = F2(h); traj.append(h.copy())
traj = np.array(traj[-400:])
print(f"undamped round from rest: late range per node {traj.max(0) - traj.min(0)}, midrange {(traj.max(0) + traj.min(0)) / 2} (a cycle of the map)")
for step in [0.5, 0.2, 0.1, 0.05]:
    h = np.zeros(2); tr = []
    for it in range(int(4000 / step)):
        h = h + step * (F2(h) - h); tr.append(h.copy())
    tr = np.array(tr[-int(400 / step):])
    print(f"stepped relaxation, step {step}: late range {tr.max(0) - tr.min(0)}, midrange {(tr.max(0) + tr.min(0)) / 2}")
sys.path.insert(0, WT)
try:
    import torch
    from mechanistic_pathway_learning.models.exposure_ramp import anderson_fixed_point
    res = anderson_fixed_point(lambda x: torch.as_tensor(F2(x.numpy())), torch.zeros(2, dtype=torch.float64), 1.0, 5, 1e-8, 1e-12, 60)
    print(f"prototype Anderson mixing (memory 5, regularization 1e-8, step 1, cap 60) from rest: converged={res.converged}, "
          f"state {res.state.numpy()}, evaluations {res.map_evaluations}")
except Exception as exc:  # noqa: BLE001
    print("prototype import failed:", exc)
