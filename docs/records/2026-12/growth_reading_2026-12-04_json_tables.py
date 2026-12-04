"""Tables for the reading of 4 December 2026 (docs/records/2026-12/growth_reading_2026-12-04.md), computed from the
page's JSON, docs/generated/planted_growth_check.json (regenerated at commit f361fd5 on 3 December 2026; synthetic
worlds only). Reads the JSON and prints; changes nothing. Run from the checkout's root:
    PYTHONPATH=. python docs/records/2026-12/growth_reading_2026-12-04_json_tables.py > docs/records/2026-12/growth_reading_2026-12-04_json_tables.txt
"""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

page = json.loads(Path("docs/generated/planted_growth_check.json").read_text())
print("page stamp:", page["stamp"])


def mean_of(arm, measure):
    values = [module[measure] for module in arm["per_planted"] if module[measure] is not None]
    return float(np.mean(values)) if values else float("nan")


def arm_of(run, seed_arm, floor_arm, admission_arm, pruning_arm=None):
    for arm in run["arms"]:
        if (arm["seed_arm"], arm["floor_arm"], arm["admission_arm"]) == (seed_arm, floor_arm, admission_arm) and (
                pruning_arm is None or arm["pruning_arm"] == pruning_arm):
            return arm
    raise KeyError((seed_arm, floor_arm, admission_arm, pruning_arm))


# ---- World 1 ----
cells = defaultdict(list)
for run in page["world1_runs"]:
    cells[(run["noise"], run["column_correlation"], run["columns"])].append(run)
ARMS = [("local_peaks", "n", "centroid"), ("local_peaks", "effective_n", "centroid"), ("local_peaks", "n", "shared_factor"),
        ("local_peaks", "n", "min_to_members"), ("local_peaks", "effective_n", "shared_factor"),
        ("local_peaks", "effective_n", "min_to_members"), ("every_node", "n", "centroid"), ("every_node", "effective_n", "centroid")]
print("\n== World 1: per cell and arm: recovered mean [min,max] / precision / recall / largest module / two-or-more modules / "
      "spurious two-or-more / resample agreement (modules, planted) ==")
print("noise c n | participation ratio | " + " | ".join("/".join(arm) for arm in ARMS))
for key in sorted(cells):
    runs = cells[key]
    parts = [f"{key[0]} {key[1]} {key[2]}", f"{np.mean([run['floors']['effective_columns'] for run in runs]):.1f}"]
    for arm_key in ARMS:
        arms = [arm_of(run, *arm_key) for run in runs]
        recovered = [arm["planted_recovered"] for arm in arms]
        agreement = [arm["resample_agreement"] for arm in arms]
        def average(values):
            values = [value for value in values if value is not None]
            return float(np.mean(values)) if values else float("nan")
        parts.append(f"{np.mean(recovered):.1f} [{min(recovered)},{max(recovered)}] / {np.nanmean([mean_of(arm, 'precision') for arm in arms]):.2f}"
                     f" / {np.mean([mean_of(arm, 'recall') for arm in arms]):.2f} / {np.mean([arm['largest_module'] for arm in arms]):.0f}"
                     f" / {np.mean([arm['modules_of_two_or_more'] for arm in arms]):.1f} / {np.mean([arm['spurious_of_two_or_more'] for arm in arms]):.1f}"
                     f" / {average([entry['modules'] for entry in agreement]):.2f}, {average([entry['planted'] for entry in agreement]):.2f}")
    print(" | ".join(parts))

print("\n== World 1: head-to-head counts over worlds (local_peaks, n floor), planted_recovered ==")
for first, second in [("shared_factor", "centroid"), ("min_to_members", "centroid"), ("min_to_members", "shared_factor")]:
    for correlation in (0.0, 0.5, 0.9):
        wins = ties = losses = 0
        total = []
        for run in page["world1_runs"]:
            if run["column_correlation"] != correlation:
                continue
            a = arm_of(run, "local_peaks", "n", first)["planted_recovered"]
            b = arm_of(run, "local_peaks", "n", second)["planted_recovered"]
            wins, ties, losses = wins + (a > b), ties + (a == b), losses + (a < b)
            total.append(a - b)
        print(f"{first} vs {second}, c={correlation}: more in {wins}, equal in {ties}, fewer in {losses} of {len(total)} worlds; mean difference {np.mean(total):+.2f}")

