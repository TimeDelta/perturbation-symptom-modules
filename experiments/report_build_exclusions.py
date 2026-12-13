#!/usr/bin/env python
"""What the data-layer build leaves out, stage by stage: how many, and the reason the code records.

The owner, 4 December 2026: "can you please add to the build a step that identifies how many of which things get
excluded for what reasons? like how many drugs get excluded because of no kp,uu,bbb?" This script is that step:
scripts/rebuild_data_layer.sh runs it last, after the steps of whichever stage it was asked to build.

What it reads. Only what the stages already write, and the committed configs that decide what is admitted:

  - the summary JSON each stage writes beside its output: onsides_summary.json, evidence_summary.json, the label
    selections' .summary.json, phenopacket_summary.json, graph_summary.json and the graph variants' summaries,
    drug_entry_summary.json, and the summaries of the report sources that record absences;
  - three tables, for counts per drug that no summary records: onsides_reports.parquet (its disqualified_reason column,
    read per drug), unmapped_records.parquet (the SIDER drugs whose targets have no graph node) and
    evidence_records.parquet (which drugs a table holds at all);
  - the committed configs: configs/centrally_acting_drugs.csv (the verdicts of the central-action rule),
    configs/admitted_atc_prefixes.csv, configs/excluded_drug_perturbations.csv, configs/rejected_sider_indications.csv
    and configs/statin_trial_negatives.csv; and docs/open_decisions.md, for the stale-table warning of decision 9.123,
    quoted as the log holds it when the report runs.

It counts nothing a stage did not record, with four exceptions, each named on the page where it occurs: a count of
drugs read off a table's rows; a "derived" count, the difference of two counts one summary records (the studies read
minus the studies with usable arms); the label selection's set-aside reasons grouped by dropping the numbers a reason
text carries per pair; and the statin pairs the committed table leaves out as class extrapolation, counted by the
selection's own rule (build_label_selection.read_statin_trial_negatives).

A missing input never fails the report: its section says "not built in this run" and names the file. Where a stage
drops something and records no reason or no count for it, the section lists that under "Gaps", and the page gathers
every gap at its end, so that a later change can make the stage write them. The six gaps the first version of the page
named on 4 December 2026 were closed on 5 December 2026, each stage now counting what it skips without changing which
rows it skips: the SIDER route's qualification failures, excluded drugs and rejected indication rows, the HPO
annotations whose gene is not a graph gene, the curated label rows whose drug has no node and the Open Targets
statements that join no item (evidence_summary.json, "left_out"), and the base graph's edges with an end that is not a
node and its signaling self-loops (graph_summary.json). A summary written before that date lacks those keys, and its
rows say the key is not in the file. The gaps are listed by hand in this generator from a reading of the code; nothing
detects one, so an empty list says only that none is listed. The MGI, SFARI and cross-species builders write their
counts as a defaultdict(int), with no key for a reason that never occurred: their keys read as 0 when absent, and the
skips they record one key per reason (`not_read:<reason>`, `model_not_read:<reason>`) give a row per key (both since
5 December 2026; before that date a zero read "not recorded" or gave no row, and the per-reason skips were not shown).
Nothing here is interpreted for a decision; the page states what the code does with each reason, read from the code.

Outputs: docs/generated/build_exclusions.md (--page) and build_exclusions.json in the processed directory (--json),
which holds the same sections as data. Without --json the JSON is written only when the processed directory exists.

Usage (from the repository root):
  PYTHONPATH=. python experiments/report_build_exclusions.py
  PYTHONPATH=. python experiments/report_build_exclusions.py --processed-dir data/processed --json none
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

import pandas as pd

from experiments.apply_central_action_rule import DEFAULT_MINIMUM_KPUU_BRAIN, OUTPUT_TABLE as CENTRAL_ACTION_TABLE, VERDICTS as CENTRAL_ACTION_VERDICTS
from experiments.build_label_selection import DEFAULT_STATIN_TRIAL_NEGATIVES, read_statin_trial_negatives
from mechanistic_pathway_learning.evidence.load_onsides_label_events import (
    ACTION_CONFLICT_REASON,
    COMBINATION_LABEL_ONLY_REASON,
    TARGET_RECORD_MISSING_REASON,
)
from mechanistic_pathway_learning.documentation import provenance_stamp
from mechanistic_pathway_learning.evidence.assemble_evidence_table import EXCLUDED_BY_CURATION_REASON, REJECTED_INDICATION_REASON
from mechanistic_pathway_learning.evidence.phenopacket_store import EXCLUSION_RULES, OBSERVED, STATUSES

GENERATOR = "experiments/report_build_exclusions.py"
DEFAULT_PROCESSED_DIRECTORY = Path("data/processed")
DEFAULT_PAGE = Path("docs/generated/build_exclusions.md")
JSON_FILE_NAME = "build_exclusions.json"
NOT_BUILT = "not built in this run"
NOT_RECORDED = "not recorded"

ADMITTED_ATC_PREFIXES_TABLE = Path("configs/admitted_atc_prefixes.csv")
EXCLUDED_DRUG_PERTURBATIONS_TABLE = Path("configs/excluded_drug_perturbations.csv")
REJECTED_SIDER_INDICATIONS_TABLE = Path("configs/rejected_sider_indications.csv")
OPEN_DECISIONS_LOG = Path("docs/open_decisions.md")

# The tables scripts/rebuild_data_layer.sh builds, the current one (v5, the fine stage) first. OnSIDES reports sit in
# onsides_<name>, the assembled table in evidence_full_<name>, the label selections in label_selection/<selection>.
EVIDENCE_TABLE_NAMES = ("v5", "v4", "v3_parkinsonism", "v3")
# How scripts/rebuild_data_layer.sh names each table in its step names ("OnSIDES reports v5 (fine constructs)"), so
# that a stage line quotes a name the build log holds.
STEP_NAME_OF_TABLE = {"v5": "v5 (fine constructs)"}
LABEL_SELECTION_NAMES = ("better_v2_full_v5", "better_v2_full_v5_placebo_negative", "better_v2_full_v4",
                         "better_v2_full_v4_placebo_negative", "better_v2_full_v3_parkinsonism", "better_v2_full_v3")
# experiments/build_phenopacket_counts.py's usage names these two output directories. Since 6 December 2026 the fine
# stage of scripts/rebuild_data_layer.sh writes phenopacket_store_v5 (decision 9.92 (a) and (b)); no rebuild step writes
# phenopacket_store_v04
PHENOPACKET_COUNT_DIRECTORIES = ("phenopacket_store_v5", "phenopacket_store_v04")
PHENOPACKET_COUNT_DIRECTORIES_THE_REBUILD_WRITES = ("phenopacket_store_v5",)

# The groups of the page, in order; every section names one.
DRUG_GROUP = "Drugs: which enter the perturbation set"
LABEL_GROUP = "Label selection: pairs set aside, masked or relabelled"
GRAPH_GROUP = "Graph build: nodes, edges and rows left out"
REPORT_SOURCE_GROUP = "Report sources beside the label tables"
GROUPS = (DRUG_GROUP, LABEL_GROUP, GRAPH_GROUP, REPORT_SOURCE_GROUP)


# ----------------------------------------------------------------------------------------------------------------------
# what a section holds


@dataclass
class ExclusionCount:
    """One row of the page: what is left out (with its unit), the reason as the code records it, how many, and the file
    (and key) the count is read from. count None: the file holds no count for it (the key is absent, or its value is
    not a count)."""
    left_out: str
    reason: str
    count: int | None
    read_from: str


@dataclass
class Section:
    identifier: str
    group: str
    heading: str
    stage: str
    inputs: list[str]
    built: bool = True
    missing_inputs: list[str] = field(default_factory=list)
    counts: list[ExclusionCount] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    quoted_passages: list[str] = field(default_factory=list)  # quoted as they stand, after the notes
    gaps: list[str] = field(default_factory=list)


def mark_not_built(section: Section, missing_paths: list[str]) -> Section:
    """The section of a stage whose input is absent: no counts, the missing files named."""
    section.built = False
    section.missing_inputs = list(missing_paths)
    section.counts = []
    return section


# ----------------------------------------------------------------------------------------------------------------------
# reading a summary


_ABSENT = object()


def read_json_if_present(path: Path) -> dict | None:
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def value_at(mapping: dict, key_path: tuple[str, ...]):
    """The value under key_path, or _ABSENT when a key on the way is missing."""
    value = mapping
    for key in key_path:
        if not isinstance(value, dict) or key not in value:
            return _ABSENT
        value = value[key]
    return value


def count_of(value) -> int | None:
    """An int as it is; a list or a mapping by its length (several stages record what they left out as the list of it);
    None for anything else."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, (list, dict)):
        return len(value)
    return None


def dotted(key_path: tuple[str, ...]) -> str:
    return ".".join(key_path)


