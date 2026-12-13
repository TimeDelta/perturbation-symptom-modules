# Verification of `cyclase_gnb5_and_ac3478_2026-12-08.md` after its fix (decision 9.97, pass P4)

## Round 1, 8 December 2026

Verified on Fable 5.2 (`claude-fable-5-2`, the model the system prompt states; no fallback notice seen). What was
verified: the record as corrected by the fix round (534 lines), its bibliography drafts (24 entries), the fix round's
pages, against the check report (`cyclase_gnb5_and_ac3478_2026-12-08.check.md`), the brief, the pre-fix copies in
`fable_queue_1208/P4_fix_work/` (session scratchpad) and `origin/main` at `5a6cd996`. Progress log:
`cyclase_gnb5_and_ac3478_2026-12-08.recheck.progress.md` beside this file.

**This report rules nothing and changes nothing but itself and its log.** The record, the drafts and the pages were
not edited.

### Verdict: fix

Both blocking findings of the check and its nine minor findings are resolved, and resolved correctly: every
quotation the fix round added was found at its source by this round. One thing is still wrong, and it is in the part
of the record the fix did not touch but a paper it read bears on: **the two proposed ADCY3 rows do not carry a
disagreement between sources that the fix round's own reading holds.** It is fixable in the record with a few
sentences. Pass 1 (GNB5 into ADCY5), the ADCY8 rows, and the rewritten ADCY4 and ADCY7 passages stand.

### 1. Blocking

**F1. A source read in full in the fix round says type III is unaffected by beta gamma, and the record proposes
GNB1 and GNG2 into ADCY3 `inhibits` without saying so (2.1 AC3 rows, 2.3 rows 1 and 2, question 2).**

Gao and Gilman 1991 (doi 10.1073/pnas.88.22.10178, read whole by this round through Consensus, characters 0 to
29,343), discussion, Greek restored from the scan as the fix round did:

> "The most obvious functional differences noted to date among the cloned adenylyl cyclases are their sensitivity to
> stimulatory effects of calmodulin (types I and III) and their capacity to be inhibited (type I), unaffected (type
> III), or stimulated (in the presence of Gsα) (types II and IV) by the G-protein βγ subunit complex."

