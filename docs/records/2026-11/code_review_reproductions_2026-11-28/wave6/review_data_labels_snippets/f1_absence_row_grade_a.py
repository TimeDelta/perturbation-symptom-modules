"""A gene pair whose only monogenic report asserts absence (0 of 5 patients) and whose only positive report is a
mouse knockout (class animal, grade D) is aggregated to a grade A row with positive_report_count 1, which
load_experiment_data keeps as a positive label."""
import json
import pandas as pd
from mechanistic_pathway_learning.evidence.evidence_reports import EvidenceReport, reports_to_dataframe
from mechanistic_pathway_learning.evidence.assemble_evidence_table import aggregate_reports_to_observations

def report(report_id, evidence_class, source, value, frequency, denominator, record_id):
    return EvidenceReport(report_id=report_id, perturbation_id="GENEX", perturbation_type="gene", perturbation_label="GENEX",
                          symptom="anxiety", relation="induces", evidence_class=evidence_class, source=source, report_value=value,
                          source_record_id=record_id, source_record_label="", source_term_id="HP:0000739", source_term_label="Anxiety",
                          evidence_code="PCS", model_description="", frequency=frequency, frequency_denominator=denominator,
                          placebo_flag=False, onset=None, sex=None, references="", pubmed_reference_count=0, evidence_date=None,
                          rubric_log_sample_size=0.0, rubric_frequency_known=0.0, rubric_evidence_code_pcs=0.0, rubric_evidence_code_tas=0.0,
                          rubric_evidence_code_iea=0.0, rubric_placebo_controlled=0.0, rubric_curated_synopsis=0.0,
                          perturbation_nodes=json.dumps([["gene:X", -1.0, 1.0]]))

reports = reports_to_dataframe([
    report("r1", "monogenic", "HPO-OMIM", 0, 0.0, 5, "OMIM:100000"),        # "0 of 5 patients": an absence report
    report("r2", "animal", "IMPC", 1, None, None, "MGI:knockout"),           # a knockout call: soft evidence, grade D
])
observations = aggregate_reports_to_observations(reports, "curated_synopsis_provenance", {}, set())
print(observations[["perturbation_id", "symptom", "evidence_class", "grade", "weight", "positive_report_count", "negative_report_count"]].to_string())
