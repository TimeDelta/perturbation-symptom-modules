"""Decision 9.4, the chloride charge fix of 14 October 2026 (the owner: "Definitely the second fix for chloride so
it's separate from hcl"), as it stands on Human-GEM v2.1.1 with one chloride (decision 9.151 (3), option A; the owner,
5 December 2026: "I accept fix A for chloride").

History. On Human-GEM v2.0.1 Reactome's chloride landed on `MAM02144`, which v2.0.1 annotated hydrogen chloride and
which no Human-GEM ion table held, so it had no charge and `ions_moved_inward` did not count it. Decision 9.4 gave it
chloride's charge and counted it as an ion, without merging it into `MAM01442` and without a second chloride pool
(`IONS_WITHOUT_A_HUMAN_GEM_CHARGE` held `{"Cl- (Reactome)": ("MAM02144", -1)}` from then until 5 December 2026), and
these tests held the arithmetic with `MAM02144` as the participant. Human-GEM v2.1.1 annotates `MAM01442` as chloride
(CHEBI:17996) and has no hydrogen chloride, the bridge maps Reactome's chloride to `MAM01442` by its exact id, and
option A retired the three `MAM02144` entries (docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md,
section 3).

The arithmetic 9.4 fixed must come out the same with `MAM01442` as the participant: GABA-A -1, NKCC1 0, KCC2 0. The
first tests hold it on written participants with the charge the build reads for `MAM01442`; the last holds it on the
pinned files (Human-GEM v2.1.1, ChEBI and the Reactome exports), through the build's own mapper and charge guard, and
skips when they are not on disk. The graph itself changes only when it is rebuilt, and
`tests/test_chloride_charge_sum.py` reads it.
"""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "experiments" / "build_neuronal_graph_variant.py"
specification = importlib.util.spec_from_file_location("build_neuronal_graph_variant", SCRIPT)
build = importlib.util.module_from_spec(specification)
specification.loader.exec_module(build)

from mechanistic_pathway_learning.graph.human_gem_corrections import PINNED_HUMAN_GEM_SHA256  # noqa: E402
from mechanistic_pathway_learning.graph.reactome_import import NEURONAL_POOL_DRIVING_FORCE, ions_moved_inward  # noqa: E402

CHLORIDE = build.INORGANIC_IONS["Cl-"]
CHARGES = {"MAM02519": 1, "MAM02200": 1, CHLORIDE: -1}
ION_BASES = {"Na+": "MAM02519", "K+": "MAM02200", "Cl-": CHLORIDE}

HUMAN_GEM_DIRECTORY = Path("data/raw/Human-GEM/model")
CHEBI_PATH = Path("data/raw/chebi/chebi_core.obo.gz")
REACTOME_DIRECTORY = Path("data/raw/reactome/current")


def net_charge(participants) -> float:
    moved = ions_moved_inward(participants, set(ION_BASES.values()))
    return sum(CHARGES.get(base, 0) * amount for base, amount in moved.items())


def test_reactome_chloride_is_human_gem_chloride_and_carries_chloride_s_charge():
    """Option A: no second chloride entity, no alias, and the charge guard reads chloride's term for MAM01442."""
    assert CHLORIDE == "MAM01442"
    assert build.IONS_WITHOUT_A_HUMAN_GEM_CHARGE == {}, "Reactome's chloride is no longer an ion of its own"
    assert build.ION_POOL_ALIASES == {}, "its species are the chloride pools themselves"
    assert build.ION_CHEBI_TERM_OF_BASE[CHLORIDE] == "CHEBI:17996", "chloride, charge -1"
    assert "MAM02144" not in build.ION_CHEBI_TERM_OF_BASE and "MAM02144" not in set(build.INORGANIC_IONS.values())


def test_the_gaba_a_receptor_is_hyperpolarising():
    """One Cl- from extracellular to cytosol: net -1 inward, so the edge is -1. `RCT_975340` carried none at all
    before decision 9.4."""
    gaba_a = [("in", CHLORIDE, "e", 1.0), ("out", CHLORIDE, "c", 1.0)]
    assert net_charge(gaba_a) == pytest.approx(-1.0)


def test_nkcc1_is_electroneutral_because_reactome_states_two_chlorides():
    """Na+ + K+ + 2Cl- inward is zero charge, and Reactome's SBML gives stoichiometry 2 for the chloride, so the
    sum is exactly zero and the reaction carries no current. It read +1 before decision 9.4, from Na+ and K+ alone."""
    nkcc1 = [("in", "MAM02519", "e", 1.0), ("in", "MAM02200", "e", 1.0), ("in", CHLORIDE, "e", 2.0),
             ("out", "MAM02519", "c", 1.0), ("out", "MAM02200", "c", 1.0), ("out", CHLORIDE, "c", 2.0)]
    assert net_charge(nkcc1) == pytest.approx(0.0)


def test_kcc2_is_electroneutral():
    """K+ + Cl- outward is zero charge. It read -1 before decision 9.4, from K+ alone."""
    kcc2 = [("in", "MAM02200", "c", 1.0), ("in", CHLORIDE, "c", 1.0),
            ("out", "MAM02200", "e", 1.0), ("out", CHLORIDE, "e", 1.0)]
    assert net_charge(kcc2) == pytest.approx(0.0)


