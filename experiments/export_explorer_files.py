"""Write the CSV files the Physiology graph explorer reads (https://claude.ai/artifact/872Du1wymkhn3kY98JQ8n9) from one
graph directory of the build: nodes, edges, edge_codes, graph_info, node_classes, descriptors, evidence and constants.

The explorer is a page whose datasets each point at one uploaded CSV; swapping in the files this script writes replaces
what it shows. Written on 14 December 2026, when the converter that had written the explorer's v0.4 files (11 to 13
December 2026) was not in the repository or on this machine. It writes the same columns as those v0.4 files, which was
checked by running it on data/releases/v0.4/graph_full and comparing the output with the files the explorer held: the
remaining differences were the Human-GEM version (v2.1.1 here, v2.0.1 then), the HGNC download (the pinned 2 October
2026 set here, an 11 December download then), the last digit of brain_tpm in 320 rows and the wording of one source
cell. It adds the v5 node columns the explorer's page code reads (symbol, uniprot, body_tpm, hpa_region, cell_ncpm,
cell_known, below_detection).

What each file holds:
  nodes.csv         every column of nodes.parquet, with type coded (m metabolite, r reaction, g gene, p protein,
                    e protein_entity, v membrane_potential) and, for genes and proteins, the HGNC name, gene groups
                    and aliases; brain is left blank where brain_expression_known is false
  edges.csv         s and t as node row numbers, r the relation code and src the evidence-source code; a relation whose
                    edges carry both signs is split into code+ and code- (transcription always, as T+ and T-). With
                    --omnipath-resources, an OmniPath edge (codes O and M) is written only when one of the OmniPath
                    resources behind it is under an open licence (redistributable_omnipath_licence); the graph itself
                    keeps every edge (decision 9.164), and the classes and constants are computed on the whole graph.
                    That flag also writes res and pmid: the OmniPath resources that assert the pair and the PubMed ids
                    they cite, so the page can link the papers behind an edge (the owner, 24 December 2026). Both are
                    cut to what the licence gate allows: an edge is kept when ONE of its resources is open, so a kept
                    edge can carry refused ones, and those are named nowhere, nor are the papers only they cite.
                    Without the flag neither column is written
  edge_codes.csv    the readable name of every relation and source code
  graph_info.csv    version label, graph name, a note for the page header and the node type counts
  node_classes.csv  the class that sets a node's shape, the rule that matched and, for Human-GEM reactions, EC numbers
  descriptors.csv   raw RDKit properties of metabolites, GTEx maxima of genes and reactions (evaluate_gene_rule), EC
                    classes, and with --brain-table the model's own standardised blocks as bx_ (genes and reactions)
                    and px_ (proteins and protein_entity) columns
  evidence.csv      one row per evidence record and node it names in perturbation_nodes
  constants.csv     the constants of membrane_potential.py and compartment_resting_ph.py, each value recomputed by the
                    repository's own functions, worded by configs/explorer_constants_wording.csv

Usage, from the repository root (the inputs not named default to the files under data/raw):
  PYTHONPATH=. python experiments/export_explorer_files.py --graph-dir data/processed/graph_full_neuronal_split_binders \
      --version v0.5 --graph-name graph_full_neuronal_split_binders --note "<header note>" --out <directory> \
      --evidence data/processed/evidence_full_v5/evidence_records.parquet \
      --brain-table data/processed/node_descriptors/full_neuronal_split_descriptors_brain_expression.parquet \
      --omnipath-resources <a saved copy of https://omnipathdb.org/resources>

The v0.5 files the explorer showed from 14 December 2026 were written by that command without --omnipath-resources;
its edges.csv was replaced the same day by one written with it, from OmniPath's resource record read on 14 December
2026 at 16:07 UTC (saved by experiments/read_public_page.py, SHA-256 4064ee6eca41f1f2...).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph import compartment_resting_ph, membrane_potential
from mechanistic_pathway_learning.graph.build_physiology_graph import expand_complex
from mechanistic_pathway_learning.graph.edge_evidence import pmids_of
from mechanistic_pathway_learning.graph.brain_expression_descriptors import evaluate_gene_rule, gtex_brain_and_other_maximum
from mechanistic_pathway_learning.graph.node_descriptors import REACTION_PATTERN, metabolite_charges_from_sbml, physicochemical_properties
from mechanistic_pathway_learning.graph.human_gem_corrections import read_human_gem_metabolites
from mechanistic_pathway_learning.graph.tag_currency_metabolites import NEVER_CURRENCY_NAMES, normalised_names

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
TYPE_CODE = {"metabolite": "m", "reaction": "r", "gene": "g", "protein": "p", "protein_entity": "e",
             "membrane_potential": "v", "drug": "d", "allele": "a"}

# Relation codes: the v0.4 letters kept; a relation whose edges carry both signs in the graph is split into code+ and
# code- (transcription always, as in v0.4: T+ raises, T- lowers).
RELATION_CODE = {
    "substrate_of": ("S", "substrate of"), "product_of": ("P", "product of"), "catalyzed_by": ("C", "catalysed by"),
    "binds": ("B", "binds"), "activates": ("A", "activates"), "inhibits": ("I", "inhibits"),
    "regulates_transcription_of": ("T", "transcription of"), "encodes": ("E", "encodes"),
    "member_of": ("Mb", "member of"), "cofactor_of": ("Cf", "cofactor of"), "targets": ("Tg", "targets"),
    "couples_primary": ("Gp", "couples to (primary G protein)"), "couples_secondary": ("Gs", "couples to (secondary G protein)"),
    "g_alpha_regulates_effector": ("Ga", "G alpha regulates effector"),
    "g_beta_gamma_conditionally_stimulates_effector": ("Gb", "G beta-gamma conditionally stimulates effector"),
    "voltage_gates": ("Vg", "voltage gates"), "changes_ion_pool": ("Ip", "changes ion pool"),
    "driving_force": ("Df", "driving force on membrane potential"), "catalyzes_reverse_transport": ("Rt", "catalyses reverse transport"),
    "regulates_release": ("Rr", "regulates release"), "oxidatively_modifies": ("Ox", "oxidatively modifies"),
    "produces_oxidant": ("Po", "produces oxidant"), "changes_redox_pool": ("Rp", "changes redox pool"),
    "redox_capacity": ("Rc", "redox capacity"),
}
V04_SOURCE_CODE = {"OmniPath": ("O", "OmniPath"), "Human-GEM": ("H", "Human-GEM"), "CollecTRI": ("T", "CollecTRI"),
                   "Human-GEM GPR": ("G", "Human-GEM gene rule"), "OmniPath small_molecule_protein": ("M", "OmniPath small molecule")}

# OmniPath serves interactions from many resources, each under its own terms (docs/data_sources.md, the OmniPath row;
# decision 9.164: they bear on redistribution, not on the research). The explorer redistributes what it shows, so an
# OmniPath edge is written only when at least one resource behind it is under an open licence as OmniPath's own
# resource record (https://omnipathdb.org/resources) names it: a Creative Commons licence without the no-derivatives
# term, CC0, or one of these open-source licences. Everything else is left out: no-derivatives licences, terms of a
# resource's own (HPRD, ELM and those OmniPath calls "Unspecified NC-SA", which it marks academic only, and others such
# as "NAR Open Access"), and a resource the record does not list. The licences are OmniPath's record of them, not read
# at each provider.
OPEN_SOFTWARE_LICENCES = {"MIT", "BSD", "GPLv3", "LGPLv3", "Artistic-2.0", "DSL"}

GENE_GROUP_RULES = [  # (class, HGNC root group ids), in the order they are tried
    ("ligand-gated ion channel", [161]), ("voltage-gated ion channel", [178]), ("other ion channel", [177]),
    ("GPCR", [139]), ("receptor kinase", [320, 321]), ("nuclear receptor", [71]),
    ("transporter or pump", [752, 417, 1208, 1209, 1210, 1211, 1212]),
]
LIPID_MAPS_CATEGORY = {"FA": "fatty acyl", "GL": "glycerolipid", "GP": "glycerophospholipid", "SP": "sphingolipid",
                       "ST": "sterol lipid", "PR": "prenol lipid", "SL": "saccharolipid", "PK": "polyketide"}
EC_CLASS_NAME = {"1": "oxidoreductase", "2": "transferase", "3": "hydrolase", "4": "lyase", "5": "isomerase", "6": "ligase", "7": "translocase"}
CARBON = re.compile(r"C(?![a-z])")
EC_NUMBER = re.compile(r"ec-code/([0-9]+\.[0-9n.\-]+)")


def flag(value) -> str:
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return ""
    return "1" if bool(value) else "0"


def text(value) -> str:
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return ""
    return str(value)


def number(value, digits: int | None = None) -> str:
    if value is None or (isinstance(value, (float, np.floating)) and math.isnan(value)):
        return ""
    return repr(float(value)) if digits is None else repr(round(float(value), digits))


def significant(value, digits: int = 3) -> str:
    if value is None or (isinstance(value, (float, np.floating)) and math.isnan(value)):
        return ""
    return f"{float(value):.{digits}g}"


def hgnc_table(path: Path) -> pd.DataFrame:
    columns = ["symbol", "name", "gene_group", "gene_group_id", "alias_symbol", "prev_symbol", "ensembl_gene_id"]
    return pd.read_csv(path, sep="\t", dtype=str, usecols=columns).set_index("symbol")


def node_symbol(row) -> str:
    symbol = row.get("gene_symbol")
    if isinstance(symbol, str) and symbol:
        return symbol
    node_id = str(row["node_id"])
    for prefix in ("GENE:", "PROTEIN:"):
        if node_id.startswith(prefix):
            return node_id[len(prefix):]
    return ""


def export_nodes(nodes: pd.DataFrame, hgnc: pd.DataFrame) -> pd.DataFrame:
    rows = []
    has_v5_columns = "uniprot_entry" in nodes.columns
    for i, row in enumerate(nodes.to_dict("records")):
        code = TYPE_CODE.get(row["node_type"], row["node_type"])
        description = gene_group = aliases = ""
        if code in ("g", "p"):
            symbol = node_symbol(row)
            if symbol in hgnc.index:
                record = hgnc.loc[symbol]
                if isinstance(record, pd.DataFrame):
                    record = record.iloc[0]
                description = text(record["name"])
                gene_group = "; ".join(text(record["gene_group"]).split("|")) if text(record["gene_group"]) else ""
                aliases = " ".join(part for field in ("alias_symbol", "prev_symbol") for part in text(record[field]).split("|") if part)
        out = {
            "i": i, "id": row["node_id"], "type": code, "name": text(row["display_name"]), "description": description,
            "gene_group": gene_group, "aliases": aliases, "comp": text(row.get("compartment")), "subsystem": text(row.get("subsystem")),
            "brain": flag(row.get("brain_expressed")) if bool(row.get("brain_expression_known")) else "", "brain_tpm": number(row.get("brain_median_tpm_max"), 3),
            "currency": flag(row.get("is_currency")), "metabolic": flag(row.get("in_metabolic_layer")),
            "reversible": flag(row.get("reversible")), "transport": flag(row.get("is_transport")), "degree": int(row["degree"]),
            "ensembl": text(row.get("ensembl_gene_id")), "base_metabolite": text(row.get("base_metabolite_id")),
            "gene_rule": text(row.get("gene_reaction_rule")), "brain_known": flag(row.get("brain_expression_known")),
        }
        if has_v5_columns:
            out.update({
                "symbol": text(row.get("gene_symbol")), "uniprot": text(row.get("uniprot_entry")),
                "body_tpm": number(row.get("body_median_tpm_max"), 3), "hpa_region": number(row.get("hpa_brain_region_max"), 3),
                "cell_ncpm": number(row.get("cell_class_ncpm_max"), 3), "cell_known": flag(row.get("cell_class_expression_known")),
                "below_detection": flag(row.get("expression_below_detection")),
            })
        rows.append(out)
    return pd.DataFrame(rows)


def relation_codes(edges: pd.DataFrame) -> dict[tuple[str, float], tuple[str, str]]:
    """(relation, sign) -> (code, readable name)."""
    codes = {}
    for relation, signs in edges.groupby("relation_type")["sign"].apply(lambda s: sorted(set(s.dropna()))).items():
        base_code, base_name = RELATION_CODE.get(relation, (relation, relation.replace("_", " ")))
        split = relation == "regulates_transcription_of" or (1.0 in signs and -1.0 in signs)
        for sign in signs or [float("nan")]:
            if relation == "regulates_transcription_of":
                codes[(relation, sign)] = ("T+", "raises transcription of") if sign > 0 else ("T-", "lowers transcription of")
            elif split:
                codes[(relation, sign)] = (base_code + ("+" if sign > 0 else "-"), base_name + (", raises" if sign > 0 else ", lowers"))
            else:
                codes[(relation, sign)] = (base_code, base_name)
    return codes


def source_codes(edges: pd.DataFrame) -> dict[str, tuple[str, str]]:
    codes = {}
    counts = edges["evidence_source"].fillna("").value_counts()
    spare = 0
    for source in counts.index:
        if source in V04_SOURCE_CODE:
            codes[source] = V04_SOURCE_CODE[source]
        else:
            spare += 1
            codes[source] = (f"s{spare}", source if source else "(no source stated)")
    return codes


def export_edges(edges: pd.DataFrame, row_of_node: dict[str, int],
                 resources_by_edge: list[set[str]] | None = None,
                 pubmed_by_edge: list[set[str]] | None = None):
    """The edge table, and the code table that decodes its relation and source columns. With resources_by_edge and
    pubmed_by_edge, aligned row for row to `edges`, two more columns name the OmniPath resources that assert the
    pair and the PubMed ids they cite, both already cut to what the licence gate allows."""
    relation_code = relation_codes(edges)
    source_code = source_codes(edges)
    relation_column = [relation_code[(relation, sign)][0] for relation, sign in zip(edges["relation_type"], edges["sign"])]
    source_column = [source_code[source][0] for source in edges["evidence_source"].fillna("")]
    table = pd.DataFrame({"s": edges["source_id"].map(row_of_node), "t": edges["target_id"].map(row_of_node),
                          "r": relation_column, "src": source_column})
    if table[["s", "t"]].isna().any().any():
        raise ValueError("an edge names a node that is not in the node file")
    table[["s", "t"]] = table[["s", "t"]].astype(int)
    if resources_by_edge is not None:
        table["res"] = ["; ".join(sorted(entry)) for entry in resources_by_edge]
    if pubmed_by_edge is not None:
        table["pmid"] = ["; ".join(sorted(entry, key=int)) for entry in pubmed_by_edge]
    code_rows = [{"kind": "rel", "code": code, "name": name} for code, name in sorted(set(relation_code.values()))]
    code_rows += [{"kind": "src", "code": code, "name": name} for code, name in sorted(set(source_code.values()), key=lambda pair: (len(pair[0]) > 1, pair[0]))]
    return table, pd.DataFrame(code_rows)


def redistributable_omnipath_licence(record: dict | None) -> tuple[bool, str]:
    """Whether one OmniPath resource's licence, as OmniPath's resource record gives it, lets the explorer show its
    edges, and why (see OPEN_SOFTWARE_LICENCES)."""
    if record is None:
        return False, "not in OmniPath's resource record"
    licence = record.get("license") or {}
    name = licence.get("name") or ""
    if licence.get("sharing") == "noderiv" or re.search(r"\bND\b", name.replace("-", " ")):
        return False, f"no derivatives ({name})"
    if name.startswith("CC") or name in OPEN_SOFTWARE_LICENCES:
        return True, name
    return False, f"terms of its own ({name}; OmniPath purpose {licence.get('purpose')})"


def read_omnipath_columns(path: Path, keys: list[str], column: str) -> pd.DataFrame:
    """`keys` and `column` of an OmniPath table, with `column` empty where the file does not carry it. A download made
    before the explorer asked for references has the sources column and not the references one, and an export that
    stops on that would lose the whole page rather than one of its links."""
    present = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False, nrows=0).columns
    table = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False,
                        usecols=keys + ([column] if column in present else []))
    if column not in present:
        table[column] = ""
    return table[keys + [column]]


def omnipath_edge_resources(edges: pd.DataFrame, gene_to_protein: pd.DataFrame | None, interactions_path: Path,
                            small_molecule_path: Path, metabolites_path: Path,
                            column: str = "sources") -> list[set[str] | None]:
    """The OmniPath `column` cell behind each edge, split on ";", read back from the interaction files the graph was
    built from (None for an edge OmniPath did not give). `column` is "sources" for the resources that assert the
    pair and "references" for its 'Resource:PMID' entries, which carry the resource so that a paper can be kept
    or dropped with it. build_signaling_layer makes one edge per pair of complex members, a binds edge in
    both directions; the gene-protein split then moves them to protein nodes, which can stand for several genes (the
    histone H4 genes are PROTEIN:H4C14) and a gene node can name several symbols ("CCL3L1; CCL3L3"). So a protein
    edge collects the resources of every pair of its nodes' symbols. A pair found in neither direction stays empty."""
    symbols_of_node: dict[str, set[str]] = defaultdict(set)
    if gene_to_protein is not None:
        for gene_node, protein_node in zip(gene_to_protein["gene_node_id"], gene_to_protein["protein_node_id"]):
            symbols_of_node[protein_node].update(gene_node.split(":", 1)[1].split("; "))

    def symbols(node: str) -> set[str]:
        if node in symbols_of_node:
            return symbols_of_node[node]
        return set(node.split(":", 1)[1].split("; ")) if ":" in node else {node}

    pair_resources: dict[tuple[str, str], set[str]] = defaultdict(set)
    interactions = read_omnipath_columns(interactions_path, ["source_genesymbol", "target_genesymbol"], column)
    for source_field, target_field, cell in interactions.itertuples(index=False):
        resources = {entry for entry in cell.split(";") if entry}
        for source in expand_complex(source_field):
            for target in expand_complex(target_field):
                pair_resources[(source, target)] |= resources
    small_molecule_resources: dict[tuple[str, str], set[str]] = defaultdict(set)
    small_molecules = read_omnipath_columns(small_molecule_path, ["source", "target_genesymbol"], column)
    for pubchem_id, target_field, cell in small_molecules.itertuples(index=False):
        for target in expand_complex(target_field):
            small_molecule_resources[(pubchem_id, target)] |= {entry for entry in cell.split(";") if entry}
    # As build_small_molecule_layer reads it: corrections applied, the PubChem id as text.
    metabolites = read_human_gem_metabolites(metabolites_path, dtype=str, keep_default_na=False)
    pubchem_of = {species: (pubchem or "").strip() for species, pubchem in
                  zip(metabolites["mets"], metabolites.get("metPubChemID", pd.Series([""] * len(metabolites))))}

    resources_by_edge: list[set[str] | None] = []
    for source_id, target_id, relation, evidence_source in zip(edges["source_id"], edges["target_id"], edges["relation_type"],
                                                               edges["evidence_source"].fillna("")):
        if evidence_source == "OmniPath":
            pairs = [(a, b) for a in symbols(source_id) for b in symbols(target_id)]
            found = set().union(*[pair_resources.get(pair, set()) for pair in pairs])
            if relation == "binds" or not found:  # a binds edge was written both ways; a relation the build retyped
                found |= set().union(*[pair_resources.get((b, a), set()) for a, b in pairs])
            resources_by_edge.append(found)
        elif evidence_source == "OmniPath small_molecule_protein":
            pubchem_id = pubchem_of.get(source_id, "")
            resources_by_edge.append(set().union(*[small_molecule_resources.get((pubchem_id, b), set()) for b in symbols(target_id)]))
        else:
            resources_by_edge.append(None)
    return resources_by_edge


