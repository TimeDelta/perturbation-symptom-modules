# Check of substance: `settle_products_and_ratios_2026-12-12.md` (pass SETTLE-PRODUCTS)

> **What this is.** An independent check of the substance of the record, made on 12 December 2026 on Fable 5.2
> (`claude-fable-5-2`, named by the system prompt and checked before any work). It tries to refute each conclusion:
> whether each source supports what it is cited for when read in context, whether measured, inferred and open
> statements are kept apart, which sources should have been tried, and whether each proposal follows the modelling and
> source rules of CLAUDE.md. It edits nothing but this file and its progress log
> (`settle_products_and_ratios_2026-12-12.check.progress.md`). It rules nothing.
>
> **What was re-read.** Every saved abstract the record quotes (20 works); the one full text the record read
> (Liebermeister and Klipp 2006) around each quotation; the draft operator table and its SITE definition
> (`non_sum_aggregators_2026-12-09.md` section 1.1; `_math` line 82); `configs/occupancy_calibration.json`;
> `docs/nonlinearity_inventory.md` line 24.
>
> **What was read that the record did not read** (three full texts; saved in the scratchpad folder
> `check_settle_products/`, named in the progress log with their SHA-256):
>
> - Ishikawa et al. 2017, Europe PMC fullTextXML for PMC5266272 (HTTP 200 at 19:09 UTC);
> - Park et al. 2016, PMC4912430, through the PubMed connector's full-text tool (according to PubMed;
>   [doi](https://doi.org/10.1038/nchembio.2077));
> - Hackett et al. 2016, PMC5414049, through the same tool (according to PubMed;
>   [doi](https://doi.org/10.1126/science.aaf2786)).
>
> **What could not be read.** Europe PMC fullTextXML answered HTTP 500 (busy, not a refusal) for PMC2189774,
> PMC4912430, PMC19957, PMC16677, PMC5414049, PMC1214416 and PMC3482385 from 19:17 UTC, each requested once, and an
> earlier request for PMC2189774 hung. The PubMed connector
> answered "PMC sent no full text" for PMC2189774 (Wyllie and Chen;
> [doi](https://doi.org/10.1038/sj.bjp.0706997)) and PMC19957 (Jones et al.;
> [doi](https://doi.org/10.1073/pnas.95.7.4029)). The requests to repeat on `www.ebi.ac.uk` are in section 6.
>
> **Licences** were not verified (Opus work); the three full texts are used here only to check the record.

## 1. Verdict in brief

The record's frame holds: in what was read, a single process's law is a product of what it requires, a settled shared
level is a ratio, and a sum is the law of parallel routes and the first-order form of the rest. Every number of K1 to
K9 was re-derived independently and reproduces. The repository documents are described correctly except in one place
(N1). No gene is assigned anywhere, the graph version is named on every count, and the cross-species pairing of
occupancy with level is flagged by the record itself.

Four conclusions do not stand as written. Each rests on a source that, read in its full text or in the whole of its
abstract, says less than, or something different from, what it is cited for:

- **B1.** Rows 1 and 2 do not rest on two independent sources. Hackett et al. assume the convenience law of
  Liebermeister and Klipp and report that it explains "much" of the flux variation for half of 56 reactions.
- **B2.** "No steady state at a 50 per cent loss of a pool's only consumer" is attributed to measured saturation
  (Park et al.). The full text excepts exactly the enzymes this would apply to, and the record's own reading of Kacser
  and Burns needs the opposite condition.
- **B3.** For the complex (row 7): the three sources measure the removal of unpartnered subunits for a subset of
  subunits, not the law of the complex's amount; the one complex whose level was measured was not at a tie at rest; and
  the narrowing "one member perturbed: minimum, product and sum agree" is false for a partial loss of a member held in
  excess.
- **B4.** "A modulator is not a factor on the output" is stated as what was read. The abstract cited says "binding
  and/or signaling", it is a review of G protein-coupled receptors, and the modulator rows the repository holds sit on
  a ligand-gated channel.

Fifteen non-blocking findings follow in section 3. The most useful of them is N4: with occupancy defined as PET
measures it (the endogenous ligand present), the one-site ratio and the product coincide exactly, so the record's
ratio-against-product question at row 14 is a question of how occupancy is defined.

## 2. Blocking findings

### B1. Rows 1 and 2: Hackett et al. 2016 is not an independent measurement of the product form

**What the record says.** Section 1's table rests row 1 on "a mechanism (full text) and a flux measurement in yeast
(abstract)". Row 1 lists Hackett under "Measured". Section 8: "Rows resting on two independent sources: ... row 1 and
2's product form (Liebermeister and Klipp 2006, a mechanism; Hackett 2016, a measurement)".

**What the source says, in its full text** (according to PubMed, PMC5414049):

- "For all reactions, we applied a reversible Michaelis-Menten rate law that assumes random-order enzyme mechanism and
  competitive binding of substrates and products (4, 28, 29)", and elsewhere "an extended form of the convenience
  kinetics rate law (28, 29), which assumes a random-order mechanism with explicit grouping of metabolites based on
  binding sites". The form is assumed, and it is the law Liebermeister and Klipp named.
- "For 50% of the reactions, Michaelis-Menten kinetics explained much of the physiological flux variation
  (R^2 > 0.35)." And: "For 17 reactions, generalized Michaelis-Menten kinetics fit the data reasonably well
  (R^2 > 0.35), and was supported over any regulation. We additionally identified 29 reactions for which
  physiologically-relevant regulation was supported". The data were sufficient for 56 reactions.
- The abstract itself says only that the authors "assessed the extent to which flux can be explained by" such a
  relationship. It does not say the extent was high.

**Why it matters.** The study did not compare a product form with a sum or any other form; it fitted one assumed form.
A threshold of R^2 above 0.35 on half the reactions is weak support for the form, and none for it against an
alternative. As to form the two sources are one (the second adopts the first's law), so rows 1 and 2 rest on one
source for the product form, plus a measurement that the form is adequate at a low bar for part of yeast central
metabolism.

**Also in the full text, and useful to the record:** isoenzymes enter as a sum of E_h k_cat^h (support by assumption
for row 1's routes); the assumed denominator groups reactants by binding site, with a shared term within a site and a
product across sites, which is neither row 2's FACTOR-per-substrate nor its SITE-over-all; and "If enzymes were
running near V_max in all conditions, the only way to control flux would be through enzyme concentrations. Instead ...
nutrient-limited yeast overexpress enzymes", which bears on B2.

**What to change.** Move Hackett from "Measured" support for the form to: an assumed form, adequate (R^2 > 0.35) for
50 per cent of 56 yeast reactions. Remove rows 1 and 2 from the list of rows resting on two independent sources.
CLAUDE.md does not require a second source here (Liebermeister and Klipp is peer reviewed), so the rows stand; the
stated evidential basis does not.

### B2. Row 2 and section 5: "no steady state at a 50 per cent loss" does not follow from Park et al. 2016

**What the record says.** Row 2: Park's abstract shows "for most substrate edges the factor is at least half saturated
at rest (e below 0.5) ... with e below 0.5, a 50 per cent loss of a pool's only consumer already has no steady state."
Section 5, under "Sized": "with a saturable consumer already half saturated, no steady state at a 50 per cent loss
(K1)".

**What the source says, in its full text** (according to PubMed, PMC4912430):

- "metabolite concentration exceeding K_m for roughly two-thirds of sites in each case (Fig. 6a)";
- "the ubiquitous cofactors ATP, NAD+, and NADPH were almost always saturating";
- "Central carbon metabolite concentrations were often near K_m";
- "the concentrations of the substrates of degradative enzymes (e.g. of nucleotide catabolism) were typically below
  K_m. Such pathways are presumably useful only when substrate concentrations rise";
- the mammalian line is immortalised baby mouse kidney cells, grown in "nutrient-rich conditions including high
  glucose".

**Three problems.**

1. *The source excepts the class the conclusion is applied to.* A "pool's only consumer" is a clearing or degradative
   step. The full text says substrates of degradative enzymes sit typically below K_m, that is, e above 0.5.
2. *The saturated sites are largely the ones the model does not move.* The cofactors named as almost always
   saturating are the currency metabolites the record's own section 4.3 says are held. For the substrate edges that do
   move, the source says "often near K_m" for central carbon.
3. *The record contradicts itself.* Section 4.2 reads Kacser and Burns' heterozygote as "-0.5 on the enzyme, about
   +1.0 on the substrate term, product unchanged". A saturation term can double only if it is below one half at rest,
   that is, only if e is above 0.5 (re-derived in the progress log, step 7). Under the reading of Park that row 2
   takes, most heterozygotes would have no steady state, which is the opposite of what Kacser and Burns' abstract
   reports as the common case. The reconciliation exists and is not in the record: production is not fixed
   (product inhibition and reversibility lower it as the pool rises), and for a reaction near equilibrium the
   driving-force term of row 3 gives a high elasticity even at a saturated site. Hackett's full text makes the same
   point from data (quoted in B1).

**What stands.** K1's algebra is right: for one irreversible saturable consumer with a fixed input, no steady state
exists once f reaches e. That is a derived statement about a law. The wider statement, that this is the common case at
rest, is not supported, and for clearing enzymes the source read says the reverse.

**What to change.** Withdraw the attribution of "e below 0.5" to measured saturation for consumers of pools, or give
it with Park's three qualifications. State the conflict with the Kacser and Burns reading and its resolution. Keep
"no steady state" as K1's conditional result. The sibling pass on resting concentrations is the place for brain
values, as the record says.

### B3. Row 7: what the three sources measure, and the false narrowing

**What the record says.** Section 1: "close to a minimum for obligate assemblies ... three independent measurements
(abstracts)". Row 7: "Measured: cells keep complex members stoichiometric and remove the excess." Sections 4.3 and 5
(narrowed): "a complex with one member perturbed: minimum, product and sum of that one edge agree". Row 7: "at rest
with stoichiometric members every member is limiting".

**What the sources say.**

- *Ishikawa et al. 2017, full text* (Europe PMC, PMC5266272). The method raises gene copy number. Compensation is not
  general over subunits: "the dosage-compensated genes encoding complex subunits constitute approximately 10% of the
  genome, subunit genes constitute 33% of the yeast genome. This suggests that there are other rules to distinguish
  between the compensated subunits and the uncompensated ones"; its table lists compensated subunits as 2 of 2, 2 of
  3, 6 of 7, 1 of 1 and 2 of 4 tested, in a screen of one chromosome. The one complex whose level was measured:
  "the levels of the TAP-tagged version of the Rbg1–Tma46 complex decreased and increased upon an increase in RBG1 and
  TMA46 copy numbers, respectively (Fig 6F)". Raising the partner raised the complex, so at rest the complex was
  limited by Tma46 and Rbg1 was in excess: not a tie. (The fall on raising RBG1 concerns the tagged version, with
  which untagged copies compete, so it does not test any law.) The abstract's sentence on this, "we observed changes
  in the levels of a complex when its subunit stoichiometries were perturbed", is not quoted in the record. The paper
  also cites a complex where a member's deletion "does not affect the protein level of the other subunits and results
  in only a small decrease in enzyme activity" (Ost3 or Ost6, functionally redundant members).
- *McShane et al. 2016, abstract.* Subunits "produced in super-stoichiometric amounts". So some members are in excess
  at synthesis.
- *Taggart and Li 2018, abstract.* "obligate components of multiprotein complexes are produced in proportion to their
  stoichiometry, indicating that their abundances are already precisely tuned at the synthesis level". The abstract
  poses precise synthesis as the alternative to "rely[ing] on degradation to mitigate imprecise production" and
  finds for precise synthesis. It does not say that an imbalance is corrected by degradation; the record's sentence
  "so the correction of an imbalance is by degradation of the excess, as the two sources above say, not by making
  less" joins two sources this one sets apart.

**Three problems.**

1. *None of the three measures the law of the complex's amount.* They measure that unpartnered subunits are degraded
   (two sources, for a subset of subunits) and that synthesis is proportional (one source). The minimum follows from
   tight binding in K3, whatever happens to the excess; the degradation of orphans is indirect evidence of tightness.
   So the minimum is **inferred** (the record's own word in the body), and section 1's "three independent
   measurements" overstates it. The case that separates minimum from product, two members lowered together, was
   measured by none.
2. *McShane and Taggart–Li disagree on whether members are in excess at rest*, and the record cites them as agreeing.
   The disagreement decides the next point.
3. *The narrowing is false away from a tie.* "One member perturbed: minimum, product and sum agree" holds for a
   complete loss, or from a rest where every member is limiting. For a partial loss of a member held in excess, the
   minimum gives no change and the product gives the full fraction: with tight binding and rest at A = 2, B = 1,
   halving A changes the complex by -0.03, against -0.5 under a product (progress log, step 7). Partial losses of one
   member are not rare in the study: a compound entered at an occupancy below 1 on one subunit, and a heterozygous
   loss. McShane's abstract and Ishikawa's Rbg1 case say members in excess exist. So for these the choice between
   minimum and product matters at a single member, and it matters at first order.

**What stands.** "Nearer a minimum than a product for tightly bound assemblies" as an inference from K3, with orphan
degradation as supporting evidence for a subset. The record's "not settled" items (which complexes are obligate) stand.

**What to change.** In section 1 and section 8, state row 7's basis as a derivation (K3) with indirect support from
two measurements of orphan degradation in a subset of subunits, and one of proportional synthesis. Quote Ishikawa's
complex-level result. Record the McShane against Taggart–Li disagreement. Replace the narrowing bullet with its
condition (complete loss, or every member limiting at rest) and add the excess-member case to "Sized". Add to "not
settled": which members are held in excess at rest, which a minimum needs and a product does not.

### B4. Row 5 and sections 1 and 5: "a modulator is not a factor on the output"

**What the record says.** Section 1: "Two premises of the draft table do not match what was read: ... a modulator is
not a factor on the output." Section 5: the allosteric modulator's "physiological default" is "a change of the
ligand's constant, not a factor on the output".

**What was read.** One abstract, Christopoulos and Kenakin 2002, a review of G protein-coupled receptors. It says
ternary complexes "display altered binding and/or signaling properties", and names "a ceiling level to the allosteric
effect". It gives no equation and no statement that affinity modulation is the usual case. The formula of K4 is the
pass's own derivation of a model the abstract names only in general terms; the record says this in the body of row 5,
and says that an efficacy modulator multiplies the output at every occupancy.

**Three problems.**

1. *The headline is stronger than the body and than the source.* "And/or signaling" leaves both kinds open. Which is
   the default is not something the abstract says.
2. *The source's receptor class is not the class the repository's modulator rows are in.* The rows marked as positive
   allosteric modulators that the worktree holds in its curated targets file (70 rows) sit on GABA-A subunits, a
   ligand-gated channel. No source on modulation of a ligand-gated channel was read. The study sheet cites the same
   review for the same purpose, so this is inherited, but the record presents it as a new reading.
3. *The deciding quantity is the transmitter's occupancy where the receptor sits*, which the record names (theta0) but
   does not connect to row 14's caution: at a synapse the transmitter is briefly near saturating and elsewhere it is
   low, so the same modulator can be a product at one location and nearly nothing at another under K4. That is an
   inference of this check, not a sourced statement.

**What stands.** K4 as a derivation: if a modulator multiplies affinity, a product overstates its effect at high
resting occupancy. Option 4 of section 6 presents (a) and (b) fairly.

**What to change.** Reword the two headlines to the conditional the body already holds: for a modulator of affinity
the effect is on the ligand's constant; for a modulator of efficacy the product holds; which a given modulator is, is
per compound and not sourced. Say that the one source is a review of another receptor class, and list a source on the
channel class among the works owed.

## 3. Non-blocking findings

**N1. The draft table does not treat the product as the complex's default.** Draft row 7 reads "ALL-OF (min or
product) over members" and lists "min or product" as its Fable question (the summary at line 158 likewise: "a minimum
or a product"). The record answers an open question of the draft; sections 1 and 5 present it as correcting a premise.
The same sentence is right for the modulator, which the draft enters as a FACTOR on the protein.

**N2. Row 4's product is the law of one assumed mechanism, in a paper that offers it as a convenience.** In the full
text the prefactors are introduced by definition ("For each of them, we multiply eqn. (3) by a prefactor") and then
"can also be justified mechanistically" under the assumption that binding energies "do not depend on whether other
modifiers are bound". The paper calls its law "a mathematically handy and biologically plausible choice whenever the
detailed enzymatic mechanism is unknown". The record's quotations are accurate and its "under independent sites" is
the right condition. Not tried: a source for concerted allosteric regulation (Monod, Wyman and Changeux 1965 is the
usual one; not looked up here), under which an activator and an inhibitor act on one conformational equilibrium, so
their effects combine inside one saturating term and an activator relieves an inhibitor. That is neither a product of
independent prefactors nor a sum, and option 1 for row 4 offers only those two. Section 5's "extended" to regulators
should say that it rests on one modelling paper's assumption.

**N3. Row 3 cites two abstracts for a form the one full text gives.** Liebermeister and Klipp's equation 1 is the
reversible one-site law, in plain notation v = E (k+ a~ - k- b~)/(1 + a~ + b~), and their equation 2 its
several-substrate form with "no mixed terms containing substrates and products together". Row 3's "derived" bullet
can cite them, which makes the row's basis a full text and not two abstracts sharing an author.

**N4. Row 14, section 4.3 and option 5: ratio against product is a question of how occupancy is defined.** The record
compares the one-site ratio with a product that uses B, the blocker's occupancy in the ligand's absence (-0.784
against -0.800). Occupancy as PET measures it is taken with the endogenous ligand present: Meyer et al.'s abstract,
"Binding potential is proportional to the density of receptors not blocked by medication". With that definition the
ligand's occupancy changes by exactly minus the measured occupancy, at every resting occupancy, and if the ligand's
level changes by y the one-site ratio equals (1 - occupancy)(1 + y) exactly, with the occupancy measured in the
treated state (algebra and numbers in the progress log, step 7; at a resting occupancy of 0.5 too). So:

- for a perturbation entered at an in-vivo occupancy, the product is the exact one-site law and needs no site mark;
- the gap the record sizes belongs to an occupancy computed from affinity alone, which is how
  `configs/occupancy_calibration.json` (fitted on affinities) defines the model's input;
- the occupancies of section 4.1 are in-vivo figures, so they are not the quantity K9's B stands for.

This strengthens option 5 and bears on the open choice O6 and item 29's absolute occupancy. It is a derivation of this
check and wants its own check before it is relied on.

**N5. Row 14: the statement about a slowly dissociating blocker is not in the source or in K9.** Wyllie and Chen's
abstract says only that at synapses "ligands and receptors never reach steady-state occupancy". That such a blocker
"behaves as if non-competitive, and the product ... is nearer than the ratio" is the pass's inference from general
pharmacology. Section 1's table rests it on "one review abstract; derivations K9"; K9 is an equilibrium calculation
and does not derive it. Label it inferred. Neither full-text route served the paper today.

**N6. Row 9: two conditions and one unused source.** (a) In the thermodynamic model the expression follows the
polymerase's binding probability, so a product of regulation factors is the law only when regulators act
independently *and* the promoter is far from saturated; otherwise the product sits inside a saturating term. This is a
derivation of this check from the abstract's wording, as the record's is. (b) Both sources are equilibrium theory with
bacterial worked cases, as the record says. The pass also read Scholes, DePace and Sánchez 2017, whose abstract
proposes "kinetic control, an alternative model" in which regulators act "on different kinetic steps of the
transcription cycle" "without requiring the input TFs to be simultaneously bound"; it bears on whether an equilibrium
law is the right frame for eukaryotic genes and is listed as "not relied on" without a word in row 9.

**N7. Three rows of section 4.2's table are not measurements of a second factor moving.** The table is headed
"measurements". Kacser and Burns' row is a theoretical expectation ("is therefore not expected to be detectable"), and
the abstract attributes the unchanged flux to the summation property over many enzymes; "because the substrate term
rises to offset the enzyme's fall" is the record's derivation, right in kind, and should be marked so. Sacher et al.'s
"raise levels of multiple monoamines" is the abstract's background sentence, not a result of that study. Hackett et
al.'s row compares nutrient conditions and perturbs no first factor.

**N8. The record and its log disagree on what was read.** Row 5 says of Schwanhäusser et al. that "its record [was]
not read", and row 1 that the reconstruction protocol and the Human-GEM paper "were run but not read". The progress
log (step 20) says all three abstracts were read, and section 8 lists them as "read and not relied on".
Schwanhäusser's abstract ("the cellular abundance of proteins is predominantly controlled at the level of
translation") bears on row 5's "proportional to the transcript at a fixed degradation constant" and should be used or
set aside with a reason.

**N9. Section 4.3's D2 case rests on a lower bound.** The record says so in the body; sections 1 and 5 carry
"-0.784 ... against -0.800" and "within a few per cent" without the bound. With N4 the point loses most of its weight
for in-vivo occupancies. Other depletion studies of baseline D2 occupancy exist and were not looked for (a second
source, under "manual curation takes more than one source").

**N10. Meyer et al.'s "77 subjects"** includes healthy subjects given subtherapeutic doses; the 76 to 85 per cent is
for the minimum therapeutic dose. A detail of wording in section 4.1.

**N11. K6 mixes two rests.** The exact and linearised values use zero net current through three conductances around
-72.6 mV, the rest that includes the pump; the module's docstring gives -64.4 mV for the conductances alone. The
record says the pump is left out; the factors (2.75 and the rest) do not depend on it, the millivolt values do
slightly. The value E_Na = 62.5 mV is the held one, not the one zero current implies (17.4 mV).

**N12. The full-text routes were not exhausted by the pass.** It tried the PubMed connector for one work (Green et
al.). The connector served Park et al. and Hackett et al. today, and both change the record (B1, B2). The Consensus
route (for works whose licence is open, once verified) was not tried. Hodgkin and Huxley 1952, Cheng and Prusoff 1973
and Human-GEM's own documentation of its gene rules were not read, as the record says.

**N13. Modelling rules.** *Closest to physiology:* options 1 (row 4 (b), row 9 (a)) name the sum as a fallback "with
its justification recorded", which is what the rule asks. Option 5's ground for the product ("needs no site mark") and
option 4 (b)'s are convenience grounds and would need the same recorded justification if taken; N4 gives option 5 a
physiological ground for in-vivo occupancies. *One method across populations:* the pairing of human PET occupancy with
rat microdialysis is marked as across methods and species; the three occupancy figures come from three tracers and are
not compared with each other as physiology; Abi-Dargham's two groups share a method. No breach found. *No gene by
analogy:* no gene is placed on any edge; row 6 says so. *Specifying, not learning:* the options say which add a
quantity. *Graph version:* named for every count; v4 counts are marked history.

**N14. Source rules.** Reviews and theory are marked. Row 9's two sources share authors and the record says so. Rows
4, 5, 8 and 14 each rest on one source and a derivation, declared. No source of undetermined review is cited alone.
No preprint is cited. Licences and bibliography entries are left to Opus, as the rules now say.

**N15. Things checked and found right.** The SITE of the draft has an additive numerator, so row 2's objection to
"one SITE over the substrates" describes the draft correctly, and the ping-pong form the record quotes keeps a product
numerator. Row 4's reading of the draft (a sum within the regulation group) is right. Jones et al.'s figures, the
75-fold bound, 0.32, and the 8 per cent from a 9 per cent rise in availability all check. Tang and Gilman, Black and
Leff, Bintu et al., Buchler et al., Noor et al., Fritze et al. and Abi-Dargham et al. are each quoted in context.

## 4. Measured, inferred and open: where the record's labels need moving

| Statement | Record's label | Should be |
| --- | --- | --- |
| Flux follows enzyme amount times saturation (row 1) | measured (Hackett) | assumed form, adequate at R^2 > 0.35 for half of 56 yeast reactions |
| Most substrate edges are at least half saturated (row 2) | measured (Park) | measured for two thirds of sites in three cultured cell types, led by cofactors; the reverse for degradative enzymes |
| No steady state at a 50 per cent loss (section 5) | sized | derived (K1), conditional on a fixed input and one irreversible consumer |
| The complex follows its scarcest member (row 7) | three measurements | inferred from K3 under tight binding |
| One member perturbed: laws agree (4.3, 5) | narrowed | true for a complete loss or a tie at rest only |
| A modulator acts on the ligand's constant (1, 5) | what was read | derived for affinity modulators; which kind is open |
| A slow blocker acts nearer a product (row 14) | sourced plus K9 | inferred |
| Heterozygote's flux kept by the substrate term (4.2) | source | derived; needs e above 0.5 |

## 5. Does the answer to question Q1 survive

Yes in kind, with less behind it than sections 1 and 8 say. "Products are the rate laws; ratios are what their
balances give" is a sound frame and is the content of the one mechanism paper read in full. The sizes at the perturbed
step (a pool several times rest; opposite signs under sum and product) rest on two animal measurements and K1, K2, and
stand as the record qualifies them. What changes for the owner's options:

- row 7's choice between minimum and product is not decided by the sources, and it matters at a single member
  whenever members are held in excess (B3);
- row 2's and row 10's warning about lost steady states is a conditional derivation, not a measured tendency (B2);
- option 4 on modulators should be put without the claim that the draft's premise was contradicted (B4);
- option 5 can be put more strongly for in-vivo occupancies (N4), after that derivation is checked.

## 6. Owed

- Repeat on `www.ebi.ac.uk` (HTTP 500 today, not a refusal): fullTextXML for PMC2189774, PMC19957, PMC16677,
  PMC1214416, PMC3482385, PMC404558, PMC6659121, PMC3201991. PMC5266272, PMC4912430 and PMC5414049 are now read.
- A source on allosteric modulation of ligand-gated channels (B4); a source for concerted allosteric regulation of
  enzymes (N2); a second source for baseline D2 occupancy (N9).
- A check of N4's identity by a second pass before it is used in a proposal.
- The corrections of section 2 to the record, by the session or a fix pass; this check edited nothing.
