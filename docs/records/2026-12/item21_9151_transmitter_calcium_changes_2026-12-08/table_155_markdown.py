"""Write table_155.md from table_155.tsv, adding a mechanical comparison of each removal with its twin (P2, 8 Dec 2026).
'same equation' = identical participants and coefficients by species NAME and compartment, and same direction; this is
a mechanical flag for ordering the reading, not an adjudication.
Usage: PYTHONPATH=. python table_155_markdown.py <v2.0.1 model dir> <v2.1.1 model dir> <record folder> <ids with a section, comma separated>"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model
old_names, old = read_model(Path(sys.argv[1]) / "Human-GEM.yml")
new_names, new = read_model(Path(sys.argv[2]) / "Human-GEM.yml")
out = Path(sys.argv[3]); done = set(sys.argv[4].split(","))
def sig(r, names):
    return (frozenset((names.get(m, m), m[-1], c) for m, c in r["metabolites"].items()), r.get("lower_bound"), r.get("upper_bound"))
def genes(r):
    return frozenset(r.get("gene_reaction_rule", "").replace("(", " ").replace(")", " ").replace(" and ", " ").replace(" or ", " ").split())
lines = ["| # | id | group | upstream PR | twin (v2.1.1) | twin against the removed reaction (mechanical) | name | section written |", "|---|---|---|---|---|---|---|---|"]
stats = {}
for r in csv.DictReader(open(out / "table_155.tsv"), delimiter="\t"):
    tw = [] if r["twins"] == "none" else r["twins"].split(";")
    if not tw:
        cmp_ = "no twin: the step leaves the model"
    else:
        parts = []
        for t in tw:
            if t not in new:
                parts.append(f"{t} absent from v2.1.1"); continue
            same_eq = sig(old[r["id"]], old_names) == sig(new[t], new_names)
            g_old, g_new = genes(old[r["id"]]), genes(new[t])
            gtxt = "same genes" if g_old == g_new else ("twin has all its genes and more" if g_old < g_new else ("twin lacks " + str(len(g_old - g_new)) + " of its genes"))
            parts.append(("same equation" if same_eq else "different equation") + ", " + gtxt)
        cmp_ = "; ".join(parts)
    key = (r["group"], cmp_.split(";")[0] if tw else "no twin")
    stats[key] = stats.get(key, 0) + 1
    lines.append(f"| {r['order']} | {r['id']} | {r['group']} | {r['prs'].replace(';', ', ')} | {', '.join(tw) or 'none'} | {cmp_} | {r['name'][:70]} | {'yes' if r['id'] in done else 'no'} |")
(out / "table_155.md").write_text("\n".join(lines) + "\n")
for k in sorted(stats): print(k, stats[k])
