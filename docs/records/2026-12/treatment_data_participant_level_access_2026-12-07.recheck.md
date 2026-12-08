# Recheck of the record `treatment_data_participant_level_access_2026-12-07.md` (pass G2 as filed by pass S4)

## Round 1, 8 December 2026

Written on Fable 5.2 (`claude-fable-5-2`), no fallback. Progress log:
`treatment_data_participant_level_access_2026-12-07.recheck.progress.md`. Working files (own text extraction of the
saved pages, scripts, the word diff, two newly saved pages) are in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_G2_recheck_work/`.
Nothing here is measured on a graph. The decision log was read on `origin/main` at `5a6cd996`. This recheck wrote only
this report and its log; the record is unchanged.

### 1. Verdict

**Fix.** One blocking finding, repairable in the record: the record leaves the wording of NIH notice NOT-OD-25-081
unconfirmed after one route, and no second source was tried; a second NIH publication states the notice's number,
title and substance and is readable by the shell reader (section 4 below). Everything else holds: all nine corrections
and every missing item of the 7 December check are applied and applied correctly, every quotation S4 added is in its
saved page, the owner's words and rows 9.131 and 9.162 are carried correctly, and the record rules nothing. Six minor
points are listed in section 5.

### 2. The 7 December check's findings, one by one

| Finding of the check | In the record | Verified against |
|---|---|---|
| Permission groups are public, and there are two (its section 5.1; correction 1) | G2-1: section 1 item 7, the table added in 3.4, 9 step 3, 10, and 0.1 | The five saved Study pages (`check_pages/b/a32476d32610944f.html`, `check_pages/c/052fb8478c82729f.html`, `112cee4245b5fd3d.html`, `a7f36701a858ff64.html`, `b55c89b70621bf5c.html`): 2148, 2081, 2158 and 2147 print "NDA-GRU" with "Data Use Limitations: Limited to General Research Use."; 2199 prints "NIMH Data Archive" on ids 1307 and 1336. The certification sentence "Access to shared record-level data in NDA is provisioned at the level of a Permission Group." is in the saved PDF. Resolved. |
| "none of the five routes is closed to a graduate student's project" too strong (correction 2) | G2-2: section 1 item 1 rewritten with the check's four-part statement | Matches the check's wording. Section 7's row "Can the owner be the named requester?" is consistent with it. Resolved. |
| Federal Register notice readable on reginfo.gov (5.2; correction 3) | G2-3: new section 3.5; 1 item 7; 10 | Every field quoted from the ICR page is in `check_pages/b/4699dd49f8b1b20c.html`; "[FR Doc. 2026-11045 Filed 6-2-26; 8:45 am]", vol. 91 no. 106, 950 responses at "90/60" hours (so 90 minutes) in `check_pages/d/36f211dabb3c7d8d.pdf`; both A.15 sentences and "Date: April 29, 2026" in `check_pages/d/d4b2697889d74ca7.txt`. Resolved. |
| "six" and "ten" collection pages; eleven saved (correction 4) | G2-4: sections 2 and 10 | Eleven collection pages are in `_pages` (ten under `collections/` and 2148 at the top). Resolved. |
| "Requires IRB Approval: Yes / No" (correction 5) | G2-5: 3.3 | "Requires IRB Approval: Yes No" in the certification. Resolved. |
| Raw-dataset sentence is Lilly's; GSK's says "dataset" (correction 6) | G2-6: 4.2 | Both sentences found, each on its own member page. Resolved. |
| The owner need not create an account first (correction 7) | G2-7: 9 step 3 | Both tutorial sentences are in the April 2024 tutorial, on pages 5 and 9 as cited (pdftotext, page by page). Resolved. |
| STAR\*D "item scores at each visit" unsupported (correction 8) | G2-8: section 8 | "IVR Form" 4041, "Research Outcomes Assessors" 1857, "Clinic Visit" 3680 are on the saved collection page; the schedule is marked as general knowledge, not verified. Resolved. |
| Vortioxetine under Lundbeck and asenapine under MSD unconfirmed (correction 9) | G2-9: both rows of section 8 carry "unconfirmed" in the table | Lundbeck's date rule and MSD's exception are on the saved member pages. Resolved. |
| Review-time sentence also in the 2021 tutorial (5.3) | 3.3, review-time row | `pages/05372ad7d6e100bd.pdf` is headed "Last Updated: SEPTEMBER 2021" and has the sentence on its page 8. Resolved. |
| Banner on every rendered page, not every page (5.4) | 3.1 | The banner sentence is in 18 of the 71 extracted texts: the pass's landing page and eleven collection pages, and six of the check's pages; not in the dictionary JSON. The record's "on 12 saved pages" (0.2) is right for the pass's pages. Resolved. |
| NIH notice NOT-OD-25-081 (7.1) | 3.3 pointer; 12.1; question 3 | Carried as the check gave it, flagged as an unverified rendering, with the route put to the owner. Correctly cautious, but see section 4: no second source was tried. **Open.** |
| Eight smaller omissions (7.2) | 3.3 (three certification points), 3.4 (STEP-BD, EMBARC), 4.2 (Vivli 5.4 months as a search summary; 200 to 139 days), 10 (sweep; Clinical Study Data Request's terms) | Each quotation found in its saved file (certification sections 3 and 4 and term 1; "RAD Randomization", "PAD Randomization", "REFD Randomization"; "step pathway", "days since randomization"; "Blinded Clinical Trial: Yes"; "three treatment conditions (n=225 each)"; "from 200 days in 2018 to 139 days in 2019"). Resolved. |
| The check's table of whether each conclusion follows (8) | section 13 | A faithful shortening; the two quotations of row 9.162 in it are on `origin/main`. Resolved. |
| Not done by the check (9) | 10; 12.2 | Carried. Resolved. |

No finding was disputed by S4, so none is judged here on that ground.

### 3. The text S4 added or changed

Found by a word diff of the record against the pass's original (`S4_G2_recheck_work/worddiff.txt`): the header,
section 0, the marked insertions in sections 1 to 10, and sections 12 to 14 and "Files". The record's `pass/` and
`check/` copies are byte-identical to the scratch originals.

- **Quotations.** I re-extracted all 71 files of `_pages` (a copy of the check's `extract.py`) and searched every
  quoted fragment of the whole record, old and new. 230 were found verbatim at the first pass; the rest were table
  artefacts of my splitter, line-break differences ("consent-based" broken across a line in the PDF; the GSK and
  Vivli fragments the record joins with a slash), or quotations of the pass, the check, the logs, CLAUDE.md and the
  decision rows, each of which I then found in its source. No quotation of a provider's page is absent from its saved
  copy.
- **Saved files.** SHA-256 of 70 of 70 files with a reader's record matches the record (`ssa.txt`, the check's own
  text of the Word file, has none). Every `pages/...` and `check_pages/...` path the record names exists, and every
  address it gives as read has a reader's record, except the two read with the fetch tool, which the record says.
- **Counts S4 states.** "145 of 149", "56 saved files", "55 of 55": as the check reports them. "Twelve key
  quotations": the list in 0.2 has twelve members and all twelve are in the saved files.
- **Logs.** The record's `.progress.md` carries the pass's 236 and the check's 63 non-empty log lines with none missing.
  The two log quotations in 12.1 and 12.2 are in the logs (the denial at the pass's step 5, the fetch-tool reading at
  the check's step 4).
- **CLAUDE.md.** The two sentences quoted in 12.1 are exact.
- **"the Opus critic of the G3 check and the Fable recheck both read it so"** (12.1): the critic's table has the
  notice as "Not shown ... a question for the signing official or the archive, not a finding", and
  `treatment_data_g3_check_recheck_2026-12-08.md` confirms it. Holds.
- **Licences and peer review (12.3).** The record takes no data and cites no paper; the bibliography file says so.
  Nothing to verify beyond that.
- **Wording rule.** The barred word does not occur in the record.
- **Text addressed to an assistant.** A search of the 71 extracted texts found none.

### 4. Blocking finding

**B1. The NIH notice's wording is left unconfirmed with one route tried; a second NIH source is readable.**
Section 12.1 prints three segments in a block quotation and then says "the wording above is not a verified
quotation"; section 14 question 5 lists the notice among "pages only a browser can open". CLAUDE.md: "Always try to
find a second reputable source when one fails", and for a refused page, "Record the refusal and use the provider's
other publications". Neither the check nor S4 tried one.

I did, on 8 December 2026. A web search returned NIH's own Extramural Nexus news item on the notice. Read with
`experiments/read_public_page.py` at 07:25 UTC (HTTP 200, robots file allowed it, no check on the visitor):
`https://grants.nih.gov/news-events/nih-extramural-nexus-news/2025/05/protecting-human-genomic-data-when-developing-generative-artificial-intelligence-tools-and-applications`,
saved `S4_G2_recheck_work/pages/ced6286ae9050b4b.html` (SHA-256
`ced6286ae9050b4b1dbacebb35aff8fce1599aee4aa5ba43d732827c7e286126`). Dated "May 22, 2025", it reads:

