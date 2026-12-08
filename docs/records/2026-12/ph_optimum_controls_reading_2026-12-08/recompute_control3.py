"""Recompute control 3's readings from the per-protein and per-slot records of control3.json (decision 9.135; Fable
reading of 8 December 2026), without the JSON's by_group summaries, and compare with them and with results.md.
Adds two readings the page does not print: the accuracy of the side of r_p per protein (the page's accuracy is per
(protein, compartment) slot, about each compartment's own rest, whose level for an unmoved start is not one half),
and the slot accuracy a centre left exactly at r_p would score. Planted worlds only.

Usage: python -I recompute_control3.py <control3.json> <results.md>
"""
import json
import math
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

GROUPS = {1: "one", 2: "two", 3: "three_or_more"}
data = json.load(open(sys.argv[1]))
page = Path(sys.argv[2]).read_text()
runs = data["runs"]
arms = []
for run in runs:
    if run["arm"] not in arms:
        arms.append(run["arm"])


def sign(value):
    return (value > 0) - (value < 0)


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else float("nan")


def wilson(hits, total):
    if total == 0:
        return (float("nan"), float("nan"))
    z, p = 1.96, hits / total
    centre = (p + z * z / (2 * total)) / (1 + z * z / total)
    half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / (1 + z * z / total)
    return centre - half, centre + half


print(f"control3.json: {len(runs)} fits; code versions {sorted(set(run['code_version'] for run in runs))}; run {data['run_date']}")
nonfinite = [run for run in runs if not all(math.isfinite(p["fitted_centre"]) and math.isfinite(p["fitted_width"]) for p in run["proteins"])]
print(f"fits with a non-finite centre or width: {len(nonfinite)}; rejected steps in all: {sum(run['rejected_steps'] for run in runs)}")

# ---- world A: side of rest
print("\n== World A: side-of-rest accuracy per slot (mean of three world shares; pooled hits/slots), per-protein side of r_p "
      "(pooled hits/proteins, 95% Wilson interval), and what a centre left at r_p scores per slot ==")
mismatch = 0
accuracy_rows = {}
for labels in ("bernoulli", "expected"):
    for gate in ("fixed", "free"):
        print(f"\n-- labels {labels}, head gate {gate}")
        for arm in arms:
            chosen = [run for run in runs if run["world"] == "A" and run["arm"] == arm and run["labels"] == labels and run["head_gate"] == gate]
            line = [f"{arm:38s}"]
            for group, label in GROUPS.items():
                shares, hits, total, protein_hits, protein_total, rest_hits = [], 0, 0, 0, 0, 0
                for run in chosen:
                    slots = [slot for slot in run["slots"] if slot["group"] == group]
                    same = [sign(slot["fitted_offset"]) == sign(slot["planted_offset"]) for slot in slots]
                    shares.append(mean(same))
                    hits += sum(same)
                    total += len(same)
                    if abs(mean(same) - run["by_group"][label]["side_of_rest_accuracy"]) > 1e-12:
                        mismatch += 1
                    reference = {p["protein"]: p for p in run["proteins"]}
                    for slot in slots:
                        p = reference[slot["protein"]]
                        rest = p["fitted_centre"] - slot["fitted_offset"]
                        rest_hits += sign(p["reference_rest"] - rest) == sign(slot["planted_offset"])
                    for p in run["proteins"]:
                        if p["group"] == group:
                            protein_hits += sign(p["fitted_centre"] - p["reference_rest"]) == sign(p["planted_centre"] - p["reference_rest"])
                            protein_total += 1
                low, high = wilson(protein_hits, protein_total)
                accuracy_rows[(labels, gate, arm, label)] = mean(shares)
                line.append(f"{label[:5]}: slot {mean(shares):.2f} ({hits}/{total}; at r_p {rest_hits}/{total}) "
                            f"protein {protein_hits}/{protein_total}={protein_hits / protein_total:.2f} [{low:.2f},{high:.2f}]")
            print(" | ".join(line))
print(f"\nper-fit group accuracies differing from the JSON's by_group: {mismatch}")

