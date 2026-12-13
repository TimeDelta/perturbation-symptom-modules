"""Synthetic inputs for tests 2 and 3 of decision 9.162: a planted world, its readout, and guideline and trial rows
coded from its planted truth. Nothing here is evidence; it checks that the scoring of
mechanistic_pathway_learning/evaluation/guideline_distinctions.py and trial_item_effects.py recovers a planted truth
and scores shuffled inputs at chance. Every identifier is synthetic (SYN_...), and no real compound, guideline or
trial is named.

The world (planted_world). SyntheticWorldSettings.num_modules modules, each inducing a distinct random set of
symptoms_per_module of num_symptoms symptoms through a link of planted_link (background_link elsewhere), with a leak
per symptom; num_compounds compounds, compound c opposing module c mod K with own_drive, with probability
second_probability a second module with second_drive, and with probability raise_probability raising a third with
raise_drive, every drive jittered by drive_jitter. The planted readout is exactly these arrays (a ReliefReadout with
`synthetic` True).

The planted truth (planted_patient_relief) is computed apart from derived relief, as test 1's planted truth is: a
patient has some modules half active (logit 0) and every other at rest (the logit of off_activation); a compound adds
its drive to every module's logit; relief is the fall of the noisy-OR probability of each of a construct's symptoms,
averaged over the construct. Guideline tiers and trial item effects are coded from it, so a scorer reading the planted
readout recovers it through derived relief without reading the truth itself.

Readouts beside the planted one: noisy_readout (the planted drives and links with noise, a model that is partly right)
and unrelated_readout (another world's arrays under the same identifiers, a model that knows nothing of this one).

Guideline rows (synthetic_guideline_rows): presentation k is module k's symptom set and its patient has module k
half active; the treatments are every compound alone and SyntheticGuidelineSettings.group_treatments groups of two
compounds that oppose the same module. Each guideline covers a random subset of presentations and treatments and, in
each presentation it covers, ranks its treatments by the planted truth: against below against_below, the rest in
num_tiers tiers of near-equal size; the last first_choice_only guidelines code only their first tier and their
`against` rows.

Trial rows (synthetic_trial_rows): num_scales scales of items_per_scale items, each item one or two symptoms; each
compound has one or two analyses on a random scale against placebo or, with probability active_comparator_probability,
another compound; the population has every module half active; an item's effect is effect_scale times the planted
truth of the arm minus the comparator's, plus, against placebo, a common item effect every compound shares (drawn
once per scale and item, sd common_item_sd), plus noise (sd noise_sd), reported with a random sign convention.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.special import expit, logit

from mechanistic_pathway_learning.evaluation.treatment_differentiation import SYNTHETIC_SOURCE, ReliefReadout

WORLD_STREAM, NOISE_STREAM, UNRELATED_STREAM, GUIDELINE_STREAM, TRIAL_STREAM = 51_000, 52_000, 53_000, 54_000, 55_000


@dataclass(frozen=True)
class SyntheticWorldSettings:
    num_modules: int = 6
    num_symptoms: int = 18
    symptoms_per_module: int = 3
    num_compounds: int = 10
    planted_link: float = 0.9
    background_link: float = 0.02
    leak: float = 0.05
    off_activation: float = 0.05
    own_drive: float = -3.0
    second_drive: float = -1.0
    second_probability: float = 0.5
    raise_drive: float = 1.0
    raise_probability: float = 0.3
    drive_jitter: float = 0.1


@dataclass(frozen=True)
class SyntheticGuidelineSettings:
    num_guidelines: int = 3
    presentations_per_guideline: int = 4
    treatments_per_guideline: int = 7
    num_tiers: int = 3
    against_below: float = -0.02
    first_choice_only: int = 1
    group_treatments: int = 2


@dataclass(frozen=True)
class SyntheticTrialSettings:
    num_scales: int = 2
    items_per_scale: int = 8
    item_report_probability: float = 0.9
    active_comparator_probability: float = 0.2
    effect_scale: float = 10.0
    common_item_sd: float = 0.5
    noise_sd: float = 0.3


@dataclass
class PlantedWorld:
    seed: int
    settings: SyntheticWorldSettings
    readout: ReliefReadout
    placement: np.ndarray  # [K, S] bool: module k induces symptom s through planted_link


def compound_ids(settings: SyntheticWorldSettings) -> tuple[str, ...]:
    return tuple(f"SYN_C{c:02d}" for c in range(settings.num_compounds))


def symptom_ids(settings: SyntheticWorldSettings) -> tuple[str, ...]:
    return tuple(f"SYN_S{s:02d}" for s in range(settings.num_symptoms))


def world_arrays(generator: np.random.Generator, settings: SyntheticWorldSettings) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(placement [K, S], links [K, S], drive [D, K]) drawn as the module docstring says."""
    num_modules, num_symptoms = settings.num_modules, settings.num_symptoms
    if math.comb(num_symptoms, settings.symptoms_per_module) < num_modules:
        raise ValueError("too few distinct symptom sets for the modules")
    while True:
        placement = np.zeros((num_modules, num_symptoms), dtype=bool)
        for k in range(num_modules):
            placement[k, generator.choice(num_symptoms, size=settings.symptoms_per_module, replace=False)] = True
        if len({tuple(row) for row in placement}) == num_modules:
            break
    links = np.where(placement, settings.planted_link, settings.background_link)
    drive = np.zeros((settings.num_compounds, num_modules))
    for c in range(settings.num_compounds):
        own = c % num_modules
        drive[c, own] = settings.own_drive
        others = [k for k in range(num_modules) if k != own]
        second = int(generator.choice(others))
        if generator.random() < settings.second_probability:
            drive[c, second] = settings.second_drive
        if generator.random() < settings.raise_probability:
            drive[c, int(generator.choice([k for k in others if k != second]))] = settings.raise_drive
    drive += generator.normal(0.0, settings.drive_jitter, size=drive.shape)
    return placement, links, drive


