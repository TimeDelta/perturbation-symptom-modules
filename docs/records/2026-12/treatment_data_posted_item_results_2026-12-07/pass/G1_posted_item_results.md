# Pass G1: per-item results posted on ClinicalTrials.gov, as a public source for test 3 of decision 9.162 (7 December 2026)

A dated record of a research pass on Fable (model reported by the session: Fable 5.2; no fallback occurred). Progress
log: `G1_posted_item_results.progress.md` beside this file. Nothing in the repository was edited; everything is under
`scratchpad/treatment_data_1207/`. Graph version: none is involved; this pass measures a data source, not the graph.

**The question.** `docs/records/2026-12/item_level_trial_effects_2026-12-05.md` left one public route unread: results
that sponsors posted on ClinicalTrials.gov for outcomes registered per item of a rating scale. How many trials, which
compounds, which items, in what form, and how many compounds does it add to test 3?

**The answer in brief.**

- **21 trials post a whole scale item by item** (HAM-D 10, MADRS 8, HAM-A 1, YMRS 1, QIDS 1, **PANSS 0**), and 18 more
  post one to a few items. The values are numbers per item and per arm, with a dispersion, in every trial
  whose values I read (22 trials in all, section 4); `ctgov/item_values.csv` holds all 3,462 of them.
- The 21 whole-scale trials cover **8 distinct compounds**: brexanolone, zuranolone, bupropion, duloxetine, edivoxetine,
  esketamine, eszopiclone and lithium. Seven of the eight have a randomised placebo comparison; esketamine is a
  single-arm extension with nothing to contrast.
- Against the earlier record's 7 tabulated rows, this adds **6 new compounds** (duloxetine was already there): **13 rows
  with numbers in a table, 19 with the six digitised figures.** It does not touch the roughly ten abstract-only compounds
  of that record: none of them has a whole-scale table in the registry.
- Only **2 of the 6 new compounds are in `configs/centrally_acting_drugs.csv` by name** (bupropion, lithium).
  Brexanolone, zuranolone, edivoxetine and eszopiclone are not.
- So the route makes test 3 somewhat wider but does not change its kind: still a descriptive known-answer check on a
  dozen or so compounds, not a powered test across many. The registry is thinnest exactly where the earlier record was
  thinnest: antipsychotics on the PANSS, where it posts factor scores only.

---

## 1. How the census was done, and its limits

**1.1 The route actually taken.** The brief allowed a small driver importing the repository's request function. I
wrote one (`g1_driver.py`) and **its run was refused by the session's permission classifier before any request was
sent**; CLAUDE.md's ruling of 6 December 2026 covers "those three scripts' requests to those paths and nothing else",
and a new driver is outside its letter. I did not work around the refusal. Instead:

1. **Posted values**: `experiments/fetch_clinicaltrials_outcomes.py` itself, unmodified, run from the worktree at commit
   f79c98c4 with its cache, output and generated page all pointed into the scratch directory (`git status` stayed
   clean). The script queries per compound (`query.intr`, `AREA[HasResults]true`), so I gave it a stub table of **141
   names**: antidepressants, antipsychotics, mood stabilisers, anxiolytics, hypnotics, common adjuncts, and the sponsor
   codes met in step 2 below (`ctgov/evidence_stub/`). 233 requests to `clinicaltrials.gov/api/v2/studies`, 15:33 to
   15:40 UTC on 7 December 2026, one every 1.5 s or slower, no failed request and no 429 or 503. Cache:
   `ctgov/outcomes_cache/`, 141 files, 239 MB, 7,035 study records, **5,148 distinct trials with posted results**. Ten
   names returned no trial with results (amoxapine, basimglurant, CP-101,606, encenicline, gepirone, opipramol,
   RO4917523, tandospirone, ulotaront, zotepine).
2. **Local scan** (`g1_scan.py`, no request): an outcome is a candidate when its title names one of the six scales and
   either at least three of that scale's item names appear among its row labels or the title carries an "item" word that
   is not part of "17-item" and the like. 107 candidate outcomes in 54 trials (`ctgov/scan_candidates.csv`), each then
   read by title and sorted by hand into whole-scale, partial, and not per item. A second, wider rule (scale named only
   in the description; item-like row labels such as "P1" or "Item 3"; an item name in the title without the word "item")
   added 50 outcomes, every one a PANSS Marder factor score or a suicide-item count.
