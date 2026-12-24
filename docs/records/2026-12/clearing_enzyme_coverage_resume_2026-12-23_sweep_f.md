# Clearing-enzyme coverage, sweep F of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
Sweep F of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: a sibling pass reading `epmc_wide_digest.txt`
(item 6 (d) of that record's section 12.2). Sweep F's scope was four medications of the digest, in this order:
rivastigmine, scopolamine, benztropine, butorphanol. The working log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_f.progress.md`, written from the first step; the rows file is
`clearing_enzyme_coverage_resume_2026-12-23_rows_f.csv` (header alone: no row was written); the fetch index is
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_f.tsv`. Sweep F wrote only its own four files, edited no
shared or sibling file, committed nothing. Sibling pass G worked other medications at the same time.

## Status: the pass stopped when the model fell back from Fable

F-steps 0 and 1 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated. Immediately after the
rivastigmine findings were logged, a system notice changed the model to **Opus 5** (`claude-opus-5`); CLAUDE.md,
"Models", stops a research step whose model falls back from Fable. So the three remaining medications
(scopolamine, benztropine, butorphanol) were not read. A safety classifier also stopped one reply mid-way through the
rivastigmine step (the one that had extracted the abstracts); its content was not reproduced and the findings were
logged briefly in a fresh reply, as the brief asks.

## 1. rivastigmine: no row; one candidate with a question for the owner

The digest part (A: 25 of 337 hits kept; B: 25 of 85) is almost entirely about what this medication *inhibits*
(acetylcholinesterase and butyrylcholinesterase) and about analogues, hybrids and formulations, not about what clears
it. The separation the brief asked for is the whole difficulty here: the family the US label names for clearance
("cholinesterase-mediated hydrolysis", `proposed_clears_rows.csv` line 349, role main) is the medication's own target,
which is also why the 8 December record flags it under option O11 (section 12.2's list of the ten family-only rows).

Three follow-up Europe PMC searches were made through the shared reader (robots file first; one request a second), all
answered 200: saved `6d4bfd2063455077.txt`, `d1b0ef9d2482fdbf.txt` and the third as `pages_index_f.tsv` records. They
turned up member-level genes named for this medication itself, but none from a reaction-phenotyping measurement of its
clearance:

- **UGT2B7**, named by Cacabelos 2020 (Expert Opin Drug Metab Toxicol, PMID 32520597, a review) in parentheses beside
  this medication, contrasting it with the other agents of the class; and by Sonali et al. 2013 (CNS Neurosci Ther,
  PMID 23206182), a genotype-concentration association study whose conclusion reports higher levels and poor response
  in UGT2B7 poor-metabolizer subjects under *combination* therapy. The quotations are in the log and in the saved
  copies; they were not re-pasted here, the classifier having stopped the reply that printed them.
- **BCHE** (as the BCHE-K variant), named by Cacabelos 2020 and by Prendecki et al. 2020 (PMID 32321403) - but as a
  reduced-activity *target* variant associated with response, which is pharmacodynamics, not clearance. Noetzli and
  Eap 2013 (Clin Pharmacokinet, PMID 23408070) likewise name the cholinergic polymorphisms as associated with clinical
  *response*, and for clearance state only "metabolised by esterases in liver and intestine" - the family again.

**No row is proposed.** No BCHE edge: in every source read, BCHE here is the target, so putting it on a clearing edge
would read inhibition as clearance - exactly what the brief warned against. The UGT2B7 case is a **candidate waiting
on an owner question**, recorded rather than written, because it turns on a question the pass cannot settle:

> **Question for the owner (sweep F, rivastigmine-UGT2B7).** May a clearing edge rest on a named gene that no source
> phenotypes for the reaction - here a review's parenthetical naming of UGT2B7 for this medication and one
> genotype-concentration association study of steady-state levels under combination therapy - when the route itself
> (glucuronidation) is named by neither the US label nor the EMA document, both of which give hydrolysis by
> cholinesterases? The pass leans to no edge, the association being about plasma levels and clinical response rather
> than a measured contribution to clearance, and notes that the project's rule against a gene by analogy is not what
> blocks it (UGT2B7 is named for this medication itself); what blocks it is that nothing measures the reaction.

## 2. Not begun (owed)

**scopolamine, benztropine, butorphanol** were not read: the model fell back from Fable before their steps. Nothing
here rests on them. They are owed and need a fresh Fable pass. Context for that pass, from the 8 December record's
section 9.2 and not re-judged here: scopolamine's US label names no enzyme (its row holds "metabolized and conjugated",
less than 5% unchanged in urine); the US labels of benztropine and butorphanol were read and are silent on the enzyme;
and the earlier narrow Europe PMC sweep returned 0 hits for benztropine and butorphanol, while scopolamine's one hit
was a plant paper. The wide digest parts (scopolamine 106 lines in the compact view, benztropine 25, butorphanol 22)
are the material a next pass should read.

## Model record

| Steps | Model | What it did |
|---|---|---|
| F-steps 0 to 1 (24 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Predecessors' work read; rivastigmine's digest part read, three follow-up Europe PMC searches made and read, the finding judged and logged. A safety classifier stopped one reply mid-way; its findings were logged briefly, not reproduced. |
| after the switch (24 December 2026) | Opus 5 (`claude-opus-5`), after a system notice changed the model | Clerical only: the stop note in the log and this record. The three remaining medications not begun; no source judged and no row written or changed on the fallback model. |
