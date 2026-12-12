<!-- A record: corrected by a dated addition, not by an edit. -->

# Integrators, adaptation and conserved pools: what physiology says for questions 18 and 16 of the as-decided settle-point analysis

Research pass SETTLE-INTEGRATORS (queue item 10) of 12 December 2026, on Fable (`claude-fable-5-2`) throughout; no
fallback occurred and no reply was stopped. **This record rules nothing and changes no code, rule, decision row or
registered document.** It answers two of the questions that section 4 ("Needs a Fable pass") of
`docs/records/2026-12/settle_point_as_decided_2026-12-08.md` left open: Q18 (adaptation; departures B3 and C5, with B7
where it bears) and Q16 (conserved pools; departure A13). Its progress log is
`settle_integrators_and_conserved_moieties_2026-12-12.progress.md` beside it.

**Corrected on 12 December 2026 by a fix pass on Fable (`claude-fable-5-2`)** for the one blocking finding of the
mechanical check (`settle_integrators_and_conserved_moieties_2026-12-12.mech.md`, B1) and the four of the substance
check (`settle_integrators_and_conserved_moieties_2026-12-12.check.md`, B1 to B4): the stress-axis row (what adapts is
CRH and ACTH, not cortisol), the raphe row (what is measured is a reduced response with binding unchanged; the site is
disputed between two sources), the mechanism of the GABA plateau (none named in the human sources; rat abstracts name
the amount of GAD67 protein) and the pool as integrator (under three conditions, not by type). The places corrected
are sections 0 (items 3, 4 and 6), 1.1, 2.2 to 2.7, 4, 5 and 7, and each carries the date. The checks' non-blocking
findings are not applied here. The log is `settle_integrators_and_conserved_moieties_2026-12-12.fix.progress.md`.

**What was read.** The analysis's sections 0, 1 (A13, B3, B7, C5), 2, 4 and 5, with D5, D6 and D26 of its departures
report and C5, C6 and C16 of its open-choices report; rows 9.81, 9.118, 9.157, 9.167, 9.168 and 9.170 of
`docs/open_decisions.md`; amendment item 37f; items 6, 11 and 12 of `docs/exploration_queue.md`; and four earlier
records this pass builds on and does not repeat: `chronic_exposure_design_2026-12-05.md` and
`receptor_plasticity_design_2026-12-05.md` (Fable, 5 December 2026: these are 9.118's two passes, which are done, so
Q18's words "9.118's queued passes" describe the state before 5 December), `relation_timescale_ordering_2026-10-26.md`
(Fable 5.1) and `exploration_item6_design_2026-11-20.md` (Opus, unconfirmed). About forty third-party works, listed in
section 7 with how each was read.

**What was and was not measured.** No v5 graph exists (`data/processed` is empty on this machine), so **nothing here
is measured on any graph**. Where the record says what the graph holds, it is read from the code of this worktree
(read only) and from Human-GEM v2.1.1's `Human-GEM.yml` (a scratch copy; this worktree's
`scripts/fetch_raw_sources.sh:127` still pins v2.0.1, the v2.1.1 pin being on a held branch). Counts quoted from
earlier records carry those records' graph and date and are history. Four small computations (K1 to K4,
`derivation_checks.py`, section 8) check derivations with test values; they are not physiology.

**Three kinds of statement**, kept apart throughout: *measured* (a source reports it; quoted, with species and
method where the copy read gives them); *inferred* (this pass's reasoning from sources or its own derivation, marked
"inferred" or "derived here"); and *not settled* (no source read settles it; the source to try next is named).
Most sources were read as abstracts only, and section 7 says which.

**Wording.** "Compound", "medication" or "treatment" stands for the word the wording rule of 5 December 2026 avoids;
that word is kept only inside quotations of the repository, file names and identifiers.

---

## 0. The answer in brief

1. **"Integrator" and "saturation" each mean two things, and the two acceptances of 9.167 (2) turn on keeping them
   apart.** In the sources, an integral controller is a species whose *rate of change* does not depend on its own
   level, so it keeps moving until the regulated quantity is back at its set point. The textbook way to get that is
   for the enzymes that act on it to be **saturated** (zero-order). So physiology's integrators need saturation in
   their kinetics, and what they must not have is a *restoring force of their own* (a decay, a leak, a bend in
   their settled level). "No saturation at integrator nodes" in 9.167 (2) is the second statement, and the sources
   support it.