@dataclass(frozen=True)
class RecordedKey:
    """An exclusion a summary records under key_path. A list or a mapping counts by its length. With
    each_entry_is_a_reason the value is a {reason: count} mapping and gives one row per entry. With optional, a summary
    without the key gives no row: the stage writes the key only under a flag, or a builder that shares its counts across
    sources writes only the keys that apply; without optional the row says the key is not in the file. With
    zero_when_absent, an absent key under a mapping that is in the file reads as 0: the stage counts in a
    defaultdict(int) and writes it as it is, so a reason that never occurred has no key (used only for keys the writer
    has counted since it was first committed, so that the absence cannot mean a summary older than the key)."""
    key_path: tuple[str, ...]
    left_out: str
    reason: str
    each_entry_is_a_reason: bool = False
    optional: bool = False
    zero_when_absent: bool = False


@dataclass(frozen=True)
class RecordedPrefix:
    """Exclusions a summary records as one key per reason, `<prefix><reason>`, in the mapping at parent_path (the
    mouse and cross-species builders' `not_read:<reason>`): one row per such key, none when the stage skipped nothing
    for these reasons."""
    parent_path: tuple[str, ...]
    prefix: str
    left_out: str
    reason: str


@dataclass(frozen=True)
class RecordedDifference:
    """A derived count: the value at total_path minus the value at kept_path, both recorded in one summary. With
    optional, a summary without either key gives no row. With kept_zero_when_absent, a summary without the key at
    kept_path reads it as 0: used only for a count of something no build did before the key was first written, so
    that a summary older than the key has nothing to subtract (the Human-GEM pore edges turned round,
    `human_gem_pore_edges_turned`, written since 6 December 2026, when the turning was coded)."""
    total_path: tuple[str, ...]
    kept_path: tuple[str, ...]
    left_out: str
    reason: str
    optional: bool = False
    kept_zero_when_absent: bool = False


def counts_recorded_in(summary: dict, summary_label: str, recorded: tuple[RecordedKey | RecordedDifference | RecordedPrefix, ...]) -> list[ExclusionCount]:
    rows: list[ExclusionCount] = []
    for entry in recorded:
        if isinstance(entry, RecordedPrefix):
            parent = value_at(summary, entry.parent_path)
            if not isinstance(parent, dict):
                rows.append(ExclusionCount(entry.left_out, entry.reason + "by reason", None,
                                           f"`{summary_label}`: {dotted(entry.parent_path)} is not in the file"))
                continue
            for key, value in sorted(parent.items()):
                if key.startswith(entry.prefix):
                    rows.append(ExclusionCount(entry.left_out, f"{entry.reason}`{key[len(entry.prefix):]}`", count_of(value),
                                               f"`{summary_label}`: {dotted(entry.parent_path)}[\"{key}\"]"))
            continue
        if isinstance(entry, RecordedDifference):
            total, kept = value_at(summary, entry.total_path), value_at(summary, entry.kept_path)
            kept_read_as_zero = kept is _ABSENT and entry.kept_zero_when_absent
            if kept_read_as_zero:
                kept = 0
            if (total is _ABSENT or kept is _ABSENT) and entry.optional:
                continue
            count = total - kept if isinstance(total, int) and isinstance(kept, int) else None
            how = f"derived; {dotted(entry.kept_path)} is not in the file and reads as 0" if kept_read_as_zero else "derived"
            rows.append(ExclusionCount(entry.left_out, entry.reason, count,
                                       f"`{summary_label}`: {dotted(entry.total_path)} minus {dotted(entry.kept_path)} ({how})"))
            continue
        value = value_at(summary, entry.key_path)
        if value is _ABSENT and entry.zero_when_absent and isinstance(value_at(summary, entry.key_path[:-1]), dict):
            value = 0
        if value is _ABSENT:
            if not entry.optional:  # a per-reason entry with no reason prefix is named for what it would have held
                reason = entry.reason or ("by reason" if entry.each_entry_is_a_reason else "")
                rows.append(ExclusionCount(entry.left_out, reason, None, f"`{summary_label}`: {dotted(entry.key_path)} is not in the file"))
            continue
        if entry.each_entry_is_a_reason and isinstance(value, dict):
            for reason_key, reason_value in sorted(value.items()):
                rows.append(ExclusionCount(entry.left_out, f"{entry.reason}`{reason_key}`", count_of(reason_value),
                                           f"`{summary_label}`: {dotted(entry.key_path + (reason_key,))}"))
            continue
        rows.append(ExclusionCount(entry.left_out, entry.reason, count_of(value), f"`{summary_label}`: {dotted(entry.key_path)}"))
    return rows


@dataclass(frozen=True)
class SummarySource:
    """A stage whose exclusions are all recorded in one summary JSON, at summary_relative_path under the processed
    directory."""
    identifier: str
    group: str
    heading: str
    stage: str
    summary_relative_path: str
    recorded: tuple[RecordedKey | RecordedDifference | RecordedPrefix, ...]
    notes: tuple[str, ...] = ()
    gaps: tuple[str, ...] = ()


def summary_section(processed_directory: Path, source: SummarySource) -> Section:
    summary_path = processed_directory / source.summary_relative_path
    section = Section(source.identifier, source.group, source.heading, source.stage, [str(summary_path)],
                      notes=list(source.notes), gaps=list(source.gaps))
    summary = read_json_if_present(summary_path)
    if summary is None:
        return mark_not_built(section, [str(summary_path)])
    section.counts = counts_recorded_in(summary, str(summary_path), source.recorded)
    return section


# ----------------------------------------------------------------------------------------------------------------------
# drugs: the committed admission lists


def first_clause(text: str) -> str:
    """A curated reason up to its first semicolon, which is where each reason of the exclusion configs states the reason
    itself before its quotations and sources."""
    return str(text).split(";")[0].strip()


def drug_admission_configs_section(repository_root: Path) -> Section:
    """The committed lists the label routes read: the curated drug exclusions, the rejected SIDER indication rows, and
    the ATC prefixes a drug must fall under."""
    section = Section("drug_admission_configs", DRUG_GROUP, "The committed admission lists",
                      "read by build_onsides_reports.py and assemble_evidence_table.py when the fine stage passes them (v5)",
                      [str(EXCLUDED_DRUG_PERTURBATIONS_TABLE), str(REJECTED_SIDER_INDICATIONS_TABLE), str(ADMITTED_ATC_PREFIXES_TABLE)])
    missing = [str(path) for path in (EXCLUDED_DRUG_PERTURBATIONS_TABLE, REJECTED_SIDER_INDICATIONS_TABLE, ADMITTED_ATC_PREFIXES_TABLE)
               if not (repository_root / path).is_file()]
    if missing:
        return mark_not_built(section, missing)
    excluded = pd.read_csv(repository_root / EXCLUDED_DRUG_PERTURBATIONS_TABLE, dtype=str).fillna("")
    for row in excluded.itertuples(index=False):
        section.counts.append(ExclusionCount(f"drug: {row.drug} ({row.perturbation_id})", first_clause(row.reason), 1,
                                             f"`{EXCLUDED_DRUG_PERTURBATIONS_TABLE}`, one row"))
    rejected = pd.read_csv(repository_root / REJECTED_SIDER_INDICATIONS_TABLE, dtype=str).fillna("")
    for row in rejected.itertuples(index=False):
        section.counts.append(ExclusionCount(f"SIDER indication row: {row.drug}, {row.meddra_preferred_term} as relief of {row.target_symptom}",
                                             first_clause(row.reason), 1, f"`{REJECTED_SIDER_INDICATIONS_TABLE}`, one row"))
    prefixes = pd.read_csv(repository_root / ADMITTED_ATC_PREFIXES_TABLE, dtype=str).fillna("")
    groups = prefixes[prefixes.kind == "group"]
    substances = prefixes[prefixes.kind.str.startswith("substance")]
    section.notes += [
        f"`{EXCLUDED_DRUG_PERTURBATIONS_TABLE}` ({len(excluded)} drugs): the OnSIDES route fails each such drug with "
        f"`{EXCLUDED_BY_CURATION_REASON}` before any other test, and the SIDER route skips its events (`--excluded-drug-perturbations`), "
        "counting them under the same reason.",
        f"`{REJECTED_SIDER_INDICATIONS_TABLE}` ({len(rejected)} rows): the SIDER route drops these indication rows "
        f"(relation relieves), counted as `{REJECTED_INDICATION_REASON}`, and keeps the same term as an adverse event (`--rejected-indications`).",
        f"`{ADMITTED_ATC_PREFIXES_TABLE}` ({len(prefixes)} prefixes): a SIDER or OnSIDES drug qualifies only with an ATC code "
        f"under one of them; {len(groups)} anatomical group ({', '.join(groups.atc_prefix)}) and {len(substances)} substances named one by "
        f"one ({', '.join(f'{name} {code}' for name, code in zip(substances.name, substances.atc_prefix))}). A table built "
        "without the file (v3 and v4) admits group N alone (`NERVOUS_SYSTEM_ATC_PREFIXES`). The list admits; a drug outside "
        "it is not counted here but under the label routes below (`atc_not_admitted`, `atc_not_nervous_system`). The rows of "
        "`configs/curated_label_events.csv` (v5) are added without the ATC test, for drugs whose curated targets have graph nodes.",
    ]
    return section


