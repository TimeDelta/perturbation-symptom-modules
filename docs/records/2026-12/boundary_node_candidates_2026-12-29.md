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

## 6. Dated addition, 29 December 2026: the scope of the measurement owed, in three stages

Section 5 called the measurement label-free and left it unscoped. Scoping it found that only part of it is
label-free, so it is split here. Stage 1 was run the same day and is section 7.

**Stage 1, the graph alone (run).** How often a group of candidate nodes contains, or has a directed walk to, a
boundary node under each definition, with no profile, no grown module and no label. It gives the base rate a count
on grown modules has to be read against, and it tests the guess at the end of section 3.

**Stage 2, the grown modules (not runnable yet).** The count section 5 asked for: of the modules growth returns,
how many contain a boundary node, how many have a member with a directed walk to one within one, two and three
steps and to closure, each by module size and beside stage 1's base rate at that size. Three things stand before
it, read from the code and the rows and not from a run:

- **The profiles need the head.** 9.158 (5) forms a compound's profile columns from "the states behind its winning
  symptom logits", so the profiles growth reads exist only inside a training run. The measurement is therefore not
  label-free, and on the confirmatory data it belongs to training folds and never to a held-out one.
- **Growth is not called by the training loop.** `experiments/run_main_model.py` has no call to
  `models/module_growth.py`, and the wiring waits on the open questions of
  `docs/drafts/growth_wiring_sheet_2026-12-27.md`.
- **`grow_modules` cannot hold the released graph in this container.** It forms `gram = profiles @ profiles.T` over
  every node, which for the 49,652 nodes of v0.5 `graph_full` is 19.7 GB in float64 against 15 GB of memory, the
  same arithmetic by which the module's own docstring rules out `neighbour_lists` there. Restricting the Gram matrix
  to the 38,900 candidates gives 12.1 GB, and to float32 half of that. This is arithmetic on the code as read; the
  call was not tried. It is a matter for the growth wiring and not for this row.

Once growth is wired, stage 2 costs a few boolean masks per epoch: the marking of
`count_candidates.marked_node_sets` taken once, then one membership test and one reverse walk per definition. So
it is best built as a line the training loop reports each epoch and not as a separate run. An earlier stand-in,
growth on the profiles of an untrained encoder, is not proposed: those are not the profiles of 9.158 (5), and its
answer would be about another object.

**Stage 3, what enforcing costs (not started; needs a ruling first).** Stage 2 says how many modules a requirement
would silence, price or remove. Whether doing so loses real modules is a different question, and the planted worlds
of 9.161 are where the repository has asked it before (pruning, 9.161 (h)). An arm of
`experiments/run_planted_growth_check.py` would plant boundary nodes and compare the ways of section 4 on whether
planted modules survive. A planted world has no compartments, so where its boundary nodes sit is a design choice
that follows the definition, and the definition is the owner's and is not ruled.

**What no stage decides.** What a boundary node is, how strict "contain" is, and whether the requirement is
enforced.

## 7. Dated addition, 29 December 2026: stage 1's result

**Graph and inputs.** Release v0.5, `data/releases/v0.5/graph_full` and
`data/releases/v0.5/evidence_full/evidence_records.parquet`, measured 29 December 2026 by
`structural_base_rates.py` in this record's folder, output `structural_base_rates.json` with the SHA-256 of the
three inputs. Candidates are those of `experiments/measure_growth_candidates.py`: 38,900 of the 49,652 nodes, over
the 2,805 perturbations with a seed in the graph, which are all the records carry and not a training slice. The
random groups are the control of 9.158, 400 connected groups of candidates at each size, the same groups for every
definition (seed 20261229). The marking is the code that produced `counts.json`; `count_candidates.py` was split
into two functions for that and its output checked byte-identical.

| definition | candidates marked | group of 5 | of 20 | of 100 | of 500 | walk within 3 steps | walk to closure | to closure, currency removed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| any compartment transition | 12.1% | 29% | 42% | 56% | 93% | 62.3% | 83.5% | 78.1% |
| plasma-membrane crossing | 7.9% | 21% | 31% | 47% | 87% | 48.1% | 82.6% | 75.8% |
| narrow relation types | 1.3% | 5% | 7% | 19% | 54% | 31.5% | 79.2% | 67.4% |
| ligand crossing, any protein | 2.7% | 10% | 14% | 36% | 75% | 37.0% | 79.4% | 67.7% |
| ligand crossing, typed receptor | 2.1% | 8% | 12% | 29% | 69% | 34.6% | 79.3% | 67.6% |

