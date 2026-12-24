"""Tests added on 28 November 2026 to kill mutants of experiments/score_confirmatory.py that tests/test_lockbox_and_controls.py
and tests/test_confirmatory_multiplicity.py let survive (hand-made mutation testing; the table of mutants, and which test
kills each, is in the working report of the session of 28 November 2026, which is outside the repository).

Two kinds of test. The first checks a helper against what its docstring or the module docstring says. The second runs
the scorer's main() end to end on a synthetic lockbox, which no test did before: twelve development and twelve lockbox
genes on a one-reaction graph, two baselines and two models whose prediction files are written by hand, so every
reading the scorer reports can be recomputed here from its definition in the module docstring. The twelve lockbox genes
share one leakage group, so the deciding group bootstrap draws the same rows every time: each interval is the point
difference itself, and each p-value is 1 / (B + 1) for a difference above zero and 1 for one at or below it. The
sensitivity bootstrap over perturbations is recomputed draw by draw. Two tests build the same world with a label
selection that sets two positives aside and with higher degrees for the development genes, so that the label mask and
the degree strata of all perturbations both matter to the readings and to the resampling. Synthetic data only:
nothing here reads the lockbox, a run or a measurement.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import average_precision_score

from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data, read_lockbox
from mechanistic_pathway_learning.evaluation.negative_controls import degree_stratified_row_permutation
from mechanistic_pathway_learning.evaluation.ranking_and_calibration_metrics import degree_strata, rank_normalise_within_groups

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
import score_confirmatory  # noqa: E402
from run_main_model import array_sha256  # noqa: E402

TESTED_MODEL = "confirmatory_v2_linear_response_noisy_or"
ROBUSTNESS_MODEL = "confirmatory_v2_message_passing_noisy_or"
GROUP_BY = "disease_cluster_and_targets"
SYMPTOMS = ["anxiety", "fatigue", "insomnia"]
BASELINE_NAMES = ["popularity", "degree_popularity"]
SEEDS = [0, 1]
NUM_BOOTSTRAP = 99  # so a reading above zero has p = 1 / 100 under the one-group bootstrap
BOOTSTRAP_SEED = 7
# positives of each symptom, by row: anxiety, fatigue and insomnia. The development set holds 6, 3 and 3 and the lockbox
# 6, 5 and 2, so insomnia has exactly five kept positives in the whole data (scored in the micro average) and fatigue
# exactly five in the lockbox (in the macro average); insomnia, with two in the lockbox, is not in the macro average.
DEVELOPMENT_POSITIVES = {"anxiety": [0, 2, 4, 6, 8, 10], "fatigue": [1, 5, 9], "insomnia": [3, 7, 11]}
LOCKBOX_POSITIVES = {"anxiety": [0, 1, 3, 5, 7, 9], "fatigue": [1, 2, 4, 8, 10], "insomnia": [6, 11]}
DEVELOPMENT_IDS = [f"D{index:02d}" for index in range(12)]
LOCKBOX_IDS = [f"L{index:02d}" for index in range(12)]
DEGREE_OF_ROW = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]  # the same degrees in both sets, so the strata hold rows of both
# In the world with a label selection the development genes have higher degrees than the lockbox genes, so the degree
# strata of all perturbations (which the scorer uses) are not the strata of the lockbox rows alone.
HIGHER_DEVELOPMENT_DEGREES = [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
# With the label selection, these two positives are set aside: the lockbox then keeps exactly five anxiety positives (still
# in the macro average) and the whole data four insomnia positives (out of the micro average).
SET_ASIDE_PAIRS = [("L03", "anxiety"), ("D03", "insomnia")]


def average_precision_or_nan(labels: np.ndarray, scores: np.ndarray) -> float:
    """scikit-learn's average precision over the pairs given, NaN where they hold no positive or no negative."""
    labels, scores = np.asarray(labels).ravel(), np.asarray(scores).ravel()
    if labels.size == 0 or labels.sum() == 0 or labels.sum() == labels.size:
        return float("nan")
    return float(average_precision_score(labels, scores))


def outcome_matrix(positives: dict[str, list[int]]) -> np.ndarray:
    matrix = np.zeros((12, len(SYMPTOMS)))
    for column, symptom in enumerate(SYMPTOMS):
        matrix[positives[symptom], column] = 1.0
    return matrix


def write_data_layer(root: Path, development_degrees: list[int] = DEGREE_OF_ROW) -> tuple[Path, Path]:
    """A one-reaction graph with one gene node per perturbation, and the positive evidence rows of both sets."""
    graph_directory, evidence_directory = root / "graph", root / "evidence"
    graph_directory.mkdir()
    evidence_directory.mkdir()
    gene_nodes = [f"GENE:{identifier}" for identifier in DEVELOPMENT_IDS + LOCKBOX_IDS]
    pd.DataFrame({"node_id": gene_nodes + ["R1"], "node_type": ["gene"] * len(gene_nodes) + ["reaction"],
                  "is_currency": [False] * (len(gene_nodes) + 1),
                  "degree": [float(degree) for degree in development_degrees + DEGREE_OF_ROW] + [24.0]}).to_parquet(graph_directory / "nodes.parquet", index=False)
    pd.DataFrame({"source_id": gene_nodes, "target_id": ["R1"] * len(gene_nodes),
                  "relation_type": ["catalyzed_by"] * len(gene_nodes)}).to_parquet(graph_directory / "edges.parquet", index=False)
    (graph_directory / "relation_types.json").write_text(json.dumps(["catalyzed_by"]))
    rows = []
    for identifiers, positives, cluster_of_row in ((DEVELOPMENT_IDS, DEVELOPMENT_POSITIVES, lambda index: f"cluster:D{index:02d}"),
                                                   (LOCKBOX_IDS, LOCKBOX_POSITIVES, lambda index: "cluster:lockbox")):
        for symptom, positive_rows in positives.items():
            for index in positive_rows:
                rows.append({"perturbation_id": identifiers[index], "perturbation_type": "gene", "perturbation_label": identifiers[index],
                             "group_id": identifiers[index], "disease_cluster_id": cluster_of_row(index), "symptom": symptom, "relation": "induces",
                             "grade": "A", "weight": 1.0, "in_metabolic_layer": True,
                             "perturbation_nodes": json.dumps([[f"GENE:{identifiers[index]}", -1.0, 1.0]])})
    pd.DataFrame(rows).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    return graph_directory, evidence_directory


