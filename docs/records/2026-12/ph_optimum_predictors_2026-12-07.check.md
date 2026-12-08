# Check of the record `ph_optimum_predictors_2026-12-07.md` (8 December 2026)

Independent check on Fable 5.2 (`claude-fable-5-2`), pass S5, 8 December 2026. This pass did not write the record
and did not edit it; nothing in the repository was changed. Log:
`S5_records_1207_checks_and_identifiability_record.progress.md` in the session's scratch directory
(`fable_queue_1208/`); scripts and fetched pages in `fable_queue_1208/S5_work/` (pages under `pages_C/`, each with
address, time and SHA-256; two shallow clones under `clones/`). Article records are according to PubMed (the PubMed
connector) and Europe PMC; DOIs are in the record's section 8.

## Verdict

**Holds with corrections.** The six corrections (C1 to C6), the two smaller points and the six missed items (M1 to
M6) of the check of 7 December are applied where the record's tables say; nothing that check rejected survives;
every item marked "(added by the check of 7 December 2026)" is in that check's report or, for the two the record
names itself, in its log. Every number this check recomputed from the authors' files reproduces. Nine corrections
follow; C-2 (two licences that were unverified are now read), C-3 (a text the record says could not be saved is now
saved and confirmed) and C-4 (the count of six in 28) are the ones a reader needs. None changes a finding.

## What was re-read and how

- **The record whole (650 lines) and the check report**; the record's own account of the repository state (it was
  written while `6c70cdfa` and `12b44b32` landed, and says in section 0.1 what they change) is right: both commits
  are on `main`, and the quotations of row 9.135 at `f79c98c4` are in the row there word for word
  (`compartment_ph.py` line 32 holds the weight's form).
- **Quotations**, by this pass's own search (71 passages of 20 characters or more, with the record's stated
  plain-character conventions applied to the sources): every quotation from a Europe PMC text saved by the pass
  (`ph_optimum_1207/pages/C/`), from the Zenodo pages, the repositories' files and the Crossref records is found
  word for word. Those not found by the search were read one by one:
  - `zaretckii2024approaching`, "mean absolute errors of >= 1.4 for optimal pH data sets and no correlation": the
    saved text has "≥1.4" and continues "in terms of Spearman’s rank correlation coefficients", as the record says;
  - `zhou2026caution`: see C-3; `talley2010ph`: the three quotations are in the full text read again through the
    PubMed connector on 8 December 2026 (PMC2911520), word for word;
  - `gado2025machine`: nine quotations rest on the Consensus text, of which no copy exists; see C-5;
  - the remainder are the passes' own phrases, the commit message of `6c70cdfa` and a heading of CLAUDE.md, all as
    quoted.
- **Numbers recomputed on 8 December 2026 from the CatOpt repository** (`ph_optimum_1207/pages/C_repos/CatOpt`,
  commit `b1484ef`; `data/input_data/test_pH.csv`, `train_pH.csv` and the four files of `data/comparison/`), with a
  script of this pass and not the passes' scripts: 1,971 test and 7,884 training rows; training mean 7.215; 24 test
  sequences identical to a training sequence; overall RMSE 0.895 (EpHod), 0.850 (OphPred), 0.881 (Seq2pHopt), 0.837
  (CatOpt); for a measured optimum below 6 (n = 218) 1.340, 1.332, 1.407, 1.320 and above 8 (n = 285) 1.180, 1.393,
  1.375, 1.189; in 6 to 8 (n = 1,468) 0.734, 0.575, 0.618, 0.638 against 0.584 for the constant 7.21; constant
  overall 1.155; slopes of measured on predicted 0.75, 1.08, 0.97, 0.90; for a prediction below 5, n and RMSE 87 and
  1.31, 31 and 0.95, 36 and 1.03, 56 and 0.91; for a prediction of 7 to 8, 1,102 and 0.76, 1,400 and 0.78, 1,258 and
  0.80, 1,247 and 0.75; 77 to 81 per cent within 1.0; human test rows 133 (mean 7.40, sample SD 0.76; 3 below 6, 118
  in 6 to 8, 12 above 8), 626 human training rows; 42 of 133 human values (32 per cent) and 439 of 1,971 (22 per
  cent) exactly 7.4 or 7.5. Every one agrees with the record. Not recomputed here: the other rows of the tables of
  sections 3.3 and 3.4, the within-protein spread on the OphPred extract, and the three named human rows.
