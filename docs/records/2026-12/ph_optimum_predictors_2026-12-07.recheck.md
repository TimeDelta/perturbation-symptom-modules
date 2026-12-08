# Recheck of `ph_optimum_predictors_2026-12-07.md` after its corrections

## Round 1, 8 December 2026

Independent verification on Fable 5.2 (`claude-fable-5-2`), item S5-C, 8 December 2026. This pass wrote neither the
record, nor its check, nor the corrections; it edited none of them. Log:
`ph_optimum_predictors_2026-12-07.recheck.progress.md` beside this file. My own script and the two pages I fetched
are in the session's scratch directory, `recheckC/` (`mine.py`; `pages/e71612034986ee59.txt` and
`pages/9abd662474c52cc8.txt`, each with address, time and SHA-256 in a `.json`). The decision log was read on
`origin/main` at `5a6cd996` (fetched in this pass; no later commit). No number here was measured on a graph build:
the figures are from the CatOpt repository's files at commit `b1484efa`.

### Verdict: fix

The nine corrections C-1 to C-9 are applied where section 9 says, and each claim they make about a source holds on
the source. The record rules nothing, quotes the owner's rulings word for word, and still answers its brief. Three
things remain that should be fixed before filing (B1 to B3); six smaller points follow. None changes a finding of
section 0.2.

### What was checked and holds

- **C-1 (row 9.135).** Every passage the new text quotes from the row at `5a6cd996` is in the row word for word:
  the four bold rulings with the owner's words ("curate per protein"; "starting value: mean pH across compartments in
  which it appears"; "sourced localization is fine", "3 yes"; "4 wait for the curation pass"), "first, the same
  protein measured in another species. Failing that, ...", the status cell's "the curation pass on Fable (measured
  optima, localisations and pH-curve widths per protein)" and "was not taken". No predictor of section 1 is named
  anywhere in the log. The marks after the six questions repeat the row and rule nothing; "the ruled fallbacks leave
  a predictor no place unless the owner gives it one" follows from the row and leaves the question with the owner.
  The section 4.1 note (the widths are not ruled bounds) is right.
- **C-2 (licences).** Seq2Topt clone at `47536787aebb...`, remote `github.com/SizheQiu/Seq2Topt`, one licence file,
  opening "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"; the copy in the pages folder is byte-identical.
  Venus-DREAM clone at `6ca05cf38d6e...`, 42 tracked files, the only licence file `baseline/EpHod/LICENSE`; README
  line 116 "This project is licensed under the MIT License - see the LICENSE file for details." The Zenodo page
  (SHA-256 equal to its `.json`) lists the three licences under Rights and holds the "Licensing" passage exactly as
  the record and the fixer's dispute line quote it, with "AlphaFold3 Models: [CC BY-NC-SA
  4.0](https://github.com/google-deepmind/alphafold3) (Non-Commercial, ShareAlike)". **The fixer's dispute of C-2 is right on the evidence.**
- **C-3 (the letter).** The saved Europe PMC XML of PMC13619333 (SHA-256 equal) has `article-type="letter"`, "To the
  Editor,", both quotations, the words behind "[...]", "(≥ 11.5 or ≤ 2.5)", the sentence's continuation "(Table 1),
  spanning the training, validation and test subsets", two rows marked "Testing" (A0A2Z5VGN0, Q97VS7) and the CC BY
  sentence.
- **C-4.** Sections 3.3 and 5 no longer use the count as a premise; it stands in sections 0.5 and 2 and in question
  6, each time marked as resting on the two letters alone. The never-cited-alone handling is otherwise unchanged.
- **C-5.** Europe PMC's search for the article's DOI: `hitCount` 0 (saved). The check's saved search for the preprint
  shows `"inEPMC":"N"`. PPR679815's full-text address answered HTTP 500 to me as well (07:42:24 UTC; transient).
- **C-6 and C-7, by a second script** (`recheckC/mine.py`, pandas, not the fixer's): 1,971 and 7,884 rows; training
  mean 7.2148; constant RMSE 1.1550; sequence match 1,971 for CatOpt and Seq2pHopt, accession match 1,971 for EpHod;
  measured below 6 (218) 1.340, 1.332, 1.407, 1.320; above 8 (285) 1.180, 1.393, 1.375, 1.189; every cell of the
  table of section 3.4. **The section 9 figures for predictions of 6 to 7 reproduce** (n = 330, 315, 378, 265; RMSE
  0.98, 1.08, 1.05, 1.03), so they are no longer from one script only. **The fixer's completion of C-6 (the EpHod
  file carries the accession) is right.**
- **C-8.** 27 entries; 7 keys shared with the compartment-tracking draft, 6 with the isozymes draft, 5 in both, none
  with the identifiability or curation drafts, none in `docs/references.bib` on `origin/main`. Every key cited has an
  entry and every entry is cited.
- **C-9.** "to be moved with this record" is not in the pre-fix copy; the fixer's line is right, and the clause is
  added. The clones are 1.6 GB.
- **Scope.** Nothing in the new text rules; no question is answered; the word the brief forbids does not occur.

### Blocking (fixable in the record and its draft)

**B1. One EpHod quotation is not in the peer-reviewed accepted manuscript, and a saved copy of that manuscript now
exists.** No pass tried OSTI. `https://www.osti.gov/api/v1/records?doi=10.1038/s42256-025-01026-6` gives OSTI ID
2566783, "article_type": "Accepted Manuscript", and `https://www.osti.gov/servlets/purl/2566783` served its text
(read with `experiments/read_public_page.py`, 8 December 2026, 07:43:32 UTC, SHA-256 9abd6624...2350). Each page
says "Pursuant to the DOE Public Access Plan, this document represents the authors' peer-reviewed, accepted
manuscript. The published version of the article is available from the relevant publisher." Eleven of the record's
twelve EpHod quotations are in it word for word. The twelfth, in section 2, is not: "this is largely dominated by
the abundant neutral pHopt values in the data". The manuscript has no "largely", "MAE" or "mean absolute"; on
OphPred it says "did not sufficiently address imbalances in the pHopt target data, resulting in predictions
dominated by neutral pH values with lower accuracy on sparse acidic and alkaline pH values, as is evidenced by lower
sample-weighted R2 scores compared to EpHod." Proposed: (a) mark that quotation in section 2 as found in the
Consensus text only and absent from the accepted manuscript, or replace it with the manuscript's sentence; (b) in
the Status paragraph, sections 1.1 (note on the EpHod text), 7 and 9, say that the accepted manuscript is saved,
that eleven quotations are confirmed on it, and that the typeset wording is still unconfirmed; (c) copy the two
saved pages into the record's pages folder. The manuscript states no reuse licence (only the US Government's
retained licence), which the record should say. Nothing in section 0.2 rests on the twelfth quotation.

