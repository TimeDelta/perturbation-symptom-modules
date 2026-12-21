"""Tests for amendment item 49: a label's frequency bounds travel with it, and only an equal pair sets a target.

A band states a range, so its midpoint is a number no label states. These tests fix the bounds on the report
table, their aggregation to the pair, the frequency_is_measured array the loader builds from them, and the
refusal that stops a frequency-target run on an evidence table written before the two columns existed.
"""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from mechanistic_pathway_learning.evaluation.experiment_data import (
    load_experiment_data,
    states_one_measured_frequency,
)
from mechanistic_pathway_learning.evidence.assemble_evidence_table import (
    aggregate_reports_to_observations,
    monogenic_label_frequency_bounds,
    pharmacological_label_frequency,
    pharmacological_label_frequency_bounds,
)
from mechanistic_pathway_learning.evidence.evidence_reports import (
    REPORT_COLUMNS,
    RubricWeightDefaults,
    reports_to_dataframe,
    rubric_weights_for_table,
)
from mechanistic_pathway_learning.evidence.load_drug_label_events import (
    DrugLabelEvent,
    SiderFrequencyRow,
    drug_label_reports,
)
from mechanistic_pathway_learning.evidence.load_monogenic_phenotype_annotations import (
    FREQUENCY_QUALIFIER_BOUNDS,
    FREQUENCY_QUALIFIER_MIDPOINTS,
    parse_frequency_qualifier,
    parse_frequency_qualifier_bounds,
)
from tests.test_experiment_data_labels import evidence_row, write_toy_graph

REGISTERED_GENE_THRESHOLD = 0.30  # the lower bound of HPO Frequent, the better_v1 selection's gene rule
REGISTERED_DRUG_THRESHOLD = 0.01  # 1 percent, the lower bound of SIDER common or frequent, the better_v1 drug rule
SIDER_WORD_BAND_BOUNDS = {  # docs/evidence_reports_spec.md, from SIDER 4.1's frequency_text vocabulary
    "postmarketing": (0.0, 0.001), "rare": (0.0, 0.001), "very rare": (0.0, 0.0001),
    "infrequent": (0.001, 0.01), "uncommon": (0.001, 0.01),
    "common": (0.01, 1.0), "frequent": (0.01, 1.0), "very common": (0.1, 1.0),
}


def sider_row(frequency_text: str, lower: float, upper: float, placebo: str = "", ordinal: int = 1) -> SiderFrequencyRow:
    return SiderFrequencyRow("CID1", "CID1", placebo, frequency_text, lower, upper, "C1", "Insomnia", ordinal)


def drug_event(frequency_rows: list[SiderFrequencyRow]) -> DrugLabelEvent:
    return DrugLabelEvent("CID1", "diazepam", 1, "Insomnia", "induces", target_symptom="insomnia",
                          meddra_cui="C1", frequency_rows=frequency_rows)


def test_the_two_bounds_are_columns_of_the_report_table() -> None:
    assert REPORT_COLUMNS[-2:] == ("frequency_lower", "frequency_upper")  # appended, as the three fields of 3 October were


def test_a_sider_report_carries_its_row_s_own_bounds() -> None:
    band, measured = sider_row("1-10%", 0.01, 0.10), sider_row("2%", 0.02, 0.02, ordinal=2)
    reports = drug_label_reports(drug_event([band, measured]), "human; drug label", "[]")
    assert [report.frequency for report in reports] == [pytest.approx(0.055), pytest.approx(0.02)]
    assert (reports[0].frequency_lower, reports[0].frequency_upper) == (pytest.approx(0.01), pytest.approx(0.10))
    assert (reports[1].frequency_lower, reports[1].frequency_upper) == (pytest.approx(0.02), pytest.approx(0.02))
    assert not states_one_measured_frequency(reports[0].frequency_lower, reports[0].frequency_upper)
    assert states_one_measured_frequency(reports[1].frequency_lower, reports[1].frequency_upper)


def test_a_label_text_report_states_no_frequency_and_no_bounds() -> None:
    report, = drug_label_reports(drug_event([]), "human; drug label", "[]")
    assert report.evidence_code == "label_text" and report.frequency is None
    assert report.frequency_lower is None and report.frequency_upper is None
    assert not states_one_measured_frequency(report.frequency_lower, report.frequency_upper)


def test_every_hpo_qualifier_has_the_bounds_its_midpoint_came_from() -> None:
    assert set(FREQUENCY_QUALIFIER_BOUNDS) == set(FREQUENCY_QUALIFIER_MIDPOINTS)
    for qualifier, (lower, upper) in FREQUENCY_QUALIFIER_BOUNDS.items():
        assert (lower + upper) / 2.0 == pytest.approx(FREQUENCY_QUALIFIER_MIDPOINTS[qualifier], abs=5e-3)
        assert parse_frequency_qualifier_bounds(qualifier) == (lower, upper)