> "NIH issued a Guide notice ( NOT-OD-25-081 ) clarifying how to protect human genomic data obtained from NIH
> controlled-access repositories when using and developing generative artificial intelligence (AI) models consistent
> with the Genomic Data Sharing (GDS) Policy. The Guide notice, " Protecting Human Genomic Data when Developing
> Generative Artificial Intelligence Tools and Applications ," includes 1) a reminder that the GDS Policy does not
> allow users to share controlled-access data or their data derivatives with unauthorized users, including public
> generative AI tools, and 2) prohibits sharing of generative AI models and their parameters trained on human genomic
> data obtained from NIH controlled-access repositories. NIH intends to release future guidance outlining the
> responsible use and sharing of generative AI models based on controlled-access data."

What this settles and what it does not:

- Settled by a verified reading: the notice exists under that number and title, and NIH's own summary of it is that
  the GDS Policy "does not allow users to share controlled-access data or their data derivatives with unauthorized
  users, including public generative AI tools". The substance the check reported is therefore confirmed in NIH's
  words, without the fetch-tool rendering.
- A second point the record does not have: the notice "prohibits sharing of generative AI models and their parameters
  trained on human genomic data obtained from NIH controlled-access repositories". The record's section 4.3 already
  says the project does not train a model on these data; 12.1 should carry the point beside it.