class SyntheticLockbox:
    """Every input score_confirmatory.main() reads, written under root, with the arrays the expectations are computed from."""

    def __init__(self, root: Path, with_label_selection: bool = False):
        self.root = root
        self.graph_directory, self.evidence_directory = write_data_layer(root, HIGHER_DEVELOPMENT_DEGREES if with_label_selection else DEGREE_OF_ROW)
        self.label_selection = None
        if with_label_selection:  # a parquet of (perturbation_id, symptom, keep), as experiments/build_label_selection.py writes it
            self.label_selection = root / "label_selection.parquet"
            pairs = [(identifiers[index], symptom) for identifiers, positives in ((DEVELOPMENT_IDS, DEVELOPMENT_POSITIVES), (LOCKBOX_IDS, LOCKBOX_POSITIVES))
                     for symptom, positive_rows in positives.items() for index in positive_rows]
            pd.DataFrame({"perturbation_id": [pair[0] for pair in pairs], "symptom": [pair[1] for pair in pairs],
                          "keep": [pair not in SET_ASIDE_PAIRS for pair in pairs]}).to_parquet(self.label_selection, index=False)
        self.label_selection_sha256 = score_confirmatory.file_sha256(self.label_selection)
        self.lockbox_path = root / "lockbox.json"
        self.lockbox_path.write_text(json.dumps({
            "group_by": GROUP_BY, "label_selection_sha256": self.label_selection_sha256, "perturbation_ids": LOCKBOX_IDS,
            "symptoms_in_the_macro_average": ["anxiety", "fatigue"],
            "evidence_records_sha256": score_confirmatory.file_sha256(self.evidence_directory / "evidence_records.parquet")}))
        self.data = load_experiment_data(self.graph_directory, self.evidence_directory, group_by=GROUP_BY, label_selection=self.label_selection)
        assert self.data.perturbation_ids == DEVELOPMENT_IDS + LOCKBOX_IDS and self.data.symptoms == SYMPTOMS
        self.in_lockbox = read_lockbox(self.lockbox_path, self.data, GROUP_BY, self.evidence_directory)
        self.rows = np.flatnonzero(self.in_lockbox)
        self.outcomes = self.data.outcomes[self.rows]
        assert np.array_equal(self.outcomes, outcome_matrix(LOCKBOX_POSITIVES))
        label_mask = np.ones_like(self.data.outcomes, dtype=bool) if self.data.label_mask is None else self.data.label_mask
        self.mask = label_mask[self.rows]
        self.permutation_of_seed = {seed: degree_stratified_row_permutation(self.data.perturbation_degrees_for_strata, random_seed=seed, partition=self.in_lockbox)
                                    for seed in SEEDS}
        self.permuted_outcomes = {seed: self.data.outcomes[source][self.rows] for seed, source in self.permutation_of_seed.items()}
        self.permuted_masks = {seed: label_mask[source][self.rows] for seed, source in self.permutation_of_seed.items()}
        self.macro_columns = [0, 1]  # anxiety and fatigue, the lockbox file's macro symptoms, with or without the selection
        self.micro_columns = [column for column in range(len(SYMPTOMS)) if (self.data.outcomes * label_mask)[:, column].sum() >= 5]
        self.strata = degree_strata(self.data.perturbation_degrees_for_strata)[self.rows]
        self.baseline_root, self.run_root = root / "baselines", root / "runs"
        self.output_directory, self.markdown_output, self.pathway_test = root / "scored", root / "scored.md", root / "pathway_test.json"
        self.write_baselines()
        self.write_model_runs()
        self.pathway_test.write_text(json.dumps({"models": {TESTED_MODEL: {"p_one_sided": 0.03, "G1_stability_passed": True, "G2_faithfulness_passed": False}}}))

    # ---- baselines: full-length prediction files, as run_baselines.py --score-lockbox writes them ----
    def baseline_predictions(self, name: str, labelling: str, seed: int) -> np.ndarray:
        """popularity: the development base rates on every row, plus a little noise on permuted labels, so that its
        score there is not the score of a constant ranking on the real labels (the permutation keeps each symptom's
        count of positives, so a constant ranking would score the same on both). degree_popularity: the base rates times
        log(1 + degree) on real labels; on permuted labels it predicts the permuted labels themselves, so it is the best
        baseline there and the choice of the best baseline on the real labels is visible."""
        base_rates = self.data.outcomes[~self.in_lockbox].mean(axis=0)
        number_of_rows = len(self.data.perturbation_ids)
        if name == "popularity":
            noise = 0.0 if labelling == "real" else 0.01 * np.random.default_rng(300 + seed).random((number_of_rows, len(SYMPTOMS)))
            return np.tile(base_rates, (number_of_rows, 1)) + 0.001 * seed + noise
        if labelling == "real":
            return np.tile(base_rates, (number_of_rows, 1)) * np.log1p(self.data.perturbation_degrees_for_strata)[:, None]
        return 0.25 + 0.5 * self.data.outcomes[self.permutation_of_seed[seed]]

    def write_baselines(self) -> None:
        for seed in SEEDS:
            directory = self.baseline_root / f"seed{seed}"
            directory.mkdir(parents=True)
            np.save(directory / "permutation_source_rows.npy", self.permutation_of_seed[seed])
            (directory / "perturbation_ids.json").write_text(json.dumps(self.data.perturbation_ids))
            (directory / "results.json").write_text(json.dumps({"lockbox": {"path": str(self.lockbox_path)}}))
            for name in BASELINE_NAMES:
                np.save(directory / f"predictions_lockbox_{name}.npy", self.baseline_predictions(name, "real", seed))
                np.save(directory / f"predictions_lockbox_label_permutation_{name}.npy", self.baseline_predictions(name, "permuted", seed))

    # ---- model runs: lockbox rows only, as run_main_model.py --score-lockbox writes them ----
    def model_predictions(self, model: str, variant: str, seed: int) -> np.ndarray:
        """The tested model ranks every pair right on the real labels and half right on the permuted ones, and on the
        rewired graph it predicts noise. The robustness model ranks each macro symptom right but puts every insomnia
        negative above every other pair, so its macro reading is above zero and its micro reading is not; on the rewired
        graph it puts every negative above every positive, so both of its rewiring readings are above zero."""
        jitter = np.random.default_rng(100 + seed).random(self.outcomes.shape)
        if variant == "rewired":
            if model == TESTED_MODEL:
                return np.random.default_rng(200 + seed).random(self.outcomes.shape)
            return 0.75 - 0.5 * self.outcomes + 0.01 * jitter
        labels = self.outcomes if variant == "real" else self.permuted_outcomes[seed]
        if model == TESTED_MODEL:
            return 0.25 + 0.5 * labels + 0.01 * jitter if variant == "real" else 0.4 + 0.2 * labels * jitter + 0.1 * jitter
        scale_of_column = np.array([0.1, 0.5, 0.9])
        ranked_right = np.array([1.0, 1.0, -1.0])  # insomnia's positives at the bottom of its block
        return scale_of_column + 0.05 * labels * ranked_right + 0.001 * jitter

    def configuration_inputs(self, model: str) -> dict:
        """The descriptor and cell-class files the configuration names, written under the working directory (the scorer
        reads them by the configuration's relative paths) and their hashes, as the trainer records them."""
        arguments = score_confirmatory.expected_run_arguments(model, 0, GROUP_BY, self.lockbox_path)
        hashes = {}
        for key, recorded in (("node_descriptors", "node_descriptors_sha256"), ("cell_class_weights", "cell_class_weights_sha256")):
            if arguments.get(key):
                path = self.root / arguments[key]
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(f"the {key} file the configuration names".encode())
                hashes[recorded] = score_confirmatory.file_sha256(path)
        return hashes

    def run_directory(self, model: str, variant: str, seed: int) -> Path:
        return self.run_root / f"{model}_{GROUP_BY}_confirmatory" / f"lockbox_seed{seed}{score_confirmatory.VARIANT_SUFFIXES[variant]}"

    def run_record(self, model: str, variant: str, seed: int) -> dict:
        record = {"test_perturbation_ids": LOCKBOX_IDS, "lockbox": {"sha256": score_confirmatory.file_sha256(self.lockbox_path)},
                  "label_selection_sha256": self.label_selection_sha256, "labels_permuted": variant == "permuted",
                  "rewiring": {"swaps_per_edge": 50, "undirected_relations": ["catalyzed_by"], "reaction_expression_recomputed": True} if variant == "rewired" else None,
                  "refit": {"epochs": 1}, "arguments": {"keep_large_groups_in_training": True, "seed": seed}, "symptoms": SYMPTOMS,
                  "graph_files_sha256": {name: score_confirmatory.file_sha256(self.graph_directory / f"{name}.parquet") for name in ("nodes", "edges")},
                  "evidence_records_sha256": score_confirmatory.file_sha256(self.evidence_directory / "evidence_records.parquet"),
                  **self.inputs_of_model[model]}
        if variant == "permuted":
            record["permutation_source_rows_sha256"] = array_sha256(self.permutation_of_seed[seed])
        return record

    def write_model_runs(self) -> None:
        self.inputs_of_model = {model: self.configuration_inputs(model) for model in (TESTED_MODEL, ROBUSTNESS_MODEL)}
        for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
            for variant in score_confirmatory.VARIANT_SUFFIXES:
                for seed in SEEDS:
                    directory = self.run_directory(model, variant, seed)
                    directory.mkdir(parents=True)
                    (directory / "DONE").write_text("done\n")
                    (directory / "results.json").write_text(json.dumps(self.run_record(model, variant, seed)))
                    np.save(directory / "test_predictions.npy", self.model_predictions(model, variant, seed))

    def arguments(self, *extra: str) -> list[str]:
        return ["score_confirmatory.py", "--graph-dir", str(self.graph_directory), "--evidence-dir", str(self.evidence_directory),
                "--label-selection", str(self.label_selection or "none"), "--group-by", GROUP_BY, "--lockbox", str(self.lockbox_path), "--run-root", str(self.run_root),
                "--models", TESTED_MODEL, ROBUSTNESS_MODEL, "--baseline-root", str(self.baseline_root), "--baselines", *BASELINE_NAMES,
                "--seeds", *map(str, SEEDS), "--num-bootstrap", str(NUM_BOOTSTRAP), "--bootstrap-seed", str(BOOTSTRAP_SEED),
                "--pathway-test", str(self.pathway_test), "--output-dir", str(self.output_directory), "--markdown-output", str(self.markdown_output), *extra]

    def score(self, monkeypatch, *extra: str) -> dict:
        monkeypatch.setattr(sys, "argv", self.arguments(*extra))
        score_confirmatory.main()
        return json.loads((self.output_directory / "lockbox_scores.json").read_text())

    # ---- the readings recomputed from the module docstring, with scikit-learn's average precision ----
    def labels_and_mask(self, labelling: str, seed: int) -> tuple[np.ndarray, np.ndarray]:
        """The lockbox labels and label mask of a labelling: the real ones, or the rows the seed's permutation moved in."""
        return (self.outcomes, self.mask) if labelling == "real" else (self.permuted_outcomes[seed], self.permuted_masks[seed])

    def reading_scores(self, predictions: np.ndarray, labels: np.ndarray, mask: np.ndarray, rows: np.ndarray | None = None) -> dict[str, float]:
        """The four base readings over the labelled pairs: macro over the lockbox file's symptoms, micro over the symptoms
        with five kept positives in the whole data, and both again after ranking inside the degree strata."""
        rows = np.arange(len(self.rows)) if rows is None else rows
        predictions, labels, mask, strata = predictions[rows], labels[rows], mask[rows], self.strata[rows]
        ranked = rank_normalise_within_groups(predictions, strata)

        def macro(scores):
            values = [average_precision_or_nan(labels[mask[:, column], column], scores[mask[:, column], column]) for column in self.macro_columns]
            values = [value for value in values if not np.isnan(value)]
            return float(np.mean(values)) if values else float("nan")

        def micro(scores):
            labelled = mask[:, self.micro_columns]
            return average_precision_or_nan(labels[:, self.micro_columns][labelled], scores[:, self.micro_columns][labelled])

        return {"macro": macro(predictions), "micro": micro(predictions), "macro_within_degree_strata": macro(ranked), "micro_within_degree_strata": micro(ranked)}

    def seed_mean_scores(self, source, labelling: str, rows: np.ndarray | None = None) -> dict[str, float]:
        per_seed = [self.reading_scores(source(seed), *self.labels_and_mask(labelling, seed), rows) for seed in SEEDS]
        return {reading: float(np.mean([scores[reading] for scores in per_seed])) for reading in per_seed[0]}

    def best_baselines(self) -> dict[str, str]:
        real = {name: self.seed_mean_scores(lambda seed, name=name: self.baseline_predictions(name, "real", seed)[self.rows], "real") for name in BASELINE_NAMES}
        return {reading: max(BASELINE_NAMES, key=lambda name: real[name][reading]) for reading in score_confirmatory.H1_READINGS}

    def per_seed_scores(self, model: str, labelling: str, model_variant: str, rows: np.ndarray | None = None,
                        seeds: list[int] | None = None) -> dict:
        """Per seed: the model's reading scores and every baseline's, on the labelling's labels and the rows given."""
        values = {}
        for seed in (SEEDS if seeds is None else seeds):
            labels, mask = self.labels_and_mask(labelling, seed)
            model_scores = self.reading_scores(self.model_predictions(model, model_variant, seed), labels, mask, rows)
            baseline_scores = {name: self.reading_scores(self.baseline_predictions(name, labelling, seed)[self.rows], labels, mask, rows) for name in BASELINE_NAMES}
            values[seed] = (model_scores, baseline_scores)
        return values

    def h1_differences(self, model: str, rows: np.ndarray | None = None, best: dict[str, str] | None = None,
                       seeds: list[int] | None = None) -> dict[str, float]:
        """The four readings of H1: the seed mean of the model minus the best baseline of each reading, on real labels.
        seeds is the multiset averaged over, which --bootstrap-level seed_and_row draws with replacement."""
        best = self.best_baselines() if best is None else best
        averaged = SEEDS if seeds is None else seeds
        real = self.per_seed_scores(model, "real", "real", rows, sorted(set(averaged)))
        return {reading: float(np.mean([real[seed][0][reading] - real[seed][1][best[reading]][reading] for seed in averaged])) for reading in score_confirmatory.H1_READINGS}

    def expected_differences(self, model: str) -> dict[str, float]:
        """Every reading of the module docstring, on the lockbox rows."""
        best = self.best_baselines()
        real, permuted, rewired = (self.per_seed_scores(model, "real", "real"), self.per_seed_scores(model, "permuted", "permuted"),
                                   self.per_seed_scores(model, "real", "rewired"))
        expected = self.h1_differences(model, best=best)
        for reading in ("macro", "micro"):
            permuted_advantage = np.mean([permuted[seed][0][reading] - permuted[seed][1][best[reading]][reading] for seed in SEEDS])
            expected[f"{reading}_permutation"] = float(expected[reading] - permuted_advantage)
            expected[f"{reading}_rewiring"] = float(np.mean([real[seed][0][reading] - rewired[seed][0][reading] for seed in SEEDS]))
        return expected


