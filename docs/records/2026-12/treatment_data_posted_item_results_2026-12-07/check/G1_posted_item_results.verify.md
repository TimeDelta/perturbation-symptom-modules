# Verification of pass G1 (ClinicalTrials.gov posted per-item results), 7 December 2026

An adversarial check on Fable (Fable 5.2, no fallback) of `G1_posted_item_results.md`. Progress log:
`G1_posted_item_results.verify.progress.md`. Working files: `verify_G1/`. Nothing in the repository was edited
(`git status` clean after the re-fetch). No graph is involved; this checks a data source.

## Verdict

**G1's census holds, with one factual error and one omission that changes how its headline should be read.**

- The counts, arm sizes, dates, forms and quoted values are right, and a fresh fetch through the sanctioned script
  returned the same records.
- **Error:** NCT01138007 (bupropion SR, MADRS) does not post "Item 1" to "Item 5". It posts items 1, 2, 6, 7 and 8, a
  subset the sponsor chose. It is a partial table, so the whole-scale count is **20 trials, not 21** (MADRS 7, not 8),
  and the partial count 19, not 18. The 8 compounds are unchanged, because bupropion keeps its HAM-D table.
- **Omission:** G1 counts six new compound rows without saying which trials showed an effect. Three of the six
  (bupropion, edivoxetine, eszopiclone) rest only on trials in which the compound did not separate from placebo on the
  scale total. For a check of a *relief* profile these are null results, not known answers. New rows from trials that
  did separate: **brexanolone, zuranolone, lithium (add-on)**. Of those, only lithium is in
  `configs/centrally_acting_drugs.csv`, with `already_admitted` False.
- So "7 to 13 rows" is arithmetically right and too generous as a statement of usable known answers. G1's overall
  conclusion (wider, same kind; nothing for antipsychotics; not a powered test) stands and is if anything understated.

## 1. What was rechecked and how