# ----------------------------------------------------------------------------------------------------------------------
# drugs: the central-action rule


# The passages of the stale-table row that say what the committed table gets wrong, each from its bold opening to the
# next bold opening or the end of the cell, in the order the row holds them.
STALE_TABLE_PASSAGES = tuple(re.compile(re.escape(opening) + r".*?(?=\s\*\*|\s*\|)") for opening in (
    "**The committed table `configs/centrally_acting_drugs.csv` is now stale and is not hand-edited**",
    "**Six drugs lose their only value**",
    "**Two drugs have two values each, so the survivor is determined**",
    "**diclofenac 0.35135 becomes 0.0927**",
    "**The eighteen remaining drugs take a median over three to nine values and cannot be recomputed here**",
    "**`umemori2022` is excluded**",
))


def stale_table_passages(open_decisions_path: Path) -> tuple[str | None, list[str]]:
    """(the id of the row that holds the stale-table warning, its passages on the table as the log holds them now, bold
    markers removed); (None, []) when the log or the warning is absent."""
    if not open_decisions_path.is_file():
        return None, []
    for line in open_decisions_path.read_text(encoding="utf-8").splitlines():
        if "is now stale and is not hand-edited" not in line or "centrally_acting_drugs.csv" not in line:
            continue
        row_id = line.split("|")[1].strip().strip("~") if line.startswith("|") else None
        passages = [match.group(0).replace("**", "").strip() for pattern in STALE_TABLE_PASSAGES for match in [pattern.search(line)] if match]
        return row_id, passages
    return None, []


def central_action_rule_section(repository_root: Path) -> Section:
    table_path = repository_root / CENTRAL_ACTION_TABLE
    section = Section("central_action_rule", DRUG_GROUP, "The central-action rule (measured Kp,uu,brain)",
                      "experiments/apply_central_action_rule.py; not a step of scripts/rebuild_data_layer.sh, so its committed table is read",
                      [str(CENTRAL_ACTION_TABLE), str(OPEN_DECISIONS_LOG)])
    if not table_path.is_file():
        return mark_not_built(section, [str(CENTRAL_ACTION_TABLE)])
    table = pd.read_csv(table_path, dtype={"verdict": str})
    already_admitted = table.already_admitted.astype(str).str.lower() == "true"
    row_id, passages = stale_table_passages(repository_root / OPEN_DECISIONS_LOG)
    stale_mark = f" (stale: decision {row_id})" if row_id else ""
    read_from = f"`{CENTRAL_ACTION_TABLE}`, verdict{stale_mark}"
    for verdict in CENTRAL_ACTION_VERDICTS:
        section.counts.append(ExclusionCount("candidate drugs, all", verdict, int((table.verdict == verdict).sum()), read_from))
    for verdict in CENTRAL_ACTION_VERDICTS:
        section.counts.append(ExclusionCount("candidate drugs not already admitted", verdict,
                                             int(((table.verdict == verdict) & ~already_admitted).sum()), f"{read_from} and already_admitted"))
    section.counts.append(ExclusionCount("drugs already admitted that the rule would turn away", "any verdict but admitted",
                                         int((already_admitted & (table.verdict != CENTRAL_ACTION_VERDICTS[0])).sum()), f"{read_from} and already_admitted"))
    prefixes_path = repository_root / ADMITTED_ATC_PREFIXES_TABLE
    if prefixes_path.is_file():
        prefixes = pd.read_csv(prefixes_path, dtype=str).fillna("")
        listed_names = set(prefixes[prefixes.kind.str.startswith("substance")].name.str.lower())
        listed = table[~already_admitted & table.drug.astype(str).str.lower().isin(listed_names)]
        for verdict in CENTRAL_ACTION_VERDICTS:
            count = int((listed.verdict == verdict).sum())
            if count:
                section.counts.append(ExclusionCount(f"of the candidates not already admitted, substances named in `{ADMITTED_ATC_PREFIXES_TABLE}`",
                                                     verdict, count, f"{read_from}, drug matched by name to the name column of `{ADMITTED_ATC_PREFIXES_TABLE}`"))
    section.notes += [
        f"{len(table)} candidate drugs, {int(already_admitted.sum())} marked already admitted. The table records the run that wrote it, "
        "not this build: its candidates are the drugs of the table it was run over and `already_admitted` marks the drugs of "
        "the table then in use; `docs/generated/central_action_rule.md` names both.",
        "What each verdict says (the docstring of `experiments/apply_central_action_rule.py`): the first test is whether a "
        "mechanism target of the drug is a node the graph's expression annotation calls brain-expressed (GTEx, and on a graph built "
        "since 12 December 2026 HPA's regional bulk too: amendment item 37b's region rule); a drug failing it is "
        f"\"{CENTRAL_ACTION_VERDICTS[3]}\" whether or not it has a measured value. A drug passing it is \"{CENTRAL_ACTION_VERDICTS[0]}\" with a measured "
        f"Kp,uu,brain of at least {DEFAULT_MINIMUM_KPUU_BRAIN}, \"{CENTRAL_ACTION_VERDICTS[1]}\" with a measured value under it, and "
        f"\"{CENTRAL_ACTION_VERDICTS[2]}\" with no measured value at all, which the script calls \"a gap in the exposure tables and not a "
        "finding about the drug\".",
        "What the build does with a verdict: nothing. No step of the build reads the table or its verdicts, the script is not "
        "a step of `scripts/rebuild_data_layer.sh`, and its page says \"Nothing is applied by this script\". The rule is an "
        "admission rule for drugs the nervous-system filter left out and \"is not proposed as a filter on the drugs already in\". "
        "A drug enters the perturbation set only through the label routes below: an ATC code under a prefix of "
        f"`{ADMITTED_ATC_PREFIXES_TABLE}` (group N, or a substance named there one by one under rule 14 by decision 9.117's "
        "wiring) and a mechanism target in the graph, or (v5) hand-curated rows of `configs/curated_label_events.csv`. So a "
        f"drug whose verdict is \"{CENTRAL_ACTION_VERDICTS[2]}\" and that is not already admitted is not admitted by the rule, "
        "and is in the perturbation set only if its ATC code falls under a listed prefix or curated rows name it; one already "
        "admitted with that verdict stays in. No drug is removed from the set for want of a measured Kp,uu,brain.",
    ]
    if passages:
        section.notes.append(f"The table is stale. Every count in this section is read from the table as committed, before the corrections "
                             f"decision {row_id} of `{OPEN_DECISIONS_LOG}` records; the row says, as the log holds it when this report runs:")
        section.quoted_passages = passages
    else:
        section.notes.append(f"No stale-table warning on `{CENTRAL_ACTION_TABLE}` was found in `{OPEN_DECISIONS_LOG}`; check whether the "
                             "table has been regenerated since decision 9.123 recorded it stale.")
    return section


# ----------------------------------------------------------------------------------------------------------------------
# drugs: the OnSIDES label route


ONSIDES_REASONS_NOTE = (
    "The reasons, in the order the code tests them (`load_onsides_label_events.qualify_ingredient` per ingredient, then "
    "`onsides_reports` per statement), the first that applies being recorded: `excluded_by_curation` "
    f"(`{EXCLUDED_DRUG_PERTURBATIONS_TABLE}`), `no_chembl_parent`, `{ACTION_CONFLICT_REASON}` (every target withheld for an "
    "unresolved ChEMBL action conflict), `no_single_mechanism_target` (under `--max-drug-targets 0`, as v4 and v5 are built, "
    "this means no mechanism target at all), `no_atc_code`, `atc_not_nervous_system` (group N, the default) or "
    f"`atc_not_admitted` (the prefixes of `--admitted-atc-prefixes`, v5); then per statement `{COMBINATION_LABEL_ONLY_REASON}`, "
    f"`{TARGET_RECORD_MISSING_REASON}` and `no_graph_node`."
)


def reasons_of_drugs_without_a_qualifying_statement(reports: pd.DataFrame) -> pd.Series:
    """perturbation_id -> its statements' disqualified reasons joined with " + ", for each drug none of whose statements
    qualifies. A drug carries several reasons when they differ between its statements (combination_label_only is a
    reason of a statement, the others of an ingredient) or between the ingredients filed under it."""
    qualifies = reports.qualifies.astype(bool)
    qualifying_drugs = set(reports.perturbation_id[qualifies])
    left_out = reports[~reports.perturbation_id.isin(qualifying_drugs)]
    return left_out.groupby("perturbation_id").disqualified_reason.agg(lambda reasons: " + ".join(sorted(set(reasons.astype(str)))))


def drug_perturbations_of(evidence_records_path: Path) -> set[str]:
    records = pd.read_parquet(evidence_records_path, columns=["perturbation_id", "perturbation_type"])
    return set(records.perturbation_id[records.perturbation_type == "drug"])


