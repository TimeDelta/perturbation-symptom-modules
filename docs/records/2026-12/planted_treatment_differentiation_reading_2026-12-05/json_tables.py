"""Probe 1 of the reading of test 1 of decision 9.162 (5 December 2026): tables from the page's own JSON,
docs/generated/planted_treatment_differentiation.json. Nothing is rebuilt; every number is the run's.
Run from the repository root: PYTHONPATH=. python <this file> > json_tables.txt"""
import json
from pathlib import Path

import numpy as np

data = json.loads(Path("docs/generated/planted_treatment_differentiation.json").read_text())
runs = data["runs"]
print("stamp:", data["stamp"])
print("world settings:", data["world_settings"])
print("plant settings:", data["plant_settings"])

print("\n== 1. Reliever doses (the size of each source), one_module_each, per world; and the planted half-way value ==")
for run in runs:
    sizes = [abs(r[0]["size"]) for r in run["relievers"]["one_module_each"]]
    print(f"kappa {run['kappa']:g} seed {run['seed']}: dose min {min(sizes):.3g} median {np.median(sizes):.3g} max {max(sizes):.3g}"
          f" | half-way q90 min {min(run['planted_half_way']):.3g} max {max(run['planted_half_way']):.3g}")


def arm(run, name):
    return next(a for a in run["arms"] if a["arm"] == name)


print("\n== 2. Relief matrices, primary reading: own (diagonal) against the largest other reliever, per class ==")
print("ratio = largest relief of another reliever / own relief (a ratio >= 1 is a class whose own reliever is not first)")
for name in ("planted", "true_modules", "grown"):
    for run in runs:
        R = np.asarray(arm(run, name)["readings"]["joint/activation_fall"]["one_module_each"]["relief"])
        own = np.diag(R)
        other = np.where(np.eye(len(R), dtype=bool), -np.inf, R).max(axis=1)
        offdiag = R[~np.eye(len(R), dtype=bool)]
        print(f"{name:12s} kappa {run['kappa']:g} seed {run['seed']}: own min {own.min():.3g} max {own.max():.3g}; "
              f"off-diagonal: share exactly 0 {np.mean(offdiag == 0):.2f}, share |.| < 1e-6 {np.mean(np.abs(offdiag) < 1e-6):.2f}, "
              f"share negative {np.mean(offdiag < 0):.2f}; ratio per class "
              + " ".join(f"{o / w:.2g}" if w > 0 else "own<=0" for o, w in zip(other, own)))

print("\n== 3. Grown arm, primary reading: own rank beside the best-match Jaccard of the class's planted module and its")
print("      largest symptom overlap with another class ==")
rows = []
for run in runs:
    ranks = arm(run, "grown")["readings"]["joint/activation_fall"]["one_module_each"]["own_rank"]
    R = np.asarray(arm(run, "grown")["readings"]["joint/activation_fall"]["one_module_each"]["relief"])
    for k, rank in enumerate(ranks):
        rows.append((run["kappa"], run["seed"], k, rank, run["grown"]["best_match_jaccard"][k],
                     run["largest_overlap_with_another_class"][k], R[k, k]))
rows = np.asarray(rows)
for kappa in (1.0, 4.0):
    sub = rows[rows[:, 0] == kappa]
    print(f"kappa {kappa:g}: classes {len(sub)}; own rank 1: {int((sub[:, 3] == 1).sum())}; rank >= 5: {int((sub[:, 3] >= 5).sum())}")
    for label, mask in (("Jaccard >= 0.5", sub[:, 4] >= 0.5), ("Jaccard < 0.5", sub[:, 4] < 0.5)):
        if mask.any():
            print(f"   {label}: n {int(mask.sum())}, mean own rank {sub[mask, 3].mean():.2f}, ranked first {int((sub[mask, 3] == 1).sum())}")
    for overlap in (0, 1, 2):
        mask = sub[:, 5] == overlap
        if mask.any():
            print(f"   largest overlap {overlap}: n {int(mask.sum())}, mean own rank {sub[mask, 3].mean():.2f}, ranked first {int((sub[mask, 3] == 1).sum())}")
    bad = sub[sub[:, 3] >= 5]
    for row in bad:
        print(f"   rank {row[3]:g}: seed {int(row[1])} class {int(row[2])} Jaccard {row[4]:.2f} overlap {int(row[5])} own relief {row[6]:.3g}")
print("own relief <= 0 in the grown arm (the own reliever read as no relief or as worsening):",
      int((rows[:, 6] <= 0).sum()), "of", len(rows))

print("\n== 4. mean_link against joint (activation_fall), own ranks per class, true_modules and grown, by largest overlap ==")
for name in ("true_modules", "grown"):
    for kappa in (1.0, 4.0):
        acc = {0: [], 1: [], 2: []}
        for run in runs:
            if run["kappa"] != kappa:
                continue
            joint = arm(run, name)["readings"]["joint/activation_fall"]["one_module_each"]["own_rank"]
            mean = arm(run, name)["readings"]["mean_link/activation_fall"]["one_module_each"]["own_rank"]
            for k in range(len(joint)):
                acc[run["largest_overlap_with_another_class"][k]].append((joint[k], mean[k]))
        print(f"{name} kappa {kappa:g}: " + "; ".join(
            f"overlap {o}: n {len(v)}, joint {np.mean([a for a, _ in v]):.2f}, mean_link {np.mean([b for _, b in v]):.2f}"
            for o, v in acc.items() if v))

print("\n== 5. Exact per-world p of the negative control across every arm and reading: how many of the cells are <= 0.05 ==")
ps = []
for run in runs:
    ps.append(run["planted_patient"]["every_module_equally"]["p_assignment"])
    for a in run["arms"]:
        for key, reading in a["readings"].items():
            ps.append(reading["every_module_equally"]["p_assignment"])
ps = np.asarray(ps)
print(f"{len(ps)} cells (not independent: the arms of a world share its relievers); <= 0.05: {int((ps <= 0.05).sum())}; min {ps.min():.3g}")
print("\n== 6. Symptom overlap of the classes ==")
for run in runs[:5]:
    print(f"seed {run['seed']}: largest overlap per class {run['largest_overlap_with_another_class']}")
