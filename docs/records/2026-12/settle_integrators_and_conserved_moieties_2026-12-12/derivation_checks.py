"""Derivation checks for the SETTLE-INTEGRATORS record. Test values only: nothing here is physiology or a graph measurement."""
import numpy as np
from scipy.integrate import solve_ivp
print("K1. Two-form moiety with a slow source and sink: which answer the settled state takes.")
# A <-> B; forward A->B rate k1*E1*A, back k2*B; synthesis s into A; loss d*A (case i) or d*B (case ii) or both (case iii)
def settle(E1, eps, loss):
    k1, k2 = 4.0, 1.0            # resting shares: A0 = 0.2, B0 = 0.8 of the total when eps -> 0
    dA, dB = {"A": (eps, 0.0), "B": (0.0, eps), "both": (eps, eps)}[loss]
    A0, B0 = 0.2, 0.8
    s = dA * A0 + dB * B0        # synthesis chosen so that rest is (0.2, 0.8) with E1 = 1
    f = lambda t, y: [s - k1 * E1 * y[0] + k2 * y[1] - dA * y[0], k1 * E1 * y[0] - k2 * y[1] - dB * y[1]]
    fast = solve_ivp(f, [0, 20], [A0, B0], rtol=1e-10, atol=1e-12).y[:, -1]          # after redistribution, before the total moves
    M = np.array([[-(k1 * E1 + dA), k2], [k1 * E1, -(k2 + dB)]]); full = np.linalg.solve(M, [-s, 0.0])
    return fast, full
for loss in ("A", "B", "both"):
    for eps in (1e-2, 1e-4):
        fast, full = settle(0.5, eps, loss)   # forward enzyme halved, y1 = -0.5
        print(f"  loss from {loss:4s} eps={eps:g}: redistribution plateau yA={fast[0]/0.2-1:+.3f} yB={fast[1]/0.8-1:+.3f} total={fast.sum():.4f} | settled yA={full[0]/0.2-1:+.3f} yB={full[1]/0.8-1:+.3f} total={full.sum():.4f}")
print("  conserved-total formula (A13): yA = -b*y1/(1+b*y1) =", round(-0.8 * -0.5 / (1 + 0.8 * -0.5), 3), " yB = a*y1/(1+b*y1) =", round(0.2 * -0.5 / (1 + 0.8 * -0.5), 3))
print("\nK2. A pool between a fixed inflow and one Michaelis-Menten consumer: flux adapts exactly, the pool takes the inverse law.")
for e in (0.9, 0.5, 0.1):          # consumer's elasticity at rest, e = K/(K+S0)
    S0 = (1 - e) / e               # in units of K
    v0 = S0 / (1 + S0)             # resting flux as a share of capacity = 1 - e
    row = []
    for loss in (0.05, 0.10, 0.50, 0.90):
        need = v0 / (1 - loss)     # required saturation of the remaining enzyme
        row.append(f"-{int(loss*100)}%: " + (f"pool x{(need/(1-need))/S0:.2f}" if need < 1 else "no steady state"))
    print(f"  e={e}: resting flux {v0:.2f} of capacity; " + "; ".join(row), f"; linear estimate for -5%: x{1+0.05/e:.2f}")
print("\nK3. Compensating a blocked receptor by number alone: number needed against number measured.")
for f in (0.2, 0.5, 0.65, 0.8):
    print(f"  blockade {f:.2f}: number needed x{1/(1-f):.2f}; with +20% and +40% number, signalling = {1.2*(1-f):.2f} and {1.4*(1-f):.2f} of rest")
print("\nK4. Integral feedback with a leak and with a bound on the integrator (x = u - z; dz/dt = k*x - leak*z; z <= zmax).")
for kappa in (4, 9, 49, np.inf):   # kappa = k/leak
    for u, zmax in ((0.3, np.inf), (0.3, 0.2), (0.8, 0.5)):
        z = u if np.isinf(kappa) else kappa * u / (1 + kappa)
        z = min(z, zmax); print(f"  k/leak={kappa}: u={u} zmax={zmax}: residual x/u = {(u - z)/u:.3f}")
