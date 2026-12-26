"""Checks on graph/sign_known.py, decision 9.98 option (b).

Row 9.98 names both kinds by example: "the 27 curated carriage edges and the plasma binders are the no-effect
kind, while 9.70's default-signed labels and 9.72's 3,795 regulation edges whose two CollecTRI releases disagree
are the unknown kind". The fixture carries one row per case, including the default-signed regulation that a rule
reading the record count alone calls known - that case is why this module reads sign_basis.
"""

from __future__ import annotations

import pandas as pd
import pytest

from mechanistic_pathway_learning.graph.sign_evidence import BASIS_NOT_FOUND, BASIS_UNSIGNED, DISPUTE_COLUMN
from mechanistic_pathway_learning.graph.sign_known import (
    REQUIRED_COLUMNS,
    required_columns_present,
    sign_known_counts,
    sign_known_for_edges,
)

CASES = [
    # (label, evidence_source, sign_basis, sign_records, disputed, expected known)
    ("a regulation whose sign came from a paper", "CollecTRI", "PMID", 4, False, True),
    ("a regulation signed by default (9.70)", "CollecTRI", "default activation", 3, False, False),
    ("a regulation signed by default but also papered", "CollecTRI", "PMID+default activation", 2, False, True),
    ("a regulation whose releases disagree (9.72)", "CollecTRI", "PMID", 9, True, False),
    ("a signalling row a resource states", "OmniPath", "references", 3, False, True),
    ("a signalling row no resource states", "OmniPath", "no reference", 0, False, False),
    ("a signalling row carrying no sign at all", "OmniPath", BASIS_UNSIGNED, 0, False, False),
    ("a signalling row the downloads do not hold", "OmniPath", BASIS_NOT_FOUND, 0, False, False),
    ("a structural relation", "Human-GEM", "", 0, False, True),
    ("a curated carriage row: a known null", "plasma carrier of the drug, decision 9.176", "", 0, False, True),
    ("a BRENDA note of no inhibition: a known null", "BRENDA CC BY 4.0 (1 references, EC class)", "", 0, False, True),
]


def edges_covering_every_case():
    return pd.DataFrame({
        "evidence_source": [case[1] for case in CASES],
        "sign_basis": [case[2] for case in CASES],
        "sign_records": [case[3] for case in CASES],
        DISPUTE_COLUMN: [case[4] for case in CASES],
    })


def test_each_case_the_ruling_names():
    known = sign_known_for_edges(edges_covering_every_case()).tolist()
    expected = [case[5] for case in CASES]
    wrong = [CASES[position][0] for position, (got, want) in enumerate(zip(known, expected)) if got != want]
    assert not wrong, f"wrong for: {wrong}"


def test_a_default_signed_regulation_is_unknown_however_many_records_it_carries():
    """9.70's default-signed labels are the unknown kind. Mueller-Dott et al. 2023 assigned an activating mode by
    default to 21,730 TF-gene interactions, and such a regulation can still carry cited PubMed ids, so a rule
    reading sign_records alone would call it known. This is the case sign_basis exists to catch."""
    edges = edges_covering_every_case()
    default_signed = 1
    assert edges.loc[default_signed, "sign_records"] > 0, "the fixture must carry records, or the test is vacuous"
    assert not sign_known_for_edges(edges)[default_signed]
    # and with a paper behind it as well, the same row is known
    papered = edges.copy()
    papered.loc[default_signed, "sign_basis"] = "PMID+default activation"
    assert sign_known_for_edges(papered)[default_signed]


def test_a_curated_null_is_known_and_not_mistaken_for_an_absence():
    """The curated carriage rows and a BRENDA note of no inhibition carry no sign records and no basis, which is
    exactly what makes a signalling row unknown, so the source has to decide it."""
    edges = edges_covering_every_case()
    curated = edges.index[-2:]
    assert (edges.loc[curated, "sign_records"] == 0).all() and (edges.loc[curated, "sign_basis"] == "").all()
    assert sign_known_for_edges(edges)[curated].all()


def test_a_disputed_regulation_is_unknown_however_well_evidenced():
    edges = edges_covering_every_case()
    edges.loc[3, "sign_records"] = 99
    assert not sign_known_for_edges(edges)[3], "a consensus between releases that disagree is not a statement"


def test_the_collectri_prefix_is_load_bearing():
    """Dropping CollecTRI from the resources would let a default-signed regulation read known."""
    edges = edges_covering_every_case()
    renamed = edges.copy()
    renamed.loc[1, "evidence_source"] = "SomeOtherResource"
    assert sign_known_for_edges(renamed)[1], "the rule must key the default test on the regulation resource"
    assert not sign_known_for_edges(edges)[1]


def test_the_function_refuses_a_table_it_cannot_tell_from():
    for column in REQUIRED_COLUMNS:
        edges = edges_covering_every_case().drop(columns=[column])
        assert not required_columns_present(edges)
        with pytest.raises(ValueError) as refusal:
            sign_known_for_edges(edges)
        assert column in str(refusal.value)
    assert required_columns_present(edges_covering_every_case())


def test_the_audit_line_accounts_for_every_edge_and_names_all_three_reasons():
    counts = sign_known_counts(edges_covering_every_case())
    assert counts["edges"] == len(CASES)
    assert counts["sign_known"] + counts["sign_unknown"] == counts["edges"]
    assert counts["unknown_because_no_resource_states_it"] == 3
    assert counts["unknown_because_a_default_and_not_a_paper"] == 1
    assert counts["unknown_because_the_releases_disagree"] == 1
    # the three reasons are disjoint, so they account for the unknown edges exactly once each
    assert (counts["unknown_because_no_resource_states_it"] + counts["unknown_because_a_default_and_not_a_paper"]
            + counts["unknown_because_the_releases_disagree"]) == counts["sign_unknown"]


def test_a_resource_prefix_is_matched_at_the_start_and_not_anywhere_in_the_source():
    edges = edges_covering_every_case()
    edges.loc[9, "evidence_source"] = "plasma carrier of the drug, decision 9.176 (checked against OmniPath)"
    assert sign_known_for_edges(edges)[9]
