"""Step 8: (a) every one of the ten atlas clusters by HPA's own normalisation (route B) against the repository's
present trimmed-mean route (route C, reference = mean over the class columns of the mapping decided on 3 December
2026, a stand-in for classes not yet built, and = mean over the 48 types as the draft of 28 November used);
(b) serotonergic: the HPA type against cluster 397, and HPA's two raphe clusters against 397;
(c) histaminergic: what the residual of the 432 pair is; (d) where cluster 314's other nuclei sit in HPA's types.
Run from the worktree root with PYTHONPATH=. ."""
from common import *
sys.path.insert(0, EARLIER + "/scripts")
from final_mapping import M
from mechanistic_pathway_learning.graph.brain_expression_descriptors import trimmed_mean_scale_factor
t, w, sym = load_hpa_types()
reads, ncpm, meta, _ = load_hpa_clusters()
reads = reads.loc[w.index]; ncpm = ncpm.loc[w.index]
mean, rows, ncell = load_atlas()
allsum = mean.sum(axis=0)
tab = pd.DataFrame(mean.values, index=rows.ensembl.values, columns=mean.columns)
tab = tab[~tab.index.duplicated(keep="first")].loc[w.index]
name = sym.reindex(w.index)
cpm_cl = reads / reads.sum() * 1e6
ref = cpm_cl.median(axis=1)
def tmm(obs, ref, lt=0.3, st=0.3):
    ok = (obs > 0) & (ref > 0)
    Mv = np.log2(obs[ok] / ref[ok]); Av = 0.5 * np.log2(obs[ok] * ref[ok])
    n = len(Mv); loL = int(np.floor(n * lt)) + 1; hiL = n + 1 - loL; loS = int(np.floor(n * st)) + 1; hiS = n + 1 - loS
    rM = Mv.rank(method="first"); rA = Av.rank(method="first")
    return float(2 ** Mv[(rM >= loL) & (rM <= hiL) & (rA >= loS) & (rA <= hiS)].mean())
K = 1.0756
def hpa_method(counts):
    c = counts / counts.sum() * 1e6
    f = K / tmm(c, ref)
    return c * f, f
cls = pd.DataFrame({c: w[[k for k, v in M.items() if v == c]].max(axis=1) for c in sorted({v for v in M.values() if v})})
ref_classes = cls.mean(axis=1); ref_types = w.mean(axis=1)
print("(a) scalar that takes atlas counts per million (all rows) to the nCPM scale")
out = []
for a in PAIRS:
    cpm_all = tab[a] / allsum[a] * 1e6
    nB, fB = hpa_method(tab[a] * ncell[a])
    share = float(tab[a].sum() / allsum[a])
    out.append(dict(atlas=a, hpa_factor=round(fB, 4), share_on_hpa_genes=round(share, 4), scalar_B=round(fB / share, 4),
                    scalar_C_class_mean=round(1 / trimmed_mean_scale_factor(cpm_all, ref_classes), 4),
                    scalar_C_type_mean=round(1 / trimmed_mean_scale_factor(cpm_all, ref_types), 4)))
o = pd.DataFrame(out); o["C_class_over_B"] = (o.scalar_C_class_mean / o.scalar_B).round(3); o["C_type_over_B"] = (o.scalar_C_type_mean / o.scalar_B).round(3)
o.to_csv(OUT + "/06_scalars_B_vs_C.tsv", sep="\t", index=False); print(o.to_string())

print("\n(b) serotonergic")
k25, k37, k47 = "pons, neurons | c-25", "medulla oblongata, neurons | c-37", "amygdala, neurons | c-47"
A397 = (tab[397] * ncell[397]).round()
raphe = reads[k25] + reads[k37]
print("reads: c-25", int(reads[k25].sum()), "c-37", int(reads[k37].sum()), "c-47", int(reads[k47].sum()), "; cluster 397 on HPA's genes", int(A397.sum()))
print("raphe clusters (c-25 + c-37) against 397: genes where HPA exceeds", int((raphe > A397).sum()), ", reads in excess", int((raphe - A397).clip(lower=0).sum()), "of", int(raphe.sum()))
print("c-25 alone against 397: genes where HPA exceeds", int((reads[k25] > A397).sum()), ", reads in excess", int((reads[k25] - A397).clip(lower=0).sum()))
print("c-47 against 397: genes where HPA exceeds", int((reads[k47] > A397).sum()), ", reads in excess", int((reads[k47] - A397).clip(lower=0).sum()), "of", int(reads[k47].sum()))
ty = w["serotonergic"]; recon = (ncpm[k25] + ncpm[k37] + ncpm[k47]) / 3
print("type = plain mean of the three clusters' nCPM: largest |difference|", round(float((ty - recon).abs().max()), 2))
n397, f397 = hpa_method(A397)
def spread(x, y, lab):
    ok = (x >= 20) & (y >= 20); r = np.log2(y[ok] / x[ok]); r = r - r.median()
    print(f"  {lab}: genes {int(ok.sum())}, MAD of log2 ratio {float(r.abs().median()):.3f}, beyond 2-fold {float((r.abs() >= 1).mean()):.4f}, Spearman all genes {x.corr(y, method='spearman'):.4f}")
    return r
