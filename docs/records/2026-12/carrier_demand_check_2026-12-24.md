# A check on Fable of the carrier-demand context put to the owner on 24 December 2026

Run in session on Fable on 24 December 2026, at the owner's request ("Can you please check with fable?"), on what a
session on another model had told them that day about decision 9.65, the registered rule
`stoichiometric_demand_yield_relations` and finding 10 of
`docs/drafts/code_review_findings_for_the_owner_2026-11-28.md`. No source outside the repository was read. Every count
is on release v0.5 of 15 December 2026 (`data/releases/v0.5/graph_full` with `evidence_full`), taken on 24 December
2026 at commit `2628e1df` through `load_experiment_data` and `cofactor_edge_mask` with the arguments
`experiments/run_main_model.py` passes them (carrier rule `all`).

## What holds

- `coproduct_of` and `cosubstrate_of` are relations of the encoder and not of the graph. `expanded_adjacency_entries`
  moves each carrier edge from `substrate_of` or `product_of` to them, and carrier relations are on by default for
  the linear-response encoder (`resolve_registered_defaults` sets `cofactor_relations` for it).
- `set_bottleneck_edge_demand_from_edges` keys the stated coefficients by the graph's relation and the bottleneck
  entries by the encoder's, so no carrier entry finds its coefficient and each keeps demand 1. The finding's toy,
  run again on this commit, gives the carrier edge stating 2 a demand of 1.0 and the main substrate stating 3 a
  demand of 3.0.
- The count: 1,928 carrier edges, the same through the trainer's own loader as from the release tables. Consumer
  side, 954 edges, 466 stating a coefficient above 1; yield side, 974 edges, 458 above 1; largest 533 on both.

## What the count is made of

Of the 466 consumer-side coefficients above 1, **430 are aminoacyl-tRNA species** entering the 23 reactions of
Human-GEM's "Protein assembly" subsystem, where the coefficient is the number of residues of that amino acid in the
protein (533 leucyl-tRNA(leu), 392 seryl-tRNA(ser), 357 lysyl-tRNA(lys) in apolipoprotein B). The other **36** are
cofactor stoichiometry of 2 to 4: superoxide, PAPS, cytochromes c and b5, ferredoxins, ascorbate, dCDP and dADP. By
size the 466 are 41 at 2, 28 at 3, 29 at 4, 101 from 5 to 10, 236 from 11 to 100 and 31 above 100.

They enter 58 reactions. As built, the least demand on any route into each of the 58 is 1. Were carrier consumer
edges given their stated coefficient, it would stay 1 for 51 and become 2 to 10 for 7. That is the best case over
seeds: a seed whose only route into a reaction is the carrier edge would be divided by the edge's whole coefficient.
The perturbations placed that way are those seeded on a catalyst of a reaction producing one of these carriers, or
on its gene: **41 of the 2,493 perturbations** in the evidence, every one with a positive label, 91 positive pairs,
the aminoacyl-tRNA synthetases among them (AARS1, CARS1, DARS1, HARS1, IARS1, KARS1, MARS1).

Not measured: the bottleneck of any node under either setting, and any prediction. Both need the bottleneck pass run
twice on the graph.

For comparison, the main-substrate side, which is charged as built: 28,010 edges, 1,224 above 1 (878 from 2 to 4,
187 from 5 to 10, 33 from 11 to 100, 126 above 100). The reactions with a main-substrate coefficient above 10 are
Protein degradation (70 edges), Protein assembly (46) and Pool reactions (22), and the largest are 13,684 of water
and 13,683 of ATP in apolipoprotein B's assembly and 10,385 of the TAG-VLDL pool in VLDL formation. So the built
reading already divides by the coefficients of lumped reactions wherever the source is a main substrate.

The two graph counts of item 32b's erratum split the same way. Of the 2,425 `product_of` edges above 1, 458 are
carrier edges that already sat at demand 1 through the key mismatch, so the erratum changed the demand of the other
1,967. Of the 1,690 `substrate_of` edges above 1, 1,224 are charged and 466 are the carrier edges above.

## What was wrong in what the owner was told, and in what was pushed

