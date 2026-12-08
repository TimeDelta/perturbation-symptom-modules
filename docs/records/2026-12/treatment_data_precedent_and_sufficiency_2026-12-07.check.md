# Independent check of `treatment_data_precedent_and_sufficiency_2026-12-07.md` (8 December 2026)

**Model.** Fable 5.2 (`claude-fable-5-2`), as this session's system prompt states; no fallback. **Verdict: fix.** Four
findings are blocking and each can be repaired in the record; nothing found makes the record's answer unsound. This
check wrote only this report and its progress log (`...check.progress.md`); it changed nothing else. No number here was
measured on any graph, release, build or model. Working files (my own PubMed copies, scripts and outputs) are in scratch
at `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_G3_check_work/`.

According to PubMed: every literature record below was re-read through the PubMed connector on 8 December 2026; DOIs
are those the record gives beside each PMID, which match PubMed's for all 62.

## 1. What was checked, and how

| Check | How | Result |
|---|---|---|
| The 62 works exist with the PMID, DOI, journal, year and first author given | all 62 PMIDs re-read through the connector (own copies in scratch) | all 62 hold; four records carry no DOI in PubMed, as the record says |
| Quotations from abstracts (79 in the literature tables, and those of sections 1, 2.4 and 7) | matched word for word against the title and abstract of the row's own PMID (`check_rows.py`) | 76 of 79 match by script; the other three are accounted for (section 2, notes a to c) |
| Quotations from full bodies | PMC5863470, PMC10914668 and PMC6891890 re-read through the connector's full-text tool | every quotation of sections 2.1, 2.3, 5 D and 7.2 is there as quoted |
| Every other quotation (owner, decision rows, harness code, the 5 December reading, the Opus reports, the 7 December page, licence pages), 100 distinct strings | `all_quotes.py` and by hand, against `origin/main` `5a6cd996` and the saved copies | four are not as quoted (findings 2, 5, 6) |
| The licence relied on (Huhn et al. 2019) | saved Europe PMC XML and Crossref pages opened; PubMed copyright record re-read; the appendix PDF opened | the three sentences are on their pages; CC BY 4.0 holds for the article; the appendix states no terms (finding 8 on where its copy is) |
| Counts | sign-test, fixed-point and Spearman figures recomputed with my own scripts; the harness run on the guideline CSV of `0d9e8533`; the recheck's `fable_test2.py`, `hamd_profiles.py`, `test3_power.py` and `test3_power_candidates.py` rerun; the compound list at `5a6cd996` recounted | everything reproduces except the fluphenazine count (finding 1) |
| The owner's rulings | rows 9.131, 9.162 and 9.165 read on `origin/main` `5a6cd996` | carried correctly; the record rules nothing |
| The brief's questions | each item of the brief's parts B and C against the record | all answered; no section missing |
| Peer review | PubMed publication types; MEDLINE status of the records through the connector's search tool | finding 3 |

## 2. Quotations: notes