def test_a_counted_frequency_states_one_measured_value_and_a_qualifier_a_band() -> None:
    assert parse_frequency_qualifier_bounds("3/5") == (pytest.approx(0.6), pytest.approx(0.6))
    assert parse_frequency_qualifier_bounds("25%") == (pytest.approx(0.25), pytest.approx(0.25))
    assert parse_frequency_qualifier_bounds("HP:0040282") == (0.30, 0.79)  # Frequent, a band
    assert parse_frequency_qualifier_bounds("-") is None and parse_frequency_qualifier_bounds("") is None
    # 1.0 is Obligate's midpoint and also a 5 of 5 patient fraction: the bounds are what tells them apart
    assert parse_frequency_qualifier("HP:0040280") == parse_frequency_qualifier("5/5") == 1.0
    assert states_one_measured_frequency(*parse_frequency_qualifier_bounds("5/5"))
    assert not states_one_measured_frequency(*parse_frequency_qualifier_bounds("HP:0040281"))


def test_neither_registered_threshold_falls_inside_a_band() -> None:
    """Why item 49 moves no pair of the better_v1 selection: each threshold is itself a band bound.

    A band that straddled a threshold would be kept on its midpoint and set aside on its lower bound, or the
    other way about, and the pinned selection file would have to be rebuilt.
    """
    for lower, upper in FREQUENCY_QUALIFIER_BOUNDS.values():
        assert not lower < REGISTERED_GENE_THRESHOLD < upper
    for lower, upper in SIDER_WORD_BAND_BOUNDS.values():
        assert not lower < REGISTERED_DRUG_THRESHOLD < upper


def test_a_pair_s_bounds_are_equal_only_when_every_report_behind_its_term_measured_one() -> None:
    def pharmacological(rows: list[tuple[str, float, float]]) -> pd.DataFrame:
        return pd.DataFrame([{"source_term_id": term, "evidence_code": "frequency", "frequency": (lower + upper) / 2.0,
                              "frequency_lower": lower, "frequency_upper": upper} for term, lower, upper in rows])

    measured_only = pharmacological([("C1", 0.02, 0.02), ("C1", 0.04, 0.04)])
    assert pharmacological_label_frequency(measured_only) == pytest.approx(0.03)
    assert pharmacological_label_frequency_bounds(measured_only) == (pytest.approx(0.03), pytest.approx(0.03))

    one_band = pharmacological([("C1", 0.02, 0.02), ("C1", 0.01, 1.0)])
    assert pharmacological_label_frequency(one_band) == pytest.approx(0.2625)
    lower, upper = pharmacological_label_frequency_bounds(one_band)
    assert (lower, upper) == (pytest.approx(0.015), pytest.approx(0.51)) and lower < upper
    assert (lower + upper) / 2.0 == pytest.approx(pharmacological_label_frequency(one_band))  # the mean of midpoints is the midpoint of the mean bounds

    # the bounds follow the term that won the maximum, not the whole pair
    two_terms = pharmacological([("C1", 0.02, 0.02), ("C2", 0.01, 1.0)])
    assert pharmacological_label_frequency(two_terms) == pytest.approx(0.505)
    assert pharmacological_label_frequency_bounds(two_terms) == (pytest.approx(0.01), pytest.approx(1.0))


def test_a_gene_pair_takes_the_bounds_of_the_annotation_that_set_its_frequency() -> None:
    annotations = pd.DataFrame([
        {"frequency": 0.6, "frequency_lower": 0.6, "frequency_upper": 0.6},  # 3 of 5 patients
        {"frequency": 0.895, "frequency_lower": 0.80, "frequency_upper": 0.99},  # Very frequent, the largest
    ])
    assert monogenic_label_frequency_bounds(annotations) == (pytest.approx(0.80), pytest.approx(0.99))
    assert monogenic_label_frequency_bounds(annotations.iloc[:1]) == (pytest.approx(0.6), pytest.approx(0.6))


def test_a_report_table_without_the_columns_states_no_bounds_at_all() -> None:
    older = pd.DataFrame([{"source_term_id": "C1", "evidence_code": "frequency", "frequency": 0.055}])
    assert pharmacological_label_frequency(older) == pytest.approx(0.055)
    assert pharmacological_label_frequency_bounds(older) == (None, None)
    assert monogenic_label_frequency_bounds(pd.DataFrame([{"frequency": 0.545}])) == (None, None)


def test_the_assembled_observation_carries_the_bounds_of_its_reports() -> None:
    reports = drug_label_reports(drug_event([sider_row("1-10%", 0.01, 0.10)]), "human; drug label", "[]")
    table = reports_to_dataframe(reports)
    table["rubric_weight"] = rubric_weights_for_table(table, RubricWeightDefaults())
    row = aggregate_reports_to_observations(table, "curated_synopsis_provenance", {}, set()).iloc[0]
    assert row.label_frequency == pytest.approx(0.055)
    assert (row.label_frequency_lower, row.label_frequency_upper) == (pytest.approx(0.01), pytest.approx(0.10))
    assert not states_one_measured_frequency(row.label_frequency_lower, row.label_frequency_upper)