def planted_world(seed: int, settings: SyntheticWorldSettings = SyntheticWorldSettings()) -> PlantedWorld:
    placement, links, drive = world_arrays(np.random.default_rng([seed, WORLD_STREAM]), settings)
    readout = ReliefReadout(compound_ids(settings), symptom_ids(settings), drive, links, np.full(settings.num_symptoms, settings.leak),
                            f"synthetic: the planted world of seed {seed}, no graph", "synthetic", True)
    return PlantedWorld(seed, settings, readout, placement)


def noisy_readout(world: PlantedWorld, drive_noise: float = 1.0, link_noise: float = 1.0) -> ReliefReadout:
    """The planted readout with N(0, drive_noise) added to every drive and N(0, link_noise) to every link's logit."""
    generator = np.random.default_rng([world.seed, NOISE_STREAM])
    readout = world.readout
    drive = readout.module_drive + generator.normal(0.0, drive_noise, size=readout.module_drive.shape)
    clipped = np.clip(readout.induces_link, 1e-6, 1 - 1e-6)
    links = expit(logit(clipped) + generator.normal(0.0, link_noise, size=clipped.shape))
    return ReliefReadout(readout.compound_ids, readout.symptom_ids, drive, links, readout.leak,
                         f"synthetic: the planted world of seed {world.seed} with noise (drive sd {drive_noise:g}, link-logit "
                         f"sd {link_noise:g}), no graph", "synthetic", True)


def unrelated_readout(world: PlantedWorld) -> ReliefReadout:
    """Another world's arrays under this world's identifiers: a model that knows nothing of this world."""
    _, links, drive = world_arrays(np.random.default_rng([world.seed, UNRELATED_STREAM]), world.settings)
    readout = world.readout
    return ReliefReadout(readout.compound_ids, readout.symptom_ids, drive, links, readout.leak,
                         f"synthetic: an unrelated world (stream of seed {world.seed}), no graph", "synthetic", True)


