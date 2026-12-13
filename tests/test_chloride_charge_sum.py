"""The chloride charge sum, read on the built neuronal graph: the defect of 14 October 2026, its fixes, and since 5
December 2026 one chloride.

Found by the physiology review of 13-14 October. On Human-GEM v2.0.1 the graph carried chloride under two
identifiers: `MAM01442*`, Human-GEM's chloride, and `MAM02144*`, Reactome's chloride (three of its four compartments
display-named "Cl-"), which was in neither the Human-GEM SBML's ion charges nor any ion table. `INORGANIC_IONS` keys
chloride on `MAM01442` alone, `ion_charges` is built by filtering SBML charges to those bases, and
`reactome_import.py` computes `inward_charge = sum(ion_charges.get(base, 0) * amount ...)`, so a Reactome reaction
whose chloride was `MAM02144` contributed nothing to the charge sum and was not even counted as moving an ion.

History of these tests, kept because each step was a rebuild. They first asserted the defect as it stood, since the
fix required the graph to be rebuilt (decision 1.2, the owner's). The rebuild of 15 October 2026, with the charge
guard of commit 090f001 (decision 9.4), gave GABA_A and the glycine receptor `changes_membrane_potential` at -1 and
NKCC1 and KCC2 no membrane-potential edge, and two tests were inverted to it. The rebuild of 4 November 2026 (Reactome
release 98, decision 9.111) was the first under decision 9.87 (`computed_from_the_pools`: "the 412 reaction edges into
`VM_c` are not made") and decision 9.75 (`ION_POOL_ALIASES`, `MAM02144` -> `MAM01442`, so a reaction moving `MAM02144`
chloride reached the neuronal chloride pools through `changes_ion_pool` edges), and two were inverted again.

Since 5 December 2026 (decision 9.151 (3), option A; the owner: "I accept fix A for chloride") Human-GEM v2.1.1
annotates `MAM01442` as chloride and has no hydrogen chloride, Reactome's chloride maps to `MAM01442`, and the build
passes no alias. Reactome's chloride species in the cytosol and, under the computed builds (among them
pores_and_clamped_pools, which scripts/rebuild_data_layer.sh passes since 13 December 2026), outside the cell are then
the neuronal chloride pools themselves, so its
reactions fill and draw on the pools through their own `product_of` and `substrate_of` edges, as Reactome's Na+ and K+
reactions do, and carry no `changes_ion_pool` edge. The tests below hold that. A graph built before that date (on
Human-GEM v2.0.1) still has the `MAM02144` nodes and the alias edges, and fails them until it is rebuilt.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

GRAPH = Path("data/processed/graph_full_neuronal")
ELECTRICAL = ("changes_membrane_potential", "changes_ion_pool")
CYTOSOLIC_CHLORIDE_POOL, EXTRACELLULAR_CHLORIDE_POOL = "NEURON_MAM01442c", "NEURON_MAM01442e"

pytestmark = pytest.mark.skipif(not (GRAPH / "edges.parquet").exists(),
                                reason="data/processed/graph_full_neuronal (the neuronal variant from which "
                                       "scripts/rebuild_data_layer.sh builds the confirmatory graph_full_neuronal_split_binders) "
                                       "is not built in this checkout")


@pytest.fixture(scope="module")
def graph() -> tuple[pd.DataFrame, pd.DataFrame]:
    return (pd.read_parquet(GRAPH / "nodes.parquet"),
            pd.read_parquet(GRAPH / "edges.parquet", columns=["source_id", "target_id", "relation_type", "sign"]))


def test_one_chloride_identifier_carries_chloride(graph):
    """The root of the defect is gone: no `MAM02144` node, and the chloride pools are on Human-GEM's base."""
    nodes, _ = graph
    assert sorted(nodes.node_id[nodes.node_id.str.startswith("MAM02144")]) == [], \
        "a MAM02144 node means a graph built on Human-GEM v2.0.1, before one chloride (decision 9.151 (3), option A)"
    assert {CYTOSOLIC_CHLORIDE_POOL, EXTRACELLULAR_CHLORIDE_POOL} <= set(nodes.node_id), "both chloride pools are built"
    assert set(nodes.base_metabolite_id[nodes.node_id.isin([CYTOSOLIC_CHLORIDE_POOL, EXTRACELLULAR_CHLORIDE_POOL])]) == {"MAM01442"}


