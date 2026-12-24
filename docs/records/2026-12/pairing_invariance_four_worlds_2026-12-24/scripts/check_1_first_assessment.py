#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 03:41 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_m9gc5vw6pvnrgcpppgtz1pdhb8 · succeeded ─────────────────────────────────────────────
import math, os, numpy as np
from scipy.special import gammaln
repo_path = "/home/user/perturbation-symptom-modules/mechanistic_pathway_learning/models/simulated_nosology.py"
print("repo visible:", os.path.exists(repo_path))

# leaf_bits and the tree search below are copied from simulated_nosology.py at main 4333c32 (logic unchanged)
def leaf_bits(symbols, alphabet_size):
    prior_mass = alphabet_size / 2
    normalizer = gammaln(len(symbols) + prior_mass) - gammaln(prior_mass)
    cost = 0.0
    for column in symbols.reshape(len(symbols), -1).T:
        _, counts = np.unique(column, return_counts=True)
        cost += normalizer - (gammaln(counts + 0.5) - gammaln(0.5)).sum()
    return float(cost / math.log(2))

def tree_search(present, leaf_cost_of_rows, max_depth=2):
    def shortest(rows, available, depth):
        best = (1 + leaf_cost_of_rows(rows), None)
        if depth == max_depth or len(rows) == 1:
            return best
        for symptom in available:
            positive = present[rows, symptom].astype(bool)
            if positive.all() or not positive.any():
                continue
            remaining = tuple(o for o in available if o != symptom)
            absent = shortest(rows[~positive], remaining, depth + 1)
            seen = shortest(rows[positive], remaining, depth + 1)
            bits = 1 + math.log2(len(available)) + absent[0] + seen[0]
            if bits < best[0]:
                best = (bits, symptom)
        return best
    return shortest(np.arange(len(present)), tuple(range(present.shape[1])), 0)

def current_categorical_root_split(present, relief_a, relief_b, steps_per_unit=10):
    symbols = np.rint((relief_b - relief_a) * steps_per_unit).astype(np.int64) + steps_per_unit
    return tree_search(present, lambda rows: leaf_bits(symbols[rows][:, None], 2 * steps_per_unit + 1))[1]

def shared_scale_gaussian_root_split(present, relief_a, relief_b, residual_scale, steps_per_unit=10):
    # arms discretised separately, then differenced; leaf mean charged half log2 of the leaf size
    contrast = (np.rint(relief_b * steps_per_unit) - np.rint(relief_a * steps_per_unit)) / steps_per_unit
    def cost(rows):
        d = contrast[rows]
        return 0.5 * math.log2(len(rows)) + ((d - d.mean()) ** 2).sum() / (2 * residual_scale ** 2 * math.log(2))
    return tree_search(present, cost)[1]

def make_population(seed, advantage_by_x1=(-0.08, 0.08), arm_b_spread_by_x2=(0.15, 0.15), n=1000):
    rng = np.random.default_rng(seed)
    present = rng.integers(0, 2, size=(n, 2))
    relief_a = rng.normal(0.30, 0.15, n).clip(0, 0.9)
    relief_b = np.empty(n)
    for x1 in (0, 1):
        for x2 in (0, 1):
            cell = (present[:, 0] == x1) & (present[:, 1] == x2)
            draws = rng.normal(0.0, arm_b_spread_by_x2[x2], cell.sum())
            draws = draws - draws.mean() + relief_a[cell].mean() + advantage_by_x1[x1]  # exact planted cell mean
            relief_b[cell] = draws
    return present, relief_a, relief_b.clip(-0.1, 1.0), rng

def repair(present, relief_a, relief_b, rng, scheme):
    """Permute arm B responses among patients within each baseline presentation (arm marginals per presentation kept)."""
    out = relief_b.copy()
    for x1 in (0, 1):
        for x2 in (0, 1):
            idx = np.flatnonzero((present[:, 0] == x1) & (present[:, 1] == x2))
            mode = scheme if isinstance(scheme, str) else scheme[x2]
            order_a = np.argsort(relief_a[idx]); sorted_b = np.sort(relief_b[idx])
            if mode == "random": out[idx] = rng.permutation(relief_b[idx])
            elif mode == "same_rank": out[idx[order_a]] = sorted_b
            elif mode == "opposite_rank": out[idx[order_a]] = sorted_b[::-1]
    return out

label = {None: "one class", 0: "split X1", 1: "split X2"}
def tally(make_kwargs, scheme, seeds=range(20), scales=(0.05, 0.1, 0.2, 0.4)):
    cur = {}; gauss = {s: {} for s in scales}
    for seed in seeds:
        present, a, b, rng = make_population(seed, **make_kwargs)
        b2 = repair(present, a, b, rng, scheme)
        k = label[current_categorical_root_split(present, a, b2)]; cur[k] = cur.get(k, 0) + 1
        for s in scales:
            k = label[shared_scale_gaussian_root_split(present, a, b2, s)]; gauss[s][k] = gauss[s].get(k, 0) + 1
    return cur, gauss

for title, kwargs in [("REVERSAL on X1 (+-0.08), arm marginals identical across X2", {}),
                      ("NULL: no advantage anywhere", {"advantage_by_x1": (0.0, 0.0)}),
                      ("NULL in means, arm B spread differs by X2 (0.05 vs 0.25) - identified from arm marginals", {"advantage_by_x1": (0.0, 0.0), "arm_b_spread_by_x2": (0.05, 0.25)})]:
    print("\n==", title)
    for scheme in ["random", "same_rank", "opposite_rank", ("same_rank", "opposite_rank")]:
        cur, gauss = tally(kwargs, scheme)
        print(f" pairing={scheme}\n   current categorical: {cur}")
        for s, g in gauss.items(): print(f"   shared-scale Gaussian sigma={s}: {g}")

# residual SD of the paired contrast under each pairing (the scale the Gaussian code needs) 
present, a, b, rng = make_population(0)
for scheme in ["random", "same_rank", "opposite_rank"]:
    d = repair(present, a, b, rng, scheme) - a
    resid = d - np.where(present[:, 0] == 1, d[present[:, 0] == 1].mean(), d[present[:, 0] == 0].mean())
    print("residual SD of contrast within X1 classes, pairing", scheme, round(float(resid.std()), 4))

