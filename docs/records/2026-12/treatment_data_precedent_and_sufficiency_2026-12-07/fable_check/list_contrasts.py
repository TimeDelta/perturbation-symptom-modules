import sys, collections
from pathlib import Path
from mechanistic_pathway_learning.evaluation import guideline_distinctions as gd
rows = gd.load_guideline_rows(Path(sys.argv[1])).rows
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
comp = {r["treatment_id"]: set(r["compounds"]) for r in rows}
V = gd.coded_preferences(rows, P, T, G, "ordinal", "below_every_listed"); c = gd.guideline_contrasts(V, "interaction")
import numpy as np
Vm = gd.coded_preferences(rows, P, T, G, "ordinal", "missing")
overlap = 0; silent = collections.Counter()
for g,a,b,ta,tb,d in zip(c.guideline,c.p1,c.p2,c.ta,c.tb,c.direction):
    ov = bool(comp[T[ta]] & comp[T[tb]]); overlap += ov
    nfilled = sum(np.isnan(Vm[g,p,t]) for p in (a,b) for t in (ta,tb))
    silent[int(nfilled)] += 1
    if G[g] not in ("canmat_isbd_2018","nice_cg185","vadod_bd_2023","nice_ng71") or ov:
        print(G[g], P[a], P[b], T[ta], T[tb], int(d), "OVERLAP" if ov else "", "silent cells:", int(nfilled))
print("contrasts whose two treatments share a compound:", overlap, "of", len(c.guideline))
print("silent (filled) cells per contrast:", dict(silent))
for t in T: print(t, sorted(comp[t]))
