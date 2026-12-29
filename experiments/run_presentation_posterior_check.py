"""Planted check of the posterior over module activation patterns as the class rule's inverse step (9.131 (c)).

What this answers. The owner asked on 29 December 2026 why the class rule is a second model fitted to baseline symptoms
"when we could do some kind of sampled maximum activation for the set of presenting symptoms", and accepted the route
proposed in reply: build the inversion as a posterior over module activation patterns
(mechanistic_pathway_learning/models/presentation_posterior.py) and score it where a sampling law exists and the
planted truth is known, before anything is admitted as the class rule.

Three sections, each printed with the numbers it rests on:

1. Recovery, on planted worlds with a mechanism behind the presentation. Patients are drawn from the head itself: one
   planted module half active, the rest at rest, and each symptom drawn from the noisy-OR probability that pattern
   gives. Reported: how often the first branch is the planted module, the posterior mass it carries and the effective
   sample size, on a world of disjoint symptom sets, one where two modules induce the same symptoms, and one where
   every module links to every symptom.

2. The same inversion through the acceptance worlds of decision 9.187. Those worlds plant relief and no mechanism, so
   a rule that reads the presentation and the forward model alone partitions by mechanism and never merges, which the
   checker reports as the failures of a rule that always splits. This is the section's point: mechanism inference is
   not a nosology, because what makes two presentations one class is that treatment response does not differ between
   them, and no amount of inference about mechanism says that.

3. The inversion as the assignment with a relief-based merge on top: branches whose arm distributions agree are one
   class. This passes every acceptance world, which says the combination is not ruled out by the invariances. It is
   not yet a candidate under 9.187, which asks for a leaf code: the merge here fits no code, exactly as the
   comparator `classes_by_ordered_arm_contrast` of tests/test_nosology_acceptance_worlds.py does not.

Planted worlds only. No graph, no encoder, no trained model and no patient data: the links, the leaks and the patients
are written out here, so nothing printed is evidence about physiology or about patients. Run from the checkout root
with PYTHONPATH=. (CLAUDE.md).
"""
from __future__ import annotations

import argparse

import numpy as np

from mechanistic_pathway_learning.evaluation.nosology_acceptance_worlds import (
    BASELINE_PRESENTATIONS,
    PLANTED_WORLDS,
    acceptance_failures,
)
from mechanistic_pathway_learning.models.presentation_posterior import (
    activation_pattern_posterior,
    noisy_or_symptom_probability,
    posterior_branches,
)

HALF_ACTIVE, AT_REST = 0.5, 0.05  # the planted patient of 9.162's test 1: one module half active, the rest at rest
ACTIVE_THRESHOLD = (HALF_ACTIVE + AT_REST) / 2


def on_off_patterns(module_count: int) -> np.ndarray:
    """Every pattern of modules half active or at rest [2^K, K]."""
    bits = ((np.arange(2 ** module_count)[:, None] >> np.arange(module_count)[None, :]) & 1).astype(bool)
    return np.where(bits, HALF_ACTIVE, AT_REST)


def planted_heads() -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """Three planted link matrices [module, symptom] with their leaks [symptom], named by what they plant."""
    module_count, symptoms_per_module, link, leak = 4, 5, 0.9, 0.02
    disjoint = np.zeros((module_count, module_count * symptoms_per_module))
    for module in range(module_count):
        disjoint[module, module * symptoms_per_module:(module + 1) * symptoms_per_module] = link
    interchangeable = disjoint.copy()
    interchangeable[1] = interchangeable[0]
    dense = 0.3 + 0.6 * np.random.default_rng(1).uniform(size=(module_count, 10))
    return {"disjoint_symptom_sets": (disjoint, np.full(disjoint.shape[1], leak)),
            "two_modules_one_symptom_set": (interchangeable, np.full(interchangeable.shape[1], leak)),
            "every_module_every_symptom": (dense, np.full(dense.shape[1], leak))}


def recovery_on_a_planted_head(links: np.ndarray, leaks: np.ndarray, *, patients_per_module: int,
                               seed: int) -> dict[str, float]:
    """Draw patients from each planted module in turn and report how often the first branch is that module."""
    patterns = on_off_patterns(len(links))
    generator = np.random.default_rng(seed)
    first_branch_right, mass, sample_size, branch_count = 0, [], [], []
    for planted_module in range(len(links)):
        planted_pattern = np.full((1, len(links)), AT_REST)
        planted_pattern[0, planted_module] = HALF_ACTIVE
        probability = noisy_or_symptom_probability(planted_pattern, links, leaks)[0]
        for _ in range(patients_per_module):
            presentation = (generator.uniform(size=probability.shape) < probability).astype(int)
            if not presentation.any():  # an empty presentation says nothing; the posterior still reads it
                pass
            posterior = activation_pattern_posterior(patterns, links, leaks, presentation)
            branches = posterior_branches(patterns, posterior, active_threshold=ACTIVE_THRESHOLD, minimum_mass=0.01)
            first_branch_right += int(planted_module in branches[0].active_modules)
            mass.append(branches[0].posterior_mass)
            sample_size.append(posterior.effective_sample_size)
            branch_count.append(len(branches))
    patients = patients_per_module * len(links)
    return {"patients": patients, "first branch holds the planted module": first_branch_right / patients,
            "mean mass of the first branch": float(np.mean(mass)),
            "mean effective sample size": float(np.mean(sample_size)),
            "mean branches above a mass of 0.01": float(np.mean(branch_count))}


