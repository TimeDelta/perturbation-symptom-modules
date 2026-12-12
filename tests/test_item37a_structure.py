"""The structural parts of amendment item 37a, on main since 12 December 2026 (mechanistic_pathway_learning/graph/
reactome_import.py, graph/membrane_potential.py and the tables of experiments/build_neuronal_graph_variant.py): (i) a
reaction's classes are what its catalysts assemble, which replaces the class of the first catalyst gene in sorted order;
(ii) and (v) a reaction split into one node per population, each taking the catalysts that assemble it; (v) the
anoctamins RCT_2684901 loses; (vi) the carriers taken out of the pore test. All of it is read by the
pores_and_clamped_pools build alone. The population weights wait on [P 1], so no test here pins a weight that the
same-pore table would change, only the per-node weight each node takes now. Nax's population node takes the sodium-only
unit with its edge flagged (amendment item 37a, "Amended 8 December 2026, later", option (b);
PopulationNode.conductance_flag), the tests below hold that its row is the only one that flags a conductance, and a
build in which a flagged node takes no conductance edge stops."""
from __future__ import annotations

import dataclasses

import pandas as pd
import pytest

from experiments.build_neuronal_graph_variant import (
    ANOCTAMINS_THAT_ARE_NOT_THIS_PORE,
    CURATED_REACTIONS,
    NAX_CONDUCTANCE_FLAG,
    PORE_TEST_CARRIERS,
    POPULATION_SPLITS,
    REACTOME_ENTITY_MEMBERS_REMOVED,
    REACTOME_REACTION_CATALYSTS_REMOVED,
)
from mechanistic_pathway_learning.graph.build_physiology_graph import propagate_brain_expression_to_reactions
from mechanistic_pathway_learning.graph.membrane_potential import (
    MIXED_PORE_PERMEABILITIES, conductance_edge_for_a_pore, mixed_pore_classes_assembled, mixed_pore_weight_millivolts)
from mechanistic_pathway_learning.graph.reactome_import import (
    MEMBRANE_POTENTIAL_NODE, PopulationNode, ReactionSplit, neuronal_pool_id, read_human_gem_participants, restrict_gene_rule,
    validate_reaction_splits, voltage_gating_sign)
from tests.test_reactome_import import (
    CHLORIDE, EDGE_COLUMNS, HUMAN_GEM_SBML, ION_BASES, NODE_COLUMNS, POTASSIUM, SODIUM, base_graph,
    nicotinic_sbml_with_entity, run_import)

NO_ION_CHANNEL_GENES = {"Na+": set(), "K+": set(), "Cl-": set(), "Ca2+": set()}
BICARBONATE = "MAM02046"
NALCN_WEIGHT = mixed_pore_weight_millivolts(MIXED_PORE_PERMEABILITIES["NALCN"])


def pores(**overrides):
    """run_import under the item-37 build with the given overrides."""
    return run_import(membrane_potential_build="pores_and_clamped_pools", **overrides)


def conductance_edges(edges: pd.DataFrame) -> pd.DataFrame:
    return edges[(edges.relation_type == "driving_force") & ~edges.source_id.str.startswith("NEURON_")].set_index("source_id")


# 37a (i): the classes a reaction's catalysts assemble


def test_every_class_present_is_returned_with_the_catalysts_that_assemble_it():
    assembled = mixed_pore_classes_assembled({"CHRNA3", "CHRNB4", "CHRND", "KCNJ2", "GRINA"})
    assert assembled == {"nicotinic, muscle": frozenset({"CHRND"}), "nicotinic, neuronal": frozenset({"CHRNA3", "CHRNB4"})}
    assert mixed_pore_classes_assembled({"KCNJ2", "CLCN2"}) == {}


