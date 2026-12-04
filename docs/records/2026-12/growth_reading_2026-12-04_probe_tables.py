"""Tables of the two World 1 probes of the reading of 4 December 2026 (synthetic worlds only). Reads
growth_reading_2026-12-04_world1_probe.json, growth_reading_2026-12-04_median_rule_probe.json and the page's JSON;
prints. Run from the checkout's root:
    PYTHONPATH=. python docs/records/2026-12/growth_reading_2026-12-04_probe_tables.py > docs/records/2026-12/growth_reading_2026-12-04_probe_tables.txt
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
first = json.loads((HERE / "growth_reading_2026-12-04_world1_probe.json").read_text())
second = json.loads((HERE / "growth_reading_2026-12-04_median_rule_probe.json").read_text())
page = json.loads(Path("docs/generated/planted_growth_check.json").read_text())
CORRELATIONS, NOISES, COLUMNS = (0.0, 0.5, 0.9), (0.5, 1.0, 2.0), (30, 100, 300, 1000)


def mean(values):
    values = [value for value in values if value is not None]
    return float(np.mean(values)) if values else float("nan")


print("== Probe 1 (seeds 0-2): page mismatches (centroid, raw_L5 against the page's centroid and shared_factor):", first["page_mismatches"])
runs = first["runs"]
arm_names = list(runs[0]["arms"])
print("\n== Probe 1: mean recovered of 8 by column correlation (36 worlds each) and over all 108 ==")
print("arm | c=0 | c=0.5 | c=0.9 | all | mean precision c=0 / 0.5 / 0.9 | mean largest module c=0 / 0.5 / 0.9")
for name in arm_names:
    by = [[run["arms"][name] for run in runs if run["column_correlation"] == c] for c in CORRELATIONS]
    print(f"{name} | " + " | ".join(f"{mean([arm['planted_recovered'] for arm in group]):.2f}" for group in by)
          + f" | {mean([run['arms'][name]['planted_recovered'] for run in runs]):.2f} | "
          + " / ".join(f"{mean([arm['precision'] for arm in group]):.2f}" for group in by) + " | "
          + " / ".join(f"{mean([arm['largest_module'] for arm in group]):.0f}" for group in by))

print("\n== Probe 1: per cell, recovered / precision (mean of 3 seeds): centroid | raw_L3 | raw_L5 | raw_L8 | oracle | unit_L5 ==")
cells = defaultdict(list)
for run in runs:
    cells[(run["noise"], run["column_correlation"], run["columns"])].append(run)
for key in sorted(cells):
    print(f"noise {key[0]} c {key[1]} n {key[2]}: " + " | ".join(
        f"{mean([run['arms'][name]['planted_recovered'] for run in cells[key]]):.1f} / {mean([run['arms'][name]['precision'] for run in cells[key]]):.2f}"
        for name in ("centroid", "raw_L3", "raw_L5", "raw_L8", "oracle", "unit_L5")))

print("\n== Probe 1: share of the true shared subspace inside the top-5 components, raw against unit-length profiles (c > 0; mean [min] of 3 seeds) ==")
for key in sorted(cells):
    if key[1] == 0:
        continue
    raw = [run["arms"]["raw_L5"]["captured"] for run in cells[key]]
    unit = [run["arms"]["unit_L5"]["captured"] for run in cells[key]]
    print(f"noise {key[0]} c {key[1]} n {key[2]}: raw {np.mean(raw):.3f} [{min(raw):.3f}] unit {np.mean(unit):.3f} [{min(unit):.3f}]; "
          f"recovered raw_L5 {mean([run['arms']['raw_L5']['planted_recovered'] for run in cells[key]]):.1f} unit_L5 {mean([run['arms']['unit_L5']['planted_recovered'] for run in cells[key]]):.1f} "
          f"oracle {mean([run['arms']['oracle']['planted_recovered'] for run in cells[key]]):.1f}")

print("\n== Probe 1: raw eigenvalues, 5th / 6th (the gap the page's arm cuts at), by cell (mean of 3 seeds) ==")
for key in sorted(cells):
    ratio = [run["raw_eigenvalues"][4] / run["raw_eigenvalues"][5] for run in cells[key]]
    unit_ratio = [run["unit_eigenvalues"][4] / run["unit_eigenvalues"][5] for run in cells[key]]
    print(f"noise {key[0]} c {key[1]} n {key[2]}: raw {np.mean(ratio):.2f} unit {np.mean(unit_ratio):.2f}")

print("\n== Probe 1: unit-length components: eigenvalue / permutation threshold and node participation, the 5 true shared "
      "components (c > 0, components 1-5) against the others among the top 13, by n (all noise levels and seeds): min-max ==")
for columns in COLUMNS:
    shared_ratio, shared_part, other_ratio, other_part, other_passing = [], [], [], [], 0
    for run in runs:
        if run["columns"] != columns:
            continue
        ratio = np.asarray(run["unit_eigenvalues"]) / run["permutation_threshold"]
        part = np.asarray(run["unit_participation"])
        cut = 5 if run["column_correlation"] > 0 else 0
        shared_ratio += ratio[:cut].tolist(); shared_part += part[:cut].tolist()
        other_ratio += ratio[cut:].tolist(); other_part += part[cut:].tolist()
        other_passing += int(((ratio[cut:] > 1) & (part[cut:] >= 60)).sum())
    print(f"n {columns}: shared ratio {min(shared_ratio):.2f}-{max(shared_ratio):.2f}, participation {min(shared_part):.0f}-{max(shared_part):.0f}; "
          f"others ratio up to {max(other_ratio):.2f}, participation among those above the threshold "
          f"{min([p for r, p in zip(other_ratio, other_part) if r > 1], default=float('nan')):.0f}-{max([p for r, p in zip(other_ratio, other_part) if r > 1], default=float('nan')):.0f}; "
          f"others passing both tests (ratio > 1, participation >= N/10): {other_passing}")
print("components removed by adaptive_n10 / adaptive_n5 / adaptive_eig at c = 0, by n (mean over 9 worlds):")
for columns in COLUMNS:
    chosen = [run for run in runs if run["columns"] == columns and run["column_correlation"] == 0]
    print(f"  n {columns}: " + " / ".join(f"{mean([run['arms'][name]['removed'] for run in chosen]):.1f}" for name in ("adaptive_n10", "adaptive_n5", "adaptive_eig")))

print("\n== The participation ratio the check computes (page's JSON, floors.effective_columns), by c: min-max over the 36 worlds, and by n ==")
for c in CORRELATIONS:
    values = [(run["floors"]["effective_columns"], run["columns"]) for run in page["world1_runs"] if run["column_correlation"] == c]
    print(f"c {c}: {min(v for v, _ in values):.1f}-{max(v for v, _ in values):.1f}; as a share of n {min(v / n for v, n in values):.3f}-{max(v / n for v, n in values):.3f}; "
          + "; ".join(f"n {columns}: {min(v for v, n in values if n == columns):.1f}-{max(v for v, n in values if n == columns):.1f}" for columns in COLUMNS))

# ---- probe 2 ----
runs2 = second["runs"]
names2 = list(runs2[0]["arms"])
print("\n== Probe 2: the ratio R_k (median squared cosine of node pairs / independent value) ==")
for label, seeds in (("design seeds 0-2", (0, 1, 2)), ("test seeds 3-5", (3, 4, 5))):
    chosen = [run for run in runs2 if run["seed"] in seeds]
    zero = [run["ratios"][0] for run in chosen if run["column_correlation"] == 0]
    print(f"{label}: c=0, R_0 {min(zero):.3f}-{max(zero):.3f}")
    for c in (0.5, 0.9):
        group = [run for run in chosen if run["column_correlation"] == c]
        print(f"   c={c}: R_0 {min(run['ratios'][0] for run in group):.2f}-{max(run['ratios'][0] for run in group):.1f}; "
              f"R_4 {min(run['ratios'][4] for run in group):.3f}-{max(run['ratios'][4] for run in group):.1f}; "
              f"R_5 {min(run['ratios'][5] for run in group):.3f}-{max(run['ratios'][5] for run in group):.3f}; "
              f"R_8 {min(run['ratios'][8] for run in group):.3f}-{max(run['ratios'][8] for run in group):.3f}; "
              f"n / R_0 by n: " + ", ".join(f"{columns}: {mean([run['columns'] / run['ratios'][0] for run in group if run['columns'] == columns]):.1f}" for columns in COLUMNS))
    for stop in ("1.25", "1.15"):
        for c in CORRELATIONS:
            counts = Counter(run["removed"][stop] for run in chosen if run["column_correlation"] == c)
            wrong = [(run["noise"], run["columns"], run["seed"], run["removed"][stop]) for run in chosen
                     if run["column_correlation"] == c and run["removed"][stop] != (0 if c == 0 else 5)]
            print(f"   stop {stop}, c={c}: components removed -> worlds {dict(sorted(counts.items()))}; not the true count (noise, n, seed, removed): {wrong}")

print("\n== Probe 2: mean recovered of 8 / precision, by column correlation; design seeds 0-2 and test seeds 3-5 (36 worlds per entry) ==")
for label, seeds in (("design seeds 0-2", (0, 1, 2)), ("test seeds 3-5", (3, 4, 5)), ("all six", (0, 1, 2, 3, 4, 5))):
    print(f"-- {label}")
    for name in names2:
        chosen = [run for run in runs2 if run["seed"] in seeds]
        print(f"{name} | " + " | ".join(
            f"{mean([run['arms'][name]['planted_recovered'] for run in chosen if run['column_correlation'] == c]):.2f} / "
            f"{mean([run['arms'][name]['precision'] for run in chosen if run['column_correlation'] == c]):.2f}" for c in CORRELATIONS)
            + f" | all {mean([run['arms'][name]['planted_recovered'] for run in chosen]):.2f}")

print("\n== Probe 2, test seeds 3-5: per cell recovered / precision / spurious modules of two or more: centroid | raw_L5 | oracle | median_rule_125 | median_rule_115 | min_to_members ==")
cells2 = defaultdict(list)
for run in runs2:
    if run["seed"] in (3, 4, 5):
        cells2[(run["noise"], run["column_correlation"], run["columns"])].append(run)
for key in sorted(cells2):
    print(f"noise {key[0]} c {key[1]} n {key[2]}: " + " | ".join(
        f"{mean([run['arms'][name]['planted_recovered'] for run in cells2[key]]):.1f} / {mean([run['arms'][name]['precision'] for run in cells2[key]]):.2f} / "
        f"{mean([run['arms'][name]['spurious_of_two_or_more'] for run in cells2[key]]):.1f}"
        for name in ("centroid", "raw_L5", "oracle", "median_rule_125", "median_rule_115", "min_to_members")))

print("\n== Probe 2: head-to-head over worlds, planted_recovered ==")
for a, b in (("median_rule_125", "centroid"), ("median_rule_125", "raw_L5"), ("median_rule_125", "oracle"), ("median_rule_125", "min_to_members"),
             ("median_rule_125", "median_rule_115"), ("median_rule_125_nk", "median_rule_125"), ("min_to_members", "raw_L5"), ("min_to_members", "centroid")):
    for label, seeds in (("design", (0, 1, 2)), ("test", (3, 4, 5))):
        parts = []
        for c in CORRELATIONS:
            diffs = [run["arms"][a]["planted_recovered"] - run["arms"][b]["planted_recovered"] for run in runs2
                     if run["seed"] in seeds and run["column_correlation"] == c]
            parts.append(f"c={c}: more {sum(d > 0 for d in diffs)}, equal {sum(d == 0 for d in diffs)}, fewer {sum(d < 0 for d in diffs)} (mean {np.mean(diffs):+.2f})")
        print(f"{a} vs {b}, {label} seeds: " + "; ".join(parts))

print("\n== Probe 2, all six seeds: cells (mean of 6 worlds) where min_to_members recovers more than median_rule_125, and its spurious modules ==")
cells6 = defaultdict(list)
for run in runs2:
    cells6[(run["noise"], run["column_correlation"], run["columns"])].append(run)
for key in sorted(cells6):
    a = mean([run["arms"]["min_to_members"]["planted_recovered"] for run in cells6[key]])
    b = mean([run["arms"]["median_rule_125"]["planted_recovered"] for run in cells6[key]])
    if a > b:
        print(f"noise {key[0]} c {key[1]} n {key[2]}: min_to_members {a:.2f} median_rule_125 {b:.2f} centroid {mean([run['arms']['centroid']['planted_recovered'] for run in cells6[key]]):.2f}")
for c in CORRELATIONS:
    group = [run for run in runs2 if run["column_correlation"] == c]
    print(f"c={c}: spurious modules of two or more, mean a world: " + ", ".join(
        f"{name} {mean([run['arms'][name]['spurious_of_two_or_more'] for run in group]):.1f}" for name in ("centroid", "raw_L5", "median_rule_125", "min_to_members"))
        + "; recall: " + ", ".join(f"{name} {mean([run['arms'][name]['recall'] for run in group]):.2f}" for name in ("centroid", "raw_L5", "median_rule_125", "min_to_members"))
        + "; shared node in both best matches: " + ", ".join(
            f"{name} {mean([float(flag) for run in group for flag in run['arms'][name]['shared_node_in_both']]):.2f}" for name in ("centroid", "median_rule_125", "min_to_members")))
print("shared node in both best matches at c=0 by n (centroid / min_to_members / median_rule_125): " + "; ".join(
    f"n {columns}: " + " / ".join(f"{mean([float(flag) for run in runs2 if run['column_correlation'] == 0 and run['columns'] == columns for flag in run['arms'][name]['shared_node_in_both']]):.2f}"
                                  for name in ("centroid", "min_to_members", "median_rule_125")) for columns in COLUMNS))
