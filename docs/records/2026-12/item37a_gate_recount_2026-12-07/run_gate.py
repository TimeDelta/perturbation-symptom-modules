import sys
from pathlib import Path
from mechanistic_pathway_learning.graph import build_physiology_graph as b
gtex = Path(sys.argv[1]); hpa = Path(sys.argv[2])
genes = ["GABRR1","GABRR2","GABRR3","KCNK16","KCNK17","KCNK18","TRPA1"]
reactions = {"RCT_975449": {"GABRR1","GABRR2","GABRR3"}, "RCT_1299338": {"KCNK18"}, "RCT_1299359": {"KCNK16","KCNK17"}, "RCT_9701055": {"TRPA1"}}
print("module file:", b.__file__)
print("BRAIN_EXPRESSION_MINIMUM_TPM", b.BRAIN_EXPRESSION_MINIMUM_TPM, "HPA default column", b.HPA_BRAIN_REGION_THRESHOLD_COLUMN)
g = b.load_brain_expression(gtex)
gtex_only = set(g.loc[g.brain_median_tpm_max >= b.BRAIN_EXPRESSION_MINIMUM_TPM, "gene_symbol"])
print("GTEx-only set size", len(gtex_only), "; seven genes in it:", sorted(set(genes) & gtex_only))
for r, cs in reactions.items():
    print(f"  pre-37b (GTEx only) {r}: catalysts in set {sorted(cs & gtex_only)} -> {'kept' if cs & gtex_only else 'would be removed if gated'}")
for column in b.HPA_BRAIN_REGION_VALUE_COLUMNS:
    tables = b.load_expression_tables(gtex, hpa, column, None, None, None, None)
    s = b.brain_expressed_symbols(tables, b.BRAIN_EXPRESSION_MINIMUM_TPM)
    h = tables.hpa_brain_region
    vals = {x: h.loc[h.gene_symbol == x, "hpa_brain_region_max"].tolist() for x in genes}
    print(f"column {column}: set size {len(s)}; HPA max {vals}; seven genes in set: {sorted(set(genes) & s)}")
    for r, cs in reactions.items():
        print(f"  {r}: catalysts in set {sorted(cs & s)} -> {'kept' if cs & s else 'would be removed if gated'}")
