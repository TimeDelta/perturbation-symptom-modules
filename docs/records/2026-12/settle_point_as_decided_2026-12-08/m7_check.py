"""M7 (test values): the C9 cooperative loop raised past its fold and lowered back to zero exposure."""
import numpy as np
def S(x, H=20.0, n=0.5): return (1.0 + H) / (1.0 + H * np.exp(-n * x)) - 1.0
a = b = 1.6
F = lambda h, u: np.array([S(a * h[1] + u), S(b * h[0])])
def settle(h, u):
    for _ in range(4000): h = h + 0.5 * (F(h, u) - h)
    return h
h = np.zeros(2); up = []
for u in np.linspace(0.025, 0.5, 20):
    h = settle(h, u); up.append((round(u, 3), round(h[0], 3)))
down = []
for u in np.linspace(0.5, 0.0, 21):
    h = settle(h, u); down.append((round(u, 3), round(h[0], 3)))
print("rising ramp (u, x):", up[:8], "...", up[-2:])
print("falling ramp (u, x):", down[:3], "...", down[-3:])
print("rest at u = 0 is x = 0; after the rise and fall the state at u = 0 is x =", round(h[0], 3))
