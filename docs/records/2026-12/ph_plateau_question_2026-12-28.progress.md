# Progress log: the pH plateau question (Fable pass, 28 December 2026)

Report: `docs/records/2026-12/ph_plateau_question_2026-12-28.md`. Scratch: `data/raw/ph_plateau_question_2026-12-28_work/` (not in git).
Graph/checkout: `main` at `cdb752c1`.

## Step 0 (start)
- Brief received: what should a protein with a 2-to-4-unit plateau carry; what that does to 9.135's width half; how the
  section 6.2 fit is judged; close the BRENDA `pH_Range` gap. Rule nothing.
- Checkout clean at `cdb752c1`. Scratch of the two 28 December passes is on disk
  (`data/raw/curated_enzyme_ph_optima_2026-12-28_work/`, `..._primary_reads_2026-12-28_work/`).
- Next: read the three records, the ledgers, rows 9.135/9.170/9.191/9.198 and the code.

## Step 1 (19:05-19:20 UTC): reading done before any fetch
- Read: `curated_enzyme_ph_optima_primary_reads_2026-12-28.md` (sections 1-5, 7, 8), `enzyme_ph_local_training_data_2026-12-27.md`
  (0, 6.2, 6.6, 6.7, 7, 9, 12), `ph_and_store_fixed_values_2026-12-27.md` 6.0-6.3 (the withdrawal of "no pH weight"),
  `curated_enzyme_ph_optima_2026-12-28.md` (0, 1), rows 9.135, 9.170, 9.191, 9.198, and the code.
- The weight as built: `linear_response_encoder.py:1492`, `per_compartment = torch.exp(-(change_in_ph / self.ph_activity_width()[:, None, None]) ** 2)`,
  with `change_in_ph = -torch.log10(torch.clamp(1.0 + fraction, ...))` (line 1491); comment at 427. Centre = compartment rest (delta pH only);
  width per compartment, seed 1.5, bounds (0.7, 2.8) (lines 462-463). The planted-controls script's per-protein form is at
  `experiments/ph_optimum_planted_controls.py:484` (`exp(-((offset + d) / s) ** 2)`), normalised form at 483.
- The 27 December prediction files (`data/raw/enzyme_ph_local_2026-12-27_work/`) are NOT on this machine (directory absent;
  `find /` for `human_gem_248_predictions*` empty). So the fit is not re-scored here.

## Step 2 (19:13 UTC): BRENDA pH_Range fetch started
- Test page: `https://www.brenda-enzymes.org/all_enzymes.php?ecno=3.2.1.51&table=pH_Range`, 200, 94,772 bytes, sha256 76f86036...,
  saved `data/raw/public_pages/ph_plateau_question_2026-12-28_pages/brenda_ph_range/76f86036385e9194.html`. Table id is `tab46`
  (pH_Optimum was `tab45`). Release line: "Release 2026.1 (March 2026)".
- Job: `data/raw/ph_plateau_question_2026-12-28_work/fetch_ranges.sh` (background), index `brenda_range_index.jsonl`, order
  `ec_order.txt` (1,216 ECs: the 486 with a universe-accession row on the pH_Optimum pages first, then other human-row ECs, then the rest).
  Resumable: relaunch the same script and it skips ECs already read. 3.5 s sleep between calls (robots: Crawl-delay 2).
- Next: write parser for tab46; while the fetch runs, count the UniProt-stated ranges and read the ledgers.

## Step 3 (19:16 UTC): the UniProt-stated ranges counted; the form's literature
- Run `run_7vfam4r9cnccpjpr5z2rz8rgkb` on `configs/curated_enzyme_ph_optima_draft.csv` (as committed at `cdb752c1`): 265 `uniprot_comment`
  rows over 262 accessions; **90 accessions carry range_low < range_high**; widths: median 1.0, quartiles 0.5 to 1.75, max 4.2;
  19 rows are 2.0 or wider. This is a different count from the 27 December record's "9 of them Human-GEM proteins", which matched
  "range or retained-activity statement" wording, not an optimum stated as a range.