def omnipath_redistribution_mask(resources_by_edge: list[set[str] | None], licence_records: dict) -> tuple[np.ndarray, dict]:
    """Keep every edge that is not OmniPath's, and an OmniPath edge with at least one resource whose licence
    redistributable_omnipath_licence accepts; an OmniPath edge whose resources were not found is left out. The report
    counts, for each resource, the edges left out that it stood behind (an edge counts once under each of its
    resources)."""
    keep = np.ones(len(resources_by_edge), dtype=bool)
    verdicts: dict[str, tuple[bool, str]] = {}
    left_out_by_resource: Counter = Counter()
    omnipath_edges = left_out = not_found = 0
    for k, resources in enumerate(resources_by_edge):
        if resources is None:
            continue
        omnipath_edges += 1
        if not resources:
            keep[k] = False
            not_found += 1
            continue
        for resource in resources:
            if resource not in verdicts:
                verdicts[resource] = redistributable_omnipath_licence(licence_records.get(resource))
        if not any(verdicts[resource][0] for resource in resources):
            keep[k] = False
            left_out += 1
            left_out_by_resource.update(resources)
    report = {"omnipath_edges": omnipath_edges, "left_out": left_out + not_found, "left_out_resources_not_found": not_found,
              # the explorer names only these beside an edge: a kept edge needs one open resource, so it can still
              # carry resources the gate refused, and naming those would publish what the gate exists to withhold
              "redistributable_resources": sorted(resource for resource, verdict in verdicts.items() if verdict[0]),
              "left_out_by_resource": {resource: {"edges": count, "licence": verdicts[resource][1]}
                                       for resource, count in left_out_by_resource.most_common()}}
    return keep, report


