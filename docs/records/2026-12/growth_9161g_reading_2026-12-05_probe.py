"""Probe for the Fable reading of the ratio rule's arm (follow-up of decision 9.161 (g)), 5 December 2026.

Synthetic worlds only, built with the functions of experiments/run_planted_growth_check.py, imported unchanged. Nothing
here is measured on the project's graph, and nothing here is an arm of the check: every number this script writes is
"the probe's", not "the page's". It settles four points the page (docs/generated/planted_growth_check.md, measured at
70521085) leaves open:

1. n over R alone in every World 1 family. The page has n / R_0 only where a rule falls back. Rule `n_over_r_alone`:
   nothing is ever removed; the floor's column count is n / R_0 when R_0 is above 1.25, and n otherwise.
2. The reading of row 9.161 (g)'s words that the page lists as not run ("keeping the components whose removal lowered R
   before the rule falls back, with the floor at n over the residual's R"). Rule `composed`, this pass's wording of
   it, with one threshold T = 1.25 used twice: within T at R_0 nothing is done; otherwise the fewest components k are
   removed that bring R_k within a factor T of the lowest R_j any removal up to the largest reaches (j = 0..12); the
   floor's column count is then n if R_k is at most T, and (n - k) / R_k if it is not.
3. Copies that are not exact (the page: "copies that carry noise of their own are not run"). Class-correlated worlds,
   this pass's construction: World 1 with n distinct columns, in blocks of 4; in each block the first column is kept
   and each of the other three becomes rho times the first plus sqrt(1 - rho^2) times itself, so the columns of a
   block are correlated (rho with the first, rho^2 with each other) and none is a copy. For independent columns the
   number of independent columns a pair of unrelated nodes sees is then n / (1 + 1.5 rho^2 + 1.5 rho^4).
4. World 2, where the page's R_0 is 0.00 to 0.02 and no rule acts. Measured: the share of exactly-zero profile
   entries; R against a reference taken from the profiles themselves (each node's entries permuted across the columns,
   independently per node, the median over pairs of the squared cosine of the permuted profiles; mean of 3
   permutations) instead of independent Gaussian entries; the same two ratios on the scaled response x that the head
   reads, x = sign(h) log(1 + |h| / s), in place of the response h that the profiles are formed from; R_0 with every
   training column repeated 4 times; and the growth with the floor at n = 4 P on those repeated columns against the
   floor at P on the distinct ones (repeating every column leaves every cosine as it was, so the two growths differ
   only in the floor).

Growth is the centroid admission of 9.158 (8) with `local_peaks` seeds only. The rules `floor_alone`, `adopted_g`
(`remove_to_limit`, 1.25) and `joined` (`n_over_ratio`, test `limit`, 1.25) are grown again here so that the probe can
be checked against the page world by world (the check is printed).

Run from the checkout's root (1,684 s on 4 workers on 5 December 2026, on a machine other sessions were loading):

    PYTHONPATH=. python docs/records/2026-12/growth_9161g_reading_2026-12-05_probe.py

With `--fresh` the World 1, near-copy and class-correlated worlds are built for seeds 3 to 5 instead, which the page
does not hold and which no run had built when the `composed` rule above was worded (it was worded after reading the
page's R_k on seeds 0 to 2); no resamples, no World 2, no check against the page; output
growth_9161g_reading_2026-12-05_probe_fresh_seeds.json. `--report` prints the tables again from a saved JSON.
"""
from __future__ import annotations

import json
import math
import multiprocessing
import statistics
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from experiments.run_planted_growth_check import (
    LARGEST_REMOVAL, RESAMPLE_STREAM, GrowthWorld, PlantSettings, RatioRule, copied_columns_world, first_world,
    growth_measures, growth_seeds, grow_modules, ratio_rule_decision, ratio_sequence, resample_agreement,
    residual_profiles, second_world, similarity_floor, unit_rows, unrelated_ratio,
)
from experiments.run_planted_module_readout_test import WorldSettings

