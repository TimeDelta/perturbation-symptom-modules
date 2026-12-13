Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

# Check of G3, conclusions lens: sections 1, 4, 5 and 6 (7 December 2026)

Scratch report, not a repository document. Checked: `G3_precedent_and_sufficiency.md` (written on Fable, finished
15:54 UTC, repository at `f79c98c4`). Continues the Fable check stopped at its step 7
(`G3_precedent_and_sufficiency.verify.progress.md`), whose steps 1 to 6 are taken as done and are not redone. Progress
log: `G3_check_opus_conclusions.progress.md` beside this file. My own saved material: `check_conclusions/`. Two other
Opus checks of G3 ran beside this one on other lenses (precedent: `G3_check_opus_precedent.md`; counts:
`G3_check_opus_counts.progress.md` and `work_G3_check/`); where this report uses their findings it says so, and the
findings I re-ran or re-read are marked as checked. "Compound", "medication" and "treatment" are used throughout.

No number here was measured on any graph or model. The figures are counts of input files, arithmetic, and published
values.

## 1. What was read for this lens

- The G3 report in full, and its progress log.
- Decisions 9.131, 9.162 and 9.165 at the repository's current head, `2d8cb701` (saved as
  `opus_conclusions_open_decisions_HEAD.md`). **The head has moved since G3 and the stopped check read `f79c98c4`**, and
  row 9.162 changed in between: commit `65da9464` (7 December 2026, 16:07 UTC, thirteen minutes after G3 finished)
  records the owner's rulings on test 1. 9.131 and 9.165 did not change.
- The test 1 reading, `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md`, which was on
  `main` at `f79c98c4` already (added in `c7324f51`, 5 December 2026). G3's log names it as a next step at its step 0
  and never records reading it.
- G1's report sections 7 and 8, and G1's and G2's checks (`G1_posted_item_results.verify.md`,
  `G2_participant_level_access.verify.md`) in full.
- Through the PubMed connector, two records re-read only to check what the parallel checks rest on (saved in
  `check_conclusions/pubmed_spotcheck.md`): PMID 25505693 and PMID 37061079.
- `configs/centrally_acting_drugs.csv` at `2d8cb701`, for whether the test 3 compounds are in the compound list.
- The counts check's HAM-D profile script, re-run by me on G1's `ctgov/item_values.csv`; my output
  (`check_conclusions/hamd_profiles_rerun.out`) is byte-identical to theirs.

## 2. Section 4: does each grade follow from the evidence?

### 2.1 Test 1: "Confirmatory for the method" does not follow

G3's row reads: claim "The method recovers classes that differentiate treatment when such classes exist, and does not
when they do not (test 1)"; grade "Confirmatory **for the method**, subject to that reading's own findings, which this
pass did not re-examine"; obstacle "Nothing in data". Three things contradict it.

1. **The reading on `main` when G3 was written already said test 1 does not show this.** Its section 0, item 2:
   "What they do not show. [...] (b) That the method recovers classes: the classes and constructs are handed in,
   though row 9.162 describes the test as recovering them." and "(d) That the modules matter: a reading with no
   modules, computed by this pass as a reference, gives 1.56 and 1.55 where the grown arm gives 1.93 and 1.84" (mean
   own rank of 8, chance 4.5, lower is better). On the negative control (item 3): "It guards the statistic, not the
   method." So the claim G3 graded confirmatory is one the record says the test cannot make, and the control G3's
   claim leans on ("and does not when they do not") is one the record says cannot fail for a wrong derivation.
2. **The owner has since ruled the narrow reading** (9.162 at `2d8cb701`): "Test 1 is said to show in the exam that if
   relief works by opposing what induces, a model fitted to `induces` alone carries what is needed to tell which class
   a compound is for, in synthetic worlds built on that premise, with given classes; not that relief works that way,
   that the method finds the classes or that the modules are what makes it work ("5.6 correct"). This narrows the
   description of test 1 above as "whether the method recovers classes that differentiate it": the built test hands
   the classes in."
3. **By G3's own definition it cannot be confirmatory yet.** G3 defines confirmatory as "one statistic and threshold
   fixed before any model output is seen". Test 1's outputs have been seen, its construct weighting and opposition
   unit "stay open" (9.162), its rulings of 7 December are "not built", and the run cannot complete seeds 5 and 8
   until the dose calibration is fixed (the reading, section 0 item 7; 9.162).

