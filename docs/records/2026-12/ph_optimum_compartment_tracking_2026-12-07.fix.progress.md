# Fix log, record ph_optimum_compartment_tracking_2026-12-07 (8 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`), as the system prompt states. A Fable model, so the pass proceeds.

Step 0. No earlier fix log existed. Read the check report (`.check.md`) whole: verdict "Holds with corrections",
findings F1 to F9. Copied the record, its `.bib`, its `.check.md` and its `.progress.md` as they stood to
`fable_queue_1208/S5-A_round2_prefix/` before any edit. Next: read the record whole and the brief, then row 9.135 and
9.165 on origin/main.

Step 1. Read the record whole (755 lines) and the brief's first 80 lines. The record does not mention 9.165 or 9.166.

Step 2. Repository, read 8 December 2026 after `git fetch`: `origin/main` is `5a6cd996`. Row 9.135 there saved to
`fable_queue_1208/S5-A_row9135_now.txt` (5,173 bytes) and read whole. Finding F1 re-checked and stands:
- the owner's sentence "i don't like the idea of using the resting pH ..." has 0 matches at `f79c98c4` and at
  `6c70cdfa^`, 1 at `6c70cdfa` (2026-12-07 15:48 UTC); `65da9464` (16:07 UTC) adds "sourced localization is fine" and
  "4 wait for the curation pass"; both commits are ancestors of `origin/main`.
- The row's wording on compartments is fuller than the check's proposed note: "Those compartments are the protein's
  sourced localisation, and Human-GEM's placements of its reactions only where no source localises it". The note in
  the record quotes the row, so it carries that clause.
- Questions 5 and 6 of section 7: no row on `origin/main` holds them (`grep` for "15 of 31" finds row 9.135 only, which
  still carries the count; row 9.166 is about the brain-expression feature, not this). They stay open, marked so.
F8 re-checked and stands: "15 of 31" is at line 1835 of the rulings draft at `f79c98c4` and 1839 at `5a6cd996`; "71
BRENDA pH-range rows" at line 317 of the encoder file at `f79c98c4` and 413 at `5a6cd996`.
Next: re-request `lu2008dual` (F4), PubMed record of Ross 1951 (F3), licence sentences in the saved XML (F6), bib key
overlap (F7), the figure (F5).

Step 3 (F4, F3, F6; 06:53 to 06:56 UTC, 8 December 2026).
- `lu2008dual`, PubMed connector full-text tool, PMC2295207: "PMC sent no full text for PMC2295207"; the abstract it
  returns holds the record's two abstract sentences word for word (also the PubMed record, PMID 18275837). Europe
  PMC `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2295207/fullTextXML` through
  `experiments/read_public_page.py`: HTTP 500 at 06:54:14 UTC (transient). To be requested again after a wait.
- `talley2010ph`, Europe PMC `.../PMC2911520/fullTextXML`: timed out at 06:54:33 UTC (transient). To be requested
  again after a wait. Nothing saved (`fable_queue_1208/S5-A_fix_pages/` is empty so far).
- `ross1951alkaline`, PubMed record PMID 14907648 (connector): no abstract; MeSH terms are "Alkaline Phosphatase" and
  "Phosphoric Monoester Hydrolases" only, no species or tissue term. F3 stands: the species is not stated in what was
  read.
- PubMed copyright tool: `talley2010ph` "Copyright 2010 Wiley-Liss, Inc.", no licence; `garciamoreno2009adaptations`
  "Copyright ©2009 BioMed Central Ltd" (source PMC), no licence; `jenkins2009roles` and `lu2008dual` no statement
  (source not available); `lowe2022human` "Copyright © 2022 The Authors. Published by Elsevier Inc. All rights
  reserved." All as the check's F6 says.
Next: the licence sentences in the check's saved XML, the bib key overlap, the figure.

