"""Build the neuronal and oxidative graph variant on top of a graph directory, by default the manganese variant, into
<output-dir>: the Reactome layer with neuronal ion pools and a membrane potential node
(mechanistic_pathway_learning/graph/reactome_import.py), release regulation by auto- and heteroreceptors
(graph/neurotransmission_regulation.py) and curated oxidant sources and targets (graph/oxidative_regulation.py).

Inputs: the Reactome exports of the release experiments/fetch_reactome_pathways.py fetched, through the link
data/raw/reactome/current (the latest release until the lockbox is drawn, decision 9.111), UniProt for
accession -> gene symbol, ChEBI for the ChEBI -> Human-GEM bridge of the laboratory labels (after the merges of
REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM, amendment item 37o, ruling Q4), Human-GEM's SBML for ion charges and transport
stoichiometry, GTEx median TPM and the Human Protein Atlas regional bulk for the brain-expressed catalysts (amendment
item 37b's region rule, build_physiology_graph.brain_expressed_symbols; GTEx alone until 12 December 2026), and the
curated tables docs/curated_presynaptic_receptors.csv, docs/curated_oxidant_targets.csv and
docs/curated_oxidant_sources.csv. The organelle channel reactions of decision 9.75 rest on UniProt's catalytic
activities, pinned by experiments/fetch_organelle_channel_annotations.py and checked by
tests/test_organelle_channel_annotations.py.

This is the last build stage that adds gene nodes (the gene and protein split after it adds protein nodes, the drug
entry variant drug and allele nodes), so once every layer is added it attaches the expression values again to the
finished table (build_physiology_graph.attach_expression_values, from the same inputs and with the same defaults as the
base build, the cell-class inputs included). Every reaction of that table then takes its brain expression value and flag
from the catalysis edges the table holds (decision 9.169), a reaction this stage adds among them and MAR08613, whose one
catalyst is the curated GENE:MMACHC edge, while an edge HUMAN_GEM_CATALYSIS_REMOVED removes no longer counts. It refuses
to write a table on which a gene node whose symbol is in an expression table carries no value
(build_physiology_graph.gene_nodes_missing_expression). Amendment item 37b: until 12 December 2026 the values were
attached by the base build only, so the gene nodes the manganese variant and this stage added carried none. A base graph
that carries no expression columns (the slice lineage, copied from data/releases/v0.4) is written without them, as
before.

Usage:
  python experiments/build_neuronal_graph_variant.py --base-graph-dir data/processed/graph_manganese --output-dir data/processed/graph_neuronal
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.evidence.laboratory_abnormality_labels import (
    ChemicalDefinition,
    human_gem_metabolites_by_chebi,
    map_definition_to_metabolites,
    read_chebi_relations,
)
from mechanistic_pathway_learning.graph.build_physiology_graph import (
    BRAIN_EXPRESSION_MINIMUM_TPM,
    DEFAULT_CELL_CLASS_EXPRESSION_PATH,
    DEFAULT_GEO_PINEAL_DIRECTORY,
    DEFAULT_GTEX_MEDIAN_TPM_PATH,
    DEFAULT_HPA_BRAIN_REGION_PATH,
    DEFAULT_SILETTI_AGGREGATE_PATH,
    DEFAULT_SILETTI_SPLATTER_PATH,
    DETECTION_THRESHOLD_NCPM,
    HPA_BRAIN_REGION_THRESHOLD_COLUMN,
    HPA_BRAIN_REGION_VALUE_COLUMNS,
    ExpressionTables,
    attach_expression_values,
    brain_expressed_symbols,
    gene_nodes_missing_expression,
    load_expression_tables,
)
from mechanistic_pathway_learning.graph.human_gem_corrections import read_human_gem_metabolites, read_human_gem_sbml_text
from mechanistic_pathway_learning.graph.siletti_cluster_classes import DEFAULT_HPA_BRAIN_CLUSTER_PATH
from mechanistic_pathway_learning.graph.neurotransmission_regulation import add_release_regulation
from mechanistic_pathway_learning.graph.node_descriptors import metabolite_charges_from_sbml
from mechanistic_pathway_learning.graph.brenda_enzyme_regulation import (
    DEFAULT_BRENDA_REGULATION_PATH,
    add_brenda_enzyme_regulation,
    load_brenda_regulation,
)
from mechanistic_pathway_learning.graph.curated_mechanisms import (
    DEFAULT_ALTERNATIVE_MEMBERS_PATH,
    DEFAULT_CURATED_MECHANISMS_PATH,
    add_alternative_members,
    add_curated_mechanisms,
    read_alternative_members,
    read_curated_mechanisms,
)
from mechanistic_pathway_learning.graph.oxidative_regulation import add_oxidative_regulation
from mechanistic_pathway_learning.graph.protein_descriptors import (
    CHANNEL_ACTIVITY_OF_ION, ION_CHANNEL_ACTIVITY, genes_annotated_with_go_terms, read_go_ancestors)
from mechanistic_pathway_learning.graph.reactome_import import (
    read_chebi_charges,
    DEFAULT_MEMBRANE_POTENTIAL_BUILD,
    MEMBRANE_POTENTIAL_BUILDS,
    CuratedReaction,
    PopulationNode,
    ReactionSplit,
    import_reactome_layer,
    reactome_export_paths,
    read_human_gem_participants,
)
from mechanistic_pathway_learning.graph.redox_pools import add_redox_pools

# the inorganic ions whose movement across the plasma membrane carries current, with the Human-GEM base id of each
INORGANIC_IONS = {"Na+": "MAM02519", "K+": "MAM02200", "Ca2+": "MAM01413", "Cl-": "MAM01442", "Mg2+": "MAM02482"}
# Reactome ion entities that no Human-GEM ion table holds, {name: (base id, charge)}, given a charge here so that
# ions_moved_inward counts them and the net charge sees them; none has a pool of its own. Empty since 5 December 2026.
# History, as built on Human-GEM v2.0.1 (14 October to 5 December 2026): the ChEBI bridge could not map Reactome's
# chloride (CHEBI:17996) to MAM01442, which v2.0.1 annotated CHEBI:29311, the chlorine radical, and mapped it through
# the conjugate relation to MAM02144, which v2.0.1 annotated hydrogen chloride (`InChI=1S/ClH/h1H`, CHEBI:17883,
# cytosol only); three of its four compartments in the graph were display-named "Cl-", and `RCT_975340`, "GABR
# heteropentamers:GABA transport **Cl-** from extracellular region to cytosol", moved MAM02144e to MAM02144c. No
# Human-GEM table held that base id, so it had no charge and was not counted as an ion moved. Decision 9.4 (the owner,
# 14 October 2026: "Definitely the second fix for chloride so it's separate from hcl") gave it chloride's charge and
# counted it as an ion WITHOUT merging it into MAM01442 and without a second chloride pool: this table held
# {"Cl- (Reactome)": ("MAM02144", -1)}. The charge was -1 per chloride and never -2 (the owner asked on 14 October 2026
# whether it should be -1 rather than -2); where -2 appears it is NKCC1's arithmetic, Na+ (+1) + K+ (+1) + 2 Cl-
# (2 x -1), which sums to 0 and so drops the current. Decision 9.17 recorded that the remap to MAM01442 was the fix and
# could not be made while MAM01442 carried the radical's id.
# Human-GEM v2.1.1 removed both premises (PRs #1104 and #1106): MAM01442 is annotated chloride, CHEBI:17996, and
# hydrogen chloride is gone, replaced in its five reactions by chloride and H+ (MAM02144c is among MAM01442c's retired
# ids). The bridge maps Reactome's chloride to MAM01442 by its exact id, and the owner chose one chloride (decision
# 9.151 (3), option A of docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md, section 3; the owner, 5
# December 2026: "I accept fix A for chloride"). So Reactome's chloride is Human-GEM's MAM01442 in every compartment,
# INORGANIC_IONS["Cl-"] counts it, its charge is read from the SBML (-1) and from ION_CHEBI_TERM_OF_BASE (CHEBI:17996,
# -1), and the arithmetic 9.4 fixed is unchanged: GABA-A -1, NKCC1 0, KCC2 0 (tests/test_chloride_charge_fix.py).
IONS_WITHOUT_A_HUMAN_GEM_CHARGE: dict[str, tuple[str, int]] = {}
# Reactome ion entities without a pool of their own that share another ion's neuronal pool, {base id: base id of the
# pool} (graph/reactome_import.import_reactome_layer). Empty since 5 December 2026. History: decision 9.75 let
# Reactome's chloride, MAM02144 on Human-GEM v2.0.1 (above), share the neuronal chloride pool without being merged
# into MAM01442, as decision 9.4 ruled, so that a Reactome reaction moving it across the plasma membrane got a
# changes_ion_pool edge to NEURON_MAM01442c, as a Human-GEM reaction does; measured on v5 before that, the 23 Reactome
# reactions on MAM02144, the GABA-A and glycine receptor currents among them, told VM_c and none loaded the pool, whose
# 32 edges all came from Human-GEM. The table held {"MAM02144": "MAM01442"} until 5 December 2026. With one chloride
# (decision 9.151 (3), option A, above) Reactome's chloride species in the cytosol, and under the computed builds
# outside the cell, are the chloride pool nodes themselves, so its reactions load the pools through their own
# substrate and product edges, as Reactome's Na+ and K+ reactions do, and need no alias.
ION_POOL_ALIASES: dict[str, str] = {}
# Gene associations Human-GEM states for a membrane the protein does not sit on (decision 9.75), removed before the
# electrical pass so the current is not the gene's. MAR09580 "transport of Li+ (cytosol to extracellular)" lists
# SLC8B1, NCLX, which is the mitochondrial Na+/Ca2+ exchanger ("Mitochondrion inner membrane", UniProt Q6J4K2;
# Reactome RCT_8949688); the reaction keeps no catalyst, and the plasma-membrane Na+/Ca2+ exchangers NCX1-3 carry
# Human-GEM's other exchange reactions. The location was read from the pinned UniProt proteome
# (data/raw/uniprot/uniprot_human_reviewed.tsv.gz, release 2026_03). Human-GEM v2.1.1 gives MAR09580 SLC8B1 alone, as
# v2.0.1 did.
# History, as built on Human-GEM v2.0.1 (decision 9.75 to 5 December 2026): the table also removed the SR and ER pump
# SERCA (ATP2A1-3, "Endoplasmic reticulum membrane ... Sarcoplasmic reticulum membrane", UniProt P16615) and the Golgi
# pump SPCA (ATP2C1-2, "Golgi apparatus, trans-Golgi network membrane", UniProt P98194) from MAR07629 "transport of
# Ca2+ (cytosol to extracellular)", a plasma-membrane calcium ATPase reaction (2 Ca2+ per ATP) whose gene rule held
# every Ca2+ ATPase family; Reactome carries each pump at its own membrane (RCT_427910, RCT_936883). Human-GEM v2.1.1
# (PR #1116) deprecated MAR07629 into MAR00119, "transport of Ca2+ (cytosol to extracellular), PMCA", with ATP2B1-4
# alone ("Cell membrane", UniProt P20020) and one Ca2+ per ATP, so upstream made those removals itself and the five
# rows went on 5 December 2026 (decision 9.151 (3); docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md,
# section 2). On v2.0.1 graphs each PMCA gene catalysed two extrusion reactions, MAR00119 and MAR07629; on v2.1.1 it
# catalyses one (the owner kept MAR07629 removed on 8 December 2026, decision 9.151, sheet No. 21, and
# tests/test_human_gem_identifier_guards.py checks that no SERCA or SPCA gene is on a plasma-membrane calcium
# reaction). v2.1.1 also gives SERCA, SPCA, the IP3 and ryanodine receptors and TMCO1 the store reactions MAR20212 to
# MAR20216; HUMAN_GEM_REACTIONS_MERGED below folds three of them into Reactome's and the curated nodes, and the Golgi
# pair MAR20213 and MAR20216 stays as v2.1.1 gives it.
HUMAN_GEM_CATALYSIS_REMOVED = {
    ("SLC8B1", "MAR09580"): "NCLX is the mitochondrial Na+/Ca2+ exchanger (RCT_8949688), not a plasma-membrane one",
}
# A member Reactome gives a set whose reaction the protein does not carry at that membrane (decision 9.75). Reactome's
# DefinedSet "TRPs" (RCTE_3295582, 23 members) catalyses RCT_3295579 "TRPs transport extracellular Ca2+ to cytosol",
# and lists the mucolipins MCOLN1 to MCOLN3 among 20 other members, the plasma-membrane TRP channels and the scaffold
# TRPC4AP; so each mucolipin depolarised the neuron. They are the endolysosomal calcium release channels:
# "endolysosome-localized mucolipin transient receptor potential (TRPML) channels" are the "Ca(2+) release channels"
# of the endolysosome (Dong et al. 2010, PMID 20802798), and UniProt places MCOLN1 on the "Late endosome membrane" and
# "Lysosome membrane" with its Ca2+ transport (RHEA:29671) at experimental evidence (Q9GZU1). Their release reaction
# is the curated MAR_TRPML_CALCIUM_RELEASE.
#
# The same table carries the member removals of amendment item 37a that name an entity the repository already
# records, coded here on 27 November 2026 (no graph is built with them yet):
# - 37a (iii), the owner, 13 November 2026 ("accepted"): the muscle-type nicotinic receptor sits on no central cell
#   class, is not added, and "its subunits leave the neuronal entities". CHRND, CHRNE and CHRNG leave RCTE_629590
#   (catalyst of RCT_622325) and its unbound set RCTE_629576; CHRNA1 leaves RCTE_629600 (RCT_622326), RCTE_629592
#   (RCT_629595) and their unbound sets RCTE_629586 and RCTE_629581. The six entities are the ones a Fable pass of
#   13 November 2026 found them in on the Reactome v98 export R-HSA-112316.sbml, the muscle composition being read in
#   UniProt P11230 and in the Concise Guide 2023/24 (PMC11339754), whose "(alpha1)2beta1deltaepsilon" is transliterated
#   here; CHRNB1 is a member of no entity (docs/item37_rulings_draft_2026-11-13.md, appendix).
# - 37a (v): TRPC4AP, "a scaffold rather than a pore subunit", leaves the TRP set (the owner, 13 November 2026, on the
#   proposal that removed it: "that makes way more sense for c. confirm c split."), and TRPV5 and TRPV6 stay out of it
#   "until a pass shows one of them on a central cell class" (the owner, 20 November 2026: "Yea"; the draft, section 5).
#   A Fable pass of 27 November 2026 read sources for these rows and an independent Fable check of 28 November 2026
#   checked it (docs/records/2026-11/item37a_pass_check_2026-11-28.md; the pass's quotations are in its values table
#   under data/raw/, which git does not track). TRPC4AP's removal was ruled on 13 November 2026; the pass of 27 November
#   then read UniProt Q8TEL6 for its row, whose value in the values table is that TRPC4AP is not a pore subunit but an
#   E3 ubiquitin ligase component, and the check of 28 November found the row's quotation of that entry in the saved
#   copy and the row holding (section 3, row 13). For TRPV5 and TRPV6 the two found rodent evidence, and it splits
#   (sections 1, 5 and 8): TRPV5 has one laboratory for it in brain (Kumar et al. 2017 in rat and 2018 in mouse) and one
#   that did not detect it in mouse olfactory bulb (Dong et al. 2012); TRPV6 has two laboratories in mouse hippocampus
#   (Kumar et al. 2017, Jeong et al. 2024), neither with a recorded current, and Dong et al. 2012 found its mRNA in bulb
#   tissue but in none of three identified bulb neuron types; neither has human tissue. Whether that meets 37a (v) is
#   the owner's question (section 8, question 3), so both stay out as ruled. Until 6 December 2026 this comment said the
#   three rows rested on the rulings alone and were owed to a Fable check.
# The importer raises when the release it reads does not give an entity a member named here, so a release that
# renumbers or regroups these entities stops the build instead of leaving a subunit in place, and every gene keeps
# its gene node and its other edges. The table is applied under every --membrane-potential build, so these removals
# change the member_of edges of the computed_from_the_pools build as well as of pores_and_clamped_pools.
# The seven anoctamins RCT_2684901 loses under 37a (v) are not here: since 12 December 2026 they are
# REACTOME_REACTION_CATALYSTS_REMOVED below, keyed by the reaction because the repository records no id for its
# catalyst entity, and applied under pores_and_clamped_pools alone. Owed and not anywhere: the six Kir2, Kir4 and Kir5
# genes that leave Reactome's GIRK entity, which the repository names neither by gene nor by entity or reaction id,
# and which no Reactome export on the machine of 4 December 2026 could supply.
NEURONAL_ENTITIES_HOLDING_A_MUSCLE_NICOTINIC_SUBUNIT = {
    "CHRNA1": ("RCTE_629600", "RCTE_629592", "RCTE_629586", "RCTE_629581"),
    **{gene: ("RCTE_629590", "RCTE_629576") for gene in ("CHRND", "CHRNE", "CHRNG")},
}
REACTOME_ENTITY_MEMBERS_REMOVED = {
    **{(gene, "RCTE_3295582"): "the mucolipins release calcium from the endolysosome (MAR_TRPML_CALCIUM_RELEASE), not from outside the cell"
       for gene in ("MCOLN1", "MCOLN2", "MCOLN3")},
    **{(gene, entity): "a muscle-type nicotinic subunit: that receptor sits on no central cell class and its subunits leave the neuronal entities "
                       "(amendment item 37a (iii)); the entity read on the Reactome v98 export and the muscle composition in UniProt P11230 and the "
                       "Concise Guide 2023/24, PMC11339754 (docs/item37_rulings_draft_2026-11-13.md, appendix)"
       for gene, entities in NEURONAL_ENTITIES_HOLDING_A_MUSCLE_NICOTINIC_SUBUNIT.items() for entity in entities},
    ("TRPC4AP", "RCTE_3295582"): "a scaffold rather than a pore subunit (amendment item 37a (v), ruled on 13 November 2026; the ruling in "
                                 "docs/item37_rulings_draft_2026-11-13.md, section 5). The Fable pass of 27 November 2026 read UniProt "
                                 "Q8TEL6 for its row, whose value is that TRPC4AP is not a pore subunit but an E3 ubiquitin ligase "
                                 "component, and its independent Fable check of 28 November 2026 found the row holding "
                                 "(docs/records/2026-11/item37a_pass_check_2026-11-28.md, section 3, row 13)",
    ("TRPV5", "RCTE_3295582"): "out until a pass shows it on a central cell class (amendment item 37a (v); the ruling in "
                               "docs/item37_rulings_draft_2026-11-13.md, section 5). The Fable pass of 27 November 2026 and its "
                               "independent Fable check of 28 November 2026 found rodent evidence that splits: one laboratory for it in "
                               "rat and mouse brain, one not detecting it in mouse olfactory bulb, no recorded current and no human "
                               "tissue. Whether that meets 37a (v) is the owner's question, so it stays out as ruled "
                               "(docs/records/2026-11/item37a_pass_check_2026-11-28.md, sections 1, 5 and 8)",
    ("TRPV6", "RCTE_3295582"): "out until a pass shows it on a central cell class (amendment item 37a (v); the ruling in "
                               "docs/item37_rulings_draft_2026-11-13.md, section 5). The Fable pass of 27 November 2026 and its "
                               "independent Fable check of 28 November 2026 found rodent evidence: two laboratories in mouse hippocampus, "
                               "neither with a recorded current, one finding its mRNA in mouse olfactory bulb tissue but in none of three "
                               "identified bulb neuron types, and no human tissue. Whether that meets 37a (v) is the owner's question, so "
                               "it stays out as ruled (docs/records/2026-11/item37a_pass_check_2026-11-28.md, sections 1, 5 and 8)",
}

# The structural parts of amendment item 37a that the repository records enough to build, coded on 4 December 2026
# on a branch and on main since 12 December 2026, and read by mechanistic_pathway_learning/graph/reactome_import.py
# under --membrane-potential pores_and_clamped_pools
# alone (the other three builds ignore them, so their graphs are reproduced unchanged). Engineering only: each row
# carries the ruling and the record it rests on, and no source was read for it.
#
# 37a (v): RCT_2684901 "keeps ANO1, ANO2 and ANO6 as three populations and loses ANO3, ANO4, ANO5, ANO7, ANO8, ANO9 and
# ANO10, those genes staying in the graph" (the owner: "use corrected 8b"). The grounds are the corrected 8b of
# docs/item37_rulings_draft_2026-11-13.md, section 8. The importer resolves each row to the catalyst entity of
# RCT_2684901 that holds the gene, and stops the build if that entity takes part in any other reaction, since a
# binding reaction forming it would keep the gene on the route into it; that could not be checked here, the Reactome
# export not being on the machine of 4 December 2026. ANO1, ANO2 and ANO6 as three populations (a split of a Reactome
# reaction, which is not built) is not here; the check of 28 November 2026 also asks whether they are two
# (docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md, 37a).
ANOCTAMINS_THAT_ARE_NOT_THIS_PORE = {
    "ANO3": "not a chloride channel, by TCDB and UniProt",
    "ANO4": "TCDB calls it a cation channel as well as a scramblase, so it does not carry the chloride this reaction moves",
    "ANO5": "TCDB calls it an intracellular calcium-activated chloride channel, not this plasma-membrane pore (its disagreement with UniProt recorded there)",
    "ANO7": "a scramblase, by TCDB and UniProt",
    "ANO8": "not a chloride channel, by TCDB and UniProt",
    "ANO9": "neither source supports a function, and it is below the expression threshold",
    "ANO10": "not a chloride channel, by TCDB and UniProt",
}
REACTOME_REACTION_CATALYSTS_REMOVED = {
    (gene, "RCT_2684901"): f"{grounds} (amendment item 37a (v); docs/item37_rulings_draft_2026-11-13.md, section 8, corrected 8b)"
    for gene, grounds in ANOCTAMINS_THAT_ARE_NOT_THIS_PORE.items()
}
# 37a (vi): "A pore catalyst is classed by what TCDB's entry text and UniProt say it does, not by its TC class
# number"; and (v): "SLC26A8 being kept as a carrier and excluded from the pore test (the owner: "SLC26A8
# accepted.")". SLC26A2 is the second carrier the functional-description screen found on MAR06534
# (docs/item37_rulings_draft_2026-11-13.md, section 8). Both rest on UniProt and TCDB's entry text, which the check of
# 28 November 2026 found to agree (docs/records/2026-11/item37a_pass_check_2026-11-28.md, rows 98, 99, new12 and
# new13, and its table of second sources).
PORE_TEST_CARRIERS = {
    "SLC26A8": "a brain-expressed carrier, an anion exchanger by UniProt Q96RN1 and TCDB 2.A.53.2.14 (amendment item 37a (v) and (vi); "
               "docs/records/2026-11/item37a_pass_check_2026-11-28.md, rows 98 and new12)",
    "SLC26A2": "a carrier, an anion exchanger by UniProt P50443 and TCDB 2.A.53.2.1 (amendment item 37a (vi); "
               "docs/item37_rulings_draft_2026-11-13.md, section 8; docs/records/2026-11/item37a_pass_check_2026-11-28.md, rows 99 and new13)",
}
# 37a (ii) and (v): the reactions split into one node per population, each node taking the catalysts that assemble it.
# Only reactions their genes catalyse directly are split (graph/reactome_import.ReactionSplit says why the Reactome ones
# are not); the importer stops the build when a row's catalysts are not exactly the reaction's. WEIGHTS WAIT ON [P 1].
# Each population node takes one unit of its class or ion, the per-node rule of the build, so these splits add a unit at
# VM_c for Nax (MAR_NAX_SODIUM takes the sodium-only unit beside MAR_SODIUM_LEAK's one NALCN-class unit) and for K_ATP
# (MAR05433's one becomes two), and none for MAR06534 (its carrier node takes none). What the branch that built these
# splits had before it landed on main on 12 December 2026, as history: from 4 to 8 December 2026 Nax took the NALCN
# class by its row, its unit a second NALCN-class unit beside MAR_SODIUM_LEAK's; from 8 December 2026 until the reversal
# the same day Nax took no conductance edge and added no unit (option (c)). 37a (iv) and (vii) give one weight per
# population over the reactions that are the same pore, by the curated same-pore table, which is [P 1] and not filled:
# the K_ATP populations on Reactome's two K_ATP reactions and NALCN on Reactome's RCT_2730664 are not merged with these
# nodes.
#
# Nax takes the sodium-only unit: amendment item 37a of docs/preregistration.md, "Amended 8 December 2026, later" (Nax
# takes the sodium-only conductance unit, option (b); the owner, 8 December 2026, reversing the answer of the same day:
# "that's insane. can't have a sodium channel with no membrane potential conductance", and "Option (b) now", answering
# No. 69 of docs/records/2026-12/owner_question_sheet_2026-12-08.md), on the record
# docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md, section 7.3. Option (b) treats Nax as the build treats its
# other gated pores: every single-ion pore takes its ion's leak conductance whatever gates it (graph/membrane_potential.
# single_ion_pore_conductance_microsiemens_per_square_centimetre), and the Nav, NMDA and nicotinic classes carry edges
# although those pores are closed at rest. Read by that convention, in the record's words, "Nax would be a sodium pore
# gated by extracellular sodium (and, in the Noda laboratory's line, by endothelin-3), carrying the sodium-only
# unit". The row states no class, so, SCN7A passing the ion-matched test of decision 9.129 (2) by its GO annotation,
# the build's rule gives the node the unit of a pore permeable to Na+ alone (graph/membrane_potential.
# conductance_edge_for_a_pore("Na+", None)). Should SCN7A leave GO's pore set or its sodium set, the node would take
# no conductance edge, the outcome the reversal withdrew, so the importer then stops the build rather than return it
# (graph/reactome_import.import_reactome_layer refuses a flagged population node left without its edge). The flag its
# edge carries (NAX_CONDUCTANCE_FLAG, by PopulationNode.conductance_flag) gives the three flags of the amendment, in its
# words where it has them: the sodium-only form is a choice and not a measurement, since no source read gives the
# potassium permeability of a wild-type channel and the mutant's non-selectivity stands against a sodium-only reading;
# the weight is the counted unit of 37a (vii), waiting on [P 1]; and nothing in the graph gates the edge, its gate
# taking no gating edge to the node: SCN7A matches no pattern of graph/reactome_import.voltage_gating_sign, no gating
# edge carries extracellular sodium or endothelin-3 to it, and the extracellular pools take weight 0 at VM_c
# (graph/membrane_potential.clamped_pool_edge_weights). What that branch built from 8 December 2026 until the reversal
# the same day, as history, never on main: option (c), the owner's first answer to No. 69 ("69 accepted suggestion of
# option c";
# amendment item 37a, "Amended 8 December 2026: Nax takes no conductance edge"), under which the node took no
# conductance edge. The node's display name below is unchanged: whether it is reworded (it says "leak") is No. 176 of
# the same question sheet, which the owner has not answered.
NAX_CONDUCTANCE_FLAG = (
    "a pore permeable to Na+ alone with the sodium-only unit, by the convention under which the build's other gated "
    "pores closed at rest (the Nav, NMDA and nicotinic classes) carry conductance edges; the sodium-only form is a choice "
    "and not a measurement, since no source read gives the potassium permeability of a wild-type channel and the "
    "mutant's non-selectivity stands against a sodium-only reading; the weight is the counted unit of 37a (vii), waiting "
    "on [P 1]; and nothing in the graph gates the edge, its gate (extracellular sodium, and endothelin-3 in one "
    "laboratory's line) taking no gating edge to the node (amendment item 37a, \"Amended 8 December 2026, later\", "
    "option (b) of No. 69 of docs/records/2026-12/owner_question_sheet_2026-12-08.md; "
    "docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md, section 7.3)")
POPULATION_SPLITS = (
    ReactionSplit(
        "MAR_SODIUM_LEAK",
        (PopulationNode("MAR_SODIUM_LEAK", ("NALCN",), "NALCN keeps the leak reaction"),
         PopulationNode("MAR_NAX_SODIUM", ("SCN7A",),
                        "Nax, its own population and a different pore from NALCN; with no class stated it takes the sodium-only "
                        "unit, its conductance flagged (amendment item 37a, \"Amended 8 December 2026, later\", option (b))",
                        display_name="sodium leak into the cytosol through Nax (SCN7A)",
                        conductance_flag=NAX_CONDUCTANCE_FLAG)),
        "SCN7A (Nax) is split out of MAR_SODIUM_LEAK as its own population, a different pore from NALCN, with its conductance flagged "
        "(amendment item 37a (v); docs/item37_rulings_draft_2026-11-13.md, section 11, item 3), and takes the sodium-only unit "
        "(amendment item 37a, \"Amended 8 December 2026, later\", option (b)); "
        "one source for Nax's subunit composition (docs/records/2026-11/item37a_pass_check_2026-11-28.md, table of second "
        "sources), with Noland et al. 2022 a second since 8 December 2026 (docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md, "
        "section 8)"),
    ReactionSplit(
        "MAR06534",
        (PopulationNode("MAR06534", ("SLC26A2", "SLC26A8"),
                        "the carrier node, keeping Human-GEM's 1 Cl- : 2 HCO3- exchange; both catalysts are carriers by their functional "
                        "description (PORE_TEST_CARRIERS), so it takes no conductance edge"),
         PopulationNode("MAR06534_CHLORIDE_PORE", ("SLC26A7", "SLC26A9"),
                        "the pore node, carrying chloride alone; SLC26A7 and SLC26A9 are channels by UniProt and TCDB's entry text "
                        "(docs/records/2026-11/item37a_pass_check_2026-11-28.md, rows 93 to 97 and new14, new15). The record reads them "
                        "as homodimers and not a heteromer (row 97), so this one node holds two populations, whose units wait on [P 1]",
                        display_name="transport of chloride (extracellular to cytosol) through SLC26A7 and SLC26A9, the pore node of MAR06534",
                        ions_kept=("Cl-",))),
        "MAR06534 is split into a pore node carrying chloride alone and a carrier node carrying the 1 Cl- : 2 HCO3- stoichiometry, "
        "SLC26A8 being kept as a carrier and excluded from the pore test (amendment item 37a (v); docs/item37_rulings_draft_2026-11-13.md, "
        "sections 8 and 11, item 5)"),
    ReactionSplit(
        "MAR05433",
        (PopulationNode("MAR05433_KIR6_1", ("KCNJ8", "ABCC8", "ABCC9"),
                        "Kir6.1 (KCNJ8) with the sulfonylurea receptors Human-GEM pairs it with, its own population weighted by class "
                        "expression, its reason corrected to mostly non-neuronal (the weighting waits on [P 1])",
                        display_name="potassium efflux through K_ATP channels of Kir6.1 (KCNJ8), a population of MAR05433"),
         PopulationNode("MAR05433_KIR6_2", ("KCNJ11", "ABCC8", "ABCC9"),
                        "Kir6.2 (KCNJ11) with the sulfonylurea receptors Human-GEM pairs it with",
                        display_name="potassium efflux through K_ATP channels of Kir6.2 (KCNJ11), a population of MAR05433")),
        "K_ATP's three reactions are two populations, Kir6.1 (KCNJ8) and Kir6.2 (KCNJ11) (amendment item 37a (v); "
        "docs/item37_rulings_draft_2026-11-13.md, section 11, item 1). Human-GEM's rule for MAR05433 is (ABCC8 and KCNJ8) or "
        "(ABCC9 and KCNJ8) or (ABCC8 and KCNJ11) or (ABCC9 and KCNJ11) (data/raw/Human-GEM/model/Human-GEM.xml; "
        "docs/records/2026-11/item37a_pass_check_2026-11-28.md, section 2.2), so each population takes its Kir6 subunit and both "
        "receptors. Reactome's two K_ATP reactions are not split here: a Reactome split is not built, and their ids are not recorded"),
)
# The charge guard the owner approved on 14 October 2026 ("good call on prophylactically changing the mapper to
# ChEBl term Reactome names"). On Human-GEM v2.0.1 it turned out to be the substantive fix rather than a precaution,
# because NEITHER Human-GEM entity Reactome's chloride could land on was chloride by its own annotation: MAM02144 was
# `InChI=1S/ClH/h1H`, hydrogen chloride, CHEBI:17883 at charge 0, and MAM01442 was CHEBI:29311, "chlorine(.)", a
# radical, also at charge 0. Reactome names CHEBI:17996, chloride, at charge -1, and that is the charge the current
# needs. Since Human-GEM v2.1.1 (PR #1104) MAM01442 is annotated CHEBI:17996 itself, with SBML charge -1, and MAM02144
# is gone (PR #1106); the row that gave MAM02144 chloride's term was retired on 5 December 2026 (decision 9.151 (3),
# option A; IONS_WITHOUT_A_HUMAN_GEM_CHARGE above). Every identifier and charge below was read from the pinned
# `data/raw/chebi/chebi_core.obo.gz` rather than recalled.
# Reading the charge from the term Reactome names, rather than from whichever Human-GEM entity the conjugate-acid
# step in `equivalent_forms` landed on, fixes the whole class: a mapping that crosses a conjugate acid or base
# changes the charge by one proton. Only chloride was affected, on v2.0.1, because the other tracked ions are
# monatomic cations with no protonated form (decision 9.17); since v2.1.1 the bridge maps Reactome's chloride to
# MAM01442 by its exact id, so no tracked ion crosses a conjugate relation, and the guard stays for a release that
# would make one cross again.
ION_CHEBI_TERM_OF_BASE = {
    "MAM02519": "CHEBI:29101",  # sodium(1+)
    "MAM02200": "CHEBI:29103",  # potassium(1+)
    "MAM01413": "CHEBI:29108",  # calcium(2+)
    "MAM01442": "CHEBI:17996",  # chloride, Human-GEM's own annotation since v2.1.1 (v2.0.1: CHEBI:29311, the chlorine radical)
    "MAM02482": "CHEBI:18420",  # magnesium(2+)
}
TRANSMITTER_BASES = {"MAM01736": "dopamine", "MAM02897": "serotonin", "MAM02617": "noradrenaline", "MAM01290": "adrenaline", "MAM01260": "acetylcholine",
                     "MAM02124": "histamine", "MAM01974": "glutamate", "MAM00970": "GABA", "MAM01986": "glycine"}
VESICULAR_TRANSPORTER_GENES = {"SLC18A1", "SLC18A2", "SLC18A3", "SLC32A1", "SLC17A6", "SLC17A7", "SLC17A8"}
# H2O2 everywhere (it diffuses and signals); glycine outside the cell and in vesicles (it is a transmitter)
SIGNALLING_METABOLITES = {"MAM02041": None, "MAM01986": {"e", "v"}}
MANGANESE_CHEBI = "CHEBI:29035"
# Reactome small molecules merged into the Human-GEM metabolite of the same species, taken before the ChEBI bridge is
# tried (amendment item 37o, ruling Q4; the owner: "i thought they NEEDED to be merged ... no other valid options
# exist"). The import gives each the Human-GEM base id and keeps Reactome's compartment letter, so a species has one
# node per compartment; a compartment Human-GEM does not describe gets a node of the Human-GEM base id there. Hydron
# the bridge reaches on neither the v2.1.1 release scripts/fetch_raw_sources.sh pins nor the v2.0.1 release pinned
# before 13 December 2026: Human-GEM annotates H+ (MAM02039) as CHEBI:24636, proton, where Reactome names CHEBI:15378,
# hydron. 3-methoxytyramine and coenzyme A it did not reach on v2.0.1, because MAM00821 and MAM01597 carried ChEBI ids
# absent from ChEBI (ruling Q3); v2.1.1 annotates the two CHEBI:192089 and CHEBI:57287, which the bridge reaches, so
# these two rows keep the merge from resting on upstream's identifiers. Every build before this merge landed on main on
# 6 December 2026 gave hydron a second node in each compartment Reactome names it in: 7 nodes and 90 Reactome edges
# beside Human-GEM's H+, measured on 4 December 2026 on Human-GEM v2.0.1, ChEBI 258 and Reactome v98, when Reactome's
# "3MT" (one node and 3 edges) and "CoA-SH" (two nodes, c and n, and 4 edges) had second nodes too (the counts are held
# as history in docs/drafts/v5_proton_merge_37o_2026-12-06.progress.md). Two consequences of the merge, on that
# measurement: a node Human-GEM does not describe appears, MAM02039v, the vesicle lumen's proton, currency like the
# other nine proton nodes and carrying 14 of the 90 hydron edges; and coenzyme A's 4 Reactome edges move from
# CHEBI57287c and CHEBI57287n, which were not currency, onto MAM01597c and MAM01597n, which are (the name list of
# tag_currency_metabolites holds "coa"), so the coenzyme A of those Reactome reactions receives and no longer sends.
# Each target is the one Human-GEM base id with its KEGG and BiGG ids in v2.0.1 and in v2.1.1 (the comments give
# them). A target the Human-GEM metabolite table does not hold stops the build (reactome_small_molecule_mapper).
REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM = {
    "CHEBI:15378": "MAM02039",  # hydron -> H+ (KEGG C00080, BiGG h)
    "CHEBI:1582": "MAM00821",  # 3-methoxytyramine (KEGG C05587, BiGG 3moxtyr)
    "CHEBI:57287": "MAM01597",  # coenzyme A(4-) -> CoA (KEGG C00010, BiGG coa)
}

# Vesicle loading, release and reverse transport Reactome's chosen pathways leave out, in Human-GEM's form.
# Loading is VMAT2 alone: central, peripheral and enteric neurons express only VMAT2, while VMAT1 (SLC18A1) is
# neuroendocrine, in chromaffin and enterochromaffin cells (Erickson et al. 1996, PMID 8643547). SLC18A1 keeps its
# gene node and its other reactions, since adrenal release reaches the brain through the circulation. Reactome loads dopamine,
# serotonin, GABA and acetylcholine into vesicles but not histamine, noradrenaline or glycine, and its loaded-vesicle
# complexes are formed without consuming the lumen transmitter, so release also takes the lumen copy as a substrate
# (reactome_import.import_reactome_layer). Histamine and noradrenaline are VMAT2 substrates (histamine with 30-fold
# higher affinity for VMAT2 than VMAT1; central, peripheral and enteric neurons express only VMAT2; Erickson et al.
# 1996, PMID 8643547). Glycine and GABA share the vesicular inhibitory amino acid transporter VGAT/SLC32A1, so
# glycinergic neurons have no separate vesicular glycine transporter (Wojcik et al. 2006, PMID 16701208).
# Noradrenaline is made inside the vesicle by dopamine beta-hydroxylase, a constituent of the catecholamine storage
# vesicles with its active site facing the lumen (Rush and Geffen 1980, PMID 6998654), so dopamine in the lumen, not
# noradrenaline in the cytosol, is its substrate. Release is Ca2+-triggered through synaptotagmin, with the Ca2+
# channels recruited to the active zone (Sudhof 2013, PMID 24183019).
CURATED_REACTIONS = [
    CuratedReaction("MAR_HISTAMINE_LOADING", "loading of histamine into secretory vesicles", ("MAM02124c",), ("MAM02124v",), ("SLC18A2",), "VMAT2 substrate (PMID 8643547)"),
    CuratedReaction("MAR_NORADRENALINE_LOADING", "loading of dopamine into noradrenergic vesicles", ("MAM01736c",), ("MAM01736v",), ("SLC18A2",), "VMAT2 substrate (PMID 8643547)"),
    # Human-GEM writes dopamine beta-monooxygenase (MAR06741) in the cytosol: ascorbate + dopamine + O2 ->
    # dehydroascorbate + H2O + noradrenaline. The same reaction with the lumen copies of the amines
    CuratedReaction("MAR_NORADRENALINE_VESICLE_SYNTHESIS", "dopamine beta-monooxygenase (vesicle lumen)", ("MAM01736v", "MAM02630c", "MAM01368c"),
                    ("MAM02617v", "MAM01655c", "MAM02040c"), ("DBH",), "dopamine beta-hydroxylase inside the storage vesicle (PMID 6998654)"),
    CuratedReaction("MAR_GLYCINE_LOADING", "loading of glycine into inhibitory vesicles", ("MAM01986c",), ("MAM01986v",), ("SLC32A1",), "shared vesicular inhibitory amino acid transporter (PMID 16701208)"),
    # Glutamate loading by VGLUT2 and VGLUT3 (decision 9.71). Reactome's loading (R-HSA-210444) is catalysed by its empty
    # glutamate vesicle entity, whose only transporter is VGLUT1 (SLC17A7), and the Human-GEM shortcuts that VGLUT2 and
    # VGLUT3 also catalysed are deleted above, so without this reaction SLC17A6 and SLC17A8 kept only binding edges.
    # "excitatory neurons lacking VGLUT1 express a closely related protein ... Like VGLUT1, this protein localizes to
    # synaptic vesicles and functions as a vesicular glutamate transporter (VGLUT2). The complementary expression of
    # VGLUT1 and 2 defines two distinct classes of excitatory synapse" (Fremeau et al. 2001, PMID 11502256, rat), and
    # "subpopulations of inhibitory neurons as well as cholinergic interneurons, monoamine neurons, and glia express
    # VGLUT3" (Fremeau et al. 2002, PMID 12388773). The lumen copy it makes is a substrate of Reactome's glutamate
    # release by the rule that connects every lumen transmitter to its release (reactome_import.import_reactome_layer);
    # VGLUT1 keeps Reactome's route and is not listed here, so no transporter is counted twice.
    CuratedReaction("MAR_GLUTAMATE_LOADING_VGLUT2_3", "loading of glutamate into synaptic vesicles by VGLUT2 and VGLUT3", ("MAM01974c",), ("MAM01974v",),
                    ("SLC17A6", "SLC17A8"), "vesicular glutamate transporters 2 and 3 (PMID 11502256; PMID 12388773)"),
    CuratedReaction("MAR_HISTAMINE_RELEASE", "release of histamine at the synapse", ("MAM02124v",), ("MAM02124e",), ("SYT1", "STX1A", "SNAP25", "VAMP2"),
                    "Ca2+-triggered exocytosis (PMID 24183019)", release="MAM02124"),
    CuratedReaction("MAR_GLYCINE_RELEASE", "release of glycine at the synapse", ("MAM01986v",), ("MAM01986e",), ("SYT1", "STX1A", "SNAP25", "VAMP2"),
                    "Ca2+-triggered exocytosis (PMID 24183019)", release="MAM01986"),
    # Reverse transport through the plasma-membrane transporter, the other half of the amphetamine mechanism: it raises
    # extracellular monoamine from the cytosolic pool without a vesicle and without depolarisation, while vesicular
    # redistribution empties the vesicle (Schmitz et al. 2001, PMID 11487614). Human-GEM writes these transporters as
    # uptake only, so without this reaction a drug acting on them can only lower extracellular transmitter
    CuratedReaction("MAR_DOPAMINE_EFFLUX", "reverse transport of dopamine (cytosol to extracellular)", ("MAM01736c",), ("MAM01736e",), ("SLC6A3",),
                    "reverse transport through the transporter (PMID 11487614)",
                    catalysis_relation="catalyzes_reverse_transport"),
    CuratedReaction("MAR_NORADRENALINE_EFFLUX", "reverse transport of noradrenaline (cytosol to extracellular)", ("MAM02617c",), ("MAM02617e",), ("SLC6A2",),
                    "reverse transport through the transporter (PMID 11487614)",
                    catalysis_relation="catalyzes_reverse_transport"),
    CuratedReaction("MAR_SEROTONIN_EFFLUX", "reverse transport of serotonin (cytosol to extracellular)", ("MAM02897c",), ("MAM02897e",), ("SLC6A4",),
                    "reverse transport through the transporter (PMID 11487614)",
                    catalysis_relation="catalyzes_reverse_transport"),
    # Human-GEM's MAR01527 "Sodium Transport (Uniport)" lumps every sodium-conducting channel into one reaction: the
    # voltage-gated Nav channels, the hyperpolarisation-activated HCN channels, the NALCN leak channel, the epithelial
    # ENaC subunits and the lysosomal two-pore channels. Their voltage dependence is opposite or absent, so one reaction
    # can carry only one gating sign, and the lumped reaction gave the HCN channels Nav's. Split by family: the Nav
    # channels carry the sodium current that generates the action potential (Catterall et al. 2020, PMID 33199904) and
    # open on depolarisation; the HCN channels carry I_h, open on hyperpolarisation and set the resting potential and
    # rhythmic firing (Biel et al. 2009, PMID 19584315), so their entry of sodium is depolarising while their gating is
    # not; NALCN is a leak, and the atypical SCN7A (Nax) was filed with it as one; the ENaC subunits are epithelial and not
    # voltage-gated. The sources read on 8 December 2026 show no Nax current at resting extracellular sodium, so Nax is
    # not shown to be a leak open at rest; under pores_and_clamped_pools its population takes the sodium-only unit all
    # the same, by the convention under which the build's other gated pores closed at rest carry conductance edges, with
    # its edge flagged (NAX_CONDUCTANCE_FLAG), and MAR_SODIUM_LEAK's row is left as it is for the other builds. HCN conducts
    # potassium as well as sodium, which this reaction leaves out. TPCN1 and TPCN2 are lysosomal and keep Reactome's
    # lysosomal calcium reaction instead of a plasma-membrane sodium one
    # Products are the neuronal pool nodes, so these currents reach the pools as Reactome's ion species do.
    CuratedReaction("MAR_NAV_SODIUM", "sodium entry through voltage-gated sodium channels", ("MAM02519e",), ("NEURON_MAM02519c",),
                    ("SCN1A", "SCN2A", "SCN3A", "SCN4A", "SCN5A", "SCN8A", "SCN9A", "SCN10A", "SCN11A"), "voltage-gated sodium channel (PMID 33199904)"),
    # Calcium entry through the CaV1 (L-type) and CaV3 (T-type) channels, which no imported Reactome pathway and no
    # Human-GEM reaction carries: the graph's one voltage-gated calcium entry was Reactome's presynaptic RCT_210420,
    # catalysed by the CaV2 set (CACNA1A, CACNA1B, CACNA1E; decision 9.69). "The Ca(V)1 subfamily initiates contraction,
    # secretion, regulation of gene expression, integration of synaptic input in neurons, and synaptic transmission at
    # ribbon synapses in specialized sensory cells. ... The Ca(V)3 subfamily is important for repetitive firing of action
    # potentials in rhythmically firing cells such as cardiac myocytes and thalamic neurons" (Catterall 2011, PMID
    # 21746798). T-type channels "can be activated by small depolarizations of the plasma membrane", and "Ca2+ entry via
    # T-type channels can directly regulate intracellular Ca2+ concentrations" (Perez-Reyes 2003, PMID 12506128). Both
    # families open on depolarisation (DEPOLARISATION_ACTIVATED_PATTERN already names CACNA1A to CACNA1I and CACNA1S) and
    # carry Ca2+ inward, so they depolarise and raise the neuronal calcium pool, which drives release and the Ca2+-
    # activated channels. The auxiliary alpha2delta and beta subunits "enhance channel trafficking, increase the
    # expression of functional calcium channels at the plasma membrane and influence the channels' biophysical
    # properties" (Dolphin 2012, PMID 22805911), so they raise the CaV1 reaction's rate as activators rather than
    # catalysing it; the CaV3 alpha1 subunits are written without them. CACNA1F (retina) and CACNA1S (skeletal muscle)
    # are in the family as SCN4A and SCN5A are in the sodium one, and the cell-class weights give each class its share.
    CuratedReaction("MAR_CAV1_CALCIUM", "calcium entry through L-type voltage-gated calcium channels (CaV1)", ("MAM01413e",), ("NEURON_MAM01413c",),
                    ("CACNA1C", "CACNA1D", "CACNA1F", "CACNA1S"), "L-type voltage-gated calcium channel, CaV1 (PMID 21746798; auxiliary subunits PMID 22805911)",
                    activators=("CACNA2D1", "CACNA2D2", "CACNA2D3", "CACNA2D4", "CACNB1", "CACNB2", "CACNB3", "CACNB4")),
    CuratedReaction("MAR_CAV3_CALCIUM", "calcium entry through T-type voltage-gated calcium channels (CaV3)", ("MAM01413e",), ("NEURON_MAM01413c",),
                    ("CACNA1G", "CACNA1H", "CACNA1I"), "T-type voltage-gated calcium channel, CaV3 (PMID 21746798; PMID 12506128)"),
    # Store-operated calcium entry (decision 9.71): "the identification of the STIM proteins as ER Ca(2+) sensors and the
    # Orai proteins as store-operated channels"; "Depletion of Ca(2+) from the ER causes STIM to accumulate at
    # ER-plasma membrane (PM) junctions where it traps and activates Orai channels" (Prakriya and Lewis 2015, PMID
    # 26400989). ORAI1 to ORAI3 are the pores and STIM1 and STIM2 their activators; ORAI is not voltage-gated, so the
    # reaction carries no gating edge, and its calcium entry depolarises and raises the neuronal pool.
    CuratedReaction("MAR_ORAI_CALCIUM", "store-operated calcium entry through ORAI channels", ("MAM01413e",), ("NEURON_MAM01413c",),
                    ("ORAI1", "ORAI2", "ORAI3"), "store-operated calcium channel, ORAI with STIM (PMID 26400989)", activators=("STIM1", "STIM2")),
    # P2X receptors (decision 9.71): "membrane ion channels that open in response to the binding of extracellular ATP",
    # and "All P2X receptors are permeable to small monovalent cations; some have significant calcium or anion
    # permeability" (North 2002, PMID 12270951). Written as the sodium entry every subtype carries, which depolarises and
    # raises the neuronal sodium pool, as the Nav and HCN families are; the calcium permeability of some subtypes is
    # left out, as HCN's potassium is. The ATP that opens them is a currency metabolite in the graph (it sends nothing),
    # so its gating cannot enter as an edge; a P2X gene's perturbation reaches the current through catalysis.
    CuratedReaction("MAR_P2X_CATION_ENTRY", "cation entry through ATP-gated P2X receptors", ("MAM02519e",), ("NEURON_MAM02519c",),
                    ("P2RX1", "P2RX2", "P2RX3", "P2RX4", "P2RX5", "P2RX6", "P2RX7"), "ATP-gated cation channel, P2X (PMID 12270951)"),
    # HCN: mixed sodium and potassium current; its net sign at rest is set explicitly (see CuratedReaction).
    CuratedReaction("MAR_HCN_CURRENT", "mixed sodium and potassium current through HCN channels", ("MAM02519e", "NEURON_MAM02200c"),
                    ("NEURON_MAM02519c", "NEURON_MAM02200e"), ("HCN1", "HCN2", "HCN3", "HCN4"),
                    "hyperpolarisation-activated cation channel, I_h (PMID 19584315)", membrane_potential_sign=1.0),
    # Under --membrane-potential pores_and_clamped_pools this reaction is split by POPULATION_SPLITS (amendment item
    # 37a (v)): NALCN keeps it and SCN7A (Nax) catalyses MAR_NAX_SODIUM, which takes the sodium-only unit, flagged
    # (amendment item 37a, "Amended 8 December 2026, later", option (b));
    # the other builds keep it whole.
    CuratedReaction("MAR_SODIUM_LEAK", "sodium leak into the cytosol", ("MAM02519e",), ("NEURON_MAM02519c",), ("NALCN", "SCN7A"),
                    "sodium leak channel, not voltage-gated (PMID 33199904)"),
    CuratedReaction("MAR_ENAC_SODIUM", "sodium entry through epithelial sodium channels", ("MAM02519e",), ("NEURON_MAM02519c",),
                    ("SCNN1A", "SCNN1B", "SCNN1D", "SCNN1G"), "epithelial sodium channel, not voltage-gated (PMID 33199904)"),
    # Cobalamin's way into the cytosol (decision 9.68 (a)): "Cbl enters mammalian cells by receptor-mediated endocytosis
    # of protein-bound Cbl followed by lysosomal export of free Cbl to the cytosol and further processing to these
    # cofactor forms. The integral membrane proteins LMBD1 and ABCD4 are required for lysosomal release of Cbl"
    # (Fettelschoss et al. 2017, PMID 28572511; LMBD1 is LMBRD1's protein, and the two genes' defects are cblF and
    # cblJ). Human-GEM moves aquacob(III)alamin out of the cell only (MAR08612, cytosol to extracellular, irreversible),
    # so the graph had no entry, and LMBRD1 had no edge out. The entry is written as one step from the extracellular
    # pool to the cytosol, with the endocytosis and the lysosome lumped into it; the two exporters catalyse it, and the
    # cytosolic aquacob(III)alamin feeds MMACHC's processing (docs/curated_dead_end_mechanisms.csv) and from there both
    # cofactors.
    CuratedReaction("MAR_LYSOSOMAL_COBALAMIN_RELEASE", "entry of cobalamin to the cytosol through the lysosome", ("MAM01361e",), ("MAM01361c",),
                    ("LMBRD1", "ABCD4"), "lysosomal release of cobalamin, LMBD1 and ABCD4 (PMID 28572511)"),
    # The organelle channels of decision 9.75, which no imported Reactome pathway and no Human-GEM reaction carries.
    # Their conductances are UniProt's curated catalytic activities (Rhea reactions; experiments/
    # fetch_organelle_channel_annotations.py, data/raw/uniprot/uniprot_organelle_channels.tsv.gz, release 2026_03),
    # the membrane each crosses is the entry's subcellular location, and the direction is the physiological one, since
    # Rhea's "(in)" and "(out)" are nominal sides with no direction. The potassium on either side is the currency
    # metabolite, not the neuronal pool: a counter-ion current is driven by the release it balances, not by the
    # cytosolic potassium content, and a pool substrate would make cytosolic K+ an activator of store release by mass
    # action. So these reactions reach the graph through their catalysts and through the release reactions they
    # activate, and nothing else.
    #
    # TRIC-A and TRIC-B (TMEM38A, TMEM38B): "K(+)(in) = K(+)(out)" (RHEA:29463, by similarity, Q9H6F2 and Q9NVV0),
    # on the "Sarcoplasmic reticulum membrane" and the "Endoplasmic reticulum membrane". Written cytosol to lumen, the
    # countercurrent that balances Ca2+ release: "Cell signalling requires efficient Ca2+ mobilization from intracellular
    # stores through Ca2+ release channels, as well as predicted counter-movement of ions across the sarcoplasmic/
    # endoplasmic reticulum membrane to balance the transient negative potential generated by Ca2+ release" (Yazawa et
    # al. 2007, PMID 17611541). The release channel carries most of its own countercurrent (Gillespie and Fill 2008,
    # PMID 18621826), and TRIC "most likely is needed to restore trans-SR K+ balance after RyRs close" (Guo et al.
    # 2013, PMID 24010658), so the activation below is of repeated release, which a graph without a time axis writes as
    # +1. The direction of each activation is from a knockout: TRIC-A "functions as an excitatory modulator of RyR1
    # channels", with "the impaired SR Ca-release observed in skeletal muscle from Tric-a KO mice" (El-Ajouz et al.
    # 2017, PMID 28387457), and in Tric-b-knockout chondrocytes "ER Ca release was impaired, while cytoplasmic Ca level
    # was elevated" (Ichimura et al. 2023, PMID 38123563). Both are mouse and neither is neuronal; TRIC-A's activation
    # is written to the ryanodine receptor reaction it was measured on and TRIC-B's to both ER release reactions.
    CuratedReaction("MAR_TRIC_A_POTASSIUM", "potassium countercurrent into the sarcoplasmic reticulum through TRIC-A", ("MAM02200c",), ("MAM02200r",),
                    ("TMEM38A",), "SR K+ counter-ion channel (UniProt Q9H6F2, RHEA:29463; PMID 17611541; direction PMID 28387457)",
                    activates_reactions=("RCT_2855020",)),
    CuratedReaction("MAR_TRIC_B_POTASSIUM", "potassium countercurrent into the endoplasmic reticulum through TRIC-B", ("MAM02200c",), ("MAM02200r",),
                    ("TMEM38B",), "ER K+ counter-ion channel (UniProt Q9NVV0, RHEA:29463; PMID 17611541; direction PMID 38123563)",
                    activates_reactions=("RCT_2855020", "RCT_169683")),
    # TMEM175: "K(+)(in) = K(+)(out)" (RHEA:29463) and "H(+)(in) = H(+)(out)" (RHEA:34979), both experimental, on the
    # "Endosome membrane" and "Lysosome membrane" (Q9BSA9). "Lysosomes lacking TMEM175 exhibit no K+ conductance, have a
    # markedly depolarized ΔΨ and little sensitivity to changes in [K+], and have compromised luminal
    # pH stability" (Cang et al. 2015, PMID 26317472). Written cytosol to lumen as the counter-ion direction of
    # lysosomal calcium release; no paper read states whether the knockout lowers or raises that release, so the
    # reaction activates nothing and reaches the graph through TMEM175 alone until one does.
    CuratedReaction("MAR_TMEM175_POTASSIUM", "potassium current across the endolysosomal membrane through TMEM175", ("MAM02200c",), ("MAM02200l",),
                    ("TMEM175",), "endolysosomal K+ channel (UniProt Q9BSA9, RHEA:29463; PMID 26317472)"),
    # The mucolipins: "Ca(2+)(in) = Ca(2+)(out)" (RHEA:29671, experimental for all three; Q9GZU1, Q8IZK6, Q8TDD5), on
    # the late endosome and lysosome membranes; "endolysosome-localized mucolipin transient receptor potential (TRPML)
    # channels" are the endolysosome's "Ca(2+) release channels" (Dong et al. 2010, PMID 20802798). Lumen to cytosol,
    # from the endolysosomal store into the neuronal calcium pool, as Reactome writes the two-pore channels
    # (RCT_2685505). The mucolipins leave Reactome's plasma-membrane TRP set for this (REACTOME_ENTITY_MEMBERS_REMOVED).
    CuratedReaction("MAR_TRPML_CALCIUM_RELEASE", "calcium release from the endolysosome through the mucolipin channels (TRPML)", ("MAM01413l",), ("NEURON_MAM01413c",),
                    ("MCOLN1", "MCOLN2", "MCOLN3"), "endolysosomal calcium release channel (UniProt Q9GZU1, RHEA:29671; PMID 20802798)"),
    # TMCO1 (decision 9.151, sheet No. 27, option T1, ruled 8 December 2026, which the answer recommends by a narrow
    # margin over leaving TMCO1 out): a leak of its own from the ER store into the cytosolic pool, folded from
    # Human-GEM's MAR20215 (HUMAN_GEM_REACTIONS_MERGED), with no IP3 edge and no cytosolic-calcium gating edge, since by
    # the sources it opens on the store's own overload, which the store pool's mass action supplies. The dispute over its
    # mechanism is in its evidence, in the words of both sides (docs/records/2026-12/
    # answers_item21_sheet_24_to_36_2026-12-08.md, No. 27).
    CuratedReaction("MAR_TMCO1_CALCIUM_LEAK", "ER calcium leak through TMCO1", ("MAM01413r",), ("NEURON_MAM01413c",), ("TMCO1",),
                    "ER calcium leak through TMCO1 (decision 9.151, sheet No. 27, option T1; Human-GEM MAR20215, UniProt Q9UM00). Its "
                    "mechanism is disputed. For a channel, Wang et al. 2016 (PMID 27212239, abstract): \"TMCO1 undergoes reversible "
                    "homotetramerization in response to ER Ca(2+) overloading and disassembly upon Ca(2+) depletion and forms a "
                    "Ca(2+)-selective ion channel on giant liposomes.\" Against, McGilvray et al. 2020 (PMID 32820719): \"Cells lacking "
                    "TMCO1 show defects in Ca2+ handling, which has led to the proposal that TMCO1 functions as a Ca2+-channel (Wang et "
                    "al., 2016). Our data reconcile these different observations, which likely result from biogenesis defects in "
                    "hundreds of different multi-pass proteins.\""),
]
# The calcium-store steps both sources state, one node each (decision 9.151, sheet Nos. 24 to 27, ruled 8 December
# 2026, each resting on the owner's words of that day, "I don't mean have two nodes in the graph. I meant have one node
# based on the two sources obviously.", read as one merged reaction node per shared step, which the owner confirmed,
# sheet No. 78; built 13 December 2026). Human-GEM v2.1.1's reaction is folded into the node named and deleted
# (graph/reactome_import.import_reactome_layer, human_gem_reactions_merged, which says what a fold adds and checks):
# - SERCA into the ER (No. 24): MAR20212 into RCT_427910, which gains MAR20212's ATP, water, ADP and phosphate, so the
#   node reads 2 Ca2+[c] + ATP[c] + H2O[c] + 2 H+[r] -> 2 Ca2+[r] + ADP[c] + Pi[c] + 3 H+[c], one-way, the luminal
#   protons Reactome's; ATP2A1 to ATP2A3 by both sources, Reactome's five regulators kept, the luminal calcium on the
#   9.75 ER store pool. The edges hold no stoichiometry, as no Reactome edge does, so the 3 H+[c] is the cytosolic
#   proton's one edge.
# - SPCA into the Golgi (No. 25): MAR20214 into RCT_936883, which gains the hydrolysis proton: Ca2+[c] + ATP[c] +
#   H2O[c] -> Ca2+[g] + ADP[c] + Pi[c] + H+[c], one-way, ATP2C1 and ATP2C2 by both sources, at 1 Ca2+ per ATP, which
#   is structural and not measured. Its product stays the Golgi-lumen calcium, a currency sink, while the Golgi pair is
#   open (No. 72; No. 25 takes option (a) until it is ruled).
# - ER release (No. 26, option A) and TMCO1 (No. 27, option T1): MAR20215 into RCT_169683 (ITPR1 to ITPR3),
#   RCT_2855020 (RYR1 to RYR3) and MAR_TMCO1_CALCIUM_LEAK (TMCO1), not imported as a third release node.
HUMAN_GEM_REACTIONS_MERGED = {
    "MAR20212": (("RCT_427910",), "SERCA into the ER, one node from Human-GEM and Reactome (decision 9.151, sheet No. 24)"),
    "MAR20214": (("RCT_936883",), "SPCA into the Golgi, one node from Human-GEM and Reactome, at 1 Ca2+ per ATP, which is structural "
                                  "and not measured; the product stays the Golgi-lumen currency sink while the Golgi pair is open "
                                  "(decision 9.151, sheet No. 25, option (a))"),
    "MAR20215": (("RCT_169683", "RCT_2855020", "MAR_TMCO1_CALCIUM_LEAK"),
                 "ER calcium release, one node per channel family from Human-GEM and Reactome, and TMCO1's leak a node of its own "
                 "(decision 9.151, sheet No. 26, option A, and No. 27, option T1)"),
}
# Human-GEM v2.1.1 adds Ca2+[r], the same base and compartment as the ER store pool of decision 9.75, so its node is the
# store (decision 9.151, sheet No. 24: "luminal calcium on the 9.75 ER store pool"; the record's finding F3,
# docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md, section 5). Its two reactions are folded
# above, so nothing is left on it to move on Human-GEM v2.1.1 as pinned; the table keeps a later reaction on it from
# making a second luminal calcium node beside the pool.
HUMAN_GEM_SPECIES_ON_A_STORE = {
    ("Ca2+", "r"): "Human-GEM's ER calcium is the ER store of decision 9.75 (decision 9.151, sheet No. 24)",
}
# BGT-1's uptake of GABA and betaine is stated once, by Human-GEM's MAR09886 (GABA) and MAR09873 (betaine) at 3 Na+ :
# 2 Cl- : 1 substrate, inward only (configs/human_gem_corrections.csv), with Reactome reaction 352029, "SLC6A12
# (BGT-1)-mediated uptake of GABA and betaine", left out of the import (decision 9.151, sheet No. 17, ruled 8 December
# 2026, conditional on the importer bringing 352029 in as a reaction, which it does from the Reactome v98 export
# R-HSA-112316.sbml held since 4 December 2026; on exports that lack it the summary lists it as not in them).
REACTOME_REACTIONS_LEFT_OUT = {
    "352029": (("MAR09886", "MAR09873"), "BGT-1's uptake is stated once, by Human-GEM's pair, at 3 Na+ : 2 Cl- : 1, inward only "
                                         "(decision 9.151, sheet No. 17)"),
}
# Human-GEM reactions the curated set replaces, deleted with every edge they carry
REPLACED_HUMAN_GEM_REACTIONS = {"MAR01527": "Sodium Transport (Uniport) lumps the Nav, HCN, NALCN, ENaC and TPCN families, whose voltage dependence differs; "
                                            "split into MAR_NAV_SODIUM, MAR_HCN_CURRENT, MAR_SODIUM_LEAK and MAR_ENAC_SODIUM"}


def reactome_small_molecule_mapper(names, neighbours, children, metabolites_by_chebi, human_gem_bases,
                                   merges=REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM):
    """The import's map from a Reactome small molecule's ChEBI id to a Human-GEM base id: a merge of `merges` first,
    then the bridge of the laboratory labels (map_definition_to_metabolites); None leaves the small molecule a node of
    its own. Raises when a merge names a base id that human_gem_bases (the base ids of the Human-GEM metabolite table)
    lacks, so a release that renumbers one stops the build instead of creating nodes for an id it no longer has."""
    missing = sorted(set(merges.values()) - set(human_gem_bases))
    if missing:
        raise ValueError(f"REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM names base ids the Human-GEM metabolite table does not hold: {missing}")

    def map_chebi_to_human_gem(chebi_id: str) -> str | None:
        if chebi_id in merges:
            return merges[chebi_id]
        mapped, _ = map_definition_to_metabolites(ChemicalDefinition("", (chebi_id,), 0, ""), names, neighbours, children, metabolites_by_chebi)
        return sorted(mapped)[0] if mapped else None

    return map_chebi_to_human_gem


def attach_expression_after_the_last_gene_node(nodes: pd.DataFrame, edges: pd.DataFrame, tables: ExpressionTables, base_is_annotated: bool,
                                               minimum_tpm: float, detection_threshold_ncpm: float) -> tuple[pd.DataFrame, dict | str]:
    """(the nodes with every expression column attached, a record of what that did) for the finished table of this
    variant, or of the manganese variant, whose builder (experiments/build_manganese_graph_variant.py) calls it too since
    14 December 2026 (amendment item 37b; module docstring).

    The gene nodes a later stage added are those whose brain_expression_known is missing: the manganese variant and this
    stage build a new row from a blank one. Since the manganese variant attaches the values to its own table, the gene
    nodes this stage counts are its own. The record counts them and what they now carry, and counts the gene nodes
    the base build had annotated whose brain_expressed changes here, which is 0 when the base graph was built on the
    same tables and rule (a base graph built before item 37b's region rule changes on the genes the rule adds). It
    raises rather than write a table on which a gene node whose symbol is in an expression table carries no value.
    A base graph with no expression columns is returned as it is, with a record that says so."""
    if not base_is_annotated:
        return nodes, "not attached: the base graph carries no expression columns (the slice lineage), so this variant carries none either"
    is_gene = (nodes.node_type == "gene").to_numpy()
    added_later = is_gene & nodes["brain_expression_known"].isna().to_numpy()
    flag_before = nodes["brain_expressed"].where(nodes["brain_expressed"].notna(), False).astype(bool).to_numpy()
    annotated = attach_expression_values(nodes, edges, tables, minimum_tpm, detection_threshold_ncpm)
    missing = gene_nodes_missing_expression(annotated, tables)
    if any(missing.values()):
        raise RuntimeError(f"gene nodes in an expression table carry no value after the expression values were attached: "
                           f"{ {column: genes[:20] for column, genes in missing.items() if genes} }")
    flag_after = annotated["brain_expressed"].astype(bool).to_numpy()
    later = annotated[added_later]
    return annotated, {
        "attached_after_the_last_stage_that_adds_gene_nodes": True,
        "gene_nodes": int(is_gene.sum()),
        "gene_nodes_added_after_the_base_annotation": int(added_later.sum()),
        "of_which_brain_expression_known": int(later.brain_expression_known.sum()),
        "of_which_brain_expressed": int(later.brain_expressed.sum()),
        "of_which_cell_class_expression_known": int(later.cell_class_expression_known.sum()),
        "base_gene_nodes_whose_brain_expressed_changed": int((is_gene & ~added_later & (flag_before != flag_after)).sum()),
        "gene_nodes_brain_expressed": int(flag_after[is_gene].sum()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base-graph-dir", type=Path, default=Path("data/processed/graph_manganese"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed/graph_neuronal"))
    parser.add_argument("--reactome-dir", type=Path, default=Path("data/raw/reactome/current"))
    parser.add_argument("--uniprot-table", type=Path, default=Path("data/raw/uniprot/uniprot_human_reviewed.tsv.gz"))
    parser.add_argument("--chebi-obo", type=Path, default=Path("data/raw/chebi/chebi_core.obo.gz"))
    parser.add_argument("--human-gem-metabolites", type=Path, default=Path("data/raw/Human-GEM/model/metabolites.tsv"))
    parser.add_argument("--human-gem-sbml", type=Path, default=Path("data/raw/Human-GEM/model/Human-GEM.xml"))
    parser.add_argument("--brain-expression", type=Path, default=DEFAULT_GTEX_MEDIAN_TPM_PATH)
    parser.add_argument("--hpa-brain-region", type=Path, default=DEFAULT_HPA_BRAIN_REGION_PATH,
                        help="the Human Protein Atlas regional bulk, the second table of amendment item 37b's region rule, read for the "
                             "brain-expressed catalysts and for the expression values attached at the end; refused when absent")
    parser.add_argument("--hpa-brain-region-column", choices=HPA_BRAIN_REGION_VALUE_COLUMNS, default=HPA_BRAIN_REGION_THRESHOLD_COLUMN,
                        help="which of the regional file's columns meets the threshold: TPM by the owner's ruling of 7 December 2026 (item 37b), "
                             "build_physiology_graph.HPA_BRAIN_REGION_THRESHOLD_COLUMN, the default, as in the base build")
    parser.add_argument("--minimum-brain-tpm", type=float, default=BRAIN_EXPRESSION_MINIMUM_TPM,
                        help="the brain expression threshold of the region rule, the base build's --brain-expression-minimum-tpm")
    parser.add_argument("--cell-class-expression", type=Path, default=DEFAULT_CELL_CLASS_EXPRESSION_PATH,
                        help="the base build's cell-class inputs (this and the four below), read only to attach the cell-class values to "
                             "the finished table; build_physiology_graph's options of the same names say what each is")
    parser.add_argument("--geo-pineal-dir", type=Path, default=DEFAULT_GEO_PINEAL_DIRECTORY)
    parser.add_argument("--siletti-aggregate", type=Path, default=DEFAULT_SILETTI_AGGREGATE_PATH)
    parser.add_argument("--siletti-splatter", type=Path, default=DEFAULT_SILETTI_SPLATTER_PATH)
    parser.add_argument("--hpa-brain-cluster", type=Path, default=DEFAULT_HPA_BRAIN_CLUSTER_PATH)
    parser.add_argument("--cell-class-detection-threshold-ncpm", type=float, default=DETECTION_THRESHOLD_NCPM)
    parser.add_argument("--receptor-table", type=Path, default=Path("docs/curated_presynaptic_receptors.csv"))
    parser.add_argument("--oxidant-target-table", type=Path, default=Path("docs/curated_oxidant_targets.csv"))
    parser.add_argument("--oxidant-source-table", type=Path, default=Path("docs/curated_oxidant_sources.csv"))
    parser.add_argument("--brenda-regulation-table", type=Path, default=DEFAULT_BRENDA_REGULATION_PATH,
                        help="BRENDA's human enzyme regulation as metabolite-to-enzyme pairs (decision 9.5): inhibits, activates and cofactor_of, "
                             "unweighted, CC BY 4.0. The graph held four metabolite-to-protein inhibits edges before this")
    parser.add_argument("--curated-mechanisms-table", type=Path, default=DEFAULT_CURATED_MECHANISMS_PATH,
                        help="curated edges for perturbations whose mechanism the imported sources leave without a route (decision 9.68 (a))")
    parser.add_argument("--alternative-members-table", type=Path, default=DEFAULT_ALTERNATIVE_MEMBERS_PATH,
                        help="curated alternative members (decision 9.68 (a), VAMP1 beside VAMP2): the alternative joins every protein entity its "
                             "primary belongs to and the primary's membership weight is split between them by brain expression")
    parser.add_argument("--without-curated-layers", action="store_true",
                        help="leave out the curated receptor and oxidant edges, for the ablation that separates them from the Reactome layer")
    parser.add_argument("--go-annotations", type=Path, default=Path("data/raw/gene_ontology/goa_human.gaf.gz"),
                        help="GO annotations, read only by the pores_and_clamped_pools membrane potential build, for the genes "
                             "annotated with monoatomic ion channel activity (GO:0005216) and with each ion's own channel term "
                             "(sodium GO:0005272, potassium GO:0005267, chloride GO:0005254, calcium GO:0005262; decision 9.129 (2)), "
                             "whose reactions take a conductance edge")
    parser.add_argument("--go-ontology", type=Path, default=Path("data/raw/gene_ontology/go-basic.obo"),
                        help="GO ontology, to propagate the channel terms through is_a and part_of; read with --go-annotations")
    parser.add_argument("--membrane-potential", choices=MEMBRANE_POTENTIAL_BUILDS, default=DEFAULT_MEMBRANE_POTENTIAL_BUILD,
                        help="how VM_c gets its value, one of the four builds of graph/reactome_import.py, which that module's comment "
                             "sets out with what reaches VM_c under each. learned_from_reactions (the default, and the build registered up to "
                             "12 October 2026): one edge from each reaction that moves net charge, which the encoder averages. "
                             "computed_from_the_pools: the six ion pools feed it with the weights of the linearised parallel-conductance "
                             "equation and the reaction edges are not made, which amendment item 35 registered from 26 October to "
                             "13 December 2026 (decision 9.87). computed_beside_the_reactions: the same six weighted pool edges "
                             "with the reaction edges kept, which amendment item 13 registered until 26 October 2026. "
                             "pores_and_clamped_pools, the registered build since 13 December 2026 and the one the rebuild passes "
                             "(decisions 9.112 and 9.113, amendment item 37): a conductance "
                             "edge from each conductive pore joins the pool edges, the pool edges carry the same unit with the "
                             "pump-clamped pool sensitivities (decision 9.129), the three extracellular pools take weight 0, each "
                             "such pore's ions are turned to the direction they flow at rest (decision 9.112 (c), as corrected by "
                             "9.129 (iii)), and the structural parts of amendment item 37a that are built apply (POPULATION_SPLITS, "
                             "PORE_TEST_CARRIERS, REACTOME_REACTION_CATALYSTS_REMOVED). That build reads --go-annotations "
                             "and --go-ontology to find the pores "
                             "(mechanistic_pathway_learning/graph/membrane_potential.py, docs/membrane_potential_constants.md)")
    arguments = parser.parse_args()

    nodes = pd.read_parquet(arguments.base_graph_dir / "nodes.parquet")
    edges = pd.read_parquet(arguments.base_graph_dir / "edges.parquet")
    relation_types = json.loads((arguments.base_graph_dir / "relation_types.json").read_text())
    uniprot = pd.read_csv(arguments.uniprot_table, sep="\t")
    gene_of_uniprot = {accession: gene for accession, gene in zip(uniprot["Entry"], uniprot["Gene Names (primary)"]) if isinstance(gene, str)}
    names, neighbours, children = read_chebi_relations(arguments.chebi_obo)
    human_gem_metabolites = read_human_gem_metabolites(arguments.human_gem_metabolites)
    metabolites_by_chebi = human_gem_metabolites_by_chebi(human_gem_metabolites)
    if "MN2" in set(nodes.base_metabolite_id.dropna()):
        metabolites_by_chebi[MANGANESE_CHEBI] = {"MN2"}  # Mn(2+) of the manganese variant
    map_chebi_to_human_gem = reactome_small_molecule_mapper(names, neighbours, children, metabolites_by_chebi,
                                                            set(human_gem_metabolites.metsNoComp))

    human_gem_sbml = read_human_gem_sbml_text(arguments.human_gem_sbml)  # with configs/human_gem_corrections.csv applied
    ion_charges = {base: charge for base, charge in metabolite_charges_from_sbml(human_gem_sbml).items() if base in set(INORGANIC_IONS.values())}
    # the Reactome-only ions (none since 5 December 2026; IONS_WITHOUT_A_HUMAN_GEM_CHARGE). They join ion_bases so
    # `ions_moved_inward` counts them and ion_charges so the net charge sees them; they are absent from
    # NEURONAL_POOL_DRIVING_FORCE, so no pool node is built for them.
    ion_bases = dict(INORGANIC_IONS)
    for name, (base, charge) in IONS_WITHOUT_A_HUMAN_GEM_CHARGE.items():
        ion_bases[name] = base
        ion_charges[base] = charge
    # the charge guard: the term Reactome names wins over whatever entity the conjugate-acid step landed on
    chebi_charges = read_chebi_charges(arguments.chebi_obo)
    charges_taken_from_chebi = {}
    for base, chebi_term in ION_CHEBI_TERM_OF_BASE.items():
        if chebi_term in chebi_charges:
            charges_taken_from_chebi[base] = chebi_charges[chebi_term]
            ion_charges[base] = chebi_charges[chebi_term]
    print(f"ion charges read from the ChEBI term Reactome names: {charges_taken_from_chebi}")
    # the base graph carries expression columns when build_physiology_graph annotated it; only then are the values
    # attached to the finished table below, so the cell-class inputs are read only then
    base_is_annotated = "brain_expression_known" in nodes.columns
    expression_tables = load_expression_tables(
        arguments.brain_expression, arguments.hpa_brain_region, arguments.hpa_brain_region_column,
        arguments.cell_class_expression if base_is_annotated else None, arguments.geo_pineal_dir, arguments.siletti_aggregate, arguments.siletti_splatter,
        arguments.hpa_brain_cluster)
    expression = expression_tables.gtex  # GTEx's table, which the alternative members' share reads (curated_mechanisms.alternative_share)
    brain_expressed_genes = brain_expressed_symbols(expression_tables, arguments.minimum_brain_tpm)
    sbml_texts = [path.read_text() for path in reactome_export_paths(arguments.reactome_dir)]
    # The conductive pores, read only for the build that needs them: propagating the ontology and scanning the
    # annotations costs seconds that the other three builds would pay for nothing. GO:0005216 admits a reaction to the
    # pore test and names the mixed-cation classes' catalysts; a single-ion pore must also have a catalyst carrying
    # the channel term of the ion it moves (decision 9.129 (2)), which turns away the carriers the root term admits.
    pore_genes, pore_genes_by_ion = frozenset(), {}
    if arguments.membrane_potential == "pores_and_clamped_pools":
        genes_by_term = genes_annotated_with_go_terms(uniprot, arguments.go_annotations, read_go_ancestors(arguments.go_ontology),
                                                      [ION_CHANNEL_ACTIVITY, *CHANNEL_ACTIVITY_OF_ION.values()])
        pore_genes = genes_by_term[ION_CHANNEL_ACTIVITY]
        pore_genes_by_ion = {ion: genes_by_term[term] for ion, term in CHANNEL_ACTIVITY_OF_ION.items()}
    new_nodes, new_edges, new_relations, summary = import_reactome_layer(
        sbml_texts, nodes, edges, relation_types, gene_of_uniprot, map_chebi_to_human_gem, ion_bases, ion_charges,
        read_human_gem_participants(human_gem_sbml, set(INORGANIC_IONS.values())), brain_expressed_genes, set(TRANSMITTER_BASES),
        VESICULAR_TRANSPORTER_GENES, CURATED_REACTIONS, REPLACED_HUMAN_GEM_REACTIONS, arguments.membrane_potential,
        ion_pool_aliases=ION_POOL_ALIASES, catalysis_removed=HUMAN_GEM_CATALYSIS_REMOVED, entity_members_removed=REACTOME_ENTITY_MEMBERS_REMOVED,
        pore_genes=pore_genes, pore_genes_by_ion=pore_genes_by_ion,
        # amendment item 37a's structure: read by the importer under pores_and_clamped_pools alone
        reaction_splits=POPULATION_SPLITS, pore_test_carriers=PORE_TEST_CARRIERS,
        reaction_catalysts_removed=REACTOME_REACTION_CATALYSTS_REMOVED,
        # decision 9.151's merged calcium-store steps and BGT-1's single statement: read under every build
        human_gem_reactions_merged=HUMAN_GEM_REACTIONS_MERGED, human_gem_species_on_a_store=HUMAN_GEM_SPECIES_ON_A_STORE,
        reactome_reactions_left_out=REACTOME_REACTIONS_LEFT_OUT)

    release_reactions_of_transmitter: dict[str, list[str]] = {}
    for reaction, released in summary["release_reactions"].items():
        for base in released:
            release_reactions_of_transmitter.setdefault(base, []).append(reaction)
    receptor_summary = oxidative_summary = brenda_summary = curated_mechanisms_summary = alternative_members_summary = \
        "left out (--without-curated-layers)"
    if not arguments.without_curated_layers:
        new_nodes, new_edges, new_relations, receptor_summary = add_release_regulation(
            new_nodes, new_edges, new_relations, pd.read_csv(arguments.receptor_table), release_reactions_of_transmitter)
        new_nodes, new_edges, new_relations, oxidative_summary = add_oxidative_regulation(
            new_nodes, new_edges, new_relations, pd.read_csv(arguments.oxidant_target_table), pd.read_csv(arguments.oxidant_source_table))
        # before the gene/protein split the graph has gene nodes and no uniprot_entry column, so BRENDA's accessions
        # reach their gene nodes through the same UniProt accession -> gene name map the Reactome layer uses above
        new_nodes, new_edges, new_relations, brenda_summary = add_brenda_enzyme_regulation(
            new_nodes, new_edges, new_relations, load_brenda_regulation(arguments.brenda_regulation_table), gene_of_uniprot)
        # after BRENDA, so a cofactor BRENDA already states is left out of the curated rows rather than doubled
        new_nodes, new_edges, new_relations, curated_mechanisms_summary = add_curated_mechanisms(
            new_nodes, new_edges, new_relations, read_curated_mechanisms(arguments.curated_mechanisms_table))
        new_nodes, new_edges, new_relations, alternative_members_summary = add_alternative_members(
            new_nodes, new_edges, new_relations, read_alternative_members(arguments.alternative_members_table), expression)
    new_nodes, new_edges, new_relations, redox_summary = add_redox_pools(new_nodes, new_edges, new_relations)
    for base, compartments in SIGNALLING_METABOLITES.items():
        rows = new_nodes.base_metabolite_id.eq(base) & (new_nodes.compartment.isin(compartments) if compartments else True)
        new_nodes.loc[rows, "is_currency"] = False

    # Amendment item 37b: the expression values are attached after the last stage that adds gene nodes, which is this
    # one, so nothing that adds a node may come after this block.
    new_nodes, expression_annotation = attach_expression_after_the_last_gene_node(
        new_nodes, new_edges, expression_tables, base_is_annotated, arguments.minimum_brain_tpm, arguments.cell_class_detection_threshold_ncpm)

    arguments.output_dir.mkdir(parents=True, exist_ok=True)
    new_nodes.to_parquet(arguments.output_dir / "nodes.parquet")
    new_edges.to_parquet(arguments.output_dir / "edges.parquet")
    (arguments.output_dir / "relation_types.json").write_text(json.dumps(new_relations, indent=1) + "\n")
    summary.update(base_graph=str(arguments.base_graph_dir), reactome_small_molecules_merged_into_human_gem=REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM,
                   reactome_pathways=json.loads((arguments.reactome_dir / "pathways.json").read_text()),
                   release_regulation=receptor_summary, oxidative_regulation=oxidative_summary, brenda_enzyme_regulation=brenda_summary,
                   curated_dead_end_mechanisms=curated_mechanisms_summary, curated_alternative_members=alternative_members_summary,
                   redox_pools=redox_summary, minimum_brain_tpm=arguments.minimum_brain_tpm,
                   expression_tables_read=expression_tables.summary, expression_annotation=expression_annotation,
                   nodes_added_in_total=len(new_nodes) - len(nodes), edges_added_in_total=len(new_edges) - len(edges),
                   nodes_by_type=new_nodes.node_type.value_counts().to_dict(), edges_by_relation=new_edges.relation_type.value_counts().to_dict())
    (arguments.output_dir / "neuronal_variant_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps({key: value for key, value in summary.items() if key not in ("reactome_pathways", "small_molecules_without_human_gem_metabolite")}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
