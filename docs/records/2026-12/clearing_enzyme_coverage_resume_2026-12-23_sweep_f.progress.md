# Sweep F of the wide digest: progress log (24 December 2026)

Model check: the system prompt names **Fable 5.2** (`claude-fable-5-2`). Research may proceed. If a notice changes
the model, the pass stops at once and says so here.

Scope: four medications of the digest, in order: rivastigmine, scopolamine, benztropine, butorphanol. Files written:
this log, `..._sweep_f.md`, `..._rows_f.csv`, `.../pages_index_f.tsv`. No shared or sibling file edited, nothing
committed. Sibling pass G works other medications at the same time.

## F-step 0. Predecessors' work read (24 December 2026)

- Read: sweep E's record, log and rows (the row form), the main resume log's last blocks, `digest_view.py`,
  `followup.py`. Next: rivastigmine's digest part.

## F-step 1. rivastigmine (24 December 2026)

- Digest read (A 25 of 337 kept, B 25 of 85). Nearly every hit is about what it inhibits (AChE, BChE) or about
  analogues and formulations, not about what clears it. The separation the brief asked for matters here: the family
  the US label names for clearance (cholinesterase-mediated hydrolysis) is the medication's own target.
- Three follow-up Europe PMC searches, all 200 at one request a second (saved `6d4bfd2063455077.txt`,
  `d1b0ef9d2482fdbf.txt`, and a third in `pages_index_f.tsv`). Named members found, all in reviews or an association
  study, none a reaction-phenotyping measurement of this medication's clearance:
  - PMID 32520597 (Cacabelos 2020, Expert Opin Drug Metab Toxicol, review; in `d1b0ef9d2482fdbf.txt`) names
    "UGT2B7, BCHE-K" in parentheses beside this medication, in a sentence contrasting it with the other agents.
  - PMID 23206182 (Sonali et al. 2013, CNS Neurosci Ther, in `d1b0ef9d2482fdbf.txt`) is a genotype-concentration
    association study: its conclusion sentence reports higher levels and poor response in UGT2B7 poor-metabolizer
    subjects **under combination therapy**. An association with plasma levels, no reaction phenotype, no fraction.
  - PMID 23408070 (Noetzli and Eap 2013, Clin Pharmacokinet, review; in `e5f3ca5ca82ac7d1.txt`) states only
    "metabolised by esterases in liver and intestine" - the family again, no member; and it names the cholinergic
    polymorphisms (including butyrylcholinesterase) as associated with clinical *response*, which is target, not
    clearance.
- Reading: BCHE in these sources is the target/pharmacodynamic variant, not a sourced clearing member, so no BCHE
  edge. UGT2B7 is named for this medication itself (so not a gene by analogy), but by a review with no measurement
  and by one association study of steady-state levels under combination therapy, neither phenotyping the reaction,
  and glucuronidation is not the route either label names. Recorded as a **candidate with a question for the owner**,
  not a row (see the record). No row written for rivastigmine.
- Next: scopolamine.

## STOP. The model fell back from Fable 5.2 to Opus 5 (24 December 2026, after the rivastigmine step)

A system notice changed this session's model to Opus 5 (`claude-opus-5`) immediately after the rivastigmine findings
were logged. CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and reported, not
finished on the fallback model." So sweep F stops here, as sweeps A, C, D and E did.

- **Done on Fable 5.2**: F-step 0 (predecessors' work read) and F-step 1 (rivastigmine: the digest part read, three
  follow-up Europe PMC searches made and read, the finding logged above and carried into the record as a candidate
  with an owner question, not a row).
- **A classifier stop, reported as the brief asks**: one reply was stopped by a safety classifier mid-way through the
  rivastigmine step, after the abstracts had been extracted. Its content was not reproduced; the findings were written
  into this log in a fresh, shorter reply (F-step 1 above), which is why that entry is compressed.
- **Not done (owed, all research, not begun)**: scopolamine, benztropine, butorphanol. Their digest parts were
  extracted to a scratch directory outside the repository but **not read or judged**; no finding and no row rests on
  them. They need a fresh Fable pass. (Context for that pass, from the 8 December record, section 9.2, not re-judged
  here: scopolamine's US label names no enzyme; the US labels of benztropine and butorphanol were read and are silent
  on the enzyme; and the earlier narrow Europe PMC sweep returned 0 hits for benztropine and butorphanol, with
  scopolamine's one hit a plant paper, section 9.2's lists.)
- **No row was written by this pass**, so `..._rows_f.csv` holds the header alone.
- **Done after the switch, as clerical work only**: this stop note and the record. No source judged, no row written
  or changed, no claim made after the switch.
