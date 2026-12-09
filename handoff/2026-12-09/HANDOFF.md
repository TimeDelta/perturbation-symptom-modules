# Handoff, 9 December 2026 (session 01RNHwqTkjjENH7yo98idnBU)

This branch (`backup/2026-12-09/handoff`) holds no code for `main`. It is a session's handoff, kept off `main` because
it describes session state. Read it, then work from the branches it names. `main` was at `8b0bd2ed` when it was
written.

## Branches (all on origin under `backup/2026-12-09/`)

- **`land-1209` (`afabdeec`)**: what was ready to land, not yet pushed to `main`. Above `8b0bd2ed`, oldest first:
  - the 15 cherry-picks of `job-37b-counts-1207` and `ph-controls-1207`, and `4b8ae477`, which re-dates their comments;
  - `b32d0ec7`: the readings the owner confirmed ("readings confirmed; push them"): rows 9.167 to 9.169 and the 6 to 8
    December answers;
  - `ff879d90`: 9.167 and 9.168 name the filed analyses;
  - `f5c3609b`: the filing of the scratch analyses and research passes (1,369 files);
  - `c77f77fb`: decision 9.170, ruled by the owner, with its pointers in 9.167 and 9.168;
  - five commits of `prep1209/negatives-only-36b` (decision 9.92's item 41, built in the loader), reviewed READY. Row
    9.92 was merged word by word with the readings' changes; the branch's commit `6ab56fae` and its revert `4714cdd0`
    were left out, since together they change nothing;
  - the four 9.80 (a) commits of `prep1209/contraction-coupling` (the switch, off by default) and `afabdeec` (its help
    text). That commit's message lists the statements on `main` about the max-norm contraction that are known to be
    stale.
- **`int-1209` (`6bb1523c`)**: `land-1209` plus one commit, `6bb1523c`, the 37b count step reworked to count the v5
  job's final graphs alone. It is **not reviewed**: the integration workflow was stopped there to save usage.
- `prep1209/contraction-coupling` (`ab28cb3b`): its contraction-comment commits are **not to land**. The owner ruled on
  9 December 2026 that the clamp and divisor go with saturation in v5 and that the comments are rewritten then. Only
  its 9.80 (a) commits landed, in `land-1209`.
- The four held branches, which the owner said to land on 9 December 2026 ("Yes, land them"):
  - `worktree-agent-abd4b2171043eaba3` (37a, `2605bdda`);
  - `hpa-scaling-9155` (`b1073f94`);
  - `d5-brain-flag-1208` (`e2c68efd`, decision 9.169; the readings' version with D5 landed is `land-1209-with-d5-held`
    `57e44122`, under backup/2026-12-08 or locally);
  - `item37b-ready` (`9aa2b720`).

  What each owes is in `check.md` (B4, B5, B7, B8) and `plan.md` (section 4). The workflow that integrates them in
  order, each step reviewed, is `integrate-held-branches-1209-wf_c4fc87f8-088.js`. Restart it on a fresh `int-1209`
  from the tip above, with the first step dropped, after the count-step commit has been reviewed.

## The owner's rulings of 9 December 2026, not yet recorded

The owner: "just push them without my check". Record them without showing them first:

- **Row 9.171**: the draft is `row_9_171.txt`. Take the next free id by CLAUDE.md's command. Its status cell is
  `STATUS_PLACEHOLDER`; write it from what has landed. If everything lands, it reads: "ruled 9 December 2026; (2), (3)
  and (4) built on `main` 9 December 2026; (1) owed in the v5 build with 37f's saturation; open: 9.80 (a)'s place once
  9.167 is built (the session's view in (2), not ruled)". Its class is "session".
- **Pointers**, each a dated addition by anchored replacement:
  - in 9.157's status cell: the clamp and divisor go in the v5 build with the saturation commit, and the v5 rebuild no
    longer isolates item 37's effects (9.171 (1));
  - in 9.80's status cell: kept, 9.171 (2);
  - in item 37b of `docs/preregistration.md`, after the two "Added 9 December 2026" notes (the owner's "isolate 37b" and
    "option a"): those two are superseded; the counts are taken on the rebuilt v5 graphs alone, with no 'before'
    build (the owner: "Count on v5 only"; 9.171 (3)).

  Two commits: the decision log first, then the regenerated pages.

## Before `main` can take `land-1209`

1. **Study sheet.** With both prepared branches applied, 35 entries were flagged. Their manifest is
   `flagged_manifest.json`; the drop of the contraction comments does not change the list.
   - A check-and-verify workflow (`study-sheet-check-1209-wf_2059197d-436.js`) returned the five groups' checks and
     three groups' verifications (`study_sheet_check/`, 00-04 checks, 05-07 verified). Groups g4 and g5 still need
     their verification.
   - Apply the verified edits in the doc, then read, render, export and stamp each entry by
     `docs/documentation_process.md` lines 203-219. Reads must be in the main session's transcript.
   - Also correct the following in the doc:
     - `docs/study_sheet.md` line 315 ("After the sweep, 9.80 has four options"), stale since the ruling of 7 December
       2026; no entry declares 9.80;
     - the Start-here checklist and the owner's table, wherever they list the before build, "isolate 37b" or the held
       branches;
     - 9.170 drawn on the as-decided parameter diagram (`a93e9443-3774`) or passage `mtp7zsmsxgy.47359`, as group g3
       proposes.
   - The held branches, once landed, flag more entries.
2. **Regenerate the pages** in their own commit: the five generators named in CLAUDE.md, Documents, plus
   `experiments/generate_docs_index.py`.
3. **Run the full suite** and push to `main`.

## After the push

- Fill section 8 (block `.422`) of the Fable queue doc, https://claude.ai/artifact/9TFWcigzyTeBUqqHqG9fq1.
- Update the prompt of scheduled task `trig_01NQZN5W576YQjSJqVbEgTg7` (fires 2026-12-12T15:05Z into this session) to
  read the queue doc and the filed paths on `main`. It still names `scratchpad/fable_queue_1208/README.md`.

## Open for the owner

- The 9.162 closure (readings batch b5, overtaken by "actually, i'm questioning it now. finish the G3 check
  yourself").
- Text addressed to an AI assistant sits on `main` in
  `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07/opus_check/opus_G3/consensus/q2_pharmacology_classification.json`
  (an "IMPORTANT INSTRUCTIONS" block). It is reported, not acted on.
- 9.170's open items: X, whether 9.167's constants are candidates, and whether 37g, 37h and 37j are tested under it.
- 37b lands without the six pituitary lineage classes (`check.md` A9). The owner's "land them" covers that.
- HPA scaling's 26.0 per-type pin (`check.md` A11/B6) is a method choice of the owner's.

## Update, 9 December 2026, 20:55 UTC

`land-1209` is on `main` at `01aebfa6`, with the full suite passing (3497 passed, 52 skipped). Before the push it was
rebuilt from the filing commit to escape one character in a filed record (`[Ca(2+)]\(i)` in the 9.99 batch 5
progress log, which the relative-link check read as a link). So its hashes differ from
`backup/2026-12-09/land-1209`; `backup/2026-12-09/land-1209-rebuilt` matches `main`. Done since this handoff was
written:

- Row 9.171 is recorded, with its pointers in 9.157, 9.80 and item 37b, class "session".
- The study-sheet pass is done: 35 entries checked and stamped at doc revision 276, five diagrams corrected and four
  passages corrected. One passage, `.2802`, is left for the owner.
- The pages are regenerated.

What remains is the landing of the four held branches. Cherry-pick `6bb1523c` from `int-1209` onto `main`; do not
rebase `int-1209`, which sits on the old hashes. Then section 8 of the queue doc. The scheduled task
`trig_01Vyconw9woiGhEunAWs7Va8` (12 Dec 15:10 UTC) carries these steps.
