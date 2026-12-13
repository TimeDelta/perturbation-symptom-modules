# Products and ratios at the settle point: which steady-state relations multiply or divide, and how far the study's perturbations move both factors (settle-point question Q1)

> **What this is.** The Fable pass SETTLE-PRODUCTS of the queue of 12 December 2026 (queue item 9). It answers question 1
> of section 4 ("Needs a Fable pass") of `settle_point_as_decided_2026-12-08.md`: "Products and ratios (A1). Which
> steady-state relations in the graph are products or ratios (enzyme and substrate, modulator and ligand,
> conductance-weighted potential), and how far the study's perturbations move both factors at once." It is also the
> evidence asked for by draft decision 9.168 ("Each row of the operator table is decided after its Fable question"): for
> each row of the operator table of `non_sum_aggregators_2026-12-09.md` (section 1.1), whether the steady-state relation
> is a sum, a product, a ratio or another form, with sources.
>
> **Model.** Fable 5.2 (`claude-fable-5-2`), checked before any work. Research under CLAUDE.md, "Models".
>
> **It rules nothing.** It proposes options for the owner (section 6). It edits no decision row, registration, config,
> code or study-sheet text. Licences are not verified here and no `docs/references.bib` entry is written: both are Opus
> work, and section 8 lists every work relied on with its identifiers and the copy read.
>
> **Status of the pass.** See section 9 ("What was not done") before relying on it.
>
> **Corrected on 12 December 2026 after its two checks** (`settle_products_and_ratios_2026-12-12.mech.md`, mechanical;
> `settle_products_and_ratios_2026-12-12.check.md`, substance; fix log
> `settle_products_and_ratios_2026-12-12.fix.progress.md`). Six blocking findings were applied in place. Four statements
> of the first version are withdrawn: that rows 1 and 2 rest on two independent sources (Hackett et al. assume the law
> they were cited as measuring); that measured saturation shows a 50 per cent loss of a pool's only consumer has no
> steady state (it is a conditional derivation, and the source excepts clearing enzymes); that the minimum for
> complexes rests on three independent measurements, and that minimum, product and sum agree whenever one member is
> perturbed (the minimum is inferred from K3, and they agree only for a complete loss or a tie at rest); and that a
> modulator "is not a factor on the output" as something read (it is conditional on the kind of modulator, which is not
> sourced). The checks' non-blocking findings are not applied here.
>
> **Addition of 12 December 2026, after the verification of the corrected text**
> (`settle_products_and_ratios_2026-12-12.recheck.md`, finding R1; log
> `settle_products_and_ratios_2026-12-12.fix2.progress.md`). The record is append-only from here, so the lines above
> stand as written and are corrected by this addition. "they agree only for a complete loss or a tie at rest" is too
> wide: read it as "they agree only for a complete loss, or a fall from a tie at rest". A rise of one member from a
> tie separates the forms (about no change under the minimum, the full fraction under the product). Sections 4.3 and 5
> carry the same addition.

**Three kinds of statement, kept apart.**

- **Measured**: a source read in this pass reports it. The source is named with what was read (abstract or full text).
- **Derived**: algebra on a stated law, written out here and checked by
  `settle_products_and_ratios_2026-12-12_checks.py` (output `settle_products_and_ratios_2026-12-12_checks.txt`; check
  ids K1 to K8). A derivation shows what a law implies, not that the law holds at a given node.
- **Not settled**: no source read here decides it. Each is listed with what would decide it.

**What was read in the repository** (worktree `fable-queue-1212` at `551e61aa`, read only): sections 0, 1 (A1 to A13),
2 and 4 of `settle_point_as_decided_2026-12-08.md`; D1 to D4 of `..._departures.md`; C2, C15 and C17 of
`..._open_choices.md`; rows 9.81, 9.118, 9.157, 9.167, 9.168, 9.170 and 9.171 of `docs/open_decisions.md`; amendment item
37f of `docs/preregistration.md`; `non_sum_aggregators_2026-12-09.md` (sections 0, 1, 2, 7), its `_math` file (sections
0, 6, 7) and the headings of its `_design` file; `grouped_learned_parameters_2026-12-09.md` (sections 0, 1, 5);
`docs/nonlinearity_inventory.md` section 1; the head of `mechanistic_pathway_learning/graph/membrane_potential.py`.

**No v5 graph exists** (`data/processed` is empty on this machine), so nothing here is a measurement on the current
graph. Counts of reactions are taken on the Human-GEM model file itself (section 3, row 1), with its version named.
Counts quoted from `docs/nonlinearity_inventory.md` were taken on a v4 build on 21 October 2026 and are history.

**A wording note.** "Compound" stands for the word the owner asked not to be used; file names keep it.

## 1. The answer in brief

**Which relations are products or ratios.** In every source read, the law of a single process is a product of what the
process requires, and the settled level of a shared quantity is a ratio, because it is the balance of such products.
A sum is the law of parallel routes only, and the first-order form of everything else. By row of the draft operator
table of 9.168 (section 3):

| Row | Node and in-edges | Steady-state relation | Rests on |
| --- | --- | --- | --- |
| 1 | reaction <- catalysts | product with the rest of the rate; sum over alternative catalysts; an 'and' follows row 7 | one mechanism (full text); a yeast flux study that assumes the same law and reports it adequate for half of 56 reactions is not a second source for the form |
| 2 | reaction <- substrates | product of one factor per co-substrate under independent binding; other mechanisms keep the product numerator and change the denominator; never one shared site over co-substrates | the same mechanism (full text); derivation K7 |
| 3 | reversible reaction | product of capacity, saturation and a driving-force term that is a difference | two abstracts sharing an author |
| 4 | reaction <- regulators | **product of one factor per regulator**, where the draft has a sum within the group | a mechanism (full text); derivation K8 |
| 5 | protein | amount times activity; a modulator of affinity acts on a ligand's constant, so for it a product holds only at low ligand occupancy; a modulator of efficacy multiplies the output; which a given modulator is, is not sourced | derivation K4 (the pass's own); one review abstract on another receptor class |
| 6 | cyclase <- conditional G beta gamma | product inside one of two routes | one abstract; decision 9.97's own records |
| 7 | complex <- members | **close to a minimum** under tight binding, a product for weak binding; **inferred**, not measured | derivation K3; indirect support from two measurements of the degradation of unpartnered subunits (a subset of subunits) and one of proportional synthesis |
| 7b | set <- members | sum with shares | inferred |
| 8 | receptor node <- expression, ligand | product for the stimulus; the response saturates in that product (spare receptors) | one abstract; derivation K5 |
| 9 | gene <- regulators | ratio of binding weights; a product for independent regulators; the logic is per promoter | two theory abstracts sharing authors |
| 10 | pool | balance; solved for the level, a ratio (production over clearance) | derivation K1; measurements of section 4 |
| 11 | membrane potential | ratio (conductance-weighted mean) plus a pump term | derivation; the repository's held source |
| 12 | compound's node | ratio (free fraction); balance against dosing | inferred; question 10's pass |
| 13 | seed | product (a lost requirement stops the process) | rows 1, 2, 4 |
| 14 | two ligands at a node | ratio at one site, product at separate sites; at a synapse a slowly dissociating competitive blocker acts nearer a product | one review abstract; derivations K9 |
| 15 | pH gate | factor on activity | inferred |