def planted_patient_relief(world: PlantedWorld, active: np.ndarray, constructs: np.ndarray) -> np.ndarray:
    """[C, D]: the planted truth. Patient c has modules active[c] [K] half active and the rest at rest; compound d adds
    its planted drive to every module's logit; relief is the fall of the planted noisy-OR probability of each symptom
    of constructs[c] [S], averaged over the construct."""
    readout, settings = world.readout, world.settings
    rest = logit(settings.off_activation)
    relief = np.zeros((len(constructs), readout.module_drive.shape[0]))
    for c, (modules_on, construct) in enumerate(zip(np.asarray(active, dtype=bool), np.asarray(constructs, dtype=bool))):
        patient = np.where(modules_on, 0.0, rest)
        before = 1 - (1 - readout.leak) * np.prod(1 - readout.induces_link * expit(patient)[:, None], axis=0)  # [S]
        after_activation = expit(patient[None, :] + readout.module_drive)  # [D, K]
        after = 1 - (1 - readout.leak)[None, :] * np.prod(1 - readout.induces_link[None] * after_activation[:, :, None], axis=1)
        relief[c] = (before[None, :] - after)[:, construct].mean(axis=1)
    return relief


def provenance(seed: int, what: str) -> dict:
    return {"source": SYNTHETIC_SOURCE, "locator": f"{what}, synthetic world of seed {seed}", "quote": "", "read_on": "",
            "read_by": "mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py", "saved_copy": "",
            "second_sources": "", "note": "synthetic: not evidence"}


# ---------------------------------------------------------------------------------------------------------------------
# Test 2: guideline rows
# ---------------------------------------------------------------------------------------------------------------------

def synthetic_treatments(world: PlantedWorld, settings: SyntheticGuidelineSettings) -> dict[str, tuple[str, ...]]:
    """{treatment id: its compounds}: every compound alone, and groups of two compounds that oppose the same module."""
    compounds = world.readout.compound_ids
    treatments = {f"SYN_T{c:02d}": (compound,) for c, compound in enumerate(compounds)}
    num_modules = world.settings.num_modules
    pairs = [(c, c + num_modules) for c in range(num_modules) if c + num_modules < len(compounds)]
    for g, (first, second) in enumerate(pairs[:settings.group_treatments]):
        treatments[f"SYN_TG{g}"] = (compounds[first], compounds[second])
    return treatments


def guideline_truth(world: PlantedWorld, treatments: dict[str, tuple[str, ...]]) -> np.ndarray:
    """[P, T]: the planted truth of presentation k (module k's symptoms, module k half active) by each treatment (its
    compounds' mean)."""
    num_modules = world.settings.num_modules
    by_compound = planted_patient_relief(world, np.eye(num_modules, dtype=bool), world.placement)
    column = {compound: i for i, compound in enumerate(world.readout.compound_ids)}
    return np.stack([by_compound[:, [column[c] for c in compounds]].mean(axis=1) for compounds in treatments.values()], axis=1)