| Check | Method | Result |
|---|---|---|
| Cache size | recount of `ctgov/outcomes_cache/` (`verify_G1/v1_counts.py`) | 141 files, 7,035 records, 5,148 distinct trials, all with results; 10 empty names; 233 requests, 15:33:20 to 15:40:33 UTC. All as G1 says |
| Extraction | recount of the three CSVs | 3,462 values in 39 trials (21 + 18 by G1's sorting); 966 analyses; 107 candidates in 54 trials; 816 posted contrasts in the four Sage trials (442 + 221 + 68 + 85). All match |
| **Re-read through the allowed route** | `experiments/fetch_clinicaltrials_outcomes.py`, unmodified, 4 names (SAGE-547, SAGE-217, LY2216684, eszopiclone), 4 requests at 15:58 UTC, 2 s apart, no failure; cache `verify_G1/refetch_cache/` | the four files' study records are identical to G1's cache; **14 census trials re-read** (NCT00616655, NCT00840034, NCT01155661, NCT01173601, NCT01185340, NCT01187407, NCT01299272, NCT01370499, NCT02614547, NCT02942004, NCT02942017, NCT02978326, NCT03000530, NCT03672175); 2,425 of 2,425 of their values in `item_values.csv` found unchanged (`verify_G1/v4_compare.py`) |
| Section 2 and 3 tables | every row against the cache (`verify_G1/v3_table.out`) | arm sizes, posting dates, items x times, parameter and dispersion, analysis counts match, except NCT01138007 (below) |
| Section 4 examples | each number against `item_values.csv` / `item_analyses.csv` | all five examples match to the digit |
| Form counts (section 5) | recount | 4 / 11 / 6, 17 controlled of 21, six trials with two active doses: match |
| Missed trials inside the cache | an independent, wider rule (`verify_G1/v2_scan.py`: scale in title or description; three item names or numbered labels among rows; or four item names across a trial's outcome titles) | 86 further trials hit; on reading, all are totals, "17-item" wordings or Marder factors. **No whole-scale table missed in the cache.** One further partial entry: NCT02013622 (brexpiprazole, single arm, one summed score of four PANSS negative items; not a per-item table) |
| Missed trials outside the 141 names | Clinical Trials connector, `AREA[HasResults]true`, item names in outcome, class and category titles, per scale | PANSS phrases 0; PANSS item names 7 (the BPRS/SANS trials G1 names, plus NCT02013622); HAM-D item names 62; MADRS item names 10; YMRS/HAM-A/QIDS 10; scale-plus-"item" phrasings 21. **No per-item trial that G1 lacks.** The psychiatric extras are HAM-A psychic/somatic factor scores (AZD7325: NCT00808249, NCT00807937; AZD2327: NCT00759395; quetiapine XR: NCT00389064, NCT00534599) and one Parkinson's trial (NCT00141518) |
| Compound list match | exact lower-case match on `drug` | every match and verdict G1 gives is right |
| Earlier record's tiers | read sections 0 and 8 of `docs/records/2026-12/item_level_trial_effects_2026-12-05.md` | 7, 13, "perhaps 20 to 25" as G1 states; none of G1's six is in the earlier 7; 7 + 6 = 13 and 13 + 6 = 19 |
| Repository claims | `docs/data_sources.md` row 44; `mechanistic_pathway_learning/evidence/clinical_trial_outcomes.py` line 26 | "grade C: a soft prior, never a label" confirmed; licence row as described |
| Quotations of CLAUDE.md | compared | "those three scripts' requests to those paths and nothing else" and "A paper with no peer review is excluded" are word for word |

One connector query was discarded: an unquoted "lassitude" was expanded to synonyms and returned 395 unrelated trials.

## 2. Corrections

1. **NCT01138007 is a five-item subset, not a truncated table.** Row labels in the cache: "Item 1", "Item 2",
   "Item 6", "Item 7", "Item 8", each at weeks 1, 2, 4, 6, 8. The outcome description, as posted: "Scores for MADRS
   items 1, 2, 6, 7, and 8 were evaluated for this endpoint." (apparent sadness, reported sadness, concentration
   difficulties, lassitude, inability to feel). G1 is wrong in three places: the section 2 row ("rows labelled 'Item
   1' to 'Item 5' only ... the posted table stops at item 5"), section 5 point 2 ("bupropion (items 1 to 5 only)") and
   point 7 ("posts five of ten MADRS items", true in count but it is by design, not incomplete posting).
   Consequences: whole-scale trials 20 (HAM-D 10, MADRS 7, HAM-A 1, YMRS 1, QIDS 1, PANSS 0); partial 19; MADRS
   whole-scale compounds are edivoxetine and esketamine only; the lead bullet's "HAM-D 10, MADRS 8" and the section
   heading "MADRS (8 trials; 3 compounds)" change accordingly. Controlled whole-scale trials: 16 of 20.
2. **"Values read for 22 trials" (report) against "19 trials" (its log).** The log was not updated; the report's list
   has 22 names. Not material.
3. **`g1_driver.py` is listed under Files but is not on disk.** The refusal it describes cannot be checked from the
   files.
4. **Section 7, "for compounds the project can actually score".** G1 itself says presence in the trained graph was
   not checked, and lithium's row reads `already_admitted` False. "Can actually score" should read "are in the
   compound list by name".
5. **Duloxetine's verdict in the compound list is "no brain-expressed target"** (`already_admitted` True). G1 quotes
   that verdict for paroxetine and desvenlafaxine but not for duloxetine, the one compound with whole-scale tables in
   both the earlier record and the registry.
6. **NCT00840034 (QIDS) is an add-on trial** (brief title "A Study of Adjunctive Treatment to Antidepressant
   Therapy"); G1's row says "edivoxetine vs placebo". Section 5 does say edivoxetine is add-on, so this is a table
   wording fix.
7. Sponsor names: the brexanolone records now show Supernus Pharmaceuticals and the zuranolone records Biogen as
   sponsor (connector); "Sage's" is the historical sponsor.

## 3. What G1 missed

**3.1 Whether each trial showed an effect at all.** Read from the posted primary outcomes in G1's own cache, and for
edivoxetine and one zuranolone trial from the PubMed abstracts of their journal reports (abstracts only; saved in
`verify_G1/pubmed_second_sources.json`):

| New row | Trials | Separation from placebo on the scale total |
|---|---|---|
| brexanolone | NCT02942004, NCT02942017, NCT02614547 | yes: posted p 0.0013 and 0.0252; 0.0160; 0.008 |
| zuranolone | NCT02978326 (postpartum), NCT03000530 part B, NCT03672175 | yes, yes, **no**: posted p 0.0028; < 0.0001; and for NCT03672175 the journal report (PMID 36811520, 10.4088/JCP.22m14445): "MOUNTAIN did not meet its primary endpoint." |
| lithium, added to quetiapine XR | NCT00931723 | YMRS total LS mean change -22.8 against -20.1; no analysis posted for it; the publication was not read |
| bupropion SR | NCT00296517; NCT01138007 | **no**: HAM-D total change -5.1 placebo, -4.9 bupropion, posted p 0.805; MADRS total -13.9 placebo, -14.4 (150 mg, p 0.853), -12.9 (300 mg) |
| edivoxetine + SSRI | NCT01173601, NCT01187407, NCT01185340; NCT00840034; NCT01299272 | **no, in every trial**: PMID 27035159 (10.4088/JCP.14m09619): "Each trial failed to meet the primary and most of the secondary objectives."; PMID 24995890 (10.1016/j.jad.2014.06.006): "the treatment groups did not differ significantly on the primary outcome"; PMID 25894953 (10.1185/03007995.2015.1037732): "Edivoxetine failed to demonstrate superiority vs placebo" |
| eszopiclone, in generalised anxiety | NCT00616655 | **no**: HAM-A total change -10.0 placebo, -9.3 and -9.5 on the two doses; no analysis posted |

Also: duloxetine's NCT00406848 missed its registered primary outcome (Maier subscale at week 13, posted p 0.397).

What follows from it:

- A trial with no effect on the total gives a per-item table of noise around zero. G1's own bupropion example says
  "No item separates", but section 7 still counts bupropion as a tabulated profile. Its reading of edivoxetine's
  profile ("on sadness, lassitude and inability to feel") is over-read: the largest of those differences is -0.21 with
  an SE near 0.11, in a trial that failed.
- These rows are still usable, as **nulls**: test 3 can ask that the derived profile not predict an item effect the
  trial did not show. But bupropion is an awkward null, since it is an established antidepressant and the method will
  presumably derive relief for it; the trials here are two Japanese registration trials that failed.
- New rows with a demonstrated effect to profile: three (brexanolone, zuranolone, lithium add-on), two of them outside
  the compound list by name. For compounds in the list, the registry adds one profile with an effect (lithium, add-on,
  not yet admitted) and one null (bupropion).
- The eszopiclone row is also off its indication (a hypnotic tried in anxiety), so it says little about the
  compound's known effects.

**3.2 Second sources exist and are easy to name.** G1 says no journal report was matched. The PubMed connector returns
them in two searches: the three edivoxetine fixed and flexible-dose trials (PMID 27035159), the phase 2 add-on trial
(24995890), the withdrawal trial (25894953), the 54-week open-label trial (25815754, 10.1097/JCP.0000000000000302), a
pooled symptom-cluster analysis of the edivoxetine trials (27685842, 10.4088/JCP.15m09972), and the zuranolone trials
(36811520; 34190962, 10.1001/jamapsychiatry.2021.1559; 37491938; 37132201). Whether any prints the item table was not
checked here either; only abstracts were read. The totals in the abstracts agree with the registry's design and arm
sizes for the three edivoxetine trials (for example 231, 230 and 240 randomised in study 1 against 230, 230, 240
analysed in NCT01173601).

**3.3 The 141 names are a real limit, softened by the registry-wide queries.** Whole classes are absent from the list
(orexin antagonists other than seltorexant, most benzodiazepine-site hypnotics, several discontinued sponsor codes
such as AZD7325). My six registry-wide queries by item name found no per-item trial for any of them, which supports
G1's "no sign of one", but these queries match titles and row labels in English item wording only; rows labelled
"Item 3" under an outcome that names the scale only in its description would be missed outside the cache.

**3.4 Other scales.** The brief named six scales and G1 kept to them. It notes in passing that the registry holds
BPRS and SANS item tables (NCT01354353, NCT00349973, NCT01284959 and three University of Maryland trials). Those are
the only per-item psychosis tables found; none is a placebo comparison of a marketed antipsychotic in patients (one
is in healthy volunteers, one compares dipyridamole with olanzapine in 29 people). They do not rescue the PANSS gap,
but the report should say that the gap was checked on those scales too.

**3.5 Time points.** Section 5 lists populations and durations but not that the endpoints range from 60 hours
(brexanolone) to 25 weeks (duloxetine). Under the uniform-method rule this is a second axis beside scale and effect
measure; it leaves very few like-for-like pairs.

## 4. Do the conclusions follow?

| G1's conclusion | Follows? |
|---|---|
| 21 whole-scale trials, 8 compounds, PANSS none | 20 after the NCT01138007 correction; 8 compounds and PANSS none hold, and the PANSS null was confirmed registry-wide by two further queries |
| Values are numbers per item and per arm with a dispersion | yes; confirmed on 14 trials by re-fetch and on all 39 from the cache |
| 7 to 13 tabulated rows, 13 to 19 with figures | the arithmetic holds; as "known answers" it overstates, since three of the six new rows are trials without an effect (section 3.1) |
| "about 19 to 29" with abstract-only papers | holds as a range; the lower end should be read with the same caveat |
| 2 of 6 new names are in the compound list | yes |
| "the registry lifts the tabulated set by two profiles and five single-item checks" | two rows, of which one is a null (bupropion) and one an add-on contrast for a compound not yet admitted (lithium) |
| The new rows add other classes, which a differentiation claim needs | weakened: the noradrenaline reuptake inhibitor and the hypnotic are failed trials, and bupropion's are too; the class diversity with a real effect is the two neuroactive steroids and lithium |
| Not a powered test; antipsychotics not helped; participant-level routes still needed | yes, and more firmly than G1 puts it |
| Whether registry tables fall under the no-peer-review rule is the owner's question | properly flagged, not assumed |

**For the owner's worry, in one line:** the public registry adds per-item numbers for eight compounds, but only three
new ones come from trials that worked, and one of those three is in the compound list; test 3 from public data stays a
small descriptive check, and this route does not change that.

## Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`:
`G1_posted_item_results.verify.md` (this file), `G1_posted_item_results.verify.progress.md`, and in `verify_G1/`:
`v1_counts.py`, `v2_scan.py` with `v2_scan.out`, `v3_table.py` with `v3_table.out`, `v4_compare.py`, `stub/`,
`refetch_cache/` (four files written by the repository's script), `refetch_out/` (the script's by-products, unused),
`connector_madrs_itemnames.json` (the discarded query), `pubmed_second_sources.json`.
