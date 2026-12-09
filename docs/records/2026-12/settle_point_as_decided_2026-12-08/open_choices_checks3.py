"""Third set of checks for open_choices (derived here; test values)."""
import numpy as np

def stand_in(x, H, n):
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0

def hill_edge(x, n, theta):
    s = (1.0 + x) ** n
    return s / ((1.0 - theta) + theta * s) - 1.0

print("== E1 the stand-in equals the Hill edge written in the log fold change L = ln(1+x) of its source")
for n, theta in ((1.0, 0.25), (2.0, 0.5), (3.0, 0.1)):
    H = (1 - theta) / theta
    xs = np.array([-0.99, -0.5, 0.0, 0.7, 5.0])
    diff = np.max(np.abs(stand_in(np.log1p(xs), H, n) - hill_edge(xs, n, theta)))
    print(f"n={n}, theta={theta}, H={H:.3f}: max |S(ln(1+x)) - Hill(x)| = {diff:.2e}")

print("== E2 Hill inflection in the ligand at S = K((n-1)/(n+1))^(1/n); position relative to rest S0")
for n, theta in ((2.0, 0.25), (2.0, 0.75), (4.0, 0.5)):
    # S0/K = (theta/(1-theta))^(1/n)
    S0_over_K = (theta / (1 - theta)) ** (1 / n)
    Sinf_over_K = ((n - 1) / (n + 1)) ** (1 / n)
    x_inf = Sinf_over_K / S0_over_K - 1
    xs = np.linspace(-0.999, 6, 400001)
    d2 = np.gradient(np.gradient(hill_edge(xs, n, theta), xs), xs)
    x_num = xs[np.argmin(np.abs(d2[1000:-1000])) + 1000]
    print(f"n={n}, theta={theta}: inflection at x={x_inf:+.4f} (numerical {x_num:+.4f}); above rest: {x_inf > 0}")

print("== E3 isozymes: a reaction with k catalysts, one lost (x=-1 on one edge, gain g=0.8)")
g = 0.8
for k in (1, 2, 5):
    print(f"k={k}: no divisor, unit weights: {g*(-1):+.3f}; divisor k (shares 1/k): {g*(-1)/k:+.3f}")

print("== E4 Hill inflection above rest iff theta < (n-1)/(2n)")
for n, theta in ((2.0, 0.1), (2.0, 0.24), (2.0, 0.26), (4.0, 0.3)):
    x_inf = ((n - 1) / (n + 1)) ** (1 / n) / (theta / (1 - theta)) ** (1 / n) - 1
    print(f"n={n}, theta={theta}: inflection x={x_inf:+.4f}; theta<(n-1)/(2n)={theta < (n-1)/(2*n)}")

print("== E5 two-node positive loop of Hill edges (n=2, theta=0.1), edge gain a, rest stable? second stable state?")
from scipy.optimize import brentq
n, theta = 2.0, 0.1
e0 = n * (1 - theta)
for a in (0.5, 0.6, 0.7):
    F = lambda h: a * hill_edge(a * hill_edge(h, n, theta), n, theta)
    grid = np.linspace(-0.999, 200, 400001)
    gv = F(grid) - grid
    idx = np.where(np.sign(gv[:-1]) != np.sign(gv[1:]))[0]
    rs = [brentq(lambda z: F(z) - z, grid[i], grid[i + 1]) for i in idx]
    out = []
    for r in rs:
        dF = (F(r + 1e-6) - F(r - 1e-6)) / 2e-6
        out.append((round(r, 4), bool(dF < 1)))
    print(f"a={a}: slope at rest (a e)^2 = {(a*e0)**2:.3f}; roots (h, stable as a scalar map): {out}")
