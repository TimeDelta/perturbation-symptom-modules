"""Tests for the per-enzyme pH constants: which centres qualify, and which nodes carry a pair.

Decision 9.200, ruled by the owner on 29 December 2026: the two constants come from a common separation around the
sourced optimum, and a centre qualifies when it is a single stated value or the midpoint of a stated range up to 1.0
pH units wide ("A stated value, or range up to 1.0").
"""
import numpy as np
import pandas as pd
import pytest

from mechanistic_pathway_learning.graph.enzyme_ph_optima import (
    AGREEMENT_TOLERANCE,
    IONISATION_SEPARATION,
    WIDEST_RANGE_FOR_A_CENTRE,
    centres_passing_the_bar,
    ensembl_gene_of_accession,
    ionisation_constants_per_node,
)


def optima_rows(rows):
    """A curated-optima table with the columns centres_passing_the_bar reads."""
    columns = ["uniprot_accession", "gene_symbol", "value_ph", "value_kind", "range_low", "range_high",
               "organism_is_human", "source_route", "verdict"]
    return pd.DataFrame(rows, columns=columns)


def test_a_centre_qualifies_on_a_stated_value_or_a_narrow_range_and_not_on_a_wide_one():
    optima = optima_rows([
        ("P00001", "AAA", 6.5, "optimum", 6.5, 6.5, True, "uniprot_comment", "single_source"),      # a stated value
        ("P00002", "BBB", 7.5, "optimum", 7.0, 8.0, True, "uniprot_comment", "curated"),            # a range of exactly 1.0
        ("P00003", "CCC", 8.0, "optimum", 6.0, 10.0, True, "uniprot_comment", "single_source"),     # a range of 4.0
        ("P00004", "DDD", 7.4, "assay_ph", 7.4, 7.4, True, "brenda_2026.1_ph_optimum_page", "single_source"),  # an assay pH
        ("P00005", "EEE", 6.0, "optimum", 6.0, 6.0, False, "uniprot_comment", "single_source"),     # another species
        ("P00006", "FFF", 5.5, "optimum", 5.5, 5.5, True, "uniprot_comment", "contradicted"),       # a contradicted row
        ("P00007", "GGG", 9.0, "optimum", 9.0, 9.0, True, "ephod_table_from_brenda_2022", "single_source"),    # EpHod
    ])
    centres = centres_passing_the_bar(optima)
    assert centres == {"P00001": 6.5, "P00002": 7.5}
    assert WIDEST_RANGE_FOR_A_CENTRE == 1.0


def test_a_range_written_backwards_is_read_by_its_distance():
    """ENPP6 carries UniProt's own "Optimum pH is 8.5-7.5.", the one row of either draft table whose ends are the
    wrong way round (section 14 of docs/records/2026-12/curated_enzyme_ph_optima_2026-12-28.md). Its width is 1.0, so
    it qualifies; read as a difference it would be -1.0, which also passes, and a wide range written backwards would
    pass wrongly."""
    backwards = optima_rows([("Q6UWR7", "ENPP6", 8.0, "optimum", 8.5, 7.5, True, "uniprot_comment", "single_source"),
                             ("P00008", "HHH", 8.0, "optimum", 10.0, 6.0, True, "uniprot_comment", "single_source")])
    centres = centres_passing_the_bar(backwards)
    assert centres == {"Q6UWR7": 8.0}, "the 4.0-wide range written backwards is excluded, as it would be forwards"


def graph_nodes(rules):
    """Three gene nodes, three protein nodes and the reactions whose rules are given."""
    rows = []
    for symbol, identifier, accession in [("AAA", "ENSG00000000001", "P00001"), ("BBB", "ENSG00000000002", "P00002"),
                                          ("CCC", "ENSG00000000003", "P00003")]:
        rows.append({"node_id": f"GENE:{symbol}", "node_type": "gene", "gene_symbol": symbol,
                     "ensembl_gene_id": identifier, "uniprot_entry": None, "compartment": None, "gene_reaction_rule": None})
        rows.append({"node_id": f"PROTEIN:{symbol}", "node_type": "protein", "gene_symbol": symbol,
                     "ensembl_gene_id": identifier, "uniprot_entry": accession, "compartment": None, "gene_reaction_rule": None})
    for index, rule in enumerate(rules):
        rows.append({"node_id": f"R{index}", "node_type": "reaction", "gene_symbol": None, "ensembl_gene_id": None,
                     "uniprot_entry": None, "compartment": "c", "gene_reaction_rule": rule})
    return pd.DataFrame(rows)


