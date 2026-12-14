"""Brain region and brain cell-class expression as node descriptors, for genes and for the reactions they catalyse.

The graphs' own node tables carry the GTEx brain value and, on the full graphs, the largest cell-class value of each gene
(cell_class_ncpm_max, build_physiology_graph.load_cell_class_expression), but no column per brain region or per cell
class. This module gives both as two descriptor blocks in the convention of node_descriptors.py (one block per node type,
zero outside it, so the encoder's input layer acts as one linear map per node type and nothing is learned per node). It
adds no nodes and no edges. Cell classes enter propagation as per-node weights (brain_expression_weights.py), not as
copies of the graph.

Columns, per gene (log1p of the expression value, standardised over the nodes of the block's type that have a value):
  - gtex_brain_max and gtex_other_max: the largest GTEx v10 median TPM over the 13 brain tissues, and over every other
    tissue, so a peripheral anchor such as PAH (2.7 TPM in brain, 272 elsewhere) is told apart from a gene absent
    everywhere;
  - region_<name>: Human Protein Atlas consensus nTPM in each brain region of rna_brain_region_hpa (13 regions in the
    release read until 23 November 2026, 11 in the release used since, decision 9.155);
  - class_<name>: Human Protein Atlas single-nucleus nCPM (rna_single_nuclei_cell_type of HPA version 26.0, pinned since
    13 December 2026 under decision 9.155, and from 27 November to 13 December 2026 the unlisted
    rna_single_nuclei_cluster_type of the same release, whose 48 types it shares and which come from the adult human
    brain atlas of Siletti et al. 2023), the largest value over the cluster types of each of 17 cell classes in CELL_CLASS_OF_CLUSTER_TYPE: the
    owner's rulings of 3 and 4 December 2026 under 9.155 (6) to (13), type by type in
    docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md, section 7. 46 of the 48 types take a class and two take
    none (CLUSTER_TYPES_IN_NO_CLASS). The types are pooled at all, where the version closest to physiology is one column
    per type, for the numerical reason 9.155 records with its ruling: keeping the column count low for the training
    perturbations. purkinje_neuron is the one class not built from HPA's types alone: hpa_cell_class_table gives it HPA's
    11 Purkinje nuclei, and the class 9.155 (13) rules, the plain mean of those and the other 31 nuclei of atlas cluster
    314, is formed from that column by siletti_cluster_classes.brain_cell_class_table, which the build scripts read.
    Three classes are HPA types for which an atlas cluster stood before (ATLAS_CLUSTER_RECORDED_BESIDE_CLASS). History:
    until 23 November 2026 the release read named 34 cluster types, grouped into 10 classes by the atlas's
    superclusters, and an 11th, class_dopaminergic_neuron, came from atlas cluster 395 put on HPA's scale against HPA's
    "splatter" type (experiments/build_dopaminergic_expression.py), because none of those 34 types was dopaminergic
    (SLC6A3 peaked at 0.6 nCPM); since 4 December 2026 the class is HPA's "dopaminergic" type (9.155 (8)) and the build
    no longer runs that step;
  - has_expression: 1 when the gene (or a gene in the reaction's rule) is in the HPA region table.

Reactions take their value from the Human-GEM gene rule, minimum over "and" (every subunit is needed) and maximum over
"or" (any isozyme suffices). Machado and Herrgård 2014 (doi:10.1371/journal.pcbi.1003580), surveying methods that put
expression into metabolic models: "the expression level of reactions catalyzed by enzyme complexes ([AND] operator) is set
to the minimum expression level of the associated genes, and the expression level of reactions catalyzed by isozymes ([OR]
operator) is set to either the maximum or the sum" (operator names bracketed where the retrieved text dropped them). The maximum is used here so one high isozyme is not outweighed by
several silent ones. The same survey found that "for many conditions, the predictions obtained by simple flux balance
analysis using growth maximization and parsimony criteria are as good or better than those obtained using methods that
incorporate transcriptomic data", so expression is not assumed to help; the slice arm measures it. Genes absent from a
table are skipped inside the rule; a rule with no known gene gives a missing value, which becomes 0 (the mean) with
has_expression at 0.

Which row of a source table a gene node reads (since 14 December 2026). Each source table (GTEx, the HPA regions, the
HPA classes) is read on its own: a gene node takes its own Ensembl id when that table holds it, else the first id its
symbol resolves to, through the symbol maps given in order, that the table holds (gene_node_ensembl_ids with held_ids).
A gene node whose own id a table lacks under that id but holds under another (SLC37A4: ENSG00000281500 in Human-GEM,
ENSG00000137700 in HPA) also gets an alias row in that table (add_identifier_aliases), so a Human-GEM rule naming the own
id reads the value its gene node reads. Until 14 December 2026 a gene node took one id for every table, its own when it
had one and else its symbol's through the HPA region table's map, so a gene whose own id one table lacked had no value
there although the table held it under another id; the graph's cell_class_expression_known already fell back to the
symbol (build_physiology_graph.gene_node_values), so the descriptors and the graph disagreed on SLC37A4, MKKS and NOX5. For genes expressed at a few nCPM, which cell class ranks first is noise: in the release read until
23 November 2026, TH ranked medium spiny neurons first among the HPA classes, at low counts.
"""
from __future__ import annotations

