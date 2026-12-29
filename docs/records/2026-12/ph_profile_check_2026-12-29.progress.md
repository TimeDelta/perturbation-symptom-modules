# Progress log: check of published pH-activity profiles against the tiers' constants (decision 9.200)

Fable pass (Fable 5.2, checked at the start; no fallback), started 29 December 2026. Report beside this file:
`ph_profile_check_2026-12-29.md`. Per-protein table: `configs/curated_enzyme_ph_profile_fits_draft.csv`.
Scratch: `data/raw/ph_profile_check_2026-12-29_work/`; saved pages:
`data/raw/public_pages/ph_profile_check_2026-12-29_pages/`. Nothing committed, nothing pushed.

## Step 0: read first
- Read `CLAUDE.md`, the whole of `ph_plateau_question_2026-12-28.md` (sections 0 to 10) and its progress log, and
  `configs/curated_enzyme_ph_ranges_draft.csv` (197 rows, 159 accessions; kinds: 90 UniProt, 26 both-level BRENDA rows, 81 other BRENDA rows).
- Next: rows 9.200, 9.135, 9.191; the primary-reads record and ledger; what full texts are already saved; then draw the sample.

## Step 1 (04:35 UTC): the sample drawn (run `run_48vx3f2hpgc0qnttp28pdz5g7d`)
- Seed 20261229; each stratum's accessions sorted, then shuffled with `random.Random(f"{seed}:{stratum}")`. Order saved in
  `data/raw/ph_profile_check_2026-12-29_work/sample_order.json`. A stratum is by accession; the 11 UniProt transporters with no EC number are left out (not enzymes).
- S1 BRENDA, levels at both edges and a solved bell (19 accessions), quota 5: XYLT1, SMPD3, MGAT4A, NUDT11, RNMT, then PADI4, NUDT10, PADI3, IDO1, PEPD, HPSE, NUDT5, XYLT2, PRDX6, CERK, PADI1, LOX, GALC, PON3.
- S2 BRENDA row, no both-edge levels (62), quota 5: GLUD2, GSTO1, SOD2, UPP1, NAGA, then NAT8L, GALK2, TPP1, DDO, DHPS, AICDA, SAT1, ALOX12, MAN1B1, GCDH, ...
- S3 UniProt range wider than 1.14, no BRENDA row (24 enzymes), quota 8: GPLD1, ABHD12, PCCA, ASAH1, PLA2G2E, POLB, ACP2, GCK, then NMRK1, PCCB, CTPS1, LPCAT1, ALDH1A1, ABHD6, NTAN1, CBR4, ASAH2, NUDT14, AASDHPPT, NEU3, NMNAT2, BDH2, CBR3, PLA2G2D.
- S4 UniProt range of 1.14 or narrower, no BRENDA row (44 enzymes), quota 3: AKR1B1, FASN, RDH5, then ENPP3, DHDDS, FPGT, MARS2, PTDSS1, ACOX1, MANBA, ...
- Rule: go down each order; a protein with no obtainable profile is recorded `no_profile_found` or `text_closed` and the next in order replaces it.
- Noted before any fit: tier 4 equals the default unless the UniProt width exceeds 2.50 (the full width of separation 2.28). In S3 that is GPLD1 (3.5), AASDHPPT (4.0) and NMNAT2 (3.0) only.
  So AASDHPPT and NMNAT2 are taken with certainty as a declared purposive addition (not random draws), flagged as such.
- Next: the ledger rows of the sampled proteins, then papers, S3 first.

## Step 2 (04:22 to 04:45 UTC): routes tested, candidate papers located
- Rows 9.200, 9.191, 9.135 read. Ledger rows of the sampled UniProt-range proteins read (not re-read for values).
- BRENDA literature pages for 30 literature ids of the first S1 and S2 proteins read through `experiments/read_public_page.py`, 6 s apart, all 200:
  `data/raw/ph_profile_check_2026-12-29_work/brenda_lit.jsonl` (literature id -> PMID, saved page, SHA-256, time). Pages under
  `data/raw/public_pages/ph_profile_check_2026-12-29_pages/brenda_literature/`.
- Europe PMC core records for 58 candidate PMIDs: `status_1.txt` in the work directory (PMCID, open-access flag, licence field, journal).
- **Where a figure can be had.** Only from Europe PMC's REST `supplementaryFiles?includeInlineImage=true`, which serves the figure files of
  open-access-subset articles (tested on PMC1994991: 200, a zip with the figure JPEGs). For a PMC article outside that subset it answers
  "Article with id PMC2850172 is not open access one" (saved, epmc/e582a6bde2925dfc.txt). The service is slow: 500 or a timeout on most first tries, retried.
- **Refusals met, respected.** `www.jbc.org/article/.../pdf`: the reader reports "the site's robots file disallows this address for automated readers".
  `europepmc.org/backend/ptpmcrender.fcgi` and `europepmc.org/abstract/MED/...`: the same. `pmc.ncbi.nlm.nih.gov/articles/PMC2850172/`: "the site
  answered with a refusal or a check that the visitor is human (HTTP 200)". `www.ncbi.nlm.nih.gov/pmc/articles/.../bin/*.jpg`: robots. So the figure
  of a J Biol Chem paper before about 2005 (not in PMC) and of any PMC article outside the open-access subset is closed to this pass; their text may
  still be read (PMC OAI-PMH, the PubMed connector, Consensus where the licence allows).