r_type = spread(n397, ty, "HPA type against 397 by HPA's method")
spread(n397, (ncpm[k25] + ncpm[k37]) / 2, "mean of the two raphe clusters against 397")
spread(n397, ncpm[k25], "pons c-25 against 397")
spread(n397, ncpm[k47], "amygdala c-47 against 397")
# is the type's residual the amygdala cluster? correlate with log2(c-47 / 397)
ok = r_type.index
d47 = np.log2((ncpm[k47].loc[ok] + 1) / (n397.loc[ok] + 1))
print("  Spearman of the type's residual with log2(c-47 / 397):", round(float(r_type.corr(d47, method="spearman")), 3))
big = r_type[r_type >= 1].index
print("  genes where the type is 2-fold or more above 397:", len(big), "; of them with c-47 above both raphe clusters:", int(((ncpm[k47].loc[big] > ncpm[k25].loc[big]) & (ncpm[k47].loc[big] > ncpm[k37].loc[big])).sum()))
mk = ["TPH2", "SLC6A4", "FEV", "GAD1", "LHX6", "TAC3", "SLC22A3"]
print(pd.DataFrame({"gene": name, "type": ty, "397_by_HPA_method": n397.round(1), "c25": ncpm[k25], "c37": ncpm[k37], "c47": ncpm[k47]})[name.isin(mk)].set_index("gene").loc[mk].to_string())
# a monotone map fitted on this pair: what does it do to the LHX6-like genes? (isotonic fit of type on 397)
from sklearn.isotonic import IsotonicRegression
both = (n397 > 0) & (ty > 0)
iso = IsotonicRegression(out_of_bounds="clip").fit(np.log2(n397[both]), np.log2(ty[both]))
pred = 2 ** iso.predict(np.log2(n397[both])); res = np.log2(ty[both] / pred)
print("  after the best monotone map of 397 onto the type (isotonic, in sample): genes still 2-fold or more off:", int((res.abs() >= 1).sum()), "of", int(both.sum()), "; LHX6 type", ty[name[name == 'LHX6'].index[0]], "mapped 397", round(float(pred[list(n397[both].index).index(name[name == 'LHX6'].index[0])]), 1) if name[name == 'LHX6'].index[0] in n397[both].index else "zero in 397")

print("\n(c) histaminergic")
k34, k44 = "hypothalamus, neurons | c-34", "midbrain, neurons | c-44"
A432 = (tab[432] * ncell[432]).round(); n432, f432 = hpa_method(A432)
tyh = w["monoaminergic"]
print("type = plain mean of c-34 and c-44 nCPM: largest |difference|", round(float((tyh - (ncpm[k34] + ncpm[k44]) / 2).abs().max()), 2))
rh = spread(n432, tyh, "HPA type against 432 by HPA's method")
d = np.log2((ncpm[k44].loc[rh.index] + 1) / (ncpm[k34].loc[rh.index] + 1))
print("  Spearman of the type's residual with log2(c-44 / c-34):", round(float(rh.corr(d, method="spearman")), 3))
spread(n432, ncpm[k34], "hypothalamus c-34 against 432"); spread(n432, ncpm[k44], "midbrain c-44 against 432"); spread(ncpm[k34], ncpm[k44], "c-44 against c-34")
print("  one read in nCPM: c-34", round(1e6 / reads[k34].sum() * 1.0952, 4), "; c-44", round(1e6 / reads[k44].sum() * 0.801, 4), "; zeros in the type", int((tyh == 0).sum()), "; zeros in 432", int((A432 == 0).sum()))

print("\n(d) cluster 314's other nuclei in HPA's release")
kp, km = "pons, neurons | c-38", "medulla oblongata, neurons | c-21"
A = (tab[314] * ncell[314]).round(); H = reads["cerebellum, neurons | c-16"]; R = A - H
mk = ["PCP2", "CALB1", "CA8", "SKOR2", "GRID2", "ITPR1", "TFAP2B", "SLC6A5", "GAD1"]
print(pd.DataFrame({"gene": name, "R_reads": R, "pons_c38_reads": reads[kp], "medulla_c21_reads": reads[km], "pons_c38_ncpm": ncpm[kp], "medulla_c21_ncpm": ncpm[km],
                    "type_tfap2b": w["tfap2b+ inhibitory"], "type_purkinje": w["cerebellar purkinje cells"], "class_other_inhibitory": cls["other_inhibitory_neuron"]})[name.isin(mk)].set_index("gene").loc[mk].to_string())
print("genes where R exceeds pons c-38 + medulla c-21 reads:", int((R > reads[kp] + reads[km]).sum()), "; reads in excess", int((R - reads[kp] - reads[km]).clip(lower=0).sum()), "of", int(R.sum()), "; totals c-38", int(reads[kp].sum()), "c-21", int(reads[km].sum()))
print("clusters of type tfap2b+ inhibitory:", meta[meta["Cell type"] == "tfap2b+ inhibitory"].index.tolist())
wcls = cls.div(cls.max(axis=1) + 1, axis=0)
e = name[name == "PCP2"].index[0]; print("PCP2 weights by class under the decided mapping:", wcls.loc[e].round(3).to_dict())
