"""Print the v2.0.1 and v2.1.1 forms of named Human-GEM reactions (equation by species name, bounds, gene symbols,
references, EC, Rhea, retired ids), for the P2 pass's reading (engineering; round 2, 8 December 2026).
Usage: PYTHONPATH=. python show_reactions.py <v2.0.1 model dir> <v2.1.1 model dir> <id,id,...>"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model
dirs = [Path(sys.argv[1]), Path(sys.argv[2])]
models = [read_model(d / "Human-GEM.yml") for d in dirs]
sym = {}
for d in dirs:
    for r in csv.DictReader(open(d / "genes.tsv"), delimiter="\t"):
        sym[r["genes"]] = r["geneSymbols"]
tsv = [{r["rxns"]: r for r in csv.DictReader(open(d / "reactions.tsv"), delimiter="\t")} for d in dirs]
retired_by = {}
for rid, r in tsv[1].items():
    for old in r["rxnRetired"].split(";"):
        if old: retired_by.setdefault(old, []).append(rid)
def eq(r, names):
    def side(sign):
        return " + ".join((("" if abs(c) == 1 else f"{abs(c):g} ") + (names[m] if isinstance(names.get(m), str) else names.get(m, {}).get("name", m)) + f"[{m[-1]}]") for m, c in r["metabolites"].items() if c * sign > 0)
    lb, ub = float(r.get("lower_bound", 0)), float(r.get("upper_bound", 0))
    arrow = "<=>" if lb < 0 < ub else ("->" if ub > 0 else "<-")
    return side(-1) + f" {arrow} " + side(1)
def genes(r):
    g = r.get("gene_reaction_rule", "")
    for k, v in sym.items():
        if k in g: g = g.replace(k, v)
    return g or "(none)"
for rid in sys.argv[3].split(","):
    print("=== " + rid)
    for i, tag in enumerate(("v2.0.1", "v2.1.1")):
        names, rx = models[i]
        if rid not in rx:
            print(f"  {tag}: absent"); continue
        r = rx[rid]; t = tsv[i].get(rid, {})
        print(f"  {tag}: {r.get('name','')}\n    {eq(r, names)}\n    genes: {genes(r)}\n    ec: {r.get('eccodes','')} refs: {r.get('references','')} subsystem: {r.get('subsystem')} from: {r.get('rxnFrom','')}"
              f"\n    rhea: {t.get('rxnRheaID','')} master {t.get('rxnRheaMasterID','')} spont: {t.get('spontaneous','')} retired: {t.get('rxnRetired','')} kegg: {t.get('rxnKEGGID','')} recon3d: {t.get('rxnRecon3DID','')}")
    if rid in retired_by: print("  twin(s) by rxnRetired:", retired_by[rid])
