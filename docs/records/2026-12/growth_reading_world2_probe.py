"""Reading of the planted growth check (decision 9.161): World 2 rebuilt from its seeds, for what the page's JSON does
not hold.

  A. The chance level of the match measures: random connected groups with the sizes of the grown modules, scored by
     the same best-match Jaccard index and the same count of planted modules recovered.
  B. The session's choices in the growth: the profile taken from the scaled response x instead of the raw h; the
     centroid as the mean of unit-length profiles; signs fixed at admission; and how often an earlier member is
     re-flipped.
  C. The label form: the planted value's quantiles, and the labels build_world's activation
     sigmoid(4 (z - q75) / sd) would have given against the form the check uses.
  D. The head: the true modules read among random groups (does the count of modules alone lower the AUROC), 1000
     epochs against 300, and the pruning applied to a pool of random groups of the grown modules' sizes (the control
     the page's random groups are not: those are drawn after the pruning and are not themselves selected by the
     labels); the pruning's kept count when a link is counted nonzero above 0.5, 0.1 or 0.01.
  E. Whether the reach rule excluded any node, in the world and in bootstrap resamples.

Everything is built by experiments/run_planted_growth_check.py's own functions, unchanged. Arm: seeds local_peaks,
floor n, unless said. Synthetic worlds only; nothing here is measured on the project's graph. Run from the root:
  PYTHONPATH=. python docs/records/2026-12/growth_reading_world2_probe.py
Writes docs/records/2026-12/growth_reading_world2_probe.json.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import multiprocessing
from pathlib import Path

import numpy as np
import torch
from scipy.special import expit

import experiments.run_planted_growth_check as check
from experiments.run_planted_module_readout_test import WorldSettings

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "growth_reading_world2_probe.json"
KAPPAS, TRAINING, SEEDS = [1.0, 2.0, 4.0], [300, 1000], [0, 1, 2]
CHANCE_DRAWS = 20
PROBE_STREAM = 91_000  # this reading's own random stream


def world1_probe():
    spec = importlib.util.spec_from_file_location("growth_reading_world1_probe", HERE / "growth_reading_world1_probe.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def jaccard(first, second):
    return len(first & second) / len(first | second)


def match(planted_sets, modules):
    best = [max(jaccard(planted, module) for module in modules) for planted in planted_sets]
    return float(np.mean(best)), int(sum(value >= 0.5 for value in best))


def mean_auroc(values):
    values = [value for value in values if value is not None]
    return float(np.mean(values))


def losses(head, inputs, world):
    with torch.no_grad():
        probability = head(torch.from_numpy(inputs).float()).clamp(1e-6, 1 - 1e-6)
        labels = torch.from_numpy(world.labels).float()
        loss = torch.nn.functional.binary_cross_entropy(probability, labels, reduction="none").mean(dim=1)
    return float(loss[:world.num_training].mean()), float(loss[world.num_training:].mean())


def probe(job):
    from threadpoolctl import threadpool_limits
    torch.set_num_threads(1)
    with threadpool_limits(1):
        return probe_one(job)


def probe_one(job):
    seed, kappa, num_training = job
    settings, world_settings = check.PlantSettings(), WorldSettings()
    world = check.second_world(seed, kappa, num_training, max(TRAINING), world_settings, settings)
    growth = world.growth
    planted_sets = [set(int(node) for node in members) for members in growth.planted_members]
    generator = np.random.default_rng([seed, PROBE_STREAM, num_training, int(1000 * kappa)])
    floors = check.floors_for(growth)
    result = {"seed": seed, "kappa": kappa, "num_training": num_training}

    # A and B: growth, its chance level, and the session's choices
    grown = {}
    for seed_arm in check.SEED_ARMS:
        seeds = check.growth_seeds(seed_arm, growth.profiles, growth.neighbours, growth.candidates)
        modules, _ = check.grow_modules(growth.profiles, growth.neighbours, growth.candidates, seeds, floors["n"])
        grown[seed_arm] = modules
        sets = [set(module.members) for module in modules]
        chance = []
        for _ in range(CHANCE_DRAWS):
            groups = check.random_connected_groups([len(module) for module in sets], growth.neighbours, growth.candidates, generator)
            chance.append(match(planted_sets, [set(int(node) for node in group) for group in groups]))
        result[f"match_{seed_arm}"] = {"grown": match(planted_sets, sets), "modules": len(sets),
                                       "chance_jaccard_mean": float(np.mean([c[0] for c in chance])),
                                       "chance_jaccard_max": float(np.max([c[0] for c in chance])),
                                       "chance_recovered_mean": float(np.mean([c[1] for c in chance])),
                                       "chance_recovered_max": int(np.max([c[1] for c in chance]))}
    scaled_profiles = world.scaled_response[:num_training].T
    unit_profiles = growth.profiles / np.maximum(np.linalg.norm(growth.profiles, axis=1, keepdims=True), 1e-300)
    probe1 = world1_probe()
    variants = {}
    for name, profiles in (("raw_h", growth.profiles), ("scaled_x", scaled_profiles), ("unit_length_h", unit_profiles)):
        for seed_arm in check.SEED_ARMS:
            # the seeds are the raw profile's in every variant, so that only the similarity changes
            seeds = check.growth_seeds(seed_arm, growth.profiles, growth.neighbours, growth.candidates)
            modules, _ = check.grow_modules(profiles, growth.neighbours, growth.candidates, seeds, floors["n"])
            sets = [set(module.members) for module in modules]
            variants[f"{name}_{seed_arm}"] = {"match": match(planted_sets, sets), "modules": len(sets),
                                              "mean_size": float(np.mean([len(module) for module in sets]))}
    gram = growth.profiles @ growth.profiles.T
    norms = np.sqrt(np.clip(np.diag(gram), 0.0, None))
    seeds = check.growth_seeds("local_peaks", growth.profiles, growth.neighbours, growth.candidates)
    fixed, admissions, with_reflip, changed, differing = [], 0, 0, 0, 0
    for node in seeds:
        members, _, reflips, sign_changed = probe1.grow_counting_flips(int(node), gram, norms, growth.neighbours, growth.candidates, floors["n"])
        fixed_members, _, _, _ = probe1.grow_counting_flips(int(node), gram, norms, growth.neighbours, growth.candidates, floors["n"], fix_signs=True)
        fixed.append(set(fixed_members))
        admissions += len(members) - 1
        with_reflip += reflips
        changed += sign_changed
        differing += set(members) != set(fixed_members)
    variants["fixed_signs_local_peaks"] = {"match": match(planted_sets, fixed), "modules": len({frozenset(module) for module in fixed})}
    result["variants"] = variants
    result["reflips"] = {"seeds": int(len(seeds)), "admissions": admissions, "admissions_with_reflip": with_reflip,
                         "members_whose_sign_changed": changed, "modules_differing_with_fixed_signs": differing}

    # C: the label form
    total_world = check.second_world(seed, kappa, max(TRAINING), max(TRAINING), world_settings, settings)
    value = check.module_signed_mean(total_world.scaled_response, total_world.reached, growth.planted_members, total_world.growth.planted_signs)
    module_reached = np.stack([total_world.reached[:, module].any(axis=1) for module in growth.planted_members], axis=1)
    old_activation = np.zeros_like(value)
    for k in range(value.shape[1]):
        reached_values = value[module_reached[:, k], k]
        threshold, spread = np.quantile(reached_values, 0.75), max(reached_values.std(), 1e-6)
        old_activation[:, k] = expit(4.0 * (value[:, k] - threshold) / spread) * module_reached[:, k]
    old_probability = 1 - 0.95 * (1 - 0.9 * old_activation)
    old_at_zero = [float(expit(4.0 * (0 - np.quantile(value[module_reached[:, k], k], 0.75)) / max(value[module_reached[:, k], k].std(), 1e-6)))
                   for k in range(value.shape[1])]
    spread_all = value.std(axis=0)
    result["labels"] = {
        "value_quantiles": {str(q): float(np.mean(np.quantile(value, q, axis=0))) for q in (0.05, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99)},
        "share_of_rows_within_a_tenth_sd_of_zero": float(np.mean(np.abs(value) < 0.1 * spread_all)),
        "share_of_rows_unreached": float(1 - module_reached.mean()),
        "prevalence": float(total_world.labels.mean()),
        "share_of_rows_activation_above_half": float((total_world.planted_probability > 1 - 0.95 * (1 - 0.45)).mean()),
        "old_form_activation_at_zero_value": float(np.mean(old_at_zero)),
        "old_form_prevalence": float(old_probability.mean()),
        "old_form_share_activation_above_half_at_small_value": float(np.mean((old_activation > 0.25) & (np.abs(value) < 0.1 * spread_all))),
        "correlation_of_probability_old_and_new": float(np.mean([np.corrcoef(old_probability[:, k], total_world.planted_probability[:, k])[0, 1]
                                                               for k in range(value.shape[1])])),
        "planted_auroc": mean_auroc(check.symptom_aurocs(world.planted_probability[num_training:], world.labels[num_training:])),
    }

    # D: the head
    modules = grown["local_peaks"]
    members = [np.asarray(module.members, dtype=int) for module in modules]
    signs = [np.asarray(module.signs, dtype=int) for module in modules]
    sizes = [len(module) for module in members]
    num_candidates = int(growth.candidates.sum())
    training_labels = world.labels[:num_training]
    values = check.module_signed_mean(world.scaled_response, world.reached, members, signs)
    head, inputs, aurocs = check.scored_head(values, world, settings)
    heads = {"grown": {"auroc": mean_auroc(aurocs), "loss_train_test": losses(head, inputs, world), "modules": len(members)}}
    activation, links, leak = check.head_quantities(head, inputs[:num_training])
    kept, _ = check.prune_by_description_length(activation, links, leak, training_labels, np.asarray(sizes), num_candidates, num_training)
    _, _, pruned_aurocs = check.scored_head(values[:, kept], world, settings)
    heads["grown_pruned"] = {"auroc": mean_auroc(pruned_aurocs), "kept": len(kept), "match": match(planted_sets, [set(members[i].tolist()) for i in kept]),
                             "open_links_per_module": float((links > 0.5).sum(axis=1).mean()),
                             "modules_with_no_open_link": int(((links > 0.5).sum(axis=1) == 0).sum()),
                             "largest_link": float(links.max())}
    original_threshold = check.LINK_OPEN_THRESHOLD
    for threshold in (0.1, 0.01):
        check.LINK_OPEN_THRESHOLD = threshold
        kept_at, _ = check.prune_by_description_length(activation, links, leak, training_labels, np.asarray(sizes), num_candidates, num_training)
        heads["grown_pruned"][f"kept_at_link_threshold_{threshold}"] = len(kept_at)
        heads["grown_pruned"][f"same_kept_set_at_{threshold}"] = bool(set(kept_at) == set(kept))
    check.LINK_OPEN_THRESHOLD = original_threshold
    longer = check.fit_head(inputs[:num_training], training_labels, 1000, settings.head_learning_rate)
    with torch.no_grad():
        probability = longer(torch.from_numpy(inputs[num_training:]).float()).double().numpy()
    heads["grown_1000_epochs"] = {"auroc": mean_auroc(check.symptom_aurocs(probability, world.labels[num_training:])),
                                  "loss_train_test": losses(longer, inputs, world)}
    # a pool of random groups of the grown modules' sizes: read whole, then pruned by the same rule
    groups = check.random_connected_groups(sizes, growth.neighbours, growth.candidates, generator)
    group_signs = [check.flip_signs_from_largest(growth.profiles, group) for group in groups]
    group_values = check.module_signed_mean(world.scaled_response, world.reached, groups, group_signs)
    group_head, group_inputs, group_aurocs = check.scored_head(group_values, world, settings)
    heads["random_pool"] = {"auroc": mean_auroc(group_aurocs), "loss_train_test": losses(group_head, group_inputs, world)}
    activation, links, leak = check.head_quantities(group_head, group_inputs[:num_training])
    group_kept, _ = check.prune_by_description_length(activation, links, leak, training_labels, np.asarray(sizes), num_candidates, num_training)
    if group_kept:
        _, _, group_pruned_aurocs = check.scored_head(group_values[:, group_kept], world, settings)
        heads["random_pool_pruned"] = {"auroc": mean_auroc(group_pruned_aurocs), "kept": len(group_kept),
                                       "match": match(planted_sets, [set(groups[i].tolist()) for i in group_kept]),
                                       "kept_holding_a_planted_member": int(sum(bool(set(groups[i].tolist()) & set().union(*planted_sets)) for i in group_kept))}
    else:
        heads["random_pool_pruned"] = {"auroc": None, "kept": 0}
    # the true modules read among the random pool: does the count of modules alone lower the AUROC?
    true_values = check.module_signed_mean(world.scaled_response, world.reached, growth.planted_members, growth.planted_signs)
    true_head, true_inputs, true_aurocs = check.scored_head(true_values, world, settings)
    heads["true"] = {"auroc": mean_auroc(true_aurocs), "loss_train_test": losses(true_head, true_inputs, world)}
    both = np.concatenate([true_values, group_values], axis=1)
    both_head, both_inputs, both_aurocs = check.scored_head(both, world, settings)
    heads["true_among_random_pool"] = {"auroc": mean_auroc(both_aurocs), "loss_train_test": losses(both_head, both_inputs, world)}
    planted_loss = -(world.labels * np.log(world.planted_probability) + (1 - world.labels) * np.log1p(-world.planted_probability)).mean(axis=1)
    heads["planted_loss_train_test"] = (float(planted_loss[:num_training].mean()), float(planted_loss[num_training:].mean()))
    result["heads"] = heads

    # E: the reach rule
    reach = check.reach_counts(world.adjacency, world.training_sources.ravel(), world.hops)
    excluded = [int((reach < check.MINIMUM_REACH).sum())]
    for _ in range(20):
        rows = generator.integers(num_training, size=num_training)
        excluded.append(int((check.reach_counts(world.adjacency, world.training_sources[rows].ravel(), world.hops) < check.MINIMUM_REACH).sum()))
    result["reach"] = {"smallest_reach": int(reach.min()), "excluded_world_and_20_resamples_max": int(max(excluded))}
    return result


def main():
    jobs = list(itertools.product(SEEDS, KAPPAS, TRAINING))
    results = []
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        for result in pool.imap_unordered(probe, jobs):
            results.append(result)
            OUTPUT.write_text(json.dumps(sorted(results, key=lambda r: (r["kappa"], r["num_training"], r["seed"])), indent=1) + "\n")
            print(result["kappa"], result["num_training"], result["seed"], flush=True)


if __name__ == "__main__":
    main()
