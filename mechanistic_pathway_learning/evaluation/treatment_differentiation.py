"""What tests 2 and 3 of decision 9.162 share: the model readout derived relief is read from, the provenance every input
row carries, the loader's rejection report, and the permutation null.

Decision 9.162 (the owner, 5 December 2026) tests the claim that the mechanism-driven nosology differentiates treatment
three ways. Test 1 is the planted check (experiments/run_planted_treatment_differentiation.py). Test 2 compares the
model's derived relief with the treatment distinctions clinical guidelines draw between presentations
(mechanistic_pathway_learning/evaluation/guideline_distinctions.py); test 3 compares it with item-level effects that
trial reports give per symptom item (mechanistic_pathway_learning/evaluation/trial_item_effects.py). Relief is derived
by route (b) of decision 9.131 ("derived, no relief labels trained"): `derived_relief` of
mechanistic_pathway_learning/models/derived_relief.py, read here exactly as test 1 reads it, so nothing is fitted to a
relief label and both tests compare against data outside training.

The readout (ReliefReadout, a JSON file of format READOUT_FORMAT). Derived relief needs, from the induces-trained
model, each compound's module drive Delta [D, K] (the change its predicted field makes to each module's activation
logit against no perturbation), each module's induces link to each symptom [K, S] and each symptom's leak [S], with the
compound and symptom identifiers the input rows name. The registered head has no such readout yet (9.131's addition of
5 December 2026: route (b) "is not applied to the registered head"), so the readout is its own file, which a later
build of the head writes and which carries the graph it was measured on (CLAUDE.md, "A measurement carries the graph
it was taken on"). The synthetic runs build one from a planted world
(mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py).

Provenance (PROVENANCE_COLUMNS). Every input row says where its values were read, so a sourced row names its source.
A row whose `source` is SYNTHETIC_SOURCE was made by a generator and is not evidence; a file is either wholly synthetic
or wholly sourced, and a mix is refused, so that a page can say in its first lines whether its inputs are synthetic.
A sourced row needs its locator, the source's words the row was coded from, the date it was read and the pass that
read it; its `source` is a key of docs/references.bib when the run is given the bibliography.

The rejection report. A loader checks every row and returns the rows it keeps and, for every row it does not keep, the
CSV line and every reason; a defect of the file itself (a missing or unknown column, a mix of synthetic and sourced
rows, an empty file) raises InputFormatError instead.

The null (assignment_null). Each test's statistic is compared with its value under every permutation of a set of
units (the treatments of test 2, the compounds of test 3), enumerated when there are at most EXACT_PERMUTATION_LIMIT
permutations (the identity included, so the smallest p is 1 / n!) and drawn otherwise (p = (1 + count) / (1 +
draws)), as test 1 does.
"""
from __future__ import annotations

import csv
import itertools
import json
import math
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Callable, Iterable

import numpy as np

from mechanistic_pathway_learning.models.derived_relief import CONSTRUCT_WEIGHTINGS, OPPOSITIONS, derived_relief

READOUT_FORMAT = "relief_readout/1"
SYNTHETIC_SOURCE = "synthetic"
PRIMARY_READING = ("joint", "activation_fall")  # derived_relief's defaults, test 1's primary reading
READINGS = tuple(itertools.product(CONSTRUCT_WEIGHTINGS, OPPOSITIONS))
EXACT_PERMUTATION_LIMIT = 50_000  # as test 1: 8! = 40,320 permutations are enumerated, 9! = 362,880 are drawn
IDENTIFIER_SEPARATOR = ";"
DEFAULT_BIBLIOGRAPHY = Path("docs/references.bib")


class InputFormatError(ValueError):
    """A defect of an input file as a whole, not of one row."""


@dataclass(frozen=True)
class Column:
    """One column of an input CSV. `required`: "always", "sourced" (required on a sourced row, optional on a synthetic
    one) or "optional"."""
    name: str
    required: str
    meaning: str


