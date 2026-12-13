"""On a graph that splits genes from proteins, a gene perturbation seeds GENE:A and a drug acting on A seeds PROTEIN:A
(decision 9.35b: 'drug perturbations seed 148 PROTEIN: nodes, gene perturbations seed 1,414 GENE: nodes and the sets
do not intersect'), and catalyzed_by runs protein -> reaction. run_baselines' docstring: 'A held-out set is every
perturbation that writes onto a gene of the pathway (the gene itself, or a drug targeting it)'."""
import sys, tempfile, csv
from types import SimpleNamespace
import numpy as np
sys.path.insert(0, "experiments")
import run_baselines

node_ids = ["GENE:A", "PROTEIN:A", "REACTION:R1"]
relation_types = ["encodes", "catalyzed_by"]
data = SimpleNamespace(
    node_ids=node_ids, node_index={n: i for i, n in enumerate(node_ids)},
    node_subsystem=["", "", "Tryptophan metabolism"],
    edge_source=np.array([0, 1]), edge_target=np.array([1, 2]), edge_relation=np.array([0, 1]),
    relation_types=relation_types,
    perturbation_ids=["gene:A", "drug:D"], perturbation_seeds=[np.array([0]), np.array([1])],
    outcomes=np.array([[1.0] * 12, [1.0] * 12]), label_mask=None)
with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as handle:
    writer = csv.DictWriter(handle, fieldnames=["module_id", "genes"]); writer.writeheader(); writer.writerow({"module_id": "M1", "genes": "A"})
curated_masks, curated_ids = run_baselines.pathway_wise_test_masks(data, handle.name, min_holdout_positives=1)
subsystem_masks, subsystem_ids = run_baselines.subsystem_test_masks(data, min_holdout_positives=1)
print("curated module M1 holds out (gene A, drug D):", [list(map(bool, m)) for m in curated_masks], curated_ids)
print("subsystem hold-out holds out (gene A, drug D):", [list(map(bool, m)) for m in subsystem_masks], subsystem_ids)
