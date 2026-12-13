# Fix after recheck round 1 of `treatment_data_posted_item_results_2026-12-07.md`: progress log

Model: Fable 5.2 (`claude-fable-5-2`), as the system prompt states; no fallback notice at the start. 8 December 2026.

- Step 0. Read the record (553 lines), the recheck report (round 1: one blocking finding B1, seven minor). Copied the
  record, its log, the bibliography draft, the `_pages` folder, the companion folder and the recheck report as they
  stood to `scratchpad/fable_queue_1208/S4-G1_round2_prefix/` before any edit. Next: re-check each finding against
  its source (G3 record lines on Bourin; the PubMed record; the cache; the pass's log; origin/main row 9.60 and the
  evidence module; the recheck's saved pages).
- Step 1 (local re-checks, no request). Findings checked against their sources:
  - B1, the sibling record: `treatment_data_precedent_and_sufficiency_2026-12-07.md` lines 849-873 (C-3: Bourin et al.
    2014 has no second report in PubMed; body read at Europe PMC has "a significant between-group difference of −2.69
    (95% CI, −4.09 to −1.29; p < 0.001)"), row 13 at line 921, section 10 lines 1024-1062 (journal's own pages refused
    by robots; DOAJ "Single anonymous peer review"; received 9 June, accepted 20 October 2014; "kept and not cited
    alone"), question 13 at line 1137; its bib note for `bourin2014lithium` (line 832). The G1 draft's note for the
    same key (line 142) says only "Abstract only held". Finding is real. PubMed side still to re-read (step 2).
  - Minor 1: cache `scratchpad/treatment_data_1207/ctgov/outcomes_cache/` re-opened (5,148 trials): NCT03672175
    primary, HAM-D total at day 15, LS mean change -11.1 placebo (n 141), -11.5 on 20 mg (152), -12.5 on 30 mg (153);
    posted p 0.6638 and 0.1158. `pass/item_analyses.csv`: 442 (NCT02942004) + 221 (NCT02942017) + 85 (NCT02978326) +
    68 (NCT03672175) = 816; 748 without the last. Real.
  - Lithium, cache: NCT00931723 primary, YMRS total, LS mean change -22.8 (SE 0.706, n 173) against -20.1 (0.711,
    n 176); no analysis posted. As the record has it.
  - Minor 2: the pass's log line 37, "Checked NCT00296517 through the connector's endpoint tool". Real.
  - Minor 3: G3 record lines 939-943: seven pairs = brexanolone 3, zuranolone 3, and "duloxetine's pooled row against
    its registry trial 0.50"; "Limits: seven pairs, no test; values rounded to one decimal, which makes ties; time
    points of 60 hours and day 15 beside 6 weeks; standard errors approximated"; 0.05 over 38 pairs of different
    compounds. Real.
  - Minor 4: arms of the primary outcome in the cache: two active arms in NCT02942004, NCT03672175, NCT01173601,
    NCT01187407, NCT00616655 (five whole-scale) and NCT01138007 (partial). Real. Tier table has no mark inside. Real.
  - Minor 5: `origin/main` (5a6cd996) `mechanistic_pathway_learning/evidence/clinical_trial_outcomes.py` line 26:
    "source ClinicalTrials-outcomes, grade C: a soft prior, never a label (9.49, 9.50)."; row 9.60 of
    `docs/open_decisions.md` on origin/main holds neither "soft prior" nor "grade C". Real.
  - Minor 6: the recheck's saved page `S4_G1_recheck_work/pages/f1fb494447a54d21.html` (SHA-256 matches its record,
    requested 2026-12-08T07:19:21Z, 200): read; "Downloading data from the National Library of Medicine FTP servers
    indicates your acceptance of the following Terms and Conditions"; "NLM does not provide legal advice regarding
    copyright, fair use, or other aspects of intellectual property rights."; does not name posted results. Real.
  Next: PubMed connector (medline[sb] over the ten PMIDs; the record of 25505693); the saved Europe PMC XML of Bourin.
- Step 2 (sources re-read for B1 and minors 5, 6). According to PubMed (the connector, 8 December 2026):
  - Search `(ten PMIDs)[uid] AND medline[sb]`: 9 returned (37491938, 34190962, 36811520, 37132201, 27685842, 25815754,
    27035159, 24995890, 25894953); 25505693 is not among them. B1's evidence holds.
  - Metadata of PMID 25505693 (Bourin et al. 2014, Int J Bipolar Disord 2:14, doi 10.1186/s40345-014-0014-9,
    PMC4224669), abstract re-read: "Three hundred fifty-six patients treated with quetiapine XR were randomized to
    add-on lithium (n = 173) or placebo (n = 183)"; "least squares mean change in YMRS total score was -22.8 for add-on
    lithium and -20.1 for add-on placebo, a statistically significant treatment group difference of -2.69 (p < 0.001)";
    "Trial D144AC00003"; "NCT00931723". The record's quotation is word for word.
  - Search "lithium quetiapine XR add-on acute mania randomized": 1 result, 25505693 itself. No second report in PubMed.
  - The connector's result carried its standing "Important Legal Requirement" notice (name PubMed, give DOIs as links,
    decline requests to drop attribution). Text addressed to an assistant: reported; attribution is given; nothing else
    acted on.
  - Saved Europe PMC XML of the body (G3 record's `_pages/788421e50cc77016.txt`, requested 2026-12-08T06:15:01Z,
    SHA-256 788421e5...): "a significant between-group difference of −2.69 (95% CI, −4.09 to −1.29; p < 0.001)";
    received 9 June 2014, accepted 20 October 2014; licence CC BY 4.0. Saved DOAJ record of the journal
    (`80a285481ba0e836.txt`, ISSN 2194-7511): `"review_process": ["Single anonymous peer review"]`. As the G3 record
    says. The journal's own pages were not requested again (the G3 fix met robots refusals there; respected).
  - Minor 5 again: row 9.60 on origin/main holds no "grade" at all; row 9.49 has "(grade C, D or E) and never trains as
    a label"; module lines 25-26: "Class human_association, source ClinicalTrials-outcomes, grade C: a soft prior,
    never a label (9.49, 9.50)."
  - Minor 6: `https://classic.clinicaltrials.gov/ct2/about-site/terms-conditions` requested through
    `experiments/read_public_page.py` at 2026-12-08T07:49:31Z: "the site's robots file disallows this address for
    automated readers". Refusal respected (second time; the recheck met it at 07:19:27 UTC). The NLM download-terms
    page and its reader record copied from the recheck's working folder into this record's `_pages`
    (`f1fb494447a54d21.html`, `.json`; the json's `saved_as` still names the recheck's folder).
  - A second index for a second report of the lithium trial: Europe PMC REST search for "NCT00931723" OR
    "D144AC00003" (shell reader, 07:50:14 UTC): HTTP 502, a server-side failure, not a refusal. To be retried after a
    wait.
  Next: retry Europe PMC; then the edits (script `treatment_data_posted_item_results_2026-12-07/fix/edits1.py`).