2. **Every physiological integrator is bounded, and exact adaptation holds only inside its range.** In the
   reference three-node analysis the integrating node is a fraction between 0 and 1, and adaptation needs it away
   from both ends. So the answer to "does the integrator need a node with no ceiling" is: **it needs no bend inside
   its working range, and it does have an end to that range.** A soft bend that starts at rest (37f (1)'s form)
   degrades adaptation at every input; a floor at -1 and a sourced end of range do not, until they are reached.
3. **Where near-perfect adaptation is measured in the brain systems the graph holds** (section 2.2): the firing
   rate of visual-cortex neurons under sustained deprivation (suppressed for 2 days, back at baseline over the next
   2 to 3) and of cultured hippocampal populations under sustained added inhibition;
   the firing of dorsal raphe serotonin neurons under sustained reuptake inhibition (back to baseline in 14 to 21
   days, with a reduced response of the autoreceptor to its agonist and radioligand binding unchanged); adenylate
   cyclase activity under sustained opioid agonism; and, as a model fitted to clinical data, CRH and ACTH under
   sustained drive of the stress axis (gland mass as the integrator, weeks). In that model cortisol does **not**
   adapt: it stays raised for as long as the drive is held (corrected 12 December 2026; this item first named
   cortisol as the adapting quantity, which misread Karin et al. 2020). **Where it is measured not to hold**: locus
   coeruleus firing
   under sustained noradrenaline reuptake inhibition (down 66 per cent at 7 days and 80 per cent at 21); receptor
   number at D2 (the 5 December record: number restores 5 to 10 per cent of an 80 per cent blockade); brain GABA
   under GABA-transaminase inhibition (it rises two- to threefold and then stops rising with dose).
4. **So no node kind is an integrator by kind.** Two receptors of one family (the 5-HT1A and the alpha-2
   autoreceptor) differ; adaptation is a property of a sourced loop, not of "receptor", "pool" or "transcript".
   Under the rule that no gene is chosen by analogy, an integrator would be a curated row with its own source, as
   the 5 December record already proposes for adaptive edges. Of 9.167 (2)'s three readings, the second comes
   nearest to a typed statement, in a different sense and **under three conditions** (corrected 12 December 2026;
   this item first said it holds by type for every pool): **a pool whose supply does not depend on its own level,
   that has a single consumer, and whose every sink is in the graph is the integrator of its own flux balance**,
   which makes the *flux* through it adapt exactly while the *level* moves by the inverse of its consumer's law
   (section 2.3). Where the conditions hold, that needs no new node kind; it needs the pool to carry no ceiling of
   its own. Where supply does see the level (a reversible or product-sensitive step, transport toward an
   equilibrium, or a synthesising enzyme whose amount falls as the pool rises, as measured for GABA in the rat),
   the pool has a restoring force of its own and is not an integrator. Which pools of the graph meet the conditions
   is **not settled**: the evidence is one derivation (K2) and one fibroblast abstract against one counter-case.
5. **The loop gain.** A gain of exactly one on the memory loop is the idealisation; the sources say real
   integrators leak, with a residual error set by leak over integration rate. No source read here reports a
   residual with an interval, so *exact* against *near-perfect* is **not settled** by measurement. For the
   acceptance, the physiological reading is: where a loop is sourced as adapting, its unit gain is **set by type,
   not learned** (a learned gain reaches exactly one on a set of measure zero, and the owner's standing reading is
   that suggestions specify and do not add learned parameters); a sourced residual, where one exists, replaces
   the unit.
6. **Slow against the exposure's rise** (section 2.5): the exposure itself rises over about one day to ten weeks
   (three to five half-lives, for half-lives of 7 h to 15 d). Fast against that: ion pools, metabolite pools, the cofactor totals
   read (hours), the cyclase compensation (hours), population firing homeostasis (days). Comparable or slower:
   autoreceptor desensitisation (3 to 21 days), the amount of GAD67 protein under raised GABA (a new steady state
   after two to four daily injections in the rat; abstracts only; added 12 December 2026), receptor number
   (half-life 5.6 to 5.9 days at D2), protein abundance
   (mean lifetime 9 days, long tail), gland mass (weeks), covalently inhibited enzyme (40 days for MAO-B), structural
   lipid pools, and storage that never settles. So item 40 (3)'s assumption fails for the adaptive and
   protein-abundance nodes, as it already says it may, and C5 is **confirmed with a measured case of each sign**:
   raphe firing is suppressed and then back at baseline (the settled state hides the acute one), and locus coeruleus
   firing is suppressed and stays so (the settled state is the acute one).
7. **Conserved pools (Q16): on the timescale the settle point reads, none of the cofactor totals whose turnover
   was sourced is conserved.** Redistribution among forms takes seconds to minutes; the totals read turn over in
   hours (biopterin 4.4 to 4.6 h, glutathione about 13 h, NAD 15 min to 15 h across tissues). Against an exposure of
   weeks, or a lifelong gene change, the total is a state with its own source and loss, not a constant.
8. **That changes what A13 is.** Derived here and checked (K1): once a total has any loss, the settled state is
   fixed by *which form the loss acts on*, however slow the loss; the conserved-total answer is the plateau reached
   after redistribution and before the total moves. With shares 0.2 and 0.8 and the forward enzyme halved, the
   plateau is (+0.67, -0.17); the settled state is (0, -0.50) if the loss is from the first form and (+1.0, 0) if
   from the second. So conservation belongs to an **acute reading** (9.118's territory), where A13 stands as
   written; at the **settled** state the loop's gain is below one by the ratio of the total's turnover to
   redistribution (about 0.002 to 0.013 for biopterin, from numbers the repository already holds), the strict test
   does not refuse it, and what the graph needs is the total's source and loss edges on the right forms. A13 is
   **narrowed** to the acute layer and to totals slower than the exposure, and **replaced** at the settled state by
   a different requirement (section 3.4).
9. **Resting shares are mostly not settled by this pass** (section 3.3). Sourced here: ascorbate is overwhelmingly
   reduced (plasma dehydroascorbate 2 uM or less against 40 to 60 uM); brain ubiquinone is mostly oxidised, unlike
   heart, liver and kidney (two sources, one with a method limit); biopterin and glutathione turnover from the
   repository's records. Not settled: the brain shares of BH4 against BH2, GSH against GSSG, the folate forms,
   PLP against PMP, the cytochromes, thioredoxin, lipoamide, ferredoxin and the acyl carrier, and the currency
   couples. The classic sources' abstracts carry no numbers and their full texts were not served.

---

## 1. Two words that each mean two things

### 1.1 "Integrator"

Row 9.167 (2) lists three kinds of node the repository's words fit. The sources add what each is physiologically.

| reading in 9.167 (2) | what it is in the sources | adapts what | by type or by curated row |
| --- | --- | --- | --- |
| (i) a node on a loop whose gain is exactly one | the memory element of an integral controller: "a 'memory' element that stores the accumulation (integral) of the error between the output and its desired set-point" (Qian and Del Vecchio 2018) | the regulated quantity returns to its set point | a curated row per sourced loop (section 2.2); not a node kind |
| (ii) a pool whose every sink is in the graph | a mass balance: the pool's level is the time integral of inflow minus outflow | the **flux** through the pool returns to the inflow; the **level** does not return, it moves to wherever the balance needs | not by type (corrected 12 December 2026): a non-held pool whose supply does not depend on its level, with a single consumer and every sink in the graph (section 2.3); to be shown per pool or per class of supply |
| (iii) 9.118's slow adaptive state per receptor | a slow proportional feedback (the moderator model of the 5 December record), not an integral one, at the receptors where number was measured | partial adaptation only: x/(1 + kappa) | curated; already designed in the 5 December records |

Inferred: readings (i) and (ii) are the same mathematics (a state with no restoring force of its own) at different
places. In (i) the integrator sits in a feedback path and the thing that adapts is its input. In (ii) the integrator
is the pool itself and the thing that adapts is the consumer's flux, under the conditions of section 2.3 (added
12 December 2026). Reading (iii), as designed on 5 December, is
not an integrator in this sense, and the measurements say it should not be made one for receptor number
(section 2.2, row D2).

### 1.2 "Saturation"

Measured, in the reference analysis of adaptation circuits (Ma et al. 2009, full text): the negative-feedback class
adapts because "the two enzymes acting on node B must approach saturation to achieve adaptation"; "Under saturation
conditions, i.e., (1-B) >> K_CB and B >> K_F_B_B' " the rate of B no longer depends on B, and "the buffer node B
integrates the difference between the output activity C and its input-independent steady-state value". Ni, Drengstig
and Ruoff 2009 (abstract) state the same in general: integral control "is associated with a control species that has
to work under zero-order flux conditions".

So there are two saturations:

- **of the processes acting on the integrator** (zero-order kinetics). Physiology's integrators *require* it. It is
  what removes the integrator's own restoring force.
- **of the integrator's settled level as a function of its summed input** (the bend N of 37f (1) applied at the
  node, or on the edges into it under 9.167 (1)). This is the one that breaks adaptation, because it gives the node
  a slope below one exactly where it must hold a value that cancels the input (the analysis's B3, check S15).

9.167 (2) rules out the second, and the sources agree with it. The first is not a thing the decided round
represents separately; it is what "a loop gain of one on the memory loop" stands for. Inferred: an edge-level
Michaelis-Menten map on the edge *into* an integrator (9.167 (1)) with a sourced constant near saturation (e near 0)
would send the node almost nothing, which is the opposite of what a zero-order enzyme does to an integrator; so an
integrator's in-edges cannot simply inherit 9.167 (1)'s edge map, and 9.167 (2) is needed as its own rule and not as
a special case of (1).

### 1.3 The second adapting class has no integrator at all

Measured (Ma et al. 2009, abstract): "Only two major core topologies emerge as robust solutions: a negative feedback
loop with a buffering node and an incoherent feedforward loop with a proportioner node." Inferred: in the decided
round an incoherent feedforward pair is two routes of opposite sign into one node whose gains cancel. That needs no
integrator and no gain of one on a loop, but it needs the two routes' gains to be equal, which a shared gain per
relation gives only by accident and a product form (9.168) gives by construction where the proportioner divides.
No brain example of this class was read in this pass; it is listed so that "adaptation" is not read as "integrator"
everywhere.

---

## 2. Q18. Adaptation: where it holds, what its integrator needs, and which nodes are slow

### 2.1 What a perfect adapter requires (theory; sources of known peer review)

- **Integral feedback is the structure behind robust exact adaptation.** Yi, Huang, Simon and Doyle 2000 (abstract):
  "integral control in some form is necessary for a robust implementation of perfect adaptation", and "integral
  control may underlie the robustness of many homeostatic mechanisms". Second source: Aoki et al. 2019 (abstract):
  robust perfect adaptation "is achieved in natural circuits by using integral control, a negative feedback strategy
  that performs mathematical integration".
- **The integrator must not leak, and real ones do.** Qian and Del Vecchio 2018 (abstract): dilution gives "a
  'leaky' memory that gradually fades away. As a consequence, the adaptation property is lost"; and "if the
  reactions implementing the integral controller are all much faster than dilution, then the adaptation error due
  to integration leakiness becomes negligible". Their case is a growing cell; for a neuron, which does not divide,
  the leak is the integrator species' own turnover (inferred). Derived here (K4): with integration rate k and leak
  rate l the residual is 1/(1 + k/l): 20 per cent at k/l = 4, 10 at 9, 2 at 49.
- **The integrator is bounded.** Ma et al. 2009 (full text): the conditions are "(1-B) >> K_CB and B >> K_F_B_B' ",
  with B a fraction of a conserved total. Ni et al. 2009 (abstract): the two classes of homeostatic mechanism
  "arise due to the fact that concentrations must have positive values". Derived here (K4): once the integrator
  reaches its bound the residual is (u - z_max)/u whatever the gain; a bound at 0.2 against an input of 0.3 leaves
  one third.
- **Exact adaptation hides a moved integrator.** In every such circuit the regulated quantity returns and the
  integrator stays displaced by the amount that cancels the input. Measured instance: under chronic fluoxetine the
  raphe firing rate is back at baseline while the autoreceptor's response to its agonist is shifted (Czachura and
  Rasmussen 2000, below). This is the analysis's C5 in one sentence: the settled state shows the regulated node at
  rest and the adaptive node moved, and removing the input then gives the opposite sign at the regulated node (the
  5 December record's "lowered" reading).

Three reviews or analyses carry these points (Ferrell 2016; Ma et al. 2009; Ni et al. 2009), and all the works in
this subsection are in peer-reviewed journals. Briat, Gupta and Khammash 2016 (abstract) add a molecular motif
("antithetic integral feedback") and "suggest that this motif may be prevalent in endogenous biological circuits";
no brain instance of it was read here, so it is not used below.

### 2.2 Where adaptation is measured, and where it is measured not to hold

Each row gives the node kinds and relation types the graph would need to hold it; "would need" is this pass's
mapping (inferred), and none of it is built. Species and preparation are given because none of the measured rows is
human in vivo.

| system | what was held | what returned (measured) | what stayed moved (the integrator, where shown) | graph: node kinds, relations, example nodes | grade |
| --- | --- | --- | --- | --- | --- |
| Visual cortex, firing rate | monocular deprivation, days (rat, freely behaving, chronic multielectrode recording) | "Firing rates in V1 were suppressed over the first 2 day of MD but then rebounded to baseline over the next 2-3 days despite continued MD" (Hengen et al. 2013) | "bidirectional changes in mEPSC amplitude measured ex vivo"; the rebound was "cell type specific" | no node today: the graph claims the subthreshold steady state only (departure A9). Nearest nodes: `VM_c` and the conductance edges into it (`changes_membrane_potential`), AMPA receptor proteins, `regulates_transcription_of` and `encodes` for the slow arm | two measured sources (this and the next); the integrator's identity is a model (O'Leary et al. 2014) |
| Hippocampal networks, population firing | added synaptic inhibition, days (mouse cultures) | "distributions of spontaneous population firing rates and synchrony are subject to accurate homeostatic control", "without achieving local homeostasis at the single-neuron level" (Slomowitz et al. 2015) | "synaptic and intrinsic adaptive responses"; short-term facilitation was reduced | as above; and note the adapted quantity is a **population** rate, which no node of one lane's cell class stands for (departure A12) | measured; culture |
| Dorsal raphe serotonin neurons, firing | serotonin reuptake inhibition for 21 days (rat, anaesthetised, single units) | "the activity of serotonergic neurons gradually recovered to baseline levels over the course of 14-21 days"; dose (5, 10 or 20 mg/kg per day) "did not make a significant difference in the time course" (Czachura and Rasmussen 2000) | "a desensitization of the 5-HT1A receptor" (Czachura and Rasmussen 2000, read from a shifted dose-response to the agonist; no site named); in slices the agonist's potency to depress firing was reduced "as early as after a 3-day treatment", in approximately 40 per cent of recorded neurons at day 3 and 60 to 80 per cent at day 21, and "At no time" during the treatment was agonist or antagonist radioligand binding modified (Le Poul et al. 1995, slices and autoradiography). **Measured: a reduced functional response of the neuron to the agonist, with binding unchanged. Where the change sits is disputed between two sources** (corrected 12 December 2026; this row first gave it as coupling): Le Poul et al. read their unchanged binding as "suggesting that neither the density nor the coupling of these receptors to G-proteins were probably altered"; Castro et al. 2003 (rat; abstract only, full text owed) report density unchanged and agonist-stimulated GTP-gamma-S binding in the dorsal raphe attenuated, "+3.7 vs. +31.2% in vehicle", and conclude that "fluoxetine-induced desensitization of 5-HT(1A) autoreceptors occurs at G protein level". The disagreement is recorded, not settled | `PROTEIN:HTR1A` on serotonin neurons, `regulates_release`, the SERT entry (`PROTEIN:SLC6A4`). The moved quantity is the neuron's response to the agonist with binding unchanged, so neither an amount node nor an `encodes` edge carries it. A mapping to the receptor's coupling edges (`couples_primary`) **rests on Castro et al. 2003, which this pass did not read in full, against Le Poul et al.'s contrary inference**; it is not proposed until both are read in full | firing and response: two measured sources from two laboratories; site of the change: two sources that disagree, one an abstract only; rodent; the firing is of identified neurons, which the graph does not hold as a node |
| Opioid receptor to adenylate cyclase | sustained morphine (neuroblastoma x glioma hybrid cells) | "a compensatory increase in enzyme activity which is delayed in onset and relatively stable"; it "counteracts the inhibitory influence of morphine" (Sharma, Klee and Nirenberg 1975) | the cyclase's activity; "activating and deactivating neural circuits hours after the initial event" | an opioid receptor node (the abstract does not say which receptor type the cells carry, so no gene is named from it), G alpha i, `g_alpha_regulates_effector` into the cyclase nodes, the cAMP pool | one measured source read (abstract); whether cAMP returns exactly to control is not in the abstract: **not settled**; a cell line |
| Stress axis, CRH and ACTH; **cortisol does not adapt** (row corrected 12 December 2026; it first named cortisol as what returned) | prolonged activation, weeks (clinical series, read through a model) | CRH and ACTH: "The mass growth causes a return to baseline of hypothalamic CRH and ACTH, due to negative feedback by cortisol"; "Exact adaptation is a robust feature of this circuit due to ... integral feedback" (Karin et al. 2020, full text; its equations (6) to (10) pin CRH and ACTH, not cortisol) | the gland masses and cortisol: "the total functional mass of the HPA hormone-secreting glands"; "The changes in functional mass take weeks, due to the slow turnover time of cell mass"; "The enlarged functional masses result in elevated cortisol levels during the stress period, but in adapted (that is, baseline) levels of CRH, ACTH". The sentence this row first quoted, cortisol "returns to baseline levels but ACTH remains blunted", describes the second stage 2 to 6 weeks after the over-activation has stopped: a recovery once the input is removed, which note 6 below says is not adaptation | no node: cell number is not a quantity of the graph ("one structure serves every perturbation", departure A11). The hormone and receptor genes are ordinary nodes where the build holds them (for example the glucocorticoid receptor; presence not checked, no graph being built) | a model fitted to published clinical findings, in a peer-reviewed journal; one source |
| **Not adapting:** locus coeruleus noradrenaline neurons, firing | noradrenaline reuptake inhibition, 2 to 21 days (rat, anaesthetised) | nothing: "a 66% decrease in NA firing activity was observed which further decreased to 80% after 21 days of treatment" (Szabo and Blier 2001) | the alpha-2 autoreceptor's response to clonidine "was unchanged" | `PROTEIN:ADRA2A`, the NET entry (`PROTEIN:SLC6A2`): the same node kinds and relations as the raphe row, and the opposite behaviour | one measured source (abstract) |
| **Not adapting:** D2 receptor number against blockade | sustained antagonism (the 5 December record, section 2.1) | signalling does not return: "more receptors that are nearly all blocked restore 9 per cent of the blockade" (that record, 0.4) | number, by 20 to 40 per cent | `PROTEIN:DRD2`; that record's amount node | that record's sources; not re-read here |
| **Capped:** brain GABA against transaminase inhibition | vigabatrin, weeks to years (patients, occipital 1H spectroscopy) | the pool rises and stops: "elevated twofold" at 3 to 4 g/day; "Doubling the dose from 3 to 6 g/d failed to increase brain GABA further" (Petroff et al. 1996); "2-3 times control values at daily dosage of 3 g" (Mattson et al. 1994) | synthesis, as the authors' hedged inference and not a measurement: "These observations suggest that GABA synthesis may decrease at high GABA levels" (Petroff et al. 1996); "Increased GABA concentrations appear to reduce GABA synthesis in humans as it does in animals" (Petroff and Rothman 1998). The level is not settled in every patient: "a gradual decrease in brain GABA in two patients over 1 to 2 years of treatment" at 6 g/day (Petroff et al. 1996). **Mechanism: not named in the human sources read** (corrected 12 December 2026). Rat sources, abstracts only, name the amount of GAD67 protein: after 7 days of the transaminase inhibitor cortical GABA was up 2.3-fold with "a 75-80% decrease in GAD67 levels", GAD65 unchanged, the change "not associated with a change in GAD67 mRNA levels", and total decarboxylase activity down 30 per cent; "This effect may be mediated by a decreased translation of the GAD67 mRNA and/or a change in the stability of the GAD67 protein" (Rimvall, Sheikh and Martin 1993); "both GABA and GAD67 protein levels reached new steady-state levels after two to four daily injections" (Rimvall and Martin 1994); regional differences (Sheikh and Martin 1998) | the GABA pool (metabolite), ABAT (`catalyzed_by`). **No edge is named for the cap** (corrected 12 December 2026; this row first gave it as the decarboxylase's product-inhibition edge, metabolite `inhibits`, which no source read names). What the rat abstracts name is a slow change in an enzyme's **amount**, set by the pool's level with the transcript unchanged: neither a metabolite `inhibits` edge nor `regulates_transcription_of`, and no relation of the present list holds it. The abstracts do not show that the fall in GAD67 by itself accounts for the plateau (total activity fell by 30 per cent) | the plateau: measured in humans, one laboratory, three reports; the mechanism: rat, one laboratory, three abstracts, none read in full |

