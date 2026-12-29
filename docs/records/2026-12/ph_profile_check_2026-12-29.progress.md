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
