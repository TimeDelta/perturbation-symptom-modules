#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 03:53 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_bjfesgdxqsec2betse9kvt1y7m · succeeded ─────────────────────────────────────────────
import math, numpy as np
from scipy.special import gammaln

def leaf_bits(symbols, alphabet_size):  # copied from simulated_nosology.py at main 4333c32
    prior_mass = alphabet_size / 2
    normalizer = gammaln(len(symbols) + prior_mass) - gammaln(prior_mass)
    _, counts = np.unique(symbols, return_counts=True)
    return float((normalizer - (gammaln(counts + 0.5) - gammaln(0.5)).sum()) / math.log(2))

def tree_search(present, leaf_cost_of_rows, max_depth=2):  # same search and structure bits as fit_nosology
    def shortest(rows, available, depth):
        best = (1 + leaf_cost_of_rows(rows), None)
        if depth == max_depth or len(rows) == 1: return best
        for symptom in available:
            positive = present[rows, symptom].astype(bool)
            if positive.all() or not positive.any(): continue
            remaining = tuple(o for o in available if o != symptom)
            absent = shortest(rows[~positive], remaining, depth + 1); seen = shortest(rows[positive], remaining, depth + 1)
            bits = 1 + math.log2(len(available)) + absent[0] + seen[0]
            if bits < best[0]: best = (bits, symptom)
        return best
    return shortest(np.arange(len(present)), tuple(range(present.shape[1])), 0)

STEPS = 10
def quantise(values): return np.rint(values * STEPS).astype(np.int64)

def root_split(present, relief_a, relief_b, method):
    qa, qb = quantise(relief_a), quantise(relief_b)
    paired_contrast = (qb - qa) / STEPS
    pooled_scale_sq = relief_a.var() + relief_b.var()            # one scale for every candidate tree, from arm marginals
    def cost(rows):
        if method == "current_paired_categorical":
            return leaf_bits(quantise(relief_b[rows] - relief_a[rows]) + STEPS, 2 * STEPS + 1)
        if method == "rank_matched_categorical":                 # sort each arm within the leaf, then difference
            return leaf_bits(np.sort(qb[rows]) - np.sort(qa[rows]) + 2 * STEPS, 4 * STEPS + 1)
        d = paired_contrast[rows]; sse = ((d - d.mean()) ** 2).sum()
        if method == "gaussian_common_scale":
            return 0.5 * math.log2(len(rows)) + sse / (2 * pooled_scale_sq * math.log(2))
        if method == "gaussian_class_scale":                     # scale recomputed in each candidate class, full Gaussian code
            s2 = relief_a[rows].var() + relief_b[rows].var()
            return 0.5 * math.log2(len(rows)) + sse / (2 * s2 * math.log(2)) + 0.5 * len(rows) * math.log2(2 * math.pi * s2)
    return tree_search(present, cost)[1]

def make_population(seed, advantage_by_x1=(-0.08, 0.08), spread_a_by_x2=(0.15, 0.15), spread_b_by_x2=(0.15, 0.15), n=1000):
    rng = np.random.default_rng(seed)
    present = rng.integers(0, 2, size=(n, 2)); a = np.empty(n); b = np.empty(n)
    for x1 in (0, 1):
        for x2 in (0, 1):
            cell = (present[:, 0] == x1) & (present[:, 1] == x2); m = cell.sum()
            da = rng.normal(0, spread_a_by_x2[x2], m); db = rng.normal(0, spread_b_by_x2[x2], m)
            a[cell] = 0.40 + da - da.mean(); b[cell] = 0.40 + advantage_by_x1[x1] + db - db.mean()
    return present, a.clip(0, 1), b.clip(0, 1), rng

def repair(present, a, b, rng, scheme):
    out = b.copy()
    for x1 in (0, 1):
        for x2 in (0, 1):
            idx = np.flatnonzero((present[:, 0] == x1) & (present[:, 1] == x2))
            mode = scheme if isinstance(scheme, str) else scheme[x2]
            order_a = np.argsort(a[idx]); sorted_b = np.sort(b[idx])
            if mode == "random": out[idx] = rng.permutation(b[idx])
            elif mode == "same_rank": out[idx[order_a]] = sorted_b
            elif mode == "opposite_rank": out[idx[order_a]] = sorted_b[::-1]
    return out

label = {None: "one class", 0: "X1", 1: "X2"}
methods = ["current_paired_categorical", "gaussian_common_scale", "gaussian_class_scale", "rank_matched_categorical"]
scenarios = [
 ("A. reversal on X1, nothing differs by X2", {}),
 ("B. no effect; both arms' spread differs by X2 equally (0.08 vs 0.20)  [prognostic spread only]", dict(advantage_by_x1=(0, 0), spread_a_by_x2=(0.08, 0.20), spread_b_by_x2=(0.08, 0.20))),
 ("C. no mean effect; spread crosses over by X2 (A 0.05/B 0.20 vs A 0.20/B 0.05)  [B's point 3]", dict(advantage_by_x1=(0, 0), spread_a_by_x2=(0.05, 0.20), spread_b_by_x2=(0.20, 0.05))),
 ("D. no effect, nothing differs by X2 or X1", dict(advantage_by_x1=(0, 0))),
]
for title, kwargs in scenarios:
    print("\n" + title)
    for scheme in ["random", "same_rank", "opposite_rank", ("same_rank", "opposite_rank")]:
        row = {}
        for method in methods:
            counts = {}
            for seed in range(20):
                present, a, b, rng = make_population(seed, **kwargs)
                k = label[root_split(present, a, repair(present, a, b, rng, scheme), method)]
                counts[k] = counts.get(k, 0) + 1
            row[method] = counts
        print("  pairing", scheme); [print("     ", m, row[m]) for m in methods]

