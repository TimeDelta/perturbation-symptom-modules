"""The study-volume baseline: a model that sees how well studied each endpoint is and nothing else.

Why it exists. The objection it answers is that a model could score well by ranking the pairs whose two endpoints are
the most written about, since a well studied gene and a well studied symptom are both more likely to have been reported
together. This baseline is the control for that objection. It is given two numbers per pair, how many records the
literature holds for the perturbation's endpoint and how many it holds for the symptom construct, and no graph, no node
identity and no target identity. Whatever it scores is the part of a model's score that study volume alone explains.

The counts are amendment item 38(g)'s, collected by runs/study_volume_38g/fetch_endpoint_study_volume.py against a
fixed last publication date, and they enter nothing but this fit (decision 9.134's hold-out discipline: they enter no
training, constraint, loss, prior or label selection).

What the fit is, and why. Counts are turned into quantiles within endpoint kind and never pooled, because a drug is
named in far more records than most genes, so a pooled count would read as the drug offset the type-aware baselines
already carry. The fit is then one logistic per perturbation kind over the pairs of that kind, flexible in the two
quantiles: intercept, both quantiles, both squares and their product, six parameters. The flexible form is the user's
ruling of 17 December 2026, taken over the house form (a per-type base rate times a function of the measure) because a
form weakened after the draw would read as outcome-led. It is fixed from here.

Two consequences of that form, recorded rather than worked around. A six-parameter fit on a few hundred held-out pairs
of one kind is noisy, and H1 reads the model against the best of the registered baselines, so the maximum over a noisy
set sits above the maximum of the true values: part of the bar this comparator raises is sampling noise rather than
study volume. The baseline is therefore worth reporting on its own beside that maximum. And the per-kind intercept
carries the kind's base rate, so this baseline sits at the base rate rather than at chance when the counts carry
nothing.

Set-aside positives. A pair the label selection set aside is dropped from the fit, carrying weight 0, so it is neither
a positive nor a negative: the user's ruling of 17 December 2026 ("drop set-aside positives"), which is the trainer's
own convention rather than the one `popularity` and `degree_popularity` use. The quantile maps are still estimated over
every training row, dropped ones included, because a count distribution carries no label and a label-dependent quantile
map would put label information into this baseline's only input.

Interface as the other baselines: fit(...) then predict(...) -> [num_perturbations, num_symptoms].
"""
from __future__ import annotations

import numpy as np

RIDGE = 1e-3  # on the five slopes only, never on the intercept, so an unused term goes to zero instead of diverging
NEWTON_STEPS = 50
CONVERGED = 1e-10
FALLBACK_KIND = "__every_training_row__"  # the fit used for a perturbation kind absent from the training rows


def quantiles_of(counts: np.ndarray, reference_counts: np.ndarray) -> np.ndarray:
    """Each count's position in the reference distribution, in [0, 1]: the share of reference counts at or below it.

    Ties take the same quantile, so the three endpoints at zero records are one point rather than an arbitrary order,
    and an unseen count is placed by the reference rather than dropped."""
    reference = np.sort(np.asarray(reference_counts, dtype=float))
    if reference.size == 0:
        return np.zeros(np.asarray(counts, dtype=float).shape)
    return np.searchsorted(reference, np.asarray(counts, dtype=float), side="right") / float(reference.size)


def design_of(perturbation_quantiles: np.ndarray, symptom_quantiles: np.ndarray) -> np.ndarray:
    """[num_pairs, 6] for the flexible form: 1, both quantiles, both squares and their product."""
    perturbation_quantiles = np.asarray(perturbation_quantiles, dtype=float)
    symptom_quantiles = np.asarray(symptom_quantiles, dtype=float)
    return np.stack([np.ones_like(perturbation_quantiles), perturbation_quantiles, symptom_quantiles,
                     perturbation_quantiles ** 2, symptom_quantiles ** 2, perturbation_quantiles * symptom_quantiles], axis=1)


