"""Step 7: what each way of building purkinje_neuron gives.
 H  = HPA's type as published (cerebellum c-16, 11 nuclei).
 B  = atlas cluster 314 (42 nuclei, which hold H's) put through HPA's own normalisation: counts per million over
      HPA's 19,580 genes, times 1.0756 / TMM against the gene-wise median profile of HPA's 832 clusters (step 3).
 C  = atlas cluster 314 the way siletti_cluster_classes.py scales a cluster today: counts per million over all
      59,480 rows, divided by the repository's trimmed-mean factor against the mean over the HPA brain classes
      (here the 18 class columns of the mapping decided on 3 December 2026, a stand-in: the classes are not built).
 S  = atlas cluster 314 times one scalar shared across the other nine matched pairs (the 'shared transform').
Also: the subset null, the TMM factors of H, the remainder R and the whole, and where the 31 other nuclei may sit in HPA.
Run from the worktree root with PYTHONPATH=. (imports the repository's trimmed_mean_scale_factor)."""
from common import *
sys.path.insert(0, EARLIER + "/scripts")
from final_mapping import M
from mechanistic_pathway_learning.graph.peripheral_cell_classes import trimmed_mean_scale_factor
rng = np.random.default_rng(20261204)
t, w, sym = load_hpa_types()
reads, ncpm, meta, _ = load_hpa_clusters()
mean, rows, ncell = load_atlas()
allsum = mean.sum(axis=0)
tab = pd.DataFrame(mean.values, index=rows.ensembl.values, columns=mean.columns)
tab = tab[~tab.index.duplicated(keep="first")].loc[w.index]
reads = reads.loc[w.index]; ncpm = ncpm.loc[w.index]
A = (tab[314] * ncell[314]).round().astype(int); H = reads["cerebellum, neurons | c-16"]; R = A - H
name = sym.reindex(w.index)

# 1. subset null: if H were nuclei outside cluster 314 with the same profile, how many genes would have H > A?
p = (A / A.sum()).to_numpy()
viol = []
for _ in range(200):
    h = rng.multinomial(int(H.sum()), p); a = rng.multinomial(int(A.sum()), p)
    viol.append(int((h > a).sum()))
print("subset null (H an independent draw of 565,070 reads from 314's profile, 200 draws): genes with H > A: median", int(np.median(viol)), "min", min(viol), "; observed 0")

# 2. TMM factors by HPA's method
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
nH, fH = hpa_method(H); nB, fB = hpa_method(A); nR, fR = hpa_method(R)
print(f"factor by HPA's method: H {fH:.4f} (published values imply 1.3483); whole cluster 314 {fB:.4f}; remainder R {fR:.4f}")
print("check, H by this script against HPA's published type values: largest |difference|", round(float((nH - w["cerebellar purkinje cells"]).abs().max()), 3), "nCPM; largest relative, values >= 20:", round(float(((nH - w["cerebellar purkinje cells"]).abs() / w["cerebellar purkinje cells"])[w["cerebellar purkinje cells"] >= 20].max()), 5))
# depth sensitivity of the factor: thin the whole cluster to H's depth
thin = [hpa_method(pd.Series(rng.binomial(A.to_numpy(), H.sum() / A.sum()), index=A.index))[1] for _ in range(20)]
print(f"factor of cluster 314 thinned to H's 565,070 reads (20 draws): mean {np.mean(thin):.4f}, range {min(thin):.4f}-{max(thin):.4f}")
print(f"one read is {1e6 / H.sum() * fH:.2f} nCPM in H and {1e6 / A.sum() * fB:.2f} in B")

# 3. route C and route S
cls = pd.DataFrame({c: w[[k for k, v in M.items() if v == c]].max(axis=1) for c in sorted({v for v in M.values() if v})})
refC = cls.drop(columns=["purkinje_neuron"]).mean(axis=1)
cpmA_all = tab[314] / allsum[314] * 1e6
fC = trimmed_mean_scale_factor(cpmA_all, refC)
nC = cpmA_all / fC
pairs = pd.read_csv(OUT + "/04_pairs.tsv", sep="\t")
sS = float(np.exp(np.log(pairs.loc[pairs.atlas != 314, "scalar"]).mean()))
nS = cpmA_all * sS
well = (nB >= 20) & (nH >= 20)
for lab, v in [("B (HPA's method on 314)", nB), ("C (repository's trimmed mean, factor %.4f)" % fC, nC), ("S (shared scalar %.4f)" % sS, nS)]:
    ww = (v >= 20) & (nH >= 20)
    print(f"{lab}: median ratio to H over well-measured genes {float(np.exp(np.median(np.log(v[ww] / nH[ww])))):.3f}; median ratio to B {float(np.median((v / nB)[nB > 0])):.3f}")

