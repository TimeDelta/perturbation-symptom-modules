# Local branches against main: final plan (critic, 9 December 2026)

Read only. `main` = `origin/main` = `8b0bd2ed` (local refs, no fetch). Inputs: `cherry.tsv`, `coverage.tsv`, the six
classifier results (g1-g6), `v5_blockers_1208/check.md` section 3, `readings_1209/b1-b4` progress logs, and the session
transcript (the 8 December 21:06 UTC message and the owner's 9 December 16:26 UTC reply). Progress log:
`branches_1209/plan.progress.md`; tools and simulated merges in `branches_1209/critic/`.

## 1. Coverage

cherry.tsv lists 57 branches with at least one commit that has no patch-equivalent on main. The six classifiers
covered 56, each once, with no duplicates. **Missing: `item37b-region-rule-build`** (1 commit, `01a4a9c8`). It is an
ancestor of `item37b-ready` (`git merge-base --is-ancestor`), and `origin/backup/2026-12-08/item37b-region-rule-build`
is at `01a4a9c8`. Verdict: SUPERSEDED by `item37b-ready`, through which it lands.

## 2. Spot checks of SUPERSEDED verdicts with coverage below 0.95

Each check confirmed the verdict.

| Branch (share) | File checked | Finding |
|---|---|---|
| d5-reaction-expression-1207 (0.00) | both commits | patch-id equal to `ae92ac28` and `71f4fe69` on d5-brain-flag-1208 (`6ceecfac3b9b`, `12bf0836aba1`); lands through that branch |
| humangem-v211-adjudicated (0.08), worktree-agent-ade24a78065bb4d74 (0.13) | ancestry | both are ancestors of humangem-v211-ready |
| item37b-region-rule-build (0.02) | ancestry | ancestor of item37b-ready |
| draft/9155-rulings-1204 (0.24) | siletti_cluster_classes.py | the branch's "Decided, not built (decision 9.155 (9) ...)" note is superseded: main now says "Since 9.155 (9) the class is HPA's "noradrenergic" type, the locus coeruleus, with cluster 398 recorded beside it" |
| land-partD-1208-before-fixes (0.48) | docs/preregistration.md | the branch's 37k sentence ("the combined perturbation ... is built, the edges are silent") was corrected on main (L3393-3395: "Until the combined perturbations enter the confirmatory loss by default ... not yet built: ... `--combined-perturbations`"); acb74484 gives the reason |
| records-2026-11-24 (0.78) | configs/study_sheet_diagrams.json | the absent lines are old fingerprints (`"decision:9.81": "fef5bf42..."` and so on) |
| wave1/leakage (0.85) | leakage_ceiling.py | `GRAPH_FILES_READ` and the hash helpers moved: main experiments/measure_leakage_only_adversary.py L83-94 |
| claude/friendly-allen-q5xf0t (0.86) | CLAUDE.md | main L276 rewrote "What counts as research" (licence check removed 8 Dec), and L308 "The known cases" replaces "The one known case" |
| build-exclusion-report (0.93) | docs/generated/build_exclusions.md | generated page; main's is regenerated "on 2026-12-06 at commit ba6553d6" |
| growth-check-9161 (0.93) | docs/generated/planted_growth_check.md | generated page; main's is "on 2026-12-05 at commit 70521085" |
| records-partD-1207 (0.94) | docs/preregistration.md | main L3024 has the reviewed 37b wording ("Not yet built on `main`; the prepared 37b build reads TPM") |
| wave1/leakage-draft (0.946) | target_held_out_split.py | main has the docstring, rewrapped (L280-283), with the dated correction at L29 ("28 November 2026 this docstring said ... "goes with it"") |
| v5-small-fixes (0.947) | configs/documentation_registry.json | main L1828 has the same "what" line; only pre-rebase hashes differ |

## 3. Contradictions with "don't start the engineering yet", and corrected verdicts

What the owner declined is fixed by the transcript, and it is narrower than the computed task's "check.md (B)". The
owner's "don't start the engineering yet" answers the 8 December 21:06 UTC question "Shall I start the engineering
above on the branches now? Nothing would land without you." The engineering listed above that question was:

- the 9.151 builds on the v2.1.1 branch;
- rewriting the 9.112 switch commit;
- re-signing three G beta gamma edges on the 9.97 branch;
- "full suite runs and main merges on the 37a, 37b, HPA-scaling and reaction brain-flag branches";
- a dry run of the graph stage.

**C1. The owner's message conflicts with itself on four branches.** "try to get all the local branches passing on main
and pushed" asks for main merges and suite runs on every branch. The fourth item above declines exactly that for four
branches by name: `worktree-agent-abd4b2171043eaba3` (37a), `item37b-ready` (37b), `hpa-scaling-9155` and
`d5-brain-flag-1208`. The named decline is the more specific instruction, and holding costs no time: the before build
cannot start before `humangem-v211-ready` lands, which waits on Fable C2 (12 December, 15:00 UTC) and on B1. So those
four are held with their tips pushed as they are, and the conflict goes to the owner in one line. This changes g1's
LAND_NOW for `d5-brain-flag-1208` to HOLD_PUSH_BRANCH, and replaces the "merge main, run the full suite" that g2 and
g4 gave as "Now" for hpa-scaling-9155, item37b-ready and the 37a branch with "push the tip only". If the parent
reads the later sentence as overriding instead, all four get merged with main and pass the suite. Even then, only
d5-brain-flag-1208 could land, because B4/B6/A11 gate hpa-scaling, B8/B11 gate 37a, and item37b-ready lands only
after the before build.

**C2. B4 and B5 were treated inconsistently.** g1 landed `d5-brain-flag-1208` (B5) and g2 held `hpa-scaling-9155`
(B4), although what each owes is the same kind of work. Under C1 both hold.

**C3. `job-37b-counts-1207` is in check.md B5 but was not named to the owner.** Its landing owes only re-dated
comments, the generated pages and the suite. It stays LAND_NOW. Under the computed task's wider reading (all of
check.md (B)), it would hold.