def test_a_reaction_takes_its_catalysts_pair_only_when_they_agree():
    nodes = graph_nodes([
        "ENSG00000000001",                                        # one sourced catalyst
        "ENSG00000000001 or ENSG00000000002",                     # two that disagree by 1.0
        "ENSG00000000001 or ENSG00000000009",                     # one sourced, one with no centre
        "ENSG00000000009",                                        # no sourced catalyst
        "",                                                       # no rule at all
    ])
    centres = {"P00001": 6.5, "P00002": 7.5}
    constants, counts = ionisation_constants_per_node(nodes, centres)
    assert constants.shape == (len(nodes), 2)
    sourced = ~np.isnan(constants[:, 0])
    assert [nodes.node_id[index] for index in np.flatnonzero(sourced)] == ["R0", "R2"]
    half = IONISATION_SEPARATION / 2
    assert constants[list(nodes.node_id).index("R0")] == pytest.approx([6.5 - half, 6.5 + half])
    assert counts == {"reactions_with_one_sourced_catalyst": 2, "reactions_whose_catalysts_agree": 0,
                      "reactions_whose_catalysts_disagree": 1, "proteins_with_a_centre_in_the_graph": 2}
    # no protein or gene node carries a pair: they sit in no compartment, so the weight would never read one
    assert not sourced[[index for index, kind in enumerate(nodes.node_type) if kind != "reaction"]].any()


def test_catalysts_inside_the_tolerance_count_as_agreeing_and_give_their_mean():
    nodes = graph_nodes(["ENSG00000000001 or ENSG00000000002"])
    constants, counts = ionisation_constants_per_node(nodes, {"P00001": 6.50, "P00002": 6.50 + AGREEMENT_TOLERANCE})
    assert counts["reactions_whose_catalysts_agree"] == 1 and counts["reactions_whose_catalysts_disagree"] == 0
    centre = 6.50 + AGREEMENT_TOLERANCE / 2
    assert constants[-1] == pytest.approx([centre - IONISATION_SEPARATION / 2, centre + IONISATION_SEPARATION / 2])


def test_the_separation_is_the_one_registered_and_the_pair_straddles_the_centre():
    """2.28 is the separation whose full width at half maximum matches ruling S3a's seed of w = 1.5 (section 5.4 of
    docs/records/2026-12/ph_plateau_question_2026-12-28.md). It is fixed, not learned, which decisions 9.191 and
    9.200 ask."""
    assert IONISATION_SEPARATION == 2.28
    nodes = graph_nodes(["ENSG00000000001"])
    constants, _ = ionisation_constants_per_node(nodes, {"P00001": 7.0})
    acid, alkaline = constants[-1]
    assert acid < 7.0 < alkaline and alkaline - acid == pytest.approx(IONISATION_SEPARATION)


def test_an_accession_reaches_its_ensembl_id_through_its_gene_symbol():
    nodes = graph_nodes([])
    assert ensembl_gene_of_accession(nodes)["P00002"] == "ENSG00000000002"


def test_the_curated_table_and_the_release_give_the_counts_the_records_state():
    """The numbers decision 9.200's row and the records carry, on the table as committed and release v0.5's nodes:
    286 proteins pass the bar, and 2,053 reactions carry a pair (1,920 with one sourced catalyst, 133 whose catalysts
    agree), while 425 have catalysts that disagree."""
    from pathlib import Path

    nodes_path = Path("data/releases/v0.5/graph_full/nodes.parquet")
    if not nodes_path.is_file():
        pytest.skip("release v0.5 is not in this checkout")
    optima = pd.read_csv("configs/curated_enzyme_ph_optima_draft.csv")
    centres = centres_passing_the_bar(optima)
    assert len(centres) == 286
    constants, counts = ionisation_constants_per_node(pd.read_parquet(nodes_path), centres)
    assert counts["proteins_with_a_centre_in_the_graph"] == 286
    assert counts["reactions_with_one_sourced_catalyst"] == 1920
    assert counts["reactions_whose_catalysts_agree"] == 133
    assert counts["reactions_whose_catalysts_disagree"] == 425
    assert int((~np.isnan(constants[:, 0])).sum()) == 2053