@pytest.fixture
def synthetic_lockbox(tmp_path, monkeypatch) -> SyntheticLockbox:
    monkeypatch.chdir(tmp_path)  # the configurations name their descriptor files by relative paths
    return SyntheticLockbox(tmp_path)


@pytest.fixture(scope="module")
def scored_lockbox(tmp_path_factory) -> tuple[SyntheticLockbox, dict]:
    """One scoring of the synthetic lockbox, shared by the tests that only read its output.

    Pinned to --bootstrap-level row, the superseded one-level bootstrap. The registered level is seed_and_row
    (amendment item 55), which draws the seeds afresh in every replicate; the synthetic seeds disagree on purpose, so
    under the registered level this lockbox's intervals have width and its confirmations move. The tests below that
    are about the unit, the percentiles, Holm or the readings are not about the level, and pinning it keeps their seed
    set fixed in every resample so they still assert what they were written to assert. The level has its own tests,
    which score at the registered default.
    """
    root = tmp_path_factory.mktemp("scored_lockbox")
    with pytest.MonkeyPatch.context() as monkeypatch:
        monkeypatch.chdir(root)
        world = SyntheticLockbox(root)
        return world, world.score(monkeypatch, "--bootstrap-level", "row")


# ---------------------------------------------------------------------------------------------------------------------
# main(), end to end
# ---------------------------------------------------------------------------------------------------------------------

