"""Reading of the planted growth check (decision 9.161): in World 2 the planted signs are the flip of 9.158 (8) applied
to the true members' training profiles, so they depend on the training size. This compares, for each seed and kappa,
the planted signs and the labels of the worlds at 300 and at 1000 training perturbations (the check's own
second_world, unchanged), and the members' |cosine| with their module's flipped centroid. Synthetic worlds only.
  PYTHONPATH=. python docs/records/2026-12/growth_reading_world2_planted_signs.py
Writes docs/records/2026-12/growth_reading_world2_planted_signs.txt.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

import experiments.run_planted_growth_check as check
from experiments.run_planted_module_readout_test import WorldSettings

lines = []
modules = same = mirrored = members_total = members_differing = 0
all_differences, weak, strong = [], [], []
for kappa in (1.0, 2.0, 4.0):
    kappa_members = kappa_differing = kappa_same = 0
    label_difference = []
    for seed in (0, 1, 2):
        small = check.second_world(seed, kappa, 300, 1000, WorldSettings(), check.PlantSettings())
        large = check.second_world(seed, kappa, 1000, 1000, WorldSettings(), check.PlantSettings())
        for k, (first, second) in enumerate(zip(small.growth.planted_signs, large.growth.planted_signs)):
            agree = int((first == second).sum())
            differing = min(agree, len(first) - agree)  # up to one sign for the whole module
            modules += 1
            same += differing == 0 and agree == len(first)
            mirrored += differing == 0 and agree == 0
            kappa_same += differing == 0
            kappa_members += len(first)
            kappa_differing += differing
            members = large.growth.planted_members[k]
            profiles = large.growth.profiles[members]
            centroid = second @ profiles
            for position in range(len(members)):
                rest = centroid - second[position] * profiles[position]
                cosine = abs(profiles[position] @ rest) / (np.linalg.norm(profiles[position]) * np.linalg.norm(rest))
                majority = agree >= len(first) - agree
                (weak if (first[position] == second[position]) != majority else strong).append(float(cosine))
        label_difference.append(float((small.labels[300:] != large.labels[1000:]).mean()))
        all_differences.append(label_difference[-1])
    members_total += kappa_members
    members_differing += kappa_differing
    lines.append(f"kappa {kappa:.0f}: modules with the same signs up to one sign for the module {kappa_same} of 24; members whose sign differs "
                 f"{kappa_differing} of {kappa_members}; share of test labels that differ between the two training sizes, by seed "
                 f"{', '.join(f'{value:.3f}' for value in label_difference)}")
lines.append(f"all: {modules} modules; identical signs {same}; every sign reversed {mirrored}; members whose sign differs up to the module's sign "
             f"{members_differing} of {members_total}; share of test labels differing, mean over the 9 pairs of worlds {np.mean(all_differences):.3f}")
lines.append(f"|cosine| with the centroid of the other members (1000 training perturbations): members whose sign differs, median {np.median(weak):.3f} "
             f"(q90 {np.quantile(weak, 0.9):.3f}, n {len(weak)}); members whose sign is the same, median {np.median(strong):.3f} "
             f"(q10 {np.quantile(strong, 0.1):.3f}, n {len(strong)})")
Path(__file__).with_suffix(".txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
