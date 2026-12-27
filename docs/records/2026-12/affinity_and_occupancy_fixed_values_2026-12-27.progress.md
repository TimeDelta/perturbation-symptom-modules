# Progress log: affinity and occupancy fixed values (Fable pass for decision 9.191)

Appended after every source read or measurement. Model: Fable 5.2 (claude-fable-5-2). Repository read at `3eb2d8f4`.
Saved pages: `data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/` (not tracked by git).
Scripts and their outputs: `docs/records/2026-12/affinity_and_occupancy_fixed_values_2026-12-27/` is NOT created; the
brief allows two files only, so scripts stay in the untracked folder above under `scripts/`.

## Step 1. Repository reads (27 December 2026)

- `CLAUDE.md` read in full.
- `docs/open_decisions.md:301` (row 9.191) and `:280` (row 9.170) read.
- `docs/preregistration.md:3255-3292` (37g), `:3294-3348` (37h), `:3386` on (37j) read.
- `docs/item37_rulings_draft_2026-11-13.md:564-607` (affinity end, learned midpoint, 45 ranges), `:640-672` (HTR1A
  widening, clamped learning), `:698-708` (D2), `:945-963` (AMPT incompleteness, soft bound) read.
- `docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27.written_after_fallback_to_opus48.md` read: stopped pass,
  text written on Opus, not relied on. Its filed data: `item37h_p10_p11_sourcing_2026-11-27/pairs_summary.csv`
  (1,397 reconstructed pairs) and `work/values_database.csv` (4,528 value rows, ChEMBL_37 and GtoPdb 2026.3.1),
  gathered on Fable before the stop; the pair universe is a reconstruction, not the v5 list.
- `docs/records/2026-11/item37g_pass_check_2026-11-28.md` read: the Fable check of the 37g pass. 182 agonist pKi/pKd
  ranges on 104 human targets in GtoPdb 2026.3.1; 169 rest on GtoPdb alone; 13 pairs have a ChEMBL comparison; D2
  headroom arithmetic reproduced; Caravaggio full text "still not held".
- `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` sections 1 to 3 read.
- `data/raw/` does not exist on this machine, so the GtoPdb release file and the 37g pass's `values.checked.csv` are
  not here. Next: fetch GtoPdb `interactions.csv` from `/DATA/` (the address `scripts/fetch_raw_sources.sh:346`
  names; needs no key) and re-derive the ranges.

## Step 2. GtoPdb's own data file: REFUSED (27 December 2026)

- `python experiments/read_public_page.py --output-directory data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/gtopdb https://www.guidetopharmacology.org/DATA/interactions.csv`
  answered: `"read": false`, `"robots_file": "none served, which the protocol treats as no restriction"`, redirect
  302 to `https://www.guidetopharmacology.org/login.jsp`, `"reason": "the address redirected to
  https://www.guidetopharmacology.org/login.jsp, a login form, and a login is a refusal (this reader does not log
  in)"`. So the `/DATA/` route `scripts/fetch_raw_sources.sh:346` uses is now behind the website login too. The REST
  API needs the owner's key, which this pass does not have. **Recorded as a refusal, not routed around.** Under
  CLAUDE.md the second route is the curators' own publications; and `data/raw/` is absent on this machine, so the
  release file the 37g check re-derived its 182 ranges from is not here either.
- Next: use the 37g check's re-derivation (`docs/records/2026-11/item37g_pass_check_2026-11-28.md`, itself a Fable
  check of 28 November 2026 against `data/raw/gtopdb_2026/interactions.csv`, "# GtoPdb Version: 2026.3.1 -
  published: 2026-10-12") as the repository reading for block (a)'s counts, and the curators' publication for what a
  GtoPdb affinity range is.

## Step 3. Block (c) computation on the filed 37h tables (27 December 2026)

- Read `docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27/pairs_summary.csv` (1,397 pairs) and
  `work/values_database.csv` (4,528 value rows; 4,159 ChEMBL_37, 369 GtoPdb 2026.3.1). Those rows were gathered on
  Fable before that pass's fallback; the reconstruction of the pair universe is an approximation of the v5 list.
- Script: `data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/scripts/class_median_miss.py`; output
  `class_median_miss.out.txt` and `class_median_miss_<quantity>_<leave>.csv` beside it. **A computation, not a
  source.** It asks block (c)'s question directly: leaving a pair (or its whole compound) out, how far is the class
  centre from that pair's own measured affinity, in log10 units?
- Result, human subunit-specific values only, class = GtoPdb family x ChEMBL action type with the registered k = 3
  back-off (the registered eight-value mode rule's own file is lost, noted in
  `docs/drafts/v5_blockers_for_the_owner_2026-12-06.md:111`): leaving the pair out, Ki n = 289, median |miss| 0.70
  log10, RMS 1.07, 33% miss by more than 1 log, 7% by more than 2; IC50 n = 211, median 0.76; EC50 n = 78, median
  0.71. Leaving the whole compound out (the honest test, since a pair's own compound's other targets are not
  independent of it): Ki median 0.82, RMS 1.21, 39% over 1 log; IC50 0.86; EC50 1.10. On the pairs where 37h's
  fallback is actually used (non-receptor-ligand modes), leaving the compound out: Ki median 1.02 log10, 54% over 1
  log, 16% over 2.
- The floor for comparison, from the same tables: a single measurement against its own pair's median, median |dev|
  0.25 log10 (n = 3,417, pairs with at least 3 measurements); the within-pair spread max - min has median 0.96 log10
  (n = 409 pairs with at least 2).
- Next: a primary source for the assay-reproducibility floor (the rulings draft cites Kramer et al. 2012's 0.44 log
  bar at `docs/item37_rulings_draft_2026-11-13.md:1005`) and for D2 (Caravaggio et al. 2020).

## STOP. Model fallback from Fable 5.2 to Opus 5 (27 December 2026)

After step 3 was logged, a system notice told the session that its model is Opus 5, not Fable 5.2. Under `CLAUDE.md`,
"Models", a research step whose model falls back from Fable "is stopped and reported, not finished on the fallback
model", so the pass stopped here. **Written after the fallback: only this entry and the STOP banner at the head of
the report.** Nothing after the fallback appraises a source, interprets a measurement or recommends anything; no
recommendation for any of the three blocks exists.

What is on disk, all of it gathered or computed on Fable:
- the repository readings quoted in the report's "Repository readings" subsection, with path:line;
- the GtoPdb `/DATA/interactions.csv` refusal (step 2), its JSON answer quoted;
- the block (c) computation, its script, its stdout and its six per-quantity CSVs, under
  `data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/scripts/` (untracked, as third-party-derived
  working files are).

Where a restarted Fable pass continues: (1) block (a) needs the curators' own publications, GtoPdb's own data route
being a refusal and `data/raw/` absent, plus the per-range dispersion of the 45 ranges (how many span orders of
magnitude); (2) block (b) needs Caravaggio et al. 2020's full text, which the repository has never held, and the
Verhoeff cohorts, to settle whether 8.1 is a measurement or a pooled construction; (3) block (c)'s key number is
computed and tabulated but not appraised against a published assay-reproducibility floor. All three recommendations
are owed.