def test_there_is_one_chloride_and_one_chloride_pool_per_side():
    """Option A: chloride is one ion with one node per compartment. No ion table names a second chloride, and the pools
    name chloride once, as Cl-, on the Human-GEM base."""
    ion_names = set(build.INORGANIC_IONS) | set(build.IONS_WITHOUT_A_HUMAN_GEM_CHARGE)
    assert {name for name in ion_names if name.startswith("Cl")} == {"Cl-"}
    assert {name for name, _ in NEURONAL_POOL_DRIVING_FORCE if name.startswith("Cl")} == {"Cl-"}


def is_the_pinned_human_gem() -> bool:
    paths = [HUMAN_GEM_DIRECTORY / name for name in ("metabolites.tsv", "Human-GEM.xml")]
    return all(path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == PINNED_HUMAN_GEM_SHA256[path.name] for path in paths)


@pytest.mark.skipif(not (is_the_pinned_human_gem() and CHEBI_PATH.exists() and any(REACTOME_DIRECTORY.glob("*.sbml"))),
                    reason="needs the pinned Human-GEM, the ChEBI ontology and the Reactome exports under data/raw")
def test_on_the_pinned_files_reactome_s_chloride_is_mam01442_and_the_arithmetic_holds():
    """Reactome's chloride, read from the Reactome exports, is mapped by the build's own mapper and charged by its own
    guard, as experiments/build_neuronal_graph_variant.py's main does: every Reactome chloride species lands on
    MAM01442, MAM01442 carries -1 from the corrected SBML and from CHEBI:17996, and the three reactions 9.4 was fixed on
    give GABA-A -1, NKCC1 0 and KCC2 0 (the glycine receptor -1 as well)."""
    from mechanistic_pathway_learning.evidence.laboratory_abnormality_labels import human_gem_metabolites_by_chebi, read_chebi_relations
    from mechanistic_pathway_learning.graph.human_gem_corrections import read_human_gem_metabolites, read_human_gem_sbml_text
    from mechanistic_pathway_learning.graph.node_descriptors import metabolite_charges_from_sbml
    from mechanistic_pathway_learning.graph.reactome_import import (
        SMALL_MOLECULE_KINDS, compartment_letter, parse_reactome_sbml, reactome_export_paths, read_chebi_charges)

    names, neighbours, children = read_chebi_relations(CHEBI_PATH)
    metabolites = read_human_gem_metabolites(HUMAN_GEM_DIRECTORY / "metabolites.tsv")
    mapper = build.reactome_small_molecule_mapper(names, neighbours, children, human_gem_metabolites_by_chebi(metabolites),
                                                  set(metabolites.metsNoComp))
    assert mapper("CHEBI:17996") == CHLORIDE
    sbml_charges = metabolite_charges_from_sbml(read_human_gem_sbml_text(HUMAN_GEM_DIRECTORY / "Human-GEM.xml"))
    assert sbml_charges[CHLORIDE] == -1 and "MAM02144" not in sbml_charges
    ion_charges = {base: charge for base, charge in sbml_charges.items() if base in set(build.INORGANIC_IONS.values())}
    chebi_charges = read_chebi_charges(CHEBI_PATH)
    ion_charges.update({base: chebi_charges[term] for base, term in build.ION_CHEBI_TERM_OF_BASE.items() if term in chebi_charges})
    assert ion_charges[CHLORIDE] == -1
    species, reactions = {}, {}
    for path in reactome_export_paths(REACTOME_DIRECTORY):
        file_species, file_reactions = parse_reactome_sbml(path.read_text())
        species.update(file_species)
        reactions.update({reaction.reaction_id: reaction for reaction in file_reactions})
    base_of = {}
    for species_id, entity in species.items():
        if entity.kind in SMALL_MOLECULE_KINDS or (entity.chebi_ids and not entity.uniprot_ids):
            chebi_id = entity.chebi_ids[0] if entity.chebi_ids else None
            base_of[species_id] = (mapper(chebi_id) if chebi_id else None, compartment_letter(entity.compartment))
    chloride_species = [species_id for species_id, entity in species.items() if "CHEBI:17996" in entity.chebi_ids[:1]]
    assert chloride_species and {base_of[species_id][0] for species_id in chloride_species} == {CHLORIDE}

    def net_inward_charge(reaction_id: str) -> float:
        reaction = reactions[reaction_id]
        participants = [("in", *base_of[s], n) for s, n in reaction.reactants if s in base_of]
        participants += [("out", *base_of[s], n) for s, n in reaction.products if s in base_of]
        moved = ions_moved_inward(participants, set(build.INORGANIC_IONS.values()))
        assert CHLORIDE in moved, f"RCT_{reaction_id} moves chloride across the plasma membrane"
        return sum(ion_charges[base] * amount for base, amount in moved.items())

    assert net_inward_charge("975340") == pytest.approx(-1.0), "GABA-A"
    assert net_inward_charge("975389") == pytest.approx(-1.0), "the glycine receptor"
    assert net_inward_charge("426086") == pytest.approx(0.0), "NKCC1"
    assert net_inward_charge("426155") == pytest.approx(0.0), "KCC2"