3. **Registry-wide cross-checks** through the owner's Clinical Trials connector (not limited to my 141 names; study-level
   Essie queries with `AREA[HasResults]true`):
   - title phrases such as "MADRS item", "HAM-D individual", "each item of the Hamilton" for each scale: 10 (MADRS), 9
     (HAM-D), 0 (PANSS), 2 (YMRS, HAM-A and QIDS together);
   - any title with "individual item(s)", "each item", "each question", "single item(s)", "item score(s)" or "item
     level", in a trial where a title names one of the six scales: 34 trials. Each one not already in my scan was looked
     up in the cache: eleven are Sheehan Disability Scale item outcomes, one is a HAM-D "17-item Score" total, one is a
     stimulation-device trial. **None is a new per-item trial**;
   - item names in the row labels (`AREA[OutcomeClassTitle]`) or titles ("apparent sadness", "inner tension", "insomnia
     middle", "conceptual disorganization", "blunted affect", "anxious mood" and others): 47 trials. Beyond those in my
     scan, the psychiatric ones are BPRS or SANS item tables and the rest are unrelated conditions. **No PANSS per-item
     table by this query either.**

**1.2 Limits, stated plainly.**

- The values come from trials of 141 names I chose. A compound outside that list is covered only by the three
  registry-wide connector queries, which match particular phrasings. A per-item outcome worded in none of those ways,
  for a compound outside the list, would be missed. I found no sign of one.
- Two observational entries the connector found have no intervention field for the per-compound query to match, so they
  are not in the cache and **their values were not read**: NCT05323994 (agomelatine in depression after SARS-CoV-2
  infection, HAM-D items, Servier Russia, single cohort) and NCT00320372 (a vagus-nerve-stimulation registry). Neither
  has a comparator arm.
- The script's fields carry no condition list, so population below is read from each trial's title, arm descriptions
  and analysis-population text, and for the trials the connector returned, from its condition field.
- The earlier record's "28 trials" was one query's answer. This census finds 39 trials with any per-item outcome among
  the six scales (41 with two suicide-item entries seen only in the wide scan), 21 of them whole-scale.

---

## 2. Trials that post a whole scale, item by item (21)

"Estimate posted" means the sponsor posted a between-arm difference with its interval for each item; otherwise only the
per-arm values are posted and the contrast must be derived (section 5). Arm sizes are the numbers analysed for the
outcome. All 21 are interventional; dates are when results were first posted.

### HAM-D (10 trials; 4 compounds)

| Trial | Compound and comparator | Population, duration | Items and times | Per-arm value, dispersion | Estimate posted |
|---|---|---|---|---|---|
| NCT02942004 (posted 2019-06-13) | brexanolone (SAGE-547) 60 and 90 µg/kg/h infusion vs placebo; n = 38, 41, 43 | severe postpartum depression; followed to day 30 | 17 items x 13 times (hour 2 to day 30) | LS mean change, SE | yes: 442 MMRM contrasts, LS mean difference, SE, 95% CI, p |
| NCT02942017 (2019-06-13) | brexanolone 90 µg/kg/h vs placebo; n = 51, 53 | moderate postpartum depression; as above | 17 x 13 | LS mean change, SE | yes: 221 |
| NCT02614547 (2021-09-13) | brexanolone vs placebo; n = 10, 11 | severe postpartum depression; 60 hours | 17 x 1 (hour 60) | mean change, SD | no |
| NCT03672175 (2022-11-10) | zuranolone (SAGE-217) 20 and 30 mg vs placebo; n = 152, 153, 141 | major depressive disorder, analysis set with baseline HAM-D of at least 22; to day 42 | 17 x 2 (days 15, 42) | LS mean change, SE | yes: 68 |
| NCT02978326 (2021-12-16) | zuranolone 30 mg vs placebo; n = 76, 74 | severe postpartum depression; to day 45 | 17 x 5 (days 3 to 45) | LS mean change, SE | yes: 85 |
| NCT03000530 (2020-12-02) | zuranolone vs placebo (part B); n = 45, 44; part A open label, n = 13 | moderate to severe major depressive disorder; to day 42 | 17 x 12, with baseline rows | mean change, SD | no |
| NCT00296517 (2009-07-16) | bupropion SR vs placebo; n = 165, 157 | depression "Not Responding to Selective Serotonin Re-uptake Inhibitors" (GSK); 12 weeks | 17 x 2 (weeks 8, 12, LOCF), as change and as percent change | mean change, SD | no |
| NCT00330616 (2009-03-20) | bupropion SR, **single arm**; n = 17 at week 4, 14 at week 8 | elderly patients with depression (Japan, GSK); 8 weeks | 16 or 17 x 2 | mean change, SD | none possible |
| NCT00406848 (2010-09-29) | duloxetine vs placebo; n = 201, 95 | late-life major depression; 25 weeks | 17 x 2 (weeks 13, 25), with total and six subscales | LS mean change, SE | p values only (13 analyses) |
| NCT00536471 (2009-07-17) | duloxetine vs placebo, two cohorts; n = 194, 59 and 195, 64 | major depressive disorder, energy and vitality study; 12 weeks, 9-month extension with few left (n = 9 to 33) | **HAMD-24**: one registered outcome per item, items 1 to 24 (item 7 primary, at 8 weeks) x 2 times | LS mean change, SE | p values only (4 per item) |

### MADRS (8 trials; 3 compounds)

| Trial | Compound and comparator | Population, duration | Items and times | Per-arm value, dispersion | Estimate posted |
|---|---|---|---|---|---|
| NCT01138007 (2013-05-06) | bupropion SR 150 and 300 mg vs placebo; n = 190, 188, 186 | major depressive disorder (GSK); 8 weeks | rows labelled "Item 1" to "Item 5" only (25 rows = 5 items x 5 weeks); **the posted table stops at item 5** although the title says "MADRS Individual Item Scores" | LS mean change, SE | no |
| NCT01185340 (2018-04-27) | edivoxetine (LY2216684) + SSRI vs placebo + SSRI; n = 225, 217 | major depressive disorder, partial responders to an SSRI; 8 weeks | 10 x 1 | LS mean change, SE | no |
| NCT01173601 (2018-04-17) | edivoxetine 12 and 18 mg + SSRI vs placebo + SSRI; n = 230, 230, 240 | as above; 8 weeks | 10 x 1 | LS mean change, SE | no |
| NCT01187407 (2018-04-24) | edivoxetine flexible 12 to 18 mg and fixed 6 mg + SSRI vs placebo + SSRI; n = 231, 220, 228 | as above; 8 weeks | 10 x 1 | LS mean change, SE | no |
| NCT01299272 (2018-04-17) | edivoxetine + SSRI vs placebo + SSRI after open-label stabilisation; n = 290, 292 | **randomised withdrawal**, week 44 | 10 + total | LS mean change, SE (double-blind period); mean, SD (open-label periods) | no |
| NCT01370499 (2018-10-25) | edivoxetine + SSRI, **open label**, split by prior-study arm; n = 195, 93 | 52 weeks | 10 + total | LS mean change, SE | none possible |
| NCT01155661 (2018-04-17) | edivoxetine + SSRI, **single arm**; n = 589 | 54 weeks | 10 + total | LS mean change, SE | none possible |
| NCT04829318 (2025-09-18) | esketamine nasal spray + oral antidepressant, **single arm**; n = 181 | treatment-resistant depression, long-term extension; to week 104 | 10 x 26 times | mean change, SD | none possible |

### HAM-A, YMRS, QIDS (one trial each)

| Trial | Compound and comparator | Population, duration | Items and times | Per-arm value, dispersion | Estimate posted |
|---|---|---|---|---|---|
| NCT00616655 (2015-08-21), HAM-A | eszopiclone 0.9 and 1.5 mg daily vs placebo; n = 146, 145, 149 | generalised anxiety disorder; 8 weeks | 14 x 5 (baseline, weeks 2, 4, 6, 8) | mean change, SD | no |
| NCT00931723 (2012-04-19), YMRS | lithium vs placebo, **both added to quetiapine XR**; n = 173, 176 | acute mania; 43 days | 11 items, one registered outcome each ("Each YMRS Item Score No. 1" to "No. 11") | LS mean change, SE | no |
| NCT00840034 (2018-04-24), QIDS-SR16 | edivoxetine vs placebo; n = 63, 68 | major depressive disorder, per the connector's title "Partial Responders to Selective Serotonin Reuptake Inhibitor Treatment"; 8 weeks | 9 domain rows (the scale's scoring: "Highest Score from Items 1-4", "Item 5", "Highest Score from Items 6-9", items 10 to 14, "Highest Score from Items 15-16") | LS mean change, SE | no |

