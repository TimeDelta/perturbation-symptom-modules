"""Pass SETTLE-LOOPS, 12 December 2026. Structural counts of reaction-substrate and reaction-product loops in the
pinned Human-GEM v2.1.1, built as the encoder derives them (expanded_adjacency_entries): substrate_of S->R (+1) with
depletes_substrate R->S (-1) for every non-carrier substrate edge whose source is not currency; product_of R->P (+1)
with product_opposes P->R (-1) for reversible reactions, P not currency. Currency: tag_currency_metabolites (name list
plus 0.995 degree quantile, degree = number of reactions here, the base-graph rule). Carriers: cofactor_edge_mask,
rule "all" (run_main_model's default). No graph is built; no Reactome, signalling or neuronal layer is present, so
these are counts on Human-GEM alone, not on a v5 graph."""
import sys, pickle, collections, statistics, json
worktree, pkl = sys.argv[1:3]
sys.path.insert(0, worktree)
import numpy as np
from mechanistic_pathway_learning.graph.tag_currency_metabolites import tag_currency_metabolites
from mechanistic_pathway_learning.graph.cofactor_edges import cofactor_edge_mask
d = pickle.load(open(pkl, "rb")); mets, rxns = d["mets"], d["rxns"]
cur = tag_currency_metabolites({m: v["name"] for m, v in mets.items()}, {m: v["degree"] for m, v in mets.items()})
print("currency metabolites", len(cur), "of", len(mets))
ids = list(mets) + list(rxns); idx = {n: i for i, n in enumerate(ids)}
es, et, er = [], [], []
for r, v in rxns.items():
    for m, c in v["stoich"].items():
        if c < 0: es.append(idx[m]); et.append(idx[r]); er.append(0)
        else: es.append(idx[r]); et.append(idx[m]); er.append(1)
es, et, er = map(np.array, (es, et, er))
base = np.array([(n[:-1] if n in mets and n[-1].isalpha() else n) for n in ids], dtype=object)
names = np.array([mets[n]["name"] if n in mets else rxns[n]["name"] for n in ids], dtype=object)
iscur = np.array([n in cur for n in ids])
mask = cofactor_edge_mask(es, et, er, ["substrate_of", "product_of"], base, names, iscur, carrier_rule="all")
print("substrate/product edges", len(es), "carrier edges", int(mask.sum()))
main_sub = collections.defaultdict(list); main_prod = collections.defaultdict(list)
consumers = collections.defaultdict(list); producers = collections.defaultdict(list)
for s, t, rel, c in zip(es, et, er, mask):
    if rel == 0 and not iscur[s] and not c:
        main_sub[ids[t]].append(ids[s]); consumers[ids[s]].append(ids[t])
    if rel == 1 and not iscur[t] and not c:
        main_prod[ids[s]].append(ids[t]); producers[ids[t]].append(ids[s])
def gpr_kind(g):
    if not g: return "none"
    if " or " in g and " and " in g: return "mixed"
    if " or " in g: return "isozymes(or)"
    if " and " in g: return "complex(and)"
    return "single gene"
R = len(rxns); rev = [r for r, v in rxns.items() if v["rev"]]
transport = {r for r, v in rxns.items() if len({mets[m]["comp"] for m in v["stoich"]}) > 1}
gened = [r for r, v in rxns.items() if v["gpr"]]
print("reactions", R, "reversible", len(rev), "transport", len(transport), "reversible transport", len(set(rev) & transport),
      "with a gene rule", len(gened), "reversible with a gene rule", len(set(rev) & set(gened)))
print("gene-rule kinds", collections.Counter(gpr_kind(rxns[r]["gpr"]) for r in gened))
inloop = [r for r in gened if main_sub.get(r)]
print("gene-ruled reactions with >=1 main (non-currency, non-carrier) substrate, i.e. in >=1 reaction-substrate loop:", len(inloop))
print("  of them single gene or complex only (a loss of one gene removes the reaction):",
      sum(gpr_kind(rxns[r]["gpr"]) in ("single gene", "complex(and)") for r in inloop))
print("gene-ruled reactions with no main substrate:", len(gened) - len(inloop))
nloops = sum(len(main_sub[r]) for r in inloop); print("reaction-substrate loops (pairs) on gene-ruled reactions:", nloops)
allpairs = sum(len(v) for v in main_sub.values()); print("reaction-substrate loops on all reactions:", allpairs)
revprod = sum(len(main_prod.get(r, [])) for r in rev); print("reaction-product loops (reversible reactions, main products):", revprod,
      "on", sum(1 for r in rev if main_prod.get(r)), "reversible reactions")
# spread: for each loop (R,S), number of consumers of S and producers of S
nc = [len(consumers[s]) for r in inloop for s in main_sub[r]]
q = np.quantile(nc, [0, .1, .25, .5, .75, .9, .99, 1]); print("consumers of S per gene-ruled loop: quantiles 0,10,25,50,75,90,99,100:", q.tolist())
print("  loops where R is the only main consumer of S:", sum(n == 1 for n in nc), "; 2 consumers:", sum(n == 2 for n in nc),
      "; 3-5:", sum(3 <= n <= 5 for n in nc), "; 6-20:", sum(6 <= n <= 20 for n in nc), "; >20:", sum(n > 20 for n in nc))
npd = [len(producers[s]) for r in inloop for s in main_sub[r]]
print("  loops whose S has no main producer in Human-GEM (fed only by exchange/boundary or nothing):", sum(n == 0 for n in npd))
# sole-consumer and sole-catalyst
sole = [(r, s) for r in inloop for s in main_sub[r] if len(consumers[s]) == 1 and gpr_kind(rxns[r]["gpr"]) in ("single gene", "complex(and)")]
print("loops with sole consumer AND reaction lost with one gene:", len(sole))
json.dump(dict(currency=sorted(cur)), open("currency.json", "w"))
pickle.dump(dict(main_sub=dict(main_sub), main_prod=dict(main_prod), consumers=dict(consumers), producers=dict(producers), cur=cur,
                 transport=transport), open("loops.pkl", "wb"))
def show(sym):
    for r, v in rxns.items():
        if sym in v["genes"]:
            eq = " + ".join(f"{-c:g} {mets[m]['name']}[{mets[m]['comp']}]" for m, c in v["stoich"].items() if c < 0) + (" <=> " if v["rev"] else " => ") + \
                 " + ".join(f"{c:g} {mets[m]['name']}[{mets[m]['comp']}]" for m, c in v["stoich"].items() if c > 0)
            ms = [(mets[s]["name"], len(consumers[s]), len(producers[s])) for s in main_sub.get(r, [])]
            print(f"  {r} | {gpr_kind(v['gpr'])} ({v['gpr'][:60]}) | {eq[:230]} | main substrates (name, consumers, producers): {ms}")
for g in sys.argv[3:]:
    print(g); show(g)