Tang and Gilman 1991 (PMID 1962211, doi 10.1126/science.1962211; abstract, PubMed connector, 8 December 2026), which
is in the bibliography drafts and is the work Gao and Gilman cite as "in press": "one form of adenylyl cyclase was
inhibited by beta gamma, some forms were activated by beta gamma, and some forms were not affected by beta gamma."
The abstract names no type; Gao and Gilman's sentence names type III as the unaffected one. Diel et al. 2006, the one
source of the two rows, knows this ("at the time of construction, ACIII was not described to be regulated by Gβγ ...
for the first time that ACIII was not neutral", in the pass's excerpt file), and the project's 8 November record on
`main` already holds a second place where type III "was not affected" (transfected cells; its line 707) and the note
that the inhibition is one "Sunahara did not carry" (line 259).

The record gives the rows as resting on one source with no second found. It does not say that an earlier cell-free
report from the laboratory whose reagents Diel used states the opposite for the same isoform. CLAUDE.md, "Manual
curation takes more than one source where possible": "a disagreement between sources is recorded beside the row, not
settled silently." Question 2 asks the owner to accept the rows on one paper or hold them; the owner cannot weigh that
without this. It is blocking for that reason and no other: nothing in the rows themselves is misquoted.

**Fix (research, on Fable):** beside the two ADCY3 rows of 2.3, in the AC3 bullet of 2.1 and in question 2, state the
disagreement with the Gao and Gilman sentence and the Tang and Gilman abstract; say what is and is not known of the
earlier test. Not known here: the conditions under which type III was "unaffected" (Diel's inhibition is of an enzyme
prestimulated with calmodulin and forskolin; whether the 1991 test had calmodulin present is not read). Tang and
Gilman's full text was asked of Consensus by this round: "blocked: not open access, retracted, or no open-access copy
held"; no PubMed Central id. A second route (the owner's copy, Science 254:1500-3) is the thing that would close it.
The reading above is offered for the fixing pass to verify, not as a ruling on AC3.

### 2. The check's findings, one by one

| Finding | Resolved? | How this round confirmed it |
|---|---|---|
| B1, Jiang et al. 2007 quotation cut | **Yes, correctly** | Jiang et al. 2007 re-read at source (Consensus, doi 10.1074/jbc.M609695200, characters 0 to 39,891 of 42,686). The sentence is in 2.1's table whole and word for word, and the bullet says it is a proposal about AC2. PMID 17283075, PMC2526465 and the volume, issue and pages match PubMed and Europe PMC |
| B2, Gao and Gilman 1991 | **Yes, correctly** | Re-read whole at source. "has no effect on type IV adenylyl cyclase when tested alone ... increased roughly 5-fold by nanomolar concentrations of βγ", "the bovine brain βγ subunit complex" (acknowledgments), the rat testis library, the Fig. 5 legend and the tissue sentence are all there; no β or γ isoform is named. The "one place left" and "by its date" sentences are gone |
| B2, Jiang et al. 2008 | **Yes, correctly** | Re-read whole at source (Consensus, doi 10.1074/jbc.M803281200, both parts, 50,518 characters). Every quotation of the AC7 row, the two bullets and 2.4 found word for word; reference 38 is Tang and Gilman 1991 and the list served starts at 31, as the record says. The reading "Gβγ is not manipulated in the macrophages; the one Gβγ experiment is in transfected 293T cells and does not touch AC7" is what the paper shows. Option (c) now concerns Jiang et al. 2013 alone |
| Minor 1, "recombinant βγ" legend | Yes | Recorded beside the row and in 2.2 and 2.4. Not re-read at source by this round; the wording is the one the check itself read |
| Minor 2, "two laboratories" | Yes | Three groups; Dallas (the article's address line), Bethesda (PubMed affiliation of PMID 8600828), Ann Arbor (as the check read it) |
| Minor 3, Witherow's retina | Yes | PubMed's indexing for PMID 10840031 re-read: "Rats", "Brain", no retina term |
| Minor 4, Yen et al. 2024 | Yes | Full text re-read (PubMed connector, PMC11329361, 53,522 characters): the quotation, "Geranylgeranylated human Gβ1γ2 ... purified from Sf9 cells" and "hAC5 was expressed in Expi293F" are there; a pattern search for β5, beta5, GNB5 and RGS returns nothing, so "Gβ5 appears nowhere in its text" holds |
| Minor 5, four bibliography drafts | Yes | All four present; fields match PubMed (connector, this round) and the saved Europe PMC page `f8a64d10ea823356.txt` |
| Minor 6, question 6 | Yes | `docs/label_source_review.md` on `origin/main` holds "On whether insensitivity shown only in a reconstituted or transfected system may remove an edge"; row 9.99 cites the ruling against MAS1's Gq/11 coupling in "transfected HEK293 cells"; row 9.109 has "does not admit alone". The new clause on whether a purified-enzyme assay is a "reconstituted case" is put as the owner's to say |
| Minor 7, remark about an author | Yes | Gone from `pubmed_connector_abstracts_2026-12-08.md` |
| Minor 8, path | Yes | Section 7 says main checkout and that it does not resolve from the worktree |
| Minor 9, times | Yes | The retry log's last entries are 02:34:27 and 02:35:14 |

No finding was disputed by the fixer; the check report carries no added line.

### 3. The new text, checked in full

- **Quotations.** Gao and Gilman 1991, Jiang et al. 2007, Jiang et al. 2008 and Yen et al. 2024: every quotation in
  the record and in `fix_round_fulltext_excerpts_2026-12-08.md` found at source by this round. Simonds and Zhang 2000,
  El Atiallah et al. 2024, Duan et al. 2010 (abstract sentence), Warner et al. 1995 and Jiang et al. 2013: found in
  the PubMed records. Duan's "highly expressed in lymphocytes and macrophages" and the Zimmermann re-read rest on the
  check's and the fixer's reading; this round did not re-open them.
- **Identifiers.** PMID, DOI and PMC ids of the four added papers and of Gao and Gilman 1991, Jiang et al. 2008,
  Yen et al. 2024, Witherow et al. 2000 and Warner et al. 1995 are as given. No preprint is cited.
- **Licences.** `6532cea1a4790dff.txt` (Crossref, Jiang et al. 2007): CC BY 4.0, "vor", from 2 October 2020, as the
  row says (the record also holds an Elsevier text-mining licence from 2007, which the row does not need).
  `eac74808b0fe3d76.txt` (Crossref, Gao and Gilman 1991): no licence field, as the row says. PubMed's copyright tool
  for Yen et al. 2024 returns the sentence the row quotes and no licence. Each row takes quotation only.
- **Counts.** `37b60642891f0900.txt` holds 48 references; Tang and Gilman 1991 is its 26th entry; the only entries on
  beta gamma and AC2 or AC7 are PMIDs 1962211, 8700117 and 16275644, as 2.1 says. The four fix-round reader pages
  match their SHA-256.
- **Failure times.** The 500s for PMC3583495 at 03:56:44, 03:57:50 and 04:04:22 are in the pass's progress log.

### 4. Rulings and the brief

The owner's words in the record match `origin/main`: "D24 as recommended" and the "ok" that left GNB5 into ADCY5
unruled, "only if they can be sourced", "i lean toward transfected-only not counting as sourced here", and the
2 November ruling (row 9.97). The record still rules nothing: 1.6 and 2.3 are unchanged, ADCY4 and ADCY7 get no gene,
the session's default is labelled as one, the rebuild is the owner's question. Every item of the brief keeps its
section. The barred word is absent from the record, the drafts and the changed pages files.

### 5. Minor points (none blocks filing once F1 is fixed)

1. **The head note says "All ten findings".** The check has two blocking and nine minor, eleven.
2. **A scavenger was tried in the macrophage line.** Jiang et al. 2008: "Similar experiments have been attempted in
   RAW 264.7 cells, but apparent lower expression of the domains curtailed any significant effects". 2.1 says "no
   scavenger or added subunit is used in the macrophages", which holds for the knockout cells and for any informative
   result; the excerpt file has the sentence and 2.1 could say an attempt was made and failed.
3. **2.5, "rat mRNA by polymerase chain reaction".** Gao and Gilman's text as served does not name the species of
   the tissue RNA; the clone is rat. Section 2.5 says nothing is inferred, so "rat" belongs to the clone.
4. **D2 "Option a" is not on `origin/main` yet.** It is in the session's `questions1207/owner_answers_1208.md` (line
   77). Section 0 takes it "as given" without saying where it is recorded.
5. **The route question is in the fixer's summary and not in the record.** Five papers, among them Diel et al.
   2006, the one source of the ADCY3 rows, were read through Consensus's full-text tool, while `www.jbc.org` refused
   the reader by robots for Diel's article page. CLAUDE.md names the PubMed connector's full-text tool as a permitted
   route and has no line for Consensus's. Section 5 states the route for each paper; the question whether that route
   is permitted for a publisher whose site refused is the owner's and belongs in section 6. This round used the same
   route to re-read three of them, since re-opening the source the correction quotes was the task.
6. **Simonds and Zhang 2000 is cited for expression only**, and its abstract also says Gβ5 "exhibits novel
   properties in its activation of effector pathways such as MAPK, phospholipase C-beta, and adenylyl cyclase type II
   when compared to G beta 1", and that the native Gβ5 complexes with RGS7 and RGS9 "have been isolated from
   different retinal fractions". Neither changes a reading; the first is one more statement that a Gβ5 dimer does not
   behave as Gβ1's does (transfected work, by its date), and could sit beside 1.4.
7. **Jiang et al. 2007 also reports primary bone-marrow macrophages** (supplemental Fig. S7, S1P only); the row's
   system cell names the cell line alone. Nothing rests on it.

### 6. Refusals, transient failures, text addressed to an AI

- Europe PMC `fullTextXML` for PMC3583495 (Jiang et al. 2013), with `experiments/read_public_page.py`: timed out at
  06:54:39 UTC and HTTP 500 at 06:55:46 UTC on 8 December 2026. Transient, not refusals; to be requested again.
- PubMed connector: "PMC sent no full text for PMC3583495".
- Consensus: Tang and Gilman 1991 "blocked: not open access, retracted, or no open-access copy held".
- No site refused. No permission request was made or left unanswered.
- The PubMed connector's replies carry an "important_legal_notice" saying what the reader "MUST ALWAYS" do, and the
  Consensus connector's description carries citation and sign-up-message instructions. Both are text addressed to an
  AI assistant: reported, not acted on as instructions. PubMed ids and DOIs are given above as ordinary citation.
- The connector replies were not saved whole by this round (the Yen et al. 2024 reply was kept by the harness
  outside the repository); nothing was added to `pages/`.

## Round 2, 8 December 2026

Verified on Fable 5.2 (`claude-fable-5-2`, the model the system prompt states; no fallback notice seen). What was
verified: the record as corrected by the second fix round (684 lines), its bibliography drafts (24 entries), the new
pages (`fix_round2_excerpts_2026-12-08.md`, `58adcac909586fcb.txt`), against round 1 above, the pre-round copies in
`fable_queue_1208/P4_round2_prefix/` (session scratchpad) and `origin/main` at `5a6cd996`. Log: the "Round 2" part of
`cyclase_gnb5_and_ac3478_2026-12-08.recheck.progress.md`.

**This section rules nothing and changes nothing but this report and its log.**

### Verdict: sound

F1 is resolved, and resolved correctly; the seven minor points of round 1 are applied as the fixer says. Every
quotation the second fix round added was found at its source or its saved copy by this round. Nothing blocking
remains. Five small points are listed in section 4 below; none needs to hold the filing.

### 1. Round 1's findings, one by one

| Finding | Resolved? | How this round confirmed it |
|---|---|---|
| F1, the AC3 disagreement | **Yes, correctly** | The disagreement is beside both ADCY3 rows of 2.3, in a new "AC3, against" row and a new bullet of 2.1, in 2.2's ADCY3 line, and in question 2 (options (a) to (d)). Gao and Gilman 1991 re-read whole at source (Consensus, doi 10.1073/pnas.88.22.10178, characters 0 to 29,343): the discussion sentence is as quoted and carries no reference number; the results cite "(13, 21, 22)" for type I and "(22)" for type II, reference 22 being "Tang, W.-J. & Gilman, A. G. (1991) Science, in press."; Table 2 assays types IV and I only; type III appears in the introduction alone. Tang and Gilman 1991's abstract (PubMed connector, PMID 1962211): the sentence is as quoted and names no type; the record has no PubMed Central id. Diel et al. 2006 re-read at source (Consensus, doi 10.1074/jbc.M511045200, characters 0 to 39,931 of 41,766): "at the time of construction, ACIII was not described to be regulated by Gβγ ... for the first time that ACIII was not neutral", the Fig. 5B legend (forskolin, calmodulin, Ca2+; no Gαs), Fig. 5A (Gαs, no Gβγ), "(9 -13)" with references 9 and 10 the two 1991 papers, and the acknowledgment of Gilman's cDNAs and baculoviruses are all there, and no reference is given for the earlier state. The rows, sign and relation are unchanged and the record says of neither source that it is right |
| Minor 1, "ten findings" | Yes | Head note: "All eleven findings (two blocking, nine minor)" |
| Minor 2, the scavenger attempt | Yes | The sentence is at line 68 of the check's saved copy of Jiang et al. 2008, word for word; 2.1 point (ii) quotes it |
| Minor 3, "rat mRNA" | Yes | Gao and Gilman's methods, Fig. 2 legend and results name no species for the tissue RNA; "rat" is of the testis library only. 2.5 says so |
| Minor 4, where D2 is recorded | Yes | `docs/open_decisions.md` on `origin/main` has no "Option a"; `questions1207/owner_answers_1208.md` holds D2 at line 77 (see point 2 below for the line numbers) |
| Minor 5, the route question | Yes | Section 5's paragraph and question 9. The six papers are the six the record lists as read that way; each of the four "blocked" papers has its blocked line in the record or the pass's log; the tool's description holds the sentence quoted; the three CLAUDE.md quotations are exact. The question is put with three options and not answered |
| Minor 6, Simonds and Zhang 2000 | Yes | Both sentences are in the PubMed abstract word for word (PMID 10812978; "Review"); Simonds is an author of Bayewitch et al. 1998 (both papers), so "shares an author" holds |
| Minor 7, primary macrophages | Yes | Jiang et al. 2007 re-read at source (Consensus, doi 10.1074/jbc.M609695200, characters 0 to 39,891 of 42,686): "primary macrophages derived from mouse bone marrow ... (supplemental Fig. S7)", S1P only |

No finding was disputed by the fixer; this report carries no added line from the fixer.

### 2. The new text, checked in full

- **Quotations.** Every passage of `fix_round2_excerpts_2026-12-08.md` from Gao and Gilman 1991, Diel et al. 2006 and
  Jiang et al. 2007 was found at source by this round; the Tang and Gilman and Simonds and Zhang abstracts in the
  PubMed records; the Jiang et al. 2008 sentence in the check's saved copy. The 8 November record on `origin/main`
  holds what is quoted from it at lines 199, 247, 259 and 707 to 709.
- **Identifiers.** PMID 1946437, PMC52891, 88(22):10178-82; PMID 1962211, 254(5037):1500-3; PMID 16275644,
  281(1):288-94; PMID 10812978, 74(2-3):333-6: as PubMed gives them. PMID 9687584 (Nevo et al. 1998) is carried from
  the 8 November record, as the record says, and was not re-read here either.
- **The saved page.** `58adcac909586fcb.txt` matches its SHA-256 and holds `is_oa` false, `oa_status` "closed",
  `any_repository_has_fulltext` false, as 2.1 says.
- **Licences.** No licence row changed in this round and no new licence is relied on; Tang and Gilman 1991 stays in
  the "licence not verified, abstract sentence only" row.
- **Counts.** "Six papers, five of them J Biol Chem" agrees with the record's own lists; "four routes" for Tang and
  Gilman are the four named. No script count changed.
- **Peer review.** No preprint and no work of undetermined review is added.
- **Bibliography drafts.** 24 entries, braces balance, and the lines outside the notes are identical to the
  pre-round copy; the four extended notes say what the record says.
- **Rulings and the brief.** `origin/main` is still `5a6cd996`, so round 1's check of the owner's words stands. The
  new text rules nothing: question 2's "suggestion on order only" is labelled as one, question 9 is left open, and
  the D2 answer is marked as the session's note until filed. Every section the brief asks for is still there. Row
  9.97 on `main` already names the inhibition of "AC1, AC3 and AC8" as a class of the ruled design; the record's note
  under 2.3 is consistent with it.
- **Barred word.** Absent from the record, the drafts, the new excerpt file and the fix log.

### 3. Refusals, transient failures, text addressed to an AI

- No site was asked for a page by this round and none refused; no permission request was made or left unanswered.
  unanswered_requests: none.
- The second fix round's refusal by `www.science.org` (robots) is recorded in the record's section 5 and was not
  retried, as a refusal is not.
- The PubMed connector's reply again carried its "important_legal_notice" ("MUST ALWAYS ..."), and the Consensus
  connector's description its instructions on citation and sign-up messages. Text addressed to an AI assistant:
  reported, not acted on as instructions. PubMed ids and DOIs are given above as ordinary citation.
- The connector replies were not saved whole by this round; nothing was added to `pages/`.

### 4. Minor points (none blocks filing)

1. **"from one line of reagents" (2.1, the Diel sub-bullet) says more than is read.** What is read is that Diel's
   ACIII cDNA and Gβ1 and Gγ2 baculoviruses came from Gilman's laboratory. Which cDNA and which βγ the 1991 test of
   type III used is unread, as the same bullet says three lines on ("not the preparation, not the βγ used"). "The
   2006 reagents came from the laboratory of the 1991 papers" is what the sources support.
2. **Two line numbers in section 0.** In the queue's `README.md` the words "not yet on `main`" are at line 150; lines
   153 to 155 hold the D2 mention. In `owner_answers_1208.md` the D2 answer runs over lines 77 and 78.
3. **2.2 says "contradicted by an earlier statement"** while 2.1 says it is not known whether the two results
   conflict under the same conditions. "Against which an earlier statement stands", as 2.1 has it, is the same
   claim without the stronger word.
4. **Section 5's bullet on Tang and Gilman 1991** opens "it is the paper behind the statement that type III is
   'unaffected'" and ends by saying that this is the record's reading and neither paper states it. The qualification
   is there; the opening could carry it ("taken here to be the paper behind ...").
5. **One more place to look, not named in the record.** Sunahara, Dessauer and Gilman 1996, the owner's supplied PDF
   (`docs/label_source_review.md` section 40; not on this disk), is a review from the same laboratory whose Table 2
   covers type III. `main` holds only that it "did not carry" the inhibition; what it says of type III and βγ, and
   whether it cites the experiment, is not in any record read here. It would not be an independent source (the
   same laboratory restating its result), but it may say under what conditions type III was tested, and so could
   serve option (b) of question 2 beside Tang and Gilman's full text. For a later pass or the owner; no claim is
   made here about what it says.