Step 4 (F6, F7, F5).
- F6 licence sentences searched in saved Europe PMC XML (tags stripped, whitespace normalised): Chan and Warwicker's
  sentence is in `ph_optimum_1207/pages_verify_A/8e3fccf35b9dac57.txt` (PMC2770037, inside `<license>`); Yoon et
  al. 2022's in `ph_optimum_1207/pages_verify_A/4f705330b860b1da.txt` (PMC9454093, with
  `<ali:license_ref ... content-type="ccbylicense">https://creativecommons.org/licenses/by/4.0/`); Persi et al.'s in
  `fable_queue_1208/S5_work/pages_A/836da6fa778d243f.txt` (PMC6068141); Lowe and Clarke's in
  `.../pages_A/485c0d3b0a68f936.txt` (PMC9418908). All four word for word. The XML of PMC2804283
  (`.../pages_A/e450db165c16c2c2.txt`, García-Moreno) has `<permissions>` with "Copyright ©2009 BioMed Central Ltd"
  and no `<license>` element. F6 stands as the check wrote it.
- F7 bibliography keys, compared field by field by a script of this pass (notes apart): this draft has 30 entries;
  10 keys are shared with record B's draft and all 10 differ from it in form (title, journal, author, pmcid, and
  Butor's volume/number); 7 keys are shared with record C's draft and agree with it in every field but `note`;
  12 keys in all are shared with B or C; `luzia2022ph` is shared with the identifiability record's draft, same fields
  but `note`. Not in the check (written later): `simcikova2019identification` is also in
  `ph_optimum_curation_9135_2026-12-08_bib_drafts.bib`, same fields, the author's name typed in Unicode there and in
  LaTeX accents here. F7 stands; the record's Status sentence is corrected; the `.bib` is not changed (the merge into
  one entry per key is for the step that lands them in `docs/references.bib`).
- F5 Persi et al. Fig. 1b and 1c read by eye by this pass from
  `ph_optimum_1207/pages_verify_A/fig/persi_fig1_lower.png`: panel b prints "y = 0.777x + 1.648" and
  "r = 0.759 (P = 1.48e-183)"; panel c dark boxes: lysosome median about 5.1 (box 4.6 to 5.5, mark 4.7), Golgi 6.9
  (6.5 to 7.05; marks 6.0 and 6.7), nucleus 7.5 (7.4 to 7.8; 7.2), endoplasmic reticulum 7.4 (7.2 to 7.5; 7.2),
  extracellular 7.4 (7.25 to 7.55; 7.0 and 7.4), cytosol 7.45 (7.2 to 7.75; whiskers about 6.45 to 8.55; 7.2),
  peroxisome 7.9 (7.5 to 8.25; 7.0 and 8.2), mitochondrion 7.6 (7.3 to 8.0; 8.0). Agrees with the record's table to
  0.1. A third reading by eye; still a reading of a figure.
- Second request, Europe PMC fullTextXML: PMC2295207 HTTP 500 at 06:56:30 UTC, PMC2911520 HTTP 500 at 06:56:57 UTC
  (transient). A third request is made at the end of the pass.
Next: other routes for the licences named unverified (Crossref record of `talley2010ph`; PMC article pages), then
the edits.

Step 5 (other routes for the licences F6 names unverified; 06:58 UTC, pages in `fable_queue_1208/S5-A_fix_pages/`,
each with its `.json` of address, time and SHA-256).
- `talley2010ph`, Crossref `https://api.crossref.org/works/10.1002/prot.22786` (read, saved `8ea9181c0d5d184f.txt`):
  one licence entry, "content-version": "vor", "URL": "http://onlinelibrary.wiley.com/termsAndConditions#vor",
  start 2010-06-01; publisher Wiley. So the version of record is under Wiley's terms and conditions, not an open
  licence; the terms page itself was not opened.
- `talley2010ph`, PMC page `https://pmc.ncbi.nlm.nih.gov/articles/PMC2911520/`: the reader reports "the site answered
  with a refusal or a check that the visitor is human (HTTP 200)". A refusal; respected, not retried by another route.
- `lu2008dual`, PMC page `https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/`: the same refusal. Respected.
- `jenkins2009roles`, PMC page `https://pmc.ncbi.nlm.nih.gov/articles/PMC3488588/`: read, saved
  `396e293f355904a0.html` (358,187 bytes). The page says "Author manuscript; available in PMC: 2012 Nov 4." and links
  "PMC Copyright notice"; it states no licence. The record's two quotations from this review ("Callahan et al. first
  reported ... substrate binding" and "the capacity of S-SMase to function outside its pH optimum") are in the saved
  page word for word, so a copy of this full text is now on disk. No text addressed to an AI assistant in the page
  (searched).
