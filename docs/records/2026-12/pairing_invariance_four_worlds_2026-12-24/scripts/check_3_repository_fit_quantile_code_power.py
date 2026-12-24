#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 04:22 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_7nz2wgxakbxsedxerdxrbaacff · succeeded ─────────────────────────────────────────────
import math, sys, types, numpy as np
from dataclasses import dataclass
from scipy.special import gammaln

# --- the repository's own SymptomRule, leaf_bits and fit_nosology, executed from the file (torch-dependent part skipped)
source = open("/home/user/perturbation-symptom-modules/mechanistic_pathway_learning/models/simulated_nosology.py").read()
repo_module = types.ModuleType("repo_nosology"); sys.modules["repo_nosology"] = repo_module
repo_module.__dict__.update({"math": math, "np": np, "gammaln": gammaln, "dataclass": dataclass})
exec("from __future__ import annotations\n" + source[source.index("@dataclass(frozen=True)"):], repo_module.__dict__)
fit_nosology = repo_module.fit_nosology

def make_population(seed, advantage_by_x1=(-0.08, 0.08), spread_a_by_x2=(0.15, 0.15), spread_b_by_x2=(0.15, 0.15), n=1000, clip=True):
    rng = np.random.default_rng(seed)
    present = rng.integers(0, 2, size=(n, 2)); a = np.empty(n); b = np.empty(n)
    for x1 in (0, 1):
        for x2 in (0, 1):
            cell = (present[:, 0] == x1) & (present[:, 1] == x2); m = cell.sum()
            da = rng.normal(0, spread_a_by_x2[x2], m); db = rng.normal(0, spread_b_by_x2[x2], m)
            a[cell] = 0.40 + da - da.mean(); b[cell] = 0.40 + advantage_by_x1[x1] + db - db.mean()
    return (present, a.clip(0, 1), b.clip(0, 1), rng) if clip else (present, a.clip(-1, 1), b.clip(-1, 1), rng)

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

print("1. repository fit_nosology, mean reversal on X1, random pairing, 20 seeds")
for second_outcome in ["constant zero", "copy of the first outcome"]:
    counts = {}; gains = []
    for seed in range(20):
        present, a, b, rng = make_population(seed); b = repair(present, a, b, rng, "random")
        other_a, other_b = (np.zeros_like(a), np.zeros_like(b)) if second_outcome == "constant zero" else (a, b)
        relief = np.stack([np.stack([a, other_a], axis=1), np.stack([b, other_b], axis=1)], axis=1)
        rule = fit_nosology(present, relief, max_depth=2, steps_per_unit=10)
        one = fit_nosology(present, relief, max_depth=0, steps_per_unit=10)
        counts[label[rule.split_symptom]] = counts.get(label[rule.split_symptom], 0) + 1; gains.append(one.bits - rule.bits)
    print(f"   second outcome = {second_outcome}: root split {counts}; bits saved by chosen tree, seed 0 = {gains[0]:.2f}")
K = 21
const_cost = lambda m: (gammaln(m + K / 2) - gammaln(K / 2) - (gammaln(m + 0.5) - gammaln(0.5))) / math.log(2)
print(f"   one constant outcome column: one leaf of 1000 = {const_cost(1000):.1f} bits, two leaves of 500 = {2*const_cost(500):.1f} bits, extra per split = {2*const_cost(500)-const_cost(1000):.1f} bits")

def tree_search(present, leaf_cost_of_rows, max_depth=2):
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

def ordered_quantile_root_split(present, a, b, steps_per_unit, scale):
    qa = np.rint(a * steps_per_unit) / steps_per_unit; qb = np.rint(b * steps_per_unit) / steps_per_unit
    contrast = np.empty(len(a)); upper = np.zeros(len(a), dtype=bool)
    for profile in np.unique(present, axis=0):
        idx = np.flatnonzero((present == profile).all(axis=1))
        contrast[idx] = np.sort(qb[idx]) - np.sort(qa[idx]); upper[idx[len(idx) // 2:]] = True
    sigma = math.sqrt(a.var() + b.var()) if scale == "arm variances" else scale
    def cost(rows):
        total = 0.0
        for half in (False, True):
            d = contrast[rows][upper[rows] == half]
            total += 0.5 * math.log2(len(d)) + ((d - d.mean()) ** 2).sum() / (2 * sigma ** 2 * math.log(2))
        return total
    return tree_search(present, cost)[1]

worlds = [("mean reversal (want X1)", {}),
          ("shared prognostic spread (want one class)", dict(advantage_by_x1=(0, 0), spread_a_by_x2=(0.08, 0.20), spread_b_by_x2=(0.08, 0.20))),
          ("spread crossover, equal means, unclipped (want X2)", dict(advantage_by_x1=(0, 0), spread_a_by_x2=(0.05, 0.20), spread_b_by_x2=(0.20, 0.05), clip=False)),
          ("null (want one class)", dict(advantage_by_x1=(0, 0)))]
print("\n2. ordered quantile-contrast code, 20 seeds x 4 pairing schemes (80 fits per cell)")
for steps_per_unit in (10, 5):
    for scale in ("arm variances", 0.1, 0.03):
        print(f"  step 1/{steps_per_unit}, scale {scale}:")
        for title, kwargs in worlds:
            counts = {}; per_scheme = set()
            for scheme in ["random", "same_rank", "opposite_rank", ("same_rank", "opposite_rank")]:
                c = {}
                for seed in range(20):
                    present, a, b, rng = make_population(seed, **kwargs)
                    k = label[ordered_quantile_root_split(present, a, repair(present, a, b, rng, scheme), steps_per_unit, scale)]
                    c[k] = c.get(k, 0) + 1; counts[k] = counts.get(k, 0) + 1
                per_scheme.add(tuple(sorted(c.items())))
            print(f"      {title}: {counts}{'' if len(per_scheme) == 1 else '  PAIRING-DEPENDENT'}")

print("\n3. power, two-sided 5% test of the class-by-arm interaction in spread, 4000 simulated trials each")
rng = np.random.default_rng(7)
def power(ratio, n_a=330, n_b=333, trials=4000):
    hits_logvar = hits_absdev = 0
    for _ in range(trials):
        groups = {}
        for cls, (sa, sb) in enumerate([(1.0, ratio), (ratio, 1.0)]):
            groups[cls, "A"] = rng.normal(0, sa, n_a // 2); groups[cls, "B"] = rng.normal(0, sb, n_b // 2)
        logv = {k: math.log(v.var(ddof=1)) for k, v in groups.items()}
        z = ((logv[0, "B"] - logv[0, "A"]) - (logv[1, "B"] - logv[1, "A"])) / math.sqrt(sum(2 / (len(v) - 1) for v in groups.values()))
        hits_logvar += abs(z) > 1.96
        dev = {k: np.abs(v - np.median(v)) for k, v in groups.items()}
        est = (dev[0, "B"].mean() - dev[0, "A"].mean()) - (dev[1, "B"].mean() - dev[1, "A"].mean())
        hits_absdev += abs(est / math.sqrt(sum(d.var(ddof=1) / len(d) for d in dev.values()))) > 1.96
    return hits_logvar / trials, hits_absdev / trials
for ratio in (1.10, 1.15, 1.20, 1.25):
    p_logvar, p_absdev = power(ratio)
    print(f"   SD ratio {ratio}: log-variance test {p_logvar:.3f}, absolute-deviation (Levene-type) test {p_absdev:.3f}")
p_logvar, p_absdev = power(1.20, 165, 166)
print(f"   SD ratio 1.2, half the observations: log-variance {p_logvar:.3f}, absolute-deviation {p_absdev:.3f}")

