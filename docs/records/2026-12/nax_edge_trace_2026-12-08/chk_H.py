"""Independent analysis of H (own rebuild chk_H at 4c764622). Run from chk_src root with PYTHONPATH=."""
import json, math, random, sys, collections
import numpy as np, pandas as pd, torch, scipy.sparse as sp, scipy.sparse.linalg as spl
from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder as LRE
from mechanistic_pathway_learning.graph.cofactor_edges import cofactor_edge_mask
from mechanistic_pathway_learning.graph.membrane_potential import conductance_edge_for_a_pore
G = sys.argv[1]; USE_CARRIERS = len(sys.argv) > 2 and sys.argv[2] == "carriers"
nodes = pd.read_parquet(f"{G}/nodes.parquet"); edges = pd.read_parquet(f"{G}/edges.parquet")
relation_types = json.load(open(f"{G}/relation_types.json"))
VM, SEED, NAX = "VM_c", "GENE:SCN7A", "MAR_NAX_SODIUM"

def build(edges):
    ids = list(nodes.node_id); idx = {n: i for i, n in enumerate(ids)}
    rels = list(relation_types) + [r for r in edges.relation_type.unique() if r not in relation_types]
    src = np.array([idx[s] for s in edges.source_id]); tgt = np.array([idx[t] for t in edges.target_id])
    rel = np.array([rels.index(r) for r in edges.relation_type])
    cur = nodes.is_currency.fillna(False).astype(bool).values
    rev = nodes.reversible.fillna(False).astype(bool).values
    cof = None
    if USE_CARRIERS:
        cof = torch.as_tensor(cofactor_edge_mask(src, tgt, rel, rels, nodes.base_metabolite_id.values, nodes.display_name.values, cur, carrier_rule="all"))
    e = LRE.expanded_adjacency_entries(len(ids), rels, torch.as_tensor(src), torch.as_tensor(tgt), torch.as_tensor(rel),
                                       torch.as_tensor(edges.sign.astype(float).values, dtype=torch.float32),
                                       torch.as_tensor(cur), cof, "graph", torch.as_tensor(rev),
                                       torch.as_tensor(edges.weight.fillna(1.0).astype(float).values, dtype=torch.float64))
    v = LRE.normalised_adjacency_values(e, len(ids), "total_in_degree")
    ent = pd.DataFrame(dict(s=e["source"].numpy(), t=e["target"].numpy(), r=[e["relation_names"][i] for i in e["relation"].numpy()],
                            sign=e["sign"].double().numpy(), w=e["weight"].double().numpy(), v=v.double().numpy()))
    return ids, idx, ent

def solve(ids, idx, ent, gains, seed=SEED, values=None):
    vals = ent.v.values if values is None else values
    g = ent.r.map(gains).values
    A = sp.csr_matrix((g * vals, (ent.t.values, ent.s.values)), shape=(len(ids), len(ids)))
    u = np.zeros(len(ids)); u[idx[seed]] = 1.0
    return spl.spsolve((sp.identity(len(ids), format="csr") - A).tocsc(), u)

def cone_values(ent, idx, seed=SEED):
    out = collections.defaultdict(list)
    for s, t in zip(ent.s.values, ent.t.values): out[s].append(t)
    reached = {idx[seed]}; stack = [idx[seed]]
    while stack:
        n = stack.pop()
        for t in out[n]:
            if t not in reached: reached.add(t); stack.append(t)
    inside = ent.s.isin(reached).values
    div = pd.Series(ent.w.values * inside).groupby(ent.t.values).sum()
    d = div.reindex(ent.t.values).values
    return np.where(d > 0, ent.sign.values * ent.w.values / np.where(d > 0, d, 1), 0.0)

