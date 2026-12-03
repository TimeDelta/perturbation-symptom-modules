"""Reading of the planted growth check (decision 9.161): World 1 rebuilt from its seeds, to measure what the page's
JSON does not hold: the similarities the floor of 9.158 (10) has to separate, how often the flip of (8) changes the
sign of an earlier member and whether that changes a module, and whether two planted modules merge through the node
they share.

The worlds are built by experiments/run_planted_growth_check.py's own functions (first_world, floors_for,
local_peak_seeds, grow_module), unchanged; `grow_counting_flips` below is this reading's copy of grow_module with a
counter and an option to fix each sign at admission, and is asserted to grow the same modules as grow_module when the
option is off. Synthetic worlds only; nothing here is measured on the project's graph. Run from the repository root:
  PYTHONPATH=. python docs/records/2026-12/growth_reading_world1_probe.py
Writes docs/records/2026-12/growth_reading_world1_probe.json.
"""
from __future__ import annotations

import itertools
import json
import math
import multiprocessing
from pathlib import Path

import numpy as np

from experiments.run_planted_growth_check import (
    FLIP_PASS_LIMIT, PlantSettings, first_world, floors_for, grow_module, local_peak_seeds)
from experiments.run_planted_module_readout_test import WorldSettings

NOISE, COLUMNS, CORRELATIONS, SEEDS = [0.5, 1.0, 2.0], [30, 100, 300, 1000], [0.0, 0.5, 0.9], [0, 1, 2]
OUTPUT = Path("docs/records/2026-12/growth_reading_world1_probe.json")


def grow_counting_flips(seed, gram, norms, neighbours, candidates, floor_s2, fix_signs=False):
    """grow_module's rule on the Gram matrix, recomputed directly at every step (no running sums). Returns the members,
    the final signs, the number of admissions after which an earlier member changed sign, and the number of members whose
    final sign differs from the sign they were admitted with. With fix_signs the flip is applied to the joining node only
    (the reading the page names as not run)."""
    in_module = np.zeros(gram.shape[0], dtype=bool)
    frontier = np.zeros(gram.shape[0], dtype=bool)
    members, signs, admitted_signs = [seed], [1.0], [1.0]
    in_module[seed] = True
    adjacent = neighbours[seed]
    frontier[adjacent[candidates[adjacent]]] = True
    admissions_with_reflip = 0
    while True:
        member_index, sign_array = np.asarray(members), np.asarray(signs)
        dot = gram[:, member_index] @ sign_array
        norm2 = float(sign_array @ gram[np.ix_(member_index, member_index)] @ sign_array)
        frontier_nodes = np.flatnonzero(frontier)
        if frontier_nodes.size == 0 or norm2 <= 0:
            break
        denominator = norms[frontier_nodes] * math.sqrt(norm2)
        similarity = np.where(denominator > 0, np.abs(dot[frontier_nodes]) / np.where(denominator > 0, denominator, 1.0), 0.0)
        best = int(np.argmax(similarity))
        if similarity[best] ** 2 < floor_s2:
            break
        node = int(frontier_nodes[best])
        new_sign = 1.0 if dot[node] >= 0 else -1.0
        members.append(node)
        signs.append(new_sign)
        admitted_signs.append(new_sign)
        in_module[node] = True
        frontier[node] = False
        adjacent = neighbours[node]
        frontier[adjacent[candidates[adjacent] & ~in_module[adjacent]]] = True
        if not fix_signs:
            member_index, sign_array = np.asarray(members), np.asarray(signs)
            before = sign_array.copy()
            for _ in range(FLIP_PASS_LIMIT):
                dot_members = gram[np.ix_(member_index, member_index)] @ sign_array
                wanted = np.where(dot_members >= 0, 1.0, -1.0)
                if np.array_equal(wanted, sign_array):
                    break
                sign_array = wanted
            if not np.array_equal(before, sign_array):
                admissions_with_reflip += 1
            signs = list(sign_array)
    changed = int(sum(first != last for first, last in zip(admitted_signs, signs)))
    return tuple(members), tuple(int(sign) for sign in signs), admissions_with_reflip, changed


def jaccard(first, second):
    return len(first & second) / len(first | second)


