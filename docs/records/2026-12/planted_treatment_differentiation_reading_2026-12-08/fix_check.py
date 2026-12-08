"""Fix pass of 8 December 2026 on the reading of the 7 December build (decision 9.162, test 1): the figures the
independent check's findings turn on, recomputed by this pass from the stored relief matrices and own ranks of three
JSONs (the page's, seeds 0 to 4; seeds_5_to_9.json; seeds_10_to_14.json, the unchanged script run by this fix pass).
Nothing rebuilt. Synthetic worlds only.

  python -I docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/fix_check.py
"""
import itertools
import json
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).parent
PAGE = json.loads(Path("docs/generated/planted_treatment_differentiation.json").read_text())["runs"]
S59 = json.loads((HERE / "seeds_5_to_9.json").read_text())["runs"]
S1014 = json.loads((HERE / "seeds_10_to_14.json").read_text())["runs"]
PRIMARY = "joint/activation_fall"
PERMS = np.asarray(list(itertools.permutations(range(8))))
SETS = (("seeds 0 to 4 (page)", PAGE), ("seeds 0 to 9", PAGE + S59), ("seeds 10 to 14", S1014), ("seeds 0 to 14", PAGE + S59 + S1014))


def cell(run, row, reading, name):
    if row in ("planted_patient", "module_free"):
        return run[row][name]
    arm = next(a for a in run["arms"] if a["arm"] == row)
    return arm["sign_blind"][name] if reading == "sign_blind" else arm["readings"][reading][name]


def ranks_of(relief):
    relief = np.asarray(relief)
    return 1.0 + (relief[:, None, :] > relief[:, :, None]).sum(axis=2) + 0.5 * ((relief[:, None, :] == relief[:, :, None]).sum(axis=2) - 1)


def own_ranks(relief):
    return np.diag(ranks_of(relief))


def paired(a, b):
    d = np.asarray(a) - np.asarray(b)
    t = stats.ttest_1samp(d, 0.0).pvalue
    try:
        w = stats.wilcoxon(d).pvalue
    except ValueError:
        w = float("nan")
    return f"mean {d.mean():+.2f}, n {len(d)}; >0 in {int((d > 1e-12).sum())}, =0 in {int((abs(d) <= 1e-12).sum())}, <0 in {int((d < -1e-12).sum())}; paired t p {t:.3f}, Wilcoxon p {w:.3f}"


def regret(relief, truth):
    relief, truth = np.asarray(relief), np.asarray(truth)
    return float(np.mean(truth.max(axis=1) - truth[np.arange(len(truth)), relief.argmax(axis=1)]))


print("# A. Grown minus module-free, mean own rank per world, primary reading (finding B1)")
for label, runs in SETS:
    for name in ("one_module_each", "potency_varied"):
        for kappa in (1.0, 4.0):
            sel = [r for r in runs if r["kappa"] == kappa]
            g = [own_ranks(cell(r, "grown", PRIMARY, name)["relief"]).mean() for r in sel]
            m = [own_ranks(r["module_free"][name]["relief"]).mean() for r in sel]
            print(f"  {label} | {name} | kappa {kappa:g}: grown {np.mean(g):.2f}, module-free {np.mean(m):.2f}; {paired(g, m)}")
print("\n# A2. First-choice statistics, grown against module-free (primary reading)")
for label, runs in SETS:
    for name in ("one_module_each", "potency_varied"):
        for kappa in (1.0, 4.0):
            sel = [r for r in runs if r["kappa"] == kappa]
            out = []
            for row in ("grown", "module_free"):
                c = [cell(r, row, PRIMARY, name) for r in sel]
                first = sum(int((own_ranks(x["relief"]) == 1).sum()) for x in c)
                top = np.mean([x["agreement_with_truth"]["top_agrees"] for x in c])
                sp = np.mean([x["agreement_with_truth"]["spearman"] for x in c])
                rg = np.mean([regret(x["relief"], r["planted_patient"][name]["relief"]) for x, r in zip(c, sel)])
                out.append(f"{row}: first {first} of {8 * len(sel)}, top is the truth's {top:.2f}, Spearman {sp:.2f}, regret {rg:.3f}")
            print(f"  {label} | {name} | kappa {kappa:g}: " + "; ".join(out))
    for kappa in (1.0, 4.0):
        sel = [r for r in runs if r["kappa"] == kappa]
        for stat in ("top", "regret"):
            for name in ("one_module_each", "potency_varied"):
                if stat == "top":
                    key = ["top_agrees"]
                    g = [cell(r, "grown", PRIMARY, name)["agreement_with_truth"][key[0]] for r in sel]
                    m = [r["module_free"][name]["agreement_with_truth"][key[0]] for r in sel]
                else:
                    g = [regret(cell(r, "grown", PRIMARY, name)["relief"], r["planted_patient"][name]["relief"]) for r in sel]
                    m = [regret(r["module_free"][name]["relief"], r["planted_patient"][name]["relief"]) for r in sel]
                print(f"    paired, {label} | {stat} | {name} | kappa {kappa:g}: grown minus module-free {paired(g, m)}")

