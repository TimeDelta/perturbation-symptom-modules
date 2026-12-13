"""Test 3 of decision 9.162: whether each compound's derived relief profile matches published trial analyses that
report effects per symptom item (the row's words). The input format, its loader and the scoring.

The input (TRIAL_ITEM_COLUMNS, one CSV). One row is one item of one analysis: an analysis is one comparison in one
trial report (one arm against one comparator, at one time point, in one population, on one rating scale), and the row
gives the item-level effect of the arm against the comparator as the report gives it, with the sign convention that
says whether a positive effect is improvement (`improvement_is`). Each item is mapped, once for the whole file per
scale and item, to the model's symptoms it measures (`symptom_ids`), and that set is the construct derived relief is
read for. The arm is one compound of the readout; the comparator is placebo, no treatment, or another compound of the
readout. Every row carries where it was read (PROVENANCE_COLUMNS of
mechanistic_pathway_learning/evaluation/treatment_differentiation.py). load_trial_item_rows keeps the rows that pass
every check and reports every other row with its line and every reason.

The scoring (score_trial_item_effects). For analysis a, the observed profile is each item's improvement (the effect,
its sign turned so that positive is improvement); the model's profile for compound c is each item's derived relief
by c, by `derived_relief`, minus the comparator's (0 for placebo or no treatment, whose drive is zero). Within an
analysis every item carries one effect measure, so the two profiles are compared by a correlation over its items
(TrialItemScoring.correlation, Spearman by default), which reads neither the effect's units nor the compound's overall
potency. An analysis with fewer than TrialItemScoring.min_items items is left out and reported. The score
(TrialItemScoring.statistic) is the mean correlation of each analysis with its own compound, averaged within each
compound and then over compounds (TrialItemScoring.aggregate), or the mean rank of the own compound among every arm
compound of the file but the analysis's comparator. Its null (TrialItemScoring.null) permutes the arm compounds over
the analyses (every permutation when there are at most 50,000, else TrialItemScoring.draws), leaving out a permutation
that would give an analysis its own comparator as its arm, which the observed assignment can never do; so items every
compound improves, which correlate with any compound's profile, do not pass it. The alternative permutes each
analysis's items, which tests the profile's shape alone.

Decision 9.162 sets none of these choices: each is a parameter whose default is a proposal for the owner
(CHOICE_PROPOSALS), not a decision. Run by experiments/run_trial_item_effects_test.py.
"""
from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from mechanistic_pathway_learning.evaluation.treatment_differentiation import (
    IDENTIFIER_SEPARATOR,
    PRIMARY_READING,
    PROVENANCE_COLUMNS,
    READINGS,
    Column,
    LoadedRows,
    NullResult,
    ReliefReadout,
    assignment_null,
    collect_rejections,
    duplicated_groups,
    identifiers,
    inconsistent_groups,
    provenance_problems,
    read_rows,
    required_cell_problems,
)

