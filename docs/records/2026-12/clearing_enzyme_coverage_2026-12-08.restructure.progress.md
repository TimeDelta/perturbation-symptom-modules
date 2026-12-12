# Restructure of clearing_enzyme_coverage_2026-12-08.md to the append-only rule: progress log

Engineering on Opus 5.5, 12 December 2026. Text is moved verbatim by script; no record text is retyped.

## Step 1 (done)

- Saved the in-place working copy (rounds 14 and 15 edits) as
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P5_pages/record_inplace_r15.md`
  (941 lines), byte-identical to the working copy (cmp).
- Saved main's committed text (origin/main 7b93828f, identical to HEAD c0821458 for this file, SHA-256 94d03281...0572)
  as `record_main_7b93828f.md` beside it (569 lines).
- Next: find the filing note's extent and diff the in-place copy against main's text without it.

## Step 2, the diff (done)

- The filing note is main's lines 2-47 (46 lines: a blank line, then the note as a block quote). Main without it is
  byte-for-byte the copy in `.claude/worktrees/fable-queue-1208` (523 lines), so every difference below is an edit
  made in the fable-queue-1212 working copy, not a filing edit.
- Changed or added hunks, main line numbers against in-place line numbers:
  - head opening paragraph: main 51 -> in-place 5-6 (paragraph in-place 3-8; one word replaced by thirteen, dated
    12 December). Not on the brief's list of parts.
  - head waiver bullet: main 75-77 -> in-place 30-41 (the second bullet, in-place 27-35, corrected; a new dated
    bullet, in-place 36-41, naming rounds 14 and 15).
  - section 0: main 84 -> in-place 48-79 (section in-place 46-80).
  - section 3: main 121 -> in-place 116, the last row of the table of sources, corrected (dated 12 December, round 15).
    Not on the brief's list of parts.
  - section 9: main 466-527 -> in-place 461-585 (section in-place 459-586; 9.1 heading changed, 9.3 added).
  - section 11: main 565 -> in-place 623-770 (section in-place 621-771).
  - section 12: main 569 -> in-place 774-941 (section in-place 772-941, with 12.1-12.4; 12.4 is the works list).
- Decision: the two unlisted hunks are carried too, so that no edit of the rounds is lost and the step-3 check can
  pass: the head's opening paragraph whole, and section 3 whole by its heading. The appended block's first paragraph
  names them. Next: write and run the restructure script.

## Step 2, the write (done)

- Script: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/restructure_clearing_record.py`.
- The record is now 1106 lines: main's 569 lines unchanged, a blank line, and the block from line 571, headed
  "## Added 12 December 2026 (rounds 14 and 15, on Fable 5.2)", its own paragraph at lines 573-580, then the parts
  verbatim from the in-place copy: in-place 3-8 (head opening paragraph), 27-41 (waiver bullet as corrected and the
  dated note), 46-79 (section 0), 100-116 (section 3), 459-585 (section 9), 621-770 (section 11), 772-941 (section
  12 with 12.1-12.4; 12.4 is the works list). Block headings at new lines 605, 640, 658, 786, 937.

## Step 3, the checks (done)

- Script: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/check_clearing_record.py`.
- Main's text is a string prefix of the new file; `append_only_violation` against HEAD returns None;
  `tests/test_documentation_process.py -k "append_only or records"`: 2 passed.
- In-place lines added or changed against main's text without the filing note: 460 (425 non-blank); main lines they
  replace or remove: 42. All 425 non-blank added lines are in the appended block, none missing; all 460 are in the
  new file. Each of the seven parts is a contiguous verbatim slice of the in-place copy inside the block.
- Nothing committed.
