"""F7 verification: a trial-arm-only drug pair joined through --extra-reports aggregates to a grade C human_association record,
which soft_evidence_from_records takes with no interval test."""
import json
import pandas as pd
from mechanistic_pathway_learning.evidence.evidence_reports import EvidenceReport, reports_to_dataframe
from mechanistic_pathway_learning.evidence.assemble_evidence_table import aggregate_reports_to_observations
from mechanistic_pathway_learning.evidence.soft_priors import soft_evidence_from_records

trial = EvidenceReport(report_id="t1", perturbation_id="CID100000001", perturbation_type="drug", perturbation_label="drug one", symptom="insomnia",
                       relation="induces", evidence_class="human_association", source="ClinicalTrials-arms", report_value=1, source_record_id="NCT1",
                       source_record_label="", source_term_id="10022437", source_term_label="Insomnia", evidence_code="trial_arm",
                       model_description="human; trial arm; ChEMBL targets CHEMBL1:INHIBITOR", frequency=0.03, frequency_denominator=100,
                       placebo_flag=True, onset=None, sex=None, references="", pubmed_reference_count=0, evidence_date=None,
                       rubric_log_sample_size=0.0, rubric_frequency_known=1.0, rubric_evidence_code_pcs=0.0, rubric_evidence_code_tas=0.0,
                       rubric_evidence_code_iea=0.0, rubric_placebo_controlled=1.0, rubric_curated_synopsis=0.0,
                       perturbation_nodes=json.dumps([["GENE:X", -1.0, 1.0]]))
observations = aggregate_reports_to_observations(reports_to_dataframe([trial]), "curated_synopsis_provenance", {}, set())
print(observations[["perturbation_id", "evidence_class", "grade", "weight", "positive_report_count", "group_id"]].to_dict("records"))
print(soft_evidence_from_records(observations).to_dict("records"))
