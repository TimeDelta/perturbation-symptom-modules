# Check of the record `label_view_audit_9165_2026-12-07.md` (8 December 2026)

Independent check on Fable 5.2 (`claude-fable-5-2`), pass S5, 8 December 2026. This pass did not write the record
and did not edit it; nothing in the repository was changed, and row 9.165 was only read. Log:
`S5_records_1207_checks_and_identifiability_record.progress.md` in the session's scratch directory
(`fable_queue_1208/`); script (`qsearch.py`), the export of the repository at `f79c98c4` (`tree_f79c98c4/`, with
every commit message reachable from that commit) and two fetched index records (`pages_D/`) in
`fable_queue_1208/S5_work/`. No article was read; the one outside source is named under "The bibliography" below.

## Verdict

**Holds with corrections.** The record was read whole (618 lines; the three lists of sections 2 to 4, 45 entries,
after the searches below had been run). Every quotation is in the repository at `f79c98c4` word for word, the commit facts and line numbers tested are
right, the ten corrections and five missed items of the check of 7 December are applied where the record's tables
say, and **every absence claim holds as worded when the searches are run again on `origin/main` (`5a6cd996`)**.
Four small corrections follow. Nothing found bears on the closing of point (6) beyond what the record already puts
to the owner in its section 7.

## What was re-read and how

- **Quotations.** 140 passages of 20 characters or more stand between double quotation marks. 126 are in the
  repository's files or commit messages at `f79c98c4`, word for word (whitespace, backticks and emphasis markers
  normalised). The other 14 are the passes' own phrases or the brief's (for instance "No model was trained on real
  symptom labels after 9 October 2026", which correction C1 quotes in order to withdraw it); 13 of them are in the
  audit's report or its check, and the fourteenth is the marker "(added by the check of 7 December 2026)".
- **Commit facts** (`git log`, times in UTC): `e52b25a8` 7 December 2026 15:01, "Close 9.165 point (6): no choices
  were made with labels in view"; `9f574c91` 7 October 23:43; `1687e091` 7 October 00:12; `c2650fae` 17 October
  04:27; `d0b51894` and `f6985fc7` 6 October; `7bb18fd5` 10 October; `5c211d7e` 22 November 2026; `f79c98c4` has
  1,948 commits and is two commits after `ebd7f8a2`, the difference being nine files. All as the record says.
- **Line numbers at `f79c98c4`**: rows 4.6 (60), 9.35b (153), 9.59 (179), 9.82 (202), 9.90 (210), 9.92 (212), 9.104
  (224), 9.130 (250), 9.150 (252), 9.160 (270), 9.165 (275); research summary line 173 (the heading "Numbers retired
  on 27 October 2026") and line 377; prereg line 368 ("neither rule pick is applied") and lines 604-605 (the
  catatonia sentence). All right. The other line numbers of the lists were not tested one by one; each quotation
  they sit beside is in the file named.
- **The structure against the check of 7 December**: list 1 has 14 entries (the fourteenth marked as added), list 2
  has 10, list 3 has 21 (entries 13 to 21 marked as added); corrections C1 to C10 are visible where the table of
  section 0.3 puts them in sections 0.1, 0.2, 1, 1c, 5 and 6.
- **Row 9.165 on `main` now** (`5a6cd996`): point (6) reads as the record quotes it, "(**closed 7 December 2026:
  none**; the owner: "i didn't think there were any such choices", and "for point (6) just close as none")". The row
  does not name this record.

## The absence claims, searched again on `origin/main` (8 December 2026)

1. **"After the first-family pilots ... no trained model was scored on real symptom labels, and no training
   diagnostic was read for a choice, as far as the repository records" and "the last baseline-kind scoring is the
   leakage-only adversary of 14 October 2026."** Holds as worded. Searched: commit subjects on `main` since 9
   October 2026 12:00 UTC for auprc, auroc, pilot, trained, training run, development run, fold 0, epoch, score and
   baseline (189 match, 13 of them among the 65 commits after `f79c98c4`); the 13 are records of rulings, the
   root-finder's measurements on synthetic systems, and test 1 of decision 9.162, which the row defines as "method
   validity on planted worlds". No file added under `docs` or `experiments` after `f79c98c4` mentions AUPRC or
   AUROC. Every file under `docs/generated`, `docs/records/2026-11` and `docs/records/2026-12` that mentions either
   word and whose page was first generated after 10 October 2026 is the adversary page, a review, a design record,
   or a planted-world page or its reading, with one page the record does not name (item 4 below).
2. **"Training steps were taken on real tables after that, on about 10 October and on 17 October 2026, for timing
   only, with no validation and no score."** Holds: both passages of `docs/data_layer_rebuild.md` are quoted word
   for word, and `c2650fae` records step times and no score.
3. **"Neither [lockbox] was ever scored", with the check's qualifier that label counts of lockbox rows are on the
   record.** Holds as worded: both supporting sentences are in the files named; `runs/` is git-ignored (line 4 of
   `.gitignore`), so, as the record says, the claim rests on the repository's statements and not on run
   directories.
4. **A page neither pass names.** `docs/generated/special_population_carrier_signal.md` (generated 22 October 2026
   from `evidence_full_v3` and a published binding database; its history begins on 9 October 2026 with a commit
   titled "... carrier identity from the labels ...") reports an AUROC. That AUROC is of the binding protein named by
   the database (albumin against orosomucoid), not of a symptom prediction, so it is not a scoring of a model or a
   baseline on symptom labels and does not touch claims 1 to 3. It does read the label table of its date, so it
   belongs with list 3's kind (measurements made with the label tables open), where the record already says the
   list under-counts. What choice, if any, was taken from it was not traced by this check.