- BRENDA pH_Range rows carry what a width needs and UniProt lacks: the activity level at each edge
  ("pH 3.5: about 50% of maximal activity, pH 6.0: about 60% of maximal activity"). UniProt's "Optimum pH is 6-10" states no level.
- Literature for the two-ionisation form (abstracts only, PubMed connector; Europe PMC core records saved):
  - Dixon HBF 1973, Biochem J 131:149-54, PMID 4722033, doi 10.1042/bj1310149 (PMC1177448; the connector returned empty full text;
    a correction exists, Biochem J 131(4):625, PMC1177520, not read). Abstract: sharpest peak 1.53 pH units at half height,
    "2log(3+2√2)", and 1.14, "2log(2+√3)", only if the protonations are co-operative.
    Saved: `data/raw/public_pages/ph_plateau_question_2026-12-28_pages/epmc/` sha256 66868255...
  - Brocklehurst K, Dixon HBF 1976, Biochem J 155:61-70, PMID 7241, doi 10.1042/bj1550061. Abstract: kcat's pH dependence is
    set by A = (1 + [H]/K1 + K2/[H]) of ES alone; kcat/Km "is not necessarily a simple bell-shaped curve". Saved: same directory, sha256 2351d50f...
  - Consensus search (one call) listed these; no Consensus full text was read.
- Fetch status 19:16: 22 pages read, about 8 s a page, so 1,216 pages is about 2.7 h; the priority order puts the 486 ECs with a
  universe-accession pH_Optimum row first. If the job is cut at its 2 h limit, relaunch `fetch_ranges.sh` (it skips what is read).
- Next: check the formulas numerically; score interval-vs-midpoint on the 262; parse range pages as they arrive.

## Step 4: arithmetic and the 90 UniProt ranges (runs named)
- `run_8c8k5qtqrstypjtqpame8y5fn1`: bell FWHM by pKa separation; reproduces Dixon's 1.14 and 1.53; Gaussian FWHM = 1.665 w.
- `run_kjw0mppazr82wgn89qh9jdqbar`: stated width -> pKa separation under 90/80/50% readings; floors 0.41 / 0.60 / 1.14.
- `run_5n0pbrdrmznmgjdhhybttbkhta`: 253 parsed human UniProt labels, 90 ranged; mean half-width 0.214 over all labels, 0.601 over ranged;
  230 with a mapped compartment: constant 7.2 MAE 1.063 to midpoint, 0.893 to the stated interval; frozen mean 0.961 and 0.806;
  constant minus frozen 0.103 (0.003 to 0.204) by midpoint, 0.087 (-0.009 to 0.184) by interval. Frozen mean inside the stated range
  for 42 of 86 ranged proteins; of 160 proteins whose midpoint is >= 0.5 from the frozen mean, 12 have the mean inside their range.
- `run_nkpt52kh5a2nc1vfrs4pdm2t2s`: 112 protein-compartment pairs, 55 with rest inside the range; the table of section 4.3.
- `run_pvj6n2h2x5x1h9q3rzfmcsk28f`: 79 of the 90 are in the 207 ledger (41 optimum_human, 35 closed, 4 silent, 1 other species); 11 are SLC transporters.
- Report sections 1-4 written. Next: wait for the BRENDA pages, parse (`parse_ranges.py` in the work directory), write sections 5-7.

## Step 5 (19:49 UTC): waiting on the fetch; analysis built on partial pages
- 333 of 1,216 range pages read, none failed. `parse_ranges.py` and the analysis cell (`run_sht5r4nae1j34apzhp1jxyjxzx`,
  `run_k3f5v2w7y6dcrmxqas66zv9nca`) run on partial data: on the first 160 pages, 1,065 rows, 98 human, 63 of the human rows name no
  accession, 26 universe accessions with a range, 4 rows of 1,065 carry "assay". Partial; final counts go in section 5.
- Found in an earlier record (`ph_optimum_curation_9135_2026-12-08.md`, section 7): S3a's 71 rows and how each range became a `w`
  are not traceable in the repository; that pass read 70 range tables and found "14 of 31 human pH Range rows carry a fraction".