- **Arithmetic**: seven cells of the weight table of section 4.1, the implied SD of 1.154 and the "22-28%" of
  section 3.2: right.
- **Licences in the clones**: `EpHod/LICENSE` "The MIT License ... Copyright (c) 2023, Japheth Gado, National
  Renewable Energy Laboratory." (commit `e823cd2`); `CatOpt/LICENSE` "GNU GENERAL PUBLIC LICENSE Version 3, 29 June
  2007" (`b1484ef`); `pHoptNN/LICENSE` "MIT License Copyright (c) 2025 Rajarshi SinhaRoy" (`137effb`);
  `optimalPh/README.md` "This project is available under the PolyForm Noncommercial license." (`e838ee4`).
  `EpHod/ephod/run.py` lines 223 to 227 truncate at 1,022 residues as the record says. The cost sentence is in
  `README.rst` (line 31), not a file named README.
- **The bibliography draft** (27 entries): the 21 PubMed entries agree with Europe PMC records fetched for this pass
  on every field compared (title, journal, year, volume, issue, pages, DOI, PMCID, authors' family names). The saved
  Crossref and OpenAlex records agree for `wang2025deepph` (ACM-BCB, 12 October 2025, proceedings-article),
  `song2026asphopt` (13 March 2026), `yan2019predicting` and `gado2025machine`. Every key cited has an entry and
  every entry is cited; no key collides with `docs/references.bib` at `origin/main` (`5a6cd996`).
- **The two preprints**, through the bioRxiv connector, 8 December 2026: `gao2026enzoracle` (doi
  10.64898/2026.06.02.729708), version 1, posted 6 June 2026, published DOI "NA", abstract "0.781 for pHopt";
  `hu2026acenet` (doi 10.64898/2026.03.11.711222), version 1, posted 14 March 2026, published DOI "NA", a model of
  the minimum active pH. Both are within 18 months, both are cited with "not peer reviewed" beside them, the recheck
  dates (6 December 2027, 14 September 2027) are right, and nothing rests on either.

## Corrections (proposed text; the record is not edited by this check)

**C-1. Section 0.1's paragraph on "what the later commit changes" was read at `12b44b32`; `main` has moved.** At
`5a6cd996` (read 8 December 2026) the row also rules that the compartments averaged for the starting value are the
protein's sourced localisation, with Human-GEM's placements only where no source localises it ("sourced localization
is fine", "3 yes"), and that the width's start and bounds wait for the curation pass ("4 wait for the curation
pass"). The row names no predictor. Proposed: add those two clauses and "(read again at `5a6cd996` on 8 December
2026; the row does not mention a predictor)". Section 6, question 1: replace "Against the row as it stands at
`12b44b32`" with "Against the row as it stands at `5a6cd996`", and add after the six questions: "Marked 8 December
2026 against row 9.135 at `5a6cd996`: none of the six is ruled there. The row's fallbacks (another species, then a
learned pair starting at the mean resting pH) leave a predictor no place unless the owner gives it one." These marks
repeat the row and rule nothing.

**C-2. Two code licences the record calls unverified were read on 8 December 2026.**
- Seq2pHopt: `github.com/SizheQiu/Seq2Topt`, shallow clone at commit `4753678`, file `LICENSE`: "GNU GENERAL PUBLIC
  LICENSE Version 3, 29 June 2007". So GPL-3.0, as CatOpt.
- Venus-DREAM: `github.com/zhangliang-sys/Venus-DREAM`, shallow clone at commit `6ca05cf`: the README says "This
  project is licensed under the MIT License - see the LICENSE file for details.", and the repository holds no
  LICENSE file. So MIT by the README's statement only; the licence text itself is absent.
- pHoptNN's data deposit (`zenodo.org/records/18405148`, read 8 December 2026, saved under `pages_C/`): under
  "Rights" the record page lists three licences, "Creative Commons Attribution 4.0 International", "Apache License
  2.0" and "MIT License", without saying on that page which file each covers.
- OpHReda: still unverified; no repository address was read by any pass, this one included.
Proposed: change the three cells of the table of section 1.1, section 5 point 1 ("The licences of Seq2pHopt,
Venus-DREAM and OpHReda are **unverified**" becomes "Seq2pHopt is GPL-3.0; Venus-DREAM's README says MIT and its
repository holds no licence file; OpHReda's is **unverified**"), section 6 point 2 ("data licence not read" for
pHoptNN becomes "its data deposit lists CC BY 4.0, Apache 2.0 and MIT") and the third bullet of section 7.

**C-3. `zhou2026caution` can be saved, and is.** The Status paragraph lists it among four texts that "could not be
saved to disk". Europe PMC served the full-text XML of PMC13619333 on 8 December 2026
(`fable_queue_1208/S5_work/pages_C/bd8cdae697b748b7.txt`, with its address, time and SHA-256). It opens "To the
Editor," and holds both quotations word for word, with "(≥ 11.5 or ≤ 2.5)" where the record writes "(>= 11.5 or
<= 2.5)"; so the inequality signs the record calls "presumably ... (not spot-checked)" are confirmed. Between the
two sentences the record joins with "[...]" the source has only "for experimental evidence from published
literature." Its licence: "This is an Open Access article distributed under the terms of the Creative Commons
Attribution License (https://creativecommons.org/licenses/by/4.0/), which permits unrestricted reuse, distribution,
and reproduction in any medium, provided the original work is properly cited". Proposed: move `zhou2026caution` out
of the list of unsaved texts, name the saved file, and replace "presumably for the inequality signs (not
spot-checked)" with "for the inequality signs (confirmed on the letter's Europe PMC text by the check of 8 December
2026)".

**C-4. The count "six in 28" is cited on two works of undetermined review and nothing else.** The record says so
itself (section 0.5, point 1) and asks the owner (section 6, question 6), but it still states the count in sections
2, 3.3 and 5. The standing rule ("anything citing it has to also cite something else"; a work of undetermined review
is not the second source for another) does not provide for a flagged exception. Proposed, until the owner answers
question 6: where the count is used as a premise (section 3.3, "the extreme labels are where `zhou2026caution` found
six errors in 28"; section 5, point 5, "errors at the extremes that the dataset's users confirm"), reword to "the
extreme labels are where two published letters of undetermined review report errors (section 2)", keeping the count
only in section 2, where the letters are described. This is a question of the rule's reach, which is the owner's;
see the questions below.

**C-5. `gado2025machine`: what was tried for the typeset wording.** The publisher's article page
(`www.nature.com/articles/s42256-025-01026-6`) is disallowed by the site's robots file for automated readers
(requested 8 December 2026; a refusal, respected). Europe PMC holds the preprint (PPR679815, bioRxiv, 2023) and its
full-text XML answered HTTP 500 (transient). So the first item of "Not confirmed" stands, and no copy of the text the
nine quotations rest on exists on disk. Proposed addition to section 7: "Requested again on 8 December 2026 by the
check of this record: the publisher's page is closed to automated readers by its robots file; the address for the
owner to open is https://doi.org/10.1038/s42256-025-01026-6."

**C-6. Section 3.1, "Either the text or the files are mislabelled; the check could not tell which."** This check can
narrow it. The CatOpt and Seq2pHopt prediction files carry each test sequence, and each row matches
`test_pH.csv` row for row by sequence (all 1,971); the EpHod and OphPred files carry no sequence but reproduce their
published overall RMSE to three decimals in the same row order. So the figures by measured range are what the
authors' files give for those ranges, and the paper's two sentences have the ranges exchanged unless the paper
computed them on other files. Proposed: replace the sentence with "The prediction files match the test set row for
row (checked by sequence for CatOpt and Seq2pHopt on 8 December 2026), so the likelier error is in the paper's text;
this is an inference, not something the authors state."

**C-7. Two small inconsistencies of number.** (a) The constant guess's RMSE is "1.15" in section 0.2 and 3.2 and
"1.16" in the table of section 3.3; it is 1.155 (training mean 7.215). (b) Section 5, point 4, "about 1.0-1.3 for
predictions below 6 or above 9": the table of section 3.4 gives 0.89 to 1.31 below 6, and 0.92 to 1.39 at 9 and
above on 9 to 36 enzymes per model (one model has a single enzyme). Proposed: "about 0.9 to 1.3 for predictions
below 6, and 0.9 to 1.4 on very few enzymes for predictions of 9 and above".

**C-8. The bibliography draft and the sibling drafts.** `sinharoy2026predicting` is in this draft and in that of
`ph_optimum_isozymes_and_brenda_2026-12-07.bib` with different field form, and the Status sentence names only the
seven keys shared with the compartment-tracking draft. Proposed: one entry per key at merging, in this draft's form (see correction F7 of the
check of `ph_optimum_compartment_tracking_2026-12-07.md`), and "Seven of the 27 keys" becomes "Eight of the 27 keys
are also staged by a sibling record (seven by the compartment-tracking draft, `sinharoy2026predicting` by the
isozymes draft; five of the seven by both)".

**C-9. The clones are 1.6 GB and are not to be committed.** `ph_optimum_1207/pages/C_repos/` holds four shallow
clones (one of them with model data). The record names each repository with its commit, which is what a reader needs
to fetch them again by script; the Status paragraph's "to be moved with this record" should not be read as covering
them. Proposed: add "the clones are named by repository and commit and are not kept".

## What stays unconfirmed

1. That the typeset version of `gado2025machine` words each quoted sentence as the Consensus text does (C-5).
2. Which of CatOpt's text and files is wrong, as a statement of the authors (C-6 gives the likelier reading only).
3. pHoptNN's inference-time treatment of long sequences and its behaviour by pH range; OpHReda's licence.
4. The review status of `zhou2026caution`, `qiu2026response`, `zhou2026leveraging`, `yan2019predicting` and
   `song2026asphopt`, and whether `wang2025deepph` had programme-committee review. Europe PMC types the first two
   "letter" and the third "discussion", as the record says. Not pursued further by this check.
5. The texts of `gado2025machine` (Consensus), `talley2010ph` and `zhou2026leveraging` (connector) are still not on
   disk; the Talley quotations were read a third time.
6. The rows of the tables of sections 3.3 and 3.4 that this check did not recompute (listed above), and the
   within-protein spread.

## Questions for the owner that this check raises

1. The rule of 2 December 2026 on works of undetermined review: may a count that rests on two such works alone
   ("six of 28 extreme entries inconsistent") stay in a record when it is flagged as resting on them, or is it
   dropped until a refereed source or a check of the six entries carries it (C-4; the record's own question 6)?
2. Does a predictor have any place beside the fallbacks ruled on 7 December 2026 (C-1)? The record's options are a
   starting value or none; the row is silent.

## Lines added by the pass that applied this check (8 December 2026)

Added by the Fable pass (Fable 5.2) that applied C-1 to C-9 to the record; its log is
`ph_optimum_predictors_2026-12-07.fix.progress.md`. All nine corrections were found right on re-reading and are
applied (section 9 of the record). Two clauses are disputed, and one statement is completed; the text above is not
changed.

- **C-2, "without saying on that page which file each covers": disputed in part.** The saved page
  (`1cf9aeb231b79ff6.html`, `zenodo.org/records/18405148`, SHA-256 1cf9aeb2...c290; copied to
  `ph_optimum_predictors_2026-12-07_pages/`) has, in the deposit's description, a passage headed "Licensing": "This
  dataset integrates data from multiple sources. Please adhere to the respective licenses: UniProt Data: [CC BY
  4.0](https://www.uniprot.org/help/license) PDB Structures: [CC0 1.0 Universal](https://rcsb.org) AlphaFold2 Models:
  [CC BY 4.0](https://alphafold.ebi.ac.uk/) AlphaFold3 Models: [CC BY-NC-SA
  4.0](https://github.com/google-deepmind/alphafold3) (Non-Commercial, ShareAlike)". So the page does assign licences,
  by source and not by file, and one part of the deposit is non-commercial and share-alike, which the three licences
  under "Rights" do not show. It remains true that the page does not say which of its three files each of the three
  listed licences covers. The record's pHoptNN cell carries both.
- **C-9, the quotation "to be moved with this record": not in the record.** The record as it stood
  (`fable_queue_1208/S5-C_round2_prefix/`) does not hold that phrase; its Status paragraph says the saved pages "are
  in the session's scratch directory and not in the repository". The clause C-9 proposes is added all the same.
- **C-6, "the EpHod and OphPred files carry no sequence": completed.** `data/comparison/ephod_pred.csv` at `b1484efa`
  carries the UniProt accession in its first column, and it equals `test_pH.csv`'s `uniprot_id` on all 1,971 rows in
  order (`fix_recompute.py` and its output in the pages folder). Only the OphPred file carries a bare row index. This
  strengthens C-6.
- **C-5, Europe PMC's answer for PPR679815**: HTTP 500 twice more on 8 December 2026 (07:05 and 07:06 UTC) and a
  timeout at 07:10 UTC; Europe PMC's own record of that preprint is marked `"inEPMC":"N"` (the check's saved search,
  `61cc5fbbf1b16853.txt`), and a search for the article's DOI returns no record (`34724d9badf4a8f1.txt`).
