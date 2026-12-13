# One-sided 5% critical value of Spearman's rho over n distinct values: the smallest attainable rho whose
# upper tail P(rho >= r) is at most 0.05. Exact by enumeration for n <= 10, simulated (4,000,000 permutations) above.
import itertools, numpy as np, math
def crit(n, exact):
    base = np.arange(n)
    if exact:
        perms = np.array(list(itertools.permutations(range(n))), dtype=np.int8)
        d2 = ((perms - base) ** 2).sum(axis=1)
    else:
        rng = np.random.default_rng(20261208)
        d2 = np.concatenate([((np.argsort(rng.random((500000, n)), axis=1) - base) ** 2).sum(axis=1) for _ in range(8)])
    vals, counts = np.unique(d2, return_counts=True)       # small d2 = high rho
    cum = np.cumsum(counts) / d2.size
    k = np.searchsorted(cum, 0.05, side="right") - 1        # largest index with cum <= 0.05
    rho = 1 - 6 * vals[k] / (n * (n * n - 1))
    return rho, cum[k], d2.size
for n in (6, 7, 8, 9, 10, 11, 17, 21, 28, 30):
    rho, tail, m = crit(n, n <= 10)
    print(f"n={n:2d} critical rho={rho:.4f} tail={tail:.4f} ({'exact' if n<=10 else 'simulated'}, {m} permutations)")