**Distinct compounds with a whole-scale table: 8.** With a randomised placebo comparison: **7** (brexanolone, zuranolone,
bupropion, duloxetine, edivoxetine, eszopiclone, lithium); 17 of the 21 trials are such comparisons. Esketamine has a
single-arm table only.

**PANSS: none.** Across the 5,148 trials, the PANSS is posted as totals, subscales and Marder factor scores (for
asenapine, brexpiprazole, paliperidone, olanzapine, quetiapine, risperidone and others), never item by item, and the
registry-wide row-label query agrees. For antipsychotics this route gives five factor scores per trial at most.

---

## 3. Trials that post one to a few items (18)

These give a contrast on a single construct, not a profile.

| Trial | Compound and comparator | Item or items posted | Form |
|---|---|---|---|
| NCT00420641 | GSK372475 and paroxetine vs placebo; n = 171, 166, 156; depression, 10 weeks | HAMD-17 item 1 (depressed mood); MADRS item 2 (reported sadness); 8 visits | mean, SD; 2 estimates each |
| NCT00824291 | desvenlafaxine 50 mg vs placebo; n = 285, 142; 12 weeks | HAM-D17 work and activities item | mean, SE; 1 estimate |
| NCT00384033 | desvenlafaxine 50 and 100 mg, duloxetine 60 mg reference, placebo; n = 148, 150, 157, 160; 8 weeks | MADRS lassitude item | mean, SE; 3 estimates |
| NCT00775203 | trazodone once daily vs placebo; n = 202, 204 | HAMD-17 item 1 at each of 6 visits | mean, SD |
| NCT01118780 | duloxetine vs placebo; n = 143, 131; elderly generalised anxiety disorder, 10 weeks | HAM-A anxious mood item and tension item, with the two factor scores | LS mean, SE; 4 estimates with CI |
| NCT00105989 | duloxetine vs placebo; n = 145, 142; recurrence prevention | HAM-D subscales and the depressed mood item | LS mean, SE and mean, SD |
| NCT02191397 | bupropion XL vs escitalopram, no placebo; n = 184, 199; 8 weeks | HAMD-17 item 1, 5 visits (the other "item" outcomes are subscale sums) | LS mean; 5 estimates |
| NCT00985504 | duloxetine vs escitalopram, no placebo; n = 213, 210; residual apathy, 8 weeks | MADRS item 8 (inability to feel), with total | LS mean, SE |
| NCT01256177 | quetiapine XR vs placebo; n = 139, 140; 8 weeks | MADRS item 10 (suicidal thoughts) | LS mean, SE; 1 estimate |
| NCT00388973 | quetiapine XR vs placebo; n = 164, 171; elderly depression | MADRS item 10 | **median, full range** |
| NCT00789854 | quetiapine XR alone, added on, or lithium added on; open label; n = 225, 229, 221 | MADRS item 4 (reduced sleep) | LS mean, SE |
| NCT00672490 | quetiapine alone vs with lithium; open label; n = 187, 189; mania | YMRS item 4 | mean, SD |
| NCT01507181 | ketamine vs midazolam; n = 12, 12 | MADRS suicide item | mean, SD |
| NCT03395314 | low-dose ketamine vs midazolam; n = 10, 12; borderline personality disorder | MADRS item 10; QIDS-SR16 item 12; 7 times each | LS mean, SE |
| NCT02106325 | ketamine vs diphenhydramine; n = 11, 10; emergency department | MADRS suicide item | mean, SE |
| NCT03256162 | ketamine vs midazolam; n = 8, 8 | YMRS mood item | mean, SD |
| NCT02094898 | ketamine, single arm; n = 12 | MADRS item 10 | mean, SD |
| NCT01833897 | ketamine with D-cycloserine, single arm; n = 8 | HAM-D suicide item | mean, SD |