**B2. Section 5, point 4, still says "about 0.8 RMSE for predictions near 7".** Section 9 itself reports, and this
pass reproduces, 0.98 to 1.08 for predictions of 6 to 7; 0.75 to 0.80 holds for 7 to 8 only. Section 6 was
corrected; section 5 was not. Section 9's sentence that the phrase is "in sections 0.2, 5 and 6" is no longer true
of 0.2 and 6. Proposed: "about 0.8 RMSE for predictions of 7 to 8, about 1.0 for predictions of 6 to 7"; add the
6-to-7 row to the table of section 3.4 as measured on 8 December 2026 and reproduced; and qualify the bullet "The
spread given a prediction is wider at the extremes", since predictions of 6 to 7 are as wide as those below 6.

**B3. The bibliography draft changed after the fix, and four of its notes contradict the record.** The draft is not
byte-identical to the pre-fix copy: the isozymes fix rewrote it at 07:16 UTC (settled entries for six shared keys, a
dated head comment). So:
- the Status sentence "where two drafts give one key different field forms, as for `sinharoy2026predicting`, the
  entry kept at merging is the one in this draft" is now untrue: that entry is byte-identical in both drafts, as are
  `gado2025machine`, `zaretckii2024approaching`, `talley2010ph`, `chan2009evidence` and `butor1995colocalization`
  across the three; only `qiu2026response` and `golyshina2006ph` still differ from their twins;
- section 9, C-8, "The bibliography draft itself is not changed" needs "by this pass; it was settled by the fix of
  the isozymes record at 07:16 UTC";
