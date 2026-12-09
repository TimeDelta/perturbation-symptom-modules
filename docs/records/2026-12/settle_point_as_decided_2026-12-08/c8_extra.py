"""C8 extra (test values): the toggle from a start near its saddle, solved the way the prototype does it."""
import sys
import numpy as np
sys.path.insert(0, "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208")
import torch
from mechanistic_pathway_learning.models.exposure_ramp import anderson_fixed_point
def S1(x): return 2.0 / (1.0 + np.exp(-2.0 * x)) - 1.0
def dS1(x): return 4 * np.exp(-2 * x) / (1 + np.exp(-2 * x)) ** 2
c = 2.5
F = lambda h: np.array([S1(-c * h[1]), S1(-c * h[0])])
for start in [(0.30, 0.27), (0.05, 0.04)]:
    res = anderson_fixed_point(lambda z: torch.as_tensor(F(z.numpy())), torch.tensor(start, dtype=torch.float64), 1.0, 5, 1e-8, 1e-12, 60)
    z = res.state.numpy()
    J = np.array([[0, -c * dS1(-c * z[1])], [-c * dS1(-c * z[0]), 0]])
    ev = np.linalg.eigvals(J)
    print(f"start {start}: Anderson converged={res.converged} at {np.round(z, 4)}, J_Phi eig {np.round(ev, 4)} (max Re {ev.real.max():.3f}: {'unstable' if ev.real.max() >= 1 else 'stable'})")
    h = np.array(start)
    tr = []
    for _ in range(400):
        h = F(h); tr.append(h)
    tr = np.array(tr[-50:])
    print(f"  undamped round: late range {np.round(tr.max(0) - tr.min(0), 4)}, midrange {np.round((tr.max(0) + tr.min(0)) / 2, 4)} (the saddle)")
