"""Scratch: distinct intermediate nodes of the GENE:SCN7A -> VM_c paths of up to 5 edges on H (reuses hybrid_analysis's adjacency)."""
import sys, runpy
from collections import defaultdict
import pandas as pd
BUILD = sys.argv[1]
ns = runpy.run_path(sys.argv[2], run_name="not_main") if False else None
nodes = pd.read_parquet(f"{BUILD}/nodes.parquet"); edges = pd.read_parquet(f"{BUILD}/edges.parquet")
rows = edges[["source_id","target_id","relation_type","sign"]].copy()
sub = rows[rows.relation_type=="substrate_of"]
dep = pd.DataFrame({"source_id":sub.target_id,"target_id":sub.source_id,"relation_type":"depletes_substrate","sign":-1.0})
rev = set(nodes.loc[nodes.reversible.astype("boolean").fillna(False).astype(bool),"node_id"])
prod = rows[(rows.relation_type=="product_of") & rows.source_id.isin(rev)]
opp = pd.DataFrame({"source_id":prod.target_id,"target_id":prod.source_id,"relation_type":"product_opposes","sign":-1.0})
A = pd.concat([rows,dep,opp]); cur=set(nodes.loc[nodes.is_currency.astype("boolean").fillna(False).astype(bool),"node_id"]); A=A[~A.source_id.isin(cur)]
out=defaultdict(list)
for s,t,r in zip(A.source_id,A.target_id,A.relation_type): out[s].append((t,r))
inter=defaultdict(int)
def walk(n,vis,trail,d):
    for t,r in out.get(n,[]):
        if t=="VM_c":
            for x in trail: inter[x]+=1
        elif d>1 and t not in vis: walk(t,vis|{t},trail+[t],d-1)
walk("GENE:SCN7A",{"GENE:SCN7A"},[],5)
name=nodes.set_index("node_id").display_name
for k,v in sorted(inter.items(), key=lambda kv:-kv[1]): print(v, k, name.get(k))
