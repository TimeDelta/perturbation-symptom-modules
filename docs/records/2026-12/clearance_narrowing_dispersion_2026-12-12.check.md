# Substance check of pass DISP: does the three-row narrowing survive the dispersion form?

**Class: record. Written 12 December 2026 by a check on Fable (the system prompt names Fable 5.2,
`claude-fable-5-2`). The check proposes corrections; it rules nothing and edited nothing but this file and its
progress log** (`clearance_narrowing_dispersion_2026-12-12.check.progress.md`). Record checked:
`clearance_narrowing_dispersion_2026-12-12.md`, with its progress log, its script and the saved pages in the
session's scratchpad (`fable_queue_1212/DISP_pages/`). The mechanical round (existence of works, word-for-word
quotations, references) is the Opus check beside it (`.mech.progress.md`) and is not repeated here; this check asks
whether each source supports what it is cited for, whether measured, inferred and open things are kept apart, which
sources were not tried, and whether the proposals follow CLAUDE.md. Compounds are named by class, as in the record.

## 0. Verdict

The record's three conclusions survive the attempt to refute them:

- the algebra and every number were recomputed and hold (section 1);
- "the oral row is exact only in the well-stirred form and reverses under the dispersion form" is a correct
  property of the registered form, and this check found a second, independent source that states it (section 4);
- "no `clears` edge changes sign or existence" holds: the elasticity of unbound exposure to intrinsic clearance is
  negative in every model, by both routes, at every extraction ratio recomputed.

Three things need correcting before the record is relied on (blocking, section 2), all in how the evidence is
reported and none in the conclusions. Eleven smaller points follow (non-blocking, section 3).

## 1. What was recomputed, and what holds

- **Script.** Re-run; the output is byte-identical to the saved `elasticities_output.txt`. The dispersion formula in
  the script is the closed-boundary form of item 37k, rearranged to avoid overflow; the rearrangement is algebraically
  the same (checked by hand). Both limits reproduce (D_N 1e6 gives 0.2500, D_N 1e-4 gives 0.0498 at R = 3).
- **Exposure formulas and elasticities** (record section 2). Derived again by hand: AUC_u past the first pass is
  f_u Dose / (Q_H E), oral is that times F; the four elasticities follow; the well-stirred oral elasticity to the
  unbound fraction is identically 0 and the parallel-tube one is 1 - R e^R / (e^R - 1), negative for R > 0. Holds.
- **Tables of section 3 and the numbers of sections 0 and 5.** Every cell re-read against the output. "The
  well-stirred value at 0.7 is reached near E 0.83" recomputed: E 0.831 at D_N 0.17 (0.808 at D_N 0.35). The
  thresholds (0.24, 0.47, 0.70, 0.89; and 0.30, 0.56, 0.78, 0.93) and the doubling ratios (0.87, 0.76, 0.61, 0.37)
  are in the output. The identity "oral elasticity to intrinsic clearance = oral elasticity to the unbound fraction
  minus 1" ties sections 3 and 5 together and is satisfied by every pair of numbers quoted.
- **Counts of section 5.** Re-read in `docs/generated/drug_exposure_table.md` (lines 48-58): 62 with a carrier, 45
  with an E, the route-by-class cells (8/4/4, 8/7/2, 3/4/2), the 6 named medications. As reported, and reported as
  v4 history with the date, which is what "A measurement carries the graph it was taken on" asks.
- **Repository statements.** Item 37k (`docs/preregistration.md`), the check of 28 November (the equation; D_N 0.17,
  0.12, 0.35; no human value) and the record of 10 October (the rows, the session's own inference about other routes
  past the first pass) say what the record says they say. The P5 record holds no text on the narrowing or the
  dispersion form (a search finds 0 lines), as the record's section 1 reports.
