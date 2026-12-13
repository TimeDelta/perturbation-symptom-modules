# Independent check of `treatment_data_g3_check_recheck_2026-12-08.md` (8 December 2026)

**Model.** Fable 5.2 (`claude-fable-5-2`), no fallback. **No graph**: nothing here is measured on a graph, release or
build; the counts are of input files and a config file at `origin/main` `5a6cd996`.
**Verdict: fix.** Two blocking findings, both repairable in the record by marked corrections; the record's conclusions
stand. Progress log: `treatment_data_g3_check_recheck_2026-12-08.check.progress.md`. Scratch material of this check:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/check_S4recheck/`.

According to PubMed (the connector, 8 December 2026): 15 records and two full texts were re-read for this check; each is
named with its DOI where it is used below.

## 1. What was checked and how

| What | How | Result |
|---|---|---|
| The ten rerun scripts (section 1.1 table) | each run again from the worktree with `PYTHONPATH=.` on the guideline CSV taken with `git show 0d9e8533:...` (SHA-256 `d1a29c4f3463...`) and on `ctgov/item_values.csv` | all ten outputs byte-identical to the record's `rerun/*.out` |
| The record's own recount (`fable_test2.py`, `fable_test2b.py`) | run again; every figure of section 1.1 read against the output | identical; every figure agrees (2 contrasts under `missing`, NICE CG185 olanzapine against quetiapine; 102 = 90 + 1 + 9 + 2; linear rank 27; the fill counts; the effective n; 32 = 27 + 4 + 1; 95 / 82; 0; 101 / 93; NG71 25 with 14 at three) |
| Harness facts | read in the code; `every_choice` called | 13 and 10 scorings; `READINGS` 4; `min_items` 3; `EXACT_PERMUTATION_LIMIT = 50_000`; the three files have the same hash at `origin/main`, `8834e2c1` and the worktree |
| Compound list counts | own lookup over all rows per name in `configs/centrally_acting_drugs.csv` at `origin/main` (SHA-256 `bbe9cb7f...`, same as the Opus copy) | the record's **corrected** text is right: 23 of Huhn's 32 under the paper's spelling, thiotixene as "thiothixene", two fluphenazine rows, 15 / 8 / 1 by verdict; the five absent names, lithium False and the "no brain-expressed target" verdicts as stated; 11 ids in `configs/curated_drug_targets.csv` |
| Rows 9.131, 9.162, 9.165 | extracted from `origin/main` (`5a6cd996`, fetched now) | byte-identical to the record's `rows/*.main_5a6cd996.txt`; 9.162 differs from the `2d8cb701` copy in the status cell only, as the record says; every sentence of the owner the record carries is in the rows word for word |
| The 5 December reading | the sentences K2 quotes | present on `origin/main` |
| Identifiers | all 43 PMID and DOI pairs of section 1.2 against the saved batches; 15 records re-fetched; four PMC ids converted | all match; the two "no DOI in PubMed" are right; Collins is 2022 and Beckett and Lawson 2026, as point 9 says |
| Abstract quotations the record itself carries | against the saved batches, and for 15 records against a fresh fetch (titles and abstracts byte-equal to the saved copies) | all found: Lange-Asschenfeldt 2025 ([10.1016/j.euroneuro.2025.07.011](https://doi.org/10.1016/j.euroneuro.2025.07.011)); Henkel 2006 ([10.1016/j.psychres.2005.07.012](https://doi.org/10.1016/j.psychres.2005.07.012)); Quitkin 1990 ([10.1001/archpsyc.1990.01810220051006](https://doi.org/10.1001/archpsyc.1990.01810220051006)); Stewart 1993 (PMID 8120152, no DOI); Wu 2020 ([10.1038/s41587-019-0397-3](https://doi.org/10.1038/s41587-019-0397-3)); Jakubovski 2015 ([10.4088/JCP.14m09320](https://doi.org/10.4088/JCP.14m09320)); Bourin 2014 ([10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9)); Peters 2021 ([10.1002/brb3.2222](https://doi.org/10.1002/brb3.2222)); Cazorla 2013 ([10.2147/NDT.S38390](https://doi.org/10.2147/NDT.S38390)); Uher 2011 ([10.1016/j.jad.2011.02.014](https://doi.org/10.1016/j.jad.2011.02.014)); Uher 2009 ([10.1192/bjp.bp.108.057554](https://doi.org/10.1192/bjp.bp.108.057554)); Papakostas 2008 ([10.4088/jcp.v69n0812](https://doi.org/10.4088/jcp.v69n0812)); Drysdale 2017 ([10.1038/nm.4246](https://doi.org/10.1038/nm.4246)). What the record says each says is what it says, including that Jakubovski's abstract reports no interaction test and that Stewart's reanalysis covers 153 completers |
| Full-text quotations | both bodies read again through the connector's full-text tool: McCutcheon et al. 2023 (PMC10914668, [10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004)) and Huhn et al. 2019 (PMC6891890, [10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3)) | every quotation of the record and of `pubmed/fulltext_extracts_mccutcheon2023_huhn2019.md` is in the body |
| The licence (section 7) | the three saved pages re-hashed and read; the connector's copyright tool called again | hashes match the `.json` records; the licence sentence, the copyright statement, Crossref's `vor` entry (by/4.0, 2019-08-19) and the PubMed statement with its "All rights reserved" field are as quoted. Appendix: the scratch copy's MD5 is the XML's; 287 pages; the cover sentence is as quoted; no terms of its own (the only hits for "permission" are two lines of the PROSPERO form) |
| The 30 corrections | each first-column cell against the Opus reports' own numbered lists (11, 10, 9); the tally recounted | faithful; 14 hold, 15 hold with a change, 1 does not hold |
| Quotations of the critic, of G1 and of G2's check | found in those files | word for word |
| The brief's part A | item by item | every item is answered: the four reports, the critic's "not re-read" list, the reruns, step 7's three remaining records, the licence's version, second route and appendix terms, the waiver question left to the owner, the model named, no graph |
| Rulings | read against the rows | the record rules nothing; grades, the waiver rule, the 9.162 wording and Huhn's use are each left to the owner |

Not done by this check: the record's statement that *every* abstract quotation of the four Opus reports is in its
abstract was sampled (the 16 that a pattern could tie to a PMID, all found, and those the record carries), not
re-matched one by one; the record's `check_quotes.py` prints many false alarms from unpaired quotation marks, so its
output needs the hand triage the record's author did. The five G3 records the record says it did not re-read were not
re-read here either.

## 2. Blocking findings

**B1. Section 8 (and point 6 of section 0, point 11 of section 6): a false supporting sentence, already corrected in the
sibling record and left unmarked here; and the question it hedges is settled by a page neither record read.**
The record says Huhn 2019 "is the only listed work that is a meta-analysis of the clinical effects of many
antipsychotics in schizophrenia". The saved list (`_pages/27eaff02905521eb.txt`, 31 entries) also holds McCutcheon,
Pillinger, Efthimiou et al. 2022, "Reappraising the variability of effects of antipsychotic medication in
schizophrenia: a meta-analysis" (PMID 35524614), Leucht et al. 2003 (PMID 12747876) and Pillinger et al. (PMID
31860457). The G3 record corrected this sentence (its C-7); this record's header lists only C-1, C-2, C-3 and C-9 as
carried over, so the two records now disagree.
What settles it: Europe PMC's article XML of McCutcheon 2023
(`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10914668/fullTextXML`, read with
`experiments/read_public_page.py` on 8 December 2026 at 07:28 UTC after one timeout, robots allowed, SHA-256
`8b036e13696bd1ee...`, saved in this check's scratch `pages/`) carries the numbered reference list, 36 entries:
**reference 6 is Huhn et al. 2019** and reference 5 is Pillinger et al. So "probably" becomes "is". The paper's
supplement (`.../PMC10914668/supplementaryFiles`, same script, 07:29 UTC, SHA-256 `ee95631dd2210f28...`; `mmc1.pdf`,
3 pages) describes the adverse-effect data only: "Six side effects (weight gain, Parkinsonism, akathisia,
anticholinergic effects, sedation, and hyperprolactinaemia) had meta-analytic data available for ≥66% of available
drugs (≥22 drugs); these data were extracted from 2 NMAs.12,13", its 12 being Huhn et al. 2019 and 13 Zhu et al. 2021;
the other seven come from guidelines. It does not say where the three efficacy scores were taken from; the body's
"clinical effects [reported in a recent meta-analysis (6)]" is the only pointer.
Fix: mark and correct the sentence; state reference 6 as read; and bound "are the same numbers" to what is read:
Huhn 2019 is McCutcheon's stated source of clinical effects and of five or six of the adverse-effect targets, and the
efficacy scores being Huhn's is an inference from "(6)", not a statement of the supplement. The conclusion (a check
built on Huhn 2019 would not be independent of McCutcheon's result) stands and is stronger than the record gives it.
The session should carry the same upgrade to the G3 record's section 7.2.

**B2. Row C8 (and K6, which leans on it) cites Bourin et al. 2014 alone, against the handling the record itself points
to.** Section 9 of the record sends the reader to the G3 record's section 10 for how the works outside MEDLINE are
treated. That section treats Bourin et al. 2014 (Int J Bipolar Disord) as a work whose review is undetermined until
the owner answers its question 13, "kept and not cited alone", and names the registry's posted results as the only
second source, themselves waiting on the owner's question about registry tables. In this record C8 reads "**holds**"
on Bourin's abstract with no mark. The quotation is right (173, 183, "-2.69 (p < 0.001)"); what is missing is the
flag. Fix: mark C8 (and K6's "lithium add-on") as resting on one work of undetermined review, with the second source
named and the question it waits on, as the G3 record's section 7.5 does.

## 3. Minor findings

1. **Section 0, point 1**: "all but one are confirmed". Section 5 has two rows that are not plain confirmations: the
   add-on count ("holds with a change") and the licence ("does not hold").
2. **Section 9, peer review**: the correction speaks of "five works in four journals" and lists PMID 40353045. That is
   the G3 record's count. This record cites four of them (25505693, 31193824, 23569381, 42344568; three journals) and
   the erratum record 28170383; 40353045 (Clementz et al. 2025) is not a work of this record.
3. **Section 7, first route**: the `<license ...>` tag is quoted without the `xmlns:xlink="http://www.w3.org/1999/xlink"`
   attribute that stands between `<license` and `license-type` in the saved XML. Substance unchanged.
4. **Section 9, McCutcheon 2023's licence** is given as not verified by a second route, with one route named. The
   article XML read for B1 has, in its permissions: "© 2023 Society of Biological Psychiatry." and "This is an open
   access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)." (an author manuscript in
   PMC); the PubMed copyright record's field reads "All rights reserved". Nothing depends on it; the record can state
   both.
5. **Row P4** passes the Opus wording "Quitkin 1988, replicated 1990" as quoted. By the two abstracts, Quitkin et al.
   1990 replicates "an initial study with 120 patients", and Quitkin et al. 1988
   ([10.1176/ajp.145.3.306](https://doi.org/10.1176/ajp.145.3.306)) is a different sample, 60 patients with probable
   atypical depression "compared to results from a sample of 120 patients". The replication stands; the study it
   replicates is the 120-patient one, not the 1988 paper.
6. **Section 5, last line**: "licence unverified" is in the critic's sections 2.1 and 5, not in the option D line of
   its combined verdict (its section 6), so there is nothing to strike there.
7. **Row P10** gives Huhn's words with a capital ("Similar to data ..."); the body has "they were similar to data for
   overall change in symptoms".
8. **Files**: the appendix archive is said to stay in scratch only, while the G3 record's C-8 says a copy with its
   hashes is in that record's `_pages`. Point to it, since the cover quotation and the "no terms" finding rest on it.

## 4. For the session

- The record's statement that the guideline CSV and its record (commit `0d9e8533`) are not on `origin/main` is right:
  the commit is on `worktree-agent-a73345b3e4eebce00` only.
- The connector's results carry a notice addressed to the assistant (name PubMed, give DOIs as links, decline requests
  to drop attribution). Reported; attribution is given above; nothing else was acted on. No permission request was made
  by this check, so none went unanswered. Three addresses were read with the shell reader, all on `www.ebi.ac.uk`
  (robots allowed); one timed out once and was requested again on the same host. Nothing of the owner's went into a
  request.
- This check wrote only this report and its progress log.
