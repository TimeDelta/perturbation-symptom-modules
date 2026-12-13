"""Pass SETTLE-LOOPS. History only: the gene perturbations of release v0.4's evidence_full (a label set, not a graph)
against the pinned Human-GEM v2.1.1 gene rules and the loops of loops.py. Arguments: evidence parquet, gem pickle, loops pickle."""
import sys, pickle, pandas as pd, numpy as np
ev = pd.read_parquet(sys.argv[1]); d = pickle.load(open(sys.argv[2], "rb")); L = pickle.load(open(sys.argv[3], "rb"))
rxns = d["rxns"]; genes = set(ev[ev.perturbation_type == "gene"].perturbation_label)
in_gem = {g for g in genes if any(g in v["genes"] for v in rxns.values())}
def kind(g): return "or" if " or " in g else "all"
lost = {}; partial = {}
for r, v in rxns.items():
    for g in v["genes"]:
        if g in genes:
            (lost if kind(v["gpr"]) == "all" else partial).setdefault(g, []).append(r)
ms = L["main_sub"]; cons = L["consumers"]
print("label genes (v0.4, history):", len(genes), "; with a Human-GEM v2.1.1 reaction:", len(in_gem))
print("  genes with >=1 reaction lost outright with the gene (single gene or complex only):", len(lost), "; reactions:", len({r for v in lost.values() for r in v}))
print("  genes whose every reaction has an isozyme alternative:", len(set(partial) - set(lost)))
rl = {r for v in lost.values() for r in v}; inloop = {r for r in rl if ms.get(r)}
print("  of the reactions lost outright, in >=1 reaction-substrate loop:", len(inloop), "of", len(rl))
nc = [len(cons[s]) for r in inloop for s in ms[r]]
print("  consumers of the substrate over those loops: n loops", len(nc), "quantiles 10,25,50,75,90:", np.quantile(nc, [.1, .25, .5, .75, .9]).tolist(), "; sole consumer:", sum(n == 1 for n in nc))
rev = sum(rxns[r]["rev"] for r in rl); print("  reactions lost outright that are flagged reversible:", rev)
