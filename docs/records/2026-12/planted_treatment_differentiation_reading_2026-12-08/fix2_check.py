"""Round-2 fix pass, 8 December 2026: the figures the recheck's findings turn on, recomputed from the three JSONs.

Run from the worktree root: python docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/fix2_check.py
Synthetic planted worlds only (the page's JSON, seeds 0 to 4; seeds_5_to_9.json; seeds_10_to_14.json).
A. First-choice statistics, grown against module-free, with the paired test for the number ranked first
   (fix_check.py tested top agreement and regret only).
B. The 24 classes at ranks 2 to 4 (grown, matched dose, seeds 0 to 9) under the sign-blind derivation.
C. The share of the shortfall the sign-blind derivation closes, unrounded.
"""
import json
import numpy as np
from scipy import stats

F = "docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/"
load = lambda p: json.load(open(p))["runs"]
page, s59, s1014 = load("docs/generated/planted_treatment_differentiation.json"), load(F + "seeds_5_to_9.json"), load(F + "seeds_10_to_14.json")
sets = {"seeds 0 to 4 (page)": page, "seeds 0 to 9": page + s59, "seeds 10 to 14": s1014, "seeds 0 to 14": page + s59 + s1014}
PRIMARY = "joint/activation_fall"


def relief(run, row, name, sign_blind=False):
    if row in ("planted_patient", "module_free"):
        return np.array(run[row][name]["relief"])
    arm = next(a for a in run["arms"] if a["arm"] == row)
    return np.array((arm["sign_blind"] if sign_blind else arm["readings"][PRIMARY])[name]["relief"])


def own_rank(m):
    return np.array([1 + (m[i] > m[i, i]).sum() + 0.5 * ((m[i] == m[i, i]).sum() - 1) for i in range(len(m))])


def top(m, t):
    return np.mean([t[i, np.argmax(m[i])] >= t[i].max() - 1e-12 for i in range(len(m))])


def regret(m, t):
    return np.mean([t[i].max() - t[i, np.argmax(m[i])] for i in range(len(m))])


def paired(a, b):
    d = np.array(a, float) - np.array(b, float)
    t = stats.ttest_1samp(d, 0).pvalue if d.std() > 0 else float("nan")
    nz = d[np.abs(d) > 1e-12]
    w = stats.wilcoxon(nz).pvalue if len(nz) else float("nan")
    return (f"grown minus module-free mean {d.mean():+.3f}; grown higher in {(d > 1e-12).sum()}, equal in "
            f"{(np.abs(d) <= 1e-12).sum()}, lower in {(d < -1e-12).sum()} of {len(d)}; paired t p {t:.3f}, "
            f"Wilcoxon (zeros dropped) p {w:.3f}")


print("# A. First-choice statistics, grown against module-free (primary reading)")
for label, runs in sets.items():
    for name in ("one_module_each", "potency_varied"):
        for kappa in (1.0, 4.0):
            sel = [r for r in runs if r["kappa"] == kappa]
            st = {}
            for row in ("grown", "module_free"):
                truth = [relief(r, "planted_patient", name) for r in sel]
                ms = [relief(r, row, name) for r in sel]
                st[row] = dict(first=[int((own_rank(m) == 1).sum()) for m in ms], top=[top(m, t) for m, t in zip(ms, truth)],
                               regret=[regret(m, t) for m, t in zip(ms, truth)], rank=[own_rank(m).mean() for m in ms])
            n = 8 * len(sel)
            print(f"  {label} | {name} | kappa {kappa:g}: " + "; ".join(
                f"{row}: first {sum(v['first'])} of {n}, top {np.mean(v['top']):.3f}, regret {np.mean(v['regret']):.4f}, "
                f"mean own rank {np.mean(v['rank']):.3f}" for row, v in st.items()))
            for s in ("first", "top", "regret"):
                print(f"      {s}: " + paired(st["grown"][s], st["module_free"][s]))

print("\n# B. Grown arm, matched dose, seeds 0 to 9: the misses by rank as built, under the sign-blind derivation")
runs = sets["seeds 0 to 9"]
b = np.concatenate([own_rank(relief(r, "grown", "one_module_each")) for r in runs])
s = np.concatenate([own_rank(relief(r, "grown", "one_module_each", True)) for r in runs])
for lab, mask in (("ranks 2 to 4", (b > 1) & (b < 5)), ("fifth or worse", b >= 5), ("first as built", b == 1)):
    print(f"  {lab}: {mask.sum()} classes; sign-blind first in {(s[mask] == 1).sum()}, better (not first) in "
          f"{((s[mask] < b[mask]) & (s[mask] > 1)).sum()}, unchanged in {(s[mask] == b[mask]).sum()}, worse in "
          f"{(s[mask] > b[mask]).sum()}; net gain in rank units {(b - s)[mask].sum():+.1f}")

print("\n# C. Share of the grown arm's shortfall against true modules closed by the sign-blind derivation, seeds 0 to 9")
for kappa in (1.0, 4.0):
    sel = [r for r in runs if r["kappa"] == kappa]
    mb = np.mean([own_rank(relief(r, "grown", "one_module_each")).mean() for r in sel])
    msb = np.mean([own_rank(relief(r, "grown", "one_module_each", True)).mean() for r in sel])
    mt = np.mean([own_rank(relief(r, "true_modules", "one_module_each")).mean() for r in sel])
    mf = np.mean([own_rank(relief(r, "module_free", "one_module_each")).mean() for r in sel])
    print(f"  kappa {kappa:g}: built {mb:.4f}, sign-blind {msb:.4f}, true modules {mt:.4f}, module-free {mf:.4f}; closes "
          f"{mb - msb:.4f} of {mb - mt:.4f} ({100 * (mb - msb) / (mb - mt):.1f}%); of {mb - mf:.4f} to module-free")
