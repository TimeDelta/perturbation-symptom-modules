import sys, collections
from pathlib import Path
import numpy as np
from mechanistic_pathway_learning.evaluation import guideline_distinctions as gd
rows = gd.load_guideline_rows(Path(sys.argv[1])).rows
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
Vm = gd.coded_preferences(rows, P, T, G, "ordinal", "missing")
V = gd.coded_preferences(rows, P, T, G, "ordinal", "below_every_listed"); c = gd.guideline_contrasts(V, "interaction")
d = collections.defaultdict(collections.Counter)
for g,p1,p2,ta,tb in zip(c.guideline,c.p1,c.p2,c.ta,c.tb):
    f = int(sum(np.isnan(Vm[g,p,t]) for p in (p1,p2) for t in (ta,tb)))
    d[(G[g],P[p1],P[p2])][f]+=1
for k,v in sorted(d.items()): print(k, dict(sorted(v.items())))
