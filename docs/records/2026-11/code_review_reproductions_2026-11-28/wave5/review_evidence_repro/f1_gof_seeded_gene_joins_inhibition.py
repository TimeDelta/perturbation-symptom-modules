"""F1: on a table built with --seed-gain-of-function-genes-positive (the v4 call of scripts/rebuild_data_layer.sh),
a gene seeded +1 under its bare symbol still takes the Open Targets *inhibition* statements."""
import json
import pandas as pd
from collections import defaultdict
from mechanistic_pathway_learning.evidence.gene_disease_association_types import genes_with_gain_of_function_associations_only
from mechanistic_pathway_learning.evidence.load_open_targets_statements import (
    CuratedStatement, perturbations_of_target_by_direction, reliability_reports)

# the v0.4 release report table, recomputing which genes v4's --seed-gain-of-function-genes-positive seeds +1
reports = pd.read_parquet("data/releases/v0.4/evidence_full/evidence_reports.parquet")
causal = reports[(reports.perturbation_type == "gene") & (reports.rubric_causal_association == 1.0)]
types_by_gene = defaultdict(set)
for row in causal.itertuples():
    types_by_gene[row.perturbation_id].add(row.association_type)
seeded_plus_one = genes_with_gain_of_function_associations_only(types_by_gene)
print("genes v4 seeds +1 under their bare symbol:", len(seeded_plus_one), "GRIN2D" in seeded_plus_one)

items_with_a_positive_report = {(r.perturbation_id, r.symptom, r.relation) for r in reports[reports.report_value == 1].itertuples()}
gene_perturbation_ids = set(reports[reports.perturbation_type == "gene"].perturbation_id)
joins = perturbations_of_target_by_direction(gene_perturbation_ids)
print("(GRIN2D, inhibition) joins:", joins.get(("GRIN2D", "inhibition")), "| (GRIN2D, activation) joins:", joins.get(("GRIN2D", "activation")))
statement = CuratedStatement("GRIN2D", "inhibition", "cognitive_impairment", "cognitive deficit", "PMID:1")
(report,) = reliability_reports([statement], items_with_a_positive_report, joins)
print("report:", report["perturbation_id"], report["symptom"], "|", report["model_description"],
      "| the perturbation it joins is seeded", "+1 (gain of function) on v4" if report["perturbation_id"] in seeded_plus_one else "-1")