print("\n== World 1: cells (mean over seeds) where min_to_members,n recovers more than shared_factor,n ==")
for key in sorted(cells):
    runs = cells[key]
    a = np.mean([arm_of(run, "local_peaks", "n", "min_to_members")["planted_recovered"] for run in runs])
    b = np.mean([arm_of(run, "local_peaks", "n", "shared_factor")["planted_recovered"] for run in runs])
    c = np.mean([arm_of(run, "local_peaks", "n", "centroid")["planted_recovered"] for run in runs])
    marker = "min>shared" if a > b else ("equal" if a == b else "")
    print(f"noise {key[0]} c {key[1]} n {key[2]}: centroid {c:.1f} shared_factor {b:.1f} min_to_members {a:.1f} {marker}")

print("\n== World 1: best of the two existing fixed rules against an oracle switch (centroid at c=0, shared_factor at c>0), "
      "mean recovered over all 108 worlds, local_peaks n ==")
for name in ("centroid", "shared_factor", "min_to_members"):
    print(name, f"{np.mean([arm_of(run, 'local_peaks', 'n', name)['planted_recovered'] for run in page['world1_runs']]):.2f}")
print("oracle switch", f"{np.mean([arm_of(run, 'local_peaks', 'n', 'centroid' if run['column_correlation'] == 0 else 'shared_factor')['planted_recovered'] for run in page['world1_runs']]):.2f}")
print("effective-n centroid", f"{np.mean([arm_of(run, 'local_peaks', 'effective_n', 'centroid')['planted_recovered'] for run in page['world1_runs']]):.2f}")

print("\n== World 1 seeds: local_peaks vs every_node (centroid), planted_recovered per cell, and modules of two or more ==")
for floor_arm in ("n", "effective_n"):
    for correlation in (0.0, 0.5, 0.9):
        wins = ties = losses = 0
        diffs = []
        for run in page["world1_runs"]:
            if run["column_correlation"] != correlation:
                continue
            a = arm_of(run, "every_node", floor_arm, "centroid")["planted_recovered"]
            b = arm_of(run, "local_peaks", floor_arm, "centroid")["planted_recovered"]
            wins, ties, losses = wins + (a > b), ties + (a == b), losses + (a < b)
            diffs.append(a - b)
        print(f"floor {floor_arm}, c={correlation}: every_node more in {wins}, equal in {ties}, fewer in {losses} of {len(diffs)} worlds; mean {np.mean(diffs):+.2f}")
for key in sorted(cells):
    if key[1] != 0.0:
        continue
    runs = cells[key]
    row = []
    for seed_arm in ("local_peaks", "every_node"):
        arms = [arm_of(run, seed_arm, "n", "centroid") for run in runs]
        row.append(f"{seed_arm}: recovered {np.mean([arm['planted_recovered'] for arm in arms]):.1f}, modules {np.mean([arm['modules'] for arm in arms]):.0f}, "
                   f"two-or-more {np.mean([arm['modules_of_two_or_more'] for arm in arms]):.1f}, spurious two-or-more {np.mean([arm['spurious_of_two_or_more'] for arm in arms]):.1f}, "
                   f"seeds {np.mean([arm['seeds'] for arm in arms]):.0f}")
    print(f"noise {key[0]} n {key[2]}: " + "; ".join(row))


# ---- World 2 ----
def auroc(values):
    values = [value for value in values if value is not None]
    return float(np.mean(values))


print("\n== World 2: per arm, kappa, P (mean over 3 seeds): AUROC true / grown unpruned / random unpruned / grown pruned / "
      "random pruned; modules before -> grown kept, random kept; recovered unpruned -> pruned; true kept by pruning ==")
world2 = defaultdict(list)
for run in page["world2_runs"]:
    world2[(run["kappa"], run["num_training"])].append(run)
