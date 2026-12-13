"""Second supplement (Fable pass S6, 8 December 2026): HPA genes whose GTEx row is found by Ensembl id and not by
symbol, over the whole HPA file. Usage: python recount_renamed.py <HPA zip> <GTEx gct.gz>. A count on the files."""
import sys
import pandas as pd
hpa = pd.read_csv(sys.argv[1], sep="\t")
g = pd.read_csv(sys.argv[2], sep="\t", skiprows=2)
brain = [c for c in g.columns if c.startswith("Brain_")]
g["ens"] = g.Name.str.split(".").str[0]; g["bmax"] = g[brain].max(axis=1)
gs, ge = g.groupby("Description").bmax.max(), g.groupby("ens").bmax.max()
t = hpa.groupby("Gene").agg(symbol=("Gene name", "first"), hmax=("TPM", "max"))
t["g_sym"], t["g_ens"] = t.symbol.map(gs), t.index.map(ge)
r = t[t.g_sym.isna() & t.g_ens.notna()]
print("HPA ids with no GTEx row under the HPA symbol and a GTEx row under the Ensembl id:", len(r), "| of these GTEx brain max >= 1:", int((r.g_ens >= 1).sum()),
      "| >= 10:", int((r.g_ens >= 10).sum()))
x = t[t.g_sym.notna() & t.g_ens.notna()]
print("HPA ids with a GTEx row under both keys:", len(x), "| the two rows' brain max differ:", int((x.g_sym != x.g_ens).sum()),
      "| and fall on different sides of 1:", int(((x.g_sym >= 1) != (x.g_ens >= 1)).sum()))
print(x[(x.g_sym >= 1) != (x.g_ens >= 1)].to_string())
print("HPA ids with a GTEx row under the symbol and none under the Ensembl id:", int((t.g_sym.notna() & t.g_ens.isna()).sum()))
