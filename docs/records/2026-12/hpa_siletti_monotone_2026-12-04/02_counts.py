"""Step 4: the atlas aggregate against HPA's per-cluster read counts, as counts. Are the two the same UMI counts, is
an HPA cluster a subset of the nuclei of its atlas cluster (then its read count never exceeds the atlas total for any
gene), and how do the gene identifiers line up?"""
from common import *
reads, ncpm, meta, sym = load_hpa_clusters()
mean, rows, ncell = load_atlas()
print("atlas rows:", len(rows), "; distinct Ensembl ids:", rows.ensembl.nunique(), "; valid rows:", int(rows.valid.sum()))
dup = rows.ensembl.duplicated(keep=False)
print("atlas rows whose Ensembl id occurs more than once:", int(dup.sum()))
hp = set(reads.index)
print("HPA genes:", len(hp), "; found in the atlas by Ensembl id:", len(hp & set(rows.ensembl)), "; not found:", len(hp - set(rows.ensembl)))
missing = sorted(hp - set(rows.ensembl))
bysym = rows.set_index("symbol")
found_by_symbol = [g for g in missing if sym[g] in bysym.index]
print("of the HPA genes not found by id, found by symbol:", len(found_by_symbol))
tot_reads_missing = reads.loc[missing].sum().sum() / reads.sum().sum()
print("share of all HPA reads on genes absent from the atlas by id:", f"{tot_reads_missing:.2e}")
# symbol agreement where the id matches
r2 = rows.drop_duplicates("ensembl").set_index("ensembl")
common = sorted(hp & set(r2.index))
agree = (r2.loc[common, "symbol"].values == sym.loc[common].values).mean()
print("ids in both:", len(common), "; same symbol:", round(float(agree), 4))
tab = pd.DataFrame(mean.values, index=rows.ensembl.values, columns=mean.columns)
tab = tab[~tab.index.duplicated(keep="first")].loc[common]
allsum = pd.Series(mean.values.sum(axis=0), index=mean.columns)
print("\nper pair: atlas total UMI over all 59,480 rows, share of it on HPA's genes, MALAT1 and MT- shares")
mal = rows.symbol.eq("MALAT1").values; mt = rows.symbol.str.startswith("MT-").values
out = []
for a, (ty, cl) in PAIRS.items():
    tA = tab[a] * ncell[a]
    frac_int = float(np.abs(tA - tA.round()).max())
    line = dict(atlas=a, n_atlas=int(ncell[a]), umi_all=float(allsum[a] * ncell[a]), share_on_hpa_genes=float(tab[a].sum() / allsum[a]),
                malat1_share=float(mean.loc[mal, a].sum() / allsum[a]), mt_share=float(mean.loc[mt, a].sum() / allsum[a]), max_dist_from_integer=frac_int)
    if cl:
        h = sum(reads[c[0] + " | " + c[1]] for c in cl).loc[common]
        line.update(hpa_clusters="+".join(c[0].split(",")[0] + " " + c[1] for c in cl), hpa_reads=int(h.sum()), atlas_umi_on_hpa_genes=float(tA.sum()),
                    genes_hpa_exceeds_atlas=int((h > tA.round() ).sum()), reads_in_excess=float((h - tA).clip(lower=0).sum()),
                    genes_equal=int((h == tA.round()).sum()), genes_hpa_gt0=int((h > 0).sum()))
    out.append(line)
o = pd.DataFrame(out); o.to_csv(OUT + "/02_counts_per_pair.tsv", sep="\t", index=False)
pd.set_option("display.width", 250); print(o.to_string())