- C-2 and C-3 were never carried into the notes: `sinharoy2026predicting` ("the licence of its data deposit ... was
  not read"), `qiu2025seq2topt` ("Code licence NOT verified (the clone ... timed out)"), `zhang2025deep` ("Code
  licence not read.") and `zhou2026caution` ("the text could not be saved to disk"). These would enter
  `docs/references.bib` stating what the record corrected. Each needs a dated addition; for `sinharoy2026predicting`
  the same text goes into the isozymes draft so the two stay identical.

### Minor

1. Section 5, point 4: "0.9 to 1.4 on very few enzymes (36, 12, 9 and 1 per model)". The model with one enzyme
   (OphPred) is off by 1.58, outside the range, and the table of 3.4 gives it no RMSE. Say "36, 12 and 9; the fourth
   model has one".
2. Section 7 cites the preprint's `"inEPMC":"N"` from `61cc5fbbf1b16853.txt`, which is in the check's scratch folder
   and not in the record's pages folder.
3. Section 5 point 4 and question 1 still speak of "the seed width of 1.5" and "the 0.7 floor" without a pointer to
   the note of section 4.1 (question 3 has one).
4. OpHReda: its PubMed abstract (according to PubMed, PMID 40418030,
   [10.1021/acs.jcim.5c00526](https://doi.org/10.1021/acs.jcim.5c00526)) names no repository, so "unverified"
   stands. It reports "a 55% improvement in F1-score", which sits oddly with the record's single RMSE for it; not
   pursued.
5. The draft's note for `gado2025machine` quotes "RMSE of 1.25 pH units"; the accepted manuscript reads "a root
   mean squared error (RMSE) of 1.25 pH units".
6. Two lines over 120 characters (the title, and line 599) predate the fix.

### For the owner (unchanged, plus one)

The three questions the fixer lists stand: the "six of 28" count; a predictor's place beside the ruled fallbacks;
whether Venus-DREAM's README statement counts as a verified licence. Added by B1: whether a quotation found only in
the Consensus text, and absent from the accepted manuscript, may stay when marked so.

### Still unconfirmed

The typeset wording of `gado2025machine` (publisher's page refused by robots; the address for the owner is
https://doi.org/10.1038/s42256-025-01026-6); Europe PMC PPR679815 (HTTP 500 again, transient); which of CatOpt's
text and files is wrong, as the authors' statement; OpHReda's licence; which Zenodo licence covers which file; the
review status of the works section 7 lists. `talley2010ph` and `zhou2026leveraging` still have no saved copy.

No fetch-tool permission request was made. No page text addressed to an AI assistant was met.

## Round 2, 8 December 2026

Independent verification on Fable 5.2 (`claude-fable-5-2`), item S5-C, verification round 2. This pass wrote neither
the record, nor its checks, nor either set of corrections, and edited none of them. Log: the "Round 2" part of
`ph_optimum_predictors_2026-12-07.recheck.progress.md`. My scripts are in the session's scratch directory,
`fable_queue_1208/S5-C_recheck2_work/` (`q.py`, `n.py`, `bibdiff.py`). The text checked is everything that differs
from the copies taken before the second fix (`fable_queue_1208/S5-C_round2_prefix/`): the record, its bibliography
draft, and the two sibling drafts the fixer edited. The decision log was read on `origin/main`, fetched in this pass
and still at `5a6cd996`. No number here was measured on a graph build: the figures are from the CatOpt repository's
files at commit `b1484efa`, measured on 8 December 2026.

### Verdict: sound

B1, B2 and B3 and the six minor points of round 1 are resolved, and resolved correctly. Nothing blocking was found in
the new text. Two small slips and three notes follow. The fixer disputed nothing, and the check report is
byte-identical to its earlier copy.

### What was checked and holds

- **B1.** The two OSTI pages in the pages folder hash to the values in their `.json` files and to round 1's copies
  (9abd6624...2350, 100,740 bytes; e7161203...8279). On the manuscript, by my own search: the sentence section 2 now
  quotes ("did not sufficiently address imbalances in the pHopt target data, resulting in predictions dominated by
  neutral pH values with lower accuracy on sparse acidic and alkaline pH values, as is evidenced by lower
  sample-weighted R2 scores compared to EpHod") is there word for word, once; "Pursuant to the DOE Public Access
  Plan, this document represents the authors' peer-reviewed, accepted manuscript. The published version of the
  article is available from the relevant publisher." is on every page (22 times); the only occurrence of "license"
  is the US Government's retained licence, with "to publish or reproduce the published form of this work, or allow
  others to do so, for U.S. Government purposes" as quoted; "largely", "MAE" and "mean absolute" do not occur. The
  OSTI record holds `"journal_type":"AM"`, `"article_type":"Accepted Manuscript"`, report number NREL/JA-2800-94885
  and OSTI ID 2566783. The eleven quotations the new paragraph of section 1.1 lists by section add to eleven, and
  each is in the manuscript. The old wording stays in section 2 only as marked history that nothing rests on. The
  Status paragraph and sections 1.1, 7, 8 and 9 say the manuscript is saved, states no reuse licence, and leaves the
  typeset wording unconfirmed. No statement that `gado2025machine` has no saved copy is left unqualified.
- **B2, m1.** By a script of my own (pandas, rows joined on asserted accession or sequence equality): predictions of
  6 to 7 give n = 330, 315, 378, 265, mean measured 6.85, 6.56, 6.67, 6.57 (predicted 6.66, 6.60, 6.60, 6.56) and
  RMSE 0.98, 1.08, 1.05, 1.03; 7 to 8 gives 0.76, 0.78, 0.80, 0.75; below 6 pooled 1.16, 0.90, 1.01, 0.95; within 1.0
  of the prediction 66-70% for 6 to 7 and 83-85% for 7 to 8, and 77-81% over the whole test set ("roughly four times
  in five"); 9 and above 1.39 (36), 0.92 (9), 1.19 (12), and OphPred's single prediction (measured 8.0, predicted
  9.58). Every cell of the table of section 3.4, the new row included, matches. Section 0.2 point 3, section 3.4,
  section 5 point 4, question 1 of section 6 and the paragraph of section 9 agree with one another; "near 7" survives
  only where it is quoted as the earlier wording or used without a figure.
- **B3, m5.** The predictors draft differs from its earlier copy only by the dated head comment and by additions
  inside five notes; no field changed, 27 entries, braces balance, no unescaped special character in an edited note.
  Each addition holds on its saved file: Seq2Topt's LICENSE opening; Venus-DREAM's README line 116 and its 42-line
  file list with one licence file; the Zenodo page's three licences under Rights and its "Licensing" passage; the
  letter's Table 1 (six rows, two marked "Testing"); the manuscript's headline "achieves a root mean squared error
  (RMSE) of 1.25 pH units on the held-out test set"; and the isozymes record's two quotations, which are in the
  manuscript with reference numbers after "2022." and "entries.". `gado2025machine` is identical by SHA-256 in the
  three drafts that hold it and `sinharoy2026predicting` in two; the four other settled shared entries are identical
  as well; `qiu2026response` and `golyshina2006ph` differ from their twins in the note only, as the Status paragraph
  says. The key counts (seven, six, five in both, none with the other two) hold.
- **m2, m3, m4, m6.** `61cc5fbbf1b16853.txt` is in the pages folder, byte-identical to the check's copy, and shows
  PPR679815 with `"inEPMC":"N"`. The pointers to the note of section 4.1 are in section 5 point 4 and question 1.
  According to PubMed (PMID 40418030,
  [10.1021/acs.jcim.5c00526](https://doi.org/10.1021/acs.jcim.5c00526)), the OpHReda abstract holds "OpHReda
  achieves a 55% improvement in F1-score compared to that of state-of-the-art methods" word for word, gives no RMSE
  and names no repository, as the row now says. The only line over 120 characters outside tables is the title.
- **Rulings and scope.** Every passage the record quotes from row 9.135 is in the row at `5a6cd996` word for word;
  the row names no predictor. The new text rules nothing, answers no question of section 6, and the five items it
  leaves open are put as questions or as unconfirmed. The word the brief forbids does not occur. Peer-review
  handling is unchanged: the accepted manuscript is the peer-reviewed text of a journal article, and the preprint is
  not cited.

### Minor (none blocks filing)

1. Section 1.1, the EpHod row: "sixth minor point of the recheck" should read "fifth". The headline wording was
   round 1's fifth minor point; the sixth is line length. Section 9 (m5) and the draft's head comment have it right.
2. Section 7 ("answered HTTP 500 three times that day and then timed out (07:10 UTC") and item 4 of "Still open
   after the recheck's corrections" ("three HTTP 500 answers and a timeout") leave out round 1's own request of
   07:42:24 UTC, which was a fourth HTTP 500, after the timeout. Proposed: "HTTP 500 four times that day (the last at
   07:42 UTC) and one timeout (07:10 UTC)". All are transient; nothing rests on the count.
3. The record counts "twelve EpHod quotations"; the headline phrase now quoted in the EpHod row of section 1.1 is a
   thirteenth quoted passage. It is in the manuscript, so nothing is unconfirmed by it.

### Notes for the session that files the record

- The isozymes draft differs from the fixer's "as found" copy in one more entry, `brown1970asparaginase`. That edit
  is the isozymes record's own fix (file time 08:15 UTC, after this record's fixer finished at 08:05 to 08:06 UTC;
  lines 222-223 of that record's fix log), not this fixer's. The shared entries are still identical after it.
- The pages folder now holds the full text of the accepted manuscript, which states no reuse licence. Whether that
  file or only its address, time and SHA-256 goes into the public repository is left to the session and the owner,
  as the record says.
- The three unescaped percent signs in the isozymes draft are outside this record and were not checked here.

### For the owner (unchanged from the record)

The four questions stand as the record lists them: whether a quotation found only in the Consensus text may stay
when marked so; the "six of 28" count resting on two letters of undetermined review; whether a predictor has any
place beside the ruled fallbacks of row 9.135; whether Venus-DREAM's README statement counts as a verified licence.

### Still unconfirmed

The typeset wording of `gado2025machine` (publisher's page closed by robots; the address for the owner is
https://doi.org/10.1038/s42256-025-01026-6); which of CatOpt's text and files is mislabelled; OpHReda's licence and
what its F1 score measures; which Zenodo licence covers which file of the pHoptNN deposit; the review status of the
works section 7 lists. `talley2010ph` and `zhou2026leveraging` have no saved copy, and the Consensus text of
`gado2025machine` is not saved. This pass requested no page from the network; it read the PubMed record through the
connector and the saved copies on disk.

No fetch-tool permission request was made. No page text addressed to an AI assistant was met.