import re
import zipfile
from collections.abc import Sequence
from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.node_descriptors import standardise

GTEX_BRAIN_TISSUE_PREFIX = "Brain_"
# The class of each cluster type of the HPA release pinned since 27 November 2026 (decision 9.155, parts (6) to (13),
# ruled 3 and 4 December 2026; the reasons type by type are in docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md,
# section 7). Until 4 December 2026 the keys were the 34 cluster types of the release read until 23 November 2026.
CELL_CLASS_OF_CLUSTER_TYPE = {
    # glutamatergic: the ten types that continue the earlier release's keys, then the five of 9.155 (6), question A, by
    # transmitter, then the vglut3 neuron of (7), which is atlas cluster 396
    "forebrain projection neurons": "excitatory_neuron", "forebrain excitatory": "excitatory_neuron",
    "ca1-3 excitatory": "excitatory_neuron", "ca4 excitatory": "excitatory_neuron",
    "dentate gyrus excitatory": "excitatory_neuron", "thalamic projection neurons": "excitatory_neuron",
    "cerebellar granular cells": "excitatory_neuron", "upper rhombic lip-derived neurons": "excitatory_neuron",
    "lower rhombic lip-derived neurons": "excitatory_neuron", "hypothalamic vglut2+ neurons": "excitatory_neuron",
    "subcortical vglut2+ excitatory": "excitatory_neuron", "brainstem vglut2+ excitatory": "excitatory_neuron",
    "pvalb+ excitatory neurons": "excitatory_neuron", "spinal peptidergic excitatory neurons": "excitatory_neuron",
    "other excitatory neurons": "excitatory_neuron",
    "vglut3 neuron": "excitatory_neuron",
    "mge derived interneuron": "cortical_interneuron", "cge derived interneurons": "cortical_interneuron",
    # the msn-like neurons of (7) with the striatal medium spiny neurons
    "medium spiny neurons (msn)": "medium_spiny_neuron", "msn-like neurons": "medium_spiny_neuron",
    # GABAergic and glycinergic outside the cortex and the striatum: two continuing types, then the three of (6),
    # question A. The 31 Purkinje nuclei of atlas cluster 314 that are not in HPA's Purkinje type sit, diluted, in
    # "tfap2b+ inhibitory" and so in this class (9.155 (13), disclosed beside the class)
    "midbrain derived inhibitory neurons": "other_inhibitory_neuron", "tfap2b+ inhibitory": "other_inhibitory_neuron",
    "midbrain–hindbrain inhibitory neurons": "other_inhibitory_neuron",  # an en dash, as the file spells it
    "lamp5+ glycinergic inhibitory": "other_inhibitory_neuron", "other inhibitory": "other_inhibitory_neuron",
    # (13): HPA's part of the class; siletti_cluster_classes.brain_cell_class_table completes the class with the atlas
    "cerebellar purkinje cells": "purkinje_neuron",
    # (8) and (9): HPA's own types, the atlas cluster that stood for each recorded in ATLAS_CLUSTER_RECORDED_BESIDE_CLASS;
    # "noradrenergic" is HPA's "LC Noradrenergic", so the class is the locus coeruleus
    "dopaminergic": "dopaminergic_neuron", "noradrenergic": "noradrenergic_neuron", "monoaminergic": "histaminergic_neuron",
    # (11): three classes new with this release
    "cholinergic": "cholinergic_neuron", "orexinergic": "orexinergic_neuron", "neurosecretory": "neurosecretory_neuron",
    # (7): the residual class, which holds this type alone
    "other neuron": "other_neuron",
    "astrocytes": "astrocyte", "bergmann glia": "astrocyte",
    "oligodendrocytes": "oligodendrocyte_lineage", "oligodendrocyte progenitor cells": "oligodendrocyte_lineage",
    "microglia": "immune", "macrophages & monocytes": "immune", "lymphocytes": "immune",
    "vascular endothelial cells": "vascular", "pericytes": "vascular", "vascular smooth muscle cells": "vascular",
    "fibroblasts": "vascular",
    "ependymal cells": "ependymal_choroid", "choroid plexus epithelial cells": "ependymal_choroid",
}
# The two cluster types of that release pooled into no class, each with the part of 9.155 that rules it.
# hpa_cell_class_table leaves their rows out; a type in neither mapping is refused.
CLUSTER_TYPES_IN_NO_CLASS = {
    "serotonergic": "9.155 (10): a third of HPA's type is an amygdala cluster that is not serotonergic; serotonergic_neuron "
                    "stays atlas cluster 397 (siletti_cluster_classes)",
    "schwann cells": "9.155 (12): Schwann cells are not a class (the owner: \"Schwann cells are peripheral only so not needed\")",
}
# The classes 9.155 (8) and (9) build from HPA's own type, each with the atlas cluster that stood for it before, recorded
# and not read: dopaminergic cluster 395 (experiments/build_dopaminergic_expression.py, until 4 December 2026);
# noradrenergic cluster 398 (siletti_cluster_classes, until 4 December 2026), no longer a member, so the medullary A1,
# A2, C1 and C2 neurons it held are modelled in excitatory_neuron through "brainstem vglut2+ excitatory" and lose their
# catecholaminergic identity, the less physiological version 9.155 (9) records with its justification; and
# histaminergic cluster 432, which item 37b ruled the class until 9.155 (8).
ATLAS_CLUSTER_RECORDED_BESIDE_CLASS = {"dopaminergic_neuron": 395, "noradrenergic_neuron": 398, "histaminergic_neuron": 432}
RULE_TOKEN = re.compile(r"\(|\)|\band\b|\bor\b|[^\s()]+")


