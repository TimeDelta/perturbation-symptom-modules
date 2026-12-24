# Clearing-enzyme coverage, sweep D of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**

This is sweep D of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: a sibling of passes A, B, C reading
`epmc_wide_digest.txt` medication by medication. Sweep D's scope was five medications and nothing else, in this
order: remifentanil, rivastigmine, scopolamine, benztropine, butorphanol. The working log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_d.progress.md`, written from the first step; the rows file is
`clearing_enzyme_coverage_resume_2026-12-23_rows_d.csv`. Sweep D wrote only its own four files, edited no shared or
sibling file, committed nothing. The sections below transcribe what Fable 5.2 read, as the log holds it.

## Status: the pass stopped when the model fell back from Fable

D-step 0 (context) and D-step 1 (remifentanil) ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt
stated. Immediately after the remifentanil finding was logged, a system notice changed the model to **Opus 4.8**
(`claude-opus-4-8`). CLAUDE.md, "Models", stops a research step whose model falls back from Fable, so the pass stopped
before reading the remaining four medications.

What that leaves:
- **Read and judged on Fable:** remifentanil only (1 of 5), with three follow-up Europe PMC searches (all 200).
- **Not begun:** rivastigmine, scopolamine, benztropine, butorphanol. No reading recorded for them, none attempted on
  the fallback model.
- **Not written:** the rows file carries its header alone. Remifentanil produced no gene row (reasoning below).

## Pages and sources

Every Europe PMC search went through the shared reader (`clearing_enzyme_coverage_resume_2026-12-23/fetch.py`, robots
file first, human checks reported as refusals, 429/500/503 retried, never a cache or mirror), with its index pointed
at `pages_index_d.tsv` beside that folder, so sweep D did not touch the shared `pages_index.tsv` or any sibling index.
Saved responses are in `data/raw/public_pages/fable_2026-12-23_p5resume/`, named by the first 16 characters of the
SHA-256, out of git. The digest read is that folder's `epmc_wide_digest.txt`, SHA-256
`8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207` (checked). No robots rule refused a fetch; no page
carried text addressed to an AI assistant.

## 1. remifentanil — NO GENE: a source names the activity, no member gene (the esterase case the brief flagged)

The committed row (`clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv`, CID100060814) reads
`enzyme_as_named` = "nonspecific esterases, gene not named", role main, "fraction >95%; not plasma cholinesterase",
from the FDA label (set id 4dbcb8f9-1987-4b66-bd2f-d251fda0be10). Sweep D read digest parts A
(`33b8762197a2cdd8.txt`, 60 hits) and B (`07508f35aa78ddf5.txt`, 47 hits) and ran three follow-up searches, all
answered 200:

- `bb68d82903d9fd53.txt` (TITLE remifentanil + carboxylesterase/CES1/CES2/hCE/arylesterase/paraoxonase/
  acetylcholinesterase): 1 hit, an oxidative-stress study, no clearing enzyme.
- `12c2d2c2058a7749.txt` (ABSTRACT remifentanil + hydrolysis/degradation + erythrocytes/red cells/tissue esterases/
  recombinant/liver microsomes/S9): 9 hits.
- `e122eacb6ccafe74.txt` (ABSTRACT remifentanil + carboxylesterase/CES1/CES2/arylesterase/erythrocyte esterase): 5
  hits, all remimazolam (a different medication, cleared by CES1) or oxidative stress — none names a carboxylesterase
  gene for remifentanil.

Every abstract names the clearing activity and none names a member gene:
- PMID 7902033 (Westmoreland et al., *Anesthesiology* 1993, 24 patients): "rapid hydrolysis by esterases in blood and
  tissues"; total clearance 250-300 L/h, "approximately three to four times greater than the normal hepatic blood
  flow" (so not confined to the liver).
- PMID 8875131 (Patel & Spencer, *Drugs* 1996, review): "rapidly hydrolysed by nonspecific plasma and tissue
  esterases".
- PMID 26758072 (Kamata & Tobias, *J Anesth* 2016, review): "hydrolysis by non-specific plasma and tissue esterases".
- PMID 27370912 (Piazza et al., *Int J Pharm* 2016): "metabolized by serum and tissue esterases"; the in-vitro work
  used Rhizopus oryzae, equine and porcine liver esterases (non-human), no human gene named.
- PMID 21258236 (Welzing et al., *Anesthesiology* 2011): "rapidly metabolized by nonspecific blood esterases".
- **PMID 12401616 (Davis et al., *Anesth Analg* 2002, in-vitro human blood):** the one abstract naming a candidate
  member, and it is a NEGATIVE — "no differences in whole blood, red cells, or plasma half-life between normal and
  butyrylcholinesterase-deficient" patients; "a butyrylcholinesterase-deficient patient should not have altered
  remifentanil kinetics." So butyrylcholinesterase (gene BCHE) is named and measured NOT to be the clearing enzyme.
- PMID 9229981 (Nigrovic et al., *Anaesthesist* 1997, review): remifentanil is "hydrolysed by nonspecific esterases
  in plasma (carboxyesterases)" — names the class carboxyesterases, no member gene.
- Two review hits (PMID 12370680 Chillemi 2002; PMID 16114980 / 16332149 Scott 2005) say loosely "plasma
  cholinesterase". That contradicts Davis's measured negative on butyrylcholinesterase; recorded here as a
  disagreement, not a gene source, and not settled.

**Finding: no gene edge.** The clearing activity is nonspecific blood and tissue (carboxyl)esterases; no abstract
names a specific carboxylesterase gene (CES1 or CES2) for remifentanil, and the one named candidate gene (BCHE) is
shown not to clear it. Putting CES1 on an edge from the generic word "carboxyesterases" would be a gene by analogy,
which CLAUDE.md bars. The committed family row stands and is strengthened; nothing new is written as a gene edge, and
this is not an owner question — the evidence is a clean no-member.

## 2. rivastigmine, scopolamine, benztropine, butorphanol — not begun

The model fell back before these were read on Fable. Their digest parts are at lines 1137 (rivastigmine), 1309
(scopolamine), 1463 (benztropine) and 1490 (butorphanol) of the digest. Prior passes (8 December record) recorded:
rivastigmine's label names cholinesterases (its own target; main), scopolamine's label names no enzyme, and benztropine
and butorphanol had US labels read and silent on the enzyme, with 0-hit literature sweeps on 8 December. These four are
owed to a later Fable pass.

## Model record

| Steps | Model | What it did |
|---|---|---|
| D-step 0, D-step 1 (24 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Context read; remifentanil's digest parts and three follow-up searches read and judged (section 1). |
| after the switch (24 December 2026) | Opus 4.8 (`claude-opus-4-8`), after a system notice changed the model | Clerical only: the stop note in the log, this record as a transcription of what Fable read, and the rows file created with its header alone. No source judged, no row written. |
