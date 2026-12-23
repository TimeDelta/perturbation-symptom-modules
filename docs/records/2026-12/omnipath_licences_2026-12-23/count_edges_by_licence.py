"""Count the release's OmniPath protein edges by what the resources behind them say about sharing (decision 9.164).

Joins each edge whose evidence_source is "OmniPath" to the resources OmniPath lists for that pair of genes, in either
direction, and classes each resource by licences_read_at_source.csv beside this file. A name such as HPRD_LRdb is classed
by LRdb, the resource that passed the pair on. Reads only; prints the counts and writes edges_per_resource.csv.

    python docs/records/2026-12/omnipath_licences_2026-12-23/count_edges_by_licence.py <edges.parquet> <interactions.tsv>

interactions.tsv is omnipathdb.org/interactions?datasets=omnipath,pathwayextra,ligrecextra&genesymbols=1
&fields=sources,references,type,curation_effort&organisms=9606&format=tsv
"""
import collections
import csv
import itertools
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ALLOWED, PARTIAL = "sharing allowed at source", "partial evidence only"
REFUSES_SHARING = {"DEPOD", "HPRD", "HPRD-phos", "phosphoELM", "DIP"}
# read earlier (docs/data_sources.md): HuRI and Lit-BM CC BY 4.0, Reactome CC0; the cofactor table is CellChatDB's own
ALLOWED_ELSEWHERE = ("Lit-BM", "HuRI", "CellChatDB", "Reactome")


def gene_labels(label: str) -> list[str]:
    """The label itself and, for a complex, each of its members."""
    label = label.replace("COMPLEX:", "")
    return [label] + (label.split("_") if "_" in label else [])


def sharing_class(resource: str, class_at_source: dict[str, str]) -> str:
    if resource.lower() in class_at_source:
        return class_at_source[resource.lower()]
    distributor = resource.split("_")[-1].lower()
    if distributor in class_at_source:
        return class_at_source[distributor]
    if resource.startswith(ALLOWED_ELSEWHERE):
        return ALLOWED
    return class_at_source[resource.split("_")[0].lower()]


def main(edges_path: str, interactions_path: str) -> None:
    class_at_source = {row["resource"].lower(): row["sharing_class"]
                       for row in csv.DictReader(open(HERE / "licences_read_at_source.csv", encoding="utf-8"))}
    interactions = pd.read_csv(interactions_path, sep="\t", dtype=str, keep_default_na=False)
    resources_of_pair: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    for source, target, resources in zip(interactions.source_genesymbol, interactions.target_genesymbol, interactions.sources):
        for pair in itertools.product(gene_labels(source), gene_labels(target)):
            resources_of_pair[pair] |= set(resources.split(";"))
    edges = pd.read_parquet(edges_path)
    edges = edges[edges.evidence_source.astype(str) == "OmniPath"]
    resources_of_edges = []
    for source, target in zip(edges.source_id, edges.target_id):
        source, target = source.split(":", 1)[-1], target.split(":", 1)[-1]
        resources_of_edges.append(resources_of_pair.get((source, target)) or resources_of_pair.get((target, source)) or set())
    joined = [resources for resources in resources_of_edges if resources]
    classes = {resource: sharing_class(resource, class_at_source) for resource in set().union(*joined)}
    print("OmniPath protein edges", len(edges), "joined", len(joined), "not joined", len(edges) - len(joined))
    print("resting only on resources that refuse sharing", sum(resources <= REFUSES_SHARING for resources in joined))
    for note, open_classes in (("partial evidence counted as permission", {ALLOWED, PARTIAL}), ("partial evidence counted as unclear", {ALLOWED})):
        print("resting only on resources with no permission found,", note, sum(not any(classes[r] in open_classes for r in rs) for rs in joined))
    with open(HERE / "edges_per_resource.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["resource", "sharing_class", "edges_behind", "edges_resting_on_it_alone"])
        rows = [(resource, classes[resource], sum(resource in rs for rs in joined), sum(rs == {resource} for rs in joined)) for resource in classes]
        writer.writerows(sorted(rows, key=lambda row: (-row[2], row[0])))


if __name__ == "__main__":
    main(*sys.argv[1:3])
