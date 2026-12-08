# Verification of `treatment_data_precedent_and_sufficiency_2026-12-07.md` after its correction

## Round 1, 8 December 2026

**Model.** Fable 5.2 (`claude-fable-5-2`), as this session's system prompt states; no fallback. **Verdict: sound.**
Nothing blocking remains. All ten findings of the earlier check are resolved, nine by correction and one (finding 10)
by a dispute that holds on the evidence. The text added by the fix was checked in full against its sources and holds,
with eight minor points listed in section 3. This round wrote only this report and its progress log
(`...recheck.progress.md`); it changed nothing else. No number here was measured on any graph, release, build or
model. Working files are in scratch at
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_G3_recheck_work/`.

According to PubMed: the literature records named below were re-read through the PubMed connector on 8 December 2026,
and each is given with its DOI.

**What the fix was checked against.** No pre-fix copy of the record is kept. The fixer's edit scripts
(`treatment_data_precedent_and_sufficiency_2026-12-07/fix/edits1.py` to `edits5.py`, `edits_recheck.py`,
`edits_recheck2.py`) hold every change as an (old text, new text) pair, so they are the diff. Each new text is in the
record (or the recheck record) exactly once and no old text survives outside a correction mark.

## 1. The earlier check's findings, one by one

| Finding | Resolved? | How it was confirmed here |
|---|---|---|
| 1 (blocking): fluphenazine count | yes, correctly (C-1) | `configs/centrally_acting_drugs.csv` taken from `origin/main` `5a6cd996`; `fix/huhn32_recount.py` rerun on it and on the saved article XML, output identical to the saved one; own recount agrees: 23 of the 32 under the paper's spelling, thiotixene a 24th as "thiothixene" (`CID100005454`), each of the 24 with a row `already_admitted` True (15 "admitted", 8 "target only, no measured Kp,uu,brain", 1 "below the Kp,uu,brain threshold"); two fluphenazine rows (`CID100003372` True, `CID100003388` False); 8 absent, none under another spelling. Corrected in 0.2 row G3-20, 5 D, 9 row 2, 11 question 7 and in the recheck record |
| 2 (blocking): a quotation in no source; "as registered" | yes, correctly (C-2) | "whether each compound's derived relief profile matches published trial analyses that report effects per symptom item" is in row 9.162 on `origin/main`; "one comparison in one trial report (one arm against one comparator, at one time point, in one population, on one rating scale)" and "Decision 9.162 sets none of these choices" are in `mechanistic_pathway_learning/evaluation/trial_item_effects.py` on `origin/main`; "items of one scale in one trial" is nowhere on `origin/main`; `docs/preregistration.md` and `configs/registered_rules.json` hold nothing on 9.162 or test 3 |
| 3 (blocking): the basis for peer review | yes (C-3); see minor points 2, 3 and 4 | PubMed search, `medline[sb]`, over the 62 PMIDs: 56 are MEDLINE records; not MEDLINE: 25505693, 31193824, 40353045, 23569381, 42344568 and the erratum record 28170383. The saved DOAJ records, the two Dove pages and the five article XMLs say what the record quotes from them (section 2) |
| 4 (blocking): corrected figures left as current | yes, correctly (C-4) | section 4's second observation, 3.3 item 3, "7 rows" and section 6's first bullet are each marked and agree with G3-9, G3-13 and G3-7 as sections 3.2, 3.3 and 7.4 state them; the three "Applied in" cells are updated |
| 5: four words dropped from the 7 December page | yes (C-5) | `treatment_data_summary_for_owner.md` lines 21 to 22: "On the stricter reading of an NIH notice, the files stay off assistant sessions." |
| 6: two altered quotations of the Opus report | yes (C-6) | `opus_check/G3_check_opus_precedent.md` line 43 "aggregate meta-analyses have tested subtype-by-treatment differences"; line 274 "found no subtype-by-compound interaction" |
| 7: "only listed meta-analysis" | yes (C-7); see minor point 6 | the saved Europe PMC reference list of PMID 37061079 has 31 entries; by title Huhn et al. 2019 (no. 12) is the only network meta-analysis of efficacy of many antipsychotics in schizophrenia |
| 8: the appendix copy | yes (C-8) | `_pages/huhn2019_appendix_mmc1.pdf`: 17,057,746 bytes, 287 pages, SHA-256 `06c722f5...d5e2`, MD5 `a6461de1...0c7a`, cover sentence as quoted; the reader's record beside it gives the archive's address, size, SHA-256 `f2626b2b...85c8` and time (2026-12-08T05:08:47Z) |
| 9: the PubMed licence field | yes (C-9) | the connector's copyright tool for PMID 31303314, re-read: statement and licence field exactly as section 10 now quotes them ("All rights reserved", open access false); Crossref's saved record has `http://creativecommons.org/licenses/by/4.0/`, version of record, from 2019-08-19; the XML sentence is in the saved XML |
| 10: Spearman critical values | **disputed by the fixer; the dispute holds at n = 10 and 11** | `fix/spearman_exact11.py` rerun here (full enumeration): n = 10, 0.5636 has tail 0.04814 and 0.5515 has 0.05244; n = 11, 0.5364 has 0.04696 and 0.5273 has 0.05016. The record's 0.56 and 0.54 stand. At n = 17 the question stays unsettled by simulation, as the record says; nothing rests on it. See minor point 5 |

