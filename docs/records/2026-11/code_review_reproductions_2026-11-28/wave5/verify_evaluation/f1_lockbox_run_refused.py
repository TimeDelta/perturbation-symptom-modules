"""F1 check: build results.json the way run_main_model.main() records it (parse, resolve_registered_defaults, json_ready
of vars), for the exact command run_main_model_batch.py --score-lockbox launches, then ask read_model_run."""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, "experiments")
from run_main_model import build_argument_parser, json_ready, resolve_registered_defaults  # noqa: E402
from run_main_model_batch import CONFIGURATIONS  # noqa: E402
from score_confirmatory import expected_run_arguments, read_model_run  # noqa: E402

group_by = "disease_cluster_and_targets"
lockbox_path = Path("configs/lockbox_v2.json")
seed = 0


def recorded_arguments_as_main_writes_them(model_name):
    # the batch's command, minus the interpreter and script: --run-dir, --group-by, --resume, configuration, lockbox, job
    command_line = ["--run-dir", "runs/full/x", "--group-by", group_by, "--resume", *CONFIGURATIONS[model_name],
                    "--lockbox", str(lockbox_path), "--score-lockbox", "--seed", str(seed)]
    parsed_like_main = build_argument_parser().parse_args(command_line)
    resolve_registered_defaults(parsed_like_main)
    return {key: json_ready(value) for key, value in vars(parsed_like_main).items()}


def verdict_for(model_name):
    expected = expected_run_arguments(model_name, seed, group_by, lockbox_path)
    recorded = recorded_arguments_as_main_writes_them(model_name)
    with tempfile.TemporaryDirectory() as directory_name:
        split_directory = Path(directory_name)
        lockbox_ids = ["p1", "p2"]
        symptoms = ["s1"]
        (split_directory / "DONE").write_text("")
        (split_directory / "results.json").write_text(json.dumps({
            "test_perturbation_ids": lockbox_ids, "lockbox": {"sha256": "L"}, "label_selection_sha256": "S",
            "labels_permuted": False, "rewiring": None, "refit": True, "arguments": recorded, "symptoms": symptoms}))
        np.save(split_directory / "test_predictions.npy", np.full((2, 1), 0.5))
        return read_model_run(split_directory, lockbox_ids, "L", "S", "real", require_refit=True, symptoms=symptoms,
                              expected_arguments=expected)


tested_model = "confirmatory_v2_linear_response_noisy_or"
robustness_model = "confirmatory_v2_message_passing_noisy_or"
for model_name in (tested_model, robustness_model):
    predictions, reason = verdict_for(model_name)
    print(model_name, "->", "accepted" if predictions is not None else "refused", "|", reason)

refused_count, accepted_names, keys_seen = 0, [], {}
for model_name in CONFIGURATIONS:
    try:
        predictions, reason = verdict_for(model_name)
    except SystemExit as error:
        print("parse failed", model_name, error)
        continue
    if predictions is None:
        refused_count += 1
        for key in ("compartment_ph", "descriptor_treatment", "module_support_minimum_reach", "reversible_reactions", "cofactor_relations", "extracellular_coupling", "refit_on_validation"):
            if f"{key} " in reason:
                keys_seen[key] = keys_seen.get(key, 0) + 1
    else:
        accepted_names.append(model_name)
print("configurations:", len(CONFIGURATIONS), "refused:", refused_count, "accepted:", accepted_names)
print("refusals naming each key:", keys_seen)
