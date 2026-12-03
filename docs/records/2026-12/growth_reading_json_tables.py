"""Reading of the planted growth check (decision 9.161): tables computed from docs/generated/planted_growth_check.json.

Written for docs/records/2026-12/planted_growth_check_reading_2026-12-03.md. Every number is from the synthetic
worlds of experiments/run_planted_growth_check.py (the run of 3 December 2026 at commit d433c4c); nothing here is a
measurement on the project's graph. Run from the repository root:
  PYTHONPATH=. python docs/records/2026-12/growth_reading_json_tables.py
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np

RUN = json.loads(Path("docs/generated/planted_growth_check.json").read_text())
RECOVERED = 0.5  # a planted module is recovered when its best match has a Jaccard index of at least this


def mean(values):
    values = [value for value in values if value is not None]
    return float(np.mean(values)) if values else float("nan")


def arm_of(run, seed_arm, floor_arm, pruning_arm=None):
    for arm in run["arms"]:
        if arm["seed_arm"] == seed_arm and arm["floor_arm"] == floor_arm and arm.get("pruning_arm") == pruning_arm:
            return arm
    raise KeyError((seed_arm, floor_arm, pruning_arm))


def recovered(arm):
    return sum(planted["jaccard"] >= RECOVERED for planted in arm["per_planted"])


def first_world():
    print("WORLD 1. Planted modules recovered (best-match Jaccard >= 0.5) of 8, mean over 3 seeds [min, max];")
    print("precision / recall of best matches; modules of two or more; largest module; spurious of two or more.")
    cells = defaultdict(list)
    for run in RUN["world1_runs"]:
        cells[(run["noise"], run["columns"], run["column_correlation"])].append(run)
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            print(f"\n-- seeds {seed_arm}, floor {floor_arm}")
            print("noise n c | recovered [min,max] | precision recall | sign | >=2 | largest | spurious>=2 | shared | agree mod/planted")
            for key in sorted(cells):
                arms = [arm_of(run, seed_arm, floor_arm) for run in cells[key]]
                counts = [recovered(arm) for arm in arms]
                precision = mean([mean([p["precision"] for p in arm["per_planted"]]) for arm in arms])
                recall = mean([mean([p["recall"] for p in arm["per_planted"]]) for arm in arms])
                sign = mean([mean([p["sign_agreement"] for p in arm["per_planted"]]) for arm in arms])
                shared = mean([np.mean(arm["shared_node_in_both"]) for arm in arms])
                print(f"{key[0]:>4} {key[1]:>4} {key[2]:>3} | {np.mean(counts):.1f} [{min(counts)},{max(counts)}] | "
                      f"{precision:.2f} {recall:.2f} | {sign:.2f} | {mean([a['modules_of_two_or_more'] for a in arms]):.1f} | "
                      f"{mean([a['largest_module'] for a in arms]):.0f} | {mean([a['spurious_of_two_or_more'] for a in arms]):.1f} | "
                      f"{shared:.2f} | {mean([a['resample_agreement']['modules'] for a in arms]):.2f} / "
                      f"{mean([a['resample_agreement']['planted'] for a in arms]):.2f}")
    print("\nWORLD 1. Sign agreement below 1 in a best match, by arm: worlds with any, of 108; and the lowest module value.")
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            below, lowest, reported, precise_below = 0, 1.0, 0, 0
            for run in RUN["world1_runs"]:
                arm = arm_of(run, seed_arm, floor_arm)
                values = [p["sign_agreement"] for p in arm["per_planted"] if p["sign_agreement"] is not None]
                reported += len(values)
                below += any(value < 1 for value in values)
                lowest = min([lowest] + values)
                # among best matches that are clean (precision 1), is the sign ever wrong?
                precise_below += sum(1 for p in arm["per_planted"]
                                     if p["sign_agreement"] is not None and p["precision"] == 1.0 and p["sign_agreement"] < 1)
            print(f"{seed_arm} {floor_arm}: {below} worlds; lowest {lowest:.2f}; {reported} module values reported; "
                  f"{precise_below} best matches of precision 1 with a sign wrong")
    print("\nWORLD 1. Sign agreement against the best match's size (all arms pooled): size band, modules, mean agreement.")
    bands = [(2, 10), (11, 20), (21, 100), (101, 600)]
    pooled = defaultdict(list)
    for run in RUN["world1_runs"]:
        for arm in run["arms"]:
            for p in arm["per_planted"]:
                if p["sign_agreement"] is not None:
                    for low, high in bands:
                        if low <= p["best_size"] <= high:
                            pooled[(low, high)].append(p["sign_agreement"])
    for band in bands:
        values = pooled[band]
        print(f"{band}: {len(values)} modules, mean {np.mean(values):.3f}, share at 1.00 {np.mean(np.asarray(values) == 1):.3f}")
    print("\nWORLD 1. Flip pass limit reached, any arm:", sum(arm["flip_limit_reached"] for run in RUN["world1_runs"] for arm in run["arms"]),
          "; every module connected:", all(arm["connected"] for run in RUN["world1_runs"] + RUN["world2_runs"] for arm in run["arms"]))
    print("\nWORLD 1. Seeds: local_peaks against every_node at c = 0, floor n: recovered, modules >= 2, spurious >= 2, seeds.")
    for key in sorted(cells):
        if key[2] != 0.0:
            continue
        row = []
        for seed_arm in ("local_peaks", "every_node"):
            arms = [arm_of(run, seed_arm, "n") for run in cells[key]]
            row.append(f"{seed_arm}: rec {np.mean([recovered(a) for a in arms]):.1f}, >=2 {mean([a['modules_of_two_or_more'] for a in arms]):.1f}, "
                       f"spur>=2 {mean([a['spurious_of_two_or_more'] for a in arms]):.1f}, matched {mean([a['matched'] for a in arms]):.1f}, "
                       f"seeds {mean([a['seeds'] for a in arms]):.0f}, distinct {mean([a['modules'] for a in arms]):.0f}")
        print(key[0], key[1], "|", " || ".join(row))
    print("\nWORLD 1. Effective n (participation ratio) by noise, n, c: mean over seeds; and N n / (N + n) for N = 600.")
    for key in sorted(cells):
        effective = mean([run["floors"]["effective_columns"] for run in cells[key]])
        print(f"{key[0]:>4} {key[1]:>4} {key[2]:>3} | effective n {effective:7.1f} | N n/(N+n) {600 * key[1] / (600 + key[1]):6.1f}")


def second_world():
    cells = defaultdict(list)
    for run in RUN["world2_runs"]:
        cells[(run["kappa"], run["num_training"])].append(run)
    print("\n\nWORLD 2. Planted modules recovered (Jaccard >= 0.5) of 8 [min,max over seeds]; best-match Jaccard; precision; recall;")
    print("modules kept; mean size; largest.")
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            for pruning_arm in ("none", "description_length"):
                print(f"\n-- seeds {seed_arm}, floor {floor_arm}, pruning {pruning_arm}")
                for key in sorted(cells):
                    arms = [arm_of(run, seed_arm, floor_arm, pruning_arm) for run in cells[key]]
                    counts = [recovered(arm) for arm in arms]
                    print(f"kappa {key[0]:.0f} P {key[1]:>4} | rec {np.mean(counts):.1f} [{min(counts)},{max(counts)}] | "
                          f"J {mean([mean([p['jaccard'] for p in a['per_planted']]) for a in arms]):.2f} | "
                          f"prec {mean([mean([p['precision'] for p in a['per_planted']]) for a in arms]):.2f} | "
                          f"rec {mean([mean([p['recall'] for p in a['per_planted']]) for a in arms]):.2f} | "
                          f"kept {mean([a['modules'] for a in arms]):.1f} | size {mean([a['mean_module_size'] for a in arms]):.1f} | "
                          f"largest {mean([a['largest_module'] for a in arms]):.0f} | "
                          f"sign {mean([mean([p['sign_agreement'] for p in a['per_planted']]) for a in arms]):.2f}")
    print("\nWORLD 2. Test AUROC, mean over 8 symptoms; differences paired within a world (9 worlds per kappa: 3 seeds x ... per cell 3):")
    print("grown - random, grown - true, per cell: mean over seeds [each seed's value].")
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            for pruning_arm in ("none", "description_length"):
                print(f"\n-- seeds {seed_arm}, floor {floor_arm}, pruning {pruning_arm}")
                for key in sorted(cells):
                    arms = [arm_of(run, seed_arm, floor_arm, pruning_arm) for run in cells[key]]
                    grown = np.asarray([mean(a["auroc"]) for a in arms])
                    true = np.asarray([mean(a["true_module_auroc"]) for a in arms])
                    random = np.asarray([mean(a["random_group_auroc"]) for a in arms])
                    difference = grown - random
                    print(f"kappa {key[0]:.0f} P {key[1]:>4} | grown {grown.mean():.3f} true {true.mean():.3f} random {random.mean():.3f} | "
                          f"grown-random {difference.mean():+.3f} [{', '.join(f'{v:+.3f}' for v in difference)}] | "
                          f"grown-true {np.mean(grown - true):+.3f}")
    print("\nWORLD 2. grown - random pooled over the 18 worlds, by arm: mean, sd of the 18 differences, worlds with grown > random.")
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            for pruning_arm in ("none", "description_length"):
                differences = []
                by_kappa = defaultdict(list)
                for run in RUN["world2_runs"]:
                    arm = arm_of(run, seed_arm, floor_arm, pruning_arm)
                    value = mean(arm["auroc"]) - mean(arm["random_group_auroc"])
                    differences.append(value)
                    by_kappa[run["kappa"]].append(value)
                differences = np.asarray(differences)
                print(f"{seed_arm:>11} {floor_arm:>11} {pruning_arm:>18}: {differences.mean():+.3f} (sd {differences.std(ddof=1):.3f}), "
                      f"{int((differences > 0).sum())} of 18; by kappa " +
                      ", ".join(f"{kappa:.0f}: {np.mean(values):+.3f}" for kappa, values in sorted(by_kappa.items())))
    print("\nWORLD 2. The pruning: modules before, kept, removals; gain and cost (bits) of the removed and sizes kept.")
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            print(f"-- seeds {seed_arm}, floor {floor_arm}")
            for key in sorted(cells):
                arms = [arm_of(run, seed_arm, floor_arm, "description_length") for run in cells[key]]
                gains = [removal["gain_bits"] for a in arms for removal in a["removed"]]
                costs = [removal["cost_bits"] for a in arms for removal in a["removed"]]
                print(f"kappa {key[0]:.0f} P {key[1]:>4} | before {mean([a['grown_before_pruning'] for a in arms]):.0f} kept {mean([a['modules'] for a in arms]):.1f} | "
                      f"removed gain median {np.median(gains):.1f} max {np.max(gains):.1f} bits; cost median {np.median(costs):.0f} | "
                      f"kept: one-node {mean([a['modules'] - a['modules_of_two_or_more'] for a in arms]):.1f}, mean size {mean([a['mean_module_size'] for a in arms]):.1f}, "
                      f"spurious {mean([a['spurious'] for a in arms]):.1f}, recovered {np.mean([recovered(a) for a in arms]):.1f}")
    print("\nWORLD 2. The control: true modules kept by the pruning, per world (seed order), and cost of a 10-member module with one link.")
    for key in sorted(cells):
        kept = [run["description"]["true_modules_kept_by_pruning"] for run in cells[key]]
        cost = 10 * np.log2(600) + 0.5 * np.log2(key[1])
        print(f"kappa {key[0]:.0f} P {key[1]:>4} | kept {kept} | cost {cost:.1f} bits = {cost / key[1]:.3f} bits per training perturbation")
    print("\nWORLD 2. Resample agreement (no pruning): modules / planted, mean over seeds.")
    for seed_arm in ("local_peaks", "every_node"):
        for floor_arm in ("n", "effective_n"):
            print(f"-- {seed_arm} {floor_arm}: " + "; ".join(
                f"k{key[0]:.0f} P{key[1]}: {mean([arm_of(r, seed_arm, floor_arm, 'none')['resample_agreement']['modules'] for r in cells[key]]):.2f}/"
                f"{mean([arm_of(r, seed_arm, floor_arm, 'none')['resample_agreement']['planted'] for r in cells[key]]):.2f}" for key in sorted(cells)))


def extras():
    print("\n\nEXTRAS. World 1, best matches of precision 1 with a sign wrong: cell, seed, arm, module, size, agreement.")
    for run in RUN["world1_runs"]:
        for arm in run["arms"]:
            for k, p in enumerate(arm["per_planted"]):
                if p["sign_agreement"] is not None and p["precision"] == 1.0 and p["sign_agreement"] < 1:
                    print(run["noise"], run["columns"], run["column_correlation"], run["seed"], arm["seed_arm"], arm["floor_arm"], k,
                          p["best_size"], round(p["sign_agreement"], 2))
    print("\nEXTRAS. World 1 at c = 0: planted modules of a sharing pair (modules 0 to 3) whose best match has 15 or more members,")
    print("that is, the pair grown as one module; of 12 per cell (4 modules, 3 seeds), by arm.")
    cells = defaultdict(lambda: defaultdict(int))
    for run in RUN["world1_runs"]:
        if run["column_correlation"] != 0.0:
            continue
        for arm in run["arms"]:
            cells[(run["noise"], run["columns"])][(arm["seed_arm"], arm["floor_arm"])] += sum(
                p["best_size"] >= 15 for p in arm["per_planted"][:4])
    for key in sorted(cells):
        print(key, dict(cells[key]))
    print("\nEXTRAS. World 1: shared node in both best matches, c = 0, by n (pooled over noise and seeds; 18 pairs per n), by arm.")
    shared = defaultdict(list)
    for run in RUN["world1_runs"]:
        if run["column_correlation"] == 0.0:
            for arm in run["arms"]:
                shared[(run["columns"], arm["seed_arm"], arm["floor_arm"])] += arm["shared_node_in_both"]
    for key in sorted(shared):
        print(key, f"{np.mean(shared[key]):.2f}")
    print("\nEXTRAS. World 2: shared node in both, pooled over the 18 worlds (36 pairs), by arm.")
    shared = defaultdict(list)
    for run in RUN["world2_runs"]:
        for arm in run["arms"]:
            shared[(arm["seed_arm"], arm["floor_arm"], arm["pruning_arm"])] += arm["shared_node_in_both"]
    for key in sorted(shared):
        print(key, f"{np.mean(shared[key]):.2f}")
    print("\nEXTRAS. World 2: planted AUROC and true-module AUROC by kappa (mean over P and seeds).")
    by = defaultdict(list)
    for run in RUN["world2_runs"]:
        arm = run["arms"][0]
        by[run["kappa"]].append((mean(arm["planted_auroc"]), mean(arm["true_module_auroc"])))
    for kappa in sorted(by):
        print(kappa, np.round(np.mean(by[kappa], axis=0), 3))
    print("\nEXTRAS. World 2: one-node modules before pruning, local_peaks and every_node, floor n: all - two or more.")
    for run in RUN["world2_runs"]:
        if run["seed"] == 0:
            print(run["kappa"], run["num_training"], [(a["seed_arm"], a["floor_arm"], a["modules"], a["modules"] - a["modules_of_two_or_more"], a["seeds"])
                                                     for a in run["arms"] if a["pruning_arm"] == "none"])


if __name__ == "__main__":
    first_world()
    second_world()
    extras()