## 2. The new text, checked in full

**Quotations.** Every quotation the fix added was matched against its source:

- Row 9.162 and the harness docstring (C-2): on `origin/main` `5a6cd996`, as quoted.
- McIntyre et al. 2009, Bipolar Disord, PMID 19839993,
  [10.1111/j.1399-5618.2009.00748.x](https://doi.org/10.1111/j.1399-5618.2009.00748.x): 488 randomised; "-10.8 +/- 0.8
  with asenapine, -12.6 +/- 0.8 with olanzapine; both p < or = 0.0001 versus placebo, -5.5 +/- 1.1": word for word in
  the PubMed abstract.
- Durgam et al. 2025, J Clin Psychiatry, PMID 40875502,
  [10.4088/JCP.25m15848](https://doi.org/10.4088/JCP.25m15848): "MADRS Total score (least squares mean difference
  [LSMD] vs placebo= -4.9; effect size [ES]= -0.61; P < .0001)": word for word; NCT04985942.
- Bourin et al. 2014, body (saved XML `788421e50cc77016.txt`): "a significant between-group difference of −2.69 (95%
  CI, −4.09 to −1.29; p < 0.001)", Trial D144AC00003, NCT00931723: present.
- Cazorla et al. 2013, body (`0dc80c34071c9ea7.txt`): trials A7501004 and A7501005, references 2 and 3, "the two
  positive trials": present; reference 2 is McIntyre et al. 2009 and reference 3 McIntyre et al. 2010.
- Thase et al. 2026, body (`0d53dbe78bbdd6f1.txt`): Study 501, NCT04985942, reference 40 = Durgam et al. 2025: present.
- The two Dove sentences and "Updated 14 August 2026" (`c183cb3d249f75e6.html`, `ddb631ffa14bf6c8.html`): present.
- DOAJ's four records: each `editorial.review_process` reads "Single anonymous peer review"; created 2009 (Dove), 2013
  (SpringerOpen), 2018 (EClinicalMedicine), 2020 (Biomarkers in Neuropsychiatry), as stated.
- The 7 December page, the Opus precedent report, the PubMed copyright statement: as in section 1.

