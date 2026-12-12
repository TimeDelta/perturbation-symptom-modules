"""Derivation checks for docs/records/2026-12/settle_products_and_ratios_2026-12-12.md (pass SETTLE-PRODUCTS, 12 December 2026).

Every number here is arithmetic on a stated law with test values, or on constants the repository already holds
(mechanistic_pathway_learning/graph/membrane_potential.py, Düsterwald et al. 2018). Nothing here is a measurement on a
graph. Run: python docs/records/2026-12/settle_products_and_ratios_2026-12-12_checks.py
"""
import math

print("K1. A pool cleared by an inhibited step: 1 + y_S = 1 / (1 - f*phi) for first-order clearance (phi = the step's share of clearance at rest);")
print("    the first-order (summed) value is f*phi. With one saturable (Michaelis-Menten) consumer of elasticity e: y_S = f / (e - f), no steady state for f >= e.")
for phi in (1.0, 0.8, 0.5):
    print("    phi", phi, [(f, round(1 / (1 - f * phi) - 1, 3) if f * phi < 1 else "none", round(f * phi, 3)) for f in (0.2, 0.5, 0.8, 0.9, 1.0)])
for e in (1.0, 0.9, 0.5):
    row = []
    for f in (0.2, 0.5, 0.8):
        # direct solve of (1-f) * S/(K+S) = S0/(K+S0), S0 = 1, K from e = K/(K+S0)
        if e < 1:
            K = e / (1 - e); q = (1 / (K + 1)) / (1 - f)
            direct = (K * q / (1 - q) - 1) if q < 1 else None
        else:
            direct = 1 / (1 - f) - 1
        closed = f / (e - f) if f < e else None
        assert (direct is None) == (closed is None) and (direct is None or abs(direct - closed) < 1e-9)
        row.append((f, "none" if closed is None else round(closed, 3)))
    print("    saturable consumer, e", e, row)

print("K2. Sum against product at a reaction v = E * g(S) with a linear substrate term (e = 1): product (1+x)(1+y)-1, sum x+y.")
for x, y in ((-0.5, 1.0), (-0.8, 1.0), (-0.8, 4.0), (-1.0, 1.0), (-0.5, -0.5), (0.5, -0.5)):
    print("    enzyme", x, "substrate", y, "product", round((1 + x) * (1 + y) - 1, 3), "sum", round(x + y, 3))

print("K3. A two-member complex at binding equilibrium: [AB] = ((A+B+K) - sqrt((A+B+K)^2 - 4AB))/2, rest A = B = 1.")
def ab(A, B, K): return ((A + B + K) - math.sqrt((A + B + K) ** 2 - 4 * A * B)) / 2
for K in (0.001, 1.0, 1000.0):
    r = ab(1, 1, K)
    cases = {"A halved": ab(0.5, 1, K) / r - 1, "both halved": ab(0.5, 0.5, K) / r - 1, "A halved, B doubled": ab(0.5, 2, K) / r - 1}
    print("    Kd/A0", K, {k: round(v, 3) for k, v in cases.items()})
print("    minimum:", {"A halved": -0.5, "both halved": -0.5, "A halved, B doubled": -0.5}, " product:", {"A halved": -0.5, "both halved": -0.75, "A halved, B doubled": 0.0})

print("K4. A modulator that multiplies a ligand's affinity by alpha (allosteric ternary complex model, saturating modulator):")
print("    fold change of the ligand's occupancy = alpha / (1 + theta0 (alpha - 1)); a plain product would give alpha at every theta0.")
for alpha in (3.0, 10.0):
    print("    alpha", alpha, [(t, round(alpha / (1 + t * (alpha - 1)), 3)) for t in (0.01, 0.1, 0.5, 0.9)])
    for t in (0.1, 0.5):  # direct check
        L = t / (1 - t); assert abs((alpha * L / (alpha * L + 1)) / t - alpha / (1 + t * (alpha - 1))) < 1e-12

print("K5. Operational model (Black and Leff 1983): E/Em = tau*theta / (1 + tau*theta), tau = R0/KE. Receptor number halved, at full occupancy and at theta = 0.2:")
for tau in (0.1, 1.0, 10.0, 100.0):
    out = []
    for th in (1.0, 0.2):
        E = lambda tt: tt * th / (1 + tt * th)
        out.append((th, round(E(tau / 2) / E(tau) - 1, 3), "elasticity", round(1 / (1 + tau * th), 3)))
    print("    tau", tau, out)

