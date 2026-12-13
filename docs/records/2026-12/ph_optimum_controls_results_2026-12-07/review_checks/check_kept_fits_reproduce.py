"""Review of 7 December 2026: rerun, at the branch head, three control 3 fits that the run of 4b3b3806 kept from the
stopped run of 185088ff, and compare every fitted value. Argument: control3.json."""
import json
import sys

import numpy as np

import experiments.ph_optimum_planted_controls as m

runs = json.load(open(sys.argv[1]))["runs"]
chosen = [("A", "post_loop/raw/inert/own_field", "bernoulli", "fixed"), ("A", "inside/raw/inert/node", "expected", "free"),
          ("B_clean", "post_loop/normalised/live/own_field", "bernoulli", "fixed")]
print("head", m.code_version())
for world, arm, labels, gate in chosen:
    kept = [r for r in runs if r["world"] == world and r["arm"] == arm and r["labels"] == labels and r["head_gate"] == gate
            and r["world_seed"] == 0 and r["code_version"] == "185088ff"]
    assert len(kept) == 1, (world, arm, labels, gate, len(kept))
    kept = kept[0]
    task = [t for t in m.control3_tasks([0], 300, 0.05, 0.02, 0.25) if t["world"] == world and t["arm"] == arm
            and t["labels"] == labels and t["head_gate"] == gate][0]
    new = m.control3_run(task)
    centres = max(abs(a["fitted_centre"] - b["fitted_centre"]) for a, b in zip(kept["proteins"], new["proteins"]))
    widths = max(abs(a["fitted_width"] - b["fitted_width"]) for a, b in zip(kept["proteins"], new["proteins"]))
    print(world, arm, labels, gate, "largest centre difference", centres, "width", widths,
          "train", kept["train_loss"], new["train_loss"], "held-out", kept["held_out_loss"], new["held_out_loss"],
          "gains", float(np.max(np.abs(np.asarray(kept["fitted_gain"]) - np.asarray(new["fitted_gain"])))))