- Not settled: the notice's own sentence (the three segments), its release date (the news item gives only its own
  date), and whether NIH applies a notice on genomic data to the archive's clinical ratings. That last stays the
  question for the Help Desk or the signing official, as the record has it; the news item, like the notice's title,
  speaks of "human genomic data".
- The other address the search returned, `https://sharing.nih.gov/node/221`, redirects to the general sharing-policies
  page and does not hold the notice (saved `S4_G2_recheck_work/pages/7eb49ed2171a8adf.html`). The notice's own address
  was not requested again; the visitor check of 7 December stands.

The repair: in 12.1, add the news item with its quotation, address, time and saved copy (copied into `_pages`); say
that the block quotation remains the fetch tool's rendering and is not relied on; and reword question 5 of section 14
so that what the owner is asked to open is the notice's own sentence, not the fact of the notice. Question 3 (whether
the fetch-tool reading was within the rule) is unchanged by this.

### 5. Minor points

1. **12.2, robots answers.** "The reader's records show `nda.nih.gov` serves no robots file ... each other site's
   robots file was read first and allowed the page." The records show "none served" for `www.reginfo.gov` (5 records)
   and `s3.amazonaws.com` (2, the tutorials) as well as `nda.nih.gov` (27).
2. **12.2, "a different publication of the same documents by their issuer".** reginfo.gov is the clearance site of
   the Office of Management and Budget, not of NIH or the Federal Register; the copy of the notice there is part of
   the package NIH submitted. I read that as "the provider's other publications" and not as a mirror, but it is the
   same kind of step as the one question 3 puts to the owner (a document met behind a visitor check on one host, read
   on another), and the record could say so in one line so the owner sees both.
