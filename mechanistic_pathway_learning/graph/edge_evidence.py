"""Per-edge evidence for a prior on edge presence (decision 9.57, the owner, 16 October 2026).

The owner: "I've ALWAYS wanted differently weighted prior observations based on evidence strength (not just labels)".
The three rulings the record had generalised against this (the occupancy placeholder, the threshold grid, 9.20's
overexpression coupling) say that a confidence is not a transmission magnitude; this module never sets how much
signal an edge carries. It says how sure the sources are that the edge is there, as a prior probability and a
pseudo-count that a learnable edge gate is pulled toward (models/edge_gates.py).

What "there" means (the owner, 30 December 2026, decision 9.204): the prior is the probability that the relation acts
in the living tissue modelled, not that a source states it or that it reappears in a standard assay. The values of the
tier table predate that ruling and are hand-set; nothing here derives them.

What enters, per edge of a built graph, read from the edge's own evidence_source and node ids so that every graph
variant is served by one table:

  signalling (OmniPath)        the distinct PubMed ids among the raw row's references, counted apart for the
                               text-mined resource (ProtMapper assembles statements from the REACH and Sparser readers)
                               and for the rest; complexes are expanded to their members as the build expands them
  transcription (CollecTRI)    the distinct PubMed ids; an edge whose only supporting resources are the ExTRI text-
                               mining layers is text-mined only
  enzyme regulation (BRENDA)   the reference count the build wrote into evidence_source
  curated (this project)       every evidence source that begins "curated": the distinct PubMed ids its text names
                               (CURATED_PMID); the edges of "curated plasma carriage" (graph/plasma_binding.py) name
                               none, so they count as one record (edge_priors reads 0 as 1)
  IntAct curated absence       a pair of proteins curators recorded as not interacting: an absence observation on
                               every edge between them, in either direction (graph/edge_negatives.py). Only a record
                               between two whole proteins, canonical entries of UniProt's reviewed proteome, counts; a
                               record on an isoform, a processed chain or an unreviewed entry contests no edge, since IntAct
                               accepts one only where another isoform does interact (decision 9.88)

What does not enter: Human-GEM's metabolic edges (its reaction confidence score is 0 for 12,699 of 12,748 reactions
in v2.1.1, the pin since 4 December 2026, and was for 12,828 of 12,877 in v2.0.1, so it discriminates nothing), the
definitional and derived edges (encodes, the membrane-potential and ion-pool layers, drug mechanism edges with their
own magnitude, the plasma carriage edges from UniProt binding sites, the
manganese extension's UniProt cofactor edges, Reactome's neuronal layer). A family without a row in the tier table is
ungated: its edges carry exactly what they carry today. Until 28 November 2026 this paragraph said "plasma binders,
cofactors" here without naming the edges' source. Of the plasma binders, it never held for the curated carriage edges
(gated as curated, above). The cofactors it fits are the manganese extension's: BRENDA's cofactor_of edges are enzyme
regulation, which enters (above), and are gated with it. Whether the curated carriage edges should enter is open for
the owner.

The tier table (configs/edge_prior_tiers.csv) gives each (family, kind) a prior probability that the edge is present
and a unit strength; the strength of an edge's prior is unit_strength * min(n, cap) ** tempering over its distinct
records, as on the label side (evidence/soft_priors.py: Cusick et al. 2009 support the step from one independent
publication to two, and little beyond). An IntAct absence is a Beta update: the prior's pseudo-counts are
alpha = p * n and beta = (1 - p) * n, the absence adds INTACT_ABSENCE_PSEUDO_COUNT to beta, and the edge's prior
becomes alpha / (alpha + beta) at strength alpha + beta.

Curated edges as edge labels (decision 9.63 (b), the owner, 16 October 2026). Each edge also carries the PubMed ids its
record count counts and the resources that state it, so that a paper's species can be read: experiments/
fetch_icite_species.py caches NIH iCite's human, animal and molecular/cellular scores per PubMed id, and an edge's
human records are its ids whose human score is above 0. An edge of a curated kind, not contested by an IntAct absence,
with at least two independent records (distinct PubMed ids) of which at least one is human evidence is an edge label:
taken as known, with no gate (curated_edge_labels). The owner: "Curated edges for other species should not be
considered labels unless there's corroborating evidence from humans". The species is the paper's, not the
interaction's: a paper that shows an interaction in mice and names a human cohort is human evidence. A transcription
edge's ids are CollecTRI's, which attributes most of them to itself rather than to the resource behind them, so they
can include ids of the ExTRI text-mining layer, as the record count of 9.57 always could.

A factor the adult sources do not detect (decision 9.76, the owner, 20 October 2026: "why wouldn't the developmental
factors be added to the other soft priors for estimation of their reliability?"). The build no longer drops the regulon
of a factor below the brain TPM threshold; a factor the cell-class sources place under HPA's detection threshold in
every class, brain and peripheral, keeps its edges with expression_below_detection set on its gene node
(graph/build_physiology_graph.py). Here each transcription edge whose factor carries that flag is marked
factor_below_detection, takes the prior of the (transcription, factor_below_detection) row of the tier table in place
of its kind's, and is never an edge label, since the sources say nothing about whether the regulation acts in the
adult: a regulation recorded in the embryo may be there, the data decides. A tier table without that row leaves the
kind's prior in force, which is the behaviour before the decision.

A regulation whose every record is non-human (decision 9.76, the owner, 21 October 2026, on ALX3: "yes. please check. if it
passes, add it as the mouse-only version"). docs/curated_edge_species.csv names, per edge, the PubMed ids read and the
species each reports, with the sentence that says so. A transcription edge whose PubMed ids are all among a row's ids is
flagged nonhuman_only_evidence, takes the (transcription, nonhuman_only_evidence) tier in place of its kind's (after
factor_below_detection, which is lower and wins when both hold) and is never an edge label. The table is curated
rather than derived because the species of a record is not the species of its MeSH terms: the ALX3 to INS paper
carries "Humans" for the HeLa cells its deletion studies used, and iCite scores it human 0.07, while every experiment
on the regulation is in mouse islets and MIN6 cells. How it would generalise: the evidence table already carries each
edge's iCite species counts, and 8,554 of the 47,669 referenced transcription edges of the base graph (785 factors)
have every record scored animal-only by iCite; applying that rule is a decision for the owner, and the count is in the
summary the builder writes. Should CollecTRI add a human record to a flagged edge, the flag lapses, since the row's ids
no longer cover the edge's.

The evidence status of a G-protein-to-adenylyl-cyclase edge (decision 9.97, ruled 8 November 2026). The owner asked
whether an edge's evidence status (supported, contradicted, unresolved, unsourced) could enter the reliability
estimation, and ruled, as row 9.97 records it, that the status enters the edge evidence of 9.57 as a family of its own,
the unsourced edges taking the measured precision of the rule that made them, 12 of the 18 tested Gi/o edges supported
(the owner: "2 yes because most isomers tested were supported"), and that the 6 edges a stated negative contradicts
stay, labelled contradicted with a low prior (the owner: "Contradicted"). configs/g_protein_cyclase_edge_evidence.csv
gives each of the 63 G-alpha-to-cyclase edges its status, with the sources the Fable pass of 8 November 2026 read for it
(docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md), and two G beta 5 edges theirs, as the owner ruled on 8
December 2026 on Fable's answers to sheet Nos. 58 and 64
(docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08.md): GNB5 into ADCY5, supported on one laboratory's
paper, and GNB5 into ADCY1, contradicted, both taken out of the G beta gamma class and left inhibits, with the tier of
sheet No. 63 (the system each source tested in) in their notes. The other G beta gamma edges into a cyclase carry no
status.
Each signalling edge between a pair the table names carries the status in the cyclase_evidence_status column, takes the
(g_protein_cyclase, status) row of the tier table in place of its kind's where the table has that row, and is never an
edge label, since the family exists to estimate how reliable the edge is. A tier table without the row leaves the kind's
prior in force, which is the behaviour before the decision; on 4 and on 13 December 2026 configs/edge_prior_tiers.csv
holds no g_protein_cyclase row, because the ruling gives no value for a contradicted, supported, unresolved or weakly
sourced edge and no unit strength for any status, and those are the owner's to set (an unsourced row's probability is
the ruled 12 / 18, UNSOURCED_CYCLASE_EDGE_PRECISION). It bears on the edge-gate arm and not on the tested propagation.
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

DEFAULT_TIERS_PATH = Path("configs/edge_prior_tiers.csv")
TEXT_MINED_REFERENCE_RESOURCES = ("ProtMapper",)
TEXT_MINED_TRANSCRIPTION_SOURCES = ("ExTRI_CollecTRI", "ExTRI2_CollecTRI2")
AGGREGATOR_SOURCES = ("CollecTRI", "CollecTRI2", "DoRothEA")
INTACT_ABSENCE_PSEUDO_COUNT = 1.0
UNDIRECTED_RELATIONS = ("binds",)  # a directed edge never takes the evidence of its reverse, which is another claim
DEFAULT_TEMPERING = 0.5
DEFAULT_COUNT_CAP = 2
PMID = re.compile(r"^\d{1,9}$")
BRENDA_REFERENCES = re.compile(r"\((\d+) references?")
CURATED_PMID = re.compile(r"PMID[ :]?(\d{4,9})")
# It reads one id per "PMID" prefix, which is how every curated source in configs/ writes them ("PMID 12345678" or
# "PMID:12345678"), checked on 26 December 2026: no row loses an id to it. It would miss the second and later ids of
# a list written under one prefix ("PMID 12345678, 23456789"), and the count below is a record count, so a miss
# would undercount silently. The pattern is deliberately NOT widened to accept lists, because a list is ambiguous
# with prose that follows an id with another number ("PMID 12345678, 2005" would read the year as an id). Instead
# the list form raises, so a curator who writes one gets told rather than silently under-counted.
CURATED_PMID_LIST = re.compile(r"PMIDs?\s*:?\s*\d{4,9}\s*[,;]\s*\d{4,9}")


def curated_pubmed_ids(evidence_source: str) -> set[str]:
    """The PubMed ids a curated edge's source names, refusing a list form CURATED_PMID would under-read."""
    listed = CURATED_PMID_LIST.search(evidence_source)
    if listed:
        raise ValueError(
            f"the curated evidence source {evidence_source!r} lists several PubMed ids under one PMID prefix "
            f"({listed.group(0)!r}); write each as its own \"PMID <id>\", since one prefix with a list cannot be "
            "told from an id followed by another number")
    return set(CURATED_PMID.findall(evidence_source))