def hgnc_roots(families_dir: Path, hgnc: pd.DataFrame) -> tuple[dict[str, set[int]], dict[int, str]]:
    family = pd.read_csv(families_dir / "family.csv", dtype=str)
    hierarchy = pd.read_csv(families_dir / "hierarchy.csv", dtype=str)
    parents = defaultdict(set)
    for parent, child in zip(hierarchy["parent_fam_id"].astype(int), hierarchy["child_fam_id"].astype(int)):
        parents[child].add(parent)
    ancestors_cache: dict[int, set[int]] = {}

    def ancestors(group: int) -> set[int]:
        if group not in ancestors_cache:
            found, stack = {group}, [group]
            while stack:
                for parent in parents[stack.pop()]:
                    if parent not in found:
                        found.add(parent)
                        stack.append(parent)
            ancestors_cache[group] = found
        return ancestors_cache[group]

    groups_of_symbol = {}
    for symbol, ids in hgnc["gene_group_id"].dropna().items():
        groups_of_symbol[symbol] = set().union(*(ancestors(int(group)) for group in str(ids).split("|") if group.strip().isdigit()))
    names = dict(zip(family["id"].astype(int), family["name"]))
    return groups_of_symbol, names


def human_gem_metabolites(human_gem_dir: Path) -> pd.DataFrame:
    table = pd.read_csv(human_gem_dir / "metabolites.tsv", sep="\t", dtype=str)
    return table.drop_duplicates("metsNoComp").set_index("metsNoComp")