- **Quotations in context.** All 25 saved abstracts and the saved full text were re-read. Berezhkovskiy 2010, Jones
  1984, Rowland 1984, Byrne 1985, Diaz-Garcia 1992, Hussein 1993, Evans 1991, Chou 1993 and 1997, Roberts and Rowland
  1986 (three), Wang and Benet 2019, Sodhi 2020, Schulz Pauly 2023 and Benet and Sodhi 2024 support what they are
  cited for. The exceptions are in sections 2 and 3.

## 2. Blocking findings

**B1. The well-stirred side of the measured record is reported without the contrary experiment that the cited
abstract itself names.** Section 4 says of the Jones compound: "The same compound under a change of flow gave the
same verdict (PMID 3379592, abstract)". The saved abstract (`3f07c4721480b6bb.txt`) opens by saying the opposite was
also found: "In another study by a different group, in which perfusate flow was varied, propranolol kinetics was
interpreted to conform to the sinusoidal model." That study is Keiding and Steiness 1984 (PMID 6747843, J Pharmacol
Exp Ther 230(2):474-7; PubMed holds no DOI; abstract read through the PubMed connector, 12 December 2026):
recirculating perfused rat liver, flow raised from 9 to 14 mL/min, 13 of 14 experiments, "the data reject the venous
equilibration model but are consistent with the sinusoidal perfusion model under the experimental conditions
investigated". So for the one compound on which the well-stirred row rests, two flow experiments in two laboratories
disagree, and the record names only the one that agrees, while it does say of the other side that "their reading is
contested". The Jones result itself (binding varied, the oral row's own quantity) is not touched by this, and the
headline "the measured record is split" stands; but section 4, option B ("the one direct measurement of the oral
quantity agrees with the rows") and question 2 should say that the same compound gave the opposite verdict under a
change of flow in another laboratory. *Correction:* add Keiding and Steiness 1984 to section 4 and section 8, and
reword the Smallwood sentence to say what its abstract says.

**B2. Two quotations are cited for something their sentences do not say; one of them is the only "source" for a row
of the summary table.**

- PMID 36195337, "[...] with low ER showed no differences as expected" (`8aeb9da65a6a1dea.txt`). In its abstract the
  subject of "differences" is the fitted intrinsic clearance and liver-to-plasma partition coefficient between the
  three models ("The CLint and Kp values for the hepatic models increased with the ER and both showed a rank order
  being WSM > DM > PTM", then the quoted sentence). It does not state that a change of binding leaves unbound
  exposure unchanged at low extraction. The record uses it in section 3 as "Stated by a source as well" for the row
  "IV dosed; low ER: No", and section 0 gives that row's kind of statement as "one source states it". The row holds
  by algebra (all three forms reduce to clearance = f_u CLint), and the quoted sentence is consistent with that, but
  it is a statement about fitted parameters. *Correction:* the cell of section 0 reads "algebra", and section 3 says
  what the sentence is about. (Berezhkovskiy's abstract does not supply the row either: its sentence on parenteral
  dosing gives an increase of unbound exposure when binding falls, with no condition on extraction.)
- PMID 36732075, "more remarkable differences [...] for [...] higher hepatic extraction ratios"
  (`5b4f8cbaa02e49a5.txt`). In its abstract the differences are those of fitted CLint and Kp as the number of
  sub-compartments of a series-compartment model changes, not differences between the three models; the record
  introduces it as "model differences". One sub-compartment is the well-stirred form and many approach the
  parallel-tube form, so the sense is close, but the sentence is about another model's parameter. *Correction:* say
  so, or drop the quotation; nothing rests on it.

**B3. Absence of human evidence is reported without a search for it in the log, and a search finds some.** Section 0
says "Nothing read was measured in human liver" (true of what was read) and section 6 says "No human measurement of
the oral row's quantity and no human dispersion number were found". The progress log's step 3 ends "Next: [...]
human evidence on oral unbound AUC against binding"; step 4 records no such search (the Consensus search saved is the
only general one, and its use is given as finding four theoretical or review works). Under "A failed source is not a
finished search", absence is reported after a second source is tried and the report says which were tried. One
PubMed query by this check (the Jones compound, oral, unbound, its glycoprotein carrier, binding) returned, among
five records:

- Lalonde et al. 1990 (PMID 2328552, doi:10.1038/clpt.1990.56, abstract): 10 young and 10 older healthy people,
  oral dosing for 6 days; the older group had more alpha-1-acid glycoprotein and a lower unbound fraction of one
  enantiomer, and "After protein binding was accounted for, the unbound oral clearance of each enantiomer was
  similar in both groups"; the two enantiomers differ in binding and "The unbound oral clearance d/l ratio was not
  different from unity in either group". That is a human observation of the oral row's quantity for a
  well-extracted compound, and on its face it sits on the well-stirred side. *This check's own caution, not in the
  source:* the binding differences are small (group and enantiomer differences, not a 7-fold perturbation); at D_N
  0.17 and E 0.7 a 20% change of the unbound fraction moves unbound oral exposure by about 10%, which 10 people a
  group would not resolve, and the abstract does not give the sizes. So it does not settle the row; it does mean
  "no human measurement" is not the state of the literature.
- Belpaire et al. 1989 (PMID 2722116, doi:10.1111/j.1472-8206.1989.tb00667.x, abstract): rats in vivo with
  inflammation; the oral AUC rose 20-fold against a 4-fold fall of the unbound fraction, which the authors read as
  a fall of intrinsic clearance. Confounded, but it shows the in-vivo literature on this compound and its carrier
  was within one query's reach.

*Correction:* section 6's first bullet says which searches for human or in-vivo evidence were run (none, as logged)
or the search is run and reported; section 0's "Nothing read was measured in human liver" is kept as it is; the
Lalonde abstract is put beside the Jones experiment with the caution above, or under "not yet weighed". The human
dispersion number is a different matter: the check of 28 November did search for one, and the record may lean on it
for that half of the sentence.

## 3. Non-blocking findings

**N1. A second source for the main conclusion exists and was not found.** Morgan and Smallwood 1990, "Clinical
significance of pharmacokinetic models of hepatic elimination" (PMID 2178850, doi:10.2165/00003088-199018010-00004,
Clin Pharmacokinet 18:61-76, a review; abstract read through the PubMed connector): "The greatest differences are
seen in predicting the effect [...] of changes of hepatic blood flow on blood concentrations, and changes of protein
binding on unbound blood concentrations" for oral dosing, and "Until more data on the applicability of the models are
obtained in humans, the undistributed sinusoidal and venous equilibrium models, which represent the opposite extremes
of behaviour among the available models, should both be used". The record's sourced statement of the changed row
rests on one abstract by one author (Berezhkovskiy 2010), whose "may be beneficial" is hedged and whose supporting
data are unread. This review is independent of it, comes from the laboratory of the Jones experiment, and states the
model-dependence of exactly the oral, binding, unbound quantity. Its closing sentence is close to the record's
option D and is worth quoting to the owner with it. Found with one query (the two model names, oral, unbound,
binding, humans).

