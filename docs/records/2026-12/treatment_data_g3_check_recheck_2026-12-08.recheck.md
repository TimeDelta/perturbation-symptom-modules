# Verification of `treatment_data_g3_check_recheck_2026-12-08.md` after its corrections

## Round 1, 8 December 2026

**Model.** Fable 5.2 (`claude-fable-5-2`), no fallback. **No graph**: nothing here is measured on a graph, release or
build. **Verdict: sound.** Both blocking findings and all eight minor findings of the check
(`treatment_data_g3_check_recheck_2026-12-08.check.md`) are resolved, and resolved correctly; the new text holds
against its sources; four minor points remain (section 3). Progress log:
`treatment_data_g3_check_recheck_2026-12-08.recheck.progress.md`.

According to PubMed (the connector, 8 December 2026): ten records and one copyright record were fetched again for this
round; each is named with its DOI where it is used below.

### 1. The ten findings of the check

| Finding | Correction | Checked against | Result |
|---|---|---|---|
| B1 | R-1 | the saved reference list `_pages/27eaff02905521eb.txt` (SHA-256 `27eaff02...`, 31 entries); the article XML `_pages/8b036e13696bd1ee.txt` (re-hashed, `8b036e13696bd1eeb90baac8e96a8427590319f0214141291d52b970676850bc`, 83,998 bytes); `_pages/mccutcheon2023_supplement_mmc1.pdf` (re-hashed, SHA-256 `b1ec1966...`, MD5 `eba2c25cf464f9fb3ecda76ff2a7ce86`, 3 pages, read in full) | **resolved.** The list holds PMIDs 35524614, 12747876 and 31860457 with the titles given. The XML has 36 references; entry 6 is Huhn et al. 2019 and entry 5 Pillinger et al., both word for word as section 8 quotes; "(6)" is cited three times in the body, in the three places named. The supplement's sentence on the six adverse effects is as quoted, its references 12 and 13 are Huhn et al. 2019 and Zhu et al. 2021, the other seven come from guidelines, and no source of the efficacy scores is named. The bound on "the same numbers" is stated in section 0 point 6, section 6 point 11 and section 8 alike. The old wording is kept in marked notes |
| B2 | R-2 | Bourin et al. 2014 (PMID 25505693, [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9)) fetched again; the G3 record's sections 7.5, 10 and 11; the G1 record's section 8 | **resolved.** "n = 173", "n = 183" and "a statistically significant treatment group difference of -2.69 (p < 0.001)" are in the abstract; the record has no MeSH terms. Rows C8 and K6 carry the mark, the second source (the registry's posted results for NCT00931723) and the two questions (the G3 record's 13 and 5), in that record's own words ("kept and not cited alone"; DOAJ "Single anonymous peer review"). No ruling is made |
| minor 1 | R-3 | section 5's rows | resolved: one "holds with a change", one "does not hold" |
| minor 2 | R-4 | journals fetched again: Cooper et al. 2019 (PMID 31193824, [10.1016/j.eclinm.2019.04.007](https://doi.org/10.1016/j.eclinm.2019.04.007)), EClinicalMedicine; Cazorla et al. 2013 (PMID 23569381, [10.2147/NDT.S38390](https://doi.org/10.2147/NDT.S38390)) and Thase et al. 2026 (PMID 42344568, [10.2147/NDT.S594893](https://doi.org/10.2147/NDT.S594893)), both Neuropsychiatric Disease and Treatment; Bourin et al. 2014, Int J Bipolar Disord; PMID 28170383 ([10.1038/nm0217-264d](https://doi.org/10.1038/nm0217-264d)), the erratum | resolved: four works, three journals, plus the erratum; treatment of each as in the G3 record's section 10 |
| minor 3 | R-5 | `_pages/46c2b11f4913be5d.txt` | resolved: the tag is now as it stands in the XML |
| minor 4 | R-6 | the article XML's permissions; `_pages/06157c6cd163a6ee.txt` (Crossref, re-hashed, `06157c6c...`); the connector's copyright record for PMID 37061079 ([10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004)) | resolved: "© 2023 Society of Biological Psychiatry." and "This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)." in the XML; Crossref's "vor" entry, by/4.0, start 2023-04-12, beside two "tdm" entries; PubMed's field "All rights reserved". The XML's `is-manuscript` flag reads "no", so leaving out the check's aside was right |
| minor 5 | R-7 | Quitkin et al. 1988 (PMID 3278631, [10.1176/ajp.145.3.306](https://doi.org/10.1176/ajp.145.3.306)) and 1990 (PMID 2222132, [10.1001/archpsyc.1990.01810220051006](https://doi.org/10.1001/archpsyc.1990.01810220051006)) fetched again | resolved: every quoted phrase is in its abstract |
| minor 6 | R-8 | `opus_check/G3_check_opus_critic.md` | resolved: "unverified" stands in its sections 2.1 and 5; the option D line of its section 6 reads as quoted |
| minor 7 | R-9 | `_pages/46c2b11f4913be5d.txt` | resolved: the sentence is quoted in full, in its own case |
| minor 8 | R-10 | the appendix copy beside the G3 record, re-hashed | resolved: 17,057,746 bytes, 287 pages, SHA-256 `06c722f5e6857295fb5bc993faf842b9c2374dbbc370ba619b5f8bd6aca7d5e2`, MD5 `a6461de103cd9e9046d53c8108a10c7a`, which is the `suppdata-md5` the Huhn XML gives |

No finding was disputed and no line stands under the check report.

### 2. The new and changed text

Found by a diff of the record against the copy kept before the fix (scratch
`fable_queue_1208/S4-recheck_round2_prefix/`): the header, section 0 points 1 and 6, rows P4, P10, C8 and K6, the
section 5 row and last paragraph, section 6 point 11, the first route of section 7, section 8, three bullets of
section 9, Files, and the last section; one dated note in `pubmed/fulltext_extracts_mccutcheon2023_huhn2019.md`; three
new saved files with their `.json` records. Nothing was removed without a marked note, so what the first check
confirmed against the brief still stands in the record.

- Quotations: all of the above, each found in its saved copy or in a fresh fetch (section 1).
- Identifiers: PMIDs 35524614 ([10.1002/wps.20977](https://doi.org/10.1002/wps.20977)), 12747876
  ([10.1016/S0140-6736(03)13306-5](https://doi.org/10.1016/S0140-6736(03)13306-5)), 31860457
  ([10.1016/S2215-0366(19)30416-X](https://doi.org/10.1016/S2215-0366(19)30416-X)), 3278631, 2222132, 25505693,
  31193824, 23569381, 42344568, 28170383, 37061079, PMC10914668 and NCT00931723 match their records.
- Hashes, sizes, page counts and request times agree with the files and their `.json` records.
- The four requests section 9 adds (article XML, supplementary files, Crossref twice, the first answering 429 and
  retried on the same host) are within the rules; no refusal was met.
- Peer review: Bourin et al. 2014 is no longer cited alone without a mark; Cooper et al. 2019 stands among five works;
  the three meta-analyses newly named in section 8 are named by title only and nothing is asserted from them.
- Rulings: rows 9.131, 9.162 and 9.165 on `origin/main` (fetched now, `5a6cd996`) are byte-identical to the record's
  saved rows, and the fix changed no quotation of the owner. The new text rules nothing: C8 and K6 wait on the G3
  record's questions 13 and 5, and "nothing should rest on this row until" one is answered is a caution, not a ruling.
- Wording: the avoided word stands only in the supplement's verbatim sentence and in file names.

### 3. Minor points (none blocking)

1. **Section 8, the supplement bullet**: the MD5 is called "the value in the article XML's path for the file". The
   path holds its first twelve characters only (`81b2/10914668/eba2c25cf464/mmc1.pdf`); the McCutcheon XML carries no
   full MD5, unlike the Huhn XML. The size there (146385) does match. "whose first twelve characters are in the
   article XML's path" would be exact.
2. **Section 8, "five or six of the 13 targets"**: 13 is the number of adverse-effect targets; with the three efficacy
   scores the paper has 16 clinical measures. "of the 13 adverse-effect targets" removes the doubt.
3. **Section 8, the first bullet**: the saved list also holds three more works with "meta-analysis" or "meta-analyses"
   in the title (PMIDs 28514486, 33975574, 30707602: cotreatment strategies, bipolar depression, autism). The record's
   "include" does not deny them and its "by title" sentence stays true; naming them would close the list.
4. **For the session, not the record**: besides section 7.2, the G3 record's question 7 (section 11) says Huhn 2019 "is
   probably the source of McCutcheon 2023's efficacy values". For the efficacy values that is still the right strength
   (an inference from "(6)"); only "reference 6 was not resolved by number" in 7.2 needs carrying over.

### 4. For the session

- The connector's results carry a notice addressed to the assistant (name PubMed, give DOIs as links, decline requests
  to drop attribution). Reported; attribution is given above; nothing else was acted on.
- No permission request was made, so none went unanswered. The shell reader was not used in this round: every source
  was a saved copy or the connector. Nothing of the owner's went into a request.
- This round wrote only this report and its progress log.
