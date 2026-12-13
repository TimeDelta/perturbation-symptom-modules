# Progress log: applying the check's minor findings to `decision_9166_recount_check_2026-12-08.md` (8 December 2026)

Model stated by the system prompt: Fable 5.2 (`claude-fable-5-2`). A Fable model, so the work proceeds.

- Step 0. Read the record, the check report (`decision_9166_recount_check_2026-12-08.check.md`, six minor findings,
  nothing blocking) and listed the record's folder. No earlier fix log or fix section existed. Copied the record and
  its folder as they stood to `scratchpad/fable_queue_1208/S6_round2_prefix/` before any edit.
  Next: re-check finding 1 (the GTEx hash in the item 37a build record).
- Step 1 (finding 1, real). Read `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md` line 39 in the
  worktree and on `origin/main` (`5a6cd996`): it gives `b951fd32...7a98294` for the GTEx file. `sha256sum` of
  `data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz` in the main checkout today: the same value
  (HPA file `a6cd5e14...` unchanged too). A `grep` of docs, scripts, configs and experiments finds the hash in that
  one file only. `scripts/fetch_raw_sources.sh` line 155 still carries no pin. Next: findings 3, 4, 5 on the files.
- Step 2 (findings 3, 4, 5, all real). Wrote `decision_9166_recount_check_2026-12-08/recount_pairs.py`, ran it on
  the two files, output saved beside it as `recount_pairs_output.txt`. Showed: 19,706 genes in both; inside GTEx 78
  pairs rho 0.8724 to 0.9974 (lowest: either cerebellar tissue against spinal cord; the 55 pairs with no cerebellar
  tissue 0.9052 to 0.9974; 7 pairs under 0.90, each with a cerebellar tissue); inside HPA 55 pairs 0.9303 to 0.9855;
  across the sources 143 pairs 0.7588 to 0.8600 (highest: hypothalamus). Margin: 0.012 under the lowest inside GTEx,
  0.070 under the lowest inside HPA. The check's figures reproduced. Finding 4: NANOG (one GTEx row, 0.021) and SHOX
  (two rows, 0.045 and 0.0) both have GTEx rows under their HPA symbol, so they are among the 1,051, not the 166.
  Finding 5: AQP7B, CPHXL2, XNDC1N have a GTEx row whose Description is the Ensembl id (0.081, 0.234, 0.583), as
  `recount_supplement_output.txt` line 4 already showed. Beyond the finding, a count of my own (inline, pandas, same
  rule as `recount.py`; 1,283 and 232 reproduced): 4 of the 51 are unnamed in GTEx in the same way (MSANTD7 12.4,
  PANO1 5.0, SYT15B 1.3, TUBA3FP 4.3), so "renamed" is inexact for the 51 as well. Next: edit the record.
- Step 3. Read the row's passage on `origin/main` (`5a6cd996`): it says "renamed genes such as BLTP2" for the 51 and
  "the pinned files". Applied 15 uniquely-anchored replacements to the record (script
  `scratchpad/fable_queue_1208/S6_fix_work/apply.py`, each anchor asserted to occur once): findings 1 (section 2
  cell, section 8 note), 2 (option (c)), 3 (section 1, three table rows, a paragraph, "the two sources"), 4 (the
  proposed passage, the two "pinned files" phrases of the record itself, the shorter correction), 5 (rows for the 15
  and the 51, the passage). Finding 6: copied the pass's log beside the record (`cmp` identical) and noted the
  registry for the session; `configs/` not touched.
- Step 4. Appended "Corrections after the check (8 December 2026)" to the record. No finding disputed, so no line
  was added to the report. Nothing committed. Open for the session: registry entry; the owner's two questions of
  section 7 stand.