**N2. "Split" understates how the three binding experiments fall on the oral row's quantity.** Section 0 groups
PMIDs 6491897, 1629795 and 8229684 as experiments that "fit the dispersion form [...] with dispersion numbers from
0.25 to 3.03". Read by the quantity that decides the oral row, the arylacetic acid (D_N 3.03, range 0.89-7.56) is
near the well-stirred end: the record's own table gives -0.10 at E 0.7 against -0.50 at D_N 0.17, and section 4 says
so ("a fifth"). So of the three compounds whose availability was measured against the unbound fraction, one gives no
dependence (the Jones compound), one gives a dependence a fifth of the tracer-number prediction, and one, the
benzodiazepine, gives the tracer-like number and is the contested one. The record states each fact; the summary in
section 0 and question 2 would be more exact as "one compound at the well-stirred row, one near it, one at the
dispersion form and disputed". Also, PMID 6491897's abstract compares the parallel-tube and well-stirred forms only
and names no dispersion form, so "fit the dispersion form" is not what that source says.

**N3. "In the same preparation" covers two designs.** Jones et al. and Smallwood et al. perfused in a recirculating
system with a constant portal infusion; the benzodiazepine and arylacetic acid experiments were single-pass. The
organ and species are the same, the design is not, and the designs differ in exactly what is held fixed (input rate
against input concentration). The record's section 4 describes each; section 0's phrase should not suggest more.

