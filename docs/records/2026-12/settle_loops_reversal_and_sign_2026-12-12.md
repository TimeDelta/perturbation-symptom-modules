<!-- A record: corrected by a dated addition, not by an edit. -->

# Loops, rates, reversal and state-dependent sign: four questions of the as-decided settle-point analysis

**Pass SETTLE-LOOPS (queue item 11), 12 December 2026.** Research, run on Fable 5.2 (`claude-fable-5-2`), as
`CLAUDE.md` ("Models") asks. Nothing here is ruled, registered or built; it proposes options for the owner.

**Additions of 12 December 2026, after the checks.** A mechanical check (Opus;
`settle_loops_reversal_and_sign_2026-12-12.mech.md`) and a substance check (Fable;
`settle_loops_reversal_and_sign_2026-12-12.check.md`) found five blocking faults in this record. They are corrected by
the paragraphs headed "Addition, 12 December 2026", each placed beside the text it corrects, written by a third pass on
Fable 5.2 (`claude-fable-5-2`) whose log is `settle_loops_reversal_and_sign_2026-12-12.fix.progress.md`. The original
text is kept as it was written; **where an addition and the original disagree, the addition holds**. Sections with
an addition: 0, 3.1, 3.2, 3.5, 4.2, 4.3 (c) and (e), 4.4, 5.4, 5.6, 6.2, 6.3, 6.4, 6.5, 7, 8 and 9. The checks'
non-blocking findings (ten each) are not applied here.

**What it answers.** Questions 2, 21, 6 and 5 of section 4 ("Needs a Fable pass") of
`docs/records/2026-12/settle_point_as_decided_2026-12-08.md`, in that order:

- **Q2**, complete losses in loops (departure A1): which knocked-out reactions sit in reaction-substrate loops, and
  those loops' gains;
- **Q21**, rates (departures C1 to C3): relative response rates and loop gains, and which systems are bistable or
  oscillate at the labels' exposures;
- **Q6**, reversal (departure A3): which reversible reactions reverse their net flux under the study's perturbations;
- **Q5**, sign changes with state (departure A2): whether any steady-state dependence in the graph changes sign with
  the state.

**The graph this is about.** No v5 graph exists on this machine (`data/processed` is empty). Where a question asks
what the graph holds, this record reads the code of this worktree (`fable-queue-1212` at `551e61aa`), read only, and
the pinned Human-GEM v2.1.1 files, read only, and says so at each number. Two things about that pin:

- on this worktree and on `origin/main` (`7b93828f`) `scripts/fetch_raw_sources.sh` still pins the tag v2.0.1 (line
  127); the v2.1.1 pin, with five SHA-256, is on the held local branch `humangem-v211-ready`;
- the files read are the copy at `data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/` of the main
  checkout, whose five files match that branch's pinned SHA-256 (checked on 12 December 2026; `Human-GEM.xml` is
  `dc0efd8009a8b680bde7040440f2e3592027dd118833445092ebd8d7bc425ddf`).

Every count below is therefore a count **on Human-GEM v2.1.1 alone**, read the way
`build_physiology_graph.build_metabolic_layer` reads it (cobra 0.32.1, nominal direction, the reversibility flag),
without `configs/human_gem_corrections.csv` and without the Reactome, signalling, transcription or neuronal layers.
It is not a measurement on a v5 graph. Numbers from release v0.4 are history and are marked so each time
(`CLAUDE.md`, "A measurement carries the graph it was taken on").

**Three kinds of statement**, kept apart throughout:

- **measured**: a result a source read reports, quoted with where it was read, or a count made here on a named
  file;
- **derived here**: mathematics written out in this record and checked numerically by
  `settle_loops_reversal_and_sign_2026-12-12/derivation_checks.py` (checks K1 to K8, output beside it); its numbers
  are test values, not physiology;
- **not settled**: what no source read settles.

**Words.** "Compound", "medication" or "treatment" is written where the repository's file names and code use
another word; a file or symbol is named as it is.