EFFECT_MEASURES = ("mean_difference", "standardized_mean_difference", "risk_difference", "log_odds_ratio", "log_risk_ratio")
IMPROVEMENT_SIGNS = {"positive": 1.0, "negative": -1.0}
ZERO_DRIVE_COMPARATORS = ("placebo", "no_treatment")
TRIAL_ITEM_COLUMNS = (
    Column("analysis_id", "always", "one comparison in one trial report: one arm against one comparator, at one time "
           "point, in one population, on one scale; the same trial, arm, comparator, time point, scale, effect measure, "
           "sign convention and source on every row of one analysis"),
    Column("trial_id", "always", "the trial, by its registry number where it has one; several analyses may share one"),
    Column("compound_id", "always", "the arm's compound as the readout names it (the `perturbation_id` of "
           "configs/curated_drug_targets.csv); one compound, since an arm of several is not scored"),
    Column("arm_as_written", "always", "the report's own words for the arm, dose included"),
    Column("comparator", "always", "`placebo`, `no_treatment` (both read as zero drive), or the comparator arm's compound "
           "as the readout names it"),
    Column("comparator_as_written", "always", "the report's own words for the comparator"),
    Column("timepoint", "always", "the time point of the analysis as written"),
    Column("scale", "always", "the rating scale as written"),
    Column("item", "always", "the item as the scale names or numbers it; one row per item of an analysis"),
    Column("symptom_ids", "always", "the model's symptoms the item measures, `;`-separated, as the readout names them; "
           "the same set for one scale and item across the file; the construct derived relief is read for"),
    Column("effect", "always", "the item-level effect of the arm against the comparator, as reported: a number"),
    Column("effect_measure", "always", f"one of {', '.join(f'`{m}`' for m in EFFECT_MEASURES)}; a measure not listed is "
           "added to EFFECT_MEASURES by a change to the code"),
    Column("improvement_is", "always", "`positive` when a positive `effect` means more improvement on the arm than on the "
           "comparator, `negative` when it means less (for example a change score on a scale where a higher score is worse)"),
    Column("standard_error", "optional", "the effect's standard error as reported, a number at least 0; kept, not used by "
           "the default scoring"),
    Column("n_arm", "optional", "the number analysed in the arm, a whole number"),
    Column("n_comparator", "optional", "the number analysed in the comparator arm, a whole number"),
) + PROVENANCE_COLUMNS
ANALYSIS_LEVEL_COLUMNS = ("trial_id", "compound_id", "arm_as_written", "comparator", "comparator_as_written", "timepoint",
                          "scale", "effect_measure", "improvement_is", "source")

CORRELATIONS = ("spearman", "pearson", "kendall")
STATISTICS = ("mean_correlation", "own_rank")
AGGREGATES = ("per_compound", "per_analysis")
NULLS = ("compounds", "items")
UNDEFINED = ("zero", "drop")


@dataclass(frozen=True)
class TrialItemScoring:
    """The choices of the scoring; every default is a proposal for the owner (CHOICE_PROPOSALS)."""
    reading: tuple[str, str] = PRIMARY_READING
    correlation: str = "spearman"
    statistic: str = "mean_correlation"
    aggregate: str = "per_compound"
    null: str = "compounds"
    min_items: int = 3
    undefined: str = "zero"
    draws: int = 20_000

    def __post_init__(self) -> None:
        for name, allowed in (("reading", READINGS), ("correlation", CORRELATIONS), ("statistic", STATISTICS),
                              ("aggregate", AGGREGATES), ("null", NULLS), ("undefined", UNDEFINED)):
            if getattr(self, name) not in allowed:
                raise ValueError(f"{name} must be one of {allowed}, not {getattr(self, name)!r}")
        if self.min_items < 2 or self.draws < 1:
            raise ValueError("min_items must be at least 2 and draws at least 1")


CHOICE_PROPOSALS = [
    ("reading", "`joint` / `activation_fall`, the library's default and test 1's primary reading",
     "every reading of derived_relief; the owner's open choice from test 1"),
    ("unit", "one analysis (one arm against one comparator, one time point, one scale), its items' improvement against "
     "the model's relief of each item's construct", "none built"),
    ("effect coding", "the effect as reported, its sign turned by `improvement_is` so that positive is improvement; one "
     "effect measure within an analysis, any measure across analyses, since only correlations are compared",
     "none built (a conversion to one measure across analyses would need each report's spread)"),
    ("comparator", "the model's profile for an analysis is the arm's relief minus the comparator's; placebo and no "
     "treatment are zero drive", "none built"),
    ("correlation", "`spearman`, ties given their average rank", "`pearson`; `kendall` (tau-b)"),
    ("min_items", "3: an analysis with fewer items is left out and reported", "any number from 2"),
    ("undefined", "`zero`: a correlation that is undefined (either profile constant over the items) counts as 0, no "
     "match, in the observed score and in the null alike", "`drop`: left out of the means"),
    ("statistic", "`mean_correlation`: the mean correlation of each analysis with its own compound",
     "`own_rank`: the mean rank of the own compound's correlation among every arm compound's but the analysis's "
     "comparator (1 the highest, ties averaged; an undefined correlation counts as 0)"),
    ("aggregate", "`per_compound`: each compound's mean over its analyses, then the mean over compounds, so that a "
     "compound with many trials does not outweigh one with a single trial", "`per_analysis`: the mean over analyses"),
    ("null", "`compounds`: the arm compounds permuted over the analyses (every permutation when there are at most "
     "50,000, else 20,000 drawn), comparators fixed and no analysis given its own comparator as its arm", "`items`: "
     "each analysis's items permuted, 20,000 draws, which a "
     "profile every compound shares also passes"),
    ("standard errors", "kept in the input, not used: every item of an analysis counts once", "none built"),
]


