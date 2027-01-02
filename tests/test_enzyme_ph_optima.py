"""Tests for the per-enzyme pH constants: which centres qualify, and which nodes carry a pair.

Decision 9.200, ruled by the owner on 29 December 2026: the two constants come from a common separation around the
sourced optimum, and a centre qualifies when it is a single stated value or the midpoint of a stated range up to 1.0
pH units wide ("A stated value, or range up to 1.0"). Decision 9.205, ruled the same day: a protein whose own
qualifying rows disagree carries no pair ("No pair, then read the 18 on Fable"); and, ruled on 30 December 2026 on
BLVRA, a row that names the reactions it was measured on speaks only for those ("Per reaction, after the primary
read").
"""
import numpy as np
import pandas as pd
import pytest

from mechanistic_pathway_learning.graph.enzyme_ph_optima import (
    AGREEMENT_TOLERANCE,
    CENTRE_ROUTE_ORDER,
    IONISATION_SEPARATION,
    NO_GRAPH_REACTION,
    PRIMARY_PAPER_ROUTE,
    REACTION_TAG_COLUMN,
    WIDEST_RANGE_FOR_A_CENTRE,
    centres_passing_the_bar,
    centres_per_reaction_passing_the_bar,
    ensembl_gene_of_accession,
    ionisation_constants_per_node,
    proteins_whose_own_rows_disagree,
    reactions_a_row_was_measured_on,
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
    """A range whose larger end is written first has a width that is a distance and not a difference: read as a
    difference, 8.5 to 7.5 is -1.0 and 10.0 to 6.0 is -4.0, and both would pass the bar, the second wrongly. The one
    such row in the draft table is ENPP6's UniProt comment, "Optimum pH is 8.5-7.5."; the paper behind it gives 8.5 to
    9.5, so that row was a slip and not a reversal and is marked `contradicted` since 29 December 2026 (the test
    below), but the arithmetic still has to hold for any row written this way."""
    backwards = optima_rows([("P00007", "GGG", 8.0, "optimum", 8.5, 7.5, True, "uniprot_comment", "single_source"),
                             ("P00008", "HHH", 8.0, "optimum", 10.0, 6.0, True, "uniprot_comment", "single_source")])
    centres = centres_passing_the_bar(backwards)
    assert centres == {"P00007": 8.0}, "the 4.0-wide range written backwards is excluded, as it would be forwards"


def test_a_row_its_primary_read_contradicted_gives_no_centre():
    """The bar reads the table's verdicts, so a primary read counts only once it is on the row. Four rows whose
    papers were read on 28 December 2026 still carried `single_source` when the bar was first built on them (section 15
    of docs/records/2026-12/curated_enzyme_ph_optima_2026-12-28.md): ENPP6 (the paper gives 8.5 to 9.5, not UniProt's
    8.5-7.5), GBA2 (5.0 is the lower end of the paper's 5.0 to 6.4), FPGT (the pig enzyme's value on the human entry)
    and PPT1 (7.4 is one of two pH values compared)."""
    optima = pd.read_csv("configs/curated_enzyme_ph_optima_draft.csv")
    centres = centres_passing_the_bar(optima)
    assert centres["Q6UWR7"] == 9.0, "ENPP6 takes BRENDA's row from the same paper, 8.5 - 9.5"
    assert centres["Q9HCG7"] == 5.8, "GBA2 takes BRENDA's 5.8, which lies inside its paper's range"
    assert "O14772" not in centres and "P50897" not in centres, "FPGT and PPT1 have no human optimum"
    uniprot = optima[optima.source_route == "uniprot_comment"].set_index("uniprot_accession")
    assert uniprot.loc["Q6UWR7", "verdict"] == uniprot.loc["Q9HCG7", "verdict"] == uniprot.loc["P50897", "verdict"] == "contradicted"
    assert not uniprot.loc["O14772", "organism_is_human"]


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


def test_a_protein_whose_own_rows_disagree_carries_no_centre():
    """Decision 9.205 (the owner, 29 December 2026: "No pair, then read the 18 on Fable"). Rows of the route a centre
    is taken from are compared with each other, at the tolerance catalysts of one reaction are compared at; which
    reaction each row was measured on is not known until that read, so neither value is taken."""
    optima = optima_rows([
        ("P00001", "AAA", 6.5, "optimum", 6.5, 6.5, True, "brenda_2026.1_ph_optimum_page", "single_source"),
        ("P00001", "AAA", 9.0, "optimum", 9.0, 9.0, True, "brenda_2026.1_ph_optimum_page", "single_source"),
        # inside the tolerance: one decimal place apart is the resolution the sources state values in
        ("P00002", "BBB", 8.4, "optimum", 8.4, 8.4, True, "brenda_2026.1_ph_optimum_page", "single_source"),
        ("P00002", "BBB", 8.4 + AGREEMENT_TOLERANCE, "optimum", 8.5, 8.5, True, "brenda_2026.1_ph_optimum_page",
         "single_source"),
    ])
    assert proteins_whose_own_rows_disagree(optima) == {"P00001": [6.5, 9.0]}
    assert centres_passing_the_bar(optima) == {"P00002": 8.4}


def test_rows_that_do_not_count_cannot_make_a_protein_disagree_with_itself():
    """Only rows that could themselves give a centre are compared: a range wider than the bar is a construct and
    not a second optimum (SLC7A2's 7.0 to 8.5 beside its stated 7.5, from one paper), a row of the route not taken
    is the disagreement between sources the route order already settles, and a contradicted row is not evidence."""
    optima = optima_rows([
        ("P00001", "AAA", 7.5, "optimum", 7.5, 7.5, True, "brenda_2026.1_ph_optimum_page", "single_source"),
        ("P00001", "AAA", 7.75, "optimum", 7.0, 8.5, True, "brenda_2026.1_ph_optimum_page", "single_source"),
        ("P00002", "BBB", 6.0, "optimum", 6.0, 6.0, True, "uniprot_comment", "single_source"),
        ("P00002", "BBB", 8.0, "optimum", 8.0, 8.0, True, "brenda_2026.1_ph_optimum_page", "single_source"),
        ("P00003", "CCC", 5.0, "optimum", 5.0, 5.0, True, "uniprot_comment", "single_source"),
        ("P00003", "CCC", 9.0, "optimum", 9.0, 9.0, True, "uniprot_comment", "contradicted"),
    ])
    assert proteins_whose_own_rows_disagree(optima) == {}
    assert centres_passing_the_bar(optima) == {"P00001": 7.5, "P00002": 6.0, "P00003": 5.0}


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
                      "reactions_whose_catalysts_disagree": 1, "proteins_with_a_centre_in_the_graph": 2,
                      "reactions_with_a_centre_measured_on_them": 0, "reaction_tags_naming_no_reaction_node": 0}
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


