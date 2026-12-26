"""Whether an edge's sign is known, decision 9.98 option (b).

The owner, 14 December 2026: "9.98 suggestion accepted", on the recommendation of
`docs/drafts/bio_decision_recommendations_2026-12-14.md` section 4 - option (b), a column beside `sign` recording
whether the sign is known, **filled from each edge's source and not curated by hand**, so that option (b) adds no
curation queue.

What the ruling distinguishes. Not "is the sign positive or negative" but "does anything state it":

- a curated carriage row, and a BRENDA note of no inhibition, are a **known null**: the sign is zero and that zero
  is a finding, not an absence;
- an OmniPath row **whose sign no resource states** is unknown: the stored sign may be a default rather than a
  claim, and `graph/sign_evidence.py` is what tells the two apart (`sign_records`, the count of records behind the
  stored sign);
- a regulation whose two CollecTRI releases disagree is unknown (decision 9.72, `sign_disputed`): the graph stores
  OmniPath's consensus between releases that state opposite signs, so the stored sign is a resolution and not a
  statement.

Everything else is known: a relation that carries its sign by construction (a substrate, a catalysis, a membership)
states it in the relation itself, and a curated row states it in the curation.

**The sign-evidence columns are required, not optional.** `sign_known_for_edges` refuses an edges table that does
not carry them rather than guessing, because the two failure modes are not symmetric: marking an unstated sign as
known would put a default into the audit as though a resource had claimed it, which is exactly what option (b)
exists to prevent. A graph built without the OmniPath and CollecTRI evidences downloads therefore gets no column
at all, and the loader says so, rather than a column of defaults.
"""

from __future__ import annotations

import pandas as pd

from mechanistic_pathway_learning.graph.sign_evidence import DISPUTE_COLUMN

SIGN_KNOWN_COLUMN = "sign_known"
SIGN_RECORD_COUNT_COLUMN = "sign_records"
# the resources whose rows can carry a sign nothing states; every other evidence_source states its sign or carries
# it in the relation (Human-GEM's stoichiometry, Reactome's membership, a curated row's decision, a BRENDA note)
RESOURCES_WHOSE_SIGN_MAY_BE_UNSTATED = ("OmniPath", "CollecTRI")


def required_columns_present(edges: pd.DataFrame) -> bool:
    """Whether the edges table carries what the rule needs. The loader asks before filling the column."""
    return SIGN_RECORD_COUNT_COLUMN in edges.columns and DISPUTE_COLUMN in edges.columns


def sign_known_for_edges(edges: pd.DataFrame) -> pd.Series:
    """[len(edges)] bool: whether each edge's sign is stated by something, per 9.98 option (b).

    Raises when the sign-evidence columns are missing, for the reason the module docstring gives.
    """
    missing = [column for column in (SIGN_RECORD_COUNT_COLUMN, DISPUTE_COLUMN) if column not in edges.columns]
    if missing:
        raise ValueError(
            f"the edges table carries no {missing[0]}, so whether a sign is stated cannot be told from it; build the "
            "graph with the OmniPath and CollecTRI evidences downloads (graph/sign_evidence.py) or leave the column "
            "off, rather than marking an unstated sign as known")
    evidence_source = edges["evidence_source"].fillna("").astype(str) if "evidence_source" in edges.columns \
        else pd.Series([""] * len(edges), index=edges.index)
    may_be_unstated = evidence_source.str.startswith(RESOURCES_WHOSE_SIGN_MAY_BE_UNSTATED)
    record_count = pd.to_numeric(edges[SIGN_RECORD_COUNT_COLUMN], errors="coerce").fillna(0.0)
    disputed = edges[DISPUTE_COLUMN].fillna(False).astype(bool)
    nothing_states_it = may_be_unstated & (record_count <= 0)
    return ~(nothing_states_it | disputed)


def sign_known_counts(edges: pd.DataFrame) -> dict:
    """The audit's line: how many edges carry a stated sign, and why the rest do not."""
    known = sign_known_for_edges(edges)
    evidence_source = edges["evidence_source"].fillna("").astype(str) if "evidence_source" in edges.columns \
        else pd.Series([""] * len(edges), index=edges.index)
    may_be_unstated = evidence_source.str.startswith(RESOURCES_WHOSE_SIGN_MAY_BE_UNSTATED)
    record_count = pd.to_numeric(edges[SIGN_RECORD_COUNT_COLUMN], errors="coerce").fillna(0.0)
    disputed = edges[DISPUTE_COLUMN].fillna(False).astype(bool)
    return {
        "edges": int(len(edges)),
        "sign_known": int(known.sum()),
        "sign_unknown": int((~known).sum()),
        "unknown_because_no_resource_states_it": int((may_be_unstated & (record_count <= 0) & ~disputed).sum()),
        "unknown_because_the_releases_disagree": int(disputed.sum()),
    }
