"""Independent check of T1/T2 on fixture F at 4c764622. Run from chk_src root: PYTHONPATH=. python -B chk_F.py"""
import itertools, math, random, sys
import numpy as np
import torch
from tests.test_item37a_structure import (sodium_leak_import, sodium_leak_splits_with, NAX_ROW_OF_4_DECEMBER, NAX_ROW_OF_OPTION_B)
from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder as LRE

VM = "VM_c"; SEED = "GENE:SCN7A"

def entries_of(nodes, edges, relation_types):
    nodes = nodes.reset_index(drop=True)
    index = {n: i for i, n in enumerate(nodes.node_id)}
    rels = list(relation_types)
    for r in edges.relation_type.unique():
        if r not in rels:
            rels.append(r)
    src = torch.tensor([index[s] for s in edges.source_id]); tgt = torch.tensor([index[t] for t in edges.target_id])
    rel = torch.tensor([rels.index(r) for r in edges.relation_type]); sign = torch.tensor(edges.sign.astype(float).values, dtype=torch.float32)
    weight = torch.tensor(edges.weight.fillna(1.0).astype(float).values, dtype=torch.float32) if "weight" in edges else None
    currency = torch.tensor(nodes.is_currency.fillna(False).astype(bool).values)
    reversible = torch.tensor(nodes.reversible.fillna(False).astype(bool).values) if "reversible" in nodes else None
    e = LRE.expanded_adjacency_entries(len(nodes), rels, src, tgt, rel, sign, currency, None, "graph", reversible, weight)
    vals = LRE.normalised_adjacency_values(e, len(nodes), "total_in_degree")
    out = []
    for k in range(len(e["source"])):
        out.append(dict(s=nodes.node_id[int(e["source"][k])], t=nodes.node_id[int(e["target"][k])],
                        r=e["relation_names"][int(e["relation"][k])], sign=float(e["sign"][k]), w=float(e["weight"][k]), v=float(vals[k])))
    return nodes, out, rels

def own_entries(nodes, edges):
    """Pure-python derivation, independent of the encoder: graph edges minus those leaving currency nodes, plus depletes_substrate."""
    cur = dict(zip(nodes.node_id, nodes.is_currency.fillna(False).astype(bool)))
    rev = dict(zip(nodes.node_id, nodes.reversible.fillna(False).astype(bool)))
    out = []
    for row in edges.itertuples():
        w = 1.0 if (not hasattr(row, "weight") or row.weight != row.weight) else float(row.weight)
        out.append((row.source_id, row.target_id, row.relation_type, float(row.sign), w))
        if row.relation_type == "substrate_of":
            out.append((row.target_id, row.source_id, "depletes_substrate", -1.0, w))
        if row.relation_type == "product_of" and rev.get(row.source_id):
            out.append((row.target_id, row.source_id, "product_opposes", -1.0, w))
    out = [e for e in out if not cur.get(e[0], False)]
    indeg = {}
    for s, t, r, sg, w in out:
        indeg[t] = indeg.get(t, 0.0) + w
    return [dict(s=s, t=t, r=r, sign=sg, w=w, v=sg * w / indeg[t]) for s, t, r, sg, w in out]

def paths(entries, src, dst, maxlen):
    adj = {}
    for e in entries:
        adj.setdefault(e["s"], []).append(e)
    found = []
    def dfs(node, seen, chain):
        if len(chain) > maxlen: return
        if node == dst and chain:
            found.append(list(chain)); return
        for e in adj.get(node, []):
            if e["t"] in seen: continue
            chain.append(e); seen.add(e["t"]); dfs(e["t"], seen, chain); seen.discard(e["t"]); chain.pop()
    dfs(src, {src}, [])
    return found

def fixed_point(nodes_list, entries, gains, seed, cone=False):
    idx = {n: i for i, n in enumerate(nodes_list)}; N = len(nodes_list)
    vals = [e["v"] for e in entries]
    if cone:
        adj = {}
        for e in entries: adj.setdefault(e["s"], []).append(e["t"])
        reached = {seed}; stack = [seed]
        while stack:
            n = stack.pop()
            for t in adj.get(n, []):
                if t not in reached: reached.add(t); stack.append(t)
        div = {}
        for e in entries:
            if e["s"] in reached: div[e["t"]] = div.get(e["t"], 0.0) + e["w"]
        vals = [e["sign"] * e["w"] / div[e["t"]] if e["t"] in div else 0.0 for e in entries]
    A = np.zeros((N, N))
    for e, v in zip(entries, vals):
        A[idx[e["t"]], idx[e["s"]]] += gains[e["r"]] * v
    u = np.zeros(N); u[idx[seed]] = 1.0
    return np.linalg.solve(np.eye(N) - A, u), idx