**Files beside this record** (`docs/records/2026-12/settle_loops_reversal_and_sign_2026-12-12/`): `load_gem.py`,
`loops.py`, `loops_output.txt`, `show_genes.py`, `genes_transport.txt`, `genes_enzymes.txt`, `label_genes.py`,
`label_genes_output.txt`, `derivation_checks.py`, `derivation_checks_output.txt`. The progress log is
`settle_loops_reversal_and_sign_2026-12-12.progress.md`. Third-party pages are saved, each with its address, time
and SHA-256, in the pass folder outside every worktree:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-LOOPS_pages/`.
Section 8 lists every work relied on with its identifiers and the copy read, for the Opus steps (`docs/references.bib`
entries and licences), which this pass does not do.

## 0. The answers in brief

| Question | What physiology says | The departure it cites | Options (section 6) |
| --- | --- | --- | --- |
| Q2, complete losses in loops | Nearly every catalysed reaction sits in a loop with its own substrate. The loop's attenuation is a real quantity, the enzyme's flux control coefficient, and for a partial loss it is the physiology to first order. For a complete loss of a reaction's only catalyst the flux is zero whatever the loop does. | **A1's instance is confirmed for complete losses, sized, and narrowed.** The gap is 1 - C, C the control coefficient: near 0 for a minor consumer of its substrate, near 1 for a sole consumer or a near-equilibrium step. For partial losses the loop is not an error; only its curvature is missing. | a clamp for a complete loss; the product law at reaction nodes (9.168); or disclose |
| Q21, rates | Rates in one loop differ by two to four orders of magnitude (mRNA hours, brain proteins days, signalling seconds to minutes). The body's known oscillators in the graph's scope are the circadian clock and the pituitary-adrenal loop, with stimulus-driven ones (NF-kB, p53, calcium). No source read shows a biochemical switch thrown by a study medication at therapeutic exposure. | **C1 is narrowed.** Rates can change a verdict only through an oscillatory instability, which needs a negative loop of three or more nodes with a loop gain above sec(pi/n)^n; folds, the middle state of a switch and every two-node loop are judged the same at any rates. Equal rates are the most oscillation-prone assignment for a ring. **C2 stands** (which state a jump lands in). **C3 is re-aimed**: for clock-gene labels the physiology is a change of period or phase, which neither a settle point nor a midrange holds. | measure the at-risk loops on v5 first; rates by relation type in the stability test only; or keep equal rates with the narrowed disclosure |
| Q6, reversal | A net flux changes sign only in near-equilibrium steps and carriers. The cases that bear on the labels are transporters (the monoamine carriers, already built as separate efflux reactions under 9.127; the GABA transporter, which 9.127 does not cover and Human-GEM flags irreversible) and near-equilibrium enzymes whose resting direction differs between cell classes or compartments (lactate dehydrogenase, creatine kinase). Far-from-equilibrium steps do not reverse at any exposure. | **A3 is confirmed as physiology and narrowed** to those classes. Where a reversal is built as a second one-way reaction the floor costs nothing; the binding limits are Human-GEM's irreversibility flags and its one nominal direction per reaction, not the floor. | paired one-way reactions for named cases; correct the GABA transporter's flag; exempt reversible reaction nodes from the floor; resting directions from a flux source (4.10's open item) |
| Q5, sign changes with state | Yes, in at least four places the graph holds: a partial agonist against endogenous tone; a conductance's pull on the membrane potential (chloride sits 11.3 mV from rest on the registered constants); a near-equilibrium transporter's net direction; substrate inhibition (tyrosine at tyrosine hydroxylase). | **A2 is confirmed and narrowed.** One edge cannot change sign, but two opposing saturating edges between the same nodes can give a net dependence that does (derived, K7), so substrate inhibition is representable once the inhibiting edge and its constant are in the graph. The other three are signs set by a state on a single edge and need an operator specified by type. | shared-site operator at receptors; the conductance law at `VM_c` (9.168, 9.170); an inhibiting edge where a source names it; or disclose |

**Addition, 12 December 2026: four cells of the table above are corrected.** The reasons are in the additions to
sections 3.1, 3.2, 4.2, 4.3 (c) and 5.4.

- **Q21, "The departure it cites".** Read instead: **C1 is narrowed less than first written.** What holds on any
  graph: rates cannot move a fold, the middle state of a switch, or the parity of the number of unstable directions.
  What holds only for a loop that shares no node with another loop: a two-node negative loop is stable at any gain
  and rates, a positive ring is unstable exactly above gain 1, and a negative ring of n nodes loses stability above
  sec(pi/n)^n, with equal rates its most oscillation-prone assignment. The graph's loops share nodes, so the last
  three do not carry to it, and in generic three-node test systems an equal-rate test more often misses an
  instability than over-calls one. C2 and C3 as written.
- **Q21, "Options".** Read "measure the spectrum on v5's strongly connected components first", not a measurement
  loop by loop.
- **Q6, "What physiology says".** The last sentence ("Far-from-equilibrium steps do not reverse at any exposure") is
  withdrawn as worded. Read instead: under medications at therapeutic exposure, no pool change sourced here reverses
  a step more than a few kJ/mol from equilibrium; under complete gene losses the size of the pool changes was not
  sourced, so it is not settled; and the free energies come from three cultured cell systems, none of them brain.
  For the GABA transporter, the carriers the sources name are in the addition to 4.3 (c): they are not GAT-1 alone.
- **Q5, "The departure it cites".** "once the inhibiting edge and its constant are in the graph": the inhibiting
  edge for tyrosine at tyrosine hydroxylase is already in the repository's BRENDA table, onto the enzyme's protein
  node. What is missing is its constant, and a ruling on how an edge onto the enzyme combines with the
  `substrate_of` edge onto the reaction (5.4, addition).

Two findings on the way that are not answers to the four questions are in section 7 (cytosolic tryptophan at the
currency rule's cutoff; a fixed sign of +0.5 for partial agonists).

## 1. What was read

**The analysis and its sources.** `settle_point_as_decided_2026-12-08.md` sections 0, 1a (A1 to A6), 1c (C1 to C7), 2,
4 and 5; `settle_point_as_decided_2026-12-08_departures.md` D2, D7, D8, D12, D13, D14;
`settle_point_as_decided_2026-12-08_open_choices.md` C4 and C13. That analysis was written on Opus and asserts no
physiology; this record is the Fable pass its section 4 asks for, for these four questions only.

**Decisions and registration.** `docs/open_decisions.md` rows 9.81, 9.118, 9.127, 9.157, 9.167, 9.168, 9.170, and
9.112 for what it rules on conductance edges; the closed row 4.10. `docs/preregistration.md` item 27
(`product_opposes`), amendment item 37f, and item 40 (4) to (6).

**Code, read only.** `mechanistic_pathway_learning/models/linear_response_encoder.py` (header and
`expanded_adjacency_entries`), `mechanistic_pathway_learning/graph/build_physiology_graph.py`
(`build_metabolic_layer`), `tag_currency_metabolites.py`, `cofactor_edges.py`, `membrane_potential.py` (header),
`mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py` (`ACTION_TYPE_SIGN`).

**How the encoder builds the loops this record counts** (`expanded_adjacency_entries`):

- every `substrate_of` edge (metabolite to reaction, +1) that is not a carrier edge gets a derived
  `depletes_substrate` edge (reaction to metabolite, -1): a two-node negative loop, the reaction-substrate loop;
- every `product_of` edge of a reaction flagged reversible gets a derived `product_opposes` edge (product to
  reaction, -1): a second two-node negative loop, the reaction-product loop;
- a currency metabolite's outgoing edges are dropped, so no loop runs through one.

**Earlier records of the repository on these subjects, and their standing.**
`docs/nonlinearity_inventory.md` (cases 2 and 8 bear on Q5 and Q21).
`docs/records/2026-10/relation_timescale_ordering_2026-10-26.md` (Fable; relation-level time bins; its own limits
are that seven sources were read through Consensus only and its relation counts are v4's).
`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md` holds a rate table, but the owner ruled on
27 October 2026 that the record is "not evidence", so nothing here rests on it and the rates quoted in section 3 were
read again from their sources.

**Literature.** 30 works are relied on, 24 from their abstracts and 6 from their full texts, listed in section 8. Routes: Europe PMC's REST service
through `experiments/read_public_page.py` at one request a second; where its full-text service answered 500 twice
(PMC2796343, PMC4912430, PMC6762542) and 502 (PMC1214416), the PubMed connector's full-text tool, a permitted route
(`CLAUDE.md`), was the second source tried, and it returned the first two; for PMC6762542 PubMed Central sends no
full text and the abstract was read. No request ended in an unanswered permission request, and no site refused.

## 2. Q2. Complete losses in loops (departure A1)

### 2.1 What the graph holds (counts on Human-GEM v2.1.1 alone; `loops.py`, `loops_output.txt`)

Measured here on the pinned file:

- 12,748 reactions, 8,374 metabolites, 2,870 genes. 7,746 reactions carry a gene rule: 3,360 name one gene, 584 a
  complex only ("and"), 3,673 isozymes ("or"), 129 both.
- Currency by the repository's rule applied to Human-GEM alone (the name list, and the 0.995 quantile of the number
  of reactions a metabolite takes part in, which is 143): 257 metabolite nodes under 49 names. Carrier edges under
  the default rule "all": 1,781 of 54,325 substrate and product edges.
- **7,395 of the 7,746 gene-ruled reactions have at least one main substrate** (not currency, not a carrier edge),
  so each sits in at least one reaction-substrate loop. They carry 9,092 such loops; all reactions together carry
  15,592. Of the 7,395, 3,774 are lost outright with one gene (one gene, or a complex only).
- The other 351 gene-ruled reactions have only currency or carrier substrates and sit in no such loop.
- **The spread the structure alone shows.** Per loop, the number of reactions that consume the same substrate node:
  minimum 1, quartiles 2, 3 and 13, 90th percentile 41, maximum 79. In 2,246 of the 9,092 loops the reaction is its
  substrate's only main consumer (1,276 of those on a reaction lost with one gene); in 1,931 the substrate has more
  than 20 consumers. In 1,293 loops the substrate has no main producer inside Human-GEM.

Named, with the ids the pinned file gives (all in at least one loop unless said):

| Gene | Reaction | What it is | Main substrate, with its consumer count |
| --- | --- | --- | --- |
| PAH | `MAR08539` | phenylalanine to tyrosine, one gene | phenylalanine[c], 36 |
| TH | `MAR06728`, `MAR08537` | tyrosine to L-dopa, one gene | tyrosine[c], 36 |
| TPH1 or TPH2 | `MAR02119`, `MAR04537` | tryptophan to 5-hydroxytryptophan, isozymes | none in this reproduction: cytosolic tryptophan `MAM03089c` falls on the currency cutoff (section 7.1) |
| DDC | `MAR06731`; `MAR04545` | L-dopa to dopamine; 5-hydroxytryptophan to serotonin | L-dopa[c], 5; 5-hydroxytryptophan[c], 3 |
| DBH | `MAR06741` | dopamine to noradrenaline, one gene | dopamine[c], 15 |
| GAD1 or GAD2 | `MAR04690` | glutamate to GABA, isozymes | glutamate[c], 33 |
| ABAT | `MAR04693` | GABA transaminase, one gene, flagged reversible | 4-aminobutyrate[m], **sole consumer** |
| ALDH5A1 | `MAR04285` | succinate semialdehyde to succinate, one gene | succinate semialdehyde[m], 4 |

History, and a label set, not a graph (`label_genes.py`): of the 1,513 genes perturbed in release v0.4's
`evidence_full`, 459 have a reaction in Human-GEM v2.1.1; 229 of them lose at least one reaction outright, 879
reactions in all, of which **836 sit in a reaction-substrate loop** (1,066 loops; 277 of them sole-consumer loops).
The v5 label set may differ.

So the structural half of Q2 has a short answer: **which knocked-out reactions sit in reaction-substrate loops?
Nearly all of them.** The loop is the rule, not a special case, because the encoder derives it for every main
substrate.

### 2.2 What physiology says about the loop's gain

**Measured, the principle.** The response of a flux to a change in one enzyme's amount is a property of the whole
pathway, not of the enzyme. Kacser and Burns 1981 (abstract): an enzyme's sensitivity coefficient is "the
fractional change in flux over the fractional change in enzyme activity"; "the sum of all such coefficients equals
unity"; and so "The effect of making a large change in enzyme activity therefore usually results in only a
negligible change in flux. A reduction to 50% activity in the heterozygote, a common feature for many mutants, is
therefore not expected to be detectable in the phenotype." This coefficient (the flux control coefficient, C below)
is exactly what the encoder's loop computes: the loop gives y_v = y_E / (1 + e d), so C = 1 / (1 + e d) (derived
here, K2), where e is the reaction's sensitivity to its substrate and d the substrate pool's sensitivity to the
reaction's flux.

**Measured, large changes.** Small and Kacser 1993 (abstracts of both papers; the full texts were not read) extend
this to "large (non-infinitesimal)" changes with a "deviation index" that has, "for an unbranched metabolic chain,
a direct relationship" to the control coefficient under "simplifying kinetic assumptions", and conclude that
"although metabolic systems are in principle non-linear, many behave, in practice, as quasi-linear systems".

**Derived here, the relationship itself (K1), since the formula was not read in their text.** For an unbranched
chain with linear kinetics the flux is J = A / sum_i (1 / (E_i p_i)), with A and p_i independent of the enzyme
amounts. Scaling one enzyme by r gives J_r / J_0 = 1 / (1 - C + C / r). In the encoder's units (x = r - 1 the
enzyme's fractional change, y the flux's):

    y = C x / (1 + (1 - C) x)

Checked on 200 random chains at five changes each (largest difference 2e-6, the size of the finite difference used
for C). Three consequences:

- at x = -1, y = -1 **whatever C is**: a complete loss stops the flux;
- at small x, y = C x: the encoder's linear loop is right to first order;
- this is the same function as decision 9.81's Michaelis-Menten edge map, f(x) = e x / (1 + (1 - e) x), with the
  control coefficient in the place of the elasticity. The map 9.167 puts on `substrate_of` edges would, put on the
  enzyme's edge with slope C, give the exact response of a linear chain. That is an observation about form, not a
  proposal to learn C.

| C | 50 per cent loss, exact | 50 per cent loss, linear loop | complete loss, exact | complete loss, linear loop |
| --- | --- | --- | --- | --- |
| 0.05 | -0.048 | -0.025 | -1 | -0.05 |
| 0.2 | -0.167 | -0.100 | -1 | -0.20 |
| 0.5525 (the analysis's e = d = 0.9) | -0.356 | -0.276 | -1 | -0.5525 |
| 0.917 (e = d = 0.3) | -0.478 | -0.459 | -1 | -0.917 |

**What sets e (the first half of the gain).**

- For an irreversible Michaelis-Menten step, e = K / (K + S0) (decision 9.81, note (2)). Measured, in three cultured
  systems none of which is brain: "metabolite concentration exceeding K_m_ for roughly two-thirds of sites in each
  case" (the underscores are the saved text's subscript marks) (Park et al. 2016, full text; E. coli, yeast and the mouse kidney line iBMK). So e is below 0.5 at about two
  thirds of substrate sites there.
- Brain exceptions that matter to the labels, measured: "the rates of synthesis of serotonin and catecholamines in
  the brain are sensitive to local substrate concentrations, particularly in the ranges normally found in vivo", and
  tyrosine hydroxylase is "the enzyme catalyzing the rate-limiting step in catecholamine synthesis" (Fernstrom and
  Fernstrom 2007, abstract). So at `MAR06728`, `MAR08537`, `MAR02119` and `MAR04537` e is not small and C is not
  small.
- For a reversible step near equilibrium e is far above 1: with rho the ratio of backward to forward flux,
  e = 1 / (1 - rho) (derived here, K5; 9.1 at the "roughly 10 to 9" ratio Park et al. quote for a drop of 0.3
  kJ/mol). Park et al.: "reactions very close to equilibrium, where changes in enzyme activities do not impact
  overall pathway flux". There C is near 0 and the gap at a complete loss is the largest.

**What sets d (the second half).** Derived here from mass balance (K3). At a pool with consumers i, flux shares
phi_i and elasticities e_i, and a supply whose own sensitivity to the pool is s >= 0, a loss at consumer k moves the
pool by y_S = phi_k / (sum_i phi_i e_i + s) per unit loss, to first order. So the loop gain of consumer k is

    e_k d_k = e_k phi_k / (sum over the other consumers of phi_i e_i + s)

It runs from near 0 (a minor consumer: phi_k small, C near 1, the additive input nearly exact even at a complete
loss) to unbounded (a sole consumer on a rigid supply: C = 0, the linear loop says the flux does not change at all,
and the exact answer at a complete loss is still -1). **The spread of the attenuation is therefore the whole
interval from 0 to 1, and it is set by flux shares**, reaction by reaction, as the analysis said.

**Not settled.** The flux shares phi_i themselves. No source read gives each consumer's share of each pool's
turnover in brain, and Human-GEM holds stoichiometry, not fluxes. The structural counts of 2.1 (sole consumer in a
quarter of loops, more than 20 consumers in a fifth) bound the spread but do not give it: a pool's 36 consumers
need not share its flux evenly. The same quantity is owed under Q8 of the analysis (shares of shared pools) and
under 9.167's plan (S0 and K per edge give e, not phi).

**Isozymes.** Measured here: 3,673 of the 7,746 gene rules are isozyme rules, so for them a one-gene loss is not a
complete loss of the reaction. The encoder reads isozymes as "partial redundancy (losing one of k catalysts removes
1/k of the input)" (its header). Whether the residual capacity is 1/k or something else depends on each isozyme's
expression in each cell class. Not examined here.

### 2.3 What it implies for A1

- **Confirmed** for a complete loss of a reaction's only catalyst: physiology gives -1 (K1; Kacser and Burns'
  null mutants are the limiting case of their own curve), the additive input gives -C.
- **Sized.** The error is 1 - C. On what was read it is small where the lost reaction is one of many consumers of
  an unsaturating substrate, and close to 1 for a sole consumer, for a near-equilibrium step, and for a saturated
  step downstream of a rigid supply. Structure alone puts a quarter of loops in the sole-consumer class.
- **Narrowed.** For a partial loss (a heterozygous allele, an inhibitor at partial occupancy) the loop's
  attenuation is not a departure: it is the control coefficient, and Kacser and Burns' account of recessivity is
  this attenuation. What the linear loop misses for a partial loss is curvature only: at C = 0.2 a 50 per cent loss
  is -0.167 exactly and -0.100 in the linear loop.
- **9.167 does not close it.** With a Michaelis-Menten map on the `substrate_of` edge and the enzyme's input still
  added, the reaction node at y_E = -1 is -1 + f(y_S), above -1 for any rise of the substrate (derived here; the
  analysis's refute R1 says the same). A product of the enzyme factor and the substrate factors, the first row of
  9.168's operator table, gives (1 + y_E)(1 + f(y_S)) - 1 = -1 exactly.
- **A second half the analysis did not separate.** After a complete loss the substrate pool has lost a sink. Where
  the lost reaction was its sole consumer, the pool has no steady state unless another sink exists outside the
  graph; in the graph's form it settles at a finite d. That is 9.167 (2)'s open question of which pools have every
  sink in the graph, and ABAT's `MAR04693` (sole consumer of mitochondrial GABA in Human-GEM) is a labelled case of
  it.

## 3. Q21. Rates (departures C1 to C3)

### 3.1 What decides whether rates matter at all (derived here, K4 and K8; one statement sourced)

The model's stability test reads the continuous-time system h' = D (Phi(h) - h) with every rate in D equal (item 40
(4); 9.153). Where a steady state lies does not depend on D. Three results say when its stability can:

1. **A two-node negative loop is stable at any gain and any rates.** For h1' = k1 (-d h2 - h1), h2' = k2 (e h1 - h2)
   the trace is negative and the determinant k1 k2 (1 + e d) positive. Checked on 2,000 random cases with gains up
   to 50 and rates over six decades: no positive real part. Sourced, for the nonlinear case: "oscillations are
   impossible in a two-component negative feedback loop" (Novak and Tyson 2008, full text). Every reaction-substrate
   and reaction-product loop of section 2 is such a loop: 15,592 and 4,961 of them on Human-GEM v2.1.1 alone.
2. **The parity of the number of unstable directions does not depend on the rates**, because det(D (J - I)) =
   det(D) det(J - I). So a fold (a real eigenvalue passing through zero) sits at the same input for any rates, and
   the middle state of a switch is unstable at any rates. A positive ring is unstable exactly above loop gain 1 at
   any rates (0 exceptions in 2,000 random rings). Rates can change a verdict only through a complex pair crossing
   the axis, an oscillatory instability: in 20,000 random three-node systems the equal-rate verdict differed from a
   random-rate verdict 701 times, and the parity changed in none.
3. **A negative ring of n nodes at equal rates loses stability above loop gain sec(pi/n)^n**: 8, 4, 2.885 and
   1.884 for 3, 4, 5 and 8 nodes. For three nodes at rates k1, k2, k3 the bound is
   (k1 + k2)(k2 + k3)(k3 + k1) / (k1 k2 k3): 8 at equal rates, 24.2 at 1, 1, 10 (the analysis's number), 122 at
   1, 10, 100, and about 10,400 at 1, 27, 10,000. Equal rates give the smallest bound a ring can have, so for a
   ring **the registered test errs towards calling an oscillation that the body's unequal rates would damp**; the
   opposite error (the analysis's refute R7) needs a structure that is not a single ring.

So C1 applies to one class of object only: a steady state whose loss of stability is oscillatory, which needs a
negative feedback loop through three or more nodes (or a negative loop wrapped around a positive one) with a loop
gain above a threshold that starts at 8 for three nodes. Novak and Tyson give the same class from the biology side:
oscillators are "a negative feedback loop with at least three components, and a combination of short positive and
negative feedback loops", and need "negative feedback, time delay, sufficient 'nonlinearity' of the reaction
kinetics and proper balancing of the timescales of opposing chemical reactions".

**A consequence for the solver (open choice O9), inferred.** The plain undamped iteration that item 42 keeps as
the fallback settles only where every eigenvalue of the map has magnitude below one. On a two-node negative loop
those are +-i sqrt(e d), so the iteration cycles whenever e d > 1, that is whenever C < 0.5. Section 2.2 shows that
such loops are ordinary physiology (a major consumer of a pool, a near-equilibrium step), and result 1 says the
body's state there is stable at any rates. A "level that does not settle" reported by the plain iteration on a
two-node loop is therefore always the iteration's own, never an oscillation of the system, and its midrange is not
a physiological reading. The registered text already says the stability test "reads the continuous-time condition";
this adds which loops the difference will be met on.

**Addition, 12 December 2026 (substance check, B2): the three results are for a loop or a ring taken alone, and do
not carry to the graph as the text above uses them.** The derivations themselves stand; the check recomputed them.
What does not follow:

1. **The counts 15,592 and 4,961 are not counts of loops exempt from C1.** Each is a two-node loop when taken
   alone, but they share nodes (2.1: a pool has a median of 3 consumers and up to 79, and a reaction can have
   several substrates), and loops that share nodes form longer cycles. Two pools that are both substrates of two
   reactions give pool A to reaction 1 (+), reaction 1 to pool B (-), pool B to reaction 2 (+), reaction 2 to pool A
   (-): a positive four-node cycle made of reaction-substrate loops alone. In the check's test T2 that wiring has a
   real unstable mode once its edge weights pass about 2 (at a largest weight of 2.4 the largest eigenvalue of W - I
   is +0.2). In its test T4, three reactions each sharing a substrate with the next, with no edge other than the
   two-node loops and weights uniform on [0, 3], were unstable at equal rates in 189 of 20,000 draws, all of them
   oscillatory, and random rates changed the verdict in 177. These are test values, not physiology, and they do not
   say that the v5 graph has such weights; that is for the measurement of 6.2.
2. **Result 1's sourced sentence and the solver remark are for an isolated pair.** "Always the iteration's own,
   never an oscillation of the system" holds for a two-node loop that shares no node with another loop. The counts
   of 2.1 do not say how many such loops there are (a pool with one consumer does not make the loop isolated: the
   reaction can have other substrates and products). Where nodes are shared, only the continuous-time test on the
   whole strongly connected component says whether a cycle of the plain iteration is the iteration's or the
   system's.
3. **Result 3's bound is for one ring, and "below the bound" is not "stable" where rings share nodes.** Test T3:
   two three-node negative rings through shared nodes are unstable at equal rates with a loop gain of 5 each, four
   with 3 each, ten with 1 each, every ring below 8.
4. **The direction of the error.** Result 2 reports 701 changed verdicts in 20,000 random three-node systems and
   not their direction. The check's test T1, with the same settings, splits them: **527 were stable at equal rates
   and unstable at random rates, 166 the reverse.** So "the registered test errs towards calling an oscillation that
   the body's unequal rates would damp" is true of a single ring only. In generic three-node systems the commoner
   error of an equal-rate test, by about three to one in this test, is to miss an instability that unequal rates
   produce. Structures that are not a single ring are most of the cases where rates mattered in this record's own
   test, so the analysis's "misclassifies in both directions" stands for the graph without the qualification this
   record put on it.

**What survives, for any graph:** result 2's first two sentences (a fold, the middle state of a switch and the
parity of the number of unstable directions do not depend on the rates). **What survives for an isolated loop
only:** a two-node negative loop cannot oscillate; a positive ring's threshold is 1 at any rates; a negative ring's
is sec(pi/n)^n at equal rates and higher at unequal ones. The paragraph "So C1 applies to one class of object
only" is therefore read as: C1 applies to any steady state whose loss of stability is through a complex pair, and
this record establishes no shortcut from cycle lengths or per-cycle gains to which steady states those are. The
check's script and output are
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/CHECK-SETTLE-LOOPS/scope_checks.py`
and `scope_checks_output.txt` beside it; the fix pass ran the script again and its output was identical.