def read_zipped_table(path: Path) -> pd.DataFrame:
    with zipfile.ZipFile(path) as archive:
        with archive.open(archive.namelist()[0]) as handle:
            return pd.read_csv(handle, sep="\t")


# HPA's single-nucleus per-type table, pinned since 13 December 2026 to version 26.0's listed file (decision 9.155's
# addition of 7 December 2026); until then the pin was the unlisted rna_single_nuclei_cluster_type.tsv.zip (b24e46d4).
DEFAULT_HPA_CELL_TYPE_PATH = Path("data/raw/hpa/rna_single_nuclei_cell_type/rna_single_nuclei_cell_type.tsv.zip")
HPA_TYPE_COLUMN = "Cluster type"  # the name the build reads the type column by
HPA_TYPE_COLUMN_OF_VERSION_26 = "Cell type"


def read_hpa_cell_type_table(path: Path) -> pd.DataFrame:
    """HPA's single-nucleus per-type table with its type column named "Cluster type", the name the build reads.

    Version 26.0's file (rna_single_nuclei_cell_type.tsv.zip, pinned since 13 December 2026) calls the column
    "Cell type"; the file pinned before it (rna_single_nuclei_cluster_type.tsv.zip) called it "Cluster type". The two
    hold the same 48 types and 19,580 genes (docs/data_sources.md). A table with both columns, or with neither, is
    refused."""
    table = read_zipped_table(path)
    has_old, has_new = HPA_TYPE_COLUMN in table.columns, HPA_TYPE_COLUMN_OF_VERSION_26 in table.columns
    if has_old == has_new:
        raise ValueError(f"{path}: expected exactly one of the columns {HPA_TYPE_COLUMN!r} and {HPA_TYPE_COLUMN_OF_VERSION_26!r}, "
                         f"found {list(table.columns)}")
    return table.rename(columns={HPA_TYPE_COLUMN_OF_VERSION_26: HPA_TYPE_COLUMN})


