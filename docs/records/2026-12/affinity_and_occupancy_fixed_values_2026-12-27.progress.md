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

## RESTART. Resumed on Fable 5.2 (27 December 2026)

A new pass resumed this work on Fable 5.2 (claude-fable-5-2), repository at `ad1504aa`. Everything above this heading
is the first attempt's log and is left as written. Entries below are the restart's.

### R1. Predecessor's work read (27 December 2026)

- `CLAUDE.md` read in full; the first attempt's report (121 lines), this log, and the script folder listing read.
- Model checked at the start: Fable 5.2.
- Next: row 9.191 of `docs/open_decisions.md`, the HTR1A record, then the repository's table of the 45 ranges.

### R2. Repository reads and the search for a table of the 45 ranges (27 December 2026)

- Row 9.191 (`docs/open_decisions.md:301`) read in full, with what the five finished passes recommended.
- `docs/records/2026-12/htr1a_affinity_dispute_2026-12-27.md` read in full (419 lines). It bears on block (a) in two
  ways: a depletion null bounds the product of the tracer-visible competing share and its occupancy and not K; and
  GtoPdb's HTR1A range holds one of the 18 human values a second curation holds for the same assay, so a GtoPdb range
  can be narrower than the literature behind it.
- `docs/records/2026-11/item37g_pass_check_2026-11-28.md` read in full (210 lines).
- **No table of the 45 ranges is on this machine.** The check's `values.checked.csv` (182 ranges) sits in
  `data/raw/public_pages/fable_passes_2026-11-27/item37g/`, which is absent here; the 17 November receptor table was
  never committed (`item37g_pass_check_2026-11-28.md:185`, "Needs graph v5 and the 17 November table; neither is
  here"). What the repository does hold: the prose figures of that check, and
  `docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27/work/gtopdb_rows.csv` (369 GtoPdb 2026.3.1 rows for
  medication-target pairs, with high, median and low columns).
- GtoPdb's REST API tried once without a key, as `CLAUDE.md` allows only with the owner's key supplied by the
  environment: `python experiments/read_public_page.py .../services/targets/215/interactions?species=Human` answered
  `"read": false`, `"status_code": 401`. No `GTP` variable is set in this environment. **Refusal, recorded, not
  routed around.**
- Next: the curators' own publications on what a GtoPdb range is; the dispersion from what the repository holds.

### R3. Block (c): the published floor read, and the computed misses set against it (27 December 2026)

- Kramer et al. 2012 (PMID 22643060, [doi](https://doi.org/10.1021/jm300131x)), ABSTRACT ONLY, via the PubMed
  connector; saved `pages/pubmed_connector_metadata_7_pmids_2026-12-27.json` (SHA-256 fcb7b5eb...3da9dd0d). Its
  per-measurement figures for heterogeneous public pKi: mean error 0.44, standard deviation 0.54, median error 0.34.
  Full text closed (ACS); not read. So the rulings draft's "0.44" is the MEAN unsigned error of ONE measurement, not
  of a difference between two.
- Second source, FULL TEXT: Kalliokoski, Kramer, Vulpetti, Gedeck 2013 (PMID 23613770,
  [doi](https://doi.org/10.1371/journal.pone.0061007)), Europe PMC REST `PMC3628986/fullTextXML`, saved
  `pages/613621947a6e53fd.txt` (SHA-256 613621947a6e53fd9aa7da6c27e99d3c969fbb61edb4e3c0410c637a7ad35a95). CC BY 4.0
  by the article's own licence element. Same authors as Kramer 2012, so it is a second rendering of the method and a
  first source for IC50, not an independent laboratory. It restates Kramer's pKi sigma as 0.54 and gives 0.47 with
  pairs over 2.5 log dropped; for pIC50 sigma 0.68, mean 0.55, median 0.43; within one laboratory sigma 0.17 to 0.22
  (two reference compounds); it states that pair statistics are divided by the square root of 2 to give
  per-measurement figures, and (its Table 2) that pairs differing by 2.5 log or more were mostly database errors.
- Independent second source, FULL TEXT: Landrum and Riniker 2024 (PMID 38394344,
  [doi](https://doi.org/10.1021/acs.jcim.4c00049)), Europe PMC `PMC10934815/fullTextXML`, saved
  `pages/dcce5b032aaa2f2e.txt` (SHA-256 dcce5b032aaa2f2e10351ced898261e5dcddda8923eb6aae7991087ce30eac3e), CC BY 4.0
  by its licence element. Different authors, ChEMBL32, whole assays compared pairwise (differences NOT divided by
  root 2). Its Table 1, Ki rows: 64 to 69% of duplicate pairs differ by more than 0.3 log and 27 to 32% by more than
  1 log; MAE 0.46 to 0.52. It reports Ki no better than IC50, against Kalliokoski's 25% gap.
- COMPUTATION (Claude Science runs `run_h1304203ds4cpz4h13bsbbgddr` and `run_cq9d8kwvsnfbhz0gwa78035zvf`; inputs the
  filed 37h tables and the first attempt's six CSVs; output
  `scripts/restart_class_miss_against_floor.csv`). In Kramer's form on the SAME tables the misses were computed on
  (one value per ChEMBL document, all between-document pairs of one compound-target-quantity, exact duplicates and
  3/6/9-log unit pairs dropped, divided by root 2): Ki median 0.27, mean 0.37, sd 0.50 (214 systems, 21,679 pairs);
  IC50 0.34, 0.47, 0.65; EC50 0.46, 0.62, 0.87. So the tables reproduce Kramer's floor (0.34, 0.44, 0.54) to within
  0.07, without his author-overlap filter. One document against the median of the pair's other documents: Ki median
  0.26, RMS 0.54, 7% over 1 log.
- Subtracting the noise of the pair's own value (floor sd squared over its number of documents) from the squared RMS
  miss leaves a class-heterogeneity sd of: Ki, pair out, 1.01 log10; Ki, compound out, 1.15; Ki, compound out, modes
  where the fallback is used, 1.35; IC50 1.01 to 1.18; EC50 1.09 to 1.88. Noise is 7 to 13% of the Ki miss variance.
  With misses over 2.5 log dropped (Kalliokoski's error threshold): Ki compound-out median 0.77, RMS 1.03.
- The class's own sourced range, which 37h's soft clamp uses, is wide: median hi minus lo 3.75 log10 for Ki
  (quartiles 2.17 to 4.34), 3.69 for IC50.
- Next: block (b), Caravaggio's full text.

### R4. Block (b): Caravaggio's full text NOT reached; the primaries behind it read (27 December 2026)

- **Caravaggio et al. 2020 full text: not reached, four routes.** (1) Consensus `get_full_text` on the DOI: "blocked:
  not open access, retracted, or no open-access copy held". (2) OpenAlex record for the DOI, saved
  `pages/9ef3aac143dce8b8.txt` (SHA-256 9ef3aac1...2487356): `oa_status` closed, no repository copy. (3) The
  publisher's page (ScienceDirect, an address a search returned) through the fetch tool: failed at the site, nothing
  retrieved. (4) PubMed: no PMC id. Its abstract re-read (PubMed connector, saved
  `pages/pubmed_connector_metadata_7_pmids_2026-12-27.json`): the range and the weighted average as the repository
  quotes them; PubMed dates it February 2020, electronic 30 March 2019. **Needs a library copy from the owner.**
- Europe PMC `fullTextXML` for PMC16677 (Abi-Dargham 2000) and PMC4200487 (Caravaggio 2014): HTTP 500 twice each
  today (transient by rule, and the same answer the 28 November check got); the PubMed connector returned no full
  text for either. nature.com's robots file answered 503 to the reader three times (transient); to retry.
- **Laruelle et al. 1997 (PMID 9272483, [doi](https://doi.org/10.1016/S0893-133X(97)00043-2)) read as FULL TEXT
  through the fetch tool** at `www.nature.com/articles/1395024.pdf` (an address a search returned). What the fetch
  tool returns is a small model's account of the page, not the page, and no copy could be saved because the reader
  got 503 on the robots file; so every figure below is "as the fetch tool reports the PDF" and its word-for-word check
  is owed. Reported: n = 9 completers of 11; 1 g AMPT every six hours for two days; rise 28 +/- 16%, range 4 to 54%
  (p. 168); **the authors' own occupancy figure is 21 +/- 10%, stated as a minimum** (pp. 168, 170); the authors say
  that figure assumes complete depletion, that the assumption may not hold, and give **29 +/- 13% after a correction
  by the plasma homovanillic acid fall** (pp. 170-171), inferring 70 to 80% depletion; plasma HVA fell 70 +/- 12%;
  the rodent experiment measured receptor number and affinity, not the fall of brain dopamine; dopamine K_I assumed
  160 nM at room temperature; up to 40% of D2 receptors may sit at non-synaptic sites (p. 172).
- **Verhoeff et al. 2001 (PMID 11425505, [doi](https://doi.org/10.1016/S0893-133X(01)00231-7)) read the same way**
  at `www.nature.com/articles/1395674.pdf`, same caveat. Reported: 6 completers of 8; 4,500 mg over 25 h; rise 18.5
  +/- 3.0% (p. 219); no occupancy per cent stated; the authors say the dose may not have given optimum depletion and
  their dopamine estimate assumes partial depletion (p. 219).
- Abstracts of the other human cohorts (PubMed connector, saved
  `pages/pubmed_connector_metadata_12_ampt_pmids_2026-12-27.json`, SHA-256 f10b9e0c...5650b021): Martinez 2009 (PMID
  19723785, [doi](https://doi.org/10.1176/appi.ajp.2009.08121801)), 15 controls, [11C]raclopride, rise 11.1% (SD
  4.4); Kegeles 2010 (PMID 20194823, [doi](https://doi.org/10.1001/archgenpsychiatry.2010.10)), 18 controls, 10% (SD
  7) in associative striatum; Cropley 2008 (PMID 18361438, [doi](https://doi.org/10.1002/syn.20506)),
  [18F]fallypride, NO effect of AMPT; Boot 2008 (PMID 18283451, [doi](https://doi.org/10.1007/s00259-008-0739-8)),
  six subjects, no change after 1,500 mg in 6 h and a rise after 40 mg/kg over 25 h, i.e. the effect is
  dose-dependent within subjects.
- Caravaggio et al. 2014 (PMID 24874713 as PMC4200487, [doi](https://doi.org/10.1038/npp.2014.125)) via the fetch
  tool's account of the PMC page: cites a 5.7 to 18.3% range of raclopride rises and estimates about 80% tyrosine
  hydroxylase inhibition from plasma AMPT. Not relied on beyond that.
- COMPUTATION (Claude Science run `run_3yd83061v87z29827nfq2tzqac`): occupancy = 1 - 1/(1 + rise). Seven control
  cohorts with a stated rise (Laruelle, Abi-Dargham, Verhoeff 2001, 2002, 2003, Martinez, Kegeles), weighted by n:
  11.4% (n = 78), headroom 7.8; study range 8.3 to 21.9%. So a sample-size-weighted mean of study means reproduces
  "11%", and the "8 to 21%" are the lowest and highest single-study means. Headroom at 29% occupancy: 2.45. At 11%
  corrected for 70 to 80% depletion (11/0.7 to 11/0.8 = 15.7 to 13.8%): 5.4 to 6.3.
- Next: block (a), the curators' publications and the dispersion.

### R5. Block (a): the curators' publications read, the dispersion computed from what is held (27 December 2026)

- Correction to R4, same day: the PMID given there for Caravaggio et al. 2014 (24874713) was written before it was
  checked; the PubMed connector's identifier conversion for PMC4200487 then returned PMID 24874713 and the DOI above,
  so it holds. nature.com's robots file answered 503 twice more and Europe PMC answered 500 once more for PMC16677:
  both still transient, no copy of Laruelle 1997 or Verhoeff 2001 is saved.
- **Harmar et al. 2009** (IUPHAR-DB, the database GtoPdb grew from; PMID 18948278, PMC2686540), full text, Europe
  PMC REST, saved `pages/d459380e09a1f9b9.txt` (SHA-256 d459380e...e03e3784), licence element CC BY-NC 2.0 UK. The
  curators' own account of an affinity entry (section on the tables of affinity data): the target figure is a K_D at
  the cloned human receptor in a transfected cell line from a binding assay with a radiolabelled ANTAGONIST as
  tracer; where that is lacking, other species or assay systems are used; where more than one publication gives a
  value, "a range of values is displayed together with multiple citations". So a range is the span across the cited
  papers, not an interval of confidence, and it carries no central value.
- **Harding et al. 2018** (PMID 29149325, [doi](https://doi.org/10.1093/nar/gkx1121), PMC5753190), full text, saved
  `pages/3f81ba59087b2923.txt` (SHA-256 3f81ba59...61561d52), CC BY 4.0. Its curation paragraph says the curators
  have simplified activity ranges to one value per reference and are adapting legacy data to that form; its chart
  section says a median and range are shown where more than one value is reported. So the ranges 37g rests on are the
  LEGACY form, and the curators no longer enter data that way.
- Pawson et al. 2014 (PMC3965070, saved `pages/cf8c68619553ba8f.txt`) and Harding et al. 2026 (PMC12807616, saved
  `pages/7e986aa9a22f18a1.txt`, SHA-256 7e986aa9...72307b91) read for the same question: neither says how a range is
  formed. Harding 2026 describes the download page and files as openly provided and says nothing of a login.
  Sharman et al. 2011 and 2013 (PMC3013670, PMC3531077; saved `pages/abc1f9047e2e71e4.txt`,
  `pages/8d91ec14a3074593.txt`): no sentence on ranges found by search.
- **Concise Guide to PHARMACOLOGY 2025/26, GPCR chapter** (PMID 41461581, PMC13242166), the curators' printed
  summary, full text, saved `pages/aee34e1c4494b9e6.txt` (SHA-256 aee34e1c...50b2289d, 3.4 MB), licence paragraph
  Creative Commons Attribution. **It prints no affinity for any endogenous agonist**: of 83 table rows labelled
  "Endogenous ...", 7 carry any value and none carries a binding range (my parse; Claude Science run
  `run_pfmpvr55qqx3ctq3np838516ev`, output `scripts/restart_concise_guide_2025_gpcr_values.csv`). So the curators'
  publications cannot stand in for the release file for the 45 ranges themselves. What the chapter does give: 260
  pKi or pKd ranges for other ligands (217 in antagonist rows). Width (high minus low, log10): median 0.70, quartiles
  0.30 to 1.00, 29% at or over 1 log, 3% at or over 2, none at 3. Median 2 references per range; width grows with
  the number of references (0.4 to 0.5 at one or two, 0.7 at three, 1.0 at four or more).
- **Dispersion from the table the repository holds** (`.../item37h_p10_p11_sourcing_2026-11-27/work/gtopdb_rows.csv`,
  GtoPdb 2026.3.1 rows for medication-target pairs; run `run_c1ezbq2cctg30cvhq05k1zmbbt`): 291 human rows, 71 with a
  range and none of those with a median. Human pKi/pKd ranges: 69, median width 0.60, 29% (20) at or over 1 log, 6%
  (4) at or over 2. AGONIST ranges: 26, median 0.65, 42% (11) at or over 1 log, 15% (4) at or over 2. Antagonist
  ranges: 41, 22% (9) at or over 1 log, none at 2. The four two-log agonist ranges are pramipexole at DRD2 and
  dexmedetomidine at the three alpha-2 receptors. Arithmetic over logarithmic midpoint: median ratio 1.25, 90th
  centile 3.2, maximum 7.1.
- The endogenous-agonist ranges the repository states in prose (`item37g_pass_check_2026-11-28.md:75, :84, :176`,
  and `:47` for RXFP4): HTR1A 0.60 log, HTR3A 0.40, HRH1 histamine 1.20, GABA-B 2.60, RXFP4 0.02; ADRA1A adrenaline
  1.40 (back-solved by me from the two midpoints the check prints, 4,130 and 1,585 nM). Six of the 182; not a sample.
- **The count for the 45 themselves was NOT computed**: no table of them is on this machine, GtoPdb refused both
  routes, and the curators' printed guide omits them. Needs the owner's GtoPdb key or the 28 November check's
  `values.checked.csv`.
- Block (c), further computation (run `run_gbyf421nq49n51wp0ar6and3w4`): in the filed pair universe, 861 pairs have
  no value and a mode where 37h's fallback is used (460 ligand-gated channel, 326 voltage-gated channel, 59 with no
  GtoPdb type, 11 transporter, 5 enzyme). The leave-out test for those modes rests on 80 Ki, 84 IC50 and 14 EC50
  pairs, of which transporters are the largest group, so the test population is not the population the fallback is
  used on.
- Next: write the restart's section of the report.

### R6. Report written; line references checked (27 December 2026)

- The restart's section is appended to the report under the heading "RESTART, 27 December 2026: this pass resumed on
  Fable and finished", sections R1 to R8, with one recommendation per block.
- Every path:line cited there was then checked against `ad1504aa`. Twelve addresses were off by a few lines (the
  quotations hold); they are corrected in an appended section R9, the text above it left as written.
- Model at the end of the pass: Fable 5.2, unchanged throughout.
- **FINISHED.** Open for a later pass or the owner: Caravaggio et al. 2020's full text (library copy); the range
  table for the 45 receptors (the owner's GtoPdb key, or `values.checked.csv` from the machine that holds it), then
  the count of ranges one log wide or more; saved copies of Laruelle 1997 and Verhoeff 2001 once nature.com's robots
  file answers, and the word-for-word check of what the fetch tool reported from them; Abi-Dargham 2000's full text
  once Europe PMC stops answering 500; block (c) re-run on the v5 pair list with the registered mode rule.
