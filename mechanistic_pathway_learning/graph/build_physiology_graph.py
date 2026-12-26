"""Physiology graph construction (design section 4.1).

Layers and sources:
  metabolic      Human-GEM (SBML from github.com/SysBioChalmers/Human-GEM) via cobra, with the species and reaction
                 corrections of configs/human_gem_corrections.csv applied (graph/human_gem_corrections.py; since
                 20 November 2026 MAR20093 runs in the lysosome on the added species MAM03885l and MAM01797l, ruling
                 Q5d, MAR02560 and MAR02571 are one-way glutathione-dependent reductions with the glutathione
                 peroxidases, NAAA's other reactions MAR20094 to MAR20097 run in the lysosome too, MAR20096 and
                 MAR20097 take ASAH1 or NAAA and NAAA leaves MAR05339, the added reaction MAR90001 transports
                 palmitoylethanolamide between cytosol and lysosome, and since 8 December 2026 MAR11311 takes no
                 gene, as on v2.0.1, its channel genes being on the pores of item 37a (decision 9.151, MAR11311's
                 Q-A option (i)); since 13 December 2026 MAR07634 is a 5-hydroxy-L-tryptophan and leucine exchange,
                 MAR09886 and MAR09873 run inward only, and methylcobalamin, MAM03322c, is restored with its reaction
                 MAR03138 as v2.0.1 held them (decision 9.151). The pin is Human-GEM v2.1.1 since 4 December
                 2026, which itself holds the renames the table made on v2.0.1, MAM03652c to MAM03885c and MAM20077m
                 to MAM20089m (rulings Q5a and Q5b). The rows moving MAR20096 and setting the rules of MAR20096 and
                 MAR20097 were re-anchored to v2.1.1 on 5 December 2026 (decision 9.151 (3)), so every row applies to
                 it; on v2.1.1 the two rule rows remove ASAH2 and ACER2 from upstream's rule where on v2.0.1 they
                 added ASAH1 to NAAA, and the owner confirmed those two rows on 7 December 2026 (decision 9.151,
                 step (3)). From 4 to 5 December 2026 reading the model through the table raised at MAR20096):
                 metabolite nodes (compartment-specific), reaction nodes, gene nodes,
                 edges substrate_of (metabolite -> reaction), product_of (reaction -> metabolite),
                 catalyzed_by (gene -> reaction, from the gene-protein-reaction rule; the AND/OR
                 structure of the rule is kept as a reaction attribute, not expanded, in version 1).
                 Every reaction's substrate and product edges follow its nominal direction only; a reversible one
                 carries the reversible flag on its node (build_metabolic_layer says why the mirror edges went).
                 A reaction whose metabolites span more than one compartment is tagged is_transport;
                 those reactions are the only edges that connect compartments.
  signaling      OmniPath post-translational interactions (omnipath, pathwayextra, ligrecextra):
                 activates or inhibits by the consensus sign, binds when the sign is unknown
                 (binds edges are added in both directions). Protein complexes written as
                 A_B_C are expanded to their member genes. G-protein edges take their own types
                 (typed_coupling_relation): receptor-to-G-alpha coupling and G alpha into a transmembrane
                 adenylyl cyclase (decision 9.86), and G beta gamma's conditional stimulation of ADCY2, 4, 5
                 and 6 (decision 9.97), with the four G beta gamma edges into ADCY5 and ADCY6 the owner
                 ruled (G_BETA_GAMMA_STIMULATION_RULED_EDGES) written as that stimulation while the source
                 states them as inhibition.
  small molecule OmniPath small_molecule_protein interactions joined to Human-GEM metabolites
                 by PubChem identifier (metabolites.tsv, read with configs/human_gem_corrections.csv applied): edges from a metabolite node
                 (its extracellular instance when present, else every compartment instance)
                 to the receptor or enzyme node, so dopamine reaches DRD1-5 and so on. Relation and sign are
                 interaction_sign's, as in the signaling layer: activates or inhibits by the consensus sign,
                 binds when the sign is unknown; every edge, binds included, runs metabolite -> gene only.
  transcription  CollecTRI regulons: regulates_transcription_of with the consensus sign.
  pharmacology   ChEMBL mechanisms: targets, with action type                    (joined downstream)
  attributes     currency tag per metabolite (tag_currency_metabolites); brain expression (--brain-expression and
                 --hpa-brain-region, below)

Gene and protein nodes share one identifier space, GENE:<symbol>: metabolic genes with a
symbol in genes.tsv are remapped from their Ensembl identifier, and signaling or
transcription participants that are not in Human-GEM become gene nodes with
in_metabolic_layer false. Metabolic genes without a symbol keep the Ensembl identifier.

Brain expression (GTEx median TPM, --brain-expression, and the Human Protein Atlas regional bulk, --hpa-brain-region)
annotates gene nodes with brain_median_tpm_max and body_median_tpm_max (GTEx), hpa_brain_region_max (HPA),
brain_expression_known (the gene is in either table) and brain_expressed: the threshold reached in any brain tissue of
GTEx or in any brain region of HPA's regional bulk (amendment item 37b, registered 23 November 2026 and built on main
since 12 December 2026; until then GTEx alone). The HPA side reads the file's TPM column, GTEx's own unit
(HPA_BRAIN_REGION_THRESHOLD_COLUMN; item 37b, amended 7 December 2026), and --hpa-brain-region-column reads another
column instead. Reactions take the largest brain value
over the genes that catalyze them, with brain_expression_known, and brain_expressed when any of those genes carries it
(propagate_brain_expression_to_reactions).
Cell-class expression (--cell-class-expression, the Human Protein Atlas single-nucleus cluster types
pooled into the brain classes of decision 9.155, siletti_cluster_classes.brain_cell_class_table, with the peripheral
endocrine classes of peripheral_cell_classes and the atlas-derived classes of siletti_cluster_classes joined on)
annotates gene nodes with cell_class_ncpm_max and cell_class_expression_known.
The values are attached by attach_expression_values, here and again by experiments/build_neuronal_graph_variant.py
once it has added its gene nodes, since that is the last build stage that adds any (37b: until 12 December 2026 they
were attached here only, so every gene node a later stage added carried none, 182 of them on the build of
12 November 2026 being in the GTEx file by symbol). gene_nodes_missing_expression is the check that none is left
without.
The transcription gate (restrict_transcription_edges_to_expressed_factors, decision 9.76) drops a factor's regulon
only when the factor is at 0 in every cell class and below the TPM threshold in every GTEx tissue of the body;
a factor that is not brain-expressed and whose largest class value is under the detection threshold keeps its edges
with expression_below_detection set, which the edge evidence reads to lower their prior.

Hard structural constraints are enforced here, not in the model: no other edge types,
no symptom-symptom edges, no disease nodes, compartment changes only via transport
reactions, pharmacological edges only with measured activity.

Outputs (output_directory, default data/processed/graph/):
  nodes.parquet          node_id, node_type, display_name, compartment, is_currency, degree,
                         gene_symbol (genes), is_transport and reversible (reactions), base_metabolite_id
  edges.parquet          source_id, target_id, relation_type, sign, evidence_source
  relation_types.json    ordered list used as the encoder's relation index
  graph_summary.json     counts for the Phase 1 quality checks
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.human_gem_corrections import (
    DEFAULT_CORRECTIONS_PATH as DEFAULT_HUMAN_GEM_CORRECTIONS_PATH,
    correct_cobra_model,
    read_human_gem_corrections,
    read_human_gem_metabolites,
)
from mechanistic_pathway_learning.graph.tag_currency_metabolites import retag_currency_by_name, tag_currency_metabolites

RELATION_TYPES: list[str] = [
    "substrate_of",
    "product_of",
    "catalyzed_by",
    "binds",
    "activates",
    "inhibits",
    "regulates_transcription_of",
    "targets",
    # decision 9.86, appended so that every relation before them keeps its index
    "couples_primary",
    "couples_secondary",
    "g_alpha_regulates_effector",
    # decision 9.97 (ruled 8 November 2026, option C), appended for the same reason; the relations the derived graphs
    # append after these (cofactor_of onward) move one place, so a checkpoint trained on an older graph does not load
    "g_beta_gamma_conditionally_stimulates_effector",
]


def load_human_gem(model_path: Path, corrections_path: Path | None = DEFAULT_HUMAN_GEM_CORRECTIONS_PATH):
    """The cobra model from the SBML (or a pickled cobra model), with the species and reaction corrections of
    configs/human_gem_corrections.csv applied; corrections_path=None gives the model as the file holds it."""
    import pickle

    if model_path.suffix == ".pkl":
        with open(model_path, "rb") as cached:
            model = pickle.load(cached)
    else:
        from cobra.io import read_sbml_model

        model = read_sbml_model(str(model_path))
    return correct_cobra_model(model, read_human_gem_corrections(corrections_path))


def gene_symbols_from_table(genes_table_path: Path | None) -> dict[str, str]:
    if genes_table_path is None or not genes_table_path.exists():
        return {}
    symbol_by_ensembl: dict[str, str] = {}
    with open(genes_table_path, encoding="utf-8") as genes_file:
        for row in csv.DictReader(genes_file, delimiter="\t", quotechar='"'):
            symbols = [symbol.strip() for symbol in (row.get("geneSymbols") or "").split(";") if symbol.strip()]
            if symbols:
                symbol_by_ensembl[row["genes"]] = symbols[0]
    return symbol_by_ensembl


def subsystem_by_reaction(model, model_yaml_path: Path | None = None) -> dict[str, str]:
    """Reaction id -> subsystem. SBML groups when the file has them; else the Human-GEM yml, whose reaction
    entries carry a subsystem list (the first entry is kept), parsed line by line to avoid loading the whole document.
    A reaction that neither gives takes the "subsystem" note a reaction_added row of configs/human_gem_corrections.csv
    writes on the reaction it adds, which the pinned yml cannot hold."""
    subsystems: dict[str, str] = {}
    for group in getattr(model, "groups", []):
        for member in group.members:
            subsystems.setdefault(member.id, group.name)
    if not subsystems and model_yaml_path is not None and model_yaml_path.exists():
        subsystems = subsystems_from_yaml(model_yaml_path)
    for reaction in getattr(model, "reactions", []):
        if reaction.id not in subsystems and (note := (getattr(reaction, "notes", None) or {}).get("subsystem")):
            subsystems[reaction.id] = note
    return subsystems


def subsystems_from_yaml(model_yaml_path: Path) -> dict[str, str]:
    """Reaction id -> the first entry of its subsystem list in the Human-GEM yml."""
    subsystems: dict[str, str] = {}
    current_reaction: str | None = None
    in_subsystem_list = False
    with open(model_yaml_path, encoding="utf-8") as yaml_file:
        for raw_line in yaml_file:
            line = raw_line.strip()
            if line.startswith("- id:"):
                current_reaction = line[len("- id:"):].strip().strip('"').strip("'")
                in_subsystem_list = False
            elif line.startswith("- subsystem:") or line.startswith("subsystem:"):
                remainder = line.split(":", 1)[1].strip()
                in_subsystem_list = remainder == ""
                if remainder and current_reaction is not None:
                    subsystems.setdefault(current_reaction, remainder.strip("[]").split(",")[0].strip().strip('"').strip("'"))
            elif in_subsystem_list and line.startswith("- ") and current_reaction is not None:
                subsystems.setdefault(current_reaction, line[2:].strip().strip('"').strip("'"))
                in_subsystem_list = False
            elif in_subsystem_list and not line.startswith("- "):
                in_subsystem_list = False
    return subsystems


def gene_node_id(symbol: str) -> str:
    return f"GENE:{symbol}"


def build_metabolic_layer(model, symbol_by_ensembl: dict[str, str], model_yaml_path: Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    subsystems = subsystem_by_reaction(model, model_yaml_path)
    node_rows: list[dict] = []
    edge_rows: list[dict] = []

    def metabolic_gene_node(gene_identifier: str) -> str:
        symbol = symbol_by_ensembl.get(gene_identifier)
        return gene_node_id(symbol) if symbol else gene_identifier

    for metabolite in model.metabolites:
        node_rows.append({
            "node_id": metabolite.id,
            "node_type": "metabolite",
            "display_name": metabolite.name,
            "compartment": metabolite.compartment,
            "base_metabolite_id": metabolite.id[:-1] if metabolite.id[-1].isalpha() else metabolite.id,
            "degree": len(metabolite.reactions),
        })
    seen_gene_nodes: set[str] = set()
    for gene in model.genes:
        node_identifier = metabolic_gene_node(gene.id)
        if node_identifier in seen_gene_nodes:
            continue
        seen_gene_nodes.add(node_identifier)
        node_rows.append({
            "node_id": node_identifier,
            "node_type": "gene",
            "display_name": symbol_by_ensembl.get(gene.id, gene.id),
            "gene_symbol": symbol_by_ensembl.get(gene.id),
            "ensembl_gene_id": gene.id,
            "in_metabolic_layer": True,
            "degree": len(gene.reactions),
        })
    for reaction in model.reactions:
        compartments = {metabolite.compartment for metabolite in reaction.metabolites}
        node_rows.append({
            "node_id": reaction.id,
            "node_type": "reaction",
            "display_name": reaction.name,
            "compartment": ";".join(sorted(compartments)),
            "is_transport": len(compartments) > 1,
            "reversible": reaction.reversibility,
            "gene_reaction_rule": reaction.gene_reaction_rule,
            "subsystem": subsystems.get(reaction.id, ""),
            "degree": len(reaction.metabolites) + len(reaction.genes),
        })
        for metabolite, coefficient in reaction.metabolites.items():
            is_substrate = coefficient < 0
            # The nominal direction only, from the stoichiometric sign, for reversible reactions as for the rest. The
            # build used to add the mirror pair for every reversible reaction, substrate_of and product_of in both
            # directions at +1, so every participant received +1 and -1 from the same reaction and cancelled: 15,867
            # such pairs, 1,809 metabolites with a field identically zero under every perturbation. Reversal is carried
            # instead by the `reversible` flag on the reaction node, from which the linear-response encoder derives
            # product -> reaction at sign -1 (product_opposes, preregistration item 27): linearised mass action, under
            # which a perturbation that accumulates the product drives the reaction backwards.
            # The magnitude is kept as well as the sign (preregistration item 20, built 14 October 2026). It is how
            # many copies of the participant one turnover consumes or makes, and the linear-response encoder's
            # limiting-step pass divides a node's supply by it, so acetylcholine needing two molecules to open the
            # receptor halves what arrives. Before this the coefficient was read for `is_substrate` and discarded, so
            # every demand was 1 and a reaction consuming two molecules counted as one.
            edge_rows.append({"source_id": metabolite.id if is_substrate else reaction.id, "target_id": reaction.id if is_substrate else metabolite.id, "relation_type": "substrate_of" if is_substrate else "product_of", "sign": 1.0, "evidence_source": "Human-GEM", "stoichiometric_coefficient": abs(float(coefficient))})
        # cobra's reaction.genes is a frozenset, so its iteration order follows the hash seed and a rebuild moved
        # 16,056 catalyzed_by rows on 10 October 2026 (docs/data_layer_rebuild.md); sorted, the build is reproducible
        for gene in sorted(reaction.genes, key=lambda gene: gene.id):
            edge_rows.append({"source_id": metabolic_gene_node(gene.id), "target_id": reaction.id, "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR", "stoichiometric_coefficient": 1.0})
    nodes = pd.DataFrame(node_rows)
    edges = pd.DataFrame(edge_rows).drop_duplicates()
    if "stoichiometric_coefficient" in edges.columns:  # 1.0 wherever a relation carries no stoichiometry
        edges["stoichiometric_coefficient"] = edges.stoichiometric_coefficient.fillna(1.0)
    return nodes, edges


def expand_complex(symbol_field: str) -> list[str]:
    """OmniPath writes complexes as A_B_C; return the member symbols (a plain symbol returns itself)."""
    return [member for member in symbol_field.split("_") if member]


def interaction_sign(row: dict) -> tuple[str, float]:
    stimulation = row.get("consensus_stimulation") == "True" or (row.get("is_stimulation") == "True" and row.get("is_inhibition") != "True")
    inhibition = row.get("consensus_inhibition") == "True" or (row.get("is_inhibition") == "True" and row.get("is_stimulation") != "True")
    if stimulation and not inhibition:
        return "activates", 1.0
    if inhibition and not stimulation:
        return "inhibits", -1.0
    return "binds", 0.0


DEFAULT_CURATED_EDGE_SIGN_OVERRIDES_PATH = Path("configs/curated_edge_sign_overrides.csv")


def load_curated_edge_sign_overrides(overrides_path: Path | None) -> dict[tuple[str, str], tuple[str, float, str, float]]:
    """Signs that the source annotates one way and the physiology requires the other way.

    Decision 9.10(a), the owner on 14 October 2026: "Go ahead with fixing the data for v4". The case the table was
    written for is the G-protein-coupled receptor kinases and the arrestins: OmniPath records is_stimulation=True
    for GRK and arrestin interactions with a receptor, which reads the interaction as positive regulation of the
    receptor, where phosphorylating a receptor's intracellular face uncouples it from its G protein. The propagation
    reads the sign as the effect on the destination's activity, so a desensitising enzyme has to arrive at -1.

    The table is keyed on the gene symbol pair and carries the sourced value as well as the corrected one, so a
    refresh of the source that changes what it annotates does not silently keep an override that no longer applies:
    an override whose sourced value no longer matches is reported by the caller and not applied.

    Each value is (relation_type_corrected, sign_corrected, relation_type_as_sourced, sign_as_sourced). The table's
    two other columns, source_is_brain_expressed and reason, are not read, so whether a row is applied does not depend
    on its source_is_brain_expressed; what the loader should do with that column, if anything, is defect (6) of
    decision 9.122, open on 20 November 2026.
    """
    if overrides_path is None or not Path(overrides_path).exists():
        return {}
    overrides: dict[tuple[str, str], tuple[str, float, str, float]] = {}
    with open(overrides_path, encoding="utf-8") as overrides_file:
        for row in csv.DictReader(overrides_file):
            overrides[(row["source_symbol"], row["target_symbol"])] = (row["relation_type_corrected"],
                                                                       float(row["sign_corrected"]),
                                                                       row["relation_type_as_sourced"],
                                                                       float(row["sign_as_sourced"]))
    return overrides


DEFAULT_ADMITTED_RECEPTOR_G_ALPHA_COUPLING_PATH = Path("configs/admitted_receptor_g_alpha_coupling.csv")
# The G alpha genes of each family, as HGNC groups them: 1426 "G protein subunits alpha, group s", 1428 "group i",
# 1427 "group q", 1429 "group 12/13" (data/raw/hgnc/hgnc_complete_set.txt, read 21 October 2026). Until then the set
# left out GNA14 and GNA15 of the q group and the transducins GNAT1 to GNAT3 of the i group, so no edge into them was
# filtered (decision 9.86). experiments/expand_receptor_g_alpha_families.py expands the admitted table over the same
# groups, and tests/test_receptor_g_alpha_coupling_filter.py holds this mapping to HGNC.
G_ALPHA_FAMILY_MEMBERS: dict[str, tuple[str, ...]] = {
    "Gs": ("GNAL", "GNAS"),
    "Gi/o": ("GNAI1", "GNAI2", "GNAI3", "GNAO1", "GNAT1", "GNAT2", "GNAT3", "GNAZ"),
    "Gq/11": ("GNA11", "GNA14", "GNA15", "GNAQ"),
    "G12/13": ("GNA12", "GNA13"),
}
G_ALPHA_GENE_SYMBOLS = frozenset(gene for members in G_ALPHA_FAMILY_MEMBERS.values() for gene in members)
# The transmembrane adenylyl cyclases. ADCY10 is the soluble cyclase, regulated by bicarbonate and calcium rather
# than by G proteins, and is left out. Every G alpha edge the source states into one of these keeps the sign of its
# family (+1 Gs, -1 Gi/o), the same for every isoform, although the sources do not support that for every isoform:
# Sunahara et al. 1996 (PMID 8725398, read 1 November 2026) states that Gi alpha does not inhibit type II and that
# Go alpha inhibits type I alone among those tested, and leaves types VII and IX untested. Decision 9.97, ruled
# 8 November 2026, keeps all 63 edges: no edge is removed on insensitivity shown in reconstituted or transfected
# systems alone (the owner's ruling of 2 November 2026), the 6 contradicted by a stated negative stay, labelled
# contradicted with a low prior (the owner: "Contradicted"), and the 32 no source addresses stay ("keep"), marked
# unsourced under 9.99. Each edge's evidence status (configs/g_protein_cyclase_edge_evidence.csv) enters the edge
# evidence of decision 9.57 as a family of its own (graph/edge_evidence.py), which bears on the edge-gate arm and not
# on the tested propagation.
ADENYLYL_CYCLASE_SYMBOLS = frozenset(f"ADCY{number}" for number in range(1, 10))
# The G beta and G gamma genes, as HGNC groups them: 1430 "G protein subunits beta" and 1432 "G protein subunits gamma"
# (data/raw/hgnc/hgnc_complete_set.txt, pinned 2 October 2026, read 4 December 2026). tests/test_cyclase_edges_9_97.py
# holds this set to HGNC.
G_BETA_GAMMA_GENE_SYMBOLS = frozenset({"GNB1", "GNB2", "GNB3", "GNB4", "GNB5",
                                       "GNG2", "GNG3", "GNG4", "GNG5", "GNG7", "GNG8", "GNG10", "GNG11", "GNG12", "GNG13",
                                       "GNG14", "GNGT1", "GNGT2"})
# Decision 9.97 (ruled 8 November 2026). G beta gamma's stimulation of AC2, AC4, AC5 and AC6 is conditional: its
# stimulatory effects "typically require the presence of another activator such as Gαs or FSK" (Dessauer et al. 2017,
# PMID 28255005, p. 112, and Table 3, as the Fable pass of 8 November 2026 read them:
# docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md). Q2 was ruled as plain positive edges weighted by
# resting Gs activity, the conjunction linearised at rest ("fourth option accepted"), and the weight as option C ("Option
# c"), which row 9.97 records as the conditional G beta gamma stimulations being a relation type of their own whose
# per-channel relation gain learns the weight from the data. So a positively signed edge from a G beta gamma gene into
# one of these four becomes g_beta_gamma_conditionally_stimulates_effector, with sign +1 and one learned gain per
# channel; it is not a conjunction relation in either encoder. AC7, "a Gβγ-sensitive isoform" in the review's prose only
# (p. 111) and absent from its Table 3, is left out: the owner ruled on 8 December 2026 that no G beta gamma edge goes
# into ADCY7 or ADCY4 (row 9.97; for ADCY4, no gene chosen by analogy), and the source states none into either. G beta
# gamma's inhibition of AC1, AC3 and AC8 carries no Gs condition and stays a plain inhibits edge at full weight, as the
# row has it; it is not retyped. Not built: GNB1 and GNG2 into ADCY8 and RGS9 into ADCY5, both inhibits, ruled on
# 8 December 2026 (sheet Nos. 60 and 58), which no source row states; the build has no route yet that adds an edge the
# source lacks with this decision's evidence status on it.
G_BETA_GAMMA_CONDITIONALLY_STIMULATED_CYCLASES = frozenset({"ADCY2", "ADCY4", "ADCY5", "ADCY6"})
# The G beta gamma edges into a cyclase whose sign decision 9.97 changed, keyed (source, target) to the relation and sign
# the source states. The owner, 8 November 2026, on GNG2 into ADCY5 stated as inhibits: "Why not change the edge to
# stimulate instead?", so the edge becomes the conditional stimulation, as purified proteins show for AC5 and AC6
# (Dessauer et al. 2017, p. 112), and is not removed. On 7 December 2026 the owner changed three more the same way ("D24
# as recommended", and "ok" to that reading): GNB1 into ADCY5, from the same GNB1_GNG2 complex row, and GNB1 and GNG2
# into ADCY6, from that complex's row into ADCY6. Both rows cite one paper, which reports inhibition on "transient
# cotransfection into COS-7 cells" (Bayewitch et al. 1998, PMID 9707174, abstract), against the conditional stimulation
# purified proteins show (Dessauer et al. 2017, p. 112). As with the curated sign overrides, the build applies each
# change only while the source still states the sourced value, and counts a skip, so a refresh of the source that
# changes what it states cannot be silently overwritten. GNB5 into ADCY5, which OmniPath also states as inhibition of
# AC5, is not here: the owner ruled on 8 December 2026 (sheet No. 58) that it stays inhibits, re-sourced to Xie et al.
# 2012 (PMID 22932702) and out of the G beta gamma class, as an effect of the RGS9-2/Gβ5 complex that needs no Gs. Its
# status, and that of GNB5 into ADCY1 (sheet No. 64, contradicted), are rows of
# configs/g_protein_cyclase_edge_evidence.csv.
G_BETA_GAMMA_STIMULATION_RULED_EDGES: dict[tuple[str, str], tuple[str, float]] = {
    ("GNG2", "ADCY5"): ("inhibits", -1.0),  # ruled 8 November 2026
    ("GNB1", "ADCY5"): ("inhibits", -1.0),  # ruled 7 December 2026, as the three below
    ("GNB1", "ADCY6"): ("inhibits", -1.0),
    ("GNG2", "ADCY6"): ("inhibits", -1.0),
}
# Decision 9.86 (the owner, 21 October 2026: "build the suggested change"). Each edge type carries its own learned
# gain in the linear-response encoder, so these separate what was one gain for every activates edge:
#   couples_primary / couples_secondary: an annotated receptor's admitted, positively signed edge into a G alpha of a
#     family GtoPdb lists as its primary or its secondary transducer. The two gains are learned apart, so the model
#     can learn how much a secondary coupling counts against a primary one without a fixed weight (9.20); the
#     encoder's secondary_coupling_gain "capped_by_primary" (decision 9.80, option (a), ruled 7 December 2026; on by
#     default since 11 December 2026, decision 9.172) keeps the secondary gain at most the primary one in every channel;
#   g_alpha_regulates_effector: a signed edge from any G alpha into a transmembrane adenylyl cyclase, with its sign
#     (+1 Gs, -1 Gi/o). One relation and one positive gain for both directions, so the balance at the cyclase comes
#     from the signs and is no longer the ratio of the activates and inhibits gains, which training sets from the
#     whole graph (measured on v5: an inhibits gain 1.36 times the activates gain would flip ADRB2's cAMP response).
COUPLES_PRIMARY_RELATION = "couples_primary"
COUPLES_SECONDARY_RELATION = "couples_secondary"
G_ALPHA_REGULATES_EFFECTOR_RELATION = "g_alpha_regulates_effector"
COUPLING_RELATIONS: tuple[str, ...] = (COUPLES_PRIMARY_RELATION, COUPLES_SECONDARY_RELATION, G_ALPHA_REGULATES_EFFECTOR_RELATION)
# Decision 9.97: G beta gamma's conditional stimulation of a cyclase (G_BETA_GAMMA_CONDITIONALLY_STIMULATED_CYCLASES).
G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION = "g_beta_gamma_conditionally_stimulates_effector"
# Every relation typed_coupling_relation can give an edge, in the order RELATION_TYPES appends them.
TYPED_G_PROTEIN_RELATIONS: tuple[str, ...] = COUPLING_RELATIONS + (G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION,)


def load_admitted_receptor_g_alpha_coupling(coupling_path: Path | None) -> tuple[set[tuple[str, str]], set[str]]:
    """(admitted receptor-to-G-alpha pairs, the receptors the source annotates).

    Decision 9.23, the owner on 14 October 2026: "yes on the primary and secondary with dropping the 352 unlisted
    since it exactly reproduces the true EVIDENCED physiology". The table is GtoPdb's Primary and Secondary
    Transducer annotation as GPCRdb redistributes it, expanded from a G-protein family to its member genes.

    Two things the second return value is for. A receptor the source does not annotate keeps every edge, because
    absence from a curated sheet is not evidence against a coupling. And a source that is not a receptor at all -
    an RGS protein, a kinase, a transcription factor - is never filtered, since this rule is about which G alpha a
    receptor couples to and says nothing about what else regulates a G alpha (decision 9.27).
    """
    if coupling_path is None or not Path(coupling_path).exists():
        return set(), set()
    admitted_pairs: set[tuple[str, str]] = set()
    annotated_receptors: set[str] = set()
    with open(coupling_path, encoding="utf-8") as coupling_file:
        for row in csv.DictReader(coupling_file):
            receptor = row["receptor_gene_symbol"].strip().upper()
            g_alpha = row["g_alpha_gene_symbol"].strip().upper()
            admitted_pairs.add((receptor, g_alpha))
            annotated_receptors.add(receptor)
    return admitted_pairs, annotated_receptors


def receptor_g_alpha_edge_is_dropped(source_symbol: str, target_symbol: str, sign: float,
                                     admitted_pairs: set[tuple[str, str]], annotated_receptors: set[str]) -> bool:
    """True only for a signed edge from an annotated receptor into a G alpha that the annotation does not list."""
    if sign == 0.0 or not admitted_pairs:
        return False
    source_upper, target_upper = source_symbol.upper(), target_symbol.upper()
    if target_upper not in G_ALPHA_GENE_SYMBOLS or source_upper not in annotated_receptors:
        return False
    return (source_upper, target_upper) not in admitted_pairs


def load_receptor_g_alpha_transducer_roles(coupling_path: Path | None) -> dict[tuple[str, str], str]:
    """{(receptor, G alpha): "primary" or "secondary"} from the admitted table; primary wins where a pair is both."""
    if coupling_path is None or not Path(coupling_path).exists():
        return {}
    roles: dict[tuple[str, str], str] = {}
    with open(coupling_path, encoding="utf-8") as coupling_file:
        for row in csv.DictReader(coupling_file):
            pair = (row["receptor_gene_symbol"].strip().upper(), row["g_alpha_gene_symbol"].strip().upper())
            role = row["transducer_role"].strip().lower()
            if role not in ("primary", "secondary"):
                raise ValueError(f"{coupling_path}: transducer_role {role!r} for {pair} is neither primary nor secondary")
            if roles.get(pair) != "primary":
                roles[pair] = role
    return roles


def typed_coupling_relation(source_symbol: str, target_symbol: str, relation: str, sign: float,
                            transducer_role_of_pair: dict[tuple[str, str], str], annotated_receptors: set[str]) -> str:
    """The edge type of decisions 9.86 and 9.97 for a signalling edge, or its relation unchanged.

    An annotated receptor's positively signed edge into an admitted G alpha becomes couples_primary or
    couples_secondary by the pair's transducer role; a signed edge from a G alpha into a transmembrane adenylyl cyclase
    becomes g_alpha_regulates_effector with its sign; a positively signed edge from a G beta or G gamma gene into ADCY2,
    ADCY4, ADCY5 or ADCY6 becomes g_beta_gamma_conditionally_stimulates_effector (decision 9.97, option C). A G beta
    gamma edge into any other cyclase, or a negatively signed one, keeps its relation: the inhibition of AC1, AC3 and AC8
    stays a plain inhibits edge. An unsigned edge (binds) is never retyped, and neither is a receptor's negatively
    signed edge into a G alpha, which is not a coupling."""
    if sign == 0.0:
        return relation
    source_upper, target_upper = source_symbol.upper(), target_symbol.upper()
    if source_upper in G_ALPHA_GENE_SYMBOLS and target_upper in ADENYLYL_CYCLASE_SYMBOLS:
        return G_ALPHA_REGULATES_EFFECTOR_RELATION
    if sign > 0 and source_upper in G_BETA_GAMMA_GENE_SYMBOLS and target_upper in G_BETA_GAMMA_CONDITIONALLY_STIMULATED_CYCLASES:
        return G_BETA_GAMMA_CONDITIONAL_STIMULATION_RELATION
    if sign > 0 and target_upper in G_ALPHA_GENE_SYMBOLS and source_upper in annotated_receptors:
        role = transducer_role_of_pair.get((source_upper, target_upper))
        if role == "primary":
            return COUPLES_PRIMARY_RELATION
        if role == "secondary":
            return COUPLES_SECONDARY_RELATION
    return relation


def corrected_signalling_relation(source_symbol: str, target_symbol: str, relation: str, sign: float,
                                  curated_sign_overrides: dict[tuple[str, str], tuple[str, float, str, float]] | None = None,
                                  g_beta_gamma_stimulation_ruled_edges: dict[tuple[str, str], tuple[str, float]] | None = None,
                                  ) -> tuple[str, float, str, str]:
    """The relation and sign build_signaling_layer gives the edge between two members of an OmniPath row that states
    (relation, sign), before the coupling filter and the edge types: first the curated sign override of the pair
    (decision 9.10(a)), applied only while the row states the override's sourced value, then decision 9.97's ruled
    G beta gamma stimulation, applied only while the relation so far is the one the ruling is keyed to. The last two
    values say what happened to each: "applied", "skipped" (the pair has one and the row no longer states its sourced
    value) or "" (the pair has none), which build_signaling_layer counts. The gene and protein split
    (experiments/build_gene_protein_split.py) reads it too, so that it matches a row to the edge the build made of it."""
    relation_now, sign_now, override_outcome, ruled_outcome = relation, sign, "", ""
    override = (curated_sign_overrides or {}).get((source_symbol, target_symbol))
    if override is not None:
        corrected_relation, corrected_sign, sourced_relation, sourced_sign = override
        if (relation, sign) == (sourced_relation, sourced_sign):
            relation_now, sign_now, override_outcome = corrected_relation, corrected_sign, "applied"
        else:
            override_outcome = "skipped"
    ruled = (g_beta_gamma_stimulation_ruled_edges or {}).get((source_symbol, target_symbol))
    if ruled is not None:
        if (relation_now, sign_now) == ruled:
            relation_now, sign_now, ruled_outcome = "activates", 1.0, "applied"
        else:
            ruled_outcome = "skipped"
    return relation_now, sign_now, override_outcome, ruled_outcome


SIGN_OF_STATED_RELATION = {"activates": 1.0, "inhibits": -1.0, "binds": 0.0}  # interaction_sign's three outcomes


def relations_a_built_edge_may_carry(source_symbol: str, target_symbol: str, relation: str,
                                     curated_sign_overrides: dict[tuple[str, str], tuple[str, float, str, float]] | None = None,
                                     g_beta_gamma_stimulation_ruled_edges: dict[tuple[str, str], tuple[str, float]] | None = None,
                                     transducer_role_of_pair: dict[tuple[str, str], str] | None = None,
                                     annotated_receptors: set[str] | None = None) -> tuple[str, ...]:
    """Every relation an edge built from an OmniPath row that states `relation` (interaction_sign's) between two members
    can carry in a graph of this project: the relation as stated (a graph built before the corrections, such as the
    v0.4 release of 6 October 2026), as corrected (corrected_signalling_relation: the ablation without the edge types),
    and as corrected and typed (typed_coupling_relation, what build_physiology_graph builds by default). For an edge
    that is neither re-signed nor retyped the three are one relation, so it is returned alone. The gene and protein
    split keys a row's entries under each, since the graph's edge does not record which build made it. In a graph built
    with the corrections, with or without the edge types, a key under a relation that build did not make matches no
    edge, because the build re-signs or types every row of the pair that states the same value; in a graph built before
    them, a corrected or typed key could meet an edge that another row of the same pair states in that relation, and
    would add this row's entries to that edge's end."""
    corrected, corrected_sign, _, _ = corrected_signalling_relation(source_symbol, target_symbol, relation, SIGN_OF_STATED_RELATION[relation],
                                                                    curated_sign_overrides, g_beta_gamma_stimulation_ruled_edges)
    typed = typed_coupling_relation(source_symbol, target_symbol, corrected, corrected_sign, transducer_role_of_pair or {}, annotated_receptors or set())
    return tuple(dict.fromkeys((relation, corrected, typed)))


def add_gene_nodes(nodes: pd.DataFrame, symbols: set[str]) -> pd.DataFrame:
    existing = set(nodes.node_id)
    new_rows = [{"node_id": gene_node_id(symbol), "node_type": "gene", "display_name": symbol, "gene_symbol": symbol, "in_metabolic_layer": False, "degree": 0}
                for symbol in sorted(symbols) if gene_node_id(symbol) not in existing]
    return pd.concat([nodes, pd.DataFrame(new_rows)], ignore_index=True) if new_rows else nodes


def build_signaling_layer(nodes: pd.DataFrame, interactions_path: Path,
                          curated_sign_overrides: dict | None = None,
                          admitted_receptor_g_alpha_coupling: tuple[set, set] | None = None,
                          transducer_role_of_pair: dict[tuple[str, str], str] | None = None,
                          typed_coupling_relations: bool = False,
                          g_beta_gamma_stimulation_ruled_edges: dict[tuple[str, str], tuple[str, float]] | None = None,
                          ) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """curated_sign_overrides (decision 9.10(a), built 14 October 2026) corrects a sign the source states the other
    way round; load_curated_edge_sign_overrides documents why the GRK and arrestin edges need it. The third return
    value counts what was applied and what was skipped, so a build log records both; it also counts the self-loops
    skipped (self_loops_skipped: a complex member paired with itself, or an interaction of a gene with itself).

    typed_coupling_relations (decisions 9.86 and 9.97) gives receptor-to-G-alpha coupling, G-alpha-to-cyclase edges and
    G beta gamma's conditional stimulation of a cyclase their own edge types (typed_coupling_relation);
    transducer_role_of_pair is load_receptor_g_alpha_transducer_roles.

    g_beta_gamma_stimulation_ruled_edges (decision 9.97, G_BETA_GAMMA_STIMULATION_RULED_EDGES) writes each named G beta
    gamma edge into a cyclase as a stimulation, sign +1, while the source states the relation and sign it is keyed to,
    and counts a skip otherwise; with typed_coupling_relations on, the edge then takes the conditional stimulation's
    type, and with it off (the ablation) it is activates. The sign is changed in either case: the ablation removes the
    edge types, not the ruling.

    Both are off here so a caller that names neither builds the layer it always built; build_physiology_graph turns
    both on.
    """
    overrides = curated_sign_overrides or {}
    ruled_stimulations = g_beta_gamma_stimulation_ruled_edges or {}
    admitted_pairs, annotated_receptors = admitted_receptor_g_alpha_coupling or (set(), set())
    edge_rows: list[dict] = []
    symbols: set[str] = set()
    override_counts = {"overrides_loaded": len(overrides), "edges_corrected": 0,
                       "overrides_skipped_because_the_source_no_longer_agrees": 0, "overrides_never_matched": 0,
                       "admitted_coupling_pairs_loaded": len(admitted_pairs),
                       "receptor_g_alpha_edges_dropped_as_unlisted": 0,
                       **{f"edges_typed_{name}": 0 for name in TYPED_G_PROTEIN_RELATIONS},
                       "receptor_g_alpha_edges_left_inhibits": 0,
                       "g_beta_gamma_ruled_edges_loaded": len(ruled_stimulations), "g_beta_gamma_edges_made_stimulatory": 0,
                       "g_beta_gamma_ruled_edges_skipped_because_the_source_no_longer_agrees": 0,
                       "g_beta_gamma_ruled_edges_never_matched": 0,
                       "self_loops_skipped": 0}
    roles = transducer_role_of_pair or {}
    override_keys_that_matched: set[tuple[str, str]] = set()
    ruled_keys_that_matched: set[tuple[str, str]] = set()
    with open(interactions_path, encoding="utf-8") as interactions_file:
        for row in csv.DictReader(interactions_file, delimiter="\t"):
            relation, sign = interaction_sign(row)
            sources = expand_complex(row["source_genesymbol"])
            targets = expand_complex(row["target_genesymbol"])
            symbols.update(sources + targets)
            for source in sources:
                for target in targets:
                    if source == target:
                        override_counts["self_loops_skipped"] += 1
                        continue
                    relation_for_this_edge, sign_for_this_edge, override_outcome, ruled_outcome = corrected_signalling_relation(
                        source, target, relation, sign, overrides, ruled_stimulations)
                    if override_outcome == "applied":
                        override_counts["edges_corrected"] += 1
                        override_keys_that_matched.add((source, target))
                    elif override_outcome == "skipped":
                        override_counts["overrides_skipped_because_the_source_no_longer_agrees"] += 1
                    if ruled_outcome == "applied":
                        override_counts["g_beta_gamma_edges_made_stimulatory"] += 1
                        ruled_keys_that_matched.add((source, target))
                    elif ruled_outcome == "skipped":
                        override_counts["g_beta_gamma_ruled_edges_skipped_because_the_source_no_longer_agrees"] += 1
                    if receptor_g_alpha_edge_is_dropped(source, target, sign_for_this_edge, admitted_pairs, annotated_receptors):
                        override_counts["receptor_g_alpha_edges_dropped_as_unlisted"] += 1
                        continue
                    if typed_coupling_relations:
                        typed = typed_coupling_relation(source, target, relation_for_this_edge, sign_for_this_edge, roles, annotated_receptors)
                        if typed != relation_for_this_edge:
                            override_counts[f"edges_typed_{typed}"] += 1
                            relation_for_this_edge = typed
                        elif (sign_for_this_edge < 0 and target.upper() in G_ALPHA_GENE_SYMBOLS and source.upper() in annotated_receptors):
                            override_counts["receptor_g_alpha_edges_left_inhibits"] += 1
                    edge_rows.append({"source_id": gene_node_id(source), "target_id": gene_node_id(target), "relation_type": relation_for_this_edge, "sign": sign_for_this_edge, "evidence_source": "OmniPath"})
                    if relation_for_this_edge == "binds":
                        edge_rows.append({"source_id": gene_node_id(target), "target_id": gene_node_id(source), "relation_type": relation_for_this_edge, "sign": sign_for_this_edge, "evidence_source": "OmniPath"})
    override_counts["overrides_never_matched"] = len(set(overrides) - override_keys_that_matched)
    override_counts["g_beta_gamma_ruled_edges_never_matched"] = len(set(ruled_stimulations) - ruled_keys_that_matched)
    return add_gene_nodes(nodes, symbols), pd.DataFrame(edge_rows).drop_duplicates(), override_counts


def build_transcription_layer(nodes: pd.DataFrame, regulons_path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    edge_rows: list[dict] = []
    symbols: set[str] = set()
    with open(regulons_path, encoding="utf-8") as regulons_file:
        for row in csv.DictReader(regulons_file, delimiter="\t"):
            _, sign = interaction_sign(row)
            sources = expand_complex(row["source_genesymbol"])
            targets = expand_complex(row["target_genesymbol"])
            symbols.update(sources + targets)
            for source in sources:
                for target in targets:
                    if source != target:
                        edge_rows.append({"source_id": gene_node_id(source), "target_id": gene_node_id(target), "relation_type": "regulates_transcription_of", "sign": sign if sign != 0.0 else 1.0, "evidence_source": "CollecTRI"})
    return add_gene_nodes(nodes, symbols), pd.DataFrame(edge_rows).drop_duplicates()


def build_small_molecule_layer(nodes: pd.DataFrame, small_molecule_path: Path, metabolites_table_path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    metabolites_by_pubchem: dict[str, list[str]] = defaultdict(list)
    # read as text (a PubChem id must not become a float), with configs/human_gem_corrections.csv applied
    metabolites_table = read_human_gem_metabolites(metabolites_table_path, dtype=str, keep_default_na=False)
    for species, pubchem_cell in zip(metabolites_table["mets"], metabolites_table.get("metPubChemID", pd.Series([""] * len(metabolites_table)))):
        pubchem_id = (pubchem_cell or "").strip()
        if pubchem_id:
            metabolites_by_pubchem[pubchem_id].append(species)
    known_nodes = set(nodes.node_id)
    edge_rows: list[dict] = []
    symbols: set[str] = set()
    with open(small_molecule_path, encoding="utf-8") as small_molecule_file:
        for row in csv.DictReader(small_molecule_file, delimiter="\t"):
            metabolite_instances = [instance for instance in metabolites_by_pubchem.get(row["source"], []) if instance in known_nodes]
            if not metabolite_instances:
                continue
            extracellular = [instance for instance in metabolite_instances if instance.endswith("e")]
            chosen_instances = extracellular or metabolite_instances
            relation, sign = interaction_sign(row)
            for target in expand_complex(row["target_genesymbol"]):
                symbols.add(target)
                for instance in chosen_instances:
                    edge_rows.append({"source_id": instance, "target_id": gene_node_id(target), "relation_type": relation, "sign": sign, "evidence_source": "OmniPath small_molecule_protein"})
    return add_gene_nodes(nodes, symbols), pd.DataFrame(edge_rows).drop_duplicates()


GTEX_BRAIN_TISSUE_PREFIX = "Brain_"
# The build's brain expression threshold, a build default and not a value of configs/registered_rules.json: a median
# TPM in GTEx, and the same number on HPA's regional bulk under amendment item 37b ("reaches the threshold in any brain
# region of GTEx or of HPA's regional bulk"). experiments/build_neuronal_graph_variant.py takes the same default.
BRAIN_EXPRESSION_MINIMUM_TPM = 1.0
# The inputs the expression columns are read from, the defaults of this module's command line and of
# experiments/build_neuronal_graph_variant.py, which attaches the same values again after it adds gene nodes.
DEFAULT_GTEX_MEDIAN_TPM_PATH = Path("data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz")
DEFAULT_HPA_BRAIN_REGION_PATH = Path("data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip")
DEFAULT_CELL_CLASS_EXPRESSION_PATH = Path("data/raw/hpa/rna_single_nuclei_cell_type/rna_single_nuclei_cell_type.tsv.zip")  # HPA 26.0's per-type table, pinned since 13 December 2026
DEFAULT_GEO_PINEAL_DIRECTORY = Path("data/raw/geo/GSE100472")
DEFAULT_SILETTI_AGGREGATE_PATH = Path("data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom")
DEFAULT_SILETTI_SPLATTER_PATH = Path("data/raw/siletti_cellxgene/supercluster_splatter.h5ad")
# HPA's regional bulk (rna_brain_region_hpa) gives each gene and region three values: "transcripts per million
# ("TPM"), protein-transcripts per million ("pTPM") and normalized expression ("nTPM")" (HPA's data page, read on
# 4 December 2026, docs/records/2026-12/v5_rebuild_research_2026-12-04.md section 1.2). Item 37b, amended 7 December
# 2026: the HPA side of the threshold is the TPM column (the owner: "17 option a accepted"; decision 9.155 (3)), the
# column in GTEx's own unit, so the one threshold is compared with one kind of value on both sides.
# --hpa-brain-region-column reads another column instead. Until 7 December 2026 the column was an open question, and
# the branch that built the rule read TPM as its default.
HPA_BRAIN_REGION_VALUE_COLUMNS = ("TPM", "pTPM", "nTPM")
HPA_BRAIN_REGION_THRESHOLD_COLUMN = "TPM"
HPA_BRAIN_REGION_NODE_COLUMN = "hpa_brain_region_max"


def load_brain_expression(gct_path: Path) -> pd.DataFrame:
    """Per-gene brain and whole-body expression from a GTEx median-TPM GCT file (design section 4.1, reference [30]).

    Returns one row per gene with ensembl_gene_id (version suffix removed), gene_symbol,
    brain_median_tpm_max (the largest median TPM over the brain tissues), brain_median_tpm_mean,
    body_median_tpm_max (the largest median TPM over every tissue of the file, brain included) and
    brain_tissue_count. GTEx v10 has 13 brain tissues; any column whose name starts with Brain_ counts.
    """
    table = pd.read_csv(gct_path, sep="\t", skiprows=2)
    tissue_columns = [column for column in table.columns if column not in ("Name", "Description")]
    brain_columns = [column for column in tissue_columns if column.startswith(GTEX_BRAIN_TISSUE_PREFIX)]
    if not brain_columns:
        raise ValueError(f"{gct_path} has no columns starting with {GTEX_BRAIN_TISSUE_PREFIX}")
    expression = pd.DataFrame({
        "ensembl_gene_id": table["Name"].astype(str).str.split(".").str[0],
        "gene_symbol": table["Description"].astype(str),
        "brain_median_tpm_max": table[brain_columns].max(axis=1).astype(float),
        "brain_median_tpm_mean": table[brain_columns].mean(axis=1).astype(float),
        "body_median_tpm_max": table[tissue_columns].max(axis=1).astype(float),
    })
    expression["brain_tissue_count"] = len(brain_columns)
    # a symbol can map to several Ensembl ids (and vice versa); keep the highest brain expression per key
    return expression.sort_values("brain_median_tpm_max", ascending=False)


def load_hpa_brain_region_expression(region_path: Path, value_column: str = HPA_BRAIN_REGION_THRESHOLD_COLUMN) -> pd.DataFrame:
    """Per-gene largest value over the brain regions of HPA's regional bulk (rna_brain_region_hpa, zipped as HPA serves
    it or unzipped), the second table of amendment item 37b's region rule.

    Returns one row per Ensembl id with ensembl_gene_id, gene_symbol, hpa_brain_region_max (the largest value of
    value_column, one of HPA_BRAIN_REGION_VALUE_COLUMNS, over the regions) and hpa_brain_region_count (the regions the
    file holds: 11 in the release pinned since 27 November 2026, decision 9.155 (3)). A gene with no value in any region
    has no row. Sorted by the value, largest first, as load_brain_expression's table is, so a symbol several Ensembl ids
    share takes its largest value when a gene node is matched by symbol (gene_node_values)."""
    if value_column not in HPA_BRAIN_REGION_VALUE_COLUMNS:
        raise ValueError(f"the HPA brain region column must be one of {HPA_BRAIN_REGION_VALUE_COLUMNS}, not {value_column!r}")
    if region_path.suffix == ".zip":
        from mechanistic_pathway_learning.graph.brain_expression_descriptors import read_zipped_table

        table = read_zipped_table(region_path)
    else:
        table = pd.read_csv(region_path, sep="\t")
    missing = {"Gene", "Gene name", "Brain region", value_column} - set(table.columns)
    if missing:
        raise ValueError(f"{region_path} has no column {sorted(missing)}; its columns are {list(table.columns)}")
    per_row = pd.DataFrame({"ensembl_gene_id": table["Gene"].astype(str).str.split(".").str[0],
                            "gene_symbol": table["Gene name"].fillna("").astype(str),
                            "value": pd.to_numeric(table[value_column], errors="coerce")})
    per_gene = per_row.groupby("ensembl_gene_id", as_index=False).agg(gene_symbol=("gene_symbol", "first"),
                                                                        hpa_brain_region_max=("value", "max"))
    per_gene = per_gene[per_gene.hpa_brain_region_max.notna()].copy()
    per_gene["hpa_brain_region_count"] = int(table["Brain region"].nunique())
    return per_gene.sort_values("hpa_brain_region_max", ascending=False, kind="stable").reset_index(drop=True)


def gene_node_values(nodes: pd.DataFrame, expression: pd.DataFrame, column: str) -> pd.Series:
    """expression[column] per gene node, matched by Ensembl id when the node has one and by symbol otherwise, indexed
    like nodes (missing outside the gene nodes and for a gene the table lacks)."""
    by_ensembl = expression.drop_duplicates("ensembl_gene_id").set_index("ensembl_gene_id")[column]
    by_symbol = expression.drop_duplicates("gene_symbol").set_index("gene_symbol")[column]
    gene_mask = nodes.node_type == "gene"
    ensembl_values = nodes.loc[gene_mask, "ensembl_gene_id"].map(by_ensembl) if "ensembl_gene_id" in nodes else pd.Series(index=nodes.index[gene_mask], dtype=float)
    symbol_values = nodes.loc[gene_mask, "gene_symbol"].map(by_symbol)
    values = pd.Series(pd.NA, index=nodes.index, dtype=object)
    values.loc[gene_mask] = ensembl_values.where(ensembl_values.notna(), symbol_values).values
    return pd.to_numeric(values, errors="coerce")


def annotate_brain_expression(nodes: pd.DataFrame, expression: pd.DataFrame, minimum_tpm: float,
                              hpa_brain_region_expression: pd.DataFrame | None = None) -> pd.DataFrame:
    """Add brain_median_tpm_max, body_median_tpm_max, hpa_brain_region_max, brain_expression_known and brain_expressed
    to gene nodes (every other node takes a missing value and both flags False).

    expression is load_brain_expression's GTEx table and hpa_brain_region_expression load_hpa_brain_region_expression's
    HPA table. A gene node is matched in each by its Ensembl id when it has one (metabolic genes) and by symbol
    otherwise (signaling and transcription genes). brain_expressed is amendment item 37b's region rule: the GTEx median
    TPM is >= minimum_tpm in at least one brain tissue, or the HPA value is >= minimum_tpm in at least one brain region.
    It is False when the gene is known and below the threshold in both and also False when the gene is in neither
    table, with brain_expression_known (in either table) separating the two cases. Without an HPA table the rule reads
    GTEx alone, the rule before item 37b, and hpa_brain_region_max is missing throughout. brain_median_tpm_max stays
    GTEx's value, the one the loader reads as a feature (evaluation/experiment_data.py); body_median_tpm_max is the
    largest median over every GTEx tissue, which the transcription gate reads (decision 9.76).
    Reaction nodes take the largest brain value over the genes that catalyze them, with brain_expression_known, and
    brain_expressed when any of those genes carries it, later in the build (propagate_brain_expression_to_reactions), so
    a reaction's brain weight is available to readers; the False this function gives a reaction is replaced there.
    """
    nodes = nodes.copy()
    nodes["brain_median_tpm_max"] = gene_node_values(nodes, expression, "brain_median_tpm_max")
    if "body_median_tpm_max" in expression.columns:
        nodes["body_median_tpm_max"] = gene_node_values(nodes, expression, "body_median_tpm_max")
    if hpa_brain_region_expression is not None:
        nodes[HPA_BRAIN_REGION_NODE_COLUMN] = gene_node_values(nodes, hpa_brain_region_expression, HPA_BRAIN_REGION_NODE_COLUMN)
    else:
        nodes[HPA_BRAIN_REGION_NODE_COLUMN] = pd.Series(float("nan"), index=nodes.index, dtype=float)
    gtex, hpa = nodes["brain_median_tpm_max"], nodes[HPA_BRAIN_REGION_NODE_COLUMN]
    nodes["brain_expression_known"] = gtex.notna() | hpa.notna()
    nodes["brain_expressed"] = (gtex.fillna(-1.0) >= minimum_tpm) | (hpa.fillna(-1.0) >= minimum_tpm)
    return nodes


DETECTION_THRESHOLD_NCPM = 1.0  # the Human Protein Atlas detection threshold, the half-saturation of the cell-class weights
CELL_CLASS_NODE_COLUMNS = ("cell_class_ncpm_max", "cell_class_expression_known", "expression_below_detection")


def load_cell_class_expression(hpa_cluster_type_path: Path, gct_path: Path | None = None, geo_pineal_directory: Path | None = None,
                               siletti_aggregate_path: Path | None = None, siletti_splatter_path: Path | None = None,
                               hpa_brain_cluster_path: Path | None = None) -> tuple[pd.DataFrame, dict]:
    """(one row per gene with ensembl_gene_id, gene_symbol and cell_class_ncpm_max; a summary) from the Human Protein
    Atlas single-nucleus cluster types pooled into the brain classes of decision 9.155 (purkinje_neuron completed from
    siletti_aggregate_path, 9.155 (13)), with the peripheral endocrine classes of peripheral_cell_classes and the
    atlas-derived classes of siletti_cluster_classes (siletti_aggregate_path, siletti_splatter_path) joined on when their
    sources are given, in the order experiments/build_cell_class_weights.py assembles them. The atlas profiles are put on
    HPA's scale by HPA's own method (9.155 (15)), from HPA's per-cluster file at hpa_brain_cluster_path, which is read
    once and only when an atlas source is given; without it the atlas-derived classes and purkinje_neuron are left out
    and the summary says so. cell_class_ncpm_max is the largest raw value over the classes with a value, the quantity
    whose zero the weight builder turns into a weight of 0 in every class.

    The Splatter file of the three cholinergic classes is fetched only under scripts/fetch_raw_sources.sh
    --with-cellxgene, so a base graph built before that fetch, as scripts/rebuild_data_layer.sh orders its stages on a
    fresh disk, reads no cholinergic class and its summary says so. Until 4 December 2026 the weight builder also added a
    dopaminergic class from atlas cluster 395 that this function did not read; the class is HPA's own type since 9.155
    (8), so it is read here like the others."""
    from mechanistic_pathway_learning.graph.brain_expression_descriptors import read_hpa_cell_type_table, unambiguous_symbol_to_ensembl
    from mechanistic_pathway_learning.graph.peripheral_cell_classes import add_peripheral_classes
    from mechanistic_pathway_learning.graph.siletti_cluster_classes import (
        CLUSTER_IDS_OF_CLASS, SUBCLUSTER_IDS_OF_CLASS, add_atlas_cluster_classes, add_atlas_subcluster_classes, brain_cell_class_table,
        read_hpa_normalisation)

    cluster_table = read_hpa_cell_type_table(hpa_cluster_type_path)
    atlas_sources = [path for path in (siletti_aggregate_path, siletti_splatter_path) if path is not None and Path(path).exists()]
    hpa_normalisation = read_hpa_normalisation(hpa_brain_cluster_path) if atlas_sources else None
    brain_table, _, brain_summary = brain_cell_class_table(cluster_table, siletti_aggregate_path, hpa_normalisation)
    class_table, summary = add_peripheral_classes(brain_table, gct_path, geo_pineal_directory)
    summary["brain_classes"] = brain_summary
    class_table, summary["atlas_cluster_classes"] = add_atlas_cluster_classes(class_table, siletti_aggregate_path, CLUSTER_IDS_OF_CLASS, hpa_normalisation)
    class_table, summary["atlas_subcluster_classes"] = add_atlas_subcluster_classes(class_table, siletti_splatter_path, SUBCLUSTER_IDS_OF_CLASS, hpa_normalisation)
    symbol_to_ensembl = unambiguous_symbol_to_ensembl(cluster_table["Gene name"], cluster_table["Gene"])
    ensembl_to_symbol = {ensembl: symbol for symbol, ensembl in symbol_to_ensembl.items()}
    expression = pd.DataFrame({"ensembl_gene_id": class_table.index.astype(str),
                               "gene_symbol": [ensembl_to_symbol.get(ensembl, "") for ensembl in class_table.index.astype(str)],
                               "cell_class_ncpm_max": class_table.max(axis=1).to_numpy(dtype=float)})
    expression = expression[expression.cell_class_ncpm_max.notna()]
    summary.update({"classes_read": [column.removeprefix("class_") for column in class_table.columns], "genes_with_a_class_value": int(len(expression))})
    return expression.sort_values("cell_class_ncpm_max", ascending=False), summary


def annotate_cell_class_expression(nodes: pd.DataFrame, expression: pd.DataFrame, minimum_tpm: float,
                                   detection_threshold_ncpm: float = DETECTION_THRESHOLD_NCPM) -> pd.DataFrame:
    """Add cell_class_ncpm_max, cell_class_expression_known and expression_below_detection to gene nodes.

    expression_below_detection (decision 9.76) is True for a gene whose brain expression is known and that is not
    brain-expressed (annotate_brain_expression: since amendment item 37b, below minimum_tpm in every brain tissue of
    GTEx and in every brain region of HPA's regional bulk; until then GTEx alone) and whose largest cell-class value is
    under detection_threshold_ncpm, or unknown: the sources the model's channels read show no class, brain or
    peripheral, where it is detected. A transcription edge whose factor carries the flag keeps its place in the graph
    and takes the lowered prior of configs/edge_prior_tiers.csv (graph/edge_evidence.py), so the data estimates its
    reliability rather than the build deciding it. The flag reads brain_expression_known and brain_expressed, so
    annotate_brain_expression runs first; the threshold is applied there, and minimum_tpm is not read here. Every row takes the
    flag from its own columns (expression_below_detection_flags), and a reaction row takes it False whatever the stage
    order."""
    nodes = nodes.copy()
    nodes["cell_class_ncpm_max"] = gene_node_values(nodes, expression, "cell_class_ncpm_max")
    nodes["cell_class_expression_known"] = nodes["cell_class_ncpm_max"].notna()
    nodes["expression_below_detection"] = expression_below_detection_flags(nodes, detection_threshold_ncpm)
    return nodes


def expression_below_detection_flags(nodes: pd.DataFrame, detection_threshold_ncpm: float = DETECTION_THRESHOLD_NCPM) -> pd.Series:
    """expression_below_detection per row, indexed like nodes (annotate_cell_class_expression): brain_expression_known,
    not brain_expressed, and a largest cell-class value under detection_threshold_ncpm or none. A column the nodes lack,
    or a missing value in one, reads as False, so a row without brain expression columns is never flagged.

    A reaction row is never flagged. The flag is a gene's: it lowers the prior of a transcription edge whose factor
    carries it (decision 9.76, edge_evidence.factor_below_detection_flags), and a reaction carries no cell-class value
    of its own, so the gene rule read on a reaction would call it below detection in every class even where a gene
    that catalyses it is detected in one."""
    def flag(column: str) -> pd.Series:
        return nodes[column].eq(True) if column in nodes.columns else pd.Series(False, index=nodes.index)

    class_value = pd.to_numeric(nodes["cell_class_ncpm_max"], errors="coerce") if "cell_class_ncpm_max" in nodes.columns else pd.Series(float("nan"), index=nodes.index)
    below_detection_in_every_class = ~flag("cell_class_expression_known") | (class_value.fillna(0.0) < detection_threshold_ncpm)
    is_reaction = nodes["node_type"].eq("reaction") if "node_type" in nodes.columns else pd.Series(False, index=nodes.index)
    return flag("brain_expression_known") & ~flag("brain_expressed") & below_detection_in_every_class & ~is_reaction


# The relations of a gene-to-reaction catalysis edge: catalyzed_by, and catalyzes_reverse_transport, which the curated
# reverse-transport reactions of experiments/build_neuronal_graph_variant.py (MAR_DOPAMINE_EFFLUX,
# MAR_NORADRENALINE_EFFLUX, MAR_SEROTONIN_EFFLUX) give their transporter so that the model can weigh efflux apart from
# uptake (reactome_import.CuratedReaction.catalysis_relation); the gene is the reaction's catalyst either way.
REACTION_CATALYSIS_RELATIONS = ("catalyzed_by", "catalyzes_reverse_transport")


def propagate_brain_expression_to_reactions(nodes: pd.DataFrame, edges: pd.DataFrame,
                                            detection_threshold_ncpm: float = DETECTION_THRESHOLD_NCPM) -> pd.DataFrame:
    """Reaction nodes take the largest brain_median_tpm_max, and the largest hpa_brain_region_max where the nodes carry
    it, over the gene nodes linked to them by catalysis edges (REACTION_CATALYSIS_RELATIONS: catalyzed_by, and
    catalyzes_reverse_transport, the relation of the curated reverse-transport reactions, which until 12 December 2026
    did not count), brain_expression_known when either is known, and brain_expressed when any of those genes carries it;
    a reaction none of whose catalysing genes has a value, or with no catalyst, keeps NaN and brain_expression_known
    False, and a reaction none of whose catalysing genes is flagged, or with no catalyst, takes brain_expressed False.
    Only reaction rows change: every other node keeps the brain_expression_known and brain_expressed it came with (until
    12 December 2026 this function recomputed brain_expression_known for every node from brain_median_tpm_max, which
    under item 37b's region rule would have unset it on a gene known to HPA alone).

    The two ends of an edge are told apart by node type, the reaction end being the reaction node and the catalyst end
    the gene node, so the result does not depend on which way the edge runs (every writer stores a catalysis edge as
    catalyst -> reaction); a catalyst that is not a gene node (a complex of the Reactome import, a protein_entity node)
    does not count. The base build calls this on the merged graph, through attach_expression_values, and both variant
    builders call it again on their finished tables through attach_expression_values (amendment item 37b), by way of
    build_neuronal_graph_variant.attach_expression_after_the_last_gene_node (until 14 December 2026
    experiments/build_manganese_graph_variant.py called this directly and attached no gene values). So every reaction
    of those tables takes its value and flag from the catalysis edges the table holds, read as the finished graph holds
    them: a reaction the manganese extension or the neuronal variant adds, a catalysis edge the neuronal variant adds
    (GENE:MMACHC -> MAR08613, docs/curated_dead_end_mechanisms.csv), and a population node of amendment item 37a's split
    of a Human-GEM reaction (graph/reactome_import.py, only under --membrane-potential pores_and_clamped_pools), whose
    catalysis edges are those of its own catalysts. A catalysis edge the neuronal variant removes
    (HUMAN_GEM_CATALYSIS_REMOVED) no longer counts: MAR09580, whose one catalyst in Human-GEM is SLC8B1, which that
    table removes, takes no value and the flag False in the neuronal variant, where the base graph gives it SLC8B1's.
    The gene and protein split runs later and keeps the expression columns where they are (gene and reaction nodes; a
    protein node takes the flags as False). A table whose nodes carry no expression columns (the slice lineage, copied
    from data/releases/v0.4) is not passed through this function by either variant.

    brain_expressed on a reaction is the owner's ruling of 8 December 2026 on question 14 (decision 9.169): a reaction
    takes the flag when any of its catalysing genes is flagged, a gene with unknown expression read as not flagged. The
    rule reads the genes' flags, not a threshold on the reaction's value. Where the gene flag is the GTEx threshold
    alone the two agree (a reaction is flagged exactly when its largest catalyst value reaches the threshold); where the
    gene flag also reads another source (amendment item 37b's HPA brain region), only the rule on the genes' flags stays
    equal to the genes. The flag and the value are structural features the encoders read
    (ExperimentData.structural_node_features, through node_brain_expressed and node_brain_expression). Since 26
    December 2026 the rewiring control recomputes both from the rewired catalysts, by applying this function to the
    rewired catalysis edges (graph/rewired_expression_features.rewired_reaction_brain_expression, decision 9.169);
    every rewired run before that date kept the real catalysts' value and flag.

    When the nodes carry expression_below_detection (annotate_cell_class_expression), it is computed again on the
    reaction rows (expression_below_detection_flags, with detection_threshold_ncpm), which keeps it False there, so a
    reaction's flag is the same whether the cell-class annotation ran before this function or after it. The flag is a
    gene's, read on the gene node of a transcription factor (edge_evidence.factor_below_detection_flags).

    Until 12 December 2026, when this function's fix and the flag reached main (decision 9.169), the function found the
    gene end by membership of an index of every node, which a reaction passes too, so it read each gene -> reaction edge
    backwards, took the reactions' own NaN as the value and left every reaction without one: no reaction this function
    wrote before then carries a value (data/releases/v0.4/graph_full, built 6 October 2026: 0 of 12,877 reactions), and
    none carries brain_expressed True."""
    nodes = nodes.copy()
    by_id = nodes.drop_duplicates("node_id").set_index("node_id")
    node_type = by_id["node_type"]
    expressed = by_id["brain_expressed"].eq(True)  # unknown reads as not expressed
    catalysis = edges.loc[edges.relation_type.isin(REACTION_CATALYSIS_RELATIONS), ["source_id", "target_id"]]
    source_type, target_type = catalysis.source_id.map(node_type), catalysis.target_id.map(node_type)
    gene_to_reaction = (source_type == "gene") & (target_type == "reaction")
    reaction_to_gene = (source_type == "reaction") & (target_type == "gene")
    reaction_end = pd.concat([catalysis.target_id[gene_to_reaction], catalysis.source_id[reaction_to_gene]])
    gene_end = pd.concat([catalysis.source_id[gene_to_reaction], catalysis.target_id[reaction_to_gene]])
    flagged_reactions = set(reaction_end.to_numpy()[gene_end.map(expressed).to_numpy(dtype=bool)])
    reaction_mask = nodes.node_type == "reaction"
    reaction_ids = nodes.loc[reaction_mask, "node_id"]
    known = pd.Series(False, index=reaction_ids.index)
    for column in ("brain_median_tpm_max", HPA_BRAIN_REGION_NODE_COLUMN):
        if column not in nodes.columns:
            continue
        gene_values = pd.to_numeric(by_id[column], errors="coerce")
        per_reaction = pd.DataFrame({"reaction": reaction_end.values, "value": gene_end.map(gene_values).values}).dropna().groupby("reaction")["value"].max()
        nodes.loc[reaction_mask, column] = reaction_ids.map(per_reaction).values
        known |= reaction_ids.map(per_reaction).notna()
    nodes.loc[reaction_mask, "brain_expression_known"] = known.values
    nodes.loc[reaction_mask, "brain_expressed"] = reaction_ids.isin(flagged_reactions).values
    if "expression_below_detection" in nodes.columns:
        nodes.loc[reaction_mask, "expression_below_detection"] = expression_below_detection_flags(nodes.loc[reaction_mask], detection_threshold_ncpm).values
    return nodes


@dataclass(frozen=True)
class ExpressionTables:
    """The per-gene tables the expression columns of the gene nodes are read from (load_expression_tables): gtex
    (load_brain_expression), hpa_brain_region (load_hpa_brain_region_expression, None for the rule before item 37b),
    cell_class (load_cell_class_expression, empty when the build has no class table) and a summary of what was read."""
    gtex: pd.DataFrame
    hpa_brain_region: pd.DataFrame | None
    cell_class: pd.DataFrame
    summary: dict


EMPTY_CELL_CLASS_TABLE_COLUMNS = ["ensembl_gene_id", "gene_symbol", "cell_class_ncpm_max"]


def load_expression_tables(gtex_path: Path, hpa_brain_region_path: Path | None, hpa_brain_region_column: str = HPA_BRAIN_REGION_THRESHOLD_COLUMN,
                           cell_class_expression_path: Path | None = None, geo_pineal_directory: Path | None = None,
                           siletti_aggregate_path: Path | None = None, siletti_splatter_path: Path | None = None,
                           hpa_brain_cluster_path: Path | None = None) -> ExpressionTables:
    """The tables attach_expression_values reads, from the same inputs wherever the values are attached. The cell-class
    inputs are load_cell_class_expression's, hpa_brain_cluster_path among them (HPA's per-cluster file, the scale of the
    atlas-derived classes, decision 9.155 (15)).

    hpa_brain_region_path None reads GTEx alone, the rule before amendment item 37b; a path that does not exist is
    refused, since the build would otherwise apply that earlier rule without saying so (scripts/fetch_raw_sources.sh
    fetches the file). A cell-class table that is not given (None, read silently) or does not exist (said on stdout, as
    the base build always has) is read as empty: the transcription gate then drops no factor and
    expression_below_detection follows the brain threshold alone."""
    if hpa_brain_region_path is not None and not hpa_brain_region_path.exists():
        raise FileNotFoundError(f"{hpa_brain_region_path} is missing, and amendment item 37b's region rule reads it (HPA's regional bulk, "
                                "fetched by scripts/fetch_raw_sources.sh)")
    hpa = load_hpa_brain_region_expression(hpa_brain_region_path, hpa_brain_region_column) if hpa_brain_region_path is not None else None
    hpa_summary = ({"path": str(hpa_brain_region_path), "value_column": hpa_brain_region_column, "genes": int(len(hpa)),
                    "regions": int(hpa.hpa_brain_region_count.iloc[0]) if len(hpa) else 0}
                   if hpa is not None else "not read: brain_expressed follows GTEx alone, the rule before amendment item 37b")
    if cell_class_expression_path is not None and cell_class_expression_path.exists():
        cell_class, cell_class_summary = load_cell_class_expression(cell_class_expression_path, gtex_path, geo_pineal_directory,
                                                                    siletti_aggregate_path, siletti_splatter_path, hpa_brain_cluster_path)
    else:
        if cell_class_expression_path is not None:
            print(f"no cell-class expression table at {cell_class_expression_path}: the transcription gate reads GTEx alone, so no factor is dropped "
                  "(a factor's class expression is unknown) and expression_below_detection follows the brain threshold alone")
        cell_class, cell_class_summary = pd.DataFrame(columns=EMPTY_CELL_CLASS_TABLE_COLUMNS), None
    return ExpressionTables(load_brain_expression(gtex_path), hpa, cell_class,
                            {"hpa_brain_region": hpa_summary, "cell_class_expression": cell_class_summary})


def brain_expressed_symbols(tables: ExpressionTables, minimum_tpm: float) -> set[str]:
    """The gene symbols item 37b's region rule calls brain-expressed, read from the tables rather than from a graph's
    nodes: at least minimum_tpm in a brain tissue of GTEx or in a brain region of HPA's regional bulk. The neuronal
    variant's gate on Human-GEM reactions (graph/reactome_import.py, brain_expressed_genes) reads it."""
    symbols = set(tables.gtex.loc[tables.gtex.brain_median_tpm_max >= minimum_tpm, "gene_symbol"])
    if tables.hpa_brain_region is not None:
        hpa = tables.hpa_brain_region
        symbols |= set(hpa.loc[hpa[HPA_BRAIN_REGION_NODE_COLUMN] >= minimum_tpm, "gene_symbol"])
    return {symbol for symbol in symbols if isinstance(symbol, str) and symbol}


def attach_expression_values(nodes: pd.DataFrame, edges: pd.DataFrame, tables: ExpressionTables, minimum_tpm: float,
                             detection_threshold_ncpm: float = DETECTION_THRESHOLD_NCPM) -> pd.DataFrame:
    """Every expression column of the nodes, from the tables: annotate_brain_expression (the region rule of amendment
    item 37b), annotate_cell_class_expression and propagate_brain_expression_to_reactions, in that order.

    Item 37b rules that the values are attached after the last build stage that adds gene nodes. The base build calls
    this once its layers are built, and experiments/build_neuronal_graph_variant.py, the last stage that adds gene nodes
    (the gene and protein split adds protein nodes, the drug entry variant drug and allele nodes), calls it again on
    its finished table, so a gene node the manganese or neuronal stage added takes its values like any other; since 14
    December 2026 experiments/build_manganese_graph_variant.py also calls it on its own finished table, so the
    manganese graph carries them too. Every
    gene node is annotated afresh, so with the same tables a node the base build annotated keeps its values, and every
    reaction takes its value and flag again from the catalysis edges of the table it is called on."""
    nodes = annotate_brain_expression(nodes, tables.gtex, minimum_tpm, tables.hpa_brain_region)
    nodes = annotate_cell_class_expression(nodes, tables.cell_class, minimum_tpm, detection_threshold_ncpm)
    return propagate_brain_expression_to_reactions(nodes, edges, detection_threshold_ncpm)


def gene_nodes_missing_expression(nodes: pd.DataFrame, tables: ExpressionTables) -> dict[str, list[str]]:
    """The check item 37b asks for: per expression column, the gene nodes whose symbol (or Ensembl id) is in that
    column's table and that carry no value in it, sorted. Every list is empty on a graph whose values were attached
    after its last gene node was added; a column the nodes do not have counts as missing on every such node.

    Columns and tables: brain_median_tpm_max (GTEx), hpa_brain_region_max (HPA's regional bulk, when read),
    cell_class_ncpm_max (the cell-class table, when it holds rows)."""
    genes = nodes[nodes.node_type == "gene"]
    pairs = [("brain_median_tpm_max", tables.gtex)]
    if tables.hpa_brain_region is not None:
        pairs.append((HPA_BRAIN_REGION_NODE_COLUMN, tables.hpa_brain_region))
    if len(tables.cell_class):
        pairs.append(("cell_class_ncpm_max", tables.cell_class))
    missing: dict[str, list[str]] = {}
    for column, table in pairs:
        symbols = set(table.gene_symbol.dropna().astype(str)) - {""}
        ensembl_ids = set(table.ensembl_gene_id.dropna().astype(str))
        in_table = genes.gene_symbol.isin(symbols)
        if "ensembl_gene_id" in genes.columns:
            in_table |= genes.ensembl_gene_id.isin(ensembl_ids)
        values = pd.to_numeric(genes[column], errors="coerce") if column in genes.columns else pd.Series(float("nan"), index=genes.index)
        missing[column] = sorted(genes.node_id[in_table & values.isna()].astype(str))
    return missing


def restrict_transcription_edges_to_expressed_factors(nodes: pd.DataFrame, edges: pd.DataFrame, minimum_tpm: float) -> tuple[pd.DataFrame, dict]:
    """Drop regulates_transcription_of edges whose factor the expression sources place nowhere (decision 9.76, the
    owner, 20 October 2026): the factor is known in the cell-class table at 0 in every class, brain and peripheral,
    **and** known in GTEx below minimum_tpm in every tissue of the body. A factor expressed anywhere keeps its
    regulon, and the limiting-step rule of the linear-response encoder attenuates it by the class weights; a factor
    absent from either table keeps it too, because absence from a table is a mapping gap rather than evidence of
    absence. Until 20 October 2026 the gate dropped every factor known below minimum_tpm in every brain tissue
    (design section 3.3), which lost 213 edges of 16 factors on the v5 build, among them PHOX2A (locus coeruleus),
    CRX (pineal) and TBX1, which bulk GTEx cannot see, and FOXE1, whose thyroid hormone reaches the brain; the counts
    of that rule are returned beside the new ones so a build summary records both. They read GTEx's
    brain_median_tpm_max and not brain_expressed, so that amendment item 37b's region rule, which brain_expressed
    follows since 12 December 2026, does not change what they count.

    The gate itself reads neither brain_expressed nor HPA's regional bulk, as decision 9.76 words it, so a factor that
    the region rule calls brain-expressed on HPA's value alone is still dropped when it is at 0 in every class and below
    minimum_tpm in every GTEx tissue. That the gate does not read item 37b's region rule is ruled (decision 9.76, 7
    December 2026); the edges and factors so dropped are counted, so the build shows how many it drops.

    Returned counts: the edges before; the edges and factors the gate drops, and those of them whose factor is
    brain-expressed on HPA's regional bulk alone; the edges and factors the brain-TPM gate would have dropped, split
    into those now kept because a cell class expresses the factor, those kept because a tissue of the body does and
    those still dropped; the edges whose factor carries expression_below_detection (kept, with the lowered prior); and
    the edges whose factor is unknown to both tables (GTEx and the cell-class table)."""
    by_id = nodes.set_index("node_id")
    is_transcription = edges.relation_type == "regulates_transcription_of"
    column = lambda name, default: edges.source_id.map(by_id[name]).fillna(default) if name in by_id.columns else pd.Series(default, index=edges.index)  # noqa: E731
    gtex_brain_known = column("brain_median_tpm_max", float("nan")).notna()
    gtex_brain_expressed = column("brain_median_tpm_max", -1.0).astype(float) >= minimum_tpm
    hpa_region_expressed = column(HPA_BRAIN_REGION_NODE_COLUMN, -1.0).astype(float) >= minimum_tpm
    body_known = column("body_median_tpm_max", float("nan")).notna()
    body_expressed = column("body_median_tpm_max", -1.0).astype(float) >= minimum_tpm
    class_known = column("cell_class_expression_known", False).astype(bool)
    class_max = column("cell_class_ncpm_max", float("nan")).astype(float)
    below_detection = column("expression_below_detection", False).astype(bool)
    brain_gate_would_drop = is_transcription & gtex_brain_known & ~gtex_brain_expressed
    dropped = is_transcription & class_known & (class_max == 0.0) & body_known & ~body_expressed
    kept_by_class = brain_gate_would_drop & ~dropped & class_known & (class_max > 0.0)
    kept_by_body = brain_gate_would_drop & ~dropped & ~kept_by_class & body_known & body_expressed
    dropped_brain_expressed_by_hpa = dropped & hpa_region_expressed
    kept_unknown_to_both = is_transcription & ~gtex_brain_known & ~class_known
    flagged = is_transcription & ~dropped & below_detection
    factors = lambda mask: int(edges.loc[mask, "source_id"].nunique())  # noqa: E731
    counts = {
        "transcription_edges_before": int(is_transcription.sum()),
        "transcription_edges_dropped_factor_unexpressed": int(dropped.sum()),
        "transcription_factors_dropped": factors(dropped),
        "transcription_edges_dropped_factor_brain_expressed_by_hpa_brain_region": int(dropped_brain_expressed_by_hpa.sum()),
        "transcription_factors_dropped_brain_expressed_by_hpa_brain_region": factors(dropped_brain_expressed_by_hpa),
        "transcription_edges_the_brain_tpm_gate_would_have_dropped": int(brain_gate_would_drop.sum()),
        "transcription_factors_the_brain_tpm_gate_would_have_dropped": factors(brain_gate_would_drop),
        "transcription_edges_kept_by_cell_class_expression": int(kept_by_class.sum()),
        "transcription_factors_kept_by_cell_class_expression": factors(kept_by_class),
        "transcription_edges_kept_by_body_expression": int(kept_by_body.sum()),
        "transcription_factors_kept_by_body_expression": factors(kept_by_body),
        "transcription_edges_factor_below_detection": int(flagged.sum()),
        "transcription_factors_below_detection": factors(flagged),
        "transcription_edges_kept_factor_expression_unknown": int(kept_unknown_to_both.sum()),
        "transcription_factors_expression_unknown": factors(kept_unknown_to_both),
    }
    return edges[~dropped].copy(), counts


def tag_currency(nodes: pd.DataFrame, degree_quantile_threshold: float) -> pd.DataFrame:
    """The degree rule over the metabolites, then the name rule over every metabolite (never a gene whose symbol spells
    a listed name: the fourth defect of tag_currency_metabolites).

    The second pass is what keeps a species' copies agreeing: a node added after this runs would otherwise carry
    whatever is_currency its adder wrote, which gave thirteen species copies that disagreed (defect 3 of
    tag_currency_metabolites). A build that adds nodes afterwards calls retag_currency_by_name again at the end."""
    metabolites = nodes[nodes.node_type == "metabolite"]
    tagged = tag_currency_metabolites(
        dict(zip(metabolites.node_id, metabolites.display_name)),
        dict(zip(metabolites.node_id, metabolites.degree)),
        degree_quantile_threshold=degree_quantile_threshold,
    )
    tagged = retag_currency_by_name(list(nodes.node_id), list(nodes.display_name), tagged, node_types=list(nodes.node_type))
    nodes = nodes.copy()
    nodes["is_currency"] = nodes.node_id.isin(tagged)
    return nodes


def largest_connected_component_fraction(nodes: pd.DataFrame, edges: pd.DataFrame, exclude_currency: bool) -> float:
    excluded = set(nodes.loc[nodes["is_currency"], "node_id"]) if exclude_currency and "is_currency" in nodes else set()
    adjacency: dict[str, list[str]] = defaultdict(list)
    for source, target in zip(edges.source_id, edges.target_id):
        if source in excluded or target in excluded:
            continue
        adjacency[source].append(target)
        adjacency[target].append(source)
    all_nodes = [node_id for node_id in nodes.node_id if node_id not in excluded]
    seen: set[str] = set()
    largest = 0
    for start in all_nodes:
        if start in seen:
            continue
        queue = deque([start])
        seen.add(start)
        size = 0
        while queue:
            current = queue.popleft()
            size += 1
            for neighbor in adjacency.get(current, ()):
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append(neighbor)
        largest = max(largest, size)
    return largest / max(1, len(all_nodes))


def summarize(nodes: pd.DataFrame, edges: pd.DataFrame) -> dict:
    metabolites = nodes[nodes.node_type == "metabolite"]
    reactions = nodes[nodes.node_type == "reaction"]
    genes = nodes[nodes.node_type == "gene"]
    return {
        "nodes_by_type": {key: int(value) for key, value in nodes.node_type.value_counts().items()},
        "gene_nodes_in_metabolic_layer": int(genes["in_metabolic_layer"].eq(True).sum()) if "in_metabolic_layer" in genes else 0,
        "edges_by_relation": {key: int(value) for key, value in edges.relation_type.value_counts().items()},
        "metabolites_by_compartment": {key: int(value) for key, value in metabolites.compartment.value_counts().items()},
        "currency_metabolites": int(metabolites.is_currency.sum()),
        "transport_reactions": int(reactions.is_transport.sum()),
        "reversible_reactions": int(reactions.reversible.sum()),
        "reactions_without_gene": int((reactions.gene_reaction_rule.fillna("") == "").sum()),
        "largest_component_fraction_all": largest_connected_component_fraction(nodes, edges, exclude_currency=False),
        "largest_component_fraction_without_currency": largest_connected_component_fraction(nodes, edges, exclude_currency=True),
    }


def join_edge_layers(nodes: pd.DataFrame, edge_tables: list[pd.DataFrame]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The layers' edges joined and deduplicated, split into those whose two ends are nodes, which the graph keeps,
    and those with an end that is not a node, which it drops (dropped_edge_counts counts them for graph_summary.json).
    The kept edges are the ones every build has kept; counting the dropped ones began on 5 December 2026."""
    edges = pd.concat(edge_tables, ignore_index=True).drop_duplicates()
    node_ids = set(nodes.node_id)
    has_a_node_at_both_ends = edges.source_id.isin(node_ids) & edges.target_id.isin(node_ids)
    return edges[has_a_node_at_both_ends], edges[~has_a_node_at_both_ends]


def dropped_edge_counts(dropped: pd.DataFrame) -> dict:
    """graph_summary.json's edges_dropped_without_a_node_at_an_end: how many edges join_edge_layers dropped, in all
    and by the evidence_source of their layer."""
    sources = dropped.evidence_source.fillna("unrecorded") if "evidence_source" in dropped else pd.Series(["unrecorded"] * len(dropped), dtype=object)
    return {"edges": int(len(dropped)),
            "by_evidence_source": {str(source): int(count) for source, count in sources.value_counts().sort_index().items()}}


def build_physiology_graph(
    model_path: Path,
    output_directory: Path,
    genes_table_path: Path | None = None,
    degree_quantile_threshold: float = 0.995,
    signaling_interactions_path: Path | None = None,
    transcription_regulons_path: Path | None = None,
    small_molecule_path: Path | None = None,
    metabolites_table_path: Path | None = None,
    model_yaml_path: Path | None = None,
    brain_expression_path: Path | None = None,
    brain_expression_minimum_tpm: float = BRAIN_EXPRESSION_MINIMUM_TPM,
    curated_edge_sign_overrides_path: Path | None = DEFAULT_CURATED_EDGE_SIGN_OVERRIDES_PATH,
    admitted_receptor_g_alpha_coupling_path: Path | None = DEFAULT_ADMITTED_RECEPTOR_G_ALPHA_COUPLING_PATH,
    cell_class_expression_path: Path | None = None,
    geo_pineal_directory: Path | None = None,
    siletti_aggregate_path: Path | None = None,
    detection_threshold_ncpm: float = DETECTION_THRESHOLD_NCPM,
    typed_coupling_relations: bool = True,
    siletti_splatter_path: Path | None = None,
    hpa_brain_cluster_path: Path | None = None,
    hpa_brain_region_path: Path | None = None,
    hpa_brain_region_column: str = HPA_BRAIN_REGION_THRESHOLD_COLUMN,
) -> dict:
    """Build the graph into output_directory and return its summary (module docstring). hpa_brain_region_path is HPA's
    regional bulk, the second table of amendment item 37b's region rule; None builds brain_expressed on GTEx alone, the
    rule before item 37b, which the command line never does."""
    model = load_human_gem(model_path)
    nodes, edges = build_metabolic_layer(model, gene_symbols_from_table(genes_table_path), model_yaml_path)
    edge_tables = [edges]
    if signaling_interactions_path is not None and signaling_interactions_path.exists():
        nodes, signaling_edges, sign_override_counts = build_signaling_layer(
            nodes, signaling_interactions_path,
            curated_sign_overrides=load_curated_edge_sign_overrides(curated_edge_sign_overrides_path),
            admitted_receptor_g_alpha_coupling=load_admitted_receptor_g_alpha_coupling(admitted_receptor_g_alpha_coupling_path),
            transducer_role_of_pair=load_receptor_g_alpha_transducer_roles(admitted_receptor_g_alpha_coupling_path),
            typed_coupling_relations=typed_coupling_relations,
            g_beta_gamma_stimulation_ruled_edges=G_BETA_GAMMA_STIMULATION_RULED_EDGES)
        print(f"curated edge sign overrides: {sign_override_counts}")
        edge_tables.append(signaling_edges)
    if transcription_regulons_path is not None and transcription_regulons_path.exists():
        nodes, transcription_edges = build_transcription_layer(nodes, transcription_regulons_path)
        edge_tables.append(transcription_edges)
    if small_molecule_path is not None and small_molecule_path.exists() and metabolites_table_path is not None:
        nodes, small_molecule_edges = build_small_molecule_layer(nodes, small_molecule_path, metabolites_table_path)
        edge_tables.append(small_molecule_edges)
    edges, edges_without_a_node_at_an_end = join_edge_layers(nodes, edge_tables)
    brain_expression_counts: dict = {}
    if brain_expression_path is not None and brain_expression_path.exists():
        tables = load_expression_tables(brain_expression_path, hpa_brain_region_path, hpa_brain_region_column, cell_class_expression_path,
                                        geo_pineal_directory, siletti_aggregate_path, siletti_splatter_path, hpa_brain_cluster_path)
        # the reactions take their values before the gate runs, which drops regulates_transcription_of edges only and
        # so leaves every catalyzed_by edge the propagation reads
        nodes = attach_expression_values(nodes, edges, tables, brain_expression_minimum_tpm, detection_threshold_ncpm)
        edges, brain_expression_counts = restrict_transcription_edges_to_expressed_factors(nodes, edges, brain_expression_minimum_tpm)
        genes = nodes[nodes.node_type == "gene"]
        by_gtex = genes.brain_median_tpm_max.fillna(-1.0) >= brain_expression_minimum_tpm
        brain_expression_counts.update({
            "brain_expression_minimum_tpm": brain_expression_minimum_tpm,
            "cell_class_detection_threshold_ncpm": detection_threshold_ncpm,
            "gene_nodes_with_brain_expression_known": int(genes.brain_expression_known.sum()),
            "gene_nodes_brain_expressed": int(genes.brain_expressed.sum()),
            "gene_nodes_brain_expressed_by_gtex": int(by_gtex.sum()),
            "gene_nodes_brain_expressed_by_hpa_brain_region_alone": int((genes.brain_expressed & ~by_gtex).sum()),
            "gene_nodes_with_cell_class_expression_known": int(genes.cell_class_expression_known.sum()),
            "gene_nodes_expression_below_detection": int(genes.expression_below_detection.sum()),
            "hpa_brain_region": tables.summary["hpa_brain_region"],
            "cell_class_expression": tables.summary["cell_class_expression"],
        })
        print(f"transcription gate: {brain_expression_counts}")
    degree = pd.concat([edges.source_id, edges.target_id]).value_counts()
    nodes = nodes.copy()
    nodes["degree"] = nodes.node_id.map(degree).fillna(0).astype(int)
    nodes = tag_currency(nodes, degree_quantile_threshold)
    output_directory.mkdir(parents=True, exist_ok=True)
    import os

    for name, table in (("nodes.parquet", nodes), ("edges.parquet", edges)):  # atomic replace so a concurrent reader never sees a partial file
        table.to_parquet(output_directory / (name + ".tmp"), index=False)
        os.replace(output_directory / (name + ".tmp"), output_directory / name)
    (output_directory / "relation_types.json").write_text(json.dumps(RELATION_TYPES))
    summary = summarize(nodes, edges)
    reactions = nodes[nodes.node_type == "reaction"]
    summary["reactions_with_subsystem"] = int((reactions.subsystem.fillna("") != "").sum())
    summary["distinct_subsystems"] = int(reactions.subsystem.fillna("").replace("", pd.NA).nunique())
    summary["brain_expression"] = brain_expression_counts
    # the sign overrides, the coupling filter, the G-protein edge types and decision 9.97's G beta gamma sign change, so
    # the graph records what its build did
    summary["signaling_layer_counts"] = sign_override_counts if signaling_interactions_path is not None and signaling_interactions_path.exists() else {}
    # the edges dropped when the layers are joined because an end is not a node (experiments/report_build_exclusions.py)
    summary["edges_dropped_without_a_node_at_an_end"] = dropped_edge_counts(edges_without_a_node_at_an_end)
    (output_directory / "graph_summary.json").write_text(json.dumps(summary, indent=1))
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model-path", type=Path, default=Path("data/raw/Human-GEM/model/Human-GEM.xml"))
    parser.add_argument("--genes-table", type=Path, default=Path("data/raw/Human-GEM/model/genes.tsv"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed/graph"))
    parser.add_argument("--degree-quantile-threshold", type=float, default=0.995)
    parser.add_argument("--signaling", type=Path, default=Path("data/raw/omnipath/omnipath_interactions.tsv"))
    parser.add_argument("--transcription", type=Path, default=Path("data/raw/omnipath/collectri_interactions.tsv"))
    parser.add_argument("--small-molecule", type=Path, default=Path("data/raw/omnipath/small_molecule_protein.tsv"))
    parser.add_argument("--metabolites-table", type=Path, default=Path("data/raw/Human-GEM/model/metabolites.tsv"))
    parser.add_argument("--model-yaml", type=Path, default=Path("data/raw/Human-GEM/model/Human-GEM.yml"), help="source of reaction subsystems when the SBML has no groups")
    parser.add_argument("--brain-expression", type=Path, default=DEFAULT_GTEX_MEDIAN_TPM_PATH,
                        help="GTEx median-TPM GCT file; gene nodes get brain and whole-body expression attributes, and the transcription gate reads the body maximum")
    parser.add_argument("--hpa-brain-region", type=Path, default=DEFAULT_HPA_BRAIN_REGION_PATH,
                        help="the Human Protein Atlas regional bulk (rna_brain_region_hpa), the second table of amendment item 37b's region rule: a gene is "
                             "brain-expressed when it reaches the threshold in any brain tissue of GTEx or any brain region of this file. Refused when absent")
    parser.add_argument("--hpa-brain-region-column", choices=HPA_BRAIN_REGION_VALUE_COLUMNS, default=HPA_BRAIN_REGION_THRESHOLD_COLUMN,
                        help="which of the regional file's columns meets the threshold: TPM by the owner's ruling of 7 December 2026 (item 37b), "
                             "HPA_BRAIN_REGION_THRESHOLD_COLUMN, the default; another column is read only when this names it")
    parser.add_argument("--brain-expression-minimum-tpm", type=float, default=BRAIN_EXPRESSION_MINIMUM_TPM,
                        help="the brain expression threshold: a GTEx median TPM in at least one brain tissue, or the same value of --hpa-brain-region-column in "
                             "at least one HPA brain region (item 37b); the same threshold over every GTEx tissue of the body in the transcription gate")
    parser.add_argument("--cell-class-expression", type=Path, default=DEFAULT_CELL_CLASS_EXPRESSION_PATH,
                        help="Human Protein Atlas single-nucleus cluster types, pooled into the brain cell classes; with --brain-expression, the transcription gate drops a factor's regulon only when the factor is at 0 in every class and below the TPM threshold in every tissue of the body (decision 9.76)")
    parser.add_argument("--geo-pineal-dir", type=Path, default=DEFAULT_GEO_PINEAL_DIRECTORY,
                        help="GEO GSE100472 raw counts and NCBI annotation (owner-supplied; GEO refuses automated readers), the source of the pineal class; the thyroid, pancreatic islet and pituitary classes come from the GTEx file. Pass an absent path to build the classes without the pineal")
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH,
                        help="the adult human brain atlas's genes x clusters aggregate (Siletti et al. 2023), the source of the 31 nuclei of cluster 314 that purkinje_neuron takes beside HPA's 11 (decision 9.155 (13)) and of the serotonergic and medial habenula classes (clusters 397 and 334, amendment item 37b); pass an absent path to build without them")
    parser.add_argument("--siletti-splatter", type=Path, default=DEFAULT_SILETTI_SPLATTER_PATH,
                        help="the atlas's CELLxGENE Splatter supercluster file (scripts/fetch_raw_sources.sh --with-cellxgene), the source of item 37b's three cholinergic classes (subclusters of cluster 400); pass an absent path to build without them")
    parser.add_argument("--hpa-brain-cluster", type=Path, default=Path("data/raw/hpa/rna_single_nuclei_brain_cluster/rna_single_nuclei_brain_cluster.tsv.zip"),
                        help="HPA's per-cluster file of version 26.0 (scripts/fetch_raw_sources.sh), whose clusters give HPA's own normalisation, the scale of every atlas-derived class (decision 9.155 (15)); without it those classes and purkinje_neuron are left out")
    parser.add_argument("--cell-class-detection-threshold-ncpm", type=float, default=DETECTION_THRESHOLD_NCPM,
                        help="a factor that is not brain-expressed and whose largest cell-class value is under this keeps its regulon with expression_below_detection set, which lowers its edges' prior (configs/edge_prior_tiers.csv)")
    parser.add_argument("--curated-edge-sign-overrides", type=Path, default=DEFAULT_CURATED_EDGE_SIGN_OVERRIDES_PATH,
                        help="signs the source annotates one way and the physiology requires the other way (decision 9.10a); pass an absent path to build without them")
    parser.add_argument("--admitted-receptor-g-alpha-coupling", type=Path, default=DEFAULT_ADMITTED_RECEPTOR_G_ALPHA_COUPLING_PATH,
                        help="GtoPdb primary and secondary transducers per receptor (decision 9.23); a signed edge from an annotated receptor into a G alpha the annotation does not list is dropped. Pass an absent path to keep every coupling edge")
    parser.add_argument("--no-typed-coupling-relations", dest="typed_coupling_relations", action="store_false",
                        help="leave receptor-to-G-alpha coupling, G-alpha-to-cyclase and G beta gamma-to-cyclase edges as activates and inhibits, the "
                             "graph before decisions 9.86 and 9.97 typed them, for the ablation of the G-protein edge types; decision 9.97's sign changes "
                             "of the G beta gamma edges into ADCY5 and ADCY6 are kept, as activates")
    arguments = parser.parse_args()
    summary = build_physiology_graph(arguments.model_path, arguments.output_dir, arguments.genes_table, arguments.degree_quantile_threshold,
                                     arguments.signaling, arguments.transcription, arguments.small_molecule, arguments.metabolites_table, arguments.model_yaml,
                                     arguments.brain_expression, arguments.brain_expression_minimum_tpm,
                                     arguments.curated_edge_sign_overrides,
                                     arguments.admitted_receptor_g_alpha_coupling,
                                     arguments.cell_class_expression, arguments.geo_pineal_dir, arguments.siletti_aggregate,
                                     arguments.cell_class_detection_threshold_ncpm, arguments.typed_coupling_relations,
                                     arguments.siletti_splatter, arguments.hpa_brain_cluster, arguments.hpa_brain_region,
                                     arguments.hpa_brain_region_column)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