### 3.2 The rates themselves (measured)

| Process | Value | Where measured | Source (copy read) |
| --- | --- | --- | --- |
| mRNA decay | "Median estimated half-life was 7.1 h and only <100 genes ... showed half-life less than 1 h", 19,977 genes | mouse embryonic stem cells | Sharova et al. 2009 (abstract) |
| brain protein turnover | "a median lifetime of 8.12 days and an average of 10.7 days"; cortex lifetimes "from ~1 day to several hundred days, albeit most were between 3 and 13 days", about 3,500 proteins | mouse brain in vivo | Fornasiero et al. 2018 (full text) |
| mRNA against protein | half-lives measured for more than 5,000 genes; "corresponding half-lives showed no correlation" | mouse fibroblasts | Schwanhausser et al. 2011 (abstract; no numbers quoted from it) |
| pituitary-adrenal loop | interpulse interval "between 47.2 and 54.6 min"; model delays of 9.4 to 15 min | rat, with a model | Walker, Terry and Lightman 2010 (full text) |
| known oscillators' periods | glycolysis 2 min; Ca2+ and IP3 above 1 s; NF-kB about 2 h; p53 and Mdm2 5 h | various cells | Novak and Tyson 2008, Table 1 (full text) |

Two species and three cell systems stand behind the first three rows, so they are orders of magnitude for the
graph's relations, not values for a human neuron. They agree with the bins of the repository's own
`relation_timescale_ordering_2026-10-26.md`, which is the fuller treatment by relation and is not repeated here.

**What they imply for a loop in the graph (inferred).** A transcriptional loop in the split graph runs gene
(relaxing at its mRNA's rate, hours), protein abundance (days in brain), and an activity or binding step (seconds
to minutes). The rates in one loop therefore differ by a factor of about 27 between the first two (8.12 days
against 7.1 h) and by about 10,000 between the slowest and the fastest. At such ratios a three-node ring's
threshold is in the thousands (result 3), against 8 at equal rates. And because an mRNA's and its protein's
half-lives are uncorrelated (Schwanhausser), the rate of a node cannot be read off its gene: a rate by node needs
both measured.

**Addition, 12 December 2026 (substance check, B3): "in the thousands" is withdrawn for the loops C1 concerns.**
The paragraph above gives a transcriptional loop the median half-life of the brain proteome (8.12 days, which
Fornasiero et al. give for "the proteome"). The proteins that sit in oscillating feedback loops are not described
by that median, and a source the pass read in full says so. Novak and Tyson 2008 (full text; the pass logged the
passage at step 14 of its progress log and did not use it), for a delayed transcriptional negative feedback loop:
"Estimating the time delay for transcription and translation to be about 20 min, we predict that, in order for the
negative feedback loop to oscillate, the time scale for protein degradation must be < 10 min and the time scale for
protein synthesis must be even shorter"; and, of their four-component version, the turnover rates of mRNA and
protein "must be properly balanced". The first sentence is a prediction of their model at what they call modest
nonlinearity (p = 2, Kd/Km = 10), not a measured half-life. So:

- **No half-life was sourced here for any protein of the oscillators 3.3 lists** (the clock's PER and CRY, IkB,
  Mdm2). The rates inside those loops are **not settled** by this record. Applying the proteome median to them
  assumes the damping it then reports.
- "A factor of about 27", "about 10,000" and "in the thousands" describe a node with a typical brain protein's
  turnover. They are not statements about loops that oscillate in the body, which are the loops C1 is about.
- **The ratio 27 mixes two systems**: a protein half-life from mouse brain in vivo over an mRNA half-life from
  dividing mouse embryonic stem cells. Under the uniform-method rule it is an order of magnitude at most and the
  difference between the two is method-dependent. Schwanhausser et al. 2011 measured both half-lives in one cell
  system; only its abstract was read, and its full text is the source to try for a ratio.

What stands in 3.2: the table of measured rates, as orders of magnitude for typical nodes, and the last sentence
(a node's rate cannot be read off its gene).

### 3.3 Which systems oscillate, in the body, within the graph's scope

**Measured.**

- **The circadian clock.** "Circadian clocks are endogenous oscillators that control 24-hour physiological and
  behavioural processes"; "These cell-autonomous clocks are composed of a transcription-translation-based
  autoregulatory feedback loop" (Takahashi 2017, abstract). A treatment that moves it without stopping it:
  "Lithium lengthens period of both the locomotor activity rhythms, as well as the molecular oscillations in the
  suprachiasmatic nucleus, lung tissues and fibroblast cells", with "significantly elevated PER2::LUC expression
  and oscillation amplitude" (Li et al. 2012, abstract; mouse; the abstract gives no concentration, so whether
  this is at a therapeutic exposure is not settled by it).
- **The pituitary-adrenal loop.** Ultradian glucocorticoid pulses "are an intrinsic property of the
  pituitary–adrenal system, since they occur in response to a constant level of CRH drive": "the combination of
  delay with feed-forward and feedback loops in the pituitary-adrenal system is sufficient" (Walker et al. 2010,
  full text and abstract; a model with rat data).
- **Stimulus-driven oscillators**: NF-kB with IkB after tumour necrosis factor, p53 with Mdm2 after ionising
  radiation, calcium with IP3, glycolysis (Novak and Tyson 2008, their Table 1 and text). These are named there
  for cells in general; none was read here for neurons at rest or under a study medication.

**What the graph held for them (history).** In release v0.4's `graph_full` (built 6 October 2026 on Human-GEM
2.0.1 with OmniPath and CollecTRI; 33,964 nodes; not the current graph, and no v5 graph exists to check) the clock
was present as two-node loops (BMAL1 `activates` PER1 and PER1 `inhibits` BMAL1, likewise PER2, CRY1, CRY2, NR1D1)
with CollecTRI's transcriptional edges beside them; the glucocorticoid receptor had `regulates_transcription_of`
edges at -1 onto CRH and POMC, with CRH to POMC to MC2R forward; p53 with MDM2 and NF-kB with NFKBIA were two-node
loops. `docs/nonlinearity_inventory.md` case 8 records the same for the clock. By result 1 a two-node negative loop
cannot oscillate in the model at any gain; whether the gene and protein split of later builds lengthens these loops
to three or more nodes has to be read on v5.

**Inferred: the model will read the body's oscillators as steady states, and that is the larger departure.** The
body's oscillators get their instability from delay (the minutes of transcription and translation, many
intermediate steps) and from cooperative kinetics (Novak and Tyson). The decided round has no delay; a loop's
slope at rest is a product of edge slopes, each at most 1 for a Michaelis-Menten edge map (f'(0) = e <= 1), times
whatever relation gains the removal of the clamp allows (open choice O3). Unless those gains or a Hill form lift a
ring of three or more nodes past its threshold, rest is stable and the oscillation rule of item 40 (4) never
fires. That is consistent with the registered claim (a steady state), but it moves C3: for a system that does
oscillate in the body, what the labels reflect can be the oscillation's own properties.

- For the clock genes in the label set (PER2, PER3 and CRY1 are gene perturbations in release v0.4, history), the
  phenotype of the known alleles is a shift of period or phase; neither a settle point nor the midrange of a cycle
  carries a period. Not sourced here per allele; stated as the reason the reading matters, not as a finding.
- For glucocorticoid treatments and the glucocorticoid receptor (NR3C1, a v0.4 label gene, history), the body's
  state is pulsatile at constant drive (Walker et al.).

### 3.4 Which systems are bistable

**Measured.** "Cell signaling systems that contain positive-feedback loops or double-negative feedback loops can,
in principle, convert graded inputs into switch-like, irreversible responses"; shown for "the p42
mitogen-activated protein kinase and c-Jun amino-terminal kinase pathways in Xenopus oocytes" (Ferrell 2002,
abstract). For a neuronal candidate: CaMKII with protein phosphatase 1 "shows a switch-like response with history
dependence (hysteresis) only in the presence of an N-methyl-D-aspartate receptor-derived peptide", in vitro, and
"it is still controversial whether CaMKII itself serves as a molecular memory" (Urakubo et al. 2014, abstract).
The membrane itself is the third: the repository's `membrane_potential.py` states that regenerative sodium current
"is positive feedback and its fixed point is unstable" and registers the subthreshold steady state for that reason.

**Not settled.** No source read shows a bistable biochemical switch in human brain being thrown, or held, by a
study medication at a therapeutic exposure. The two measured switches are an oocyte's and a reconstituted enzyme's.
So the question of which systems are bistable at the labels' exposures has no sourced member beyond the membrane,
which the claim excludes. What can be said without a source is structural (result 2): a switch needs a positive loop with gain
above 1 at some state, its folds do not move with the rates, and decision 9.81's owed count of positive-feedback
cycles on v5 is the list of candidates.

### 3.5 What it implies for C1, C2 and C3

- **C1 (stability at equal rates): narrowed, and its usual direction given.** Unaffected by rates: every
  two-node loop, every fold, every switch's middle state, every positive ring. Affected: negative loops of three or
  more nodes whose loop gain at the state passes sec(pi/n)^n. For a ring, equal rates are the worst case, so the
  model's error is to call an oscillation the body's rates would damp; with the rate ratios of 3.2 the body's
  threshold for a three-node transcriptional ring is in the thousands. How many such loops a v5 graph has at its
  sourced or initial gains is a count nobody has taken (section 6, option R1).
  **Addition, 12 December 2026 (substance check, B2 and B3).** This bullet is corrected in three places.
  "Its usual direction given" is withdrawn: the direction given is a single ring's, and in this record's own
  random three-node test the changed verdicts ran three to one the other way (527 against 166; 3.1, addition).
  "Unaffected by rates: every two-node loop, ..., every positive ring" holds for loops that share no node; on the
  graph only the folds and the middle state of a switch are unaffected for certain. "The body's threshold for a
  three-node transcriptional ring is in the thousands" is withdrawn (3.2, addition): no half-life was sourced for a
  loop protein. And the count owed is not a count of cycles against their bounds but the spectrum on each strongly
  connected component (6.2, addition).
- **C2 (where a jump lands): stands.** The location of a fold is rate-free; the basin a jump enters is not. It
  bites only where a fold lies inside the exposures read, for which no sourced case was found (3.4).
