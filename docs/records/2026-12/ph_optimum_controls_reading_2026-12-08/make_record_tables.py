"""Write the markdown tables of the record ph_optimum_controls_reading_2026-12-08.md from control2.json and
control3.json (decision 9.135; Fable reading of 8 December 2026). Every cell is computed from the per-protein and
per-slot records. Planted worlds only.

Usage: python -I make_record_tables.py <control2.json> <control3.json> <output directory>
"""
import json
import math
import statistics
import sys
from pathlib import Path

TOLERANCES = (1e-7, 1e-4, 1e-2)
GROUPS = ((1, "one"), (2, "two"), (3, "three or more"))
KINDS = ("width_fixed", "width_free", "width_and_gates_free", "width_gates_and_sensitivities_free")
two = json.load(open(sys.argv[1]))
three = json.load(open(sys.argv[2]))
out = Path(sys.argv[3])
arms = []
for configuration in two["configurations"]:
    if configuration["arm"] not in arms:
        arms.append(configuration["arm"])


def blind(value):
    return value is not None and value < 1e-12


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def share(configuration, group, tolerance, wider=False):
    chosen = [p for p in configuration["proteins"] if group in (None, p["group"])]
    hits = [p["pair_singular_values"][1] <= tolerance or blind(p["mirror_change"]) or (wider and blind(p["second_solution_change"])) for p in chosen]
    return sum(hits) / len(hits)


def cell(head, arm, offset, group, wider=False):
    chosen = [c for c in two["configurations"] if c["head"] == head and c["arm"] == arm and c["seed_offset"] == offset]
    return " / ".join(f"{mean(share(c, group, t, wider) for c in chosen):.2f}" for t in TOLERANCES)


def short(value):
    if value == math.inf:
        return "inf"
    if value >= 1e12:
        return "r"
    if value >= 9999.5:
        return f"{value:.1e}".replace("e+0", "e").replace("e+", "e")
    return f"{value:.0f}" if value >= 99.5 else f"{value:.1f}" if value >= 9.95 else f"{value:.2f}"


# table 1: the criterion's share per cell
lines = ["| arm | group | untrained head: c = r_p | c = r_p + 1 | c = r_p - 1 | planted head: c = r_p | c = r_p + 1 | c = r_p - 1 |", "|---|---|---|---|---|---|---|---|"]
for arm in arms:
    for group, label in GROUPS:
        lines.append(f"| {arm} | {label} | " + " | ".join(cell(head, arm, offset, group) for head in ("untrained", "planted") for offset in (0.0, 1.0, -1.0)) + " |")
(out / "table_control2_criterion.md").write_text("\n".join(lines) + "\n")

# table 2: the wider column, group two only (the only group it changes)
lines = ["| arm | untrained head: c = r_p + 1 | c = r_p - 1 | planted head: c = r_p + 1 | c = r_p - 1 |", "|---|---|---|---|---|"]
for arm in arms:
    if "raw/inert" in arm:
        lines.append(f"| {arm} | " + " | ".join(cell(head, arm, offset, 2, wider=True) for head in ("untrained", "planted") for offset in (1.0, -1.0)) + " |")
(out / "table_control2_second_solution.md").write_text("\n".join(lines) + "\n")

# table 3: whole world
lines = ["| arm | untrained head: 1e-7 | 1e-4 | 1e-2 | planted head: 1e-7 | 1e-4 | 1e-2 |", "|---|---|---|---|---|---|---|"]
for arm in arms:
    cells = []
    for head in ("untrained", "planted"):
        for tolerance in TOLERANCES:
            values = [share(c, None, tolerance) for c in two["configurations"] if c["head"] == head and c["arm"] == arm]
            above = sum(value > 0.5 for value in values)
            cells.append(f"{min(values):.2f} to {max(values):.2f} ({above})")
    lines.append(f"| {arm} | " + " | ".join(cells) + " |")
(out / "table_control2_whole_world.md").write_text("\n".join(lines) + "\n")

# table 4: standard errors, medians as the page gives them (mean over world seeds of the group's median), at c = r_p + 1
lines = ["| arm | group | untrained head: width held / width free / gates free / sensitivities free | planted head: the same four | planted head: smallest over proteins, worlds and seeds (width held; all free) | planted head: proteins below 1 pH (width held; all free) of |",
         "|---|---|---|---|---|---|"]
