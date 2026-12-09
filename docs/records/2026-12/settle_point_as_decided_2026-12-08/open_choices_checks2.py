"""Second set of checks for open_choices (derived here; test values)."""
import numpy as np
from scipy.optimize import brentq

def mm(x, e):
    return e * x / (1.0 + (1.0 - e) * x)

def stand_in(x, H, n):
    return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0

def roots(F, lo, hi, m=400001):
    grid = np.linspace(lo, hi, m)
    g = F(grid) - grid
    idx = np.where(np.sign(g[:-1]) != np.sign(g[1:]))[0]
    return [brentq(lambda z: F(z) - z, grid[i], grid[i + 1]) for i in idx]

print("== D1 positive two-edge loop, MM edges (concave on x>-1) with edge gain a: h = a*mm(a*mm(h))")
e = 0.75
for a in (0.9, 1.2, 1.5):
    F = lambda h: a * mm(a * mm(h, e), e)
    rs = roots(F, -0.999999, 50)
    slope = (a * e) ** 2
    print(f"a={a}: loop slope at rest {(slope):.3f}; roots in (-1, 50): {[round(r,4) for r in rs]}")
print("   at the floor: mm(-1)=-1 for any e, so with a=1 the floor h=-1 is itself a steady state of the loop:",
      mm(mm(-1.0, e), e))

print("== D2 the stand-in's steepest slope lies above rest when H>1: x* = ln(H)/n, slope there n(1+H)/4")
for H, n in ((0.5, 1.0), (1.0, 1.0), (3.0, 1.0)):
    xs = np.linspace(-5, 5, 200001)
    sl = np.gradient(stand_in(xs, H, n), xs)
    print(f"H={H}, n={n}: argmax slope {xs[np.argmax(sl)]:+.4f} (ln H / n = {np.log(H)/n:+.4f}), max slope {sl.max():.4f}, slope at rest {n*H/(1+H):.4f}")

print("== D3 MM slope is largest at the floor: f'(x)=e/(1+(1-e)x)^2, f'(-1)=1/e")
for e in (0.75, 0.067):
    print(f"e={e}: f'(0)={e}, f'(-1)={1/e:.3f}, ratio {1/e**2:.1f}")

print("== D4 node-level map with 1 input vs edge-level, sequence of complete losses along a chain of 3 single-input nodes")
x = -1.0
node = x; edge = x
for k in range(3):
    node = stand_in(node, 3.0, 1.0)
    edge = mm(edge, 0.75)
print(f"after 3 steps from -1: node-level stand-in {node:+.4f}; MM edges {edge:+.4f}")