class UndeclaredEvidenceSource(KeyError):
    """An evidence source whose kind no row of FAMILY_OF_EVIDENCE_SOURCE declares (decision 9.122, condition (2))."""


# Condition (2) of decision 9.122's ruling of 15 December 2026: "the string-prefix test is replaced by an explicit
# source-to-family table, a source in no row of it failing loudly rather than falling into 'other'". So every kind of
# evidence source the build emits is declared below and family_of raises on one that no row declares, instead of
# returning "other" and taking the edge out of the running for a label without saying so. The rows that read "other"
# give those sources the family they already had on 21 December 2026, when the table was written from the 395 distinct
# source strings of data/releases/v0.5/graph_full: the condition changes the mechanism and no edge's family, and
# tests/test_edge_evidence.py pins that every one of those 395 resolves as it did before. A kind whose prefix another
# row already covers with the same family is left out, so "Reactome regulator" is covered by "Reactome".
# Whether the three presynaptic-receptor kinds ("autoreceptor", "heteroreceptor" and "endogenous ligand (curated
# presynaptic receptors)") move to the curated family is the admission of the same ruling, which waits on the owner:
# the row describes them as "the 161 presynaptic-receptor edges, whose source string reads 'endogenous ligand (curated
# presynaptic receptors)'", which names one of the three kinds the build emits and a count no graph on disk holds
# (v0.5 carries 125 such edges, 36 of them under that string, and v0.4 carried none).
FAMILY_OF_EVIDENCE_SOURCE = (("OmniPath small_molecule_protein", "small_molecule"), ("OmniPath", "signalling"), ("CollecTRI", "transcription"),
                             ("BRENDA", "enzyme_regulation"), ("curated", "curated"),
                             # the metabolic and reaction layers, and the identifiers their edges are built from
                             ("Human-GEM", "other"), ("Reactome", "other"), ("UniProt binding site", "other"),
                             ("UniProt cofactor Mn", "other"), ("manganese extension", "other"), ("gene_protein_split", "other"),
                             # the membrane-potential layer: one row per pore class, and the pool-sensitivity coefficient
                             ("conductance of a mixed-cation pore at its own reversal potential", "other"),
                             ("conductance of a pore permeable to Ca2+ alone", "other"), ("conductance of a pore permeable to Cl- alone", "other"),
                             ("conductance of a pore permeable to K+ alone", "other"), ("conductance of a pore permeable to Na+ alone", "other"),
                             ("pump-clamped pool sensitivity times the linearised parallel-conductance coefficient", "other"),
                             ("ion moved across the plasma membrane", "other"), ("voltage-gated pore", "other"),
                             # channels and transporters named by what they do
                             ("ATP-gated cation channel", "other"), ("ER K+ counter-ion channel", "other"),
                             ("ER calcium leak through TMCO1", "other"), ("ER store depletion activates STIM", "other"),
                             ("L-type voltage-gated calcium channel", "other"), ("T-type voltage-gated calcium channel", "other"),
                             ("SR K+ counter-ion channel", "other"), ("endolysosomal K+ channel", "other"),
                             ("endolysosomal calcium release channel", "other"), ("epithelial sodium channel", "other"),
                             ("hyperpolarisation-activated cation channel", "other"), ("sodium leak channel", "other"),
                             ("store-operated calcium channel", "other"), ("voltage-gated sodium channel", "other"),
                             ("reverse transport through the transporter", "other"), ("VMAT2 substrate", "other"),
                             ("shared vesicular inhibitory amino acid transporter", "other"),
                             ("vesicular glutamate transporters 2 and 3", "other"), ("lysosomal release of cobalamin", "other"),
                             # vesicle filling and release
                             ("Ca2+-triggered exocytosis", "other"), ("vesicle lumen content released by exocytosis", "other"),
                             ("dopamine beta-hydroxylase inside the storage vesicle", "other"),
                             # the redox layer's accounting edges
                             ("NADP+ reduced", "other"), ("NADPH spent on reducing glutathione or thioredoxin", "other"),
                             ("antioxidant demand for NADPH", "other"), ("glutathione consumed", "other"),
                             ("glutathione produced", "other"), ("oxidant reduced by glutathione", "other"),
                             # the compound layer and the allele mechanisms
                             ("plasma carrier of the drug", "other"), ("enzyme that clears the drug", "other"),
                             ("drug mechanism", "other"), ("neomorphic allele mechanism", "other"), ("receptor expression", "other"),
                             # the presynaptic-receptor kinds, whose admission waits on the owner (see above)
                             ("autoreceptor", "other"), ("heteroreceptor", "other"),
                             ("endogenous ligand", "other"))