print("K6. Membrane potential, constants as held in membrane_potential.py (Duesterwald et al. 2018: g Na 20, K 70, Cl 20 uS/cm2; Vm -72.6, EK -95.1, ECl -83.8 mV):")
g = {"Na+": 20.0, "K+": 70.0, "Cl-": 20.0}; V0 = -72.6
E = {"K+": -95.1, "Cl-": -83.8, "Na+": 8.31446 * 310.15 / 96485.33 * 1000 * math.log(145.0 / 14.0)}
gt = sum(g.values())
print("    E_Na from the held concentrations: %.1f mV; conductance shares:" % E["Na+"], {k: round(v / gt, 3) for k, v in g.items()})
for ion in g:
    for f in (0.5, 0.8, 1.0):
        lin = -f * g[ion] * (E[ion] - V0) / gt; exact = -f * g[ion] * (E[ion] - V0) / (gt - f * g[ion])
        print("    block %.0f%% of the %s conductance: exact %+.1f mV, linearised %+.1f mV, factor %.2f" % (100 * f, ion, exact, lin, exact / lin))
print("    (the exact value uses dV = -f g_k (E_k - V) / (g_tot - f g_k), the other conductances and every E_k held; the pump current and pool changes are left out)")

print("K7. Two co-substrates, both required: random-order independent binding v ~ a/(1+a) * b/(1+b) against ping-pong v ~ ab/(a + b + ab) (a, b in units of their Km).")
def rnd(a, b): return a / (1 + a) * b / (1 + b)
def pp(a, b): return a * b / (a + b + a * b)
for a0 in (0.1, 1.0, 10.0):
    out = []
    for fa, fb in ((0.5, 1.0), (0.5, 2.0), (0.0, 2.0)):
        out.append(((fa, fb), round(rnd(a0 * fa, a0 * fb) / rnd(a0, a0) - 1, 3), round(pp(a0 * fa, a0 * fb) / pp(a0, a0) - 1, 3)))
    print("    rest a = b =", a0, "(factors on a, b), random-order, ping-pong:", out)

print("K8. Independent regulator prefactors (Liebermeister and Klipp 2006, eqs 4 and 5) in fractional units: inhibitor factor 1/(1 + theta x), theta = d0/(kI + d0) in (0, 1);")
print("    it stays positive for every x >= -1 (pole at x = -1/theta <= -1). Two inhibitors at theta 0.5, each doubled (x = 1): product against a sum of their edge maps.")
f = lambda th, x: 1 / (1 + th * x) - 1
print("    product", round((1 + f(0.5, 1)) ** 2 - 1, 3), "sum", round(2 * f(0.5, 1), 3), "; each raised tenfold (x = 9): product", round((1 + f(0.5, 9)) ** 2 - 1, 3), "sum", round(2 * f(0.5, 9), 3), "(the sum is below the floor)")

print("K9. A competitive blocker against an endogenous ligand at one site (shared denominator): ligand occupancy a/(1 + a + b).")
print("    Blocker occupancy without the ligand B = b/(1+b); ligand's resting occupancy theta0 = a/(1+a). Change of the ligand's occupancy, ligand level unchanged, against -B (the product reading):")
for theta0 in (0.09, 0.19, 0.5, 0.9):
    a = theta0 / (1 - theta0); out = []
    for B in (0.65, 0.8):
        b = B / (1 - B); out.append((B, round((a / (1 + a + b)) / theta0 - 1, 3)))
    print("    theta0", theta0, out)
print("    and with the ligand's level raised by y (feedback), at theta0 = 0.09, B = 0.8: ratio against product (1 - B)(1 + y) - 1:")
a0 = 0.09 / 0.91; b = 4.0
for y in (0.5, 1.0, 2.5):
    a = a0 * (1 + y); print("    y", y, "ratio", round((a / (1 + a + b)) / 0.09 - 1, 3), "product", round(0.2 * (1 + y) - 1, 3), "sum -B + y:", round(-0.8 + y, 3))