def gtex_symbol_to_ensembl(gct_path: Path) -> dict[str, str]:
    """Symbol to Ensembl id over GTEx's Description and Name columns (version suffix dropped), unambiguous symbols only."""
    table = pd.read_csv(gct_path, sep="\t", skiprows=2, usecols=["Name", "Description"])
    return unambiguous_symbol_to_ensembl(table["Description"], table["Name"].astype(str).str.split(".").str[0])


def gtex_brain_and_other_maximum(gct_path: Path) -> pd.DataFrame:
    """Ensembl-indexed largest median TPM over the GTEx brain tissues and over every other tissue."""
    table = pd.read_csv(gct_path, sep="\t", skiprows=2)
    tissue_columns = [column for column in table.columns if column not in ("Name", "Description")]
    brain_columns = [column for column in tissue_columns if column.startswith(GTEX_BRAIN_TISSUE_PREFIX)]
    other_columns = [column for column in tissue_columns if column not in brain_columns]
    if not brain_columns or not other_columns:
        raise ValueError(f"{gct_path} needs both brain ({GTEX_BRAIN_TISSUE_PREFIX}) and other tissue columns")
    result = pd.DataFrame({
        "ensembl_gene_id": table["Name"].astype(str).str.split(".").str[0],
        "gtex_brain_max": table[brain_columns].max(axis=1).astype(float),
        "gtex_other_max": table[other_columns].max(axis=1).astype(float),
    })
    return result.groupby("ensembl_gene_id").max()


def hpa_region_table(region_table: pd.DataFrame) -> pd.DataFrame:
    """Ensembl-indexed nTPM per brain region, columns region_<name with underscores>."""
    wide = region_table.pivot_table(index="Gene", columns="Brain region", values="nTPM", aggfunc="max")
    wide.columns = ["region_" + str(name).replace(" ", "_") for name in wide.columns]
    return wide.rename_axis("ensembl_gene_id")


def hpa_cell_class_table(cluster_table: pd.DataFrame) -> pd.DataFrame:
    """Ensembl-indexed largest nCPM over the cluster types of each cell class, columns class_<class>.

    The rows of a type in CLUSTER_TYPES_IN_NO_CLASS are left out; a type in neither mapping is refused, naming it. The
    purkinje_neuron column is HPA's 11 Purkinje nuclei alone, not yet the class 9.155 (13) rules
    (siletti_cluster_classes.brain_cell_class_table forms that)."""
    unknown = set(cluster_table["Cluster type"].unique()) - set(CELL_CLASS_OF_CLUSTER_TYPE) - set(CLUSTER_TYPES_IN_NO_CLASS)
    if unknown:
        raise ValueError(f"cluster types with no cell class: {sorted(unknown)}")
    pooled = cluster_table[cluster_table["Cluster type"].isin(CELL_CLASS_OF_CLUSTER_TYPE)]
    with_class = pooled.assign(cell_class=pooled["Cluster type"].map(CELL_CLASS_OF_CLUSTER_TYPE))
    wide = with_class.pivot_table(index="Gene", columns="cell_class", values="nCPM", aggfunc="max")
    wide.columns = ["class_" + str(name) for name in wide.columns]
    return wide.rename_axis("ensembl_gene_id")


