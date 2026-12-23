# Progress log: reading of amendment item 48's recount (23 December 2026)

Appended after every source read. Model: Fable 5.2 (research rule of 25 October 2026). Checkout on `main` at 312ab595.
The record this log feeds is `docs/drafts/item_48_recount_reconciliation_2026-12-23.md`.

## 1. `docs/preregistration.md` lines 4490-4528 (item 48, whole)

- Title, line 4490: "**48. Only a measured frequency enters an arm of the never-above-placebo comparison**".
- (3), lines 4511-4517, holds two different counts in one paragraph:
  - the comparison set, lines 4512-4514: "the band fix changed the never-above-placebo set by 49 pairs (23 newly never
    above, 26 no longer, 166 in all against 169) and comparing exact values only would change 6 more, so the expected
    effect is about six pairs." Measured 8 November 2026 on SIDER 4.1 and the fine crosswalk (line 4512).
  - the weighted pairs, lines 4515-4517: "so the recount, and any change to the 61 pairs of
    `configs/placebo_negative_weights.csv`, runs at the next rebuild of the evidence table, which reads SIDER. Until
    then the registered 61 stand".
- So in item 48's own text "the recount" and "the 61 pairs" are joined by "and": the recount is of the
  never-above-placebo set, and the 61 are a second thing that may change with it.
- `grep` for "item 48" finds later mentions at lines 4532, 4548, 4576, 4624. Line 4576 reads "item 48's recount of the
  61 negatives" - a later item compressing the two.
- Next: read lines 4570-4630 (the later items), then decision 9.124's row, then where the 61 come from.

## 2. `docs/preregistration.md` lines 4572-4576 (item 49 (5)) and 4622-4625 (item 50 (5))

- The task named "the later line about the recount of the 61 never-above-placebo negatives". That wording is not in
  item 48. `grep -n recount docs/preregistration.md` gives four lines: 4511 and 4515 (item 48), 4576 (item 49 (5)),
  4625 (item 50 (5)).
- Item 49 (5), lines 4575-4576: "The exact split of band against measurement, like item 48's recount of the 61
  negatives, comes at the next rebuild of the evidence table, which reads SIDER and HPO."
- Item 50 (5), lines 4623-4625: "that rebuild is already owed twice over: for item 49's frequency bounds and for item
  48's recount of the 61 never-above-placebo negatives."
- So the phrase "recount of the 61" is items 49 and 50 describing item 48, not item 48 describing itself. Item 48 (3)
  says "the recount, and any change to the 61 pairs of `configs/placebo_negative_weights.csv`".
- Next: decision 9.124's row in `docs/open_decisions.md` (the 166/169 and "6 more"), then the origin of the 61.

## 3. `docs/open_decisions.md` line 244 (decision 9.124's row) and `docs/preregistration.md` lines 1155-1166 (item 3)

- 9.124, the 8 November measurement, word for word: "Measured on SIDER 4.1 and the fine crosswalk: the fix changes
  the never-above-placebo set by 49 pairs (23 newly never above, 26 no longer; 166 in all, against 169), and comparing
  exact values only would change 6 more, so the remaining intervals matter little."
- 9.124, the 21 December ruling: "The recount waits on the next rebuild, because SIDER's `meddra_freq.tsv.gz` is in
  neither the repository nor the v0.5 release; by this row's measurement of 8 November the effect is about six pairs,
  and the registered 61 of `configs/placebo_negative_weights.csv` stand until then."
- So "about six pairs" is a statement about the set that numbered 166 (169 before the band fix), on SIDER 4.1 and the
  fine crosswalk, 8 November 2026. The row does not say what graph or release the 166 were taken on beyond that.
- The 61, item 3, lines 1164-1165: "41 of the 61 pairs carry a measured weight and 20 the default, and the weights run
  from 0.057 to 0.772 (`configs/placebo_negative_weights.csv`)." These are "The negatives of item 1(d)" (line 1160).
- Caution noted: item 3's "41 of the 61" (41 with a measured weight) is a different 41 from the calling session's "41
  of the 61 pairs are in the rebuilt set". Same digits, different facts; the record must keep them apart.
- 166 and 61 are different sizes, so they cannot be the same population. Next: item 1(d) at line 1144 (what makes a
  pair "kept"), then the code that builds each.

## 4. `docs/preregistration.md` lines 1144-1146 (item 1(d)); `experiments/build_label_selection.py` lines 31-37, 144-146, 403-411; `mechanistic_pathway_learning/evidence/placebo_arm_comparison.py` lines 1-33; `experiments/label_review/placebo_arm_sizes.py` lines 1-9; `configs/placebo_negative_weights.csv` (61 data rows, `wc -l` 62)

- Item 1(d), line 1144: "**A kept drug pair whose frequency never exceeds its placebo arm becomes a labelled
  negative** rather than being masked". The word "kept" is the hinge.
- Code, line 144: `if keep and comparison is not None and comparison.never_above_placebo:` - only a pair the frequency
  rule would keep is relabelled. A pair judged never above placebo but not kept (frequency below threshold, one
  source) stays set aside and is not a negative.
- The selection's own summary, lines 407-411, writes three nested counts under `never_above_placebo_as_negative`:
  `drug_pairs_with_a_label_entry_giving_both_arms`, `of_them_never_above_placebo`, `kept_pairs_set_aside`.
  Working reading, to be checked against the 10-12 October record: 166/169 is the second (every judged pair never
  above placebo), 61 is the third (those of them that were kept, hence relabelled).
