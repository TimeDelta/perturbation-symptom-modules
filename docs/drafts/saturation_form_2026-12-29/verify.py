"""Numerical checks of the derivations in report.md. Pure numpy; no project code."""
import numpy as np
rng = np.random.default_rng(0)

def mm_abs(s, K, Vmax): return Vmax * s / (K + s)
def g_mm(u, H): return H * u / (H + 1 + u)                    # D1
def g_hill(u, H, n): return (1 + H) * (1 + u) ** n / (H + (1 + u) ** n) - 1   # D2
def g_exp(u, H): return (1 + H) * (1 - (H / (1 + H)) ** (1 + u)) - 1          # D6
def g_inh(u, rho, n=1): return (1 + rho) / (1 + rho * (1 + u) ** n) - 1       # D3

# D1: MM in deviation coordinates equals H u/(H+1+u), H = Vmax/v0 - 1
for _ in range(1000):
    K, Vmax, s0 = rng.uniform(0.1, 10, 3); u = rng.uniform(-1, 20)
    v0 = mm_abs(s0, K, Vmax); H = Vmax / v0 - 1
    assert np.isclose(mm_abs(s0 * (1 + u), K, Vmax) / v0 - 1, g_mm(u, H))
    n = rng.uniform(0.5, 4)
    hill = lambda s: Vmax * s**n / (K**n + s**n)
    Hn = Vmax / hill(s0) - 1
    assert np.isclose(hill(s0 * (1 + u)) / hill(s0) - 1, g_hill(u, Hn, n))
print("D1, D2 ok: MM and Hill in deviation coordinates")

for H in [0.1, 1, 9, 100]:
    assert np.isclose(g_mm(-1, H), -1) and np.isclose(g_mm(0, H), 0) and np.isclose(g_mm(1e12, H), H, rtol=1e-6)
    assert np.isclose(g_exp(-1, H), -1) and np.isclose(g_exp(0, H), 0) and np.isclose(g_exp(1e6, H), H)
    for n in [0.5, 2, 4]:
        assert np.isclose(g_hill(-1, H, n), -1) and np.isclose(g_hill(0, H, n), 0)
    e = 1e-6
    assert np.isclose((g_mm(e, H) - g_mm(-e, H)) / (2 * e), H / (H + 1))
    assert np.isclose((g_hill(e, H, 3) - g_hill(-e, H, 3)) / (2 * e), 3 * H / (H + 1))
    assert np.isclose((g_exp(e, H) - g_exp(-e, H)) / (2 * e), H * np.log(1 + 1 / H))
print("floor/rest/ceiling and rest slopes ok")
# H -> infinity limits
u = np.linspace(-1, 50, 7)
assert np.allclose(g_mm(u, 1e12), u, atol=1e-6) and np.allclose(g_hill(u, 1e14, 2), (1 + u) ** 2 - 1, rtol=1e-6, atol=1e-6)
assert np.allclose(g_exp(u, 1e9), u, atol=1e-5)
print("no-ceiling limits ok: MM->linear, Hill->power law, exp->linear")
# D3 inhibition: ceiling rho at u=-1, floor -1 at infinity
assert np.isclose(g_inh(-1, 0.25), 0.25) and np.isclose(g_inh(1e12, 0.25), -1)
# D4 composition closure
H1, H2 = 3.0, 5.0
u = np.linspace(-1, 100, 50)
assert np.allclose(g_mm(g_mm(u, H1), H2), g_mm(u, H1 * H2 / (H1 + H2 + 1)))
print("D4 ok: MM o MM = MM with H = H1H2/(H1+H2+1)")
# harmonic form without the +1 breaks the floor
H = 3.0; print("harmonic H u/(H+u) at u=-1, H=3:", H * -1 / (H - 1), "(below -1)")
# D5 log-coordinate elasticity of MM = H/(H+1+u) in (0,1]
for H in [0.5, 9]:
    uu = np.linspace(-0.999, 50, 200); e = 1e-6
    el = (np.log1p(g_mm(uu * (1 + e) + e, H)) - np.log1p(g_mm(uu, H))) / (np.log1p(uu * (1 + e) + e) - np.log1p(uu))
    assert np.allclose(el, H / (H + 1 + uu), rtol=1e-3) and el.max() <= 1 + 1e-6
# MM in log coordinates is a shifted logistic: 1+y = (1+H) * sigmoid(w - ln H), w = ln(1+u)
w = np.linspace(-8, 8, 30); H = 4.0
assert np.allclose(1 + g_mm(np.exp(w) - 1, H), (1 + H) / (1 + np.exp(-(w - np.log(H)))))
print("D5 ok: elasticity in (0,1]; MM is logistic in log input")

