"""Count the contrasts the 5 Dec guideline CSV yields under the harness's rules (re-implemented from
guideline_distinctions.py at 8834e2c1: coded_preferences and guideline_contrasts). No model, no readout."""
import csv, itertools, sys, collections
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1])))
for r in rows:
    r["tier_number"] = int(r["tier"]) if r["direction"] == "for" else None
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
sym = {r["presentation_id"]: frozenset(r["symptom_ids"].split(";")) for r in rows}
print(len(rows), "rows;", len(G), "guidelines;", len(P), "presentations;", len(T), "treatments")
print("distinct construct sets:", len(set(sym.values())))
def coded(coding, unlisted):
    top = max(r["tier_number"] for r in rows if r["tier_number"])
    if coding == "ordinal": f, vu, va = (lambda t: -float(t)), -(top+1.0), -(top+2.0)
    elif coding == "first_tier": f, vu, va = (lambda t: 1.0 if t == 1 else 0.0), 0.0, 0.0
    else: f, vu, va = (lambda t: 1.0), 0.5, 0.0
    V = np.full((len(G), len(P), len(T)), np.nan)
    for r in rows:
        V[G.index(r["guideline_id"]), P.index(r["presentation_id"]), T.index(r["treatment_id"])] = va if r["direction"] == "against" else f(r["tier_number"])
    if unlisted == "below_every_listed":
        for g in range(len(G)):
            cov = ~np.all(np.isnan(V[g]), axis=1); named = ~np.all(np.isnan(V[g]), axis=0)
            b = V[g][np.ix_(cov, named)]; b[np.isnan(b)] = vu; V[g][np.ix_(cov, named)] = b
    return V
def contrasts(V, unit):
    rec = []
    for g in range(len(G)):
        for ta, tb in itertools.combinations(range(len(T)), 2):
            order = np.sign(V[g, :, ta] - V[g, :, tb])
            if unit == "within_presentation":
                for p in np.flatnonzero(np.isfinite(order) & (order != 0)): rec.append((g, p, p, ta, tb))
                continue
            for p1, p2 in itertools.combinations(np.flatnonzero(np.isfinite(order)), 2):
                if order[p1] - order[p2] != 0: rec.append((g, p1, p2, ta, tb))
    return rec
for unit in ("interaction", "within_presentation"):
    for coding in ("ordinal", "first_tier", "for_against"):
        for unlisted in ("missing", "below_every_listed"):
            rec = contrasts(coded(coding, unlisted), unit)
            byg = collections.Counter(G[r[0]] for r in rec)
            pairs = {(G[r[0]], P[r[1]], P[r[2]]) for r in rec}
            ppairs = {(P[r[1]], P[r[2]]) for r in rec}
            same = sum(sym[P[r[1]]] == sym[P[r[2]]] for r in rec) if unit == "interaction" else 0
            print(f"\n{unit} / {coding} / {unlisted}: {len(rec)} contrasts, {len(byg)} guidelines, "
                  f"{len(ppairs)} distinct presentation pairs, {len({(r[3], r[4]) for r in rec})} treatment pairs"
                  + (f", {same} contrasts between identical construct sets" if unit == "interaction" else ""))
            print("   per guideline:", dict(byg))
            if unit == "interaction": print("   presentation pairs:", sorted(ppairs))
