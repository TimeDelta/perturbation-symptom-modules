"""Arithmetic behind the record settle_fixed_quantities_and_pools_2026-12-12.md (pass SETTLE-FIXED, 12 December 2026).
Every input is either a value quoted in the record from a source (marked SOURCED, with the source named there) or a
test value (marked TEST). Run: python settle_fixed_quantities_and_pools_2026-12-12_checks.py > ..._checks.txt"""
import math

print("== F1. A competitive antagonist against its endogenous agonist (Q3 a) ==")
# One site, agonist at l = L/K_L, antagonist at b = C/K_B. Agonist occupancy l/(1+l+b); antagonist occupancy b/(1+l+b).
for base_occ, label in ((0.09, "controls, Abi-Dargham 2000 (SOURCED 9%)"), (0.19, "untreated schizophrenia (SOURCED 19%)")):
    l = base_occ / (1 - base_occ)
    for ant_occ in (0.65, 0.70, 0.80):  # TEST values in the range PET studies report for antipsychotics
        b = ant_occ * (1 + l) / (1 - ant_occ)  # antagonist occupancy measured in vivo, tone present
        no_tone = b / (1 + b)                  # what C/(C+Kd) gives with no agonist
        exact = (l / (1 + l + b)) / (l / (1 + l)) - 1
        print(f"  baseline agonist occupancy {base_occ:.2f} ({label}); in vivo antagonist occupancy {ant_occ:.2f}: "
              f"l={l:.3f} b={b:.3f}; C/(C+Kd) without tone {no_tone:.3f}; exact change of agonist occupancy {exact:+.3f}")
        for rise in (0.5, 1.0, 2.5):           # TEST: tone up 50%, 100%, 250% (the last is the SSRI meta-analysis's 350% of baseline)
            l2 = l * (1 + rise)
            exact2 = (l2 / (1 + l2 + b)) / (l / (1 + l)) - 1
            e = 1 - base_occ                   # slope at rest of the agonist's own binding edge, 1 - occupancy
            additive = -ant_occ + e * rise
            mm_edge = -ant_occ + e * rise / (1 + (1 - e) * rise)
            print(f"      tone +{rise*100:.0f}%: exact {exact2:+.3f}; additive node {additive:+.3f}; with a Michaelis-Menten edge map {mm_edge:+.3f}; "
                  f"product (1-occ)(1+f)-1 with f the edge map {(1-ant_occ)*(1+e*rise/(1+(1-e)*rise))-1:+.3f}")

print("\n== F2. State-dependent block: occupancy against the inactivated share (Q3 b) ==")
# Modulated receptor, slow binding at equilibrium: K_app = 1 / ((1-h)/K_R + h/K_I), h the inactivated share without the compound.
for name, K_I, K_R in (("lamotrigine (SOURCED K_I 7 uM, K_R > 200 x K_I: 1400 uM used as the lower bound)", 7.0, 1400.0),
                       ("phenytoin (SOURCED K_I 7 uM; K_R not in the abstract: 1400 uM TEST)", 7.0, 1400.0),
                       ("carbamazepine (SOURCED K_I 25 uM; K_R TEST 5000 uM)", 25.0, 5000.0)):
    for C in (4.0, 8.0, 30.0):  # TEST free concentrations, uM
        row = []
        for h in (0.08, 0.19, 0.36, 0.57):  # inactivated shares of Nav1.1 and Nav1.6 at -72.6 mV (SOURCED 0.083, 0.189) and after +5 mV (computed in F3)
            K_app = 1 / ((1 - h) / K_R + h / K_I)
            row.append(f"h={h:.2f}: {C/(C+K_app):.3f}")
        print(f"  {name}, C={C:g} uM -> occupancy  " + "; ".join(row))

print("\n== F3. Available (non-inactivated) share against the settled potential (Q3 d) ==")
def avail(V, Vh, k): return 1 / (1 + math.exp((V - Vh) / k))
rows = (("Nav1.1 (Qiao 2014, SOURCED Vh -59.4, k 5.5)", -59.4, 5.5), ("Nav1.2 (SOURCED -60.5, 4.9)", -60.5, 4.9),
        ("Nav1.3 (SOURCED -58.6, 5.9)", -58.6, 5.9), ("Nav1.6 (SOURCED -64.3, 5.7)", -64.3, 5.7))
for name, Vh, k in rows:
    a0 = avail(-72.6, Vh, k)
    print(f"  {name}: " + "; ".join(f"{V:+.1f} mV: {avail(V, Vh, k):.3f} ({avail(V, Vh, k)/a0-1:+.1%})" for V in (-82.6, -77.6, -72.6, -70.6, -67.6, -62.6)))
print("  T-type, from the registered share at -72.6 mV alone (SOURCED shares; slope k TEST 5 and 7 mV, the range the 37e check quotes):")
for name, a0 in (("Cav3.1 (Chemin 2002) 0.428", 0.428), ("Cav3.2 0.381", 0.381), ("Cav3.3 0.613", 0.613), ("Cav3.2 native DRG 0.47", 0.47)):
    for k in (5.0, 7.0):
        logit = math.log(a0 / (1 - a0))
        print(f"    {name}, k={k:g}: " + "; ".join(f"{dV:+d} mV: {1/(1+math.exp(-(logit - dV/k))):.3f} ({(1/(1+math.exp(-(logit - dV/k))))/a0-1:+.1%})" for dV in (-10, -5, -2, 2, 5, 10)))
