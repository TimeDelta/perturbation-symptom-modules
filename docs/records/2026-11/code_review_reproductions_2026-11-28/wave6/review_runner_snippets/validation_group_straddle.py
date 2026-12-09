"""F-split: split_indices moves a never-scored receptor-activation row out of the grouped early-stopping validation set
into training, while the knockout of the same gene (same leakage group, load_open_targets_statements.
activation_perturbation_rows gives it the gene's group) stays in validation."""
from argparse import Namespace
import numpy as np
from experiments.run_main_model import split_indices

genes = [f"G{index}" for index in range(60)]
perturbation_ids = genes + [f"{gene}_activation" for gene in genes[:30]]
group_ids = [f"group_{gene}" for gene in genes] + [f"group_{gene}" for gene in genes[:30]]
perturbation_types = ["gene"] * 60 + ["receptor_activation"] * 30
data = Namespace(perturbation_ids=perturbation_ids, group_ids=group_ids, perturbation_types=perturbation_types)
for draw in ("fold0", "rotated_stratified"):
    arguments = Namespace(time_split_cutoff=None, holdout_module="", holdout_subsystem="", num_folds=5, fold=0, seed=0, validation_fraction=0.15,
                          keep_large_groups_in_training=True, validation_draw=draw)
    train, validation, test, name = split_indices(data, arguments)
    train_groups = {group_ids[i] for i in train}
    straddling = sorted({group_ids[i] for i in validation} & train_groups)
    moved = [perturbation_ids[i] for i in train if perturbation_types[i] == "receptor_activation" and group_ids[i] in {group_ids[j] for j in validation}]
    print(f"{draw}: {len(train)} train, {len(validation)} validation, {len(test)} test; leakage groups on both sides of the validation split: {straddling}; "
          f"activation rows trained while their gene's knockout is in validation: {moved}")
