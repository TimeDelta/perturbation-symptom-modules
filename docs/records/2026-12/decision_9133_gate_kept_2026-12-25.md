# Decision 9.133: the three-row carrier gate is kept, with its justification recorded (25 December 2026)

Row 9.133 is struck, closed on 23 November 2026 and registered as amendment item 37k. The research that item 37k
left owed, "whether that narrowing's conclusions survive the dispersion form", ran on 12 December 2026 and is
`docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md`. It found that the oral row of the narrowing
**fails as written for intermediate and high extraction** under the registered dispersion form, wrote four options
A to D in its section 7 and left six questions in its section 9. Until 25 December 2026 no decision row, registration
item, study-sheet line or commit carried any of them: a search of the repository for that record's filename found
only `configs/documentation_registry.json`, `docs/README.md`, `docs/file_index.md` and the record's own companions.

The options were put to the owner on 25 December 2026, and on the second of them he ruled: **"Keep the gate"**.

## What was ruled

The three rows of the narrowing stay as the gate on the carrier's sequestration edge, as they are, with the
justification recorded. This is option B of the 12 December record's section 7. Nothing is rebuilt and no parameter
is added.

## The justification, as option B requires it

**For the rows.**

- The one experiment that measured the deciding quantity directly, unbound outflow concentration against the unbound
  fraction by portal infusion in the isolated perfused rat liver, found **no change over an almost 7-fold change of
  the unbound fraction** (PMID 6716274). That is the oral row as written.
- One observation in people, oral dosing with groups and enantiomers differing in binding, found unbound oral
  clearance unchanged (PMID 2328552). It is on the same side on its face, with binding differences too small to
  resolve what the dispersion form predicts.
- The group that set out the model comparison holds that all trustworthy steady-state perfusion data agree with the
  well-stirred form (PMID 32305951).

**Two papers read on 25 December 2026 that strengthen it, and correct how the 12 December record framed them.**
That record put the benzodiazepine and arylacetic-acid experiments in the dispersion form's column and said only
that "their reading is contested (PMIDs 31563869, 32305951, 37188529)". Read at their abstracts through the PubMed
connector on 25 December 2026, the first two say more than "contested":

- **PMID 31563869** (doi 10.1124/dmd.119.088872) re-examined diazepam, "the only drug for which isolated perfused rat
  liver (IPRL) studies have been reported not to be consistent with the well stirred model". At low protein
  concentrations "that would allow discrimination of the models of hepatic elimination" the results "were not
  consistent with the dispersion and parallel-tube models", and the authors conclude that the IPRL results "cannot be
  reasonably interpreted as proving that hepatic organ elimination is model-independent or as supporting the
  dispersion and parallel-tube models of organ elimination". So the benzodiazepine evidence the 12 December record
  counted for the dispersion form has been re-run against it.
- **PMID 32305951** (doi 10.1124/dmd.120.090530), in its own words: "we find no experimental data for high-clearance
  metabolized drugs that reasonably or unambiguously support preference for the dispersion and parallel-tube models
  versus the well-stirred model", and "the simple but unphysiologic well-stirred model is the only model that can
  describe all trustworthy published available data."

Both are abstracts. PMC serves no full text for either: both are American Society for Pharmacology and Experimental
Therapeutics copyright and not open access, which also corrects the 12 December record's reading of those failures as
"transient or unserved, not refusals, and are owed a retry". The retry was made on 25 December 2026 and returned the
same. They are on the owner's access list,
`/mnt/project-files/decision-9-133-reading-2026-12-25/papers_to_check_access_for.md`, with PMC12164722
(PMID 36195337, doi 10.1124/dmd.122.000994), whose abstract ranks the three models' estimates well-stirred >
dispersion > parallel-tube, rising with the extraction ratio and equal at low extraction.

**Against the rows, recorded with the justification as option B requires.**

- For the same compound as the direct measurement, two experiments that varied flow rather than binding, in two
  laboratories, disagree with each other: one rejects the well-stirred form (PMID 6747843), one supports it
  (PMID 3379592).