What the table shows, in order of how far the evidence goes:

1. **Measured:** near-perfect adaptation of a neuron population's firing under a sustained perturbation, in two
   preparations for cortical or hippocampal populations and in one system (raphe) under the very class of
   perturbation the study's medications apply.
2. **Measured:** the absence of adaptation in a system of the same node kinds (locus coeruleus), and partial or
   capped adaptation in two more (D2 number, GABA; for GABA the plateau is measured and its mechanism is not named
   in the human sources, as the row says; added 12 December 2026).
3. **Inferred:** so membership of the integrator set cannot be read off a node kind or a relation type. It is
   a property of a loop, and it is sourced loop by loop. Putting an integrator on the alpha-2 autoreceptor because
   the 5-HT1A autoreceptor has one would be choosing by analogy, and here the analogy is measured to fail.
4. **Not settled:** how exact "baseline" is. None of the abstracts read gives the adapted level with an interval,
   so a residual of a few per cent cannot be told from zero on what was read. The full texts of Hengen et al. 2013
   (PMC3816084), Slomowitz et al. 2015 (PMC4311497, open access) and Blier and de Montigny 1983 (PMC6564602, no
   abstract at Europe PMC) would give it; Europe PMC's full-text service answered timeouts and HTTP 500 on the day,
   which is a transient answer and not a refusal, and the reads are owed.
