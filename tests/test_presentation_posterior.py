"""The posterior over module activation patterns given one presentation (models/presentation_posterior.py).

Planted worlds only: a handful of modules, their links and leaks written out here, no graph, no encoder and no patient
data. What these tests pin is the arithmetic, the one-to-many structure of the inverse and the two failure modes the
module's docstring names, the degeneracy of maximised activation and the posterior's dependence on the caller's prior.
"""
import numpy as np
import pytest
import torch

from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import noisy_or_combination
from mechanistic_pathway_learning.models.presentation_posterior import (
    activation_pattern_posterior,
    maximised_presenting_probability,
    noisy_or_symptom_probability,
    posterior_branches,
    presentation_log_likelihood,
)

HALF_ACTIVE, AT_REST = 0.5, 0.05


def all_on_off_patterns(module_count: int, *, on: float = HALF_ACTIVE, off: float = AT_REST) -> np.ndarray:
    """Every pattern of modules on or off [2^K, K], the family the planted truth of 9.162's test 1 draws from."""
    bits = ((np.arange(2 ** module_count)[:, None] >> np.arange(module_count)[None, :]) & 1).astype(bool)
    return np.where(bits, on, off)


def distinct_symptom_sets(module_count: int = 4, symptoms_per_module: int = 5, link: float = 0.9,
                          leak: float = 0.02) -> tuple[np.ndarray, np.ndarray]:
    """Links [K, S] where module k induces its own block of symptoms, and one leak per symptom."""
    links = np.zeros((module_count, module_count * symptoms_per_module))
    for module in range(module_count):
        links[module, module * symptoms_per_module:(module + 1) * symptoms_per_module] = link
    return links, np.full(links.shape[1], leak)


def test_the_numpy_noisy_or_agrees_with_the_head_term_by_term():
    generator = np.random.default_rng(0)
    activation = generator.uniform(size=(7, 5))
    links = generator.uniform(size=(5, 11))
    leaks = generator.uniform(high=0.3, size=11)
    from_head = noisy_or_combination(torch.tensor(activation), torch.tensor(links), torch.tensor(leaks)).numpy()
    np.testing.assert_allclose(noisy_or_symptom_probability(activation, links, leaks), from_head, atol=1e-12)


def test_the_likelihood_reads_present_and_absent_symptoms():
    probability = np.array([[0.2, 0.8]])
    np.testing.assert_allclose(presentation_log_likelihood(probability, np.array([1, 0])),
                               [np.log(0.2) + np.log(0.2)], atol=1e-12)
    np.testing.assert_allclose(presentation_log_likelihood(probability, np.array([1, 1])),
                               [np.log(0.2) + np.log(0.8)], atol=1e-12)
    with pytest.raises(ValueError, match="must be binary"):
        presentation_log_likelihood(probability, np.array([1, 2]))
    with pytest.raises(ValueError, match="over the same symptoms"):
        presentation_log_likelihood(probability, np.array([1]))


def test_the_posterior_recovers_the_planted_module_where_the_symptom_sets_are_distinct():
    links, leaks = distinct_symptom_sets()
    patterns = all_on_off_patterns(len(links))
    for planted_module in range(len(links)):
        presentation = np.zeros(links.shape[1], dtype=int)
        presentation[np.flatnonzero(links[planted_module] > 0)] = 1
        posterior = activation_pattern_posterior(patterns, links, leaks, presentation)
        branches = posterior_branches(patterns, posterior, minimum_mass=0.01)
        assert branches[0].active_modules == (planted_module,)
        assert branches[0].posterior_mass > 0.8  # 0.832 on this world, against 0.053 for the next branch
        assert posterior.expected_activation(patterns)[planted_module] > 0.45


