# Clearing-enzyme coverage, sweep E of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
Sweep E of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: a sibling pass reading `epmc_wide_digest.txt`
(item 6 (d) of that record's section 12.2). Sweep E's scope was (1) three rows two stopped passes (A, C) determined
and could not write, and (2) five medications of the digest. The working log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_e.progress.md`, written from the first step; the rows file is
`clearing_enzyme_coverage_resume_2026-12-23_rows_e.csv`. Sweep E wrote only its own four files, edited no shared file,
committed nothing.

## Status: the pass stopped when the model fell back from Fable

E-steps 0 and 1 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated. Immediately after the three
part-1 rows were built, a system notice changed the model to **Opus 4.8** (`claude-opus-4-8`); CLAUDE.md, "Models",
stops a research step whose model falls back from Fable. So part 2 (the five medications), which is new research, was
not begun. A safety classifier also stopped one reply mid-way (the one that had printed the saved abstracts); its
content was not reproduced and the findings were confirmed briefly from the saved copies.

## 1. Part-1 rows written (three), from the saved copies the stopped passes named

Every quotation was checked literally against its saved copy by the shared `rows_build.py` logic (it refuses a row
whose quotation is not a literal substring of the saved copy, and checks the saved file's SHA-256 against the stem it
was saved under). Saved copies are in `data/raw/public_pages/fable_2026-12-23_p5resume/`, out of git as every
third-party page is. The full evidence, with address, saved copy and SHA-256, is in each row's `curation_note`.

- **pyridostigmine-PON2 (contributing)** (CID100004991). Member named by Parween et al. 2021 (PLoS One, PMID 34714861,
  PMC8555796; `487427006e02a271.txt`): recombinant human PON2, "esterase activity of PON2 is responsible for the
  hydrolysis of DHC and PB" and "mainly responsible for the hydrolysis of AChEI, DHC, and PB" (PB = pyridostigmine
  bromide). Not main: that is the hydrolysis reaction in a recombinant assay, not a share of total clearance; two human
  renal studies recorded as a limit (Eiermann 1993, PMID 8310710: renal clearance 6.65 ml/min/kg, 350% of creatinine
  clearance, 74% net tubular secretion; Chan 1977, PMID 615720: 349 to 481 ml/min), both in `c46402ae0c56ac57.txt`.
  Adds the member to proposed_clears_rows.csv line 337 (pyridostigmine, "cholinesterases, gene not named"); the FDA
  label family wording is held in the 8 December record and not re-quoted here.
- **dothiepin-UGT2B10 (contributing)** (CID100003155). Two independent human in-vitro papers (`4d7d406e37da0f97.txt`):
  Milani et al. 2020 (Drug Metab Dispos, PMID 31839590, PMC11022891): dothiepin among "selective UGT2B10 substrates",
  defined as "high fraction metabolized by UGT2B10"; Lu et al. 2017 (J Pharm Biomed Anal, PMID 28803208): "UGT1A4 and
  UGT2B10 were primarily responsible for N-glucuronidation of many tertiary amines, including ... dothiepin". The
  agency documents (HPRA Prothiaden `7ef96bb701d48f0d.pdf`, Medsafe DOSULEPIN VIATRIS `96c791663112daac.pdf`) name
  routes only (N-demethylation, S-oxidation, glucuronic acid conjugation), no gene, no fraction. No UGT1A4 edge
  proposed (Milani calls dothiepin UGT2B10-selective, against Lu naming both), recorded beside the row, not settled.
  Milani full text not obtained (Europe PMC fullTextXML 500 x4, PMC article page human check, ScienceDirect refusal),
  so the N-glucuronidation share of total clearance was not read; the row rests on abstracts.
- **dothiepin-CYP2C19 (contributing)** (CID100003155). Attia et al. 2012 (Chem Pharm Bull, PMID 23018445) and 2014
  (PMID 24492587), one group (so one independent source), recombinant CYP2C19/2D6/3A4 (`4d7d406e37da0f97.txt`):
  "2C19 could be predominant for metabolic activity on tricyclic antidepressants" and CYP2C19 wildtype "had a high
  metabolic activity for all three drugs" (amitriptyline, imipramine, dothiepin). No fraction of total clearance
  stated; the row rests on abstracts. Agency documents name routes only.

## 2. Part 2 not begun (owed)

The five medications - chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine - were not read: the model
fell back from Fable before part 2 began. They are owed and need a fresh Fable pass. (Disulfiram is the case the brief
flagged, where the medication is itself an enzyme inhibitor, so what clears it must be separated from what it
inhibits; not reached here. Fluphenazine appears as a comparison compound in the dothiepin CYP sources, Attia
2012/2014, where 2C19 was "not" predominant for phenothiazine-related antipsychotics - a starting point for the next
pass, not judged here.)

## Model record

| Steps | Model | What it did |
|---|---|---|
| E-steps 0 to 1 (24 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Predecessors' work read; the three part-1 rows built from the saved copies the stopped passes named, every quotation checked literally. A safety classifier stopped one reply mid-way; its findings were confirmed briefly from the saved copies, not reproduced. |
| after the switch (24 December 2026) | Opus 4.8 (`claude-opus-4-8`), after a system notice changed the model | Clerical only: the stop note in the log and this record. Part 2 (the five medications) not begun; no source judged and no row written or changed on the fallback model. |
