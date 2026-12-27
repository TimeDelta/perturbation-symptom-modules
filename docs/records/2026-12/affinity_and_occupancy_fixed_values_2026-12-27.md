# Affinity and occupancy: what stands in place of a learned value (Fable pass for decision 9.191)

Class: record. Recorded 27 December 2026. Append only.

> **STOPPED AT A MODEL FALLBACK, NOT FINISHED.** The pass ran on Fable 5.2 through the repository reads, the GtoPdb
> refusal and the block (c) computation, and then the session's model changed to Opus 5 mid-pass. Under `CLAUDE.md`,
> "Models", a research step whose model falls back from Fable "is stopped and reported, not finished on the fallback
> model", so **no recommendation for any of the three blocks was written, and none should be read into what follows**.
> What is below the line was gathered or computed ON FABLE and is on disk; the only text written after the fallback is
> this banner and the stop entries in the progress log, which state facts about the pass rather than about the
> physiology. A restarted Fable pass reads this file, the progress log and the saved files first and continues from
> the last logged step. The session may wish to rename this file to say so, as it did for
> `docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27.written_after_fallback_to_opus48.md`.

**Filing note.** This is a Fable pass (Fable 5.2) for decision 9.191, started 27 December 2026 on the repository at
`3eb2d8f4`. The owner, asked whether each block the session placed under the ruling stays at its start value,
answered "Put each to a fable pass please". This pass takes three blocks, all about affinity and occupancy, and asks
of each: if the value is no longer learned from the labels, what does the physiology lose, and what stands in its
place (a sourced point value, a sourced range propagated through the calculation, or keeping it learned). The blocks
are (a) amendment item 37g's affinities other than HTR1A, (b) D2's headroom of 8.1 with bounds 3.8 and 11.5, and (c)
amendment item 37h's per-pair offset. **Status: IN PROGRESS; this line is replaced when the pass finishes.** The
progress log is `affinity_and_occupancy_fixed_values_2026-12-27.progress.md` beside this file. Nothing here is ruled;
each recommendation is the owner's to take one by one.

Every claim below is a quotation from a source with its address, saved copy and SHA-256, a reading of the repository
with path:line and a short quotation, a computation with its inputs shown, or marked "needs further sourcing".

## What was gathered on Fable before the stop

Everything in this section was read or computed on Fable 5.2 on 27 December 2026. It is inputs for a restarted Fable
pass, not findings: no block has a recommendation, and nothing here is appraised.

### Repository readings (path:line, exact quotations)

- `docs/open_decisions.md:301` (row 9.191) places under the ruling "amendment item 37g's clamped affinities, 37h's
  learned occupancy share" and leaves "the rest of the exception list" open; it names HTR1A as one of the three
  blocks it could not place, "whose clamp item 37g widened to 0.2 to 9 nM 'to span the dispute'".
- `docs/open_decisions.md:280` (row 9.170): "A parameter outside the set stays at the value it starts from, its
  sourced value where one is sourced", and the owner's ground, "the no-learned-per-edge rule is about params that
  would apply to almost all edges."
- `docs/preregistration.md:3255` on (item 37g): the affinities are "learned from the first build, inside their
  clamps, and no two-build screen is run", "each initialised at the midpoint of its range, which makes the midpoint a
  starting point and not a claim"; and for (b), "a headroom of 8.1 with bounds 3.8 and 11.5 from the pooled human
  depletion studies, the lower bound soft because the depletion behind it was incomplete", with the owner's
  justification quoted there, "make the D2 bound soft since it's depletion was incomplete", and the item's own reason
  for the asymmetry, "since incomplete depletion biases a measured occupancy downwards and so weakens the floor it
  implies and not the ceiling."
- `docs/preregistration.md:3294` on (item 37h): "a pair with no sourced value starts at the median of the sourced
  pairs of its class in log space, with a per-pair offset shrunk toward the class value and a soft clamp to the
  class's sourced range whose strength is set by the evidence prior", class being "the GtoPdb family of the protein,
  pinned release, crossed with the pair's mode of action", with the k = 3 back-off and "never below mode"; and "The
  fallback is not used for receptor ligands at all".
- `docs/item37_rulings_draft_2026-11-13.md:584-586`: "of the 431 receptor proteins in v5, 83 have a sourced or thin
  affinity and **45 of those carry a GtoPdb range** (35 class A and 9 class C GPCRs and one Cys-loop receptor; 32 are
  drug targets)". At `:577` the draft states why a midpoint is a construction: "GtoPdb gives no median for the
  receptors that matter (D1-D5, 5-HT1A, 5-HT1B, 5-HT2A, M1-M4 carry ranges only), so a midpoint there is the
  session's construction and is recorded as such under the modelling rule." At `:605-607` the counting note: "20
  parameters is 0.005 per cent of the nominal 405,908 [...] the reason to prefer a fixed value is that a free
  parameter can absorb error from elsewhere in the model and hide it, which the bounds limit but do not prevent."
  At `:698-708` the D2 passage, and at `:951-963` the AMPT incompleteness and the softening of the floor.
