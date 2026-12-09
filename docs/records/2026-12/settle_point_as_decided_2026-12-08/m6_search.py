"""Search for a mixed-sign planted system (test values) in which a full step input from rest lands on different stable
steady states under: the undamped round, the flow at different rates, a ramp, and the prototype's Anderson mixing."""
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208")
import torch
from mechanistic_pathway_learning.models.exposure_ramp import anderson_fixed_point

def S(x, H, n):
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0
def dS(x, H, n):
    e = np.exp(-n * x); return (1.0 + H) * H * n * e / (1.0 + H * e) ** 2

rng = np.random.default_rng(7)
nn = 3
for trial in range(4000):
    H = rng.choice([1.0, 3.0, 10.0]); n = rng.choice([1.0, 2.0, 3.0])
    W = rng.normal(0, 1.5, size=(nn, nn)); np.fill_diagonal(W, 0)
    W[np.abs(W) < 0.3] = 0
    if np.linalg.eigvals(np.diag(np.full(nn, dS(0, H, n))) @ W).real.max() >= 0.9:
        continue  # rest must be stable at equal rates
    u = np.zeros(nn); u[0] = -1.0 * rng.choice([1, 2, 3])   # a loss at node 0, in input units
    F = lambda h: S(W @ h + u, H, n)
    ends = {}
    h = np.zeros(nn)
    for _ in range(3000): h = F(h)
    if np.abs(F(h) - h).max() < 1e-9: ends["round"] = h.copy()
    for d in [(1, 1, 1), (1, 1, 10), (10, 1, 1), (1, 10, 1)]:
        sol = solve_ivp(lambda t, z: np.asarray(d) * (F(z) - z), (0, 300), np.zeros(nn), rtol=1e-9, atol=1e-12)
        z = sol.y[:, -1]
        if np.abs(F(z) - z).max() < 1e-7: ends[f"flow {d}"] = z
    h = np.zeros(nn)
    for k in range(1, 21):
        for _ in range(2000): h = h + 0.5 * (F(W @ np.zeros(nn) * 0 + h) * 0 + S(W @ h + u * k / 20, H, n) - h)
    if np.abs(F(h) - h).max() < 1e-9: ends["ramp 20 levels"] = h.copy()
    res = anderson_fixed_point(lambda z: torch.as_tensor(F(z.numpy())), torch.zeros(nn, dtype=torch.float64), 1.0, 5, 1e-8, 1e-12, 60)
    if res.converged:
        z = res.state.numpy()
        J = np.diag(dS(W @ z + u, H, n)) @ W
        if np.linalg.eigvals(J).real.max() < 1: ends["Anderson m5"] = z
    vals = list(ends.values())
    if len(vals) >= 4:
        spread = max(np.abs(a - b).max() for a in vals for b in vals)
        if spread > 0.2:
            print(f"trial {trial}: H={H}, n={n}\nW=\n{np.round(W, 3)}\nu={u}")
            for k, v in ends.items():
                print(f"  {k:16s}: {np.round(v, 4)}")
            break
else:
    print("none found")
