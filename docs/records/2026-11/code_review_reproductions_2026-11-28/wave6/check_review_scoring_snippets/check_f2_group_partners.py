"""F2 nuance: under group_by disease_cluster_and_targets a drug and the knockout of its target share a leakage group
(merge_drugs_with_their_targets reads the gene-level group seeds), so when a pathway hold-out takes one of them, the
other is a group partner: neither trained on nor scored. Under group_by gene they keep separate groups, so the other one
stays in training. Synthetic; writes nothing."""
from mechanistic_pathway_learning.evaluation.experiment_data import merge_drugs_with_their_targets
from mechanistic_pathway_learning.evaluation.perturbation_wise_and_pathway_wise_splits import training_mask_without_group_partners
import numpy as np
node_ids = ["GENE:A", "PROTEIN:A", "REACTION:R1", "GENE:B"]
perturbation_ids = ["gene:A", "drug:D", "gene:B"]
types = ["gene", "drug", "gene"]
gene_level_group_seeds = [np.array([0]), np.array([0]), np.array([3])]  # the evidence's own gene nodes, also on a split graph
merged_groups = merge_drugs_with_their_targets(perturbation_ids, types, ["cluster:1", "drug:D", "cluster:2"], gene_level_group_seeds, node_ids)
print("disease_cluster_and_targets groups:", merged_groups)
curated_holdout_on_split_graph = [True, False, False]  # F2: the curated module {A} takes the knockout only
print("training rows (knockout A held out), merged groups:", training_mask_without_group_partners(curated_holdout_on_split_graph, merged_groups))
print("training rows (knockout A held out), group_by gene:", training_mask_without_group_partners(curated_holdout_on_split_graph, ["gene:A", "drug:D", "gene:B"]))
