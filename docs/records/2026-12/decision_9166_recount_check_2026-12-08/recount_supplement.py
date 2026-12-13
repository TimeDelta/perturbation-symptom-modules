"""Supplement to recount.py (Fable pass S6, 8 December 2026): what the unmatched genes are, and how much of the
threshold disagreement a single shift of scale (the simplest common monotone transform) would remove.
Usage: python recount_supplement.py <HPA zip> <GTEx gct.gz>. Counts on the files, not on a built graph."""
import sys
import numpy as np
import pandas as pd
from scipy import stats

hpa = pd.read_csv(sys.argv[1], sep="\t")
g = pd.read_csv(sys.argv[2], sep="\t", skiprows=2)
brain = [c for c in g.columns if c.startswith("Brain_")]
g["ens"] = g.Name.str.split(".").str[0]
g["bmax"] = g[brain].max(axis=1)
gs, ge = g.groupby("Description").bmax.max(), g.groupby("ens").bmax.max()
t = hpa.groupby("Gene name").agg(ens=("Gene", "first"), n_ids=("Gene", "nunique"), hmax=("TPM", "max"), hmin=("TPM", "min"))
t["g_sym"], t["g_ens"] = t.index.map(gs), t.ens.map(ge)
b = t[(t.hmin >= 1) & ~(t.g_sym.fillna(-1) >= 1)]
print("all-11 set, per symbol:", len(b))
d = b[b.g_sym.isna()]
u = d[d.g_ens.isna()]
print("no GTEx row by either key:", len(u), "| Ensembl id >= ENSG00000250000 (ids minted late):", int((u.ens.str[4:].astype(int) >= 250000).sum()),
      "| HPA max quantiles 25,50,75 %:", [float(x) for x in np.quantile(u.hmax, [.25, .5, .75])])
print("   first 25 by HPA max:", [(s, r.ens, r.hmax) for s, r in u.sort_values("hmax", ascending=False).head(25).iterrows()])
f = d[d.g_ens.notna() & (d.g_ens < 1)]
ens_to_gsym = g.drop_duplicates("ens").set_index("ens").Description
print("15 renamed and still under 1:", [(s, ens_to_gsym[r.ens], r.hmin, r.hmax, round(r.g_ens, 3)) for s, r in f.iterrows()])
a = d[d.g_ens >= 1]
print("51 renamed and agreeing; first 12 by GTEx value:", [(s, ens_to_gsym[r.ens], r.hmax, round(r.g_ens, 1)) for s, r in a.sort_values("g_ens", ascending=False).head(12).iterrows()])
m = b[b.g_sym.notna()]
print("C set (1,051): symbols with several HPA ids:", list(m[m.n_ids > 1].index), "| GTEx max: ==0:", int((m.g_sym == 0).sum()), "<0.1:", int((m.g_sym < 0.1).sum()),
      "<0.5:", int((m.g_sym < 0.5).sum()), ">=0.5:", int((m.g_sym >= 0.5).sum()), "| HPA min at least 10x GTEx max:", int((m.hmin >= 10 * m.g_sym).sum()),
      "| HPA min >=5:", int((m.hmin >= 5).sum()), "HPA min >=10:", int((m.hmin >= 10).sum()))
print("   20 largest by HPA min:", [(s, r.hmin, r.hmax, round(r.g_sym, 3)) for s, r in m.sort_values("hmin", ascending=False).head(20).iterrows()])

# one row per Ensembl id on both sides
e = hpa.groupby("Gene").agg(hmax=("TPM", "max"), hmin=("TPM", "min"))
e["g"] = e.index.map(ge)
e = e[e.g.notna()]
n = len(e)
base = int(((e.hmax >= 1) != (e.g >= 1)).sum())
print(f"\nthreshold disagreement at 1 and 1: {base} of {n} ({100 * base / n:.1f}%)")
grid = np.round(np.concatenate([np.arange(0.1, 10.01, 0.1), np.arange(10.5, 30.1, 0.5)]), 2)
dis = [(int(((e.hmax >= c) != (e.g >= 1)).sum()), c) for c in grid]
best = min(dis)
print(f"HPA cut that best reproduces GTEx >= 1 (grid 0.1 to 30): {best[1]} TPM, disagreement {best[0]} ({100 * best[0] / n:.1f}%):",
      "HPA-only", int(((e.hmax >= best[1]) & (e.g < 1)).sum()), "GTEx-only", int(((e.hmax < best[1]) & (e.g >= 1)).sum()))