# against the page's world A tables (side-of-rest accuracy column)
checked = differing = 0
for labels in ("bernoulli", "expected"):
    for gate in ("fixed", "free"):
        start = page.find(f"Control 3, world A, {labels} labels, head gate {gate} ")
        end = page.find("\nControl 3,", start + 10)
        for line in page[start:end].splitlines():
            if line.startswith("| post_loop") or line.startswith("| inside"):
                parts = [part.strip() for part in line.strip("|").split("|")]
                checked += 1
                if abs(float(parts[2]) - round(accuracy_rows[(labels, gate, parts[0], parts[1])], 2)) > 0.0101:
                    differing += 1
                    print("  differs:", labels, gate, parts[0], parts[1], parts[2], accuracy_rows[(labels, gate, parts[0], parts[1])])
print(f"page side-of-rest cells checked: {checked}; differing: {differing}")

# ---- pooled over arms that can move the centre (not normalised inert)
print("\n== World A, pooled over the nine arms whose centres can move (normalised inert arms left out) ==")
for labels in ("bernoulli", "expected"):
    for gate in ("fixed", "free"):
        for group, label in GROUPS.items():
            hits = total = phits = ptotal = base = 0
            for run in runs:
                if run["world"] != "A" or run["labels"] != labels or run["head_gate"] != gate or "normalised/inert" in run["arm"]:
                    continue
                reference = {p["protein"]: p for p in run["proteins"]}
                for slot in run["slots"]:
                    if slot["group"] == group:
                        hits += sign(slot["fitted_offset"]) == sign(slot["planted_offset"])
                        p = reference[slot["protein"]]
                        base += sign(p["reference_rest"] - (p["fitted_centre"] - slot["fitted_offset"])) == sign(slot["planted_offset"])
                        total += 1
                for p in run["proteins"]:
                    if p["group"] == group:
                        phits += sign(p["fitted_centre"] - p["reference_rest"]) == sign(p["planted_centre"] - p["reference_rest"])
                        ptotal += 1
            low, high = wilson(phits, ptotal)
            print(f"{labels:9s} gate {gate:5s} {label:14s} slot {hits}/{total}={hits / total:.3f} (centre at r_p would score {base}/{total}={base / total:.3f}) "
                  f"protein side of r_p {phits}/{ptotal}={phits / ptotal:.3f} [{low:.3f},{high:.3f}]")

# ---- unmoved start (normalised inert arms)
print("\n== Unmoved start (normalised inert arms, world A, Bernoulli, head gate fixed): slot accuracy and per-protein side of r_p ==")
for arm in arms:
    if "normalised/inert" not in arm:
        continue
    for group, label in GROUPS.items():
        chosen = [run for run in runs if run["world"] == "A" and run["arm"] == arm and run["labels"] == "bernoulli" and run["head_gate"] == "fixed"]
        shares = [mean(sign(s["fitted_offset"]) == sign(s["planted_offset"]) for s in run["slots"] if s["group"] == group) for run in chosen]
        phits = sum(sign(p["fitted_centre"] - p["reference_rest"]) == sign(p["planted_centre"] - p["reference_rest"])
                    for run in chosen for p in run["proteins"] if p["group"] == group)
        ptotal = sum(p["group"] == group for run in chosen for p in run["proteins"])
        moved = max(abs(abs(p["fitted_centre"] - p["reference_rest"]) - 0.05) for run in chosen for p in run["proteins"])
        print(f"{arm:38s} {label:14s} slot {mean(shares):.2f}  protein side of r_p {phits}/{ptotal}  largest | |c - r_p| - 0.05 | {moved:.1e}")

# ---- world B drift beside world A's offsets, per protein |c - r_p|
print("\n== Median |fitted c - r_p| per protein (mean of three world medians): B off / B on / B clean / A fitted / A planted; "
      "and B off over A fitted, B off over A planted ==")
def med(world, arm, labels, group, edge="off", gate="fixed", key="fitted_centre"):
    values = []
    for run in runs:
        if run["world"] == world and run["arm"] == arm and run["labels"] == labels and run["edge_gates"] == edge and run["head_gate"] == gate:
            values.append(statistics.median(abs(p[key] - p["reference_rest"]) for p in run["proteins"] if p["group"] == group))
    return mean(values) if values else float("nan")