ids, idx, ent = build(edges)
name = dict(zip(nodes.node_id, nodes.display_name))
print("carriers applied:", USE_CARRIERS, "| entries", len(ent))
into_vm = ent[ent.t == idx[VM]]
print("VM_c entering entries:", len(into_vm), "relations", into_vm.r.value_counts().to_dict(), "sum w", round(into_vm.w.sum(), 4))
print("extracellular pools among VM_c sources:", [ids[s] for s in into_vm.s if ids[s].endswith("e")])
nac = idx["NEURON_MAM02519c"]; nae = idx["NEURON_MAM02519e"]
row = into_vm[into_vm.s == nac].iloc[0]; print("Na c -> VM_c:", row.sign, round(row.w, 4), "normalised", round(row.v, 6))
inc = ent[ent.t == nac]; print("Na c in-entries:", len(inc), inc.r.value_counts().to_dict())
nax_prod = inc[inc.s == idx[NAX]]; print("Nax -> Na c entry:", nax_prod[["r", "sign", "w", "v"]].values.tolist())
print("Na c out-entries:", [(ids[t], r, s) for t, r, s in ent[ent.s == nac][["t", "r", "sign"]].values])
print("Nax in:", [(ids[s], r) for s, r in ent[ent.t == idx[NAX]][["s", "r"]].values], "Nax out:", [(ids[t], r, sg) for t, r, sg in ent[ent.s == idx[NAX]][["t", "r", "sign"]].values])
print("SCN7A out:", [(ids[t], r) for t, r in ent[ent.s == idx[SEED]][["t", "r"]].values])
print("Na e -> VM_c?", bool(((ent.s == nae) & (ent.t == idx[VM])).any()), "| Na e out-entries", ent[ent.s == nae].r.value_counts().to_dict(), "in", int((ent.t == nae).sum()))

# paths up to L edges by DFS with simple-path constraint
adj = collections.defaultdict(list)
for k, (s, t) in enumerate(zip(ent.s.values, ent.t.values)): adj[s].append(k)
L = int(sys.argv[3]) if len(sys.argv) > 3 else 6
found = collections.defaultdict(list)
def dfs(node, seen, chain):
    if node == idx[VM] and chain:
        found[len(chain)].append(list(chain)); return
    if len(chain) >= L: return
    for k in adj[node]:
        t = ent.t.values[k]
        if t in seen: continue
        seen.add(t); chain.append(k); dfs(t, seen, chain); chain.pop(); seen.discard(t)
dfs(idx[SEED], {idx[SEED]}, [])
for n in sorted(found):
    raws = [math.prod(ent.sign.values[k] * ent.w.values[k] for k in p) for p in found[n]]
    norms = [math.prod(ent.v.values[k] for k in p) for p in found[n]]
    print(f"paths of {n} edges: {len(found[n])}, positive {sum(r > 0 for r in raws)}, negative {sum(r < 0 for r in raws)}, sum normalised {sum(norms):+.3e}, sum positive {sum(x for x in norms if x > 0):+.3e}")
    if n <= 4 or (n == L):
        for p, rw, nv in sorted(zip(found[n], raws, norms), key=lambda x: -abs(x[2]))[:20]:
            print(f"   raw {rw:+.4f} norm {nv:+.3e} :: " + " > ".join(f"{ids[ent.s.values[k]]} -{ent.r.values[k]}->" for k in p))
lactate = [i for i, n in enumerate(ids) if "lactate" in str(name.get(n, "")).lower()]
on_paths = {ent.s.values[k] for n in found for p in found[n] for k in p} | {ent.t.values[k] for n in found for p in found[n] for k in p}
print("lactate nodes on any path of <=", L, "edges:", [ids[i] for i in on_paths if i in set(lactate)])

# fixed points: as built, plus NALCN edge, plus Na-only edge (added in memory)
def with_direct(weight):
    e2 = pd.concat([edges, pd.DataFrame([{"source_id": NAX, "target_id": VM, "relation_type": "driving_force", "sign": 1.0, "evidence_source": "check", "weight": weight}])], ignore_index=True)
    return build(e2)
variants = {"as built (c)": (ids, idx, ent), "+NALCN": with_direct(conductance_edge_for_a_pore(None, "NALCN")[1]),
            "+Na-only": with_direct(conductance_edge_for_a_pore("Na+", None)[1])}
rels = sorted(set(ent.r))
for vname, (i2, x2, e2) in variants.items():
    for g in (0.1, 0.5, 0.9):
        h = solve(i2, x2, e2, {r: g for r in rels} | {"driving_force": g})
        hc = solve(i2, x2, e2, {r: g for r in rels} | {"driving_force": g}, values=cone_values(e2, x2))
        print(f"{vname} g={g}: h(VM_c) {h[x2[VM]]:+.3e} cone {hc[x2[VM]]:+.3e} h(Na c) {h[x2['NEURON_MAM02519c']]:+.4e} h(Na e) {h[x2['NEURON_MAM02519e']]:+.4e}")
json.dump({"rels": rels}, open("/dev/null", "w"))
