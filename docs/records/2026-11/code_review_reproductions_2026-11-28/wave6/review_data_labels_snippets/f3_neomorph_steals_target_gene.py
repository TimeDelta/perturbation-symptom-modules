"""merge_drugs_with_their_targets maps each gene node to ONE gene perturbation, the last in sorted order whose first
seed is that node. The HTT CAG-repeat neomorph (configs/neomorphic_alleles.csv) is a perturbation of type gene whose
first seed is CREBBP's gene node, and "HTT|CAG_repeat_expansion" sorts after "CREBBP", so a drug on CREBBP is joined
to HTT's disease cluster and not to CREBBP's own loss of function."""
import numpy as np
from mechanistic_pathway_learning.evaluation.experiment_data import merge_drugs_with_their_targets

node_ids = ["gene:CREBBP", "gene:TP53", "gene:HTT"]
perturbation_ids = ["CREBBP", "HTT|CAG_repeat_expansion", "drug:crebbp_inhibitor"]
perturbation_types = ["gene", "gene", "drug"]
group_ids = ["cluster:CREBBP", "cluster:HTT", "CHEMBL_CREBBP"]
seeds = [np.array([0]), np.array([0, 1]), np.array([0])]
merged = merge_drugs_with_their_targets(perturbation_ids, perturbation_types, group_ids, seeds, node_ids)
print(dict(zip(perturbation_ids, merged)))
print("drug held out with the loss of function of its target:", merged[2] == merged[0])