def tagged_optima_rows(rows):
    """A curated-optima table whose last column names the reactions each row was measured on."""
    return pd.DataFrame(rows, columns=["uniprot_accession", "gene_symbol", "value_ph", "value_kind", "range_low",
                                       "range_high", "organism_is_human", "source_route", "verdict",
                                       REACTION_TAG_COLUMN])


def test_a_row_that_names_its_reactions_speaks_only_for_those():
    """Decision 9.205 (the owner, 30 December 2026, on BLVRA: "Per reaction, after the primary read"). One protein
    with an optimum per reaction no longer disagrees with itself: each tagged row gives the centre of its own
    reaction, the protein has no general centre, and so it is unsourced on a reaction none of its rows name."""
    optima = tagged_optima_rows([
        ("P00001", "AAA", 6.5, "optimum", 6.0, 7.0, True, PRIMARY_PAPER_ROUTE, "curated", "R0"),
        ("P00001", "AAA", 7.4, "optimum", 7.4, 7.4, True, PRIMARY_PAPER_ROUTE, "single_source", "R1"),
        # the measurement the owner's ruling set aside stays in the table and is not read
        ("P00001", "AAA", 8.625, "optimum", 8.5, 8.75, True, PRIMARY_PAPER_ROUTE, "set_aside_by_ruling", "R1"),
        ("P00002", "BBB", 5.0, "optimum", 5.0, 5.0, True, "brenda_2026.1_ph_optimum_page", "single_source", "R3"),
        ("P00002", "BBB", 8.2, "optimum", 8.2, 8.2, True, PRIMARY_PAPER_ROUTE, "single_source", NO_GRAPH_REACTION),
    ])
    assert centres_passing_the_bar(optima) == {} and proteins_whose_own_rows_disagree(optima) == {}
    reaction_centres = centres_per_reaction_passing_the_bar(optima)
    assert reaction_centres == {("P00001", "R0"): 6.5, ("P00001", "R1"): 7.4, ("P00002", "R3"): 5.0,
                                ("P00002", NO_GRAPH_REACTION): 8.2}
    nodes = graph_nodes([
        "ENSG00000000002 or ENSG00000000001",   # R0: AAA measured here; BBB's rows name other reactions
        "ENSG00000000002 or ENSG00000000001",   # R1: the same, with AAA's other centre
        "ENSG00000000001",                      # R2: AAA catalyses it and no row of AAA names it
        "ENSG00000000002",                      # R3: BBB measured here
    ])
    constants, counts = ionisation_constants_per_node(nodes, {}, reaction_centres=reaction_centres)
    half = IONISATION_SEPARATION / 2
    position = {node_id: index for index, node_id in enumerate(nodes.node_id)}
    assert constants[position["R0"]] == pytest.approx([6.5 - half, 6.5 + half])
    assert constants[position["R1"]] == pytest.approx([7.4 - half, 7.4 + half])
    assert np.isnan(constants[position["R2"]]).all(), "a protein whose rows are all tagged is unsourced elsewhere"
    assert constants[position["R3"]] == pytest.approx([5.0 - half, 5.0 + half])
    assert counts == {"reactions_with_one_sourced_catalyst": 3, "reactions_whose_catalysts_agree": 0,
                      "reactions_whose_catalysts_disagree": 0, "proteins_with_a_centre_in_the_graph": 2,
                      "reactions_with_a_centre_measured_on_them": 3, "reaction_tags_naming_no_reaction_node": 0}


