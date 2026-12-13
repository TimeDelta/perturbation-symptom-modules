"""Pass SETTLE-LOOPS, 12 December 2026. Numerical checks of the derivations written out in the record
(settle_loops_reversal_and_sign_2026-12-12.md). Every number here is a test value, not physiology, except the gas
constant and the free energies quoted from Park et al. 2016, which are marked. Run: python -I derivation_checks.py"""
import numpy as np
rng = np.random.default_rng(0)
print("K1. Linear unbranched chain (Kacser-Burns kinetics v_i = E_i (S_{i-1} - S_i / K_i), fixed ends): flux against one enzyme's amount")
def chain_flux(E, K, x0=1.0, xn=0.0):
    # J = (x0 - xn / prod K) / sum_i 1 / (E_i prod_{j<i} K_j)
    pref = np.concatenate([[1.0], np.cumprod(K)[:-1]])
    return (x0 - xn / np.prod(K)) / np.sum(1.0 / (E * pref))
worst = 0.0
for trial in range(200):
    n = int(rng.integers(2, 9)); E = rng.uniform(0.2, 5, n); K = rng.uniform(0.3, 3, n); k = int(rng.integers(n))
    J0 = chain_flux(E, K); h = 1e-6; E2 = E.copy(); E2[k] *= 1 + h; C = (chain_flux(E2, K) / J0 - 1) / h
    for r in (0.0, 0.1, 0.5, 2.0, 10.0):
        E3 = E.copy(); E3[k] = max(E[k] * r, 1e-300); y = chain_flux(E3, K) / J0 - 1; x = r - 1
        worst = max(worst, abs(y - C * x / (1 + (1 - C) * x)))
print(f"   largest |exact - C x / (1 + (1 - C) x)| over 200 random chains and 5 changes: {worst:.2e} (C by a finite difference of 1e-6)")
print("   so the exact response to an enzyme change x is the hyperbola with the control coefficient C as its slope at rest; at x = -1 it is -1")
for C in (0.05, 0.2, 0.5525, 0.917):
    print(f"   C = {C}: 50 per cent loss exact {C*(-.5)/(1+(1-C)*(-.5)):+.4f}, linear {-.5*C:+.4f}; complete loss exact -1.0000, linear {-C:+.4f}")
print("K2. The reaction-substrate loop of the encoder: y_v = y_E + e y_S, y_S = -d y_v  =>  y_v = y_E / (1 + e d); C = 1 / (1 + e d)")
for e, d in ((0.9, 0.9), (0.3, 0.3), (0.9, 0.3), (0.33, 1.0), (0.33, 3.0), (0.05, 1.0)):
    print(f"   e = {e}, d = {d}: C = {1/(1+e*d):.4f}")
print("K3. Mass balance at a pool with consumers i (flux shares phi_i, elasticities e_i) and fixed supply: y_S = phi_k / sum(phi e) per unit loss at k")
for phi, e in (([1.0], [0.5]), ([0.5, 0.5], [0.5, 0.5]), ([0.1, 0.9], [0.5, 0.5]), ([0.1, 0.9], [0.9, 0.1])):
    phi, e = np.array(phi), np.array(e); k = 0
    yS = phi[k] / np.sum(phi * e); print(f"   shares {phi}, elasticities {e}: linear y_S = {yS:.3f}, linear y_v(k) = {-1 + e[k]*yS:+.3f} (the control coefficient of k on its own flux is {1 - e[k]*yS:.3f})")
print("K4. Continuous-time stability of loops: h' = D (W h - h)")
def maxre(W, D): return np.max(np.linalg.eigvals(np.diag(D) @ (W - np.eye(len(W)))).real)
worst = -1e9
for trial in range(2000):
    e, d = rng.uniform(0, 50, 2); D = 10 ** rng.uniform(-3, 3, 2)
    worst = max(worst, maxre(np.array([[0, -d], [e, 0]]), D))
print(f"   two-node negative loop, 2000 random gains up to 50 and rates over six decades: largest real part {worst:.3e} (never positive)")
def ring(n, g, sign=-1):
    W = np.zeros((n, n)); a = abs(g) ** (1 / n)
    for i in range(n): W[(i + 1) % n, i] = a
    W[0, n - 1] *= sign; return W
for n in (3, 4, 5, 8):
    lo, hi = 0.5, 1e4
    for _ in range(80):
        mid = (lo * hi) ** .5
        if maxre(ring(n, mid), np.ones(n)) > 0: hi = mid
        else: lo = mid
    print(f"   negative ring of {n} nodes, equal rates: unstable above loop gain {lo:.3f}; sec(pi/n)^n = {1/np.cos(np.pi/n)**n:.3f}")
lo, hi = 0.5, 1e4
for _ in range(80):
    mid = (lo * hi) ** .5
    if maxre(ring(3, mid), np.array([1, 1, 10.0])) > 0: hi = mid
    else: lo = mid
print(f"   negative ring of 3 nodes, rates 1, 1, 10: unstable above loop gain {lo:.2f}")
bad = 0
for trial in range(2000):
    n = int(rng.integers(2, 7)); g = rng.uniform(0, 3); D = 10 ** rng.uniform(-3, 3, n)
    bad += (maxre(ring(n, g, +1), D) > 0) != (g > 1)