HERE = Path(__file__).parent
OUTPUT = HERE / "growth_9161g_reading_2026-12-05_probe.json"
PAGE = HERE.parents[1] / "generated" / "planted_growth_check.json"
THRESHOLD = 1.25
ADOPTED = RatioRule(THRESHOLD, "limit", "remove_to_limit")
JOINED = RatioRule(THRESHOLD, "limit", "n_over_ratio")
RULES = ("floor_alone", "adopted_g", "joined", "n_over_r_alone", "composed")
SEEDS, NOISES, CORRELATIONS = (0, 1, 2), (0.5, 1.0, 2.0), (0.0, 0.5, 0.9)
BLOCK = 4


def composed_decision(ratios: list[float], num_columns: int, threshold: float = THRESHOLD) -> dict:
    """The `composed` rule of the module docstring (point 2)."""
    if ratios[0] <= threshold:
        return {"removed": 0, "floor_columns": float(num_columns), "branch": "within_threshold"}
    lowest = min(ratios)
    removed = next(count for count, ratio in enumerate(ratios) if ratio <= threshold * lowest)
    if ratios[removed] <= threshold:
        return {"removed": removed, "floor_columns": float(num_columns), "branch": "removed"}
    return {"removed": removed, "floor_columns": (num_columns - removed) / ratios[removed],
            "branch": "n_over_ratio" if removed == 0 else "removed_then_n_over_ratio"}


def decisions_for(ratios: list[float], num_columns: int) -> dict:
    alone = ({"removed": 0, "floor_columns": num_columns / ratios[0], "branch": "n_over_ratio"} if ratios[0] > THRESHOLD
             else {"removed": 0, "floor_columns": float(num_columns), "branch": "within_threshold"})
    return {"floor_alone": {"removed": 0, "floor_columns": float(num_columns), "branch": "floor"},
            "adopted_g": ratio_rule_decision(ratios, num_columns, ADOPTED),
            "joined": ratio_rule_decision(ratios, num_columns, JOINED),
            "n_over_r_alone": alone,
            "composed": composed_decision(ratios, num_columns)}


def grow_rules(world: GrowthWorld, rules=RULES) -> tuple[dict, dict, list[float]]:
    """Each rule's decision and grown modules on a world; rules deciding alike share one growth."""
    num_columns = world.profiles.shape[1]
    num_candidates = int(world.candidates.sum())
    ratios, components = ratio_sequence(world.profiles, world.candidates, LARGEST_REMOVAL)
    decisions = {name: decision for name, decision in decisions_for(ratios, num_columns).items() if name in rules}
    grown, cache = {}, {}
    for name, decision in decisions.items():
        key = (decision["removed"], decision["floor_columns"])
        if key not in cache:
            profiles = residual_profiles(world.profiles, components, decision["removed"])
            seeds = growth_seeds("local_peaks", profiles, world.neighbours, world.candidates)
            cache[key] = grow_modules(profiles, world.neighbours, world.candidates, seeds,
                                      similarity_floor(num_candidates, decision["floor_columns"]))[0]
        grown[name] = cache[key]
    return decisions, grown, ratios


def short(measures: dict) -> dict:
    precision = [planted["precision"] for planted in measures["per_planted"] if planted["precision"] is not None]
    return {"planted_recovered": measures["planted_recovered"],
            "precision": statistics.fmean(precision) if precision else None,
            "recall": statistics.fmean(planted["recall"] for planted in measures["per_planted"]),
            "modules": measures["modules"], "modules_of_two_or_more": measures["modules_of_two_or_more"],
            "largest_module": measures["largest_module"], "spurious_of_two_or_more": measures["spurious_of_two_or_more"],
            "shared_node_in_both": statistics.fmean(float(flag) for flag in measures["shared_node_in_both"])}