LABEL_FAMILIES = ("signalling", "transcription", "curated")  # the families whose curated kind can become an edge label (decision 9.63)
DEFAULT_LABEL_MINIMUM_RECORDS = 2  # "two or more independent records" (decision 9.63 (b))
DEFAULT_LABEL_MINIMUM_HUMAN_RECORDS = 1  # "corroborating evidence from humans" (the owner, 16 October 2026)
# Decision 9.70 (3), the knowledge-graph practices review's M3: a PubMed id behind more than this many signalling or
# transcription edges is a bulk paper (114 on v5, among them a review of ubiquitin-conjugating enzymes behind 13,735
# edges and the NetworKIN predictor's paper behind 7,166), and the label rule can count an edge's bulk papers as one
# record ("one") or not at all ("none") instead of one record each ("count", the rule of 9.63).
BULK_PAPER_EDGES = 100
BULK_PAPER_FAMILIES = ("signalling", "transcription")
BULK_PAPER_MODES = ("count", "one", "none")
DEFAULT_HUMAN_SHARE_ABOVE = 0.0  # a paper is human evidence when iCite's human score is above this
SPECIES_COLUMNS = ("human", "animal", "molecular_cellular")
# Decision 9.76: the tier row a transcription edge takes when its factor is below detection in every cell class
FACTOR_BELOW_DETECTION_KIND = "factor_below_detection"
FACTOR_BELOW_DETECTION_COLUMN = "factor_below_detection"
FACTOR_BELOW_DETECTION_FAMILY = "transcription"
NODE_BELOW_DETECTION_COLUMN = "expression_below_detection"  # the gene-node column graph/build_physiology_graph.py writes
# Decision 9.76 (21 October 2026): the tier row a transcription edge takes when every record it cites is non-human
NONHUMAN_ONLY_EVIDENCE_KIND = "nonhuman_only_evidence"
NONHUMAN_ONLY_EVIDENCE_COLUMN = "nonhuman_only_evidence"
DEFAULT_CURATED_EDGE_SPECIES_PATH = Path("docs/curated_edge_species.csv")
# Decision 9.97 (ruled 8 November 2026): the evidence status of each G-protein-to-adenylyl-cyclase edge, its own family
CYCLASE_EVIDENCE_FAMILY = "g_protein_cyclase"
CYCLASE_EVIDENCE_STATUS_COLUMN = "cyclase_evidence_status"
CYCLASE_EVIDENCE_STATUSES = ("supported", "contradicted", "unresolved", "weakly_sourced", "unsourced")
CYCLASE_EVIDENCE_EDGE_FAMILY = "signalling"  # the family of the edges the status is carried on (OmniPath's)
DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH = Path("configs/g_protein_cyclase_edge_evidence.csv")
# "the unsourced edges taking the measured precision of the rule that made them": 12 of the 18 Gi/o edges a source
# tested are supported (decision 9.97, the Fable reading of Sunahara et al. 1996 of 1 November 2026)
UNSOURCED_CYCLASE_EDGE_PRECISION = 12 / 18