# D7 gradient through a chain of K saturated steps, first input huge
def chain_grad(g, dg, Hs, u0):
    u, grad = u0, 1.0
    for H in Hs:
        grad *= dg(u, H); u = g(u, H)
    return grad
d_mm = lambda u, H: H * (H + 1) / (H + 1 + u) ** 2
d_tanh = lambda u, H: (1 - np.tanh(u / H) ** 2)           # H*tanh(u/H) for u>0
g_tanh = lambda u, H: H * np.tanh(u / H)
d_exp = lambda u, H: (1 + H) * np.log(1 + 1 / H) * (H / (1 + H)) ** (1 + u)
Hs = [2.0] * 10
print("chain of 10 steps, H=2 each: d(out)/d(in) at first input u0")
for u0 in [0.0, 2.0, 10.0, 50.0]:
    print(f"  u0={u0:5.1f}  MM {chain_grad(g_mm, d_mm, Hs, u0):.3e}   sat-exp {chain_grad(g_exp, d_exp, Hs, u0):.3e}   H*tanh(u/H) {chain_grad(g_tanh, d_tanh, Hs, u0):.3e}")
# lower bound for steps after the first: input <= H_prev so slope >= H(H+1)/(H+1+H_prev)^2
print("  MM per-step slope lower bound for inner steps (H=2, H_prev=2):", d_mm(2.0, 2.0))

# D8 settling experiments -------------------------------------------------
def iterate(F, h0, alpha=1.0, iters=5000, tol=1e-10):
    h = h0.copy()
    for k in range(iters):
        hn = (1 - alpha) * h + alpha * F(h)
        if not np.all(np.isfinite(hn)): return k, None
        if np.max(np.abs(hn - h)) < tol: return k, hn
        h = hn
    return iters, None
# (a) positive loop of 3 nodes in product/log form with ceilings, loop exponent gain > 1 at rest? MM slope<1 so use Hill n=3
H, n = 4.0, 3.0
F = lambda h: g_hill(np.roll(h, 1) + np.array([0.3, 0, 0]) * (1 + np.roll(h, 1)), H, n)
print("positive 3-loop, Hill n=3, H=4 (rest gain 2.4 per step), undamped:", iterate(F, np.zeros(3)))
# (b) same loop with no ceiling (power law n=3): diverges
Fp = lambda h: (1 + np.roll(h, 1)) ** n * np.array([1.3, 1, 1]) - 1
h = np.zeros(3)
for k in range(8): h = Fp(h)
print("positive 3-loop, power law n=3, no ceiling, state after 8 iterations:", h, "(diverging)")
# and with loop exponent product < 1 (n=0.9 each): converges
Fq = lambda h: (1 + np.roll(h, 1)) ** 0.9 * np.array([1.3, 1, 1]) - 1
print("positive 3-loop, power law n=0.9, no ceiling:", iterate(Fq, np.zeros(3)), " closed form 1.3^(1/(1-0.729))-1 =", 1.3 ** (1 / (1 - 0.729)) - 1)
# (c) negative feedback 2-loop with gain > 1: undamped flips, damped converges to same fixed point
def Fneg(h, n=4.0, H=4.0):
    a = g_hill(h[1] + 0.5 * (1 + h[1]), H, n)       # node0 activated by node1 (perturbed x1.5)
    b = g_inh(h[0], 1.0, n)                          # node1 inhibited by node0
    return np.array([a, b])
print("negative 2-loop undamped:", iterate(Fneg, np.zeros(2))[1])
for a in [0.3, 0.1, 0.03]:
    k, r = iterate(Fneg, np.zeros(2), alpha=a, iters=20000); print(f"negative 2-loop damped alpha={a}:", k, r)
    if r is not None:
        e = 1e-6; J = np.array([(Fneg(r + e * np.eye(2)[j]) - Fneg(r - e * np.eye(2)[j])) / (2 * e) for j in range(2)]).T
        ev = np.linalg.eigvals(J); g = -J[0, 1] * J[1, 0]
        print("   eigenvalues of J_F at the fixed point:", ev, " loop gain g =", g, " bound alpha < 2/(1+g) =", 2 / (1 + g))
# (d) secant condition, ring of n identical first-order stages with total negative loop gain g
for nst in [2, 3, 4, 8]:
    for g in [0.5 / np.cos(np.pi / nst) ** nst if nst > 2 else 5.0, 2.0 / np.cos(np.pi / nst) ** nst if nst > 2 else 50.0]:
        A = -np.eye(nst); gain = g ** (1 / nst)
        for i in range(nst): A[i, (i - 1) % nst] = gain if i else -gain
        print(f"  ring n={nst} loop gain {g:9.2f}: max Re eig of ODE Jacobian {np.linalg.eigvals(A).real.max():+.3f}  (sec^n bound {'inf' if nst==2 else round(1/np.cos(np.pi/nst)**nst,2)})")
