"""For each of the 155 removed reactions and each v2.1.1 twin: its compartments, its catalysing genes, and what the
neuronal build's vesicular-shortcut rule (mechanistic_pathway_learning/graph/reactome_import.py on the worktree's
main, the loop over catalysts_of) does to it, applied mechanically to the two releases' Human-GEM.yml.
Written 8 December 2026 by the fix pass after the independent check of P2 (engineering; read in section 19.11).
The rule as coded: a reaction with at least one catalyst in VESICULAR_TRANSPORTER_GENES whose compartments include
both c and e is deleted with every edge when all its catalysts are in that set, and otherwise loses only those
catalysis edges. A reaction with no gene is untouched by the rule. This is a reading of main's code on the model
files, not a measurement on a built graph.
Usage: PYTHONPATH=. python reaches_graph_table.py <v2.0.1 model dir> <v2.1.1 model dir> <this folder>"""
import csv, sys
from pathlib import Path
sys.path.insert(0, sys.argv[3])
from list_changes import read_model
VESICULAR = {"SLC18A1", "SLC18A2", "SLC18A3", "SLC32A1", "SLC17A6", "SLC17A7", "SLC17A8"}
IONS = {"MAM02519", "MAM02200", "MAM01413", "MAM01442", "MAM02144"}
sym = {}
with open(Path(sys.argv[2]) / "genes.tsv") as h:
    for row in csv.DictReader(h, delimiter="\t"):
        sym[row["genes"]] = row.get("geneSymbols") or row["genes"]
_, old = read_model(Path(sys.argv[1]) / "Human-GEM.yml"); _, new = read_model(Path(sys.argv[2]) / "Human-GEM.yml")
def describe(r):
    comps = sorted({m[-1] for m in r["metabolites"]})
    genes = sorted({sym.get(g, g) for g in r.get("gene_reaction_rule", "").replace("(", " ").replace(")", " ").split() if g.startswith("ENSG")})
    ves = set(genes) & VESICULAR
    if ves and {"c", "e"} <= set(comps):
        rule = "deleted by the vesicular-shortcut rule" if set(genes) <= VESICULAR else "kept; loses catalysis by " + ", ".join(sorted(ves))
    else:
        rule = "kept (rule does not apply)"
    ion = "yes" if any(m[:-1] in IONS for m in r["metabolites"]) else "no"
    return ";".join(comps), " ".join(genes) or "(no gene)", rule, ion
rows = list(csv.DictReader(open(Path(sys.argv[3]) / "table_155.tsv"), delimiter="\t"))
with open(Path(sys.argv[3]) / "reaches_graph_155.tsv", "w", newline="") as h:
    w = csv.writer(h, delimiter="\t")
    w.writerow(["id", "group", "which", "release", "compartments", "genes", "neuronal_build_rule_on_main", "holds_an_ion_of_the_electrical_layer"])
    for row in rows:
        w.writerow([row["id"], row["group"], "removed", "v2.0.1", *describe(old[row["id"]])])
        for t in [x for x in row["twins"].split(";") if x and x != "none"]:
            if t in new: w.writerow([t, row["group"], "twin of " + row["id"], "v2.1.1", *describe(new[t])])
            else: w.writerow([t, row["group"], "twin of " + row["id"], "v2.1.1", "absent", "", "", ""])
import collections
c = collections.Counter((r_["group"], describe(old[r_["id"]])[2].split(";")[0][:40]) for r_ in rows)
for k, v in sorted(c.items()): print(k, v)
print("group 3 holding an ion:", [r_["id"] for r_ in rows if r_["group"] == "3" and describe(old[r_["id"]])[3] == "yes"])
print("group 3 not kept:", [(r_["id"], describe(old[r_["id"]])) for r_ in rows if r_["group"] == "3" and not describe(old[r_["id"]])[2].startswith("kept (")])
tw = [(t, describe(new[t])) for r_ in rows if r_["group"] == "3" for t in r_["twins"].split(";") if t and t in new]
print("group 3 twins:", len(tw), "not kept:", [x for x in tw if not x[1][2].startswith("kept (")], "with ion:", [x[0] for x in tw if x[1][3] == "yes"])
print("twins absent:", [t for r_ in rows for t in r_["twins"].split(";") if t and t not in new])
