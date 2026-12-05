"""Probe 2 of the reading of test 1 of decision 9.162 (5 December 2026): the check's worlds rebuilt from their seeds
with the script's own functions (imported unchanged), and the derivation read under variations the page does not run.
Synthetic worlds only; nothing here is measured on v5 or any release of the project's graph.

Per world (seed, kappa; 1000 training and 1000 test perturbations, 600 nodes, 300 head epochs, as the page's run):
  standard   the page's own measures, recomputed (checked against the page's JSON by probe_tables.py for seeds 0-4).
  scale      reliever doses beside the training sources' sizes, nodes reached, the planted drive matrix off its
             diagonal, how often a training row has a planted value at or below minus the half-way value.
  drives     the fitted heads' drive of each own reliever on the modules; the negative control's planted drives.
  broken     deliberately wrong derivations (the sign of the opposition flipped; the sign ignored; the links' module
             rows permuted; the links ignored), on both reliever sets: what the two reliever sets can and cannot catch.
  inducers   the relievers' sources with the sign reversed (aligned with the members: compounds that raise the module).
  doses      the relievers at other doses: every dose times 0.1, 10, 100, 1000; unit size 1.0 (the size of a training
             source); and each reliever's matched dose times a factor drawn log-uniformly from [0.1, 10] or [0.01, 100].
             Under unmatched doses "own first" is not the truth by construction, so beside the own rank the mean over
             classes of the Spearman correlation with the planted truth (planted_patient) is given.
  constructs the constructs changed: one of the module's three symptoms dropped; one symptom the module does not
             induce added.
  upstream   relievers whose sources are not members: three nodes outside every planted module, each adjacent to a
             member of module k, signed so that each alone lowers module k's planted value, at the matched dose.
  baseline   a reading with no modules: relief[c, d] = -sum over training rows p of cosine(x_d, x_p) * (the row's
             mean label over the construct, centred), the training perturbations whose field the compound's resembles.
  weights    how concentrated each weighting is over modules (participation ratio of w[c, :]).

Run from the repository root:
  PYTHONPATH=. python docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05/world_probe.py
Writes world_probe.json beside this file (and, while running, one file per world under world_probe_runs/, which the
record does not keep). One departure from the script: where its calibrated_dose refuses a reliever's pattern, the
pattern is redrawn from the same stream and the redraw counted (see probe())."""
from __future__ import annotations

import json
import multiprocessing
import sys
import time
from pathlib import Path

import numpy as np
import torch
from scipy.special import expit
from scipy.stats import spearmanr

from experiments.run_planted_growth_check import PlantSettings, grow_every_arm, module_signed_mean, scored_head
from experiments.run_planted_module_readout_test import WorldSettings
from experiments.run_planted_treatment_differentiation import (
    GROWTH_ARM, NEGATIVE_RELIEVER_STREAM, READINGS, RELIEVER_STREAM, TreatmentSettings, calibrated_dose, compound_field,
    differentiation, head_drive, noisy_or, opposing_pattern, planted_drive, planted_value_of, reading_key,
    treatment_world, unshared_members)
from mechanistic_pathway_learning.models.derived_relief import construct_induction_weight, derived_relief

HERE = Path(__file__).parent
PROBE_STREAM = 91_000


def patient_relief(world, drive, links, leak, constructs):
    """planted_patient_relief of the script with the constructs passed in (the script reads world.placement)."""
    num_modules = len(world.planted_scale)
    relief = np.zeros((num_modules, drive.shape[0]))
    for k in range(num_modules):
        logit = np.full(num_modules, world.planted_bias)
        logit[k] = 0.0
        before = noisy_or(expit(logit)[None, :], links, leak)
        after = noisy_or(expit(logit[None, :] + drive), links, leak)
        relief[k] = (before - after)[:, constructs[k]].mean(axis=1)
    return relief


def summary(relief, generator):
    record = differentiation(relief, generator, 2000)
    return {"mean_rank": record["mean_rank"], "ranked_first": record["ranked_first"], "p": record["p_assignment"],
            "own_rank": record["own_rank"]}


def agreement(relief, truth):
    """Mean over classes of the Spearman correlation, over relievers, of a relief row with the planted truth's row."""
    values = []
    for row, truth_row in zip(relief, truth):
        if np.ptp(row) > 0 and np.ptp(truth_row) > 0:
            values.append(spearmanr(row, truth_row).statistic)
    return float(np.mean(values)) if values else None


