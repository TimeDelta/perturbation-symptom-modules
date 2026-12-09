# How the Fable queue ran on 7 and 8 December 2026: round outcomes, coordinating logs and follow-up work

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). This record was written at filing. It holds together the queue's
> coordinating logs and the outcomes and follow-up work the session kept in its scratch folder `fable_queue_1208/` (in
> its `after_run/` subfolder). The files in `fable_queue_run_2026-12-08/` are filed unchanged. The queue itself (its
> README and the briefs `P*_*.md`) is instructions, not results, and is kept as an artifact and not in the repository.
>
> **Models.** Each file states its own model; the table below gives them. The brief work ran on Opus and wrote or
> corrected instructions, not research. The round outcomes report twelve passes complete on Fable 5.2, and P5, P7 and
> P9 stopped on a switch to Opus 4.8. The research in `after_run/` ran on Fable 5.2. The collation of the owner
> question sheet and the sweep for untrue texts state Opus 5.5 where they state a model; they read no outside source.
>
> **State.** The records of the twelve complete passes are on main, filed in `fee608e3` and the commits after it. P5's
> record, P7's log and P9's log are filed beside this record on 9 December 2026
> (`clearing_enzyme_coverage_2026-12-08.md`, `metaboliser_status_9107c_2026-12-08.progress.md` and
> `pitavastatin_bbb_evidence_2026-12-08.progress.md`). The outcome files were written after round 1, at 06:39 to 06:41
> UTC on 8 December. The later rounds of the stopped passes are in their own logs, not here.
>
> **Check.** This index was written at filing and has no check of its own. The checks of the work it lists are named
> in the table.
>
> **Paths.** The files name the session's scratch folder (`fable_queue_1208/`, `../questions1207/`,
> `/tmp/claude-0/...`) and the worktrees `fable-queue-1208` and `land-partD-1208`. These are that session's working
> copies. Where a file is filed, its place is as follows. (1) Scratch `fable_queue_1208/after_run/` is filed as
> `fable_queue_run_2026-12-08/after_run/`. (2) The coordinating logs (scratch `fable_queue_1208/_writer_*`,
> `_checker_P1-P3`, `_reconcile_9107`, `S_triage` and `briefs_update_1208`) are filed in
> `fable_queue_run_2026-12-08/logs/`. (3) P5's, P7's and P9's logs are filed as named above. (4) A record a worktree
> held is at the same path under `docs/records/2026-12/` on main. Saved pages stay out of git and are pinned in
> `fable_queue_run_2026-12-08_pages_manifest.tsv`.

## 1. What is filed

Everything below is in `fable_queue_run_2026-12-08/`, as the session kept it. Times are the files' last writes (UTC).

| Part | Files | What it is | Model | Check | Written |
|---|---|---|---|---|---|
| `logs/` | 7 | The working logs of the passes that wrote, checked and corrected the queue's briefs (P1 to P6 and the README), reconciled the briefs of P5 and P7 to the owner's ruling on decision 9.107, triaged the further work S1 to S6, and updated the briefs to the owner's answers of 8 December. The briefs themselves are instructions and are not filed. | Opus 5.5, Opus with no version stated, and Opus 4.8 for the brief work (instructions, not research); Fable 5.2 for the triage | none | 7 December 19:57 to 8 December 04:24 |
| `after_run/P*_round1_outcome.md`, `after_run/S*_round1_outcome.md`, `after_run/queue_result_overview.md` | 16 | What workflow `wvob1d9vk` returned for each of the fifteen passes after round 1: one file per pass, and all fifteen in one file. | twelve passes complete on Fable 5.2; P5, P7 and P9 stopped on a switch to Opus 4.8 | none (each record's own check and recheck are on main) | 8 December 06:39 to 06:41 |
| `after_run/bib_settled_nine.*` | 3 | A pass settling the nine bibliography keys that two of the queue's records drafted with different text. | Fable 5.2 | none | 8 December 13:16 |
| `after_run/p2_bib/` | 14 | A pass settling the bibliography drafts of pass P2 against PubMed and Europe PMC, and its check. | Fable 5.2 | `p2_bib_verify_round1.md`: sound, ten minor points | 8 December 13:39 to 13:47 |
| `after_run/owner_questions/` | 115 | The collation of the questions the nineteen records put to the owner (groups g1 to g9), its compilation, a completeness check, three fix rounds and their checks, with the scripts and outputs of each. The sheet itself is on main as `owner_question_sheet_2026-12-08.md`. | Opus 5.5 where a file states a model; a collation of the repository's records that read no outside source | `critic.md` and `fix_verify_round1.md` to `fix_verify_round3.md` | 8 December 13:35 to 15:45 |
| `after_run/untrue_sweep/` | 19 | A sweep for texts that the filing of 8 December made untrue, in the decision rows (two parts) and the living documents, with the proposed replacements and an independent check of them. | Opus 5.5 where a file states a model; a consistency check of the repository that read no outside source | `verify.md` | 8 December 16:39 to 17:13 |
| `after_run/fable_answers_1208/` | 31 | Fable's answers to sheet Nos. 2, 5 to 36 and 58 to 65: the list compiled for the owner, each group's first versions before its fix rounds, the scripts that applied the fixes, and the checks' tools. The answers, their progress logs and their checks are on main as `answers_*_2026-12-08`. | Fable 5.2 | on main (`answers_*_2026-12-08.check_round*.md`) | 8 December 16:34 to 18:26 |
| `after_run/item37a_nax_amendment/` | 16 | The draft of the recording owed to amendment item 37a on Nax, its two checks (registration and sources) and the settled text. The recording itself, with the owner's answer to sheet No. 69 (option (c)), is in `docs/preregistration.md` (commit `07100428`); a dated amendment made later on 8 December 2026, which follows it there, reverses it to option (b). | Fable 5.2 | `verify_registration.md` and `verify_sources.md` | 8 December 17:28 to 18:07 |
| `after_run/nax_corrections_and_bib/` | 2 | The working logs of the corrections made to the Nax record after its recheck, and of its bibliography entries. | Fable 5.2 | the record's recheck, on main | 8 December 17:56 |
| `after_run/build_bib_append.py`, `after_run/file_queue_1208.py`, `after_run/verify_chk.py` | 3 | The session's scripts that filed the queue's records on main and built their bibliography append, and a small quotation finder. | not stated (engineering) | none | 8 December 13:13 to 17:14 |

## 2. What was left out

Of the 1271 files of `after_run/` not filed, these were left out:

- 985: byte copies of files origin/main holds (the records filed from this work, and the repository copies the checks read).
- 204: saved third-party pages, their sidecars and text extracted from them (pinned in the manifest).
- 27: byte copies of files filed here (mostly the snapshots of `owner_questions/compile_work/` taken before each fix round).
- 30: copies or extracts of files on main at another commit (the sheet, the decision log, the records, two comment lines of the code).
- 23: Python bytecode caches.
- 1: a download of Human-GEM's model file at commit 6d540fec, which a script can fetch again.
- 1: text extracted (pdftotext) from the saved PDF of Salgado-Mozo et al. 2023, a third-party article.

The queue's README and the briefs of P1 to P10 and S1 to S6 are not filed: they are the queue itself, which is kept as an artifact (the owner, 9 December 2026: "just make the fable queue an artifact so that it doesn't get lost. that's not something that needs to be in the repository").