1. **The registered rule's `means` and the comment over `RELATIONS_WHOSE_STATED_COEFFICIENT_IS_A_YIELD` state that
   `cosubstrate_of` is charged** ("the consumer side `substrate_of` and `cosubstrate_of` included"). As built it is
   not. The same `means` says "An empty list charges every stated coefficient, which is what every run before 24
   December 2026 did", and no run with carrier relations charged a carrier's coefficient. Both sentences went to
   `main` in `04a61110`, whose message repeats the error ("cosubstrate_of is a consumer that carries no edges in
   v0.5"). Owed: both texts corrected to the built fact, which does not wait on any ruling.
2. **"The consumer side, where item 20 says it should be charged"** claimed more than the registration says. Item 20
   registers the demand of "a step consuming two copies of its source" and item 32b names the derived relations as
   the exception; neither names carriers, which is what finding 10 itself reports.
3. **"Your ruling did not cover it"**, said of `coproduct_of`, misread the ruling. Its words are "demand 1 on every
   `product_of` edge", the graph's relation, and the 974 carrier product edges are `product_of` edges in the graph.
   On that reading the yield side is already ruled for carriers, and what is missing is in the code: those entries
   keep demand 1 through the key mismatch and not through the rule, so a repair of the mismatch would charge 458
   yields. This is a reading of the owner's ruling and is put to them before anything is changed.
4. The count of 466 was given without what it is made of. It is an upper bound on the entries a ruling would touch,
   and nine tenths of it is one subsystem.

## The two things for the owner

- **The yield side**: whether `coproduct_of` joins `stoichiometric_demand_yield_relations` as the completion of
  9.65, on the reading in point 3. It changes no number today.
- **The consumer side, finding 10**: whether a carrier's consumer edge takes its stated coefficient. The recycled-pool
  argument in the encoder's docstring was made for dropping the depletion edge, which is about what a consumer does
  to the pool, and a demand is about how many copies one turnover needs, so the argument does not by itself settle
  the demand. For the 36 cofactor edges the demand reads as it does for any substrate. For the 430 tRNA edges it
  divides by a residue count, which the rule's ground (the owner's two acetylcholine molecules) did not have in
  view, but the built reading already does the same to the main substrates of the same lumped reactions, so keeping
  carriers at 1 on that ground alone would treat one reaction's substrates in two ways. That last sentence is
  reasoning from the registration's own texts and the counts above, not from a source.

## Added 24 December 2026: the bottleneck under both settings, and the ruling

The owner asked for the measurement before ruling ("Sure. Why not?"). It was run the same day on release v0.5 with the
code at `93a6f130`, through `experiments/run_main_model.build_models` and the tested model's registered flags, over
all 2,493 perturbations. The script and its summary are beside this record, in `carrier_demand_check_2026-12-24/`.
Two inputs differ from the registered run and neither enters the bottleneck of the class measured: the node
descriptor table, which was not on the disk, and extracellular coupling, which pools every class but `all_cells`. The
one class is `all_cells`, weight 1 at every node, which is a class of the real weight table; the other classes'
weights were not on the disk.

| | |
|---|---|
| perturbations reaching a carrier consumer edge that states a coefficient above 1 | 2,283 of 2,493 (2,022 genes and all 261 compounds) |
| perturbations with a changed bottleneck | the same 2,283 |
| nodes reached by such a perturbation, median | 40,688 of 49,652 |
| nodes whose bottleneck changes | the same 29 for each (27 for three): 9 protein pools and 20 reactions |
| largest reduction | 7-fold; 47,943 changed pairs between a tenth and a half, 18,258 between a half and one, none below a tenth |
| the 20 reactions by subsystem | Protein assembly 7, Transport reactions 6, Protein degradation 3, Exchange/demand reactions 2, Nicotinate and nicotinamide metabolism 1, Folate metabolism 1 |
| the 210 unchanged perturbations | genes reaching a median of 2 nodes |

This withdraws two statements of the section "What the count is made of". The perturbations a ruling touches are
2,283 and not the 41 seeded on a carrier's producer, because nearly every perturbation reaches nearly every node. And
no route is divided by a carrier's whole coefficient, because the bottleneck takes the widest route and one with a
smaller demand exists into each of those reactions. Still not measured: the other classes and any prediction.

**Ruled by the owner on 24 December 2026**: asked "do you rule that carriers take their stated demand, so that I
build the change?", "Yes". It is decision 9.189 of `docs/open_decisions.md`, built the same day: the setter keys a
carrier edge's coefficient by the relation its edge has in the stack, and `coproduct_of` joins the registered rule
`stoichiometric_demand_yield_relations`. Point 1 of "What was wrong" is corrected in that commit, and the reading of
point 3 is the one built. After the change the script's assertion that no carrier entry is charged as built no longer
holds; the script is kept as the measurement was run.
