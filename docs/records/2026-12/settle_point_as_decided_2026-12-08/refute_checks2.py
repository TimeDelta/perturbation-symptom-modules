"""Extra checks for refute.md (test values only). Run: python3 -I refute_checks2.py > refute_checks2_output.txt"""
import numpy as np
from scipy.optimize import least_squares, fsolve
def S(x, H=1.0, n=2.0): return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0
def mm(x, e): return e * x / (1.0 + (1.0 - e) * x)
print("== R13b D22 mean of two n=2 Hill curves (K 0.3 and 3), best single Hill, amplitude free")
x = np.logspace(-2, 2, 400); mix = 0.5 * x**2 / (0.09 + x**2) + 0.5 * x**2 / (9 + x**2)
r = least_squares(lambda p: p[0] * x**p[2] / (p[1]**p[2] + x**p[2]) - mix, [1, 1, 1], bounds=([0, 1e-3, .1], [5, 100, 10]))
print(f"max abs err {np.abs(r.fun).max():.4f}, params {np.round(r.x, 3)}")
print("== R16b double-negative MM loop with a SOFT floor (softplus), rest stable, second stable state")
e, g2 = 0.2, 2.0; g1 = 1.9 / mm(g2, e)
for kk in [8.0, 20.0]:
    sf = lambda s: -1 + np.logaddexp(0, kk * (s + 1)) / kk
    dsf = lambda s: 1 / (1 + np.exp(-kk * (s + 1)))
    dmm = lambda q: e / (1 + (1 - e) * q) ** 2
    F = lambda h: np.array([sf(-g1 * mm(h[1], e)), sf(-g2 * mm(h[0], e))])
    J = lambda h: np.array([[0, dsf(-g1 * mm(h[1], e)) * -g1 * dmm(h[1])], [dsf(-g2 * mm(h[0], e)) * -g2 * dmm(h[0]), 0]])
    rest = fsolve(lambda h: F(h) - h, [0.0, 0.0], xtol=1e-14)
    for start in [(0.0, 0.0), (-1.0, 2.0), (2.0, -1.0)]:
        h = np.array(start)
        for _ in range(40000): h = h + 0.1 * (F(h) - h)
        ev = np.linalg.eigvals(J(h))
        print(f"k={kk}, gains ({g1:.3f},{g2}), e={e}: from {start} -> {np.round(h, 4)}, J_Phi eig {np.round(ev, 4)}, residual {np.abs(F(h)-h).max():.1e}")
    print(f"   rest state {np.round(rest, 5)}, J_Phi at rest eig {np.round(np.linalg.eigvals(J(rest)), 4)}")
print("== R17b K3b with the stand-in H=1, n=1 on the reaction node only")
for e_loop in (0.5, 0.9):
    d = 0.9; yv = 0.0
    for _ in range(20000):
        yS = -d * yv; yv = yv + 0.1 * (S(-1 + e_loop * yS, 1.0, 1.0) - yv)
    print(f"e={e_loop}: y_v={yv:.4f}")