print(f"   positive ring, 2000 random sizes, gains and rates: cases where instability differs from 'loop gain > 1': {bad}")
odd = flips = 0
for trial in range(20000):
    n = 3; W = rng.normal(0, 1.2, (n, n)); np.fill_diagonal(W, 0); D = 10 ** rng.uniform(-2, 2, n)
    s1, s2 = maxre(W, np.ones(n)) < 0, maxre(W, D) < 0
    p1 = int(np.sum(np.linalg.eigvals(W - np.eye(n)).real > 0)); p2 = int(np.sum(np.linalg.eigvals(np.diag(D) @ (W - np.eye(n))).real > 0))
    odd += (p1 - p2) % 2
    flips += s1 != s2
print(f"   random 3-node W, equal against random rates: classification differs in {flips} of 20000; cases where the number of unstable directions changes parity: {odd}")
print("   (det(D (W - I)) = det(D) det(W - I): the parity of the number of unstable directions does not depend on the rates, so a state with an odd")
print("    number of them, such as the middle state of a switch, is unstable at any rates, and the rates can change a verdict only through a complex pair)")
print("K5. A reversible mass-action step v = v_f - v_r, rho = v_r / v_f at rest = exp(dG / RT); RT at 310 K = 2.577 kJ/mol")
RT = 8.314462618e-3 * 310
for dG, what in ((-0.3, "Park 2016: 'roughly 10 to 9'"), (-1.0, "test value"), (-3.8, "Park 2016: pyruvate kinase, iBMK"), (-5.0, "Park 2016: 'substantially forward driven' threshold"), (-13.0, "Park 2016: PFK, upper"), (-25.0, "Park 2016: PFK, lower")):
    rho = np.exp(dG / RT)
    print(f"   dG = {dG:6.1f} kJ/mol ({what}): rho = {rho:.4f}; elasticity to substrate {1/(1-rho):8.2f}, to product {-rho/(1-rho):8.2f}; product fold-rise that reverses the net flux (substrate fixed) {1/rho:10.1f}")
print("   worked example of the analysis (S4): v_f = 2, v_r 1 -> 3: net 1 -> -1, fractional change", (2 - 3) / (2 - 1) - 1)
print("K6. Partial agonist D (efficacy eps relative to the endogenous agonist A = 1) against endogenous tone; response = (a + eps d) / (1 + a + d), a = A/K_A, d = D/K_D")
for eps in (0.25, 0.45, 0.9):
    row = []
    for E0 in (0.05, 0.2, 0.4, 0.6, 0.95):
        a = E0 / (1 - E0); d = 9.0  # 90 per cent occupancy in the absence of A
        row.append(f"tone {E0}: {((a + eps*d)/(1 + a + d))/E0 - 1:+.2f}")
    print(f"   eps = {eps}: fractional change of receptor activation at d = 9: " + "; ".join(row))
print("   the sign is that of (eps - E0): the response moves towards eps from either side")
print("K7. One metabolite acting on one reaction through an activating site (K) and an inhibiting site (Ki): product law against a sum of two edge maps")
K, Ki = 50.0, 400.0
for S0 in (20.0, 100.0, 300.0):
    e, i = K / (K + S0), S0 / (Ki + S0)
    xs = np.linspace(-0.99, 20, 400001); S = S0 * (1 + xs)
    exact = (S / (K + S) * Ki / (Ki + S)) / (S0 / (K + S0) * Ki / (Ki + S0)) - 1
    f = e * xs / (1 + (1 - e) * xs); g = -i * xs / (1 + i * xs)
    summed = f + g; prod = (1 + f) * (1 + g) - 1
    print(f"   S0 = {S0}: e = {e:.3f}, i = {i:.3f}; exact peak at S = {S[np.argmax(exact)]:.1f} (sqrt(K Ki) = {(K*Ki)**.5:.1f}); product of edge maps differs from exact by at most {np.max(np.abs(prod-exact)):.1e}; "
          f"sum of edge maps peaks at S = {S[np.argmax(summed)]:.1f}, slope at rest {e - i:+.3f}, value at 3 S0: exact {np.interp(2, xs, exact):+.3f}, sum {np.interp(2, xs, summed):+.3f}")
print("K8. Three-node negative ring with rates k1, k2, k3: the loop gain above which rest is unstable is (k1 + k2)(k2 + k3)(k3 + k1) / (k1 k2 k3)")
for ks in ((1, 1, 1), (1, 1, 10), (1, 10, 100), (1, 27, 1e4), (1, 1, 1e4)):
    ks = np.array(ks, float); lo, hi = 0.5, 1e12
    for _ in range(200):
        mid = (lo * hi) ** .5
        if maxre(ring(3, mid), ks) > 0: hi = mid
        else: lo = mid
    formula = (ks[0] + ks[1]) * (ks[1] + ks[2]) * (ks[2] + ks[0]) / np.prod(ks)
    print(f"   rates {ks.tolist()}: bisection {lo:.4g}, formula {formula:.4g}")
print("   (27 is the ratio of a protein lifetime of 8.12 days to an mRNA half-life of 7.1 h, the two medians quoted in the record; 1e4 stands for a step of minutes against days)")
