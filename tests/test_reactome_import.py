"""The neuronal layer: compartment mapping, charge accounting across the plasma membrane, voltage gating, release
detection and the curated reactions (mechanistic_pathway_learning/graph/reactome_import.py)."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

from mechanistic_pathway_learning.graph.membrane_potential import clamped_pool_edge_weights
from mechanistic_pathway_learning.graph.reactome_import import (
    MEMBRANE_POTENTIAL_NODE,
    CuratedReaction,
    compartment_letter,
    import_reactome_layer,
    ions_moved_inward,
    moves_ions_across_a_membrane,
    neuronal_pool_id,
    parse_reactome_sbml,
    read_human_gem_participants,
    voltage_gating_sign,
)

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SODIUM, POTASSIUM, CALCIUM, CHLORIDE, MAGNESIUM = "MAM02519", "MAM02200", "MAM01413", "MAM01442", "MAM02482"
ION_BASES = {"Na+": SODIUM, "K+": POTASSIUM, "Ca2+": CALCIUM, "Cl-": CHLORIDE, "Mg2+": MAGNESIUM}
ION_CHARGES = {SODIUM: 1, POTASSIUM: 1, CALCIUM: 2, CHLORIDE: -1, MAGNESIUM: 2}

REACTOME_SBML = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version1/core" level="3" version="1">
 <model id="test">
  <listOfCompartments>
   <compartment id="compartment_70101" name="cytosol"/>
   <compartment id="compartment_300" name="extracellular region"/>
   <compartment id="compartment_8" name="synaptic vesicle lumen"/>
  </listOfCompartments>
  <listOfSpecies>
   <species id="species_1000" name="Na+ [extracellular region]" compartment="compartment_300">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:29101</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_1001" name="Na+ [cytosol]" compartment="compartment_70101">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:29101</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_1002" name="dopamine [synaptic vesicle lumen]" compartment="compartment_8">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:18243</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_1003" name="dopamine [extracellular region]" compartment="compartment_300">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:18243</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_2000" name="Voltage gated Na+ channel [cytosol]" compartment="compartment_70101">
    <notes><p>Derived from a Reactome DefinedSet</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:P35498</bqbiol:hasPart></rdf:RDF></annotation>
   </species>
   <species id="species_2001" name="Docked dopamine loaded synaptic vesicle [cytosol]" compartment="compartment_70101">
    <notes><p>Derived from a Reactome Complex</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:P21579</bqbiol:hasPart></rdf:RDF></annotation>
   </species>
  </listOfSpecies>
  <listOfReactions>
   <reaction id="reaction_500" name="Na+ influx through voltage gated Na+ channels" reversible="false">
    <listOfReactants><speciesReference species="species_1000" stoichiometry="1" constant="true"/></listOfReactants>
    <listOfProducts><speciesReference species="species_1001" stoichiometry="1" constant="true"/></listOfProducts>
    <listOfModifiers><modifierSpeciesReference species="species_2000" sboTerm="SBO:0000013"/></listOfModifiers>
   </reaction>
   <reaction id="reaction_501" name="Release of docked dopamine loaded synaptic vesicle" reversible="false">
    <listOfReactants><speciesReference species="species_2001" stoichiometry="1" constant="true"/></listOfReactants>
    <listOfProducts><speciesReference species="species_1003" stoichiometry="1" constant="true"/></listOfProducts>
   </reaction>
  </listOfReactions>
 </model>
</sbml>
"""

HUMAN_GEM_SBML = """<?xml version="1.0" encoding="UTF-8"?>
<sbml><model>
 <reaction id="R_MAR05429" name="sodium potassium pump" reversible="false">
  <listOfReactants>
   <speciesReference species="M_MAM02200e" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM02519c" stoichiometry="3" constant="true"/>
  </listOfReactants>
  <listOfProducts>
   <speciesReference species="M_MAM02200c" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM02519e" stoichiometry="3" constant="true"/>
  </listOfProducts>
 </reaction>
 <reaction id="R_MAR04956" name="sodium potassium chloride cotransport" reversible="false">
  <listOfReactants>
   <speciesReference species="M_MAM01442e" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM02200e" stoichiometry="1" constant="true"/>
   <speciesReference species="M_MAM02519e" stoichiometry="1" constant="true"/>
  </listOfReactants>
  <listOfProducts>
   <speciesReference species="M_MAM01442c" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM02200c" stoichiometry="1" constant="true"/>
   <speciesReference species="M_MAM02519c" stoichiometry="1" constant="true"/>
  </listOfProducts>
 </reaction>
 <reaction id="R_MAR07636" name="transport of dopamine (cytosol to extracellular)" reversible="false">
  <listOfReactants>
   <speciesReference species="M_MAM01371c" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM01736c" stoichiometry="3" constant="true"/>
   <speciesReference species="M_MAM02040c" stoichiometry="2" constant="true"/>
  </listOfReactants>
  <listOfProducts>
   <speciesReference species="M_MAM01285c" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM01736e" stoichiometry="3" constant="true"/>
   <speciesReference species="M_MAM02039c" stoichiometry="2" constant="true"/>
   <speciesReference species="M_MAM02751c" stoichiometry="2" constant="true"/>
  </listOfProducts>
 </reaction>
</model></sbml>
"""

NODE_COLUMNS = ["node_id", "node_type", "display_name", "compartment", "base_metabolite_id", "degree", "gene_symbol", "in_metabolic_layer", "is_transport",
                "reversible", "gene_reaction_rule", "subsystem", "is_currency"]
EDGE_COLUMNS = ["source_id", "target_id", "relation_type", "sign", "evidence_source"]


