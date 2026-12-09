"""Sign of h(VM_c) for +1 at GENE:SCN7A on H under random per-relation gains, by fixed-point iteration.
Args: <chk_H.py> <graph dir> <nocarriers|carriers> <draws>. Run from chk_src with PYTHONPATH=."""
import sys, time, random
import numpy as np, pandas as pd, scipy.sparse as sp
src = open(sys.argv[1]).read().split("ids, idx, ent = build(edges)")[0]
draws = int(sys.argv[4]); sys.argv = [sys.argv[0], sys.argv[2], sys.argv[3]]
exec(src)
from mechanistic_pathway_learning.graph.membrane_potential import conductance_edge_for_a_pore
ids, idx, ent = build(edges)
def with_direct(weight):
    e2 = pd.concat([edges, pd.DataFrame([{"source_id": NAX, "target_id": VM, "relation_type": "driving_force", "sign": 1.0, "evidence_source": "check", "weight": weight}])], ignore_index=True)
    return build(e2)
rels = sorted(set(ent.r)); print("carriers:", USE_CARRIERS, "| relations", len(rels), flush=True)
row_abs = pd.Series(np.abs(ent.v.values)).groupby(ent.t.values).sum(); print("max row sum of |S|:", float(row_abs.max()), flush=True)
weighted_kinds = nodes.node_type.isin(["gene", "reaction", "protein_entity"]).values
def run(i2, x2, e2, gains, node_w=None, sweeps=500):
    A = sp.csr_matrix((e2.r.map(gains).values * e2.v.values, (e2.t.values, e2.s.values)), shape=(len(i2), len(i2)))
    u = np.zeros(len(i2)); u[x2[SEED]] = 1.0
    if node_w is not None:
        A = sp.diags(node_w) @ A; u = node_w * u
    h = u.copy()
    for _ in range(sweeps):
        h = A @ h + u
    return h[x2[VM]]
# check the iteration against the direct solve the trace and chk_H.out report (uniform g = 0.5 and 0.9)
for g in (0.5, 0.9):
    print(f"iteration check uniform g={g}: h(VM_c) {run(ids, idx, ent, {r: g for r in rels}):+.4e}", flush=True)
rng = random.Random(7); nrng = np.random.default_rng(7)
variants = {"(c) as built": (ids, idx, ent), "(b) +Na-only edge": with_direct(conductance_edge_for_a_pore("Na+", None)[1]),
            "+NALCN-class edge": with_direct(conductance_edge_for_a_pore(None, "NALCN")[1])}
for vname, (i2, x2, e2) in variants.items():
    t0 = time.time(); plain, weighted = [], []
    for trial in range(draws):
        gains = {r: rng.uniform(1e-4, 0.9) for r in rels}; gains["binds"] = rng.uniform(-0.9, 0.9)
        plain.append((run(i2, x2, e2, gains), gains))
        node_w = np.where(weighted_kinds[: len(i2)], nrng.uniform(0.0, 1.0, len(i2)), 1.0)
        node_w[x2[SEED]] = max(node_w[x2[SEED]], 1e-3)
        weighted.append(run(i2, x2, e2, gains, node_w))
    plain.sort(key=lambda x: x[0]); pos = sum(v > 0 for v, _ in plain); posw = sum(v > 0 for v in weighted)
    print(f"{vname}: {draws} draws: positive {pos}, negative {draws - pos}; min {plain[0][0]:+.3e} max {plain[-1][0]:+.3e} | "
          f"with random node weights in [0,1] on genes, reactions and entities: positive {posw}, negative {draws - posw}, "
          f"min {min(weighted):+.3e} max {max(weighted):+.3e} ({time.time() - t0:.0f} s)", flush=True)
    print("   gains at the max:", {k: round(v, 3) for k, v in plain[-1][1].items()}, flush=True)
corners = {"all 0.9": {}, "dep~0": {"depletes_substrate": 1e-4}, "dep~0, sub~0": {"depletes_substrate": 1e-4, "substrate_of": 1e-4},
           "prod~0": {"product_of": 1e-4}, "dep~0, df only Na-pool kept": {"depletes_substrate": 1e-4, "changes_ion_pool": 1e-4},
           "dep~0, binds -0.9": {"depletes_substrate": 1e-4, "binds": -0.9}, "dep~0, activates 0.9, others 0.05": None}
for cname, low in corners.items():
    if low is None:
        gains = {r: 0.05 for r in rels} | {"catalyzed_by": 0.9, "product_of": 0.9, "activates": 0.9, "driving_force": 0.9, "depletes_substrate": 1e-4}
    else:
        gains = {r: 0.9 for r in rels} | low
    print(f"(c) corner {cname}: h(VM_c) {run(ids, idx, ent, gains):+.3e}", flush=True)