def test_two_modules_that_induce_the_same_symptoms_are_not_told_apart():
    """The head's own form makes the inverse one-to-many; two interchangeable modules are the smallest case.

    The branch that holds both is first (0.717 here), because each copy raises a presenting symptom and nothing in the
    presentation argues against the second one, and the two single-module branches tie exactly below it (0.112 each).
    So the posterior reports that the presentation does not say which of the two is active, which is the honest answer,
    and it over-explains by preferring both. A prior over how many modules a patient has active is what would price
    that, and no such prior is ruled.
    """
    links, leaks = distinct_symptom_sets(module_count=3)
    links[1] = links[0]  # modules 0 and 1 now induce the same symptoms, so no presentation can tell them apart
    patterns = all_on_off_patterns(len(links))
    presentation = np.zeros(links.shape[1], dtype=int)
    presentation[np.flatnonzero(links[0] > 0)] = 1
    posterior = activation_pattern_posterior(patterns, links, leaks, presentation)
    branch_mass = {branch.active_modules: branch.posterior_mass for branch in posterior_branches(patterns, posterior)}
    assert branch_mass[(0,)] == pytest.approx(branch_mass[(1,)], abs=1e-12)
    assert max(branch_mass, key=branch_mass.get) == (0, 1)
    expected_activation = posterior.expected_activation(patterns)
    assert expected_activation[0] == pytest.approx(expected_activation[1], abs=1e-12)
    assert expected_activation[0] > expected_activation[2]


def test_maximised_presenting_probability_identifies_nothing():
    """Maximising the presenting symptoms alone cannot exclude a pattern: nothing in it charges for an absent symptom.

    Where the modules share symptoms every module raises some presenting symptom, so the maximiser returns the
    all-active pattern. Where their symptom sets are disjoint it is indifferent instead: every pattern that holds the
    planted module active attains the maximum, eight of the sixteen here, and which one argmax returns is arbitrary.
    The posterior separates them because the absent symptoms enter its likelihood.
    """
    patterns = all_on_off_patterns(4)
    shared_links = 0.3 + 0.6 * np.random.default_rng(1).uniform(size=(4, 10))
    shared_leaks = np.full(10, 0.02)
    presentation = np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0])
    assert maximised_presenting_probability(patterns, shared_links, shared_leaks, presentation) == int(
        np.argmax(patterns.sum(axis=1)))

    links, leaks = distinct_symptom_sets()
    for planted_module in range(len(links)):
        presentation = np.zeros(links.shape[1], dtype=int)
        presentation[np.flatnonzero(links[planted_module] > 0)] = 1
        presenting_probability = noisy_or_symptom_probability(patterns, links, leaks)[:, presentation.astype(bool)]
        at_the_maximum = np.isclose(presenting_probability.sum(axis=1), presenting_probability.sum(axis=1).max())
        assert at_the_maximum.sum() == len(patterns) // 2
        assert (patterns[at_the_maximum, planted_module] >= HALF_ACTIVE).all()
        most_probable_pattern = patterns[activation_pattern_posterior(patterns, links, leaks, presentation).weight.argmax()]
        assert np.flatnonzero(most_probable_pattern >= HALF_ACTIVE).tolist() == [planted_module]
    with pytest.raises(ValueError, match="no presenting symptoms"):
        maximised_presenting_probability(patterns, links, leaks, np.zeros(links.shape[1], dtype=int))


def test_the_posterior_cannot_return_a_pattern_the_caller_did_not_offer():
    """The result is a statement about the candidates and their prior, which is why the sample size is reported."""
    links, leaks = distinct_symptom_sets()
    patterns = all_on_off_patterns(len(links))
    presentation = np.zeros(links.shape[1], dtype=int)
    presentation[np.flatnonzero(links[2] > 0)] = 1
    holds_module_two = patterns[:, 2] >= HALF_ACTIVE
    without_the_truth = activation_pattern_posterior(patterns[~holds_module_two], links, leaks, presentation)
    branches = posterior_branches(patterns[~holds_module_two], without_the_truth, minimum_mass=0.01)
    assert all(2 not in branch.active_modules for branch in branches)
    assert without_the_truth.log_evidence < activation_pattern_posterior(patterns, links, leaks,
                                                                        presentation).log_evidence


