# What is still only in this session (9 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> What is true of it, read from its own log and the workflow journal (`session-only-inventory`, `wf_5729dbe0-d6a`, started
> 9 December 2026 at 15:25 UTC): the inventory written in answer to the owner's question "is there anything left that is
> only in this session?". It was read only and done on Opus 5.5 (`claude-opus-5-5`), as it says of itself. It read the
> container, git and the session's own files, no outside source. It finished (its log's step 11). The pass was refused
> leave to write this file and returned its text instead, and `report.md` holds that text. No independent check of it
> exists beyond the ten spot-checks of the four earlier sweeps that it records.
>
> It describes the container and the session as they stood on the afternoon of 9 December 2026, as a dated record may:
> its four sweeps read them from 15:25 UTC and its synthesis from 16:00 UTC. The body says "between 16:00 and 16:40
> UTC", but the synthesis's transcript ends at 16:12:27 UTC and `report.md` was written at 16:12 UTC. What was filed, pushed or published after it is not reflected. Paths to the session's scratch directory
> (`/tmp/claude-0/...`, and folder names with a trailing slash under the scratchpad root it names) and to `/root/.claude/...`
> name the session's working copies on that disk.
>
> Its progress log is filed beside it as `session_only_inventory_2026-12-09.progress.md`. The four sweeps it builds on
> (`rulings.md`, `git.md`, `scratch_recent.md`, `scratch_older.md`) and their tables are not part of this filing.
>
> Of the paths it names, this filing holds four. `v5_blockers_1208/check.md` is filed as
> `docs/records/2026-12/v5_rebuild_blockers_2026-12-08.md`. The Nax trace and check and the sources pass of
> `nax_edge_challenge_1208/` are `nax_edge_trace_2026-12-08` and `nax_edge_sources_2026-12-08`. `gate_recount_1207.md` is
> `item37a_gate_recount_2026-12-07.md`, and `ph_controls_1207/` is `ph_optimum_controls_results_2026-12-07`, all in
> `docs/records/2026-12/`. The Fable queue it names is not part of this filing: the owner asked on 9 December 2026 that it
> be kept as an artifact and not in the repository ("just make the fable queue an artifact so that it doesn't get lost.
> that's not something that needs to be in the repository").

The answer to the owner's question of 9 December 2026, 15:22 UTC: "is there anything left that is only in this session?"

This was checked read only on 9 December 2026 between 16:00 and 16:40 UTC, on Opus 5.5. It compares the container against
GitHub: `origin/main` at `8b0bd2ed` and every other origin branch, including the 85 under `backup/2026-12-08/`. It builds
on four earlier sweeps that are beside the progress log (`rulings.md`, `git.md`, `scratch_recent.md` and
`scratch_older.md`), adds what they missed (listed at the end), and spot-checks ten of their findings. Nothing was
committed, pushed, moved, edited or deleted. The harness refused to let this pass write `report.md`, so this text is the
report. The progress log is
/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/session_only_1209/report.md.progress.md

Two facts to keep in mind while reading:

- **The container restarted at 15:14 UTC today and kept its disk.** So far a restart has lost nothing. The risk is a
  replacement of the container, which would lose everything listed below that is marked "disk only".
- **The conversation itself is kept by claude.ai, not by the container.** The session's record on the server dates from
  24 October 2026. Your messages and uploads are not lost with the disk. Only the copy of the transcript on this disk
  is limited: it starts on 8 December at 04:16 UTC, and the older parts survive only as summaries. What can be lost is
  everything the session wrote from those messages: drafts, branches, reports and saved pages.

The scratchpad root is /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/
In what follows, a folder named with a trailing slash and no other path (for example `aggregators_1209/`) is directly
under that root. Key files are given in full.

## 1. The answer in brief

**Yes.** Most work is on GitHub, but five things are not:

1. **Some of your rulings and answers are recorded only in drafts in the scratchpad.** They need you to see the wording
   before anything is pushed:
   - 9.167 (per-edge saturation; constants sourced, not learned) and 9.168 (aggregation operator specified by type), from
     9 December;
   - your answers of the early morning of 8 December (C, D1, D2, D4, D5, D6 and the waiver);
   - Part C Nos. 14 and 15 of 7 December;
   - the v5-blocker answers 1.1, 1.4 and 1.5 of 6 December;
   - four phrases of 7 December on 9.162, G3 and 9.165 (6), which no file on GitHub holds and which may have been
     overtaken.
2. **Two code branches have never been pushed.**
   - The Nax option (b) build: 7 commits. It is the only build of your reversal of 8 December ("Option (b) now").
   - The parked comment correction to the contraction guarantee: 1 commit.
3. **About 25 pieces of research and analysis exist only in the scratchpad.** They come to under 100 MB without their
   saved pages. The ones that matter most:
   - the settle-point and aggregator analyses you were shown;
   - the v5-blocker list;
   - the Opus licence re-check and its four questions to you;
   - the P5 clearing-enzyme record (untracked in a worktree);
   - 9.154's two owed passes;
   - the 9.99 citation batches;
   - the research-gaps lenses;
   - the seqout and [P 14] carrier passes;
   - the Fable queue's README.
4. **The scheduled task of 12 December, 15:05 UTC, depends on about ten things that exist only on this disk.** These
   include the queue order, the unpushed Nax commit and the two papers you supplied. The task itself is stored on the
   server, but if the container were replaced it would start in a container without any of them.
5. **Files you supplied, saved provenance pages and held inputs that no script can fetch again.**
   - Files you supplied: 12 PDFs and 4 screenshots, 26 MB. Four of the PDFs are library copies.
   - Saved provenance pages: about 1.1 GB in `data/raw/public_pages/` and about 300 MB more in the scratchpad.
   - Held inputs: 116 MB of Reactome v98 and ChEBI files measured on 4 December, which the providers no longer serve.

## 2. Rulings and answers that exist only in the conversation or in scratch drafts

Under CLAUDE.md "Pushing", a recording of the session's reading of you is shown to you before it is pushed. None of the
drafts below has been confirmed as worded. So each one needs you to see the wording first. None is a confirmed draft
waiting only for a push.

**9.167: per-edge saturation, constants sourced and not learned (9 December).**
- Your words:
  - 01:44: "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted."
  - 15:03: "but i mean the exact constants in the saturation function would be different per edge, physiologically"
  - 15:15: "yes please", to the plan of K from BRENDA per pair, S0 per node and nothing learned.
- Where it is: the draft row
  /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/aggregators_1209/draft_row_9_167_v4.txt
  (checked 15:21-15:30), with a pointer for 9.81.
- What it needs:
  - You accepted the substance but have not seen the wording.
  - Eight questions are still open, such as which nodes count as integrator nodes and whether the loop gain may reach 1.
  - The plan needs the BRENDA 2026.1 release from you.
  - Its three Fable passes are only in the queue's README, not in the scheduled task.
  - The id 9.167 is also used by a second draft (the 8 December batch below), so one of the two must move to the next
    free id.

**9.168: the aggregation operator specified by type (9 December, 01:48 to 14:05).**
- Your words: "It can't be a separate param per edge though obviously"; "I meant no learned per edge"; "The edges could
  be grouped or something with learned params"; "Right. I wasn't suggesting to LEARN the aggregation operator. Just
  specifying it by type".
- Where it is: the draft row
  /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/aggregators_1209/draft_row_9_168_v2.txt
  which records it as your proposal, not a ruling.
- What it needs: you see the wording first.

**Your answers of 8 December, before 04:16.**
- Your words:
  - "C yes" (No. 14, reaction brain expression);
  - D1 "defer accepted";
  - D2 "Option a";
  - D4 "option b", then "hold out";
  - D5 "yes. All 155";
  - D6 "keep pitavastatin. It is lipophilic and passes the bbb", then "leave to fable";
  - "Waiver for the three".
- Where it is:
  - /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/questions1207/owner_answers_1208.md
  - The drafted recording is in
    /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/questions1207/batch3_drafts_1208.md
    which holds the other row numbered 9.167.
  - Main's own sheet record says D5 is "held in scratch, not yet on main". Only D3 reached a row (9.151).
- What it needs: at 04:17 on 8 December the session asked you three "Is that right?" questions about its reading (the
  reaction flag, the six GPX rows and "yes. All 155"). They are unanswered. So you see the drafts first.

**Part C Nos. 14 and 15 (7 December).**
- Your words: "c14 option a / c15 option a".
- Where it is:
  - /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/questions1207/draft_partC_answers_1207.md
  - Commit `b4167733` recorded Nos. 10-13 and 16, and says 14 and 15 were not recorded.
- What it needs: you confirm the drafts (task #62).

**The v5-blocker answers 1.1, 1.4 and 1.5 (6 December).**
- Your words: "1.1 yes"; "isolate 37b. dry run waits for rest of item 37 ..."; "only on 2.1.1".
- Where it is:
  - /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/v5ans/
  - 18 drafted edits to rows 9.132, 9.88 and 9.151, to items 37b and 37o, and to exploration item 1.
  - A guard in `scripts/rebuild_data_layer.sh` and its test.
- What it needs: you see the drafts first (task #48).

**Four phrases of 7 December on 9.162, G3 and 9.165 (6).**
- Your words: "i meant 9.162 is closed as decided"; "G3 is almost certainly feasible to get enough data"; "i'm ruling G3
  feasible without the fable pass"; "if i have the data, then yes, close point (6) as "none" with the disease-cluster
  grouping as an xval arm".
- Where it is:
  - Quoted only in
    /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/questions1207/draft_9162_close_9166_9165.md
    and
    /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/questions1207/draft_9165_point6_condition.md
  - On main, 9.162 is still open and 9.165 (6) is closed with no condition.
- What it needs: you confirm whether these still stand. The later conversation may have overtaken them.

**Fable-queue instructions (8 December, 20:12 to 22:10).**
- Your words: "yes queue it for Fable" (extracellular Na⁺ depletion); "2 yes" (resume P5); "For P7, 9.107 (c): have it
  try to start a new agent with just the remaining work and a prompt that doesn't mention specific meds and their
  negative effects"; "Please update and prioritize the fable queue".
- Where it is: in the scheduled task's prompt (on the server) and in
  /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/README.md
  Nothing is on main.
- What it needs: these are instructions, not decisions, so no rule requires a recording. They need the README to
  survive, because the task reads the order from it (section 4).

**Your points on the settle-point analysis (8 December, 21:58).**
- Your words: "ignore the gain per relation issue that's not what I mean"; "you criticized the wrong version. I'm talking
  about the as-decided one"; "a better fit to the true physiology is what's needed for the task".
- Where it is: in the conversation only. One phrase is quoted in the queue's README. The analyses are in scratch
  (section 4).
- What it needs: your answer to the session's offer to file a dated record, and to its questions of 21:49 and 23:26.

**The Opus licence re-check (8 December, 20:40).**
- Your words: "actually, run the license re-check on opus".
- Where it is: the results are in
  /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/licence_recheck_crossref_2026-12-08.md
  (1.2 MB). Nothing has been applied.
- What it needs: your answers to four edge cases (18 Springer text-mining entries, 100 publisher-terms entries, 33
  start-date quirks and Lynagh 2020). Also whether to apply the 242 CC entries now, and whether to run the 58-DOI
  follow-up.

**The Nax edge (8 December, 19:16).**
- Your words: "Option (b) now (Recommended)".
- Where it is: the ruling is on main (`3735c701`). The build exists only on a local branch (section 3).
- What it needs: a push of the build, or a backup push.

Questions put to you that are still open and are held only in scratch:
- "Shall I start the engineering above on the branches now?", from the v5-blocker list of 8 December, 21:06
  (/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/v5_blockers_1208/check.md).
- Part A question 1 of the 7 December sheet, which governs the order of the Fable queue.
- On 8 December at 17:18 you were told "The page texts are still on this disk only. If you want them pushed too, say so."
  At 17:37 you were asked what should happen to the 49 saved guideline pages left out of the public backup. Neither has
  an answer.

Already on main, contrary to the session's task list:
- No. 50 (503 and 500 are retried; the OmniPath licence answer) has been on main since 6 December (9.163 and 9.164, and
  the line in CLAUDE.md).
- The CLAUDE.md line of No. 73 was pushed after your "wording ok" (`49b61418`, `a40bc539`).
- The 6 December lockbox answer of No. 51 is quoted in row 9.165.

## 3. Unpushed git work

`git rev-list --not --remotes` over all 186 local branches, rerun after a fresh fetch, finds exactly three branches with
commits on no origin ref.

**`worktree-agent-abd4b2171043eaba3`: 7 commits, `7a6ea038`..`2605bdda` (8 December, 18:25-20:28).**
- What it is: the item 37a Nax build. First option (c) and its review, then option (b) and its review.
- Files changed: `graph/reactome_import.py`, `graph/membrane_potential.py`, `experiments/build_neuronal_graph_variant.py`,
  two test files, `docs/membrane_potential_constants.md` and the build log (9 files, +485/-54).
- Its backup on origin (`b78a239d`) is from before all seven commits.
- **It matters.** It is the only build of your Nax reversal, and Tier 2 item 3 of the scheduled task names "37a branch
  at 2605bdda or later". The scratch folders `build_37a_nax_b/` and `build_37a_nax_c/` hold a second copy of the source,
  on the same disk.

**`contraction-comments-1208`: 1 commit, `27f137a3` (8 December, 21:48).**
- What it is: comment and docstring corrections in `linear_response_encoder.py` and `root_finder.py`. The contraction
  guarantee does not follow where an entry node receives an edge.
- It was parked for you because 28 study-sheet entries fingerprint those two files.
- **It matters.** It corrects a stated guarantee; it changes comments only. A script that reapplies it is on the same
  disk (`settle_point_1208/apply/contraction_comments.py`).

**`worktree-agent-a73345b3e4eebce00`: 1 commit, `0d9e8533`, plus 6 untracked PDFs in its worktree.**
- What it is: test 2 of 9.162, the guideline treatment distinctions.
- The record, CSV, logs and every page's sidecar are on origin (backup `ce21a0cd`). Only the page bodies are here: 49 in
  the commit, including NICE's terms page, and the 6 VA/DoD guideline PDFs (17 MB).
- It matters as provenance only. The bodies were left out of the backup on purpose, because the repository is public.

Also untracked:
- **In the worktree `fable-queue-1208`:** the P5 record
  `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` (53 KB) and its folder: 38 work files (2.0 MB) and 319
  page files (4.8 MB). Nothing on main names it, and Tier 1 item 2 of the scheduled task resumes from it. **It matters.**
- **Smaller untracked items:**
  - the two files generated by the scratch carrier stage (rebuilt by stage 6 of `scripts/rebuild_v5_job.sh`);
  - two four-line job launchers in `runs/`;
  - one progress log with a byte copy in the scratchpad.

Nothing else in git is session-only:
- The other 183 local branches are on origin, 83 of them only through `backup/2026-12-08/`.
- There are no stashes, tags, notes or local hooks, and none of the 69 worktrees has a modified tracked file.
- The main checkout is clean.
- The 140 commits reachable only from reflogs are superseded versions (reworded, rebased, work in progress or merges;
  sampled).

## 4. Scratch work that is only here and substantive

Sizes exclude saved pages, which are covered in section 5. Together this is under 100 MB.

**Drafts that record your answers** (section 2):
- `aggregators_1209/` (1.2 MB);
- five drafts in `questions1207/` (32 KB);
- `v5ans/` (1.8 MB of proposed edits);
- two amendment drafts in `builds_1207/` (16 KB) for the held branches `coupling-cap-980` (9.80 (a)) and
  `sign-bottleneck-412b` (4.12b). Those branches are backed up, but these texts are not in them.

**Analyses you were shown in chat that were never filed:**
- `settle_point_1208/` (464 KB) and `settle_point_decided_1208/` (760 KB): the settle-point question, first on the built
  design and then on the as-decided one.
- `grouped_params_1209/` (624 KB): grouped learned parameters.
- `v5_blockers_1208/check.md` (896 KB): what must happen before the v5 rebuild.
- `fable_queue_order_1208/` (288 KB): the merged queue you were shown.
- The Nax trace and its check in `nax_edge_challenge_1208/` (60 KB).
- `gate_recount_1207.md`: the brain-expression gate recount for item 37a.

**Measurements:** `ph_controls_1207/` (results and two JSON files, 30 MB). The filed record
`ph_optimum_controls_reading_2026-12-08.md` reads them from here, and says its scripts cannot run without them. They can
be rerun from the backed-up branch `ph-controls-1207`.

**Fable passes, finished or stopped, not filed:**
- **Since 6 December:**
  - `seqout/` (2.8 MB): the seqout client cannot reach the two files GSE100472 needs for the pineal class.
  - `gaps/` (1.3 MB): the research gaps you asked for. Four lenses are complete; the medication lens stopped.
  - `carriers_v5/p14_carrier_check.md`: the [P 14] check of seven v5 carrier rows.
  - The Nax sources pass, steps 1-9 of 10.
  - In `fable_queue_1208/`: P5's round-2 work, P7's briefs and log, P8's brief, and P9's brief and partial log.
- **Before 6 December:**
  - `measurement_error_pass/` (0.4 MB). These are 9.154's two owed passes; row 9.154 on main still lists them as owed.
  - `fable_passes_2026-11-27/g_alpha_9_99/` (5.3 MB): the 9.99 citation batches 1-8 with checks, which task #2 builds on.
  - `family_spread_p12/` (7.2 MB), `kpuu_9_102/` (0.1 MB) and the stopped passes `item37h/` (28 MB) and `item37m/`.
  - `fable_set_readouts_2026-11-30/report.md`. Main's record of 30 November cites it and says it "is not in the
    repository".
  - `reader_redirect_audit/` (the result of the redirect audit).
  - `kp_uu_regional/`. Main's exploration queue, line 1637, points at a `data/raw` folder for it that does not exist.
  - The data files of 37i's family gates (2.1 MB).
  - Three sections of the hypothesis-mining pass of 23 November, possibly moot.
  - The reproduction scripts for the 27 code-review findings of 28 November, which main's draft says are "in the
    session's scratchpad".
  - The 27 November folders also have byte copies in `data/raw/public_pages/`, but that is on the same disk.

**The Fable queue itself:**
/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/README.md
(32 KB) and the briefs beside it. These are what the scheduled task reads.

**Outside the scratchpad, which no sweep had covered:**
- /root/.claude/projects/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/subagents/
  (1.4 GB): the transcripts of 399 subagents and Fable passes since 23 November.
- The 88 workflow scripts in
  /root/.claude/projects/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/workflows/ (11 MB).

For a stopped pass, its transcript holds steps its progress log may not, and CLAUDE.md asks that a restart be told
them. I could not tell from here whether claude.ai keeps copies.

**What the scheduled task needs from this disk.** The task `trig_01NQZN5W576YQjSJqVbEgTg7` is due 12 December at 15:05
UTC. Its prompt, read with `get_trigger`, names these:
- the queue order in the README;
- `nax_edge_challenge_1208/sources.progress.md`, `trace.md` and `trace.check.md`;
- the commit `2605bdda`;
- `data/raw/supplied_papers/` (Jiang 2013 and Sunahara 1996, which exist only in two worktrees and the scratchpad);
- `supplied_papers_1208/MANIFEST.md`;
- P5's record and log;
- P9's log;
- `settle_point_decided_1208/`;
- the P7 abstract brief;
- the saved logs and pages in `fable_passes_2026-11-27/`.

It does not include the three Fable passes for 9.167's plan. The only other enabled scheduled task has nothing to do
with this project. The four hourly job check-ins and the 8 December "Check Fable" task are disabled.

## 5. Files you supplied and provenance pages no script can fetch again

**Your uploads** are in /root/.claude/uploads/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/ (16 files, 26 MB). Each is also an
attachment of its message on claude.ai, and each has a file id in `.saved-uploads.jsonl`.

The PDFs:
- Kaye et al. 1989, in two copies: an OCR scan, and the library copy of 8 December.
- Murdoch and McTavish 1992 (library copy).
- van Harten 1993 (library copy).
- Sunahara et al. 1996.
- Jiang et al. 2013.
- Louizos et al. 2018.
- Le Cam 1973.
- Schwarz 1978.
- Bin Yu's "Assouad, Fano, and Le Cam" (a photocopy).
- Tsybakov 2009.
- Gülave et al. 2025.

The screenshots: two of 3 December, and two of the dashed-arrow report of 8 December.

Copies elsewhere on this disk exist only for Kaye's scan and Murdoch (`data/raw/owner_supplied/`) and for Sunahara and
Jiang (the scratchpad and two worktrees). Main records the SHA-256 of every PDF except Jiang's and Gülave's. Text the
session extracted from these PDFs is in the scratchpad, and can be rebuilt from the PDFs.

**Saved pages.** These are the provenance of quotations and licences. They can be re-read from their addresses, but not
byte for byte, and some pages will have changed.
- `data/raw/public_pages/` in the main checkout: 1.1 GB in 9,402 files. Main keeps these out of git by design.
- Only in the recent scratchpad: about 132 MB in 2,421 files. These include:
  - the pages behind the research gaps (18.5 MB), [P 14] (41 MB) and the licence re-check (13 MB);
  - the 7 December D pages (17 MB);
  - the check pages of filed Fable-queue records (about 30 MB);
  - `ph_optimum_1207/pages/` (5.7 MB), which three filed records cite as "in the session's scratch directory".
- Only in the older scratchpad: about 170 MB. The largest are `item931_pages/` (44 MB),
  `fable_set_readouts_2026-11-30/pages/` (43 MB), `paroxetine_carrier_pass/` (39 MB) and `deflation_pages/` (26 MB).
  The HPO licence pages (0.5 MB) are smaller but sit behind a licence quotation on main.
- Test 2's 55 guideline pages (section 3) and P5's 319 page files (4.8 MB).

**Held inputs.** `data/raw/_held_copies_2026-12-04/` (116 MB) holds the Reactome v98 exports and the ChEBI file measured on
4 December. Its README says "Reactome's content service serves only its current release and the ChEBI archive has no
rel257, so these cannot be fetched again."

## 6. What is safe to lose

| Kind | Size | Why it is safe |
|---|---|---|
| Scratch files that are byte copies of something on GitHub | 2.76 GB recent (36,403 files) plus about 2 GB older (29,821 files) | On origin already |
| Public clones, provider downloads and caches in the scratchpad | about 2 GB recent (clones of four predictor repositories 1.65 GB, another 127 MB, the ClinicalTrials.gov cache 241 MB) plus about 1.1 GB older (clones, mutant copies, test trees and a 94 MB tar in the code-review waves) | Re-fetchable or rebuildable from git |
| Other scratch: build outputs, test and generator logs, study-sheet exports, commit-message drafts, review mutants, row extracts and one-off scripts | about 1.5 GB in total | Intermediate. What they produced is on main or listed above. |
| `data/raw/` provider downloads | about 11.7 GB of the 13 GB (Siletti 9.2 GB, GEO 620 MB, IMPC 543 MB, Replogle 357 MB and others) | `scripts/fetch_raw_sources.sh` and the rebuild fetch them again. I did not test each provider. |
| Worktrees | 9.2 GB in 69 worktrees | Every commit is on origin except the three branches of section 3. Their `data/raw` copies duplicate the main checkout. |
| `runs/` | 60 MB | Rebuilt by scripts on main. Both registered jobs are done, and none is running. |
| Tool outputs and logs: `tool-results/` (101 MB), `/tmp` outside the scratchpad (about 395 MB) | about 0.5 GB | Intermediate |
| Three clones in `/home/user` (adult-human-brain, seqout, human-gem) | about 615 MB | Clean, at upstream commits, nothing unpushed |
| The study sheet | n/a | The doc is on claude.ai. Its copy on main is current: the guard test passes 12 of 12, and the last doc edits (widget `88631e83-33d4`, 8 December 18:12-20:38) are carried by `b2e857f7`. |

## 7. How each item could be made safe (options, none of them done)

1. **The two code branches.**
   - Push `worktree-agent-abd4b2171043eaba3` and `contraction-comments-1208` to origin under `backup/2026-12-09/`. That
     is what your "option 1" did for 85 branches on 8 December. It touches neither `main` nor any ruling.
   - The third branch (`0d9e8533`) holds third-party page bodies. On 8 December the session pushed a version without
     them, because the repository is public. The same choice applies here.
2. **A scratch backup branch.** Push the session's own text to `backup/2026-12-09/scratch`. That means the drafts,
   reports, analyses, briefs, scripts and logs of section 4, plus the P5 record and its work files, under 100 MB. It
   would exclude saved pages, your PDFs and any third-party text. Two caveats:
   - A backup branch is as public as `main`. The unconfirmed drafts of section 2 would then be readable, although they
     are not on `main`.
   - The scheduled task would not find these files on its own: see option 6.
3. **Record what you confirm.** Shown the drafts of section 2, you confirm or correct them, and they are pushed in the
   two-commit form. That covers 9.167 and 9.168, the 8 December batch, Part C Nos. 14 and 15, `v5ans/` and the
   7 December phrases. One of the two 9.167s moves to the next free id when it lands.
4. **File finished reports as dated records on `main`**, each with its check, under `docs/records/2026-12/`. Their pages
   would stay out of git, as now. Candidates:
   - 9.154's two passes and the 9.99 batches;
   - the set-readouts report, the redirect audit, the research gaps, seqout and [P 14];
   - the settle-point, aggregator and v5-blocker analyses;
   - the licence re-check, once you have answered its questions.
5. **Pages, your PDFs, the held inputs and the subagent transcripts** (about 3 GB in all). None of these can go into
   the public repository. The choices:
   - a private repository or a storage location you control;
   - an archive you download and keep;
   - for pages, accepting that they will be re-read later. Records pin each page by address, time and SHA-256, so a
     re-read can be compared with the original but will not match byte for byte.

   For the Reactome v98 and ChEBI copies, a release asset is possible only if their licences allow redistribution. That
   would be verified first. Your uploads also stay attached to the conversation on claude.ai. You may want your own
   copies of the four library copies.
6. **The scheduled task of 12 December.**
   - Leave it as it is. If the container survives, as it did at 15:14 today, the task finds its files.
   - After options 1 and 2, change its prompt to restore from the backups first.
   - Record the queue order on `main` as a dated record.

   Any of these could also add the three Fable passes of 9.167's plan, which the task does not include.

## Appendix: what the four sweeps missed, and the checks made

What the sweeps missed or got wrong:
- **The uploads folder holds 16 files, not the 2-6 named.**
  - Missed: Le Cam 1973, Schwarz 1978, the Yu chapter, Tsybakov 2009, Gülave 2025, the library copy of Kaye and four
    screenshots.
  - Wrong: two sweeps called the uploads "only on this disk". They are also claude.ai attachments.
- **The scheduled task's prompt is readable.** It is not just "server-side". It names about ten files that exist only
  on this disk, including a commit on no origin ref and paths that exist only in worktrees. It does not include the
  9.167 passes.
- **`~/.claude` was not covered:**
  - 1.4 GB of subagent transcripts;
  - 88 workflow scripts;
  - the session's task list;
  - a Stop-hook state file in `.git` (`claude-study-sheet-edits.jsonl`; small, and its edits are already stamped).
- **The container restarted at 15:14 UTC today with its disk intact.** No sweep said so.
- **Background jobs: none is running.**
  - Both registered jobs, `carriers_v5_bridge` and `fetch_raw_sources`, have done markers.
  - I read the registry and the process list rather than running `resume_jobs.sh --status`. That command writes
    `runs/jobs/active_job_count` in its working directory, which this read-only pass may not do.
- **The study sheet:** the copy is current and the guard passes (above).
- **Locations outside the worktrees:**
  - No worktree lies outside `.claude/worktrees` except the two scratch worktrees, which were covered.
  - `.claude` in the checkout holds only tracked files: no local settings and no memory file.
  - `/home/user` holds three clean public clones.
  - `/tmp` outside the scratchpad holds logs and temporary folders only, judged by name.
- **No file changed after the sweeps**, apart from the sweep folder (latest change: 15:31).

Spot checks. All ten held.
- **Class (c), only here:**
  - Row 9.154 still lists [P 25] as owed, and "stated spread" appears nowhere on main.
  - "seqout" is on no origin ref.
  - The gaps lenses are not on main.
  - The coupling-cap-980 amendment text is on no ref. Its backup branch carries the phrase only in a code comment.
  - Main's pointer to `fable_2026-12-03/kp_uu_regional/` names a folder that does not exist.
- **Class (a), filed:**
  - `licence_opus_rule_1208/` was applied as `49b61418` and `a40bc539`.
  - `fable_1206b/` was filed as the two 6 December records.
  - `pores37a/build_report.md` is byte-identical to main's 37a build record.
  - `item11.md` is byte-identical to main's `chronic_exposure_design_2026-12-05.md`.
  - 9.163 and 9.164 are on main, with the 503/500 line in CLAUDE.md.
- **The branch check was rerun after a fresh fetch,** and it agrees with `git.md`.