- Section 7 (judging the fit) drafted at `data/raw/ph_plateau_question_2026-12-28_work/section7.md`, to be appended after 5 and 6.
- Next: when the fetch ends (or is cut at 21:13 UTC; relaunch `fetch_ranges.sh`), rerun `parse_ranges.py`, the analysis, the histogram,
  the UniProt comparison, the bell-centre check against pH_Optimum rows; write `configs/curated_enzyme_ph_ranges_draft.csv`.

## Step 6 (20:48 UTC): fetch checkpoint
- 900 of 1,216 range pages read, none failed. After the 486 priority ECs (run `run_xtgqjdgm71c0gd1msm46a01r50`, partial): 3,352 rows,
  362 human, 259 human rows with no accession, 75 universe accessions with a range, 22 with a stated level, 18 'assay' rows (2 human).
- Next: as in step 5.

## Step 7 (21:23 UTC): the fetch finished
- The background job was stopped by the machine at its 2 h limit (21:13 UTC) with 58 pages left; `fetch_ranges.sh` was run again in
  the foreground and read them. **1,216 of 1,216 pages read, all 200, no refusal, no retry**; first 19:13:27Z, last 21:23:02Z; 6.0 s between calls.
- Parser fault found and fixed: the EC pattern stopped at a letter, so BRENDA's eight "B" numbers were truncated and two pages
  deduplicated away. Fixed in `parse_ranges.py` (no range row was lost: those pages hold none). The same fault is in the earlier pass's
  `parse_brenda.py`: pH_Optimum pages 2.3.1.B43 (10 rows) and 2.3.1.B46 (3 rows) were skipped there. Reported in section 5.7; not edited.

## Step 8: the analysis on all pages (runs named)
- `run_4k6vmmtjh60qn5sgmygywkjysm`, `run_21g34xxc6vj6nfdhk92wdwyx1r`: 5,401 rows, 492 human (447 ranges), 378 human rows with no accession,
  81 universe accessions with a range (2.8%), 22 with a stated level, 31 "assay" rows (3 human). Edge levels: median 0.50 (IQR 0.40-0.65),
  2,918 edges. Bell solved for 1,386 of 1,459 rows: pKa separation median 2.48 (human 2.14), Gaussian-equivalent w 1.60 (human 1.43).
- `run_bez4qkndt6djvcmf1trwam6h8f`: 26 accessions with both a BRENDA range and a UniProt value; UniProt optimum inside the BRENDA range for 24.
  CERK, PADI4, HPSE: wide UniProt "optimum" ranges whose edges BRENDA gives as 25-50% of maximum.
- `run_w7kj4en5bhma1bd3my9252e11m`: 1,028 same-paper pairs; stated optimum minus bell centre: mean abs 0.33; minus plain midpoint: 0.34.
- `run_v5bkpvvyxraa2xrm4c1b0ec12w`: histogram table (`width_histogram.csv`), tier counts (108 accessions with width evidence; 308 with any human value).
- `run_k7pdq4snqe7gqt8m1edqdqdc02`: figure `ph_range_widths.png` (work directory; not in git).
- `run_ykp1jghwyzxhygy3x7469wttvg`: wrote `configs/curated_enzyme_ph_ranges_draft.csv`, 197 rows over 159 accessions, every verdict `single_source`.
- `run_dq1jydnewxfgxhf79qasy6904y`: counts of section 5.2 verified (109 human accession rows, 95 ranges, 107 row-accession ranges).

## Step 9: report complete
- Sections 0 to 9 written. Nothing committed, nothing pushed. Files written: the record, this log, the draft table.
- Not done, for whoever continues: no primary pH profile was read (section 9's check); BRENDA literature ids not resolved to PMIDs;
  the 378 human rows with no accession not attributed; the 13 skipped pH_Optimum rows not examined; the fit not re-scored (its
  predictions are not on this machine); the new record and the draft table are not registered in `configs/documentation_registry.json`
  (a session's step before a commit); no licence verified (BRENDA's page sentence recorded in section 8).
