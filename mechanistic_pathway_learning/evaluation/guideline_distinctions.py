"""Test 2 of decision 9.162: whether the modules separate presentations that current guidelines treat differently, "a
known-answer check against knowledge outside the training labels" (the row's words). The input format, its loader and
the scoring.

The input (GUIDELINE_COLUMNS, one CSV). One row is one statement of one guideline about one treatment in one
presentation: the guideline recommends the treatment for the presentation at a tier (1 its first choice, 2 the next,
and so on, as the guideline orders them), or recommends against it. A presentation is mapped once, for the whole file,
to the model's symptoms that make it up (`symptom_ids`), and that set is the construct derived relief is read for; a
treatment is mapped once to the model's compounds it stands for (`compound_ids`; a group the guideline names as one
choice lists several). Every row carries where it was read (PROVENANCE_COLUMNS of
mechanistic_pathway_learning/evaluation/treatment_differentiation.py). load_guideline_rows keeps the rows that pass
every check and reports every other row with its line and every reason.

The scoring (score_guideline_distinctions). Derived relief R[presentation, treatment] is read from the readout by
`derived_relief` (a group's relief is its compounds' mean, GuidelineScoring.group_relief). Each guideline's statements
are coded as a preference value per presentation and treatment (GuidelineScoring.coding). The unit is a contrast the
guideline itself draws (GuidelineScoring.unit):

  `interaction` (default): two presentations P1, P2 and two treatments Ta, Tb, all four cells coded by the same
    guideline, where the guideline's order of Ta and Tb differs between P1 and P2: o = sign(g(P1,Ta) - g(P1,Tb)) -
    sign(g(P2,Ta) - g(P2,Tb)) is not 0. Only the order of two treatments within a presentation is read, never the
    distance between tiers. The model's side is the difference in differences d = [R(P1,Ta) - R(P1,Tb)] - [R(P2,Ta) -
    R(P2,Tb)], which cancels a treatment's overall potency and a presentation's overall relievability, so a contrast
    asks only whether the modules separate the two presentations the way the guideline does. The contrast agrees when
    sign(d) = sign(o).
  `within_presentation`: two treatments in one presentation that the guideline orders; it agrees when the model's
    relief orders them the same way. It reads overall potency, which the readout's single exposure per compound may
    not carry, so it is the secondary unit.

A contrast whose |d| is at most GuidelineScoring.tie_tolerance is a tie (GuidelineScoring.ties). The score is the share
of contrasts agreeing (GuidelineScoring.aggregate: averaged within each guideline and then over guidelines, or over
all contrasts); chance is 0.5. Its null permutes the treatments' relief columns (or the presentations' rows,
GuidelineScoring.null) over every permutation, or GuidelineScoring.draws of them, by assignment_null, as test 1
permutes relievers over classes.

Decision 9.162 sets none of these choices: each is a parameter whose default is a proposal for the owner
(CHOICE_PROPOSALS), not a decision. Run by experiments/run_guideline_distinctions_test.py.
"""
from __future__ import annotations

import itertools
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

