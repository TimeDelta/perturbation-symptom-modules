# Progress log: Court 2002 and Court 2004 on the UGT conjugation of oxazepam

Research pass begun 2 January 2027 for `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` section 12.2
item 7 (every oxazepam row rests on an abstract, not the paper's own tables). Repository at commit `f4643bd7` on
`main`. Report: `oxazepam_ugt_papers_2027-01-02.md` beside this log. Nothing is committed; no code, config, CSV or
decision row is edited.

## STOP NOTE — 2 January 2027 — model changed off Fable

A system notice changed this session's model from Fable 5.2 to **Opus 4.8** during orientation, before any page of
either owner-supplied PDF had been read. Under CLAUDE.md ("Research is done on Fable"; "A research step whose model
falls back from Fable is stopped and reported, not finished on the fallback model") and this pass's brief, the pass
stops at once and finishes nothing on the other model. Reading the papers' text, naming their enzymes, enantiomers,
evidence kinds and fractions, and appraising the rows are all research and are **not** done here.

### Exactly what had been saved when the model changed

Nothing of the papers' content. No page of either PDF was read. Only repository state was gathered (no research):

- The two owner-supplied PDFs are present and readable with `pdfplumber` 0.11.10 under `python3 -I`:
  - `data/raw/owner_supplied/2026-12-29/Court_2002_DMD_oxazepam_UGT_stereoselective.pdf` — 9 pages, SHA-256
    `09309d7a32a53aa733c0f18226ee4df5ca1cb2390dbfe8333db49107e38342c8`.
  - `data/raw/owner_supplied/2026-12-29/Court_2004_JPET_UGT2B15_D85Y_oxazepam.pdf` — 10 pages, SHA-256
    `44e9d73c03a75ee5b7aa40ff41f7bd9ad4e8bcec7ee7e2196844534bc386fa9f`.
- The four oxazepam rows to check were read from
  `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv` (lines 293-296) and quoted
  below as they stand. **Oxazepam appears in none of the committed `configs/drug_clearing_enzymes.csv` rows** (checked
  2 Jan 2027; the committed table has no UGT rows at all), so the rows to confirm/correct are the proposed rows only.

The four proposed oxazepam rows, verbatim from `proposed_clears_rows.csv` (columns: enzyme_gene, enzyme_as_named,
role, fraction_or_size, gives_a_candidate_edge, n_sources, sources-type, sources-note):

- Row 293: enzyme_gene empty; enzyme_as_named `UGT, isoform not named in the label`; role `main`;
  fraction_or_size `a single major glucuronide`; gives_a_candidate_edge False; source FDA label; quote
  "This product has a single, major inactive metabolite in man, a glucuronide excreted in the urine."
- Row 294: `UGT1A9`; role `minor`; fraction_or_size `R-oxazepam only, "the minor R-oxazepam glucuronide" (in vitro)`;
  gives_a_candidate_edge True; n_sources 1; primary literature; note "Court et al. 2002 (PMID 12386133) and Court et
  al. 2004 (PMID 15044558), one laboratory; one source".
- Row 295: `UGT2B15`; role `main`; fraction_or_size `S-oxazepam glucuronide is "the major oxazepam metabolite" (in
  vitro, 54 livers); in vivo the UGT2B15 D85Y genotype "accounted for 34% of interindividual variability" in oral
  clearance (30 healthy men)`; gives_a_candidate_edge True; n_sources 1; primary literature; cpic C/D; note "Court et
  al. 2002 (PMID 12386133); Court et al. 2004 (PMID 15044558); He et al. 2009 (PMID 19916996, in vivo); CPIC UGT2B15
  level C/D (no recommendation); the label names no isoform".
- Row 296: `UGT2B7`; role `minor`; fraction_or_size `R-oxazepam only, "the minor R-oxazepam glucuronide" (in vitro)`;
  gives_a_candidate_edge True; n_sources 1; primary literature; note "Court et al. 2002 (PMID 12386133) and Court et
  al. 2004 (PMID 15044558), one laboratory; one source".

### Next step for a Fable successor

Read Court 2002 whole (9 pages) with `pdfplumber` under `python3 -I`, methods and results tables included, and write
its section before opening Court 2004; print short extracts only (a safety classifier cut an earlier pass that
printed long clinical prose). For each paper record, per the brief: which UGT genes it names as conjugating oxazepam
itself (verbatim sentence/cell + page); which enantiomer (R vs S) each result belongs to, since oxazepam is a
racemate and a figure may be one enantiomer, not the compound as given; whether the enzyme acts on parent or
something else; the evidence kind (recombinant panel / HLM + inhibitor or antibody / genotype-phenotype / clinical) —
mark, do not decide; any share, rank, intrinsic clearance or fold change and which of the three figure kinds it is
(share of dose / share of in-vitro metabolism / fold change of exposure), noting a per-enzyme intrinsic clearance is
none of the three until abundance is applied; and whether each row above is confirmed, corrected or not reached. Both
papers are one laboratory (Court), so state whether they are one source or two for any claim. Recommend row edits;
do not make them.