PROVENANCE_COLUMNS = (
    Column("source", "always", f"where the row's values were read: a key of docs/references.bib for a sourced row, or "
           f"`{SYNTHETIC_SOURCE}` for a row a generator made, which is not evidence; one file is all one or the other"),
    Column("locator", "sourced", "where in the source: section, recommendation number, table, figure or page"),
    Column("quote", "sourced", "the source's own words the row was coded from, verbatim"),
    Column("read_on", "sourced", "the date the value was read, YYYY-MM-DD"),
    Column("read_by", "sourced", "the pass that read it: its report or progress log, and the model it ran on"),
    Column("saved_copy", "optional", "the path of the saved copy of the page or file read, if one was saved"),
    Column("second_sources", "optional", "the second sources tried for the row and what each said (CLAUDE.md, "
           "\"Manual curation takes more than one source where possible\"); a row resting on one source says so here"),
    Column("note", "optional", "anything else a reader needs, such as a disagreement between sources"),
)


def column_table(columns: Iterable[Column]) -> list[str]:
    """The Markdown table of a schema: column, when required, meaning."""
    lines = ["| column | required | meaning |", "|---|---|---|"]
    lines += [f"| `{column.name}` | {column.required} | {column.meaning} |" for column in columns]
    return lines


# ---------------------------------------------------------------------------------------------------------------------
# The readout
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class ReliefReadout:
    """What derived relief reads from the induces-trained model, with the identifiers the input rows name.

    module_drive [D, K]: Delta_k(c) for each compound (negative opposes the module); induces_link [K, S] in [0, 1];
    leak [S] in [0, 1). measured_on names the graph (release or build directory) and the model run it was read from;
    `synthetic` is True for a readout a generator made."""
    compound_ids: tuple[str, ...]
    symptom_ids: tuple[str, ...]
    module_drive: np.ndarray
    induces_link: np.ndarray
    leak: np.ndarray
    measured_on: str
    measured_date: str
    synthetic: bool

    def __post_init__(self) -> None:
        drive, links, leak = (np.asarray(self.module_drive, dtype=float), np.asarray(self.induces_link, dtype=float),
                              np.asarray(self.leak, dtype=float))
        if len(set(self.compound_ids)) != len(self.compound_ids) or len(set(self.symptom_ids)) != len(self.symptom_ids):
            raise InputFormatError("the readout's compound and symptom identifiers must each be unique")
        if drive.shape != (len(self.compound_ids), links.shape[0]) or links.shape != (links.shape[0], len(self.symptom_ids)):
            raise InputFormatError(f"the readout's shapes disagree: drive {drive.shape}, links {links.shape}, "
                                   f"{len(self.compound_ids)} compounds, {len(self.symptom_ids)} symptoms")
        if leak.shape != (len(self.symptom_ids),):
            raise InputFormatError(f"the readout's leak must have one value per symptom, not shape {leak.shape}")
        if not np.all(np.isfinite(drive)) or np.any((links < 0) | (links > 1)) or np.any((leak < 0) | (leak >= 1)):
            raise InputFormatError("the readout's drives must be finite, its links in [0, 1] and its leaks in [0, 1)")
        object.__setattr__(self, "module_drive", drive)
        object.__setattr__(self, "induces_link", links)
        object.__setattr__(self, "leak", leak)

    def relief(self, constructs: list[tuple[str, ...]], reading: tuple[str, str] = PRIMARY_READING) -> np.ndarray:
        """[C, D]: the derived relief of each construct (a tuple of symptom identifiers) by every compound of the
        readout, by `derived_relief` under `reading` (construct weighting, opposition)."""
        index = {symptom: position for position, symptom in enumerate(self.symptom_ids)}
        membership = np.zeros((len(constructs), len(self.symptom_ids)), dtype=bool)
        for row, construct in enumerate(constructs):
            membership[row, [index[symptom] for symptom in construct]] = True
        return derived_relief(self.module_drive, self.induces_link, membership, self.leak, *reading)

    def as_record(self) -> dict:
        return {"format": READOUT_FORMAT, "measured_on": self.measured_on, "measured_date": self.measured_date,
                "synthetic": self.synthetic, "compound_ids": list(self.compound_ids), "symptom_ids": list(self.symptom_ids),
                "module_drive": self.module_drive.tolist(), "induces_link": self.induces_link.tolist(), "leak": self.leak.tolist()}