- `docs/records/2026-11/item37g_pass_check_2026-11-28.md` (the Fable check of 28 November 2026, which re-derived the
  ranges from the release file): "182 agonist pKi/pKd ranges on 104 targets", "**169 of the 182 ranges rest on GtoPdb
  alone.** The rows say so and name what to try; nothing was tried for them, by the pass or here", "13 pairs have
  ChEMBL, a second curation of overlapping papers, not an independent measurement". On D2: row 380 "D2 occupancy 11%,
  headroom 8.1 | **holds** | Verbatim in the abstract; (1-0.11)/0.11 = 8.09. Full text still not held"; rows 381 and
  382 hold the 3.8 and 11.5 arithmetic with the note "That Laruelle 1997 sets the 21% remains an inference" and
  "Attribution remains an inference"; and under second sources, "D2 occupancy: one source in the strict sense (the
  meta-analysis); the primary abstracts are its probable inputs." Also, for (a)'s dispersion question, the check's
  HTR1A correction: "Human recombinant [3H]8-OH-DPAT binding is 18 values [...] 0.62-9.5 nM, median 1.55; one inside
  GtoPdb's 0.2-0.794 nM".

### The GtoPdb refusal (block (a)'s direct route)

`https://www.guidetopharmacology.org/DATA/interactions.csv` now answers 302 to `/login.jsp`; the repository's reader
recorded `"read": false` with the reason quoted in the progress log, step 2. The REST API needs the owner's key. So
block (a) cannot re-derive the 45 ranges here; `data/raw/` is absent on this machine too. The second route
`CLAUDE.md` prescribes, the curators' own publications, was **not yet read when the model fell back**.

### The block (c) computation (its inputs and its outputs)

A computation, not a source. Inputs: the two tables the stopped 37h pass filed,
`docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27/pairs_summary.csv` (1,397 reconstructed pairs) and
`work/values_database.csv` (4,528 value rows from ChEMBL_37 and GtoPdb 2026.3.1), both gathered on Fable before that
pass's own fallback. Script and outputs:
`data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/scripts/class_median_miss.py`,
`class_median_miss.out.txt`, `class_median_miss_<quantity>_<leave>.csv`.

Method: keep human, subunit-specific, nM rows; take each pair's median p (= 9 - log10 nM) per quantity type; for each
such pair, form the class centre from the *other* pairs (leaving out either that pair alone or its whole compound),
at class = GtoPdb family x ChEMBL action type, backing off at fewer than k = 3 others to GtoPdb type x action and then
to action alone, never below; report the signed and absolute miss in log10 units. **Two departures from the
registration, both limits of this computation**: the registered mode is the "eight-value rule over the ChEMBL action
type and protein class", whose defining file is lost (`docs/drafts/v5_blockers_for_the_owner_2026-12-06.md:111`), so
the raw action type stands in; and the pair universe is the stopped pass's reconstruction, not the v5 list.

| quantity | leave out | n | median abs. miss (log10) | RMS | > 1 log | > 2 log | own value outside the class's range |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ki | the pair | 289 | 0.70 | 1.07 | 33% | 7% | 14% |
| Ki | the compound | 286 | 0.82 | 1.21 | 39% | 9% | 15% |
| IC50 | the pair | 211 | 0.76 | 1.14 | 38% | 9% | 18% |
| IC50 | the compound | 208 | 0.86 | 1.29 | 42% | 13% | 21% |
| EC50 | the pair | 78 | 0.71 | 1.27 | 37% | 12% | 28% |
| EC50 | the compound | 71 | 1.10 | 1.47 | 52% | 15% | 31% |

On the pairs where 37h's fallback is actually used (the non-receptor-ligand modes, since 37h excludes receptor
ligands), leaving the compound out: Ki n = 80, median 1.02, RMS 1.41, 54% over 1 log, 16% over 2; EC50 n = 14, median
1.82. Two reference quantities from the same tables: a single measurement against its own pair's median has median
absolute deviation 0.25 log10 (n = 3,417 rows in pairs with at least 3 measurements), and the within-pair spread
(max - min) has median 0.96 log10 (n = 409 pairs with at least 2).

**Not done, and owed to the restarted Fable pass:** the appraisal of these numbers against a published
assay-reproducibility floor (the rulings draft cites Kramer et al. 2012's 0.44 log bar at
`docs/item37_rulings_draft_2026-11-13.md:1005`, which was not read here), the primary sources for block (b)
(Caravaggio et al. 2020 and the Verhoeff cohorts, whose full texts the repository does not hold), the curators'
publications for block (a), the per-range dispersion of the 45 ranges, and all three recommendations.

## Entries owed in docs/references.bib

None. This pass read no literature source before the fallback; the works a restarted pass will need (Caravaggio et
al. 2020, Verhoeff et al. 2001/2002/2003, Kramer et al. 2012, Harding et al. 2024 for GtoPdb) are named in the
records cited above, and whether each already has an entry was not checked here.
