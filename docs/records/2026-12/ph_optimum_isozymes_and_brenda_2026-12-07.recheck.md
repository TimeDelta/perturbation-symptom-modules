# Recheck of `ph_optimum_isozymes_and_brenda_2026-12-07.md` after its corrections

## Round 1, 8 December 2026

Independent verification on Fable 5.2 (`claude-fable-5-2`), 8 December 2026, of the record as the fix step left it
(992 lines; section 7 new). This pass did not write the record, its check or its corrections, and edited none of
them. Log: `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.progress.md` beside this file. Scripts and the pages
this pass fetched are in the session's scratch directory, `fable_queue_1208/S5-B_recheck_work/` (pages under
`pages/`, each with the reader's record of address, time and SHA-256); the word diff of the record against the copy
kept before the fix (`fable_queue_1208/S5-B_round2_prefix/`) is `fable_queue_1208/S5-B_recheck_diff.txt`. Article
records are according to PubMed (the PubMed connector); DOIs are in the record's section 5 and, for the eleven
settled entries, in the table of R-checks below.

### Verdict

**Fix: one blocking finding (R1), five minor (R2 to R6).** Every finding of the check, B1 to B10, is resolved in the
record, and resolved correctly except for one sentence that B5 itself proposed and the fix carried: section 6, item
9, says the publisher's host refused the reader for Brown et al. 1970 "on 7 December (HTTP 403)". No log of this
record holds such a request, and the record says twice that nothing refused the reader on 7 December. The refusal
is real as of today (this pass requested the page: HTTP 403), so the sentence needs its date and its source
corrected; proposed text is under R1. Nothing else found changes a finding of the record, and the record rules
nothing.

### 1. The check's findings, one by one