**Does anything found bear on "close as none"?** Nothing beyond what the record itself puts in section 7, question
1: the row says "none", and list 1 quotes the repository linking 14 choices to real-label scores or diagnostics of
October 2026. That is the record's finding, it is confirmed quotation by quotation, and it is already worded as a
question for the owner; this check adds no new case to it and proposes no change to the row.

## Corrections (proposed text; the record is not edited by this check)

**D1. Sections 1 and 5, "A membership file on v4 did exist on 11 October 2026 ... (commit `6d7d7d61`)".** The commit
is dated 12 October 2026 01:27 UTC (author and committer); 11 October is its date in the commit's own time zone.
The record gives its other commit times in UTC. Proposed: "existed by 12 October 2026 01:27 UTC (commit `6d7d7d61`;
11 October in the commit's own time zone)".

**D2. The Status paragraph should say that the row and the searches were read again.** Proposed addition after
"Line numbers below are those of `f79c98c4`.": "Read again on 8 December 2026 at `5a6cd996` by the check of this
record: row 9.165's point (6) is unchanged, and the searches of section 6 for a later scored run find none among the
65 commits since `f79c98c4`."

**D3. Section 6, add to "Not traced by either pass":** "`docs/generated/special_population_carrier_signal.md` (22
October 2026, read from `evidence_full_v3`): a measurement made with the label table open, found by the check of 8
December 2026; its AUROC is of the binding protein, not of a symptom prediction, and what was decided from it is
not traced."

**D4. The first paragraph's "about 110 quotations of the audit by exact substring".** This check counts 140
quoted passages of 20 characters or more in the record as it stands, 126 of them in the repository at `f79c98c4`.
No correction of substance; proposed: add "(the check of 8 December 2026 found 126 of the record's 140 quoted
passages in the repository at `f79c98c4` by its own search; the other 14 are the passes' own phrases)".

## The bibliography

The draft `.bib` holds no entry, rightly: no outside source was read. The one work named,
`field2007bootstrapping`, is in `docs/references.bib` on `main` (line 992). Checked on 8 December 2026 against
Crossref and OpenAlex (`api.crossref.org/works/10.1111/j.1467-9868.2007.00593.x` and the OpenAlex record of the same
DOI, saved under `pages_D/`): *Journal of the Royal Statistical Society Series B*, volume 69, issue 3, pages 369-390,
2007, type journal-article, as the entry has it. Two remarks on the existing entry, for the session and not for this
record: its authors' given names are written out ("Christopher A.", "Alan H.") where Crossref gives "C. A." and
"A. H." and OpenAlex "Chris Field" and "A. H. Welsh"; and its note does not name the indexes the fields were read
from, as the convention for a work outside PubMed asks. The paper was not read by this check either, and nothing in
the record rests on it.

## Licences

None is in question: the record quotes the repository only.

## What stays unconfirmed

1. The classing of each choice into list 1, 2 or 3 is the audit's and the check of 7 December's judgement of what
   the quoted passage links the choice to. This check read each entry and found none whose quotation fails to bear
   the class given, but it did not re-derive the classes from the sources' wider context; the record itself names
   one entry (list 3, entry 16) that "could as well sit in list 2".
2. The cells of tables 1a and 1b (fold counts, "18 configurations", "30 five-fold slice runs"), as the record says.
3. The "Status" line of every list 1 entry other than entry 5 (whether the choice is still in force after items 20
   to 40) rests on the audit alone, as the record says; this check did not derive them.
4. The line numbers inside the lists, other than those named above.
5. How `held_out_perturbations_v4.csv` was drawn; whether 50 swaps per edge is still the registered value; the
   review sentence about development models on the 20 October build (the record's section 6).

## Questions for the owner that this check raises

None new. The record's section 7, question 1, is the one that matters: row 9.165 (6) is closed as "none", and the
record lists 14 choices the repository's own words link to real-label scores of October 2026. Whether the row gains
a pointer to this record (its option (b)) is the owner's to say.

## Lines added by the pass that applied the corrections (Fable 5.2, 8 December 2026)

- **D3 and item 4 of the absence claims are disputed in part.** The page is real, neither pass had named it, and its
  AUROC is of the binding protein, as written above. But "It does read the label table of its date" and D3's "a
  measurement made with the label table open" do not hold as worded.
  `experiments/measure_special_population_carrier_signal.py` at `5a6cd996` (lines 145-147) reads two columns of
  `evidence_full_v3/evidence_records.parquet`, `perturbation_type` and `perturbation_label`, the second being the
  perturbation's name, and uses them only to count which of the study's compounds the binding database holds (the
  page: "**27 of this study's 154 drug perturbations have one**"); the first version of the script (commit
  `bd5e0725`, 9 October 2026, lines 120-121) reads the same two columns. No symptom, polarity or count of positives
  is read. The "labels" of the first commit's title are the database's carrier labels (the script's docstring: "labels
  each measurement with its major binding protein, so the direction can be scored against that label"). And "what was
  decided from it is not traced" can be traced: `docs/research_summary.md` line 333 (9 October 2026), "The
  special-population fraction unbound is a flag for which drugs to look up, not a source of carriage edges", cites
  the page. So the record names the page in section 6 with what it reads, and does not class it with list 3.
- **A count, not a finding.** For "13 of them among the 65 commits after `f79c98c4`" this pass counts 6 commits whose
  full message matches the ten words (`6afe38c1`, `df72484b`, `146583f2`, `2eacd2c6`, `2e11eb57`, `42f5312d`); the
  difference may be in how the search was run. Each of the six was read and none is a scored run on real labels, so
  the claim it supports holds, and the record's Status gives no count of matches.
- D1, D2 and D4 were confirmed and applied (the record's section 8).
