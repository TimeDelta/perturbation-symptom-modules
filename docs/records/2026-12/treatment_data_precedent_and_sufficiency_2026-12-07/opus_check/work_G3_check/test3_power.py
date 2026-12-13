"""Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable;
whether a Fable recheck follows is the owner's to say.

Test 3 arithmetic. Part 1 re-derives G3 section 3.3's fixed-point table exactly (P(at least j fixed points of a random
permutation of k) = sum_{i>=j} C(k,i) D(k-i) / k!) and its power columns (Binomial(k, q) tail at the needed count), and
checks by simulation that the fixed-point null holds. Part 2 simulates the harness's actual statistic (mean Spearman of
each analysis with its own compound, per_compound aggregate with one analysis per compound, permutation null over
compounds) on synthetic profiles. Nothing here is measured on any graph or model: the "model" is a synthetic profile.

Synthetic world, one analysis per compound, n_items distinct construct values:
  true profile theta_c = sqrt(s) g + sqrt(1-s) u_c   (s: true similarity between compounds' profiles)
  observed y_c      = sqrt(r) theta_c + sqrt(1-r) e_c   (r: reliability of one trial's item profile)
  model m_c         = sqrt(f) theta_c + sqrt(1-f) e'_c  (f: share of the true profile the model carries)
g, u, e, e' standard normal. Power = share of worlds whose permutation p <= 0.05.
Usage: python -I test3_power.py"""
import math, itertools
import numpy as np
from scipy.stats import rankdata

def D(n): return round(math.factorial(n) * sum((-1) ** i / math.factorial(i) for i in range(n + 1)))
def pfix(k, j): return sum(math.comb(k, i) * D(k - i) for i in range(j, k + 1)) / math.factorial(k)
def btail(k, c, q): return sum(math.comb(k, i) * q ** i * (1 - q) ** (k - i) for i in range(c, k + 1))

print("Part 1: G3 section 3.3 table, re-derived")
print("k | needed | p | power at q=0.3, 0.5, 0.7 (Binomial(k,q) >= needed)")
for k in [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 20, 25]:
    need = next((j for j in range(1, k + 1) if pfix(k, j) <= 0.05), None)
    if need is None:
        print(k, "not attainable; smallest p", round(1 / math.factorial(k), 3)); continue
    print(k, need, round(pfix(k, need), 4), [round(btail(k, need, q), 2) for q in (0.3, 0.5, 0.7)])
rng = np.random.default_rng(1)
for k in (7, 13):
    fp = np.array([(np.argsort(rng.random(k)) == np.arange(k)).sum() for _ in range(200000)])
    print(f"simulated P(>=4 fixed points), k={k}: {np.mean(fp >= 4):.4f} (formula {pfix(k, 4):.4f})")
# a more exact power for the fixed-point statistic: each analysis hits its own with prob q, misses are spread
# uniformly over the other k-1 compounds; S = number of hits (G3's approximation ignores nothing else here)

print("\nPart 2: the harness's statistic on synthetic profiles")
def spearman_matrix(Y, M):
    ry = np.apply_along_axis(rankdata, 1, Y); rm = np.apply_along_axis(rankdata, 1, M)
    ry = (ry - ry.mean(1, keepdims=True)); ry /= np.linalg.norm(ry, axis=1, keepdims=True)
    rm = (rm - rm.mean(1, keepdims=True)); rm /= np.linalg.norm(rm, axis=1, keepdims=True)
    return ry @ rm.T  # [analysis, compound]

def power(k, n_items, s, r, f, worlds=300, perms=999):
    exact = math.factorial(k) <= 5040
    P = np.array(list(itertools.permutations(range(k)))) if exact else None
    hits = 0
    for _ in range(worlds):
        g = rng.standard_normal(n_items)
        theta = math.sqrt(s) * g + math.sqrt(1 - s) * rng.standard_normal((k, n_items))
        Y = math.sqrt(r) * theta + math.sqrt(1 - r) * rng.standard_normal((k, n_items))
        M = math.sqrt(f) * theta + math.sqrt(1 - f) * rng.standard_normal((k, n_items))
        R = spearman_matrix(Y, M)
        obs = np.trace(R) / k
        perm = P if exact else np.array([rng.permutation(k) for _ in range(perms)])
        null = R[np.arange(k)[None, :], perm].mean(1)
        p = np.mean(null >= obs - 1e-12) if exact else (1 + np.sum(null >= obs - 1e-12)) / (1 + perms)
        hits += p <= 0.05
    return hits / worlds

print("n_items 9 (HAM-D constructs). Rows: s (between-compound similarity), r (trial reliability), f (model fidelity)")
ks = [4, 5, 6, 8, 11, 13, 20]
print("s, r, f | power at k =", ks)
for s, r, f in [(0.2, 0.9, 1.0), (0.2, 0.9, 0.5), (0.2, 0.35, 1.0), (0.2, 0.35, 0.5), (0.2, 0.35, 0.25),
                (0.5, 0.35, 0.5), (0.9, 0.9, 1.0), (0.9, 0.35, 0.5)]:
    print(s, r, f, "|", [round(power(k, 9, s, r, f), 2) for k in ks])