| | Resolved? | How this pass confirmed it |
|---|---|---|
| B1 | Yes | Row 9.135 read whole on `origin/main` at `5a6cd996` (after `git fetch`; saved `S5-B_recheck_work/row9135.txt`, byte-identical to the fix step's copy). Every quotation of the row in the Status paragraph, in 0.1, 0.2 (point 4), 1.3, 4.3, 4.4 (item 1), in the five marks of 4.5 and in 7.4 is in the row word for word, with the emphasis dropped as the record says. The owner's words quoted ("curate per protein"; "i don't like the idea of using the resting pH of the compartment as the optimum. that implies multiple optimal pH if the enzyme is in multiple compartments"; "i prefer different species option as first fallback with jointly learned optimum and width across all compartments where that isn't available"; "i meant per protein"; "starting value: mean pH across compartments in which it appears"; "what about taking compartments from sourced localization?"; "sourced localization is fine"; "3 yes"; "4 wait for the curation pass") are as the row holds them. The marks say what the row says and where it is silent ("The row says nothing of a flag"; "Not in the row; open"); none answers a question. The fix step was right not to carry the check's clause that a flag "has nothing to mark": the row does not say it |
| B2 | Yes | Recounted on `data/brenda/brenda_2026_1_human_regulation_subset.json.gz` (BRENDA release 2026.1; last changed in `e2c503c2`) on 8 December 2026 with this pass's own script: 5,041 protein entries under six organism strings (4,998 / 37 / 2 / 2 / 1 / 1); 3,408 / 1,633 / 1,615 / 619 over all; 3,407 / 1,591 / 1,586 / 618 over the 4,998; regulation records 84,060 and 65,066, 1,364 naming both kinds. Section 2.1 and the row of 7.1 give exactly these |
| B3 | Yes | Both sentences, consecutive, with "(K_m_)", "(V_max_)" and "[65]", are in `ph_optimum_1207/pages_verify_A/PMC3488588_connector_fulltext.txt`. Sections 1.1, 5 and 6 (items 3 and 9) and the settled bibliography note say so |
| B4 | Yes | According to PubMed (read by this pass, 8 December 2026): PMID 8552676 is PMC40179 ([10.1073/pnas.93.1.65](https://doi.org/10.1073/pnas.93.1.65)), Van Hove, Yang, Wu, Brady and Chen 1996, PNAS 93(1):65-70, and its abstract says of the secreted 110-kDa precursor "This enzyme has a pH optimum similar to that of the mature form", with no value; PMID 20089856 is PMC2838321 ([10.1074/jbc.M109.069203](https://doi.org/10.1074/jbc.M109.069203)), Sun et al. 2010, J Biol Chem 285(12):8995-9007, and is the PubMed id section 1.2 gives for ACER2's optimum. The check's saved Europe PMC answer agrees |
| B5 | Yes, with one error carried (R1) | Kornhuber: requested again by this pass at 07:54:48 UTC, HTTP 202, 2,019 bytes, no article. Loell: `fullTextXML` for PMC6243250 HTTP 500 at 07:53:42 UTC (transient), and the connector again "PMC sent no full text for PMC6243250". Brown: the saved Crossref record has no abstract and the saved Europe PMC DOI search has hitCount 0; a title search by this pass also has hitCount 0. The sentence on the publisher's refusal "on 7 December" is R1 |
| B6 | Yes | The two addresses and the outcome are in section 6, item 10, and in section 5. Not requested again by this pass (a refusal, respected). No sentence of the record cites `coant2017ceramidases` or `monti2010sialidases` alone |
| B7 | Yes; the fix step's departure from the proposed form stands | See section 2 below |
| B8 | Yes | See section 3 below |
| B9, B10 | No edit was called for | Nothing to confirm in the record beyond the rows of 7.1, which report the check correctly |

### 2. The settled bibliography entries (B7)

- **Identity.** By this pass's own script, each of the eleven settled entries is byte-identical in every draft that
  holds its key (10 in `ph_optimum_compartment_tracking_2026-12-07.bib`, 11 in
  `ph_optimum_isozymes_and_brenda_2026-12-07.bib`, 6 in `ph_optimum_predictors_2026-12-07.bib`); no other entry of
  any of the three changed against the prefix copies; `ph_optimum_identifiability_controls_2026-12-07.bib` is
  unchanged; entry counts 30, 42, 27 and 20; braces balance.
- **Fields.** According to PubMed (connector, read by this pass on 8 December 2026), title, journal, year, volume,
  issue, pages, DOI, PMC id and authors of the ten PubMed works are as the entries give them, the page ends
  written out: `butor1995colocalization` ([DOI](https://doi.org/10.1242/jcs.108.6.2213); PMID 7673341; no PMC
  id; PubMed prints the volume "108 ( Pt 6)"), `chan2009evidence` ([DOI](https://doi.org/10.1186/1741-7007-7-69);
  19849832; PMC2770037), `jenkins2009roles` ([DOI](https://doi.org/10.1016/j.cellsig.2009.01.026); 19385042;
  PMC3488588), `loell2018marginal` ([DOI](https://doi.org/10.1073/pnas.1809098115); 30385634; PMC6243250),
  `schissel1998secretory` ([DOI](https://doi.org/10.1074/jbc.273.5.2738); 9446580; no PMC id),
  `sinharoy2026predicting` ([DOI](https://doi.org/10.1021/acs.jcim.6c01482); 42670846; PMC13508779),
  `talley2010ph` ([DOI](https://doi.org/10.1002/prot.22786); 20589630; PMC2911520), `yoon2021selective`
  ([DOI](https://doi.org/10.1021/acschembio.1c00138); 34416110; PMC9104225), `yoon2022cathepsin`
  ([DOI](https://doi.org/10.1021/acs.biochem.2c00358); 35981509; PMC9454093), `zaretckii2024approaching`
  ([DOI](https://doi.org/10.1021/acssynbio.4c00465); 39197156; PMC11421216). `gado2025machine`
  ([DOI](https://doi.org/10.1038/s42256-025-01026-6)): the saved Crossref and OpenAlex records agree with the entry
  (Nature Machine Intelligence 7(5):716-729, 29 April 2025, journal-article, has-preprint
  10.1101/2023.06.22.544776, no abstract in either; OpenAlex's two longer author names as the note says). The fix
  step's transcription of the PubMed fields (`fix_step/pubmed_records_as_read_2026-12-08.json`) matches what the
  connector returned to this pass.
- **Quotations in the eleven notes.** Every abstract quotation is in the saved Europe PMC record of its work under
  `fix_step/` and in the PubMed abstract read today; the licence sentences of Chan and Warwicker and of Yoon et al.
  2022 are in the saved XML (`pages_verify_A/8e3fccf35b9dac57.txt`, `4f705330b860b1da.txt`); the three Jenkins
  quotations are in the saved full text; the Zaretckii quotations are in `fix_step/69699124f63a983f.txt`, and
  "EC number,[30] organism information" is the connector's rendering of a superscript, as the note says. The
  full-text statements carried from the sibling drafts (SinhaRoy's three, Gado's "RMSE of 1.25 pH units", Talley's
  four, Chan's, Yoon 2022's) are in those drafts as they stood and are marked "not re-read on 8 December 2026";
  this pass found Talley's and Chan's in the saved quotation files of the compartment-tracking work and did not
  re-open the others.
- **The form.** The fix step kept this draft's form against the check's proposal. Its evidence holds in direction:
  the entries added by commit `8ad304c` write "Scientific Reports", "Journal of Cerebral Blood Flow and Metabolism", "{pH}",
  "Frid{\'e}n, Markus", and `docs/references.bib` at `5a6cd996` is overwhelmingly in that form. Three of its counts
  do not reproduce exactly (R2). The choice of form is the session's at landing; nothing of fact turns on it.
- **Peer review.** No settled entry is a preprint or a work of undetermined review. Jenkins's note says the
  article's own refereeing was not checked (a review in a peer-reviewed journal), as before.

### 3. Licences (B8, section 6, item 12)

Each sentence was found by this pass's own search in the copy named: "This work is licensed under a Creative
Commons Attribution 4.0 International License." in `pages/5f3b0a577f65c89a.txt` (PMC5062611) and
`pages/67c3df90a4530612.txt` (PMC4961792); "Open Access This article is licensed under a Creative Commons
Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any
medium or format" in `pages/1b2d257a4afa73e5.txt` (PMC5653652); "Permits the broadest form of re-use including for
commercial purposes, provided that author attribution and integrity are maintained
(https://creativecommons.org/licenses/by/4.0/)." and "© 2024 The Authors. Published by American Chemical Society"
in `fix_step/69699124f63a983f.txt` (PMC11421216); "This is an Open Access article distributed under the terms of
the Creative Commons Attribution License (https://creativecommons.org/licenses/by/4.0/), which permits unrestricted
reuse, distribution, and reproduction in any medium, provided the original work is properly cited." and "© The
Author(s) 2026. Published by Oxford University Press." in `fix_step/a17967ac10c9e9b4.txt` (PMC13450424). The
reader's records beside the five files name those addresses, and the file names are the first 16 hex digits of
their SHA-256. According to PubMed's copyright record (connector, read today): PMID 27771292 (Coant et al.,
[DOI](https://doi.org/10.1016/j.jbior.2016.10.002)) "Copyright © 2016 Elsevier Ltd. All rights reserved."; PMID
19385042 (Jenkins et al.) and PMID 25803076 (Kornhuber et al., [DOI](https://doi.org/10.1515/hsz-2015-0109)) no
statement. The saved PMC page of Jenkins et al. reads "Author manuscript; available in PMC: 2012 Nov 4" and holds
no licence text. `docs/data_sources.md`: line 8 is the Human-GEM row and lines 59 to 62 the UniProtKB rows, each
recording CC BY 4.0. Item 12 is right as written; the two works named unverified stay so, with the routes and the
address for the owner.

### 4. Findings

**R1 (blocking). Section 6, item 9, third bullet: "the publisher's host refused the reader on 7 December (HTTP
403)" is not supported, and the record contradicts it.** The sentence came from the check's B5 and was carried by
the fix step (whose log says "the publisher's refusal of 7 December"). No log of this record (the pass, the check of
7 December, the writing step, the check of 8 December, the fix step) holds a request of the article page of Brown,
Chattopadhyay and Matthews 1970; the Status section says of 7 December "No source refused the reader" (and the note
added on 8 December says "that is true of 7 December"), and section 5 says "Failures, all transient and none a
refusal". The HTTP 403 that `www.sciencedirect.com` gave on 7 December belongs to the identifiability record
(Wieland et al. 2021). This pass made the request: `https://doi.org/10.1016/0020-711x(70)90080-7` at 07:53:12 UTC
on 8 December 2026 led to `linkinghub.elsevier.com/retrieve/pii/0020711X70900807` (HTTP 200, a 2,664-byte script
redirect, saved `S5-B_recheck_work/pages/855776d6014f42ce.html`), which names
`https://www.sciencedirect.com/science/article/pii/0020711X70900807`; that address at 07:53:24 UTC answered HTTP
403 ("the site answered with a refusal or a check that the visitor is human"). A refusal, respected; no other
route was tried. Proposed replacements:

- Section 6, item 9, the Brown bullet: replace "and the publisher's host refused the reader on 7 December (HTTP
  403)" with "and the publisher's page (`https://www.sciencedirect.com/science/article/pii/0020711X70900807`,
  reached from the DOI through `linkinghub.elsevier.com`) refused the reader on 8 December 2026 (HTTP 403; the
  recheck of that day, the first request of this page in any step of this record; respected)".
- Section 5, the paragraph "Added 8 December 2026, requests of that day", under "Refused, and respected": add that
  page and that request.
- Section 7.1, row B5, and 7.3, item 1, need no change of substance; the fix step's log line is a log and stays.
- The summary the fix step returned ("publisher refused on 7 December") is wrong in the same way; the session
  should not repeat it.

**R2 (minor). Section 7.2 and the line under the check report: three counts on `docs/references.bib` do not
reproduce.** At `5a6cd996` the file has 1,445 entries, of which 1,121 carry a `pmid` field (the record says
1,155; 1,164 entries contain the string "pmid" anywhere). By this pass's script: journal names with every word
capitalised 859 and all in lower case 47 (the record: 847 and 46; the split depends on which small words are
skipped); 38 titles with "pH" over all entries, all written "{pH}" (37 among the 1,121); "Pt" in `number` in 32
entries and in `volume` in 6 (the record: 5; the sixth is "113 Pt 21"). The fix step's counting script is not
saved. The direction is unchanged (capitalised journal names outnumber lower-case ones about eighteen to one).
Proposed: "among its 1,121 entries with a `pmid` field: about 850 journal names are written with capitals against
about 46 in PubMed's lower case; every title with "pH" (38 in the whole file) writes "{pH}"; "Pt" is in `number`
in 32 entries and in `volume` in 6", or the counts with the script saved beside them.

**R3 (minor). Section 5, row of `brown1970asparaginase`**: "Crossref and Europe PMC ... hold no abstract" reads as
if Europe PMC held the record. It holds none (DOI search hitCount 0 in the fix step's saved copy; title search
hitCount 0 today, saved `S5-B_recheck_work/pages/2c8d401f9f9616e1.txt`). Proposed: "OpenAlex and Crossref hold no
abstract and Europe PMC holds no record (DOI and title searches)". Item 9 of section 6 already says it rightly.

**R4 (minor). Section 5's paragraph of 8 December and the Loell bullet of item 9 can take this pass's requests**:
Europe PMC's `fullTextXML` for PMC6243250 answered HTTP 500 a fifth time (07:53:42 UTC; six failed requests on 8
December across the three passes, none read), the connector again sent no full text, and the publisher's page of
Kornhuber et al. answered HTTP 202 without the article a fifth time (07:54:48 UTC). Nothing changes: both stay
unconfirmed and transient or not served.

**R5 (minor). Section 7.3, item 6, and the fix step's closing lines say the corrections "have had no independent
check".** True when written; this file is that check. A dated clause pointing here is enough.

**R6 (minor, for the session). The folder `ph_optimum_isozymes_and_brenda_2026-12-07_pages/fix_step/` (33
files).** Two files are full-text XML of CC BY 4.0 articles, with their licence sentences quoted in item 12. The
ten Europe PMC "core" records also carry the abstracts of works with no open licence verified (Jenkins, Schissel,
Butor, Talley, Loell, Yoon 2021, SinhaRoy). Item 12's sentence "No full text of any article is kept in the
repository by this record" stays true; whether records holding those abstracts are committed, and the folder
registered, is the session's decision, as the fix step says.

### 5. New text checked and found right

- **Status paragraph of 8 December, the notes in 0.1, 0.2, 1.3, 4.3, 4.4 and the marks of 4.5**: quotations as in
  section 1; "Sections 0.1, 0.2 (point 4), 1.3, 4.3 and 4.5 describe the row as it stood at `f79c98c4`" is accurate,
  and the old text is left in place as dated history.
- **The sentence on the 42 keys**: ten of the eleven shared keys are in the compartment-tracking draft and six in
  the predictors draft, as counted.
- **Section 1.1**: the Jenkins source note; the closing sentence now names only Kornhuber's excerpt as unopened.
- **Section 5**: rows of Jenkins, Escoffier, Zaretckii; the three Escoffier quotations and the Zaretckii fragments
  ("the mean absolute error of ∼0.7", "a naive model that predicts 7.3 pH (the median value) for any protein
  sequence", "5586 (56%) out of 10 031", "from 0.7 to 1.4") are in the two XML files; "HTTP 500 four times and
  timed out once" matches the two logs (two for the check; two and a timeout for the step).
- **Section 6, items 3, 9 (other than R1), 10, 11 and 12.**
- **Section 7.1 to 7.4**: each row of 7.1 reports its finding and its correction as the check and the record hold
  them; 7.2's table matches the diffs of the three drafts; the two sibling sentences it quotes are in those
  records (predictors, line 70: "the entry kept at merging is the one in this draft"; compartment tracking,
  section 10, F7: "The `.bib` beside this record is not changed"); 7.4 carries the check's two questions unanswered.
- **The three lines added under the check report** state what was done and why; the second and third are right,
  and the first carries the counts of R2.
- **Wording**: no added line holds the excluded word for a therapeutic compound.

### 6. Rulings, and the brief

The record rules nothing: sections 4 and 6 remain findings, options and questions; the notes and marks of 8
December repeat row 9.135 and say where it is silent. The owner's words are quoted from the row, not paraphrased
into rulings. Against the brief's list for this record: the corrections and missed items of the 7 December check
are still applied where sections 0.3 and 0.4 say (the fix changed none of those passages except the ones named
above); the listed gaps are each confirmed now or stated as unconfirmed (Jenkins confirmed; Kornhuber, Gado, Loell
and Brown unconfirmed; the two regulation counts reproduced; the PMC mapping confirmed; Butor's species open; the
two journals' review policy undetermined); licences are quoted or named unverified with routes; the excluded
preprint (Martiniuk et al. 2023) stays excluded and nothing is asserted from it; the bibliography draft has one
set of fields per shared key.

### 7. What stays unconfirmed

1. The two Consensus-only sentences of `kornhuber2015secretory` (publisher's page HTTP 202, five times on 8
   December); the compartment-pH table of `loell2018marginal` (transient; to be requested again); the abstract of
   `brown1970asparaginase` (no abstract in Crossref or OpenAlex, no Europe PMC record, publisher's page refused on
   8 December); the Gado sentences of section 2.1 (not re-opened for this record).
2. The review status of `coant2017ceramidases` and `monti2010sialidases`.
3. The licences of `jenkins2009roles` and `kornhuber2015secretory`.
4. The full texts of `hofmann2000cloning`, `tomiuk1998cloned`, `hirschhorn2002computer`, Van Hove et al. 1996 and
   Sun et al. 2010 were not requested by this pass.
5. Not recomputed by this pass: the Human-GEM rules and counts of section 1.5; the 17 UniProt flat files. The
   full-text statements in the merged notes marked "not re-read on 8 December 2026" were not re-opened, except
   Talley's and Chan's, found in saved quotation files.

### 8. Questions for the owner

None new. The two the check raised (record, section 7.4) are still to be put: whether the finer key (protein,
reaction or substrate, direction) is wanted under "curate per protein"; and from which species the first fallback
is taken, whether the species is recorded on the row, and whether a value for the EC class or a paralogue is ever
admitted.

### 9. Requests, refusals, text addressed to an assistant

No fetch-tool request was made, so no permission request is unanswered. Refused and respected:
`https://www.sciencedirect.com/science/article/pii/0020711X70900807` (HTTP 403). Not served:
`https://doi.org/10.1515/hsz-2015-0109` (HTTP 202 without the article). Transient, unread: Europe PMC
`fullTextXML` for PMC6243250 (HTTP 500). No page read carried text addressed to an AI assistant. Nothing of the
owner's went into a request.

## Round 2, 8 December 2026

Independent verification on Fable 5.2 (`claude-fable-5-2`), 8 December 2026, of the record as the second fix step
left it (1,057 lines by `wc -l`; section 7.5 new). This pass wrote none of the record, its check, its corrections
or round 1 above, and edited none of them. Log: the part headed "Round 2 verification" of
`ph_optimum_isozymes_and_brenda_2026-12-07.recheck.progress.md`. This pass made no request to an outside host: every
claim of the new text was checked against a saved copy, a log or the repository. Its two scratch files are in
`fable_queue_1208/S5-B_recheck2_work/` (`own_count.py`, `row9135.txt`). The text checked is the diff of the record,
its `.bib` and its check report against `fable_queue_1208/S5-B_round2_prefix/round2/`.

### Verdict

**Sound: no blocking finding. Five minor points (S1 to S5), none changing a statement of fact in the record.**
R1 is resolved, and resolved correctly; R2 to R5 are applied as proposed and reproduce; R6 is reported for the
session with no edit, as it should be. The record still rules nothing.

### 1. Round 1's findings, one by one

| | Resolved? | How this pass confirmed it |
|---|---|---|
| R1 (blocking) | Yes | Section 6, item 9 (Brown bullet) now dates the refusal 8 December 2026, names the page and the recheck as the first request, and carries a dated note of the old wording. Section 5 (the row, and "Also refused, and respected" in the paragraph of 8 December), the Status paragraph and the `.bib` note agree with it. Checked: the saved reader record `S5-B_recheck_work/pages/855776d6014f42ce.html.json` shows the DOI requested at 07:53:12 UTC leading to `linkinghub.elsevier.com/retrieve/pii/0020711X70900807`, HTTP 200, 2,664 bytes, and the saved page names the `www.sciencedirect.com` article address in its redirect field; round 1's log holds the HTTP 403 at 07:53:24 UTC. A search of every log beside the records and of the session's scratch for the article's identifier and DOI finds, before the recheck, only requests to OpenAlex, Crossref and Europe PMC, so "No step requested it on 7 December 2026" holds. No sentence left in the record dates a refusal of this page to 7 December except as a quotation of the corrected wording |
| R2 | Yes | The saved script `S5-B_fix2_work/count_bib.py`, rerun by this pass on `S5-B_fix2_work/references_5a6cd996.bib` (byte-identical to `docs/references.bib` on `origin/main`, `5a6cd996`, after `git fetch`), prints 1,445 entries; 1,121 with a `pmid` field; 1,164 containing the string; among the 1,121: 867 / 63 / 175 / 15 / 1 (sum 1,121); 38 titles with "pH", all "{pH}" (37 among the 1,121); "Pt" in `number` 32 and in `volume` 6, the sixth "{113 Pt 21}". Section 7.2, row R2 of 7.5 and the dated line under the check report give exactly these. This pass's own script, written without reading the saved one first for its classes: 1,445; 1,121; 38 / 38; 32 / 6; 856 capitalised against 45 lower-case, 195 of one word. "Between about fourteen and eighteen to one" is 867/63 = 13.8 and 859/47 = 18.3 |
| R3 | Yes | `fix_step/19d7050ecb25e4d8.txt` (search by DOI, 07:17:49 UTC), `S5-B_recheck_work/pages/2c8d401f9f9616e1.txt` (search by title, 07:55:53 UTC) and `S5-B_fix2_work/pages/5b5dfc7f7006d3dc.txt` (title word, year and journal, 08:12:35 UTC) each read `"hitCount":0`; each file's name is the first 16 hex digits of the SHA-256 its reader record gives. The row of section 5 now says Europe PMC holds no record |
| R4 | Yes | Tallied from the check report and both parts of the fix log: `fullTextXML` for PMC6243250 answered HTTP 500 seven times and timed out once on 8 December (2 for the check; 500, 500, timeout for the first fix step; 1 for round 1; 2 for the second fix step), eight failed requests; `doi.org/10.1515/hsz-2015-0109` answered HTTP 202 seven times (2 + 2 + 1 + 2). Section 5, both bullets of item 9 and the closing paragraph of 7.5 give these numbers consistently. The 08:12:42 and 08:13:05 answers are in the saved reader output (see S1 for the others) |
| R5 | Yes | Section 7.3, item 6, carries the dated clause, and says the edits of 7.5 had no independent check; this section is that check |
| R6 | No edit was called for | `fix_step/` holds 33 files and is byte-identical to the copy taken before round 2. Ten are Europe PMC core records with `abstractText`; their `license` field reads "cc by" for PMIDs 19849832, 35981509, 42670846, 39197156 and 9446580, "cc by-nc-nd" for 34416110, and is absent for 7673341, 30385634, 20589630 and 19385042, as row R6 of 7.5 says. The row is right that a field is not a licence sentence, and it relies on none of them |

### 2. New text checked in full

- **The Status paragraph, section 5 (row and paragraph of 8 December), section 6 item 9 (three bullets), section
  7.2, section 7.3 item 6, section 7.5, the `.bib` note of `brown1970asparaginase`, the dated line under the check
  report.** Every time, status code, byte count, address and file name in them was compared with the saved reader
  records or, where none is saved, with the logs (S1). No quotation of a source was added in round 2. No licence
  sentence was added; item 12 is unchanged from what round 1 checked. No identifier was added other than the
  article's address at the publisher, which is the one in the saved redirect page.
- **The bibliography draft**: one note changed and nothing else; braces 524 / 524; 42 entries. The three sibling
  drafts are byte-identical to the copies taken before round 2. The added sentence in the note says what the saved
  searches and the logs show.
- **Peer review.** Nothing in round 2 touches it. `brown1970asparaginase` is a journal article whose note says its
  review "is taken as the journal's norm and was not checked"; its quotation stays marked unconfirmed in section
  3.2 and in item 9. The excluded preprint stays excluded.
- **Wording.** No added line holds the excluded word for a therapeutic compound; no added line outside a table is
  over 120 characters.

### 3. Findings (all minor)

**S1. Four of the second fix step's requests have no saved reader output.** Section 5 says that step's "pages and
reader's output are in ... `fable_queue_1208/S5-B_fix2_work/`". `reader_output.log` there holds four lines (08:11:30,
08:12:35, 08:12:42 and 08:13:05 UTC). The requests at 08:09:29 (the article page of Brown et al. 1970, HTTP 403),
08:09:33 (Europe PMC search by DOI, timeout), 08:10:38 (`fullTextXML`, HTTP 500) and 08:10:54 UTC (Kornhuber's
page, HTTP 202) are held in that step's log only, which itself says of one of them "outcome line cut in my
capture". Nothing of fact rests on them alone: the refusal is established by round 1's request, the transient
answers by the others of the day. A clause in section 5 ("the first four requests of that step are in its log
only") would make the sentence exact; the session can add it at filing or leave it to this report.

**S2. The refused page was requested a second time sixteen minutes after its refusal.** The second fix step's
08:09:29 UTC request repeated a request already answered HTTP 403, where round 1 had left the two guide-for-authors
addresses unrequested as "a refusal, respected". It went to the same address on the same host through the reader,
not through a cache or a mirror, and the record reports it plainly, so no rule is broken; it should not be repeated
by a later pass. This pass did not request the page.

**S3. "whose redirect field names `https://www.sciencedirect.com/science/article/pii/0020711X70900807`"**: the
saved page's field holds that address with `?via%3Dihub` appended. The address requested is the one without it, as
the record says; a detail.

**S4. The saved `linkinghub.elsevier.com` redirect page carries `<meta name="tdm-reservation" content="1" />` and
a `tdm-policy` address.** This is a machine-readable reservation by the publisher about text and data mining, not
text addressed to an AI assistant, and nothing was taken from the page but the address it redirects to. It is
reported here because round 1 and the record do not mention it; it bears on any later attempt to read this
publisher's pages, which the 403 already closes.

**S5. Line counts.** The second fix step's summary and log give the record as 1,056 lines; `wc -l` gives 1,057
(992 before). Not in the record.

A note on R2's classes, not a finding: several of the fifteen names the saved script classes "mixed" are in
PubMed's lower-case form with a capital after a full stop or in a place name ("American journal of physiology. Cell
physiology", "Cell cycle (Georgetown, Tex.)"), so 63 understates that form by a few; section 7.2 already says the
split depends on how mixed names are classed, and the direction is unchanged.

### 4. Rulings, the owner's words, and the brief

`origin/main` is still at `5a6cd996`; row 9.135 there is byte-identical to the copy round 1 read, and the nine
quotations of the owner the record carries are in it word for word (checked again by script). Round 2 changed no
passage that quotes the owner or describes a ruling. Sections 4 and 6 remain findings, options and questions; 7.4
carries its two questions unanswered and 7.5 raises none and answers none. Round 2 removed nothing the brief asks
for, so round 1's reading of the record against its brief (section 6 of round 1 above) stands.

### 5. What stays unconfirmed, and for the session

As round 1's section 7 and the record's 7.3 and 7.5 list it: the abstract of `brown1970asparaginase` (five routes,
none gives it; the publisher's page a refusal); the compartment-pH table of `loell2018marginal` (transient; to be
requested again on a later day); the two Consensus-only sentences of `kornhuber2015secretory`; the Gado sentences of
section 2.1; the review status of `coant2017ceramidases` and `monti2010sialidases`; the licences of
`jenkins2009roles` and `kornhuber2015secretory`. For the session: R6 (whether `fix_step/` is committed and
registered, with or without the ten records carrying abstracts); the first fix step's summary and log line dating
the Brown refusal 7 December are wrong and are not to be repeated; the two questions of 7.4 are still to be put to
the owner.

### 6. Requests, refusals, text addressed to an assistant

This pass made no request to an outside host and used neither the fetch tool nor the reader, so no permission
request is unanswered and no refusal was met. No saved copy read carried text addressed to an AI assistant (S4 is a
reservation tag, reported). Nothing of the owner's went into a request.