counts = defaultdict(int)
for labels in ("bernoulli", "expected"):
    print(f"\n-- labels {labels}")
    for arm in arms:
        for group, label in GROUPS.items():
            b_off, b_on = med("B", arm, labels, group), med("B", arm, labels, group, edge="on")
            clean = med("B_clean", arm, labels, group)
            a_fit, a_planted = med("A", arm, labels, group), med("A", arm, labels, group, key="planted_centre")
            print(f"{arm:38s} {label:14s} {b_off:.3f} / {b_on:.3f} / {clean:.3f} / {a_fit:.3f} / {a_planted:.3f}   "
                  f"ratio {b_off / a_fit:.2f}, {b_off / a_planted:.2f}; on {b_on / a_fit:.2f}, {b_on / a_planted:.2f}")
            if "normalised/inert" not in arm:
                counts[(labels, "cells")] += 1
                counts[(labels, "B off >= A planted")] += b_off >= a_planted
                counts[(labels, "B off >= half A planted")] += b_off >= 0.5 * a_planted
                counts[(labels, "B off >= A fitted")] += b_off >= a_fit
                counts[(labels, "B off >= half A fitted")] += b_off >= 0.5 * a_fit
                counts[(labels, "B on >= A planted")] += b_on >= a_planted
                counts[(labels, "B on >= half A planted")] += b_on >= 0.5 * a_planted
                counts[(labels, "B on >= A fitted")] += b_on >= a_fit
                counts[(labels, "B on >= half A fitted")] += b_on >= 0.5 * a_fit
                if labels == "bernoulli":
                    counts[(labels, "B clean >= A planted")] += clean >= a_planted
                    counts[(labels, "B clean >= half A planted")] += clean >= 0.5 * a_planted
                    counts[(labels, "B clean >= A fitted")] += clean >= a_fit
print("\ncounts over the 27 (arm, group) cells whose centres can move:")
for key, value in counts.items():
    print("  ", key, value)

# ---- recovered offsets: fitted against planted offset from r_p, world A
print("\n== World A: is the fitted offset the planted one? median |fitted c - planted c| per protein, and correlation of offsets from r_p, "
      "pooled over the nine moving arms ==")
for labels in ("bernoulli", "expected"):
    for gate in ("fixed", "free"):
        errors, xs, ys = [], [], []
        for run in runs:
            if run["world"] == "A" and run["labels"] == labels and run["head_gate"] == gate and "normalised/inert" not in run["arm"]:
                for p in run["proteins"]:
                    errors.append(abs(p["fitted_centre"] - p["planted_centre"]))
                    xs.append(p["planted_centre"] - p["reference_rest"])
                    ys.append(p["fitted_centre"] - p["reference_rest"])
        mx, my = mean(xs), mean(ys)
        corr = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
        print(f"{labels:9s} gate {gate:5s}: median |error| {statistics.median(errors):.3f} pH over {len(errors)}; pooled correlation {corr:+.3f}")

# ---- M4 and losses
print("\n== M4: held-out loss with centres at r_p minus fitted (mean [smallest, largest] over world seeds) and how many of the three are positive ==")
for arm in arms:
    line = [f"{arm:38s}"]
    for labels in ("bernoulli", "expected"):
        for gate in ("fixed", "free"):
            values = [run["held_out_loss_change_centres_at_rest"] for run in runs
                      if run["world"] == "A" and run["arm"] == arm and run["labels"] == labels and run["head_gate"] == gate]
            line.append(f"{mean(values):+.4f} [{min(values):+.4f},{max(values):+.4f}] {sum(v > 0 for v in values)}/3")
    print(" | ".join(line))
for labels in ("bernoulli", "expected"):
    for gate in ("fixed", "free"):
        values = [run["held_out_loss_change_centres_at_rest"] for run in runs
                  if run["world"] == "A" and run["labels"] == labels and run["head_gate"] == gate and "normalised/inert" not in run["arm"]]
        fitted_above = sum(run["held_out_loss"] > run["held_out_loss_planted_model"] for run in runs
                           if run["world"] == "A" and run["labels"] == labels and run["head_gate"] == gate)
        print(f"{labels:9s} gate {gate:5s}: M4 change positive in {sum(v > 0 for v in values)} of {len(values)} fits (nine moving arms); "
              f"median {statistics.median(values):+.5f}; fitted held-out loss above the planted model's in {fitted_above} of 36")

