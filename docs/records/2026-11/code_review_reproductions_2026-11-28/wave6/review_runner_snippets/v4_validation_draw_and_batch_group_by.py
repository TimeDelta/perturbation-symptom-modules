"""F-draw: the registered v4 flag lists (and the trainer defaults they are tested equal to) draw the early-stopping
validation set by --validation-draw fold0, not by the registered validation_fold_rule "seed % num_validation_folds".
F-group-by: the batch passes its own --group-by before the configuration's flags, so a configuration that names a
grouping (every v4 one) silently overrides it, while the run directory is named after the batch's."""
import json
from argparse import Namespace
import numpy as np
from experiments.run_main_model import build_argument_parser, early_stopping_validation, resolve_registered_defaults
from experiments import run_main_model_batch as batch

registered = json.load(open("configs/registered_rules.json"))["rules"]["validation_fold_rule"]["value"]
for name, flags in (("V4_LINEAR_RESPONSE_MODEL", batch.V4_LINEAR_RESPONSE_MODEL), ("V4_MESSAGE_PASSING_MODEL", batch.V4_MESSAGE_PASSING_MODEL),
                    ("trainer defaults", []), ("confirmatory_v2_linear_response_noisy_or", batch.CONFIGURATIONS["confirmatory_v2_linear_response_noisy_or"])):
    arguments = build_argument_parser().parse_args(["--graph-dir", "g", "--evidence-dir", "e", *flags])
    print(f"{name}: --validation-draw {arguments.validation_draw} (registered validation_fold_rule: {registered})")

# what fold0 does over seeds 0 to 4 on a pool of 70 singleton groups: overlapping validation sets, not folds 0 to 4 of one partition
pool = np.arange(70)
data = Namespace(perturbation_ids=[f"P{i}" for i in pool], group_ids=[f"group{i}" for i in pool], perturbation_types=["gene"] * 70)
for draw in ("fold0", "rotated_stratified"):
    sets = []
    for seed in range(5):
        _, validation = early_stopping_validation(data, pool, Namespace(validation_fraction=0.15, seed=seed, keep_large_groups_in_training=True, validation_draw=draw))
        sets.append(set(validation.tolist()))
    overlaps = sum(len(sets[a] & sets[b]) for a in range(5) for b in range(a + 1, 5))
    print(f"{draw}: validation sizes {[len(s) for s in sets]}, perturbations shared between two seeds' validation sets: {overlaps}")

# the batch's --group-by against a configuration that names one
for configuration in ("v4_linear_response_edge_priors", "confirmatory_v2_linear_response_noisy_or"):
    batch_group_by = "gene"
    command = ["--run-dir", f"runs/{configuration}_{batch_group_by}", "--group-by", batch_group_by, "--resume", *batch.CONFIGURATIONS[configuration], "--fold", "0", "--seed", "0"]
    trainer_arguments = build_argument_parser().parse_args(command)
    print(f"batch --group-by {batch_group_by}, --configuration {configuration}: run directory {trainer_arguments.run_dir}, the trainer groups by {trainer_arguments.group_by}")