**N4. The Jones inference uses an anchoring the record's own section 3 argues against, and an assumption it does
not state.** Recomputed: a 100-fold fall over a 6.5-fold rise of the unbound fraction pins R at 1.105 under the
parallel-tube form, and at that same R the dispersion form gives 7.4-, 4.0- and 1.3-fold (the record's numbers).
But R is model-specific; what is shared between models is the observed extraction at the starting point (0.669),
which is the convention section 3 adopts. Anchored that way the dispersion form predicts 9.8-fold (D_N 0.17),
5.4-fold (0.35) and 1.6-fold (3.03); a fall under 1.2-fold needs D_N near 10. The direction of the record's reading
is unchanged and a little stronger. The unstated assumption is that the authors' "100-fold" was computed from an
intrinsic clearance fitted at the low end of their range; the abstract does not say how, and the full text is owed
(question 6 already asks for it). The passage is marked as the pass's inference, which is why this is not blocking.

**N5. Two citations for "contested by the other side" do not contest the 2024 position.** Section 4 says the Benet
group's later position (PMID 39564109) "is itself contested by the other side (PMIDs 31398312 and 39013583,
abstracts)". PMID 31398312 is from 2019; its abstract challenges the earlier claim that the clearance concept implies
the well-stirred form, which is the same line of argument but not the 2024 paper. PMID 39013583's abstract argues for
a dispersive liver and does not mention the claim. "Opposed by" in general is supported; "contests that position"
needs a source that does, or the earlier claim named as what is contested.

**N6. A dispute that bears on the origin of 0.17 is in the log and not in the record.** The full text of Benet and
Sodhi 2024 (`715912df0dbaa1de.txt`) re-plots the 1986 correlation (PMID 2871151) and says that "when the IVIVE
underprediction is accounted for, all of the data appear to be best described by Equation 6", the well-stirred
expression. The record cites the 1986 correlation in section 4 as finding the dispersion form "described the data
better than either", and the check of 28 November found that correlation to be the most likely origin of 0.17. The
re-plot is the authors' argument, not a measurement, but it belongs beside the citation and under section 6's bullet
on D_N.

**N7. One sentence of section 3 states the form's mechanism as physiology.** "The reason is physiological and not an
artefact of the formula: [...]" is the pass's own explanation, with no source, of why the plug-flow and dispersion
forms give the reversal. It is a correct account of the model. Whether the liver does it is what section 4 calls
unsettled, so the sentence should read as the form's mechanism (inference), in line with the record's own "Read
together" paragraph.

**N8. "That identity, and nothing more general, is the row" was not checked against the paper the row comes from.**
Benet 2018 was not re-read by the pass (nor by this check), and Benet and Hoener 2002 (PMID 11907485,
doi:10.1067/mcp.2002.121829), which `docs/references.bib` records as the analysis Benet 2018 restates and as "not
retrieved", was not tried. The docstring of `experiments/tabulate_drug_routes.py` says the rows "were read under" the
well-stirred form, which is the repository's reading. The algebra shows the row is exact only in that form among the
three; the authors' own present position (section 4) is that the expression is general. Both are in the record; the
sentence in section 2 should say "in these three models" and that the source's derivation was not re-read.

**N9. The elasticities are to the unbound fraction, and the edge is from the carrier.** For one carrier with linear
binding, the elasticity of the unbound fraction to the carrier's concentration is -(1 - f_u), so every number of
section 3 is scaled by (1 - f_u) before it is an effect of the carrier: near full size for a compound bound 95%,
half size for one bound 50%. This applies to all rows alike and changes no sign. It matters for section 5's sizes
("about +0.2 to +0.55", "-0.13 to -0.5") if they are ever read per medication, and for option C, where the unbound
fraction would have to be sourced with the extraction ratio.

