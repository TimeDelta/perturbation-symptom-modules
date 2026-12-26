"""Whether an edge's sign is known, decision 9.98 option (b).

The owner, 14 December 2026: "9.98 suggestion accepted", on the recommendation of
`docs/drafts/bio_decision_recommendations_2026-12-14.md` section 4 - option (b), a column beside `sign` recording
whether the sign is known, **filled from each edge's source and not curated by hand**, so that option (b) adds no
curation queue.

What the ruling distinguishes. Not "is the sign positive or negative" but "does anything state it". Row 9.98 names
both kinds by example and by count:

> the 27 curated carriage edges and the plasma binders are the no-effect kind, while 9.70's default-signed labels
> and 9.72's 3,795 regulation edges whose two CollecTRI releases disagree are the unknown kind

So the **known null**: a curated carriage row, a plasma binder, a BRENDA note of no inhibition. Their zero is a
finding, not an absence. And the **unknown**, in three ways:

- a signalling row whose sign no resource states (`sign_basis` unsigned or not found, or no `sign_records`): the
  stored sign is not a claim;
- **a regulation whose sign CollecTRI assigned by default rather than from a paper** (9.70). This is the case the
  record count alone cannot see: Mueller-Dott et al. 2023 assigned an activating mode by default to 21,730
  TF-gene interactions, and such a regulation can still carry cited PubMed ids, so a rule reading `sign_records`
  alone calls it known. `sign_basis` is what tells them apart, and the project's own
  `sign_evidence.sign_is_evidenced` already adds exactly this test for regulations;
- a regulation whose two CollecTRI releases disagree (9.72, `sign_disputed`): the stored sign is OmniPath's
  consensus between them rather than a statement.

Everything else is known: a relation that carries its sign by construction (a substrate, a catalysis, a
membership) states it in the relation, and a curated row states it in the curation.

**Every input column is required, and the function refuses rather than guessing.** The two failure modes are not
symmetric: marking an unstated sign as known would put a default into the audit as though a resource had claimed
it, which is the thing option (b) exists to prevent. A graph built without the OmniPath and CollecTRI evidences
downloads therefore gets no column at all, and so does one whose edges carry no `evidence_source`.
"""

from __future__ import annotations

import pandas as pd

from mechanistic_pathway_learning.graph.sign_evidence import (
    BASIS_NOT_FOUND,
    BASIS_UNSIGNED,
    DISPUTE_COLUMN,
    SIGN_DECISION_FROM_A_PAPER,
)

SIGN_KNOWN_COLUMN = "sign_known"
SIGN_RECORD_COUNT_COLUMN = "sign_records"
SIGN_BASIS_COLUMN = "sign_basis"
EVIDENCE_SOURCE_COLUMN = "evidence_source"
REQUIRED_COLUMNS = (SIGN_RECORD_COUNT_COLUMN, SIGN_BASIS_COLUMN, DISPUTE_COLUMN, EVIDENCE_SOURCE_COLUMN)
# the resource whose rows are regulations: CollecTRI states for each how its sign was decided, and a default is not
# a statement (9.70). OmniPath's rows are signalling, where the basis names the resources behind each sign.
REGULATION_RESOURCE = "CollecTRI"
SIGNALLING_RESOURCE = "OmniPath"
RESOURCES_WHOSE_SIGN_MAY_BE_UNSTATED = (SIGNALLING_RESOURCE, REGULATION_RESOURCE)
BASES_THAT_STATE_NOTHING = (BASIS_UNSIGNED, BASIS_NOT_FOUND, "no reference", "")


def required_columns_present(edges: pd.DataFrame) -> bool:
    """Whether the edges table carries what the rule needs. The loader asks before filling the column."""
    return all(column in edges.columns for column in REQUIRED_COLUMNS)


def _parts(edges: pd.DataFrame):
    missing = [column for column in REQUIRED_COLUMNS if column not in edges.columns]
    if missing:
        raise ValueError(
            f"the edges table carries no {missing[0]}, so whether a sign is stated cannot be told from it; build "
            "the graph with the OmniPath and CollecTRI evidences downloads (graph/sign_evidence.py) or leave the "
            "column off, rather than marking an unstated sign as known")
    evidence_source = edges[EVIDENCE_SOURCE_COLUMN].fillna("").astype(str)
    basis = edges[SIGN_BASIS_COLUMN].fillna("").astype(str)
    return (
        evidence_source.str.startswith(RESOURCES_WHOSE_SIGN_MAY_BE_UNSTATED),
        evidence_source.str.startswith(REGULATION_RESOURCE),
        basis,
        pd.to_numeric(edges[SIGN_RECORD_COUNT_COLUMN], errors="coerce").fillna(0.0),
        edges[DISPUTE_COLUMN].fillna(False).astype(bool),
    )


def _reasons_unknown(edges: pd.DataFrame) -> dict:
    may_be_unstated, is_regulation, basis, record_count, disputed = _parts(edges)
    states_nothing = basis.isin(BASES_THAT_STATE_NOTHING) | (record_count <= 0)
    from_a_paper = basis.str.split("+").map(lambda decisions: SIGN_DECISION_FROM_A_PAPER in decisions)
    return {
        "no_resource_states_it": may_be_unstated & states_nothing & ~disputed,
        # 9.70: CollecTRI assigned the sign by default, not from a paper, so it is not a claim however many
        # PubMed ids the pair carries
        "a_default_and_not_a_paper": is_regulation & ~states_nothing & ~from_a_paper & ~disputed,
        "the_releases_disagree": disputed,
    }


def sign_known_for_edges(edges: pd.DataFrame) -> pd.Series:
    """[len(edges)] bool: whether each edge's sign is stated by something, per 9.98 option (b)."""
    unknown = pd.Series(False, index=edges.index)
    for reason in _reasons_unknown(edges).values():
        unknown = unknown | reason
    return ~unknown


def sign_known_counts(edges: pd.DataFrame) -> dict:
    """The audit's line: how many edges carry a stated sign, and which of the three reasons left the rest out."""
    reasons = _reasons_unknown(edges)
    known = sign_known_for_edges(edges)
    counts = {"edges": int(len(edges)), "sign_known": int(known.sum()), "sign_unknown": int((~known).sum())}
    counts.update({f"unknown_because_{name}": int(reason.sum()) for name, reason in reasons.items()})
    return counts