def probe(job):
    seed, noise, columns, correlation = job
    world = first_world(seed, noise, columns, correlation, WorldSettings(), PlantSettings())
    floors = floors_for(world)
    profiles = world.profiles
    norms = np.linalg.norm(profiles, axis=1)
    planted_sets = [set(int(node) for node in members) for members in world.planted_members]
    all_planted = set().union(*planted_sets)
    # the similarities the floor separates, at the true centroid (planted signs)
    member_similarity, adjacent_background, any_background, separable = [], [], [], []
    background = np.asarray([node for node in range(len(norms)) if node not in all_planted])
    for members, signs in zip(world.planted_members, world.planted_signs):
        signed = signs[:, None] * profiles[members]
        total = signed.sum(axis=0)
        own = []
        for position, node in enumerate(members):
            if sum(node in planted for planted in planted_sets) > 1:
                continue  # the shared node carries two drivers; left out of the members' distribution
            rest = total - signed[position]
            own.append(abs(profiles[node] @ rest) / (norms[node] * np.linalg.norm(rest)))
        adjacent = sorted({int(other) for node in members for other in world.neighbours[node]} - all_planted)
        cosine = np.abs(profiles @ total) / (norms * np.linalg.norm(total))
        member_similarity += own
        adjacent_background += list(cosine[adjacent])
        any_background += list(cosine[background])
        separable.append(bool(min(own) > cosine[adjacent].max()))
    pair = np.abs(profiles[background[:200]] @ profiles[background[:200]].T) / np.outer(norms[background[:200]], norms[background[:200]])
    background_pairs = pair[np.triu_indices(200, 1)]
    result = {"seed": seed, "noise": noise, "columns": columns, "column_correlation": correlation,
              "floor_n": math.sqrt(floors["n"]), "floor_effective_n": math.sqrt(floors["effective_n"]),
              "member_similarity": [float(v) for v in member_similarity],
              "adjacent_background": [float(v) for v in adjacent_background],
              "background_max": float(np.max(any_background)), "background_q99": float(np.quantile(any_background, 0.99)),
              "background_pair_rms": float(np.sqrt((background_pairs ** 2).mean())),
              "background_pair_q95": float(np.quantile(background_pairs, 0.95)),
              "modules_separable": int(sum(separable))}
    gram = profiles @ profiles.T
    gram_norms = np.sqrt(np.clip(np.diag(gram), 0.0, None))
    seeds = local_peak_seeds(profiles, world.neighbours, world.candidates)
    for floor_arm in ("n", "effective_n"):
        grown, fixed = [], []
        admissions = with_reflip = members_changed = modules_with_reflip = differing = 0
        check = correlation == 0.0 or columns <= 100  # the equality check with grow_module, skipped on the slowest worlds
        for node in seeds:
            members, signs, reflips, changed = grow_counting_flips(int(node), gram, gram_norms, world.neighbours, world.candidates, floors[floor_arm])
            if check:
                reference = grow_module(int(node), gram, gram_norms, world.neighbours, world.candidates, floors[floor_arm])
                assert reference.members == members and reference.signs == signs, (job, node)
            fixed_members, _, _, _ = grow_counting_flips(int(node), gram, gram_norms, world.neighbours, world.candidates, floors[floor_arm], fix_signs=True)
            grown.append(set(members))
            fixed.append(set(fixed_members))
            admissions += len(members) - 1
            with_reflip += reflips
            members_changed += changed
            modules_with_reflip += reflips > 0
            differing += set(members) != set(fixed_members)
        recovered = sum(max(jaccard(planted, module) for module in grown) >= 0.5 for planted in planted_sets)
        recovered_fixed = sum(max(jaccard(planted, module) for module in fixed) >= 0.5 for planted in planted_sets)
        merged = 0
        for first, second, _ in world.shared:
            for own, other in ((first, second), (second, first)):
                best = max(grown, key=lambda module: jaccard(planted_sets[own], module))
                merged += len(best & planted_sets[other]) >= 5
        shared_reaches = []
        for first, second, node in world.shared:  # is the shared node held by a module matched to each side?
            for own in (first, second):
                best = max(grown, key=lambda module: jaccard(planted_sets[own], module))
                shared_reaches.append(bool(node in best and jaccard(planted_sets[own], best) >= 0.5))
        result[floor_arm] = {"seeds": int(len(seeds)), "admissions": admissions, "admissions_with_reflip": with_reflip,
                             "members_whose_sign_changed": members_changed, "modules_with_reflip": int(modules_with_reflip),
                             "modules_differing_with_fixed_signs": int(differing), "recovered": int(recovered),
                             "recovered_with_fixed_signs": int(recovered_fixed), "merged_through_shared": int(merged),
                             "shared_in_recovered_match": shared_reaches, "largest": max(len(module) for module in grown),
                             "largest_with_fixed_signs": max(len(module) for module in fixed)}
    return result


def main():
    jobs = list(itertools.product(SEEDS, NOISE, sorted(COLUMNS, reverse=True), CORRELATIONS))
    results = []
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        for result in pool.imap_unordered(probe, jobs):
            results.append(result)
            OUTPUT.write_text(json.dumps(sorted(results, key=lambda r: (r["noise"], r["columns"], r["column_correlation"], r["seed"])), indent=1) + "\n")
            print(result["noise"], result["columns"], result["column_correlation"], result["seed"], flush=True)


if __name__ == "__main__":
    main()
