## Code and runs

- **Code: control 2.** Control 2 was run from commit `185088ff` on `ph-controls-1207`, the review's first fixes.
- **Code: control 3.**
  - Control 3 was first run from `185088ff`, started at 20:11:48 UTC. The 72 world B fits on planted probabilities that
    `d3189131` adds (finding 9) were run beside it from `d3189131`, by `review_checks/run_b_expected.py`, from 20:30:16
    to 22:01 UTC.
  - Reading those fits found finding 10. So the run of `185088ff` was stopped at 22:09 UTC, after 231 fits.
  - Its 92 world A and 23 B clean fits are kept: their computation is the same at every later commit.
  - Its 44 world B fits and the 72 of `d3189131` were set aside, unread (`control3_b_before_normalisation.parts/`).
  - Control 3 was then run again from `4b3b3806`, from 22:12:26 UTC. That run read the 115 kept fits from
    `control3.parts/` and made the other 209, every world B fit among them.
  - Each fit in `control3.json` carries the commit that ran it (`code_version`).
- **Code: the tables.** The tables were written at `4b3b3806`. `7f10717c` (reporting only) adds the training loss at the
  start to control 3's world A table, and `d3189131` adds the world B tables.
- **The criteria came first.** The criteria commit `eb838355` precedes every commit that ran anything.
- **History: the runs before the review, 7 December 2026.**
  - Control 3 ran from `81543e45`, and control 2 from `d54b86c6`.
  - Two earlier control 2 runs were stopped, and nothing from them is reported. One ran from `81543e45` and was stopped
    after 52 of 216 configurations (`control2_stopped_81543e45.log`). The other ran from `9835b068` and was stopped after
    3 of 6 parts (`control2_stopped_9835b068.parts/`).
  - Between those runs and the review:
    - `9835b068` added the implicit-function-theorem Jacobian and per-part saving;
    - `28e9d131` changed the summary only;
    - `d54b86c6` added the second gate-span reading;
    - `0f4d6be9` made control 3 save each fit as it finishes;
    - `3fc599ea` counted non-finite fits in the summary;
    - `5adfec55` changed the module docstring only.
  - Their output is kept beside this page (see the review section) and is not cited.
- **Machine.** Every run was made on 7 December 2026 with single-threaded processes (`--threads 1`). The runs of
  `185088ff` had three processes per control, with both controls running at once. The run of `4b3b3806` had four
  processes (`--jobs 4`), most of it after control 2 had ended.
  - The container is a shared four-core machine. Its load stood near 10 to 18 while both controls ran, from these runs
    and other sessions' work (`review.progress.md`, steps 3, 4 and 7).
  - So the wall times below are upper bounds on what the arms cost on an idle machine.
- `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control2 --world-seeds 0 1 2 --jobs 3 --output control2.json`
  (heads untrained and planted; seeds c = r_p, r_p + 1, r_p - 1; s = 1.5)
- `PYTHONPATH=. python experiments/ph_optimum_planted_controls.py control3 --world-seeds 0 1 2 --jobs 4 --output control3.json`
  (at `4b3b3806`; the run of `185088ff` was the same with `--jobs 3`)
  (300 steps, Adam 0.05 on centres and width logits, 0.02 on gain logits, cosine to 1%, held-out share 0.25)
- Raw output: `control2.json` (its parts in `control2.parts/`), `control3.json` (each fit in `control3.parts/`), and the
  world descriptions `world_0.json` to `world_2.json`. All are in this directory
  (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/`).
