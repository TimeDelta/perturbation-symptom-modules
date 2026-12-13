"""Checks of test 2 of decision 9.162: the guideline-distinction input format, its loader and its scoring
(mechanistic_pathway_learning/evaluation/guideline_distinctions.py), the shared readout and null
(mechanistic_pathway_learning/evaluation/treatment_differentiation.py), and the run script
(experiments/run_guideline_distinctions_test.py).

Every row here is synthetic or fictional: no real compound, guideline or trial is named. The checks that matter most
are that a planted truth is recovered (exactly when the guideline is coded from derived relief itself, and nearly in
the planted world, where it is coded from a planted truth computed apart from derived relief), and that shuffled inputs
score at chance with p-values that are not too small too often.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pytest

from experiments.run_guideline_distinctions_test import main
from mechanistic_pathway_learning.evaluation import synthetic_treatment_world as world_module
from mechanistic_pathway_learning.evaluation.guideline_distinctions import (
    CHOICE_PROPOSALS,
    GUIDELINE_COLUMNS,
    GuidelineScoring,
    every_choice,
    load_guideline_rows,
    score_guideline_distinctions,
    treatment_relief,
)
from mechanistic_pathway_learning.evaluation.treatment_differentiation import (
    InputFormatError,
    ReliefReadout,
    assignment_null,
    bibliography_keys,
    load_readout,
    readout_from_record,
    write_rows,
)

FICTIONAL_KEY = "fictional_guideline_2099"


def two_module_readout() -> ReliefReadout:
    """Module 0 induces symptom X0, module 1 symptom X1; compound A opposes module 0, B module 1, Z does nothing."""
    drive = np.array([[-3.0, 0.0], [0.0, -3.0], [0.0, 0.0], [0.0, 0.0]])
    return ReliefReadout(("A", "B", "Z", "Y"), ("X0", "X1"), drive, np.array([[0.9, 0.0], [0.0, 0.9]]), np.array([0.05, 0.05]),
                         "fictional readout for a test", "synthetic", True)


def row(guideline: str, presentation: str, symptoms: str, treatment: str, compounds: str, direction: str, tier: str,
        **overrides) -> dict:
    base = {"guideline_id": guideline, "presentation_id": presentation, "presentation_as_written": f"fictional {presentation}",
            "symptom_ids": symptoms, "treatment_id": treatment, "treatment_as_written": f"fictional {treatment}",
            "compound_ids": compounds, "direction": direction, "tier": tier, "source": "synthetic", "locator": "a test",
            "quote": "", "read_on": "", "read_by": "", "saved_copy": "", "second_sources": "", "note": ""}
    return {**base, **overrides}


def sourced(**overrides) -> dict:
    return {"source": FICTIONAL_KEY, "locator": "fictional section 1", "quote": "fictional words", "read_on": "2026-12-01",
            "read_by": "a fictional pass", **overrides}


def crossing_rows(first_for_p0: str = "A") -> list[dict]:
    """One guideline that prefers `first_for_p0` in P0 and the other treatment in P1."""
    other = "B" if first_for_p0 == "A" else "A"
    return [row("G", "P0", "X0", first_for_p0, first_for_p0, "for", "1"), row("G", "P0", "X0", other, other, "for", "2"),
            row("G", "P1", "X1", other, other, "for", "1"), row("G", "P1", "X1", first_for_p0, first_for_p0, "for", "2")]


def loaded(tmp_path: Path, rows: list[dict], readout: ReliefReadout | None = None, bibliography: set[str] | None = None):
    path = tmp_path / "rows.csv"
    write_rows(path, GUIDELINE_COLUMNS, rows)
    return load_guideline_rows(path, readout, bibliography)


# ---------------------------------------------------------------------------------------------------------------------
# The readout
# ---------------------------------------------------------------------------------------------------------------------

def test_the_readout_round_trips_through_its_record_and_refuses_bad_arrays(tmp_path):
    readout = two_module_readout()
    path = tmp_path / "readout.json"
    path.write_text(json.dumps(readout.as_record()))
    again = load_readout(path)
    assert again.compound_ids == readout.compound_ids and np.array_equal(again.module_drive, readout.module_drive)
    record = readout.as_record()
    for change in ({"format": "other"}, {"measured_on": " "}, {"induces_link": [[1.5, 0.0], [0.0, 0.9]]},
                   {"leak": [0.05]}, {"compound_ids": ["A", "A", "Z", "Y"]}):
        with pytest.raises(InputFormatError):
            readout_from_record({**record, **change})


def test_relief_is_read_from_derived_relief_by_symptom_identifiers():
    relief = two_module_readout().relief([("X0",), ("X1",), ("X0", "X1")])
    assert relief.shape == (3, 4)
    weight = (1 - 0.95 * 0.1) - 0.05  # joint: the construct's probability with module 0 fully on, over the leak alone
    assert relief[0, 0] == pytest.approx(weight * (0.5 - 1 / (1 + math.exp(3.0))))  # activation_fall of a drive of -3
    assert relief[0, 1] == pytest.approx(0.0, abs=1e-12) and np.all(relief[:, 2] == 0.0)
    assert relief[1, 1] == pytest.approx(relief[0, 0])


# ---------------------------------------------------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------------------------------------------------

def test_the_synthetic_rows_load_without_a_rejection(tmp_path):
    world = world_module.planted_world(0)
    rows = world_module.synthetic_guideline_rows(world)
    result = loaded(tmp_path, rows, world.readout)
    assert result.synthetic and not result.rejected and len(result.rows) == len(rows) == result.total_rows
    assert all(row["source"] == "synthetic" and row["compound_ids"].startswith("SYN_C") for row in rows)


def test_a_defect_of_the_file_is_refused_as_a_whole(tmp_path):
    path = tmp_path / "rows.csv"
    write_rows(path, GUIDELINE_COLUMNS, crossing_rows())
    text = path.read_text()
    (tmp_path / "missing.csv").write_text(text.replace("guideline_id,", "", 1))
    (tmp_path / "unknown.csv").write_text(text.replace("note\n", "note,extra\n", 1))
    (tmp_path / "empty.csv").write_text(text.splitlines()[0] + "\n")
    mixed = crossing_rows()
    mixed[0] = {**mixed[0], **sourced()}
    write_rows(tmp_path / "mixed.csv", GUIDELINE_COLUMNS, mixed)
    for name in ("missing", "unknown", "empty", "mixed"):
        with pytest.raises(InputFormatError):
            load_guideline_rows(tmp_path / f"{name}.csv")


def test_every_rejected_row_is_reported_with_every_reason(tmp_path):
    good = {**row("G", "P0", "X0", "A", "A", "for", "1"), **sourced()}
    rows = [
        good,                                                                              # line 2: kept
        {**row("G", "P1", "X1", "A", "A", "maybe", ""), **sourced()},                      # 3: direction
        {**row("G", "P1", "X1", "B", "B", "for", "0"), **sourced()},                       # 4: tier
        {**row("G", "P0", "X0", "B", "B", "against", "2"), **sourced()},                   # 5: tier on against
        {**row("G", "P2", "X1", "Z", "Z", "for", "1"), **sourced(quote="")},               # 6: no quote
        {**row("G", "P3", "X1", "Y", "Y", "for", "1"), **sourced(read_on="2026-13-01")},   # 7: date
        {**row("G", "P4", "X1", "Q", "Q", "for", "1"), **sourced()},                       # 8: compound absent
        {**row("H", "P5", "X0", "A", "A", "for", "1"), **sourced()},                       # 9: P5 mapped two ways
        {**row("H", "P5", "X1", "B", "B", "for", "2"), **sourced()},                       # 10
        {**row("H", "P6", "X0", "A", "A", "for", "1"), **sourced()},                       # 11: coded twice
        {**row("H", "P6", "X0", "A", "A", "for", "2"), **sourced()},                       # 12
        {**row("K", "P7", "X0", "A", "A", "for", "1"), **sourced(source="absent_key")},    # 13: not in the bibliography
        {**row("G", "P8", "X0;X0", "A", "A", "for", "1"), **sourced()},                    # 14: repeated identifier
    ]
    result = loaded(tmp_path, rows, two_module_readout(), {FICTIONAL_KEY})
    reasons = {rejection.line: " ".join(rejection.reasons) for rejection in result.rejected}
    assert [kept["line"] for kept in result.rows] == [2]
    expected = {3: "`direction`", 4: "`tier`", 5: "no `tier`", 6: "`quote` is empty", 7: "not a date", 8: "no compound ['Q']",
                9: "different `symptom_ids`", 10: "different `symptom_ids`", 11: "more than one line", 12: "more than one line",
                13: "not a key of the bibliography", 14: "repeats an identifier"}
    assert set(reasons) == set(expected)
    for line, fragment in expected.items():
        assert fragment in reasons[line], (line, reasons[line])


def test_a_synthetic_row_needs_no_quote_but_a_sourced_one_does(tmp_path):
    assert not loaded(tmp_path, crossing_rows()).rejected
    sourced_rows = [{**entry, **sourced(quote="", read_by="")} for entry in crossing_rows()]
    result = loaded(tmp_path, sourced_rows)
    assert len(result.rejected) == 4 and all("`quote` is empty" in " ".join(r.reasons) for r in result.rejected)


def test_the_bibliography_keys_are_read(tmp_path):
    path = tmp_path / "refs.bib"
    path.write_text("@article{first_key,\n  title={x}\n}\n\n@misc{ second_key ,\n title={y}}\n")
    assert bibliography_keys(path) == {"first_key", "second_key"}


# ---------------------------------------------------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------------------------------------------------

def test_a_crossing_the_model_shares_scores_one_and_its_reverse_zero(tmp_path):
    readout = two_module_readout()
    agreeing = score_guideline_distinctions(loaded(tmp_path, crossing_rows("A")).rows, readout, details=True)
    assert agreeing["contrasts"] == 1 and agreeing["score"] == 1.0
    assert agreeing["null"]["permutations"] == "exact, 2" and agreeing["null"]["p"] == 0.5 and agreeing["null"]["smallest_p"] == 0.5
    (contrast,) = agreeing["contrast_list"]
    assert contrast["guideline_direction"] == 1 and contrast["model_difference"] > 0
    reversed_ = score_guideline_distinctions(loaded(tmp_path, crossing_rows("B")).rows, readout)
    assert reversed_["score"] == 0.0 and reversed_["null"]["p"] == 1.0


def test_a_tie_counts_one_half_or_is_dropped_or_counts_against(tmp_path):
    rows = [row("G", "P0", "X0", "Z", "Z", "for", "1"), row("G", "P0", "X0", "Y", "Y", "for", "2"),
            row("G", "P1", "X1", "Y", "Y", "for", "1"), row("G", "P1", "X1", "Z", "Z", "for", "2")]
    kept = loaded(tmp_path, rows).rows
    readout = two_module_readout()  # Z and Y do nothing, so the model ties
    assert score_guideline_distinctions(kept, readout)["score"] == 0.5
    assert score_guideline_distinctions(kept, readout, GuidelineScoring(ties="disagree"))["score"] == 0.0
    dropped = score_guideline_distinctions(kept, readout, GuidelineScoring(ties="drop"))
    assert math.isnan(dropped["score"]) and dropped["ties"] == 1


def test_the_interaction_cancels_overall_potency_and_within_a_presentation_does_not(tmp_path):
    """A is the more potent compound in both presentations, so a guideline preferring B in P1 is matched by the
    difference in differences but not within P1."""
    drive = np.array([[-6.0, -1.5], [0.0, -1.0]])
    readout = ReliefReadout(("A", "B"), ("X0", "X1"), drive, np.array([[0.9, 0.0], [0.0, 0.9]]), np.array([0.05, 0.05]),
                            "fictional readout", "synthetic", True)
    kept = loaded(tmp_path, crossing_rows("A")).rows
    relief = readout.relief([("X0",), ("X1",)])
    assert relief[1, 0] > relief[1, 1]  # A relieves P1 more than B does
    assert score_guideline_distinctions(kept, readout)["score"] == 1.0
    within = score_guideline_distinctions(kept, readout, GuidelineScoring(unit="within_presentation"))
    assert within["contrasts"] == 2 and within["score"] == 0.5


def test_silence_counts_only_under_below_every_listed(tmp_path):
    rows = [row("G", "P0", "X0", "A", "A", "for", "1"), row("G", "P1", "X1", "B", "B", "for", "1")]
    kept = loaded(tmp_path, rows).rows
    missing = score_guideline_distinctions(kept, two_module_readout())
    assert missing["contrasts"] == 0 and math.isnan(missing["score"]) and missing["null"] is None
    below = score_guideline_distinctions(kept, two_module_readout(), GuidelineScoring(unlisted="below_every_listed"))
    assert below["contrasts"] == 1 and below["score"] == 1.0


def test_codings_differ_in_which_contrasts_exist(tmp_path):
    rows = [row("G", "P0", "X0", "A", "A", "for", "1"), row("G", "P0", "X0", "B", "B", "for", "2"),
            row("G", "P1", "X1", "A", "A", "for", "2"), row("G", "P1", "X1", "B", "B", "against", "")]
    kept = loaded(tmp_path, rows).rows
    readout = two_module_readout()
    assert score_guideline_distinctions(kept, readout)["contrasts"] == 0  # A above B in both, by any order
    first_tier = score_guideline_distinctions(kept, readout, GuidelineScoring(coding="first_tier"))
    assert first_tier["contrasts"] == 1  # A first against B in P0; neither first in P1


def test_a_group_takes_its_compounds_mean_or_best(tmp_path):
    rows = [row("G", "P0", "X0", "AZ", "A;Z", "for", "1"), row("G", "P1", "X1", "B", "B", "for", "1")]
    kept = loaded(tmp_path, rows).rows
    readout = two_module_readout()
    single = readout.relief([("X0",), ("X1",)])  # [P, D], compounds A, B, Z, Y
    mean = treatment_relief(kept, readout, ["P0", "P1"], ["AZ", "B"], ("joint", "activation_fall"), "mean")
    best = treatment_relief(kept, readout, ["P0", "P1"], ["AZ", "B"], ("joint", "activation_fall"), "max")
    assert mean[:, 0] == pytest.approx((single[:, 0] + single[:, 2]) / 2) and best[:, 0] == pytest.approx(single[:, 0])
    assert mean[:, 1] == pytest.approx(single[:, 1]) == best[:, 1]


def test_the_aggregate_weighs_guidelines_or_contrasts(tmp_path):
    many = [row("G", "P0", "X0", "A", "A", "for", "1"), row("G", "P0", "X0", "B", "B", "for", "2"),
            row("G", "P0", "X0", "Z", "Z", "for", "3"), row("G", "P1", "X1", "Z", "Z", "for", "1"),
            row("G", "P1", "X1", "B", "B", "for", "2"), row("G", "P1", "X1", "A", "A", "for", "3")]
    one = [{**entry, "guideline_id": "H"} for entry in crossing_rows("B")]
    kept = loaded(tmp_path, many + one).rows
    per_guideline = score_guideline_distinctions(kept, two_module_readout())
    per_contrast = score_guideline_distinctions(kept, two_module_readout(), GuidelineScoring(aggregate="per_contrast"))
    by_name = {entry["guideline_id"]: entry for entry in per_guideline["per_guideline"]}
    assert by_name["H"]["agreement"] == 0.0 and by_name["G"]["contrasts"] > 1
    assert per_guideline["score"] == pytest.approx((by_name["G"]["agreement"] + 0.0) / 2)
    assert per_contrast["score"] == pytest.approx(by_name["G"]["agreement"] * by_name["G"]["contrasts"] / per_guideline["contrasts"])
    assert per_guideline["conflicting_contrasts"] == 1  # G and H draw the A/B contrast of P0 and P1 in opposite directions


def test_the_planted_truth_is_recovered_exactly_when_the_guideline_is_coded_from_derived_relief(tmp_path):
    world = world_module.planted_world(3)
    readout = world.readout
    presentations = [tuple(readout.symptom_ids[s] for s in np.flatnonzero(placed)) for placed in world.placement]
    relief = readout.relief(presentations)  # [P, D]
    rows = []
    for p, symptoms in enumerate(presentations):
        order = np.argsort(-relief[p])
        for rank, compound in enumerate(order[:8]):  # tiers 1 to 8, the eight most relieving compounds
            rows.append(row("G", f"P{p}", ";".join(symptoms), readout.compound_ids[compound], readout.compound_ids[compound],
                            "for", str(rank + 1)))
    kept = loaded(tmp_path, rows, readout).rows
    for unit in ("interaction", "within_presentation"):
        record = score_guideline_distinctions(kept, readout, GuidelineScoring(unit=unit, draws=2_000))
        assert record["contrasts"] > 50 and record["score"] == 1.0 and record["ties"] == 0
        assert record["null"]["p"] == pytest.approx(record["null"]["smallest_p"])


def test_the_planted_world_is_recovered_by_the_planted_readout_and_not_by_an_unrelated_one(tmp_path):
    for seed in range(3):
        world = world_module.planted_world(seed)
        kept = loaded(tmp_path, world_module.synthetic_guideline_rows(world), world.readout).rows
        planted = score_guideline_distinctions(kept, world.readout, GuidelineScoring(draws=2_000))
        assert planted["score"] >= 0.85 and planted["null"]["p"] <= 0.001
        unrelated = score_guideline_distinctions(kept, world_module.unrelated_readout(world), GuidelineScoring(draws=2_000))
        assert unrelated["score"] < planted["score"] - 0.2


def test_shuffled_inputs_score_at_chance_and_their_p_is_not_too_often_small(tmp_path):
    """The treatments' compounds shuffled over the treatments, 200 times: under the null of permuted treatments the
    score's expectation is exactly 1/2 (a permutation is as likely as the one that swaps any two treatments), and p is
    uniform up to the discreteness of the null."""
    world = world_module.planted_world(1)
    rows = world_module.synthetic_guideline_rows(world)
    treatments = sorted({entry["treatment_id"] for entry in rows})
    compounds_of = {entry["treatment_id"]: entry["compound_ids"] for entry in rows}
    generator = np.random.default_rng(7)
    scores, ps = [], []
    for repeat in range(200):
        shuffled = dict(zip(treatments, generator.permutation([compounds_of[name] for name in treatments])))
        kept = loaded(tmp_path, [{**entry, "compound_ids": shuffled[entry["treatment_id"]]} for entry in rows]).rows
        record = score_guideline_distinctions(kept, world.readout, GuidelineScoring(draws=200), np.random.default_rng(repeat))
        scores.append(record["score"])
        ps.append(record["null"]["p"])
    assert abs(np.mean(scores) - 0.5) < 0.05
    assert np.mean(np.asarray(ps) <= 0.05) <= 0.10 and 0.4 <= np.mean(ps) <= 0.6


def test_shuffled_tiers_score_at_chance(tmp_path):
    world = world_module.planted_world(2)
    rows = world_module.synthetic_guideline_rows(world)
    generator = np.random.default_rng(11)
    scores = []
    for _ in range(100):
        shuffled = [dict(entry) for entry in rows]
        tiers = generator.permutation([(entry["direction"], entry["tier"]) for entry in shuffled])
        for entry, (direction, tier) in zip(shuffled, tiers):
            entry["direction"], entry["tier"] = direction, tier
        kept = loaded(tmp_path, shuffled).rows
        scores.append(score_guideline_distinctions(kept, world.readout, GuidelineScoring(draws=50))["score"])
    assert abs(np.mean(scores) - 0.5) < 0.06


# ---------------------------------------------------------------------------------------------------------------------
# The null and the choices
# ---------------------------------------------------------------------------------------------------------------------

def test_the_exact_null_enumerates_every_permutation_and_a_large_one_is_drawn():
    values = np.array([3.0, 1.0, 2.0, 0.0])

    def statistic(permutations: np.ndarray) -> np.ndarray:
        return (values[permutations] * np.arange(4)).sum(axis=1)

    observed = float((values * np.arange(4)).sum())
    exact = assignment_null(statistic, 4, observed, np.random.default_rng(0), 10)
    assert exact.permutations == "exact, 24" and exact.smallest_p == pytest.approx(1 / 24)
    assert exact.null_mean == pytest.approx(values.mean() * np.arange(4).sum())
    drawn = assignment_null(lambda permutations: permutations[:, 0].astype(float), 9, 8.0, np.random.default_rng(0), 900)
    assert drawn.permutations == "drawn, 900" and drawn.p == pytest.approx((1 + 900 / 9) / 901, abs=0.035)


def test_every_choice_has_its_proposal_and_a_bad_choice_is_refused():
    choices = every_choice(GuidelineScoring())
    assert choices[0] == GuidelineScoring() and len(choices) == len(set(choices)) == 1 + 3 + 1 + 2 + 1 + 2 + 1 + 1 + 1
    named = {name for name, _, _ in CHOICE_PROPOSALS}
    assert {"reading", "unit", "coding", "unlisted", "ties", "aggregate", "null", "group_relief"} <= named
    with pytest.raises(ValueError):
        GuidelineScoring(unit="other")


# ---------------------------------------------------------------------------------------------------------------------
# The run script
# ---------------------------------------------------------------------------------------------------------------------

def test_a_tiny_synthetic_run_says_first_that_its_inputs_are_synthetic(tmp_path):
    page, data, example = tmp_path / "page.md", tmp_path / "page.json", tmp_path / "example.csv"
    main(["--synthetic", "--seeds", "0", "1", "--draws", "200", "--shuffles", "5", "--shuffle-draws", "50", "--workers", "1",
          "--markdown-output", str(page), "--json-output", str(data), "--example-output", str(example)])
    lines = page.read_text().splitlines()
    assert "do not edit by hand" in lines[0] and "experiments/run_guideline_distinctions_test.py" in lines[0]
    opening = " ".join(lines[:6])
    assert "Synthetic inputs" in opening and "nothing on it is evidence" in opening
    text = page.read_text()
    for heading in ("## The input format", "## Choices for the owner", "## The planted check", "## Every choice",
                    "## Shuffled inputs"):
        assert heading in text
    record = json.loads(data.read_text())
    assert record["synthetic"] is True and record["commit"] in record["stamp"]
    assert {entry["arm"] for entry in record["worlds"][0]["arms"]} == {"planted", "noisy", "unrelated"}
    assert len(record["choices_proposed"]) == len(CHOICE_PROPOSALS)
    assert not load_guideline_rows(example).rejected


def test_a_sourced_run_scores_one_file_against_one_readout(tmp_path):
    readout_path, rows_path, bibliography = tmp_path / "readout.json", tmp_path / "rows.csv", tmp_path / "refs.bib"
    readout_path.write_text(json.dumps({**two_module_readout().as_record(), "synthetic": False,
                                        "measured_on": "a fictional graph build", "measured_date": "2026-12-01"}))
    bibliography.write_text(f"@misc{{{FICTIONAL_KEY},\n title={{fictional}}\n}}\n")
    rows = [{**entry, **sourced()} for entry in crossing_rows("A")] + [{**row("G", "P9", "X0", "A", "A", "maybe", ""), **sourced()}]
    write_rows(rows_path, GUIDELINE_COLUMNS, rows)
    page, data = tmp_path / "page.md", tmp_path / "page.json"
    main(["--input", str(rows_path), "--readout", str(readout_path), "--bibliography", str(bibliography), "--draws", "100",
          "--markdown-output", str(page), "--json-output", str(data)])
    text = page.read_text()
    assert "Synthetic inputs" not in " ".join(text.splitlines()[:6]) and "a fictional graph build" in text
    assert "| 6 |" in text  # the rejected line is reported
    record = json.loads(data.read_text())
    assert record["synthetic"] is False and record["rejected"][0]["line"] == 6
    assert record["scores"][0]["score"] == 1.0
