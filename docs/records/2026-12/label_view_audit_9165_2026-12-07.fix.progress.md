# Progress log: corrections to `label_view_audit_9165_2026-12-07.md` after its check (8 December 2026)

Pass on Fable 5.2 (`claude-fable-5-2`, the model name my system prompt states), 8 December 2026.

1. Model read from the system prompt: Fable 5.2. Proceeding.
2. Read the check report `label_view_audit_9165_2026-12-07.check.md` whole: verdict "Holds with corrections", four
   corrections D1 to D4, none marked blocking; no question newly raised.
3. Copied the record, its `.bib`, its `.progress.md` and the check report as they stood to
   `fable_queue_1208/S5-D_round2_prefix/` in the session's scratch directory, before any edit.
   Next: read the record whole; re-check D1 to D4 against git and the files; read rows 9.135 and 9.165 on origin/main.
4. Read the record whole (618 lines) and its Corrections state: no section "Corrections after the check (8 December
   2026)" exists yet.
5. Rows on origin/main (`5a6cd996`, 65 commits after `f79c98c4`), saved under `fable_queue_1208/S5-D_fix_work/`
   (`open_decisions_5a6cd996.md`, `open_decisions_f79c98c4.md`, `row9165_now.txt`, `row9135_now.txt`):
   - Row 9.165 (line 275) is character for character the row of `f79c98c4`; point (6) reads "(**closed 7 December
     2026: none**; the owner: "i didn't think there were any such choices", and "for point (6) just close as
     none")". The record already quotes this. Status cell: "open: the cross-validation design, (1) to (5) and (7)".
   - Row 9.135 (line 256) grew from 1,867 to 5,172 characters (rulings of 7 December 2026 on the pH-optimum fallback,
     curation per protein, the starting value, the compartments). The record quotes nothing from 9.135; its section
     0.5 only names commits `6c70cdfa` and `12b44b32` as local to a worktree. Both are now ancestors of origin/main.
   - Rows changed since `f79c98c4`: 9.76, 9.81, 9.92, 9.97, 9.107, 9.112, 9.133, 9.135, 9.151, 9.154, 9.155, 9.157,
     9.162; new row 9.166. Row 9.104 unchanged (its (c) still open as quoted). Keyword search of every row for
     "label_view_audit", "labels in view", "swaps per edge", "held_out_perturbations_v4", "close as none": only 9.165.
   - Row 9.92: gained "Ruled 7 December 2026: a perturbation with no label-grade positive enters the perturbation set
     with its evidenced negatives alone" (amendment item 41, "not built"); the rebuild script now passes two of the
     flags to the v5 label selections (commit 7c203575, as the row says). The words the record quotes from the row
     ("built behind label-selection flags that are off by default") are still its heading.
   - `git diff --stat f79c98c4 origin/main` over prereg, research summary, runbook, experiment design, registered
     rules, data_layer_rebuild, module_health: only prereg (+194 lines: items 41, 42, item 14 (b) amended) and four
     lines of experiment_design changed; grep of the added lines for swap, lockbox, in view, AUPRC, AUROC, early
     stop: nothing that answers a question of the record's section 7.
   Finding: none of the record's section 7 questions (1 to 5) and none of its "not traced" items is ruled on
   origin/main. The only ruling on its subject is 9.165 (6), which the record already quotes as history.
6. D1 re-checked: `git log -1 6d7d7d61` gives author and committer date 2026-10-11T21:27:43-04:00, which is
   2026-10-12 01:27:43 UTC. `git show 6d7d7d61:docs/comparative_checks.md` line 16 holds the "Sides are read from
   ... held_out_perturbations_v4.csv" sentence (the page was `docs/comparative_checks.md` then; it moved to
   `docs/generated/` on 20 November 2026, commit `12f4923c`). D1 is real. The same date stands in the C4 row of the
   table of section 0.3.
7. D2 re-checked: 65 commits in `f79c98c4..origin/main`. Full commit messages searched for auprc, auroc, pilot,
   trained, training run, development run, fold 0, epoch, score, baseline: 6 commits match by my search (6afe38c1,
   df72484b, 146583f2, 2eacd2c6, 2e11eb57, 42f5312d), each read: page regenerations, the root-finder's measurements
   at untrained gains, and test 1 of 9.162 on planted worlds. None is a scored run on real labels. (The check counts
   13 of the 65; I count 6 with the same ten words; the conclusion is the same.) Of 18 files added under `docs` and
   `experiments` since `f79c98c4`, none mentions AUPRC or AUROC. D2 is real and is applied with my own counts.
