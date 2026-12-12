<!-- A record: corrected by a dated addition, not by an edit. -->

# Loops, rates, reversal and state-dependent sign: four questions of the as-decided settle-point analysis

**Pass SETTLE-LOOPS (queue item 11), 12 December 2026.** Research, run on Fable 5.2 (`claude-fable-5-2`), as
`CLAUDE.md` ("Models") asks. Nothing here is ruled, registered or built; it proposes options for the owner.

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

**Literature.** 34 Europe PMC records and 7 full texts, listed in section 8. Routes: Europe PMC's REST service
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
  systems none of which is brain: "metabolite concentration exceeding K_m for roughly two-thirds of sites in each
  case" (Park et al. 2016, full text; E. coli, yeast and the mouse kidney line iBMK). So e is below 0.5 at about two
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

### 3.2 The rates themselves (measured)

| Process | Value | Where measured | Source (copy read) |
| --- | --- | --- | --- |
| mRNA decay | "Median estimated half-life was 7.1 h and only <100 genes ... showed half-life less than 1 h", 19,977 genes | mouse embryonic stem cells | Sharova et al. 2009 (abstract) |
| brain protein turnover | "a median lifetime of 8.12 days and an average of 10.7 days"; cortex lifetimes "from ~1 day to several hundred days, albeit most were between 3 and 13 days", about 3,500 proteins | mouse brain in vivo | Fornasiero et al. 2018 (full text) |
| mRNA against protein | half-lives measured for more than 5,000 genes; "corresponding half-lives showed no correlation" | mouse fibroblasts | Schwanhausser et al. 2011 (abstract; no numbers quoted from it) |
| pituitary-adrenal loop | interpulse interval "between 47.2 and 54.6 min"; model delays of 9.4 to 15 min | rat, with a model | Walker, Terry and Lightman 2010 (full text) |
| known oscillators' periods | glycolysis 2 min; Ca2+ and IP3 "> 1 s"; NF-kB "about 2 h"; p53 and Mdm2 5 h | various cells | Novak and Tyson 2008, Table 1 (full text) |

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
  pituitary-adrenal system, since they occur in response to a constant level of CRH drive": "the combination of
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
So "which systems are bistable at the labels' exposures" has no sourced member beyond the membrane, which the claim
excludes. What can be said without a source is structural (result 2): a switch needs a positive loop with gain
above 1 at some state, its folds do not move with the rates, and decision 9.81's owed count of positive-feedback
cycles on v5 is the list of candidates.

### 3.5 What it implies for C1, C2 and C3

- **C1 (stability at equal rates): narrowed, and its usual direction given.** Unaffected by rates: every
  two-node loop, every fold, every switch's middle state, every positive ring. Affected: negative loops of three or
  more nodes whose loop gain at the state passes sec(pi/n)^n. For a ring, equal rates are the worst case, so the
  model's error is to call an oscillation the body's rates would damp; with the rate ratios of 3.2 the body's
  threshold for a three-node transcriptional ring is in the thousands. How many such loops a v5 graph has at its
  sourced or initial gains is a count nobody has taken (section 6, option R1).
- **C2 (where a jump lands): stands.** The location of a fold is rate-free; the basin a jump enters is not. It
  bites only where a fold lies inside the exposures read, for which no sourced case was found (3.4).
- **C3 (an oscillating level read at its midrange): re-aimed.** On what was read the rule will seldom fire for a
  real oscillator, and when the plain iteration fires it on a two-node loop the cycle is the iteration's (3.1). The
  physiological departure is the reverse one: systems that oscillate in the body (clock, pituitary-adrenal loop)
  are read as steady, and for labels that reflect period, phase or pulsatility the steady reading has no such
  quantity.

