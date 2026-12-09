"""Numerical checks of the few statements marked "derived here" in repo_map.md (aggregators_1209).
Pure arithmetic on test values; nothing physiological. Run: python3 derived_checks.py"""

def prod_frac(*xs):
    """Fractional change of a product of factors, each moved by a fractional change x_i: prod(1 + x_i) - 1."""
    p = 1.0
    for x in xs:
        p *= 1.0 + x
    return p - 1.0

def min_frac(*xs):
    """Fractional change of a minimum over factors at a common rest of 1: min(1 + x_i) - 1 = min(x_i)."""
    return min(xs)

# D1: an untouched input (x = 0) is neutral for the product, so f(0, ..., 0) = 0 and f(x, 0) = x
print("D1 prod_frac(0,0) =", prod_frac(0.0, 0.0), "; prod_frac(0.3, 0) =", prod_frac(0.3, 0.0))
# D2: the product form is not odd: f(-x, -y) != -f(x, y)
x, y = 0.3, 0.2
print(f"D2 prod_frac({x},{y}) = {prod_frac(x, y):.4f}; -prod_frac({-x},{-y}) = {-prod_frac(-x, -y):.4f}")
# D3: the minimum is not odd either: min(-x, -y) = -max(x, y)
print(f"D3 min_frac({x},{y}) = {min_frac(x, y):.4f}; -min_frac({-x},{-y}) = {-min_frac(-x, -y):.4f}")
# D4: slope of the product form in one factor is 1 + (the other factor's change), above 1 whenever the other rises
for other in (-0.5, 0.0, 0.5, 1.0):
    h = 1e-7
    slope = (prod_frac(h, other) - prod_frac(-h, other)) / (2 * h)
    print(f"D4 d prod_frac / d x at y = {other:+.1f}: {slope:.6f}")
# D5: superposition fails: the sum of two single-seed columns against the joint response (the prior report's S1)
for (a, b) in ((0.5, -0.5), (-0.5, 0.5), (0.3, 0.3)):
    print(f"D5 x={a:+.1f}, y={b:+.1f}: column sum {prod_frac(a, 0) + prod_frac(0, b):+.4f}, joint {prod_frac(a, b):+.4f}")