def onsides_route_section(processed_directory: Path, table_name: str) -> Section:
    onsides_directory = processed_directory / f"onsides_{table_name}"
    summary_path = onsides_directory / "onsides_summary.json"
    reports_path = onsides_directory / "onsides_reports.parquet"
    records_path = processed_directory / f"evidence_full_{table_name}" / "evidence_records.parquet"
    section = Section(f"onsides_route_{table_name}", DRUG_GROUP, f"The OnSIDES label route, table {table_name}",
                      f"experiments/build_onsides_reports.py (step \"OnSIDES reports {STEP_NAME_OF_TABLE.get(table_name, table_name)}\")",
                      [str(summary_path), str(reports_path), str(records_path)])
    section.notes.append(ONSIDES_REASONS_NOTE)
    summary = read_json_if_present(summary_path)
    if summary is None:
        return mark_not_built(section, [str(summary_path)])
    section.counts = counts_recorded_in(summary, str(summary_path), (
        RecordedKey(("counts", "disqualified"), "OnSIDES label statements", "", each_entry_is_a_reason=True),
        RecordedKey(("counts", "ingredients_without_bridge"), "OnSIDES label statements", "the ingredient has no entry in the identifier bridge"),
        RecordedKey(("chembl_action_conflicts", "drug_target_pairs_withheld"), "drug-target pairs",
                    "the ChEMBL rows give more than one action and no curated resolution exists (withheld)", optional=True),
    ))
    qualifying = value_at(summary, ("counts", "qualifying_perturbations"))
    if qualifying is not _ABSENT:
        section.notes.append(f"Drugs with at least one qualifying statement: {qualifying} (`{summary_path}`: counts.qualifying_perturbations). "
                             "The statement counts above are rows, not drugs; the drug counts below are read off the report table's rows.")
    if not reports_path.is_file():
        section.missing_inputs.append(str(reports_path))
        section.notes.append(f"No drug-level counts: `{reports_path}` is absent ({NOT_BUILT}).")
        return section
    reports = pd.read_parquet(reports_path, columns=["perturbation_id", "qualifies", "disqualified_reason"])
    reasons_of_each_drug = reasons_of_drugs_without_a_qualifying_statement(reports)
    for reasons, count in sorted(reasons_of_each_drug.value_counts().items()):
        section.counts.append(ExclusionCount("drugs with no qualifying OnSIDES statement", f"`{reasons}`", int(count),
                                             f"`{reports_path}`: disqualified_reason of each drug's rows (read off the rows)"))
    if not records_path.is_file():
        section.missing_inputs.append(str(records_path))
        section.notes.append(f"Which of those drugs the evidence table holds anyway is not counted: `{records_path}` is absent ({NOT_BUILT}).")
        return section
    drugs_in_table = drug_perturbations_of(records_path)
    absent_from_table = reasons_of_each_drug[~reasons_of_each_drug.index.isin(drugs_in_table)]
    for reasons, count in sorted(absent_from_table.value_counts().items()):
        section.counts.append(ExclusionCount("of them, drugs the evidence table does not hold at all", f"`{reasons}`", int(count),
                                             f"`{reports_path}` rows and the drug perturbations of `{records_path}`"))
    section.notes.append(f"A drug the OnSIDES route leaves out still enters the table when its SIDER labels qualify, or when "
                         f"`configs/curated_label_events.csv` names it (v5); the last rows count the drugs `{records_path}` does not hold, "
                         "with the reasons the OnSIDES route records. The SIDER route counts its own reasons, per event and per drug, "
                         f"in the section on the SIDER label route for table {table_name}; a drug both routes leave out is counted in each. "
                         f"Drug perturbations in the table: {len(drugs_in_table)}.")
    return section


# ----------------------------------------------------------------------------------------------------------------------
# drugs and genes: the assembler (the SIDER label route and the HPO gene route)


# The counts the assembler writes to evidence_summary.json's "left_out" block (assemble_evidence_table.left_out_counts,
# since 5 December 2026). The SIDER and HPO blocks are written on every build; the curated-label and Open Targets blocks
# only under their flags, so they are optional here.
ASSEMBLER_LEFT_OUT_RECORDED = (
    RecordedKey(("left_out", "sider_route", "events_left_out_by_reason"), "SIDER drug-symptom events", "", each_entry_is_a_reason=True),
    RecordedKey(("left_out", "sider_route", "drugs_left_out_by_reason"), "drugs (SIDER route), every event left out", "",
                each_entry_is_a_reason=True),
    RecordedKey(("left_out", "hpo_gene_route", "annotations_gene_not_in_graph"),
                "HPO gene-phenotype annotations on a target symptom (gene, disease, term)", "the gene is not a graph gene"),
    RecordedKey(("left_out", "hpo_gene_route", "genes_not_in_graph"), "genes with annotations on a target symptom", "not a graph gene"),
    RecordedKey(("left_out", "curated_label_rows", "rows_without_graph_nodes"), "curated label rows (`--curated-label-events`)",
                "the drug's curated targets have no graph node", optional=True),
    RecordedKey(("left_out", "curated_label_rows", "drugs_without_graph_nodes"), "drugs of the curated label rows",
                "the drug's curated targets have no graph node", optional=True),
    RecordedKey(("left_out", "open_targets", "statement_constructs_skipped_by_reason"),
                "Open Targets statements, per construct (`--open-targets-scoped-rows`), not appended", "", each_entry_is_a_reason=True, optional=True),
)

SIDER_REASONS_NOTE = (
    "The SIDER route's reasons, in the order the code tests them (`assemble_evidence_table.assemble`, then "
    "`sider_disqualification_reason`), the first that applies being counted: "
    f"`{EXCLUDED_BY_CURATION_REASON}` (`--excluded-drug-perturbations`), `{REJECTED_INDICATION_REASON}` (an indication row of "
    "`--rejected-indications`; the drug's other events stay in, so it gives no drug count), and the OnSIDES route's names for "
    f"the same tests: `{ACTION_CONFLICT_REASON}`, `no_single_mechanism_target`, `no_atc_code`, `atc_not_nervous_system` or "
    "`atc_not_admitted`. A drug-level reason skips every event of the drug. A drug that passes and whose targets have no "
    "graph node is counted in the unmapped rows instead."
)


def assembler_section(processed_directory: Path, table_name: str) -> Section:
    evidence_directory = processed_directory / f"evidence_full_{table_name}"
    summary_path = evidence_directory / "evidence_summary.json"
    unmapped_path = evidence_directory / "unmapped_records.parquet"
    records_path = evidence_directory / "evidence_records.parquet"
    section = Section(f"assembler_{table_name}", DRUG_GROUP, f"The SIDER label route and the HPO gene route, table {table_name}",
                      f"mechanistic_pathway_learning/evidence/assemble_evidence_table.py (step \"evidence table {STEP_NAME_OF_TABLE.get(table_name, table_name)}\")",
                      [str(summary_path), str(unmapped_path), str(records_path)])
    section.notes.append(SIDER_REASONS_NOTE)
    summary = read_json_if_present(summary_path)
    if summary is None:
        return mark_not_built(section, [str(summary_path)])
    section.counts = counts_recorded_in(summary, str(summary_path), (
        RecordedKey(("unmapped",), "SIDER drug-symptom records", "the drug's mechanism targets have no graph node (written to unmapped_records.parquet)"),
        RecordedKey(("excluded_drug_perturbations", "perturbations"), "drugs",
                    f"listed in `{EXCLUDED_DRUG_PERTURBATIONS_TABLE}`: their SIDER events skipped", optional=True),
        RecordedKey(("reports", "reports_dropped_unknown_provenance"), "HPO gene-phenotype rows", "the disease identifier is neither OMIM: nor ORPHA:"),
        RecordedKey(("chembl_action_conflicts", "drug_target_pairs_withheld"), "drug-target pairs",
                    "the ChEMBL rows give more than one action and no curated resolution exists (withheld)", optional=True),
        *ASSEMBLER_LEFT_OUT_RECORDED,
    ))
    open_targets = value_at(summary, ("left_out", "open_targets"))
    if isinstance(open_targets, dict):
        section.notes.append(f"Open Targets statements read {open_targets.get('curated_statements')}, reports appended "
                             f"{open_targets.get('reports_appended')} (`{summary_path}`: left_out.open_targets). A statement joins only an item "
                             "that already carries a positive report, and reaches the reliability fit, not a grade or a label.")
    if unmapped_path.is_file():
        unmapped = pd.read_parquet(unmapped_path)
        drugs_without_a_node = unmapped.perturbation_id[unmapped.perturbation_type == "drug"].nunique() if len(unmapped) else 0
        section.counts.append(ExclusionCount("drugs (SIDER route)", "the drug's mechanism targets have no graph node", int(drugs_without_a_node),
                                             f"`{unmapped_path}`: distinct drug perturbations (read off the rows)"))
    else:
        section.missing_inputs.append(str(unmapped_path))
        section.notes.append(f"No drug count of the unmapped records: `{unmapped_path}` is absent ({NOT_BUILT}).")
    if records_path.is_file():
        records = pd.read_parquet(records_path, columns=["perturbation_id", "perturbation_type"])
        by_type = records.drop_duplicates("perturbation_id").perturbation_type.value_counts().sort_index()
        section.notes.append("Perturbations the table holds, by type: " + ", ".join(f"{kind} {int(count)}" for kind, count in by_type.items())
                             + f" (`{records_path}`).")
    if table_name.startswith("v5"):
        section.notes.append("`evidence_full_v5_reliability` is the same assembly under `--weighting reliability`; it drops the same rows.")
    return section