def test_a_centre_measured_on_a_reaction_replaces_the_general_one_there_and_nowhere_else():
    optima = tagged_optima_rows([
        ("P00001", "AAA", 9.0, "optimum", 9.0, 9.0, True, "uniprot_comment", "single_source", None),
        ("P00001", "AAA", 6.0, "optimum", 6.0, 6.0, True, "brenda_2026.1_ph_optimum_page", "single_source", "R0; R1"),
    ])
    assert reactions_a_row_was_measured_on("R0; R1") == ("R0", "R1") and reactions_a_row_was_measured_on(None) == ()
    assert reactions_a_row_was_measured_on(float("nan")) == (), "an empty cell read by pandas"
    centres = centres_passing_the_bar(optima)
    reaction_centres = centres_per_reaction_passing_the_bar(optima)
    assert centres == {"P00001": 9.0}, "the tagged row does not make the protein disagree with itself"
    assert reaction_centres == {("P00001", "R0"): 6.0, ("P00001", "R1"): 6.0}
    nodes = graph_nodes(["ENSG00000000001", "ENSG00000000001", "ENSG00000000001"])
    constants, counts = ionisation_constants_per_node(nodes, centres, reaction_centres=reaction_centres)
    position = {node_id: index for index, node_id in enumerate(nodes.node_id)}
    assert [float(np.mean(constants[position[reaction]])) for reaction in ("R0", "R1", "R2")] == pytest.approx([6.0, 6.0, 9.0])
    assert counts["reactions_with_a_centre_measured_on_them"] == 2


