"""edge_evidence's docstring says plasma binders and cofactors do not enter the edge priors; the curated plasma
carriage edge (plasma_binding.CURATED_EVIDENCE) and a BRENDA cofactor edge are both gated."""
import pandas as pd
from mechanistic_pathway_learning.graph.edge_evidence import edge_evidence_table, edge_priors, read_edge_tiers
from mechanistic_pathway_learning.graph.plasma_binding import CURATED_EVIDENCE, UNIPROT_EVIDENCE

edges = pd.DataFrame([
    {"source_id": "MAM02968e", "target_id": "GENE:SERPINA6", "relation_type": "binds", "sign": 0.0, "evidence_source": CURATED_EVIDENCE},
    {"source_id": "MAM02968e", "target_id": "GENE:ALB", "relation_type": "binds", "sign": 0.0, "evidence_source": UNIPROT_EVIDENCE},
    {"source_id": "MAM01600m", "target_id": "GENE:MMUT", "relation_type": "cofactor_of", "sign": 1.0, "evidence_source": "BRENDA CC BY 4.0 (3 references, name)"},
])
evidence = edge_evidence_table(edges, pd.DataFrame(), set())
gated, probability, strength = edge_priors(evidence, read_edge_tiers())
print(evidence.assign(gated=gated, prior=probability, strength=strength)[["family", "kind", "records", "gated", "prior", "strength"]].to_string())
