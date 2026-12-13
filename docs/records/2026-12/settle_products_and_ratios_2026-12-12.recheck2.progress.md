# Progress log: second verification of `settle_products_and_ratios_2026-12-12.md` (finding R1)

Model: Fable 5.2 (`claude-fable-5-2`), named in the system prompt, checked before any work. 12 December 2026.
Task: verify the fix of finding R1 (fix log `.fix2.progress.md`). Only this log and `.recheck2.md` are written.

- Step 1. Read the fix2 log and located the four additions in the record (head note from line 30, 4.3 from line 676,
  section 5 from line 719, section 9 from line 893). Next: read the additions in full, diff against the index,
  recompute the values.
- Step 2. Read the four additions in full (record lines 30 to 36, 676 to 686, 719 to 724, 893 to 896), the first
  verification's section 3 (R1) and K3 in `_checks.py` (lines 31 to 36) and `_checks.txt` (lines 16 to 20). K3's
  cases are "A halved", "both halved", "A halved, B doubled" from rest A = B = 1: no rise from a tie, as the addition
  says.
- Step 3. Diff of the record against the staged copy (the text the first verification read): 31 lines inserted, 0
  removed or altered. `_checks.py`, `_checks.txt`, `.check.md`, `.mech.md`, `.recheck.md`: no unstaged change.
- Step 4. Recomputed with K3's law, K = 0.001: rest A = B = 1 gives 0.968873; A = 2, B = 1 gives 0.999002; A doubled
  from the tie +0.03110; A halved from rest A = 2, B = 1 gives -0.03016; A halved from the tie -0.48496 (K3's -0.485).
  Minimum for the rise 0; product +1; unit-slope sum of the edge +1. All the additions' numbers hold. Beyond the
  record: the same rise at K = 1 gives +0.534 and at K = 1000 gives +0.998, so the +0.03 is the tight-binding case,
  which both additions state (K = 0.001; "with tight binding").
- Step 5. Mechanical: the additions' bold markers pair (10 markers); longest line of the record 428 characters; the
  files the additions name exist; the word the owner asked not to be used is in none of the added lines nor in the
  fix2 log. No citation or quotation of a source added or changed, so no source needed re-reading.
- Step 6. Verdict: R1 met. Nothing blocking. Three non-blocking notes written in `.recheck2.md`. Report written.
- Done.
