"""Facts about the control 2 rerun of 185088ff for results.md (review of 7 December 2026). Argument: control2.json or the
control2.parts directory. Prints, per (head, seed offset), the proteins with no mirror and the second solutions by group,
the unsettled perturbations per arm, the share of pairs whose smaller singular value lies between 1e-7 and 1e-2, the
infinite standard errors, and wall time per arm."""
import glob
import json
import math
import os
import sys

import numpy as np

source = sys.argv[1]
if os.path.isdir(source):
    configurations = [c for path in sorted(glob.glob(os.path.join(source, "*.json"))) for c in json.load(open(path))]
    print("configurations from parts", len(configurations))
else:
    data = json.load(open(source))
    configurations = data["configurations"]
    print("configurations", len(configurations), "code", data.get("code_version"), "run", data.get("run_date"), "seconds", data.get("seconds"))
groups = {1: "one", 2: "two", 3: "three_or_more"}

print("\n== proteins with no mirror, second solutions inside bounds / output-blind (sum over world seeds), by head, offset and arm")
for head in ("untrained", "planted"):
    for offset in (0.0, 1.0, -1.0):
        for c in configurations:
            if c["head"] != head or c["seed_offset"] != offset:
                continue
        rows = {}
        for c in configurations:
            if c["head"] == head and c["seed_offset"] == offset:
                entry = rows.setdefault(c["arm"], {g: [0, 0, 0] for g in groups.values()})
                for g, values in c["by_group"].items():
                    entry[g][0] += values["proteins_without_a_mirror"]
                    entry[g][1] += values["second_solutions_inside_bounds"]
                    entry[g][2] += values["second_solutions_output_blind"]
        for arm, entry in rows.items():
            print(head, f"{offset:+g}", arm, {g: tuple(v) for g, v in entry.items()})

print("\n== unsettled perturbations left out (by head, offset, arm: per world seed)")
for c in configurations:
    if c["unconverged_perturbations"]:
        print(c["head"], f"{c['seed_offset']:+g}", c["arm"], "world", c["world_seed"], c["unconverged_perturbations"])

print("\n== share of pairs with 1e-7 < sigma2 <= 1e-2 (near rank one), by head and arm, pooled over seeds and offsets +-1")
for head in ("untrained", "planted"):
    arms = list(dict.fromkeys(c["arm"] for c in configurations))
    for arm in arms:
        for g, label in groups.items():
            smaller = [p["pair_singular_values"][1] for c in configurations if c["head"] == head and c["arm"] == arm and c["seed_offset"] != 0.0
                       for p in c["proteins"] if p["group"] == g]
            rank2 = [s for s in smaller if s > 1e-7]
            if rank2:
                near = sum(s <= 1e-2 for s in rank2) / len(rank2)
                near3 = sum(s <= 1e-3 for s in rank2) / len(rank2)
                print(head, arm, label, f"rank two at 1e-7: {len(rank2)} of {len(smaller)}; of those, sigma2 <= 1e-3: {near3:.2f}, <= 1e-2: {near:.2f}")

print("\n== infinite centre standard errors (count of proteins), by head, arm and kind, pooled")
for head in ("untrained", "planted"):
    for arm in dict.fromkeys(c["arm"] for c in configurations):
        counts = {}
        total = 0
        for c in configurations:
            if c["head"] == head and c["arm"] == arm:
                for p in c["proteins"]:
                    total += 1
                    for kind, value in p["centre_standard_error"].items():
                        counts[kind] = counts.get(kind, 0) + (not math.isfinite(value))
        print(head, arm, "of", total, counts)

print("\n== wall time per arm (configurations, minutes in all, mean seconds)")
seconds = {}
for c in configurations:
    seconds.setdefault(c["arm"], []).append(c["seconds"])
for arm, values in seconds.items():
    print(f"{arm}: {len(values)}, {sum(values) / 60:.1f} min, {np.mean(values):.1f} s mean, {max(values):.0f} s longest")
