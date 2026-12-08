# Progress log: recheck (round 1, 8 December 2026) of label_view_audit_9165_2026-12-07.md

- Step 0. Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Next: list the files, diff the record against the pre-fix copy.
- Step 1. Read the check (`.check.md`, with the fixer's appended lines), the brief, the round-1 outcome, the fix log;
  diffed the record against the pre-fix copy (`fable_queue_1208/S5-D_round2_prefix/`). The diff touches only the
  Status, the third paragraph, notes in 0.1, 0.5, 1c and 7, row C4, section 1 and 5 (D1), the new last bullet of
  section 6 (D3) and the new section 8. The check file has lines appended only; `.bib` and `.progress.md` are
  byte-identical to the pre-fix copies. Working files of this recheck: `fable_queue_1208/S5-D_recheck_work/`.
- Step 2. D1: `git log -1 6d7d7d61` = 2026-10-11T21:27:43-04:00 = 12 October 2026 01:27:43 UTC; the commit adds
  `docs/comparative_checks.md` (17 lines), sentence at its line 16; at `f79c98c4` the sentence is line 22 of
  `docs/generated/comparative_checks.md`. Holds. No other "11 October" for the file is left in the record.
- Step 3. D2: `git rev-list --count f79c98c4..5a6cd996` = 65; row 9.165 (line 275) and row 9.104 identical at both
  commits; point (6) and the status cell read as quoted. Full messages of the 65 commits searched for the ten words:
  6 match (the fixer's six, same hashes); subjects alone: 1. The check's "13" is not reproduced; all six read by
  subject: regenerated pages, root-finder, test 1 regeneration. Files added under docs and experiments: 18, none
  mentions AUPRC or AUROC. `git fetch origin main`: origin/main is still `5a6cd996`.
- Step 4. Rows changed between the commits: 9.76, 9.81, 9.92, 9.97, 9.107, 9.112, 9.133, 9.135, 9.151, 9.154, 9.155,
  9.157, 9.162; new 9.166 (as section 8 lists). Row 9.135: line 256, 1,867 to 5,172 characters; quoted heading
  found. Row 9.92: line 212, heading unchanged, the quoted ruling and the status-cell phrase found. Text added to
  every changed row searched for score, pilot, validation, lockbox, held-out, baseline, AUPRC, AUROC: nothing that
  links a choice to a real-label score. Search terms of section 8 over all rows: only 9.165 matches, as stated.
- Step 5. Registration: `git diff --numstat` = 188 added, 6 removed (3,930 to 4,112 lines, net 182). Section 8 says
  "gained 194 lines": wrong (194 = 188 + 6). First changed line is 1571; 1568 is the hunk's first context line.
  Minor, both. Term counts in the added lines as the fix log says; "It is outcome-blind: no held-out set has been
  drawn" found twice. No prereg line the record cites lies in 1560-1580.
- Step 6. D3: page at `5a6cd996` read; `git log --follow`: first commit `bd5e0725` 9 October 2026, last
  regeneration 22 October 2026. Script lines 145-147 read only `perturbation_type` and `perturbation_label`; first
  version lines 120-121 the same; docstring "Reads no lockbox outcome" and "labels each measurement with its major
  binding protein, so the direction can be scored against that label" found; page: "AUROC for orosomucoid", "**27
  of this study's 154 drug perturbations have one**"; research summary line 333 (both commits) is the row dated
  2026-10-09 with the quoted sentence and names the page. The fixer's dispute holds on the evidence.
- Step 7. D4: `S5_work/qsearch.py` on the pre-fix record against `S5_work/tree_f79c98c4`: "140 distinct quotations of
  20+ characters; 14 not found" (12 phrases of the passes or brief, one search pattern, the marker). On the edited
  record against exports of both commits plus the check: 156, 11 not found, none of them a repository quotation.
  Double quotes pair; bold markers pair.
- Step 8. Sections 0.1 and 7 re-read: nothing ruled; the owner's two sentences quoted as the row has them. No
  outside source, licence or identifier in the new text. Report written. Verdict: sound, three minor points.