# ---------------------------------------------------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------------------------------------------------

def number(cell: str) -> float | None:
    try:
        value = float(cell)
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def load_trial_item_rows(path: Path, readout: ReliefReadout | None = None, bibliography: set[str] | None = None) -> LoadedRows:
    """The rows of a trial item-effect CSV that pass every check, and a Rejection for every other row.

    Each kept row gains `symptoms` (a tuple of identifiers) and `improvement` (the effect with its sign turned so that
    positive is improvement). With a readout, a row naming a symptom or a compound it does not hold is rejected; with
    a bibliography, a sourced row whose `source` is not one of its keys is rejected."""
    raw, synthetic = read_rows(path, TRIAL_ITEM_COLUMNS)
    problems: dict[int, list[str]] = {row["line"]: [] for row in raw}
    for row in raw:
        reasons = problems[row["line"]]
        reasons += required_cell_problems(row, TRIAL_ITEM_COLUMNS, synthetic)
        reasons += provenance_problems(row, synthetic, bibliography)
        row["symptoms"], symptom_problems = identifiers(row["symptom_ids"])
        reasons += [f"`symptom_ids`: {problem}" for problem in symptom_problems]
        if IDENTIFIER_SEPARATOR in row["compound_id"]:
            reasons.append("`compound_id` names several compounds; an arm of several compounds is not scored")
        if row["compound_id"] and row["compound_id"] == row["comparator"]:
            reasons.append("the arm and the comparator are the same compound")
        effect = number(row["effect"])
        if row["effect"] and effect is None:
            reasons.append(f"`effect` {row['effect']!r} is not a finite number")
        if row["effect_measure"] and row["effect_measure"] not in EFFECT_MEASURES:
            reasons.append(f"`effect_measure` {row['effect_measure']!r} is not one of {EFFECT_MEASURES}")
        if row["improvement_is"] and row["improvement_is"] not in IMPROVEMENT_SIGNS:
            reasons.append(f"`improvement_is` {row['improvement_is']!r} is not `positive` or `negative`")
        elif effect is not None and row["improvement_is"]:
            row["improvement"] = effect * IMPROVEMENT_SIGNS[row["improvement_is"]]
        if row["standard_error"] and (number(row["standard_error"]) is None or number(row["standard_error"]) < 0):
            reasons.append(f"`standard_error` {row['standard_error']!r} is not a number at least 0")
        for name in ("n_arm", "n_comparator"):
            if row[name] and (not row[name].isdigit() or int(row[name]) < 1):
                reasons.append(f"`{name}` {row[name]!r} is not a whole number from 1")
        if readout is not None:
            absent_symptoms = [symptom for symptom in row["symptoms"] if symptom not in readout.symptom_ids]
            compounds = [row["compound_id"]] + ([] if row["comparator"] in ZERO_DRIVE_COMPARATORS else [row["comparator"]])
            absent_compounds = [compound for compound in compounds if compound and compound not in readout.compound_ids]
            if absent_symptoms:
                reasons.append(f"the readout holds no symptom {absent_symptoms}")
            if absent_compounds:
                reasons.append(f"the readout holds no compound {absent_compounds}")
    for column in ANALYSIS_LEVEL_COLUMNS:
        for group, lines in inconsistent_groups(raw, lambda row: row["analysis_id"], lambda row: row[column]).items():
            for line in lines:
                problems[line].append(f"analysis {group!r} has different `{column}` on lines {lines}")
    for group, lines in duplicated_groups(raw, lambda row: (row["analysis_id"], row["item"])).items():
        for line in lines:
            problems[line].append(f"analysis {group[0]!r} gives item {group[1]!r} on more than one line ({lines})")
    for group, lines in inconsistent_groups(raw, lambda row: (row["scale"], row["item"]), lambda row: frozenset(row["symptoms"])).items():
        for line in lines:
            problems[line].append(f"item {group[1]!r} of scale {group[0]!r} is mapped to different `symptom_ids` on lines {lines}")
    rejected = collect_rejections(problems)
    rejected_lines = {rejection.line for rejection in rejected}
    return LoadedRows([row for row in raw if row["line"] not in rejected_lines], rejected, synthetic, str(path), len(raw))


