"""A trial-arm excess whose interval does not support it (lower bound below 0) is left out by
soft_evidence_from_reports, but once the trial table has joined the evidence table through --extra-reports (the route
fetch_clinicaltrials_adverse_events.py documents) its grade-C record enters through soft_evidence_from_records with no
interval test, and a supported arm passed both ways is summed twice by resolve_pairs."""
import pandas as pd
from mechanistic_pathway_learning.evidence.soft_priors import read_tiers, resolve_pairs, soft_evidence_from_records, soft_evidence_from_reports

reports = pd.DataFrame([
    {"report_id": "t1", "perturbation_id": "DRUG1", "symptom": "insomnia", "relation": "induces", "evidence_class": "human_association",
     "source": "ClinicalTrials-arms", "report_value": 1, "source_record_id": "NCT1", "references": "", "risk_difference_lower_95": -0.01, "risk_difference_upper_95": 0.04},
    {"report_id": "t2", "perturbation_id": "DRUG2", "symptom": "insomnia", "relation": "induces", "evidence_class": "human_association",
     "source": "ClinicalTrials-arms", "report_value": 1, "source_record_id": "NCT2", "references": "", "risk_difference_lower_95": 0.02, "risk_difference_upper_95": 0.09},
])
records = pd.DataFrame([  # the evidence_records rows the assembler writes for the same two pairs (grade C, class human_association)
    {"perturbation_id": drug, "symptom": "insomnia", "relation": "induces", "evidence_class": "human_association", "grade": "C",
     "positive_report_count": 1, "negative_report_count": 0, "distinct_pubmed_reference_count": None, "source": "ClinicalTrials-arms"}
    for drug in ("DRUG1", "DRUG2")])
counts = {}
from_reports = soft_evidence_from_reports(reports, "induces", counts)
print("from reports:", from_reports[["perturbation_id", "n_distinct"]].to_dict("records"), counts)
resolved = resolve_pairs(pd.concat([soft_evidence_from_records(records), from_reports], ignore_index=True), read_tiers())
print(resolved.pairs[["perturbation_id", "n_distinct", "strength"]].to_string())