print("  local sensitivity d ln(a)/dV = -(1-a)/k, per mV: " + "; ".join(f"a={a:.2f},k={k:g}: {-(1-a)/k:+.3f}" for a, k in ((0.917, 5.5), (0.811, 5.7), (0.428, 5.0), (0.428, 7.0))))

print("\n== F4. Ion state and trapping against a pH shift (Q3 c) ==")
for pKa in (8.0, 9.5):  # TEST pKa of a monobasic amine
    for pH0, d in ((7.2, -0.18), (7.4, -0.10), (4.75, +0.5)):
        n0 = 1 / (1 + 10 ** (pKa - pH0)); n1 = 1 / (1 + 10 ** (pKa - (pH0 + d)))
        print(f"  base pKa {pKa}: neutral fraction at pH {pH0} {n0:.5f}, at pH {pH0+d:.2f} {n1:.5f} ({n1/n0-1:+.1%})")
for pKa in (8.0, 9.5):
    for cyt, lys in ((7.2, 4.75), (7.02, 4.75), (7.2, 5.25)):
        ratio = (1 + 10 ** (pKa - lys)) / (1 + 10 ** (pKa - cyt))
        print(f"  base pKa {pKa}: lysosome/cytosol ratio at cytosol pH {cyt}, lysosome pH {lys} (SOURCED resting 4.7-4.8): {ratio:.0f}")

print("\n== F5. The membrane-potential row: what a sustained ion current does, from the repository's own constants (Q11) ==")
RT_F = 8.31446 * 310.15 / 96485.33 * 1000.0
g = {"Na": 20.0, "K": 70.0, "Cl": 20.0}; gtot = sum(g.values())               # uS/cm2, Duesterwald 2018 Table 1 (SOURCED, in membrane_potential.py)
conc = {"Na": (145.0, 14.0), "K": (3.5, 122.9), "Cl": (119.0, 5.2)}; z = {"Na": 1, "K": 1, "Cl": -1}
E = {i: RT_F / z[i] * math.log(conc[i][0] / conc[i][1]) for i in g}
Vrest = -72.6
print(f"  RT/F {RT_F:.2f} mV; E_Na {E['Na']:+.1f}, E_K {E['K']:+.1f}, E_Cl {E['Cl']:+.1f} mV; 1/g_total {1000/gtot:.2f} mV per uA/cm2")
I_Na_leak = g["Na"] * (Vrest - E["Na"]) / 1000.0   # uA/cm2, negative = inward
print(f"  resting Na+ leak current {I_Na_leak:+.2f} uA/cm2 (inward); a 3Na:2K pump returning it carries {-I_Na_leak/3:.2f} uA/cm2 outward, "
      f"worth {I_Na_leak/3*1000/gtot:+.1f} mV (the module's own -72.6 against -64.4 passive: -8.2 mV)")
# response matrix d ln[ion]_i per uA/cm2 of sustained inward flux of the row's ion (SOURCED: record of 7 November 2026, section 1)
M = {"Na": {"Na": 0.0995, "K": -0.0109, "Cl": 0.1366}, "K": {"Na": -0.0248, "K": 0.0035, "Cl": 0.1990}, "Cl": {"Na": 0.0126, "K": 0.0014, "Cl": 0.8330}}
coef = {i: -(g[i] / gtot) * RT_F / z[i] for i in g}   # dV per unit fractional change of the cytosolic pool
print("  pool coefficients, mV per unit fractional change of the cytosolic pool: " + ", ".join(f"{i} {coef[i]:+.2f}" for i in g))
pump_coef = -24.5  # mV per unit fractional change in cytosolic Na+ (SOURCED: decision 9.112, 'the pump's own current')
for ion in ("Na", "K"):
    direct = 1000 / gtot
    own = coef[ion] * M[ion][ion]
    cross = sum(coef[j] * M[ion][j] for j in g if j != ion)
    pump = pump_coef * M[ion]["Na"]
    print(f"  1 uA/cm2 of sustained inward {ion}+ current: direct {direct:+.2f}; own pool (the ruled diagonal edge) {own:+.2f}; cross-ion pools {cross:+.2f} "
          f"(of which Cl- {coef['Cl']*M[ion]['Cl']:+.2f}); pump current {pump:+.2f}; sum {direct+own+cross+pump:+.2f} mV "
          f"(decision 9.112 states +7.0 for Na+, +10.7 for K+). A carrier under the ruled row keeps the own-pool term alone: {own/(direct+own+cross+pump):+.1%} of the sum")
print("  Partial loss of the pump (pump law J = P ([Na]i/[Na]o)^3, SOURCED in the 7 November record): to carry the same Na+ influx at a share s of the pumps,")
for s in (0.5, 0.25):
    rise = (1 / s) ** (1 / 3) - 1
    print(f"    s={s}: [Na+]i rises {rise:+.1%}; the pump current at the new steady state equals a third of the Na+ influx as before, so its own term moves only "
          f"with the influx; E_Na falls {RT_F*math.log(1+rise):.1f} mV, worth {-(g['Na']/gtot)*RT_F*math.log(1+rise):+.2f} mV at VM through the Na+ pool edge (first order, K+ and Cl- shifts not included)")
print("  Upper bound for neuronal glutamate uptake current (inference from Attwell and Laughlin 2001's budget, 3% of signalling energy on glutamate recycling against 13% on resting potentials):")
ub = abs(I_Na_leak) * 3 / 13
print(f"    if all of it were Na+ entry on the generic neuron: {ub:.2f} uA/cm2, {ub*7.0:.1f} mV; at the about 10% of EAAT2 found in hippocampal terminals: {ub*0.1:.3f} uA/cm2, {ub*0.1*7.0:.2f} mV")
