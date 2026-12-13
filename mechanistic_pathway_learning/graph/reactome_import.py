"""Neuronal and oxidative layer from Reactome, with neuronal ion pools and a membrane potential node (graph variant for
the ablation of design section 5.7; experiments/build_neuronal_graph_variant.py).

Human-GEM is metabolism only: it has no vesicles, exocytosis, ion channels, receptors, G proteins or redox signalling,
and its inorganic ions are currency metabolites, so nothing in the graph carries membrane potential. This module
imports the reactions of chosen Reactome pathways (experiments/fetch_reactome_pathways.py) in Human-GEM's form and adds
the electrical layer:

  - Entities. A Reactome small molecule maps to a Human-GEM metabolite through the map the build passes in
    (map_chebi_to_human_gem; experiments/build_neuronal_graph_variant.py, reactome_small_molecule_mapper), in the
    Human-GEM compartment that corresponds to its Reactome compartment (vesicle lumens become a vesicle compartment v),
    the compartment taken from Reactome even where Human-GEM does not describe the species there. That map takes the
    merges of REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM first (hydron, 3-methoxytyramine and coenzyme A onto the Human-GEM
    node of the same species; amendment item 37o, ruling Q4, on main since 6 December 2026) and then the ChEBI bridge
    of the laboratory labels (conjugate forms, manual entries, named stereo forms). A small molecule neither reaches
    becomes a metabolite node CHEBI<number><compartment>. A protein, complex or set becomes an entity node RCTE_<id> of
    its own, so the states of one protein stay apart (free NRF2, KEAP1:NRF2, nuclear NRF2), and every member gene feeds
    it (member_of, +1); genes missing from the graph are added.
  - Reactions. Each becomes a reaction node RCT_<id>: inputs substrate_of (consumed, so the linear-response encoder
    derives depletion), outputs product_of, catalysts catalyzed_by, positive regulators activates (+1), negative
    regulators inhibits (-1). Curated reactions (vesicle loading Reactome lacks; experiments/build_neuronal_graph_variant.py)
    are added in the same form. Inputs and outputs are as the source writes them, with one exception: under the
    pores_and_clamped_pools build a conductive pore's ions are turned to the direction they flow at rest,
    sign(z_i (V_rest - E_i)) (construction (c) of decision 9.112, as corrected by decision 9.129 (iii)), Human-GEM's
    pores included.
  - Neuronal ion pools. Human-GEM's Na+, K+, Ca2+ and chloride are currency metabolites: they receive but do not pass
    a signal on, since through them every transporter would reach every other in two steps. The neuron's own pools are
    separate nodes NEURON_<base><compartment> (cytosolic Na+, K+, chloride and Ca2+; extracellular K+). Reactome ion
    species in those compartments map to the pools; a Human-GEM reaction that moves the ion across the plasma membrane
    reaches the pool through changes_ion_pool (+1 into the pool, -1 out of it, in the written direction except for a
    pore under pores_and_clamped_pools, as above). A Reactome ion entity that maps to no pool's base can share a pool
    through ion_pool_aliases, and a Reactome reaction that moves it across the plasma membrane then reaches that pool
    through the same changes_ion_pool edge (decision 9.75). Reactome's chloride was such an entity on Human-GEM v2.0.1
    (MAM02144, kept apart from Human-GEM's chloride as decision 9.4 ruled; before 9.75 the GABA-A and glycine receptor
    reactions told the potential and never loaded the pool). Since 5 December 2026 it maps to Human-GEM's chloride,
    MAM01442, and its species are the chloride pools themselves (decision 9.151 (3), option A), so the build passes no
    alias.
  - Calcium stores (decision 9.75). The organelle sides of the intracellular calcium channels are pools of the same
    kind (ORGANELLE_CALCIUM_STORES): the endoplasmic and sarcoplasmic reticulum lumen, the mitochondrial matrix, the
    intermembrane space and the endolysosome. Before this each was a currency node, so the ryanodine and IP3 receptors,
    the two-pore channels and the uniporter drew on a store that received their uptake and sent nothing, and
    store-operated entry had no store to sense. A store pool has no driving force on VM_c: it is store content, not a
    charge. The ER and SR potential is clamped near 0 mV by the release channel's own countercurrent (Gillespie and
    Fill 2008, PMID 18621826) and the mitochondrial and lysosomal potentials are set by the respiratory chain and the
    V-ATPase rather than by these channels, so no organelle potential node is built. The store that senses depletion
    feeds its sensor (STORE_SENSORS): a fuller ER store inhibits STIM1 and STIM2 (-1), so depletion activates them
    and, through their activates edges, the ORAI reaction (Prakriya and Lewis 2015, PMID 26400989).
  - Membrane potential. A node VM_c (the neuronal membrane potential, linearised around rest) receives from every
    reaction that moves net charge across the plasma membrane (changes_membrane_potential), with the sign of the charge
    it brings in: a cation entering or an anion leaving depolarises (+1), a cation leaving or an anion entering
    hyperpolarises (-1), electroneutral transport (NKCC1: Na+, K+, 2 Cl-) gives no edge. Only inorganic ions that cross
    count: an ion consumed outside and produced in the cytosol (or the reverse), with the reaction's stoichiometry
    (Reactome's, and Human-GEM's from its SBML, so the Na+/K+-ATPase moves 3 Na+ out and 2 K+ in). Receptor binding,
    exocytosis and chemistry on one side of the membrane move no charge across it. A Human-GEM reaction counts only when
    a catalysing gene is brain-expressed (GTEx, and in a build since 12 December 2026 also a brain region of HPA's
    regional bulk: amendment item 37b's region rule, build_physiology_graph.brain_expressed_symbols), so kidney and gut
    transporters do not drive the neuron.
  - Driving force. Each pool feeds VM_c with the sign of its effect on the ion's Nernst potential: more cytosolic Na+
    or K+ lowers E_Na or E_K (-1), more extracellular K+ raises E_K (+1, hyperkalaemic depolarisation), more cytosolic
    chloride raises E_Cl (+1, the depolarising GABA-A response when NKCC1 dominates KCC2).
  - Voltage gating. VM_c -> each reaction that moves ions across a membrane and is catalysed by a voltage-gated pore:
    Nav, Cav, Kv, BK and Hv1 open on depolarisation (+1), the NMDA receptor's Mg2+ block is relieved by it (+1), HCN
    channels open on hyperpolarisation (-1).
  - Release. A reaction that releases a transmitter (the transmitter appears outside from a loaded vesicle or from the
    vesicle lumen) is Ca2+-triggered: cytosolic Ca2+ pool -> release, activates +1, so depolarisation reaches release
    through the voltage-gated Ca2+ channels (VM_c -> Cav2 -> Ca2+ pool -> release). Reactome forms its loaded vesicles
    of dopamine, serotonin, noradrenaline and GABA without consuming the lumen transmitter its loading reactions make,
    so the lumen transmitter is made a substrate of release, which connects VMAT2 and VGAT to the cleft.
Human-GEM's vesicular shortcuts (VMAT, VAChT, VGAT and VGLUT moving a transmitter straight from the cytosol to the
extracellular space in one ATP-driven step, including Recon3D's 5-hydroxytryptophan secretion) are deleted outright,
with every edge they carry, when no other transporter also catalyses them. Dropping their catalysis alone is not
enough: an uncatalysed reaction still propagates substrate -> reaction -> product, so the transmitter would still reach
the cleft without the vesicle. Deleting them leaves the vesicle cycle as the only route for a transmitter to leave the
cytosol by exocytosis, which is what makes a vesicular transporter defect, or a drug acting on one, reach the synapse.
"""
from __future__ import annotations

import dataclasses
import re
import xml.etree.ElementTree as ElementTree
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import RULE_TOKEN
from mechanistic_pathway_learning.graph.tag_currency_metabolites import retag_currency_by_name
from mechanistic_pathway_learning.graph.membrane_potential import (
    clamped_pool_edge_weights, conductance_edge_for_a_pore, driving_force_edge_weights, ION_CHARGE,
    IONS_WITH_A_CONDUCTANCE_TERM, MIXED_PORE_PERMEABILITIES, mixed_pore_classes_assembled, pore_ion_flux_sign,
    RESTING_CONCENTRATION_MILLIMOLAR)

SBML_NAMESPACE = {"sbml": "http://www.sbml.org/sbml/level3/version1/core"}
SMALL_MOLECULE_KINDS = {"SimpleEntity", "ChemicalDrug"}
CATALYST_SBO, STIMULATOR_SBO, INHIBITOR_SBO = "SBO:0000013", "SBO:0000459", "SBO:0000020"
MEMBRANE_POTENTIAL_NODE = "VM_c"
UNIPROT_PATTERN = re.compile(r"identifiers\.org/uniprot:([A-Z0-9]+)")
CHEBI_PATTERN = re.compile(r"chebiId=CHEBI:(\d+)")
KIND_PATTERN = re.compile(r"Derived from a Reactome (\w+)")
LOADED_VESICLE_PATTERN = re.compile(r"loaded.*vesicle", re.IGNORECASE)
HUMAN_GEM_REACTION_PATTERN = re.compile(r'<reaction [^>]*?id="R_(\w+)"(.*?)</reaction>', re.DOTALL)
HUMAN_GEM_REFERENCE_PATTERN = re.compile(r'<speciesReference species="M_(MAM\d+|\w+?)([a-z])" stoichiometry="([\d.eE+-]+)"')

# Pore-forming subunits whose opening depends on membrane potential, with the sign of that dependence: Nav
# (SCN1A-SCN11A), Cav (CACNA1A-CACNA1S), Kv (KCNA, KCNB, KCNC, KCND, KCNF, KCNG, KCNH, KCNQ, KCNS, KCNV), BK
# (KCNMA1), Hv1 (HVCN1) and the NMDA receptor (GRIN1, GRIN2A-D, whose Mg2+ block depolarisation relieves) open on
# depolarisation; HCN1-4 open on hyperpolarisation. Two-pore (K2P), inward-rectifier (Kir), SK and ligand-gated
# channels are not voltage-gated in this sense, although Guide to Pharmacology files K2P and Kir under its
# voltage-gated-like superfamily.
DEPOLARISATION_ACTIVATED_PATTERN = re.compile(r"^(SCN(1|2|3|4|5|8|9|10|11)A|CACNA1[A-IS]|KCN[ABCDFGHQSV]\d+|KCNMA1|HVCN1|GRIN1|GRIN2[A-D])$")
HYPERPOLARISATION_ACTIVATED_PATTERN = re.compile(r"^HCN[1-4]$")

# Effect of a rise in each neuronal pool on the membrane potential through the ion's Nernst potential (cations:
# E = (RT/zF) ln([out]/[in]), so a cytosolic rise lowers it and an extracellular rise raises it; chloride the
# reverse). Cytosolic Ca2+ is a signal (release, Ca2+-activated channels) rather than a driving force here: its pool
# has no edge into the potential under any build, and under pores_and_clamped_pools calcium reaches VM_c through the
# conductance edges of its pores instead (decision 9.113). Until 13 December 2026 this comment gave as the reason that
# E_Ca lies so far from rest that its relative change is small; decision 9.113 corrected that on 8 November 2026: the
# concentration term is g_Ca / g_total whatever E_Ca is, and what keeps it small is calcium's small resting
# conductance (graph/membrane_potential.py).
#
# Four builds of this layer exist (MEMBRANE_POTENTIAL_BUILDS below). In the three listed here the sign of every edge is
# the same; what differs is the weight and what else reaches the potential (membrane_potential_build below). The
# fourth, pores_and_clamped_pools, described after NEURONAL_POOL_DRIVING_FORCE, also turns each conductive pore's
# ions to the direction they flow at rest, so some of its pores' substrate_of and product_of edges are swapped:
#   "learned_from_reactions", the build registered up to 12 October 2026 and still DEFAULT_MEMBRANE_POTENTIAL_BUILD:
#     four pool edges of weight 1 (the ion pools with a nonzero driving force), and one edge of weight 1 from each of
#     the R reactions that move net charge across the plasma membrane;
#   "computed_from_the_pools": six pool edges carrying the weights of the linearised parallel-conductance equation
#     (graph/membrane_potential.py: 0.318 for potassium on each side, 0.091 for sodium and for chloride, summing to 1),
#     and no reaction edges. The reactions still reach the potential, through the pools they move;
#   "computed_beside_the_reactions", the build amendment item 13 registered until 26 October 2026: the same six weighted
#     pool edges, with the R reaction edges kept.
# R was 405 when item 13 was written and is 412 on the v5 rebuild of 20 October 2026, after the curated CaV1, CaV3,
# ORAI and P2X reactions.
#
# What reaches VM_c under each, with the encoder's divisor as it now stands. The divisor is the sum of the entering
# edges' weights over every relation together (amendment item 28, total_in_degree, with weights entering as shares by
# decision 4.11). The registered forward_cone counts only the entering edges whose source the seed can reach; on v5 a
# seed's cone holds about 80 percent of the graph and the pools, so it lowers the divisor at VM_c without changing
# its order of magnitude:
#   learned_from_reactions          divisor 4 + R; every pool and every reaction edge arrives at 1 / (4 + R);
#   computed_from_the_pools         divisor 1; each pool edge arrives at its own conductance share, the law whole;
#   computed_beside_the_reactions   divisor 1 + R; the law arrives at 1 / (1 + R) of itself (potassium 0.318 / (1 + R)
#                                   per side, sodium and chloride 0.091 / (1 + R)) and each reaction at 1 / (1 + R), so
#                                   every reaction edge outweighs every pool edge.
# The reasoning item 13 gives for keeping the reaction edges was made under the divisor before item 28: "in_degree",
# which divides by the in-degree within the edge's relation times the number of relations feeding the node. Under it
# the two relations at VM_c split the input in half, so the law arrived at 1/2 (1/12 per edge before decision 4.11
# weighted them) and each reaction at 1 / (2R), and the measurement on the full neuronal graph of 12 October found
# that deleting the reaction edges lowered the field at VM_c, because a reaction then reaches the potential in two hops
# divided by the pool's in-degree (364 at cytosolic sodium, 339 at extracellular sodium, then) rather than in one.
# Neither that arithmetic nor that measurement holds under item 28 or the cone divisor, where keeping the reaction
# edges divides the law by 1 + R; it is to be measured again (decision 4.1).
# A pool with a driving force of 0 is still built as a node; it simply gets no edge into the potential.
NEURONAL_POOL_DRIVING_FORCE = {("Na+", "c"): -1.0, ("K+", "c"): -1.0, ("K+", "e"): 1.0, ("Cl-", "c"): 1.0, ("Ca2+", "c"): 0.0}
#   "pores_and_clamped_pools", the build amendment item 37 registers (decisions 9.112 and 9.113): a conductance
#     edge into VM_c from each conductive pore, under driving_force and so joining the pool edges rather than
#     taking a relation of its own, weighted g_i |E_i - V_rest| / g_total with the sign of E_i - V_rest, given to a
#     single-ion pore only when a catalyst carries the channel term of the ion it moves (decision 9.129 (2)); the
#     three cytosolic pool edges in the same unit, c_i S_i g_i |E_i - V_rest| in millivolts with the pump-clamped
#     pool sensitivities S_i (decision 9.129 (1)), and the three extracellular pools at 0. Each pore that takes a
#     conductance edge also has its ions turned to the direction they flow at rest, sign(z_i (V_rest - E_i)) by
#     graph/membrane_potential.pore_ion_flux_sign, ion by ion: its substrate_of and product_of edges swapped where
#     the written direction disagrees, and its changes_ion_pool edges signed by that direction (construction (c) of
#     9.112, as corrected by 9.129 (iii); coded 6 December 2026; this build is the registered membrane_potential_build
#     since 13 December 2026, and no graph carries it until the graph is rebuilt). A pore the rule does not settle
#     (reversible, moving one ion both ways, or moving an ion with no registered constants) is refused, not oriented
#     by choice. It exists because the pool route alone carries the opposite of the electrical sign for 376 of 382
#     charge-moving reactions (9.112). Since 12 December 2026 it alone also carries the structural parts of amendment
#     item 37a that are built: a pore's class from what its catalysts assemble, the population splits of curated and
#     Human-GEM reactions, the carriers out of the pore test and the anoctamins RCT_2684901 loses
#     (import_reactome_layer's reaction_splits, pore_test_carriers and reaction_catalysts_removed); a split row can flag
#     the conductance edge its population node takes, the flag carried in the edge's evidence and listed in the summary
#     (PopulationNode.conductance_flag; Nax alone), and a flagged node the build leaves without that edge stops the
#     build.
#     **The divisor at VM_c does NOT stay 1 under this build, and an earlier version of this comment said it did.**
#     No changes_membrane_potential edge is made, which is what kept the divisor at 1 under computed_from_the_pools,
#     but the conductance edges enter under driving_force and so enter the divisor: amendment item 28's
#     total_in_degree, and the registered cone normalisation, divide every edge arriving at a node by the sum of the
#     weights entering it (models/linear_response_encoder.py, normalised_adjacency_values). The conductance weights
#     are in millivolts, about 19 each. Until 12 November 2026 the pool weights were rescaled to sum to 1, and on a
#     reconstruction over the v5 graph on 9 November 2026 the divisor was then about 531 and the whole pool route
#     arrived at 0.19 per cent of what entered VM_c. The owner ruled that rescale out (decision 9.129 (1)): the pool
#     edges now carry the conductance edges' unit (graph/membrane_potential.clamped_pool_edge_weights), which makes
#     the two routes commensurable but leaves the pool route small, because the encoder still averages each pool's
#     many inputs; the draft of item 37 states that limit with the numbers a build of this version measures.
MEMBRANE_POTENTIAL_BUILDS: tuple[str, ...] = ("learned_from_reactions", "computed_from_the_pools",
                                              "computed_beside_the_reactions", "pores_and_clamped_pools")