Seen only in the wider scan and not extracted: NCT01667926 (ketamine, "Hamilton Depression Rating Scale - Suicidal
Ideation (HDRS-SI)") and NCT00844194 (duloxetine, counts of "Suicidal Thoughts or Behaviours by HAMD-17").

Compounds that appear here and not in section 2, with a placebo or active-placebo contrast: desvenlafaxine, paroxetine,
quetiapine, trazodone, ketamine, and the unmarketed GSK372475.

---

## 4. Were the posted values really numbers per item and per arm? Sample read: 22 trials

Read in full or in part with `g1_show.py` from the cache: NCT02942004, NCT02942017, NCT02614547, NCT03672175,
NCT02978326, NCT03000530, NCT00296517, NCT00330616, NCT00406848, NCT00536471, NCT01138007, NCT01370499, NCT01185340,
NCT01155661, NCT01173601, NCT01187407, NCT01299272, NCT04829318, NCT00616655, NCT00931723, NCT00840034, NCT01118780
(22 trials; for the long tables the first rows of each outcome and its first analyses). In every one, each row is one item (or one item at one time), each arm has
a number and a dispersion, and the unit is points on the item's scale. Examples, as posted:

- **Bupropion SR, NCT00296517**, outcome "Change From Baseline in Each Item of the Hamilton Depression Scale (HAM-D 17
  Items) Score at Weeks 8 and 12", week 12, mean change (SD), placebo then bupropion: Depressed Mood -0.6 (1.17), -0.6
  (1.30); Insomnia Early -0.4 (0.85), -0.3 (0.89); Insomnia Late -0.3 (0.91), -0.4 (0.88); Genital Symptoms -0.2 (0.66),
  -0.3 (0.71); Loss of Weight by History -0.1 (0.63), 0.0 (0.64). No item separates; the values are rounded to one
  decimal on items that range over 0 to 2 or 0 to 4.
