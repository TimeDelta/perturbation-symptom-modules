"""A posterior over module activation patterns given one presentation: the inverse step of 9.131 (c), as a candidate
for the class rule of the simulated nosology (the owner, 29 December 2026).

Why this exists. Decision 9.131 (c) requires a class to be assignable at presentation, and 9.162 records that this is
"an inverse step no test covers yet": the model runs from perturbation to symptoms and triage runs from symptoms back.
The step as built today is `fit_nosology` in models/simulated_nosology.py, an exhaustive shortest-code search over
binary symptom trees whose leaves code the relief contrasts a frozen encoder and head predict; its class rule "sees
binary pretreatment symptoms only". The owner asked on 29 December 2026 why that second model exists at all "when we
could do some kind of sampled maximum activation for the set of presenting symptoms", and accepted the route proposed
in reply: build the inversion as a posterior over module activation patterns, score it where a sampling law exists and
the planted truth is known, and admit it as the class rule only if it beats what is there.

Why a posterior and not maximised activation. The head's noisy-OR,

    P(symptom s) = 1 - (1 - leak_s) prod_k (1 - link_{k,s} activation_k),

rises with every module activation that links to the symptom, so maximising the presenting symptoms' probabilities on
its own can exclude nothing: where the modules share symptoms the maximum is at the all-active pattern whatever the
presentation, and where their symptom sets are disjoint the maximum is attained by every pattern that holds the right
module active, so which one is returned is arbitrary. `test_maximised_presenting_probability_identifies_nothing` in
tests/test_presentation_posterior.py pins both cases. What carries the information is the whole presentation, the
absent symptoms as much as the present ones, so the quantity here is the likelihood of the observed binary vector
under the head, and the inverse step is inference and not maximisation.

What the branches are. The head's docstring states the reason the inverse is one-to-many: "Any single module whose link
times activation is near 1 explains the symptom on its own, so the functional form encodes equifinality without a
cross-module interaction term." So a presentation admits several activation patterns that explain it about equally
well, and `posterior_branches` returns them with their posterior mass. These are modes of the posterior, reached by
sampling over activation patterns.

Two limits of the branches, both measured on the planted worlds of the tests. Where two modules induce the same
symptoms the posterior ties them exactly, which is the honest answer, and puts its largest branch on both being active,
because each copy raises a presenting symptom and nothing in a presentation argues against the second one: pricing that
needs a prior over how many modules a patient has active, and no such prior is ruled. And where the links are dense,
every module raising some presenting symptom, no branch carries much mass at all.

The branches are **not** the attention of decision 9.158 (18), which takes "a query of two
numbers per module, the first key fixed" and a softmax over that module's reached members: that attention gives each
module one reduce between the mean and the signed maximum, in the forward direction over graph nodes, and cannot
produce several modes for one module.

What the caller has to supply, and what the repository does not have. The candidate activation patterns and their prior
weights are the caller's. This module invents no prior, because the project has no sampling law for a patient's state:
`sample_joint_inputs` in models/simulated_nosology.py resamples whole observed input vectors for exactly that reason
("Only use rows that describe joint variation between individuals. A range alone gives no sampling law."), and no such
joint table exists for patients. `effective_sample_size` is reported with every posterior so that a result which
reflects the proposal rather than the presentation can be seen for what it is. A measurement model from a trial's items
to the constructs, which the crosswalk owed by amendment item 57 would supply, is a further requirement and is not here:
the presentation is taken as a binary vector over the head's symptoms, in training order.

Nothing here is fitted, no parameter is learned and no clinical data is read. Scored on planted worlds only
(experiments/run_presentation_posterior_check.py); passing them is no evidence about patients.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

PROBABILITY_EPSILON = 1e-6  # the clamp of models/noisy_or_pathway_module_model.py, kept so both agree term by term


def noisy_or_symptom_probability(module_activation: np.ndarray, induces_link: np.ndarray,
                                 leak: np.ndarray) -> np.ndarray:
    """P(symptom) [pattern, symptom] from activations [pattern, module], links [module, symptom] and leaks [symptom].

    The numpy mirror of `noisy_or_combination` in models/noisy_or_pathway_module_model.py, formed in log space the same
    way, so that this module can be read and tested without building a head; a test compares the two term by term.
    """
    activation = np.asarray(module_activation, dtype=float)
    link = np.asarray(induces_link, dtype=float)
    leak_probability = np.asarray(leak, dtype=float)
    if activation.ndim != 2 or link.ndim != 2 or leak_probability.ndim != 1:
        raise ValueError("need activations [pattern, module], links [module, symptom] and leaks [symptom]")
    if activation.shape[1] != link.shape[0] or link.shape[1] != leak_probability.shape[0]:
        raise ValueError("module and symptom counts disagree between the activations, the links and the leaks")
    for name, values in (("activations", activation), ("links", link), ("leaks", leak_probability)):
        if not np.isfinite(values).all() or values.min() < 0.0 or values.max() > 1.0:
            raise ValueError(f"{name} must be finite and in [0, 1]")
    per_module_failure = 1.0 - np.clip(activation[:, :, None] * link[None, :, :], None, 1.0 - PROBABILITY_EPSILON)
    log_no_symptom = np.log1p(-np.clip(leak_probability, None, 1.0 - PROBABILITY_EPSILON))[None, :] + np.log(
        per_module_failure).sum(axis=1)
    return -np.expm1(log_no_symptom)


def presentation_log_likelihood(symptom_probability: np.ndarray, presentation: np.ndarray) -> np.ndarray:
    """log P(presentation | pattern) [pattern], the Bernoulli likelihood of the whole binary presentation.

    A present symptom contributes log P and an absent one log(1 - P). The absent symptoms are what stops the all-active
    pattern from explaining everything, so they are not optional: a reading that drops them is the maximised activation
    this module exists to replace. The symptoms are taken as conditionally independent given the pattern, which is the
    head's own form and not an extra assumption.
    """
    probability = np.clip(np.asarray(symptom_probability, dtype=float), PROBABILITY_EPSILON, 1.0 - PROBABILITY_EPSILON)
    observed = np.asarray(presentation)
    if probability.ndim != 2 or observed.ndim != 1 or observed.shape[0] != probability.shape[1]:
        raise ValueError("need probabilities [pattern, symptom] and one presentation over the same symptoms")
    if not np.isin(observed, [0, 1]).all():
        raise ValueError("the presentation must be binary, in the head's symptom order")
    present = observed.astype(bool)
    return np.where(present, np.log(probability), np.log1p(-probability)).sum(axis=1)


@dataclass(frozen=True)
class PresentationPosterior:
    """The posterior over the candidate activation patterns for one presentation."""

    weight: np.ndarray  # [pattern], sums to one
    log_likelihood: np.ndarray  # [pattern], log P(presentation | pattern)
    log_evidence: float  # log sum_i prior_i P(presentation | pattern_i), the presentation's marginal under the prior
    effective_sample_size: float  # 1 / sum_i weight_i^2: how many patterns the posterior actually rests on

    def expected_activation(self, candidate_activation: np.ndarray) -> np.ndarray:
        """The posterior mean activation of each module [module]. A mean, so it hides a split between branches."""
        return (self.weight[:, None] * np.asarray(candidate_activation, dtype=float)).sum(axis=0)


def activation_pattern_posterior(candidate_activation: np.ndarray, induces_link: np.ndarray, leak: np.ndarray,
                                 presentation: np.ndarray,
                                 prior_log_weight: np.ndarray | None = None) -> PresentationPosterior:
    """Weight each candidate activation pattern by the presentation's likelihood under the head, times its prior.

    candidate_activation [pattern, module] and prior_log_weight [pattern] are the caller's; a uniform prior over the
    candidates is used when none is given, and it is a statement about the candidates, not a law about patients (module
    docstring). No normalisation of the prior is assumed: it is normalised here, and log_evidence is reported on the
    normalised prior.
    """
    activation = np.asarray(candidate_activation, dtype=float)
    log_likelihood = presentation_log_likelihood(
        noisy_or_symptom_probability(activation, induces_link, leak), presentation)
    if prior_log_weight is None:
        log_prior = np.full(len(activation), -np.log(len(activation)))
    else:
        log_prior = np.asarray(prior_log_weight, dtype=float)
        if log_prior.shape != (len(activation),) or not np.isfinite(log_prior).all():
            raise ValueError("prior_log_weight must be one finite log weight per candidate pattern")
        log_prior = log_prior - _log_sum_exp(log_prior)
    log_posterior = log_prior + log_likelihood
    log_evidence = _log_sum_exp(log_posterior)
    weight = np.exp(log_posterior - log_evidence)
    return PresentationPosterior(weight=weight, log_likelihood=log_likelihood, log_evidence=float(log_evidence),
                                 effective_sample_size=float(1.0 / np.square(weight).sum()))


@dataclass(frozen=True)
class PosteriorBranch:
    """One mode of the posterior: the set of modules it holds active, its mass and its mean activation."""

    active_modules: tuple[int, ...]
    posterior_mass: float
    mean_activation: np.ndarray  # [module], the mean within the branch


def posterior_branches(candidate_activation: np.ndarray, posterior: PresentationPosterior, *,
                       active_threshold: float = 0.5, minimum_mass: float = 0.0) -> tuple[PosteriorBranch, ...]:
    """Group the candidates by which modules they hold active and return the groups by descending posterior mass.

    Two activation patterns belong to one branch when the same modules are active in them, a module counting as active
    at `active_threshold` or above. This is the coarsest grouping that answers the question the branch is asked, which
    modules explain this presentation; a finer one would have to say how far apart two patterns are in activation, and
    no distance over activations has been ruled. Branches below `minimum_mass` are left out of the result and their
    mass is not redistributed, so the returned masses sum to one only when minimum_mass is zero.
    """
    activation = np.asarray(candidate_activation, dtype=float)
    if activation.ndim != 2 or len(activation) != len(posterior.weight):
        raise ValueError("need one candidate activation pattern [pattern, module] per posterior weight")
    if not 0.0 < active_threshold <= 1.0 or not 0.0 <= minimum_mass <= 1.0:
        raise ValueError("active_threshold must be in (0, 1] and minimum_mass in [0, 1]")
    mass_by_branch: dict[tuple[int, ...], float] = {}
    weighted_sum_by_branch: dict[tuple[int, ...], np.ndarray] = {}
    for pattern, weight in zip(activation, posterior.weight):
        key = tuple(int(module) for module in np.flatnonzero(pattern >= active_threshold))
        mass_by_branch[key] = mass_by_branch.get(key, 0.0) + float(weight)
        weighted_sum_by_branch[key] = weighted_sum_by_branch.get(key, np.zeros(activation.shape[1])) + weight * pattern
    branches = [
        PosteriorBranch(active_modules=key, posterior_mass=mass,
                        mean_activation=weighted_sum_by_branch[key] / mass if mass > 0 else np.zeros(activation.shape[1]))
        for key, mass in mass_by_branch.items() if mass >= minimum_mass
    ]
    return tuple(sorted(branches, key=lambda branch: (-branch.posterior_mass, branch.active_modules)))


def maximised_presenting_probability(candidate_activation: np.ndarray, induces_link: np.ndarray, leak: np.ndarray,
                                     presentation: np.ndarray) -> int:
    """The candidate that maximises the sum of the presenting symptoms' probabilities, ignoring the absent ones.

    Here to be compared against, not to be used: it is the maximised activation reading, and because the noisy-OR rises
    with every linked activation its answer is the most active candidate the caller offers, whatever the presentation.
    """
    probability = noisy_or_symptom_probability(candidate_activation, induces_link, leak)
    observed = np.asarray(presentation)
    if observed.ndim != 1 or observed.shape[0] != probability.shape[1] or not np.isin(observed, [0, 1]).all():
        raise ValueError("the presentation must be binary, in the head's symptom order")
    if not observed.any():
        raise ValueError("an empty presentation has no presenting symptoms to maximise")
    return int(probability[:, observed.astype(bool)].sum(axis=1).argmax())


def _log_sum_exp(values: np.ndarray) -> float:
    largest = float(np.max(values))
    if not np.isfinite(largest):
        raise ValueError("log weights must be finite")
    return largest + float(np.log(np.exp(values - largest).sum()))
