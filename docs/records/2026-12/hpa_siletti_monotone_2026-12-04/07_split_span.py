"""Step 10: does the difference between HPA's 11 Purkinje nuclei (H) and the other 31 of cluster 314 (R) follow gene
span, as a different nuclear to cytoplasmic share would? Span and transcript length from the CELLxGENE var table."""
from common import *
d = pd.read_csv(OUT + "/03_purkinje_H_vs_R_genes.tsv", sep="\t", index_col=0)
with h5py.File(ROOT + "/data/raw/siletti_cellxgene/supercluster_splatter.h5ad", "r") as h:
    v = h["var"]; idx = [i.decode() for i in v["_index"][:]]
    def col(n):
        x = v[n]
        if isinstance(x, h5py.Group):
            return x["categories"][:].astype(str)[x["codes"][:]]
        return x[:]
    ann = pd.DataFrame({"start": pd.to_numeric(pd.Series(col("Start")).astype(str), errors="coerce").values,
                        "end": pd.to_numeric(pd.Series(col("End")).astype(str), errors="coerce").values,
                        "length": pd.to_numeric(pd.Series(col("feature_length")).astype(str), errors="coerce").values}, index=idx)
ann = ann[~ann.index.duplicated()]; ann["span"] = ann.end - ann.start
d = d.join(ann)
print("genes:", len(d), "; Spearman of log2(H/R) with gene span:", round(float(d.log2_H_over_R.corr(d.span, method="spearman")), 3), "; with transcript length:", round(float(d.log2_H_over_R.corr(d.length, method="spearman")), 3))
q = pd.qcut(d.span, 5)
print(d.groupby(q, observed=True).log2_H_over_R.median().round(3).to_string())
mt = d.gene.str.startswith("MT-"); ribo = d.gene.str.match(r"^RP[LS]\d")
print("median log2(H/R): mitochondrial", round(float(d.log2_H_over_R[mt].median()), 2), "n", int(mt.sum()), "; ribosomal protein", round(float(d.log2_H_over_R[ribo].median()), 2), "n", int(ribo.sum()))
