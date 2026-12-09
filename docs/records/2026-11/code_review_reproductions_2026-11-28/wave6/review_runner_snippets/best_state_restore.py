"""F-restore: after early stopping without a refit, the best epoch's encoder and head are restored but the label
propensity (and the laboratory readout) stay at the last epoch's state. Runs the trainer in process on the toy data
set of tests/test_soft_priors_in_the_trainer.py, in a scratch directory."""
import json, sys, tempfile
from pathlib import Path
import torch
sys.path.insert(0, "tests")
from trainer_in_process import run_main_model
from test_soft_priors_in_the_trainer import write_toy_dataset

root = Path(tempfile.mkdtemp(dir=sys.argv[1]))
paths = write_toy_dataset(root)
run_directory = root / "run"
completed = run_main_model(["--graph-dir", str(paths["graph"]), "--evidence-dir", str(paths["evidence"]), "--run-dir", str(run_directory),
                            "--encoder", "linear_response", "--normalisation", "total_in_degree", "--max-epochs", "8", "--patience", "100",
                            "--num-bootstrap", "3", "--no-refit-on-validation", "--validation-fraction", "0.3", "--no-keep-large-groups-in-training",
                            "--fold", "0", "--seed", "0", "--batch-size", "8", "--group-by", "disease_cluster", "--label-selection", str(paths["selection"]),
                            "--placebo-negative-weights-file", "none", "--label-likelihood", "positive_unlabelled",
                            "--propensity-popularity-reports", str(paths["reports"]), "--selection-metric", "auprc"])
assert completed.returncode == 0, completed.stderr[-3000:]
split_directory = next(path for path in run_directory.iterdir() if path.is_dir())
results = json.loads((split_directory / "results.json").read_text())
checkpoint = torch.load(split_directory / "checkpoint.pt", weights_only=False)
state = checkpoint["state"]
print("epochs completed", results["epochs_completed"], "best epoch", results["best_epoch"])
print("validation AUPRC by epoch", [round(entry["validation_macro_auprc"], 4) for entry in results["history"]])
best_slope = float(state["best_label_propensity"]["popularity_slope"]) if "popularity_slope" in state["best_label_propensity"] else state["best_label_propensity"]
last_slope = float(checkpoint["label_propensity"]["popularity_slope"]) if "popularity_slope" in checkpoint["label_propensity"] else checkpoint["label_propensity"]
print("propensity state keys", list(state["best_label_propensity"]))
print("slope kept at the best epoch:", best_slope)
print("slope at the last epoch (the checkpoint's live propensity):", last_slope)
print("slope results.json records and description_length is computed at:", results["label_likelihood"]["propensity"])
