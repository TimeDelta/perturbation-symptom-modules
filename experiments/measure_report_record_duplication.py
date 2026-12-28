"""Measure the two duplicate-counting gaps the KRAKEN recheck named, on a release's report table.

Written 28 December 2026 for decision 9.192, whose condition is the owner's: "just make sure it doesn't double count
sources". The two gaps are in this project's own counting, not in KRAKEN's, so they are measured here whether or not
anything is ever taken from KRAKEN.

Gap 1, the record key. `evidence/soft_priors.record_key` keys a report by its cited PubMed id where it has one and
falls back to the source and the source's own record id where it has none. Two sources reporting one event therefore
count as two records. The script counts, per pair, how many distinct record keys carry no PubMed id, how the keys
split between several sources and several record ids of one source, and how many pairs' tempered count
(`tempered_count`, cap 2, exponent 0.5) would change if every key-less report of a pair collapsed to one record. That
collapse is the most aggressive reading and is reported as an upper bound, not as a recommendation.

Gap 2, the case-series count. `assign_evidence_grade` gives a monogenic pair grade A when
`independent_case_series_count >= 2` **or** `has_omim_clinical_synopsis`, and the count is the distinct disease
entries among the pair's positive reports. One disease arriving under two identifiers therefore counts twice. The
script splits the monogenic pairs by whether they hold an OMIM entry, since a pair that does takes grade A from the
synopsis whatever the count, and reports how many of the rest rest on counting a group-level Orphanet entry beside a
specific one. Group-level is the repository's own notion: an entry annotated to at least
`DEFAULT_DISEASE_CLUSTER_MAX_GENES` genes among the reports, which `disease_cluster_ids` already refuses to link
clusters through.

What the script cannot measure: whether an OMIM entry and an Orphanet entry of one pair are the same disease. No
OMIM-to-Orphanet crosswalk is a source of this project, so the overlap is bounded below by the entries that share a
disease name word for word and above by the pairs holding both, and both bounds are printed. Resolving it needs a
crosswalk, which is a sourcing decision and not this script's.

Run from the checkout's root with PYTHONPATH=. (CLAUDE.md, "Documents").
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.evidence.assemble_evidence_table import DEFAULT_DISEASE_CLUSTER_MAX_GENES
from mechanistic_pathway_learning.evidence.soft_priors import (
    DEFAULT_COUNT_CAP,
    DEFAULT_TEMPERING_EXPONENT,
    record_key,
    tempered_count,
)

PAIR_COLUMNS = ["perturbation_id", "symptom", "relation"]


def record_keys_of_positive_reports(reports: pd.DataFrame) -> pd.DataFrame:
    """The positive reports with the key record_key gives each one, and whether that key is a cited PubMed id."""
    positive_reports = reports[reports.report_value == 1].copy()
    positive_reports["record_key"] = [record_key(report) for report in positive_reports.itertuples()]
    positive_reports["key_is_a_pubmed_id"] = positive_reports.record_key.str.startswith("PMID:")
    return positive_reports


def measure_the_record_key_gap(positive_reports: pd.DataFrame) -> dict:
    """How far the source-and-record-id fallback lifts a pair's record count above one event."""
    pairs = positive_reports.groupby(PAIR_COLUMNS)
    keys_per_pair = pairs.record_key.nunique()

    def keys_if_every_keyless_report_were_one_record(group: pd.DataFrame) -> int:
        keys = {key for key in group.record_key if key.startswith("PMID:")}
        if (~group.key_is_a_pubmed_id).any():
            keys.add("one record for every report of this pair that cites no PubMed id")
        return len(keys)

    collapsed_per_pair = pairs.apply(keys_if_every_keyless_report_were_one_record, include_groups=False)
    inflated = keys_per_pair > collapsed_per_pair
    tempered_changes = [
        tempered_count(now) != tempered_count(collapsed)
        for now, collapsed in zip(keys_per_pair[inflated], collapsed_per_pair[inflated])
    ]

    keyless_reports = positive_reports[~positive_reports.key_is_a_pubmed_id]
    pairs_with_several_keyless_keys = keyless_reports.groupby(PAIR_COLUMNS).filter(
        lambda group: group.record_key.nunique() >= 2
    )

    def how_the_keys_differ(group: pd.DataFrame) -> str:
        sources, record_ids = group.source.nunique(), group.source_record_id.nunique()
        if sources >= 2 and record_ids >= 2:
            return "several sources and several record ids"
        if sources >= 2:
            return "several sources, one record id"
        return "one source, several record ids"

    difference_kinds = pairs_with_several_keyless_keys.groupby(PAIR_COLUMNS).apply(
        how_the_keys_differ, include_groups=False
    )

    return {
        "positive_reports": int(len(positive_reports)),
        "positive_reports_whose_key_is_a_pubmed_id": int(positive_reports.key_is_a_pubmed_id.sum()),
        "pairs": int(len(keys_per_pair)),
        "pairs_by_distinct_record_keys": {
            str(count): int(n) for count, n in keys_per_pair.value_counts().sort_index().items()
        },
        "pairs_with_two_or_more_keyless_keys": int(len(difference_kinds)),
        "pairs_with_two_or_more_keyless_keys_by_how_the_keys_differ": {
            kind: int(n) for kind, n in difference_kinds.value_counts().items()
        },
        "pairs_whose_record_count_falls_if_keyless_reports_are_one_record": int(inflated.sum()),
        "pairs_whose_tempered_count_would_change": int(sum(tempered_changes)),
        "tempering": {"cap": DEFAULT_COUNT_CAP, "exponent": DEFAULT_TEMPERING_EXPONENT},
    }


