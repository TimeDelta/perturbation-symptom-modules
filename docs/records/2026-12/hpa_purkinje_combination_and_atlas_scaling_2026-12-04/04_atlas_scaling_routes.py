"""Step 7 (question 2). The routes that put an atlas cluster on HPA's nCPM scale.
 B  HPA's own method: counts per million over HPA's genes x K / TMM against the gene-wise median of HPA's 832 clusters.
 C  the repository's route (siletti_cluster_classes.add_atlas_cluster_classes): counts per million over all rows of the
    aggregate, divided by brain_expression_descriptors.trimmed_mean_scale_factor against the mean over the HPA brain
    classes (here the 18 class columns of the mapping of 3 December 2026, a stand-in).
 Candidates that need no new input: the repository's trimmed mean against the gene-wise MEDIAN over the 48 types or
 over the classes instead of the mean.
Measured: (a) where the constant K comes from; (b) route C applied to HPA's OWN clusters and types, which are on the
nCPM scale by definition, so any factor other than 1 is the route's own bias; (c) every route on the atlas clusters;
(d) how route C's factor moves with the class table; (e) a mixture (all clusters pooled), the case of a bulk tissue;
(f) the class weights under B and under C; (g) HPA's own cluster beside the atlas cluster by HPA's method."""
from shared import *
from mechanistic_pathway_learning.graph.brain_expression_descriptors import trimmed_mean_scale_factor
w, name, reads, ncpm, meta, tab, allsum, ncell = load_all()
ref = hpa_reference(reads)
cpm_cl = reads / reads.sum() * 1e6
cls = class_table(w)
s2g = {v: k for k, v in name.items()}

print("(a) the constant of HPA's factor")
T = pd.Series({k: tmm(cpm_cl[k], ref) for k in cpm_cl.columns})
fpub = pd.read_csv(ROOT + "/data/raw/public_pages/fable_2026-12-04/hpa_siletti_monotone/outputs/01_ncpm_factor_per_cluster.tsv", sep="\t")
print("  columns of the earlier per-cluster factor table:", list(fpub.columns))
print(f"  TMM over the 832 clusters: geometric mean {float(np.exp(np.log(T).mean())):.5f}, arithmetic mean {float(T.mean()):.5f}, median {float(T.median()):.5f}; 1 / geometric mean of (1 / TMM) {float(1 / np.exp(np.log(1 / T).mean())):.5f}")

print("\n(b) route C applied to HPA's own values (already nCPM): 1 / trimmed_mean_scale_factor = how far the route would move them")
ref18, ref48 = cls.mean(axis=1), w.mean(axis=1)
med48, med18 = w.median(axis=1), cls.median(axis=1)
refs = {"mean of the 18 classes": ref18, "mean of the 48 types": ref48, "median of the 48 types": med48, "median of the 18 classes": med18}
rowsout = []
for lab, rf in refs.items():
    cl = pd.Series({k: 1 / trimmed_mean_scale_factor(ncpm[k], rf) for k in ncpm.columns})
    ty = pd.Series({k: 1 / trimmed_mean_scale_factor(w[k], rf) for k in w.columns})
    rowsout.append(dict(reference=lab, clusters_median=round(float(cl.median()), 3), clusters_5th=round(float(cl.quantile(.05)), 3), clusters_95th=round(float(cl.quantile(.95)), 3),
                        types_median=round(float(ty.median()), 3), types_min=round(float(ty.min()), 3), types_max=round(float(ty.max()), 3)))
    if lab == "mean of the 18 classes":
        ty18 = ty
print(pd.DataFrame(rowsout).to_string(index=False))
print("  by type, against the mean of the 18 classes (selected):", {k: round(float(ty18[k]), 3) for k in ["dopaminergic", "noradrenergic", "monoaminergic", "cerebellar purkinje cells", "serotonergic", "cholinergic", "astrocytes", "oligodendrocytes", "forebrain projection neurons", "schwann cells", "microglia"]})

print("\n(c) the scalar that takes an atlas cluster's counts per million (all rows) to nCPM, by route, and each route over B")
atl = [397, 334, 400, 314, 395, 398, 432, 396, 410, 399]
rowsout = []; nB_of = {}; nC_of = {}
for a in atl:
    cpm_all = tab[a] / allsum[a] * 1e6
    nB, fB = hpa_method(tab[a] * ncell[a], ref); nB_of[a] = nB
    share = float(tab[a].sum() / allsum[a]); sB = fB / share
    row = dict(atlas=a, B=round(sB, 4))
    for lab, rf in refs.items():
        s = 1 / trimmed_mean_scale_factor(cpm_all, rf); row[lab + " / B"] = round(s / sB, 3)
        if lab == "mean of the 18 classes":
            nC_of[a] = (cpm_all * s)
    rowsout.append(row)
d = pd.DataFrame(rowsout); pd.set_option("display.width", 250); print(d.to_string(index=False)); d.to_csv(OUT2 + "/04_routes.tsv", sep="\t", index=False)