def test_rows_measured_on_one_reaction_that_disagree_leave_the_protein_unsourced_there():
    """The agreement rule of decision 9.205 holds within a reaction: two rows of one route tagged to one reaction and
    more than the tolerance apart give no centre, and the protein does not fall back to its general centre there,
    since that was not measured on this reaction."""
    optima = tagged_optima_rows([
        ("P00001", "AAA", 9.0, "optimum", 9.0, 9.0, True, "uniprot_comment", "single_source", None),
        ("P00001", "AAA", 7.4, "optimum", 7.4, 7.4, True, PRIMARY_PAPER_ROUTE, "single_source", "R0"),
        ("P00001", "AAA", 8.5, "optimum", 8.5, 8.5, True, PRIMARY_PAPER_ROUTE, "single_source", "R0"),
        # a tag that names no node of the graph is counted, so a mistyped reaction id cannot pass unseen
        ("P00001", "AAA", 6.0, "optimum", 6.0, 6.0, True, PRIMARY_PAPER_ROUTE, "single_source", "R_not_in_the_graph"),
    ])
    reaction_centres = centres_per_reaction_passing_the_bar(optima)
    assert reaction_centres[("P00001", "R0")] is None
    nodes = graph_nodes(["ENSG00000000001", "ENSG00000000001"])
    constants, counts = ionisation_constants_per_node(nodes, centres_passing_the_bar(optima),
                                                      reaction_centres=reaction_centres)
    position = {node_id: index for index, node_id in enumerate(nodes.node_id)}
    assert np.isnan(constants[position["R0"]]).all()
    assert float(np.mean(constants[position["R1"]])) == pytest.approx(9.0)
    assert counts["reaction_tags_naming_no_reaction_node"] == 1


def test_a_primary_paper_read_in_full_is_taken_before_a_database_row():
    assert CENTRE_ROUTE_ORDER[0] == PRIMARY_PAPER_ROUTE == "primary_paper_full_text"
    optima = optima_rows([
        ("P00001", "AAA", 8.0, "optimum", 8.0, 8.0, True, "uniprot_comment", "single_source"),
        ("P00001", "AAA", 6.0, "optimum", 6.0, 6.0, True, PRIMARY_PAPER_ROUTE, "single_source"),
    ])
    assert centres_passing_the_bar(optima) == {"P00001": 6.0}


def test_blvra_takes_a_centre_per_reaction_from_the_papers_the_owner_supplied():
    """The rows behind the owner's rulings of 30 December 2026 on BLVRA (decision 9.205;
    docs/records/2026-12/ph_own_rows_read_2026-12-29.md, sections 8 and 9): the NADH reaction takes 6.5, the midpoint
    of the stated 6.0 to 7.0; the NADPH reaction takes 7.4 ("7.4, Yamaguchi in phosphate") and the Tris measurement
    is kept and not read; BRENDA's 6.7 and 8.7 are the rat enzyme's values; and BLVRB's rows name what they were
    measured on, so neither reaches the two bilirubin reactions."""
    optima = pd.read_csv("configs/curated_enzyme_ph_optima_draft.csv")
    assert "P53004" not in centres_passing_the_bar(optima) and "P30043" not in centres_passing_the_bar(optima)
    assert "P53004" not in proteins_whose_own_rows_disagree(optima)
    reaction_centres = centres_per_reaction_passing_the_bar(optima)
    assert reaction_centres == {("P53004", "MAR04764"): 6.5, ("P53004", "MAR08634"): 7.4,
                                ("P30043", "MAR06511"): 5.0, ("P30043", NO_GRAPH_REACTION): 8.2}
    blvra = optima[optima.uniprot_accession == "P53004"]
    tris = blvra[blvra.assay_buffer == "Tris-HCl"]
    assert len(tris) == 1 and tris.verdict.iloc[0] == "set_aside_by_ruling" and tris.value_ph.iloc[0] == 8.625
    brenda = blvra[(blvra.source_route == "brenda_2026.1_ph_optimum_page") & (blvra.citation_pmid.astype(str) == "20934804")]
    assert sorted(brenda.value_ph) == [6.7, 8.7] and set(brenda.verdict) == {"contradicted"}
    tagged = optima[optima[REACTION_TAG_COLUMN].notna()]
    assert sorted(tagged.uniprot_accession.unique()) == ["P30043", "P53004"], "the only tagged rows so far"


