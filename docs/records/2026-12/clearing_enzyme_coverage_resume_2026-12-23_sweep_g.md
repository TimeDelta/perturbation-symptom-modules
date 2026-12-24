# Clearing-enzyme coverage, sweep G of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
Sweep G of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: a sibling pass reading
`epmc_wide_digest.txt` (item 6 (d) of that record's section 12.2). Its scope was five medications of the digest, in
this order: chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine. The working log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_g.progress.md`, written from the first step; the rows file is
`clearing_enzyme_coverage_resume_2026-12-23_rows_g.csv` (no rows); the pages index is
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_g.tsv`. Sweep G wrote only its own four files, edited no
shared or sibling file, committed nothing and pushed nothing.

## Status: two of five read, then the model fell back from Fable

G-steps 0 to 2 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated. Immediately after the
disulfiram findings were logged, a system notice changed the model to **Opus 5** (`claude-opus-5`); CLAUDE.md,
"Models", stops a research step whose model falls back from Fable. So **droperidol, dyclonine and fluphenazine were
not read** and remain owed, with the fluphenazine pointer the brief left (Attia et al. 2012 and 2014, saved copy
`4d7d406e37da0f97.txt`, where CYP2C19 was said not to be predominant for phenothiazine-related antipsychotics) not
judged. A safety classifier also stopped one reply mid-way, the one printing the disulfiram abstracts' enzyme
sentences; its content was not reproduced and the findings were written into the log from the saved copies.

The digest's SHA-256 was checked and matches (`8bede966...7207`). Every Europe PMC request was made through the
pass's own wrapper around the shared `fetch.py` (robots file first, one request a second, 429/500/503 retried after a
wait, no cache or mirror), with the index pointed at `pages_index_g.tsv` so that no shared file was written. All
eight requests were answered 200; no robots refusal, no human check, no permission request, and no page outside
Europe PMC was read. No text addressed to an AI assistant was met.

## 1. chlordiazepoxide: nothing, no row

Digest parts A (`57332b299ca52129.txt`, 4 hits) and B (`03b8f43037e34a03.txt`, 16 hits) hold no sentence naming an
enzyme that clears this medication: a docking study, rat brain amines, kinetics in alcoholic hepatitis, and enzyme
words belonging to other subjects (pseudocholinesterase inhibition in vitro, aldehyde dehydrogenase activity, codeine
and CYP2D6). Three follow-up searches (saved `c598d388c70260a5.txt`, 252 hits; `59b0f4f292a4bb95.txt`, 10;
`d2e377d6e14fe4bc.txt`, 2) returned no primary paper attributing its clearance to a member gene: the title search
gives rodent induction studies and pre-1990 work naming no member, and the one human-cell paper (PMID 20080160) shows
only that it does **not** induce CYP1A2 or CYP3A4, which is induction and not clearance. Reviews in the first search
may assert CYP3A4 for benzodiazepines as a class; those were not followed, since a class statement unsupported by a
phenotyping study would put a gene on the edge by analogy, which CLAUDE.md forbids. Its US label is silent on the
enzyme (8 December record). Owed, if the session wants the route closed: a second agency's document.

## 2. disulfiram: a candidate, not a row, with the owner question named

What it **inhibits** is kept apart from what **clears** it. Nearly every digest hit (A `2831aaedc2a6e385.txt`, B
`fd6c2d60f22707a6.txt`, 284 and 289 hits, 25 kept each) is disulfiram as an inhibitor - of ALDH, ALDH2, ALDH1A1,
CYP2E1, MGMT, FROUNT, DHODH. None of those is a clearing edge.

Its own clearance, from the follow-up searches (`9f627f7a82d565ac.txt`, `b9f49de765789f39.txt`,
`61687da8771b3f34.txt`, `f480ca447fddae88.txt`):

- The **parent's first step is not enzymatic**. PMID 1646921 (Nagendra et al. 1991, Life Sci) reports that glutathione
  reductase itself does not reduce disulfiram; the reduction to diethyldithiocarbamate came from glutathione produced
  by the reductase system. So no edge for GSR.
- **S-methylation of diethyldithiocarbamate**: PMID 8392551 (Glauser et al. 1993, J Pharmacol Exp Ther) - human liver
  microsomal thiol methyltransferase and cytosolic thiopurine methyltransferase (TPMT), each activity highly
  correlated with the S-methylation across 19 and 20 individual livers.
- **Oxidation of the methyl ester**: PMID 9756035 (Madan et al. 1998, Alcohol Clin Exp Res), cDNA-expressed human
  enzymes plus correlation and antibody work - CYP3A4/5 the major contributors to sulfoxidation, with CYP1A2, CYP2B6,
  CYP2E1 and CYP3A4/5 contributing to thiono-oxidation. PMID 10443982 (Pike et al. 1999), human liver microsomes -
  primarily CYP450 with a stated **10% contribution from FMO**, recombinant FMO3 an efficient catalyst. PMID 11159801
  (Pike et al. 2001, Drug Metab Dispos), human renal microsomes and recombinant **FMO1** - FMO inhibition cut sulfine
  formation 75 to 89% while CYP oxidation was negligible.

Every one of these enzymes acts on a **metabolite** (diethyldithiocarbamate or its methyl ester), not on disulfiram,
and the parent's own first step is non-enzymatic. The 8 December record settles the metabolite question only for
labels that name the step (clobazam, tetrabenazine, brivaracetam, tramadol, lisdexamfetamine, all left as open options
in its section on the six metabolite rows). So disulfiram is recorded here as a **candidate with the question named,
not as a row**: *does an enzyme acting on a downstream metabolite give a clearing edge for the parent perturbation,
where the parent's own first step is non-enzymatic?* If the owner's answer is yes, the genes a source names for this
medication are CYP3A4, CYP3A5, CYP1A2, CYP2B6, CYP2E1, FMO3, FMO1 and TPMT; the microsomal thiol methyltransferase
takes **no gene**, since the source names no gene for it and no gene goes on an edge by analogy. The PharmGKB
disulfiram pathway summary (PMID 37728645) was retrieved but its Europe PMC record holds a one-line abstract, so
nothing was read from it; its full text is a route a later pass can take.

## 3. Not read, owed

**droperidol, dyclonine, fluphenazine** - not begun; the model fell back from Fable first. The brief's fluphenazine
pointer is untouched and still the place to start.

## Model record

| Steps | Model | What it did |
|---|---|---|
| G-steps 0 to 2 (24 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Predecessors' work read; chlordiazepoxide and disulfiram read in the digest and followed up through Europe PMC (eight requests, all 200); findings logged. |
| after the switch (24 December 2026) | Opus 5 (`claude-opus-5`), after a system notice changed the model | Clerical only: the stop note in the log, this record, the empty rows file. No source judged, no row written or changed, the three remaining medications not begun. |