# Not the build the rebuild asks for. Since 13 December 2026 scripts/rebuild_data_layer.sh passes
# --membrane-potential pores_and_clamped_pools to both neuronal variant builds, on the owner's rulings in decisions
# 9.112 and 9.113, and the rule membrane_potential_build of configs/registered_rules.json holds it, asserted by
# tests/test_registration_matches_the_code.py. From 26 October to 13 December 2026 it passed computed_from_the_pools, on
# the owner's ruling in decision 9.87 ("so then definitely compute it by the pools"), which amendment item 35
# registered; under it the conductance law arrived whole, where the item 13 build divided it by 1 + R, and every graph
# built in that period carries it, the v5 builds of 5 and 12 November 2026 among them. What every rebuild before
# 26 October 2026 carried is this default: four unit-weight pool edges, no extracellular sodium or chloride pool, and
# one edge from each charge-moving reaction. The default is left as it is, so a run that passes no flag still
# reproduces those graphs
DEFAULT_MEMBRANE_POTENTIAL_BUILD = "learned_from_reactions"
# The pools the three computed builds need that the default learned_from_reactions build does not (this comment called
# that one "the registered build" until 13 December 2026, which it stopped being on 26 October 2026): the extracellular
# side of sodium and of chloride. Potassium already has both sides. No extracellular calcium pool is added: calcium has no pool route to
# VM_c under any build, and under pores_and_clamped_pools it reaches the potential as a conductive pore instead,
# which needs no pool of its own (decision 9.113, graph/membrane_potential.py).
POOLS_ADDED_BY_THE_COMPUTED_BUILD = {("Na+", "e"): 1.0, ("Cl-", "e"): -1.0}
# The organelle calcium stores (decision 9.75): pools with no driving force on VM_c, built under every membrane
# potential build. Reactome's luminal calcium species map to them as the cytosolic species map to the cytosolic pool,
# so the intracellular channels consume and fill a store that propagates instead of a currency sink. The Golgi is left
# out: when 9.75 was ruled, on Human-GEM v2.0.1, the graph held its uptake pump (ATP2C1/2, Reactome's) and no release
# from it, so a Golgi pool would have been a sink with one edge. Human-GEM v2.1.1 (pinned 4 December 2026) adds store
# reactions of its own, MAR20212 to MAR20216. Since 13 December 2026 (decision 9.151, sheet Nos. 24 to 27, ruled 8
# December 2026) the three that state a step Reactome states are folded into Reactome's node for it
# (human_gem_reactions_merged; the table is HUMAN_GEM_REACTIONS_MERGED in experiments/build_neuronal_graph_variant.py):
# SERCA's MAR20212 into RCT_427910, SPCA's MAR20214 into RCT_936883, and ER release MAR20215 into RCT_169683 (the IP3
# receptors), RCT_2855020 (the ryanodine receptors) and the curated TMCO1 leak; and Human-GEM's own Ca2+[r] goes to
# the ER store pool (human_gem_species_on_a_store). The Golgi pair, SERCA's MAR20213 into Ca2+[g] and the IP3- and
# ryanodine-receptor release MAR20216 out of it, stays in the metabolic layer as v2.1.1 gives it, on Human-GEM's Golgi
# calcium, which is currency by name, while the owner's questions on it are open (sheet Nos. 72 to 77); so the Golgi has
# no store pool here, and SPCA's product stays that currency node (sheet No. 25, option (a)).
ORGANELLE_CALCIUM_STORES = {("Ca2+", "r"): 0.0, ("Ca2+", "m"): 0.0, ("Ca2+", "i"): 0.0, ("Ca2+", "l"): 0.0}
# The store sensors (decision 9.75): (ion, compartment) of the store -> the genes whose product the store's content
# inhibits, so that depletion activates them. STIM1 and STIM2 sense the ER store: "Depletion of Ca(2+) from the ER
# causes STIM to accumulate at ER-plasma membrane (PM) junctions where it traps and activates Orai channels" (Prakriya
# and Lewis 2015, PMID 26400989). The edge is store -> gene, inhibits, -1, and the gene end becomes the protein's at
# the gene/protein split as every imported edge's does.
STORE_SENSORS = {("Ca2+", "r"): (("STIM1", "STIM2"), "ER store depletion activates STIM (PMID 26400989)")}
COMPARTMENT_WORDS = {"c": "cytosol", "e": "extracellular", "r": "endoplasmic reticulum lumen", "m": "mitochondrial matrix",
                     "i": "mitochondrial intermembrane space", "l": "endolysosome lumen"}


@dataclass
class ReactomeSpecies:
    species_id: str
    name: str
    compartment: str
    kind: str
    chebi_ids: list[str] = field(default_factory=list)  # identity (bqbiol:is)
    uniprot_ids: list[str] = field(default_factory=list)  # identity or members (bqbiol:is, bqbiol:hasPart)


@dataclass
class ReactomeReaction:
    reaction_id: str
    name: str
    reactants: list[tuple[str, float]]
    products: list[tuple[str, float]]
    catalysts: list[str]
    stimulators: list[str]
    inhibitors: list[str]


@dataclass
class CuratedReaction:
    """A reaction Reactome lacks, in graph node ids: substrates and products are metabolite nodes, catalysts gene
    symbols. release names the transmitter base a vesicle-to-cleft release reaction releases.
    membrane_potential_sign overrides the sign derived from the charge that crosses, for a current whose direction is
    known while its stoichiometry is not: a channel permeable to two ions at once carries a net current set by the
    permeability ratio and the driving forces, not by a whole-number stoichiometry, so deriving the sign from counted
    charge would either invent that ratio or cancel to zero and drop the current altogether.
    catalysis_relation names the relation of the gene-to-reaction edge, for a reaction whose catalysis the model should
    weigh apart from ordinary catalysis. Gains are learned per relation, so a transporter that this set gives a
    reaction in each direction has one shared gain over both unless the reverse direction carries a relation of its
    own, and the model then cannot weigh efflux differently from uptake. Only the catalysis edge is separated: the
    substrate and product edges of an efflux reaction carry the same mass action as any other transport.
    activators names genes whose product raises the reaction's rate without catalysing it, each fed to the reaction by an
    activates edge (+1), as Reactome's positive regulators are: an auxiliary channel subunit that increases the number of
    functional channels at the membrane is one. Activators take no part in the voltage gating rule, which reads the
    catalysts (the pores) alone.
    activates_reactions names reaction node ids this reaction raises the rate of, each fed by an activates edge (+1)
    from this reaction (decision 9.75): a counter-ion current that lets a store's release channel keep releasing. The
    target must be a reaction node of the graph, imported or curated, so a typo cannot make a silent dead end."""
    reaction_id: str
    display_name: str
    substrates: tuple[str, ...]
    products: tuple[str, ...]
    catalysts: tuple[str, ...]
    evidence: str
    release: str | None = None
    membrane_potential_sign: float | None = None
    catalysis_relation: str = "catalyzed_by"
    activators: tuple[str, ...] = ()
    activates_reactions: tuple[str, ...] = ()


@dataclass(frozen=True)
class PopulationNode:
    """One node of a reaction that amendment item 37a (ii) splits: "Where two classes can both assemble, the reaction is
    split into one node per class, each taking the catalysts that assemble it", and (v) sets apart the populations the
    rulings name. node_id is the node's id; the population whose node_id is the reaction's own keeps that node, and when
    none does the reaction is replaced by its populations. catalysts are the gene symbols that assemble this population.
    pore_class names a mixed-cation class of graph/membrane_potential.MIXED_PORE_PERMEABILITIES stated for the node
    rather than assembled from its catalysts, for a population whose own class is not sourced and that keeps the class
    it carried before the split; no row of experiments/build_neuronal_graph_variant.POPULATION_SPLITS uses it (Nax, its
    one user on the branch that built the splits from 4 to 8 December 2026, before the branch landed on main on 12
    December 2026, takes the sodium-only unit instead, with no class stated). ions_kept names the ions (by ion_bases
    name) whose participants the node keeps, for a pore node that carries one ion of a reaction that moves several
    species (37a (v)'s chloride pore of MAR06534); None keeps every participant. why says where the population is
    registered and what it rests on.

    conductance_flag, when set, is the flag the node's conductance edge carries, for a population whose conductance is
    the build's rule and not a value sourced for it (37a (v): "with its conductance flagged"): it is added to the
    evidence of the node's driving_force edge into VM_c, and the summary lists the node with it under
    population_nodes_with_a_flagged_conductance. It changes no sign, weight or unit. A flagged node that is among the
    build's reactions and takes no conductance edge (its catalysts out of pore_genes, or a single-ion pore turned away
    by the ion-matched test) stops the build: the flag says the population has a conductance, so a build that drops
    the edge is refused rather than returned. None, the default, adds nothing. Built for Nax (amendment item 37a,
    "Amended 8 December 2026, later", option (b)), on main since 12 December 2026. What the branch that built it had
    from 8 December 2026 until the reversal the same day, as history, never on main: a field of this class by which
    Nax's row ruled that its node took no conductance edge (option (c)), removed with the reversal."""
    node_id: str
    catalysts: tuple[str, ...]
    why: str
    display_name: str | None = None
    pore_class: str | None = None
    ions_kept: tuple[str, ...] | None = None
    conductance_flag: str | None = None


@dataclass(frozen=True)
class ReactionSplit:
    """A reaction split into population nodes (amendment item 37a (ii) and (v)). The populations' catalysts together
    must be exactly the reaction's, so a source that adds or drops a catalyst stops the build instead of leaving a gene
    on no node or on a node it does not assemble. Built for reactions their gene nodes catalyse directly (curated and
    Human-GEM) and refused for a Reactome reaction, whose catalysis runs through an entity node that binding reactions
    form: 37a does not say how such a split node takes its catalysts (a child entity, direct gene catalysis, or the
    parent entity) nor what becomes of the binding route into the entity, so that split is not built."""
    reaction_id: str
    populations: tuple[PopulationNode, ...]
    why: str


def compartment_letter(name: str) -> str:
    """Human-GEM compartment letter for a Reactome compartment name; vesicle lumens become v. The platelet dense tubular
    network is the platelet's endoplasmic reticulum, so it is r: until decision 9.75 it fell through to c, which put
    the cytosolic calcium pool on both sides of Reactome's IP3R and SERCA reactions written in that compartment."""
    lowered = name.lower()
    if "vesicle" in lowered and "membrane" not in lowered:
        return "v"
    for words, letter in ((("extracellular",), "e"), (("intermembrane",), "i"), (("mitochondri",), "m"), (("endoplasmic reticulum", "sarcoplasmic", "dense tubular"), "r"),
                          (("golgi",), "g"), (("lysosom", "endosom"), "l"), (("peroxisom",), "x"), (("nucle",), "n")):
        if any(word in lowered for word in words):
            return letter
    return "c"  # cytosol, cytoplasm, plasma membrane, cell junction and other membranes facing the cytosol


def reactome_export_paths(directory: Path) -> list[Path]:
    """The pathway exports of one Reactome release directory, sorted, refusing a directory that holds none.

    Every reader of a release directory goes through this, because globbing a directory that does not exist returns
    nothing and raises nothing. On 4 November 2026 the rebuild's neuronal step read the default
    data/raw/reactome/v97 while experiments/fetch_reactome_pathways.py had written v98, the release Reactome then
    served, and so imported no Reactome pathway at all; a curated-member check failed on it by chance, and
    experiments/build_gene_protein_split.py skipped Reactome's entry names on purpose when the directory was absent.
    Since the same day the readers default to data/raw/reactome/current, the link the fetch writes (decision 9.111)."""
    directory = Path(directory)
    paths = sorted(directory.glob("*.sbml"))
    if not paths:
        present = sorted(path.name for path in directory.parent.glob("v*")) if directory.parent.exists() else []
        raise FileNotFoundError(
            f"no Reactome pathway exports in {directory} (release directories present: {', '.join(present) or 'none'}); "
            "experiments/fetch_reactome_pathways.py writes the release Reactome serves when it runs, so pass the "
            "directory of the release meant, or supply that release's exports")
    return paths


