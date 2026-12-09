"""Facts about control3.json for results.md: fits with non-finite values, per-seed histories of chosen arms, wall time."""
import json
import math
import sys

import numpy as np

d = json.load(open(sys.argv[1]))
runs = d["runs"]
print("runs", len(runs), "code", d["code_version"], "run", d["run_date"], "seconds", d["seconds"])
bad = []
for run in runs:
    values = [p["fitted_centre"] for p in run["proteins"]] + [p["fitted_width"] for p in run["proteins"]] + [run["held_out_loss"], run["train_loss"]]
    if not all(math.isfinite(v) for v in values):
        bad.append(run)
for run in bad:
    print("NON-FINITE:", run["world_seed"], run["world"], run["arm"], run["labels"], run["head_gate"], run["edge_gates"],
          "planted unsettled", run["planted_unconverged_perturbations"], "largest unconverged", run["largest_unconverged_perturbations"],
          "largest iterations", run["largest_iterations"], "train", run["train_perturbations"],
          "history", [(h["step"], round(h["train_loss"], 4) if math.isfinite(h["train_loss"]) else h["train_loss"]) for h in run["history"]])
for arm in sys.argv[2:]:
    for run in runs:
        if run["arm"] == arm:
            print(arm, run["world_seed"], run["world"], run["labels"], run["head_gate"], run["edge_gates"],
                  "held-out", round(run["held_out_loss"], 4), "planted", round(run["held_out_loss_planted_model"], 4),
                  "at rest", round(run["held_out_loss_centres_at_rest"], 4), "train", round(run["train_loss"], 4),
                  "largest unconverged", run["largest_unconverged_perturbations"], "planted unsettled", run["planted_unconverged_perturbations"],
                  "max |c - r_p|", round(max(abs(p["fitted_centre"] - p["reference_rest"]) for p in run["proteins"]), 2),
                  "history", [round(h["train_loss"], 4) for h in run["history"]][:: 3])
seconds = {}
for run in runs:
    seconds.setdefault(run["arm"], []).append(run["seconds"])
for arm, s in seconds.items():
    print(f"{arm}: {len(s)} fits, {sum(s) / 60:.1f} min in all, {np.mean(s):.1f} s mean, {max(s):.0f} s longest")
print("planted unsettled by (seed, world, arm):", sorted({(r["world_seed"], r["world"], r["arm"], r["planted_unconverged_perturbations"]) for r in runs if r["planted_unconverged_perturbations"]}))
