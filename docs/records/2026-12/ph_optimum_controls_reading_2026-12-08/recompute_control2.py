"""Recompute control 2's readings from the per-protein records of control2.json (decision 9.135; Fable reading of
8 December 2026). Uses only each protein's own fields, never the JSON's by_group summaries, then compares with
those summaries and with the second tables of results.md. Planted worlds only: nothing here is measured on a
release of the project's graph.

Usage: python -I recompute_control2.py <control2.json> <results.md> <output directory>
"""
import csv
import json
import math
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

TOLERANCES = (1e-7, 1e-4, 1e-2)
BLIND = 1e-12
GROUPS = {1: "one", 2: "two", 3: "three_or_more"}
KINDS = ("width_fixed", "width_free", "width_and_gates_free", "width_gates_and_sensitivities_free")


def blind(value):
    return value is not None and value < BLIND


def flags(protein, tolerance):
    smaller = protein["pair_singular_values"][1]
    rank = smaller <= tolerance
    criterion = rank or blind(protein["mirror_change"])
    wider = criterion or blind(protein["second_solution_change"])
    span = max(protein["pair_residual_beyond_gates_with_protein_node"]) <= tolerance
    return rank, criterion, wider, span


def main():
    data = json.load(open(sys.argv[1]))
    page = Path(sys.argv[2]).read_text()
    out = Path(sys.argv[3])
    cells = defaultdict(dict)  # (head, offset, arm, group) -> world seed -> readings
    worlds = defaultdict(dict)  # (head, offset, arm) -> world seed -> share over all 47 proteins
    mismatches_json = 0
    for configuration in data["configurations"]:
        key = (configuration["head"], configuration["seed_offset"], configuration["arm"])
        whole = {}
        for tolerance in TOLERANCES:
            marks = [flags(protein, tolerance) for protein in configuration["proteins"]]
            whole[f"criterion_{tolerance:g}"] = sum(mark[1] for mark in marks) / len(marks)
            whole[f"wider_{tolerance:g}"] = sum(mark[2] for mark in marks) / len(marks)
        errors = [protein["centre_standard_error"] for protein in configuration["proteins"]]
        for kind in KINDS:
            values = [error[kind] for error in errors]
            whole[f"se_below_0.5_{kind}"] = sum(value < 0.5 for value in values) / len(values)
            whole[f"se_below_1_{kind}"] = sum(value < 1.0 for value in values) / len(values)
            whole[f"se_median_{kind}"] = statistics.median(values)
        whole["proteins"] = len(configuration["proteins"])
        worlds[key][configuration["world_seed"]] = whole
        for group, label in GROUPS.items():
            chosen = [protein for protein in configuration["proteins"] if protein["group"] == group]
            entry = {"proteins": len(chosen), "no_mirror": sum(protein["mirror_change"] is None for protein in chosen),
                     "second_inside": sum(protein["second_solution_change"] is not None for protein in chosen),
                     "second_blind": sum(blind(protein["second_solution_change"]) for protein in chosen)}
            for tolerance in TOLERANCES:
                marks = [flags(protein, tolerance) for protein in chosen]
                for index, name in enumerate(("rank", "criterion", "wider", "span")):
                    entry[f"{name}_{tolerance:g}"] = sum(mark[index] for mark in marks) / len(chosen)
            for kind in KINDS:
                values = [protein["centre_standard_error"][kind] for protein in chosen]
                entry[f"se_{kind}"] = statistics.median(values)
                entry[f"se_min_{kind}"] = min(values)
                entry[f"se_below_1_{kind}"] = sum(value < 1.0 for value in values)
            # against the JSON's own summary
            summary = configuration["by_group"][label]
            for tolerance in TOLERANCES:
                pairs = (("rank", "share_rank_at_most_1_at"), ("criterion", "share_rank_at_most_1_or_mirror_blind_at"),
                         ("wider", "share_rank_at_most_1_or_mirror_or_second_solution_blind_at"),
                         ("span", "share_pair_inside_gate_span_with_protein_node_at"))
                for mine, theirs in pairs:
                    if abs(entry[f"{mine}_{tolerance:g}"] - summary[f"{theirs}_{tolerance:g}"]) > 1e-12:
                        mismatches_json += 1
            for kind in KINDS:
                theirs = summary[f"median_centre_standard_error_{kind}"]
                if not (entry[f"se_{kind}"] == theirs or abs(entry[f"se_{kind}"] - theirs) <= 1e-9 * abs(theirs)):
                    mismatches_json += 1
            cells[key + (label,)][configuration["world_seed"]] = entry

    def mean(values):
        values = list(values)
        return sum(values) / len(values)

    rows = []
    for key in cells:
        per_world = cells[key]
        row = {"head": key[0], "offset": key[1], "arm": key[2], "group": key[3], "worlds": len(per_world),
               "proteins_summed": sum(entry["proteins"] for entry in per_world.values()),
               "no_mirror_summed": sum(entry["no_mirror"] for entry in per_world.values()),
               "second_inside_summed": sum(entry["second_inside"] for entry in per_world.values()),
               "second_blind_summed": sum(entry["second_blind"] for entry in per_world.values())}
        for tolerance in TOLERANCES:
            for name in ("rank", "criterion", "wider", "span"):
                values = [entry[f"{name}_{tolerance:g}"] for entry in per_world.values()]
                row[f"{name}_{tolerance:g}"] = mean(values)
                if name == "criterion":
                    row[f"criterion_{tolerance:g}_min_world"] = min(values)
                    row[f"criterion_{tolerance:g}_max_world"] = max(values)
        for kind in KINDS:
            row[f"se_{kind}"] = mean(entry[f"se_{kind}"] for entry in per_world.values())
            row[f"se_min_{kind}"] = min(entry[f"se_min_{kind}"] for entry in per_world.values())
            row[f"se_below_1_summed_{kind}"] = sum(entry[f"se_below_1_{kind}"] for entry in per_world.values())
        rows.append(row)
    with open(out / "control2_cells.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    world_rows = []
    for key, per_world in worlds.items():
        row = {"head": key[0], "offset": key[1], "arm": key[2]}
        for name in per_world[0]:
            if name == "proteins":
                continue
            values = [per_world[seed][name] for seed in sorted(per_world)]
            row[name] = " / ".join(f"{value:.3g}" for value in values)
        world_rows.append(row)
    with open(out / "control2_whole_world.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(world_rows[0]))
        writer.writeheader()
        writer.writerows(world_rows)

    # against the page's second tables
    by_key = {(row["head"], row["offset"], row["arm"], row["group"]): row for row in rows}
    heading = re.compile(r"^Control 2, (\w+) head, seed c = r_p ([+-]\d+): readings at the tolerances", re.M)
    checked = differing = 0
    examples = []
    positions = [(match.start(), match.group(1), float(match.group(2))) for match in heading.finditer(page)]
    for index, (start, head, offset) in enumerate(positions):
        end = page.find("\nControl 2,", start + 10)
        block = page[start:end if end > 0 else page.find("\n## Control 3", start)]
        for line in block.splitlines():
            if not line.startswith("| post_loop") and not line.startswith("| inside"):
                continue
            parts = [part.strip() for part in line.strip("|").split("|")]
            row = by_key[(head, offset, parts[0], parts[1])]
            for column, name in ((2, "rank"), (3, "criterion"), (4, "wider"), (5, "span")):
                printed = [float(value) for value in parts[column].split(" / ")]
                for tolerance, value in zip(TOLERANCES, printed):
                    checked += 1
                    if abs(round(row[f"{name}_{tolerance:g}"], 2) - value) > 0.0101:
                        differing += 1
                        examples.append((head, offset, parts[0], parts[1], name, tolerance, value, row[f"{name}_{tolerance:g}"]))
            for kind, value in zip(KINDS, parts[6].split(" / ")):
                checked += 1
                mine = row[f"se_{kind}"]
                printed = math.inf if value == "inf" else float(value)
                # the page prints two significant figures in e-notation above 1e4, two decimals below
                allowed = 0.05 * abs(printed) if "e" in value else 0.006
                if not (mine == printed or abs(mine - printed) <= allowed):
                    differing += 1
                    examples.append((head, offset, parts[0], parts[1], kind, None, value, mine))
            for column, name in ((7, "no_mirror_summed"),):
                checked += 1
                if int(parts[column]) != row[name]:
                    differing += 1
                    examples.append((head, offset, parts[0], parts[1], name, None, parts[column], row[name]))
            inside, blind_count = (int(value) for value in parts[8].split(" / "))
            checked += 2
            if inside != row["second_inside_summed"] or blind_count != row["second_blind_summed"]:
                differing += 1
                examples.append((head, offset, parts[0], parts[1], "second", None, parts[8], (row["second_inside_summed"], row["second_blind_summed"])))

    moved = [row for row in rows if row["criterion_0.01"] - row["criterion_1e-07"] >= 0.25]
    lines = [f"configurations {len(data['configurations'])}, code {data['code_version']}, run {data['run_date']}",
             f"cells (head, seed, arm, group): {len(rows)}",
             f"per-world group values differing from the JSON's by_group: {mismatches_json}",
             f"page cells checked: {checked}; differing: {differing}",
             f"cells whose criterion share at 1e-2 exceeds that at 1e-7 by 0.25 or more: {len(moved)} of {len(rows)}"]
    for example in examples[:20]:
        lines.append("  differs: " + repr(example))
    for row in sorted(moved, key=lambda row: (row["head"], row["arm"], row["group"], row["offset"])):
        lines.append(f"  moves: {row['head']:9s} {row['offset']:+.0f} {row['arm']:38s} {row['group']:14s} "
                     f"{row['criterion_1e-07']:.2f} / {row['criterion_0.0001']:.2f} / {row['criterion_0.01']:.2f}")
    (out / "control2_recompute.log").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
