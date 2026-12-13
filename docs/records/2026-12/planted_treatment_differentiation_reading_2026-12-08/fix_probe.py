"""Reading of 8 December 2026 (decision 9.162, test 1): the dose calibration after the fix, and the potency-varied
doses. Rebuilds the worlds of seeds 0 to 9 at both couplings with the check's own functions (imported unchanged; no
head is fitted, no growth run), and reports for every reliever pattern: the matched dose, the planted drive on its own
module against beta, whether the calibration of before 7 December 2026 would have refused it (planted value at the
largest dose above the target), and the first crossing on a grid ten times finer than the script's. For the
potency-varied set: the planted drive of each compound on its own module at the varied dose. Synthetic worlds only;
nothing here is measured on v5 or any release of the project's graph.

Run from the repository root:
  PYTHONPATH=. python docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/fix_probe.py
"""
import json
import sys
from pathlib import Path

import numpy as np

from experiments.run_planted_growth_check import PlantSettings
from experiments.run_planted_module_readout_test import WorldSettings
from experiments.run_planted_treatment_differentiation import (
    NEGATIVE_RELIEVER_STREAM, RELIEVER_STREAM, TreatmentSettings, calibrated_dose, compound_field,
    every_module_relievers, first_crossing_dose, one_module_relievers, opposing_pattern, planted_drive,
    planted_patient_relief, planted_value_of, potency_varied_relievers, treatment_world, unshared_members)
from mechanistic_pathway_learning.models.derived_relief import derived_relief

OUT = Path(__file__).with_name("fix_probe.json")


def pattern_report(world, module, pattern):
    target = -world.planted_half_way[module]
    value_of = lambda doses: planted_value_of(world, module, np.asarray(doses)[:, None] * pattern[None])
    dose = calibrated_dose(world, module, pattern)
    fine = first_crossing_dose(value_of, target, points_per_decade=100)
    grid = np.geomspace(1e-12, 1e6, 181)
    values = value_of(grid)
    crossings = int(((values[:-1] > target) & (values[1:] <= target)).sum())
    return {"module": module, "dose": dose, "fine_grid_dose": fine, "relative_gap": abs(dose - fine) / fine,
            "value_at_largest_minus_target": float(values[-1] - target), "old_calibration_refuses": bool(values[-1] > target),
            "downward_crossings_on_grid": crossings, "rising_steps": int((np.diff(values) > 1e-12).sum())}