- **C3 (an oscillating level read at its midrange): re-aimed.** On what was read the rule will seldom fire for a
  real oscillator, and when the plain iteration fires it on a two-node loop the cycle is the iteration's (3.1). The
  physiological departure is the reverse one: systems that oscillate in the body (clock, pituitary-adrenal loop)
  are read as steady, and for labels that reflect period, phase or pulsatility the steady reading has no such
  quantity.

## 4. Q6. Reversal (departure A3)

### 4.1 Two meanings, and which one the floor touches

Item 27's own text describes reversal as a negative deviation: a perturbation that accumulates the product "makes
the rate deviation negative and the reaction runs backwards against its baseline". A net flux that slows is a
negative deviation above -1 and the floor does not touch it. A3 is about the other meaning: the net flux changes
sign, v = v_f - v_r passing through zero, which in fractional units is a deviation below -1. This section is about
when physiology does that.

### 4.2 What decides whether a net flux can change sign (measured thermodynamics; the thresholds derived here, K5)

Measured: a reaction's free energy fixes the ratio of its backward to its forward flux (their equation 2, ΔG = -RT ln (J+ / J-)), and
the ratio differs by orders of magnitude between steps (Park et al. 2016, full text; E. coli, yeast and the mouse
kidney line iBMK): phosphofructokinase "ranges from −13 to −25 kJ/mol, which results in minimal back flux (< 0.7% of forward
flux)"; pyruvate kinase "ranges from approximately −4 to −10 kJ/mol, which results in 2% to 20%
backward-to-forward flux";
and a drop of 0.3 kJ/mol as "a forward-to-backward flux ratio of roughly 10 to 9". The same paper states the
textbook case of reversal: glycolysis has "three strongly thermodynamically forward-driven reactions, which cannot
reverse flux direction during gluconeogenesis and thus must be bypassed, linked by near equilibrium ones that,
during gluconeogenesis, flip their direction of net flux", and it found yeast's "malate dehydrogenase operating net
in reverse". So net reversal is real, and it belongs to near-equilibrium steps.

Derived here for a mass-action step with rho = v_r / v_f at rest (RT = 2.577 kJ/mol at 310 K):

| Free energy at rest | rho | Slope of the net flux to its substrate, 1 / (1 - rho) | to its product, -rho / (1 - rho) | Rise of the product that reverses the net flux, substrate held |
| --- | --- | --- | --- | --- |
| -0.3 kJ/mol | 0.890 | 9.1 | -8.1 | 1.1-fold |
| -1 kJ/mol (test value) | 0.678 | 3.1 | -2.1 | 1.5-fold |
| -3.8 kJ/mol (pyruvate kinase in iBMK) | 0.229 | 1.3 | -0.30 | 4.4-fold |
| -5 kJ/mol (the paper's line for "substantially forward driven") | 0.144 | 1.2 | -0.17 | 7-fold |
| -13 kJ/mol | 0.0064 | 1.01 | -0.006 | 155-fold |
| -25 kJ/mol | 0.0001 | 1.00 | -0.0001 | 16,000-fold |

Three things follow (inferred):

- A step further than about 5 kJ/mol from equilibrium needs its product to rise many-fold with its substrate held
  before its net flux reverses. No therapeutic exposure read here does that to a metabolite pool (the largest
  sourced rise in this record is twofold, brain GABA on vigabatrin, 4.3). For such steps the floor forbids nothing
  that happens.
- A near-equilibrium step reverses on a rise of tens of per cent, and its fractional slopes are large (9 and -8 at
  10 to 9), well above the slope of 1 that 9.81 discusses as a bound. Its net flux is set by the rest of the
  network; the step itself only holds its substrate-to-product ratio near the equilibrium constant.
- A step with no net flux at rest (a buffer, an exchange in balance) has no fractional deviation at all: the unit
  divides by zero. The floor at -1 has no meaning there, in either direction.

**Addition, 12 December 2026 (substance check, B4): four corrections to this section.**

1. **The near-equilibrium row is not a measurement.** In Park et al. the drop of 0.3 kJ/mol and the ratio "roughly
   10 to 9" are what "a standard textbook" value would imply if spread over six reactions, and the paper gives them
   in order to argue against them: "Indeed, the actual situation in cells is different from the current textbook
   description. The free energy drop over this six reaction sequence is not 1.7 kJ/mol but instead at least 6-fold
   higher (11.4 – 24.2 kJ/mol) (Fig. 4b), with only the triose phosphate isomerase step having a drop less than 2
   kJ/mol in all organisms." So the first row of the table above, the slopes "9 and -8" built on it, and section
   2.2's "9.1 at the 'roughly 10 to 9' ratio Park et al. quote" are worked examples of the formula at a textbook
   value, not measured values of any step. What the paper measured supports two things: near-equilibrium steps
   exist and flip (the gluconeogenesis sentence; malate dehydrogenase in yeast), and **fewer steps are that close
   than the textbook account says**; several reversible glycolytic steps are, in its words, "sufficiently forward
   driven, in at least some organisms, for these enzymes to exert physiologically significant flux control".
2. **The bound in the first bullet above is a bound for medications.** It is the largest pool change this record
   sourced under a medication (twofold, brain GABA on vigabatrin). The study's perturbations also include complete
   gene losses (PAH, ABAT and ALDH5A1 are label genes of release v0.4, history), and no source was read for the
   size of pool changes under a gene loss; the Fernstrom and Fernstrom abstract speaks of "high concentrations of
   Phe" in phenylketonuria and gives no number. For gene losses the question is **not settled**; it is not answered
   in the negative.
3. **"Substrate held" is an assumption, and the sounder argument is about size.** A net flux also reverses when
   its substrate falls. Derived here for a mass-action step, with s and p the substrate's and the product's fold
   changes and rho the resting ratio of backward to forward flux: the net flux's fractional deviation is

       y = (s - rho p) / (1 - rho) - 1

   which is lowest when the substrate is gone (s = 0): y = -1 - rho p / (1 - rho). So the reverse flux is at most
   rho times the product's fold change, in units of the resting forward flux, and **the depth below the floor is at
   most rho p / (1 - rho)**:

   | Free energy at rest | rho | y, substrate gone, product twofold | y, substrate gone, product 20-fold |
   | --- | --- | --- | --- |
   | -4 kJ/mol | 0.212 | -1.54 | -6.4 |
   | -10 kJ/mol | 0.0206 | -1.04 | -1.42 |
   | -13 kJ/mol | 0.0064 | -1.01 | -1.13 |
   | -25 kJ/mol | 0.00006 (the table above writes 0.0001) | -1.000 | -1.001 |

   The first two rows are the ends of the band Park et al. measured for pyruvate kinase ("2% to 20%
   backward-to-forward flux"). On this argument the floor costs little for a step further than about 13 kJ/mol from
   equilibrium (at most 0.13 below it at a 20-fold rise of the product with the substrate gone), and it costs
   something real in the pyruvate kinase band. One limit, also derived: for a saturable step whose substrate and product
   compete for one site, removing the substrate frees the site, and the reverse flux is rho p times
   (1 + a + b) / (1 + p b), with a and b the resting substrate and product concentrations over their constants; the
   bound is weaker by up to 1 + a + b for a step saturated with its substrate at rest. Both forms were checked
   numerically (2,000 random cases each, largest difference 5e-11) by a script that is not one of K1 to K8:
   `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/FIX-SETTLE-LOOPS/back_flux_bound.py`,
   output beside it. Its numbers are test values, not physiology.
4. **Where the free energies were measured.** E. coli, yeast and a mouse kidney cell line in culture; none is
   brain, and no free energy was read for any reaction of a neuron or an astrocyte.

**The statement this section supports, restated.** Under medications at therapeutic exposure, no pool change
sourced here reverses a step more than a few kJ/mol from equilibrium. Under complete gene losses it is not
sourced. How many of the graph's steps are within a few kJ/mol of equilibrium in brain is not sourced either.

### 4.3 Which reactions, under the study's perturbations

**(a) The monoamine transporters, under amphetamine-class releasers. Already recorded and built; not repeated.**
Decision 9.127 (Fable, 8 and 9 November 2026): Human-GEM writes them as uptake only, and three curated reactions
(`MAR_DOPAMINE_EFFLUX`, `MAR_NORADRENALINE_EFFLUX`, `MAR_SEROTONIN_EFFLUX`, under `catalyzes_reverse_transport`)
carry the reverse direction. Measured here on v2.1.1: the uptake reactions are `MAR06733` and `MAR09614` (dopamine),
`MAR06242` and `MAR09615` (noradrenaline) and `MAR06244` (serotonin), all with bounds [0, 1000]. Because the
reversal is a second reaction node, neither node needs to go below -1.

**(b) The sodium-calcium exchanger `MAR07630`**: 9.127 found it within a few millivolts of its reversal potential
at the registered rest. Flagged irreversible in v2.1.1 (measured here). Not repeated.

**(c) The GABA transporter, which 9.127 does not cover.** In Human-GEM v2.1.1 the GABA uptake reactions are
`MAR04691` (4-aminobutyrate[e] + 2 Na+[e] to cytosol; gene rule of four genes including SLC6A1 and SLC6A11) and
`MAR09613` (with chloride; three genes), both with bounds [0, 1000], so neither gets a `product_opposes` edge:
in the graph a rise of cytosolic GABA cannot even slow uptake.

- Measured, one laboratory: "Inhibition of GABA transaminase with the anticonvulsant gamma-vinyl GABA (vigabatrin;
  0.05-100 microm) resulted in a large leak current that was blocked by bicuculline" (Europe PMC's rendering of
  the symbols; the concentrations are micromolar), which "occurred in the absence of
  extracellular calcium and was blocked by the GABA transporter antagonist SKF-89976a"; "the GABA transporter
  normally operates near its equilibrium and can be easily induced to reverse by an increase in cytosolic [GABA] or
  mild depolarization" (Wu, Wang and Richerson 2001, abstract; cultured rat hippocampal neurons). The same
  laboratory, in a heterologous system: "the reversal potential of GAT-1 under physiologically relevant conditions
  is near the normal resting potential of neurons" (Wu et al. 2007, abstract), and in review, "the reversal
  potentials of GABA and glycine transporters are close to the resting potential of neurons under normal
  conditions" (Richerson and Wu 2003, abstract).
- Measured, a second laboratory, agreeing on rest and disagreeing on activity: "indirect experimental evidence and
  theoretical estimations suggest that under baseline conditions transporters are near equilibrium", but "sustained
  efflux of GABA through GAT-1 is unlikely to occur during physiological or pathological network activity", because
  synaptic release raises extracellular GABA first (Savtchenko et al. 2015, full text and abstract; rat hippocampal
  slices with a kinetic model). They did not test a transaminase inhibitor; their reference list cites the
  vigabatrin finding by its title.
- Measured, in people: "Brain GABA levels were elevated twofold in patients taking vigabatrin (3 to 4 g/d)", and
  "Doubling the dose from 3 to 6 g/d failed to increase brain GABA further" (Petroff et al. 1996, abstract; 18
  patients, occipital lobe, proton spectroscopy; total tissue GABA, not the cytosolic pool the transporter sees).
- **Reading.** Two laboratories agree that GAT-1 sits near equilibrium at rest, so this is a near-equilibrium
  carrier in the sense of 4.2. That vigabatrin reverses it rests on one laboratory's cultures; that the rise in
  people is of the size that would do it (twofold, against a transporter near equilibrium) is an inference from two
  sources, not a measurement of reversal in people. **Not settled**: reversal in vivo at therapeutic exposure.
- The study's perturbations on this route (release v0.4's label set, history): vigabatrin and tiagabine among the
  medications; ABAT (`MAR04693`) and ALDH5A1 (`MAR04285`) among the genes. All four raise or act on the GABA this
  transporter moves.
- Gene naming, under the no-analogy rule: the sources read name GAT-1 (SLC6A1) for the reversal. None read names
  GAT-3 (SLC6A11) for it, although the Human-GEM gene rules of both reactions hold both genes.
