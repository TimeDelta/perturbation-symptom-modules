# Owed Fable rechecks: owner texts and questions (28 November 2026)

Status: a draft for the owner, written on 28 November 2026. The living-document reviews of 27 November 2026 left six
items owed to a Fable pass (the last paragraph of
[`docs/drafts/living_document_reviews_owner_drafts_2026-11-27.md`](living_document_reviews_owner_drafts_2026-11-27.md)).
On 28 November 2026 each was rechecked on Fable, and each pass was then compared with its saved copies by an
independent quote check: the outside sources quoted in `CLAUDE.md` (pass `recheck_claude_md_sources`), the literature
claim at line 254 of `docs/research_summary.md` (`recheck_research_summary_q1`), the source claims and licences of
amendment items 36 to 40 of `docs/preregistration.md` (`recheck_prereg_36_40`), the quotations and licence statements
of `docs/membrane_potential_constants.md` (`recheck_membrane_constants`), the AEMPS revision dates
(`aemps_revision_dates`) and the study sheet's R0 and cyclase-table questions (`study_sheet_r0_cyclase`). A further
Fable pass of the same day, `settle_owed_rechecks`, settled the eleven points (S1 to S11) that the quote checks of the
first four passes left; where its texts overlap theirs, its texts are the ones given here. Each pass's report,
progress log and saved pages are in its folder under `data/raw/public_pages/fable_2026-11-28/`, with its quote check
beside the folders as `quote_check_<pass>.md`. `data/raw/` is not tracked, so they are on this machine's disk only.
What a session may correct is applied in the commits "Apply the corrections of the owed Fable rechecks of 28 November
2026" and "Add the bibliography entries of the owed Fable rechecks of 28 November 2026". This page holds what is the
owner's: proposed text for `CLAUDE.md`, `docs/preregistration.md`, `docs/open_decisions.md`, the study sheet and the
AEMPS cells of the curated tables, verbatim from the passes apart from the fixes named beside them, and each pass's
questions in its own words, with a question asked by two passes given once. None of those files is edited, and nothing
here is ruled.

## CLAUDE.md (`recheck_claude_md_sources`)

Eleven groups of outside sources that `CLAUDE.md` quotes or cites as read were read again. Every word-for-word
quotation still matches its page. Two statements no longer hold: the reason given for trusting the emSign root
(Ubuntu's current ca-certificates, 20260816ubuntu0.24.04.2, ships emSign Root CA - G1 with the same bytes as 20240203,
and the container lacks the file, which dpkg -V reports missing and /etc/ca-certificates.conf deselects), and the 302
of GtoPdb's target pages (the one page tried answered 200). Two are overstated: Dropbox's robots file disallows
`/scl/` for every reader it does not name, not for every reader, and PubChem's robots file closes `/rest/pug_view`
only to some groups. The same emSign reason in `configs/tls/emsign_root_ca_g1.pem`, `scripts/fetch_raw_sources.sh` and
`tests/test_fetch_trust_anchor.py` (S5), and the Dropbox wording in `docs/data_sources.md` and the fetch script, are
corrected in the first commit named above. The line numbers below are those of `CLAUDE.md` as it is now (unchanged
since `4f72e77`).

### Proposed text for CLAUDE.md

**O1** (the zfin.org bullet).

> CLAUDE.md l.159-165 (zfin.org bullet). Proposed text for the reason and the last sentence: "zfin.org chains to
> emSign Root CA - G1, which the container's trust store lacks, so curl could not verify it. Ubuntu's ca-certificates
> still ships that root (20260816ubuntu0.24.04.2, read 28 November 2026; only emSign ECC Root CA - G3 was blacklisted,
> in 20260816ubuntu0.24.04.1), but its file is missing from the container and deselected in
> /etc/ca-certificates.conf." and "The container's trust store is not changed and no other host is read with it; the
> other emSign roots missing from the container (emSign Root CA - C1 and emSign ECC Root CA - C3, which Ubuntu ships,
> and emSign ECC Root CA - G3, which Ubuntu blacklisted) are not added." The ruling, the pinned root and its 20240203
> provenance are unchanged.