**How far the study's perturbations move both factors at once.** Far, at the perturbed step itself. The first factor is
at -1 for every gene loss and at about -0.65 to -0.85 for the compound classes with measured occupancy in people
(serotonin transporter 76 to 85 per cent; monoamine oxidase A 74 per cent; D2 65 to 80 per cent). The second factor,
the level of what the blocked step consumes, then moves by a multiple of rest: five times for extracellular dopamine
without its transporter (mouse), up to three and a half times for serotonin under reuptake inhibition (rat, weeks). With
those sizes a sum and a product differ in sign at the reaction node (+1.7 against -0.30 at unit slopes), and the pool's
own rise is a ratio that a first-order sum understates severalfold (+0.8 against +4.0 at an 80 per cent block of a
pool's only first-order consumer). Away from the perturbed step the factors mostly do not move together: co-substrates
held as currency nodes, a blocker against a ligand of low resting occupancy (-0.784 as a ratio against -0.800 as a
product), a small pore's share of the resting conductance, a complex that loses one member completely. The count on
the study's own perturbations needs the v5 graph and was not taken.

**For departure A1.** Confirmed by physiology; extended to gene nodes and to regulators of one node; narrowed in four
places where sum, product and ratio agree, one of them under a condition (section 5); sized where it is large. Two rows
of the draft table are answered conditionally, neither by a source that measures the relation. For the complex, whose
"min or product" the draft leaves open, tight binding gives a minimum (derived, K3); the sources read do not decide
it, and the two differ even at a single member wherever a member is held in excess. For a modulator, which the draft
enters as a factor: a modulator of affinity acts on the ligand's constant and a product overstates it at high ligand
occupancy (derived, K4); a modulator of efficacy multiplies the output and the product holds; which a given modulator
is, is per compound and not sourced. One of the draft's options (a shared site over co-substrates) is no mechanism's
law.

**How firm this is.** The pass read one full text; every other source was read as an abstract, because the full-text
service was failing (section 9). The substance check then read three more full texts (Hackett et al. 2016, Park et
al. 2016, Ishikawa et al. 2017), and each took something away from what its abstract had been cited for; the
corrections are in place above and below. The works still read only as abstracts may do the same. The forms attributed
to those are derived here and checked numerically, not quoted from their equations. The product form of rows 1 and 2
rests on one mechanism paper. Nothing was measured on a graph. A mechanical check and a substance check have read the
first version; no check has read this corrected one.

## 2. Where products and ratios come from: rate laws multiply, and balances of them divide

This section is the frame the row-by-row answers use. It is derived, from laws that section 3 sources.

**A rate law is a product.** A reaction's rate is its catalyst's amount times a saturation term for each thing that
must be bound, times a term for each regulator (section 3, rows 1, 2, 4). A current through a pore is a conductance
times a driving force (row 11). A receptor's stimulus is receptor number times occupancy (row 8). These are local laws:
each is a statement about one process, and each is a product of the factors the process requires.

**A settled level is a balance of rate laws, and solving a balance for the shared quantity gives a ratio.** Three cases
cover every ratio the brief names:

- *A pool.* Production equals consumption. With a consumer v = E k S, the level is S = J / (E k): production over
  clearance capacity. In fractional units, 1 + y_S = (1 + y_J) / (1 + y_E).
- *A binding site.* Binding equals unbinding for each ligand at once. The occupancy of ligand A is
  (A/K_A) / (1 + A/K_A + B/K_B): each ligand's term over one shared denominator (row 14).
- *The membrane potential.* The currents sum to zero: sum_k g_k (V - E_k) = 0, so V = sum_k g_k E_k / sum_k g_k (row
  11). Each current is a product; the potential that balances them is a ratio.

So products and ratios are not two unrelated kinds of relation. **The products are the rate laws; the ratios are what
their balances give.** This matters for the design in one way: a ratio can be written as a closed-form operator at a
node (the draft table's SITE and the conductance law), or it can be left to the fixed point of a balance node and
product nodes (the draft table's pool balance with product-form reactions). The two are the same physiology where both
are exact; they differ in what the graph has to hold (section 6, option 3).

**What a sum is exact for.** Parallel processes that do not need each other add: two isozymes' fluxes into one pool,
two production routes, two currents. And every law above is a weighted sum to first order around rest. So a sum is the
exact operator for parallel routes, and the first-order form of everything else. This is the as-decided analysis's
result S0, and nothing read here changes it.

**The size of what a sum misses** (derived; K1, K2). Two numbers recur below.

- At a product node with factors moved by x and y, the sum misses the cross term x y. With x = -0.8 (a target 80 per
  cent blocked) and y = +1 (its substrate doubled), the product gives -0.6 and the sum +0.2: the opposite sign.
- At a pool whose consumer is inhibited by a fraction f, where that consumer carried a share phi of the pool's
  clearance, the exact change is 1/(1 - f phi) - 1 and the first-order value is f phi. At phi = 1: +1.0 against +0.5 at
  f = 0.5; +4.0 against +0.8 at f = 0.8; +9.0 against +0.9 at f = 0.9; no steady state at f = 1. If the consumer is
  saturable with elasticity e at rest, the change is f/(e - f), and no steady state exists once f reaches e (K1): at
  e = 0.5 a 50 per cent inhibition already has none. This is a statement about one law: a fixed input and one
  irreversible consumer. Whether a real consumer sits at such an e, and whether its input stays fixed as the pool
  rises, is not shown by any source read (row 2).

The second is the larger in practice, and it is a ratio: **the place where a product law's error shows most is the
level of the pool behind an inhibited or lost step**, because there the perturbation itself moves the second factor.
Section 4 gives the measurements.

## 3. The operator table of draft decision 9.168, row by row

Rows are those of `non_sum_aggregators_2026-12-09.md`, section 1.1. For each: the form of the steady-state relation,
what is measured, what is derived, what no source read settles, and what follows for the row. "Abstract" or "full text"
says what was read; section 8 gives identifiers and saved copies.

### Row 1. `reaction` <- `catalyzed_by` (the catalyst group, read by the gene rule)

**Form.** The rate is proportional to the catalyst's amount: a **product** of the catalyst factor with everything else
in the rate law. Across alternative catalysts ('or') the rates **add**: a sum over routes, each route a product. Within
one catalyst made of several gene products ('and'), the catalyst's amount is the amount of the assembled complex: row 7's
question.

- **Assumed in a flux study, and adequate for about half of its reactions; not an independent measurement of the
  form.** Hackett et al. 2016 (abstract) measured enzyme and metabolite concentrations and fluxes "across 25
  steady-state yeast cultures" and "assessed the extent to which flux can be explained by a Michaelis-Menten
  relationship between enzyme, substrate, product, and potential regulator concentrations"; such a relationship is the
  enzyme amount times a saturation term. The abstract does not say how far. The full text (read by the substance check
  through the PubMed connector, PMC5414049, and re-read for this correction in the check's saved copy) says the form
  was assumed: "For all reactions, we applied a reversible Michaelis-Menten rate law that assumes random-order enzyme
  mechanism and competitive binding of substrates and products", written as "an extended form of the convenience
  kinetics rate law", that is, the law of Liebermeister and Klipp below. The data sufficed "for 56 reactions", and "For
  50% of the reactions, Michaelis-Menten kinetics explained much of the physiological flux variation" (R squared above
  0.35); 17 reactions were fitted without a regulator and 29 needed one. No other form (a sum, another mechanism) was
  compared. So this study shows that the assumed product form is adequate, at a low bar, for part of yeast central
  metabolism; as to the form it is the same source as the mechanism below, not a second one. Its rate law sums the
  isoenzymes' capacities (enzyme concentration times catalytic constant, summed over isoenzymes), which is row 1's
  'or' as a sum over routes, again by assumption. It is yeast, not human brain; no comparable human measurement was
  read.
- **Derived from a mechanism.** Liebermeister and Klipp 2006 (full text): every form of their rate law carries the
  enzyme concentration E as a prefactor; for an irreversible reaction with unit coefficients their equation 11 reads,
  in plain notation, v(a,0) = E k+cat prod_i a~_i/(1 + a~_i), a~ being a concentration over its constant (a rendering
  of the equation, not a quotation).
- **What 'and' and 'or' mean in the source model.** Not settled by a source read here: the reconstruction protocol
  (Thiele and Palsson 2010) and the Human-GEM paper (Robinson et al. 2020) were read as abstracts, which say nothing
  on gene rules, and are not relied on (section 8); their full texts were not read. The reading used in the draft table
  ('or' for isozymes, 'and' for subunits of one enzyme) is the convention of genome-scale reconstructions, and Human-GEM's
  own documentation is the place to confirm it.
- **How many reactions this row covers** (counted on the model file, not on a graph; `tools/humangem_counts.py` in the
  pass folder). Human-GEM v2.1.1 (the copy held at `data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy`, SHA-256
  `daee00ca…c5a904`; this worktree's fetch script still pins v2.0.1): 12,748 reactions, of which 5,002 have no gene rule,
  3,360 one gene, 3,673 'or' only, 584 'and' only and 129 both. For comparison v2.0.1: 12,877; 5,101; 3,366; 3,713; 577;
  120. So the minimum-or-product question of an 'and' touches 713 reactions of v2.1.1, and the route shares of an 'or'
  touch 3,802.
- **Not settled.** The route shares among isozymes (each isozyme's share of the flux at rest). No source read gives
  them; the question is in `grouped_learned_parameters_2026-12-09.md`, section 5, item 4.

**For the table.** Confirmed: product with the rest of the rate law; routes for 'or'. The 'and' follows row 7.

### Row 2. `reaction` <- `substrate_of`, `cosubstrate_of`

**Form.** Co-substrates of one reaction are all required, so the numerator of every textbook mechanism is their
**product**. The mechanisms differ in the denominator.

- **Derived from mechanisms** (Liebermeister and Klipp 2006, full text). If substrates bind in any order and "the
  binding energies of individual reactants do not depend on other reactants already bound to the enzyme", the rate
  factorises into one Michaelis-Menten factor per substrate (their equation 11): exactly the draft table's one FACTOR
  per substrate edge. For ordered and ping-pong mechanisms "the denominators contain mixed terms between substrates and
  products, and in the ping-pong kinetics, the term +1 is missing", so the rate does not factorise. Their comparison on
  sampled constants: "erroneously choosing convenience kinetics instead of the other kinetic laws is just as risky as a
  wrong choice between the two other mechanisms."
- **How much the mechanism matters** (derived; K7). With both substrates at their half-saturation, halving one gives
  -0.333 under independent binding and -0.250 under ping-pong; halving one while doubling the other gives -0.111
  against -0.143. At a tenth of half-saturation: -0.476 against -0.323, and -0.040 against -0.192. A complete loss of
  either substrate gives -1 under both. So the choice of mechanism changes sizes by tens of per cent away from rest and
  never the complete-loss value.
- **The table's second option, one SITE over the substrates, is not the law of co-substrates.** A shared denominator
  with an additive numerator is the law of ligands that compete for one site (row 14). Co-substrates do not compete:
  each must be bound. Under a SITE with an additive numerator, losing one of two co-substrates leaves the rate above
  zero; under every mechanism above it is zero. A shared denominator over substrates is physiological in one other
  place: **alternative substrates of one enzyme**, which compete for it. Those are different reactions sharing a
  catalyst, and the graph has no edge between them (the as-decided analysis's A7: "Shared enzyme capacity is not
  represented").
- **Measured: where enzymes sit on their curves, and what that does not show.** Park et al. 2016 (abstract), measuring
  absolute concentrations in E. coli, yeast and a mammalian cell line: "most substrate (but not inhibitor)
  concentrations exceed the associated enzyme binding site dissociation constant (Km or Ki)." The full text (read by
  the substance check through the PubMed connector, PMC4912430, and re-read for this correction in the check's saved
  copy) qualifies the sentence four ways. The concentration exceeded the constant "for roughly two-thirds of sites in
  each case". "the ubiquitous cofactors ATP, NAD+, and NADPH were almost always saturating": these are the currency
  species whose nodes the model holds (4.3). "Central carbon metabolite concentrations were often near" their
  constants. And "the concentrations of the substrates of degradative enzymes (e.g. of nucleotide catabolism) were
  typically below" them: "Such pathways are presumably useful only when substrate concentrations rise." The mammalian
  line is immortalised baby mouse kidney cells, each cell type "grown in nutrient-rich conditions including high
  glucose". So "at least half saturated at rest" (e below 0.5, where a rise in the substrate moves the rate little and
  a fall moves it more) is measured for about two thirds of sites in three cultured cell types, led by the cofactors
  the model does not move; for the substrate edges that do move it is "often near" half; and for degradative enzymes,
  the class a pool's clearing consumer belongs to, the source reports the reverse (e above 0.5).
- **What this means for K1.** K1's algebra stands as a conditional derivation: with a fixed input and one irreversible
  saturable consumer, no steady state exists once the inhibited fraction f reaches e. **It does not follow from Park et
  al. that a 50 per cent loss of a pool's only consumer has no steady state**, and the record does not say so: the
  source excepts clearing enzymes, and the saturated sites it reports are mostly ones the model holds. The record's
  own reading of Kacser and Burns (4.2) needs the opposite condition: a heterozygote keeps its flux through a doubled
  saturation term only if that term is below one half at rest, that is, e above 0.5. Under e below 0.5 with a fixed
  input most heterozygotes would have no steady state, which is not what Kacser and Burns' abstract gives as the common
  case. The two are reconciled where the conditions of K1 fail (an inference, not a sourced statement): the input is
  not fixed, since product inhibition and reversibility lower production as the pool rises, and near equilibrium the
  driving-force term of row 3 gives a high elasticity even at a saturated site. Hackett et al.'s full text bears on
  the same point from yeast data: "If enzymes were running near" their maximal rate "in all conditions, the only way to
  control flux would be through enzyme concentrations", where they found metabolite concentrations the larger
  influence. Which consumers of which pools sit at low e in brain is not settled here; the sibling pass on resting
  concentrations (`saturation_resting_concentrations_2026-12-12.md`) is the place for brain values.
- **The exponent.** In Liebermeister and Klipp's law "the stoichiometric coefficients ... appear as exponents in the
  numerator". That is a property of their mechanism (each copy binds independently), not a measurement. No source read
  here shows that the kinetic order of an enzyme-catalysed reaction equals its coefficient, and for the lumped
  reactions of a genome-scale model it cannot in general: 932 reactions of Human-GEM v2.1.1 have a left-side coefficient
  other than 1. **Not settled.**

**For the table.** FACTOR per substrate is the form with a stated mechanism behind it and is exact for independent
binding; it is an approximation for ordered and ping-pong enzymes, of a size K7 shows. The SITE option of this row
should be dropped for co-substrates (section 6, option 2).

### Row 3. Reversible `reaction` <- `product_opposes`

**Form.** A **product of three terms, one of which is a difference**. Noor et al. 2013 (abstract): "we decompose the
reversible Michaelis-Menten equation into three terms, each with a clear physical meaning: catalytic capacity,
substrate saturation and thermodynamic driving force." The driving-force term is one minus the ratio of the reaction
quotient to the equilibrium constant, so it changes sign where the net flux reverses. Liebermeister, Uhlendorf and
Klipp 2010 (abstract) give "a family of reversible rate laws for reactions with arbitrary stoichiometries and various
types of regulation, including mass-action, Michaelis-Menten and uni-uni reversible Hill kinetics as special cases".

- **Derived.** For one substrate and one product at one site, the reversible law is the draft table's SITE with a signed
  numerator. For several substrates, the one-site form is again an approximation of the kind row 2 describes.
- **Measured: how near equilibrium reactions sit.** Park et al. 2016 (abstract): "In glycolysis, we find that free
  energy is partitioned so as to mitigate unproductive backward fluxes associated with ΔG near zero." Reactions near
  equilibrium are those whose driving-force term moves most for a given change in a concentration.
- **Not settled here.** Which law per reaction, and the resting reverse-to-forward ratio. Reversal under the study's
  perturbations is question 6 of the same list (pass SETTLE-LOOPS). By bounds, 5,668 of Human-GEM v2.1.1's 12,748
  reactions are reversible; a bound is a modelling constraint, not a measured ratio.

**For the table.** Confirmed in kind: the relation is not a sum. Either option of the row is a ratio; neither is sourced
per reaction.

### Row 4. `reaction` <- `activates`, `inhibits`, `regulates_release`, `redox_capacity`, `voltage_gates`

**Form.** **A product of one factor per regulator**, multiplying rows 1 to 3. This differs from the draft row, which
sums the regulators inside one group.

- **Derived from a mechanism** (Liebermeister and Klipp 2006, full text). "For each of them, we multiply eqn. (3) by a
  prefactor": d/(kA + d) or 1 + d/kA for an activator at concentration d, and kI/(kI + d) for an inhibitor. The reason
  given: "the enzyme contains binding sites for activators and inhibitors. Only those enzyme molecules to which all
  activators and none of the inhibitors are bound contribute to the reaction mechanism", with binding energies that "do
  not depend on whether other modifiers are bound". So independent regulators multiply.
- **Two activator forms, two meanings.** d/(kA + d) is an activator the enzyme needs (no activator, no rate): a FACTOR.
  1 + d/kA is an activator that adds to a basal rate: the table's ROUTES (basal plus stimulated). Which holds is per
  enzyme and regulator, and is what the row's Fable question ("which regulators are required") asks. **Not settled**
  for any given edge by what was read.
- **The inhibitor factor answers an open item of the grouped-parameters record** (its table row 2, a FACTOR of negative
  sign, for which it has no law chosen). In fractional units kI/(kI + d) becomes 1/(1 + theta x), with theta = d0/(kI + d0) the
  inhibitor site's occupancy at rest, between 0 and 1. It is positive for every x at or above -1; its pole is at
  x = -1/theta, outside the domain (K8). The draft row's caution about a pole inside the domain arises only when theta
  is set above 1, which an occupancy cannot be.
- **Sum against product among regulators** (derived; K8). Two inhibitors at theta = 0.5, each doubled: product -0.556,
  sum of edge maps -0.667. Each raised tenfold: product -0.967, sum -1.636, below the floor.
- **Competitive inhibitors** are not prefactors: they share the substrate's site and belong in its denominator (the
  SITE law, row 14). The draft table notes that BRENDA's regulators land on the enzyme's protein and substrates on the
  reaction, so the two cannot share a SITE as built.
- **`voltage_gates`.** A voltage-gated current is a product of a maximal conductance, gating variables that depend on
  the potential, and the driving force. The source for this is Hodgkin and Huxley 1952; its record carries no abstract
  and its full text was not read in this pass (section 9), so the statement rests here on the repository's own sourced
  reading that the held model's currents follow "I=g(Vm-E)" (Düsterwald et al. 2018, quoted in
  `docs/membrane_potential_constants.md`). The gating map per pore is **not settled** here.

**For the table.** The steady-state relation among independent regulators is a product, not a sum. A sum among
regulators is exact only to first order.

### Row 7. `protein_entity` of class Complex <- `member_of`; and row 1's 'and'

**Form.** For a tightly bound complex, close to a **minimum** over members; for a weakly bound one, a **product**. The
same law gives both (derived; K3). **The minimum is inferred from that law under tight binding; no source read
measures the amount of a complex when its members change together.**

- **Derived.** At binding equilibrium the amount of a two-member complex is
  ((A + B + K) - sqrt((A + B + K)^2 - 4 A B))/2 for member totals A and B and dissociation constant K. When K is far
  below the concentrations, this is min(A, B); when far above, it is A B / K. Test values from rest A = B = 1:

  | | A halved | both halved | A halved, B doubled |
  | --- | --- | --- | --- |
  | tight (K = 0.001) | -0.485 | -0.507 | -0.484 |
  | intermediate (K = 1) | -0.426 | -0.649 | -0.178 |
  | weak (K = 1000) | -0.500 | -0.750 | 0.000 |
  | minimum | -0.5 | -0.5 | -0.5 |
  | product | -0.5 | -0.75 | 0.0 |

  From this rest, where the two members are equal (a tie), a single member's loss does not tell the minimum and the
  product apart; they differ when two members move at once.
- **Derived: away from a tie they differ at a single member too.** If one member is held in excess at rest, a partial
  loss of it changes a tightly bound complex hardly at all, and a product gives the full fraction. With K = 0.001 and
  rest at A = 2, B = 1, the complex is 0.9990; halving A (to A = 1, B = 1) gives 0.9689, a change of -0.030, against
  -0.5 under a product and 0 under the minimum. (The same law as K3; the two values are not in the checks script. The
  substance check derived them in its log, step 7, and they were recomputed for this correction.) A complete loss of
  any member gives -1 under every form. Partial losses of one member are not rare in the study: a compound entered at
  an occupancy below 1 on one subunit, and a heterozygous loss.
- **Measured, and what it is a measurement of: unpartnered subunits are degraded, for a subset of subunits.** McShane
  et al. 2016 (abstract; pulse-chase proteomics in two cell types): "Many non-exponentially degraded (NED) proteins
  are subunits of complexes that are produced in super-stoichiometric amounts relative to their exponentially degraded
  (ED) counterparts", and "decay profiles can predict protein level attenuation in aneuploid cells." Ishikawa et al.
  2017 (abstract; yeast, by raising gene copy number): dosage-compensated genes "constitute approximately 10% of the
  genome and consist predominantly of subunits of multi-protein complexes", "subunit levels are regulated in a
  stoichiometry-dependent manner", with "strong evidence for compensation by ubiquitin-dependent degradation". Its full
  text (Europe PMC, PMC5266272, read by the substance check and re-read for this correction in the check's saved copy)
  limits this: "the dosage-compensated genes encoding complex subunits constitute approximately 10% of the genome,
  subunit genes constitute 33% of the yeast genome. This suggests that there are other rules to distinguish between
  the compensated subunits and the uncompensated ones". The two studies are independent of each other. Both measure
  what happens to a subunit made in excess of its partners. **Neither measures the amount of the complex as a function
  of its members' amounts**, and the case that separates a minimum from a product, two members lowered together, was
  measured by neither.
- **The one complex whose level was measured was not at a tie at rest.** Ishikawa et al. (abstract): "Indeed, we
  observed changes in the levels of a complex when its subunit stoichiometries were perturbed." In the full text: "the
  levels of the TAP-tagged version of the Rbg1–Tma46 complex decreased and increased upon an increase in RBG1 and TMA46
  copy numbers, respectively". Raising one partner's copy number raised the complex, so at rest that complex was
  limited by Tma46, with Rbg1 in excess. (The fall on raising RBG1 concerns the tagged version, with which untagged
  copies compete, so it tests no law; that reading is the substance check's and is kept as an inference.)
- **The sources disagree on whether members are in excess at rest.** McShane et al. report subunits "produced in
  super-stoichiometric amounts". Taggart and Li 2018 (abstract; ribosome profiling in unicellular and multicellular
  eukaryotes) pose the question as "whether eukaryotic cells typically produce precise amounts of subunits, or instead
  rely on degradation to mitigate imprecise production" and answer for the first: "obligate components of multiprotein
  complexes are produced in proportion to their stoichiometry, indicating that their abundances are already precisely
  tuned at the synthesis level", with "a general lack of negative feedback regulation" on subunit synthesis in yeast.
  That abstract does not say an imbalance is corrected by degradation; the first version of this record cited it as
  agreeing with the two sources above, and it sets itself against reliance on degradation. Which holds for a given
  complex decides whether rest is a tie, and so whether the minimum and the product differ at a single member.
- **Inferred.** If binding is tight, the assembled amount follows the scarcest member whatever becomes of the excess
  (K3); the degradation of unpartnered subunits is indirect evidence that binding is tight for the subunits it was
  measured in, not a measurement of the minimum. Under a product, a regulator that lowers n members by half each would
  lower the complex to 0.5^n of rest; under the minimum, to 0.5. Members of one complex are often regulated together,
  so if the minimum holds this difference is common downstream of a transcription-factor perturbation.
- **Not settled.** Whether the minimum or the product is nearer for any class of complex, by measurement. Which
  members are held in excess at rest, which a minimum needs and a product does not. Signalling complexes that form and
  dissolve (a receptor and its G protein, a kinase and its scaffold) are not obligate assemblies, and their K is not
  far below their concentrations; for them the product, or the full law above, is closer. Reactome's class Complex
  does not say which kind an entity is.

**For the table.** The draft row's open question ("min or product") is answered by derivation and not by measurement:
the minimum is the tight-binding limit (so the candidate for obligate assemblies, and for a gene rule's 'and', which
names subunits of one enzyme) and the product the weak-binding limit. A minimum has no first-order response to a
non-limiting member, which the draft record already notes; if rest has stoichiometric members every member is
limiting, and the soft form of K3 gives each a share; if a member is in excess at rest, which two of the sources
report for some subunits, it has none, and the choice between minimum and product then matters at first order for a
partial loss of that one member.

### Row 7b. Set entities <- `member_of`

**Form.** A **sum over members with shares** (parallel routes), on the same ground as row 1's 'or': alternatives that
each do the job add their contributions. **Inferred**, not sourced: no source read here measures a Reactome set. A
maximum would mean that losing any member but the most abundant changes nothing and that no dose effect exists below
it; nothing read supports that as a steady-state law. Where the consumer of the set saturates, the saturation belongs
on the consuming edge (9.167), not in a maximum.

### Row 9. `gene` <- `regulates_transcription_of`

**Form.** A **ratio of polynomials** in the regulators' concentrations, which reduces to a **product** of one factor
per regulator when they act independently. Not a sum, except to first order.

- **Derived from the thermodynamic model.** Bintu et al. 2005 (abstract): "the level of gene expression is proportional
  to the equilibrium probability that RNA polymerase (RNAP) is bound to the promoter", and "interactions of activators,
  repressors, helper molecules and RNAP are described by a single function", which it names the regulation factor. A probability of
  binding is a ratio of statistical weights. The explicit regulation factors are in the full text, which was not read
  (section 9).
- **The logic is per promoter.** Buchler, Gerland and Hwa 2003 (abstract) "show explicit schemes to implement
  regulatory logic functions of increasing complexity by appropriately selecting the strengths and arranging the
  relative positions of the relevant protein-binding DNA sequences in the cis-regulatory region". So whether two
  regulators of one gene act as AND, OR or independently is a property of that gene's regulatory DNA, not of the
  relation type. Both sources are theory, bacterial in their worked cases; the first is a review. They are not
  independent of each other (shared authors).
- **Not settled.** The law at any given human gene. The graph holds signed edges and no promoter architecture.

**For the table.** The departure A1 reaches gene nodes too: the draft row's SUM is a first-order fallback there, not
the law. Nothing in the graph's types can choose between AND, OR and independent action, so a rule by type cannot do
better than one default for all genes (section 6, option 4).

### Row 10. Metabolite-kind pools <- production and consumption edges

**Form.** A **balance**: production equals consumption. Solved for the level it is a **ratio**, production over
clearance capacity (section 2; K1).

- **Derived.** With first-order consumers the level is J / sum_k(E_k k_k). With one saturable consumer of elasticity e
  at rest, an inhibition by f raises the level by f/(e - f), and there is no steady state for f at or above e, given
  a fixed input and that one irreversible consumer (row 2 says why this is not a measured tendency).
- **Measured: this is how transmitter pools behave.** Section 4.2 gives the cases: the dopamine transporter's loss
  (Jones et al. 1998) and extracellular serotonin under reuptake inhibition (Fritze et al. 2017). For monoamine
  oxidase A, section 4 holds only an occupancy at a clinical dose (Sacher et al. 2011), with no size for the
  monoamines' rise; the degree of inhibition needed before function changes is given by no source read (section 9).
- **For the table.** The draft row's statement that a sum with weights 1/lambda and (1 - lambda)/lambda is the exact
  balance holds because the consuming fluxes are reaction nodes: the ratio then comes from the loop between the pool
  (a balance, linear in fluxes) and its consuming reaction (a product, row 1). It is exact only if that reaction is a
  product of enzyme and substrate terms. With the decided sum at the reaction, the same loop gives f phi in place of
  1/(1 - f phi) - 1. **So row 10 is right as drafted, and depends on rows 1 and 2 being products.** Which pools have
  sinks outside the graph is question 16 of the list (pass SETTLE-INTEGRATORS).

### Row 11. `VM_c` <- `driving_force`

**Form.** A **ratio**: the conductance-weighted mean of the equilibrium potentials, plus a term for any current that
is not a conductance times a driving force (the pump).

- **Derived.** Zero net current, sum_k g_k (V - E_k) + I_pump = 0, gives V = (sum_k g_k E_k - I_pump) / sum_k g_k.
- **Sourced in the repository already.** The held model computes its currents this way: "Leak currents were calculated
  using Ohm's Law, I=g(Vm-E)" (Düsterwald et al. 2018, as quoted in `docs/membrane_potential_constants.md`). The other
  textbook form, Goldman-Hodgkin-Katz, is also a ratio (of permeability-weighted concentration sums, inside a
  logarithm); the repository chose the conductance law because its constants were measured as conductances
  (the docstring of `membrane_potential.py`). Which of the two is nearer a real membrane away from rest is **not
  settled** here: a conductance is itself a function of concentration and potential under Goldman-Hodgkin-Katz.
- **Sized with the held constants** (derived; K6; one generic rodent neuron, not a cell class, with every other
  conductance and every equilibrium potential held, and the pump current and pool changes left out). Shares at rest:
  K+ 0.636, Na+ 0.182, Cl- 0.182. A full block of the K+ conductance: +39.4 mV exact against +14.3 mV linearised, a
  factor 2.75; an 80 per cent block: +23.3 against +11.5 (2.04); a 50 per cent block: +10.5 against +7.2 (1.47). For
  Na+ or Cl-, the factor is 1.22 at a full block. So the ratio matters most for the dominant resting conductance, and
  for it the linearised row understates a large block two- to threefold.
- **Not settled.** Each pore's share of its ion's conductance (not held anywhere; question 11 of the list). The factor
  for one pore is 1/(1 - f s) with s that pore's share of the total, so a pore carrying a tenth of the K+ conductance
  (s = 0.064) has a factor of 1.07 at a full block: for most single pores the linearised row is close, and the ratio
  matters for a compound that blocks many pores of one ion, or the few pores that carry most of the resting
  conductance.

**For the table.** Confirmed: a ratio. Its size depends on a quantity the project does not hold.

### Row 15. The pH gate

**Form.** A **factor** on the gated protein's activity, itself a ratio in the proton concentration (activity falling
on both sides of an optimum). **Inferred**; no source was read for it in this pass, and whether a reaction's own protons
close a loop through the gate is question 3 of the list.

### Row 5. `protein` <- `encodes`, `targets`, `cofactor_of`, and the activity group

**Form.** **Amount times activity**, each a product of its own factors; with one exception, a ligand and a competitor
at one site, which is a ratio (row 14), and one conditional refinement: an allosteric modulator of a ligand's affinity
acts on that ligand's constant and not on the output, while a modulator of efficacy is a factor on the output (below).
Which kind a given modulator is, is not sourced here.

- **Amount.** A protein's settled amount is its synthesis rate over its degradation rate constant: a ratio by the
  balance of section 2, proportional to the transcript at a fixed degradation constant. **Inferred**; the measurement
  of how far transcript, translation and degradation each set protein levels (Schwanhäusser et al. 2011) was read as
  an abstract and is not relied on (section 8); its full text was not read.
- **Activity under independent regulators.** As row 4: one prefactor per regulator, multiplied (Liebermeister and Klipp
  2006, full text).
- **A modulator and a ligand ("modulator and ligand" in the question).** What was read is one abstract, of a review of
  G protein-coupled receptors. Christopoulos and Kenakin 2002 (abstract): allosteric modulators have "a ceiling level
  to the allosteric effect", and "the agonist-bound GPCR can also form ternary complexes with other ligands or
  "accessory" proteins and display altered binding and/or signaling properties in relation to the binary
  agonist-receptor complex". "Binding and/or signaling" leaves both kinds of modulator open; the abstract gives no
  equation and does not say which kind is usual. What follows is the pass's own derivation for the first kind. In a
  ternary-complex model the modulator multiplies the ligand's affinity by a cooperativity factor alpha. **Derived** (K4): at a saturating modulator the ligand's occupancy changes by the
  factor alpha / (1 + theta0 (alpha - 1)), theta0 being the ligand's occupancy at rest. With alpha = 10: 9.2-fold at
  theta0 = 0.01, 5.3-fold at 0.1, 1.8-fold at 0.5, 1.1-fold at 0.9. So:
  - with no ligand there is no effect (the study sheet's "does nothing without its orthosteric ligand");
  - at low resting occupancy the modulator multiplies the ligand's effect, and a product is right;
  - at high resting occupancy it does almost nothing, and a product overstates it by up to the factor alpha;
  - the effect has a ceiling in the modulator's own concentration, set by alpha.

  **So for a modulator of affinity, modulator times ligand is a product only where the endogenous ligand's resting
  occupancy is low.** The exact form is the ligand's saturation factor with its constant divided by a saturating
  function of the modulator: a ratio
  inside a ratio. It needs two numbers no row of the table holds: alpha per modulator and receptor, and theta0 per
  receptor (question 3 of the list, endogenous tone). The algebra is the ternary-complex model's as stated in general
  terms in the abstract; the model's equations are in the full text, which was not read (section 9), so the formula
  here rests on the derivation, checked in K4. A modulator that changes efficacy and not affinity multiplies the
  output instead, and for it the product holds at every occupancy; which kind a given modulator is, is per compound,
  and no source read says which is the usual case.
- **The receptor class of the source is not the class of the modulator rows the repository holds.** The rows this
  worktree's `configs/curated_drug_targets.csv` marks POSITIVE ALLOSTERIC MODULATOR (70 rows, counted for this
  correction) all sit on GABA-A subunit genes: a ligand-gated channel, not a G protein-coupled receptor. No source on
  allosteric modulation of a ligand-gated channel was read, so neither K4 nor the product is sourced for those rows;
  such a source is owed (section 9). The study sheet cites the same review for the same purpose, so the gap is
  inherited and not new.
- **History, for scale.** `docs/nonlinearity_inventory.md` counted, on a v4 build on 21 October 2026, "357 entry rows at
  +0.5, 19 at -0.5, over 41" compounds for partial agonists and modulators, "33 of which have no other kind of target".

**For the table.** Product confirmed for independent regulators and for amount times activity. For a modulator the
draft's factor on the protein is the law of an efficacy modulator; for an affinity modulator the case is narrower than
a product, and the table has no row for it. Which applies to the modulators held is not sourced.

### Row 6. Cyclase `protein` <- the conditional G beta gamma relation

**Form.** A **product inside one of two routes** (basal plus Gs-stimulated, the stimulated route multiplied by the
G beta gamma factor), as the draft row has it. Tang and Gilman 1991 (abstract): "In the presence of Gs alpha ... one
form of adenylyl cyclase was inhibited by beta gamma, some forms were activated by beta gamma, and some forms were not
affected by beta gamma." The abstract gives the conditionality and the dependence on the cyclase type, not a rate law.
Which cyclase takes which edge is decision 9.97 and its records, read by other passes; nothing is added here, and no
gene is assigned from this abstract.

### Row 8. `RCPT_<gene>` <- `member_of` (expression), `activates` (endogenous ligand)

**Form.** The **stimulus is a product**, receptor number times occupancy; the **response is a saturating function of
that product**.

- **Sourced.** Black and Leff 1983 (abstract) build agonism from "an agonist-receptor dissociation constant, KA; the
  total receptor concentration, [R0]; and a parameter, KE, defining the transduction of agonist-receptor complex, AR,
  into pharmacological effect", with "the relation between occupancy and effect must be hyperbolic if the law of mass
  action applies at the agonist-receptor level", and: "The ratio, [R0]/KE, described here as the 'transducer ratio',
  tau, is a logical definition for the efficacy of an agonist in a system." The amount of complex AR is [R0] times
  occupancy by mass action.
- **Derived** (K5). E/Em = tau theta / (1 + tau theta). Halving receptor number at full occupancy lowers the response
  by 48 per cent at tau = 0.1, 33 per cent at tau = 1, 8 per cent at tau = 10 and 1 per cent at tau = 100. The
  elasticity of the response to receptor number is 1/(1 + tau theta).
- **What follows.** Occupancy times expression is right for the node if the node is the stimulus. Where a tissue has
  spare receptors (tau well above 1), a loss of half the receptors, or a 50 per cent occupancy by an irreversible
  blocker, changes the response by a few per cent, not by half. That saturation sits on the edge out of the receptor
  node, which is where 9.167 places saturation, and its constant is tau. **Not settled**: tau for any receptor and
  tissue of the study. Without it the product at the node is right and the size downstream is not.

### Row 12. Entry node made a state <- `sequesters`, `clears`

**Form.** `sequesters`: a **ratio** (the free fraction is one over one plus the sum of carrier terms, the SITE law
with the compound far below the carriers' capacity). `clears`: a **balance** of dosing against clearance, so the level
is a ratio of dose rate to clearance, as a pool's (row 10). Which reading applies per medication (total held, or
constant dosing with elimination of the free form) is question 10 of the list and is not taken up here. The works the
repository already holds on it are `benet2002changes` and `smith2010effect` in `docs/references.bib`; the first's note
says its text was not retrieved.

### Row 13. The seed as a factor

**Form.** A **product**, by what a loss is: with none of a required component, the process it is required for does
not run, whatever its other inputs do. That is the content of every rate law in rows 1, 2 and 4 (the enzyme prefactor;
"Only those enzyme molecules to which all activators and none of the inhibitors are bound contribute"). For an
occupancy by a blocker that does not compete with the endogenous ligand, the factor is one minus the occupancy. For
one that competes, row 14.

### Row 14. Two `targets` edges into one node; a compound and an endogenous ligand at one site

**Form.** At one site, a **ratio**: each ligand's term over one shared denominator. At separate sites, a **product**
of the two factors.

- **Sourced.** The study sheet already cites Cheng and Prusoff 1973 for the one-site ratio; that paper was not re-read
  here. Wyllie and Chen 2007 (abstract) is "a general overview of Schild analysis and the method of determining
  antagonist equilibrium constants" for "competitive receptor antagonism"; the shared-denominator equation is in its
  full text, which was not read (section 9). So the form rests here on the binding balance of section 2, which is
  elementary, and on those two works by title and abstract.
- **A caution in the second source that bears on the settle point.** Wyllie and Chen (abstract) "illustrate the need
  for caution when studying the effects of potent antagonists on synaptic transmission where the timescale of events
  under investigation is such that ligands and receptors never reach steady-state occupancy." A competitive blocker's
  effect on a transmitter released in brief pulses is therefore not the equilibrium ratio: with a slowly dissociating
  blocker and a brief pulse, the blocker behaves as if non-competitive, and the product (one minus occupancy) is nearer
  than the ratio. **Which holds at a synapse depends on the blocker's dissociation rate against the pulse's
  duration**, per compound; no source read gives these for the study's compounds. **Not settled.**
- **Which pairs share a site** is not held on the edges (`docs/nonlinearity_inventory.md`, history: "1,184 of 9,908
  (drug, drug, gene) triples share a site; 7,792 have a site unknown" on a v4 build).

## 4. How far the study's perturbations move both factors at once

### 4.1 The first factor moves far by construction

- **A gene loss** is seeded at -1 (`docs/study_sheet.md`: "−1 for a loss"): the lost factor is at zero, so the whole of
  whatever its partner factors do is cross term. Under a product the node is at -1 whatever the partners do; under a sum
  it is at -1 plus their movement.
- **A compound** enters at its occupancy. Where occupancy has been measured in people at clinical doses it is high:
  - serotonin transporter, five reuptake inhibitors at minimum therapeutic doses: "Mean occupancy at this dose was
    76%-85%" (Meyer et al. 2004, abstract; PET, 77 subjects);
  - monoamine oxidase A under moclobemide at a clinically effective dose: "mean occupancy 74% [standard deviation 6%]"
    (Sacher et al. 2011, abstract; PET, 13 patients);
  - dopamine D2 receptors under antipsychotics: the repository's validation rows hold "65%-70% to 80% D2 occupancy for
    antipsychotic effect" and extrapyramidal effects "in patients with occupancy above 80%"
    (`configs/physiology_validation_set.csv`, quoting a PET review and Farde et al. 1992; held readings, not re-read
    here).

  So for the best-measured classes the first factor sits at about -0.65 to -0.85. Whether the model's input is that
  occupancy or a share renormalised to 1 is the open choice O6, not taken up here.

### 4.2 The second factor moves because the first did: measurements

| Perturbation | First factor | What else moved, and how far | Source (what was read) |
| --- | --- | --- | --- |
| Loss of the dopamine transporter (mouse) | transporter absent; dopamine's extracellular "lifetime (300 times)" longer | extracellular dopamine "only 5 times greater than control"; "a 95% reduction in content and a 75% reduction in release"; tyrosine hydroxylase down 90 per cent while "synthesis rates are doubled" | Jones et al. 1998 (abstract) |
| Reuptake inhibitors, weeks of dosing (rat) | transporter occupancy about 80 per cent in people at minimum doses (above) | extracellular serotonin "up to 350% of prior treatment baseline" in frontal cortex over weeks 2 and 3, after a first-week drop; 42 studies, 798 rats | Fritze, Spanagel and Noori 2017 (abstract); the occupancy is human PET and the level is rat microdialysis, so the pairing is across methods and species |
| Monoamine oxidase A inhibitor (people) | occupancy 74 per cent | "raise levels of multiple monoamines" (no size in the abstract) | Sacher et al. 2011 (abstract) |
| Half the amount of an enzyme (heterozygotes; general) | -0.5 | "The effect of making a large change in enzyme activity therefore usually results in only a negligible change in flux. A reduction to 50% activity in the heterozygote ... is therefore not expected to be detectable in the phenotype" | Kacser and Burns 1981 (abstract); theory with the data it reviews in its full text, not read |
| Change of physiological state (yeast, 25 steady states) | enzyme amounts | "substrate concentrations were the strongest driver of the net rates of cellular metabolic reactions, with metabolite concentrations collectively having more than double the physiological impact of enzymes" | Hackett et al. 2016 (abstract) |

**What these show.**

- **At the perturbed step itself, both factors always move, and the second moves by a multiple, not a fraction.** With
  the transporter gone, its substrate is five times rest; at about 80 per cent transporter occupancy, up to three and a
  half times. At the reaction node the two readings then differ in sign: transporter -0.8 with substrate +2.5 gives
  0.2 x 3.5 - 1 = -0.30 as a product and -0.8 + 2.5 = +1.7 as a sum (unit slopes; a slope e below 1 on the substrate
  edge shrinks the sum's second term, and at e = 0.32 the sum reaches zero).
- **A flux that does not change is the product at work.** Kacser and Burns' heterozygote keeps its flux because the
  substrate term rises to offset the enzyme's fall: -0.5 on the enzyme, about +1.0 on the substrate term, product
  unchanged (K2). This is the record's derivation, not the abstract's words (the abstract attributes the unchanged
  flux to the summation of control over many enzymes), and it carries a condition: a saturation term can double only
  if it is below one half at rest, that is, e above 0.5, the opposite of the saturation Park et al. report for most
  sites (row 2 states the conflict and how it may be reconciled). A summed node can reproduce the unchanged flux near
  rest and still misstates the pool: +0.5 where the balance gives +1.0 for a first-order consumer (K1).
- **Other nodes on the path move as far.** In the transporter's absence, content, release and the synthesising enzyme
  each sit 75 to 95 per cent below rest. These are adaptations over a lifetime without the gene, which is the case the
  study's germline labels describe, and they are not one pool's balance: with release at a quarter and the lifetime
  300 times longer, a single well-mixed first-order pool would stand 75 times above rest, and the measured level is 5
  times. So the ratio gives the direction and that the change is a multiple; the size in tissue also depends on things
  the pool's own balance does not hold (diffusion, where the probe samples, release that is not constant). **The ratio
  is confirmed in kind and not in size by this case.**
- **The time course matters as much as the form.** The serotonin level first falls and then rises over weeks (Fritze
  et al.). A settled product cannot give a fall followed by a rise; that is the adaptation question (9.118, question 18
  of the list), not this one.

### 4.3 Where the two factors do not move together

- **A blocker against an endogenous ligand of low resting occupancy.** Abi-Dargham et al. 2000 (abstract): removing
  dopamine acutely raised striatal D2 availability by "9% +/- 7%" in controls and "19% +/- 11%" in untreated patients.
  Read as the receptors dopamine occupies at rest, that is low (a 9 per cent rise in availability is about 8 per cent
  of all receptors; 0.09 is used below). **Derived** (K9): at a ligand occupancy of 0.09, a
  blocker at 0.8 lowers the ligand's occupancy by 0.784 under the one-site ratio, against 0.800 under a product; at
  0.19, by 0.764. So for this receptor the ratio and the product agree within a few per cent, and the as-decided
  analysis's example (-0.818 against -0.900, at a resting occupancy of 0.5) overstates the gap there. If the ligand's
  level rises by feedback, ratio and product still agree (y = +1: -0.577 against -0.600) and the sum does not (+0.2).
  The measurement is an average over striatum and over time, taken by depletion that may be incomplete, so it is a
  lower bound on occupancy at a synapse during release; endogenous tone is question 3 of the list.
- **A co-substrate the model holds at rest.** Most second substrates in the metabolic part of the graph are currency
  metabolites (ATP, NAD(P)H, water, protons), whose nodes are held: "a currency node's outgoing edges are dropped"
  (`docs/preregistration.md`, as quoted in the as-decided analysis, A6). In the model their factor never moves, so sum
  and product agree there by construction. Whether physiology moves them is the held-node question (A6, question 9),
  not this one. Of Human-GEM v2.1.1's 7,746 reactions with a gene rule, 7,054 have two or more left-side species when
  currency species are counted; the count without them needs the build's currency list applied and was not taken.
- **A complete loss of one member of a complex, or any change of one member from a rest where every member is
  limiting.** One member moves; minimum and product agree (K3). This does not hold for a partial loss of a member held
  in excess at rest: there the minimum gives almost no change and the product the full fraction (-0.03 against -0.5
  with tight binding, rest A = 2, B = 1, A halved; row 7). That case covers a compound entered at an occupancy below 1
  on one subunit and a heterozygous loss, and which members are in excess at rest is not settled (row 7).

  **Addition of 12 December 2026 (verification finding R1; the bullet above is left as written).** "any change of one
  member from a rest where every member is limiting" is true for a fall and false for a rise: read it as "any fall of
  one member from a rest where every member is limiting". K3's table tests only falls from the tie ("A halved", "both
  halved", "A halved, B doubled"), so it supports the fall and nothing more. **Derived:** a rise of one member from a
  tie gives about no change under the minimum and the full fraction under the product. With K3's law at K = 0.001 and
  rest A = B = 1, doubling A takes the complex from 0.9689 to 0.9990, a change of +0.031, against 0 under the minimum
  and +1 under the product (+0.03 against +1). (The same law as K3; the +0.031 value is not in the checks script. The
  verification computed it and it was recomputed for this addition.) So the agreement holds for a complete loss, or a
  fall of one member from a tie; it does not hold for a rise of one member from a tie, which is as far from the
  product as a partial loss of a member held in excess. A rise of one member occurs wherever a regulator raises one
  subunit's expression.

### 4.4 What could not be sized

How many of the study's perturbations put two moving factors on one node, and by how much, is a count on the v5 graph,
which does not exist. It is the same count 9.81 already owes (its second count: "per candidate operator, the
(perturbation, node) pairs at which it fires"). A direct version, for the build: per perturbation, at the settled state, the nodes at which two
or more in-edges each carry a deviation above a threshold, with the product of the two (engineering once v5 exists;
section 6, option 6).

## 5. What this implies for departure A1

**Confirmed.** The steady-state relations at reaction nodes, receptor nodes, the membrane potential and binding sites
are products or ratios in every source read, and no source read gives a sum as the law of anything but parallel
routes. The owner's conclusion stands on physiology and not only on algebra.

**Extended.** Two node kinds the as-decided analysis did not list under A1 follow non-sum laws too:

- gene nodes (row 9): a ratio of binding weights, a product for independent regulators;
- regulators of one reaction or protein (row 4): a product of prefactors, where the draft table has a sum within the
  group.

**Narrowed.** Four places where the departure is smaller than a first reading suggests:

- co-substrates held as currency nodes do not move in the model, so most two-substrate reactions carry no cross term
  as built (4.3);
- a blocker against a ligand of low resting occupancy: ratio and product agree within a few per cent (4.3, K9);
- a single pore carrying a small share of the resting conductance: the linearised row is within about 7 per cent at a
  full block of a pore with a tenth of the K+ conductance (row 11);
- a complex with one member lost completely, or with one member changed from a rest where every member is limiting:
  minimum, product and sum of that one edge agree (row 7). The condition matters: for a partial loss of a member held
  in excess they do not agree (below).

  **Addition of 12 December 2026 (verification finding R1; the bullet above is left as written).** "one member changed"
  is true for a fall and false for a rise: read the bullet as "a complex with one member lost completely, or with any
  fall of one member from a rest where every member is limiting". A rise of one member from a tie gives about no
  change under the minimum and the full fraction under the product and under a unit-slope sum of that edge (+0.03
  against +1 with tight binding, rest A = B = 1, A doubled; section 4.3's addition, where the value is derived; it is
  not in the checks script). So the narrowing covers complete losses and falls from a tie, and not rises.

**Sized.** Where it is large:

- the pool behind a lost or blocked consumer: a multiple of rest (measured: 5 times, 3.5 times), against a first-order
  value below 1. Derived and conditional, not measured: with a fixed input and one irreversible saturable consumer of
  elasticity e, no steady state once the loss reaches e (K1). That consumers of pools sit at low e is not shown; the
  one source read reports the reverse for degradative enzymes (row 2);
- the reaction node of that same step: opposite signs under sum and product once the substrate has risen (4.2);
- the membrane potential under a large block of the K+ conductance: two- to threefold (K6);
- complexes whose members fall together: 0.5 under the minimum against 0.5^n under a product (row 7);
- a complex with a partial loss of one member held in excess: about no change under the minimum against the full
  fraction under a product (-0.03 against -0.5 in row 7's example); which of the two holds is not decided by the
  sources;
- a modulator of affinity at a receptor whose ligand is near saturation: a product overstates by up to the
  cooperativity factor (row 5, K4); for a modulator of efficacy the product holds.

**Where the draft table's product is not the only candidate.** Two rows, each conditionally and neither on a
measurement of the relation. The complex: the draft leaves "min or product" open; the minimum is the tight-binding
limit of K3 and the product the weak-binding limit, the degradation of unpartnered subunits supports tightness for a
subset of subunits, and no source read measures which is nearer. The allosteric modulator, which the draft enters as a
factor on the protein: that is the law of a modulator of efficacy; a modulator of affinity changes the ligand's
constant instead (K4); which a given modulator is, is per compound and unsourced, and the one source read is a review
abstract on G protein-coupled receptors while the modulator rows held sit on a ligand-gated channel. And the draft's
row 2 offers a form (one SITE over co-substrates) that is no mechanism's law.

## 6. Options for the owner

Nothing here is ruled. Each option names what it would rest on.

1. **Row by row, which law the table takes.** On what was read:
   - rows 1, 2, 13: product (FACTOR), as drafted; row 2 without its SITE alternative;
   - row 4: (a) a product of one factor per regulator, the law under independent sites; or (b) the drafted sum within
     the regulation group, as a first-order fallback with its justification recorded under the modelling rule. (a) adds
     no parameter: each factor uses the same per-edge constant the sum would;
   - row 7 and the 'and' of row 1: (a) the minimum; (b) the product; (c) the binding-equilibrium form of K3 with one
     constant per complex class. On K3, (a) for tightly bound assemblies; the sources read do not decide between (a)
     and (b), and the two differ at a single member wherever a member is held in excess at rest (row 7). (c) would add
     a sourced or grouped constant and is noted only because it contains both;
   - row 7b: the sum with shares, as decided;
   - row 9: (a) the sum as now, recorded as a first-order fallback; or (b) a product of one factor per regulator, the
     law for independent regulators. Neither is sourced per gene; (b) keeps expression non-negative without the floor;
   - rows 10 and 11: as drafted (balance; conductance law), each waiting on a quantity not held (outside sinks;
     per-pore conductances);
   - row 14: the one-site ratio where a pair is marked, the product otherwise, as drafted.
2. **Drop row 2's "one SITE over the substrates".** It is the law of competing ligands, not of co-substrates.
3. **Ratios as closed forms or as balances.** The site and conductance laws can be written at the node (as drafted), or
   the membrane potential can be left to a balance over pore currents that are each conductance times driving force.
   The first needs no new node kind; the second would make the pump current and cross-ion effects ordinary terms of
   the balance (the as-decided analysis's A8) but changes 9.112's ruled construction. This is a design choice with
   physiology equal on both sides where both are exact.
4. **A modulator row.** Either (a) add a row for allosteric modulators acting on a ligand's constant, which needs a
   cooperativity factor per modulator and receptor and the ligand's resting occupancy, neither held; or (b) treat a
   modulator as a factor on the receptor's activity, exact for efficacy modulators and at low ligand occupancy, and
   record the overstatement at high occupancy as a stated limit. Read as specifying and not learning, (b) adds nothing
   learned; (a) adds two sourced quantities. Neither is decided by what was read: which modulators change affinity
   and which efficacy is unsourced, and no source was read for the ligand-gated channel the held modulator rows sit on.
5. **The competitive blocker at a synapse.** Whether a competitive blocker is entered by the equilibrium ratio or, where
   it dissociates slowly against brief transmitter pulses, as a factor of one minus occupancy (row 14). No source read
   gives the dissociation rates; until one does, the product is the reading that needs no site mark and is within a few
   per cent of the ratio wherever the ligand's resting occupancy is low.
6. **A count before the build decides how much of this to build.** On v5, per perturbation, the nodes with two or more
   moving in-factors and the size of their cross terms (4.4), reported by table row. It would show which rows carry
   most of A1 on the study's own perturbations. Engineering, and its reading is a Fable step.
7. **What to send to Fable next, if anything.** In the order this pass found them limiting: the full texts not read
   (section 9); tau per receptor class (row 8); which modulators change affinity and which efficacy, with a source on
   allosteric modulation of ligand-gated channels (row 5); which Reactome complexes are obligate assemblies, which
   members are held in excess at rest, and a measurement of a complex's amount when two members change (row 7);
   activators that are required against those that add to a basal rate (row 4).

## 7. Not settled by any source read

- The law of any single reaction, gene or receptor in the graph: every sourced statement here is about a class.
- Whether kinetic order equals the stoichiometric coefficient (row 2).
- Isozyme route shares (row 1); per-pore conductance shares (row 11); tau (row 8); cooperativity factors (row 5).
- What 'and' and 'or' mean in Human-GEM's gene rules, from Human-GEM's own text (row 1).
- Which complexes are obligate and which transient; which members are held in excess at rest; whether a minimum or a
  product is nearer for any class of complex, by measurement (row 7).
- Which of the held modulators change affinity and which efficacy; the law of allosteric modulation at a ligand-gated
  channel (row 5).
- Where consumers of pools sit on their saturation curves in brain (rows 2 and 10).
- Promoter logic for any human gene (row 9).
- Dissociation rates of the study's competitive blockers against transmitter pulse durations (row 14).
- The size of the pool's rise behind a blocked consumer in human brain: the measurements are mouse and rat (4.2).
- How many of the study's perturbations move two factors at one node (4.4).

## 8. Works relied on, for licence verification and bibliography entries (Opus work; nothing verified here)

All were read on 12 December 2026 as Europe PMC records through `experiments/read_public_page.py`, saved under the
pass folder's `pages/` with address, time and SHA-256 in a `.json` beside each (file name = first 16 hex of the SHA-256).
"Abstract" means the Europe PMC core record's abstract; "full text" the Europe PMC fullTextXML.

| Work | PMID | PMCID | DOI | Read | Saved copy |
| --- | --- | --- | --- | --- | --- |
| Liebermeister, Klipp 2006, Theor Biol Med Model 3:41 | 17173669 | PMC1781438 | 10.1186/1742-4682-3-41 | full text | `eef19ed29e1cba50.txt` |
| Liebermeister, Uhlendorf, Klipp 2010, Bioinformatics 26:1528 | 20385728 | none | 10.1093/bioinformatics/btq141 | abstract | `7d2e5a0ba6caa7a7.txt` |
| Noor, Flamholz, Liebermeister, Bar-Even, Milo 2013, FEBS Lett 587:2772 | 23892083 | none | 10.1016/j.febslet.2013.07.028 | abstract | `118c99841106946d.txt` |
| Hackett et al. 2016, Science | 27789812 | PMC5414049 | 10.1126/science.aaf2786 | abstract (pass); full text (substance check, PubMed connector) | `8ceee872d8e1faaa.txt`; full text in the check's folder, `hackett2016_pubmed_connector_PMC5414049.json` |
| Park et al. 2016, Nat Chem Biol | 27159581 | PMC4912430 | 10.1038/nchembio.2077 | abstract (pass); full text (substance check, PubMed connector) | `6acbc71d11f4c3aa.txt`; full text in the check's folder, `park2016_pubmed_connector_PMC4912430.json` |
| Kacser, Burns 1981, Genetics 97:639 | 7297851 | PMC1214416 | 10.1093/genetics/97.3-4.639 | abstract | `ef7188ee4c8e2ca5.txt` |
| Black, Leff 1983, Proc R Soc Lond B | 6141562 | none | 10.1098/rspb.1983.0093 | abstract | `4f0fd7087e2d4a9c.txt` |
| Christopoulos, Kenakin 2002, Pharmacol Rev | 12037145 | none | 10.1124/pr.54.2.323 | abstract | `271d01f1de72dbf4.txt` |
| Wyllie, Chen 2007, Br J Pharmacol | 17245371 | PMC2189774 | 10.1038/sj.bjp.0706997 | abstract | `bb062d797bff2b6a.txt` |
| McShane et al. 2016, Cell | 27720452 | none | 10.1016/j.cell.2016.09.015 | abstract | `8ba367ad2809d6ec.txt` |
| Ishikawa et al. 2017, PLoS Genet | 28121980 | PMC5266272 | 10.1371/journal.pgen.1006554 | abstract (pass); full text (substance check, Europe PMC fullTextXML) | `1369ed6c921085dd.txt`; full text in the check's folder, `pages/7d55bbf2af67e605.txt` |
| Taggart, Li 2018, Cell Syst | 30553725 | PMC6659121 | 10.1016/j.cels.2018.11.003 | abstract | `a31c4eda78e9b95d.txt` |
| Bintu et al. 2005, Curr Opin Genet Dev | 15797194 | PMC3482385 | 10.1016/j.gde.2005.02.007 | abstract | `e3e0718d59365bab.txt` |
| Buchler, Gerland, Hwa 2003, PNAS | 12702751 | PMC404558 | 10.1073/pnas.0930314100 | abstract | `77b352322675715a.txt` |
| Jones et al. 1998, PNAS | 9520487 | PMC19957 | 10.1073/pnas.95.7.4029 | abstract | `14f0f992656aea01.txt` |
| Meyer et al. 2004, Am J Psychiatry | 15121647 | none | 10.1176/appi.ajp.161.5.826 | abstract | `bb411565724e5a61.txt` |
| Sacher et al. 2011, J Psychiatry Neurosci | 21463543 | PMC3201991 | 10.1503/jpn.100117 | abstract | `653a51b7e1a6d2c8.txt` |
| Fritze, Spanagel, Noori 2017, J Neurochem | 28653748 | none | 10.1111/jnc.14114 | abstract | `4420d7c1306f517a.txt` |
| Abi-Dargham et al. 2000, PNAS | 10884434 | PMC16677 | 10.1073/pnas.97.14.8104 | abstract | `f8c201e0ba14ecda.txt` |
| Tang, Gilman 1991, Science | 1962211 | none | 10.1126/science.1962211 | abstract | `f5bfd41860882ece.txt` |

The three full texts marked "substance check" were read by that check on 12 December 2026 and saved in its scratchpad
folder `check_settle_products/` (SHA-256 of each in `settle_products_and_ratios_2026-12-12.check.progress.md`); the
sentences quoted from them above were re-read there for the correction of this record. Their licences are not verified.

Read and not relied on for any statement (identifiers in the progress log): Fell 1992 and Hodgkin and Huxley 1952 (their
records carry no abstract); Green et al. 1977 (no abstract; cited nowhere above); Leach et al. 2007; Schwanhäusser et al.
2011; Thiele and Palsson 2010; Robinson et al. 2020; Scholes et al. 2017; Wu et al. 2001. Found and not read: Machado
and Herrgård 2014; Veitia 2002; Papp et al. 2003; Bar-Even et al. 2011.

Held by the repository already and used through its own records, not re-read: Düsterwald et al. 2018
(`dusterwald2018chloride`); Cheng and Prusoff 1973 (cited in `docs/study_sheet.md`); Farde et al. 1992 and the PET
review of `configs/physiology_validation_set.csv`; `benet2002changes`, `smith2010effect`.

**Independence.** Resting on two or more independent sources: the occupancies of 4.1 (three PET groups); and, for row
7, only the statement that unpartnered subunits are degraded for a subset of subunits (McShane 2016 and Ishikawa 2017,
two laboratories and two methods). Row 7's minimum itself rests on the derivation K3; no source measures it, and
Taggart and Li 2018 (proportional synthesis) is a third laboratory whose abstract sets itself against reliance on
degradation. Rows 1 and 2's product form rests on one source, Liebermeister and Klipp 2006 (a mechanism): Hackett et
al. 2016 assume that law ("an extended form of the convenience kinetics rate law") and report its fit, so as to the
form they are not independent of it. Rows resting on one source plus a derivation checked in the record: rows 4, 8,
14. Row 5's modulator statement rests on the pass's derivation K4, with one review abstract that names the model's
class in general terms, for G protein-coupled receptors only. Rows resting on sources that share authors: row 9 (Bintu 2005 and Buchler 2003); rows
2 and 3 (Liebermeister 2006, Liebermeister 2010 and Noor 2013 share an author). Reviews among them: Christopoulos and
Kenakin 2002, Bintu 2005, Wyllie and Chen 2007.

## 9. What was not done

- **Full texts.** The pass read only one full text (Liebermeister and Klipp 2006); the substance check later read
  three (Hackett et al. 2016 and Park et al. 2016 through the PubMed connector; Ishikawa et al. 2017 through Europe
  PMC), so PMC5414049, PMC4912430 and PMC5266272 in the list below are now read. What follows is the pass's own
  account. Europe PMC's fullTextXML answered HTTP
  500 for PMC5414049 four times over about three minutes and once for PMC4912430, an open-access article, so the
  service was failing and not refusing; a later retry of PMC4912430 served nothing within two minutes. The PubMed
  connector's full-text tool, tried for PMC1667291, answered "PMC sent no full text". **Every quotation above marked
  "abstract" is from an abstract**, and the equations of Black and Leff, Christopoulos and Kenakin, Bintu et al., Noor
  et al. and Wyllie and Chen are not quoted: the forms given for them are derived here and checked in the script. The
  requests to repeat, on the same host: fullTextXML for PMC5414049, PMC4912430, PMC1214416, PMC2189774, PMC5266272,
  PMC3482385, PMC404558, PMC19957, PMC6659121, PMC3201991, PMC16677.
- **Green et al. 1977** (the degree of monoamine oxidase inhibition needed for a functional change) has no abstract in
  Europe PMC or PubMed and no full text through either route. A second source was sought by two abstract-field
  searches (no relevant hit) and found in part: Sacher et al. 2011 gives the occupancy at a clinical dose, not the
  threshold. The threshold is not asserted anywhere above.
- **Hodgkin and Huxley 1952** was not read; the statement that a gated current is a product of conductance, gating and
  driving force rests on the repository's held reading of Düsterwald et al. 2018 for the conductance-times-driving-force
  part, and is unsourced here for the gating part.
- **Human-GEM's gene-rule semantics** were not confirmed from a source.
- **No licence was verified and no bibliography entry written** (Opus work).
- **A source on allosteric modulation of ligand-gated channels** (the class the held modulator rows sit on) was not
  sought or read; it is owed (row 5).
- **No measurement of a complex's amount under a joint change of its members** was sought beyond the three works of
  row 7; one is owed before row 7's minimum is called measured.
- **Checks.** A mechanical check and a substance check read the first version; their blocking findings are applied
  (the note at the head of this record). Their non-blocking findings are not applied, and no check has read the
  corrected text.
  **Addition of 12 December 2026.** A verification has since read the corrected text
  (`settle_products_and_ratios_2026-12-12.recheck.md`); its one blocking finding, R1, is applied by the dated additions
  at the head note and in sections 4.3 and 5. Its non-blocking findings are not applied, and no check has read those
  additions.