def main():
    world_settings, plant_settings, settings = WorldSettings(), PlantSettings(), TreatmentSettings()
    records = []
    for kappa in (1.0, 4.0):
        for seed in range(10):
            world = treatment_world(seed, kappa, 1000, world_settings, plant_settings, settings)
            num_nodes = world.base.scaled_response.shape[1]
            per_module = unshared_members(world)
            # the relievers' patterns, drawn as one_module_relievers draws them
            generator = np.random.default_rng([seed, RELIEVER_STREAM])
            own = [pattern_report(world, k, opposing_pattern(m, s, settings.reliever_sources, generator, num_nodes))
                   for k, (m, s) in enumerate(per_module)]
            # the control's patterns, drawn as every_module_relievers draws them
            generator = np.random.default_rng([seed, NEGATIVE_RELIEVER_STREAM])
            control = []
            for _ in per_module:
                for k, (m, s) in enumerate(per_module):
                    control.append(pattern_report(world, k, opposing_pattern(m, s, settings.reliever_sources, generator, num_nodes)))
            relievers = one_module_relievers(world, settings)
            assert np.allclose([np.abs(r).max() for r in relievers], [o["dose"] for o in own])
            _, scaled, reached = compound_field(world, relievers)
            drive = planted_drive(world, scaled, reached)
            varied, factors = potency_varied_relievers(world, relievers, settings)
            _, vscaled, vreached = compound_field(world, varied)
            vdrive = planted_drive(world, vscaled, vreached)
            links = world_settings.planted_link * world.placement.astype(float)
            truth = planted_patient_relief(world, vdrive, links, world_settings.planted_leak)
            leak = np.full(world.placement.shape[1], world_settings.planted_leak)
            derived = {f"{w}/{o}": derived_relief(vdrive, links, world.placement, leak, w, o).tolist()
                       for w in ("joint", "mean_link") for o in ("activation_fall", "logit")}
            records.append({"seed": seed, "kappa": kappa, "beta": world.planted_bias, "own_patterns": own, "control_patterns": control,
                            "own_drive_matched": np.diag(drive).tolist(), "factors": factors.tolist(),
                            "drive_varied": vdrive.tolist(), "truth_varied": truth.tolist(), "derived_planted_varied": derived,
                            "placement": [np.flatnonzero(r).tolist() for r in world.placement]})
            print(f"seed {seed} kappa {kappa:g} done", file=sys.stderr, flush=True)
    OUT.write_text(json.dumps(records, indent=1) + "\n")

    print("## A. The relievers' patterns (8 per world) and the control's (64 per world), seeds 0 to 9")
    for label, key in (("relievers", "own_patterns"), ("control", "control_patterns")):
        for kappa in (1.0, 4.0):
            pats = [(r["seed"], p) for r in records if r["kappa"] == kappa for p in r[key]]
            refused = [(s, p["module"]) for s, p in pats if p["old_calibration_refuses"]]
            multi = sum(p["downward_crossings_on_grid"] > 1 for _, p in pats)
            rising = sum(p["rising_steps"] > 0 for _, p in pats)
            gap = max(p["relative_gap"] for _, p in pats)
            doses = [p["dose"] for _, p in pats]
            print(f"{label} kappa {kappa:g}: {len(pats)} patterns, all given a dose; the calibration of before 7 December would refuse "
                  f"{len(refused)} (seed, module): {refused}; patterns whose value rises somewhere on the dose grid: {rising}; "
                  f"with more than one downward crossing of the target: {multi}; largest relative gap between the script's dose "
                  f"and the first crossing on a grid ten times finer: {gap:.2e}; doses {min(doses):.2e} to {max(doses):.2e}, median {np.median(doses):.2e}")
    print("\n## B. The planted drive of each reliever on its own module at the matched dose, minus beta")
    for kappa in (1.0, 4.0):
        dev = np.concatenate([np.asarray(r["own_drive_matched"]) - r["beta"] for r in records if r["kappa"] == kappa])
        print(f"kappa {kappa:g}: largest |drive - beta| {np.abs(dev).max():.2e} over {dev.size} relievers (beta {records[0]['beta']:.3f})")
    print("\n## C. The potency-varied set: the planted drive on the own module at the varied dose")
    for kappa in (1.0, 4.0):
        rows = [(r["seed"], k, r["factors"][k], r["drive_varied"][k][k]) for r in records if r["kappa"] == kappa for k in range(8)]
        up = [x for x in rows if x[2] > 1]
        weaker = [x for x in up if x[3] > records[0]["beta"]]
        positive = [x for x in rows if x[3] > 0]
        d = np.asarray([x[3] for x in rows])
        print(f"kappa {kappa:g}: own drive from {d.min():.2f} to {d.max():.2f} (matched: {records[0]['beta']:.2f}); of {len(up)} compounds at a factor above 1, "
              f"{len(weaker)} have a WEAKER own drive than at the matched dose; own drive above zero (the compound raises its own module): {len(positive)}")
        for x in weaker:
            print(f"   seed {x[0]} class {x[1]}: factor {x[2]:.3f}, own drive {x[3]:+.3f}")
        f = np.log10([x[2] for x in rows])
        print(f"   Spearman-type check: correlation of log factor with own drive {np.corrcoef(f, d)[0, 1]:+.2f}")
    print("\n## D. Seed 8, kappa 4, class 0 of the potency-varied set")
    r = next(x for x in records if x["seed"] == 8 and x["kappa"] == 4.0)
    np.set_printoptions(precision=3, suppress=True, linewidth=200)
    print("placement (symptoms of each class):", r["placement"])
    print("factors:", np.asarray(r["factors"]))
    print("planted drive of compound 0 on modules 0..7:", np.asarray(r["drive_varied"][0]))
    print("planted drive of every compound on module 0:", np.asarray(r["drive_varied"])[:, 0])
    print("truth's relief of class 0 by compounds 0..7:", np.asarray(r["truth_varied"][0]))
    for key, value in r["derived_planted_varied"].items():
        print(f"planted arm, {key}, relief of class 0:", np.asarray(value[0]))
    print("pattern report for module 0's reliever:", r["own_patterns"][0])


if __name__ == "__main__":
    main()
