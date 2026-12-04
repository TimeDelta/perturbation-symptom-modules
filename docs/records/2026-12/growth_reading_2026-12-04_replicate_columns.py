"""One illustration for the reading of 4 December 2026 of a limit of removing shared components: columns that are
correlated because they are near-copies of each other (replicate perturbations), not because every node shares common
factors. Synthetic: the check's World 1 at c = 0, noise 1, with 75 distinct columns each repeated 4 times (n = 300),
seeds 0 to 2. This world is this pass's own construction and is in no arm of the check. Prints R_k (see
growth_reading_2026-12-04_median_rule_probe.py) and the planted modules recovered by the centroid rule with the floor
at n = 300, at n / R_0, and after the 1.25 rule's removal. Run from the checkout's root with PYTHONPATH=. ."""
import importlib.util
from pathlib import Path

import numpy as np

from experiments.run_planted_growth_check import GrowthWorld, PlantSettings, first_world, similarity_floor
from experiments.run_planted_module_readout_test import WorldSettings

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("median_rule", HERE / "growth_reading_2026-12-04_median_rule_probe.py")
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)

for seed in (0, 1, 2):
    base = first_world(seed, 1.0, 75, 0.0, WorldSettings(num_nodes=600), PlantSettings())
    profiles = np.tile(base.profiles, (1, 4))
    world = GrowthWorld(base.neighbours, profiles, base.candidates, base.planted_members, base.planted_signs, base.shared)
    _, _, right = rule.world1_probe.spectrum(rule.world1_probe.unit_rows(profiles))
    residual = lambda count: profiles - (profiles @ right[:count].T) @ right[:count] if count else profiles
    ratios = [rule.unrelated_ratio(residual(count), 300 - count) for count in range(13)]
    below = [count for count, ratio in enumerate(ratios) if ratio <= 1.25]
    chosen = below[0] if below else 12
    print(f"seed {seed}: R_0..R_12 " + " ".join(f"{ratio:.2f}" for ratio in ratios) + f"; the 1.25 rule removes {chosen} (stop reached: {bool(below)}); n / R_0 = {300 / ratios[0]:.1f}")
    for label, used, floor in (("floor at n = 300, nothing removed", profiles, similarity_floor(600, 300)),
                               ("floor at n / R_0, nothing removed", profiles, similarity_floor(600, 300 / ratios[0])),
                               ("floor at n = 300 after the rule's removal", residual(chosen), similarity_floor(600, 300)),
                               ("the 75 distinct columns alone, floor at n = 75", base.profiles, similarity_floor(600, 75))):
        world_used = GrowthWorld(base.neighbours, used, base.candidates, base.planted_members, base.planted_signs, base.shared)
        arm = rule.measured(world_used, used, floor)
        print(f"   {label}: recovered {arm['planted_recovered']} of 8, precision {arm['precision']:.2f}, largest module {arm['largest_module']}, spurious of two or more {arm['spurious_of_two_or_more']}")
