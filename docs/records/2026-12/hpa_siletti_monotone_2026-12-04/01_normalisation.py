"""Step 3: is HPA's nCPM a scalar times the read count within a cluster, what is the scalar, and can it be
reproduced as the TMM factor HPA's method page describes (NOISeq tmm, reference "median", logratioTrim 0.3,
sumTrim 0.3, no weighting)?"""
from common import *
reads, ncpm, meta, sym = load_hpa_clusters()
tot = reads.sum()
cpm = reads / tot * 1e6
rows = []
for k in reads.columns:
    x, y = cpm[k], ncpm[k]
    f = float(y.sum() / x.sum())
    d = (y - f * x).abs()
    # nCPM is published to one decimal: a residual up to 0.05 is rounding
    rel = (d - 0.05).clip(lower=0) / y.where(y > 0)
    rows.append(dict(key=k, cell_type=meta.loc[k, "Cell type"], total_reads=int(tot[k]), factor=f,
                     max_abs_residual=float(d.max()), max_rel_residual_beyond_rounding=float(rel.max()),
                     zero_reads_nonzero_ncpm=int(((reads[k] == 0) & (y > 0)).sum()), genes_with_reads=int((x > 0).sum())))
r = pd.DataFrame(rows).set_index("key")
print("clusters:", len(r))
print("genes with zero reads and non-zero nCPM, all clusters:", int(r["zero_reads_nonzero_ncpm"].sum()))
print("largest relative residual of nCPM from factor*CPM beyond the 0.05 rounding, over all genes and clusters:", r["max_rel_residual_beyond_rounding"].max())
print("clusters where it exceeds 1e-3:", int((r["max_rel_residual_beyond_rounding"] > 1e-3).sum()))
print("factor = nCPM / CPM over the 19,580 published genes; quantiles:", r["factor"].quantile([0, .01, .05, .25, .5, .75, .95, .99, 1]).round(4).to_dict())
print("sum of nCPM per cluster / 1e6 equals the factor by construction")

# reproduce the factor: TMM against the gene-wise median profile
ref = cpm.median(axis=1)
def tmm(obs, ref, lt=0.3, st=0.3):
    ok = (obs > 0) & (ref > 0)
    M = np.log2(obs[ok] / ref[ok]); A = 0.5 * np.log2(obs[ok] * ref[ok])
    n = len(M); loL = int(np.floor(n * lt)) + 1; hiL = n + 1 - loL; loS = int(np.floor(n * st)) + 1; hiS = n + 1 - loS
    rM = M.rank(method="first"); rA = A.rank(method="first")
    keep = (rM >= loL) & (rM <= hiL) & (rA >= loS) & (rA <= hiS)
    return float(2 ** M[keep].mean()), int(keep.sum())
est = {k: tmm(cpm[k], ref) for k in cpm.columns}
r["tmm_vs_median_profile"] = [est[k][0] for k in r.index]
r["tmm_genes_kept"] = [est[k][1] for k in r.index]
# TMM scales the library size by the factor, so the normalised value is CPM / factor
r["implied_scalar"] = 1 / r["tmm_vs_median_profile"]
big = r["total_reads"] >= 1e6
lr = np.log(r["factor"]); le = np.log(r["implied_scalar"])
print("log factor against log(1/TMM vs gene-wise median profile): Pearson r all", round(float(np.corrcoef(lr, le)[0, 1]), 4),
      "; clusters with >=1e6 reads", round(float(np.corrcoef(lr[big], le[big])[0, 1]), 4),
      "; median ratio factor/implied", round(float(np.exp((lr - le).median())), 4),
      "; 5th-95th percentile of the ratio", np.exp((lr - le).quantile([.05, .95])).round(4).tolist())
r.to_csv(OUT + "/01_ncpm_factor_per_cluster.tsv", sep="\t")
print("factor by depth: Spearman(total reads, factor)", round(float(r[["total_reads", "factor"]].corr(method="spearman").iloc[0, 1]), 3))
for lo, hi in [(0, 1e5), (1e5, 1e6), (1e6, 1e7), (1e7, 1e10)]:
    s = r[(r.total_reads >= lo) & (r.total_reads < hi)]
    print(f"  clusters with reads in [{lo:.0e},{hi:.0e}): n={len(s)}, median factor {s.factor.median():.3f}, range {s.factor.min():.3f}-{s.factor.max():.3f}, median genes with reads {s.genes_with_reads.median():.0f}")
for a, (ty, cl) in PAIRS.items():
    for c in (cl or []):
        k = c[0] + " | " + c[1]
        print(a, k, {kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in r.loc[k].to_dict().items()})