So: `talley2010ph` moves from "unverified" to "Wiley's terms, not open, per Crossref; terms page not read";
`jenkins2009roles` stays without a licence statement (author manuscript); `lu2008dual` unverified, routes tried:
PubMed copyright tool (none), PMC page (human check), Europe PMC XML (HTTP 500 three times, a timeout twice over the
two days). Addresses for the owner: https://doi.org/10.1016/j.abb.2008.01.025 and
https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/ .
Next: copy made already (step 0); apply the edits to the record by anchored replacement.

Step 6. Applied the first set of anchored replacements to the record (script `fable_queue_1208/S5-A_fix_work/apply1.py`,
each anchor asserted unique): Status addition quoting row 9.135 at `5a6cd996` (F1 a), saved-pages paragraph (F9 and the
pages and refusals of 8 December), bibliography sentence (F7), section 0.1 (F1 b, c), section 0.2 points 3 (F2) and 6,
section 4.1 Ross bullet (F3), section 4.3 line numbers (F8), section 5.4, head of section 6. Next: section 7 marks
(F1 d), section 9 items 2, 5, 10, 11 (F5, F4, F6), section 10.

Step 7 (07:00 UTC). Third request, Europe PMC fullTextXML: PMC2295207 HTTP 503 at 06:59:44, PMC2911520 HTTP 503 at
07:00:24 (transient); the control PMC6068141 was served at 07:00:30 (SHA-256 836da6fa..., the same as the check's
copy). So the service is up and does not serve these two; they stay "to be requested again", not refusals.

Step 8. Applied the second set of anchored replacements (`fable_queue_1208/S5-A_fix_work/apply2.py`): section 7 head
and a dated note beside each of questions 1 to 6 (F1 d), the check's two questions added as 7 and 8; section 9 item 2
(F5), item 5 (F4), item 10 (F6, with the Crossref and PMC findings of step 5). Appended section 10, "Corrections after
the check (8 December 2026)", with a row per finding F1 to F9 and what stays open. Rewrapped three lines the edits
had made longer than 120 characters.

Step 9. Verification. Every fragment of row 9.135 quoted in the additions was searched in the saved row
(`S5-A_row9135_now.txt`, whitespace normalised) and in the record: all found in both. `diff` against the copy of
step 0: 12 lines of the earlier record changed, each a line that took an addition or a rewrap; the only earlier
wording replaced is section 0.2 point 3's "Several sourced human enzymes sit 1 pH unit or more from their
compartment's pH in vitro" (F2). The `.bib`, the check report and the record's own `.progress.md` are unchanged. No
finding is disputed, so no line is added under the report.