def reaction_ec_numbers(sbml_text: str) -> dict[str, list[str]]:
    matches = list(REACTION_PATTERN.finditer(sbml_text))
    numbers = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(sbml_text)
        block_end = sbml_text.find("</reaction>", match.start(), end)
        found = EC_NUMBER.findall(sbml_text, match.start(), block_end if block_end > 0 else end)
        numbers[match.group(1)] = list(dict.fromkeys(found))
    return numbers


def export_node_classes(nodes: pd.DataFrame, edges: pd.DataFrame, hgnc: pd.DataFrame, families_dir: Path,
                        human_gem_dir: Path, ec_numbers: dict[str, list[str]], version: str) -> pd.DataFrame:
    groups_of_symbol, group_name = hgnc_roots(families_dir, hgnc)
    metabolites = human_gem_metabolites(human_gem_dir)
    node_type = dict(zip(nodes["node_id"], nodes["node_type"]))
    transcription_sources = set(edges.loc[edges["relation_type"] == "regulates_transcription_of", "source_id"])
    transcription_source_names = {}
    for source, evidence in edges.loc[edges["relation_type"] == "regulates_transcription_of", ["source_id", "evidence_source"]].itertuples(index=False):
        transcription_source_names.setdefault(source, evidence)
    catalysis = edges[edges["relation_type"] == "catalyzed_by"]
    catalysed_reaction_source = {}
    for source, target, evidence in catalysis[["source_id", "target_id", "evidence_source"]].itertuples(index=False):
        for node, other in ((target, source), (source, target)):
            if node_type.get(node) == "reaction" and node_type.get(other) in ("gene", "protein", "protein_entity"):
                catalysed_reaction_source.setdefault(node, evidence)
    catalysts = {}
    for source, target, evidence in catalysis[["source_id", "target_id", "evidence_source"]].itertuples(index=False):
        for node, other in ((source, target), (target, source)):
            if node_type.get(other) == "reaction" and node_type.get(node) in ("gene", "protein"):
                catalysts.setdefault(node, evidence)
    encoded = edges[edges["relation_type"] == "encodes"]
    proteins_of_gene, gene_of_protein = defaultdict(list), {}
    for gene, protein in encoded[["source_id", "target_id"]].itertuples(index=False):
        proteins_of_gene[gene].append(protein)
        gene_of_protein[protein] = gene
    rows = []
    for i, row in enumerate(nodes.to_dict("records")):
        kind, node_id = row["node_type"], row["node_id"]
        node_class, basis, ec = "", "", ""
        if kind in ("gene", "protein"):
            symbol = node_symbol(row)
            groups = groups_of_symbol.get(symbol, set())
            for candidate, roots in GENE_GROUP_RULES:
                matched = [root for root in roots if root in groups]
                if matched:
                    node_class, basis = candidate, "HGNC group: " + group_name.get(matched[0], str(matched[0]))
                    break
            if not node_class:
                partners = proteins_of_gene.get(node_id, []) if kind == "gene" else []
                own_or_partner = [node_id] + partners
                tf = next((node for node in own_or_partner if node in transcription_sources), None)
                enzyme = next((node for node in own_or_partner if node in catalysts), None)
                if tf is not None:
                    source = transcription_source_names.get(tf, "")
                    via = "" if tf == node_id else f" through its protein {tf}"
                    node_class, basis = "transcription factor", f"source of a {source} transcription edge in {version}{via}"
                elif enzyme is not None:
                    source = catalysts.get(enzyme, "")
                    via = "" if enzyme == node_id else f" through its protein {enzyme}"
                    node_class, basis = "enzyme", f"catalyses a reaction in {version} ({source}){via}"
                else:
                    node_class = "other gene"
        elif kind == "metabolite":
            base = text(row.get("base_metabolite_id"))
            if node_id.startswith("NEURON_"):
                node_class, basis = "ion pool or store", f"a NEURON_ pool id ({node_id})"
            elif node_id.startswith("REDOX_"):
                node_class, basis = "redox pool", f"a REDOX_ pool id ({node_id})"
            elif (normalised_names(row["display_name"]) | normalised_names(node_id)) & NEVER_CURRENCY_NAMES:
                node_class, basis = "neurotransmitter", "on the repository transmitter list (NEVER_CURRENCY_NAMES)"
            else:
                record = metabolites.loc[base] if base in metabolites.index else None
                inchi = text(record["metInChI"]) if record is not None else ""
                formula = inchi.split("/")[1] if inchi.startswith("InChI=") and "/" in inchi else ""
                lipid_id = text(record["metLipidMapsID"]).split(";")[0].strip() if record is not None else ""
                if formula and not CARBON.search(formula):
                    node_class, basis = "inorganic", f"Human-GEM InChI formula {formula} has no carbon"
                elif bool(row.get("is_currency")):
                    node_class, basis = "currency metabolite", f"tagged currency in {version}"
                elif lipid_id.startswith("LM"):
                    category = LIPID_MAPS_CATEGORY.get(lipid_id[2:4], "lipid")
                    node_class, basis = "lipid", f"Human-GEM LIPID MAPS id {lipid_id} ({category})"
                else:
                    node_class = "other metabolite"
        elif kind == "reaction":
            numbers = ec_numbers.get(node_id, [])
            if numbers:
                classes = list(dict.fromkeys(EC_CLASS_NAME.get(number.split(".")[0], number.split(".")[0]) for number in numbers))
                ec = "; ".join(numbers) + " (" + ", ".join(classes) + ")"
            if text(row.get("subsystem")) == "Exchange/demand reactions":
                node_class, basis = "exchange or demand", "Human-GEM subsystem Exchange/demand reactions"
            elif bool(row.get("is_transport")):
                node_class, basis = "transport", f"transport flag in {version}"
            elif text(row.get("gene_reaction_rule")):
                node_class, basis = "gene-catalysed", f"has a gene rule in {version}"
            elif node_id in catalysed_reaction_source:
                node_class, basis = "gene-catalysed", f"has a catalysis edge in {version} ({catalysed_reaction_source[node_id]}), no gene rule"
            else:
                node_class, basis = "no gene assigned", f"empty gene rule in {version}"
        elif kind == "protein_entity":
            node_class, basis = "Reactome complex or set", "node type protein_entity"
        elif kind == "membrane_potential":
            node_class, basis = "membrane potential", "node type membrane_potential"
        else:
            node_class, basis = kind, f"node type {kind}"
        rows.append({"i": i, "node_class": node_class, "basis": basis, "ec": ec})
    return pd.DataFrame(rows)


