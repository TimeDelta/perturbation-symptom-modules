"""Step 6: the ten matched pairs as the earlier pass compared them: HPA's type value (nCPM, pinned type table) against
the atlas cluster's counts per million (all 59,480 rows in the denominator, as siletti_cluster_classes.py forms it).
(a) within a pair: is the relation a scalar, a curve, or neither; (b) is the scalar shared across pairs;
(c) do residuals follow gene classes (mitochondrial, ribosomal, gene span, transcript length, ambient markers)."""
from common import *
from sklearn.isotonic import IsotonicRegression
import h5py
t, w, sym = load_hpa_types()
reads, ncpm, meta, _ = load_hpa_clusters()
fac = pd.read_csv(OUT + "/01_ncpm_factor_per_cluster.tsv", sep="\t", index_col=0)
mean, rows, ncell = load_atlas()
allsum = mean.sum(axis=0)
tab = pd.DataFrame(mean.values, index=rows.ensembl.values, columns=mean.columns)
tab = tab[~tab.index.duplicated(keep="first")].loc[w.index]
cpm_all = tab / allsum * 1e6            # the repository's atlas counts per million
cpm_pc = tab / tab.sum() * 1e6          # the same over HPA's 19,580 genes only
# gene annotation from the CELLxGENE file's var table (span = End - Start, feature_length)
with h5py.File(ROOT + "/data/raw/siletti_cellxgene/supercluster_splatter.h5ad", "r") as h:
    v = h["var"]
    def col(n):
        x = v[n]
        if isinstance(x, h5py.Group):
            cats = x["categories"][:].astype(str); return cats[x["codes"][:]]
        return x[:]
    ann = pd.DataFrame({"start": col("Start"), "end": col("End"), "length": col("feature_length"), "chrom": col("Chromosome")}, index=[i.decode() if isinstance(i, bytes) else i for i in v["_index"][:]])
ann = ann[~ann.index.duplicated()]
for c in ("start", "end", "length"):
    ann[c] = pd.to_numeric(pd.Series(ann[c]).astype(str), errors="coerce").values
ann["span"] = ann["end"] - ann["start"]
ann = ann.reindex(w.index)
print("genes with a span in the annotation:", int(ann.span.notna().sum()), "of", len(w))
name = sym.reindex(w.index)
is_mt = name.str.startswith("MT-").fillna(False)
is_ribo = name.str.match(r"^RP[LS]\d").fillna(False)
AMBIENT = ["MBP", "PLP1", "MOBP", "TTR", "SNAP25", "GFAP", "AQP4", "RELN", "CADPS2", "HBB", "HBA1", "HBA2"]
res = []
resid_all = {}
for a, (ty, cl) in PAIRS.items():
    x, y = cpm_all[a], w[ty]
    both = (x > 0) & (y > 0)
    sp_all = x.corr(y, method="spearman"); sp_both = x[both].corr(y[both], method="spearman")
    well = (x >= 20) & (y >= 20)
    s = float(np.exp(np.median(np.log(y[well] / x[well]))))
    r = np.log2(y[both] / (s * x[both]))
    resid_all[a] = r
    # curve against scalar: isotonic fit of log y on log x, on genes with both > 0; 5-fold out-of-sample
    lx, ly = np.log2(x[both]).to_numpy(), np.log2(y[both]).to_numpy()
    idx = np.arange(len(lx)); rng = np.random.default_rng(1); rng.shuffle(idx); folds = np.array_split(idx, 5)
    e_iso, e_lin = [], []
    for f in folds:
        tr = np.setdiff1d(idx, f)
        iso = IsotonicRegression(out_of_bounds="clip").fit(lx[tr], ly[tr])
        e_iso.append(ly[f] - iso.predict(lx[f])); e_lin.append(ly[f] - (lx[f] + np.median(ly[tr] - lx[tr])))
    e_iso, e_lin = np.concatenate(e_iso), np.concatenate(e_lin)
    # slope of the ratio across level: median residual by decile of x among well-measured genes
    q = pd.qcut(x[well], 5, labels=False)
    drift = r.reindex(x[well].index).groupby(q).median().round(3).tolist()
    predicted = np.nan
    if cl and len(cl) == 1:
        predicted = fac.loc[cl[0][0] + " | " + cl[0][1], "factor"] / float(tab[a].sum() / allsum[a])
    rw = r.reindex(x[well].index)
    line = dict(atlas=a, hpa_type=ty, spearman_all=round(sp_all, 4), spearman_both_nonzero=round(sp_both, 4), n_well=int(well.sum()), scalar=round(s, 4),
                scalar_predicted_if_same_nuclei=round(predicted, 4), mad_log2_resid_well=round(float((rw - rw.median()).abs().median()), 3),
                share_well_beyond_2fold=round(float((rw.abs() >= 1).mean()), 4), share_well_beyond_1p25fold=round(float((rw.abs() >= np.log2(1.25)).mean()), 4),
                rmse_scalar_cv=round(float(np.sqrt((e_lin ** 2).mean())), 3), rmse_isotonic_cv=round(float(np.sqrt((e_iso ** 2).mean())), 3),
                median_resid_by_quintile_of_level=drift,
                mt_median_resid=round(float(r[is_mt.reindex(r.index)].median()), 2), n_mt=int(is_mt.reindex(r.index).sum()),
                ribo_median_resid=round(float(r[is_ribo.reindex(r.index)].median()), 2), n_ribo=int(is_ribo.reindex(r.index).sum()),
                spearman_resid_span=round(float(rw.corr(np.log(ann.span.reindex(rw.index)), method="spearman")), 3),
                spearman_resid_length=round(float(rw.corr(np.log(ann.length.reindex(rw.index)), method="spearman")), 3),
                genes_hpa_ge1_atlas_zero=int(((y >= 1) & (x == 0)).sum()), genes_atlas_ge1_hpa_zero=int(((x * s >= 1) & (y == 0)).sum()))
    for g in AMBIENT:
        e = name[name == g].index
        if len(e) and e[0] in r.index:
            line["r_" + g] = round(float(r[e[0]]), 2)
    res.append(line)
o = pd.DataFrame(res); o.to_csv(OUT + "/04_pairs.tsv", sep="\t", index=False)
pd.set_option("display.width", 300, "display.max_columns", 60); print(o.T.to_string())
print("\nscalar across pairs: min", o.scalar.min(), "max", o.scalar.max(), "; max/min", round(o.scalar.max() / o.scalar.min(), 3))
print("leave-one-pair-out: error of the scalar fitted on the other nine pairs (geometric mean), as a ratio:")
ls = np.log(o.scalar.to_numpy())
for i, a in enumerate(o.atlas):
    print("  ", a, round(float(np.exp(np.delete(ls, i).mean() - ls[i])), 3))
# are residuals of different pairs correlated gene by gene (a gene-specific term shared across pairs)?
R = pd.DataFrame(resid_all)
print("\ncorrelation of log2 residuals between pairs (Spearman), genes with both > 0 in both pairs:"); print(R.corr(method="spearman").round(2).to_string())
R.to_parquet(OUT + "/04_residuals.parquet")
