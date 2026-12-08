"""Independent recount of the figures in decision row 9.166's justification (Fable pass S6, 8 December 2026).

Reads the two pinned files only; writes nothing but its standard output. Usage:
    python recount.py <rna_brain_region_hpa.tsv.zip> <GTEx gene_median_tpm.gct.gz>
Every count states its matching rule. This is a count on the files, not on a built graph.
"""
import hashlib, os, sys
import numpy as np
import pandas as pd
from scipy import stats

hpa_path, gtex_path = sys.argv[1], sys.argv[2]
for p in (hpa_path, gtex_path):
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    print(f"FILE {os.path.basename(p)} bytes {os.path.getsize(p)} sha256 {h}")

T = 1.0
hpa = pd.read_csv(hpa_path, sep="\t")
print("HPA columns", list(hpa.columns), "rows", len(hpa))
regions = sorted(hpa["Brain region"].unique())
print("HPA regions", len(regions), regions)
print("HPA distinct Ensembl ids", hpa["Gene"].nunique(), "distinct symbols", hpa["Gene name"].nunique(),
      "rows with missing symbol", int(hpa["Gene name"].isna().sum()), "rows with missing TPM", int(hpa["TPM"].isna().sum()))
sym_per_ens = hpa.groupby("Gene")["Gene name"].nunique()
ens_per_sym = hpa.groupby("Gene name")["Gene"].nunique()
print("Ensembl ids with >1 symbol", int((sym_per_ens > 1).sum()), "| symbols on >1 Ensembl id:", dict(ens_per_sym[ens_per_sym > 1]))
for s in ens_per_sym[ens_per_sym > 1].index:
    print("   duplicated symbol", s, hpa[hpa["Gene name"] == s].groupby("Gene")["TPM"].agg(["min", "max", "count"]).to_dict("index"))
reg_per_ens = hpa.groupby("Gene")["Brain region"].nunique()
print("regions per Ensembl id: ", dict(reg_per_ens.value_counts()))

g = pd.read_csv(gtex_path, sep="\t", skiprows=2)
brain = [c for c in g.columns if c.startswith("Brain_")]
print("GTEx rows", len(g), "brain tissues", len(brain), "all tissues", len(g.columns) - 2)
g["ens"] = g["Name"].str.split(".").str[0]
g["bmax"] = g[brain].max(axis=1)
g["bmean"] = g[brain].mean(axis=1)
print("GTEx distinct Ensembl ids (version removed)", g.ens.nunique(), "distinct symbols", g.Description.nunique(),
      "symbols on >1 row", int((g.Description.value_counts() > 1).sum()), "ids on >1 row", int((g.ens.value_counts() > 1).sum()))
gs_max = g.groupby("Description")["bmax"].max()      # a symbol with several GTEx rows takes its largest brain median
gs_n = g.groupby("Description")["bmax"].size()
ge_max = g.groupby("ens")["bmax"].max()


def split(unit):
    """unit 'ens': one HPA gene per Ensembl id (the build's reader and the 7 December count).
    unit 'sym': one HPA gene per symbol, regions of same-symbol ids pooled (the 8 December Opus count)."""
    key = "Gene" if unit == "ens" else "Gene name"
    t = hpa.groupby(key).agg(ens=("Gene", "first"), symbol=("Gene name", "first"), hmax=("TPM", "max"), hmin=("TPM", "min"),
                             hmean=("TPM", "mean"), nreg=("Brain region", "nunique"), nrow=("TPM", "size"))
    t["g_sym"] = t.symbol.map(gs_max)
    t["g_ens"] = t.ens.map(ge_max)
    t["g_sym_rows"] = t.symbol.map(gs_n).fillna(0).astype(int)
    return t


