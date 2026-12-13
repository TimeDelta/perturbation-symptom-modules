"""Arithmetic for sections 4 to 6 (Q8, Q7, Q20) of settle_fixed_quantities_and_pools_2026-12-12.md.
Continuation of ..._checks.py (blocks F1 to F5), which is left as it was. Every input is marked SOURCED (with the
PMID it was read in) or TEST (a value chosen here to show a size). Run: python <this file> > ..._checks_rest.txt
"""
import math

print("F6. Shared pools (Q8)")
K = 19  # model classes pooled: read from the code, 12 December 2026 (17 HPA classes + serotonergic + medial habenula)
print(f"  equal weight per class 1/{K} = {1/K:.4f}")
# glutamate uptake. SOURCED: EAAT2 = 0.95 of forebrain uptake activity (PMID 24273530); about 0.10 of EAAT2 protein in
# hippocampal terminals (same); astrocytic deletion removes about 0.80 of GLT-1 protein and reconstituted uptake (PMID 25834045)
for neuronal_share_of_eaat2 in (0.10, 0.20):
    astro = 0.95 * (1 - neuronal_share_of_eaat2) + 0.05  # the non-EAAT2 0.05 taken as astrocytic EAAT1: an assumption
    print(f"  glutamate uptake: neuronal share of EAAT2 {neuronal_share_of_eaat2:.2f} -> astrocytic share of uptake {astro:.3f}; "
          f"ratio to 1/{K}: {astro*K:.1f}; a non-astrocyte class holding the rest alone: {(1-astro)*K:.2f}")
# worked size: the pool's steady level = release / clearance rate constant (first order: ambient glutamate is far below Km, PMID 24273530)
for s in (0.9, 0.8):
    f = 0.5  # TEST: the astrocytic carrier's activity halves
    exact = 1 / (s * f + (1 - s)) - 1
    linear = s * (1 - f)          # first-order, share-weighted
    equal = (1 / K) * (1 - f)     # first-order, equal weights
    print(f"  astrocytic share {s}: carrier halved -> pool {exact:+.3f} exact, {linear:+.3f} share-weighted linear, {equal:+.4f} equal-weight linear")
# serotonin. SOURCED zero net flux, nM (PMID 15589347): +/+, +/-, -/-
for region, (wt, het, ko) in {"striatum": (2.8, 9.4, 18.0), "frontal cortex": (1.4, 3.5, 14.0)}.items():
    share = 1 - wt / ko  # INFERENCE: if release were unchanged and clearance first order, level ~ 1/clearance
    pred_het = 1 / (0.5 * share + (1 - share))
    print(f"  5-HT {region}: het/wt {het/wt:.2f}, ko/wt {ko/wt:.2f}; SERT share of clearance if release unchanged {share:.2f}; "
          f"that share predicts het/wt {pred_het:.2f}; log-log slope of level on carrier amount at the heterozygote {math.log(het/wt)/math.log(0.5):+.2f}")
# dopamine. SOURCED (PMID 9520487): lifetime x300, level x5, release -75%
print(f"  dopamine, carrier absent: lifetime x300 and release x0.25 would give level x{300*0.25:.0f} by release x lifetime; measured x5 "
      f"(so the two measures are not one first-order pool: stated, not resolved)")
print(f"  dopamine, prefrontal cortex (PMID 17881525): COMT absent -> removal twofold slower -> enzymatic share of removal 0.50; dorsal striatum 0")

print("\nF7. Class routing and the bottleneck (Q7)")
# A linear chain at steady state: J = X / sum_i R_i with R_i ~ 1/e_i; control coefficient C_i = R_i / sum R (sum of C = 1, PMID 7297851).
# Cutting step i to a fraction f of its activity: J'/J = 1 / (1 + C_i (1/f - 1)).  Derived here.
def flux(C, f): return 1 / (1 + C * (1 / f - 1))
print("  one step cut to f of its activity, control coefficient C: J'/J (the limiting-step rule gives f; a product also f)")
for C in (1.0, 0.5, 0.28, 0.1, 0.01):
    print("   C=%-5s" % C + "  ".join(f"f={f}: {flux(C, f):.3f}" for f in (0.5, 0.2, 0.05, 0.02)))
# SOURCED: Tph2+/- brain 5-HT reduced 21.8% in one region, less elsewhere (PMC3422228). INFERENCE: C at most
obs = 1 - 0.218
print(f"  Tph2 at half: level kept {obs:.3f} -> C <= {(1/obs - 1)/(1/0.5 - 1):.2f} (level as proxy for flux; adaptation not excluded)")
print("  two series steps each cut to 0.5, their control coefficients C1 + C2 = c: J'/J = 1/(1+c)")
for c in (1.0, 0.5, 0.2):
    print(f"   c={c}: {1/(1+c):.3f}   (limiting step 0.5; product 0.25)")
print("  parallel routes with resting flux shares s and remaining fractions f: J'/J = sum s f (max over routes gives max f)")
for s, f in (((0.5, 0.5), (0.4, 0.4)), ((0.5, 0.5), (1.0, 0.0)), ((0.9, 0.1), (0.02, 1.0)), ((0.1, 0.9), (0.02, 1.0))):
    print(f"   s={s} f={f}: {sum(a*b for a, b in zip(s, f)):.3f}  max {max(f):.2f}")
