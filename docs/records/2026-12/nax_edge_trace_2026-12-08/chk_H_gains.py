"""Sign robustness of h(VM_c) for +1 at GENE:SCN7A on H under random per-relation gains (and, optionally, random
per-node class weights in [0, 1] on gene/reaction/protein nodes, the product rule). Run from chk_src with PYTHONPATH=."""
import sys, time, random, json
import numpy as np, pandas as pd, scipy.sparse as sp, scipy.sparse.linalg as spl
src = open(sys.argv[1]).read().split("ids, idx, ent = build(edges)")[0]
sys.argv = [sys.argv[0], sys.argv[2], sys.argv[3]]
exec(src)
ids, idx, ent = build(edges)
from mechanistic_pathway_learning.graph.membrane_potential import conductance_edge_for_a_pore
def with_direct(weight):
    e2 = pd.concat([edges, pd.DataFrame([{"source_id": NAX, "target_id": VM, "relation_type": "driving_force", "sign": 1.0, "evidence_source": "check", "weight": weight}])], ignore_index=True)
    return build(e2)
rels = sorted(set(ent.r)); print("carriers:", USE_CARRIERS, "relations:", len(rels), rels)
weighted_kinds = nodes.node_type.isin(["gene", "reaction", "protein_entity", "protein"]).values
def run(i2, x2, e2, gains, node_w=None):
    g = e2.r.map(gains).values
    A = sp.csr_matrix((g * e2.v.values, (e2.t.values, e2.s.values)), shape=(len(i2), len(i2)))
    u = np.zeros(len(i2)); u[x2[SEED]] = 1.0
    if node_w is not None:
        W = sp.diags(node_w); A = W @ A; u = node_w * u
    h = spl.spsolve((sp.identity(len(i2), format="csr") - A).tocsc(), u)
    return h[x2[VM]]
rng = random.Random(1); nrng = np.random.default_rng(1)
variants = {"(c) as built": (ids, idx, ent), "(b) +Na-only": with_direct(conductance_edge_for_a_pore("Na+", None)[1])}
N = int(sys.argv[4]) if len(sys.argv) > 4 else 200
for vname, (i2, x2, e2) in variants.items():
    t0 = time.time(); vals = []; vals_w = []
    for trial in range(N):
        gains = {r: rng.uniform(1e-4, 0.9) for r in rels}
        vals.append((run(i2, x2, e2, gains), gains))
        node_w = np.where(weighted_kinds, nrng.uniform(0.0, 1.0, len(i2)) if len(i2) == len(nodes) else 1.0, 1.0)
        node_w[x2[SEED]] = max(node_w[x2[SEED]], 1e-3)
        vals_w.append(run(i2, x2, e2, gains, node_w))
    pos = sum(v > 0 for v, _ in vals); posw = sum(v > 0 for v in vals_w)
    vals.sort(key=lambda x: x[0])
    print(f"{vname}: {N} random per-relation gain draws: positive {pos}, negative {N - pos}; min {vals[0][0]:+.3e} max {vals[-1][0]:+.3e}; "
          f"with random node weights too: positive {posw}, negative {N - posw}; min {min(vals_w):+.3e} max {max(vals_w):+.3e} ({time.time() - t0:.0f} s)")
    print("   gains at the max:", {k: round(v, 3) for k, v in vals[-1][1].items()})
# adversarial corners for (c): every gain at 0.9 except chosen ones near zero
corners = {"dep~0": {"depletes_substrate": 1e-4}, "dep~0,sub~0": {"depletes_substrate": 1e-4, "substrate_of": 1e-4},
           "dep~0,changes_ion_pool~0": {"depletes_substrate": 1e-4, "changes_ion_pool": 1e-4},
           "prod~0": {"product_of": 1e-4}, "prod~0,dep~0": {"product_of": 1e-4, "depletes_substrate": 1e-4}}
for cname, low in corners.items():
    gains = {r: 0.9 for r in rels} | low
    print(f"(c) corner {cname}: h(VM_c) {run(ids, idx, ent, gains):+.3e}")
