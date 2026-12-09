"""Aggregate the v0.4 release's report table (data/releases/v0.4/evidence_full/evidence_reports.parquet, history: the
graph and tables of 6 October 2026) with primary_report as it was at 7d0003c and as it is on this branch, and compare.
A code-equivalence check only: it says nothing about the current graph."""
import sys

import pandas as pd

import mechanistic_pathway_learning.evidence.assemble_evidence_table as assembler
from mechanistic_pathway_learning.evidence.assemble_evidence_table import EVIDENCE_CLASS_RANK

reports = pd.read_parquet(sys.argv[1])
new_primary_report = assembler.primary_report


def primary_report_at_7d0003c(pair_reports: pd.DataFrame) -> pd.Series:
    ranks = pair_reports.evidence_class.map(lambda name: EVIDENCE_CLASS_RANK.get(str(name), len(EVIDENCE_CLASS_RANK)))
    return pair_reports.loc[ranks.idxmin()]


clusters = assembler.disease_cluster_ids_from_reports(reports)
outputs = {}
for name, function in (("at_7d0003c", primary_report_at_7d0003c), ("branch", new_primary_report)):
    assembler.primary_report = function
    outputs[name] = assembler.aggregate_reports_to_observations(reports, "curated_synopsis_provenance", clusters, set())
assembler.primary_report = new_primary_report
old, new = outputs["at_7d0003c"], outputs["branch"]
print("rows", len(old), len(new))
pd.testing.assert_frame_equal(old, new)
print("identical: every column of every row")