def test_a_reaction_whose_catalysts_assemble_two_classes_takes_no_class_by_order():
    """CHRNA3 sorts before CHRND, so until 12 December 2026 this reaction took the neuronal class by the alphabet. Under
    37a (i) it assembles two classes; with no split row it takes no conductance edge and is listed. On a build that
    applies 37a (iii)'s removals the muscle subunits leave the neuronal entities, so RCT_622325, the one v5 reaction
    known to span both (9 November 2026), assembles one class again."""
    _, edges, _, summary = pores(
        sbml_texts=[nicotinic_sbml_with_entity("species_629590", ("FIXTUREALPHATHREE", "FIXTUREDELTA"))],
        gene_of_uniprot={"FIXTUREALPHATHREE": "CHRNA3", "FIXTUREDELTA": "CHRND", "P21579": "SYT1"},
        pore_genes={"CHRNA3", "CHRND"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    assert conductance_edges(edges).empty
    assert summary["conductance_edges"] == {}
    assert summary["pores_assembling_several_classes"] == [
        "RCT_500 (Na+ influx through voltage gated Na+ channels): nicotinic, muscle (CHRND); nicotinic, neuronal (CHRNA3)"]

    removed = {key: why for key, why in REACTOME_ENTITY_MEMBERS_REMOVED.items() if key == ("CHRND", "RCTE_629590")}
    assert removed, "the build script's own row for this entity"
    _, edges, _, summary = pores(
        sbml_texts=[nicotinic_sbml_with_entity("species_629590", ("FIXTUREALPHATHREE", "FIXTUREDELTA"))],
        gene_of_uniprot={"FIXTUREALPHATHREE": "CHRNA3", "FIXTUREDELTA": "CHRND", "P21579": "SYT1"},
        pore_genes={"CHRNA3", "CHRND"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES, entity_members_removed=removed)
    assert summary["pores_assembling_several_classes"] == []
    assert summary["conductance_edges"] == {"nicotinic, neuronal": 1}


def test_one_class_beside_pore_catalysts_of_no_class_keeps_that_class_and_is_listed():
    """Reactome's TRP set holds TRPM4 and TRPM5 beside TRP channels the class table does not name. The reaction keeps
    the TRPM4/5 class the sorted choice gave it; its split into co-assembled populations waits on [P 1] and is listed."""
    _, edges, _, summary = pores(
        sbml_texts=[nicotinic_sbml_with_entity("species_3295582", ("FIXTURETRPM4", "FIXTURETRPC1"))],
        gene_of_uniprot={"FIXTURETRPM4": "TRPM4", "FIXTURETRPC1": "TRPC1", "P21579": "SYT1"},
        pore_genes={"TRPM4", "TRPC1"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    assert summary["conductance_edges"] == {"TRPM4/5": 1}
    assert summary["classes_assembled_beside_unclassed_pore_catalysts"] == [
        "RCT_500 (Na+ influx through voltage gated Na+ channels): TRPM4/5 (TRPM4) beside TRPC1"]
    assert conductance_edges(edges).loc["RCT_500", "weight"] == pytest.approx(
        mixed_pore_weight_millivolts(MIXED_PORE_PERMEABILITIES["TRPM4/5"]))


# 37a (ii) and (v): a curated reaction split into its populations (SCN7A out of MAR_SODIUM_LEAK)


def sodium_leak_import(build: str = "pores_and_clamped_pools", splits=POPULATION_SPLITS,
                       pore_genes=frozenset({"NALCN", "SCN7A", "SCN1A"}), sodium_channel_genes=frozenset({"NALCN", "SCN7A", "SCN1A"})):
    """The build script's own MAR_SODIUM_LEAK and split row through the importer, NALCN and SCN7A both channels unless
    the GO sets given say otherwise (pore_genes, the GO:0005216 set; sodium_channel_genes, the Na+ set of
    pore_genes_by_ion)."""
    leak = next(curated for curated in CURATED_REACTIONS if curated.reaction_id == "MAR_SODIUM_LEAK")
    leak_splits = tuple(split for split in splits if split.reaction_id == "MAR_SODIUM_LEAK")
    return run_import(curated_reactions=[leak], membrane_potential_build=build, pore_genes=set(pore_genes),
                      pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "Na+": set(sodium_channel_genes)}, reaction_splits=leak_splits)


def test_nax_is_its_own_node_catalysed_by_scn7a_alone():
    nodes, edges, _, summary = sodium_leak_import()
    assert {"MAR_SODIUM_LEAK", "MAR_NAX_SODIUM"} <= set(nodes.node_id)
    catalysis = edges[edges.relation_type == "catalyzed_by"]
    assert set(catalysis[catalysis.target_id == "MAR_SODIUM_LEAK"].source_id) == {"GENE:NALCN"}
    assert set(catalysis[catalysis.target_id == "MAR_NAX_SODIUM"].source_id) == {"GENE:SCN7A"}
    sodium_pool = neuronal_pool_id(SODIUM, "c")
    assert ((edges.source_id == "MAR_NAX_SODIUM") & (edges.target_id == sodium_pool) & (edges.relation_type == "product_of")).any()
    assert summary["population_splits"] == {"MAR_SODIUM_LEAK": ["MAR_SODIUM_LEAK", "MAR_NAX_SODIUM"]}


def nax_row(**changes) -> PopulationNode:
    """The build script's MAR_NAX_SODIUM row, with the given fields replaced."""
    row = next(population for split in POPULATION_SPLITS for population in split.populations if population.node_id == "MAR_NAX_SODIUM")
    return dataclasses.replace(row, **changes)


def sodium_leak_splits_with(nax: PopulationNode) -> tuple[ReactionSplit, ...]:
    """POPULATION_SPLITS with MAR_SODIUM_LEAK's Nax population replaced by the given row."""
    return tuple(dataclasses.replace(split, populations=tuple(nax if population.node_id == "MAR_NAX_SODIUM" else population
                                                              for population in split.populations))
                 for split in POPULATION_SPLITS)


SODIUM_ONLY_SIGN, SODIUM_ONLY_WEIGHT, SODIUM_ONLY_EVIDENCE = conductance_edge_for_a_pore("Na+", None)
NAX_DISPLAY_NAME = "sodium leak into the cytosol through Nax (SCN7A)"

# What the branch that built the splits had from 4 to 8 December 2026, before it landed on main on 12 December 2026,
# as history: Nax's row as the branch's commit b78a239d holds it (kept on origin under
# backup/2026-12-09/worktree-agent-abd4b2171043eaba3), stating the NALCN class it carried inside MAR_SODIUM_LEAK, its
# why copied verbatim. (From 8 December 2026 until the reversal the
# same day the row ruled that the node took no conductance edge, option (c); the field it did that by is removed, so
# that row cannot be rebuilt here.)
NAX_ROW_OF_4_DECEMBER = nax_row(
    why="Nax, its own population and a different pore from NALCN, with its conductance flagged; no class of its own is "
        "sourced, so it keeps the NALCN class it carried inside MAR_SODIUM_LEAK and its weight is unchanged, flagged, "
        "and waiting on [P 1]",
    pore_class="NALCN", conductance_flag=None)


def test_the_nax_row_flags_the_sodium_only_unit_with_its_source():
    """Amendment item 37a, "Amended 8 December 2026, later" (sheet No. 69, option (b)): the row states no class, so
    the build's rule gives the node the sodium-only unit, and the row flags the edge with the amendment's three flags:
    the sodium-only form a choice and not a measurement, no source read giving the potassium permeability of a
    wild-type channel; the weight the counted unit of 37a (vii) waiting on [P 1]; and nothing in the graph gating the
    edge, its gate taking no gating edge to the node. Extracellular sodium is in the graph (Nax's own substrate), so
    the flag does not say the gate is absent from it. The display name is left as it was (sheet No. 176 is not
    answered)."""
    row = nax_row()
    assert row.pore_class is None, "the NALCN class is not used"
    assert row.conductance_flag == NAX_CONDUCTANCE_FLAG
    for words in ("a pore permeable to Na+ alone with the sodium-only unit",
                  "by the convention under which the build's other gated pores closed at rest (the Nav, NMDA and "
                  "nicotinic classes) carry conductance edges",
                  "the sodium-only form is a choice and not a measurement, since no source read gives the potassium "
                  "permeability of a wild-type channel and the mutant's non-selectivity stands against a sodium-only reading",
                  "the counted unit of 37a (vii)", "[P 1]", "nothing in the graph gates the edge",
                  "its gate (extracellular sodium, and endothelin-3 in one laboratory's line) taking no gating edge to the node",
                  "Amended 8 December 2026, later", "docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md, section 7.3",
                  "No. 69"):
        assert words in NAX_CONDUCTANCE_FLAG
    assert "not being in the graph" not in NAX_CONDUCTANCE_FLAG, "extracellular sodium is a node of the graph"
    assert row.display_name == NAX_DISPLAY_NAME


def test_scn7a_matches_no_voltage_gating_pattern():
    """SCN7A is not among the Nav genes of the depolarisation-activated pattern (SCN1-5A and SCN8-11A) nor an HCN gene,
    so a reaction it alone catalyses takes no voltage_gates edge; its gate takes no gating edge to the node, as its
    flag says."""
    assert voltage_gating_sign({"SCN7A"}) == 0.0
    assert voltage_gating_sign({"SCN1A"}) == 1.0, "the pattern itself still reads the Nav genes"


def test_nax_takes_the_sodium_only_unit_flagged():
    """MAR_NAX_SODIUM has exactly one edge into VM_c, a driving_force edge with the sign and weight of a pore permeable
    to Na+ alone and its row's flag in the evidence; no pore class; no edge from VM_c and no gating edge of any relation
    into it; its sodium chemistry and SCN7A's catalysis kept. NALCN keeps the leak reaction, its NALCN-class unit and its
    unflagged evidence, and the summary lists Nax alone with its flag."""
    nodes, edges, _, summary = sodium_leak_import()
    assert "MAR_NAX_SODIUM" in set(nodes.node_id)
    into_the_potential = edges[(edges.source_id == "MAR_NAX_SODIUM") & (edges.target_id == MEMBRANE_POTENTIAL_NODE)]
    assert list(into_the_potential.relation_type) == ["driving_force"]
    edge = into_the_potential.iloc[0]
    assert edge.sign == SODIUM_ONLY_SIGN == 1.0, "a sodium conductance depolarises"
    assert edge.weight == pytest.approx(SODIUM_ONLY_WEIGHT)
    # SODIUM_ONLY_WEIGHT comes from the function the importer calls, so the line above cannot see that function's value
    # change; this pins it to the weight docs/membrane_potential_constants.md states for Nax's edge (24.56 mV).
    assert SODIUM_ONLY_WEIGHT == pytest.approx(24.56, abs=0.005)
    assert edge.evidence_source == f"{SODIUM_ONLY_EVIDENCE}; flagged by the population's split row: {NAX_CONDUCTANCE_FLAG} (curated)"
    assert "mixed-cation" not in edge.evidence_source and "class stated" not in edge.evidence_source, "no pore class"
    assert not ((edges.relation_type == "voltage_gates") & (edges.target_id == "MAR_NAX_SODIUM")).any()
    assert not ((edges.source_id == MEMBRANE_POTENTIAL_NODE) & (edges.target_id == "MAR_NAX_SODIUM")).any()
    into_nax = edges[edges.target_id == "MAR_NAX_SODIUM"]
    assert set(zip(into_nax.source_id, into_nax.relation_type)) == {
        (neuronal_pool_id(SODIUM, "e"), "substrate_of"), ("GENE:SCN7A", "catalyzed_by")}, "its chemistry and catalysis, and no gating edge"
    assert ((edges.source_id == "MAR_NAX_SODIUM") & (edges.target_id == neuronal_pool_id(SODIUM, "c"))
            & (edges.relation_type == "product_of")).any(), "its sodium chemistry is kept"
    pores_ = conductance_edges(edges)
    assert pores_.loc["MAR_SODIUM_LEAK", "weight"] == pytest.approx(NALCN_WEIGHT)
    assert "flagged" not in pores_.loc["MAR_SODIUM_LEAK", "evidence_source"]
    assert summary["conductance_edges"]["Na+"] == 1, "Nax's unit is counted under its ion, not a class"
    assert summary["conductance_edges"]["NALCN"] == 1, "MAR_SODIUM_LEAK's unit"
    assert summary["population_nodes_with_a_flagged_conductance"] == [f"MAR_NAX_SODIUM ({NAX_DISPLAY_NAME}): {NAX_CONDUCTANCE_FLAG}"]
    assert summary["pores_without_a_conductance_edge"] == [] and summary["excluded_by_the_ion_matched_test"] == []


@pytest.mark.parametrize("pore_genes, sodium_channel_genes, where_it_went", [
    ({"NALCN", "SCN7A", "SCN1A"}, {"NALCN", "SCN1A"}, "turned away by the ion-matched test"),
    ({"NALCN", "SCN1A"}, {"NALCN", "SCN7A", "SCN1A"}, "listed nowhere"),
])
def test_a_build_that_would_leave_nax_without_its_conductance_edge_stops(pore_genes, sodium_channel_genes, where_it_went):
    """The edge depends on GO: SCN7A must be in the pore set and in the Na+ set. Were SCN7A to leave either, the node
    would take no conductance edge, the outcome the reversal of 8 December 2026 withdrew, and without the refusal the
    build would complete with Nax either turned away by the ion-matched test or listed nowhere (the review of 8
    December 2026). Since the row flags the node's conductance, the build stops instead and names the node."""
    with pytest.raises(ValueError, match=r"took no conductance edge into VM_c: MAR_NAX_SODIUM \(sodium leak into the cytosol "
                                         r"through Nax \(SCN7A\)\), catalysed by SCN7A, flagged: "):
        sodium_leak_import(pore_genes=pore_genes, sodium_channel_genes=sodium_channel_genes)

    # The refusal belongs to the flag: the same inputs with the row unflagged complete, Nax as the review found it.
    _, edges, _, summary = sodium_leak_import(splits=sodium_leak_splits_with(nax_row(conductance_flag=None)),
                                              pore_genes=pore_genes, sodium_channel_genes=sodium_channel_genes)
    assert not ((edges.source_id == "MAR_NAX_SODIUM") & (edges.target_id == MEMBRANE_POTENTIAL_NODE)).any()
    turned_away = [line for line in summary["excluded_by_the_ion_matched_test"] if line.startswith("MAR_NAX_SODIUM ")]
    assert bool(turned_away) == (where_it_went == "turned away by the ion-matched test")
    assert summary["population_nodes_with_a_flagged_conductance"] == []


def test_the_other_builds_do_not_refuse_the_unsplit_sodium_leak():
    """Under the other three builds no split is read, so no node is flagged and nothing is refused, whatever GO says."""
    nodes, _, _, summary = sodium_leak_import(build="computed_from_the_pools", pore_genes={"NALCN", "SCN1A"},
                                              sodium_channel_genes={"NALCN", "SCN1A"})
    assert "MAR_NAX_SODIUM" not in set(nodes.node_id)
    assert summary["population_nodes_with_a_flagged_conductance"] == []


def test_the_split_adds_one_sodium_unit_against_the_unsplit_build():
    """Unsplit, MAR_SODIUM_LEAK holds NALCN and SCN7A and takes the NALCN class its catalysts assemble, listed beside
    SCN7A, which no class names. Split, NALCN keeps that unit and Nax adds one Na+ unit, so the Na+ count is up by one
    and every other count (NALCN's, and the Nav unit of the fixture's Reactome sodium reaction) is unchanged."""
    _, unsplit_edges, _, unsplit = sodium_leak_import(splits=())
    _, edges, _, split = sodium_leak_import()
    assert unsplit["conductance_edges"]["NALCN"] == 1 and "Na+" not in unsplit["conductance_edges"]
    assert unsplit["classes_assembled_beside_unclassed_pore_catalysts"] == [
        "MAR_SODIUM_LEAK (sodium leak into the cytosol): NALCN (NALCN) beside SCN7A"]
    assert split["conductance_edges"] == {**unsplit["conductance_edges"], "Na+": unsplit["conductance_edges"].get("Na+", 0) + 1}
    assert split["classes_assembled_beside_unclassed_pore_catalysts"] == []
    assert len(conductance_edges(edges)) == len(conductance_edges(unsplit_edges)) + 1


def test_against_the_row_of_4_december_only_nax_edge_and_its_rows_evidence_change():
    """Against Nax's row as the branch's commit b78a239d built it (the NALCN class), every node is the same and every
    edge has the same ends and relation. MAR_NAX_SODIUM's driving_force edge into VM_c keeps its sign (+1 both ways) and
    changes its weight, from the NALCN class's to the sodium-only unit, and its evidence; and the three edges that carry
    the row's why in their evidence (Nax's substrate, product and catalysis edges) change that evidence alone, the why
    no longer saying that the node keeps the NALCN class. One NALCN-class unit becomes one Na+ unit."""
    nodes, edges, _, summary = sodium_leak_import()
    former_nodes, former_edges, _, former_summary = sodium_leak_import(splits=sodium_leak_splits_with(NAX_ROW_OF_4_DECEMBER))
    pd.testing.assert_frame_equal(former_nodes.reset_index(drop=True), nodes.reset_index(drop=True))
    key = ["source_id", "target_id", "relation_type"]
    assert len(edges) == len(former_edges)
    both = former_edges.merge(edges, on=key, how="outer", suffixes=("_former", ""), indicator=True)
    assert set(both._merge) == {"both"}, "the same edges by their ends and relation"
    changed = both[(both.sign_former != both.sign) | (both.weight_former != both.weight)
                   | (both.evidence_source_former != both.evidence_source)]
    assert set(zip(changed.source_id, changed.target_id, changed.relation_type)) == {
        ("MAR_NAX_SODIUM", MEMBRANE_POTENTIAL_NODE, "driving_force"),
        (neuronal_pool_id(SODIUM, "e"), "MAR_NAX_SODIUM", "substrate_of"), ("MAR_NAX_SODIUM", neuronal_pool_id(SODIUM, "c"), "product_of"),
        ("GENE:SCN7A", "MAR_NAX_SODIUM", "catalyzed_by")}
    conductance = changed[changed.relation_type == "driving_force"].iloc[0]
    assert conductance.sign_former == conductance.sign == 1.0
    assert conductance.weight_former == pytest.approx(NALCN_WEIGHT) and conductance.weight == pytest.approx(SODIUM_ONLY_WEIGHT)
    assert "NALCN" in conductance.evidence_source_former and "[P 1]" in conductance.evidence_source_former
    chemistry = changed[changed.relation_type != "driving_force"]
    assert (chemistry.sign_former == chemistry.sign).all() and (chemistry.weight_former == chemistry.weight).all()
    for former, now in zip(chemistry.evidence_source_former, chemistry.evidence_source):
        assert former.endswith(NAX_ROW_OF_4_DECEMBER.why) and now.endswith(nax_row().why)
        assert former[:-len(NAX_ROW_OF_4_DECEMBER.why)] == now[:-len(nax_row().why)]
    assert former_summary["conductance_edges"]["NALCN"] == 2 and "Na+" not in former_summary["conductance_edges"]
    assert summary["conductance_edges"] == {**former_summary["conductance_edges"], "NALCN": 1, "Na+": 1}
    assert former_summary["population_nodes_with_a_flagged_conductance"] == []


def test_the_other_builds_keep_the_sodium_leak_whole():
    nodes, edges, _, summary = sodium_leak_import(build="computed_from_the_pools")
    assert "MAR_NAX_SODIUM" not in set(nodes.node_id)
    catalysis = edges[(edges.relation_type == "catalyzed_by") & (edges.target_id == "MAR_SODIUM_LEAK")]
    assert set(catalysis.source_id) == {"GENE:NALCN", "GENE:SCN7A"}
    assert summary["population_splits"] == {}
    assert summary["population_nodes_with_a_flagged_conductance"] == []


# 37a (ii), (v) and (vi): Human-GEM reactions split into their populations (MAR06534 and MAR05433)

SPLIT_HUMAN_GEM_SBML = HUMAN_GEM_SBML.replace("</model></sbml>", f""" <reaction id="R_MAR06534" name="transport of chloride" reversible="false">
  <listOfReactants>
   <speciesReference species="M_{CHLORIDE}e" stoichiometry="1" constant="true"/>
   <speciesReference species="M_{BICARBONATE}c" stoichiometry="2" constant="true"/>
  </listOfReactants>
  <listOfProducts>
   <speciesReference species="M_{CHLORIDE}c" stoichiometry="1" constant="true"/>
   <speciesReference species="M_{BICARBONATE}e" stoichiometry="2" constant="true"/>
  </listOfProducts>
 </reaction>
 <reaction id="R_MAR05433" name="transport of K+ (cytosol to extracellular)" reversible="false">
  <listOfReactants><speciesReference species="M_{POTASSIUM}c" stoichiometry="1" constant="true"/></listOfReactants>
  <listOfProducts><speciesReference species="M_{POTASSIUM}e" stoichiometry="1" constant="true"/></listOfProducts>
 </reaction>
</model></sbml>""")
SLC26_GENES = ("SLC26A2", "SLC26A7", "SLC26A8", "SLC26A9")
K_ATP_GENES = ("ABCC8", "ABCC9", "KCNJ8", "KCNJ11")


def graph_with_the_split_reactions() -> tuple[pd.DataFrame, pd.DataFrame]:
    """base_graph with MAR06534 and MAR05433 as build_physiology_graph writes them: participant edges carrying their
    stoichiometric coefficients and one catalyzed_by edge per gene of the gene rule."""
    nodes, edges, _ = base_graph()
    rows = [{"node_id": f"{BICARBONATE}{letter}", "node_type": "metabolite", "display_name": "HCO3-", "compartment": letter,
             "base_metabolite_id": BICARBONATE, "is_currency": True, "in_metabolic_layer": True, "degree": 0} for letter in ("c", "e")]
    rows += [{"node_id": reaction, "node_type": "reaction", "display_name": name, "compartment": "c;e", "is_transport": True,
              "reversible": False, "subsystem": "Transport reactions", "is_currency": False, "degree": 0}
             for reaction, name in (("MAR06534", "transport of chloride (cytosol to extracellular)"),
                                    ("MAR05433", "transport of K+ (cytosol to extracellular)"))]
    rows += [{"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene, "in_metabolic_layer": True,
              "degree": 0} for gene in SLC26_GENES + K_ATP_GENES]
    nodes = pd.concat([nodes, pd.DataFrame(rows).reindex(columns=NODE_COLUMNS)], ignore_index=True)

    def edge(source, target, relation, coefficient=1.0, evidence="Human-GEM"):
        return {"source_id": source, "target_id": target, "relation_type": relation, "sign": 1.0, "evidence_source": evidence,
                "stoichiometric_coefficient": coefficient}

    new = [edge(f"{CHLORIDE}e", "MAR06534", "substrate_of"), edge(f"{BICARBONATE}c", "MAR06534", "substrate_of", 2.0),
           edge("MAR06534", f"{CHLORIDE}c", "product_of"), edge("MAR06534", f"{BICARBONATE}e", "product_of", 2.0),
           edge(f"{POTASSIUM}c", "MAR05433", "substrate_of"), edge("MAR05433", f"{POTASSIUM}e", "product_of")]
    new += [edge(f"GENE:{gene}", "MAR06534", "catalyzed_by", evidence="Human-GEM GPR") for gene in SLC26_GENES]
    new += [edge(f"GENE:{gene}", "MAR05433", "catalyzed_by", evidence="Human-GEM GPR") for gene in K_ATP_GENES]
    edges = pd.concat([edges.assign(stoichiometric_coefficient=1.0), pd.DataFrame(new)], ignore_index=True)
    return nodes, edges


def human_gem_split_import(build: str = "pores_and_clamped_pools", **overrides):
    nodes, edges = graph_with_the_split_reactions()
    arguments = dict(
        nodes=nodes, edges=edges, membrane_potential_build=build,
        human_gem_participants=read_human_gem_participants(SPLIT_HUMAN_GEM_SBML, set(ION_BASES.values())),
        brain_expressed_genes={"ATP1A3", "SLC12A2", "SLC18A2", *SLC26_GENES, *K_ATP_GENES},
        pore_genes={"SLC26A7", "SLC26A8", "SLC26A9", "KCNJ8", "KCNJ11"},
        pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "Cl-": {"SLC26A7", "SLC26A8", "SLC26A9"}, "K+": {"KCNJ8", "KCNJ11"}},
        reaction_splits=tuple(split for split in POPULATION_SPLITS if split.reaction_id in ("MAR06534", "MAR05433")),
        pore_test_carriers=PORE_TEST_CARRIERS)
    arguments.update(overrides)
    return run_import(**arguments)


def test_mar06534_splits_into_a_chloride_pore_node_and_the_carrier_node():
    nodes, edges, _, summary = human_gem_split_import()
    assert {"MAR06534", "MAR06534_CHLORIDE_PORE"} <= set(nodes.node_id)
    pore = edges[(edges.source_id == "MAR06534_CHLORIDE_PORE") | (edges.target_id == "MAR06534_CHLORIDE_PORE")]
    participants = pore[pore.relation_type.isin(["substrate_of", "product_of"])]
    assert set(zip(participants.source_id, participants.target_id)) == {
        (f"{CHLORIDE}e", "MAR06534_CHLORIDE_PORE"), ("MAR06534_CHLORIDE_PORE", f"{CHLORIDE}c")}, "the pore carries chloride alone"
    assert (participants.stoichiometric_coefficient == 1.0).all()
    assert set(pore[pore.relation_type == "catalyzed_by"].source_id) == {"GENE:SLC26A7", "GENE:SLC26A9"}
    carrier = edges[edges.target_id == "MAR06534"]
    assert set(carrier[carrier.relation_type == "catalyzed_by"].source_id) == {"GENE:SLC26A2", "GENE:SLC26A8"}
    bicarbonate = carrier[carrier.source_id == f"{BICARBONATE}c"]
    assert list(bicarbonate.stoichiometric_coefficient) == [2.0], "the carrier keeps the 1 : 2 exchange"
    assert summary["population_splits"]["MAR06534"] == ["MAR06534", "MAR06534_CHLORIDE_PORE"]


def test_the_chloride_pore_takes_the_conductance_edge_and_the_carrier_takes_none():
    """SLC26A8 carries the chloride channel term here, as GO gives it, so before 37a (vi) the whole reaction was a
    chloride pore. Now SLC26A8 and SLC26A2 are out of the pore test and the carrier node gets no edge."""
    _, edges, _, summary = human_gem_split_import()
    pores_ = conductance_edges(edges)
    assert "MAR06534" not in pores_.index
    assert pores_.loc["MAR06534_CHLORIDE_PORE", "sign"] == -1.0, "a chloride conductance hyperpolarises"
    assert summary["pore_test_carriers"][0].startswith("SLC26A2 (not annotated with GO:0005216)")
    assert summary["pore_test_carriers"][1].startswith("SLC26A8 (annotated with GO:0005216)")
    chloride_pool = neuronal_pool_id(CHLORIDE, "c")
    for reaction in ("MAR06534", "MAR06534_CHLORIDE_PORE"):  # both move chloride, so both load the pool
        assert ((edges.source_id == reaction) & (edges.target_id == chloride_pool) & (edges.relation_type == "changes_ion_pool")).any()


def test_mar05433_is_replaced_by_its_two_k_atp_populations():
    """No population keeps MAR05433, so the reaction goes with its edges, and each population takes its Kir6 subunit
    and both sulfonylurea receptors, each a potassium pore of one unit (the units' merging waits on [P 1])."""
    nodes, edges, _, summary = human_gem_split_import()
    assert "MAR05433" not in set(nodes.node_id)
    assert not ((edges.source_id == "MAR05433") | (edges.target_id == "MAR05433")).any()
    catalysis = edges[edges.relation_type == "catalyzed_by"]
    assert set(catalysis[catalysis.target_id == "MAR05433_KIR6_1"].source_id) == {"GENE:KCNJ8", "GENE:ABCC8", "GENE:ABCC9"}
    assert set(catalysis[catalysis.target_id == "MAR05433_KIR6_2"].source_id) == {"GENE:KCNJ11", "GENE:ABCC8", "GENE:ABCC9"}
    pores_ = conductance_edges(edges)
    assert pores_.loc["MAR05433_KIR6_1", "weight"] == pytest.approx(pores_.loc["MAR05433_KIR6_2", "weight"])
    assert pores_.loc["MAR05433_KIR6_1", "sign"] == -1.0
    assert summary["conductance_edges"] == {"Cl-": 1, "K+": 2}
    assert summary["population_nodes_with_a_flagged_conductance"] == [], "no Human-GEM population's conductance is flagged"
    assert summary["population_splits"]["MAR05433"] == ["MAR05433_KIR6_1", "MAR05433_KIR6_2"]
    for population in ("MAR05433_KIR6_1", "MAR05433_KIR6_2"):
        assert ((edges.source_id == f"{POTASSIUM}c") & (edges.target_id == population) & (edges.relation_type == "substrate_of")).any()


def test_a_flag_on_a_human_gem_population_changes_that_edges_evidence_alone():
    """PopulationNode.conductance_flag is collected for Human-GEM splits as for curated ones. No Human-GEM row sets it
    (Nax, the one row that does, is curated), so this test sets it on MAR05433_KIR6_1's row. Against the unflagged
    import every node and every edge is the same but that node's driving_force edge into VM_c, whose sign and weight
    are kept and whose evidence gains the flag; the node is listed with it, and potassium still counts two units."""
    flag = "a flag set by this test alone"
    splits = tuple(split for split in POPULATION_SPLITS if split.reaction_id in ("MAR06534", "MAR05433"))
    flagged = tuple(dataclasses.replace(split, populations=tuple(
        dataclasses.replace(population, conductance_flag=flag) if population.node_id == "MAR05433_KIR6_1" else population
        for population in split.populations)) for split in splits)
    kir6_1 = next(population for split in flagged for population in split.populations if population.node_id == "MAR05433_KIR6_1")
    nodes, edges, _, summary = human_gem_split_import(reaction_splits=splits)
    flagged_nodes, flagged_edges, _, flagged_summary = human_gem_split_import(reaction_splits=flagged)
    pd.testing.assert_frame_equal(nodes.reset_index(drop=True), flagged_nodes.reset_index(drop=True))
    is_the_edge = ((edges.source_id == "MAR05433_KIR6_1") & (edges.target_id == MEMBRANE_POTENTIAL_NODE)
                   & (edges.relation_type == "driving_force"))
    assert is_the_edge.sum() == 1
    pd.testing.assert_frame_equal(edges.drop(columns="evidence_source").reset_index(drop=True),
                                  flagged_edges.drop(columns="evidence_source").reset_index(drop=True))
    assert (edges.evidence_source[~is_the_edge] == flagged_edges.evidence_source[~is_the_edge]).all()
    assert flagged_edges.evidence_source[is_the_edge].iloc[0] == edges.evidence_source[is_the_edge].iloc[0].replace(
        " (Human-GEM)", f"; flagged by the population's split row: {flag} (Human-GEM)")
    assert flagged_summary["population_nodes_with_a_flagged_conductance"] == [f"MAR05433_KIR6_1 ({kir6_1.display_name}): {flag}"]
    assert summary["conductance_edges"] == flagged_summary["conductance_edges"] == {"Cl-": 1, "K+": 2}


def test_the_other_builds_keep_the_human_gem_reactions_whole():
    _, without, _, _ = human_gem_split_import(build="computed_from_the_pools", reaction_splits=(), pore_test_carriers={})
    _, with_tables, _, summary = human_gem_split_import(build="computed_from_the_pools")
    pd.testing.assert_frame_equal(without, with_tables)
    assert summary["population_splits"] == {} and summary["pore_test_carriers"] == []


# The split table's refusals


def test_a_split_of_a_reactome_reaction_is_refused():
    split = ReactionSplit("RCT_629595", (PopulationNode("RCT_629595", ("CHRNA4",), "heteromer"),
                                         PopulationNode("NODE_ALPHA7", ("CHRNA7",), "alpha-7")), "37a (v)")
    with pytest.raises(ValueError, match="Reactome reaction, catalysed through an entity node"):
        validate_reaction_splits((split,))


def test_a_split_whose_catalysts_are_not_the_reactions_is_refused():
    leak = ReactionSplit("MAR_SODIUM_LEAK", (PopulationNode("MAR_SODIUM_LEAK", ("NALCN",), "x"),
                                             PopulationNode("MAR_NAX_SODIUM", ("SCN7A", "SCN1A"), "y")), "z")
    with pytest.raises(ValueError, match="every catalyst must be on a population node and no other"):
        sodium_leak_import(splits=(leak,))
    left_out = ReactionSplit("MAR06534", (PopulationNode("MAR06534", ("SLC26A8",), "x"),
                                          PopulationNode("MAR06534_CHLORIDE_PORE", ("SLC26A7", "SLC26A9"), "y")), "z")
    with pytest.raises(ValueError, match="every catalyst must be on a population node and no other"):
        human_gem_split_import(reaction_splits=(left_out,))


def test_a_split_of_a_reaction_the_graph_does_not_hold_is_refused():
    missing = ReactionSplit("MAR99999", (PopulationNode("MAR99999_A", ("A",), "x"), PopulationNode("MAR99999_B", ("B",), "y")), "z")
    with pytest.raises(ValueError, match="not a reaction node of the graph"):
        human_gem_split_import(reaction_splits=(missing,))


@pytest.mark.parametrize("populations,message", [
    ((PopulationNode("A", ("X",), "x"),), "two or more populations"),
    ((PopulationNode("A", ("X",), "x"), PopulationNode("A", ("Y",), "y")), "named by two populations"),
    ((PopulationNode("A", (), "x"), PopulationNode("B", ("Y",), "y")), "names no catalyst"),
    ((PopulationNode("A", ("X",), "x", pore_class="Kir6"), PopulationNode("B", ("Y",), "y")), "not a mixed-cation class"),
    ((PopulationNode("A", ("X",), "x", ions_kept=()), PopulationNode("B", ("Y",), "y")), "ions_kept is empty"),
    ((PopulationNode("A", ("X",), "x", conductance_flag=" "), PopulationNode("B", ("Y",), "y")), "conductance_flag is empty"),
])
def test_a_malformed_split_row_is_refused(populations, message):
    with pytest.raises(ValueError, match=message):
        validate_reaction_splits((ReactionSplit("MAR00001", populations, "test"),))


# 37a (v): the anoctamins RCT_2684901 loses, by the reaction rather than an entity id


def anoctamin_sbml(extra_reaction: str = "") -> str:
    """REACTOME_SBML with its sodium channel set replaced by an anoctamin set of three members catalysing the one
    channel reaction, and optionally a second reaction that also uses the set."""
    sbml = nicotinic_sbml_with_entity("species_2684902", ("FIXTUREANO1", "FIXTUREANO3", "FIXTUREANO7"))
    sbml = sbml.replace('<reaction id="reaction_500"', '<reaction id="reaction_2684901"')
    return sbml.replace("</listOfReactions>", extra_reaction + "</listOfReactions>")


ANOCTAMIN_GENES = {"FIXTUREANO1": "ANO1", "FIXTUREANO3": "ANO3", "FIXTUREANO7": "ANO7", "P21579": "SYT1"}


def test_the_anoctamins_that_are_not_this_pore_leave_its_catalyst_and_keep_their_gene_nodes():
    rows = {key: why for key, why in REACTOME_REACTION_CATALYSTS_REMOVED.items() if key[0] in ("ANO3", "ANO7")}
    nodes, edges, _, summary = pores(sbml_texts=[anoctamin_sbml()], gene_of_uniprot=ANOCTAMIN_GENES,
                                     pore_genes={"ANO1", "ANO3", "ANO7"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES,
                                     reaction_catalysts_removed=rows)
    members = edges[(edges.relation_type == "member_of") & (edges.target_id == "RCTE_2684902")]
    assert set(members.source_id) == {"GENE:ANO1"}
    assert {"GENE:ANO3", "GENE:ANO7"} <= set(nodes.node_id)
    assert [entry.split(":")[0] for entry in summary["reaction_catalysts_removed"]] == ["ANO3 -> RCTE_2684902", "ANO7 -> RCTE_2684902"]
    assert all("resolved from RCT_2684901" in entry for entry in summary["reaction_catalysts_removed"])


def test_the_anoctamin_removal_is_refused_where_the_entity_takes_part_elsewhere():
    """A second reaction that forms or uses the entity would keep the gene on a route into it, or lose the member too,
    so the removal stops the build and asks for entity rows, as the nicotinic rows name the unbound sets."""
    binding = """   <reaction id="reaction_2684900" name="binding forms the set" reversible="false">
    <listOfProducts><speciesReference species="species_2684902" stoichiometry="1" constant="true"/></listOfProducts>
   </reaction>
"""
    with pytest.raises(ValueError, match="also takes part in RCT_2684900"):
        pores(sbml_texts=[anoctamin_sbml(binding)], gene_of_uniprot=ANOCTAMIN_GENES, pore_genes={"ANO1"},
              pore_genes_by_ion=NO_ION_CHANNEL_GENES, reaction_catalysts_removed={("ANO3", "RCT_2684901"): "test"})
    with pytest.raises(ValueError, match="no catalyst of the reaction holds ANO10"):
        pores(sbml_texts=[anoctamin_sbml()], gene_of_uniprot=ANOCTAMIN_GENES, pore_genes={"ANO1"},
              pore_genes_by_ion=NO_ION_CHANNEL_GENES, reaction_catalysts_removed={("ANO10", "RCT_2684901"): "test"})


def test_the_anoctamin_removal_is_ignored_by_the_other_builds():
    _, edges, _, summary = run_import(sbml_texts=[anoctamin_sbml()], gene_of_uniprot=ANOCTAMIN_GENES,
                                      membrane_potential_build="computed_from_the_pools",
                                      reaction_catalysts_removed=REACTOME_REACTION_CATALYSTS_REMOVED)
    members = edges[(edges.relation_type == "member_of") & (edges.target_id == "RCTE_2684902")]
    assert set(members.source_id) == {"GENE:ANO1", "GENE:ANO3", "GENE:ANO7"}
    assert summary["reaction_catalysts_removed"] == []


# The build script's tables are the ruled rows and no others


def test_the_anoctamin_rows_are_the_seven_37a_names():
    assert set(REACTOME_REACTION_CATALYSTS_REMOVED) == {
        (gene, "RCT_2684901") for gene in ("ANO3", "ANO4", "ANO5", "ANO7", "ANO8", "ANO9", "ANO10")}
    assert set(ANOCTAMINS_THAT_ARE_NOT_THIS_PORE) == {gene for gene, _ in REACTOME_REACTION_CATALYSTS_REMOVED}
    assert all("37a (v)" in why and "corrected 8b" in why for why in REACTOME_REACTION_CATALYSTS_REMOVED.values())


def test_the_carriers_and_splits_are_the_ruled_rows():
    assert set(PORE_TEST_CARRIERS) == {"SLC26A8", "SLC26A2"}
    assert all("37a" in why for why in PORE_TEST_CARRIERS.values())
    splits = validate_reaction_splits(POPULATION_SPLITS)
    assert set(splits) == {"MAR_SODIUM_LEAK", "MAR06534", "MAR05433"}
    assert {population.node_id: set(population.catalysts) for split in POPULATION_SPLITS for population in split.populations} == {
        "MAR_SODIUM_LEAK": {"NALCN"}, "MAR_NAX_SODIUM": {"SCN7A"},
        "MAR06534": {"SLC26A2", "SLC26A8"}, "MAR06534_CHLORIDE_PORE": {"SLC26A7", "SLC26A9"},
        "MAR05433_KIR6_1": {"KCNJ8", "ABCC8", "ABCC9"}, "MAR05433_KIR6_2": {"KCNJ11", "ABCC8", "ABCC9"}}
    assert all("37a (v)" in split.why for split in POPULATION_SPLITS)
    populations = [population for split in POPULATION_SPLITS for population in split.populations]
    assert [population.node_id for population in populations if population.conductance_flag is not None] == ["MAR_NAX_SODIUM"], \
        "Nax is the one population whose conductance is flagged"
    assert [population.node_id for population in populations if population.pore_class is not None] == [], \
        "no row states a class"
    leak = next(curated for curated in CURATED_REACTIONS if curated.reaction_id == "MAR_SODIUM_LEAK")
    assert set(leak.catalysts) == {"NALCN", "SCN7A"}, "the curated row the split reads is unchanged for the other builds"


def test_a_deleted_lumped_reaction_is_not_read_for_its_classes():
    """MAR01527, which the curated families replace, has Nav, HCN and NALCN catalysts; it is deleted, so the pores
    build must not list it as a pore that assembles several classes."""
    nodes, edges, _ = base_graph()
    nodes = pd.concat([nodes, pd.DataFrame([
        {"node_id": "MAR01527", "node_type": "reaction", "display_name": "Sodium Transport (Uniport)", "compartment": "c;e",
         "is_transport": True, "reversible": True, "subsystem": "Transport reactions", "is_currency": False, "degree": 0},
        *({"node_id": f"GENE:{gene}", "node_type": "gene", "display_name": gene, "gene_symbol": gene, "in_metabolic_layer": True,
           "degree": 0} for gene in ("SCN1A", "HCN1", "NALCN"))], columns=NODE_COLUMNS)], ignore_index=True)
    edges = pd.concat([edges, pd.DataFrame(
        [{"source_id": f"GENE:{gene}", "target_id": "MAR01527", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM"}
         for gene in ("SCN1A", "HCN1", "NALCN")], columns=EDGE_COLUMNS)], ignore_index=True)
    sodium_uniport = HUMAN_GEM_SBML.replace("</model></sbml>", f""" <reaction id="R_MAR01527" name="Sodium Transport (Uniport)" reversible="true">
  <listOfReactants><speciesReference species="M_{SODIUM}e" stoichiometry="1" constant="true"/></listOfReactants>
  <listOfProducts><speciesReference species="M_{SODIUM}c" stoichiometry="1" constant="true"/></listOfProducts>
 </reaction>
</model></sbml>""")
    _, _, _, summary = pores(nodes=nodes, edges=edges, replaced_human_gem_reactions={"MAR01527": "lumps families"},
                             human_gem_participants=read_human_gem_participants(sodium_uniport, set(ION_BASES.values())),
                             brain_expressed_genes={"ATP1A3", "SCN1A", "HCN1", "NALCN"},
                             pore_genes={"SCN1A", "HCN1", "NALCN"}, pore_genes_by_ion=NO_ION_CHANNEL_GENES)
    assert summary["pores_assembling_several_classes"] == []


# A population node's own gene rule and expression

ENSEMBL_OF = {"ABCC8": "ENSG00000006071", "KCNJ8": "ENSG00000121361", "ABCC9": "ENSG00000069431", "KCNJ11": "ENSG00000187486",
              "SLC26A8": "ENSG00000112053", "SLC26A7": "ENSG00000147606", "SLC26A2": "ENSG00000155850", "SLC26A9": "ENSG00000174502"}
K_ATP_RULE = ("(ENSG00000006071 and ENSG00000121361) or (ENSG00000069431 and ENSG00000121361) or "
              "(ENSG00000006071 and ENSG00000187486) or (ENSG00000069431 and ENSG00000187486)")


@pytest.mark.parametrize("rule,kept,restricted", [
    ("(A and K8) or (B and K8) or (A and K11) or (B and K11)", {"A", "B", "K8"}, "(A and K8) or (B and K8)"),
    ("S2 or S7 or S8 or S9", {"S7", "S9"}, "S7 or S9"),
    ("A and (B or C)", {"A", "C"}, "A and C"),
    ("A and (B or C)", {"A", "B", "C"}, "A and (B or C)"),
    ("A and B", {"A"}, ""),
])
def test_a_gene_rule_keeps_the_alternatives_its_genes_carry_out(rule, kept, restricted):
    assert restrict_gene_rule(rule, kept) == restricted


def test_each_population_takes_its_own_gene_rule_and_expression():
    """The Kir6.1 node's rule is the two alternatives with KCNJ8 (Human-GEM's MAR05433 rule, its Ensembl ids read from
    data/raw/Human-GEM/model/genes.tsv), so its cell-class weights are evaluated from Kir6.1's alternatives, which is
    how 37a (v)'s "weighted by class expression" reaches it; its brain expression is the largest over its own
    catalysts and not KCNJ11's."""
    nodes, edges = graph_with_the_split_reactions()
    nodes = nodes.assign(ensembl_gene_id=nodes.gene_symbol.map(ENSEMBL_OF), gene_reaction_rule=nodes.gene_reaction_rule.astype(object),
                         brain_median_tpm_max=float("nan"), brain_expression_known=False)
    expression = {"KCNJ8": 4.0, "KCNJ11": 40.0, "ABCC8": 20.0, "ABCC9": 2.0, "SLC26A2": 3.0, "SLC26A7": 1.0, "SLC26A8": 5.0, "SLC26A9": 0.5}
    for gene, value in expression.items():
        nodes.loc[nodes.node_id == f"GENE:{gene}", ["brain_median_tpm_max", "brain_expression_known"]] = [value, True]
    nodes.loc[nodes.node_id == "MAR05433", ["gene_reaction_rule", "brain_median_tpm_max", "brain_expression_known"]] = [K_ATP_RULE, 40.0, True]
    nodes.loc[nodes.node_id == "MAR06534", ["gene_reaction_rule", "brain_median_tpm_max", "brain_expression_known"]] = [
        " or ".join(ENSEMBL_OF[gene] for gene in ("SLC26A8", "SLC26A7", "SLC26A2", "SLC26A9")), 5.0, True]
    table, _, _, _ = human_gem_split_import(nodes=nodes, edges=edges)
    rows = table.set_index("node_id")
    assert rows.loc["MAR05433_KIR6_1", "gene_reaction_rule"] == (
        "(ENSG00000006071 and ENSG00000121361) or (ENSG00000069431 and ENSG00000121361)")
    assert rows.loc["MAR05433_KIR6_2", "gene_reaction_rule"] == (
        "(ENSG00000006071 and ENSG00000187486) or (ENSG00000069431 and ENSG00000187486)")
    assert rows.loc["MAR05433_KIR6_1", "brain_median_tpm_max"] == 20.0
    assert rows.loc["MAR05433_KIR6_2", "brain_median_tpm_max"] == 40.0
    assert rows.loc["MAR06534", "gene_reaction_rule"] == "ENSG00000112053 or ENSG00000155850"
    assert rows.loc["MAR06534", "brain_median_tpm_max"] == 5.0
    assert rows.loc["MAR06534_CHLORIDE_PORE", "gene_reaction_rule"] == "ENSG00000147606 or ENSG00000174502"
    assert rows.loc["MAR06534_CHLORIDE_PORE", "brain_median_tpm_max"] == 1.0
    assert rows.loc["MAR06534_CHLORIDE_PORE", "subsystem"] == "Transport reactions", "the rest of the row is the reaction's"


def test_each_population_takes_brain_expressed_from_its_own_catalysts():
    """Decision 9.169's rule (a reaction is flagged when any gene that catalyses it is flagged) reaches a population
    node through its own catalysts, as its value does: after propagate_brain_expression_to_reactions flags MAR06534 on
    SLC26A8, the chloride pore, whose catalysts SLC26A7 and SLC26A9 are both under the threshold, is not flagged. The
    threshold is the build's default --brain-expression-minimum-tpm, 1 TPM."""
    nodes, edges = graph_with_the_split_reactions()
    nodes = nodes.assign(brain_median_tpm_max=float("nan"), brain_expression_known=False, brain_expressed=False)
    expression = {"KCNJ8": 0.4, "KCNJ11": 40.0, "ABCC8": 0.3, "ABCC9": 0.2, "SLC26A2": 0.2, "SLC26A7": 0.9, "SLC26A8": 5.0, "SLC26A9": 0.5}
    for gene, value in expression.items():
        nodes.loc[nodes.node_id == f"GENE:{gene}", ["brain_median_tpm_max", "brain_expression_known", "brain_expressed"]] = [
            value, True, value >= 1.0]
    nodes = propagate_brain_expression_to_reactions(nodes, edges)
    assert nodes.set_index("node_id").brain_expressed[["MAR06534", "MAR05433"]].tolist() == [True, True], (
        "the whole reactions are flagged, on SLC26A8 and on KCNJ11")
    table, _, _, _ = human_gem_split_import(nodes=nodes, edges=edges)
    rows = table.set_index("node_id")
    assert rows.loc["MAR06534_CHLORIDE_PORE", "brain_median_tpm_max"] == 0.9
    populations = ["MAR06534_CHLORIDE_PORE", "MAR06534", "MAR05433_KIR6_1", "MAR05433_KIR6_2"]
    assert rows.loc[populations, "brain_expressed"].tolist() == [False, True, False, True], (
        "the pore's SLC26A7 and SLC26A9, and Kir6.1's KCNJ8, ABCC8 and ABCC9, are under the threshold; the carrier "
        "keeps SLC26A8 and Kir6.2 KCNJ11")
