"""Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable;
whether a Fable recheck follows is the owner's to say.

Test 2: the effective number of independent known answers in the 5 December guideline CSV, under each reading of a
guideline's silence, using the harness's own functions at 8834e2c1 (coded_preferences, guideline_contrasts). No model.
Uninformative contrasts are flagged: (T) the two presentations have the same construct set, so every model ties;
(C) the same (p1, p2, ta, tb) is drawn in opposite directions by two guidelines, so any model agrees with exactly one;
(A) the cholinesterase-inhibitor artefact of nice_ng97 (a class against its own member, both cells filled by silence).
Clusters are presentation pairs. Effective n of the score's mean = 1 / sum_i sum_j a_i a_j corr_ij with corr = rho
inside a cluster and 0 across, a_i the harness's aggregate weight of contrast i (per_guideline: 1/G per guideline,
split evenly over its contrasts; per_contrast: 1/N). Also the rank of the presentation graph (independent presentation
differences: sum over connected components of presentations - 1), since for one treatment pair the interaction over
(a, c) is the sum of those over (a, b) and (b, c).
Usage: PYTHONPATH=<harness dir> python test2_effective_k.py <guideline csv>"""
import sys, collections, itertools
from pathlib import Path
import numpy as np
from mechanistic_pathway_learning.evaluation import guideline_distinctions as gd

rows = gd.load_guideline_rows(Path(sys.argv[1])).rows
P = sorted({r["presentation_id"] for r in rows}); T = sorted({r["treatment_id"] for r in rows}); G = sorted({r["guideline_id"] for r in rows})
sym = {r["presentation_id"]: frozenset(r["symptoms"]) for r in rows}
comp = {r["treatment_id"]: set(r["compounds"]) for r in rows}
print("construct sets of the presentations in the informative pairs:")
for p in ["bipolar_depression", "mania", "unipolar_depression", "psychotic_depression", "ptsd", "ptsd_nightmares",
          "parkinsons_disease_motor", "psychosis_in_parkinsons_disease", "daytime_sleepiness_in_parkinsons_disease",
          "mood_disorder_with_suicide_risk", "schizophrenia_with_suicide_risk", "narcolepsy", "idiopathic_hypersomnia",
          "alzheimers_cognition", "lewy_body_dementia_cognition"]:
    print("  ", p, sorted(sym.get(p, [])))

def neff(weights, clusters, rho):
    w = np.asarray(weights); w = w / w.sum()
    v = (1 - rho) * np.sum(w ** 2)
    for c in set(clusters):
        v += rho * np.sum(w[[i for i, k in enumerate(clusters) if k == c]]) ** 2
    return 1.0 / v

def rank_of(pairs):
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x: x = parent[x]
        return x
    for a, b in pairs: parent[find(a)] = find(b)
    nodes = {x for ab in pairs for x in ab}
    comps = collections.Counter(find(x) for x in nodes)
    return sum(n - 1 for n in comps.values())

Vmiss = gd.coded_preferences(rows, P, T, G, "ordinal", "missing")
for coding in ("ordinal", "first_tier", "for_against"):
    for unl in ("missing", "below_every_listed"):
        V = gd.coded_preferences(rows, P, T, G, coding, unl)
        c = gd.guideline_contrasts(V, "interaction")
        n = len(c.guideline)
        if n == 0:
            print(f"\n== {coding}/{unl}: 0 contrasts"); continue
        dirs = collections.defaultdict(set)
        for i in range(n): dirs[(c.p1[i], c.p2[i], c.ta[i], c.tb[i])].add(c.direction[i])
        recs = []
        for i in range(n):
            g, a, b, ta, tb = G[c.guideline[i]], P[c.p1[i]], P[c.p2[i]], T[c.ta[i]], T[c.tb[i]]
            silent = int(sum(np.isnan(Vmiss[c.guideline[i], p, t]) for p in (c.p1[i], c.p2[i]) for t in (c.ta[i], c.tb[i])))
            flag = ("T" if sym[a] == sym[b] else "") + ("C" if len(dirs[(c.p1[i], c.p2[i], c.ta[i], c.tb[i])]) > 1 else "") \
                   + ("A" if g == "nice_ng97" and (comp[ta] & comp[tb]) else "")
            recs.append(dict(g=g, pair=tuple(sorted((a, b))), ta=ta, tb=tb, silent=silent, flag=flag))
        for maxsilent in ([4] if unl == "missing" else [0, 1, 2, 4]):
            sub = [r for r in recs if r["silent"] <= maxsilent]
            inf = [r for r in sub if not r["flag"]]
            label = f"{coding}/{unl}" + ("" if maxsilent == 4 else f", only contrasts with at most {maxsilent} silence-filled cells")
            print(f"\n== {label}: {len(sub)} contrasts; flagged T {sum('T' in r['flag'] for r in sub)}, C {sum('C' in r['flag'] for r in sub)}, A {sum('A' in r['flag'] for r in sub)}; informative {len(inf)}")
            if not inf:
                print("   no informative contrast"); continue
            byg = collections.Counter(r["g"] for r in inf); byp = collections.Counter(r["pair"] for r in inf)
            print("   informative by guideline:", dict(byg))
            print("   informative by presentation pair:", {f"{a}|{b}": k for (a, b), k in byp.items()})
            if any('C' in r['flag'] for r in sub):
                print("   conflicting:", [(r['g'], r['pair'], r['ta'], r['tb']) for r in sub if 'C' in r['flag']])
            pairs = list(byp)
            wpg = [1.0 / byg[r["g"]] for r in inf]  # per_guideline: each guideline equal, split over its contrasts
            wpc = [1.0] * len(inf)
            cl = [r["pair"] for r in inf]
            print(f"   presentation pairs (clusters) {len(pairs)}; independent presentation differences (graph rank) {rank_of(pairs)}; guidelines {len(byg)}")
            for agg, w in (("per_guideline", wpg), ("per_contrast", wpc)):
                print(f"   effective n, {agg}: " + ", ".join(f"rho {r}: {neff(w, cl, r):.1f}" for r in (1.0, 0.5, 0.3, 0.0)))
            # G3's formula, for comparison: N / (1 + (mean cluster size - 1) rho)
            m = len(inf) / len(pairs)
            print("   G3's equal-cluster formula on these: " + ", ".join(f"rho {r}: {len(inf)/(1+(m-1)*r):.1f}" for r in (1.0, 0.5, 0.3)))

# G3's own figures: all 102 contrasts, 9 clusters, its formula against the unequal-cluster one
V = gd.coded_preferences(rows, P, T, G, "ordinal", "below_every_listed"); c = gd.guideline_contrasts(V, "interaction")
cl = [tuple(sorted((P[a], P[b]))) for a, b in zip(c.p1, c.p2)]
sizes = sorted(collections.Counter(cl).values(), reverse=True)
print("\nAll 102 (no flags removed): cluster sizes", sizes, "; Kish mean size sum m^2/N =", round(sum(s*s for s in sizes)/102, 1))
print("   per_contrast effective n: " + ", ".join(f"rho {r}: {neff([1]*102, cl, r):.1f}" for r in (1.0, 0.5, 0.3)))
byg = collections.Counter(c.guideline)
print("   per_guideline effective n: " + ", ".join(f"rho {r}: {neff([1/byg[g] for g in c.guideline], cl, r):.1f}" for r in (1.0, 0.5, 0.3)))
print("   G3's figures 9 / 17 / 25 from 102/(1+(11.33-1)rho):", [round(102/(1+(102/9-1)*r), 1) for r in (1, .5, .3)])
