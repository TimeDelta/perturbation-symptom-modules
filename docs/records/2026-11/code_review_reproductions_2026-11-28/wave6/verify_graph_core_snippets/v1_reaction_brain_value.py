"""Verify F1: propagate_brain_expression_to_reactions with the build's catalyzed_by direction (gene -> reaction),
after annotate_brain_expression as in build_physiology_graph (reaction rows NaN before propagation)."""
import pandas as pd
from mechanistic_pathway_learning.graph.build_physiology_graph import propagate_brain_expression_to_reactions

nodes_before_propagation = pd.DataFrame([
    {"node_id": "GENE:DPM1", "node_type": "gene", "brain_median_tpm_max": 3.5},
    {"node_id": "GENE:GCLC", "node_type": "gene", "brain_median_tpm_max": 0.4},
    {"node_id": "MAR00001", "node_type": "reaction", "brain_median_tpm_max": float("nan")},
    {"node_id": "MAR00002", "node_type": "reaction", "brain_median_tpm_max": float("nan")},
])
edges_in_build_direction = pd.DataFrame([
    {"source_id": "GENE:DPM1", "target_id": "MAR00001", "relation_type": "catalyzed_by"},
    {"source_id": "GENE:GCLC", "target_id": "MAR00001", "relation_type": "catalyzed_by"},
    {"source_id": "GENE:GCLC", "target_id": "MAR00002", "relation_type": "catalyzed_by"},
])
result = propagate_brain_expression_to_reactions(nodes_before_propagation, edges_in_build_direction).set_index("node_id")
print("build direction:", result[["brain_median_tpm_max", "brain_expression_known"]].to_dict("index"))
edges_reversed_as_in_test = edges_in_build_direction.rename(columns={"source_id": "target_id", "target_id": "source_id"})
result_reversed = propagate_brain_expression_to_reactions(nodes_before_propagation, edges_reversed_as_in_test).set_index("node_id")
print("reversed (test fixture) direction:", result_reversed[["brain_median_tpm_max"]].to_dict("index"))
