# Exact one-sided 5% critical value of Spearman's rho at n = 10 and 11, by full enumeration (n = 11 in 11 chunks by
# the first element). Prints the two attainable values either side of 0.05.
import itertools, numpy as np
def dist(n):
    tot = {}
    for first in range(n):
        rest = [x for x in range(n) if x != first]
        perms = np.array(list(itertools.permutations(rest)), dtype=np.int16)
        d2 = ((perms - np.arange(1, n)) ** 2).sum(axis=1) + (first - 0) ** 2
        v, c = np.unique(d2, return_counts=True)
        for a, b in zip(v, c): tot[int(a)] = tot.get(int(a), 0) + int(b)
    return tot
import math
for n in (10, 11):
    tot = dist(n); N = math.factorial(n); assert sum(tot.values()) == N
    cum = 0
    for d2 in sorted(tot):
        prev = cum; cum += tot[d2]
        if cum / N > 0.05:
            print(f"n={n}: rho={1-6*pd2/(n*(n*n-1)):.4f} has tail {prev/N:.5f}; next rho={1-6*d2/(n*(n*n-1)):.4f} has tail {cum/N:.5f}")
            break
        pd2 = d2
