"""Step 5: cluster 314 split by subtraction into HPA's cerebellar cluster c-16 (H, 11 nuclei by HPA's data page) and
the remainder (R = atlas total - H, the other 31 nuclei). Is R the same population as H?
Calibration: the two histaminergic clusters of HPA (hypothalamus c-34, midbrain c-44), one population in two
dissections, thinned binomially to the same read totals."""
from common import *
rng = np.random.default_rng(20261204)
reads, ncpm, meta, sym = load_hpa_clusters()
mean, rows, ncell = load_atlas()
tab = pd.DataFrame(mean.values, index=rows.ensembl.values, columns=mean.columns)
tab = tab[~tab.index.duplicated(keep="first")].loc[reads.index]
A = (tab[314] * ncell[314]).round().astype(int)
H = reads["cerebellum, neurons | c-16"]
R = A - H
assert (R >= 0).all()
nH, nR = 11, int(ncell[314]) - 11
print(f"H: {H.sum()} reads, {nH} nuclei, {H.sum()/nH:.0f} per nucleus; R: {R.sum()} reads, {nR} nuclei, {R.sum()/nR:.0f} per nucleus (HPA's 19,580 genes)")
cH, cR, cA = H / H.sum() * 1e6, R / R.sum() * 1e6, A / A.sum() * 1e6
s2g = {v: k for k, v in sym.items()}
groups = {
 "Purkinje": ["PCP2", "CALB1", "CA8", "ITPR1", "GRID2", "SKOR2", "ALDOC", "PVALB", "GAD1", "GAD2", "SLC32A1", "RORA", "FOXP2", "ESRRB", "PCP4", "SLC1A6", "GRM1", "CBLN3"],
 "granule / cerebellar ambient": ["GABRA6", "CBLN1", "RELN", "GRIN2C", "FAT2", "CADPS2", "ZIC1", "ZIC2"],
 "oligodendrocyte / brainstem ambient": ["MBP", "PLP1", "MOBP", "MOG", "CNP", "TF"],
 "astro / Bergmann": ["GFAP", "AQP4", "SLC1A3", "GDF10"],
 "other neuron": ["SLC17A6", "SLC17A7", "SLC6A5", "TFAP2B", "PAX2", "SNAP25", "RBFOX3", "NEFL", "NEFH", "HOXB3", "HOXA5", "PHOX2B", "TH", "CHAT"],
}
rowsout = []
for g, names in groups.items():
    for n in names:
        if n in s2g:
            e = s2g[n]; rowsout.append(dict(group=g, gene=n, H_reads=int(H[e]), R_reads=int(R[e]), H_cpm=round(cH[e], 1), R_cpm=round(cR[e], 1)))
m = pd.DataFrame(rowsout); m.to_csv(OUT + "/03_purkinje_markers_H_vs_R.tsv", sep="\t", index=False)
pd.set_option("display.width", 200); print(m.to_string())

def stats(h, r, label):
    """Agreement of two count vectors, with the Poisson expectation if both were draws from one profile."""
    p = (h + r) / (h.sum() + r.sum())
    th, tr = h.sum(), r.sum()
    e_h, e_r = p * th, p * tr
    ok = (h + r) >= 20
    # binomial z of h given h+r
    f = th / (th + tr)
    z = (h[ok] - (h[ok] + r[ok]) * f) / np.sqrt((h[ok] + r[ok]) * f * (1 - f))
    sp = pd.Series(h).corr(pd.Series(r), method="spearman")
    # null Spearman: resample both from the pooled profile
    n = (h + r).to_numpy()
    hs = rng.binomial(n, f); rs = n - hs
    sp0 = pd.Series(hs).corr(pd.Series(rs), method="spearman")
    lfc = np.log2((h[ok] / th + 1e-9) / (r[ok] / tr + 1e-9))
    print(f"{label}: totals {th} / {tr}; Spearman over all genes {sp:.3f} (if one profile, same depth: {sp0:.3f}); genes with >=20 reads pooled {int(ok.sum())}; "
          f"variance of binomial z {z.var():.2f} (1 if one profile and Poisson); |z|>4: {int((z.abs()>4).sum())} ({(z.abs()>4).mean():.3f}); "
          f"genes at least 2-fold apart: {int((lfc.abs()>=1).sum())} ({(lfc.abs()>=1).mean():.3f}); 4-fold: {int((lfc.abs()>=2).sum())}")
    return z, lfc
z, lfc = stats(H, R, "Purkinje H (c-16) against remainder R of 314")
d = pd.DataFrame({"gene": sym.loc[z.index], "H_reads": H[z.index], "R_reads": R[z.index], "H_cpm": cH[z.index].round(1), "R_cpm": cR[z.index].round(1), "log2_H_over_R": lfc.round(2), "z": z.round(1)})
d.sort_values("z").to_csv(OUT + "/03_purkinje_H_vs_R_genes.tsv", sep="\t")
print("\nhighest in R relative to H (z most negative):"); print(d.sort_values("z").head(40).to_string())
print("\nhighest in H relative to R:"); print(d.sort_values("z").tail(40).to_string())

# calibration: histaminergic c-34 vs c-44 thinned to the same totals
a = reads["hypothalamus, neurons | c-34"]; b = reads["midbrain, neurons | c-44"]
at = pd.Series(rng.binomial(a.to_numpy(), H.sum() / a.sum()), index=a.index); bt = pd.Series(rng.binomial(b.to_numpy(), R.sum() / b.sum()), index=b.index)
stats(at, bt, "calibration, histaminergic hypothalamus c-34 against midbrain c-44, thinned to the Purkinje totals")
# calibration 2: dopaminergic vs histaminergic (two different populations) thinned
c = reads["midbrain, neurons | c-31"]
ct = pd.Series(rng.binomial(c.to_numpy(), H.sum() / c.sum()), index=c.index)
stats(ct, bt, "contrast, dopaminergic c-31 against histaminergic midbrain c-44, thinned to the Purkinje totals")
# contrast: H against other cerebellar and brainstem inhibitory clusters would need their identities; use tfap2b+ nearest type's largest cluster