per_world = defaultdict(list)
for seed_arm in ("local_peaks", "every_node"):
    for floor_arm in ("n", "effective_n"):
        print(f"-- {seed_arm}, {floor_arm} floor")
        for key in sorted(world2):
            rows = []
            for run in world2[key]:
                none = arm_of(run, seed_arm, floor_arm, "centroid", "none")
                pruned = arm_of(run, seed_arm, floor_arm, "centroid", "description_length")
                entry = {"true": auroc(none["true_module_auroc"]), "planted": auroc(none["planted_auroc"]),
                         "grown": auroc(none["auroc"]), "random": auroc(none["random_group_auroc"]),
                         "grown_pruned": auroc(pruned["auroc"]), "random_pruned": auroc(pruned["random_group_auroc"]),
                         "before": none["modules"], "kept": pruned["modules"], "random_kept": pruned["random_groups_kept"],
                         "recovered": none["planted_recovered"], "recovered_pruned": pruned["planted_recovered"],
                         "kept_single": sum(1 for _ in range(0)), "true_kept": run["description"].get("true_modules_kept_by_pruning"),
                         "kappa": key[0], "P": key[1], "seed": run["seed"]}
                rows.append(entry)
                per_world[(seed_arm, floor_arm)].append(entry)
            m = lambda name: np.mean([row[name] for row in rows])
            print(f"kappa {key[0]} P {key[1]}: true {m('true'):.3f} | grown {m('grown'):.3f} | random {m('random'):.3f} | grown pruned {m('grown_pruned'):.3f} | "
                  f"random pruned {m('random_pruned'):.3f} | {m('before'):.1f} -> {m('kept'):.1f}, {m('random_kept'):.1f} | recovered {m('recovered'):.1f} -> {m('recovered_pruned'):.1f} | "
                  f"true kept {[row['true_kept'] for row in rows]}")

print("\n== World 2: differences over the 18 worlds, mean (sd; worlds where positive) ==")
def summary(values):
    values = np.asarray(values)
    return f"{values.mean():+.3f} (sd {values.std(ddof=1):.3f}; {int((values > 0).sum())} of {values.size})"
for arm_key, rows in per_world.items():
    print(f"-- {arm_key}")
    for label, chosen in (("all", rows), ("P 300", [row for row in rows if row["P"] == 300]), ("P 1000", [row for row in rows if row["P"] == 1000])):
        print(f"  {label}: grown - random, unpruned {summary([row['grown'] - row['random'] for row in chosen])}; "
              f"grown pruned - random pruned {summary([row['grown_pruned'] - row['random_pruned'] for row in chosen])}; "
              f"grown pruned - grown unpruned {summary([row['grown_pruned'] - row['grown'] for row in chosen])}; "
              f"random pruned - random unpruned {summary([row['random_pruned'] - row['random'] for row in chosen])}; "
              f"true - grown unpruned {summary([row['true'] - row['grown'] for row in chosen])}; "
              f"true - grown pruned {summary([row['true'] - row['grown_pruned'] for row in chosen])}")

print("\n== World 2 seeds: every_node - local_peaks over the 18 worlds ==")
for floor_arm in ("n", "effective_n"):
    a, b = per_world[("every_node", floor_arm)], per_world[("local_peaks", floor_arm)]
    print(f"floor {floor_arm}: recovered unpruned {summary([x['recovered'] - y['recovered'] for x, y in zip(a, b)])}; "
          f"AUROC unpruned {summary([x['grown'] - y['grown'] for x, y in zip(a, b)])}; "
          f"AUROC pruned {summary([x['grown_pruned'] - y['grown_pruned'] for x, y in zip(a, b)])}; "
          f"recovered pruned {summary([x['recovered_pruned'] - y['recovered_pruned'] for x, y in zip(a, b)])}; "
          f"modules {np.mean([x['before'] for x in a]):.0f} vs {np.mean([y['before'] for y in b]):.0f}")
    for kappa in (1.0, 2.0, 4.0):
        for P in (300, 1000):
            xs = [x for x in a if x["kappa"] == kappa and x["P"] == P]
            ys = [y for y in b if y["kappa"] == kappa and y["P"] == P]
            print(f"   kappa {kappa} P {P}: recovered every_node {np.mean([x['recovered'] for x in xs]):.1f} vs local_peaks {np.mean([y['recovered'] for y in ys]):.1f}; "
                  f"modules {np.mean([x['before'] for x in xs]):.0f} vs {np.mean([y['before'] for y in ys]):.0f}; "
                  f"AUROC {np.mean([x['grown'] for x in xs]):.3f} vs {np.mean([y['grown'] for y in ys]):.3f}; "
                  f"pruned recovered {np.mean([x['recovered_pruned'] for x in xs]):.1f} vs {np.mean([y['recovered_pruned'] for y in ys]):.1f}")