So the row should read: claim as the owner ruled it ("5.6"); grade *supporting, for that narrow statement only, once
the ruled changes are built and rerun with the two open choices fixed before the rerun*; and the obstacle is not
"nothing in data" but the module-free control, which on the reading's numbers does as well as the grown modules or
better, so test 1 gives no evidence that the modules are what tells the classes apart.

This matters for the owner's worry more than any count in G3: G3's answer leaned on test 1 as the one confirmatory
leg ("confirmatory only for test 1 as method validity", section 1 item 6; "The confirmatory weight then rests on test
1 for the method", option A). With test 1 narrowed, **no test in hand, built or proposed, carries confirmatory weight
for the statement that the mechanism-driven nosology differentiates treatment.**

A smaller point for the owner, not a G3 error: the quotation 9.162 attaches to test 1, "will only validate the method
not the model" (the owner, 23 November 2026), was said in 9.131 of the separate hypothesis-mining experiment ("Will need
separate experiment with different lockbox draw, etc and will only validate the method not the model."). G3 follows
9.162 in reusing it.

### 2.2 Test 2: "Descriptive", with a weaker ceiling than G3 gives

G3's grade (descriptive; supporting "if a clean sweep of the 7 to 9 independent answers is what is pre-specified")
follows in kind, but the numbers under it have moved:

- Under the harness's proposed default (`ordinal` / `missing`) the 2 contrasts include one between presentations with
  the same construct set, so **one informative contrast** remains (the stopped Fable check, step 2; the counts check's
  `work_G3_check/test2_effective_k.out`, which ran the harness's own functions at `8834e2c1`). A supporting test
  cannot be pre-specified on one contrast.
- Under `below_every_listed`, 100 of the 102 contrasts rest on at least one cell where a guideline's silence was filled
  in (stopped check, step 4 (c)), 9 contrasts are drawn in opposite directions by two guidelines (all bipolar
  depression against mania, all with lithium; counts check), and 2 are a class against its own member (stopped check,
  step 4 (d)). What is left is 7 informative presentation pairs, 6 of them independent presentation differences
  (counts check). So "7 to 9" should read "6 to 7", and most of the known answers under that reading are the
  imputation of silence, not a guideline's statement.
- G3's "rows 2, 9 and 13 ... tie by construction" follows the record's table, not the CSV the harness reads, where
  bipolar depression carries `elevated_mood_or_mania` beside the depressive constructs (stopped check, step 4 (a)).
  The direction of the conclusion is unchanged.

### 2.3 Test 3: "Descriptive" holds and is strengthened

- **G1's verified census does not change the grade.** Of G1's six new rows, the ones from trials that separated from
  placebo on the total are brexanolone, zuranolone and lithium added to quetiapine XR. G1's check left lithium's
  separation unestablished in its own table ("no analysis posted for it; the publication was not read") while listing
  it in its summary as separated; the counts check read the publication, and I re-read it: Bourin et al. 2014, PMID
  25505693, [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9): "a statistically significant
  treatment group difference of -2.69 (p < 0.001)". According to PubMed, then, lithium add-on did separate. But
  brexanolone and zuranolone are not in `configs/centrally_acting_drugs.csv` by name, and lithium is in it with
  `already_admitted` False. So for compounds in the list, G1 adds at most one row with an effect (lithium, add-on, on
  the YMRS beside asenapine and olanzapine, and only if it is admitted) and nulls (bupropion is admitted;
  edivoxetine and eszopiclone are not in the list). G3's "13 rows" tier is, in usable known answers, about 5 single
  compounds plus lithium, still about 4 or 5 distinguishable profiles, still the clean-sweep-or-nothing regime of
  G3's own table.
- **The known answer is itself noisy, which G3 does not weigh.** Re-running the counts check's script on G1's posted
  values: two trials of the same compound give item profiles that agree poorly over the 12 mapped HAM-D items
  (brexanolone -0.37, 0.62, -0.20; zuranolone 0.66, 0.42, 0.08; duloxetine, record against registry, 0.50; mean over
  same-compound pairs 0.24 against 0.05 for different compounds). The script's estimate of one trial's profile
  reliability is 0.26 to 0.58, so even a model that knew the true profile would correlate about 0.5 to 0.76 with one
  such trial, at or under the 0.60 that G3 says a single HDRS analysis needs alone. The large pooled analyses (the
  SSRI and duloxetine rows) are better; single registry trials are not. This is an inference from the script's
  approximate standard errors, not a published finding.
- Whether each tabulated compound can be scored at all was checked by neither G1 (its section 8, point 6) nor G3.
  In the list at `2d8cb701`: escitalopram is absent; the SSRIs, duloxetine and venlafaxine carry the verdict "no
  brain-expressed target" (the build does not apply verdicts and the table is stale under 9.123,
  `docs/generated/build_exclusions.md`); lamotrigine, olanzapine, risperidone and paliperidone are "admitted";
  asenapine and lumateperone "target only, no measured Kp,uu,brain". Whether the model's field for an SSRI carries its
  transporter target is a question about the graph that this check did not ask and cannot answer without a build.

### 2.4 The other rows

- Duloxetine against SSRIs as a negative control: follows, and note that the record's duloxetine and the registry's
  duloxetine profile agree at only 0.50, which bounds how cleanly the null can be read.
- "In patients": "None" in hand follows. "On precedent [...] as likely to be null as positive" is the precedent
  lens's to weigh; that check found a replicated positive clinical-subtype finding G3 omitted (atypical depression,
  MAOI against tricyclic) but agreed that tests between SSRI-class compounds are mostly null.
