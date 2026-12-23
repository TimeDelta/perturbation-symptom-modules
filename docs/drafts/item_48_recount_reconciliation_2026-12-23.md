# Amendment item 48's recount: which number it is (a reading for the owner, 23 December 2026)

A reading, on Fable 5.2, of the registered text against the figures of the v5 rebuild. It settles no decision and
proposes no amendment. The working log is `docs/drafts/item_48_recount_reconciliation_2026-12-23.progress.md`.
In this document "compound" stands for the perturbation type whose data value is `drug`; file names, column names,
data values and quoted registered text keep their own wording.

## The reading in short

- **Item 48 names two populations and keeps them apart; items 49 and 50 run them together.** Item 48's recount is of
  the pairs item 1(d) makes negatives. The "61" are the rows of `configs/placebo_negative_weights.csv`, which item 48
  says may change as a consequence. "Recount of the 61" is the wording of items 49 and 50, not of item 48.
- **"About six pairs" was measured on neither.** It was measured on 8 November 2026 on a third population: the
  never-above-placebo comparison set on the fine crosswalk, 166 pairs. The 61 come from October's 24-symptom table,
  where the comparison set was 65.
- **61 to 72 does not test the prediction.** The two counts differ in crosswalk, in table, in the band fix of
  8 November and in item 48 at once. Nine of the 61 carry symptom names the v5 tables no longer have.
- **The number to report as item 48's recount is 72**, as a count with its build and date. 114, +11 and "41 of 61"
  are not item 48's. The size of item 48's own effect on the v5 tables has not been measured.

## 1. What item 48 says

All line numbers are of `docs/preregistration.md` at commit 312ab595.

The title, line 4490: "**48. Only a measured frequency enters an arm of the never-above-placebo comparison**".

What it amends, lines 4495-4496: "Item 1(d) makes a kept drug pair a labelled negative when its frequency never
exceeds its placebo arm."

The whole of (3), lines 4510-4517:

> (3) **What it moves, and what is not measured yet.** This changes which pairs item 1(d) makes negatives, so the
> amendment comes before the recount and not after it. Decision 9.124's row holds the only measurement, taken on
> 8 November 2026 on SIDER 4.1 and the fine crosswalk: the band fix changed the never-above-placebo set by 49 pairs (23
> newly never above, 26 no longer, 166 in all against 169) and comparing exact values only would change 6 more, so the
> expected effect is about six pairs. It could not be recomputed when this item was written: SIDER's `meddra_freq.tsv.gz`
> is in neither the repository nor the v0.5 release, so the recount, and any change to the 61 pairs of
> `configs/placebo_negative_weights.csv`, runs at the next rebuild of the evidence table, which reads SIDER. Until then
> the registered 61 stand, and the item says so rather than claim a count it cannot take.

The two later items that describe it:

- Item 49 (5), lines 4575-4576: "The exact split of band against measurement, like item 48's recount of the 61
  negatives, comes at the next rebuild of the evidence table, which reads SIDER and HPO."
- Item 50 (5), lines 4623-4625: "that rebuild is already owed twice over: for item 49's frequency bounds and for item
  48's recount of the 61 never-above-placebo negatives."

The texts item 48 rests on:

- Item 1(d), lines 1144-1145: "**A kept drug pair whose frequency never exceeds its placebo arm becomes a labelled
  negative** rather than being masked".
- Item 3, lines 1164-1165: "41 of the 61 pairs carry a measured weight and 20 the default, and the weights run from
  0.057 to 0.772 (`configs/placebo_negative_weights.csv`)."
- Decision 9.124, `docs/open_decisions.md` line 244: "Measured on SIDER 4.1 and the fine crosswalk: the fix changes
  the never-above-placebo set by 49 pairs (23 newly never above, 26 no longer; 166 in all, against 169), and comparing
  exact values only would change 6 more, so the remaining intervals matter little."
- The origin of the 61, `docs/label_source_review.md` line 2869: "612 drug pairs have a label entry giving both arms,
  65 are never above placebo, 61 kept pairs become labelled negatives".

## 2. The measurements