def base_graph() -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """A graph with the ions in both compartments, cytosolic and extracellular dopamine, the pump, the cotransporter and
    Human-GEM's vesicular shortcut catalysed by VMAT2: MAR07636, "transport of dopamine (cytosol to extracellular)",
    which Human-GEM v2.1.1 writes 3 dopamine[c] + 2 ATP + 2 H2O -> 3 dopamine[e] + 2 ADP + 2 H+ + 2 Pi with SLC18A1 or
    SLC18A2 (the fixture carries SLC18A2 alone). Until 13 December 2026 the fixture used MAR00334, "dopamine secretion
    via secretory vesicle", which v2.1.1 removed and the owner kept removed (decision 9.151, sheet No. 13)."""
    rows = []
    for base, name in ((SODIUM, "Na+"), (POTASSIUM, "K+"), (CALCIUM, "Ca2+"), (CHLORIDE, "Cl-"), ("MAM01736", "dopamine")):
        for letter in ("c", "e"):
            rows.append({"node_id": f"{base}{letter}", "node_type": "metabolite", "display_name": name, "compartment": letter, "base_metabolite_id": base,
                         "is_currency": base != "MAM01736", "in_metabolic_layer": True, "degree": 0})
    for reaction in ("MAR05429", "MAR04956", "MAR07636"):
        rows.append({"node_id": reaction, "node_type": "reaction", "display_name": reaction, "compartment": "c;e", "is_transport": True, "reversible": False,
                     "subsystem": "Transport reactions", "is_currency": False, "degree": 0})
    for gene in ("ATP1A3", "SLC12A2", "SLC18A2"):
        rows.append({"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene, "in_metabolic_layer": True, "degree": 0})
    nodes = pd.DataFrame(rows).reindex(columns=NODE_COLUMNS)
    edges = pd.DataFrame([{"source_id": "GENE:ATP1A3", "target_id": "MAR05429", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"},
                          {"source_id": "GENE:SLC12A2", "target_id": "MAR04956", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"},
                          {"source_id": "GENE:SLC18A2", "target_id": "MAR07636", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"}],
                         columns=EDGE_COLUMNS)
    return nodes, edges, ["catalyzed_by", "substrate_of", "product_of"]


def run_import(nodes=None, edges=None, **overrides):
    default_nodes, default_edges, relation_types = base_graph()
    nodes = default_nodes if nodes is None else nodes
    edges = default_edges if edges is None else edges
    arguments = dict(sbml_texts=[REACTOME_SBML], nodes=nodes, edges=edges, relation_types=relation_types,
                     gene_of_uniprot={"P35498": "SCN1A", "P21579": "SYT1"}, map_chebi_to_human_gem={"CHEBI:29101": SODIUM, "CHEBI:18243": "MAM01736"}.get,
                     ion_bases=ION_BASES, ion_charges=ION_CHARGES, human_gem_participants=read_human_gem_participants(HUMAN_GEM_SBML, set(ION_BASES.values())),
                     brain_expressed_genes={"ATP1A3", "SLC12A2", "SLC18A2"}, transmitter_bases={"MAM01736"}, vesicular_transporter_genes={"SLC18A2"})
    arguments.update(overrides)
    return import_reactome_layer(**arguments)


def test_compartment_letter_maps_vesicle_lumens_and_membranes():
    assert compartment_letter("synaptic vesicle lumen") == "v"
    assert compartment_letter("clathrin sculpted monoamine transport vesicle lumen") == "v"
    assert compartment_letter("plasma membrane") == "c"  # a membrane faces the cytosol
    assert compartment_letter("synaptic vesicle membrane") == "c"
    assert compartment_letter("extracellular region") == "e"
    assert compartment_letter("mitochondrial matrix") == "m"
    assert compartment_letter("mitochondrial intermembrane space") == "i"


def test_charge_counted_only_when_an_ion_crosses_the_plasma_membrane():
    sodium_entry = [("in", SODIUM, "e", 1.0), ("out", SODIUM, "c", 1.0)]
    assert ions_moved_inward(sodium_entry, set(ION_BASES.values())) == {SODIUM: 1.0}
    # the sodium-potassium pump: 3 Na+ out and 2 K+ in, one net positive charge leaving
    pump = [("in", POTASSIUM, "e", 2.0), ("in", SODIUM, "c", 3.0), ("out", POTASSIUM, "c", 2.0), ("out", SODIUM, "e", 3.0)]
    moved = ions_moved_inward(pump, set(ION_BASES.values()))
    assert moved == {SODIUM: -3.0, POTASSIUM: 2.0}
    assert sum(ION_CHARGES[base] * amount for base, amount in moved.items()) == -1
    # NKCC1: Na+, K+ and 2 Cl- inward, electroneutral
    cotransport = [("in", base, "e", amount) for base, amount in ((SODIUM, 1.0), (POTASSIUM, 1.0), (CHLORIDE, 2.0))]
    cotransport += [("out", base, "c", amount) for base, amount in ((SODIUM, 1.0), (POTASSIUM, 1.0), (CHLORIDE, 2.0))]
    moved = ions_moved_inward(cotransport, set(ION_BASES.values()))
    assert sum(ION_CHARGES[base] * amount for base, amount in moved.items()) == 0
    # receptor binding of a charged ligand outside the cell, and chemistry inside it, move nothing across
    assert ions_moved_inward([("in", CALCIUM, "e", 1.0), ("out", "RCTE_1", "c", 1.0)], set(ION_BASES.values())) == {}
    assert ions_moved_inward([("in", "MAM01371", "c", 1.0), ("out", SODIUM, "c", 1.0)], set(ION_BASES.values())) == {}


def test_voltage_gating_sign_by_channel_family():
    assert voltage_gating_sign({"SCN1A", "SCN2A"}) == 1.0
    assert voltage_gating_sign({"CACNA1A", "CACNB1"}) == 1.0
    assert voltage_gating_sign({"KCNA1", "KCNQ2", "KCNAB1"}) == 1.0
    assert voltage_gating_sign({"GRIN1", "GRIN2B"}) == 1.0  # the Mg2+ block is relieved by depolarisation
    assert voltage_gating_sign({"HCN1", "HCN4"}) == -1.0
    assert voltage_gating_sign({"KCNJ2", "KCNK3", "KCNN1"}) == 0.0  # inward rectifier, two-pore and SK: not voltage-gated
    assert voltage_gating_sign({"GABRA1", "SLC18A2"}) == 0.0
    # a reaction catalysed by a pore but not moving ions is not gated
    assert moves_ions_across_a_membrane([("in", SODIUM, "e", 1.0), ("out", SODIUM, "c", 1.0)], set(ION_BASES.values()))
    assert not moves_ions_across_a_membrane([("in", SODIUM, "c", 1.0), ("out", "MAM01371", "c", 1.0)], set(ION_BASES.values()))


def test_import_adds_pools_membrane_potential_and_gating():
    nodes, edges, relation_types, summary = run_import()
    assert summary["reactome_reactions"] == 2
    node_table = nodes.set_index("node_id")
    assert node_table.loc[MEMBRANE_POTENTIAL_NODE, "node_type"] == "membrane_potential"
    sodium_pool = neuronal_pool_id(SODIUM, "c")
    assert node_table.loc[sodium_pool, "is_currency"] is False or not node_table.loc[sodium_pool, "is_currency"]
    # the Reactome sodium entry: extracellular currency sodium in, the neuronal pool out, depolarising, Nav-gated
    assert ((edges.source_id == f"{SODIUM}e") & (edges.target_id == "RCT_500") & (edges.relation_type == "substrate_of")).any()
    assert ((edges.source_id == "RCT_500") & (edges.target_id == sodium_pool) & (edges.relation_type == "product_of")).any()
    depolarising = edges[(edges.source_id == "RCT_500") & (edges.target_id == MEMBRANE_POTENTIAL_NODE)]
    assert depolarising.relation_type.tolist() == ["changes_membrane_potential"] and depolarising.sign.tolist() == [1.0]
    gating = edges[(edges.source_id == MEMBRANE_POTENTIAL_NODE) & (edges.target_id == "RCT_500")]
    assert gating.relation_type.tolist() == ["voltage_gates"] and gating.sign.tolist() == [1.0]
    # the driving force of each pool on the potential
    driving = edges[edges.relation_type == "driving_force"].set_index("source_id").sign
    assert driving[neuronal_pool_id(SODIUM, "c")] == -1.0 and driving[neuronal_pool_id(POTASSIUM, "e")] == 1.0 and driving[neuronal_pool_id(CHLORIDE, "c")] == 1.0
    assert neuronal_pool_id(CALCIUM, "c") not in driving.index  # a signal, not a driving force
    assert "changes_membrane_potential" in relation_types and "driving_force" in relation_types


def test_human_gem_pump_hyperpolarises_and_cotransport_gives_no_edge():
    _, edges, _, summary = run_import()
    pump = edges[(edges.source_id == "MAR05429") & (edges.relation_type == "changes_membrane_potential")]
    assert pump.sign.tolist() == [-1.0]
    assert not ((edges.source_id == "MAR04956") & (edges.relation_type == "changes_membrane_potential")).any()
    # the pump moves sodium out of the cytosol and potassium into it
    pool_edges = edges[(edges.source_id == "MAR05429") & (edges.relation_type == "changes_ion_pool")].set_index("target_id").sign
    assert pool_edges[neuronal_pool_id(SODIUM, "c")] == -1.0
    assert pool_edges[neuronal_pool_id(POTASSIUM, "c")] == 1.0 and pool_edges[neuronal_pool_id(POTASSIUM, "e")] == -1.0
    assert summary["membrane_potential_edges"]["Human-GEM"] == 1


def test_a_reaction_whose_catalyst_is_not_brain_expressed_carries_no_current():
    _, edges, _, _ = run_import(brain_expressed_genes=set())
    assert not (edges.relation_type == "changes_membrane_potential").any() or not ((edges.source_id == "MAR05429")).any()


def test_release_takes_the_vesicle_lumen_transmitter_and_calcium():
    _, edges, _, summary = run_import()
    assert summary["release_reactions"] == {"RCT_501": ["MAM01736"]}
    # Reactome forms the loaded vesicle without consuming the lumen transmitter, so the lumen copy is added
    assert ((edges.source_id == "MAM01736v") & (edges.target_id == "RCT_501") & (edges.relation_type == "substrate_of")).any()
    calcium = edges[(edges.source_id == neuronal_pool_id(CALCIUM, "c")) & (edges.target_id == "RCT_501")]
    assert calcium.relation_type.tolist() == ["activates"] and calcium.sign.tolist() == [1.0]


def test_vesicular_shortcut_reaction_is_deleted_outright():
    nodes, edges, _, summary = run_import()
    # dropping the catalysis alone would leave an uncatalysed cytosol-to-extracellular route that still skips the vesicle
    assert "MAR07636" not in set(nodes.node_id)
    assert not ((edges.source_id == "MAR07636") | (edges.target_id == "MAR07636")).any()
    assert summary["nodes_deleted"] == 1 and len(summary["vesicular_shortcut_reactions_deleted"]) == 1
    assert "SLC18A2" in summary["vesicular_shortcut_reactions_deleted"][0]
    # the transmitter keeps no route out of the cytosol other than the vesicle cycle
    assert not ((edges.source_id == "MAM01736c") & edges.relation_type.eq("substrate_of")
                & edges.target_id.isin(edges[edges.target_id.eq("MAM01736e")].source_id)).any()
    # a non-vesicular transporter keeps its reaction
    assert ((edges.source_id == "GENE:ATP1A3") & (edges.target_id == "MAR05429")).any()


def test_shortcut_shared_with_another_transporter_keeps_the_reaction():
    """A reaction a non-vesicular transporter also carries loses only the vesicular catalysis."""
    nodes, edges, relation_types = base_graph()
    edges = pd.concat([edges, pd.DataFrame([{"source_id": "GENE:ATP1A3", "target_id": "MAR07636", "relation_type": "catalyzed_by", "sign": 1.0,
                                             "evidence_source": "Human-GEM"}], columns=EDGE_COLUMNS)], ignore_index=True)
    node_table, edge_table, _, summary = run_import(nodes=nodes, edges=edges)
    assert "MAR07636" in set(node_table.node_id) and summary["nodes_deleted"] == 0
    assert not ((edge_table.source_id == "GENE:SLC18A2") & (edge_table.target_id == "MAR07636")).any()
    assert ((edge_table.source_id == "GENE:ATP1A3") & (edge_table.target_id == "MAR07636")).any()
    assert len(summary["vesicular_shortcut_catalysis_removed"]) == 1


def test_curated_reaction_adds_its_missing_metabolite_copies():
    curated = [CuratedReaction("MAR_HISTAMINE_RELEASE", "release of histamine", ("MAM01736v",), ("MAM01736e",), ("SYT1",), "test", release="MAM01736")]
    nodes, edges, _, summary = run_import(curated_reactions=curated)
    node_table = nodes.set_index("node_id")
    assert node_table.loc["MAM01736v", "node_type"] == "metabolite" and node_table.loc["MAM01736v", "compartment"] == "v"
    assert node_table.loc["MAM01736v", "base_metabolite_id"] == "MAM01736"
    assert ((edges.source_id == "GENE:SYT1") & (edges.target_id == "MAR_HISTAMINE_RELEASE") & (edges.relation_type == "catalyzed_by")).any()
    assert "MAR_HISTAMINE_RELEASE" in summary["release_reactions"]


def test_every_edge_points_at_a_node_and_degrees_are_recomputed():
    nodes, edges, _, _ = run_import()
    assert not (set(edges.source_id) | set(edges.target_id)) - set(nodes.node_id)
    assert not nodes.node_id.duplicated().any()
    counts = edges.source_id.value_counts().add(edges.target_id.value_counts(), fill_value=0)
    assert nodes.set_index("node_id").degree[MEMBRANE_POTENTIAL_NODE] == counts[MEMBRANE_POTENTIAL_NODE]


def test_parse_reactome_sbml_reads_participants_and_modifier_roles():
    species, reactions = parse_reactome_sbml(REACTOME_SBML)
    assert species["species_1002"].compartment == "synaptic vesicle lumen" and species["species_1002"].chebi_ids == ["CHEBI:18243"]
    assert species["species_2000"].uniprot_ids == ["P35498"]
    entry = next(reaction for reaction in reactions if reaction.reaction_id == "500")
    assert entry.reactants == [("species_1000", 1.0)] and entry.catalysts == ["species_2000"] and not entry.inhibitors


def test_read_human_gem_participants_keeps_stoichiometry():
    participants = read_human_gem_participants(HUMAN_GEM_SBML, {SODIUM, POTASSIUM, CHLORIDE})
    assert ("in", SODIUM, "c", 3.0) in participants["MAR05429"]
    assert ("out", SODIUM, "e", 3.0) in participants["MAR05429"]
    assert "MAR07636" not in participants  # no ion among its participants


# The built variant the two tests below read: the neuronal variant of the confirmatory graph, which the graphs stage of
# scripts/rebuild_data_layer.sh writes (its step "neuronal and oxidative variant") with the registered
# --membrane-potential build. Until 20 November 2026 they read data/processed/graph_neuronal, the same builder run on
# the monogenic slice (the pilot graph of data/releases/v0.4), which only that script's optional slice stage builds, so
# they were skipped on every disk whose rebuild did not run it.
NEURONAL_VARIANT = REPOSITORY_ROOT / "data" / "processed" / "graph_full_neuronal"
REGISTERED_RULES = REPOSITORY_ROOT / "configs" / "registered_rules.json"


@pytest.fixture(scope="module")
def built_neuronal_variant() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """The nodes, edges and build summary of NEURONAL_VARIANT; the tests that read it skip where it is not built."""
    if not (NEURONAL_VARIANT / "nodes.parquet").exists():
        pytest.skip(f"{NEURONAL_VARIANT.relative_to(REPOSITORY_ROOT)} is not built here; "
                    "bash scripts/rebuild_data_layer.sh (the graphs stage) builds it")
    return (pd.read_parquet(NEURONAL_VARIANT / "nodes.parquet"), pd.read_parquet(NEURONAL_VARIANT / "edges.parquet"),
            json.loads((NEURONAL_VARIANT / "neuronal_variant_summary.json").read_text()))


def test_built_variant_is_consistent_when_present(built_neuronal_variant):
    nodes, edges, summary = built_neuronal_variant
    assert not (set(edges.source_id) | set(edges.target_id)) - set(nodes.node_id)
    assert (nodes.node_type == "membrane_potential").sum() == 1
    assert len(summary["release_reactions"]) >= 6
    assert summary["voltage_gating_edges"]["Reactome"] > 0
    # Until 20 November 2026 this test also asserted summary["membrane_potential_edges"]["Reactome"] > 0, which held on
    # every build before 26 October 2026: a Reactome reaction moving net charge across the plasma membrane carried a
    # changes_membrane_potential edge into VM_c. From 26 October to 13 December 2026 the registered build was
    # computed_from_the_pools (decision 9.87, amendment item 35), and this test asserted its six pool edges, weights
    # summing to 1, as the only entries to VM_c. The registered build since 13 December 2026, pores_and_clamped_pools
    # (decisions 9.112 and 9.113), also makes no reaction charge edge; what enters VM_c is the three cytosolic pool
    # edges in millivolts (the three extracellular pools take weight 0 and get none) and a conductance edge from each
    # conductive pore, all under driving_force. A graph built before that date fails the build check below, which is
    # what it should do: the rebuild that decision 9.112 needs is what makes it pass.
    registered = json.loads(REGISTERED_RULES.read_text())["rules"]["membrane_potential_build"]["value"]
    assert registered == "pores_and_clamped_pools", f"the checks below are those of pores_and_clamped_pools; write those of {registered!r}"
    assert summary["membrane_potential_build"] == registered, \
        f"{NEURONAL_VARIANT.name} was built under {summary['membrane_potential_build']!r}, not the registered {registered!r}"
    assert not summary["membrane_potential_edges"] and not (edges.relation_type == "changes_membrane_potential").any()
    entering = edges[edges.target_id == MEMBRANE_POTENTIAL_NODE]
    assert set(entering.relation_type) == {"driving_force"}
    pools = entering[entering.source_id.str.startswith("NEURON_")].set_index("source_id")
    ion_base = {"Na+": SODIUM, "K+": POTASSIUM, "Cl-": CHLORIDE}
    expected_pools = {neuronal_pool_id(ion_base[ion], letter): (sign, weight)
                      for (ion, letter), (sign, weight) in clamped_pool_edge_weights().items() if weight}
    assert set(pools.index) == set(expected_pools), "the three cytosolic pools alone enter VM_c"
    for pool, (sign, weight) in expected_pools.items():
        assert pools.loc[pool, "sign"] == sign and pools.loc[pool, "weight"] == pytest.approx(weight)
    pores = entering[~entering.source_id.str.startswith("NEURON_")]
    assert len(pores) == sum(summary["conductance_edges"].values()) and (pores.weight > 0).all()
    assert pores.source_id.str.startswith("RCT_").any(), "no Reactome reaction takes a conductance edge into VM_c"
    assert (edges.source_id.str.startswith("RCT_") & edges.target_id.isin(set(pools.index))).any(), \
        "no Reactome reaction fills a pool that enters the membrane potential"


def test_curated_vesicle_chain_and_reverse_transport_in_the_built_variant(built_neuronal_variant):
    """In the built variant a transmitter reaches the cleft by exocytosis only through its vesicle lumen, and reverse
    transport through the plasma-membrane transporter is the one route that bypasses the vesicle."""
    nodes, edges, summary = built_neuronal_variant
    catalysts = edges[edges.relation_type == "catalyzed_by"]
    vesicular = {"SLC18A1", "SLC18A2", "SLC18A3", "SLC32A1", "SLC17A6", "SLC17A7", "SLC17A8"}
    compartment_of = dict(zip(nodes.node_id, nodes.compartment.astype(str)))
    for gene in sorted(vesicular):
        for reaction in catalysts[catalysts.source_id == f"GENE:{gene}"].target_id:
            letters = set(compartment_of.get(reaction, "").split(";"))
            assert not {"c", "e"} <= letters, f"{gene} still catalyses the cytosol-to-extracellular reaction {reaction}"
    # VMAT1 is neuroendocrine, so the curated brain loading reactions are VMAT2 alone (PMID 8643547)
    loading = [reaction for reaction in catalysts[catalysts.source_id == "GENE:SLC18A2"].target_id if reaction.startswith("MAR_")]
    assert loading and not [reaction for reaction in catalysts[catalysts.source_id == "GENE:SLC18A1"].target_id if reaction.startswith("MAR_")]
    # Release draws on the vesicle lumen copy wherever the loading reaction makes one (dopamine, serotonin, GABA,
    # histamine, glycine, noradrenaline); for glutamate and acetylcholine Reactome's loading consumes the cytosolic
    # transmitter straight into the loaded-vesicle complex, so the chain runs through that entity instead.
    node_ids = set(nodes.node_id)
    for reaction, released in summary["release_reactions"].items():
        for base in released:
            if f"{base}v" in node_ids:
                assert ((edges.source_id == f"{base}v") & (edges.target_id == reaction) & (edges.relation_type == "substrate_of")).any()
            else:
                loading = set(edges[(edges.source_id == f"{base}c") & (edges.relation_type == "substrate_of")].target_id)
                complexes = set(edges[edges.source_id.isin(loading) & (edges.relation_type == "product_of")].target_id)
                assert any(node.startswith("RCTE_") for node in complexes), f"{base} reaches release through no loaded vesicle"
    assert ((edges.source_id == "GENE:SLC6A3") & (edges.target_id == "MAR_DOPAMINE_EFFLUX")).any()


def test_a_lumped_human_gem_reaction_is_replaced_by_the_curated_families():
    """Human-GEM's MAR01527 lumps the Nav, HCN, NALCN, ENaC and TPCN families into one sodium reaction, so it can carry
    only one gating sign. The curated split gives each family its own, and the lumped reaction gets no edges at all."""
    curated = [CuratedReaction("MAR_NAV_SODIUM", "sodium entry through voltage-gated sodium channels", (f"{SODIUM}e",), (f"{SODIUM}c",), ("SCN1A",), "test"),
               CuratedReaction("MAR_HCN_SODIUM", "sodium entry through HCN channels", (f"{SODIUM}e",), (f"{SODIUM}c",), ("HCN1",), "test")]
    nodes, edges, relation_types = base_graph()
    nodes = pd.concat([nodes, pd.DataFrame([{"node_id": "MAR01527", "node_type": "reaction", "display_name": "Sodium Transport (Uniport)", "compartment": "c;e",
                                             "is_transport": True, "reversible": True, "subsystem": "Transport reactions", "is_currency": False, "degree": 0}],
                                           columns=NODE_COLUMNS)], ignore_index=True)
    edges = pd.concat([edges, pd.DataFrame([{"source_id": f"{SODIUM}e", "target_id": "MAR01527", "relation_type": "substrate_of", "sign": 1.0, "evidence_source": "Human-GEM"},
                                            {"source_id": "MAR01527", "target_id": f"{SODIUM}c", "relation_type": "product_of", "sign": 1.0, "evidence_source": "Human-GEM"},
                                            {"source_id": "GENE:ATP1A3", "target_id": "MAR01527", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"}],
                                           columns=EDGE_COLUMNS)], ignore_index=True)
    node_table, edge_table, _, summary = run_import(nodes=nodes, edges=edges, curated_reactions=curated,
                                                    replaced_human_gem_reactions={"MAR01527": "lumps families whose gating differs"})
    assert "MAR01527" not in set(node_table.node_id)
    assert not ((edge_table.source_id == "MAR01527") | (edge_table.target_id == "MAR01527")).any()
    assert "MAR01527" in summary["human_gem_reactions_replaced_by_curated_ones"]
    gating = edge_table[edge_table.relation_type == "voltage_gates"].set_index("target_id").sign
    assert gating["MAR_NAV_SODIUM"] == 1.0 and gating["MAR_HCN_SODIUM"] == -1.0
    # both carry sodium inward, so both depolarise, however they are gated
    depolarising = edge_table[edge_table.relation_type == "changes_membrane_potential"].set_index("source_id").sign
    assert depolarising["MAR_NAV_SODIUM"] == 1.0 and depolarising["MAR_HCN_SODIUM"] == 1.0
    assert summary["voltage_gating_edges"].get("curated") == 2


def test_a_mixed_permeability_channel_keeps_its_net_current():
    """HCN passes sodium in and potassium out through one pore. Counted one for one the charges cancel and the
    current would vanish, so its net sign at rest is given explicitly; the pools still see both ions move."""
    sodium_pool, potassium_pool_in, potassium_pool_out = neuronal_pool_id(SODIUM, "c"), neuronal_pool_id(POTASSIUM, "c"), neuronal_pool_id(POTASSIUM, "e")
    mixed = CuratedReaction("MAR_HCN_CURRENT", "mixed current", (f"{SODIUM}e", potassium_pool_in), (sodium_pool, potassium_pool_out), ("HCN1",), "test",
                            membrane_potential_sign=1.0)
    counted = CuratedReaction("MAR_COUNTED", "the same ions without a sign", (f"{SODIUM}e", potassium_pool_in), (sodium_pool, potassium_pool_out), ("ATP1A3",), "test")
    _, edges, _, _ = run_import(curated_reactions=[mixed, counted])
    current = edges[(edges.relation_type == "changes_membrane_potential")].set_index("source_id").sign
    assert current["MAR_HCN_CURRENT"] == 1.0
    assert "MAR_COUNTED" not in current.index  # one sodium in, one potassium out: no net charge, no edge
    gating = edges[edges.relation_type == "voltage_gates"].set_index("target_id").sign
    assert gating["MAR_HCN_CURRENT"] == -1.0
    # the pools are reached through the reaction's own substrate and product edges, once each
    assert ((edges.source_id == "MAR_HCN_CURRENT") & (edges.target_id == sodium_pool) & (edges.relation_type == "product_of")).any()
    assert ((edges.source_id == potassium_pool_in) & (edges.target_id == "MAR_HCN_CURRENT") & (edges.relation_type == "substrate_of")).any()
    assert not ((edges.source_id == "MAR_HCN_CURRENT") & (edges.relation_type == "changes_ion_pool")).any()


def test_reverse_transport_catalysis_gets_its_own_relation_once():
    """Gains are learned per relation, so a transporter given a reaction in each direction has one shared gain over
    both unless the reverse direction carries its own catalysis relation. Only the catalysis edge is separated: the
    substrate and product edges stay the ordinary mass action of a transport reaction."""
    uptake = CuratedReaction("MAR_UPTAKE", "uptake of dopamine", ("MAM01736e",), ("MAM01736c",), ("SLC6A3",), "test")
    efflux = CuratedReaction("MAR_EFFLUX", "reverse transport of dopamine", ("MAM01736c",), ("MAM01736e",), ("SLC6A3",), "test",
                             catalysis_relation="catalyzes_reverse_transport")
    _, edges, relation_types, _ = run_import(curated_reactions=[uptake, efflux])
    catalysis = edges[edges.source_id == "GENE:SLC6A3"].set_index("target_id").relation_type
    assert catalysis["MAR_UPTAKE"] == "catalyzed_by"
    assert catalysis["MAR_EFFLUX"] == "catalyzes_reverse_transport"
    # the two directions still share substrate_of and product_of, which is the same mass action either way
    directed = edges[edges.relation_type.isin(["substrate_of", "product_of"])]
    assert ((directed.source_id == "MAM01736c") & (directed.target_id == "MAR_EFFLUX")).any()
    assert ((directed.source_id == "MAR_UPTAKE") & (directed.target_id == "MAM01736c")).any()
    # "catalyzed_by" is the default, so a careless concatenation would list it twice and shift every relation index
    assert len(relation_types) == len(set(relation_types))
    assert relation_types.count("catalyzes_reverse_transport") == 1


def test_a_curated_reaction_defaults_to_ordinary_catalysis():
    plain = CuratedReaction("MAR_PLAIN", "an ordinary curated reaction", ("MAM01736c",), ("MAM01736e",), ("SLC6A3",), "test")
    _, edges, relation_types, _ = run_import(curated_reactions=[plain])
    assert (edges[edges.source_id == "GENE:SLC6A3"].relation_type == "catalyzed_by").all()
    assert "catalyzes_reverse_transport" not in relation_types


# The computed membrane potential (graph/membrane_potential.py; the owner, 12 October 2026: "Why not just change the
# VM_c to e.g. the Nernst equation", then "Fix the electrical layer"). The importer's default is still
# learned_from_reactions (DEFAULT_MEMBRANE_POTENTIAL_BUILD), so every test above that names no build runs on it; these
# name the other builds explicitly. Until 13 December 2026 this comment called the default "the registered build",
# which it stopped being on 26 October 2026 (decision 9.87); the registered build is the rule membrane_potential_build
# of configs/registered_rules.json.


def test_the_computed_build_replaces_the_reaction_edges_with_six_weighted_pool_edges():
    _, edges, relation_types, summary = run_import(membrane_potential_build="computed_from_the_pools")
    assert summary["membrane_potential_build"] == "computed_from_the_pools"
    assert not (edges.relation_type == "changes_membrane_potential").any()
    assert "changes_membrane_potential" not in relation_types  # an empty relation would cost the encoder parameters
    assert "driving_force" in relation_types and "voltage_gates" in relation_types  # the gating is unchanged
    driving = edges[edges.relation_type == "driving_force"].set_index("source_id")
    expected = {neuronal_pool_id(SODIUM, "c"): -1.0, neuronal_pool_id(SODIUM, "e"): 1.0,
                neuronal_pool_id(POTASSIUM, "c"): -1.0, neuronal_pool_id(POTASSIUM, "e"): 1.0,
                neuronal_pool_id(CHLORIDE, "c"): 1.0, neuronal_pool_id(CHLORIDE, "e"): -1.0}
    assert driving.sign.to_dict() == expected  # both sides of each of the three ions, and no calcium
    assert driving.target_id.unique().tolist() == [MEMBRANE_POTENTIAL_NODE]
    # potassium carries 3.5 times sodium or chloride, its share of the resting leak conductance, and the six sum to 1
    weights = driving.weight.to_dict()
    assert weights[neuronal_pool_id(POTASSIUM, "c")] == pytest.approx(weights[neuronal_pool_id(SODIUM, "c")] * 3.5)
    assert weights[neuronal_pool_id(CHLORIDE, "e")] == pytest.approx(weights[neuronal_pool_id(SODIUM, "e")])
    assert sum(weights.values()) == pytest.approx(1.0)
    assert (edges[edges.relation_type != "driving_force"].weight == 1.0).all()  # only these edges carry a weight of their own


def test_the_registered_build_keeps_every_edge_at_weight_one():
    _, edges, relation_types, summary = run_import()
    assert summary["membrane_potential_build"] == "learned_from_reactions"
    assert (edges.weight == 1.0).all()
    assert (edges.relation_type == "changes_membrane_potential").any() and "changes_membrane_potential" in relation_types


def test_the_computed_build_moves_an_extracellular_ion_of_a_curated_reaction_onto_its_pool():
    curated = [CuratedReaction(reaction_id="MAR_TEST_SODIUM", display_name="sodium entry for the test",
                               substrates=(f"{SODIUM}e",), products=(neuronal_pool_id(SODIUM, "c"),), catalysts=("SCN1A",),
                               evidence="test")]
    _, default_build, _, _ = run_import(curated_reactions=curated)
    _, computed, _, _ = run_import(curated_reactions=curated, membrane_potential_build="computed_from_the_pools")
    # the default build draws the current from the generic extracellular sodium, a currency metabolite that passes
    # nothing on; the computed build draws it from the neuronal extracellular pool, which feeds the potential
    assert ((default_build.source_id == f"{SODIUM}e") & (default_build.target_id == "MAR_TEST_SODIUM")).any()
    assert not ((computed.source_id == f"{SODIUM}e") & (computed.target_id == "MAR_TEST_SODIUM")).any()
    assert ((computed.source_id == neuronal_pool_id(SODIUM, "e")) & (computed.target_id == "MAR_TEST_SODIUM")
            & (computed.relation_type == "substrate_of")).any()


def test_the_potential_reaches_every_reaction_it_did_through_the_pools_it_moves():
    """No reaction that told the potential directly loses its route to it: it moves a pool, and the pools feed VM_c."""
    _, default_build, _, _ = run_import()
    _, computed, _, _ = run_import(membrane_potential_build="computed_from_the_pools")
    told_the_potential = set(default_build[default_build.relation_type == "changes_membrane_potential"].source_id)
    pools = set(computed[computed.relation_type == "driving_force"].source_id)
    reaches_a_pool = set(computed[computed.target_id.isin(pools) | computed.source_id.isin(pools)].source_id) | set(
        computed[computed.target_id.isin(pools)].source_id) | set(computed[computed.source_id.isin(pools)].target_id)
    assert told_the_potential and told_the_potential <= reaches_a_pool


def test_the_constants_reproduce_the_reversal_potentials_of_their_source():
    from mechanistic_pathway_learning.graph.membrane_potential import (
        REPORTED_RESTING_POTENTIAL_MILLIVOLTS,
        conductance_share,
        driving_force_coefficients_millivolts,
        nernst_potential_millivolts,
        passive_resting_potential_millivolts,
        thermal_voltage_millivolts,
    )

    assert thermal_voltage_millivolts() == pytest.approx(26.73, abs=0.01)  # RT/F at 37 degrees Celsius
    # Düsterwald et al. 2018, Table 1, reports E_K -95.1 mV and E_Cl -83.8 mV at these concentrations
    assert nernst_potential_millivolts("K+") == pytest.approx(-95.1, abs=0.1)
    assert nernst_potential_millivolts("Cl-") == pytest.approx(-83.8, abs=0.2)
    assert nernst_potential_millivolts("Na+") > 0  # sodium's equilibrium potential is above rest
    assert conductance_share("K+") == pytest.approx(0.6364, abs=1e-4)
    # the passive potential is 8.2 mV above the reported steady state, which is the source's electrogenic pump current
    assert passive_resting_potential_millivolts() == pytest.approx(-64.38, abs=0.05)
    assert -10.0 < passive_resting_potential_millivolts() - REPORTED_RESTING_POTENTIAL_MILLIVOLTS < 10.0
    coefficients = driving_force_coefficients_millivolts()
    assert coefficients[("K+", "e")] == -coefficients[("K+", "c")] > coefficients[("Na+", "e")] > 0
    assert coefficients[("Cl-", "c")] > 0 > coefficients[("Cl-", "e")]  # chloride is the reverse, its charge is negative


def test_the_law_can_be_built_beside_the_reaction_edges():
    """Deleting the reaction edges costs reach, because a reaction edge is a one-hop route to the potential and a pool
    is two hops away behind its own in-degree, so the third build keeps both routes (see MEMBRANE_POTENTIAL_BUILDS)."""
    _, edges, relation_types, summary = run_import(membrane_potential_build="computed_beside_the_reactions")
    assert summary["membrane_potential_build"] == "computed_beside_the_reactions"
    into_the_potential = edges[edges.target_id == MEMBRANE_POTENTIAL_NODE]
    assert set(into_the_potential.relation_type) == {"changes_membrane_potential", "driving_force"}
    assert "changes_membrane_potential" in relation_types
    law = into_the_potential[into_the_potential.relation_type == "driving_force"]
    assert len(law) == 6 and law.weight.sum() == pytest.approx(1.0)
    assert (into_the_potential[into_the_potential.relation_type == "changes_membrane_potential"].weight == 1.0).all()
    with pytest.raises(ValueError, match="membrane_potential_build must be one of"):
        run_import(membrane_potential_build="nernst")


def test_vglut2_and_vglut3_load_glutamate_into_the_vesicle_lumen_that_release_draws_on():
    """Decision 9.71: Reactome's glutamate loading is catalysed by an entity holding VGLUT1 alone. The curated loading by
    VGLUT2 and VGLUT3 makes the lumen copy, and the release rule makes that copy a substrate of glutamate release."""
    from experiments.build_neuronal_graph_variant import CURATED_REACTIONS, TRANSMITTER_BASES

    loading = next(curated for curated in CURATED_REACTIONS if curated.reaction_id == "MAR_GLUTAMATE_LOADING_VGLUT2_3")
    assert loading.catalysts == ("SLC17A6", "SLC17A8") and "SLC17A7" not in loading.catalysts, "VGLUT1 keeps Reactome's route alone"
    assert loading.products == ("MAM01974v",) and "MAM01974" in TRANSMITTER_BASES
    release = CuratedReaction("MAR_TEST_GLUTAMATE_RELEASE", "release of glutamate", ("MAM01736v",), ("MAM01974e",), ("SYT1",), "test", release="MAM01974")
    nodes, edges, relation_types = base_graph()
    nodes = pd.concat([nodes, pd.DataFrame([{"node_id": "MAM01974c", "node_type": "metabolite", "display_name": "glutamate", "compartment": "c",
                                             "base_metabolite_id": "MAM01974", "is_currency": False, "in_metabolic_layer": True, "degree": 0},
                                            {"node_id": "MAM01974e", "node_type": "metabolite", "display_name": "glutamate", "compartment": "e",
                                             "base_metabolite_id": "MAM01974", "is_currency": False, "in_metabolic_layer": True, "degree": 0}]).reindex(columns=NODE_COLUMNS)],
                      ignore_index=True)
    node_table, edge_table, _, summary = run_import(nodes=nodes, edges=edges, curated_reactions=[loading, release], transmitter_bases={"MAM01736", "MAM01974"})
    assert "MAM01974v" in set(node_table.node_id), "the loading reaction makes the lumen copy"
    for gene in ("SLC17A6", "SLC17A8"):
        assert ((edge_table.source_id == f"GENE:{gene}") & (edge_table.target_id == "MAR_GLUTAMATE_LOADING_VGLUT2_3") & (edge_table.relation_type == "catalyzed_by")).any()
    assert ((edge_table.source_id == "MAM01974v") & (edge_table.target_id == "MAR_TEST_GLUTAMATE_RELEASE") & (edge_table.relation_type == "substrate_of")).any(), \
        "release draws on the lumen copy the VGLUT2 and VGLUT3 loading makes"
    assert summary["release_reactions"]["MAR_TEST_GLUTAMATE_RELEASE"] == ["MAM01974"]


def test_the_calcium_channel_families_open_on_depolarisation_depolarise_and_feed_the_calcium_pool():
    """Decision 9.69: the graph's one voltage-gated calcium entry was Reactome's presynaptic CaV2 reaction. The curated
    CaV1 (L-type) and CaV3 (T-type) reactions carry extracellular Ca2+ into the neuronal calcium pool, open on
    depolarisation and depolarise; the CaV1 reaction takes the alpha2delta and beta subunits as activators."""
    from experiments.build_neuronal_graph_variant import CURATED_REACTIONS

    families = [curated for curated in CURATED_REACTIONS if curated.reaction_id in ("MAR_CAV1_CALCIUM", "MAR_CAV3_CALCIUM")]
    assert len(families) == 2
    _, edges, _, summary = run_import(curated_reactions=families)
    calcium_pool = neuronal_pool_id(CALCIUM, "c")
    for reaction in ("MAR_CAV1_CALCIUM", "MAR_CAV3_CALCIUM"):
        assert ((edges.source_id == f"{CALCIUM}e") & (edges.target_id == reaction) & (edges.relation_type == "substrate_of")).any()
        assert ((edges.source_id == reaction) & (edges.target_id == calcium_pool) & (edges.relation_type == "product_of")).any()
    gating = edges[edges.relation_type == "voltage_gates"].set_index("target_id").sign
    assert gating["MAR_CAV1_CALCIUM"] == 1.0 and gating["MAR_CAV3_CALCIUM"] == 1.0, "both families open on depolarisation"
    depolarising = edges[edges.relation_type == "changes_membrane_potential"].set_index("source_id").sign
    assert depolarising["MAR_CAV1_CALCIUM"] == 1.0 and depolarising["MAR_CAV3_CALCIUM"] == 1.0, "Ca2+ entering depolarises"
    catalysts = edges[edges.relation_type == "catalyzed_by"]
    assert set(catalysts[catalysts.target_id == "MAR_CAV1_CALCIUM"].source_id) == {f"GENE:{gene}" for gene in ("CACNA1C", "CACNA1D", "CACNA1F", "CACNA1S")}
    assert set(catalysts[catalysts.target_id == "MAR_CAV3_CALCIUM"].source_id) == {f"GENE:{gene}" for gene in ("CACNA1G", "CACNA1H", "CACNA1I")}
    activators = edges[(edges.relation_type == "activates") & edges.target_id.isin(["MAR_CAV1_CALCIUM", "MAR_CAV3_CALCIUM"])]
    assert set(activators.target_id) == {"MAR_CAV1_CALCIUM"} and (activators.sign == 1.0).all()
    assert {"GENE:CACNA2D1", "GENE:CACNB2"} <= set(activators.source_id), "gabapentin's subunit and a beta subunit raise the L-type current"
    assert summary["voltage_gating_edges"].get("curated") == 2


def test_an_activator_feeds_its_reaction_and_takes_no_part_in_the_gating():
    """Only the catalysts are pores, so only they decide the voltage gating; a gene cannot be both."""
    pumped = CuratedReaction("MAR_TEST", "a pump with an auxiliary subunit", (f"{SODIUM}c",), (f"{SODIUM}e",), ("ATP1A3",), "test", activators=("CACNA1C",))
    _, edges, _, _ = run_import(curated_reactions=[pumped])
    assert ((edges.source_id == "GENE:CACNA1C") & (edges.target_id == "MAR_TEST") & (edges.relation_type == "activates") & (edges.sign == 1.0)).any()
    assert not ((edges.relation_type == "voltage_gates") & (edges.target_id == "MAR_TEST")).any(), "a voltage-gated gene as an activator gates nothing"
    both = CuratedReaction("MAR_BOTH", "a gene listed twice", (f"{SODIUM}e",), (f"{SODIUM}c",), ("SCN1A",), "test", activators=("SCN1A",))
    with pytest.raises(ValueError, match="catalyst and as an activator"):
        run_import(curated_reactions=[both])


def test_every_calcium_channel_pore_gene_has_one_route_in_the_curated_set():
    """The CaV2 pores (CACNA1A, CACNA1B, CACNA1E) are Reactome's; every other CACNA1 gene is a catalyst of exactly one
    curated reaction, so no family is left without conduction and none is counted twice."""
    from experiments.build_neuronal_graph_variant import CURATED_REACTIONS

    pore_genes = [gene for curated in CURATED_REACTIONS for gene in curated.catalysts if gene.startswith("CACNA1")]
    assert sorted(pore_genes) == ["CACNA1C", "CACNA1D", "CACNA1F", "CACNA1G", "CACNA1H", "CACNA1I", "CACNA1S"]
    assert all(voltage_gating_sign({gene}) == 1.0 for gene in pore_genes)


def test_store_operated_and_atp_gated_entry_depolarise_without_voltage_gating():
    """Decision 9.71: ORAI channels (with STIM as activators) carry calcium in and the P2X receptors sodium; neither family
    is voltage-gated, so neither reaction gets a gating edge, and both depolarise."""
    from experiments.build_neuronal_graph_variant import CURATED_REACTIONS

    families = [curated for curated in CURATED_REACTIONS if curated.reaction_id in ("MAR_ORAI_CALCIUM", "MAR_P2X_CATION_ENTRY")]
    assert len(families) == 2
    _, edges, _, _ = run_import(curated_reactions=families)
    assert ((edges.source_id == "MAR_ORAI_CALCIUM") & (edges.target_id == neuronal_pool_id(CALCIUM, "c")) & (edges.relation_type == "product_of")).any()
    assert ((edges.source_id == "MAR_P2X_CATION_ENTRY") & (edges.target_id == neuronal_pool_id(SODIUM, "c")) & (edges.relation_type == "product_of")).any()
    assert not ((edges.relation_type == "voltage_gates") & edges.target_id.isin(["MAR_ORAI_CALCIUM", "MAR_P2X_CATION_ENTRY"])).any()
    depolarising = edges[edges.relation_type == "changes_membrane_potential"].set_index("source_id").sign
    assert depolarising["MAR_ORAI_CALCIUM"] == 1.0 and depolarising["MAR_P2X_CATION_ENTRY"] == 1.0
    stim = edges[(edges.relation_type == "activates") & (edges.target_id == "MAR_ORAI_CALCIUM")]
    assert set(stim.source_id) == {"GENE:STIM1", "GENE:STIM2"}
    catalysts = edges[(edges.relation_type == "catalyzed_by") & (edges.target_id == "MAR_P2X_CATION_ENTRY")]
    assert len(catalysts) == 7


# Decision 9.75: the organelle calcium stores, the store sensors, the shared chloride pool and the three removal tables.
STORE_SBML = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version1/core" level="3" version="1">
 <model id="stores">
  <listOfCompartments>
   <compartment id="compartment_70101" name="cytosol"/>
   <compartment id="compartment_300" name="extracellular region"/>
   <compartment id="compartment_8" name="endoplasmic reticulum lumen"/>
   <compartment id="compartment_9" name="platelet dense tubular network lumen"/>
  </listOfCompartments>
  <listOfSpecies>
   <species id="species_3000" name="Ca2+ [endoplasmic reticulum lumen]" compartment="compartment_8">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:29108</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_3001" name="Ca2+ [cytosol]" compartment="compartment_70101">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:29108</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_3002" name="Ca2+ [platelet dense tubular network lumen]" compartment="compartment_9">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:29108</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_3003" name="Cl- [extracellular region]" compartment="compartment_300">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:17996</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_3004" name="Cl- [cytosol]" compartment="compartment_70101">
    <notes><p>Derived from a Reactome SimpleEntity</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:17996</bqbiol:is></rdf:RDF></annotation>
   </species>
   <species id="species_4000" name="RYR tetramer [endoplasmic reticulum membrane]" compartment="compartment_8">
    <notes><p>Derived from a Reactome DefinedSet</p></notes>
    <annotation><rdf:RDF xmlns:rdf="x"><bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:P21817</bqbiol:hasPart><bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:Q9GZU1</bqbiol:hasPart></rdf:RDF></annotation>
   </species>
  </listOfSpecies>
  <listOfReactions>
   <reaction id="reaction_600" name="RYR transports Ca2+ from the ER lumen to the cytosol" reversible="false">
    <listOfReactants><speciesReference species="species_3000" stoichiometry="1" constant="true"/></listOfReactants>
    <listOfProducts><speciesReference species="species_3001" stoichiometry="1" constant="true"/></listOfProducts>
    <listOfModifiers><modifierSpeciesReference species="species_4000" sboTerm="SBO:0000013"/></listOfModifiers>
   </reaction>
   <reaction id="reaction_601" name="SERCA transports cytosolic Ca2+ to the dense tubular network lumen" reversible="false">
    <listOfReactants><speciesReference species="species_3001" stoichiometry="1" constant="true"/></listOfReactants>
    <listOfProducts><speciesReference species="species_3002" stoichiometry="1" constant="true"/></listOfProducts>
   </reaction>
   <reaction id="reaction_602" name="GABA-A receptor transports Cl- from the extracellular region to the cytosol" reversible="false">
    <listOfReactants><speciesReference species="species_3003" stoichiometry="1" constant="true"/></listOfReactants>
    <listOfProducts><speciesReference species="species_3004" stoichiometry="1" constant="true"/></listOfProducts>
   </reaction>
  </listOfReactions>
 </model>
</sbml>
"""
# An ion entity with no pool of its own, for the alias mechanism of decision 9.75 (ion_pool_aliases). Reactome's chloride
# was this base id on Human-GEM v2.0.1 (hydrogen chloride's, reached through the conjugate relation); since 5 December
# 2026 it maps to Human-GEM's chloride itself (decision 9.151 (3), option A), as run_store_import maps it, and the build
# passes no alias.
ALIASED_CHLORIDE_ENTITY = "MAM02144"


def run_store_import(**overrides):
    arguments = dict(sbml_texts=[STORE_SBML], gene_of_uniprot={"P21817": "RYR1", "Q9GZU1": "MCOLN1"},
                     map_chebi_to_human_gem={"CHEBI:29108": CALCIUM, "CHEBI:17996": CHLORIDE}.get)
    arguments.update(overrides)
    return run_import(**arguments)


def run_aliased_chloride_import(**overrides):
    """The Human-GEM v2.0.1 arrangement: Reactome's chloride a second entity, with chloride's charge and no pool of its own."""
    arguments = dict(map_chebi_to_human_gem={"CHEBI:29108": CALCIUM, "CHEBI:17996": ALIASED_CHLORIDE_ENTITY}.get,
                     ion_bases={**ION_BASES, "Cl- (Reactome)": ALIASED_CHLORIDE_ENTITY},
                     ion_charges={**ION_CHARGES, ALIASED_CHLORIDE_ENTITY: -1})
    arguments.update(overrides)
    return run_store_import(**arguments)


def test_the_dense_tubular_network_is_the_platelets_endoplasmic_reticulum():
    assert compartment_letter("platelet dense tubular network lumen") == "r"
    assert compartment_letter("platelet dense tubular network membrane") == "r"


def test_the_organelle_sides_of_the_calcium_channels_are_store_pools_without_a_driving_force():
    nodes, edges, _, summary = run_store_import()
    store = neuronal_pool_id(CALCIUM, "r")
    assert summary["calcium_store_pools"] == [neuronal_pool_id(CALCIUM, letter) for letter in ("i", "l", "m", "r")]
    node_table = nodes.set_index("node_id")
    assert node_table.loc[store, "display_name"] == "Ca2+ (neuronal store, endoplasmic reticulum lumen)" and not node_table.loc[store, "is_currency"]
    # the release draws on the store and fills the cytosolic pool; the pump refills the store, now that the dense tubular network is r
    assert ((edges.source_id == store) & (edges.target_id == "RCT_600") & (edges.relation_type == "substrate_of")).any()
    assert ((edges.source_id == "RCT_600") & (edges.target_id == neuronal_pool_id(CALCIUM, "c")) & (edges.relation_type == "product_of")).any()
    assert ((edges.source_id == "RCT_601") & (edges.target_id == store) & (edges.relation_type == "product_of")).any()
    assert not ((edges.source_id == "RCT_601") & (edges.target_id == neuronal_pool_id(CALCIUM, "c")) & (edges.relation_type == "product_of")).any()
    # store content is not a charge: no driving-force edge and no membrane-potential edge for a movement inside the cell
    assert not ((edges.source_id == store) & (edges.target_id == MEMBRANE_POTENTIAL_NODE)).any()
    assert not (edges.source_id.isin(["RCT_600", "RCT_601"]) & (edges.relation_type == "changes_membrane_potential")).any()


def test_a_fuller_er_store_inhibits_the_stim_sensors():
    _, edges, _, summary = run_store_import()
    sensing = edges[(edges.source_id == neuronal_pool_id(CALCIUM, "r")) & (edges.relation_type == "inhibits")]
    assert sorted(sensing.target_id) == ["GENE:STIM1", "GENE:STIM2"] and set(sensing.sign) == {-1.0}
    assert summary["store_sensor_edges"] == 2


def test_reactomes_chloride_is_human_gems_chloride_and_fills_the_pool_through_its_own_edges():
    """Decision 9.151 (3), option A (the owner, 5 December 2026: "I accept fix A for chloride"): Reactome's chloride maps
    to Human-GEM's, so the GABA-A reaction's cytosolic chloride is the chloride pool itself, filled by the reaction's
    product edge as Reactome's Na+ and K+ reactions fill theirs, with no alias and no changes_ion_pool edge. Its current
    is -1, the arithmetic decision 9.4 fixed. Under the computed build the extracellular side is a pool as well, and the
    reaction draws on it."""
    nodes, edges, _, _ = run_store_import()
    pool = neuronal_pool_id(CHLORIDE, "c")
    assert ((edges.source_id == "RCT_602") & (edges.target_id == pool) & (edges.relation_type == "product_of")).any()
    assert ((edges.source_id == f"{CHLORIDE}e") & (edges.target_id == "RCT_602") & (edges.relation_type == "substrate_of")).any()
    assert not ((edges.source_id == "RCT_602") & (edges.relation_type == "changes_ion_pool")).any()
    membrane = edges[(edges.source_id == "RCT_602") & (edges.target_id == MEMBRANE_POTENTIAL_NODE)]
    assert membrane.relation_type.tolist() == ["changes_membrane_potential"] and membrane.sign.tolist() == [-1.0]
    assert not nodes.node_id.astype(str).str.startswith(ALIASED_CHLORIDE_ENTITY).any(), "one chloride, no second entity"
    _, computed, _, _ = run_store_import(membrane_potential_build="computed_from_the_pools")
    assert ((computed.source_id == neuronal_pool_id(CHLORIDE, "e")) & (computed.target_id == "RCT_602") & (computed.relation_type == "substrate_of")).any()
    assert ((computed.source_id == "RCT_602") & (computed.target_id == pool) & (computed.relation_type == "product_of")).any()
    assert not ((computed.source_id == "RCT_602") & computed.relation_type.isin(["changes_ion_pool", "changes_membrane_potential"])).any()


def test_an_ion_entity_without_a_pool_of_its_own_loads_the_pool_it_shares():
    """The alias mechanism of decision 9.75, on the arrangement it was written for: Reactome's chloride as a second
    entity, kept apart as decision 9.4 ruled (Human-GEM v2.0.1). The build passes no alias since 5 December 2026; the
    mechanism stays in graph/reactome_import.py and is held here."""
    nodes, edges, _, _ = run_aliased_chloride_import(ion_pool_aliases={ALIASED_CHLORIDE_ENTITY: CHLORIDE})
    pool_edge = edges[(edges.source_id == "RCT_602") & (edges.relation_type == "changes_ion_pool")]
    assert pool_edge.target_id.tolist() == [neuronal_pool_id(CHLORIDE, "c")] and pool_edge.sign.tolist() == [1.0]
    assert ((edges.source_id == "RCT_602") & (edges.target_id == MEMBRANE_POTENTIAL_NODE) & (edges.sign == -1.0)).any()
    assert f"{ALIASED_CHLORIDE_ENTITY}c" in set(nodes.node_id), "the aliased entity keeps its own node (decision 9.4)"
    # without the alias the current tells the potential and the pool hears nothing, which was the state before 9.75
    _, edges_before, _, _ = run_aliased_chloride_import()
    assert not ((edges_before.source_id == "RCT_602") & (edges_before.relation_type == "changes_ion_pool")).any()
    with pytest.raises(ValueError, match="must be ion bases"):
        run_aliased_chloride_import(ion_pool_aliases={"MAM00001": CHLORIDE})


def test_a_misplaced_human_gem_catalysis_is_removed_before_the_electrical_pass():
    _, edges, _, summary = run_store_import(catalysis_removed={("ATP1A3", "MAR05429"): "a test reason"})
    assert not ((edges.source_id == "GENE:ATP1A3") & (edges.target_id == "MAR05429")).any()
    assert not ((edges.source_id == "MAR05429") & (edges.relation_type == "changes_membrane_potential")).any(), "no brain-expressed catalyst is left"
    assert summary["misplaced_catalysis_removed"] == ["ATP1A3 -> MAR05429 (MAR05429): a test reason"]
    with pytest.raises(ValueError, match="does not hold"):
        run_store_import(catalysis_removed={("ATP1A3", "MAR04956"): "not a catalyst of it"})


def test_a_member_removed_from_a_reactome_set_keeps_its_gene_node():
    nodes, edges, _, summary = run_store_import(entity_members_removed={("MCOLN1", "RCTE_4000"): "lysosomal"})
    assert ((edges.source_id == "GENE:RYR1") & (edges.target_id == "RCTE_4000") & (edges.relation_type == "member_of")).any()
    assert not ((edges.source_id == "GENE:MCOLN1") & (edges.target_id == "RCTE_4000")).any()
    assert "GENE:MCOLN1" in set(nodes.node_id)
    assert summary["entity_members_removed"] == ["MCOLN1 -> RCTE_4000 (RYR tetramer): lysosomal"]
    with pytest.raises(ValueError, match="does not give"):
        run_store_import(entity_members_removed={("SCN1A", "RCTE_4000"): "not a member"})


def test_a_curated_counter_ion_current_activates_the_release_it_balances():
    tric = CuratedReaction("MAR_TRIC_TEST", "potassium countercurrent into the ER", (f"{POTASSIUM}c",), (f"{POTASSIUM}r",), ("TMEM38B",),
                           "test", activates_reactions=("RCT_600",))
    nodes, edges, _, _ = run_store_import(curated_reactions=[tric])
    assert ((edges.source_id == "MAR_TRIC_TEST") & (edges.target_id == "RCT_600") & (edges.relation_type == "activates") & (edges.sign == 1.0)).any()
    assert ((edges.source_id == "GENE:TMEM38B") & (edges.target_id == "MAR_TRIC_TEST") & (edges.relation_type == "catalyzed_by")).any()
    node_table = nodes.set_index("node_id")
    assert node_table.loc[f"{POTASSIUM}r", "is_currency"], "the luminal potassium copy is currency by name, a sink"
    assert not ((edges.source_id == "MAR_TRIC_TEST") & (edges.relation_type == "changes_membrane_potential")).any()
    with pytest.raises(ValueError, match="not a reaction node"):
        run_store_import(curated_reactions=[CuratedReaction("MAR_X", "x", (f"{POTASSIUM}c",), (f"{POTASSIUM}r",), ("TMEM38B",), "test", activates_reactions=("RCT_999",))])


def test_the_lysosomal_release_of_the_curated_set_draws_on_the_lysosomal_store():
    from experiments.build_neuronal_graph_variant import CURATED_REACTIONS, HUMAN_GEM_CATALYSIS_REMOVED, ION_POOL_ALIASES, REACTOME_ENTITY_MEMBERS_REMOVED

    organelle = [curated for curated in CURATED_REACTIONS
                 if curated.reaction_id in ("MAR_TRPML_CALCIUM_RELEASE", "MAR_TRIC_A_POTASSIUM", "MAR_TRIC_B_POTASSIUM", "MAR_TMEM175_POTASSIUM")]
    assert len(organelle) == 4
    # one chloride since 5 December 2026 (decision 9.151 (3), option A); {"MAM02144": "MAM01442"} on Human-GEM v2.0.1
    assert ION_POOL_ALIASES == {}
    assert {(gene, entity) for gene, entity in REACTOME_ENTITY_MEMBERS_REMOVED if gene.startswith("MCOLN")} == {
        ("MCOLN1", "RCTE_3295582"), ("MCOLN2", "RCTE_3295582"), ("MCOLN3", "RCTE_3295582")}
    # MAR07629's five SERCA and SPCA rows went with v2.1.1, which deprecated MAR07629 into the PMCA reaction MAR00119
    # (decision 9.151 (3)); NCLX's row stays
    assert set(HUMAN_GEM_CATALYSIS_REMOVED) == {("SLC8B1", "MAR09580")}
    # the ER release reactions the TRIC currents activate are Reactome's, absent from this small graph, so only the lysosomal one is imported here
    _, edges, _, _ = run_store_import(curated_reactions=[curated for curated in organelle if curated.reaction_id == "MAR_TRPML_CALCIUM_RELEASE"])
    assert ((edges.source_id == neuronal_pool_id(CALCIUM, "l")) & (edges.target_id == "MAR_TRPML_CALCIUM_RELEASE") & (edges.relation_type == "substrate_of")).any()
    assert ((edges.source_id == "MAR_TRPML_CALCIUM_RELEASE") & (edges.target_id == neuronal_pool_id(CALCIUM, "c")) & (edges.relation_type == "product_of")).any()
    for tric in organelle:
        if tric.reaction_id.startswith("MAR_TRIC"):
            assert "RCT_2855020" in tric.activates_reactions
    assert next(curated for curated in organelle if curated.reaction_id == "MAR_TMEM175_POTASSIUM").activates_reactions == ()


def test_the_member_removals_of_amendment_37a_are_the_ruled_rows_and_no_others():
    """Amendment item 37a, coded on 27 November 2026 for the rows whose Reactome entity the repository names
    (docs/item37_rulings_draft_2026-11-13.md, the appendix and section 5). (iii): the muscle-type nicotinic subunits
    leave the six neuronal entities a Fable pass of 13 November 2026 found them in, and CHRNB1, a member of no entity,
    has no row. (v): TRPC4AP, TRPV5 and TRPV6 leave the plasma-membrane TRP set beside the mucolipins of decision 9.75,
    each reason naming the Fable pass of 27 November 2026 that read their sources and its independent Fable check of
    28 November 2026, as the check's record names them (docs/records/2026-11/item37a_pass_check_2026-11-28.md). The
    seven anoctamins of (v) are not rows of this table: since 12 December 2026 they are
    REACTOME_REACTION_CATALYSTS_REMOVED, keyed by RCT_2684901 because the repository records no id for its catalyst
    entity (tests/test_item37a_structure.py). The six Kir genes of (v) are owed and not here, so this test changes when
    they are added."""
    from experiments.build_neuronal_graph_variant import REACTOME_ENTITY_MEMBERS_REMOVED

    muscle_subunit_rows = ({("CHRNA1", entity) for entity in ("RCTE_629600", "RCTE_629592", "RCTE_629586", "RCTE_629581")}
                           | {(gene, entity) for gene in ("CHRND", "CHRNE", "CHRNG") for entity in ("RCTE_629590", "RCTE_629576")})
    trp_set_rows = {(gene, "RCTE_3295582") for gene in ("MCOLN1", "MCOLN2", "MCOLN3", "TRPC4AP", "TRPV5", "TRPV6")}
    assert set(REACTOME_ENTITY_MEMBERS_REMOVED) == muscle_subunit_rows | trp_set_rows
    assert all("37a (iii)" in REACTOME_ENTITY_MEMBERS_REMOVED[row] for row in muscle_subunit_rows)
    assert all("37a (v)" in REACTOME_ENTITY_MEMBERS_REMOVED[(gene, "RCTE_3295582")] for gene in ("TRPC4AP", "TRPV5", "TRPV6"))
    assert all("docs/records/2026-11/item37a_pass_check_2026-11-28.md" in REACTOME_ENTITY_MEMBERS_REMOVED[(gene, "RCTE_3295582")]
               for gene in ("TRPC4AP", "TRPV5", "TRPV6")), "each 37a (v) row names the check that read its sources"
    assert all("Fable pass of 27 November 2026" in REACTOME_ENTITY_MEMBERS_REMOVED[(gene, "RCTE_3295582")]
               and "independent Fable check of 28 November 2026" in REACTOME_ENTITY_MEMBERS_REMOVED[(gene, "RCTE_3295582")]
               for gene in ("TRPC4AP", "TRPV5", "TRPV6")), "each 37a (v) row names the pass and its check as the record does"
    rows_of_37a = muscle_subunit_rows | {(gene, "RCTE_3295582") for gene in ("TRPC4AP", "TRPV5", "TRPV6")}
    assert all("docs/item37_rulings_draft_2026-11-13.md" in REACTOME_ENTITY_MEMBERS_REMOVED[row] for row in rows_of_37a), \
        "each row's reason names where its ruling and sources are recorded"
    genes_removed = {gene for gene, _ in REACTOME_ENTITY_MEMBERS_REMOVED}
    assert "CHRNB1" not in genes_removed
    assert not any(gene.startswith(("ANO", "KCNJ")) for gene in genes_removed), "the anoctamins are keyed by reaction; the Kir rows are owed"


def test_a_release_directory_without_exports_is_refused(tmp_path):
    """Globbing a directory that does not exist returns nothing, so a build pointed at the wrong release imported no
    Reactome pathway and said nothing (4 November 2026: the default v97 against a fetched v98). The refusal names the
    release directories that are present."""
    from mechanistic_pathway_learning.graph.reactome_import import reactome_export_paths

    (tmp_path / "reactome" / "v98").mkdir(parents=True)
    (tmp_path / "reactome" / "v98" / "R-HSA-1.sbml").write_text("<sbml/>")
    with pytest.raises(FileNotFoundError, match="v98"):
        reactome_export_paths(tmp_path / "reactome" / "v97")
    assert [path.name for path in reactome_export_paths(tmp_path / "reactome" / "v98")] == ["R-HSA-1.sbml"]


# The pores-and-clamped-pools build of amendment item 37 (decisions 9.112 and 9.113; the owner, 4, 7 and 8 November
# 2026). It exists because the pool route alone carries the opposite of the electrical sign for 376 of 382
# charge-moving reactions, so a conductive pore reaches VM_c directly instead.


# The per-ion channel-term sets of decision 9.129 (2). Empty sets where a test does not exercise the ion-matched test:
# the named mixed-cation classes ignore them, which test_a_mixed_cation_pore_reaches_the_potential_at_its_own_reversal_potential
# relies on.
NO_ION_CHANNEL_GENES = {"Na+": set(), "K+": set(), "Cl-": set(), "Ca2+": set()}


def test_the_pores_build_makes_no_reaction_charge_edges():
    """No reaction makes a changes_membrane_potential edge under this build. That does NOT keep the divisor at VM_c at
    1, which this test's name claimed until 12 November 2026 (decision 9.129 (i)): the conductance edges enter VM_c
    under driving_force and so enter the divisor."""
    _, edges, relation_types, summary = run_import(membrane_potential_build="pores_and_clamped_pools",
                                                   pore_genes={"SCN1A"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    assert summary["membrane_potential_build"] == "pores_and_clamped_pools"
    assert not (edges.relation_type == "changes_membrane_potential").any()
    assert "changes_membrane_potential" not in relation_types
    assert "driving_force" in relation_types and "voltage_gates" in relation_types


def test_the_pores_build_puts_the_pools_in_millivolts_and_drops_the_extracellular_three():
    """Each cytosolic pool edge is c_i S_i g_i |E_i - V_rest| in millivolts, the conductance edges' unit (decision 9.129
    (1), the owner, 12 November 2026): 1.306, 0.094 and 0.896, where every build before carried the rescaled shares
    0.105, 0.013 and 0.882. The three extracellular pools take weight 0 and so get no edge (ruled 7 November 2026)."""
    _, edges, _, _ = run_import(membrane_potential_build="pores_and_clamped_pools", pore_genes={"SCN1A"},
                                pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    pools = edges[(edges.relation_type == "driving_force")
                  & edges.source_id.str.startswith("NEURON_")].set_index("source_id")
    assert pools.sign.to_dict() == {neuronal_pool_id(SODIUM, "c"): -1.0, neuronal_pool_id(POTASSIUM, "c"): -1.0,
                                    neuronal_pool_id(CHLORIDE, "c"): 1.0}
    assert pools.weight[neuronal_pool_id(SODIUM, "c")] == pytest.approx(1.306, abs=0.001)
    assert pools.weight[neuronal_pool_id(POTASSIUM, "c")] == pytest.approx(0.094, abs=0.001)
    assert pools.weight[neuronal_pool_id(CHLORIDE, "c")] == pytest.approx(0.896, abs=0.001)
    for letter_pool in (neuronal_pool_id(SODIUM, "e"), neuronal_pool_id(POTASSIUM, "e"), neuronal_pool_id(CHLORIDE, "e")):
        assert letter_pool not in pools.index, "an extracellular pool of weight 0 must get no edge"


def test_a_mixed_cation_pore_reaches_the_potential_at_its_own_reversal_potential():
    """SCN1A is Nav, whose reversal potential is +47.9 mV rather than E_Na +62.5, and whose weight is 22.77 mV. It
    takes its edge with every per-ion set empty, because the ion-matched test is for single-ion pores only."""
    _, edges, _, summary = run_import(membrane_potential_build="pores_and_clamped_pools", pore_genes={"SCN1A"},
                                      pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    pore = edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")]
    assert len(pore) == 1, pore
    assert pore.iloc[0].sign == 1.0, "a sodium pore depolarises"
    assert pore.iloc[0].weight == pytest.approx(22.77, abs=0.01)
    assert pore.iloc[0].target_id == MEMBRANE_POTENTIAL_NODE
    assert "Nav" in pore.iloc[0].evidence_source
    assert summary["conductance_edges"] == {"Nav": 1}
    assert summary["excluded_by_the_ion_matched_test"] == []


def nicotinic_sbml_with_entity(entity_species_id: str, member_accessions: tuple[str, ...]) -> str:
    """REACTOME_SBML with its sodium channel set replaced by a nicotinic receptor entity of the given Reactome species id
    and members, so that the build script's real rows for that entity can run through the importer. The accessions
    are fixture strings, mapped to gene symbols by the caller's gene_of_uniprot."""
    member_parts = "".join(f'<bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:{accession}</bqbiol:hasPart>'
                           for accession in member_accessions)
    replacements = [
        ('<species id="species_2000" name="Voltage gated Na+ channel [cytosol]"',
         f'<species id="{entity_species_id}" name="nicotinic receptor fixture [plasma membrane]"'),
        ('<bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:P35498</bqbiol:hasPart>', member_parts),
        ('<modifierSpeciesReference species="species_2000"', f'<modifierSpeciesReference species="{entity_species_id}"'),
    ]
    sbml = REACTOME_SBML
    for old, new in replacements:
        assert sbml.count(old) == 1, old
        sbml = sbml.replace(old, new)
    return sbml


def test_a_muscle_subunit_leaves_a_nicotinic_entity_and_the_reaction_keeps_the_amended_neuronal_weight():
    """Amendment items 37a (iii) and 37d together, through the importer: the build script's own row takes CHRNA1 out of
    RCTE_629600, the catalyst of RCT_622326, keeping its gene node; the reaction keeps its neuronal catalyst and takes
    the neuronal nicotinic weight at Nutter and Adams 1995's P_K/P_Na 1.23, 18.80 mV, where 1.2 gave 18.83 until
    27 November 2026."""
    from experiments.build_neuronal_graph_variant import REACTOME_ENTITY_MEMBERS_REMOVED

    rows_of_this_entity = {key: why for key, why in REACTOME_ENTITY_MEMBERS_REMOVED.items() if key[1] == "RCTE_629600"}
    assert set(rows_of_this_entity) == {("CHRNA1", "RCTE_629600")}
    nodes, edges, _, summary = run_import(
        sbml_texts=[nicotinic_sbml_with_entity("species_629600", ("FIXTUREALPHAONE", "FIXTUREALPHATHREE"))],
        gene_of_uniprot={"FIXTUREALPHAONE": "CHRNA1", "FIXTUREALPHATHREE": "CHRNA3", "P21579": "SYT1"},
        membrane_potential_build="pores_and_clamped_pools", pore_genes={"CHRNA1", "CHRNA3"},
        pore_genes_by_ion=NO_ION_CHANNEL_GENES, entity_members_removed=rows_of_this_entity)
    members = edges[(edges.relation_type == "member_of") & (edges.target_id == "RCTE_629600")]
    assert set(members.source_id) == {"GENE:CHRNA3"}
    assert "GENE:CHRNA1" in set(nodes.node_id), "the gene node stays"
    assert summary["entity_members_removed"] == [
        f"CHRNA1 -> RCTE_629600 (nicotinic receptor fixture): {rows_of_this_entity[('CHRNA1', 'RCTE_629600')]}"]
    pore = edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")]
    assert len(pore) == 1, pore
    assert pore.iloc[0].weight == pytest.approx(18.80, abs=0.01)
    assert "nicotinic, neuronal" in pore.iloc[0].evidence_source
    assert summary["conductance_edges"] == {"nicotinic, neuronal": 1}


def test_the_pores_build_refuses_to_run_without_the_pore_genes():
    """Without the pore set the build would silently make no conductance edge, which looks like item 35 with
    reweighted pools rather than like item 37: the graph would carry the sign defect decision 9.112 found while
    appearing to be the build that repairs it. Without the per-ion sets it would give edges to the mixed-cation
    classes alone and look complete. So it refuses either way rather than building something misleading."""
    with pytest.raises(ValueError, match="needs pore_genes_by_ion"):
        run_import(membrane_potential_build="pores_and_clamped_pools", pore_genes={"SCN1A"})
    with pytest.raises(ValueError, match="needs pore_genes, the genes annotated with GO:0005216"):
        run_import(membrane_potential_build="pores_and_clamped_pools", pore_genes=set(),
                   pore_genes_by_ion=NO_ION_CHANNEL_GENES)


def test_a_reaction_whose_catalysts_are_not_channels_gets_no_conductance_edge():
    """The GO annotation is required per reaction and not inferred from the ions it moves: with a pore set that names
    no catalyst of any reaction here, nothing takes a conductance edge however much charge it moves."""
    _, edges, _, summary = run_import(membrane_potential_build="pores_and_clamped_pools",
                                      pore_genes={"KCNQ2"},  # a real channel gene, catalysing nothing in the fixture
                                      pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "K+": {"KCNQ2"}})
    assert edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")].empty
    assert summary["conductance_edges"] == {}


def test_a_channel_by_go_that_moves_several_ions_is_recorded_rather_than_given_an_edge():
    """GO admits carriers, so a reaction that passes the term but is neither a single-ion flux nor a named
    mixed-cation class gets no edge and is counted in the summary. The Na+/K+-ATPase and NKCC1 are the two here; in
    the built graph neither reaches this test, since neither gene carries GO:0005216 at all."""
    _, edges, _, summary = run_import(membrane_potential_build="pores_and_clamped_pools",
                                      pore_genes={"ATP1A3", "SLC12A2"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    assert edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")].empty
    assert summary["conductance_edges"] == {}
    assert len(summary["pores_without_a_conductance_edge"]) == 2
    assert all("moves" in entry for entry in summary["pores_without_a_conductance_edge"])


# Two single-ion Human-GEM reactions for the ion-matched test, beside the shared fixture rather than in it: a potassium
# efflux catalysed by KCNJ2, a potassium channel, and a sodium uptake catalysed by SLC1A4, which GO annotates with
# chloride channel activity (IDA) but which moves the sodium of an electroneutral amino-acid exchange (decision 9.129
# (2)). Potassium is MAM02200 and sodium MAM02519, as in the pump above.
SINGLE_ION_HUMAN_GEM_SBML = HUMAN_GEM_SBML.replace("</model></sbml>", """ <reaction id="R_MARK0001" name="potassium efflux" reversible="false">
  <listOfReactants><speciesReference species="M_MAM02200c" stoichiometry="1" constant="true"/></listOfReactants>
  <listOfProducts><speciesReference species="M_MAM02200e" stoichiometry="1" constant="true"/></listOfProducts>
 </reaction>
 <reaction id="R_MARN0001" name="sodium uptake by an amino acid exchanger" reversible="false">
  <listOfReactants><speciesReference species="M_MAM02519e" stoichiometry="1" constant="true"/></listOfReactants>
  <listOfProducts><speciesReference species="M_MAM02519c" stoichiometry="1" constant="true"/></listOfProducts>
 </reaction>
</model></sbml>""")


def run_import_with_single_ion_reactions(**overrides):
    nodes, edges, _ = base_graph()
    reaction_rows = [{"node_id": reaction, "node_type": "reaction", "display_name": reaction, "compartment": "c;e",
                      "is_transport": True, "reversible": False, "subsystem": "Transport reactions", "is_currency": False,
                      "degree": 0} for reaction in ("MARK0001", "MARN0001")]
    gene_rows = [{"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene,
                  "in_metabolic_layer": True, "degree": 0} for gene in ("KCNJ2", "SLC1A4")]
    nodes = pd.concat([nodes, pd.DataFrame(reaction_rows + gene_rows).reindex(columns=NODE_COLUMNS)], ignore_index=True)
    edges = pd.concat([edges, pd.DataFrame([
        {"source_id": "GENE:KCNJ2", "target_id": "MARK0001", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"},
        {"source_id": "GENE:SLC1A4", "target_id": "MARN0001", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"}],
        columns=EDGE_COLUMNS)], ignore_index=True)
    arguments = dict(nodes=nodes, edges=edges, membrane_potential_build="pores_and_clamped_pools",
                     human_gem_participants=read_human_gem_participants(SINGLE_ION_HUMAN_GEM_SBML, set(ION_BASES.values())),
                     brain_expressed_genes={"ATP1A3", "SLC12A2", "SLC18A2", "KCNJ2", "SLC1A4"},
                     pore_genes={"KCNJ2", "SLC1A4"})
    arguments.update(overrides)
    return run_import(**arguments)


def test_a_single_ion_pore_needs_the_channel_term_of_the_ion_it_moves():
    """Both catalysts pass the root term GO:0005216 and both reactions move one ion, so before decision 9.129 (2) both
    took a conductance edge. Now KCNJ2's potassium efflux does, at the potassium weight 14.3 mV with the
    hyperpolarising sign, and SLC1A4's sodium uptake does not, because SLC1A4 carries the chloride channel term and not
    the sodium one; it is listed in the summary rather than dropped silently."""
    _, edges, _, summary = run_import_with_single_ion_reactions(
        pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "K+": {"KCNJ2"}, "Cl-": {"SLC1A4"}})
    pores = edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")].set_index("source_id")
    assert list(pores.index) == ["MARK0001"]
    assert pores.loc["MARK0001", "sign"] == -1.0
    assert pores.loc["MARK0001", "weight"] == pytest.approx(14.3, abs=0.05)
    assert summary["conductance_edges"] == {"K+": 1}
    assert len(summary["excluded_by_the_ion_matched_test"]) == 1
    excluded = summary["excluded_by_the_ion_matched_test"][0]
    assert excluded.startswith("MARN0001") and "Na+" in excluded and "SLC1A4" in excluded


def test_the_carrier_takes_its_edge_once_its_own_ion_is_annotated():
    """The test is on the ion, not on the gene: the same reaction passes once its catalyst is in the sodium set, so a
    real sodium pore is not turned away by the rule that turns the carrier away."""
    _, edges, _, summary = run_import_with_single_ion_reactions(
        pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "K+": {"KCNJ2"}, "Na+": {"SLC1A4"}})
    pores = edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")]
    assert sorted(pores.source_id) == ["MARK0001", "MARN0001"]
    assert summary["excluded_by_the_ion_matched_test"] == []


def test_the_other_builds_are_untouched_by_the_pore_genes_arguments():
    """pore_genes and pore_genes_by_ion are read by this build alone, so passing them must change nothing elsewhere."""
    _, without, _, _ = run_import(membrane_potential_build="computed_from_the_pools")
    _, with_genes, _, _ = run_import(membrane_potential_build="computed_from_the_pools", pore_genes={"SCN1A"},
                                     pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "Na+": {"SCN1A"}})
    assert without.equals(with_genes)


# Construction (c) of decision 9.112, as corrected by decision 9.129 (iii): under pores_and_clamped_pools a pore's ion
# moves the way the electrochemistry sends it at rest, sign(z_i (V_rest - E_i)) (graph/membrane_potential.
# pore_ion_flux_sign), and not the way the source writes it. Until 6 December 2026 no build called that function, so a
# pore written against the electrochemistry (row 9.112 names the six chloride channels Reactome writes as efflux, and
# RCT_1296046 written as influx) loaded its pools the wrong way under every build. The fixture holds a chloride pore
# written as efflux, an inward-rectifier potassium pore written as influx, a chloride carrier and a mixed-cation pore,
# beside the Nav pore of REACTOME_SBML, which Reactome writes in the direction its ion flows.
PORE_FLUX_SPECIES = "".join(
    f'<species id="{species_id}" name="{name}" compartment="{compartment}"><notes><p>Derived from a Reactome SimpleEntity</p></notes>'
    f'<annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId=CHEBI:{chebi}</bqbiol:is></rdf:RDF></annotation></species>\n'
    for species_id, name, compartment, chebi in (
        ("species_5000", "Cl- [extracellular region]", "compartment_300", "17996"),
        ("species_5001", "Cl- [cytosol]", "compartment_70101", "17996"),
        ("species_5002", "K+ [extracellular region]", "compartment_300", "29103"),
        ("species_5003", "K+ [cytosol]", "compartment_70101", "29103"),
        ("species_5004", "Na+ [extracellular region]", "compartment_300", "29101"),
        ("species_5005", "Na+ [cytosol]", "compartment_70101", "29101"),
        ("species_5006", "Mg2+ [extracellular region]", "compartment_300", "18420"),
        ("species_5007", "Mg2+ [cytosol]", "compartment_70101", "18420"))) + "".join(
    f'<species id="{species_id}" name="{name}" compartment="compartment_70101"><notes><p>Derived from a Reactome DefinedSet</p></notes>'
    f'<annotation><rdf:RDF xmlns:rdf="x"><bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:{accession}</bqbiol:hasPart></rdf:RDF></annotation></species>\n'
    for species_id, name, accession in (
        ("species_6000", "chloride channel [plasma membrane]", "FIXTURECLCN2"),
        ("species_6001", "inward rectifier [plasma membrane]", "FIXTUREKCNJ2"),
        ("species_6002", "chloride carrier [plasma membrane]", "FIXTURESLC4A3"),
        ("species_6003", "HCN channel [plasma membrane]", "FIXTUREHCN1")))


def pore_flux_reaction(number: int, name: str, catalyst: str, reactants: tuple, products: tuple) -> str:
    """One Reactome reaction in SBML; reactants and products are (species id, stoichiometry) pairs."""
    def references(pairs):
        return "".join(f'<speciesReference species="{species}" stoichiometry="{amount}" constant="true"/>' for species, amount in pairs)
    return (f'<reaction id="reaction_{number}" name="{name}" reversible="false"><listOfReactants>{references(reactants)}</listOfReactants>'
            f'<listOfProducts>{references(products)}</listOfProducts><listOfModifiers>'
            f'<modifierSpeciesReference species="{catalyst}" sboTerm="SBO:0000013"/></listOfModifiers></reaction>\n')


PORE_FLUX_REACTIONS = (
    pore_flux_reaction(700, "chloride channel transports Cl- from the cytosol to the extracellular region", "species_6000",
                       (("species_5001", 1),), (("species_5000", 1),)),
    pore_flux_reaction(701, "inward rectifier transports K+ from the extracellular region to the cytosol", "species_6001",
                       (("species_5002", 1),), (("species_5003", 1),)),
    pore_flux_reaction(702, "a carrier transports Cl- from the cytosol to the extracellular region", "species_6002",
                       (("species_5001", 1),), (("species_5000", 1),)),
    pore_flux_reaction(703, "HCN channel transports Na+ and K+ from the extracellular region to the cytosol", "species_6003",
                       (("species_5004", 1), ("species_5002", 1)), (("species_5005", 1), ("species_5003", 1))))


def pore_flux_sbml(extra_reactions: str = "") -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version1/core" level="3" version="1">
 <model id="pore_flux">
  <listOfCompartments>
   <compartment id="compartment_70101" name="cytosol"/>
   <compartment id="compartment_300" name="extracellular region"/>
  </listOfCompartments>
  <listOfSpecies>
{PORE_FLUX_SPECIES}  </listOfSpecies>
  <listOfReactions>
{''.join(PORE_FLUX_REACTIONS)}{extra_reactions}  </listOfReactions>
 </model>
</sbml>
"""


PORE_FLUX_CHANNEL_GENES = {"Na+": set(), "K+": {"KCNJ2"}, "Cl-": {"CLCN2"}, "Ca2+": set()}
PORE_FLUX_SUMMARY_KEY = "pores_reoriented_to_the_flux_at_rest"
OTHER_MEMBRANE_POTENTIAL_BUILDS = ("learned_from_reactions", "computed_from_the_pools", "computed_beside_the_reactions")


def run_pore_flux_import(chloride_alias: bool = True, extra_reactions: str = "", **overrides):
    """The pore fixture through the importer. With chloride_alias, the chloride is an entity of its own sharing the
    Human-GEM pool through ion_pool_aliases, as the build gave Reactome's chloride on Human-GEM v2.0.1 (ION_POOL_ALIASES,
    empty since 5 December 2026), so the alias path stays covered; without it, the chloride species are the pool nodes
    themselves, as Reactome's sodium and potassium are, and as Reactome's chloride is since one chloride (decision 9.151
    (3), option A)."""
    chloride_base = ALIASED_CHLORIDE_ENTITY if chloride_alias else CHLORIDE
    arguments = dict(sbml_texts=[REACTOME_SBML, pore_flux_sbml(extra_reactions)],
                     gene_of_uniprot={"P35498": "SCN1A", "P21579": "SYT1", "FIXTURECLCN2": "CLCN2", "FIXTUREKCNJ2": "KCNJ2",
                                      "FIXTURESLC4A3": "SLC4A3", "FIXTUREHCN1": "HCN1"},
                     map_chebi_to_human_gem={"CHEBI:29101": SODIUM, "CHEBI:29103": POTASSIUM, "CHEBI:17996": chloride_base,
                                             "CHEBI:18420": MAGNESIUM, "CHEBI:18243": "MAM01736"}.get,
                     membrane_potential_build="pores_and_clamped_pools", pore_genes={"SCN1A", "CLCN2", "KCNJ2", "HCN1"},
                     pore_genes_by_ion=PORE_FLUX_CHANNEL_GENES)
    if chloride_alias:
        arguments.update(ion_bases={**ION_BASES, "Cl- (Reactome)": ALIASED_CHLORIDE_ENTITY},
                         ion_charges={**ION_CHARGES, ALIASED_CHLORIDE_ENTITY: -1}, ion_pool_aliases={ALIASED_CHLORIDE_ENTITY: CHLORIDE})
    arguments.update(overrides)
    return run_import(**arguments)


def is_substrate(edges: pd.DataFrame, node: str, reaction: str) -> bool:
    return bool(((edges.source_id == node) & (edges.target_id == reaction) & (edges.relation_type == "substrate_of")).any())


def is_product(edges: pd.DataFrame, reaction: str, node: str) -> bool:
    return bool(((edges.source_id == reaction) & (edges.target_id == node) & (edges.relation_type == "product_of")).any())


def pool_edge_signs(edges: pd.DataFrame, reaction: str) -> dict[str, float]:
    rows = edges[(edges.source_id == reaction) & (edges.relation_type == "changes_ion_pool")]
    return dict(zip(rows.target_id, rows.sign))


def reoriented_ions(summary: dict, reaction: str) -> list[str]:
    """What the summary says was turned round on one reaction, the part after its name (which may itself name ions)."""
    return [entry.rsplit("): ", 1)[1] for entry in summary[PORE_FLUX_SUMMARY_KEY] if entry.startswith(f"{reaction} (")]


def test_the_flux_signs_the_tests_below_rest_on():
    from mechanistic_pathway_learning.graph.membrane_potential import pore_ion_flux_sign

    assert pore_ion_flux_sign("Cl-") == -1.0 and pore_ion_flux_sign("Na+") == -1.0, "inward at rest"
    assert pore_ion_flux_sign("K+") == 1.0, "outward at rest"


@pytest.mark.parametrize("chloride_alias", [True, False])
def test_a_chloride_pore_written_as_efflux_loads_the_cytosolic_pool_inward(chloride_alias):
    """RCT_700 is written Cl- cytosol -> extracellular and its catalyst carries the chloride channel term. Chloride moves
    inward through an open pore at rest, so the cytosolic side becomes the product and the extracellular side the
    substrate; under the alias the changes_ion_pool edges take the same direction."""
    _, edges, _, summary = run_pore_flux_import(chloride_alias=chloride_alias)
    cytosolic_pool, extracellular_pool = neuronal_pool_id(CHLORIDE, "c"), neuronal_pool_id(CHLORIDE, "e")
    inside, outside = ((f"{ALIASED_CHLORIDE_ENTITY}c", f"{ALIASED_CHLORIDE_ENTITY}e") if chloride_alias
                       else (cytosolic_pool, extracellular_pool))
    assert is_substrate(edges, outside, "RCT_700") and is_product(edges, "RCT_700", inside)
    assert not is_substrate(edges, inside, "RCT_700") and not is_product(edges, "RCT_700", outside)
    if chloride_alias:
        assert pool_edge_signs(edges, "RCT_700") == {cytosolic_pool: 1.0, extracellular_pool: -1.0}
    else:
        assert pool_edge_signs(edges, "RCT_700") == {}, "the species are the pools, reached by their own edges"
    assert reoriented_ions(summary, "RCT_700") == ["Cl- written outward, moves inward at rest"]
    assert summary["conductance_edges"].get("Cl-") == 1, "the conductance edge is made as before"


def test_a_potassium_pore_written_as_influx_depletes_the_cytosolic_pool():
    """RCT_701 is written K+ extracellular -> cytosol. Potassium leaves through an open pore at rest, so the cytosolic
    pool becomes the substrate (the encoder derives its depletion from substrate_of) and the extracellular pool the
    product."""
    _, edges, _, summary = run_pore_flux_import()
    cytosolic_pool, extracellular_pool = neuronal_pool_id(POTASSIUM, "c"), neuronal_pool_id(POTASSIUM, "e")
    assert is_substrate(edges, cytosolic_pool, "RCT_701") and is_product(edges, "RCT_701", extracellular_pool)
    assert not is_substrate(edges, extracellular_pool, "RCT_701") and not is_product(edges, "RCT_701", cytosolic_pool)
    assert reoriented_ions(summary, "RCT_701") == ["K+ written inward, moves outward at rest"]


def test_a_mixed_cation_pore_is_oriented_ion_by_ion():
    """RCT_703 (HCN, a named mixed-cation class) is written with both Na+ and K+ entering. Sodium enters at rest and
    keeps its edges; potassium leaves at rest and alone is turned round."""
    _, edges, _, summary = run_pore_flux_import()
    assert is_substrate(edges, neuronal_pool_id(SODIUM, "e"), "RCT_703") and is_product(edges, "RCT_703", neuronal_pool_id(SODIUM, "c"))
    assert is_substrate(edges, neuronal_pool_id(POTASSIUM, "c"), "RCT_703") and is_product(edges, "RCT_703", neuronal_pool_id(POTASSIUM, "e"))
    assert not is_substrate(edges, neuronal_pool_id(POTASSIUM, "e"), "RCT_703")
    assert reoriented_ions(summary, "RCT_703") == ["K+ written inward, moves outward at rest"]


def test_a_pore_written_the_way_its_ion_flows_and_every_non_pore_reaction_keep_their_direction():
    """RCT_500 (Nav) is written Na+ inward, which is the flux at rest, so nothing changes and it is not listed.
    RCT_702 moves chloride out like RCT_700 but its catalyst is not a pore, so it keeps the direction written; the
    Human-GEM Na+/K+-ATPase moves potassium in, against a potassium pore's flux, and keeps that too."""
    _, edges, _, summary = run_pore_flux_import()
    assert is_substrate(edges, neuronal_pool_id(SODIUM, "e"), "RCT_500") and is_product(edges, "RCT_500", neuronal_pool_id(SODIUM, "c"))
    assert is_substrate(edges, f"{ALIASED_CHLORIDE_ENTITY}c", "RCT_702") and is_product(edges, "RCT_702", f"{ALIASED_CHLORIDE_ENTITY}e")
    assert pool_edge_signs(edges, "RCT_702") == {neuronal_pool_id(CHLORIDE, "c"): -1.0, neuronal_pool_id(CHLORIDE, "e"): 1.0}
    assert pool_edge_signs(edges, "MAR05429")[neuronal_pool_id(POTASSIUM, "c")] == 1.0
    listed = {entry.split(" ")[0] for entry in summary[PORE_FLUX_SUMMARY_KEY]}
    assert listed == {"RCT_700", "RCT_701", "RCT_703"}


@pytest.mark.parametrize("build", OTHER_MEMBRANE_POTENTIAL_BUILDS)
def test_the_other_builds_keep_every_pore_as_written(build):
    """The re-orientation belongs to pores_and_clamped_pools alone: under every other build the chloride and potassium
    pores keep the direction Reactome writes, nothing is listed, and the pore arguments change nothing."""
    _, edges, _, summary = run_pore_flux_import(membrane_potential_build=build)
    assert is_substrate(edges, f"{ALIASED_CHLORIDE_ENTITY}c", "RCT_700") and is_product(edges, "RCT_700", f"{ALIASED_CHLORIDE_ENTITY}e")
    assert pool_edge_signs(edges, "RCT_700")[neuronal_pool_id(CHLORIDE, "c")] == -1.0
    assert is_substrate(edges, neuronal_pool_id(POTASSIUM, "e"), "RCT_701") and is_product(edges, "RCT_701", neuronal_pool_id(POTASSIUM, "c"))
    assert summary[PORE_FLUX_SUMMARY_KEY] == []
    _, without_pore_arguments, _, _ = run_pore_flux_import(membrane_potential_build=build, pore_genes=frozenset(),
                                                           pore_genes_by_ion=None)
    assert edges.equals(without_pore_arguments)


# Two more Human-GEM reactions for the flux direction, beside the single-ion pair above: a potassium INFLUX catalysed by
# KCNJ2, which the potassium flux at rest turns round, and a sodium EFFLUX catalysed by SLC1A4, which the ion-matched
# test turns away as a carrier (it carries the chloride channel term, not the sodium one) and which so keeps its
# direction. Each has its participant edges on Human-GEM's currency ions, as the built graph gives them.
PORE_FLUX_HUMAN_GEM_SBML = SINGLE_ION_HUMAN_GEM_SBML.replace("</model></sbml>", """ <reaction id="R_MARK0002" name="potassium influx" reversible="false">
  <listOfReactants><speciesReference species="M_MAM02200e" stoichiometry="1" constant="true"/></listOfReactants>
  <listOfProducts><speciesReference species="M_MAM02200c" stoichiometry="1" constant="true"/></listOfProducts>
 </reaction>
 <reaction id="R_MARN0002" name="sodium efflux by an amino acid exchanger" reversible="false">
  <listOfReactants><speciesReference species="M_MAM02519c" stoichiometry="1" constant="true"/></listOfReactants>
  <listOfProducts><speciesReference species="M_MAM02519e" stoichiometry="1" constant="true"/></listOfProducts>
 </reaction>
</model></sbml>""")


def run_human_gem_pore_flux_import(reversible: bool = False, ion_coefficient: float | None = None, **overrides):
    """ion_coefficient: when given, the input edges carry a stoichiometric_coefficient column, as the built graph's
    do (graph/build_physiology_graph.py), at 1 on every edge and at this value on MARK0002's two ion edges."""
    nodes, edges, _ = base_graph()
    reaction_rows = [{"node_id": reaction, "node_type": "reaction", "display_name": reaction, "compartment": "c;e",
                      "is_transport": True, "reversible": reversible and reaction == "MARK0002",
                      "subsystem": "Transport reactions", "is_currency": False, "degree": 0}
                     for reaction in ("MARK0001", "MARN0001", "MARK0002", "MARN0002")]
    gene_rows = [{"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene,
                  "in_metabolic_layer": True, "degree": 0} for gene in ("KCNJ2", "SLC1A4")]
    nodes = pd.concat([nodes, pd.DataFrame(reaction_rows + gene_rows).reindex(columns=NODE_COLUMNS)], ignore_index=True)
    written = [("GENE:KCNJ2", "MARK0001", "catalyzed_by"), ("GENE:SLC1A4", "MARN0001", "catalyzed_by"),
               ("GENE:KCNJ2", "MARK0002", "catalyzed_by"), ("GENE:SLC1A4", "MARN0002", "catalyzed_by"),
               (f"{POTASSIUM}c", "MARK0001", "substrate_of"), ("MARK0001", f"{POTASSIUM}e", "product_of"),
               (f"{POTASSIUM}e", "MARK0002", "substrate_of"), ("MARK0002", f"{POTASSIUM}c", "product_of"),
               (f"{SODIUM}c", "MARN0002", "substrate_of"), ("MARN0002", f"{SODIUM}e", "product_of")]
    edges = pd.concat([edges, pd.DataFrame([{"source_id": source, "target_id": target, "relation_type": relation, "sign": 1.0,
                                             "evidence_source": "Human-GEM"} for source, target, relation in written],
                                           columns=EDGE_COLUMNS)], ignore_index=True)
    if ion_coefficient is not None:
        written_ion_edges = (((edges.source_id == f"{POTASSIUM}e") & (edges.target_id == "MARK0002"))
                             | ((edges.source_id == "MARK0002") & (edges.target_id == f"{POTASSIUM}c")))
        edges = edges.assign(stoichiometric_coefficient=written_ion_edges.map({True: ion_coefficient, False: 1.0}))
    arguments = dict(nodes=nodes, edges=edges, membrane_potential_build="pores_and_clamped_pools",
                     human_gem_participants=read_human_gem_participants(PORE_FLUX_HUMAN_GEM_SBML, set(ION_BASES.values())),
                     brain_expressed_genes={"ATP1A3", "SLC12A2", "SLC18A2", "KCNJ2", "SLC1A4"},
                     pore_genes={"KCNJ2", "SLC1A4"}, pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "K+": {"KCNJ2"}, "Cl-": {"SLC1A4"}})
    arguments.update(overrides)
    return run_import(**arguments)


def test_a_human_gem_pores_pool_edges_follow_the_flux_sign():
    """MARK0002 is a KCNJ2 pore written as potassium influx: its changes_ion_pool edges take pore_ion_flux_sign (the
    cytosolic pool loses, the extracellular one gains) and its own participant edges on the currency ions turn round
    with them. MARK0001, the same pore written as efflux, is unchanged. MARN0002, a sodium efflux the ion-matched test
    turns away, and the Na+/K+-ATPase, which is no pore, keep the direction Human-GEM writes."""
    from mechanistic_pathway_learning.graph.membrane_potential import pore_ion_flux_sign

    _, edges, _, summary = run_human_gem_pore_flux_import()
    potassium_flux = pore_ion_flux_sign("K+")
    expected = {neuronal_pool_id(POTASSIUM, "c"): -potassium_flux, neuronal_pool_id(POTASSIUM, "e"): potassium_flux}
    assert pool_edge_signs(edges, "MARK0002") == expected
    assert pool_edge_signs(edges, "MARK0001") == expected
    assert is_substrate(edges, f"{POTASSIUM}c", "MARK0002") and is_product(edges, "MARK0002", f"{POTASSIUM}e")
    assert not is_substrate(edges, f"{POTASSIUM}e", "MARK0002") and not is_product(edges, "MARK0002", f"{POTASSIUM}c")
    assert pool_edge_signs(edges, "MARN0002") == {neuronal_pool_id(SODIUM, "c"): -1.0, neuronal_pool_id(SODIUM, "e"): 1.0}
    assert is_substrate(edges, f"{SODIUM}c", "MARN0002") and is_product(edges, "MARN0002", f"{SODIUM}e")
    assert any(entry.startswith("MARN0002") for entry in summary["excluded_by_the_ion_matched_test"])
    pump = pool_edge_signs(edges, "MAR05429")
    assert pump[neuronal_pool_id(SODIUM, "c")] == -1.0 and pump[neuronal_pool_id(POTASSIUM, "c")] == 1.0
    assert [entry.split(" ")[0] for entry in summary[PORE_FLUX_SUMMARY_KEY]] == ["MARK0002"]


def test_a_turned_human_gem_pore_edge_keeps_its_stoichiometric_coefficient():
    """A Human-GEM pore's participant edge lives in the input table, so turning it round removes the row and adds it
    back the other way. The row's other columns go with it, the stoichiometric_coefficient that the item-20
    limiting-step pass divides by among them (evaluation/experiment_data.py reads a missing one as 1, so a lost
    coefficient would pass unseen). Before 6 December 2026 the turned edge came out with no coefficient. The value is
    2 here only so that it cannot be mistaken for that fill."""
    _, edges, _, summary = run_human_gem_pore_flux_import(ion_coefficient=2.0)
    assert [entry.split(" ")[0] for entry in summary[PORE_FLUX_SUMMARY_KEY]] == ["MARK0002"]
    turned = edges[((edges.source_id == f"{POTASSIUM}c") & (edges.target_id == "MARK0002")
                    & (edges.relation_type == "substrate_of"))
                   | ((edges.source_id == "MARK0002") & (edges.target_id == f"{POTASSIUM}e")
                      & (edges.relation_type == "product_of"))]
    assert len(turned) == 2
    assert turned.stoichiometric_coefficient.tolist() == [2.0, 2.0]
    assert turned.evidence_source.str.contains("re-oriented to the pore's flux at rest", regex=False).all()
    as_written = edges[((edges.source_id == f"{POTASSIUM}c") & (edges.target_id == "MARK0001"))
                       | ((edges.source_id == "MARK0001") & (edges.target_id == f"{POTASSIUM}e"))]
    assert as_written.stoichiometric_coefficient.tolist() == [1.0, 1.0]


def test_the_turned_human_gem_pore_edges_are_counted_apart_from_what_the_import_left_out():
    """A turned Human-GEM pore edge is in edges_removed as written though the graph still holds it, turned, so the
    summary counts those input rows under human_gem_pore_edges_turned (experiments/report_build_exclusions.py
    subtracts them). MARK0002's two potassium edges are the only ones turned; the Reactome pores' edges are turned in
    place and were never in the input table. Less the turned rows, edges_removed is what the other builds remove."""
    _, _, _, summary = run_human_gem_pore_flux_import()
    assert summary["human_gem_pore_edges_turned"] == 2
    _, _, _, as_written = run_human_gem_pore_flux_import(membrane_potential_build="computed_from_the_pools")
    assert as_written["human_gem_pore_edges_turned"] == 0
    assert summary["edges_removed"] - summary["human_gem_pore_edges_turned"] == as_written["edges_removed"]
    _, _, _, reactome = run_pore_flux_import()
    assert reactome[PORE_FLUX_SUMMARY_KEY] and reactome["human_gem_pore_edges_turned"] == 0


# The cases the ruled text does not settle. Decision 9.112 (c) sets "a pore's flux direction" by sign(V_rest - E_i),
# corrected by 9.129 (iii) to sign(z_i (V_rest - E_i)); neither says how to orient a reversible pore, a pore that moves
# one ion both ways, or a pore that moves an ion with no registered charge and concentrations (magnesium). The build
# refuses each and names it, rather than choosing.


def test_a_reversible_pore_is_refused():
    with pytest.raises(ValueError, match=r"MARK0002 .*reversible"):
        run_human_gem_pore_flux_import(reversible=True)


def test_a_pore_that_moves_one_ion_both_ways_is_refused():
    both_ways = pore_flux_reaction(704, "chloride channel moves Cl- both ways", "species_6000",
                                   (("species_5001", 2), ("species_5000", 1)), (("species_5000", 2), ("species_5001", 1)))
    with pytest.raises(ValueError, match=r"RCT_704 .*both ways"):
        run_pore_flux_import(extra_reactions=both_ways)


def test_a_pore_that_moves_an_ion_without_constants_is_refused():
    magnesium = pore_flux_reaction(705, "HCN channel moves Mg2+ in", "species_6003", (("species_5006", 1),), (("species_5007", 1),))
    with pytest.raises(ValueError, match=r"RCT_705 .*Mg2\+.*no registered"):
        run_pore_flux_import(extra_reactions=magnesium)

# Construction (c) of decision 9.112 meets the population splits of amendment item 37a (ReactionSplit), both under
# pores_and_clamped_pools alone. They were built apart (the turning on main on 6 December 2026, the splits on a branch
# from 4 December 2026) and first met when the branch landed on main on 12 December 2026. A population node of a split
# Human-GEM reaction under a new id takes copies of the reaction's edges, every column kept, among the new edges, so a
# pore population written against its ion's flux has those copies turned in place, and is not counted among the turned
# input rows; a population that keeps the reaction's id keeps its input rows, which are turned as the reaction's own
# would be. A population node carries the reaction's chemistry, so it is refused when the reaction is reversible, as
# the reaction would be: its new id is not in the input node table, which is all the reversibility test read before.
# MARK0002 is the KCNJ2 pore written as potassium influx above, given a second Kir catalyst here (KCNJ12) so that it can
# be split into one population per Kir gene by a row of this test; no ruled row splits it.


def run_split_pore_flux_import(kept_id: bool = False, reversible: bool = False):
    from mechanistic_pathway_learning.graph.reactome_import import PopulationNode, ReactionSplit

    nodes, edges, _ = base_graph()
    reaction_rows = [{"node_id": reaction, "node_type": "reaction", "display_name": reaction, "compartment": "c;e",
                      "is_transport": True, "reversible": reversible and reaction == "MARK0002",
                      "subsystem": "Transport reactions", "is_currency": False, "degree": 0}
                     for reaction in ("MARK0001", "MARN0001", "MARK0002", "MARN0002")]
    gene_rows = [{"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene,
                  "in_metabolic_layer": True, "degree": 0} for gene in ("KCNJ2", "KCNJ12", "SLC1A4")]
    nodes = pd.concat([nodes, pd.DataFrame(reaction_rows + gene_rows).reindex(columns=NODE_COLUMNS)], ignore_index=True)
    written = [("GENE:KCNJ2", "MARK0001", "catalyzed_by"), ("GENE:SLC1A4", "MARN0001", "catalyzed_by"),
               ("GENE:KCNJ2", "MARK0002", "catalyzed_by"), ("GENE:KCNJ12", "MARK0002", "catalyzed_by"),
               ("GENE:SLC1A4", "MARN0002", "catalyzed_by"),
               (f"{POTASSIUM}c", "MARK0001", "substrate_of"), ("MARK0001", f"{POTASSIUM}e", "product_of"),
               (f"{POTASSIUM}e", "MARK0002", "substrate_of"), ("MARK0002", f"{POTASSIUM}c", "product_of"),
               (f"{SODIUM}c", "MARN0002", "substrate_of"), ("MARN0002", f"{SODIUM}e", "product_of")]
    edges = pd.concat([edges, pd.DataFrame([{"source_id": source, "target_id": target, "relation_type": relation, "sign": 1.0,
                                             "evidence_source": "Human-GEM"} for source, target, relation in written],
                                           columns=EDGE_COLUMNS)], ignore_index=True)
    # the built graph's participant edges carry a stoichiometric_coefficient; 2 on MARK0002's ion edges, so that a
    # copy that lost it (read as 1 downstream) would show
    ion_edges = (((edges.source_id == f"{POTASSIUM}e") & (edges.target_id == "MARK0002"))
                 | ((edges.source_id == "MARK0002") & (edges.target_id == f"{POTASSIUM}c")))
    edges = edges.assign(stoichiometric_coefficient=ion_edges.map({True: 2.0, False: 1.0}))
    split = ReactionSplit("MARK0002", (
        PopulationNode("MARK0002" if kept_id else "MARK0002_KCNJ2", ("KCNJ2",), "a test population"),
        PopulationNode("MARK0002_KCNJ12", ("KCNJ12",), "a test population")), "a test split")
    return run_import(nodes=nodes, edges=edges, membrane_potential_build="pores_and_clamped_pools",
                      human_gem_participants=read_human_gem_participants(PORE_FLUX_HUMAN_GEM_SBML, set(ION_BASES.values())),
                      brain_expressed_genes={"ATP1A3", "SLC12A2", "SLC18A2", "KCNJ2", "KCNJ12", "SLC1A4"},
                      pore_genes={"KCNJ2", "KCNJ12", "SLC1A4"},
                      pore_genes_by_ion={"Na+": set(), "K+": {"KCNJ2", "KCNJ12"}, "Cl-": {"SLC1A4"}, "Ca2+": set()},
                      reaction_splits=(split,))


def potassium_participant_edges(edges: pd.DataFrame, reaction: str) -> pd.DataFrame:
    return edges[(((edges.target_id == reaction) & (edges.relation_type == "substrate_of"))
                  | ((edges.source_id == reaction) & (edges.relation_type == "product_of")))
                 & (edges.source_id.str.startswith(POTASSIUM) | edges.target_id.str.startswith(POTASSIUM))]


def test_a_split_pores_population_nodes_are_turned_to_the_flux_at_rest():
    """No population keeps MARK0002, so the reaction goes and each Kir population takes copies of its edges. Each
    copy of the influx is turned round in place to the potassium flux at rest (out of the cytosol), keeping its
    stoichiometric coefficient, and each population's pool edges take the flux sign. The copies were never input rows,
    so human_gem_pore_edges_turned counts none of them."""
    from mechanistic_pathway_learning.graph.membrane_potential import pore_ion_flux_sign

    nodes, edges, _, summary = run_split_pore_flux_import()
    assert "MARK0002" not in set(nodes.node_id)
    assert not ((edges.source_id == "MARK0002") | (edges.target_id == "MARK0002")).any()
    potassium_flux = pore_ion_flux_sign("K+")
    for population in ("MARK0002_KCNJ2", "MARK0002_KCNJ12"):
        assert is_substrate(edges, f"{POTASSIUM}c", population) and is_product(edges, population, f"{POTASSIUM}e")
        turned = potassium_participant_edges(edges, population)
        assert len(turned) == 2
        assert turned.stoichiometric_coefficient.tolist() == [2.0, 2.0]
        assert turned.evidence_source.str.contains("re-oriented to the pore's flux at rest", regex=False).all()
        assert pool_edge_signs(edges, population) == {neuronal_pool_id(POTASSIUM, "c"): -potassium_flux,
                                                      neuronal_pool_id(POTASSIUM, "e"): potassium_flux}
        assert reoriented_ions(summary, population) == ["K+ written inward, moves outward at rest"]
    assert summary["population_splits"] == {"MARK0002": ["MARK0002_KCNJ2", "MARK0002_KCNJ12"]}
    assert summary["human_gem_pore_edges_turned"] == 0


def test_a_population_that_keeps_the_reactions_id_has_its_input_rows_turned_and_counted():
    """MARK0002 keeps KCNJ2 and loses KCNJ12's catalysis to its own population node. MARK0002's two potassium rows are
    input rows, so they are removed as written and added back turned, once each, and counted; the KCNJ12 population's
    copies are turned in place and not counted."""
    _, edges, _, summary = run_split_pore_flux_import(kept_id=True)
    for population in ("MARK0002", "MARK0002_KCNJ12"):
        turned = potassium_participant_edges(edges, population)
        assert set(zip(turned.source_id, turned.target_id)) == {(f"{POTASSIUM}c", population), (population, f"{POTASSIUM}e")}
        assert len(turned) == 2 and turned.stoichiometric_coefficient.tolist() == [2.0, 2.0]
    catalysis = edges[(edges.target_id == "MARK0002") & (edges.relation_type == "catalyzed_by")]
    assert set(catalysis.source_id) == {"GENE:KCNJ2"}
    assert summary["human_gem_pore_edges_turned"] == 2
    assert sorted(entry.split(" ")[0] for entry in summary[PORE_FLUX_SUMMARY_KEY]) == ["MARK0002", "MARK0002_KCNJ12"]


@pytest.mark.parametrize("kept_id", (False, True))
def test_a_population_node_of_a_reversible_pore_is_refused(kept_id):
    """The reaction's reversibility goes with its population nodes: the new node MARK0002_KCNJ12 is named in the
    refusal whether or not MARK0002 itself is kept."""
    with pytest.raises(ValueError, match=r"MARK0002_KCNJ12 .*reversible"):
        run_split_pore_flux_import(kept_id=kept_id, reversible=True)


# Decision 9.151 (ruled 8 December 2026; built 13 December 2026): the calcium-store steps Human-GEM v2.1.1 and Reactome
# both state made one node each (sheet Nos. 24 to 27), Human-GEM's Ca2+[r] on the ER store (No. 24, finding F3), and
# Reactome's BGT-1 uptake left out where Human-GEM's pair states the step (No. 17). The exports below hold the four
# Reactome store reactions as the v98 export writes them (R-HSA-983712 and R-HSA-418594, reduced to one gene per
# catalyst) and BGT-1's uptake (R-HSA-112316).

def simple(species_id, name, compartment, chebi):
    return (f'   <species id="{species_id}" name="{name}" compartment="{compartment}"><notes><p>Derived from a Reactome SimpleEntity</p></notes>'
            f'<annotation><rdf:RDF xmlns:rdf="x"><bqbiol:is xmlns:bqbiol="y">chebiId={chebi}</bqbiol:is></rdf:RDF></annotation></species>')


def protein(species_id, name, compartment, *accessions, kind="DefinedSet"):
    parts = "".join(f'<bqbiol:hasPart xmlns:bqbiol="y">identifiers.org/uniprot:{accession}</bqbiol:hasPart>' for accession in accessions)
    return (f'   <species id="{species_id}" name="{name}" compartment="{compartment}"><notes><p>Derived from a Reactome {kind}</p></notes>'
            f'<annotation><rdf:RDF xmlns:rdf="x">{parts}</rdf:RDF></annotation></species>')


def reaction(number, name, reactants, products, catalysts=(), stimulators=(), inhibitors=()):
    def references(pairs):
        return "".join(f'<speciesReference species="{species}" stoichiometry="{amount}" constant="true"/>' for species, amount in pairs)
    modifiers = "".join(f'<modifierSpeciesReference species="{species}" sboTerm="{term}"/>' for term, group in
                        (("SBO:0000013", catalysts), ("SBO:0000459", stimulators), ("SBO:0000020", inhibitors)) for species in group)
    return (f'   <reaction id="reaction_{number}" name="{name}" reversible="false"><listOfReactants>{references(reactants)}</listOfReactants>'
            f'<listOfProducts>{references(products)}</listOfProducts><listOfModifiers>{modifiers}</listOfModifiers></reaction>')


CALCIUM_STEP_SBML = "\n".join([
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<sbml xmlns="http://www.sbml.org/sbml/level3/version1/core" level="3" version="1"><model id="calcium_steps"><listOfCompartments>',
    '<compartment id="C" name="cytosol"/><compartment id="R" name="endoplasmic reticulum lumen"/><compartment id="G" name="Golgi lumen"/>',
    '<compartment id="E" name="extracellular region"/><compartment id="RM" name="endoplasmic reticulum membrane"/>',
    '<compartment id="GM" name="Golgi membrane"/><compartment id="PM" name="plasma membrane"/></listOfCompartments><listOfSpecies>',
    simple("species_1", "Ca2+ [cytosol]", "C", "CHEBI:29108"), simple("species_2", "Ca2+ [endoplasmic reticulum lumen]", "R", "CHEBI:29108"),
    simple("species_3", "Ca2+ [Golgi lumen]", "G", "CHEBI:29108"), simple("species_4", "H+ [cytosol]", "C", "CHEBI:15378"),
    simple("species_5", "H+ [endoplasmic reticulum lumen]", "R", "CHEBI:15378"), simple("species_6", "ATP [cytosol]", "C", "CHEBI:30616"),
    simple("species_7", "H2O [cytosol]", "C", "CHEBI:15377"), simple("species_8", "ADP [cytosol]", "C", "CHEBI:456216"),
    simple("species_9", "Pi [cytosol]", "C", "CHEBI:43474"), simple("species_10", "I(1,4,5)P3 [cytosol]", "C", "CHEBI:203600"),
    simple("species_11", "Na+ [extracellular region]", "E", "CHEBI:29101"), simple("species_12", "Na+ [cytosol]", "C", "CHEBI:29101"),
    simple("species_13", "Cl- [extracellular region]", "E", "CHEBI:17996"), simple("species_14", "Cl- [cytosol]", "C", "CHEBI:17996"),
    protein("species_20", "ATP2A1-3 [endoplasmic reticulum membrane]", "RM", "P16615"),
    protein("species_21", "SRI [endoplasmic reticulum membrane]", "RM", "P30626", kind="EntityWithAccessionedSequence"),
    protein("species_22", "ATP2C1/2:Mg2+ [Golgi membrane]", "GM", "P98194", kind="Complex"),
    protein("species_23", "ITPR:I(1,4,5)P3 tetramer [endoplasmic reticulum membrane]", "RM", "Q14643", kind="Complex"),
    protein("species_24", "RYR tetramer [endoplasmic reticulum membrane]", "RM", "P21817", kind="Complex"),
    protein("species_25", "SLC6A12 [plasma membrane]", "PM", "P48065", kind="EntityWithAccessionedSequence"),
    '   <species id="species_26" name="ligands of SLC6A12 (BGT-1) [extracellular region]" compartment="E"><notes><p>Derived from a Reactome DefinedSet</p></notes></species>',
    '   <species id="species_27" name="ligands of SLC6A12 (BGT-1) [cytosol]" compartment="C"><notes><p>Derived from a Reactome DefinedSet</p></notes></species>',
    '  </listOfSpecies><listOfReactions>',
    reaction(427910, "ATP2A1-3 transport Ca2+ from cytosol to ER lumen", [("species_1", 2), ("species_5", 2)], [("species_4", 2), ("species_2", 2)],
             catalysts=["species_20"], stimulators=["species_21"]),
    reaction(936883, "ATP2C1/2:Mg2+ transport cytosolic Ca2+ to Golgi lumen", [("species_1", 1), ("species_7", 1), ("species_6", 1)],
             [("species_9", 1), ("species_3", 1), ("species_8", 1)], catalysts=["species_22"]),
    reaction(169683, "IP3R:I(1,4,5)P3 tetramer transports Ca2+ from ER lumen to cytosol", [("species_2", 1)], [("species_1", 1)],
             catalysts=["species_23"], stimulators=["species_10"]),
    reaction(2855020, "RYR tetramers transport Ca2+ from sarcoplasmic reticulum lumen to cytosol", [("species_2", 1)], [("species_1", 1)],
             catalysts=["species_24"], stimulators=["species_1"]),
    reaction(352029, "SLC6A12 (BGT-1)-mediated uptake of GABA and betaine", [("species_26", 1), ("species_13", 2), ("species_11", 3)],
             [("species_12", 3), ("species_14", 2), ("species_27", 1)], catalysts=["species_25"]),
    '  </listOfReactions></model></sbml>'])
ATP, WATER, ADP, PHOSPHATE, PROTON = "MAM01371", "MAM02040", "MAM01285", "MAM02751", "MAM02039"
CALCIUM_STEP_CHEBI = {"CHEBI:29108": CALCIUM, "CHEBI:15378": PROTON, "CHEBI:30616": ATP, "CHEBI:15377": WATER, "CHEBI:456216": ADP,
                      "CHEBI:43474": PHOSPHATE, "CHEBI:29101": SODIUM, "CHEBI:17996": CHLORIDE}
# Human-GEM v2.1.1's store reactions (MAR20213, SERCA into the Golgi, stays as it gives it), BGT-1's GABA transport, and
# MAR29999, a reaction of no release that makes Ca2+[r], to show the store taking every edge left on Human-GEM's Ca2+[r]
CALCIUM_STEP_REACTIONS = {
    "MAR20212": ({f"{ATP}c": 1, f"{CALCIUM}c": 2, f"{WATER}c": 1}, {f"{ADP}c": 1, f"{CALCIUM}r": 2, f"{PROTON}c": 1, f"{PHOSPHATE}c": 1}, ("ATP2A2",)),
    "MAR20213": ({f"{ATP}c": 1, f"{CALCIUM}c": 2, f"{WATER}c": 1}, {f"{ADP}c": 1, f"{CALCIUM}g": 2, f"{PROTON}c": 1, f"{PHOSPHATE}c": 1}, ("ATP2A2",)),
    "MAR20214": ({f"{ATP}c": 1, f"{CALCIUM}c": 1, f"{WATER}c": 1}, {f"{ADP}c": 1, f"{CALCIUM}g": 1, f"{PROTON}c": 1, f"{PHOSPHATE}c": 1}, ("ATP2C1",)),
    "MAR20215": ({f"{CALCIUM}r": 1}, {f"{CALCIUM}c": 1}, ("ITPR1", "RYR1", "TMCO1")),
    "MAR09886": ({"MAM00970e": 1, f"{CHLORIDE}e": 2, f"{SODIUM}e": 3}, {"MAM00970c": 1, f"{CHLORIDE}c": 2, f"{SODIUM}c": 3}, ("SLC6A12",)),
    "MAR29999": ({f"{ATP}c": 1}, {f"{CALCIUM}r": 1}, ()),
}
TMCO1_LEAK = CuratedReaction("MAR_TMCO1_CALCIUM_LEAK", "ER calcium leak through TMCO1", (f"{CALCIUM}r",), (neuronal_pool_id(CALCIUM, "c"),), ("TMCO1",),
                             "test: the TMCO1 leak of decision 9.151, sheet No. 27")
MERGED = {"MAR20212": (("RCT_427910",), "SERCA, No. 24"), "MAR20214": (("RCT_936883",), "SPCA, No. 25"),
          "MAR20215": (("RCT_169683", "RCT_2855020", "MAR_TMCO1_CALCIUM_LEAK"), "release, Nos. 26 and 27")}


def calcium_step_graph(reactions=CALCIUM_STEP_REACTIONS):
    metabolites = {species for substrates, products, _ in reactions.values() for species in list(substrates) + list(products)}
    rows = [{"node_id": species, "node_type": "metabolite", "display_name": species, "compartment": species[-1], "base_metabolite_id": species[:-1],
             "is_currency": True, "in_metabolic_layer": True, "degree": 0} for species in sorted(metabolites)]
    rows += [{"node_id": identifier, "node_type": "reaction", "display_name": identifier, "compartment": "c", "is_transport": True, "reversible": False,
              "subsystem": "Transport reactions", "is_currency": False, "degree": 0} for identifier in reactions]
    genes = sorted({gene for _, _, catalysts in reactions.values() for gene in catalysts})
    rows += [{"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene, "in_metabolic_layer": True, "degree": 0} for gene in genes]
    edges = []
    for identifier, (substrates, products, catalysts) in reactions.items():
        edges += [{"source_id": species, "target_id": identifier, "relation_type": "substrate_of", "sign": 1.0, "evidence_source": "Human-GEM",
                   "stoichiometric_coefficient": float(amount)} for species, amount in substrates.items()]
        edges += [{"source_id": identifier, "target_id": species, "relation_type": "product_of", "sign": 1.0, "evidence_source": "Human-GEM",
                   "stoichiometric_coefficient": float(amount)} for species, amount in products.items()]
        edges += [{"source_id": f"GENE:{gene}", "target_id": identifier, "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR",
                   "stoichiometric_coefficient": 1.0} for gene in catalysts]
    return pd.DataFrame(rows).reindex(columns=NODE_COLUMNS), pd.DataFrame(edges, columns=EDGE_COLUMNS + ["stoichiometric_coefficient"])


def run_calcium_step_import(reactions=CALCIUM_STEP_REACTIONS, **overrides):
    nodes, edges = calcium_step_graph(reactions)
    arguments = dict(sbml_texts=[CALCIUM_STEP_SBML], nodes=nodes, edges=edges, relation_types=["substrate_of", "product_of", "catalyzed_by"],
                     gene_of_uniprot={"P16615": "ATP2A2", "P30626": "SRI", "P98194": "ATP2C1", "Q14643": "ITPR1", "P21817": "RYR1", "P48065": "SLC6A12"},
                     map_chebi_to_human_gem=CALCIUM_STEP_CHEBI.get, ion_bases=ION_BASES, ion_charges=ION_CHARGES, human_gem_participants={},
                     brain_expressed_genes=set(), transmitter_bases=set(), curated_reactions=[TMCO1_LEAK], membrane_potential_build="computed_from_the_pools",
                     human_gem_reactions_merged=MERGED, human_gem_species_on_a_store={("Ca2+", "r"): "test, No. 24"},
                     reactome_reactions_left_out={"352029": (("MAR09886",), "test, No. 17")})
    arguments.update(overrides)
    return import_reactome_layer(**arguments)


def participants_of(edges, reaction_node):
    substrates = set(edges.source_id[(edges.target_id == reaction_node) & (edges.relation_type == "substrate_of")])
    products = set(edges.target_id[(edges.source_id == reaction_node) & (edges.relation_type == "product_of")])
    return substrates, products


def test_the_merged_serca_spca_and_release_nodes_are_one_node_from_both_sources():
    nodes, edges, _, summary = run_calcium_step_import()
    store, cytosol = neuronal_pool_id(CALCIUM, "r"), neuronal_pool_id(CALCIUM, "c")
    for folded in ("MAR20212", "MAR20214", "MAR20215"):
        assert folded not in set(nodes.node_id) and not ((edges.source_id == folded) | (edges.target_id == folded)).any()
    assert set(summary["human_gem_reactions_merged"]) == {"MAR20212", "MAR20214", "MAR20215"}
    # SERCA (No. 24): 2 Ca2+[c] + ATP + H2O + 2 H+[r] -> 2 Ca2+[r] + ADP + Pi + 3 H+[c], the luminal side the ER store
    assert participants_of(edges, "RCT_427910") == ({cytosol, f"{PROTON}r", f"{ATP}c", f"{WATER}c"}, {store, f"{PROTON}c", f"{ADP}c", f"{PHOSPHATE}c"})
    added = edges[(edges.target_id == "RCT_427910") & (edges.source_id == f"{ATP}c")].evidence_source.item()
    assert added.startswith("Human-GEM MAR20212, folded into RCT_427910")
    shared = edges[(edges.source_id == cytosol) & (edges.target_id == "RCT_427910")].evidence_source.item()
    assert shared.startswith("Reactome") and "also Human-GEM MAR20212, folded into this node" in shared
    catalysis = edges[(edges.target_id == "RCT_427910") & (edges.relation_type == "catalyzed_by")].evidence_source.item()
    assert "Human-GEM MAR20212, which names ATP2A2 for this step" in catalysis
    assert ((edges.source_id == "RCTE_21") & (edges.target_id == "RCT_427910") & (edges.relation_type == "activates")).any(), "Reactome's regulators stay"
    # SPCA (No. 25): gains the hydrolysis proton; its product stays the Golgi currency calcium, no Golgi pool
    assert participants_of(edges, "RCT_936883") == ({cytosol, f"{ATP}c", f"{WATER}c"}, {f"{CALCIUM}g", f"{ADP}c", f"{PHOSPHATE}c", f"{PROTON}c"})
    assert neuronal_pool_id(CALCIUM, "g") not in set(nodes.node_id)
    assert "MAR20213" in set(nodes.node_id), "the Golgi pair stays as Human-GEM gives it"
    # ER release (No. 26, option A) and TMCO1 (No. 27, T1): two release nodes and the leak, each store -> cytosolic pool
    for node in ("RCT_169683", "RCT_2855020", "MAR_TMCO1_CALCIUM_LEAK"):
        assert participants_of(edges, node) == ({store}, {cytosol})
    catalysts = {node: set(edges.source_id[(edges.target_id == node) & (edges.relation_type == "catalyzed_by")]) for node in ("RCT_169683", "RCT_2855020")}
    assert catalysts == {"RCT_169683": {"RCTE_23"}, "RCT_2855020": {"RCTE_24"}}
    assert "names ITPR1 for this step" in edges[(edges.target_id == "RCT_169683") & (edges.relation_type == "catalyzed_by")].evidence_source.item()
    assert "names RYR1 for this step" in edges[(edges.target_id == "RCT_2855020") & (edges.relation_type == "catalyzed_by")].evidence_source.item()
    leak = edges[edges.target_id == "MAR_TMCO1_CALCIUM_LEAK"]
    assert set(leak.source_id) == {store, "GENE:TMCO1"} and not (leak.relation_type == "activates").any(), "no IP3 and no calcium gating edge"


def test_human_gem_calcium_in_the_er_is_the_store_pool():
    nodes, edges, _, summary = run_calcium_step_import()
    store = neuronal_pool_id(CALCIUM, "r")
    assert f"{CALCIUM}r" not in set(nodes.node_id) and not ((edges.source_id == f"{CALCIUM}r") | (edges.target_id == f"{CALCIUM}r")).any()
    moved = edges[(edges.source_id == "MAR29999") & (edges.target_id == store)]
    assert moved.relation_type.tolist() == ["product_of"] and moved.stoichiometric_coefficient.tolist() == [1.0]
    assert "on the store pool (test, No. 24)" in moved.evidence_source.item()
    assert summary["human_gem_species_on_a_store"] == {f"{CALCIUM}r": f"onto {store}, {{'product_of': 1}}: test, No. 24"}
    assert summary["human_gem_species_on_a_store_not_in_the_graph"] == []


def test_reactome_bgt1_uptake_is_left_out_where_human_gem_states_it():
    nodes, edges, _, summary = run_calcium_step_import()
    assert "RCT_352029" not in set(nodes.node_id) and summary["reactome_reactions_left_out"][0].startswith("352029 (SLC6A12 (BGT-1)")
    assert not {"RCTE_25", "RCTE_26", "RCTE_27"} & set(nodes.node_id), "the species only the left-out reaction names go with it"
    assert "MAR09886" in set(nodes.node_id)
    _, _, _, absent = run_calcium_step_import(reactome_reactions_left_out={"999": (("MAR09886",), "test")})
    assert absent["reactome_reactions_left_out_not_in_the_exports"] == ["999"] and absent["reactome_reactions_left_out"] == []
    with pytest.raises(ValueError, match="stated by neither source"):
        run_calcium_step_import(reactome_reactions_left_out={"352029": (("MAR09873",), "test")})


def test_a_graph_without_the_store_reactions_is_built_as_before():
    """The slice lineage builds on Human-GEM v2.0.1, which has none of MAR20212 to MAR20216 and no Ca2+[r]: the tables
    then change nothing and the summary lists them as not in the graph."""
    v201 = {identifier: value for identifier, value in CALCIUM_STEP_REACTIONS.items() if identifier in ("MAR09886",)}
    nodes, edges, _, summary = run_calcium_step_import(reactions=v201)
    with_tables = (set(nodes.node_id), len(edges))
    nodes, edges, _, without = run_calcium_step_import(reactions=v201, human_gem_reactions_merged={}, human_gem_species_on_a_store={})
    assert with_tables == (set(nodes.node_id), len(edges))
    assert summary["human_gem_reactions_merged_not_in_the_graph"] == ["MAR20212", "MAR20214", "MAR20215"]
    assert summary["human_gem_species_on_a_store_not_in_the_graph"] == [f"{CALCIUM}r"]


@pytest.mark.parametrize("merged, message", [
    ({"MAR20212": (("RCT_169683",), "wrong target")}, "none of them is catalysed by"),
    ({"MAR20212": (("RCT_999",), "absent target")}, "not a Reactome or curated reaction"),
    ({"MAR20215": (("RCT_169683", "RCT_2855020"), "TMCO1 left on no node")}, r"catalysed by \['TMCO1'\]"),
    ({"MAR20214": (("RCT_427910",), "SPCA's Golgi calcium on SERCA")}, "none of them is catalysed by|opposite sides|not a"),
    ({"MAR20213": (("RCT_936883",), "SERCA's Golgi uptake on SPCA")}, "none of them is catalysed by"),
])
def test_a_merge_that_does_not_fit_its_target_is_refused(merged, message):
    with pytest.raises(ValueError, match=message):
        run_calcium_step_import(human_gem_reactions_merged=merged)


def test_the_build_passes_the_ruled_merges_and_the_left_out_reaction():
    from experiments.build_neuronal_graph_variant import (CURATED_REACTIONS, HUMAN_GEM_REACTIONS_MERGED, HUMAN_GEM_SPECIES_ON_A_STORE,
                                                          REACTOME_REACTIONS_LEFT_OUT)

    assert {reaction: targets for reaction, (targets, _) in HUMAN_GEM_REACTIONS_MERGED.items()} == {
        "MAR20212": ("RCT_427910",), "MAR20214": ("RCT_936883",), "MAR20215": ("RCT_169683", "RCT_2855020", "MAR_TMCO1_CALCIUM_LEAK")}
    assert "MAR20213" not in HUMAN_GEM_REACTIONS_MERGED and "MAR20216" not in HUMAN_GEM_REACTIONS_MERGED, "the Golgi pair is open (sheet Nos. 72 to 77)"
    assert set(HUMAN_GEM_SPECIES_ON_A_STORE) == {("Ca2+", "r")}
    assert {reaction: stated_by for reaction, (stated_by, _) in REACTOME_REACTIONS_LEFT_OUT.items()} == {"352029": ("MAR09886", "MAR09873")}
    leak = next(curated for curated in CURATED_REACTIONS if curated.reaction_id == "MAR_TMCO1_CALCIUM_LEAK")
    assert (leak.substrates, leak.products, leak.catalysts, leak.activators, leak.activates_reactions) == (
        ("MAM01413r",), ("NEURON_MAM01413c",), ("TMCO1",), (), ())
    assert "Ca(2+)-selective ion channel on giant liposomes" in leak.evidence and "biogenesis defects in hundreds" in leak.evidence