5. **Not settled:** ion homeostasis as an adapting system. The repository already holds that astrocytes buffer
   released potassium within seconds (the timescale record's [N20]); whether brain extracellular potassium is held
   against a *sustained* change, and by what, is the subject of Bradbury and Kleeman 1967 ("Stability of the
   potassium content of cerebrospinal fluid and brain") and Hansen 1985, neither of which has an abstract at Europe
   PMC, so nothing is taken from them. Inferred only: a pump whose rate rises with its substrate ion is a
   proportional controller of that ion's level and an exact one of its *flux* (section 2.3), not an integral
   controller of the level.
6. **A distinction that matters for reading sources:** returning to baseline after a *pulse* (an acid load, a
   potassium transient) is what any stable system does and is not adaptation. Adaptation is a return while the
   perturbation is *held*. Every row above is of the second kind. (The stress-axis row was not, as first written:
   it quoted cortisol's return after the over-activation had stopped. Corrected 12 December 2026 to what the model
   holds while the input is held.)
7. **Inferred** (added 12 December 2026, from the corrected stress-axis row): within one loop a quantity can adapt
   while the one downstream of it stays moved. In Karin et al.'s model the gland masses integrate, CRH and ACTH
   return, and cortisol stays raised with the input. That is a third pattern beside the raphe (the regulated firing
   returns) and the locus coeruleus (nothing returns), and it bears the same way on item 3: adaptation belongs to a
   named quantity in a sourced loop.

### 2.3 A pool and its flux: an integrator under three conditions

*Corrected 12 December 2026.* This section was first headed "The one integrator that holds by type" and said that
the typed candidates of 9.167 (2) are integrators "all of them, by mass balance". That generalised K2's special
case. Mass balance gives only that total outflow equals total inflow at a settled state. The rest of what follows
holds under three conditions, which K2 assumes: **(1) supply that does not depend on the pool's own level**, since a
pool made by a reversible step, by a product-sensitive enzyme, by an enzyme whose amount falls as the pool rises or
by transport toward an equilibrium has a restoring force of its own, so its flux does not adapt exactly and its
level has a ceiling set by the supply side; **(2) a single consumer**, since with a second sink the flux through the
perturbed consumer is rerouted and not restored, and what adapts is the sum; **(3) every sink in the graph**, which
row 9.167 (2) already asks. Nothing read says how many brain pools meet (1), and the one counter-case read (GABA)
fails it.

Derived here (K2), then tied to two cases, one measured and one part measured. Take a pool fed at a fixed rate and drained by one saturable
consumer. At the settled state the consumer's flux equals the inflow whatever happens to the consumer: the flux
adapts exactly to a partial loss of the consumer, and the pool is the integrator. The pool's settled level is the
inverse of the consumer's rate law. In fractional units, with the consumer's elasticity at rest e = K/(K + S0)
(9.81's note (2)):

- to first order the pool moves by 1/e times the enzyme's loss: a slope above one whenever the consumer is partly
  saturated (this is one physiological source of the "slopes above one" that open choice O3 asks about);
- exactly, a consumer running at 10 per cent of capacity (e = 0.9) lets the pool rise 1.12-fold for a 10 per cent
  loss and 2.25-fold for a 50 per cent loss, and there is **no steady state** once capacity falls to the inflow
  (a 90 per cent loss); a consumer at 90 per cent of capacity (e = 0.1) doubles the pool for a 5 per cent loss and
  has no steady state at 10.

Measured, lysosomal substrates (Leinekugel, Michel, Conzelmann and Sandhoff 1992, abstract; cultured fibroblasts
with different residual activities of beta-hexosaminidase A or arylsulfatase A, fed labelled ganglioside GM2 or
sulfatide): "degradation increased steeply with residual activity, to reach the control level at a residual activity
of approximately 10-15% of normal. All cells with an activity above this critical threshold had a normal turnover."
That is the derivation's shape: exact adaptation of flux above a threshold, and below it accumulation without a
settled state. (Conzelmann and Sandhoff 1983 is the kinetic model; its abstract says only that it is "based on the
kinetic analysis of a simple model", so the formula is not quoted from it.) What the abstract measures is the
turnover of fed substrate against residual activity; accumulation without a settled state below the threshold is the
model's (the abstract speaks of "substrate accumulation rates"), a sound inference and not a measurement (marked 12
December 2026). The case is also the best one for condition (1): a labelled lipid fed to fibroblasts, whose only
fate is an irreversible lysosomal step.

The counter-case (the GABA row above; corrected 12 December 2026, where this paragraph first read "Measured ... a
pool whose synthesis its own level inhibits"). Measured in humans: under loss of its consumer the pool stops rising
with dose at two to three times rest in the occipital cortex. That its synthesis falls is the authors' hedged
inference, and no human source read names how. Measured in the rat (abstracts only): GABA and the amount of GAD67
protein reach new steady states together within two to four daily injections, the protein lowered with its
transcript unchanged. So a pool whose supply sees its level does reach a settled state under loss of its consumer,
and the form the supply's dependence takes there is a slow change in an enzyme's amount, not an inhibition of the
enzyme by its product.

Inferred, for the graph: the candidates named in 9.167 (2) ("metabolite-kind nodes with an in-edge that consumes
them, such as `depletes_substrate`, currency nodes excluded") are integrators in this sense where the three
conditions above hold, and not otherwise; that is a property to be shown per pool or per class of supply, not a node
kind (corrected 12 December 2026). What physiology asks of a node that meets them is (a) no ceiling of its own and
no bend on the flux edges into it,
which is the session's reading in 9.167 (2); (b) its consumers' edges keeping their maps, also that reading; and (c)
two things the row does not yet say: the pool's settled level is the **inverse** of the consumer's map (the
"consumer law's inverse" that the analysis lists among additions needing an amendment), and where a complete or
near-complete loss leaves no settled state, that absence is the physiology and not a solver failure. Where a pool
does have a cap, as GABA does, the cap is whatever a source names for it, under the rule that a step takes only
what a source names, and not a headroom put on the node (corrected 12 December 2026; this sentence first said "a
product-inhibition edge to be curated"). GABA is the example of a cap that is not an edge the present relation list
holds: an enzyme's amount set by the pool's level, with a clock of days (section 2.5). Applying "no ceiling and no
bend on the in-flux edges" by type to pools whose supply does see their level would be the less physiological
version unless those supply-side dependencies are edges the graph holds, which this pass did not establish; under
the modelling rule it would need a recorded justification.

### 2.4 Does the integrator need a node with no ceiling? Does it need to cross the floor?

- **No bend in range: yes.** Sections 1.2 and 2.1. A Michaelis-Menten or Hill map centred at rest has slope below
  one from the first step above rest, so it leaves a residual at every input (the analysis's S15: 0.062 at an input
  of 0.3 with e = 0.9).
- **No end of range: no.** Every integrator read has one: a fraction of a conserved total (Ma et al.), a receptor's
  response that cannot fall below none, a gland's mass, a channel complement ("in some cases, loss of specific ion
  channels can be compensated; in others, the homeostatic mechanism itself causes pathological loss of function",
  O'Leary et al. 2014, a model). Inferred: the physiological shape is the identity up to a bound, not a soft bend.
  The decided design already has the two pieces: 37f (2)'s floor at -1, which the session reads as not a saturation,
  and 37f (3)'s sourced headroom. The open question in 9.167 (reading (i), "what a node's headroom does") bears
  here: for an integrator a headroom that acts as a hard end of range fits the sources, and one that acts as a soft
  map from rest does not.
- **The floor at -1: an integrator can need to go below it only if it is signed.** The analysis left this for a
  Fable pass ("Whether an integrator must cross the floor at -1"). Inferred from the cases read: none of the
  physiological integrators is a signed quantity. A receptor's response, gland mass, a methylated or phosphorylated
  fraction and a pool are all non-negative, so in fractional units each lives in [-1, its ceiling] and the floor is
  the physiology. What can be asked of an integrator is more than it has: cancelling an 80 per cent blockade by
  receptor number alone needs five times the receptors (K3; 1/(1 - f)), against the 20 to 40 per cent measured. When
  the demand exceeds the range, adaptation is partial, and that is what is measured at D2. The one signed node in
  the graph is `VM_c`, which no source read here makes an integrator.
- **For pools that meet 2.3's three conditions: no ceiling at all, and sometimes no settled state.** This is the
  one place where "no ceiling" is literally the physiology, and it is the pool, not a controller. A pool whose
  supply sees its level has a ceiling set by the supply side (GABA; corrected 12 December 2026).

### 2.5 Which nodes are slow against the exposure's rise

"The exposure's rise" is three to five elimination half-lives. The timescale record's `clears` row holds the
half-lives ("quetiapine t1/2 about 7 h"; "SSRIs 21 to 36 h, fluoxetine 1 to 4 d, norfluoxetine 7 to 15 d"), so the
rise spans about one day to about ten weeks across the study's medications. Against that:

| quantity (node kind; relation that moves it) | its clock | source | against a rise of 1 day to 10 weeks |
| --- | --- | --- | --- |
| ion pools (`changes_ion_pool`) | seconds | timescale record [N20] | fast |
| metabolite pools (`product_of`, `depletes_substrate`) | seconds to tens of minutes; hours for slow pools | timescale record, table row `product_of` | fast |
| cofactor totals (`coproduct_of` synthesis edges; `changes_redox_pool`) | BH4 total half-life 4.4 to 4.6 h; GSH whole pool about 13 h; NAD "t1/2 15 min to 15 hours" across mouse tissues (brain not given in the text) | timescale record [N4], [N13]; Liu et al. 2018, full text | fast |
| cyclase compensation under an opioid agonist | "hours after the initial event" | Sharma, Klee and Nirenberg 1975 | fast |
| immediate-early transcription (`regulates_transcription_of`) | minutes to hours | timescale record [N10] | fast |
| cortical firing-rate homeostasis | 2 days down, 2 to 3 days back | Hengen et al. 2013 | fast for long half-lives, **comparable** for short ones |
| autoreceptor response (5-HT1A; the site of the change is disputed, section 2.2) | detectable at day 3; firing back at 14 to 21 days, with a time course that did not depend on dose and "did not correlate with either plasma or cerebrospinal fluid levels" | Le Poul et al. 1995; Czachura and Rasmussen 2000 | **comparable or slow** |
| amount of a synthesising enzyme set by its product pool (GAD67 protein under raised GABA; no relation of the present list; row added 12 December 2026) | a new steady state of GABA and of GAD67 protein "after two to four daily injections" (rat; abstract only) | Rimvall and Martin 1994 | fast for long half-lives, **comparable** for short ones |
| receptor number (`encodes` into receptor proteins) | D2 half-life 5.6 to 5.9 days; changes within days to two weeks | the 5 December record, section 0 | **comparable or slow** |
| protein abundance in general (`encodes`) | mean lifetime 9.0 days, "turnover spanning four orders of magnitude" | timescale record [12 of 1.2] | **straddles** |
| gland mass (no node) | weeks | Karin et al. 2020 | **slow** |
| covalently inhibited enzyme (`targets`, irreversible) | MAO-B 40 days | timescale record [N17] | **slow** |
| structural lipid pools | effectively non-relaxing | timescale record, section 5 | **slow** at every exposure |
| storage below the capacity threshold (2.3) | never settles; severity tracks residual activity | Leinekugel et al. 1992 | no settled state, for a gene perturbation above all |

Inferred: for a medication the slow set is the adaptive states and protein abundance, as item 40 (3) already names
("transcriptional and adaptive ones"), with one correction from the timescale record that this pass re-reads and
keeps: transcription is fast against the rise, and it is `encodes` and the response and number of receptors that
are slow. For a gene or allele, read "lifelong" at its full level, everything above has settled except the last
row, where nothing settles, and except what development changed (departure A11, not this pass's question).

### 2.6 What this implies for the departures Q18 cites

- **B3 (exact adaptation needs no saturation on the integrator and a gain that can equal one): confirmed as
  physiology, and narrowed in three ways.** (1) The integrator has an end of range, so the physiological statement
  is "no bend inside the range", with the floor and a sourced ceiling kept as hard ends. (2) Integrators are not a
  node kind; they are sourced loops, plus the pools that meet 2.3's three conditions (corrected 12 December 2026;
  first "every pool"). (3) The gain of one is a structural
  fact about a curated loop, so it is specified and not learned; a learned gain "allowed to reach one" is not what
  the sources describe. B3's open remainder, whether an integrator must cross the floor, is answered **no** on the
  cases read (inferred, 2.4).
- **B7 (a positive loop through nodes with no ceiling has no steady state when its slope exceeds one): one part
  sized.** B7's remedy is "a ceiling on some node of every such loop, or gains held below one there". Section 2.3
  shows a second, non-loop way to have no steady state, a pool past its consumer's capacity. There the absence is
  **inferred** from a measured threshold (corrected 12 December 2026; first "measured physiology"): measured is the
  turnover of fed substrate against residual activity, normal above 10 to 15 per cent; accumulation without a
  settled state below it is the model's, and K2's. So a rule that forces a ceiling wherever a level would otherwise
  run away would remove what is, on that inference, a true behaviour in that case. Whether the nine
  populations sourced as unbounded stay so is Q19 and is not addressed here.
- **C5 (each level is a fully settled state; acute and partly adapted states are not read): confirmed, with a
  measured case in each direction.** Raphe: acute suppression, settled baseline, so the registered reading reports
  no change at a node that was suppressed for two weeks and would be over-active on stopping. Locus coeruleus:
  acute suppression, settled suppression, so the registered reading is right. The two differ by a curated fact
  (which autoreceptor desensitises), not by anything a shared gain can learn, and a held-out compound's cone carries
  its own. The 5 December record's recommendation (plateau readings: acute, adapted, lowered) is the design that
  reads all three; this pass adds two things to it (both corrected 12 December 2026). First, the raphe's adapting
  quantity is the autoreceptor's functional response with binding unchanged, so that record's amount node does not
  carry it; whether the change is in the receptor's coupling is disputed between Le Poul et al. 1995 and Castro et
  al. 2003 (section 2.2). Second, the firing is reported back at baseline, which x/(1 + kappa) with a modest kappa
  would not give; but no source read gives the adapted level with an interval (2.2, note 4), and the desensitisation
  was seen in only 60 to 80 per cent of recorded neurons at day 21, so whether the residual is zero is **not
  settled**. (This sentence first read "within measurement, zero", which no measurement read supports.)

### 2.7 Options for the owner (Q18)

None is ruled here. Each option says what it costs in learned parameters, because the standing reading is that a
suggestion specifies and does not add them.

**A. Which nodes 9.167 (2)'s "integrator nodes" are.**

- (A1) *Pools that meet three conditions* (corrected 12 December 2026; first "Pools, by type"). A non-currency
  metabolite or ion pool takes no ceiling and no bend on its in-flux edges, with its consumers' edges keeping their
  maps, where (1) its supply does not depend on its own level, (2) it has a single consumer and (3) every sink is in
  the graph. No learned parameter. This is reading (ii). What the sources support is K2's case and Leinekugel et
  al.'s, not a whole node kind: one derivation and one fibroblast abstract, against one counter-case (GABA). It
  leaves controllers out. Applied **by type**, to every pool with a consumer, it would be the less physiological
  version wherever supply sees the level, unless those supply-side dependencies are edges the graph holds (not
  established here); under the modelling rule that needs a justification recorded with the decision. Which pools
  meet the conditions is a census owed on the v5 graph, with a source per class of supply.
- (A2) *(A1) plus curated adapting loops, each a row with its own source.* First candidate with two sources: the
  5-HT1A autoreceptor's functional response on raphe neurons, the site of the change disputed between two sources
  (section 2.2; corrected 12 December 2026, first "coupling"). The stress axis, if offered at all, is a loop in
  which CRH and ACTH adapt and cortisol does not, and it has no node. Explicitly not candidates on what was read:
  the alpha-2 autoreceptor (measured not to adapt), receptor number at D2 (measured partial). No learned parameter
  if the gain is set by type (B below). It cannot attach until the graph holds the adapting quantity: a response
  state per receptor and cell class (whether that is a coupling state waits on the full texts of Le Poul et al. and
  Castro et al.), which is 9.118's design and the 5 December records' open question (vi).
- (A3) *A node on any loop whose fitted gain comes out at one.* Reading (i) taken literally. It makes membership
  depend on fitted values, and the sources give no physiological meaning to it.
- (A4) *None yet*: leave (2) as a principle until 9.118 is ruled.

  The sources favour (A1) with its conditions, for the pools shown to meet them, and (A2) when 9.118's adaptive
  state exists (corrected 12 December 2026; first "favour (A1) now", without the conditions). Under the
  physiology-first rule (A3) has no support.

**B. Whether the acceptance covers a loop gain reaching one.**

- (B1) *One, by type, on a curated integrator's memory loop; nothing learned.* Closest to the sources' idealised
  integrator. Costs: the round has an eigenvalue structure the analysis checked passes the test (its S15); exact
  adaptation is asserted where the measurement says "baseline" without an interval, and, for the raphe, where the
  desensitisation was seen in 60 to 80 per cent of recorded neurons at day 21 and not in all (added 12 December
  2026).
- (B2) *A sourced residual where one is measured, one otherwise.* Closest to physiology once the full texts are
  read (2.2, item 4). No learned parameter.
- (B3) *A learned gain whose range includes one* (open choice O3's "unbounded or evidence-bounded transform").
  Adds a learned parameter per loop or per relation; under 9.170 a candidate needs sourced bounds, and no source
  read gives a bound other than "at or near one". Not what the sources describe.
- (B4) *Gains stay below one* (the built transform). Then adaptation is partial everywhere: a residual of 16 per
  cent at 0.81 and 2 per cent at 0.98 (the analysis's S15), and no measured row above is reproduced exactly.

**C. What bounds an integrator.** (C1) the floor at -1 and, where sourced, a hard end of range, identity between
(fits 2.1 and 2.4); (C2) no bound at all (fits pools only); (C3) 37f's soft map from rest (does not fit: residual
at every input). This is the same question as 9.167's open "what a node's headroom does", seen at these nodes.

**D. A pool past its consumers' capacity.** Item 40 (4) has no rule for a level with no steady state that is not an
oscillation, and 9.168 records the same gap. Options: (D1) flag it and read no state there (closest to the storage
physiology, which is progressive); (D2) cap the pool at a sourced maximum; (D3) hold gains so that it cannot occur.
(D2) and (D3) are numerical choices against the physiology of 2.3 and would need the stated justification the
modelling rule asks for.

**E. The acute state (C5).** This pass adds no option to the 5 December record's; it supplies the two measured
cases its "acute against adapted" reading can be checked on without symptom labels (raphe firing: differs; locus
coeruleus firing: same), if the graph ever holds a node they map to.

---

## 3. Q16. Conserved pools: which moieties are conserved on the timescale read, and their resting shares

### 3.1 What the graph holds (read from code and from Human-GEM v2.1.1; no graph measured)

A moiety is conserved when a group of atoms passes among several forms and no reaction makes or destroys it. Hofmeyr,
Kacser and van der Merwe 1986 (abstract): "Moiety-conserved cycles are metabolic structures that interconvert
different forms of a chemical moiety (such as ATP-ADP-AMP, the different forms of adenylate), while the sum of these
forms remains constant", and "The conserved sum is seen to be an 'external' parameter". Which metabolites form one
moiety is not computable from stoichiometry alone: "identification of conserved moieties requires data on reaction
atom mappings in addition to stoichiometry" (Haraldsdóttir and Fleming 2016, abstract; open access), which the graph
does not hold. So the families below are the ones the code names, plus the ones this pass looked for by name in
Human-GEM v2.1.1 (`moiety_presence.py`; reaction counts are per compartment copy in the model, not graph edges).

| group | families (forms the model holds) | how the code treats the forms | does A13 bite? |
| --- | --- | --- | --- |
| **Carrier list** (`cofactor_edges.py:48-63`) | biopterin (BH4, BH2, quinonoid BH2, 4a-hydroxy-BH4, the cyclic form); ubiquinone and ubiquinol; cytochrome c and b5 (ferri, ferro); thioredoxin (reduced, oxidised, and the mitochondrial pair); ferredoxins; ascorbate, monodehydroascorbate, dehydroascorbate; lipoamide and dihydrolipoamide; [ACP]; pyridoxal and pyridoxamine phosphate; six one-carbon folates and dihydrofolate | each form is its own free node; its edges are `cosubstrate_of` and `coproduct_of`, with no depletion edge | **yes**: these are the moving moieties with no constraint tying the forms (exploration item 6) |
| **Currency list** (`tag_currency_metabolites.py:48-63`) | adenylates and the other nucleotides; NAD+ and NADH; NADP+ and NADPH; FAD and FADH2; FMN; CoA and acetyl-CoA; SAM and SAH; THF; GSH and GSSG | tagged currency: a node receives and does not send (departure A6). Two stand-in pool nodes per compartment, `REDOX_GSH_<c>` and `REDOX_NADPH_<c>` (`redox_pools.py`), each one node for the reduced form | **not as built**: a held node cannot violate a total. It would bite the moment a currency couple is released (exploration item 19) or the pool nodes gain a partner form |
| **On neither list** (present in Human-GEM v2.1.1 by name) | creatine and creatine-phosphate, with creatinine as the drain; L-carnitine and the acylcarnitines; cobalamin forms; plain folate. Recurring pairs the pair clause catches: 2-oxoglutarate and glutamate, PAPS and PAP, aminoacyl-tRNA and tRNA | ordinary substrates and products with main-substrate gains (creatine, carnitine); carrier edges for the recurring pairs | **yes** for creatine and carnitine, as ordinary two-node loops |
| **Not metabolites** | a medication's bound and free forms at a plasma carrier (`sequesters`); an ion between two compartments (`changes_ion_pool`, with the outside pools held); a receptor's states, which sum to its amount (no state nodes; the 5 December record's amount node); a complex and its members (`member_of`) | varies | the ion and binding cases are conserved in the same sense; a receptor's states are the conserved total behind every "fraction active" integrator of section 2 |

Not done: the left null space of the built stoichiometric sublayer was not computed (no graph), so this is a list by
name and not a census. The item-6 design's finding that about 50 of 62 "de novo" carrier edges on the 12 November
2026 v5 files are redistributions misread because a form is off the list (history; Opus, unconfirmed) means the
carrier families above are incomplete as lists of forms: THF and the polyglutamates, acyl-[ACP] thioesters and
S-acyl-dihydrolipoamides are forms the list omits.

### 3.2 Conserved on which timescale

Two clocks per moiety (the timescale record's section 5, quoting Reich and Sel'kov 1975: "an ultrarapid phase of
cofactor equilibrium can be distinguished from the fast phase of substrate equilibrium"): redistribution among the
forms, and turnover of the total.

| moiety | redistribution | turnover of the total | source | conserved against hours | conserved against weeks or a lifetime |
| --- | --- | --- | --- | --- | --- |
| biopterin | quinonoid BH2 half-life 0.9 to 5 min by autoxidation alone | half-life 4.4 to 4.6 h, turnover time 6.4 to 6.7 h (neuronal cultures) | timescale record [N4], [N5] | roughly, for an hour or two | **no** |
| glutathione | reduction of GSSG fast; "some glutathione turns over rapidly (t 1/2, approximately 30 min in adults)" | whole pool about 13 h in brain | timescale record [N22], [N13] | partly | **no** |
| NAD | redox cycling (not read) | "t1/2 15 min to 15 hours" across mouse tissues; 6 to 12 h in cell culture; consumed "largely by PARPs and sirtuins" | Liu et al. 2018 (full text and abstract) | depends on tissue; brain's value is in a figure, not read | **no** |
| ascorbate | dehydroascorbate "rapidly reduced to ascorbate" in cells | not read as a time. Humans do not make it; the brain's total is set by transport and is strongly retained: scorbutic guinea pig brain "still about 25% of normal" with liver undetectable, and "difficult if not impossible to increase levels for more than a short period above those set by uptake and recycling" | Harrison and May 2009 (full text) | yes | **no**: a transport-set, regulated total, but slow to deplete |
| protein carriers (thioredoxins, cytochromes c and b5, ferredoxins, acyl carrier protein, lipoyl proteins) | electron or group transfer (not read) | the total is a protein amount: brain proteins' mean lifetime 9.0 days with a long tail | timescale record [12 of 1.2] | yes | **straddles**: conserved against a short exposure, not against months |
| ubiquinone, folates, B6, creatine, carnitine, cobalamin, CoA, the adenylates, NADP | not read | not read | none | not settled | not settled |

**So, on the timescale the settle point reads** (the steady state under a sustained exposure, read for medications
after a rise of days to weeks and for a gene as lifelong): **measured**, the three small-molecule totals whose
turnover is sourced move within hours and are therefore not conserved there; **inferred**, the same holds for any
total whose turnover is short against the exposure, which leaves as conserved-at-weeks only totals with turnover of
weeks or more (protein carriers at the short end of exposures; nothing sourced among the small molecules);
**not settled**, the six families of the last row. Conservation is a property of the acute layer (about two hours
and below), where the timescale record and item 6 already put it.

### 3.3 Resting shares

What "share" means here: form i's part of the total, w_i = n_i x_i / T, at rest, in the tissue and compartment of
the node. A share measured in plasma or cerebrospinal fluid, or as free against bound, or after extraction under
conditions that shift the couple, is a different quantity. That is the uniform-method rule's concern, and the table
says which method each number is.

| moiety | resting shares, as far as sourced | method and where | standing |
| --- | --- | --- | --- |
| ascorbate | reduced form more than about 95 per cent: plasma dehydroascorbate "2 uM or less, whereas ascorbate concentrations are 40-60 uM"; brain total "about 1-3 mM", neurons "up to 10 mM", extracellular 200 to 400 uM | review citing primary work; the share is **plasma**, the totals are brain (guinea pig, rat) | one source (Harrison and May 2009, full text); the brain tissue share itself is not given. Second source owed: Rice 2000 (abstract read; no numbers in it) |
| ubiquinone | brain is the exception among tissues: "High levels of reduction, 70-100%, could be observed in human tissues, with the exception of brain and lung" (Aberg et al. 1992, abstract; the brain value is in the full text, not read). Rat cortex mitochondria QH2/Q 0.17, about 15 per cent reduced; reduced form "not detected" in control brain homogenate (Dominiak et al. 2022); "CoQ levels are higher and more reduced in murine heart versus brain" (Vitvitsky et al. 2024, abstract) | extraction and HPLC; Dominiak's values are "under fully oxidizing conditions", which the authors say do "not describe the actual level of mQ reduction under the reducing pressure of the active mitochondrial respiratory chain" | direction agreed by three sources (brain mostly oxidised, unlike heart, liver, kidney); the number is **method-dependent** and not settled |
| biopterin | not sourced for brain. In murine endothelial cells BH2 is "undetectable" at rest and rises to "40% of total biopterin" under high glucose with the total "unaffected" (Crabtree et al. 2008, abstract): a measured case of redistribution at a fixed total, in another tissue | HPLC, cultured endothelial cells | **not settled** for brain. To read: Fukushima and Nixon 1980 (the method paper for reduced biopterins in tissues; no abstract), Hyland et al. 1993 (CSF reference ranges of BH4 and BH2; abstract carries no values) |
| glutathione | not sourced here. Harrison and May cite brain GSH at "2-3 mM" | review | **not settled**: the GSH to GSSG share is in Dringen 2000 (abstract read, no numbers) and Go and Jones 2008 (PMC holds no full text to serve) |
| NAD, NADP | not sourced here | - | **not settled**. Zhu et al. 2015 measured NAD+ and NADH in human brain in vivo (abstract read; the values are in the full text, which PMC does not serve). A caution for whoever reads it: an in vivo total ratio and a free cytosolic ratio from a redox couple are different quantities, and the node needs one of them stated |
| folates, B6, cytochromes c and b5, thioredoxins, ferredoxins, lipoamide, acyl carrier, creatine, carnitine, cobalamin, CoA, adenylates | not sourced here | - | **not settled**; no search done beyond what the log records |

This is the weakest part of the pass and is reported as such: two families have a sourced direction, none has a
brain tissue share from two independent sources. The cause was access, not absence of literature: the works that
carry the numbers are older method papers and reviews whose abstracts hold none, Europe PMC's full-text service
answered timeouts and HTTP 500 throughout the pass (transient; owed), and PMC serves no full text for three of them.
A second route for each is named in the table.

### 3.4 What it implies for A13

**As the analysis states it, A13 is about the wrong layer for the registered reading.** A13 says a conserved pool
needs a loop gain of exactly one, which the strict test refuses, and that leaky edges recover the share-weighted
answer to first order. That is correct for a total that is truly fixed. Section 3.2 says the sourced totals are not
fixed on the timescale read. Derived here and checked numerically (K1; test values):

- Two forms A and B, resting shares 0.2 and 0.8, a source s into A, and a loss at rate eps. Halve the forward
  enzyme.
- **After redistribution, before the total moves**, the answer is the conserved one, (y_A, y_B) = (+0.667, -0.167),
  for any small eps. This is A13's exact formula.
- **At the settled state** the total satisfies source = loss, so the answer depends on which form is lost, and it
  does **not** tend to the conserved answer as eps goes to zero. Loss from A: (0, -0.5), the total down 40 per cent.
  Loss from B: (+1.0, 0), the total up 20 per cent. Loss from both at equal rate constants: (+0.667, -0.167), the
  total unchanged.
- In general the settled state obeys sum over forms of (form i's share of the total's **loss flux**) times y_i =
  the fractional change in synthesis. The weights are shares of the loss flux, not of the pool. Where one form
  carries all the loss, that form is pinned at its resting level, exactly as a regulated node behind an integrator
  is: the total is the integrator and the lost form is what adapts.

A measured instance of the structure, not of the numbers: NAD is "a substrate for signaling enzymes including
poly-ADP-ribose-polymerases (PARPs) and sirtuins", "consumed largely by PARPs and sirtuins" (Liu et al. 2018), which
are "NAD(+)-dependent enzymes" (Zhu et al. 2015); so the loss acts on the oxidised form. Inferred: under a sustained
shift of the redox balance the settled NAD+ level is set by synthesis against consumption and NADH follows the
ratio, rather than the two trading places at a fixed sum. (In the graph both are currency and held, so this is an
illustration.)

So, for each departure and choice the analysis ties to A13:

- **A13 at the settled state: removed as stated, replaced by a narrower requirement.** With the total's source and
  loss edges present, the redistribution loop's gain is one minus the ratio of the loss rate to the interconversion
  rate, not one. Sized for biopterin from the repository's own sourced clocks: between about 0.9 min / 6.7 h = 0.002
  and 5 min / 6.4 h = 0.013, an upper range since enzymatic recycling is faster than autoxidation. The strict test
  ("below one") does not refuse 0.987 to 0.998. The requirement that replaces it: **each moiety's total has its
  source and its loss in the graph, attached to the forms they act on.** That is stoichiometry the model mostly
  holds, not shares; but the item-6 design found that on the 12 November 2026 v5 files the biopterin total had a
  physiological source (SPR) and no physiological loss, only pseudo-reactions (history; Opus, unconfirmed). A
  moiety with no loss edge is an exactly conserved loop in the built graph whatever physiology says, and A13 then
  does bite, as an artefact.
- **A13 at an acute reading: stands as written**, and is the place where resting pool shares are needed. If 9.118
  takes the 5 December record's acute plateau, the forms of each moiety obey a share-weighted sum-to-zero there,
  and the reduced-coordinates proposal of item 6 (a total node per moiety, held at rest on the acute layer and free
  on the settled one) is the form that serves both readings with one structure.
- **A13 for totals slower than the exposure** (protein carriers against a short exposure; structural pools): stands
  for the settled reading too, because the total has not moved by the time the label is observed. The registered
  full steady state lets it move. This is C5 again, at a pool instead of a receptor.
- **The nonlinear remainder A13 notes** (+4.0 exact against +0.8 linearised at a complete loss) is unchanged; it is
  A1's product.
- **C5 of the open-choices report** ("a two-pool moiety A + B = T gives A a ceiling of exactly B0/A0") holds on the
  acute layer and gives those nodes a sourced headroom once shares are sourced (the item-6 design says the same).
  At the settled state the ceiling is not B0/A0, since the total moves.

### 3.5 Options for the owner (Q16)

- (M1) **Judge conservation at the state the registration reads.** Under the registered settled reading, add no
  moiety constraint; instead make "every carrier family's total has a source and a loss edge on a sourced form" a
  check on the v5 build (an engineering count per family, then a curated row where a loss is missing, each from a
  source that names the step, no analogy). No learned parameter. Closest to physiology for the settled state.
- (M2) **Adopt reduced coordinates (a total node per moiety; item 6's C3) now.** Serves an acute reading and the
  settled one. Needs resting shares per moiety, per compartment and perhaps per cell class, which section 3.3 shows
  are mostly not in hand, and it is an addition to 37f (the analysis's list). No learned parameter if every share
  is sourced; a moiety without sourced shares would stay as free nodes and say so.
- (M3) **Leave the forms free (item 6's C0) and state the limit.** What is lost: on the settled reading, nothing
  beyond M1's missing edges; on any acute reading, the forms can rise together.
- (M4) **Order of sourcing, if M2 or an acute reading is wanted.** The families that gate transmitter synthesis
  first (biopterin, B6, ascorbate, the folates: the code's own "neuronal" carrier rule), then the respiratory ones.
  For each: the brain tissue share by one method across the forms, a second source, and the method on the row.
- (M5) **The currency couples.** Held as built, so no share is needed today. If item 19 or the redox pool nodes
  are extended, the same question arrives for the adenylates, NAD, NADP and glutathione, with the added choice of
  free against total concentration.

On the sources read, (M1) is what the settled reading needs and (M2) is what an acute reading would need; they are
not alternatives if 9.118 adds an acute plateau.

---

## 4. Not settled, refusals and failures, in one place

**Not settled by any source read** (each also marked where it arises):

1. How exact the measured adaptations are (a residual with an interval), for visual cortex, hippocampal cultures,
   raphe and the cyclase. Needs the full texts named in 2.2.
2. Whether brain extracellular potassium, or any ion level, adapts to a *held* disturbance. The two named sources
   have no abstract at Europe PMC and were not read.
3. A brain instance of the feedforward adapting class (1.3), and of the antithetic motif.
4. Human in vivo evidence for any adapting row other than the GABA cap: every other measured row is rodent or
   cell culture, and the stress-axis row is a model.
5. The brain tissue shares of every moiety but two, and the turnover of six families (3.2, 3.3).
6. Which form each carrier total's physiological loss acts on (3.4). For biopterin the item-6 design found no
   physiological loss in the 12 November 2026 v5 files (history, Opus); the physiological route was not sourced
   here.
7. Whether synthesis of any carrier total is regulated by one of its own forms. If it is, that form is pinned at
   the settled state by a second mechanism. Not read.
8. Which pools in the graph have a supply that sees their own level, as GABA's does (a cap from the supply side,
   by whatever mechanism a source names), and which have none (no settled state past capacity). A curation
   question, row by row. (Corrected 12 December 2026; first "a product-inhibition edge like GABA's".)
9. Where the raphe autoreceptor's desensitisation sits (added 12 December 2026). Le Poul et al. 1995 infer no change
   in density or coupling from unchanged binding; Castro et al. 2003 measure attenuated agonist-stimulated
   GTP-gamma-S binding with density unchanged. Both were read as abstracts; both full texts are owed (Castro et al.
   is not in Europe PMC: the publisher's page through the reader, or the owner's copy).
10. How the GABA plateau in humans comes about (added 12 December 2026). The rat abstracts name the amount of GAD67
    protein; Rimvall, Sheikh and Martin 1993 and Rimvall and Martin 1994 are owed in full, and no human source for
    the mechanism was found.
11. Which pools of the graph meet section 2.3's three conditions (added 12 December 2026).

**Failures of a source, with the second source tried** (none is a refusal by a site, and no permission request was
made or withdrawn):

- Europe PMC's `fullTextXML` service, through `experiments/read_public_page.py`: a timeout and then HTTP 500 for
  PMC3068210 (four attempts, 17:58 to 18:02 UTC), a timeout for PMC4311497 and PMC4352772, HTTP 500 for PMC2649700
  (18:16 UTC). Transient answers under the 429/500/503 rule; the same addresses are owed a retry. Second route
  taken: the PubMed connector's full-text tool, which served PMC3068210, PMC2649700, PMC5932087, PMC7364861 and
  PMC8778810.
- The PubMed connector reported "PMC sent no full text" for PMC2601570 (Go and Jones 2008), PMC4352772 (Zhu et al.
  2015) and PMC2749762 (Ni et al. 2009). Their abstracts are what was read. Third route not tried: the publishers'
  pages through the reader.
- One Europe PMC search answered HTTP 502 and one timed out; each was repeated and read.
- No abstract exists at Europe PMC for Blier and de Montigny 1983, Bradbury and Kleeman 1967, Hansen 1985 or
  Fukushima and Nixon 1980; nothing is asserted from them. Conzelmann and Sandhoff 1983 has an abstract that states
  no result; the result is quoted from Leinekugel et al. 1992 instead.
- PMC4311497, PMC3816084, PMC6564602, PMC4109293 and PMC5832733 were not requested through the connector after
  step 10, to keep the pass within its budget; they are the first reads owed.

**Text addressed to an AI.** The PubMed connector attaches to every result a notice instructing the reader to
attribute PubMed and to give each article's DOI as a link. It is the tool's own standing notice and not text on a
page; it is reported here as the rule asks, and section 7 gives every DOI. No page read carried text addressed to an
AI assistant.

---

## 5. Questions for the owner

Each can be answered by its letter; section 2.7 and 3.5 give the options in full.

1. **Which nodes are 9.167 (2)'s integrator nodes?** (A1) pools that meet three conditions: supply that does not
   depend on the pool's level, a single consumer, every sink in the graph; (A2) those pools plus curated adapting
   loops, each from its own source, attached once 9.118's adaptive state exists; (A3) any node on a loop whose
   fitted gain is one; (A4) none until 9.118 is ruled. The sources support (A1) only under its conditions (one
   derivation and one fibroblast abstract, against the GABA counter-case, where supply sees the level) and (A2) row
   by row, and show a same-kind counter-case (the alpha-2 autoreceptor) against deciding by kind. Taking (A1) **by
   type**, for every pool with a consumer, would be the less physiological version where supply sees the level and
   would need a recorded justification. (A2)'s first candidate is the 5-HT1A autoreceptor's functional response on
   raphe neurons, with the site of the change disputed between two sources; the stress axis is a loop in which CRH
   and ACTH adapt and cortisol does not. (Corrected 12 December 2026; this question first offered (A1) as "pools by
   type" and said the sources support it "as a kind".)
2. **Does your acceptance of 9.167 (2) cover the loop gain reaching one?** (B1) yes, as a unit gain set by type on
   a curated integrator, nothing learned; (B2) a sourced residual where one is measured, one otherwise; (B3) a
   learned gain whose range includes one; (B4) no, gains stay below one and adaptation is partial.
3. **What bounds an integrator node?** (C1) the floor at -1 and a hard end of range where sourced, with no bend
   between; (C2) nothing; (C3) 37f's soft map. This is 9.167's open "what a node's headroom does" at these nodes.
4. **A pool past its consumers' capacity has no settled state; for storage that is inferred from a measured
   turnover threshold** (corrected 12 December 2026; first "the measured physiology").
   (D1) flag it and read no state; (D2) cap the pool at a sourced maximum; (D3) hold gains so that it cannot occur.
   (D2) and (D3) are numerical choices and would need a recorded justification.
5. **Conserved pools.** (M1) under the settled reading, add no moiety constraint and instead check that every
   carrier total has a source and a loss edge on a sourced form; (M2) reduced coordinates with a total node per
   moiety, which also serves an acute reading and needs resting shares; (M3) leave the forms free and state the
   limit. (M1) and (M2) are not exclusive if 9.118 adds an acute plateau.
6. **A follow-up pass for the resting shares?** They are mostly not settled (3.3). It needs full texts this pass
   could not obtain: either the Europe PMC retries, or copies you can supply of Fukushima and Nixon 1980, Aberg et
   al. 1992, Zhu et al. 2015, Go and Jones 2008, Dringen 2000 and Rice 2000. Say whether to queue it, and whether
   the transmitter-synthesis carriers go first (M4).
7. **Two words to settle so later passes read you rightly:** whether "integrator node" in your acceptance meant a
   controller that brings something back to a set point, a pool, or 9.118's adaptive state (section 1.1 sets the
   three side by side); and whether "no saturation" there means no bend on the node's settled level, which is how
   this record and row 9.167 read it (section 1.2).

---

## 6. Where each part of the brief is answered

| brief | section |
| --- | --- |
| Q18: where perfect or near-perfect adaptation holds | 2.2 (table and its seven notes), 2.3 |
| Q18: whether its integrator needs a node with no ceiling | 1.2, 2.1, 2.4 |
| Q18: which nodes are slow against the exposure's rise | 2.5 |
| 9.167 (2): candidates by node kind and example, with sources | 1.1, 2.2, 2.3, 2.7 A |
| whether the acceptance should cover a loop gain reaching one | 2.1, 2.7 B, question 2 |
| what it implies for B3, B7, C5 | 2.6 |
| Q16: which moieties are conserved on the timescale read | 3.1, 3.2 |
| Q16: their resting shares | 3.3 (mostly not settled) |
| what it implies for A13 | 3.4 |
| options for the owner | 2.7, 3.5, 5 |
| measured, inferred, not settled kept apart | marked in place; collected in 4 |

---

## 7. Works relied on, and how each was read

For the Opus steps (licence verification and `docs/references.bib` entries; none was done here). "EPMC abstract"
means the Europe PMC REST record read through `experiments/read_public_page.py` and saved in the pass folder under
the name given (its `.json` beside it holds the address, time and SHA-256). "Connector" means the PubMed connector.
All are journal articles in peer-reviewed journals; none is a preprint.

| work | identifiers | copy read | saved as |
| --- | --- | --- | --- |
| Yi, Huang, Simon, Doyle 2000, PNAS 97:4649 | PMID 10781070; PMC18287; doi 10.1073/pnas.97.9.4649 | EPMC abstract | `2f3bcc8a822f260d.txt` |
| Ferrell 2016, Cell Syst 2:62 | PMID 27135159; doi 10.1016/j.cels.2016.02.006 | EPMC abstract | `8c136bcbde07becb.txt` |
| Ma, Trusina, El-Samad, Lim, Tang 2009, Cell 138:760 | PMID 19703401; PMC3068210; doi 10.1016/j.cell.2009.06.013 | full text (author manuscript), connector | `pubmed_connector_fulltext_PMC3068210.json` |
| Qian, Del Vecchio 2018, J R Soc Interface 15:20170902 | PMID 29436515; PMC5832733; doi 10.1098/rsif.2017.0902 | EPMC abstract | `21dac4cf2b959c70.txt` |
| Ni, Drengstig, Ruoff 2009, Biophys J 97:1244 | PMID 19720012; PMC2749762; doi 10.1016/j.bpj.2009.06.030 | EPMC abstract | `a86a4628b5802ea6.txt` |
| Briat, Gupta, Khammash 2016, Cell Syst 2:15 | PMID 27136686; doi 10.1016/j.cels.2016.01.004 | EPMC abstract | `cbf537d9d6ce0a24.txt` |
| Aoki et al. 2019, Nature 570:533 | PMID 31217585; doi 10.1038/s41586-019-1321-1 | EPMC abstract | `beaaa6d46a48f55d.txt` |
| O'Leary, Williams, Franci, Marder 2014, Neuron 82:809 | PMID 24853940; PMC4109293; doi 10.1016/j.neuron.2014.04.002 | EPMC abstract | `00cfeee167db5924.txt` |
| Hengen, Lambo, Van Hooser, Katz, Turrigiano 2013, Neuron 80:335 | PMID 24139038; PMC3816084; doi 10.1016/j.neuron.2013.08.038 | abstract, connector | `pubmed_connector_abstracts_2026-12-12.md` |
| Slomowitz et al. 2015, eLife 4 | PMID 25556699; PMC4311497; doi 10.7554/eLife.04378 | abstract, connector | same file |
| Sharma, Klee, Nirenberg 1975, PNAS 72:3092 | PMID 1059094; PMC432926; doi 10.1073/pnas.72.8.3092 | abstract, connector | same file |
| Czachura, Rasmussen 2000, Naunyn-Schmiedeberg's Arch Pharmacol 362:266 | PMID 10997729; doi 10.1007/s002100000290 | EPMC abstract | `bbe969bf3369e57c.txt` |
| Le Poul et al. 1995, Naunyn-Schmiedeberg's Arch Pharmacol 352:141 | PMID 7477436; doi 10.1007/bf00176767 | EPMC abstract | `127a777ad2032940.txt` |
| Szabo, Blier 2001, Eur J Neurosci 13:2077 | PMID 11422448; doi 10.1046/j.0953-816x.2001.01583.x | EPMC abstract | `ff0ffeead398e81d.txt` |
| Karin et al. 2020, Mol Syst Biol 16:e9510 | PMID 32672906; PMC7364861; doi 10.15252/msb.20209510 | full text, connector (Europe PMC marks it open access) | `pubmed_connector_fulltext_PMC7364861.json` |
| Leinekugel, Michel, Conzelmann, Sandhoff 1992, Hum Genet 88:513 | PMID 1348043; doi 10.1007/bf00219337 | EPMC abstract | `127a777ad2032940.txt` |
| Conzelmann, Sandhoff 1983, Dev Neurosci 6:58 | PMID 6421563; doi 10.1159/000112332 | EPMC abstract (states no result; named only) | `f8ea2c320e60ca07.txt` |
| Petroff, Rothman, Behar, Mattson 1996, Neurology 46:1459 | PMID 8628502; doi 10.1212/wnl.46.5.1459 | EPMC abstract | `defa3bf02710cf8f.txt` |
| Petroff, Rothman 1998, Mol Neurobiol 16:97 | PMID 9554704; doi 10.1007/bf02740605 | EPMC abstract | same file |
| Mattson, Petroff, Rothman, Behar 1994, Epilepsia 35 Suppl 5:S29 | PMID 8039467; doi 10.1111/j.1528-1157.1994.tb05963.x | EPMC abstract | same file |
| Hofmeyr, Kacser, van der Merwe 1986, Eur J Biochem 155:631 | PMID 3956502; doi 10.1111/j.1432-1033.1986.tb09534.x | EPMC abstract | `2db825987e716cb9.txt` |
| Haraldsdóttir, Fleming 2016, PLoS Comput Biol 12:e1004999 | PMID 27870845; PMC5117560; doi 10.1371/journal.pcbi.1004999 | EPMC abstract (open access) | `51ae57d696a01c3d.txt` |
| Liu et al. 2018, Cell Metab 27:1067 | PMID 29685734; PMC5932087; doi 10.1016/j.cmet.2018.03.018 | full text (author manuscript), connector; abstract, EPMC | `pubmed_connector_fulltext_PMC5932087.json`; `5ec3b56afcf0a00e.txt` |
| Zhu, Lu, Lee, Ugurbil, Chen 2015, PNAS 112:2876 | PMID 25730862; PMC4352772; doi 10.1073/pnas.1417921112 | EPMC abstract (PMC serves no full text) | `a2cc02bb4af5b737.txt` |
| Harrison, May 2009, Free Radic Biol Med 46:719 | PMID 19162177; PMC2649700; doi 10.1016/j.freeradbiomed.2008.12.018 | full text (author manuscript), connector | `pubmed_connector_fulltext_PMC2649700.json` |
| Aberg, Appelkvist, Dallner, Ernster 1992, Arch Biochem Biophys 295:230 | PMID 1586151; doi 10.1016/0003-9861(92)90511-t | EPMC abstract | `730d12294df1b62d.txt` |
| Dominiak et al. 2022, Int J Mol Sci 23:896 | PMID 35055078; PMC8778810; doi 10.3390/ijms23020896 | full text, connector, returned inline; sentences copied by hand (Europe PMC marks it open access) | `pubmed_connector_fulltext_PMC8778810_extract.md`; abstract in `d641858c05ebbf85.txt` |
| Vitvitsky et al. 2024, J Biol Chem 300:107301 | PMID 38641068; PMC11109469; doi 10.1016/j.jbc.2024.107301 | EPMC abstract (open access) | `d641858c05ebbf85.txt` |
| Crabtree, Smith, Lam, Goligorsky, Gross 2008, Am J Physiol Heart Circ Physiol 294:H1530 | PMID 18192221; PMC2722919; doi 10.1152/ajpheart.00823.2007 | EPMC abstract (illustration only; endothelial cells) | `96831789c232eb68.txt` |

**Added by the fix pass of 12 December 2026** (found by the substance check, re-read by the fix pass; Europe PMC
abstracts only, saved with address, time and SHA-256 in
`.../scratchpad/fable_queue_1212/CHECK-SETTLE-INTEGRATORS/pages/`; journal articles; none read in full, none with a
`docs/references.bib` entry, and nothing is to rest on one of them until it is read in full):

| work | identifiers | copy read | saved as |
| --- | --- | --- | --- |
| Castro, Diaz, del Olmo, Pazos 2003, Neuropharmacology 44:93 | PMID 12559126; doi 10.1016/s0028-3908(02)00340-4 | EPMC abstract | `44ca50cfa6da384e.txt` |
| Rimvall, Sheikh, Martin 1993, J Neurochem 60:714 | PMID 8419546; doi 10.1111/j.1471-4159.1993.tb03206.x | EPMC abstract | `652060b3f5ca7fab.txt` |
| Rimvall, Martin 1994, J Neurochem 62:1375 | PMID 8133268; doi 10.1046/j.1471-4159.1994.62041375.x | EPMC abstract | same file |
| Sheikh, Martin 1998, J Neurosci Res 52:736 | PMID 9669322; doi 10.1002/(sici)1097-4547(19980615)52:6<736::aid-jnr12>3.0.co;2-x | EPMC abstract (named for the regional finding only) | same file |

**Read and not used for any claim** (abstract without the needed content, or no abstract): Rice 2000 (PMID 10782126),
Dringen 2000 (PMID 10880854), Go and Jones 2008 (PMID 18267127), Hyland et al. 1993 (PMID 7689195), Fukushima and
Nixon 1980 (PMID 7356152), Blier and de Montigny 1983 (PMID 6304261), Bradbury and Kleeman 1967 (PMID 6036340) and
1969 (PMID 5352043), Hansen 1985 (PMID 3880896), Petroff et al. 1996 Neurology 47:1567 (PMID 8960747) and 1999
(PMID 10403220), Szabo and Blier 2001 Neuropsychopharmacology (PMID 11750178).

**Quoted from repository records and not re-read here:** the timescale record's sources [N3], [N4], [N5], [N10],
[N13], [N17], [N20], [N22] and [12 of 1.2] (Fable 5.1, 26 October 2026; its Consensus-only sources re-read through
PubMed on Fable on 6 November 2026); the 5 December records' sources on receptor number and the moderator model.
A claim here that rests on one of them rests on that record's reading.

**Licences.** None was verified (Opus work). What the copies read say, for whoever verifies: Europe PMC's records
mark Karin 2020, Haraldsdóttir and Fleming 2016, Dominiak 2022 and Vitvitsky 2024 as open access; the connector's
full texts of Ma 2009, Liu 2018 and Harrison and May 2009 are PMC author manuscripts and carried no licence field.

---

## 8. Files

- Pass folder (third-party pages, not in any worktree):
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-INTEGRATORS_pages/`.
  It is in the session's scratch space, which a reboot can clear; nothing in it needs the owner to fetch again
  except the hand-copied Dominiak extract, which is from an open-access article.
- Tools and outputs, beside it in `SETTLE-INTEGRATORS_tools/`: `epmc.py` (Europe PMC through the reader, one request
  a second), `ft.py` (copies a connector full text into the pass folder and prints matching sentences),
  `moiety_presence.py` with `moiety_presence_v2.1.1_output.txt`, `derivation_checks.py` with
  `derivation_checks_output.txt`, and the search outputs `q18_batch1.txt`, `q16_batch1.txt`, `q16_batch2.txt`.
- **The four computations** (test values; no graph, no physiology). K1: the two-form moiety with a slow source and
  loss, integrated to the redistribution plateau and solved at the settled state (3.4). K2: a pool between a fixed
  inflow and one Michaelis-Menten consumer (2.3). K3: receptor number needed to offset a blockade, 1/(1 - f) (2.4).
  K4: residual of a leaky and of a bounded integrator (2.1).
