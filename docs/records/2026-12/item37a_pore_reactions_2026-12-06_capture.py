"""Scratch-only recorder for the pores_and_clamped_pools neuronal build (engineering pass of 6 December 2026).

Runs experiments/build_neuronal_graph_variant.py unchanged (runpy) after wrapping four module-level functions of
mechanistic_pathway_learning.graph.reactome_import so that each call is RECORDED and its return value passed through
unchanged: ions_moved_inward (participants as written and the net inward amounts, per reaction node, read from the
caller's frame), conductance_edge_for_a_pore (class, ion, sign, weight, evidence, per pore), pore_ion_flux_sign (the
flux sign per pore and ion) and import_reactome_layer (the pore gene sets passed in). Nothing in the repository is
edited. Usage: python capture_neuronal_build.py <capture.json> <arguments of build_neuronal_graph_variant.py ...>
"""
import json
import runpy
import sys
from pathlib import Path

import mechanistic_pathway_learning.graph.reactome_import as ri

capture_path = Path(sys.argv[1])
script_arguments = sys.argv[2:]
capture = {"reactions": {}, "pores": {}, "flux_signs": {}, "pore_genes": None, "pore_genes_by_ion": None, "error": None}

original_ions_moved_inward = ri.ions_moved_inward
original_conductance_edge = ri.conductance_edge_for_a_pore
original_flux_sign = ri.pore_ion_flux_sign
original_import = ri.import_reactome_layer


def ions_moved_inward(participants, ion_bases):
    result = original_ions_moved_inward(participants, ion_bases)
    frame = sys._getframe(1)
    if frame.f_code.co_name == "import_reactome_layer" and "reaction_node" in frame.f_locals:
        local = frame.f_locals
        capture["reactions"][local["reaction_node"]] = {
            "participants": [list(row) for row in participants], "moved_inward_as_written": dict(result),
            "catalyst_genes": sorted(local.get("catalyst_genes") or ()), "source": local.get("source")}
    return result


def conductance_edge_for_a_pore(ion, pore_class):
    result = original_conductance_edge(ion, pore_class)
    local = sys._getframe(1).f_locals
    capture["pores"][local["reaction_node"]] = {
        "single_ion": ion, "pore_class": pore_class, "sign": result[0], "weight_mv": result[1], "evidence": result[2],
        "moved_ions": sorted(local["moved_ions"]), "catalyst_genes": sorted(local["catalyst_genes"]), "source": local["source"]}
    return result


def pore_ion_flux_sign(ion):
    result = original_flux_sign(ion)
    local = sys._getframe(1).f_locals
    capture["flux_signs"].setdefault(local.get("reaction_node"), {})[local.get("base")] = {"ion": ion, "pore_ion_flux_sign": result}
    return result


def import_reactome_layer(*args, **kwargs):
    capture["pore_genes"] = sorted(kwargs.get("pore_genes") or ())
    capture["pore_genes_by_ion"] = {ion: sorted(genes) for ion, genes in (kwargs.get("pore_genes_by_ion") or {}).items()}
    return original_import(*args, **kwargs)


ri.ions_moved_inward = ions_moved_inward
ri.conductance_edge_for_a_pore = conductance_edge_for_a_pore
ri.pore_ion_flux_sign = pore_ion_flux_sign
ri.import_reactome_layer = import_reactome_layer
sys.argv = ["experiments/build_neuronal_graph_variant.py", *script_arguments]
try:
    runpy.run_path("experiments/build_neuronal_graph_variant.py", run_name="__main__")
except SystemExit as stop:
    if stop.code not in (None, 0):
        capture["error"] = f"SystemExit {stop.code}"
        raise
except BaseException as error:
    capture["error"] = f"{type(error).__name__}: {error}"
    raise
finally:
    capture_path.write_text(json.dumps(capture, indent=1, default=str) + "\n")
