"""Second World 1 probe for the reading of 4 December 2026 (docs/records/2026-12/growth_reading_2026-12-04.md): a
data-decided count of the components removed, set on seeds 0 to 2 and then tested on seeds 3 to 5.

Synthetic worlds only (World 1 of experiments/run_planted_growth_check.py, 600 nodes; noise 0.5/1/2, n
30/100/300/1000, column correlation 0/0.5/0.9). The check's functions are imported unchanged; nothing in the check or
its page is written. Every arm is `local_peaks` seeds, centroid admission unless named, no resamples.

The statistic. The floor of 9.158 (10) assumes that two unrelated nodes' profiles have the cosine of two independent
vectors of n entries. R measures whether they do: the median over all pairs of candidate nodes of the squared cosine
of their profiles, divided by the median that independent profiles of that many columns would give (the median of a
Beta(1/2, (n - 1)/2) variable). R = 1 when unrelated nodes look unrelated; n / R is the number of independent columns
as a pair of unrelated nodes sees it. The median is used so that the few pairs inside a module (about 0.2% of pairs
here) do not move it, which is what spoilt the participation ratio (the 3 December reading, section 1.3).

The rule (`median_rule_125`). Take the principal components of the candidate profiles after each is scaled to unit
length. For k = 0, 1, 2, ... project the first k out of every profile and compute R_k on the residual (with n - k
columns in the reference). Stop at the first k with R_k <= 1.25, or at K_MAX = 12 when none is. Growth then runs on
the residual with the floor of (10) at n columns. `median_rule_115` stops at R_k <= 1.15 instead; `median_rule_125_nk`
is the 1.25 rule with the floor at n - k columns, the residual's own dimension.

How the two thresholds were set, so that the test is read for what it is: both were chosen after computing R_k (not
any recovery) on the 108 worlds of seeds 0 to 2. There R_0 at c = 0 is 0.983 to 1.029; at c > 0 R_5 (the true count)
is 0.997 to 1.158 and R_4 (one short) is 1.111 to 8.9 at c = 0.5 and 3.98 to 238 at c = 0.9, the values below 1.25
all at c = 0.5, n = 30. So no single threshold
puts every one of those 72 worlds at 5; 1.15 runs past 5 in one world and stops at 4 in one, 1.25 stops at 4 in a few
worlds at n = 30. Seeds 3 to 5 were not looked at before the thresholds were fixed.

Arms: centroid, raw_L5 (the page's shared_factor), unit_L5, oracle (the true factors), min_to_members (the page's
arm, on the raw profiles), median_rule_125, median_rule_115, median_rule_125_nk.

Run from the checkout's root:
    PYTHONPATH=. python docs/records/2026-12/growth_reading_2026-12-04_median_rule_probe.py
Appends each finished world to growth_reading_2026-12-04_median_rule_probe.partial.jsonl and writes
growth_reading_2026-12-04_median_rule_probe.json at the end.
"""
import importlib.util
import itertools
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.stats import beta

from experiments.run_planted_growth_check import (PlantSettings, first_world, grow_modules, growth_measures,
                                                  growth_seeds, planted_mean, similarity_floor)
from experiments.run_planted_module_readout_test import WorldSettings

HERE = Path(__file__).parent
PARTIAL = HERE / "growth_reading_2026-12-04_median_rule_probe.partial.jsonl"
OUTPUT = HERE / "growth_reading_2026-12-04_median_rule_probe.json"
R_STOPS = (1.25, 1.15)
K_MAX = 12
SEEDS = (0, 1, 2, 3, 4, 5)

_spec = importlib.util.spec_from_file_location("world1_probe", HERE / "growth_reading_2026-12-04_world1_probe.py")
world1_probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(world1_probe)


def unrelated_ratio(profiles, columns):
    """R: median squared cosine over node pairs against its value for independent profiles of `columns` entries."""
    norms = np.linalg.norm(profiles, axis=1, keepdims=True)
    unit = profiles / np.where(norms > 0, norms, 1.0)
    squared = (unit @ unit.T)[np.triu_indices(profiles.shape[0], 1)] ** 2
    return float(np.median(squared) / beta.median(0.5, (columns - 1) / 2.0))


