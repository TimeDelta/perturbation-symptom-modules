"""F2 as assemble() builds it: the Open Targets rows are concatenated without a perturbation_nodes column
(load_open_targets_statements._reliability_report writes none), so when such a row is the pair's primary report
aggregate_reports_to_observations reads json.loads(NaN)."""
import json
import pandas as pd
from mechanistic_pathway_learning.evidence.evidence_reports import EvidenceReport, reports_to_dataframe
from mechanistic_pathway_learning.evidence.assemble_evidence_table import aggregate_reports_to_observations

animal = EvidenceReport(report_id="impc1", perturbation_id="GENEX", perturbation_type="gene", perturbation_label="GENEX", symptom="anxiety",
                        relation="induces", evidence_class="animal", source="IMPC", report_value=1, source_record_id="MGI:1", source_record_label="",
                        source_term_id="MP:1", source_term_label="", evidence_code="impc_significant", model_description="", frequency=None,
                        frequency_denominator=None, placebo_flag=False, onset=None, sex=None, references="", pubmed_reference_count=0,
                        evidence_date=None, rubric_log_sample_size=0.0, rubric_frequency_known=0.0, rubric_evidence_code_pcs=0.0,
                        rubric_evidence_code_tas=0.0, rubric_evidence_code_iea=0.0, rubric_placebo_controlled=0.0, rubric_curated_synopsis=0.0,
                        perturbation_nodes=json.dumps([["GENE:X", -1.0, 1.0]]))
open_targets_row = {"report_id": "OT|GENEX|inhibition|anxiety", "perturbation_id": "GENEX", "perturbation_type": "gene", "perturbation_label": "GENEX",
                    "symptom": "anxiety", "relation": "induces", "evidence_class": "open_targets", "source": "OpenTargets", "report_value": 1,
                    "source_record_id": "GENEX", "source_record_label": "", "source_term_id": "anxiety", "source_term_label": "", "evidence_code": "target_safety_review",
                    "model_description": "inhibition of GENEX", "frequency": None, "frequency_denominator": None, "placebo_flag": False, "onset": None, "sex": None,
                    "references": "", "pubmed_reference_count": 0, "evidence_date": None, "rubric_log_sample_size": 0.0, "rubric_frequency_known": 0.0,
                    "rubric_evidence_code_pcs": 0.0, "rubric_evidence_code_tas": 0.0, "rubric_evidence_code_iea": 0.0, "rubric_placebo_controlled": 0.0,
                    "rubric_curated_synopsis": 0.0}
reports = pd.concat([reports_to_dataframe([animal]), pd.DataFrame([open_targets_row])], ignore_index=True)  # as assemble() line 950 does
try:
    print(aggregate_reports_to_observations(reports, "curated_synopsis_provenance", {}, set())[["evidence_class", "grade", "weight"]])
except Exception as error:
    print(type(error).__name__, error)
