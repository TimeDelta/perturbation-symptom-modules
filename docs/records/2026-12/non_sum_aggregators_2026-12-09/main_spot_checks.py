# Independent spot checks by the main session (9 Dec 2026), not importing any pass's script.
import numpy as np
from scipy.optimize import brentq

def michaelis_menten_edge(x, slope_at_rest):
    return slope_at_rest * x / (1 + (1 - slope_at_rest) * x)

# S1: product of enzyme factor (e=1) and substrate factor (e=1) vs sum
for enzyme_change, substrate_change in [(0.5, -0.5), (-0.5, 0.5)]:
    product_form = (1 + enzyme_change) * (1 + substrate_change) - 1
    sum_form = enzyme_change + substrate_change
    print("S1", enzyme_change, substrate_change, "product", round(product_form, 4), "sum", sum_form)

# Normalised Michaelis-Menten rate law identity: (1+x)/(1+(1-e)x) == [S/(K+S)]/[S0/(K+S0)]
K, S0 = 2.0, 3.0
slope_at_rest = K / (K + S0)
for x in [-0.9, -0.3, 0.4, 2.0]:
    S = S0 * (1 + x)
    exact_ratio = (S / (K + S)) / (S0 / (K + S0))
    print("MM identity", x, abs(exact_ratio - (1 + michaelis_menten_edge(x, slope_at_rest))))

# Log-coordinate slope of an MM factor: e/(1+(1-e)x) in (0,1]
for e in [0.067, 0.5, 0.9]:
    xs = np.linspace(-0.999, 10, 2001)
    log_slope = e / (1 + (1 - e) * xs)
    print("log slope e=%.3f max %.4f min %.4f" % (e, log_slope.max(), log_slope.min()))

# S2: knocked-out enzyme inside reaction-substrate loop, e = d = 0.9
e = d = 0.9
additive_rate = -1 / (1 + e * d)
# product: rate = (1 + y_E) * (1 + f(y_S)) - 1 with y_E = -1 -> -1 regardless of substrate
print("S2 additive", round(additive_rate, 4), "product", (1 - 1) * (1 + michaelis_menten_edge(d, e)) - 1)

# FM4: loop gain 0.8 through a catalyst factor (e=1) multiplied by an activator factor (1+a)
# node y = (1+a)(1+0.8*y) - 1 ; fixed point y = a/(1-0.8(1+a)) when 0.8(1+a) < 1
for activator in [0.2, 0.5, 1.0]:
    loop_gain = 0.8 * (1 + activator)
    fixed_point = activator / (1 - loop_gain) if loop_gain < 1 else None
    sum_fixed_point = activator / (1 - 0.8)
    print("FM4 activator", activator, "loop gain", round(loop_gain, 3), "product fp", fixed_point, "sum fp", sum_fixed_point)

# M10: node 1 requires nodes 2 and 3; nodes 2 and 3 each require node 1 (MM factor e=0.5)
def round_map(state, seed=0.0):
    y1, y2, y3 = state
    new_y1 = (1 + seed) * (1 + michaelis_menten_edge(y2, 0.5)) * (1 + michaelis_menten_edge(y3, 0.5)) - 1
    new_y2 = michaelis_menten_edge(y1, 0.5)
    new_y3 = michaelis_menten_edge(y1, 0.5)
    return np.array([new_y1, new_y2, new_y3])
for start in [-0.5, -0.85, -0.95]:
    state = np.array([start] * 3)
    for _ in range(2000):
        state = round_map(state)
    print("M10 start", start, "-> settles at", np.round(state, 4))
# symmetric non-trivial fixed point: y = (1+f(f(y)))^2 - 1 with y2=y3=f(y1)
g = lambda y: (1 + michaelis_menten_edge(michaelis_menten_edge(y, 0.5), 0.5)) ** 2 - 1 - y
print("M10 third root", round(brentq(g, -0.99, -0.5), 4))

# S18: two compounds at one site, occupancies 0.9 and 0.8 alone
ratio_a, ratio_b = 0.9 / 0.1, 0.8 / 0.2
joint = (ratio_a + ratio_b) / (1 + ratio_a + ratio_b)
independent = 1 - (1 - 0.9) * (1 - 0.8)
print("S18 one site", round(joint, 4), "independent", independent, "summed", 0.9 + 0.8)
