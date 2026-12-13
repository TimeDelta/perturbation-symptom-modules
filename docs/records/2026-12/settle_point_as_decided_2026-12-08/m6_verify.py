"""Verify the M6 search example (test values): residual and Jacobian at each landing state, without relaxing."""
import numpy as np
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp
def S(x, H, n): return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0
def dS(x, H, n):
    e = np.exp(-n * x); return (1.0 + H) * H * n * e / (1.0 + H * e) ** 2
H, n = 10.0, 2.0
W = np.array([[0, 1.754, 1.515], [0.351, 0, 1.414], [0, -3.799, 0]])
u = np.array([-3.0, 0, 0])
F = lambda z: S(W @ z + u, H, n)
ev0 = np.linalg.eigvals(np.diag(np.full(3, dS(0, H, n))) @ W)
print("rest at u=0: J_Phi eigenvalues", np.round(ev0, 4), "max Re", round(ev0.real.max(), 4), "max |eig|", round(abs(ev0).max(), 4))
sol = solve_ivp(lambda t, z: F(z) - z, (0, 300), np.zeros(3), rtol=1e-11, atol=1e-13)
low = fsolve(lambda z: F(z) - z, sol.y[:, -1], xtol=1e-14)
high = fsolve(lambda z: F(z) - z, [10.0, 8.55, -1.0], xtol=1e-14)
for name, z in [("flow from rest (equal rates)", low), ("undamped round / ramp", high)]:
    J = np.diag(dS(W @ z + u, H, n)) @ W
    ev = np.linalg.eigvals(J)
    print(f"{name}: state {np.round(z, 5)}, residual {np.abs(F(z) - z).max():.1e}, J_Phi eig {np.round(ev, 4)}, "
          f"max Re {ev.real.max():.4f} (registered test: stable if < 1), max |eig| {abs(ev).max():.4f} (undamped round settles if < 1)")
# the flow at equal rates over time: does it stay at the low state?
sol2 = solve_ivp(lambda t, z: F(z) - z, (0, 2000), low + 1e-6, rtol=1e-11, atol=1e-13)
print("flow continued from the low state (+1e-6) for t = 2000 ends at", np.round(sol2.y[:, -1], 5))
for step in [1.0, 0.5, 0.2, 0.05]:
    z = low + 1e-9
    for _ in range(int(400 / step)): z = z + step * (F(z) - z)
    print(f"stepped relaxation, step {step}, from the low state: ends at {np.round(z, 4)}")
def S1(x): return 2.0 / (1.0 + np.exp(-2.0 * x)) - 1.0
c = 2.5; h = np.array([0.3, 0.27])
for _ in range(2000): h = np.array([S1(-c * h[1]), S1(-c * h[0])])
h2 = np.array([S1(-c * h[1]), S1(-c * h[0])])
print("C8 toggle, undamped round, two consecutive iterates:", np.round(h, 4), np.round(h2, 4))
