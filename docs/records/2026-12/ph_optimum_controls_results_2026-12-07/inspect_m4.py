"""M4 ablation from control3.json: held-out loss with centres set to r_p minus the fitted model's, per arm, world A."""
import json
import math
import sys

import numpy as np

runs = json.load(open(sys.argv[1]))["runs"]
arms = list(dict.fromkeys(run["arm"] for run in runs))
print("| arm | Bernoulli, head gate fixed | Bernoulli, head gate free | expected labels |")
print("|---|---|---|---|")
for arm in arms:
    cells = []
    for labels, gate in (("bernoulli", "fixed"), ("bernoulli", "free"), ("expected", "fixed")):
        changes = [run["held_out_loss_change_centres_at_rest"] for run in runs
                   if run["arm"] == arm and run["world"] == "A" and run["labels"] == labels and run["head_gate"] == gate]
        finite = [value for value in changes if math.isfinite(value)]
        if not finite:
            cells.append(f"- ({len(changes) - len(finite)} of {len(changes)} non-finite)")
            continue
        text = f"{np.mean(finite):+.4f} [{min(finite):+.4f}, {max(finite):+.4f}]"
        if len(finite) < len(changes):
            text += f" ({len(changes) - len(finite)} non-finite)"
        cells.append(text)
    print(f"| {arm} | " + " | ".join(cells) + " |")
