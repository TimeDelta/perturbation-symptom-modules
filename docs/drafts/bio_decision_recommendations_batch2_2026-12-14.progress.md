# Working log: recommendations on a second batch of biology-heavy decisions (14 December 2026)

The log of `bio_decision_recommendations_batch2_2026-12-14.md` (CLAUDE.md, "Research passes keep their work on disk").
A claude.ai session, at the owner's "can you please do a pass over another batch?". Readings and interpretation on
Fable (`claude-fable-5-2`) and Opus 5.5; the batch was chosen and the draft written on Opus 5.5, so **the source
readings below are flagged for a Fable recheck before they are relied on** (CLAUDE.md, "Models"). Times are UTC.

## Step 1: the batch (about 20:35)

- At `a09cfe2f`. Read in full: 9.72, 9.88, 9.122, 9.123. Chosen for this batch, all four.
- Why these four: each has an open question that a source or the repository's own record can settle; each is about
  what the graph asserts rather than how it is trained; and three of the four turn out to depend on rulings the owner
  made earlier today (9.98's column and 9.122's collapsed gate), which is the finding that shapes the draft.
- Left for later passes, with the reason: 9.127 (its ion-transport half is ready to rule on, its vesicular half is a
  different question and wants its own pass); 9.76, 9.92, 9.93, 9.94 (each deferred on a build or a count this session
  cannot take); 9.96, 9.85, 9.125 (the crosswalk, one question across three rows); 9.20 and 9.110 (model questions).

## Step 2: the repository's own record (20:35 to 21:00)

- `configs/brenda_metabolite_enzyme_no_inhibition.csv`, 8 rows, read whole: the four pairs that also carry an
  `inhibits` edge are adenosine on P55263 (EC 2.7.1.20), dopamine on P09417 (EC 1.5.1.34), estradiol on Q06278
  (EC 1.2.3.1) and GTP on P00367 (EC 1.4.1.3), each of one BRENDA record and one reference.
- `docs/records/2026-11/brenda_activator_note_classification_2026-11-01.md`, the eight uncertain activator rows read in
  full with the record's own notes on each (C6, C20, C29, C30, C40, W18, W19, W20).
- Row 9.122's defect list and its reading of `graph/edge_evidence.py`: the curated family is given by a source string
  beginning "curated", which the presynaptic rows' "endogenous ligand (curated presynaptic receptors)" fails.

## Step 3: sources (21:00 to 21:20)

- **Read in full** through the PubMed connector (PubMed Central): Loryan, Fridén and Hammarlund-Udenaes 2013
  (PMID 23336814, PMC3602653), the brain slice method. It carries three of 9.123's four open items, and its Table 6
  gives the rat and mouse values that bear on the species question.
- **Read as abstracts**: Fridén et al. 2007 (PMID 17591680), Gustafsson et al. 2017 (PMID 28467891, consulted, not
  cited for a claim).
- Searched for an interspecies comparison of Kp,uu,brain itself and found none; what the literature read compares
  across species is the tissue-binding term, not the barrier term, which is the distinction the draft turns on.
- Seven DOIs resolved with the review helpers: 7 checked, 0 not found, 0 retracted. Crossref dates Türei et al. as
  2025 where row 9.72 cites 2026, which is the online year against the printed database issue and no mismatch.

## Step 4: three findings that shape the draft (21:20)

1. **9.72 and 9.98 are one mechanism.** Row 9.98's own text says its option (b) "reaches every source, including the
   regulation edges of 9.72", and (b) was ruled today, so 9.72's option (a) is now the new column rather than a second
   boolean beside it.
2. **9.72's option (c) is superseded by 9.122's collapsed gate**, ruled 8 November 2026, which is (c) with the
   arbitrary pick removed. The same gate answers 9.88's open question about the four BRENDA absences.
3. **9.123's central finding has a second source, and a stronger one than the row's arithmetic.** The slice method's
   own authors state that the quantity is independent of barrier function and that rank-ordering compounds by it tells
   you nothing about Kp,uu,brain, which is exactly what registered rule 14 part (c) does with it.

## Step 5: the draft (21:20 on)

- Written section by section. Nothing built, nothing ruled, no table and no code changed.
- `experiments/generate_docs_index.py` gains the draft's file-name pattern.
- Next: register, run the document tests and the full suite, commit locally, and ask the owner before pushing.
