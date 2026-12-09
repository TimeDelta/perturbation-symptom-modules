"""Scratch (8 December 2026): SCN7A's routes to VM_c on the hybrid scratch build (base and manganese graphs of the
6 December scratch build at 4fc91c9c; neuronal step at head 4c764622, pores_and_clamped_pools). Not v5, not committed.
Derived relations added as the encoder adds them (depletes_substrate for every substrate_of; product_opposes for the
products of reversible reactions); currency nodes send nothing. Read-only on the build directory.
"""
from __future__ import annotations

import sys
from collections import defaultdict

import numpy as np
import pandas as pd
import scipy.sparse as sp
import scipy.sparse.linalg as spla

BUILD = sys.argv[1]
nodes = pd.read_parquet(f"{BUILD}/nodes.parquet")
edges = pd.read_parquet(f"{BUILD}/edges.parquet")
VM, NA_C, NA_E = "VM_c", "NEURON_MAM02519c", "NEURON_MAM02519e"


def adjacency(edges):
    rows = edges[["source_id", "target_id", "relation_type", "sign", "weight"]].copy()
    rows["weight"] = rows.weight.fillna(1.0)
    sub = rows[rows.relation_type == "substrate_of"]
    dep = pd.DataFrame({"source_id": sub.target_id, "target_id": sub.source_id, "relation_type": "depletes_substrate",
                        "sign": -1.0, "weight": sub.weight})
    reversible = set(nodes.loc[nodes.reversible.astype("boolean").fillna(False).astype(bool), "node_id"])
    prod = rows[(rows.relation_type == "product_of") & rows.source_id.isin(reversible)]
    opp = pd.DataFrame({"source_id": prod.target_id, "target_id": prod.source_id, "relation_type": "product_opposes",
                        "sign": -1.0, "weight": prod.weight})
    allrows = pd.concat([rows, dep, opp], ignore_index=True)
    currency = set(nodes.loc[nodes.is_currency.astype("boolean").fillna(False).astype(bool), "node_id"])
    allrows = allrows[~allrows.source_id.isin(currency)].copy()
    total = allrows.groupby("target_id").weight.sum()
    allrows["normalised"] = allrows.sign * allrows.weight / allrows.target_id.map(total)
    return allrows.reset_index(drop=True)


A = adjacency(edges)
print("graph:", BUILD, "nodes", len(nodes), "edges", len(edges))
for node in ("GENE:SCN7A", "MAR_NAX_SODIUM", NA_C, NA_E):
    out = A[A.source_id == node]
    inn = A[A.target_id == node]
    print(f"\n{node}: out-edges {len(out)} by relation {out.relation_type.value_counts().to_dict()}; "
          f"in-edges {len(inn)} (sum of weights {inn.weight.sum():.4f}) by relation {inn.relation_type.value_counts().to_dict()}")
print("\nEdges out of MAR_NAX_SODIUM and GENE:SCN7A (graph + derived):")
print(A[A.source_id.isin(["GENE:SCN7A", "MAR_NAX_SODIUM"])][["source_id", "target_id", "relation_type", "sign", "weight", "normalised"]].to_string(index=False))
into_vm = A[A.target_id == VM]
print(f"\nVM_c: {len(into_vm)} entering edges, relations {into_vm.relation_type.value_counts().to_dict()}, "
      f"sum of weights {into_vm.weight.sum():.4f}")
print(into_vm[into_vm.source_id.str.startswith("NEURON_")][["source_id", "sign", "weight", "normalised"]].to_string(index=False))
print("\nsign of the cytosolic sodium pool's edge into VM_c:",
      A[(A.source_id == NA_C) & (A.target_id == VM)][["sign", "weight", "normalised"]].to_dict("records"))
print("extracellular sodium pool's edge into VM_c:", A[(A.source_id == NA_E) & (A.target_id == VM)].to_dict("records"))

