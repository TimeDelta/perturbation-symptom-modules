"""F9: a task killed after the baseline samples are written (line 69) and before the baseline FVA (line 70) leaves a
directory that no later task can recover from. Real cobra on a three-reaction toy model; the kill is simulated by
raising from flux_variability on its first call. The Human-GEM reader is replaced by the toy model."""
import sys
import tempfile
from pathlib import Path
import cobra
import mechanistic_pathway_learning.graph.human_gem_corrections as corrections
import mechanistic_pathway_learning.perturbation.flux_sampling_perturbation_features as flux


def toy_model(_path):
    model = cobra.Model("toy")
    metabolite_a, metabolite_b = cobra.Metabolite("a_c", compartment="c"), cobra.Metabolite("b_c", compartment="c")
    uptake, conversion, export = cobra.Reaction("EX_a", lower_bound=-10, upper_bound=10), cobra.Reaction("R1", lower_bound=0, upper_bound=10), cobra.Reaction("EX_b", lower_bound=-10, upper_bound=10)
    uptake.add_metabolites({metabolite_a: -1}); conversion.add_metabolites({metabolite_a: -1, metabolite_b: 1}); export.add_metabolites({metabolite_b: -1})
    model.add_reactions([uptake, conversion, export])
    conversion.gene_reaction_rule = "G1"
    model.objective = "R1"
    return model


corrections.read_human_gem_cobra_model = toy_model
output_directory = Path(tempfile.mkdtemp(dir=sys.argv[1]))
real_flux_variability = flux.flux_variability


def killed_flux_variability(model):
    raise KeyboardInterrupt("simulated wall-time kill between line 69 and line 70")


flux.flux_variability = killed_flux_variability
try:
    flux.run_for_gene_index(Path("unused.xml"), output_directory, 0, 20, 1, 0)
except KeyboardInterrupt as stop:
    print("task 0, first attempt:", stop)
print("files left:", sorted(path.name for path in output_directory.iterdir()))
flux.flux_variability = real_flux_variability
try:
    flux.run_for_gene_index(Path("unused.xml"), output_directory, 0, 20, 1, 0)
    print("resubmitted task 0 succeeded")
except FileNotFoundError as error:
    print("resubmitted task 0 fails:", type(error).__name__, str(error)[-80:])
