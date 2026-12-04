"""Step 4. Every linear way of combining HPA's 11 Purkinje nuclei (H) with the other 31 nuclei of atlas cluster 314
(R = cluster 314 minus H) is a weight a on H's profile and 1 - a on R's. The named options are points on that line:
 H   a = 1          HPA's cluster alone
 M   a = 0.72       the plain mean of H's profile and B's ("average the two sources"); H's reads counted twice
 E   a = 0.5        the plain mean of H's and R's profiles: HPA's own rule for one type in two region datasets
 B   a = 0.44       reads pooled (cluster 314 itself)
 E3  a = 1/3        what HPA's rule would give with cerebellum, pons and medulla as three datasets (R's split unknown)
 N   a = 11/42      nuclei-weighted
Measured here: the counting variance of each; the spread between H and R beyond counting, by depth; the weight that
minimises variance under a symmetric random effect; and the check of the earlier record's sentence that the pooled
count is the minimum-variance estimate."""
from shared import *
w, name, reads, ncpm, meta, tab, allsum, ncell = load_all()
ref = hpa_reference(reads)
H, R, A = purkinje_counts(reads, tab, ncell)
NH, NR, NA = int(H.sum()), int(R.sum()), int(A.sum())
print(f"reads: H {NH}, R {NR}, A {NA}; share of H in the pooled reads {NH/NA:.4f}")
nH, fH = hpa_method(H, ref); nR, fR = hpa_method(R, ref); nB, fB = hpa_method(A, ref)
print(f"factors by HPA's method: H {fH:.4f}, R {fR:.4f}, pooled {fB:.4f}")
aB = (NH * fB / fH) / NA  # nB = (NH fB / (NA fH)) nH + (NR fB / (NA fR)) nR
bB = (NR * fB / fR) / NA
print(f"B = {aB:.4f} x nCPM(H) + {bB:.4f} x nCPM(R) (the weights sum to {aB+bB:.4f} because the factors differ)")
print("largest |B - (aB nH + bB nR)|:", float((nB - (aB * nH + bB * nR)).abs().max()))
opts = {"H": 1.0, "M (mean of H and B)": 0.5 + 0.5 * aB, "E (mean of H and R)": 0.5, "B (pooled reads)": aB, "E3 (three datasets)": 1 / 3, "N (nuclei-weighted)": 11 / 42}

print("\n1. counting variance relative to B's (the same ratio for every gene under one shared rate)")
for k, a in opts.items():
    v = a * a / NH + (1 - a) ** 2 / NR
    print(f"  {k:24s} a = {a:.3f}: variance x {v * NA:.3f} of B's; equivalent to {1 / v:,.0f} pooled reads")

tot = H + R
f = NH / NA
ok = tot >= 20
z = (H[ok] - tot[ok] * f) / np.sqrt(tot[ok] * f * (1 - f))
print(f"\n2. binomial z of H given H + R, genes with 20 reads or more pooled: {int(ok.sum())} genes, variance {z.var():.2f}")
edges = [20, 50, 100, 200, 500, 1000, 5000, 1e9]
rowsout = []
for lo, hi in zip(edges[:-1], edges[1:]):
    s = (tot >= lo) & (tot < hi)
    zz = (H[s] - tot[s] * f) / np.sqrt(tot[s] * f * (1 - f))
    hs, rs = H[s].astype(float), R[s].astype(float)
    good = (hs > 0) & (rs > 0)
    lr = np.log((hs[good] / NH) / (rs[good] / NR))
    cnt = (1 / hs[good] + 1 / rs[good])
    mad = 1.4826 * float((lr - lr.median()).abs().median())
    tau2_plain = max(float(lr.var() - cnt.mean()), 0.0)
    tau2_rob = max(mad ** 2 - float(cnt.median()), 0.0)
    rowsout.append(dict(pooled_reads=f"{lo:g}-{hi:g}", genes=int(s.sum()), one_side_zero=int((~good).sum()), z_variance=round(float(zz.var()), 2),
                        median_log_ratio=round(float(lr.median()), 3), counting_sd_log=round(float(cnt.mean()) ** 0.5, 3),
                        tau_plain=round(tau2_plain ** 0.5, 3), tau_robust=round(tau2_rob ** 0.5, 3)))