from mechanistic_pathway_learning.evaluation.treatment_differentiation import (
    PRIMARY_READING,
    PROVENANCE_COLUMNS,
    READINGS,
    Column,
    LoadedRows,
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

DIRECTIONS = ("for", "against")
GUIDELINE_COLUMNS = (
    Column("guideline_id", "always", "one guideline document in one version; every row of one guideline names the same "
           "`source`"),
    Column("presentation_id", "always", "the presentation, one identifier for the whole file, so that two guidelines' "
           "statements about the same presentation meet"),
    Column("presentation_as_written", "always", "the guideline's own words for the presentation"),
    Column("symptom_ids", "always", "the model's symptoms that make up the presentation, `;`-separated, as the readout "
           "names them (the symptom constructs, such as `target_symptom` of configs/symptom_construct_additions.csv); the "
           "same set on every row of one `presentation_id`; the construct derived relief is read for"),
    Column("treatment_id", "always", "the treatment as the guideline names one choice, one identifier for the whole file"),
    Column("treatment_as_written", "always", "the guideline's own words for the treatment"),
    Column("compound_ids", "always", "the model's compounds the treatment stands for, `;`-separated, as the readout names "
           "them (the `perturbation_id` of configs/curated_drug_targets.csv); several for a group the guideline names as "
           "one choice; the same set on every row of one `treatment_id`"),
    Column("direction", "always", "`for` (the guideline recommends the treatment in this presentation) or `against` (it "
           "recommends against it)"),
    Column("tier", "on a `for` row", "the guideline's order of preference in this presentation: 1 its first choice, 2 the "
           "next, and so on; empty on an `against` row; one treatment has one row per guideline and presentation"),
) + PROVENANCE_COLUMNS

UNITS = ("interaction", "within_presentation")
CODINGS = ("ordinal", "first_tier", "for_against")
UNLISTED = ("missing", "below_every_listed")
TIES = ("half", "drop", "disagree")
AGGREGATES = ("per_guideline", "per_contrast")
NULLS = ("treatments", "presentations")
GROUP_RELIEFS = ("mean", "max")


@dataclass(frozen=True)
class GuidelineScoring:
    """The choices of the scoring; every default is a proposal for the owner (CHOICE_PROPOSALS)."""
    reading: tuple[str, str] = PRIMARY_READING
    unit: str = "interaction"
    coding: str = "ordinal"
    unlisted: str = "missing"
    ties: str = "half"
    aggregate: str = "per_guideline"
    null: str = "treatments"
    group_relief: str = "mean"
    tie_tolerance: float = 1e-12
    draws: int = 20_000

    def __post_init__(self) -> None:
        for name, allowed in (("reading", READINGS), ("unit", UNITS), ("coding", CODINGS), ("unlisted", UNLISTED),
                              ("ties", TIES), ("aggregate", AGGREGATES), ("null", NULLS), ("group_relief", GROUP_RELIEFS)):
            if getattr(self, name) not in allowed:
                raise ValueError(f"{name} must be one of {allowed}, not {getattr(self, name)!r}")
        if self.tie_tolerance < 0 or self.draws < 1:
            raise ValueError("tie_tolerance must be at least 0 and draws at least 1")


CHOICE_PROPOSALS = [
    ("reading", "`joint` / `activation_fall`, the library's default and test 1's primary reading",
     "every reading of derived_relief (`joint` or `mean_link` weighting, `activation_fall` or `logit` opposition); the "
     "owner's open choice from test 1"),
    ("unit", "`interaction`: two presentations and two treatments whose order the guideline reverses or breaks between "
     "the presentations, scored by the sign of the model's difference in differences",
     "`within_presentation`: two treatments the guideline orders in one presentation, which reads overall potency"),
    ("coding", "`ordinal`: the tiers as an order, `against` below every tier",
     "`first_tier`: the guideline's first choice against everything else; `for_against`: any recommendation against a "
     "recommendation against, tiers ignored"),
    ("tier distances", "never read: a contrast uses only the order of two treatments within a presentation",
     "none built (tiers as interval numbers would read the guideline's numbering as a scale)"),
    ("unlisted", "`missing`: a treatment a guideline does not code in a presentation is not compared there",
     "`below_every_listed`: a treatment the guideline codes in some presentation it covers but not in this one is read "
     "as below every tier it lists here and above `against`, so a guideline's silence counts as not preferring it"),
    ("ties", "`half`: a contrast the model ties (|d| at most the tolerance, 1e-12) counts one half",
     "`drop`: left out of the score; `disagree`: counts against"),
    ("aggregate", "`per_guideline`: each guideline's share of agreeing contrasts, then the mean over guidelines, so that a "
     "long guideline does not outweigh a short one", "`per_contrast`: the share over every contrast"),
    ("null", "`treatments`: the treatments' relief columns permuted, every permutation when there are at most 50,000, "
     "else 20,000 drawn", "`presentations`: the presentations' rows permuted"),
    ("group_relief", "`mean`: a treatment standing for several compounds has their mean relief",
     "`max`: the relief of its best compound"),
    ("guidelines that disagree", "each guideline's contrasts are scored as it draws them, and contrasts two guidelines "
     "draw in opposite directions are counted and reported", "none built"),
]


# ---------------------------------------------------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------------------------------------------------

def load_guideline_rows(path: Path, readout: ReliefReadout | None = None, bibliography: set[str] | None = None) -> LoadedRows:
    """The rows of a guideline-distinction CSV that pass every check, and a Rejection for every other row.

    Each kept row gains `symptoms` and `compounds` (tuples of identifiers) and `tier_number` (an int, or None on an
    `against` row). With a readout, a row naming a symptom or a compound it does not hold is rejected; with a
    bibliography, a sourced row whose `source` is not one of its keys is rejected."""
    raw, synthetic = read_rows(path, GUIDELINE_COLUMNS)
    problems: dict[int, list[str]] = {row["line"]: [] for row in raw}
    for row in raw:
        reasons = problems[row["line"]]
        reasons += required_cell_problems(row, GUIDELINE_COLUMNS, synthetic)
        reasons += provenance_problems(row, synthetic, bibliography)
        row["symptoms"], symptom_problems = identifiers(row["symptom_ids"])
        row["compounds"], compound_problems = identifiers(row["compound_ids"])
        reasons += [f"`symptom_ids`: {problem}" for problem in symptom_problems]
        reasons += [f"`compound_ids`: {problem}" for problem in compound_problems]
        row["tier_number"] = None
        if row["direction"] and row["direction"] not in DIRECTIONS:
            reasons.append(f"`direction` {row['direction']!r} is not one of {DIRECTIONS}")
        elif row["direction"] == "for":
            if not row["tier"].isdigit() or int(row["tier"]) < 1:
                reasons.append(f"a `for` row needs `tier` a whole number from 1, not {row['tier']!r}")
            else:
                row["tier_number"] = int(row["tier"])
        elif row["direction"] == "against" and row["tier"]:
            reasons.append(f"an `against` row has no `tier`, not {row['tier']!r}")
        if readout is not None:
            absent_symptoms = [symptom for symptom in row["symptoms"] if symptom not in readout.symptom_ids]
            absent_compounds = [compound for compound in row["compounds"] if compound not in readout.compound_ids]
            if absent_symptoms:
                reasons.append(f"the readout holds no symptom {absent_symptoms}")
            if absent_compounds:
                reasons.append(f"the readout holds no compound {absent_compounds}")
    for group, lines in inconsistent_groups(raw, lambda row: row["presentation_id"],
                                            lambda row: frozenset(row["symptoms"])).items():
        for line in lines:
            problems[line].append(f"presentation {group!r} is mapped to different `symptom_ids` on lines {lines}")
    for group, lines in inconsistent_groups(raw, lambda row: row["treatment_id"], lambda row: frozenset(row["compounds"])).items():
        for line in lines:
            problems[line].append(f"treatment {group!r} is mapped to different `compound_ids` on lines {lines}")
    for group, lines in inconsistent_groups(raw, lambda row: row["guideline_id"], lambda row: row["source"]).items():
        for line in lines:
            problems[line].append(f"guideline {group!r} names different sources on lines {lines}")
    for group, lines in duplicated_groups(raw, lambda row: (row["guideline_id"], row["presentation_id"], row["treatment_id"])).items():
        for line in lines:
            problems[line].append(f"guideline {group[0]!r} codes treatment {group[2]!r} in presentation {group[1]!r} on "
                                  f"more than one line ({lines})")
    rejected = collect_rejections(problems)
    rejected_lines = {rejection.line for rejection in rejected}
    return LoadedRows([row for row in raw if row["line"] not in rejected_lines], rejected, synthetic, str(path), len(raw))


# ---------------------------------------------------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------------------------------------------------

@dataclass
class Contrasts:
    """The contrasts the guidelines draw, as index arrays into the presentations and treatments.

    The model's side of contrast n is d_n = R[p1, ta] - R[p1, tb] - w (R[p2, ta] - R[p2, tb]), w = 1 for an
    interaction and 0 within a presentation (p2 = p1 then); direction[n] is the guideline's sign of the same quantity."""
    guideline: np.ndarray
    p1: np.ndarray
    p2: np.ndarray
    ta: np.ndarray
    tb: np.ndarray
    weight: np.ndarray
    direction: np.ndarray
    conflicting: int


def coded_preferences(rows: list[dict], presentations: list[str], treatments: list[str], guidelines: list[str],
                      coding: str, unlisted: str) -> np.ndarray:
    """V [G, P, T]: each guideline's coded preference of each treatment in each presentation (larger preferred), NaN
    where it codes none (filled for `below_every_listed` in the presentations the guideline covers)."""
    p_index = {name: i for i, name in enumerate(presentations)}
    t_index = {name: i for i, name in enumerate(treatments)}
    g_index = {name: i for i, name in enumerate(guidelines)}
    top_tier = max([row["tier_number"] for row in rows if row["tier_number"] is not None], default=1)
    if coding == "ordinal":
        value_of_tier, value_unlisted, value_against = (lambda tier: -float(tier)), -(top_tier + 1.0), -(top_tier + 2.0)
    elif coding == "first_tier":
        value_of_tier, value_unlisted, value_against = (lambda tier: 1.0 if tier == 1 else 0.0), 0.0, 0.0
    else:  # for_against
        value_of_tier, value_unlisted, value_against = (lambda tier: 1.0), 0.5, 0.0
    values = np.full((len(guidelines), len(presentations), len(treatments)), np.nan)
    for row in rows:
        cell = (g_index[row["guideline_id"]], p_index[row["presentation_id"]], t_index[row["treatment_id"]])
        values[cell] = value_against if row["direction"] == "against" else value_of_tier(row["tier_number"])
    if unlisted == "below_every_listed":
        for g in range(len(guidelines)):
            covered = ~np.all(np.isnan(values[g]), axis=1)  # presentations the guideline codes anything in
            named = ~np.all(np.isnan(values[g]), axis=0)  # treatments it codes anywhere
            block = values[g][np.ix_(covered, named)]
            block[np.isnan(block)] = value_unlisted
            values[g][np.ix_(covered, named)] = block
    return values


def guideline_contrasts(values: np.ndarray, unit: str) -> Contrasts:
    """Every contrast each guideline draws (see the module docstring), from its coded preferences V [G, P, T]."""
    records = []
    num_guidelines, num_presentations, num_treatments = values.shape
    for g in range(num_guidelines):
        for ta, tb in itertools.combinations(range(num_treatments), 2):
            order = np.sign(values[g, :, ta] - values[g, :, tb])  # [P], NaN where either is uncoded
            if unit == "within_presentation":
                for p in np.flatnonzero(np.isfinite(order) & (order != 0)):
                    records.append((g, p, p, ta, tb, 0.0, order[p]))
                continue
            for p1, p2 in itertools.combinations(np.flatnonzero(np.isfinite(order)), 2):
                shift = order[p1] - order[p2]
                if shift != 0:
                    records.append((g, p1, p2, ta, tb, 1.0, np.sign(shift)))
    columns = list(zip(*records)) if records else [[] for _ in range(7)]
    guideline, p1, p2, ta, tb, weight, direction = (np.asarray(column, dtype=float if i >= 5 else int)
                                                    for i, column in enumerate(columns))
    directions: dict = {}
    for n in range(len(guideline)):
        directions.setdefault((p1[n], p2[n], ta[n], tb[n]), set()).add(direction[n])
    conflicting = sum(len(signs) > 1 for signs in directions.values())
    return Contrasts(guideline, p1, p2, ta, tb, weight, direction, conflicting)


def treatment_relief(rows: list[dict], readout: ReliefReadout, presentations: list[str], treatments: list[str],
                     reading: tuple[str, str], group_relief: str) -> np.ndarray:
    """R [P, T]: the derived relief of each presentation's construct by each treatment (its compounds' mean or max)."""
    symptoms_of = {row["presentation_id"]: row["symptoms"] for row in rows}
    compounds_of = {row["treatment_id"]: row["compounds"] for row in rows}
    by_compound = readout.relief([symptoms_of[name] for name in presentations], reading)  # [P, D]
    column = {compound: i for i, compound in enumerate(readout.compound_ids)}
    combine = np.mean if group_relief == "mean" else np.max
    return np.stack([combine(by_compound[:, [column[c] for c in compounds_of[name]]], axis=1) for name in treatments], axis=1)


def agreement(differences: np.ndarray, direction: np.ndarray, ties: str, tolerance: float) -> np.ndarray:
    """[..., N]: 1 where sign(d) is the guideline's direction, 0 where it is not, and for a tie (|d| <= tolerance) 0.5,
    NaN (left out) or 0 by `ties`."""
    agrees = (np.sign(differences) == direction).astype(float)
    tied = np.abs(differences) <= tolerance
    return np.where(tied, {"half": 0.5, "drop": np.nan, "disagree": 0.0}[ties], agrees)


def aggregate_agreement(agree: np.ndarray, guideline: np.ndarray, num_guidelines: int, aggregate: str) -> np.ndarray:
    """[B]: the score of each row of agree [B, N]: the mean over contrasts, or over guidelines of each one's mean."""
    valid = np.isfinite(agree)
    filled = np.where(valid, agree, 0.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        if aggregate == "per_contrast":
            return filled.sum(axis=1) / valid.sum(axis=1)
        membership = np.zeros((agree.shape[1], num_guidelines))
        membership[np.arange(agree.shape[1]), guideline] = 1.0
        per_guideline = (filled @ membership) / (valid.astype(float) @ membership)  # [B, G], NaN without contrasts
        counted = np.isfinite(per_guideline)
        return np.where(counted, per_guideline, 0.0).sum(axis=1) / counted.sum(axis=1)


def model_differences(relief: np.ndarray, contrasts: Contrasts, presentation_rows: np.ndarray | None = None,
                      treatment_columns: np.ndarray | None = None) -> np.ndarray:
    """[B, N] (or [1, N]): each contrast's d with presentation p read as presentation_rows[b, p] and treatment t as
    treatment_columns[b, t] (the identity when None)."""
    c = contrasts
    if treatment_columns is not None:
        ta, tb = treatment_columns[:, c.ta], treatment_columns[:, c.tb]
        p1, p2 = c.p1[None, :], c.p2[None, :]
    elif presentation_rows is not None:
        p1, p2 = presentation_rows[:, c.p1], presentation_rows[:, c.p2]
        ta, tb = c.ta[None, :], c.tb[None, :]
    else:
        p1, p2, ta, tb = c.p1[None, :], c.p2[None, :], c.ta[None, :], c.tb[None, :]
    return relief[p1, ta] - relief[p1, tb] - c.weight[None, :] * (relief[p2, ta] - relief[p2, tb])


def score_guideline_distinctions(rows: list[dict], readout: ReliefReadout, scoring: GuidelineScoring = GuidelineScoring(),
                                 generator: np.random.Generator | None = None, details: bool = False) -> dict:
    """The score of test 2 on the kept rows, under `scoring`, with its null. `details` adds each contrast."""
    generator = generator if generator is not None else np.random.default_rng(0)
    presentations = sorted({row["presentation_id"] for row in rows})
    treatments = sorted({row["treatment_id"] for row in rows})
    guidelines = sorted({row["guideline_id"] for row in rows})
    values = coded_preferences(rows, presentations, treatments, guidelines, scoring.coding, scoring.unlisted)
    contrasts = guideline_contrasts(values, scoring.unit)
    record = {"choices": {**asdict(scoring), "reading": "/".join(scoring.reading)}, "presentations": len(presentations),
              "treatments": len(treatments), "guidelines": len(guidelines), "contrasts": int(len(contrasts.guideline)),
              "conflicting_contrasts": contrasts.conflicting, "chance": 0.5}
    if not len(contrasts.guideline):
        return {**record, "score": float("nan"), "ties": 0, "null": None, "per_guideline": [],
                "note": "the guidelines draw no contrast of this unit"}
    relief = treatment_relief(rows, readout, presentations, treatments, scoring.reading, scoring.group_relief)
    differences = model_differences(relief, contrasts)
    agree = agreement(differences, contrasts.direction[None, :], scoring.ties, scoring.tie_tolerance)
    observed = float(aggregate_agreement(agree, contrasts.guideline, len(guidelines), scoring.aggregate)[0])

    def statistic(permutations: np.ndarray) -> np.ndarray:
        permuted = (model_differences(relief, contrasts, treatment_columns=permutations) if scoring.null == "treatments"
                    else model_differences(relief, contrasts, presentation_rows=permutations))
        return aggregate_agreement(agreement(permuted, contrasts.direction[None, :], scoring.ties, scoring.tie_tolerance),
                                   contrasts.guideline, len(guidelines), scoring.aggregate)

    units = len(treatments) if scoring.null == "treatments" else len(presentations)
    null = assignment_null(statistic, units, observed, generator, scoring.draws)
    per_guideline = []
    for g, name in enumerate(guidelines):
        mine = contrasts.guideline == g
        values_g = agree[0, mine]
        per_guideline.append({"guideline_id": name, "contrasts": int(mine.sum()),
                              "agreement": float(np.nanmean(values_g)) if np.any(np.isfinite(values_g)) else float("nan")})
    record.update({"score": observed, "ties": int(np.sum(np.abs(differences) <= scoring.tie_tolerance)),
                   "null": null.as_record(), "per_guideline": per_guideline})
    if details:
        record["contrast_list"] = [
            {"guideline_id": guidelines[contrasts.guideline[n]], "presentations": [presentations[contrasts.p1[n]], presentations[contrasts.p2[n]]],
             "treatments": [treatments[contrasts.ta[n]], treatments[contrasts.tb[n]]], "unit": scoring.unit,
             "guideline_direction": int(contrasts.direction[n]), "model_difference": float(differences[0, n]),
             "agreement": None if np.isnan(agree[0, n]) else float(agree[0, n])}
            for n in range(len(contrasts.guideline))]
    return record


def every_choice(scoring: GuidelineScoring) -> list[GuidelineScoring]:
    """The default and, one at a time, each alternative of every choice."""
    alternatives = {"reading": READINGS, "unit": UNITS, "coding": CODINGS, "unlisted": UNLISTED, "ties": TIES,
                    "aggregate": AGGREGATES, "null": NULLS, "group_relief": GROUP_RELIEFS}
    result = [scoring]
    for name, options in alternatives.items():
        result += [GuidelineScoring(**{**asdict(scoring), name: option}) for option in options if option != getattr(scoring, name)]
    return result