def export_descriptors(nodes: pd.DataFrame, human_gem_dir: Path, sbml_text: str, ec_numbers: dict[str, list[str]], gtex_path: Path,
                       hgnc: pd.DataFrame, brain_table: Path | None) -> pd.DataFrame:
    metabolites = human_gem_metabolites(human_gem_dir)
    charges = metabolite_charges_from_sbml(sbml_text)
    from rdkit import Chem, RDLogger
    from rdkit.Chem import Crippen, Descriptors, Lipinski, rdMolDescriptors
    RDLogger.DisableLog("rdApp.*")
    metabolite_values = {}
    for base, smiles in metabolites["metSmiles"].items():
        has_smiles = isinstance(smiles, str) and bool(smiles)
        partial = has_smiles and "*" in smiles
        molecule = Chem.MolFromSmiles(smiles) if has_smiles and not partial else None
        values = {"net_charge": number(charges.get(base, float("nan"))) if base in charges else "",
                  "has_structure": "1" if molecule is not None else "0", "partial_structure": "1" if partial else "0"}
        if molecule is not None and physicochemical_properties(smiles) is not None:
            values.update({
                "molecular_weight": number(Descriptors.MolWt(molecule), 2), "logp": number(Crippen.MolLogP(molecule), 2),
                "polar_surface_area": number(rdMolDescriptors.CalcTPSA(molecule), 1),
                "hydrogen_bond_donors": str(Lipinski.NumHDonors(molecule)), "hydrogen_bond_acceptors": str(Lipinski.NumHAcceptors(molecule)),
                "rotatable_bonds": str(rdMolDescriptors.CalcNumRotatableBonds(molecule)), "rings": str(rdMolDescriptors.CalcNumRings(molecule)),
            })
        metabolite_values[base] = values
    gtex = gtex_brain_and_other_maximum(gtex_path)

    ensembl_of_symbol = hgnc["ensembl_gene_id"].dropna().to_dict()

    def gene_values(ensembl: str, symbol: str):
        # by the node's Ensembl identifier, or, where GTEx holds none for it, the one HGNC gives the symbol; a reaction's
        # gene rule is read by its Ensembl identifiers alone
        ensembl = ensembl if ensembl in gtex.index else ensembl_of_symbol.get(symbol, "")
        if ensembl in gtex.index:
            return float(gtex.at[ensembl, "gtex_brain_max"]), float(gtex.at[ensembl, "gtex_other_max"])
        return float("nan"), float("nan")

    brain_by_gene = gtex["gtex_brain_max"].astype(float).to_dict()
    other_by_gene = gtex["gtex_other_max"].astype(float).to_dict()
    # The model's own descriptor table (standardised values, one row per node in the graph's order): its gene and
    # reaction brain-expression blocks become bx_ columns and its protein block px_ columns.
    brain_columns, protein_columns, brain = [], [], None
    if brain_table is not None:
        brain = pd.read_parquet(brain_table)
        if not (brain.index == nodes["node_id"]).all():
            raise ValueError(f"{brain_table} is not in the node order of the graph")
        brain_columns = [c[len("gene_brain_"):] for c in brain.columns if c.startswith("gene_brain_")]
        protein_columns = [c[len("protein_"):] for c in brain.columns if c.startswith("protein_")]
        brain_values = brain.to_numpy()
        position = {column: index for index, column in enumerate(brain.columns)}
    rows = []
    for i, row in enumerate(nodes.to_dict("records")):
        kind, node_id = row["node_type"], row["node_id"]
        out = {"i": i}
        if kind == "metabolite":
            out.update(metabolite_values.get(text(row.get("base_metabolite_id")), {}))
        elif kind == "gene":
            brain_value, other_value = gene_values(text(row.get("ensembl_gene_id")), node_symbol(row))
            out.update({"gtex_brain_max": number(brain_value, 2), "gtex_other_max": number(other_value, 2)})
        elif kind == "reaction":
            rule = text(row.get("gene_reaction_rule"))
            out.update({"gtex_brain_max": number(evaluate_gene_rule(rule, brain_by_gene), 2) if rule else "",
                        "gtex_other_max": number(evaluate_gene_rule(rule, other_by_gene), 2) if rule else ""})
            numbers = ec_numbers.get(node_id, [])
            classes = sorted({number.split(".")[0] for number in numbers})
            out.update({"ec_classes": " ".join(classes), "has_ec": "1" if classes else "0"})
        if kind in ("gene", "reaction") and "hpa_brain_region_max" in nodes.columns:
            out.update({"hpa_brain_region_max": number(row.get("hpa_brain_region_max"), 3),
                        "cell_class_ncpm_max": number(row.get("cell_class_ncpm_max"), 3)})
        if brain is not None and kind in ("gene", "reaction"):
            prefix = "gene_brain_" if kind == "gene" else "reaction_brain_"
            for name in brain_columns:
                out["bx_" + name] = significant(brain_values[i, position[prefix + name]], 3)
        if brain is not None and kind in ("protein", "protein_entity"):
            for name in protein_columns:
                out["px_" + name] = significant(brain_values[i, position["protein_" + name]], 3)
        rows.append(out)
    columns = ["i", "molecular_weight", "logp", "net_charge", "polar_surface_area", "hydrogen_bond_donors", "hydrogen_bond_acceptors",
               "rotatable_bonds", "rings", "has_structure", "partial_structure", "gtex_brain_max", "gtex_other_max", "ec_classes", "has_ec"]
    if "hpa_brain_region_max" in nodes.columns:
        columns += ["hpa_brain_region_max", "cell_class_ncpm_max"]
    columns += ["bx_" + name for name in brain_columns] + ["px_" + name for name in protein_columns]
    return pd.DataFrame(rows).reindex(columns=columns).fillna("")


