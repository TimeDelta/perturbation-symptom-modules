"""M4 ablation table from a control 3 result file (review of 7 December 2026): held-out loss with every centre at r_p minus
the fitted model's (run field held_out_loss_change_centres_at_rest, over every held-out perturbation since 185088ff, an
unsettled one at its last iterate); world A, the four label and head-gate variants."""
import json, math, sys
import numpy as np
runs = json.load(open(sys.argv[1]))["runs"]
arms = list(dict.fromkeys(run["arm"] for run in runs))
variants = (("bernoulli", "fixed"), ("bernoulli", "free"), ("expected", "fixed"), ("expected", "free"))
print("| arm | " + " | ".join(f"{'Bernoulli' if l == 'bernoulli' else 'expected labels'}, head gate {g}" for l, g in variants) + " |")
print("|---|" + "---|" * len(variants))
for arm in arms:
    cells = []
    for labels, gate in variants:
        changes = [run["held_out_loss_change_centres_at_rest"] for run in runs
                   if run["arm"] == arm and run["world"] == "A" and run["labels"] == labels and run["head_gate"] == gate]
        finite = [v for v in changes if math.isfinite(v)]
        if not changes:
            cells.append("(not run)"); continue
        if not finite:
            cells.append(f"- ({len(changes)} of {len(changes)} non-finite)"); continue
        text = f"{np.mean(finite):+.4f} [{min(finite):+.4f}, {max(finite):+.4f}]"
        if len(finite) < len(changes):
            text += f" ({len(changes) - len(finite)} non-finite)"
        cells.append(text)
    print(f"| {arm} | " + " | ".join(cells) + " |")
