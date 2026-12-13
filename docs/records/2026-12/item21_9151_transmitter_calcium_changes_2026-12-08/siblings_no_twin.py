"""For each no-twin removal, list v2.1.1 reactions that share its main (non-currency) substrate and product names in
any compartment: the copies of the step that survive (P2, round 2; engineering; output siblings_no_twin.txt)."""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model, equation
d0, d1, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
n0, r0 = read_model(d0 / "Human-GEM.yml"); n1, r1 = read_model(d1 / "Human-GEM.yml")
sym = {}
for r in csv.DictReader(open(d1 / "genes.tsv"), delimiter="\t"): sym[r["genes"]] = r["geneSymbols"]
CUR = {"H+", "H2O", "O2", "NADPH", "NADP+", "NADH", "NAD+", "ATP", "ADP", "Pi", "FMN", "FMNH2", "FAD", "FADH2", "CO2", "H2O2", "UDP", "ubiquinone", "ubiquinol", "ferricytochrome C", "ferrocytochrome C", "GSH"}
def main_names(r, names): return frozenset(names.get(m, m) for m in r["metabolites"]) - CUR
def g(r):
    s = r.get("gene_reaction_rule", "")
    for k in set(re.findall(r"ENSG\d+", s)): s = s.replace(k, sym.get(k, k))
    return s or "(none)"
idx = {}
for rid, r in r1.items(): idx.setdefault(main_names(r, n1), []).append(rid)
lines = []
for row in csv.DictReader(open(out / "table_155.tsv"), delimiter="\t"):
    if row["twins"] != "none": continue
    sibs = idx.get(main_names(r0[row["id"]], n0), [])
    lines.append(f"{row['id']} (PR {row['prs']}): " + ("no surviving copy with the same main participants" if not sibs else " ; ".join(f"{s}: {equation(r1[s], n1)[:170]} | {g(r1[s])[:60]}" + ("" if s in r0 else " [NEW]") for s in sibs[:3])))
(out / "siblings_no_twin.txt").write_text("\n".join(lines) + "\n"); print("\n".join(lines))
