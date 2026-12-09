"""Numerical checks for the open_choices report (derived here; test values only, nothing physiological).

Each block prints the quantity the report states. Run: python -I open_choices_checks.py
"""
import numpy as np
from scipy.optimize import brentq

np.set_printoptions(precision=6, suppress=True)


def section(title):
    print("\n==", title)


# ---- K1: forms of a single saturating step
section("K1 forms: MM edge, Hill edge, pilot stand-in, as functions of the source's fractional change x")


def mm_edge(x, e):
    """Michaelis-Menten: v = V S/(K+S), S = S0(1+x), e = K/(K+S0). Fractional change of v."""
    return e * x / (1.0 + (1.0 - e) * x)


def mm_edge_direct(x, K, S0):
    S = S0 * (1 + x)
    return (S / (K + S)) / (S0 / (K + S0)) - 1.0


def hill_edge(x, n, theta):
    """Hill: v = V S^n/(K^n+S^n); theta = S0^n/(K^n+S0^n) is the occupancy at rest."""
    s = (1.0 + x) ** n
    return s / ((1.0 - theta) + theta * s) - 1.0


def stand_in(x, H, n):
    """The pilot's stand-in, exposure_ramp_pilot_2026-11-27.md:45-47: S(x) = (1+H)/(1+H exp(-n x)) - 1."""
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0


K, S0 = 3.0, 1.0
e = K / (K + S0)
for x in (-1.0, -0.5, 0.5, 3.0):
    assert abs(mm_edge(x, e) - mm_edge_direct(x, K, S0)) < 1e-12
print("MM closed form matches the direct rate ratio at x=-1,-0.5,0.5,3 (K=3,S0=1)")
h = 1e-7
print("MM: f(-1) =", mm_edge(-1.0, e), " f'(0) =", (mm_edge(h, e) - mm_edge(-h, e)) / (2 * h), " e =", e,
      " f(1e9) =", mm_edge(1e9, e), " K/S0 =", K / S0, " e/(1-e) =", e / (1 - e))
H_mm = K / S0
print("MM: slope at rest e equals H/(1+H) with H = K/S0:", e, H_mm / (1 + H_mm))

for n, theta in ((1.0, 0.25), (2.0, 0.25), (4.0, 0.5)):
    slope = (hill_edge(h, n, theta) - hill_edge(-h, n, theta)) / (2 * h)
    Hh = (1 - theta) / theta
    print(f"Hill n={n}, theta={theta}: f(-1)={hill_edge(-1.0, n, theta):.6f}  f'(0)={slope:.6f}  n(1-theta)={n*(1-theta):.6f}"
          f"  ceiling f(1e6)={hill_edge(1e6, n, theta):.6f}  H=(1-theta)/theta={Hh:.6f}  nH/(1+H)={n*Hh/(1+Hh):.6f}")

for H, n in ((1.0, 1.0), (3.0, 1.0), (3.0, 4.0)):
    slope = (stand_in(h, H, n) - stand_in(-h, H, n)) / (2 * h)
    print(f"stand-in H={H}, n={n}: S(0)={stand_in(0.0, H, n):.3g}  S'(0)={slope:.6f}  nH/(1+H)={n*H/(1+H):.6f}"
          f"  S(-1)={stand_in(-1.0, H, n):.6f}  S(-50)={stand_in(-50.0, H, n):.6f}  S(50)={stand_in(50.0, H, n):.6f}")

# amplification at rest by the form alone
print("slope at rest > 1 possible?  MM: e<1 always (e=K/(K+S0)).  Hill n=2, theta=0.25: n(1-theta) =", 2 * 0.75,
      "  stand-in n=4, H=3:", 4 * 3 / 4)

# ---- K2: node-level MM on a summed input
section("K2 node-level MM on a summed input below -1")
for x in (-1.0, -1.2, -1.5):
    print(f"x={x}: node MM e=0.5 gives {mm_edge(x, 0.5):.4f} (pole at x=-1/(1-e)={-1/(1-0.5)})")

# ---- K3: enzyme x substrate (product of two states)
section("K3 product of two states: rate = E * g(S); additive node forms against the exact form")
e_s = 0.6


def gamma(y):  # substrate step, MM with elasticity e_s
    return mm_edge(y, e_s)


