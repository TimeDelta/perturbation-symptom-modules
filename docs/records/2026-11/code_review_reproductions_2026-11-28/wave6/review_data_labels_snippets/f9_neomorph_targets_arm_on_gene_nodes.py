"""On a split graph the loader maps a drug's target genes to their protein nodes (drug_seeds_on_proteins) but routes
every other part kind, the neomorphic allele included (perturbation type gene), to the gene nodes of its evidence
row. Under drug_entry "targets", which drops the allele node, HTT|CAG_repeat_expansion is therefore seeded on
GENE:CREBBP, while its curated mechanism (target_kind protein, configs/neomorphic_alleles.csv) and its entry node's
edges under drug_entry "nodes" (drug_entry_nodes.add_neomorphic_allele_nodes) act on PROTEIN:CREBBP."""
import json, sys, tempfile
from pathlib import Path
import pandas as pd
from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data

root = Path(tempfile.mkdtemp(dir=sys.argv[1]))
graph, evidence = root / "graph", root / "evidence"
graph.mkdir(); evidence.mkdir()
pd.DataFrame({"node_id": ["GENE:CREBBP", "PROTEIN:CREBBP", "GENE:HTT", "PROTEIN:HTT"], "node_type": ["gene", "protein", "gene", "protein"],
              "degree": [1, 1, 1, 1]}).to_parquet(graph / "nodes.parquet")
pd.DataFrame({"source_id": ["GENE:CREBBP", "GENE:HTT"], "target_id": ["PROTEIN:CREBBP", "PROTEIN:HTT"], "relation_type": ["encodes", "encodes"]}).to_parquet(graph / "edges.parquet")
(graph / "relation_types.json").write_text(json.dumps(["encodes"]))
pd.DataFrame({"gene_node_id": ["GENE:CREBBP", "GENE:HTT"], "protein_node_id": ["PROTEIN:CREBBP", "PROTEIN:HTT"]}).to_parquet(graph / "gene_to_protein.parquet")
rows = [("HTT|CAG_repeat_expansion", "gene"), ("drug:crebbp_inhibitor", "drug")]
pd.DataFrame([{"perturbation_id": pid, "perturbation_type": kind, "perturbation_label": pid, "group_id": pid, "symptom": "anxiety", "relation": "induces",
               "grade": "A" if kind == "gene" else "B", "weight": 1.0, "in_metabolic_layer": False,
               "perturbation_nodes": json.dumps([["GENE:CREBBP", -1.0, 1.0]]), "positive_report_count": 1} for pid, kind in rows]).to_parquet(evidence / "evidence_records.parquet")
data = load_experiment_data(graph, evidence, drug_entry="targets")
for pid, seeds in zip(data.perturbation_ids, data.perturbation_seeds):
    print(pid, "->", [data.node_ids[s] for s in seeds])
