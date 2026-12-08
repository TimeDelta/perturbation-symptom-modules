# Recheck of `golgi_calcium_pair_2026-12-08.md` after its fix

## Round 1, 8 December 2026

Checker: a separate pass on Fable 5.2 (`claude-fable-5-2`, the model the system prompt states; no fallback during
the work). Checked: the corrected record, its bibliography drafts, its saved pages, the earlier check report, the
fix pass's log and edit files, and the first version of the record (scratch
`fable_queue_1208/P6_check_work/record_before_fix.md`). Progress log of this recheck:
`golgi_calcium_pair_2026-12-08.recheck.progress.md` beside this file. Pages this recheck saved are in scratch
`fable_queue_1208/P6_recheck_pages/`. Nothing but this report and that log was written; the record was not edited.

**Verdict: fix.** Every finding of the earlier check (B1, M1 to M11) is resolved, and resolved correctly against its
source; M12 is stated as a limit, as the fix says. Every quotation, identifier and count the fix added was found
where the record says it is. One blocking finding remains, and it is not about a source: the record states a ruling
of the owner that `origin/main` does not hold, without the owner's words (R1). It needs one sentence in three
places. The rest are minor.

According to PubMed and Europe PMC records read on 8 December 2026; DOIs are given beside each paper named.

### 1. Blocking

**R1. The record says the three shared steps "were ruled on 8 December 2026" and `origin/main` says they are not
ruled.** Record lines 19-20 ("The three shared steps (MAR20212, MAR20214, MAR20215) were ruled on 8 December 2026
and are P2's") and section 12 ("The three merged steps (the owner, 8 December 2026; P2's)"). On `origin/main` at
`5a6cd996` (fetched for this recheck; committed 2026-12-08T04:07:33Z):

- row 9.151 of `docs/open_decisions.md` reads "The record's other step (3) items are not ruled: the five
  calcium-store reactions MAR20212 to MAR20216";
- neither "I meant have one node based on the two sources obviously" nor "idk what to do about the golgi pair"
  occurs anywhere in the file.

The owner's words of 8 December are only in the session's scratch notes (`questions1207/owner_answers_1208.md`, D3:
"I don't mean have two nodes in the graph. I meant have one node based on the two sources obviously."), and "one
merged reaction node per shared step" is that file's own "Recorded as", which is the session's reading. The brief
says so in its box ("recorded in scratch ...; not on `main` yet"); the record dropped that. So a record filed as it
stands would tell a reader of the repository that a ruling exists which the decision log contradicts, in a
paraphrase and without the words. Nothing in the record's reading of the Golgi pair depends on it.

What the fix needs, in lines 19-20, in section 12 and wherever "the merged SPCA node" is called ruled: the owner's
words in quotation marks with the date; that they are in the session's notes and not yet in
`docs/open_decisions.md` on `main` at `5a6cd996`, where 9.151 still lists the five reactions as not ruled; and that
"one merged node per step, curated by P2" is the session's reading of those words until the row is recorded. The
same holds for the 7 December words on the Golgi pair if the record comes to quote them.

### 2. The earlier check's findings, one by one