8. D4 re-checked by running the check's own script (`S5_work/qsearch.py`) on the unedited copy against
   `S5_work/tree_f79c98c4`: "140 distinct quotations of 20+ characters; 14 not found". The 14 are phrases of the
   passes or the brief, one search pattern ("pilots (were|have been) rerun") and the marker "(added by the check of 7
   December 2026)". Reproduced; D4 is real (a note, no change of substance).
9. D3 re-checked against the script and the page (`git show origin/main:experiments/measure_special_population_
   carrier_signal.py`, saved in `S5-D_fix_work/`; page read at origin/main). The page is real and unnamed by the
   record, and its AUROC is of the carrier named by the binding database, as the check says. But the check's
   "It does read the label table of its date" and D3's "a measurement made with the label table open" do not hold
   as worded: the script reads two columns of `evidence_full_v3/evidence_records.parquet`, `perturbation_type` and
   `perturbation_label` (lines 145-147; lines 120-121 in the first version, commit `bd5e0725`, 9 October 2026), where
   `perturbation_label` is the perturbation's name, and uses them only to count which of the study's compounds the
   database holds ("27 of this study's 154 drug perturbations have one"). No symptom, polarity or count of positives
   is read. "from the labels" in the first commit's title is the database's carrier label ("labels each measurement
   with its major binding protein"). Also "what was decided from it is not traced" can be traced: research summary
   line 333 (9 October 2026; same line at `f79c98c4` and origin/main) records the choice, "The special-population
   fraction unbound is a flag for which drugs to look up, not a source of carriage edges", and cites the page.
   So D3 is applied in a corrected form (the page is named in section 6 with what it reads), and a line is added to
   the report under D3.
   Next: edit the record (D1 in sections 0.3, 1, 5; D2 in Status; D4 in the third paragraph; D3 in section 6; dated
   notes at 0.1, 0.5, 1c and section 7; the Corrections section), logging after each.
10. Registration between the two commits re-read for step 5: the first changed hunk is at line 1568 (not only at the
    end), so prereg line numbers above 1568 cited in the record sit lower at `5a6cd996`; they stay those of
    `f79c98c4`, as the record's Status says. Added lines (saved as `S5-D_fix_work/prereg_added.txt`): no match for
    swap, in view, AUPRC, AUROC, early stop, pilot; lockbox 2, held-out 5, validation 2, score 3, all statements that
    nothing was drawn or run, or item 41's account of scoring an added perturbation.
11. Edits applied to the record by `S5-D_fix_work/apply_edits.py` (each by a uniquely-anchored replacement, asserted
    to occur once):
    - D2: sentence added to the second paragraph of the Status.
    - D4: the check's count added to the third paragraph.
    - D1: section 1 second paragraph, section 5 fourth bullet, row C4 of the table in section 0.3.
    - D3 (corrected form): new last bullet of section 6.
    - Dated notes (8 December 2026): section 0.1 (row 9.165 unchanged at `5a6cd996`, quoted), section 0.5 (the two
      9.135 commits now on origin/main; the row's ruling quoted), section 1c (row 9.92's ruling of 7 December 2026
      quoted), section 7 (no question ruled).
    - New section 8, "Corrections after the check (8 December 2026)", with the table of D1 to D4, what was re-read,
      and the reading of the rows on origin/main.
    The diff against the prefix copy removes only the seven lines those replacements touch; nothing else of the
    text of 7 December changed. The record is now 704 lines.
12. Quotations re-verified with the check's script on the edited record against `S5_work/tree_f79c98c4` plus the
    files of origin/main the new notes quote (`S5-D_fix_work/corpus_main/`): 156 quoted passages, 11 not found: the
    ten phrases of the passes and the search pattern that were among the 14 before, and the script's own output line
    quoted in section 8. Every passage newly quoted from the repository is found word for word.
13. Lines added under the check report: D3 and item 4 disputed in part, with the evidence; the 6-against-13 count
    noted. The `.bib` draft is unchanged (no outside source read; no entry). No page was fetched, no licence relied
    on, no permission request made, no text addressed to an AI assistant met.
14. Done. Open for the owner: the record's section 7 as it stands (nothing in it ruled). Not done by this pass: the
    check's "What stays unconfirmed" items 1 to 5; mapping the record's prereg line numbers to `5a6cd996`.
