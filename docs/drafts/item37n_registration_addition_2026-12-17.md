# Item 37n: the addition the five rulings owe, and the diagram correction that goes with it

Status: a draft of 17 December 2026. Nothing in it is registered or stamped. It holds, ready for a session that can
refresh the repository's copy of the study sheet, the text to add to item 37n of `docs/preregistration.md` and the
correction the "as decided" propagation-channels diagram needs before that text lands.

## 1. Why the two land together

Study-sheet diagram `098c9a09-8f0f` declares item 37n among the items it depicts and fingerprints the item's own text
(`configs/study_sheet_diagrams.json`), so any change to that text fails
`tests/test_study_sheet_diagrams_current.py` until the diagram is checked and re-stamped. Re-stamping is the record
that a session looked and found the diagram right, or corrected it first
(`experiments/check_study_sheet_diagrams.py`). This session looked at the diagram's source,
`docs/study_sheet_figures/sources/098c9a09-8f0f.jsx`, and it is not right: one line of it states a cost that decision
9.184 of 17 December 2026 has since ruled out.

## 2. The correction the diagram needs

Diagram `098c9a09-8f0f`, "Propagation channels, as decided (items 37b, 37f, 37n)", figure
`13b_propagation_channels_as_decided`. In its "Region-by-class channel groups for the regions the labels hold (37n)"
box, the text with id `rg-b` reads:

> midbrain source nuclei; the histaminergic projection. Weights from the Siletti dissections [P 18]

The weights clause is what 9.184 ruled out ("No weight for now"), so it no longer describes what is decided. Proposed
wording, of about the same length so the box does not overflow:

> midbrain source nuclei; the histaminergic projection. Presence-only edges, no region weight (9.184)

Nothing else in the box needs changing. The line `rg-a` lists the four terminal regions, which the five rulings of
9.183 confirm rather than change, and `rg-c` describes the structure itself, which they do not touch.

## 3. The text to add to item 37n

To be added at the end of the item, after the sentence that records its costs and before or after the `[P 18]`
sentence as the registration's own order asks. The wording of the five rulings is the session's proposal that the
owner accepted, not the owner's own words, as rows 9.183 and 9.184 both record:

**Five rulings on how the projection table is sourced, and one on its weights** (the owner, 17 December 2026,
recorded as decisions 9.183 and 9.184: "Go with picks", "Record the five", "No weight for now"). **The dissections of
each region**: dorsal striatum CaB and Pu; ventral striatum and nucleus accumbens NAC alone; prefrontal cortex A46,
A44-A45, A32, A25, A14 and A13, the anterior cingulate and insula dissections left out; hypothalamus all nine HTH
dissections. **A human tissue-content measurement counts as the second source of a row**, recorded on the row as
tissue content and not as a tracing or fibre study. **A mouse source counts as a second source only where the first is
human or primate.** **The histaminergic projection, which this item names without a terminal region, ends in
prefrontal cortex and hypothalamus.** **Each row is built as a presence-only edge from the abstracts and flagged as
abstract-only**, no edge weight being taken from them. **The region-by-class weights are not built**: decision 9.155
made three of the four projecting classes HPA types, HPA's per-type table carries no dissection labels, and so the
cost recorded above of "region-by-class weights from the atlas's per-dissection files" is not met by a build made
under these rulings; the regional structure carries only its projection edges until a source for a weight per class
and region exists. **The table built under them is `configs/item37n_regional_projections.csv`**, held to the rulings
by `tests/test_item37n_projections.py`: 13 of the 16 projections as presence-only edges with two independent sources
each, and rows N3, S4 and D4 recorded as absent, no primate or human source naming their nucleus of origin after the
sourcing passes of 28 November and 17 December 2026. `[P 18]` stays open for those three rows and for the weights.

No `Amends:` trailer is owed: the trailers carry changes to the registered rules of `configs/registered_rules.json`,
and item 37n's regional structure is in none of the thirteen.

## 4. The steps, in order

1. Correct `rg-b` in the doc, in widget `098c9a09-8f0f`, as section 2 gives it.
2. Add section 3's text to item 37n in `docs/preregistration.md`.
3. Read the widget and the prose view through the docs connector and export the tab as Markdown, all at the new
   revision.
4. `PYTHONPATH=. python experiments/extract_study_sheet_reads.py --sources 098c9a09-8f0f --view-out <scratch>/view.xml
   --export-out <scratch>/export.md`.
5. `npm install` in `scripts/study_sheet/`, then `node scripts/study_sheet/render_figures.mjs 098c9a09-8f0f`, and look
   at the PNG before committing it.
6. `PYTHONPATH=. python experiments/build_study_sheet_copy.py --export <export.md> --view <view.xml>`.
7. `PYTHONPATH=. python experiments/check_study_sheet_diagrams.py --stamp 098c9a09-8f0f --revision N`.
8. Run the documentation and decision tests, then commit the amendment, the corrected figure, the refreshed copy and
   the stamp together.

Step 4 is why the session that drafted this could not carry it out: `extract_study_sheet_reads.py` reads the
connector's answers from the Claude Code session transcripts, "the one place they land", and this task's environment
holds no transcript. Steps 1 to 3 and 5 to 8 are otherwise all inside the repository.
