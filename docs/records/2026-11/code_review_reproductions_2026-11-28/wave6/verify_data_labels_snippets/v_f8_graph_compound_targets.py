"""F8 extension: a drug that is itself a graph metabolite is seeded on a COMPOUND:<base metabolite ids> target
(map_drug_targets_to_graph_nodes.GRAPH_COMPOUND_TARGET_PREFIX), which the first-colon split also reads as one group."""
from mechanistic_pathway_learning.evidence.assemble_evidence_table import drug_target_description
from mechanistic_pathway_learning.perturbation.map_drug_targets_to_graph_nodes import DrugTarget, GRAPH_COMPOUND_TARGET_PREFIX, EXOGENOUS_SUPPLY

for name, metabolites in (("tryptophan", ["MAM03089"]), ("levodopa", ["MAM02354"]), ("two-metabolite compound", ["MAM1", "MAM2"])):
    description = drug_target_description([DrugTarget(GRAPH_COMPOUND_TARGET_PREFIX + ";".join(metabolites), EXOGENOUS_SUPPLY, target_type="GRAPH COMPOUND")])
    first_colon = "|".join(part.split(":")[0] for part in description.split(";") if part)  # assemble_evidence_table.py line 399
    last_colon = "|".join(part.rsplit(":", 1)[0] for part in description.split(";") if part)
    print(f"{name}: targets {description!r} -> group now {first_colon!r}; with rsplit {last_colon!r}")
