"""World 1 probe for the reading of 4 December 2026 (docs/records/2026-12/growth_reading_2026-12-04.md).

Synthetic worlds only: the 108 World 1 worlds of experiments/run_planted_growth_check.py (600 nodes, seeds 0 to 2,
noise 0.5/1/2, n 30/100/300/1000, column correlation 0/0.5/0.9), rebuilt from their seeds. The check's functions are
imported unchanged; nothing in the check or its page is written. Every arm here is `local_peaks` seeds with the n
floor of 9.158 (10), the centroid admission of (8), and no resamples. What changes between arms is only which
directions are projected out of the profiles before the cosine:

  centroid          nothing (the ruled rule; asserted equal to the page's count)
  raw_L{k}          the top k principal components of the mean-centred candidate profiles (k = 5 is the page's
                    `shared_factor` arm, asserted equal to the page's count; k = 1, 2, 3, 8, 13 are the sweep)
  oracle            the world's true 5 shared column factors (the rows of its mixing matrix); at c = 0 nothing
  unit_L5           the top 5 principal components of the candidate profiles after each is scaled to unit length
                    (so a node counts once whatever the size of its response, as it does in the cosine)
  adaptive_*        components of the unit-length profiles that pass two tests: the eigenvalue exceeds the largest
                    eigenvalue of the same profiles with each node's entries permuted independently (the largest of 3
                    permutations; this keeps every node's values and destroys any column shared between nodes), and
                    the component's loading is spread over many nodes: the participation of the left singular vector,
                    1 / sum u^4, is at least N / 10 (a direction loading evenly on m nodes has participation m; a
                    Gaussian loading on all N has N / 3). adaptive_n20 and adaptive_n5 use N / 20 and N / 5;
                    adaptive_eig applies the eigenvalue test alone.

Diagnostics per world: the top 13 eigenvalues of the raw and unit-length candidate profiles with each component's
node participation, the share of the true shared subspace captured by the top-5 raw and unit-length components, and
the permutation threshold.

Run from the checkout's root (about 4 workers):
    PYTHONPATH=. python docs/records/2026-12/growth_reading_2026-12-04_world1_probe.py
Writes docs/records/2026-12/growth_reading_2026-12-04_world1_probe.json, one world appended at a time to
growth_reading_2026-12-04_world1_probe.partial.jsonl so that a stopped run keeps what it finished.
"""
import itertools
import json
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from experiments.run_planted_growth_check import (PROFILE_STREAM, GrowthWorld, PlantSettings, first_world,
                                                  first_world_graph, grow_modules, growth_measures, growth_seeds,
                                                  planted_mean, similarity_floor)
from experiments.run_planted_module_readout_test import WorldSettings

HERE = Path(__file__).parent
PARTIAL = HERE / "growth_reading_2026-12-04_world1_probe.partial.jsonl"
OUTPUT = HERE / "growth_reading_2026-12-04_world1_probe.json"
RAW_COUNTS = (1, 2, 3, 5, 8, 13)
TOP = 13
PERMUTATIONS = 3


def true_mixing(seed, noise, num_columns, correlation, settings, num_nodes):
    """The world's mixing matrix [5, n] (None at c = 0), by repeating first_world's draws in order."""
    if correlation <= 0:
        return None
    generator = np.random.default_rng([seed, PROFILE_STREAM, num_columns, int(round(1000 * noise)), int(round(1000 * correlation))])
    total = num_columns + settings.latent_column_factors
    generator.standard_normal((settings.num_modules, total))
    generator.standard_normal((num_nodes, total))
    for _ in range(settings.num_modules):
        while True:
            signs = generator.choice([-1, 1], size=settings.members_per_module)
            if (signs == 1).any() and (signs == -1).any():
                break
        generator.uniform(settings.smallest_amplitude, settings.largest_amplitude, size=settings.members_per_module)
    mixing = generator.standard_normal((settings.latent_column_factors, num_columns))
    return mixing / np.linalg.norm(mixing, axis=0, keepdims=True)


def spectrum(rows):
    """Left vectors, singular values squared and right vectors of the mean-centred rows."""
    centred = rows - rows.mean(axis=0)
    left, singular, right = np.linalg.svd(centred, full_matrices=False)
    return left, singular ** 2, right


def participation(left):
    return 1.0 / (left ** 4).sum(axis=0)


def unit_rows(rows):
    norms = np.linalg.norm(rows, axis=1, keepdims=True)
    return rows / np.where(norms > 0, norms, 1.0)


def permutation_threshold(rows, generator):
    largest = 0.0
    for _ in range(PERMUTATIONS):
        permuted = generator.permuted(rows, axis=1)
        centred = permuted - permuted.mean(axis=0)
        largest = max(largest, float(np.linalg.svd(centred, compute_uv=False)[0] ** 2))
    return largest


