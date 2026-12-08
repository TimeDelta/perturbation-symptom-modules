"""Reading of 8 December 2026 (decision 9.162, test 1): further tables from the two JSONs (the page's, seeds 0 to 4, and
this pass's run of the unchanged script on seeds 5 to 9). Nothing rebuilt. Synthetic worlds only.

  python -I docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/extra_tables.py
"""
import itertools
import json
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).parent
PAGE = json.loads(Path("docs/generated/planted_treatment_differentiation.json").read_text())["runs"]
PROBE = json.loads((HERE / "seeds_5_to_9.json").read_text())["runs"]
READINGS = ("joint/activation_fall", "joint/logit", "mean_link/activation_fall", "mean_link/logit", "sign_blind")
PERMS = np.asarray(list(itertools.permutations(range(8))))


def cell(run, row, reading, name):
    if row in ("planted_patient", "module_free"):
        return run[row][name]
    arm = next(a for a in run["arms"] if a["arm"] == row)
    return arm["sign_blind"][name] if reading == "sign_blind" else arm["readings"][reading][name]


def regret(relief, truth):
    """Mean over classes of (the truth's best relief - the truth's relief of the row's top compound)."""
    relief, truth = np.asarray(relief), np.asarray(truth)
    return float(np.mean(truth.max(axis=1) - truth[np.arange(len(truth)), relief.argmax(axis=1)]))


for label, runs in (("the page, seeds 0 to 4", PAGE), ("seeds 0 to 9 (page + this pass's run)", PAGE + PROBE)):
    print(f"# {label}\n")
    print("## 1. Regret: the planted truth's best relief of a class minus its relief by the row's top compound, mean over classes and worlds")
    print("   (0 = the row's first choice is as good as the truth's; the truth's best is about 0.41 at the matched dose)")
    print("kappa | row | set | " + " | ".join(READINGS))
    for kappa in (1.0, 4.0):
        sel = [r for r in runs if r["kappa"] == kappa]
        for name in ("one_module_each", "potency_varied"):
            best = np.mean([np.asarray(r["planted_patient"][name]["relief"]).max(axis=1).mean() for r in sel])
            for arm in ("planted", "true_modules", "grown"):
                vals = [np.mean([regret(cell(r, arm, rd, name)["relief"], r["planted_patient"][name]["relief"]) for r in sel]) for rd in READINGS]
                print(f"{kappa:g} | {arm} | {name} | " + " | ".join(f"{v:.3f}" for v in vals))
            mf = np.mean([regret(r["module_free"][name]["relief"], r["planted_patient"][name]["relief"]) for r in sel])
            print(f"{kappa:g} | module_free | {name} | {mf:.3f}    (truth's best relief, mean {best:.3f})")
    print("\n## 2. Paired over worlds, matched dose, primary reading: mean own rank")
    for kappa in (1.0, 4.0):
        sel = [r for r in runs if r["kappa"] == kappa]
        g = np.array([cell(r, "grown", READINGS[0], "one_module_each")["mean_rank"] for r in sel])
        m = np.array([r["module_free"]["one_module_each"]["mean_rank"] for r in sel])
        t = np.array([cell(r, "true_modules", READINGS[0], "one_module_each")["mean_rank"] for r in sel])
        sb = np.array([cell(r, "grown", "sign_blind", "one_module_each")["mean_rank"] for r in sel])
        for a_name, a, b_name, b in (("grown", g, "module_free", m), ("module_free", m, "true_modules", t), ("grown as built", g, "grown sign-blind", sb)):
            d = a - b
            res = stats.ttest_1samp(d, 0.0)
            try:
                w = stats.wilcoxon(d).pvalue
            except ValueError:
                w = float("nan")
            print(f"  kappa {kappa:g}: {a_name} minus {b_name}: mean {d.mean():+.2f}, sample sd {d.std(ddof=1):.2f}, n {len(d)}; "
                  f">0 in {int((d > 0).sum())}, =0 in {int((d == 0).sum())}, <0 in {int((d < 0).sum())}; paired t p {res.pvalue:.3f}, Wilcoxon p {w:.3f}")
        print(f"  kappa {kappa:g}: classes ranked first of {8 * len(sel)}: grown {sum(cell(r, 'grown', READINGS[0], 'one_module_each')['ranked_first'] for r in sel)}, "
              f"module_free {sum(r['module_free']['one_module_each']['ranked_first'] for r in sel)}, true_modules {sum(cell(r, 'true_modules', READINGS[0], 'one_module_each')['ranked_first'] for r in sel)}; "
              f"ranked 5th or worse: grown {sum(int((np.asarray(cell(r, 'grown', READINGS[0], 'one_module_each')['own_rank']) >= 5).sum()) for r in sel)}, "
              f"module_free {sum(int((np.asarray(r['module_free']['one_module_each']['own_rank']) >= 5).sum()) for r in sel)}; "
              f"ranked last (8): grown {sum(int((np.asarray(cell(r, 'grown', READINGS[0], 'one_module_each')['own_rank']) == 8).sum()) for r in sel)}, "
              f"module_free {sum(int((np.asarray(r['module_free']['one_module_each']['own_rank']) == 8).sum()) for r in sel)}")
    print("\n## 3. The reversed-sign set: exact p of the UPPER tail (share of assignments with a mean own rank at least the observed), primary reading")
    for kappa in (1.0, 4.0):
        sel = [r for r in runs if r["kappa"] == kappa]
        for row in ("planted", "true_modules", "grown", "module_free"):
            ps = []
            for r in sel:
                relief = np.asarray(cell(r, row, READINGS[0], "reversed_sign")["relief"])
                ranks = 1.0 + (relief[:, None, :] > relief[:, :, None]).sum(axis=2) + 0.5 * ((relief[:, None, :] == relief[:, :, None]).sum(axis=2) - 1)
                null = ranks[np.arange(8)[None, :], PERMS].mean(axis=1)
                ps.append(float((null >= np.diag(ranks).mean() - 1e-12).mean()))
            print(f"  kappa {kappa:g} {row}: worlds at upper-tail p <= 0.05: {sum(p <= 0.05 for p in ps)} of {len(ps)}; largest {max(ps):.4f}")
    print("\n## 4. Sign-blind against as built, by arm: Spearman with the truth and top agreement (matched dose)")
    for kappa in (1.0, 4.0):
        sel = [r for r in runs if r["kappa"] == kappa]
        for arm in ("planted", "true_modules", "grown"):
            a = [cell(r, arm, READINGS[0], "one_module_each")["agreement_with_truth"]["spearman"] for r in sel]
            b = [cell(r, arm, "sign_blind", "one_module_each")["agreement_with_truth"]["spearman"] for r in sel]
            print(f"  kappa {kappa:g} {arm}: as built {np.mean(a):.2f}, sign-blind {np.mean(b):.2f}; as built higher in {sum(x > y for x, y in zip(a, b))} of {len(a)} worlds")
    print()