def export_evidence(records: pd.DataFrame, row_of_node: dict[str, int]) -> tuple[pd.DataFrame, dict]:
    rows, unmapped_nodes, records_without_node = [], Counter(), 0
    for record in records.to_dict("records"):
        mapped = 0
        for node_id, sign, share in json.loads(record["perturbation_nodes"]):
            if node_id not in row_of_node:
                unmapped_nodes[str(node_id).split(":")[0]] += 1
                continue
            mapped += 1
            rows.append({
                "i": row_of_node[node_id], "perturbation": record["perturbation_label"], "ptype": record["perturbation_type"],
                "symptom": str(record["symptom"]).replace("_", " "), "relation": record["relation"], "class": record["evidence_class"],
                "grade": record["grade"], "weight": number(record["weight"]), "sign": str(int(sign)) if float(sign).is_integer() else str(sign),
                "share": number(share), "reports": int(record["report_count"]) if pd.notna(record["report_count"]) else "",
                "reliability": number(record["reliability_posterior"], 4) if pd.notna(record["reliability_posterior"]) else "",
                "diseases": text(record["disease_identifiers"]),
            })
        records_without_node += mapped == 0
    return pd.DataFrame(rows), {"records": len(records), "rows": len(rows), "records_with_no_node_in_graph": records_without_node,
                                "node_mentions_not_in_graph_by_prefix": dict(unmapped_nodes)}


