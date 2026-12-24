# Sweep E of the wide digest: progress log (24 December 2026)

Model check: the system prompt names **Fable 5.2** (`claude-fable-5-2`). Research may proceed. If a notice changes
the model, the pass stops at once and says so here.

Scope: (1) three rows two stopped passes determined and could not write (pyridostigmine-PON2; dothiepin-UGT2B10;
dothiepin-CYP2C19); (2) five medications of the digest, in order: chlordiazepoxide, disulfiram, droperidol, dyclonine,
fluphenazine. Files written: this log, `..._sweep_e.md`, `..._rows_e.csv`, `.../pages_index_e.tsv`. No shared or
sibling file edited, nothing committed.

## E-step 0. Predecessors' work read (24 December 2026)

- Read: sweep A's log (A-step 3 and its stop note), sweep C's record and log (C-steps 2 to 4 and stop note), the
  tools `rows_build.py`, `digest_view.py`, `followup.py`, `check_quotes.py`, the row form in `..._rows_a.csv`.
- Next: check the saved copies for part 1 and build the three rows.

## E-step 1. Part-1 rows (24 December 2026)

- A safety classifier stopped one reply that had printed the saved abstracts; its text is not reproduced (brief).
  Findings confirmed from saved copies: PMID 34714861 in `487427006e02a271.txt` (the two PON2 sentences present);
  PMID 8310710, 615720 in `c46402ae0c56ac57.txt` (renal-clearance sentences present); PMID 31839590, 28803208,
  23018445, 24492587 all in `4d7d406e37da0f97.txt` (the dothiepin sentences present); dothiepin agency PDFs
  `7ef96bb701d48f0d.pdf` (HPRA Prothiaden), `96c791663112daac.pdf` (Medsafe DOSULEPIN VIATRIS) carry the route
  sentences. Building the three rows through a spec + the shared rows_build logic (every quotation checked literally).

- Three rows written to `..._rows_e.csv` (MD5 84f2ae877352cbe9ee202a1e589580eb): pyridostigmine-PON2 (contributing),
  dothiepin-UGT2B10 (contributing), dothiepin-CYP2C19 (contributing). rows_build.py checked every quotation literally
  against its saved copy and would refuse any that was not present; it wrote 3 rows.

## STOP. The model fell back from Fable 5.2 to Opus 4.8 (24 December 2026, after the three part-1 rows)

A system notice changed this session's model to Opus 4.8 (`claude-opus-4-8`) immediately after the three part-1 rows
were built. CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and reported, not
finished on the fallback model." So sweep E stops here, as all its predecessors did.

- **Done on Fable 5.2**: E-step 0 (predecessors' work read) and E-step 1 (the three part-1 rows built from the saved
  copies the stopped passes named, every quotation literally checked). The three rows carry the limits and notes the
  brief asked for: the renal-handling studies beside pyridostigmine-PON2; for dothiepin, that the agency documents name
  routes only, that no fraction of total clearance is stated, that the rows rest on abstracts, and that no UGT1A4 edge
  is proposed (Milani calls dothiepin UGT2B10-selective; Lu names UGT1A4 and UGT2B10 together), recorded, not settled.
- **Flag**: the part-1 rows rest entirely on determinations made by sweeps A and C on Fable 5.2 (brief part 1 framed
  them as "three rows two stopped passes determined and could not write"); sweep E assembled them from the saved copies
  with a literal quotation check. The build completed before the switch notice appeared.
- **Not done (part 2, all research, not begun)**: chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine.
  Their digest parts were not read and no row rests on them. These are owed and need a fresh Fable pass. (Note for the
  next pass: fluphenazine appears as a comparison compound in the dothiepin CYP sources, Attia 2012/2014,
  `4d7d406e37da0f97.txt`, PMID 23018445/24492587, which found 2C19 "not" predominant for phenothiazine-related
  antipsychotics - a starting point, not judged here.)
- **A classifier stop, reported as the brief asks**: one reply that had printed the saved abstracts was stopped
  mid-way; its content was not reproduced, and the findings were confirmed briefly from the saved copies in E-step 1.
- **Done after the switch, as clerical work only**: this stop note and the record below. No source was judged, no row
  written or changed and no claim made after the switch.
