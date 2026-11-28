"""Tests added on 28 November 2026 to kill mutants of mechanistic_pathway_learning/evaluation/experiment_data.py
(restrict_to_perturbations, read_lockbox and the label selection in load_experiment_data) that the existing tests let
survive (hand-made mutation testing; the table of mutants, and which test kills each, is in the working report of the
session of 28 November 2026, which is outside the repository). Each test checks what a docstring or a comment in the
module says. A three-gene toy graph and a hand-written label selection only.
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from mechanistic_pathway_learning.evaluation.experiment_data import (
    EVIDENCED_NEGATIVE_ARRAYS,
    load_experiment_data,
    read_lockbox,
    restrict_to_perturbations,
)

POSITIVE_PAIRS = [("A", "anxiety"), ("A", "fatigue"), ("B", "anxiety"), ("C", "fatigue")]


def write_toy_data(root: Path) -> tuple[Path, Path]:
    """Three genes on a five-node, four-edge graph (so no graph array has one entry per perturbation) and four positives."""
    graph, evidence = root / "graph", root / "evidence"
    graph.mkdir()
    evidence.mkdir()
    pd.DataFrame({"node_id": ["GENE:A", "GENE:B", "GENE:C", "R1", "R2"], "node_type": ["gene", "gene", "gene", "reaction", "reaction"],
                  "degree": [2.0, 1.0, 1.0, 3.0, 1.0], "is_currency": [False] * 5}).to_parquet(graph / "nodes.parquet", index=False)
    pd.DataFrame({"source_id": ["GENE:A", "GENE:B", "GENE:C", "GENE:A"], "target_id": ["R1", "R1", "R1", "R2"],
                  "relation_type": ["catalyzed_by"] * 4}).to_parquet(graph / "edges.parquet", index=False)
    (graph / "relation_types.json").write_text(json.dumps(["catalyzed_by"]))
    pd.DataFrame([{"perturbation_id": gene, "perturbation_type": "gene", "perturbation_label": gene, "group_id": gene, "symptom": symptom,
                   "relation": "induces", "grade": "A", "weight": 1.0, "in_metabolic_layer": True,
                   "perturbation_nodes": json.dumps([[f"GENE:{gene}", -1.0, 1.0]])} for gene, symptom in POSITIVE_PAIRS]
                 ).to_parquet(evidence / "evidence_records.parquet", index=False)
    return graph, evidence


def write_selection(path: Path, rows: list[tuple]) -> Path:
    """Rows of (perturbation_id, symptom, keep, counts_as_negative, masks_a_negative)."""
    pd.DataFrame(rows, columns=["perturbation_id", "symptom", "keep", "counts_as_negative", "masks_a_negative"]).to_parquet(path, index=False)
    return path


SELECTION_ROWS = [
    ("A", "anxiety", True, False, False),   # a kept positive
    ("A", "fatigue", False, False, False),  # a positive set aside: masked
    ("B", "anxiety", False, True, False),   # a positive never above placebo: relabelled a negative, still labelled
    ("B", "fatigue", False, True, False),   # the same on an unlabelled pair, naming no source: not placed
    ("C", "anxiety", False, False, True),   # grade C evidence only on an unlabelled pair: masked for soft evidence
    ("C", "fatigue", False, False, True),   # a masks_a_negative row on a positive: neither masks nor judges it
]


@pytest.fixture
def toy(tmp_path):
    graph, evidence = write_toy_data(tmp_path)
    selection = write_selection(tmp_path / "selection.parquet", SELECTION_ROWS)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        data = load_experiment_data(graph, evidence, label_selection=selection)
    return data, graph, evidence, selection, [str(warning.message) for warning in caught]


def cell(data, perturbation, symptom):
    return data.perturbation_ids.index(perturbation), data.symptoms.index(symptom)


def test_a_relabelled_negative_stays_labelled_and_is_marked_evidenced(toy) -> None:
    """The load_experiment_data docstring: a counts_as_negative row "is the one case in which a selection changes an
    outcome: the pair's outcome becomes 0 and it stays labelled, so it trains and scores as a negative. Such a pair is
    marked in evidenced_negative"; a never-above-placebo row "names none and, as before, counts only on a positive"."""
    data = toy[0]
    relabelled, unlabelled = cell(data, "B", "anxiety"), cell(data, "B", "fatigue")
    assert data.outcomes[relabelled] == 0.0 and data.weights[relabelled] == 0.0 and data.label_mask[relabelled]
    assert data.evidenced_negative[relabelled] and not data.evidenced_negative[unlabelled] and data.label_mask[unlabelled]
    assert data.label_selection_summary["positive_pairs_relabelled_as_negatives"] == 1
    assert data.label_selection_summary["selection_rows_not_matching_a_positive"] == 1  # the B fatigue row


def test_a_masks_a_negative_row_masks_an_unlabelled_pair_for_soft_evidence_and_leaves_a_positive_alone(toy) -> None:
    """A masks_a_negative row "masks a pair that is not a positive (grade C evidence only)", and masked_for_soft_evidence
    is "True where label_mask is False only because the pair's evidence is below the label grade"."""
    data = toy[0]
    grade_c_only, positive = cell(data, "C", "anxiety"), cell(data, "C", "fatigue")
    assert not data.label_mask[grade_c_only] and data.masked_for_soft_evidence[grade_c_only]
    assert data.label_mask[positive] and not data.masked_for_soft_evidence[positive] and data.outcomes[positive] == 1.0
    assert data.masked_for_soft_evidence.sum() == 1 and data.label_selection_summary["masked_negative_pairs"] == 1


