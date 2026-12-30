"""Score the lockbox once: the confirmatory test of docs/preregistration.md (specification of 8 October 2026).

Inputs, all trained on the development set and scored on configs/lockbox_v2.json (the user's decision of 8 October 2026):
- the tested model of the second confirmatory family (confirmatory_v2_*), read from the `chosen` key of
  configs/head_choice.json unless --models names others: one model, the noisy-OR configuration of the linear-response
  encoder (registered rule tested_models). That record was written on 15 October 2026 from the owner's decision, not
  by experiments/choose_heads.py, which was not run and stays as a record (until 15 October 2026 one head per encoder
  was to be chosen on the development set by that script). Its `robustness` key holds the message-passing encoder
  (decision 9.77, registered rule robustness_models), which is scored by naming it to --models in a run declared
  outside the tested family. Each model is run (run_main_model_batch.py --lockbox ... --score-lockbox) with five seeds
  and, per seed, a run on the real labels (lockbox_seed<k>), one on labels permuted within degree strata (lockbox_seed<k>_permuted)
  and one on a degree-preserving rewiring of the graph (lockbox_seed<k>_rewired); a run counts only if it was refitted
  after early stopping with the large leakage groups in training (amendments of 8 October 2026), its predictions are
  finite, one row per lockbox perturbation and one column per symptom, its recorded arguments are those of its
  configuration, its graph, evidence, descriptor and cell-class files are the ones scored, and a permuted run used the
  permutation this script draws for its seed;
- the baselines of run_baselines.py --lockbox ... --score-lockbox --seed <k> for the same seeds (the seed sets the label
  permutation, which the trainer and the baselines draw identically, and the TransE initialisation).

Readings, each the seed mean of a model's score minus the score of the best baseline on the same lockbox rows:
- macro AUPRC over the symptoms with five or more kept positives in the lockbox (fixed in the lockbox file);
- micro AUPRC over every scored symptom (five or more kept positives in the whole data);
- both again after ranking every score inside degree strata (degree_strata over all perturbations), which gives no
  credit for ordering perturbations by degree;
- the permuted-label difference in differences: (model minus baseline on the real labels) minus (model minus the same
  baseline, both trained and scored on the permuted labels);
- the rewiring difference: the model on the real graph minus the same model on its rewired graph (real labels).
The best baseline is chosen per reading by its seed-mean score on the lockbox, without reference to any model.

Inference: a paired bootstrap over the lockbox's leakage groups (--bootstrap-unit group, the user's decision of 8 October
2026: whole groups are drawn with replacement, the same resampled rows for every model, seed, baseline and labelling),
one-sided p = (1 + #{resampled difference <= 0}) / (F + 1), where F is the number of resamples whose difference
is finite, which is B unless a resample left a reading undefined (no positive or no negative among its labelled
rows). This line read "(B + 1)" until 26 December 2026, which is the same number only when every resample is
finite. The bootstrap over single perturbations, which understates
the variance when perturbations of one group co-vary, is reported beside it as a sensitivity reading.
It resamples two levels (--bootstrap-level seed_and_row, the registered rule bootstrap_level): with the groups it draws
as many composite seed positions as there are seeds, with replacement, reusing the per-seed predictions with no
retraining, so the interval and the p-value carry the variance across seeds and the point estimate stays the plain mean
over the seeds. Closed decision 9.38 and docs/preregistration.md of 15 October 2026 registered this; the scorer
resampled rows alone until 24 December 2026, while line 221 of the same document read "the seeds are averaged, not
resampled, so seed variance is not in it". The disagreement was found on 28 November 2026
(docs/drafts/code_review_findings_for_the_owner_2026-11-28.md section 4) and settled by the owner on 24 December 2026
("Do both: resample them and add the divisors"), before the draw of decision 1.1, so no measurement changed. --bootstrap-level row
reproduces the earlier reading and is not the registered rule. The output and the markdown both state which level
produced the interval, because it decides it. Two hypotheses per model:
- H1 (prediction): the macro, micro and both within-strata readings exceed zero, and the macro and the micro difference
  each reach their floor (minus infinity under the registered --floor-rule none, so only the sign conditions remain).
  Intersection-union test: p(H1) is the largest of the four p-values.
- H2 (graph content): H1 and both rewiring readings exceed zero; p(H2) = max(p(H1), the two rewiring p-values).
The two permutation readings are secondary (the user's decision of 8 October 2026): reported with their intervals and
p-values, outside both hypotheses.
Each model is tested on its own at one-sided --alpha (the user's decision of 8 October 2026: every model is a
candidate with the full level): H1 first and, only if H1 is confirmed, its second-stage family by Holm at the same
level (amendment item 18 as amended by item 67 of 30 December 2026). **Since item 67 the family is H2 alone and H2
faces the full level**, which is the path this scorer already took when no --pathway-test file was given; H1 then H2
is a fixed sequence of two hypotheses, each read at --alpha and the second only if the first passes, so the
familywise level is --alpha. P1, the pathway test, left the family when the owner ruled it a secondary descriptive
reading, and is read and reported with its minimum detectable enrichment beside it rather than at a level. What
every run before 30 December 2026 did: the family was H2 and P1, read from --pathway-test, and under Holm the
smaller of the two p-values faced alpha / 2 and the larger alpha once the smaller was rejected, so H2 needed p at or
below 0.025 unless P1 cleared 0.025 first (0.0125 until the alpha amendment of 22 October 2026); P1 was claimed only
behind its stability and faithfulness gates G1 and G2 (docs/records/2026-10/pathway_test_options.md), a conjunction
on that claim that changed no level. With a missing or refused run the scorer stops before writing anything, so the run can be
resumed; with --allow-incomplete it scores and that model is not confirmed. No correction is made across the models,
so with more than one tested model the chance that at least one is confirmed by luck is above --alpha: at most
models x alpha whatever their dependence (1 - (1 - alpha)^models if they were independent); the output states this
beside the results. From 22 October 2026 one model is tested (registered rule tested_models, decision 9.77), so there
is no across-model multiplicity left to correct and the familywise level is --alpha itself, which is why --alpha
returned to 0.05 (decision 9.78).
Floors (--floor-rule): the registered rule is none (the owner, 15 October 2026: "no floor. paired interval";
configs/registered_rules.json, floor_rule), so no magnitude bar applies and the decision rests on the paired interval.
The two earlier rules are kept so an earlier reading can be reproduced (model_floors). half_width_plus_margin (the user's
decision of 8 October 2026, superseded) computes the floor in the scoring itself, for each model and for the macro and
the micro reading, as the half-width of that difference's 95 percent interval under the deciding bootstrap plus
--floor-margin (0.005), so a difference reaching its floor lies 0.005 above what the lockbox resolves for that
comparison. fixed (superseded) uses --minimum-macro-difference and --minimum-micro-difference instead (0.032 and
0.043, the half-widths projected from lockbox-like development pseudo-lockboxes plus 0.005, which the head choice uses
and the output reports beside the realised floors; docs/preregistration.md).

The lockbox is scored once. A SCORED marker records when; a second scoring needs --rescore and is listed in the output.

Usage:
  python experiments/score_confirmatory.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data, read_lockbox
from mechanistic_pathway_learning.evaluation.negative_controls import degree_stratified_row_permutation
from mechanistic_pathway_learning.evaluation.ranking_and_calibration_metrics import degree_strata, rank_normalise_within_groups
from run_main_model import RESUME_CONTROL_ARGUMENTS, array_sha256, build_argument_parser, resolve_registered_defaults
from run_main_model_batch import CONFIGURATIONS

BASELINES = ("popularity", "degree_popularity", "type_popularity", "type_degree_popularity",
             "random_walk_with_restart", "knowledge_graph_embedding_transe", "study_volume_popularity")  # the seventh
# is the study-volume control, the user's ruling of 16 December 2026: H1 reads the model against the best of this set,
# so a model has to beat what item 38(g)'s endpoint counts alone can do
VARIANT_SUFFIXES = {"real": "", "permuted": "_permuted", "rewired": "_rewired"}
MINIMUM_POSITIVES_TO_SCORE = 5
H1_READINGS = ("macro", "micro", "macro_within_degree_strata", "micro_within_degree_strata")
H2_EXTRA_READINGS = ("macro_rewiring", "micro_rewiring")
SECONDARY_READINGS = ("macro_permutation", "micro_permutation")
ALL_READINGS = H1_READINGS + H2_EXTRA_READINGS + SECONDARY_READINGS


def average_precision(scores: np.ndarray, labels: np.ndarray) -> float:
    """sklearn.metrics.average_precision_score for one ranking (thresholds at the distinct scores), without its overhead."""
    if labels.size == 0:
        return float("nan")
    order = np.argsort(-scores, kind="mergesort")
    sorted_scores, sorted_labels = scores[order], labels[order]
    threshold_positions = np.r_[np.flatnonzero(np.diff(sorted_scores)), sorted_labels.size - 1]
    true_positives = np.cumsum(sorted_labels)[threshold_positions]
    if true_positives[-1] == 0 or true_positives[-1] == sorted_labels.size:
        return float("nan")
    precision = true_positives / (threshold_positions + 1)
    recall = true_positives / true_positives[-1]
    return float(np.sum(np.diff(np.r_[0.0, recall]) * precision))


def macro_auprc(predictions: np.ndarray, outcomes: np.ndarray, mask: np.ndarray, columns: list[int]) -> float:
    """Mean over columns of the AUPRC over labelled rows; a column with no positive or no negative in the rows is skipped."""
    values = []
    for column in columns:
        labelled = mask[:, column]
        value = average_precision(predictions[labelled, column], outcomes[labelled, column])
        if not np.isnan(value):
            values.append(value)
    return float(np.mean(values)) if values else float("nan")


def micro_auprc(predictions: np.ndarray, outcomes: np.ndarray, mask: np.ndarray, columns: list[int]) -> float:
    labelled = mask[:, columns]
    return average_precision(predictions[:, columns][labelled], outcomes[:, columns][labelled])


def holm_rejections(p_value_of_hypothesis: dict[str, float], alpha: float) -> dict[str, dict]:
    """Holm's step-down procedure over one family (Holm, Scandinavian Journal of Statistics 6, 65, 1979): the p-values are
    ordered upwards and the i-th of m is tested at alpha / (m - i), 0-based, so the smallest faces alpha / m and the
    largest alpha; the first failure stops the procedure and every larger p-value stays unrejected. The level of the
    family is alpha whatever the dependence between its hypotheses. Each entry carries the level the hypothesis faced,
    so the report can say why a hypothesis with a small p-value was not rejected."""
    ordered = sorted(p_value_of_hypothesis.items(), key=lambda item: item[1])
    family_size, still_rejecting, rejections = len(ordered), True, {}
    for position, (hypothesis, p_value) in enumerate(ordered):
        level = alpha / (family_size - position)
        still_rejecting = still_rejecting and p_value <= level
        rejections[hypothesis] = {"rejected": still_rejecting, "level": level, "p_one_sided": p_value}
    return rejections


def confirmatory_decisions(complete: bool, p_h1: float, p_h2: float, meets_minimum_differences: bool, alpha: float,
                           p_p1: float | None = None, pathway_gates_passed: bool = False) -> dict:
    """H1 first and, only once it is confirmed, H2 and P1 together by Holm at the same alpha (amendment item 18; the
    user, 12 October 2026, on the three ways set out in docs/records/2026-10/pathway_test_options.md: "Accepted"). The chance of a false
    claim stays at most alpha for the model: the first stage is a single test at alpha and the second is a Holm family
    whose level is alpha, entered only when the first rejects.

    With two hypotheses in the second stage H2 needs p at or below alpha / 2 unless P1's p-value is the smaller one and
    clears alpha / 2 itself, which is what item 18 states. P1 carries two preconditions besides its p-value, the
    stability gate G1 and the faithfulness gate G2 of docs/records/2026-10/pathway_test_options.md; they are a conjunction on the P1
    claim alone, so they can only lower the chance of claiming and do not change the level.

    p_p1 None means no pathway test was scored, so the second-stage family is H2 alone and H2 faces the full alpha.
    The output records the family, because which it was decides the level H2 faced."""
    h1_confirmed = bool(complete and meets_minimum_differences and p_h1 <= alpha)
    second_stage = {"H2": p_h2} if p_p1 is None else {"H2": p_h2, "P1": p_p1}
    rejections = holm_rejections(second_stage, alpha) if h1_confirmed else {
        hypothesis: {"rejected": False, "level": alpha / len(second_stage), "p_one_sided": p_value} for hypothesis, p_value in second_stage.items()}
    decisions = {"H1_confirmed": h1_confirmed,
                 "H2_confirmed": bool(rejections["H2"]["rejected"]),
                 "second_stage_family": sorted(second_stage),
                 "second_stage_holm": rejections}
    if p_p1 is not None:
        decisions["pathway_gates_passed"] = bool(pathway_gates_passed)
        decisions["P1_confirmed"] = bool(rejections["P1"]["rejected"] and pathway_gates_passed)
    return decisions


def model_floors(readings: dict, floor_rule: str, floor_margin: float, projected_floors: dict[str, float]) -> dict[str, float]:
    """The macro and micro floors of one model.

    none, the registered rule from 15 October 2026 (the owner: "no floor. paired interval"): minus infinity, so no
    magnitude bar applies and the decision rests on the paired interval alone. A NaN difference still fails, because
    NaN >= -inf is False, which is what should happen to an undefined reading. The direction conditions of H1 are
    untouched: the macro, micro and both within-strata readings must still be above zero, which is a sign condition
    rather than a floor.

    half_width_plus_margin: the half-width of the difference's 95 percent bootstrap interval plus floor_margin (NaN
    when the interval is undefined, so the floor is not met); fixed: the projected floors. Both are kept so an earlier
    reading can be reproduced, and neither is the registered rule.
    """
    if floor_rule == "none":
        return {reading: float("-inf") for reading in ("macro", "micro")}
    if floor_rule == "fixed":
        return {reading: projected_floors[reading] for reading in ("macro", "micro")}
    if floor_rule == "half_width_plus_margin":
        return {reading: (readings[reading]["upper_95"] - readings[reading]["lower_95"]) / 2.0 + floor_margin for reading in ("macro", "micro")}
    raise ValueError(f"unknown floor rule {floor_rule!r}")


def bootstrap_rows(unit: str, members_of_group: list[np.ndarray], num_rows: int, generator: np.random.Generator) -> np.ndarray:
    """Row indices of one bootstrap resample of the lockbox. unit "perturbation" draws num_rows rows with replacement;
    unit "group" draws as many leakage groups as the lockbox holds, with replacement, and takes every row of each drawn
    group (a cluster bootstrap), so the dependence among perturbations sharing disease annotations or targets stays
    inside a resample (the user's decision of 8 October 2026)."""
    if unit == "perturbation":
        return generator.integers(0, num_rows, num_rows)
    if unit == "group":
        drawn = generator.integers(0, len(members_of_group), len(members_of_group))
        return np.concatenate([members_of_group[group] for group in drawn])
    raise ValueError(f"unknown bootstrap unit {unit!r}")


def one_sided_p(resampled_differences: np.ndarray) -> float:
    finite = resampled_differences[np.isfinite(resampled_differences)]
    return float((1 + np.sum(finite <= 0)) / (finite.size + 1)) if finite.size else 1.0


def file_sha256(path) -> str | None:
    """SHA-256 of a file; None for no path (a model without descriptors or cell-class weights)."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else None


# set by the variant (checked separately) or checked by content (the lockbox's hash)
VARIANT_AND_CONTENT_ARGUMENTS = {"permute_labels", "rewire_swaps_per_edge", "keep_reciprocated_relations_symmetric", "recompute_reaction_expression_on_rewired_graph", "lockbox"}


def recorded_arguments(namespace: argparse.Namespace) -> dict:
    """Arguments in the form run_main_model.py writes them into results.json."""
    return {key: (value if isinstance(value, (int, float, str, bool, list, type(None))) else str(value)) for key, value in vars(namespace).items()}


def chosen_models(head_choice: Path, lockbox: Path) -> list[str]:
    """The tested configurations: the values of the record's `chosen` key (registered rule tested_models, one model), after
    checking that the record names lockbox. configs/head_choice.json was written on 15 October 2026 from the owner's decision,
    not by experiments/choose_heads.py (which was not run and stays as a record), so the lockbox check compares paths and
    guards only against a record written for another lockbox; its `robustness` key is not read here (decision 9.77)."""
    if not head_choice.exists():
        raise SystemExit(f"{head_choice} is missing: name the tested models with --models, or restore the head-choice record "
                         "whose `chosen` key the registered rule tested_models names (configs/head_choice.json)")
    record = json.loads(head_choice.read_text())
    if Path(record["lockbox"]) != lockbox:
        raise SystemExit(f"{head_choice} was written for the lockbox {record['lockbox']}, not for {lockbox}")
    return list(record["chosen"].values())


def expected_run_arguments(model: str, seed: int, group_by: str, lockbox: Path) -> dict:
    """The trainer arguments of a lockbox run of model as runs/full/confirmatory_lockbox.sh launches it
    (run_main_model_batch.py --configuration model --score-lockbox), without the resume controls and the variant.

    The registered defaults are resolved as run_main_model.main() resolves them before it records its arguments
    (resolve_registered_defaults), so an argument the parser leaves at None and the trainer fills from the rest of the
    run (compartment_ph, descriptor_treatment, reversible_reactions, module_support_minimum_reach and the others) is
    expected at the value the run records. Until 28 November 2026 they were not resolved here, so read_model_run
    refused a correctly configured run of 93 of the 97 configurations, the tested model among them."""
    parsed = build_argument_parser().parse_args(["--group-by", group_by, *CONFIGURATIONS[model], "--lockbox", str(lockbox), "--score-lockbox", "--seed", str(seed)])
    resolve_registered_defaults(parsed)
    return {key: value for key, value in recorded_arguments(parsed).items() if key not in RESUME_CONTROL_ARGUMENTS | VARIANT_AND_CONTENT_ARGUMENTS}


def read_model_run(split_directory: Path, lockbox_ids: list[str], lockbox_sha256: str, selection_sha256: str, variant: str,
                   require_refit: bool = True, symptoms: list[str] | None = None, rewiring_swaps_per_edge: int | None = None,
                   expected_arguments: dict | None = None, input_hashes: dict | None = None,
                   permutation_sha256: str | None = None, require_symmetric_rewiring: bool = False,
                   require_rewired_reaction_expression: bool = False) -> tuple[np.ndarray | None, str]:
    """Lockbox predictions of one finished run, or None with the reason it cannot be used. With require_refit (the
    amendments of 8 October 2026) a run counts only if it kept the large leakage groups in training and was refitted on
    its training and validation perturbations, so it fitted on the same perturbations as the baselines. A run whose
    predictions are not finite, or not one row per lockbox perturbation and one column per symptom of the data, or
    (rewired variant) whose rewiring used another number of swaps per edge, is refused rather than scored. So is a run
    whose recorded arguments differ from expected_arguments (its configuration), whose recorded input hashes differ
    from input_hashes (the files scored now), or (permuted variant) whose label permutation is not the one the scorer
    draws for its seed."""
    if not (split_directory / "DONE").exists() or not (split_directory / "results.json").exists():
        return None, "not finished"
    results = json.loads((split_directory / "results.json").read_text())
    if results.get("test_perturbation_ids") != lockbox_ids:
        return None, "scored other perturbations than the lockbox"
    if (results.get("lockbox") or {}).get("sha256") != lockbox_sha256:
        return None, "trained against another lockbox file"
    if results.get("label_selection_sha256") != selection_sha256:
        return None, "trained on another label selection"
    if bool(results.get("labels_permuted")) != (variant == "permuted") or (results.get("rewiring") is not None) != (variant == "rewired"):
        return None, "its controls do not match the variant"
    if require_refit and not (results.get("refit") and (results.get("arguments") or {}).get("keep_large_groups_in_training")):
        return None, "trained without the refit or with the largest leakage group as its validation set"
    if symptoms is not None and results.get("symptoms") != symptoms:
        return None, "trained on another symptom list"
    if variant == "rewired" and rewiring_swaps_per_edge is not None and (results.get("rewiring") or {}).get("swaps_per_edge") != rewiring_swaps_per_edge:
        return None, f"its rewiring did not use {rewiring_swaps_per_edge} swaps per edge"
    if variant == "rewired" and require_symmetric_rewiring and not (results.get("rewiring") or {}).get("undirected_relations"):
        return None, "its rewiring did not keep the relations stored in both directions symmetric (--keep-reciprocated-relations-symmetric)"
    if variant == "rewired" and require_rewired_reaction_expression and not (results.get("rewiring") or {}).get("reaction_expression_recomputed"):
        return None, "its reactions kept the real graph's expression (--recompute-reaction-expression-on-rewired-graph)"
    if expected_arguments is not None:
        recorded = results.get("arguments") or {}
        differing = sorted(key for key, value in expected_arguments.items() if recorded.get(key, value) != value)
        if differing:
            return None, "trained with other arguments than its configuration: " + ", ".join(f"{key} {recorded[key]!r} (expected {expected_arguments[key]!r})" for key in differing)
    if input_hashes is not None:
        for key, value in input_hashes.items():
            if results.get(key) != value:
                return None, f"trained on other input files than those scored ({key})"
    if variant == "permuted" and permutation_sha256 is not None and results.get("permutation_source_rows_sha256") != permutation_sha256:
        return None, "its label permutation differs from the one the scorer draws for its seed"
    predictions = np.load(split_directory / "test_predictions.npy")
    if predictions.shape != (len(lockbox_ids), len(symptoms) if symptoms is not None else predictions.shape[1]):
        return None, f"predictions of shape {predictions.shape}"
    if not np.isfinite(predictions).all():
        return None, "predictions that are not finite"
    return predictions, "ok"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph-dir", type=Path, default=Path("data/processed/graph_full_neuronal"))
    parser.add_argument("--evidence-dir", type=Path, default=Path("data/processed/evidence_full_v2"))
    parser.add_argument("--label-selection", type=Path, default=Path("data/processed/label_selection/better_v2_full_v2.parquet"))
    parser.add_argument("--group-by", default="disease_cluster_and_targets")
    parser.add_argument("--lockbox", type=Path, default=Path("configs/lockbox_v2.json"))
    parser.add_argument("--run-root", type=Path, default=Path("runs/full"), help="holds <model>_<group-by>_confirmatory for every model")
    parser.add_argument("--models", nargs="*", default=None, help="the tested models; default: the configurations chosen in --head-choice")
    parser.add_argument("--head-choice", type=Path, default=Path("configs/head_choice.json"), help="the head-choice record: its `chosen` values are the tested models (registered rule tested_models) and its "
                             "lockbox must be --lockbox; configs/head_choice.json was written on 15 October 2026 from the owner's decision, "
                             "not by experiments/choose_heads.py")
    parser.add_argument("--baseline-root", type=Path, default=Path("runs/full/lockbox_v2_baselines"), help="holds seed<k> from run_baselines.py --score-lockbox --seed <k>")
    parser.add_argument("--baselines", nargs="*", default=list(BASELINES))
    parser.add_argument("--seeds", type=int, nargs="*", default=[0, 1, 2, 3, 4])
    parser.add_argument("--num-bootstrap", type=int, default=4000)
    parser.add_argument("--bootstrap-seed", type=int, default=20261008)
    parser.add_argument("--bootstrap-unit", choices=["group", "perturbation"], default="group",
                        help="what the paired bootstrap resamples for the p-values and intervals that decide: whole leakage groups of the lockbox (the "
                             "user's decision of 8 October 2026) or single perturbations; the other is reported beside it as a sensitivity reading")
    parser.add_argument("--bootstrap-level", choices=["row", "seed_and_row"], default="seed_and_row",
                        help="how many levels the deciding bootstrap resamples. seed_and_row (the registered rule bootstrap_level, closed decision 9.38 and "
                             "amendment item 55): the leakage groups and, with them, as many composite seed positions as there are seeds, drawn with "
                             "replacement, reusing the per-seed predictions with no retraining, so the interval carries the variance across seeds. row "
                             "(superseded): rows only, the seeds averaged inside every resample, which this scorer did until 24 December 2026 and which "
                             "docs/preregistration.md line 221 described; kept so an earlier reading can be reproduced, and not the registered rule")
    parser.add_argument("--allow-real-reaction-expression-in-rewired-runs", action="store_true",
                        help="accept rewired runs without --recompute-reaction-expression-on-rewired-graph (tests on older runs only; the user's decision of 8 October 2026)")
    parser.add_argument("--allow-asymmetric-rewiring", action="store_true",
                        help="accept rewired runs without --keep-reciprocated-relations-symmetric (tests on older runs only; the user adopted it on 8 October 2026)")
    parser.add_argument("--alpha", type=float, default=0.05,
                        help="one-sided level of each model's H1 and then of its Holm family H2 and P1 (a two-sided 95 percent interval excluding zero)")
    parser.add_argument("--pathway-test", type=Path, default=Path("runs/confirmatory/pathway_test.json"),
                        help="the P1 result per model, which joins H2 in the second-stage Holm family of amendment item 18: "
                             "{\"models\": {\"<configuration>\": {\"p_one_sided\": float, \"G1_stability_passed\": bool, "
                             "\"G2_faithfulness_passed\": bool}}}. A model absent from the file, or no file at all, leaves that "
                             "model's second stage as H2 alone at the full level, which the output states")
    parser.add_argument("--floor-rule", choices=["none", "half_width_plus_margin", "fixed"], default="none",
                        help="none (the registered rule, the user's decision of 15 October 2026, \"no floor. paired interval\"): no magnitude bar, the "
                             "decision resting on the paired interval alone, with the effect sizes reported in standard errors of the available precision; "
                             "half_width_plus_margin (superseded, their decision of 8 October 2026): each model's macro and micro floor is the half-width of "
                             "that difference's 95 percent interval under the deciding bootstrap plus --floor-margin; fixed (superseded): the two values below")
    parser.add_argument("--floor-margin", type=float, default=0.005)
    parser.add_argument("--minimum-macro-difference", type=float, default=0.032,
                        help="projected macro floor (median group-bootstrap half-width on lockbox-like development hold-outs plus 0.005): the floor under "
                             "--floor-rule fixed, otherwise reported beside the realised floor")
    parser.add_argument("--minimum-micro-difference", type=float, default=0.043,
                        help="projected micro floor, as --minimum-macro-difference")
    parser.add_argument("--output-dir", type=Path, default=Path("runs/confirmatory"))
    parser.add_argument("--markdown-output", type=Path, default=Path("docs/generated/confirmatory_results.md"))
    parser.add_argument("--rescore", action="store_true", help="score again although a SCORED marker exists (the output lists every scoring)")
    parser.add_argument("--allow-runs-without-refit", action="store_true",
                        help="smoke tests on runs trained before 8 October 2026 only: accept runs without --refit-on-validation and --keep-large-groups-in-training")
    parser.add_argument("--rewiring-swaps-per-edge", type=int, default=50, help="the swaps per edge every rewired run must have used (runs/full/confirmatory_lockbox.sh)")
    parser.add_argument("--allow-incomplete", action="store_true",
                        help="score although a model has a missing or refused run (that model is then not confirmed); without it the scorer stops before "
                             "writing anything, so a failed run can be resumed and the single scoring is not spent")
    arguments = parser.parse_args()

    marker = arguments.output_dir / "SCORED"
    previous_scorings = json.loads(marker.read_text()) if marker.exists() else []
    if previous_scorings and not arguments.rescore:
        raise SystemExit(f"the lockbox was scored already ({previous_scorings}); pass --rescore to score it again, which the output will list")

    if arguments.models is None:
        arguments.models = chosen_models(arguments.head_choice, arguments.lockbox)
    label_selection = None if str(arguments.label_selection) in ("", "none") else arguments.label_selection  # none: the slice, for tests of this script
    data = load_experiment_data(arguments.graph_dir, arguments.evidence_dir, group_by=arguments.group_by, label_selection=label_selection)
    in_lockbox = read_lockbox(arguments.lockbox, data, arguments.group_by, arguments.evidence_dir)
    lockbox = json.loads(arguments.lockbox.read_text())
    lockbox_sha256, selection_sha256 = file_sha256(arguments.lockbox), (file_sha256(label_selection) if label_selection else None)
    rows = np.flatnonzero(in_lockbox)
    lockbox_ids = [data.perturbation_ids[i] for i in rows]
    label_mask = data.label_mask if data.label_mask is not None else np.ones_like(data.outcomes, dtype=bool)
    kept = data.outcomes * label_mask
    scored_columns = [column for column in range(len(data.symptoms)) if kept[:, column].sum() >= MINIMUM_POSITIVES_TO_SCORE]
    macro_columns = [data.symptoms.index(symptom) for symptom in lockbox["symptoms_in_the_macro_average"]]
    recomputed = [column for column in range(len(data.symptoms)) if kept[rows, column].sum() >= MINIMUM_POSITIVES_TO_SCORE]
    if sorted(macro_columns) != recomputed:
        raise SystemExit("the lockbox file's macro symptoms differ from the counts in the data")
    strata = degree_strata(data.perturbation_degrees_for_strata)[rows]
    outcomes, mask = data.outcomes[rows], label_mask[rows]

    labellings = {"real": {seed: (outcomes, mask) for seed in arguments.seeds}, "permuted": {}}
    permutation_sha256_by_seed: dict[int, str] = {}
    for seed in arguments.seeds:
        source_row = degree_stratified_row_permutation(data.perturbation_degrees_for_strata, random_seed=seed, partition=in_lockbox)
        permutation_sha256_by_seed[seed] = array_sha256(source_row)
        baseline_source = arguments.baseline_root / f"seed{seed}" / "permutation_source_rows.npy"
        if not baseline_source.exists() or not np.array_equal(np.load(baseline_source), source_row):
            raise SystemExit(f"{baseline_source} is missing or holds another permutation than seed {seed} draws")
        labellings["permuted"][seed] = (data.outcomes[source_row][rows], label_mask[source_row][rows])

    baseline_predictions: dict[str, dict[str, dict[int, np.ndarray]]] = {"real": {}, "permuted": {}}
    for name in arguments.baselines:
        for labelling, infix in (("real", "lockbox"), ("permuted", "lockbox_label_permutation")):
            baseline_predictions[labelling][name] = {}
            for seed in arguments.seeds:
                directory = arguments.baseline_root / f"seed{seed}"
                if json.loads((directory / "perturbation_ids.json").read_text()) != data.perturbation_ids:
                    raise SystemExit(f"{directory} holds other perturbations")
                baseline_lockbox = (json.loads((directory / "results.json").read_text()).get("lockbox") or {}).get("path")
                if baseline_lockbox is None or Path(baseline_lockbox) != arguments.lockbox:
                    raise SystemExit(f"{directory} scored lockbox {baseline_lockbox}, not {arguments.lockbox}")
                baseline_predictions[labelling][name][seed] = np.load(directory / f"predictions_{infix}_{name}.npy")[rows]

    model_predictions: dict[str, dict[str, dict[int, np.ndarray]]] = {}
    missing_runs: dict[str, list[str]] = {}
    graph_and_evidence_hashes = {"graph_files_sha256": {name: file_sha256(arguments.graph_dir / f"{name}.parquet") for name in ("nodes", "edges")},
                                 "evidence_records_sha256": file_sha256(arguments.evidence_dir / "evidence_records.parquet")}
    for model in arguments.models:
        model_directory = arguments.run_root / f"{model}_{arguments.group_by}_confirmatory"
        model_predictions[model] = {variant: {} for variant in VARIANT_SUFFIXES}
        missing_runs[model] = []
        configuration_arguments = expected_run_arguments(model, 0, arguments.group_by, arguments.lockbox)
        input_hashes = {**graph_and_evidence_hashes, "node_descriptors_sha256": file_sha256(configuration_arguments.get("node_descriptors")),
                        "cell_class_weights_sha256": file_sha256(configuration_arguments.get("cell_class_weights"))}
        for variant, suffix in VARIANT_SUFFIXES.items():
            for seed in arguments.seeds:
                split_directory = model_directory / f"lockbox_seed{seed}{suffix}"
                predictions, reason = read_model_run(split_directory, lockbox_ids, lockbox_sha256, selection_sha256, variant,
                                                     require_refit=not arguments.allow_runs_without_refit, symptoms=data.symptoms,
                                                     rewiring_swaps_per_edge=arguments.rewiring_swaps_per_edge,
                                                     expected_arguments=expected_run_arguments(model, seed, arguments.group_by, arguments.lockbox),
                                                     input_hashes=input_hashes, permutation_sha256=permutation_sha256_by_seed.get(seed),
                                                     require_symmetric_rewiring=not arguments.allow_asymmetric_rewiring,
                                                     require_rewired_reaction_expression=not arguments.allow_real_reaction_expression_in_rewired_runs)
                if predictions is None:
                    missing_runs[model].append(f"{split_directory}: {reason}")
                else:
                    model_predictions[model][variant][seed] = predictions
    complete_models = [model for model in arguments.models if not missing_runs[model]]
    if len(complete_models) < len(arguments.models) and not arguments.allow_incomplete:
        raise SystemExit("not scored (no output, no SCORED marker): runs missing or refused:\n" + "\n".join(
            reason for model in arguments.models for reason in missing_runs[model]) + "\nresume the runs, or pass --allow-incomplete")

    def reading_scores(index: np.ndarray) -> dict:
        """Every score on the resampled rows index: baselines and models, per seed, labelling and reading."""
        strata_of_rows = strata[index]

        def scores(predictions: np.ndarray, labelling: str, seed: int) -> dict[str, float]:
            labels, labelled = labellings[labelling][seed]
            labels, labelled, chosen = labels[index], labelled[index], predictions[index]
            ranked = rank_normalise_within_groups(chosen, strata_of_rows)
            return {"macro": macro_auprc(chosen, labels, labelled, macro_columns), "micro": micro_auprc(chosen, labels, labelled, scored_columns),
                    "macro_within_degree_strata": macro_auprc(ranked, labels, labelled, macro_columns),
                    "micro_within_degree_strata": micro_auprc(ranked, labels, labelled, scored_columns)}

        result = {"baselines": {labelling: {name: {seed: scores(p, labelling, seed) for seed, p in by_seed.items()} for name, by_seed in by_name.items()}
                                for labelling, by_name in baseline_predictions.items()},
                  "models": {}}
        for model in complete_models:
            result["models"][model] = {variant: {seed: scores(p, "permuted" if variant == "permuted" else "real", seed) for seed, p in by_seed.items()}
                                       for variant, by_seed in model_predictions[model].items()}
        return result

    def seed_mean(per_seed: dict[int, dict[str, float]], reading: str) -> float:
        return float(np.mean([per_seed[seed][reading] for seed in arguments.seeds]))

    observed = reading_scores(np.arange(len(rows)))
    base_readings = ("macro", "micro", "macro_within_degree_strata", "micro_within_degree_strata")
    best_baseline = {reading: max(arguments.baselines, key=lambda name: seed_mean(observed["baselines"]["real"][name], reading)) for reading in base_readings}

    def differences(scored: dict, model: str, seeds: list[int] | None = None) -> dict[str, float]:
        """The readings of one resample. seeds is the multiset of seed positions to average over, which is
        arguments.seeds for the point estimate and for --bootstrap-level row, and a draw with replacement from it
        under seed_and_row. The model and the baseline keep the same seed number in every term, so the difference
        stays paired."""
        seeds = arguments.seeds if seeds is None else seeds
        per_variant = scored["models"][model]
        real_baselines, permuted_baselines = scored["baselines"]["real"], scored["baselines"]["permuted"]
        values = {}
        for reading in base_readings:
            values[reading] = float(np.mean([per_variant["real"][seed][reading] - real_baselines[best_baseline[reading]][seed][reading] for seed in seeds]))
        for reading in ("macro", "micro"):
            permuted_advantage = np.mean([per_variant["permuted"][seed][reading] - permuted_baselines[best_baseline[reading]][seed][reading] for seed in seeds])
            values[f"{reading}_permutation"] = float(values[reading] - permuted_advantage)
            values[f"{reading}_rewiring"] = float(np.mean([per_variant["real"][seed][reading] - per_variant["rewired"][seed][reading] for seed in seeds]))
        return values

    point = {model: differences(observed, model) for model in complete_models}
    group_of_row = np.array([data.group_ids[i] for i in rows])
    members_of_group = [np.flatnonzero(group_of_row == group) for group in sorted(set(group_of_row.tolist()))]
    bootstrap_units = [arguments.bootstrap_unit] + [unit for unit in ("group", "perturbation") if unit != arguments.bootstrap_unit]
    resampled_by_unit, resampled_baselines_by_unit = {}, {}
    for unit_index, unit in enumerate(bootstrap_units):  # the deciding unit first, then the sensitivity reading
        generator = np.random.default_rng(arguments.bootstrap_seed + unit_index)
        resampled_by_unit[unit] = {model: {reading: [] for reading in ALL_READINGS} for model in complete_models}
        resampled_baselines_by_unit[unit] = {name: {reading: [] for reading in base_readings} for name in arguments.baselines}
        for _ in range(arguments.num_bootstrap if complete_models else 0):
            scored = reading_scores(bootstrap_rows(unit, members_of_group, len(rows), generator))
            # the second level, drawn only under seed_and_row so that row leaves the generator's stream untouched
            drawn_seeds = ([arguments.seeds[i] for i in generator.integers(0, len(arguments.seeds), len(arguments.seeds))]
                           if arguments.bootstrap_level == "seed_and_row" else None)
            for model in complete_models:
                for reading, value in differences(scored, model, drawn_seeds).items():
                    resampled_by_unit[unit][model][reading].append(value)
            for name in arguments.baselines:  # the baseline's own score, for the shared divisor of decision 9.38
                for reading in base_readings:
                    resampled_baselines_by_unit[unit][name][reading].append(
                        float(np.mean([scored["baselines"]["real"][name][seed][reading]
                                       for seed in (drawn_seeds if drawn_seeds is not None else arguments.seeds)])))
    resampled = resampled_by_unit[arguments.bootstrap_unit]
    resampled_baselines = resampled_baselines_by_unit[arguments.bootstrap_unit]

    def interval_and_p(values: list[float]) -> dict:
        values = np.array(values, dtype=float)
        finite = values[np.isfinite(values)]
        return {"p_one_sided": one_sided_p(values), "lower_95": float(np.quantile(finite, 0.025)) if finite.size else float("nan"),
                "upper_95": float(np.quantile(finite, 0.975)) if finite.size else float("nan"), "num_resamples_defined": int(finite.size),
                "standard_error": standard_error(values)}

    def standard_error(values) -> float:
        """The standard error of a resampled statistic: the standard deviation of its bootstrap distribution. Decision
        9.38 registers the unit as "a standard error, not the 95 percent half-width, since a bare ratio against a
        half-width reads as sigma when it is nearer 2 sigma". The registration's projected-floors bullet instead takes
        a half-width over 1.96, which agrees with this under a symmetric resample distribution and not otherwise; which
        of the two the divisor uses is open, and the output carries both so the reader can see the difference.

        NaN when the resample distribution has no spread, which is not a small standard error but no standard error at
        all: with one leakage group every resample is the lockbox itself, so the values differ only in the last bits of
        the floating-point sum and a ratio against them is noise times 1e16 rather than a well-resolved effect. The
        comparison is to the scale of the values, so it is a floating-point guard and not a threshold on the size of a
        standard error; a real lockbox of many groups never reaches it."""
        finite = np.asarray(values, dtype=float)
        finite = finite[np.isfinite(finite)]
        if finite.size <= 1:
            return float("nan")
        spread = float(finite.max() - finite.min())
        if spread <= 1e-12 * max(1.0, float(np.abs(finite).max())):
            return float("nan")
        return float(finite.std(ddof=1))

    def effect_sizes(readings: dict, shared: float) -> dict:
        """Effect sizes in multiples of the available precision, registered by closed decision 9.38 and by
        docs/preregistration.md of 15 October 2026 in two versions, neither of which enters the decision: a per-model
        divisor, "each model against its own, which is what lets a reader see how well that particular effect is
        resolved", taken here as that reading's own standard error, since it is that effect whose resolution is being
        read; and a shared divisor, "the largest median standard error over the closed registered baseline set and the
        tested models", which makes the models comparable and states that the effect exceeds any precision in the
        study, one number for the whole run."""
        return {reading: {"in_own_standard_errors": float(values["difference"] / values["standard_error"])
                          if np.isfinite(values["standard_error"]) and values["standard_error"] > 0 else float("nan"),
                          "in_shared_standard_errors": float(values["difference"] / shared)
                          if np.isfinite(shared) and shared > 0 else float("nan")}
                for reading, values in readings.items()}

    pathway_test_results = json.loads(arguments.pathway_test.read_text())["models"] if arguments.pathway_test and arguments.pathway_test.exists() else {}

    # The shared divisor of decision 9.38: "the largest median standard error over the closed registered baseline set
    # and the tested models". The median is over the four base readings, following the registration's projected-floors
    # bullet, which takes its medians over readings. A baseline has no paired difference, so its standard error here is
    # that of its own seed-mean score under the same resamples; the registration does not say what a baseline's
    # standard error is, and this reading is the session's, recorded in
    # docs/records/2026-12/bootstrap_level_9_38_2026-12-24.md and open to the owner.
    median_standard_error = {
        **{f"baseline:{name}": float(np.median([standard_error(resampled_baselines[name][reading]) for reading in base_readings]))
           for name in arguments.baselines},
        **{f"model:{model}": float(np.median([standard_error(resampled[model][reading]) for reading in base_readings]))
           for model in complete_models}}
    defined_medians = {name: value for name, value in median_standard_error.items() if np.isfinite(value)}
    shared_divisor_from = max(defined_medians, key=defined_medians.get) if defined_medians else None
    shared_divisor = float(defined_medians[shared_divisor_from]) if shared_divisor_from else float("nan")

    entries = {}
    for model in arguments.models:
        entry = {"complete": model in complete_models, "missing_runs": missing_runs[model]}
        if model in complete_models:
            readings = {reading: {"difference": point[model][reading], **interval_and_p(resampled[model][reading])} for reading in ALL_READINGS}
            entry["readings"] = readings
            entry["effect_sizes"] = effect_sizes(readings, shared_divisor)
            sensitivity_unit = bootstrap_units[1]
            entry["sensitivity_bootstrap"] = {"unit": sensitivity_unit, "readings": {reading: interval_and_p(resampled_by_unit[sensitivity_unit][model][reading]) for reading in ALL_READINGS}}
            entry["sensitivity_bootstrap"]["p_h1"] = max(entry["sensitivity_bootstrap"]["readings"][reading]["p_one_sided"] for reading in H1_READINGS)
            entry["floors"] = model_floors(readings, arguments.floor_rule, arguments.floor_margin,
                                           {"macro": arguments.minimum_macro_difference, "micro": arguments.minimum_micro_difference})
            entry["meets_minimum_differences"] = bool(all(readings[reading]["difference"] >= entry["floors"][reading] for reading in ("macro", "micro")))
            entry["p_h1"] = max(readings[reading]["p_one_sided"] for reading in H1_READINGS)
            entry["p_h2"] = max([entry["p_h1"]] + [readings[reading]["p_one_sided"] for reading in H2_EXTRA_READINGS])
            entry["model_scores"] = {variant: {reading: seed_mean(observed["models"][model][variant], reading) for reading in base_readings} for variant in VARIANT_SUFFIXES}
            entry["seed_scores_real"] = {str(seed): observed["models"][model]["real"][seed] for seed in arguments.seeds}
        pathway_result = pathway_test_results.get(model)
        entry.update(confirmatory_decisions(
            entry["complete"], entry.get("p_h1", 1.0), entry.get("p_h2", 1.0), entry.get("meets_minimum_differences", False), arguments.alpha,
            p_p1=None if pathway_result is None else float(pathway_result["p_one_sided"]),
            pathway_gates_passed=bool(pathway_result and pathway_result.get("G1_stability_passed") and pathway_result.get("G2_faithfulness_passed"))))
        entries[model] = entry

    scoring = {"scored_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "commit": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
               "tracked_changes": subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], capture_output=True, text=True).stdout.splitlines(),
               "incomplete_allowed": arguments.allow_incomplete}
    output = {
        "scorings": previous_scorings + [scoring], "lockbox": str(arguments.lockbox), "lockbox_sha256": lockbox_sha256, "label_selection_sha256": selection_sha256,
        "num_lockbox_perturbations": int(len(rows)), "macro_symptoms": [data.symptoms[c] for c in macro_columns], "micro_symptoms": [data.symptoms[c] for c in scored_columns],
        "seeds": arguments.seeds, "num_bootstrap": arguments.num_bootstrap, "bootstrap_unit": arguments.bootstrap_unit, "bootstrap_level": arguments.bootstrap_level, "num_lockbox_groups": len(members_of_group),
        "alpha_one_sided_per_model": arguments.alpha,
        "floor_rule": arguments.floor_rule, "floor_margin": arguments.floor_margin,
        "minimum_macro_difference": arguments.minimum_macro_difference, "minimum_micro_difference": arguments.minimum_micro_difference, "runs_without_refit_allowed": arguments.allow_runs_without_refit,
        "best_baseline": best_baseline,
        "effect_size_divisors": {"shared": shared_divisor, "shared_taken_from": shared_divisor_from,
                                 "median_standard_error_over_the_base_readings": median_standard_error,
                                 "what_this_is": "closed decision 9.38, effect sizes in standard errors of the available precision under a shared and a "
                                                 "per-model divisor; neither enters the decision. The median is over the four base readings and a "
                                                 "baseline's standard error is that of its own seed-mean score: the registration fixes neither, and both "
                                                 "readings are the session's, open to the owner."},
        "baseline_scores": {labelling: {name: {reading: seed_mean(by_seed, reading) for reading in base_readings} for name, by_seed in by_name.items()}
                            for labelling, by_name in observed["baselines"].items()},
        "models": entries,
    }
    arguments.output_dir.mkdir(parents=True, exist_ok=True)
    (arguments.output_dir / "lockbox_scores.json").write_text(json.dumps(output, indent=1) + "\n")
    marker.write_text(json.dumps(previous_scorings + [scoring]) + "\n")

    lines = ["# Confirmatory test on the lockbox (generated by experiments/score_confirmatory.py)", "",
             f"Lockbox {arguments.lockbox} ({len(rows)} perturbations, SHA-256 {lockbox_sha256[:12]}); label selection {str(selection_sha256)[:12]}; seeds {arguments.seeds}; "
             f"{arguments.num_bootstrap} paired bootstrap resamples over lockbox {'leakage groups (' + str(len(members_of_group)) + ')' if arguments.bootstrap_unit == 'group' else 'perturbations'}"
             + (f", the {len(arguments.seeds)} seeds resampled with them (--bootstrap-level seed_and_row, closed decision 9.38), so the interval carries the seed variance; "
                if arguments.bootstrap_level == "seed_and_row" else
                f", the {len(arguments.seeds)} seeds averaged inside each resample (--bootstrap-level row), so the interval does NOT carry the seed variance; ") +
             f"each model tested on its own, H1 at one-sided {arguments.alpha} and then its second-stage family by Holm at the same level "
             f"({'H2 and P1' if any(model in pathway_test_results for model in entries) else 'H2 alone, no pathway test scored, so H2 faced the full level'}); "
             + ("no magnitude floor (registered 15 October 2026): the decision rests on the paired interval alone and the effect sizes below carry the "
                "question of size, reported in standard errors of the available precision. "
                if arguments.floor_rule == "none" else
                f"floors: each model's 95 percent half-width plus {arguments.floor_margin} (projected {arguments.minimum_macro_difference} macro, {arguments.minimum_micro_difference} micro). "
                if arguments.floor_rule == "half_width_plus_margin" else f"minimum macro difference {arguments.minimum_macro_difference}, minimum micro difference {arguments.minimum_micro_difference}. ")
             + f"With {len(entries)} models "
             f"and no correction across them, the chance that at least one is confirmed by luck is at most {len(entries) * arguments.alpha:.3f} whatever their dependence "
             f"({1 - (1 - arguments.alpha) ** len(entries):.3f} if they were independent). Scorings: {len(previous_scorings) + 1}.", "",
             "Best baseline per reading (the highest seed-mean lockbox score on real labels; no model score enters the choice): "
             + "; ".join(f"{reading} {name} ({output['baseline_scores']['real'][name][reading]:.3f})" for reading, name in best_baseline.items()) + ".", "",
             "| model | complete | macro | micro | macro within strata | micro within strata | macro rewiring | micro rewiring | macro permutation (secondary) | micro permutation (secondary) | macro and micro floors | p(H1) | H1 confirmed | p(H2) | level H2 faced | H2 confirmed | p(P1) | P1 gates | P1 confirmed |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for model, entry in entries.items():
        if not entry["complete"]:
            lines.append(f"| {model} | no ({len(entry['missing_runs'])} runs missing) |" + " n/a |" * 9 + " 1 | no | 1 | n/a | no | n/a | n/a | no |")
            continue
        cells = [f"{entry['readings'][reading]['difference']:+.3f} [{entry['readings'][reading]['lower_95']:+.3f}, {entry['readings'][reading]['upper_95']:+.3f}]"
                 for reading in ALL_READINGS]
        pathway = entry["second_stage_holm"].get("P1")
        lines.append(f"| {model} | yes | " + " | ".join(cells)
                     + f" | {entry['floors']['macro']:.3f}, {entry['floors']['micro']:.3f} | {entry['p_h1']:.4f} | {'yes' if entry['H1_confirmed'] else 'no'}"
                     + f" | {entry['p_h2']:.4f} | {entry['second_stage_holm']['H2']['level']:.4f} | {'yes' if entry['H2_confirmed'] else 'no'}"
                     + (" | n/a | n/a | n/a |" if pathway is None else
                        f" | {pathway['p_one_sided']:.4f} | {'passed' if entry['pathway_gates_passed'] else 'failed'} | {'yes' if entry['P1_confirmed'] else 'no'} |"))
    lines += ["", f"Sensitivity reading, resampling {bootstrap_units[1]}s instead: "
              + "; ".join(f"{model} p(H1) {entry['sensitivity_bootstrap']['p_h1']:.4f}" for model, entry in entries.items() if entry["complete"]) + "."]
    # Effect sizes in standard errors, registered by closed decision 9.38; neither divisor enters the decision.
    if any(entry["complete"] for entry in entries.values()):
        lines += ["", "## Effect sizes in standard errors of the available precision", "",
                  f"Registered by closed decision 9.38, in two versions, neither of which enters the decision. The shared divisor is "
                  f"{shared_divisor:.4f}, the largest median standard error over the closed baseline set and the tested models, taken from "
                  f"{shared_divisor_from}. The per-model divisor is that reading's own standard error, since it is that effect whose resolution is "
                  f"being read; the median below enters only the shared maximum. The median is over the four base readings and a baseline's standard error "
                  f"is that of its own seed-mean score: the registration fixes neither, so both readings are this script's and are recorded in "
                  f"docs/records/2026-12/bootstrap_level_9_38_2026-12-24.md.", "",
                  "| model | median own standard error | " + " | ".join(ALL_READINGS) + " |",
                  "|---|---|" + "---|" * len(ALL_READINGS)]
        for model, entry in entries.items():
            if not entry["complete"]:
                continue
            cells = [f"{entry['effect_sizes'][reading]['in_own_standard_errors']:+.2f} own, "
                     f"{entry['effect_sizes'][reading]['in_shared_standard_errors']:+.2f} shared" for reading in ALL_READINGS]
            lines.append(f"| {model} | {median_standard_error[f'model:{model}']:.4f} | " + " | ".join(cells) + " |")
        lines += ["", "Each cell: the difference in multiples of that model's own standard error, then in multiples of the shared divisor. Decision 9.38 "
                  "registers the unit as a standard error and not the 95 percent half-width, \"since a bare ratio against a half-width reads as sigma when "
                  "it is nearer 2 sigma\"; the standard errors here are the standard deviations of the bootstrap distributions, which the registration's "
                  "projected-floors bullet instead writes as a half-width over 1.96. The two agree when the resample distribution is symmetric."]
    lines += ["", "Each cell: seed-mean difference with the 2.5 and 97.5 percentiles of its bootstrap distribution. H1 takes the first four readings, H2 adds "
              "the two rewiring readings. Rewiring: the model on the real graph minus the same model on its rewired graph. Permutation (secondary, in neither "
              "hypothesis): the advantage on the real labels minus the advantage when model and baseline are trained and scored on labels permuted within "
              "degree strata.", "",
              (f"Multiplicity (amendment item 18): H1 at {arguments.alpha} and, only once it is confirmed, H2 and P1 together by Holm at the same level, so "
               f"the smaller of the two p-values faces {arguments.alpha / 2:.4f} and the larger faces {arguments.alpha:.4f} once the smaller has been rejected. "
               "\"level H2 faced\" is the one Holm gave it, which depends on where P1's p-value fell. P1 carries the stability and faithfulness gates G1 and "
               "G2 of docs/records/2026-10/pathway_test_options.md besides its p-value; they are a conjunction on the P1 claim alone and do not change any level."
               if any(model in pathway_test_results for model in entries) else
               f"Multiplicity (amendment item 18): H1 at {arguments.alpha} and, only once it is confirmed, its second-stage family at the same level. **No "
               f"pathway test was scored**, so that family is H2 alone and H2 faced the full {arguments.alpha:.4f} rather than the "
               f"{arguments.alpha / 2:.4f} it would have faced beside P1. Item 18 registers the family as H2 and P1; this run tested the smaller family, "
               "which is the correct level for the hypotheses actually tested and is recorded here because it is not the family the item describes.")]
    arguments.markdown_output.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