def test_main_scores_the_symptoms_with_five_kept_positives_and_reports_each_reading_against_the_best_baseline(scored_lockbox) -> None:
    """The module docstring: macro AUPRC "over the symptoms with five or more kept positives in the lockbox", micro "over
    every scored symptom (five or more kept positives in the whole data)", each reading "the seed mean of a model's
    score minus the score of the best baseline on the same lockbox rows", the permutation reading "(model minus
    baseline on the real labels) minus (model minus the same baseline, both trained and scored on the permuted
    labels)", the rewiring reading "the model on the real graph minus the same model on its rewired graph (real
    labels)", and "The best baseline is chosen per reading by its seed-mean score on the lockbox"."""
    world, output = scored_lockbox
    assert output["macro_symptoms"] == ["anxiety", "fatigue"]  # fatigue has exactly five lockbox positives
    assert output["micro_symptoms"] == SYMPTOMS  # insomnia has exactly five kept positives in the whole data
    best = world.best_baselines()
    assert output["best_baseline"] == best
    assert set(best.values()) == set(BASELINE_NAMES)  # the choice differs between readings, so a wrong choice shows
    permuted_scores = {name: world.seed_mean_scores(lambda seed, name=name: world.baseline_predictions(name, "permuted", seed)[world.rows], "permuted")
                       for name in BASELINE_NAMES}
    assert max(BASELINE_NAMES, key=lambda name: permuted_scores[name]["macro"]) != best["macro"]  # a choice on the permuted labels would differ
    for name in BASELINE_NAMES:
        real_scores = world.seed_mean_scores(lambda seed, name=name: world.baseline_predictions(name, "real", seed)[world.rows], "real")
        assert output["baseline_scores"]["real"][name] == pytest.approx(real_scores)
        assert output["baseline_scores"]["permuted"][name] == pytest.approx(permuted_scores[name])
    assert any(not np.array_equal(world.permuted_outcomes[seed], world.outcomes) for seed in SEEDS)  # the permutation moves lockbox labels
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        expected = world.expected_differences(model)
        reported = {reading: values["difference"] for reading, values in output["models"][model]["readings"].items()}
        assert reported == pytest.approx(expected), model


def test_main_decides_with_the_group_bootstrap_and_reads_each_p_value_by_the_sign_of_its_difference(scored_lockbox) -> None:
    """--bootstrap-unit group "whole groups are drawn with replacement": the lockbox here is one leakage group, so every
    resample is the lockbox itself, each interval is the point difference and p = (1 + #{difference <= 0}) / (B + 1)
    is 1 / (B + 1) above zero and 1 at or below it. p(H1) "is the largest of the four p-values" and p(H2) = "max(p(H1),
    the two rewiring p-values)". The sensitivity reading resamples perturbations, so its intervals are not points."""
    world, output = scored_lockbox
    assert output["bootstrap_unit"] == "group" and output["num_lockbox_groups"] == 1
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        entry = output["models"][model]
        for reading, values in entry["readings"].items():
            assert values["lower_95"] == values["upper_95"] == pytest.approx(values["difference"]), (model, reading)
            assert values["p_one_sided"] == pytest.approx(1 / (NUM_BOOTSTRAP + 1) if values["difference"] > 0 else 1.0), (model, reading)
            assert values["num_resamples_defined"] == NUM_BOOTSTRAP
        assert entry["p_h1"] == max(entry["readings"][reading]["p_one_sided"] for reading in score_confirmatory.H1_READINGS)
        assert entry["p_h2"] == max([entry["p_h1"]] + [entry["readings"][reading]["p_one_sided"] for reading in score_confirmatory.H2_EXTRA_READINGS])
        assert entry["sensitivity_bootstrap"]["unit"] == "perturbation"
        assert entry["sensitivity_bootstrap"]["readings"]["macro"]["lower_95"] < entry["sensitivity_bootstrap"]["readings"]["macro"]["upper_95"]
    robustness = output["models"][ROBUSTNESS_MODEL]["readings"]
    # the robustness model's readings disagree in sign, so the largest p and the smallest differ
    assert robustness["macro"]["difference"] > 0 and robustness["micro"]["difference"] < 0
    assert robustness["macro_rewiring"]["difference"] > 0 and robustness["micro_rewiring"]["difference"] > 0
    assert output["models"][ROBUSTNESS_MODEL]["p_h1"] == 1.0 and output["models"][ROBUSTNESS_MODEL]["p_h2"] == 1.0


def test_main_tests_h1_then_h2_and_p1_by_holm_and_claims_p1_only_behind_both_gates(scored_lockbox) -> None:
    """The module docstring: H1 at --alpha first and, only if H1 is confirmed, H2 and P1 by Holm, "so H2 needs p at or
    below 0.025 unless P1 clears 0.025 first"; "P1 is claimed only behind its stability and faithfulness gates G1 and
    G2"; with no pathway result for a model "the family is H2 alone and H2 faces the full level"."""
    world, output = scored_lockbox
    tested, robustness = output["models"][TESTED_MODEL], output["models"][ROBUSTNESS_MODEL]
    assert tested["complete"] and tested["meets_minimum_differences"] and tested["floors"] == {"macro": float("-inf"), "micro": float("-inf")}
    assert tested["H1_confirmed"] and tested["H2_confirmed"]
    assert tested["second_stage_family"] == ["H2", "P1"]
    assert tested["second_stage_holm"]["H2"] == {"rejected": True, "level": 0.025, "p_one_sided": 0.01}
    assert tested["second_stage_holm"]["P1"] == {"rejected": True, "level": 0.05, "p_one_sided": 0.03}
    assert tested["pathway_gates_passed"] is False and tested["P1_confirmed"] is False  # G2 failed
    assert not robustness["H1_confirmed"] and not robustness["H2_confirmed"]
    assert robustness["second_stage_family"] == ["H2"] and "P1_confirmed" not in robustness
    assert json.loads((world.output_directory / "SCORED").read_text()) == output["scorings"] and len(output["scorings"]) == 1
    assert world.markdown_output.read_text().startswith("# Confirmatory test on the lockbox")


def test_main_resamples_perturbations_for_the_sensitivity_reading_from_the_bootstrap_seed(scored_lockbox) -> None:
    """The sensitivity bootstrap "over single perturbations": num_rows rows drawn with replacement, from a generator
    seeded with --bootstrap-seed plus the unit's position (the deciding unit first). Recomputed draw by draw here, so
    the seed, the draw and the 2.5 and 97.5 percentiles are all checked."""
    world, output = scored_lockbox
    generator = np.random.default_rng(BOOTSTRAP_SEED + 1)
    best = world.best_baselines()
    resampled = {reading: [] for reading in score_confirmatory.H1_READINGS}
    for _ in range(NUM_BOOTSTRAP):
        rows = generator.integers(0, len(world.rows), len(world.rows))
        for reading, value in world.h1_differences(TESTED_MODEL, rows, best).items():
            resampled[reading].append(value)
    sensitivity = output["models"][TESTED_MODEL]["sensitivity_bootstrap"]
    for reading, values in resampled.items():
        values = np.array(values)
        finite = values[np.isfinite(values)]
        assert sensitivity["readings"][reading]["lower_95"] == pytest.approx(np.quantile(finite, 0.025)), reading
        assert sensitivity["readings"][reading]["upper_95"] == pytest.approx(np.quantile(finite, 0.975)), reading
        assert sensitivity["readings"][reading]["p_one_sided"] == pytest.approx((1 + np.sum(finite <= 0)) / (finite.size + 1)), reading
    assert sensitivity["p_h1"] == max(sensitivity["readings"][reading]["p_one_sided"] for reading in score_confirmatory.H1_READINGS)


