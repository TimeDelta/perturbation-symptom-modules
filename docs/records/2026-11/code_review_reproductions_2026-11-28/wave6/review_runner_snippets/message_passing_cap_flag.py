"""F-cap: results.json's propagation_reached_the_cap reads the linear-response encoder's attribute names, so a
message-passing run with a fixed-point tolerance (shared_low_rank, the trainer's defaults) records True although it
settled well inside its cap."""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, "tests")
from trainer_in_process import run_main_model
from test_soft_priors_in_the_trainer import write_toy_dataset

root = Path(tempfile.mkdtemp(dir=sys.argv[1]))
paths = write_toy_dataset(root)
run_directory = root / "run"
completed = run_main_model(["--graph-dir", str(paths["graph"]), "--evidence-dir", str(paths["evidence"]), "--run-dir", str(run_directory),
                            "--encoder", "message_passing", "--max-epochs", "1", "--num-bootstrap", "3", "--validation-fraction", "0.3",
                            "--no-keep-large-groups-in-training", "--fold", "0", "--seed", "0", "--batch-size", "8", "--group-by", "disease_cluster",
                            "--label-selection", str(paths["selection"]), "--placebo-negative-weights-file", "none"])
assert completed.returncode == 0, completed.stderr[-3000:]
split_directory = next(path for path in run_directory.iterdir() if path.is_dir())
results = json.loads((split_directory / "results.json").read_text())
print("relation_parameterisation", results["arguments"]["relation_parameterisation"], "fixed_point_tolerance", results["arguments"]["fixed_point_tolerance"],
      "max_propagation_steps (the cap passed as max_message_passing_rounds)", results["arguments"]["max_propagation_steps"])
print("message_passing_rounds_taken", results["message_passing_rounds_taken"])
print("propagation_reached_the_cap", results["propagation_reached_the_cap"])