- **Addition, 12 December 2026 (substance check, B1): the gene statement above is wrong, and the account of the
  vigabatrin source was incomplete.** "None read names GAT-3 (SLC6A11) for it" is contradicted by a source this
  pass read in full. Savtchenko et al. 2015: "astroglial release of GABA through GAT-3 has been suggested" (its
  references 18 to 20), and "GABA transporters in neurons and astrocytes operate close to their equilibrium
  potential and therefore can reverse with depolarization". Three of the works behind those sentences were read
  for this addition, as abstracts, through the PubMed connector (according to PubMed):
  - Heja et al. 2009 ([10.1371/journal.pone.0007153](https://doi.org/10.1371/journal.pone.0007153)): "activation
    of Glu transporters results in GABA release through reversal of glial GABA transporters". The abstract names no
    subtype.
  - Heja et al. 2012 ([10.1186/1741-7007-10-26](https://doi.org/10.1186/1741-7007-10-26); rat hippocampus; the
    same laboratory): GABA "is released from astrocytes by the reverse action of glial GABA transporter (GAT)
    subtypes GAT-2 or GAT-3", and "it is the glutamate transporter activity that triggers the reversal of GABA
    transporters, conceivably by elevating the intracellular Na+ concentration in astrocytes".
  - Kersante et al. 2013 ([10.1113/jphysiol.2012.246298](https://doi.org/10.1113/jphysiol.2012.246298);
    microdialysis in freely moving rats), which sits against release during evoked activity: the rise of
    extracellular GABA under "K(+)-induced depolarization" was "significantly potentiated by sole blockade of
    GAT-3", that is, GAT-3 was taking GABA up in that condition. Savtchenko et al. likewise report "GAT-3-mediated
    GABA uptake" in slices "in the absence of GAT-1 activity".

  **What each source names, for which step** (this replaces the bullet above):

  | Step | Carrier named | By | Standing |
  | --- | --- | --- | --- |
  | sits near its reversal potential at rest | GAT-1 | Wu et al. 2007 (heterologous cells) | one laboratory |
  | sits near equilibrium at rest | "transporters"; "GABA transporters in neurons and astrocytes" | Savtchenko et al. 2015 | a second laboratory, stating it in its introduction and discussion with the first laboratory's review (Richerson and Wu) as a reference, so not fully independent |
  | reverses under a transaminase inhibitor (vigabatrin) | "the GABA transporter", no subtype; blocked by SKF-89976a | Wu, Wang and Richerson 2001 (abstract) | one laboratory, cultured neurons |
  | reverses in astrocytes when glutamate uptake raises their sodium | "GAT-2 or GAT-3", not which | Heja et al. 2012; "glial GABA transporters" in Heja et al. 2009 | one laboratory, abstracts only |
  | takes GABA up, where release was looked for | GAT-3 | Kersante et al. 2013 (during evoked activity, in vivo); Savtchenko et al. 2015 (in slices, with GAT-1 blocked) | two laboratories, two conditions |
  | does not reverse during epileptiform activity | GAT-1 | Savtchenko et al. 2015 | one laboratory, with a model |

  - **GAT-1 in the vigabatrin experiment is an identification by the antagonist, not a naming.** "GAT-1" does not
    occur in the Wu 2001 abstract. Savtchenko et al. call SKF89976A "the GAT-1 inhibitor"; Wu et al. 2007 name
    GAT-1 for the nonvesicular release they study. That the 2001 carrier is GAT-1 therefore rests on two sources
    put together, and the 2001 full text was not read (PubMed Central sends none).
  - **Conditions of the vigabatrin finding that the bullets above left out** (Wu 2001, abstract): "The leak current
    increased slowly over 4 d of treatment with 100 microm vigabatrin", the top of the range tested; "In untreated
    cells, carrier-mediated GABA efflux did not occur spontaneously but was induced by an increase in [K(+)]\(o)
    from 3 to as little as 6 mm"; and blocking glutamic acid decarboxylase "decreased the leak current that was
    induced by vigabatrin by 47%". So the reversal was seen after days at a high concentration in culture, and not
    at rest without the compound.
  - **No source read names GAT-3, or any subtype, for reversal under vigabatrin.**
  - **The gene rules, read on the pinned v2.1.1 file for this addition:** `MAR04691` is SLC6A13 or SLC6A12 or
    SLC6A11 or SLC6A1; `MAR09613` is SLC6A13 or SLC6A11 or SLC6A1 (SLC6A13 is the gene of GAT-2, SLC6A12 of the
    betaine and GABA carrier). No source read here names SLC6A12 for any of the steps.
  - **Addition, 12 December 2026 (verification of the fix): the standing of the table's GAT-3 uptake row is
    wrong.** "two laboratories, two conditions" reads: two papers that share two authors, two conditions. According
    to PubMed, the authors of Kersante et al. 2013
    ([10.1113/jphysiol.2012.246298](https://doi.org/10.1113/jphysiol.2012.246298)) are Kersante, Rowley, Pavlov,
    Gutierrez-Mecinas, Semyanov, Reul, Walker and Linthorst, and those of Savtchenko et al. 2015
    ([10.1038/ncomms7597](https://doi.org/10.1038/ncomms7597); the saved XML `1f8c1b8867f70933.txt` lists the same
    five) are Savtchenko, Megalogeni, Rusakov, Walker and Pavlov. Pavlov and Walker are on both, so the two are not
    independent laboratories. The row's two conditions stand as written: during evoked activity in vivo (Kersante et
    al.), and in slices with GAT-1 blocked (Savtchenko et al.). The other rows are not affected: Savtchenko et al.
    remain a second laboratory with respect to works 15 to 17.

**(d) Near-equilibrium enzymes and carriers whose resting direction is not one direction.** Measured here on
v2.1.1: 5,668 reactions are flagged reversible (item 27 gives 5,713, which is the 2.0.1 count), 2,694 of them
transport reactions; 3,746 have at least one main product and so carry `product_opposes` edges (4,961 loops). Each
has one nominal direction, Human-GEM's, for every cell class. Two sourced cases where the body does not have one
direction:

- **Lactate.** `MAR04388` (pyruvate + NADH to L-lactate + NAD+, cytosol; lactate dehydrogenase, five genes) and
  `MAR05998` (L-lactate with H+ between the extracellular space and the cytosol; six genes, the monocarboxylate
  carriers). Measured in mouse cortex in vivo: "higher basal lactate levels" in astrocytes than in neurons, "a
  lactate gradient from astrocytes to neurons", which "is a prerequisite for a carrier-mediated lactate flux from
  astrocytes to neurons" (Machler et al. 2016, abstract). If the flux follows the gradient, the carrier's net
  direction is outward in astrocytes and inward in neurons, and the dehydrogenase's is towards lactate in one and
  away from it in the other: opposite signs of the same reaction in two cell classes. One source read; the shuttle
  it supports is debated in the field and no opposing source was read, so the direction per class is **not
  settled** here, only shown to be a live question.
- **Creatine kinase.** `MAR04584` (ATP + creatine to ADP + phosphocreatine, cytosol) and `MAR08427`
  (phosphocreatine + ADP to ATP + creatine, mitochondrion). Measured, in review: "At these subcellular sites, CK
  reactions may run in different (forward or backward) directions, but on the global cellular or organ level the CK
  system appears to be as if in equilibrium", and mitochondrial creatine kinase is "tightly coupled to ATP export
  ... releasing PCr into the cytosol" (Wallimann et al. 2011, full text and abstract). So the mitochondrial
  reaction's nominal direction in v2.1.1 (towards ATP) is the reverse of the direction the review gives it (towards
  phosphocreatine). One source; a review by the laboratory that proposed the shuttle.

Why a wrong resting direction matters more than the floor (inferred): the encoder reads "substrate" and "product"
from the nominal direction. Where the resting net flux runs against it, a loss of the enzyme lowers the conversion
of the nominal products back to the nominal substrates, so the nominal products rise and the nominal substrates
fall, the opposite of what the edges say, at every metabolite the reaction touches. Decision 4.10 left exactly this
open when it closed ("the resting direction from a thermodynamic or flux source rather than Human-GEM's nominal
one"). For a step truly at equilibrium the enzyme has almost no control (section 2.2), so the size of the error
depends on a gain the graph does not hold.

History, a label set against v2.1.1 (`label_genes.py`): of the 879 reactions lost outright by a gene of release
v0.4's label set, 227 are flagged reversible.

**(e) Not found.** No source read shows a far-from-equilibrium reaction reversing under a study perturbation, and
4.2 says why none should.

**Addition, 12 December 2026 (substance check, B4).** "4.2 says why none should" is narrowed by the addition to
4.2: the argument covers medications at therapeutic exposure, and steps further than about 13 kJ/mol from
equilibrium under larger changes; it does not cover gene losses at steps a few kJ/mol from equilibrium, for which
nothing was sourced. "No source read shows" stands as a report of what was read.

### 4.4 What it implies for A3

- **Confirmed as physiology.** Net fluxes do change sign in the body, and the owner's sentence of 13 October 2026
  ("The reaction should only be able to follow the reversal path under certain conditions") describes the measured
  cases: a near-equilibrium carrier or enzyme whose driving force a perturbation or a cell class inverts.
- **Narrowed.** To near-equilibrium steps and carriers. For the far-from-equilibrium majority the floor forbids
  nothing.
- **Re-located.** In the labelled cases the floor is not what binds. The monoamine reversals are built as second
  reactions, where no node passes -1. The GABA transporter cannot respond to its product at all because of an
  irreversibility flag. The lactate and creatine kinase cases are wrong, if they are wrong, at rest: by the
  direction the graph assumes, before any perturbation.
- **For the owner's item 5** (whether "drive a reversible reaction backwards" means a sign change of the net
  flux): physiology has both meanings. A negative deviation is what happens at most reversible steps; a sign change
  is what happens at near-equilibrium ones. Which the registration means is still the owner's reading to give; the
  options in section 6 are written so that either reading has a way to be built.

**Addition, 12 December 2026 (substance check, B4 and B1).** Three points above are corrected.

- "Narrowed. To near-equilibrium steps and carriers. For the far-from-equilibrium majority the floor forbids
  nothing." **"Majority" has no source**: Park et al. give no fraction of reactions near or far from equilibrium,
  and in Human-GEM v2.1.1 5,668 of 12,748 reactions carry the reversible flag, which is a flag and not a free
  energy. Read instead: the sourced sign changes are at near-equilibrium steps and carriers; for a step far from
  equilibrium the floor costs little (4.2, addition, item 3); how the graph's reactions divide between the two is
  not sourced, and under gene losses the narrowing is not established.
- "For the owner's item 5 ... a sign change is what happens at near-equilibrium ones": read "is sourced at" for
  "is what happens at", with the same limits.
- In "Re-located", "The GABA transporter cannot respond" is about the two reactions `MAR04691` and `MAR09613`,
  whose rules hold three and four carrier genes (4.3 (c), addition).

## 5. Q5. Sign changes with state (departure A2)

A2 says that with an increasing map and a fixed sign on each edge, the effect of one node on another along an edge
keeps its sign at every state. The question is whether physiology has dependences in the graph's scope that do
not. It has; four are sourced below, two more have one source each, and one of the four turns out to be
representable.

### 5.1 A partial agonist against endogenous tone (`targets` entry edges)

**Measured.** "Aripiprazole displays properties of an agonist and antagonist in animal models of dopaminergic
hypoactivity and hyperactivity, respectively"; "increasing concentrations of aripiprazole blocked the action of
dopamine with maximal blockade equal to the agonist effect of aripiprazole alone"; "The efficacy of aripiprazole
relative to that of dopamine varied from 25% in cells that lacked spare receptors for dopamine to 90% in cells with
receptor reserve" (Burris et al. 2002, abstract; cloned human D2L receptors). Independently of that assay, in
rodents: the same compound is "a DA autoreceptor agonist that has a stronger postsynaptic D2 receptor antagonistic
activity" (Kikuchi et al. 1995, abstract; same company). A second compound and laboratory: varenicline is "a
partial agonist with 45% of nicotine's maximal efficacy at alpha4beta2 nAChRs", and "when combined with nicotine,
varenicline effectively attenuates the nicotine-induced dopamine release to the level of the effect of varenicline
alone" (Rollema et al. 2007, abstract).

**Derived here (K6).** With an endogenous agonist at reduced concentration a and a partial agonist of relative
efficacy eps at reduced concentration d competing for one site, activation is (a + eps d) / (1 + a + d). Its change
from the level without the compound, E0 = a / (1 + a), has the sign of (eps - E0): the compound pulls activation
towards eps from either side. At eps = 0.25 and high occupancy the change is +0.22 at a tone of 0.2 and -0.32 at a
tone of 0.4.

**In the graph.** `ACTION_TYPE_SIGN` gives "PARTIAL AGONIST" a fixed +0.5 (`map_drug_targets_to_graph_nodes.py`),
so the input is an increase whatever the tone; `docs/nonlinearity_inventory.md` case 2 already lists partial
agonism as a product the linear encoder lacks, with 357 entry rows at +0.5 on a v4 build (history). The sign
depends on a state of the loop (the endogenous transmitter's level at that receptor) and on the receptor reserve of
the cell class (Burris: 25 to 90 per cent), so it can differ between regions for one compound. Release v0.4's label
set (history) holds buspirone and varenicline; a v5 set that holds aripiprazole-class compounds holds the sharpest
case.

**Verdict.** A sign set by a state on a single entry edge. Not representable by a fixed-sign edge under any map.

### 5.2 A conductance's pull on the membrane potential (`driving_force` edges into `VM_c`)

**Measured, as the repository registers it.** The current through a conductance is "I=g(Vm-E)" (the constants
source quoted in `membrane_potential.py`); the registered rest is V_m -72.6 mV with E_Cl -83.8 mV and E_K -95.1 mV
(the same module, from Düsterwald et al. 2018; read there, not re-read here). Decision 9.112's ruled construction
gives each conductance edge the sign of (E_i - V_rest) and the weight g_i |E_i - V_rest| / g_total, and notes the
GABA_A term's driving force as 11.3 mV against 22.5 for potassium and 135.1 for sodium. Kaila et al. 2014
(abstract) is the second source that the chloride gradient, set by the cation-chloride cotransporters "and in
particular K(+)-Cl(-) cotransporter 2 (KCC2)", shapes "GABAergic signalling"; its abstract has no numbers.

**Inferred.** Opening a chloride conductance pulls V_m towards E_Cl, so its effect on V_m has the sign of
(E_Cl - V_m), and the registered margin is 11.3 mV. It changes sign if V_m falls below E_Cl (a potassium
conductance pulling towards -95.1 mV can do that) or if E_Cl rises above V_m (a loss of chloride extrusion). Both
are perturbations of the study's kind: SLC12A5, the gene of KCC2, is a gene perturbation in release v0.4's label
set (history). For sodium and potassium the margins are too large to cross in a subthreshold state.

**Verdict.** A sign set by two states of the loop (V_m and the chloride pools) on a single edge, fixed at rest by
construction. The parallel-conductance law itself, V_m as a conductance-weighted mean, has no fixed sign per
conductance and would carry it; it is 9.168's row for `VM_c` and 9.170's first case.

### 5.3 A near-equilibrium transporter's net direction

Section 4.3 (c): at the GABA transporter the effect of a blocker on extracellular GABA depends on which way the
carrier is running. Measured, in the reversed state, the transporter antagonist SKF-89976a removed the
GABA-mediated current (Wu et al. 2001); inferred from that, it lowered extracellular GABA where it ordinarily
raises it. The
anticonvulsant tiagabine is a GAT-1 inhibitor, and Savtchenko et al. 2015 state the consequence as the reason the
question matters: if transporters reversed, tiagabine "could have a paradoxical pro-epileptic effect by decreasing
seizure-related rises in GABA". A sign set by the state on a single edge; the same case as Q6 seen from the
blocker's side.

### 5.4 Substrate inhibition (`substrate_of` edges): sourced, and representable

**Measured.** "Many enzymes are inhibited by their own substrates, leading to velocity curves that rise to a
maximum and then descend as the substrate concentration increases"; "Substrate inhibition of tyrosine hydroxylase
results in a steady synthesis of dopamine despite large fluctuations in tyrosine due to meals"; also
acetylcholinesterase and phosphofructokinase (Reed, Lieb and Nijhout 2010, abstract). Independently, in rat brain
in vivo: "Rat brain catecholamine synthesis is enhanced by small doses of tyrosine, but not by doses of 50mg/kg
body wt. and above" (Badawy and Williams 1982, abstract), and in review, "Unlike Tyr, Phe does not demonstrate
substrate inhibition" (Fernstrom and Fernstrom 2007, abstract). Its mechanism is a second site: "consistent with a
model in which substrate inhibition acts through an allosteric mechanism" (Quinsey et al. 1998, abstract).

**In the graph.** The edge is tyrosine `MAM03101c` to `MAR06728` and `MAR08537`. The repository's BRENDA table
(`configs/brenda_metabolite_enzyme_regulation.csv`) holds `inhibits` rows on tyrosine hydroxylase (P07101) for
dopamine, adrenaline, dihydrobiopterin and others, and none for tyrosine, so the inhibiting half is absent.
Perturbations of the study's kind that move brain tyrosine: PAH (`MAR08539`) is a label gene of release v0.4
(history).

**Addition, 12 December 2026 (mechanical check, B1): the table does hold a tyrosine row; "the inhibiting half is
absent" is wrong.** Line 3972 of `configs/brenda_metabolite_enzyme_regulation.csv` is
`MAM03101,P07101,inhibits,-1.0,3,1.14.16.2,3,...,L-tyrosine` (three BRENDA records, three references). It is there
at `551e61aa`, the commit this record read, and at `origin/main` (`7b93828f`), and was added in `39af2986` on 14
October 2026. The table has 15 rows on P07101, 11 of them `inhibits`; one is L-phenylalanine (line 3754). What the
row gives and what is still missing, read in `mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py`:

- **Where the edge lands.** The module turns each row into one metabolite-to-enzyme edge, from the metabolite's
  cytosolic copy to the enzyme's protein node. So the inhibiting half is tyrosine `inhibits` the tyrosine
  hydroxylase protein, which reaches `MAR06728` and `MAR08537` through the enzyme's own edge to its reactions. It
  is a second path between the same pool and the same reactions, not a second edge between the same two nodes.
  K7's result is about two edges into one reaction node; whether the path through the protein node gives the same
  net dependence depends on how the reaction node combines its catalyst with its substrates (9.168's first row is
  the product that would), which is not built.
- **The constant is missing.** The table's columns hold a sign and counts of records, and the module enters every
  pair "at sign alone". Decision 9.167 names the constant K "(Km, Ka or Ki)" as BRENDA's, by an extraction that is
  written and waits on the owner's copy of the release. Whether that release holds a Ki of tyrosine for the human
  enzyme was not read.
- **A disagreement between sources, recorded and not settled.** The table's row for L-phenylalanine `inhibits`
  P07101 (one BRENDA record) sits against Fernstrom and Fernstrom 2007 (abstract): "Unlike Tyr, Phe does not
  demonstrate substrate inhibition. Hence, high concentrations of Phe do not inhibit catecholamine synthesis". The
  BRENDA record behind the row was not read, so whether it reports competition between two substrates or something
  else is not known here. It bears on PAH, whose loss raises phenylalanine.

No v5 graph exists on this machine, so whether the edge is in a built graph was not read; the statement is about
the table and the code.

**Derived here (K7): A2 does not forbid this one.** Two edges from the same metabolite to the same reaction, one
activating with constant K and one inhibiting with constant Ki, each with its own Michaelis-Menten map as 9.167
places them, give a net dependence whose slope changes sign: the product of the two edge maps is the
substrate-inhibition law exactly (to 1e-15), peaking at sqrt(K Ki); their sum is also non-monotone but peaks
elsewhere (at 171 against 141 in a test case with K = 50, Ki = 400 and rest at 100). A2's proof is about one edge.
So the analysis's statement is right for a single edge and too strong for a pair of nodes: **a dependence that
changes sign because two mechanisms oppose each other is representable when both mechanisms are edges with their
own constants**, exactly under 9.168's product, approximately under a sum.

**Not settled.** Where brain tyrosine sits at rest relative to the peak (Reed et al. say the synthesis is "steady",
which puts rest near the flat top, where the slope is near zero and its sign is fragile), and Ki for the human
enzyme, which 9.167's extraction from BRENDA may or may not hold.

### 5.5 Two with one source each (not relied on)

- **The IP3 receptor's dependence on calcium**: "The open probability of both channel types displayed a
  bell-shaped curve for dependence on calcium. For the InsP3-gated channel, the maximum probability of opening
  occurred at 0.2 microM free calcium", so "within the physiological range of cytoplasmic calcium, the InsP3-gated
  channel itself allows positive feedback and then negative feedback" (Bezprozvanny, Watras and Ehrlich 1991,
  abstract; canine cerebellar vesicles in bilayers). The registered resting calcium is 70 nM (9.113), below the
  peak, so the sign would turn on a rise of about threefold. Two sites again, so 5.4's remark applies. No second
  source was read.
- **Prefrontal D1 stimulation and working memory**: "an 'inverted-U' dose-response, whereby either too little or
  too much D1R stimulation impairs spatial working memory", "mediated in monkeys and rats by cyclic AMP
  intracellular signaling" (Vijayraghavan et al. 2007, abstract). A property of a circuit's function, not of one
  edge; which edges produce it was not read.

Not examined: the voltage dependence of NMDA receptor block, and hormone systems with two receptor types of
different affinity. The pH gate is the registered exception the analysis already lists.

### 5.6 What it implies for A2

- **Confirmed**: physiology in the graph's scope has dependences whose sign turns with the state, and three of the
  sourced ones (5.1 to 5.3) sit on single edges whose sign the build fixes at rest.
- **Narrowed**: where the sign turns because two mechanisms oppose (5.4, and 5.5's first), the departure is a
  missing edge and a missing constant, not the form.
  **Addition, 12 December 2026 (mechanical check, B1).** For tyrosine at tyrosine hydroxylase the edge is not
  missing: it is in the BRENDA table, onto the enzyme's protein node (5.4, addition). The departure there is a
  missing constant and an unbuilt rule for combining the path through the enzyme with the `substrate_of` edge. For
  5.5's first case nothing was read in the table.
- **Sized, as far as the sources go**: 5.1 turns at a tone equal to the compound's efficacy (0.25 to 0.9 for one
  compound, by receptor reserve); 5.2 turns 11.3 mV from rest for chloride; 5.3 turns at a carrier that two
  laboratories put near equilibrium at rest; 5.4 sits near its turning point by design, if Reed et al.'s account is
  right.

## 6. Options for the owner

Nothing here is ruled. Each option says what it would need and what it would leave. Where an option is called
closest to physiology, that is this pass's reading of the sources of sections 2 to 5, offered under the modelling rule that the closest version is
used unless a justification is stated; none of the options adds a learned parameter, and where an option needs a
constant it is a sourced one, as the owner's rulings of 9 December 2026 ask (9.167, 9.168, 9.170).

### 6.1 Complete losses (Q2, A1)

- **L1. Keep the additive input and disclose.** A complete loss then reads as -C, each reaction's own control
  coefficient, between about 0 and 1. It reorders knockouts, most for sole consumers and near-equilibrium steps.
- **L2. A clamp for a complete loss.** A reaction whose gene rule leaves it no catalyst (one gene, or a complex
  with a member lost) is held at -1 instead of being pushed by -1; an isozyme rule stays a partial loss. The rule
  is read from the gene rule, so nothing is learned. It makes the lost reaction exact and leaves the curvature of
  partial losses. It changes item 42 (1)'s additive input, so it is an amendment (the analysis lists it among the
  additions that are "not open").
- **L3. The product law at reaction nodes** (9.168's first row: rate = catalyst factor times substrate factors).
  Exact at a complete loss and right in curvature for a partial one. It needs each `substrate_of` edge's slope,
  which 9.167's plan sources from K and S0; where S0 is not sourced the factor can stay linear and the complete
  loss is still exact. An amendment of 37f (1) and item 42 (1).
- **L4, with either L2 or L3: decide the pools.** A pool whose only consumer is lost has no steady state unless a
  sink outside the graph exists (ABAT's mitochondrial GABA is a labelled case). This is 9.167 (2)'s owed question
  of which pools have every sink in the graph.

Closest to physiology on what was read: L3 with L4. The smallest change that makes a complete loss exact: L2.

### 6.2 Rates (Q21, C1 to C3)

- **R1. Measure before choosing** (engineering, on the v5 graph when it exists): list every negative cycle of
  three or more nodes with its loop-gain product at the sourced or initial gains, against sec(pi/n)^n; and take
  9.81's owed count of positive cycles with their gains against 1. If no cycle passes its bound, C1 is empty at the
  start of training and the remaining risk is fitted gains crossing a bound, which a report at training time can
  watch.
- **R2. Keep equal rates and narrow the disclosure**: rates can change only an oscillatory verdict, on negative
  loops of three or more nodes; folds and switches are judged the same at any rates; for a ring, equal rates
  over-call oscillation.
- **R3. Rates by relation type, in the stability test only.** Orders of magnitude from the sources of 3.2 and the
  repository's timescale record (transcript nodes hours, protein abundance days, binding and most metabolic steps
  seconds to minutes). Specified by type, nothing learned, and no steady state moves. It would amend item 40 (4)'s
  criterion, which the owner confirmed at equal rates (9.153). Its weakness is stated in the repository already:
  a metabolite is not one rate class.
- **R4. Rates by node from measured half-lives** (the mRNA and protein datasets of 3.2 are genome-scale). Closest
  to physiology; a data-layer addition with licences to verify, a species and cell-type gap (mouse stem cells,
  fibroblasts, mouse brain), and the uniform-method rule to respect (one dataset per quantity across the nodes
  compared).
- **R5. Labels whose physiology is an oscillation's property** (clock genes; pulsatile glucocorticoid states):
  disclose them as outside the steady-state claim, or mark them in the label table so a reading of the results can
  set them apart.
- **R6. The solver's reading (O9)**: say that an oscillation is flagged only where the continuous-time test
  fails, so that a cycle of the plain iteration on a two-node loop is never read as the system's.

Order suggested by cost and by what is known: R1 first; R2 and R6 are wording and engineering; R3 or R4 only if R1
finds loops near their bounds.

**Addition, 12 December 2026 (substance check, B2 and B3): R1, R2, R3 and R6 are restated.** As first worded R1
would report "no cycle passes its bound" for systems that are unstable (3.1, addition, item 3), and a list of every
cycle cannot be computed on a graph of this size, the number of simple cycles growing combinatorially with it.

- **R1, restated. Measure the spectrum, not the cycles** (engineering, on the v5 graph when it exists): on each
  strongly connected component, the eigenvalues of D (J - I) at rest, which is the quantity item 40 (4) names, at
  equal rates and at rate sets drawn from sourced ranges; report the components whose verdict differs between rate
  sets, and in which direction. For protein nodes the range has to be wide, since no half-life was sourced for the
  proteins of feedback loops (3.2, addition). A count of positive cycles (owed under 9.81) lists candidates for a
  switch; a positive cycle's gain against 1 is likewise a single-ring bound and not a test where cycles share
  nodes.
- **R2, restated. Keep equal rates and disclose what is established:** rates cannot move a fold, the middle state
  of a switch or the parity of the number of unstable directions; they can change any verdict that turns on a
  complex pair; and in generic test systems an equal-rate test more often misses such an instability than
  over-calls one. "For a ring, equal rates over-call oscillation" is true of a ring alone and is not a disclosure
  about the graph.
- **R3, restated.** Setting protein-abundance nodes to "days" by relation type would be **the less physiological
  choice for the loops C1 is about**: Novak and Tyson's condition for a transcriptional loop to oscillate is
  protein degradation in minutes, and the days are a proteome median. Under the modelling rule a choice by type
  would need its justification stated and recorded with the decision. The weakness R3 states for metabolites holds
  for proteins too: a protein is not one rate class.
- **R4** stays the option closest to physiology. Its gap is larger than first written: whether the datasets of
  3.2 hold the proteins of feedback loops was not read, and the mRNA and protein sets come from different systems.
- **R6, restated.** Say that an oscillation is flagged only where the continuous-time test on the component
  fails. "A cycle of the plain iteration on a two-node loop is never the system's" holds only for a two-node loop
  that shares no node.

The suggested order stands with R1 as restated: measure first; R3 or R4 only if the measurement finds components
whose verdict depends on the rates.

### 6.3 Reversal (Q6, A3)

- **V1. Keep the floor at every node, read "backwards" as a negative deviation, and build each true sign change
  as a second one-way reaction** (9.127's pattern), case by sourced case. The new sourced case is GABA efflux
  through GAT-1. Costs 9.127 already names: a reverse reaction that is always available makes a conditional state
  permanent, so it needs its condition (here, cytosolic GABA as its substrate); and a reaction whose resting flux
  is near zero has no fractional unit (4.2).
- **V2. Correct the GABA uptake reactions' flag** (`MAR04691`, `MAR09613`) through
  `configs/human_gem_corrections.csv`, on the sources of 4.3 (c), so that `product_opposes` lets cytosolic GABA
  slow uptake. This gives the negative-deviation half and not the sign change. The sources name GAT-1; the gene
  rules also hold SLC6A11, which no source read names for reversal.
- **V3. Take the floor off reaction nodes flagged reversible** (keep it on pools, activities and one-way fluxes,
  the quantities "activity not being able to fall below zero" describes). An amendment of 37f (2)'s "for every
  node". It needs the resting direction (V5) and a unit for steps with little net flux at rest, and it meets
  slopes far above 1 at near-equilibrium steps (4.2), which bears on open choice O3.
- **V4. Treat a near-equilibrium step as an equilibrium** (its substrate-to-product ratio held) instead of a flux
  node: the "reversible law" 9.168 lists among its Fable questions. It needs a free energy or an equilibrium
  constant with resting concentrations per reaction; none is in the repository. The largest change.
- **V5. Resting directions from a flux or thermodynamic source**, per cell class where they differ (decision
  4.10's open item). Independent of the floor, a precondition of V3 and V4, and research: which reversible
  reactions on routes to labelled nodes run against Human-GEM's nominal direction.

Closest to physiology on what was read: V5, then V4 for the near-equilibrium steps it finds. Cheapest that covers
the labelled case found here: V2, with V1 if the owner wants the sign change itself.

**Addition, 12 December 2026 (substance check, B1 and B4).**

- **V1.** "The new sourced case is GABA efflux through GAT-1" is corrected by the table in the addition to 4.3
  (c). There are two sourced conditions and they name different carriers: under a transaminase inhibitor, an
  unnamed carrier blocked by a GAT-1 antagonist (one laboratory, cultures, after days at 100 micromolar); in
  astrocytes under glutamate uptake, "GAT-2 or GAT-3" (one laboratory, abstracts). An efflux reaction's condition
  and its gene differ between the two.
- **V2.** "The sources name GAT-1; the gene rules also hold SLC6A11, which no source read names for reversal" is
  withdrawn. The flag is a property of the two reactions, so correcting it acts on every gene in their rules
  (SLC6A13, SLC6A11 and SLC6A1, and SLC6A12 on `MAR04691`); it is not a choice of gene. The sources support
  near-equilibrium operation for "GABA transporters in neurons and astrocytes" (Savtchenko et al.) and for GAT-1 by
  name; none read names SLC6A12.
- **V3 and V4.** The slopes "far above 1 at near-equilibrium steps" rest on the textbook row of 4.2 and are worked
  examples (4.2, addition, item 1). How many steps are that close in brain is not sourced.

### 6.4 Sign changes with state (Q5, A2)

- **S1. Disclose A2 with the instances of section 5.**
- **S2. Partial agonists: compute receptor activation inside the loop** from the endogenous ligand's state and
  the compound's occupancy competing at one site, with the compound's efficacy sourced (9.168's shared-denominator
  row; it also answers the analysis's N5, occupancy fixed before the loop). Efficacy depends on the assay's
  receptor reserve (25 to 90 per cent for one compound), so the uniform-method rule applies: one assay system
  across the compounds compared, or the difference recorded as method-dependent.
- **S3. `VM_c`: the conductance law as the node's operator** (9.168's row, 9.170's first case), under which a
  conductance's sign follows the state; or keep 9.112's fixed-sign edges and disclose the chloride margin (11.3 mV
  on the registered constants) with SLC12A5 as the labelled case it bears on.
- **S4. Substrate inhibition: an `inhibits` edge from a substrate to its own reaction, where a source names that
  enzyme** (tyrosine at tyrosine hydroxylase has three sources here), with a sourced Ki, combined with the
  `substrate_of` edge as a product (exact) or a sum (approximate). Owed first: whether a Ki for the human enzyme
  is sourced.
  **Addition, 12 December 2026 (mechanical check, B1).** The edge S4 proposes to curate for tyrosine at tyrosine
  hydroxylase exists in the repository's BRENDA table, as tyrosine `inhibits` the enzyme's protein node (5.4,
  addition). S4 for that case becomes: source the Ki; and settle how the path through the enzyme's node combines
  with the `substrate_of` edge at the reaction (a product at the reaction node, 9.168's first row, or an edge
  curated straight onto the reaction). For other enzymes, read the table before proposing an edge.
- **S5. Nothing for the IP3 receptor and the prefrontal inverted-U** until each has a second source and, for the
  second, a mechanism.

### 6.5 Questions for the owner

1. **Complete losses.** L1, L2 or L3? And is the pool question (L4) to be settled with it or apart?
2. **"Backwards".** Does item 27 mean a negative deviation (then the floor of 37f (2) stands and V1 builds sign
   changes case by case), or a sign change of the net flux at the node (then V3 or V4)? Physiology has both; the
   sign change is confined to near-equilibrium steps.
3. **The GABA transporter.** Correct the irreversibility flag (V2)? Build the efflux as a second reaction (V1), on
   one laboratory's cultures plus a second laboratory's agreement that the carrier is near equilibrium at rest? On
   SLC6A1 alone, as the sources name?
4. **Resting directions.** Should a Fable pass be queued for V5 (which reversible reactions on routes to labelled
   nodes run against the nominal direction, and where cell classes differ)?
5. **Rates.** Is R1 (measure the at-risk loops on v5) the next step, with equal rates kept until it reports? If
   rates are to enter, by relation type (R3) or by node (R4)?
6. **Oscillation labels.** Should labels whose physiology is a period, a phase or pulsatility be disclosed as
   outside the claim, or marked (R5)?
7. **Partial agonists.** Is S2 wanted, and if so which efficacy assay is the uniform one?
8. **Chloride.** S3's operator, or the fixed sign with the margin disclosed?
9. **Substrate inhibition.** Should the inhibiting edge at tyrosine hydroxylase be curated (S4), and others where
   a source names the enzyme?
10. **Tryptophan and the currency rule** (section 7.1): should tryptophan, and other transmitter precursors, be
    protected from the degree rule as the transmitters are?

**Addition, 12 December 2026 (after the checks): questions 2, 3, 5 and 9 are restated; the others stand.**

- **2, restated. "Backwards".** Does item 27 mean a negative deviation (then the floor of 37f (2) stands and V1
  builds sign changes case by case), or a sign change of the net flux at the node (then V3 or V4)? Physiology has
  both. What is sourced: sign changes at near-equilibrium steps and carriers; under medications at therapeutic
  exposure, no sourced pool change reverses a step more than a few kJ/mol from equilibrium. What is not sourced:
  pool changes under complete gene losses, and free energies in brain (the three systems measured are cultured
  cells). So "the sign change is confined to near-equilibrium steps" is not established for gene losses.
- **3, restated. The GABA transporter.** (a) Correct the irreversibility flag of `MAR04691` and `MAR09613` (V2)?
  It acts on every gene in the two rules. (b) Build an efflux as a second reaction (V1)? If so, for which
  condition and on which gene, given what each source names (table in the addition to 4.3 (c)): reversal under a
  transaminase inhibitor is shown for a carrier the abstract does not name, identified as GAT-1 (SLC6A1) only by
  its antagonist; reversal in astrocytes under glutamate uptake is named for "GAT-2 or GAT-3" (SLC6A13 or SLC6A11,
  the source not saying which) by one laboratory; GAT-3 is shown taking GABA up during evoked activity by two.
  "On SLC6A1 alone, as the sources name?" is withdrawn as a description of the sources. Under "No gene is chosen
  by analogy", whether an identification by antagonist counts as a source naming the gene, and whether "GAT-2 or
  GAT-3" names either, are the owner's to rule.
  - **Addition, 12 December 2026 (verification of the fix): the last clause of the evidence in question 3 is
    wrong on the count and on the condition.** "GAT-3 is shown taking GABA up during evoked activity by two" reads:
    GAT-3 is shown taking GABA up by two papers that share two authors (Pavlov, Walker): during evoked activity in
    vivo (Kersante et al. 2013) and in slices with GAT-1 blocked (Savtchenko et al. 2015). So the uptake during
    evoked activity rests on one paper, read as an abstract, and the two papers are not two independent
    laboratories (addition to the table in 4.3 (c)). The rest of the question stands.
- **5, restated. Rates.** Is R1 as restated (the spectrum on v5's strongly connected components, at equal rates
  and at sourced rate ranges) the next step, with equal rates kept until it reports? If rates are to enter, by node
  (R4) or by type (R3), the latter being the less physiological choice for feedback-loop proteins and needing its
  justification?
- **9, restated. Substrate inhibition.** The inhibiting edge at tyrosine hydroxylase is already in the BRENDA
  table, onto the enzyme. Should its Ki be sourced and its combination with the `substrate_of` edge be decided
  (S4, addition)? And should the same be done where a source names another enzyme?

## 7. Found on the way (recorded, not fixed; this pass edits nothing but its own files)

1. **Cytosolic tryptophan sits exactly on the currency rule's degree cutoff in Human-GEM v2.1.1.** Reproducing
   `tag_currency_metabolites` on Human-GEM alone, the 0.995 quantile of the number of reactions per metabolite is
   143, and `MAM03089c` (tryptophan, cytosol) takes part in exactly 143, so the degree rule tags it; arginine and
   L-carnitine are tagged the same way. A currency node sends nothing, so the tryptophan hydroxylase reactions
   `MAR02119` and `MAR04537` would then have no substrate that reaches them, and serotonin synthesis would not see
   tryptophan. Tryptophan is not in `NEVER_CURRENCY_NAMES`. This is not a statement about v5: the real build takes
   the degree on the joined graph, and in release v0.4's `graph_full` (history; Human-GEM 2.0.1 with other layers)
   `MAM03089c` had degree 162 and was not tagged. It has to be read on the v5 build's `is_currency` column. Tyrosine
   (133) and phenylalanine (134) are below the cutoff here.
2. **A partial agonist enters at a fixed +0.5** (`ACTION_TYPE_SIGN`); section 5.1 gives the sourced cases where
   its net effect on receptor activation is negative.
3. **The mitochondrial creatine kinase reaction `MAR08427`** has its nominal direction towards ATP, the reverse of
   the direction Wallimann et al. 2011 give that isoform (4.3 (d)).
4. **Counts that differ between places in the repository** for the mirror pairs of item 27: "15,851 such pairs" in
   `docs/preregistration.md` item 27, "15,867 such pairs" in the comments of `linear_response_encoder.py` and
   `build_physiology_graph.py`, and 15,853 mirror edges in decision 9.53. They may count different builds; no
   place says which.
5. **Item 27's "5,713 reversible Human-GEM reactions"** is the 2.0.1 count; the pinned v2.1.1 file has 5,668.
6. **The Human-GEM pin.** The brief for this pass speaks of "the pinned v2.1.1 files the code names"; on `main`
   and on this worktree the code still names v2.0.1, and v2.1.1 is pinned on the held branch `humangem-v211-ready`.
7. **Two statements of the analysis this pass would word differently.** A2's "cannot be represented" holds for
   one edge, not for two opposing edges between the same nodes (5.4). C1's "misclassifies in both directions"
   holds, but for a ring only one direction is possible (3.1).
   **Addition, 12 December 2026 (substance check, B2).** The second sentence is withdrawn as a correction of the
   analysis: on a graph whose loops share nodes both directions occur, and the analysis's wording needs no change
   (3.1, addition, item 4).

## 8. Works relied on (for the Opus steps: `docs/references.bib` entries and licences)

No licence was verified and no bib entry was built in this pass. "EPMC record" is the Europe PMC REST search
record holding the abstract, saved in the pass folder under the file name given; "EPMC XML" is Europe PMC's
full-text XML; "PubMed connector" is the connector's full-text tool, whose copies are PubMed Central author
manuscripts where marked, so a quotation from them is to be checked against the version of record before it is
quoted elsewhere. All are journal articles; reviews are marked.

| # | Work | PMID; PMCID; DOI | Copy read (file in the pass folder) | Used in |
| --- | --- | --- | --- | --- |
| 1 | Kacser and Burns 1981, Genetics 97:639-666 | 7297851; PMC1214416; 10.1093/genetics/97.3-4.639 | abstract, EPMC record `ef7188ee4c8e2ca5.txt` (full text: EPMC answered 502) | 2.2, 2.3 |
| 2 | Small and Kacser 1993, Eur J Biochem 213:613-624 | 8477732; none; 10.1111/j.1432-1033.1993.tb17801.x | abstract, `00bbd3af4ec55512.txt` | 2.2 |
| 3 | Small and Kacser 1993, Eur J Biochem 213:625-640 | 8477733; none; 10.1111/j.1432-1033.1993.tb17802.x | abstract, same file | 2.2 |
| 4 | Park et al. 2016, Nat Chem Biol 12:482-489 | 27159581; PMC4912430; 10.1038/nchembio.2077 | full text, PubMed connector (author manuscript), `pubmed_fulltext_PMC4912430_park_2016.json.txt`; abstract `833c59634d531b48.txt` | 2.2, 4.2 |
| 5 | Fernstrom and Fernstrom 2007, J Nutr 137:1539S-1547S (review, in a supplement) | 17513421; none; 10.1093/jn/137.6.1539s | abstract, `585b728aa2c68b4a.txt` | 2.2, 5.4 |
| 6 | Novak and Tyson 2008, Nat Rev Mol Cell Biol 9:981-991 (review) | 18971947; PMC2796343; 10.1038/nrm2530 | full text, PubMed connector (author manuscript), `pubmed_fulltext_PMC2796343_novak_tyson_2008.json.txt`; abstract `f4f15279c832f0e2.txt` | 3.1, 3.2, 3.3 |
| 7 | Sharova et al. 2009, DNA Res 16:45-58 | 19001483; PMC2644350; 10.1093/dnares/dsn030 | abstract, `3e3d3c35b6ff6ced.txt` (EPMC XML saved as `3a64cb1cea1bd71c.txt`, not mined) | 3.2 |
| 8 | Fornasiero et al. 2018, Nat Commun 9:4230 | 30315172; PMC6185916; 10.1038/s41467-018-06519-0 | full text, EPMC XML `9706a1ae55a0e3c1.txt` | 3.2 |
| 9 | Schwanhausser et al. 2011, Nature 473:337-342 (a corrigendum exists, PMID 23407496, not read) | 21593866; none; 10.1038/nature10098 | abstract, `4a1372a314e7efd5.txt` | 3.2 |
| 10 | Walker, Terry and Lightman 2010, Proc Biol Sci 277:1627-1633 | 20129987; PMC2871854; 10.1098/rspb.2009.2148 | full text, EPMC XML `ae32b4ca08627b2d.txt` | 3.2, 3.3 |
| 11 | Takahashi 2017, Nat Rev Genet 18:164-179 (review) | 27990019; PMC5501165; 10.1038/nrg.2016.150 | abstract, `2e4d9ebc17d381bb.txt` | 3.3 |
| 12 | Li et al. 2012, PLoS One 7:e33292 | 22428012; PMC3299767; 10.1371/journal.pone.0033292 | abstract, `af14746086b3382e.txt` | 3.3 |
| 13 | Ferrell 2002, Curr Opin Cell Biol 14:140-148 (review) | 11891111; none; 10.1016/s0955-0674(02)00314-9 | abstract, `c93a8f7d5432f2be.txt` | 3.4 |
| 14 | Urakubo et al. 2014, Biophys J 106:1414-1420 | 24655517; PMC3985500; 10.1016/j.bpj.2014.01.026 | abstract, `96e577a5a9103039.txt` | 3.4 |
| 15 | Wu, Wang and Richerson 2001, J Neurosci 21:2630-2639 | 11306616; PMC6762542; 10.1523/jneurosci.21-08-02630.2001 | abstract, `5cd5fff40c285407.txt` (PubMed Central sends no full text) | 4.3, 5.3 |
| 16 | Wu et al. 2007, Neuron 56:851-865 | 18054861; PMC2156040; 10.1016/j.neuron.2007.10.021 | abstract, `7f34ba9b6bf52472.txt` | 4.3 |
| 17 | Richerson and Wu 2003, J Neurophysiol 90:1363-1374 (review) | 12966170; none; 10.1152/jn.00317.2003 | abstract, `1a8d4f106f6de613.txt` | 4.3 |
| 18 | Savtchenko et al. 2015, Nat Commun 6:6597 | 25798861; PMC4374149; 10.1038/ncomms7597 | full text, EPMC XML `1f8c1b8867f70933.txt`; abstract `5223d79c53d9e328.txt` | 4.3, 5.3 |
| 19 | Petroff et al. 1996, Neurology 46:1459-1463 | 8628502; none; 10.1212/wnl.46.5.1459 | abstract, `d48e9802d3808165.txt` | 4.3 |
| 20 | Machler et al. 2016, Cell Metab 23:94-102 | 26698914; none; 10.1016/j.cmet.2015.10.010 | abstract, `493b6d9b148f468c.txt` | 4.3 |
| 21 | Wallimann, Tokarska-Schlattner and Schlattner 2011, Amino Acids 40:1271-1296 (review) | 21448658; PMC3080659; 10.1007/s00726-011-0877-3 | full text, EPMC XML `d28f4702ba6e4e4b.txt`; abstract `483cfb14b4a5165a.txt` | 4.3 |
| 22 | Burris et al. 2002, J Pharmacol Exp Ther 302:381-389 | 12065741; none; 10.1124/jpet.102.033175 | abstract, `d439ef054a6f6385.txt` | 5.1 |
| 23 | Kikuchi et al. 1995, J Pharmacol Exp Ther 274:329-336 | 7616416; none; 10.1016/s0022-3565(25)10600-9 | abstract, `d27d19ccee31e786.txt` | 5.1 |
| 24 | Rollema et al. 2007, Neuropharmacology 52:985-994 | 17157884; none; 10.1016/j.neuropharm.2006.10.016 | abstract, `25f9e3e75c82e6aa.txt` | 5.1 |
| 25 | Kaila et al. 2014, Nat Rev Neurosci 15:637-654 (review) | 25234263; PMC4294553; 10.1038/nrn3819 | abstract, `4dc6608966bd30c5.txt` | 5.2 |
| 26 | Reed, Lieb and Nijhout 2010, Bioessays 32:422-429 (review) | 20414900; none; 10.1002/bies.200900167 | abstract, `3bb4011ee1cadec0.txt` | 5.4 |
| 27 | Badawy and Williams 1982, Biochem J 206:165-168 | 6127072; PMC1158564; 10.1042/bj2060165 | abstract, `937b7fd2cebf6b3b.txt` | 5.4 |
| 28 | Quinsey, Luong and Dickson 1998, J Neurochem 71:2132-2138 | 9798939; none; 10.1046/j.1471-4159.1998.71052132.x | abstract, same file | 5.4 |
| 29 | Bezprozvanny, Watras and Ehrlich 1991, Nature 351:751-754 | 1648178; none; 10.1038/351751a0 | abstract, `2051d0578ceac509.txt` | 5.5 (not relied on for a conclusion) |
| 30 | Vijayraghavan et al. 2007, Nat Neurosci 10:376-384 | 17277774; none; 10.1038/nn1846 | abstract, `57a1c275da189666.txt` | 5.5 (not relied on for a conclusion) |
| 31 | Heja et al. 2009, PLoS One 4:e7153 | 19777062; PMC2744931; 10.1371/journal.pone.0007153 | abstract, PubMed connector, read 12 December 2026 by the substance check and by the fix pass (quotations saved in the scratchpad, `FIX-SETTLE-LOOPS/pubmed_abstracts_fix_pass.md`); added 12 December 2026 | 4.3 (c), addition |
| 32 | Heja et al. 2012, BMC Biol 10:26 | 22420899; PMC3342137; 10.1186/1741-7007-10-26 | abstract, PubMed connector, read 12 December 2026 by the substance check and by the fix pass (quotations saved in the scratchpad, `FIX-SETTLE-LOOPS/pubmed_abstracts_fix_pass.md`); added 12 December 2026 | 4.3 (c), addition |
| 33 | Kersante et al. 2013, J Physiol 591:2429-2441 | 23381899; PMC3678035; 10.1113/jphysiol.2012.246298 | abstract, PubMed connector, read 12 December 2026 by the substance check and by the fix pass (quotations saved in the scratchpad, `FIX-SETTLE-LOOPS/pubmed_abstracts_fix_pass.md`); added 12 December 2026 | 4.3 (c), addition |

**Notes on standing.**

- Works 1 to 3 share an author, so for Q2 the independent second source is work 4 (near-equilibrium steps and
  substrate saturation) with work 5 for the brain's precursor-sensitive steps.
- Work 5 is a review printed in a journal supplement; whether that supplement was refereed was not checked. Its two
  uses are each paired with an independent source: sensitivity of catecholamine synthesis to tyrosine with work 27,
  substrate inhibition by tyrosine with works 26 and 27.
- Works 15 to 17 are one laboratory; work 18 is the independent one, agreeing on the resting equilibrium and
  disagreeing on reversal during network activity. That disagreement is recorded in 4.3 (c), not settled.
- Works 20 and 21 each stand alone for their case (lactate, creatine kinase); both cases are marked as one-source
  in 4.3 (d).
- Work 22 and work 23 come from the same company; work 24 is the independent second source for the partial-agonist
  behaviour, on another compound and receptor.

**Read and not relied on**: Fernstrom 2013 (PMID 22677921, abstract, `738031800893afcc.txt`); Lovatt et al. 2012
(PMID 22421436, abstract, `20f4a51b8becc5f9.txt`). **Found without an abstract, so not read**: Griffith 1968 (PMID
5727239); Wallimann et al. 1992 (PMID 1731757). **Searched and not found in Europe PMC**: Thron 1991 on the secant
condition; the condition is derived and checked in this record instead (K4, K8). **Cited through the repository
and not re-read here**: Düsterwald et al. 2018 (PMID 30260315), the constants source of `membrane_potential.py`; the
sources of decision 9.127.

**What no source read settles**, gathered: the flux shares of each pool's consumers (2.2); reversal of the GABA
transporter in people at therapeutic exposure (4.3 (c)); the resting direction of lactate dehydrogenase and the
monocarboxylate carrier per cell class (4.3 (d)); whether any study medication throws a biochemical switch at a
therapeutic exposure (3.4); where brain tyrosine sits relative to the peak of tyrosine hydroxylase's curve, and the
human enzyme's Ki (5.4); a second source for the IP3 receptor's and the prefrontal cases (5.5); and, since no v5
graph exists, every count this record would have liked to take on it (the at-risk negative cycles of R1 first).

**Addition, 12 December 2026 (after the checks).**

- **Three works added to the table above** (31 to 33), read as abstracts through the PubMed connector by the
  substance check and again by the fix pass; the count in section 1 becomes 33 works, 27 from abstracts. Heja et
  al. 2009 and 2012 are one laboratory; Kersante et al. 2013 is independent of it and of works 15 to 18.
- **Work 6**, Novak and Tyson 2008, is now also relied on in 3.2 (addition) for its sentence on protein
  degradation; work 5's abstract in 5.4 (addition) for phenylalanine; work 18's full text in 4.3 (c) (addition).
- **No quotation or citation of the original text was changed.** The quotations the additions introduce are from
  works 4, 5, 6, 15 and 18 in the saved copies named in the table, and from works 31 to 33.
- **What no source read settles, added to the list above:** the half-lives of the proteins in the body's feedback
  loops (3.2); the size of pool changes under complete gene losses, and free energies of reactions in brain (4.2);
  which carrier reverses under vigabatrin, by name (4.3 (c)); the Ki of tyrosine at human tyrosine hydroxylase and
  what BRENDA's phenylalanine record reports (5.4). "The at-risk negative cycles of R1" reads "the spectrum on the
  strongly connected components (R1, restated)".
- **Addition, 12 December 2026 (verification of the fix): work 33 is not independent of work 18.** "Kersante et
  al. 2013 is independent of it and of works 15 to 18" reads: Kersante et al. 2013 (work 33) is independent of
  Heja's laboratory (works 31 and 32) and of works 15 to 17; it shares two authors, Pavlov and Walker, with work 18
  (Savtchenko et al. 2015), and is not independent of it. The author lists are in the addition to the table in
  4.3 (c). The table row of work 33 and the count of works are not changed.

## 9. Status

Finished on 12 December 2026 (progress log, last step). Not checked by a second pass. Owed to Opus: the
`docs/references.bib` entries and licence verification for the works of section 8, and the mechanical recheck of
quotations (this pass's own check, `check_quotations.py`, found every quotation of 20 characters or more in a saved
copy or a repository file, except the one sentence quoted from this pass's brief). Owed before the record is
committed: its registration in `configs/documentation_registry.json`, which this pass does not edit.

**Addition, 12 December 2026.** Checked since by two passes: mechanical
(`settle_loops_reversal_and_sign_2026-12-12.mech.md`, Opus, one blocking finding) and substance
(`settle_loops_reversal_and_sign_2026-12-12.check.md`, Fable, four). The five blocking findings are applied above as
dated additions by a pass on Fable 5.2; each is logged in `settle_loops_reversal_and_sign_2026-12-12.fix.progress.md`.
The twenty non-blocking findings are not applied. The additions have not themselves been checked by a second pass.
Still owed to Opus as before, now also for works 31 to 33 and for the quotations the additions introduce.

**Addition, 12 December 2026 (verification of the fix).** The verification of the additions
(`settle_loops_reversal_and_sign_2026-12-12.recheck.md`, Fable) found the five findings met and one fault the fix
introduced: Kersante et al. 2013 and Savtchenko et al. 2015 were counted as two independent laboratories, and they
share two authors. It is corrected by the three paragraphs headed "Addition, 12 December 2026 (verification of the
fix)", in 4.3 (c), question 3 of 6.5 and section 8, by a pass on Fable 5.2 (`claude-fable-5-2`) whose log is
`settle_loops_reversal_and_sign_2026-12-12.fix2.progress.md`. No line was edited or removed, and no quotation was
added or changed.