def test_main_averages_the_seeds_inside_each_resample_under_the_superseded_row_level(scored_lockbox) -> None:
    """--bootstrap-level row reproduces the reading this scorer wrote until 24 December 2026 and is not the registered
    rule. The synthetic lockbox is one leakage group, so every group resample is the lockbox itself; with the seeds
    averaged inside each resample every deciding interval collapses to its point difference, which is what
    docs/preregistration.md line 221 described before amendment item 55 corrected it."""
    world, output = scored_lockbox
    assert output["bootstrap_level"] == "row"
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        for reading, values in output["models"][model]["readings"].items():
            assert values["lower_95"] == values["upper_95"] == pytest.approx(values["difference"]), (model, reading)


def test_the_registered_level_adds_the_seed_variance_and_moves_no_point_estimate(tmp_path, monkeypatch) -> None:
    """The registered rule bootstrap_level is seed_and_row (amendment item 55), so a run naming no level resamples the
    seeds. Scored both ways on one world, the property is Var_both = Var_row + E[within-resample seed variance] / S:
    every standard error is at least as large, at least one strictly so where the seeds disagree on that reading, and
    no point estimate moves, since the point estimate stays the plain mean over the five seeds either way. Readings
    whose per-seed values agree are unchanged, which is why this does not assert width on a named reading."""
    monkeypatch.chdir(tmp_path)
    world = SyntheticLockbox(tmp_path)
    registered = world.score(monkeypatch)
    one_level = world.score(monkeypatch, "--bootstrap-level", "row", "--rescore")
    assert registered["bootstrap_level"] == "seed_and_row" and one_level["bootstrap_level"] == "row"
    wider = 0
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        for reading in score_confirmatory.ALL_READINGS:
            both, row = registered["models"][model]["readings"][reading], one_level["models"][model]["readings"][reading]
            assert both["difference"] == pytest.approx(row["difference"]), (model, reading)
            if np.isfinite(both["standard_error"]) and np.isfinite(row["standard_error"]):
                assert both["standard_error"] >= row["standard_error"] - 1e-12, (model, reading)
                wider += both["standard_error"] > row["standard_error"] + 1e-9
            elif np.isfinite(both["standard_error"]):
                wider += 1  # the one-level distribution had no spread at all and this one does
    assert wider, "the synthetic seeds disagree somewhere, so some reading must gain width"


def test_main_resamples_the_seeds_with_the_rows_under_seed_and_row_and_keeps_the_point_estimate(synthetic_lockbox, monkeypatch) -> None:
    """--bootstrap-level seed_and_row is the two-level bootstrap of closed decision 9.38 and of
    docs/preregistration.md lines 806 to 807: "resamples the five composite seeds and the leakage groups in each
    replicate, reusing per-seed predictions with no retraining". Recomputed draw by draw here, so the order of the two
    draws inside a replicate (rows first, then as many seed positions as there are seeds, from the same generator) and
    the percentiles are all checked. The point estimate stays the plain mean over the five seeds."""
    world = synthetic_lockbox
    output = world.score(monkeypatch, "--bootstrap-level", "seed_and_row")
    assert output["bootstrap_level"] == "seed_and_row"
    best = world.best_baselines()
    generator = np.random.default_rng(BOOTSTRAP_SEED)
    resampled = {reading: [] for reading in score_confirmatory.H1_READINGS}
    for _ in range(NUM_BOOTSTRAP):
        rows = np.concatenate([np.arange(len(world.rows))])            # one leakage group, so the draw is the lockbox
        generator.integers(0, 1, 1)                                    # the group draw the scorer makes first
        drawn = [SEEDS[i] for i in generator.integers(0, len(SEEDS), len(SEEDS))]
        for reading, value in world.h1_differences(TESTED_MODEL, rows, best, drawn).items():
            resampled[reading].append(value)
    entry = output["models"][TESTED_MODEL]
    for reading, values in resampled.items():
        values = np.array(values)
        finite = values[np.isfinite(values)]
        assert entry["readings"][reading]["lower_95"] == pytest.approx(np.quantile(finite, 0.025)), reading
        assert entry["readings"][reading]["upper_95"] == pytest.approx(np.quantile(finite, 0.975)), reading
        assert entry["readings"][reading]["p_one_sided"] == pytest.approx((1 + np.sum(finite <= 0)) / (finite.size + 1)), reading
    assert entry["readings"]["macro"]["difference"] == pytest.approx(world.h1_differences(TESTED_MODEL, best=best)["macro"])


def test_main_reports_effect_sizes_under_both_divisors_of_decision_9_38(scored_lockbox) -> None:
    """Closed decision 9.38 registers effect sizes in standard errors "in two versions ... a shared divisor, the
    largest median standard error over the closed registered baseline set and the tested models ... and a per-model
    divisor, each model against its own. Neither version enters the decision." The shared divisor is the largest
    DEFINED median, so it is at least every other defined median and is attributed to whatever it came from. On a
    one-group lockbox every resample is the lockbox itself, so every standard error is undefined and the divisor is
    too, which this asserts rather than works around. The effect sizes must move no decision: p(H1) is still read from
    the p-values alone."""
    world, output = scored_lockbox
    divisors = output["effect_size_divisors"]
    medians = divisors["median_standard_error_over_the_base_readings"]
    assert set(medians) == {f"baseline:{name}" for name in BASELINE_NAMES} | {f"model:{TESTED_MODEL}", f"model:{ROBUSTNESS_MODEL}"}
    defined = {name: value for name, value in medians.items() if np.isfinite(value)}
    if defined:
        assert divisors["shared"] == pytest.approx(max(defined.values()))
        assert medians[divisors["shared_taken_from"]] == pytest.approx(divisors["shared"])
        for name, value in defined.items():
            assert value <= divisors["shared"] or value == pytest.approx(divisors["shared"]), name
    else:
        assert np.isnan(divisors["shared"]) and divisors["shared_taken_from"] is None
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        entry = output["models"][model]
        for reading, values in entry["readings"].items():
            sizes = entry["effect_sizes"][reading]
            if np.isfinite(values["standard_error"]) and values["standard_error"] > 0:
                assert sizes["in_own_standard_errors"] == pytest.approx(values["difference"] / values["standard_error"]), (model, reading)
            else:
                assert np.isnan(sizes["in_own_standard_errors"]), (model, reading)
            if np.isfinite(divisors["shared"]) and divisors["shared"] > 0:
                assert sizes["in_shared_standard_errors"] == pytest.approx(values["difference"] / divisors["shared"]), (model, reading)
            else:
                assert np.isnan(sizes["in_shared_standard_errors"]), (model, reading)
        assert entry["p_h1"] == max(entry["readings"][reading]["p_one_sided"] for reading in score_confirmatory.H1_READINGS)