for yE, yS in ((-1.0, 0.0), (-1.0, 0.5), (-1.0, 2.0), (-0.5, 0.5), (0.5, -0.5)):
    exact = (1 + yE) * (1 + gamma(yS)) - 1
    edge_additive = yE + gamma(yS)                      # per-edge saturation, then a sum
    node_floor = max(yE + e_s * yS, -1.0)               # linear sum then a hard floor at -1
    node_stand = stand_in(yE + e_s * yS, 1.0 / e_s - 1.0 if e_s < 1 else 1.0, 1.0)  # node-level soft map
    log_additive = np.expm1(np.log1p(yE) + np.log1p(gamma(yS))) if yE > -1 else -1.0  # multiplicative node
    print(f"yE={yE:+.2f} yS={yS:+.2f}: exact {exact:+.4f} | edge-additive {edge_additive:+.4f} | "
          f"node sum+floor {node_floor:+.4f} | node stand-in {node_stand:+.4f} | multiplicative {log_additive:+.4f}")

# the reaction-substrate loop of a complete enzyme loss (refute_counter M1), now under the decided forms
section("K3b knockout of an enzyme in a reaction-substrate loop (depletion gain d), decided forms")
d = 0.9
for e_loop in (0.5, 0.9):
    # exact: v = 0 whatever S, so y_v = -1; S rises by the depletion edge: y_S = d (linear depletion edge as given)
    # additive node + hard floor: y_v = max(-1 + e y_S, -1); y_S = -d y_v
    yv = -1.0
    for _ in range(2000):
        yS = -d * yv
        yv = max(-1.0 + e_loop * yS, -1.0)
    yv_floor = yv
    # additive node + stand-in soft map with headroom H=1, n=1 (test values)
    yv = 0.0
    for _ in range(20000):
        yS = -d * yv
        yv = stand_in(-1.0 + e_loop * yS, 1.0, 1.0)
    print(f"e={e_loop}, d={d}: exact y_v=-1, y_S={d}; additive+hard floor y_v={yv_floor:+.4f}; "
          f"additive+stand-in y_v={yv:+.4f}, y_S={-d*yv:+.4f}; linear -1/(1+ed)={-1/(1+e_loop*d):+.4f}")

# ---- K4: bottleneck placement
section("K4 bottleneck b inside the loop: N(b x) against b N(x), and compounding along a chain")
b = 0.4
for x in (-5.0, -1.0, 2.0, 50.0):
    print(f"x={x}: N(b x)={stand_in(b*x, 3.0, 1.0):+.4f}   b N(x)={b*stand_in(x, 3.0, 1.0):+.4f}")
print("limits: N(b x) -> -1 and H=3; b N(x) -> -b =", -b, " and b H =", b * 3.0)
W = np.array([[0, 0, 0], [0.8, 0, 0], [0, 0.8, 0]], dtype=float)
u = np.array([1.0, 0, 0])
B = np.diag([1.0, 0.5, 0.5])
after = B @ np.linalg.solve(np.eye(3) - W, u)
inside = np.linalg.solve(np.eye(3) - B @ W, B @ u)
print("chain 0->1->2, gains 0.8, b=(1,.5,.5): after the loop", after, " inside the loop", inside)

# ---- K5: loop gain above one, bistability, divergence
section("K5 two-node positive loop h1=N(a h2 + u), h2=N(a h1): stable roots by loop gain")


def roots_two_loop(a, u, H, n):
    # h2 = N(a h1); h1 = N(a N(a h1) + u): solve g(h1) = N(a N(a h1) + u) - h1 = 0 on a grid
    grid = np.linspace(-0.999999, H - 1e-9, 200001)
    g = stand_in(a * stand_in(a * grid, H, n) + u, H, n) - grid
    idx = np.where(np.sign(g[:-1]) != np.sign(g[1:]))[0]
    out = []
    for i in idx:
        r = brentq(lambda z: stand_in(a * stand_in(a * z, H, n) + u, H, n) - z, grid[i], grid[i + 1])
        h2 = stand_in(a * r, H, n)
        s1 = n * (1 + H) * H * np.exp(-n * (a * h2 + u)) / (1 + H * np.exp(-n * (a * h2 + u))) ** 2
        s2 = n * (1 + H) * H * np.exp(-n * (a * r)) / (1 + H * np.exp(-n * (a * r))) ** 2
        J = np.array([[0, a * s1], [a * s2, 0]])
        stable = np.max(np.linalg.eigvals(J).real) < 1
        out.append((round(r, 4), round(h2, 4), bool(stable)))
    return out


H, n = 3.0, 1.0
slope0 = n * H / (1 + H)
for a in (0.9, 1.2, 2.0, 3.0):
    print(f"a={a} (loop gain at rest (a*S'(0))^2={(a*slope0)**2:.3f}), u=0: roots (h1, h2, stable)", roots_two_loop(a, 0.0, H, n))

