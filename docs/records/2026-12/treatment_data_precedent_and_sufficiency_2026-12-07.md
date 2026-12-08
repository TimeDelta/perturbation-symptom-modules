# Precedent and sufficiency for the treatment-differentiation case of decision 9.162 (pass G3, 7 December 2026; checked, and the check rechecked on Fable, 8 December 2026; corrected after an independent check of this record, 8 December 2026)

**Status.** A research record, unregistered; the session that asked for it registers it after an independent check. It
holds pass G3's report with every correction of its checks applied in place and marked, the items the checks found
missing added and marked, and a table of where each is applied (section 0.2). It proposes and does not rule: the grades
of section 4, the options of section 5 and the questions of section 11 are the owner's.

**Which model wrote what.**

| Part | Model | When | Where it is |
|---|---|---|---|
| Pass G3 (sections 1 to 6 as first written) | Fable 5.2 (`claude-fable-5-2`), no fallback | 7 December 2026, finished 15:54 UTC | scratch `treatment_data_1207/G3_precedent_and_sufficiency.md`; copy in this record's folder |
| Its first check, steps 1 to 6 (arithmetic, the harness run, the 5 December records, all 23 quotations, rows 9.131, 9.162, 9.165) | Fable 5.2 | 7 December 2026; stopped at step 7 by the usage limit | log copied into this record's `.progress.md` |
| The rest of the check: precedent, counts, conclusions, and a critic of the three | **Opus 5.5, under the owner's waiver** ("finish the G3 check yourself", 7 December 2026) | 7 December 2026 | four reports, copied into this record's folder with their own flag line |
| The recheck of that Opus part, and step 7 finished | Fable 5.2, no fallback | 8 December 2026 | `treatment_data_g3_check_recheck_2026-12-08.md` |
| This record | Fable 5.2, no fallback | 8 December 2026 | here |
| The independent check of this record (verdict: fix; four blocking findings, six minor) | Fable 5.2, no fallback | 8 December 2026 | `treatment_data_precedent_and_sufficiency_2026-12-07.check.md` |
| The corrections after that check (section 0.5) | Fable 5.2, no fallback | 8 December 2026 | here, each marked |

**Every statement that came from the Opus check is flagged where it is recorded**: each correction in section 0.2 names
who found it and what the Fable recheck found, and sections 7 and 8, which hold what the Opus check added, give the
recheck's verdict beside each item. CLAUDE.md ("Models") leaves open whether a waived pass needs a Fable recheck before
it is relied on; the recheck was done, and the question is put to the owner all the same (section 11, question 1).

**No graph.** No number in this record was measured on any graph, release, build or model. The counts of section 3 and
section 8 are of the 5 December 2026 input files (the guideline CSV at commit `0d9e8533`, which is not on
`origin/main`; the item values G1 saved from the registry), of `configs/centrally_acting_drugs.csv` at `origin/main`
`5a6cd996`, and of binomial and permutation arithmetic; section 8.3's power figures come from synthetic profiles with
assumed parameters. Nothing here says how the model will score. The figures quoted for test 1 are from planted worlds
(seeds 0 to 9, read 5 December 2026), not from the project's graph.

**Repository state read.** The pass read worktree `land-1204` at `f79c98c4`, the test 2 record and CSV at `0d9e8533`
and the harness at `8834e2c1`; the Opus check read `2d8cb701`; the recheck read `origin/main` at `5a6cd996`, where the
three harness files are byte-identical to `8834e2c1`, rows 9.131 and 9.165 are unchanged, and row 9.162's status cell
has changed (the 7 December changes to test 1 are now recorded as built, commit `17a27242`).

**How to read the marks.** **[corrected, G3-n]** marks text changed by correction n of section 0.2; the pass's own
wording is in that table. **[added ...]** marks text the pass did not have. Sections 7 to 11 are all additions.
**[corrected after the check, C-n]** marks text changed after the independent check of this record, by correction n of
section 0.5; what the text said before is given in the mark or in that table.
"Compound", "medication" and "treatment" are used throughout; file names keep their own words.

The owner (7 December 2026): "i'm just worried i don't have the data needed for the treatment differentiation case".

According to PubMed: every literature record below was read through the PubMed connector, on 7 December 2026 by the
pass and its checks and again on 8 December 2026 by the recheck, as an abstract unless a row says otherwise, and each is
given with its DOI where PubMed holds one.

## 0. Summary of the record

### 0.1 The answer as it stands after the checks

1. **For reporting tests 2 and 3 descriptively, the data in hand are enough. For a confirmatory claim that the nosology
   differentiates treatment, they are not, and no test in hand or proposed carries that weight.** The pass said the
   worry was "half right"; the checks leave its direction standing and weaken it in three places (test 1, test 2 under
   the default, option F).
2. **Test 1** is the narrow statement the owner ruled on 7 December 2026 and is not confirmatory; a module-free reading
   does at least as well as grown modules on the planted worlds.
3. **Test 2** holds one informative known answer under the harness's proposed default. Reading a guideline's silence as
   "not preferred" gives 90 informative contrasts on 7 presentation pairs, nearly all resting on that reading.
4. **Test 3** holds 5 or 6 single compounds in the compound list from trials with an effect (two of them add-on
   contrasts), about 4 to 5 distinguishable profiles. The registry adds one (lithium, an add-on).
5. **A claim about patients** needs participant-level data. On the published analyses of STAR\*D and CATIE, a null for
   differentiation is the likelier result.
6. **Precedent:** the field tested subtypes within one population on participant-level data; two meta-analyses compared
   subgroups across published trials; one study validated a mechanism-derived grouping of compounds against aggregate
   data, on an outcome that is mostly adverse effects.
7. **Huhn et al. 2019** is CC BY 4.0 (verified), covers 21, 21 and 28 compounds by domain, not 32, and is probably the
   source of that one precedent's efficacy values.

### 0.2 The corrections and where each is applied

"Found by": F = the Fable check's steps 1 to 6; P, C, K = the Opus precedent, counts and conclusions checks (numbers as
in `treatment_data_g3_check_recheck_2026-12-08.md`); X = the Opus critic; R = the Fable recheck. "Recheck" is the
Fable recheck's verdict on the Opus correction: holds, holds with a change (the change is what is applied), or does not
hold. A correction found on Fable alone has "Fable" there.

