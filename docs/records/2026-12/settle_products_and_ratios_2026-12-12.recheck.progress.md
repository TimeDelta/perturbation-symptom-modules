# Recheck progress: `settle_products_and_ratios_2026-12-12.md` after its fix

Model: Fable 5.2 (`claude-fable-5-2`), named by the system prompt, checked before any work. 12 December 2026.
Task: for each of the six blocking findings, say whether the corrected record meets it or the fix log's answer holds.
Writes only this log and `settle_products_and_ratios_2026-12-12.recheck.md`.

- Step 1. Read the fix log in full and the corrected record in full (865 lines). Next: the blocking findings in the two
  checks, then the saved sources.
- Step 2. Read the blocking findings of both checks (`.check.md` section 2, B1 to B4; `.mech.md` section 1, B1, B2).
- Step 3. Sources re-read. Saved abstracts in scratchpad `fable_queue_1212/SETTLE-PRODUCTS_pages/pages/`: Thiele and
  Palsson (`c51cfb098bc3566c.txt`), Robinson (`9c4f699cbc30775a.txt`), Schwanhäusser (`a6bdb2e9838cae20.txt`): each
  holds an abstract; the first two say nothing on gene rules, as the corrected line says. Christopoulos and Kenakin
  (`271d01f1de72dbf4.txt`): "altered binding and/or signaling properties" and "a ceiling level to the allosteric
  effect" are there; no equation. Sacher (`653a51b7e1a6d2c8.txt`): occupancy 74%, no threshold. Kacser and Burns, Taggart
  and Li, McShane, Ishikawa abstracts: every sentence the corrected rows 7 and 4.2 quote is there word for word.
- Step 4. The check's saved full texts (scratchpad `check_settle_products/`) re-read around each quoted sentence.
  Hackett: "For all reactions, we applied ...", "an extended form of the convenience kinetics rate law", "for 56
  reactions", "For 50% of the reactions ... (R2 > 0.35)", "For 17 reactions ... supported over any regulation", "29
  reactions for which physiologically-relevant regulation was supported"; equation 8 sums E_h k_cat^h over isoenzymes;
  "If enzymes were running near V_max in all conditions ...". All present. The record's "29 needed one" is a paraphrase
  of "regulation was supported" (slightly stronger than the source; non-blocking). Park: the four qualifications and
  the culture sentence are present and adjacent, in the order the record gives. Ishikawa: 10% against 33% and "other
  rules"; the Rbg1-Tma46 sentence (Fig 6F); Rbg1-TAP is the tagged member.
- Step 5. Recomputed. K3's law, K = 0.001: rest A=2, B=1 gives 0.99900; A=1, B=1 gives 0.96887; change -0.0302 (record:
  -0.030). `configs/curated_drug_targets.csv` in the worktree: 95 rows, 70 marked POSITIVE ALLOSTERIC MODULATOR, on 14
  GABR genes, 5 each (record: 70 of 70). Draft table: "min or product" is in `non_sum_aggregators_2026-12-09.md`.
  New: from a tie (A=B=1) a RISE of one member (A to 2) gives +0.031 under tight binding, 0 under a minimum, +1 under a
  product. So the corrected narrowing "any change of one member from a rest where every member is limiting ... minimum
  and product agree" (4.3) and its twin in section 5 hold for a fall only. Residual of substance B3.
- Step 6. Searched the corrected record for the withdrawn wordings ("two independent", "three independent",
  "not a factor on the output", "physiological default", "were run but not read", "e below 0.5", "no steady state",
  "agree"): they remain only in the head note, as what was withdrawn, or with their conditions. Next: write the recheck.
- Step 7. Wrote `settle_products_and_ratios_2026-12-12.recheck.md`. Result: findings 1, 2, 3, 4 and 6 met (the fix
  log's answer on the owed channel-class source holds); finding 5 met except one residue, R1, still blocking: the
  narrowing's condition "any change of one member from a rest where every member is limiting" (4.3, section 5, head
  note) is true for a fall and false for a rise (+0.031 against 0 under a minimum and +1 under a product). Four
  non-blocking notes (N1 to N4). Nothing else edited; no commit.
- Done.