**C4. Steps that would write new code, which these verdicts do not start:**

- **coupling-cap-980:** draft section (c), the default flip. This means resolve_registered_defaults,
  VALUES_BEFORE_THE_V4_DEFAULTS, a configs/registered_rules.json rule with its test, and V4_LINEAR_RESPONSE_MODEL. The
  branch does not hold any of it, and g2 listed it as owed "in the same commit".
- **coupling-cap-980:** the amendment text itself. It appears only in session_only_1209/report.md section 4, not in
  the 16:14 message's list of readings the owner confirmed.
- **Verdict:** land the branch inert (default "free", no amendment, no Amends:). Registration and the flip wait.
- **wave4/cell-classes-37b:** "port the pituitary half" (g5) is new code.
- **worktree-agent-a2e095203a58a21f3:** "a branch from origin/main carrying a4414199" is B12, and moving
  ec370c4c/f8c21d50 into land-1207 is part of B2 (g3).
- **sign-bottleneck-412b:** the root-finder port.
- **humangem-v211-ready:** its main merge is part of B1 in check.md.

**C5. Readings that "readings confirmed" does not cover:**

- the MAR20093 re-anchor (A2 / Part F 7) and the rewritten 9.112 status cell (not yet drafted). Neither was in the
  16:14 list.
- the builds_1207 amendment drafts (coupling-cap, sign-bottleneck). These appear only in the report file.

**C6. The D5 row depends on a branch that does not land now.** The D5 row is drafted as **9.169** in
readings_1209/b2_8dec_batch3, because b1 takes 9.167 and 9.168. Its status cell holds the placeholder "built (commits
{D5_COMMITS})", and its decision_status reason says "built". While d5-brain-flag-1208 is held, both must say instead:
built on the held branch `d5-brain-flag-1208` (`e2c68efd`), not on main. Re-read the next free id before committing.

## 4. Final table