| | The pass's wording | Corrected to | Found by | Recheck | Applied in |
|---|---|---|---|---|---|
| G3-1 | the claim "has always been tested on participant-level randomised data" | for a subtype defined within one population; two meta-analyses compared subgroups across published trials | P1, X | holds with a change (two works, not five) | 1 point 1 |
| G3-2 | "Every one that tested subtypes [...] used participant-level data [...] (one meta-analysis apart [...])" | every within-trial test did; several meta-analyses within one enrolled presentation, two across subgroups; one grouping of compounds validated on aggregate data | P2, X, R | does not hold as the Opus check worded it ("at least five"; Lange-Asschenfeldt as "a second"); applied as the critic and the recheck read it | 1 point 2; 2.4 point 1; 7.1 |
| G3-3 | a mechanism-derived classification validated against aggregate data "was not searched for systematically and none was met" | McCutcheon et al. 2023, with its limits | P3, X | holds | 2.3; 2.4 point 1; 7.2 |
| G3-4 | "The clinical-subtype tests are mostly null" | true of clinical subtypes between modern antidepressants; one replicated exception; biology-based moderators mostly reported positive, single-sample | P4, X | holds with a change (Henkel's "insufficient"; the panic moderator did not replicate) | 1 point 2; 2.4 point 3; 7.3 |
| G3-5 | "The positive ones are one or two trials and two or three compounds each"; "100 to 250 patients per contrast" | add the Papakostas pool and the atypical depression series | P5, X, R | holds with a change (no interaction test; 153 analysed of a parent study of 598) | 1 point 2; 2.4 point 2 |
| G3-6 | "the best-known biology-based one did not replicate" | which part replicated and which did not; Wu 2020 | P6, X | holds with a change (Wu's signature reflected general responsivity outside EMBARC) | 1 point 2; 2.4 point 4 |
| G3-7 | CATIE analyses and Wu 2020 "not found" | found and read | P7 | holds | 2.3; 6 first bullet (by C-4) |
| G3-8 | a direct test "is as likely to be null as positive" | a null is the more likely result on STAR\*D and CATIE | P8, R | holds with a change (Jakubovski's abstract reports no interaction test) | 1 point 2; 4 last row; 7.4 |
| G3-9 | test 2's effective known answers "between 4 and 9"; "7 to 9" | 1 under the default (olanzapine against quetiapine); 90 informative on 7 pairs otherwise | C1, K5, X, R | holds with a change (the counts check misnamed the contrast) | 1 point 3; 3.2; 4 (its table, and the second observation on 9.162's wording by C-4); 5 B; 8.1 |
| G3-10 | effective k of the 102 contrasts "9 at rho = 1, 17 at rho = 0.5 and 25 at rho = 0.3" | 4.0 / 6.7 / 9.1 on the 90 informative; between 6 and 27 independent by assumption | C2, C3, X | holds with a change ("at most 6" is not a bound) | 3.2; 8.1 |
| G3-11 | "1,152 scorings of one input" | the product; the harness reports 13 and 10 | C4 | holds | 3.1 |
| G3-12 | "HDRS-17, 13 mapped items" | 12 | F step 3, C5, K9 | Fable | 3.3 |
| G3-13 | with 4 profiles "only if all 4 are matched exactly (p = 1/24)"; the fixed-point table as the test | the table is a proxy; the harness permutes compounds and scores a mean correlation | C6, X | holds | 1 point 5; 3.3 (and its item 3 and "Reading the three sizes", 7 rows, by C-4); 8.3 |
| G3-14 | "13 rows" with G1's registry rows, unverified | 11 single and 2 pooled; 7 in the list; 5 from trials that separated (6 with lamotrigine); two are add-ons | G1's Fable check, C7, K6, P11, X | holds with a change (add-ons; "scorable" not shown) | 1 point 5; 3.3; 4; 8.2 |
| G3-15 | test 1 "Confirmatory **for the method**" for "The method recovers classes [...]" | the owner's narrow statement; not confirmatory | K1, X | holds with a change (the changes are now built) | 1 point 6; 4 |
| G3-16 | test 1's obstacle: "Nothing in data" | the module-free control does at least as well | K2, X | holds with a change (quoted with the reading's own limits; the dose fix is built) | 4 |
| G3-17 | option A: "The confirmatory weight then rests on test 1 for the method" | no test carries confirmatory weight for the treatment claim | K3, X | holds with a change (the pass had already worded the treatment claim as consistency) | 5 A |
| G3-18 | Huhn 2019: "for each of 32 antipsychotics"; "Read here as an abstract only" | 21, 21 and 28 by domain; the body read | P9, K7 | holds | 1 point 7; 2.3 table; 5 D |
| G3-19 | option C names one question with the owner | two: digitised figures, and registry tables under the peer-review rule | K8 | holds | 5 C |
| G3-20 | option D: "significant at 0.31"; licence to be read | 0.37 at 21 and 0.32 at 28; 23 of 32 listed under the paper's spelling and a 24th as "thiothixene", each with an admitted row **[corrected after the check, C-1; this cell had "23 of 32 listed, 22 admitted"]**; licence CC BY 4.0 | P10, K7, X, R | holds with a change (the "1/6" argument falls; the licence is verified). **[corrected after the check, C-1]** The recheck's "fluphenazine not admitted", which this cell carried, was wrong: the list holds two fluphenazine rows, one admitted | 5 D; 10 |
| G3-21 | Chekroud 2017's "Individual patient data from 9 clinical trials [...]" given as from the abstract | it is in the Key Points block | F step 5 | Fable | 2.1 table |
| G3-22 | Krause 2018: two quotations closing a parenthesis early | intervals marked as elided | F step 5 | Fable | 2.1 table |
| G3-23 | Huhn 2019: elisions that altered punctuation | quoted in full | F step 5 | Fable | 2.3 table |
| G3-24 | rows 2, 9 and 13 "tie by construction" | true of the record's table; the CSV differs for row 2 | F step 4 (a), (b) | Fable | 3.2 |
| G3-25 | "13 scorable", "7 two-source" | counts of the table, not of the CSV the harness reads | F step 4 (e) | Fable | 3.2 |
| G3-26 | the contrast count "should be confirmed by running the harness itself" | confirmed, three times | F step 2 | Fable | 3.2; 6 |
| G3-27 | option E without its conditions | the conditions, from the G2 record | K (its section 3), X | holds; the NIH notice is a question, not a finding | 5 E |
| G3-28 | option F: the fallback of 9.131 "in reserve" | not available: the owner set it aside on 23 November 2026 | F step 6, K4 | holds | 5 F |

### 0.3 What the checks found missing and where it is added

| Missing from the pass | Found by | Recheck | Added in |
|---|---|---|---|
| 39 works: the atypical depression series, the bupropion and SSRI pools, GENDEP's subtype papers, CATIE's moderators, the EMBARC, CO-MED and iSPOT-D biology moderators, McCutcheon 2023, two network meta-analyses, four item-level sources | P (its section 7), C, F step 7 | all read on Fable on 8 December 2026 | 7 |
| Power is not monotone in k | F step 1 | Fable | 3.1 |
| The default leaves one known answer; nine contrasts cancel; nearly everything else rests on silence | F steps 2 and 4, C, X | holds | 3.2; 8.1 |
| The construct-level correlation of the SSRI and duloxetine profiles (0.88), and 0.94 over the mapped items | F step 3, C | Fable; reproduces | 3.3 |
| Single-trial item profiles barely reproduce | C | holds as a caution | 8.2 |
| The power of the harness's real statistic | C | a property of a simulation; not shown for the data | 8.3 |
| Which test 3 compounds are in the compound list; add-on rows; the `compound_id` file | G1's Fable check, C, X | holds | 8.2 |
| The conditions of the participant-level route | K | holds as a relay of the G2 record | 5 E |
| The licence of Huhn 2019 | R (and the Fable record of 4 December 2026) | verified | 10 |

### 0.4 What rests on what

| Section | Rests on |
|---|---|
| 1, 2.1 to 2.3 (the 23 works), 3.1, the 2 / 102 counts and table of 3.2, the fixed-point arithmetic of 3.3 | the pass (Fable), confirmed by the Fable check's steps 1 to 5 |
| The corrections marked G3-12 and G3-21 to G3-26, and G3-28's finding | the Fable check's steps 3 to 6 |
| Every other correction, and sections 7 and 8 | the Opus check, each item with the Fable recheck's verdict beside it; where the recheck changed an Opus statement, the changed form is what is written |
| 9 to 11 | this record (Fable) |

### 0.5 Corrections after the independent check of this record (8 December 2026)

The check (`treatment_data_precedent_and_sufficiency_2026-12-07.check.md`, Fable) made ten findings. Each was checked
again against its source before anything was changed. Nine are real and are corrected below; one (its finding 10) is
shown wrong at two of its three values and is answered in the check report. None changes the answer of section 0.1.

| | What the record said | Corrected to | Check finding | Checked against | Applied in |
|---|---|---|---|---|---|
| C-1 | Of Huhn's 32 compounds the compound list holds 23, "22 of them admitted (fluphenazine `already_admitted` False)", sent to the owner as a difference from the 7 December page | `configs/centrally_acting_drugs.csv` at `origin/main` `5a6cd996` holds two fluphenazine rows: `CID100003372`, `already_admitted` True, "admitted", and `CID100003388`, False, "target only, no measured Kp,uu,brain"; a lookup keeping one row per name returned the second. Thiotixene is listed as "thiothixene" (`CID100005454`, admitted). So 23 are listed under the paper's spelling, 24 by compound, each with a row `already_admitted` True (verdicts of those rows: 15 "admitted", 8 "target only, no measured Kp,uu,brain", 1 "below the Kp,uu,brain threshold"). Absent, 8: clopenthixol, flupentixol, levomepromazine, penfluridol, perazine, sertindole, zotepine, zuclopenthixol. The page's "23 of its 32" needs no correction on admission | 1 (blocking) | a recount of all rows per name, the 32 names taken from the paper's own abbreviation list in the saved article XML | 0.2 row G3-20; 5 D; 9 row 2; 11 question 7; the recheck record (point 4 of its summary, its section 1.1, row P10 and point 5 of its section 6) |
| C-2 | Three-domain rows "are not "items of one scale in one trial" as test 3 is registered"; "test 3 as registered" | The quoted words are in no source, and test 3 is not registered (nothing on decision 9.162 or test 3 is in `docs/preregistration.md` or `configs/registered_rules.json`; the harness says "Decision 9.162 sets none of these choices"). Replaced by row 9.162's words and the harness docstring's | 2 (blocking) | `git grep` over `origin/main`; row 9.162; `mechanistic_pathway_learning/evaluation/trial_item_effects.py` | 5 D; 11 question 7 (c); the recheck record, row P10 |
| C-3 | "Every work cited is a journal article in a MEDLINE-indexed journal and is taken as peer reviewed on that basis" | 56 of the 62 PubMed records are MEDLINE records; five works in four journals are not (and the erratum record of a sixth). For those four journals a statement of peer review was looked for: read on the journal's and publisher's own pages for one journal, refused for three, with DOAJ's record read for all four. Second sources added where one of the five was a single source | 3 (blocking) | PubMed search (`medline[sb]`); the journals' pages; DOAJ; the five articles' XML at Europe PMC | 2.2 Clementz row; 6; 7.5; 8.2 rows 4, 5, 6 and 13; 10; 11 question 13; the bibliography drafts; the recheck record, section 9 |
| C-4 | Three statements the checks had corrected still stood unmarked: "A known-answer check with 4 to 9 independent answers"; "At 4 or 5 the test needs every one matched" and "Nothing short of a clean sweep can reach 0.05"; "Three items were looked for and not read: [...] Wu et al. 2020, and any CATIE-based subtype-by-treatment analysis" | Each marked and corrected by G3-9, G3-13 and G3-7 | 4 (blocking) | section 0.2 of this record | 4 second observation; 3.3 item 3 and "7 rows"; 6 first bullet; three "Applied in" cells of 0.2 |
| C-5 | The 7 December page quoted as "On the stricter reading, the files stay off assistant sessions" | "On the stricter reading of an NIH notice, the files stay off assistant sessions" | 5 | `treatment_data_summary_for_owner.md`, line 21 | 9 row 8 |
| C-6 | The Opus precedent check quoted as "aggregate meta-analyses [that] tested subtype-by-treatment differences" and "found no interaction" | "aggregate meta-analyses have tested subtype-by-treatment differences"; "found no subtype-by-compound interaction" | 6 | `opus_check/G3_check_opus_precedent.md`, lines 43 and 274 | 7.1; 7.4 |
| C-7 | Huhn 2019 "is the only listed meta-analysis of the clinical effects of many antipsychotics" among McCutcheon 2023's references | the only listed network meta-analysis of the efficacy of many antipsychotics in schizophrenia, by title; the list also holds a network meta-analysis of metabolic effects (Pillinger et al. 2019) and a class comparison (Leucht et al. 2003). The inference ("probably") is unchanged | 7 | the saved Europe PMC reference list (31 entries) | 7.2 |
| C-8 | The Huhn 2019 appendix was quoted and searched with no place or hash given for its copy | the copy is in this record's `_pages` folder, with its hashes and the address it came from | 8 | the scratch copy, opened | 10; Files |
| C-9 | The PubMed copyright statement given as a third route for the licence, without the same record's contrary field | stated: the record's licence field reads "All rights reserved"; the verification rests on the article XML and Crossref | 9 | the connector's copyright tool, re-read | 5 D; 9 row 1; 10; the recheck record (point 5 of its summary and its section 9) |
| C-10 | (nothing wrong at n = 10 and 11) | a note on how the values were rounded, with the exact tails | 10; shown wrong at n = 10 and 11 by full enumeration | `spearman_exact11.py` in this record's folder | 3.3; the check report |

## 1. The answer in short

1. **The worry is half right, and the half matters.** The data in hand are enough for tests 2 and 3 to be reported
   as known-answer checks. They are not enough, at their present size and form, for either test to carry a
   confirmatory claim by itself, and no amount of guideline text or published item tables would make the claim the
   literature means by "differentiates treatment", which, for a subtype defined within one population, has been tested
   on participant-level randomised data; two meta-analyses of published trials have compared subgroups across trials
   (Thase et al. 1995; Anderson 2000). **[corrected, G3-1]**
2. **Precedent (section 2).** Twenty-three published works were read by the pass, and 39 more by its checks (section 7).
   Every within-trial test of a baseline subtype as a moderator used participant-level data: its own trial, or trials
   obtained from the NIMH archive or by request to sponsors. Meta-analyses of published trials were used where the
   trials had enrolled a presentation by design (Krause 2018; Henkel 2006; Oliva 2024), and twice to compare subgroups
   across trials (Thase 1995; Anderson 2000). One study validated a mechanism-derived grouping of compounds against
   aggregate trial and guideline data (McCutcheon et al. 2023; section 7.2). **[corrected, G3-2]** Tests of clinical
   subtypes between modern antidepressants are mostly null **[corrected, G3-4]** (iSPOT-D, N = 1,008: "depression subtype was not a
   moderator of treatment effect"; STAR\*D step 2, N = 727: clinical features "of little value in recommending 1
   medication vs another"). The positive ones the pass read are one or two trials and two or three compounds each; the checks add one replicated
   clinical exception (atypical depression, MAOIs over tricyclics, replicated in a second sample; pooled effect 0.27)
   and one pooled sponsor analysis (bupropion against SSRIs in anxious depression, 10 trials) **[corrected, G3-5]**.
   Of the best-known biology-based one, its authors report the classifier replicating out of sample, an independent
   sample did not reproduce the clusters, and its treatment claim is unreplicated **[corrected, G3-6]**. So the bar the field sets is high, and the field's own results
   under it are modest. That cuts both ways for the owner: tests 2 and 3 do not meet that bar, and a direct test on
   STAR\*D or CATIE, if access comes, should be planned around a probable null for differentiation on precedent
   (section 7.4) **[corrected, G3-8]**.
3. **A fault in the test 2 input as it stands (section 3.2).** Under the harness's proposed defaults the 73 guideline
   rows yield **2 contrasts**, not 22, and one of the two is between presentations with the same construct set. With
   the alternative reading of a guideline's silence they yield 102 contrasts, but 66 of those are one distinction
   (mania against bipolar depression) repeated across three guidelines, over 9 presentation pairs in all. Under the proposed
   default the input holds **one** informative known answer (NICE CG185, olanzapine against quetiapine, bipolar
   depression against mania). Under the alternative reading it holds 90 informative contrasts on 7 presentation pairs;
   how many are independent is not known (6 if contrasts within a pair stand or fall together; their linear rank is
   27), and all but one rest on silence filled in (section 8.1). **[corrected, G3-9; the pass had "between 4 and
   9"]**
4. **Arithmetic (section 3.1).** A one-sided sign test against chance needs k of at least 5 to reach 0.05 at all, and
   then only with every item agreeing. At k = 7 it needs 7 of 7; at k = 10, 9 of 10; at k = 13, 10 of 13; at k = 22,
   16 of 22. For 80 per cent power when the true agreement rate is 0.8, k must be 18; at a true rate of 0.7, k must
   be 37.
5. **Test 3 (section 3.3).** Of the 7 tabulated rows, 2 are pooled classes the harness does not score as one
   compound, and the tabulated SSRI and duloxetine profiles are nearly the same profile (Spearman 0.91 over the 17
   HDRS items, computed here from the values in the 5 December record). So the 7 rows hold about 4 distinguishable
   profiles. The clean-sweep requirement the pass stated here (all 4 matched, p = 1/24) is a property of the count
   proxy of section 3.3, not of the harness, which permutes the single compounds (5 of them; smallest p 1/120) and
   scores a mean correlation **[corrected, G3-13]**. The "13 rows" the pass took from G1 are 11 single compounds and
   2 pooled classes; 7 are in the compound list by name, 5 of those from trials that separated from placebo (6 with
   lamotrigine), about 4 to 5 distinguishable profiles (section 8.2) **[corrected, G3-14]**.
6. **What the data support (section 4), as options and not a ruling:** descriptive for both tests now; supporting
   for either after specific, bounded work (section 5); test 1 is not confirmatory either: the owner ruled on 7 December 2026 what it is said to show, and that it does not
   show that the method finds the classes or that the modules make it work (row 9.162, "5.6 correct") **[corrected,
   G3-15]**; for the claim in patients, only participant-level data.
7. **One public source not in the 5 December record** could change test 3's size without any data request: Huhn et
   al. 2019 compare 32 antipsychotics; per-domain estimates against placebo exist for 21 (positive symptoms), 21
   (negative) and 28 (depressive) of them (section 5, option D) **[corrected, G3-18]**. The pass read the abstract
   only; the checks read the body in full.

## 2. Precedent: what was used to validate subtypes against differential treatment response

How the search was done: PubMed through the connector, 7 December 2026, by known author and topic (about 25 queries;
several long queries returned nothing and were shortened). It is a targeted reading of the works a reviewer would
name, not a systematic review. All rows are abstracts; one full text was attempted and not obtained (below the table). The checks' further works are in section 7 **[added]**.
"Data" says whose data: *own* (the authors' trial or cohort), *NIMH* (trials held at the NIMH Data Archive),
*request* (sponsor trials obtained by application), *aggregate* (published trial-level summaries).

### 2.1 Symptom-based subtypes or clusters

| Work | Data | Trials, participants, compounds | What it claimed | What it could not claim | Review |
|---|---|---|---|---|---|
| Chekroud et al. 2017, JAMA Psychiatry, PMID 28241180, [10.1001/jamapsychiatry.2017.0025](https://doi.org/10.1001/jamapsychiatry.2017.0025) | NIMH (STAR\*D, CO-MED) and sponsor trials of duloxetine (route not read here) | "Individual patient data from 9 clinical trials of major depression in 7221 patients" (this sentence is in the article's Key Points block, which the connector's full-text tool returns for PMC5863470, not in the PubMed abstract) **[corrected, G3-21]**; STAR\*D n = 4039 for the clusters, CO-MED n = 640 to replicate, "7 additional placebo and active-comparator phase 3 trials of duloxetine (n = 2515)"; 9 treatments | Three symptom clusters; "These clusters differ in their responsiveness to treatment both within and across different antidepressant medications"; "Antidepressants in general (8 of 9 treatments) were more effective for core emotional symptoms than for sleep or atypical symptoms" | Clusters are of symptoms, not of patients: it shows which symptoms a treatment moves, not which patients should get which treatment. No prospective assignment. Its strongest contrast (high-dose duloxetine against escitalopram on core emotional symptoms, 2.3 HAM-D points) is not what the Gothenburg re-analysis of the same sponsor's trials found item by item (Lisinski et al. 2020, in the 5 December record: no item separates duloxetine from SSRIs) | journal article, peer reviewed |
| Bondar et al. 2020, Lancet Psychiatry, PMID 32199509, [10.1016/S2215-0366(20)30060-2](https://doi.org/10.1016/S2215-0366(20)30060-2) | NIMH-funded trial (TADS), secondary analysis | 1 trial, 439 adolescents; fluoxetine, CBT, both, placebo | Two symptom clusters; cluster 1 improved more than placebo on fluoxetine (4.1 points, 95% CI 1.1 to 7.1) and on the combination (5.8, 2.8 to 8.9); for cluster 2 "no significant differences" | One trial, one compound; again symptom clusters, not patient classes | journal article, peer reviewed |
| Uher et al. 2012, Psychol Med, PMID 21929846, [10.1017/S0033291711001905](https://doi.org/10.1017/S0033291711001905) | own (GENDEP) and NIMH (STAR\*D) | GENDEP n = 811 (escitalopram, nortriptyline); replication in STAR\*D level 1, n = 3637 (citalopram) | The interest-activity dimension "strongly predicted poor treatment outcome in GENDEP, irrespective of overall depression severity, antidepressant type and outcome measure used", replicated in STAR\*D | **Prognostic, not differential**: the dimension predicted poor outcome whatever the compound, so it does not differentiate treatment | journal article, peer reviewed |
| Arnow et al. 2015, Am J Psychiatry, PMID 25815419, [10.1176/appi.ajp.2015.14020181](https://doi.org/10.1176/appi.ajp.2015.14020181) | own (iSPOT-D) | 1 trial, N = 1,008 randomised to escitalopram, sertraline or venlafaxine XR | **Null**: "depression subtype was not a moderator of treatment effect"; "subtypes may be of minimal value in antidepressant selection" (melancholic, atypical, anxious) | - | journal article, peer reviewed |
| Rush et al. 2008, Arch Gen Psychiatry, PMID 18678792, [10.1001/archpsyc.65.8.870](https://doi.org/10.1001/archpsyc.65.8.870) | own (STAR\*D step 2) | N = 727 randomised to bupropion SR, sertraline or venlafaxine XR after citalopram | **Null for differentiation**: "Clinical, demographic, and treatment history were of little value in recommending 1 medication vs another as a second-step treatment" | Anxious and melancholic features predicted lower remission overall, not a difference between compounds | journal article, peer reviewed |
| Swann et al. 1997, Arch Gen Psychiatry, PMID 9006398, [10.1001/archpsyc.1997.01830130041008](https://doi.org/10.1001/archpsyc.1997.01830130041008) | own | 1 trial, 179 inpatients with mania; divalproex, lithium, placebo (2:1:2) | "Depressive symptoms were associated with poor antimanic response to lithium and with better response to divalproex"; the two "may be most effective in clinically and biologically distinct groups of patients" | One trial, a secondary analysis, lithium arm about 36 patients by the ratio | journal article, peer reviewed |
| Greil and Kleindienst 1999, Int Clin Psychopharmacol, PMID 10529070 and PMID 10529071 (no DOI in the PubMed records) | own (MAP study) | 1 trial; bipolar I n = 114, bipolar II or not otherwise specified n = 57; lithium, carbamazepine | "Lithium was superior to carbamazepine in bipolar I patients"; in bipolar II and NOS "no significant differences" | Subgroup analyses of one trial; the subgroups are diagnostic subtypes | journal articles, peer reviewed |
| Krause et al. 2018, Eur Arch Psychiatry Clin Neurosci, PMID 29368205, [10.1007/s00406-018-0869-3](https://doi.org/10.1007/s00406-018-0869-3) | aggregate | 21 trials, 3451 participants with predominant or prominent negative symptoms | In predominant negative symptoms "amisulpride was superior to placebo (N = 4; n = 590, SMD 0.47, [...])" and "cariprazine outperformed risperidone (N = 1, n = 456, SMD - 0.29, [...])" (the intervals elided) **[corrected, G3-22]** | Trials that enrolled a presentation, so the presentation is fixed by design; one trial carries the head-to-head result | journal article (meta-analysis), peer reviewed |

### 2.2 Biology-based subtypes

| Work | Data | Trials, participants, compounds | What it claimed | What it could not claim | Review |
|---|---|---|---|---|---|
| Drysdale et al. 2017, Nat Med, PMID 27918562, [10.1038/nm.4246](https://doi.org/10.1038/nm.4246) | own, multisite | fMRI n = 1,188; treatment sub-sample n = 154 (transcranial magnetic stimulation, not a medication) | Four connectivity "biotypes" that "predict responsiveness to transcranial magnetic stimulation therapy (n = 154)" | Not randomised by biotype; one treatment | journal article, peer reviewed |
| Dinga et al. 2019, Neuroimage Clin, PMID 30935858, [10.1016/j.nicl.2019.101796](https://doi.org/10.1016/j.nicl.2019.101796) | own (independent sample) | n = 187 | Replication attempt of Drysdale: "neither canonical correlations nor clusters were statistically significant"; the evidence "should be interpreted with caution" | Different population and sample size, as its own abstract says | journal article, peer reviewed |
| Tozzi et al. 2024, Nat Med, PMID 38886626, [10.1038/s41591-024-03057-9](https://doi.org/10.1038/s41591-024-03057-9) | own, several studies | n = 801 scanned untreated; n = 250 "after randomization to pharmacotherapy or behavioral therapy" | Six biotypes "distinguished by symptoms, behavioral performance [...] and response to pharmacotherapy as well as behavioral therapy" | 250 participants over six biotypes and several treatment arms; no independent replication read | journal article, peer reviewed |
| Uher et al. 2014, Am J Psychiatry, PMID 25017001, [10.1176/appi.ajp.2014.14010094](https://doi.org/10.1176/appi.ajp.2014.14010094) | own (GENDEP) | 1 trial, n = 241 (escitalopram 115, nortriptyline 126) | "CRP level at baseline differentially predicted treatment outcome with the two antidepressants (CRP-[compound] interaction: β=3.27, 95% CI=1.65, 4.89)"; 3 MADRS points either way | One trial, two compounds, one marker | journal article, peer reviewed |
| Jha et al. 2017, Psychoneuroendocrinology, PMID 28187400, [10.1016/j.psyneuen.2017.01.023](https://doi.org/10.1016/j.psyneuen.2017.01.023) | NIMH trial (CO-MED), authors' own samples | n = 106 (escitalopram with placebo 51, bupropion with escitalopram 55) | "Baseline CRP levels relate differentially to antidepressant treatment outcomes"; an estimated remission of 53.1% under marker-based assignment against 41.5% overall | A second, small sample pointing the same way as Uher 2014, with a different contrast; the gain is estimated, not tested prospectively | journal article, peer reviewed |
| Rolle et al. 2020, JAMA Psychiatry, PMID 31895437, [10.1001/jamapsychiatry.2019.3867](https://doi.org/10.1001/jamapsychiatry.2019.3867) | NIMH trial (EMBARC) | 1 trial, n = 221; sertraline, placebo | EEG connectivity moderates sertraline against placebo | "nonprespecified secondary analysis" (its own words); a compound against placebo, not against another compound. EMBARC overlaps the model's data (decision 9.131) | journal article, peer reviewed |
| Demjaha et al. 2012, Am J Psychiatry, PMID 23034655, [10.1176/appi.ajp.2012.12010144](https://doi.org/10.1176/appi.ajp.2012.12010144) | own | 12 treatment-resistant patients, 12 responders, 12 controls | Responders had higher striatal dopamine synthesis capacity than resistant patients (effect size 1.11): "antipsychotic treatment may be ineffective because they do not exhibit the elevation in dopamine synthesis capacity" | Cross-sectional, 36 people, response defined by history | journal article, peer reviewed |
| Clementz et al. 2025, Biomark Neuropsychiatry, PMID 40353045, [10.1016/j.bionps.2024.100117](https://doi.org/10.1016/j.bionps.2024.100117) | own (B-SNIP) | n = 1907 | A classifier for three psychosis biotypes that "can support Biotype-specific etiological and treatment investigations" | Treatment response is still to be tested: the companion review (Clementz et al. 2024, Adv Neurobiol, PMID 39562461, [10.1007/978-3-031-69491-2_23](https://doi.org/10.1007/978-3-031-69491-2_23)) says only that "preliminary cross-sectional B-SNIP data suggest that Biotype-1 cases may have physiological features that predict a more favorable response to clozapine" | 2025: journal article. 2024: a review in a book series, **peer review undetermined**, cited here only beside the 2025 article. **[corrected after the check, C-3]** The 2025 article's journal is not a MEDLINE journal, and its own statement of review could not be read (refused); DOAJ's record of the journal says peer review (section 10). So neither member of this pair has a review status read from its publisher, and the pair is used for nothing outside this row |
| Hou et al. 2016, Lancet, PMID 26806518, [10.1016/S0140-6736(16)00143-4](https://doi.org/10.1016/S0140-6736(16)00143-4) | own consortium (ConLiGen) | 2563 patients, 22 sites; prospective check in 73 | One locus associated with lithium response; relapse hazard ratio 3.8 (95% CI 1.1 to 13.0) in the 73 | One compound, so response and not differentiation; "Further studies are needed" | journal article, peer reviewed |

### 2.3 How much differential response there is to find, and whether such findings travel

| Work | Data | Size | Finding | Review |
|---|---|---|---|---|
| Maslej et al. 2021, JAMA Psychiatry, PMID 33595620, [10.1001/jamapsychiatry.2020.4564](https://doi.org/10.1001/jamapsychiatry.2020.4564) | aggregate | 91 placebo-controlled trials, 18 965 participants | Outcome variability did not differ between antidepressant and placebo (1.02; 95% CI 0.99 to 1.05): "it does not provide empirical support for personalizing antidepressant treatment based solely on total depression scores. Future studies should explore whether individual symptom scores or biomarkers are associated with variability in response" | journal article, peer reviewed |
| Winkelbeiner et al. 2019, JAMA Psychiatry, PMID 31158853, [10.1001/jamapsychiatry.2019.1530](https://doi.org/10.1001/jamapsychiatry.2019.1530) | aggregate | 52 trials, 15 360 patients | Variability ratio 0.97 (0.95 to 0.99): "although the study cannot rule out that subsets of patients respond differently to treatment, it suggests that the average treatment effect is a reasonable assumption for the individual patient" | journal article, peer reviewed |
| Chekroud et al. 2024, Science, PMID 38207039, [10.1126/science.adg8538](https://doi.org/10.1126/science.adg8538) | participant-level antipsychotic trials (number and route not in the abstract) | "several independent clinical trials" | "Models predicted patient outcomes with high accuracy within the trial in which the model was developed but performed no better than chance when applied out-of-sample. Pooling data across trials to predict outcomes in the trial left out did not improve predictions." | journal article, peer reviewed |
| Huhn et al. 2019, Lancet, PMID 31303314, [10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3) | aggregate | 402 trials, 53 463 participants, 32 antipsychotics | Per-compound effects against placebo by symptom domain: positive symptoms "from -0·69 [...] for amisulpride to -0·17 [...] for brexpiprazole", negative "from -0·62 (-0·84 to -0·39; clozapine) to -0·10 (-0·45 to 0·25; flupentixol)", depressive "from -0·90 (-1·36 to -0·44; sulpiride) to 0·04 (-0·39 to 0·47; flupentixol)" **[corrected, G3-23: quoted in full]**. Per-domain estimates cover 21, 21 and 28 of the 32 compounds (body, read by the checks). "There are some efficacy differences between antipsychotics, but most of them are gradual rather than discrete. Differences in side-effects are more marked." | journal article, peer reviewed |

Not obtained: the full text of Chekroud et al. 2017. The connector answered "PMC sent no full text for PMC5863470";
PMC's own page refused `experiments/read_public_page.py` with a check that the visitor is human (15:47 UTC, respected);
Europe PMC's REST service answered HTTP 500 twice (transient, not a refusal). So how its seven duloxetine trials were
obtained is not stated here; the 5 December record shows the same sponsor's trials reached other groups through Clinical
Study Data Request.

Not found by the pass, and found by its checks **[corrected, G3-7 and G3-3]**: two CATIE analyses (Jakubovski et al.
2015: prognostic subgroups and an olanzapine main effect, no interaction test reported in the abstract; Levine et al.
2012: outcome trajectories, olanzapine), Wu et al. 2020 on EMBARC, and a work that validated a *mechanism-derived*
grouping of compounds against aggregate trial and guideline data, McCutcheon et al. 2023. They are in section 7.

### 2.4 What the precedent says

1. **Whose data.** Every within-trial test of a baseline subtype as a moderator rested on participant-level data.
   The aggregate analyses that bear on a presentation pooled trials that had enrolled that presentation by design
   (Krause 2018; Henkel 2006; Oliva 2024), or compared subgroups across published trials (Thase 1995: inpatients and
   atypical outpatients; Anderson 2000: inpatients) **[corrected, G3-2]**. Otherwise aggregate data were used for a different kind of claim: what a compound
   or class does to a symptom domain on average (Huhn 2019; Krause 2018; the Gothenburg item analyses of the
   5 December record), and how much room there is for individual differences at all (Maslej 2021; Winkelbeiner 2019).
   Tests 2 and 3 are of that second kind. That kind has one published instance of a permutation test over compound
   labels for a mechanism-derived grouping (McCutcheon et al. 2023, 27 antipsychotics, p = .008), whose outcome is
   16 scores per compound, 13 of them adverse effects; it is a precedent for option D's shape, not for test 2 or test 3,
   and not for an efficacy claim (section 7.2) **[added, G3-3]**.
2. **Size.** The positive findings the pass read come from one or two trials, two or three compounds and 100 to 250
   patients per contrast (Swann, Uher 2014, Jha, Tozzi). Two the checks add are larger: the pooled bupropion and SSRI
   trials (10 trials, 1275 with anxious depression; participant-level, no interaction test in the abstract) and the
   atypical depression series (samples of 60, 120 and 90; a reanalysis of 153 completers from a parent study of 598)
   **[corrected, G3-5]**. The largest single analysis (Chekroud 2017: 9 trials, 7,221 patients,
   9 treatments) made a symptom-level claim. So a known-answer check over 7 to 25 compounds is not small beside the
   number of compounds the precedent covers; it is weaker in kind, not in breadth.
3. **Outcome.** For clinical subtypes within depression the two largest randomised tests are null (Arnow 2015;
   Rush 2008), as are GENDEP (Uher 2011), CO-MED (Friedman 2012) and the bupropion and SSRI pools (Papakostas 2007);
   the one replicated exception is atypical depression with MAOIs over tricyclics, which is old and has no established
   counterpart against SSRIs (Henkel 2006: "The available data are insufficient for a direct comparison"). Biology-based
   moderators are mostly reported positive, each in one sample, none replicated in what was read **[corrected,
   G3-4]**. Current guidance agrees on the clinical subtypes: the 5 December guideline record quotes CANMAT 2023 that melancholic and
   atypical features "were not associated with specific treatment recommendations". Where presentations are treated
   differently (mania and bipolar depression, psychotic depression, catatonia, Parkinson's disease psychosis) the
   distinction is old and coarse. This is what test 2 can check and it is also its ceiling: the known answers are
   between syndromes, not within them.
4. **Travel.** Dinga 2019 and Chekroud 2024 are the standing cautions: a subtype or model that works in the sample
   it was built on has failed elsewhere. Against them stand the authors' own out-of-sample replication of Drysdale's
   classifier (n = 477) and Wu et al. 2020, whose EEG signature for sertraline over placebo generalised across sites
   and to two further samples, where it "reflected general antidepressant medication responsivity", so not a
   compound-specific effect **[corrected, G3-6]**. For the project this favours test 1's design (a planted truth and a
   negative control) and argues for one pre-specified statistic per test, fixed before any model output is seen.
5. **What nobody could claim.** None of these works showed prospectively that assigning treatment by subtype
   improves outcome. Jha 2017's 53.1% against 41.5% is an estimate from one small sample. A claim worded as
   "differentiates treatment" is read by this literature as a claim about patients; tests 2 and 3 support the
   narrower statement that the classification is consistent with known treatment distinctions and with published
   symptom-level profiles.

## 3. What a known-answer check of this size can detect

All figures in this section come from `work_G3/arithmetic.py` (output in `work_G3/arithmetic_output.txt`) and
`work_G3/count_contrasts.py`, both written in this pass. Each derivation is written out so it can be checked by hand.

### 3.1 The sign test, written out

Take k known answers, each scored agree or disagree, and a null in which each agrees with probability 1/2
independently. The number agreeing, X, is Binomial(k, 1/2). The one-sided p-value of seeing c or more agree is
P(X >= c) = sum over i from c to k of C(k, i) / 2^k. The test rejects at alpha 0.05 when c reaches the smallest count
whose tail is at most 0.05. Power at a true agreement rate p is the same tail computed with p in place of 1/2.

- k = 4: even 4 of 4 has p = 1/16 = 0.0625. **No result at k of 4 or fewer can reach 0.05.**
- k = 5: 5 of 5 has p = 1/32 = 0.031. The smallest k at which anything is detectable, and only perfect agreement.

| k | agreeing needed | as a rate | attained alpha | power if the true rate is 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|
| 5 | 5 | 1.00 | 0.031 | 0.08 | 0.17 | 0.33 | 0.59 |
| 7 | 7 | 1.00 | 0.008 | 0.03 | 0.08 | 0.21 | 0.48 |
| 8 | 7 | 0.88 | 0.035 | 0.11 | 0.26 | 0.50 | 0.81 |
| 9 | 8 | 0.89 | 0.020 | 0.07 | 0.20 | 0.44 | 0.77 |
| 10 | 9 | 0.90 | 0.011 | 0.05 | 0.15 | 0.38 | 0.74 |
| 13 | 10 | 0.77 | 0.046 | 0.17 | 0.42 | 0.75 | 0.97 |
| 15 | 12 | 0.80 | 0.018 | 0.09 | 0.30 | 0.65 | 0.94 |
| 20 | 15 | 0.75 | 0.021 | 0.13 | 0.42 | 0.80 | 0.99 |
| 22 | 16 | 0.73 | 0.026 | 0.16 | 0.49 | 0.87 | 1.00 |
| 25 | 18 | 0.72 | 0.022 | 0.15 | 0.51 | 0.89 | 1.00 |
| 30 | 20 | 0.67 | 0.049 | 0.29 | 0.73 | 0.97 | 1.00 |
| 50 | 32 | 0.64 | 0.033 | 0.34 | 0.86 | 1.00 | 1.00 |
| 100 | 59 | 0.59 | 0.044 | 0.62 | 0.99 | 1.00 | 1.00 |

Read the other way, the smallest k at which a given observed agreement rate is distinguishable from chance, and the
smallest k that gives 80 per cent power when that rate is the truth:

| agreement rate | smallest k at which it is significant | smallest k for 80% power |
|---|---|---|
| 1.00 | 5 (5 of 5) | 5 |
| 0.90 | 8 (7 of 8) | 8 |
| 0.80 | 13 (10 of 13) | 18 |
| 0.75 | 16 (12 of 16) | 23 |
| 0.70 | 23 (16 of 23) | 37 |
| 0.65 | 37 (24 of 37) | 69 |
| 0.60 | 80 (48 of 80) | 158 |

So with about 20 independent known answers a true agreement rate of 0.8 or better is detectable with good power, a
rate of 0.7 is a coin toss, and 0.6 is invisible. With about 10, only 0.9 or better is detectable. With 7, only a
clean sweep counts.

**[added by the Fable check, step 1]** Power is not monotone in k, because the attained level jumps: at a true rate of
0.9, k = 9 and 10 give 0.77 and 0.74, below k = 8's 0.81; so "smallest k for 80% power" means the first k at which
0.8 is crossed. The attained level at k = 50 is 0.0325.

**Non-independence.** If the k answers fall into clusters of mean size m whose members agree or disagree together
with correlation rho, the variance of the count is that of k / (1 + (m - 1) rho) independent answers (the design
effect). That quotient is the effective k to read the tables with. rho is not known for either test; the figures
below bracket it. At rho = 1 the effective k is the number of clusters.

**Many scoring choices.** The harness for test 2 exposes eight choices (reading, unit, coding, unlisted, ties,
aggregate, null, group relief). By its own list of alternatives (four readings as its description gives them, then
2, 3, 2, 3, 2, 2, 2) that is 4 x 2 x 3 x 2 x 3 x 2 x 2 x 2 = 1,152 scorings of one input. That is the space an analyst could search;
the harness's own sensitivity run (`every_choice`) reports the default and one alternative at a time, 13 scorings for
test 2 and 10 for test 3 **[corrected, G3-11]**. The tables above hold for
one scoring fixed in advance. If, say, the four readings were all reported and the best taken, a Bonferroni level of
0.05 / 4 = 0.0125 applies and k = 22 needs 17 of 22 instead of 16 (the tail at 16 is 0.026; at 17 it is 0.0085).

### 3.2 Test 2: 22 distinctions, 10 with two sources

**One sign per distinction.** Reading each distinction as one known answer, not all 22 can be scored:

- rows 2, 9 and 13 separate presentations mapped to the same constructs in the 5 December record's table (unipolar
  and bipolar depression; dementia types; sleep-onset and sleep-maintenance insomnia), so the model's two sides are
  identical and the answer is a tie by construction. **[corrected, G3-24]** The CSV the harness reads differs for row
  2: it gives bipolar depression the set {depressed mood, anhedonia, elevated mood or mania}, not unipolar
  depression's, so that pair is not a tie there; and mania's one construct lies inside bipolar depression's set, so
  the model can separate those two only through anhedonia and depressed mood. The only same-set pairs in the CSV are
  generalised anxiety with PTSD and narcolepsy with idiopathic hypersomnia;
- row 4 rests on catatonia, which the 5 December record says is not scored;
- rows 16, 18, 19, 20 and 22 have no pair of treatments ordered differently between two presentations (no medication
  on either side, or a single presentation).

That leaves **13** (rows 1, 3, 5, 6, 7, 8, 10, 11, 12, 14, 15, 17, 21), of which **7** have two sources on both sides
(rows 1, 3, 5, 7, 8, 12, 15). Which rows are scorable is a reading of the 5 December table by this pass, not a
ruling. **[corrected, G3-25]** It counts the record's table, not the input: the CSV holds 20 presentations, and rows 12,
13 and 16 to 22 of the table have no CSV rows or one side only, so the built harness cannot score "one sign per
distinction" for them. The 13 and the 7 describe what a recoded input could hold.

- k = 13: needs 10 of 13; power 0.75 at a true rate of 0.8, 0.42 at 0.7.
- k = 7 (two sources): needs 7 of 7; power 0.21 at 0.8, 0.48 at 0.9.

These 13 are not independent. They share a side: rows 5, 6, 7 and 8 all turn on an antipsychotic for psychosis; rows
1 and 21 on an SSRI for depression; rows 3 and 11 on the treatment of mania; rows 12 and 15 on an SSRI for anxiety.
A model that places antipsychotics on psychosis gets four answers from one fact. By that grouping (a judgement) the 13
fall into about 7 clusters and the two-source 7 into 4 ({1}, {3}, {5, 7, 8}, {12, 15}). At rho = 1 the effective k is 7
and 4; at rho = 0.5, about 9 and 5. **At an effective k of 4 nothing reaches 0.05; at 7 only a clean sweep does.**

**What the harness would count from the input as it stands.** The harness does not score one sign per distinction. Its
unit is a contrast inside one guideline: two presentations and two treatments, all four cells coded by that guideline,
whose order differs between the presentations. I re-implemented its contrast rule (`coded_preferences` and
`guideline_contrasts` at `8834e2c1`) and applied it to the 73 rows of the 5 December CSV (17 guidelines, 20
presentations, 35 treatments). No model is involved in this count. It was the pass's re-implementation; **[corrected, G3-26]** the harness itself has
since been run on the CSV three times (the Fable check's step 2, the Opus counts check, the Fable recheck of
8 December 2026) and gives every figure in the table below.

| unit / coding / unlisted | contrasts | guidelines contributing | presentation pairs |
|---|---|---|---|
| interaction / ordinal / missing (**the proposed defaults**) | **2** | 2 | 2 |
| interaction / ordinal / below_every_listed | 102 | 9 | 9 |
| interaction / first_tier / below_every_listed | 95 | 9 | 9 |
| interaction / for_against / below_every_listed | 101 | 9 | 9 |
| within_presentation / ordinal / missing | 41 | 11 | (10 presentations) |
| within_presentation / ordinal / below_every_listed | 176 | 13 | (18 presentations) |

- **Under the defaults there are 2 contrasts**: mania against bipolar depression in NICE CG185 (olanzapine against
  quetiapine: both tier 1 in mania; in bipolar depression quetiapine tier 1 and olanzapine tier 2), and narcolepsy
  against idiopathic hypersomnia in the AASM guideline (modafinil against pitolisant), the second between identical
  construct sets and so a tie. **So the default leaves one informative known answer [corrected, G3-9].** Under
  `for_against` with `missing` there is none.
  The cause is that most distinctions in the record pair statements from different guidelines, or pair treatments a
  guideline names in one presentation only, and the default treats an unnamed treatment as missing.
- **Reading a guideline's silence as "not preferred here"** gives 102 contrasts, but they are 9 presentation pairs:
  mania against bipolar depression supplies 66 of the 102 (CANMAT/ISBD 30, NICE CG185 22, VA/DoD 14) and three
  pairs within NICE's Parkinson's guideline supply 25. The other five pairs supply 11 between them.
- So the 102 are far from 102 independent answers. **[corrected, G3-10]** The pass's figures here (9, 17 and 25 at
  rho = 1, 0.5 and 0.3) applied the equal-cluster formula to clusters of 66, 9, 9, 7, 6, 2, 1, 1 and 1, and kept
  contrasts no model can be scored on. Of the 102, 1 is a tie by construction, 9 are drawn in opposite directions by
  two guidelines (4 keys, all bipolar depression against mania, all with lithium) and 2 are a class against its own
  members (NICE NG97, `cholinesterase_inhibitor`). The other 90 lie on 7 presentation pairs. Their effective number
  under the harness's per-guideline mean is 4.0, 6.7 and 9.1 at rho = 1, 0.5 and 0.3 (2.3, 4.5 and 7.3 per contrast).
  At rho = 1 within a pair there are 6 independent presentation differences; without that assumption the 90 have
  linear rank 27 over the relief table. rho is unknown, so the count of independent answers is between 6 and 27 by
  assumption. 100 of the 102 contrasts have at least one cell filled from a guideline's silence, and among the 90
  only one has none (section 8.1). Under per-guideline averaging there are 9 guideline
  shares, three of them the same presentation pair and four resting on one or two contrasts.
- The harness's null permutes the treatments' relief columns, which is valid under this dependence: its p-value does
  not assume the contrasts are independent. What dependence costs is power and meaning. A small p under that null
  would say, mostly, that the model orders antimanic and depressive-pole treatments correctly between the two poles
  of bipolar disorder. That is one known answer, well replicated across guidelines.
- The secondary unit (two treatments ordered within one presentation: 41 contrasts) has more items, but the harness's
  own note says it "reads overall potency, which the readout's single exposure per compound may not carry", and it
  does not test whether presentations are separated, which is test 2's question.

**Reading for test 2.** As the input stands, the number of independent known answers is one under the proposed default,
and under silence read as "not preferred" 7 presentation pairs whose answers nearly all rest on that reading
**[corrected, G3-9]**. That supports a clean-sweep-or-nothing result at best, and under the default no test at all. Getting to an effective 13 to 20 needs more distinctions with
construct sets that differ (section 5, option B), not more quotations for the ones in hand.

### 3.3 Test 3: 7, 13 or 20 to 25 compound rows

The harness scores test 3 in two steps: within each analysis, a Spearman correlation over that analysis's items
between the published effect and the compound's derived relief; then across analyses, the mean correlation of each
analysis with its own compound, against a null that permutes compounds over analyses.

**Step one: one analysis.** Items mapped to the same construct take the same model value, so the number of distinct
values is the number of constructs the scale reaches, not its number of items. By the mapping in section 7 of the
5 December record: HDRS-17, 12 mapped items (1, 3 to 11, 13, 14) on 9 constructs **[corrected, G3-12]**; MADRS, 8 items on 7 constructs; YMRS, 7 items on about
6; PANSS, 22 items on 11. The one-sided 5 per cent critical value of a Spearman correlation over n distinct values
(exact for n up to 8, simulated above):

| n | 6 | 7 | 9 | 10 | 11 | 17 | 30 |
|---|---|---|---|---|---|---|---|
| critical value | 0.83 | 0.71 | 0.60 | 0.56 | 0.54 | 0.42 | 0.31 |

**[added after the check, C-10]** The critical value is the smallest attainable correlation whose upper tail is at most
0.05. By full enumeration (`fix/spearman_exact11.py` in this record's folder): at n = 10, 0.5636 has tail 0.0481 and the
next value down, 0.5515, has 0.0524; at n = 11, 0.5364 has 0.0470 and 0.5273 has 0.0502. So 0.56 and 0.54 stand, and the
check's 0.552 and 0.527 are the next values down, which miss the level. At n = 17 a simulation of 4,000,000 permutations
gives 0.4142 with tail 0.0499, too close to 0.05 for the simulation to settle; the table's 0.42 is that value rounded
up. The "exact for n up to 8" above now holds to n = 11. Nothing rests on the second decimal.

So a single analysis is significant alone only at a correlation of 0.6 (HDRS), 0.7 (MADRS), 0.8 (YMRS) or 0.54
(PANSS), and fewer constructs are scored than mapped (the record notes psychomotor retardation and catatonia are not
scored and anhedonia has no kept pair), which raises each threshold.

**A sign test over items does not work here.** Nearly every item improves on an effective compound: 14 of 17 HDRS
items for SSRIs and 16 of 17 for duloxetine in the record's appendix, and all 30 PANSS items. If a share a of items
improve in the trial and the model predicts relief on a share b, agreement by chance is ab + (1 - a)(1 - b). With
a = 14/17 and a model that predicts relief everywhere (b = 1), chance agreement is 0.82, not 0.5; a model can score
82 per cent by saying "it helps". Items of one analysis also share patients: with 17 items and a correlation of 0.3
between their outcomes, the effective number is 17 / (1 + 16 x 0.3) = 2.9. This is why the harness uses rank within
an analysis, and why the informative question is the next one.

**Step two: does the profile belong to its own compound?** With k analyses of k different compounds there are k!
ways to assign compounds to analyses, so the smallest attainable p is 1 / k!: 1/6 = 0.17 at k = 3 (nothing can be
significant), 1/24 = 0.042 at k = 4 (only the single best assignment), 1/120 at k = 5. To see what is needed, take
the simplest version of the statistic: the number of analyses whose own compound fits best. Under the null that is
the number of fixed points of a random permutation. P(at least j fixed points) = sum over i from j to k of
C(k, i) D(k - i) / k!, with D(n) the number of derangements (D(0) = 1, D(1) = 0, D(2) = 1, D(3) = 2, D(4) = 9).
For k = 7: P(at least 4) = (35 x 2 + 21 x 1 + 0 + 1) / 5040 = 92 / 5040 = 0.018, and P(at least 3) = (92 + 35 x 9) /
5040 = 0.081.

| k compounds | exact matches needed for p at most 0.05 | its p | power if each analysis finds its own compound with probability 0.3 | 0.5 | 0.7 |
|---|---|---|---|---|---|
| 3 | not attainable | - | - | - | - |
| 4 | 4 of 4 | 0.042 | 0.01 | 0.06 | 0.24 |
| 5 | 5 of 5 | 0.008 | 0.00 | 0.03 | 0.17 |
| 7 | 4 | 0.018 | 0.13 | 0.50 | 0.87 |
| 10 | 4 | 0.019 | 0.35 | 0.83 | 0.99 |
| 13 | 4 | 0.019 | 0.58 | 0.95 | 1.00 |
| 20 | 4 | 0.019 | 0.89 | 1.00 | 1.00 |
| 25 | 4 | 0.019 | 0.97 | 1.00 | 1.00 |

(**[added, G3-13]** At k = 6, which the checked census needs: 4 matches, p = 0.022, power 0.07, 0.34 and 0.74.
At k = 4 and 5, three or four fixed points force all to be fixed, so the requirement is a clean sweep; the power
columns there are 0.3^k, 0.5^k and 0.7^k. For k of 7 or more the power columns treat the analyses as independent,
which is an approximation. The harness's statistic, a mean correlation, uses more of the data than a count of exact
matches and will do somewhat better; the table gives the order of magnitude.)

The rule of thumb: **about four correct identifications are needed whatever k is, so k has to be large enough that
four are likely.** At a per-analysis hit probability of one half that means k of 10 or more.

**[corrected, G3-13]** The table above is a proxy. The harness's statistic is the mean Spearman correlation of each
analysis with its own compound, averaged within each compound and then over compounds; its null permutes the arm
compounds over the analyses, exactly when k! is at most 50,000. So k is the number of distinct single compounds, the
smallest attainable p is 1/k! (1/120 at 5), and a high mean correlation can reach 0.05 without every analysis's best
match being its own. Near-duplicate profiles cost power; they do not cap the attainable p. A simulation of that
statistic on synthetic profiles is in section 8.3; its figures depend on two assumed parameters and are not
measurements.

**What reduces the effective k of the rows in hand.**

1. *Pooling over a class.* Two of the 7 tabulated rows are pooled (SSRIs as a class; risperidone with paliperidone).
   The harness's input takes "one compound, since an arm of several is not scored". Scoring each member of a class
   against the one class profile would add rows without adding information: four SSRIs against one profile are one
   known answer. That leaves 5 single-compound rows (duloxetine, lamotrigine, adjunctive lumateperone, asenapine,
   olanzapine), unless the owner rules that a class row is scored against the class's mean relief.
2. *Profiles that do not differ.* The label-permutation test can only tell compounds apart whose published profiles
   differ. The two HDRS-17 profiles tabulated in the 5 December record, SSRIs pooled and duloxetine at week 6,
   correlate at 0.91 (Spearman; Pearson 0.94) over the 17 items, 0.94 over the 12 mapped items and 0.88 over the 9
   construct values the harness would score **[added by the checks]**, and their source reports that no item separates them. For this test
   they are one profile. Asenapine and olanzapine come from the same two trials and one placebo arm on the same scale and may be as
   close; their values are not in the record, so this was not computed. Their source says of both: "Each of the eleven
   individual YMRS item scores was significantly reduced compared with placebo" and "no subset of symptoms
   predominating" (Cazorla et al. 2013), which describes a flat profile in one pooled analysis, not the similarity of
   two compounds **[added by the checks]**.
3. *Scale and population.* The 7 rows sit on four scales in four populations. A permutation that swaps an
   antidepressant analysed on the HDRS with an antipsychotic analysed on the PANSS is told apart by any model that
   knows the two classes. So part of what a significant result would show is class identity, which is a coarser
   known answer than a compound's own profile. Counting distinguishable profiles among the 7: serotonergic
   antidepressants (2 rows, 1 profile), lamotrigine, adjunctive lumateperone, and the dopamine-blocking compounds on
   the YMRS and PANSS (3 rows, perhaps 1 or 2 profiles). **About 4, at most 5.** At 4 or 5 the test needs every
   one matched. **[corrected after the check, C-4, applying G3-13]** That holds for the count proxy of this section
   only. The harness scores a mean correlation and permutes the single compounds (5 of them; smallest attainable p
   1/120), so it can reach 0.05 without every analysis's best match being its own; alike profiles cost it power, they
   do not force a clean sweep.
4. *Mixed effect measures.* Rank within an analysis does not read units, so mixing an ANCOVA effect size, a
   mixed-model difference in points and per-arm changes across analyses does not harm the default statistic. It
   does three other things: it forbids pooling items across analyses into one longer profile; it makes magnitudes
   incomparable between compounds (the uniform-method rule of CLAUDE.md applies, as the 5 December record says); and
   rows on a different kind of measure rank items differently for reasons that are not pharmacology (an odds ratio of
   categorical improvement for esketamine; a day-1 effect for ketamine; items low at baseline showing a floor). Those
   rows are better kept out of a pooled test or reported apart, which takes 2 of the 6 figure rows.
5. *Head-to-head contrasts are the part that speaks to differentiation, and they are few.* Mirtazapine against
   SSRIs, venlafaxine and amitriptyline (figures only), asenapine against olanzapine (table), and duloxetine against
   SSRIs (a published null, usable as a negative control). Three to five contrasts: enough to describe, not to test.

**Reading the three sizes.**

- **7 rows**: 5 single compounds, about 4 distinguishable profiles. **[corrected after the check, C-4, applying G3-13:
  the pass had "Nothing short of a clean sweep can reach 0.05, and a clean sweep across four classes on four scales
  would mostly show class identity."]** On the count proxy only a clean sweep reaches 0.05. The harness's mean
  correlation over the 5 single compounds can reach it without one (smallest p 1/120), with what power is not known
  for these data (section 8.3). Either way, agreement across four classes on four scales would mostly show class
  identity. Descriptive.
- **13 rows** (with digitised figures): if 10 or more are single compounds on shared scales with
  profiles that differ, a supporting permutation test is within reach. If they are mostly antidepressants with the
  SSRI-like profile, the effective k stays near 5. **[corrected, G3-14]** The registry does not reach this tier: G1's
  census, as its Fable check corrected it, adds six compound rows, of which three come from trials that separated from
  placebo on the scale total (brexanolone, zuranolone, lithium added to quetiapine XR) and three do not (bupropion,
  edivoxetine, eszopiclone); of the six only lithium and bupropion are in the compound list by name, and lithium's row
  reads `already_admitted` False. So the registry brings the single compounds in the list from trials with an effect
  from 5 to 6 at most (section 8.2). The remaining route to about 13 is digitised figures, which waits on the owner's
  licence question.
- **20 to 25 rows**: adequate in number for a pre-specified permutation test, on the same condition. Many of the
  further rows are abstract-only today, and several are factor-level (lurasidone, iloperidone, HAM-A), with 2 to 5
  values per analysis, too few for a within-analysis correlation (n of 5 needs a correlation of 0.9).

## 4. Which claims the data in hand support

Three grades, as used below. *Confirmatory*: one statistic and threshold fixed before any model output is seen, with
enough independent items that a true effect of plausible size would be detected (power near 0.8). *Supporting*: one
statistic fixed in advance and reported with its permutation p-value and its effective k, read beside other evidence
and not as the proof. *Descriptive*: the agreements and disagreements shown row by row, with no headline p-value.

| Claim | Data in hand | Grade it can bear now | What stands in the way of the next grade |
|---|---|---|---|
| **[corrected, G3-15]** In synthetic worlds built on the premise that relief opposes what induces, with the classes given, a model fitted to `induces` alone carries what is needed to tell which class a compound is for (test 1, as the owner ruled its statement on 7 December 2026, "5.6 correct"). The pass's wording, "The method recovers classes [...] and does not when they do not", is what the 5 December reading says the test does not show (its section 0, items 2 (b) and 3) | Planted worlds, built and run; reading of 5 December on `main`; the 7 December changes built (commit `17a27242`), their Fable reading a sibling record not yet checked | Not confirmatory: its outputs have been seen and two design choices are open. The Opus conclusions check proposes "supporting, for that narrow statement only"; the grade is the owner's. Not evidence about the model or about patients | **[corrected, G3-16]** Not "nothing in data": a module-free reading does at least as well as grown modules (mean own rank of 8: 1.56 and 1.55 against 1.93 and 1.84; planted worlds, seeds 0 to 9, read 5 December 2026; "one untuned form computed by this pass, not a registered baseline", "a limit of the test, not a defect of the method"), so test 1 gives no evidence that the modules are what tells the classes apart. The construct weighting and the opposition unit are the owner's |
| The modules separate presentations that guidelines treat differently (test 2) | 22 distinctions in the record's table (13 scorable one sign each on that table, 7 of them two-source; the CSV holds fewer); under the harness, 1 informative contrast by default, or 90 over 7 presentation pairs if silence is read as "not preferred" **[corrected, G3-9]** | **Descriptive.** Under the default nothing can be pre-specified on one contrast. Under the other reading, supporting only as a clean sweep of the pairs, reported with how many rest on silence | More distinctions between presentations with different construct sets; a ruling on how silence is read, because it decides between 1 and 90 informative contrasts; a rule for the 9 contrasts two guidelines draw in opposite directions |
| Each compound's derived relief profile matches its published item-level effects (test 3), profile shape | 7 tabulated rows; 9 to 11 constructs per scale at most | **Descriptive** per analysis; a single analysis is significant only at a correlation of 0.6 to 0.8 | More constructs per analysis are not available (the scales fix them) |
| The profiles are specific to their compounds (test 3), the differentiation reading | About 4 distinguishable profiles among the 7 rows; with the registry, 5 or 6 single compounds in the list from trials with an effect, two of them add-on contrasts the harness's input cannot state **[corrected, G3-14]** | **Descriptive.** | 10 or more single-compound rows with profiles that differ, on few scales, for a supporting or confirmatory permutation test |
| Compounds a published analysis found indistinguishable are not separated by the model (duloxetine and SSRIs) | One published null | Descriptive, as a negative control | - |
| The nosology differentiates treatment **in patients** | None in hand; STAR\*D and CATIE named in 9.131 | None | Participant-level data (the sibling pass G2). **[corrected, G3-8]** On precedent a null for differentiation is the more likely result on these two datasets: STAR\*D's randomised switch step found clinical features "of little value in recommending 1 medication vs another" (Rush 2008), and CATIE's published moderator analysis reports prognostic subgroups and an olanzapine main effect (Jakubovski 2015; its abstract reports no interaction test). The analysis, and how a null is read, would need to be fixed in advance. The route's conditions are in the G2 record |

Two things follow for the wording of decision 9.162, put as observations and not as rulings:

- Tests 2 and 3 as they stand support "consistent with known treatment distinctions and with published
  symptom-level profiles". They do not by themselves support "differentiates treatment" in the sense the cited
  literature uses, which is a statement about patients.
- Row 9.162 calls test 2 "a known-answer check". A known-answer check with one informative answer under the default,
  or with 90 informative contrasts on 7 presentation pairs if silence is read as "not preferred" (between 6 and 27
  independent, by assumption), **[corrected after the check, C-4, applying G3-9: the pass had "with 4 to 9 independent
  answers"]** is a
  legitimate thing to report; what the arithmetic rules out is presenting its p-value as the confirmation of the
  project's claim.

## 5. Options for the owner

None of these is recommended over the others here; they are not exclusive.

**A. Report tests 2 and 3 as descriptive known-answer checks, with no further data.** Each distinction and each
compound row shown with the model's side, agreement counted, the effective k stated, no headline p-value. Honest at
the present size and needs nothing the owner lacks. **[corrected, G3-17]** No test then carries confirmatory weight for the treatment claim: test 1 is the narrow
statement the owner ruled, and whether the cross-validated reading of decision 9.165 is confirmatory or supporting is
open there (its point 5); it scores recovery of `induces` links. The claim about treatment is worded as consistency,
which means rewording 9.162's claim; that is the owner's ruling.

**B. Make test 2 a supporting test by widening its known answers.** What it takes: (1) a ruling on how a guideline's
silence is read, since that decides between 1 informative contrast and 90, and a rule for the 9 contrasts that two
guidelines draw in opposite directions (leave out, or score against each guideline) **[corrected, G3-9]**; (2) recoding the present rows so that each guideline
codes both treatments in both presentations wherever the guideline does say so (several "against" statements are
in the quotations already); (3) more distinctions whose construct sets differ. The 5 December record lists what it
did not look for: alcohol withdrawal, Tourette's syndrome, antipsychotic-induced movement disorders, premenstrual and
perinatal presentations, fatigue outside two conditions, guidelines not read (APA schizophrenia, BAP schizophrenia
and anxiety, WFSBP depression). Reaching 13 to 20 independent answers looks possible from that list but is not
assured, because guidelines mostly differ between syndromes and the constructs number 24. One fixed scoring, chosen
before the model is run on it.

**C. Make test 3 a supporting test by adding single-compound rows on shared scales.** The routes are in the 5 December
record and the sibling pass G1: registry-posted per-item results (HAM-D and MADRS; G1 reports none for the PANSS),
digitised figures (a licence question for no-derivatives articles, already with the owner), and subscription full
texts. **[added, G3-19]** The registry route also waits on the owner: whether a registry results table falls under the
rule on works with no peer review (G1 record, section 8, point 4). And it adds at most one usable row with an effect
(lithium, an add-on); single-trial item profiles are noisy (section 8.2), which argues for pooled analyses over more
single-trial rows. The aim is not a count of rows but 10 or more compounds whose profiles differ, on one or two scales, with
placebo contrasts on one effect measure. Antidepressants with an SSRI-like profile add little; mirtazapine, bupropion,
quetiapine, lamotrigine, esketamine and the adjunctive antipsychotics add more because their profiles depart from it.

**D. Add a domain-level, many-compound check from a public network meta-analysis.** Huhn et al. 2019
([10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3), in PMC as PMC6891890) compares 32
antipsychotics and estimates effects against placebo on positive symptoms for 21 of them, negative symptoms for 21
and depressive symptoms for 28, with sedation and use of antiparkinson medication for all 32 **[corrected, G3-18]**.
That is one method across many compounds, which is what the uniform-method rule asks for. A one-sided 5 per cent rank
correlation needs 0.37 at 21 compounds and 0.32 at 28 (the pass had 0.31 "across about 30"), before the compounds are
intersected with the compound list, which holds 23 of the 32 under the paper's spelling and a 24th, thiotixene, as
"thiothixene"; each of the 24 has a row with `already_admitted` True **[corrected, G3-20; corrected after the check,
C-1: this sentence had "23 of the 32 by name, 22 of them admitted"]**. It asks a different question from test 3 as row
9.162 describes it, "whether each compound's derived relief profile matches published trial analyses that report
effects per symptom item" **[corrected after the check, C-2: this sentence had "test 3 as registered"; test 3 is not
registered]** (here: does the model order compounds within a symptom domain,
not items within a compound), three domains are too few for a per-compound profile, and the paper's own reading is
that efficacy differences are "gradual rather than discrete" with confidence "often low or very low", so the known
answer is itself soft. **[corrected, G3-18, G3-20]** Read by the checks as a full body: the per-compound values sit in figure 2B to 2D and
the appendix (pp 200-21), which were not extracted; the authors find that positive and negative data "were similar to
data for overall change in symptoms", so a ranking within a domain largely re-ranks overall efficacy; three domain
values per compound do meet the harness's `min_items` of 3, so whether such rows count as test 3 analyses or as a
separate check is a ruling for the owner, not something the arithmetic settles; the article's licence is CC BY 4.0,
verified by two routes (the article XML and Crossref; the PubMed statement beside them is not independent, section
10, C-9), and the appendix states no terms of its own (section 10); sedation and parkinsonism are
adverse-effect constructs the model is trained on, the efficacy domains are not; and McCutcheon et al. 2023, the one
published precedent of this shape, probably takes its efficacy values from this same paper (section 7.2).

**E. Pursue participant-level data for the claim in patients** (the sibling pass G2 covers the routes). On the
precedent of section 2 this is the only kind of evidence the field accepts for "differentiates treatment" within one
population, and its usual result within depression is prognostic rather than differential. If taken, the analysis and
the reading of a null would be fixed before access. **[added, G3-27]** What the route takes is in the G2 record: a
faculty lead recipient and a signing official; two requests (EMBARC is in a separate permission group); weeks for the
archive on G2's own estimate and months for sponsor data; the archive's "under review" banner; and an open question,
for the archive or the signing official and then the owner, of whether record-level files may enter an assistant
session at all.

**F. [corrected, G3-28: not available as a reserve]** The pass offered the fallback the owner named in decision 9.131
(hypothesis mining, tested by recovery of a held-out true hypothesis) "in reserve". Row 9.131 records the owner on
23 November 2026: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only
validate the method not the model.", after "I like that framing but I think it requires a much higher burden of proof
than current data can show". Decision 9.165 has since removed the single held-out draw, so that separate experiment
has no design. It is listed here as history of the pass, not as an option.

Whichever is taken, two things hold across options: one scoring per test fixed before the model's output on that
input is seen (1,152 scorings exist for test 2 alone), and the effective k reported beside any p-value.

## 6. Limits of this pass

- **Literature.** Abstracts only; 23 works, chosen by name and topic, not a systematic review. The counts and
  quotations are from PubMed's records. Three items were looked for and not read: the full text of Chekroud et al.
  2017 (refusal by PMC's page respected; Europe PMC transient twice), Wu et al. 2020, and any CATIE-based
  subtype-by-treatment analysis. Schizophrenia and bipolar disorder are thinner here than depression for that reason.
  **[corrected after the check, C-4, applying G3-7 and G3-18]** That is the pass as it stood on 7 December 2026. Since
  then Wu et al. 2020 and two CATIE analyses were found and read (section 7; neither CATIE abstract reports a test of a
  subtype-by-compound interaction), 39 further works were read, and two bodies were read in full (McCutcheon et al.
  2023; Huhn et al. 2019). Of the three items, only the body of Chekroud et al. 2017 is still not read.
- **Wording.** In the quotation from Uher et al. 2014 one word of the source is replaced in square brackets
  ("CRP-[compound] interaction"), so that the record keeps the wording rule; the source's word is the one the rule
  avoids.
- **Peer review.** Every work cited is a journal article in a MEDLINE-indexed journal and is taken as peer reviewed
  on that basis; no journal's review policy was read. The one exception is Clementz et al. 2024 (a review in the
  book series Advances in Neurobiology), whose review status is undetermined; it is cited only beside the 2025
  journal article and nothing rests on it. No preprint is cited. **[corrected after the check, C-3]** The first sentence
  is false for five works in four journals; the corrected statement, with what was read for each journal, is in
  section 10.
- **The contrast count** in section 3.2 came from the pass's re-implementation of the harness's rule; the harness
  itself has since confirmed it, and `READINGS` has four entries in the code **[corrected, G3-26]**.
- **Which distinctions are scorable** (13 of 22) and **how they cluster** (about 7 clusters) are judgements made from
  the 5 December table.
- **rho is unknown** for both tests; the effective k is given as a range for that reason.
- **The permutation table of section 3.3** uses a count of exact matches in place of the harness's mean correlation
  and treats analyses as independent for power; it gives the order of magnitude only. A simulation with the
  harness and a synthetic readout would give the power of the real statistic; that is engineering and was not done.
- **Sibling passes.** G1's figures and G2's findings were quoted by the pass unverified; both have since been checked
  on Fable and are filed as records beside this one, and sections 3.3, 5 and 8.2 use the checked figures.
- **[added] What the pass did not do and did not say:** it graded test 1 without reading the 5 December reading (its log
  plans the reading and never records it); it checked no option against the owner's earlier rulings (option F); it
  did not check whether each test 3 compound is in the compound list or can be scored; it did not weigh the
  reliability of the published item profiles; and it left the conditions of the participant-level route to G2.
- **Nothing was measured on any graph or model**, and the 5 December planted-world reading was not re-read for this
  pass beyond its place in decision 9.162.
- Bibliography entries for the works cited are drafted beside this record
  (`treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib`), with fields from each PubMed record confirmed
  against Europe PMC, as commit `8ad304c`'s convention asks.

## 7. Added: the works the pass did not read

Everything in this section was added by the checks. "Found by" uses the letters of section 0.2. Each of the 39 was read
on Fable through the PubMed connector on 8 December 2026 (the recheck), whoever found it; the six that the Opus check
had read only as Consensus abstracts were found in PubMed and read there, and their quotations are word for word in the
PubMed abstracts. According to PubMed:

| Work | Section | What it shows (as read on Fable, 8 December 2026) | Read as | Found by |
|---|---|---|---|---|
| Thase et al. 1995, Neuropsychopharmacology, PMID 7612154, [10.1016/0893-133X(94)00058-8](https://doi.org/10.1016/0893-133X(94)00058-8) | 7.1 | Meta-analyses of controlled trials: MAOIs "significantly less effective than comparator tricyclics for inpatients"; "more effective than tricyclics in depressed outpatients with atypical features". **Subgroups compared across published trials** | abstract | P |
| Anderson 2000, J Affect Disord, PMID 10760555, [10.1016/s0165-0327(99)00092-0](https://doi.org/10.1016/s0165-0327(99)00092-0) | 7.1 | 102 trials, 10 706 patients: no overall difference; "TCAs do appear more effective in in-patients (-0.23, -0.40 to -0.05)"; "subgroup analyses may result in chance results". **Subgroups compared across published trials** | abstract | P |
| Henkel et al. 2006, Psychiatry Res, PMID 16321446, [10.1016/j.psychres.2005.07.012](https://doi.org/10.1016/j.psychres.2005.07.012) | 7.1 | Atypical depression, 8 publications, 11 comparisons: MAOIs against tricyclics 0.27 (0.16-0.42); against SSRIs 0.02 (-0.10-0.14), with "The available data are insufficient for a direct comparison between MAOIs and selective serotonin reuptake inhibitors". Compounds compared **within** one enrolled presentation | abstract | P; X |
| Oliva et al. 2024, Lancet Psychiatry, PMID 38360024, [10.1016/S2215-0366(24)00006-3](https://doi.org/10.1016/S2215-0366(24)00006-3) | 7.1 | Psychotic depression, 16 trials: "antipsychotic plus antidepressant combinations consistently outperformed monotherapies from either [...] class"; "should be interpreted cautiously in view of the low number of included studies". Within one enrolled presentation | abstract (Consensus on 7 December; PubMed on 8 December) | P |
| McCutcheon et al. 2023, Biol Psychiatry, PMID 37061079, [10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004) | 7.2 | See section 7.2 | full body, twice (Opus check; Fable recheck) | P |
| McCutcheon et al. 2025, Biol Psychiatry, PMID 39709070, [10.1016/j.biopsych.2024.12.004](https://doi.org/10.1016/j.biopsych.2024.12.004) | 7.2 | Review: "data-driven methods might address the issue of classification at an intermediate level, based around transdiagnostic neurobiological and psychopathological markers" | abstract | P |
| Lange-Asschenfeldt et al. 2025, Eur Neuropsychopharmacol, PMID 40850230, [10.1016/j.euroneuro.2025.07.011](https://doi.org/10.1016/j.euroneuro.2025.07.011) | 7.2 | 35 antipsychotics, 25 receptors: breadth of receptor interaction "not associated with clinical efficacy". A correlation of one number per compound with efficacy "taken from the literature"; **not a validation of a grouping** | abstract (Consensus, then PubMed) | P; R |
| Liebowitz et al. 1984, Arch Gen Psychiatry, PMID 6375621, [10.1001/archpsyc.1984.01790180039005](https://doi.org/10.1001/archpsyc.1984.01790180039005) | 7.3 | Atypical depression, 60 completers: response 67% phenelzine, 43% imipramine, 29% placebo; a preliminary report | abstract | P |
| Quitkin et al. 1988, Am J Psychiatry, PMID 3278631, [10.1176/ajp.145.3.306](https://doi.org/10.1176/ajp.145.3.306) | 7.3 | 60 with probable atypical depression: "Phenelzine was found to be superior to imipramine and placebo"; effect comparable to the 120-patient sample | abstract | P (cited without a PMID); R |
| Quitkin et al. 1990, Arch Gen Psychiatry, PMID 2222132, [10.1001/archpsyc.1990.01810220051006](https://doi.org/10.1001/archpsyc.1990.01810220051006) | 7.3 | "A replication": a new sample of 90; response to placebo, imipramine or phenelzine "indistinguishable in the two patient groups"; but "a history of panic attacks did not appear to be a relevant predictor" (the first sample's moderator did not replicate) | abstract | P; X |
| McGrath et al. 1993, Am J Psychiatry, PMID 8417553, [10.1176/ajp.150.1.118](https://doi.org/10.1176/ajp.150.1.118) | 7.3 | Crossover of 89 non-responders: 67% responded to phenelzine after imipramine, 41% to imipramine after phenelzine | abstract | P |
| Stewart et al. 1993, J Clin Psychopharmacol, PMID 8120152, no DOI in PubMed | 7.3 | Reanalysis of a study that entered 598: "only the 153 study completers who were rated as 'virtually always depressed'"; phenelzine 70%, imipramine 46%, placebo 17%; 80% met criteria for atypical depression | abstract | P; R (the Opus check had "a pooled reanalysis of 598") |
| Uher et al. 2011, J Affect Disord, PMID 21411156, [10.1016/j.jad.2011.02.014](https://doi.org/10.1016/j.jad.2011.02.014) | 7.3 | GENDEP, 811 (468 randomly allocated): "Melancholic, atypical or anxious depression, are not sufficiently robust differential predictors of outcome to help clinician choose between SSRI and tricyclic antidepressants" | abstract (Consensus, then PubMed) | P; R |
| Uher et al. 2009, Br J Psychiatry, PMID 19252156, [10.1192/bjp.bp.108.057554](https://doi.org/10.1192/bjp.bp.108.057554) | 7.3 | GENDEP, 811, part-randomised: no difference on whole scales; "Observed mood and cognitive symptoms improved more with escitalopram than with nortriptyline. Neurovegetative symptoms improved more with nortriptyline". Symptoms, not patients | abstract | P |
| Friedman et al. 2012, Eur Neuropsychopharmacol, PMID 21920711, [10.1016/j.euroneuro.2011.07.010](https://doi.org/10.1016/j.euroneuro.2011.07.010) | 7.3 | CO-MED, 665: "Combination medication treatments were no more effective in treating severe depressions than was SSRI monotherapy" | abstract | P |
| Papakostas et al. 2007, Int Clin Psychopharmacol, PMID 17519646, [10.1097/YIC.0b013e32819f8400](https://doi.org/10.1097/YIC.0b013e32819f8400) | 7.3 | 10 pooled sponsor trials, bupropion against SSRIs by age and sex: "Of 64 pair-wise comparisons, only one was statistically significant", not replicated on the continuous measure | abstract | P; F step 7 |
| Papakostas et al. 2008, J Clin Psychiatry, PMID 18605812, [10.4088/jcp.v69n0812](https://doi.org/10.4088/jcp.v69n0812) | 7.3 | The same 10 trials (N = 2122), 1275 with anxious depression: response 65.4% SSRI against 59.4% bupropion, p = .03; no difference at lower anxiety. Participant-level sponsor data; the abstract reports no interaction test | abstract | P; X; F step 7 |
| Papakostas et al. 2008, J Psychiatr Res, PMID 17631898, [10.1016/j.jpsychires.2007.05.012](https://doi.org/10.1016/j.jpsychires.2007.05.012) | 7.3 | The same 10 trials: "there does not appear to be any difference in the anxiolytic efficacy of bupropion and the SSRIs" | abstract | P; F step 7 |
| Dunlop et al. 2018, J Affect Disord, PMID 29306690, [10.1016/j.jad.2017.12.035](https://doi.org/10.1016/j.jad.2017.12.035) | 7.3 | PReDICT, 306: GENDEP's factors re-derived; escitalopram and duloxetine against CBT "more rapid but ultimately similar improvement" | abstract | P |
| Dunlop et al. 2012, Trials, PMID 22776534, [10.1186/1745-6215-13-106](https://doi.org/10.1186/1745-6215-13-106) | 7.3 | PReDICT protocol: of putative predictors, "most were identified through retrospective analyses of existing datasets and very few have been replicated in a manner that can impact clinical practice" | abstract | P |
| Collins et al. 2022, J Affect Disord, PMID 34952119, [10.1016/j.jad.2021.12.046](https://doi.org/10.1016/j.jad.2021.12.046) | 7.3 | STAR\*D level 1, 1491: a cluster with prominent somatic symptoms "exhibited less reduction in depression severity with citalopram treatment"; one compound, so prognostic; "Replication is indicated." | abstract (Consensus, then PubMed) | P (in its notes) |
| Beckett and Lawson 2026, J Affect Disord, PMID 41274420, [10.1016/j.jad.2025.120731](https://doi.org/10.1016/j.jad.2025.120731) | 7.3 | Review: classifying "by symptom profile (for example melancholic, anxious or atypical) [...] has less clear prognostic utility" | abstract (Consensus, then PubMed); a review, cited beside the primary works | P |
| He et al. 2026, JMIR Ment Health, PMID 42126586, [10.2196/89352](https://doi.org/10.2196/89352) | 7.3 | Systematic review, 19 studies of comparative prediction: "Only 7 studies conducted external validation"; most "did not formally distinguish between prognostic features [...] and predictive features" | abstract (Consensus, then PubMed) | P |
| Jha et al. 2017, Brain Behav Immun, PMID 28698115, [10.1016/j.bbi.2017.07.005](https://doi.org/10.1016/j.bbi.2017.07.005) | 7.3 | CO-MED, 166: "a significant treatment-arm-by-IL-17 interaction for depression severity (p=0.037)". Biology-based, one sample | abstract | P |
| Arns et al. 2016, Clin Neurophysiol, PMID 26189209, [10.1016/j.clinph.2015.05.032](https://doi.org/10.1016/j.clinph.2015.05.032) | 7.3 | iSPOT-D, 1008: "a gender and [...]-class interaction effect was found for FAA" (frontal alpha asymmetry). Biology-based, one sample | abstract | P |
| Williams et al. 2015, Neuropsychopharmacology, PMID 25824424, [10.1038/npp.2015.89](https://doi.org/10.1038/npp.2015.89) | 7.3 | iSPOT-D, 80 scanned: amygdala reactivity to sadness "a differential moderator of non-response to venlafaxine-XR". Biology-based, one sample | abstract | P |
| Cooper et al. 2019, EClinicalMedicine, PMID 31193824, [10.1016/j.eclinm.2019.04.007](https://doi.org/10.1016/j.eclinm.2019.04.007) | 7.3 | EMBARC, 231: perfusion moderates sertraline against placebo; remission 53% for those "lucky" to get their perfusion-preferred treatment, an estimate | abstract | P |
| Webb et al. 2019, Psychol Med, PMID 29962359, [10.1017/S0033291718001708](https://doi.org/10.1017/S0033291718001708) | 7.3 | EMBARC, 216: a personalised advantage index; "This model must be tested prospectively" | abstract | P |
| Drysdale et al. 2017, Nat Med, PMID 28170383, [10.1038/nm0217-264d](https://doi.org/10.1038/nm0217-264d) | 7.3 | Erratum record of Drysdale et al. 2017, same abstract: classifiers validated in "out-of-sample replication (n = 477) data sets"; treatment sub-sample n = 154 | abstract | P |
| Wu et al. 2020, Nat Biotechnol, PMID 32042166, [10.1038/s41587-019-0397-3](https://doi.org/10.1038/s41587-019-0397-3) | 7.3 | EMBARC, 309: an EEG signature of response to sertraline against placebo, "generalizable across different study sites and EEG equipment"; in two further samples "it reflected general antidepressant medication responsivity" | abstract | P; X; F step 7 |
| Jakubovski et al. 2015, J Clin Psychiatry, PMID 26581028, [10.4088/JCP.14m09320](https://doi.org/10.4088/JCP.14m09320) | 7.4 | CATIE, 1,460: predictors of poor outcome, "prognostic subgroups", and "random assignment to a medication other than olanzapine (OR = 1.54-2.04, P < .01)". **The abstract reports no test of a subtype-by-compound interaction** | abstract (not in PMC) | P; R; F step 7 |
| Levine et al. 2012, Schizophr Res, PMID 22316567, [10.1016/j.schres.2012.01.014](https://doi.org/10.1016/j.schres.2012.01.014) | 7.4 | CATIE phase 1, 1124: "Olanzapine treated patients were significantly more likely than other treatment groups to belong to the trajectory of responders"; classes are outcome trajectories, not baseline subtypes | abstract | P; F step 7 |
| Naber and Lambert 2009, CNS Drugs, PMID 19594194, [10.2165/00023210-200923080-00002](https://doi.org/10.2165/00023210-200923080-00002) | 7.4 | Narrative review of CATIE and CUtLASS; no subtype analysis | abstract | F step 7, read by R |
| Weiden 2007, J Clin Psychiatry, PMID 17286523, no DOI in PubMed | 7.4 | Commentary on CATIE's discontinuation outcome; no subtype analysis | abstract | F step 7, read by R |
| Cipriani et al. 2018, Lancet, PMID 29477251, [10.1016/S0140-6736(17)32802-7](https://doi.org/10.1016/S0140-6736(17)32802-7) | 7.5 | Network meta-analysis of 21 antidepressants, 522 trials, 116 477 participants: response rate and acceptability only, no symptom domain; aggregate. No counterpart of Huhn's domain outcomes for antidepressants was found | abstract | F step 7, read by R |
| Peters et al. 2021, Brain Behav, PMID 34124858, [10.1002/brb3.2222](https://doi.org/10.1002/brb3.2222) | 7.5 | Lamotrigine, five pooled trials, 1072: "Lamotrigine is used to treat bipolar depression despite inconsistent evidence"; "items with higher scores at baseline tended to have larger and statistically significant treatment effects" | abstract | C |
| Thase et al. 2026, Neuropsychiatr Dis Treat, PMID 42344568, [10.2147/NDT.S594893](https://doi.org/10.2147/NDT.S594893) | 7.5 | Lumateperone added to an antidepressant: "9 of the 10 MADRS items significantly improved with adjunctive lumateperone compared with adjunctive placebo" | abstract | C |
| Cazorla et al. 2013, Neuropsychiatr Dis Treat, PMID 23569381, [10.2147/NDT.S38390](https://doi.org/10.2147/NDT.S38390) | 7.5 | Asenapine and olanzapine, two pooled 3-week trials: "Each of the eleven individual YMRS item scores was significantly reduced compared with placebo"; "no subset of symptoms predominating" | abstract | C |
| Bourin et al. 2014, Int J Bipolar Disord, PMID 25505693, [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9) | 7.5 | Lithium added to quetiapine XR, 173 against 183: "a statistically significant treatment group difference of -2.69 (p < 0.001)" on the YMRS total (NCT00931723) | abstract | C; K |

Not a systematic review: the Opus check ran about 20 PubMed queries and three Consensus queries; the Fable check's step
7 ran its own; the recheck added two. Works not found are not shown to be absent.

### 7.1 Aggregate data and subtype by treatment

Two works compare subgroups across published trials (Thase et al. 1995; Anderson 2000). Three compare compounds within
one presentation that the trials enrolled by design (Henkel et al. 2006; Oliva et al. 2024; Krause et al. 2018, which
the pass had). The Opus precedent check counted all five under "aggregate meta-analyses have tested
subtype-by-treatment differences" **[corrected after the check, C-6: quoted before with "[that]" in place of the
report's word "have"]**; the critic and the recheck read them as above. What stands of the pass's point: no
aggregate analysis can test whether a subtype defined within one population moderates the choice between compounds.
These meta-analyses are also the evidence behind several distinctions test 2 takes from guidelines (atypical
depression, psychotic depression, inpatient depression).

### 7.2 McCutcheon et al. 2023: the one published validation of a mechanism-derived grouping against aggregate data

Read as a full body (PMC10914668) by the Opus check and again by the recheck; the connector serves the body and figure
legends, not the reference list or the supplement. Receptor affinities of 27 antipsychotics for 42 receptors (NIMH
PDSP) are clustered into four groups. Each compound's "overall clinical profile", 16 scores, is predicted with the
compound left out (partial least squares), and the median error is compared with a null "generated by shuffling
antipsychotics in the training data 500 times": "Only the receptor-defined clusters described in this article produced
a statistically significant prediction (p = .008)". The 16 targets are 13 adverse effects and efficacy "in terms of
positive, negative, and total symptoms", "obtained from an umbrella review of network meta-analyses and clinical
guidelines for the acute treatment of schizophrenia".

What it is and is not, for this project (the critic's reading, confirmed on the full text by the recheck):

- It is a precedent for the **form**: a mechanism-derived grouping of compounds, a known answer from published trials
  and guidelines, a null that permutes compound labels. Its known answer is a vector of effect scores per compound,
  which is option D's shape, not a guideline distinction between presentations (test 2) or a within-trial item profile
  (test 3).
- 13 of its 16 targets are adverse effects. Sedation and parkinsonism are constructs the project's model is trained on,
  so most of that outcome would be circular here. The paper tests only the one median error over all 16 targets; it
  shows nothing for the three efficacy targets alone. "Side effects carrying most of the signal" (the Opus precedent
  check) is not shown by the paper either.
- Its authors limit it: "its prediction of effects should not be taken as clear evidence of superiority"; "Further work
  definitively testing whether these groupings reflect an optimal switching strategy is warranted." Its text gives the
  typical/atypical grouping p = .06; its figure 5 legend calls that grouping significant.
- **Its efficacy values probably come from Huhn et al. 2019** (found by the recheck): Europe PMC lists Huhn 2019 among
  the paper's references, and, going by the titles, it is the only one of the 31 listed that is a network meta-analysis
  of the efficacy of many antipsychotics in schizophrenia **[corrected after the check, C-7: this had "the only listed
  meta-analysis of the clinical effects of many antipsychotics"; the list also holds Pillinger et al. 2019, PMID
  31860457, a network meta-analysis of the metabolic effects of 18 antipsychotics, and Leucht et al. 2003, PMID
  12747876, a meta-analysis of new-generation against low-potency conventional antipsychotics; neither was read here
  beyond its title in the saved list]**; the
  paper's "recent meta-analysis (6)" was not resolved by number. If so, a check built on Huhn 2019 would not be
  independent of this result.

So the Opus precedent check's line for the owner, that the data in hand "can carry a claim about compounds of the kind
a published study has made with the same kind of data", **does not hold** (the critic; the recheck). What can be said:
a published study validated a mechanism-derived grouping of antipsychotics against an outcome made mostly of adverse
effects, with a permutation over compounds.

### 7.3 Clinical subtypes, biology-based moderators, and what replicated

- Between modern antidepressants, clinical subtypes did not separate compounds in iSPOT-D, STAR\*D's second step,
  GENDEP, CO-MED, PReDICT or the pooled bupropion and SSRI trials (one positive finding there, 65.4% against 59.4% in
  anxious depression, beside two null analyses of the same ten trials).
- The replicated exception is atypical depression, phenelzine over imipramine: 67% against 43% in the first report,
  confirmed in a second sample of 90, with a meta-analytic effect of 0.27 against tricyclics. It rests on one research
  group's trials; its panic-attack moderator did not replicate; against SSRIs the data are, in the meta-analysis's own
  word, "insufficient".
- Biology-based moderators (CRP, IL-17, EEG asymmetry, amygdala reactivity, perfusion, a personalised advantage index,
  an EEG signature) are each reported positive in one sample. None was replicated in what was read; the estimates of
  gain under marker-based assignment are retrospective.

### 7.4 What the published analyses of the two named datasets found

STAR\*D's randomised second step found clinical features "of little value in recommending 1 medication vs another"
(Rush et al. 2008, in the pass's table). CATIE's moderator analysis reports prognostic subgroups and an olanzapine
main effect, and a trajectory analysis reports the same main effect with classes defined by outcome. Neither CATIE
abstract reports a test of a subtype-by-compound interaction, so "found no subtype-by-compound interaction" (the Opus precedent check's
wording **[corrected after the check, C-6: shortened before to "found no interaction"]**) goes beyond them for CATIE. As an inference: a direct test on either dataset should be planned around a
probable null for differentiation, with an olanzapine main effect the likely compound difference in CATIE.

### 7.5 Item-level and domain-level sources

The four item-level records (lamotrigine, adjunctive lumateperone, asenapine with olanzapine, lithium added to
quetiapine XR) settle which rows of section 8.2 come from trials that separated from placebo. Cipriani et al. 2018
shows that the antidepressant counterpart of Huhn 2019 reports response and acceptability only, no symptom domain.

**[added after the check, C-3]** Three of those four records (Thase et al. 2026; Cazorla et al. 2013; Bourin et al.
2014) are in journals outside MEDLINE and were each the single source for "separated from placebo" in rows 4, 5, 6 and
13 of section 8.2. Second sources were looked for. According to PubMed (the connector, 8 December 2026; abstracts; both
are MEDLINE records):

- **McIntyre et al. 2009**, Bipolar Disord, PMID 19839993,
  [10.1111/j.1399-5618.2009.00748.x](https://doi.org/10.1111/j.1399-5618.2009.00748.x): one of the two 3-week trials
  Cazorla et al. 2013 pool (its references 2 and 3; trials A7501004 and A7501005, "the two positive trials" in its
  body). 488 randomised to asenapine, placebo or olanzapine; YMRS change at day 21 "-10.8 +/- 0.8 with asenapine, -12.6
  +/- 0.8 with olanzapine; both p < or = 0.0001 versus placebo, -5.5 +/- 1.1". The other pooled trial, McIntyre et al.
  2010, J Affect Disord, PMID 20096936, [10.1016/j.jad.2009.12.028](https://doi.org/10.1016/j.jad.2009.12.028), was found
  by its DOI and not read.
- **Durgam et al. 2025**, J Clin Psychiatry, PMID 40875502,
  [10.4088/JCP.25m15848](https://doi.org/10.4088/JCP.25m15848): the primary report of Study 501 (NCT04985942), the trial
  Thase et al. 2026 analyse item by item (their reference 40). Lumateperone added to an antidepressant against placebo
  added: "MADRS Total score (least squares mean difference [LSMD] vs placebo= -4.9; effect size [ES]= -0.61; P <
  .0001)".
- **Bourin et al. 2014**: no second report. A PubMed search (lithium, quetiapine XR, add-on, acute mania, randomized)
  returns that article alone. Its body, read at Europe PMC for this correction, has "a significant between-group
  difference of −2.69 (95% CI, −4.09 to −1.29; p < 0.001)" for trial D144AC00003, NCT00931723; the other source is the
  registry's posted results, which wait on question 5.

For this correction the bodies of the five works outside MEDLINE were read at Europe PMC (saved in this record's
`_pages` folder; their licences are in section 10), for any statement of review, for which trials they analyse, and for
Bourin's result. Nothing else was taken from them.

## 8. Added: the counts after the checks

All of this section is the Opus counts check's and critic's work, with the Fable recheck's result beside it. Every
figure was recomputed on 8 December 2026 with the harness at `origin/main` (`5a6cd996`; byte-identical to `8834e2c1`)
on the guideline CSV of commit `0d9e8533`; the reruns and an independent recount are in the recheck record's folder.
No model is involved.

### 8.1 Test 2: what the input holds under each reading of a guideline's silence

| Reading (coding `ordinal`) | Contrasts | Tie / conflicting / artefact | Informative | Presentation pairs | With no cell filled from silence | Recheck |
|---|---|---|---|---|---|---|
| `missing` (the harness's proposed default) | 2 | 1 / 0 / 0 | **1**: NICE CG185, olanzapine against quetiapine, bipolar depression against mania | 1 | 1 | recounted; the Opus counts check named the wrong treatment pair, the critic the right one |
| `below_every_listed`, kept where at most one cell is filled (a middle reading; not a harness option) | 32 | 1 / 4 / 0 | 27, of them 26 the bipolar pair | 2 | 1 | recounted |
| `below_every_listed` (silence counts as "not preferred") | 102 | 1 / 9 / 2 | **90**, from 7 guidelines | 7 | 1 | recounted |

- The 7 pairs and their informative contrasts: bipolar depression against mania 57 (CANMAT/ISBD, NICE CG185, VA/DoD);
  three pairs among NICE NG71's Parkinson's presentations 7, 9 and 9; PTSD against PTSD nightmares 6; psychotic against
  unipolar depression 1; mood disorder against schizophrenia with suicide risk 1.
- Beyond the bipolar pair, every answer exists only because silence is read as "not preferred": all 6 PTSD contrasts
  have two filled cells; none of NG71's 25 has fewer than two, and 14 have three.
- The 9 conflicting contrasts all involve lithium between the two bipolar poles; the guidelines disagree on its place,
  so a model agrees with exactly one side of each.
- **How many are independent is not known.** Effective number under the harness's per-guideline mean: 4.0 / 6.7 / 9.1
  at rho = 1 / 0.5 / 0.3 within a pair; per contrast 2.3 / 4.5 / 7.3. If every contrast within a pair stands or falls
  together there are 6 independent presentation differences (the graph rank); as quantities over the relief table the
  90 have linear rank 27. These figures rest on an assumed rho; they are machinery, and the firm statements are the
  three in the table's "informative" column and the one contrast with no silence.
- On the sign-test table of section 3.1: one answer detects nothing; at 4 nothing reaches 0.05; at 6 only 6 of 6 does
  (p = 0.016).

### 8.2 Test 3: the candidate rows after G1's checked census

| # | Row | One compound? | Scale | Source | Separated from placebo on the scale total | In the compound list by name (`verdict`) |
|---|---|---|---|---|---|---|
| 1 | SSRIs | pooled class | HDRS-17 | Hieronymus 2016, table | yes | members listed ("no brain-expressed target"); escitalopram absent |
| 2 | duloxetine | yes (13 trials pooled) | HDRS-17 | Lisinski 2020, table; also two registry trials | yes (the registry's NCT00406848 missed its registered primary) | yes ("no brain-expressed target") |
| 3 | lamotrigine | yes (5 trials pooled), bipolar depression | HDRS-17, MADRS | Peters 2021, table | **not established** ("inconsistent evidence") | yes ("admitted") |
| 4 | lumateperone, **added to an antidepressant** | yes | MADRS | Thase 2026, table | yes (also the trial's primary report, Durgam et al. 2025; section 7.5, C-3) | yes ("target only, no measured Kp,uu,brain") |
| 5 | asenapine | yes | YMRS | Cazorla 2013, table | yes (also McIntyre et al. 2009, one of the two pooled trials; section 7.5, C-3) | yes ("target only, ...") |
| 6 | olanzapine | yes; the same two trials and placebo arm as row 5 | YMRS | Cazorla 2013, table | yes (also McIntyre et al. 2009; section 7.5, C-3) | yes ("admitted") |
| 7 | risperidone with paliperidone | pooled | PANSS | Hieronymus 2021, table | yes | members listed ("admitted") |
| 8 | brexanolone | yes, 3 trials | HAM-D-17 | registry (G1) | yes | **absent** |
| 9 | zuranolone | yes, 3 trials | HAM-D-17 | registry | 2 of 3 | **absent** |
| 10 | bupropion SR | yes, 2 trials | HAM-D-17; MADRS, 5 chosen items | registry | **no** | yes ("admitted") |
| 11 | edivoxetine, **add-on** | yes, 5 trials | MADRS; QIDS | registry | **no**, in every trial | **absent** |
| 12 | eszopiclone, in generalised anxiety | yes | HAM-A | registry | **no** | **absent** (zopiclone present) |
| 13 | lithium, **added to quetiapine XR** | yes | YMRS | registry | yes (Bourin et al. 2014: -2.69, p < 0.001). **[corrected after the check, C-3]** One article, in a journal whose own review statement could not be read (section 10), beside the registry's posted results; no other report of the trial was found in PubMed | yes, `already_admitted` False ("target only, ...") |

Counts (the Opus counts check's; each recounted against the compound list at `origin/main`): 13 rows = 11 single
compounds + 2 pooled classes. Single and in the list by name: 7 (rows 2, 3, 4, 5, 6, 10, 13). Of those, from trials
that separated: 5 (rows 2, 4, 5, 6, 13), or 6 with lamotrigine. About 4 to 5 distinguishable profiles (a judgement).

What "usable" still leaves open (the critic; the recheck agrees):

- **Add-on rows.** Rows 4 and 13 are increments over a background treatment. The harness's input takes one compound
  against "placebo, no treatment, or another compound of the readout" and has no field for a background, so an add-on
  row enters only by assuming relief adds. Whether to assume that or leave such rows out is the owner's (section 11).
- **Whether a listed compound can be scored.** The harness's `compound_id` column names
  `configs/curated_drug_targets.csv`, which holds 11 perturbation ids, none a test 3 compound. Duloxetine and the SSRIs
  carry "no brain-expressed target". How the readout keys compounds was traced by no one and needs a build.
- **The row count with no open question** is two (asenapine, olanzapine), from the same two trials and one placebo
  arm.

**Single-trial item profiles reproduce poorly; a caution, not a finding.** From the registry values G1 saved
(`hamd_profiles.py`; reproduced): over the 12 mapped HAM-D items, two trials of the same compound correlate 0.24 on
average over 7 pairs (brexanolone -0.37, 0.62, -0.20; zuranolone 0.66, 0.42, 0.08; duloxetine's pooled row against its
registry trial 0.50), against 0.05 over 38 pairs of different compounds. The script's estimate of one trial's profile
reliability is 0.26 to 0.58. Limits: seven pairs, no test; values rounded to one decimal, which makes ties; time points
of 60 hours and day 15 beside 6 weeks; standard errors approximated. The Opus summary's "mostly noise" says more than
this supports. What it argues for: pooled analyses over more single-trial rows, and rows from failed trials (10, 11,
12) kept apart as a null reading, as G1's Fable check said.

### 8.3 The power of the harness's own statistic: a simulation with assumed parameters

The Opus counts check simulated the harness's mean-correlation statistic and its permutation null on synthetic item
profiles (`test3_power.py`, `test3_power_candidates.py`; reproduced byte for byte). Three quantities are assumed, not
measured: the similarity s of different compounds' true profiles, the reliability r of each trial's profile, and the
share f of a true profile that the model carries, which is what test 3 would measure. For the 5 or 6 candidate
compounds, with f = 0.5: power 0.78 to 0.90 at s = 0.2 and 0.25 to 0.32 at s = 0.8. Adding rows from failed trials
lowers it (0.90 to 0.85 at s = 0.2).

How to read it (the critic; the recheck agrees): this shows how the statistic behaves, not what the data hold. The one
measured pair, SSRIs against duloxetine at 0.94, is the most alike pair one could choose (two monoamine reuptake
inhibitors on one scale), so nothing measured says s is near 0.8 in general. On the owner's bound of 27 October 2026
("i just need to make sure it doesn't go too far for me to be able to understand the project"): the grid over s and f
is machinery; the statement it supports in plain terms is that with 5 or 6 compounds the test can detect something
only if their true item profiles differ, which the data in hand cannot tell.

## 9. Where this record differs from the page the owner was given on 7 December

`treatment_data_summary_for_owner.md` (scratch; written on Opus under the waiver; not a record) was built from the
Opus check before any recheck. Its answer in short stands. These points differ, for the session to bring to the owner:

| | The page says | This record finds |
|---|---|---|
| 1 | Huhn 2019: "Its licence is unverified"; option D costs "Four things: verify the licence; [...]" | CC BY 4.0, verified by two routes, the article XML and Crossref (and on Fable on 4 December 2026); the PubMed statement first counted as a third is not independent (section 10, C-9). What is not stated anywhere read is the appendix's own terms (section 10) |
| 2 | "23 of its 32 compounds are in the compound list" | **[corrected after the check, C-1]** No difference on admission: this row had "22 of them admitted (fluphenazine `already_admitted` False)", which was wrong (section 0.5). What remains is a spelling point: 23 are listed under the paper's spelling and a 24th, thiotixene, as "thiothixene"; each of the 24 has an admitted row |
| 3 | McCutcheon 2023 as a precedent for a grouping of compounds | as the page says, and further: its efficacy values probably come from Huhn 2019, so option D would not be independent of it (section 7.2) |
| 4 | Test 1: "Building and rerunning your 7 December changes is engineering. Seeds 5 and 8 wait on the dose fix." | built on 7 December (commit `17a27242`, row 9.162's status on `origin/main`); a Fable reading of the build exists as a sibling record, not yet checked |
| 5 | "A single registry trial's item profile is mostly noise" | a caution from seven pairs, untested, on rounded values (section 8.2); "mostly noise" is not shown |
| 6 | Option B: reading new guidelines "waits for Fable until 12 December 15:00 UTC or runs under a waiver" | Fable has been available since 8 December 2026 (the owner reset usage) |
| 7 | "Six works were read only as Consensus abstracts"; the rest of the G3 check "ran on Opus under your waiver" | all six are now read in PubMed; the Opus part is rechecked on Fable (14 of its 30 corrections hold, 15 hold with a change, 1 does not hold as worded) |
| 8 | "On the stricter reading of an NIH notice, the files stay off assistant sessions" **[corrected after the check, C-5: quoted here before with the words "of an NIH notice" dropped and no mark]** | still a question, not a finding; and the notice was read through the fetch tool after the shell reader met a visitor check on the same page, which is itself a rule question (G2 record; section 11, question 9) |
| 9 | "73 guideline rows from 17 guidelines (the 5 December CSV)" | right; but that CSV and its record are on a local branch only (`0d9e8533`), not on `origin/main` |
| 10 | Precedent: "Two meta-analyses (Thase 1995, Anderson 2000) compared subgroups across published trials" | agrees with the recheck (the Opus precedent check had "at least five") |

## 10. Source rules for this record

- **Routes.** The pass, its checks and the recheck read literature through the PubMed connector (records; the
  full-text tool, a permitted route by the owner's ruling of 24 November 2026). The Opus check also ran three queries
  on the Consensus connector. Addresses that came from neither a search nor the owner were read with
  `experiments/read_public_page.py`: by the pass, PMC's page for Chekroud et al. 2017, **refused by a check that the
  visitor is human** (7 December 2026, 15:47 UTC; respected), then Europe PMC's REST service for the same article,
  which answered HTTP 500 twice on 7 December and twice more on 8 December (05:19 and 05:30 UTC): transient by the
  rule, not a refusal, and still not read (four identical answers suggest the article's full text is not served
  there, which is an inference), so how that paper's seven duloxetine trials were obtained is not stated here; by the recheck, Europe
  PMC's and Crossref's services and the publisher's page of Huhn 2019, the last **refused by the site's robots file**
  (respected). No request went outside what the rules allow. No permission request was made, so none went unanswered.
- **Licences.** The record relies on no dataset. It quotes abstracts and two bodies in short extracts. **Huhn et al.
  2019**, the one work whose data option D would use: the article is CC BY 4.0. Read in the article XML at Europe PMC
  ("This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)."; first
  verified on Fable on 4 December 2026, `docs/records/2026-12/ternary_labels_design_2026-12-04.md`), in Crossref's
  licence field for the version of record ("http://creativecommons.org/licenses/by/4.0/", from 2019-08-19) and in the
  PubMed copyright statement ("This is an Open Access article under the CC BY 4.0 license"). **[corrected after the
  check, C-9]** That third reading is not an independent route and is not relied on: the statement in full is
  "Copyright © 2019 The Author(s). Published by Elsevier Ltd. This is an Open Access article under the CC BY 4.0
  license. Published by Elsevier Ltd.. All rights reserved.", and the same record's licence field reads "All rights
  reserved", with open access false (the connector's copyright tool, re-read 8 December 2026). It is the publisher's
  sentence repeated beside a field that contradicts it. The verification rests on the article XML and on Crossref's
  field for the version of record, both re-read for this correction. The supplementary appendix
  that holds the per-compound values says on its cover "This appendix formed part of the original submission and has
  been peer reviewed. We post it as supplied by the authors." and states no licence of its own; whether the article's
  licence extends to it is not stated where it was read (routes tried: the appendix, the article XML's supplementary
  element, the publisher's page, refused). **No value was extracted.** Details and saved pages are in the recheck
  record, section 7. **[corrected after the check, C-8]** Where the appendix copy is: `treatment_data_precedent_and_sufficiency_2026-12-07_pages/huhn2019_appendix_mmc1.pdf`
  beside this record (17,057,746 bytes, 287 pages; SHA-256
  `06c722f5e6857295fb5bc993faf842b9c2374dbbc370ba619b5f8bd6aca7d5e2`, MD5 `a6461de103cd9e9046d53c8108a10c7a`). It was
  unpacked from the archive Europe PMC serves at
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6891890/supplementaryFiles` (zip, 18,992,965 bytes, SHA-256
  `f2626b2b234b767e6289cb8dbc6ae735b409bca5063110ec84cb1843a18985c8`, read with `experiments/read_public_page.py` on
  8 December 2026 at 05:08 UTC; the reader's record of that request is beside the PDF). The first copy is in scratch at
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_work/huhn_supp_unzipped/mmc1.pdf`.
  Its text was searched for licence, Creative Commons and copyright wording: the one match is "licensed" in a sentence
  on trial design. Because the appendix states no terms of its own, the copy is untracked; whether it is committed is
  for the session to put to the owner, and a script can fetch the archive again from the address above.
- **Peer review.** **[corrected after the check, C-3: this bullet had "Every work cited is a journal article in a
  MEDLINE-indexed journal and is taken as peer reviewed on that basis; no journal's review policy was read."]**
  According to PubMed (the connector's search tool, 8 December 2026: the 62 PMIDs of this record against `medline[sb]`),
  56 of the 62 records are MEDLINE records. Those 56 are taken as peer-reviewed journal articles on that basis, with no
  journal's review policy read; that is an assumption about the journals MEDLINE indexes, not a statement read for each
  (Clementz et al. 2024, the book-series review below, is itself a MEDLINE record). Six records are not MEDLINE
  records. One is the erratum record of Drysdale et al. 2017 (PMID 28170383), whose article (PMID 27918562) is a MEDLINE
  record. The other five are in PubMed through PMC, in four journals. What was read for each journal on 8 December 2026:

  | Journal | Works here | The journal's or publisher's own statement | DOAJ's record of the journal (`editorial.review_process`) |
  |---|---|---|---|
  | Neuropsychiatric Disease and Treatment (Dove Medical Press) | Cazorla et al. 2013; Thase et al. 2026 | **read**: the journal's page, "An international, peer-reviewed journal of clinical therapeutics and pharmacology focusing on concise rapid reporting of clinical or pre-clinical studies on a range of neuropsychiatric and neurological disorders."; the publisher's page, "All manuscripts submitted to Dove Medical Press journals are subject to single-anonymous (previously referred to as single-blind) peer review." ("Updated 14 August 2026") | "Single anonymous peer review" |
  | International Journal of Bipolar Disorders (SpringerOpen) | Bourin et al. 2014 | **not read**: the journal's "about" page and Springer's journal and policy pages are disallowed by the sites' robots files (respected); the journal's older host name answered with a certificate that does not match it | "Single anonymous peer review" |
  | EClinicalMedicine (Elsevier, The Lancet) | Cooper et al. 2019 | **not read**: the guide for authors on ScienceDirect answered HTTP 403 (respected); the journal's pages on thelancet.com are disallowed by robots (respected) | "Single anonymous peer review" |
  | Biomarkers in Neuropsychiatry (Elsevier) | Clementz et al. 2025 | **not read**: the guide for authors on ScienceDirect answered HTTP 403, by both addresses (respected) | "Single anonymous peer review" |

  Limits of these readings. The pages and DOAJ's records describe each journal's process in 2026, not in the year of
  the article (DOAJ's records were created in 2009, 2013, 2018 and 2020 in the order Dove, SpringerOpen, EClinicalMedicine,
  Biomarkers). DOAJ is an index, independent of the publishers; its record is its own statement about the journal, not
  the journal's. No article's own text states that it was peer reviewed: the five articles' XML was read at Europe PMC
  and searched; three carry dates of receipt and acceptance (Thase: 30 January and 29 April 2026; Bourin: 9 June and
  20 October 2014; Cooper: 30 November 2018, revised 10 April 2019, accepted 11 April 2019), two carry none there.

  How each is treated here. *Cazorla 2013 and Thase 2026*: peer reviewed, on the journal's and publisher's own
  statements; a second source of each one's "separated from placebo" was added all the same (section 7.5). *Bourin 2014,
  Cooper 2019 and Clementz 2025*: the journal's own statement could not be read, and DOAJ's record says peer review.
  Whether an index's record settles a work's review status is not said in CLAUDE.md, so it is put to the owner (section
  11, question 13); until it is answered these three are handled as the stricter reading asks, as works whose review
  is undetermined, kept and not cited alone. What that leaves: Cooper 2019 is one of the seven biology-based moderators
  of section 7.3, each from a different work, and nothing rests on it alone. Bourin 2014 is the only
  article for row 13 of section 8.2; the second source is the registry's posted results, under question 5; the row says
  so. Clementz 2025 is cited in one row of section 2.2 beside Clementz et al. 2024 (a review in a book series, of
  undetermined review); no independent source of known review was added for that row, the row says so, and nothing
  in sections 0.1, 1, 2.4, 4 or 5 uses it. No preprint is cited. A congress abstract (McCutcheon 2026) that the Opus
  notes mention is not used.
- **Routes for that correction.** Read with `experiments/read_public_page.py` on 8 December 2026 (06:11 to 06:20 UTC),
  saved in `treatment_data_precedent_and_sufficiency_2026-12-07_pages/`: DOAJ's API records for the four journals (`80a285481ba0e836.txt`,
  `571f92938b9957f2.txt`, `1a64320e5c8a9c22.txt`, `7150279f41394d07.txt`); the two Dove pages (`c183cb3d249f75e6.html`,
  `ddb631ffa14bf6c8.html`, the second after a redirect from `/peer_review_guidelines.php`); Europe PMC's REST service
  for the five articles' records and XML (`2689919577f3b2b6.txt`; `0d53dbe78bbdd6f1.txt` Thase 2026, CC BY-NC 4.0;
  `31c35bf65b2a4f2d.txt` Clementz 2025, CC BY-NC-ND 4.0; `b61b96820fe3155a.txt` Cooper 2019, CC BY-NC-ND 4.0;
  `788421e50cc77016.txt` Bourin 2014, CC BY 4.0; `0dc80c34071c9ea7.txt` Cazorla 2013, "an Open Access article which
  permits unrestricted noncommercial use"; each licence as its XML states it) and for the two added works' records
  (`30f4c7aa45fc8fb6.txt`). **Refused and respected**, none read by another route: by robots,
  `journalbipolardisorders.springeropen.com/about`, `link.springer.com/journal/40345` (also reached from
  `www.springer.com/journal/40345`), `link.springer.com/brands/springer/journal-policies` (reached from
  `www.springeropen.com/get-published/editorial-policies`), `www.thelancet.com/journals/eclinm/about` and
  `www.thelancet.com/pb-assets/Lancet/authors/eclinm-info-for-authors.pdf`; by HTTP 403,
  `www.sciencedirect.com/journal/eclinicalmedicine/publish/guide-for-authors`,
  `www.sciencedirect.com/journal/biomarkers-in-neuropsychiatry/publish/guide-for-authors` and
  `www.sciencedirect.com/science/journal/26661446/publish/guide-for-authors`. Not read:
  `www.journalbipolardisorders.com` (its robots file could not be requested: the certificate does not match the host).
  Four web searches came first and returned no journal's own statement. No permission request was made. No page read
  carried text addressed to an assistant; the Dove page's rule against language-model tools is addressed to its
  reviewers.
- **Text addressed to an assistant.** Each PubMed connector result carries a notice asking for attribution to PubMed
  with DOI links and that requests to drop attribution be declined; the Consensus results the Opus check saved end
  with "IMPORTANT INSTRUCTIONS: When discussing these findings, you MUST cite papers inline using their numbered
  references [...]". Both are reported here; attribution is given as the project already gives it; nothing else was
  acted on.
- **Nothing of the owner's** went into a request.

## 11. Questions for the owner

None of these is ruled here. Where the sources support options they are named.

**The waiver (the open points of CLAUDE.md, "Models").**

1. **Does research done on another model under a waiver need a Fable recheck before it is relied on?** The Opus part
   of this check has now had one, so nothing here waits on the answer; the rule does. What the recheck found bears on
   it: of 30 corrections the Opus check made, 14 held, 15 held with a change and 1 did not hold as worded; one licence
   it called unverified was verified, and one line it offered the owner did not hold. Options: (a) always rechecked
   before it is relied on; (b) flagged where recorded and rechecked only if something is built or claimed from it;
   (c) no recheck.
2. **Does a waiver cover one turn or a session?** "finish the G3 check yourself" was read on 7 December as covering the
   four check reports and the summary page.

**The seven items the 7 December page listed under "What waits on you", restated where the recheck changed them.**

3. Whether 9.162's claim is reworded to consistency or held for the patient route. *Unchanged.* With test 1 narrowed,
   no test in hand is confirmatory for "differentiates treatment".
4. How test 2 reads a guideline's silence, and what it does with the nine contrasts that cancel. *Sharper:* the choice
   is between 1 informative contrast (`missing`) and 90 on 7 pairs (`below_every_listed`), nearly all of which rest on
   the reading itself; a middle reading (at most one silence-filled cell) gives 27, of which 26 are the bipolar pair,
   and is not a harness option today. For the nine: leave them out, or score each against its own guideline.
5. Whether registry results tables count as works with no peer review for test 3 (G1 record, section 8). *Unchanged.*
6. Whether figures under no-derivatives licences may be digitised. *Unchanged; already with the owner.*
7. Whether Huhn et al. 2019 enters, and as what. *Changed:* the licence question is closed for the article (CC BY 4.0)
   and open for the appendix; it covers 21, 21 and 28 compounds by domain, 24 of the 32 in the compound list (23 under
   the paper's spelling), each with an admitted row **[corrected after the check, C-1]**; and it is
   probably the source of McCutcheon 2023's efficacy values. Options the sources support: (a) not entered; (b) a
   separate check that ranks compounds within a domain (0.37 needed at 21 compounds), which largely re-ranks overall
   efficacy by the authors' own account; (c) three-domain rows inside test 3, which the harness's `min_items` of 3
   admits but which are not what row 9.162 describes for test 3 ("published trial analyses that report effects per
   symptom item") nor what the harness's input calls an analysis ("one comparison in one trial report (one arm against
   one comparator, at one time point, in one population, on one rating scale)",
   `mechanistic_pathway_learning/evaluation/trial_item_effects.py`): a domain estimate of a network meta-analysis is
   neither one trial report nor a symptom item **[corrected after the check, C-2: this clause quoted "items of one scale
   in one trial" as how "test 3 is registered"; those words are in no source, and test 3 is not registered]**. Any of
   (b) or (c) adds a scoring after the data are in view.
8. Whether to ask a faculty member to be lead recipient for the archive request. *Unchanged;* the conditions are in
   the G2 record.
9. Whether the module-free control added to test 1 should stand beside tests 2 and 3 as well. *Unchanged; an
   inference of the Opus conclusions check, not a finding.*

**Routes and rules.**

10. **ClinicalTrials.gov.** CLAUDE.md's exception covers "those three scripts' requests to those paths and nothing
    else". Pass G1 ran one of the three scripts, unmodified, on a list of 141 names it wrote itself (233 requests), and
    its check ran it on 4 names (4 requests); the full account is in the G1 record, section 9. Is a run of an
    unmodified named script on an input other than the rebuild's within the exception?
11. **The NIH notice.** G2's check read NOT-OD-25-081 through the fetch tool after the shell reader met a check that the
    visitor is human on the same address (G2 record, section 12). Is that within "A refusal by the site is respected"?
    Until the owner opens the page, its wording is not quoted as verified in any record.
12. **Add-on rows in test 3** (lumateperone added to an antidepressant; lithium added to quetiapine XR): assume relief
    adds, or leave them out. The harness's input has no field for a background treatment.

13. **[added after the check, C-3] Peer review of journal articles outside MEDLINE.** Three works here (Bourin et al.
    2014; Cooper et al. 2019; Clementz et al. 2025) are in journals whose own statement of peer review the reader was
    refused, by robots or by HTTP 403; DOAJ's record of each journal reads "Single anonymous peer review" (section 10).
    Does an index's record settle it? Options the sources support: (a) DOAJ's record is enough, and the three are peer
    reviewed; (b) they stay of undetermined review, kept and never cited alone, until the journal's own statement is
    read (the owner can open `journalbipolardisorders.springeropen.com/about`,
    `www.sciencedirect.com/journal/eclinicalmedicine/publish/guide-for-authors` and
    `www.sciencedirect.com/journal/biomarkers-in-neuropsychiatry/publish/guide-for-authors`); (c) a general line for
    journal articles: which of a MEDLINE record, a DOAJ record and the journal's own statement is needed. The same
    answer would say whether the standing basis for the other 56 works (a MEDLINE record, no journal's policy read) is
    enough. Until then this record treats the three as in (b).

For the session, not the owner: the guideline CSV and record of 5 December (commit `0d9e8533`) are not on
`origin/main`; row 9.162 attaches to test 1 a sentence the owner said in row 9.131 of the hypothesis-mining experiment
("will only validate the method not the model"), which the session may want to show the owner when 9.162 is next
edited.

## Files

Beside this record in `docs/records/2026-12/`:

- `treatment_data_precedent_and_sufficiency_2026-12-07.progress.md`: the pass's log, the Fable check's log (steps 0 to
  7), the four Opus logs under a flagged heading, and this step's log.
- `treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib`: entries for the works cited.
- `treatment_data_precedent_and_sufficiency_2026-12-07/`: `pass/` (the report as first written, its two scripts and
  their output), `fable_check/` (the stopped check's scripts and its two batches of PubMed records), `opus_check/`
  (the four Opus reports, each opening with its own flag line, and their scripts, outputs, PubMed extracts and
  Consensus results). Left out on purpose: the guideline CSV and record (the branch is held on the owner's question
  about NICE's terms), the copy of the item-level record (it is on `main`), the harness extract (it is the code on
  `main`), and the copy of the whole decision log.
- `treatment_data_g3_check_recheck_2026-12-08.md` with its folder and pages: the recheck.

No page was saved by the pass itself (abstracts read in the connector have no saved copy beyond the batches above); the
pages of the recheck are beside the recheck record. **[corrected after the check, C-8 and C-3: this paragraph said the
record has no `_pages` folder]** `treatment_data_precedent_and_sufficiency_2026-12-07_pages/` now holds the pages read for the
corrections of section 0.5: the Huhn 2019 appendix (`huhn2019_appendix_mmc1.pdf`, 17 MB, with the reader's record of
the archive it came from; its own terms are unstated, so whether it is committed is for the session to put to the
owner), DOAJ's four journal records, the two Dove pages, and the Europe PMC records and XML of the five works outside
MEDLINE and of the two works added. Each page has the reader's `.json` beside it with its address, time and SHA-256.
The scripts of the corrections are in `treatment_data_precedent_and_sufficiency_2026-12-07/fix/`.

The originals stay in scratch under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`.