def test_the_selection_summary_counts_the_positives_before_relabelling_and_the_kept_ones_after(toy) -> None:
    data, _, _, _, messages = toy
    summary = data.label_selection_summary
    assert summary["positive_pairs"] == 4  # every positive of the evidence, the relabelled one included
    assert summary["masked_pairs"] == 1  # A fatigue
    assert summary["kept_positive_pairs"] == 2  # A anxiety and C fatigue: A fatigue is masked and B anxiety relabelled
    # the masks_a_negative row on C fatigue judges no positive, so that positive is kept unjudged and said to be
    assert summary["positive_pairs_without_a_selection_row"] == 1
    assert any("1 positive pairs have no row" in message for message in messages)


def test_a_selection_without_counts_as_negative_rows_marks_no_evidenced_negative(tmp_path) -> None:
    """With no counts_as_negative row, evidenced_negative is None, which the trainer reads as "this label selection
    marks no never-above-placebo negative" (run_main_model.py)."""
    graph, evidence = write_toy_data(tmp_path)
    selection = tmp_path / "selection.parquet"
    pd.DataFrame({"perturbation_id": [gene for gene, _ in POSITIVE_PAIRS], "symptom": [symptom for _, symptom in POSITIVE_PAIRS],
                  "keep": [True] * 4}).to_parquet(selection, index=False)
    data = load_experiment_data(graph, evidence, label_selection=selection)
    assert data.evidenced_negative is None and data.label_mask.all()


def test_literature_grades_are_refused_as_labels(tmp_path) -> None:
    graph, evidence = write_toy_data(tmp_path)
    with pytest.raises(ValueError, match="literature grade"):
        load_experiment_data(graph, evidence, label_grades=("A", "D"))


def per_perturbation_fields(data) -> dict[str, int]:
    """Every field of data holding one entry per perturbation (the toy graph has five nodes and four edges, so a graph
    field never has three entries)."""
    count = len(data.perturbation_ids)
    lengths = {}
    for field in dataclasses.fields(data):
        value = getattr(data, field.name)
        if isinstance(value, np.ndarray) and value.ndim >= 1 and value.shape[0] == count or isinstance(value, list) and len(value) == count:
            lengths[field.name] = len(value)
    return lengths


def test_restrict_to_perturbations_cuts_every_per_perturbation_field_and_recounts_the_selection(toy) -> None:
    """restrict_to_perturbations: "Every [num_perturbations, ...] array, so restrict_to_perturbations slices them all. A
    field left out of this tuple keeps its full length" and breaks the first loss that multiplies it with outcomes. The
    summary's after_restriction counts are "over the rows kept"."""
    data = toy[0]
    shape = data.outcomes.shape
    filled = dataclasses.replace(
        data, placebo_negative_weight_matrix=np.full(shape, 2.0), evidenced_negative_power=np.full(shape, 0.5),
        perturbation_target_seeds=[np.array([index]) for index in range(3)], perturbation_parts=[["part"]] * 3,
        perturbation_seed_parts=[np.array([0])] * 3, **{name: np.zeros(shape) for name in EVIDENCED_NEGATIVE_ARRAYS})
    fields = per_perturbation_fields(filled)
    for name in ("evidenced_negative", "masked_for_soft_evidence", "label_mask", "perturbation_target_seeds", "perturbation_seed_parts", *EVIDENCED_NEGATIVE_ARRAYS):
        assert name in fields, name
    keep = np.array([True, False, True])  # A and C
    restricted = restrict_to_perturbations(filled, keep)
    assert {name: len(getattr(restricted, name)) for name in fields} == {name: 2 for name in fields}
    assert restricted.perturbation_ids == ["A", "C"]
    assert restricted.label_selection_summary["after_restriction"] == {
        "perturbations": 2, "positive_pairs": 3, "masked_pairs": 1, "masked_negative_pairs": 1, "kept_positive_pairs": 2}
    with pytest.raises(ValueError, match="one entry per perturbation"):
        restrict_to_perturbations(filled, np.array([True, False]))


def write_lockbox(path: Path, data, evidence_directory: Path, **change) -> Path:
    evidence_sha256 = hashlib.sha256((evidence_directory / "evidence_records.parquet").read_bytes()).hexdigest()
    path.write_text(json.dumps({"group_by": "gene", "label_selection_sha256": data.label_selection_summary["sha256"], "perturbation_ids": ["B"],
                                "evidence_records_sha256": evidence_sha256, **change}))
    return path


def test_read_lockbox_refuses_data_loaded_with_another_grouping_or_from_another_evidence_table(toy, tmp_path) -> None:
    """read_lockbox: "With group_by and evidence_directory (the arguments the data was loaded with) it also refuses data
    loaded with another grouping ... or from another evidence table"."""
    data, _, evidence, _, _ = toy
    lockbox = write_lockbox(tmp_path / "lockbox.json", data, evidence)
    assert read_lockbox(lockbox, data, "gene", evidence).tolist() == [False, True, False]
    with pytest.raises(ValueError, match="drawn with group_by 'gene'"):
        read_lockbox(lockbox, data, "disease_cluster", evidence)
    other_evidence = write_lockbox(tmp_path / "other_evidence.json", data, evidence, evidence_records_sha256="0" * 64)
    with pytest.raises(ValueError, match="was drawn on evidence 00000000"):
        read_lockbox(other_evidence, data, "gene", evidence)
    assert read_lockbox(other_evidence, data).tolist() == [False, True, False]  # without the loading arguments nothing is compared
