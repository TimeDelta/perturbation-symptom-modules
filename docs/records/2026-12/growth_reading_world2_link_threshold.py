"""Reading of the planted growth check (decision 9.161): what the pruning keeps in World 2 with seeds every_node, floor
n, when a link is counted nonzero above 0.5 (the check's choice), 0.1 or 0.01, and when every module is charged its
8 links whatever their size. For each: modules kept, of them one-node, of them holding no planted member, the links
above 0.5 of the kept one-node modules, and planted modules recovered among the kept. The check's functions are used
unchanged (LINK_OPEN_THRESHOLD is set for the call and restored). Synthetic worlds only. Run from the root:
  PYTHONPATH=. python docs/records/2026-12/growth_reading_world2_link_threshold.py
Writes docs/records/2026-12/growth_reading_world2_link_threshold.txt.
"""
from __future__ import annotations

import itertools
import multiprocessing
from pathlib import Path

import numpy as np
import torch

import experiments.run_planted_growth_check as check
from experiments.run_planted_module_readout_test import WorldSettings

OUTPUT = Path(__file__).resolve().parent / "growth_reading_world2_link_threshold.txt"


def one(job):
    from threadpoolctl import threadpool_limits
    torch.set_num_threads(1)
    with threadpool_limits(1):
        seed, kappa, num_training = job
        settings = check.PlantSettings()
        world = check.second_world(seed, kappa, num_training, 1000, WorldSettings(), settings)
        growth = world.growth
        planted_sets = [set(int(node) for node in members) for members in growth.planted_members]
        all_planted = set().union(*planted_sets)
        floors = check.floors_for(growth)
        seeds = check.growth_seeds("every_node", growth.profiles, growth.neighbours, growth.candidates)
        modules, _ = check.grow_modules(growth.profiles, growth.neighbours, growth.candidates, seeds, floors["n"])
        members = [np.asarray(module.members, dtype=int) for module in modules]
        signs = [np.asarray(module.signs, dtype=int) for module in modules]
        sizes = np.asarray([len(module) for module in members])
        values = check.module_signed_mean(world.scaled_response, world.reached, members, signs)
        head, inputs, _ = check.scored_head(values, world, settings)
        activation, links, leak = check.head_quantities(head, inputs[:num_training])
        lines = []
        original = check.LINK_OPEN_THRESHOLD
        for threshold in (0.5, 0.1, 0.01, -1.0):  # -1: every link charged
            check.LINK_OPEN_THRESHOLD = threshold
            kept, _ = check.prune_by_description_length(activation, links, leak, world.labels[:num_training], sizes,
                                                        int(growth.candidates.sum()), num_training)
            kept_sets = [set(members[i].tolist()) for i in kept]
            single = [i for i in kept if sizes[i] == 1]
            recovered = sum(max((len(p & m) / len(p | m) for m in kept_sets), default=0.0) >= 0.5 for p in planted_sets)
            auroc = float("nan")
            if kept:
                _, _, aurocs = check.scored_head(values[:, kept], world, settings)
                auroc = float(np.mean([a for a in aurocs if a is not None]))
            lines.append(f"kappa {kappa:.0f} P {num_training:>4} seed {seed} threshold {threshold:>5} | grown {len(modules)} kept {len(kept)} | one-node {len(single)} | "
                         f"kept holding no planted member {sum(not (m & all_planted) for m in kept_sets)} | links above 0.5 among kept one-node modules "
                         f"{int((links[single] > 0.5).sum()) if single else 0} | recovered {recovered} | test AUROC of the kept {auroc:.3f}")
        check.LINK_OPEN_THRESHOLD = original
        return lines


if __name__ == "__main__":
    jobs = list(itertools.product([0, 1, 2], [1.0, 4.0], [300, 1000]))
    with multiprocessing.get_context("spawn").Pool(2) as pool:
        lines = sorted(line for result in pool.map(one, jobs) for line in result)
    OUTPUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