def class_correlated_world(seed: int, noise: float, num_columns: int, correlation: float, rho: float,
                           world_settings: WorldSettings, settings: PlantSettings) -> GrowthWorld:
    """World 1 with columns correlated in blocks of BLOCK without being copies (module docstring, point 3)."""
    world = first_world(seed, noise, num_columns, correlation, world_settings, settings)
    profiles = world.profiles.copy()
    for start in range(0, num_columns, BLOCK):
        for column in range(start + 1, min(start + BLOCK, num_columns)):
            profiles[:, column] = rho * world.profiles[:, start] + math.sqrt(1.0 - rho * rho) * world.profiles[:, column]
    return GrowthWorld(world.neighbours, profiles, world.candidates, world.planted_members, world.planted_signs, world.shared)


def run_first(job: tuple) -> dict:
    family, seed, noise, num_columns, correlation, rho, with_resamples = job
    started = time.time()
    world_settings, settings = WorldSettings(num_nodes=600), PlantSettings()
    record = {"family": family, "seed": seed, "noise": noise, "columns": num_columns, "column_correlation": correlation}
    if family == "world1":
        world = first_world(seed, noise, num_columns, correlation, world_settings, settings)
    elif family == "near_copy":
        world, _ = copied_columns_world(seed, noise, num_columns, correlation, BLOCK, world_settings, settings)
    else:
        world = class_correlated_world(seed, noise, num_columns, correlation, rho, world_settings, settings)
        record["rho"] = rho
    decisions, grown, ratios = grow_rules(world)
    record["ratios"] = ratios
    record["rules"] = {name: {**decisions[name], **short(growth_measures(world, grown[name]))} for name in decisions}
    if with_resamples:  # the page's own resamples (the same stream), for the rules the page does not hold
        stream = [seed, RESAMPLE_STREAM, num_columns, int(round(1000 * noise)), int(round(1000 * correlation))]
        generator = np.random.default_rng(stream if family == "world1" else stream + [BLOCK])
        names = ("joined", "n_over_r_alone", "composed")
        resampled, resample_decisions = {name: [] for name in names}, []
        for _ in range(settings.resamples):
            columns = generator.integers(num_columns, size=num_columns)
            resampled_world = GrowthWorld(world.neighbours, world.profiles[:, columns], world.candidates,
                                          world.planted_members, world.planted_signs, world.shared)
            again, regrown, resample_ratios = grow_rules(resampled_world, names)
            resample_decisions.append({"ratio_0": resample_ratios[0],
                                       **{name: {key: again[name][key] for key in ("removed", "floor_columns", "branch")}
                                          for name in names}})
            for name in names:
                resampled[name].append([set(module.members) for module in regrown[name]])
        record["resamples"] = resample_decisions
        for name in names:
            record["rules"][name]["resample_agreement"] = resample_agreement(resampled[name], world.planted_members)
    record["seconds"] = time.time() - started
    return record


def permuted_reference(rows: np.ndarray, generator: np.random.Generator, repeats: int = 3) -> float:
    """The median over pairs of the squared cosine after each row's entries are permuted across the columns,
    independently per row: what unrelated profiles with these rows' own entries would give. Mean over the repeats."""
    medians = []
    for _ in range(repeats):
        unit = unit_rows(generator.permuted(rows, axis=1))
        medians.append(float(np.median((unit @ unit.T)[np.triu_indices(rows.shape[0], 1)] ** 2)))
    return statistics.fmean(medians)


