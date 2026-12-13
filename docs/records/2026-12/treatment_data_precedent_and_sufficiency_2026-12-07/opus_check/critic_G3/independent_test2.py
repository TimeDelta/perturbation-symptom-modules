"""Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable;
whether a Fable recheck follows is the owner's to say.

Independent recount (critic): test 2 contrasts under `missing` and `below_every_listed`, written without reading the
counts check's script beyond its usage line. For each reading: contrasts; which share construct sets (tie); keys drawn
in both directions (conflict); presentation pairs; graph rank of the informative pairs; and how many informative
contrasts have no silence-filled cell. Usage: PYTHONPATH=<harness dir> python independent_test2.py <csv>"""
import sys, itertools, collections
from pathlib import Path
import numpy as np
from mechanistic_pathway_learning.evaluation import guideline_distinctions as gd

rows = gd.load_guideline_rows(Path(sys.argv[1])).rows
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
sym = {r["presentation_id"]: frozenset(r["symptoms"]) for r in rows}
raw = gd.coded_preferences(rows, P, T, G, "ordinal", "missing")
for unlisted in ("missing", "below_every_listed"):
    V = gd.coded_preferences(rows, P, T, G, "ordinal", unlisted)
    c = gd.guideline_contrasts(V, "interaction")
    recs = []
    for g, p1, p2, ta, tb, s in zip(c.guideline, c.p1, c.p2, c.ta, c.tb, c.direction):
        recs.append((int(g), int(p1), int(p2), int(ta), int(tb), float(s)))
    dirs = collections.defaultdict(set)
    for g, p1, p2, ta, tb, s in recs:
        dirs[(p1, p2, ta, tb)].add(s)
    tie = [r for r in recs if sym[P[r[1]]] == sym[P[r[2]]]]
    conflict = [r for r in recs if len(dirs[(r[1], r[2], r[3], r[4])]) > 1]
    informative = [r for r in recs if r not in tie and r not in conflict]
    pairs = sorted({(P[r[1]], P[r[2]]) for r in informative})
    # graph rank: presentations minus connected components over informative pairs
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            x = parent[x]
        return x
    for a, b in pairs:
        parent[find(a)] = find(b)
    nodes = {x for pr in pairs for x in pr}
    rank = len(nodes) - len({find(x) for x in nodes})
    unfilled = [r for r in informative if all(np.isfinite(raw[r[0], p, t]) for p in (r[1], r[2]) for t in (r[3], r[4]))]
    print(f"{unlisted}: contrasts {len(recs)}, ties {len(tie)}, conflicting contrasts {len(conflict)} "
          f"(keys {len({(r[1],r[2],r[3],r[4]) for r in conflict})}), informative {len(informative)}, "
          f"pairs {len(pairs)}, graph rank {rank}, informative with no silence-filled cell {len(unfilled)}")
    for pr in pairs:
        n = sum(1 for r in informative if (P[r[1]], P[r[2]]) == pr)
        gs = sorted({G[r[0]] for r in informative if (P[r[1]], P[r[2]]) == pr})
        print("   ", pr, n, gs)
    if unlisted == "missing":
        for r in recs:
            print("    contrast:", G[r[0]], P[r[1]], P[r[2]], T[r[3]], T[r[4]], r[5])

# Linear rank of the informative interaction contrasts as vectors over R[p, t] (critic addition): how many linearly
# independent quantities of the model's relief table the contrasts read, as against the graph rank of presentations.
for unlisted in ("missing", "below_every_listed"):
    V = gd.coded_preferences(rows, P, T, G, "ordinal", unlisted)
    c = gd.guideline_contrasts(V, "interaction")
    vecs = []
    dirs = collections.defaultdict(set)
    for g, p1, p2, ta, tb, s in zip(c.guideline, c.p1, c.p2, c.ta, c.tb, c.direction):
        dirs[(int(p1), int(p2), int(ta), int(tb))].add(float(s))
    for g, p1, p2, ta, tb, s in zip(c.guideline, c.p1, c.p2, c.ta, c.tb, c.direction):
        p1, p2, ta, tb = int(p1), int(p2), int(ta), int(tb)
        if sym[P[p1]] == sym[P[p2]] or len(dirs[(p1, p2, ta, tb)]) > 1 or G[int(g)] == "nice_ng97":
            continue
        v = np.zeros((len(P), len(T)))
        v[p1, ta] += 1; v[p1, tb] -= 1; v[p2, ta] -= 1; v[p2, tb] += 1
        vecs.append(v.ravel())
    if vecs:
        print(f"{unlisted}: informative contrasts (T, C, ng97 set aside) {len(vecs)}; linear rank over R[p,t] "
              f"{np.linalg.matrix_rank(np.vstack(vecs))}")