def measured(world, profiles, floor, admission="centroid"):
    seeds = growth_seeds("local_peaks", profiles, world.neighbours, world.candidates)
    modules, _ = grow_modules(profiles, world.neighbours, world.candidates, seeds, floor, admission)
    measures = growth_measures(world, modules)
    return {"planted_recovered": measures["planted_recovered"], "precision": planted_mean(measures, "precision"),
            "recall": planted_mean(measures, "recall"), "largest_module": measures["largest_module"],
            "modules_of_two_or_more": measures["modules_of_two_or_more"],
            "spurious_of_two_or_more": measures["spurious_of_two_or_more"],
            "shared_node_in_both": measures["shared_node_in_both"]}


def run(job):
    seed, noise, num_columns, correlation = job
    started = time.time()
    settings = PlantSettings()
    world = first_world(seed, noise, num_columns, correlation, WorldSettings(num_nodes=600), settings)
    num_nodes = world.profiles.shape[0]
    floor = similarity_floor(num_nodes, num_columns)
    mixing = world1_probe.true_mixing(seed, noise, num_columns, correlation, settings, num_nodes)
    _, _, raw_right = world1_probe.spectrum(world.profiles)
    _, _, unit_right = world1_probe.spectrum(world1_probe.unit_rows(world.profiles))

    def residual(basis):
        return world.profiles - (world.profiles @ basis.T) @ basis if basis.shape[0] else world.profiles

    ratios = [unrelated_ratio(residual(unit_right[:count]), num_columns - count) for count in range(min(K_MAX, num_columns - 2) + 1)]
    chosen, reached = {}, {}
    for stop in R_STOPS:
        below = [count for count, ratio in enumerate(ratios) if ratio <= stop]
        reached[stop] = bool(below)
        chosen[stop] = below[0] if below else len(ratios) - 1
    arms = {"centroid": measured(world, world.profiles, floor),
            "raw_L5": measured(world, residual(raw_right[:5]), floor),
            "unit_L5": measured(world, residual(unit_right[:5]), floor),
            "oracle": measured(world, residual(np.linalg.qr(mixing.T)[0].T) if mixing is not None else world.profiles, floor),
            "min_to_members": measured(world, world.profiles, floor, "min_to_members"),
            "median_rule_125": measured(world, residual(unit_right[:chosen[1.25]]), floor),
            "median_rule_115": measured(world, residual(unit_right[:chosen[1.15]]), floor),
            "median_rule_125_nk": measured(world, residual(unit_right[:chosen[1.25]]), similarity_floor(num_nodes, num_columns - chosen[1.25]))}
    return {"seed": seed, "noise": noise, "columns": num_columns, "column_correlation": correlation,
            "ratios": ratios, "removed": {str(stop): chosen[stop] for stop in R_STOPS},
            "stop_reached": {str(stop): reached[stop] for stop in R_STOPS}, "arms": arms, "seconds": time.time() - started}


def main():
    from threadpoolctl import threadpool_limits

    done = {}
    if PARTIAL.exists():
        for line in PARTIAL.read_text().splitlines():
            entry = json.loads(line)
            done[(entry["seed"], entry["noise"], entry["columns"], entry["column_correlation"])] = entry
    jobs = [job for job in itertools.product(SEEDS, (0.5, 1.0, 2.0), (30, 100, 300, 1000), (0.0, 0.5, 0.9)) if job not in done]
    jobs.sort(key=lambda job: (job[2], job[0]))
    with threadpool_limits(1), ProcessPoolExecutor(4) as pool, PARTIAL.open("a") as handle:
        for result in pool.map(run, jobs):
            done[(result["seed"], result["noise"], result["columns"], result["column_correlation"])] = result
            handle.write(json.dumps(result) + "\n")
            handle.flush()
            print(result["seed"], result["noise"], result["columns"], result["column_correlation"], f"{result['seconds']:.0f}s",
                  "removed", result["removed"], {name: arm["planted_recovered"] for name, arm in result["arms"].items()}, file=sys.stderr, flush=True)
    OUTPUT.write_text(json.dumps({"measured_on": "synthetic World 1 worlds of experiments/run_planted_growth_check.py, rebuilt 4 December 2026 at commit 6649152; nothing here is measured on v5",
                                  "r_stops": list(R_STOPS), "k_max": K_MAX, "design_seeds": [0, 1, 2], "test_seeds": [3, 4, 5],
                                  "runs": [done[key] for key in sorted(done)]}, indent=1) + "\n")
    print("worlds", len(done), file=sys.stderr)


if __name__ == "__main__":
    main()