# Receptor number and response: the operational model E/Em = tau A / (KA + (1 + tau) A), tau proportional to receptor number (PMID 6141562).
# SOURCED (PMID 2885734): half-maximal response at 3.8% occupancy; after inactivation to q = 0.37, 0.17, 0.058 the ED50 moved 2.8, 4.8, 11.3 fold and the maximum was 100, 77, 58%.
tau0 = 1 / 0.038 - 2  # occupancy at EC50 = 1/(2 + tau)
print(f"  operational model fitted to one number (half-maximal at 3.8% occupancy): tau = {tau0:.1f}")
for q, shift, mx in ((0.37, 2.8, 100), (0.17, 4.8, 77), (0.058, 11.3, 58)):
    t = q * tau0
    print(f"   q={q}: predicted ED50 shift {(1+tau0)/(1+t):.2f} (measured {shift}), maximum {100*(t/(1+t))/(tau0/(1+tau0)):.0f}% (measured {mx}%), "
          f"initial slope {q:.3f} of control")
# S23 restated with shares: node T, activating route X and inhibiting route Y, equal shared weights; class expression (0.8, 0.2) and (0.2, 0.8)
for name, (x, y) in {"class A": (0.8, 0.2), "class B": (0.2, 0.8)}.items():
    b = max(x, y)
    print(f"  {name}: route-weighted {x - y:+.2f}; share-normalised {(x - y)/(x + y):+.2f}; limiting-step b = {b} times (w_X - w_Y) = 0 with equal w: {b*0:+.2f}")

print("\nF8. Slopes (Q20): d ln(output) / d ln(input) at rest")
print("  one binding step, input at S/K: 1/(1+S/K):", "  ".join(f"S/K={r}: {1/(1+r):.3f}" for r in (0.01, 0.1, 1, 10)))
print("  Hill n, input at S/K: n/(1+(S/K)^n)")
for n in (0.5, 1.2, 1.7, 3.0, 3.4, 4.5):  # SOURCED n: item37e check rows 1-8 (repository); 4-5 PMID 8816754
    print(f"   n={n}: " + "  ".join(f"S/K={r}: {n/(1+r**n):.2f}" for r in (0.1, 0.5, 1, 2)))
# level of a pool set against a saturable consumer at fractional saturation rho: d ln S / d ln input = 1/(1-rho) (the analysis's open_choices checks4)
print("  pool against a saturable consumer:", "  ".join(f"rho={r}: {1/(1-r):.2f}" for r in (0.0, 0.2, 0.5, 0.9)))
# voltage. SOURCED: Nav1.6 inactivation V_half -64.3, k 5.7 (item37e check row, Qiao 2014); 12 charges at the limiting slope (PMID 8786350)
V, Vh, k = -72.6, -64.3, 5.7
h = 1 / (1 + math.exp((V - Vh) / k))
kT = 8.31446 * 310.15 / 96485.33 * 1000
print(f"  availability of Nav1.6 at {V} mV: h = {h:.3f}; d ln h / dV = {-(1-h)/k:+.4f} per mV")
print(f"  activation at the limiting slope, 12 charges, kT/e = {kT:.1f} mV at 37 C: d ln Po / dV = {12/kT:+.3f} per mV (e-fold per {kT/12:.2f} mV); "
      f"with a slope factor of 6 mV: {1/6:+.3f} per mV")
# endocrine loop. SOURCED (PMID 2105333): log TSH = 2.56 - 0.022 FT4I at steady state; normal TSH 0.39-4.6 mU/L. ASSUMPTION: log is base 10.
for tsh in (0.39, 1.5, 4.6):
    ft4i = (2.56 - math.log10(tsh)) / 0.022
    print(f"  TSH {tsh} mU/L -> FT4I {ft4i:.0f}; d ln TSH / d ln FT4I = {-0.022 * math.log(10) * ft4i:+.1f}")
# measured log-log slopes of a level on a carrier's amount
print(f"  extracellular 5-HT on SERT amount at the heterozygote: striatum {math.log(9.4/2.8)/math.log(0.5):+.2f}, frontal cortex {math.log(3.5/1.4)/math.log(0.5):+.2f}")
# receptor reserve: response against occupancy
print(f"  response fraction per occupancy fraction at a receptor with reserve (tau {tau0:.1f}): initial ratio {tau0/(1+tau0)*(1+tau0):.1f} on a linear scale; log-log slope at most 1")
# closed-loop: an edge of slope a inside a negative loop of gain -L gives a/(1+L); a positive loop of gain L<1 gives a/(1-L)
for L in (0.5, 0.9, 5.5):
    print(f"  loop gain {L}: negative loop divides an edge's slope by {1+L:.1f}" + (f"; positive loop multiplies it by {1/(1-L):.1f}" if L < 1 else "; a positive loop of this gain has no steady state without a ceiling"))
# closed-loop slopes measured after a carrier's complete loss. SOURCED (PMID 9520487): lifetime x300, level x5. (PMID 15589347): 5-HT level x6.4, x10
print(f"  extracellular dopamine on its own lifetime, carrier absent: ln 5 / ln 300 = {math.log(5)/math.log(300):.2f}")
# VM_c in state units is owed by 37f; IF the unit were the fractional change of the resting potential's magnitude (72.6 mV): CONDITIONAL
for name, per_mV in (("availability, Nav1.6", -(1-h)/k), ("activation, slope factor 6 mV", 1/6), ("activation, limiting slope", 12/kT)):
    print(f"  {name}: {per_mV:+.4f} per mV = {per_mV*72.6:+.1f} per unit fractional change of a 72.6 mV rest (conditional on that unit)")
