# Fix log 2: the blocking finding of the verification of `settle_products_and_ratios_2026-12-12.md`

Model: Fable 5.2 (`claude-fable-5-2`), named in the system prompt, checked before any work. 12 December 2026.
Task: apply finding R1 of `settle_products_and_ratios_2026-12-12.recheck.md` (residue of substance B3, third problem).
The record is treated as append-only: corrections are dated additions, no existing line is edited. No commit.

- Step 1. Read: the record's head note (lines 19 to 28), row 7 (318 to 391), section 4.3 (644 to 666), section 5
  (676 to 721), section 9; the recheck's section 3 (R1, lines 123 to 144); K3 in `_checks.py` (lines 31 to 36) and
  `_checks.txt`; the first fix log's account of B3. Confirmed: K3's script computes only "A halved", "both halved"
  and "A halved, B doubled" from rest A = B = 1, so it holds no rise from a tie.
- Step 2. Recomputed with K3's law, K = 0.001: rest A = B = 1 gives 0.96887; A = 2, B = 1 gives 0.99900; relative
  change +0.0311 (the verification's +0.031 confirmed). Minimum: 0. Product: +1. Unit-slope sum of that edge: +1.
  Also re-confirmed -0.0302 for the excess-member fall (rest A = 2, B = 1, A halved), the value already in the record.
- Step 3. R1 fixed, by four dated additions ("Addition of 12 December 2026"), with 0 existing lines removed or
  altered (checked by diff: 0 removed, additions only):
  - head note: a new quoted paragraph after the correction note: read "a complete loss or a tie at rest" as "a
    complete loss, or a fall from a tie at rest"; a rise from a tie separates the forms; names the recheck and this log;
  - section 4.3, after the complex bullet: read "any change" as "any fall of one member from a rest where every member
    is limiting"; K3's table tests only falls; the rise derived (0.9689 to 0.9990, +0.031, against 0 and +1; "+0.03
    against +1"); the statement that +0.031 is not in the checks script, as for -0.030;
  - section 5, "Narrowed", after the complex bullet: the same reading, the rise (+0.03 against +1, product and
    unit-slope sum), pointing to 4.3's addition; says the value is not in the checks script;
  - section 9, "Checks": a dated line that a verification has read the corrected text and that its blocking finding
    is applied by the additions; non-blocking findings not applied; no check has read the additions. Added because
    the line above it ("no check has read the corrected text") was made untrue by the verification.
- Step 4. Answered, not changed:
  - Row 7's sentence "a single member's loss does not tell the minimum and the product apart" is left as it is; the
    verification found it correct (it says loss).
  - Section 5 "Sized" got no new item for the rise: the finding asks for the three places only, and the rise is
    sized in 4.3's addition.
  - `_checks.py` and `_checks.txt` not edited (task: only the record and its own table); +0.031 stays outside the
    script and the record says so.
  - The verification's non-blocking findings were not applied.
- Step 5. Citations and quotations: no work added or removed; no quotation of a source added or altered. The
  additions quote only the record's own earlier words and K3's column labels. Bold markers pair. The word the owner
  asked not to be used is in none of the additions nor in this log; the record's two earlier occurrences (line 519, a
  file name; line 595, a quoted triple) were there before and are not touched.
- Done.
