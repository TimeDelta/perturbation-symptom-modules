"""The tables behind sections 4 and 5 of the record, derived from the service's saved answers.

The script of `docs/records/2026-12/kraken_source_overlap_2026-12-26.md` for what was asked of KRAKEN's REST service
on 26 December 2026 (the queries were sent with `query_service.py`, beside this file, and each answer is saved with
its query, address, time and SHA-256 under data/raw/kraken_api_2026-12-26/, which git does not hold). It writes three
tables beside itself, so that the record's numbers can be read without the saved answers:

  construct_canonicalization.csv   the node each identifier of docs/symptom_crosswalk_fine.csv resolves to
  pair_edges.csv                   every edge joining haloperidol to DRD2 and to three symptom nodes, and the samples
                                   of LINCS and PDSP edges: source, predicate, qualifiers, aggregators, publications
  saved_answers.csv                the index of the saved answers: address, method, time, SHA-256, bytes

No name of a MedDRA term is written: the tables hold identifiers of HPO and MeSH, the labels of MONDO and OMIM nodes,
and counts.

  PYTHONPATH=. python docs/records/2026-12/kraken_source_overlap_2026-12-26/service_tests.py
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

RECORD_DIRECTORY = Path(__file__).resolve().parent
SNAPSHOT_DIRECTORY = Path("data/raw/kraken_api_2026-12-26")
FINE_CROSSWALK = Path("docs/symptom_crosswalk_fine.csv")

CANONICALIZE_ANSWER = SNAPSHOT_DIRECTORY / "51c0b6548abce75e.txt"
CANONICAL_NODES_ANSWER = SNAPSHOT_DIRECTORY / "3420a3a758b4e2f4.txt"
PAIR_ANSWERS = {
    "haloperidol to DRD2": SNAPSHOT_DIRECTORY / "b1c9003b62e2b8d5.txt",
    "haloperidol to three symptom nodes": SNAPSHOT_DIRECTORY / "169b0b5de0f2a6d2.txt",
    "haloperidol, edges whose primary source is LINCS (the first five results)": SNAPSHOT_DIRECTORY / "f82239b087663613.txt",
    "haloperidol, clozapine and quetiapine, edges whose primary source is PDSP (twelve results)": SNAPSHOT_DIRECTORY / "56d8a4d99856e8f6.txt",
}


def write_table(file_name: str, rows: list[dict]) -> None:
    with (RECORD_DIRECTORY / file_name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {file_name}: {len(rows)} rows")


def identifiers_of_fine_constructs() -> dict[str, list[str]]:
    """identifier -> the fine constructs of docs/symptom_crosswalk_fine.csv that list it (HPO ids and MeSH descriptors)."""
    constructs_of_identifier: dict[str, set[str]] = defaultdict(set)
    with FINE_CROSSWALK.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            for hpo_id in filter(None, (row["hpo_ids"] or "").replace(",", ";").split(";")):
                constructs_of_identifier[hpo_id.strip()].add(row["target_symptom"])
            for mesh_descriptor in filter(None, (row["mesh_descriptors"] or "").replace(",", ";").split(";")):
                constructs_of_identifier["MESH:" + mesh_descriptor.strip()].add(row["target_symptom"])
    return {identifier: sorted(constructs) for identifier, constructs in constructs_of_identifier.items()}


def qualifiers_of(edge: dict) -> dict[str, str]:
    qualifiers = edge.get("qualifiers") or {}
    if isinstance(qualifiers, list):
        qualifiers = {entry.get("qualifier_type_id", "?"): entry.get("qualifier_value") for entry in qualifiers}
    return {str(key).replace("biolink:", ""): str(value) for key, value in sorted(qualifiers.items())}


def aggregators_named_in_attributes(edge: dict) -> list[str]:
    """The aggregators an upstream graph's own record names for the edge, kept in its attribute block. KRAKEN's
    aggregator_knowledge_source lists the graph it took the edge from and not the aggregators that graph named."""
    named: set[str] = set()
    for block in (edge.get("attributes") or {}).values():
        if isinstance(block, dict):
            named.update(block.get("aggregator_knowledge_source") or [])
    return sorted(named)


def canonicalization_table() -> None:
    constructs_of_identifier = identifiers_of_fine_constructs()
    canonical_of_identifier: dict[str, str] = json.loads(CANONICALIZE_ANSWER.read_text())
    node_of_canonical: dict[str, dict] = json.loads(CANONICAL_NODES_ANSWER.read_text())
    assert set(canonical_of_identifier) == set(constructs_of_identifier), "the saved answer is for another version of the crosswalk"
    rows = []
    for identifier in sorted(canonical_of_identifier):
        canonical = canonical_of_identifier[identifier]
        node = node_of_canonical.get(canonical, {})
        categories = [category.replace("biolink:", "") for category in node.get("categories") or []]
        rows.append({
            "fine_construct": ";".join(constructs_of_identifier[identifier]),
            "identifier": identifier,
            "canonical_node": canonical,
            "canonical_name": node.get("name", ""),
            "canonical_categories": ";".join(categories),
            "equivalent_identifiers": node.get("equivalent_ids_count", len(node.get("equivalent_ids") or [])),
            "hpo_term_on_a_mondo_node": str(identifier.startswith("HP:") and canonical.startswith("MONDO:")).lower(),
        })
    write_table("construct_canonicalization.csv", rows)

    identifiers_of_canonical: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        identifiers_of_canonical[row["canonical_node"]].append(row["identifier"])
    hpo_rows = [row for row in rows if row["identifier"].startswith("HP:")]
    on_a_mondo_node = [row for row in hpo_rows if row["hpo_term_on_a_mondo_node"] == "true"]
    print(f"  {len(rows)} identifiers of {len({c for r in rows for c in r['fine_construct'].split(';')})} fine constructs resolve to "
          f"{len(identifiers_of_canonical)} canonical nodes; prefixes {dict(Counter(c.split(':')[0] for c in identifiers_of_canonical))}")
    print(f"  {len(on_a_mondo_node)} of {len(hpo_rows)} HPO terms resolve to a MONDO node:")
    for row in on_a_mondo_node:
        print(f"     {row['identifier']} ({row['fine_construct']}) -> {row['canonical_node']} '{row['canonical_name']}' [{row['canonical_categories']}]")
    pooled = {canonical: identifiers for canonical, identifiers in identifiers_of_canonical.items()
              if len({construct for identifier in identifiers for construct in constructs_of_identifier[identifier]}) > 1}
    print(f"  canonical nodes holding identifiers of more than one fine construct: {len(pooled)}")
    for canonical, identifiers in sorted(pooled.items()):
        print(f"     {canonical} <- {identifiers}: {sorted({c for i in identifiers for c in constructs_of_identifier[i]})}")


def pair_edge_table() -> None:
    rows = []
    for what_was_asked, answer_path in PAIR_ANSWERS.items():
        answer = json.loads(answer_path.read_text())
        edge_of_id = {str(edge_id): edge for edge_id, edge in answer["edges"].items()}
        for result in answer["results"]:
            end_node = answer["nodes"][result["end_node_id"]]
            publications_of_pair: set[str] = set()
            publication_mentions = 0
            publications_of_source: dict[str, set[str]] = defaultdict(set)
            pair_rows = []
            for edge_id in result["edge_ids"]:
                edge = edge_of_id.get(str(edge_id))
                if edge is None:
                    continue
                publications = set(edge.get("publications") or [])
                publications_of_pair |= publications
                publication_mentions += len(publications)
                publications_of_source[edge["primary_knowledge_source"]] |= publications
                pair_rows.append({
                    "what_was_asked": what_was_asked,
                    "end_node": end_node["id"],
                    "end_node_name": end_node.get("name", ""),
                    "primary_knowledge_source": edge["primary_knowledge_source"],
                    "predicate": edge["predicate"].replace("biolink:", ""),
                    "qualifiers": json.dumps(qualifiers_of(edge), sort_keys=True) if edge.get("qualifiers") else "",
                    "aggregator_knowledge_sources": ";".join(edge.get("aggregator_knowledge_source") or []),
                    "aggregators_named_in_attributes": ";".join(aggregators_named_in_attributes(edge)),
                    "knowledge_level": edge.get("knowledge_level", ""),
                    "agent_type": edge.get("agent_type", ""),
                    "publications": len(publications),
                })
            rows += sorted(pair_rows, key=lambda row: (row["primary_knowledge_source"], row["predicate"], row["qualifiers"]))
            sources = Counter(row["primary_knowledge_source"] for row in pair_rows)
            print(f"  {what_was_asked}: {end_node['id']} '{end_node.get('name')}': {len(pair_rows)} edges from {len(sources)} primary sources; "
                  f"publication mentions {publication_mentions} over the edges, {sum(len(p) for p in publications_of_source.values())} over the "
                  f"sources, {len(publications_of_pair)} distinct; edges with none {sum(row['publications'] == 0 for row in pair_rows)}")
            twice = {source: count for source, count in sources.items() if count > 1}
            if twice:
                print(f"     sources with more than one edge for the pair: {dict(sorted(twice.items()))}")
    write_table("pair_edges.csv", rows)


def saved_answer_index() -> None:
    rows = []
    for record_path in sorted(SNAPSHOT_DIRECTORY.glob("*.txt.json")):
        record = json.loads(record_path.read_text())
        rows.append({"address": record["address"], "method": record.get("method", "GET"), "requested_at": record["requested_at"],
                     "sha256": record["sha256"], "bytes": record["bytes"],
                     "query_sha256": record.get("query_sha256", "")})
    write_table("saved_answers.csv", sorted(rows, key=lambda row: row["requested_at"]))


def main() -> int:
    canonicalization_table()
    pair_edge_table()
    saved_answer_index()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
