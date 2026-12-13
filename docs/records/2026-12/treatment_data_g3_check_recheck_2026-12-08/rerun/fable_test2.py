"""S4 (Fable 5.2, 8 Dec 2026): own recount of test 2's contrasts, written from the harness's API only.
Usage: PYTHONPATH=. python fable_test2.py <csv>"""
import sys, collections, itertools
from pathlib import Path
import numpy as np
from mechanistic_pathway_learning.evaluation import guideline_distinctions as gd
rows = gd.load_guideline_rows(Path(sys.argv[1])).rows
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
sym = {r["presentation_id"]: frozenset(r["symptoms"]) for r in rows}
comp = {r["treatment_id"]: frozenset(r["compounds"]) for r in rows}
print("rows", len(rows), "G", len(G), "P", len(P), "T", len(T), "distinct construct sets", len(set(sym.values())))
same = [(a, b) for a, b in itertools.combinations(P, 2) if sym[a] == sym[b]]
print("presentation pairs with the same construct set:", same)
print("bipolar_depression", sorted(sym["bipolar_depression"]), "| unipolar", sorted(sym["unipolar_depression"]), "| mania", sorted(sym["mania"]))
Vm = gd.coded_preferences(rows, P, T, G, "ordinal", "missing")
print("V shape", Vm.shape, "dtype", Vm.dtype)
for coding in gd.CODINGS:
  for unl in gd.UNLISTED:
    V = gd.coded_preferences(rows, P, T, G, coding, unl)
    c = gd.guideline_contrasts(V, "interaction")
    recs = list(zip(map(int, c.guideline), map(int, c.p1), map(int, c.p2), map(int, c.ta), map(int, c.tb), map(float, c.direction)))
    dirs = collections.defaultdict(set)
    for g, p1, p2, ta, tb, s in recs: dirs[(p1, p2, ta, tb)].add(s)
    def kind(r):
        g, p1, p2, ta, tb, s = r
        if sym[P[p1]] == sym[P[p2]]: return "T"
        if len(dirs[(p1, p2, ta, tb)]) > 1: return "C"
        if G[g] == "nice_ng97": return "A"
        return "I"
    kinds = collections.Counter(kind(r) for r in recs)
    inf = [r for r in recs if kind(r) == "I"]
    # silence-filled cells per contrast: cells NaN under missing
    def filled(r):
        g, p1, p2, ta, tb, s = r
        return sum(np.isnan(Vm_c[g, p, t]) for p in (p1, p2) for t in (ta, tb))
    Vm_c = gd.coded_preferences(rows, P, T, G, coding, "missing")
    fill_all = collections.Counter(int(filled(r)) for r in recs)
    fill_inf = collections.Counter(int(filled(r)) for r in inf)
    pairs = collections.Counter((P[r[1]], P[r[2]]) for r in inf)
    # linear rank over R[p,t]
    M = np.zeros((len(inf), len(P) * len(T)))
    for i, (g, p1, p2, ta, tb, s) in enumerate(inf):
        M[i, p1 * len(T) + ta] += 1; M[i, p1 * len(T) + tb] -= 1; M[i, p2 * len(T) + ta] -= 1; M[i, p2 * len(T) + tb] += 1
    lr = np.linalg.matrix_rank(M) if len(inf) else 0
    # graph rank
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: x = par[x]
        return x
    for a, b in pairs: par[find(a)] = find(b)
    nodes = {x for pr in pairs for x in pr}; grank = len(nodes) - len({find(x) for x in nodes})
    # effective n
    def neff(w, cl, rho):
        w = np.asarray(w, float); w = w / w.sum(); v = (1 - rho) * (w ** 2).sum()
        for k in set(cl): v += rho * w[[i for i, x in enumerate(cl) if x == k]].sum() ** 2
        return 1 / v
    cl = [(r[1], r[2]) for r in inf]
    gcount = collections.Counter(r[0] for r in inf)
    wg = [1 / len(gcount) / gcount[r[0]] for r in inf]
    wc = [1.0] * len(inf)
    eg = [round(neff(wg, cl, rho), 1) for rho in (1, .5, .3)] if inf else None
    ec = [round(neff(wc, cl, rho), 1) for rho in (1, .5, .3)] if inf else None
    print(f"\n{coding}/{unl}: contrasts {len(recs)}; kinds {dict(kinds)}; conflicting keys {sum(len(v)>1 for v in dirs.values())}; informative guidelines {len(gcount)}; pairs {len(pairs)}; graph rank {grank}; linear rank {lr}")
    print("   silence-filled cells, all:", dict(sorted(fill_all.items())), "informative:", dict(sorted(fill_inf.items())))
    print("   eff n per_guideline rho 1/.5/.3:", eg, " per_contrast:", ec)
    for k, v in sorted(pairs.items()): print("     ", k, v)
    if unl == "missing":
        for r in recs: print("     contrast:", G[r[0]], P[r[1]], P[r[2]], T[r[3]], T[r[4]], r[5], kind(r))
    if coding == "ordinal" and unl == "below_every_listed":
        cc = [r for r in recs if kind(r) == "C"]
        print("   conflicting contrasts:", len(cc), "all bip/mania:", all({P[r[1]], P[r[2]]} == {"bipolar_depression", "mania"} for r in cc),
              "all involve lithium:", all(any("lithium" in T[t].lower() or any("lithium" in x.lower() or x=="CID100011125" for x in comp[T[t]]) for t in (r[3], r[4])) for r in cc))
        for r in cc: print("       ", G[r[0]], T[r[3]], T[r[4]], r[5])
        shared = [r for r in recs if comp[T[r[3]]] & comp[T[r[4]]]]
        print("   contrasts whose two treatments share a compound:", len(shared), [(G[r[0]], T[r[3]], T[r[4]]) for r in shared])
        sizes = sorted(collections.Counter((r[1], r[2]) for r in recs).values(), reverse=True)
        print("   all-102 cluster sizes", sizes, "Kish", round(sum(x*x for x in sizes)/sum(sizes), 1))
        # unequal-cluster on all 102
        cl2 = [(r[1], r[2]) for r in recs]; g2 = collections.Counter(r[0] for r in recs)
        print("   all 102 eff n per_contrast", [round(neff([1]*len(recs), cl2, rho),1) for rho in (1,.5,.3)], "per_guideline", [round(neff([1/len(g2)/g2[r[0]] for r in recs], cl2, rho),1) for rho in (1,.5,.3)])
        # middle reading: at most one filled cell
        mid = [r for r in recs if filled(r) <= 1]
        print("   <=1 filled:", len(mid), collections.Counter(kind(r) for r in mid), collections.Counter((P[r[1]],P[r[2]]) for r in mid if kind(r)=="I"))
print("READINGS", gd.READINGS, "UNITS", gd.UNITS, "CODINGS", gd.CODINGS, "UNLISTED", gd.UNLISTED)
