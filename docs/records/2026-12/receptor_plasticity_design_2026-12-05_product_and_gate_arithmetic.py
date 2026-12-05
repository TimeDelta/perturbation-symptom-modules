"""Arithmetic for the receptor-plasticity design pass of 5 December 2026 (decision 9.118, exploration item 12).

Reads nothing: no graph, no table, no file. Every input is a published number quoted in the record beside this file
(`receptor_plasticity_design_2026-12-05.md`, section 2), and every output is this pass's own arithmetic on it. The
state is read as the record's section 4 reads it, the fractional deviation of amendment item 37f (2): a receptor's
signalling relative to rest is amount x unblocked share, and its deviation is that product minus 1, with a floor at -1.

Usage, from the repository root:
  python docs/records/2026-12/receptor_plasticity_design_2026-12-05_product_and_gate_arithmetic.py
"""
from __future__ import annotations

import math


def main() -> None:
    print("1. Product against sum: signalling deviation of a receptor blocked by share b whose amount rose by a")
    print("b\ta\tproduct\tsum\trescue(product)\trescue(sum)\trescue(product)/b")
    for a in (0.20, 0.35, 0.40):
        for b in (0.60, 0.70, 0.80, 0.90, 0.95, 1.00):
            product = (1 + a) * (1 - b) - 1
            additive = a - b
            print(f"{b:.2f}\t{a:.2f}\t{product:+.3f}\t{additive:+.3f}\t{product + b:.3f}\t{a:.3f}\t{(product + b) / b:.3f}")

    print("\n2. Lowered reading: the blockade below which signalling is above rest, amount held at 1 + a")
    for a in (0.20, 0.35, 0.40, 0.90):
        print(f"a={a:.2f}\tproduct: b < {a / (1 + a):.3f}\tsum: b < {a:.3f}\tat b=0: {a:+.2f} in both")

    print("\n3. A log-linear homeostat A = S^(-kappa), fitted to +35% at 80% blockade (Ginovart et al. 2009)")
    u, amount = 0.20, 1.35
    closed = math.log(amount) / -math.log(u)          # A = u^(-closed), the response to the imposed blockade
    kappa = closed / (1 - closed)                     # A = S^(-kappa), S = u * A the adapted signalling
    print(f"closed-loop exponent {closed:.4f}; open-loop kappa {kappa:.4f}; adapted signalling {u * amount:.3f}")
    for a in (1.20, 1.40):
        c = math.log(a) / -math.log(u)
        print(f"  bound from a rise of {a - 1:.0%}: closed-loop {c:.3f}, kappa {c / (1 - c):.3f}")
    print(f"  the same exponent at 60% blockade predicts amount {0.40 ** -closed:.3f}; measured: no rise")
    print(f"  linear-fractional gain a / (-deviation): {0.35 / (1 - u * amount):.3f}")

    print("\n4. The gate read from a first pass and held, against the self-consistent amount (kappa as in 3)")
    a_n = 1.0
    for n in range(1, 9):
        a_n = (u * a_n) ** -kappa
        print(f"  after pass {n}: amount {a_n:.4f}, signalling {u * a_n:.4f}")
    print(f"  self-consistent: amount {amount:.4f}, signalling {u * amount:.4f}")

    print("\n5. Turnover (production r, first-order loss k): half-life ln2/k, time constant 1/k")
    for name, k in (("D2, Neve et al. 1985, intact striatum", 0.0052), ("D2, Zou et al. 1996, vehicle", 0.0049),
                    ("5-HT1A, Pinto and Battaglia 1994", 0.0056), ("5-HT1B, Pinto and Battaglia 1994", 0.0033)):
        tau = 1 / k / 24
        print(f"  {name}: k={k}/h, half-life {math.log(2) / k:.0f} h = {math.log(2) / k / 24:.1f} d, 1/k = {tau:.1f} d; "
              f"share of a step complete at 14 d {1 - math.exp(-14 / tau):.2f}, 42 d {1 - math.exp(-42 / tau):.3f}, "
              f"56 d {1 - math.exp(-56 / tau):.3f}")
    half = 7 * math.log(2) / math.log(35 / 20)
    print(f"  Ginovart et al. 2009, 35% at 1 week and 20% at 2 weeks after stopping: half-life {half:.1f} d if exponential")
    print(f"  Neve et al. 1985 steady state r/k: intact {2.8 / 0.0052:.0f}, denervated {3.8 / 0.0054:.0f} fmol/mg, "
          f"ratio {(3.8 / 0.0054) / (2.8 / 0.0052):.2f}")
    print(f"  Zou et al. 1996 steady state r/k: vehicle {1.10 / 0.0049:.0f}, treated {2.65 / 0.0082:.0f}, "
          f"ratio {(2.65 / 0.0082) / (1.10 / 0.0049):.2f} (measured rise 43.7%)")

    print("\n6. Other sizes")
    print(f"  Green and Stiles 1986, beta-receptors 233 to 190 fmol/mg: {190 / 233 - 1:+.1%}")
    print(f"  agonist deficit of 0.8 with amount lowered by 0.4: product {(0.6 * 0.2) - 1:+.2f}, sum {-0.4 - 0.8:+.2f} (below the floor)")

    print("\n7. Number with affinity state (Samaha et al. 2007, as quoted in the item 11 record; one laboratory)")
    for n, h in ((1.2, 2.0), (1.4, 2.6)):
        eff = n * h
        print(f"  number x{n}, share in the high-affinity state x{h}: effective amount x{eff:.2f}; signalling at 80% "
              f"blockade {eff * 0.2 - 1:+.2f}, at 60% {eff * 0.4 - 1:+.2f}; above rest below a blockade of {1 - 1 / eff:.2f}")

    print("\n8. Headroom (amendment item 37g: D2 headroom 8.1, bounds 3.8 and 11.5): the ceiling when the amount is 1 + a")
    for a in (0.20, 0.35, 0.40):
        print(f"  a={a:.2f}: ceiling (1 + a)(1 + H) - 1 = {(1 + a) * 9.1 - 1:.1f} at H = 8.1 "
              f"({(1 + a) * 4.8 - 1:.1f} at 3.8, {(1 + a) * 12.5 - 1:.1f} at 11.5)")

    print("\n9. Three ways to apply an amount 1 + a = 1.35 to a receptor whose other inputs sum to x (deviation from rest)")
    print("x\tadded edge (x + a)\trow gain ((1 + a) x)\tproduct ((1 + a)(1 + x) - 1)")
    for x in (-1.0, -0.8, -0.6, -0.26, 0.0, 0.5):
        print(f"{x:+.2f}\t{x + 0.35:+.3f}\t{1.35 * x:+.3f}\t{1.35 * (1 + x) - 1:+.3f}")
    print("  the product is the added edge plus a times x; the row gain alone is zero at x = 0, so it shows no rebound")

    print("\n10. Share of an adaptation complete at a trial endpoint, D2 time constant 8.0 to 8.5 d")
    for days in (1, 3, 7, 14, 28, 42, 56):
        print(f"  day {days}: {1 - math.exp(-days / 8.0):.3f} to {1 - math.exp(-days / 8.5):.3f}")


if __name__ == "__main__":
    main()
