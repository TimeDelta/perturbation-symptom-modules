import sys, pandas as pd
for b in ("graph_full", "graph_full_neuronal_pores"):
    d = sys.argv[1] + "/" + b
    n = pd.read_parquet(d + "/nodes.parquet"); e = pd.read_parquet(d + "/edges.parquet")
    print("==", b, len(n), len(e)); 
    if b == "graph_full": print(list(n.columns)); print(list(e.columns))
    rel = [c for c in e.columns if "rel" in c or "type" in c][0]
    m = e[(e.source_id == "MAR11311") | (e.target_id == "MAR11311")]
    print(m[["source_id", "target_id", rel]].to_string())
    row = n[n.node_id == "MAR11311"].iloc[0]
    print({k: row[k] for k in n.columns if k in ("node_type", "name", "gene_rule", "reversible", "is_reversible", "is_currency")})
    ni = n.set_index("node_id")
    for x in ("MAM01413e", "MAM01413c", "NEURON_MAM01413c"):
        if x in ni.index: print(x, "is_currency", ni.loc[x, "is_currency"])
    prod = e[(e.target_id == "MAM01413c") & (e[rel] == "product_of")].source_id.tolist()
    cons = e[(e.source_id == "MAM01413c") & (e[rel] == "substrate_of")].target_id.tolist()
    print("producers", prod); print("consumers", [(c, ni.loc[c, "name"] if "name" in ni.columns else "") for c in cons])
    if b.endswith("pores"):
        pool = "NEURON_MAM01413c"
        a = set(e[e.source_id == "MAM01413e"].target_id) | set(e[e.target_id == "MAM01413e"].source_id)
        p = set(e[e.source_id == pool].target_id) | set(e[e.target_id == pool].source_id)
        print("any-edge joint", len(a & p), "MAR11311" in (a & p))
        inw = set(e[(e.source_id == "MAM01413e") & (e[rel] == "substrate_of")].target_id) & set(e[(e.target_id == pool) & (e[rel] == "product_of")].source_id)
        out = set(e[(e.source_id == pool) & (e[rel] == "substrate_of")].target_id) & set(e[(e.target_id == "MAM01413e") & (e[rel] == "product_of")].source_id)
        print("inward", len(inw), "outward", sorted(out))
        for pore in ("RCT_210420", "MAR_CAV1_CALCIUM", "MAR_CAV3_CALCIUM", "MAR_ORAI_CALCIUM"):
            pe = e[(e.source_id == pore) | (e.target_id == pore)]
            print(pore, pe[rel].value_counts().to_dict())
        for g in ("GENE:TRPV5", "GENE:TRPV6"):
            ge = e[(e.source_id == g) | (e.target_id == g)]
            print(g, ge[rel].value_counts().to_dict())