def test_the_ligand_gated_chloride_channels_move_chloride_into_the_cell(graph):
    """GABA_A and the glycine receptor move only chloride, from outside the cell to the cytosol. While chloride's charge
    was dropped they had no electrical edge at all; the rebuild of 15 October 2026 gave each a
    `changes_membrane_potential` edge at -1; under decision 9.87 no reaction carries that edge, and from 4 November to
    5 December 2026 each reached the pools through `changes_ion_pool` edges (+1 into the cytosolic pool, -1 into the
    extracellular one). With one chloride each draws on the extracellular pool and fills the cytosolic one through its
    own substrate and product edges, which carry the same signs, and carries no electrical edge of its own. That holds
    under `pores_and_clamped_pools` too, the registered build since 13 December 2026 (decisions 9.112 and 9.113): what
    it adds for a chloride pore is a conductance edge into VM_c under `driving_force`, which is not one of the
    relations counted here."""
    _, edges = graph
    for reaction, what in (("RCT_975340", "GABA_A heteropentamer"), ("RCT_975389", "glycine receptor")):
        electrical = edges[(edges.source_id == reaction) & edges.relation_type.isin(ELECTRICAL)]
        assert electrical.empty, f"{what} ({reaction}) reaches the potential through the pools only (9.87), and is on them"
        assert ((edges.source_id == EXTRACELLULAR_CHLORIDE_POOL) & (edges.target_id == reaction) & (edges.relation_type == "substrate_of")).any(), \
            f"{what} ({reaction}) draws on the extracellular chloride pool"
        assert ((edges.source_id == reaction) & (edges.target_id == CYTOSOLIC_CHLORIDE_POOL) & (edges.relation_type == "product_of")).any(), \
            f"{what} ({reaction}) fills the cytosolic chloride pool"


def test_two_electroneutral_cotransporters_carry_no_current(graph):
    """NKCC1 moves Na+ + K+ + 2Cl- inward and KCC2 moves K+ + Cl- outward. Both are electroneutral.

    While chloride's charge was dropped, NKCC1's Na+ and K+ left +1 and KCC2's K+ left -1, and the graph carried the
    two as opposing currents. With chloride counted, neither carries a `changes_membrane_potential` edge at all.
    Inverted after the rebuild of 15 October 2026. Since decision 9.87 no reaction carries that edge, so on the rebuild
    of 4 November 2026 this holds for every reaction and no longer tells the charge sum apart; the charge sum itself
    is held on the pinned files by tests/test_chloride_charge_fix.py."""
    _, edges = graph
    for reaction, what in (("RCT_426086", "NKCC1"), ("RCT_426155", "KCC2")):
        row = edges[(edges.source_id == reaction) & (edges.relation_type == "changes_membrane_potential")]
        assert row.empty, f"{what} ({reaction}) is electroneutral and should carry no membrane-potential edge"


def test_the_reactions_moving_reactome_chloride_feed_the_neuronal_chloride_pool(graph):
    """The pool node exists and the Reactome reactions that move chloride into the cell fill it. From 4 November to 5
    December 2026 they reached it through the alias of decision 9.75 (`ION_POOL_ALIASES`, `MAM02144` -> `MAM01442`);
    since then their chloride is the pool, and they fill it through their own `product_of` edges. Until the rebuild of
    4 November 2026 this test held the defect, that none reached it."""
    _, edges = graph
    into_the_pool = edges[(edges.target_id == CYTOSOLIC_CHLORIDE_POOL) & (edges.relation_type == "product_of")]
    assert {"RCT_975340", "RCT_975389"} <= set(into_the_pool.source_id), "GABA_A and the glycine receptor fill the chloride pool"
