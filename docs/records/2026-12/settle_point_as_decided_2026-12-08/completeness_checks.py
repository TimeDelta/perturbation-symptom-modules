"""Numerical checks for completeness.md (Opus, 8 December 2026). Every number here is a test value chosen to
illustrate the algebra; none is sourced, registered or physiological. Run: python -I completeness_checks.py"""
import numpy as np

np.set_printoptions(precision=4, suppress=True)


def S(x, H=1.0, n=1.0):
    """The pilot's stand-in saturation (exposure_ramp_pilot_2026-11-27.md:45-47), test values."""
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0


print("=== K1 lanes: shared adjacency, expression as a positive per-node factor")
# U -> X (+), U -> Y (+), X -> T (+), Y -> T (-). Two classes with opposite expression of X and Y.
e = {"A": dict(U=1.0, X=0.8, Y=0.2, T=1.0), "B": dict(U=1.0, X=0.2, Y=0.8, T=1.0)}
for c, ex in e.items():
    # product rule (each class over its own expression-weighted copy of the graph), linear, seed U = +1
    phys = ex["X"] * 1.0 - ex["Y"] * 1.0
    # limiting-step: b = max over routes of min over nodes on the route
    b = max(min(ex["U"], ex["X"], ex["T"]), min(ex["U"], ex["Y"], ex["T"]))
    for wX, wY in [(1.0, 1.0), (0.8, 0.2), (0.2, 0.8), (0.5, 0.5)]:
        shared = b * (wX - wY)
        print(f"class {c}: product-rule T = {phys:+.2f}; shared S (wX={wX}, wY={wY}) times b={b:.2f}: T = {shared:+.2f}")
print("any shared (wX, wY) and any b > 0 give T the same sign in A and B; the product rule gives +0.60 and -0.60")

print()
print("=== K2 binding at steady state (single carrier, single site, test fu = 0.1 at rest, share 1)")
KP = 9.0  # K x P at rest, so fu = 1/(1+KP) = 0.1
fu0 = 1.0 / (1.0 + KP)
for y in (-0.5, +0.5):
    decided = -(1.0 - fu0) * y  # sequesters edge, sign -1, weight (1 - fu) x share, linear
    fixed_total = (1.0 + KP) / (1.0 + KP * (1.0 + y)) - 1.0  # free level change when the total is held
    print(f"carrier change {y:+.1f}: decided edge {decided:+.3f}; total held fixed {fixed_total:+.3f}; "
          f"constant dosing, free-form elimination 0.000")
# ODE check: dA/dt = R - CLu * Cu, Cu = A / (V (1 + K P)); steady Cu = R / CLu whatever P
R, CLu, V = 1.0, 2.0, 1.0
for P_scale in (1.0, 0.5, 1.5):
    A = 0.0
    for _ in range(200000):
        Cu = A / (V * (1.0 + KP * P_scale))
        A += 1e-3 * (R - CLu * Cu)
    Cu = A / (V * (1.0 + KP * P_scale))
    print(f"ODE, carrier x{P_scale}: steady free {Cu:.4f}, total {A / V:.4f}")
# flow-limited elimination of the total: dA/dt = R - CL * Ctot, so Ctot = R/CL and Cu = fu Ctot
for P_scale in (1.0, 0.5):
    fu = 1.0 / (1.0 + KP * P_scale)
    print(f"elimination of the total, carrier x{P_scale}: free {fu * R / CLu:.4f} (change {fu / fu0 - 1:+.3f})")

print()
print("=== K3 one universal clearance node: per-substrate edges collapse into one state")
# E1 clears A (share of A's clearance 0.8) and X (0.3); E2 clears B (0.9). Weights = the shares, test values.
w = {("E1", "A"): 0.8, ("E1", "X"): 0.3, ("E2", "B"): 0.9}
yE = {"E1": -1.0, "E2": 0.0}  # complete loss of E1
CL = sum(wt * yE[E] for (E, s), wt in w.items())
print(f"CL node change (sum over substrate edges) = {CL:+.2f}; it is the same number for A, B and X")
for s in ("A", "B", "X"):
    f = sum(wt for (E, sub), wt in w.items() if sub == s and yE[E] == -1.0)
    exact = 1.0 / (1.0 - f) - 1.0 if f < 1 else np.inf  # level = rate / clearance, the lost share removed
    print(f"compound {s}: exact steady-state level change at constant dosing {exact:+.3f}")
# shared capacity: competitive substrates at one enzyme, B added at b = B/K_B = 2, A's share through E fE = 0.7
fE, bload = 0.7, 2.0
ratio = (1 - fE) + fE / (1 + bload)
print(f"second substrate at b = {bload}: A's clearance x{ratio:.3f}, A's level {1 / ratio - 1:+.3f}; "
      "registered form: 0 (EQ:1490-1491)")

print()
print("=== K4 two compounds at one site: occupancies computed alone and summed, against competition")
for a, bq in [(9.0, 4.0), (1.0, 1.0), (0.25, 0.25)]:
    alone = a / (1 + a) + bq / (1 + bq)
    joint = (a + bq) / (1 + a + bq)
    print(f"a={a}, b={bq}: summed alone {alone:.3f}; joint occupancy {joint:.3f}")
# agonist (full efficacy) and antagonist at one site
a, bq = 4.0, 4.0
print(f"agonist a=4 alone activates {a / (1 + a):.3f}; with antagonist b=4 {a / (1 + a + bq):.3f}; "
      f"additive inputs give {a / (1 + a) - bq / (1 + bq):+.3f} (activation change, rest 0)")

