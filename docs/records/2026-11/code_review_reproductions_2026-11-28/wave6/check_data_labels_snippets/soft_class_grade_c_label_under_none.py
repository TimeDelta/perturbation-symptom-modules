"""A soft-class (human_association, grade C) pair becomes a positive label under label_grades None or ('A','B','C').
Toy graph from tests/test_experiment_data_labels.py; code check only, no build or graph is read."""
import sys
import tempfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, "tests")
from test_experiment_data_labels import evidence_row, write_toy_graph  # noqa: E402

from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data  # noqa: E402

with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    write_toy_graph(root / "graph")
    (root / "evidence").mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0, grade="A", positive_report_count=1),
                  evidence_row("B", "psychosis", 0.0, grade="C", positive_report_count=1, evidence_class="human_association")]
                 ).to_parquet(root / "evidence" / "evidence_records.parquet", index=False)
    for label_grades in (("A", "B"), None, ("A", "B", "C")):
        data = load_experiment_data(root / "graph", root / "evidence", label_grades=label_grades)
        print(label_grades, dict(zip(data.perturbation_ids, data.outcomes[:, 0].tolist())))