| Branch | Verdict | What it owes | Gate |
|---|---|---|---|
| ph-controls-1207 | LAND_NOW | Rebase (clean; 2 files). Dated additions, not rewrites, to ph_optimum_controls_reading_2026-12-08.md (L11 and L972 say "local, not pushed") and ph_optimum_identifiability_controls_2026-12-07.md L43, naming the landing commit and noting that eb838355..4b3b3806 stay on origin/backup/2026-12-08/ph-controls-1207. Date "the only graph on disk, v0.4" as history. Pages and full suite. No row, Amends: or entry. | none; it is an analysis ("push the analyses ... to the remote main") |
| negatives-only-36b | LAND_NOW | Rebase (clean). Item 41: a dated "built" addition stating the seeding and grouping that (3) defers to the build, and correcting "(4) When. Not built". Row 9.92: status cell, plus the LITAF/PLD4/TGFB1 slip fixed twice by anchored replacement; decision_status.json. Re-date the "Since 7 December 2026" comments. Stamp a644aab5-1739. Two-commit pages and full suite. No Amends: | none |
| job-37b-counts-1207 | LAND_NOW | Rebase (clean). Re-date "added/Until 7 December 2026". The Q15 (a) note in item 37b comes from readings batch b3, with A3 recorded as open. Re-check `scripts/resume_jobs.sh --status` (0 jobs at 16:40). Pages and full suite. Its files trip no entry; b3's item 37b note trips c642a74c-b09e, 098c9a09-8f0f and mtp7zsmsxgy.36327. | A3 does not gate the code; see C3 |
| contraction-comments-1208 | LAND_NOW | **Push the tip first (on no origin ref).** Reword the commit (drop "WIP" and "Held locally"). Rebase (clean). Check the 28 entries in the doc and stamp them. Study-sheet copy L218, L337 and L374 state the bare guarantee: correct each to the built condition (entry nodes receive no edge) under CLAUDE.md L392-398, or show them with the item 42 question if judged unclear. Re-export the copy. Name item 42's dated note as the open owner question. Pages and full suite. | item 42 note is the owner's; does not gate |
| coupling-cap-980 | LAND_NOW (inert only) | After contraction-comments. Resolve the module-docstring hunk: keep main's root-finder paragraph and add the branch's cap sentence. Row 9.80 status cell and decision_status reason: built behind --secondary-coupling-gain, default "free", registration owed. No Amends:. Stamp the same 28 entries plus 2d0e94ac-2bbc. Pages and full suite. | registration and default flip (draft (c)) are new code and an unconfirmed text (C4, C5) |
| d5-brain-flag-1208 | HOLD_PUSH_BRANCH | Now: nothing (e2c68efd is on backup); push under its own name if wanted. Push the D5 row with the readings, status per C6. At landing: merge main (clean); row status to the landed hashes; fix the run_main_model.py docstring (trips 8 entries); correct the prereg L712 note and experiment_design.md L124/L411; re-date comments; stamp a644aab5-1739 and the 8; pages and suite. | C1 (owner named its main merge and suite in the declined engineering); ruled: on main before the before build (Q14 a) |
| hpa-scaling-9155 | HOLD_PUSH_BRANCH | Now: nothing (b1073f94 is on backup). At landing: merge main (clean), row 9.155, six stamps, pages, suite. | C1; B4; B6/A11 (owner method choice); order step 5, before the before build |
| item37b-ready | HOLD_PUSH_BRANCH | Now: nothing (9aa2b720 is on backup); do **not** merge main. At landing: B7, the dated 37b addition (shown first), pages, suite. | C1/B7; ordered **after** the before build (step 10); A9 (pituitary lineages) |
| worktree-agent-abd4b2171043eaba3 | HOLD_PUSH_BRANCH | **Push tip 2605bdda now:** the backup is at b78a239d and lacks the 7 Nax commits. No main merge: reactome_import.py needs a non-mechanical port and a new test (B8/B11). | C1; B8, B11; order step 4 |
| humangem-v211-ready | HOLD_PUSH_BRANCH | Now: nothing (68ef14da is on backup). At landing: B1 including the main merge (9 conflicts), rows 9.151/9.4/9.17, pages, suite. | Fable C2 (12 Dec 15:00 UTC); B1; A2 MAR20093 showing (not covered by "readings confirmed"); order step 1 |
| land-1207 | HOLD_PUSH_BRANCH | Now: nothing (98e0d264 is on backup). At landing: B2 rewrite with ec370c4c and f8c21d50 ported, the 9.112/9.113 cells by anchored replacement, Amends: membrane_potential_build, redraw 88631e83-33d4, 14 stamps, pages, suite. | B2 (declined); 9.112 status wording to be shown (A2); order step 2 |
| worktree-agent-ad1bb3625b6b60fc4 | HOLD_PUSH_BRANCH | Now: a main merge is not declined (7 files; one code hunk in build_physiology_graph.py), with suite and push under its own name; or leave it (backup = tip). At landing: B3, row 9.97 shown first, pages, suite. | B3 (declined); contradiction 1 (owner); order step 3 |
| worktree-agent-a2e095203a58a21f3 | HOLD_PUSH_BRANCH | Now: nothing (48d2e478 is on backup). At landing: carry a4414199 (B12; 3 conflicts) after the table is expanded; ec370c4c and f8c21d50 go with land-1207. | Fable C1; A5-A7; B12; order step 11, after the before build |
| wave4/cell-classes-37b | HOLD_PUSH_BRANCH | Now: nothing (c739bcb3 is on backup). Bringing it up to date is a port of the pituitary half: new code, not now. | A9 and five-or-six lineages (owner); 26.0 single-cell-type pin and licence (Opus); order unstated |
| sign-bottleneck-412b | OWNER | Now: nothing (0a177462 is on backup). After the ruling: root-finder port (steps_taken NameError), rerun tests and cost, item 43/44, 28 stamps. | status_cell_sweep B2: is 4.12b still to be built after 37f (6)? |
| worktree-agent-a73345b3e4eebce00 | OWNER | Now: nothing. Do not push 0d9e8533 (it holds the 49 page bodies). Main's two `git show 0d9e8533` citations do not resolve from origin. | NICE terms 18.2/18.3 (task #40) and the 49 page bodies (in the 16:14 list, unanswered). "push the research passes" does not verify a licence. |
| item37b-region-rule-build | SUPERSEDED | nothing (lands through item37b-ready) | - |
| d5-reaction-expression-1207, humangem-v211-adjudicated, worktree-agent-ade24a78065bb4d74 | SUPERSEDED | nothing (land through d5-brain-flag-1208 / humangem-v211-ready) | - |
| draft/9155-rulings-1204, wave1/leakage-draft, wave1/leakage, land-partD-1208-before-fixes, records-2026-11-24, claude/friendly-allen-q5xf0t | SUPERSEDED | nothing | - |
| build-exclusion-report, code-review-wave7-2026-12-05, growth-9161g-arm-2026-12-05, growth-check-9161, growth-fixes, growth-reading, hpa-9155, hpa-monotone, land/9-28-epar, layer1-refit, licences/apply-a, noradrenergic-check, planted-head-checks-rerun, planted-treatment-differentiation, r8-choice, r9160-reading, records-partD-1207, status-cell-sweep-2026-12-05, ternary-design, treatment-diff-tests-2-3-2026-12-05, v5-pore-flux-9112c, v5-proton-merge-37o, v5-small-fixes, wave1/ramp, wave5/hook-and-nits, wave5/mutants, worktree-agent-a25b08f6831a966c3, worktree-agent-a49c9376b576bfed0, worktree-agent-a613a697cd46adcb8, worktree-agent-ac5d454e7e8a82bf7, worktree-agent-af8ceb1483ca1c18f | SUPERSEDED | Nothing. Optional: a dated pointer in main's growth_9161g_arm_build.progress.md, and the "n / R_0" legend nit. 11 have no backup ref; their content is on main. | - |