def run_second(job: tuple) -> dict:
    seed, kappa, num_training = job
    started = time.time()
    whole = second_world(seed, kappa, num_training, 1000, WorldSettings(num_nodes=600), PlantSettings())
    world = whole.growth
    rows = world.profiles[world.candidates]
    unit = unit_rows(rows)
    observed = float(np.median((unit @ unit.T)[np.triu_indices(rows.shape[0], 1)] ** 2))
    generator = np.random.default_rng([seed, 905_161, num_training, int(round(1000 * kappa))])
    reference = permuted_reference(rows, generator)
    repeated = GrowthWorld(world.neighbours, np.tile(world.profiles, (1, BLOCK)), world.candidates, world.planted_members,
                           world.planted_signs, world.shared)
    repeated_rows = repeated.profiles[repeated.candidates]
    scaled_rows = whole.scaled_response[:num_training].T[world.candidates]
    scaled_unit = unit_rows(scaled_rows)
    scaled_observed = float(np.median((scaled_unit @ scaled_unit.T)[np.triu_indices(scaled_rows.shape[0], 1)] ** 2))
    repeated_reference = permuted_reference(repeated_rows, generator)
    record = {"family": "world2", "seed": seed, "kappa": kappa, "num_training": num_training,
              "candidates": int(world.candidates.sum()),
              "zero_share": float(np.mean(np.abs(rows) <= 1e-10)),
              "median_squared_cosine": observed,
              "ratio_0": unrelated_ratio(rows, num_training),
              "permuted_reference": reference, "ratio_permuted_reference": observed / reference,
              "scaled_response_ratio_0": unrelated_ratio(scaled_rows, num_training),
              "scaled_response_ratio_permuted_reference": scaled_observed / permuted_reference(scaled_rows, generator),
              "repeated_ratio_0": unrelated_ratio(repeated_rows, BLOCK * num_training),
              "repeated_ratio_permuted_reference": observed / repeated_reference}
    decisions, grown, ratios = grow_rules(world, ("floor_alone", "joined", "composed"))
    record["rules"] = {name: {**decisions[name], **short(growth_measures(world, grown[name]))} for name in decisions}
    repeated_decisions, repeated_grown, repeated_ratios = grow_rules(repeated, ("floor_alone", "joined", "composed"))
    record["repeated_rules"] = {name: {**repeated_decisions[name], **short(growth_measures(repeated, repeated_grown[name]))}
                                for name in repeated_decisions}
    record["seconds"] = time.time() - started
    return record


def run_job(job: tuple) -> dict:
    import torch
    torch.set_num_threads(1)
    return run_second(job[1:]) if job[0] == "world2" else run_first(job)


def mean(values):
    values = [value for value in values if value is not None]
    return statistics.fmean(values) if values else float("nan")


def table(title: str, runs: list[dict], rules=RULES) -> None:
    print(f"\n{title}; {len(runs)} worlds; recovered of 8, mean (sd over the worlds) | precision | recall | modules of two or "
          "more | largest | spurious of two or more | shared node in both | floor's columns as a share of n, mean | removed, mean"
          + (" | resample agreement modules / planted" if "resamples" in runs[0] else ""))
    for name in rules:
        arms = [run["rules"][name] for run in runs]
        recovered = [arm["planted_recovered"] for arm in arms]
        line = (f"  {name:<16} {mean(recovered):5.2f} ({statistics.stdev(recovered):4.2f}) | {mean([arm['precision'] for arm in arms]):4.2f} | "
                f"{mean([arm['recall'] for arm in arms]):4.2f} | {mean([arm['modules_of_two_or_more'] for arm in arms]):5.1f} | "
                f"{mean([arm['largest_module'] for arm in arms]):6.1f} | {mean([arm['spurious_of_two_or_more'] for arm in arms]):5.1f} | "
                f"{mean([arm['shared_node_in_both'] for arm in arms]):4.2f} | "
                f"{mean([arm['floor_columns'] / run['columns'] for arm, run in zip(arms, runs)]):5.3f} | {mean([arm['removed'] for arm in arms]):4.1f}")
        if "resample_agreement" in arms[0]:
            line += (f" | {mean([arm['resample_agreement']['modules'] for arm in arms]):4.2f} / "
                     f"{mean([arm['resample_agreement']['planted'] for arm in arms]):4.2f}")
        print(line)