def two_symptom_head() -> tuple[np.ndarray, np.ndarray]:
    """A head for the acceptance worlds: module 0 induces X1 and module 1 induces X2, nothing else.

    The acceptance worlds plant relief and no mechanism, so a forward model has to be supplied to invert at all. This
    is the one that makes the inversion as informative as it can be there: each baseline symptom has its own module, so
    every presentation is told apart.
    """
    return np.array([[0.9, 0.0], [0.0, 0.9]]), np.full(2, 0.02)


def branch_label_of_presentation(presentation: np.ndarray) -> tuple[int, ...]:
    """The first branch's active modules for one presentation, under two_symptom_head."""
    links, leaks = two_symptom_head()
    patterns = on_off_patterns(len(links))
    observed = np.asarray(presentation)[:2].astype(int)  # the worlds' extra symptoms are outside this head
    posterior = activation_pattern_posterior(patterns, links, leaks, observed)
    return posterior_branches(patterns, posterior, active_threshold=ACTIVE_THRESHOLD)[0].active_modules


def class_rule_from_branches_alone(baseline: np.ndarray, relief: np.ndarray):
    """A class rule that partitions by inferred mechanism and merges nothing; the relief fills the contrast only."""
    contrast = relief[:, 1:] - relief[:, :1]
    mean_contrast_by_label: dict[tuple[int, ...], np.ndarray] = {}
    labels = [branch_label_of_presentation(row) for row in baseline]
    for label in set(labels):
        rows = [index for index, row_label in enumerate(labels) if row_label == label]
        mean_contrast_by_label[label] = contrast[rows].mean(axis=0)

    def assign(presentation: np.ndarray):
        label = branch_label_of_presentation(presentation)
        return label, mean_contrast_by_label[label]

    return assign


def class_rule_from_branches_merged_by_arm_distributions(baseline: np.ndarray, relief: np.ndarray):
    """Assign by inferred mechanism, then make one class of the branches whose arm distributions agree.

    The signature of a branch is the mean difference between the sorted responses to the second treatment and to the
    first, in the lower and in the upper half of the ranks, which reads each arm's outcome distribution and not the
    pairing of one case's two responses (the identifiability point decision 9.187 records). It fits no code, so this is
    a demonstration that the invariances can be met and not a candidate leaf code.
    """
    labels = [branch_label_of_presentation(row) for row in baseline]
    signature_by_label: dict[tuple[int, ...], np.ndarray] = {}
    for label in set(labels):
        rows = np.array([index for index, row_label in enumerate(labels) if row_label == label])
        ordered_contrast = np.sort(relief[rows, 1], axis=0) - np.sort(relief[rows, 0], axis=0)
        signature_by_label[label] = np.round(np.stack((ordered_contrast[:len(rows) // 2].mean(axis=0),
                                                       ordered_contrast[len(rows) // 2:].mean(axis=0))), 9)

    def assign(presentation: np.ndarray):
        signature = signature_by_label[branch_label_of_presentation(presentation)]
        return signature.tobytes(), signature

    return assign


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--patients-per-module", type=int, default=200)
    parser.add_argument("--seed", type=int, default=0)
    arguments = parser.parse_args()

    print("1. Recovery of the planted module, patients drawn from the head\n")
    for name, (links, leaks) in planted_heads().items():
        readings = recovery_on_a_planted_head(links, leaks, patients_per_module=arguments.patients_per_module,
                                              seed=arguments.seed)
        print(f"  {name}: " + ", ".join(f"{key} {value:g}" for key, value in readings.items()))

    print("\n2. The acceptance worlds of 9.187, assigning by inferred mechanism alone\n")
    failures = acceptance_failures(class_rule_from_branches_alone)
    worlds_failed = sorted({failure.split(",")[0] for failure in failures})
    print(f"  {len(failures)} failures over {len(PLANTED_WORLDS)} worlds; worlds failed: {', '.join(worlds_failed)}")
    for world in PLANTED_WORLDS:
        first = next((failure for failure in failures if failure.startswith(world.name)), "no failure")
        print(f"  {world.name}: {first}")
    print(f"  the four presentations {BASELINE_PRESENTATIONS} take the branch labels "
          f"{[branch_label_of_presentation(np.array(presentation)) for presentation in BASELINE_PRESENTATIONS]}")

    print("\n3. The same assignment, with branches merged where their arm distributions agree\n")
    merged_failures = acceptance_failures(class_rule_from_branches_merged_by_arm_distributions)
    print(f"  {len(merged_failures)} failures: {merged_failures if merged_failures else 'every world passed'}")


if __name__ == "__main__":
    main()