print("\n== Head gate free against fixed, world A, per-arm means over world seeds: training end, held-out fitted, held-out planted ==")
for labels in ("bernoulli", "expected"):
    for gate in ("fixed", "free"):
        train, held, planted = [], [], []
        for arm in arms:
            chosen = [run for run in runs if run["world"] == "A" and run["arm"] == arm and run["labels"] == labels and run["head_gate"] == gate]
            train.append(mean(run["train_loss"] for run in chosen))
            held.append(mean(run["held_out_loss"] for run in chosen))
            planted.append(mean(run["held_out_loss_planted_model"] for run in chosen))
        print(f"{labels:9s} gate {gate:5s}: training end {min(train):.3f}-{max(train):.3f}; held-out fitted {min(held):.3f}-{max(held):.3f}; "
              f"planted {min(planted):.3f}-{max(planted):.3f}")

rising = [run for run in runs if run["history"][-1]["train_loss"] > run["history"][0]["train_loss"] + 1e-6 or run["train_loss"] > run["history"][0]["train_loss"] + 1e-6]
rising_end = [run for run in runs if run["train_loss"] > run["history"][0]["train_loss"] + 1e-6]
print(f"\nfits whose training loss ends above its first step's by more than 1e-6: {len(rising_end)} of {len(runs)}")
by = defaultdict(int)
for run in rising_end:
    by[(run["arm"], run["world"], run["labels"], run["head_gate"], run["edge_gates"])] += 1
for key, value in sorted(by.items()):
    print("  ", key, value)
if rising_end:
    worst = max(rising_end, key=lambda run: run["train_loss"] - run["history"][0]["train_loss"])
    print(f"   largest rise {worst['train_loss'] - worst['history'][0]['train_loss']:.4f}: {worst['world']} seed {worst['world_seed']} {worst['arm']} "
          f"({worst['history'][0]['train_loss']:.4f} to {worst['train_loss']:.4f})")
print("\nunsettled perturbations, most in one fit, by world (training at start / at end / at some step; held-out under the fit):")
for world in ("A", "B", "B_clean"):
    chosen = [run for run in runs if run["world"] == world]
    print(f"   {world}: {max(run['train_unsettled_at_start'] for run in chosen)} / {max(run['train_unsettled_at_end'] for run in chosen)} / "
          f"{max(max(h['train_unsettled'] for h in run['history']) for run in chosen)} (logged steps only) ; {max(run['held_out_unconverged_fitted'] for run in chosen)}; "
          f"arms with any: {sorted(set(run['arm'] for run in chosen if run['train_unsettled_at_end'] or run['train_unsettled_at_start'] or run['held_out_unconverged_fitted']))}")

# ---- is the fitted centre nearer the planted one than r_p, where every fit starts, is?
print("\n== World A, head gate fixed, the nine moving arms: median |fitted - planted centre|, median |planted centre - r_p| (the error of a "
      "centre left at r_p), and the share of proteins whose fitted centre is the nearer of the two ==")
families = (("all nine", lambda arm: True), ("raw inert", lambda arm: "raw/inert" in arm), ("raw live", lambda arm: "raw/live" in arm),
            ("normalised live", lambda arm: "normalised/live" in arm))
for labels in ("bernoulli", "expected"):
    for name, chosen in families:
        for group in (None, 1, 2, 3):
            if name != "all nine" and group is not None:
                continue
            errors, at_rest = [], []
            for run in runs:
                if run["world"] == "A" and run["labels"] == labels and run["head_gate"] == "fixed" and "normalised/inert" not in run["arm"] and chosen(run["arm"]):
                    for p in run["proteins"]:
                        if group in (None, p["group"]):
                            errors.append(abs(p["fitted_centre"] - p["planted_centre"]))
                            at_rest.append(abs(p["planted_centre"] - p["reference_rest"]))
            nearer = sum(a < b for a, b in zip(errors, at_rest))
            print(f"{labels:9s} {name:16s} group {GROUPS.get(group, 'all'):14s} {statistics.median(errors):.3f} / {statistics.median(at_rest):.3f} / "
                  f"{nearer}/{len(errors)}={nearer / len(errors):.3f}")