def paired(runs: list[dict], first: str, second: str) -> str:
    differences = [run["rules"][first]["planted_recovered"] - run["rules"][second]["planted_recovered"] for run in runs]
    return (f"  {first} minus {second}: mean {mean(differences):+.2f}; more / same / fewer in "
            f"{sum(d > 0 for d in differences)} / {sum(d == 0 for d in differences)} / {sum(d < 0 for d in differences)} of {len(runs)}")


def report(records: list[dict], commit: str, seconds: float, fresh: bool = False) -> None:
    print(f"Probe of the 9.161 (g) follow-up reading, measured on 2026-12-05 at commit {commit} on synthetic worlds only; "
          f"{seconds:.0f} s. Every number below is the probe's, not the page's. Seeds `local_peaks`, centroid admission."
          + (" World seeds 3 to 5 (fresh: not on the page, built after the `composed` rule was worded)." if fresh else " World seeds 0 to 2."))
    first = [run for run in records if run["family"] == "world1"]
    copies = [run for run in records if run["family"] == "near_copy"]
    classes = [run for run in records if run["family"] == "class_correlated"]
    second = [run for run in records if run["family"] == "world2"]

    page = json.loads(PAGE.read_text())
    names = {"floor_alone": None, "adopted_g": "remove_to_limit, threshold 1.25", "joined": "n_over_ratio, test limit, threshold 1.25"}
    for label, runs, page_runs in (() if fresh else (("World 1", first, page["world1_runs"]), ("near-copy", copies, page["world1_copy_runs"]))):
        index = {(run["seed"], run["noise"], run["columns"], run["column_correlation"]): run for run in page_runs}
        mismatches = 0
        for run in runs:
            page_run = index[(run["seed"], run["noise"], run["columns"], run["column_correlation"])]
            for name, rule in names.items():
                if rule is None:
                    arm = next(arm for arm in page_run["arms"] if (arm["seed_arm"], arm["floor_arm"], arm["admission_arm"]) == ("local_peaks", "n", "centroid"))
                else:
                    arm = next(arm for arm in page_run["ratio_rule"]["arms"] if (arm["seed_arm"], arm["rule"]) == ("local_peaks", rule))
                mine = run["rules"][name]
                mismatches += (arm["planted_recovered"], arm["modules"], arm["largest_module"], arm["spurious_of_two_or_more"]) != (
                    mine["planted_recovered"], mine["modules"], mine["largest_module"], mine["spurious_of_two_or_more"])
        print(f"Check against the page ({label}): floor alone, adopted (g) and joined regrown here differ from the page's arms "
              f"(recovered, modules, largest, spurious of two or more) in {mismatches} of {3 * len(runs)} world-arms.")

    for label, runs in (("WORLD 1", first), ("NEAR-COPY WORLDS (exact copies, 4 of each distinct column)", copies)):
        print(f"\n==== {label} ====")
        for correlation in CORRELATIONS:
            cell = [run for run in runs if run["column_correlation"] == correlation]
            table(f"{label}, c = {correlation}", cell)
            branches = {}
            for run in cell:
                branch = run["rules"]["composed"]["branch"]
                branches[branch] = branches.get(branch, 0) + 1
            removed = sorted({run["rules"]["composed"]["removed"] for run in cell})
            print(f"  composed: branches {branches}; removed {removed}")
            for first_name, second_name in (("composed", "joined"), ("composed", "adopted_g"), ("composed", "floor_alone"),
                                            ("n_over_r_alone", "floor_alone"), ("n_over_r_alone", "joined")):
                print(paired(cell, first_name, second_name))
            if "resamples" in cell[0]:
                resample_branches = {}
                for run in cell:
                    for resample in run["resamples"]:
                        branch = resample["composed"]["branch"]
                        resample_branches[branch] = resample_branches.get(branch, 0) + 1
                removed = [resample["composed"]["removed"] for run in cell for resample in run["resamples"]]
                share = [resample["composed"]["floor_columns"] / run["columns"] for run in cell for resample in run["resamples"]]
                print(f"  composed on the resamples: branches {resample_branches}; removed {min(removed)} to {max(removed)} "
                      f"(mean {mean(removed):.2f}); floor's columns as a share of n {min(share):.2f} to {max(share):.2f} (mean {mean(share):.2f})")
        print(f"\n-- {label} by c and n: recovered of 8 / spurious of two or more, for " + "; ".join(RULES))
        for correlation in CORRELATIONS:
            for columns in sorted({run["columns"] for run in runs}):
                cell = [run for run in runs if run["column_correlation"] == correlation and run["columns"] == columns]
                print(f"  c {correlation} n {columns}: " + "; ".join(
                    f"{mean([run['rules'][name]['planted_recovered'] for run in cell]):.2f} / "
                    f"{mean([run['rules'][name]['spurious_of_two_or_more'] for run in cell]):.1f}" for name in RULES))
    if copies:
        print("\n-- near-copy, composed: the floor's columns against the distinct columns n / 4 (ratio), by c")
        for correlation in CORRELATIONS:
            share = [run["rules"]["composed"]["floor_columns"] / (run["columns"] / BLOCK) for run in copies if run["column_correlation"] == correlation]
            print(f"  c {correlation}: {min(share):.3f} to {max(share):.3f}, mean {mean(share):.3f}")

    print("\n==== CLASS-CORRELATED COLUMNS (blocks of 4, correlation rho with the block's first column; not copies) ====")
    for correlation in sorted({run["column_correlation"] for run in classes}):
        for rho in sorted({run["rho"] for run in classes}):
            cell = [run for run in classes if run["column_correlation"] == correlation and run["rho"] == rho]
            ratios = [run["ratios"][0] for run in cell]
            expected = 1.0 + 1.5 * rho ** 2 + 1.5 * rho ** 4
            table(f"class-correlated, c = {correlation}, rho = {rho}", cell)
            print(f"  R_0 {min(ratios):.2f} to {max(ratios):.2f} (mean {mean(ratios):.2f}); for independent columns the block "
                  f"structure alone gives 1 + 1.5 rho^2 + 1.5 rho^4 = {expected:.2f}")
            lowest = [min(run["ratios"]) for run in cell]
            print(f"  lowest R_k over k = 0..12: {min(lowest):.2f} to {max(lowest):.2f}")
            branches = {}
            for name in ("joined", "composed"):
                counts = {}
                for run in cell:
                    counts[run["rules"][name]["branch"]] = counts.get(run["rules"][name]["branch"], 0) + 1
                branches[name] = counts
            print(f"  branches: {branches}")
            for first_name, second_name in (("composed", "joined"), ("composed", "adopted_g"), ("composed", "floor_alone"), ("joined", "floor_alone")):
                print(paired(cell, first_name, second_name))

    if not second:
        return
    print("\n==== WORLD 2 (18 worlds) ====")
    print("  seed kappa P | zero share | median squared cosine | R_0 (Gaussian reference) | R (permuted reference) | "
          "on the scaled response x: R_0 | R (permuted reference) | 4 copies of each column: R_0 | R (permuted reference)")
    for run in sorted(second, key=lambda run: (run["kappa"], run["num_training"], run["seed"])):
        print(f"  {run['seed']} {run['kappa']} {run['num_training']} | {run['zero_share']:.3f} | {run['median_squared_cosine']:.2e} | "
              f"{run['ratio_0']:.5f} | {run['ratio_permuted_reference']:.3f} | {run['scaled_response_ratio_0']:.3f} | "
              f"{run['scaled_response_ratio_permuted_reference']:.3f} | {run['repeated_ratio_0']:.5f} | "
              f"{run['repeated_ratio_permuted_reference']:.3f}")
    for key in ("zero_share", "ratio_0", "ratio_permuted_reference", "scaled_response_ratio_0",
                "scaled_response_ratio_permuted_reference", "repeated_ratio_0", "repeated_ratio_permuted_reference"):
        values = [run[key] for run in second]
        print(f"  {key}: {min(values):.5f} to {max(values):.5f}, mean {mean(values):.5f}")
    for run in second:
        run["columns"] = run["num_training"]
    table("World 2, the distinct columns", second, ("floor_alone", "joined", "composed"))
    for run in second:
        run["distinct_rules"], run["rules"], run["columns"] = run["rules"], run["repeated_rules"], BLOCK * run["num_training"]
    table("World 2, every column repeated 4 times (n = 4 P)", second, ("floor_alone", "joined", "composed"))
    branches = {}
    for run in second:
        for name in ("joined", "composed"):
            branches.setdefault(name, {}).setdefault(run["rules"][name]["branch"], 0)
            branches[name][run["rules"][name]["branch"]] += 1
    print(f"  branches on the repeated columns: {branches}")
    differences = [run["rules"]["floor_alone"]["planted_recovered"] - run["distinct_rules"]["floor_alone"]["planted_recovered"] for run in second]
    print(f"  floor alone, repeated minus distinct, recovered: mean {mean(differences):+.2f}; more / same / fewer in "
          f"{sum(d > 0 for d in differences)} / {sum(d == 0 for d in differences)} / {sum(d < 0 for d in differences)} of {len(second)}")
    for measure in ("precision", "spurious_of_two_or_more", "modules_of_two_or_more"):
        differences = [run["rules"]["floor_alone"][measure] - run["distinct_rules"]["floor_alone"][measure] for run in second]
        print(f"  floor alone, repeated minus distinct, {measure}: mean {mean(differences):+.2f}; higher in "
              f"{sum(d > 0 for d in differences)}, lower in {sum(d < 0 for d in differences)} of {len(second)}")
    for run in second:
        run["repeated_rules"], run["rules"] = run["rules"], run.pop("distinct_rules")
        del run["columns"]