| finding | resolved? | what this recheck opened |
|---|---|---|
| B1, Zatti et al. 2006 not named | **Yes.** Section 4.8 and the mentions in 2, 4.5, 5, 6, 8, 9, 10 and 11 are there; section 5's "no" is stated with the paper unread; Q4 carries the address | Saved Europe PMC record `fbc080c1e78e56f9.txt`: both abstract sentences, the MeSH terms named ("Neurons", "Golgi Apparatus", "Hela Cells", "Rats", "Mice"), "isOpenAccess": "N", licence null. Saved OpenAlex record `2dfab9c0b7c703aa.txt`: "oa_status": "closed", "any_repository_has_fulltext": false, the HAL record `hal-04441414` and two `http://hdl.handle.net/` addresses (Florence, Padua). Saved `ae83611a89df4ac6.html`: a redirect stub only. Consensus full-text tool by DOI, asked again: "blocked: not open access, retracted, or no open-access copy held", the words section 2 quotes. Brunello et al. 2009 read in full twice (section 3 below) |
| M1, Vanoevelen 2004 not HeLa alone | Yes | PubMed record 14706285: "cells of different origin (HeLa, keratinocytes, 16HBE14o-, COS-1, A7r5)". The three title quotations of 3.3 are exact |
| M2, ATP2A2 an unmarked inference | Yes: marked in section 5's table and in Q2; Li 2013's keratinocyte sentence in 4.5 | Li 2013 and Wong 2013 through Consensus: both SERCA2b sentences and "indistinguishable from those of the ER" present |
| M3, M4, Lissandron numbers and the caffeine quotation | Yes | Saved `3fe4c1cbd38355d2.html`: 0.21 +/- 0.03 and 0.42 +/- 0.07 per second; 1.07 +/- 0.23; plateau "42 +/- 2.8 and 19 +/- 3.7"; "(~65% of the [Ca2+]g reduction obtained by ionomycin and EGTA addition; Fig.4A)" |
| M5, HL1 and the 130 uM | Yes | Wong 2013 in full (Consensus, 48,119 characters): "a stable cardiac cell line, HL1", "in a cardiomyocyte cell line", no species or chamber in the main text; the trans-Golgi is cited to Lissandron 2010 without a number; 425 uM "(unpublished data)" |
| M6, "approached that of the ER" in the wrong column | Yes | Wong 2013: "upon treatment with BFA to allow the back diffusion of the probe to a more cis-Golgi compartment, the response to IP3 generation increased and approached that of the ER" |
| M7, the Pizzo year | Yes | Li 2013 (Consensus, first 39,505 of 87,372 characters): "In 2010, Pizzo et al. [78] raised that ..." |
| M8, titles and "6 of them" | Yes, with one slip (m1 below) | Saved `9204f588636f4f48.txt`: hit count 43, 43 rows, the four PMIDs read beyond the title and the five title-only PMIDs all among them; the five titles as 4.7 words them |
| M9, missing identifiers | Yes | PubMed records 12804581, 15488597, 16122795, 14706285, 10209024, 11014862: every journal, volume, issue, page, PMID and DOI the fix added agrees, PMC2133108 for Lin 1999 included; both Lin quotations and the Surroca and Wolff quotation present |
| M10, no address beside unverified licences | Yes: the table under section 8; ten DOI addresses, each the paper's own | DOIs compared with the PubMed and Europe PMC records |
| M11, the HTTP 500 as a closed route | Yes: carried as a retry owed in 2, 9 and Q4; the "all nine" sentence made exact. See m2 below for what a control request now shows | The fix log's two requests (03:58:31Z, 04:00:22Z); this recheck's own (06:54:36Z, HTTP 500) |
| M12, no saved copy of three full texts | Stated, not resolved, as the fix says. Now resolvable for one of the four (m3 below) | |

The fixer disputed no finding, so there is nothing to judge under the check report.

### 3. The text added or changed by the fix, checked in full

The diff against the first version has 33 hunks, all in the places section 13 lists. Each was read.

- **Brunello et al. 2009** ([doi 10.1111/j.1582-4934.2009.00755.x](https://doi.org/10.1111/j.1582-4934.2009.00755.x),
  PMID 19382908, PMC4516491). Read in full through Consensus (55,856 characters, two parts) and again first-hand:
  Europe PMC's REST `fullTextXML` for PMC4516491 answered HTTP 200 at 06:55:19Z (109,710 bytes; saved scratch
  `P6_recheck_pages/eaa5ed463fe02fbf.txt`, SHA-256
  `eaa5ed463fe02fbf9da39c103dc21c1c7619d88f4c610a6248c1d3750ecee775`). In both: "For those experiments, we used
  primarily HeLa cells"; "reduce the ER Ca2+ content in different model cells, including fibroblasts from FAD
  patients and rat primary neurons"; reference 18 is Zatti et al. 2006, Cell Calcium 39:539-50, PMID 16620965. In
  the XML the word "Golgi" occurs twice only, in the quoted sentence and in reference 18's title, so "no Golgi probe
  and no neuron" for its own experiments holds (ER-targeted and cytosolic aequorin in HeLa, SH-SY5Y, wild-type and
  double-knockout MEFs). The XML's `<permissions>` holds only the copyright statement section 8 quotes, and no
  licence element; the PubMed copyright tool returns the same statement, source "pmc".