# Consumers of the cytosolic sodium pool (substrate_of out of NA_C), with what each does next
cons = A[(A.source_id == NA_C) & (A.relation_type == "substrate_of")].target_id.tolist()
print(f"\nReactions taking {NA_C} as a substrate ({len(cons)}):")
for r in cons:
    name = nodes.set_index("node_id").display_name.get(r)
    to_vm = A[(A.source_id == r) & (A.target_id == VM)]
    prods = A[(A.source_id == r) & (A.relation_type == "product_of")].target_id.tolist()
    print(f"  {r} ({name}); own edge into VM_c: {to_vm[['relation_type','sign','weight']].to_dict('records')}; products: {prods}")

# Simple paths up to 5 edges from GENE:SCN7A to VM_c, by product of sign*weight and of normalised values
out = defaultdict(list)
for row in A.itertuples(index=False):
    out[row.source_id].append(row)
found = []


def walk(node, visited, trail, depth):
    for e in out.get(node, []):
        if e.target_id == VM:
            found.append(trail + [e])
        elif depth > 1 and e.target_id not in visited:
            walk(e.target_id, visited | {e.target_id}, trail + [e], depth - 1)


walk("GENE:SCN7A", {"GENE:SCN7A"}, [], 5)
by_len = defaultdict(list)
for p in found:
    by_len[len(p)].append(p)
for length in sorted(by_len):
    ps = by_len[length]
    raw = [np.prod([e.sign * e.weight for e in p]) for p in ps]
    norm = [np.prod([e.normalised for e in p]) for p in ps]
    print(f"\npaths of {length} edges GENE:SCN7A -> VM_c: {len(ps)}; sum of normalised products {sum(norm):+.3e}; "
          f"positive {sum(1 for v in norm if v > 0)}, negative {sum(1 for v in norm if v < 0)}")
    if length <= 4:
        for p, r, n in sorted(zip(ps, raw, norm), key=lambda t: -abs(t[2]))[:25]:
            print(f"   raw {r:+9.4f}  norm {n:+.3e}  " + " | ".join(f"{e.source_id} -[{e.relation_type} {e.sign:+.0f} w{e.weight:.3f}]-> {e.target_id}" for e in p))


def fixed_point(table, seed, gain):
    ids = list(nodes.node_id)
    index = {n: i for i, n in enumerate(ids)}
    M = sp.csr_matrix((table.normalised.to_numpy(), (table.target_id.map(index).to_numpy(), table.source_id.map(index).to_numpy())),
                      shape=(len(ids), len(ids)))
    u = np.zeros(len(ids)); u[index[seed]] = 1.0
    h = spla.spsolve((sp.identity(len(ids), format="csc") - gain * M.tocsc()), u)
    return h[index[VM]], h[index[NA_C]], h[index[NA_E]]


def with_nax_edge(weight):
    extra = pd.DataFrame([{"source_id": "MAR_NAX_SODIUM", "target_id": VM, "relation_type": "driving_force", "sign": 1.0, "weight": weight}])
    return adjacency(pd.concat([edges, extra.reindex(columns=edges.columns)], ignore_index=True))


sys.path.insert(0, ".")
from mechanistic_pathway_learning.graph.membrane_potential import conductance_edge_for_a_pore  # noqa: E402
variants = {"as built (option (c), no edge)": A,
            "plus a NALCN-class edge (+19.1936 mV, the 4 Dec row)": with_nax_edge(conductance_edge_for_a_pore(None, "NALCN")[1]),
            "plus a sodium-only edge (+24.5597 mV, option (b))": with_nax_edge(conductance_edge_for_a_pore("Na+", None)[1])}
print("\nUniform-gain fixed point h = g S h + u, total_in_degree, +1 at GENE:SCN7A:")
for label, table in variants.items():
    for gain in (0.1, 0.5, 0.9):
        vm, na_c, na_e = fixed_point(table, "GENE:SCN7A", gain)
        print(f"  {label:55s} g={gain}: h(VM_c)={vm:+.3e}  h(Na+ c)={na_c:+.3e}  h(Na+ e)={na_e:+.3e}")
