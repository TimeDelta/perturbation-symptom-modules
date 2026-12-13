"""F4 verification: a label selection with a Phenopacket (n=40) and a meta-analysis (123,940 participants) evidenced negative;
the loader leaves evidenced_negative_power None and the trainer's assessment_power_matrix gives both the default."""
import json, sys, tempfile
from pathlib import Path
import numpy as np
import pandas as pd
from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data
from mechanistic_pathway_learning.models.positive_unlabelled_likelihood import assessment_power_matrix

root = Path(tempfile.mkdtemp(dir=sys.argv[1]))
graph, evidence = root / "graph", root / "evidence"
graph.mkdir(); evidence.mkdir()
pd.DataFrame({"node_id": ["GENE:A", "GENE:B"], "node_type": ["gene", "gene"], "degree": [1, 1]}).to_parquet(graph / "nodes.parquet")
pd.DataFrame({"source_id": ["GENE:A"], "target_id": ["GENE:B"], "relation_type": ["interacts"]}).to_parquet(graph / "edges.parquet")
(graph / "relation_types.json").write_text(json.dumps(["interacts"]))
pd.DataFrame([{"perturbation_id": gene, "perturbation_type": "gene", "perturbation_label": gene, "group_id": gene, "symptom": symptom, "relation": "induces",
               "grade": "A", "weight": 1.0, "in_metabolic_layer": False, "perturbation_nodes": json.dumps([[f"GENE:{gene}", -1.0, 1.0]]), "positive_report_count": 1}
              for gene, symptom in (("A", "fatigue"), ("B", "anxiety"))]).to_parquet(evidence / "evidence_records.parquet")
selection = pd.DataFrame([
    {"perturbation_id": "A", "symptom": "fatigue", "keep": True, "counts_as_negative": False, "evidenced_negative_source": "", "phenopacket_individuals_assessed": np.nan, "meta_analysis_participants": np.nan},
    {"perturbation_id": "B", "symptom": "anxiety", "keep": True, "counts_as_negative": False, "evidenced_negative_source": "", "phenopacket_individuals_assessed": np.nan, "meta_analysis_participants": np.nan},
    {"perturbation_id": "A", "symptom": "anxiety", "keep": False, "counts_as_negative": True, "evidenced_negative_source": "Phenopacket Store", "phenopacket_individuals_assessed": 40.0, "meta_analysis_participants": np.nan},
    {"perturbation_id": "B", "symptom": "fatigue", "keep": False, "counts_as_negative": True, "evidenced_negative_source": "statin meta-analysis", "phenopacket_individuals_assessed": np.nan, "meta_analysis_participants": 123940.0},
])
selection_path = root / "selection.parquet"
selection.to_parquet(selection_path)
data = load_experiment_data(graph, evidence, label_selection=selection_path)
print("symptoms", data.symptoms, "perturbations", data.perturbation_ids)
print("evidenced_negative", data.evidenced_negative.tolist(), "evidenced_negative_power", data.evidenced_negative_power)
print("phenopacket_individuals_assessed", data.phenopacket_individuals_assessed.tolist(), "meta_analysis_participants", data.meta_analysis_participants.tolist())
power, sources = assessment_power_matrix(data.evidenced_negative & (data.outcomes == 0), data.evidenced_negative_power, None, 0.5)
print("power", power.tolist(), sources)
