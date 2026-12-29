"""Where on the v0.5 graph can a signed sum fall below -1? Counts only; no encoder is run."""
import json, sys
import pandas as pd
graph_dir = sys.argv[1]
edges = pd.read_parquet(f"{graph_dir}/edges.parquet")
nodes = pd.read_parquet(f"{graph_dir}/nodes.parquet")
type_of_node = dict(zip(nodes.node_id, nodes.node_type))
edges["source_type"] = edges.source_id.map(type_of_node)
edges["target_type"] = edges.target_id.map(type_of_node)
total_edges = len(edges)
negative_edges = edges[edges.sign < 0]
print(f"edges {total_edges}, nodes {len(nodes)}")
print(f"negative-sign edges: {len(negative_edges)} ({100*len(negative_edges)/total_edges:.2f}% of edges)")
print("\nnegative-sign edges by relation, with the kinds of node at each end:")
table = (negative_edges.groupby(["relation_type", "source_type", "target_type"]).size()
         .sort_values(ascending=False))
for (relation, source_type, target_type), count in table.items():
    print(f"  {count:7d}  {relation:38s} {source_type:16s} -> {target_type}")
negative_in_degree = negative_edges.groupby("target_id").size()
print(f"\nnodes with at least one negative in-edge: {len(negative_in_degree)} ({100*len(negative_in_degree)/len(nodes):.2f}% of nodes)")
print(f"  with two or more: {(negative_in_degree >= 2).sum()};  with five or more: {(negative_in_degree >= 5).sum()};  largest: {negative_in_degree.max()}")
print("  by kind of target node:")
for node_type, count in negative_in_degree.index.map(type_of_node).value_counts().items():
    print(f"    {count:6d}  {node_type}")
print("\nevery (relation, source kind) pair, to see which relations read a reaction node:")
pair_table = edges.groupby(["relation_type", "source_type"]).size()
for (relation, source_type), count in pair_table.items():
    flag = "   <-- source is a reaction" if source_type == "reaction" else ""
    print(f"  {count:7d}  {relation:38s} from {source_type}{flag}")
print("\nsign values present per relation:")
for relation, signs in edges.groupby("relation_type").sign.unique().items():
    print(f"  {relation:38s} {sorted(float(value) for value in signs)}")