- Second route for a protein whose cited paper's figure is closed: a search of Europe PMC's open-access figure captions,
  `(FIG:"pH") AND (TITLE:(names) OR ABSTRACT:(names)) AND (human OR recombinant) AND OPEN_ACCESS:y AND (FIG:"activity" OR ...)`, names hand-written
  per protein in `find.py`; results `find_S3a.txt`, `find_rest.txt` (75 proteins searched: all 19 of S1, the first 16 of S2, all 24 of S3, the first 16 of S4).
- Candidates with an open figure so far: NUDT10/NUDT11 (PMC117780, the BRENDA paper), RNMT (PMC10894281, the BRENDA paper), NAGA (PMC5983286, a BRENDA paper),
  AICDA (PMC2193777, the BRENDA paper), GCK (PMC6684659), ASAH1 (PMC10669851, PMC7699893), BDH2 (PMC8914325, a UniProt paper), PRDX6 (PMC8102515, PMC6357108),
  GALC (PMC12256330), TPP1 (PMC2635056), HPSE (PMC8178809), ABHD6 (PMC4705992), NEU3 (PMC5482835), FMO3 (PMC6691536). Text only: SAT1 (PMC2518666, authors' fitted pKa), XYLT1 (PMC2850172).
- Next: `harvest.py` on those PMCIDs (full text XML, pH figure captions and sentences, figure zip into `.../figures/<PMCID>/`), then digitise, NUDT10/NUDT11 first.

## Step 3 (04:50 UTC): tools written; NUDT11 and NUDT10 fitted (rows 1 and 2 of the table)
- Work directory scripts: `fitlib.py` (the bell, the least-squares fit on relative activity, the shape rule, the tiers' constants, the multiplier),
  `rows.py` (one JSON line per protein in `fits.jsonl`, the CSV rewritten through `csv.writer` after each row; rest pH from Human-GEM's `genes.tsv` compartments).
  Checked: the full width of separation 2.28 is 2.498; the separation whose half-activity width is 4.0 is 3.965 (the record's 3.96).
- Digitising: axes found by their tick marks in the image, a calibrated grid drawn on a threefold enlargement, points read by eye against it.
- **Q96G61 NUDT11 (S1, position 4)** and **Q8NFP7 NUDT10 (S1, position 7, same figure)**: PMID 12121577 (BMC Biochem 2002, PMC117780, open), Figure 5b, Ap5A.
  Points (pH: % max): hAps1 = NUDT11, filled: 6:0, 6.5:7, 7:18, 7.5:57, 8:63, 8.5:83, 9:84. hAps2 = NUDT10, open: 6:0, 6.5:9, 7:34, 7.5:64, 8:90, 8.5:97, 9:87.
  Fits (run `run_p1sxwwc73h36jtzeebcp8qe7yh`): NUDT11 pKa1 7.43, pKa2 10.73 (not identified: monotone to pH 9), rms 0.061; NUDT10 pKa1 7.41, pKa2 9.51 (one declining point), rms 0.024.
  Tier 2 (7.49, 9.54): error on pKa1 0.06 and 0.08; default (7.11, 9.39): 0.32 and 0.30. Both profiles are **monotone over the range tested**.
  BRENDA's levels are a reading of this same figure, so this tests the two-point solution, not an independent measurement.
- Next: RNMT (S1 position 5, PMC10894281 Figure 1A), then NAGA, AICDA, GCK; figure zips are being fetched in the background (the service is slow).

## Step 4 (04:58 UTC): text routes; SAT1 and NTAN1 rows (rows 3 and 4)
- PMC OAI-PMH tried for 14 PMC articles outside the open-access subset (`oai_1.txt`): 200 with a body for PMC2850172 (XYLT1/2), PMC5693660 (DHPS), PMC3085321 (NTAN1);
  **HTTP 400 for the other 11** (PMC2518666, PMC18530, PMC11139075, PMC1223510, PMC5816203, PMC3466009, PMC5655512, PMC2732019, PMC2224237, PMC1885224, PMC41033).
- PubMed connector full-text tool for PMC2518666 (SAT1): "PMC sent no full text"; the abstract carries the authors' fit.
- **P21673 SAT1 (S2, position 12)**, PMID 17516632: authors' fit in the abstract, "apparent pKa values of 7.27 and 8.87", "bell-shaped". Tier 3 from BRENDA 6.7 - 9.1: 6.82, 8.98
  (errors 0.45, 0.11); default 6.76, 9.04 (0.51, 0.17). Figure and full text closed.
- **Q96AB6 NTAN1 (S3, position 15)**, PMID 21375249 (OAI text): authors' fit "a single descending limb pKa of 8.2 +/- 0.06"; optimum 6.0 - 7.5 where 6.0 is the lowest pH tested;
  not a bell over the range tested (no acid limb). Tier 4 = default here (width 1.5 < 2.50): pKa2 7.89, error 0.31. Figure image closed.
- XYLT1/XYLT2 (PMC2850172, OAI text): "The pH optima of both enzymes with both buffers employed was fairly broad, but with a peak around pH 7.5-8.0 in both cases (Figure 3B)";
  Figure 3B itself closed (not open-access subset): no points. DHPS (PMC5693660, OAI text): tested only 8.0 to 9.5 at four pH values; one level in the text (">30% of the maximum value at pH 9.0" at pH 8, partial reaction); figure closed: no profile.
- Run `run_g9my3vksa304gyq181h76654x9`.
- Next: figures as the zips arrive (RNMT, NAGA, AICDA, GCK, ASAH1, BDH2, PRDX6, GALC, TPP1, HPSE, ABHD6, NEU3, FMO3).

## Step 5 (05:10 UTC): a publisher route for figures; NAGA fitted (row 5)
- Europe PMC's figure-zip endpoint answered 500 five times running for PMC10894281 (still retried in the background, `supp_loop_1.log`). EBI's FTP host tried as a second route
  (`/pub/databases/pmc/pdf/OA/`, listing read; two guessed article paths 404, one directory listing reset): not pursued.
- **Publisher image hosts read through the project's reader**: `www.mdpi.com/.../article_deploy/html/images/<figure>.png` answered 200 (robots admitted it);
  `media.springernature.com` answered 503 once (transient, to retry).
- **P17050 NAGA (S2, position 5)**, PMID 29748462 (Mar Drugs 2018, PMC5983286), Figure 2, 17 points pH 3.0 to 6.2 located by image processing (run `run_3hg0jcycq3vsrv3ws2c4916ezq`):
  43.1, 45.8, 59.6, 65.5, 70.1, 80.0, 84.1, 88.8, 93.0, 96.3, 99.9, 96.6, 80.7, 66.7, 57.8, 50.9, 47.2 (% of maximum).
  Fit (run `run_dc89efv0pp254229b2fmqm5xz2`): pKa1 3.28, pKa2 6.04, separation 2.76, width 2.89, rms 0.054 (Gaussian rms 0.044). Bell by the rule, asymmetric (slow rise, steeper fall).
  Tier 3 from BRENDA 4 - 6: 4.21, 5.79 (errors 0.93, 0.25). Default: 3.86, 6.14 (errors 0.58, 0.10). **The default is closer on both constants.** At rest 4.7 a shift of -0.3/+0.3: fit 0.986/0.976, tier 0.832/1.061, default 0.904/1.031.
- Next: the full text XML (captions) of the other open candidates, then their figures from the publishers.

## Step 6 (05:27 UTC): GCK fitted (row 6); what the routes give
- Springer Nature's image host answered 503 on six tries each for four figures over seven minutes (`springer_1.txt`): transient by the rule, still owed, not a refusal.
  Europe PMC's figure zips: PMC6684659 arrived on a later try; PMC10894281 gave 500 eight times; PMC5983286 and PMC2193777 answered 200 with an empty error bean.
- Caption search extended to the other 74 enzymes of S2 and S4 (`find_3.txt`); full text read for NAA10 (PMC7036845), CTSL (PMC10418366, the pH figure is a beetle's cathepsin), LGMN (PMC9604545),
  PON1 (PMC9027646), BCHE (PMC11124411): none has a pH-activity figure of the human enzyme.
- **P35557 GCK (S3, position 8)**, PMID 31388064 (Sci Rep 2019, PMC6684659), Figure 1F, 17 points read on a pixel grid (run `run_hjm8cwwcv7zc5jncr4wq1z3k33`):
  Tris 7.43:66.5, 7.49:66.5, 7.70:76.8, 7.91:89.9, 8.09:93.5, 8.31:96.2, 8.48:97.8, 8.68:97.4; glycine 7.94:89.1, 8.39:92.3, 8.65:100, 8.93:91.9, 9.21:87.5, 9.43:72.8, 9.61:66.5, 9.81:48.2, 9.99:29.2.
  Fit (run `run_aecdgvyqce9aq6xe1jbbzd3ntx`): pKa1 7.29, pKa2 9.71, separation 2.42, width 2.61, rms 0.032. Bell. Tier 4 = default from UniProt 6.0-8.0: 5.86, 8.14; errors 1.43 and 1.57.
  **The width is the default's (2.42 against 2.28); the centre is 1.5 units off**, because this paper disputes the earlier optimum, not because the range was misread.
- A citation I had typed from memory in the GCK row was corrected from the saved XML (authors Simcikova and Heneberg); every other citation is to be checked against its saved copy before the end.
- Next: BDH2 (PMC8914325, PMC11840923), RNMT, PRDX6, FMO3 as their figures arrive; then the purposive wide ranges by text.

## Step 7 (05:34 UTC): constants the authors report in an abstract; GBA, TYMP (two rows), MAOA, CA2 (rows 7 to 11)
- Abstract search at Europe PMC for the sampled proteins, `(names) AND ABSTRACT:"pKa"... AND ABSTRACT:"pH" AND human` (`pk_search.py`, `pk_search_1.txt`; 65 proteins, 28 hits read, 4 usable).
- BRENDA literature ids resolved for these rows (pages saved, 05:32 UTC): 773440 = PMID 33361282; 759338 = PMID 30849523; 703627 = PMID 18573102; 650048 = PMID 11327835; 652310 = PMID 12171926; 713951 = PMID 20637176.
  In all four proteins the paper reporting the constants is **not** the paper behind the BRENDA range.
- **P04062 GBA (S2, position 28)**, PMID 3234317, abstract: "diprotic ... (pK1 = 4.7; pK2 = 6.7)". Tier 3 from 4 - 6: 4.21, 5.79 (errors 0.49, 0.91); default 3.86, 6.14 (0.84, 0.56).
- **P19971 TYMP (S2, position 61)**, PMID 24407036, abstract: "apparent pK values of 5.2 and 9.0 are involved in dThd binding and groups with pK values of 6.1 and 7.8 are involved in phosphate binding".
  Thymidine pair against BRENDA 5 - 9: tier 5.02, 8.98 (errors 0.18, 0.02); default 5.86, 8.14 (0.66, 0.86). Phosphate pair recorded as a second row, not counted (tier 1.08, 1.18; default 0.24, 0.34).
- **P21397 MAOA (S2, position 48)**, PMID 17401535, abstract: "pK(a) = 7.5 +/- 0.1 (n = 4) in MAO-A", acid limb only. Tier 3 from 6.5 - 9.5: pKa1 6.56 (error 0.94); default 6.86 (0.64).
- **P00918 CA2 (S2, position 36)**, PMID 3126084, abstract: activity-controlling group "between 6.8 and 7.0" (esterase): one ionisation, **not a bell**. Tier 3 from 5 - 9: pKa1 5.02 (error 1.88); default 5.86 (1.04).
- Run `run_zxxsgdbwsft7qyqqcpa6wyqrdb`. These four were taken out of draw order (the route found them, not the draw) and say so in `selection`.
- Next: figures for BDH2, RNMT, PRDX6, FMO3, GALC when the zips arrive.

## Step 8 (2026-12-29, 05:41-05:46 UTC): DDO through the journal's own platform

- Read: Katane et al., Biol Pharm Bull 2015;38(2):298-305, PMID 25747990, doi 10.1248/bpb.b14-00690, at J-STAGE through
  `experiments/read_public_page.py`. Page saved `data/raw/public_pages/ph_profile_check_2026-12-29_pages/jstage/57b9897a09daf001.html`
  (05:41:57Z); Figure 1 saved `.../jstage/298d238aeb8aaed2.txt` (PNG, 05:42:14Z).
- Showed: Figure 1A, 20 points over pH 5 to 13 in five buffers, read by eye on a threefold enlargement with the axes calibrated.
  A plateau from 8.3 to 12.5 with an acid limb (midpoint about 7.6) and an alkaline cliff between 12.5 and 12.75 that is far
  steeper than one ionisation. Fit (run `run_fkamp8mn7pded8ha6h8405ft0z`): pKa1 7.64, pKa2 12.63, separation 4.99, rms 0.149.
- Two rows saved (13 in the table): the BRENDA range 6.0-12.5 (tier 3: errors 1.64 / 0.13; default 0.47 / 2.24) and the UniProt
  range 8.3-12.5 (tier 4: 0.68 / 0.14; default 1.62 / 1.09). UniProt's range is the top of the profile, not its half-activity range.
- Corrected in the table: SAT1's read time and saved file; DDO's citation fields taken from the saved page's tags.
- Figure loop 3 (RNMT, PRDX6, BDH2, FMO3, GALC figure archives from Europe PMC): still answering 500 at 05:44.
- Next: one more look at the loop; then the rows for the proteins tried without a profile; then the comparison cell and report
  sections 0 and 4 to 9.

## Step 9 (2026-12-29, 05:46-05:48 UTC): rows for the proteins without a profile, the comparison, the report

- 57 rows added for proteins tried without points (48 text_closed, 4 no_profile_found, 5 figure_pending); the table now holds
  70 rows on 68 proteins (run `run_5vd90hrktffmrse8t41se8nz63`). Rows that name no PubMed id are summaries from this log.
- Comparison (runs `run_j84a46frnbtjhma0xm0j1ax9xj`, `run_w8y2tgagrknvcr229c3gbte4dz`): 17 seen limbs; tiers 2-3: tier closer
  8, default closer 6; tier 3 alone 6 to 6; tier 4 identical to the default on all 3. One limb only in 5 of 11 proteins.
- Report sections 0 and 4 to 9 written; the report is complete as far as this pass goes.
- Springer image host retried at 05:46-05:47 (503 again); Europe PMC figure loop 3 made no progress (500). Both background
  fetchers were stopped by this pass at the end; nothing is running.
- **Next, for a pass that continues:** fetch and digitise the pending figures in this order: RNMT (PMC10894281 Fig. 1A), PRDX6
  (PMC8102515 Fig. 5A), GALC (PMC6838535), BDH2 (PMC8914325 Fig. 6B), FMO3 (PMC6691536 Fig. 1b); `supp_loop.py` and
  `springer.py` in the work folder do it; then re-run the tally. Next protein in the draw after those: S2 position 17 (FMO5).

## Continuation, step C0 (2026-12-29, 14:45-14:50 UTC): a second Fable pass takes up the five pending figures

- Fable pass (Fable 5.2, checked at the start; no fallback), started by the session after the owner asked to see "the unread
  papers with those 5 figures" before ruling. Its whole job: RNMT, PRDX6, GALC, BDH2, FMO3, in that order. It writes section 11 of
  the record, this log, and the five rows of `configs/curated_enzyme_ph_profile_fits_draft.csv`; nothing else, no commit, no push.
- The checkout is on branch `claude/project-thread-yjovut` (one commit ahead of `main`, the encoder build), not on `main` as the
  brief says; the three files written here are the same on both, and no branch was switched and no encoder file touched.
- Read first: `CLAUDE.md`; the record, sections 0 to 10; this log, steps 0 to 9; the table (70 rows, 51 columns, the session's
  `quotation_check` column included); `fitlib.py`, `rows.py`, `supp_loop.py`, `springer.py`.
- `rows.save()` rewrites the table from `fits.jsonl` with 50 columns and would drop `quotation_check`; so the five rows are
  updated in place by a csv reader and writer that keep the 51 columns, and `fits.jsonl` is left as the earlier pass wrote it.
- On disk already (index of `epmc/`): open full text XML for PMC10894281 (RNMT, `epmc/f795bf3634dba772.txt`), PMC8102515 (PRDX6,
  `epmc/874309d7d09fb41a.txt`), PMC8914325 and PMC11840923 (BDH2, `epmc/5e95480ad869f6b7.txt`, `epmc/5e3d3b83b9f48e66.txt`),
  PMC6691536 (FMO3, `epmc/9d50bd7eb274ca48.txt`); also PMC12256330 and PMC6357108 (other GALC and PRDX6 papers). No saved full
  text for PMC6838535 (GALC). No figure of any of the five.
- Pacing for this continuation: every request to `www.ebi.ac.uk` at least 1.1 s after the last (a lock file holds the time of the
  last request across scripts), backing off to 10 s on 429, 500, 502, 503 and timeouts; `media.springernature.com` the same.
- Next: RNMT. The saved XML's Figure 1 caption and pH sentences, then the figure archive, then the publisher's image host.

## Continuation, step C1 (2026-12-29, 14:48-14:58 UTC): RNMT, from the authors' own table of Figure 1A

- Europe PMC's figure archive for PMC10894281 answered 200 on the first try at 14:48:51Z (195 s to arrive): a zip of 969,907 bytes,
  saved `epmc/632c02f43db93319.txt` (SHA-256 632c02f43db93319...), unpacked under `figures/PMC10894281/`. It holds Figure 1
  (`41598_2024_55184_Fig1_HTML.jpg`) **and the authors' source-data workbook** `41598_2024_55184_MOESM1_ESM.xlsx`, whose first sheet
  ("Fig1A_1B_1C_1D_1E_1F_1G_1H_1I") tabulates Figure 1A: "RNMT_Activity (%)" at pH 7, 7.5, 8, 8.5, 9, three experiments each.
  So no digitising: the points are the authors' numbers. The publisher's image host was not needed and not asked.
- Paper: Perveen S, Yazdi AK, Hajian T, Li F, Vedadi M. Sci Rep 2024;14:4509, PMID 38402266, PMC10894281, doi
  10.1038/s41598-024-55184-5; full text XML already saved, `epmc/f795bf3634dba772.txt`. It is BRENDA's own source for the row
  (literature id 779352 = PMID 38402266, `brenda_lit.jsonl`), so **this is the figure BRENDA's two levels were read from**.
- Points (mean of three, % of the mean at 7.5): 7.0: 74.49, 7.5: 100.03, 8.0: 84.98, 8.5: 46.23, 9.0: 50.01 (SD 6.4, 7.6, 9.2, 5.2,
  2.7). The panel as drawn (bars with the same means) agrees with the table. BRENDA's "about 70%" at 7.0 and "about 50%" at 9.0
  are these means.
- Fit (run `run_gd2kbb229t6gn2a50ddrdm7sbj`): pKa1 6.58, pKa2 8.63, separation 2.05, width 2.32, rms 0.114 (Gaussian 0.103); the 15
  replicate values give the same constants. Bell by the rule (0.745 at 7.0, 0.46 at 8.5). **Five points for three parameters**: the
  acid limb rests on one point (7.0), and leaving out one pH at a time moves pKa1 between 6.06 and 7.01 (unidentified without 7.0)
  and pKa2 between 8.13 and 8.97. The profile is not smooth on the alkaline side (46% at 8.5, 50% at 9.0).
- Tier 2 (6.84, 8.86): errors 0.26 / 0.23. Default (6.86, 9.14): 0.28 / 0.51. Tier closer on both limbs, by 0.02 on the acid one
  (the two assignments put pKa1 at 6.84 and 6.86, so that limb cannot tell them apart) and by 0.28 on the alkaline one.
  For reference, tier 3's reading of the same range (7.21, 8.79) would be 0.63 / 0.16 off.
- Licence sentence in the XML, recorded and not verified: "Open Access This article is licensed under a Creative Commons
  Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or
  format, as long as you give appropriate credit to the original author(s) and the source".
- Figure archive for PMC8102515 (PRDX6) arrived meanwhile: 500 at 14:52:15Z, 200 at 14:53:32Z, `epmc/` zip of 894,581 bytes,
  unpacked under `figures/PMC8102515/`. PMC6838535 (GALC): 500 four times so far (14:55 to 14:59), 75 s apart; still being asked.
- Next: PRDX6, Figure 5A (bars, pH 2 to 10), then its row; RNMT's row is written with it.

## Continuation, step C2 (2026-12-29, 14:58-15:05 UTC): PRDX6, Figure 5A read by image processing; rows written for RNMT and PRDX6

- Paper: Chowhan RK, Hotumalani S, Rahaman H, Singh LR. Sci Rep 2021;11:9657, PMID 33958651, PMC8102515, doi
  10.1038/s41598-021-89093-8 (fields from the saved XML `epmc/874309d7d09fb41a.txt`). It is BRENDA's own source for the row
  (literature id 765792), and BRENDA's commentary lists five of the figure's nine bars. Figure file
  `figures/PMC8102515/41598_2021_89093_Fig5_HTML.jpg` (709 x 296 pixels).
- Figure 5, caption: "Effect of pH (2.0–10.0) on hPrdx6’s glutathione peroxidase and aiPLA2 activity. (A) Plot of specific
  glutathione peroxidase activity (%) versus pH. The percent specific activity of the enzyme at pH 7.0 is considered as 100%".
  Bar charts, y "Specific Activity (%)" 0 to 120, x "pH" 2 to 10. Bars located by colour; scale from the bars' foot (0) and the
  top of the pH 7 bar (100); run `run_pqsk0tvwsbzrm05j1bfrqy48t4`.
- Panel A (peroxidase, the activity of BRENDA's EC 1.11.1.27 row), % of pH 7: 2: 6.3, 3: 7.3, 4: 7.8, 5: 10.3, 6: 37.0, 7: 100,
  8: 91.4, 9: 66.2, 10: 59.7. Panel B (phospholipase A2, % of pH 4): 17.8, 79.4, 100, 46.4, 12.8, 6.8, 5.8, 3.8, 2.8; a second
  profile of the same protein, fitted 2.72 / 4.82, recorded and not scored.
- Fit of panel A (run `run_m44npvt9aszfh77t7mwzewc1tx`): pKa1 6.02, pKa2 10.19, separation 4.17, width 4.20, rms 0.100 (Gaussian
  0.107). Bell by the rule. **Not a good bell**: a step from 37% to 100% between pH 6 and 7 and a floor of 6 to 10% at pH 2 to 5;
  the authors put the step down to a change of oligomer. pKa2 rests on the last bar (60% at pH 10; 9.19 without it); pKa1 is
  stable (5.68 to 6.19 leaving one bar out; 6.11 with the floor subtracted).
- Tier 2 (6.19, 10.15): errors 0.17 / 0.04. Default (6.86, 9.14): 0.84 / 1.05. Tier closer on both limbs, by a wide margin; a
  default bell 2.5 wide cannot hold a profile 4.2 wide. Tier 3's reading of the same range (6.02, 9.98) would be 0.00 / 0.21 off.
- Rows written in place for O43148 (RNMT) and P30041 (PRDX6) by `cont_rows.py` in the work folder (run
  `run_aent1kq7esw4yzntyc1p1844ez`): `outcome` profile_fitted, `counts_toward_score` both limbs, `tier` tier2, `quotation_check`
  left empty. The other 68 rows were compared before and after and are unchanged; the table round-trips byte for byte through
  the csv module. Quoted sentences then corrected to the saved text's own characters (en dashes, the ± sign).
- Europe PMC figure archive for PMC6838535 (GALC): 500 four times, then 200 at 15:00:29Z (688,036 bytes; 316 s to arrive),
  unpacked under `figures/PMC6838535/`. Gaps between requests on `www.ebi.ac.uk` so far: 75 s or more (`cont_fetch.log`).
- Next: GALC. No full text of PMC6838535 is saved yet; it is asked for after the figure loop. Then BDH2, FMO3.

## Continuation, step C3 (2026-12-29, 15:05-15:16 UTC): GALC, Figure 2A read by image processing; row written

- Paper: Ullal AJ et al., Pract Lab Med 2020;18:e00141, PMID 31720353, PMC6838535, doi 10.1016/j.plabm.2019.e00141 (the earlier
  row's "J Biol Chem" was wrong; the fields are now from the saved XML). Full text XML fetched at 15:13:11Z after one 500, saved
  `epmc/966b8beda39bd6fd.txt`; figure zip `epmc/cf4bd5158cd4e301.txt`, unpacked under `figures/PMC6838535/`. BRENDA's own source
  for the row (literature id 775429).
- Figure 2A (`gr2.jpg`), caption: "Optimal pH for GALC enzyme activity. Extracts from 9 punches from presumed normal DBS (3.2 mm
  each) were pooled and used as GALC enzyme source. The enzyme activity was measured at pH 3.4, 3.7, 4.0, 4.3, 4.6, 4.9, 5.2, and
  5.5. The figure shows mean activity of eight replicates with error bars indicating the standard deviation from the mean."
  y "GALC activity (μmol/l/h)" 0 to 2.5, x "pH" 3 to 6. Eight markers located by erosion on a fourfold enlargement, y calibrated
  on six tick marks (run `run_5fwr1fp7ynryje83dfv2vns1p6`): 0.771, 1.296, 1.906, 1.932, 1.665, 1.180, 0.874, 0.853.
  A check from the text: "1.45 μmol/l/h at pH 4.7 vs 2.0 μmol/l/h at pH 4.3"; read 1.93 at 4.3, and 1.67 / 1.18 either side of 4.7.
- Fit (run `run_s17fcbh8ahgt75e88w8pr9aekz`): pKa1 3.79, pKa2 4.82, separation 1.03, width 1.71, rms 0.078 (Gaussian 0.083). Bell.
  Stable leaving one point out (pKa1 3.65 to 3.95, pKa2 4.60 to 4.91). The alkaline side flattens at 0.44 to 0.45 (pH 5.2, 5.5)
  instead of falling on.
- Tier 2 (3.85, 4.69): errors 0.06 / 0.13. Default (3.16, 5.44): 0.63 / 0.62. Tier closer on both limbs: the profile is 1.7 wide
  and the default's bell is 2.5 wide.
- Method note: a crude extract of dried blood spots, 17 h incubation, a synthetic substrate with bile salt; human, but not a
  purified enzyme. Recorded on the row as method-dependent.
- Licence sentence met, recorded and not verified: "This is an open access article under the CC BY-NC-ND license
  (http://creativecommons.org/licenses/by-nc-nd/4.0/)." **Not CC BY**: the session's licence step should see this one.
- Row written in place for P54803 (run `run_ewcr2c1cpyceatqc5e0g1881be`).
- Figure archive for PMC8914325 (BDH2, the 2022 J Biol Chem paper): 500 at 15:05:46Z, 200 at 15:07:02Z (6,607,848 bytes),
  unpacked under `figures/PMC8914325/`; it holds `gr6.jpg` and a source-data workbook `mmc2.xlsx`. PMC11840923: 500 at 15:12:29Z,
  still being asked.
- Next: BDH2. `mmc2.xlsx` first (it may tabulate Figure 6B), then `gr6.jpg`; the 2025 paper's reported constants (7.3 and 8.7 on
  kcat/KM) are already in the saved text. Then FMO3.

## Continuation, step C4 (2026-12-29, 15:13-15:19 UTC): BDH2, Figure 6B read by image processing; a second profile from the 2025 paper's text; two rows

- `mmc2.xlsx` of PMC8914325 holds proteomics tables only (four sheets of protein and peptide identifications): no profile data.
- Figure 6B (`figures/PMC8914325/gr6.jpg`), Kwiatkowski et al., J Biol Chem 2022;298(3):101708, PMID 35150746, one of the two
  papers UniProt's comment cites. Caption: "Effect of the pH on the activity of the recombinant rat and human BDH2. The activity
  of (A) rat and (B) human enzyme was followed spectrophotometrically by measuring the conversion of NADH into NAD+ (λ = 340
  nm)." y "BDH2 activity (μmol min-1 mg-1 protein)", x "pH". Panel B, nine markers by erosion, y on four tick marks (run
  `run_9mbeje6y187a1sma2dmrctjnny`): phosphate 5.5: 8.12, 6.0: 20.32, 6.5: 28.38, 7.0: 28.13, 7.5: 25.09, 8.0: 24.12; Tris 8.0:
  21.54, 8.5: 22.50, 9.0: 24.89. Panel A is the rat enzyme and was not used.
- Fit (run `run_6adwjqn1n6z5w8g39tnrxjqbaf`): pooled pKa1 5.59, pKa2 9.93 (outside the range tested, not identified), rms 0.105;
  phosphate points alone 5.80 / 8.44, monotone rising by the rule. **One limb only**: an acid limb near 5.6 to 5.8, then a top
  that stays at 0.76 to 0.88 of the maximum to pH 9.0.
- A judgement recorded as one: the rule on the pooled points calls the alkaline limb seen (the Tris point at 8.0 is 0.76); the
  row marks it not seen, because the caption says the drop at 8.0 is between buffers and within Tris activity rises to 9.0.
- The stated range on the row (7.5 to 9.0) is UniProt's for (R)-3-hydroxybutanoate; this profile is with 4-oxo-L-proline (UniProt:
  6.5 to 7.0). Against the row as held: assigned pKa1 7.11, error 1.52 (tier 4 = default, width 1.5). Against 6.5 to 7.0: assigned
  5.61 / 7.89, acid error 0.02, and a fall at 7.9 the figure does not show.
- Second profile, from text already saved (`epmc/5e3d3b83b9f48e66.txt`, Pečaver et al., Biochemistry 2025;64(4):860, PMID
  39883584, PMC11840923): the authors' fit of kcat/KM, "an apparent pKa of 7.3 ± 0.2" and "an apparent pKa of 8.7 ± 0.2", the
  second "considered with caution"; their kcat profile shows neither limb between 6 and 9. Added as a second BDH2 row,
  `authors_fit_reported`, not counted (as TYMP's second row is). The table now has 71 rows.
- Europe PMC figure archive for PMC11840923: 500 at 15:12:29Z; a further try in flight. Its Figure 2B is not needed for the row
  (the constants are in the text) and would only check them.
- Rows written by run `run_wb6pg7x3g1era104n0q3pvvr3r`.
- Next: FMO3, PMC6691536 Figure 1b: the figure archive, then the publisher's image host.

## Continuation, step C5 (2026-12-29, 15:19-15:33 UTC): FMO3, Figure 1b read by image processing; row written; the tally

- `media.springernature.com` asked three times for FMO3's Figure 1 through `experiments/read_public_page.py` (15:19:38Z,
  15:20:31Z, 15:21:14Z, 43 s or more apart): 503 each time, an HTML body of 8,739 bytes, which the reader calls busy and not a
  refusal. Not asked again once the archive arrived.
- Europe PMC figure archives: PMC11840923 (BDH2, 2025) 200, requested 15:13:17Z, 727 s to arrive, `epmc/37ed55da52219162.txt`;
  PMC6691536 (FMO3) 200 on the first try, requested 15:25:26Z, `epmc/d347b3355736dbab.txt`. Both unpacked under `figures/`.
  The background loop then asked for PMC6838535's full text a second time (15:28:28Z, 200, the same bytes): a duplicate request
  of mine, one more than was needed.
- BDH2's Figure 2B (2025 paper) looked at, not digitised: log kcat/KM and log kcat against pH, nine points, 6.0 to 9.0; it agrees
  with the reported constants. The second BDH2 row's cell now says so.
- BRENDA literature id 718455 resolved through the reader (15:29:45Z, 200, `brenda_literature/f43af7a974da8289.html`): PMID
  21859392, Fedejko-Kap et al., Xenobiotica 2011. **So BRENDA's FMO3 range is not from the paper whose figure is read here**: this
  row is independent of the stated range, as the four abstract rows of the first pass are.
- FMO3, Gao and Zheng, Microb Cell Fact 2019;18:133, PMID 31405378, PMC6691536. Figure 1 is the free purified enzyme (the
  earlier row's "immobilised in whole cells" was wrong; that is Figure 3). Figure 1b, y "Relative activity (%)", x "pH"; ten
  markers by erosion, both axes on their tick marks (run `run_568q7cgzr5p39nbjybvs93yrkj`): pH 5.9: 0.5, 6.4: 6.8, 6.8: 18.7, 7.3:
  37.5, 7.7: 77.1, 8.1: 99.5, 8.4: 44.2, 8.8: 20.2, 9.2: 10.1, 9.6: 2.5 (%).
- Fit (run `run_rvffvwsg7vem9jwa8nar5cshbt`): **the form cannot hold it**. Half-activity points by interpolation 7.42 and 8.37,
  width 0.95, under the 1.14 floor of any single-step bell; the fit goes to the limit with crossed constants (9.35 / 6.51, width
  1.15, rms 0.065). Tier 3 for a stated width of 1.0 is itself "not attainable" in `fitlib.tier_constants`, which returns both
  constants at the midpoint 7.90. By the uniform rule the error columns are 1.45 / 1.39 (tier) and 2.59 / 2.53 (default), which
  are not position errors; on half-activity points, tier 0.20 / 0.21, default 0.77 / 0.78. Tier closer on both limbs either way.
- Row written in place for P31513 (run `run_p763v5qsefhv4bzf78xjyk62vh`).
- Tally recomputed from the table (run `run_m4ydvrg68172eqbfxbegeqv7a1`). Without the five it reproduces the record: 17 limbs,
  tiers 2 and 3 8 to 6, tier 3 6 to 6. With the five: 26 limbs on 16 proteins; tiers 2 and 3 **16 to 6** (73%, interval 52 to 87%);
  tier 2 **8 to 0**; tier 3 **8 to 6**; tier 4 four limbs identical. One limb only in 6 of 16.
- The tier-2 test: PRDX6 and GALC meet its numbers on all four limbs; RNMT does not (0.26 against 0.28; 0.23 against 0.51). All
  three profiles are BRENDA's own source figures, so the test is not met on independent evidence: unanswered as posed.
- Requests on `www.ebi.ac.uk` this continuation: 16 (8 answered 200, 8 answered 500), smallest gap between starts 6.45 s
  (`cont_fetch.log`); no gap under 1.1 s.
- Next: sections 11.6 to 11.9 of the record; the full test suite; then the hand-back. Nothing is running in the background.
- **Next, for a pass that continues after this one:** the draw's next protein is S2 position 17 (FMO5). What would answer the
  tier-2 question is a second lab's profile for a tier-2 protein, or the owner's PDFs listed in section 8 (XYLT1 and XYLT2, PADI4,
  HPSE, NUDT5, CERK), with the caution that a BRENDA paper's own figure is circular however it is obtained.

## Continuation, step C6 (2026-12-29, 15:33-15:50 UTC): record finished; suite run; hand-back

- Sections 11.6 to 11.9 of the record written; two sentences of 11.7 corrected after a re-read (the centres, and which rest value
  PRDX6's multipliers are for).
- Full suite on this checkout (branch `claude/project-thread-yjovut`): 28 failures, all in
  `tests/test_study_sheet_diagrams_current.py`, each naming `mechanistic_pathway_learning/models/linear_response_encoder.py` as
  changed since its diagram or passage was checked. That file is changed by the branch's own held commit (`d531a975`), not by
  this pass, which touched only the record, this log and the table; every other test passes, the two PubMed-id guards included.
  The suite was not run on `main`.
- Working tree: three files modified (`configs/curated_enzyme_ph_profile_fits_draft.csv`, the record, this log); nothing staged,
  committed or pushed. Scratch added to the work folder: `cont_fetch.py`, `cont_fetch.log`, `cont_fetch.lock`, `cont_rows.py`,
  one line appended to `brenda_lit.jsonl`. Saved pages added under `epmc/`, `figures/` (PMC10894281, PMC8102515, PMC6838535,
  PMC8914325, PMC11840923, PMC6691536) and `brenda_literature/`.
- Nothing is running. This continuation is complete as far as its job goes: all five proteins have a profile and a row.
