import sys, math
sys.path.insert(0, '.'); sys.path.insert(0, 'tests')
import experiments.ph_optimum_planted_controls as m
SMALL = dict(one_compartment=4, two_compartments=3, three_or_more=3, isozyme_pairs=1, transcription_factors=2, combinations=20, metabolites_per_compartment=5)
for lr in (3.0, 20.0, 100.0):
    run = m.control3_run({"world_seed": 3, "world_size": SMALL, "steps": 12, "learning_rate": lr, "gain_learning_rate": 0.02, "held_out_share": 0.25,
                          "labels": "bernoulli", "head_gate": "fixed", "edge_gates": "off", "world": "A", "arm": "inside/normalised/live/node"})
    print(lr, 'rejected', run['rejected_steps'], 'finite', m.finite_fit(run), 'train', run['train_loss'], 'unsettled end', run['train_unsettled_at_end'], 'largest', run['largest_unconverged_perturbations'], run['seconds'])