# ----------------------------------------------------------------------------------------------------------------------
# label selection


GROUPED_REASON_NUMBERS = (
    (re.compile(r" \(\d+ label entries with both arms\)$"), ""),
    (re.compile(r"frequency \d+ of \d+ = x below"), "frequency k of n = x below"),
)


def grouped_set_aside_reasons(set_aside_reasons: dict[str, int]) -> dict[str, int]:
    """The selection's set-aside reasons with the numbers its reason text carries per pair removed (the label entries
    of a never-above-placebo pair, the k of n of a Phenopacket frequency), so that one reason is one row."""
    grouped: dict[str, int] = {}
    for reason, count in set_aside_reasons.items():
        for pattern, replacement in GROUPED_REASON_NUMBERS:
            reason = pattern.sub(replacement, reason)
        grouped[reason] = grouped.get(reason, 0) + int(count)
    return dict(sorted(grouped.items()))


LABEL_SELECTION_RECORDED = (
    RecordedKey(("mask_never_above_placebo", "kept_pairs_set_aside"), "drug pairs the frequency rule keeps, set aside (masked)",
                "never more frequent on the drug than on placebo in any SIDER entry giving both arms (included in the rows above)", optional=True),
    RecordedKey(("never_above_placebo_as_negative", "kept_pairs_set_aside"), "drug pairs the frequency rule keeps, relabelled as negatives",
                "never more frequent on the drug than on placebo in any SIDER entry giving both arms (included in the rows above)", optional=True),
    RecordedKey(("masked_negative_pairs_by_type",), "pairs masked, neither positive nor negative",
                "evidence of the masked grades only (`--mask-grades`); perturbation type ", each_entry_is_a_reason=True, optional=True),
    RecordedKey(("evidenced_negative_sources", "phenopacket", "exclusions_as_negative", "of_them_with_a_carved_out_observation"),
                "pairs with assessed individuals and none observed, not made evidenced negatives",
                "an individual observed in a carved-out descendant of the construct", optional=True),
    RecordedKey(("evidenced_negative_sources", "phenopacket", "exclusions_as_negative", "of_them_contradicting_a_positive_record"),
                "pairs with assessed individuals and none observed, not made evidenced negatives",
                "a positive record of any grade in the evidence table", optional=True),
    RecordedKey(("evidenced_negative_sources", "statin_trials", "pairs_left_out_as_extrapolation"), "statin-symptom pairs",
                "no trial of the meta-analysis used that statin and `--admit-class-extrapolation` is off", optional=True),
    RecordedDifference(("evidenced_negative_sources", "statin_trials", "pairs_in_table"),
                       ("evidenced_negative_sources", "statin_trials", "pairs_whose_drug_is_in_this_table"),
                       "statin-symptom pairs entered", "the statin is not a perturbation of this evidence table", optional=True),
)


def label_selection_section(processed_directory: Path, selection_name: str) -> Section:
    summary_path = processed_directory / "label_selection" / f"{selection_name}.summary.json"
    section = Section(f"label_selection_{selection_name}", LABEL_GROUP, f"Label selection {selection_name}",
                      f"experiments/build_label_selection.py (output label_selection/{selection_name}.parquet)", [str(summary_path)])
    summary = read_json_if_present(summary_path)
    if summary is None:
        return mark_not_built(section, [str(summary_path)])
    reasons = value_at(summary, ("set_aside_reasons",))
    if isinstance(reasons, dict):
        for reason, count in grouped_set_aside_reasons(reasons).items():
            section.counts.append(ExclusionCount("positive pairs not kept", reason, count,
                                                 f"`{summary_path}`: set_aside_reasons (numbers per pair removed to group them)"))
    else:
        section.counts.append(ExclusionCount("positive pairs not kept", "set_aside_reasons", None, f"`{summary_path}`: set_aside_reasons is not in the file"))
    section.counts += counts_recorded_in(summary, str(summary_path), LABEL_SELECTION_RECORDED)
    positive, kept = value_at(summary, ("positive_pairs",)), value_at(summary, ("kept_pairs",))
    if positive is not _ABSENT and kept is not _ABSENT:
        section.notes.append(f"Positive pairs {positive}, kept {kept} (`{summary_path}`). A pair set aside is masked, neither a positive nor "
                             "a negative; a reason ending \", counted as a negative\" is a pair relabelled as a negative instead.")
    if value_at(summary, ("evidenced_negative_sources",)) is _ABSENT:
        section.notes.append("The selection was written without `--phenopacket-counts` and `--statin-trial-negatives-as-negative`, so it "
                             "records no Phenopacket or statin counts (since 6 December 2026 the rebuild passes both to the two v5 "
                             "selections alone, decision 9.92 (a) and (c)).")
    return section


def statin_trial_table_section(repository_root: Path) -> Section:
    table_path = repository_root / DEFAULT_STATIN_TRIAL_NEGATIVES
    section = Section("statin_trial_negatives", LABEL_GROUP, "Statin trial negatives (the committed table)",
                      "read by experiments/build_label_selection.py under --statin-trial-negatives-as-negative, which the rebuild passes "
                      "to the two v5 selections alone, with --admit-class-extrapolation (decision 9.92 (c), since 6 December 2026)",
                      [str(DEFAULT_STATIN_TRIAL_NEGATIVES)])
    if not table_path.is_file():
        return mark_not_built(section, [str(DEFAULT_STATIN_TRIAL_NEGATIVES)])
    entered, left_out = read_statin_trial_negatives(table_path, admit_class_extrapolation=False)
    section.counts.append(ExclusionCount("statin-symptom pairs", "no trial of the meta-analysis used that statin (`in_the_trials` false); entered only "
                                         "with `--admit-class-extrapolation`", int(len(left_out)),
                                         f"`{DEFAULT_STATIN_TRIAL_NEGATIVES}`, by `build_label_selection.read_statin_trial_negatives`"))
    section.notes.append(f"{len(entered) + len(left_out)} pairs in the table, {len(entered)} entered by default; the statins left out: "
                         f"{', '.join(sorted(set(left_out.drug)))}. Which entered pairs name a drug the evidence table holds is counted only in a "
                         "selection written with the flag (`pairs_whose_drug_is_in_this_table`).")
    return section


# ----------------------------------------------------------------------------------------------------------------------
# Phenopacket Store counts


def phenopacket_section(processed_directory: Path, directory_name: str) -> Section:
    summary_path = processed_directory / directory_name / "phenopacket_summary.json"
    section = Section(f"phenopacket_{directory_name}", LABEL_GROUP, f"Phenopacket Store counts, {directory_name}",
                      ("experiments/build_phenopacket_counts.py, the fine stage of scripts/rebuild_data_layer.sh (decision 9.92)"
                       if directory_name in PHENOPACKET_COUNT_DIRECTORIES_THE_REBUILD_WRITES
                       else "experiments/build_phenopacket_counts.py; no step of scripts/rebuild_data_layer.sh runs it"), [str(summary_path)])
    summary = read_json_if_present(summary_path)
    if summary is None:
        return mark_not_built(section, [str(summary_path)])
    section.counts = counts_recorded_in(summary, str(summary_path), (
        RecordedKey(("left_out_no_gene",), "individuals (phenopackets)", "no causal gene in the interpretation"),
        RecordedKey(("left_out_several_genes",), "individuals (phenopackets)", "variants in more than one gene: not a single-gene perturbation"),
        RecordedKey(("left_out_structural_variant_without_gene",), "individuals (phenopackets)", "a structural variant with no single gene"),
        RecordedKey(("left_out_gene_not_in_graph",), "individuals (phenopackets)", "the gene is not a graph gene"),
    ))
    exclusion_rule = value_at(summary, ("exclusion_rule",))
    counted_absent_statuses = EXCLUSION_RULES.get(exclusion_rule, ()) if isinstance(exclusion_rule, str) else ()
    statuses_entering_nothing = [status for status in STATUSES if status != OBSERVED and status not in counted_absent_statuses]
    by_status = value_at(summary, ("statements_by_status",))
    for status in statuses_entering_nothing:
        count = count_of(by_status.get(status)) if isinstance(by_status, dict) else None
        section.counts.append(ExclusionCount("(individual, construct) statements entering neither k nor n", f"`{status}`", count,
                                             f"`{summary_path}`: statements_by_status.{status}, under exclusion_rule {exclusion_rule}"))
    section.counts += counts_recorded_in(summary, str(summary_path), (
        RecordedKey(("pairs_with_assessed_absent_only_and_a_carved_out_observation",), "pairs with assessed individuals and none observed",
                    "an individual observed in a carved-out descendant: never an evidenced negative (`clean_negative_pairs`)"),
    ))
    section.notes.append("What each status means is in the docstring of `mechanistic_pathway_learning/evidence/phenopacket_store.py`; an "
                         "exclusion counts only at or above the construct's minimum age in `configs/symptom_minimum_assessment_age.csv`, and "
                         "observations count at any age.")
    return section