print("\n(d) route C's scalar for cluster 397 as the class table changes (the reference is the mean over whatever classes the table holds)")
cpm397 = tab[397] / allsum[397] * 1e6
variants = {"the 18 classes": cls, "without schwann_cell": cls.drop(columns=["schwann_cell"]),
            "without the four new classes (cholinergic, orexinergic, neurosecretory, schwann)": cls.drop(columns=["cholinergic_neuron", "orexinergic_neuron", "neurosecretory_neuron", "schwann_cell"]),
            "without the eight monoamine, peptide and thin classes": cls.drop(columns=["cholinergic_neuron", "orexinergic_neuron", "neurosecretory_neuron", "schwann_cell", "purkinje_neuron", "histaminergic_neuron", "dopaminergic_neuron", "noradrenergic_neuron"]),
            "classes as the mean (not the largest) over their types": pd.DataFrame({c: w[[k for k, v in M.items() if v == c]].mean(axis=1) for c in cls.columns})}
base = 1 / trimmed_mean_scale_factor(cpm397, cls.mean(axis=1))
for lab, c in variants.items():
    s = 1 / trimmed_mean_scale_factor(cpm397, c.mean(axis=1)); print(f"  {lab} ({c.shape[1]} columns): scalar {s:.4f}, {s / base:.3f} of the 18-class value")

print("\n(e) a mixture: all 832 HPA clusters' reads pooled, as a stand-in for a bulk brain profile")
mix = reads.sum(axis=1)
nBm, fBm = hpa_method(mix, ref)
for lab, rf in refs.items():
    print(f"  route C against the {lab}: {1 / trimmed_mean_scale_factor(nBm, rf):.3f} times HPA's method")
neur_mix = reads.loc[:, meta[meta['Brain region'].str.contains('neurons')].index].sum(axis=1)
nBn, _ = hpa_method(neur_mix, ref)
print(f"  the same for the neuronal clusters pooled, against the mean of the 18 classes: {1 / trimmed_mean_scale_factor(nBn, ref18):.3f}")

print("\n(f) class weights with the atlas classes added to the 18-class table, scaled by B and by C")
added = {"serotonergic_neuron": 397, "medial_habenula_neuron": 334, "forebrain_cholinergic (cluster 400, standing in for its three subcluster classes)": 400}
tB = cls.copy(); tC = cls.copy()
for k, a in added.items():
    tB[k] = nB_of[a]; tC[k] = nC_of[a]
wB, wC = weights(tB), weights(tC)
dw = wC - wB
for k in added:
    x = dw[k]
    top = tB[k] >= tB.drop(columns=[k]).max(axis=1)
    print(f"  {k}: own weight up by more than 0.05 for {int((x > 0.05).sum())} genes, by more than 0.1 for {int((x > 0.1).sum())}, by more than 0.2 for {int((x > 0.2).sum())}; median C/B of the own weight where it is not the top class and at least 0.05: {float((wC[k] / wB[k])[(~top) & (wB[k] >= 0.05)].median()):.3f}; genes where it is the top class {int(top.sum())}")
oth = dw[cls.columns]
print(f"  HPA classes: genes where some HPA class's weight falls by more than 0.05: {int((oth.min(axis=1) < -0.05).sum())}, by more than 0.1: {int((oth.min(axis=1) < -0.1).sum())}, by more than 0.2: {int((oth.min(axis=1) < -0.2).sum())}; largest fall {float(oth.min().min()):.3f}")
topC = tC.idxmax(axis=1); topB = tB.idxmax(axis=1)
print(f"  genes whose top class changes between B and C: {int((topC != topB).sum())} of {int((tB.max(axis=1) > 0).sum())}; of them to an atlas class under C: {int(((topC != topB) & topC.isin(list(added))).sum())}")
for g in ["TPH2", "SLC6A4", "FEV", "CHAT", "SLC18A3", "GNG8", "CHRNB3", "TAC1", "GAPDH", "ACTB", "SNAP25", "MAOA", "HTR1A", "SLC17A8"]:
    e = s2g[g]
    print(f"    {g}: top class B {topB[e]} / C {topC[e]}; serotonergic weight B {wB.loc[e, 'serotonergic_neuron']:.3f} C {wC.loc[e, 'serotonergic_neuron']:.3f}; habenula B {wB.loc[e, 'medial_habenula_neuron']:.3f} C {wC.loc[e, 'medial_habenula_neuron']:.3f}")

print("\n(g) the atlas cluster by HPA's method beside HPA's own cluster of the same nuclei (genes at 20 or more in both)")
def spread(x, y):
    ok = (x >= 20) & (y >= 20); r = np.log2(y[ok] / x[ok])
    return int(ok.sum()), float(r.median()), float((r - r.median()).abs().median()), float(((r - r.median()).abs() >= 1).mean())
for a, key in [(397, "pons, neurons | c-25"), (334, "thalamus, neurons | c-36"), (400, "basal ganglia, neurons | c-45"), (314, KH)]:
    n, med, mad, far = spread(nB_of[a], ncpm[key])
    n2, med2, mad2, far2 = spread(nC_of[a], ncpm[key])
    print(f"  {a} against {key}: {n} genes; by B: HPA's cluster / atlas median {2 ** med:.3f}, median absolute log2 deviation {mad:.3f}, beyond 2-fold {far:.4f}; by C: median {2 ** med2:.3f}")
