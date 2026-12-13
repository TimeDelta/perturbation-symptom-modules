"""F2: how many Open Targets reliability reports the coarse join emits before and after 24 November 2026, on the one
coarse report table on disk (data/releases/v0.4; v4 itself is not on this disk)."""
import importlib.util
import pandas as pd
from mechanistic_pathway_learning.evidence.load_open_targets_statements import (
    human_worded_statements, perturbations_of_target_by_direction, reliability_reports)

specification = importlib.util.spec_from_file_location("scope", "experiments/scope_open_targets_symptom_labels.py")
scope = importlib.util.module_from_spec(specification)
specification.loader.exec_module(scope)
curated = scope.mapped_rows(pd.read_csv(scope.ADVERSE_EFFECTS, sep="\t"))
statements = human_worded_statements(curated[curated.row_class == "positive"])
reports = pd.read_parquet("data/releases/v0.4/evidence_full/evidence_reports.parquet")
items = {(r.perturbation_id, r.symptom, r.relation) for r in reports[reports.report_value == 1].itertuples()}
genes = set(reports[reports.perturbation_type == "gene"].perturbation_id)
before = reliability_reports(statements, items, {(gene, direction): gene for gene in genes for direction in ("inhibition", "activation")})
after = reliability_reports(statements, items, perturbations_of_target_by_direction(genes))
print("statements", len(statements), "| reports joined the bare gene whatever the direction:", len(before), "| by direction:", len(after))
named_in_the_comment = {("GABRA1", "depressed_mood"), ("HTR2A", "cognitive_impairment"), ("HTR2A", "psychosis"), ("SLC6A4", "anxiety")}
for label, rows in (("before", before), ("after", after)):
    print(label, sorted((r["perturbation_id"], r["symptom"], r["model_description"]) for r in rows if (r["perturbation_id"], r["symptom"]) in named_in_the_comment))
