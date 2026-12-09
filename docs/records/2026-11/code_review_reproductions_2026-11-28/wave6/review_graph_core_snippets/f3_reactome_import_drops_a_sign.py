"""import_reactome_layer with nothing to import: the base graph's two FOS -> ABCB1 transcription edges (+1 and -1, as
build_transcription_layer writes them from CollecTRI) come back as one, and the summary counts no edge removed."""
import pandas as pd
from mechanistic_pathway_learning.graph.reactome_import import import_reactome_layer

nodes = pd.DataFrame([
    {"node_id": "GENE:FOS", "node_type": "gene", "display_name": "FOS", "compartment": None, "base_metabolite_id": None, "is_currency": False, "gene_symbol": "FOS", "degree": 2},
    {"node_id": "GENE:ABCB1", "node_type": "gene", "display_name": "ABCB1", "compartment": None, "base_metabolite_id": None, "is_currency": False, "gene_symbol": "ABCB1", "degree": 2},
])
edges = pd.DataFrame([
    {"source_id": "GENE:FOS", "target_id": "GENE:ABCB1", "relation_type": "regulates_transcription_of", "sign": 1.0, "evidence_source": "CollecTRI"},
    {"source_id": "GENE:FOS", "target_id": "GENE:ABCB1", "relation_type": "regulates_transcription_of", "sign": -1.0, "evidence_source": "CollecTRI"},
])
_, edge_table, _, summary = import_reactome_layer([], nodes, edges, ["regulates_transcription_of"], {}, lambda chebi: None,
                                                  ion_bases={}, ion_charges={}, human_gem_participants={},
                                                  brain_expressed_genes=set(), transmitter_bases=set())
base_rows = edge_table[edge_table.relation_type == "regulates_transcription_of"]
print("base transcription rows in:", len(edges), "out:", len(base_rows), "signs out:", base_rows.sign.tolist())
print("summary edges_removed:", summary["edges_removed"], "edges_added:", summary["edges_added"])
