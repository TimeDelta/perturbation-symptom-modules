"""load_experiment_data refuses label_grades that name D or E, but label_grades=None (what run_main_model.py and
run_baselines.py pass for a bare --label-grades) keeps every grade, so a literature (E) and a knockout (D) pair become
positive labels; SOFT_PRIOR_ONLY_GRADES says they are "never labels and never evaluation positives"."""
import json, sys, tempfile
from pathlib import Path
import pandas as pd
from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data

root = Path(tempfile.mkdtemp(dir=sys.argv[1] if len(sys.argv) > 1 else None))
graph, evidence = root / "graph", root / "evidence"
graph.mkdir(); evidence.mkdir()
pd.DataFrame({"node_id": ["GENE:A", "GENE:B", "GENE:C"], "node_type": ["gene"] * 3, "degree": [1, 2, 1]}).to_parquet(graph / "nodes.parquet")
pd.DataFrame({"source_id": ["GENE:A", "GENE:B"], "target_id": ["GENE:B", "GENE:C"], "relation_type": ["interacts", "interacts"]}).to_parquet(graph / "edges.parquet")
(graph / "relation_types.json").write_text(json.dumps(["interacts"]))
rows = [("A", "A"), ("B", "D"), ("C", "E")]
pd.DataFrame([{"perturbation_id": gene, "perturbation_type": "gene", "perturbation_label": gene, "group_id": gene, "symptom": "anxiety",
               "relation": "induces", "grade": grade, "weight": 1.0, "in_metabolic_layer": False,
               "perturbation_nodes": json.dumps([[f"GENE:{gene}", -1.0, 1.0]]), "positive_report_count": 1} for gene, grade in rows]).to_parquet(evidence / "evidence_records.parquet")
for label_grades in (("A", "B"), None):
    data = load_experiment_data(graph, evidence, label_grades=label_grades)
    print(label_grades, dict(zip(data.perturbation_ids, data.outcomes[:, 0].tolist())))
try:
    load_experiment_data(graph, evidence, label_grades=("A", "D"))
except ValueError as error:
    print("refused:", error)