- **Zatti et al. 2006** ([doi 10.1016/j.ceca.2006.03.002](https://doi.org/10.1016/j.ceca.2006.03.002), PMID
  16620965): section 2 above. Section 4.8's statement of what the abstract does and does not say is exact.
- **Wong et al. 2013** ([doi 10.1093/jmcb/mjt024](https://doi.org/10.1093/jmcb/mjt024)): every quotation of 4.2, 4.8
  (b), section 5's table and section 7 found, the citation list "(Missiaen et al., 2001, 2004; Callewaert et al.,
  2003; Vanoevelen et al., 2004, 2005; Zatti et al., 2006)" included.
- **Li et al. 2013** ([doi 10.1159/000350471](https://doi.org/10.1159/000350471)): the reference-100 sentence, the
  two SERCA2b sentences, "In 2010, Pizzo et al. [78]", "the medial-Golgi with SERCA and SPCA1 but not with IP3Rs",
  and the 50-85%, about 70%, 50% and 67% figures found.
- **Rodriguez-Garcia et al. 2014** ([doi 10.1073/pnas.1316539111](https://doi.org/10.1073/pnas.1316539111), PMID
  24501126), which the fix repeated from the check without re-reading: read in full through Consensus (38,444
  characters). "Expression analysis of goGAP1 fluorescence in a stably expressing HeLa cell line showed ..." is
  there, so the record's quoted words are exact; the neurons (dorsal root ganglion, hippocampal, motor) carry the
  reticulum probe only. The check's reading stands.
- **The Leuven papers, Lin 1999, Surroca and Wolff 2000**
  ([10.1016/s0006-291x(03)00977-x](https://doi.org/10.1016/s0006-291x(03)00977-x),
  [10.1016/j.ceca.2004.04.007](https://doi.org/10.1016/j.ceca.2004.04.007),
  [10.1016/j.ceca.2005.07.003](https://doi.org/10.1016/j.ceca.2005.07.003),
  [10.1016/j.ceca.2003.08.003](https://doi.org/10.1016/j.ceca.2003.08.003),
  [10.1083/jcb.145.2.279](https://doi.org/10.1083/jcb.145.2.279),
  [10.1007/s002320010008](https://doi.org/10.1007/s002320010008)): the row for M9 above.
- **Bibliography drafts.** Eleven entries. `zatti2006presenilin` and `brunello2009presenilin` agree field by field
  with PubMed and with the saved Europe PMC records (twelve and six authors, Cell Calcium 39(6):539-550, J Cell Mol
  Med 13(9B):3358-3369, PMC4516491); the quotations in their notes and in the amended `li2013golgi` note are in the
  sources. None of the eleven is in `docs/references.bib` on `origin/main`. All eleven are journal articles, so the
  preprint rule does not arise.
- **Saved pages.** All 18 files in the pages folder match the SHA-256 in their `.json`.
- **Licences.** The two rows the fix added (Zatti 2006, Brunello 2009) are as the records and the copyright tool
  give them, and both are named unverified. No licence is relied on for anything entering the repository.
- **The barred word** does not occur in the record or the drafts.

### 4. Minor findings

- **m1. Section 4.7, Pavlikova et al. 2009.** The new sentence says its abstract does "not say where either pump
  sits". The abstract (PubMed record 19288187, [doi 10.1007/s10571-009-9374-6](https://doi.org/10.1007/s10571-009-9374-6))
  reads "The Golgi apparatus, which is a part of secretory pathways (SP), represents the Ca(2+) store and regulates
  secretion of proteins ... by secretory Ca(2+)ATPases (SPCA1)", which does put SPCA1 at the Golgi. The sentence is
  hedged "as quoted here" though no quotation of Pavlikova is given. Nothing rests on it.
- **m2. The Europe PMC HTTP 500 looks specific to the article, not a busy service.** Asked a sixth time at
  06:54:36Z, `.../rest/PMC1170857/fullTextXML` answered 500. The same endpoint answered 200 for PMC4516491 forty
  seconds later and 500 for PMC3932923 after that. In the saved Europe PMC records the two ids the record names as
  answering 500 (PMC1170857, PMC2889052) have "isOpenAccess": "N" and PMC4516491 has "Y". So the service was up,
  and the pattern fits an endpoint that serves only the open-access subset; the service's documentation was not
  read here. Under the 6 December ruling a 500 is still not a refusal, and the record's "retry owed" is the right
  status; but section 9 and Q4 should add this observation, so that the owner is not left expecting a later retry
  to answer. Whether to go on retrying is the owner's.
- **m3. M12 can be closed for Brunello 2009.** The first-hand XML exists (section 3). Section 2's row ("not tried
  further") and section 11's "None of the four renderings is saved" can name it. The article's terms are
  unverified, so whether the copy goes in the pages folder or only its address and hash are recorded is for the
  session. Sepulveda 2009 (PMC6666140) has "isOpenAccess": "N", so the same route is unlikely to serve it.
- **m4. Section 2, Brunello row: "the whole paper with its reference list".** Consensus's rendering of the list
  starts inside reference 6; references 1 to 5 are absent. Reference 18, the one used, is there.
- **m5. Section 4.8 (a) could carry Brunello's second mention of neurons**, which supports the record's reading:
  "PS1-A246E was effective in HeLa cells and wt MEFs but not in SH-SY5Y cells and primary rat neurons (this work
  and [18])", said of reticulum Ca2+ depletion.
- **m6. Times of the first two 500s.** Sections 2 and 9 give "02:39 twice" for PMC1170857; the pass's log puts the
  first at 02:37 (with PMC2889052) and gives no time for the second.
- **m7. Section 4.2, "the paper gives neither its species nor its chamber of origin".** True of the main text; the
  supplement was not read, as the record says two lines above.
- **m8. Journal names in the drafts are abbreviated** ("Proc. Natl. Acad. Sci. U.S.A.", "J. Cell. Mol. Med.").
  `docs/references.bib` on `origin/main` gives full titles in all but 62 of 1,348 entries, and the entries of
  commit `8ad304c` do. A matter for filing; it applies to all eleven.

### 5. Rulings, scope and the brief

- Apart from R1, the record rules nothing. It chooses none of (i), (ii), (iii); Q1 to Q4 are questions with
  options; Q2 now says its options (b) and (c) rest on the record's own inference.
- Decision 9.75's reason is quoted as it stands at `mechanistic_pathway_learning/graph/reactome_import.py` line
  189, and `ORGANELLE_CALCIUM_STORES` holds r, m, i and l only. Both sentences quoted from the 4 December record
  are at its lines 141-143 and 152-153, and that record is on `origin/main`.
- Everything the brief asks to be returned is still present after the fix: sources with cell type, species,
  sub-compartment, genes and step (sections 3 and 4); the yes-or-no answer with quotations (5); what the read
  supplies toward each outcome, the 9.75 test included (6); whether one Golgi node can carry the physiology and
  what the read implies for the SPCA node (7); licences (8); searches, refusals and gaps (9); the drafts (11).
- Two of the brief's three named papers are still read as abstracts only, which the record states with the routes.

### 6. Text addressed to an AI assistant

The PubMed connector's notice requiring attribution to PubMed with DOI links, and the Consensus connector's
citation instructions. They are the connectors' terms; attribution is given above and nothing else was acted on.
No article text carried such a message.

### 7. Requests

No permission request was made, so none went unanswered. Transient answers, not refusals: Europe PMC REST
`fullTextXML` for PMC1170857 (HTTP 500 at 06:54:36Z) and for PMC3932923 (HTTP 500 at 06:56:05Z). No refusal by a
robots rule or a human check was met in this recheck.

## Round 2, 8 December 2026

Checker: a separate pass on Fable 5.2 (`claude-fable-5-2`, the model the system prompt states; no fallback during
the work). Checked: the record as corrected a second time, its bibliography drafts, the second fix pass's log
(`golgi_calcium_pair_2026-12-08.fix.progress.md`), the copy before that fix (scratch
`fable_queue_1208/P6_round2_prefix/`), the first-hand XML in scratch, the session's notes, and `origin/main`.
Progress log: the "Round 2" part of `golgi_calcium_pair_2026-12-08.recheck.progress.md`. Nothing but this section
and that log was written; the record and the drafts were not edited.

**Verdict: sound.** R1 is resolved, and resolved correctly. All eight minor findings are resolved as the fixer
reports. Every passage the second fix added or changed was read against its source or saved copy and holds. The
record rules nothing. Four minor points are listed in section 4 below; none needs the record changed before filing.

According to PubMed records read on 8 December 2026; DOIs are given beside each paper named.

### 1. Round 1's findings, one by one

| finding | resolved? | what this round opened |
|---|---|---|
| R1 (blocking), "were ruled on 8 December 2026" | **Yes**, at the head (lines 29-38), in section 6 (i), in section 7 and in section 12. The owner's sentence is quoted with its date; the record says it is in the session's notes and not on `main`; "one merged reaction node per shared step" is marked as the session's reading | `origin/main` fetched again: still `5a6cd9966d91f3fb202720da7bab503c4a5a81ef` (2026-12-08T04:07:33Z). `docs/open_decisions.md` there has no match for "I meant have one node" or "idk what to do about the golgi"; row 9.151 reads "The record's other step (3) items are not ruled: the five calcium-store reactions MAR20212 to MAR20216 and the GitHub pages the pass could not read." Scratch `questions1207/owner_answers_1208.md`, D3 (lines 32-39): "I don't mean have two nodes in the graph. I meant have one node based on the two sources obviously." then "Recorded as: **one merged reaction node per shared step**", and for the pair "(\"idk what to do about the golgi pair\")". The brief's line 10 dates the latter 7 December. All as the record now has them |
| m1, Pavlikova 2009 | Yes | PubMed record 19288187 ([doi 10.1007/s10571-009-9374-6](https://doi.org/10.1007/s10571-009-9374-6)): both sentences quoted in 4.7 are in the abstract word for word, and no SERCA is named |
| m2, the HTTP 500 looks specific to the article | Yes, in sections 2, 9 and Q4; stated as an inference, the retry kept as owed, the choice left to the owner | Saved Europe PMC records: "isOpenAccess" is "N" for PMC1170857, PMC2889052 and PMC6666140 and "Y" for PMC4516491. The fixer's control request has its `.json` (07:14:39Z, HTTP 200). `https://europepmc.org/RestfulWebService` asked again with the reader at 07:26:28Z: closed by robots, respected |
| m3, a first-hand copy of Brunello 2009 | Yes, in sections 2, 4.8, 8 and 11 | Both scratch copies: 109,710 bytes, SHA-256 `eaa5ed463fe02fbf9da39c103dc21c1c7619d88f4c610a6248c1d3750ecee775` recomputed; the three quoted sentences present word for word; `<permissions>` holds the copyright statement only |
| m4, the reference list | Yes | The XML holds 46 `<ref>` elements; reference 18 is Zatti et al. 2006 (PMID 16620965). The Consensus side (list starting at the tail of reference 6) rests on round 1's and the fixer's readings, which agree; not opened again |
| m5, the second mention of neurons | Yes | The XML: "For example, PS1-A246E was effective in HeLa cells and wt MEFs but not in SH-SY5Y cells and primary rat neurons (this work and [18])", in a paragraph on "ER Ca2+ depletion" |
| m6, the first two 500 times | Yes | First pass's log, line 15 ("HTTP 500 both, 02:37 UTC") and line 34 ("HTTP 500 twice", no time); check report, line 88 (03:38); first fix (03:58:31Z, 04:00:22Z). Seven is the right count |
| m7, HL1 | Yes: "the main text gives neither ..., and the supplement was not read" | Wording only; round 1 read Wong 2013 ([doi 10.1093/jmcb/mjt024](https://doi.org/10.1093/jmcb/mjt024)) in full. PubMed record 23918284 agrees with the draft's fields |
| m8, journal names | Yes, all eight | PubMed full titles for PMIDs 15590060, 23918284, 19382908, 23796968 ([10.1016/j.bbamcr.2004.08.018](https://doi.org/10.1016/j.bbamcr.2004.08.018), [10.1111/j.1582-4934.2009.00755.x](https://doi.org/10.1111/j.1582-4934.2009.00755.x), [10.1159/000350471](https://doi.org/10.1159/000350471)); `docs/references.bib` on `origin/main` (section 4, n1) |

The fixer disputed no finding.

### 2. The text added or changed by the second fix

The diff against `P6_round2_prefix/` has 21 hunks in the record and 11 in the drafts, all in the places the new
subsection of section 13 lists. Each was read.

- **Quotations.** The owner's two sentences, row 9.151, Pavlikova's two sentences and Brunello's third sentence are
  exact (sources in the table above).
- **Identifiers and counts.** PMC4516491, PMC1170857, PMC2889052, PMC6666140, PMC3932923, PMID 16620965, the commit
  hash and time, 109,710 bytes, the SHA-256, 46 references, "Golgi" twice, seven 500 answers: all as the sources
  have them. The draft header's "35 existing entries" (The Journal of Neuroscience) and "the one existing entry"
  (Neurosignals) are the counts on `origin/main`.
- **Licences.** The one licence statement changed (Brunello 2009, section 8) adds the XML's `<permissions>` element,
  which holds what the record says; the terms stay named unverified, with the address.
- **Peer review.** No source was added; all eleven drafted entries are journal articles.
- **Saved pages.** All 18 match their SHA-256, and the folder is identical to the copy before the fix.
- **The barred word** occurs in none of the record, the drafts and the fix log.

### 3. Rulings, scope and the brief

- The record rules nothing. No sentence now says the three shared steps are ruled; "merged" is tied to the
  session's reading wherever it appears (lines 33-35, 423-424, 463-464, 685-691). Options (i), (ii), (iii) and Q1 to
  Q4 remain questions; Q4's new text puts the retry choice to the owner.
- The brief's own box says the three steps "are now ruled"; the record is more careful than its brief here, and
  correctly so, because `main` does not hold the words.
- Sections 1 to 11 still answer everything the brief asks; the second fix removed nothing.

### 4. Minor points

- **n1. The drafts' header says the full titles are "in the form docs/references.bib on origin/main already uses for
  the same journal".** `main` has no entry for Journal of Molecular Cell Biology or Journal of Cellular and Molecular
  Medicine, and holds both forms for three others ("EMBO J" twice beside "The EMBO Journal" once; "Biochem J" twice
  beside "The Biochemical Journal" four times; one lower-case "Biochimica et biophysica acta"). The titles written
  are right; only the header's sentence is wider than the file. For filing.
- **n2. One more unanswered request for Pinton 1998.** The reader asked
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1170857/fullTextXML` at 07:26:29Z and the request timed out
  (transient, not a refusal). The record's count of seven HTTP 500 answers is unchanged by it, and the retry stays
  owed as the record says.
- **n3. Two of the fixer's request times rest on its log alone.** The time-out at 07:13:33Z and the 500 at 07:15:38Z
  have no saved `.json` (the reader saves none for a failed read); the 200 between them does.
- **n4. Section 13's first-round table still reads "the five times asked"** in its M11 row. It is the history of
  that round and is under a dated heading; the current count is in sections 2 and 9.

### 5. Text addressed to an AI assistant

Only the PubMed connector's notice requiring attribution with DOI links; attribution is given above and nothing
else was acted on.

### 6. Requests

No permission request was made, so none went unanswered. Refusal, respected: `https://europepmc.org/RestfulWebService`
(robots, 07:26:28Z). Transient, not a refusal: Europe PMC REST `fullTextXML` for PMC1170857 (time-out, 07:26:29Z).
