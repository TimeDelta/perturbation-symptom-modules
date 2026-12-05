"""Checks of test 3 of decision 9.162: the trial item-effect input format, its loader and its scoring
(mechanistic_pathway_learning/evaluation/trial_item_effects.py), and the run script
(experiments/run_trial_item_effects_test.py).

Every row here is synthetic or fictional: no real compound, guideline or trial is named. The checks that matter most
are that a planted truth is recovered (exactly when the item effects are coded from derived relief itself, and in the
planted world, where they are coded from a planted truth computed apart from derived relief, with noise and an item
effect every compound shares), and that shuffled inputs score at chance with p-values that are not too small too often.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pytest
from scipy.stats import kendalltau, pearsonr, spearmanr

from experiments.run_trial_item_effects_test import compounds_shuffled, items_shuffled, main
from mechanistic_pathway_learning.evaluation import synthetic_treatment_world as world_module
from mechanistic_pathway_learning.evaluation.treatment_differentiation import InputFormatError, ReliefReadout, write_rows
from mechanistic_pathway_learning.evaluation.trial_item_effects import (
    CHOICE_PROPOSALS,
    TRIAL_ITEM_COLUMNS,
    TrialItemScoring,
    correlations,
    every_choice,
    load_trial_item_rows,
    score_trial_item_effects,
)

FICTIONAL_KEY = "fictional_trial_report_2099"


def three_symptom_readout() -> ReliefReadout:
    """Module 0 induces X0, module 1 X1, both induce X2 half as strongly; A opposes module 0, B module 1, Z nothing."""
    drive = np.array([[-3.0, 0.0], [0.0, -3.0], [0.0, 0.0]])
    links = np.array([[0.9, 0.0, 0.45], [0.0, 0.9, 0.45]])
    return ReliefReadout(("A", "B", "Z"), ("X0", "X1", "X2"), drive, links, np.full(3, 0.05), "fictional readout", "synthetic", True)


def item_row(analysis: str, compound: str, item: str, symptoms: str, effect: float, comparator: str = "placebo",
             improvement_is: str = "positive", **overrides) -> dict:
    base = {"analysis_id": analysis, "trial_id": f"trial of {analysis}", "compound_id": compound,
            "arm_as_written": f"fictional {compound}", "comparator": comparator, "comparator_as_written": f"fictional {comparator}",
            "timepoint": "end", "scale": "fictional scale", "item": item, "symptom_ids": symptoms, "effect": f"{effect:g}",
            "effect_measure": "mean_difference", "improvement_is": improvement_is, "standard_error": "", "n_arm": "",
            "n_comparator": "", "source": "synthetic", "locator": "a test", "quote": "", "read_on": "", "read_by": "",
            "saved_copy": "", "second_sources": "", "note": ""}
    return {**base, **overrides}


def sourced(**overrides) -> dict:
    return {"source": FICTIONAL_KEY, "locator": "fictional table 2", "quote": "fictional words", "read_on": "2026-12-01",
            "read_by": "a fictional pass", **overrides}


def analysis_rows(analysis: str, compound: str, effects: list[float], **keywords) -> list[dict]:
    return [item_row(analysis, compound, f"item {i}", symptom, effect, **keywords)
            for i, (symptom, effect) in enumerate(zip(("X0", "X1", "X2"), effects))]


def loaded(tmp_path: Path, rows: list[dict], readout: ReliefReadout | None = None, bibliography: set[str] | None = None):
    path = tmp_path / "rows.csv"
    write_rows(path, TRIAL_ITEM_COLUMNS, rows)
    return load_trial_item_rows(path, readout, bibliography)


# ---------------------------------------------------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------------------------------------------------

def test_the_synthetic_rows_load_without_a_rejection(tmp_path):
    world = world_module.planted_world(0)
    rows = world_module.synthetic_trial_rows(world)
    result = loaded(tmp_path, rows, world.readout)
    assert result.synthetic and not result.rejected and len(result.rows) == len(rows)
    assert {row["comparator"] for row in rows} - {"placebo"}  # some analyses have an active comparator
    assert {row["improvement_is"] for row in rows} == {"positive", "negative"}
    assert all(row["compound_id"].startswith("SYN_C") and row["trial_id"].startswith("SYN_TRIAL") for row in rows)


def test_a_defect_of_the_file_is_refused_as_a_whole(tmp_path):
    rows = analysis_rows("S1", "A", [3, 0, 1])
    mixed = [rows[0], {**rows[1], **sourced()}, rows[2]]
    with pytest.raises(InputFormatError):
        loaded(tmp_path, mixed)
    path = tmp_path / "unknown.csv"
    write_rows(path, TRIAL_ITEM_COLUMNS, rows)
    path.write_text(path.read_text().replace("note\n", "note,dose\n", 1))
    with pytest.raises(InputFormatError):
        load_trial_item_rows(path)


def test_every_rejected_row_is_reported_with_every_reason(tmp_path):
    rows = [
        {**item_row("S1", "A", "i0", "X0", 3.0), **sourced()},                                     # 2: kept
        {**item_row("S1", "A", "i1", "X1", 0.0), **sourced()},                                     # 3: kept
        {**item_row("S1", "A", "i2", "X2", 1.0), **sourced()},                                     # 4: kept
        {**item_row("S2", "A;B", "i0", "X0", 1.0), **sourced()},                                   # 5: several compounds
        {**item_row("S3", "A", "i0", "X0", 1.0, comparator="A"), **sourced()},                      # 6: own comparator
        {**item_row("S4", "B", "i0", "X0", float("nan")), **sourced(), "effect": "about 2"},       # 7: effect
        {**item_row("S5", "B", "i0", "X0", 1.0, effect_measure="percent"), **sourced()},           # 8: measure
        {**item_row("S6", "B", "i0", "X0", 1.0, improvement_is="up"), **sourced()},                # 9: convention
        {**item_row("S7", "B", "i0", "X0", 1.0, standard_error="-1", n_arm="0"), **sourced()},     # 10: spread, count
        {**item_row("S8", "Q", "i8", "X9", 1.0), **sourced()},                                     # 11: not in the readout
        {**item_row("S9", "B", "i0", "X0", 1.0), **sourced(read_on="")},                           # 12: no date
        {**item_row("S10", "B", "i0", "X0", 1.0), **sourced()},                                    # 13: two scales
        {**item_row("S10", "B", "i1", "X1", 1.0, scale="another scale"), **sourced()},             # 14
        {**item_row("S11", "B", "i0", "X0", 1.0), **sourced()},                                    # 15: item twice
        {**item_row("S11", "B", "i0", "X0", 2.0), **sourced()},                                    # 16
        {**item_row("S12", "B", "i1", "X0", 1.0), **sourced()},                                    # 17: i1 mapped two ways
        {**item_row("S13", "B", "i9", "X0", 1.0), **sourced(source="absent_key")},                 # 18: bibliography
    ]
    result = loaded(tmp_path, rows, three_symptom_readout(), {FICTIONAL_KEY})
    reasons = {rejection.line: " ".join(rejection.reasons) for rejection in result.rejected}
    expected = {5: "several compounds", 6: "same compound", 7: "not a finite number", 8: "`effect_measure`",
                9: "`improvement_is`", 10: "`standard_error`", 11: "no symptom ['X9']", 12: "`read_on` is empty",
                13: "different `scale`", 14: "different `scale`", 15: "more than one line", 16: "more than one line",
                17: "different `symptom_ids`", 18: "not a key of the bibliography"}
    # line 3 maps item i1 of the fictional scale to X1 and line 17 to X0, so both are rejected
    expected[3] = "different `symptom_ids`"
    assert set(reasons) == set(expected)
    for line, fragment in expected.items():
        assert fragment in reasons[line], (line, reasons[line])
    assert "`n_arm`" in reasons[10] and "no compound ['Q']" in reasons[11]
    assert [row["line"] for row in result.rows] == [2, 4]


def test_the_sign_convention_turns_the_effect_into_improvement(tmp_path):
    positive = loaded(tmp_path, analysis_rows("S1", "A", [3, 0, 1])).rows
    negative = loaded(tmp_path, analysis_rows("S1", "A", [-3, 0, -1], improvement_is="negative")).rows
    assert [row["improvement"] for row in positive] == [row["improvement"] for row in negative] == [3.0, 0.0, 1.0]


# ---------------------------------------------------------------------------------------------------------------------
# Correlations
# ---------------------------------------------------------------------------------------------------------------------

def test_the_correlations_are_scipys_and_a_constant_profile_is_undefined():
    generator = np.random.default_rng(0)
    observed = generator.normal(size=(4, 7))
    observed[1, :3] = observed[1, 3]  # ties
    predicted = generator.normal(size=(7, 3))
    predicted[:2, 2] = predicted[2, 2]
    for method, reference in (("spearman", spearmanr), ("pearson", pearsonr), ("kendall", kendalltau)):
        values = correlations(observed, predicted, method)
        for b in range(4):
            for u in range(3):
                assert values[b, u] == pytest.approx(reference(observed[b], predicted[:, u])[0]), (method, b, u)
    constant = correlations(np.ones((1, 5)), generator.normal(size=(5, 2)), "spearman")
    assert np.all(np.isnan(constant))


# ---------------------------------------------------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------------------------------------------------

def test_each_analysis_matching_its_own_compound_scores_one(tmp_path):
    rows = analysis_rows("S1", "A", [3, 0, 1]) + analysis_rows("S2", "B", [0, 3, 1])
    record = score_trial_item_effects(loaded(tmp_path, rows).rows, three_symptom_readout())
    assert record["score"] == pytest.approx(1.0) and record["null"]["permutations"] == "exact, 2"
    assert record["null"]["p"] == 0.5 and record["null"]["null_mean"] == pytest.approx(0.0)
    assert [entry["own_rank"] for entry in record["per_analysis"]] == [1.0, 1.0]
    swapped = score_trial_item_effects(loaded(tmp_path, analysis_rows("S1", "B", [3, 0, 1]) + analysis_rows("S2", "A", [0, 3, 1])).rows,
                                       three_symptom_readout())
    assert swapped["score"] == pytest.approx(-1.0) and swapped["null"]["p"] == 1.0


def test_an_active_comparator_is_subtracted(tmp_path):
    rows = analysis_rows("S1", "A", [2, -2, 0], comparator="B") + analysis_rows("S2", "B", [0, 3, 1])
    record = score_trial_item_effects(loaded(tmp_path, rows).rows, three_symptom_readout(), TrialItemScoring(correlation="pearson"))
    first = record["per_analysis"][0]
    assert first["comparator"] == "B" and first["own_correlation"] == pytest.approx(1.0)


def test_an_analysis_with_too_few_items_is_left_out_and_reported(tmp_path):
    rows = analysis_rows("S1", "A", [3, 0, 1]) + analysis_rows("S2", "B", [0, 3, 1])[:2]
    record = score_trial_item_effects(loaded(tmp_path, rows).rows, three_symptom_readout())
    assert record["analyses"] == 1 and record["excluded_analyses"] == [{"analysis_id": "S2", "reason": "2 items, fewer than 3"}]
    assert score_trial_item_effects(loaded(tmp_path, rows).rows, three_symptom_readout(), TrialItemScoring(min_items=2))["analyses"] == 2


def test_an_undefined_correlation_counts_zero_or_is_dropped(tmp_path):
    rows = analysis_rows("S1", "A", [3, 0, 1]) + analysis_rows("S2", "Z", [1, 2, 3])  # Z relieves nothing: undefined
    kept = loaded(tmp_path, rows).rows
    zero = score_trial_item_effects(kept, three_symptom_readout())
    dropped = score_trial_item_effects(kept, three_symptom_readout(), TrialItemScoring(undefined="drop"))
    assert zero["undefined_correlations"] == 1 and zero["score"] == pytest.approx(0.5) and dropped["score"] == pytest.approx(1.0)


def test_the_planted_truth_is_recovered_exactly_when_the_effects_are_coded_from_derived_relief(tmp_path):
    world = world_module.planted_world(2)
    rows = world_module.synthetic_trial_rows(world)
    kept = loaded(tmp_path, rows, world.readout).rows
    readout = world.readout
    column = {compound: i for i, compound in enumerate(readout.compound_ids)}
    relief = readout.relief([row["symptoms"] for row in kept])  # one construct per row
    exact = []
    for row, row_relief in zip(kept, relief):
        value = row_relief[column[row["compound_id"]]] - (0.0 if row["comparator"] == "placebo" else row_relief[column[row["comparator"]]])
        exact.append({**{column.name: row[column.name] for column in TRIAL_ITEM_COLUMNS}, "effect": repr(float(value)),
                      "improvement_is": "positive"})
    kept_exact = loaded(tmp_path, exact, readout).rows
    for statistic in ("mean_correlation", "own_rank"):
        record = score_trial_item_effects(kept_exact, readout, TrialItemScoring(statistic=statistic, draws=2_000))
        assert record["score"] == pytest.approx(1.0) and record["null"]["p"] == pytest.approx(record["null"]["smallest_p"])


def test_the_planted_world_is_recovered_by_the_planted_readout(tmp_path):
    for seed in range(5):
        world = world_module.planted_world(seed)
        kept = loaded(tmp_path, world_module.synthetic_trial_rows(world), world.readout).rows
        planted = score_trial_item_effects(kept, world.readout, TrialItemScoring(draws=2_000))
        assert planted["score"] > planted["null"]["null_mean"] + 0.15 and planted["null"]["p"] <= 0.05
        unrelated = score_trial_item_effects(kept, world_module.unrelated_readout(world), TrialItemScoring(draws=2_000))
        assert unrelated["score"] < planted["score"]
    clean = world_module.SyntheticTrialSettings(common_item_sd=0.0, noise_sd=0.0)
    for seed in range(5):
        world = world_module.planted_world(seed)
        kept = loaded(tmp_path, world_module.synthetic_trial_rows(world, clean), world.readout).rows
        record = score_trial_item_effects(kept, world.readout, TrialItemScoring(draws=2_000))
        assert record["score"] >= 0.6 and record["null"]["p"] <= 0.01


def test_shuffled_compounds_score_at_chance_and_their_p_is_not_too_often_small(tmp_path):
    world = world_module.planted_world(1)
    rows = world_module.synthetic_trial_rows(world)
    generator = np.random.default_rng(5)
    excess, ps = [], []
    for repeat in range(200):
        kept = loaded(tmp_path, compounds_shuffled(rows, generator), world.readout)
        assert not kept.rejected
        record = score_trial_item_effects(kept.rows, world.readout, TrialItemScoring(draws=200), np.random.default_rng(repeat))
        excess.append(record["score"] - record["null"]["null_mean"])
        ps.append(record["null"]["p"])
    assert abs(np.mean(excess)) < 0.03
    assert np.mean(np.asarray(ps) <= 0.05) <= 0.10 and 0.4 <= np.mean(ps) <= 0.6


def test_shuffled_items_score_at_chance(tmp_path):
    world = world_module.planted_world(3)
    rows = world_module.synthetic_trial_rows(world)
    generator = np.random.default_rng(9)
    scores, ps = [], []
    for repeat in range(100):
        kept = loaded(tmp_path, items_shuffled(rows, generator), world.readout).rows
        record = score_trial_item_effects(kept, world.readout, TrialItemScoring(null="items", draws=200), np.random.default_rng(repeat))
        scores.append(record["score"])
        ps.append(record["null"]["p"])
    assert abs(np.mean(scores)) < 0.05 and np.mean(np.asarray(ps) <= 0.05) <= 0.12


def test_a_profile_every_compound_shares_passes_the_items_null_and_not_the_compounds_null(tmp_path):
    """Three compounds that oppose the same module at different strengths have one relief profile; trials that show
    that profile for each match every compound equally, so the items null passes them and the compounds null cannot
    tell the compounds apart."""
    drive = np.array([[-3.0, 0.0], [-2.0, 0.0], [-1.5, 0.0]])
    links = np.array([[0.9, 0.6, 0.3, 0.0], [0.0, 0.0, 0.3, 0.9]])
    readout = ReliefReadout(("A", "B", "C"), ("X0", "X1", "X2", "X3"), drive, links, np.full(4, 0.05), "fictional readout",
                            "synthetic", True)
    rows = [item_row(f"S{compound}", compound, f"item {i}", f"X{i}", 4.0 - i) for compound in "ABC" for i in range(4)]
    kept = loaded(tmp_path, rows, readout).rows
    by_items = score_trial_item_effects(kept, readout, TrialItemScoring(null="items", draws=2_000))
    by_compounds = score_trial_item_effects(kept, readout, TrialItemScoring(draws=2_000))
    assert by_items["score"] == pytest.approx(1.0) and by_items["null"]["p"] <= 0.01
    assert by_compounds["null"]["p"] == 1.0 and by_compounds["null"]["permutations"] == "exact, 6"


def test_every_choice_has_its_proposal_and_a_bad_choice_is_refused():
    choices = every_choice(TrialItemScoring())
    assert choices[0] == TrialItemScoring() and len(choices) == len(set(choices)) == 1 + 3 + 2 + 1 + 1 + 1 + 1
    named = {name for name, _, _ in CHOICE_PROPOSALS}
    assert {"reading", "correlation", "statistic", "aggregate", "null", "min_items", "undefined"} <= named
    with pytest.raises(ValueError):
        TrialItemScoring(correlation="other")
    with pytest.raises(ValueError):
        TrialItemScoring(min_items=1)


# ---------------------------------------------------------------------------------------------------------------------
# The run script
# ---------------------------------------------------------------------------------------------------------------------

def test_a_tiny_synthetic_run_says_first_that_its_inputs_are_synthetic(tmp_path):
    page, data, example = tmp_path / "page.md", tmp_path / "page.json", tmp_path / "example.csv"
    main(["--synthetic", "--seeds", "0", "--draws", "200", "--shuffles", "3", "--shuffle-draws", "50", "--workers", "1",
          "--markdown-output", str(page), "--json-output", str(data), "--example-output", str(example)])
    lines = page.read_text().splitlines()
    assert "do not edit by hand" in lines[0] and "experiments/run_trial_item_effects_test.py" in lines[0]
    opening = " ".join(lines[:6])
    assert "Synthetic inputs" in opening and "nothing on it is evidence" in opening
    text = page.read_text()
    for heading in ("## The input format", "## Choices for the owner", "## The planted check", "## Every choice",
                    "## Shuffled inputs"):
        assert heading in text
    record = json.loads(data.read_text())
    assert record["synthetic"] is True and len(record["choices_proposed"]) == len(CHOICE_PROPOSALS)
    assert set(record["worlds"][0]["shuffled"]) == {"compounds", "items"}
    assert not load_trial_item_rows(example).rejected


def test_a_sourced_run_scores_one_file_against_one_readout(tmp_path):
    readout_path, rows_path, bibliography = tmp_path / "readout.json", tmp_path / "rows.csv", tmp_path / "refs.bib"
    readout_path.write_text(json.dumps({**three_symptom_readout().as_record(), "synthetic": False,
                                        "measured_on": "a fictional graph build", "measured_date": "2026-12-01"}))
    bibliography.write_text(f"@misc{{{FICTIONAL_KEY},\n title={{fictional}}\n}}\n")
    rows = [{**entry, **sourced()} for entry in analysis_rows("S1", "A", [3, 0, 1]) + analysis_rows("S2", "B", [0, 3, 1])]
    rows.append({**item_row("S3", "A", "item 0", "X0", 1.0, effect_measure="percent"), **sourced()})
    write_rows(rows_path, TRIAL_ITEM_COLUMNS, rows)
    page, data = tmp_path / "page.md", tmp_path / "page.json"
    main(["--input", str(rows_path), "--readout", str(readout_path), "--bibliography", str(bibliography), "--draws", "100",
          "--markdown-output", str(page), "--json-output", str(data)])
    text = page.read_text()
    assert "Synthetic inputs" not in " ".join(text.splitlines()[:6]) and "a fictional graph build" in text
    record = json.loads(data.read_text())
    assert record["synthetic"] is False and record["rejected"][0]["line"] == 8 and "| 8 |" in text
    assert record["scores"][0]["score"] == pytest.approx(1.0)
    assert math.isfinite(record["scores"][0]["null"]["p"])
