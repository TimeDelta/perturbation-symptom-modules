"""Where each of KRAKEN's primary knowledge sources stands in this project, with the edges it contributes.

The script of `docs/records/2026-12/kraken_source_overlap_2026-12-26.md`, sections 2 and 3. KRAKEN (Glen et al.,
Nucleic Acids Research 2026, doi:10.1093/nar/gkag1113) draws its edges from 121 primary knowledge sources, and its
`/metagraph` answer counts the edges of each. This script joins those counts to a table, written by hand below, of
where each source stands here, and writes the result beside itself as `primary_source_standing.csv`.

How it differs from the script the Opus pass wrote on the same day, which it replaces. That one searched
`docs/data_sources.md` for a provider's name anywhere in the table and called a hit "already ingested, pinned and
licence-verified". A name in the table says none of those things: OMIM and the GWAS Catalog are rows marked "to pin",
SemMedDB is marked "optional", and the Gene Ontology rows hold the annotation file and go-basic.obo, not the causal
activity models KRAKEN attributes to `infores:go-cam`. It also read no other document, so it listed as new candidates
sources the repository had already assessed. Here every standing that makes a claim about this repository names the
file and the words it rests on, and the script refuses to run when a file no longer holds them.

A provider being a source here does not make KRAKEN's edges from it duplicates of what is held. The standing says
where to look; it does not measure duplication. Where the two were established to differ, the basis says so.

  PYTHONPATH=. python docs/records/2026-12/kraken_source_overlap_2026-12-26/source_standing.py
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

RECORD_DIRECTORY = Path(__file__).resolve().parent
SNAPSHOT_DIRECTORY = Path("data/raw/kraken_api_2026-12-26")
METAGRAPH_SNAPSHOT = SNAPSHOT_DIRECTORY / "14524beabcc2f4ca.txt"
AGGREGATOR_SOURCES_SNAPSHOT = SNAPSHOT_DIRECTORY / "426afefd92be6b45.txt"
STANDING_TABLE = RECORD_DIRECTORY / "primary_source_standing.csv"

SOURCE_TABLE = "docs/data_sources.md"
LABEL_SOURCE_REVIEW = "docs/label_source_review.md"
ALTERNATIVE_SOURCES = "docs/alternative_sources.md"
OFF_TARGET_SCOPING = "docs/off_target_scoping.md"

# The standings, in the order the summary prints them.
SOURCE_HERE = "source_here"
SOURCE_HERE_OTHER_CONTENT = "source_here_other_content"
THROUGH_ANOTHER_SOURCE = "reaches_this_project_through_another_source"
LISTED_NOT_INGESTED = "listed_here_and_not_ingested"
ASSESSED_BEFORE = "assessed_here_before_and_not_adopted"
NOT_A_SOURCE_HERE = "not_a_source_here"
VARIANT_ANNOTATION = "variant_annotation"
GENERATED_OR_AGGREGATE = "generated_by_a_graph_or_attributed_to_one"
ONTOLOGY_OR_TERMINOLOGY = "ontology_terminology_or_identifier_source"
STANDING_ORDER = (SOURCE_HERE, SOURCE_HERE_OTHER_CONTENT, THROUGH_ANOTHER_SOURCE, LISTED_NOT_INGESTED, ASSESSED_BEFORE,
                  NOT_A_SOURCE_HERE, VARIANT_ANNOTATION, GENERATED_OR_AGGREGATE, ONTOLOGY_OR_TERMINOLOGY)


def row_of_source_table(first_words: str, what_the_row_holds: str) -> tuple[str, str, str, str]:
    """A standing resting on a row of docs/data_sources.md whose first cell begins with the words given."""
    return SOURCE_HERE, SOURCE_TABLE, first_words, what_the_row_holds


# identifier -> (standing, the file the standing rests on, words that file must hold, what follows from them).
# A standing that says only what kind of thing a source is (an ontology, a variant annotation) rests on no file of
# this repository and names none.
STANDING_OF_SOURCE: dict[str, tuple[str, str, str, str]] = {
    # --- a row of docs/data_sources.md names the provider, with a file, a release or a dated query
    "infores:chembl": row_of_source_table("ChEMBL (ebi.ac.uk/chembl)", "ChEMBL_37: mechanisms, targets and activity records"),
    "infores:drugcentral": row_of_source_table("DrugCentral drug.target.interaction.tsv.gz", "release 2021_09_01, the target-interaction file"),
    "infores:gtopdb": row_of_source_table("IUPHAR/BPS Guide to PHARMACOLOGY", "release 2026.3: affinities, actions and modes of binding"),
    "infores:signor": row_of_source_table("SIGNOR,", "the human interactions, read for their confidence score"),
    "infores:reactome": row_of_source_table("Reactome pathway exports", "15 pathway SBML exports of release 97, not the whole of Reactome"),
    "infores:uniprot": row_of_source_table("UniProtKB reviewed human proteome", "release 2026_03 extracts"),
    "infores:hgnc": row_of_source_table("HGNC complete set", "the complete set and the gene-group tables"),
    "infores:chebi": row_of_source_table("ChEBI chebi_core.obo.gz", "the ontology file"),
    "infores:hpo": row_of_source_table("Human Phenotype Ontology (hpo.jax.org)", "release 2026-09-01: hp.obo"),
    "infores:hpo-annotations": row_of_source_table("Human Phenotype Ontology (hpo.jax.org)", "release 2026-09-01: phenotype.hpoa and genes_to_phenotype.txt"),
    "infores:ordo": row_of_source_table("Orphadata product 6", "Orphadata products 6 and 1"),
    "infores:gene2phenotype": row_of_source_table("Gene2Phenotype, all panels", "all panels, fetched 16 October 2026"),
    "infores:ctd": row_of_source_table("CTD (ctdbase.org", "CTD_chemicals_diseases.tsv.gz, of which only direct-evidence rows are used"),
    "infores:faers": row_of_source_table("FDA Adverse Event Reporting System through openFDA", "queried per compound and symptom, no pinned release"),
    "infores:sider": row_of_source_table("SIDER 4.1", "SIDER 4.1, the E2 label events of the 2015 slice"),
    "infores:mgi": row_of_source_table("MGI genotype-phenotype annotations", "the files of 24 October 2026"),
    "infores:rgd": row_of_source_table("RGD rat gene to MP annotations", "the annotation file generated 25 July 2026"),
    "infores:zfin": row_of_source_table("ZFIN Fish with Abnormal and Normal Phenotypes", "the downloads of 23 October 2026"),
    "infores:flybase": row_of_source_table("FlyBase genotype to phenotype", "release FB2026_03"),
    "infores:go": row_of_source_table("Gene Ontology annotations, human", "go-basic.obo"),
    "infores:goa": row_of_source_table("Gene Ontology annotations, human", "goa_human.gaf.gz"),
    "infores:unichem": row_of_source_table("UniChem (ebi.ac.uk/unichem)", "a queried service, no pinned release"),
    "infores:rxnorm": row_of_source_table("RxNav (rxnav.nlm.nih.gov)", "a queried service over RxNorm, no pinned release"),
    # --- the provider is a row here, and what the row holds was established to be another product than KRAKEN's edges
    "infores:gtex": (SOURCE_HERE_OTHER_CONTENT, SOURCE_TABLE, "GTEx v10 median gene TPM",
                     "the row is an expression table; KRAKEN's 18,540,748 edges from GTEx equal its meta-triple SequenceVariant affects Gene to "
                     "the edge, so they are variant-to-gene edges"),
    "infores:intact": (SOURCE_HERE_OTHER_CONTENT, SOURCE_TABLE, "IntAct negative interactions",
                       "the row is IntAct's negative-interaction file alone; KRAKEN drops negated statements, so its IntAct edges are positive ones"),
    "infores:go-cam": (SOURCE_HERE_OTHER_CONTENT, SOURCE_TABLE, "Gene Ontology annotations, human",
                       "the rows hold the annotation file and go-basic.obo, not GO's causal activity models"),
    "infores:go-plus": (SOURCE_HERE_OTHER_CONTENT, SOURCE_TABLE, "Gene Ontology annotations, human",
                        "the rows hold go-basic.obo, not the ontology edition with cross-ontology axioms"),
    # --- reaches this project inside another source's file
    "infores:pdsp": (THROUGH_ANOTHER_SOURCE, LABEL_SOURCE_REVIEW, "PDSP's values already reach the study through DrugCentral (356 rows over 57 drugs)",
                     "KRAKEN holds 734 such edges; the 22 sampled name DrugCentral as their aggregator in ROBOKOP's attribute block and a "
                     "DrugCentral identifier as their original subject, so they are DrugCentral's rows and not the PDSP Ki database"),
    "infores:pdsp-ki": (THROUGH_ANOTHER_SOURCE, LABEL_SOURCE_REVIEW, "PDSP's values already reach the study through DrugCentral (356 rows over 57 drugs)",
                        "a second identifier for the same source, 59 edges, with DrugCentral as their aggregator"),
    "infores:wombat-pk": (THROUGH_ANOTHER_SOURCE, OFF_TARGET_SCOPING, "rows from ChEMBL, DrugMatrix, PDSP, IUPHAR, WOMBAT-PK and drug labels",
                          "1,769 edges with DrugCentral as their aggregator: activity rows, not pharmacokinetic parameters"),
    "infores:drugmatrix": (THROUGH_ANOTHER_SOURCE, OFF_TARGET_SCOPING, "rows from ChEMBL, DrugMatrix, PDSP, IUPHAR, WOMBAT-PK and drug labels",
                           "99 edges with DrugCentral as their aggregator"),
    # --- a row here, marked as not yet ingested
    "infores:omim": (LISTED_NOT_INGESTED, SOURCE_TABLE, "| OMIM (omim.org) | clinical synopses for the grade A bar | registration | academic use | to pin |",
                     "the row is marked to pin; OMIM provenance reaches the labels only inside HPO's phenotype.hpoa"),
    "infores:gwas-catalog": (LISTED_NOT_INGESTED, SOURCE_TABLE, "| GWAS summary statistics (GWAS Catalog) | E4 symptom-level genetics for validation | public | per study | to pin |",
                             "the row is marked to pin"),
    "infores:semmeddb": (LISTED_NOT_INGESTED, SOURCE_TABLE, "| SemMedDB (NLM) | E3 predications with predicate types | UMLS license required | UMLS terms of use | optional |",
                         "the row is marked optional; the E3 literature reports in the releases come from PubTator3 and CTD"),
    # --- assessed in this repository before 26 December 2026 and not adopted
    "infores:lincs": (ASSESSED_BEFORE, LABEL_SOURCE_REVIEW, "KnockTF 2.0 and LINCS L1000, and all three addresses tried refuse automated readers",
                      "wanted for measured effect sizes and left for the owner to open; KRAKEN's 544,970 edges from it carry a direction and no "
                      "effect size, cell line or dose"),
    "infores:bindingdb": (ASSESSED_BEFORE, LABEL_SOURCE_REVIEW, "BindingDB's download pages advise AI",
                          "its pages were read on 12 October 2026 and it was not made a source; 2,921,481 edges in KRAKEN"),
    "infores:hetionet": (ASSESSED_BEFORE, ALTERNATIVE_SOURCES, "identifier bridge only (Entrez to symbol); superseded by HGNC",
                         "its nodes were fetched on 3 October 2026 and its edges could not be; itself an integration of 29 resources"),
    "infores:drugbank": (ASSESSED_BEFORE, ALTERNATIVE_SOURCES, "DrugBank-derived tables are not excluded on license grounds",
                         "a 2016 third-party parse is held and unused in version 1; CLAUDE.md: DrugBank refused automated reading and is not used "
                         "as a source"),
    # --- variant annotation
    "infores:robokop-snpeff": (VARIANT_ANNOTATION, "", "", "predicted effects of sequence variants on genes; no part of this project's graph"),
    # --- edges a graph generated itself, or whose origin is recorded as the graph that carried them
    "infores:robokop-kg": (GENERATED_OR_AGGREGATE, "", "", "mostly the allele-to-position edges KRAKEN's ROBOKOP harmonizer creates and attributes to "
                                                           "ROBOKOP (src/kraken/harmonizers/robokop.py): member_of between two "
                                                           "sequence variants is 5,129,470 edges by the metagraph"),
    "infores:rtx-kg2": (GENERATED_OR_AGGREGATE, "", "", "what RTX-KG2 is primary for was not established"),
    "translator-kg-open": (GENERATED_OR_AGGREGATE, "", "", "what Translator KG Open is primary for was not established"),
    "infores:ubergraph": (GENERATED_OR_AGGREGATE, "", "", "an integrated ontology graph with its entailed edges"),
    "infores:sri-node-normalizer": (GENERATED_OR_AGGREGATE, "", "", "equivalence edges between identifiers that were not merged"),
    "infores:monarchinitiative": (GENERATED_OR_AGGREGATE, "", "", "an integrating resource recorded as a primary source"),
}

ONTOLOGIES_TERMINOLOGIES_AND_IDENTIFIER_SOURCES = frozenset({
    "infores:atc-codes-umls", "infores:bfo", "infores:bspo", "infores:chv-umls", "infores:cl", "infores:disease-ontology", "infores:efo",
    "infores:ehdaa2", "infores:ensembl-gene", "infores:fma-obo", "infores:fma-umls", "infores:foodon", "infores:genepio",
    "infores:hcp-codes-umls", "infores:hl7-umls", "infores:icd10pcs-umls", "infores:icd9cm-umls", "infores:ino", "infores:loinc",
    "infores:medrt-umls", "infores:mesh", "infores:mi", "infores:mondo", "infores:nbo", "infores:ncbi-gene", "infores:ncbi-taxon",
    "infores:ncbi-taxonomy", "infores:ncit", "infores:nddf-umls", "infores:pato", "infores:pdq-umls", "infores:pr", "infores:psy-umls",
    "infores:ro", "infores:uberon", "infores:umls-metathesaurus", "infores:vandf-umls",
})


def standing_of(identifier: str) -> tuple[str, str, str, str]:
    if identifier in STANDING_OF_SOURCE:
        return STANDING_OF_SOURCE[identifier]
    if identifier in ONTOLOGIES_TERMINOLOGIES_AND_IDENTIFIER_SOURCES:
        return ONTOLOGY_OR_TERMINOLOGY, "", "", ""
    return NOT_A_SOURCE_HERE, "", "", ""


def first_cells_of_source_table(source_table_text: str) -> list[str]:
    return [line.strip().strip("|").split(" | ")[0].strip() for line in source_table_text.split("\n")
            if line.startswith("| ") and not line.startswith("| Source") and not line.startswith("|---")]


def check_the_bases(repository_root: Path) -> None:
    """Refuse to go on when a file no longer holds the words a standing rests on."""
    text_of_file: dict[str, str] = {}
    failures = []
    for identifier, (standing, file_name, words, _) in STANDING_OF_SOURCE.items():
        if not file_name:
            continue
        if file_name not in text_of_file:
            text_of_file[file_name] = (repository_root / file_name).read_text(encoding="utf-8")
        if standing == SOURCE_HERE:
            held = any(cell.startswith(words) for cell in first_cells_of_source_table(text_of_file[file_name]))
        else:
            held = words in text_of_file[file_name]
        if not held:
            failures.append(f"{identifier}: {file_name} does not hold {words!r}")
    if failures:
        raise SystemExit("a standing no longer rests on its file:\n  " + "\n  ".join(failures))


def main() -> int:
    argument_parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    argument_parser.add_argument("--repository-root", type=Path, default=Path("."))
    arguments = argument_parser.parse_args()
    check_the_bases(arguments.repository_root)

    metagraph = json.loads((arguments.repository_root / METAGRAPH_SNAPSHOT).read_text())
    edges_of_source: dict[str, int] = metagraph["primary_knowledge_sources"]
    total_edges = metagraph["summary"]["total_edges"]
    assert sum(edges_of_source.values()) == total_edges, "every edge has one primary knowledge source, so the counts sum to the total"
    unknown = sorted((set(STANDING_OF_SOURCE) | ONTOLOGIES_TERMINOLOGIES_AND_IDENTIFIER_SOURCES) - set(edges_of_source))
    assert not unknown, f"standings written for identifiers the metagraph does not hold: {unknown}"

    rows = []
    for identifier, edges in sorted(edges_of_source.items(), key=lambda item: -item[1]):
        standing, file_name, words, consequence = standing_of(identifier)
        basis = "; ".join(part for part in (f"{file_name}: \"{words}\"" if file_name else "", consequence) if part)
        rows.append({"primary_knowledge_source": identifier, "edges": edges, "share_of_edges_percent": f"{100 * edges / total_edges:.2f}",
                     "standing": standing, "basis": basis})
    with STANDING_TABLE.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    sources_of_standing: dict[str, list[str]] = defaultdict(list)
    edges_of_standing: dict[str, int] = defaultdict(int)
    for row in rows:
        sources_of_standing[row["standing"]].append(row["primary_knowledge_source"])
        edges_of_standing[row["standing"]] += row["edges"]
    print(f"KRAKEN {metagraph['version']}: {len(rows)} primary knowledge sources, {total_edges:,} edges")
    for standing in STANDING_ORDER:
        print(f"  {standing:48s} {len(sources_of_standing[standing]):3d} sources {edges_of_standing[standing]:>12,d} edges "
              f"{100 * edges_of_standing[standing] / total_edges:6.2f}%")
    aggregators = json.loads((arguments.repository_root / AGGREGATOR_SOURCES_SNAPSHOT).read_text())
    print("identifiers that are both a primary and an aggregator knowledge source:", sorted(set(aggregators) & set(edges_of_source)))
    print("edges by agent type:", metagraph["agent_types"])
    print(f"wrote {STANDING_TABLE.relative_to(arguments.repository_root.resolve())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
