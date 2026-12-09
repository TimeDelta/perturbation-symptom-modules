"""Synthetic end-to-end harness for experiments/score_confirmatory.main(): toy data, toy lockbox, toy baseline and model
run directories, with load_experiment_data and read_lockbox replaced in the scorer's namespace. Nothing under the repository
is written: every path is under the scratch directory given as the first argument."""
import json, sys, hashlib
from pathlib import Path
from types import SimpleNamespace
import numpy as np

sys.path.insert(0, "experiments")
import score_confirmatory as sc
from mechanistic_pathway_learning.evaluation.negative_controls import degree_stratified_row_permutation
from run_main_model import array_sha256

TOY_MODEL = "toy_configuration"


def build(root: Path, model_predictions_of_seed, baseline_predictions_of_name, outcomes, in_lockbox, group_ids, degrees, seeds,
          macro_symptoms, symptoms):
    root.mkdir(parents=True, exist_ok=True)
    sc.CONFIGURATIONS[TOY_MODEL] = ["--keep-large-groups-in-training", "--refit-on-validation"]
    perturbation_ids = [f"p{i}" for i in range(len(outcomes))]
    data = SimpleNamespace(perturbation_ids=perturbation_ids, symptoms=symptoms, outcomes=outcomes.astype(float), label_mask=None,
                           group_ids=group_ids, perturbation_degrees_for_strata=degrees.astype(float))
    sc.load_experiment_data = lambda *a, **k: data
    sc.read_lockbox = lambda *a, **k: in_lockbox
    graph_dir, evidence_dir = root / "graph", root / "evidence"
    graph_dir.mkdir(exist_ok=True); evidence_dir.mkdir(exist_ok=True)
    for name in ("nodes", "edges"):
        (graph_dir / f"{name}.parquet").write_bytes(name.encode())
    (evidence_dir / "evidence_records.parquet").write_bytes(b"evidence")
    lockbox = root / "lockbox.json"
    lockbox.write_text(json.dumps({"symptoms_in_the_macro_average": macro_symptoms}))
    lockbox_sha = hashlib.sha256(lockbox.read_bytes()).hexdigest()
    rows = np.flatnonzero(in_lockbox)
    lockbox_ids = [perturbation_ids[i] for i in rows]
    baseline_root = root / "baselines"
    for seed in seeds:
        directory = baseline_root / f"seed{seed}"
        directory.mkdir(parents=True, exist_ok=True)
        source_row = degree_stratified_row_permutation(data.perturbation_degrees_for_strata, random_seed=seed, partition=in_lockbox)
        np.save(directory / "permutation_source_rows.npy", source_row)
        (directory / "perturbation_ids.json").write_text(json.dumps(perturbation_ids))
        (directory / "results.json").write_text(json.dumps({"lockbox": {"path": str(lockbox)}}))
        for name, predictions in baseline_predictions_of_name.items():
            for infix in ("lockbox", "lockbox_label_permutation"):
                np.save(directory / f"predictions_{infix}_{name}.npy", predictions)
    run_root = root / "runs"
    model_directory = run_root / f"{TOY_MODEL}_disease_cluster_and_targets_confirmatory"
    hashes = {"graph_files_sha256": {name: sc.file_sha256(graph_dir / f"{name}.parquet") for name in ("nodes", "edges")},
              "evidence_records_sha256": sc.file_sha256(evidence_dir / "evidence_records.parquet"),
              "node_descriptors_sha256": None, "cell_class_weights_sha256": None}
    for seed in seeds:
        expected = sc.expected_run_arguments(TOY_MODEL, seed, "disease_cluster_and_targets", lockbox)
        source_row = degree_stratified_row_permutation(data.perturbation_degrees_for_strata, random_seed=seed, partition=in_lockbox)
        for variant, suffix in sc.VARIANT_SUFFIXES.items():
            directory = model_directory / f"lockbox_seed{seed}{suffix}"
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "DONE").write_text("")
            results = {"test_perturbation_ids": lockbox_ids, "lockbox": {"sha256": lockbox_sha}, "label_selection_sha256": None,
                       "labels_permuted": variant == "permuted",
                       "rewiring": ({"swaps_per_edge": 50, "undirected_relations": [1], "reaction_expression_recomputed": True} if variant == "rewired" else None),
                       "refit": {"epochs": 3}, "arguments": expected, "symptoms": symptoms, **hashes,
                       "permutation_source_rows_sha256": array_sha256(source_row) if variant == "permuted" else None}
            (directory / "results.json").write_text(json.dumps(results))
            np.save(directory / "test_predictions.npy", model_predictions_of_seed(seed, variant)[rows])
    return dict(graph_dir=graph_dir, evidence_dir=evidence_dir, lockbox=lockbox, baseline_root=baseline_root, run_root=run_root)


def run(paths, root: Path, seeds, baselines, extra=()):
    output_dir = root / "out"
    sys.argv = ["score_confirmatory.py", "--graph-dir", str(paths["graph_dir"]), "--evidence-dir", str(paths["evidence_dir"]),
                "--label-selection", "none", "--lockbox", str(paths["lockbox"]), "--run-root", str(paths["run_root"]),
                "--models", TOY_MODEL, "--baseline-root", str(paths["baseline_root"]), "--baselines", *baselines,
                "--seeds", *map(str, seeds), "--output-dir", str(output_dir), "--markdown-output", str(root / "out.md"),
                "--pathway-test", str(root / "no_pathway_test.json"), "--rescore", *extra]
    sc.main()
    return json.loads((output_dir / "lockbox_scores.json").read_text())