def test_the_effective_sample_size_falls_as_the_posterior_concentrates():
    links, leaks = distinct_symptom_sets()
    patterns = all_on_off_patterns(len(links))
    uninformative = activation_pattern_posterior(patterns, links, np.full(links.shape[1], 0.5),
                                                 np.ones(links.shape[1], dtype=int))
    presentation = np.zeros(links.shape[1], dtype=int)
    presentation[np.flatnonzero(links[0] > 0)] = 1
    concentrated = activation_pattern_posterior(patterns, links, leaks, presentation)
    assert concentrated.effective_sample_size < uninformative.effective_sample_size
    assert 1.0 <= concentrated.effective_sample_size <= len(patterns)


def test_a_uniform_prior_and_an_explicit_flat_prior_agree():
    links, leaks = distinct_symptom_sets(module_count=3)
    patterns = all_on_off_patterns(len(links))
    presentation = np.zeros(links.shape[1], dtype=int)
    presentation[np.flatnonzero(links[1] > 0)] = 1
    uniform = activation_pattern_posterior(patterns, links, leaks, presentation)
    explicit = activation_pattern_posterior(patterns, links, leaks, presentation,
                                            prior_log_weight=np.full(len(patterns), 3.7))
    np.testing.assert_allclose(uniform.weight, explicit.weight, atol=1e-12)
    assert uniform.log_evidence == pytest.approx(explicit.log_evidence, abs=1e-12)
    with pytest.raises(ValueError, match="one finite log weight"):
        activation_pattern_posterior(patterns, links, leaks, presentation, prior_log_weight=np.zeros(3))


def test_a_prior_can_overturn_the_likelihood():
    """A prior that favours a wrong module moves the first branch, so the branch set is prior-dependent by design."""
    links, leaks = distinct_symptom_sets(module_count=3)
    patterns = all_on_off_patterns(len(links))
    presentation = np.zeros(links.shape[1], dtype=int)
    presentation[np.flatnonzero(links[0] > 0)] = 1
    log_prior = np.where(patterns[:, 1] >= HALF_ACTIVE, 40.0, 0.0)
    branches = posterior_branches(patterns, activation_pattern_posterior(patterns, links, leaks, presentation,
                                                                         prior_log_weight=log_prior))
    assert 1 in branches[0].active_modules


def test_the_branch_grouping_refuses_arguments_it_cannot_read():
    links, leaks = distinct_symptom_sets(module_count=2)
    patterns = all_on_off_patterns(len(links))
    presentation = (links[0] > 0).astype(int)
    posterior = activation_pattern_posterior(patterns, links, leaks, presentation)
    with pytest.raises(ValueError, match="per posterior weight"):
        posterior_branches(patterns[:2], posterior)
    with pytest.raises(ValueError, match="active_threshold"):
        posterior_branches(patterns, posterior, active_threshold=0.0)
    masses = [branch.posterior_mass for branch in posterior_branches(patterns, posterior)]
    assert sum(masses) == pytest.approx(1.0, abs=1e-12) and masses == sorted(masses, reverse=True)


def test_the_noisy_or_refuses_shapes_and_values_it_cannot_read():
    links, leaks = distinct_symptom_sets(module_count=2)
    with pytest.raises(ValueError, match="module and symptom counts disagree"):
        noisy_or_symptom_probability(np.full((1, 3), 0.5), links, leaks)
    with pytest.raises(ValueError, match="activations must be finite"):
        noisy_or_symptom_probability(np.full((1, 2), 1.5), links, leaks)
    with pytest.raises(ValueError, match="need activations"):
        noisy_or_symptom_probability(np.full(2, 0.5), links, leaks)