def main() -> None:
    fresh = "--fresh" in sys.argv
    output = OUTPUT.with_name(OUTPUT.stem + "_fresh_seeds.json") if fresh else OUTPUT
    seeds = (3, 4, 5) if fresh else SEEDS
    if "--report" in sys.argv:  # print the tables again from the saved JSON
        saved = json.loads(output.read_text())
        report(saved["records"], saved["commit"], saved["seconds"], fresh)
        return
    commit = subprocess.run(["git", "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    jobs = [] if fresh else [("world2", seed, kappa, num_training) for num_training in (1000, 300) for kappa in (1.0, 2.0, 4.0)
                             for seed in seeds]
    for num_columns in (1000, 300, 100, 30):
        for correlation in CORRELATIONS:
            for noise in NOISES:
                for seed in seeds:
                    jobs.append(("world1", seed, noise, num_columns, correlation, None, not fresh))
                    if num_columns >= 100:
                        jobs.append(("near_copy", seed, noise, num_columns, correlation, None, False))
                        if correlation < 0.9:
                            jobs += [("class_correlated", seed, noise, num_columns, correlation, rho, False) for rho in (0.5, 0.7, 0.9)]
    started = time.time()
    records = []
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        for count, record in enumerate(pool.imap_unordered(run_job, jobs), 1):
            records.append(record)
            if count % 50 == 0:
                print(f"{count} of {len(jobs)} jobs, {time.time() - started:.0f} s", file=sys.stderr, flush=True)
    seconds = time.time() - started
    output.write_text(json.dumps({"measured_on": "synthetic worlds only; the probe's numbers, not the page's",
                                  "date": "2026-12-05", "commit": commit, "seeds": list(seeds), "seconds": seconds,
                                  "records": records}, indent=1) + "\n")
    report(records, commit, seconds, fresh)


if __name__ == "__main__":
    main()
