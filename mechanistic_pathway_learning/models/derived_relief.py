"""Relief derived from a model trained on `induces` alone: route (b) of decision 9.131, derived with no relief label
trained, which the owner chose on 5 December 2026 ("3 b", recorded in decision 9.162).

The rule as ruled: a compound relieves a symptom construct when its predicted effect opposes the modules that induce
that construct. Nothing here is trained and no `relieves` label is read; the noisy-OR head's `relieves` link matrix
(relation index 1 of NoisyOrPathwayModuleHead) is not used. What is read is what the induces-trained model already
holds:

  - each module's drive under the compound, Delta_k(c) = logit_k(field of c) - logit_k(no field), the change the
    compound's predicted field makes to the module's activation logit. For a module read as sigmoid(readout of its
    members + bias) the bias cancels and Delta_k(c) is the readout of the compound's field; a module the field does
    not reach has Delta_k(c) = 0. A negative drive is an effect opposing the module.
  - each module's induces link to each symptom, L_{k,s} in [0, 1] (the noisy-OR link of relation index 0), and, for
    the `joint` weighting, each symptom's induces leak, leak_s.

The derivation (derived_relief):

    relief(construct C, compound c) = sum over modules k of w_{C,k} o_k(c),

w_{C,k} how much module k induces the construct (construct_induction_weight) and o_k(c) how much the compound opposes
module k (module_opposition). Each has two named readings; the defaults are the primary ones:

  weighting `joint` (default): w_{C,k} = prod over s in C of [1 - (1 - leak_s)(1 - L_{k,s})] - prod over s in C of
    leak_s, the rise in the noisy-OR's probability of the construct's whole presentation when module k alone is fully
    active, over the leak alone. It reads "the modules that induce that construct" as inducing the construct as a
    presentation: a module that induces only some of the construct's symptoms is weighted far below one that induces
    all of them. Zero for a module with no link to the construct.
  weighting `mean_link`: w_{C,k} = the mean over the construct's symptoms of L_{k,s}, the construct read as a set of
    symptoms each induced on its own.
  opposition `activation_fall` (default): o_k(c) = 1/2 - sigmoid(Delta_k(c)), the fall of the module's activation from
    half activation (standing for a module the construct's presentation has turned on) under the compound's drive; it
    saturates at 1/2, a module turned fully off, and is negative, down to -1/2, for a compound that raises the module,
    which counts against relief (the net effect).
  opposition `logit`: o_k(c) = -Delta_k(c), the same to first order (up to a factor of 4) without saturation.

Positive relief means the compound's predicted effect opposes the modules that induce the construct, zero no predicted
effect on them, negative a predicted worsening. Cross-module products of the noisy-OR are set aside: each module's term
is its own.

What the derivation does not do: it does not model a patient's state beyond "the module is half active", so it does
not infer which modules are active in a given presentation; and it does not use the `relieves` relation. The readings
are open for the owner to rule on. The planted check that validates the method on synthetic worlds is
experiments/run_planted_treatment_differentiation.py, which runs every reading; tests/test_derived_relief.py checks
the functions.
"""
from __future__ import annotations

import numpy as np
from scipy.special import expit

CONSTRUCT_WEIGHTINGS = ("joint", "mean_link")
OPPOSITIONS = ("activation_fall", "logit")


def construct_induction_weight(induces_link: np.ndarray, construct_symptoms: np.ndarray, leak: np.ndarray | None = None,
                               weighting: str = "joint") -> np.ndarray:
    """w [C, K]: how much each module induces each construct, under `weighting` (module docstring).

    induces_link [K, S], each in [0, 1]; construct_symptoms [C, S] boolean, True where the symptom belongs to the
    construct; leak [S] in [0, 1), required by `joint`. A construct with no symptom is refused."""
    links = np.asarray(induces_link, dtype=float)
    membership = np.asarray(construct_symptoms, dtype=bool)
    if links.ndim != 2 or membership.ndim != 2 or links.shape[1] != membership.shape[1]:
        raise ValueError(f"induces_link [K, S] and construct_symptoms [C, S] must share S; got {links.shape} and {membership.shape}")
    if np.any((links < 0) | (links > 1)):
        raise ValueError("induces links are probabilities in [0, 1]")
    sizes = membership.sum(axis=1)
    if np.any(sizes == 0):
        raise ValueError("every construct needs at least one symptom")
    if weighting == "mean_link":
        return membership.astype(float) @ links.T / sizes[:, None]
    if weighting != "joint":
        raise ValueError(f"weighting must be one of {CONSTRUCT_WEIGHTINGS}, not {weighting!r}")
    if leak is None:
        raise ValueError("the joint weighting needs each symptom's leak")
    leak = np.asarray(leak, dtype=float)
    if leak.shape != (links.shape[1],) or np.any((leak < 0) | (leak >= 1)):
        raise ValueError(f"leak must be [S] = [{links.shape[1]}] in [0, 1)")
    # in log space, so that a long construct does not underflow early: log P(symptom s | module k alone fully active)
    # = log(1 - (1 - leak_s)(1 - L_ks)) and log P(symptom s | leak alone) = log leak_s, each summed over the construct;
    # a probability of 0 is a log of -inf, which the sums and exp carry to 0
    with np.errstate(divide="ignore"):
        log_with_module = np.log1p(-(1.0 - leak)[None, :] * (1.0 - links))  # [K, S]
        log_leak_alone = np.log(leak)  # [S]
    with_module = np.exp(np.where(membership[:, None, :], log_with_module[None, :, :], 0.0).sum(axis=2))  # [C, K]
    leak_alone = np.exp(np.where(membership, log_leak_alone[None, :], 0.0).sum(axis=1))  # [C]
    return np.clip(with_module - leak_alone[:, None], 0.0, None)  # the clip is for rounding; with_module >= leak_alone


def module_opposition(module_drive: np.ndarray, opposition: str = "activation_fall") -> np.ndarray:
    """o [D, K]: how much each compound opposes each module, from its drive Delta [D, K], under `opposition`."""
    drive = np.asarray(module_drive, dtype=float)
    if opposition == "activation_fall":
        return 0.5 - expit(drive)
    if opposition == "logit":
        return -drive
    raise ValueError(f"opposition must be one of {OPPOSITIONS}, not {opposition!r}")


def derived_relief(module_drive: np.ndarray, induces_link: np.ndarray, construct_symptoms: np.ndarray,
                   leak: np.ndarray | None = None, weighting: str = "joint", opposition: str = "activation_fall") -> np.ndarray:
    """relief [C, D] of each construct by each compound, by route (b) of decision 9.131 (see the module docstring).

    module_drive [D, K]: Delta_k(c), the change each compound's predicted field makes to each module's activation logit
    against no perturbation (negative opposes the module). induces_link [K, S] and leak [S]: the fitted induces links
    and leaks. construct_symptoms [C, S] boolean."""
    drive = np.asarray(module_drive, dtype=float)
    weight = construct_induction_weight(induces_link, construct_symptoms, leak, weighting)  # [C, K]
    if drive.ndim != 2 or drive.shape[1] != weight.shape[1]:
        raise ValueError(f"module_drive must be [D, K] with K = {weight.shape[1]}; got {drive.shape}")
    return weight @ module_opposition(drive, opposition).T
