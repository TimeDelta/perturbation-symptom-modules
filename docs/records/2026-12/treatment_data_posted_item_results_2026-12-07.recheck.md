# Recheck of the record `treatment_data_posted_item_results_2026-12-07.md` (pass G1 as filed by pass S4)

## Round 1, 8 December 2026

**Model.** Fable 5.2 (`claude-fable-5-2`), no fallback. Progress log:
`treatment_data_posted_item_results_2026-12-07.recheck.progress.md`. Working files (reruns, the PubMed records read,
two pages): `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_G1_recheck_work/`.
Nothing but this report and its log was written. No graph is involved: the record measures a data source.

**Verdict: fix.** One blocking finding, repairable in the record and its bibliography draft. Every finding of the
7 December check is resolved in the record, and the text S4 added holds against its sources except where listed below.

### 1. The findings of the 7 December check, one by one

| Check finding | Resolved in the record? | How confirmed here |
|---|---|---|
| Correction 1: NCT01138007 posts items 1, 2, 6, 7, 8; 20 whole-scale trials, MADRS 7, 19 partial, 16 of 20 controlled | yes (G1-1): brief answer, 1.2, section 2 heading, MADRS table and counts, section 3 heading, section 5 table and points 2 and 7 | cache re-opened (`mine.py`): the outcome's description and its row labels ("Item 1: Week 1 ...", "Item 2: ...") are as the record says; 20 - 4 uncontrolled (NCT00330616, NCT01370499, NCT01155661, NCT04829318) = 16 |
| Correction 2: 22 trials against the log's 19 | yes (G1-2), section 4 | the list has 22 names |
| Correction 3: `g1_driver.py` not on disk | yes (G1-3), section 8 point 1, 9.1, Files | not in scratch or in `pass/` |
| Correction 4: "can actually score" | yes (G1-4), section 7 | - |
| Correction 5: duloxetine's verdict | yes (G1-5), section 7 | - |
| Correction 6: NCT00840034 is an add-on trial | yes (G1-6), section 2 third table | - |
| Correction 7: sponsors | yes (G1-7), section 5 table | - |
| 3.1: which trials separated; three of six new rows are nulls | yes (G1-8, G1-9; section 10.1, brief answer, section 7) | every posted figure of 10.1 re-read in the cache and found as written (brexanolone p 0.0013, 0.0252, 0.0160, 0.008; zuranolone 0.0028, < 0.0001; bupropion 0.805, 0.853 and the three MADRS changes; eszopiclone -10.0, -9.3, -9.5; duloxetine 0.397; lithium -22.8 against -20.1, 173 and 176 analysed, no analysis posted) |
| 3.2: second sources exist | yes (G1-10; 6, 8 point 3, 10.2) | the nine PMIDs re-read through the PubMed connector (section 2 below) |
| 3.3: limit of the 141 names | yes, 1.2 last bullet | - |
| 3.4: BPRS and SANS checked too | yes, section 2 PANSS paragraph | - |
| 3.5: time points as a second axis | yes, section 5 point 3 | - |
| Section 4 table: "two profiles and five single-item checks" | yes, section 7 closing ("two rows ... one a null ... one an add-on") | - |
| Section 4 table: the lower end of "about 19 to 29" carries the same caveat | **partly**: the caveat is in the brief answer; the tier table of section 7 still shows 13, 19 and "about 19 to 29" unmarked | minor 4 below |

The counts the record restates from the check were rerun: `verify_G1/v1_counts.py` gives 141 files, 7,035 records,
5,148 distinct trials, 10 empty names, 3,462 values in 39 trials, 966 analyses, 107 candidates in 54 trials; my own
count of the cache gives 233 request addresses from 15:33:20 to 15:40:33 UTC; the check's re-fetch cache holds 4
requests at 15:58:05 to 15:58:12 UTC, so the record's 237 is right. The copies in the record's `pass/` and `check/`
folders are byte-identical to the scratch originals.

### 2. Text S4 added or changed (header, 0.1 to 0.3, the marks, sections 9 to 11, the bibliography draft)

What holds:

