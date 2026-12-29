# What each candidate definition of a boundary node marks, and how the requirement could be enforced (29 December 2026)

A record for decision 9.137. It holds one measurement and one session's reading. Nothing here is ruled.

**Why it was written.** The owner, having ruled the name on 28 December 2026 ("Boundary node is good"), asked on
29 December 2026 (04:37Z): "Why not a compartment transition? Also, I think it should be enforced during training
but I don't know how yet. Ideas?", and then: "You're also free to disagree that it should be enforced during
training". The first question is read as a question about what a boundary node is, not as a second name.

**Model.** The counts are a script's. The reading in sections 2 to 4 was made in a session on Fable 5.2.

## 1. The measurement

**Graph.** Release v0.5, `data/releases/v0.5/graph_full`, as committed at `f4c001cc` (created 15 December 2026):
49,652 nodes, 274,506 edges, 13,686 reactions. Measured 29 December 2026 by
`docs/records/2026-12/boundary_node_candidates_2026-12-29/count_candidates.py`, whose output with the SHA-256 of both
input files is `counts.json` in the same folder. No profile, no grown module and no label was read, so these counts
say what a definition marks and nothing about how many modules would satisfy it.

| definition | reactions marked | share of reactions | without a gene rule | nodes marked or one edge away |
| --- | --- | --- | --- | --- |
| any compartment transition | 5,109 | 37.3% | 2,674 | 23.8% |
| plasma-membrane crossing | 3,333 | 24.3% | 1,461 | 15.6% |
| narrow relation types | 517, and `VM_c` | 3.8% | 62 | 2.2% |
| ligand crossing, any protein, with the narrow set | 1,073, and `VM_c` | 7.8% | 221 | 4.3% |
| ligand crossing, typed receptor, with the narrow set | 806, and `VM_c` | 5.9% | 163 | 3.3% |

What the rows are:

- **Any compartment transition**: a reaction whose `compartment` names more than one compartment. 1,776 of the 5,109
  do not touch the extracellular compartment: cytosol with mitochondrion 503, with endoplasmic reticulum 472, with
  peroxisome 198, with lysosome 193, with nucleus 137, with Golgi 121, and smaller sets.
- **Plasma-membrane crossing**: such a reaction with the extracellular compartment among them. 2,703 of the 3,333 are
  of Human-GEM's subsystem "Transport reactions", 326 are Reactome's, 245 are "Drug metabolism", 31 are "Bile acid
  recycling" and 15 are "Curated neurotransmission". A glucose transport reaction (`MAR05029`) is among them.
- **Narrow relation types**: the 8 reactions `regulates_release` points into (dopamine, acetylcholine, GABA,
  glutamate, serotonin, noradrenaline, histamine, glycine), the 509 reactions carrying a `changes_ion_pool` or
  `driving_force` edge, and the single `membrane_potential` node `VM_c`. This is the proposal of the report of
  27 December 2026 with `clears`, `sequesters` and `voltage_gates` dropped, as the check of that report found they
  are not outputs. **The ion-flux part is not narrow**: 447 of the 517 reactions are of the subsystem "Transport
  reactions", since any transport that moves an ion carries the edge, a sodium-coupled nutrient carrier included.
- **Ligand crossing, any protein**: a plasma-membrane crossing that moves an extracellular metabolite with a
  `binds`, `activates` or `inhibits` edge into a protein or protein entity; 106 of the 1,678 extracellular
  metabolites have one. This is loose: alanine, cholesterol and bilirubin are among the 106.
- **Ligand crossing, typed receptor**: the same, the protein restricted to one the graph's own relations type as a
  receptor (a source of `couples_primary` or `couples_secondary`; a catalyst of an ion-flux reaction, directly or
  through `member_of`; a protein entity an "endogenous ligand" edge points into). 55 extracellular metabolites
  qualify and `counts.json` lists them. **Two defects of this typing**: it leaves out nuclear receptors and receptor
  tyrosine kinases, which no relation of the graph types, so cortisol is not among the 55; and it still admits
  species that are not signals in the sense meant, paclitaxel, tryptophan and putrescine among them.

