"""Verify F2: import_reactome_layer with no Reactome input, base edges holding one (source, target, relation) at +1
and -1 (and a second pair with one sign and two evidence sources)."""
import pandas as pd
from mechanistic_pathway_learning.graph.reactome_import import import_reactome_layer

gene_nodes = pd.DataFrame([
    {"node_id": f"GENE:{symbol}", "node_type": "gene", "display_name": symbol, "compartment": None, "base_metabolite_id": None,
     "is_currency": False, "gene_symbol": symbol, "degree": 0} for symbol in ("FOS", "ABCB1", "SRC", "EGFR")])
base_edges = pd.DataFrame([
    {"source_id": "GENE:FOS", "target_id": "GENE:ABCB1", "relation_type": "regulates_transcription_of", "sign": -1.0, "evidence_source": "CollecTRI"},
    {"source_id": "GENE:FOS", "target_id": "GENE:ABCB1", "relation_type": "regulates_transcription_of", "sign": 1.0, "evidence_source": "CollecTRI"},
    {"source_id": "GENE:SRC", "target_id": "GENE:EGFR", "relation_type": "activates", "sign": 1.0, "evidence_source": "OmniPath"},
    {"source_id": "GENE:SRC", "target_id": "GENE:EGFR", "relation_type": "activates", "sign": 1.0, "evidence_source": "curated something"},
])
_, variant_edges, _, summary = import_reactome_layer([], gene_nodes, base_edges, ["regulates_transcription_of", "activates"], {}, lambda chebi_id: None,
                                                     ion_bases={}, ion_charges={}, human_gem_participants={},
                                                     brain_expressed_genes=set(), transmitter_bases=set())
print(variant_edges[["source_id", "target_id", "relation_type", "sign", "evidence_source"]].to_string())
print("rows in", len(base_edges), "rows out", len(variant_edges), "edges_removed", summary["edges_removed"], "edges_added", summary["edges_added"])