def frequency_evidence(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([
        evidence_row("A", "psychosis", 1.0, label_frequency=0.545, label_frequency_lower=0.30, label_frequency_upper=0.79),
        evidence_row("B", "psychosis", 1.0, label_frequency=0.545, label_frequency_lower=0.545, label_frequency_upper=0.545),
    ]).to_parquet(directory / "evidence_records.parquet", index=False)


def test_the_loader_marks_a_measured_frequency_and_leaves_a_band_unmarked(tmp_path: Path) -> None:
    write_toy_graph(tmp_path / "graph")
    frequency_evidence(tmp_path / "evidence")
    data = load_experiment_data(tmp_path / "graph", tmp_path / "evidence")
    assert data.perturbation_ids == ["A", "B"]
    assert data.frequencies.ravel().tolist() == [pytest.approx(0.545), pytest.approx(0.545)]  # unchanged: the column still carries the midpoint
    assert data.frequency_is_measured.ravel().tolist() == [False, True]  # A states the band HPO Frequent, B a counted 0.545


def test_the_loader_marks_nothing_when_the_table_predates_the_two_columns(tmp_path: Path) -> None:
    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0, label_frequency=0.545)]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory)
    assert data.frequencies.ravel().tolist() == [pytest.approx(0.545)]
    assert data.frequency_is_measured.ravel().tolist() == [False]  # a band and a measurement cannot be told apart, so neither sets a target


def test_the_frequency_target_arms_read_the_measured_rows_alone(tmp_path: Path) -> None:
    from experiments.run_main_model import check_frequency_targets_are_measurable, measured_frequencies_only

    write_toy_graph(tmp_path / "graph")
    frequency_evidence(tmp_path / "evidence")
    data = load_experiment_data(tmp_path / "graph", tmp_path / "evidence")
    measured = measured_frequencies_only(data)
    assert np.isnan(measured[0, 0]) and measured[1, 0] == pytest.approx(0.545)
    check_frequency_targets_are_measurable(data, SimpleNamespace(positive_target_from_frequency=True))  # one measured row is enough


def test_a_frequency_target_run_is_refused_on_a_table_without_bounds(tmp_path: Path) -> None:
    from experiments.run_main_model import check_frequency_targets_are_measurable, measured_frequencies_only

    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0, label_frequency=0.545)]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory)
    assert np.isnan(measured_frequencies_only(data)).all()
    with pytest.raises(ValueError, match="no measured frequency to read"):
        check_frequency_targets_are_measurable(data, SimpleNamespace(positive_target_from_frequency=True))
    check_frequency_targets_are_measurable(data, SimpleNamespace(positive_target_from_frequency=False))  # the flag is off: nothing reads the column


def test_a_pair_turned_into_a_labelled_negative_keeps_no_measured_frequency(tmp_path: Path) -> None:
    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0, label_frequency=0.02, label_frequency_lower=0.02, label_frequency_upper=0.02)]).to_parquet(
        evidence_directory / "evidence_records.parquet", index=False)
    selection = pd.DataFrame({"perturbation_id": ["A"], "symptom": ["psychosis"], "perturbation_type": ["gene"],
                             "label_frequency": [0.02], "keep": [True], "reason": ["kept"], "counts_as_negative": [True]})
    selection_path = evidence_directory / "selection.parquet"
    selection.to_parquet(selection_path, index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory, label_selection=selection_path)
    assert data.outcomes.ravel().tolist() == [0.0] and bool(data.evidenced_negative.ravel()[0])
    assert data.frequency_is_measured.ravel().tolist() == [False] and np.isnan(data.frequencies.ravel()[0])


def test_the_bounds_travel_with_the_rows_through_a_json_round_trip(tmp_path: Path) -> None:
    """The report table is written to parquet and read back by the assembler, so the dtypes must survive it."""
    reports = drug_label_reports(drug_event([sider_row("1-10%", 0.01, 0.10), sider_row("2%", 0.02, 0.02, ordinal=2)]), "human; drug label", "[]")
    table = reports_to_dataframe(reports)
    assert table.frequency_lower.dtype == np.dtype("float64") and table.frequency_upper.dtype == np.dtype("float64")
    path = tmp_path / "reports.parquet"
    table.to_parquet(path, index=False)
    read_back = pd.read_parquet(path)
    assert read_back.frequency_lower.tolist() == [pytest.approx(0.01), pytest.approx(0.02)]
    assert read_back.frequency_upper.tolist() == [pytest.approx(0.10), pytest.approx(0.02)]
    assert json.loads(json.dumps(read_back.frequency_upper.tolist())) == [pytest.approx(0.10), pytest.approx(0.02)]