- G3's two observations on the wording of 9.162 follow, and are now stronger: with test 1 narrowed, "differentiates
  treatment" has no confirmatory leg at all, not only none from tests 2 and 3.

## 3. Section 5: the options against what the owner has ruled and what G2's check found

| Option | Against the owner's rulings | What G3 leaves out |
|---|---|---|
| **A.** Tests 2 and 3 descriptive, no new data | Consistent with 9.162, which calls test 2 "a known-answer check". | Its sentence "The confirmatory weight then rests on test 1 for the method" no longer holds (section 2.1): under A the exam has no confirmatory leg for the treatment claim, so A in effect asks the owner to reword the claim of 9.162 ("differentiates treatment") to consistency. That is a ruling for the owner, and A should say so. The cross-validated reading of 9.165 does not fill the gap: it scores recovery of `induces` links, and whether it is confirmatory or supporting is still open (9.165 (5)). |
| **B.** Widen test 2 | No conflict; 9.162 leaves "the guideline sources of test 2" open. | The silence ruling decides between 1 informative contrast and 6 to 7 informative pairs whose answers are mostly imputed (section 2.2); the 9 contrasts two guidelines draw in opposite directions need a rule too (exclude, or score against each guideline). |
| **C.** Widen test 3 | No conflict. | Two questions already with the owner gate its routes and are not named: whether a registry results table falls under the no-peer-review rule (G1 section 8, point 4), and the digitising licence question for no-derivatives figures (G3 names only the latter). G1's checked census adds at most one usable row with an effect (section 2.3). The profile noise of single trials (section 2.3) argues for pooled analyses over more single-trial rows. |
| **D.** Huhn et al. 2019 | Adding a test is the owner's; 9.162 registers three. | The count is wrong: per-domain results cover 21 antipsychotics for positive, 21 for negative and 28 for depressive symptoms, not 32 (the precedent check, from the full text read through the connector; quotations in `opus_G3/pubmed/huhn2019_fulltext_quotes.md`), so the critical value is about 0.37 at 21, not 0.31. The licence is unverified (the precedent check found the connector's copyright record contradictory). Not every one of the 32 is in the compound list (the precedent check counts 23). Adding a test after the data for tests 2 and 3 are in view adds to the scoring multiplicity G3 itself warns about. |
| **E.** Participant-level data | 9.131 and 9.162 already hold it "In parallel" through "a faculty lead recipient"; open in 9.131: "the unestablished access terms". | Everything on how long and on what terms (next table). |
| **F.** Hypothesis mining "in reserve" | **Conflicts with 9.131.** The owner ruled on 23 November 2026: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model", after "I like that framing but I think it requires a much higher burden of proof than current data can show" and "I don't think the current experiment can truly show it" ("I meant both"). And 9.165 has since removed the single held-out draw, so the "different lockbox draw" that experiment would need has no design yet. | F should read: the fallback named in 9.131 is not available as a reserve; the owner set it aside on 23 November 2026 as needing a separate experiment that current data cannot support (the stopped check, step 6, found this omission; confirmed here at `2d8cb701`). |