def top_agreement(relief, truth):
    """Share of classes whose highest-relief reliever is the planted truth's highest."""
    return float(np.mean(np.argmax(relief, axis=1) == np.argmax(truth, axis=1)))


def run(job):
    from threadpoolctl import threadpool_limits
    torch.set_num_threads(1)
    with threadpool_limits(1):
        return probe(*job)


def probe(seed, kappa):
    started = time.time()
    world_settings, plant_settings, settings = WorldSettings(), PlantSettings(), TreatmentSettings()
    num_training = 1000
    world = treatment_world(seed, kappa, num_training, world_settings, plant_settings, settings)
    base, growth = world.base, world.base.growth
    constructs = world.placement
    num_modules, num_symptoms = constructs.shape
    num_nodes = base.scaled_response.shape[1]
    generator = np.random.default_rng([seed, PROBE_STREAM])
    dummy = np.random.default_rng(0)  # the exact null needs no draws at 8 classes
    planted_links = world_settings.planted_link * constructs.astype(float)
    planted_leak = np.full(num_symptoms, world_settings.planted_leak)

    # the script's one_module_relievers and every_module_relievers, with one change: where calibrated_dose refuses a
    # pattern (the script stops there; it happens on seeds outside 0-4), the pattern is redrawn from the same stream
    # and the redraw counted. With no refusal the relievers are the script's (probe_tables.py checks seeds 0-4).
    redraws = {"one_module_each": 0, "every_module_equally": 0}

    def dosed_pattern(k, members, signs, stream, name):
        for _ in range(50):
            pattern = opposing_pattern(members, signs, settings.reliever_sources, stream, num_nodes)
            try:
                return calibrated_dose(world, k, pattern) * pattern
            except RuntimeError:
                redraws[name] += 1
        raise RuntimeError(f"no pattern of module {k} could be calibrated in 50 draws")

    stream = np.random.default_rng([seed, RELIEVER_STREAM])
    relievers = np.stack([dosed_pattern(k, members, signs, stream, "one_module_each")
                          for k, (members, signs) in enumerate(unshared_members(world))])
    stream = np.random.default_rng([seed, NEGATIVE_RELIEVER_STREAM])
    control = []
    for _ in range(num_modules):
        reliever = np.zeros(num_nodes)
        for k, (members, signs) in enumerate(unshared_members(world)):
            reliever += dosed_pattern(k, members, signs, stream, "every_module_equally")
        control.append(reliever)
    control = np.stack(control)

    # the module sets and their heads, as run_world builds them
    grown, _ = grow_every_arm(growth, [GROWTH_ARM[0]], [GROWTH_ARM[1]], (GROWTH_ARM[2],), plant_settings)
    grown_modules, _ = grown[GROWTH_ARM]
    module_sets = {"true_modules": (growth.planted_members, growth.planted_signs),
                   "grown": ([np.asarray(m.members, dtype=int) for m in grown_modules],
                             [np.asarray(m.signs, dtype=int) for m in grown_modules])}
    heads = {}
    for arm, (members, signs) in module_sets.items():
        values = module_signed_mean(base.scaled_response, base.reached, members, signs)
        head, _, aurocs = scored_head(values, base, plant_settings)
        with torch.no_grad():
            links = torch.sigmoid(head.link_logit).double().numpy()
            leak = torch.sigmoid(head.leak_logit).double().numpy()
        heads[arm] = (head, values[:num_training], members, signs, links, leak)

    def drives_of(sources):
        """arm -> drive [D, K] for compounds with sources [D, N]; and the planted drive."""
        _, scaled, reached = compound_field(world, sources)
        result = {"planted": planted_drive(world, scaled, reached)}
        for arm, (head, training_values, members, signs, _, _) in heads.items():
            result[arm] = head_drive(head, training_values, module_signed_mean(scaled, reached, members, signs))
        return result, scaled, reached

    def links_of(arm):
        return (planted_links, planted_leak) if arm == "planted" else heads[arm][4:6]

    def every_reading(drives, use_constructs=constructs, truth=None):
        out = {}
        for arm in ("planted", "true_modules", "grown"):
            links, leak = links_of(arm)
            out[arm] = {}
            for reading in READINGS:
                relief = derived_relief(drives[arm], links, use_constructs, leak, *reading)
                record = summary(relief, dummy)
                if truth is not None:
                    record["spearman_with_truth"] = agreement(relief, truth)
                    record["top_agrees_with_truth"] = top_agreement(relief, truth)
                out[arm][reading_key(reading)] = record
        return out

    result = {"seed": seed, "kappa": kappa, "patterns_redrawn_after_a_refused_calibration": redraws}

    # ---- standard
    drives, scaled, reached = drives_of(relievers)
    control_drives, control_scaled, control_reached = drives_of(control)
    truth = patient_relief(world, drives["planted"], planted_links, world_settings.planted_leak, constructs)
    control_truth = patient_relief(world, control_drives["planted"], planted_links, world_settings.planted_leak, constructs)
    result["standard"] = {"one_module_each": every_reading(drives, truth=truth),
                          "every_module_equally": every_reading(control_drives, truth=control_truth),
                          "truth": {"one_module_each": summary(truth, dummy), "every_module_equally": summary(control_truth, dummy)}}

    # ---- scale
    training_sizes = []
    source_rows = base.training_sources
    training_reached = base.reached[:num_training].sum(axis=1)
    doses = np.abs(relievers).max(axis=1)
    planted_values = module_signed_mean(base.scaled_response, base.reached, growth.planted_members, growth.planted_signs)
    own = np.diag(drives["planted"])
    off = drives["planted"][~np.eye(num_modules, dtype=bool)]
    result["scale"] = {
        "reliever_dose": doses.tolist(),
        "training_source_size_note": "lognormal(0, 0.5): median 1, 5th to 95th percentile 0.44 to 2.28 (second_world)",
        "nodes_reached_by_a_reliever": reached.sum(axis=1).tolist(),
        "nodes_reached_by_a_training_perturbation_median": float(np.median(training_reached)),
        "reliever_largest_abs_x": np.abs(scaled).max(axis=1).tolist(),
        "training_largest_abs_x_median": float(np.median(np.abs(base.scaled_response[:num_training]).max(axis=1))),
        "planted_own_drive": own.tolist(),
        "planted_off_diagonal_drive_abs_median": float(np.median(np.abs(off))),
        "planted_off_diagonal_drive_abs_max": float(np.abs(off).max()),
        "planted_off_diagonal_drive_min": float(off.min()), "planted_off_diagonal_drive_max": float(off.max()),
        "share_of_training_rows_at_or_below_minus_half_way": (planted_values[:num_training] <= -world.planted_half_way[None, :]).mean(axis=0).tolist(),
        "share_of_training_rows_at_or_above_half_way": (planted_values[:num_training] >= world.planted_half_way[None, :]).mean(axis=0).tolist(),
        "planted_half_way": world.planted_half_way.tolist(),
        "source_rows": int(len(source_rows)),
    }
    del training_sizes

    # ---- drives
    true_head = heads["true_modules"][0]
    true_scale = true_head.activation_scale.detach().double().numpy()
    grown_drive = drives["grown"]
    grown_head = heads["grown"][0]
    result["drives"] = {
        "true_modules_own_drive": np.diag(drives["true_modules"]).tolist(),
        "true_modules_scale": true_scale.tolist(),
        "true_modules_off_diagonal_abs_max": float(np.abs(drives["true_modules"][~np.eye(num_modules, dtype=bool)]).max()),
        "grown_modules": int(grown_drive.shape[1]),
        "grown_scale_negative": int((grown_head.activation_scale.detach().numpy() < 0).sum()),
        "grown_modules_driven_per_reliever": (np.abs(grown_drive) > 0.1).sum(axis=1).tolist(),
        "grown_modules_strongly_opposed_per_reliever": (grown_drive < -5).sum(axis=1).tolist(),
        "grown_modules_strongly_raised_per_reliever": (grown_drive > 5).sum(axis=1).tolist(),
        "grown_largest_opposition_per_reliever": (-grown_drive.min(axis=1)).tolist(),
        "control_planted_drive_min": float(control_drives["planted"].min()),
        "control_planted_drive_max": float(control_drives["planted"].max()),
        "control_planted_drive_sd_within_reliever": float(control_drives["planted"].std(axis=1).mean()),
    }

    # ---- broken derivations, primary reading (joint, activation_fall) unless the break replaces a part
    def broken(drive_set, arm, kind):
        links, leak = links_of(arm)
        drive = drive_set[arm]
        if kind == "sign_flipped":
            return derived_relief(-drive, links, constructs, leak)
        if kind == "sign_ignored":
            return derived_relief(-np.abs(drive), links, constructs, leak)
        if kind == "links_permuted_over_modules":
            order = np.random.default_rng([seed, PROBE_STREAM, 1]).permutation(links.shape[0])
            return derived_relief(drive, links[order], constructs, leak)
        if kind == "links_ignored":
            return np.tile((0.5 - expit(drive)).sum(axis=1)[None, :], (num_modules, 1))
        raise ValueError(kind)

    result["broken"] = {kind: {name: {arm: summary(broken(drive_set, arm, kind), dummy) for arm in ("planted", "true_modules", "grown")}
                               for name, drive_set in (("one_module_each", drives), ("every_module_equally", control_drives))}
                        for kind in ("sign_flipped", "sign_ignored", "links_permuted_over_modules", "links_ignored")}

    # ---- inducers: the same sources, the sign aligned with the members
    inducer_drives, _, _ = drives_of(-relievers)
    inducer_truth = patient_relief(world, inducer_drives["planted"], planted_links, world_settings.planted_leak, constructs)
    result["inducers"] = {"truth": summary(inducer_truth, dummy), "arms": every_reading(inducer_drives, truth=inducer_truth),
                          "planted_own_drive": np.diag(inducer_drives["planted"]).tolist()}

    # ---- doses
    dose_sets = {f"all_times_{factor:g}": factor * relievers for factor in (0.1, 10.0, 100.0, 1000.0)}
    dose_sets["unit_size_1"] = np.sign(relievers)
    for label, span in (("random_factor_0.1_to_10", 1.0), ("random_factor_0.01_to_100", 2.0)):
        factors = 10.0 ** np.random.default_rng([seed, PROBE_STREAM, 2]).uniform(-span, span, size=num_modules)
        dose_sets[label] = factors[:, None] * relievers
    result["doses"] = {}
    for label, sources in dose_sets.items():
        dose_drives, _, dose_reached = drives_of(sources)
        dose_truth = patient_relief(world, dose_drives["planted"], planted_links, world_settings.planted_leak, constructs)
        result["doses"][label] = {
            "truth": summary(dose_truth, dummy), "arms": every_reading(dose_drives, truth=dose_truth),
            "planted_own_drive_min": float(np.diag(dose_drives["planted"]).min()),
            "planted_own_drive_max": float(np.diag(dose_drives["planted"]).max()),
            "nodes_reached_median": float(np.median(dose_reached.sum(axis=1)))}

    # ---- constructs
    dropped, added = constructs.copy(), constructs.copy()
    for k in range(num_modules):
        dropped[k, generator.choice(np.flatnonzero(constructs[k]))] = False
        added[k, generator.choice(np.flatnonzero(~constructs[k]))] = True
    result["constructs"] = {}
    for label, variant in (("one_symptom_dropped", dropped), ("one_foreign_symptom_added", added)):
        variant_truth = patient_relief(world, drives["planted"], planted_links, world_settings.planted_leak, variant)
        result["constructs"][label] = {"truth": summary(variant_truth, dummy),
                                       "arms": every_reading(drives, use_constructs=variant, truth=variant_truth),
                                       "distinct_constructs": len({tuple(row) for row in variant})}

    # ---- upstream relievers: sources outside every planted module, adjacent to a member
    in_a_module = np.zeros(num_nodes, dtype=bool)
    for module in growth.planted_members:
        in_a_module[module] = True
    upstream, refused = [], []
    for k, (members, _) in enumerate(unshared_members(world)):
        neighbours = np.unique(np.concatenate([growth.neighbours[m] for m in growth.planted_members[k]]))
        neighbours = neighbours[~in_a_module[neighbours]]
        pattern = np.zeros(num_nodes)
        order = generator.permutation(neighbours)
        chosen = 0
        for node in order:
            unit = np.zeros(num_nodes)
            unit[node] = 1.0
            value = planted_value_of(world, k, 1e-3 * unit[None])[0]
            if value != 0:
                pattern[node] = -np.sign(value)
                chosen += 1
            if chosen == settings.reliever_sources:
                break
        try:
            if chosen < settings.reliever_sources:
                raise RuntimeError("too few neighbours outside the planted modules")
            upstream.append(calibrated_dose(world, k, pattern) * pattern)
        except RuntimeError as error:
            refused.append({"module": k, "reason": str(error)})
            upstream.append(np.zeros(num_nodes))
    upstream = np.stack(upstream)
    if refused:
        result["upstream"] = {"refused": refused}
    else:
        upstream_drives, _, upstream_reached = drives_of(upstream)
        upstream_truth = patient_relief(world, upstream_drives["planted"], planted_links, world_settings.planted_leak, constructs)
        result["upstream"] = {"truth": summary(upstream_truth, dummy), "arms": every_reading(upstream_drives, truth=upstream_truth),
                              "dose": np.abs(upstream).max(axis=1).tolist(),
                              "planted_own_drive": np.diag(upstream_drives["planted"]).tolist(),
                              "planted_off_diagonal_drive_abs_max": float(np.abs(upstream_drives["planted"][~np.eye(num_modules, dtype=bool)]).max()),
                              "nodes_reached_median": float(np.median(upstream_reached.sum(axis=1)))}

    # ---- a reading with no modules
    training_x = base.scaled_response[:num_training]
    training_labels = base.labels[:num_training]
    centred = training_labels - training_labels.mean(axis=0, keepdims=True)
    construct_score = centred @ (constructs / constructs.sum(axis=1, keepdims=True)).T  # [P, C]
    norms = np.linalg.norm(training_x, axis=1)

    def baseline(compound_scaled):
        cosine = (compound_scaled @ training_x.T) / (np.linalg.norm(compound_scaled, axis=1)[:, None] * norms[None, :] + 1e-300)
        return -(cosine @ construct_score).T  # [C, D]

    result["baseline"] = {"one_module_each": summary(baseline(scaled), dummy),
                          "every_module_equally": summary(baseline(control_scaled), dummy),
                          "inducers": summary(baseline(compound_field(world, -relievers)[1]), dummy)}
    if not refused:
        result["baseline"]["upstream"] = summary(baseline(compound_field(world, upstream)[1]), dummy)

    # ---- how concentrated the weights are
    result["weights"] = {}
    for arm in ("true_modules", "grown"):
        links, leak = links_of(arm)
        entry = {}
        for weighting in ("joint", "mean_link"):
            weight = construct_induction_weight(links, constructs, leak, weighting)
            ratio = weight.sum(axis=1) ** 2 / np.maximum((weight ** 2).sum(axis=1), 1e-300)
            entry[weighting] = {"participation_ratio_per_class": ratio.tolist(),
                                "largest_weight_per_class": weight.max(axis=1).tolist(),
                                "top_share_per_class": (weight.max(axis=1) / np.maximum(weight.sum(axis=1), 1e-300)).tolist()}
        entry["links_above_half"] = int((links > 0.5).sum())
        entry["leak_min"], entry["leak_max"] = float(leak.min()), float(leak.max())
        result["weights"][arm] = entry
    result["seconds"] = time.time() - started
    return result