print()
print("=== K5 combination history: allele held at full level, then compound ramped, against both ramped together")


def toggle_settle(h, g, c, a=3.0, steps=20000, dt=0.01):
    for _ in range(steps):
        F = np.array([S(-a * h[1] + g, H=1.0, n=4.0), S(-a * h[0] + c, H=1.0, n=4.0)])
        h = h + dt * (F - h)
    return h


g_full, c_full, N = 0.6, 0.8, 20
hA = toggle_settle(np.zeros(2), g_full, 0.0)  # allele alone, from rest
for k in range(1, N + 1):
    hA = toggle_settle(hA, g_full, c_full * k / N, steps=4000)
hB = np.zeros(2)
for k in range(1, N + 1):
    hB = toggle_settle(hB, g_full * k / N, c_full * k / N, steps=4000)
print("allele held, compound ramped: final", hA)
print("both ramped together:          final", hB)

print()
print("=== K6 quantities fixed at rest that the settled state moves (single-site competitive model, test values)")
l, b9 = 1.0, 9.0  # endogenous agonist L/K_L at rest, antagonist C/K_C
print(f"antagonist: input -theta = {-b9 / (1 + b9):+.3f}; exact with endogenous agonist {-b9 / (1 + l + b9):+.3f}")
for yL in (0.0, 1.0, -0.5):
    exact = (1 + yL) * (1 + l) / (1 + l * (1 + yL) + b9) - 1
    decided = -b9 / (1 + b9) + yL / (1 + l)  # input plus the agonist edge at its slope at rest, before N
    print(f"  endogenous agonist change {yL:+.1f}: exact {exact:+.3f}; additive {decided:+.3f}")
d_exact = ((2) * (1 + l) / (1 + 2 * l + b9) - 1) - (-b9 / (1 + l + b9))
print(f"  effect of doubling the agonist under the block: exact {d_exact:+.3f}, additive {1 / (1 + l):+.3f}")
# pure positive modulator: scales the agonist's affinity by k; no agonist, no effect
k = 2.0
for lt in (0.0, 0.25, 1.0):
    R0 = lt / (1 + lt)
    R = lt * k / (1 + lt * k)
    print(f"  modulator k=2 at agonist tone {lt}: activation {R0:.3f} -> {R:.3f}; additive input the same at every tone")
# state-dependent binding: apparent K from two states, inactivated share h (test values K_R=100, K_I=1, C=3)
for h in (0.1, 0.2, 0.3):
    Kapp = 1.0 / (h / 1.0 + (1 - h) / 100.0)
    print(f"  inactivated share {h}: occupancy {3.0 / (3.0 + Kapp):.3f}")
# ion state at compartment pH: neutral fraction of a base, test pKa 9.5
for pH in (7.4, 7.2, 7.0):
    print(f"  pH {pH}: neutral fraction of a pKa-9.5 base {1 / (1 + 10 ** (9.5 - pH)):.5f}")
for pHin in (4.8, 5.3, 5.8):
    ratio = (1 + 10 ** (9.5 - pHin)) / (1 + 10 ** (9.5 - 7.2))
    print(f"  inside pH {pHin}, outside 7.2: trapped ratio (neutral form alone permeant) {ratio:.1f}")
# available (non-inactivated) share against V, Boltzmann test values V_half -60, k 6
for Vm in (-72.6, -68.0, -65.0):
    print(f"  V {Vm}: available share {1 / (1 + np.exp((Vm + 60.0) / 6.0)):.3f}")

print()
print("=== K7 threshold output read from a settled potential (test values: threshold 10 mV above rest)")
rng = np.random.default_rng(0)
for dV in (5.0, 8.0, 12.0):
    settled = max(0.0, dV - 10.0)
    fluct = np.maximum(0.0, dV + 5.0 * rng.standard_normal(200000) - 10.0).mean()
    print(f"settled change {dV} mV: rate at the settled value {settled:.3f}; mean rate with 5 mV spread {fluct:.3f}; "
          f"a linear edge passes {dV:.1f} x its slope at rest")

print()
print("=== K8 space: one well-mixed node against a release site and a distant receptor (test values)")
lam, L = 1.0, 10.0
x = np.linspace(0, L, 100001)
for q in (1.0, 2.0):
    c = q * np.exp(-x / lam)
    K = 0.5
    near, far = c[0] / (c[0] + K), c[30000] / (c[30000] + K)
    mean_c = c.mean()
    print(f"release x{q}: receptor at the site {near:.3f}, at 3 lambda {far:.3f}, mean concentration {mean_c:.4f}, "
          f"receptor at the mean {mean_c / (mean_c + K):.3f}")

print()
print("=== K9 a change of structure is an input at every node whose edges changed, not at the seed")
W = np.array([[0.0, 0.0, 0.0], [0.6, 0.0, 0.0], [0.0, 0.5, 0.0]])
u = np.array([1.0, 0.0, 0.0])
h_rest = np.linalg.solve(np.eye(3) - W, u)
W2 = W.copy(); W2[2, 1] = 0.1  # the edge 1 -> 2 weakened by the perturbation's own history
h_struct = np.linalg.solve(np.eye(3) - W2, u)
u_needed = (np.eye(3) - W) @ h_struct
print("steady state on the fixed graph", h_rest, "; on the changed graph", h_struct)
print("input the fixed graph would need to reach it", u_needed, "(nonzero at node 2, which the seed does not touch)")