- **Brexanolone 90 µg/kg/h, NCT02942004**, hour 60, posted LS mean difference from placebo (95% CI): Insomnia Middle
  -0.40 (-0.76, -0.03); Genital Symptoms -0.33 (-0.63, -0.02); Feelings of Guilt -0.40 (-0.81, 0.01); Depressed Mood
  -0.36 (-0.83, 0.11); Retardation 0.02 (-0.23, 0.27); Insight -0.03 (-0.13, 0.08).
- **Zuranolone 30 mg, NCT03672175**, day 15, LS mean difference (95% CI): Anxiety Psychic -0.3 (-0.5, 0.0), p 0.0260;
  "Insomnia Early Hours - Morning" -0.2 (-0.4, 0.0), p 0.0178; Agitation -0.1 (-0.3, 0.0); Depressed Mood -0.1 (-0.4,
  0.2); Feelings of Guilt 0.0 (-0.2, 0.2).
- **Edivoxetine 12 mg + SSRI, NCT01173601**, week 8, LS mean change (SE), active then placebo: Reported sadness -1.21
  (0.08), -1.00 (0.08); Lassitude -1.04 (0.08), -0.89 (0.08); Inability to feel -1.05 (0.08), -0.90 (0.08); Pessimistic
  thoughts -0.77 (0.07), -0.74 (0.07); Suicidal thoughts -0.09 (0.03), -0.15 (0.03).
- **Lithium added to quetiapine XR, NCT00931723**, day 43, LS mean change (SE), lithium then placebo: item 9 -2.5
  (0.088), -2.1 (0.089); item 5 -3.1 (0.109), -2.8 (0.110); item 7 -1.5 (0.071), -1.4 (0.072). The items are numbered,
  not named, in the titles.

In these examples the profiles are not flat and differ between compounds: the largest posted differences for
brexanolone and zuranolone sit on sleep, anxiety and genital items as much as on depressed mood, and edivoxetine's on
sadness, lassitude and inability to feel, with none on suicidal thoughts. That is a reading of five examples, not an
analysis.

---

## 5. What form the numbers take, and what that does to a comparison