Counts: LAND_NOW 5, HOLD_PUSH_BRANCH 9, OWNER 2, SUPERSEDED 41 (57).

## 5. Order

The ruled constraints are D5 before the before build (Q14 a), the count step before registration (Q15 a), v2.1.1
before the job (1.5), and 37b after the before build ("isolate 37b"). Nothing ordered after the before build lands
now (item37b-ready, the 37k wiring). Holding D5 costs no time (C1).

0. **Push now, touching nothing on main:** `contraction-comments-1208` (27f137a3) and
   `worktree-agent-abd4b2171043eaba3` (2605bdda), under `backup/2026-12-09/` or their own names.
1. **The confirmed readings** (b1 9.167/9.168, b2 batch 3 with the D5 row at the next free id per C6, b3, b4, b5):
   decision-log commits first, then the generated pages.
2. **ph-controls-1207.** No shared file, no entry.
3. **negatives-only-36b.** experiment_data.py. The simulated 3-way merge with d5-brain-flag-1208 is clean in either
   order, and both trip a644aab5-1739.
4. **job-37b-counts-1207.** No job may be running.
5. **contraction-comments-1208.**
6. **coupling-cap-980 (inert).** Shares linear_response_encoder.py with step 5. Its docstring hunk conflicts with main
   in either order; contraction's hunks merge cleanly before or after it. It does not add to sign-bottleneck-412b's 4
   hunks.
