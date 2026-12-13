"""F9 after the fix, with real cobra: the verifier's kill between the baseline samples and the flux variability, on a
toy model with a second, gene-free path from a to b so that knocking out G1 leaves a flux cone to sample."""
import sys
import tempfile
from pathlib import Path

import cobra
import pandas as pd

import mechanistic_pathway_learning.graph.human_gem_corrections as corrections
import mechanistic_pathway_learning.perturbation.flux_sampling_perturbation_features as flux


def toy_model(_path):
    model = cobra.Model("toy")
    metabolite_a, metabolite_b = cobra.Metabolite("a_c", compartment="c"), cobra.Metabolite("b_c", compartment="c")
    reactions = {name: cobra.Reaction(name, lower_bound=lower, upper_bound=10) for name, lower in
                 (("EX_a", -10), ("R1", 0), ("R2", 0), ("EX_b", -10))}
    reactions["EX_a"].add_metabolites({metabolite_a: -1})
    reactions["R1"].add_metabolites({metabolite_a: -1, metabolite_b: 1})
    reactions["R2"].add_metabolites({metabolite_a: -1, metabolite_b: 1})
    reactions["EX_b"].add_metabolites({metabolite_b: -1})
    model.add_reactions(list(reactions.values()))
    reactions["R1"].gene_reaction_rule = "G1"
    model.objective = "R1"
    return model


corrections.read_human_gem_cobra_model = toy_model
output_directory = Path(tempfile.mkdtemp(dir=sys.argv[1]))
real_flux_variability = flux.flux_variability


def killed_flux_variability(model):
    raise KeyboardInterrupt("simulated wall-time kill after the baseline samples, before the flux variability")


flux.flux_variability = killed_flux_variability
try:
    flux.run_for_gene_index(Path("unused.xml"), output_directory, 0, 20, 1, 0)
except KeyboardInterrupt as stop:
    print("task 0, first attempt:", stop)
print("files left:", sorted(path.name for path in output_directory.iterdir()))
flux.flux_variability = real_flux_variability
output_path = flux.run_for_gene_index(Path("unused.xml"), output_directory, 0, 20, 1, 0)
print("resubmitted task 0 wrote", output_path.name, "; files now:", sorted(path.name for path in output_directory.iterdir()))
print(pd.read_parquet(output_path))