def readout_from_record(record: dict) -> ReliefReadout:
    if record.get("format") != READOUT_FORMAT:
        raise InputFormatError(f"a readout must say format {READOUT_FORMAT!r}, not {record.get('format')!r}")
    missing = [key for key in ("measured_on", "measured_date", "synthetic", "compound_ids", "symptom_ids", "module_drive",
                               "induces_link", "leak") if key not in record]
    if missing:
        raise InputFormatError(f"the readout lacks {missing}")
    if not str(record["measured_on"]).strip():
        raise InputFormatError("a readout names the graph and the model run it was measured on")
    return ReliefReadout(tuple(record["compound_ids"]), tuple(record["symptom_ids"]), np.asarray(record["module_drive"], dtype=float),
                         np.asarray(record["induces_link"], dtype=float), np.asarray(record["leak"], dtype=float),
                         str(record["measured_on"]), str(record["measured_date"]), bool(record["synthetic"]))


def load_readout(path: Path) -> ReliefReadout:
    return readout_from_record(json.loads(Path(path).read_text(encoding="utf-8")))


# ---------------------------------------------------------------------------------------------------------------------
# Reading an input file
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Rejection:
    """A row the loader did not keep: its CSV line (the header is line 1) and every reason."""
    line: int
    reasons: tuple[str, ...]

    def as_record(self) -> dict:
        return {"line": self.line, "reasons": list(self.reasons)}


@dataclass
class LoadedRows:
    """What a loader returns: the rows kept (each a dict with its `line`), the rejections, and whether the file is
    synthetic."""
    rows: list[dict]
    rejected: list[Rejection]
    synthetic: bool
    path: str
    total_rows: int = 0
    notes: list[str] = field(default_factory=list)


def read_rows(path: Path, columns: tuple[Column, ...]) -> tuple[list[dict], bool]:
    """Every row of the CSV at `path` with its line, cells stripped; whether it is synthetic. Raises InputFormatError
    for a missing or unknown column, an empty file, or a mix of synthetic and sourced rows."""
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []
        names = [column.name for column in columns]
        missing = [name for name in names if name not in header]
        unknown = [name for name in header if name not in names]
        if missing or unknown:
            raise InputFormatError(f"{path}: missing columns {missing}, unknown columns {unknown}; the schema is fixed")
        rows = []
        for row in reader:
            if None in row:
                raise InputFormatError(f"{path}, line {reader.line_num}: more cells than columns")
            rows.append({"line": reader.line_num, **{key: (value or "").strip() for key, value in row.items()}})
    if not rows:
        raise InputFormatError(f"{path}: no rows")
    kinds = {row["source"] == SYNTHETIC_SOURCE for row in rows}
    if len(kinds) > 1:
        raise InputFormatError(f"{path}: synthetic and sourced rows are mixed; a file is all one or the other")
    return rows, kinds == {True}


def write_rows(path: Path, columns: tuple[Column, ...], rows: list[dict]) -> None:
    """Write rows (dicts by column name; a missing cell is empty) under the schema's header, in its column order."""
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[column.name for column in columns], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column.name: row.get(column.name, "") for column in columns})


def required_cell_problems(row: dict, columns: tuple[Column, ...], synthetic: bool) -> list[str]:
    """A reason for each required cell that is empty."""
    return [f"`{column.name}` is empty" for column in columns
            if (column.required == "always" or (column.required == "sourced" and not synthetic)) and not row[column.name]]