q = float((e.g < 1).mean())
cq = float(np.quantile(e.hmax, q))
print(f"quantile-matched HPA cut (the HPA value at GTEx's rank of 1 TPM, fraction below {q:.4f}): {cq:.2f} TPM; disagreement",
      int(((e.hmax >= cq) != (e.g >= 1)).sum()), "| HPA-only", int(((e.hmax >= cq) & (e.g < 1)).sum()), "GTEx-only", int(((e.hmax < cq) & (e.g >= 1)).sum()))
for c in (best[1], cq):
    print(f"   genes at >= {c:.2f} in all 11 HPA regions and under 1 in all 13 GTEx tissues: {int(((e.hmin >= c) & (e.g < 1)).sum())}")
# isotonic fit: the best single increasing curve from GTEx to HPA on the log1p scale, and what it leaves
from sklearn.isotonic import IsotonicRegression
x, y = np.log1p(e.g.to_numpy()), np.log1p(e.hmax.to_numpy())
fit = IsotonicRegression(out_of_bounds="clip").fit(x, y).predict(x)
res = y - fit
print(f"isotonic fit of log1p(HPA max) on log1p(GTEx max): R^2 {1 - res.var() / y.var():.4f}; residual SD {res.std():.3f} (in log1p units);"
      f" |residual| > log(2): {int((np.abs(res) > np.log(2)).sum())}; > log(5): {int((np.abs(res) > np.log(5)).sum())}; > log(10): {int((np.abs(res) > np.log(10)).sum())} of {n}")
print("isotonic curve at GTEx 0, 0.1, 0.5, 1, 5, 10, 100 TPM -> HPA TPM:", [round(float(np.expm1(v)), 2) for v in IsotonicRegression(out_of_bounds='clip').fit(x, y).predict(np.log1p([0, .1, .5, 1, 5, 10, 100]))])
# benchmark: the same fit between two tissues inside one source
gw = g.groupby("ens")[brain].max().reindex(e.index)
for a_, b_ in (("Brain_Cortex", "Brain_Cerebellum"), ("Brain_Hypothalamus", "Brain_Spinal_cord_cervical_c-1")):
    xa, yb = np.log1p(gw[a_].to_numpy()), np.log1p(gw[b_].to_numpy())
    r2 = yb - IsotonicRegression(out_of_bounds="clip").fit(xa, yb).predict(xa)
    print(f"   benchmark inside GTEx, {b_} on {a_}: R^2 {1 - r2.var() / yb.var():.4f}; residual SD {r2.std():.3f}; |residual| > log(10): {int((np.abs(r2) > np.log(10)).sum())};"
          f" threshold disagreement at 1: {int(((gw[a_] >= 1) != (gw[b_] >= 1)).sum())}")
hw = hpa.pivot_table(index="Gene", columns="Brain region", values="TPM", aggfunc="max").reindex(e.index)
xa, yb = np.log1p(hw["cerebral cortex"].to_numpy()), np.log1p(hw["cerebellum"].to_numpy())
r2 = yb - IsotonicRegression(out_of_bounds="clip").fit(xa, yb).predict(xa)
print(f"   benchmark inside HPA, cerebellum on cerebral cortex: R^2 {1 - r2.var() / yb.var():.4f}; residual SD {r2.std():.3f}; |residual| > log(10): {int((np.abs(r2) > np.log(10)).sum())};"
      f" threshold disagreement at 1: {int(((hw['cerebral cortex'] >= 1) != (hw['cerebellum'] >= 1)).sum())}")
xa, yb = np.log1p(gw["Brain_Hypothalamus"].to_numpy()), np.log1p(hw["hypothalamus"].to_numpy())
r2 = yb - IsotonicRegression(out_of_bounds="clip").fit(xa, yb).predict(xa)
print(f"   across sources, same region, HPA hypothalamus on GTEx Brain_Hypothalamus: R^2 {1 - r2.var() / yb.var():.4f}; residual SD {r2.std():.3f}; |residual| > log(10): {int((np.abs(r2) > np.log(10)).sum())};"
      f" threshold disagreement at 1: {int(((gw['Brain_Hypothalamus'] >= 1) != (hw['hypothalamus'] >= 1)).sum())}; Spearman {stats.spearmanr(xa, yb).statistic:.4f}")
