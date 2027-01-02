# Reading the thioridazine and escitalopram clearing-enzyme papers against their own tables

Pass of 2 January 2027, on Fable 5.2. Commit at start: f4643bd7. No model-change notice received.

Why: section 12.2 item 7 of `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` records every paper behind
a row was read as its abstract only; no enzyme, rank or fraction checked against a paper's own tables. This pass reads
the three owner-supplied PDFs page by page (pdfplumber, python3 -I) and checks the rows.

Papers, on disk (never commit, never delete):
- data/raw/owner_supplied/2026-12-29/Wojcikowski_2006_DMD_thioridazine_CYPs.pdf  SHA-256 6c75e95c...608bc  PMID 16272405  DOI 10.1124/dmd.105.006445
- data/raw/owner_supplied/2026-12-29/Wen_2009_CBI_phenothiazine_metabolic_activation.pdf  SHA-256 87dbf498...cb3c  PMID 19482014  DOI 10.1016/j.cbi.2009.05.014
- data/raw/owner_supplied/2026-12-29/vonMoltke_2001_DMD_escitalopram_in_vitro.pdf  SHA-256 85a4d7e5...4cdbe  PMID 11454728

## The rows as they stand (quoted before reading)

### thioridazine (CID100005452), proposed_clears_rows.csv
- CYP1A2, role "contributing", no fraction, 1 source "ChEMBL (literature-referenced)", refs PMID:16272405; PMID:19482014. Note "ChEMBL only".
- CYP2D6, role "main", fraction "slow hydroxylators: AUC 4.5-fold", 3 sources (FDA label; FDA PGx table; ChEMBL), refs PMID:16272405; PMID:19482014. FDA label quote about CYP2D6 inhibition. CPIC B/C.
- CYP3A4, role "contributing", no fraction, 1 source ChEMBL, ref PMID:16272405. Note "ChEMBL only".
- configs/drug_clearing_enzymes.csv thioridazine: only CYP2D6, gives_an_edge True (FDA PGx table, poor metabolisers).

### escitalopram
- escitalopram is SPLIT from citalopram (configs/perturbation_identity_overrides.csv line 2, decision 9.121 C5): "the S-enantiomer of citalopram, a drug of its own with its own ChEMBL parent (CHEMBL1508) and label".
- There are NO escitalopram-specific rows in proposed_clears_rows.csv or drug_clearing_enzymes.csv. The clearing-enzyme rows present are for **citalopram** (CID100002771): CYP2C19 (main, PM: AUC +107%) and CYP3A4 (main). Label quote for both: "In vitro studies using human liver microsomes indicated that CYP3A4 and CYP2C19 are the primary isozymes involved in the N-demethylation of citalopram." The citalopram CYP2C19 curation_note already cites von Moltke 2001 (PMID 11454728, S-isomer: 37% CYP2C19, 28% CYP2D6, 35% CYP3A4).
- So von Moltke 2001 bears on the citalopram rows; its escitalopram (S-citalopram) results are what this pass must isolate.

## Ruling this pass turns on
An enzyme on an ACTIVATION route (makes a reactive metabolite) is not a clearing edge — wrong sign (disulfiram precedent). Wen 2009 is about metabolic activation, so for each enzyme say whether it removes the compound or makes a reactive metabolite.

## Plan
1. Wojcikowski 2006 (thioridazine) — finish first.
2. Wen 2009 (thioridazine + chlorpromazine activation).
3. von Moltke 2001 (escitalopram).

## STOP — model change (2 January 2027)

A system notice changed this pass's model from **Fable 5.2 to Opus 4.8** mid-pass. Reading these papers and
turning what they say into claims is research, which runs on Fable only (CLAUDE.md, "Models"; a research step
whose model falls back from Fable is stopped and reported, not finished on the fallback model). Stopping at once,
finishing nothing on Opus.

**Exactly what was saved before the stop** (all above this note):
- The rows as they stand, quoted from `proposed_clears_rows.csv` and `configs/drug_clearing_enzymes.csv`
  (thioridazine: CYP1A2 contributing, CYP2D6 main + "slow hydroxylators: AUC 4.5-fold", CYP3A4 contributing).
- The finding that there are **no escitalopram-specific clearing rows**: the rows are under **citalopram**
  (CID100002771, CYP2C19 + CYP3A4), and escitalopram is split from citalopram by decision 9.121 C5; von Moltke 2001
  is already cited in the citalopram CYP2C19 note.
- The activation-route ruling and the plan.
- The three PDFs verified present and readable (page counts and text-layer lengths checked; SHA-256 recorded).

**NOT done** (all owed to a Fable successor): no page of any of the three papers was read for content; no enzyme,
rank, fraction, evidence kind or activation-vs-clearance judgement has been extracted or checked against any table.
Nothing in the summary report `.md` beyond what mirrors this log.

A Fable successor starts fresh at Plan step 1 (Wojcikowski 2006), reading this log first.