def provenance_problems(row: dict, synthetic: bool, bibliography: set[str] | None) -> list[str]:
    """Reasons a row's provenance is not acceptable (the empty cells are required_cell_problems')."""
    problems = []
    if synthetic:
        return problems
    if row["read_on"]:
        try:
            read_on = date.fromisoformat(row["read_on"])
            if read_on > date.today():
                problems.append(f"`read_on` {row['read_on']} is after today")
        except ValueError:
            problems.append(f"`read_on` {row['read_on']!r} is not a date YYYY-MM-DD")
    if bibliography is not None and row["source"] and row["source"] not in bibliography:
        problems.append(f"`source` {row['source']!r} is not a key of the bibliography")
    return problems


def identifiers(cell: str) -> tuple[tuple[str, ...], list[str]]:
    """The identifiers of a `;`-separated cell, and the reasons it is not acceptable (empty, an empty or repeated
    identifier)."""
    parts = tuple(part.strip() for part in cell.split(IDENTIFIER_SEPARATOR))
    problems = []
    if not cell:
        return (), problems  # an empty required cell is reported by required_cell_problems
    if any(not part for part in parts):
        problems.append(f"{cell!r} holds an empty identifier")
    if len(set(parts)) != len(parts):
        problems.append(f"{cell!r} repeats an identifier")
    return tuple(part for part in parts if part), problems


def bibliography_keys(path: Path) -> set[str]:
    """The entry keys of a BibTeX file."""
    return set(re.findall(r"^\s*@\w+\s*\{\s*([^,\s]+)\s*,", Path(path).read_text(encoding="utf-8"), flags=re.MULTILINE))


def inconsistent_groups(rows: list[dict], key: Callable[[dict], object], value: Callable[[dict], object]) -> dict:
    """{group key: the lines of its rows} for every group whose rows do not all carry the same value."""
    seen: dict = {}
    for row in rows:
        seen.setdefault(key(row), []).append(row)
    return {group: [row["line"] for row in members] for group, members in seen.items()
            if len({value(row) for row in members}) > 1}


def duplicated_groups(rows: list[dict], key: Callable[[dict], object]) -> dict:
    """{group key: the lines of its rows} for every key more than one row carries."""
    seen: dict = {}
    for row in rows:
        seen.setdefault(key(row), []).append(row["line"])
    return {group: lines for group, lines in seen.items() if len(lines) > 1}


def collect_rejections(problems: dict[int, list[str]]) -> list[Rejection]:
    return [Rejection(line, tuple(dict.fromkeys(reasons))) for line, reasons in sorted(problems.items()) if reasons]


def rejection_lines(rejected: list[Rejection]) -> list[str]:
    """A Markdown table of the rejections, or a sentence saying there are none."""
    if not rejected:
        return ["No row was rejected."]
    lines = ["| CSV line | why it was rejected |", "|---|---|"]
    lines += [f"| {rejection.line} | {'; '.join(rejection.reasons)} |" for rejection in rejected]
    return lines


# ---------------------------------------------------------------------------------------------------------------------
# The null
# ---------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class NullResult:
    observed: float
    null_mean: float
    p: float
    permutations: str  # "exact, n!" or "drawn, count"
    smallest_p: float

    def as_record(self) -> dict:
        return {"observed": self.observed, "null_mean": self.null_mean, "p": self.p, "permutations": self.permutations,
                "smallest_p": self.smallest_p}


