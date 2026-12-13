"""Scratch (8 December 2026): the fixed point h = g * S h + u at VM_c on the item-37a fixture, for a +1 input at
GENE:SCN7A, with one uniform gain g for every relation (the encoder learns per-relation gains below the contraction
0.9; a uniform gain is a stand-in, not the trained model). S is total_in_degree (sign * weight / sum of weights entering
the destination), and a forward-cone variant counts only the entering edges whose source the seed reaches. Reuses
trace_paths.with_derived. Run from the worktree root with PYTHONPATH=. and this directory on sys.path.
"""
from __future__ import annotations

import numpy as np

from tests.test_item37a_structure import sodium_leak_import, sodium_leak_splits_with, NAX_ROW_OF_4_DECEMBER, NAX_ROW_OF_OPTION_B
from trace_paths import with_derived


def reach(adjacency, seed):
    out = {}
    for s, t in zip(adjacency.source_id, adjacency.target_id):
        out.setdefault(s, set()).add(t)
    seen, frontier = {seed}, [seed]
    while frontier:
        node = frontier.pop()
        for nxt in out.get(node, ()):
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return seen


def field_at_vm(splits, seed, gain, cone):
    nodes, edges, _, _ = sodium_leak_import() if splits is None else sodium_leak_import(splits=splits)
    adjacency = with_derived(nodes, edges)
    if cone:
        reached = reach(adjacency, seed)
        adjacency = adjacency[adjacency.source_id.isin(reached)].copy()
        total = adjacency.groupby("target_id").weight.sum()
        adjacency["normalised"] = adjacency.sign * adjacency.weight / adjacency.target_id.map(total)
    ids = list(nodes.node_id)
    index = {node: i for i, node in enumerate(ids)}
    S = np.zeros((len(ids), len(ids)))
    for row in adjacency.itertuples(index=False):
        S[index[row.target_id], index[row.source_id]] += row.normalised
    u = np.zeros(len(ids))
    u[index[seed]] = 1.0
    h = np.linalg.solve(np.eye(len(ids)) - gain * S, u)
    return h[index["VM_c"]], h[index["NEURON_MAM02519c"]], h[index["NEURON_MAM02519e"]]


if __name__ == "__main__":
    for label, splits in (("head 4c764622, option (c)", None),
                          ("b78a239d row, NALCN class", sodium_leak_splits_with(NAX_ROW_OF_4_DECEMBER)),
                          ("option (b), sodium-only unit", sodium_leak_splits_with(NAX_ROW_OF_OPTION_B))):
        for cone in (False, True):
            for gain in (0.1, 0.5, 0.9):
                vm, na_c, na_e = field_at_vm(splits, "GENE:SCN7A", gain, cone)
                print(f"{label:32s} {'forward cone' if cone else 'total_in_degree':16s} g={gain:.1f}: "
                      f"h(VM_c)={vm:+.6f}  h(Na+ c pool)={na_c:+.6f}  h(Na+ e pool)={na_e:+.6f}")
