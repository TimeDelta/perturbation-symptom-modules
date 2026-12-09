"""F4 check through target_held_out_split.two_sided_held_out_perturbations itself.

Part 1: 70 genes (one leakage group of 15, the rest singletons) and 14 drugs on their own targets, a split-graph shape
(no gene node is a drug target). The gene side is fold 0 of seven grouped folds over all 84 perturbations; one seventh
of the genes is 10. Count the distinct gene sides over 20 seeds, and repeat with the large group at 12 and at 11 members.
Part 2: a merged-graph shape, where gene_t's own node is a drug target and gene_mate shares gene_t's group: find seeds
where gene_t is held out and gene_mate trains."""
from mechanistic_pathway_learning.evaluation.target_held_out_split import two_sided_held_out_perturbations


def split_graph_table(large_group_size):
    node_ids = [f"gene_node_{index}" for index in range(70)] + [f"protein_node_{index}" for index in range(14)]
    perturbation_ids = [f"gene_{index}" for index in range(70)] + [f"drug_{index}" for index in range(14)]
    perturbation_types = ["gene"] * 70 + ["drug"] * 14
    perturbation_seeds = [[index] for index in range(70)] + [[70 + index] for index in range(14)]
    group_ids = ["large_group" if index < large_group_size else f"gene_group_{index}" for index in range(70)] + [f"drug_group_{index}" for index in range(14)]
    return perturbation_ids, perturbation_types, perturbation_seeds, node_ids, group_ids


for large_group_size in (15, 12, 11):
    table = split_graph_table(large_group_size)
    gene_sides = set()
    for seed in range(20):
        held_out_ids, _ = two_sided_held_out_perturbations(*table, seed)
        gene_sides.add(frozenset(identifier for identifier in held_out_ids if identifier.startswith("gene_")))
    sizes = sorted({len(side) for side in gene_sides})
    only_the_large_group = all(side == frozenset(f"gene_{index}" for index in range(large_group_size)) for side in gene_sides)
    print(f"large group {large_group_size} of 84 perturbations (a seventh is 12): {len(gene_sides)} distinct gene sides over 20 seeds, "
          f"sizes {sizes}, always exactly the large group: {only_the_large_group}")

# Part 2: merged graph. gene_t seeds node_t, which drug_0 targets; gene_mate is in gene_t's group.
node_ids = ["node_t"] + [f"node_{index}" for index in range(1, 60)]
perturbation_ids = ["gene_t", "gene_mate"] + [f"gene_{index}" for index in range(2, 40)] + [f"drug_{index}" for index in range(20)]
perturbation_types = ["gene"] * 40 + ["drug"] * 20
perturbation_seeds = [[0], [1]] + [[index] for index in range(2, 40)] + [[0]] + [[40 + index] for index in range(1, 20)]
# genes 2-4 form a larger group, so the cluster of gene_t is not the largest one, which fold 0 always takes
group_ids = ["cluster_of_t", "cluster_of_t"] + ["larger_group" if index < 5 else f"gene_group_{index}" for index in range(2, 40)] + [f"drug_group_{index}" for index in range(20)]
split_seeds = []
for seed in range(200):
    held_out_ids, held_out_target_ids = two_sided_held_out_perturbations(perturbation_ids, perturbation_types, perturbation_seeds, node_ids, group_ids, seed)
    if "gene_t" in held_out_ids and "gene_mate" not in held_out_ids:
        split_seeds.append(seed)
print(f"merged graph: seeds (of 200) where gene_t is held out and its group mate gene_mate trains: {len(split_seeds)}, first {split_seeds[:5]}")
