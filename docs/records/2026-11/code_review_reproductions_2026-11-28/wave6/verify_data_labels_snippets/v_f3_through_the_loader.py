"""F3 verification through load_experiment_data itself (sorted perturbation ids, group_seeds), group_by disease_cluster_and_targets."""
import json, sys, tempfile
from pathlib import Path
import pandas as pd
from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data

root = Path(tempfile.mkdtemp(dir=sys.argv[1]))
graph, evidence = root / "graph", root / "evidence"
graph.mkdir(); evidence.mkdir()
pd.DataFrame({"node_id": ["GENE:CREBBP", "GENE:TP53", "GENE:HTT"], "node_type": ["gene"] * 3, "degree": [1, 2, 1]}).to_parquet(graph / "nodes.parquet")
pd.DataFrame({"source_id": ["GENE:CREBBP", "GENE:TP53"], "target_id": ["GENE:TP53", "GENE:HTT"], "relation_type": ["interacts", "interacts"]}).to_parquet(graph / "edges.parquet")
(graph / "relation_types.json").write_text(json.dumps(["interacts"]))
rows = [("CREBBP", "gene", "CREBBP", "cluster:CREBBP", [["GENE:CREBBP", -1.0, 1.0]]),
        ("HTT|CAG_repeat_expansion", "gene", "HTT", "cluster:HTT", [["GENE:CREBBP", -1.0, 1.0], ["GENE:TP53", -1.0, 1.0]]),
        ("CID100000001", "drug", "CHEMBL1", "CHEMBL1", [["GENE:CREBBP", -1.0, 1.0]])]
pd.DataFrame([{"perturbation_id": pid, "perturbation_type": kind, "perturbation_label": pid, "group_id": group, "disease_cluster_id": cluster, "symptom": "anxiety",
               "relation": "induces", "grade": "A" if kind == "gene" else "B", "weight": 1.0, "in_metabolic_layer": False,
               "perturbation_nodes": json.dumps(nodes), "positive_report_count": 1} for pid, kind, group, cluster, nodes in rows]).to_parquet(evidence / "evidence_records.parquet")
data = load_experiment_data(graph, evidence, group_by="disease_cluster_and_targets")
print(dict(zip(data.perturbation_ids, data.group_ids)))