@dataclass(frozen=True)
class EdgeTier:
    family: str
    kind: str
    prior_probability: float
    unit_strength: float
    note: str = ""


def read_edge_tiers(path: Path = DEFAULT_TIERS_PATH) -> dict[tuple[str, str], EdgeTier]:
    """configs/edge_prior_tiers.csv as {(family, kind): EdgeTier}; a family without rows is ungated."""
    tiers = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            probability, strength = float(row["prior_probability"]), float(row["unit_strength"])
            if not 0.0 < probability < 1.0 or strength < 0.0:
                raise ValueError(f"{path}: {row['family']} {row['kind']} needs a probability strictly inside (0, 1) and a strength >= 0")
            tiers[(row["family"].strip(), row["kind"].strip())] = EdgeTier(row["family"].strip(), row["kind"].strip(), probability, strength, row.get("note", ""))
    return tiers


def family_of(evidence_source: str) -> str:
    """The evidence family of a source string, by the longest prefix FAMILY_OF_EVIDENCE_SOURCE declares for it.

    Raises UndeclaredEvidenceSource for a source no row declares, which is condition (2) of decision 9.122's ruling of
    15 December 2026: a kind of source nobody has classified stops the build rather than becoming "other" quietly, since
    "other" is outside LABEL_FAMILIES and so withholds the edge from the labels without any record that it did. A new
    kind is declared in the table above, beside the kinds it belongs with; a kind that belongs in no evidence family is
    declared "other" there, which says so on purpose and is not the same as falling through to it.

    The longest matching prefix wins, so a kind may be declared beside a narrower one without regard to the order of the
    rows ("OmniPath small_molecule_protein" before or after "OmniPath" gives small_molecule either way). Until 21
    December 2026 the first matching row won and an unmatched source returned "other".
    """
    text = str(evidence_source)
    matched = [(len(prefix), family) for prefix, family in FAMILY_OF_EVIDENCE_SOURCE if text.startswith(prefix)]
    if not matched:
        raise UndeclaredEvidenceSource(
            f"no row of FAMILY_OF_EVIDENCE_SOURCE declares a family for the evidence source {text[:200]!r}; declare the "
            "kind in mechanistic_pathway_learning/graph/edge_evidence.py, with \"other\" where it belongs in no "
            "evidence family (decision 9.122, condition (2) of the ruling of 15 December 2026)")
    return max(matched)[1]


UNIPROT_ACCESSION = re.compile(r"^(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})(?:-\d+)?$")


def symbol_of(node_id: str) -> str:
    """GENE:X and PROTEIN:X -> X, with the accession suffix of a gene's second protein product (PROTEIN:CALCA:P01258)
    dropped; any other node id is returned as it is."""
    text = str(node_id)
    for prefix in ("GENE:", "PROTEIN:"):
        if text.startswith(prefix):
            name = text[len(prefix):]
            head, _, tail = name.rpartition(":")
            return head if head and UNIPROT_ACCESSION.match(tail) else name  # GENE:CHEBI:15996 keeps its whole name
    return text


def accession_of(node_id: str) -> str | None:
    """The UniProt accession a protein node names: its suffix (PROTEIN:CALCA:P01258) or its whole name (PROTEIN:A0A087WWS6)."""
    text = str(node_id)
    if not text.startswith("PROTEIN:"):
        return None
    for part in reversed(text[len("PROTEIN:"):].split(":")):
        if UNIPROT_ACCESSION.match(part):
            return part.split("-")[0]
    return None


def pmids_of(references: str, excluded_resources: tuple[str, ...] = ()) -> tuple[set[str], set[str]]:
    """(PubMed ids from the kept resources, PubMed ids from the excluded ones) of a 'Resource:PMID;...' cell."""
    kept, excluded = set(), set()
    if not isinstance(references, str):
        return kept, excluded
    for reference in references.split(";"):
        if ":" not in reference:
            continue
        resource, identifier = reference.split(":", 1)
        identifier = identifier.strip()
        if not PMID.match(identifier):
            continue
        (excluded if resource.strip() in excluded_resources else kept).add(canonical_pubmed_id(identifier))
    return kept, excluded


def canonical_pubmed_id(identifier) -> str:
    """A PubMed id as PubMed writes it, without leading zeros. OmniPath's CollecTRI table (read 14 December 2026)
    writes PMID 14966295 a second time as '014966295' on FOXO4 -> CCNG2; kept as written, the two spellings were two ids
    to every set of ids, so the edge cited the paper twice, and joined_pubmed_ids, which orders by the number, left the
    two in an order that changed from one run to the next."""
    return str(int(identifier))


def resources_of(sources) -> set[str]:
    """The resources of a 'SIGNOR;HPRD;...' cell."""
    return {source.strip() for source in str(sources).split(";") if source.strip()} if isinstance(sources, str) else set()


def joined_pubmed_ids(pubmed_ids) -> str:
    """PubMed ids as one ';'-joined cell in numeric order ('' for none), the form edge_evidence.parquet stores."""
    return ";".join(sorted({canonical_pubmed_id(identifier) for identifier in pubmed_ids}, key=int))


def split_pubmed_ids(cell) -> list[str]:
    """The PubMed ids of a ';'-joined cell, each as canonical_pubmed_id writes it; anything that is not an id is dropped."""
    return [canonical_pubmed_id(identifier) for identifier in cell.split(";") if PMID.match(identifier)] if isinstance(cell, str) and cell else []


def members(identifier: str) -> list[str]:
    """A complex 'A_B_C' (or 'COMPLEX:A_B_C') as its members; a single protein as itself; isoform suffixes dropped."""
    text = str(identifier)
    if text.startswith("COMPLEX:"):
        text = text[len("COMPLEX:"):]
    return [part.split("-")[0] if UNIPROT_ACCESSION.match(part) else part for part in text.split("_") if part]


