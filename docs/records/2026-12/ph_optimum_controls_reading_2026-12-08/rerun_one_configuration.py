"""Run control 2 again for two configurations at the branch head of ph-controls-1207 and compare each protein's
readings with control2.json (decision 9.135; Fable reading of 8 December 2026). Run from the worktree that holds the
branch, with PYTHONPATH=. Planted worlds only.

Usage: PYTHONPATH=. python <this file> <control2.json> <output json>
"""
import json
import math
import sys

import experiments.ph_optimum_planted_controls as controls

saved = json.load(open(sys.argv[1]))
tasks = [(0, "planted", "post_loop/raw/live/own_field", 1.0), (1, "untrained", "inside/raw/inert/edge", -1.0)]
report = {"code_version": controls.code_version(), "saved_code_version": saved["code_version"], "configurations": []}
for world_seed, head_name, arm, offset in tasks:
    world = controls.make_world(world_seed)
    layout = controls.layout_of(world)
    sensitivity = controls.live_sensitivity(world, layout)
    head = (controls.untrained_head(world, 6, 8, world_seed) if head_name == "untrained"
            else controls.planted_head(world, layout, controls.planted_gain(), seed=world_seed))
    again = controls.control2_configuration(world, layout, controls.ARM_BY_NAME[arm], head, offset, sensitivity)
    before = next(c for c in saved["configurations"] if c["world_seed"] == world_seed and c["head"] == head_name
                  and c["arm"] == arm and c["seed_offset"] == offset)
    largest = {}
    for new, old in zip(again["proteins"], before["proteins"]):
        assert new["protein"] == old["protein"]
        pairs = [("norm_centre", new["norm_centre"], old["norm_centre"]), ("norm_width", new["norm_width"], old["norm_width"]),
                 ("sigma1", new["pair_singular_values"][0], old["pair_singular_values"][0]),
                 ("sigma2", new["pair_singular_values"][1], old["pair_singular_values"][1]),
                 ("mirror_change", new["mirror_change"], old["mirror_change"])]
        pairs += [("se_" + kind, new["centre_standard_error"][kind], old["centre_standard_error"][kind]) for kind in new["centre_standard_error"]]
        for name, a, b in pairs:
            if a is None or b is None:
                difference = 0.0 if a is b else math.inf
            elif a == b:
                difference = 0.0
            elif max(abs(a), abs(b)) >= 1e12:  # rounding-level residuals: only the order of magnitude is meaningful
                difference = 0.0 if min(abs(a), abs(b)) >= 1e12 else math.inf
            else:
                difference = abs(a - b) / max(abs(a), abs(b))
            largest[name] = max(largest.get(name, 0.0), difference)
    report["configurations"].append({"world_seed": world_seed, "head": head_name, "arm": arm, "seed_offset": offset,
                                     "proteins": len(again["proteins"]), "seconds": again["seconds"],
                                     "largest_relative_difference": largest})
    print(json.dumps(report["configurations"][-1]), flush=True)
json.dump(report, open(sys.argv[2], "w"), indent=1)