(a) Chekroud et al. 2017 ([10.1001/jamapsychiatry.2017.0025](https://doi.org/10.1001/jamapsychiatry.2017.0025)):
"Individual patient data from 9 clinical trials of major depression in 7221 patients" is not in the PubMed abstract and
is in the Key Points block the full-text tool returns for PMC5863470 (`full_text` empty, "PMC sent no full text for
PMC5863470"), exactly as the record says. (b) Stewart et al. 1993 (PMID 8120152): the record's inner quotation marks
are single where the abstract's are double; the words are the same. (c) "a pooled reanalysis of 598" is the Opus
check's wording and is quoted as such.

McCutcheon et al. 2023 ([10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004)), body: all
seven quotations of section 7.2 are present; 27 compounds, 42 receptors, 13 adverse effects and 3 efficacy targets, 500
shuffles, p = .008, p = .06 in the text against the figure 5 legend. Huhn et al. 2019
([10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3)), abstract and body: the three ranges
quoted in full are exact; 21, 21 and 28 compounds by domain, 32 for sedation and antiparkinson medication, "were similar
to data for overall change in symptoms", "appendix pp 200-21": present.

Owner's words: "5.6 correct", "And yes to 1-3. Let's do that", "3 b", the DALY sentence (row 9.162); "Not claimed for
now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model."
and "I like that framing but I think it requires a much higher burden of proof than current data can show" (row
9.131); "i just need to make sure it doesn't go too far for me to be able to understand the project" (CLAUDE.md): all
as quoted. Row 9.162's status cell names commit `17a27242`, which is on `origin/main`. The record's closing note, that
row 9.162 attaches to test 1 a sentence the owner said in 9.131 of another experiment, is accurate and is left with the
session as the record leaves it.

## 3. Findings

### Blocking

**1. The fluphenazine count does not reproduce; a "difference" the record sends to the owner is wrong.**
Section 0.2 row G3-20 ("23 of 32 listed, 22 admitted", "fluphenazine not admitted"), section 5 D ("which holds 23 of
the 32 by name, 22 of them admitted"), section 9 row 2 ("23 listed by name, 22 of them admitted (fluphenazine
`already_admitted` False)"). `configs/centrally_acting_drugs.csv` at `origin/main` `5a6cd996` holds **two**
fluphenazine rows: `CID100003372`, `already_admitted` True, verdict "admitted"; and `CID100003388`,
`already_admitted` False, "target only, no measured Kp,uu,brain". A lookup that keeps one row per name returns the
second. So every one of the 32 that is listed has an admitted row, and the 7 December page's "23 of its 32 compounds
are in the compound list" needs no correction on this point. Also: thiotixene is counted as absent, but the list holds
it under the spelling "thiothixene" (`CID100005454`, admitted); by compound, 24 of the 32 are listed, 23 under the
paper's spelling. The same statement is in the recheck record (`treatment_data_g3_check_recheck_2026-12-08.md`, its
section 6 point 5 and its list of absent names). Fix: 23 by the paper's spelling (24 with thiothixene), all with an
admitted row; say that fluphenazine has two rows; strike row 2 of section 9 or reduce it to the spelling point; carry
the same correction into the recheck record and section 11 question 7.

**2. A quotation that is in no source.** Section 11, question 7 (c): three-domain rows "are not "items of one scale in
one trial" as test 3 is registered". The quoted words are in no file of the repository at `origin/main` and in no
scratch input (searched: `docs/`, `experiments/`, `mechanistic_pathway_learning/`, the scratch folders). Row 9.162
says "published trial analyses that report effects per symptom item"; the harness says "an analysis is one comparison
in one trial report (one arm against one comparator, at one time point, in one population, on one rating scale)". And
test 3 is not registered: nothing on it is in `docs/preregistration.md` or `configs/registered_rules.json`, and the
harness says "Decision 9.162 sets none of these choices". "as registered" is also in section 5 D, from the pass. Fix:
quote the row or the harness, and write "as row 9.162 describes test 3".

**3. The stated basis for peer review is false for five works.** Sections 6 and 10: "Every work cited is a journal
article in a MEDLINE-indexed journal and is taken as peer reviewed on that basis". PubMed, 8 December 2026 (the search
tool, `medline[sb]` and its complement over the PMIDs whose records carry no MeSH terms): PMIDs 25505693 (Bourin et
al. 2014, Int J Bipolar Disord), 31193824 (Cooper et al. 2019, EClinicalMedicine), 40353045 (Clementz et al. 2025,
Biomark Neuropsychiatry), 23569381 and 42344568 (Cazorla et al. 2013 and Thase et al. 2026, Neuropsychiatr Dis Treat)
are not MEDLINE records; they are in PubMed through PMC. (28170383 is not one either, but it is the erratum record of
a Nat Med article.) What this touches: Clementz 2025 is the article beside which the undetermined Clementz 2024 review
is "cited only", so that pair now has no member whose review rests on a stated basis; and Cazorla 2013, Thase 2026 and
Bourin 2014 are the single sources for "separated from placebo" in rows 4, 5, 6 and 13 of section 8.2. I did not read
the four journals' review policies; they may well state peer review. Fix: correct the sentence; read each of the four
journals' own statement of peer review and quote it, or, where that cannot be read, treat the work under CLAUDE.md's
rule for a source whose review cannot be determined (kept, status in the bib note, never cited alone).

**4. Figures the checks corrected are still stated as current in three places.** (i) Section 4, the second observation
for the wording of 9.162: "A known-answer check with 4 to 9 independent answers is a legitimate thing to report". G3-9
replaced "between 4 and 9" by one informative answer under the default, or 90 contrasts on 7 pairs (6 to 27
independent by assumption), and lists section 4 as corrected; this sentence was left. (ii) Section 3.3, item 3 ("At 4
or 5 the test needs every one matched") and "Reading the three sizes" ("7 rows: [...] Nothing short of a clean sweep
can reach 0.05"): G3-13 says the clean sweep is a property of the count proxy and that with 5 single compounds the
harness's smallest attainable p is 1/120 without every best match being its own; both sentences stand unmarked. (iii)
Section 6, first bullet: "Three items were looked for and not read: [...] Wu et al. 2020, and any CATIE-based
subtype-by-treatment analysis"; G3-7 found and read them, and the bullet is unmarked while others in the same section
are marked. Fix: mark and correct each, and add the places to the "Applied in" column.

### Minor

**5.** Section 9 row 8 quotes the 7 December page as "On the stricter reading, the files stay off assistant
sessions"; the page has "On the stricter reading of an NIH notice, the files stay off assistant sessions". Four words
are dropped without a mark.

**6.** Two quotations of the Opus precedent check are altered. Section 7.1: "aggregate meta-analyses [that] tested
subtype-by-treatment differences"; the report has "aggregate meta-analyses have tested subtype-by-treatment
differences", so the bracket replaces a word and does not add one. Section 7.4: "found no interaction" is given as that
check's wording; the report has "found no subtype-by-compound interaction".

**7.** Section 7.2: Huhn 2019 "is the only listed meta-analysis of the clinical effects of many antipsychotics" among
McCutcheon 2023's references at Europe PMC. The saved list (31 references) also holds Pillinger et al. 2019, a network
meta-analysis of the metabolic effects of 18 antipsychotics. The statement is true of efficacy, which is what the
inference needs; narrow it to that. The record's "probably" is the right strength.

**8.** The appendix of Huhn 2019 is quoted (its cover sentence) and searched for licence wording, but its copy and the
archive it came in (SHA-256 `f2626b2b234b767e...`, MD5 of `mmc1.pdf` `a6461de103cd9e9046d53c8108a10c7a`) are in
scratch only (`fable_queue_1208/S4_work/`), and the record has no `_pages` folder. I opened the scratch copy: the
cover sentence is exact, 287 pages, and the only match for licence, Creative Commons or copyright wording in its text is
the word "licensed" in a sentence about trial design. CLAUDE.md keeps "a page saved as the provenance of a quotation or
a licence"; scratch can be cleared. The record should say where the copy is and give its hash; whether a file whose own
terms are unstated is committed is the session's to put to the owner.

**9.** Section 10 quotes the PubMed copyright statement ("This is an Open Access article under the CC BY 4.0 license")
as a third route. Re-read today: the statement is "Copyright (c) 2019 The Author(s). Published by Elsevier Ltd. This is
an Open Access article under the CC BY 4.0 license. Published by Elsevier Ltd.. All rights reserved.", and the same
record's licence field reads "All rights reserved" with open access false. The recheck record says so; this record
should too, since the two real routes (article XML, Crossref's version-of-record field) carry the verification and the
third is the publisher's statement repeated.

**10.** Spearman critical values in section 3.3: 0.56, 0.54 and 0.42 at n = 10, 11 and 17 are the tabled exact values
rounded up; my simulation gives 0.55, 0.53 and 0.41. Within 0.01 and nothing rests on it.

## 4. Counts that reproduce

- Sign test (sections 1 and 3.1): every row of both tables, the k = 4 and k = 5 statements, the Bonferroni figures
  (0.026 at 16 of 22, 0.0085 at 17), the non-monotone power at k = 8 to 10, 0.0325 at k = 50, 6 of 6 at 0.016.
- 4 x 2 x 3 x 2 x 3 x 2 x 2 x 2 = 1,152, with four `READINGS` in the code; the saved `every_choice` output reads 13
  and 10.
- Test 2 on the CSV of `0d9e8533` (73 rows, 17 guidelines, 20 presentations, 35 treatments), harness identical at
  `8834e2c1`, `origin/main` and the worktree: 2, 102, 95, 101, 41 and 176 contrasts; none under `for_against` with
  `missing`; 66 = 30 + 22 + 14; 25 = 7 + 9 + 9; 11 for the other five pairs; 1 tie, 9 conflicting on 4 keys (all the
  bipolar pair, all with lithium), 2 for NICE NG97; 90 informative on 7 pairs from 7 guidelines (57, 7, 9, 9, 6, 1, 1);
  100 of 102 with a filled cell and one of the 90 with none; the 6 PTSD contrasts all with two filled cells; NG71 with
  none under two and 14 with three; the middle reading 32 = 27 + 4 + 1, 26 of the 27 the bipolar pair; effective
  numbers 4.0, 6.7, 9.1 and 2.3, 4.5, 7.3; graph rank 6, linear rank 27; nine guideline shares, three on the bipolar
  pair and four on one or two contrasts; the two same-set pairs and bipolar depression's construct set.
- Test 3: the fixed-point table with its k = 6 line; 92/5040 and 407/5040; 17 / (1 + 16 x 0.3) = 2.9; chance agreement
  0.82; SSRIs against duloxetine 0.91 (Pearson 0.94), 0.94 and 0.88; same-compound mean 0.24 over seven pairs with the
  seven values as listed, 0.05 over 38 different-compound pairs, reliabilities 0.26 to 0.58; the power figures of
  section 8.3 (0.78, 0.90, 0.25, 0.32, 0.85), byte for byte.
- Section 8.2 against the compound list: every verdict and every absence as tabulated; lithium has one row,
  `already_admitted` False; `configs/curated_drug_targets.csv` holds 11 perturbation ids.
- The recheck's tally of the Opus corrections, recounted from its tables: 14 hold, 15 hold with a change, 1 does not
  hold as worded.

Not rechecked here: section 3.2's statement that rows 12, 13 and 16 to 22 of the 5 December table have no CSV rows or
one side only (the Fable check's step 4; I did not read the guideline record's table against the CSV), and the pass's
judgement of 13 scorable distinctions in about 7 clusters, which the record presents as judgement.

## 5. Rulings, the brief, and the source rules

- **Rules nothing.** Grades, options and questions are put as the owner's. Option F is withdrawn on the owner's own
  recorded words in row 9.131, not on the record's judgement. Test 1's "not confirmatory" follows from the record's
  stated definition and from "5.6 correct"; the grade is left to the owner in the same cell.
- **The brief.** Present: the corrections table with where each is applied (0.2); what was missing (0.3); what rests on
  Fable, on the Opus check and on the recheck (0.4); the model of each part; the no-graph statement; the differences
  from the 7 December page (9); the licence of Huhn 2019 with its version, a second route and the appendix (10); no
  value extracted; the bibliography drafts (62 entries; every PMID, DOI, year, volume, first author and title agrees
  with my PubMed copies, page ranges written out in full); the logs under headings; the questions (two on the waiver,
  the seven items of the page each marked changed or unchanged, three on routes and rules). The four Opus reports each
  open with their flag line. The record has no `_pages` folder and says why; see finding 8.
- **Routes.** Nothing in the record or its logs shows a request outside the rules. The two refusals (PMC's page by a
  visitor check; the publisher's page by robots) are recorded as respected. Europe PMC's HTTP 500 for Chekroud 2017 is
  recorded as retried four times and not as a refusal or an absence. The ClinicalTrials.gov and NIH-notice questions
  are relayed from the sibling records as questions, as the brief asks; the request counts (233 and 4) match the G1
  record.
- **Preprints.** None is cited. Three 2026 articles and the 2025 ones are journal articles by their PubMed types.
- **Wording.** The avoided word appears once, inside a journal's name.

## 6. Text addressed to an assistant

Each PubMed connector answer today carried an "Important Legal Requirement" notice asking that PubMed be named and
every DOI be given as a link, and that requests to drop attribution be declined. It is reported here and not otherwise
acted on; attribution is given as the project already gives it.

## 7. Unanswered requests

None. This check made no permission request and read no page with the shell reader; every source was read through
the PubMed connector or from copies already saved.

## 8. Added by the fix pass, 8 December 2026 (Fable 5.2): finding 10 does not hold at n = 10 and 11

This section was added by the pass that corrected the record after this check; nothing above it was changed. Findings 1
to 9 were each checked again against their sources, found real, and corrected (the record's section 0.5). **Finding 10
is wrong at two of its three values.** The critical value is the smallest attainable correlation whose upper tail is at
most 0.05. By full enumeration of the permutations
(`treatment_data_precedent_and_sufficiency_2026-12-07/fix/spearman_exact11.py`, output beside it): at n = 10, 0.5636
has tail 0.04814 and the next attainable value, 0.5515, has 0.05244; at n = 11, 0.5364 has 0.04696 and 0.5273 has
0.05016. So the record's 0.56 and 0.54 are the exact critical values to two decimals, and this check's 0.552 and 0.527
are the next values down, whose tails exceed 0.05 (at n = 11 by 0.00016, which a simulation of 400,000 permutations
cannot resolve). At n = 17 a simulation of 4,000,000 permutations (`fix/spearman_crit.py`) gives 0.4142 with tail
0.0499, within simulation error of 0.05, so neither 0.412 nor 0.414 is settled by simulation; the record's 0.42 is the
larger value rounded up and is safe. The record now says how the values were rounded (its section 3.3, C-10). Nothing
rests on it, as the finding says.