def signalling_references(omnipath: pd.DataFrame) -> pd.DataFrame:
    """(source, target) -> curated and text-mined PubMed id sets, over OmniPath rows expanded to members, keyed by gene
    symbols and, where the table has them, by UniProt accessions too (a protein node named by accession matches there)."""
    records: dict[tuple[str, str], tuple[set[str], set[str], set[str]]] = {}
    has_accessions = "source" in omnipath.columns and "target" in omnipath.columns
    has_resources = "sources" in omnipath.columns
    for row in omnipath.itertuples(index=False):
        curated, text_mined = pmids_of(row.references, TEXT_MINED_REFERENCE_RESOURCES)
        resources = resources_of(row.sources) if has_resources else set()
        key_sets = [(members(row.source_genesymbol), members(row.target_genesymbol))]
        if has_accessions:
            key_sets.append((members(row.source), members(row.target)))
        for sources, targets in key_sets:
            for source in sources:
                for target in targets:
                    kept, mined, stated_by = records.setdefault((source, target), (set(), set(), set()))
                    kept |= curated
                    mined |= text_mined
                    stated_by |= resources
    return pd.DataFrame([{"family": "signalling", "source_symbol": source, "target_symbol": target, "curated_pmids": len(kept),
                          "text_mined_pmids": len(mined - kept), "text_mined_only": not kept and bool(mined),
                          "curated_pubmed_ids": joined_pubmed_ids(kept), "text_mined_pubmed_ids": joined_pubmed_ids(mined - kept),
                          "resources": ";".join(sorted(stated_by))}
                         for (source, target), (kept, mined, stated_by) in sorted(records.items())])


def transcription_references(collectri: pd.DataFrame) -> pd.DataFrame:
    """(TF, target) -> distinct PubMed ids, and whether every supporting resource is a text-mining layer."""
    records: dict[tuple[str, str], tuple[set[str], set[str]]] = {}
    for row in collectri.itertuples(index=False):
        pmids, _ = pmids_of(row.references)
        sources = resources_of(row.sources) - set(AGGREGATOR_SOURCES)
        for source in members(row.source_genesymbol):
            for target in members(row.target_genesymbol):
                kept, supporting = records.setdefault((source, target), (set(), set()))
                kept |= pmids
                supporting |= sources
    return pd.DataFrame([{"family": "transcription", "source_symbol": source, "target_symbol": target, "curated_pmids": len(pmids),
                          "text_mined_pmids": 0, "text_mined_only": bool(supporting) and supporting <= set(TEXT_MINED_TRANSCRIPTION_SOURCES),
                          "curated_pubmed_ids": joined_pubmed_ids(pmids), "text_mined_pubmed_ids": "", "resources": ";".join(sorted(supporting))}
                         for (source, target), (pmids, supporting) in sorted(records.items())])


def tempered(count, cap: int = DEFAULT_COUNT_CAP, exponent: float = DEFAULT_TEMPERING):
    return np.minimum(np.asarray(count, dtype=float), float(cap)) ** float(exponent)


def edge_evidence_table(edges: pd.DataFrame, references: pd.DataFrame, negative_pairs: set[frozenset[str]]) -> pd.DataFrame:
    """One row per graph edge, in edge order: family, kind, records (distinct PubMed ids or references), contested."""
    by_key = {(row.family, row.source_symbol, row.target_symbol): row for row in references.itertuples(index=False)} if len(references) else {}
    families, kinds, records, contested, pubmed, resources = [], [], [], [], [], []
    for edge in edges.itertuples(index=False):
        family = family_of(edge.evidence_source)
        source, target = symbol_of(edge.source_id), symbol_of(edge.target_id)
        kind, count, identifiers, stated_by = "none", 0, "", ""
        if family in ("signalling", "transcription"):
            undirected = str(edge.relation_type) in UNDIRECTED_RELATIONS  # a binding is one claim whichever way the build stored it
            row = None
            for first, second in ((source, target), (accession_of(edge.source_id) or source, accession_of(edge.target_id) or target)):
                row = by_key.get((family, first, second)) or (by_key.get((family, second, first)) if undirected else None)
                if row is not None:
                    break
            if row is None:
                kind = "unmatched"
            else:
                stated_by = str(getattr(row, "resources", "") or "")
                if row.text_mined_only:  # first: an ExTRI-only transcription edge carries PubMed ids that came from text mining
                    kind, count = "text_mined_only", int(row.text_mined_pmids or row.curated_pmids)
                    identifiers = str((getattr(row, "text_mined_pubmed_ids", "") if row.text_mined_pmids else getattr(row, "curated_pubmed_ids", "")) or "")
                elif row.curated_pmids > 0:
                    kind, count = "curated", int(row.curated_pmids)
                    identifiers = str(getattr(row, "curated_pubmed_ids", "") or "")
                else:
                    kind = "unreferenced"
        elif family == "enzyme_regulation":
            match = BRENDA_REFERENCES.search(str(edge.evidence_source))
            kind, count, stated_by = "in_vitro", int(match.group(1)) if match else 0, "BRENDA"
        elif family == "curated":
            found = curated_pubmed_ids(str(edge.evidence_source))
            kind, count, identifiers, stated_by = "curated", len(found), joined_pubmed_ids(found), str(edge.evidence_source)
        families.append(family)
        kinds.append(kind)
        records.append(count)
        contested.append(source != target and frozenset((source, target)) in negative_pairs)
        pubmed.append(identifiers)
        resources.append(stated_by)
    return pd.DataFrame({"family": families, "kind": kinds, "records": records, "contested": contested, "pubmed_ids": pubmed, "resources": resources},
                        index=edges.index)


def read_species(path: Path) -> pd.DataFrame:
    """The species scores experiments/fetch_icite_species.py cached, indexed by PubMed id (str): human, animal and
    molecular_cellular for each id iCite found."""
    table = pd.read_parquet(path)
    if "found" in table.columns:
        table = table[table["found"].astype(bool)]
    return table.assign(pmid=table["pmid"].astype(str)).drop_duplicates("pmid").set_index("pmid")[list(SPECIES_COLUMNS)]


