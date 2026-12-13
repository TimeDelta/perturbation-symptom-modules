"""F10: under --time-split-cutoff the test set is every perturbation, but the early-stopping validation rows are taken
out of training, so they are scored without ever having been trained on (the help says the run trains "across all
perturbations"); and the never-scored rows stay in the test set (item 12c: "out of every test set")."""
from argparse import Namespace
from datetime import date
import numpy as np
from experiments.run_main_model import split_indices

perturbation_ids = [f"G{i}" for i in range(60)] + [f"G{i}_activation" for i in range(10)]
data = Namespace(perturbation_ids=perturbation_ids, group_ids=[f"group{i % 60}" for i in range(70)],
                 perturbation_types=["gene"] * 60 + ["receptor_activation"] * 10)
arguments = Namespace(time_split_cutoff=date(2020, 1, 1), seed=0, validation_fraction=0.15, keep_large_groups_in_training=True, validation_draw="fold0")
train, validation, test, name = split_indices(data, arguments)
print(name, "train", len(train), "validation", len(validation), "test", len(test))
print("validation rows in the test set but not trained:", len(set(validation) & set(test) - set(train)))
print("receptor_activation rows in the test set:", sum(data.perturbation_types[i] == "receptor_activation" for i in test))