print("\n# B. Grown arm, matched dose: the derivation as built against the sign-blind one, class by class (finding B2)")
for label, runs in SETS:
    for kappas in ((1.0,), (4.0,), (1.0, 4.0)):
        sel = [r for r in runs if r["kappa"] in kappas]
        built = np.concatenate([own_ranks(cell(r, "grown", PRIMARY, "one_module_each")["relief"]) for r in sel])
        blind = np.concatenate([own_ranks(cell(r, "grown", "sign_blind", "one_module_each")["relief"]) for r in sel])
        ownrel = np.concatenate([np.diag(np.asarray(cell(r, "grown", PRIMARY, "one_module_each")["relief"])) for r in sel])
        true_m = np.mean([own_ranks(cell(r, "true_modules", PRIMARY, "one_module_each")["relief"]).mean() for r in sel])
        mfree = np.mean([own_ranks(r["module_free"]["one_module_each"]["relief"]).mean() for r in sel])
        miss = built > 1
        print(f"  {label} | kappa {'+'.join(f'{k:g}' for k in kappas)}: classes {len(built)}; not first as built {int(miss.sum())} "
              f"(own relief <= 0 in {int((ownrel[miss] <= 0).sum())}, > 0 in {int((ownrel[miss] > 0).sum())}; ranks 2 to 4: {int(((built > 1) & (built < 5)).sum())}, "
              f"of which own relief > 0: {int((ownrel[(built > 1) & (built < 5)] > 0).sum())}); "
              f"sign-blind first in {int((blind[miss] == 1).sum())} of those; sign-blind loses {int((blind[~miss] > 1).sum())} of the {int((~miss).sum())} first as built")
        last = built == 8
        print(f"      last as built: {int(last.sum())} (own relief < 0 in {int((ownrel[last] < 0).sum())}); their sign-blind ranks {sorted(blind[last].tolist())}")
        low = built >= 5
        print(f"      net gain of sign-blind in rank units: all {float((built - blind).sum()):+.1f}; the {int(low.sum())} fifth or worse {float((built - blind)[low].sum()):+.1f}; the other {int((~low).sum())} {float((built - blind)[~low].sum()):+.1f}")
        gb, gs = built.mean(), blind.mean()
        print(f"      mean own rank: built {gb:.2f}, sign-blind {gs:.2f}, true modules {true_m:.2f}, module-free {mfree:.2f}; "
              f"sign-blind closes {gb - gs:.2f} of {gb - true_m:.2f} to true modules ({100 * (gb - gs) / (gb - true_m):.0f}%), "
              f"of {gb - mfree:.2f} to module-free")

print("\n# C. Upper tail of the reversed-sign set, every row of the table of section 1.1 (minor finding 3), seeds 0 to 4 and 0 to 9")
for label, runs in SETS[:2]:
    for row, reading in (("planted_patient", None), ("planted", PRIMARY), ("planted", "sign_blind"), ("true_modules", PRIMARY), ("true_modules", "sign_blind"),
                         ("grown", PRIMARY), ("grown", "sign_blind"), ("module_free", None)):
        ps = []
        for r in runs:
            ranks = ranks_of(cell(r, row, reading, "reversed_sign")["relief"])
            null = ranks[np.arange(8)[None, :], PERMS].mean(axis=1)
            ps.append(float((null >= np.diag(ranks).mean() - 1e-12).mean()))
        print(f"  {label} | {row} {reading or ''}: upper-tail p <= 0.05 in {sum(p <= 0.05 for p in ps)} of {len(ps)} worlds; smallest {min(ps):.4f}, largest {max(ps):.4f}")

