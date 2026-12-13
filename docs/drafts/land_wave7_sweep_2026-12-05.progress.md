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
- Committed: `da6b0df9` (this log, registered), `e813a1f6` (the 19 rows and their status entries).
- Diagrams. `experiments/check_study_sheet_diagrams.py` flags 11 diagrams and 10 passages. The doc
  (https://claude.ai/artifact/RzVm4LjdeHmzzdSyzJ5j65, slug `ca62724b-f293-4abd-8c07-651176a9d6de`, body
  `d9e8351f-e3f9`) read through the docs connector, read only: a `sinceRev` 232 view shows the prose at revision 232
  with nothing changed since, the revision `docs/study_sheet.md` was exported at, so stamps at 232 keep the copy
  current. Each flagged widget read (`engine` "widget"), each flagged passage read by its block id.
  `experiments/extract_study_sheet_reads.py --transcripts <this agent's transcript> --sources <the 11>`: every
  source "same" as `docs/study_sheet_figures/sources/<id>.jsx`, so no figure is rendered again. Checked:
  - `e14e5c78-5ab9` (planted checks; wave 7's two runner files and 9.159): wave 7's diff of
    `run_planted_head_checks.py` and `run_planted_module_readout_test.py` changes docstrings and the page writer only,
    nothing drawn. But the diagram is wrong: its "Dynamics check, item 40 (7): decided, not built (dashed)" box is the
    pilot whose planted-network half was built and run on 27 November 2026
    (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md`, `mechanistic_pathway_learning/models/exposure_ramp.py`,
    `experiments/run_exposure_ramp_pilot.py`); and checks A and B end "a rerun is ruled", where 9.159 now records the
    rerun built, run on 2 and 3 December and read. NOT STAMPED. (It does not list 9.153 among what it depicts.)
  - `d282955a-f81a` (seven stages, as built; 9.106, 9.117, 9.121): subtitle "As built: v5 drug graph of 5 Nov
    (49,834 nodes), before 9.112 and 9.117"; the last build is of 12 November (49,864 nodes) and carries the 9.117 and
    9.121 wiring. NOT STAMPED.
  - `64d7b2e6-81e2` (seven stages, as decided; 9.106, 9.117, 9.121, 9.153, 9.157): "Ruled 8 to 24 Nov, not built.
    Underlined: curated targets and curated labels", and "methylphenidate split (9.117)" among the not built; those
    are wired and in the v5 tables of 12 November. 9.153 and 9.157 hold (decided, not built on main). NOT STAMPED.
  - `a7538790-dcbd` (what the graph holds, as built; 9.106): "The v5 drug graph of 5 Nov 2026, 49,834 nodes,
    275,006 edges" and its per-relation counts; the last build is of 12 November (49,864, 275,194), whose
    per-relation counts the repository does not hold. NOT STAMPED.
  - `236f9823-56fb` (what the graph holds, as decided; 9.106): its solid part is the same 5 November graph ("Solid:
    built (the v5 drug graph of 5 Nov)", "allele (v5) built 5 Nov"). NOT STAMPED.
  - `713638b8-497a` (modules, as decided; 9.159): draws the head as ruled and not built; the rerun is not drawn.
    Holds. (Aside, not from this change: its subtitle says "head ruled 1 and 2 Dec (9.159)" while it draws 9.159
    (18), ruled 4 December.) Stamped.
  - `20cf5467-e80b`, `14499161-f021` (9.153, 9.157): item 40 and the root-finder drawn as decided, not built; the
    root-finder is on an unmerged branch and the ramp prototype is not wired into the encoder, so "not built" holds
    for main. `14499161-f021` gives 13,803 reactions "on the v5 drug graph of 5 Nov 2026", dated, and does not depict
    9.106. Stamped.
  - `098c9a09-8f0f`, `15dbd45a-f218` (9.153): the exposure-ramp steady states as decided. Hold. Stamped.
  - `88631e83-33d4` (9.132): "coded, not passed", the ratios read; nothing says item 37 is unbuilt. Holds. Stamped.
  - Passages `mtp7zsmsxgy.70`, `.14749`, `.20142`, `.11532`, `.13026` (9.153), `.14955`, `.20413`, `.13809` (9.157),
    `.28782` (both), `.36818` (9.106): each says items 37f and 40 or the root-finder are decided and not built, or
    describes seeding with no graph count. All hold. Stamped.
  Stamped at doc revision 232 (16 entries), first at `da6b0df9` and again after the decision commit so that each
  records `e813a1f6`. The five unstamped keep `tests/test_study_sheet_diagrams_current.py` failing until the doc is
  corrected (not by this pass: the doc is the owner's and was read only) and they are stamped.
- Committed: `99807250` (the 16 stamps and this log), `6e0d6a13` (the regenerated pages: status, decision history,
  amendment history, registered core, file index, docs index; the decision history now reads 373 versions of the
  log).
- Full suite at `6e0d6a13` (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`, 13 min 55 s):
  3241 passed, 51 skipped, 5 failed. The five failures are
  `tests/test_study_sheet_diagrams_current.py::test_the_diagram_was_checked_against_what_it_depicts_now` for the five
  diagrams left unstamped above (`236f9823-56fb`, `64d7b2e6-81e2`, `a7538790-dcbd`, `d282955a-f81a`,
  `e14e5c78-5ab9`), and nothing else. They pass once the doc is corrected and each is stamped; until then the branch
  does not meet the rule that a failing suite is not pushed. End of the pass; not pushed.

## Second part: the five diagrams (the owner: "yes, correct the five diagrams")

The coordinator relayed the owner's approval to correct the five diagrams left unstamped, changing only what was
reported wrong, with layout fixes allowed and `713638b8-497a`'s subtitle left alone; then the repository copy, the
stamps, the generators and the suite, not pushed.

- Rebase. `origin/main` fetched at `906ddf78` (14 commits past `8d0137fd`, none touching `docs/open_decisions.md`,
  `configs/decision_status.json` or `configs/study_sheet_diagrams.json`). The generated-pages commit dropped
  (`git rebase --onto 99807250 6e0d6a13`), then the branch rebased onto `906ddf78`. One conflict, the end of
  `configs/documentation_registry.json` in wave 7's commit, resolved by keeping both sides; wave 7's message now says
  "landed onto main" without the old base. The rest applied cleanly. After it the decision checker reports every
  open decision sorted, and the diagram guard flags the same five diagrams. The 16 stamps name `e813a1f6`, a hash
  from before the rebase; they are stamped again at the end. Next: the docs guide, then the five widgets.
- Docs guide read (`topic.editing`, `topic.diagram`, `topic.suggestions`): a widget takes no suggestion, so the
  corrections go in as plain edits (`draft-edit`, then `publish`), the owner having approved them. A `sinceRev` 232
  view of the doc shows nothing changed since 232.
- The edits drafted as exact code quotes (scratch `diagram_edits.py`) on the saved sources, rendered locally with the
  repository's harness and looked at. Text only, except: `e14e5c78-5ab9`'s pilot box goes from dashed to solid (its
  planted half is built and run) and gains one quiet line on its name row for the date and the timing half;
  `a7538790-dcbd` gains a second subtitle line, and everything under it moves down 16 (a `translate` group, viewBox
  632 to 648) because the new line otherwise sat on the protein-to-protein label (layout the edit caused). In
  `64d7b2e6-81e2` the subtitle's second "curated" is dropped so the line keeps inside the frame.
  Not changed, though now at odds with its corrected subtitle: `d282955a-f81a`'s stage 1 still reads "Drug targets:
  ChEMBL, GtoPdb" and stage 6 "Drug and monogenic", while the 12 November tables carry 9.117's and 9.121's curated
  targets and labels; that was not among what was reported wrong, so it is left for the owner. Next: the doc.
- The doc. Each widget's edits staged with `draft-edit` (every quote matched once; no diagnostics), the two with a
  layout risk (`64d7b2e6-81e2`, `a7538790-dcbd`) and `e14e5c78-5ab9` looked at through the connector's screenshot of
  the draft, then each published: `e14e5c78-5ab9` pub 4, `d282955a-f81a` pub 8, `a7538790-dcbd` pub 6,
  `236f9823-56fb` pub 12, `64d7b2e6-81e2` pub 15. Each read again after publishing (the Stop hook's condition), and
  each source as read is byte for byte the local draft. A widget publish does not move the prose revision: the doc
  is still at revision 232, the revision the copy was exported at.
- The copy. The prose view and the Markdown export read again at revision 232;
  `experiments/extract_study_sheet_reads.py` saved the five sources ("changed") and the view and export;
  `node scripts/study_sheet/render_figures.mjs` rendered `09d_planted_checks.png`, `01_pipeline.png`,
  `03_graph_as_built.png`, `04_graph_as_decided.png` and `01b_pipeline_as_decided.png`, each looked at;
  `experiments/build_study_sheet_copy.py` rewrote `docs/study_sheet.md` (only its export date moves, to 5 December).
- `configs/study_sheet_diagrams.json`: `9.153` added to what `e14e5c78-5ab9` depicts, and its title brought up to
  date (the rerun and the pilot's planted half built and run, the timing half waiting on the v5 rebuild). The five
  stamped at revision 232, and the 16 entries stamped earlier stamped again so that each names `a128d665`, a commit
  on this branch, not `e813a1f6` from before the rebase. The diagram checker reports every diagram and passage
  current; `tests/test_study_sheet_copy_current.py` and `tests/test_study_sheet_diagrams_current.py`: 74 passed.
  Next: commit, the generators, the full suite.
- Committed: `8b39f4fd` (the five diagrams' sources, figures, copy, registry and stamps, and this log), `13b8b6f2` (the
  regenerated pages: status, decision history at 373 versions, amendment history, registered core, file index, docs
  index).
- Full suite at `13b8b6f2` (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`, 7 min 47 s):
  3285 passed, 51 skipped, no failure. End of the pass; not pushed.

## Third part: three further lines (the owner: "yes, fix those two lines and the subtitle too")

The coordinator relayed the owner's approval: `d282955a-f81a`'s stage 1 and stage 6 lines to agree with its corrected
subtitle (the 12 November tables carry 9.117's and 9.121's curated targets and labels), and `713638b8-497a`'s
subtitle to read the head as ruled on 1, 2 and 4 December. Same procedure; before committing, rebase onto whatever
`origin/main` holds then (two commits, `70521085` and `8dc61f7f`, are about to land there). Next: the two widgets.
- `d282955a-f81a`: stage 1 "Metabolism: Human-GEM. Drug targets: ChEMBL, GtoPdb" -> "... ChEMBL, GtoPdb, curated";
  stage 6 "Drug and monogenic" -> "Drug, monogenic, curated labels" (the as-decided diagram's own words for that
  line). `713638b8-497a`: subtitle "head ruled 1 and 2 Dec (9.159)" -> "head ruled 1, 2 and 4 Dec (9.159)". Drafted
  locally, staged with `draft-edit`, looked at through the connector's screenshots, published (`d282955a-f81a` pub 9,
  `713638b8-497a` pub 21), read again: each source byte for byte the draft. No layout change was needed. Not
  changed, for the owner: `713638b8-497a`'s key line still reads "(adopted 30 Nov, head ruled 1 and 2 Dec)".
- The doc's prose still at revision 232. View and export read again, the two sources extracted, `01_pipeline.png`
  and `09b_modules_as_decided.png` rendered and looked at, `docs/study_sheet.md` rebuilt (unchanged). Both stamped
  at revision 232 (at `99840876`, which `origin/main` now holds); the checker reports everything current and the two
  study-sheet tests pass (74). Next: fetch `origin/main` again, commit on top of it, the generators, the suite.
- `origin/main` moved to `8dc61f7f` (the 9.161 (g) arm, `70521085`, and its pages). The fixes' commit rebased onto it
  unchanged (`15d4dd9a`), the generators rerun (`86812c89`), the checkers report everything current. Full suite at
  `86812c89`: 3299 passed, 51 skipped, no failure (10 min 32 s). End of the pass; not pushed.
- The key line too (the owner: "yes, fix the key line too"). `713638b8-497a`'s key "(adopted 30 Nov, head ruled 1 and 2
  Dec)" -> "(adopted 30 Nov, head ruled 1, 2 and 4 Dec)"; staged, looked at in the connector's screenshot, published
  (pub 22), read again, source saved; `09b_modules_as_decided.png` rendered and looked at (the line fits the frame);
  `docs/study_sheet.md` rebuilt (unchanged, revision 232); stamped at revision 232 at `4bc84e10`. Checker current;
  the two study-sheet tests pass (74). `origin/main` fetched: `86812c89`, under `4bc84e10`. Next: commit, the
  generators, the suite.