def export_constants(nodes: pd.DataFrame, edges: pd.DataFrame, row_of_node: dict[str, int], wording: pd.DataFrame,
                     version: str) -> tuple[pd.DataFrame, list[str]]:
    """The constants of membrane_potential.py and compartment_resting_ph.py, each value recomputed from the current code
    and each row worded (constant, unit, kind, source, where) by the wording table.

    Ion rows go on the ion's metabolite node and on its neuronal pool (NEURON_ id) where the graph holds them; pore rows
    go on every gene and protein whose symbol the current prefix rule (mixed_pore_class_of_gene) gives a mixed-cation
    pore class. A pore's conductance weight is checked against the graph's driving_force edges into VM_c, and its
    source cell says whether the graph carries it.
    """
    notes = []
    mp, ph = membrane_potential, compartment_resting_ph
    ion_of_base = {"MAM02519": "Na+", "MAM02200": "K+", "MAM01442": "Cl-", "MAM01413": "Ca2+"}
    rows = wording.fillna("").to_dict("records")
    global_values = {
        "TEMPERATURE_KELVIN": mp.TEMPERATURE_KELVIN, "GAS_CONSTANT_JOULES_PER_KELVIN_MOLE": mp.GAS_CONSTANT_JOULES_PER_KELVIN_MOLE,
        "FARADAY_CONSTANT_COULOMBS_PER_MOLE": mp.FARADAY_CONSTANT_COULOMBS_PER_MOLE,
        "thermal_voltage_millivolts()": round(mp.thermal_voltage_millivolts(), 2),
        "REPORTED_RESTING_POTENTIAL_MILLIVOLTS": mp.REPORTED_RESTING_POTENTIAL_MILLIVOLTS,
        "resting_potential_millivolts()": round(mp.resting_potential_millivolts(), 1),
        "passive_resting_potential_millivolts()": round(mp.passive_resting_potential_millivolts(), 1),
        "THALAMIC_RELAY_CALCIUM_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE": mp.THALAMIC_RELAY_CALCIUM_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE,
        "CIS_GOLGI_PH": ph.CIS_GOLGI_PH, "TRANS_GOLGI_NETWORK_PH": ph.TRANS_GOLGI_NETWORK_PH,
    }

    def symbol_of(row) -> str:
        return row["where"].split(" ", 1)[1] if " " in row["where"] else row["where"]

    def ion_value(ion: str, compartment: str, symbol: str):
        if symbol == "RESTING_CONCENTRATION_MILLIMOLAR":
            return mp.RESTING_CONCENTRATION_MILLIMOLAR[(ion, compartment)]
        if symbol == "nernst_potential_millivolts()":
            return round(mp.nernst_potential_millivolts(ion), 1)
        if symbol == "LEAK_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE":
            return mp.LEAK_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE[ion]
        if symbol == "CALCIUM_RESTING_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE":
            return mp.CALCIUM_RESTING_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE
        if symbol == "conductance_share()":
            return round(mp.conductance_share(ion), 3)
        if symbol == "PUMP_CLAMPED_POOL_SENSITIVITY":
            return mp.PUMP_CLAMPED_POOL_SENSITIVITY[ion]
        raise KeyError(f"no recomputation for the ion constant {symbol}")

    out = []
    for row in rows:
        wording_cells = {column: row[column] for column in ("constant", "unit", "kind", "source", "where")}
        if row["scope"] == "global":
            if symbol_of(row) not in global_values:
                raise KeyError(f"no recomputation for the global constant {symbol_of(row)}")
            out.append({"applies_to": "global", "i": "", "value": global_values[symbol_of(row)], **wording_cells})
        elif row["scope"] == "comp":
            letter = row["key"]
            value = ph.RESTING_PH_BY_COMPARTMENT[letter][0] if symbol_of(row) == "RESTING_PH_BY_COMPARTMENT" else ph.HELA_IMAGED_PH[letter]
            out.append({"applies_to": "comp:" + letter, "i": "", "value": value, **wording_cells})
    for row in rows:
        if row["scope"] != "ion":
            continue
        wording_cells = {column: row[column] for column in ("constant", "unit", "kind", "source", "where")}
        metabolite_id = row["key"]
        value = ion_value(ion_of_base[metabolite_id[:8]], metabolite_id[8:], symbol_of(row))
        placed = [node_id for node_id in (metabolite_id, "NEURON_" + metabolite_id) if node_id in row_of_node]
        if not placed:
            notes.append(f"{row['constant']}: neither {metabolite_id} nor NEURON_{metabolite_id} is in the graph")
        for node_id in placed:
            out.append({"applies_to": "", "i": row_of_node[node_id], "value": value, **wording_cells})

    pore_rows = [row for row in rows if row["scope"] == "pore"]
    generic = {row["constant"]: row for row in pore_rows if not row["key"]}
    permeability_row = {row["key"]: row for row in pore_rows if row["key"]}
    order = ["Pore class", "P_K/P_Na, permeability ratio", "E_rev, pore reversal potential",
             "Conductance edge weight into the membrane potential"]
    graph_weights = {round(float(weight), 2) for weight in
                     edges.loc[(edges["relation_type"] == "driving_force") & (edges["target_id"] == "VM_c"), "weight"].dropna()}
    for node in nodes[nodes["node_type"].isin(["gene", "protein"])].to_dict("records"):
        pore_class = mp.mixed_pore_class_of_gene(node_symbol(node))
        if pore_class is None:
            continue
        if pore_class not in permeability_row:
            raise KeyError(f"configs/explorer_constants_wording.csv has no permeability row for the pore class {pore_class}")
        permeability = mp.MIXED_PORE_PERMEABILITIES[pore_class]
        weight = round(mp.mixed_pore_weight_millivolts(permeability), 2)
        values = {
            "Pore class": pore_class,
            "P_K/P_Na, permeability ratio": round(permeability["K+"] / permeability["Na+"], 3),
            "E_rev, pore reversal potential": round(mp.mixed_pore_reversal_potential_millivolts(permeability), 1),
            "Conductance edge weight into the membrane potential": weight,
        }
        for constant in order:
            row = permeability_row[pore_class] if constant.startswith("P_K/P_Na") else generic[constant]
            wording_cells = {column: row[column] for column in ("constant", "unit", "kind", "source", "where")}
            if constant.startswith("Conductance edge weight"):
                carried = weight in graph_weights
                wording_cells["source"] += (f"; the weight of a driving_force edge into VM_c in {version}" if carried
                                            else f"; no driving_force edge into VM_c in {version} carries it")
            out.append({"applies_to": "", "i": row_of_node[node["node_id"]], "value": values[constant], **wording_cells})
    table = pd.DataFrame(out)[["applies_to", "i", "constant", "value", "unit", "kind", "source", "where"]]
    table["value"] = [(str(int(value)) if value.is_integer() else repr(value)) if isinstance(value, float) else value
                      for value in table["value"]]
    return table, notes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--graph-dir", type=Path, required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--graph-name", required=True)
    parser.add_argument("--note", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--hgnc", type=Path, default=REPOSITORY_ROOT / "data/raw/hgnc/hgnc_complete_set.txt")
    parser.add_argument("--hgnc-families", type=Path, default=REPOSITORY_ROOT / "data/raw/hgnc/genefamily",
                        help="the directory holding HGNC's family.csv and hierarchy.csv")
    parser.add_argument("--human-gem", type=Path, default=REPOSITORY_ROOT / "data/raw/Human-GEM/model")
    parser.add_argument("--gtex", type=Path, default=REPOSITORY_ROOT / "data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz")
    parser.add_argument("--evidence", type=Path, help="an evidence_records.parquet; without it no evidence.csv is written")
    parser.add_argument("--brain-table", type=Path, help="the graph's descriptor table, for the bx_ and px_ columns")
    parser.add_argument("--wording", type=Path, default=REPOSITORY_ROOT / "configs/explorer_constants_wording.csv")
    parser.add_argument("--omnipath-resources", type=Path,
                        help="a saved copy of https://omnipathdb.org/resources; with it, OmniPath edges whose resources are "
                             "all under terms that do not allow redistribution are left out of edges.csv")
    parser.add_argument("--omnipath-interactions", type=Path, default=REPOSITORY_ROOT / "data/raw/omnipath/omnipath_interactions.tsv")
    parser.add_argument("--omnipath-small-molecule", type=Path, default=REPOSITORY_ROOT / "data/raw/omnipath/small_molecule_protein.tsv")
    arguments = parser.parse_args()
    arguments.out.mkdir(parents=True, exist_ok=True)
    nodes = pd.read_parquet(arguments.graph_dir / "nodes.parquet")
    edges = pd.read_parquet(arguments.graph_dir / "edges.parquet")
    hgnc = hgnc_table(arguments.hgnc)
    row_of_node = {node_id: i for i, node_id in enumerate(nodes["node_id"])}
    sbml_text = (arguments.human_gem / "Human-GEM.xml").read_text(encoding="utf-8")
    ec_numbers = reaction_ec_numbers(sbml_text)
    report = {}

    node_table = export_nodes(nodes, hgnc)
    node_table.to_csv(arguments.out / "nodes.csv", index=False)
    shown_edges, shown_resources, shown_pubmed = edges, None, None
    if arguments.omnipath_resources is not None:
        licence_text = arguments.omnipath_resources.read_bytes()
        gene_to_protein_path = arguments.graph_dir / "gene_to_protein.parquet"
        gene_to_protein = pd.read_parquet(gene_to_protein_path) if gene_to_protein_path.exists() else None
        omnipath_files = (arguments.omnipath_interactions, arguments.omnipath_small_molecule,
                          arguments.human_gem / "metabolites.tsv")
        resources_by_edge = omnipath_edge_resources(edges, gene_to_protein, *omnipath_files)
        keep, licence_report = omnipath_redistribution_mask(resources_by_edge, json.loads(licence_text))
        licence_report["resource_record_sha256"] = hashlib.sha256(licence_text).hexdigest()
        report["omnipath_licences"] = licence_report
        shown_edges = edges[keep]
        # The papers behind an edge, for the explorer to link (the owner, 24 December 2026). OmniPath writes a
        # reference as 'Resource:PMID', so a paper is kept or dropped with the resource that cites it, and only the
        # resources the licence gate passed are named: a kept edge needs one open resource and may carry refused ones.
        references_by_edge = omnipath_edge_resources(edges, gene_to_protein, *omnipath_files, column="references")
        allowed = set(licence_report["redistributable_resources"])
        shown_resources, shown_pubmed = [], []
        for row in np.flatnonzero(keep):
            resources = resources_by_edge[row] or set()
            shown_resources.append(resources & allowed)
            kept_ids, _ = pmids_of("; ".join(sorted(references_by_edge[row] or set())),
                                   tuple(sorted(resources - allowed)))
            shown_pubmed.append(kept_ids)
    edge_table, edge_codes = export_edges(shown_edges, row_of_node, shown_resources, shown_pubmed)
    edge_table.to_csv(arguments.out / "edges.csv", index=False)
    edge_codes.to_csv(arguments.out / "edge_codes.csv", index=False)
    counts = nodes["node_type"].value_counts()
    pd.DataFrame([("version", arguments.version), ("graph", arguments.graph_name), ("note", arguments.note),
                  ("node_types", "; ".join(f"{kind} {count}" for kind, count in counts.items()))],
                 columns=["key", "value"]).to_csv(arguments.out / "graph_info.csv", index=False)
    classes = export_node_classes(nodes, edges, hgnc, arguments.hgnc_families, arguments.human_gem, ec_numbers, arguments.version)
    classes.to_csv(arguments.out / "node_classes.csv", index=False)
    report["node_classes"] = classes.merge(node_table[["i", "type"]], on="i").groupby(["type", "node_class"]).size().to_dict()
    descriptors = export_descriptors(nodes, arguments.human_gem, sbml_text, ec_numbers, arguments.gtex, hgnc, arguments.brain_table)
    descriptors.to_csv(arguments.out / "descriptors.csv", index=False)
    if arguments.evidence is not None:
        evidence, evidence_report = export_evidence(pd.read_parquet(arguments.evidence), row_of_node)
        evidence.to_csv(arguments.out / "evidence.csv", index=False)
        report["evidence"] = evidence_report
    wording = pd.read_csv(arguments.wording, dtype=str, keep_default_na=False)
    constants, notes = export_constants(nodes, edges, row_of_node, wording, arguments.version)
    constants.to_csv(arguments.out / "constants.csv", index=False)
    report["constants_rows"] = len(constants)
    report["constants_notes"] = notes
    report["edge_codes"] = len(edge_codes)
    report_text = json.dumps({key: ({str(k): v for k, v in value.items()} if isinstance(value, dict) else value)
                              for key, value in report.items()}, indent=1, default=str)
    (arguments.out / "export_report.json").write_text(report_text)
    print(report_text)


if __name__ == "__main__":
    main()
