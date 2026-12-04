"""Step 5. (a) How much of H's and of R's reads is RNA of the surrounding tissue, estimated from genes that the
neighbouring cell type carries and Purkinje cells, judged by the less contaminated of the two sets, do not.
(b) What each way of combining does: the linear ones (H, M, E, B) and the non-linear ones that use the fact that H and
R are disjoint sets of nuclei: G (geometric mean of the two profiles) and MIN (the lower of the two, "what both sets
support"). (c) The bias of G and MIN under counting noise alone, from binomial splits of cluster 314's own reads at
the two depths. (d) The class table and the weights under each."""
from shared import *
rng = np.random.default_rng(20261204)
w, name, reads, ncpm, meta, tab, allsum, ncell = load_all()
ref = hpa_reference(reads)
H, R, A = purkinje_counts(reads, tab, ncell)
NH, NR, NA = int(H.sum()), int(R.sum()), int(A.sum())
nH, fH = hpa_method(H, ref); nR, fR = hpa_method(R, ref); nB, fB = hpa_method(A, ref)
pH, pR = H / NH, R / NR
s2g = {v: k for k, v in name.items()}

# (a) ambient sources: pooled reads of HPA's own clusters of the neighbouring tissue
def pooled(mask):
    c = reads.loc[:, mask[mask].index].sum(axis=1)
    return c / c.sum()
region, ctype = meta["Brain region"], meta["Cell type"]
print("region datasets:", sorted(region.unique()))
is_cb = region.str.startswith("cerebellum"); is_bs = region.str.startswith("pons") | region.str.startswith("medulla")
sources = {
    "cerebellum, all clusters pooled": pooled(is_cb & (meta.index != KH)),
    "cerebellar granule cells": pooled(is_cb & (ctype == "cerebellar granular cells")),
    "cerebellum, bergmann glia and astrocytes": pooled(is_cb & ctype.isin(["bergmann glia", "astrocytes"])),
    "pons and medulla, all clusters pooled": pooled(is_bs),
    "pons and medulla, oligodendrocytes": pooled(is_bs & (ctype == "oligodendrocytes")),
    "pons and medulla, choroid plexus": pooled(is_bs & (ctype == "choroid plexus epithelial cells")),
    "pons and medulla, astrocytes": pooled(is_bs & (ctype == "astrocytes")),
}
print("\n(a) share of each set's reads that is a neighbour's RNA: sum of the set's rate over marker genes / sum of the source's rate over them")
print("    marker genes of a source: the 100 highest in the source among genes where the lower of rate(H), rate(R) is at most 1% of the source's rate")
est = {}
for lab, s in sources.items():
    low = np.minimum(pH, pR)
    cand = s[(low <= 0.01 * s) & (s > 0)].sort_values(ascending=False).head(100).index
    cH = float(pH[cand].sum() / s[cand].sum()); cR = float(pR[cand].sum() / s[cand].sum())
    # per-gene ratio spread
    rH = (pH[cand] / s[cand]); rR = (pR[cand] / s[cand])
    est[lab] = (cH, cR)
    print(f"  {lab:42s}: H {cH:.4f} (median per gene {rH.median():.4f}; {int(H[cand].sum())} reads), R {cR:.4f} (median {rR.median():.4f}; {int(R[cand].sum())} reads); first markers {', '.join(name[cand[:8]])}")
# mitochondrial share
mt = name[name.str.startswith("MT-")].index
print(f"  mitochondrial protein-coding genes ({len(mt)}): share of reads H {float(pH[mt].sum()):.4f}, R {float(pR[mt].sum()):.4f}")
# ambient contribution per gene, in rate units, using the cell-type sources that are distinct
cH_gr = est["cerebellar granule cells"][0] - est["cerebellar granule cells"][1]
cR_ol = est["pons and medulla, oligodendrocytes"][1] - est["pons and medulla, oligodendrocytes"][0]
cR_cp = est["pons and medulla, choroid plexus"][1] - est["pons and medulla, choroid plexus"][0]
print(f"  excess used below: granule RNA in H over R {cH_gr:.4f}; oligodendrocyte RNA in R over H {cR_ol:.4f}; choroid plexus RNA in R over H {cR_cp:.4f}")
ambH = (cH_gr * sources["cerebellar granule cells"]).clip(lower=0) * 1e6 * fH
ambR = (max(cR_ol, 0) * sources["pons and medulla, oligodendrocytes"] + max(cR_cp, 0) * sources["pons and medulla, choroid plexus"]) * 1e6 * fR

# (b) the estimators
aB, bB = (NH * fB / fH) / NA, (NR * fB / fR) / NA
E = 0.5 * nH + 0.5 * nR
Mm = 0.5 * nH + 0.5 * nB
G = np.sqrt(nH * nR)
MIN = np.minimum(nH, nR)
ests = {"H": nH, "M": Mm, "E": E, "B": nB, "G": G, "MIN": MIN, "R": nR}
amb = {"H": ambH, "M": (0.5 + 0.5 * aB) * ambH + 0.5 * bB * ambR, "E": 0.5 * ambH + 0.5 * ambR, "B": aB * ambH + bB * ambR, "R": ambR}
support = {"H": H, "R": R}
for k in ["M", "E", "B", "G", "MIN"]:
    support[k] = H + R

