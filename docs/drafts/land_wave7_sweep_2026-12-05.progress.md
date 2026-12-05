# Landing code review wave 7 and the status-cell sweep, 5 December 2026: working log

Engineering pass on local branch `land-wave7-sweep-2026-12-05`, started from `origin/main` at `8d0137fd`. It lands
three things: code review wave 7 (branch `code-review-wave7-2026-12-05`, head `653940ad`), the status-cell sweep's
draft, log and registration (branch `status-cell-sweep-2026-12-05`, head `269d2813`, without its regenerated pages),
and the sweep's factual corrections (parts A1 and A2 of `docs/drafts/status_cell_sweep_2026-12-05.md`, and the two
claims noticed outside the cells: 9.132's "Nothing of it is built" and 9.36's 8 November "neither is built") to
`docs/open_decisions.md` and `configs/decision_status.json`. Each correction's evidence is checked on this branch
before the row is edited; part B, 9.122 and every change of a row's class are left to the owner. Then the study-sheet
diagrams the guard test flags are checked against the doc (read-only) and stamped, or left unstamped and reported.
Engineering only; no outside source is read. Not pushed: the session reviews and pushes.

## Log

- Branch `land-wave7-sweep-2026-12-05` created from `origin/main` at `8d0137fd`. Next: cherry-pick wave 7
  (`653940ad`).
- Wave 7 cherry-picked as `02d71db4`. The code files applied cleanly (main changed no code file since `f7daf230`
  but `experiments/generate_docs_index.py`, which merged); the six generated pages conflicted and main's copies were
  kept, to be regenerated at the end. The commit message says so in place of "the generated pages are regenerated".
  Wave 7's log (`docs/drafts/code_review_wave7_2026-12-05.progress.md`) read: diagram `e14e5c78-5ab9` is left
  unstamped for this pass. Next: the sweep.
- The sweep's `597df3ef` and `269d2813` cherry-picked as `f485a0ee` and `776c1979`; `4e1753ee` (its regenerated pages)
  not taken. One conflict, `configs/documentation_registry.json`, resolved by keeping both branches' entries. Since
  `f7daf230` main has not changed `docs/open_decisions.md` or `configs/decision_status.json`, so the sweep's anchors
  are main's. Next: the corrections, each checked first.