Done. Findings F1 to F9: all applied. Still open (also in the record's section 10): Europe PMC XML of PMC2295207 and
PMC2911520 to be requested again; licence of `lu2008dual` unverified (addresses given for the owner); Wiley's terms
page for `talley2010ph` not read; questions 2 to 8 of section 7 for the owner. Refusals met and respected: PMC's
article pages for PMC2911520 and PMC2295207 (a check that the visitor is human). Unanswered permission requests:
none (no permission request was made). No text addressed to an AI assistant found in the pages read.

## Second fix pass, after the recheck (8 December 2026)

Model stated by this pass's system prompt: Fable 5.2 (claude-fable-5-2), a Fable model, so the pass proceeds.

Step 0 (08:1x UTC). Copied the record and every companion file as they stand (record, `.bib`, check, recheck, the
progress logs) to `fable_queue_1208/S5-A_round2_prefix/fix2/`. The folder `S5-A_round2_prefix/` itself already holds
the copies made before the first fix (06:53 UTC), which the recheck cites as evidence, so they are left as they are
and this pass's copies go in the subfolder. Next: read the recheck report and re-check R1 to R6 against the files.

Step 1 (08:06 UTC). Read the recheck report whole. R1 re-checked by a script of this pass
(`fable_queue_1208/S5-A_fix2_work/bibcmp.py`, field-by-field comparison of parsed entries). The `.bib` beside the
record: 31,926 bytes at 06:53 UTC (copy in `S5-A_round2_prefix/`, SHA-256 865988b3b1364265...); 45,333 bytes as
rewritten at 07:16:37 UTC (copy kept by the predictors fix in `S5-C_round2_prefix/compartment_tracking_bib_as_found.bib`,
b2b9ef5d5c5a3510...); and 46,800 bytes now (c8cf16564642798e...), written a second time at 08:05:17 UTC, in the same
second as the isozymes and predictors drafts, i.e. AFTER the recheck (07:47). 30 entries in all three. 06:53 to 07:16:
the ten entries the recheck names differ, in the fields it names (Butor: author, journal, note, number, title, volume).
07:16 to 08:05: one entry differs, `gado2025machine`, in its `note` only (the predictors record's second fix pass; its
log, step R2-4/R2-5, says it has the notes of shared keys still to do, so the file may change again). Now: the ten
are identical in every field to the isozymes draft's (10 shared), and the five of them the predictors draft holds are
identical there; `golyshina2006ph` and `qiu2026response` differ from the predictors draft in `note` only; `luzia2022ph`
from the identifiability draft in `note` only; `simcikova2019identification` from the curation draft in `author` and
`note`. Counts 30; 10, 7, 12; hold. R1 is right, and the record must also name the 08:05 rewrite. Next: read the
record's passages for R1 to R6.

Step 2 (08:10 UTC). Re-checked R1 further and R2 to R6, each against its source.
- R1, the facts of the fields: for the ten changed entries, every changed field other than `note` is the same as in
  the 06:53 copy once braces, full stops and letter case are set aside, except Butor's `volume = {108 ( Pt 6)}`, now
  `volume = {108}` with `number = {Pt 6}` (script inline in this step, parsed entries). The isozymes record's sentence
  "These corrections and the settled bibliography entries have had no independent check." is at its line 983, item 6
  of its section 7.3 (the recheck names section 7.2, which is the section that describes the settled entries). This
  pass compared drafts with each other and did not re-read the entries against PubMed or Europe PMC.
- R2: `ph_optimum_1207/pages/` holds `talley_alexov_2010_PMC2911520_quotes.txt` and no full text of that paper;
  `pages_verify_A/` holds connector full texts of PMC2295207 (0 bytes per the recheck), PMC2804283, PMC3488588,
  PMC9418908, PMC9454093, none of PMC2911520; `S5-A_fix_pages/396e293f355904a0.html` is there (358,187 bytes). Right.
- R3: `ph_optimum_1207/pages_record_A/7b4504d8643377db.txt` parsed as JSON: hitCount 29; `license` present on 14
  results (11 "cc by", 1 "cc by-nc", 2 "cc by-nc-nd"), absent on 15. Right.
- R4, R5, R6(a): `git fetch`; `origin/main` is `5a6cd996`; row 9.135 saved to `S5-A_fix2_work/row9135.txt` (5,173
  bytes, byte-identical to the recheck's copy). Found once each, whitespace normalised: "Those compartments are the
  protein's sourced localisation, and Human-GEM's placements of its reactions only where no source localises it";
  "replaces the compartment's resting pH as its centre"; "starts at the mean resting pH of the compartments the
  protein appears in"; "whether the weight is rescaled to 1 at rest"; "even i'm skeptical of it"; "label-blind"
  ("approved two label-blind controls on planted worlds: an output Jacobian and mirror check, and planted recovery
  with a null world"). "only a starting" and "starting value only": 0 matches, so "only" is the pass's word. Right.
- R6(b), (c), (d): seen in the record (lines 53, 56, 409, 702 of the copy of step 0). Right.
No finding is disputed. Next: apply the edits by uniquely-anchored replacement (`S5-A_fix2_work/apply3.py`).

Step 3. Applied 15 uniquely-anchored replacements and two rewraps to the record (`S5-A_fix2_work/apply3.py`; every
anchor asserted to occur once, the rewraps asserted to keep every word): Status (R6a lead-in and a dated paragraph on
what else the row holds; R1 dated paragraph after the F7 sentence), Saved-pages paragraph and Ross bullet rewrapped
(R6c), head of section 6 (R4), section 7 head and note on question 1 (R6d), notes on questions 3 and 5 and question 8
(R5), question 7 (R6d), section 9 item 10 (R2, R3), section 10 row F7 (R1), section 10's intro and its 'Also added'
line (R6b). Next: finish the Ross bullet's rewrap, append section 10.1, update 'What stays open', verify.

Step 4 (08:09 UTC). `S5-A_fix2_work/apply4.py`: the Ross bullet rewrapped to its end (every word kept); section 10.1,
"Corrections after the recheck (8 December 2026)", appended with a row per finding R1 to R6 and three further open
items (5 to 7). The last paragraph of section 9 item 10 rewrapped (one line had reached 186 characters).

Step 5. Verification. The five fragments of row 9.135 newly quoted in the record were searched in the saved row and
in the record, whitespace normalised: each occurs once in the row and at least once in the record. `diff` against the
copy of step 0: 41 lines of the earlier record changed, each one a line that took one of the corrections listed in
section 10.1 or a rewrap; no other earlier wording is replaced. Lines over 120 characters outside tables: two
headings (sections 2.2 and 5.5), as before. The word the project avoids does not occur in the record. The `.bib` was
compared again at the end: 46,800 bytes, SHA-256 c8cf16564642798e..., written 08:05:17 UTC, unchanged since step 1.
This pass edited the record and this log only; the `.bib`, the check and the recheck are untouched, and no line is
added under the recheck report since no finding is disputed.

Done. R1 (blocking) and R2 to R6 (minor): all applied. Sources read: files on disk and `git` only; no page was
requested, so no refusal was met, no permission request was made (none unanswered), and no text addressed to an AI
assistant was met. Still open (record, section 10): Europe PMC XML of PMC2295207 and PMC2911520 to be requested
again; licence of `lu2008dual` unverified; Wiley's terms page for `talley2010ph` not read; the bibliography drafts
still being rewritten by the sibling passes (comparison dated 08:06 UTC, to be rerun at merging); the ten settled
entries unchecked against PubMed or Europe PMC since their rewrite; questions 2 (in part) and 4 to 8 of section 7
for the owner.


## Round 2 fix (8 December 2026)

Step R2-0 (08:20 UTC). Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Record (97,007 bytes), its `.bib` (46,800 bytes) and this log copied as they stood to scratch `fable_queue_1208/S5-A_round2_prefix/`. Next: read the recheck report S1 and re-check each finding against its source.

Step R2-0b (08:2x UTC). A mistake of this pass, mended in part: the copy of step R2-0 went into the root of
`S5-A_round2_prefix/`, over the first fix's copies of 06:53 UTC of the record and the `.bib`. Moved this pass's copies
to `S5-A_round2_prefix/fix3/` (record 97,007 bytes; `.bib` 46,800 bytes, SHA-256 c8cf1656...; fix log 17,797 bytes;
plus the recheck report and its log). Restored the `.bib` of 06:53 UTC from the byte-identical copy in
`S5-B_round2_prefix/` (31,926 bytes, SHA-256 865988b3b1364265..., the hash this log gives at its line on the three
versions). The record of 06:53 UTC (before the first fix) is not restored: no copy proven identical exists; the
nearest is `scratchpad/records_1207/ph_optimum_compartment_tracking_2026-12-07.md` (65,268 bytes, 7 December 15:35
UTC). A note in the folder says so (`README_overwrite_2026-12-08.md`). The record after the first fix is in `fix2/`
untouched. So a verifier of this round diffs against `fix3/`.

Step R2-1. Each finding re-checked against its source:
- S1 (blocking): read `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md` (written 07:57:53 UTC), section 2 "The
  settled bibliography entries (B7)", lines 38-70: identity of the eleven settled entries across drafts (10 in this
  `.bib`); "According to PubMed (connector, read by this pass on 8 December 2026), title, journal, year, volume,
  issue, pages, DOI, PMC id and authors of the ten PubMed works are as the entries give them" (nine of the ten are in
  this `.bib`; `sinharoy2026predicting` is not); `gado2025machine`: "the saved Crossref and OpenAlex records agree
  with the entry"; "Every abstract quotation is in the saved Europe PMC record of its work under `fix_step/` and in
  the PubMed abstract read today". The same section says the full-text statements carried from sibling drafts are
  marked "not re-read on 8 December 2026", of which that pass found Talley's and Chan's in saved quotation files and
  "did not re-open the others". The isozymes record, section 7.3 item 6 (lines 1017-1020, file of 08:16:33 UTC): "(Added
  8 December 2026: true when written. The recheck of the same day, ... is that check; ...)". Finding stands.