def synthetic_guideline_rows(world: PlantedWorld, settings: SyntheticGuidelineSettings = SyntheticGuidelineSettings()) -> list[dict]:
    """Rows in the format of GUIDELINE_COLUMNS, coded from the planted truth (module docstring)."""
    generator = np.random.default_rng([world.seed, GUIDELINE_STREAM])
    treatments = synthetic_treatments(world, settings)
    names = list(treatments)
    truth = guideline_truth(world, treatments)
    symptoms = world.readout.symptom_ids
    rows = []
    for g in range(settings.num_guidelines):
        guideline = f"SYN_G{g}"
        first_choice_only = g >= settings.num_guidelines - settings.first_choice_only
        presentations = sorted(generator.choice(world.settings.num_modules, size=settings.presentations_per_guideline, replace=False))
        chosen = sorted(generator.choice(len(names), size=settings.treatments_per_guideline, replace=False))
        for p in presentations:
            order = sorted(chosen, key=lambda t: -truth[p, t])
            recommended = [t for t in order if truth[p, t] >= settings.against_below]
            for t in order:
                if truth[p, t] < settings.against_below:
                    direction, tier = "against", ""
                else:
                    direction, tier = "for", str(1 + (recommended.index(t) * settings.num_tiers) // len(recommended))
                    if first_choice_only and tier != "1":
                        continue
                rows.append({"guideline_id": guideline, "presentation_id": f"SYN_P{p}",
                             "presentation_as_written": f"synthetic presentation {p}",
                             "symptom_ids": ";".join(symptoms[s] for s in np.flatnonzero(world.placement[p])),
                             "treatment_id": names[t], "treatment_as_written": f"synthetic treatment {names[t]}",
                             "compound_ids": ";".join(treatments[names[t]]), "direction": direction, "tier": tier,
                             **provenance(world.seed, f"synthetic guideline {guideline}")})
    return rows


# ---------------------------------------------------------------------------------------------------------------------
# Test 3: trial rows
# ---------------------------------------------------------------------------------------------------------------------

def synthetic_trial_rows(world: PlantedWorld, settings: SyntheticTrialSettings = SyntheticTrialSettings()) -> list[dict]:
    """Rows in the format of TRIAL_ITEM_COLUMNS, coded from the planted truth (module docstring)."""
    generator = np.random.default_rng([world.seed, TRIAL_STREAM])
    num_symptoms, num_modules = world.settings.num_symptoms, world.settings.num_modules
    symptoms, compounds = world.readout.symptom_ids, world.readout.compound_ids
    scales = []
    for s in range(settings.num_scales):
        items = set()
        while len(items) < settings.items_per_scale:
            items.add(tuple(sorted(generator.choice(num_symptoms, size=int(generator.integers(1, 3)), replace=False))))
        items = sorted(items)
        constructs = np.zeros((len(items), num_symptoms), dtype=bool)
        for i, item in enumerate(items):
            constructs[i, list(item)] = True
        truth = planted_patient_relief(world, np.ones((len(items), num_modules), dtype=bool), constructs)  # [I, D]
        common = generator.normal(0.0, settings.common_item_sd, size=len(items))
        scales.append((f"SYN_SCALE_{chr(ord('A') + s)}", items, truth, common))
    rows = []
    analysis = 0
    for c, compound in enumerate(compounds):
        for _ in range(int(generator.integers(1, 3))):
            name, items, truth, common = scales[int(generator.integers(len(scales)))]
            comparator = None
            if generator.random() < settings.active_comparator_probability:
                comparator = int(generator.choice([d for d in range(len(compounds)) if d != c]))
            reported = [i for i in range(len(items)) if generator.random() < settings.item_report_probability]
            if len(reported) < 3:
                reported = list(range(len(items)))
            convention = "positive" if generator.random() < 0.5 else "negative"
            for i in reported:
                improvement = settings.effect_scale * (truth[i, c] - (truth[i, comparator] if comparator is not None else 0.0))
                if comparator is None:
                    improvement += common[i]
                improvement += generator.normal(0.0, settings.noise_sd)
                effect = improvement if convention == "positive" else -improvement
                rows.append({"analysis_id": f"SYN_A{analysis:02d}", "trial_id": f"SYN_TRIAL_{analysis:02d}",
                             "compound_id": compound, "arm_as_written": f"synthetic arm {compound}",
                             "comparator": "placebo" if comparator is None else compounds[comparator],
                             "comparator_as_written": "synthetic placebo" if comparator is None else f"synthetic arm {compounds[comparator]}",
                             "timepoint": "synthetic end point", "scale": name, "item": f"item {i + 1}",
                             "symptom_ids": ";".join(symptoms[s] for s in items[i]), "effect": f"{effect:.6g}",
                             "effect_measure": "mean_difference", "improvement_is": convention,
                             "standard_error": f"{settings.noise_sd:g}", "n_arm": "", "n_comparator": "",
                             **provenance(world.seed, f"synthetic trial analysis SYN_A{analysis:02d}")})
            analysis += 1
    return rows
