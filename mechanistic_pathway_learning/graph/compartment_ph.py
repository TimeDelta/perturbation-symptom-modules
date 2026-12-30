"""Compartment pH as a throughput ceiling, not as a message (the owner, 13 October 2026: "i don't think we've
incorporated compartment pH yet, which is important", and of this design: "perfect solution. implement it").

What the graph already has. Protons are nodes, one per compartment, with 6,271 reaction edges between them and the
reactions that produce or consume them: on graph_full_neuronal_split_binders_drugs_v4_enzymes, 2,048 producing and
1,281 consuming reactions at the cytosolic proton alone. So a perturbation's effect on a compartment's proton balance
is already computed. Two things stopped it being used, and the first still does.

- **It goes nowhere.** The Human-GEM proton nodes carry `is_currency`: nine in the base graph, and a tenth, the
  vesicle lumen's `MAM02039v`, only in a graph that goes through the Reactome import
  (reactome_import.import_reactome_layer, which experiments/build_neuronal_graph_variant.py runs) from main since
  6 December 2026, and only while the chosen Reactome pathways name hydron in a vesicle lumen (those of Reactome v98
  did, measured on 4 December 2026). A currency node's outgoing edges are dropped
  (linear_response_encoder.signed_stacked_adjacency), so the node still *receives* and its deviation is computed, but
  it sends nothing. That is the right call for a message: a node touching 3,329 reactions that sent freely would
  couple the graph to itself through H+ and make every pair of reactions neighbours.
- **There were two pools for one species, until 6 December 2026.** Human-GEM contributed `MAM02039*` and Reactome
  `CHEBI15378*` (Human-GEM annotates H+ as proton, CHEBI:24636, where Reactome names hydron, CHEBI:15378), with
  different base metabolite ids, so they never merged, and the Human-GEM copy held 50 to 100 times the reactions of
  the Reactome copy in every compartment both describe. Since then the Reactome import maps hydron onto `MAM02039`
  (amendment item 37o, ruling Q4; REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM in experiments/build_neuronal_graph_variant.py,
  first built on 4 December 2026 on the Human-GEM v2.1.1 branch (commit 16201d7d), on main since 6 December 2026;
  the 4 December counts are held as history in docs/drafts/v5_proton_merge_37o_2026-12-06.progress.md), so a graph
  built from main since has one proton node per compartment. What this paragraph said on 13 October 2026, that only the Reactome copy
  propagated, stopped holding once the name rule of tag_currency_metabolites was applied over the completed import:
  the Reactome copy is named "H+", and all seven of its nodes were currency on an import over Human-GEM v2.0.1 and
  Reactome v98 measured on 4 December 2026.

What this module does instead. A proton deviation is read **after** the propagation has settled, at whichever pool
node governs each compartment, and becomes a multiplier on the throughput of every node in that compartment:

    delta pH = -log10(1 + sensitivity * proton deviation),   w_pH(compartment) = exp(-(delta pH / width) ** 2)

with the deviation read as a fractional change in [H+] and the width learned per compartment
(models/linear_response_encoder.py, `compartment_ph_weight`, which holds the computation; this docstring describes it).
Until 13 October 2026 the form was exp(-(sensitivity * proton deviation) ** 2), on the proton deviation directly; the
owner then asked for pH on the log scale ("why not use true pH on the log scale so it fits nicely into equations?").

A weight does not propagate, so the hub problem does not arise; the enzymes of an acidified compartment simply pass
less. The form is registered and the magnitude is learned, which is the honest division, and two things follow from
it being applied after the fixed point: the fixed point is reached before the weight is applied, so the contraction
the stopping rule rests on is untouched; and the weight lies in (0, 1], so it cannot raise a norm. What it breaks is
positive homogeneity of degree one - doubling the input no longer doubles the response, because the weight reads the
deviation's size - and that is the registered cost. **A gain-of-function is not the exact negative of a
loss-of-function under this form.** The linear form of before 13 October 2026 was even in the deviation and gave the
two the same weight; the log form is not, because acidifying and alkalinising by the same fraction move pH by
different amounts, and that mirror was withdrawn on 13 October 2026 (the encoder's docstring has the reasoning; the
registration calls the asymmetry the chemistry and not a defect, item 22a).

**Where a pH constant enters, and where none does.** Until 29 December 2026 none entered anywhere: converting a
deviation to pH units would need the resting proton concentration per compartment, a pH-activity curve would need
each enzyme's pH optimum, and with no optima at the scale of 13,793 reactions each reaction's optimum was taken to be
its own compartment's resting state. The weight was then a function of the deviation from rest alone and the resting
value cancelled out of the form. Decision 9.135 ruled on 6 December 2026 that this simplification is a defect to
repair (the owner: "how can that not be a defect?"), and on 7 December 2026 set what replaces it: a measured optimum
per protein, else the same protein's in another species, else an optimum and width learned per protein; decision
9.191 of 27 December 2026 then removed the learned pair, so a protein with no sourced optimum stays at the resting pH
of its compartments, flagged as unsourced.

**What is built, since 29 December 2026 (decision 9.200).** A reaction whose catalyst has a sourced human optimum
that passes the owner's bar carries two fixed ionisation constants (graph/enzyme_ph_optima.py), and
`compartment_ph_inputs` hands the encoder those constants and each compartment's resting pH
(graph/compartment_resting_ph.py), because that curve is read on absolute pH and the resting value no longer
cancels. Its weight is the enzyme's activity at the shifted pH over its activity at rest, so it is still 1 while the
compartment is unmoved (the owner, 29 December 2026: "Scale to 1 at rest"). **What is not built:** the other-species
fallback of 9.135, whose rows sit in the curated table unverified as orthologues and unused. Every node without a
pair therefore still takes the weight centred on rest, with the width learned per compartment (ruling S3a), which
says that moving a compartment away from its resting proton balance costs throughput.

The constants would be needed for a different question, the ionisation of a drug against a compartment's pH and so
the trapping of bases in the lysosome, which is not this module.
"""
from __future__ import annotations

