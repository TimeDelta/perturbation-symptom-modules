"""The curated projection table of amendment item 37n ([P 18]) and the rulings it is built under.

Decision 9.183 of 17 December 2026 rules that a row takes a human or primate source first and a rodent one only behind
one, that human tissue content counts as a second source and is labelled as tissue content, and that the edges are
presence-only. Decision 9.184 of the same day rules that the regional structure carries no region-by-class weight for
now, so the table holds no weight column. The manual curation rule of 8 November 2026 takes two independent sources per
row, independent meaning a different laboratory. A row also needs a source that names the nucleus of origin and one
that names the terminal field, which is the test the two sourcing passes applied when they left N3, S4 and D4 owed.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

TABLE_PATH = Path("configs/item37n_regional_projections.csv")

COLUMNS = ["row_id", "source_class", "source_nucleus", "terminal_region", "edge", "claim_end", "source_rank",
           "citation", "pmid", "doi", "species", "method", "evidence_kind", "laboratory", "quote", "quote_check", "note"]

SOURCED_ROWS = ["D1", "D2", "D3", "N1", "N2", "N4", "S1", "S2", "S3", "H1", "H2", "H3", "H4"]
ABSENT_ROWS = ["N3", "S4", "D4"]

TERMINAL_REGIONS = {"dorsal striatum", "ventral striatum and nucleus accumbens", "prefrontal cortex", "hypothalamus"}
SOURCE_CLASSES = {"dopaminergic", "noradrenergic", "serotonergic", "histaminergic"}
RODENT_SPECIES = {"rat", "mouse"}


@pytest.fixture(scope="module")
def table() -> pd.DataFrame:
    return pd.read_csv(TABLE_PATH, dtype=str).fillna("")


def test_the_table_has_the_registered_columns_and_no_weight(table):
    assert list(table.columns) == COLUMNS
    assert not [column for column in table.columns if "weight" in column], "9.184 rules out a region-by-class weight"


def test_every_row_of_item_37n_appears_once_as_present_or_absent(table):
    assert sorted(table["row_id"].unique()) == sorted(SOURCED_ROWS + ABSENT_ROWS)
    for row_id, group in table.groupby("row_id"):
        assert set(group["edge"]) == {"present" if row_id in SOURCED_ROWS else "absent"}, row_id
        assert len(set(group["source_class"])) == 1, row_id
        assert len(set(group["terminal_region"])) == 1, row_id
        assert set(group["source_class"]) <= SOURCE_CLASSES, row_id
        assert set(group["terminal_region"]) <= TERMINAL_REGIONS, row_id


def test_an_absent_row_carries_no_source_and_says_why(table):
    for row_id in ABSENT_ROWS:
        group = table[table["row_id"] == row_id]
        assert len(group) == 1, row_id
        entry = group.iloc[0]
        assert entry["source_rank"] == "0"
        assert entry["claim_end"] == "none"
        assert all(entry[field] == "" for field in ["citation", "pmid", "doi", "species", "method", "evidence_kind", "laboratory", "quote", "quote_check"]), row_id
        assert len(entry["note"]) > 80, row_id


def test_a_present_row_takes_two_sources_from_different_laboratories(table):
    for row_id in SOURCED_ROWS:
        group = table[table["row_id"] == row_id]
        assert len(group) >= 2, row_id
        assert len(set(group["laboratory"])) >= 2, f"{row_id} rests on one laboratory"
        assert sorted(int(rank) for rank in group["source_rank"]) == list(range(1, len(group) + 1)), row_id


def test_a_present_row_names_an_origin_and_a_terminal_field(table):
    for row_id in SOURCED_ROWS:
        ends = list(table[table["row_id"] == row_id]["claim_end"])
        assert any("origin" in end for end in ends), f"{row_id} names no nucleus of origin"
        assert any("terminal field" in end for end in ends), f"{row_id} names no terminal field"


def test_every_source_carries_its_identifier_species_method_and_a_checked_quotation(table):
    for entry in table[table["edge"] == "present"].to_dict("records"):
        where = f"{entry['row_id']} source {entry['source_rank']}"
        for field in ["citation", "pmid", "species", "method", "evidence_kind", "laboratory", "quote", "quote_check"]:
            assert entry[field], f"{where} has no {field}"
        assert entry["pmid"].isdigit(), where


def test_a_rodent_source_stands_only_behind_a_human_or_primate_one(table):
    for row_id in SOURCED_ROWS:
        group = table[table["row_id"] == row_id]
        rodents = group[group["species"].isin(RODENT_SPECIES)]
        if rodents.empty:
            continue
        others = group[~group["species"].isin(RODENT_SPECIES)]
        assert not others.empty, f"{row_id} rests on rodent evidence alone, against 9.183 (3)"
        first = min(int(rank) for rank in others["source_rank"])
        assert all(int(rank) > first for rank in rodents["source_rank"]), f"{row_id} ranks a rodent source first"


def test_human_tissue_content_is_labelled_as_tissue_content(table):
    content = table[table["evidence_kind"] == "tissue content"]
    assert not content.empty
    assert set(content["species"]) == {"human"}, "9.183 (2) admits tissue content as a human second source"
