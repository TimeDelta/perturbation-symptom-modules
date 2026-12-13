# Second verification of `settle_products_and_ratios_2026-12-12.md`: finding R1

Model: Fable 5.2 (`claude-fable-5-2`). 12 December 2026. Log: `settle_products_and_ratios_2026-12-12.recheck2.progress.md`.
Read: the record as it stands in the worktree (uncommitted), the first verification
(`settle_products_and_ratios_2026-12-12.recheck.md`, section 3), the fix log
(`settle_products_and_ratios_2026-12-12.fix2.progress.md`), and K3 in `settle_products_and_ratios_2026-12-12_checks.py`
and `_checks.txt`. Nothing but this report and its log was written.

## 1. Verdict

**R1 is met. Nothing is still blocking.**

## 2. R1, place by place

The finding asked for a correction by dated addition in three places, the rise case stated with its size, and a
statement that +0.031 is not in the checks script.

| Place | What the addition says | Meets the finding |
|---|---|---|
| Head note (lines 30 to 36) | "they agree only for a complete loss or a tie at rest" is "too wide: read it as 'they agree only for a complete loss, or a fall from a tie at rest'"; a rise of one member from a tie separates the forms | yes |
| Section 4.3 (lines 676 to 686) | "any change" is read as "any fall of one member from a rest where every member is limiting"; K3 tests only falls; the rise derived: 0.9689 to 0.9990, +0.031, against 0 under the minimum and +1 under the product; "the +0.031 value is not in the checks script" | yes |
| Section 5, "Narrowed" (lines 719 to 724) | the bullet read as "one member lost completely, or with any fall of one member from a rest where every member is limiting"; rise: about no change under the minimum, the full fraction under the product and a unit-slope sum (+0.03 against +1); points to 4.3; not in the checks script | yes |

- **Append-only.** The diff against the staged copy, which is the text the first verification read, is 31 lines
  inserted and none removed or altered. Each addition is dated and says the line it corrects is left as written.
- **The numbers, recomputed here** with K3's law, [AB] = ((A+B+K) - sqrt((A+B+K)^2 - 4AB))/2, K = 0.001: rest A = B = 1
  gives 0.96887; A = 2, B = 1 gives 0.99900; the rise is +0.0311. The minimum gives 0, the product +1, a unit-slope sum
  of that edge +1. The earlier value for a fall of an excess member, -0.0302, also holds. The additions mark the rise
  "Derived", which is the right kind of statement for it.
- **K3's table.** The script computes "A halved", "both halved" and "A halved, B doubled" from rest A = B = 1 and
  nothing else, so the addition's sentence that it "supports the fall and nothing more" is correct.
- **Scope of the corrected claim.** "any fall of one member from a tie: minimum and product agree" is what K3 shows
  (-0.485 against -0.5 at tight binding, -0.5 against -0.5 at weak binding). It is no wider than the evidence.

## 3. The log's answers

- **Row 7's sentence left as written** ("a single member's loss does not tell the minimum and the product apart"):
  holds. It says loss, and the first verification found it correct.
- **No new item under section 5, "Sized"**: holds. The finding named three places; the rise is sized in 4.3's
  addition and section 5's addition points there.
- **Checks script and output not edited**: holds. The record says the value is outside the script, which is what the
  finding asked.
- **The section 9 line, added beyond the three places**: acceptable. It is a dated addition, it changes no existing
  line, and the sentence above it ("no check has read the corrected text") had become untrue. See N3 for what this
  report in turn makes untrue.
- **Non-blocking findings of the first verification not applied**: stated in the record's section 9; not blocking.
- **The word the owner asked not to be used**: in none of the added lines nor in the fix log (searched).

## 4. Not blocking

- **N1. "as far from the product" (4.3's addition, line 685).** The rise from a tie is said to be "as far from the
  product as a partial loss of a member held in excess". In absolute terms it is further: +0.03 against +1 (a gap of
  0.97) beside -0.03 against -0.5 (a gap of 0.47). The sentence errs toward understating, and the numbers are beside
  it, so nothing rests on the wording. Suggested, if the record is touched again: "at least as far".
- **N2. The rise is the tight-binding case.** At K = 1 the same rise gives +0.534 and at K = 1000 it gives +0.998
  (computed here, not in the checks script), where the product is right and the minimum wrong. Both additions state
  K = 0.001 or "with tight binding", and the record's row 7 already carries the dependence on binding strength for
  the falls, so the additions do not overstate. A later addition could say it in one clause.
- **N3. Section 9's added line now needs its own dated line.** "no check has read those additions" was true when
  written; this report has read them. When the record is next touched, a dated line naming
  `settle_products_and_ratios_2026-12-12.recheck2.md` keeps section 9 current.
- The first verification's non-blocking findings (its section 4) remain unapplied, as the record says.

## 5. Not done

- No source was re-read: the additions add and change no citation and no quotation of a source, and R1 is a matter
  of the record's own derivation and K3.
- The rest of the record was not read again beyond the passages named above.
- No commit; no file but this report and its log was written.