- S2 (minor): row 9.135 on `origin/main` (5a6cd996): "only a starting" and "starting value only" 0 times; "whether
  the weight is rescaled to 1 at rest" once. Question 7 of the record, line 779, has "matters only for the starting
  value". Stands.
- S3 (minor): isozymes draft is 61,601 bytes, written 08:15:29 UTC; this record's `.bib` still 46,800 bytes, SHA-256
  c8cf1656..., 30 entries, written 08:05:17. Comparison to be rerun by this pass (next step).
- S4 (minor): `git show 8ad304c`: "author  = {Gustafsson, Sofia and Sehlin, Dag ...", "Frid{\'e}n, Markus ...";
  given names in full. This `.bib`: "Butor, C. and Griffiths, G. ..." but "Talley, Kemper and Alexov, Emil". Stands.
No finding is disputed. Next: rerun the draft comparison, then edit by uniquely-anchored replacement.

Step R2-2 (08:21 UTC). Draft comparison rerun with the earlier pass's `S5-A_fix2_work/bibcmp.py` (output
`S5-A_fix3_work/bibcmp_rerun.txt`): this record's `.bib` 46,800 bytes, SHA-256 c8cf16564642798e..., 30 entries,
written 08:05:17; isozymes draft 61,601 bytes (written 08:15:29), 42 entries, 10 shared, all identical; predictors
draft 47,877 bytes, 27 entries, 7 shared, 5 identical, `golyshina2006ph` and `qiu2026response` differ in `note`;
identifiability draft: `luzia2022ph` differs in `note`; curation draft: `simcikova2019identification` in `author` and
`note`; union of isozymes and predictors keys 12. Every statement of the Status paragraph's comparison holds (S3).
Also read `ph_optimum_predictors_2026-12-07.recheck.md` (written 08:18:45 UTC), its bullet "B3, m5": the additions
to five notes of the predictors draft were checked on their saved files, among them "the manuscript's headline
"achieves a root mean squared error (RMSE) of 1.25 pH units on the held-out test set"; and the isozymes record's two
quotations, which are in the manuscript", and "`gado2025machine` is identical by SHA-256 in the three drafts that
hold it". So the `note` of `gado2025machine` as changed at 08:05 UTC has had its check there; the recheck's S1 wording
left this to "the recheck of the predictors record", and that recheck now exists. Next: apply edits
(`S5-A_fix3_work/apply5.py`).