- The benzodiazepine and arylacetic-acid experiments in the same preparation fit the dispersion form (PMIDs 6491897,
  1629795, 8229684), with dispersion numbers from 0.25 to 3.03. PMID 31563869 above re-runs the benzodiazepine case
  and does not reproduce that reading, but the arylacetic-acid fit is not addressed by it.
- Nothing read was measured in human liver, by the four PubMed queries of 12 December 2026 or the two of
  25 December 2026.
- Saturable albumin binding and uptake facilitated by albumin are named in the sources as reasons the measured
  relationship departs from every simple form (PMIDs 37188529, 8229684), and they bear on the oral row more than on
  the others.

## The cost this ruling carries, which item 37k words against it

Item 37k registers the clearance model as the dispersion form (the owner, 22 November 2026: "3 clearance: dispersion
form") and states that "under CLAUDE.md's rule that the version closest to physiology is used the dispersion form
needs no justification and the well-stirred form would have needed one". Keeping the three rows therefore leaves the
gate on the carrier's sequestration edge resting on conclusions drawn under the well-stirred form while the
registered clearance model is the dispersion form. That is **a mixed method inside one node's exposure**, the kind
the uniform-method rule warns about, and it is the recorded cost of this ruling rather than an oversight. The owner
was shown it in those terms before he ruled.

## What is not settled by this

- The oral cell's value under the dispersion form. No human liver measurement of the deciding quantity exists in
  what has been read.
- The dispersion number itself, which sets the oral row's size: 0.17 adopted by the project and single-sourced,
  0.25 to 0.46 from rat tracer and bolus measurements, 3.03 fitted from a binding perturbation, and 0.5 in the
  modified model of Fagerholm 2009 (*Xenobiotica* 39(1):57-71, PMID 19219748, doi 10.1080/00498250802562652, peer
  reviewed, whose stated aim is the determinants of hepatic clearance in humans; whether its 0.5 was measured in
  humans or adopted cannot be told from the abstract). **That paper is not the one decision 9.100 excluded**, which
  is `fagerholm2022human`, the bioRxiv preprint of 20 November 2022, excluded for having no peer review and for the
  author's conflict of interest at Prosilico AB, whose software the preprint's methods use; the 2009 paper is a
  peer-reviewed Xenobiotica article whose affiliation is AstraZeneca R&D Sodertalje, so neither reason reaches it,
  and 9.101's rule does not either.
- Questions 2 to 6 of the 12 December record's section 9: whether the split measured record is recorded beside
  item 37k, the dispersion number, a medication with both an oral and an injectable product, the brief's reference
  to a section of the P5 record that points at nothing, and the three library copies (Berezhkovskiy 2010,
  doi 10.1002/jps.21958; Roberts and Rowland 1986 part 2, doi 10.1007/BF01106707; Jones et al. 1984,
  *J Pharmacol Exp Ther* 229:522). Question 2 is answered in part by this record, which places the split record
  beside the ruling; the rest stand.
- Four places state the oral row as a fact about exposure rather than about the well-stirred form: the docstring of
  `experiments/tabulate_drug_routes.py`, `docs/generated/drug_administration_routes.md` through its generator,
  `experiments/build_drug_exposure_table.py` and the note of `benet2018predicting` in `docs/references.bib`. Option A
  would have corrected them. Under this ruling they keep the rows, and whether their wording is narrowed to name the
  form is the owner's, not settled here.

## Provenance

The readings of 25 December 2026 are this session's, through the PubMed connector, abstracts only, and are not
checked by another session. Everything attributed to the 12 December 2026 record is that record's.

## Addition, 25 December 2026: the justification is registered

Asked whether the justification this ruling owes should also go into the registration, the owner answered that it
should and that the commit carrying it should be pushed. It is **amendment item 58**. It was offered to him as 57,
which was taken by the test in patients of decision 9.162 while this was being written, so the number here is 58 and
the item says so. The item records the case for the rows, the case against them, and the cost: the gate rests on
conclusions drawn under the well-stirred form while item 37k registers the dispersion form, a mixed method inside one
node's exposure. It changes no registered rule, so its commit carries no `Amends:` trailer.