- **Ceiling.** `tests/test_decision_log_integrity.py` holds every line of the log at or under 19,000 characters, a
  ratchet that "Raising it is a decision to take knowingly". 9.158 is at 18,997 and 9.156 at 18,984, so neither
  correction fits (each adds over 100 characters with the dated note; 9.156's draft path alone is 52). Neither row is
  edited and the ceiling is not raised; both go to the report with their text. 9.159's corrected cell carries the
  rerun's facts, and 9.158's "rerun under 9.159" points to it, as 9.158 already defers to 9.159 for want of room.
- Evidence checked, each against the commit, file or page the sweep cites, on this branch:
  - 9.159: `805aca1f` (2 Dec 19:02, the script), `71b482f6` (347 fits), `0e9b7b83` (3 Dec, 776 fits),
    `docs/generated/planted_head_checks_rerun.md` stamped 2026-12-03 at `384dbcf`, the Fable reading (`76b0470e`)
    with its dated addition after the layer-1 rerun (`08344812`). Holds. Row (19) of 4 December ("the rerun still
    decides the form") was read: it names no second rerun.
  - 9.35: `2a288514` (27 Nov, its message: unreviewed, pushed at the owner's request, nine open definitions as
    required arguments, nothing run), `91c7f0e7` (M1 and M2), files present. Holds.
  - 9.36: `daef080a` (27 Nov, off by default, nothing run, type pairs and edges required). No later run of the
    channel in `docs/` or the log. `experiments/draw_held_out_set.py` reads `seen_reached_node_share` when a ceiling on
    it is given. Holds, and so does the 8 November addition's correction.
  - 9.22: `docs/records/2026-11/zero_coupling_receptors_2026-11-27.md` (`44c1d32d`, script `c1f810ef`): 10 of 253,
    8 with no G-alpha edge and 2 with binds edges only, on the filter's inputs, to be retaken on the v5 rebuild and
    after 9.99. Holds; the 8 and 2 added to the proposed wording, and "to be retaken" for "is retaken".
  - 9.28: the record (`264ff284`): the 23 documents fetched on 27 November and read on Fable on 28 November, with
    questions for the owner; "excluded_but_plausible" is in no code file. Holds; the proposed "read on Fable on 27 and
    28 November" corrected to "fetched on 27 November and read on Fable on 28 November".
  - 9.44: `docs/data_layer_rebuild.md`, rebuilds of 16 October (v4 evidence tables) and 12 November (every v5
    table); no record counts the 11 label-carrying drugs in them (`configs/curated_drug_targets.csv`'s 11 are other
    drugs). Holds; "has not been" and "is dated" put in the past tense in place, the rest inserted.
  - 9.51: `a7e46dfd` (16 Oct); `docs/generated/physiology_audit.md` stamped 2026-10-17 at `4642a07` on the v4 tables;
    `docs/generated/technology_audit.md` stamped 2026-10-16 from the working tree (it reads the suite and the code,
    not the tables); rows 9.52 to 9.56 are their findings; neither page regenerated since. Holds; the wording says
    which audit ran on the tables. Reason left as "the rebuild" (B7).
  - 9.134: `f96d985e` (28 Nov): `evaluation/sourcing_sample.py`, `experiments/draw_sourcing_sample.py`,
    `tests/test_sourcing_sample.py`, unreviewed, nothing run, item 38 (g)'s sample only. Holds.
  - 9.132's "Nothing of it is built": `2c3696d1` (27 Nov, 37d's two ratios; 37a (iii) and (v) member removals, the
    ANO rows still owed). Also found: `8ab3ba3c` (4 Dec, on main) builds 37b's cell classes under 9.155, the pituitary
    lineages apart (37b's region rule is on an unmerged branch only). The correction names both.
  - 9.156: the decision cell's Fable recheck (`ca855f79`) and the 19 entries
    (`docs/drafts/pineal_9_156_bib_entries_2026-11-28.md`, `0710d866`). Holds; not edited (ceiling).
  - 9.158: as 9.159. Holds; not edited (ceiling).
  - 9.58: `docs/drafts/amendment_fine_symptom_list_draft.md` (`44629815`, 27 Nov), registration waits for the owner;
    no literature-cache commit after `e9037887`. Holds.
  - 9.153: `docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md` (`d6375726`): planted half only, six results
    "Not as written" (the commit message), no tolerance or budget proposed, the timing half waits on the v5 rebuild.
    Holds; worded as the record's section 8 puts it.
  - 9.157: `origin/root-finder-9157-wip` at `7497271c`, merge base `eb6f7654`, 17 commits from `ebf4db96` (2 Dec) to
    the review fixes of 3 Dec, with `docs/drafts/root_finder_registration_draft.md`. Holds; held for the reason the
    brief gives.
  - 4.1: 37d's text (`docs/preregistration.md` l.2931ff.), `clamped_pool_edge_weights` in
    `graph/membrane_potential.py`, `membrane_potential_build` still `computed_from_the_pools`, 9.112's open switch,
    no magnesium-block code. Holds.
  - 9.47: `d829e13d` (16 Oct) and `tests/test_drug_name_resolution.py` l.42-50; no v5 recheck recorded. Holds.
  - 9.88, 9.106, 9.107: `docs/data_layer_rebuild.md`, the rebuild of 12 November on `452cadb0` (after `41598f41`):
    `graph_full_neuronal` and every variant below it; 49,864 / 275,194; still `computed_from_the_pools`. Holds.
  - 9.117, 9.121: the same section: the 9.117 and 9.121 wiring reaches the v5 table, tianeptine's curated rows
    dropped (9.117's dry run of 9 November found the drop); "the batched rebuild" is 1.2's (triage of 24 November,
    l.44-45). Holds; "the confirmatory tables" of the proposal not used, the cells keep "at the batched rebuild".
- Rows edited by `scratchpad/land/apply_edits.py` (each old text asserted to occur once in the file and in its row),
  each with "(corrected 5 December 2026 by the status sweep, `docs/drafts/status_cell_sweep_2026-12-05.md`)": 9.159,
  9.35 (two anchors), 9.36 (three: status, its owner quote, the 8 November addition), 9.22, 9.28, 9.44, 9.51, 9.134,
  9.132 (decision cell), 9.58, 9.153, 9.157, 4.1, 9.47, 9.88, 9.106, 9.107, 9.117, 9.121: 19 rows, the longest after
  the edit 15,629 characters (9.117). The word diff shows only the intended spans. `tests/test_decision_log_integrity.py`:
  9 passed.
- `experiments/check_decision_status.py`: `--set` with the class unchanged for the six with a proposed reason (9.159,
  9.36, 9.22, 9.28, 9.134, 9.153; 9.22's names 9.99 too, 9.134's dates the draft); `--stamp` for the other 13. No row
  opens with **nothing owed**. The checker then reports every open decision sorted. Next: commit, then the diagrams.