3. **12.1, "released March 28, 2025"** rests only on the fetch tool's rendering and should carry the same flag as the
   wording.
4. **"Files": `check_pages/` "(`a/` to `e/`, ...)".** `e/` is empty, as it is in the check's own folder; git will not
   carry it.
5. **Marks.** "[corrected by the check]" in 3.1 has no number and is not one of the two marks the header defines
   (it is listed in 0.3); "eleven" in section 10's sweep bullet is changed without a mark (0.2 does list section 10
   under G2-4).
6. **The owner's sentence in the header** is in no committed file. It is word for word the owner's message of 7
   December 2026, 15:28 UTC, in the session transcript.

### 6. Whether the record rules, quotes the owner correctly, and answers its brief

- **Rules nothing.** Section 9 is a list of steps the owner may take; 12.1 puts the route question to the owner and
  leaves the notice's reach to the Help Desk or the signing official; section 14 is questions. The estimates are
  marked as the pass's.
- **Rows on `origin/main` (`5a6cd996`).** Row 9.131 is byte-identical to the row the pass and the check read (same
  hash at `f79c98c4` and `12b44b32`). Row 9.162 has grown since (5,537 against 3,057 bytes), and the two things the
  record takes from it, "published trial analyses that report effects per symptom item" and the "In parallel"
  sentence naming STAR\*D and CATIE through a faculty lead recipient, are unchanged. Row 9.131 does say EMBARC
  "already overlaps the model's data", and has neither the Other Recipient point nor the download point, as section
  11 says. The test 3 record on `origin/main` holds the verdict sentence and the other figures cited from it.
- **Brief (S4, part B and C for G2).** Corrections applied in place and marked, missing items added and marked, a
  table of where each is applied, the model of each part, the statement that nothing is measured on a graph, the logs
  under headings, the `_pages` copies, a bibliography file, the terms quoted present in the saved pages, and the
  stricter reading of the NIH notice left as the owner's question: all present.

### 7. Source rules in this recheck

- Pages read: two, both with `experiments/read_public_page.py`, addresses from a web search; none refused. The
  notice's own page was not requested.
- No permission request was made, so none went unanswered.
- The sharing-policies page carries a site notice that NIH content is changing a term across its pages; it is
  addressed to readers in general, not to an assistant, and nothing was done on it.
- Nothing of the owner's went into a request.

## Round 2, 8 December 2026

Written on Fable 5.2 (`claude-fable-5-2`), no fallback. Log: the "Round 2" part of
`treatment_data_participant_level_access_2026-12-07.recheck.progress.md`. Nothing here is measured on a graph.
`origin/main` was fetched and is still at `5a6cd996`. This round requested no page: every claim of the fix is about a
saved copy, a reader's record, the session transcript or the record itself, and each was re-opened. It wrote only this
section and its log lines; the record is unchanged by it.

### R2.1 Verdict

**Sound.** The blocking finding of round 1 is resolved and resolved correctly, the six minor findings are applied as
the fixer reports, and the new text holds against its saved copies. Five minor points remain (R2.4); none changes
what the record says to the owner.

### R2.2 Round 1's findings, one by one

The fix was found by `diff` of the record against the copy kept before it
(`fable_queue_1208/S4-G2_round2_prefix/`): 14 changed passages, every one marked "[fix, 8 December]" or inside the new
last section. The record's log, the bibliography note and the `pass/` and `check/` copies are byte-identical to the
copy before the fix; `_pages` differs only by the new `fix_pages/`.

