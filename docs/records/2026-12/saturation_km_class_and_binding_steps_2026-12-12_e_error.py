"""What an error in log10 K does to e = K / (K + S0) (pass SAT-C, 12 December 2026).

sigma is the standard error of the stand-in's log10 K, read from the sources named in the record:
  0.53  one measurement against the geometric mean of the others for the same pair (3.4-fold; Kroll et al. 2021)
  0.81  Kroll et al. 2021's full model, sqrt(MSE 0.65)
  0.89  the same paper's substrate-only model, sqrt(MSE 0.80)
  1.00  the enzyme-only model, sqrt(MSE 1.01), and Borger et al. 2006's 1.01
  1.17  one median for every pair, sqrt(MSE 1.38) (Borger's 1.16 is the same quantity on 8 metabolites)
The error is taken as normal in log10 K, which the sources assume by reporting squared error on that scale.
Run: python docs/records/2026-12/saturation_km_class_and_binding_steps_2026-12-12_e_error.py
"""
import math

SIGMAS = (0.53, 0.81, 0.89, 1.00, 1.17)
TRUE_E = (0.05, 0.2, 1 / 3, 0.5, 0.8, 0.95)


def normal_cdf(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def e_from_logit_shift(e: float, shift_log10: float) -> float:
    ratio = e / (1 - e) * 10 ** shift_log10  # K / S0 after the error
    return ratio / (1 + ratio)


print("sigma  true e  e at -1 sd  e at +1 sd  e at -2 sd  e at +2 sd  P(estimate on the wrong side of 0.5)")
for sigma in SIGMAS:
    for e in TRUE_E:
        low, high = e_from_logit_shift(e, -sigma), e_from_logit_shift(e, sigma)
        low2, high2 = e_from_logit_shift(e, -2 * sigma), e_from_logit_shift(e, 2 * sigma)
        distance = abs(math.log10(e / (1 - e)))  # how far log10(K/S0) is from 0
        wrong = normal_cdf(-distance / sigma) if e != 0.5 else float("nan")
        print(f"{sigma:5.2f}  {e:6.3f}  {low:10.3f}  {high:10.3f}  {low2:10.3f}  {high2:10.3f}  {wrong:6.3f}")
print()
print("Ceiling of the edge map, K / S0 = e / (1 - e), and the largest slope ratio 1 / e^2 on the falling branch (9.81 note (2)):")
for e in TRUE_E:
    print(f"  e {e:5.3f}: ceiling {e / (1 - e):7.3f}, slope ratio {1 / e ** 2:8.1f}")
print()
print("Fold error in the ceiling K / S0 is the fold error in K: 10**sigma =", ", ".join(f"{10 ** s:.1f}" for s in SIGMAS))