variants = {"(c) head": sodium_leak_import(),
            "NALCN row b78a239d": sodium_leak_import(splits=sodium_leak_splits_with(NAX_ROW_OF_4_DECEMBER)),
            "(b) Na-only": sodium_leak_import(splits=sodium_leak_splits_with(NAX_ROW_OF_OPTION_B))}
for name, (nodes, edges, relation_types, summary) in variants.items():
    print("=" * 30, name, "nodes", len(nodes), "edges", len(edges))
    nodes_df, ent, rels = entries_of(nodes, edges, relation_types)
    own = own_entries(nodes_df, edges)
    # cross-check own vs encoder entries
    key = lambda e: (e["s"], e["t"], e["r"], round(e["sign"], 6), round(e["w"], 6), round(e["v"], 9))
    a = sorted(map(key, ent)); b = sorted(map(key, own))
    print("own derivation == encoder entries:", a == b, len(a), len(b))
    into_vm = [e for e in ent if e["t"] == VM]
    print("VM_c entering:", [(e["s"], e["r"], e["sign"], round(e["w"], 4)) for e in into_vm], "divisor", round(sum(e["w"] for e in into_vm), 4))
    print("Nax out:", [(e["t"], e["r"], e["sign"], round(e["w"], 4)) for e in ent if e["s"] == "MAR_NAX_SODIUM"])
    print("Nax in:", [(e["s"], e["r"], e["sign"], round(e["w"], 4)) for e in ent if e["t"] == "MAR_NAX_SODIUM"])
    print("Na e -> VM_c edge?", any(e["s"] == "NEURON_MAM02519e" and e["t"] == VM for e in ent))
    ps = paths(ent, SEED, VM, 8)
    print("simple paths SCN7A -> VM_c (<=8 edges):", len(ps))
    for p in sorted(ps, key=len):
        raw = math.prod(e["sign"] * e["w"] for e in p); nv = math.prod(e["v"] for e in p)
        print(f"  len {len(p)} raw {raw:+.4f} norm {nv:+.6f} :: " + " | ".join(f"{e['s']} -{e['r']}({e['sign']:+.0f},{e['w']:.4f})->" for e in p) + " VM_c")
    nlist = list(nodes_df.node_id)
    for g in (0.1, 0.5, 0.9):
        gains = {r: g for r in set(e["r"] for e in ent)}
        h, idx = fixed_point(nlist, ent, gains, SEED)
        hc, _ = fixed_point(nlist, ent, gains, SEED, cone=True)
        print(f"  uniform g={g}: h(VM_c) total_in_degree {h[idx[VM]]:+.6f} cone {hc[idx[VM]]:+.6f}  h(Na c) {h[idx['NEURON_MAM02519c']]:+.6f} h(Na e) {h[idx['NEURON_MAM02519e']]:+.6f}")
    # random per-relation gains in (0, 0.9)
    relset = sorted(set(e["r"] for e in ent)); rng = random.Random(0); pos = neg = 0; extremes = []
    for trial in range(20000):
        gains = {r: rng.uniform(1e-4, 0.9) for r in relset}
        h, idx = fixed_point(nlist, ent, gains, SEED)
        v = h[idx[VM]]
        if v > 0: pos += 1
        else: neg += 1
        extremes.append((v, gains))
    extremes.sort(key=lambda x: x[0])
    print(f"  random per-relation gains (20000 draws, total_in_degree): positive {pos}, negative {neg}; min {extremes[0][0]:+.3e} max {extremes[-1][0]:+.3e}")
    print("   gains at max:", {k: round(v, 3) for k, v in extremes[-1][1].items()})
    print("   gains at min:", {k: round(v, 3) for k, v in extremes[0][1].items()})
