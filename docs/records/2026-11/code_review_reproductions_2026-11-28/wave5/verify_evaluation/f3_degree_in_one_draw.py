"""F3 check: run measure_leakage_only_adversary.one_draw itself on a small synthetic gene/protein split graph with drugs,
capture the degrees its degree_popularity baseline is given, and compare them with the degrees the registered
degree_popularity of experiments/run_baselines.py reads (ExperimentData.perturbation_degrees_for_strata). A second case
seeds every drug on an entry node (perturbation_target_seeds set), where seeds_for_degree reads the targets instead."""
import sys

import numpy as np

sys.path.insert(0, "experiments")
import measure_leakage_only_adversary as measurement  # noqa: E402
from mechanistic_pathway_learning.evaluation.experiment_data import ExperimentData  # noqa: E402

random_generator = np.random.default_rng(7)
number_of_genes, number_of_drugs, number_of_metabolites = 28, 14, 30
node_ids, node_types, edges = [], [], []  # edges as (source, target, relation index); relation 0 encodes, 1 binds
gene_node, protein_node = [], []
for gene in range(number_of_genes):
    gene_node.append(len(node_ids)); node_ids.append(f"gene:{gene}"); node_types.append("gene")
    protein_node.append(len(node_ids)); node_ids.append(f"protein:{gene}"); node_types.append("protein")
    edges.append((gene_node[-1], protein_node[-1], 0))
metabolite_nodes = []
for metabolite in range(number_of_metabolites):
    metabolite_nodes.append(len(node_ids)); node_ids.append(f"metabolite:{metabolite}"); node_types.append("metabolite")
for gene in range(number_of_genes):  # each protein binds a different number of metabolites, 1 to 8
    for metabolite in random_generator.choice(metabolite_nodes, size=1 + gene % 8, replace=False):
        edges.append((protein_node[gene], int(metabolite), 1))
drug_entry_node = []
for drug in range(number_of_drugs):
    drug_entry_node.append(len(node_ids)); node_ids.append(f"drug:{drug}"); node_types.append("drug")
drug_targets = [np.array([protein_node[drug % number_of_genes], protein_node[(drug * 3 + 1) % number_of_genes]]) for drug in range(number_of_drugs)]
for drug in range(number_of_drugs):  # the entry node's own edges: one mechanism edge per target
    for target in drug_targets[drug]:
        edges.append((drug_entry_node[drug], int(target), 1))
source = np.array([edge[0] for edge in edges]); target = np.array([edge[1] for edge in edges]); relation = np.array([edge[2] for edge in edges])
node_degree = np.bincount(np.concatenate([source, target]), minlength=len(node_ids)).astype(float)

perturbation_ids = [f"gene_loss:{gene}" for gene in range(number_of_genes)] + [f"drug:{drug}" for drug in range(number_of_drugs)]
perturbation_types = ["gene"] * number_of_genes + ["drug"] * number_of_drugs
group_ids = [f"group:{index}" for index in range(len(perturbation_ids))]
outcomes = random_generator.integers(0, 2, size=(len(perturbation_ids), 3)).astype(float)


def synthetic_data(drugs_seeded_on_entry_nodes: bool) -> ExperimentData:
    drug_seeds = [np.array([drug_entry_node[drug]]) for drug in range(number_of_drugs)] if drugs_seeded_on_entry_nodes else drug_targets
    seeds = [np.array([gene_node[gene]]) for gene in range(number_of_genes)] + drug_seeds
    return ExperimentData(
        node_ids=node_ids, node_index={name: index for index, name in enumerate(node_ids)}, node_types=np.array(node_types),
        is_currency=np.zeros(len(node_ids), dtype=bool), node_degree=node_degree, edge_source=source, edge_target=target,
        edge_relation=relation, relation_types=["encodes", "binds"], symptoms=["s0", "s1", "s2"], perturbation_ids=perturbation_ids,
        perturbation_labels=perturbation_ids, perturbation_types=perturbation_types, group_ids=group_ids, perturbation_seeds=seeds,
        perturbation_signs=[np.ones(len(seed)) for seed in seeds], perturbation_magnitudes=[np.ones(len(seed)) for seed in seeds],
        outcomes=outcomes, weights=np.ones_like(outcomes), in_metabolic_layer=np.zeros(len(perturbation_ids), dtype=bool),
        perturbation_target_seeds=([np.array([gene_node[gene]]) for gene in range(number_of_genes)] + drug_targets) if drugs_seeded_on_entry_nodes else None)


class RecordingPopularityBaseline(measurement.PopularityBaseline):
    degrees_given_to_the_degree_scaled_fit: list = []

    def predict(self, num_perturbations, perturbation_degrees=None):
        if self.scale_by_degree:
            RecordingPopularityBaseline.degrees_given_to_the_degree_scaled_fit.append(np.asarray(perturbation_degrees, dtype=float))
        return super().predict(num_perturbations, perturbation_degrees)


measurement.PopularityBaseline = RecordingPopularityBaseline
for drugs_seeded_on_entry_nodes in (False, True):
    data = synthetic_data(drugs_seeded_on_entry_nodes)
    RecordingPopularityBaseline.degrees_given_to_the_degree_scaled_fit.clear()
    draw = measurement.one_draw(data, draw_seed=3, pooling_rule="base_rate_shrunk_mean", num_bootstrap=20)
    held_out_ids, _ = measurement.registered_two_sided_draw(data, 3)
    held_out_rows = [index for index, perturbation_id in enumerate(data.perturbation_ids) if perturbation_id in held_out_ids]
    used_by_one_draw = RecordingPopularityBaseline.degrees_given_to_the_degree_scaled_fit[0]
    registered = data.perturbation_degrees_for_strata[held_out_rows]
    print(f"drugs seeded on entry nodes: {drugs_seeded_on_entry_nodes}; usable draw: {draw['usable']}; held out {len(held_out_rows)}")
    for row, one_draw_degree, registered_degree in zip(held_out_rows, used_by_one_draw, registered):
        print(f"  {data.perturbation_ids[row]:>14}  one_draw degree {one_draw_degree:5.1f}  registered (run_baselines) degree {registered_degree:5.1f}")
    print("  one_draw gene degrees all equal:", len({value for row, value in zip(held_out_rows, used_by_one_draw) if data.perturbation_types[row] == 'gene'}) == 1)