for unit in ("ens", "sym"):
    t = split(unit)
    print(f"\n===== HPA genes counted per {'Ensembl id' if unit == 'ens' else 'symbol'}: {len(t)} =====")
    print("HPA >=1 TPM in some region:", int((t.hmax >= T).sum()))
    absent = t.g_sym.isna()
    notexp = ~(t.g_sym.fillna(-1) >= T)
    print("not brain-expressed on GTEx by SYMBOL (under 1 in all 13, or no row):", int(notexp.sum()), "| no GTEx row under the symbol:", int(absent.sum()))
    on = notexp & (t.hmax >= T)
    print("A. turned brain-expressed by the region rule (TPM), symbol match:", int(on.sum()))
    all11 = on & (t.nreg == len(regions)) & (t.hmin >= T)
    print("B. of A, >=1 in all 11 HPA regions:", int(all11.sum()), "| of A with fewer than 11 regions:", int((on & (t.nreg < len(regions))).sum()))
    b_under = all11 & ~absent
    b_abs = all11 & absent
    print("C. of B, GTEx row(s) under the symbol and under 1 in all 13 brain tissues:", int(b_under.sum()),
          "| of these with >1 GTEx row under the symbol:", int((b_under & (t.g_sym_rows > 1)).sum()))
    print("D. of B, no GTEx row under the HPA symbol:", int(b_abs.sum()))
    d_ens = b_abs & t.g_ens.notna()
    d_ens_on = d_ens & (t.g_ens >= T)
    print("E. of D, GTEx row under the Ensembl id:", int(d_ens.sum()), "| at >=1 in a GTEx brain tissue (renamed, agree):", int(d_ens_on.sum()),
          "| under 1 in all 13:", int((d_ens & (t.g_ens < T)).sum()), "| no GTEx row by either key:", int((b_abs & t.g_ens.isna()).sum()))
    # the Ensembl match applied to the 1,051 side
    c_ens = b_under & t.g_ens.notna()
    print("F. of C, GTEx row under the HPA Ensembl id too:", int(c_ens.sum()), "| of these at >=1 under the Ensembl id:", int((c_ens & (t.g_ens >= T)).sum()),
          "| under 1:", int((c_ens & (t.g_ens < T)).sum()), "| C with no GTEx row under the Ensembl id:", int((b_under & t.g_ens.isna()).sum()))
    if int((c_ens & (t.g_ens >= T)).sum()):
        print(t[c_ens & (t.g_ens >= T)][["ens", "symbol", "hmin", "hmax", "g_sym", "g_ens"]].to_string())
    # same split for the whole of A
    a_abs = on & absent
    print("G. of A, no GTEx row under symbol:", int(a_abs.sum()), "| of these at >=1 under Ensembl id:", int((a_abs & (t.g_ens >= T)).sum()),
          "| under 1 under Ensembl id:", int((a_abs & (t.g_ens < T)).sum()), "| no row by either key:", int((a_abs & t.g_ens.isna()).sum()))
    # alternative matchings for A and B
    for name, v in (("Ensembl id only", t.g_ens), ("Ensembl id, else symbol (the build's order for a node with an id)", t.g_ens.where(t.g_ens.notna(), t.g_sym)),
                    ("symbol, else Ensembl id", t.g_sym.where(t.g_sym.notna(), t.g_ens))):
        ne = ~(v.fillna(-1) >= T)
        o = ne & (t.hmax >= T)
        a11 = o & (t.nreg == len(regions)) & (t.hmin >= T)
        print(f"H. match by {name}: not expressed on GTEx {int(ne.sum())} (no row {int(v.isna().sum())}); turned on {int(o.sum())}; all 11 regions {int(a11.sum())};"
              f" of those under 1 in all 13 GTEx {int((a11 & v.notna()).sum())}, no GTEx row {int((a11 & v.isna()).sum())}")
    if unit == "ens":
        tens = t
    else:
        tsym = t

# the gene behind 2,833 against 2,834
print("\n===== the one-gene difference =====")
on_e = tens[(~(tens.g_sym.fillna(-1) >= T)) & (tens.hmax >= T)]
on_s = tsym[(~(tsym.g_sym.fillna(-1) >= T)) & (tsym.hmax >= T)]
print("per-id turned on", len(on_e), "distinct symbols among them", on_e.symbol.nunique(), "| per-symbol turned on", len(on_s))
dup = on_e[on_e.symbol.duplicated(keep=False)]
print(dup[["symbol", "hmin", "hmax", "nreg", "g_sym", "g_ens"]].to_string())
print("symbols in per-id set but not per-symbol set:", sorted(set(on_e.symbol) - set(on_s.index)), "| reverse:", sorted(set(on_s.index) - set(on_e.symbol)))

# examples
print("\n===== examples =====")
for s in ("NANOG", "SHOX", "BLTP2", "KIAA0100", "SLC6A4", "SLC6A2"):
    h = hpa[hpa["Gene name"] == s]
    rows = g[g.Description == s]
    if len(h):
        e = h.Gene.iloc[0]
        top = h.loc[h.TPM.idxmax()]
        by_e = g[g.ens == e]
        print(f"{s}: HPA id {e}, regions {len(h)}, TPM min {h.TPM.min():.2f} max {h.TPM.max():.2f} ({top['Brain region']}); regions>=1: {int((h.TPM >= T).sum())}"
              f" | GTEx rows by symbol {len(rows)}: brain max {[round(x, 3) for x in rows.bmax]} | GTEx by Ensembl id: {[(r.Description, round(r.bmax, 3)) for r in by_e.itertuples()]}")
    else:
        print(f"{s}: no HPA row; GTEx rows by symbol {[(r.Name, round(r.bmax, 3)) for r in rows.itertuples()]}")
for s in ("SLC6A4", "SLC6A2", "NANOG", "SHOX"):
    v = float(gs_max.get(s, np.nan))
    print(f"   log1p(GTEx brain max) {s}: log1p({v:.4f}) = {np.log1p(v):.4f}")

