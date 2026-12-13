# Recheck progress log: ph_optimum_predictors_2026-12-07 (round 1, 8 December 2026)

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Research proceeds.

- Step 1: listed the record, check, fix log, pages folder and pre-fix copies. Next: read the check report and the record.
- Step 2: read the check report (C-1 to C-9 and the fixer's added lines), the fix log (14 steps), the round-1 outcome
  file, and the full diff of the record against the pre-fix copy (`fable_queue_1208/S5-C_round2_prefix/`; 34
  replacements and section 9). FOUND: the `.bib` draft is NOT byte-identical to the pre-fix copy (the fixer said it
  was): it was rewritten at 07:16 UTC, after the fix closed at 07:11, with a head comment dated 8 December 2026
  saying six shared keys and `sinharoy2026predicting` were settled into one form across drafts (apparently by the
  sibling isozymes fix). To be checked against the record's statements about the draft. Next: row 9.135 on
  origin/main against every quotation of it in the new text.
- Step 3: origin/main is `5a6cd996` (fetched). Row 9.135 there (5,172 characters): every passage the new text quotes
  from it (the four bold rulings with the owner's words, "first, the same protein measured in another species. Failing
  that, ...", the status cell's "the curation pass on Fable (...)", "was not taken") is in the row word for word. No
  predictor name of section 1 occurs anywhere in the log; "predictor" occurs three times in other rows, unrelated.
- Step 4: saved pages in `ph_optimum_predictors_2026-12-07_pages/`: SHA-256 of the three saved pages recomputed and
  equal to their `.json`. Letter (PMC13619333 XML): article-type letter, "To the Editor,", both quotations, the words
  behind "[...]", "(≥ 11.5 or ≤ 2.5)", "(Table 1), spanning the training, validation and test subsets", two rows
  "Testing" (A0A2Z5VGN0, Q97VS7), CC BY sentence: all present. Zenodo page: "Licensing" passage word for word as the
  record and the dispute line quote it; three licences under Rights. Seq2Topt LICENSE opens GPL v3 29 June 2007.
  Venus-DREAM README line 116 as quoted; file list 42 lines, one licence file `baseline/EpHod/LICENSE`. Europe PMC
  DOI search hitCount 0. Next: rerun the recompute script and my own count; the .bib key counts.
- Step 5: clones confirmed: CatOpt HEAD b1484efa..., Seq2Topt HEAD 47536787... (remote github.com/SizheQiu/Seq2Topt,
  LICENSE the only licence file; the copy in the pages folder is byte-identical), Venus-DREAM HEAD 6ca05cf3...
  (42 tracked files, only `baseline/EpHod/LICENSE`; README copy byte-identical). Wrote my own script
  (scratch `recheckC/mine.py`, pandas; not the fixer's) on the CatOpt files: 1,971 / 7,884 rows; training mean
  7.2148; constant RMSE 1.1550; test SD 1.1545; sequence match 1,971 (CatOpt, Seq2pHopt), accession match 1,971
  (EpHod); measured <6 (218): 1.340/1.332/1.407/1.320; >8 (285): 1.180/1.393/1.375/1.189; predicted 6 to 7: n 330,
  315, 378, 265, RMSE 0.98, 1.08, 1.05, 1.03 (the fixer's section-9 figures reproduce, now by a second script);
  predicted 7 to 8: 0.76, 0.78, 0.80, 0.75; predicted >= 9: 1.39 (36), 1.58 (1, OphPred), 0.92 (9), 1.19 (12).
  NOTE: the single OphPred enzyme at >= 9 has error 1.58, outside the "0.9 to 1.4" the new text of section 5 point 4
  gives while counting "36, 12, 9 and 1 per model". To check against the table of 3.4. Next: read the record whole.
- Step 6: read the record whole (797 lines) with the diff. Candidate findings so far: (a) section 5 point 4 still
  says "about 0.8 RMSE for predictions near 7" while section 9 reports 0.98 to 1.08 for predictions of 6 to 7 (now
  reproduced by my script), and section 9 says the phrase is "in sections 0.2, 5 and 6" though after the fix only
  section 5 holds it; (b) "(36, 12, 9 and 1 per model)" beside "0.9 to 1.4": the model with one enzyme is off by
  1.58 and the table of 3.4 gives it no RMSE; (c) the `.bib` draft changed after the fix (07:16), so the Status
  sentence on `sinharoy2026predicting` ("different field forms ... the entry kept at merging is the one in this
  draft") and section 9's "The bibliography draft itself is not changed" need checking against the drafts as they
  are now. Next: the row 9.135 whole, the bib key counts, the brief.
- Step 7: row 9.135 read whole at `5a6cd996`; nothing in it bears on the record's questions beyond what the marks of
  section 6 say. Bibliography drafts as they stand now: this draft 27 entries, braces balanced, every key cited and
  every cited key present. Shared keys: 7 with the compartment-tracking draft, 6 with the isozymes draft (5 among the
  7), none with the identifiability or curation drafts, none in `docs/references.bib` on origin/main: the C-8 counts
  hold. BUT the three ph_optimum drafts were rewritten at 07:16 UTC by the isozymes fix (its log, steps 9 and after:
  "settled entries"): `sinharoy2026predicting` is now byte-identical in this draft and the isozymes draft, as are
  gado, zaretckii, talley, chan, butor across the three; only `qiu2026response` and `golyshina2006ph` still differ
  from their twins. So the record's Status sentence "where two drafts give one key different field forms, as for
  `sinharoy2026predicting`, the entry kept at merging is the one in this draft" and section 9's "The bibliography
  draft itself is not changed" no longer describe the drafts. ALSO: the draft's notes were not touched by C-2/C-3 and
  four now contradict the record: `sinharoy2026predicting` ("the licence of its data deposit ... was not read"),
  `qiu2025seq2topt` ("Code licence NOT verified (the clone ... timed out)"), `zhang2025deep` ("Code licence not
  read."), `zhou2026caution` ("the text could not be saved to disk"). Next: the brief; retries of transient sources;
  a second route for OpHReda's repository address and for EpHod's text.
- Step 8: (i) Europe PMC `PPR679815/fullTextXML` requested again 07:42:24 UTC: HTTP 500 (transient; fifth such answer
  today). (ii) OpHReda: PubMed record of PMID 40418030 read through the connector (according to PubMed; DOI
  10.1021/acs.jcim.5c00526): the abstract names no repository address; so "no repository address was read" stands for
  the abstract. (iii) NEW ROUTE for `gado2025machine` that no pass tried: OSTI (the first author's laboratory is a
  US national laboratory). `https://www.osti.gov/api/v1/records?doi=10.1038/s42256-025-01026-6` read with
  `experiments/read_public_page.py` at 07:43:17 UTC, saved scratch `recheckC/pages/e71612034986ee59.txt` (SHA-256
  e7161203...8279): OSTI ID 2566783, "article_type": "Accepted Manuscript", "journal_type": "AM", report number
  NREL/JA-2800-94885, full text link `https://www.osti.gov/servlets/purl/2566783`. Next: request that full text and
  test the record's EpHod quotations on it.
- Step 9: `https://www.osti.gov/servlets/purl/2566783` read with `experiments/read_public_page.py` at 07:43:32 UTC
  (HTTP 200, text, 100,740 bytes, SHA-256 9abd6624...2350; saved scratch `recheckC/pages/9abd662474c52cc8.txt` with
  its `.json`). It is the accepted manuscript of `gado2025machine`: every page carries "Pursuant to the DOE Public
  Access Plan, this document represents the authors' peer-reviewed, accepted manuscript. The published version of
  the article is available from the relevant publisher.", and its first page "Peer Review Information: Nature Machine
  Intelligence thanks Jiri Damborsky, Martin Lercher, and the other, anonymous, reviewer(s) for their contribution to
  the peer review of this work." No reuse licence is stated in it (only the US Government's retained licence).
  Tested the record's 12 EpHod quotations on it (own search, whitespace and quote marks normalised): 11 are there
  word for word (random selection of 1,971; the 999 subset; "was minimal ... less than 0.12 pH units"; "RMSE values
  ranged from 0.78 to 1.44 ... up to 2.48 pH units"; "Multiple pHopt entries ..."; the "assay at" clean set of 993;
  "EpHod exhibits similar performance ..."; "EpHod achieved better performance ..."; "little or no correlation
  between the isoelectric point and optimum pH"; "567 enzymes ... 0.17 ..."; "with more than 1,022 residues or fewer
  than 32 residues"). ONE IS NOT: "this is largely dominated by the abundant neutral pHopt values in the data"
  (section 2; the pass's log gives the sentence as "While the authors report improved mean absolute error compared to
  EpHod (0.6 vs. 0.7), we note that this is largely dominated by ..."). The accepted manuscript has neither "largely"
  nor "MAE" nor "mean absolute"; on OphPred it says instead "OphPred combined language model embeddings with
  traditional machine learning but did not sufficiently address imbalances in the pHopt target data, resulting in
  predictions dominated by neutral pH values with lower accuracy on sparse acidic and alkaline pH values, as is
  evidenced by lower sample-weighted R2 scores compared to EpHod." So that one quotation is in the Consensus text
  only and is absent from the peer-reviewed accepted manuscript; whether the typeset article has it is not known.
  Also: the bib note's "RMSE of 1.25 pH units" reads in the manuscript "a root mean squared error (RMSE) of 1.25 pH
  units". Next: write the report.
- Step 10: checked that "to be moved with this record" is absent from the pre-fix copy (0 occurrences), the clones
  are 1.6 GB, the two over-long lines predate the fix, and `61cc5fbbf1b16853.txt` (inEPMC N) exists only in the
  check's scratch folder. Wrote the report `ph_optimum_predictors_2026-12-07.recheck.md` (section "Round 1, 8
  December 2026"). Verdict: fix. Blocking B1 (one EpHod quotation absent from the OSTI accepted manuscript; the
  manuscript now saved in scratch `recheckC/pages/`), B2 (section 5 point 4 "near 7"), B3 (the `.bib` draft changed
  after the fix and four notes contradict the record). Six minor points. DONE. Nothing committed; no file written
  but the report and this log (and scratch files). Unanswered permission requests: none.

## Round 2, 8 December 2026

- Step R2-0: model stated by the system prompt: Fable 5.2 (`claude-fable-5-2`). Read the round 1 report and log. Next:
  diff the record, the draft and the sibling drafts against the prefix copies in scratch `S5-C_round2_prefix/`.
- Step R2-1: diffed the record against scratch `S5-C_round2_prefix/` (the copy before the second fix). All changed
  passages listed (Status, 0.2 point 3, 1.1 EpHod and OpHReda rows + dated paragraph, 2 first bullet, 3.4 table and
  bullet, 5 point 4, 6 question 1, 7, 8, 9). Next: test each against its source.
- Step R2-2 (B1): saved pages in the pages folder: `9abd662474c52cc8.txt` (OSTI purl 2566783, 100,740 bytes) and
  `e71612034986ee59.txt` (OSTI record) hash to the values in their `.json` and to round 1's. Own script (scratch
  `S5-C_recheck2_work/q.py`, quote marks and whitespace normalised) on the manuscript: the new OphPred sentence 1
  hit, word for word; "Pursuant to the DOE Public Access Plan ..." 22 hits; "to publish or reproduce the published
  form of this work, or allow others to do so, for U.S. Government purposes" 1 hit, the only "license" in the text;
  "achieves a root mean squared error (RMSE) of 1.25 pH units on the held-out test set" 1 hit; "largely", "MAE",
  "mean absolute" 0 hits. OSTI record: `"journal_type":"AM"`, `"article_type":"Accepted Manuscript"`,
  `"report_number":"NREL/JA-2800-94885"`, `"osti_id":"2566783"`: as the record says. m2: `61cc5fbbf1b16853.txt` is in
  the pages folder, byte-identical to the check's copy, PPR679815 `"inEPMC":"N"`. Next: B2 numbers by own script.
- Step R2-3 (B2, m1): own script (scratch `S5-C_recheck2_work/n.py`, pandas, rows joined by asserted accession or
  sequence equality, not the fixer's code) on the CatOpt clone at `b1484efa944369e2...` (scratch
  `ph_optimum_1207/pages/C_repos/CatOpt`), measured 8 December 2026, not on a graph build. Predictions of 6 to 7:
  n 330/315/378/265, measured 6.85/6.56/6.67/6.57, predicted 6.66/6.60/6.60/6.56, RMSE 0.982/1.077/1.050/1.028,
  within 1.0: 70.3/66.0/69.0/66.8%. 7 to 8: RMSE 0.759/0.776/0.799/0.754, within 1.0 83.1/84.2/83.1/85.1%. Below 6
  pooled 1.165/0.901/1.009/0.952. 9 and above: 36 (1.386), 1 (measured 8.00, predicted 9.58), 9 (0.918), 12 (1.189).
  Whole test set within 1.0: 77.2/80.2/79.0/80.6%. Every figure of the new text holds. Next: the bib drafts.
- Step R2-4 (B3, m5): entry-level diff of the three drafts against the copies in `S5-C_round2_prefix/` (own script,
  scratch `S5-C_recheck2_work/bibdiff.py`). Predictors draft: 27 entries, additions only, in the notes of
  `gado2025machine`, `qiu2025seq2topt`, `zhang2025deep`, `sinharoy2026predicting`, `zhou2026caution`, plus the head
  comment; no field changed. Each addition tested on the saved files: Zenodo page (Rights: the three licences; the
  "Licensing" passage word for word), Seq2Topt LICENSE head, Venus-DREAM README line 116 and file list (42 lines, one
  licence file, `baseline/EpHod/LICENSE`), the letter's XML (Table 1: six data rows, two "Testing"), the OSTI
  manuscript (the isozymes record's two quotations are in it, "2022.27" and "entries.80"). Braces balance in all
  three drafts; no unescaped special character in an edited note. Shared entries by SHA-256 of the entry:
  `gado2025machine` identical in three drafts, `sinharoy2026predicting` in two, `talley2010ph`, `chan2009evidence`,
  `butor1995colocalization`, `zaretckii2024approaching` in three; `qiu2026response` and `golyshina2006ph` differ from
  their twins in the note line only. Seven keys shared with the compartment draft, six with the isozymes draft, five
  in both, none with the identifiability or curation drafts. The isozymes draft also differs from its "as found"
  copy in `brown1970asparaginase`: that is the isozymes record's own fix (file time 08:15 UTC, its fix log lines
  222-223), after this record's fixer finished (08:05-08:06 UTC), not this record's fixer.
- Step R2-5 (m4): according to PubMed (connector, PMID 40418030, https://doi.org/10.1021/acs.jcim.5c00526), the
  OpHReda abstract holds "OpHReda achieves a 55% improvement in F1-score compared to that of state-of-the-art
  methods" word for word, gives no RMSE and names no repository; J Chem Inf Model 65(11):5411-5423. As the record
  says. No saved copy (connector).
- Step R2-6 (owner's rulings, scope): `git fetch`; `origin/main` is still `5a6cd996`. Every passage the record
  quotes from row 9.135 is in the row word for word (own search); "predictor" and the predictors' names do not occur
  in the log. The new text rules nothing and answers no question. The word the brief forbids: 0 occurrences. Lines
  over 120 characters outside tables: the title only. The check report is byte-identical to the pre-fix copy (nothing
  added under it). The eleven quotations the new paragraph of 1.1 enumerates by section add to eleven and each is in
  the manuscript by my search.
- Step R2-7: two slips found in the new text, both minor: (a) the EpHod row of section 1.1 says "sixth minor point
  of the recheck" for the headline wording; it is the fifth (the sixth is line length); (b) section 7 ("HTTP 500
  three times that day and then timed out") and item 4 of the new "Still open" list ("three HTTP 500 answers and a
  timeout") leave out round 1's own request of 07:42:24 UTC, a fourth HTTP 500 after the timeout. Wrote the report
  (section "Round 2, 8 December 2026" of `ph_optimum_predictors_2026-12-07.recheck.md`). Verdict: sound. DONE.
  Nothing committed; no file written but the report and this log (and scratch files in `S5-C_recheck2_work/`).
  Unanswered permission requests: none. No page text addressed to an AI assistant was met.
