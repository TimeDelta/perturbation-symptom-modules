"""Fourth check for open_choices (derived here; test values): a node whose level is set by a balance of production
against a saturable (Michaelis-Menten) consumer. dS/dt = v_in - V S/(K + S); steady state S* = K v_in/(V - v_in)."""
import numpy as np

def balance_node(y_in, rho):
    """Fractional change of S* for a fractional change y_in of production; rho = v_in0 / V (consumer load at rest)."""
    return (1 + y_in) * (1 - rho) / (1 - rho * (1 + y_in)) - 1

def direct(y_in, rho, K=2.0, V=1.0):
    v0 = rho * V
    S0 = K * v0 / (V - v0)
    v = v0 * (1 + y_in)
    return (K * v / (V - v)) / S0 - 1

for rho in (0.2, 0.5, 0.9):
    for y in (-1.0, -0.5, 0.0, 0.5):
        if rho * (1 + y) < 1:
            assert abs(balance_node(y, rho) - direct(y, rho)) < 1e-12
    h = 1e-7
    slope = (balance_node(h, rho) - balance_node(-h, rho)) / (2 * h)
    print(f"rho={rho}: y(-1)={balance_node(-1.0, rho):+.4f}, slope at rest={slope:.4f} (1/(1-rho)={1/(1-rho):.4f}), "
          f"y(+0.5)={balance_node(0.5, rho) if rho*1.5<1 else float('inf'):+.4f}, pole at y_in={1/rho - 1:.4f}, "
          f"convex: y''(0)>0 {((balance_node(1e-4, rho) - 2*balance_node(0, rho) + balance_node(-1e-4, rho))/1e-8) > 0}")