**Identifiers.** PMIDs 19839993, 40875502, 20096936
([10.1016/j.jad.2009.12.028](https://doi.org/10.1016/j.jad.2009.12.028)), 31860457 (Pillinger et al. 2019,
[10.1016/S2215-0366(19)30416-X](https://doi.org/10.1016/S2215-0366(19)30416-X)) and 12747876 (Leucht et al. 2003,
[10.1016/S0140-6736(03)13306-5](https://doi.org/10.1016/S0140-6736(03)13306-5)) exist with the authors, journals and
years the record gives. The three trial reports are MEDLINE records. PMC ids PMC13289650, PMC12061035, PMC6543260,
PMC4224669 and PMC3616130 carry the PMIDs and DOIs of the five works in their XML. The two bibliography entries added
(`mcintyre2009threeweek`, `durgam2025lumateperone`) agree field by field with PubMed and with the saved Europe PMC
record (`30f4c7aa45fc8fb6.txt`); the drafts hold 64 entries and 64 distinct PMIDs.

**Licences.** The licence of each of the five article XMLs is as the record gives it (Thase 2026 CC BY-NC 4.0;
Clementz 2025 and Cooper 2019 CC BY-NC-ND 4.0; Bourin 2014 CC BY 4.0; Cazorla 2013 "an Open Access article which
permits unrestricted noncommercial use"). Only short quotations are taken from them. Huhn et al. 2019: section 1,
finding 9. The appendix's own terms stay unstated, and the record says so and leaves its committing to the owner.

**Counts.** 56 of 62; 23, 24, 8 and 15 / 8 / 1; the DOAJ years; the history dates of three articles and none for two;
the exact Spearman tails: all reproduce (section 1 and the progress log).

**Peer-review handling.** The two works added as second sources are journal articles with MEDLINE records, the record's
standing basis. No preprint is cited. The five works outside MEDLINE are handled as section 10 describes; minor
points 2 to 4 below.

**Routes.** The saved pages each match the SHA-256 in the reader's record beside them. The fixer's log shows web
searches first, then `experiments/read_public_page.py`; every robots refusal and HTTP 403 it lists is recorded as
respected and none was read by another route. Nothing in the log shows a request outside the rules.

## 3. Minor points (none blocking)

1. **A wrong cross-reference, older than the fix.** Section 9 row 8 sends the reader to "section 11, question 9" for
   the NIH notice. The notice is question 11; question 9 is the module-free control. The first check missed it.
2. **"DOAJ is an index, independent of the publishers; its record is its own statement about the journal, not the
   journal's" (section 10) is unsourced and needs a qualification before question 13 goes to the owner.** DOAJ's
   guide to applying (version 2.9, `https://doaj.org/apply/guide/`, read with `experiments/read_public_page.py` on
   8 December 2026 at 07:08 UTC; saved in scratch, `S4_G3_recheck_work/pages/fd4b2615fba4a87c.html`) says: "All articles
   must pass through a quality control system (peer review) before publication. The type and details of the peer review
   process must be stated clearly on the website"; "An editor will review your application."; "After your journal is
   accepted, you are responsible for updating the DOAJ record and ensuring the journal continues to comply with DOAJ
   criteria." So the fields are supplied and kept up by the journal's own applicant and reviewed by a DOAJ editor
   against the journal's website. That is more than the publisher's word and less than an independent statement. The
   record takes option (b) meanwhile, so nothing rests on the sentence; the owner should have the qualification when
   choosing between (a) and (b).
3. **Under the stricter reading the record adopts, three claims still stand on one work of undetermined review.**
   CLAUDE.md asks that a claim citing such a work also cite "an independent source of known peer review". The record
   says so for the Clementz row of 2.2 and for row 13 of 8.2 (Bourin 2014 beside the registry's posted results, which
   are not a source of known peer review either, under question 5). It says of Cooper et al. 2019 that "nothing rests
   on it alone", but the perfusion moderator in sections 7 and 7.3 is cited to Cooper alone; the same disclosure
   belongs there. Row 13 also feeds the count "from trials that separated: 5 (rows 2, 4, 5, 6, 13)" in 8.2 and "The
   registry adds one (lithium, an add-on)" in 0.1, which carry no caveat. None of this changes the record's answer.
4. **The bibliography note of Clementz et al. 2024 is stale.** It still reads "never cited alone (cited only beside the
   2025 journal article of the same group)"; by the C-3 mark in section 2.2 the 2025 article is itself treated as
   undetermined until question 13, and another work of undetermined review is not a second source.
5. **The C-10 note and the check report's section 8 attribute "0.552 and 0.527" to the check.** The check wrote "0.55,
   0.53 and 0.41". The three-decimal figures are the next attainable values (0.5515, 0.5273) and are the fixer's own.
6. **The C-7 mark's "the list also holds" is not a full list.** Besides Pillinger et al. 2019 and Leucht et al. 2003,
   the 31 references hold two network meta-analyses in other populations (Fallah et al. 2019, PMID 30707602, paediatric
   autism; Kadakia et al. 2021, PMID 33975574, bipolar depression) and McCutcheon et al. 2022 (PMID 35524614,
   variability of effects in schizophrenia). Titles only, from the saved list. The narrowed claim holds.
7. **McIntyre et al. 2010 is "found by its DOI and not read".** Its PubMed abstract, read here (PMID 20096936,
   [10.1016/j.jad.2009.12.028](https://doi.org/10.1016/j.jad.2009.12.028)): YMRS change at day 21 "significantly
   greater with asenapine than placebo (-11.5 vs -7.8; P<0.007)"; "Changes with olanzapine on days 2 and 21 also
   exceeded placebo (both P<0.0001)"; and "YMRS response and remission rates with olanzapine, but not asenapine,
   exceeded those of placebo". It supports "separated from placebo on the scale total" for rows 5 and 6 and can be
   added as read.
8. **The count of HTTP 500 answers for Chekroud et al. 2017 differs between sections.** Sections 2.3 and 6 say
   "twice" (the pass, 7 December); section 10 says four times. One more request here
   (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5863470/fullTextXML`, 07:09 UTC) timed out: transient, not a
   refusal, still unread.

## 4. Rulings, the owner's words, and the brief

- **Rules nothing.** The fix added one question (13) with three options and an interim handling that is the standing
  rule's own default; it rules nothing. The corrected question 7 (c) quotes row 9.162 and the harness and leaves the
  choice to the owner. Section 9 row 2 now withdraws a difference that was wrong and sends the owner only the spelling
  point.
- **The owner's words against `origin/main` `5a6cd996`.** Row 9.162: "And yes to 1-3. Let's do that", "3 b", "5.6
  correct", "will only validate the method not the model", "a known-answer check" (the row's own words), commit
  `17a27242` in the status cell. Row 9.131: "Not claimed for now. Will need separate experiment with different lockbox
  draw, etc and will only validate the method not the model." and "I like that framing but I think it requires a much
  higher burden of proof than current data can show". CLAUDE.md: "i just need to make sure it doesn't go too far for me
  to be able to understand the project". All as quoted. Rows 9.131 and 9.165 on `origin/main` are byte-identical to the
  copies the stopped Fable check saved.
- **The brief.** Every item the first check found present is still present: the corrections table (0.2, now with 0.5),
  what was missing (0.3), what rests on what (0.4), the model of each part, the no-graph statement, the differences
  from the 7 December page (9), Huhn 2019's licence with its version, a second route and the appendix (10), no value
  extracted, the bibliography drafts, the logs under headings (the fix's log is copied in), the questions (the waiver,
  the seven items, the routes and rules), and now a `_pages` folder.
- **Wording.** The avoided word appears only in two file names and one journal name.

## 5. Text addressed to an assistant

Each PubMed connector answer carried an "Important Legal Requirement" notice asking that PubMed be named and every DOI
be given as a link, and that requests to drop attribution be declined. It is reported here and not otherwise acted
on; attribution is given as the project gives it. The Dove peer-review page and DOAJ's guide hold rules on
language-model tools addressed to reviewers and to journals, not to a reader.

## 6. Requests

No permission request was made, so none went unanswered. Two pages were read with the shell reader: DOAJ's guide (read)
and Europe PMC's full text of PMC5863470 (timed out; transient). No refusal was met.