def species_of_records(pubmed_ids: pd.Series, species: pd.DataFrame, human_share_above: float = DEFAULT_HUMAN_SHARE_ABOVE) -> pd.DataFrame:
    """Per edge, over its PubMed ids: how many iCite scored (species_known_records), how many are human evidence (human
    score above human_share_above: human_records), how many record animals and no human (animal_only_records), and each
    scored id with its human, animal and molecular/cellular scores ('11:0.20/0.00/0.80;...', pubmed_species), so that a
    reviewer of a closure sees the species paper by paper (decision 9.63 (c))."""
    known, human, animal_only, listed = [], [], [], []
    human_score, animal_score, cellular_score = species["human"].to_dict(), species["animal"].to_dict(), species["molecular_cellular"].to_dict()
    for cell in pubmed_ids:
        identifiers = [identifier for identifier in split_pubmed_ids(cell) if identifier in human_score]
        is_human = [float(human_score[identifier]) > human_share_above for identifier in identifiers]
        known.append(len(identifiers))
        human.append(int(sum(is_human)))
        animal_only.append(int(sum(1 for identifier, flag in zip(identifiers, is_human) if not flag and float(animal_score[identifier]) > 0.0)))
        listed.append(";".join(f"{identifier}:{float(human_score[identifier]):.2f}/{float(animal_score[identifier]):.2f}/{float(cellular_score[identifier]):.2f}"
                               for identifier in identifiers))
    return pd.DataFrame({"species_known_records": known, "human_records": human, "animal_only_records": animal_only, "pubmed_species": listed},
                        index=pubmed_ids.index)


def bulk_paper_ids(evidence: pd.DataFrame, threshold: int = BULK_PAPER_EDGES) -> set[str]:
    """The PubMed ids that stand behind more than threshold signalling or transcription edges of the table."""
    counts: dict[str, int] = {}
    for family, cell in zip(evidence["family"], evidence["pubmed_ids"]):
        if family in BULK_PAPER_FAMILIES:
            for identifier in split_pubmed_ids(cell):
                counts[identifier] = counts.get(identifier, 0) + 1
    return {identifier for identifier, count in counts.items() if count > threshold}


def records_with_bulk_papers(evidence: pd.DataFrame, mode: str, threshold: int = BULK_PAPER_EDGES) -> np.ndarray:
    """Each edge's record count with its bulk papers counted one each ("count", the table's own records), together as
    one record ("one") or not at all ("none"). Only the signalling and transcription families change, whose records
    are their distinct PubMed ids; every other family keeps its records."""
    if mode not in BULK_PAPER_MODES:
        raise ValueError(f"bulk paper mode must be one of {BULK_PAPER_MODES}")
    records = evidence["records"].to_numpy(dtype=float).copy()
    if mode == "count":
        return records
    bulk = bulk_paper_ids(evidence, threshold)
    for position, (family, cell) in enumerate(zip(evidence["family"], evidence["pubmed_ids"])):
        if family not in BULK_PAPER_FAMILIES:
            continue
        identifiers = split_pubmed_ids(cell)
        bulk_count = sum(identifier in bulk for identifier in identifiers)
        if bulk_count:
            records[position] = len(identifiers) - bulk_count + (1 if mode == "one" else 0)
    return records


def curated_edge_labels(evidence: pd.DataFrame, minimum_records: int = DEFAULT_LABEL_MINIMUM_RECORDS,
                        minimum_human_records: int = DEFAULT_LABEL_MINIMUM_HUMAN_RECORDS, minimum_sign_records: int | None = None,
                        exclude_disputed_signs: bool = False, bulk_papers: str = "count") -> np.ndarray:
    """Decision 9.63 (b) with the owner's human-evidence rule: True for an edge of a curated kind (LABEL_FAMILIES), not
    contested by an IntAct absence, with at least minimum_records independent records of which at least
    minimum_human_records are human evidence. Such an edge is an edge label: taken as known, with no gate.

    minimum_sign_records (decision 9.70, off by default): when given, a signed signalling or transcription edge is a
    label only if its sign itself rests on that many PubMed ids and, for a regulation, CollecTRI decided the sign from
    a paper (graph/sign_evidence.py), since a label's sign is one no gate can flip.

    exclude_disputed_signs (decision 9.72, off by default): a regulation whose two CollecTRI releases state opposite
    signs, or one of which states both, is not a label (graph/sign_evidence.py, sign_disputed).

    A transcription edge flagged factor_below_detection or nonhuman_only_evidence (decision 9.76) is never a label,
    whatever its records, and neither is an edge carrying a G-protein-to-cyclase evidence status (decision 9.97), whose
    family is there to estimate its reliability.

    bulk_papers (decision 9.70 (3), "count" by default): how an edge's bulk papers count toward minimum_records,
    records_with_bulk_papers."""
    if "human_records" not in evidence.columns:
        raise ValueError("the edge evidence table has no human_records column; rebuild it with experiments/build_edge_evidence.py, which reads the species "
                         "experiments/fetch_icite_species.py caches")
    records = records_with_bulk_papers(evidence, bulk_papers)
    labels = ((evidence["kind"] == "curated") & evidence["family"].isin(LABEL_FAMILIES) & ~evidence["contested"].astype(bool)
              & (evidence["human_records"] >= minimum_human_records)).to_numpy() & (records >= minimum_records)
    for column in (FACTOR_BELOW_DETECTION_COLUMN, NONHUMAN_ONLY_EVIDENCE_COLUMN):  # decision 9.76: neither is known to act in the human adult
        if column in evidence.columns:
            labels &= ~evidence[column].fillna(False).astype(bool).to_numpy()
    labels &= ~has_cyclase_evidence_status(evidence)  # decision 9.97: the status family estimates these edges' reliability
    if minimum_sign_records is not None:
        from mechanistic_pathway_learning.graph.sign_evidence import sign_is_evidenced

        labels &= sign_is_evidenced(evidence, minimum_sign_records)
    if exclude_disputed_signs:
        from mechanistic_pathway_learning.graph.sign_evidence import sign_is_undisputed

        labels &= sign_is_undisputed(evidence)
    return labels


