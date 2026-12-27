# The growth candidate set measured on the v0.5 graph, 27 December 2026

The first of the growth wiring's numbers taken on this project's own graph rather than a planted world. It settles
one design question by measurement, quantifies another, and shows a registered rule to be doing almost nothing.

**The graph this was taken on**, as the standing rule requires: the v0.5 release's `graph_full`, 49,652 nodes and
274,506 edges, with the 2,805 perturbations of `evidence_full/evidence_records.parquet`. Measured 27 December 2026
by `experiments/measure_growth_candidates.py`. It is **not** a measurement of a fresh v5 build.

## 1. Why this could be measured at all, against what the question sheet said

`docs/drafts/growth_wiring_questions_2026-12-26.md` closed by saying that every number about growth on this graph is
unmeasurable here, because `data/processed` does not exist in this container. That was too strong, and the owner said
so. `data/raw` was present with HGNC and the saved pages; what was missing could be fetched from the addresses
`scripts/fetch_raw_sources.sh` pins, and a builder can be pointed at the release's `graph_full` in place of
`data/processed/graph_full`. The reach counts below need the graph and the perturbation seeds and nothing else - no
trained model, no label selection - so they were always in reach. The numbers that genuinely still wait on a fitted
run are the ones that need response profiles: the module count, their sizes, the churn between epochs and R_0.

## 2. The gap this fills

`module_growth.candidate_mask` takes a `reaching_perturbation_count` and **nothing in the repository supplied one**.
Growth could be called on the real graph only with the reach rule switched off, by passing `None`. Decision 9.150's
rule - "a node fewer than two training perturbations reach is never a member" - was therefore registered, bound to the
code by a test, and unenforceable in a real run. `experiments/measure_growth_candidates.py` computes the counts from
the repository's own forward cone, `forward_cone_divisor.forward_reachable_nodes`, so the rule can now be applied.

## 3. What reach means, settled by the code and then by measurement

The primitive's own default is closure: its docstring says `maximum_steps=None` walks to the end "because the fixed
point is the limit of that walk". The worry was that closure on a graph with a giant forward component would reach
everything and make the rule empty, while a hop-bounded reading would not. **Measured both ways, the choice barely
matters.**

| | cone closure | bounded to 8 hops |
|---|---|---|
| median cone size | 38,910 | 37,225 |
| largest cone | 38,926 | 38,416 |
| smallest cone | 2 | 2 |
| nodes reached by at least one perturbation | 40,175 | 40,048 |
| nodes reached by at least two (9.150's rule) | 38,988 | 38,812 |
| nodes reached by none | 9,477 | 9,604 |
| **candidates after both rules** | **38,900** | **38,724** |

The two candidate sets differ by 176 nodes, 0.45 percent. Eight hops is the encoder's propagation depth, the value
`measure_drug_entry_nodes.py` already uses for this purpose. So no ruling is needed on which reading of "reach" the
growth rule takes: on this graph they are the same set to within half a percent, and the code's own default stands.

## 4. The reach rule of 9.150 is doing almost nothing

This is the finding worth the owner's attention. Of the 40,175 nodes any perturbation reaches, the threshold of two
removes **1,187**, which is 2.95 percent; exactly 42 nodes sit at the threshold itself. The median node is reached by
**2,585 of the 2,805 perturbations**. What removes nodes from candidacy is not the threshold but never being reached
at all, which is 9,477 nodes, and the compound and allele exclusion, which is 260.

The cause is in the cone sizes above: almost every perturbation's cone is the same giant component of about 38,900
nodes, so a node is typically reached by nearly every perturbation or by none. The rule as registered therefore
separates almost nothing, and raising its threshold would not change that much either - the distribution has no mass
between 42 nodes at two and a median of 2,585.

Nothing here is a proposal to change 9.150. The rule may be wanted precisely as a guard against the degenerate case
rather than as a filter that bites, and that reading is the owner's to give. What this record establishes is that on
the v0.5 graph it is not currently acting as a filter.

## 5. What this says about question 4 of the wiring sheet

Question 4 asks what a profile column is when the response has channels, and notes that 9.158 (10)'s floor,
`1 - N^(-2/n)`, reads n directly. With the measured N of 38,900 the floor is:

| profile columns n | floor on s^2 | floor on \|s\| |
|---|---|---|
| 42, one column per symptom | 0.3955 | 0.629 |
| 84, two channels | 0.2225 | 0.472 |
| 168, the encoder's four channels | 0.1182 | 0.344 |

So the channel reduction the question leaves open moves the similarity a candidate must clear from 0.63 to 0.34.
That is the numerical content of the question: not a detail of bookkeeping but a near halving of the bar, and so a
different module shape. The floor is computed from N alone, so these numbers hold for either reading of reach.

## 6. What is not settled

The eight other questions of the wiring sheet stand as they were, the matching across epochs included, and nothing
here touches them. The module count, the module sizes, the churn between epochs and R_0 still need a fitted run,
which this container cannot do: the profiles growth reads come from the encoder's settled response, and no trained
model exists here.

**One limit on reading the counts.** They are taken over every perturbation the evidence records carry, not the
training slice alone, so they are an upper bound on the training reach that 9.150 names. On this graph the bound is
tight, the cones being nearly identical, but on another graph or another slice it need not be, and the script says so
in its own docstring.