if __name__ == "__main__":
    # one file per world under world_probe_runs/, written as each world ends, so that a stopped run loses nothing;
    # a world whose file exists is not rerun. world_probe.json is every world's file together.
    seeds = [int(value) for value in sys.argv[1:]] or list(range(10))
    folder = HERE / "world_probe_runs"
    folder.mkdir(exist_ok=True)

    def path_of(seed, kappa):
        return folder / f"seed_{seed}_kappa_{kappa:g}.json"

    jobs = [(seed, kappa) for seed in seeds for kappa in (1.0, 4.0) if not path_of(seed, kappa).exists()]
    started = time.time()
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        for record in pool.imap_unordered(run, jobs):
            path_of(record["seed"], record["kappa"]).write_text(json.dumps(record, indent=1) + "\n")
            print(record["seed"], record["kappa"], f"{record['seconds']:.0f} s, {time.time() - started:.0f} s elapsed", flush=True)
    results = [json.loads(path.read_text()) for path in sorted(folder.glob("seed_*_kappa_*.json"))]
    results.sort(key=lambda record: (record["kappa"], record["seed"]))
    (HERE / "world_probe.json").write_text(json.dumps({
        "measured_on": "synthetic worlds built by experiments/run_planted_treatment_differentiation.py; nothing on v5",
        "date": "2026-12-05", "seeds": sorted({record["seed"] for record in results}), "runs": results}, indent=1) + "\n")
