"""List the reactions of each release that involve a metabolite whose name contains a given string (P2; engineering).
Usage: PYTHONPATH=. python find_by_metabolite.py <v2.0.1 dir> <v2.1.1 dir> <substring> [exact]"""
import sys, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model, equation
sym = {}
for d in sys.argv[1:3]:
    for r in csv.DictReader(open(Path(d) / "genes.tsv"), delimiter="\t"): sym[r["genes"]] = r["geneSymbols"]
def g(r):
    s = r.get("gene_reaction_rule", "")
    for k in set(__import__("re").findall(r"ENSG\d+", s)): s = s.replace(k, sym.get(k, k))
    return s or "(none)"
exact = len(sys.argv) > 4
res = []
for d in sys.argv[1:3]:
    names, rx = read_model(Path(d) / "Human-GEM.yml")
    res.append({rid: (equation(r, names), g(r)) for rid, r in rx.items() if any(((names.get(m, "") == sys.argv[3]) if exact else (sys.argv[3] in names.get(m, ""))) for m in r["metabolites"])})
for rid in sorted(set(res[0]) | set(res[1])):
    a, b = res[0].get(rid), res[1].get(rid)
    tag = "both same" if a == b else ("REMOVED" if b is None else ("ADDED" if a is None else "CHANGED"))
    print(rid, tag); 
    if a: print("   old:", a[0][:300], "|", a[1][:120])
    if b and b != a: print("   new:", b[0][:300], "|", b[1][:120])