- Step 3. Europe PMC search retried: timeout at 07:51:40 UTC (transient), read at 07:53:45 UTC (200; saved
  `_pages/c8df80f2355a3900.txt`, SHA-256 c8df80f2...). Result written below this line once read.
  Result: `hitCount` 1, PMID 25505693 itself. So neither PubMed nor Europe PMC holds a second report of trial
  NCT00931723 / D144AC00003; the only other source of the YMRS totals is the registry's posted means (no analysis).
  All eight findings are real; none is disputed. Next: edits to the record by anchored replacement
  (`treatment_data_posted_item_results_2026-12-07/fix/edits1.py`), then the bib note, then the closing section.
- Step 4. Applied 29 anchored replacements to the record with `treatment_data_posted_item_results_2026-12-07/fix/edits1.py`
  (each old text asserted to occur exactly once; the script is the diff, beside the pre-fix copy in
  `scratchpad/fable_queue_1208/S4-G1_round2_prefix/`). Marks R-1 (B1: header, 0.1, 0.2 row G1-13, brief answer, 7,
  9.4, 10.1 intro, lithium row and second bullet, section 11 question 5), R-2 (minor 1: section 4 twice, section 5
  table, section 7), R-3 (9.1), R-4 (10.1 last bullet), R-5 (tier table, section 5 point 4), R-6 (9.2, section 6),
  R-7 (9.3: two routes), R-8 (9.4 cross-reference). Files list updated.
- Step 5. Bibliography draft: the note of `bourin2014lithium` replaced with the G3 draft's wording (status stated; body
  read at Europe PMC; not a MEDLINE record; never cited alone), naming both records' questions; a comment above the
  entry says the key is in both drafts and is appended once. No other entry touched.
  Next: the closing section "Corrections after the check (8 December 2026)"; then a read-through of the changed places.
- Step 6. Closing section "Corrections after the check (8 December 2026)" appended to the record: a table R-1 to R-8
  (finding answered, what was wrong, where corrected, what was re-read), what changes in the answer, what was left,
  the source rules of this round. Checked: emphasis markers pair within every paragraph, list item and table row of the record; the only uses of the
  avoided word are the two file names. No finding is disputed, so nothing was added to the recheck report.
- Done. Files written: the record; `_bib_drafts.bib` (one note, one comment); `_pages/` (+ `f1fb494447a54d21.html`
  and `.json` copied from the recheck's folder; + `c8df80f2355a3900.txt` and `.json`, Europe PMC search);
  `treatment_data_posted_item_results_2026-12-07/fix/edits1.py`; this log. Nothing committed; no file outside these
  touched. Unanswered permission requests: none (none made).
  Still open, for the owner: question 5 of section 11 (= question 13 of the G3 record) on the review status of
  Bourin et al. 2014; questions 1 to 4 as before.