def cluster_types_not_held(cluster_table: pd.DataFrame) -> list[str]:
    """The cluster types decision 9.155 rules on (a class each, or none) that the table does not hold, sorted. A release
    that drops or renames one would otherwise build without it and with no error, since hpa_cell_class_table refuses only
    a type it does not know."""
    ruled = set(CELL_CLASS_OF_CLUSTER_TYPE) | set(CLUSTER_TYPES_IN_NO_CLASS)
    return sorted(ruled - set(cluster_table["Cluster type"].unique()))


def counts_per_million(counts: pd.Series) -> pd.Series:
    return counts.astype(float) / float(counts.sum()) * 1e6


def trimmed_mean_scale_factor(values: pd.Series, reference: pd.Series, log_ratio_trim: float = 0.30, abundance_trim: float = 0.05,
                              minimum_value: float = 1.0) -> float:
    """Factor f such that values / f is on the scale of reference (both indexed by gene).

    f is 2 to the mean of log2(values / reference) over the genes at least minimum_value in both profiles, after the
    log_ratio_trim fraction of the log ratios and the abundance_trim fraction of the mean log values are trimmed at each
    end. This is the trimmed mean of M values of Robinson and Oshlack 2010 (doi:10.1186/gb-2010-11-3-r25; the same trims,
    0.3 and 0.05, are edgeR's defaults) without its precision weights, which need the raw counts of both profiles. It
    assumes most genes are not differentially expressed between the two profiles, so the reference should be a related
    cell population.
    """
    shared = values.index.intersection(reference.index)
    first, second = values.loc[shared].astype(float), reference.loc[shared].astype(float)
    both = (first >= minimum_value) & (second >= minimum_value)
    log_ratio = np.log2(first[both] / second[both])
    abundance = 0.5 * np.log2(first[both] * second[both])
    if len(log_ratio) == 0:
        raise ValueError("no gene reaches minimum_value in both profiles")
    keep = (log_ratio.between(log_ratio.quantile(log_ratio_trim), log_ratio.quantile(1.0 - log_ratio_trim))
            & abundance.between(abundance.quantile(abundance_trim), abundance.quantile(1.0 - abundance_trim)))
    return float(2.0 ** log_ratio[keep].mean())


def evaluate_gene_rule(rule: str, values: dict[str, float]) -> float:
    """Value of a gene rule: minimum over 'and', maximum over 'or', genes missing from values skipped (NaN if none known).

    'and' binds tighter than 'or', as in Boolean logic, so 'A or B and C' is A or (B and C).
    """
    tokens = RULE_TOKEN.findall(rule or "")
    if not tokens:
        return float("nan")
    position = 0

    def parse_or() -> float:
        nonlocal position
        operands = [parse_and()]
        while position < len(tokens) and tokens[position] == "or":
            position += 1
            operands.append(parse_and())
        known = [value for value in operands if not np.isnan(value)]
        return max(known) if known else float("nan")

    def parse_and() -> float:
        nonlocal position
        operands = [parse_atom()]
        while position < len(tokens) and tokens[position] == "and":
            position += 1
            operands.append(parse_atom())
        known = [value for value in operands if not np.isnan(value)]
        return min(known) if known else float("nan")

    def parse_atom() -> float:
        nonlocal position
        token = tokens[position]
        position += 1
        if token == "(":
            value = parse_or()
            if position >= len(tokens) or tokens[position] != ")":
                raise ValueError(f"unbalanced parentheses in gene rule {rule!r}")
            position += 1
            return value
        if token in ("and", "or", ")"):
            raise ValueError(f"unexpected {token!r} in gene rule {rule!r}")
        return float(values.get(token, float("nan")))

    value = parse_or()
    if position != len(tokens):
        raise ValueError(f"trailing tokens in gene rule {rule!r}")
    return value


