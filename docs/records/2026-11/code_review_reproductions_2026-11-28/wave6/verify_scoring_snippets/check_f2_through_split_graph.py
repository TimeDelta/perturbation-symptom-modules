"""F2 verification: build a two-gene merged graph, split it with the real graph/gene_protein_split.split_graph, seed a
knockout of A on GENE:A and a drug on A through the real experiment_data.drug_seeds_on_proteins, then call
run_baselines' two pathway hold-out builders. Synthetic data; writes nothing."""
import sys, csv, tempfile
from types import SimpleNamespace
import numpy as np
import pandas as pd
sys.path.insert(0, "experiments")
import run_baselines
from mechanistic_pathway_learning.graph.gene_protein_split import protein_node_assignment, split_graph
from mechanistic_pathway_learning.evaluation.experiment_data import drug_seeds_on_proteins

merged_nodes = pd.DataFrame({
    "node_id": ["GENE:A", "GENE:B", "REACTION:R1"],
    "node_type": ["gene", "gene", "reaction"],
    "display_name": ["A", "B", "R1"],
    "gene_symbol": ["A", "B", None],
    "is_currency": [False, False, False],
    "subsystem": ["", "", "Tryptophan metabolism"],
})
merged_edges = pd.DataFrame({"source_id": ["GENE:A", "GENE:B"], "target_id": ["REACTION:R1", "GENE:A"],
                             "relation_type": ["catalyzed_by", "activates"], "sign": [1.0, 1.0], "evidence_source": ["human_gem", "omnipath"]})
relation_types = ["catalyzed_by", "activates"]
uniprot_entries = pd.DataFrame({"Entry": ["P00001", "P00002"], "Gene Names (primary)": ["A", "B"]})
assignment = protein_node_assignment(merged_nodes, uniprot_entries)
split_nodes, split_edges, split_relation_types, _ = split_graph(merged_nodes, merged_edges, relation_types, assignment)
print("split edges:\n", split_edges[["source_id", "target_id", "relation_type"]].to_string(index=False))

node_ids = list(split_nodes.node_id)
node_index = {node_id: index for index, node_id in enumerate(node_ids)}
protein_of_gene = assignment.groupby("gene_node_id").protein_node_id.agg(list).to_dict()
knockout_seed_ids = ["GENE:A"]
drug_seed_ids = [node_id for node_id, _, _ in drug_seeds_on_proteins([["GENE:A", -1.0, 1.0]], protein_of_gene)]
print("knockout of A seeds", knockout_seed_ids, "| drug on A seeds", drug_seed_ids)
data = SimpleNamespace(
    node_ids=node_ids, node_index=node_index, node_subsystem=split_nodes.subsystem.fillna("").to_numpy().astype(str),
    edge_source=np.array([node_index[s] for s in split_edges.source_id]), edge_target=np.array([node_index[t] for t in split_edges.target_id]),
    edge_relation=np.array([split_relation_types.index(r) for r in split_edges.relation_type]), relation_types=split_relation_types,
    perturbation_ids=["gene:A", "drug:D"],
    perturbation_seeds=[np.array([node_index[n] for n in knockout_seed_ids]), np.array([node_index[n] for n in drug_seed_ids])],
    outcomes=np.ones((2, 12)), label_mask=None)
with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as handle:
    writer = csv.DictWriter(handle, fieldnames=["module_id", "genes"]); writer.writeheader(); writer.writerow({"module_id": "M1", "genes": "A"})
curated_masks, curated_ids = run_baselines.pathway_wise_test_masks(data, handle.name, min_holdout_positives=1)
subsystem_masks, subsystem_ids = run_baselines.subsystem_test_masks(data, min_holdout_positives=1)
print("curated module M1 holds out (knockout A, drug on A):", [list(map(bool, m)) for m in curated_masks], curated_ids)
print("subsystem hold-out holds out (knockout A, drug on A):", [list(map(bool, m)) for m in subsystem_masks], subsystem_ids)

# the same on the merged graph, for contrast
merged_index = {n: i for i, n in enumerate(merged_nodes.node_id)}
merged_data = SimpleNamespace(
    node_ids=list(merged_nodes.node_id), node_index=merged_index, node_subsystem=merged_nodes.subsystem.to_numpy().astype(str),
    edge_source=np.array([merged_index[s] for s in merged_edges.source_id]), edge_target=np.array([merged_index[t] for t in merged_edges.target_id]),
    edge_relation=np.array([relation_types.index(r) for r in merged_edges.relation_type]), relation_types=relation_types,
    perturbation_ids=["gene:A", "drug:D"], perturbation_seeds=[np.array([0]), np.array([0])], outcomes=np.ones((2, 12)), label_mask=None)
print("merged graph, curated:", [list(map(bool, m)) for m in run_baselines.pathway_wise_test_masks(merged_data, handle.name, 1)[0]],
      "| subsystem:", [list(map(bool, m)) for m in run_baselines.subsystem_test_masks(merged_data, 1)[0]])