- **Section 9.3, licence.** Every sentence quoted from NLM's web policies is word for word on the saved page
  (`_pages/c8b7026b5c3fcfd1.html`; SHA-256 matches its record and the prefix quoted). The saved registry terms page
  (`b00565123b8c9ffe.html`, hash matches) holds 177 characters of visible text and no terms, as the record says. The
  quotation of `docs/data_sources.md` matches rows 43 and 44 on `origin/main` `5a6cd996`, with its elision marked.
  "Not verified for sponsor-entered results" is the right reading of what was read.
- **Section 9.1, routes.** The pass's log (lines 16 to 20, 42 to 45) and the cache carry what the table says:
  the script unmodified, `--pause 1.5`, the stub of 141 names, 233 requests; the refusal of the driver with the
  words "Unauthorized Access"; the check's 4 requests. The CLAUDE.md quotations ("those three scripts' requests to
  those paths and nothing else"; the heading of the 6 December ruling; "use the connectors and the providers'
  programmatic services where they exist") are word for word. The finding is put to the owner with three readings
  and nothing is ruled.
- **Section 10.1 and 10.2, journal reports.** According to PubMed, all ten records exist with the identifiers given:
  [10.4088/JCP.14m09619](https://doi.org/10.4088/JCP.14m09619) (PMID 27035159),
  [10.1016/j.jad.2014.06.006](https://doi.org/10.1016/j.jad.2014.06.006) (24995890),
  [10.1185/03007995.2015.1037732](https://doi.org/10.1185/03007995.2015.1037732) (25894953),
  [10.1097/JCP.0000000000000302](https://doi.org/10.1097/JCP.0000000000000302) (25815754),
  [10.4088/JCP.15m09972](https://doi.org/10.4088/JCP.15m09972) (27685842),
  [10.4088/JCP.22m14445](https://doi.org/10.4088/JCP.22m14445) (36811520),
  [10.1001/jamapsychiatry.2021.1559](https://doi.org/10.1001/jamapsychiatry.2021.1559) (34190962),
  [10.1176/appi.ajp.20220785](https://doi.org/10.1176/appi.ajp.20220785) (37491938),
  [10.1176/appi.ajp.20220459](https://doi.org/10.1176/appi.ajp.20220459) (37132201),
  [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9) (25505693). The five quotations of 10.1 are
  word for word in the abstracts; Bourin et al. give 173 and 183 randomised and -22.8 against -20.1; Ball et al. 2016
  give 231, 230 and 240. In the bibliography draft every title, author list, year, volume, issue and page field
  matches the PubMed record (the Europe PMC confirmation was not repeated here).
- **Header and "No graph".** `configs/centrally_acting_drugs.csv` is the same blob (`9d98ca07`) at `f79c98c4` and at
  `origin/main` `5a6cd996`. The models are named for each part; the lithium finding is flagged as Opus-found and
  Fable-confirmed (recheck record, row C8), and it is confirmed again here.
- **The owner.** The record quotes no ruling of the owner beyond CLAUDE.md's text and rules nothing; row 9.162 on
  `origin/main` names test 3 as the record uses it. Every question of the brief that falls to G1 is answered (route
  per record, the registry peer-review question kept as the owner's, licence with routes, bibliography draft, saved
  pages, logs under headings, models, no graph).

### 3. Blocking

**B1. Bourin et al. 2014 is cited as settling "lithium separated" without its review status, against what the G3
record now says of the same work.**

- Where: header ("confirmed on Fable"), 0.1 ("only three of those six come from trials that separated ... lithium
  added to quetiapine XR"), 0.2 row G1-13, the brief answer, 10.1 (row "lithium" and the second bullet under "What
  follows"), 9.4 ("the nine journal reports are articles in MEDLINE-indexed journals, taken as peer reviewed on that
  basis"), and the note of `bourin2014lithium` in the bibliography draft.
- Evidence: a PubMed search of the ten PMIDs with `medline[sb]` returns nine; PMID 25505693 (International Journal
  of Bipolar Disorders) is not a MEDLINE record. The G3 record, after its own check's finding 3 (its C-3; lines 849
  to 873, 921, 1032 to 1049, question 13), holds this work as one whose peer review was not read from the journal
  (robots refusal; DOAJ reads "Single anonymous peer review"), "never cited alone" until the owner answers its
  question 13, and notes that PubMed holds no other report of the trial. Its bibliography note says so; the G1
  draft's note for the same key says only "Abstract only held" and omits both the status and that the body was read
  at Europe PMC on 8 December. The G1 record was written at 05:24 UTC, before that correction, and was not updated.
- Why it blocks: CLAUDE.md, "A source whose peer review cannot be determined is kept and never cited alone", asks
  that the status be stated in the note and that a claim citing the work also cite an independent source of known
  review. Here the only other source is the registry's own posted LS means (-22.8, -20.1, no analysis), whose
  standing is the record's own open question 2. The record's headline count ("three ... from trials that separated",
  "one profile with an effect" for compounds in the list) therefore rests, for lithium, on a source the sibling
  record treats as undetermined, and the two records would be filed saying different things about one citation.
- Repair: mark the lithium "yes" in 10.1, 0.1, 0.2 and the brief answer as resting on one article whose review
  status is with the owner (G3 record, question 13) beside the registry's posted means; add Bourin to 9.4's
  peer-review bullet as the tenth report with that status; add the cross-reference in section 11; bring the bib
  note into line with the G3 draft's (and say the key is in both drafts, so the session appends it once).

### 4. Minor

1. **The zuranolone example in section 4 is from the trial that failed.** NCT03672175 is MOUNTAIN, which the
   record's own 10.1 says "did not meet its primary endpoint" (posted p 0.6638 for 20 mg and 0.1158 for 30 mg, read
   in the cache). The retained sentence "the largest posted differences for brexanolone and zuranolone sit on sleep,
   anxiety and genital items" reads a zuranolone profile from it, the same over-reading G1-9 corrects for
   edivoxetine. Likewise section 7's "four trials come with per-item intervals already posted": one of the four is
   this trial, so intervals from trials that separated are three trials and 748 of the 816 contrasts. Neither is
   marked.
2. **9.1, first row:** "the connector's trial-details tool" for NCT00296517; the pass's log says "the connector's
   endpoint tool". Name it as the log does.
3. **10.1, last bullet:** "two trials of the same compound in these tables" for 0.24 over 7 pairs. In the G3 record
   (line 939) one of the seven pairs is duloxetine's pooled row of the earlier record against its registry trial,
   and the limits stated there (seven pairs, no test, rounding ties) are dropped here.
4. **Section 7 tier table** still shows 13, 19 and "about 19 to 29" with no mark inside the table; the check asked
   that the lower end be read with the null caveat. Section 5 point 4, "Six trials post two active doses", counts
   NCT01138007; among the 20 whole-scale trials it is five.
5. **9.2:** the words "a soft prior, never a label" are the evidence module's docstring, which cites decisions 9.49
   and 9.50; row 9.60 on `origin/main` does not contain them. Attribute the quotation to the module.
6. **9.3, routes tried.** Two more routes were tried in this round and can be listed: NLM's terms for downloaded
   data, `https://www.nlm.nih.gov/databases/download/terms_and_conditions.html` (read 8 December 2026, 07:19 UTC,
   shell reader, robots allowed, SHA-256 `f1fb494447a54d21...`, saved in this round's working folder), which covers
   data from NLM's FTP servers and does not name the registry's posted results ("NLM does not provide legal advice
   regarding copyright, fair use, or other aspects of intellectual property rights"); and the registry's classic
   terms page, `https://classic.clinicaltrials.gov/ct2/about-site/terms-conditions`, a search result, **refused by
   the site's robots file** (07:19:27 UTC, respected; not read through the fetch tool, an archive or a mirror). The
   search engine's summary of that page says some data may be subject to third parties' copyright; that is a summary
   and not a sentence read on a page, so it is not a quotation. "Not verified" stands.
7. **9.4, basis for the nine.** "MEDLINE-indexed, taken as peer reviewed on that basis" is confirmed as a fact for
   the nine; whether that basis suffices is part of the G3 record's question 13 and a cross-reference would keep the
   two records together.

### 5. Not rechecked

The section 2 and 3 table rows beyond those named above (the 7 December check matched every row against the cache);
the Europe PMC side of the bibliography fields; the 0.24 figure itself (taken from the G3 record, which has its own
recheck).

### 6. Source rules in this round

- PubMed connector: one metadata call (ten PMIDs) and one search. Each answer carried the connector's standing
  "Important Legal Requirement" notice asking that PubMed be named and DOIs be given as links, and that requests to
  drop attribution be declined. Reported here; attribution is given above; nothing else was acted on.
- Shell reader: two addresses, one read, one robots refusal (respected). No 429, 500 or 503.
- One web search. No permission request was made, so none went unanswered. Nothing of the owner's went into a
  request. No request was made to `clinicaltrials.gov/api/`.

## Round 2, 8 December 2026

**Model.** Fable 5.2 (`claude-fable-5-2`), no fallback. Log: the "Round 2" section of
`treatment_data_posted_item_results_2026-12-07.recheck.progress.md`. Nothing but this section and that log was
written. No graph is involved: the record measures a data source.

**Verdict: sound.** No blocking finding remains. All eight findings of round 1 are resolved, and resolved correctly;
the text added by the fix holds against every source it names. Five minor points are listed in section 3; none changes
what the record says.

### 1. The findings of round 1, one by one

The fix was read as a diff of the record and the bibliography draft against the pre-fix copy
(`scratchpad/fable_queue_1208/S4-G1_round2_prefix/`): 29 anchored replacements, the closing section, one bibliography
note and one comment, four files added to `_pages`, `fix/edits1.py`. The pass's log is unchanged.

| Finding | Resolved? | How confirmed in this round |
|---|---|---|
| B1 / R-1, Bourin et al. 2014 | yes: header, 0.1, 0.2 row G1-13, the brief answer, 4, 7 (table and closing paragraph), 9.4, 10.1 (intro, row, second bullet), question 5 of section 11, the bibliography note | According to PubMed (the connector, this round): the ten PMIDs with `medline[sb]` return nine, without 25505693; the record of PMID 25505693, [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9), PMC4224669, has "a statistically significant treatment group difference of -2.69 (p < 0.001)", 173 and 183 randomised, -22.8 against -20.1; the search the record names (lithium, quetiapine XR, add-on, acute mania, randomized) returns that article alone, and so does a search of mine for "NCT00931723 OR D144AC00003". Saved Europe PMC answer `_pages/c8df80f2355a3900.txt` (hash matches its record; 07:53:45 UTC, 200): `hitCount` 1, the same article. The G3 record's saved pages re-opened: `788421e50cc77016.txt` has "a significant between-group difference of −2.69 (95% CI, −4.09 to −1.29; p < 0.001)", received 9 June and accepted 20 October 2014, and no "peer review" string; `80a285481ba0e836.txt` has `"review_process": ["Single anonymous peer review"]`. The G3 record's lines (849 to 873, 921, 1024 to 1050, question 13 at 1137) say what the G1 record now reports of them; question 5's options (a), (b), (c) are the G3 record's, shortened to the one work, and it is said to be the same question. The cache: -22.8 (SE 0.706, n 173) against -20.1 (0.711, n 176), no analysis posted. The bibliography note equals the G3 draft's but for the question pointers |
| Minor 1 / R-2, zuranolone example and the four trials with intervals | yes: 4 (example and closing paragraph), 5 (table), 7 | the cache: NCT03672175 primary -11.1 (n 141), -11.5 (152), -12.5 (153), posted p 0.6638 and 0.1158; `pass/item_analyses.csv` recounted: 442 + 221 + 85 + 68 = 816, 748 without NCT03672175; NCT02942004's posted p 0.0013 and 0.0252, so "only brexanolone's is from a trial with a posted analysis showing separation" is right for the five examples |
| Minor 2 / R-3, "endpoint tool" | yes, 9.1 | the pass's log, line 37 of the scratch original (line 41 of the record's combined log) |
| Minor 3 / R-4, the 0.24 bullet | yes, 10.1 | the G3 record, lines 938 to 945: the seven values, "duloxetine's pooled row against its registry trial 0.50", the limits and "a caution, not a finding" are word for word |
| Minor 4 / R-5, tier table and dose arms | yes, 7 and 5 point 4 | the cache: two active arms against placebo in NCT02942004, NCT03672175, NCT01173601, NCT01187407, NCT00616655 and NCT01138007 |
| Minor 5 / R-6, "a soft prior, never a label" | yes, 9.2 and 6 | `origin/main` `5a6cd996`: the module's lines 25 to 26 carry the sentence as quoted; row 9.60 holds neither "soft prior" nor "grade"; row 9.49 has "(grade C, D or E) and never trains as a label" |
| Minor 6 / R-7, two more licence routes | yes, 9.3 | `_pages/f1fb494447a54d21.html` (hash matches its record): both quoted sentences are on the page, which is about FTP downloads and does not name posted results; the classic terms page requested through the shell reader at 08:08:35 UTC: "the site's robots file disallows this address for automated readers", respected |
| Minor 7 / R-8, basis for the nine | yes, 9.4 and question 5 | the PubMed search above; part (c) of the G3 record's question 13 reads as cross-referenced |

No finding was disputed by the fix, so there is nothing to judge on that side.

### 2. The new text, the owner, the brief

- **Quotations.** The CLAUDE.md phrases in the new text ("A source whose peer review cannot be determined is kept and
  never cited alone"; "an independent source of known peer review") are word for word. No ruling of the owner is
  quoted beyond CLAUDE.md, and none is paraphrased into one.
- **Nothing is ruled.** The record says how it treats the article "until the owner answers" (as in option (b), the
  stricter reading) and gives what follows under (a) and under (b); the conditional counts agree in every place
  that states them (0.1, 1.2, 7, 10.1, section 11, the closing section): three rows and one in the compound list
  under (a), two and none established under (b).
- **Peer-review handling.** The registry's posted means are correctly not counted as "an independent source of
  known peer review", and the tie to question 2 is stated. A second report was looked for in two indexes before
  absence was written.
- **Licence.** "Not verified" stands on five routes named; the address for the owner is given.
- **The brief.** What round 1 found answered is still answered (route per record, the registry question kept as the
  owner's, licence with routes, bibliography draft, saved pages, logs, models, no graph); the fix added to these and
  removed nothing.
- **Form.** Emphasis markers pair within every paragraph, list item and table row; the avoided word appears only in
  a file name and a column name. All four `_pages` hashes match their records.

### 3. Minor

1. **Bibliography note of `bourin2014lithium`:** it opens "Abstract only held" and then says "Body also read at
   Europe PMC (PMC4224669)". The two halves sit awkwardly together; "Abstract held; body also read at Europe PMC ..."
   would say what is held. The wording is the G3 draft's, so the two are changed together or not at all.
2. **Marks in the tier table of section 7:** "[marked after the recheck, R-5 and R-1]" and the bare "[R-5]" are not
   the form the legend in the header gives ("[corrected after the recheck, R-n]"). Readable as they are.
3. **0.1, "Three rule questions stand with the owner":** section 11 lists five questions. The three named are the
   rule questions and the other two (licence; how null and add-on rows are read) are of another kind, but a reader
   of 0.1 alone is not told there are five.
4. **0.2 row G1-8** still reads "with an effect: brexanolone, zuranolone, lithium add-on" with no mark; the caveat is
   in the next-but-four row (G1-13) and in every prose place, so nothing is misread.
5. **`_pages/f1fb494447a54d21.html.json`:** its `saved_as` field names the round 1 working folder (the record's Files
   section says so). The closing table's "the pass's log, line 37" is the scratch original's line; in the record's
   combined log the sentence is at line 41.

### 4. Not rechecked in this round

The 0.24 figure (the G3 record's, with its own recheck); the Europe PMC side of the other nine bibliography entries;
the tables of sections 2 and 3 beyond the rows named above; the journal's own pages (the G3 correction met robots
refusals there, and they were not requested again).

### 5. Source rules in this round

- PubMed connector: three searches and one record. The record's answer carried the connector's standing "Important
  Legal Requirement" notice (name PubMed, give DOIs as links, decline requests to drop attribution). That is text
  addressed to an assistant: reported here, attribution is given above, nothing else was acted on.
- Shell reader: one address, the registry's classic terms page, refused by the site's robots file and respected. No
  429, 500, 503 or timeout.
- No permission request was made, so none went unanswered. Nothing of the owner's went into a request. No request
  was made to `clinicaltrials.gov/api/`.