## 2. Reading: why not any compartment transition

This is the session's reading of the counts.

- Every boundary node under the narrower definitions is a compartment transition, so the owner's definition is a
  correct superset. It is too wide as it stands. A third of its reactions never touch the outside of the cell, so
  they cannot be where one cell's change reaches another, which is the reason the row gives for the requirement
  ("a module reaches a symptom-side endpoint").
- Restricting it to the plasma membrane leaves a set that is four-fifths generic carriage of nutrients and waste.
- A crossing has no direction. Uptake and release are both crossings, and with one generic neuron and one membrane
  potential the graph does not separate what a cell receives from what it emits.
- **Where the owner's definition is better than the narrow one.** The graph has release reactions for eight
  transmitters only. Extracellular anandamide, 2-arachidonoylglycerol and adenosine are in the graph and bind
  receptors in it, and they can count as a cell's output only through a plasma-membrane crossing. So the narrow rule
  encodes a picture of signalling limited to vesicular release, and some form of the crossing rule is needed to
  cover the rest.
- **A middle definition, proposed and not ruled**: a plasma-membrane crossing of a species that a receptor in the
  graph binds, with ion flux and release. It is a rule by type read from edges the graph already holds, so it adds
  no learned parameter and needs no curation node by node. The two defects in section 1 have to be repaired before
  its count means anything: the receptor typing, and whether ion flux is kept whole.

## 3. Reading: against enforcing containment during training

The owner's leaning is that the requirement is enforced during training. The session disagrees with enforcing
containment, for three reasons, and the owner invited the disagreement.

1. **Growth has no gradient.** 9.158 rules that modules are re-formed each epoch from response profiles and that "no
   gradient runs through the profiles". So enforcing can only mean removing modules, forcing growth past where it
   stops, or silencing a module's readout. Removing is a pruning step, and 9.161 (h) dropped pruning after it "cost
   test AUROC" and "lost planted modules". That finding is about another filter and is not evidence about this one.
2. **Reaching is not containing.** The row's reason is that a module "reaches a symptom-side endpoint". A set of
   nodes that drives release is a mechanism whether or not the release reaction is one of its members. Forcing the
   boundary node in admits a member below the floor of 9.158 (10).
3. **It moves the study bias to the exit side.** The owner opened this row because requiring a seed "biases it
   towards known studied targets". With boundary nodes as sparse as the narrower definitions make them, a module in
   a poorly curated transmitter system fails for a gap in the graph, and the model then explains the symptom with
   another module that passes.

**A caution against the session's own alternative, unmeasured.** The graph's largest component holds 99.6% of its
nodes and propagation runs to a fixed point, so "reaches a boundary node" at the 1e-10 threshold of 9.158 (3) may
hold for nearly every module, which would make a reach condition empty. This is a guess and no run supports it.

## 4. Ways to enforce it, should the owner rule that it is enforced

None adds a learned parameter. The order is the session's.

1. **Silence, not removal.** Growth as ruled. A module with no boundary node reads zero, as 9.158 (3) makes a module
   reached at no member read zero, and it is reported as having no exit.
2. **A price.** The module pays, in description length, for the shortest route to a boundary node, beside the costs
   of 9.158 (10) and (11). This is the soft form.
3. **The module read at its boundary.** The attention of 9.158 (18) restricted to boundary members. Closest to
   physiology, and the largest change to a ruled item.
4. **Growth continued to the boundary.** Containment by construction, breaking the floor of (10).
5. **Seeds at boundary nodes.** Containment by construction, against 9.158 (22), and the number of modules is then
   tied to the number of boundary nodes.

## 5. What is owed before a ruling can rest on a number

One label-free measurement: grow modules on the graph the folds will be drawn from and count how many contain, and
how many reach, a boundary node under each definition of section 1. It is not scoped, and it depends on growth being
called on the real graph, which `docs/records/2026-12/before_the_draw_chain_2026-12-28.md` records as not yet done.
