"""The structural parts of amendment item 37a built on 4 December 2026 (mechanistic_pathway_learning/graph/
reactome_import.py, graph/membrane_potential.py and the tables of experiments/build_neuronal_graph_variant.py):
(i) a reaction's classes are what its catalysts assemble, which replaces the class of the first catalyst gene in
sorted order; (ii) and (v) a reaction split into one node per population, each taking the catalysts that assemble it;
(v) the anoctamins RCT_2684901 loses; (vi) the carriers taken out of the pore test. All of it is read by the
pores_and_clamped_pools build alone. The population weights wait on [P 1], so no test here pins a weight that the
same-pore table would change, only the per-node weight each node takes now. Since 8 December 2026 Nax's population
node takes no conductance edge, no weight and no unit (amendment item 37a, "Amended 8 December 2026: Nax takes no
conductance edge"; PopulationNode.no_conductance_edge), and the tests below hold that it is the only one."""
from __future__ import annotations

import dataclasses

import pandas as pd
import pytest

from experiments.build_neuronal_graph_variant import (
    ANOCTAMINS_THAT_ARE_NOT_THIS_PORE,
    CURATED_REACTIONS,
    NAX_TAKES_NO_CONDUCTANCE_EDGE,
    PORE_TEST_CARRIERS,
    POPULATION_SPLITS,
    REACTOME_ENTITY_MEMBERS_REMOVED,
    REACTOME_REACTION_CATALYSTS_REMOVED,
)
from mechanistic_pathway_learning.graph.membrane_potential import (
    MIXED_PORE_PERMEABILITIES, conductance_edge_for_a_pore, mixed_pore_classes_assembled, mixed_pore_weight_millivolts)
from mechanistic_pathway_learning.graph.reactome_import import (
    MEMBRANE_POTENTIAL_NODE, PopulationNode, ReactionSplit, neuronal_pool_id, read_human_gem_participants, restrict_gene_rule,
    validate_reaction_splits)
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
    """CHRNA3 sorts before CHRND, so until 4 December 2026 this reaction took the neuronal class by the alphabet. Under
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


def sodium_leak_import(build: str = "pores_and_clamped_pools", splits=POPULATION_SPLITS):
    """The build script's own MAR_SODIUM_LEAK and split row through the importer, NALCN and SCN7A both channels."""
    leak = next(curated for curated in CURATED_REACTIONS if curated.reaction_id == "MAR_SODIUM_LEAK")
    leak_splits = tuple(split for split in splits if split.reaction_id == "MAR_SODIUM_LEAK")
    return run_import(curated_reactions=[leak], membrane_potential_build=build, pore_genes={"NALCN", "SCN7A", "SCN1A"},
                      pore_genes_by_ion={**NO_ION_CHANNEL_GENES, "Na+": {"NALCN", "SCN7A", "SCN1A"}}, reaction_splits=leak_splits)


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


# What this branch built from 4 to 8 December 2026, as history: Nax's row stated the NALCN class it carried inside
# MAR_SODIUM_LEAK. And sheet option (b), which the owner did not choose: no class and no ruling, so the build's rule
# gives SCN7A, which passes the ion-matched test in this fixture, the sodium-only unit.
NAX_ROW_OF_4_DECEMBER = nax_row(no_conductance_edge=None, pore_class="NALCN")
NAX_ROW_OF_OPTION_B = nax_row(no_conductance_edge=None)


def test_the_nax_row_rules_no_conductance_edge_with_its_reason_and_source():
    """Amendment item 37a, "Amended 8 December 2026: Nax takes no conductance edge" (sheet No. 69, option (c)): the node
    keeps its own population and takes no conductance edge and no weight, flagged as sourced, with no current at
    resting sodium shown in any source read. The display name is left as it was (sheet No. 176 is not answered)."""
    row = nax_row()
    assert row.pore_class is None, "the NALCN class is not used"
    assert row.no_conductance_edge == NAX_TAKES_NO_CONDUCTANCE_EDGE
    for words in ("sourced, with no current at resting sodium shown in any source read",
                  "Amended 8 December 2026: Nax takes no conductance edge",
                  "docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md", "No. 69"):
        assert words in NAX_TAKES_NO_CONDUCTANCE_EDGE
    assert row.display_name == "sodium leak into the cytosol through Nax (SCN7A)"