def unambiguous_symbol_to_ensembl(symbols: pd.Series, ensembl_ids: pd.Series) -> dict[str, str]:
    """Symbol to Ensembl id over the pairs given, keeping only symbols that name exactly one Ensembl id."""
    pairs = pd.DataFrame({"symbol": symbols.astype(str), "ensembl": ensembl_ids.astype(str)}).drop_duplicates()
    counts = pairs.symbol.value_counts()
    unique = pairs[pairs.symbol.isin(counts.index[counts == 1])]
    return dict(zip(unique.symbol, unique.ensembl))


SymbolMaps = dict[str, str] | Sequence[dict[str, str]] | None


def symbol_map_list(symbol_to_ensembl: SymbolMaps) -> list[dict[str, str]]:
    """The symbol maps in the order they are tried: none, one map, or a sequence of maps."""
    if symbol_to_ensembl is None:
        return []
    if isinstance(symbol_to_ensembl, dict):
        return [symbol_to_ensembl]
    return list(symbol_to_ensembl)


def held_identifiers(table: pd.DataFrame) -> pd.Index:
    """The ids of an Ensembl-indexed table's rows that carry a value in at least one column."""
    return table.index[table.notna().any(axis=1)]


def gene_node_ensembl_ids(nodes: pd.DataFrame, symbol_to_ensembl: SymbolMaps, held_ids: pd.Index | None = None) -> pd.Series:
    """The Ensembl id by which each gene node reads a source table (missing outside the gene nodes).

    Without held_ids: its own when given, else its symbol's through the first map of symbol_to_ensembl. With held_ids,
    the ids the source table holds (held_identifiers): its own when the table holds it, else the first id its symbol
    resolves to, through the maps in order, that the table holds, else the id it would take without held_ids (which the
    table does not hold, so it reads no value). symbol_to_ensembl is one map or a sequence of maps.

    The full graphs take most gene nodes from OmniPath and CollecTRI, which name genes by symbol only (9,962 of 12,810
    gene nodes of graph_full_neuronal have no Ensembl id), and some own ids are not the id a table uses for the same
    gene (SLC37A4's ENSG00000281500 in Human-GEM is ENSG00000137700 in HPA and GTEx), which held_ids covers.
    """
    is_gene = nodes.node_type == "gene"
    own = nodes.ensembl_gene_id.where(is_gene)
    maps = symbol_map_list(symbol_to_ensembl)
    symbols = nodes.gene_symbol.where(is_gene) if maps else None  # a nodes table without symbols is read by own id alone
    without_held = own if not maps else own.where(own.notna(), symbols.map(maps[0]))
    if held_ids is None:
        return without_held
    resolved = own.where(own.isin(held_ids))
    for mapping in maps:
        from_symbol = symbols.map(mapping)
        resolved = resolved.where(resolved.notna(), from_symbol.where(from_symbol.isin(held_ids)))
    return resolved.where(resolved.notna(), without_held)


