import sys, collections
from pathlib import Path
import numpy as np
from mechanistic_pathway_learning.evaluation import guideline_distinctions as gd
loaded = gd.load_guideline_rows(Path(sys.argv[1]))
print("kept", len(loaded.rows) if hasattr(loaded,'rows') else loaded, "rejected", len(loaded.rejected), "synthetic", loaded.synthetic)
for r in loaded.rejected[:10]: print("  REJ", r)
rows = loaded.rows
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
print(len(rows), len(G), len(P), len(T))
sym = {r["presentation_id"]: frozenset(r["symptoms"]) for r in rows}
print("distinct construct sets", len(set(sym.values())))
for unit in gd.UNITS:
  for coding in gd.CODINGS:
    for unl in gd.UNLISTED:
      V = gd.coded_preferences(rows, P, T, G, coding, unl)
      c = gd.guideline_contrasts(V, unit)
      n = len(c.guideline)
      byg = collections.Counter(G[g] for g in c.guideline)
      pp = collections.Counter((P[a], P[b]) for a, b in zip(c.p1, c.p2))
      same = sum(sym[P[a]] == sym[P[b]] for a, b in zip(c.p1, c.p2)) if unit == "interaction" else None
      pres = len({P[a] for a in c.p1})
      print(f"\n{unit}/{coding}/{unl}: {n} contrasts; {len(byg)} guidelines; {len(pp)} pres pairs ({pres} p1 presentations); same-construct {same}; conflicting {c.conflicting}")
      print("  ", dict(byg))
      if unit == "interaction":
        gp = collections.Counter((G[g], P[a], P[b]) for g, a, b in zip(c.guideline, c.p1, c.p2))
        for k, v in sorted(gp.items()): print("    ", k, v, "SAME" if sym[k[1]] == sym[k[2]] else "")
print(gd.READINGS)
