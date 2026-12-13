"""Added 8 December 2026 while applying the check's findings 3, 4 and 5 to the record.

Spearman's rho over every pair of brain tissues inside GTEx, every pair of regions inside HPA and every pair of an HPA
region with a GTEx brain tissue, on the genes both files hold by Ensembl id (one row per id on each side, the larger
value where an id has two GTEx rows, as recount.py does). Then the GTEx rows of the genes named in findings 4 and 5.

Usage: python -I recount_pairs.py HPA.tsv.zip GTEX.gct.gz
"""
import itertools
import sys

import pandas as pd

hpa = pd.read_csv(sys.argv[1], sep="\t")
g = pd.read_csv(sys.argv[2], sep="\t", skiprows=2)
brain = [c for c in g.columns if c.startswith("Brain_")]
g["ens"] = g["Name"].str.split(".").str[0]
wide = hpa.pivot_table(index="Gene", columns="Brain region", values="TPM", aggfunc="max")
gw = g.groupby("ens")[brain].max()
common = wide.index.intersection(gw.index)
print("genes in both by Ensembl id:", len(common), "| HPA regions", wide.shape[1], "| GTEx brain tissues", len(brain))
hr = wide.loc[common].rank()          # average ranks; Spearman's rho is Pearson's r on them
gr = gw.loc[common].rank()


def report(label, pairs, left, right):
    rows = sorted((left[a].corr(right[b]), a, b) for a, b in pairs)
    print(f"{label}: {len(rows)} pairs, rho {rows[0][0]:.4f} to {rows[-1][0]:.4f}")
    for rho, a, b in rows[:3]:
        print(f"   lowest  {rho:.4f}  {a} v {b}")
    for rho, a, b in rows[-3:]:
        print(f"   highest {rho:.4f}  {a} v {b}")
    return rows


inside_gtex = report("inside GTEx", list(itertools.combinations(brain, 2)), gr, gr)
inside_hpa = report("inside HPA", list(itertools.combinations(wide.columns, 2)), hr, hr)
across = report("across the sources", list(itertools.product(wide.columns, brain)), hr, gr)
print("largest across the sources minus smallest inside GTEx:", round(across[-1][0] - inside_gtex[0][0], 4),
      "| minus smallest inside HPA:", round(across[-1][0] - inside_hpa[0][0], 4))
cereb = {"Brain_Cerebellum", "Brain_Cerebellar_Hemisphere"}
rest = [r for r in inside_gtex if not ({r[1], r[2]} & cereb)]
mixed = [r for r in inside_gtex if len({r[1], r[2]} & cereb) == 1]
print(f"inside GTEx, neither tissue cerebellar: {len(rest)} pairs, {rest[0][0]:.4f} to {rest[-1][0]:.4f}",
      f"| one of the two cerebellar: {len(mixed)} pairs, {mixed[0][0]:.4f} to {mixed[-1][0]:.4f}")
print("inside GTEx pairs under 0.90:", [(round(r, 4), a, b) for r, a, b in inside_gtex if r < 0.90])

print("\nfindings 4 and 5: the GTEx rows of the named genes, by HPA symbol and by HPA Ensembl id")
g["bmax"] = g[brain].max(axis=1)
sym_of = hpa.drop_duplicates("Gene").set_index("Gene")["Gene name"]
hmin, hmax = wide.min(axis=1), wide.max(axis=1)
for s in ("NANOG", "SHOX", "AQP7B", "CPHXL2", "XNDC1N", "GATD3"):
    for e in sym_of[sym_of == s].index:
        by_sym = [(n, round(v, 3)) for n, v in zip(g.loc[g.Description == s, "Name"], g.loc[g.Description == s, "bmax"])]
        by_ens = [(n, d, round(v, 3)) for n, d, v in zip(g.loc[g.ens == e, "Name"], g.loc[g.ens == e, "Description"], g.loc[g.ens == e, "bmax"])]
        print(f"   {s} {e} HPA {hmin[e]} to {hmax[e]} | GTEx rows under the symbol: {by_sym} | under the id: {by_ens}")
unnamed = g[g.Description == g.ens]
print("GTEx rows whose Description is the Ensembl id itself:", len(unnamed))
