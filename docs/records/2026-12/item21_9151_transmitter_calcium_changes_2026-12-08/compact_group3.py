"""One compact block per group-3 removal: its v2.0.1 form with gene symbols, references and source, and each twin's
v2.1.1 form with the differences from the removed reaction spelt out (P2, round 2; engineering).
Usage: PYTHONPATH=. python compact_group3.py <v2.0.1 dir> <v2.1.1 dir> <record folder>  -> compact_group3.txt"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model, equation
d0, d1, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
n0, r0 = read_model(d0 / "Human-GEM.yml"); n1, r1 = read_model(d1 / "Human-GEM.yml")
sym = {}
for d in (d0, d1):
    for r in csv.DictReader(open(d / "genes.tsv"), delimiter="\t"): sym[r["genes"]] = r["geneSymbols"]
def g(r):
    s = r.get("gene_reaction_rule", "")
    for k in set(re.findall(r"ENSG\d+", s)): s = s.replace(k, sym.get(k, k))
    return s or "(none)"
def parts(r, names):
    return {(names.get(m, m) + "[" + m[-1] + "]"): c for m, c in r["metabolites"].items()}
lines = []
for row in csv.DictReader(open(out / "table_155.tsv"), delimiter="\t"):
    if row["group"] != "3": continue
    r = r0[row["id"]]
    lines.append(f"### {row['order']} {row['id']} | PR {row['prs']} | {r.get('name','')} | from {r.get('rxnFrom','')} | refs {r.get('references','')} | subsystem {';'.join(r.get('subsystem', []))}")
    lines.append(f"  old: {equation(r, n0)} | {g(r)}")
    for t in ([] if row["twins"] == "none" else row["twins"].split(";")):
        if t not in r1: lines.append(f"  twin {t}: absent from v2.1.1"); continue
        a, b = parts(r, n0), parts(r1[t], n1)
        diff = "SAME participants" if a == b else ("removed-only: " + "; ".join(f"{c:g} {k}" for k, c in a.items() if b.get(k) != c) + " || twin-only: " + "; ".join(f"{c:g} {k}" for k, c in b.items() if a.get(k) != c))
        bounds = "" if (r.get("lower_bound"), r.get("upper_bound")) == (r1[t].get("lower_bound"), r1[t].get("upper_bound")) else f" | BOUNDS differ: removed {r.get('lower_bound')},{r.get('upper_bound')} twin {r1[t].get('lower_bound')},{r1[t].get('upper_bound')}"
        told = f" | twin in v2.0.1: {'unchanged' if t in r0 and parts(r0[t], n0) == b and g(r0[t]) == g(r1[t]) else ('changed; old genes ' + g(r0[t]) if t in r0 else 'NEW in v2.1.1')}"
        lines.append(f"  twin {t}: {diff}{bounds} | twin genes {g(r1[t])}{told}")
    if row["twins"] == "none": lines.append("  NO TWIN")
(out / "compact_group3.txt").write_text("\n".join(lines) + "\n")
print(len(lines))