def run(job):
    seed, noise, num_columns, correlation = job
    started = time.time()
    world_settings, settings = WorldSettings(num_nodes=600), PlantSettings()
    world = first_world(seed, noise, num_columns, correlation, world_settings, settings)
    num_nodes = world.profiles.shape[0]
    assert world.candidates.all()
    floor = similarity_floor(num_nodes, num_columns)
    mixing = true_mixing(seed, noise, num_columns, correlation, settings, num_nodes)

    raw_left, raw_values, raw_right = spectrum(world.profiles)
    unit = unit_rows(world.profiles)
    unit_left, unit_values, unit_right = spectrum(unit)
    threshold = permutation_threshold(unit, np.random.default_rng([seed, 99_000, num_columns, int(round(1000 * noise)), int(round(1000 * correlation))]))
    unit_participation = participation(unit_left)
    raw_participation = participation(raw_left)
    above = unit_values > threshold

    def captured(basis):  # share of the true shared subspace inside the span of `basis` (1 = all of it)
        if mixing is None or basis.shape[0] == 0:
            return None
        true_basis = np.linalg.qr(mixing.T)[0].T
        return float(((true_basis @ basis.T) ** 2).sum() / true_basis.shape[0])

    bases = {"centroid": raw_right[:0]}
    for count in RAW_COUNTS:
        bases[f"raw_L{count}"] = raw_right[:min(count, raw_right.shape[0])]
    bases["oracle"] = raw_right[:0] if mixing is None else np.linalg.qr(mixing.T)[0].T
    bases["unit_L5"] = unit_right[:5]
    for name, fraction in (("adaptive_n10", 10), ("adaptive_n20", 20), ("adaptive_n5", 5)):
        bases[name] = unit_right[above & (unit_participation >= num_nodes / fraction)]
    bases["adaptive_eig"] = unit_right[above]

    # the driver direction of each planted module in column space, to see what a removed component is made of
    arms = {}
    for name, basis in bases.items():
        profiles = world.profiles - (world.profiles @ basis.T) @ basis if basis.shape[0] else world.profiles
        seeds = growth_seeds("local_peaks", profiles, world.neighbours, world.candidates)
        modules, _ = grow_modules(profiles, world.neighbours, world.candidates, seeds, floor, "centroid")
        measures = growth_measures(world, modules)
        arms[name] = {"removed": int(basis.shape[0]), "captured": captured(basis),
                      "planted_recovered": measures["planted_recovered"], "precision": planted_mean(measures, "precision"),
                      "recall": planted_mean(measures, "recall"), "largest_module": measures["largest_module"],
                      "modules_of_two_or_more": measures["modules_of_two_or_more"],
                      "spurious_of_two_or_more": measures["spurious_of_two_or_more"],
                      "shared_node_in_both": measures["shared_node_in_both"]}
    result = {"seed": seed, "noise": noise, "columns": num_columns, "column_correlation": correlation, "floor_s2": floor,
              "raw_eigenvalues": raw_values[:TOP].tolist(), "raw_participation": raw_participation[:TOP].tolist(),
              "unit_eigenvalues": unit_values[:TOP].tolist(), "unit_participation": unit_participation[:TOP].tolist(),
              "permutation_threshold": threshold, "unit_above_threshold": int(above.sum()),
              "arms": arms, "seconds": time.time() - started}
    return result


def main():
    from threadpoolctl import threadpool_limits

    page = json.loads(Path("docs/generated/planted_growth_check.json").read_text())
    page_counts = {}
    for entry in page["world1_runs"]:
        for arm in entry["arms"]:
            if arm["seed_arm"] == "local_peaks" and arm["floor_arm"] == "n":
                page_counts[(entry["seed"], entry["noise"], entry["columns"], entry["column_correlation"], arm["admission_arm"])] = arm["planted_recovered"]
    done = {}
    if PARTIAL.exists():
        for line in PARTIAL.read_text().splitlines():
            entry = json.loads(line)
            done[(entry["seed"], entry["noise"], entry["columns"], entry["column_correlation"])] = entry
    jobs = [job for job in itertools.product((0, 1, 2), (0.5, 1.0, 2.0), (30, 100, 300, 1000), (0.0, 0.5, 0.9)) if job not in done]
    jobs.sort(key=lambda job: job[2])
    with threadpool_limits(1), ProcessPoolExecutor(4) as pool, PARTIAL.open("a") as handle:
        for result in pool.map(run, jobs):
            key = (result["seed"], result["noise"], result["columns"], result["column_correlation"])
            done[key] = result
            handle.write(json.dumps(result) + "\n")
            handle.flush()
            print(key, f"{result['seconds']:.0f}s", {name: arm["planted_recovered"] for name, arm in result["arms"].items()}, file=sys.stderr, flush=True)
    mismatches = []
    for key, result in done.items():
        for probe_arm, page_arm in (("centroid", "centroid"), ("raw_L5", "shared_factor")):
            if result["arms"][probe_arm]["planted_recovered"] != page_counts[key + (page_arm,)]:
                mismatches.append((key, probe_arm, result["arms"][probe_arm]["planted_recovered"], page_counts[key + (page_arm,)]))
    OUTPUT.write_text(json.dumps({"measured_on": "synthetic World 1 worlds of experiments/run_planted_growth_check.py, rebuilt 4 December 2026 at commit 6649152; nothing here is measured on v5",
                                  "page_mismatches": mismatches, "runs": [done[key] for key in sorted(done)]}, indent=1) + "\n")
    print("worlds", len(done), "mismatches with the page", mismatches, file=sys.stderr)


if __name__ == "__main__":
    main()