def add_identifier_aliases(table: pd.DataFrame, nodes: pd.DataFrame, symbol_to_ensembl: SymbolMaps) -> tuple[pd.DataFrame, dict[str, str]]:
    """(table with an alias row for each gene node's own Ensembl id that the table does not hold but holds under the id
    the node's symbol resolves to, a copy of that row; {own id: the id copied}).

    Human-GEM's gene rules name genes by Ensembl id, so a rule naming an own id the table lacks would read nothing where
    the gene node itself reads a value (gene_node_ensembl_ids with held_ids). The alias row gives the rule the same value.
    An own id the table holds is never replaced, and a row of the own id with no value is replaced by the alias."""
    held = held_identifiers(table)
    is_gene = nodes.node_type == "gene"
    own = nodes.ensembl_gene_id.where(is_gene)
    resolved = gene_node_ensembl_ids(nodes, symbol_to_ensembl, held)
    needs_alias = own.notna() & ~own.isin(held) & resolved.isin(held)
    pairs = pd.DataFrame({"own": own[needs_alias], "held": resolved[needs_alias]}).drop_duplicates("own")
    if pairs.empty:
        return table, {}
    aliases = table.loc[pairs.held.to_numpy()].set_axis(pd.Index(pairs.own.to_numpy(), name=table.index.name))
    return pd.concat([table.drop(index=aliases.index, errors="ignore"), aliases]), dict(zip(pairs.own, pairs.held))


SOURCE_COLUMN_PREFIXES = ("gtex_", "region_", "class_")  # one source table each: GTEx, the HPA regions, the HPA classes
REGION_COLUMN_PREFIX = "region_"


def region_symbol_to_ensembl(region_table: pd.DataFrame) -> dict[str, str]:
    """The HPA region table's unambiguous symbol map (columns "Gene name" and "Gene"), the map tried first for every table."""
    return unambiguous_symbol_to_ensembl(region_table["Gene name"], region_table["Gene"])


def cell_class_symbol_maps(region_table: pd.DataFrame, cell_type_table: pd.DataFrame) -> list[dict[str, str]]:
    """The symbol maps a class table is read through, in order: the region table's, then the HPA cell-type table's (the
    map the graph's cell_class_expression_known reads, build_physiology_graph.load_cell_class_expression)."""
    return [region_symbol_to_ensembl(region_table), unambiguous_symbol_to_ensembl(cell_type_table["Gene name"], cell_type_table["Gene"])]


def descriptor_symbol_maps(region_table: pd.DataFrame, gtex_path: Path, cell_type_table: pd.DataFrame) -> dict[str, list[dict[str, str]]]:
    """The symbol maps of each source table of the descriptors, keyed by column prefix, in the order they are tried: GTEx
    through the region map, then GTEx's own Description map; the regions through the region map alone; the classes
    through cell_class_symbol_maps. Each table's own map comes after the region map, so a gene that read a value before
    14 December 2026 reads the same one (measured on graph_full_neuronal of the v5 rebuild on 14 December 2026: GTEx read
    through its own map alone would lose 27 genes the region map places, BMAL1 and GBA1 among them)."""
    region_map = region_symbol_to_ensembl(region_table)
    return {"gtex_": [region_map, gtex_symbol_to_ensembl(gtex_path)], "region_": [region_map],
            "class_": cell_class_symbol_maps(region_table, cell_type_table)}


def assemble_gene_expression(nodes: pd.DataFrame, gtex_path: Path, region_table: pd.DataFrame, cell_class_table: pd.DataFrame,
                             symbol_maps_of_source: dict[str, list[dict[str, str]]]) -> tuple[pd.DataFrame, dict[str, dict[str, str]]]:
    """(the Ensembl-indexed table of raw values the descriptors are built from: GTEx's brain and other maxima, the HPA
    regions and cell_class_table, each with its alias rows (add_identifier_aliases); the alias pairs of each table).
    experiments/build_brain_expression_descriptors.py and experiments/write_expression_tables.py both call this, so the
    two assemble the same table."""
    sources = {"gtex_": gtex_brain_and_other_maximum(gtex_path), "region_": hpa_region_table(region_table), "class_": cell_class_table}
    parts, aliases = [], {}
    for prefix, table in sources.items():
        aliased, aliases[prefix] = add_identifier_aliases(table, nodes, symbol_maps_of_source[prefix])
        parts.append(aliased)
    return pd.concat(parts, axis=1), aliases


