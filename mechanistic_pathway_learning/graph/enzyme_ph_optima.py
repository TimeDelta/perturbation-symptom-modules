"""Per-enzyme pH-activity constants, from the curated optima to the pair each graph node carries.

Decision 9.135 ruled on 6 December 2026 that centring every enzyme's pH-activity curve on its compartment's resting
pH is a defect to repair: an enzyme with a sourced curve takes its own optimum, and one with none keeps the
compartment's resting pH with ruling S3a's learned width. Decision 9.200 ruled on 29 December 2026 what the curve is:
two ionisation constants rather than a centre and a width (the owner: "Rule it in, check profiles beside it"), the
form `two_ionisation_ph_weight` in models/linear_response_encoder.py computes.

**Where the constants come from**, ruled by the owner on 29 December 2026 after the profile check beside the build:
a common separation around the sourced optimum rather than the edges of a stated range ("i lean towards A (common
separation)"), because the check could not separate the two readings - the edges were closer on 8 of 14 limbs, 6 of
12 on tier 3 alone, and what moved the count afterwards was circular (sections 10 to 12 of
docs/records/2026-12/ph_profile_check_2026-12-29.md).

**Which centres qualify**, ruled the same day on the question "Which centres are well enough derived to carry a bell?":
a single stated value, or the midpoint of a stated range up to 1.0 pH units wide. That is 282 of the 322 proteins with
a usable optimum claim; the 40 whose centre is the midpoint of a wider range keep the Gaussian, as does every protein
with no sourced optimum at all. Of the 282, 269 carry a centre: 13 are held back by decision 9.205 (below). (The
counts were 284 of 324 until the read of 29 December 2026 below marked MDH1's and MDH2's rows.) The
audit behind the bar is section 14 of
docs/records/2026-12/curated_enzyme_ph_optima_2026-12-28.md: of the 326 it counted, 117 are confirmed against the
paper behind them, 111 are midpoints rather than measured maxima, and 119 rest on a database sentence not checked
against its source. The owner's condition was "only if the derived optima are well derived"; the bar is what came of
it. **The bar reads the table's verdicts, so a primary read has to reach the table to count.** The build of 29
December 2026 took 286 of 326, because four rows the primary reads of 28 December had contradicted still carried
`single_source`; they were corrected the same day (section 15 of that record): ENPP6's centre is 9.0 from BRENDA's
row and not UniProt's slip of 8.0, GBA2's is 5.8 and not the lower end of its paper's range, and FPGT (the pig
enzyme's value) and PPT1 (one of two pH values compared) have no human optimum and carry no pair.

**A protein's centre is one row's value, and a protein whose own rows disagree carries none** (decision 9.205, the
owner, 29 December 2026, choosing "No pair, then read the 18 on Fable"). The centre is the first row of the protein's
best route. Where other rows of that route pass the same bar and one of them states a value more than 0.1 pH units
away, the protein carries no pair and keeps the Gaussian, as a reaction whose catalysts disagree does (below), until a
Fable pass has read which reaction each row was measured on. When the rule was built, 19 of 284 had more than one
such row and 17 of them disagreed. The card put to the owner counted 18 of 20: that count took in rows whose own
range is wider than the bar, which added SLC7A2, whose second row is a range of 7.0 to 8.5 from the same paper that
contains its stated 7.5. SLC7A2 does not disagree with itself and keeps its centre.

**The read was made the same day** (docs/records/2026-12/ph_own_rows_read_2026-12-29.md) and found eight rows wrong
on their face, which are marked `contradicted`: FMO1's 9.5 is FMO2's and SRD5A2's 6.9 and 6.0-8.5 are SRD5A3's and
SRD5A1's (rows of other isoenzymes filed under a shared EC number), one of PON1's 10.5 rows is a bacterial enzyme's,
and MDH1's and MDH2's 6.5 and 9.0 are the two ends of the range a paper assayed, on the pig enzymes. So FMO1 (8.5)
and SRD5A2 (5.25) agree with themselves and carry a centre again, and MDH1 and MDH2 have no qualifying row. Of the
282 proteins that pass the bar, 16 have more than one such row and 13 still disagree, 9 by more than 0.5 pH units and
6 by more than 1.0 (PON1, MPST, TPP1, BLVRA, CTSD, ACSL5). The read sorts the 13 by cause, and none of them can be
settled by correcting a row: CHSY3, BLVRA and TPP1 have one optimum per activity, ACSL5 and ACOX1 per splice variant,
MPST, CP, GMPR2 and ALDH2 are one reaction measured two ways or not yet read, CTSD and PON1 hold a value for a
reaction the graph does not have, and ARG1 and LRAT fail only the tolerance. Each waits for the owner's ruling.

**Why the pair lands on reaction nodes and not on protein nodes.** The pH weight multiplies a node's throughput, and
it reaches only nodes that sit in one compartment (graph/compartment_ph.py). Protein nodes carry no compartment in
the graph (`compartment` is null on all 12,718 of them in release v0.5), so a pair placed there would never be read;
the reactions a protein catalyses do carry one. So an enzyme's constants go on the reactions its gene appears in,
which is also where the physiology puts them: the curve is a property of catalysis.

**A reaction with more than one sourced catalyst takes a pair only when they agree**, to within the 0.1 pH units the
sources state values in. Isozymes in parallel would physiologically be governed by the most tolerant of them and
subunits of a complex by the least, but neither combination is itself a curve of this form, and inventing a pair from
two disagreeing ones would be a number no source states. On release v0.5's 7,739 reactions that carry a gene rule,
1,637 have exactly one sourced catalyst and 133 have several that agree, so 1,770 carry a pair; 416 have catalysts
that disagree and keep the Gaussian with their disagreement counted. (Before decision 9.205 took the centre from 17
proteins the three counts were 1,920, 2,053 and 423; 295 reactions lost a pair with it and 10 gained one, their
remaining sourced catalysts no longer being contradicted. With the centre back on FMO1 and SRD5A2 five reactions
gained a pair and three lost one, the three that FMO1 shares with FMO2, whose 9.5 disagrees with its 8.5; the counts
before that were 1,635, 1,768 and 413.) "One sourced catalyst" counts the sourced genes
of the rule and not the genes: a rule naming five isozymes of which one has a curated optimum takes that one's pair.

**Carrying a pair is not being weighed.** The encoder reads a pair only on a node in a single governed compartment,
so 1,030 of the 1,770 are weighed; the other 740 span compartments (690 of them cytosol and extracellular space, the
transport reactions) and take a weight of 1, as they did before.
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

# The separation of the two constants, in pH units, fixed and not learned (decision 9.200, and 9.191's removal of the
# graph's learnable parameters). 2.28 is the separation whose full width at half maximum matches the Gaussian width w
# of 1.5 that ruling S3a seeds, which section 5.4 of docs/records/2026-12/ph_plateau_question_2026-12-28.md rests on
# 1,386 BRENDA pH_Range rows over 475 EC numbers (median w 1.60, tenth and ninetieth percentiles 0.97 and 2.70) in
# place of the 71 rows behind S3a. It is a class default and not any protein's own width.
IONISATION_SEPARATION = 2.28
# The widest stated range whose midpoint may be taken as a centre (the owner, 29 December 2026). A range of 1.0 or
# less puts its midpoint within half a unit of either end; wider than that the midpoint is a construct, as the 4.2
# unit range of AASDHPPT shows, whose paper calls the optimum "very broad".
WIDEST_RANGE_FOR_A_CENTRE = 1.0
# How close two sourced catalysts of one reaction must be to count as agreeing: the resolution the sources state
# values in, one decimal place.
AGREEMENT_TOLERANCE = 0.1
ENSEMBL_GENE_PATTERN = re.compile(r"ENSG\d+")
# the routes of configs/curated_enzyme_ph_optima_draft.csv, in the order a centre is taken from them: a UniProt
# pH-dependence comment before a BRENDA pH_Optimum page, as section 11 of the curation record reads them. EpHod's
# table is excluded there and here, being BRENDA's own 2022 rows at one remove.
CENTRE_ROUTE_ORDER = ("uniprot_comment", "brenda_2026.1_ph_optimum_page")


def qualifying_rows_of_the_route_taken(optima: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """UniProt accession -> the rows of its best route, in the table's order, each with its range `width`.

    `optima` is configs/curated_enzyme_ph_optima_draft.csv. A row counts when it is human, states an optimum (not an
    assay pH), carries the verdict `curated` or `single_source` and comes from one of CENTRE_ROUTE_ORDER; a protein's
    best route is the first of CENTRE_ROUTE_ORDER that holds such a row for it.
    """
    human = optima[(optima.organism_is_human == True) & (optima.value_kind == "optimum")  # noqa: E712 - pandas mask
                   & optima.verdict.isin(["curated", "single_source"])
                   & optima.source_route.isin(CENTRE_ROUTE_ORDER)]
    rows_by_accession: dict[str, pd.DataFrame] = {}
    for accession, rows in human.groupby("uniprot_accession"):
        best_route = next(route for route in CENTRE_ROUTE_ORDER if (rows.source_route == route).any())
        of_route = rows[rows.source_route == best_route]
        # ENPP6 carries UniProt's own "Optimum pH is 8.5-7.5.", written with its ends the wrong way round, so the
        # width is taken as a distance and not a difference (section 14 of the curation record)
        width = (of_route.range_high.astype(float) - of_route.range_low.astype(float)).abs().fillna(0.0)
        rows_by_accession[str(accession)] = of_route.assign(width=width)
    return rows_by_accession


def proteins_whose_own_rows_disagree(optima: pd.DataFrame) -> dict[str, list[float]]:
    """UniProt accession -> the stated values of its qualifying rows, where they differ by more than the tolerance.

    The proteins decision 9.205 takes the pair from (the owner, 29 December 2026, choosing "No pair, then read the 18
    on Fable"): the first row of the route passes the bar, and another row of the same route that passes it states a
    value more than AGREEMENT_TOLERANCE away. Which row belongs to which reaction is not known until that read.
    """
    disagreeing: dict[str, list[float]] = {}
    for accession, rows in qualifying_rows_of_the_route_taken(optima).items():
        if float(rows.width.iloc[0]) > WIDEST_RANGE_FOR_A_CENTRE:
            continue
        values = [float(value) for value in rows.value_ph[rows.width <= WIDEST_RANGE_FOR_A_CENTRE]]
        if max(values) - min(values) > AGREEMENT_TOLERANCE:
            disagreeing[accession] = values
    return disagreeing


def centres_passing_the_bar(optima: pd.DataFrame) -> dict[str, float]:
    """UniProt accession -> the pH its curve is centred on, for the proteins whose centre qualifies.

    A protein qualifies when the first row of its best route (qualifying_rows_of_the_route_taken) states a single pH
    or a range no wider than WIDEST_RANGE_FOR_A_CENTRE, and no other row of that route passing the same bar states a
    value more than AGREEMENT_TOLERANCE away (proteins_whose_own_rows_disagree, decision 9.205). The stated value in
    that table is already the midpoint where the source gives a range.
    """
    disagreeing = proteins_whose_own_rows_disagree(optima)
    centres: dict[str, float] = {}
    for accession, rows in qualifying_rows_of_the_route_taken(optima).items():
        if float(rows.width.iloc[0]) <= WIDEST_RANGE_FOR_A_CENTRE and accession not in disagreeing:
            centres[accession] = float(rows.value_ph.iloc[0])
    return centres


def ensembl_gene_of_accession(nodes: pd.DataFrame) -> dict[str, str]:
    """UniProt accession -> the Ensembl gene id the reaction rules name it by.

    Protein nodes carry the accession and the gene symbol, gene nodes the symbol and the Ensembl id, and a reaction's
    `gene_reaction_rule` names Ensembl ids, so the symbol is what joins them.
    """
    genes = nodes[nodes.node_type == "gene"]
    ensembl_of_symbol = {str(symbol): str(identifier) for symbol, identifier
                         in zip(genes.gene_symbol, genes.ensembl_gene_id)
                         if isinstance(symbol, str) and isinstance(identifier, str)}
    proteins = nodes[nodes.node_type == "protein"]
    resolved: dict[str, str] = {}
    for accession, symbol in zip(proteins.uniprot_entry, proteins.gene_symbol):
        identifier = ensembl_of_symbol.get(str(symbol))
        if isinstance(accession, str) and identifier is not None:
            resolved[str(accession)] = identifier
    return resolved


def ionisation_constants_per_node(nodes: pd.DataFrame, centres: dict[str, float],
                                  separation: float = IONISATION_SEPARATION) -> tuple[np.ndarray, dict[str, int]]:
    """[N, 2] the two constants of every node, not-a-number on both where none is sourced, and a count of each case.

    A reaction takes `centre - separation / 2` and `centre + separation / 2` from its sourced catalyst, or from
    several that agree to within AGREEMENT_TOLERANCE. Every other node, reactions whose sourced catalysts disagree
    included, takes not-a-number and so keeps the per-compartment Gaussian of ruling S3a.
    """
    ensembl_of_accession = ensembl_gene_of_accession(nodes)
    centres_by_gene: dict[str, list[float]] = {}
    for accession, centre in centres.items():
        identifier = ensembl_of_accession.get(accession)
        if identifier is not None:
            centres_by_gene.setdefault(identifier, []).append(float(centre))
    constants = np.full((len(nodes), 2), np.nan, dtype=np.float64)
    counts = {"reactions_with_one_sourced_catalyst": 0, "reactions_whose_catalysts_agree": 0,
              "reactions_whose_catalysts_disagree": 0, "proteins_with_a_centre_in_the_graph": 0}
    counts["proteins_with_a_centre_in_the_graph"] = sum(1 for accession in centres if accession in ensembl_of_accession)
    rules = nodes["gene_reaction_rule"] if "gene_reaction_rule" in nodes.columns else None
    if rules is None:
        return constants, counts
    for position, (node_type, rule) in enumerate(zip(nodes.node_type, rules)):
        if node_type != "reaction" or not isinstance(rule, str) or not rule.strip():
            continue
        sourced = [centre for identifier in set(ENSEMBL_GENE_PATTERN.findall(rule))
                   for centre in centres_by_gene.get(identifier, [])]
        if not sourced:
            continue
        if len(sourced) == 1:
            counts["reactions_with_one_sourced_catalyst"] += 1
        elif max(sourced) - min(sourced) <= AGREEMENT_TOLERANCE:
            counts["reactions_whose_catalysts_agree"] += 1
        else:
            counts["reactions_whose_catalysts_disagree"] += 1
            continue
        centre = float(np.mean(sourced))  # equal to the single value, or to within AGREEMENT_TOLERANCE of each
        constants[position] = (centre - separation / 2.0, centre + separation / 2.0)
    return constants, counts