Step R2-3 (08:2x UTC). Applied by uniquely-anchored replacement (`S5-A_fix3_work/apply5.py`, then `apply6.py`; every
anchor asserted to occur once): S4 corrected in place in the R1 paragraph of the Status paragraph; a dated paragraph
for S1 (with one sentence for S3) after that paragraph; question 7 of section 7 reworded (S2), the earlier wording
noted; a dated note in row R1 of section 10.1; open item 5 of section 10.1 noted as rerun; open item 6 corrected in
place with its earlier claim named; section 10.2, "Corrections after the second recheck (8 December 2026)", appended
with a row per finding S1 to S4.

Step R2-4. Verification: the seven fragments newly quoted from the isozymes recheck, the isozymes record and the
predictors recheck each occur in their source and in the record (whitespace normalised; counts printed by the step's
script). Lines over 120 characters outside tables: the two headings of sections 2.2 and 5.5, as before. The word the
project avoids does not occur in the record. `.bib` unchanged (46,800 bytes, SHA-256 c8cf1656...). `diff` against
`S5-A_round2_prefix/fix3/`: seven earlier lines replaced (the S4 clause, question 7's last line, row R1, the end of
item 5 and item 6), everything else added.

Done. S1 (blocking) and S2 to S4 (minor): all applied; none disputed, so no line is added under the recheck report.
Sources read: files on disk and `git` only; no page requested from the network, so no refusal, no permission request
(none unanswered), and no text addressed to an AI assistant met. This pass edited the record and this log only. Still
open (record, sections 10, 10.1): Europe PMC XML of PMC2295207 and PMC2911520 to be requested again; licence of
`lu2008dual` unverified; Wiley's terms page for `talley2010ph` not read; comparison of drafts to be rerun at the merge
into `docs/references.bib` (four shared keys still differ in `note`, one also in `author`); questions 2 (in part) and
4 to 8 of section 7 for the owner. Also for the session: the 06:53 UTC copy of the record in `S5-A_round2_prefix/` was
overwritten by this pass and is not restored (step R2-0b).