def test_nax_takes_no_conductance_edge_no_weight_and_no_unit():
    """MAR_NAX_SODIUM stays its own node with SCN7A's catalysis and its sodium chemistry, but no edge of any relation
    reaches VM_c from it, so it carries no weight (37a (iv)) and no counted unit (37a (vii)); the summary lists it with
    its row's reason. NALCN keeps the leak reaction, its NALCN-class unit and its unflagged evidence."""
    nodes, edges, _, summary = sodium_leak_import()
    assert "MAR_NAX_SODIUM" in set(nodes.node_id)
    assert not ((edges.source_id == "MAR_NAX_SODIUM") & (edges.target_id == MEMBRANE_POTENTIAL_NODE)).any()
    pores_ = conductance_edges(edges)
    assert "MAR_NAX_SODIUM" not in pores_.index
    assert pores_.loc["MAR_SODIUM_LEAK", "weight"] == pytest.approx(NALCN_WEIGHT)
    assert "[P 1]" not in pores_.loc["MAR_SODIUM_LEAK", "evidence_source"]
    assert summary["conductance_edges"]["NALCN"] == 1, "MAR_SODIUM_LEAK's unit alone"
    assert summary["population_nodes_without_a_conductance_edge"] == [
        f"MAR_NAX_SODIUM (sodium leak into the cytosol through Nax (SCN7A)): {NAX_TAKES_NO_CONDUCTANCE_EDGE}"]
    assert summary["pores_without_a_conductance_edge"] == [] and summary["excluded_by_the_ion_matched_test"] == []


@pytest.mark.parametrize("former,its_edge_weight", [
    (NAX_ROW_OF_4_DECEMBER, NALCN_WEIGHT),
    (NAX_ROW_OF_OPTION_B, conductance_edge_for_a_pore("Na+", None)[1]),
], ids=["the NALCN class of 4 December 2026", "option (b), no class and no ruling"])
def test_the_ruling_changes_the_graph_by_exactly_nax_conductance_edge(former, its_edge_weight):
    """Against the row it replaces, and against the row with its class dropped and no ruling (which would build option
    (b), not (c)), the ruled row removes one edge, MAR_NAX_SODIUM's driving_force edge into VM_c, and one counted unit,
    and leaves every node and every other edge as it was."""
    nodes, edges, _, summary = sodium_leak_import()
    former_nodes, former_edges, _, former_summary = sodium_leak_import(splits=sodium_leak_splits_with(former))
    key = ["source_id", "target_id", "relation_type"]
    only_former = former_edges.merge(edges[key], on=key, how="left", indicator=True).query("_merge == 'left_only'")
    assert list(zip(only_former.source_id, only_former.target_id, only_former.relation_type)) == [
        ("MAR_NAX_SODIUM", MEMBRANE_POTENTIAL_NODE, "driving_force")]
    assert only_former.weight.iloc[0] == pytest.approx(its_edge_weight)
    assert len(former_edges) == len(edges) + 1
    kept = former_edges.drop(only_former.index)

    def sort(table):
        return table.sort_values(key).reset_index(drop=True)

    pd.testing.assert_frame_equal(sort(kept), sort(edges))
    pd.testing.assert_frame_equal(former_nodes.drop(columns="degree").reset_index(drop=True),
                                  nodes.drop(columns="degree").reset_index(drop=True))
    assert sum(former_summary["conductance_edges"].values()) == sum(summary["conductance_edges"].values()) + 1
    assert former_summary["population_nodes_without_a_conductance_edge"] == []


def test_the_other_builds_keep_the_sodium_leak_whole():
    nodes, edges, _, summary = sodium_leak_import(build="computed_from_the_pools")
    assert "MAR_NAX_SODIUM" not in set(nodes.node_id)
    catalysis = edges[(edges.relation_type == "catalyzed_by") & (edges.target_id == "MAR_SODIUM_LEAK")]
    assert set(catalysis.source_id) == {"GENE:NALCN", "GENE:SCN7A"}
    assert summary["population_splits"] == {}
    assert summary["population_nodes_without_a_conductance_edge"] == []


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
    assert summary["population_nodes_without_a_conductance_edge"] == [], "no Human-GEM population is ruled out of the edge"
    assert summary["population_splits"]["MAR05433"] == ["MAR05433_KIR6_1", "MAR05433_KIR6_2"]
    for population in ("MAR05433_KIR6_1", "MAR05433_KIR6_2"):
        assert ((edges.source_id == f"{POTASSIUM}c") & (edges.target_id == population) & (edges.relation_type == "substrate_of")).any()