def _fit_one_kind(design: np.ndarray, outcomes: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """Weighted logistic regression by Newton's method; returns the coefficients of the design's columns."""
    coefficients = np.zeros(design.shape[1])
    penalty = np.diag([0.0] + [RIDGE] * (design.shape[1] - 1))
    for _ in range(NEWTON_STEPS):
        probabilities = 1.0 / (1.0 + np.exp(-np.clip(design @ coefficients, -30.0, 30.0)))
        gradient = design.T @ (weights * (outcomes - probabilities)) - penalty @ coefficients
        curvature = design.T @ (design * (weights * probabilities * (1.0 - probabilities))[:, None]) + penalty
        try:
            step = np.linalg.solve(curvature, gradient)
        except np.linalg.LinAlgError:
            break
        coefficients = coefficients + step
        if np.abs(step).max() < CONVERGED:
            break
    return coefficients


class StudyVolumeBaseline:
    def __init__(self) -> None:
        self.coefficients_by_kind: dict[str, np.ndarray] = {}
        self.reference_counts_by_kind: dict[str, np.ndarray] = {}
        self.symptom_quantiles: np.ndarray | None = None

    def fit(self, training_perturbation_counts: np.ndarray, symptom_counts: np.ndarray, training_outcomes: np.ndarray,
            training_perturbation_kinds, training_label_mask: np.ndarray | None = None) -> StudyVolumeBaseline:
        """training_perturbation_counts: [num_training_perturbations] records per perturbation endpoint.
        symptom_counts: [num_symptoms] records per symptom construct. training_outcomes in {0, 1}.
        training_perturbation_kinds: the perturbation type of each training row ("gene", "drug").
        training_label_mask: a label selection; a pair it set aside carries weight 0, so it is dropped from the fit."""
        counts = np.asarray(training_perturbation_counts, dtype=float)
        kinds = np.asarray(training_perturbation_kinds)
        self.symptom_quantiles = quantiles_of(symptom_counts, symptom_counts)
        mask = np.ones_like(training_outcomes, dtype=float) if training_label_mask is None else np.asarray(training_label_mask, dtype=float)
        for kind in [*np.unique(kinds), FALLBACK_KIND]:
            rows = np.ones(len(counts), dtype=bool) if kind == FALLBACK_KIND else kinds == kind
            if not rows.any():
                continue
            self.reference_counts_by_kind[kind] = counts[rows]
            perturbation_quantiles = quantiles_of(counts[rows], counts[rows])
            # one row per (perturbation, symptom) pair of this kind
            pairs = design_of(np.repeat(perturbation_quantiles, training_outcomes.shape[1]),
                              np.tile(self.symptom_quantiles, rows.sum()))
            self.coefficients_by_kind[kind] = _fit_one_kind(pairs, training_outcomes[rows].astype(float).ravel(), mask[rows].ravel())
        return self

    def predict(self, perturbation_counts: np.ndarray, perturbation_kinds) -> np.ndarray:
        """[num_perturbations, num_symptoms]. A perturbation whose kind was absent from the training rows is predicted
        by the fit over every training row, as the type-aware baselines fall back to every training perturbation."""
        if self.symptom_quantiles is None:
            raise RuntimeError("fit before predict")
        counts = np.asarray(perturbation_counts, dtype=float)
        kinds = np.asarray(perturbation_kinds)
        predictions = np.zeros((len(counts), len(self.symptom_quantiles)))
        for kind in np.unique(kinds):
            fitted_kind = kind if kind in self.coefficients_by_kind else FALLBACK_KIND
            rows = kinds == kind
            perturbation_quantiles = quantiles_of(counts[rows], self.reference_counts_by_kind[fitted_kind])
            pairs = design_of(np.repeat(perturbation_quantiles, len(self.symptom_quantiles)),
                              np.tile(self.symptom_quantiles, int(rows.sum())))
            probabilities = 1.0 / (1.0 + np.exp(-np.clip(pairs @ self.coefficients_by_kind[fitted_kind], -30.0, 30.0)))
            predictions[rows] = probabilities.reshape(int(rows.sum()), len(self.symptom_quantiles))
        return predictions