**What option E takes, from G2 and its check** (none of it is in G3):

| Condition | As G2's check found it |
|---|---|
| Who leads | A faculty member of the owner's own institution must be lead recipient; the owner can be listed only as an "Other Recipient". The institution's signing official (eRA Commons SO role) signs too. A lead recipient who changes institutions ends the access. |
| How many requests | Two: STAR\*D, CATIE, CO-MED and STEP-BD are in permission group "NDA-GRU"; EMBARC is in "NIMH Data Archive", with its own certification and signatures. EMBARC already overlaps the model's data (9.131). |
| How long | The archive's review "can take up to 10 business days" (its 2021 and 2024 tutorials; not confirmed on the current procedure page); G2's own estimate, marked as one, is "about three to eight weeks from the first conversation". Vivli: "On average it takes a few months", and it needs a qualified statistician on the team. YODA: median 80 days to access (as of 1 July 2026). Clinical Study Data Request: 139 days in 2019, its own news page. |
| Standing risk | The archive's pages carry, unchanged at 15:53 UTC on 7 December 2026: "This repository is under review for potential modification in compliance with Administration directives." The July 2026 clearance record shows a revision of attestations and terms and no sign of what the modification would be. |
| Where the files may be | NIH notice NOT-OD-25-081 (March 2025) treats sharing controlled-access data with public generative AI tools as a breach of non-transferability. It was read only through the fetch tool's rendering and its title is about genomic data, so whether it binds the archive's clinical ratings is for the archive or the signing official to say; on the stricter reading, record-level files never enter an assistant session or a cloud coding environment, and the analysis code is written against the public structure definitions and run by a listed recipient on the institution's systems. **This changes how this project, which is worked through assistant sessions, would do the patient test.** |
| What the data hold | Item-level structures exist (Hamilton 17 items, Quick Inventory 16, PANSS 30). "Item scores at each visit" for STAR\*D is not supported by anything G2 read; the assessment schedule has to be read from the collection's documents before the analysis is designed. STAR\*D's randomised comparison between compounds is its level 2 (N = 727 in Rush et al. 2008, G3's own table); level 1 is citalopram for everyone. CATIE's outcome is time to discontinuation. |
| Duration | One year, renewable; no redistribution. |

So the earliest a patient-level analysis could start is weeks after a faculty member agrees to lead, if the archive is
unchanged, and months for any sponsor route; and on precedent (G3 section 2) its expected result is small or null.

## 4. Section 1 of G3, point by point

| Point | Follows? |
|---|---|
| 1. Data enough for tests 2 and 3 as known-answer checks, not for a confirmatory claim; the literature's "differentiates treatment" is a claim about patients | Holds as a statement about tests 2 and 3. Incomplete: it leaves the impression that something else (test 1) is confirmatory. With test 1 narrowed, the worry is more than half right: nothing in hand is confirmatory for the treatment claim. For test 2, "known-answer check" under the harness's default means one informative contrast; the row-by-row display of the 22 distinctions is what can be reported. |
| 2. Precedent: participant-level data, mostly null, positives small, the biology one did not replicate | Not my lens; the precedent check qualifies "mostly null" (a replicated positive clinical-subtype finding was omitted) and names a direct published analogue G3 said it did not meet (McCutcheon et al. 2023, which I re-read through the PubMed connector, PMID 37061079, [10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004): a receptor-affinity grouping of antipsychotics tested on its "ability [...] to predict antipsychotic-induced clinical effects quantified according to an umbrella review of clinical trial and treatment guideline data"). For the owner this cuts in favour of the narrower claim: a mechanism-derived grouping checked against aggregate and guideline data is a published kind of result, about compounds and not patients. |
| 3. Test 2: 2 contrasts by default, 102 otherwise, effective 4 to 9 | 2 and 102 hold (harness-confirmed). "Effective 4 to 9" -> 1 under the default, 6 to 7 under the alternative, with 100 of 102 contrasts resting on filled-in silence and 9 contrasts in conflict (section 2.2). |
| 4. Sign-test arithmetic | Holds (stopped check, step 1). |
| 5. Test 3: 7 rows, about 4 profiles; SSRI and duloxetine Spearman 0.91 | Holds; "13 mapped items" on the HDRS is 12 (stopped check, step 3). Missing: G1's census adds at most one usable row with an effect, and single-trial profiles replicate poorly (section 2.3). |
| 6. Descriptive now; supporting after bounded work; "confirmatory only for test 1 as method validity, and for the claim in patients only through participant-level data" | The test 1 half does not hold (section 2.1). The patient half holds, without its conditions (section 3). |
| 7. Huhn 2019 could change test 3's size | Overstated: 21, 21 and 28 compounds by domain, not 32; a different question from test 3 as registered; licence unverified (section 3, option D). |

## 5. Section 6 of G3: limits it states and limits it should state

The limits it states are accurate. It does not state:

- that the test 1 reading was not read, although section 4 grades test 1 (its log shows it was planned and not done);
- that no option was checked against the owner's earlier rulings (option F);
- that whether each test 3 compound is in the compound list, or has a field the model can derive relief from, was not
  checked;
- that the reliability of the published item profiles, the target test 3 scores against, was not considered;
- that the conditions and lead times of the participant-level route were left to G2 and not carried into section 5.

"Sibling passes [...] not verified here" is now answered: G1's census holds with one correction and one omission that
cut its usable rows (section 2.3); G2's holds with five additions, all of which bear on option E (section 3).

## 6. Verdict on this lens

**G3 holds with corrections, and one of them changes its answer.** Its reading of tests 2 and 3 (descriptive now,
the literature's claim needs patients) follows and is if anything too generous. Its grading of test 1 as
confirmatory for the method does not follow from a record on `main` when it was written, and the owner has since ruled
the narrow reading; with that leg gone, G3's structure of "descriptive tests 2 and 3, confirmatory test 1" becomes
"no confirmatory leg for the treatment claim". Option F misstates a standing ruling. Option E omits every condition the
owner would weigh before ruling the patient route feasible.

## 7. Corrections (old -> new, with the evidence)

1. Section 4, test 1 row, and section 1 item 6: "Confirmatory **for the method**" for "The method recovers classes
   that differentiate treatment when such classes exist, and does not when they do not" -> claim as the owner ruled it
   on 7 December 2026 ("5.6 correct": given classes, synthetic worlds built on the premise; not that the method finds
   the classes or that the modules make it work); grade supporting for that statement only, after the ruled changes are
   built and rerun with the weighting and opposition unit fixed first. Evidence: the test 1 reading, section 0 items
   2 (b), 2 (d) and 3, on `main` since `c7324f51`; 9.162 at `2d8cb701`.
2. Section 4, test 1 row, obstacle: "Nothing in data" -> the module-free control does as well as or better than grown
   modules (1.56 and 1.55 against 1.93 and 1.84); the run stops at seeds 5 and 8 until the dose fix is built. Evidence:
   the same reading; 9.162.
3. Option A: "The confirmatory weight then rests on test 1 for the method" -> under A no test carries confirmatory
   weight for the treatment claim; A implies rewording 9.162's claim to consistency, which is the owner's ruling.
4. Option F: "Keep the fallback [...] in reserve" -> the owner ruled on 23 November 2026 that hypothesis mining is
   "Not claimed for now" and "Will need separate experiment with different lockbox draw", which current data cannot
   support in the owner's judgement; 9.165 removed the single draw. Evidence: 9.131 and 9.165 at `2d8cb701`.
5. Section 1 item 3 and section 4, test 2 row: "effective number of independent known answers [...] between 4 and 9"
   / "7 to 9" -> 1 under the proposed default; 6 to 7 informative presentation pairs under `below_every_listed`, with
   100 of 102 contrasts on filled-in silence and 9 in conflict. Evidence: stopped check steps 2 and 4; counts check
   `work_G3_check/test2_effective_k.out`.
6. Section 3.3 "13 rows" tier and section 1 item 5: "13 rows [...] four correct identifications are within reach" ->
   with G1's checked census, the rows usable by the model with an effect are about 5 single compounds plus lithium
   add-on if admitted; brexanolone and zuranolone are outside the compound list; bupropion, edivoxetine and
   eszopiclone are nulls. Evidence: G1 check section 3.1; Bourin et al. 2014 (PMID 25505693, separated, p < 0.001);
   `configs/centrally_acting_drugs.csv` at `2d8cb701`.
7. Section 1 item 7 and option D: "for each of 32 antipsychotics" -> 21 (positive), 21 (negative), 28 (depressive);
   critical value about 0.37 at 21; licence unverified. Evidence: the precedent check's full-text quotations.
8. Option C: add that the registry route waits on the owner's answer to whether registry tables fall under the
   no-peer-review rule (G1 section 8, point 4).
9. Section 3.3: "HDRS-17, 13 mapped items" -> 12 (stopped check, step 3; counts check, step 3).

## 8. What G3 missed that the owner needs before ruling the data feasible

1. Test 1, the only leg G3 called confirmatory, has been narrowed by the owner and is matched by a module-free
   reading; so the exam has no test, in hand or proposed, that shows the modules are what differentiate treatment.
   Inference, offered for the owner and not ruled: the module-free control the owner approved for test 1 would be
   needed beside tests 2 and 3 too, or a pass there would not show the nosology is responsible.
2. Under the harness's default, test 2 has one informative contrast.
3. The known answers of test 3 are noisy: single-trial item profiles of one compound replicate at 0.24 on average,
   which caps what any model can score against them.
4. Whether the test 3 compounds can be scored at all (escitalopram absent; SSRI-class verdicts; brexanolone,
   zuranolone absent; lithium not admitted).
5. Two pending owner questions gate test 3's routes: registry tables under the peer-review rule, and digitising
   no-derivatives figures.
6. The participant-level route's conditions: a faculty lead recipient and a signing official; two requests;
   weeks (archive) to months (Vivli, YODA, Clinical Study Data Request); the archive's "under review for potential
   modification" banner; NIH's notice on generative AI tools, which on the stricter reading keeps the files out of the
   assistant sessions this project runs in; STAR\*D's randomised contrast is level 2 only, and its item schedule is
   unread.
7. Option F is not a reserve: the owner set it aside on 23 November 2026.
8. A published analogue of the narrower claim exists (McCutcheon et al. 2023), which supports reporting tests 2 and 3
   as a check of the classification against known compound effects.

## 9. How G3's answer to the owner changes

G3 said: the worry is half right; tests 2 and 3 are known-answer checks, test 1 is confirmatory for the method, and the
claim in patients needs participant-level data.

Corrected: **the worry is more than half right.** With the data in hand, and the routes G1 and G2 checked, the exam can
report that the derived relief is consistent with known guideline distinctions and published item effects, row by row,
for about six compounds and six or seven presentation pairs, and that in planted worlds a model fitted to `induces`
carries what is needed to tell which given class a compound is for. None of these is confirmatory for "the
mechanism-driven nosology differentiates treatment", and none yet shows the modules are what does the work. A claim in
those words needs the patient route, which is open in principle but takes a faculty lead recipient, weeks to months,
analysis run off the assistant sessions, and on precedent is likely to give a small or null result. Whether to reword
9.162's claim to the consistency statement, or to hold it for the patient route, is the owner's to rule.

## 10. Limits of this check

- Opus, not Fable, under the owner's waiver; whether a Fable recheck follows is the owner's to say.
- Two sources were re-read through the PubMed connector; every other literature finding used here is the precedent
  check's or G1's and G2's checks', cited as theirs. The connector's result carried a notice addressed to an AI
  assistant (on attribution); it is reported in `check_conclusions/pubmed_spotcheck.md` and was not acted on.
- The counts check had not finished when this was written; its test 2 counts reproduce the stopped Fable check's and
  were not re-run by me beyond the HAM-D profile script. Its power simulations are not used.
- NOT-OD-25-081 is cited from G2's check, which read it only through the fetch tool's rendering.
- Whether a compound's field in the model carries its target was not examined; it needs a build.
- Nothing was measured on any graph or model, and the repository was not edited.

## Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`:
`G3_check_opus_conclusions.md` (this report), `G3_check_opus_conclusions.progress.md`,
`opus_conclusions_open_decisions_HEAD.md` (decision log at `2d8cb701`), `check_conclusions/pubmed_spotcheck.md`,
`check_conclusions/hamd_profiles_rerun.out`.