# ----------------------------------------------------------------------------------------------------------------------
# the stages whose exclusions are all in one summary


def drug_entry_source(graph_name: str, table_name: str) -> SummarySource:
    return SummarySource(
        f"drug_entry_{graph_name}", DRUG_GROUP, f"Drug entry nodes, {graph_name} (the {table_name} table's drugs)",
        "experiments/build_drug_entry_node_variant.py (graph/drug_entry_nodes.py)", f"{graph_name}/drug_entry_summary.json",
        (
            RecordedKey(("drugs_without_a_seed_in_this_graph",), "drugs of the evidence table", "no seed node of the drug is in this graph: no drug node"),
            RecordedKey(("drugs_with_a_seed_absent_from_this_graph",), "drugs of the evidence table",
                        "a seed node of the drug is absent from this graph: that seed dropped, the drug kept if another seed is present "
                        "(includes the drugs of the row above, none of whose seeds is present)"),
            RecordedKey(("carrier_genes_without_a_node",), "plasma carrier genes", "no node in this graph: no sequestration edge"),
            RecordedKey(("known_carriers_of_drugs_absent_from_this_graph",), "drugs of the carrier table", "not a drug of this evidence table"),
            RecordedKey(("enzyme_genes_without_a_node",), "clearing-enzyme genes", "no node in this graph: no clearance edge", optional=True),
            RecordedKey(("known_enzymes_of_drugs_absent_from_this_graph",), "drugs of the clearing-enzyme table", "not a drug of this evidence table", optional=True),
            RecordedKey(("allele_targets_absent_from_this_graph",), "neomorphic allele edges", "the target is absent from this graph", optional=True),
        ))


FAERS_REACTIONS_NOTE = (
    "`reactions_on_a_symptom` counts the reactions on a crosswalked symptom among those openFDA lists for the drug and "
    "those of the background, which holds the crosswalk's preferred terms (`faers_disproportionality.disproportionalities`), "
    "so the two rows on a symptom include crosswalk terms the drug's list leaves out, entered at 0 or at the unlisted bound. "
    "No key records how many of the drug's listed reactions are on no crosswalked symptom: `reactions_with_drug` minus "
    "`reactions_on_a_symptom` counts two different sets, and this section printed it as that count until 5 December 2026 "
    "(negative for a drug that lists fewer reactions than the background holds).")

# Which of the counts each cross-species builder writes (mechanistic_pathway_learning/evidence/cross_species_reports.py);
# every one of them has been counted since the file was first committed (24 October 2026), so an absent key is a 0.
CROSS_SPECIES_RECORDED = {
    "no_one_to_one_human_gene_in_the_graph": RecordedKey(("counts", "no_one_to_one_human_gene_in_the_graph"), "rows",
                                                         "no one-to-one human orthologue in the graph", zero_when_absent=True),
    "human_gene_not_in_graph": RecordedKey(("counts", "human_gene_not_in_graph"), "genes", "the human gene is not a graph gene", zero_when_absent=True),
    "absences_blocked_by_a_call_of_the_fish": RecordedKey(("counts", "absences_blocked_by_a_call_of_the_fish"), "absences",
                                                          "a call of the same fish on the symptom", zero_when_absent=True),
    "absences_blocked_by_a_call_of_the_gene": RecordedKey(("counts", "absences_blocked_by_a_call_of_the_gene"), "absences",
                                                          "a call of the same gene on the symptom", zero_when_absent=True),
}
# Each source: the unit its builder counts its not_read:<reason> skips in, and the other keys it writes.
CROSS_SPECIES_KEYS_OF_SOURCE = {
    "rgd_rat": ("annotation rows", ("no_one_to_one_human_gene_in_the_graph",)),  # build_rgd_rat
    "chembl_rat_in_vivo": ("activities", ()),  # build_chembl_rat records its skips as not_read:<reason> only
    "flybase_classical": ("rows", ("no_one_to_one_human_gene_in_the_graph",)),  # build_flybase
    "flybase_rnai": ("rows", ("no_one_to_one_human_gene_in_the_graph",)),
    "fenckova_2019": ("genes", ("human_gene_not_in_graph",)),  # build_fenckova
    "zfin_mutant": ("rows", ("no_one_to_one_human_gene_in_the_graph", "absences_blocked_by_a_call_of_the_fish")),  # build_zfin
    "zfin_morpholino": ("rows", ("no_one_to_one_human_gene_in_the_graph", "absences_blocked_by_a_call_of_the_fish")),
    "wormbase_variation": ("rows", ("no_one_to_one_human_gene_in_the_graph", "absences_blocked_by_a_call_of_the_gene")),  # build_wormbase
    "wormbase_rnai": ("rows", ("no_one_to_one_human_gene_in_the_graph", "absences_blocked_by_a_call_of_the_gene")),
}
CROSS_SPECIES_SOURCES_SHARING_COUNTS = {"flybase_classical", "flybase_rnai", "zfin_mutant", "zfin_morpholino", "wormbase_variation", "wormbase_rnai"}
CROSS_SPECIES_SHARED_COUNTS_NOTE = (
    "FlyBase classical and RNAi, ZFIN mutant and morpholino, and WormBase variation and RNAi are each read from one file by one "
    "builder, and experiments/build_cross_species_reports.py writes that builder's counts into both sources' summaries: the "
    "counts here cover both sources of the pair.")