7. **One stamping pass, then push:** check the entries of section 6 plus those the readings trip (b1 alone: 27 entries
   declare 9.81), re-export `docs/study_sheet.md`, regenerate the pages in their own commit, run the full suite, push.
   If the work is split into several pushes, each push needs its stamps and a passing suite.

Later, once the owner lifts the hold and Fable is back, follow check.md (D):

1. humangem-v211-ready
2. land-1207
3. the 9.97 branch
4. the 37a branch
5. hpa-scaling-9155 with B6
6. B9
7. d5-brain-flag-1208
8. (the count step, done above)
9. the before build
10. item37b-ready
11. the 37k wiring
12. the job

## 6. Study-sheet entries the LAND_NOW set makes the guard name

The guard in tests/test_study_sheet_diagrams_current.py fingerprints each declared file by its whole-file SHA-256,
each decision row by its row text, and each amendment item by its text. Counted from main's
configs/study_sheet_diagrams.json: **30 entries** (29 without coupling-cap-980, which adds 2d0e94ac-2bbc).

- **Diagrams (12):** d282955a-f81a, 2d0e94ac-2bbc, 081c3c6e-6907, 20cf5467-e80b, 14499161-f021, c642a74c-b09e,
  098c9a09-8f0f, 15448121-6479, a93e9443-3774, 64d7b2e6-81e2, 682dd4a6-8d52, a644aab5-1739.
- **Passages (18):** mtp7zsmsxgy.14749, .14955, .20142, .20413, .20783, .31403, .32942, .21164, .28782, .24431, .36327,
  .2802, .3159, .11532, .11974, .13809, .47359, .37586.

By branch:

- contraction-comments-1208: 28 (linear_response_encoder.py, root_finder.py).
- coupling-cap-980: 27 of those, plus 2d0e94ac-2bbc (run_main_model.py).
- negatives-only-36b: a644aab5-1739.
- job-37b-counts-1207: none by its files. Its item 37b note trips c642a74c-b09e, 098c9a09-8f0f and mtp7zsmsxgy.36327.
- ph-controls-1207: none.

No entry declares 9.80, 9.92 or item 41. Item 42 (a later dated note) is declared by d282955a-f81a, 081c3c6e-6907,
20cf5467-e80b, 14499161-f021 and 15448121-6479. Landing d5-brain-flag-1208 later adds no entry beyond these 30.

## 7. For the parent

- **One line to the owner on C1:** "Your 8 Dec engineering list included main merges and suite runs on the 37a, 37b,
  HPA-scaling and brain-flag branches; your 9 Dec message both declines that and asks for every branch passing on
  main. Held those four, pushed as they are; say if they go ahead."
- **Work in worktrees but untracked is not covered by any branch:** the P5 record in `fable-queue-1208`, and the
  VA/DoD PDFs in the a73345b3 worktree. These belong to "push the analyses and research passes".
- **The remote-tracking refs were not fetched.** Backup tips are as of the last fetch.
