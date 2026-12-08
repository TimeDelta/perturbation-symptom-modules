# Recheck of the record ph_optimum_compartment_tracking_2026-12-07 after its corrections

## Round 1, 8 December 2026

Model: Fable 5.2 (`claude-fable-5-2`), as the system prompt states, throughout. This pass read; it edited neither the
record, its `.bib`, the check, nor anything in the repository. Its log is
`ph_optimum_compartment_tracking_2026-12-07.recheck.progress.md` beside this file; its scripts (`q.py`, `q2.py`,
`bib.py`, `bibq.py`) and the copy of row 9.135 it read are in the session's scratch directory under
`fable_queue_1208/S5-A_recheck1_work/`. Article records are according to PubMed (the PubMed connector); DOIs:
Lu, Minard and McAlister-Henn 2008 [doi:10.1016/j.abb.2008.01.025](https://doi.org/10.1016/j.abb.2008.01.025);
Talley and Alexov 2010 [doi:10.1002/prot.22786](https://doi.org/10.1002/prot.22786); García-Moreno 2009
[doi:10.1186/jbiol199](https://doi.org/10.1186/jbiol199); Jenkins, Canals and Hannun 2009
[doi:10.1016/j.cellsig.2009.01.026](https://doi.org/10.1016/j.cellsig.2009.01.026); Lowe and Clarke 2022
[doi:10.1016/j.jbc.2022.102290](https://doi.org/10.1016/j.jbc.2022.102290); Ross, Ely and Archer 1951 is PMID
14907648, for which PubMed gives no DOI.

### Verdict

**Fix.** One finding is blocking and is mended by one dated sentence in two places (R1): the record says its `.bib` is
unchanged and that ten of its entries differ in form from the isozymes draft's, and neither is true of the files on
disk since 07:16 UTC. Everything else the corrections claim was re-opened and holds; five small points follow (R2 to
R6). No ruling of the owner is misquoted, the record rules nothing, and no finding of the record changes.

### 1. The nine findings of the check, each re-opened

| | Resolved? | What this pass re-opened |
|---|---|---|
| F1 | Yes | `git fetch`; `origin/main` is still `5a6cd996`. Row 9.135 there read whole (5,173 bytes, byte-identical to the copy the fixing pass saved). Every fragment of the row and every sentence of the owner quoted in the Status addition, the notes on questions 1 to 6 and sections 0.1, 0.2 and 6 was searched in the row by a script written for this pass: all are word for word, the five bold passages complete, the Human-GEM clause included. The owner's sentence "i don't like the idea ..." has 0, 0, 1, 1 matches at `f79c98c4`, `6c70cdfa^`, `6c70cdfa`, `65da9464`; "sourced localization is fine" 0, 0, 0, 1; both commits are ancestors of `origin/main` (7 December 2026, 15:48:38 and 16:07:47 UTC). The report's quotation is the second sentence of the owner's, as section 0.1 now says. No other row of `docs/open_decisions.md` on `origin/main` speaks of a pH optimum (rows 9.68 and 9.90 use "optimum" for other things), so questions 4 to 6 are in no row, as marked. |
| F2 | Yes | Section 4.1: PRMT7 8.4 (text) to 8.5 (abstract), glucokinase 8.5 to 8.7, against 7.2, so "1.2 to 1.5 units above 7.2" is right; two enzymes, and the glucokinase bullet says its compartment is not stated. |
| F3 | Yes | According to PubMed (connector, read by this pass): PMID 14907648 has no abstract; MeSH terms "Alkaline Phosphatase" and "Phosphoric Monoester Hydrolases" only, plus one keyword "PHOSPHATASES"; no species or tissue term. |
| F4 | Yes | The tallies in section 9 item 5 agree with the two logs request by request (PMC2295207: two timeouts, HTTP 500 twice, 503 once; PMC2911520: HTTP 500 three times, one timeout, 503 once). Requested again by this pass: the connector answers "PMC sent no full text for PMC2295207" and its abstract holds the two sentences of section 5.4 word for word; Europe PMC's `fullTextXML` answered HTTP 503 (PMC2295207) and 500 (PMC2911520) at 07:42 UTC, then timed out for PMC2295207 at 07:44 UTC and answered HTTP 500 for PMC2911520 at 07:45 UTC. Transient, still to be requested again. The saved file `pages_verify_A/PMC2295207_connector_fulltext.txt` is 0 bytes, which agrees. |
| F5 | Yes | `pages_verify_A/fig/persi_fig1_lower.png` looked at by this pass: panel b prints "y = 0.777x + 1.648" and "r = 0.759 (P = 1.48e-183)"; the dark boxes of panel c agree with the table of section 2.3 at the precision a look allows. Still a reading of a figure. |
| F6 | Yes, with R2 and R3 | The four open-licence sentences are word for word in the saved Europe PMC XML named, and each file's `.json` gives the article's address (PMC2770037, PMC6068141, PMC9454093, PMC9418908). PMC2804283's XML: `<permissions>` holds "Copyright ©2009 BioMed Central Ltd" and there is no `<license` element. Crossref's saved record for 10.1002/prot.22786 holds one licence entry, "content-version":"vor", with the Wiley terms address (its slashes escaped in the JSON), start 2010-06-01. The saved PMC page of PMC3488588 reads "Author manuscript; available in PMC: 2012 Nov 4.", links "PMC Copyright notice", holds no licence or Creative Commons wording, and holds both quotations of section 5.1 word for word (the page prints Km and Vmax with subscripts). PubMed's copyright tool, called by this pass, gives what item 10 says for PMIDs 20589630, 20017887, 19385042, 18275837 and 35868559. `talley2010ph` as "not an open licence" on Crossref's record, terms page not read, is a fair statement of what was read. |
| F7 | **No longer true of the files: R1** | Counts re-run by this pass's script: 30 entries; 10 keys shared with the isozymes draft, 7 with the predictors draft, 12 in the union; `luzia2022ph` shared with the identifiability draft (the `note` differs); `simcikova2019identification` shared with the curation draft (author typing and `note` differ). The counts stand. The statements about form and about the `.bib` being unchanged do not. |
| F8 | Yes | `f79c98c4`: rulings draft line 1835; encoder comment at lines 313 to 324, the 71 rows at 317. `5a6cd996`: line 1839; the comment begins at 409, the 71 rows at 413, and it now reads "Still not built (decision 9.135 ...)" with the rulings of 6 and 7 December. `git grep "15 of 31"` at `5a6cd996`: the rulings draft and row 9.135 only. |
| F9 | Yes | `ph_optimum_1207/pages/` holds `talley_alexov_2010_PMC2911520_quotes.txt` and no full text of that paper; no connector full text of it is in `pages_verify_A/`. |

No finding was disputed by the fixing pass, so nothing was judged on that ground.

### 2. Findings of this round

**R1 (blocking; a dated sentence mends it). The record's statements about its own `.bib` are out of date.**
The record was corrected at 07:02 UTC. At 07:16:37 UTC `ph_optimum_compartment_tracking_2026-12-07.bib` was rewritten,
in the same second as `ph_optimum_isozymes_and_brenda_2026-12-07.bib`, by the pass that applied the isozymes record's
corrections (that record's section 7.2 and the new comment at the head of this `.bib` say so). Compared with the copy
in `fable_queue_1208/S5-A_round2_prefix/` (31,926 bytes; now 45,333):

- ten entries changed (`butor1995colocalization`, `chan2009evidence`, `gado2025machine`, `jenkins2009roles`,
  `loell2018marginal`, `schissel1998secretory`, `talley2010ph`, `yoon2021selective`, `yoon2022cathepsin`,
  `zaretckii2024approaching`): journal names capitalised, braces in titles, full stops after initials, merged notes,
  and Butor's `volume = {108 ( Pt 6)}` split into `volume = {108}` and `number = {Pt 6}`;
- those ten are now identical in every field to the isozymes draft's, and the five of them the predictors draft holds
  are identical there too; `golyshina2006ph` and `qiu2026response` differ from the predictors draft in `note` only.

So these sentences of the record no longer describe the files it is filed with:

- section 10, row F7: "ten keys shared with the isozymes draft, all ten different in form" and "The `.bib` beside this
  record is not changed";
- section 10, row F7, and the Status addition read together imply the merge to one entry per key is still to do; for
  ten keys it has been done in the drafts, in the form of commit `8ad304c`, which is not the form the check's F7
  proposed (the form of this draft and the predictors draft).

What this pass checked of the rewritten entries: the facts of every field are those of the pre-fix entries, which the
check compared with Europe PMC (the changes are of form, and the form is that of the entries commit `8ad304c` added:
capitalised journal names, braced capitals, a separate `number`); and every quotation in the ten new notes that a
saved page can hold is in a saved page word for word. The connector's own answers quoted in the notes are not saved
and were not re-obtained, except "PMC sent no full text" for PMC2295207. The isozymes record says of these entries
that they "have had no independent check"; the check they are owed belongs to that record's recheck, and this pass's
look is not it.

Proposed, as a dated addition at the end of the Status paragraph's F7 sentence and in section 10's F7 row:

> (Added 8 December 2026, after the corrections above: at 07:16 UTC the pass that applied the corrections of
> `ph_optimum_isozymes_and_brenda_2026-12-07.md` rewrote ten entries of the `.bib` beside this record
> (`butor1995colocalization`, `chan2009evidence`, `gado2025machine`, `jenkins2009roles`, `loell2018marginal`,
> `schissel1998secretory`, `talley2010ph`, `yoon2021selective`, `yoon2022cathepsin`, `zaretckii2024approaching`) so
> that each is one entry, identical in every draft that holds its key, in the form of commit `8ad304c`, with the
> drafts' notes merged; Butor's volume is now `108` with number `Pt 6`. The facts of the fields are unchanged. So the
> statements "all ten different in form" and "The `.bib` beside this record is not changed" describe the files as
> they stood at 07:02 UTC. That record's section 7.2 describes the settled entries and says they have had no
> independent check. `golyshina2006ph`, `qiu2026response`, `luzia2022ph` and `simcikova2019identification` still
> differ from their twins in the `note` (and, for the last, in how the author's name is typed).)

**R2 (minor). Section 9, item 10, last paragraph, "the saved full texts of `talley2010ph`, `garciamoreno2009adaptations`
and `jenkins2009roles`".** No full text of Talley and Alexov is saved; the same record says so (the "Saved pages"
paragraph, F9, and section 10's open item 1). What is saved for it is the pass's file of quotations and Crossref's
record. For Jenkins there are now two saved copies (the connector's text in `pages_verify_A/` and the PMC page in
`S5-A_fix_pages/`). Proposed: "the saved file of quotations from `talley2010ph`, the saved full texts of
`garciamoreno2009adaptations` and `jenkins2009roles` (the connector's text and the PMC page of 8 December), and the
Consensus result lists".

**R3 (minor). Section 9, item 10, "Europe PMC's licence field for each is in the check's log".** It is not in the
check's log, which lists the licences of eight works only. The fields are in the saved Europe PMC records,
`ph_optimum_1207/pages_record_A/7b4504d8643377db.txt`: 14 of the 29 records carry a licence field (11 "cc by", 1
"cc by-nc", 2 "cc by-nc-nd"), and 15 carry none. Proposed: "Europe PMC's licence field, where a record has one (14 of
29), is in the saved records `pages_record_A/7b4504d8643377db.txt`".

**R4 (minor). The note at the head of section 6 shortens the row's sentence on compartments** to "the compartments of
the protein's sourced localisation". The row's sentence continues "and Human-GEM's placements of its reactions only
where no source localises it". The Status paragraph quotes it whole, so nothing is lost, but the fixing pass reported
that the notes carry that clause. Proposed: add "(and Human-GEM's placements of its reactions only where no source
localises it)".

**R5 (minor). "enters only the starting value" (note on question 3), "a starting value only" (note on question 5) and
"is only a starting value" (question 8).** "Only" is the pass's word, not the row's. The row says the fallback
"replaces the compartment's resting pH as its centre" and that the learned optimum "starts at the mean resting pH of
the compartments the protein appears in"; it also leaves open "whether the weight is rescaled to 1 at rest", and the
compartment's pH stays the pH at which each curve is evaluated. The reading is already put to the owner (question 7
covers the note on question 3). Proposed: in the two notes, "as a centre it is replaced, and it enters the fallback
as the starting value of a learned optimum", and question 8 worded as a question about the centre.

**R6 (minor, layout and wording).**
- The Status addition lists five passages of the row under "The row now holds, in its own words". The row of 7
  December holds more that bears on a reader of this record: the owner's doubt that the sharing pins the pair ("even
  i'm skeptical of it"), the two approved label-blind controls, and the open items of its status cell. Proposed: "The
  row now holds, among its additions of 7 December, in its own words:".
- "No source refused the reader." became "No source refused the reader on 7 December 2026." in place. It is a second
  in-place change of earlier wording (the fixing pass counted one, F2); it is true and harmless, and section 10's
  last line could name it.
- Two lines are broken mid-sentence by the edits ("Europe PMC's full-text XML answered HTTP 500 or" in the "Saved
  pages" paragraph; "As served:" in the Ross bullet). Layout only.

### 3. The owner's rulings, and what the record rules

- Every sentence of the owner's in the new text is in row 9.135 on `origin/main` at `5a6cd996` word for word:
  "i don't like the idea of using the resting pH of the compartment as the optimum. that implies multiple optimal pH
  if the enzyme is in multiple compartments"; "i prefer different species option as first fallback with jointly
  learned optimum and width across all compartments where that isn't available"; "i meant per protein"; "curate per
  protein"; "starting value: mean pH across compartments in which it appears"; "what about taking compartments from
  sourced localization?"; "sourced localization is fine"; "3 yes"; "4 wait for the curation pass".
- The record rules nothing. The notes of section 7 quote the row and say what it does not hold; "Ruled", "Ruled in
  part", "Overtaken" and "Open" are the pass's reading of the row, said to be so, and put to the owner as question 7.
  The statement that the row "took none of options (a) to (d)" is a reading too (a learned optimum shared across
  compartments is not option (c), a broad profile, though the evidence under (c) is what a learned pair might come to
  look like); question 7 covers it only "above all on questions 2 and 3", and could name question 1 as well.
- Section 6's "it is evidence under that ruling, not a competing answer" is framing, not a ruling.
- The brief's points for this record (corrections applied; quotations; what was not confirmed; licences; the
  bibliography draft; the dated statement of what the row has ruled since, with the questions marked) are each
  answered in the record. The word the project avoids for a therapeutic compound does not occur in the record.

### 4. What stays open (for the session, unchanged by this round except the first item)

1. R1's dated sentence, and R2 to R6 if the session takes them.
2. Europe PMC's full-text XML for PMC2295207 and PMC2911520: transient again at 07:42 to 07:45 UTC on 8 December
   2026; to be requested again. Until then the three body sentences of `lu2008dual` rest on Consensus's rendering.
3. The licence of `lu2008dual` is unverified (routes tried, by three passes now: the connector's copyright tool and
   full-text tool; PMC's page, a check that the visitor is human, respected; Europe PMC's XML, transient). For the
   owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/ .
4. The ten settled bibliography entries await the independent check the isozymes record says they have not had.
5. Questions 2 (in part) and 4 to 8 of the record's section 7 are for the owner.

Refusals met by this pass: none (no page behind a robots rule or a human check was requested). Permission requests:
none made, so none unanswered. No text addressed to an AI assistant was found in the pages opened.

## Round 2, 8 December 2026

Model: Fable 5.2 (`claude-fable-5-2`), as the system prompt states, throughout. This pass read files on disk and git
only; it requested no page, so no refusal was met, no permission request was made (none unanswered), and no text
addressed to an AI assistant was met. It edited nothing but this report and its log
(`ph_optimum_compartment_tracking_2026-12-07.recheck.progress.md`, the part headed "Round 2"). Its scripts and
outputs are in the session's scratch directory under `fable_queue_1208/S5-A_recheck2_work/` (`row9135.txt`,
`bibcmp_0818.txt`, `norm.py`). The record checked is the file as it stood at 08:08:33 UTC (97,007 bytes), compared
with the copy kept before the second fix (`fable_queue_1208/S5-A_round2_prefix/fix2/`, 85,863 bytes).

### Verdict

**Fix.** One finding is blocking and is mended by one dated sentence in two places (S1): the text added for R1 says
that the ten settled bibliography entries have had no check against PubMed or Europe PMC since they were rewritten,
and that the isozymes record says so. The recheck of the isozymes record, on disk since 07:57 UTC and so before this
fix was written, made that check, and the isozymes record now says so itself. Everything else the second fix claims
was re-opened and holds; three small points follow (S2 to S4). The record rules nothing, misquotes no ruling of the
owner, and no finding of the record changes.

### 1. The six findings of round 1, each re-opened

| | Resolved? | What this pass re-opened |
|---|---|---|
| R1 | Yes for the files; the added text carries a new error (S1) | The fixing pass's `bibcmp.py` rerun at 08:18 UTC on 8 December 2026 (output saved): the `.bib` is still 46,800 bytes, SHA-256 `c8cf1656...`, 30 entries, byte-identical to the copy in `fix2/`. 06:53 to 07:16 UTC: the ten named entries changed; 07:16 to now: the `note` of `gado2025machine` only. The ten are identical in every field to the isozymes draft's (that draft was rewritten again at 08:15 UTC, 61,601 bytes, and the ten are still identical); of the seven keys shared with the predictors draft five are identical and `golyshina2006ph` and `qiu2026response` differ in `note`; `luzia2022ph` differs from the identifiability draft's in `note`; `simcikova2019identification` from the curation draft's in `author` and `note`; union of isozymes and predictors keys 12. By this pass's own script (`norm.py`), every changed field other than `note` equals the entry of 06:53 UTC once braces, full stops and letter case are set aside, except Butor's `volume` (`{108 ( Pt 6)}` to `{108}`) and new `number` (`{Pt 6}`). The isozymes record's sentence is in its section 7.3, item 6, as the fix says (round 1 had 7.2; the fix is right). |
| R2 | Yes | `ph_optimum_1207/pages/` holds `talley_alexov_2010_PMC2911520_quotes.txt` and no full text of it; `pages_verify_A/` holds `PMC2804283_connector_fulltext.txt` and `PMC3488588_connector_fulltext.txt`; `fable_queue_1208/S5-A_fix_pages/396e293f355904a0.html` exists (358,187 bytes). |
| R3 | Yes | `ph_optimum_1207/pages_record_A/7b4504d8643377db.txt` parsed by this pass: 29 results; `license` absent on 15, "cc by" on 11, "cc by-nc-nd" on 2, "cc by-nc" on 1. The added sentence that an index's field is not the article's own statement, and that nothing relies on one, is right. |
| R4 | Yes | "and Human-GEM's placements of its reactions only where no source localises it" occurs once in row 9.135. |
| R5 | Yes | "replaces the compartment's resting pH as its centre" and "starts at the mean resting pH of the compartments the protein appears in" each occur once in the row; "only a starting" and "starting value only" occur in neither the row nor, any longer, the notes on questions 3 and 5. Question 8 keeps its earlier wording only inside the dated note that says what was changed. |
| R6 | Yes | (a) Both added quotations occur once in the row, word for word, the inner quotation "even i'm skeptical of it" included; the lead-in reads "among its additions of 7 December 2026". (b) The second in-place change is named under the table of section 10. (c) A word-by-word comparison of the record with the `fix2/` copy shows no word lost in the two rewrapped paragraphs. (d) The note on question 1 says it is a reading, and question 1 is named at the head of section 7 and in question 7. |

Row 9.135 was read on `origin/main` after `git fetch` at 08:17 UTC: `origin/main` is still `5a6cd996`; the row is
5,173 bytes and byte-identical to the fixing pass's copy and so to round 1's.

The nine findings of the first check (F1 to F9) were confirmed resolved in round 1. The second fix touched their
text only where the diff shows (the rewraps, row F7's dated addition, the line under section 10's table), and none
of those changes undoes a correction.

### 2. Findings of this round

**S1 (blocking; a dated sentence mends it). The text added for R1 says the settled entries are unchecked; they were
checked before that text was written.** Three passages:

- the Status paragraph's addition: the isozymes record "says in its section 7.3 that "These corrections and the
  settled bibliography entries have had no independent check"; the comparison here is of the drafts with each other
  and is not that check";
- section 10.1, open item 6: "The ten settled entries have had no check against PubMed or Europe PMC since they were
  rewritten; the isozymes record says so of them, and this record's passes compared drafts with each other only";
- section 10.1, row R1, which cites the same sentence.

What the files hold: `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md` (written 07:57 UTC on 8 December 2026,
after the rewrite of 07:16 UTC and before this fix of 08:06 to 08:08 UTC) has a section 2, "The settled bibliography
entries (B7)". It reports that each of the eleven settled entries is identical in every draft that holds its key
(10 in this record's `.bib`); that "According to PubMed (connector, read by this pass on 8 December 2026), title,
journal, year, volume, issue, pages, DOI, PMC id and authors of the ten PubMed works are as the entries give them"
(nine of them are in this `.bib`; the tenth, `sinharoy2026predicting`, is not); that for `gado2025machine` "the
saved Crossref and OpenAlex records agree with the entry"; and that the abstract quotations in the notes are in the
saved Europe PMC records and in the PubMed abstracts read that day. The isozymes record's section 7.3, item 6, was
then given a dated addition (the record as of 08:16 UTC): "true when written. The recheck of the same day ... is that
check". So the quoted sentence is still in the isozymes record but no longer stands there unqualified, and open item
6 was not true when it was written. Round 1 of this report said the same thing at 07:47 UTC ("await the independent
check"), ten minutes before that recheck was written; the fix carried it forward.

What is not covered by that check, and so stays to be said: the `note` of `gado2025machine` was changed at 08:05 UTC,
after it; and that check read PubMed afresh but Europe PMC only as saved records.

Proposed, as a dated addition after the sentence in the Status paragraph and in place of open item 6:

> (Added 8 December 2026: the recheck of the isozymes record, `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`,
> section 2, written at 07:57 UTC, is that check. It found the fields of the nine settled entries of this `.bib`
> that PubMed holds as PubMed gives them, read through the connector that day, `gado2025machine` in agreement with
> the saved Crossref and OpenAlex records, and the abstract quotations of the notes in the saved Europe PMC records;
> the isozymes record's section 7.3, item 6, now says so. Not covered by it: the `note` of `gado2025machine` as
> changed at 08:05 UTC, which belongs to the recheck of the predictors record.)

**S2 (minor). Question 7 keeps "only" in "pooling the near-neutral compartments now matters only for the starting
value".** R5 removed the word from the notes because it is the pass's and not the row's. In question 7 it is inside
a question to the owner about whether the reading is right, which is where a reading belongs, so nothing is ruled.
For consistency the clause could read "now bears on the starting value and not on a centre".

**S3 (minor). The comparison is already later than its date.** The isozymes draft was rewritten again at 08:15 UTC
(59,001 bytes at 07:16, 61,601 now), after the paragraph's "08:06 UTC". The ten shared entries were not touched (still
identical at 08:18 UTC), so every statement of the paragraph still holds, and the paragraph says it is dated and to
be run again. Nothing to change unless the `.bib` beside this record changes before filing.

**S4 (minor). "a full stop after each initial" as a mark of the form of commit `8ad304c`.** The entries that commit
added write authors' given names in full where the source gives them ("Gustafsson, Sofia"; "Frid{\'e}n, Markus"), so
the full stops are a property of the settled entries where only initials are known, not of the commit's form as
such. The description of what changed between the two versions of the entries (braces, full stops, capitals) is
right, as `norm.py` shows. A matter of wording.

### 3. The owner's rulings, and what the record rules

- Every sentence of the owner's and every fragment of row 9.135 in the text added by the second fix is in the row on
  `origin/main` at `5a6cd996` word for word (section 1 above). No new sentence of the owner's is quoted other than
  "even i'm skeptical of it".
- The record rules nothing. The second fix made the readings more plainly readings: the note on question 1 now says
  "As this pass reads the row (a reading, put to the owner in question 7)", and question 7 puts all three readings
  to the owner. The added paragraph after the five passages says the row "is to be read whole in
  `docs/open_decisions.md`; this record does not stand in for it".
- The brief's points for this record are answered as round 1 found; the second fix removed none of them. The word
  the project avoids for a therapeutic compound does not occur in the record.
- Identifiers, licences and peer review: the second fix added no PMID, DOI, PMC id, licence sentence or new source.
  The only counts it added are those of R1 and R3, both rerun here.

### 4. What stays open (for the session)

1. S1's dated sentence; S2 and S4 if the session takes them.
2. If the `.bib` beside the record changes again before filing, the dated paragraph needs one more sentence, and the
   comparison is to be run again at the merge into `docs/references.bib` in any case. Four shared keys still differ
   between drafts (`golyshina2006ph`, `qiu2026response`, `luzia2022ph` in `note`; `simcikova2019identification` in
   `author` and `note`).
3. Europe PMC's full-text XML for PMC2295207 and PMC2911520 is still to be requested again (not requested by this
   pass); until then the body sentences of `lu2008dual` rest on Consensus's rendering.
4. The licence of `lu2008dual` is unverified; for the owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and
   https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/ . Wiley's terms page for `talley2010ph` was not read.
5. For the owner: section 7, questions 2 (in part) and 4 to 8.
6. The saved pages are in the session's scratch directory and need a durable place before the record lands.


## Round 3, 8 December 2026

Model: Fable 5.2 (`claude-fable-5-2`), as the system prompt states, throughout. This pass read files on disk and git
only; it requested no page, so no refusal was met, no permission request was made (none unanswered), and no text
addressed to an AI assistant was met. It edited nothing but this report and its log
(`ph_optimum_compartment_tracking_2026-12-07.recheck.progress.md`, the part headed "Round 3"). Its outputs are in the
session's scratch directory under `fable_queue_1208/S5-A_recheck3_work/` (`bibcmp_r3.txt`) and
`fable_queue_1208/S5-A_row9135_r3.txt`. The record checked is the file as it stood at 08:22:21 UTC (104,432 bytes),
compared with the copy kept before the third fix (`fable_queue_1208/S5-A_round2_prefix/fix3/`, 97,007 bytes, the
file round 2 checked).

### Verdict

**Sound: no blocking finding. Three minor points (T1 to T3), none changing a finding of the record.** S1 is
resolved, and resolved correctly; S2 to S4 are applied as proposed and hold. The record rules nothing and misquotes
no ruling of the owner.

### 1. The four findings of round 2, each re-opened

| | Resolved? | What this pass re-opened |
|---|---|---|
| S1 (blocking) | Yes | `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`, section 2, "The settled bibliography entries (B7)": the three sentences the new Status paragraph quotes ("According to PubMed (connector, read by this pass on 8 December 2026), title, journal, year, volume, issue, pages, DOI, PMC id and authors of the ten PubMed works are as the entries give them"; "the saved Crossref and OpenAlex records agree with the entry"; "Every abstract quotation is in the saved Europe PMC record of its work under `fix_step/` and in the PubMed abstract read today") and the two fragments ("not re-read on 8 December 2026", "did not re-open the others") are there word for word. The ten PubMed works that section lists are the nine of this `.bib` and `sinharoy2026predicting`, so "nine of those ten" and "the ten settled entries here less `gado2025machine`" hold. The isozymes record, section 7.3, item 6 (line 1017 of the file of 08:16:33 UTC), carries "true when written. The recheck of the same day, `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`, is that check", as quoted. `ph_optimum_predictors_2026-12-07.recheck.md` (file time 08:18:45 UTC), bullet "B3, m5": "Each addition holds on its saved file", the manuscript's headline with 1.25 among them, and "`gado2025machine` is identical by SHA-256 in the three drafts that hold it", as the record gives them. "The last sentence but one above" is the sentence about the isozymes record, as meant. Open item 6 of section 10.1 names its earlier claim and is corrected in place; row R1 carries its dated note. See T2 for one thing item 6 leaves out |
| S2 | Yes | Row 9.135 on `origin/main` after `git fetch` at 08:3x UTC (`5a6cd996`; the row 5,173 bytes, byte-identical to round 2's copy): "only a starting" and "starting value only" 0 times, "whether the weight is rescaled to 1 at rest" once. Question 7 now reads "bears on the starting value and not on a centre", inside a question to the owner, the earlier wording noted beside it |
| S3 | Yes | The fixing pass's `bibcmp.py` rerun by this pass at 08:23:46 UTC: output byte-identical to the fixer's `S5-A_fix3_work/bibcmp_rerun.txt`. This `.bib` 46,800 bytes, SHA-256 beginning `c8cf1656`, file time 08:05:17 UTC, 30 entries; isozymes draft 61,601 bytes (08:15:29), 10 shared keys, all identical; predictors draft 47,877 bytes, 7 shared, 5 identical, `golyshina2006ph` and `qiu2026response` differing in `note`; `luzia2022ph` in `note`; `simcikova2019identification` in `author` and `note`; union 12 |
| S4 | Yes | `git show 8ad304c -- docs/references.bib`: "Gustafsson, Sofia and Sehlin, Dag ...", "Frid{\'e}n, Markus ..."; this `.bib`: "Butor, C. and Griffiths, G. and Aronson, N. N. and Varki, A." beside "Talley, Kemper and Alexov, Emil". The corrected clause says what the files show |

The findings of the first check (F1 to F9) and of round 1 (R1 to R6) were confirmed resolved in rounds 1 and 2. The
third fix replaced seven earlier lines (the S4 clause, the last line of question 7, row R1, the end of open item 5
and open item 6) and added the rest; `diff` against the `fix3/` copy shows nothing else changed, so no earlier
correction is undone.

### 2. The new text, checked in full

- **Quotations.** Every quotation the third fix added is from a file beside the record (the isozymes recheck, the
  isozymes record, the predictors recheck) or from `git`, and each is in its source word for word (table above). No
  quotation of an article, no licence sentence and no sentence of the owner's was added.
- **Identifiers and counts.** No PMID, DOI, PMC id or other identifier was added. The counts added (sizes, hashes,
  entry counts, shared keys, times) reproduce (S3 above). The times given for the sibling files agree with the file
  times, except that the isozymes recheck's file is now later (08:21:15 UTC) because a second round was appended to
  it; "written at 07:57 UTC" is of its first round, as round 2 of this report and the fix log (07:57:53) observed.
- **Peer review.** Nothing in the third fix touches it.
- **Section 10.2.** Its four rows say what was done and where; each "where" was found in the record. Its closing
  paragraph agrees with sections 10 and 10.1.
- **Wording and layout.** The word the project avoids for a therapeutic compound does not occur in the record. Lines
  over 120 characters outside tables: two, the headings the fix log names, as before.

### 3. Findings of this round (all minor)

**T1. The record still points to a copy that no longer exists.** Section 10, first paragraph: "The record as it stood
before these corrections is saved in the session's scratch directory (`fable_queue_1208/S5-A_round2_prefix/`; ...".
The third fixing pass overwrote that copy at 08:19:59 UTC and could not restore it (its log, step R2-0b, and
`README_overwrite_2026-12-08.md` in the folder say so; the record does not). The folder's root now holds the `.bib`,
the check and the progress log of 06:53 UTC and no record. The nearest copy is
`scratchpad/records_1207/ph_optimum_compartment_tracking_2026-12-07.md` (65,268 bytes, 7 December 15:35 UTC, SHA-256
beginning `3d312a5e`); this pass could not prove it identical either (it has 754 newline characters; the check and
the first fix log speak of "755 lines", which may be the same file counted another way). Nothing of the record's
findings rests on that copy: round 1 diffed against it while it existed. Proposed, a dated clause after the
parenthesis: "(Added 8 December 2026: the copy in the folder's root was overwritten by the third correcting pass at
08:19:59 UTC and is not restored; the record as the first pass left it on 7 December, 15:35 UTC, is in
`scratchpad/records_1207/`, not proven identical to it; see the README in the folder.)"

**T2. Open item 6 of section 10.1 reads as a complete list of what was not re-read, and is not.** It names "the
full-text statements in the note of `yoon2022cathepsin`", following the isozymes recheck's own list (SinhaRoy,
Gado's 1.25, Talley, Chan, Yoon 2022). Two more notes among the ten carry statements marked not re-read that
neither recheck names: `zaretckii2024approaching` ("As the predictors record's draft entry recorded it (not re-read
on 8 December 2026): BRENDA, about 3,000 ... Pearson -0.17 over 364 proteins", with the code licence) and
`gado2025machine` ("Statements carried from the three drafts were not re-read on 8 December 2026": the 9,855 and
1,971, the plain RMSE of 0.895, the code and data licences, the 1,022 residues). The predictors recheck's bullet
covers the additions to the Gado note, not those. The record rests no claim on either (the Zaretckii note says so
of this record). What this pass can add, having re-read on 8 December 2026:
- *Yoon 2022*, in the saved Europe PMC XML of PMC9454093
  (`ph_optimum_1207/pages_verify_A/4f705330b860b1da.txt`, 143,257 bytes, its name the first 16 hex digits of the
  SHA-256 in the reader's record): "Recombinant human cathepsin B was purchased from R&D Systems"; "adding 40 μM
  substrate"; "Assays were conducted at room temperature in triplicate"; "cleaved Abz-GIVR↓AK(Dnp)-OH with highest
  efficiency at pH 5.4"; "cleavage of Z-RR-AMC was highest at pH 6.2"; "For the Abz-GIERAK(Dnp)-OH substrate (panel
  a), optimal activity was observed at pH 5.0"; Table 1, Abz-GIVRAK(Dnp)-OH at pH 4.6, 5.5, 7.2: kcat 4.2, 7.4, 2.3
  per s and kcat/Km 280, 150, 15 per s per mM; the legend "For Z-ER-AMC, cathepsin B activity was optimal at pH
  6.2" against the text "Z-ER-AMC ... displayed acidic pH cathepsin B activity at pH 4.5–5.5". Every statement of
  the note holds, so the one item the record names as not re-read has now been re-read.
- *Zaretckii*, in the saved XML of PMC11421216 (`fix_step/69699124f63a983f.txt` of the isozymes record's pages):
  "∼3,000 (version November 2021) and for ∼10,000 (version March 2023)"; "random, homology based, PFAM based, and EC
  based"; "364 protein sequences ... The Pearson’s correlation coefficient between them is −0.17"; "the
  nonhydrolase-specific model demonstrated a mean absolute error of 1.1 ± 0.1". Not looked for by this pass: the
  "0.9 +- 0.4" of the PFAM hold-out (not found by a plain search of the text) and the code licence.
- *Gado's carried statements*: not re-read by this pass. The check of the predictors record
  (`ph_optimum_predictors_2026-12-07.check.md`, 8 December 2026) reports the 1,971 test rows, the 0.895, the MIT
  licence at `e823cd2` and the truncation at 1,022 residues recomputed or read in the clones that day.
Proposed, a dated addition to item 6: that the Yoon 2022 statements were re-read by round 3 of this report and
hold, and that the notes of `zaretckii2024approaching` and `gado2025machine` also carry statements marked not
re-read on 8 December 2026 by their settling pass, on which this record rests nothing.

**T3. A small matter of dating in the new Status paragraph.** "the `note` of `gado2025machine` as changed at 08:05
UTC came after it" and "written at 07:57 UTC" date the isozymes recheck by its first round; the file now also holds
a second round (08:21 UTC), which made no request and did not re-open the settled entries. Nothing to change; said
here so that the file time is not read against the record.

### 4. The owner's rulings, and what the record rules

- No sentence of the owner's was added by the third fix. Row 9.135 on `origin/main` is unchanged since rounds 1 and
  2 (`5a6cd996`, byte-identical), so every quotation those rounds confirmed still stands.
- The record rules nothing. The one change to a question (question 7) removes a word of the pass's own and leaves
  the reading as a question for the owner.
- The brief's points for this record are answered as rounds 1 and 2 found; the third fix removed none.

### 5. What stays open (for the session)

1. T1 and T2, if the session takes them (a dated clause each); T3 needs no edit.
2. If the `.bib` beside the record changes again before filing, the dated paragraphs need one more sentence; the
   comparison is to be run again at the merge into `docs/references.bib` in any case. Four shared keys still differ
   between drafts (`golyshina2006ph`, `qiu2026response`, `luzia2022ph` in `note`; `simcikova2019identification` in
   `author` and `note`).
3. Europe PMC's full-text XML for PMC2295207 and PMC2911520 is still to be requested again (500s and timeouts, not
   refusals; not requested by this pass); until then the body sentences of `lu2008dual` rest on Consensus's
   rendering.
4. The licence of `lu2008dual` is unverified; for the owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and
   https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/ . Wiley's terms page for `talley2010ph` was not read.
5. For the owner: section 7, questions 2 (in part) and 4 to 8.
6. The saved pages are in the session's scratch directory and need a durable place before the record lands; the
   06:53 UTC copy of the record there is lost (T1).
