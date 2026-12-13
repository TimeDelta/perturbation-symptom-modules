"""Pass SETTLE-LOOPS, 12 December 2026. Reads the pinned Human-GEM v2.1.1 SBML (read-only) the way
build_physiology_graph.build_metabolic_layer does (cobra, nominal direction, reversibility flag), without the
repository's corrections file (the model as the file holds it), and pickles a light table for the later steps.
Run with python -I; arguments: SBML path, genes.tsv path, worktree path, output pickle."""
import sys, pickle, hashlib
sbml, genes_tsv, worktree, out = sys.argv[1:5]
sys.path.insert(0, worktree)
import pandas as pd
from cobra.io import read_sbml_model
from mechanistic_pathway_learning.graph.build_physiology_graph import gene_symbols_from_table
print("sha256", hashlib.sha256(open(sbml, "rb").read()).hexdigest())
model = read_sbml_model(sbml)
sym = gene_symbols_from_table(__import__("pathlib").Path(genes_tsv))
mets = {m.id: dict(name=m.name, comp=m.compartment, degree=len(m.reactions)) for m in model.metabolites}
rxns = {}
for r in model.reactions:
    rxns[r.id] = dict(name=r.name, rev=bool(r.reversibility), lb=r.lower_bound, ub=r.upper_bound, gpr=r.gene_reaction_rule,
                      genes=sorted(sym.get(g.id, g.id) for g in r.genes), subsystem=r.subsystem,
                      stoich={m.id: c for m, c in r.metabolites.items()})
pickle.dump(dict(mets=mets, rxns=rxns, sym=sym), open(out, "wb"))
print(len(mets), "metabolites", len(rxns), "reactions", len(model.genes), "genes")
