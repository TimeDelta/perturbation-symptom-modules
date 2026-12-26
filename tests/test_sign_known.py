"""Checks on graph/sign_known.py, decision 9.98 option (b).

The rule's whole point is the asymmetry: marking an unstated sign as known would put a default into the audit as
though a resource had claimed it. So the tests check each case the ruling names by example, and check that the
function refuses rather than guesses when it cannot tell.
"""

from __future__ import annotations

import pandas as pd
import pytest

from mechanistic_pathway_learning.graph.sign_evidence import DISPUTE_COLUMN
from mechanistic_pathway_learning.graph.sign_known import (
    required_columns_present,
    sign_known_counts,
    sign_known_for_edges,
)


def edges_covering_every_case():
    """One row per case the ruling names, plus the structural and curated rows it leaves known."""
    return pd.DataFrame({
        "relation_type": ["regulates_transcription_of", "regulates_transcription_of", "targets", "targets",
                          "substrate_of", "sequestered_by", "inhibits"],
        "sign": [1.0, -1.0, 1.0, -1.0, 1.0, 0.0, 0.0],
        "evidence_source": [
            "CollecTRI",                                   # a regulation with a stated sign
            "CollecTRI",                                   # a regulation whose two releases disagree (9.72)
            "OmniPath",                                    # a row whose sign a resource states
            "OmniPath",                                    # a row whose sign no resource states
            "Human-GEM",                                   # the relation carries the sign
            "plasma carrier of the drug, decision 9.176",  # a curated carriage row: a known null
            "BRENDA CC BY 4.0 (1 references, EC class)",   # a note of no inhibition: a known null
        ],
        "sign_records": [4, 2, 3, 0, 0, 0, 0],
        DISPUTE_COLUMN: [False, True, False, False, False, False, False],
    })


def test_each_case_the_ruling_names():
    known = sign_known_for_edges(edges_covering_every_case()).tolist()
    assert known == [True, False, True, False, True, True, True], (
        "expected: stated regulation known; disputed releases unknown; stated OmniPath row known; unstated OmniPath "
        "row unknown; structural, carriage and BRENDA rows known")


def test_a_curated_null_is_known_and_not_mistaken_for_an_absence():
    """The ruling's words: the curated carriage rows and a BRENDA note of no inhibition are a known null. They carry
    no sign records, which is exactly what would make an OmniPath row unknown, so the source has to decide it."""
    edges = edges_covering_every_case()
    carriage_and_brenda = edges.index[-2:]
    assert (edges.loc[carriage_and_brenda, "sign_records"] == 0).all()
    assert sign_known_for_edges(edges)[carriage_and_brenda].all()


def test_a_disputed_regulation_is_unknown_however_many_records_it_has():
    edges = edges_covering_every_case()
    edges.loc[1, "sign_records"] = 99
    assert not sign_known_for_edges(edges)[1], "a consensus between releases that disagree is not a statement"


def test_the_function_refuses_a_table_it_cannot_tell_from():
    edges = edges_covering_every_case().drop(columns=["sign_records"])
    assert not required_columns_present(edges)
    with pytest.raises(ValueError) as refusal:
        sign_known_for_edges(edges)
    assert "sign_records" in str(refusal.value)
    assert required_columns_present(edges_covering_every_case())


def test_the_audit_line_accounts_for_every_edge():
    counts = sign_known_counts(edges_covering_every_case())
    assert counts["edges"] == 7
    assert counts["sign_known"] + counts["sign_unknown"] == counts["edges"]
    assert counts["unknown_because_no_resource_states_it"] == 1
    assert counts["unknown_because_the_releases_disagree"] == 1
    assert counts["sign_unknown"] == 2


def test_a_resource_prefix_is_matched_on_the_source_and_not_anywhere_in_it():
    """A curated row whose text happens to mention OmniPath keeps its curated status."""
    edges = edges_covering_every_case()
    edges.loc[5, "evidence_source"] = "plasma carrier of the drug, decision 9.176 (checked against OmniPath)"
    assert sign_known_for_edges(edges)[5]