def test_main_reads_every_reading_over_the_labelled_pairs_of_a_label_selection(tmp_path, monkeypatch) -> None:
    """With a label selection, "five or more kept positives" counts the kept pairs only, and a pair the selection set
    aside is neither a positive nor a negative in any reading, on the real labels or on the permuted ones (the mask
    moves with its row). Here the selection sets aside a lockbox anxiety positive and a development insomnia positive,
    which leaves insomnia four kept positives and takes it out of the micro average. The development genes have higher
    degrees here, so ranking within the strata of all perturbations differs from ranking within the lockbox's own."""
    monkeypatch.chdir(tmp_path)
    world = SyntheticLockbox(tmp_path, with_label_selection=True)
    assert world.micro_columns == [0, 1] and not world.mask.all()
    output = world.score(monkeypatch, "--num-bootstrap", "9")
    assert output["label_selection_sha256"] == world.label_selection_sha256
    assert output["macro_symptoms"] == ["anxiety", "fatigue"] and output["micro_symptoms"] == ["anxiety", "fatigue"]
    assert output["best_baseline"] == world.best_baselines()
    assert any(not np.array_equal(world.permuted_masks[seed], world.mask) for seed in SEEDS)  # the permutation moves the set-aside pair
    lockbox_degrees = world.data.perturbation_degrees_for_strata[world.rows]
    assert not np.array_equal(world.strata, degree_strata(lockbox_degrees))  # strata of all perturbations, not of the lockbox alone
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        reported = {reading: values["difference"] for reading, values in output["models"][model]["readings"].items()}
        assert reported == pytest.approx(world.expected_differences(model)), model


def test_main_scores_the_lockbox_once_unless_rescore_is_passed(synthetic_lockbox, monkeypatch) -> None:
    """"The lockbox is scored once. A SCORED marker records when; a second scoring needs --rescore and is listed in the output." """
    first = synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9")
    with pytest.raises(SystemExit, match="scored already"):
        synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9")
    second = synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9", "--rescore")
    assert len(first["scorings"]) == 1 and len(second["scorings"]) == 2 and second["scorings"][0] == first["scorings"][0]
    assert json.loads((synthetic_lockbox.output_directory / "SCORED").read_text()) == second["scorings"]


def test_main_counts_a_difference_at_its_fixed_floor_as_reaching_it(synthetic_lockbox, monkeypatch) -> None:
    """H1 needs "the macro and the micro difference each reach their floor": a difference equal to its floor reaches it
    (--floor-rule fixed, kept so an earlier reading can be reproduced)."""
    point = synthetic_lockbox.expected_differences(TESTED_MODEL)
    observed = synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9")["models"][TESTED_MODEL]["readings"]
    floors = [repr(observed["macro"]["difference"]), repr(observed["micro"]["difference"])]
    assert [float(value) for value in floors] == pytest.approx([point["macro"], point["micro"]])
    entry = synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9", "--rescore", "--floor-rule", "fixed",
                                    "--minimum-macro-difference", floors[0], "--minimum-micro-difference", floors[1])["models"][TESTED_MODEL]
    assert entry["floors"] == {"macro": float(floors[0]), "micro": float(floors[1])} and entry["meets_minimum_differences"] is True


def break_baseline_permutation(world: SyntheticLockbox) -> None:
    np.save(world.baseline_root / "seed1" / "permutation_source_rows.npy", np.arange(len(world.data.perturbation_ids)))


def break_baseline_perturbations(world: SyntheticLockbox) -> None:
    (world.baseline_root / "seed0" / "perturbation_ids.json").write_text(json.dumps(world.data.perturbation_ids[::-1]))


def break_baseline_lockbox(world: SyntheticLockbox) -> None:
    (world.baseline_root / "seed0" / "results.json").write_text(json.dumps({"lockbox": {"path": str(world.root / "another_lockbox.json")}}))


def break_macro_list(world: SyntheticLockbox) -> None:
    lockbox = json.loads(world.lockbox_path.read_text())
    world.lockbox_path.write_text(json.dumps({**lockbox, "symptoms_in_the_macro_average": ["anxiety"]}))


def remove_a_done_marker(world: SyntheticLockbox) -> None:
    (world.run_directory(ROBUSTNESS_MODEL, "rewired", 1) / "DONE").unlink()


def rewrite_run_record(world: SyntheticLockbox, change: dict, model: str = TESTED_MODEL, variant: str = "real", seed: int = 0) -> None:
    (world.run_directory(model, variant, seed) / "results.json").write_text(json.dumps({**world.run_record(model, variant, seed), **change}))


@pytest.mark.parametrize("break_input, refusal", [
    (break_baseline_permutation, "holds another permutation than seed 1 draws"),
    (break_baseline_perturbations, "holds other perturbations"),
    (break_baseline_lockbox, "scored lockbox"),
    (break_macro_list, "macro symptoms differ from the counts in the data"),
    (remove_a_done_marker, "lockbox_seed1_rewired: not finished"),
    (lambda world: rewrite_run_record(world, {"refit": None}), "lockbox_seed0: trained without the refit"),
    (lambda world: rewrite_run_record(world, {"evidence_records_sha256": "another evidence table"}), "lockbox_seed0: trained on other input files than those scored"),
    (lambda world: rewrite_run_record(world, {"permutation_source_rows_sha256": "another permutation"}, variant="permuted", seed=1),
     "lockbox_seed1_permuted: its label permutation differs"),
    (lambda world: rewrite_run_record(world, {"arguments": {"keep_large_groups_in_training": True, "seed": 0}}, seed=1),
     "lockbox_seed1: trained with other arguments than its configuration: seed 0 .expected 1."),
], ids=["baseline_permutation", "baseline_perturbations", "baseline_lockbox", "macro_list", "missing_run", "no_refit", "other_evidence",
        "other_permutation", "other_seed"])
def test_main_stops_before_writing_anything_when_an_input_is_not_the_one_scored(synthetic_lockbox, monkeypatch, break_input, refusal) -> None:
    """The module docstring: "With a missing or refused run the scorer stops before writing anything, so the run can be
    resumed"; the baselines must hold the permutation the scorer draws, the lockbox's perturbations and lockbox, and the
    lockbox file's macro symptoms must be the counts in the data."""
    break_input(synthetic_lockbox)
    with pytest.raises(SystemExit, match=refusal):
        synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9")
    assert not (synthetic_lockbox.output_directory / "lockbox_scores.json").exists() and not (synthetic_lockbox.output_directory / "SCORED").exists()


def test_main_scores_an_incomplete_model_only_with_allow_incomplete_and_does_not_confirm_it(synthetic_lockbox, monkeypatch) -> None:
    """--allow-incomplete: "score although a model has a missing or refused run (that model is then not confirmed)"."""
    remove_a_done_marker(synthetic_lockbox)
    output = synthetic_lockbox.score(monkeypatch, "--num-bootstrap", "9", "--allow-incomplete")
    robustness = output["models"][ROBUSTNESS_MODEL]
    assert robustness["complete"] is False and robustness["H1_confirmed"] is False and robustness["H2_confirmed"] is False
    assert len(robustness["missing_runs"]) == 1 and robustness["missing_runs"][0].endswith("lockbox_seed1_rewired: not finished")
    assert "readings" not in robustness and output["models"][TESTED_MODEL]["complete"] is True
    assert output["scorings"][-1]["incomplete_allowed"] is True


def test_main_resamples_the_label_mask_with_the_rows_in_the_perturbation_bootstrap(tmp_path, monkeypatch) -> None:
    """The module docstring: the paired bootstrap draws "the same resampled rows for every model, seed, baseline and
    labelling", the sensitivity reading over single perturbations is drawn the same way, and a pair the selection set
    aside is neither a positive nor a negative, so the label mask is drawn with its rows. The sensitivity bootstrap is
    recomputed draw by draw, as in test_main_resamples_perturbations_for_the_sensitivity_reading_from_the_bootstrap_seed,
    on the world with a label selection (the one-group deciding bootstrap draws the lockbox itself, where a mask left in
    place would not show). Added by the independent check of 28 November 2026: a mutant that kept the mask in place
    survived every test file that imports the script. Pinned to --bootstrap-level row, because the registered level
    draws seeds in the same generator as the rows and this recompute is of the rows alone; the subject here is the
    mask, not the level."""
    monkeypatch.chdir(tmp_path)
    world = SyntheticLockbox(tmp_path, with_label_selection=True)
    output = world.score(monkeypatch, "--num-bootstrap", "19", "--bootstrap-level", "row")
    generator = np.random.default_rng(BOOTSTRAP_SEED + 1)
    best = world.best_baselines()
    resampled = {reading: [] for reading in score_confirmatory.H1_READINGS}
    for _ in range(19):
        rows = generator.integers(0, len(world.rows), len(world.rows))
        for reading, value in world.h1_differences(TESTED_MODEL, rows, best).items():
            resampled[reading].append(value)
    sensitivity = output["models"][TESTED_MODEL]["sensitivity_bootstrap"]["readings"]
    for reading, values in resampled.items():
        finite = np.array(values)[np.isfinite(values)]
        assert sensitivity[reading]["lower_95"] == pytest.approx(np.quantile(finite, 0.025)), reading
        assert sensitivity[reading]["upper_95"] == pytest.approx(np.quantile(finite, 0.975)), reading