def source_column_groups(columns: list[str]) -> dict[str, list[str]]:
    """The columns of gene_expression grouped by source table (SOURCE_COLUMN_PREFIXES); a column with none of the prefixes
    is a group of its own, keyed by its name."""
    groups: dict[str, list[str]] = {}
    for column in columns:
        prefix = next((prefix for prefix in SOURCE_COLUMN_PREFIXES if column.startswith(prefix)), column)
        groups.setdefault(prefix, []).append(column)
    return groups


def brain_expression_blocks(nodes: pd.DataFrame, gene_expression: pd.DataFrame,
                            symbol_to_ensembl: SymbolMaps = None,
                            symbol_maps_of_source: dict[str, SymbolMaps] | None = None) -> pd.DataFrame:
    """node_id-indexed gene_brain_* and reaction_brain_* blocks from an Ensembl-indexed table of raw expression values.

    gene_expression holds gtex_brain_max, gtex_other_max, region_* and class_* columns (raw TPM or nCPM). Values are
    log1p transformed, then each block is standardised over its own node type. A gene node reads each source table's
    columns (source_column_groups) by gene_node_ensembl_ids with that table's held ids, its symbol resolved through
    symbol_maps_of_source[prefix] when given for the table, else through symbol_to_ensembl. Reactions read the rows their
    rules name, alias rows included (add_identifier_aliases). Other node types (metabolites, the Reactome protein
    entities and the membrane potential) get zeros.
    """
    node_index = pd.Index(nodes.node_id, name="node_id")
    value_columns = list(gene_expression.columns)
    logged = np.log1p(gene_expression.astype(float).clip(lower=0.0))
    known_genes = set(gene_expression.index[gene_expression.filter(like=REGION_COLUMN_PREFIX).notna().any(axis=1)])
    blocks = []

    is_gene = (nodes.node_type == "gene").to_numpy()
    per_gene = pd.DataFrame(np.nan, index=range(int(is_gene.sum())), columns=value_columns)
    has_expression = np.zeros(int(is_gene.sum()))
    for prefix, columns in source_column_groups(value_columns).items():
        maps = (symbol_maps_of_source or {}).get(prefix, symbol_to_ensembl)
        gene_ensembl = gene_node_ensembl_ids(nodes, maps, held_identifiers(logged[columns]))[is_gene]
        per_gene[columns] = logged[columns].reindex(gene_ensembl.to_numpy()).to_numpy()
        if prefix == REGION_COLUMN_PREFIX:
            has_expression = gene_ensembl.isin(known_genes).astype(float).to_numpy()
    block = pd.DataFrame(0.0, index=node_index, columns=value_columns + ["has_expression"])
    block.loc[is_gene, value_columns] = standardise(per_gene).to_numpy()
    block.loc[is_gene, "has_expression"] = has_expression
    blocks.append(block.add_prefix("gene_brain_"))

    is_reaction = (nodes.node_type == "reaction").to_numpy()
    rules = nodes.gene_reaction_rule[is_reaction].fillna("").to_numpy()
    per_reaction = pd.DataFrame(np.nan, index=range(len(rules)), columns=value_columns)
    for column in value_columns:
        column_values = logged[column].dropna().to_dict()
        per_reaction[column] = [evaluate_gene_rule(rule, column_values) for rule in rules]
    has_known_gene = [any(token in known_genes for token in RULE_TOKEN.findall(rule)) for rule in rules]
    block = pd.DataFrame(0.0, index=node_index, columns=value_columns + ["has_expression"])
    block.loc[is_reaction, value_columns] = standardise(per_reaction).to_numpy()
    block.loc[is_reaction, "has_expression"] = np.asarray(has_known_gene, dtype=float)
    blocks.append(block.add_prefix("reaction_brain_"))
    return pd.concat(blocks, axis=1)
