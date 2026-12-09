"""Facts about the control 3 rerun of 185088ff for results.md (review of 7 December 2026). Argument: control3.json or the
control3.parts directory. Prints non-finite fits, rejected steps, unsettled counts, fits ending above their start, the
normalised live arms' offsets and losses, the head-gate-free losses, planted unsettled counts and wall times."""
import glob
import json
import math
import os
import sys

import numpy as np

source = sys.argv[1]
if os.path.isdir(source):
    runs = [json.load(open(path)) for path in sorted(glob.glob(os.path.join(source, "*.json")))]
    print("parts", len(runs), "codes", sorted({run.get("code_version") for run in runs}))
else:
    data = json.load(open(source))
    runs = data["runs"]
    print("runs", len(runs), "code", data["code_version"], "run", data.get("run_date"), "seconds", data["seconds"])


def key(run):
    return (run["world"], run["labels"], run["head_gate"], run["edge_gates"])


def finite(run):
    values = [p["fitted_centre"] for p in run["proteins"]] + [p["fitted_width"] for p in run["proteins"]] + [run["held_out_loss"], run["train_loss"]]
    return all(math.isfinite(v) for v in values)


print("\n== non-finite fits")
for run in runs:
    if not finite(run):
        print(run["world_seed"], key(run), run["arm"], "rejected", run["rejected_steps"],
              "history", [(h["step"], h["train_loss"]) for h in run["history"]])
print("count", sum(not finite(run) for run in runs), "of", len(runs))

print("\n== rejected steps, unsettled counts (nonzero only)")
for run in runs:
    fields = {name: run.get(name) for name in ("rejected_steps", "train_unsettled_at_start", "train_unsettled_at_end", "largest_unconverged_perturbations",
                                               "held_out_unconverged_fitted", "held_out_unconverged_centres_at_rest", "planted_unconverged_perturbations")}
    if any(fields.values()):
        print(run["world_seed"], key(run), run["arm"], fields, "settled under all", run["held_out_settled_under_all"], "of", run["held_out_perturbations"])

print("\n== fits whose training loss ended above its start")
for run in runs:
    if run["history"] and math.isfinite(run["train_loss"]) and run["train_loss"] > run["history"][0]["train_loss"]:
        print(run["world_seed"], key(run), run["arm"], "start", round(run["history"][0]["train_loss"], 4), "end", round(run["train_loss"], 4),
              "history", [round(h["train_loss"], 4) for h in run["history"]])

print("\n== by arm and variant: median |fitted offset| range over groups, largest |c - r_p|, held-out fitted / planted / at rest (means)")
arms = list(dict.fromkeys(run["arm"] for run in runs))
variants = sorted({key(run) for run in runs})
for arm in arms:
    for variant in variants:
        chosen = [run for run in runs if run["arm"] == arm and key(run) == variant and finite(run)]
        if not chosen:
            continue
        offsets = [run["by_group"][g]["median_abs_fitted_offset_from_rest"] for run in chosen for g in run["by_group"]]
        largest = max(abs(p["fitted_centre"] - p["reference_rest"]) for run in chosen for p in run["proteins"])
        mean = lambda name: np.mean([run[name] for run in chosen])  # noqa: E731
        settled = [run["held_out_losses_over_settled_under_all"] for run in chosen]
        print(f"{arm} {variant}: n {len(chosen)} offset {min(offsets):.2f}-{max(offsets):.2f} largest |c-r_p| {largest:.2f} "
              f"held-out {mean('held_out_loss'):.4f} / {mean('held_out_loss_planted_model'):.4f} / {mean('held_out_loss_centres_at_rest'):.4f} "
              f"train {np.mean([run['history'][0]['train_loss'] for run in chosen]):.4f}->{mean('train_loss'):.4f} "
              f"settled-under-all {np.mean([s['fitted'] for s in settled]):.4f} / {np.mean([s['planted'] for s in settled]):.4f} / {np.mean([s['centres_at_rest'] for s in settled]):.4f}")

print("\n== head gate free: off-support gate logits above -3 (share), world A")
for run in runs:
    if run["head_gate"] == "free" and run.get("fitted_head_gate_logit") is not None and finite(run):
        logits = np.asarray(run["fitted_head_gate_logit"])
        print(run["world_seed"], key(run), run["arm"], "share of gate logits above -3", round(float((logits > -3).mean()), 3))

print("\n== wall time per arm")
seconds = {}
for run in runs:
    seconds.setdefault(run["arm"], []).append(run["seconds"])
for arm, values in seconds.items():
    print(f"{arm}: {len(values)} fits, {sum(values) / 60:.1f} min in all, {np.mean(values):.1f} s mean, {max(values):.0f} s longest")