def test_main_reports_each_model_score_on_its_own_runs_and_labels(scored_lockbox) -> None:
    """Beside the differences the output reports the model's own seed-mean score of each reading for each variant (the
    real runs, the permuted runs on the permuted labels, the rewired runs on the real labels) and its score per seed on
    the real runs. Added by the independent check of 28 November 2026: mutants that reported the real runs for every
    variant, or the rewired runs as the real ones, survived every test file that imports the script."""
    world, output = scored_lockbox
    labelling_of_variant = {"real": "real", "permuted": "permuted", "rewired": "real"}
    for model in (TESTED_MODEL, ROBUSTNESS_MODEL):
        entry = output["models"][model]
        for variant, labelling in labelling_of_variant.items():
            per_seed = world.per_seed_scores(model, labelling, variant)
            expected = {reading: float(np.mean([per_seed[seed][0][reading] for seed in SEEDS])) for reading in score_confirmatory.H1_READINGS}
            assert entry["model_scores"][variant] == pytest.approx(expected), (model, variant)
        real = world.per_seed_scores(model, "real", "real")
        assert entry["seed_scores_real"] == {str(seed): pytest.approx(real[seed][0]) for seed in SEEDS}, model


def test_main_writes_each_reading_and_decision_into_its_cell_of_the_markdown_table(synthetic_lockbox, monkeypatch) -> None:
    """The markdown table carries the result a reader sees, one row per model. Here the tested model's rewired runs predict
    what its real runs predict, so both rewiring differences are zero and their p-values 1: H1 is confirmed (p(H1) =
    1 / (B + 1)) and H2 is not (p(H2) = 1). Holm then tests P1's p-value (0.03), the smaller, at 0.025 first, fails it and
    stops, so H2 faced the full 0.05 and P1 is not claimed. Each cell is checked against lockbox_scores.json. Added by the
    independent check of 28 November 2026: mutants that wrote p(H2) in the p(H1) cell, or P1's level in the "level H2
    faced" cell, survived every test file that imports the script."""
    world = synthetic_lockbox
    for seed in SEEDS:
        np.save(world.run_directory(TESTED_MODEL, "rewired", seed) / "test_predictions.npy", world.model_predictions(TESTED_MODEL, "real", seed))
    entry = world.score(monkeypatch)["models"][TESTED_MODEL]
    assert entry["readings"]["macro_rewiring"]["difference"] == entry["readings"]["micro_rewiring"]["difference"] == 0.0
    assert entry["H1_confirmed"] and not entry["H2_confirmed"] and entry["p_h1"] == pytest.approx(1 / (NUM_BOOTSTRAP + 1)) and entry["p_h2"] == 1.0
    assert entry["second_stage_holm"]["P1"] == {"rejected": False, "level": 0.025, "p_one_sided": 0.03} and entry["second_stage_holm"]["H2"]["level"] == 0.05
    lines = world.markdown_output.read_text().splitlines()
    header = next(line for line in lines if line.startswith("| model | complete |"))
    columns = [cell.strip() for cell in header.strip("|").split("|")]
    row = next(line for line in lines if line.startswith(f"| {TESTED_MODEL} |"))
    cells = dict(zip(columns, [cell.strip() for cell in row.strip("|").split("|")], strict=True))
    for reading, column in zip(score_confirmatory.ALL_READINGS, columns[2:10], strict=True):
        values = entry["readings"][reading]
        assert cells[column] == f"{values['difference']:+.3f} [{values['lower_95']:+.3f}, {values['upper_95']:+.3f}]", column
    assert (cells["complete"], cells["p(H1)"], cells["H1 confirmed"], cells["p(H2)"], cells["level H2 faced"], cells["H2 confirmed"]) == (
        "yes", f"{1 / (NUM_BOOTSTRAP + 1):.4f}", "yes", "1.0000", "0.0500", "no")
    assert (cells["p(P1)"], cells["P1 gates"], cells["P1 confirmed"]) == ("0.0300", "failed", "no")


# ---------------------------------------------------------------------------------------------------------------------
# the helpers
# ---------------------------------------------------------------------------------------------------------------------

def test_average_precision_is_nan_without_a_positive_or_a_negative_and_divides_by_nothing_on_the_way() -> None:
    """macro_auprc: "a column with no positive or no negative in the rows is skipped", which average_precision signals
    with NaN; an all-positive column is undefined too (there is nothing to rank above). Run with warnings as errors, so
    a NaN reached by dividing zero by zero does not pass for the check."""
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert np.isnan(score_confirmatory.average_precision(np.array([0.3, 0.2, 0.1]), np.array([1.0, 1.0, 1.0])))
        assert np.isnan(score_confirmatory.average_precision(np.array([0.3, 0.2, 0.1]), np.array([0.0, 0.0, 0.0])))
        assert np.isnan(score_confirmatory.average_precision(np.array([]), np.array([])))


def test_macro_auprc_skips_an_undefined_column_and_reads_nan_when_no_column_is_left() -> None:
    predictions = np.array([[0.9, 0.1, 0.5], [0.2, 0.8, 0.4], [0.4, 0.3, 0.6]])
    outcomes = np.array([[1.0, 0.0, 1.0], [0.0, 1.0, 1.0], [0.0, 0.0, 1.0]])  # the third column is all positive
    mask = np.ones_like(outcomes, dtype=bool)
    expected = np.mean([average_precision_score(outcomes[:, column], predictions[:, column]) for column in (0, 1)])
    assert score_confirmatory.macro_auprc(predictions, outcomes, mask, [0, 1, 2]) == pytest.approx(expected)
    assert np.isnan(score_confirmatory.macro_auprc(predictions, outcomes, mask, [2]))
    no_pair_labelled = np.zeros_like(mask)
    assert np.isnan(score_confirmatory.macro_auprc(predictions, outcomes, no_pair_labelled, [0, 1]))


def test_h1_is_confirmed_at_a_p_value_equal_to_alpha() -> None:
    """H1 is a single test "at one-sided --alpha", read as the family's levels are ("H2 needs p at or below 0.025"): a
    p-value at the level rejects."""
    assert score_confirmatory.confirmatory_decisions(True, 0.05, 0.5, True, 0.05)["H1_confirmed"] is True
    assert score_confirmatory.confirmatory_decisions(True, 0.05 + 1e-9, 0.5, True, 0.05)["H1_confirmed"] is False


def test_h1_needs_a_complete_model_and_both_floors_besides_its_p_value() -> None:
    """confirmatory_decisions: H1 is confirmed only for a complete model whose differences meet the floors and whose p
    is at or below alpha; failing H1 leaves the second stage unentered, so H2 is not confirmed however small its p."""
    for complete, meets_minimum_differences in ((False, True), (True, False)):
        decisions = score_confirmatory.confirmatory_decisions(complete, 0.001, 0.001, meets_minimum_differences, 0.05)
        assert decisions["H1_confirmed"] is False and decisions["H2_confirmed"] is False, (complete, meets_minimum_differences)
    assert score_confirmatory.confirmatory_decisions(True, 0.001, 0.001, True, 0.05)["H2_confirmed"] is True