# ---------------------------------------------------------------------------------------------------------------------
# Correlations
# ---------------------------------------------------------------------------------------------------------------------

def is_constant(values: np.ndarray, axis: int) -> np.ndarray:
    spread = np.ptp(values, axis=axis)
    return spread <= 1e-12 * (1.0 + np.max(np.abs(values), axis=axis))


def correlations(observed: np.ndarray, predicted: np.ndarray, method: str) -> np.ndarray:
    """[B, U]: the correlation of each row of observed [B, n] with each column of predicted [n, U] over the n items;
    NaN where either is constant. Spearman ranks both (ties averaged) and correlates the ranks; Kendall is tau-b."""
    observed, predicted = np.asarray(observed, dtype=float), np.asarray(predicted, dtype=float)
    undefined = is_constant(observed, 1)[:, None] | is_constant(predicted, 0)[None, :]
    if method == "spearman":
        observed, predicted = rankdata(observed, axis=1), rankdata(predicted, axis=0)
    if method in ("spearman", "pearson"):
        centred_o = observed - observed.mean(axis=1, keepdims=True)
        centred_p = predicted - predicted.mean(axis=0, keepdims=True)
        with np.errstate(invalid="ignore", divide="ignore"):
            value = (centred_o @ centred_p) / np.sqrt(np.outer((centred_o ** 2).sum(axis=1), (centred_p ** 2).sum(axis=0)))
    elif method == "kendall":
        first, second = np.triu_indices(observed.shape[1], k=1)
        sign_o = np.sign(observed[:, first] - observed[:, second])  # [B, M]
        sign_p = np.sign(predicted[first] - predicted[second])  # [M, U]
        with np.errstate(invalid="ignore", divide="ignore"):
            value = (sign_o @ sign_p) / np.sqrt(np.outer((sign_o != 0).sum(axis=1), (sign_p != 0).sum(axis=0)))
    else:
        raise ValueError(f"correlation must be one of {CORRELATIONS}, not {method!r}")
    return np.where(undefined, np.nan, np.clip(value, -1.0, 1.0))


# ---------------------------------------------------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------------------------------------------------

@dataclass
class Analysis:
    analysis_id: str
    compound: str
    comparator: str
    items: list[str]
    improvement: np.ndarray  # [n]
    predicted: np.ndarray  # [n, U]: each item's relief by each arm compound minus the comparator's