def factor_below_detection_flags(evidence: pd.DataFrame, nodes: pd.DataFrame) -> np.ndarray:
    """Per edge of the evidence table (which carries source_id and family): True for a transcription edge whose factor's
    gene node carries expression_below_detection. The factor is matched by gene symbol, so the split graph's protein
    source (PROTEIN:X) reads its gene's flag; a graph built before the column exists gives False everywhere."""
    if NODE_BELOW_DETECTION_COLUMN not in nodes.columns or "gene_symbol" not in nodes.columns:
        return np.zeros(len(evidence), dtype=bool)
    genes = nodes[(nodes.node_type == "gene") & nodes.gene_symbol.notna()]
    flagged_symbols = set(genes.gene_symbol[genes[NODE_BELOW_DETECTION_COLUMN].fillna(False).astype(bool)].astype(str))
    is_transcription = (evidence["family"] == FACTOR_BELOW_DETECTION_FAMILY).to_numpy()
    factor = np.array([symbol_of(source) for source in evidence["source_id"]], dtype=object)
    return is_transcription & np.array([symbol in flagged_symbols for symbol in factor], dtype=bool)


def read_curated_edge_species(path: Path = DEFAULT_CURATED_EDGE_SPECIES_PATH) -> dict[tuple[str, str, str], set[str]]:
    """docs/curated_edge_species.csv as {(source symbol, target symbol, relation type): the PubMed ids the row covers}."""
    rows: dict[tuple[str, str, str], set[str]] = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (row["source_symbol"].strip(), row["target_symbol"].strip(), row["relation_type"].strip())
            rows.setdefault(key, set()).update(split_pubmed_ids(row["pubmed_ids"].strip()))
    return rows


def nonhuman_only_evidence_flags(evidence: pd.DataFrame, curated_species: dict[tuple[str, str, str], set[str]]) -> np.ndarray:
    """Per edge: True for a transcription edge of a curated row whose PubMed ids are all among the row's (an edge with no
    id is covered too, since the row is the only evidence read for it)."""
    flags = np.zeros(len(evidence), dtype=bool)
    if not curated_species or "source_id" not in evidence.columns:
        return flags
    for position, (family, source, target, relation, cell) in enumerate(zip(evidence["family"], evidence["source_id"], evidence["target_id"],
                                                                            evidence["relation_type"], evidence["pubmed_ids"])):
        if family != FACTOR_BELOW_DETECTION_FAMILY:
            continue
        covered = curated_species.get((symbol_of(source), symbol_of(target), str(relation)))
        if covered is not None and set(split_pubmed_ids(cell)) <= covered:
            flags[position] = True
    return flags


def read_cyclase_edge_evidence(path: Path = DEFAULT_CYCLASE_EDGE_EVIDENCE_PATH) -> dict[tuple[str, str], str]:
    """configs/g_protein_cyclase_edge_evidence.csv as {(G protein symbol, cyclase symbol): evidence status} (decision
    9.97). A status outside CYCLASE_EVIDENCE_STATUSES, or a pair named twice, raises."""
    statuses: dict[tuple[str, str], str] = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            pair = (row["g_protein_symbol"].strip(), row["cyclase_symbol"].strip())
            status = row["evidence_status"].strip()
            if status not in CYCLASE_EVIDENCE_STATUSES:
                raise ValueError(f"{path}: {pair} has evidence_status {status!r}, not one of {CYCLASE_EVIDENCE_STATUSES}")
            if pair in statuses:
                raise ValueError(f"{path}: {pair} is named twice")
            statuses[pair] = status
    return statuses


def cyclase_evidence_status(evidence: pd.DataFrame, statuses: dict[tuple[str, str], str]) -> np.ndarray:
    """Per edge of the evidence table (which carries source_id, target_id and relation_type): the decision 9.97 status
    of a signed signalling edge between a pair the table names, '' for every other edge. The pair is matched by gene
    symbol, so the split graph's protein nodes (PROTEIN:GNAS:P63092) read their gene's status, and on any relation but
    binds, so the edge carries it whether the build typed it g_alpha_regulates_effector or the ablation of decision 9.86
    left it activates or inhibits."""
    status = np.full(len(evidence), "", dtype=object)
    if not statuses or "source_id" not in evidence.columns:
        return status
    for position, (family, source, target, relation) in enumerate(zip(evidence["family"], evidence["source_id"], evidence["target_id"],
                                                                      evidence["relation_type"])):
        if family != CYCLASE_EVIDENCE_EDGE_FAMILY or str(relation) in UNDIRECTED_RELATIONS:
            continue
        status[position] = statuses.get((symbol_of(source), symbol_of(target)), "")
    return status


def has_cyclase_evidence_status(evidence: pd.DataFrame) -> np.ndarray:
    """True for an edge carrying a decision 9.97 status; False everywhere when the table has no such column."""
    if CYCLASE_EVIDENCE_STATUS_COLUMN not in evidence.columns:
        return np.zeros(len(evidence), dtype=bool)
    return evidence[CYCLASE_EVIDENCE_STATUS_COLUMN].fillna("").astype(str).ne("").to_numpy()


def tier_of_edge(row, tiers: dict[tuple[str, str], EdgeTier]) -> EdgeTier | None:
    """The tier an evidence row takes: for an edge carrying a G-protein-to-cyclase evidence status, the
    (g_protein_cyclase, status) row when the table has it (decision 9.97); for a transcription edge with a tier of its
    own kind, the (transcription, factor_below_detection) row when the edge is flagged so and the table has it, else the
    (transcription, nonhuman_only_evidence) row under the same conditions (decision 9.76); else the row of the edge's own
    family and kind; None when there is none (ungated)."""
    status = getattr(row, CYCLASE_EVIDENCE_STATUS_COLUMN, "")
    if isinstance(status, str) and status:
        cyclase_tier = tiers.get((CYCLASE_EVIDENCE_FAMILY, status))
        if cyclase_tier is not None:
            return cyclase_tier
    own = tiers.get((row.family, row.kind))
    if row.family == FACTOR_BELOW_DETECTION_FAMILY and own is not None:
        for column, kind in ((FACTOR_BELOW_DETECTION_COLUMN, FACTOR_BELOW_DETECTION_KIND), (NONHUMAN_ONLY_EVIDENCE_COLUMN, NONHUMAN_ONLY_EVIDENCE_KIND)):
            replacement = tiers.get((FACTOR_BELOW_DETECTION_FAMILY, kind))
            if bool(getattr(row, column, False)) and replacement is not None:
                return replacement
    return own


