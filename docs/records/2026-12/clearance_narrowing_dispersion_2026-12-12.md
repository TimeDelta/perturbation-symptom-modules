# Does the three-row narrowing of the carrier edge survive the dispersion form? (amendment item 37k, pass DISP, queue item 16)

**Class: record. Written 12 December 2026 by a research pass on Fable (the system prompt names Fable 5.2,
`claude-fable-5-2`). The pass proposes; it rules nothing.** Written section by section; its progress log is
`clearance_narrowing_dispersion_2026-12-12.progress.md` beside this record, and its one script is
`clearance_narrowing_dispersion_2026-12-12_elasticities.py` beside it (standard library, reads nothing). The saved
third-party pages are in the session's scratchpad, `fable_queue_1212/DISP_pages/`, each with its address, time and
SHA-256; the file names below are in that folder. No config, code, decision row, preregistration text or study-sheet
content was touched. In prose this record names compounds by class; a source that names one is cited by PMID or DOI.

**Corrected 12 December 2026 by a fix pass on Fable** after the check beside this record
(`clearance_narrowing_dispersion_2026-12-12.check.md`, findings B1 to B3); its log is
`clearance_narrowing_dispersion_2026-12-12.fix.progress.md`. The wording was fixed in place: a contrary flow
experiment on the Jones compound is added (sections 0, 4, 7, 8, 9), two quotations are restated as what their
sentences say (sections 0, 3, 4), and the search for human evidence is run and reported (sections 0, 4, 6, 8). No
number of sections 2, 3 or 5 changed.

## 0. The answer in short

| row of the narrowing (Benet 2018, Table 1) | under the dispersion form | kind of statement |
|---|---|---|
| "IV dosed; low ER: No" | **holds**, in every model | algebra; all three models share the low-extraction limit (no source read states the row in these terms) |
| "IV dosed; high ER: Yes" | **holds, with a changed boundary**: the dependence on the unbound fraction is graded in the extraction ratio E and is weaker at a given E than the well-stirred form gives (0.55 against 0.70 at E 0.7, for a dispersion number of 0.17) | algebra, computed here; one source states the direction |
| "Orally dosed; hepatic elimination: No" | **fails as written for intermediate and high E.** It is exact only in the well-stirred form. Under the dispersion form the unbound oral exposure *falls* when the unbound fraction rises, so more carrier means *more* unbound exposure: the sign opposite to the carrier edge's. It holds at low E | algebra, computed here, and stated by a source (PMID 19827100, abstract) |

Two things stand beside that table and matter as much as it does:

1. **The measured record is split on exactly the quantity that decides the oral row.** The one experiment that
   measured it directly (unbound outflow concentration against the unbound fraction, portal infusion, isolated
   perfused rat liver, a highly cleared beta-adrenoceptor antagonist; PMID 6716274) found *no* change over an almost
   7-fold change of the unbound fraction, which is the well-stirred row. For that same compound two experiments that
   varied flow instead of binding, in two laboratories, disagree with each other: one rejects the well-stirred form
   (PMID 6747843) and one supports it (PMID 3379592). The experiments on a benzodiazepine and on an arylacetic acid in
   the same preparation fit the dispersion form (PMIDs 6491897, 1629795, 8229684), with dispersion numbers from 0.25
   to 3.03, and their reading is contested (PMIDs 31563869, 32305951, 37188529). Nothing read was measured in human
   liver. One observation in people was found (oral dosing of the Jones compound, groups and enantiomers that differ
   in binding, PMID 2328552): unbound oral clearance did not differ, which is the well-stirred side on its face, with
   binding differences too small to resolve what the dispersion form predicts (section 4).
2. **No `clears` edge that pass P5 proposes changes.** The rows are about the carrier's sequestration edge, not about
   an enzyme's edge; in all three models more enzyme activity lowers exposure by either route, so the sign and the
   existence of every `clears` edge stand. What the dispersion form changes for them is a magnitude that the edges do
   not carry (section 5).

## 1. What "the narrowing" is, and one thing in the brief that does not match the files

The three-row conclusion is in the docstring of `experiments/tabulate_drug_routes.py` and, with its quotations, in
`docs/records/2026-10/drug_entry_nodes.md` ("What the literature says about the sign of a carrier edge", 10 October
2026). It narrows the meaning of a plasma carrier's sequestration edge, which says that more carrier means less free
compound and so less effect: read as unbound exposure, the edge means what it says only for a compound "of high
hepatic extraction given past the first pass". The rows are Benet 2018 (PMID 29663413, doi:10.1002/jcph.1105),
Table 1: "Orally dosed; hepatic elimination: No", "IV dosed; low ER: No", "IV dosed; high ER: Yes". The record of
10 October adds Hochman et al. 2015, Table 2 (PMID 25557998), and the session's own inference that a route past the
first pass other than intravenous reads as the intravenous row. Amendment item 37k (23 November 2026) registered the
dispersion form and left "whether that narrowing's conclusions survive the dispersion form" to a pass; this is it.

**Not found where the brief says it is.** The brief names a section of
`docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` (pass P5) "on the narrowing and 37k's dispersion form,
as it stands with the addition of 12 December 2026". In this worktree at commit `f586855e` that record holds no such
section: a case-insensitive search of it for "dispersion", "narrow", "stirred" and "extraction ratio" finds nothing
but its title's "37k". The P5 record was read for what a proposed `clears` row is (its section 5: an enzyme the label
names for a medication, with a role, no magnitude and no liver model) and for the block added on 12 December. If a
section on the narrowing exists in another copy, it was not seen by this pass.

