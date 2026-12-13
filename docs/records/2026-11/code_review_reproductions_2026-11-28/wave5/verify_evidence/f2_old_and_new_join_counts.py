"""F2 verification: on the in-memory v4-like monogenic table (the real assemble(), v4's flags, no drug sources), count
the Open Targets reports under the join of 14 October 2026 (every statement to the bare gene symbol) and under the
join of 24 November 2026 (by direction), and show what becomes of the four items the assembler comment names."""
import importlib.util
import sys
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.evidence.assemble_evidence_table import assemble
from mechanistic_pathway_learning.evidence.load_open_targets_statements import (
    human_worded_statements, perturbations_of_target_by_direction, reliability_reports)

scratch_directory = Path(sys.argv[1])
specification = importlib.util.spec_from_file_location("scope", "experiments/scope_open_targets_symptom_labels.py")
scope = importlib.util.module_from_spec(specification)
specification.loader.exec_module(scope)
mapped = scope.mapped_rows(pd.read_csv(scope.ADVERSE_EFFECTS, sep="\t"))
positive_rows = mapped[mapped.row_class == "positive"]
statements = human_worded_statements(positive_rows)
assembled = assemble(
    crosswalk_path=Path("docs/symptom_crosswalk.csv"), hpo_obo_path=Path("data/raw/hpo/hp.obo"),
    hpo_annotations_path=Path("data/raw/hpo/genes_to_phenotype.txt"), graph_directory=Path("data/releases/v0.4/graph_full"),
    sider_directory=None, chembl_directory=None, max_drug_targets=0,
    phenotype_hpoa_path=Path("data/raw/hpo/phenotype.hpoa"), reference_publication_dates_path=Path("docs/hpo_reference_publication_dates.json"),
    genes_to_disease_path=Path("data/raw/hpo/genes_to_disease.txt"), orphadata_product6_path=Path("data/raw/orphadata/en_product6.xml"),
    seed_gain_of_function_genes_positive=True, open_targets_scoped_rows_path=None)
reports = assembled.reports
items_with_a_positive_report = {(row.perturbation_id, row.symptom, row.relation) for row in reports[reports.report_value == 1].itertuples()}
gene_perturbation_ids = set(reports[reports.perturbation_type == "gene"].perturbation_id)
join_of_14_october = {(gene, direction): gene for gene in gene_perturbation_ids for direction in ("inhibition", "activation")}
before = reliability_reports(statements, items_with_a_positive_report, join_of_14_october)
after = reliability_reports(statements, items_with_a_positive_report, perturbations_of_target_by_direction(gene_perturbation_ids))
print("human-worded statements:", len(statements))
print("reports, every statement to the bare gene:", len(before), "| by direction:", len(after))
print("activation-statement reports before:", sum(1 for report in before if report["model_description"].startswith("activation")))
named_items = {("GABRA1", "depressed_mood"), ("HTR2A", "cognitive_impairment"), ("HTR2A", "psychosis"), ("SLC6A4", "anxiety")}
for label, rows in (("before", before), ("after", after)):
    print(label, sorted((row["perturbation_id"], row["symptom"], row["model_description"]) for row in rows if (row["perturbation_id"], row["symptom"]) in named_items))
directions_of_named = sorted({(statement.target, statement.symptom, statement.direction) for statement in statements
                              if (statement.target, statement.symptom) in named_items})
print("curated directions of the named items:", directions_of_named)