def edge_priors(evidence: pd.DataFrame, tiers: dict[tuple[str, str], EdgeTier], global_strength: float = 1.0, tempering: float = DEFAULT_TEMPERING,
                count_cap: int = DEFAULT_COUNT_CAP, absence_pseudo_count: float = INTACT_ABSENCE_PSEUDO_COUNT) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(gated, prior probability, pseudo-count) per edge. An edge is gated when its (family, kind) has a tier; an
    ungated edge carries NaN and 0. A record count of 0 still gives the tier's unit strength once (min(n, cap) is read
    as max(n, 1) so an unreferenced tier is not a zero prior); an IntAct absence is a Beta update on the gated edge.
    A transcription edge flagged factor_below_detection takes the (transcription, factor_below_detection) tier in
    place of its kind's when the table has one (tier_of_edge, decision 9.76), and an edge carrying a G-protein-to-cyclase
    evidence status the (g_protein_cyclase, status) tier (decision 9.97)."""
    gated = np.zeros(len(evidence), dtype=bool)
    probability = np.full(len(evidence), np.nan)
    strength = np.zeros(len(evidence))
    for position, row in enumerate(evidence.itertuples(index=False)):
        tier = tier_of_edge(row, tiers)
        if tier is None:
            continue
        count = global_strength * tier.unit_strength * float(tempered(max(int(row.records), 1), count_cap, tempering))
        alpha, beta = tier.prior_probability * count, (1.0 - tier.prior_probability) * count
        if row.contested:
            beta += global_strength * absence_pseudo_count
        gated[position] = True
        total = alpha + beta
        probability[position] = alpha / total if total > 0 else tier.prior_probability
        strength[position] = total
    return gated, probability, strength


def permute_edge_priors(gated: np.ndarray, probability: np.ndarray, strength: np.ndarray, relation: np.ndarray, random_seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """The control: the priors of the gated edges shuffled among the gated edges of the same relation, the wiring kept,
    so a relation keeps its distribution of priors and loses which edge holds which."""
    probability, strength = np.array(probability, copy=True), np.array(strength, copy=True)
    generator = np.random.default_rng(random_seed)
    relation = np.asarray(relation)
    for value in np.unique(relation[gated]):
        positions = np.flatnonzero(gated & (relation == value))
        order = generator.permutation(len(positions))
        probability[positions], strength[positions] = probability[positions][order], strength[positions][order]
    return probability, strength


def animal_only_evidence_by_icite(evidence: pd.DataFrame) -> np.ndarray:
    """The general rule that is reported and not applied (decision 9.76): a transcription edge with records, every one of
    them scored by iCite, none human and all recording animals. False everywhere when the table has no species columns."""
    needed = ("records", "species_known_records", "human_records", "animal_only_records")
    if any(column not in evidence.columns for column in needed) or "family" not in evidence.columns:
        return np.zeros(len(evidence), dtype=bool)
    records = evidence["records"].to_numpy(dtype=float)
    return ((evidence["family"] == FACTOR_BELOW_DETECTION_FAMILY).to_numpy() & (records > 0)
            & (evidence["species_known_records"].to_numpy(dtype=float) == records) & (evidence["human_records"].to_numpy(dtype=float) == 0)
            & (evidence["animal_only_records"].to_numpy(dtype=float) == records))


def summarise(evidence: pd.DataFrame, gated: np.ndarray, probability: np.ndarray, strength: np.ndarray) -> dict:
    by = evidence.assign(gated=gated, probability=probability, strength=strength).groupby(["family", "kind"])
    flagged = evidence[FACTOR_BELOW_DETECTION_COLUMN].fillna(False).astype(bool).to_numpy() if FACTOR_BELOW_DETECTION_COLUMN in evidence.columns \
        else np.zeros(len(evidence), dtype=bool)
    nonhuman = evidence[NONHUMAN_ONLY_EVIDENCE_COLUMN].fillna(False).astype(bool).to_numpy() if NONHUMAN_ONLY_EVIDENCE_COLUMN in evidence.columns \
        else np.zeros(len(evidence), dtype=bool)
    animal_only_by_icite = animal_only_evidence_by_icite(evidence)
    cyclase_status = evidence[CYCLASE_EVIDENCE_STATUS_COLUMN].fillna("").astype(str).to_numpy() if CYCLASE_EVIDENCE_STATUS_COLUMN in evidence.columns \
        else np.full(len(evidence), "", dtype=object)
    return {"edges": int(len(evidence)), "gated": int(gated.sum()), "contested": int(evidence.contested.sum()),
            "by_family_and_kind": {f"{family}:{kind}": {"edges": int(len(group)), "gated": int(group.gated.sum()),
                                                        "mean_prior": None if not group.gated.any() else float(group.probability[group.gated].mean()),
                                                        "mean_strength": float(group.strength.mean())}
                                   for (family, kind), group in by},
            FACTOR_BELOW_DETECTION_COLUMN: {"edges": int(flagged.sum()), "gated": int((flagged & gated).sum()),
                                            "mean_prior": None if not (flagged & gated).any() else float(np.nanmean(probability[flagged & gated])),
                                            "factors": int(evidence.loc[flagged, "source_id"].nunique()) if "source_id" in evidence.columns and flagged.any() else 0},
            NONHUMAN_ONLY_EVIDENCE_COLUMN: {"edges": int(nonhuman.sum()), "gated": int((nonhuman & gated).sum()),
                                            "mean_prior": None if not (nonhuman & gated).any() else float(np.nanmean(probability[nonhuman & gated])),
                                            "edges_every_record_animal_only_by_icite": int(animal_only_by_icite.sum())},
            CYCLASE_EVIDENCE_STATUS_COLUMN: {status: {"edges": int((cyclase_status == status).sum()), "gated": int(((cyclase_status == status) & gated).sum()),
                                                      "mean_prior": None if not ((cyclase_status == status) & gated).any()
                                                      else float(np.nanmean(probability[(cyclase_status == status) & gated]))}
                                             for status in CYCLASE_EVIDENCE_STATUSES}}