def test_holm_rejects_at_its_level_and_stops_at_the_first_failure() -> None:
    """holm_rejections: "the i-th of m is tested at alpha / (m - i)", and "the first failure stops the procedure and
    every larger p-value stays unrejected"; a p-value equal to its level is rejected (p <= level)."""
    at_the_level = score_confirmatory.holm_rejections({"H2": 0.025, "P1": 0.5}, 0.05)
    assert at_the_level["H2"] == {"rejected": True, "level": 0.025, "p_one_sided": 0.025}
    assert at_the_level["P1"] == {"rejected": False, "level": 0.05, "p_one_sided": 0.5}
    stopped = score_confirmatory.holm_rejections({"H2": 0.03, "P1": 0.04}, 0.05)  # P1 alone would clear its level, 0.05
    assert stopped["H2"]["rejected"] is False and stopped["P1"]["rejected"] is False and stopped["P1"]["level"] == 0.05


def test_the_registered_floor_rule_none_sets_no_floor_and_an_undefined_difference_still_fails() -> None:
    """model_floors: none is "minus infinity, so no magnitude bar applies", and "A NaN difference still fails, because
    NaN >= -inf is False"."""
    readings = {"macro": {"difference": -0.2, "lower_95": -0.3, "upper_95": -0.1}, "micro": {"difference": float("nan"), "lower_95": 0.0, "upper_95": 0.0}}
    floors = score_confirmatory.model_floors(readings, "none", 0.005, {"macro": 0.032, "micro": 0.043})
    assert floors == {"macro": float("-inf"), "micro": float("-inf")}
    assert readings["macro"]["difference"] >= floors["macro"] and not readings["micro"]["difference"] >= floors["micro"]


def test_the_perturbation_bootstrap_can_draw_every_row_and_the_group_bootstrap_draws_as_many_groups_as_the_lockbox_holds() -> None:
    """bootstrap_rows: "unit "perturbation" draws num_rows rows with replacement; unit "group" draws as many leakage
    groups as the lockbox holds, with replacement, and takes every row of each drawn group"."""
    generator = np.random.default_rng(0)
    drawn_rows = np.concatenate([score_confirmatory.bootstrap_rows("perturbation", [], 4, generator) for _ in range(200)])
    assert set(drawn_rows.tolist()) == {0, 1, 2, 3}
    members_of_group = [np.array([0, 1, 2]), np.array([3]), np.array([4, 5])]
    first_row_of_group = {0, 3, 4}
    drawn_groups = set()
    for _ in range(200):
        rows = score_confirmatory.bootstrap_rows("group", members_of_group, 6, generator)
        first_rows = [row for row in rows.tolist() if row in first_row_of_group]
        assert len(first_rows) == len(members_of_group)  # one first row per drawn group
        drawn_groups.update(first_rows)
    assert drawn_groups == first_row_of_group
    with pytest.raises(ValueError, match="unknown bootstrap unit"):
        score_confirmatory.bootstrap_rows("symptom", members_of_group, 6, generator)


def test_one_sided_p_counts_a_zero_difference_against_the_model_and_is_one_without_a_defined_resample() -> None:
    """The module docstring: "one-sided p = (1 + #{resampled difference <= 0}) / (B + 1)", over the resamples where the
    difference is defined; with none defined nothing supports the model."""
    assert score_confirmatory.one_sided_p(np.array([0.0, 0.1, 0.2])) == pytest.approx(2 / 4)
    assert score_confirmatory.one_sided_p(np.array([0.1, 0.2, 0.3])) == pytest.approx(1 / 4)
    assert score_confirmatory.one_sided_p(np.array([np.nan, np.nan])) == 1.0


def test_file_sha256_is_none_for_a_model_without_a_file() -> None:
    """file_sha256: "None for no path (a model without descriptors or cell-class weights)"."""
    assert score_confirmatory.file_sha256(None) is None and score_confirmatory.file_sha256("") is None


def write_run(directory: Path, record: dict, predictions: np.ndarray, done: bool = True) -> Path:
    directory.mkdir(parents=True)
    if done:
        (directory / "DONE").write_text("done\n")
    (directory / "results.json").write_text(json.dumps(record))
    np.save(directory / "test_predictions.npy", predictions)
    return directory


RUN_OF_THE_LOCKBOX = {"test_perturbation_ids": ["P1", "P2"], "lockbox": {"sha256": "lock"}, "label_selection_sha256": "selection", "labels_permuted": False,
                      "rewiring": None, "refit": {"epochs": 3}, "arguments": {"keep_large_groups_in_training": True, "seed": 0}, "symptoms": ["a", "b", "c"]}
REWIRED = {"swaps_per_edge": 50, "undirected_relations": ["binds"], "reaction_expression_recomputed": {"reactions": 1}}


@pytest.mark.parametrize("change, variant, done, predictions_shape, reason", [
    ({}, "real", True, (2, 3), "ok"),
    ({}, "real", False, (2, 3), "not finished"),
    ({"test_perturbation_ids": ["P2", "P1"]}, "real", True, (2, 3), "scored other perturbations than the lockbox"),
    ({"lockbox": {"sha256": "another lockbox"}}, "real", True, (2, 3), "trained against another lockbox file"),
    ({"label_selection_sha256": "another selection"}, "real", True, (2, 3), "trained on another label selection"),
    ({"rewiring": REWIRED}, "real", True, (2, 3), "its controls do not match the variant"),
    ({}, "rewired", True, (2, 3), "its controls do not match the variant"),
    ({"labels_permuted": True}, "real", True, (2, 3), "its controls do not match the variant"),
    ({}, "permuted", True, (2, 3), "its controls do not match the variant"),
    ({"rewiring": REWIRED}, "rewired", True, (2, 3), "ok"),
    ({"rewiring": {**REWIRED, "reaction_expression_recomputed": None}}, "rewired", True, (2, 3),
     "its reactions kept the real graph's expression (--recompute-reaction-expression-on-rewired-graph)"),
    ({"arguments": {"keep_large_groups_in_training": True, "seed": 1}}, "real", True, (2, 3),
     "trained with other arguments than its configuration: seed 1 (expected 0)"),
    ({}, "real", True, (3, 3), "predictions of shape (3, 3)"),
], ids=["as_configured", "no_done_marker", "other_perturbations", "other_lockbox", "other_selection", "real_run_rewired", "rewired_run_not_rewired",
        "real_run_permuted", "permuted_run_not_permuted", "rewired_as_configured", "real_reaction_expression", "other_seed", "one_row_too_many"])
def test_read_model_run_refuses_a_run_that_is_not_the_lockbox_run_it_stands_for(tmp_path, change, variant, done, predictions_shape, reason) -> None:
    """read_model_run's docstring, one condition at a time."""
    directory = write_run(tmp_path / "run", {**RUN_OF_THE_LOCKBOX, **change}, np.zeros(predictions_shape), done=done)
    predictions, refusal = score_confirmatory.read_model_run(directory, ["P1", "P2"], "lock", "selection", variant, symptoms=["a", "b", "c"],
                                                             rewiring_swaps_per_edge=50, expected_arguments={"keep_large_groups_in_training": True, "seed": 0},
                                                             require_symmetric_rewiring=True, require_rewired_reaction_expression=True)
    assert refusal == reason and (predictions is None) == (reason != "ok")
