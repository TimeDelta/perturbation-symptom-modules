"""Elasticities of unbound exposure to the unbound fraction and to intrinsic clearance, under three liver models.

Written by pass DISP (12 December 2026) for docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md.
It reads nothing and changes nothing; it prints the tables the record quotes. Standard library only.

Models (R = f_u,b * CLint / Q_H, the efficiency number; F = availability across the liver; E = 1 - F):
  well-stirred     F = 1 / (1 + R)
  parallel-tube    F = exp(-R)
  dispersion       F = 4a / ((1 + a)^2 exp((a - 1) / (2 D_N)) - (1 - a)^2 exp(-(a + 1) / (2 D_N))),  a = sqrt(1 + 4 R D_N)
                   (closed boundary conditions; the form of Roberts and Rowland 1986 as written by Calvier et al. 2017,
                   Eqs. 1-6, which the item 37k check of 28 November 2026 verified against the source)
The dispersion form tends to the parallel-tube form as D_N -> 0 and to the well-stirred form as D_N -> infinity.

Exposure, liver the only eliminating organ, linear kinetics, complete absorption, no gut-wall loss:
  intravenous (or any route past the first pass)   AUC_u = f_u * Dose / (Q E)            (per unit f_u,b / f_u fixed)
  oral                                             AUC_u = f_u * Dose * F / (Q E)
Elasticity = d ln(AUC_u) / d ln(x), by central difference on ln R (f_u and CLint enter F only through R):
  to f_u,  intravenous:  1 - dlnE/dlnR          to f_u,  oral:  1 + dlnF/dlnR - dlnE/dlnR
  to CLint, intravenous:   - dlnE/dlnR          to CLint, oral:     dlnF/dlnR - dlnE/dlnR
"""
import math


def availability(R, D_N):
    if D_N is None:  # well-stirred
        return 1.0 / (1.0 + R)
    if D_N == 0:  # parallel-tube
        return math.exp(-R)
    a = math.sqrt(1.0 + 4.0 * R * D_N)
    # divide numerator and denominator by exp((a - 1) / (2 D_N)) to avoid overflow
    return 4.0 * a * math.exp(-(a - 1.0) / (2.0 * D_N)) / ((1.0 + a) ** 2 - (1.0 - a) ** 2 * math.exp(-a / D_N))


def efficiency_number_for(E, D_N):
    low, high = 1e-9, 1e6
    for _ in range(200):
        mid = math.sqrt(low * high)
        if 1.0 - availability(mid, D_N) < E:
            low = mid
        else:
            high = mid
    return math.sqrt(low * high)


def elasticities(R, D_N, h=1e-5):
    F_up, F_down = availability(R * math.exp(h), D_N), availability(R * math.exp(-h), D_N)
    dlnF = (math.log(F_up) - math.log(F_down)) / (2 * h)
    dlnE = (math.log(1 - F_up) - math.log(1 - F_down)) / (2 * h)
    return {"fu_iv": 1 - dlnE, "fu_oral": 1 + dlnF - dlnE, "clint_iv": -dlnE, "clint_oral": dlnF - dlnE}


MODELS = (("well-stirred", None), ("dispersion D_N 3.03", 3.03), ("dispersion D_N 0.35", 0.35), ("dispersion D_N 0.17", 0.17), ("dispersion D_N 0.12", 0.12), ("parallel-tube", 0))
EXTRACTIONS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.99)

if __name__ == "__main__":
    for key, title in (("fu_iv", "d ln AUC_u / d ln f_u, intravenous"), ("fu_oral", "d ln AUC_u / d ln f_u, oral"),
                       ("clint_iv", "d ln AUC_u / d ln CLint, intravenous"), ("clint_oral", "d ln AUC_u / d ln CLint, oral")):
        print(f"\n{title}\n| E | " + " | ".join(name for name, _ in MODELS) + " |\n|---|" + "---|" * len(MODELS))
        for E in EXTRACTIONS:
            cells = [f"{elasticities(efficiency_number_for(E, D_N), D_N)[key]:+.2f}" for _, D_N in MODELS]
            print(f"| {E} | " + " | ".join(cells) + " |")
    print("\nEfficiency number R at each E\n| E | " + " | ".join(name for name, _ in MODELS) + " |\n|---|" + "---|" * len(MODELS))
    for E in EXTRACTIONS:
        print(f"| {E} | " + " | ".join(f"{efficiency_number_for(E, D_N):.3g}" for _, D_N in MODELS) + " |")
    # the same f_u change read at fixed R (one compound, three models): E each model gives at the same R
    print("\nE at the same efficiency number R\n| R | " + " | ".join(name for name, _ in MODELS) + " |\n|---|" + "---|" * len(MODELS))
    for R in (0.1, 0.3, 1, 2.33, 3, 5, 9, 20):
        print(f"| {R} | " + " | ".join(f"{1 - availability(R, D_N):.3f}" for _, D_N in MODELS) + " |")
    # the extraction ratio above which the oral elasticity to f_u is below -0.1, -0.25, -0.5 and -1
    print("\nE above which the oral elasticity to f_u is more negative than the threshold\n| threshold | " + " | ".join(name for name, _ in MODELS[1:]) + " |\n|---|" + "---|" * (len(MODELS) - 1))
    for threshold in (-0.1, -0.25, -0.5, -1.0):
        cells = []
        for _, D_N in MODELS[1:]:
            low, high = 1e-4, 0.9999
            for _ in range(60):
                mid = (low + high) / 2
                if elasticities(efficiency_number_for(mid, D_N), D_N)["fu_oral"] > threshold:
                    low = mid
                else:
                    high = mid
            cells.append(f"{(low + high) / 2:.2f}")
        print(f"| {threshold} | " + " | ".join(cells) + " |")
    # limit check: a very large D_N reproduces the well-stirred availability, a very small one the parallel-tube
    print("\nLimit check at R = 3: well-stirred", round(availability(3, None), 5), "D_N 1e6", round(availability(3, 1e6), 5),
          "| parallel-tube", round(availability(3, 0), 5), "D_N 1e-4", round(availability(3, 1e-4), 5))
    # finite change: f_u doubled, oral, unbound AUC ratio, at a starting E
    print("\nUnbound oral AUC after f_u doubles, as a ratio to before\n| starting E | " + " | ".join(name for name, _ in MODELS) + " |\n|---|" + "---|" * len(MODELS))
    for E in (0.3, 0.5, 0.7, 0.9, 0.95):
        cells = []
        for _, D_N in MODELS:
            R = efficiency_number_for(E, D_N)
            before = availability(R, D_N) / (1 - availability(R, D_N))
            after = 2 * availability(2 * R, D_N) / (1 - availability(2 * R, D_N))
            cells.append(f"{after / before:.2f}")
        print(f"| {E} | " + " | ".join(cells) + " |")