def measure_the_case_series_gap(positive_reports: pd.DataFrame) -> dict:
    """Where the distinct-entry count, and not the OMIM synopsis, is what gives a monogenic pair grade A."""
    monogenic = positive_reports[positive_reports.evidence_class == "monogenic"]
    entries_per_pair = monogenic.groupby(PAIR_COLUMNS).source_record_id.apply(lambda ids: sorted(set(ids)))
    holds_an_omim_entry = entries_per_pair.apply(lambda ids: any(i.startswith("OMIM:") for i in ids))
    entry_count = entries_per_pair.apply(len)

    genes_per_entry = monogenic.groupby("source_record_id").perturbation_id.nunique()
    group_level_entries = set(genes_per_entry[genes_per_entry >= DEFAULT_DISEASE_CLUSTER_MAX_GENES].index)

    orphanet_only_with_two_or_more = entries_per_pair[(~holds_an_omim_entry) & (entry_count >= 2)]
    holds_a_group_level_entry = orphanet_only_with_two_or_more.apply(
        lambda ids: any(i in group_level_entries for i in ids)
    )
    falls_below_two_without_group_entries = orphanet_only_with_two_or_more.apply(
        lambda ids: len([i for i in ids if i not in group_level_entries]) < 2
    )

    # The bounds on the same disease under two identifiers: a disease name shared word for word is the lower bound,
    # a pair holding both an OMIM and an Orphanet entry the upper one.
    def the_two_namespaces_share_a_disease_name(group: pd.DataFrame) -> bool:
        names_by_source = {
            source: {str(name).strip().lower() for name in subset.source_record_label.dropna()}
            for source, subset in group.groupby("source")
        }
        return bool(names_by_source.get("HPO-OMIM", set()) & names_by_source.get("HPO-Orphanet", set()))

    pairs_holding_both = monogenic.groupby(PAIR_COLUMNS).source.nunique() >= 2
    shared_names = monogenic.groupby(PAIR_COLUMNS).apply(
        the_two_namespaces_share_a_disease_name, include_groups=False
    )

    return {
        "monogenic_pairs": int(len(entries_per_pair)),
        "monogenic_pairs_with_two_or_more_entries": int((entry_count >= 2).sum()),
        "monogenic_pairs_holding_an_omim_entry": int(holds_an_omim_entry.sum()),
        "orphanet_only_pairs": int((~holds_an_omim_entry).sum()),
        "pairs_whose_grade_a_rests_on_the_entry_count_alone": int(len(orphanet_only_with_two_or_more)),
        "of_those_holding_a_group_level_entry": int(holds_a_group_level_entry.sum()),
        "of_those_falling_below_two_entries_without_group_level_entries": int(
            falls_below_two_without_group_entries.sum()
        ),
        "group_level_entry_gene_threshold": DEFAULT_DISEASE_CLUSTER_MAX_GENES,
        "group_level_entries": len(group_level_entries),
        "pairs_holding_both_an_omim_and_an_orphanet_entry": int(pairs_holding_both.sum()),
        "of_those_sharing_a_disease_name_word_for_word": int(shared_names.sum()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--reports",
        type=Path,
        default=Path("data/releases/v0.5/evidence_full/evidence_reports.parquet"),
        help="the evidence_reports.parquet to measure (default: the v0.5 release's full table)",
    )
    parser.add_argument("--json-out", type=Path, default=None, help="write the measurement to this file as JSON")
    arguments = parser.parse_args()

    reports = pd.read_parquet(arguments.reports)
    positive_reports = record_keys_of_positive_reports(reports)
    measurement = {
        "reports_table": str(arguments.reports),
        "reports": int(len(reports)),
        "reports_by_source": {source: int(n) for source, n in reports.source.value_counts().items()},
        "the_record_key_gap": measure_the_record_key_gap(positive_reports),
        "the_case_series_gap": measure_the_case_series_gap(positive_reports),
    }
    text = json.dumps(measurement, indent=1)
    print(text)
    if arguments.json_out is not None:
        arguments.json_out.parent.mkdir(parents=True, exist_ok=True)
        arguments.json_out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