| Round 1 finding | In the record now | Re-opened for it | Result |
|---|---|---|---|
| B1: the notice's wording unconfirmed after one route | 12.1 carries NIH's Extramural Nexus item with quotation, address, both read times and two saved copies; the fetch tool's segments stay, flagged and not relied on; the second point (models and parameters) is recorded; question 5 asks the owner only for the notice's own sentence and release date | `fix_pages/a877c781b965d81f.html` and `fix_pages/ced6286ae9050b4b.html`: SHA-256 of both match their reader's records and the record's text; my own text extraction holds the quotation word for word in both, including the curly quotation marks; "May 22, 2025" is on the page and "March 28" is not; the title links to `https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html`. Reader's records: 07:25:34 and 07:57:07 UTC, HTTP 200, no robots note (so a robots file was served and allowed the page) | Resolved |
| B1, "use the provider's other publications" for the notice's own sentence | Two pages the item links under "Other Resources" read; "neither names the notice" | `fix_pages/3f663f8e9980f015.html` (301 from `sharing.nih.gov` to `grants.nih.gov`, as the record says; "none served" for the robots file of `sharing.nih.gov`) and `fix_pages/2bdbcaa1e0e12b1d.html`: neither holds "NOT-OD-25-081"; the first has no "generative" at all, the second only under NOT-OD-23-149 on peer review. Hashes match | Resolved; the notice's own sentence and date are rightly left unverified |
| Minor 1: three hosts without a robots file | 12.2 first bullet names `nda.nih.gov` (27), `www.reginfo.gov` (5), `s3.amazonaws.com` (2) | Counted over all reader's records: 27, 5 and 2 among the 70 that existed before the fix | Resolved for those pages; see R2.4 point 1 |
| Minor 2: reginfo.gov is not the notice's issuer | 12.2 names it as the Office of Management and Budget's clearance site; question 3 puts both route steps to the owner | The address `https://www.reginfo.gov/public/do/DownloadDocument?objectID=169475601` is the one in the reader's record of `check_pages/d/36f211dabb3c7d8d.pdf` | Resolved; both steps are left to the owner, neither is ruled |
| Minor 3: "released March 28, 2025" | Flagged as resting on the fetch tool's rendering alone | As B1 | Resolved |
| Minor 4: `check_pages` "`a/` to `e/`" | "`a/` to `d/`", `e/` noted as empty; `fix_pages/` and the verification's files listed | Directory listing: `e/` is empty; the four `fix_pages` pages and their records exist; the three companion files named exist | Resolved |
| Minor 5: marks | Header defines "[corrected by the check]"; section 10 carries "[corrected, G2-4; the pass had ten]" | The unnumbered mark occurs once in the body (3.1), as the header says; 0.3 lists the banner's extent | Resolved |
| Minor 6: the owner's sentence | Header says it is the whole of the owner's message of 7 December 2026, 15:28 UTC, in the transcript and in no committed file | The session transcript: the user message of 2026-12-07T15:28:42Z is exactly that sentence | Resolved |

No finding was disputed, and no line was added under round 1's report.

### R2.3 The new text, checked in full

