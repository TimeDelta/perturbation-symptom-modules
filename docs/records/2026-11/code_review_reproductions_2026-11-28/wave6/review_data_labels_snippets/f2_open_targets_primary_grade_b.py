"""A gene pair carried by a mouse knockout (class animal) to which an Open Targets statement joins (it joins any item
with a positive report) takes open_targets as its primary class; evidence_record_from_positive_reports has no branch
for that class and builds a pharmacological record with cns_penetrant and has_dominant_target True, so the pair is
graded B at weight 0.6, a label, where the assembler's docstring says the class reaches "no grade and no label"."""
import json
from mechanistic_pathway_learning.evidence.evidence_reports import EvidenceReport, reports_to_dataframe
from mechanistic_pathway_learning.evidence.assemble_evidence_table import aggregate_reports_to_observations

def report(report_id, evidence_class, source, value):
    return EvidenceReport(report_id=report_id, perturbation_id="GENEX", perturbation_type="gene", perturbation_label="GENEX",
                          symptom="anxiety", relation="induces", evidence_class=evidence_class, source=source, report_value=value,
                          source_record_id="X", source_record_label="", source_term_id="anxiety", source_term_label="",
                          evidence_code="other", model_description="", frequency=None, frequency_denominator=None,
                          placebo_flag=False, onset=None, sex=None, references="", pubmed_reference_count=0, evidence_date=None,
                          rubric_log_sample_size=0.0, rubric_frequency_known=0.0, rubric_evidence_code_pcs=0.0, rubric_evidence_code_tas=0.0,
                          rubric_evidence_code_iea=0.0, rubric_placebo_controlled=0.0, rubric_curated_synopsis=0.0,
                          perturbation_nodes=json.dumps([["gene:X", -1.0, 1.0]]))

for classes in (["animal", "open_targets"], ["literature", "open_targets"], ["animal"]):
    reports = reports_to_dataframe([report(f"r{index}", evidence_class, {"animal": "IMPC", "open_targets": "OpenTargets-safety", "literature": "PubTator3-cause"}[evidence_class], 1)
                                    for index, evidence_class in enumerate(classes)])
    observations = aggregate_reports_to_observations(reports, "curated_synopsis_provenance", {}, set())
    print(classes, observations[["evidence_class", "grade", "weight", "positive_report_count"]].to_dict("records"))