def assignment_null(statistic: Callable[[np.ndarray], np.ndarray], num_units: int, observed: float,
                    generator: np.random.Generator, draws: int, larger_is_better: bool = True,
                    limit: int = EXACT_PERMUTATION_LIMIT, batch: int = 2_000,
                    allowed: Callable[[np.ndarray], np.ndarray] | None = None) -> NullResult:
    """The statistic under permutations of `num_units` units against its observed value.

    statistic(permutations [B, num_units]) -> [B]: the statistic with unit u read as unit permutations[b, u]. Every
    permutation is enumerated (the identity among them) when num_units! <= limit, p the share at least as good as the
    observed; otherwise `draws` are drawn and p = (1 + count) / (1 + draws). allowed(permutations) -> [B] bool, when
    given, keeps only the permutations the observed assignment could have been (test 3: no analysis given its own
    comparator as its arm); the identity must be one of them. A NaN statistic never counts as at least as good, and an
    observed value that is NaN (no contrast or analysis left) has p NaN."""
    exact = math.factorial(num_units) <= limit
    values = []
    if exact:
        permutations = np.asarray(list(itertools.permutations(range(num_units))), dtype=int).reshape(-1, num_units)
        if allowed is not None:
            permutations = permutations[allowed(permutations)]
        for start in range(0, len(permutations), batch):
            values.append(np.asarray(statistic(permutations[start:start + batch]), dtype=float))
    else:
        kept, attempts = 0, 0
        while kept < draws:
            attempts += 1
            if attempts > 1_000:
                raise RuntimeError("fewer than one drawn permutation in a thousand is allowed; the null cannot be drawn")
            permutations = np.argsort(generator.random((batch, num_units)), axis=1)
            if allowed is not None:
                permutations = permutations[allowed(permutations)]
            permutations = permutations[:draws - kept]
            if len(permutations):
                values.append(np.asarray(statistic(permutations), dtype=float))
                kept += len(permutations)
    null = np.concatenate(values) if values else np.zeros(0)
    tolerance = 1e-12
    with np.errstate(invalid="ignore"):
        as_good = null >= observed - tolerance if larger_is_better else null <= observed + tolerance
    count = int(np.sum(as_good & np.isfinite(null)))
    null_mean = float(np.nanmean(null)) if np.any(np.isfinite(null)) else float("nan")
    if exact:
        total = len(null)
        p = count / total if math.isfinite(observed) else float("nan")
        return NullResult(observed, null_mean, p, f"exact, {total}", 1.0 / total)
    p = (1 + count) / (1 + draws) if math.isfinite(observed) else float("nan")
    return NullResult(observed, null_mean, p, f"drawn, {draws}", 1.0 / (1 + draws))


def choice_lines(proposals: list[tuple[str, str, str]]) -> list[str]:
    """The Markdown table of a test's choices: what 9.162 leaves open, the default proposed, the alternatives built."""
    lines = ["Decision 9.162 sets none of these. Each is a parameter of the scoring, and its default is a proposal for the "
             "owner, not a decision; the alternatives are built and run beside it.", "",
             "| choice | default (proposed) | alternatives |", "|---|---|---|"]
    return lines + [f"| {name} | {default} | {alternatives} |" for name, default, alternatives in proposals]


def readout_statement(readout: ReliefReadout, path: str) -> str:
    """The sentence a page on sourced inputs gives its readout, with the graph it was measured on."""
    kind = ("It is synthetic, so nothing on this page is evidence about the model." if readout.synthetic
            else "A number here is evidence about that graph and model run only (CLAUDE.md, \"A measurement carries the "
                 "graph it was taken on\").")
    return (f"The readout `{path}` was measured on {readout.measured_on} ({readout.measured_date}): {len(readout.compound_ids)} "
            f"compounds, {len(readout.symptom_ids)} symptoms, {readout.module_drive.shape[1]} modules. {kind}")


def formatted_p(value: float | None) -> str:
    return "n/a" if value is None or not math.isfinite(value) else f"{value:.2g}"


def synthetic_statement(test: str) -> str:
    """The sentence a page on synthetic inputs opens with."""
    return (f"**Synthetic inputs: every row scored on this page was made by a generator, and nothing on it is evidence.** "
            f"No guideline, trial or real compound is named here; the page checks that the scoring of {test} of decision "
            "9.162 recovers a planted truth and scores shuffled inputs at chance, and says nothing about the model.")