- **Quotations.** The news item's block quotation and the three shorter fragments drawn from it in 12.1 and in
  question 3 ("does not allow users to share controlled-access data or their data derivatives with unauthorized
  users, including public generative AI tools"; "prohibits sharing of generative AI models and their parameters
  trained on human genomic data obtained from NIH controlled-access repositories"; "human genomic data") are on both
  saved copies. "Other Resources" and both link texts are on the page. The CLAUDE.md sentences and the log quotations
  in 12.1 and 12.2 were not changed by the fix.
- **Identifiers and counts.** NOT-OD-25-081, the two SHA-256 values, the read times, "70 records before this step"
  (74 now, four added), 27, 5 and 2: all hold. No PMID, DOI or other literature identifier is added.
- **Licences and peer review.** The fix adds no dataset, no licence claim and no paper. The four new pages are U.S.
  government pages kept as the provenance of a quotation, as 12.3 already says of the others.
- **What the fix says is settled.** "The notice exists under that number and title, and NIH summarises it as..." goes
  no further than the news item. The reach of the notice to the archive's clinical ratings is left a question for the
  Help Desk or the signing official, and then the owner. Sections 0.1 and 3.3, which the fix did not touch, still
  point to 12.1 as a question, which is consistent.
- **Rules nothing.** Question 3 now asks the owner about two route steps and says how the record read the second
  ("this record read it as the provider's other publication"), which is a statement of what was done, put to the
  owner. Question 5 is narrower than before. No new ruling, estimate or step for the owner is added.
- **Owner's rulings against `origin/main`.** `origin/main` has not moved since round 1 (`5a6cd996`); rows 9.131 and
  9.162 are as round 1 read them, and the two phrases the record takes from them were found there again.
- **Brief.** The fix removed nothing; everything round 1 found present for the S4 brief is still present.
- **Wording rule.** The barred word does not occur in the record.
- **Text addressed to an assistant.** None on the four new pages. The three `grants.nih.gov` pages carry a notice to
  all readers, quoted in R2.4 point 2; nothing was done on it here either.
- **Source rules in the fix.** All four pages were read with `experiments/read_public_page.py`, addresses from a web
  search (round 1's) or from links on the page read; none refused; the notice's own page was not requested. The
  fixer's one fetch of `grants.nih.gov/robots.txt` with curl is logged; it is a robots file, which the reader itself
  requests, and not a page.

### R2.4 Minor points

1. **12.2, first bullet, is now one host short.** With `fix_pages/`, a fourth host's record carries "none served":
   `sharing.nih.gov` (1 record). Section 12.1 says so of that page, and the bullet's last bullet-mate ("Read on 8
   December 2026...") does not, so "three hosts" is true of the pages of 7 December only. One clause would make the
   two agree.
2. **The site notice is described more thinly than it reads.** 12.2 calls it "a notice to all readers that NIH's
   websites are changing". On the saved pages it reads: "NIH Websites Are Changing [...] Per Executive Order 14434 ,
   federal agencies are now using "Super Intelligence" (SI) in place of "Artificial Intelligence" (AI). You may see
   both terms across NIH content during this transition." It is addressed to readers in general and asks nothing of
   an assistant. It is worth quoting because it bears on a later search for the notice's wording: a search of NIH
   pages for "generative AI" could miss text that uses the other term. My check of the two linked pages was for the
   notice's number, which does not depend on the term.
3. **Line 515** (the section 10 bullet that gained the G2-4 mark) is now one unwrapped line of 150 characters. The
   fix log's "long lines are table rows only" is not exact: that line is new, line 556 is an address, and lines 94,
   127, 146, 314 and 722 predate the fix. Layout only.
4. **The header's "Saved pages" paragraph** says each page has "the reader's record of address, time and SHA-256";
   for `fix_pages/ced6286ae9050b4b.html` and for the check's pages the record's `saved_as` field still names a scratch
   path. The fixer reported this to the session; the record itself does not say it.
5. **"The record's verification found, by a web search"** (12.1): exact, but a reader who has not seen this report
   will not know that the search terms are in round 1's log (step 6). A pointer to
   `.recheck.progress.md` would do.

### R2.5 Still open, for the owner or a browser, and stated as such in the record

- The notice's own sentence and its release date (`https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html`).
- Whether NIH applies a notice on "human genomic data" to the archive's clinical ratings.
- Question 3: the two route steps (the fetch-tool reading of the notice; the Federal Register notice's copy read on
  reginfo.gov).
- The archive's standard operating procedure 4a and the permissions dashboard, unread.

### R2.6 Source rules in this round

No page was requested, so none was refused; no permission request was made, so none went unanswered; nothing of the
owner's went into a request. No text addressed to an assistant was met.