d = pd.DataFrame(rowsout); print(d.to_string(index=False))
print("  tau: standard deviation of log(rate in H / rate in R) between the two sets beyond counting (natural log); plain = variance minus mean counting variance; robust = from the median absolute deviation")
d.to_csv(OUT2 + "/01_spread_by_depth.tsv", sep="\t", index=False)

print("\n3. variance-minimising weight on H under a symmetric between-set effect (each set's log rate = truth + its own effect of sd tau/sqrt(2))")
for lo, hi, row in zip(edges[:-1], edges[1:], rowsout):
    n = np.sqrt(lo * min(hi, 2e4))
    for tau in (0.0, row["tau_robust"], row["tau_plain"]):
        t2 = tau ** 2 / 2  # per-set variance: the two sets' effects add up to tau^2 in the log ratio
        vH, vR = 1 / (n * f) + t2, 1 / (n * (1 - f)) + t2
        a = vR / (vH + vR)
        var = lambda x: x * x * vH + (1 - x) ** 2 * vR
        print(f"  pooled reads ~{n:,.0f}, tau {tau:.3f}: best a {a:.3f}; variance relative to the best: " + ", ".join(f"{k.split(' ')[0]} {var(v) / var(a):.3f}" for k, v in opts.items()))

print("\n4. sum over the genes with 20 reads or more of the modelled variance (log scale), relative to the per-gene optimum")
def per_gene_tau(col):
    tt = pd.Series(0.0, index=H.index)
    for (lo, hi), row in zip(zip(edges[:-1], edges[1:]), rowsout):
        tt[(tot >= lo) & (tot < hi)] = row[col]
    return tt
for label, tt in [("tau = 0 (counting noise only)", pd.Series(0.0, index=H.index)), ("robust tau of the gene's depth bin", per_gene_tau("tau_robust")), ("plain tau of the gene's depth bin", per_gene_tau("tau_plain"))]:
    e_h, e_r = tot[ok] * f, tot[ok] * (1 - f)
    vH, vR = 1 / e_h + tt[ok] ** 2 / 2, 1 / e_r + tt[ok] ** 2 / 2
    best = (vH * vR / (vH + vR)).sum()
    print(f"  {label}: " + ", ".join(f"{k.split(' ')[0]} {float((a * a * vH + (1 - a) ** 2 * vR).sum() / best):.3f}" for k, a in opts.items()))

nE = 0.5 * nH + 0.5 * nR
nM = 0.5 * nH + 0.5 * nB
both = nB > 0
print(f"\n5. gene by gene against B, over the {int(both.sum())} genes non-zero in B")
for lab, v in [("E", nE), ("M", nM)]:
    r = v[both] / nB[both]
    print(f"   {lab} / B: min {r.min():.3f}, 1st percentile {r.quantile(.01):.3f}, median {r.median():.3f}, 99th percentile {r.quantile(.99):.3f}, max {r.max():.3f}")
well = (nB >= 20)
for lab, v in [("E", nE), ("M", nM), ("H", nH), ("R", nR)]:
    rr = np.log2((v[well] + 1e-9) / nB[well])
    print(f"   {lab} against B, genes at 20 nCPM or more in B ({int(well.sum())}): beyond 1.1-fold {float((rr.abs() > np.log2(1.1)).mean()):.4f}, beyond 1.25-fold {float((rr.abs() > np.log2(1.25)).mean()):.4f}, beyond 2-fold {float((rr.abs() >= 1).mean()):.4f}")
pd.DataFrame({"gene": name, "H_reads": H, "R_reads": R, "nCPM_H": nH.round(2), "nCPM_R": nR.round(2), "nCPM_B": nB.round(2), "nCPM_E": nE.round(2), "nCPM_M": nM.round(2)}).to_csv(OUT2 + "/01_profiles.tsv", sep="\t")
print("\n6. sex-linked genes, as a test of whether H and R can be told apart by donor sex")
for g in ["XIST", "UTY", "DDX3Y", "USP9Y", "KDM5D", "EIF1AY", "ZFY", "NLGN4Y", "TTTY14"]:
    e = name[name == g].index
    if len(e): print(f"   {g}: H {int(H[e[0]])} reads, R {int(R[e[0]])} reads; per million {H[e[0]] / NH * 1e6:.1f} and {R[e[0]] / NR * 1e6:.1f}")
