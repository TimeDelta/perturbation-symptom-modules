"""Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable;
whether a Fable recheck follows is the owner's to say.

Power of the harness's test 3 statistic (mean Spearman with own compound, permutation null over compounds, exact for
k <= 7) for candidate sets shaped like the rows in hand after G1's census. Synthetic profiles only; nothing is
measured on any graph or model. Assumed, not measured: the reliabilities r (from the arm sizes, by the arithmetic of
hamd_profiles.py: r = SD_true^2 / (SD_true^2 + 1/n1 + 1/n2) with SD_true 0.13, rounded), the similarity of
asenapine's and olanzapine's true profiles (0.9: same trials, same scale, "no subset of symptoms predominating"),
s between all other pairs (0.2, 0.5 or 0.8; run for each), and a shared-placebo noise correlation of 0.5 between asenapine's and olanzapine's
observed profiles (one placebo arm). A null trial is r = 0 (its item profile is noise). n_items 9.
Usage: python -I test3_power_candidates.py"""
import math, itertools
import numpy as np
from scipy.stats import rankdata
rng = np.random.default_rng(7)

def rel(n): return 0.13 ** 2 / (0.13 ** 2 + n)  # n = 1/n1 + 1/n2

def spearman_matrix(Y, M):
    ry = np.apply_along_axis(rankdata, 1, Y); rm = np.apply_along_axis(rankdata, 1, M)
    ry = ry - ry.mean(1, keepdims=True); ry /= np.linalg.norm(ry, axis=1, keepdims=True)
    rm = rm - rm.mean(1, keepdims=True); rm /= np.linalg.norm(rm, axis=1, keepdims=True)
    return ry @ rm.T

def run(names, r, S, shared, f, worlds=600, perms=1999, n_items=9):
    k = len(names)
    L = np.linalg.cholesky(S)
    Ln = np.linalg.cholesky(shared)
    exact = math.factorial(k) <= 5040
    P = np.array(list(itertools.permutations(range(k)))) if exact else None
    hits = 0
    for _ in range(worlds):
        theta = L @ rng.standard_normal((k, n_items))
        noise = Ln @ rng.standard_normal((k, n_items))
        Y = np.sqrt(r)[:, None] * theta + np.sqrt(1 - r)[:, None] * noise
        M = math.sqrt(f) * theta + math.sqrt(1 - f) * rng.standard_normal((k, n_items))
        R = spearman_matrix(Y, M)
        obs = np.trace(R) / k
        perm = P if exact else np.array([rng.permutation(k) for _ in range(perms)])
        null = R[np.arange(k)[None, :], perm].mean(1)
        p = np.mean(null >= obs - 1e-12) if exact else (1 + np.sum(null >= obs - 1e-12)) / (1 + perms)
        hits += p <= 0.05
    return hits / worlds

C = {  # name: reliability (arm sizes from the 5 Dec record and G1; 1/n1+1/n2)
    "duloxetine": rel(1 / 2500 + 1 / 1500),    # Lisinski 2020, 13 trials pooled (sizes approximate)
    "lamotrigine": rel(1 / 536 + 1 / 536),     # Peters 2021, n = 1072 pooled
    "lumateperone": rel(1 / 239 + 1 / 242),    # Thase 2026
    "asenapine": rel(1 / 372 + 1 / 197),       # Cazorla 2013
    "olanzapine": rel(1 / 391 + 1 / 197),
    "lithium": rel(1 / 173 + 1 / 176),         # NCT00931723
    "brexanolone": rel(1 / 51 + 1 / 53),       # NCT02942017
    "zuranolone": rel(1 / 153 + 1 / 141),      # NCT03672175
    "bupropion": 0.0, "edivoxetine": 0.0, "eszopiclone": 0.0,  # trials that did not separate: profile is noise
}
print("assumed reliabilities:", {k: round(v, 2) for k, v in C.items()})
sets = {
    "B: in the list by name, from trials that separated (5)": ["duloxetine", "lumateperone", "asenapine", "olanzapine", "lithium"],
    "B+: B with lamotrigine (6)": ["duloxetine", "lamotrigine", "lumateperone", "asenapine", "olanzapine", "lithium"],
    "A: in the list by name, any trial (7)": ["duloxetine", "lamotrigine", "lumateperone", "asenapine", "olanzapine", "lithium", "bupropion"],
    "B+ with brexanolone and zuranolone, if they could be scored (8)": ["duloxetine", "lamotrigine", "lumateperone", "asenapine", "olanzapine", "lithium", "brexanolone", "zuranolone"],
    "all 11 single-compound tabulated rows": list(C),
}
for s0 in (0.2, 0.5, 0.8):
  print(f"-- similarity between different compounds' true profiles s = {s0} (asenapine-olanzapine 0.9)")
  for label, names in sets.items():
    k = len(names)
    r = np.array([C[n] for n in names])
    S = np.full((k, k), s0); np.fill_diagonal(S, 1.0)
    sh = np.eye(k)
    if "asenapine" in names and "olanzapine" in names:
        a, o = names.index("asenapine"), names.index("olanzapine")
        S[a, o] = S[o, a] = max(0.9, s0); sh[a, o] = sh[o, a] = 0.5
    out = [float(round(run(names, r, S, sh, f, worlds=400), 2)) for f in (1.0, 0.5, 0.25)]
    print(f"  {label}: power at model fidelity f = 1, 0.5, 0.25: {out}")