SUMMARY_SOURCES = (
    drug_entry_source("graph_full_neuronal_split_binders_drugs_v5", "v5"),
    drug_entry_source("graph_full_neuronal_split_binders_drugs_v4", "v4"),
    drug_entry_source("graph_full_neuronal_split_binders_drugs_v4_enzymes", "v4"),
    drug_entry_source("graph_full_neuronal_split_binders_drugs", "v3_parkinsonism"),
    SummarySource(
        "base_graph", GRAPH_GROUP, "Base graph (graph_full)", "mechanistic_pathway_learning/graph/build_physiology_graph.py",
        "graph_full/graph_summary.json",
        (
            RecordedKey(("brain_expression", "transcription_edges_dropped_factor_unexpressed"), "transcription edges",
                        "the factor is expressed in no cell class and no body tissue (`restrict_transcription_edges_to_expressed_factors`, decision 9.76)"),
            RecordedKey(("brain_expression", "transcription_factors_dropped"), "transcription factors (all their edges)",
                        "the factor is expressed in no cell class and no body tissue"),
            RecordedKey(("signaling_layer_counts", "receptor_g_alpha_edges_dropped_as_unlisted"), "receptor-to-G-alpha edges",
                        "the pair is not in the admitted coupling list"),
            RecordedKey(("signaling_layer_counts", "overrides_skipped_because_the_source_no_longer_agrees"), "signaling edges a curated sign override names",
                        "the source no longer states the sign the override corrects: the edge kept as the source states it (one count per edge)"),
            RecordedKey(("signaling_layer_counts", "overrides_never_matched"), "curated sign overrides",
                        "applied to no edge: no edge of the source names the pair, or the source no longer states the sign on any edge that does "
                        "(includes the overrides of the row above that no edge took)"),
            RecordedKey(("signaling_layer_counts", "self_loops_skipped"), "signaling edges",
                        "the source and target are one gene (an interaction of a gene with itself, or a complex member paired with itself): a self-loop, skipped"),
            RecordedKey(("edges_dropped_without_a_node_at_an_end", "edges"), "edges, when the layers are joined",
                        "an end is not a node of the graph"),
            RecordedKey(("edges_dropped_without_a_node_at_an_end", "by_evidence_source"), "of them, by the layer's source",
                        "an end is not a node of the graph; source ", each_entry_is_a_reason=True),
        )),
    SummarySource(
        "manganese_variant", GRAPH_GROUP, "Manganese variant (graph_full_manganese)", "experiments/build_manganese_graph_variant.py",
        "graph_full_manganese/manganese_extension_summary.json",
        (
            RecordedKey(("transporters_absent_from_graph",), "manganese transporter genes", "absent from the graph: not connected"),
            RecordedKey(("cofactor_enzymes_absent_from_graph",), "manganese-requiring enzyme genes", "absent from the graph: not connected"),
        )),
    SummarySource(
        "neuronal_variant", GRAPH_GROUP, "Neuronal and oxidative variant (graph_full_neuronal)", "experiments/build_neuronal_graph_variant.py",
        "graph_full_neuronal/neuronal_variant_summary.json",
        (
            RecordedKey(("nodes_deleted",), "nodes", "deleted by the Reactome import (`nodes_deleted`)", optional=True),
            # A Human-GEM pore edge that construction (c) of decision 9.112 turned round to the flux at rest is in
            # edges_removed as written though it is in the graph, added back turned
            # (mechanistic_pathway_learning/graph/reactome_import.py), so the row subtracts human_gem_pore_edges_turned.
            # Until 6 December 2026 the row read edges_removed alone; no build turned an edge before then.
            RecordedDifference(("edges_removed",), ("human_gem_pore_edges_turned",), "edges",
                               "removed by the Reactome import (`edges_removed`, less the Human-GEM pore edges turned round "
                               "to the flux at rest and added back, `human_gem_pore_edges_turned`)",
                               optional=True, kept_zero_when_absent=True),
            RecordedKey(("vesicular_shortcut_reactions_deleted",), "reactions", "vesicular shortcut reactions deleted", optional=True),
            RecordedKey(("human_gem_reactions_replaced_by_curated_ones",), "Human-GEM reactions", "replaced by curated ones", optional=True),
            RecordedKey(("vesicular_shortcut_catalysis_removed",), "catalysis edges", "vesicular shortcut catalysis removed", optional=True),
            RecordedKey(("misplaced_catalysis_removed",), "catalysis edges", "misplaced catalysis removed", optional=True),
            RecordedKey(("entity_members_removed",), "entity members", "removed (`entity_members_removed`)", optional=True),
            RecordedKey(("excluded_by_the_ion_matched_test",), "carriers", "excluded by the ion-matched test", optional=True),
            RecordedKey(("pores_without_a_conductance_edge",), "pores", "no conductance edge", optional=True),
            RecordedKey(("pores_assembling_several_classes",), "pores",
                        "the catalysts assemble two or more classes and no split is built: no conductance edge (amendment item 37a (i), (ii))",
                        optional=True),
            RecordedKey(("pore_test_carriers",), "catalysts", "carriers by functional description, out of the pore test (amendment item 37a (vi))",
                        optional=True),
            RecordedKey(("small_molecules_without_human_gem_metabolite",), "Reactome small molecules", "no Human-GEM metabolite", optional=True),
            RecordedKey(("release_regulation", "conflicting_signs_left_out"), "release-regulation pairs", "conflicting signs: left out", optional=True),
            RecordedKey(("release_regulation", "rows_without_a_release_reaction"), "release-regulation rows", "no release reaction to place them on", optional=True),
            RecordedKey(("oxidative_regulation", "conflicting_signs_left_out"), "oxidative-regulation pairs", "conflicting signs: left out", optional=True),
            RecordedKey(("oxidative_regulation", "species_without_a_human_gem_metabolite"), "curated oxidative rows (distinct oxidant and gene)",
                        "the oxidant has no node in this graph: no edge (`species_without_a_human_gem_metabolite`)", optional=True),
            RecordedKey(("oxidative_regulation", "genes_absent_from_the_graph"), "genes of curated oxidative rows", "not a graph gene: no edge", optional=True),
            RecordedKey(("brenda_enzyme_regulation", "skipped"), "BRENDA regulation rows", "skipped: ", each_entry_is_a_reason=True, optional=True),
        )),
    SummarySource(
        "gene_protein_split", GRAPH_GROUP, "Gene and protein split (graph_full_neuronal_split)", "experiments/build_gene_protein_split.py",
        "graph_full_neuronal_split/split_summary.json",
        (
            RecordedKey(("entries_left_out",), "genes with UniProt entries left out of their protein nodes",
                        "two or more groups of the gene's entries are named by records (edge ends, drug targets) and no record names these entries (`entry_groups_of_gene`)"),
        )),
    *(SummarySource(
        f"plasma_binders_{graph_name}", GRAPH_GROUP, f"Plasma binder variant ({graph_name}_binders)", "experiments/build_plasma_binder_variant.py",
        f"{graph_name}_binders/plasma_binder_summary.json",
        (
            RecordedKey(("binder_genes_absent_from_graph",), "plasma binder genes", "absent from the graph"),
            RecordedKey(("cargo_not_mapped_to_human_gem",), "cargo", "no Human-GEM metabolite"),
            RecordedKey(("cargo_without_an_extracellular_node",), "cargo", "no extracellular copy in this graph"),
        )) for graph_name in ("graph_full_neuronal_split", "graph_full_neuronal")),
    SummarySource(
        "open_targets_scoping", REPORT_SOURCE_GROUP, "Open Targets target-safety statements", "experiments/scope_open_targets_symptom_labels.py",
        "off_target_scoping/open_targets_symptom_labels.json",
        (
            RecordedKey(("curated_terms_set_aside",), "distinct curated terms set aside", "row class ", each_entry_is_a_reason=True),
            RecordedKey(("rows_no_symptom_pattern_catches", "rows"), "curated rows", "no symptom pattern catches the row"),
        )),
    *(SummarySource(
        f"trial_arms_{directory}", REPORT_SOURCE_GROUP, f"Placebo-controlled trial arms ({directory})", "experiments/fetch_clinicaltrials_adverse_events.py",
        f"{directory}/clinical_trial_summary.json",
        (
            RecordedDifference(("totals", "studies"), ("totals", "studies_with_usable_arms"), "studies", "no usable drug and placebo arms"),
            RecordedKey(("totals", "arms_excluded_for_another_study_drug"), "arms", "the arm also gives another study drug"),
            RecordedDifference(("totals", "terms"), ("totals", "terms_on_a_symptom"), "adverse-event terms", "the term is on no crosswalked symptom"),
            RecordedKey(("totals", "non_excess_below_exposure_floor"), "absences (no excess on the drug)", "fewer at risk on the drug than the exposure floor"),
            RecordedKey(("totals", "absences_left_out_not_systematically_assessed"), "absences (no excess on the drug)", "the symptom was not systematically assessed"),
        )) for directory in ("clinical_trials_v5", "clinical_trials")),
    *(SummarySource(
        f"faers_{directory}", REPORT_SOURCE_GROUP, f"FAERS disproportionality ({directory})", "experiments/fetch_faers_disproportionality.py",
        f"{directory}/faers_summary.json",
        (
            RecordedKey(("totals", "indication_confounded"), "reactions on a symptom", "the symptom is an indication of the drug (confounded)"),
            RecordedKey(("totals", "neither"), "reactions on a symptom", "neither a signal nor an absence under the thresholds"),
        ),
        notes=(FAERS_REACTIONS_NOTE,)) for directory in ("faers_v5", "faers")),
    *(SummarySource(
        f"impc_{directory}", REPORT_SOURCE_GROUP, f"IMPC knockouts ({directory})", "experiments/build_impc_reports.py",
        f"{directory}/impc_summary.json",
        (
            RecordedKey(("counts", "no_one_to_one_human_gene"), "mouse genes", "no one-to-one human orthologue"),
            RecordedKey(("counts", "human_gene_not_in_graph"), "mouse genes", "the human orthologue is not a graph gene"),
            RecordedKey(("counts", "negatives_blocked_by_a_hit"), "negative reports", "the same test has a significant hit on the symptom's terms"),
        )) for directory in ("impc_v5", "impc")),
    SummarySource(
        "trial_outcomes", REPORT_SOURCE_GROUP, "Trial outcome measures (clinical_trial_outcomes)", "experiments/fetch_clinicaltrials_outcomes.py",
        "clinical_trial_outcomes/clinical_trial_outcome_summary.json",
        (
            RecordedDifference(("totals", "outcome_measures"), ("totals", "crosswalked"), "outcome measures", "on no crosswalked scale"),
            RecordedDifference(("totals", "crosswalked"), ("totals", "placebo_controlled"), "outcome measures on a crosswalked scale", "no drug group or no placebo group"),
            RecordedDifference(("totals", "placebo_controlled"), ("totals", "compared"), "placebo-controlled outcome measures", "no readable comparison"),
            RecordedKey(("totals", "undecided"), "comparisons", "undecided: kept in the comparisons table, left out of the report table"),
        )),
    *(SummarySource(
        f"{name}_v5", REPORT_SOURCE_GROUP, f"MGI {origin} annotations ({name}_v5)", "experiments/build_mouse_source_reports.py",
        f"{name}_v5/{name}_summary.json",
        (
            RecordedKey(("counts", "not_one_gene_or_allele_unresolved"), "genotype annotation rows", "not one gene, or the allele is unresolved", zero_when_absent=True),
            RecordedPrefix(("counts",), "allele_not_read:", "genotype annotation rows", "allele not read: "),
            RecordedKey(("counts", "no_one_to_one_human_gene"), "genotype annotation rows", "no one-to-one human orthologue", zero_when_absent=True),
            RecordedKey(("counts", "human_gene_not_in_graph"), "genotype annotation rows", "the human orthologue is not a graph gene", zero_when_absent=True),
            RecordedKey(("counts", "absences_blocked_by_a_call"), "absences", "a call of the same genotype on the symptom", zero_when_absent=True),
        )) for name, origin in (("mgi_literature", "literature"), ("mgi_screen", "screen"))),
    SummarySource(
        "sfari_v5", REPORT_SOURCE_GROUP, "SFARI mouse models (sfari_v5)", "experiments/build_mouse_source_reports.py",
        "sfari_v5/sfari_summary.json",
        (
            RecordedKey(("counts", "genes_without_a_one_to_one_mouse_orthologue"), "genes", "no one-to-one mouse orthologue", zero_when_absent=True),
            RecordedKey(("counts", "genes_not_in_graph"), "genes", "not a graph gene", zero_when_absent=True),
            RecordedPrefix(("counts",), "model_not_read:", "models", "not read: "),
            RecordedPrefix(("counts",), "row_dropped:", "model rows", "a rescue or treatment result, dropped: change "),
            RecordedKey(("counts", "row_untested"), "model rows", "untested", zero_when_absent=True),
            RecordedPrefix(("counts",), "row_not_read:", "model rows", "neither a call nor an absence: change "),
            RecordedKey(("counts", "absences_not_read_for_a_narrow_test"), "absences", "the test is narrower than the construct", zero_when_absent=True),
            RecordedKey(("counts", "absences_blocked_by_a_call_of_the_model"), "absences", "a call of the same model on the symptom", zero_when_absent=True),
        )),
    *(SummarySource(
        f"{name}_v5", REPORT_SOURCE_GROUP, f"Cross-species source {name}_v5", "experiments/build_cross_species_reports.py",
        f"{name}_v5/{name}_summary.json",
        tuple(CROSS_SPECIES_RECORDED[key] for key in keys) + (RecordedPrefix(("counts",), "not_read:", unit, "not read: "),),
        notes=(CROSS_SPECIES_SHARED_COUNTS_NOTE,) if name in CROSS_SPECIES_SOURCES_SHARING_COUNTS else ())
      for name, (unit, keys) in CROSS_SPECIES_KEYS_OF_SOURCE.items()),
)