def analyses_of(rows: list[dict], readout: ReliefReadout, units: list[str], reading: tuple[str, str]) -> list[Analysis]:
    """Each analysis of the kept rows with its improvement profile and the model's profile for every arm compound."""
    constructs = sorted({row["symptoms"] for row in rows})
    relief = readout.relief(constructs, reading)  # [I, D]
    construct_row = {construct: i for i, construct in enumerate(constructs)}
    column = {compound: i for i, compound in enumerate(readout.compound_ids)}
    by_analysis: dict[str, list[dict]] = {}
    for row in rows:
        by_analysis.setdefault(row["analysis_id"], []).append(row)
    result = []
    for name in sorted(by_analysis):
        members = sorted(by_analysis[name], key=lambda row: row["line"])
        first = members[0]
        item_rows = [construct_row[row["symptoms"]] for row in members]
        predicted = relief[np.ix_(item_rows, [column[unit] for unit in units])]
        if first["comparator"] not in ZERO_DRIVE_COMPARATORS:
            predicted = predicted - relief[item_rows, column[first["comparator"]]][:, None]
        result.append(Analysis(name, first["compound_id"], first["comparator"], [row["item"] for row in members],
                               np.asarray([row["improvement"] for row in members]), predicted))
    return result


def aggregate_values(values: np.ndarray, own_unit: np.ndarray, num_units: int, aggregate: str) -> np.ndarray:
    """[B]: the mean of values [B, A] over analyses, or over compounds of each compound's mean (NaN left out)."""
    valid = np.isfinite(values)
    filled = np.where(valid, values, 0.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        if aggregate == "per_analysis":
            return filled.sum(axis=1) / valid.sum(axis=1)
        membership = np.zeros((values.shape[1], num_units))
        membership[np.arange(values.shape[1]), own_unit] = 1.0
        per_unit = (filled @ membership) / (valid.astype(float) @ membership)
        counted = np.isfinite(per_unit)
        return np.where(counted, per_unit, 0.0).sum(axis=1) / counted.sum(axis=1)


def score_trial_item_effects(rows: list[dict], readout: ReliefReadout, scoring: TrialItemScoring = TrialItemScoring(),
                             generator: np.random.Generator | None = None) -> dict:
    """The score of test 3 on the kept rows, under `scoring`, with its null."""
    generator = generator if generator is not None else np.random.default_rng(0)
    units = sorted({row["compound_id"] for row in rows})
    all_analyses = analyses_of(rows, readout, units, scoring.reading)
    excluded = [{"analysis_id": a.analysis_id, "reason": f"{len(a.items)} items, fewer than {scoring.min_items}"}
                for a in all_analyses if len(a.items) < scoring.min_items]
    analyses = [a for a in all_analyses if len(a.items) >= scoring.min_items]
    record = {"choices": {**asdict(scoring), "reading": "/".join(scoring.reading)}, "compounds": len(units),
              "analyses": len(analyses), "excluded_analyses": excluded}
    if not analyses:
        return {**record, "score": float("nan"), "null": None, "chance": float("nan"), "per_analysis": [],
                "note": "no analysis has enough items"}
    unit_index = {unit: u for u, unit in enumerate(units)}
    own_unit = np.asarray([unit_index[a.compound] for a in analyses])
    num_units = len(units)
    # rho [A, U]: each analysis against each arm compound's profile
    rho = np.vstack([correlations(a.improvement[None, :], a.predicted, scoring.correlation)[0] for a in analyses])
    # an analysis's comparator, when it is an arm compound too, is never its arm: it is not ranked against the own
    # compound and no permutation of the null gives it to the analysis
    comparator_unit = np.asarray([unit_index.get(a.comparator, -1) for a in analyses])
    rho_counted = np.where(np.isnan(rho), 0.0, rho) if (scoring.undefined == "zero" or scoring.statistic == "own_rank") else rho
    ranks = np.vstack([own_ranks(row[None, :], comparator)[0] for row, comparator in zip(rho_counted, comparator_unit)])
    table = ranks if scoring.statistic == "own_rank" else rho_counted
    larger_is_better = scoring.statistic == "mean_correlation"
    observed = float(aggregate_values(table[np.arange(len(analyses)), own_unit][None, :], own_unit, num_units, scoring.aggregate)[0])

    if scoring.null == "compounds":
        def statistic(permutations: np.ndarray) -> np.ndarray:
            return aggregate_values(table[np.arange(len(analyses))[None, :], permutations[:, own_unit]], own_unit, num_units,
                                    scoring.aggregate)

        colliding = [(own_unit[i], comparator_unit[i]) for i in range(len(analyses)) if comparator_unit[i] >= 0]

        def allowed(permutations: np.ndarray) -> np.ndarray:
            keep = np.ones(len(permutations), dtype=bool)
            for unit, comparator in colliding:
                keep &= permutations[:, unit] != comparator
            return keep

        null = assignment_null(statistic, num_units, observed, generator, scoring.draws, larger_is_better,
                               allowed=allowed if colliding else None)
    else:
        null = items_null(analyses, own_unit, comparator_unit, num_units, observed, scoring, generator)
    chance = null.null_mean
    per_analysis = [{"analysis_id": a.analysis_id, "compound_id": a.compound, "comparator": a.comparator, "items": len(a.items),
                     "own_correlation": None if np.isnan(rho[i, own_unit[i]]) else float(rho[i, own_unit[i]]),
                     "own_rank": float(ranks[i, own_unit[i]])}
                    for i, a in enumerate(analyses)]
    return {**record, "score": observed, "null": null.as_record(), "chance": chance, "per_analysis": per_analysis,
            "undefined_correlations": int(np.isnan(rho[np.arange(len(analyses)), own_unit]).sum())}


def own_ranks(values: np.ndarray, comparator: int) -> np.ndarray:
    """[B, U]: the rank of each column of values [B, U] within its row, 1 the highest, ties averaged; the comparator's
    column (when comparator >= 0) is left out of the ranking and given NaN."""
    values = np.asarray(values, dtype=float).copy()
    if comparator >= 0:
        values[:, comparator] = -np.inf
    ranks = 1.0 + (values[:, None, :] > values[:, :, None]).sum(axis=2) + 0.5 * ((values[:, None, :] == values[:, :, None]).sum(axis=2) - 1)
    if comparator >= 0:
        ranks[:, comparator] = np.nan
    return ranks


def items_null(analyses: list[Analysis], own_unit: np.ndarray, comparator_unit: np.ndarray, num_units: int, observed: float,
               scoring: TrialItemScoring, generator: np.random.Generator) -> NullResult:
    """The statistic with each analysis's items permuted, scoring.draws times; p = (1 + count) / (1 + draws)."""
    columns = []
    for i, analysis in enumerate(analyses):
        order = np.argsort(generator.random((scoring.draws, len(analysis.items))), axis=1)
        values = correlations(analysis.improvement[order], analysis.predicted, scoring.correlation)  # [draws, U]
        if scoring.undefined == "zero" or scoring.statistic == "own_rank":
            values = np.where(np.isnan(values), 0.0, values)
        if scoring.statistic == "own_rank":
            values = own_ranks(values, comparator_unit[i])[:, own_unit[i]]
        else:
            values = values[:, own_unit[i]]
        columns.append(values)
    null = aggregate_values(np.stack(columns, axis=1), own_unit, num_units, scoring.aggregate)
    tolerance = 1e-12
    with np.errstate(invalid="ignore"):
        as_good = null >= observed - tolerance if scoring.statistic == "mean_correlation" else null <= observed + tolerance
    count = int(np.sum(as_good & np.isfinite(null)))
    return NullResult(observed, float(np.nanmean(null)), (1 + count) / (1 + scoring.draws), f"drawn, {scoring.draws}",
                      1.0 / (1 + scoring.draws))


def every_choice(scoring: TrialItemScoring) -> list[TrialItemScoring]:
    """The default and, one at a time, each alternative of every choice."""
    alternatives = {"reading": READINGS, "correlation": CORRELATIONS, "statistic": STATISTICS, "aggregate": AGGREGATES,
                    "null": NULLS, "undefined": UNDEFINED}
    result = [scoring]
    for name, options in alternatives.items():
        result += [TrialItemScoring(**{**asdict(scoring), name: option}) for option in options if option != getattr(scoring, name)]
    return result