import numpy as np

from mechanistic_pathway_learning.graph.compartment_resting_ph import resting_ph
from mechanistic_pathway_learning.graph.enzyme_ph_optima import (
    centres_passing_the_bar,
    centres_per_reaction_passing_the_bar,
    ionisation_constants_per_node,
)

# the pool to prefer where a compartment has more than one proton node, as on a graph built before the hydron merge
# reached main on 6 December 2026 (amendment item 37o, Q4): the one that the reactions actually use
PROTON_DISPLAY_NAME = "H+"
PREFERRED_PROTON_PREFIX = "MAM"  # Human-GEM, 50 to 100 times the reaction count of the Reactome copy per compartment


def proton_node_of_compartment(node_ids, node_display_names, node_compartments, node_degrees=None) -> dict[str, int]:
    """compartment -> the index of the proton node that governs it.

    Where both pools describe a compartment, as on a graph built before the hydron merge reached main on 6 December
    2026, the Human-GEM node wins, because the reactions are there; where only one does, that one governs. A
    compartment named by a transport reaction ("c;m") is not a compartment of its own and never appears here."""
    candidates: dict[str, list[int]] = {}
    for index, (node_id, display_name, compartment) in enumerate(zip(node_ids, node_display_names, node_compartments)):
        if str(display_name).strip() != PROTON_DISPLAY_NAME or ";" in str(compartment) or not str(compartment):
            continue
        candidates.setdefault(str(compartment), []).append(index)
    governing: dict[str, int] = {}
    for compartment, indices in candidates.items():
        preferred = [index for index in indices if str(node_ids[index]).startswith(PREFERRED_PROTON_PREFIX)]
        pool = preferred or indices
        if len(pool) > 1 and node_degrees is not None:  # same source twice should not happen; take the one the reactions use
            pool = [max(pool, key=lambda index: node_degrees[index])]
        governing[compartment] = pool[0]
    return governing


def compartment_index_per_node(node_compartments, compartments_in_order) -> np.ndarray:
    """[N] index into compartments_in_order, -1 for a node that is in none of them (no compartment, or several, as a
    transport reaction has). A node with no governing compartment takes no pH weight."""
    position = {compartment: index for index, compartment in enumerate(compartments_in_order)}
    return np.asarray([position.get(str(compartment), -1) for compartment in node_compartments], dtype=np.int64)


def compartment_ph_inputs(data, node_table=None, optima_table=None) -> dict:
    """The encoder keywords for the pH weight, or {} when the graph names no proton node in any single compartment.

    With `node_table` (the graph's nodes.parquet) and `optima_table` (configs/curated_enzyme_ph_optima_draft.csv) it
    also returns the two ionisation constants of every node and each compartment's resting pH, which is what decision
    9.200 asks the encoder to weigh an enzyme by (graph/enzyme_ph_optima.py says how a pair is got and which proteins
    qualify, and since 30 December 2026 which rows speak for one named reaction only). Without them the encoder gets the per-compartment Gaussian alone, which is ruling S3a's fallback and
    what every run before 29 December 2026 did everywhere.
    """
    if getattr(data, "node_compartment", None) is None:
        return {}
    degrees = getattr(data, "node_degree", None)
    governing = proton_node_of_compartment(data.node_ids, data.node_display_name, data.node_compartment, degrees)
    if not governing:
        return {}
    compartments = sorted(governing)
    inputs = {"ph_compartment_names": compartments,
              "ph_proton_node_index": np.asarray([governing[compartment] for compartment in compartments], dtype=np.int64),
              "ph_compartment_of_node": compartment_index_per_node(data.node_compartment, compartments)}
    if node_table is None or optima_table is None:
        return inputs
    if list(node_table.node_id) != list(data.node_ids):
        raise ValueError("node_table must hold the graph's nodes in the order data.node_ids gives them")
    centres = centres_passing_the_bar(optima_table)
    reaction_centres = centres_per_reaction_passing_the_bar(optima_table)  # the rows measured on a named reaction
    constants, counts = ionisation_constants_per_node(node_table, centres, reaction_centres=reaction_centres)
    inputs["ph_node_ionisation_constants"] = constants
    inputs["ph_compartment_resting_ph"] = np.asarray(
        [resting_ph(compartment) for compartment in compartments], dtype=np.float64)
    inputs["ph_ionisation_constant_counts"] = counts  # for the run record, not an encoder keyword
    return inputs