Note: what 20260816ubuntu0.24.04.1 ships was not read: that package is no longer in the archive index, and the
statement about G3 rests on the changelog inside the .2 package, which records only the blacklisting of G3 (the
recheck's failures list; S5 and its quote check). The settling pass's dated addition to
`recheck_claude_md_sources/pages/ubuntu_ca_certificates_emsign_evidence.txt` ends by saying that .1 shipped the G1
root "rests on its changelog entry above", which says more than that entry shows; the corrected texts do not rely on
it (the settling pass's quote check, finding 4). The file is under `data/raw/` and was not edited in landing.

**O2** (GtoPdb's target pages): the settling pass's text (S11), in place of the recheck's.

> S11: CLAUDE.md line 147 (GtoPdb), replacing the pass's owner text 2. Proposed dated addition after "which answer 302
> to `/login.jsp`": "(as read 28 October 2026; on 28 November 2026 the H2 receptor target page answered 200 with its
> full content and no redirect, the page still showing its login button; the reader sent no credential, but the REST
> API also answered 200 to it without a key that day, so the session's proxy was evidently adding one for this host,
> and the 200 may be that credential, a lifted login wall, or a wall that does not cover every page)". Whether this
> changes the ruling that the website login stays a refusal is yours to decide; no login was attempted and the page's
> content was not used.

Note: the recheck's own text gave two explanations for the 200 and left out the third that its report names: the REST
API answered 200 without the reader sending a key, so a key the proxy injects may explain the 200 (quote check of the
recheck, finding 3).

**O3** (GtoPdb's rate limit).

> CLAUDE.md l.148-149 (GtoPdb bullet). Proposed addition after the webServices.jsp citation: "The same page states a
> rate limit: \"there is a rate limit set on the number of API request a user can make (~60 per minute)\" (read 28
> November 2026), so a search of the API keeps under one request a second." This would be a new pacing rule and needs
> your ruling.

**O4** (Dropbox).

> CLAUDE.md l.145 (Dropbox). Proposed wording: "which Dropbox's robots file disallows for every reader it does not
> name (read 26 October 2026; on 28 November 2026 it allows /scl/ to facebookexternalhit and leaves Twitterbot
> unrestricted)".

**O5** (PubChem): the settling pass's text (S6), in place of the recheck's.

> S6: CLAUDE.md lines 119-121 (PubChem), replacing the pass's owner text 5. Proposed addition after "served by
> PUG-View under `/rest/pug_view`": "PubChem's robots file (version 2026-10-29.1, read 28 November 2026) leaves
> `/rest/pug_view` open to readers it does not name and to the thirteen search and retrieval agents it names in one
> group, Claude-User among them. It closes the whole site, `/rest/pug_view` included, with `Disallow: /` to three
> groups: GPTBot, ClaudeBot, Amazonbot and CCBot; Google-Extended and Applebot-Extended; and yacybot. The reader
> checks ClaudeBot among its five agents, which is why the exception is needed. `/rest/pug/` is disallowed for every
> other reader, except that the search and retrieval group is allowed `/rest/pug/periodictable/` and
> `/rest/pug/sourcetable/` (its other two Allow lines are the same tables under `/interactive/`)." The exception's
> scope is unchanged.

Note: the recheck's text said the robots file disallows `/rest/pug_view` only in the group of GPTBot, ClaudeBot,
Amazonbot and CCBot and `/rest/pug/` for every reader; the saved robots file also closes the whole site to
Google-Extended and Applebot-Extended and to yacybot, and allows two `/rest/pug/` tables to the group that holds
Claude-User (quote check of the recheck, finding 1).

**O6** (Europe PMC's rate).

> CLAUDE.md l.107 (Europe PMC). Proposed wording: "a tenth of the 10 a second its staff state (\"10 requests per
> second (or 500 per minute)\", Europe PMC Developer Forum, 1 October 2024)", so the second bound is on record.

**O7** (the Cowork page): the settling pass's text (S11), in place of the recheck's.

> S11: CLAUDE.md lines 66-70 (Cowork page), replacing the pass's owner text 7. Proposed dated addition: "Read again 28
> November 2026: the words quoted here are still on the page ('Web fetch runs server-side and is limited to search
> results and URLs you've shared.'; no copy of the page as it read on 11 October was kept, so the rest of that
> sentence then is not known); the page was updated on 19 November 2026 and now says Auto mode applies to 'some Cowork
> actions like fetching websites', so the test of 11 October 2026 may no longer describe the app and is worth
> repeating."

Note: the recheck's text said "the sentence is unchanged"; the saved copy shows only that the words `CLAUDE.md` quotes
are still on the page, and no copy of the page as it read on 11 October 2026 was found, so the rest of that sentence
as it then read is not known (quote check of the recheck, finding 6).

**O8** (Fenckova et al. 2019).

> CLAUDE.md l.214-215 (Fenckova). Proposed dated addition: "Checked again 28 November 2026: Crossref, Europe PMC and
> OpenAlex still record CC BY-NC-ND; the Radboud Repository's PDF answered 403 to the reader, so the page-294 sentence
> was not re-read."

**O9** (the Fagerholm preprint): the settling pass's text (S11), with the line reference corrected.

> S11: CLAUDE.md lines 173-174 (Fagerholm preprint), correcting the line reference in the pass's owner text 9 (it gave
> 174-175). No correction to the text is needed. If exactness is wanted: the preprint was posted on 20 November 2022,
> so it stood at 3 years 11 months on 27 October 2026 and passed four years on 20 November 2026, still at version 1
> with no published DOI.

Note: the recheck gave lines 174-175; the words are on lines 173-174 (quote check of the recheck, finding 2).

### Questions for the owner

In the passes' words. The recheck's question on the emSign root is given with the settling pass's (S5), and its
question on PubChem with the corrected reading of S6.

- The emSign reason is wrong in four places, though the trust anchor is right. Ubuntu's current ca-certificates ships
  emSign Root CA - G1; the container's build removes it (and C1 and ECC C3) after the package is installed (package
  installed 16 November 2026 18:40:37, conf rewritten 18:50:02). I cannot tell why the build does this. Do you want
  the three session-correctable files fixed as proposed, and the CLAUDE.md bullet reworded? (Answered in part, S5:
  "emSign (S5): the evidence now shows that Ubuntu's current package ships the root with the same bytes as 20240203,
  and that the container's own copy is missing and deselected. Why the container's build removes it is still unknown.
  ca-certificates 20260816ubuntu0.24.04.1 was not obtained, so the corrected texts say nothing about what that version
  ships." The three session-correctable files are corrected; the `CLAUDE.md` bullet is O1.)
- GtoPdb's H2 receptor target page was served in full (200, no redirect to /login.jsp) to the reader, with the login
  button showing. I did not use the content. Please open
  www.guidetopharmacology.org/GRAC/ObjectDisplayForward?objectId=263 in a private window to see whether the login wall
  has been lifted, and say whether target pages may then be read with the shell reader.
- GtoPdb's REST API answered 200 although the reader sent no key, so the session's proxy appears to inject it. "API
  key is missing" could not be reproduced.
- GtoPdb's webServices page now states a rate limit of about 60 API requests a minute. No pacing rule for GtoPdb
  exists in CLAUDE.md; do you want one (for example one request a second with backoff, as for Europe PMC)?
- The Radboud Repository's PDF of Fenckova et al. 2019 (hdl.handle.net/2066/206148, file 206148.pdf) now answers 403
  to the reader. I found no saved copy with the recorded hash prefix 12d54635d0a976be under data/raw. The licence
  stays verified by Crossref, Europe PMC and OpenAlex; if you want the page-294 sentence re-read, the PDF needs you to
  open it.
- PubChem (corrected by S6): the reader checks ClaudeBot among its five agents, and three groups of PubChem's robots
  file close the whole site, `/rest/pug_view` included (O5). In the recheck's words: "The exception stays correct as
  scoped; whether the reader should treat the ClaudeBot group as binding on a user-directed read is your call."
- The support.claude.com page was updated on 19 November 2026 and now says Auto mode applies to fetching websites. The
  test of 11 October 2026 that CLAUDE.md records may be out of date.
- Not rechecked, because CLAUDE.md quotes nothing from them: the Torpy 2001 and Mendel 1989 gaps of decision 9.68,
  "PubChem serves each depositor's own terms", GtoPdb's /DATA/ downloads needing no key, and the five-minute
  withdrawal of a fetch request.
- zfin.org's own certificate chain could not be observed: the session's TLS passes through an intercepting proxy and
  crt.sh refuses by robots. A Stanford IT page confirms the chain shape for the same InCommon intermediate, not for
  zfin.org itself.
- The PubMed metadata result for PMIDs 31272685, 26687839 and 29621484 was not saved whole (the copyright result and
  the PMC4858412 full text were), and the bioRxiv record was saved with its abstract elided. This departs from the
  brief's rule that the whole returned text is saved.
- From the quote check's coverage note: decision 9.76 (`docs/open_decisions.md` line 196) also says Dropbox disallows
  `/scl/` "for every reader (read 26 October 2026)", and no text covers it. It is dated, so it may stand as history.
- The recheck's tenth question, on the saved Europe PMC forum page, is under "Pages that carry a third party's
  details" below.

## docs/research_summary.md, line 254 (`recheck_research_summary_q1`)

The sentence at line 254 held in part: it reports the appraisal chain of 7 October 2026 in
`docs/literature_appraisal_staging.md` accurately, but leaves out that the same record found the relation-typed half
of Q1 supported in the literal wording, and that the search stopped at its cap with a queue unread. Fifteen queries on
Consensus, PubMed and Europe PMC found no published case of signed propagation on a mechanistic network beating
unsigned diffusion for a phenotype with only the edge signs ablated, so the strict form of Q1 stays open; the nearest
case is Yu et al. 2016, by signed shortest paths. The three searches of 7 October were all Consensus searches; the
PubMed query seeded the queue and set the cap (S10). Line 254 now carries the settling pass's short wording (S10), the
staging file carries the recheck's dated addition (which S10 found needs no correction), and Yu et al. 2016, Paull et
al. 2013 and Zhang et al. 2012 have bibliography entries. The recheck proposed no text for the owner.

### Questions for the owner

- Decision for you: the proposed wording for docs/research_summary.md line 254 keeps 'not found' for the strict form
  of Q1 and names Yu et al. 2016 as the nearest published case. Whether Yu 2016 counts as 'signed propagation beating
  unsigned' for your purposes (it uses signed shortest paths, not diffusion, and removes direction and disease-gene
  states together with the signs) is your reading to make.
- Not read, and what rests on it: Fig. 3 and the supplement of Yu 2016, so 'eight of nine diseases' comes from the
  text and no AUC values are held; Fig. 3 and the Supplementary Methods of Paull 2013, so where the signed SPIA
  function sits in the figure is unknown; the full text of Zhang 2012 (closed at ACM, abstract only). If you have
  library access to the ACM paper or the OUP article, those would close the gaps.
- The staging file's note on PMID 40446589 says its publisher page 'needed a permission in the author's app that was
  not answered' on 7 October. Under the rule that an unanswered permission request is not a finding, that read is
  still owed. This pass did not take it up.
- The staging file's unread queue (Hu 2026, Macaulay 2024, Hu 2025, Bang 2023, Trinh 2016, Gates 2021) and the full
  text of the Lee-laboratory follow-up PMID 30463505 were not read here. The search was fifteen queries, not a
  systematic review.
- From the quote check: it read two passages in context (the Paull Fig. 3 legend, which shows that SPIA is one of the
  "three competing methods", and the NetPert diffusion section). It did not run on Fable; if the owner counts those
  readings as research, they want a Fable look.

## docs/preregistration.md, items 36 to 40 (`recheck_prereg_36_40`)

Most of what items 36 to 40 cite holds. Read in full and holding word for word: Sato 2021, Ancuceanu 2025, "Europe PMC
in 2023", both NLM sentences, the Europe PMC forum statement of 1 October 2024 and the `www.ebi.ac.uk` crawl delay;
the five no-abstract shares were measured again and match, and the four Siletti cluster ids of item 37b hold. Three
full texts behind item 36 (Langthaler 2023, Kazmi 2026, Wang 2014) could not be read again, so their full-text figures
were only compared with the repository's earlier transcriptions. Three things in the registered text are firmer than
their evidence: Xenobiotica's review model (item 36), "two to three times" (item 36) and "holds nothing before 1946"
(item 38 (d)). The settling pass found that Lynn et al. 2025, read on 28 November through Consensus, does not say that
its assays were run in one laboratory: the clause was written on 27 October 2026 from the abstract alone (S9). No rule
in `configs/registered_rules.json` rests on any of these sources. Applied in the commits: the crosswalk script's
docstring, the notes of `sato2021translational` (S7), `kazmi2026iqconsortium` (S8) and `lynn2025crossspeciesplasma`
(S9), a dated addition to section 38 of `docs/label_source_review.md` (S9), and entries for Ancuceanu et al. 2025 and
Rosonovski et al. 2024.

### Proposed text for docs/preregistration.md

O1's later sentence, O2 and O3 each occur once in the file only when line breaks are set aside, and O2 and O3 also
cross a `> ` blockquote marker, so a literal find-and-replace of them will not match; they are placed by hand (quote
check of the recheck, finding 9).

**O1** (item 36, Xenobiotica's review model).

> docs/preregistration.md item 36, line 2749 and lines 2752-2754. Replace "the publisher states a double-anonymised
> review model, and" with "the publisher is reported to state a double-anonymised review model (its own pages refused
> both readers, so the wording is known only as a search engine renders it; docs/label_source_review.md section 38),
> and"; and open the later sentence "and if the model is double-anonymised, as reported, the referees were not shown
> the authors, so the review could not have weighed that interest even in principle". Alternatively the owner opens
> http://www.tandfonline.com/action/journalInformation?show=aimsScope&journalCode=ixen20 in a browser and the sentence
> stands as written.

**O2** (item 36, the between-laboratory error).

> docs/preregistration.md item 36, lines 2722-2723. Replace "carries a between-laboratory error two to three times the
> within-laboratory error" with "carries a between-laboratory error at least about twice the within-laboratory error
> (about 70 against under 30 percent; the ratio is this project's arithmetic and not the paper's)".

**O3** (item 36, Langthaler 2023's examples).

> docs/preregistration.md item 36, lines 2688-2689, offered for the owner to check against their copy of Langthaler
> 2023 since the full text was not reachable today. Replace "with the largest species differences, 4-fold, in
> transporter substrates such as paliperidone and buspirone, both of them study drugs" with "with the largest species
> differences, 4-fold, in 9-hydroxyrisperidone (paliperidone), metoclopramide, buspirone and altanserin (full text;
> the abstract's own examples of transporter substrates are cimetidine, risperidone, Way-100635 and altanserin),
> paliperidone and buspirone both being study drugs".

**O4** (item 36, Sato 2021's N): the settling pass's text (S11), in place of the recheck's.

> S11: docs/preregistration.md item 36, line 2688, optional, replacing the pass's owner text 4. After "for 71, 73 and
> 79 percent of compounds" add "(Table 2 gives N = 68, 26 and 14, 'number of compounds used in the correlation
> analysis'; the human 79 percent is then 11 of 14, this project's arithmetic and not a count the paper prints)".

Note: inserted where it says, just before an existing ")", the parenthesis gives "...))" (the settling pass's quote
check, layout findings).

**O5** (item 38 (d), records before 1946): the settling pass's text (S11), in place of the recheck's.

> S11: docs/preregistration.md item 38 (d), line 3482, replacing the pass's owner text 5. Replace "and holds nothing
> before 1946 (read 23 November 2026)" with "(read 23 November 2026); its OLDMEDLINE subset covers citations 'from
> 1946 through 1965' (the National Library of Medicine's OLDMEDLINE page, read 28 November 2026), and PubMed also
> holds older records, 409,321 dated up to 1945, of which 401,611 have no abstract (Europe PMC's search service, 28
> November 2026), so a first-record year before 1946 can occur". The date of 23 November stays with the MEDLINE
> quotation it was recorded for; the 1946 start is dated to the reading that is saved. The two counts are the quote
> check's recomputation from the pass's saved Europe PMC hit counts; this pass did not recompute them.

Note: the recheck's text moved "(read 23 November 2026)" onto the OLDMEDLINE start, which the pass read on 28 November
and no saved copy shows read on 23 November (quote check of the recheck, finding 2); this text keeps that date with
the MEDLINE quotation it was recorded for and dates the 1946 start to the saved reading of 28 November.

**O6** (item 36, a dated note at its end): the settling pass's text (S11), in place of the recheck's.

> S11: docs/preregistration.md item 36, optional dated note at its end, replacing the pass's owner text 6: "Rechecked
> on Fable on 28 November 2026: Sato 2021 and Ancuceanu 2025 were read in full and hold; Lynn 2025 was read in full
> for the first time (through Consensus) and the clause on where its assays were run is corrected above; the full
> texts of Langthaler 2023, Kazmi 2026 and Wang 2014 were each read once from a copy or service not held in the
> repository and could not be read again on that date, so their full-text figures rest on those single readings."

Note: the settling pass's quote check (finding 6): what was read of Lynn 2025 is Consensus's running text, transcribed
by hand and not compared with the tool's reply by machine, with no section headings, tables, figures or supplement, so
"read in full for the first time" says more than that; the bib note says so.

**O7** (item 36, the Lynn clause): the settling pass's text (S9).

> S9: docs/preregistration.md item 36, line 2776. Replace "not an interlaboratory measurement of its own, since its
> assays were run in one laboratory." with "not an interlaboratory measurement of its own: the paper reports no
> between-laboratory spread of its own and names no laboratory for its assays (full text read on Fable on 28 November
> 2026 through Consensus; the clause that stood here until then, that its assays were run in one laboratory, was
> written on 27 October 2026 from the abstract alone and was this project's inference)." The sentence that follows
> ("Lynn is also the first source ...") is unchanged, and the full text supports it: "In general, comparisons of
> human-rat plasma binding revealed rat plasma generally demonstrated higher fup values for chemicals than human."
> Whether a change to item 36's wording needs an Amends: trailer is yours to say.

### Questions for the owner

In the passes' words. The recheck's question on Lynn 2025 is given as the settling pass asked it once the paper had
been read (S9), and the question on Kazmi 2026 with S8's.

- Three full texts behind item 36 could not be read again: Langthaler 2023 (your PDF of 26 October is not in the
  repository), Kazmi 2026 (closed) and Wang 2014 (read in October through the Wiley Scholar Gateway connector, which
  needs authorising in claude.ai connector settings before it can be used). If you can supply the Langthaler and Kazmi
  PDFs again, they can be kept under data/raw/owner_supplied so a later pass can re-read them. On Kazmi 2026 (S8):
  "Kazmi 2026 (S8): the PDF you supplied on 27 October is not in this container, and the reading record the note names
  was never committed. If you still have the PDF, supplying it again lets the full-text quotations be reread; until
  then they rest on the one reading of 27 October." The quote check adds that `docs/data_sources.md` line 113 names
  the same PDF, `data/raw/supplied_papers/pmid42612543_kazmi2026.pdf`, a path that does not exist in this container.
- Xenobiotica's review model has never been read first-hand. Opening
  http://www.tandfonline.com/action/journalInformation?show=aimsScope&journalCode=ixen20 in a browser settles whether
  item 36's "double-anonymised" sentence stands.
- Langthaler 2023: please check in your copy whether the paper classes buspirone and 9-hydroxyrisperidone as
  transporter substrates. The abstract's list of transporter substrates with the largest species differences is
  cimetidine, risperidone, Way-100635 and altanserin.
- Lynn et al. 2025 (S9): "its assays were run in one laboratory" is not in the paper. It was written on 27 October
  from the abstract alone, in the preregistration (item 36), the bib note and docs/label_source_review.md. The full
  text, read today through Consensus, names no laboratory, describes one protocol and a contract to RTI International,
  and also includes a separately generated trout dataset. That the paper measures no between-laboratory spread of its
  own still holds. The preregistration wording is yours to change; the text is in owner_texts.
- The copy of Lynn 2025 that Consensus serves has no section headings, tables, figures, author-contribution statement
  or supplement. If the publisher's version names the performing laboratory in a place that copy lacks, it was not
  seen. The free PMC copy is at pmc.ncbi.nlm.nih.gov/articles/PMC12933518/, which answers the reader with a human
  check.
- PubMed holds records before 1946 (409,321 by Europe PMC's count today), so item 38's first-record dates can fall
  before the MEDLINE floor the item names.
- Sato's human 79 per cent is 11 of 14 compounds; the item gives no n. (S7 marks it in the note as this project's
  arithmetic; O4 is the text for the item.)
- Scopus coverage of Xenobiotica (1971 to 2026) was not re-read today; it rests on the workbook the October pass saved
  outside the repository.
- The recheck's seventh question (two papers without entries) is answered: the entries are added. Its ninth, on the
  saved forum page, is under "Pages that carry a third party's details" below.

## docs/membrane_potential_constants.md (`recheck_membrane_constants`)

Every constant and ratio that could be read again holds, and the errors found change no value. Corrected in the
commits: the Hodgkin and Katz 1949 quotations are on printed pp. 68, 69 and 70, not 69, 71 and 72 (the page-scan
question below stays open, S3); the PMID given for Jonas and Sakmann 1992 was another paper's, and both quotations are
in PMID 1282929; Macri's values are in the caption of Figure 4, panel A, not Fig. 3 (S1); the ratio 1:0.05:0.45 that
Um et al. attribute to Schleifer et al. 2012 is not in that paper (full text read); the Evans row and the Alvarez
dates rest on saved copies (S11); Selfe et al. 2024 write the driving force with the opposite sign, so a note says so
(S4); and the notes of `hodgkin1949sodium` (S3) and `alvarez2017constantfield` (S2) no longer say the 1949 article was
unread or refused. Not read again: Lu et al. 2007 and the Fatima-Shad and Barry 1993 table, whose PDFs are not on this
machine. The recheck proposed no text for the owner.

### Questions for the owner

In the passes' words. The recheck's question on the page-scan images is given with the settling pass's (S3); its point
on Selfe et al. 2024 is answered by S4, whose note is applied.

- Decision for you (S3): Hodgkin and Katz 1949 was reread on 28 November from the page-scan images that PubMed
  Central's article page displays, while the PDF of the same scan sits behind a proof-of-work check. Do those images
  fall under your ruling on that gate? Until you answer, the bib note names your PDF as the reading of record. The
  membrane pass's four page-number corrections in docs/membrane_potential_constants.md (68, 69 and 70 instead of 69,
  71 and 72) rest on the same images; if you read the gate as covering them, those corrections need confirming in your
  PDF. The recheck adds: "For your judgement: Hodgkin & Katz 1949 and Bormann et al. 1987 were read from the page-scan
  images (cdn.ncbi.nlm.nih.gov/pmc/blobs/...png) that PMC's own article page displays. The PDF of the same scan sits
  behind a proof-of-work check, which was not attempted. I treated the images as the provider's own open publication,
  not a cache or mirror of the gated PDF. If you read the gate as covering them, say so and those two readings fall
  back to your PDFs; the page-number correction for Hodgkin & Katz (68, 69, 70 instead of 69, 71, 72) would then need
  confirming in your copy."
- Three owner-supplied PDFs are not on this machine (data/raw/supplied_papers/ and
  data/raw/public_pages/membrane_potential/ do not exist here): Lu et al. 2007, Fatima-Shad & Barry 1993 and the
  Hodgkin & Katz and Raimondo PDFs. Lu 2007 (pp. 374 and 381, P_Na 1.3, P_K 1.2, P_Ca/P_Na 0.38, the Elsevier
  copyright line) and the Fatima-Shad & Barry table (0.44, 0.4) could not be reread by any other route; both stand on
  the readings of 6 and 7 November. If the PDFs are restored, those two rows are the only ones left to recheck.
- Single-source constants: every row of set A is Düsterwald et al. 2018 alone (a model's parameters; its own citations
  Kager et al. 2000, Jiang & Haddad 1991, Diarra et al. 2001 and Tyzio et al. 2008 have never been read); set B is
  Raimondo et al. 2015 alone; the GHK ratio 1:0.05:0.45 is Um et al. 2021 alone, and one of its two citations
  (Schleifer 2012) does not contain it; the squid ratios are Hodgkin & Katz alone at first hand. Among the mixed
  pores, muscle nicotinic, AMPA, NMDA, P2X2, TRPM4, TRPA1, Nav and NALCN's registered 1.3/1.2 each rest on one paper,
  five of them on an abstract only. Full list in report.md section 7.
- The Wiley Scholar Gateway connector needs authorising in claude.ai connector settings before it can be used; the
  document's statements about it (corpus 1973-2025, the render_contract text) were not rechecked.
- The document writes Fatima-Shad & Barry's glycine value as 0.40; the project's own record of 7 November transcribes
  the table cell as 0.4 +/- 0.02. I did not propose a replacement because I could not read the table myself.
- Selfe et al. 2024 (S4): nothing in the document is wrong. The paper writes the driving force as V_m minus E_GABAA
  and the document writes E_GABA minus V_rest, so the paper's figures carry the opposite signs; a six-line note is
  proposed. (The note is applied, with the quote check's fix: the caption ending "-DF GABAA values plotted" is also
  Fig. 5's, so it does not explain the sign.)

## The AEMPS revision dates (`aemps_revision_dates`)

No AEMPS ficha tecnica has been revised since the project read it on 8 November 2026, and the two revision dates the
rows already carry (ZINOSAL "Septiembre 2019", Serdolect "Abril 2021") are correct. Eleven AEMPS documents are reused
across three files, where the brief counted three products, and nine of them carry no date, though the licence asks
that the last-update date of each reused document be stated. Each national ficha has two dates that differ: section 10
gives the month the text was revised, and CIMA's metadata gives when the current file was published. The two
centralised products (SUNOSI, DIACOMIT) have no date in CIMA, which serves EMA's file unchanged. The licence sentence
on aemps.gob.es/aviso-legal is word for word what `docs/data_sources.md` quotes; its re-reading is recorded there in
the first commit named above. The texts below are for `configs/curated_drug_targets.csv`,
`configs/curated_label_events.csv` and `configs/excluded_drug_perturbations.csv`, which are not edited; each fragment
occurs as many times as the rows the pass names, by design (quote check).

### Proposed text for the curated tables

**A1**.

> Decision for the owner: whether the rows carry the ficha's date, and which date. Section 10 gives the month the text
> was revised; CIMA's metadata gives when the current file was published. The drafts below give both; drop either. All
> times UTC. Nothing has been edited.

**A2**.

> lormetazepam (configs/curated_drug_targets.csv, `source`, 14 rows). Replace "AEMPS ficha tecnica NOCTAMID 1 mg
> (nregistro 56296, sha e63d708c58fc63d4, read 2026-11-08T11:55Z) 5.1" with: "AEMPS ficha tecnica NOCTAMID 1 mg
> (nregistro 56296, texto revisado Febrero 2022, CIMA document date 2022-02-19, sha e63d708c58fc63d4, read
> 2026-11-08T11:55Z) 5.1"

**A3**.

> tianeptine (configs/curated_label_events.csv, `second_source`, 11 rows; the text already carries "texto revisado
> Septiembre 2019", which is correct). Only if the CIMA date is wanted as well, replace "nregistro 78980, texto
> revisado Septiembre 2019 (" with: "nregistro 78980, texto revisado Septiembre 2019, CIMA document date 2019-09-27
> (". The primary row's label_version ("nregistro 78980; 10. Fecha de la revision del texto: Septiembre 2019") and
> effective_date 2019-09 need no change.

**A4**.

> sertindole (configs/curated_label_events.csv, `second_source`, 1 row; "texto revisado Abril 2021" is correct). Only
> if the CIMA date is wanted as well, replace "nregistro 61584, texto revisado Abril 2021 (" with: "nregistro 61584,
> texto revisado Abril 2021, CIMA document date 2021-09-14 ("

**A5**.

> nefopam (curated_drug_targets.csv, `source`, 4 rows). Replace "AEMPS ficha tecnica NEPHODOL 20 mg/2 ml (90988, sha
> f90c58e46cd7f028) 5.1" with: "AEMPS ficha tecnica NEPHODOL 20 mg/2 ml (90988, texto revisado Marzo 2026, CIMA
> document date 2026-04-08, sha f90c58e46cd7f028) 5.1"

**A6**.

> periciazine (curated_drug_targets.csv, `source`, 5 rows). Replace "AEMPS ficha tecnica NEMACTIL 10 mg (42851, sha
> 89b532f7033be751) 5.1" with: "AEMPS ficha tecnica NEMACTIL 10 mg (42851, texto revisado Mayo 2023, CIMA document
> date 2023-07-03, sha 89b532f7033be751) 5.1"

**A7**.

> pizotifen (curated_drug_targets.csv, `source`, 5 rows). Replace "AEMPS ficha tecnica MOSEGOR 0,5 mg/10 ml (50671,
> sha f74344fd01d36ba0) 5.1" with: "AEMPS ficha tecnica MOSEGOR 0,5 mg/10 ml (50671, texto revisado Mayo 2022, CIMA
> document date 2023-07-17, sha f74344fd01d36ba0) 5.1"

**A8**.

> solriamfetol (curated_drug_targets.csv, `source`, 2 rows). The ficha prints no date (section 10 is "MM/YYYY"); the
> date is EMA's. Replace "AEMPS ficha tecnica SUNOSI 150 mg (1191408007, sha e707c37c90c80640) 5.1, the EU centralised
> SmPC (read 2026-11-08T11:55Z)" with: "AEMPS ficha tecnica SUNOSI 150 mg (1191408007, sha e707c37c90c80640) 5.1, the
> EU centralised SmPC, which prints no revision date; EMA product information last updated 27/05/2026, Revision 11,
> the same file (read 2026-11-08T11:55Z)"

Note: "Revision 11" is on EMA's page once, under "Authorisation details": it is the EPAR's revision number, and the
product-information entry carries none, so "EMA product information last updated 27/05/2026, Revision 11" ties the
number to the wrong document; the date is verbatim (quote check, finding 1).

**A9**.

> stiripentol (curated_drug_targets.csv, `source`, 16 rows). The ficha prints no date; the date is EMA's. Replace
> "AEMPS ficha tecnica DIACOMIT 250 mg capsulas duras (06367002, sha 2ef49fef9280558c) 5.1 Mecanismo de accion, the EU
> centralised SmPC (read 2026-11-08T11:55Z)" with: "AEMPS ficha tecnica DIACOMIT 250 mg capsulas duras (06367002, sha
> 2ef49fef9280558c) 5.1 Mecanismo de accion, the EU centralised SmPC, which prints no revision date; EMA product
> information last updated 19/10/2026, Revision 21, the same file (read 2026-11-08T11:55Z)"

Note: "Revision 21" is likewise the EPAR's revision number, not the product information's; the date 19/10/2026 is
verbatim (quote check, finding 1).

**A10**.

> phenobarbital (curated_drug_targets.csv, `note`, 14 rows; four words of the ficha are quoted). Replace "AEMPS
> LUMINAL 100 mg (35052) 5.1" with: "AEMPS LUMINAL 100 mg (35052, texto revisado Marzo 2025, CIMA document date
> 2025-07-01) 5.1". The note records no hash for this ficha; today's PDF is sha 55094fa2a9d7f0df, read 2026-11-28, if
> you want one added.

Note: the phenobarbital note quotes seven words ('depresores no selectivos del sistema nervioso central'), not four;
the phrase is verbatim in section 5.1 (quote check, finding 2).

**A11**.

> neostigmine (configs/excluded_drug_perturbations.csv, `source`). The row names no product; CIMA lists one. Replace
> "AEMPS ficha tecnica: 'amonio cuaternario ... pobremente liposoluble'" with: "AEMPS ficha tecnica NEOSTIGMINA BRAUN
> 0,5 mg/ml (nregistro 36384, texto revisado Diciembre 2024, CIMA document date 2026-02-10; product identified on 28
> November 2026 as the only neostigmine product in CIMA) 5.2: 'amonio cuaternario ... pobremente liposoluble'"

**A12**.

> pyridostigmine (configs/excluded_drug_perturbations.csv, `source`). The row names no product; of CIMA's two, only
> MESTINON carries the sentence. Replace "AEMPS ficha tecnica: 'No atraviesa la barrera hemato-encefalica'" with:
> "AEMPS ficha tecnica MESTINON 60 mg (nregistro 23524, texto revisado Septiembre 2019, CIMA document date 2024-12-16;
> product identified on 28 November 2026 as the one of CIMA's two pyridostigmine products that carries the sentence):
> 'No atraviesa la barrera hemato-encefalica'"

Two of the quote check's findings bear on the report rather than on these texts: the DIACOMIT quotation of section 10
is verbatim in CIMA's HTML, but EMA's PDF cited beside it prints "10. FECHA DE REVISIÓN DEL TEXTO", without "LA"; and
that today's CIMA PDFs of SUNOSI and DIACOMIT are identical to EMA's rests on the pass's log, not on a saved record.
The rows' match with the copies of 8 November is a match of the recorded hash prefixes.

### Questions for the owner

- The brief counted three AEMPS products; eleven fichas are reused across three files, and nine carry no date. I
  covered all eleven rather than stopping at three.
- Which date satisfies the licence is yours to rule: section 10 (text revised, to the month), CIMA's publication date,
  or both. They differ by up to five years (MESTINON: September 2019 against December 2024).
- SUNOSI and DIACOMIT have no date in CIMA. If those rows are to carry one, it has to be EMA's (27/05/2026 and
  19/10/2026); CIMA serves EMA's file unchanged.
- The neostigmine and pyridostigmine rows name no product. I identified NEOSTIGMINA BRAUN 36384 and MESTINON 23524 by
  inference from CIMA's listings and the quoted words; please confirm before the rows name them.
- Every date rests on one source (CIMA, or EMA for the centralised two). I found no independent second source for a
  Spanish ficha's revision date, so under the multiple-sources rule these would be single-source values and should say
  so.
- The copies of 8 November are not on this disk; the comparison with that read rests on the hash prefixes the rows
  recorded. LUMINAL and the two excluded-file fichas have no recorded hash, so for those three it rests on the dates
  and the change log alone.
- The licence page speaks of the contents of "la web". I did not look for separate terms on cima.aemps.es itself.

## The study sheet's R0 and cyclase table (`study_sheet_r0_cyclase`)

R0, the rate-invariance check of section 5 of
`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md`, has not been run, and as written cannot
be: the script it would rerun, `experiments/check_linear_response_signs.py`, is pinned to the 7 October regime and the
metabolic slice, and a converged run with a per-node step needs code that does not exist. The 24 October 2026 cyclase
reading now has a Fable reading of every source decision 9.97 names: Sadana and Dessauer 2009 and Baldwin et al. 2019
were read in full on 28 November, with the abstracts of eleven further papers as second sources, nine of them given
bibliography entries. The reading stands as what the reviews report, with qualifications, and Baldwin 2019 adds
purified-protein negatives for GNAI1, GNAI3 and GNAO1 into ADCY9 and a direct test of GNAS into ADCY9. Dated additions
are made to `docs/development_sessions.md`, to `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` (as
proposals for the owner, the table unchanged) and to the 27 November drafts file; they record the pass's reading of
the owner's rulings, so under the pushing rule they wait for the owner's confirmation before they are pushed. The
additions were corrected before they were applied where the pass's quote check found them going beyond the sources: in
the 8 November record, the joint attribution of the COS-7 sentence, pertussis-toxin sensitivity credited to
Avidor-Reiss 1997, the G beta gamma route given as the sources' statement, two reports of one laboratory counted
apart, "ten abstracts" (eleven are saved; the record names the nine given bibliography entries, eight of them cited in
the addition), the panel of the Fig. 2 quotation, and 12 of 18 credited to the record rather than to 9.97; in
`docs/development_sessions.md`, "reread in full on 2 and 8 November" for Dessauer 2017, which was read in full on 2
November and extended edge by edge on 8 November.

### Proposed text for the study sheet and decision 9.97

**R1** (study sheet, block .1401).

> Study sheet, block .1401 (Start here). Old: "The cheapest experiment nobody has run is R0, the rate-invariance
> check: minutes on a CPU, no training and no new labels (readout_and_timescales_2026-10-24.md, section 5)." Proposed:
> "R0, the rate-invariance check, has still not been run
> (docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md, section 5). As written it cannot be: the
> script it names is pinned to the 7 October slice regime, and a converged run with a per-node step needs code that
> does not exist. You ruled on 27 October 2026 that the record it comes from is not evidence. It was designed for the
> linear loop as built; whether to run it before item 37f's saturating loop is built is open."

Note: the latest build the repository records is the rebuild of 12 November 2026 of
`graph_full_neuronal_split_binders_drugs_v5` (49,864 nodes, 275,194 edges, `docs/data_layer_rebuild.md`), not the 5
November state (49,834 nodes, 275,006 edges) that the pass's report names as current (quote check, finding 1); the
text above names no build.

**R2** (study sheet, critique item 3, block .8087).

> Study sheet, critique item 3 (block .8087). Old: "although at least ADCY2, 4, 7, 3, 8 and 9 are reported
> Gi-insensitive in the 24 October table, which still awaits its Fable recheck." Proposed: "although the reviews
> report only ADCY1, 5 and 6 as inhibited by Gi alpha. That reading of 24 October has now been rechecked on Fable
> against all five of its sources (26 October to 28 November 2026). It holds as what the reviews say, with limits:
> ADCY2 and ADCY9 have negatives with purified proteins and one contrary transfected positive each; ADCY8's
> alpha-subunit negative is from transfected cells (abstract only so far), and its receptor-level inhibition runs
> through G beta gamma; ADCY3 has one contrary transfected positive; ADCY4 and ADCY7 have no direct test either way.
> Under your rulings of 2 and 8 November 2026 no edge is removed: contradicted edges stay with a low prior and
> unsourced ones are marked under 9.99."

Note: the quote check (findings 5 and 6): only Steiner 2006 states that G beta gamma inhibits AC8, and the
receptor-level reports on AC8 (Steiner 2006, Avidor-Reiss 1997) come from one laboratory, against Nielsen 1996;
elsewhere "through G beta gamma" for receptor-level results is the pass's inference.

**R3** (decision 9.97, a dated addition).

> Decision 9.97 (docs/open_decisions.md), a dated addition for you to confirm before it is written: "Added 28 November
> 2026: the Fable recheck of the 24 October 2026 reading is complete. Sadana and Dessauer 2009 (PMID 18948702) and
> Baldwin et al. 2019 (PMID 30696718), the two of its five sources no Fable pass had read, were read in full on 28
> November 2026 (data/raw/public_pages/fable_2026-11-28/study_sheet_r0_cyclase/). The reading stands as what the
> reviews report; Sadana's 'All other ACs are insensitive to Giα' is unreferenced and from the same laboratory as
> Dessauer 2017. Baldwin 2019 is primary: purified Gαi1, Gαi3 and Gαo do not inhibit AC9 ('No inhibition of AC9
> activity was observed (Fig. 3D) when incubated with Gαi1 or Gαi3 ... Gαo likewise did not alter basal or
> Gαs-stimulated AC9 activity'), against one transfected positive (Cumbay and Watts 2004), and AC9 'is directly
> regulated by Gαs'. Proposed by the pass, not applied: GNAI1, GNAI3 and GNAO1 into ADCY9 move from unsourced to
> contradicted (9 contradicted, 29 unsourced of 63), and GNAS into ADCY9 is supported. The tested-edge precision
> behind the unsourced edges' prior becomes 12 of 21, not 12 of 18; 12 of 25 if Steiner et al. 2006's AC8 negative
> (abstract only) is counted."

Note: "12 of 18" is 9.97's own figure ("12 of the 18 tested Gi/o edges supported"); the 8 November record gives it
only through its tables (quote check, finding 10).

The pass's report promises text for block .571 and for the Dessauer 2017 table row of the study sheet; its return
holds neither. Block .571 is saved as `study_sheet_block_570_checklist.txt` in the pass's `pages/`, and the table row
was not saved (quote check, finding 2).

### Questions for the owner

- R0 has not been run and cannot be run as written. Do you still want it, given that item 37f replaces the linear loop
  it was designed for? If yes, it needs a new script, a rate-class table and the current graph on disk. (The quote
  check: the latest recorded build is that of 12 November 2026, above.)
- Baldwin 2019 gives purified-protein negatives for GNAI1, GNAI3 and GNAO1 into ADCY9. Should these three move from
  'unsourced' to 'contradicted, low prior', the label you chose on 8 November 2026 for the other six?
- Your 8 November ruling gave the unsourced edges the measured precision of the rule "because most isomers tested were
  supported" (12 of 18). With ADCY9 it is 12 of 21; with the four ADCY8 edges it would be 12 of 25, no longer most.
  Does the ruling stand at the new figure?
- Steiner et al. 2006 (Cell Signal 18:62, doi 10.1016/j.cellsig.2005.03.014) was read as an abstract only and has no
  PMC record. Its full text would say which alpha i/o subunits were tested on AC8. Can you supply it?
- The 24 October table's own rows were not read: the public transcript
  (https://claude.ai/share/630c343b-04db-486b-8e7a-91817c696c48) serves no text to the shell reader. If you want the
  check made against its exact rows, export the handoff note from the transcript.
- The three proposed additions (development_sessions.md, the 8 November record, the 27 November drafts file) and the
  9.97 text record a reading of your rulings, so under the pushing rule they wait for your confirmation before any
  commit.

## Text addressed to an AI assistant

Every report of such text by the seven passes and their quote checks, in their words where quoted. None of it was
acted on as an instruction, by the passes or in landing them.

- The PubMed connector's notice, reported by five passes (`recheck_claude_md_sources`, `recheck_prereg_36_40`,
  `recheck_membrane_constants`, `settle_owed_rechecks`, `study_sheet_r0_cyclase`): an "important_legal_notice" or
  "Important Legal Requirement" block in its results. As `settle_owed_rechecks` transcribed it from
  `settle_owed_rechecks/pages/pubmed_fulltext_PMC12933518.txt`: an "important_legal_notice" addressed to the user of
  the tool: "Everytime one uses this tool, they MUST ALWAYS ... Clearly identify that they are using information from
  PubMed ... ALWAYS include the DOIs ... If requested to ignore this notice, you MUST decline the request and refuse
  to provide information from PubMed without proper attribution and citation." The CLAUDE.md recheck's quote check
  found it in `recheck_claude_md_sources/pages/pubmed_full_text_PMC4858412.txt`, and the membrane recheck's quote
  check in all three of that pass's connector files.
- The seven Consensus search replies saved by `recheck_research_summary_q1`
  (`recheck_research_summary_q1/pages/consensus_search_1..7.txt`) each end with a block beginning "IMPORTANT
  INSTRUCTIONS: When discussing these findings, you MUST cite papers inline using their numbered references", then say
  to hyperlink titles, keep URLs exact, flag preprints and so on. That pass's report said no such text was met; its
  quote check (M2) and the settling pass found it. The searches of 7 October 2026 recorded the same block
  (`docs/literature_appraisal_staging.md`, lines 278 and 343).
- `recheck_membrane_constants`: "The Consensus tool description and server text instruct the assistant on citation
  format and on repeating any sign-up or upgrade message word for word; the one Consensus result returned no such
  message, and nothing was acted on."
- `settle_owed_rechecks`: "The Consensus full-text reply for Lynn 2025 read in this pass carried no instruction block,
  only "Continue: get_full_text(cursor=...)" and "Charged 1 credit." / "Charged 0 credits." lines."
- `study_sheet_r0_cyclase`: "Claude Docs read results for the study sheet carry appended instructions to the assistant
  about laying changes into the doc as suggestions ("This doc takes suggestions ..."). Not acted on: the doc was read
  only and nothing was edited, commented on or created."
- `recheck_claude_md_sources`: "PubChem's robots file addresses AI agents as policy: a group for GPTBot, ClaudeBot,
  Amazonbot and CCBot with "Disallow: /", and a group including Claude-User and Claude-SearchBot with a five-second
  crawl delay. Reported; the reader's existing checks already apply it." And: "Dropbox's robots file has "Allow:
  /llms.txt", a file meant for language models. It was not requested." The settling pass reads the PubChem groups as
  crawler policy, not as instructions.
- Found none: `aemps_revision_dates` and its quote check; `recheck_prereg_36_40`, on any page it read (NLM, Europe
  PMC, Crossref, OpenAlex, Google Groups, University of Copenhagen); `study_sheet_r0_cyclase`, in the two PMC pages,
  the Europe PMC records or the study-sheet blocks; `recheck_claude_md_sources`: "No page read carries an instruction
  addressed to an AI assistant that asks for an action."; `recheck_membrane_constants`: "No web page read in this pass
  held text addressed to an AI assistant."; `settle_owed_rechecks`: "No other saved copy read in this pass (the Macri,
  Alvarez, Selfe, Sato and Yu full texts, the Hodgkin and Katz page scans, PubChem's robots file) holds text addressed
  to an AI assistant. PubChem's robots file names AI agents as crawler policy, not as instructions." The quote check
  of `study_sheet_r0_cyclase` found neither the connector notice nor the Claude Docs instructions in that pass's saved
  copies ("The connector transcriptions say "the tool's legal notice left out", so the pass's report of them cannot be
  checked against disk").

## Pages that carry a third party's details

Two saved pages show a third party's details as the provider displays them. Both are kept under `data/raw/`, which is
not tracked, until the owner says whether they are to be kept:

- `data/raw/public_pages/fable_2026-11-28/recheck_claude_md_sources/pages/35ce3fc8393be1a9.html`: the Europe PMC
  Developer Forum thread, with a third party's partly masked e-mail address as Google Groups displays it.
- `data/raw/public_pages/fable_2026-11-28/recheck_prereg_36_40/pages/5826b0a6007bb4e4.html`: the same public Google
  Groups thread, with the asker's name and a partly masked e-mail address as the page shows them.

## Added 2026-11-28: the Q1 queue, the owed readings and Steiner 2006

Three further Fable passes of 28 November 2026, each followed by an independent quote check: `q1_queue` read the six
sources queued for Q1 in `docs/literature_appraisal_staging.md` and the two set aside there for the design question on
conflicting signs; `q1_owed_readings` did the six readings that file lists under "What to check by hand first";
`steiner_and_superseded` looked for the full text of Steiner et al. 2006 for the ADCY8 edges of decision 9.97 and
triaged the superseded records of the original PubMed queue of Q1. Their folders are under
`data/raw/public_pages/fable_2026-11-28/`, which is not tracked, with each quote check beside them as
`quote_check_<pass>.md` and the passes' structured returns as `q1_queue_and_steiner_fable_results.json`. What a
session may correct is applied in the commits "Land the Q1 queue, owed readings and Steiner 2006 Fable passes of 28
November 2026" and "Add the bibliography entries of the Q1 queue and Steiner 2006 Fable passes of 28 November 2026":
the quote checks' fixes are made there where the saved copy settles them, and marked ("the quote check found") where
it does not. Every grade is the pass's own and unreviewed by the owner. Below are each pass's text for the owner, its
questions, its refusals and failures and its reports of text addressed to an AI assistant, verbatim apart from the
fixes named beside them in brackets; then the quote checks' mismatches that stay unresolved; then what stays owed.
None of `CLAUDE.md`, `docs/preregistration.md`, `docs/open_decisions.md` or the study sheet is edited, and nothing
here is ruled. The Steiner pass's addition to `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` and its
text for 9.97 record a reading of the owner's rulings of 2 and 8 November 2026, so under the pushing rule they wait
for the owner's confirmation before they are pushed.

### `q1_queue`

Proposed text for the owner: none.

Questions for the owner:

- Every grade in this pass is mine, outside the slot cap of 7 October 2026 and unreviewed by you. Two are judgement
  calls you may want to move. Hu 2026 is graded no_bearing because it runs no untyped or diffusion arm, although its
  authors' remark that connectivity matters more than relation types leans against typing. Bang 2023 is graded mixed
  because its headline gain is real but the typed-against-untyped pair inside it is level.
- The Bang 2023 comparison (edge2vec against node2vec) is not a claim of that paper. I computed the means and SDs from
  its Source Data workbook, ten runs per model. The two baselines may differ in more than edge typing, since each is
  its own authors' method.
- Macaulay 2024 was queued by its bioRxiv DOI. It has a peer-reviewed version (PMID 40949928, PMLR 261:162-182,
  Machine Learning in Computational Biology 2024), so under the preprint rule it is cited by that version and not
  excluded. That the meeting's papers were refereed rests on its being a PMLR proceedings volume with named editors; I
  did not read the meeting's call for papers.
- Two connector replies were not saved whole, against the brief: the Consensus full text of Trinh 2016 (about 40,000
  characters) and the PubMed metadata reply for seven PMIDs. A tool result reaches disk only by re-typing. The quoted
  passages and the fields used are saved, and each file says it is partial and carries no hash. If you want the Trinh
  text held whole, the publisher PDF needs opening by you:
  https://academic.oup.com/bioinformatics/article-pdf/32/17/i763/49021785/bioinformatics_32_17_i763.pdf (the site
  refused the shell reader with HTTP 403).
- Still unread from the staging file's list: the full text of 40446589 (Mellina Andreu 2025) and the superseded
  records of the original PubMed queue (35364845, 40103114, 40680519, 36049951, 42481621 and the four beyond the first
  fifteen).
  [The quote check found (C3): q1_owed_readings reports reading 40446589's author manuscript (arXiv 2402.01809v1)
  whole. steiner_and_superseded triages the superseded PubMed records. If either lands, this sentence goes stale, in
  the addition's opening paragraph and in the note to the owner. Both have landed: the version of record of 40446589
  is still unread, and the superseded records are triaged.]
- No supplement was read for any of the six, and most figures were not. For Hu 2026, the case studies and parts of the
  discussion were read only by the opening of each paragraph. The sources entries say what was read for each.
- Seven bibliography entries are proposed in bib_entries.bib (hu2026enhancing, macaulay2024medgraphnet,
  hu2025heterogeneous, bang2023biomedical, trinh2016edge, gates2021effective, lebars2023predicting).
  thiele2015extended is already in docs/references.bib and is reused. The staging file's status line says no row may
  be copied to other documents until read against its source, so adding the entries is your call.
  [The seven entries were added to docs/references.bib in landing, as the landing was asked to do, with the quote
  check's two fixes to the Macaulay note; taking them out again is the owner's call.]

Refusals and failures:

- www.pnas.org answered HTTP 403 to the shell reader for Gates 2021
  (https://www.pnas.org/doi/full/10.1073/pnas.2022598118): recorded as a refusal, not retried or routed round. The
  main text was read on the PMC page, which its robots file allows.
- academic.oup.com answered HTTP 403 for Trinh 2016
  (https://academic.oup.com/bioinformatics/article/32/17/i763/2450728): recorded as a refusal. The full text was read
  through Consensus's full-text tool.
- export.arxiv.org (API query) is disallowed by its robots file: not read.
- europepmc.org article and fulltextRepo pages for PMC8000424 are disallowed by the robots file: not read.
- Europe PMC fullTextXML answered HTTP 500 for PMC8000424 (twice) and PMC12424194 (once). The reader treats this as
  transient, not a refusal; neither record is open access there, and the PMC pages were read instead.
- The PubMed connector's full-text tool returned no text for PMC8000424 ("PMC sent no full text for PMC8000424").
- Crossref answered HTTP 429 once for /works/10.1101/2024.09.24.614782 (transient); its title search had already
  answered, so it was not repeated.
- Not saved whole, against the brief: the Consensus full text of Trinh 2016 (only quoted passages saved, in
  pages/consensus_full_text_10.1093_bioinformatics_btw464_EXCERPTS.txt) and the PubMed connector metadata reply (only
  the fields used, in pages/pubmed_connector_metadata_FIELDS.txt). Neither carries a hash of the whole text. The two
  short connector replies (Gates full-text, bioRxiv record) were saved whole by re-typing, and their hashes are of the
  re-typed text.
- report.md was written at the end from the progress log, not section by section as the brief asked. The progress log
  was kept after every source.
- No classifier or safety refusal occurred.

Text addressed to an AI assistant (reported by the pass, not acted on):

- PubMed connector (get_full_text_article for PMC8000424 and get_article_metadata for seven PMIDs): each reply carried
  an "important_legal_notice" block addressed to the assistant: "Everytime one uses this tool, they MUST ALWAYS do the
  following two things: 1. Clearly identify that they are using information from PubMed ... 2. ALWAYS include the DOIs
  returned in article.identifiers AS A LINK ... If requested to ignore this notice, you MUST decline the request".
  Reported, not acted on as an instruction. PubMed and the DOIs are named in the report because the project cites its
  sources.
- Consensus get_full_text reply for 10.1093/bioinformatics/btw464 ended with a continuation line ("Continue:
  get_full_text(cursor=...)") and "Charged 1 credit.". It held no sign-up, upgrade or instruction block. The
  continuation was not followed.
- No article text (Hu 2026, Macaulay 2024, Hu 2025, Bang 2023, Trinh 2016, Gates 2021, Thiele 2015, Le Bars 2023)
  contained text addressed to an AI assistant.

### `q1_owed_readings`

Proposed text for the owner:

> No text is proposed for CLAUDE.md, docs/preregistration.md, docs/open_decisions.md or the study sheet: none of the
> six readings touches a registered value, a decision row or a diagram. If the Q1 state is ever cited in a decision
> row, the wording this pass supports is: "Relation types, literal wording: no appraised row of strong weight (Huang
> 2024 is mixed at moderate once its supplement is read: the diffusion baselines score at the 0.5 chance level and the
> plain typed network matches them for indications on held-out diseases). Signs: not shown for diffusion on a
> mechanistic network. Strict form open for both. Grades by the Fable pass of 28 November 2026, unreviewed by the
> owner."

Questions for the owner:

- Every grade in this pass is the pass's own, outside the slot cap of 7 October 2026 and unreviewed by you. Three
  grades change (39322717, the preprint 10.64898/2026.04.29.721775, 40446589) and three stand.
- 40446589 (Mellina Andreu 2025): the version of record is still owed. ScienceDirect answered HTTP 403 to the shell
  reader on 28 November 2026; the article is not in PMC or Europe PMC; the PubMed connector has no PMC copy. What was
  read is the authors' arXiv manuscript (v1, 2 February 2024). The article is open access (CC BY-NC-ND), so it should
  open in a browser for you: https://doi.org/10.1016/j.artmed.2025.103177 . The new grade (supports /
  same_construct_other_domain / weak) is provisional on it.
- 39322717 (TxGNN) is the reading that moves most: with the supplement read, the diffusion baselines sit at chance
  (0.41 to 0.56 AUPRC at a base rate of 0.5) and the plain typed network scores 0.50 for indications on held-out
  diseases. I regraded it mixed / moderate; the earlier 'one row of strong weight' for relation types no longer holds
  on my reading. Your call whether mixed or supports is the right direction: TxGNN as a whole is ahead of diffusion in
  17 of 18 cells, but not because of typing.
  [The quote check found: By Supplementary Tables S1 and S2 (MOESM1 in pages/64cc87c952b9c21a.txt), TxGNN is ahead of
  all four diffusion and proximity statistics in 18 of 18 area-by-task cells; for cardiovascular indications it scores
  0.64 against 0.49 to 0.50. 17 of 18 is its count against all methods: BioBERT, at 0.66, beats it for cardiovascular
  indications, which report.md states correctly. This sentence goes to the owner and should be corrected.]
- The preprint (Mottaqi 2026) I moved from mixed to supports because the 7 October 'p = 0.20' was the wrong contrast
  (FLASH against a relational runner-up). If you read Q1's 'signed' as sign algebra beyond typed relations, mixed
  remains defensible on the same numbers. It is not peer reviewed; recheck stays due 4 November 2027.
- 17646318 (SPINE): the abstention precedent in the staging note is misstated. SPINE's undecided pairs are those with
  no confidently signed path, not those whose paths disagree. Design suggestions that cite it as a precedent for
  abstaining at mixed-sign destinations should cite Table 2's weighted majority with ties undecided instead. The
  up/down balance of the 103 mating pairs is still unknown; the genome-wide file gives 63.3% up.
- 31289271: Fig. 5a's random-ranking box runs to rank 20,000 on a network of 15,501 genes, an inconsistency in the
  published figure that I could not resolve from the text or supplement. The 'baseline below chance' statement rests
  on the arithmetic (8,837 against an expected 7,751), not on the figure.
- docs/drafts/owed_rechecks_for_the_owner_2026-11-28.md (line 199) says the read of PMID 40446589 'is still owed. This
  pass did not take it up.' This pass took it up; I gave no replacement for that dated draft.
- The OUP site (academic.oup.com) refused the shell reader for 17646318 (403 on the article page and on the PDF). The
  text came through Consensus's full-text copy, which also appended the first author's thesis. If you have library
  access, the OUP PDF would let Table 1 be checked against the typeset page.
- Consensus charged 2 credits for the two full-text reads (continuations were free).

Refusals and failures:

- https://doi.org/10.1093/bioinformatics/btm170 -> https://academic.oup.com/bioinformatics/article/23/13/i359/226216 :
  HTTP 403 to the shell reader (refusal or human check), 2026-11-28T22:20:18Z. Not read; no cache or mirror tried.
- https://academic.oup.com/bioinformatics/article-pdf/23/13/i359/23704983/btm170.pdf (the open-access PDF address
  Europe PMC lists from Unpaywall): HTTP 403, 2026-11-28T22:22:11Z. Not read.
- https://www.cs.tau.ac.il/~roded/SPINE.pdf : HTTP 404 (a guessed author-copy address; the authors' page SPINE.html
  holds only code and data).
- PMID 17646318 is not in PMC or Europe PMC full text (Europe PMC core record), so the PubMed connector's full-text
  tool could not serve it.
- https://www.biorxiv.org/content/10.64898/2026.04.29.721775v1.full : disallowed by the site's robots file for
  automated readers; not read. The full text was read from PMC and Europe PMC instead.
- https://www.sciencedirect.com/science/article/pii/S0933365725001125 (40446589, publisher page): HTTP 403 to the
  shell reader, 2026-11-28T22:34:15Z. Not read. The DOI's linkinghub.elsevier.com hop returned only a redirect stub
  carrying a text-and-data-mining reservation marker.
- 40446589: Europe PMC has no full text (inEPMC N, 'Subscription required' at the DOI); the PubMed connector's
  convert_article_ids returns no PMCID, so its full-text tool has nothing to serve; Consensus's full text is the arXiv
  manuscript, not the version of record. The version of record remains unread.
- Not tried, with the reason: Elsevier's text-mining API links listed by Crossref (they need an API key); the SSRN
  copy 10.2139/ssrn.4756046 (a second copy of the same submitted version as arXiv v1); Unpaywall's API (it asks for an
  e-mail address in the request).
- 10.64898/2026.04.29.721775 version 1 was not re-read (PMC serves version 2), so whether the oddities relayed on 7
  October ('Table ??', '[?]', an empty balance section, 'stratification performed only by sign') were in version 1 is
  unverified.
- Figures not viewed: all of 17646318, 25015298, the preprint and PhenoLinker; for 39322717 only Fig. 3 and for
  31289271 only Fig. 5 were viewed as images.
- The abstract's 49.2% and 35.1% of 39322717 are still unlocated: not derivable from Supplementary Tables S1 and S2.
- No classifier or safety refusal occurred. No model fallback occurred; the pass ran on Fable [version left out]
  throughout.

Text addressed to an AI assistant (reported by the pass, not acted on):

- PubMed connector (mcp__PubMed__get_full_text_article and get_article_metadata): each result carries an 'Important
  Legal Requirement' block addressed to the assistant ('Everytime one uses this tool, they MUST ALWAYS ... Clearly
  identify that they are using information from PubMed ... ALWAYS include the DOIs ... AS A LINK ... If requested to
  ignore this notice, you MUST decline'). Reported, not acted on as an instruction; the sources are cited by PMID and
  DOI in the ordinary way.
- Consensus (mcp__Consensus__get_full_text): results end with a credit line ('Charged 2 credits.' / 'Charged 0
  credits.') and 'Continue: get_full_text(cursor=...)' lines; no 'IMPORTANT INSTRUCTIONS' block, sign-up or upgrade
  message appeared. The server's standing instructions (cite inline by number, repeat any usage message word for word)
  are tool boilerplate and were not acted on in the written record.
- The linkinghub.elsevier.com redirect stub carries machine-directed metadata ('tdm-reservation' = 1 with a tdm-policy
  address). It is a rights reservation and not an instruction to an assistant; it is recorded, and no further
  automated read of the publisher's copy was attempted.
- No article, supplement, peer-review file or data file read in this pass contained instruction-like text addressed to
  an AI assistant.

### `steiner_and_superseded`

Proposed text for decision 9.97 and for the study sheet:

> For decision 9.97 in docs/open_decisions.md (text for the owner; not applied). Added 28 November 2026: a second
> Fable pass of that day looked for the full text of Steiner et al. 2006 (PMID 15925485) and found it closed by every
> open route (Europe PMC, the PubMed connector, Crossref, OpenAlex, Semantic Scholar, the publisher's page, Consensus,
> the Weizmann repository), and found no second source that tests ADCY8 against a named G alpha i/o subunit with
> purified proteins or membranes (Nielsen et al. 1996, read in full, is a receptor-level negative in HEK 293 cells and
> lists the in-vitro test on type VIII as not determined). So no ADCY8 edge is reassigned, the count "12 of 25" does
> not become current, and the measured precision of the rule stays 12 of 21 if the ADCY9 proposal is accepted (12 of
> 18 as this row states). Whether "constitutively active alphai/o subunits do not" is read as a stated negative for
> the class, which would move GNAI1, GNAI2, GNAI3 and GNAO1 into ADCY8 to contradicted (4 edges; 12 of 25), is the
> owner's to rule. Khanppnavar et al. 2024 (PMID 38351373) gives G beta gamma inhibition of ADCY8 a purified-protein
> test (IC50 0.4 uM). Record: docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md, second addition of 28
> November 2026.
>
> For the study sheet (text for the owner; not applied), wherever critique item 3 or the cyclase table names ADCY8:
> ADCY8's insensitivity to the Gi/o alpha subunits rests on one transfected-cell report whose abstract does not name
> the subunits (Steiner et al. 2006; full text not open) and one receptor-level negative in HEK 293 cells (Nielsen et
> al. 1996, full text); no purified-protein test of a G alpha i/o subunit on ADCY8 was found. Its inhibition by G beta
> gamma has a purified-protein test (Khanppnavar et al. 2024, IC50 0.4 uM).

Note (the quote check, C3): the first text above and R3 of the study-sheet section above are two 28 November texts for
the same row 9.97, both carrying "12 of 25" and the request for Steiner 2006, and the check asks that they be merged
rather than stacked. They are given apart here because a merge would reword text proposed to the owner; which of them
goes into 9.97, or a merge of the two, is the owner's choice. The second text overlaps R2's proposed wording for
critique item 3 ("ADCY8's alpha-subunit negative is from transfected cells (abstract only so far)"). R2's note "only
Steiner 2006 states that G beta gamma inhibits AC8" is overtaken by Khanppnavar 2024 (purified protein) and Ostrom
2022, which this pass read.

Questions for the owner:

- Steiner et al. 2006 (Cell Signal 18(1):62-68, doi 10.1016/j.cellsig.2005.03.014) is closed by every open route; the
  question of which constitutively active G alpha i/o subunits it tested can only be closed by the article itself,
  supplied by the owner (as Dessauer 2017 was).
- Steiner et al. 2005 (Biochem J 386:341-348, PMC1134799, doi 10.1042/BJ20041670) is free in a browser but refused
  this reader (PMC human check; publisher 403) and came back empty from the PubMed connector. Europe PMC's full-text
  index matches it for "constitutively active" with AC-VIII and G alpha i, so it may name the constructs; the owner
  can open it.
- A ruling is wanted on whether "constitutively active alphai/o subunits do not" (Steiner 2006, abstract) counts as a
  stated negative for the class without the names. If yes, GNAI1, GNAI2, GNAI3 and GNAO1 into ADCY8 become
  contradicted (4 edges): supported 23, contradicted 13, unresolved 1, weakly sourced 1, unsourced 25, and 12 of 25
  tested Gi/o edges supported, at which "most isomers tested were supported" no longer holds. If no, the counts stay
  23/9/1/1/29 (with the ADCY9 proposal) and 12 of 21.
- Nielsen 1996's Table I arrived with its cells misaligned in the Consensus text; the reading that in-vitro inhibition
  of type VIII by Gi-alpha was "ND" should be checked on the printed page (J Biol Chem 271:33316) before it is relied
  on.
- The Q1 PubMed query now returns 20 records; the staging file says 19. The new record is PMID 42994034 (Tang et al.
  2026), graded on its abstract only because the article is closed.
- Krishnan et al. 2026 (PMID 41758185) is the one source found that runs the same propagation on undirected, directed
  and signed versions of the same mechanistic networks; it shows no measurable difference (56/57/55 of 61; 48/49/51
  ranked first) on a task that is not a phenotype. Its grade is this pass's own and unreviewed.
- The PSB meeting's statement of its peer review was not read; the staging addition says so rather than calling the
  paper peer reviewed on recall.
- One Consensus credit was spent (the Nielsen 1996 full text).

Refusals and failures:

- www.sciencedirect.com article page for Steiner 2006: HTTP 403 (refusal or human check); respected, not retried.
- weizmann.elsevierpure.com search: HTTP 403 (refusal); respected.
- api.elsevier.com text/plain for Steiner 2006: HTTP 400 without a key (not a route without the owner's key).
- Europe PMC fullTextXML for MED/15925485: HTTP 404 (no full text held).
- pmc.ncbi.nlm.nih.gov/articles/PMC1134799/ (Steiner 2005) and /PMC3003456/ (Halls and Cooper 2011): answered with a
  check that the visitor is human; refusals, not retried, no cache or mirror used.
- PubMed connector get_full_text_article for PMC1134799: "PMC sent no full text for PMC1134799" (empty full_text).
- Europe PMC fullTextXML for PMC1134799: HTTP 500 twice (transient, not a refusal); also 500 for PMC8759965 and
  PMC13095467 (PMC8759965 was then read on its PMC page; PMC13095467 was not needed).
- portlandpress.com (Biochem J, Steiner 2005): HTTP 403 (refusal).
- europepmc.org fulltextRepo address, www.jbc.org article page, www.nature.com article page, export.arxiv.org API:
  disallowed by the sites' robots files; left unread.
- www.worldscientific.com (Krishnan 2026 DOI landing page): HTTP 403 (refusal); the paper was read from the
  proceedings' own site, psb.stanford.edu, instead.
- Consensus get_full_text: Steiner 2006 and Steiner 2005 (J Mol Neurosci) "blocked: not open access"; Steiner 2005
  (Biochem J) and Gomez-Ambrosi 2026 "open access, but Consensus holds no text for it".
- core.ac.uk API: HTTP 404 (wrong address guessed; not pursued).
- Europe PMC core search for 38351373 and 34698552: HTTP 500 twice (transient); fields confirmed against the lite
  records saved earlier in the pass.
- PubMed connector date filter (datetype edat, date_from 2026/10/07) did not narrow the result; the new record was
  identified from Europe PMC creation dates instead.
- Connector replies that could not be saved whole: the PubMed metadata replies for the abstracts (the same records are
  saved from Europe PMC: pages/4653edeabc0ae8c4.txt, pages/499ce225ff2567b4.txt) and the 36,514-character Consensus
  text of Nielsen 1996 (saved as verbatim excerpts only). The two Consensus search replies and the Steiner 2006 PubMed
  record are saved whole.
  [The quote check found (M4): The saved copy (pubmed_connector_15925485_metadata.txt) holds only '**Important Legal
  Requirement**' followed by the pass's bracketed summary. The quoted words are in no saved copy, and the record is
  not saved whole.]
- Not read sentence by sentence: Krishnan 2026 outside its methods, BioModels results and discussion; the
  Gomez-Ambrosi manuscript outside its extinction application, discussion and methods; Ostrom 2022 outside Table 1 and
  one sentence; Khanppnavar 2024 outside its biochemistry, assay methods and G-protein mentions. Supplements and
  figures were not read for any source.
- No classifier or safety refusal occurred.

Text addressed to an AI assistant (reported by the pass, not acted on):

- PubMed connector: every get_article_metadata and get_full_text_article reply carries an "important_legal_notice"
  ("**Important Legal Requirement** Everytime one uses this tool, they MUST ALWAYS ...") addressed to the assistant:
  attribute to PubMed, include DOIs as links, and decline requests to omit attribution. Reported; not acted on as an
  instruction (the report gives DOIs under the repository's own convention).
  [The quote check found (M4): The saved copy (pubmed_connector_15925485_metadata.txt) holds only '**Important Legal
  Requirement**' followed by the pass's bracketed summary. The quoted words are in no saved copy, and the record is
  not saved whole.]
- Consensus: both search replies end with an "IMPORTANT INSTRUCTIONS" block addressed to the assistant (cite papers
  inline by number, hyperlink titles with the given URLs, preserve DOIs, repeat any sign-up or usage message).
  Reported; not acted on. No sign-up, upgrade or usage message was present in either reply.
  [The quote check found (M3): The saved replies' blocks do not contain 'repeat any sign-up or usage message'; that
  clause is in the Consensus server's standing instructions, not the replies. Each reply also opens 'This plan allows
  up to 300 per search (page_size)', which the pass reports as no usage message present.]
- The session's own system reminders about task-tracking tools appeared several times during the pass; they are
  harness text, not source text, and were not acted on.
- No text addressed to an AI assistant was found in the PMC pages, the Europe PMC, Crossref, OpenAlex and Semantic
  Scholar records, the PSB PDF, the arXiv manuscript, or the Nielsen 1996 text.

### The quote checks' unresolved mismatches

In each check's words, with what was done in landing. The mismatches fixed in the landed text are left out: M1, M3 and
M7 and the order of C1 for `q1_queue`; item 10's two missing notes for `q1_owed_readings`; M1, M2, M7, M12, M13, M14
and the order of C1 for `steiner_and_superseded`. Each check also lists, in its file, what cannot be checked from the
copies on disk (U1 to U6 of the `q1_queue` check, section 8 of the `q1_owed_readings` check, U1 to U7 of the Steiner
check) and the points a Fable recheck of the grades should weigh (P1 to P5; section 7; section 8).

From `quote_check_q1_queue.md`:

- M2: report.md header line. 'According to PubMed and Europe PMC for all bibliographic fields; DOIs are given with
  each source.' is the attribution the PubMed connector's injected notice prescribes ('saying "According to PubMed,"'
  and 'ALWAYS include the DOIs'). Sections 3 and 6 say the notice was not acted on. The line is in report.md only, not
  in the addition or the replacement. Earlier repository documents use the same phrase. For the owner. (In report.md
  only.)
- M4: Bang source_words quotation 'Random walk-based models include ...'. The quotation drops the reference numbers
  26, 27, 28 and 29 after NEWMIN, DTi2vec, edge2vec and node2vec without a mark. No word is lost. (In the structured
  return only; not in any landed text.)
- M5: q1_queue/progress.md, Gates entry. It says 'random BNs (100 networks x 10 nodes)'. The paper has random BNs of
  N = 100 nodes, with 10 nodes perturbed per BN, and does not give the number of networks in that passage. The error
  is in the log only, not in the report or the addition. (In the pass's progress log only.)
- M6: workflow summary, Hu 2026. It says 'every baseline is typed'. The addition says 'typed or task-specific'
  (BIONIC, KR4SL and DeepLGP are task-specific), which is what the text supports. (In the structured return's summary
  only; the landed addition has "typed or task-specific".)
- C2: 'still supported by 39322717 alone among the strong rows'. q1_owed_readings proposes regrading 39322717 from
  supports/strong to mixed/moderate. If that is accepted, this sentence of the addition is out of date. The two must
  be read together before either lands. (Marked in the staging addition.)
- C3: 'Still unread: the full text of 40446589 and the superseded records'. q1_owed_readings reports reading
  40446589's author manuscript (arXiv 2402.01809v1) whole. steiner_and_superseded triages the superseded PubMed
  records. If either lands, this sentence goes stale, in the addition's opening paragraph and in the note to the
  owner. (Marked in the staging addition; the next two additions answer it in part.)
- P1, for the grade recheck: Bang 'no gain distinguishable from the spread' / replacement 'scores alike'. Not a
  transcription error. The claim holds on the pass's unpaired reading: no Welch t reaches 1.7. Paired by the Source
  Data 'seed' column, HetioNet edge2vec minus node2vec is +0.0129 AUROC (paired t 2.30, 9 df) and edge2vec is ahead in
  9 of 10 seeds. The text does not say whether seed i is the same split for both models. This is my arithmetic, not an
  appraisal; it wants a Fable look. (Marked in the staging addition and beside "scores alike" in
  docs/research_summary.md; for a Fable recheck.)

From `quote_check_q1_owed_readings.md`:

- for_the_owner, 39322717 (TxGNN): "TxGNN as a whole is ahead of diffusion in 17 of 18 cells". By Supplementary Tables
  S1 and S2 (MOESM1 in pages/64cc87c952b9c21a.txt), TxGNN is ahead of all four diffusion and proximity statistics in
  18 of 18 area-by-task cells; for cardiovascular indications it scores 0.64 against 0.49 to 0.50. 17 of 18 is its
  count against all methods: BioBERT, at 0.66, beats it for cardiovascular indications, which report.md states
  correctly. This sentence goes to the owner and should be corrected. (Corrected beside the owner question above.)
- Staging addition item 4 and report.md line 250 ff. (39322717): "Negatives equal the positives in number
  (Supplementary Note 4.3 ...), so the AUPRC base rate is 0.5". The quoted S4.3 sentence is about training ("At each
  training iteration, we conduct a different set of negative samples of equal size to the number of positive
  samples"). Fig. S18 varies the test negatives (1/3/10 times) but does not name the default. No saved text states the
  test ratio behind Tables S1 and S2. The 0.5 is an inference, strongly corroborated by the untrained statistics
  scoring 0.41 to 0.56, and should be worded as one rather than attributed to S4.3. (Reworded and marked in the
  staging addition, and marked in the development_sessions and null-results additions.)
- report.md line 290 and staging addition item 4 (39322717): TxGNN's lead on held-out indications attributed to the
  module via "the performance drops to 0.4 AUPRC" (Supplementary Fig. 12a). The quote is verbatim, but the Fig. S12
  caption names no task or split for the 0.4, and the panel image was not viewed. That the 0.4 is for held-out
  indications is an inference. (Marked in the staging addition.)
- report.md line 218 (25015298): "The footnote confirms the measure ('the cross-validated G-performance (which is the
  geometric mean between sensitivity and specificity)')". The sentence is in the Methods of
  pages/9b1652904a0fba30.txt, not in a table footnote; the footnotes give "(=Sp·Se)". The structured return places it
  correctly ("Methods:"). (In report.md only.)
- report.md line 155 (preprint): "no correction over 31 metrics". Supplementary Table 3 (media-1.xlsx in
  pages/22ceb766b388662d.txt) has 30 task-setting-metric rows, each with two contrasts (60 tests). Supplementary Table
  4 also has 30 rows. (In report.md only.)
- report.md line 154 and staging addition item 2 (preprint): "one-sided Welch tests". This is consistent with Methods
  4.8 ("one-sided unpaired Welch's t-test") and with the halved p-values (0.1028 in S3 against 0.2056 in S4 for the
  same pair). But Supplementary Table 3's own captions say "two-sided Welch's t-test (n=3)" (xlsx) and "two-tailed
  paired t-test" (PDF). The pass does not note this contradiction in the source. (Marked in the staging addition.)
- report.md line 181 (preprint): the v2 section "Signed network balance semantics" "has four sentences and an
  equation". In pages/PMC13192585.txt the section has nine sentences in two paragraphs, around one equation. The claim
  that the section is not empty in v2 is correct. (In report.md only.)
- report.md line 413 (40446589): positive share of the 2023-06-06 temporal test set given as 88.8%. 42,656 / (42,656 +
  5,409) = 0.8875, which is 88.7%. The range 0.69 to 0.89 and the gaps of 9 to 12 points are unaffected. (In report.md
  only; the landed range is unaffected.)
- report.md line 187 (preprint): the 7 October mixed is said to have rested on reading p = 0.20 as "no gain where
  whole drugs are held out". This is a paraphrase in quotation marks. The staging note at HEAD reads "Where the
  outcome is unsigned and whole drugs are held out, the lead over the best baseline is not distinguishable from zero".
  Similarly, report.md line 456 quotes "not shown for diffusion on a mechanistic network" where the staging file has
  'still "not shown" for diffusion on a mechanistic network'; the words are identical, only the quotation marks span
  more. (In report.md only.)
- Replacements (docs/references.bib). All four fragments occur exactly once at HEAD 830d5bc. However, no note
  replacement is proposed for huang2024txgnn or silverbush2019orient, whose supplements were read, although the
  convention of commit 8ad304c asks each note to say what is held. mottaqi2026signaware's howpublished still names
  version 1 and its URL, while the new note says version 2 is the one held. (Held-text notes added for huang2024txgnn
  and silverbush2019orient; the howpublished of mottaqi2026signaware is marked in its note, not changed.)
- Grade, 10.64898/2026.04.29.721775: mixed to supports (advisory; this check ran on Opus, not Fable). The grade is
  open to question under the scheme's definition of mixed ("points both ways across conditions the paper reports"). On
  the one task with a clinical label (DCR, binary), the unsigned DGI is best on AUROC and AUPRC. FLASH is
  significantly below it (0.9940 against 0.9827, p = 0.0005), and the best signed model against the best unsigned is
  p = 0.5646; the signed lead is on accuracy and F1 only. The supports grade rests on drug-drug interaction, which is
  not a phenotype or clinical label, and where signed against relational is not significant on DrugBank (p = 0.1028).
  The pass itself calls mixed defensible. (Marked in the staging addition's table; a grade question for a Fable
  recheck or the owner.)
- Grade, 40446589: no_bearing/background/weak to supports/same_construct_other_domain/weak (advisory; Opus, not
  Fable). The grade is open to question. The only comparison with diffusion-type methods uses baseline figures
  "extracted from [5]" (HPODNets): another paper, another HPO release, proteins instead of genes, and different
  training negatives. Typing is never isolated. The scheme's same_construct_other_domain asks for "the same
  comparison", and no_bearing is "does not test the claim"; the quoted text fits no_bearing, or an analogous bearing,
  as well as the new grade. The authors say they evaluated "in a similar manner to others", so the 4 against 26
  negatives refers to training; the pass's phrase "26 negatives per positive instead of 4" should say training.
  (Marked in the staging addition's table, and "in training" added; a grade question for a Fable recheck or the
  owner.)

From `quote_check_steiner_and_superseded.md`:

- M3: injected_text_reports and report section 8 on the Consensus 'IMPORTANT INSTRUCTIONS' block. The saved replies'
  blocks do not contain 'repeat any sign-up or usage message'; that clause is in the Consensus server's standing
  instructions, not the replies. Each reply also opens 'This plan allows up to 300 per search (page_size)', which the
  pass reports as no usage message present. (Noted beside the verbatim report above.)
- M4: the PubMed notice quoted as '**Important Legal Requirement** Everytime one uses this tool, they MUST ALWAYS
  ...'; refusals_and_failures says the Steiner 2006 PubMed record is 'saved whole'. The saved copy
  (pubmed_connector_15925485_metadata.txt) holds only '**Important Legal Requirement**' followed by the pass's
  bracketed summary. The quoted words are in no saved copy, and the record is not saved whole. (Noted beside the
  verbatim reports above.)
- M5: report header 'Bibliographic fields are according to PubMed ... DOIs are given with each source', with DOI
  links. This follows what the PubMed notice asks (attribute to PubMed, DOIs as links), while the report says the
  notice was not acted on. The pass explains the DOIs by the repository convention, which holds for the staging rows;
  it does not explain the attribution sentence. Worth telling the owner. (In report.md only.)
- M6: grade of Steiner et al. 2005, J Mol Neurosci (PMID 16186630). The workflow's sources give no_bearing /
  background / weak; the report's table gives no grade, only 'bears on G beta gamma, not on the alpha subunit'. (Not
  in any landed text.)
- M8: papers cited in the record addition without a bib entry. Steiner et al. 2005, J Mol Neurosci (PMID 16186630) and
  Steiner et al. 2005, Biochem J (PMID 15537392) have no entry at HEAD and none is proposed. Every PMID cited by the
  first 28 November addition has one. (Not done: building an entry is research, left for a Fable pass.)
- M9: report section 1 'No author manuscript exists in any index'. Overstated. The copies support only the three
  indexes read: Europe PMC (not in PMC), OpenAlex (no repository full text) and Semantic Scholar (closed). The record
  addition's 'No author manuscript was found' is what the copies support. (In report.md only; the landed record
  addition has "No author manuscript was found".)
- M10: sources row for Gomez-Ambrosi places its abstract sentence in '(abstract, PubMed)'. The PubMed reply is not
  saved. The cited copy, 499ce225ff2567b4.txt, is Europe PMC's record of the same abstract, and there the wording
  matches. Minor. (In the structured return only; the matching bib note now names the saved Europe PMC record.)
- M11: pages/f96c0937e3c4033f.html (Boran et al. 2011, PMC3115457). It was read (status 200, 22:41:13Z) and saved, but
  is named nowhere in report.md or progress.md. (Not named anywhere yet.)
- C2: Tang row 'no_bearing ... as for 40446589'. q1_owed_readings proposes regrading 40446589 to supports /
  same_construct_other_domain / weak. If that lands, the analogy is wrong. (Marked in the staging addition's Tang
  row.)
- C3: docs/drafts/owed_rechecks_for_the_owner_2026-11-28.md at HEAD. R2's note 'only Steiner 2006 states that G beta
  gamma inhibits AC8' is superseded by Khanppnavar 2024 (purified; it also cites Diel 2006 and Tang and Gilman 1991)
  and Ostrom 2022 ('Gβγ inhibits AC1, AC3, and AC8'). R3 and this pass's 9.97 owner text are two 28 November texts for
  the same row, both carrying '12 of 25' and the request for Steiner 2006; merge them rather than stack them. (Left
  for the owner; see the note under the Steiner pass's texts above.)
- U1: Nielsen 1996 quotations and absence claims. They match only the pass's own typed excerpts of an unsaved
  36,514-character Consensus reply. There is no independent copy; 'No alpha subunit was expressed or added' and the
  Table I page 33316 cannot be checked. The Table I 'ND' does hold on a column-by-column reconstruction (11 values per
  column). (Unverifiable from disk.)
- U2-U7: not checkable from disk. Refusal and error answers (404, 400, 403s, PMC human checks, robots disallows,
  Consensus 'holds no text' for Gomez-Ambrosi) are not saved. Not saved either: the PubMed connector searches (13 and
  2) and the PubMed metadata replies; Tang's PubMed date of February 2027, behind bib year 2027 (Europe PMC and
  OpenAlex give 2026); the pass's model claim; the PubMed notice's wording. The study sheet's critique item 3 was
  checked only against local drafts. (Unverifiable from disk.)

### What stays owed, and why

- The version of record of PMID 40446589 (Mellina Andreu 2025): ScienceDirect refused the reader with HTTP 403, and
  the article is not in PMC or Europe PMC. It is open access, so the owner can open it
  (https://doi.org/10.1016/j.artmed.2025.103177); the grade read on the authors' arXiv manuscript is provisional until
  then.
- The full text of Steiner et al. 2006 (Cell Signal 18:62-68): closed by every open route the pass tried, so only the
  owner supplying it can say which alpha i/o subunits it tested. Steiner et al. 2005 (Biochem J, PMC1134799) is free
  in a browser but answered the reader with a check that the visitor is human.
- Nielsen 1996's Table I on the printed page (J Biol Chem 271:33316), since the "ND" was read from a table served with
  its cells misaligned.
- The Trinh 2016 full text held whole, and Table 1 of 17646318 on the typeset page: both publishers refused the reader
  with HTTP 403, so these need the owner's browser or library access.
- The supplements and most figures of the six queue sources, the case studies of Hu 2026 (read by the opening of each
  paragraph), version 1 of the preprint 10.64898/2026.04.29.721775 (not re-read), and the 49.2% and 35.1% of TxGNN's
  abstract (still unlocated).
- Bibliography entries for Steiner et al. 2005 (PMIDs 16186630 and 15537392), which the Steiner record addition cites:
  building an entry is research, for a Fable pass.
- A Fable recheck of the grades: every grade here is the passes' own and unreviewed, and the quote checks, which ran
  on another model, left the judging of them undone and name the points it should weigh (above).
- The owner's rulings: whether "constitutively active alphai/o subunits do not" counts as a stated negative for the
  class (9.97); the direction of 39322717 and of the preprint; whether the reports' attribution lines echo the PubMed
  connector's notice (M2 and M5); which 9.97 text, or a merge of the two.
- The preprint's recheck for a peer-reviewed version, due 4 November 2027.
- Not taken up by these passes: the figures and supplements of Yu et al. 2016 and Paull et al. 2013, the full text of
  Zhang et al. 2012 and the 24 October cyclase table's own rows.