# rank correlation over genes both sources hold (matched by Ensembl id, one row per id on both sides)
print("\n===== rank agreement over the genes both files hold (Ensembl-id match) =====")
both = tens[tens.g_ens.notna()].copy()
gm = g.groupby("ens")["bmean"].max()
both["g_mean"] = both.ens.map(gm)
print("genes in both by Ensembl id:", len(both), "of", len(tens), "| by symbol:", int(tens.g_sym.notna().sum()))
def corr(a, b, label):
    rho, p = stats.spearmanr(a, b)
    tau = stats.kendalltau(a, b).statistic
    print(f"{label}: n {len(a)}  Spearman rho {rho:.4f}  Kendall tau-b {tau:.4f}  Pearson of log1p {np.corrcoef(np.log1p(a), np.log1p(b))[0, 1]:.4f}")
corr(both.hmax, both.g_ens, "max over regions (HPA) v max over brain tissues (GTEx), all genes in both")
corr(both.hmean, both.g_mean, "mean over regions v mean over brain tissues, all genes in both")
e1 = both[(both.hmax >= T) | (both.g_ens >= T)]
corr(e1.hmax, e1.g_ens, "max v max, genes at >=1 in either source")
e2 = both[(both.hmax >= T) & (both.g_ens >= T)]
corr(e2.hmax, e2.g_ens, "max v max, genes at >=1 in both sources")
bs = tens[tens.g_sym.notna()]
corr(bs.hmax, bs.g_sym, "max v max, symbol match (symbol with several GTEx rows takes its largest)")
# 2x2 at the threshold
print("2x2 at 1 TPM, Ensembl-id match (HPA some region >=1 x GTEx some brain tissue >=1):")
print(pd.crosstab(both.hmax >= T, both.g_ens >= T, rownames=["HPA>=1"], colnames=["GTEx>=1"]).to_string())
# how far from one monotone curve: the spread of log ratios
lr = np.log10((both.hmax + 0.1) / (both.g_ens + 0.1))
print("log10((HPA max+0.1)/(GTEx max+0.1)): quantiles 1,5,25,50,75,95,99 %:", [round(float(x), 2) for x in np.quantile(lr, [.01, .05, .25, .5, .75, .95, .99])])
print("genes whose two values differ more than 10-fold (pseudo-count 0.1):", int((lr.abs() > 1).sum()), "of", len(lr), "| HPA higher:", int((lr > 1).sum()), "| GTEx higher:", int((lr < -1).sum()))
# the all-11 disagreements placed on the common ranking
d = both[(both.hmin >= T) & (both.nreg == len(regions)) & (both.g_ens < T)]
print("genes at >=1 in all 11 HPA regions and under 1 in all 13 GTEx brain tissues, Ensembl-id match:", len(d),
      "| HPA min-over-regions quantiles 25,50,75,95 %:", [round(float(x), 2) for x in np.quantile(d.hmin, [.25, .5, .75, .95])],
      "| GTEx max quantiles 25,50,75,95 %:", [round(float(x), 3) for x in np.quantile(d.g_ens, [.25, .5, .75, .95])],
      "| GTEx max exactly 0:", int((d.g_ens == 0).sum()), "| HPA max >=10:", int((d.hmax >= 10).sum()))
rev = both[(both.g_ens >= T) & (both.hmax < T)]
print("the reverse: >=1 in a GTEx brain tissue and under 1 in every HPA region:", len(rev), "| at >=1 in all 13 GTEx brain tissues and under 1 in every HPA region:",
      int(((g.groupby('ens')[brain].max().min(axis=1).reindex(rev.ens).values >= T)).sum()))
# regional correspondence: the HPA regions GTEx also samples, tissue by tissue
pairs = {"amygdala": ["Brain_Amygdala"], "hippocampal formation": ["Brain_Hippocampus"], "hypothalamus": ["Brain_Hypothalamus"],
         "cerebellum": ["Brain_Cerebellum", "Brain_Cerebellar_Hemisphere"], "spinal cord": ["Brain_Spinal_cord_cervical_c-1"]}
wide = hpa.pivot_table(index="Gene", columns="Brain region", values="TPM", aggfunc="max")
gw = g.groupby("ens")[brain].max()
common = wide.index.intersection(gw.index)
for r, cols in pairs.items():
    if r in wide.columns:
        for c in cols:
            rho = stats.spearmanr(wide.loc[common, r], gw.loc[common, c]).statistic
            print(f"   same-region Spearman, HPA {r} v GTEx {c}: {rho:.4f} (n {len(common)})")
# within-source benchmark: two GTEx brain tissues, two HPA regions
print("   within GTEx, Brain_Cortex v Brain_Frontal_Cortex_BA9:", round(stats.spearmanr(gw.loc[common, 'Brain_Cortex'], gw.loc[common, 'Brain_Frontal_Cortex_BA9']).statistic, 4),
      "| Brain_Cortex v Brain_Cerebellum:", round(stats.spearmanr(gw.loc[common, 'Brain_Cortex'], gw.loc[common, 'Brain_Cerebellum']).statistic, 4))
if {"cerebral cortex", "cerebellum"} <= set(wide.columns):
    print("   within HPA, cerebral cortex v cerebellum:", round(stats.spearmanr(wide.loc[common, 'cerebral cortex'], wide.loc[common, 'cerebellum']).statistic, 4))