**N10. The options against CLAUDE.md's modelling rules.** No gene is placed anywhere in the record, so "No gene is
chosen by analogy" is not engaged. No option adds a learned parameter, and options A and C say so, as "The owner's
suggestions are read as specifying, not learning" asks. Three remarks:

- Option B's cost is framed by the uniform-method rule, which is worded for a quantity compared across populations;
  the record says it is applying it "inside one node's exposure rather than between populations". That is an analogy
  to the rule, not the rule. The rule that does bind B is "The version closest to physiology is used", and the record
  is right that B needs a recorded justification under it; the available one is empirical (the Jones experiment),
  now with B1's qualification.
- "B is the only option that needs a justification under the modelling rule": option D also sets aside the
  registered form's consequence for the oral cell (it relies "on neither"), and whether that needs a line of
  justification is the owner's to say. Option D has the support of N1's source.
- Options A and C use "one fixed, sourced number" for D_N. Every candidate is a rat value, as the record says twice;
  by the check of 28 November, using one for human liver "would be a choice to record as such". A single D_N for all
  medications is the uniform method; a compound-specific one (the 3.03) would not be, and the record does not
  propose it.

**N11. Smaller points.**

- Section 6 says the Consensus copy of Mehvar 2018 "was not used because its licence is not yet verified". Correct
  under the Consensus rule. Its Europe PMC record (`7e9685877f6f9750.txt`) is the abstract only; the journal is an
  open one, so a Crossref licence entry may settle it quickly on Opus.
- The saved pages are in the session's scratchpad, which a container replacement clears; section 8's file names
  point at nothing durable until the session copies them beside the record (the session's step, not the pass's).
- From the mechanical log (Opus, round 1, unfinished when read): the phrase "most permissive label route" in
  option C is in quotation marks and is not word for word in any file checked; and the docstring quotation in
  section 1 is in `experiments/build_drug_exposure_table.py`, a file its sentence does not name.

## 4. Sources that should have been tried, in one list

| work | why | read by this check |
|---|---|---|
| Keiding and Steiness 1984, PMID 6747843 | the contrary flow experiment on the Jones compound (B1) | abstract, PubMed connector |
| Morgan and Smallwood 1990, PMID 2178850, doi:10.2165/00003088-199018010-00004 | second source for the model-dependence of the oral row; recommends carrying both extremes (N1) | abstract, PubMed connector |
| Lalonde et al. 1990, PMID 2328552, doi:10.1038/clpt.1990.56 | a human observation of unbound oral clearance against binding (B3) | abstract, PubMed connector |
| Belpaire et al. 1989, PMID 2722116, doi:10.1111/j.1472-8206.1989.tb00667.x | in-vivo rat data on the oral quantity, confounded (B3) | abstract, PubMed connector |
| Benet and Hoener 2002, PMID 11907485, doi:10.1067/mcp.2002.121829 | the derivation behind the three rows (N8) | not read (no abstract; full text not tried) |
| Benet 2018 itself, and Hochman et al. 2015, Table 2 | which liver model each table assumes | not re-read (the record says so) |

The four abstracts were read in the PubMed connector's answers on 12 December 2026 and are not saved as pages; a
pass that takes them into the record saves them as the others are saved. None was read in full, and none is a
preprint. Their `docs/references.bib` entries and licences are Opus work.

## 5. What this check did not do

- It did not read any full text beyond the one the pass saved (Benet and Sodhi 2024); Jones 1984, Berezhkovskiy
  2010, Roberts and Rowland 1986 part 2 and Keiding and Steiness 1984 remain abstract-only, and N4's assumption can
  only be closed by the Jones full text.
- It did not search for a human dispersion number again (done on 28 November) or for work applying the dispersion
  form to the kidney or gut wall (the record's section 6 leaves both open).
- It did not judge which option the owner should take.
