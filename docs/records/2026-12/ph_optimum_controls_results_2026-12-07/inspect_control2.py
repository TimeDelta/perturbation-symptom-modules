"""Facts about control2.json for results.md (which proteins are mirror-blind at c = r_p, wall times, unsettled counts)."""
import json
import sys

import numpy as np

d = json.load(open(sys.argv[1]))
seen = set()
for c in d["configurations"]:
    if c["seed_offset"] == 0.0 and c["arm"] == "post_loop/raw/inert/own_field":
        for p in c["proteins"]:
            if p["group"] >= 2 and p["mirror_change"] < 1e-12:
                seen.add((c["world_seed"], c["head"], p["protein"], tuple(p["compartments"])))
print("blind multi-compartment at offset 0:", sorted(seen))
by_arm = {}
for c in d["configurations"]:
    by_arm.setdefault(c["arm"], []).append(c["seconds"])
for arm, s in by_arm.items():
    print(f"{arm}: {len(s)} configurations, {sum(s) / 60:.1f} min in all, {np.mean(s):.1f} s mean")
print("unsettled (arm, offset, seed, head, count):",
      sorted({(c["arm"], c["seed_offset"], c["world_seed"], c["head"], c["unconverged_perturbations"]) for c in d["configurations"] if c["unconverged_perturbations"]}))
print("total seconds", d["seconds"])