## 2. The three models and the two exposures

All three models relate the availability across the liver, F (E = 1 - F), to one dimensionless group, the efficiency
number R = f_u,b x CLint / Q_H (unbound fraction in blood, intrinsic clearance, hepatic blood flow):

- well-stirred: F = 1 / (1 + R);
- parallel-tube: F = exp(-R);
- dispersion (closed boundaries, the form of item 37k as the check of 28 November 2026 verified it in Calvier et al.
  2017, Eqs. 1-6): F = 4a / ((1 + a)^2 exp((a - 1) / (2 D_N)) - (1 - a)^2 exp(-(a + 1) / (2 D_N))), with
  a = sqrt(1 + 4 R D_N). It tends to the parallel-tube form as the dispersion number D_N goes to 0 and to the
  well-stirred form as D_N grows (Roberts and Rowland 1986, part 2, PMID 3783447, abstract: "The model has two
  asymptotic solutions corresponding to the 'well-stirred' model (complete mixing of blood elements) and the
  'parallel-tube' model"; checked numerically here at R = 3: D_N 1e6 gives 0.2500, D_N 1e-4 gives 0.0498).

With the liver the only eliminating organ, linear kinetics, complete absorption and no loss in the gut wall, the
unbound exposure is

- past the first pass (intravenous, and any route that reaches the circulation without the liver):
  AUC_u = f_u x Dose / (Q_H x E);
- oral: AUC_u = f_u x Dose x F / (Q_H x E).

The unbound fraction and the intrinsic clearance enter F only through R, so the elasticity of the unbound exposure to
either one is a function of E and D_N alone. Writing e_E = dlnE/dlnR and e_F = dlnF/dlnR (e_F is negative):

| elasticity of AUC_u to | past the first pass | oral |
|---|---|---|
| the unbound fraction | 1 - e_E | 1 + e_F - e_E |
| the intrinsic clearance | - e_E | e_F - e_E |

In the well-stirred form e_E = 1 - E and e_F = -E, so the oral elasticity to the unbound fraction is exactly 0 at
every E: that identity, and nothing more general, is the row "Orally dosed; hepatic elimination: No". In the
parallel-tube form it is 1 - R e^R / (e^R - 1), which is negative for every R > 0. **This is a derivation written out
here and checked by the script (hand checks in the progress log); it is not a quotation.** The source that states the
same result is in section 4.

## 3. Row by row, with numbers

Computed by the script beside this record (output saved as `elasticities_output.txt`). The columns are read at a
fixed *observed* extraction ratio, because that is how `experiments/build_drug_exposure_table.py` classes a medication
(E from the clearance after an intravenous dose, which needs no liver model), so the class of a medication does not
move with the model; only what the class implies does. D_N 0.17 is the value adopted by citation in the papers item
37k's sourcing pass read; 0.12 to 0.35 is the range of the values read then; 3.03 is the largest fitted value read
here (section 4).

**Elasticity of unbound exposure to the unbound fraction, past the first pass** (+1 means the carrier edge's sign at
full strength, 0 means no effect):

| E | well-stirred | D_N 3.03 | D_N 0.35 | D_N 0.17 | D_N 0.12 | parallel-tube |
|---|---|---|---|---|---|---|
| 0.1 | +0.10 | +0.09 | +0.07 | +0.07 | +0.06 | +0.05 |
| 0.3 | +0.30 | +0.29 | +0.23 | +0.21 | +0.20 | +0.17 |
| 0.5 | +0.50 | +0.48 | +0.40 | +0.36 | +0.35 | +0.31 |
| 0.7 | +0.70 | +0.67 | +0.58 | +0.55 | +0.54 | +0.48 |
| 0.9 | +0.90 | +0.87 | +0.82 | +0.80 | +0.79 | +0.74 |
| 0.95 | +0.95 | +0.93 | +0.89 | +0.88 | +0.87 | +0.84 |

**The same, oral** (a negative value is the sign opposite to the carrier edge's):

| E | well-stirred | D_N 3.03 | D_N 0.35 | D_N 0.17 | D_N 0.12 | parallel-tube |
|---|---|---|---|---|---|---|
| 0.1 | 0.00 | -0.01 | -0.03 | -0.04 | -0.04 | -0.05 |
| 0.3 | 0.00 | -0.02 | -0.10 | -0.13 | -0.15 | -0.19 |
| 0.5 | 0.00 | -0.05 | -0.21 | -0.27 | -0.30 | -0.39 |
| 0.7 | 0.00 | -0.10 | -0.39 | -0.50 | -0.54 | -0.72 |
| 0.9 | 0.00 | -0.30 | -0.84 | -1.04 | -1.14 | -1.56 |
| 0.95 | 0.00 | -0.48 | -1.15 | -1.41 | -1.53 | -2.15 |

As a finite change: when the unbound fraction doubles, the unbound oral exposure is unchanged in the well-stirred
form and, at D_N 0.17, falls to 0.87 of its value from a starting E of 0.3, to 0.76 from 0.5, to 0.61 from 0.7 and to
0.37 from 0.9.

**Row "IV dosed; low ER: No": holds.** At E 0.1 the elasticity is +0.10 in the well-stirred form and +0.07 at D_N
0.17; all three models reduce to clearance = f_u x CLint as R goes to 0, so the unbound exposure is Dose / CLint in
each. That is algebra and no source read states the row itself. The nearest sentence read is about another
quantity: "Drugs with low ER showed no differences as expected" (PMID 36195337, abstract), where the differences are
those of the intrinsic clearance and the liver-to-plasma partition coefficient fitted under each of the three models
(the sentence before it, its subscripts written on the line: "The CLint and Kp values for the hepatic models increased
with the ER and both showed a rank order being WSM > DM > PTM"). It is consistent with the common low-extraction
limit and says nothing about
binding and unbound exposure. Berezhkovskiy's sentence on parenteral dosing (below) puts no condition on extraction,
so it does not supply the row either. Nothing changes.

**Row "IV dosed; high ER: Yes": holds; its boundary is graded and sits a little higher.** The sign is the edge's in
every model and at every E. The row's "high" and "low" are the two ends of a curve, in the well-stirred form the line
elasticity = E. Under the dispersion form the curve lies below that line: at the repository's "high" cut-off of
E 0.7 it is +0.55 (D_N 0.17) or +0.58 (D_N 0.35) against +0.70, and the well-stirred value at 0.7 is reached near
E 0.83. The session's inference of 10 October, that the other routes past the first pass read as this row, depends
only on the dose not meeting the liver before the circulation and is the same in every model. One sourced statement
of the direction: for "parenteral drug administration with arbitrary routes of elimination the decrease in protein
binding would lead to the increase of unbound drug exposure" (PMID 19827100, abstract).

**Row "Orally dosed; hepatic elimination: No": does not survive as written.** It is the well-stirred identity of
section 2. Under the dispersion form the unbound oral exposure depends on the unbound fraction with the opposite
sign, weakly at low E and strongly at high E: at D_N 0.17 the elasticity passes -0.1 at E 0.24, -0.25 at E 0.47,
-0.5 at E 0.70 and -1 at E 0.89 (at D_N 0.35: 0.30, 0.56, 0.78 and 0.93). The reason is physiological and not an
artefact of the formula: when blood is not mixed along the sinusoid, a larger unbound fraction steepens the fall of
concentration along it, and the availability of a well-extracted compound falls faster than its clearance rises. So
under the registered form the row becomes three: oral with low E, no effect, as written; oral with intermediate E, a
small effect of the opposite sign; oral with high E, an effect of the opposite sign as large as or larger than the
intravenous one. The source that states it: "Based on the application of the parallel tube or dispersion models it is
shown that for the most common case of orally administered drugs eliminated mainly by hepatic metabolism the increase
of protein binding may be beneficial for drug action. In contrary, consideration of this case using the well-stirred
model suggests that changes in protein binding do not influence drug efficiency" (Berezhkovskiy 2010, PMID 19827100,
doi:10.1002/jps.21958, abstract; `9cdee12db3863221.txt`). The abstract adds that this "is supported by experimental
data"; which data is in the full text, which was not read (closed at the publisher, not in PMC).

Two cells outside the three rows, for completeness. Benet's fourth row, "Orally dosed; renal elimination: Possible,
but no known examples", and Hochman's cell for oral dosing with nonhepatic clearance are not touched by the choice of
liver model where the liver extracts little; the abstract quoted above gives the same direction for "oral dosing of
drugs that are subjected to nonhepatic elimination". Whether Hochman's Table 2 was derived in the well-stirred form
was not re-read here.

## 4. Sources: the model, where the models differ, and what was measured

**The model.** Roberts and Rowland 1986, parts 1 and 2 (PMIDs 3783446 and 3783447; abstracts only, the full texts
closed as the check of 28 November found): part 2 develops the steady-state form "with respect to changes in blood
flow, in binding within blood, and in hepatocellular enzyme activity" and concludes "that the dispersion model is
consistent with the data"; part 1: "The experimental data suggest a high degree of dispersion of blood elements within
the liver." Their correlation paper (PMID 2871151, abstract) fits rat isolated-perfused-liver availabilities against
microsomal data over E 0.01 to 0.995 and finds the dispersion form "described the data better than either". Pang and
Rowland 1977, part I (PMID 599411), the comparison of the two older models for flow, binding and enzyme activity, has
no abstract in PubMed and was not read; it is cited here by its title only.

**Where the three differ.** Only through R at intermediate and high extraction, and by how much is set by D_N
(section 3). In words from sources: the three "differ in the patterns of internal blood flow, assuming bulk, plug, and
dispersive flows, respectively, which render different degrees of mixing within the liver that are characterized by
the magnitudes of the dispersion number (D_N)" (PMID 31398312, abstract); for a given intrinsic clearance the
well-stirred form is "the least efficient liver model" and "predicts a lower E_H" (PMID 39013583, abstract). A
related sentence, about another model and not about the three: in a series-compartment model of the liver the fitted
intrinsic clearance and partition coefficient "decreased with increasing n, with more remarkable differences for
drugs with higher hepatic extraction ratios" (PMID 36732075, abstract), n being the number of sub-compartments. One
sub-compartment is the well-stirred form and many approach the parallel-tube form, so the sense is close, but the
sentence is about that model's fitted parameters and nothing here rests on it.

**What was measured: the dispersion number.** Every value is from isolated perfused rat liver, as the check of
28 November found for the values it read; none is human.

| measurement | D_N | source (abstract unless said) |
|---|---|---|
| availability against the unbound fraction, a benzodiazepine, albumin varied | 0.337 +/- 0.197 | PMID 1629795, doi:10.1007/BF01071000 |
| the same compound, flow varied (15, 22.5, 30 mL/min) | 0.393 +/- 0.128 | the same |
| the same compound, bolus outflow profile | 0.251 +/- 0.093 | the same |
| availability against the unbound fraction, an arylacetic acid, albumin varied (n = 8) | mean 3.03, range 0.89-7.56 | PMID 8229684, doi:10.1002/jps.2600820904 |
| bolus outflow, the same arylacetic acid; and albumin | 0.354 +/- 0.076; 0.456 +/- 0.078 | PMID 1682446 |
| bolus outflow, a barbiturate, tissue binding varied | 0.35, constant | PMID 9383746 |
| bolus outflow, a homologous series of barbiturates | 0.28-0.39 | PMID 7902258 |

The tracer and bolus values agree with one another near 0.3 to 0.4, which their authors read as the liver's
vasculature ("determined primarily by the architecture of the hepatic microvasculature", PMID 1629795). The one value
fitted from a binding perturbation of a second compound is ten times larger, and its authors say so: it is
"significantly greater than that predicted from considerations of the transverse heterogeneity of blood flow",
"suggesting that additional factors influenced the relationship between availability and fraction unbound"
(PMID 8229684). That matters here because the oral row turns on precisely that relationship: at D_N 3.03 the oral
elasticity is -0.10 at E 0.7, a fifth of its value at D_N 0.17.

**What was measured: the oral row itself.** The quantity of the row, unbound concentration leaving the liver against
the unbound fraction entering it at a fixed portal input, was measured once in what was read:

- Jones et al. 1984 (PMID 6716274, abstract; `15e138f8dfd16b36.txt`): 21 rat livers, a highly cleared
  beta-adrenoceptor antagonist infused into the portal vein, the unbound fraction varied from 0.1 to 0.65. "The
  unbound steady-state [...] concentration in the hepatic venous effluent remained unchanged, despite an almost
  7-fold increase in the free fraction"; the data "conform precisely to the predictions of the venous equilibrium
  model and are incompatible with the sinusoidal model, which predicts a 100-fold decrease". *Inference of this pass,
  not in the source:* a
  100-fold fall under the parallel-tube form pins R near 1.1 at the lowest unbound fraction, and with that R the
  dispersion form would have shown a fall of 7.4-fold at D_N 0.17, 4.0-fold at 0.35 and 1.3-fold at 3.03. The
  experiment reports none, so it is evidence against the dispersion form at the tracer-derived D_N for that compound,
  and compatible with it only at a D_N of several units.
- The same compound under a change of flow instead of binding, where two laboratories disagree. Keiding and Steiness
  1984 (PMID 6747843, abstract; `58d82a6c62bc186d.txt`): recirculating perfused rat liver, constant infusion, flow
  raised "from an average 9 to 14 ml/min"; the well-stirred form predicts an outlet concentration that does not
  depend on flow, and "In 13 of 14 experiments" the inlet concentration fell and the outlet concentration rose, so
  "the data reject the venous equilibration model but are consistent with the sinusoidal perfusion model under the
  experimental conditions investigated". Smallwood et al. 1988 (PMID 3379592, abstract; `3f07c4721480b6bb.txt`), from
  the laboratory of the Jones experiment, names that result ("In another study by a different group, in which
  perfusate flow was varied, [...] kinetics was interpreted to conform to the sinusoidal model"), repeated the design
  in eight livers at 16 and 32 mL/min and found the opposite: "Hepatic outflow concentration was independent of
  perfusate flow rate", data that "conform to the venous equilibrium model and are not consistent with the
  sinusoidal model". Its authors conclude that the outcome "does not depend on the experimental approach used"; the
  two flow experiments themselves are not reconciled in either abstract. Flow is not the oral row's quantity, so
  neither touches the Jones binding result; what they show is that the well-stirred verdict for this compound was
  not reproduced across laboratories under the other perturbation.
- In people, one observation of the oral row's quantity for the same compound, found by the search of section 6.
  Lalonde et al. 1990 (PMID 2328552, doi:10.1038/clpt.1990.56, abstract; `a0ed7c8009eb0613.txt`): 10 young and 10
  older healthy people given the racemate by mouth for 6 days; the older group had more alpha-1-acid glycoprotein
  and a lower unbound fraction of one enantiomer, and "After protein binding was accounted for, the unbound oral
  clearance of each enantiomer was similar in both groups"; the enantiomers differ in binding and "The unbound oral
  clearance d/l ratio was not different from unity in either group". On its face that is the well-stirred row: the
  unbound oral exposure did not follow binding. *Caution, taken from the check and re-derived here, not in the
  source:* the binding differences are those between age groups and between enantiomers, whose sizes the abstract
  does not give and which are small beside a 7-fold perturbation; at D_N 0.17 a 20% difference of the unbound
  fraction moves unbound oral exposure by about 9% at E 0.7 and about 17% at E 0.9 (section 3's elasticities), which
  10 people a group would hardly resolve, and a difference of intrinsic clearance between the groups or the
  enantiomers could hide or mimic it. So it is a human observation on the well-stirred side that does not test the
  dispersion form's prediction. Two other records the search returned do not bear on the row and are in section 6.
- Against it, in the same preparation: for a benzodiazepine, extraction "decreased dramatically as the degree of
  binding was increased" and the data "are more consistent with the 'parallel-tube' model than with the
  'well-stirred' model" (PMID 6491897, abstract); a re-analysis found that those data "clearly conformed to the
  predictions of the sinusoidal perfusion model", while a hydantoin with E 0.69 "failed to discriminate between
  models" (PMID 3989694, abstract).
- The benzodiazepine result is disputed on the binding measurement itself. A repeat found the equilibrium unbound
  fraction of very highly bound compounds drifting with dialysis time from 4 to 24 hours, and at low protein
  concentrations "results that were not consistent with the dispersion and parallel-tube models" (PMID 31563869,
  abstract); a re-analysis with saturable albumin binding found that "the well-stirred model best reconciles the
  difference" (PMID 37188529, abstract); and the group that wrote the three rows reviews the field as "the simple but
  unphysiologic well-stirred model is the only model that can describe all trustworthy published available data",
  while granting that "the dispersion model of hepatic elimination more adequately reflects physiologic reality"
  (PMID 32305951, abstract; already beside 37k since 28 November). Their later position goes further, that the
  well-stirred equation is "the general equation for hepatic clearance when only systemic drug concentrations are
  measured" (PMID 39564109, full text read, `715912df0dbaa1de.txt`); that is their argument and is itself contested by
  the other side (PMIDs 31398312 and 39013583, abstracts).

**Read together.** The registered form rests on physiology, as 37k says, and that is not in dispute in anything read:
both sides call the well-stirred form unphysiologic. What is in dispute is whether steady-state input and output
data distinguish the forms, and the single direct measurement of the oral row's quantity in the liver came out on
the well-stirred side, for a compound whose flow experiments disagree between laboratories; the one observation in
people is on the same side and too coarse to test the other. So the statement "under the dispersion form the oral
row reverses" is a property of the registered form, sourced and derived; the statement "in the liver the oral row
reverses" is not settled by what was read.

## 5. What would change in the repository, and which `clears` edges

**The carrier (sequestration) edges, not the `clears` edges, are what the rows gate.** On the v4 medication set
(`docs/generated/drug_exposure_table.md`, a table of the 222 medications of v4, committed 27 November 2026; history,
not the v5 graph, which does not exist yet) 62 medications have a known plasma carrier and 45 of those a computed E.
Under the three rows, 6 are "high extraction and a route past the first pass" and the edge is read as meaning what it
says for those alone. Under the dispersion form, read by the same table:

- the cells past the first pass keep their sign; the 8 intermediate-extraction medications there (4 intravenous, 4
  other routes) carry an effect of the edge's sign of about +0.2 to +0.55 rather than none, so "high only" is a
  cut on a graded quantity, as it already was in the well-stirred form;
- the cells "oral or local only" are where the rows change: 7 medications of intermediate and 2 of high extraction
  would carry an effect of the *opposite* sign (elasticity about -0.13 to -0.5 for the intermediate class and beyond
  -0.5 for the high class, at D_N 0.17), where the rows say none; the 8 of low extraction stay at none;
- a medication classed "intravenous" because an injection exists, but mostly taken by mouth, is in both cells at
  once with opposite signs. The record of 10 October already noted that "the adverse-effect reports do not say which
  product a patient took"; under the dispersion form that is no longer a question of whether the edge applies but of
  which sign it has.

These counts depend on E computed with a blood-to-plasma ratio "missing and taken as 1" for 48 medications and above
1 for 15, as that table says, and on v4's list; they are given to show the size of the change, not as a result about
the current graph.

**The `clears` edges P5 proposes: none changes.** A proposed row is an enzyme a label names for a medication, and its
edge is enzyme to medication with sign -1 (37k's dated note of 7 December 2026). The elasticity of unbound exposure
to intrinsic clearance is negative in every model, by both routes and at every E (script output: at D_N 0.17 from
-0.93 at E 0.1 to -0.12 at E 0.95 past the first pass, and from -1.04 to -2.41 orally). So no edge gains or loses
its sign, and none appears or disappears, whichever form is used; the roles (`main`, `contributing`, `minor`) come
from the labels' words and carry no model. Two things the form does change, neither of which is in a P5 row:

- *the size of an enzyme's effect by route.* Past the first pass, a well-extracted substrate is nearly insensitive
  to its enzyme in every model (flow-limited). Orally, the well-stirred form makes exposure exactly inversely
  proportional to intrinsic clearance at every E, and the dispersion form makes it more than proportional for
  well-extracted substrates (-1.50 at E 0.7 and -2.04 at E 0.9, D_N 0.17). So the fold change of exposure that a
  label reports for a poor metaboliser or under an inhibitor (the third kind of number P5's `fraction_or_size`
  column records) implies a smaller change of intrinsic clearance under the dispersion form than under the
  well-stirred form for a well-extracted oral substrate. P5 already marks those numbers method-dependent and
  compares none across medications (its question O6); this is one more reason not to, and a thing to hold when
  `[P 15]`'s enzyme shares are sourced;
- *the universal clearance node of 37k* (`[P 15]`, registered and not built), which is where an extraction ratio and
  a route would enter if they enter at all.

## 6. What no source read settles

- Whether, in human liver, the unbound oral exposure of a well-extracted compound moves with its binding. The pass
  that wrote this record planned a search for human evidence and logged none; the fix pass of 12 December 2026 ran
  it on PubMed through the PubMed connector, four queries: (1) the Jones compound with "oral unbound clearance
  protein binding alpha 1-acid glycoprotein humans", 2 records, PMIDs 2328552 and 1602383; (2) "unbound oral
  clearance protein binding high extraction humans venous equilibrium model sinusoidal", none; (3) "oral unbound AUC
  plasma protein binding displacement high hepatic extraction well-stirred parallel tube humans", none; (4) the
  phrases "unbound oral clearance" and "protein binding" with "humans hepatic", 2 records, PMIDs 10702884 and
  10497145. What they hold: Lalonde et al. 1990 (PMID 2328552; section 4), unbound oral clearance unchanged across
  small binding differences; Gilmore et al. 1992 (PMID 1602383, abstract, truncated by PubMed at 250 words;
  `17fc29e00199f866.txt`), the same compound by mouth in young and elderly people, with "no age-related difference in
  alpha-1 acid glycoprotein concentration or protein binding", so no test; PMID 10702884, where "Protein binding did
  not differ between the groups", so no test; PMID 10497145, where a second compound doubled the unbound fraction of
  an anticoagulant and also inhibited its metabolism, so binding and intrinsic clearance moved together (and the
  anticoagulant is of low extraction, where the models agree). The check's own query also returned Belpaire et al.
  1989 (PMID 2722116, doi:10.1111/j.1472-8206.1989.tb00667.x, abstract, truncated at 250 words;
  `4d505b113e796c25.txt`): rats in vivo with inflammation, the Jones compound by mouth, where "the AUC was increased
  20-fold" and "as the decrease in free fraction was only 4-fold, it can be concluded that a considerable decrease in
  hepatic intrinsic clearance was present", so it is confounded as well. So: one human observation exists, on the
  well-stirred side, and it does not resolve the dispersion form's prediction; no human experiment that perturbs
  binding alone by a large factor was found in these four queries, which are not an exhaustive search (PubMed only;
  the Consensus search of the first pass was aimed at theory and reviews). No human dispersion number was found (as
  on 28 November, by that check's own search).
- Which dispersion number the oral row should be read at. The tracer and bolus values (0.25 to 0.46, rat) and the
  value fitted from a binding perturbation of an arylacetic acid (3.03, rat) differ tenfold, and the row's size
  follows that difference (-0.50 against -0.10 at E 0.7). The adopted 0.17 is, by the check of 28 November, most
  likely a fit to rat data and is single-sourced.
- What experimental data Berezhkovskiy 2010 cites in support (full text not read), and what Pang and Rowland 1977 and
  Roberts and Rowland 1986, part 2, state about oral exposure and binding in their own words (no abstract; abstract
  only). Mehvar 2018 (PMID 30041730, doi:10.18433/jpps29896) reviews the two older models' predictions with worked
  numbers and is probably the open restatement; its publisher's page is closed to the reader by the site's robots
  file, and the Consensus copy was not used because its licence is not yet verified (Opus work under the rules).
- Clearance by organs other than the liver. Nothing read applies the dispersion form to the kidney or to the gut
  wall; the rows' renal cell and any loss in the gut wall before the liver are outside what this pass can say.
- The assumptions behind the two exposure formulas of section 2 (linear kinetics, complete absorption, the liver the
  only eliminating organ, binding at instantaneous equilibrium, no carrier-mediated uptake). Saturable albumin
  binding and uptake facilitated by albumin are named in the sources as reasons the measured relationship departs
  from every simple form (PMIDs 37188529, 8229684); they bear on the oral row more than on the others.
- The full texts of PMC7042717, PMC7289046 and PMC12164722: Europe PMC's full-text service answered HTTP 500 for the
  first, twice with a wait between, and the PubMed connector reported that PMC sent no full text for each of the
  three. Their abstracts were read. These are transient or unserved, not refusals, and are owed a retry.

## 7. Options for the owner (nothing here is ruled)

**A. Re-read the three rows under the registered form, and say so where they are kept.** The docstring of
`experiments/tabulate_drug_routes.py`, `docs/generated/drug_administration_routes.md` (through its generator),
`experiments/build_drug_exposure_table.py` and the note of `benet2018predicting` in `docs/references.bib` state the
oral row as a fact about exposure; under 37k it is a fact about the well-stirred form. The corrected statement:
past the first pass the edge's sign holds and grows with E; orally the effect is none at low E and of the opposite
sign at intermediate and high E, by an amount set by D_N. This is the reading closest to the registered physiology
(CLAUDE.md, "The version closest to physiology is used") and adds no parameter.

**B. Keep the three rows as the gate, with a recorded justification.** The justification available is empirical and
not numerical: the one direct measurement of the oral quantity in the liver agrees with the rows (PMID 6716274), an
observation in people is on the same side though too coarse to test the alternative (PMID 2328552), and the group
that wrote the rows argues that all trustworthy steady-state data agree with them (PMID 32305951). Against it, to be
recorded with the justification: the Jones compound's flow experiments disagree between laboratories, one rejecting
the well-stirred form (PMID 6747843) and one supporting it (PMID 3379592), and the benzodiazepine and arylacetic-acid
experiments fit the dispersion form (section 4). The cost: the gate and the
registered clearance form would then disagree about the same liver, which is the kind of mixed method the
uniform-method rule warns about, here inside one node's exposure rather than between populations.

**C. Do not gate by a table at all; let the registered form carry it when the clearance node is built.** In the
dispersion form the unbound fraction enters only through R, so a carrier's effect on unbound exposure, with its
sign by route and its size by E, follows from the form once a medication has an R (or an observed E) and a route. No
quantity is learned: R or E is sourced per medication under `[P 15]`, the route is tabulated already, and D_N is one
fixed, sourced number. Until then the carrier edges are as they are and the tables say which reading they follow.
What C needs that A does not: a route per medication that is more than "most permissive label route" (the both-cells
problem of section 5), and a ruling on D_N.

**D. Record the oral cell at intermediate and high E as model-dependent and unsettled**, giving both values (none;
opposite sign at the size of section 3) and relying on neither for a sign, until a human measurement or a decision on
D_N exists. This is the reading that claims least. It leaves the low-extraction cells and the cells past the first
pass, where the models agree in sign, as they are.

A and D can be combined (state the form's consequence, mark the oral cell as not confirmed by measurement); B is the
only option that needs a justification under the modelling rule; C is the only one that touches the build.

**On D_N, whichever option:** the oral row's size is the first place in the project where the choice of D_N changes
a sign-bearing quantity by a factor of five within the measured range. If a value is fixed, 0.17 (adopted by
citation, origin most likely a rat fit), about 0.3 to 0.4 (the rat tracer and bolus measurements, several compounds,
one laboratory) and "carry the range as bounds" are the candidates in what has been read; none is human.

## 8. Works relied on (for the session's bibliography entries and licence checks, which are Opus work)

Copy read: "abstract" means the PubMed record through the PubMed connector, saved from Europe PMC's REST service
under the file named.

| work | identifiers | copy read | saved as |
|---|---|---|---|
| Benet 2018 (the three rows) | PMID 29663413, doi:10.1002/jcph.1105 | not re-read; as quoted in `docs/records/2026-10/drug_entry_nodes.md` and `docs/references.bib` (`benet2018predicting`) | - |
| Hochman et al. 2015 | PMID 25557998, doi:10.1002/jps.24306 | not re-read; as in the same record | - |
| Berezhkovskiy 2010 | PMID 19827100, doi:10.1002/jps.21958 | abstract | `9cdee12db3863221.txt` |
| Roberts and Rowland 1986, part 2 | PMID 3783447, doi:10.1007/BF01106707 | abstract | `df7278ac25ed71d9.txt` |
| Roberts and Rowland 1986, part 1 | PMID 3783446, doi:10.1007/BF01106706 | abstract | `8f1753f5e6b20770.txt` |
| Roberts and Rowland 1986, J Pharm Pharmacol | PMID 2871151, doi:10.1111/j.2042-7158.1986.tb04540.x | abstract | `13db650daeaa6249.txt` |
| Pang and Rowland 1977, part I | PMID 599411, doi:10.1007/BF01059688 | title only (no abstract) | `57eeb36c99508f93.txt` |
| Jones et al. 1984 | PMID 6716274 (PubMed gives no DOI) | abstract | `15e138f8dfd16b36.txt` |
| Smallwood et al. 1988 | PMID 3379592, doi:10.1002/jps.2600770410 | abstract | `3f07c4721480b6bb.txt` |
| Keiding and Steiness 1984 (added by the fix pass) | PMID 6747843, J Pharmacol Exp Ther 230(2):474-7; PubMed gives no DOI, Europe PMC's record gives doi:10.1016/s0022-3565(25)21564-6 (the two indexes differ; not settled here) | abstract | `58d82a6c62bc186d.txt` |
| Lalonde et al. 1990 (added by the fix pass) | PMID 2328552, doi:10.1038/clpt.1990.56 | abstract | `a0ed7c8009eb0613.txt` |
| Belpaire et al. 1989 (added by the fix pass; named, not relied on) | PMID 2722116, doi:10.1111/j.1472-8206.1989.tb00667.x | abstract, truncated by PubMed at 250 words | `4d505b113e796c25.txt` |
| Gilmore et al. 1992 (added by the fix pass; named, not relied on) | PMID 1602383, J Pharmacol Exp Ther 261(3):1181-6; PubMed gives no DOI, Europe PMC's record gives doi:10.1016/s0022-3565(25)11136-1 | abstract, truncated by PubMed at 250 words | `17fc29e00199f866.txt` |
| Rowland et al. 1984 | PMID 6491897, doi:10.1007/BF01059274 | abstract | `0081711ad6f7fd61.txt` |
| Byrne et al. 1985 | PMID 3989694, doi:10.1002/jps.2600740221 | abstract | `0e7ec7a2dc96d9ea.txt` |
| Diaz-Garcia, Evans and Rowland 1992 | PMID 1629795, doi:10.1007/BF01071000 | abstract | `179fd7e8e9dbee7b.txt` |
| Hussein, Evans and Rowland 1993 | PMID 8229684, doi:10.1002/jps.2600820904 | abstract | `53406fe0fd4ae424.txt` |
| Evans, Hussein and Rowland 1991 | PMID 1682446, doi:10.1111/j.2042-7158.1991.tb03463.x | abstract | `80b47c37fe102f3b.txt` |
| Chou and Rowland 1997 | PMID 9383746, doi:10.1021/js960481d | abstract | `cc1717c696468b40.txt` |
| Chou et al. 1993 | PMID 7902258 (PubMed gives no DOI) | abstract | `7d0e97e2ccb7287e.txt` |
| Wang and Benet 2019 | PMID 31563869, PMC7042717, doi:10.1124/dmd.119.088872 | abstract (full text not served) | `7be1b69fe1c95575.txt` |
| Sodhi, Wang and Benet 2020 | PMID 32305951, PMC7289046, doi:10.1124/dmd.120.090530 | abstract (full text not served) | `86deb022b10243d8.txt` |
| Schulz Pauly et al. 2023 | PMID 37188529, doi:10.1124/dmd.123.001326 | abstract | `f10d8c2f8d415614.txt` |
| Benet and Sodhi 2024, Front Pharmacol | PMID 39564109, PMC11574206, doi:10.3389/fphar.2024.1456677 | full text (PubMed connector; Europe PMC XML, whose licence element reads CC BY 4.0) | `715912df0dbaa1de.txt`; abstract `a9da3f2f6aca57ea.txt` |
| Pang et al. 2019 | PMID 31398312, doi:10.1016/j.bcp.2019.07.025 | abstract | `0ddc3f7e150a2d66.txt` |
| Pang, Lu and Mulder 2024 | PMID 39013583, doi:10.1124/dmd.124.001649 (a correction exists: PMID 40245582) | abstract | `27b6c1d5322a8b83.txt` |
| Li and Jusko 2022 | PMID 36195337, PMC12164722, doi:10.1124/dmd.122.000994 | abstract (full text not served) | `8aeb9da65a6a1dea.txt` |
| Li and Jusko 2023 | PMID 36732075, PMC10158499, doi:10.1124/dmd.122.001190 | abstract | `5b4f8cbaa02e49a5.txt` |
| Mehvar 2018 (named, not relied on) | PMID 30041730, doi:10.18433/jpps29896 | abstract; full text not read | `7e9685877f6f9750.txt` |

Every one is a journal article; none is a preprint. Benet and Sodhi 2024 is typed a review by PubMed. The dispersion
equation and the values 0.17, 0.12 and 0.35 are taken from the check of 28 November 2026
(`docs/records/2026-11/item37k_pass_check_2026-11-28.md`), not re-sourced here. The Consensus search used to find four
of the works is saved as `consensus_search_1_2026-12-12.txt`; no Consensus full text was read. The four works added
by the fix pass were read as abstracts through the PubMed connector and saved from Europe PMC's REST service on
12 December 2026 (one request answered HTTP 503 and was read on the retry); PMIDs 10702884 and 10497145, named in
section 6 as not bearing on the row, were read through the connector only and not saved. All six are journal
articles.

## 9. Questions for the owner

1. **The oral row.** Under the dispersion form you registered, "Orally dosed; hepatic elimination: No" holds only at
   low extraction; at intermediate and high extraction more carrier means more unbound exposure, the opposite of the
   carrier edge. Which of options A to D (section 7) do you want: restate the rows under the form (A), keep them with
   a recorded empirical justification (B), let the clearance node carry it when built (C), or mark the oral cell as
   model-dependent and unsettled (D)? A and D can be taken together.
2. **The measured record is split.** The one direct measurement of the oral row's quantity (rat liver, one compound)
   agrees with the well-stirred row and not with the dispersion form at the usual D_N. For that same compound, two
   experiments that varied flow instead of binding disagree between laboratories (one rejects the well-stirred form,
   one supports it), and one observation in people given the compound by mouth is on the well-stirred side but with
   binding differences too small to test the dispersion form (section 4). Do you want that recorded beside 37k, as
   the Sodhi, Wang and Benet abstract already is, and does it change your preference in question 1?
3. **D_N.** The oral row's size differs fivefold between D_N 0.17 and the 3.03 fitted from a binding perturbation.
   Should a later pass be asked for a single value, or should the range be carried as bounds (the ladder you ruled
   for `[R 3]`)? No human value exists in what has been read.
4. **A medication with both an oral and an injectable product** falls in two cells with opposite signs under the
   dispersion form. Is the route to be resolved per label (the adverse-effect source's own product), or is such a
   medication's carrier edge left without a sign?
5. **The brief's reference to a section of the P5 record on the narrowing** points at nothing in this worktree
   (section 1). Was a different file meant, or is that section still to be written?
6. **Three library copies would close the sourcing**: Berezhkovskiy 2010 (doi:10.1002/jps.21958), for the
   experimental data it cites; Roberts and Rowland 1986, part 2 (doi:10.1007/BF01106707), already on the list of
   28 November; and Jones et al. 1984 (J Pharmacol Exp Ther 229:522), for the numbers behind "remained unchanged".
   Do you want them requested?