section("K5b positive loop through nodes with no ceiling (identity above rest, floor -1): divergence")
for a, u_in in ((0.9, 0.1), (1.1, 0.1)):
    h1 = h2 = 0.0
    for k in range(400):
        h1, h2 = max(a * h2 + u_in, -1.0), max(a * h1, -1.0)
    print(f"a={a}, u={u_in}: after 400 rounds h1={h1:.4g} (fixed point exists only if a^2<1: u/(1-a^2)={u_in/(1-a*a) if a*a<1 else float('nan'):.4g})")

# ---- K6: amplification in fractional units by scaling choice
section("K6 a node with k in-edges all at fractional change x: response by adjacency scaling")
x, g = -0.5, 0.8
for k in (1, 4, 40):
    print(f"k={k}: no divisor, unit weights: {g*k*x:+.3f}; total_in_degree (mean): {g*x:+.3f}; "
          f"flux shares summing to 1: {g*x:+.3f}")

# ---- K7: units: a knockout under a learned input weight
section("K7 a knockout entered as an input -w at a seed with no feedback, floor -1 (hard) or stand-in N")
for w in (0.5, 1.0, 2.0):
    print(f"w={w}: hard floor gives {max(-w, -1.0):+.3f}; stand-in N(-w) with H=1,n=1 gives {stand_in(-w, 1.0, 1.0):+.4f}")
print("stand-in input needed for -0.99:", brentq(lambda z: stand_in(z, 1.0, 1.0) + 0.99, -50, 0))

# ---- K8: equal-rate stability test (re-check)
section("K8 three-node negative ring: Routh-Hurwitz bound against rates")
for d1, d2, d3 in ((1, 1, 1), (1, 1, 10)):
    dsum = d1 + d2 + d3
    inv = 1 / d1 + 1 / d2 + 1 / d3
    print(f"rates ({d1},{d2},{d3}): bound k < {dsum*inv - 1:.3f}")
    for k in (dsum * inv - 1 - 0.4, dsum * inv - 1 + 0.4):
        c = k ** (1 / 3)
        G = np.array([[0, 0, -c], [c, 0, 0], [0, c, 0]])
        Dm = np.diag([d1, d2, d3])
        print(f"   k={k:.2f}: max Re eig of D(G-I) = {np.max(np.linalg.eigvals(Dm @ (G - np.eye(3))).real):+.4f}")

# ---- K9: conserved total in fractional units
section("K9 a two-pool moiety A + B = T: B = T - A as an edge")
A0, B0 = 3.0, 1.0
print("edge weight dy_B/dy_A = -A0/B0 =", -A0 / B0, "; floor y_B >= -1 <=> y_A <= B0/A0 =", B0 / A0,
      "(a headroom (max-rest)/rest for A of", (A0 + B0 - A0) / A0, ")")

# ---- K10: oscillation centre against time average
section("K10 midrange (item 40 (4)) against time average on a non-sinusoidal cycle")
t = np.linspace(0, 2 * np.pi, 200001)
xw = np.sin(t) + 0.5 * np.cos(2 * t)
print(f"x = sin t + 0.5 cos 2t: time average {xw.mean():+.4f}, midrange {(xw.max()+xw.min())/2:+.4f}")

# ---- K11: settle distance near a fold
section("K11 distance to the root per unit residual, ||(I-J)^-1||, as an eigenvalue of J approaches 1")
for lam in (0.5, 0.9, 0.99, 0.999):
    J = np.array([[lam, 0.0], [0.0, 0.2]])
    print(f"lambda={lam}: ||(I-J)^-1||_inf = {np.linalg.norm(np.linalg.inv(np.eye(2)-J), np.inf):.1f}")

# ---- K12: ramp linear in occupancy against concentration
section("K12 levels k/N of the full occupancy against occupancy at concentration k/N of the therapeutic one")
occ_full = 0.9  # occupancy at the therapeutic concentration (test value)
C_over_Kd = occ_full / (1 - occ_full)
N = 4
for k in range(1, N + 1):
    lin = k / N * occ_full
    conc = (k / N * C_over_Kd) / (1 + k / N * C_over_Kd)
    print(f"k={k}: scaled {lin:.3f}  recomputed {conc:.3f}")

# ---- K13: pH gate as a product of states
section("K13 pH gate inside the loop: d/d(delta) of w(delta) * x, the factor multiplying x")


def ph_w(delta, s=1.0, width=0.5):
    dph = -np.log10(np.clip(1 + s * delta, 1 - 0.999999, None))
    return np.exp(-(dph / width) ** 2)


for delta in (-0.5, 0.0, 0.5, 2.0):
    dw = (ph_w(delta + 1e-6) - ph_w(delta - 1e-6)) / 2e-6
    print(f"delta={delta:+.1f}: w={ph_w(delta):.4f}, dw/ddelta={dw:+.4f}; d(w x)/d(delta) = dw/ddelta * x grows with |x|")
