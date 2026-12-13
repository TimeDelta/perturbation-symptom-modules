"""Numerical checks for departures.md, part B (C8-C17 and M2). Every number is a test value, not physiology.
Run: python3 checks_b.py > checks_b_output.txt
"""
import sys
import numpy as np
from scipy.optimize import brentq, fsolve, least_squares
from scipy.integrate import solve_ivp, quad

np.set_printoptions(precision=4, suppress=True)
WT = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208"
sys.path.insert(0, WT)
import torch  # noqa: E402
from mechanistic_pathway_learning.models.exposure_ramp import anderson_fixed_point  # noqa: E402


def S(x, H=1.0, n=2.0):
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0


def dS(x, H=1.0, n=2.0):
    e = np.exp(-n * x)
    return (1.0 + H) * H * n * e / (1.0 + H * e) ** 2


def header(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


# ---------------------------------------------------------------------------------------------------------------- C8
header("C8. Where a jump lands depends on the response rates: a mutual-inhibition pair, same start, different rates")
c, u1, u2 = 2.5, 0.0, 0.0


def toggle(t, h, d):
    x, y = h
    return [d[0] * (S(-c * y + u1) - x), d[1] * (S(-c * x + u2) - y)]


for start in [(0.30, 0.27), (0.30, 0.24), (0.30, 0.20)]:
    out = []
    for d in [(1, 1), (1, 10), (10, 1)]:
        sol = solve_ivp(toggle, (0, 200), start, args=(d,), rtol=1e-9, atol=1e-12)
        out.append(f"rates {d}: lands at ({sol.y[0, -1]:+.3f}, {sol.y[1, -1]:+.3f})")
    print(f"start {start}: " + "; ".join(out))
# the undamped round (step 1) from the same starts
for start in [(0.30, 0.27), (0.30, 0.24)]:
    h = np.array(start)
    for _ in range(2000):
        h = np.array([S(-c * h[1] + u1), S(-c * h[0] + u2)])
    print(f"undamped round from {start}: ends at {h} (a map's own attractor, not the flow's)")

# ---------------------------------------------------------------------------------------------------------------- C9
header("C9. M6: a gene's full input from rest in a bistable region: relaxation, flow, ramp and Anderson mixing")
H9, n9 = 20.0, 0.5
print(f"saturation S with H={H9}, n={n9}: slope at rest {n9 * H9 / (1 + H9):.4f}, steepest slope {n9 * (1 + H9) / 4:.4f}")


def roots_1d(a, b, u):
    g = lambda x: S(a * S(b * x, H9, n9) + u, H9, n9) - x
    xs = np.linspace(-0.999, H9 - 1e-6, 40001)
    v = g(xs)
    r = []
    for i in range(len(xs) - 1):
        if np.sign(v[i]) != np.sign(v[i + 1]):
            r.append(brentq(g, xs[i], xs[i + 1]))
    return r


a9 = b9 = 1.6
print(f"rest loop gain {a9 * b9 * (n9 * H9 / (1 + H9)) ** 2:.4f} (< 1, rest stable)")
bistable_u = [u for u in np.linspace(0, 3, 301) if len(roots_1d(a9, b9, u)) >= 3]
print(f"bistable input range on a grid: {min(bistable_u):.2f} to {max(bistable_u):.2f}" if bistable_u else "no bistable range")
F9 = lambda h, u: np.array([S(a9 * h[1] + u, H9, n9), S(b9 * h[0], H9, n9)])
for u in ([bistable_u[len(bistable_u) // 2], bistable_u[-1]] if bistable_u else []):
    rts = roots_1d(a9, b9, u)
    print(f"u={u:.2f}: x at the steady states {np.round(rts, 4)}")
    h = np.zeros(2)
    for _ in range(5000):
        h = F9(h, u)
    print(f"  undamped round from rest: x={h[0]:.4f}")
    for d in [(1, 1), (1, 10), (10, 1)]:
        sol = solve_ivp(lambda t, z: np.asarray(d) * (F9(z, u) - z), (0, 400), [0, 0], rtol=1e-9, atol=1e-12)
        print(f"  flow from rest with a step input, rates {d}: x={sol.y[0, -1]:.4f}")
    h = np.zeros(2)
    for k in range(1, 21):
        for _ in range(3000):
            h = h + 0.5 * (F9(h, u * k / 20) - h)
    print(f"  ramp of 20 levels from rest: x={h[0]:.4f}")
    for mem in [5, 2]:
        res = anderson_fixed_point(lambda z: torch.as_tensor(F9(z.numpy(), u)), torch.zeros(2, dtype=torch.float64), 1.0, mem,
                                   1e-8, 1e-12, 60)
        print(f"  prototype Anderson mixing from rest, memory {mem}: converged={res.converged}, x={res.state.numpy()[0]:.4f}")

# ---------------------------------------------------------------------------------------------------------------- C10
header("C10. M3: rest that cycles. x' = -k(t) x + u with k = 1 + 0.8 sin(w t)")
u = 1.0
for w in [0.01, 1.0, 100.0]:
    T = 2 * np.pi / w
    tend = 40 * T if w >= 1 else 6 * T
    sol = solve_ivp(lambda t, x: -(1 + 0.8 * np.sin(w * t)) * x + u, (0, tend), [1.0], max_step=min(T / 200, 0.5), rtol=1e-8, atol=1e-10)
    mask = sol.t > tend - 2 * T
    mean = np.trapezoid(sol.y[0, mask], sol.t[mask]) / (sol.t[mask][-1] - sol.t[mask][0])
    print(f"w={w}: time-mean of x = {mean:.4f}; steady state of the mean rate u/<k> = {u:.4f}; quasi-static u<1/k> = {u / np.sqrt(1 - 0.64):.4f}")

# ---------------------------------------------------------------------------------------------------------------- C11
header("C11. Mean-dose reading under saturation: occupancy theta = c/(c+K) with a swinging concentration")
for K, A in [(1.0, 0.8), (0.2, 0.8), (5.0, 0.8)]:
    mean_theta = quad(lambda t: (1 + A * np.sin(t)) / ((1 + A * np.sin(t)) + K), 0, 2 * np.pi)[0] / (2 * np.pi)
    print(f"K/C_mean={K}, swing +-{A}: mean occupancy {mean_theta:.4f}; occupancy at the mean {1 / (1 + K):.4f}; "
          f"at the peak {(1 + A) / (1 + A + K):.4f}; at the trough {(1 - A) / (1 - A + K):.4f}")
# downstream: a second saturating step on the occupancy (stand-in S, slope 1)
for K in [1.0]:
    vals = [S(2.0 * (1 + 0.8 * np.sin(t)) / ((1 + 0.8 * np.sin(t)) + K)) for t in np.linspace(0, 2 * np.pi, 2001)[:-1]]
    print(f"then S(2 theta): time-mean {np.mean(vals):.4f}, S at the mean occupancy {S(2.0 * 0.5):.4f}, maximum {max(vals):.4f}")

# ---------------------------------------------------------------------------------------------------------------- C12
header("C12a. Heterogeneous cells in a network: the mean response operator needs edges off the graph")
# support: 1 -> 2, 2 -> 3, 3 -| 1 (G[i, j] is the edge j -> i)
supp = np.zeros((3, 3), bool); supp[1, 0] = supp[2, 1] = supp[0, 2] = True
Gs = []
for g1, g2, g3 in [(0.5, 0.9, 0.8), (0.9, 0.3, 0.2)]:
    G = np.zeros((3, 3)); G[1, 0] = g1; G[2, 1] = g2; G[0, 2] = -g3; Gs.append(G)
M = np.mean([np.linalg.inv(np.eye(3) - G) for G in Gs], axis=0)
Geff = np.eye(3) - np.linalg.inv(M)
print(f"G_eff = I - (mean of (I - G_c)^-1)^-1 =\n{Geff}\nentries off the graph's support: {np.round(Geff[~supp & ~np.eye(3, dtype=bool)], 4)}")

header("C12b. Heterogeneous cells under saturation: a mean of two Hill curves is not a Hill curve")
x = np.logspace(-2, 2, 400)
mix = 0.5 * x ** 2 / (0.3 ** 2 + x ** 2) + 0.5 * x ** 2 / (3.0 ** 2 + x ** 2)
fit = least_squares(lambda p: p[0] * x ** p[2] / (p[1] ** p[2] + x ** p[2]) - mix, [1.0, 1.0, 1.0], bounds=([0, 1e-3, 0.1], [5, 100, 10]))
print(f"best single Hill (Vmax, K, n) = {fit.x}; largest absolute error {np.abs(fit.fun).max():.4f} on a curve of range {mix.max() - mix.min():.4f}")

header("C12c. Labels pooled over people: a tail probability can reverse the order of the typical response")
from scipy.stats import norm  # noqa: E402
thr = 1.2
for name, med, sd in [("A", 1.0, 0.1), ("B", 0.8, 0.5)]:
    print(f"perturbation {name}: typical response {med}, spread across people {sd}: share above {thr} = {1 - norm.cdf((thr - med) / sd):.4f}")

# ---------------------------------------------------------------------------------------------------------------- C13
header("C13. Occupancy split fixed before the loop: a change of the compound's level, and the ramp's direction")
theta = np.array([0.80, 0.33, 0.05])  # the as-decided figure's illustrative values
K = (1 - theta) / theta  # with the full concentration C = 1
share = theta / theta.sum()
print(f"theta {theta}; K/C {np.round(K, 3)}; renormalised seed shares {np.round(share, 3)} (figure: 0.68, 0.28, 0.04)")
lam = 0.9
exact = lam / (lam + K) - theta
print(f"free level down 10%: exact change of occupancy {np.round(exact, 4)} (relative {np.round(exact / exact.sum(), 3)}); "
      f"decided change prop. to the fixed shares {np.round(-0.1 * share, 4)} (relative {np.round(share, 3)}); "
      f"first order theta(1-theta) {np.round(theta * (1 - theta), 4)}")
for lam in [0.5, 0.1]:
    ex = lam / (lam + K)
    print(f"ramp level {lam}: occupancy at that concentration {np.round(ex, 4)} (direction {np.round(ex / ex.sum(), 3)}); "
          f"level in the input's units {np.round(lam * theta, 4)} (direction {np.round(share, 3)})")
low = np.array([0.08, 0.033, 0.005])
print(f"renormalised to 1 per compound: a compound at theta {theta} and one at {low} both enter with shares {np.round(share, 3)} and total 1")

# ---------------------------------------------------------------------------------------------------------------- C14-C16
header("C14. A floor at -1 on a reversible reaction's net flux")
vf, vr = 2.0, 1.0
for vr_new in [1.5, 2.0, 3.0]:
    print(f"forward {vf}, reverse {vr} -> {vr_new}: net flux {vf - vr:.1f} -> {vf - vr_new:.1f}, fractional change {(vf - vr_new) / (vf - vr) - 1:+.2f}")

header("C15. A ceiling that multiplies the deviation against one that multiplies the activity")
for h, w in [(0.0, 0.5), (0.4, 0.5), (-0.4, 0.5)]:
    print(f"deviation {h:+.1f}, activity kept {w}: activity reading (1+h)w-1 = {(1 + h) * w - 1:+.2f}; deviation reading h*w = {h * w:+.2f}")

header("C16. Max-min throughput against series and parallel composition (condition: each step's gain scales with its expression)")
print(f"series steps at expression 0.5 and 0.5: product {0.5 * 0.5:.2f}; min {min(0.5, 0.5):.2f}")
print(f"two parallel routes each at 0.4 into one target: sum {0.4 + 0.4:.2f}; max {max(0.4, 0.4):.2f}")

# ---------------------------------------------------------------------------------------------------------------- C17
header("C17. The per-node residual test near a fold: distance to the steady state per unit residual")
a17 = 3.0
g17 = lambda x, u: S(a17 * x + u, H9, n9) - x
# upper fold of the low branch: where a S'(a x + u) = 1 and g = 0
def fold_eqs(p):
    x, u = p
    return [g17(x, u), a17 * dS(a17 * x + u, H9, n9) - 1]
xf, uf = fsolve(fold_eqs, [0.3, 0.2])
print(f"fold at u*={uf:.6f}, x*={xf:.6f}")
for du in [1e-2, 1e-4, 1e-6]:
    u = uf - du
    x = brentq(lambda z: g17(z, u), -0.99, xf)
    J = a17 * dS(a17 * x + u, H9, n9)
    print(f"u* - u = {du:.0e}: slope of the round {J:.6f}; distance per unit residual 1/(1-J) = {1 / (1 - J):.1f}; "
          f"a residual of 2e-12 allows a distance of {2e-12 / (1 - J):.2e} (reach threshold 1e-10)")

# ---------------------------------------------------------------------------------------------------------------- M2
header("M2. The same push from rest and from a shifted baseline, under the stand-in saturation")
for base in [-0.5, 0.5]:
    sb = brentq(lambda s: S(s) - base, -10, 10)
    for push in [-0.5, 0.5]:
        print(f"baseline {base:+.1f} (input sum {sb:+.4f}), push {push:+.1f}: change from rest {S(push):+.4f}; "
              f"change from the baseline {S(sb + push) - base:+.4f}")
