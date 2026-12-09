"""Reaction brain value with the build's own catalyzed_by direction (gene -> reaction, build_metabolic_layer line 228)."""
import pandas as pd
from mechanistic_pathway_learning.graph.build_physiology_graph import propagate_brain_expression_to_reactions

nodes = pd.DataFrame([
    {"node_id": "GENE:GCLC", "node_type": "gene", "brain_median_tpm_max": 2.0},
    {"node_id": "GENE:DPM1", "node_type": "gene", "brain_median_tpm_max": 3.5},
    {"node_id": "MAR00001", "node_type": "reaction", "brain_median_tpm_max": float("nan")},
])
build_direction = pd.DataFrame([
    {"source_id": "GENE:GCLC", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0},
    {"source_id": "GENE:DPM1", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0},
])
test_direction = build_direction.rename(columns={"source_id": "target_id", "target_id": "source_id"})
for label, edges in (("build direction gene->reaction", build_direction), ("test direction reaction->gene", test_direction)):
    out = propagate_brain_expression_to_reactions(nodes, edges).set_index("node_id")
    print(label, "-> MAR00001 brain_median_tpm_max =", out.loc["MAR00001", "brain_median_tpm_max"])