def parse_reactome_sbml(sbml_text: str) -> tuple[dict[str, ReactomeSpecies], list[ReactomeReaction]]:
    root = ElementTree.fromstring(sbml_text)
    model = root.find("sbml:model", SBML_NAMESPACE)
    compartment_names = {element.get("id"): element.get("name") for element in model.iter(f"{{{SBML_NAMESPACE['sbml']}}}compartment")}
    species = {}
    for element in model.iter(f"{{{SBML_NAMESPACE['sbml']}}}species"):
        raw = ElementTree.tostring(element, encoding="unicode")
        kind = KIND_PATTERN.search(raw)
        identity = raw.split("hasPart")[0]
        species[element.get("id")] = ReactomeSpecies(
            species_id=element.get("id"), name=re.sub(r"\s*\[[^\]]*\]$", "", element.get("name", "")),
            compartment=compartment_names.get(element.get("compartment"), "cytosol"), kind=kind.group(1) if kind else "Unknown",
            chebi_ids=[f"CHEBI:{number}" for number in CHEBI_PATTERN.findall(identity)], uniprot_ids=sorted(set(UNIPROT_PATTERN.findall(raw))))
    reactions = []
    for element in model.iter(f"{{{SBML_NAMESPACE['sbml']}}}reaction"):
        def references(list_name: str) -> list[tuple[str, float]]:
            container = element.find(f"sbml:{list_name}", SBML_NAMESPACE)
            if container is None:
                return []
            return [(reference.get("species"), float(reference.get("stoichiometry", 1))) for reference in container]
        modifiers = references("listOfModifiers")
        modifier_terms = {}
        container = element.find("sbml:listOfModifiers", SBML_NAMESPACE)
        if container is not None:
            modifier_terms = {reference.get("species"): reference.get("sboTerm") for reference in container}
        reactions.append(ReactomeReaction(
            reaction_id=element.get("id").replace("reaction_", ""), name=element.get("name", ""), reactants=references("listOfReactants"), products=references("listOfProducts"),
            catalysts=[species_id for species_id, _ in modifiers if modifier_terms.get(species_id) == CATALYST_SBO],
            stimulators=[species_id for species_id, _ in modifiers if modifier_terms.get(species_id) == STIMULATOR_SBO],
            inhibitors=[species_id for species_id, _ in modifiers if modifier_terms.get(species_id) == INHIBITOR_SBO]))
    return species, reactions