| Form posted | Trials (of the 21) | What a contrast needs |
|---|---|---|
| LS mean change with SE per arm, and a posted between-arm difference with SE, 95% CI and p | 4 (Sage's NCT02942004, NCT02942017, NCT03672175, NCT02978326) | nothing; 816 item contrasts as posted |
| LS mean change with SE per arm; p value only, or no analysis | 11 (both duloxetine trials, six edivoxetine MADRS trials, edivoxetine QIDS, bupropion MADRS, lithium) | difference of the two LS means; its SE approximated as sqrt(SE1^2 + SE2^2), which ignores the model's covariance between arms and is close when arms are independent groups in one model |
| Raw mean change with SD per arm, no analysis | 6 (bupropion HAM-D x 2, brexanolone NCT02614547, zuranolone NCT03000530, eszopiclone, esketamine) | difference of means; SE from SD and n per arm, sqrt(SD1^2/n1 + SD2^2/n2); a standardised difference by the pooled SD |

Points that bear on reading them:

1. **Mixed effect measures.** Model-adjusted LS means (MMRM or ANCOVA with baseline as covariate) and raw means with
   last observation carried forward are different estimands. The earlier record's rows add ANCOVA effect sizes, odds
   ratios of improvement and Cohen's d. Putting all on one footing means a standardised mean difference per item from
   per-arm mean, dispersion and n, which every one of the 17 placebo-controlled whole-scale trials supports (an SE is
   turned into an SD by multiplying by sqrt(n), again approximate for a model-based SE).
2. **The uniform-method rule of CLAUDE.md.** Comparisons hold within one scale, one kind of population and one effect
   measure. Where that leaves the new compounds: on the **HAM-D**, brexanolone, zuranolone, bupropion and duloxetine
   (4 compounds, beside the earlier record's SSRI class, duloxetine and lamotrigine rows); on the **MADRS**, edivoxetine
   and bupropion (items 1 to 5 only), beside adjunctive lumateperone and lamotrigine; on the **HAM-A**, eszopiclone
   alone; on the **YMRS**, lithium beside asenapine and olanzapine. A HAM-D sleep item and a MADRS reduced-sleep item are
   different instruments, and a cross-scale comparison is recorded as method-dependent, as the earlier record says.
3. **Populations and designs differ inside one scale.** Postpartum depression at 60 hours; major
   depression at day 15; SSRI non-responders at 12 weeks; people over 65 at 13 and 25 weeks. Two of
   the seven compounds are **add-on** contrasts (edivoxetine on an SSRI, lithium on quetiapine XR), so the contrast is
   the increment over a background treatment, not the compound's effect alone; bupropion's HAM-D trial enrolled people
   who had not responded to an SSRI, and the brexanolone models carry baseline antidepressant use as a covariate. NCT01299272 is a randomised withdrawal: its contrast measures
   return of symptoms, not relief, and should not be pooled with the acute trials.
4. **Dose arms.** Six trials post two active doses; a profile per compound needs a rule for which arm is taken.
5. **Rounding and floors.** GSK and Sage post one decimal on items that range 0 to 2; a difference of 0.1 is at the
   rounding step. Items rated low at baseline (suicide, insight, weight) show little change in every arm.
6. **Multiplicity.** NCT02942004 alone posts 442 item contrasts without adjustment; these are descriptive.
7. **Incomplete posting.** NCT01138007 posts five of ten MADRS items. NCT00330616 has 16 rows at week 4 and 17 at week
   8. NCT00536471's 9-month rows rest on 9 to 33 people per arm.
8. **Net effect.** As the earlier record noted for sleep, appetite and sexual items, an item's placebo contrast is the
   net of relief and adverse effect on that item.

---

## 6. Status of the source: unreviewed sponsor entries

- Posted results are entered by the sponsor. The registry's staff check entries for form before posting; that is not
  peer review, and nothing in a record says an independent party verified the numbers. **Under CLAUDE.md's rule "A paper
  with no peer review is excluded", read literally about papers, it is not settled whether a registry results table
  counts as such a work.** The project already uses the same module of the same records as grade-C evidence (decision
  9.60), which suggests the owner treats it as data and not as a paper, but for test 3 these tables would carry a
  known-answer claim, so I flag it rather than assume.
- **Second sources were not read in this pass.** Most of the 17 controlled trials have journal reports (the brexanolone
  and zuranolone phase 3 trials, the edivoxetine adjunct trials, the duloxetine late-life trial, the lithium add-on
  trial), and those would confirm the totals and designs; whether any prints the per-item table is unknown, and my
  expectation that few do is an expectation, not a finding. Under "Manual curation takes more than one source where
  possible", each row used in test 3 should be matched to its publication and say whether the item values rest on the
  registry alone.
- **Licence.** `docs/data_sources.md` (row "ClinicalTrials.gov API v2, the OutcomeMeasuresModule") records the terms as
  those of the adverse-event row above it, a U.S. Government work per the NLM web policies page. I did not re-read the
  policy page in this pass.
- **Access.** `/api/` is disallowed by the site's robots file for every reader; the requests here were the sanctioned
  script's own, under the owner's ruling of 6 December 2026.

---

## 7. How many compounds test 3 can have from public data

Counting comparator rows as the earlier record did (a pooled class is one row):

| Tier | Earlier record | With this route | What was added |
|---|---|---|---|
| Numbers in a table, public, read | 7 | **13** | brexanolone, zuranolone, bupropion, edivoxetine, eszopiclone, lithium (add-on). Duloxetine gains two independent trials but is not a new row. |
| Plus figures to digitise | 13 | **19** | the same six; the registry does not replace any digitising (its esketamine table is single-arm, and it has no whole-scale table for mirtazapine, vilazodone, levomilnacipran, cariprazine or ketamine) |
| Plus abstract-only papers, if their full texts deliver | 20 to 25 | **about 19 to 29** | none of the roughly ten abstract-only compounds (aripiprazole, cariprazine, quetiapine, brexpiprazole, vortioxetine, desvenlafaxine, selegiline, fluoxetine and tricyclics, lurasidone, iloperidone, venlafaxine, pregabalin) has a whole-scale table in the registry. The earlier "20 to 25" already counted on the registry for part of its range, so the top moves less than six. |

**Restricted to names in `configs/centrally_acting_drugs.csv`** (a match of the lower-cased name against the `drug`
column and nothing more; the `verdict` column is quoted as read, and presence in the trained graph was not checked):

- New whole-scale rows that match: **bupropion** ("admitted") and **lithium** ("target only, no measured Kp,uu,brain";
  `already_admitted` False). That is 2 of the 6.
- New whole-scale rows that do not match: brexanolone, zuranolone, edivoxetine, eszopiclone. The list does hold
  "zopiclone", the racemate of which eszopiclone is one enantiomer; whether that counts is not mine to decide.
- Esketamine matches ("target only, no measured Kp,uu,brain") but has no contrast here.
- Single-item contrasts for names that match: desvenlafaxine, paroxetine (both "no brain-expressed target"),
  quetiapine, trazodone (both "admitted"), ketamine ("target only, no measured Kp,uu,brain"); escitalopram, an active
  comparator in two trials, is absent from the list, as the earlier record found.

So for compounds the project can actually score, the registry lifts the tabulated set by two profiles and five
single-item checks.

**What this means for the owner's worry.** The registry does not supply the data for a powered test of treatment
differentiation across many compounds, and nothing public does. What exists publicly is enough for the check test 3 was
scoped as on 5 December: sign and ordering of item effects within a scale for about a dozen compounds or classes, a few
head-to-head differences, and one published null. The new rows help that check in two specific ways: they add
compounds of other classes than the earlier set's (two neuroactive steroids, a noradrenaline reuptake inhibitor,
bupropion, a hypnotic, lithium; the class names are general pharmacology, not something read in this pass), which a
differentiation claim needs more than a larger count of serotonergic rows; and four trials come with per-item intervals already posted. They do not help with
antipsychotics, where the registry stops at factor scores, and a direct test in patients still rests on the
participant-level routes in section 8 of the earlier record and on decision 9.131's blocked NIMH access.

---

## 8. Not done, and open points for the owner

1. The driver was refused and not run; the census therefore rests on 141 chosen names plus three registry-wide
   connector queries, not on a registry-wide read of outcome titles (section 1.2).
2. Two observational entries were not read (NCT05323994, NCT00320372).
3. No journal report was matched to any trial; no second source for any per-item value (section 6).
4. Whether a registry results table falls under the no-peer-review rule for test 3 is a question for the owner.
5. No contrast was computed beyond the examples in section 4; `ctgov/item_values.csv` and `ctgov/item_analyses.csv`
   hold the posted values as posted, unharmonised. Item labels differ between sponsors and would need a crosswalk to
   the constructs of the earlier record's section 7.
6. Whether brexanolone, zuranolone, edivoxetine and eszopiclone could be scored at all (they are outside the compound
   list by name) was not examined.

## Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`:

- `G1_posted_item_results.md` (this report), `G1_posted_item_results.progress.md` (log)
- `ctgov/outcomes_cache/` (141 per-compound files written by the repository's script, each with its request addresses and time)
- `ctgov/evidence_stub/evidence_reports.parquet` (the 141 names), `ctgov/fetch_run.log`, `ctgov/script_output/` (the script's own by-products, unused)
- `ctgov/scan_candidates.csv` (107 candidate outcomes), `ctgov/item_values.csv` (3,462 values, 39 trials), `ctgov/item_analyses.csv` (966 posted analyses)
- `g1_scan.py`, `g1_show.py`, `g1_extract.py` (read the cache only); `g1_driver.py` (refused, never run)