print("\n# D. The opposition unit at the matched dose, joint weighting (minor finding 8), seeds 0 to 4")
for arm in ("planted", "true_modules", "grown"):
    for kappa in (1.0, 4.0):
        sel = [r for r in PAGE if r["kappa"] == kappa]
        out = []
        for rd in ("joint/activation_fall", "joint/logit"):
            c = [cell(r, arm, rd, "one_module_each") for r in sel]
            key = "top_agrees"
            out.append(f"{rd}: own rank {np.mean([own_ranks(x['relief']).mean() for x in c]):.2f}, top {np.mean([x['agreement_with_truth'][key] for x in c]):.2f}, "
                       f"Spearman {np.mean([x['agreement_with_truth']['spearman'] for x in c]):.3f}, regret {np.mean([regret(x['relief'], r['planted_patient']['one_module_each']['relief']) for x, r in zip(c, sel)]):.3f}")
        a = [cell(r, arm, "joint/activation_fall", "one_module_each")["agreement_with_truth"]["spearman"] for r in sel]
        b = [cell(r, arm, "joint/logit", "one_module_each")["agreement_with_truth"]["spearman"] for r in sel]
        print(f"  {arm} | kappa {kappa:g}: " + "; ".join(out) + f"; logit's Spearman higher in {sum(y > x for x, y in zip(a, b))} of {len(a)} worlds (mean difference {np.mean(b) - np.mean(a):+.3f})")

print("\n# E. The planted truth's relief at the matched dose (minor finding 8)")
for label, runs in SETS[:2]:
    own, other = [], []
    for r in runs:
        t = np.asarray(r["planted_patient"]["one_module_each"]["relief"])
        own.extend(np.diag(t).tolist())
        other.extend(np.abs(t[~np.eye(8, dtype=bool)]).tolist())
        per_class = [(np.abs(np.delete(t[i], i)) < 0.01).sum() for i in range(8)]
    print(f"  {label}: own relief mean {np.mean(own):.3f}, min {np.min(own):.3f}, max {np.max(own):.3f}; the truth's best mean "
          f"{np.mean([np.asarray(r['planted_patient']['one_module_each']['relief']).max(axis=1).mean() for r in runs]):.3f}; median size over the other seven {np.median(other):.4f}; "
          f"others below 0.01 in size: {np.mean(np.asarray(other) < 0.01) * 7:.1f} of 7 per class")

print("\n# F. Seeds 10 to 14 and 0 to 14: mean own rank by row (kappa 1 / kappa 4), control cells")
for label, runs in (SETS[2], SETS[3]):
    for row, reading, name in (("planted_patient", None, "one_module_each"), ("planted", PRIMARY, "one_module_each"), ("true_modules", PRIMARY, "one_module_each"),
                               ("grown", PRIMARY, "one_module_each"), ("grown", "sign_blind", "one_module_each"), ("module_free", None, "one_module_each"),
                               ("true_modules", PRIMARY, "reversed_sign"), ("grown", PRIMARY, "reversed_sign"), ("planted_patient", None, "potency_varied"),
                               ("planted", PRIMARY, "potency_varied"), ("true_modules", PRIMARY, "potency_varied"), ("grown", PRIMARY, "potency_varied"),
                               ("module_free", None, "potency_varied")):
        v = [np.mean([own_ranks(cell(r, row, reading, name)["relief"]).mean() for r in runs if r["kappa"] == k]) for k in (1.0, 4.0)]
        print(f"  {label} | {row} {reading or ''} | {name}: {v[0]:.2f} / {v[1]:.2f}")
    n = hits = 0
    for r in runs:
        cells = [r["planted_patient"], r["module_free"]] + [x for a in r["arms"] for x in list(a["readings"].values()) + [a["sign_blind"]]]
        for c in cells:
            n += 1
            hits += c["every_module_equally"]["p_assignment"] <= 0.05
    print(f"  {label}: negative-control cells at p <= 0.05: {hits} of {n}")
    for kappa in (1.0, 4.0):
        sel = [r for r in runs if r["kappa"] == kappa]
        g = [own_ranks(cell(r, "grown", PRIMARY, "one_module_each")["relief"]).mean() for r in sel]
        sb = [own_ranks(cell(r, "grown", "sign_blind", "one_module_each")["relief"]).mean() for r in sel]
        t = [own_ranks(cell(r, "true_modules", PRIMARY, "one_module_each")["relief"]).mean() for r in sel]
        m = [own_ranks(r["module_free"]["one_module_each"]["relief"]).mean() for r in sel]
        print(f"  {label} | kappa {kappa:g}: grown as built minus sign-blind {paired(g, sb)}")
        print(f"  {label} | kappa {kappa:g}: module-free minus true modules {paired(m, t)}")