Three measurements exist, each on its own table. None of the three can be re-taken in this container.

| When | Table | Judged pairs never above placebo | Kept pairs relabelled as negatives |
| --- | --- | --- | --- |
| October 2026 | `evidence_full_v4`, coarse crosswalk (24 symptoms), bands and intervals at midpoints | 65 (of 612 judged) | **61** |
| 8 November 2026 | SIDER 4.1 and the fine crosswalk (decision 9.124's row names no build) | 169 before the band fix, 166 after; "6 more" on exact values | not reported |
| 22-23 December 2026 | v5 rebuild at commit 753814e9, fine crosswalk (42 constructs), item 48's rule | not reported | **72** |

The December figures were reported by the calling session from
`data/processed/label_selection/better_v2_full_v5_placebo_negative.parquet`. The container that held it has been
replaced, so they are reported measurements of that build and date and were not re-measured here:

- `counts_as_negative` is true on 114 rows: 72 compound pairs never above placebo, 21 gene pairs from
  Phenopacket-Store, 21 trial meta-analysis rows (statin against placebo). 72 of the 114 carry a measured
  `label_frequency`, the same number as the compound pairs.
- 41 of the 61 pairs of `configs/placebo_negative_weights.csv` are among those rows. So about 20 left and 31 entered.

Counted in this checkout on 23 December 2026:

- `configs/placebo_negative_weights.csv` holds 61 rows over 39 compounds, 41 with a measured weight and 20 at the
  default. Every symptom name in it is one of the coarse crosswalk's 24.
- 9 of the 61 rows carry a symptom name that `docs/symptom_crosswalk_fine.csv` does not hold:
  `irritability_or_aggression` 5, `psychomotor_agitation` 2, `suicidality` 2. The v5 selections are built on the fine
  crosswalk (`scripts/rebuild_data_layer.sh` lines 439 and 443).
- The fetch script still fetches SIDER 4.1 (`scripts/fetch_raw_sources.sh` lines 161-163).

Two figures share the digits "41 of the 61" and are different facts. Item 3's 41 are the pairs with a measured
weight. The calling session's 41 are the pairs still relabelled on v5. Nothing read here says they are the same pairs.

## 3. Reading of question 1: which population

**Item 48's recount is of the pairs item 1(d) makes negatives: kept compound pairs never above placebo.** The
sentence that introduces the word says so: "This changes which pairs item 1(d) makes negatives, so the amendment comes
before the recount and not after it" (lines 4510-4511).

**The 61 are a separate, dependent thing in item 48's own grammar.** Line 4515 reads "the recount, and any change to
the 61 pairs of `configs/placebo_negative_weights.csv`". The recount is one thing and the change to the weights file
another, joined by "and". On the October table the two had the same members, which is why the number 61 serves for
both.

**The 166 is neither.** Decision 9.124's row calls it "the never-above-placebo set" on the fine crosswalk, which
reads as the wider set: every judged pair never above placebo, kept or not. The row does not say so outright. The code keeps the two counts apart (`experiments/build_label_selection.py` lines 408-410:
`of_them_never_above_placebo` and `kept_pairs_set_aside`), and only a kept pair is relabelled (line 144). In October
the wider set was 65 against 61 kept. In November, on the fine crosswalk, it was 166, and the kept count was not
reported.

**So item 48 does use two populations, and it is items 49 and 50 that read them as one.** Item 48 gives its prediction
on the 166-set and its consequence on the 61 without saying that these are different sets on different crosswalks. The
phrase "recount of the 61" at lines 4576 and 4625 then joins them into a single number.

## 4. Reading of question 2: is 61 to 72 consistent with "about six pairs"

**It is neither consistent nor inconsistent, because the comparison does not test it.** The prediction is a difference
between two rules on one table. 61 to 72 is a difference between two tables.

What lies between the 61 and the 72, besides item 48:

- **The crosswalk.** The 61 are on 24 symptoms, the 72 on 42 constructs. Nine of the 61 cannot be retained by name,
  which is nine of the roughly 20 that left. Pairs on the 22 construct names the coarse crosswalk does not hold can only appear as entries.
- **The band fix of 8 November.** The 61 were counted with bands at their midpoints. By decision 9.124's row that fix
  alone moved 49 pairs of the wider set on the fine crosswalk.
- **Everything else since 12 October**: the perturbation set, the label sources and the selection the kept rule reads.

The three explanations the task offers:

- **Phenopacket and trial negatives sharing the flag: not the cause of 61 to 72.** They explain 72 against 114, which
  is a different gap. The 72 already leave them out.
- **The SIDER version: not the cause.** All three measurements read SIDER 4.1.
- **Two populations read as one number: yes, and more than two.** "About six" belongs to the 166-set of November;
  the 61 belongs to October's coarse table; the 72 to December's fine one.

**What would test the prediction** is the v5 selection built twice on one evidence table, once with
`states_a_number` and once with `states_a_point_estimate`, with both summary counts read each time. That was not among
the figures reported, and the tables are gone.

One thing can be said from arithmetic alone. About 11 of the 52 pairs that could have been retained by name were not.
Item 48 can be responsible for some of them and cannot be shown responsible for any.

## 5. Reading of question 3: which number is "item 48's recount"

**Report 72**, in these words or close to them: on the v5 rebuild of 22-23 December 2026 (commit 753814e9), under item
48's rule, item 1(d) makes 72 kept compound pairs labelled negatives. It is a count. It replaces the 61 as the count
of item 1(d)'s negatives on the current tables, and it is not comparable with the 61 pair for pair.

Do not report as item 48's:

- **114.** It adds the 21 Phenopacket-Store and 21 trial meta-analysis rows of decision 9.92, which share the column
  and are no part of item 1(d).
- **+11, or "20 out and 31 in".** That is the movement between two tables, most of it not item 48's.
- **"41 of the 61 retained".** It is a fact about the weights file against the v5 selection, and it collides with item
  3's "41 of the 61", which means something else.
- **"About six".** It is a November estimate on the 166-set, still unmeasured on v5.
- **166 or 169** as a count of negatives. They count judged pairs, kept or not.

**Item 48's effect has no measured number yet.** If a sentence needs one, the true sentence is that it is owed.

## 6. What follows for the weights file

This is observation, not a proposal. `run_main_model.placebo_negative_weight_matrix` matches the file by perturbation
id and symptom name, and its docstring says the file "is written against one evidence table". Against the v5 selection
the file's weights would act on 41 pairs, and 31 of the 72 relabelled pairs have no row. Item 48 foresaw "any change
to the 61 pairs" at this rebuild. `tests/test_placebo_negative_weights.py` line 88 holds the file to 61 rows and 41
measured.

## 7. Questions only the owner can settle

1. **Is 72 accepted as item 48's recount**, to be recorded with its build and date, given that the v5 tables it was
   read from are no longer on disk and it cannot be re-read until the next build?
2. **Should item 48's own effect be measured** at the next build (the selection under both rules on one table), or is
   the count enough and the "about six" left as November's estimate?
3. **Does the wording "recount of the 61" in items 49 (5) and 50 (5) stand**, or is it to be corrected by a dated
   addition? Item 48 (3) itself gives the prediction on one set and the consequence on another without saying so.
4. **The weights file**: is it to be rebuilt for the 72 on the fine constructs, which changes the registered "41 of
   the 61" of item 3, and in the meantime what weight do the 31 pairs without a row take?
5. **The nine pairs on the three split symptoms** (`irritability_or_aggression`, `psychomotor_agitation`,
   `suicidality`): do their arm sizes carry over to the fine constructs they were split into, or is each fine pair
   read afresh?

## 8. Limits of this reading

- No data table was read. `data/processed` and `data/raw` are absent and `pyarrow` is not installed. The December
  figures are the calling session's.
- Which pairs left and entered is not known here, only how many. The nine-by-name figure assumes the v5 symptom names
  are the fine crosswalk's `target_symptom` values, which the build flags imply and no table confirmed.
- Decision 9.124's row does not name the build its 166 and 169 were taken on, and does not say how many of the 166
  were kept pairs.
- The two draft files are not yet in `configs/documentation_registry.json`.
