"""H at 03cc9190 (option (b) built): Nax's edges, the diff against H at 4c764622, and h(VM_c) at uniform gains."""
import sys, json
import numpy as np, pandas as pd, scipy.sparse as sp
src = open(sys.argv[1]).read().split("ids, idx, ent = build(edges)")[0]
sys.argv = [sys.argv[0], sys.argv[2], "nocarriers"]
exec(src)
e_c = pd.read_parquet(sys.argv[0] and "%s/../chk_H/edges.parquet" % sys.argv[1])
nax = edges[(edges.source_id == NAX) | (edges.target_id == NAX)]
print("Nax edges at 03cc9190:"); print(nax[["source_id", "target_id", "relation_type", "sign", "weight"]].to_string(index=False))
print("evidence of the driving_force edge:", nax[nax.relation_type == "driving_force"].evidence_source.tolist())
key = ["source_id", "target_id", "relation_type"]
m = edges.merge(e_c, on=key, how="outer", indicator=True, suffixes=("_b", "_c"))
print("edges only at 03cc9190:", m[m._merge == "left_only"][key].values.tolist())
print("edges only at 4c764622:", m[m._merge == "right_only"][key].values.tolist())
both = m[m._merge == "both"]
print("same ends, different sign or weight:", int(((both.sign_b != both.sign_c) | ((both.weight_b - both.weight_c).abs() > 1e-12)).sum()))
s = json.load(open(f"{sys.argv[1]}/neuronal_variant_summary.json"))
print("summary conductance_edges:", s["conductance_edges"], "total", sum(s["conductance_edges"].values()))
print("summary flagged:", s.get("population_nodes_with_a_flagged_conductance"))
print("summary population_nodes_without_a_conductance_edge:", s.get("population_nodes_without_a_conductance_edge", "key absent"))
ids, idx, ent = build(edges)
rels = sorted(set(ent.r))
into_vm = ent[ent.t == idx[VM]]; print("VM_c entering:", len(into_vm), "sum w", round(into_vm.w.sum(), 4))
for g in (0.1, 0.5, 0.9):
    A = sp.csr_matrix((np.full(len(ent), g) * ent.v.values, (ent.t.values, ent.s.values)), shape=(len(ids), len(ids)))
    u = np.zeros(len(ids)); u[idx[SEED]] = 1.0; h = u.copy()
    for _ in range(500): h = A @ h + u
    print(f"uniform g={g}: h(VM_c) {h[idx[VM]]:+.3e}")