# 4. what B changes against H in the class table and the weights
def weights(c): return c.div(c.max(axis=1) + 1, axis=0)
clsH = cls.copy(); clsH["purkinje_neuron"] = nH
clsB = cls.copy(); clsB["purkinje_neuron"] = nB
clsS = cls.copy(); clsS["purkinje_neuron"] = nS
wH, wB, wS = weights(clsH), weights(clsB), weights(clsS)
rest = cls.drop(columns=["purkinje_neuron"]); w0 = weights(rest)
def report(lab, c, wt, q):
    x = c["purkinje_neuron"]
    fall = (w0 - wt[rest.columns]).max(axis=1); hit = fall > 0.2
    top = (x >= rest.max(axis=1)) & (x > 0)
    print(f"{lab}: zeros {int((x == 0).sum())}; genes >= 1 nCPM {int((x >= 1).sum())}; genes where another class's weight falls by more than 0.2 when the class is added {int(hit.sum())}, "
          f"of them on 3 reads or fewer {int((hit & (x <= 3 * q + 1e-9)).sum())}; genes where Purkinje is the top class {int(top.sum())}, of them on 3 reads or fewer {int((top & (x <= 3 * q + 1e-9)).sum())}; "
          f"genes with Purkinje weight >= 0.5: {int((wt['purkinje_neuron'] >= 0.5).sum())}")
report("H", clsH, wH, 1e6 / H.sum() * fH); report("B", clsB, wB, 1e6 / A.sum() * fB)
d = (wB - wH)
print("B against H: genes whose Purkinje weight moves by more than 0.2:", int((d["purkinje_neuron"].abs() > 0.2).sum()), "(up", int((d["purkinje_neuron"] > 0.2).sum()), ", down", int((d["purkinje_neuron"] < -0.2).sum()), "); genes where some other class's weight moves by more than 0.2:", int((d[rest.columns].abs().max(axis=1) > 0.2).sum()))
big = d["purkinje_neuron"].abs() > 0.2
print("  of the genes whose Purkinje weight moves by more than 0.2: with 3 reads or fewer in H:", int((big & (H <= 3)).sum()), "; with more than 10 reads in H:", int((big & (H > 10)).sum()))
print("S against B: genes whose Purkinje weight moves by more than 0.1:", int(((wS - wB)["purkinje_neuron"].abs() > 0.1).sum()), "; some other class's by more than 0.1:", int(((wS - wB)[rest.columns].abs().max(axis=1) > 0.1).sum()))
out = pd.DataFrame({"gene": name, "H_reads": H, "A_reads": A, "H_ncpm": nH.round(2), "B_ncpm": nB.round(2), "S_ncpm": nS.round(2), "w_H": wH["purkinje_neuron"].round(3), "w_B": wB["purkinje_neuron"].round(3)})
out.to_csv(OUT + "/05_purkinje_options_per_gene.tsv", sep="\t")
mk = ["PCP2", "CALB1", "CA8", "SKOR2", "GRM1", "SLC1A6", "ITPR1", "TTR", "RELN", "RBFOX3", "CADPS2", "MBP", "MT-CO2", "GAPDH"]
print(out[out.gene.isin(mk)].set_index("gene").loc[mk].to_string())
print("largest Purkinje weight changes B - H among genes with more than 10 reads in H:")
print(out.assign(dw=d["purkinje_neuron"].round(3))[H > 10].sort_values("dw").iloc[list(range(8)) + list(range(-8, 0))].to_string())

# 5. where are cluster 314's other nuclei in HPA's release? clusters ranked by PCP2 nCPM
e = name[name == "PCP2"].index[0]
r = pd.DataFrame({"PCP2_ncpm": ncpm.loc[e], "PCP2_reads": reads.loc[e], "type": meta["Cell type"], "total_reads": reads.sum()}).sort_values("PCP2_ncpm", ascending=False)
print("\nHPA clusters by PCP2:"); print(r.head(12).to_string())
