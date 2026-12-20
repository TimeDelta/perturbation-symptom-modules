"""Amendment item 47: a label-derived positive carries the false-report rate its placebo-controlled comparisons
measure, and a pair no comparison covers carries its symptom's fallback.

The owner ruled it on 20 December 2026 ("Correction 1, the weighting", and on the fallback "Yes, per symptom"). Until
then b was 0 for every pair, so a drug whose label row sits at placebo cost the fit exactly what a drug whose row does
not cost.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np
import pytest

from mechanistic_pathway_learning.models.positive_unlabelled_likelihood import (
    FALSE_REPORT_SHRINKAGE_ROWS,
    false_report_rate_matrix,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from run_main_model import (  # noqa: E402  (the experiments directory is on the path from the line above)
    LABEL_FALSE_REPORT_RATE_FILE_COLUMNS,
    REGISTERED_LABEL_FALSE_REPORT_RATES,
    label_false_report_rate_matrix,
)

TYPES = ["drug", "drug", "drug", "gene"]
ALL_ROWS = np.arange(len(TYPES))


def rates_file(directory: Path, rows: str) -> Path:
    path = directory / "label_false_report_rates.csv"
    path.write_text("perturbation_id,symptom,rate,comparisons,participants\n" + rows)
    return path


def measured(values: dict[tuple[int, int], float], shape: tuple[int, int] = (4, 3)) -> np.ndarray:
    matrix = np.full(shape, np.nan)
    for (row, column), value in values.items():
        matrix[row, column] = value
    return matrix


def test_the_file_fills_only_the_pairs_it_names(tmp_path: Path) -> None:
    matrix, summary = label_false_report_rate_matrix(
        rates_file(tmp_path, "D1,insomnia,0.62,2,400\nD2,fatigue,0.1,1,80\n"), ["D1", "D2"], ["insomnia", "fatigue"])
    assert matrix[0, 0] == pytest.approx(0.62) and matrix[1, 1] == pytest.approx(0.1)
    assert np.isnan(matrix[0, 1]) and np.isnan(matrix[1, 0])
    assert summary["pairs_matched"] == 2 and summary["pairs_not_in_this_evidence_table"] == []


def test_a_pair_the_evidence_table_no_longer_holds_is_counted_rather_than_applied(tmp_path: Path) -> None:
    matrix, summary = label_false_report_rate_matrix(
        rates_file(tmp_path, "D1,insomnia,0.62,2,400\nDROPPED,fatigue,0.7,1,50\n"), ["D1"], ["insomnia"])
    assert summary["pairs_matched"] == 1 and summary["pairs_not_in_this_evidence_table_count"] == 1
    assert matrix.shape == (1, 1)


def test_a_file_that_matches_no_pair_is_refused_as_the_wrong_file(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="wrong file"):
        label_false_report_rate_matrix(rates_file(tmp_path, "DROPPED,insomnia,0.62,2,400\n"), ["D1"], ["insomnia"])


@pytest.mark.parametrize("rate", ["1.0", "-0.1"])
def test_a_rate_outside_the_unit_interval_is_refused(tmp_path: Path, rate: str) -> None:
    with pytest.raises(ValueError, match=r"lies in \[0, 1\)"):
        label_false_report_rate_matrix(rates_file(tmp_path, f"D1,insomnia,{rate},2,400\n"), ["D1"], ["insomnia"])


def test_a_measured_pair_keeps_its_own_rate_and_the_rest_take_their_symptom_fallback() -> None:
    matrix, record = false_report_rate_matrix(measured({(0, 0): 0.9, (1, 0): 0.7, (0, 1): 0.1}), TYPES, {}, ALL_ROWS, 3)
    overall = (0.9 + 0.7 + 0.1) / 3
    assert matrix[0, 0] == pytest.approx(0.9) and matrix[1, 0] == pytest.approx(0.7) and matrix[0, 1] == pytest.approx(0.1)
    # two measured rows for symptom 0, so its fallback sits 2 / (2 + 9) of the way from the overall mean to their mean
    assert matrix[2, 0] == pytest.approx((2 * 0.8 + FALSE_REPORT_SHRINKAGE_ROWS * overall) / (2 + FALSE_REPORT_SHRINKAGE_ROWS))
    assert matrix[1, 1] == pytest.approx((1 * 0.1 + FALSE_REPORT_SHRINKAGE_ROWS * overall) / (1 + FALSE_REPORT_SHRINKAGE_ROWS))
    assert matrix[0, 2] == pytest.approx(overall), "a symptom with no measured row takes the overall mean"
    assert record["pairs_measured"] == 3 and record["pairs_on_a_symptom_fallback"] == 6
    assert record["perturbation_types_covered"] == ["drug"]


def test_a_perturbation_type_the_file_does_not_reach_keeps_its_own_rate() -> None:
    matrix, _ = false_report_rate_matrix(measured({(0, 0): 0.9}), TYPES, {"gene": 0.02}, ALL_ROWS, 3)
    assert matrix[3] == pytest.approx([0.02] * 3), "the gene rows carry no label trials, so --false-report-rate still sets them"
    assert matrix[1, 0] != pytest.approx(0.02), "the drug rows the file covers take the symptom fallback instead"


def test_without_a_file_every_pair_keeps_the_rate_of_its_type() -> None:
    matrix, record = false_report_rate_matrix(None, TYPES, {"gene": 0.02}, ALL_ROWS, 3)
    assert (matrix[:3] == 0.0).all() and matrix[3] == pytest.approx([0.02] * 3)
    assert record["rule"] == "per type" and record["pairs_measured"] == 0


def test_the_fallback_is_taken_on_the_fit_rows_alone() -> None:
    """A held-out pair's own rate is read from its label, which the fit sees; its trial data must not reach the
    objective through another pair's fallback."""
    values = measured({(0, 0): 0.9, (2, 0): 0.1})
    on_fit, held_out = false_report_rate_matrix(values, TYPES, {}, np.array([0, 1]), 3)[0], \
        false_report_rate_matrix(values, TYPES, {}, ALL_ROWS, 3)[0]
    assert on_fit[1, 0] == pytest.approx(0.9), "row 2 is held out, so only row 0's rate sets symptom 0's fallback"
    assert held_out[1, 0] == pytest.approx(0.5), "with both rows in the fit the fallback sits between them"
    assert on_fit[2, 0] == pytest.approx(0.1), "the held-out pair still carries its own measured rate"


def test_the_registered_file_is_the_one_the_amendment_describes() -> None:
    with REGISTERED_LABEL_FALSE_REPORT_RATES.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert [column for column in LABEL_FALSE_REPORT_RATE_FILE_COLUMNS if column not in rows[0]] == []
    rates = [float(row["rate"]) for row in rows]
    assert rows and all(0.0 <= rate < 1.0 for rate in rates)
    assert len({(row["perturbation_id"], row["symptom"]) for row in rows}) == len(rows), "one row per pair"
    assert all(int(row["comparisons"]) >= 1 for row in rows), "a rate rests on at least one comparison"
