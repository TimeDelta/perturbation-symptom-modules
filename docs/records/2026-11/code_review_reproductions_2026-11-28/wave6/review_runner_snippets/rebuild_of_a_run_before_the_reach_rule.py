"""F-reach-rebuild: VALUES_BEFORE_THE_V4_DEFAULTS has no module_support_minimum_reach, so a linear-response noisy-OR run
whose results.json predates the argument (added 22 November 2026, defaulted to None on 24 November) is rebuilt by
experiments/evaluate_on_rewired_graph.py with the rule at 2, not the 0 it was trained under; its checkpoint has no
reach mask, and loading it fails. Simulated by training a toy run with the rule off and removing the argument from
its results.json, as a run recorded before 22 November 2026 has it."""
import json, sys, tempfile
from pathlib import Path
import torch
sys.path.insert(0, "tests")
from trainer_in_process import run_main_model
from test_soft_priors_in_the_trainer import write_toy_dataset
from experiments.evaluate_on_rewired_graph import experiment_data, stored_arguments, trained_models
from experiments.run_main_model import VALUES_BEFORE_THE_V4_DEFAULTS

root = Path(tempfile.mkdtemp(dir=sys.argv[1]))
paths = write_toy_dataset(root)
run_directory = root / "run"
completed = run_main_model(["--graph-dir", str(paths["graph"]), "--evidence-dir", str(paths["evidence"]), "--run-dir", str(run_directory),
                            "--encoder", "linear_response", "--normalisation", "total_in_degree", "--max-epochs", "1", "--num-bootstrap", "3",
                            "--no-refit-on-validation", "--validation-fraction", "0.3", "--no-keep-large-groups-in-training", "--fold", "0", "--seed", "0",
                            "--batch-size", "8", "--group-by", "disease_cluster", "--label-selection", str(paths["selection"]),
                            "--placebo-negative-weights-file", "none", "--module-support-minimum-reach", "0"])
assert completed.returncode == 0, completed.stderr[-3000:]
split_directory = next(path for path in run_directory.iterdir() if path.is_dir())
results = json.loads((split_directory / "results.json").read_text())
print("trained with module_support_minimum_reach =", results["arguments"]["module_support_minimum_reach"])
del results["arguments"]["module_support_minimum_reach"]  # as a results.json written before 22 November 2026
print("module_support_minimum_reach in VALUES_BEFORE_THE_V4_DEFAULTS:", "module_support_minimum_reach" in VALUES_BEFORE_THE_V4_DEFAULTS)
arguments = stored_arguments(results)
print("stored_arguments gives", arguments.module_support_minimum_reach)
data = experiment_data(arguments)
checkpoint = torch.load(split_directory / "checkpoint.pt", weights_only=False)
try:
    trained_models(data, arguments, checkpoint, torch.device("cpu"))
    print("rebuilt; module_support_minimum_reach after build_models:", arguments.module_support_minimum_reach)
except RuntimeError as error:
    print("rebuild fails:", str(error).splitlines()[0][:200], "|", [line for line in str(error).splitlines() if "reach" in line][:1])
