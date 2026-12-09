"""How many edges of the merged graph's signalling and transcription layers share (source, target, relation) with
another edge of the opposite sign, on data/raw/omnipath (the files on this container's disk, read 28 November 2026)."""
from pathlib import Path
import pandas as pd
from mechanistic_pathway_learning.graph.build_physiology_graph import (
    build_signaling_layer, build_transcription_layer, load_curated_edge_sign_overrides,
    load_admitted_receptor_g_alpha_coupling, load_receptor_g_alpha_transducer_roles,
    DEFAULT_CURATED_EDGE_SIGN_OVERRIDES_PATH, DEFAULT_ADMITTED_RECEPTOR_G_ALPHA_COUPLING_PATH)

empty_nodes = pd.DataFrame(columns=["node_id", "node_type", "display_name", "gene_symbol", "in_metabolic_layer", "degree"])
_, signalling_edges, _ = build_signaling_layer(
    empty_nodes, Path("data/raw/omnipath/omnipath_interactions.tsv"),
    curated_sign_overrides=load_curated_edge_sign_overrides(DEFAULT_CURATED_EDGE_SIGN_OVERRIDES_PATH),
    admitted_receptor_g_alpha_coupling=load_admitted_receptor_g_alpha_coupling(DEFAULT_ADMITTED_RECEPTOR_G_ALPHA_COUPLING_PATH),
    transducer_role_of_pair=load_receptor_g_alpha_transducer_roles(DEFAULT_ADMITTED_RECEPTOR_G_ALPHA_COUPLING_PATH),
    typed_coupling_relations=True)
_, transcription_edges = build_transcription_layer(empty_nodes, Path("data/raw/omnipath/collectri_interactions.tsv"))
edges = pd.concat([signalling_edges, transcription_edges], ignore_index=True).drop_duplicates()
key = ["source_id", "target_id", "relation_type"]
signs_per_key = edges.groupby(key).sign.nunique()
conflicting = signs_per_key[signs_per_key > 1]
print("edges:", len(edges))
print("keys carrying two signs, by relation:", conflicting.groupby(level="relation_type").size().to_dict())
rows_lost = len(edges) - len(edges.drop_duplicates(key))
print("rows a drop_duplicates on (source, target, relation) removes:", rows_lost)
print(edges.set_index(key).loc[conflicting.index[:6]].reset_index().to_string())
