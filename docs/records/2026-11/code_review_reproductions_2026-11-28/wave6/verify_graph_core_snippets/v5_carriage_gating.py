"""Verify F5: family, kind, records and the gate of plasma carriage edges from each of plasma_binding's two sources,
of a BRENDA cofactor_of edge and of the manganese extension's UniProt cofactor edge, under configs/edge_prior_tiers.csv."""
import pandas as pd
from mechanistic_pathway_learning.graph import plasma_binding
from mechanistic_pathway_learning.graph.edge_evidence import edge_evidence_table, edge_priors, read_edge_tiers

edges_to_classify = pd.DataFrame([
    {"source_id": "MAM01450e", "target_id": "GENE:SERPINA6", "relation_type": "binds", "sign": 0.0, "evidence_source": plasma_binding.CURATED_EVIDENCE},
    {"source_id": "MAM01450e", "target_id": "GENE:SERPINA6", "relation_type": "binds", "sign": 0.0, "evidence_source": plasma_binding.UNIPROT_EVIDENCE},
    {"source_id": "MAM02040c", "target_id": "PROTEIN:GPT", "relation_type": "cofactor_of", "sign": 1.0, "evidence_source": "BRENDA CC BY 4.0 (3 references, symbol)"},
    {"source_id": "MN2c", "target_id": "PROTEIN:ARG1", "relation_type": "cofactor_of", "sign": 1.0, "evidence_source": "UniProt cofactor Mn(2+)"},
])
evidence = edge_evidence_table(edges_to_classify, pd.DataFrame(), set())
gated, prior_probability, prior_strength = edge_priors(evidence, read_edge_tiers())
evidence = evidence.assign(evidence_source=edges_to_classify.evidence_source, gated=gated, prior=prior_probability, strength=prior_strength)
print(evidence[["evidence_source", "family", "kind", "records", "gated", "prior", "strength"]].to_string())
