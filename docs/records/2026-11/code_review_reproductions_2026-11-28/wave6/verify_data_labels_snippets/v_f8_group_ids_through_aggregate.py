"""F8 verification: drive aggregate_reports_to_observations itself (not a copy of line 399) with two drugs whose curated
targets share no gene, then merge_drugs_with_their_targets on the resulting group ids."""
import json
from pathlib import Path
from mechanistic_pathway_learning.evidence.evidence_reports import EvidenceReport, reports_to_dataframe
from mechanistic_pathway_learning.evidence.assemble_evidence_table import aggregate_reports_to_observations, drug_target_description
from mechanistic_pathway_learning.evidence.curated_drug_wiring import read_curated_mechanism_targets_from
from mechanistic_pathway_learning.evaluation.experiment_data import merge_drugs_with_their_targets

curated_targets = read_curated_mechanism_targets_from([Path("configs/psychiatric_drug_additions_v4_draft.csv"), Path("configs/curated_drug_targets.csv")])
solriamfetol, flupentixol = "RXCUI:2121751", "RXCUI:4495"

def drug_report(report_id, perturbation_id, node):
    return EvidenceReport(report_id=report_id, perturbation_id=perturbation_id, perturbation_type="drug", perturbation_label=perturbation_id,
                          symptom="anxiety", relation="induces", evidence_class="pharmacological", source="OnSIDES-v3.1.1", report_value=1,
                          source_record_id="x", source_record_label="", source_term_id="10002855", source_term_label="Anxiety",
                          evidence_code="label", model_description="human; drug label; curated targets ...", frequency=None, frequency_denominator=None,
                          placebo_flag=False, onset=None, sex=None, references="", pubmed_reference_count=0, evidence_date=None,
                          rubric_log_sample_size=0.0, rubric_frequency_known=0.0, rubric_evidence_code_pcs=0.0, rubric_evidence_code_tas=0.0,
                          rubric_evidence_code_iea=0.0, rubric_placebo_controlled=0.0, rubric_curated_synopsis=0.0,
                          perturbation_nodes=json.dumps([[node, -1.0, 1.0]]))

reports = reports_to_dataframe([drug_report("r1", solriamfetol, "PROTEIN:SLC6A3"), drug_report("r2", flupentixol, "PROTEIN:DRD2")])
targets_by_drug = {drug: drug_target_description(curated_targets[drug]) for drug in (solriamfetol, flupentixol)}  # what assemble() sets by setdefault under --curated-label-events
observations = aggregate_reports_to_observations(reports, "curated_synopsis_provenance", {}, set(), targets_by_drug)
print(observations[["perturbation_id", "group_id", "disease_cluster_id", "source"]].to_string())
node_ids = ["PROTEIN:SLC6A3", "PROTEIN:DRD2"]
merged = merge_drugs_with_their_targets(list(observations.perturbation_id), ["drug", "drug"], list(observations.disease_cluster_id), [[0], [1]], node_ids)
print("disease_cluster_and_targets groups:", dict(zip(observations.perturbation_id, merged)))