for arm in arms:
    if "normalised/inert" in arm:
        continue
    for group, label in GROUPS:
        cells = []
        for head in ("untrained", "planted"):
            chosen = [c for c in two["configurations"] if c["head"] == head and c["arm"] == arm and c["seed_offset"] == 1.0]
            cells.append(" / ".join(short(mean(statistics.median(p["centre_standard_error"][kind] for p in c["proteins"] if p["group"] == group) for c in chosen))
                                    for kind in KINDS))
        pooled = [p for c in two["configurations"] if c["head"] == "planted" and c["arm"] == arm for p in c["proteins"] if p["group"] == group]
        held = [p["centre_standard_error"]["width_fixed"] for p in pooled]
        free = [p["centre_standard_error"]["width_gates_and_sensitivities_free"] for p in pooled]
        lines.append(f"| {arm} | {label} | {cells[0]} | {cells[1]} | {short(min(held))}; {short(min(free))} | {sum(v < 1 for v in held)}; {sum(v < 1 for v in free)} of {len(pooled)} |")
(out / "table_control2_standard_errors.md").write_text("\n".join(lines) + "\n")

# control 3
runs = three["runs"]
arms3 = []
for run in runs:
    if run["arm"] not in arms3:
        arms3.append(run["arm"])


def sign(value):
    return (value > 0) - (value < 0)


def sides(arm, labels, gate, group):
    slot_hits = slot_total = hits = total = 0
    for run in runs:
        if run["world"] == "A" and run["arm"] == arm and run["labels"] == labels and run["head_gate"] == gate:
            for slot in run["slots"]:
                if slot["group"] == group:
                    slot_hits += sign(slot["fitted_offset"]) == sign(slot["planted_offset"])
                    slot_total += 1
            for p in run["proteins"]:
                if p["group"] == group:
                    hits += sign(p["fitted_centre"] - p["reference_rest"]) == sign(p["planted_centre"] - p["reference_rest"])
                    total += 1
    return f"{slot_hits / slot_total:.2f}; {hits}/{total}"


lines = ["| arm | Bernoulli, head gate fixed: one | two | three or more | Bernoulli, head gate free: one | two | three or more | expected, head gate fixed: one | two | three or more | expected, head gate free: one | two | three or more |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for arm in arms3:
    lines.append(f"| {arm} | " + " | ".join(sides(arm, labels, gate, group) for labels in ("bernoulli", "expected") for gate in ("fixed", "free") for group, _ in GROUPS) + " |")
(out / "table_control3_side_of_rest.md").write_text("\n".join(lines) + "\n")


def med(world, arm, labels, group, edge="off", key="fitted_centre"):
    values = [statistics.median(abs(p[key] - p["reference_rest"]) for p in run["proteins"] if p["group"] == group) for run in runs
              if run["world"] == world and run["arm"] == arm and run["labels"] == labels and run["edge_gates"] == edge and run["head_gate"] == "fixed"]
    return mean(values) if values else None


for labels in ("bernoulli", "expected"):
    header = "| arm | group | B, edge gates off | B, edge gates on |" + (" B clean |" if labels == "bernoulli" else "") + " A fitted | A planted | B off over A fitted | B off over A planted |"
    lines = [header, "|" + "---|" * header.count("|", 1)]
    for arm in arms3:
        if "normalised/inert" in arm:
            continue
        for group, label in GROUPS:
            b_off, b_on, clean = med("B", arm, labels, group), med("B", arm, labels, group, edge="on"), med("B_clean", arm, labels, group)
            a_fit, a_planted = med("A", arm, labels, group), med("A", arm, labels, group, key="planted_centre")
            middle = f" {clean:.3f} |" if labels == "bernoulli" else ""
            b_on_text = f"{b_on:.1e}" if b_on < 0.0005 else f"{b_on:.3f}"
            lines.append(f"| {arm} | {label} | {b_off:.3f} | {b_on_text} |{middle} {a_fit:.3f} | {a_planted:.3f} | {b_off / a_fit:.2f} | {b_off / a_planted:.2f} |")
    (out / f"table_control3_drift_{labels}.md").write_text("\n".join(lines) + "\n")

lines = ["| arm | Bernoulli, head gate fixed | Bernoulli, head gate free | expected, head gate fixed | expected, head gate free |", "|---|---|---|---|---|"]
for arm in arms3:
    cells = []
    for labels in ("bernoulli", "expected"):
        for gate in ("fixed", "free"):
            values = [run["held_out_loss_change_centres_at_rest"] for run in runs
                      if run["world"] == "A" and run["arm"] == arm and run["labels"] == labels and run["head_gate"] == gate]
            cells.append(f"{mean(values):+.4f} [{min(values):+.4f}, {max(values):+.4f}]")
    lines.append(f"| {arm} | " + " | ".join(cells) + " |")
(out / "table_control3_m4.md").write_text("\n".join(lines) + "\n")
print("tables written")
