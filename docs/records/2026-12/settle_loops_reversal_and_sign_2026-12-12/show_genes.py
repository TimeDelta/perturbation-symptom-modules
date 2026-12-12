"""Pass SETTLE-LOOPS. Lists the Human-GEM v2.1.1 reactions of named genes with their reversibility flag (cobra's
reaction.reversibility, which build_metabolic_layer writes on the node) and bounds. Arguments: pickle, gene symbols."""
import sys, pickle
d = pickle.load(open(sys.argv[1], "rb")); mets, rxns = d["mets"], d["rxns"]
for g in sys.argv[2:]:
    hits = [(r, v) for r, v in rxns.items() if g in v["genes"]]
    print(f"{g}: {len(hits)} reactions, {sum(v['rev'] for _, v in hits)} flagged reversible")
    for r, v in hits:
        eq = " + ".join(f"{-c:g} {mets[m]['name']}[{mets[m]['comp']}]" for m, c in v["stoich"].items() if c < 0) + (" <=> " if v["rev"] else " => ") + \
             " + ".join(f"{c:g} {mets[m]['name']}[{mets[m]['comp']}]" for m, c in v["stoich"].items() if c > 0)
        print(f"  {r} rev={v['rev']} [{v['lb']:g},{v['ub']:g}] genes={len(v['genes'])} | {eq[:200]}")
