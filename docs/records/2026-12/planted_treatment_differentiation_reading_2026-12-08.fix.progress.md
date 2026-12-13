# Progress log: round-2 fix of planted_treatment_differentiation_reading_2026-12-08.md

- 8 Dec 2026. Model stated by system prompt: Fable 5.2 (claude-fable-5-2). Proceeding.
- Step 1. Copied the record and its companion folder as they stand to
  /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S3_round2_prefix/ before any edit.
  Next: read the recheck report and the record's fix_check.txt, re-derive each finding.
- Step 2. Read the recheck report (`...recheck.md`, one blocking finding N1, three minor), the record in full, and
  `fix_check.txt` sections A2 and B, and the two run logs (51 s and 80 s for ten worlds on 8 December).
- Step 3. Wrote and ran my own `fix2_check.py` (output `fix2_check.txt`, in the record's folder) on the page's JSON
  (seeds 0 to 4, f44c5045), `seeds_5_to_9.json` and `seeds_10_to_14.json` (2961b5a5). Synthetic worlds only. It showed:
  - N1 real. Potency varied, grown against module-free, ranked first: 24 / 25 against 25 / 25 of 40 (page), 52 / 55
    against 57 / 54 of 80 (seeds 0 to 9), 27 against 30 of 40 at kappa 4 (seeds 10 to 14), 78 / 82 against 83 / 84 of
    120 (seeds 0 to 14). Paired test for ranked first, seeds 0 to 9, varied, kappa 1: module-free better in 5, equal
    in 3, worse in 2, t p 0.177, Wilcoxon 0.25. Seeds 0 to 14: smallest p for ranked first 0.095 (matched, kappa 4,
    grown ahead); varied 0.353 / 0.653. Seeds 10 to 14, varied, kappa 4: first and top p 0.070, regret 0.0535 against
    0.0487. At the matched dose ranked first and top agreement coincide and grown is level or ahead in every set.
  - Minor 1 real: of the 24 classes at ranks 2 to 4, sign-blind first in 3, unchanged 20, worse 1 (net +3); of the 18
    fifth or worse, first in 2 (net +45); of the 118 first as built, 7 lost (net -7). 41 = 45 + 3 - 7.
  - Minor 2 real: kappa 4 closes 0.1750 of 0.8125 (21.5%).
  - Minor 3 real: no derivation of "three to six minutes"; timings are 179 s (7 Dec), 51 s and 80 s (8 Dec) per ten
    worlds, four workers.
  Next: edit the record in place by anchored replacement; extend section 10.
- Step 4. Edited the record in place by 20 uniquely-anchored replacements (script kept at scratch
  `fable_queue_1208/S3_fix2_work/apply_fix2.py`), then rewrapped the lines the edits made long. Changed: the header
  note; section 0 points 2 and 4; section 1.1 point 4 (0.17, with 0.1750 of 0.8125); section 1.3 (the first-choice
  bullet, with the potency-varied ranked-first cells for the page, seeds 0 to 9, 0 to 14 and 10 to 14 and their p;
  "Why the two orderings differ"; "does not license" point 1); section 7; questions 4 (ii) and 6; section 9 (the two
  new files); section 10 (two pointers in round-1 items 1 and 2, and a new "Round 2" subsection listing the four
  corrections). Nothing disputed, so no line added to the recheck report.
- Step 5. Checked: no occurrence of the old wordings outside section 10's quotations; no line over 120 characters
  that the pre-fix copy did not already hold; the avoided word does not occur in the record or in fix2_check.*.
- Done. Open: nothing. No web page read, no permission request made, no text addressed to an assistant met.
