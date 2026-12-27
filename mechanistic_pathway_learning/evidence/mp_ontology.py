"""The MP ontology walk shared by every source that reads mouse phenotype terms through a crosswalk.

Why this is its own module, from 27 December 2026. The walk was written for MGI
(`mgi_mouse_phenotypes.py`) and `cross_species_reports.py` already reused it unchanged for RGD-rat. Decision
9.93's "Apply it" of 25 December 2026 gave it to IMPC as well, and IMPC could not import it from MGI: MGI imports
`CrosswalkRow`, `VALIDITY_RUBRIC` and `VALIDITY_READ_BY_DEFAULT` from `impc_knockout_phenotypes`, so a reverse
import is a cycle. The helpers therefore live here. MGI and IMPC import them from this module; MGI also re-exports
them under their old names, which is how `cross_species_reports.py` still reaches the walk for RGD-rat without
being changed. All three therefore run this one implementation, and a fix here reaches all three.

The walk takes no row type of its own. `crosswalk_term_map` reads three attributes and nothing else, so
`CrosswalkRowWithTerms` states them as a Protocol rather than importing a dataclass, which is what keeps this
module free of the cycle.
"""

import csv
from collections import defaultdict
from pathlib import Path
from typing import Protocol, Sequence


DEFAULT_DESCENDANT_EXCLUSIONS_PATH = Path("configs/mgi_mp_descendant_exclusions.csv")


class CrosswalkRowWithTerms(Protocol):
    """What `crosswalk_term_map` needs of a crosswalk row: its MP terms, the symptom they stand for, and the
    validity of that reading. `impc_knockout_phenotypes.CrosswalkRow` satisfies it, and so does any other row
    carrying the three."""

    mp_term_ids: Sequence[str]  # a tuple on CrosswalkRow, so the Protocol takes any sequence
    symptom: str
    validity: str


def read_mp_ontology(path: Path) -> tuple[dict[str, str], dict[str, set[str]]]:
    """MP term id -> name, and term id -> its direct is_a children, from an OBO file; obsolete terms are left out."""
    names: dict[str, str] = {}
    parents: dict[str, set[str]] = defaultdict(set)
    obsolete: set[str] = set()
    current = None
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line.startswith("["):
                current = None
            elif line.startswith("id: MP:"):
                current = line[4:].strip()
            elif current and line.startswith("name: "):
                names[current] = line[6:].strip()
            elif current and line.startswith("is_a: "):
                parents[current].add(line[6:].split("!")[0].strip())
            elif current and line.strip() == "is_obsolete: true":
                obsolete.add(current)
    children: dict[str, set[str]] = defaultdict(set)
    for child, parent_set in parents.items():
        if child in obsolete:
            continue
        for parent in parent_set:
            children[parent].add(child)
    return {term: name for term, name in names.items() if term not in obsolete}, children


def descendants(term: str, children: dict[str, set[str]]) -> set[str]:
    """The term and every term below it by is_a."""
    found, stack = {term}, [term]
    while stack:
        for child in children.get(stack.pop(), ()):
            if child not in found:
                found.add(child)
                stack.append(child)
    return found


def read_descendant_exclusions(path: Path = DEFAULT_DESCENDANT_EXCLUSIONS_PATH) -> dict[str, str]:
    """MP term id -> why it is not read through its ancestor's crosswalk row."""
    with open(path, newline="", encoding="utf-8") as handle:
        return {row["mp_term_id"].strip(): row["reason"] for row in csv.DictReader(handle)}


def crosswalk_term_map(crosswalk: list[CrosswalkRowWithTerms], validities: tuple[str, ...], children: dict[str, set[str]], exclusions: dict[str, str]
                       ) -> tuple[dict[str, list[tuple[CrosswalkRowWithTerms, str]]], dict[str, set[str]]]:
    """(term -> [(crosswalk row, the crosswalk term it was reached from)] for the rows read, symptom -> every term of the
    symptom over all rows, which blocks an absence). A listed exclusion is not reached through a descendant walk, and
    nothing below it is either."""
    def walk(term: str) -> set[str]:
        found, stack = {term}, [term]
        while stack:
            for child in children.get(stack.pop(), ()):
                if child not in found and child not in exclusions:
                    found.add(child)
                    stack.append(child)
        return found

    term_map: dict[str, list[tuple[CrosswalkRowWithTerms, str]]] = defaultdict(list)
    terms_of_symptom: dict[str, set[str]] = defaultdict(set)
    for row in crosswalk:
        # One row contributes each term it reaches once. A row listing both a term and an ancestor of that term
        # reaches it twice, and until 27 December 2026 that wrote the same report twice under one report_id, which
        # decision 7 of docs/evidence_reports_spec.md pins as unique: the fine crosswalk's anxiety rows list
        # MP:0001363 with its child MP:0002797 and MP:0001364 with MP:0020870, so every thigmotaxis annotation was
        # counted twice (MGI-literature wrote 2,075 rows over 1,999 ids and RGD-rat 121 over 118 - finding 19 of
        # docs/drafts/code_review_findings_for_the_owner_2026-11-28.md, fixed here). Where a term is reached both as
        # itself and through an ancestor it is recorded as itself, the crosswalk listing it being the truer provenance.
        reached_from: dict[str, str] = {}
        for crosswalk_term in row.mp_term_ids:
            for term in walk(crosswalk_term):
                if term == crosswalk_term or term not in reached_from:
                    reached_from[term] = crosswalk_term
        terms_of_symptom[row.symptom].update(reached_from)
        if row.validity in validities:
            for term, crosswalk_term in sorted(reached_from.items()):
                term_map[term].append((row, crosswalk_term))
    return term_map, terms_of_symptom