- `placebo_arm_sizes.py` line 6: "The 61 pairs that `--never-above-placebo-as-negative` relabels" - the 61 are the
  relabelled, kept pairs.
- Phenopacket-Store and statin-trial negatives set the same `counts_as_negative` flag (lines 48, 225, 266, 276) with
  an `evidenced_negative_source`; both came with decision 9.92 (ruled 4 December 2026), after the 61 were registered
  (12 October 2026). They are no part of item 1(d) or item 48.
- Next: find where 169, 166 and 61 were each measured (`docs/label_source_review.md`, `docs/research_summary.md`), and
  on which table.

## 5. `docs/label_source_review.md` lines 753-762 and 2869

- Line 2869, the October origin of the 61, word for word: "612 drug pairs have a label entry giving both arms, 65 are
  never above placebo, 61 kept pairs become labelled negatives". Lines 756-758: "`build_label_selection.py
  --never-above-placebo-as-negative` writes the same 61 rows with `counts_as_negative`" into
  `better_v2_full_v4_placebo_negative.parquet`, on `data/processed/evidence_full_v4` (October 2026, 24 symptoms).
- This overturns part of my working reading in entry 4. On the October table the comparison set was **65**, not 166
  or 169. So there are three measurements, not two:
  1. October 2026, `evidence_full_v4`, 24 symptoms: 612 judged, 65 never above placebo, 61 kept and relabelled.
  2. 8 November 2026, SIDER 4.1 and the fine crosswalk (9.124): 169 never above before the band fix, 166 after, "6
     more" if exact values only.
  3. 22-23 December 2026, v5 rebuild at 753814e9 (the calling session's figures): 72 kept and relabelled.
- 65 against 166-169 on the same SIDER 4.1 file means the fine crosswalk alone multiplied the comparison set by about
  2.6. The "about six pairs" was never a statement about the 61 or about a set of their size.
- Next: check whether the symptom names of `configs/placebo_negative_weights.csv` are the 24-symptom names or the
  fine-construct names the v5 selection uses, and what flags the v5 selection is built with.

## 6. `configs/placebo_negative_weights.csv` against `docs/symptom_crosswalk_fine.csv` and `docs/symptom_crosswalk.csv`; `scripts/rebuild_data_layer.sh` lines 213-219, 438-445; `scripts/fetch_raw_sources.sh` lines 161-163; `experiments/run_main_model.py` lines 1139-1181; `tests/test_placebo_negative_weights.py` line 88

- The weights file: 61 rows over 39 compounds, 41 with an effective size and 20 at the default. Every symptom name in
  it is one of the 24 names of the coarse crosswalk.
- The v5 selections are built with `--crosswalk docs/symptom_crosswalk_fine.csv` (rebuild script, lines 439 and 443),
  which holds 42 constructs. Counted in this checkout: 52 of the 61 rows carry a symptom name the fine crosswalk also
  holds; **9 do not**: `irritability_or_aggression` 5 (fine: irritability, aggressive_behavior),
  `psychomotor_agitation` 2 (fine: agitation, restlessness, akathisia), `suicidality` 2 (fine: suicidal_ideation,
  suicide_behaviors). Those 9 cannot be in any v5 set whatever the comparison finds; at most 52 of the 61 could be
  retained by name.
- So of the roughly 20 that left, 9 left by renaming alone and about 11 for some other cause; and the 31 that entered
  can sit on constructs that did not exist when the 61 were counted (18 of the 42 fine names are new).
- SIDER: the fetch script still fetches "SIDER 4.1" (lines 161-163). The 61, the 166 and the v5 build all read the
  same SIDER version, so the SIDER version explains nothing.
- The 61 were counted on `evidence_full_v4` in October, before the band fix of 8 November. So between the 61 and the
  72 lie: the band fix (49 pairs at the comparison-set level on the fine crosswalk), the move to the fine crosswalk,
  every change to the perturbation set and the selection since 12 October, and item 48. One difference, many causes.
- `run_main_model.placebo_negative_weight_matrix` matches the file by perturbation id and symptom name and records
  `pairs_matched`, `pairs_not_in_this_evidence_table` and `pairs_the_weight_acts_on`; its docstring says the file "is
  written against one evidence table". `tests/test_placebo_negative_weights.py` line 88 asserts
  `len(table) == 61 and len(measured) == 41`.
- `configs/documentation_registry.json` has no entry for these two drafts; registering them is left to the calling
  session, since this pass writes the two draft files only.
- Next: write the record.

## 7. Record written; one correction to entry 6

- **Correction to entry 6:** it said "18 of the 42 fine names are new". Counted again: 22 fine names are not coarse
  names, and 4 coarse names are not fine names (`increased_appetite`, `irritability_or_aggression`,
  `psychomotor_agitation`, `suicidality`); 24 - 4 + 22 = 42. The record carries 22.
- The record is `docs/drafts/item_48_recount_reconciliation_2026-12-23.md`. Reading: item 48's recount is of item
  1(d)'s negatives, the number is 72 on the v5 rebuild of 22-23 December 2026 at 753814e9, and item 48's own effect is
  unmeasured. Five questions are left for the owner in its section 7.
- Nothing else was edited. Not done: the registry entries for the two drafts, and any measurement.