# ----------------------------------------------------------------------------------------------------------------------
# the report


def all_sections(processed_directory: Path, repository_root: Path) -> list[Section]:
    sections = [drug_admission_configs_section(repository_root), central_action_rule_section(repository_root)]
    sections += [onsides_route_section(processed_directory, name) for name in EVIDENCE_TABLE_NAMES]
    sections += [assembler_section(processed_directory, name) for name in EVIDENCE_TABLE_NAMES]
    sections += [label_selection_section(processed_directory, name) for name in LABEL_SELECTION_NAMES]
    sections.append(statin_trial_table_section(repository_root))
    sections += [phenopacket_section(processed_directory, name) for name in PHENOPACKET_COUNT_DIRECTORIES]
    sections += [summary_section(processed_directory, source) for source in SUMMARY_SOURCES]
    return sorted(sections, key=lambda section: GROUPS.index(section.group))  # stable: the order above within a group


def every_gap(sections: list[Section]) -> list[str]:
    """Each gap once, in the order the sections name them."""
    return list(dict.fromkeys(gap for section in sections for gap in section.gaps))


def table_cell(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def render_count(count: int | None) -> str:
    return NOT_RECORDED if count is None else f"{count:,}"


def render_page(sections: list[Section], stamp: str, processed_directory: Path) -> str:
    built = sum(section.built for section in sections)
    lines = [f"<!-- {stamp} -->", "", "# What the build leaves out, and why", "", stamp, "",
             "The owner, 4 December 2026: \"can you please add to the build a step that identifies how many of which things get "
             "excluded for what reasons? like how many drugs get excluded because of no kp,uu,bbb?\" This page is that step's "
             f"output: the last step of `scripts/rebuild_data_layer.sh` writes it, reading `{processed_directory}` and the committed configs.",
             "",
             "Every count is read from a file a stage of the build wrote, or from a committed config, and the last column names "
             "the file and the key. A \"derived\" count is the difference of two counts one summary records; a count \"read off "
             "the rows\" is counted from a table's per-row reason. A stage whose input is absent says "
             f"\"{NOT_BUILT}\". Nothing here is interpreted for a decision. The reasons are the code's own; the generator's "
             f"docstring (`{GENERATOR}`) says what is read and how.",
             "",
             f"{built} of {len(sections)} sections had their inputs in this run.", ""]
    # a note or gap several sections share (the same stage run on several tables) is written out under the first
    # section that has it, and the later ones point back to that section
    first_heading_of_text: dict[str, str] = {}
    for group in GROUPS:
        lines += [f"## {group}", ""]
        for section in (section for section in sections if section.group == group):
            lines += [f"### {section.heading}", "", f"Stage: {section.stage}.", ""]
            if not section.built:
                lines += [f"{NOT_BUILT.capitalize()}: " + ", ".join(f"`{path}`" for path in section.missing_inputs) + " is absent.", ""]
            elif section.counts:
                lines += ["| left out | reason | count | read from |", "| --- | --- | --- | --- |"]
                lines += [f"| {table_cell(row.left_out)} | {table_cell(row.reason)} | {render_count(row.count)} | {table_cell(row.read_from)} |"
                          for row in section.counts]
                lines.append("")
            else:
                lines += ["The file records none of the exclusions this section reads.", ""]
            fresh_notes = [note for note in section.notes if note not in first_heading_of_text]
            fresh_gaps = [gap for gap in section.gaps if gap not in first_heading_of_text]
            earlier_headings = list(dict.fromkeys(first_heading_of_text[text] for text in section.notes + section.gaps if text in first_heading_of_text))
            lines += [f"- {note}" for note in fresh_notes]
            lines += [f"- The notes and gaps given under \"{heading}\" hold here too." for heading in earlier_headings]
            if fresh_notes or earlier_headings:
                lines.append("")
            lines += [f"> {passage}\n" for passage in section.quoted_passages]
            if fresh_gaps:
                lines += ["Gaps (dropped with no reason or no count recorded):", ""] + [f"- {gap}" for gap in fresh_gaps] + [""]
            for text in fresh_notes + fresh_gaps:
                first_heading_of_text[text] = section.heading
    gaps = every_gap(sections)
    lines += ["## Gaps: what a stage drops without recording a reason or a count", "",
              "Each is a place in the code where rows are skipped and nothing records how many or why; a later change can make "
              "the stage write them to its summary. The list is kept by hand in the generator (each section's gaps), not found "
              "by a check of the code.", ""]
    lines += [f"- {gap}" for gap in gaps] if gaps else ["None listed."]
    lines.append("")
    return "\n".join(lines)


def report_as_data(sections: list[Section], stamp: str, processed_directory: Path) -> dict:
    return {"generator": GENERATOR, "stamp": stamp, "processed_directory": str(processed_directory),
            "sections": [asdict(section) for section in sections], "gaps": every_gap(sections)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--processed-dir", type=Path, default=DEFAULT_PROCESSED_DIRECTORY)
    parser.add_argument("--repository-root", type=Path, default=Path("."), help="where configs/ and docs/open_decisions.md are read")
    parser.add_argument("--page", default=str(DEFAULT_PAGE), help="the Markdown page; none writes no page")
    parser.add_argument("--json", default=None, help=f"the JSON; default <processed-dir>/{JSON_FILE_NAME}, written only when that directory exists; none writes none")
    arguments = parser.parse_args()
    sections = all_sections(arguments.processed_dir, arguments.repository_root)
    stamp = provenance_stamp(GENERATOR, [str(arguments.processed_dir), str(CENTRAL_ACTION_TABLE), str(ADMITTED_ATC_PREFIXES_TABLE),
                                         str(EXCLUDED_DRUG_PERTURBATIONS_TABLE), str(REJECTED_SIDER_INDICATIONS_TABLE),
                                         str(DEFAULT_STATIN_TRIAL_NEGATIVES), str(OPEN_DECISIONS_LOG)])
    if str(arguments.page).lower() != "none":
        page_path = Path(arguments.page)
        page_path.parent.mkdir(parents=True, exist_ok=True)
        page_path.write_text(render_page(sections, stamp, arguments.processed_dir), encoding="utf-8")
        print(f"wrote {page_path}")
    json_argument = arguments.json if arguments.json is not None else str(arguments.processed_dir / JSON_FILE_NAME)
    if json_argument.lower() != "none":
        json_path = Path(json_argument)
        if arguments.json is None and not arguments.processed_dir.is_dir():
            print(f"no JSON written: {arguments.processed_dir} does not exist")
        else:
            json_path.parent.mkdir(parents=True, exist_ok=True)
            json_path.write_text(json.dumps(report_as_data(sections, stamp, arguments.processed_dir), indent=1) + "\n", encoding="utf-8")
            print(f"wrote {json_path}")
    built = [section.identifier for section in sections if section.built]
    print(f"{len(built)} of {len(sections)} sections built; {len(every_gap(sections))} gaps")


if __name__ == "__main__":
    main()
