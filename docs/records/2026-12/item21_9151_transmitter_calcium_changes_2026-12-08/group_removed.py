"""Assign each of the 155 removed reactions to a reading-order group and write table_155.tsv (P2 pass, 8 Dec 2026).
Group 1: touches a name list. Group 2 (ORDERING PROXY ONLY, not a reading of sheet question 56): not group 1, and
shares a non-currency participant (by Human-GEM base id; currency by DEFAULT_CURRENCY_METABOLITE_NAMES) with a group-1
removal or a list-touching changed/added reaction, or is one of the three precursor removals of the 24 November
working list (MAR00052, MAR04696, MAR08544). Group 3: the rest, ordered by pull request.
Usage: PYTHONPATH=. python group_removed.py <v2.0.1 model dir> <v2.1.1 model dir> <record folder>"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model, hits
from mechanistic_pathway_learning.graph.tag_currency_metabolites import DEFAULT_CURRENCY_METABOLITE_NAMES, normalised_names

old_names, old = read_model(Path(sys.argv[1]) / "Human-GEM.yml")
new_names, new = read_model(Path(sys.argv[2]) / "Human-GEM.yml")
out = Path(sys.argv[3])
rows = list(csv.DictReader(open(out / "removed.tsv"), delimiter="\t"))
prs = {r["id"]: r["prs"] for r in csv.DictReader(open(out / "removed_prs.tsv"), delimiter="\t")}

def bases(rxn, names):
    return {m[:-1] for m in rxn["metabolites"] if not (normalised_names(names.get(m, "")) & DEFAULT_CURRENCY_METABOLITE_NAMES)}

seed = set()
for r in rows:
    if r["hits"]:
        seed |= bases(old[r["id"]], old_names)
for f, model, names in (("changed.tsv", new, new_names), ("added.tsv", new, new_names)):
    for r in csv.DictReader(open(out / f), delimiter="\t"):
        if r["id"] != "MAR00035":  # the xenobiotics pool reaction has 40+ participants and would seed everything
            seed |= bases(model[r["id"]], names)
WORKING = {"MAR00052", "MAR04696", "MAR08544"}
pr_order = ["#1090", "#1106", "#1105", "#1107", "#1041", "#1121", "#1096", "#1095", "#1040", "#1028", "#1094"]
def key(r):
    first = r["prs"].split(";")[0]
    return (r["group"], pr_order.index(first) if first in pr_order else 99, r["prs"], r["id"])
for r in rows:
    r["prs"] = prs[r["id"]]
    shared = sorted(bases(old[r["id"]], old_names) & seed)
    r["group"] = 1 if r["hits"] else (2 if (shared or r["id"] in WORKING) else 3)
    r["why_group"] = r["hits"] if r["hits"] else ("working list of 24 Nov; " if r["id"] in WORKING else "") + ("shares " + ",".join(f"{b} ({old_names.get(b+'c') or next((old_names[m] for m in old[r['id']]['metabolites'] if m[:-1]==b), b)})" for b in shared) if shared else "")
rows.sort(key=key)
with open(out / "table_155.tsv", "w", newline="") as h:
    w = csv.writer(h, delimiter="\t")
    w.writerow(["order", "id", "group", "why_group", "prs", "twins", "name", "equation_v2.0.1", "genes_v2.0.1", "twin_equations_v2.1.1", "twin_genes_v2.1.1", "twin_changed"])
    for i, r in enumerate(rows, 1):
        w.writerow([i, r["id"], r["group"], r["why_group"], r["prs"], r["twins"] or "none", r["name"], r["equation_v2.0.1"], r["genes_v2.0.1"], r["twin_equations_v2.1.1"], r["twin_genes_v2.1.1"], r["twin_changed"]])
from collections import Counter
print(Counter(r["group"] for r in rows))
print("group 2:", [(r["id"], r["why_group"][:60]) for r in rows if r["group"] == 2])
print("no twin:", Counter(r["group"] for r in rows if not r["twins"]))
