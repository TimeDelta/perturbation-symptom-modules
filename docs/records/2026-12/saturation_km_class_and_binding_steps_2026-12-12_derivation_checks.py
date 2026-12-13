"""Numerical checks of the three derivations written out in the record (pass SAT-C, 12 December 2026).

D1  Two hyperbolic steps in series are one hyperbola: y = x/(x+K1), z = y/(y+K2)
    gives z = zmax x/(x+K), zmax = 1/(1+K2), K = K1 K2/(1+K2) < K1.
D2  A node held by production against a Michaelis-Menten consumer has load rho = v0/V = S0/(K+S0) = 1 - e, where
    e = K/(K+S0) is the consuming edge's elasticity at rest; its slope at rest to production, 1/(1-rho), equals 1/e.
D3  A Hill edge of coefficient n has elasticity at rest e_n = n K^n/(K^n + S0^n), which exceeds 1 when
    S0 < K (n-1)^(1/n); the fractional map is f(x) = (1+x)^n (1+h)/(1+h(1+x)^n) - 1 with h = (S0/K)^n.
"""
import random

random.seed(0)
worst = 0.0
for _ in range(10000):
    k1, k2, x = (10 ** random.uniform(-3, 3) for _ in range(3))
    y = x / (x + k1)
    z = y / (y + k2)
    closed = (1 / (1 + k2)) * x / (x + k1 * k2 / (1 + k2))
    worst = max(worst, abs(z - closed) / closed)
print("D1 largest relative difference over 10,000 draws:", f"{worst:.2e}")

worst = 0.0
for _ in range(10000):
    k, s0, vmax = (10 ** random.uniform(-3, 3) for _ in range(3))
    v0 = vmax * s0 / (k + s0)
    rho, e = v0 / vmax, k / (k + s0)
    step = 1e-8
    s1 = k * v0 * (1 + step) / (vmax - v0 * (1 + step))  # steady state at production v0 (1 + step)
    slope = (s1 / s0 - 1) / step
    worst = max(worst, abs(rho - (1 - e)), abs(slope * e - 1) if e > 1e-2 else 0.0)
print("D2 largest of |rho - (1 - e)| and |slope e - 1| (e > 0.01):", f"{worst:.2e}")

worst = 0.0
for _ in range(10000):
    k, s0 = (10 ** random.uniform(-1, 1) for _ in range(2))  # S0/K within 100-fold, so the finite difference keeps its digits
    n = random.choice((1, 1.5, 2, 3, 4))
    rate = lambda s: s ** n / (k ** n + s ** n)
    step = 1e-6
    numeric = (rate(s0 * (1 + step)) / rate(s0) - 1) / step
    closed = n * k ** n / (k ** n + s0 ** n)
    h, x = (s0 / k) ** n, random.uniform(-0.99, 3)
    f_closed = (1 + x) ** n * (1 + h) / (1 + h * (1 + x) ** n) - 1
    f_numeric = rate(s0 * (1 + x)) / rate(s0) - 1
    worst = max(worst, abs(numeric - closed) / closed if closed > 1e-3 else 0.0, abs(f_closed - f_numeric))
print("D3 largest difference (elasticity, relative where above 0.001; map, absolute):", f"{worst:.2e}")
for n in (1, 2, 3, 4):
    print(f"   n = {n}: e_n at S0/K = 0.1, 0.5, 1, 2, 10:", ", ".join(f"{n / (1 + r ** n):.3f}" for r in (0.1, 0.5, 1, 2, 10)))
