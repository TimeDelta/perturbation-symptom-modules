"""F1 verification: run the real assemble() as the v4 step calls it (seed_gain_of_function_genes_positive, the Open
Targets scoped rows, coarse crosswalk docs/symptom_crosswalk.csv), without the drug sources (absent from this disk),
on the v0.4 release graph_full nodes (data/processed/graph_full is not on this disk). Then read, for every Open
Targets report the assembler appended, the sign the joined perturbation is seeded with."""
import importlib.util
import json
import sys
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.evidence.assemble_evidence_table import assemble

scratch_directory = Path(sys.argv[1])
specification = importlib.util.spec_from_file_location("scope", "experiments/scope_open_targets_symptom_labels.py")
scope = importlib.util.module_from_spec(specification)
specification.loader.exec_module(scope)
mapped = scope.mapped_rows(pd.read_csv(scope.ADVERSE_EFFECTS, sep="\t"))
scoped_rows_path = scratch_directory / "open_targets_symptom_rows.parquet"
mapped[mapped.row_class == "positive"].to_parquet(scoped_rows_path, index=False)

for seed_flag in (True, False):
    assembled = assemble(
        crosswalk_path=Path("docs/symptom_crosswalk.csv"), hpo_obo_path=Path("data/raw/hpo/hp.obo"),
        hpo_annotations_path=Path("data/raw/hpo/genes_to_phenotype.txt"), graph_directory=Path("data/releases/v0.4/graph_full"),
        sider_directory=None, chembl_directory=None, max_drug_targets=0,
        phenotype_hpoa_path=Path("data/raw/hpo/phenotype.hpoa"), reference_publication_dates_path=Path("docs/hpo_reference_publication_dates.json"),
        genes_to_disease_path=Path("data/raw/hpo/genes_to_disease.txt"), orphadata_product6_path=Path("data/raw/orphadata/en_product6.xml"),
        seed_gain_of_function_genes_positive=seed_flag, open_targets_scoped_rows_path=scoped_rows_path)
    reports = assembled.reports
    seeded_sign_of_perturbation = {}
    for row in reports[(reports.perturbation_type == "gene") & (reports.evidence_class == "monogenic")].itertuples():
        seeded_sign_of_perturbation.setdefault(row.perturbation_id, set()).add(json.loads(row.perturbation_nodes)[0][1])
    open_targets_reports = reports[reports.evidence_class == "open_targets"]
    print(f"\n=== seed_gain_of_function_genes_positive={seed_flag}")
    print("genes seeded +1:", len(assembled.genes_seeded_as_gain_of_function), sorted(assembled.genes_seeded_as_gain_of_function))
    print("open_targets reports appended:", len(open_targets_reports))
    for row in open_targets_reports.sort_values(["perturbation_id", "symptom"]).itertuples():
        signs = seeded_sign_of_perturbation.get(row.perturbation_id)
        direction = row.source_record_label.split()[-1]
        wrong = (direction == "inhibition" and signs == {1.0}) or (direction == "activation" and signs == {-1.0})
        print(f"  {row.perturbation_id:10s} {row.symptom:28s} {row.model_description:28s} seeded {sorted(signs)}{'   <-- direction disagrees with the seed' if wrong else ''}")
    seeded_plus_one = set(assembled.genes_seeded_as_gain_of_function)
    statements_on_plus_one = mapped[(mapped.row_class == "positive") & mapped.target.isin(seeded_plus_one)][["target", "direction", "target_symptom"]].drop_duplicates()
    print("positive scoped statements on genes seeded +1:\n", statements_on_plus_one.to_string(index=False))