def test_a_human_gem_population_ruled_out_of_the_edge_loses_that_edge_alone():
    """PopulationNode.no_conductance_edge is collected for Human-GEM splits as for curated ones. No Human-GEM row sets
    it (Nax, the one row that does, is curated), so this test sets it on MAR05433_KIR6_1's row. Against the unruled
    import the node loses its driving_force edge into VM_c and nothing else: a Human-GEM reaction's ions are currency
    nodes and it reaches the neuronal pools through changes_ion_pool edges, which are its chemistry and are kept, where
    a curated reaction such as Nax's reaches them through its own substrate and product edges. The node is listed with
    its row's reason, and potassium counts one unit, Kir6.2's."""
    reason = "a ruling set by this test alone"
    splits = tuple(split for split in POPULATION_SPLITS if split.reaction_id in ("MAR06534", "MAR05433"))
    ruled = tuple(dataclasses.replace(split, populations=tuple(
        dataclasses.replace(population, no_conductance_edge=reason) if population.node_id == "MAR05433_KIR6_1" else population
        for population in split.populations)) for split in splits)
    kir6_1 = next(population for split in ruled for population in split.populations if population.node_id == "MAR05433_KIR6_1")
    nodes, edges, _, summary = human_gem_split_import(reaction_splits=splits)
    ruled_nodes, ruled_edges, _, ruled_summary = human_gem_split_import(reaction_splits=ruled)
    key = ["source_id", "target_id", "relation_type"]
    only_unruled = edges.merge(ruled_edges[key], on=key, how="left", indicator=True).query("_merge == 'left_only'")
    assert list(zip(only_unruled.source_id, only_unruled.target_id, only_unruled.relation_type)) == [
        ("MAR05433_KIR6_1", MEMBRANE_POTENTIAL_NODE, "driving_force")]
    assert len(edges) == len(ruled_edges) + 1

    def sort(table):
        return table.sort_values(key).reset_index(drop=True)

    pd.testing.assert_frame_equal(sort(edges.drop(only_unruled.index)), sort(ruled_edges))
    pd.testing.assert_frame_equal(nodes.drop(columns="degree").reset_index(drop=True),
                                  ruled_nodes.drop(columns="degree").reset_index(drop=True))
    pool_edges = ruled_edges[(ruled_edges.source_id == "MAR05433_KIR6_1") & (ruled_edges.relation_type == "changes_ion_pool")]
    assert set(pool_edges.target_id) == {neuronal_pool_id(POTASSIUM, "c"), neuronal_pool_id(POTASSIUM, "e")}
    assert ruled_summary["population_nodes_without_a_conductance_edge"] == [
        f"MAR05433_KIR6_1 ({kir6_1.display_name}): {reason}"]
    assert summary["conductance_edges"]["K+"] == 2 and ruled_summary["conductance_edges"]["K+"] == 1
    assert ruled_summary["conductance_edges"]["Cl-"] == 1, "the chloride pore of MAR06534 is not touched"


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
    ((PopulationNode("A", ("X",), "x", no_conductance_edge=" "), PopulationNode("B", ("Y",), "y")), "no_conductance_edge is empty"),
    ((PopulationNode("A", ("X",), "x", pore_class="NALCN", no_conductance_edge="ruled"), PopulationNode("B", ("Y",), "y")),
     "takes no conductance edge has no class to state"),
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
    assert [population.node_id for population in populations if population.no_conductance_edge is not None] == ["MAR_NAX_SODIUM"], \
        "Nax is the one population ruled out of the conductance edge"
    assert [population.node_id for population in populations if population.pore_class is not None] == [], \
        "no row states a class since 8 December 2026"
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