def test_the_curated_table_and_the_release_give_the_counts_the_records_state():
    """The numbers decision 9.200's row and the records carry, on the table as committed and release v0.5's nodes:
    272 proteins carry a centre (270 one for every reaction they catalyse, BLVRA and BLVRB one per reaction they were
    measured on), and 1,877 reactions carry a pair (1,744 with one sourced catalyst, 133 whose catalysts agree),
    while 417 have catalysts that disagree. 282 pass the range bar and decision 9.205 holds back the 10 of them whose
    own rows disagree. Until the per-reaction build of 30 December 2026 the counts were 269 centres and 13 held back,
    BLVRA being the thirteenth; the reaction counts did not move with it, the two bilirubin reactions having one
    sourced catalyst before (BLVRB) and after (BLVRA). Until the owner ruled ACOX1's centre at 8.5 later that day
    they were 270 centres, 12 held back, 1,770 pairs, 1,637 with one sourced catalyst and 416 disagreeing; its range
    row is set aside by that ruling and its 8.5 row is read, which made them 271, 11, 1,876, 1,743 and 417. ARG1's
    range row was set aside the same way on 2 January 2027 and its 9.5 row is read, adding its one reaction.
    History, all of 29 December 2026: the first build counted 286
    centres and 425
    disagreeing reactions; four rows corrected against their primary reads made that 284, 2,053 pairs, 1,920 with one
    sourced catalyst and 423; decision 9.205 made it 267, 1,768, 1,635 and 413 with 17 held back; and the read it owed
    (docs/records/2026-12/ph_own_rows_read_2026-12-29.md) marked eight rows that were another enzyme's or the ends of
    an assayed range, which gave FMO1 and SRD5A2 their centres back and left MDH1 and MDH2 with no qualifying row."""
    from pathlib import Path

    nodes_path = Path("data/releases/v0.5/graph_full/nodes.parquet")
    if not nodes_path.is_file():
        pytest.skip("release v0.5 is not in this checkout")
    optima = pd.read_csv("configs/curated_enzyme_ph_optima_draft.csv")
    centres = centres_passing_the_bar(optima)
    reaction_centres = centres_per_reaction_passing_the_bar(optima)
    assert len(centres) == 270
    assert len(proteins_whose_own_rows_disagree(optima)) == 10
    assert centres["P05089"] == 9.5                                                  # ARG1, by the owner's ruling
    assert centres["Q15067"] == 8.5                                                  # ACOX1, by the owner's ruling
    assert centres["Q01740"] == 8.5 and centres["P31213"] == 5.25                     # FMO1 and SRD5A2, their own rows
    assert "P40925" not in centres and "P40926" not in centres and "P27169" not in centres  # MDH1, MDH2, PON1
    nodes = pd.read_parquet(nodes_path)
    constants, counts = ionisation_constants_per_node(nodes, centres, reaction_centres=reaction_centres)
    assert counts["proteins_with_a_centre_in_the_graph"] == 272
    assert counts["reactions_with_a_centre_measured_on_them"] == 3
    assert counts["reaction_tags_naming_no_reaction_node"] == 0, "every tag names a reaction of release v0.5"
    half = IONISATION_SEPARATION / 2
    position = {node_id: index for index, node_id in enumerate(nodes.node_id)}
    assert constants[position["MAR04764"]] == pytest.approx([6.5 - half, 6.5 + half])   # bilirubin, NADH
    assert constants[position["MAR08634"]] == pytest.approx([7.4 - half, 7.4 + half])   # bilirubin, NADPH
    assert constants[position["MAR06511"]] == pytest.approx([5.0 - half, 5.0 + half])   # BLVRB's flavin reductase
    assert counts["reactions_with_one_sourced_catalyst"] == 1744
    assert counts["reactions_whose_catalysts_agree"] == 133
    assert counts["reactions_whose_catalysts_disagree"] == 417
    assert int((~np.isnan(constants[:, 0])).sum()) == 1877