The group columns are the share of random connected groups of that size holding at least one marked node, edge
direction ignored as growth ignores it. The walk columns are the share of single candidates with a walk along the
edges' direction into the marked set, the candidate itself counting. "Currency removed" drops the 24,956 edges
that touch one of the 256 currency metabolites, the route rule of 9.173.

**Reading (the session's, Fable 5.2).**

- **Reach to closure does not tell the definitions apart.** It runs from 79.2% to 83.5% of candidates across
  definitions that mark between 518 and 5,109 nodes. A module reaches when any member does, so for a module of more
  than a few nodes the condition will hold nearly always, under any definition. The guess at the end of section 3
  is supported in that form. It was wrong in one respect: about a fifth of single candidates have no walk at all,
  so the condition is not empty for a module of one node. Under the narrow definition those are 1,123 of 6,695
  genes, 1,906 of 11,049 proteins, 813 of 1,483 protein entities, 1,942 of 7,013 metabolites and 2,322 of 12,659
  reactions.
- **A reach condition only bites with a bound on steps.** Within three steps the definitions separate, 31.5% for
  the narrow one against 62.3% for any compartment transition. A bound is a number someone has to choose, and
  no row or source gives one.
- **Containment depends on the definition and on module size more than on anything a module does.** Under the
  narrow definition a random group of 20 holds a boundary node 7% of the time and a group of 500 does 54% of the
  time; under any compartment transition the same groups do 42% and 93%. So a strict "contain" would pass large
  modules and fail small ones largely by size, and the count on grown modules of stage 2 means something only
  beside these rates at the same size.
- **None of this is about grown modules.** Growth follows profile similarity, and whether similarity runs toward
  or away from boundary nodes is what stage 2 measures.

## 8. Dated addition, 29 December 2026: a definition by output state and an enforcement inside growth, proposed and not ruled

The owner, 29 December 2026 (15:19Z), after stage 1: "any suggestions for better definitions or enforcement?" What
follows is the session's answer (Fable 5.2). Nothing in it is ruled, and no part of it that concerns a grown module
is measured.

**Graph and inputs.** Release v0.5, `data/releases/v0.5/graph_full` and
`data/releases/v0.5/evidence_full/evidence_records.parquet`, measured 29 December 2026 by
`route_costs_and_output_states.py` in this record's folder, output `route_costs_and_output_states.json` with the
SHA-256 of the three inputs. The candidates and the random connected groups are those of section 7, drawn with the
same seed, so the group columns of the five earlier definitions repeat section 7's.

### 8.1 What a route costs to describe

A route follows the edges' direction and avoids every edge that touches a currency metabolite (9.173). At each node
it leaves it pays log2 of the number of distinct nodes that node points to, the bits that say which edge is taken.
Naming a candidate outright costs log2 38,900 = 15.25 bits, the cost 9.158 (10)'s floor sets a link's saving
against. The price is the session's construction and no row rules it.

| definition | nodes marked | candidates with a route | route bits, quartiles | cheaper than naming | group of 5 | of 20 | of 100 | of 500 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| any compartment transition | 5,109 | 78.12% | 1.0 / 3.9 / 8.1 | 78.06% | 99.5% | 100% | 100% | 100% |
| plasma-membrane crossing | 3,333 | 75.81% | 2.0 / 5.5 / 9.0 | 75.74% | 98.75% | 100% | 100% | 100% |
| narrow relation types | 518 | 67.43% | 7.8 / 10.6 / 12.4 | 63.32% | 94.25% | 99.75% | 100% | 100% |
| ligand crossing, any protein | 1,074 | 67.69% | 6.5 / 9.4 / 11.5 | 65.56% | 95.25% | 99.75% | 100% | 100% |
| ligand crossing, typed receptor | 807 | 67.63% | 6.9 / 9.9 / 11.9 | 64.45% | 94.75% | 99.75% | 100% | 100% |
| output states, typed receptor | 56 | 67.45% | 8.9 / 11.2 / 13.1 | 61.33% | 94.25% | 99.5% | 100% | 100% |
| output states, any protein | 107 | 67.47% | 7.1 / 10.0 / 12.3 | 64.83% | 94.75% | 99.75% | 100% | 100% |

"Cheaper than naming" is the share of single candidates whose cheapest route costs under 15.25 bits. The group
columns are the share of random connected groups of that size with at least one member whose route does. The shares
are written to the two decimals the output holds, so that none is rounded twice.

**Reading.** The second of section 4's ways, a price on the route, does not discriminate either. With 56 boundary
nodes, 99.5% of random connected groups of 20 candidates have a member whose route is cheaper than naming a node,
and the cheapest member's route has a median of 6.5 bits at 20 nodes and 3.0 at 100. Adjacency (section 7), reach
(section 7) and route price all pass a module by its size and not by what it does: the graph is small-world, so
any test on the wiring alone measures how many nodes a module has. The session's conclusion is that the requirement
has to be put on what a module and a boundary node do across perturbations, and not on the wiring between them.

### 8.2 The definition proposed: an output state

A boundary node is a state another cell can read: the membrane potential, and the extracellular pool of a
signalling species. The earlier definitions mark the reaction that fills or empties the pool; this one marks the
pool.

Typed from the graph's own edges, as the pools with a `binds`, `activates` or `inhibits` edge into a protein the
relations type as a receptor, it is `VM_c` and 55 extracellular metabolites, 56 nodes (107 when any protein
counts), of which 48 are growth candidates.

| | candidates marked | group of 5 | of 20 | of 100 | of 500 |
| --- | --- | --- | --- | --- | --- |
| output states, typed receptor | 0.12% | 1.75% | 1.75% | 6.75% | 31.75% |
| output states, any protein | 0.23% | 2.5% | 3.25% | 10.25% | 41.5% |

The columns are those of section 7's table: the share of random connected groups holding at least one marked node.

What it gains over the definitions of section 1:

- **No direction to choose.** Release, reuptake and degradation all act on the pool, so the question of which
  crossings count (section 2) does not arise.
- **Generic transport is out, and ion flux is carried by the membrane potential.** Of the 509 ion-flux reactions the
  narrow definition marks, 58 have a `driving_force` edge into `VM_c` and 454 have a `changes_ion_pool` edge into a
  neuronal Na+, K+ or Cl- pool that has one, 508 of the 509 in all, four having both. The one left transports Ca2+
  from the cytosol to the extracellular compartment.
- **It is not confined to the eight transmitters with a release reaction.** All eight pools are among the 55, beside
  adenosine, the purines, the endocannabinoids, the prostaglandins and others.
- **Containing one by chance is rare in a small group**: 1.75% at 20 nodes against 7% to 42% for the earlier
  definitions, and 32% at 500 against 54% to 93%. What size a grown module has on this graph is not known.

What is wrong with it as typed from the graph, each a reason the list would be sourced and not typed:

- **The typing takes any ligand edge.** The 55 hold paclitaxel, a medication and not an endogenous signal, and
  species such as tryptophan, putrescine and methylglyoxal, whose standing as signals between cells a source would
  have to settle. The session has not checked any of them.
- **Peptide signals have no pool.** Of the 184 receptors that are the source of a G protein coupling edge, 80 have
  an extracellular metabolite ligand and 104 do not, the orexin, opioid, CRH, neuropeptide Y, melanocortin,
  cholecystokinin, galanin and chemokine receptors among them; 101 of the 104 have a ligand edge from a protein
  node. A protein node carries no compartment (9.179, open), so a secreted peptide has no extracellular state to
  mark. **This is where reason 3 of section 3 bites**: a module acting through a peptide system cannot pass under
  this definition, for a gap in the graph and not for anything about the module.
- **Nuclear-receptor ligands are missed** where the receptor is not typed, cortisol among them (section 1).
- **Five of the pools are currency metabolites** (extracellular ATP, ADP, AMP, UTP and UDP), so a route under 9.173
  cannot end at them, and 8.3's rule as written would never admit a purinergic pool.
- **A pool is input and output at once** while the graph holds one generic neuron. Which cell writes a pool and
  which reads it needs the cell classes and 37n's projections, which are not built.

**Sourcing.** GtoPdb's REST service returns the natural ligands of a target: `services/targets/215/naturalLigands`
answered dopamine (ligand 940, type Metabolite) for the D2 receptor and `services/targets/323/naturalLigands`
answered ADP and ATP for the P2Y1 receptor, both read 29 December 2026 over the keyed route CLAUDE.md permits. A
list built from it is manual curation and takes a second independent source for each row, which a Fable pass would
choose and read; none has been read. Peptide ligands would come from the same service, and marking them needs a
node to mark, which is 9.179's question and is decided on its own.

**Observed beside this, not diagnosed.** The three files `scripts/fetch_raw_sources.sh` fetches from GtoPdb
(`/DATA/interactions.csv`, `/DATA/ligands.csv`, `/DATA/ligand_id_mapping.csv`) each answered HTTP 404 from this
container on 29 December 2026, twice some minutes apart, while the REST service answered 200. Whether the provider
moved the files or the container's route to that path differs is not known; the page that lists the downloads
answers 302 to the login, which is a refusal.

### 8.3 The enforcement proposed: growth admits a boundary node across a route

Growth as 9.158 rules it, with one extension. (9) takes "the most similar connected node". For a boundary node
alone, connected is widened: a boundary node is a candidate for a module when any member has a directed,
currency-free route to it, and it joins on the same test as any other candidate, the floor of (10) against the
module's centroid, with (8)'s absolute similarity. A module contains a boundary node exactly when growth admitted
one. A module that admitted none reads zero, as (3) makes a module reached at no member read zero, or is reported
and left to read, which is the milder form and the owner's to choose.

Against the owner's leanings and the ruled items:

- **"Contain" stays strict**, and a boundary node in another module still counts, since (9) allows overlap.
- **The floor of (10) is not broken**, which the fourth way of section 4 did. Naming one boundary node among 56
  would cost 5.8 bits and not 15.25, which would put its floor at |s| >= 0.418 where a member's is 0.629 (n = 42);
  the proposal keeps the member's floor, the stricter of the two.
- **No learned parameter and no new number.**
- **No gradient is needed**, because it runs inside growth. This is the session's answer to reason 1 of section 3.
- **It changes (9)** for the boundary nodes, whose word is "connected", and so it changes what the random connected
  groups of (21)'s null have to draw.
- **Zeroing a module is a pruning step**, and 9.161 (h) dropped pruning after it "cost test AUROC" and "lost planted
  modules". That finding is about another filter; the cost of this one is stage 3's to measure.
- **The route condition filters little.** About two thirds of single candidates have a route (8.1), so nearly every
  module has nearly every boundary node as a candidate and the test rests on the floor. The route is kept because
  co-response with no path from the module to the boundary node cannot be the module acting on it.
- **Once admitted, a boundary node's neighbours become candidates.** The module can then grow around the pool. Whether
  that is the release machinery joining its mechanism or a hub pulling modules together is not known.

**Its weakness.** It is correlational. A module and a pool can respond together because one perturbation reaches
both. 9.161 (g) removes principal components of the profiles while their columns are correlated, which takes out
a factor shared by many nodes and does not take out one shared by a module and a pool alone.

**The version closer to physiology.** Drive the module's own signed pattern through the encoder and read what
arrives at the boundary nodes: one solve per module per epoch. That is the causal statement inside the model, and it
does not depend on which perturbations the labels happen to cover. It needs a threshold for how much arrival
counts. A threshold can be calibrated as (21) calibrates the stopping rule, against the arrival from random
connected groups of the same size, which leaves a margin to set as (21) left one.

**Which of the two, and the justification CLAUDE.md asks for.** "The version closest to physiology is used", so the
driven version is the rule unless a reason against it is stated. The reasons for the co-response rule are that it
reuses a ruled floor where the driven version needs a margin, and that it costs no solve. Both are reasons of
number and compute. The session's first reply to the owner that day said the driven version "needs a threshold
nobody has a source for" and proposed it as a check on the simple rule; that understated it, since the null
removes most of the objection. The choice is the owner's.

**Not measured.** Whether either version discriminates. Both need response profiles or the encoder on the graph,
and the count on grown modules is stage 2. One thing can be measured without profiles or labels: the arrival at the
boundary nodes from random connected groups, driven through the encoder on release v0.5. If it barely varies
between groups of one size, the driven version is as empty as reach is.