# (c) bias of E, G, MIN under counting noise alone: split cluster 314's reads at random into two sets of H's and R's sizes
well = nB >= 20
sim = {k: [] for k in ["E", "G", "MIN"]}; simzero = {k: [] for k in ["E", "G", "MIN"]}
for _ in range(50):
    h = pd.Series(rng.binomial(A.to_numpy(), NH / NA), index=A.index); r = A - h
    a, _ = hpa_method(h, ref); b, _ = hpa_method(r, ref)
    for k, v in [("E", 0.5 * a + 0.5 * b), ("G", np.sqrt(a * b)), ("MIN", np.minimum(a, b))]:
        sim[k].append(float(np.median(v[well] / nB[well]))); simzero[k].append(int((v == 0).sum()))
print("\n(c) against B, median ratio over the genes at 20 nCPM or more in B; first under counting noise alone (50 random splits of cluster 314's reads at H's and R's depths), then observed")
for k in ["E", "G", "MIN"]:
    print(f"  {k}: noise alone {np.mean(sim[k]):.3f} (zeros {int(np.mean(simzero[k]))}); observed {float(np.median(ests[k][well] / nB[well])):.3f} (zeros {int((ests[k] == 0).sum())})")
for lo, hi in [(20, 50), (50, 200), (200, 1e9)]:
    s = (nB >= lo) & (nB < hi)
    print(f"  genes at {lo:g} to {hi:g} nCPM in B ({int(s.sum())}): observed median MIN/B {float(np.median(MIN[s] / nB[s])):.3f}, G/B {float(np.median(G[s] / nB[s])):.3f}, H/B {float(np.median(nH[s] / nB[s])):.3f}, R/B {float(np.median(nR[s] / nB[s])):.3f}")

# (d) class table and weights
cls = class_table(w)
rest = cls.drop(columns=["purkinje_neuron"]); w0 = weights(rest)
mk = ["PCP2", "CALB1", "CA8", "GRM1", "ITPR1", "ALDOC", "RELN", "CADPS2", "RBFOX3", "FAT2", "TTR", "MBP", "PLP1", "MOBP", "MT-CO2", "MT-ND3", "GAPDH", "HSP90AB1"]
rowsout = []; wt = {}
for k, x in ests.items():
    c = rest.copy(); c["purkinje_neuron"] = x; ww = weights(c); wt[k] = ww
    fall = (w0 - ww[rest.columns]).max(axis=1); hit = fall > 0.2
    top = (x >= rest.max(axis=1)) & (x > 0)
    row = dict(option=k, zeros=int((x == 0).sum()), at_1_or_more=int((x >= 1).sum()), others_fall_02=int(hit.sum()),
               of_them_3_reads_or_fewer=int((hit & (support[k] <= 3)).sum()), purkinje_top=int(top.sum()), top_on_3_reads_or_fewer=int((top & (support[k] <= 3)).sum()),
               weight_half_or_more=int((ww["purkinje_neuron"] >= 0.5).sum()))
    if k in amb:
        dom = (amb[k] >= 0.5 * x) & (x >= 1)
        row["ambient_half_or_more_of_value"] = int(dom.sum()); row["of_them_weight_02_or_more"] = int((dom & (ww["purkinje_neuron"] >= 0.2)).sum())
        row["of_them_lower_another_by_02"] = int((dom & hit).sum())
    rowsout.append(row)
d = pd.DataFrame(rowsout); pd.set_option("display.width", 250); print("\n(d) each option as the purkinje_neuron column of the 18-class stand-in table"); print(d.to_string(index=False))
d.to_csv(OUT2 + "/02_estimators.tsv", sep="\t", index=False)
print("\nmarker and ambient genes, nCPM (weight in purkinje_neuron)")
out = pd.DataFrame({k: [f"{ests[k][s2g[g]]:.1f} ({wt[k]['purkinje_neuron'][s2g[g]]:.3f})" for g in mk] for k in ests}, index=mk)
out.insert(0, "reads H / R", [f"{int(H[s2g[g]])} / {int(R[s2g[g]])}" for g in mk]); print(out.to_string())
print("\npairwise: genes whose purkinje weight differs by more than 0.2 (and, after the slash, genes where another class's weight differs by more than 0.2)")
keys = list(ests)
m = pd.DataFrame(index=keys, columns=keys, dtype=object)
for a in keys:
    for b in keys:
        dd = wt[a] - wt[b]
        m.loc[a, b] = f"{int((dd['purkinje_neuron'].abs() > 0.2).sum())} / {int((dd[rest.columns].abs().max(axis=1) > 0.2).sum())}"
print(m.to_string())
# where MIN and B disagree in weight: who are they
dd = (wt["MIN"] - wt["B"])["purkinje_neuron"]
big = dd.abs() > 0.2
print(f"\nMIN against B: {int(big.sum())} genes move the purkinje weight by more than 0.2; of them with 3 reads or fewer in the lower set {int((big & (np.minimum(H, R) <= 3)).sum())}; with more than 10 reads in both sets {int((big & (np.minimum(H, R) > 10)).sum())}")
pd.DataFrame({"gene": name, "H_reads": H, "R_reads": R, **{f"nCPM_{k}": v.round(2) for k, v in ests.items()}, **{f"w_{k}": wt[k]["purkinje_neuron"].round(3) for k in ests},
              "ambient_H": ambH.round(2), "ambient_R": ambR.round(2)}).to_csv(OUT2 + "/02_estimators_per_gene.tsv", sep="\t")
