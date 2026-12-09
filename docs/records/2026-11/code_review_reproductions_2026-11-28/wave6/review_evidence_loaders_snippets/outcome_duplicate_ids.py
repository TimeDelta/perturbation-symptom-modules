"""Two outcome measures of one study on the same scale with the same verdict: do they share a report_id?"""
from mechanistic_pathway_learning.evidence import clinical_trial_outcomes as outcomes
import re

rule = outcomes.ScaleRule(re.compile("HAM-?D", re.I), "HAM-D", "depressed_mood", True, "")
def measure(title, drug_mean, placebo_mean):
    return {"title": title, "paramType": "LEAST_SQUARES_MEAN", "dispersionType": "Standard Deviation",
            "groups": [{"id": "OG000", "title": "Examplone"}, {"id": "OG001", "title": "Placebo"}],
            "denoms": [{"units": "Participants", "counts": [{"groupId": "OG000", "value": "150"}, {"groupId": "OG001", "value": "150"}]}],
            "classes": [{"categories": [{"measurements": [{"groupId": "OG000", "value": str(drug_mean), "spread": "6"},
                                                          {"groupId": "OG001", "value": str(placebo_mean), "spread": "6"}]}]}]}
study = {"protocolSection": {"identificationModule": {"nctId": "NCT00000001", "briefTitle": "Examplone in depression"}},
         "resultsSection": {"outcomeMeasuresModule": {"outcomeMeasures": [measure("Change in HAM-D total at week 4", -8, -5),
                                                                          measure("Change in HAM-D total at week 8", -11, -7)]}}}
rows, counts = outcomes.build_reports([study], "examplone", {"perturbation_id": "CID1", "perturbation_label": "examplone"}, [rule])
print(counts)
print([row["report_id"] for row in rows])