def read_chebi_charges(chebi_obo_path) -> dict[str, int]:
    import gzip

    opener = gzip.open if str(chebi_obo_path).endswith(".gz") else open
    charges, current = {}, None
    with opener(chebi_obo_path, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.startswith("id: CHEBI:"):
                current = line[4:].strip()
            elif current and line.startswith("property_value: chemrof:charge"):
                match = re.search(r'"(-?\d+)"', line)
                if match:
                    charges[current] = int(match.group(1))
    return charges


def read_human_gem_participants(sbml_text: str, bases: set[str]) -> dict[str, list[tuple[str, str, str, float]]]:
    """{reaction id: [(role 'in' or 'out', base metabolite id, compartment letter, stoichiometry)]} from Human-GEM's
    SBML for the reactions with a participant among bases (the graph keeps no stoichiometric coefficients)."""
    participants = {}
    for match in HUMAN_GEM_REACTION_PATTERN.finditer(sbml_text):
        body = match.group(2)
        reactant_part, _, product_part = body.partition("listOfProducts")
        rows = [("in", base, letter, float(amount)) for base, letter, amount in HUMAN_GEM_REFERENCE_PATTERN.findall(reactant_part)]
        rows += [("out", base, letter, float(amount)) for base, letter, amount in HUMAN_GEM_REFERENCE_PATTERN.findall(product_part)]
        if any(base in bases for _, base, _, _ in rows):
            participants[match.group(1)] = rows
    return participants


def ions_moved_inward(participants: list[tuple[str, str, str, float]], ion_bases) -> dict[str, float]:
    """Net amount of each ion the reaction moves from the extracellular space (e) into the cytosol (c), negative for
    the reverse. participants: (role 'in' for a reactant or 'out' for a product, base metabolite id, compartment
    letter, stoichiometry). An ion counts only when it is consumed on one side of the plasma membrane and produced on
    the other, so binding, release and chemistry on one side move nothing."""
    moved = {}
    # sorted, because ion_bases arrives as a set and the callers add one edge per entry in this dictionary's order,
    # so an unsorted loop gave the ion-pool edges a row order that changed with PYTHONHASHSEED
    for base in sorted(ion_bases):
        def amount(role: str, letter: str) -> float:
            return sum(stoichiometry for row_role, row_base, row_letter, stoichiometry in participants if row_role == role and row_base == base and row_letter == letter)
        net = min(amount("in", "e"), amount("out", "c")) - min(amount("in", "c"), amount("out", "e"))
        if net:
            moved[base] = net
    return moved


def moves_ions_across_a_membrane(participants: list[tuple[str, str, str, float]], ion_bases) -> bool:
    """True when an ion is consumed in one compartment and produced in another (a channel or transporter reaction)."""
    for base in ion_bases:
        consumed = {letter for role, row_base, letter, _ in participants if role == "in" and row_base == base}
        produced = {letter for role, row_base, letter, _ in participants if role == "out" and row_base == base}
        if consumed and produced and consumed != produced:
            return True
    return False


def voltage_gating_sign(catalyst_genes: set[str]) -> float:
    """+1 when a depolarisation-activated pore catalyses the reaction, -1 when only hyperpolarisation-activated ones do,
    0 otherwise."""
    if any(DEPOLARISATION_ACTIVATED_PATTERN.match(gene) for gene in catalyst_genes):
        return 1.0
    if any(HYPERPOLARISATION_ACTIVATED_PATTERN.match(gene) for gene in catalyst_genes):
        return -1.0
    return 0.0


def neuronal_pool_id(base: str, letter: str) -> str:
    return f"NEURON_{base}{letter}"


def restrict_gene_rule(rule: str, kept_genes: set[str]) -> str:
    """The gene-protein-reaction rule with every alternative that needs a gene outside kept_genes removed.

    A population node of a split Human-GEM reaction takes the alternatives its own catalysts can carry out: for
    MAR05433, "(ABCC8 and KCNJ8) or (ABCC9 and KCNJ8) or (ABCC8 and KCNJ11) or (ABCC9 and KCNJ11)" is "(ABCC8 and
    KCNJ8) or (ABCC9 and KCNJ8)" for its Kir6.1 node (written with Ensembl ids in the graph). The reaction's brain
    descriptors and cell-class weights are evaluated from this rule (graph/brain_expression_weights.
    node_cell_class_weights, graph/brain_expression_descriptors.evaluate_gene_rule), which is how a population is
    weighted by its own class expression. A gene outside kept_genes makes its 'and' false and drops out of an 'or';
    'and' binds tighter than 'or', as evaluate_gene_rule reads it. Returns "" when nothing is left."""
    tokens = RULE_TOKEN.findall(rule or "")
    position = 0

    def parse_or():
        nonlocal position
        operands = [parse_and()]
        while position < len(tokens) and tokens[position] == "or":
            position += 1
            operands.append(parse_and())
        kept = [operand for operand in operands if operand is not None]
        return None if not kept else kept[0] if len(kept) == 1 else ("or", kept)

    def parse_and():
        nonlocal position
        operands = [parse_atom()]
        while position < len(tokens) and tokens[position] == "and":
            position += 1
            operands.append(parse_atom())
        return None if any(operand is None for operand in operands) else operands[0] if len(operands) == 1 else ("and", operands)

    def parse_atom():
        nonlocal position
        token = tokens[position]
        position += 1
        if token == "(":
            inner = parse_or()
            position += 1  # the closing parenthesis
            return inner
        return token if token in kept_genes else None

    def render(node, inside_and: bool = False) -> str:
        if isinstance(node, str):
            return node
        operator, operands = node
        text = f" {operator} ".join(render(operand, operator == "and") for operand in operands)
        return f"({text})" if (operator == "or" and inside_and) or (operator == "and" and not inside_and and len(operands) > 1) else text

    if not tokens:
        return ""
    tree = parse_or()
    if tree is None:
        return ""
    if isinstance(tree, tuple) and tree[0] == "and":
        return " and ".join(render(operand, True) for operand in tree[1])
    return render(tree)


def resolve_reaction_catalysts_removed(reaction_catalysts_removed: dict[tuple[str, str], str], species: dict[str, ReactomeSpecies],
                                       reactions: dict[str, ReactomeReaction], gene_of_uniprot: dict[str, str]) -> dict[tuple[str, str], str]:
    """{(gene, entity node id): why}: each (gene, Reactome reaction node id) row resolved to the catalyst entities of
    that reaction that hold the gene, as entity_members_removed rows.

    Refused, and the build stopped, when the reaction is not in the export, when no catalyst of it holds the gene, or
    when a catalyst entity holding the gene takes part in any other reaction in any role. The last is what keeps the
    removal whole: an entity that another reaction forms (a ligand-bound complex made from an unbound set) would keep
    the gene on the route into it, and an entity another reaction uses would lose the member there too. The
    nicotinic rows of REACTOME_ENTITY_MEMBERS_REMOVED (experiments/build_neuronal_graph_variant.py) name the unbound
    sets beside the bound entities for that reason, and a refusal here asks for rows of that kind."""
    resolved: dict[tuple[str, str], str] = {}
    for (gene, reaction_node), why in sorted(dict(reaction_catalysts_removed).items()):
        reaction = reactions.get(reaction_node.removeprefix("RCT_"))
        if reaction is None or not reaction_node.startswith("RCT_"):
            raise ValueError(f"reaction_catalysts_removed names {reaction_node}, which is not a Reactome reaction of the export read")
        holding = [species_id for species_id in reaction.catalysts if species_id in species
                   and gene in {gene_of_uniprot.get(accession) for accession in species[species_id].uniprot_ids}]
        if not holding:
            raise ValueError(f"reaction_catalysts_removed names {gene} -> {reaction_node}, and no catalyst of the reaction holds {gene}")
        for species_id in holding:
            entity = f"RCTE_{species_id.split('_')[-1]}"
            elsewhere = sorted(f"RCT_{other.reaction_id}" for other in reactions.values() if other.reaction_id != reaction.reaction_id
                               and species_id in {name for name, _ in other.reactants + other.products}
                               | set(other.catalysts) | set(other.stimulators) | set(other.inhibitors))
            if elsewhere:
                raise ValueError(f"reaction_catalysts_removed: {gene} -> {reaction_node} resolves to {entity}, which also takes part in "
                                 f"{', '.join(elsewhere)}; removing the member there would reach those reactions, or leave the gene on a "
                                 "route that forms the entity, so the removal needs rows naming each entity (entity_members_removed)")
            resolved[(gene, entity)] = f"{why} (resolved from {reaction_node} to its catalyst {entity})"
    return resolved


def validate_reaction_splits(reaction_splits) -> dict[str, ReactionSplit]:
    """{reaction id: its split}, after the checks a split table can fail before any graph is read: one row per
    reaction, every population with catalysts, no node id used twice, a stated class that the permeability table
    holds, an ion list that is not empty, a conductance flag that is not empty, and no Reactome reaction (ReactionSplit
    says why that split is not built)."""
    split_of_reaction: dict[str, ReactionSplit] = {}
    node_ids: set[str] = set()
    for split in reaction_splits:
        if split.reaction_id in split_of_reaction:
            raise ValueError(f"{split.reaction_id} has two split rows")
        if split.reaction_id.startswith("RCT_"):
            raise ValueError(f"{split.reaction_id} is a Reactome reaction, catalysed through an entity node; the split of such a "
                             "reaction is not built, because amendment item 37a does not say how its population nodes take their "
                             "catalysts or what becomes of the binding reactions that form the entity")
        if len(split.populations) < 2:
            raise ValueError(f"{split.reaction_id}: a split needs two or more populations")
        for population in split.populations:
            if not population.catalysts:
                raise ValueError(f"{split.reaction_id}: population {population.node_id} names no catalyst")
            if population.node_id in node_ids:
                raise ValueError(f"{population.node_id} is named by two populations")
            if population.node_id != split.reaction_id and population.node_id.startswith("RCT_"):
                raise ValueError(f"{population.node_id}: a population node takes no Reactome id")
            if population.pore_class is not None and population.pore_class not in MIXED_PORE_PERMEABILITIES:
                raise ValueError(f"{population.node_id}: {population.pore_class!r} is not a mixed-cation class")
            if population.ions_kept is not None and not population.ions_kept:
                raise ValueError(f"{population.node_id}: ions_kept is empty; use None to keep every participant")
            if population.conductance_flag is not None and not population.conductance_flag.strip():
                raise ValueError(f"{population.node_id}: conductance_flag is empty; use None for no flag")
            node_ids.add(population.node_id)
        split_of_reaction[split.reaction_id] = split
    return split_of_reaction


def import_reactome_layer(sbml_texts: list[str], nodes: pd.DataFrame, edges: pd.DataFrame, relation_types: list[str], gene_of_uniprot: dict[str, str],
                          map_chebi_to_human_gem, ion_bases: dict[str, str], ion_charges: dict[str, int], human_gem_participants: dict[str, list],
                          brain_expressed_genes: set[str], transmitter_bases: set[str], vesicular_transporter_genes: set[str] = frozenset(),
                          curated_reactions: list[CuratedReaction] = (),
                          replaced_human_gem_reactions: dict[str, str] = (),
                          membrane_potential_build: str = DEFAULT_MEMBRANE_POTENTIAL_BUILD,
                          ion_pool_aliases: dict[str, str] = (),
                          catalysis_removed: dict[tuple[str, str], str] = (),
                          entity_members_removed: dict[tuple[str, str], str] = (),
                          pore_genes: set[str] = frozenset(),
                          pore_genes_by_ion: dict[str, set[str]] | None = None,
                          reaction_splits: tuple[ReactionSplit, ...] = (),
                          pore_test_carriers: dict[str, str] = (),
                          reaction_catalysts_removed: dict[tuple[str, str], str] = (),
                          human_gem_reactions_merged: dict[str, tuple[tuple[str, ...], str]] = (),
                          human_gem_species_on_a_store: dict[tuple[str, str], str] = (),
                          reactome_reactions_left_out: dict[str, tuple[tuple[str, ...], str]] = ()) -> tuple[pd.DataFrame, pd.DataFrame, list[str], dict]:
    """The graph with the Reactome entities and reactions, the curated reactions, the neuronal ion pools, the calcium
    stores, the membrane potential node and their edges.

    map_chebi_to_human_gem(chebi_id) -> Human-GEM base metabolite id or None. ion_bases: {'Na+', 'K+', 'Ca2+', 'Cl-',
    'Mg2+': Human-GEM base id}; ion_charges: {base id: charge}. human_gem_participants: read_human_gem_participants for
    the ion bases. brain_expressed_genes: gene symbols whose Human-GEM reactions may drive the neuron. transmitter_bases:
    base ids of the transmitters whose release is Ca2+-triggered. vesicular_transporter_genes: genes whose Human-GEM
    cytosol-to-extracellular shortcuts lose their catalysis. replaced_human_gem_reactions: {reaction id: why}, the
    Human-GEM reactions the curated set replaces, deleted with every edge they carry (a reaction that lumps channel
    families whose voltage dependence differs). membrane_potential_build is one of MEMBRANE_POTENTIAL_BUILDS and
    defaults to DEFAULT_MEMBRANE_POTENTIAL_BUILD, learned_from_reactions, which is not the registered build: the
    registered one is membrane_potential_build in configs/registered_rules.json, and scripts/rebuild_data_layer.sh
    passes it. pore_genes: the gene symbols annotated with monoatomic ion channel activity, GO:0005216 propagated
    (graph/protein_descriptors.genes_annotated_with_go_term). Only the pores_and_clamped_pools build reads it, to
    decide which reactions get a conductance edge into VM_c and so have their ions turned to the direction they flow
    at rest (construction (c) of decision 9.112, listed in the summary under pores_reoriented_to_the_flux_at_rest,
    with the Human-GEM participant edges turned counted under human_gem_pore_edges_turned); it is required for that
    build and ignored by the others.
    pore_genes_by_ion: ion name -> the gene symbols annotated with that ion's channel term
    (graph/protein_descriptors.CHANNEL_ACTIVITY_OF_ION), read by the same build alone: a single-ion pore takes a
    conductance edge only when a catalyst is in its own ion's set (decision 9.129 (2)), which excludes the carriers the
    root term and the single-ion rule both admit. The named mixed-cation classes are tested on pore_genes alone, as
    before (amendment item 37).

    The three tables of decision 9.75, each {key: why}, and each raising on a key the graph does not hold so that a
    table cannot drift from its source silently. ion_pool_aliases: {base id: base id of the pool it shares}, for an ion
    entity of Reactome's with no pool of its own (its chloride on Human-GEM v2.0.1; the build passes none since 5
    December 2026), whose Reactome reactions then reach the pool through changes_ion_pool as Human-GEM's do.
    catalysis_removed: {(gene, Human-GEM reaction id): why}, a gene association Human-GEM states for a membrane the
    protein does not sit on (NCLX, the mitochondrial Na+/Ca2+ exchanger, on a plasma-membrane efflux; on Human-GEM
    v2.0.1 also SERCA and SPCA on a plasma-membrane calcium efflux), removed before the electrical pass so the
    reaction's current is not the gene's. entity_members_removed: {(gene, Reactome
    entity node id): why}, a member Reactome gives a set whose reaction the protein does not carry at that membrane
    (the lysosomal mucolipins in the plasma-membrane TRP set), or, since 27 November 2026, a member amendment item 37a
    takes out of a pore (the muscle-type nicotinic subunits, the scaffold TRPC4AP, TRPV5 and TRPV6), which keeps the
    gene node and its other edges.

    The structural parts of amendment item 37a, on main since 12 December 2026, read by the pores_and_clamped_pools
    build alone and ignored by the other three, so that a graph those builds made before is made again unchanged.
    reaction_splits: the ReactionSplit rows, each reaction split into one node per population (37a (ii) and (v)), each
    node taking the catalysts that assemble it; a curated or Human-GEM reaction only, a Reactome reaction being refused
    (ReactionSplit says why). A population node whose row sets PopulationNode.conductance_flag (Nax alone) carries the
    flag in its conductance edge's evidence and is listed in the summary with it; when such a node is among the build's
    reactions and takes no conductance edge, the build stops with a ValueError.
    pore_test_carriers: {gene: why}, catalysts classed as carriers by their functional description (37a (vi)), taken
    out of pore_genes and every set of pore_genes_by_ion so that no reaction is a pore through them.
    reaction_catalysts_removed: {(gene, Reactome reaction node id): why}, a catalyst a
    reaction loses under 37a (v) where the repository names the reaction and not its catalyst entity; each row is
    resolved at import to the reaction's catalyst entity that holds the gene and applied as an entity_members_removed
    row, and refused when that entity takes part in any other reaction, because removing the member there would reach
    those reactions too, and a binding reaction that forms the entity would keep the gene on the route into it.

    The tables of decision 9.151 (sheet Nos. 17 and 24 to 27, ruled 8 December 2026; built 13 December 2026), read under
    every build, each skipping a reaction or species the graph or the exports do not hold and listing it in the summary,
    so that a graph built on Human-GEM v2.0.1, which has none of them, is made as before.
    human_gem_reactions_merged: {Human-GEM reaction id: (target reaction node ids, why)}, a step Human-GEM and Reactome
    (or the curated set) both state, made one node from the two sources: the Human-GEM reaction is folded into its
    targets and deleted with its edges. Its catalysts must all be catalysts of a target; each participant on a neuronal
    pool or store must be the target's on the same side; each other participant (ATP, water, ADP, phosphate, a proton)
    is added to every target that lacks it, with an edge naming the reaction folded in; and the target's own edges for
    the shared participants and its catalysis edges have the Human-GEM reaction added to their evidence, so the node
    cites both sources. A target must be a Reactome or curated reaction of this import; anything else raises.
    human_gem_species_on_a_store: {(ion name, store letter of ORGANELLE_CALCIUM_STORES): why}, a Human-GEM species
    whose base and compartment are a store's (Human-GEM v2.1.1's Ca2+[r]): its node is deleted and every edge it still
    carries, once the merges above have run, moves onto the store pool.
    reactome_reactions_left_out: {Reactome reaction id: (Human-GEM reaction ids that state the step, why)}, a Reactome
    reaction left out because Human-GEM states the step: it is dropped from the parsed exports with the species no kept
    reaction names, and each Human-GEM reaction named must be a reaction node of the graph, so the step is not left
    stated by neither source."""
    if membrane_potential_build not in MEMBRANE_POTENTIAL_BUILDS:
        raise ValueError(f"membrane_potential_build must be one of {MEMBRANE_POTENTIAL_BUILDS}, not {membrane_potential_build!r}")
    if membrane_potential_build == "pores_and_clamped_pools" and not pore_genes_by_ion:
        # Without the per-ion sets every single-ion pore would fail the ion-matched test, so the build would give
        # edges to the mixed-cation classes alone and look complete.
        raise ValueError("pores_and_clamped_pools needs pore_genes_by_ion, each ion's channel-term genes "
                         "(decision 9.129 (2)); without them no single-ion pore takes a conductance edge")
    pore_genes_by_ion = {ion: set(genes) for ion, genes in (pore_genes_by_ion or {}).items()}
    if membrane_potential_build == "pores_and_clamped_pools" and not pore_genes:
        # Without the pore set the build silently makes no conductance edge, which would look like item 35 with
        # reweighted pools rather than like item 37, and a graph built that way would carry the sign defect 9.112
        # found while appearing to be the build that repairs it. So it refuses instead.
        raise ValueError("pores_and_clamped_pools needs pore_genes, the genes annotated with GO:0005216; without "
                         "them no reaction is a pore and no conductance edge is made (amendment item 37)")
    ion_pool_aliases, catalysis_removed, entity_members_removed = dict(ion_pool_aliases), dict(catalysis_removed), dict(entity_members_removed)
    potential_is_computed = membrane_potential_build in ("computed_from_the_pools", "computed_beside_the_reactions",
                                                         "pores_and_clamped_pools")
    pores_tell_the_potential = membrane_potential_build == "pores_and_clamped_pools"
    # Amendment item 37a's structure (on main since 12 December 2026) belongs to the item-37 build alone: under the
    # other three the tables are ignored, as pore_genes is, so their graphs are reproduced as they were.
    if not pores_tell_the_potential:
        reaction_splits, pore_test_carriers, reaction_catalysts_removed = (), {}, {}
    reaction_splits, pore_test_carriers = tuple(reaction_splits), dict(pore_test_carriers)
    reaction_catalysts_removed = dict(reaction_catalysts_removed)
    split_of_reaction = validate_reaction_splits(reaction_splits)
    # 37a (vi): a catalyst classed as a carrier by its functional description is not a pore, whatever GO annotates
    carriers_named = [f"{gene} ({'annotated' if gene in set(pore_genes) else 'not annotated'} with GO:0005216): {why}"
                      for gene, why in sorted(pore_test_carriers.items())]
    pore_genes = set(pore_genes) - set(pore_test_carriers)
    pore_genes_by_ion = {ion: genes - set(pore_test_carriers) for ion, genes in pore_genes_by_ion.items()}
    # Under pores_and_clamped_pools a reaction still makes no changes_membrane_potential edge: what it makes is a
    # driving_force edge when it is a conductive pore. That does NOT keep the divisor at VM_c at 1, as an earlier
    # version of this comment said: the conductance edges enter the divisor like any other entering edge, which the
    # comment above MEMBRANE_POTENTIAL_BUILDS sets out with its measured size (amendment item 37).
    reactions_tell_the_potential = membrane_potential_build not in ("computed_from_the_pools", "pores_and_clamped_pools")
    species: dict[str, ReactomeSpecies] = {}
    reactions: dict[str, ReactomeReaction] = {}
    for text in sbml_texts:
        file_species, file_reactions = parse_reactome_sbml(text)
        species.update(file_species)
        reactions.update({reaction.reaction_id: reaction for reaction in file_reactions})
    # Decision 9.151, sheet No. 17: a Reactome reaction whose step a Human-GEM reaction states is left out, with the
    # species only it names, so the step is stated once
    reaction_node_ids = set(nodes.node_id[nodes.node_type == "reaction"])
    reactions_left_out, reactions_left_out_not_in_the_exports, dropped = [], [], []
    for reaction_id, (stated_by, why) in sorted(dict(reactome_reactions_left_out).items()):
        if reaction_id not in reactions:
            reactions_left_out_not_in_the_exports.append(reaction_id)
            continue
        if missing := sorted(set(stated_by) - reaction_node_ids):
            raise ValueError(f"Reactome reaction {reaction_id} is left out because {sorted(stated_by)} state its step, and the graph "
                             f"holds no reaction node {missing}; leaving it out would leave the step stated by neither source")
        dropped.append(reactions.pop(reaction_id))
        reactions_left_out.append(f"{reaction_id} ({dropped[-1].name}), stated by {', '.join(stated_by)}: {why}")
    if dropped:
        def named_by(reaction: ReactomeReaction) -> set[str]:
            return ({species_id for species_id, _ in reaction.reactants + reaction.products}
                    | set(reaction.catalysts) | set(reaction.stimulators) | set(reaction.inhibitors))
        still_named = set().union(*(named_by(reaction) for reaction in reactions.values()))
        for species_id in sorted(set().union(*(named_by(reaction) for reaction in dropped)) - still_named):
            species.pop(species_id, None)
    catalysts_removed_from_reactions = resolve_reaction_catalysts_removed(reaction_catalysts_removed, species, reactions, gene_of_uniprot)
    for row, why in catalysts_removed_from_reactions.items():
        if row in entity_members_removed:
            raise ValueError(f"{row[0]} -> {row[1]} is named by entity_members_removed and by reaction_catalysts_removed")
        entity_members_removed[row] = why
    existing = set(nodes.node_id)
    blank = {column: None for column in nodes.columns}
    new_nodes: dict[str, dict] = {}
    new_edges: list[dict] = []
    removed_edges: set[tuple[str, str, str]] = set()
    deleted_nodes: set[str] = {reaction for reaction in dict(replaced_human_gem_reactions) if reaction in set(nodes.node_id)}
    node_of_species: dict[str, str] = {}
    base_of_node: dict[str, str] = dict(zip(nodes.node_id, nodes.base_metabolite_id))
    letter_of_node: dict[str, str] = dict(zip(nodes.node_id, nodes.compartment.astype(str)))
    name_of_node: dict[str, str] = dict(zip(nodes.node_id, nodes.display_name.astype(str)))
    unmapped_small_molecules = set()
    ion_names = {base: name for name, base in ion_bases.items()}
    ion_set = set(ion_bases.values())
    driving_force_of_pool = dict(NEURONAL_POOL_DRIVING_FORCE)
    if potential_is_computed:
        driving_force_of_pool.update(POOLS_ADDED_BY_THE_COMPUTED_BUILD)
    driving_force_of_pool.update(ORGANELLE_CALCIUM_STORES)
    pools = {(ion_bases[name], letter): sign for (name, letter), sign in driving_force_of_pool.items() if name in ion_bases}
    store_pools = {(ion_bases[name], letter) for name, letter in ORGANELLE_CALCIUM_STORES if name in ion_bases}
    # the pool an ion entity without a pool of its own shares, on the compartments where that pool exists
    pool_of_alias = {(base, letter): neuronal_pool_id(alias, letter) for base, alias in ion_pool_aliases.items() for letter in ("c", "e") if (alias, letter) in pools}
    for base, alias in ion_pool_aliases.items():
        if base not in ion_set or alias not in ion_set:
            raise ValueError(f"ion_pool_aliases names {base} -> {alias}, and both must be ion bases")
    # (ion, compartment) -> (sign, weight) of the pool's edge into the potential under the computed build
    computed_edge = (clamped_pool_edge_weights() if pores_tell_the_potential
                     else driving_force_edge_weights() if potential_is_computed else {})

    def add_node(node_id: str, **values) -> None:
        if node_id not in existing and node_id not in new_nodes:
            new_nodes[node_id] = {**blank, "node_id": node_id, "degree": 0, **values}
            base_of_node[node_id] = values.get("base_metabolite_id")
            letter_of_node[node_id] = values.get("compartment")
            name_of_node[node_id] = values.get("display_name")

    def add_edge(source: str, target: str, relation: str, sign: float, evidence: str, weight: float = 1.0,
                 carried: dict | None = None) -> bool:
        """True when the edge was added; a reaction the curated set replaces gets no edges of its own.

        weight is the edge's own strength, read by the encoder as sign x weight. It is 1 for every edge but the
        driving-force edges of the computed membrane-potential build, whose weights come from a physical law.
        carried is a row of the input edge table whose other columns the new edge keeps, its stoichiometric_coefficient
        among them; the arguments above take the place of its ends, relation, sign, evidence and weight. Only a
        Human-GEM pore edge turned round to the flux at rest is re-added this way (reorient_ion_participants below);
        every other edge made here leaves the input table's extra columns empty. The edges a population node of a split
        Human-GEM reaction copies from the reaction (amendment item 37a) do not pass through here: they are appended
        whole, every column kept, and a pore's are turned in place like any other new edge."""
        if source in deleted_nodes or target in deleted_nodes:
            return False
        new_edges.append({**(carried or {}), "source_id": source, "target_id": target, "relation_type": relation,
                          "sign": sign, "evidence_source": evidence, "weight": weight})
        return True

    add_node(MEMBRANE_POTENTIAL_NODE, node_type="membrane_potential", display_name="neuronal membrane potential", compartment="c", is_currency=False)
    for (base, letter), driving_force_sign in pools.items():
        pool = neuronal_pool_id(base, letter)
        kind = "neuronal store" if (base, letter) in store_pools else "neuronal pool"
        add_node(pool, node_type="metabolite", display_name=f"{ion_names[base]} ({kind}, {COMPARTMENT_WORDS[letter]})", compartment=letter,
                 base_metabolite_id=base, is_currency=False, in_metabolic_layer=False)
        if not driving_force_sign:
            continue
        if potential_is_computed:
            sign, weight = computed_edge[(ion_names[base], letter)]
            # A pool of weight 0 gets no edge, which is how the three extracellular pools leave the potential
            # under pores_and_clamped_pools (decision 9.112, ruled 7 November 2026). The check must come before
            # the sign check below, because a zero weight carries no sign and the table still says 1 or -1.
            if not weight:
                continue
            if sign != driving_force_sign:
                raise ValueError(f"the computed weight of the {ion_names[base]} {letter} pool has sign {sign}, and the table says {driving_force_sign}")
            add_edge(pool, MEMBRANE_POTENTIAL_NODE, "driving_force", sign,
                     ("pump-clamped pool sensitivity times the linearised parallel-conductance coefficient "
                      "(amendment item 37, docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md)"
                      if pores_tell_the_potential else
                      "share of the resting leak conductance times RT/zF, linearised parallel-conductance equation "
                      "(docs/membrane_potential_constants.md)"), weight)
        else:
            add_edge(pool, MEMBRANE_POTENTIAL_NODE, "driving_force", driving_force_sign, "Nernst potential of the ion")
    sensor_edges = 0
    for (name, letter), (sensor_genes, evidence) in STORE_SENSORS.items():
        if (ion_bases.get(name), letter) not in pools:
            continue
        for gene in sensor_genes:
            add_node(f"GENE:{gene}", node_type="gene", display_name=gene, gene_symbol=gene, in_metabolic_layer=False)
            sensor_edges += add_edge(neuronal_pool_id(ion_bases[name], letter), f"GENE:{gene}", "inhibits", -1.0, evidence)

    members_removed = []
    for species_id, entity in species.items():
        letter = compartment_letter(entity.compartment)
        if entity.kind in SMALL_MOLECULE_KINDS or (entity.chebi_ids and not entity.uniprot_ids):
            chebi_id = entity.chebi_ids[0] if entity.chebi_ids else None
            base = map_chebi_to_human_gem(chebi_id) if chebi_id else None
            if base is None:
                unmapped_small_molecules.add(f"{chebi_id} {entity.name}" if chebi_id else entity.name)
                base = (chebi_id or f"RCTSM{species_id.split('_')[-1]}").replace(":", "")
            node_id = neuronal_pool_id(base, letter) if (base, letter) in pools else f"{base}{letter}"
            add_node(node_id, node_type="metabolite", display_name=entity.name, compartment=letter, base_metabolite_id=base, is_currency=False, in_metabolic_layer=True)
            node_of_species[species_id] = node_id
        else:
            node_id = f"RCTE_{species_id.split('_')[-1]}"
            add_node(node_id, node_type="protein_entity", display_name=entity.name, compartment=letter, is_currency=False)
            node_of_species[species_id] = node_id
            for gene in sorted({gene_of_uniprot[accession] for accession in entity.uniprot_ids if accession in gene_of_uniprot}):
                add_node(f"GENE:{gene}", node_type="gene", display_name=gene, gene_symbol=gene, in_metabolic_layer=False)
                if (gene, node_id) in entity_members_removed:
                    members_removed.append(f"{gene} -> {node_id} ({entity.name}): {entity_members_removed[(gene, node_id)]}")
                    continue
                add_edge(f"GENE:{gene}", node_id, "member_of", 1.0, "Reactome entity member")
    missing_members = [f"{gene} -> {entity}" for gene, entity in entity_members_removed if not any(line.startswith(f"{gene} -> {entity} ") for line in members_removed)]
    if missing_members:
        raise ValueError(f"entity_members_removed names members Reactome does not give these entities: {missing_members}")

    genes_of_node: dict[str, set[str]] = defaultdict(set)
    for edge in new_edges:
        if edge["relation_type"] == "member_of":
            genes_of_node[edge["target_id"]].add(edge["source_id"][5:])

    # reaction node -> (participants, catalyst genes, reactant nodes, product nodes, source)
    reaction_records: dict[str, tuple[list, set[str], list[str], list[str], str]] = {}
    for reaction_id, reaction in reactions.items():
        node_id = f"RCT_{reaction_id}"
        reactant_nodes = [node_of_species[s] for s, _ in reaction.reactants if s in node_of_species]
        product_nodes = [node_of_species[s] for s, _ in reaction.products if s in node_of_species]
        letters = {letter_of_node.get(node) for node in reactant_nodes + product_nodes}
        add_node(node_id, node_type="reaction", display_name=reaction.name, compartment=";".join(sorted(letter for letter in letters if letter)),
                 is_transport=len(letters) > 1, reversible=False, subsystem="Reactome", is_currency=False)
        for species_id, _ in reaction.reactants:
            if species_id in node_of_species:
                add_edge(node_of_species[species_id], node_id, "substrate_of", 1.0, "Reactome")
        for species_id, _ in reaction.products:
            if species_id in node_of_species:
                add_edge(node_id, node_of_species[species_id], "product_of", 1.0, "Reactome")
        for relation, sign, species_ids in (("catalyzed_by", 1.0, reaction.catalysts), ("activates", 1.0, reaction.stimulators), ("inhibits", -1.0, reaction.inhibitors)):
            for species_id in species_ids:
                if species_id in node_of_species:
                    add_edge(node_of_species[species_id], node_id, relation, sign, "Reactome regulator")
        participants = [("in", base_of_node.get(node_of_species[s]), letter_of_node.get(node_of_species[s]), n) for s, n in reaction.reactants if s in node_of_species]
        participants += [("out", base_of_node.get(node_of_species[s]), letter_of_node.get(node_of_species[s]), n) for s, n in reaction.products if s in node_of_species]
        catalyst_genes = set().union(*(genes_of_node.get(node_of_species.get(s), set()) for s in reaction.catalysts)) if reaction.catalysts else set()
        reaction_records[node_id] = (participants, catalyst_genes, reactant_nodes, product_nodes, "Reactome")

    def on_a_pool(node: str) -> str:
        """A curated reaction's metabolite id, moved to the neuronal pool when one exists for that ion and side.

        A curated reaction names graph node ids, and the set was written when the only pools were cytosolic Na+, K+,
        Cl-, Ca2+ and extracellular K+, so its other extracellular ions name the generic metabolite. That node is a
        currency metabolite, which receives a signal and does not pass it on, so the extracellular side of a sodium
        current went nowhere. Under the computed build, where extracellular sodium and chloride are pools of their own,
        the id moves to the pool; under every build the organelle side of a calcium channel moves to its store. The
        cytosolic side is left as written: a curated reaction names the cytosolic pool when it means it
        (NEURON_MAM02519c) and the currency metabolite when it does not, as the counter-ion currents do, whose rate is
        set by the release they balance and not by the cytosolic potassium content."""
        base, letter = str(node)[:-1], str(node)[-1]
        return neuronal_pool_id(base, letter) if letter != "c" and (base, letter) in pools else node

    curated_reactions = [dataclasses.replace(curated, substrates=tuple(on_a_pool(node) for node in curated.substrates),
                                             products=tuple(on_a_pool(node) for node in curated.products))
                         for curated in curated_reactions]

    def kept_ion_bases(population: PopulationNode) -> set[str] | None:
        """The ion base ids a population node keeps the participants of, or None for every participant."""
        if population.ions_kept is None:
            return None
        unknown = [ion for ion in population.ions_kept if ion not in ion_bases]
        if unknown:
            raise ValueError(f"{population.node_id}: ions_kept names {unknown}, which are not ions of this build")
        return {ion_bases[ion] for ion in population.ions_kept}

    def check_split_catalysts(split: ReactionSplit, catalysts: set[str]) -> None:
        """The populations' catalysts together must be the reaction's: a gene left on no node, or a node given a gene
        the reaction does not hold, means the source has moved since the row was written."""
        named = set().union(*(set(population.catalysts) for population in split.populations))
        if named != set(catalysts):
            raise ValueError(f"the split of {split.reaction_id} names catalysts {sorted(named)}, and the reaction holds "
                             f"{sorted(catalysts)}; every catalyst must be on a population node and no other")

    # Amendment item 37a (ii) and (v), for the curated reactions: each population becomes a curated reaction of its
    # own with the parent's chemistry and the catalysts that assemble it (pores_and_clamped_pools only; the table is
    # empty under the other builds).
    population_splits: dict[str, list[str]] = {}
    stated_pore_class: dict[str, str] = {}
    conductance_flag_of_node: dict[str, str] = {}  # PopulationNode.conductance_flag, by node
    curated_ids = {curated.reaction_id for curated in curated_reactions}
    split_curated: list[CuratedReaction] = []
    for curated in curated_reactions:
        split = split_of_reaction.get(curated.reaction_id)
        if split is None:
            split_curated.append(curated)
            continue
        check_split_catalysts(split, set(curated.catalysts))
        for population in split.populations:
            if population.node_id != curated.reaction_id and population.node_id in curated_ids:
                raise ValueError(f"{population.node_id} is already a curated reaction")
            bases = kept_ion_bases(population)

            def kept(node: str) -> bool:
                return bases is None or (base_of_node.get(node) or str(node)[:-1]) in bases

            split_curated.append(dataclasses.replace(
                curated, reaction_id=population.node_id, display_name=population.display_name or curated.display_name,
                substrates=tuple(node for node in curated.substrates if kept(node)),
                products=tuple(node for node in curated.products if kept(node)),
                catalysts=tuple(population.catalysts),
                evidence=f"{curated.evidence}; population of {curated.reaction_id} (amendment item 37a): {population.why}"))
            if population.pore_class is not None:
                stated_pore_class[population.node_id] = population.pore_class
            if population.conductance_flag is not None:
                conductance_flag_of_node[population.node_id] = population.conductance_flag
        population_splits[curated.reaction_id] = [population.node_id for population in split.populations]
    curated_reactions = split_curated
    curated_membrane_signs: dict[str, float] = {}
    for curated in curated_reactions:
        for node in curated.substrates + curated.products:  # a compartment copy of a metabolite the base graph lacks (a transmitter in the vesicle lumen)
            if node not in existing and node not in new_nodes:
                add_node(node, node_type="metabolite", display_name=name_of_node.get(f"{node[:-1]}c", node[:-1]), compartment=node[-1],
                         base_metabolite_id=node[:-1], is_currency=False, in_metabolic_layer=True)
        add_node(curated.reaction_id, node_type="reaction", display_name=curated.display_name,
                 compartment=";".join(sorted({letter_of_node.get(node) for node in curated.substrates + curated.products} - {None})),
                 is_transport=len({letter_of_node.get(node) for node in curated.substrates + curated.products}) > 1, reversible=False, subsystem="Curated neurotransmission", is_currency=False)
        for node in curated.substrates:
            add_edge(node, curated.reaction_id, "substrate_of", 1.0, curated.evidence)
        for node in curated.products:
            add_edge(curated.reaction_id, node, "product_of", 1.0, curated.evidence)
        for gene in curated.catalysts:
            add_node(f"GENE:{gene}", node_type="gene", display_name=gene, gene_symbol=gene, in_metabolic_layer=False)
            add_edge(f"GENE:{gene}", curated.reaction_id, curated.catalysis_relation, 1.0, curated.evidence)
        for gene in curated.activators:
            if gene in curated.catalysts:
                raise ValueError(f"{curated.reaction_id}: {gene} is listed as a catalyst and as an activator")
            add_node(f"GENE:{gene}", node_type="gene", display_name=gene, gene_symbol=gene, in_metabolic_layer=False)
            add_edge(f"GENE:{gene}", curated.reaction_id, "activates", 1.0, curated.evidence)
        participants = [("in", base_of_node.get(node), letter_of_node.get(node), 1.0) for node in curated.substrates]
        participants += [("out", base_of_node.get(node), letter_of_node.get(node), 1.0) for node in curated.products]
        reaction_records[curated.reaction_id] = (participants, set(curated.catalysts), list(curated.substrates), list(curated.products), "curated")
        if curated.membrane_potential_sign is not None:
            curated_membrane_signs[curated.reaction_id] = curated.membrane_potential_sign
    for curated in curated_reactions:  # after every reaction node exists, since a target may be curated further down the list
        for target in curated.activates_reactions:
            if target not in reaction_records or target in deleted_nodes:
                raise ValueError(f"{curated.reaction_id} activates {target}, which is not a reaction node of the graph")
            add_edge(curated.reaction_id, target, "activates", 1.0, curated.evidence)

    # Human-GEM: the vesicular shortcuts go, brain-expressed ion transport joins the electrical layer
    catalysts_of: dict[str, set[str]] = defaultdict(set)
    for source, target, relation in zip(edges.source_id, edges.target_id, edges.relation_type):
        if relation == "catalyzed_by" and str(source).startswith("GENE:"):
            catalysts_of[target].add(source[5:])
    shortcuts_deleted, shortcut_catalysis_removed, misplaced_catalysis_removed = [], [], []
    for (gene, reaction_node), why in catalysis_removed.items():
        if gene not in catalysts_of.get(reaction_node, set()):
            raise ValueError(f"catalysis_removed names {gene} -> {reaction_node}, which the graph does not hold")
        removed_edges.add((f"GENE:{gene}", reaction_node, "catalyzed_by"))
        catalysts_of[reaction_node] = catalysts_of[reaction_node] - {gene}
        misplaced_catalysis_removed.append(f"{gene} -> {reaction_node} ({name_of_node.get(reaction_node)}): {why}")
    for reaction_node, genes in catalysts_of.items():
        if not (genes & set(vesicular_transporter_genes) and {"c", "e"} <= set(str(letter_of_node.get(reaction_node, "")).split(";"))):
            continue
        if genes <= set(vesicular_transporter_genes):
            # the reaction exists only as the shortcut, so it goes with every edge it has: dropping the catalysis alone
            # would leave an uncatalysed route from the cytosol to the extracellular space, which still skips the vesicle
            deleted_nodes.add(reaction_node)
            shortcuts_deleted.append(f"{reaction_node} ({name_of_node.get(reaction_node)}), catalysed by {', '.join(sorted(genes))}")
        else:  # a reaction a non-vesicular transporter also carries: only the vesicular catalysis goes
            for gene in sorted(genes & set(vesicular_transporter_genes)):
                removed_edges.add((f"GENE:{gene}", reaction_node, "catalyzed_by"))
                shortcut_catalysis_removed.append(f"{gene} -> {reaction_node} ({name_of_node.get(reaction_node)})")
            catalysts_of[reaction_node] = genes - set(vesicular_transporter_genes)
    # Decision 9.151, sheet Nos. 24 to 27 (the owner, 8 December 2026: "I don't mean have two nodes in the graph. I meant
    # have one node based on the two sources obviously.", read as one merged reaction node per shared step, sheet No.
    # 78): each Human-GEM reaction of human_gem_reactions_merged is folded into its targets (the docstring says how) and
    # deleted, before the splits below, which refuse a reaction deleted here.
    human_gem_participants = dict(human_gem_participants)
    edge_index_of_new: dict[tuple[str, str, str], int] = {}
    for index, edge in enumerate(new_edges):
        edge_index_of_new.setdefault((edge["source_id"], edge["target_id"], edge["relation_type"]), index)

    def cite_on_edge(key: tuple[str, str, str], citation: str) -> None:
        index = edge_index_of_new.get(key)
        if index is not None and citation not in new_edges[index]["evidence_source"]:
            new_edges[index]["evidence_source"] = f"{new_edges[index]['evidence_source']}; {citation}"

    human_gem_reactions_merged = dict(human_gem_reactions_merged)
    merged_into, merged_not_in_the_graph, merged_participants_added = {}, [], []
    for reaction_id, (targets, why) in sorted(human_gem_reactions_merged.items()):
        if reaction_id not in existing:
            merged_not_in_the_graph.append(reaction_id)
            continue
        if reaction_id not in reaction_node_ids or reaction_id in deleted_nodes:
            raise ValueError(f"human_gem_reactions_merged names {reaction_id}, which is not a reaction node the import keeps")
        for target in targets:
            if target not in reaction_records or target in existing or target in deleted_nodes:
                raise ValueError(f"{reaction_id} is folded into {target}, which is not a Reactome or curated reaction of this import")
        genes = catalysts_of.get(reaction_id, set())
        if unplaced := sorted(genes - set().union(*(reaction_records[target][1] for target in targets))):
            raise ValueError(f"{reaction_id} is folded into {list(targets)}, and none of them is catalysed by {unplaced}")
        citation = f"also Human-GEM {reaction_id}, folded into this node ({why})"
        incident = [row for row in edges[(edges.source_id == reaction_id) | (edges.target_id == reaction_id)].to_dict("records")
                    if (row["source_id"], row["target_id"], row["relation_type"]) not in removed_edges]
        for row in incident:
            relation = row["relation_type"]
            if relation == "catalyzed_by" and str(row["source_id"]).startswith("GENE:"):
                continue  # placed above; each target's own catalysis is cited below
            if not ((relation == "substrate_of" and row["target_id"] == reaction_id) or (relation == "product_of" and row["source_id"] == reaction_id)):
                raise ValueError(f"{reaction_id} carries a {relation} edge ({row['source_id']} -> {row['target_id']}), which a merge cannot place")
            node = row["source_id"] if relation == "substrate_of" else row["target_id"]
            base, letter = base_of_node.get(node), letter_of_node.get(node)
            pool = neuronal_pool_id(base, letter) if (base, letter) in pools else None
            for target in targets:
                substrates, products = reaction_records[target][2], reaction_records[target][3]
                same_side, other_side = (substrates, products) if relation == "substrate_of" else (products, substrates)
                held = pool if pool is not None else node
                if held in other_side:
                    raise ValueError(f"{reaction_id} and {target} hold {held} on opposite sides")
                key = (held, target, relation) if relation == "substrate_of" else (target, held, relation)
                if held in same_side:
                    cite_on_edge(key, citation)
                elif pool is not None:
                    raise ValueError(f"{reaction_id} moves {node}, whose pool {pool} is not a {'substrate' if relation == 'substrate_of' else 'product'} "
                                     f"of {target}; a merge cannot place it")
                else:
                    if add_edge(*key[:2], relation, 1.0, f"Human-GEM {reaction_id}, folded into {target} ({why})"):
                        same_side.append(node)
                        edge_index_of_new.setdefault(key, len(new_edges) - 1)
                        merged_participants_added.append(f"{node} {'->' if relation == 'substrate_of' else '<-'} {target} (from {reaction_id})")
        for target in targets:
            named = sorted(genes & reaction_records[target][1])
            for key in [key for key in edge_index_of_new if key[1] == target and key[2] in ("catalyzed_by",)]:
                cite_on_edge(key, f"also Human-GEM {reaction_id}, which names {', '.join(named) or 'none of its genes'} for this step ({why})")
        deleted_nodes.add(reaction_id)
        human_gem_participants.pop(reaction_id, None)
        merged_into[reaction_id] = f"folded into {', '.join(targets)}: {why}"
    # Decision 9.151, sheet No. 24 and the record's finding F3: a Human-GEM species on a store's compartment (Ca2+[r],
    # which Human-GEM v2.1.1 adds) is the store pool, so its node goes and its remaining edges move onto the pool
    store_species_moved, store_species_not_in_the_graph = {}, []
    for (name, letter), why in sorted(dict(human_gem_species_on_a_store).items()):
        if (name, letter) not in ORGANELLE_CALCIUM_STORES or name not in ion_bases:
            raise ValueError(f"human_gem_species_on_a_store names {name}[{letter}], which is not a store of ORGANELLE_CALCIUM_STORES")
        node, pool = f"{ion_bases[name]}{letter}", neuronal_pool_id(ion_bases[name], letter)
        if node not in existing:
            store_species_not_in_the_graph.append(node)
            continue
        moved_relations: dict[str, int] = defaultdict(int)
        for row in edges[(edges.source_id == node) | (edges.target_id == node)].to_dict("records"):
            key = (row["source_id"], row["target_id"], row["relation_type"])
            if key in removed_edges or row["source_id"] in deleted_nodes or row["target_id"] in deleted_nodes:
                continue
            removed_edges.add(key)
            moved = add_edge(pool if row["source_id"] == node else row["source_id"], pool if row["target_id"] == node else row["target_id"],
                             row["relation_type"], row["sign"], f"{row['evidence_source']}; Human-GEM's {name}[{letter}] on the store pool ({why})",
                             1.0 if pd.isna(row.get("weight", 1.0)) else row.get("weight", 1.0), carried=row)
            moved_relations[row["relation_type"]] += moved
        deleted_nodes.add(node)
        store_species_moved[node] = f"onto {pool}, {dict(sorted(moved_relations.items())) or 'no edge left to move'}: {why}"
    # Amendment item 37a (ii) and (v), for a reaction of the base graph (Human-GEM's): each population node takes a
    # copy of every edge of the reaction except the catalysis of the genes that do not assemble it and, for a node
    # that keeps some ions only, the participants it does not carry. A population whose node_id is the reaction's own
    # keeps the reaction and loses those edges; when none does, the reaction is deleted with its edges.
    # A population node's gene rule and brain expression are its own catalysts', not the reaction's: the rule is what
    # the reaction's descriptors and cell-class weights are evaluated from (restrict_gene_rule), and the expression
    # (brain_median_tpm_max, brain_expression_known) is the largest over its catalysts, the rule that
    # graph/build_physiology_graph.propagate_brain_expression_to_reactions applies to a reaction; its brain_expressed is
    # True when any of its own catalysts carries it, the rule that function applies to a reaction since 12 December 2026
    # (decision 9.169). On a base graph that carries the expression columns, experiments/build_neuronal_graph_variant.py
    # attaches them again to its finished table (amendment item 37b, build_physiology_graph.attach_expression_values),
    # which writes every reaction's value and flag, a population node's included, from the catalysis edges that table
    # holds, a population node's being those of its own catalysts, and adds hpa_brain_region_max. Until 12 December 2026
    # that function read each catalyzed_by edge the wrong way round and gave no reaction a value or the flag (decision
    # 9.169), and the variant did not call it, so in a graph this import wrote before then over a base graph of
    # build_physiology_graph, the population nodes of a split Human-GEM reaction were the only reaction nodes that
    # carried a value.
    # The node's other columns are the reaction's (a new node copies them, its node_id and display_name aside, and the
    # degree of every node is counted again at the end). The rule (where the reaction has one) and the expression are
    # written over the node table at the end, for a population that keeps the reaction as for a new node.
    base_nodes = nodes.set_index("node_id", drop=False)
    split_node_values: dict[str, dict] = {}
    rule_tokens_of_gene = ({gene: {gene, ensembl} for gene, ensembl in zip(nodes.node_id, nodes.ensembl_gene_id) if isinstance(ensembl, str)}
                           if "ensembl_gene_id" in nodes.columns else {})
    for reaction_id, split in split_of_reaction.items():
        if reaction_id in population_splits:
            continue  # a curated reaction, split above
        if reaction_id not in base_nodes.index or base_nodes.loc[reaction_id, "node_type"] != "reaction" or reaction_id in deleted_nodes:
            raise ValueError(f"the split of {reaction_id} names a reaction that is not a reaction node of the graph")
        check_split_catalysts(split, catalysts_of.get(reaction_id, set()))
        incident = [row for row in edges[(edges.source_id == reaction_id) | (edges.target_id == reaction_id)].to_dict("records")
                    if (row["source_id"], row["target_id"], row["relation_type"]) not in removed_edges]
        parent_participants = human_gem_participants.get(reaction_id, [])
        kept_by_a_population = False
        for population in split.populations:
            bases, genes = kept_ion_bases(population), set(population.catalysts)

            def belongs(row: dict) -> bool:
                other = row["target_id"] if row["source_id"] == reaction_id else row["source_id"]
                if row["relation_type"] == "catalyzed_by" and str(other).startswith("GENE:"):
                    return other[5:] in genes
                if row["relation_type"] in ("substrate_of", "product_of") and bases is not None:
                    return base_of_node.get(other) in bases
                return True

            participants = [entry for entry in parent_participants if bases is None or entry[1] in bases]
            if population.node_id == reaction_id:
                kept_by_a_population = True
                removed_edges.update((row["source_id"], row["target_id"], row["relation_type"]) for row in incident if not belongs(row))
            else:
                if population.node_id in existing or population.node_id in new_nodes:
                    raise ValueError(f"{population.node_id} is already a node of the graph")
                values = {column: value for column, value in base_nodes.loc[reaction_id].to_dict().items()
                          if column not in ("node_id", "degree")}
                add_node(population.node_id, **{**values, "display_name": population.display_name or f"{values.get('display_name')} ({population.node_id})"})
                for row in incident:
                    if belongs(row) and row["source_id"] not in deleted_nodes and row["target_id"] not in deleted_nodes:
                        copied = {**row, "source_id": population.node_id if row["source_id"] == reaction_id else row["source_id"],
                                  "target_id": population.node_id if row["target_id"] == reaction_id else row["target_id"]}
                        copied["weight"] = 1.0 if pd.isna(row.get("weight", 1.0)) else row.get("weight", 1.0)
                        new_edges.append(copied)
            values_of_node: dict = {}
            if "gene_reaction_rule" in nodes.columns and isinstance(base_nodes.loc[reaction_id, "gene_reaction_rule"], str) \
                    and base_nodes.loc[reaction_id, "gene_reaction_rule"]:
                kept_tokens = set(genes).union(*(rule_tokens_of_gene.get(f"GENE:{gene}", set()) for gene in genes))
                rule = restrict_gene_rule(base_nodes.loc[reaction_id, "gene_reaction_rule"], kept_tokens)
                if not rule:
                    raise ValueError(f"the gene rule of {reaction_id} holds no alternative that {population.node_id}'s catalysts "
                                     f"{sorted(genes)} carry out")
                values_of_node["gene_reaction_rule"] = rule
            if "brain_median_tpm_max" in nodes.columns:
                expression = pd.to_numeric(base_nodes.reindex([f"GENE:{gene}" for gene in genes]).brain_median_tpm_max, errors="coerce")
                values_of_node["brain_median_tpm_max"] = expression.max() if expression.notna().any() else float("nan")
                if "brain_expression_known" in nodes.columns:
                    values_of_node["brain_expression_known"] = bool(expression.notna().any())
            if "brain_expressed" in nodes.columns:  # decision 9.169's rule, on the population's own catalysts
                flags = base_nodes.reindex([f"GENE:{gene}" for gene in genes]).brain_expressed
                values_of_node["brain_expressed"] = bool(flags.eq(True).any())  # unknown reads as not expressed
            split_node_values[population.node_id] = values_of_node
            catalysts_of[population.node_id] = genes
            if participants:
                human_gem_participants[population.node_id] = participants
            else:  # a population that moves no tracked ion takes no part in the electrical pass
                human_gem_participants.pop(population.node_id, None)
            if population.pore_class is not None:
                stated_pore_class[population.node_id] = population.pore_class
            if population.conductance_flag is not None:
                conductance_flag_of_node[population.node_id] = population.conductance_flag
        if not kept_by_a_population:
            deleted_nodes.add(reaction_id)
            human_gem_participants.pop(reaction_id, None)
        population_splits[reaction_id] = [population.node_id for population in split.populations]
    # A deleted reaction (one the curated set replaces, a vesicular shortcut, a split reaction no population keeps) is
    # passed over: its edges would be refused, and since 12 December 2026 it would otherwise be read for its class and
    # listed in the summary as a pore it is not, MAR01527's catalysts assembling three classes.
    for reaction_id, participants in human_gem_participants.items():
        genes = catalysts_of.get(reaction_id, set())
        if reaction_id in letter_of_node and reaction_id not in deleted_nodes and genes & brain_expressed_genes:
            reaction_records[reaction_id] = (participants, genes, [], [], "Human-GEM")

    membrane_edges, pool_edges, gating_edges = defaultdict(int), 0, defaultdict(int)
    conductance_edges, pores_unclassified, carriers_excluded = defaultdict(int), [], []
    pores_assembling_several_classes, classes_beside_unclassed_pore_catalysts = [], []
    population_nodes_with_a_flagged_conductance, flagged_nodes_with_an_edge = [], set()
    pores_reoriented, pores_unsettled = [], []
    human_gem_edges_turned: list[tuple[str, str, str]] = []  # input-table rows removed as written and added back turned
    # Construction (c) of decision 9.112, as corrected by decision 9.129 (iii), under pores_and_clamped_pools alone: a
    # pore's ion moves the way the electrochemistry sends it at rest, sign(z_i (V_rest - E_i))
    # (graph/membrane_potential.pore_ion_flux_sign), and not the way the source writes it. Row 9.112 names the six
    # chloride channels Reactome writes as efflux and RCT_1296046 written as influx. Until 6 December 2026 no build
    # called pore_ion_flux_sign, so such a pore loaded its pools the way it was written under every build. Where the
    # written direction of an ion and its flux disagree, that ion's substrate_of and product_of edges on the reaction
    # are swapped (the reaction is re-oriented, so the encoder's reading of the two relations, mass action from the
    # substrate and depletion of it, production into the product, is kept as it is), and the changes_ion_pool edges
    # take the flux direction. These indices find a reaction's participant edges: Reactome's, the curated set's and
    # the copies a population node of a split Human-GEM reaction takes under a new id (amendment item 37a) were added
    # above, the rest of Human-GEM's are in the input table. reaction_records keeps the participants as written; the
    # release rule below is all that reads them after this pass.
    participant_edges_of_reaction: dict[str, list[int]] = defaultdict(list)
    input_participant_edges = edges.iloc[0:0]
    reversible_reactions: set[str] = set()
    if pores_tell_the_potential:
        for index, edge in enumerate(new_edges):
            if edge["relation_type"] == "substrate_of":
                participant_edges_of_reaction[edge["target_id"]].append(index)
            elif edge["relation_type"] == "product_of":
                participant_edges_of_reaction[edge["source_id"]].append(index)
        input_participant_edges = edges[edges.relation_type.isin(("substrate_of", "product_of"))]
        if "reversible" in nodes.columns:  # Reactome and curated reactions are built irreversible
            reversible_reactions = set(nodes.node_id[nodes.reversible.astype("boolean").fillna(False).astype(bool)])
            # A population node of a split Human-GEM reaction (amendment item 37a) carries the reaction's chemistry, so
            # it is reversible when the reaction is, and is refused below as the reaction would be. Its node id is new,
            # so the input table alone does not say so.
            reversible_reactions |= {node for reaction_id, population_nodes in population_splits.items()
                                     if reaction_id in reversible_reactions for node in population_nodes}

    def pore_flux_inward_signs(reaction_node: str, participants: list, moved: dict[str, float]) -> dict[str, float] | None:
        """{ion base: +1 when the pore's ion enters the cytosol at rest, -1 when it leaves}, or None, with the reason
        recorded, for a pore the ruled rule does not settle. Neither decision 9.112 (c) nor 9.129 (iii) says how to
        orient a reversible pore, a pore that moves one ion both ways across the plasma membrane, or a pore that moves
        an ion with no registered charge and concentrations (magnesium), so the build refuses these below rather than
        choosing a direction for them."""
        problems = []
        if reaction_node in reversible_reactions:
            problems.append("is reversible")
        for base in sorted(ion_set):
            def amount(role: str, letter: str) -> float:
                return sum(stoichiometry for row_role, row_base, row_letter, stoichiometry in participants
                           if row_role == role and row_base == base and row_letter == letter)
            if min(amount("in", "e"), amount("out", "c")) > 0 and min(amount("in", "c"), amount("out", "e")) > 0:
                problems.append(f"moves {ion_names[ion_pool_aliases.get(base, base)]} both ways across the plasma membrane")
        signs = {}
        for base in sorted(moved):
            ion = ion_names[ion_pool_aliases.get(base, base)]
            if ion in ION_CHARGE and all((ion, letter) in RESTING_CONCENTRATION_MILLIMOLAR for letter in ("c", "e")):
                signs[base] = -pore_ion_flux_sign(ion)  # pore_ion_flux_sign is -1 for inward
            else:
                problems.append(f"moves {ion}, which has no registered charge and concentrations")
        if problems:
            pores_unsettled.append(f"{reaction_node} ({name_of_node.get(reaction_node)}): {'; '.join(problems)}")
            return None
        return signs

    def reorient_ion_participants(reaction_node: str, base: str, source: str) -> None:
        """Swap the reaction's substrate_of and product_of edges on the plasma-membrane sides of one ion base. An edge
        added above is turned in place, the copies a population node of a split Human-GEM reaction takes under a new id
        (amendment item 37a) among them; a Human-GEM edge of the input table (a reaction's own, the population that
        keeps a split reaction's id included) is removed and added back turned round with every other column it
        carries, its stoichiometric_coefficient among them, and is listed in human_gem_edges_turned, which the summary
        counts."""
        note = "; re-oriented to the pore's flux at rest, sign(z (V_rest - E)) (decisions 9.112 (c) and 9.129 (iii))"
        other_relation = {"substrate_of": "product_of", "product_of": "substrate_of"}
        for index in participant_edges_of_reaction.get(reaction_node, ()):
            edge = new_edges[index]
            participant = edge["source_id"] if edge["relation_type"] == "substrate_of" else edge["target_id"]
            if base_of_node.get(participant) == base and letter_of_node.get(participant) in ("c", "e"):
                edge["source_id"], edge["target_id"] = edge["target_id"], edge["source_id"]
                edge["relation_type"] = other_relation[edge["relation_type"]]
                edge["evidence_source"] = f"{edge['evidence_source']}{note}"
        if source != "Human-GEM":
            return
        rows = input_participant_edges[((input_participant_edges.relation_type == "substrate_of")
                                        & (input_participant_edges.target_id == reaction_node))
                                       | ((input_participant_edges.relation_type == "product_of")
                                          & (input_participant_edges.source_id == reaction_node))]
        for row in rows.to_dict("records"):
            edge_source, edge_target, relation = row["source_id"], row["target_id"], row["relation_type"]
            participant = edge_source if relation == "substrate_of" else edge_target
            if base_of_node.get(participant) == base and letter_of_node.get(participant) in ("c", "e"):
                removed_edges.add((edge_source, edge_target, relation))
                human_gem_edges_turned.append((edge_source, edge_target, relation))
                add_edge(edge_target, edge_source, other_relation[relation], row["sign"],
                         f"{row['evidence_source']}{note}", row.get("weight", 1.0), carried=row)

    for reaction_node, (participants, catalyst_genes, _, _, source) in reaction_records.items():
        moved = ions_moved_inward(participants, ion_set)
        flux_inward_sign: dict[str, float] = {}  # filled for a pore under pores_and_clamped_pools alone
        inward_charge = sum(ion_charges.get(base, 0) * amount for base, amount in moved.items())
        curated_sign = curated_membrane_signs.get(reaction_node)
        sign = curated_sign if curated_sign is not None else (1.0 if inward_charge > 0 else -1.0)
        evidence = ("net current of a channel permeable to more than one ion (curated)" if curated_sign is not None
                    else f"net charge across the plasma membrane ({source})")
        # Under computed_from_the_pools and pores_and_clamped_pools the reaction makes no changes_membrane_potential
        # edge: it moves an ion, and the ions set the potential through their pools. Under pores_and_clamped_pools a
        # conductive pore also reaches VM_c directly, through its own driving_force conductance edge below; under
        # computed_from_the_pools no reaction does. Until 6 December 2026 this comment went on "348 of the 405
        # reactions that carried such an edge already move a tracked pool, and the rest reach a pool through their own
        # substrate and product edges, so nothing is lost but the 405-way mean". Decision 9.112 found that wrong on
        # 4 November 2026: the pool route carries the opposite of the electrical sign for 376 of the 382 reactions
        # that reach a driving-force pool with both signs nonzero (its recount on the graph of that day), which is
        # what those conductance edges are for.
        if reactions_tell_the_potential and (curated_sign is not None or inward_charge) and add_edge(
                reaction_node, MEMBRANE_POTENTIAL_NODE, "changes_membrane_potential", sign, evidence):
            membrane_edges[source] += 1
        # The conductance edge of amendment item 37: a conductive pore reaches VM_c directly, under driving_force,
        # with the sign of E - V_rest rather than the sign of the charge it moves. The pore test is GO:0005216 on a
        # catalysing gene AND either a named mixed-cation class, or a single-ion plasma-membrane flux whose catalyst
        # also carries the channel term of that ion (decision 9.129 (2), below). **The single-ion
        # rule does NOT exclude the carriers, which an earlier version of this comment claimed.** It excludes the
        # serotonin transporter, which moves 5-HT with Na+ and Cl-, but a carrier whose co-substrate is not a
        # tracked ion shows one ion and passes: on a reconstruction over the v5 graph of 10 November 2026, 26 of
        # the 29 single-ion sodium edges are carrier reactions (SLC1A4 on 18, SLC1A1 on 2, SLC5A8 on 5, SLC17A3
        # and SLC9C1 on 1 each). A Fable pass proposes testing the channel annotation for the ION THE REACTION
        # MOVES (GO:0005272 sodium, GO:0005267 potassium, GO:0005254 chloride, GO:0005262 calcium) instead of the
        # root term; checked on 10 November 2026, that separates all six carrier genes out while keeping every real
        # pore, SLC26A9 included, which decision 9.112 ruled to keep. The owner ruled it on 12 November 2026
        # (decision 9.129 (2)) and it is applied below to a single-ion pore; a named mixed-cation class is untouched.
        # Every reaction it turns away is listed in the summary. Its limits, recorded with the ruling: SLC26A7 and
        # SLC26A8 pass beside SLC26A9 because their uncoupled conductance is the ion they move, and a real pore
        # annotated only with a generic term would fail. Since 12 December 2026 SLC26A8 no longer passes: amendment
        # item 37a (vi) classes it as a carrier by its functional description and takes it out of the pore test
        # (pore_test_carriers), and 37a (v) splits MAR06534, the reaction it shared with SLC26A9, into a chloride pore
        # node and a carrier node (reaction_splits).
        # A reaction that is a pore by GO but neither
        # single-ion nor a named class is recorded in the summary rather than given an edge, so the gap is
        # counted instead of guessed.
        #
        # The class is the one the catalysts assemble, amendment item 37a (i) (graph/membrane_potential.
        # mixed_pore_classes_assembled), or the class a split row states for a population node whose own class is not
        # sourced. What every build before 12 December 2026 did, as history: the class of the first catalyst gene in
        # sorted order, so a reaction whose catalysts span two classes took whichever sorted first. Now a reaction that
        # assembles two or more classes is split into one node per class by its row (37a (ii)), and one with no row
        # takes no conductance edge and is listed, rather than one class being picked by order. A reaction that
        # assembles one class beside pore catalysts of no class (Reactome's TRP set holds TRPM4 and TRPM5 beside the
        # TRPC, TRPV and other TRPM channels) takes that class, as the sorted choice gave it, and is listed: its split
        # into co-assembled populations (37a (v)) needs the population list, [P 1], which is not filled.
        # **Weights waiting on [P 1].** Every pore node, a population node included, takes one unit of its class or
        # ion, the per-node rule of every build since 7 November 2026; 37a (iv) and (vii) give one weight per
        # population over the reactions that are the same pore, by a curated same-pore table that is [P 1] and not
        # filled, so the units of one population on several reactions are not merged, and the shared unit of the
        # three nicotinic reactions with its calcium share (37a (iv)) is not built.
        # **A population node whose split row flags its conductance** (PopulationNode.conductance_flag; Nax's
        # MAR_NAX_SODIUM alone, amendment item 37a, "Amended 8 December 2026, later", option (b)) takes the edge the
        # rule below gives it, its sign, weight and unit unchanged, and the flag is added to the edge's evidence and
        # listed in the summary; if the rule gives it no edge, the build stops after this loop. What the branch that
        # built it had from 8 December 2026 until the reversal the same day, as history, never on main: Nax's node was
        # passed over here and took no driving_force edge (option (c)).
        if pores_tell_the_potential and moved and (catalyst_genes & pore_genes):
            assembled = {} if reaction_node in stated_pore_class else mixed_pore_classes_assembled(catalyst_genes)
            several_classes = len(assembled) > 1
            pore_class = stated_pore_class.get(reaction_node) or (next(iter(assembled)) if len(assembled) == 1 else None)
            unclassed = sorted((catalyst_genes & pore_genes) - set().union(*assembled.values()))
            if len(assembled) == 1 and unclassed:
                classes_beside_unclassed_pore_catalysts.append(
                    f"{reaction_node} ({name_of_node.get(reaction_node)}): {pore_class} "
                    f"({', '.join(sorted(assembled[pore_class]))}) beside {', '.join(unclassed)}")
            # The ion's alias is resolved BEFORE its name is looked up. An ion entity with no pool of its own that
            # shares another's (ion_pool_aliases, decision 9.75) has a name of its own in ion_names, which is not in
            # IONS_WITH_A_CONDUCTANCE_TERM. That was Reactome's chloride on Human-GEM v2.0.1 (MAM02144, "Cl-
            # (Reactome)"), and an earlier version of this test looked the name up first and so gave no conductance
            # edge to any Reactome chloride pore: the dry run of 12 November 2026 found nine of them excluded, among
            # them GABA_A (RCT_975340, RCT_975449), the glycine receptor (RCT_975389), CLCN1/2/KA/KB, the anoctamins,
            # the tweetys and the bestrophins - the very pores decision 9.112 was opened on. Since 5 December 2026
            # Reactome's chloride is MAM01442 itself, "Cl-" (decision 9.151 (3), option A), and the build passes no
            # alias. Resolving over the whole set, rather than only a single entry, also keeps a reaction that moves
            # both spellings of one ion from being read as moving two ions.
            moved_ions = {ion_names[ion_pool_aliases.get(base, base)] for base in moved}
            single_ion = next(iter(moved_ions)) if len(moved_ions) == 1 else None
            if single_ion is not None and single_ion not in IONS_WITH_A_CONDUCTANCE_TERM:
                single_ion = None
            turned_away_by_the_ion_matched_test = (pore_class is None and not several_classes and single_ion is not None
                                                   and not catalyst_genes & pore_genes_by_ion.get(single_ion, set()))
            if several_classes:
                pores_assembling_several_classes.append(
                    f"{reaction_node} ({name_of_node.get(reaction_node)}): "
                    + "; ".join(f"{found} ({', '.join(sorted(genes))})" for found, genes in assembled.items()))
            elif turned_away_by_the_ion_matched_test:
                carriers_excluded.append(f"{reaction_node} ({name_of_node.get(reaction_node)}): moves {single_ion}, "
                                         f"catalysed by {', '.join(sorted(catalyst_genes & set(pore_genes)))}")
            elif pore_class is not None or single_ion is not None:
                pore_sign, pore_weight, pore_evidence = conductance_edge_for_a_pore(single_ion, pore_class)
                if reaction_node in stated_pore_class:  # the flag 37a (v) asks for where a population's conductance is not its own
                    pore_evidence += ("; class stated by the population's split row, not assembled from its catalysts: its own "
                                      "conductance is not sourced and is flagged (amendment item 37a), and its weight waits on [P 1]")
                if reaction_node in conductance_flag_of_node:  # the flag a split row states for its population's edge
                    pore_evidence += f"; flagged by the population's split row: {conductance_flag_of_node[reaction_node]}"
                if add_edge(reaction_node, MEMBRANE_POTENTIAL_NODE, "driving_force", pore_sign,
                            f"{pore_evidence} ({source})", pore_weight):
                    conductance_edges[pore_class or single_ion] += 1
                    if reaction_node in conductance_flag_of_node:
                        flagged_nodes_with_an_edge.add(reaction_node)
                        population_nodes_with_a_flagged_conductance.append(
                            f"{reaction_node} ({name_of_node.get(reaction_node)}): {conductance_flag_of_node[reaction_node]}")
                    # Construction (c) of decision 9.112 (see above the loop): ion by ion, so a mixed-cation pore
                    # turns round only the ions written against their flux. A pore the rule does not settle is
                    # recorded, left as written for now, and refused after the loop.
                    flux_inward_sign = pore_flux_inward_signs(reaction_node, participants, moved) or {}
                    turned = []
                    for base, inward in sorted(flux_inward_sign.items()):
                        if inward != (1.0 if moved[base] > 0 else -1.0):
                            reorient_ion_participants(reaction_node, base, source)
                            turned.append(f"{ion_names[ion_pool_aliases.get(base, base)]} written "
                                          f"{'inward' if moved[base] > 0 else 'outward'}, moves "
                                          f"{'inward' if inward > 0 else 'outward'} at rest")
                    if turned:
                        pores_reoriented.append(f"{reaction_node} ({name_of_node.get(reaction_node)}): {'; '.join(turned)}")
            else:
                pores_unclassified.append(f"{reaction_node} ({name_of_node.get(reaction_node)}): "
                                          f"moves {sorted(ion_names[base] for base in moved)}")
        # The changes_ion_pool edges. Reactome and curated reactions reach the pools through their own substrate and
        # product edges, since their ion species are the pool nodes, so they need none. Two kinds of reaction do:
        # Human-GEM's, whose ions are currency nodes, and those that move a Reactome ion entity that has no pool of its
        # own and shares another's (ion_pool_aliases, decision 9.75; Reactome's chloride on Human-GEM v2.0.1, none since
        # 5 December 2026), whose substrate and product edges land on the entity's own nodes and not on the pool. Each
        # edge is +1 into the side the ion arrives on and -1 out of the side it leaves. The direction is the written
        # one, except for a pore under pores_and_clamped_pools, whose ion takes the direction pore_ion_flux_sign gives
        # (construction (c) of decision 9.112, above), as its substrate and product edges were turned to.
        for base, amount in moved.items():
            inward = flux_inward_sign.get(base, 1.0 if amount > 0 else -1.0)
            for letter, direction in (("c", 1.0), ("e", -1.0)):
                if source == "Human-GEM" and (base, letter) in pools:
                    pool, evidence = neuronal_pool_id(base, letter), f"ion moved across the plasma membrane ({source})"
                elif source != "Human-GEM" and (base, letter) in pool_of_alias:
                    pool, evidence = pool_of_alias[(base, letter)], f"ion moved across the plasma membrane ({source}); the entity shares the pool (decision 9.75)"
                else:
                    continue
                if base in flux_inward_sign:
                    evidence += "; in the direction of the pore's flux at rest (decisions 9.112 (c) and 9.129 (iii))"
                if add_edge(reaction_node, pool, "changes_ion_pool", direction * inward, evidence):
                    pool_edges += 1
        gating = voltage_gating_sign(catalyst_genes) if moves_ions_across_a_membrane(participants, ion_set | {base for base in ion_charges}) else 0.0
        if gating and add_edge(MEMBRANE_POTENTIAL_NODE, reaction_node, "voltage_gates", gating, "voltage-gated pore"):
            gating_edges[source] += 1
    if pores_unsettled:
        raise ValueError("pores_and_clamped_pools orients a pore's ions by sign(z_i (V_rest - E_i)) (decision 9.112 (c), "
                         "corrected by 9.129 (iii)), and the ruled text does not say how to orient these, so the build "
                         f"refuses rather than choosing a direction: {'; '.join(sorted(pores_unsettled))}")
    # A population whose split row flags its conductance has a conductance by that row, so a build in which its node
    # takes no driving_force edge into VM_c is refused rather than returned, as the checks at the top of this function
    # refuse a build that would make no conductance edge without a word. Without this refusal Nax's node, which takes
    # the sodium-only unit by the owner's reversal of 8 December 2026 (amendment item 37a, "Amended 8 December
    # 2026, later"), would lose its edge silently if SCN7A left GO's pore set (the node is then listed nowhere in the
    # summary) or its sodium set (listed only as turned away by the ion-matched test): the outcome the reversal
    # withdrew. A flagged node that is not a reaction of this build (a Human-GEM population none of whose catalysts is
    # brain-expressed, or a deleted node) takes no edge of any kind and is not refused.
    flagged_without_an_edge = sorted(node for node in conductance_flag_of_node if node in reaction_records
                                     and node not in deleted_nodes and node not in flagged_nodes_with_an_edge)
    if flagged_without_an_edge:
        raise ValueError(
            "a population node whose split row flags its conductance took no conductance edge into VM_c: "
            + "; ".join(f"{node} ({name_of_node.get(node)}), catalysed by {', '.join(sorted(reaction_records[node][1]))}, "
                        f"flagged: {conductance_flag_of_node[node]}" for node in flagged_without_an_edge)
            + ". Its catalysts must be in pore_genes and, for a pore of one ion, in that ion's set of pore_genes_by_ion "
              "(decision 9.129 (2)); a flagged conductance is not dropped by the build")

    calcium_pool = neuronal_pool_id(ion_bases["Ca2+"], "c") if "Ca2+" in ion_bases else None
    release_reactions = {}
    for reaction_node, (participants, _, reactant_nodes, product_nodes, source) in reaction_records.items():
        if source == "Human-GEM":
            continue
        released = {base_of_node.get(node) for node in product_nodes if letter_of_node.get(node) == "e" and base_of_node.get(node) in transmitter_bases}
        from_vesicle = any(LOADED_VESICLE_PATTERN.search(str(name_of_node.get(node, ""))) for node in reactant_nodes) or any(
            letter_of_node.get(node) == "v" and base_of_node.get(node) in transmitter_bases for node in reactant_nodes)
        curated_release = next((curated.release for curated in curated_reactions if curated.reaction_id == reaction_node), None)
        if curated_release:
            released, from_vesicle = {curated_release}, True
        if not (released and from_vesicle):
            continue
        release_reactions[reaction_node] = sorted(released)
        for base in released:
            lumen = f"{base}v"
            if (lumen in existing or lumen in new_nodes) and lumen not in reactant_nodes:
                add_edge(lumen, reaction_node, "substrate_of", 1.0, "vesicle lumen content released by exocytosis")
        if calcium_pool and calcium_pool not in reactant_nodes:
            add_edge(calcium_pool, reaction_node, "activates", 1.0, "Ca2+-triggered exocytosis")

    node_table = pd.concat([nodes[~nodes.node_id.isin(deleted_nodes)], pd.DataFrame(list(new_nodes.values()), columns=nodes.columns)], ignore_index=True)
    for node_id, values in split_node_values.items():  # a population node's own rule and expression (amendment item 37a)
        for column, value in values.items():
            node_table.loc[node_table.node_id == node_id, column] = value
    kept = (~pd.Series(list(zip(edges.source_id, edges.target_id, edges.relation_type))).isin(removed_edges).to_numpy()
            & ~edges.source_id.isin(deleted_nodes).to_numpy() & ~edges.target_id.isin(deleted_nodes).to_numpy())
    # The weight column exists only when an edge carries a weight other than 1, which today is the computed
    # driving-force build alone. Every other edge is written 1 so a reader never has to know which build made the file.
    edge_columns = list(edges.columns) + ([] if "weight" in edges.columns else ["weight"])
    kept_edges = edges[kept].assign(**({} if "weight" in edges.columns else {"weight": 1.0}))
    edge_table = pd.concat([kept_edges, pd.DataFrame(new_edges, columns=edge_columns)], ignore_index=True).astype(
        {**edges.dtypes.to_dict(), "weight": "float64"})
    edge_table = edge_table.drop_duplicates(["source_id", "target_id", "relation_type"], ignore_index=True)
    counts = edge_table.source_id.value_counts().add(edge_table.target_id.value_counts(), fill_value=0)
    node_table["degree"] = counts.reindex(node_table.node_id).fillna(0).astype("int64").to_numpy()
    # a curated catalysis relation may be the default "catalyzed_by", which the literal list already names, so the
    # relations are deduplicated rather than concatenated; dict.fromkeys keeps the order the encoder indexes them by
    added_relations = ("substrate_of", "product_of", "catalyzed_by", "activates", "inhibits", "member_of",
                       *(("changes_membrane_potential",) if reactions_tell_the_potential else ()),  # no edge of it exists without the reaction route
                       "voltage_gates", "changes_ion_pool", "driving_force"
                       ) + tuple(sorted({curated.catalysis_relation for curated in curated_reactions}))
    new_relations = list(relation_types) + [relation for relation in dict.fromkeys(added_relations)
                                            if relation not in relation_types]
    summary = {"membrane_potential_build": membrane_potential_build,
               "conductance_edges": dict(sorted(conductance_edges.items())),
               "pores_without_a_conductance_edge": sorted(pores_unclassified),
               "excluded_by_the_ion_matched_test": sorted(carriers_excluded),
               # the pores whose ions construction (c) of decision 9.112 turned round, each with the ions it turned;
               # empty under every build but pores_and_clamped_pools. A turned Human-GEM participant edge of the input
               # table is counted in edges_removed as written and in edges_added as turned; the copies a population node
               # of a split reaction takes under a new id (amendment item 37a) are new edges, turned in place and
               # counted in edges_added alone. human_gem_pore_edges_turned counts those input rows (0 under every other
               # build), so that edges_removed less it counts the input rows the import removed and did not add back
               # turned, which experiments/report_build_exclusions.py reports; under pores_and_clamped_pools these include
               # the rows of a split reaction that its population nodes take as copies (amendment item 37a).
               "pores_reoriented_to_the_flux_at_rest": sorted(pores_reoriented),
               "human_gem_pore_edges_turned": len(human_gem_edges_turned),
               # amendment item 37a's structure, on main since 12 December 2026, for pores_and_clamped_pools (empty
               # otherwise)
               "pores_assembling_several_classes": sorted(pores_assembling_several_classes),
               "classes_assembled_beside_unclassed_pore_catalysts": sorted(classes_beside_unclassed_pore_catalysts),
               # PopulationNode.conductance_flag (empty under the other builds)
               "population_nodes_with_a_flagged_conductance": sorted(population_nodes_with_a_flagged_conductance),
               "population_splits": dict(sorted(population_splits.items())),
               "pore_test_carriers": carriers_named,
               "reaction_catalysts_removed": [f"{gene} -> {entity}: {why}" for (gene, entity), why in sorted(catalysts_removed_from_reactions.items())],
               "reactome_reactions": len(reactions), "reactome_species": len(species), "curated_reactions": len(curated_reactions),
               "nodes_added": len(node_table) - len(nodes) + len(deleted_nodes), "nodes_deleted": len(deleted_nodes),
               "edges_added": len(edge_table) - len(edges) + int((~kept).sum()), "edges_removed": int((~kept).sum()),
               "membrane_potential_edges": dict(membrane_edges), "ion_pool_edges_from_human_gem": pool_edges, "voltage_gating_edges": dict(gating_edges),
               "release_reactions": release_reactions, "vesicular_shortcut_reactions_deleted": shortcuts_deleted,
               "human_gem_reactions_replaced_by_curated_ones": {reaction: why for reaction, why in dict(replaced_human_gem_reactions).items() if reaction in deleted_nodes},
               # decision 9.151, sheet Nos. 17 and 24 to 27 (built 13 December 2026); a name the graph or the exports
               # do not hold is listed under its "not in" key and changes nothing
               "human_gem_reactions_merged": merged_into, "human_gem_reactions_merged_not_in_the_graph": merged_not_in_the_graph,
               "participants_added_by_the_merges": sorted(merged_participants_added),
               "human_gem_species_on_a_store": store_species_moved, "human_gem_species_on_a_store_not_in_the_graph": store_species_not_in_the_graph,
               "reactome_reactions_left_out": reactions_left_out, "reactome_reactions_left_out_not_in_the_exports": reactions_left_out_not_in_the_exports,
               "vesicular_shortcut_catalysis_removed": shortcut_catalysis_removed,
               "calcium_store_pools": sorted(neuronal_pool_id(base, letter) for base, letter in store_pools),
               "store_sensor_edges": sensor_edges,
               "misplaced_catalysis_removed": misplaced_catalysis_removed, "entity_members_removed": members_removed,
               "small_molecules_without_human_gem_metabolite": sorted(unmapped_small_molecules)}
    # Every node this module adds carries is_currency=False as written, which until 13 October 2026 left a species'
    # copies disagreeing: the vacuolar water and oxygen, the mitochondrial and intermembrane sodium and five
    # compartments of calcium propagated while their other copies did not (defect 3 of tag_currency_metabolites). The
    # name rule is re-applied over the completed table, which also keeps the neuronal pools this module creates out of
    # the currency set whatever their degree, since the membrane potential reads them. A row the concatenation left
    # without a value (NaN, which makes the column object dtype) counts as not currency; the nullable boolean dtype
    # fills it without the object downcast pandas deprecates, and refuses a value that is not a boolean.
    before = set(node_table.loc[node_table.is_currency.astype("boolean").fillna(False).astype(bool), "node_id"])
    after = retag_currency_by_name(list(node_table.node_id), list(node_table.display_name), before, node_types=list(node_table.node_type))
    node_table = node_table.copy()
    node_table["is_currency"] = node_table.node_id.isin(after)
    summary["currency_added_by_the_name_rule"] = sorted(after - before)
    summary["currency_removed_by_the_name_rule"] = sorted(before - after)
    return node_table, edge_table, new_relations, summary
